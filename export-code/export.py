#!/usr/bin/env python3
"""Public research export: HealthB `pdo` database -> plain Markdown and CSV.

The repository this writes is an EXPORT, never a second source of truth.
Every run:
  1. runs the private-tier canary test, and refuses to continue if the gate does not fire;
  2. reads only allow-listed columns from the source tables;
  3. withholds any record that matches a personal-reference pattern (listed by key only);
  4. renders the files, then scans every output byte against the private-term list
     and aborts (writing nothing) on any hit;
  5. appends to the corrections log, never rewriting it;
  6. records itself in pdo_ops_log (kind public_export / public_export_done / public_export_refused).

The private-term list lives OUTSIDE the repository (config key private_terms_path) and is
never copied into it. A missing or empty list is a refusal, not a warning.
Standard library only; talks to Postgres through `psql`.
"""
import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import secrets
import subprocess
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
GENERATED_DIRS = ("boards", "findings", "export-code")          # wholly regenerated each run
APPEND_ONLY = ("corrections/CORRECTIONS.md",)     # never rewritten
CORRECTION_VERDICT = re.compile(r"correct|withdraw|revers|retract|refut|supersed|overturn", re.I)
ID_RE = re.compile(r"(?<![\d.])(\d{7,8})(?![\d.])|\b(NCT\d{8})\b|\b(10\.\d{4,9}/[^\s,;)\]]+)")
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(\[\"'])")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)")


class ExportRefused(Exception):
    """Raised whenever the export cannot prove an output is public-safe."""


# Columns that hold internal provenance or working notes. They must never be selected, whatever the
# config says: the config is refused if it lists one. approval_provenance is owner-approval provenance
# (added 2026-12-22); note/source/search are internal working fields.
NEVER_EXPORT_COLUMNS = ("approval_provenance", "note", "source", "search")
_IDENT = re.compile(r"^[a-z][a-z0-9_]*$")


def check_row_fields(fields):
    for c in fields:
        if not isinstance(c, str) or not _IDENT.match(c):
            raise ExportRefused(f"row_fields entry {c!r} is not a plain column name (no *, no expressions)")
        if c in NEVER_EXPORT_COLUMNS:
            raise ExportRefused(f"row_fields lists {c}, which must never be exported")
    return fields


# ---------------------------------------------------------------- config / private list
def load_config(path):
    with open(path) as f:
        cfg = json.load(f)
    for k in ("db", "boards", "row_fields", "finding_fields", "private_terms_path",
              "repo_dir", "state_dir", "backup_dir", "site_title"):
        if k not in cfg:
            raise ExportRefused(f"config missing key {k}")
    for k in ("private_terms_path", "repo_dir", "state_dir", "backup_dir"):
        cfg[k] = os.path.expanduser(cfg[k])
    check_row_fields(cfg["row_fields"])
    return cfg


def _term_regex(term):
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", re.I)


def load_private(path):
    """File format, one per line: `abort: <literal term>` or `withhold: <regex>`; # comments."""
    if not os.path.isfile(path):
        raise ExportRefused("private-term list not found; refusing to export")
    abort, withhold = [], []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            kind, _, val = line.partition(":")
            val = val.strip()
            if not val:
                continue
            if kind.strip() == "abort":
                abort.append(val)
            elif kind.strip() == "withhold":
                withhold.append(re.compile(val, re.I))
            else:
                raise ExportRefused("private-term list has an unclassifiable line")
    if not abort or not withhold:
        raise ExportRefused("private-term list has no abort terms or no withhold patterns")
    return abort, withhold


# ---------------------------------------------------------------- database
def psql_json(db, sql):
    out = subprocess.run(["psql", "-d", db, "-At", "-v", "ON_ERROR_STOP=1", "-c", sql],
                         capture_output=True, text=True, check=False)
    if out.returncode != 0:
        raise ExportRefused("database read failed: " + out.stderr.strip()[:300])
    txt = out.stdout.strip()
    return json.loads(txt) if txt else None


REVIEW_PUBLISH = ("publish_unchanged", "publish_with_overrides")
# Public wording for the review layer's withhold classes. Counts only, never ids.
WITHHOLD_CLASS_LABELS = {
    "permanent_third_party_confidential": "confidential third-party material",
    "excluded_by_design_b6": "belongs to a board not included in this repository",
    "single_person_data": "data about an individual",
    "combination_identifies": "general on its own, but could identify an individual when read together with other findings",
    "figure_not_reproducible_rederivation": "figure not reproducible from the dataset's own analysis table",
}


# Claims about tissue or nuclei this project analysed must name a public accession in the same record. Without
# one, a reader cannot tell whose tissue it is, so the record is withheld (fail closed), counted by its own reason.
# A PROPOSED test on archived tissue in general is not a claim of holding tissue and is not caught here.
TISSUE_CLAIM = re.compile(
    r"\bour (own )?(genotyped )?(tumou?r )?(nuclei|dataset|tissue|samples?|specimens?|resections?|cohort)\b"
    r"|\bchr3-(loss|intact)\b[^.]{0,40}\b(clone|nuclei)\b|\bthe (banked|archived) (hb )?(block|tissue|specimen)\b"
    r"|\bour (archived|banked) "
    # *** A GATE HAS TWO HALVES AND THEY FAIL IN OPPOSITE DIRECTIONS. The ACCEPTANCE half's vocabulary, at worst,
    # withholds too much, and it does so LOUDLY: a false hold is visible, cheap and complained about. The
    # DETECTION half's vocabulary decides WHETHER TO ASK AT ALL, so it fails OPEN and in SILENCE - nothing is
    # withheld, nothing is logged, and the record publishes looking exactly like a record that passed. ***
    # *** AND A ZERO IS STILL A FIGURE STATED AGAINST A COUNT OF NUCLEI. An absence needs its depth as much as a
    # presence does, because a gene can cross the detection floor between depths; the instinct to treat a zero as
    # needing no provenance is how "IL6 in 0.0 per cent of HB myeloid nuclei at both matched depths" - a sentence
    # naming no depth - sat in a published field unasked. ***
    # 12-27: THE DETECTION HALF WAS THE HOLE, NOT THE ACCEPTANCE HALF. Every pattern above needs the possessive
    # ("our nuclei", "our tissue"), so a sentence reading "POSTN passes the floor in 25.3% of genotype-defined
    # tumour nuclei and 23.2% of endothelial nuclei" was NEVER TESTED - not passed on a compliant clause, not
    # released by a key: never looked at. 34 such findings were published; of them the old pattern detected a
    # claim in 1, an accession was present in 1 and a depth in none. A GATE'S VOCABULARY IS PART OF THE GATE, and
    # here it was the vocabulary that decides WHETHER TO ASK, which fails open and silently. Any figure stated
    # against a count of nuclei is now a tissue claim whoever writes it and however it is phrased. Measured both
    # ways on live data before shipping, as a gate change must be: 6 more findings withheld, no board entry
    # changed. That is the loud and cheap direction; the quiet direction is what we have been living with.
    r"|\b\d+(?:[.,]\d+)?\s*(?:%|per cent)[^.]{0,90}?\b(?:nuclei|nucleus|nuclear)\b"
    r"|\b(?:nuclei|nucleus)\b[^.]{0,90}?\b\d+(?:[.,]\d+)?\s*(?:%|per cent)"
    r"|\b\d+\s+of\s+\d+\s+(?:genotyped\s+|endothelial\s+|tumou?r\s+|pericyte\s+|stromal\s+)?nuclei\b", re.I)
PUBLIC_ACCESSION = re.compile(r"\b(GSE\d{4,}|E-MTAB-\d+|PXD\d{5,}|SRP\d{5,}|PRJNA\d+|EGAS\d+|phs\d{6})\b", re.I)
# An accession pins the data, not the analysis: two depth-matched runs of one dataset can disagree. So a sourced
# tissue figure must also say HOW IT WAS DERIVED, in words, and at what depth (coordinator, 12-23). A bare analysis
# filename neither satisfies this nor is required by it: a file an outside reader cannot open is the appearance of
# provenance rather than provenance, which is the same fault as citing a paper that does not hold the number. The
# pattern below can tell that a derivation was STATED; only a reader can tell whether it is the right one for the
# figure beside it, and the reader-keyed release exists because this pattern cannot read a sentence.
DERIVATION = re.compile(
    r"\b(detection rates?|detected in|per-nucleus detection|positive nuclei|nuclei positive|"
    r"(fraction|proportion|percentage|per cent) of (the )?\w*\s?nuclei|of \d[\d,]* nuclei|"
    r"pseudobulk|mean expression|median expression|normalised counts|normalized counts|counts per|"
    r"re-derived|depth-matched|matched depth|clone-resolved|compartment-resolved|"
    # the thinning vocabulary this project actually writes. ADDED 2026-12-23 after the gate
    # withheld two CORRECTLY repaired records: their derivation sentence said "the share of nuclei
    # in which the gene is detected after both sides were binomially thinned", which none of the
    # phrases above match. A GATE'S VOCABULARY IS PART OF THE GATE, and a rule that only accepts
    # the words its author happened to think of fails in the direction that looks like rigour.
    # NOT the depth words themselves (downsampled, thinned to): a sentence saying only what depth it
    # was taken at would then satisfy both halves of the rule and the one-sentence requirement would
    # collapse. Test 22 caught exactly that when this was first written too loosely.
    r"share of (the )?\w*\s?nuclei|nuclei in which|dosage z|z falls below|"
    r"wilcoxon|fisher|mann-whitney|t-test|mcnemar)\b", re.I)
ANALYSIS_TABLE = re.compile(r"\b[\w.-]+\.(tsv|csv|h5ad|parquet|md)\b|\bTable S?\d+\b", re.I)
# "no downsampling" is a valid depth statement: a raw per-nucleus detection rate honestly has no depth.
DOWNSAMPLE_DEPTH = re.compile(r"\b\d[\d,]*[ -]?UMIs?\b|\bdownsampl\w*\s+(to\s+)?\d|\bno downsampling\b", re.I)
# Sentence boundaries only: a semicolon often joins a table to its own depth ("x.tsv; no downsampling").
CLAUSE_SPLIT = re.compile(r"(?<=\.)\s+(?=[A-Z])|\n")
TISSUE_REASON = ("claims tissue or nuclei data without naming a public source, how the figure was derived and "
                 "the depth it was derived at")


def unsourced_tissue_claim(text, unpinned_tables=()):
    """unpinned_tables: analysis tables whose depth or arms cannot be established (config); citing one never
    counts as a source, and a record that cites one is held."""
    t = text or ""
    if not TISSUE_CLAIM.search(t):
        return False
    if any(u.lower() in t.lower() for u in unpinned_tables):
        return True
    # The derivation and the depth must sit in ONE clause: a record that says how a figure was derived in one
    # sentence and gives a depth in another has not said which analysis the depth belongs to. This does NOT bind a
    # figure to its derivation - a record can carry a sound clause for one number and an uncovered figure beside
    # it; only a reader catches that.
    if not any(DERIVATION.search(c) and DOWNSAMPLE_DEPTH.search(c) for c in CLAUSE_SPLIT.split(t)):
        return True
    return not PUBLIC_ACCESSION.search(t)


def superseded_ids(raw_findings):
    """ops ids named by any finding's "supersedes" key (int, numeric string, or a list of them). Read from every
    row, reviewed or not: an unreviewed correction still withdraws the text it corrects."""
    out = set()
    for f in raw_findings:
        d = lenient_json(f.get("detail") or "") or {}
        v = d.get("supersedes")
        for x in (v if isinstance(v, list) else [v]):
            try:
                if x is not None and str(x).strip() != "":
                    out.add(int(str(x).strip()))
            except ValueError:
                pass
    return out


def lenient_json(text):
    """Some pdo_ops_log.detail values carry appended text after the JSON object."""
    try:
        obj, _ = json.JSONDecoder().raw_decode(text.lstrip())
        return obj if isinstance(obj, dict) else None
    except Exception:
        return None


SNAP_SQL = """select coalesce(json_agg(json_build_object('id', id, 'at', at::text,
          'axes_present', coalesce((select jsonb_agg(k order by k) from jsonb_object_keys(d->'axes') k), '[]'::jsonb),
          'row_counts', coalesce(d->'row_counts', '{}'::jsonb)) order by at desc, id desc), '[]')
        from (select id, at, regexp_replace(detail, '\\s*\\[x[0-9]+, last [^]]*\\]\\s*$', '')::jsonb d
              from pdo_ops_log where kind = 'cso_repurposing_2_0' order by at desc, id desc limit %d) t"""


def snapshot_axis_gap(cfg, cand):
    """Which configured boards the snapshot leaves out of its axes. A board whose axis is absent renders as
    an EMPTY BOARD PAGE stating that nothing carries row text, which is false provenance, not a quiet loss.
    Worked case 2026-12-27: payload 324000 carried axes_full true and row_counts B7 92, and no B7 axis."""
    present = set(cand.get("axes_present") or [])
    counts = cand.get("row_counts") or {}
    gap = []
    for board, axis in cfg["boards"].items():
        if axis not in present:
            gap.append({"board": board, "axis": axis, "declared": counts.get(axis)})
    return gap


def pick_snapshot(cfg, db):
    """Newest snapshot, refused if it omits a configured board's axis. The config lever
    allow_snapshot_axis_gap is the ONLY way past it, it falls back to the newest COMPLETE snapshot rather
    than publishing the gap, and it writes the reason into the published files. A person sets it, never a run."""
    cands = psql_json(db, SNAP_SQL % 8) or []
    if not cands:
        raise ExportRefused("no rank snapshot found")
    newest = cands[0]
    gap = snapshot_axis_gap(cfg, newest)
    if not gap:
        return {"id": newest["id"], "at": newest["at"], "gap_note": ""}
    named = "; ".join(
        f"{g['board'].upper()} (axis {g['axis']}"
        + (f", which the same payload's row_counts puts at {g['declared']} rows)" if g["declared"] else ")")
        for g in gap)
    if not cfg.get("allow_snapshot_axis_gap"):
        raise ExportRefused(
            f"rank snapshot {newest['id']} of {newest['at']} carries no axis for {named}. A configured board "
            "with no axis renders as an empty board page, so the export refuses rather than publish one. "
            "Fix the snapshot at source, drop the board from config, or set allow_snapshot_axis_gap.")
    for c in cands[1:]:
        if not snapshot_axis_gap(cfg, c):
            return {"id": c["id"], "at": c["at"],
                    "gap_note": f"The newest source snapshot, taken {newest['at']}, carried no order for {named}, "
                                f"so the order here is taken from the last snapshot that covered every board in "
                                f"this repository. The row text is current; only the ordering is older."}
    raise ExportRefused(f"rank snapshot {newest['id']} carries no axis for {named}, and no snapshot in the last "
                        f"{len(cands)} covers every configured board")


def stale_alarm(cfg, msg):
    """A refusal that has outlasted a day escalates to a kind of its own.
    THE REFUSALS WERE ALWAYS RECORDED, WITH THE CAUSE IN THE ROW: 2026-12-26 and 2026-12-27 both refused
    correctly and nobody looked, so the repository sat three days stale while every surface a person reads said
    nothing. THIS IS NOT INSTRUMENTATION THAT WAS ABSENT; IT IS A RECORD THAT HAD NO READER. The entry carries
    the refusal's own cause verbatim and never a remedy, for whatever already reads this log daily - cheaper
    than a watch that fires on its own schedule."""
    stale = psql_json(cfg["db"], """select json_build_object(
        'hours', round(extract(epoch from now() - max(at)) / 3600.0, 1),
        'last_success', max(at)::text) from pdo_ops_log where kind = 'public_export_done'""")
    if not stale or (stale.get("hours") or 0) <= 26:
        return None
    nights = psql_json(cfg["db"], """select count(*) from pdo_ops_log
        where kind in ('public_export_refused', 'public_export_unsigned') and at > (select max(at) from pdo_ops_log
        where kind = 'public_export_done')""")
    head = git(cfg, "rev-parse", "--short", "HEAD", check=False).stdout.strip()
    entry = {"reason": msg[:300], "hours_since_last_success": stale["hours"],
             "last_success": stale["last_success"], "refusals_since": nights,
             "repo_still_on_commit": head,
             "note": "The export has published nothing for over a day. The string in `reason` is the refusal's "
                     "own cause, not a diagnosis. This entry exists because the refusal record had no reader."}
    ops_log(cfg["db"], "public_export_stale", entry)
    print(f"EXPORT STALE: no successful export for {stale['hours']} hours; repository still on {head}",
          file=sys.stderr)
    return entry


def redact(cfg, text):
    """Redact declared phrases from the APPEND-ONLY corrections log AT EXPORT TIME ONLY. The source log in
    pdo_ops_log is never touched and no entry is ever dropped: the marker stands in the published entry and says
    in its own words that something was redacted in publication.
    Coordinator's reasoning, 2026-12-27, worth keeping because the two halves pull against each other: in a
    project with one funder an approval-role phrase has a SINGLE POSSIBLE REFERENT, which is the class we spent
    the day moving off published text - but SILENTLY REMOVING A CORRECTION FROM A PUBLIC CORRECTIONS LOG IS WORSE
    THAN PUBLISHING THE ROLE, because a corrections log that quietly loses entries is not a corrections log.
    Redacted and labelled is the only version that is both."""
    rules = list(cfg.get("publication_redactions", []))
    p = cfg.get("publication_redactions_path")
    if p:
        rules += json.load(open(os.path.expanduser(p)))
    for r in rules:
        text = text.replace(r["text"], r["as"])
    return text


def fetch(cfg):
    db = cfg["db"]
    boards = list(cfg["boards"].keys())
    axes = [cfg["boards"][b] for b in boards]
    snap = pick_snapshot(cfg, db)
    ranks = psql_json(db, rf"""
        with s as (select regexp_replace(detail, '\s*\[x[0-9]+, last [^]]*\]\s*$', '')::jsonb d
                   from pdo_ops_log where id = {int(snap['id'])}),
        a as (select x.key axis, (e->>'rank')::int rank, e->>'agent' agent, e->>'level' level
              from s, jsonb_each(s.d->'axes') x, jsonb_array_elements(x.value) e
              where jsonb_typeof(x.value) = 'array' and x.key = any(array{axes!r}::text[]))
        select coalesce(json_agg(json_build_object('axis', axis, 'rank', rank, 'agent', agent,
               'level', level, 'key', pdo_repurposing_agent_key(agent)) order by axis, rank), '[]')
        from a""")
    cols = ", ".join(check_row_fields(cfg["row_fields"]))   # the allow-list IS the select list
    rows = psql_json(db, f"""
        select coalesce(json_agg(r), '[]') from (select {cols} from pdo_brief_board_rows
        where board = any(array{boards!r}::text[])) r""")
    rows = [{k: r.get(k) for k in cfg["row_fields"]} for r in rows]   # belt and braces: nothing else survives
    # Findings come from the CLOUD copy (refresh_public_sources.sh), joined to the reviewed override layer on
    # ops_id + sha256(detail). No current review row for that exact text = not exported (fail closed).
    # Only the override columns the public text needs are selected: never reason, edits or review_ref.
    raw_findings = psql_json(db, """
        select coalesce(json_agg(json_build_object('ops_id', f.id, 'at', f.at, 'detail', f.detail,
               'sha', encode(sha256(convert_to(f.detail, 'UTF8')), 'hex'),
               'review', o.action, 'wclass', o.withhold_class,
               'o_title', o.title, 'o_line', o.line, 'o_text', o.body_text, 'o_slug', o.finding_slug)
               order by f.at, f.id), '[]')
        from pdo_public_findings_source f
        left join lateral (select action, withhold_class, title, line, body_text, finding_slug from pdo_public_finding_overrides o
                           where o.ops_id = f.id and o.superseded_at is null
                             and o.source_sha256 = encode(sha256(convert_to(f.detail, 'UTF8')), 'hex')
                           order by o.reviewed_at desc limit 1) o on true
        where f.kind = 'deep_dive_finding'""")
    return snap, ranks, rows, raw_findings


# ---------------------------------------------------------------- classification
def record_text(rec, fields):
    return "\n".join(str(rec.get(f) or "") for f in fields)


def is_personal(text, withhold):
    return any(p.search(text) for p in withhold)


def classify(cfg, snap, ranks, rows, raw_findings, withhold):
    by_key = {(r["board"], r["k"]): r for r in rows}
    # Rows held BY NAME: the mechanical source check passes but the figure that matters is unsourced (a second,
    # unrelated table in the same row satisfies the pattern). Counted with the tissue-provenance holds.
    held_rows = {(x["board"], x["k"]) for x in cfg.get("hold_rows", [])}
    unpinned = tuple(cfg.get("unpinned_tables", []))
    # A row the private-term rule catches is released only by an explicit (board, key, sha256 of its exported
    # text) entry after a by-eye read; any later edit changes the sha and re-locks it. Tissue holds still apply.
    released_rows = {(x["board"], x["k"], x["sha256"]) for x in cfg.get("release_rows", [])}
    # A clearance is keyed by the text it was read against, so ANY later edit retracts it silently. That is the
    # behaviour we want (fail closed), but a withhold with no stated cause is a count without a record of why, so a
    # retracted clearance is counted and labelled as its own reason rather than folded into the personal-reference
    # count. Re-keying one is a privacy decision taken by a reader, never a refresh on a changed hash.
    release_keys = {(x["board"], x["k"]) for x in cfg.get("release_rows", [])}
    # The tissue rule cannot tell a CLAIM from a PROPOSAL: a sentence saying what someone proposes to read in the
    # clone speaks of the clone, states no figure, and is withheld for it. We do not rewrite the science to fit the
    # pattern, and we do not exempt records by shape either (a figure written as "46 of 143 nuclei" carries no per
    # cent sign, so a no-percentage exemption would publish a counted figure while believing there is none). So a
    # tissue withhold is lifted ONE ROW AT A TIME BY A PERSON WHO HAS READ IT, keyed to the exact text they read.
    released_tissue = {(x["board"], x["k"], x["sha256"]) for x in cfg.get("release_tissue", [])}
    tissue_release_keys = {(x["board"], x["k"]) for x in cfg.get("release_tissue", [])}
    stale_rows = stale_tissue = 0
    axis_to_board = {v: k for k, v in cfg["boards"].items()}
    boards, withheld = {}, []
    for rk in ranks:
        board = axis_to_board[rk["axis"]]
        row = by_key.get((board, rk["key"]))
        entry = {"rank": rk["rank"], "agent": rk["agent"], "level": rk["level"] or "",
                 "key": rk["key"], "row": None, "status": "no_text"}
        if is_personal(record_text(rk, ("agent", "level")), withhold):
            entry.update(agent=None, level="", status="withheld")
            withheld.append({"board": board, "rank": rk["rank"], "kind": "rank_entry"})
        elif row is not None and ((row.get("why") or "").strip() or (row.get("test") or "").strip()):
            # Only why/test count as an assessment. A row with neither (e.g. one carrying only approval
            # provenance, which is never exported) is a textless position and gets the NO ASSESSMENT line.
            rtext = record_text(row, cfg["row_fields"])
            if is_personal(rtext, withhold) and \
                    (board, rk["key"], hashlib.sha256(rtext.encode()).hexdigest()) not in released_rows:
                entry["status"] = "withheld"
                if (board, rk["key"]) in release_keys:
                    stale_rows += 1
                    withheld.append({"board": board, "rank": rk["rank"], "kind": "clearance_stale"})
                else:
                    withheld.append({"board": board, "rank": rk["rank"], "kind": "row_text"})
            elif (board, rk["key"]) in held_rows:
                entry["status"] = "withheld"
                withheld.append({"board": board, "rank": rk["rank"], "kind": "held"})
            elif unsourced_tissue_claim(rtext, unpinned) and \
                    (board, rk["key"], hashlib.sha256(rtext.encode()).hexdigest()) not in released_tissue:
                entry["status"] = "withheld"
                if (board, rk["key"]) in tissue_release_keys:
                    stale_tissue += 1
                    withheld.append({"board": board, "rank": rk["rank"], "kind": "tissue_clearance_stale"})
                else:
                    withheld.append({"board": board, "rank": rk["rank"], "kind": "tissue_unsourced"})
            else:
                entry["row"], entry["status"] = row, "exported"
        boards.setdefault(board, []).append(entry)
    ranked = {(b, e["key"]) for b, es in boards.items() for e in es}
    unranked = sorted(f"{r['board']}" for r in rows if (r["board"], r["k"]) not in ranked)

    findings, skipped = [], {"read": len(raw_findings), "unparseable": 0, "withheld": 0, "withheld_by_review": 0, "awaiting_review": 0,
                             "superseded": 0, "tissue_unsourced": 0, "held": 0, "review_classes": {},
                             "clearance_stale_rows": stale_rows, "clearance_stale_findings": 0,
                             "tissue_clearance_stale_rows": stale_tissue}
    # A finding the withhold rule catches can be released only by an explicit (ops_id, sha256) entry: any later
    # change to its source text changes the sha and re-locks it. The abort gate still scans every output byte.
    released = {(int(x["ops_id"]), x["sha256"]) for x in cfg.get("release_findings", [])}
    release_finding_ids = {int(x["ops_id"]) for x in cfg.get("release_findings", [])}
    superseded = superseded_ids(raw_findings)
    held_findings = {int(x["ops_id"]) for x in cfg.get("hold_findings", [])}
    for f in raw_findings:
        if f["ops_id"] in superseded:
            # A later row corrects this one. Never publish the corrected text, whatever its own review says;
            # the newer row publishes only once it has its own review row (fail closed).
            skipped["superseded"] += 1
            continue
        review = f.get("review")
        if review == "withhold" and f.get("wclass") == "unparseable_source":
            skipped["unparseable"] += 1          # counted as unparseable, never folded into a withheld count
            continue
        if review not in REVIEW_PUBLISH:
            if review == "withhold":
                skipped["withheld_by_review"] += 1
                lab = WITHHOLD_CLASS_LABELS.get(f.get("wclass"), "other reason")
                skipped["review_classes"][lab] = skipped["review_classes"].get(lab, 0) + 1
            else:
                skipped["awaiting_review"] += 1
            continue
        d = lenient_json(f["detail"] or "")
        if d is None:
            skipped["unparseable"] += 1
            continue
        rec = {k: d.get(k) for k in cfg["finding_fields"]}
        for fld, ofld in (("title", "o_title"), ("line", "o_line"), ("text", "o_text"), ("id", "o_slug")):
            if f.get(ofld) is not None:
                rec[fld] = f[ofld]
        rec["ops_id"], rec["at"] = f["ops_id"], f["at"]
        if is_personal(record_text(rec, cfg["finding_fields"]), withhold) and \
                (f["ops_id"], f.get("sha")) not in released:
            skipped["withheld"] += 1
            if f["ops_id"] in release_finding_ids:
                skipped["clearance_stale_findings"] += 1
            continue
        if f["ops_id"] in held_findings:
            skipped["held"] += 1
            continue
        if unsourced_tissue_claim(record_text(rec, cfg["finding_fields"]), unpinned):
            skipped["tissue_unsourced"] += 1
            continue
        findings.append(rec)
    return boards, withheld, unranked, findings, skipped


# ---------------------------------------------------------------- rendering helpers
def split_sentences(text):
    text = " ".join((text or "").split())
    if not text:
        return []
    parts = SENT_SPLIT.split(text)
    if " ".join(parts) != text:            # the splitter may never lose a byte
        raise ExportRefused("sentence splitter lost text")
    return parts


def ids_in(text):
    out = []
    for m in ID_RE.finditer(text or ""):
        v = next(g for g in m.groups() if g)
        if v not in out:
            out.append(v)
    return out


def public_order(entries):
    out = []
    for e in entries:
        if e["status"] == "withheld":
            continue
        out.append(dict(e, pos=len(out) + 1))
    return out


def md_escape_cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def provenance(run, snap, extra=""):
    return (f"<!-- GENERATED FILE - do not edit by hand. Exported {run['at']}"
            f" from a source snapshot taken {snap['at']}{extra} -->\n")


# ---------------------------------------------------------------- render
NO_TEXT_LINE = ("NO ASSESSMENT - this position carries no written assessment on the source board and is "
                "NOT a recommendation; its place in the sequence says nothing about benefit or safety.")


def render(cfg, run, snap, boards, withheld, unranked, findings, skipped, prev_corrections, state):
    files = {}
    titles = cfg.get("board_titles", {})
    claims = io.StringIO()
    cw = csv.writer(claims, lineterminator="\n")
    cw.writerow(["board", "sequence_not_rank", "agent", "field", "sentence_no", "sentence", "ids_in_sentence",
                 "row_ids", "row_updated_at", "source_snapshot", "export_run"])
    ranks_csv = io.StringIO()
    rw = csv.writer(ranks_csv, lineterminator="\n")
    rw.writerow(["board", "sequence_not_rank", "agent", "evidence_level", "row_text_in_export", "assessment_note",
                 "source_snapshot", "export_run"])

    for board in cfg["boards"]:
        # Withheld entries are dropped from the public order entirely and the rest renumbered, so no gap,
        # status or rank number can point at which entries were held back.
        es = public_order(boards.get(board, []))
        title = titles.get(board, f"Board {board.upper()}")
        md = [provenance(run, snap, ""),
              f"# {board.upper()}: {title}\n",
              f"SEQUENCE NUMBERS ARE NOT RANKS. The sequence gives each entry its place in the board's relative order and nothing more, so sequence N is not the board's Nth-ranked entry; never cite it as a rank. Order taken from the source snapshot of {snap['at']}. {sum(e['row'] is not None for e in es)} entries carry row "
              f"text here; {sum(e['row'] is None for e in es)} are listed by name only.\n",
              *([snap["gap_note"] + "\n"] if snap.get("gap_note") else []),
              "## Sequence\n", "| Sequence | Agent | Evidence level | Row text in this export |", "|---|---|---|---|"]
        for e in es:
            md.append(f"| {e['pos']} | {md_escape_cell(e['agent'])} | {md_escape_cell(e['level'])} | "
                      f"{'yes' if e['row'] is not None else 'no. ' + NO_TEXT_LINE} |")
            rw.writerow([board, e["pos"], e["agent"], e["level"], "yes" if e["row"] is not None else "no",
                         "" if e["row"] is not None else NO_TEXT_LINE, snap["id"], run["id"]])
        md.append("")
        for e in es:
            if e["row"] is None:
                continue
            r = e["row"]
            md.append(f"## {r.get('name') or e['agent']} (sequence {e['pos']}, not a rank)\n")
            md.append(f"- Evidence label: {r.get('level_label') or '(none)'}")
            if r.get("form"):
                md.append(f"- Form: {r['form']}")
            md.append(f"- Cited ids for this row: {', '.join(r.get('ids') or []) or '(none)'}")
            md.append(f"- Row last changed: {r.get('updated_at')}\n")
            for field, label in (("why", "Why it is on this board"), ("test", "Test or verdict")):
                sents = split_sentences(r.get(field))
                if not sents:
                    continue
                md.append(f"**{label}** (one claim per line; ids found on that line are repeated in brackets)\n")
                for i, s in enumerate(sents, 1):
                    found = ids_in(s)
                    md.append(f"- {s}" + (f" [{', '.join(found)}]" if found else ""))
                    cw.writerow([board, e["pos"], r.get("name") or e["agent"], field, i, s,
                                 ";".join(found), ";".join(r.get("ids") or []), r.get("updated_at"),
                                 snap["id"], run["id"]])
                md.append("")
        files[f"boards/{board}.md"] = "\n".join(md) + "\n"
    files["boards/sequence.csv"] = ranks_csv.getvalue()
    files["boards/claims.csv"] = claims.getvalue()

    # findings: newest first, full text, one file
    fmd = [provenance(run, snap, " | findings: deep-dive findings, reviewed text"),
           "# Deep-dive findings\n",
           f"{len(findings)} findings exported, newest first. Every exported finding passed a depersonalisation "
           f"review; text that was rewritten in that pass is published in its reviewed form. "
           f"Not exported: {skipped['superseded']} superseded by a later correction, "
           f"{skipped['withheld_by_review']} withheld at review, {skipped['awaiting_review']} awaiting "
           f"review, {skipped['withheld']} withheld by the privacy rule, {skipped['tissue_unsourced']} that "
           f"{TISSUE_REASON}, {skipped['held']} held back for revision, {skipped['unparseable']} whose source record "
           f"could not be parsed.\n"]
    fcsv = io.StringIO()
    fw = csv.writer(fcsv, lineterminator="\n")
    # NO source_ops_id COLUMN (removed 2027-01-01): it published the internal record id of every finding, the class the 12-27 fix removed from deep-dives.md and test 30 checked only in its prose form.
    fw.writerow(["date", "finding_id", "verdict", "line", "title", "ids", "export_run"])
    for f in sorted(findings, key=lambda x: (x["at"], x["ops_id"]), reverse=True):
        fmd.append(f"## {f.get('date') or f['at'][:10]} - {f.get('title') or f.get('id')}\n")
        fmd.append(f"- Finding id: {f.get('id')} | verdict: {f.get('verdict')} | line: {f.get('line')} "
                   f"| recorded {f['at']}\n")   # NEVER the ops id: it is an internal record id tied to one
        # finding, in text that speaks to a reader, which the repository's own bound forbids. The corrections log
        # keys every entry on the finding's SLUG, so nothing downstream needs the number. (2026-12-27: all 267
        # published findings carried it, in deep-dives.md and in llms-full.txt, and two sweeps read past it.)
        for s in split_sentences(f.get("text")):
            found = ids_in(s)
            fmd.append(f"- {s}" + (f" [{', '.join(found)}]" if found else ""))
        fmd.append("")
        fw.writerow([f.get("date"), f.get("id"), f.get("verdict"), f.get("line"), f.get("title"),
                     ";".join(ids_in(f.get("text"))), run["id"]])
    files["findings/deep-dives.md"] = "\n".join(fmd) + "\n"
    files["findings/deep-dives.csv"] = fcsv.getvalue()

    # corrections: append-only
    new_entries, new_state = corrections_entries(run, snap, boards, findings, state)
    head = prev_corrections or (
        "# Corrections log\n\nAPPEND-ONLY. Entries are added by the export job and never rewritten or removed. "
        "A correction here can itself be wrong; a later entry corrects it, the earlier one stays.\n")
    files["corrections/CORRECTIONS.md"] = redact(cfg, head + "".join(new_entries))

    # The ladder from every record read to every record published, one line per gate, in the order they apply.
    # It is counts only: no id, rank, key, class or name, which is the same bound as the rest of this file.
    # "read" is carried from classify so the assert below compares two independently counted things; a fixture
    # that does not carry it falls back to the derived total, which keeps the table correct but proves nothing.
    read_n = skipped.get("read", len(findings) + skipped["superseded"] + skipped["unparseable"]
                         + skipped["withheld_by_review"] + skipped["awaiting_review"] + skipped["withheld"]
                         + skipped["held"] + skipped["tissue_unsourced"])
    steps = [("records read from the source", read_n),
             ("corrected by a later record, so the older text is never published", -skipped["superseded"]),
             ("source text could not be parsed", -skipped["unparseable"]),
             ("withheld by a reader's review", -skipped["withheld_by_review"]),
             ("not yet reviewed, so withheld by default", -skipped["awaiting_review"]),
             ("withheld as a personal reference", -skipped["withheld"]),
             ("held back for revision", -skipped["held"]),
             ("rest on tissue data whose public source the record does not name", -skipped["tissue_unsourced"])]
    assert sum(n for _, n in steps) == len(findings), "the published ladder must close on the published count"
    lad = ["", "## How many records reach this file", "",
           "Every gate below is applied in this order. A record removed by one is not counted again by a later "
           "one, so the arithmetic closes on the number published.", "",
           "| Step | Records |", "|---|---|"]
    for label, n in steps:
        lad.append(f"| {label} | {n} |" if n >= 0 else f"| {label} | {n:+d} |")
    lad.append(f"| **published in this export** | **{len(findings)}** |")

    # withheld manifest: AGGREGATE COUNTS PER BOARD ONLY - never a rank, position, key or name
    wl = [provenance(run, snap), "# Not in this export\n",
          *([snap["gap_note"] + "\n"] if snap.get("gap_note") else []),
          "Some records exist in the source but are not exported: they reference a person, they rest on tissue "
          "or nuclei data whose public source the record does not name, or they are held back for revision. This file gives counts only; it never says "
          "which records.\n", "| Board | Entries not exported |", "|---|---|"]
    per = {}
    for x in withheld:
        per[x["board"]] = per.get(x["board"], 0) + 1
    wl += [f"| {b.upper()} | {per.get(b, 0)} |" for b in cfg["boards"]]
    nt = sum(x["kind"] == "tissue_unsourced" for x in withheld)
    nh = sum(x["kind"] == "held" for x in withheld)
    nc = sum(x["kind"] == "clearance_stale" for x in withheld)
    ntc = sum(x["kind"] == "tissue_clearance_stale" for x in withheld)
    wl += ["", f"Of these board entries, {nt} {'is' if nt == 1 else 'are'} withheld because the row {TISSUE_REASON}; "
               f"{nh} {'is' if nh == 1 else 'are'} held back for revision; {nc} had been read and cleared for "
               f"publication and {'has' if nc == 1 else 'have'} re-locked because the record's text was edited after "
               f"that reading; the rest reference a person.",
           "", "A clearance is recorded against the exact text a person read, so editing a record withdraws it and "
               "the record is withheld again until someone reads the new text. That is why a board's count here can "
               "rise and fall between runs with nothing else having changed, and it is deliberate: a record is never "
               "published on a reading of an earlier version of itself. This run re-locked "
               f"{skipped['clearance_stale_rows']} board "
               f"{'entry' if skipped['clearance_stale_rows'] == 1 else 'entries'} and "
               f"{skipped['clearance_stale_findings']} "
               f"{'finding' if skipped['clearance_stale_findings'] == 1 else 'findings'} this way.",
           "", "The same applies to the source rule. Where a record speaks of this project's own tissue or nuclei "
               "without naming a public accession, how the figure was derived and the depth it was derived at, it is "
               "withheld; that rule "
               "cannot tell a figure from a sentence saying what someone proposes to read, so a person can read one "
               "such record and clear it, again against the exact text they read and withdrawn by any later edit. "
               f"{ntc} {'entry is' if ntc == 1 else 'entries are'} withheld here because such a reading has been "
               "withdrawn that way, and this run withdrew "
               f"{skipped['tissue_clearance_stale_rows']} of them. No release of either kind is ever granted by a "
               "pattern, and neither rule is relaxed for any record that has not been read."]
    nf = (skipped["withheld_by_review"] + skipped["awaiting_review"] + skipped["withheld"] + skipped["unparseable"]
          + skipped["superseded"] + skipped["tissue_unsourced"] + skipped["held"])
    wl += ["", f"Findings not exported: {nf} (superseded by a later correction {skipped['superseded']}, withheld at review {skipped['withheld_by_review']}, awaiting review "
               f"{skipped['awaiting_review']}, privacy rule {skipped['withheld']}, {TISSUE_REASON} "
               f"{skipped['tissue_unsourced']}, held back for revision {skipped['held']}, unparseable "
               f"{skipped['unparseable']})."]
    if skipped["review_classes"]:
        wl += ["", "| Withheld at review, by reason | Findings |", "|---|---|"]
        wl += [f"| {lab} | {n} |" for lab, n in sorted(skipped["review_classes"].items())]
    wl += ["",
           "One board in the source is not included in this repository at all."]
    files["WITHHELD.md"] = "\n".join(wl + lad) + "\n"

    files.update(front_matter(cfg, run, snap, boards, findings))
    return files, new_state


def corrections_entries(run, snap, boards, findings, state):
    logged = set(state.get("logged_findings", []))
    rows_prev = state.get("rows", {})
    entries, rows_now = [], {}
    for f in sorted(findings, key=lambda x: (x["at"], x["ops_id"])):
        if f.get("id") in logged or not CORRECTION_VERDICT.search(str(f.get("verdict") or "") + " " + str(f.get("title") or "")):
            continue
        ids = ids_in(f.get("text"))
        entries.append(f"\n## {f.get('date') or f['at'][:10]} | finding {f.get('id')} | {f.get('verdict')}\n"
                       f"{f.get('title')} (ids: {', '.join(ids) or 'none'}; "
                       f"logged in the export of {run['at'][:10]})\n")
        logged.add(f.get("id"))
    for board, es0 in boards.items():
        for e in public_order(es0):
            if e["row"] is None:
                continue
            r = e["row"]
            key = f"{board}/{e['key']}"
            h = hashlib.sha256(json.dumps([r.get("level_label"), r.get("why"), r.get("test")]).encode()).hexdigest()
            rows_now[key] = {"hash": h, "pos": e["pos"], "label": r.get("level_label")}
            p = rows_prev.get(key)
            if p is None:
                continue
            notes = []
            if p["hash"] != h:
                notes.append("row text changed" + (f"; evidence label was: {p['label']}; now: {r.get('level_label')}"
                                                   if p["label"] != r.get("level_label") else ""))
            if p.get("pos") is not None and p["pos"] != e["pos"]:
                notes.append(f"sequence {p['pos']} -> {e['pos']} (sequence, not rank)")
            if notes:
                entries.append(f"\n## {run['at'][:10]} | {board.upper()} | {r.get('name') or e['agent']}\n"
                               f"{'; '.join(notes)}. Earlier text is in this repository's history at the previous "
                               f"export commit. (exported {run['at']})\n")
    return entries, {"logged_findings": sorted(x for x in logged if x), "rows": rows_now}


def not_a_recommendation(boards):
    n = sum(e["row"] is None for es in boards.values() for e in public_order(es))
    return ("RESEARCH CANDIDATES, NOT CLINICAL ADVICE. The boards list candidate ideas for research together with "
            "this project's internal assessments of the evidence; a verdict on a row (KEEP, PROMOTE, DEMOTE, GATED, "
            "KILL) is a research judgement about that evidence, not advice, and no agent here is recommended for use "
            "in any patient. A position in a sequence carries no assessment by itself: only a row's own text does. "
            f"{n} board positions carry no written assessment at all; each is marked on its own row with the line "
            "\"" + NO_TEXT_LINE + "\"")


def front_matter(cfg, run, snap, boards, findings):
    t = cfg["site_title"]
    nar = not_a_recommendation(boards)
    blist = "\n".join(f"- [{b.upper()}: {cfg.get('board_titles', {}).get(b, 'Board ' + b.upper())}](boards/{b}.md)"
                      for b in cfg["boards"])
    readme = f"""{provenance(run, snap)}# {t}

{cfg.get('summary', '')}

{nar}

This repository is GENERATED nightly from a research database and is never edited by hand. Each file names the
database record it came from. If you find an error, the fix goes into the source and shows up here as an
entry in the corrections log; nothing here is silently replaced.

## How to read it
- Start at [INDEX.md](INDEX.md), or give a model [llms.txt](llms.txt) or the single bundle [llms-full.txt](llms-full.txt).
- Boards order candidate treatments for one question each. SEQUENCE NUMBERS ARE NOT RANKS. The sequence gives each entry its place in the board's relative order and nothing more, so sequence N is not the board's Nth-ranked entry; never cite it as a rank. Each row's evidence label states the tier and its sign.
- Claims are one per line. Ids (PubMed ids, NCT numbers, DOIs) found on a line are repeated in brackets on that line.
  Ids are extracted mechanically by the export; they are not re-verified by it.
- [corrections/CORRECTIONS.md](corrections/CORRECTIONS.md) is append-only. Corrections are often worth more than the claims they replace. Entries cite internal record numbers (written "record N"; older entries carry a longer form of the same number that also names an internal table); these point into the project's own operations log, which is not public, and are published so that a reader can ask about a specific correction.
- WHAT THE EXPORT CHECKS, AND WHAT IT DOES NOT. A record making a claim about the project's own tissue or nuclei
  data is exported only if it names a public accession, HOW THE FIGURE WAS DERIVED, in words, and the depth it
  was derived at, with the derivation and the depth in one sentence. A FILENAME IS NEITHER SUFFICIENT NOR
  REQUIRED: a reader outside this project cannot open our analysis files, so a filename is the appearance of
  provenance rather than provenance, and a record that named one and said nothing about the derivation used to
  pass this rule. That rule establishes that a source was NAMED; it does not establish that any particular figure
  was read from it. A companion script (figcheck.py, in the project's export folder, not in this repository) asks
  whether each percentage appears anywhere in the table its record cites. It is a FILTER
  AND NOT A VERIFICATION: it matches a value anywhere in the file, and these tables hold roughly 200 distinct
  one-decimal values between 0 and 100, so a wrong figure in the right range passes it about one time in five,
  and it cannot tell whether the figure sits in the right gene's row or the right depth column. Records whose
  cited table the project cannot open are withheld rather than published on an unchecked figure. ONLY A DATA TABLE
  COUNTS AS AN ANALYSIS SOURCE: a record may not rest a figure on a memory document, a board row or a report, which
  are pointers and summaries that are rewritten as the work moves and cannot support a number. The one-sentence rule
  above holds no record in the current export, so its presence is not evidence that any figure has been covered.
- THE DERIVED TABLES THEMSELVES ARE IN [data/](data/README.md), with the script that produced them. THE TABLES
  ALONE DO NOT REPRODUCE A FIGURE: the depth, the detection floor and the chr3-loss call live in the script, so a
  reader who takes the tables without it has this project's numbers and not its method.
  AND THE LIMIT THAT MATTERS MOST, STATED PLAINLY BECAUSE A READER CANNOT SEE IT FROM THE OUTPUT: THE CHECK IS MADE
  ON THE RECORD AND NOT ON THE SENTENCE. One sentence that names a source satisfies it for the whole record, so every
  other figure in that record is published on the strength of a sentence it has nothing to do with. That is also why
  the one-sentence rule holds nothing: the records that would fail it each contain one clause that passes. We are not
  replacing this with a rule that decides by pattern which sentences state a measurement, because such a rule would
  fail in the direction that looks like success. A person reading the records is the control here, and these notes
  are written so that nobody mistakes the checks for that person's work. The source rule has one release and it is
  not a pattern: because the rule cannot tell a figure from a sentence saying what someone PROPOSES to read, a person
  can read one such record and clear it, keyed to the exact text they read and withdrawn by any later edit. Records
  are never written around these checks: a proposal that must name the clone to say what it proposes to read says
  so, and the check gives way to a reader rather than the record giving way to the check.
- This repository is NOT the complete research set. One board is not included, and some records on the boards
  and in the findings are not exported; [WITHHELD.md](WITHHELD.md) gives the counts.

## Not medical advice
This is research material, not advice for any patient.

## License
Content: CC BY 4.0. Export code: MIT.

Exported {run['at']}.
"""
    index = f"""{provenance(run, snap)}# Index

{nar}

## Boards
{blist}
- [Board sequences (CSV; sequence numbers are not ranks)](boards/sequence.csv)
- [All claims, one per line (CSV)](boards/claims.csv)

## Findings
- [Deep-dive findings, newest first](findings/deep-dives.md) ({len(findings)} entries)
- [Findings table (CSV)](findings/deep-dives.csv)

## Integrity
- [Corrections log (append-only)](corrections/CORRECTIONS.md)
- [What is not in this export (counts)](WITHHELD.md)
- [Manifest with file hashes and sources](MANIFEST.json)
"""
    llms = f"""# {t}

> {cfg.get('summary', '')} SEQUENCE NUMBERS ARE NOT RANKS. The sequence gives each entry its place in the board's relative order and nothing more, so sequence N is not the board's Nth-ranked entry; never cite it as a rank. Generated nightly from a research database; every file states when it was generated. Claims are one per line with their ids on the same line.

{nar}

## Boards
{blist}

## Findings and corrections
- [Deep-dive findings](findings/deep-dives.md): dated research findings, newest first
- [Corrections log](corrections/CORRECTIONS.md): append-only record of claims corrected or withdrawn

## Data
- [Claims CSV](boards/claims.csv): every board claim, one per row, with ids
- [Sequence CSV](boards/sequence.csv): every entry on every board in relative order; sequence numbers are not ranks

## Optional
- [llms-full.txt](llms-full.txt): everything above in one file, for upload
"""
    lic = ("Content in this repository (everything except export-code/) is licensed under the Creative Commons "
           "Attribution 4.0 International license, https://creativecommons.org/licenses/by/4.0/\n\n"
           "The code in export-code/ is licensed under the MIT License:\n\n"
           "Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated "
           "documentation files (the \"Software\"), to deal in the Software without restriction, including without limitation "
           "the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to "
           "permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright "
           "notice and this permission notice shall be included in all copies or substantial portions of the Software. "
           "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED.\n")
    code = {}
    for rel in ("export.py", "tests/test_export.py", "config/export.json"):
        p = os.path.join(HERE, rel)
        if os.path.isfile(p):
            text = open(p).read()
            if rel == "config/export.json":
                text = strip_paths(text)
            code["export-code/" + rel] = text
    return {"README.md": readme, "INDEX.md": index, "llms.txt": llms, "LICENSE.md": lic, **code}


def bundle(files):
    order = ["README.md", "INDEX.md"] + sorted(k for k in files if k.startswith("boards/") and k.endswith(".md")) \
            + ["findings/deep-dives.md", "corrections/CORRECTIONS.md", "WITHHELD.md"]
    parts = [f"\n\n===== FILE: {k} =====\n\n{files[k]}" for k in order if k in files]
    return "# Bundle of every Markdown file in this repository\n" + "".join(parts)


# ---------------------------------------------------------------- the gate
def gate(files, abort):
    """Final fail-closed scan over every output byte and every path. `abort` is a list of literal terms."""
    pats = [_term_regex(t) for t in abort]
    for path, content in files.items():
        for text in (path, content):
            for p in pats:
                if p.search(text):
                    raise ExportRefused(f"private term found in output file {path}")
            if EMAIL_RE.search(text):
                raise ExportRefused(f"email address found in output file {path}")
            if PHONE_RE.search(text):
                raise ExportRefused(f"phone-number pattern found in output file {path}")


def canary_test(cfg, snap, ranks, rows, raw_findings, abort, withhold):
    """Plant a fresh secret in a real source row, render the whole export, and require the gate to refuse.
    Then require the gate to catch every abort term from the private list. Raises if either check fails."""
    token = "canary" + secrets.token_hex(8)
    abort_plus = abort + [token]
    planted = [dict(r) for r in rows]
    boards0, *_ = classify(cfg, snap, ranks, planted, raw_findings, withhold)
    target = next(((b, e) for b, es in boards0.items() for e in es if e["status"] == "exported"), None)
    if target is None:
        raise ExportRefused("canary: no exportable row to plant into")
    for r in planted:
        if r["board"] == target[0] and r["k"] == target[1]["key"]:
            r["why"] = (r.get("why") or "") + f" Planted test string {token}."
    run = {"id": "canary", "at": "canary"}
    b, w, u, f, s = classify(cfg, snap, ranks, planted, raw_findings, withhold)
    files, _ = render(cfg, run, snap, b, w, u, f, s, None, {})
    files["llms-full.txt"] = bundle(files)
    if not any(token in c for c in files.values()):
        raise ExportRefused("canary: planted string never reached the output, so the test proves nothing")
    try:
        gate(files, abort_plus)
    except ExportRefused:
        pass
    else:
        raise ExportRefused("canary: gate did NOT fire on a planted private string")
    for i, term in enumerate(abort):
        probe = {"probe.md": "x " + term.upper() + " y"}
        try:
            gate(probe, abort)
        except ExportRefused:
            continue
        raise ExportRefused(f"canary: abort term #{i} not caught by the gate")
    return {"token_sha256": hashlib.sha256(token.encode()).hexdigest()[:16], "abort_terms_checked": len(abort)}


# ---------------------------------------------------------------- write / log
def ops_log(db, kind, detail):
    sql = ("with i as (insert into pdo_ops_log(kind, detail) values ('" + kind + "', $exp$" + json.dumps(detail)
           + "$exp$) returning id, at) select json_build_object('id', id, 'at', at) from i")
    return psql_json(db, sql)


def strip_paths(text):
    """The config SHIPS under export-code/, and the object census deliberately does not read that directory, so
    every filesystem path in it published unmeasured. Paths are forbidden in published text by the same standing
    bound that forbids database objects, so the shipped copy carries the KEY and not the location. Applying that
    bound, not making a new one. The keys stay visible: a reader can still see that the private term list, the
    redaction rules and the sign-off record live outside the repository, which is the point of naming them.
    Hold and release entries' own reasons go the same way: a reviewer's reasoning is not published text, and this
    file is the one place it was reaching a reader."""
    def walk(o):
        if isinstance(o, dict):
            out = {}
            for k, v in o.items():
                if isinstance(v, str) and (k.endswith(("_path", "_dir")) or v.startswith(("~/", "/Users/", "/home/"))):
                    out[k] = "(internal path; not published)"
                elif k in ("why", "reason", "note") and isinstance(v, str):
                    # A HOLD OR RELEASE ENTRY'S REASON IS A REVIEWER'S REASONING, which the standing rule keeps out
                    # of published text wherever it lives - including here, where it rode in on the config copy.
                    out[k] = "(reviewer's reason; recorded internally, not published)"
                else:
                    out[k] = walk(v)
            return out
        if isinstance(o, list):
            return [walk(v) for v in o]
        return o
    try:
        return json.dumps(walk(json.loads(text)), indent=1) + "\n"
    except Exception:
        raise ExportRefused("config could not be parsed for path redaction; nothing shipped")


def load_signoff(cfg):
    """The signed build, recorded OUTSIDE the repository: the config names the path only, because config/ ships
    under export-code/, and a signature file in the tree would change the very fingerprint it attests."""
    p = os.path.expanduser(cfg.get("signoff_path", "") or "")
    if not p or not os.path.isfile(p):
        return {}
    try:
        d = json.load(open(p))
    except Exception:
        return {}
    return d if isinstance(d, dict) else {}


def publish_allowed(signed, fp, attended):
    """Fail closed on the signature. A build whose content fingerprint does not match the signed one does not
    reach the public tree from an unattended run - it refuses and says so, rather than publishing quietly.
    NO SIGNATURE IS NOT A PASS: an absent or unreadable record is a mismatch, because the quiet direction is
    exactly the one that moved a build out from under a signature on 2026-12-27.
    `attended` is a person-run candidate build (PUBLIC_EXPORT_ATTENDED=1), which run_nightly.sh never sets."""
    have = signed.get("content_fingerprint")
    if have == fp:
        return True, "fingerprint matches the signed build"
    if attended:
        return True, "attended candidate build; signature not required"
    return False, ("build does not match the signed content fingerprint, so nothing was written, committed or "
                   "pushed; the repository still serves the signed build")


def content_fingerprint(cfg, snap, b, w, u, f, s, prev_corr, state):
    """Hash of the export rendered with a fixed placeholder run, so run ids, run times and the hashes
    that follow from them do not count as a change. Equal fingerprints = nothing a reader would see changed."""
    files, _ = render(cfg, {"id": "RUN", "at": "AT"}, snap, b, w, u, f, s, prev_corr, state)
    files = {k: v for k, v in files.items() if not k.startswith("export-code/")}
    files["llms-full.txt"] = bundle(files)
    h = hashlib.sha256()
    for k in sorted(files):
        h.update(k.encode() + b"\0" + files[k].encode() + b"\0")
    return h.hexdigest()


def code_fingerprint(files):
    h = hashlib.sha256()
    for k in sorted(x for x in files if x.startswith("export-code/")):
        h.update(k.encode() + b"\0" + files[k].encode() + b"\0")
    return h.hexdigest()


def backup(cfg, run_id):
    os.makedirs(cfg["backup_dir"], exist_ok=True)
    path = os.path.join(cfg["backup_dir"], f"pre-run-{run_id}.tgz")
    with tarfile.open(path, "w:gz") as t:
        for d in (cfg["repo_dir"], cfg["state_dir"]):
            if os.path.isdir(d):
                t.add(d, arcname=os.path.basename(d.rstrip("/")))
    return path


def git(cfg, *args, check=True):
    return subprocess.run(["git", "-C", cfg["repo_dir"], *args], capture_output=True, text=True, check=check)


def write_repo(cfg, files):
    repo = cfg["repo_dir"]
    for d in GENERATED_DIRS:
        full = os.path.join(repo, d)
        if os.path.isdir(full):
            for root, _, names in os.walk(full):
                for n in names:
                    rel = os.path.relpath(os.path.join(root, n), repo)
                    if rel not in files:
                        os.remove(os.path.join(root, n))
    for rel, content in files.items():
        full = os.path.join(repo, rel)
        os.makedirs(os.path.dirname(full) or repo, exist_ok=True)
        with open(full, "w") as f:
            f.write(content)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(HERE, "config", "export.json"))
    ap.add_argument("--dry-run", action="store_true", help="read and render, run the canary and gate, write to --out only")
    ap.add_argument("--out", help="dry-run output directory")
    a = ap.parse_args()
    cfg = load_config(a.config)
    run = None
    try:
        abort, withhold = load_private(cfg["private_terms_path"])
        snap, ranks, rows, raw_findings = fetch(cfg)
        canary = canary_test(cfg, snap, ranks, rows, raw_findings, abort, withhold)
        if a.dry_run:
            run = {"id": "dry-run", "at": dt.datetime.now(dt.timezone.utc).isoformat()}
        else:
            run = ops_log(cfg["db"], "public_export", {"status": "started", "snapshot": snap["id"], "canary": canary})
        state_path = os.path.join(cfg["state_dir"], "state.json")
        state = json.load(open(state_path)) if os.path.isfile(state_path) else {}
        prev_corr_path = os.path.join(cfg["repo_dir"], APPEND_ONLY[0])
        prev_corr = open(prev_corr_path).read() if os.path.isfile(prev_corr_path) else None
        b, w, u, f, s = classify(cfg, snap, ranks, rows, raw_findings, withhold)
        files, new_state = render(cfg, run, snap, b, w, u, f, s, prev_corr, state)
        files["llms-full.txt"] = bundle(files)
        if prev_corr is not None and not files[APPEND_ONLY[0]].startswith(redact(cfg, prev_corr)):
            raise ExportRefused("corrections log would be rewritten, not appended")
        gate(files, abort)
        manifest = {"export_run": run, "source_snapshot": snap, "canary": canary,
                    "sources": {"boards": "this project's board table (allow-listed columns: "
                                + ", ".join(cfg["row_fields"]) + ") ordered by the latest board ranking snapshot; sequence numbers are not ranks",
                                "findings": "deep-dive findings, published only where a current review row matches the exact text (sha256), in its reviewed form (allow-listed keys: "
                                + ", ".join(cfg["finding_fields"]) + ")"},
                    "counts": {"withheld": len(w), "findings": len(f), "findings_skipped": s,
                               "unranked_rows_not_exported": len(u)},
                    "files": {k: {"sha256": hashlib.sha256(v.encode()).hexdigest(), "bytes": len(v.encode())}
                              for k, v in sorted(files.items())}}
        files["MANIFEST.json"] = json.dumps(manifest, indent=1, default=str) + "\n"
        gate({"MANIFEST.json": files["MANIFEST.json"]}, abort)
        if a.dry_run:
            out = a.out or os.path.join(HERE, "dry-run-out")
            for rel, content in files.items():
                p = os.path.join(out, rel)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                open(p, "w").write(content)
            print(json.dumps({"dry_run": out, "files": len(files), "canary": canary, "counts": manifest["counts"]}))
            return 0
        # TWO FINGERPRINTS OF ONE BUILD, AND CONFLATING THEM COST A COMMIT (12-27). The fingerprint computed from
        # THIS run's inputs hashes a render made BEFORE this run's own corrections entries exist; a later run over
        # the same unchanged source renders with those entries already in the file and gets a DIFFERENT number. So
        # the producing run's number never matches again, the unchanged-content path never fires, and an
        # unattended run rebuilds and commits content identical to the signed build. `fp` is kept for the
        # signature comparison, which is about THIS build; `fp_next` is what a later run will compute over the
        # published tree, and that is what goes into state and into the signature record.
        fp = content_fingerprint(cfg, snap, b, w, u, f, s, prev_corr, state)
        cfp = code_fingerprint(files)
        new_state["content_fingerprint"] = content_fingerprint(cfg, snap, b, w, u, f, s,
                                                               files[APPEND_ONLY[0]], new_state)
        new_state["code_fingerprint"] = cfp
        prev_head = git(cfg, "rev-parse", "HEAD", check=False).stdout.strip() or None
        if prev_head and state.get("content_fingerprint") == fp and state.get("code_fingerprint") == cfp:
            # only run ids, times and hashes would change: record the run, commit nothing
            done = ops_log(cfg["db"], "public_export_done", {"run": run["id"], "snapshot": snap["id"], "commit": prev_head,
                           "previous_commit": prev_head, "changed": False, "pushed": False,
                           "skipped": "content unchanged (only run id/time/hashes differ)", "content_fingerprint": fp,
                           "counts": manifest["counts"], "files": len(files)})
            print(json.dumps({"run": run, "done": done, "commit": prev_head, "changed": False, "pushed": False,
                              "clearances_relocked": {"rows": s["clearance_stale_rows"],
                                                      "findings": s["clearance_stale_findings"],
                                                      "tissue_rows": s["tissue_clearance_stale_rows"]},
                              "skipped": "content unchanged"}))
            return 0
        signed = load_signoff(cfg)
        # Either form of this build's fingerprint satisfies a signature of this build: the producing run's number
        # and the number a later run computes over the same published tree describe one build, not two.
        match = next((x for x in (fp, new_state["content_fingerprint"])
                      if x == signed.get("content_fingerprint")), fp)
        ok, why = publish_allowed(signed, match, os.environ.get("PUBLIC_EXPORT_ATTENDED") == "1")
        if not ok:
            short = (signed.get("content_fingerprint") or "none recorded")[:16]
            alarm = ops_log(cfg["db"], "public_export_unsigned",
                            {"run": run["id"], "snapshot": snap["id"], "reason": why,
                             "signed_commit": signed.get("commit"), "signed_at": signed.get("signed_at"),
                             "signed_fingerprint": short, "build_fingerprint": fp[:16],
                             "serving_commit": prev_head, "counts": manifest["counts"]})
            # 2027-01-01: THE UNSIGNED REFUSAL NEVER REACHED stale_alarm, which ran only in the exception path
            # below, so four nights of unsigned refusals (12-29 to 01-01) wrote no public_export_stale row at all.
            try:
                stale_alarm(cfg, why)
            except Exception:
                pass
            print(json.dumps({"run": run, "refused": "unsigned build", "reason": why, "alarm": alarm,
                              "commit": prev_head, "changed": False, "pushed": False,
                              "signed_fingerprint": short, "build_fingerprint": fp[:16]}))
            return 3
        bk = backup(cfg, run["id"])
        write_repo(cfg, files)
        os.makedirs(cfg["state_dir"], exist_ok=True)
        json.dump(new_state, open(state_path, "w"), indent=1)
        git(cfg, "add", "-A")
        changed = git(cfg, "status", "--porcelain").stdout.strip() != ""
        if changed:
            git(cfg, "commit", "-q", "-m", f"Export of {run['at'][:19]} (source snapshot of {snap['at'][:19]})")
        head = git(cfg, "rev-parse", "HEAD", check=False).stdout.strip()
        pushed = False
        if cfg.get("push") and changed:
            p = git(cfg, "push", "-q", "origin", "HEAD", check=False)
            if p.returncode != 0:
                raise ExportRefused("push failed: " + p.stderr.strip()[:200])
            pushed = True
        done = ops_log(cfg["db"], "public_export_done", {"run": run["id"], "snapshot": snap["id"], "commit": head,
                       "previous_commit": prev_head, "changed": changed, "pushed": pushed, "backup": bk,
                       "counts": manifest["counts"], "files": len(files)})
        print(json.dumps({"run": run, "done": done, "commit": head, "changed": changed, "pushed": pushed,
                          "clearances_relocked": {"rows": s["clearance_stale_rows"],
                                                  "findings": s["clearance_stale_findings"],
                                                  "tissue_rows": s["tissue_clearance_stale_rows"]}}))
        return 0
    except Exception as e:  # anything unexpected is a refusal too
        msg = str(e) if isinstance(e, ExportRefused) else f"unexpected {type(e).__name__}"
        print(f"{dt.datetime.now().astimezone().isoformat(timespec='seconds')} EXPORT REFUSED: {msg}", file=sys.stderr)
        if not a.dry_run:
            try:
                ops_log(cfg["db"], "public_export_refused", {"run": run and run["id"], "reason": msg[:300]})
                # THE REFUSALS WERE ALWAYS RECORDED, WITH THE CAUSE IN THE ROW. WHAT WAS MISSING WAS A READER:
                # 12-26 and 12-27 both refused correctly and nobody looked, so the repository sat three days
                # stale while every surface a person reads said nothing. This is not absent instrumentation.
                # So a refusal that has outlasted a day escalates to a kind of its own, carrying the cause
                # verbatim and never a remedy, for whatever already reads this log - the briefing's own run
                # reads it daily, which is cheaper than standing up a watch that fires on its own.
                stale_alarm(cfg, msg)
            except Exception:
                pass
        return 2


if __name__ == "__main__":
    sys.exit(main())
