"""Offline tests: no database. Run: python3 -I tests/test_export.py <path-to-export.py-dir>"""
import contextlib, io, csv
import json, os, sys, tempfile
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import export as ex

TERMS = "abort: Alicesecret\nabort: Zed Q\nwithhold: \\bhis\\b\nwithhold: \\bDuty Officer\\b\n"
cfg = {"db": "x", "boards": {"b1": "B1", "b7": "B7"}, "board_titles": {"b1": "One"},
       "row_fields": ["board", "k", "name", "level_label", "form", "why", "test", "ids", "updated_at"],
       "finding_fields": ["id", "date", "verdict", "line", "title", "text"], "site_title": "T", "summary": "S"}
snap = {"id": 1, "at": "2026-12-22T00:00:00Z"}
ranks = [{"axis": "B1", "rank": 1, "agent": "Drug A", "level": "human", "key": "drug a"},
         {"axis": "B1", "rank": 2, "agent": "Drug B", "level": "animal", "key": "drug b"},
         {"axis": "B7", "rank": 1, "agent": "Drug C", "level": "", "key": "drug c"}]
rows = [{"board": "b1", "k": "drug a", "name": "Drug A", "level_label": "human-VHL", "form": "oral",
         "why": "It lowered growth 0.35 to 0.08 per year (42610708). Second claim with no id.", "test": "Run X.",
         "ids": ["42610708"], "updated_at": "2026-12-22"},
        {"board": "b1", "k": "drug b", "name": "Drug B", "level_label": "animal", "form": "oral",
         "why": "Duty Officer R. Q. Placeholder of the Fictitious Example Institute approved this on their say.", "test": "", "ids": [], "updated_at": "2026-12-22"}]
finds = [{"ops_id": 9, "at": "2026-12-21T00:00:00", "detail": json.dumps({"id": "f1", "date": "2026-12-21",
          "verdict": "Corrected", "line": "L", "title": "WITHDRAWN: x", "text": "A corrected claim (12345678).", "secret": "XQZUNLISTED"}) + " [trailing]", "review": "publish_unchanged"},
         {"ops_id": 10, "at": "2026-12-21T01:00:00", "detail": "not json", "review": "publish_unchanged"}]

with tempfile.NamedTemporaryFile("w", delete=False) as f:
    f.write(TERMS)
abort, withhold = ex.load_private(f.name)

def run(prev=None, state=None, rws=rows):
    b, w, u, fi, s = ex.classify(cfg, snap, ranks, rws, finds, withhold)
    files, st = ex.render(cfg, {"id": 5, "at": "2026-12-22T01:00:00"}, snap, b, w, u, fi, s, prev, state or {})
    files["llms-full.txt"] = ex.bundle(files)
    files = {k: v for k, v in files.items() if not k.startswith("export-code/")}  # the code copy holds these fixtures
    return files, st, w, s

# 1 canary fires end to end and every abort term is caught
c = ex.canary_test(cfg, snap, ranks, rows, finds, abort, withhold)
assert c["abort_terms_checked"] == 2, c
# 2 personal row withheld, its text absent everywhere
files, st, w, s = run()
assert any(x["board"] == "b1" and x["rank"] == 2 for x in w)
assert not any("approved this on their say" in v for v in files.values())
# 2b no re-identification channel: withheld agent absent from order, no gap, WITHHELD.md counts only
assert "Drug B" not in files["boards/b1.md"] and "Drug B" not in files["boards/sequence.csv"]
assert "| 1 | Drug A |" in files["boards/b1.md"] and "| 2 |" not in files["boards/b1.md"].split("(sequence 1, not a rank)")[0]
assert "| B1 | 1 |" in files["WITHHELD.md"]
assert all(l.count("|") == 3 for l in files["WITHHELD.md"].splitlines() if l.startswith("|"))  # board + count only
# 3 allow-list: unlisted finding key never exported; unparseable finding skipped
assert not any("XQZUNLISTED" in v for v in files.values()) and s["unparseable"] == 1
# 4 one claim per line with id on same line; splitter keeps decimals
b1 = files["boards/b1.md"]
assert "- It lowered growth 0.35 to 0.08 per year (42610708). [42610708]" in b1, b1
# 5 gate passes clean output and refuses a planted term that slipped past withholding
ex.gate(files, abort)
bad = dict(files); bad["boards/b1.md"] += "\nzed q\n"
try:
    ex.gate(bad, abort); raise SystemExit("FAIL: gate missed planted term")
except ex.ExportRefused:
    pass
# 6 corrections append-only and change-detected
prev = files["corrections/CORRECTIONS.md"]
assert "finding f1" in prev
rows2 = [dict(rows[0], level_label="mechanistic-only", why="Changed text.")] + rows[1:]
files2, st2, _, _ = run(prev, st, rows2)
assert files2["corrections/CORRECTIONS.md"].startswith(prev)
assert "evidence label was: human-VHL; now: mechanistic-only" in files2["corrections/CORRECTIONS.md"]
assert files2["corrections/CORRECTIONS.md"].count("finding f1") == 1
# 7 missing private list refuses
try:
    ex.load_private("/nonexistent"); raise SystemExit("FAIL")
except ex.ExportRefused:
    pass
# 8 email in output refused
try:
    ex.gate({"a.md": "mail x" + "@" + "y.org"}, abort); raise SystemExit("FAIL")
except ex.ExportRefused:
    pass
# 9 the bundle is built from the exported files and the manifest-to-be covers it
assert files["llms-full.txt"] == ex.bundle({k: v for k, v in files.items() if k != "llms-full.txt"})
# 10 every board file and llms.txt carries the not-a-rank caveat
for k in [k for k in files if k.startswith("boards/") and k.endswith(".md")] + ["llms.txt", "README.md"]:
    assert "SEQUENCE NUMBERS ARE NOT RANKS" in files[k], k
# 11 content fingerprint ignores run id/time but sees a text change
b_, w_, u_, fi_, s_ = ex.classify(cfg, snap, ranks, rows, finds, withhold)
fpa = ex.content_fingerprint(cfg, snap, b_, w_, u_, fi_, s_, None, {})
fa, _ = ex.render(cfg, {"id": 5, "at": "2026-12-22T01:00:00"}, snap, b_, w_, u_, fi_, s_, None, {})
fb, _ = ex.render(cfg, {"id": 6, "at": "2026-12-23T03:30:00"}, snap, b_, w_, u_, fi_, s_, None, {})
assert fa != fb  # the raw files do differ by run id
assert fpa == ex.content_fingerprint(cfg, snap, b_, w_, u_, fi_, s_, None, {})
rows2 = [dict(rows[0], test="Run Y."), rows[1]]
b2, w2, u2, f2, s2 = ex.classify(cfg, snap, ranks, rows2, finds, withhold)
assert fpa != ex.content_fingerprint(cfg, snap, b2, w2, u2, f2, s2, None, {})
# 12 approval_provenance (and the other internal columns) can never be exported
for bad_fields in (cfg["row_fields"] + ["approval_provenance"], cfg["row_fields"] + ["*"], ["board", "k, approval_provenance"]):
    try:
        ex.check_row_fields(bad_fields); raise SystemExit(f"FAIL: row_fields accepted {bad_fields}")
    except ex.ExportRefused:
        pass
real_cfg = os.path.join(os.path.dirname(os.path.abspath(ex.__file__)), "config", "export.json")
if os.path.isfile(real_cfg):
    rf = json.load(open(real_cfg))["row_fields"]
    assert "approval_provenance" not in rf and all(c not in rf for c in ex.NEVER_EXPORT_COLUMNS), rf
seen_sql = []
_orig = ex.psql_json
def _fake(db, sql):
    seen_sql.append(sql)
    if "cso_repurposing_2_0" in sql: return [dict(snap, axes_present=["B1", "B7"], row_counts={"B1": 2, "B7": 1})]
    if "jsonb_each" in sql: return ranks
    if "pdo_brief_board_rows" in sql:
        return [dict(r, approval_provenance="PROVTOKENZQX approved by Duty Officer R. Q. Placeholder", note="NOTETOKENZQX") for r in rows]
    return finds
ex.psql_json = _fake
try:
    s12, rk12, rw12, f12 = ex.fetch(cfg)
finally:
    ex.psql_json = _orig
row_sql = [q for q in seen_sql if "pdo_brief_board_rows" in q][0]
assert "approval_provenance" not in row_sql and "*" not in row_sql and " note" not in row_sql, row_sql
assert all("approval_provenance" not in r and "note" not in r for r in rw12)
b12, w12, u12, fi12, sk12 = ex.classify(cfg, snap, ranks, rw12, f12, withhold)
out12, _ = ex.render(cfg, {"id": 7, "at": "2026-12-22T02:00:00"}, snap, b12, w12, u12, fi12, sk12, None, {})
out12["llms-full.txt"] = ex.bundle(out12)
assert not any(("PROVTOKENZQX" in v or "NOTETOKENZQX" in v) for k, v in out12.items() if not k.startswith("export-code/"))  # the code copy holds this test
assert not any("approval_provenance" in v for k, v in out12.items() if not k.startswith("export-code/"))
# 13 every position without row text carries the no-assessment line, in the board file and the CSV
ranks13 = ranks + [{"axis": "B1", "rank": 3, "agent": "Drug Z", "level": "", "key": "drug z"},
                   {"axis": "B1", "rank": 4, "agent": "Drug Y", "level": "", "key": "drug y"}]
b13, w13, u13, fi13, sk13 = ex.classify(cfg, snap, ranks13, rows, finds, withhold)
out13, _ = ex.render(cfg, {"id": 8, "at": "2026-12-22T03:00:00"}, snap, b13, w13, u13, fi13, sk13, None, {})
no_text = sum(e["row"] is None for bd in b13.values() for e in ex.public_order(bd))
assert no_text == 3, no_text   # Drug C on B7, Drug Z and Drug Y on B1
assert sum(v.count(ex.NO_TEXT_LINE) for k, v in out13.items() if k.startswith("boards/") and k.endswith(".md")) == no_text
import csv as _csv, io as _io
seq = list(_csv.DictReader(_io.StringIO(out13["boards/sequence.csv"])))
assert sum(r["assessment_note"] == ex.NO_TEXT_LINE for r in seq) == no_text
assert all((r["assessment_note"] == ex.NO_TEXT_LINE) == (r["row_text_in_export"] == "no") for r in seq)
# 14 the not-a-recommendation statement, with the true no-assessment count, reaches README, INDEX, llms.txt and the bundle
fm13 = ex.front_matter(cfg, {"id": 8, "at": "x"}, snap, b13, fi13)
nar = ex.not_a_recommendation(b13)
assert f" {no_text} board positions carry no written assessment" in nar
for name in ("README.md", "INDEX.md", "llms.txt"):
    assert nar in fm13[name], name
bundle13 = ex.bundle({**out13, **{k: v for k, v in fm13.items() if not k.startswith("export-code/")}})
assert "RESEARCH CANDIDATES, NOT CLINICAL ADVICE" in bundle13
assert bundle13.count(ex.NO_TEXT_LINE) >= no_text
# 15 findings: reviewed text replaces source text; withheld-at-review and unreviewed findings never export (fail closed)
def fd(i, txt, review, **o):
    return dict({"ops_id": i, "at": f"2026-12-20T0{i % 10}:00:00", "review": review,
                 "detail": json.dumps({"id": f"g{i}", "date": "2026-12-20", "verdict": "V", "line": "L",
                                       "title": f"T{i}", "text": txt})}, **o)
finds15 = [fd(21, "ORIGTOKENAAA stays out.", "publish_with_overrides", o_text="Reviewed claim REVTOKENBBB.", o_title="New title"),
           fd(22, "WITHHELDTOKENCCC.", "withhold", wclass="single_person_data"),
           fd(25, "UNPARSETOKENFFF.", "withhold", wclass="unparseable_source"),
           fd(23, "UNREVIEWEDTOKENDDD.", None),
           fd(24, "Plain claim KEEPTOKENEEE.", "publish_unchanged")]
b15, w15, u15, fi15, sk15 = ex.classify(cfg, snap, ranks, rows, finds15, withhold)
assert sk15["withheld_by_review"] == 1 and sk15["awaiting_review"] == 1 and sk15["unparseable"] == 1 and len(fi15) == 2, sk15
out15, _ = ex.render(cfg, {"id": 9, "at": "x"}, snap, b15, w15, u15, fi15, sk15, None, {})
out15["llms-full.txt"] = ex.bundle(out15)
pub = {k: v for k, v in out15.items() if not k.startswith("export-code/")}
for tok in ("ORIGTOKENAAA", "WITHHELDTOKENCCC", "UNREVIEWEDTOKENDDD", "UNPARSETOKENFFF", "g22", "g25"):
    assert not any(tok in v for v in pub.values()), tok
assert "REVTOKENBBB" in pub["findings/deep-dives.md"] and "KEEPTOKENEEE" in pub["findings/deep-dives.md"]
assert "New title" in pub["findings/deep-dives.md"]
assert "superseded by a later correction 0, withheld at review 1, awaiting review 1, privacy rule 0, claims tissue or nuclei data without naming a public source, how the figure was derived and the depth it was derived at 0, held back for revision 0, unparseable 1" in pub["WITHHELD.md"], pub["WITHHELD.md"]
assert "| data about an individual | 1 |" in pub["WITHHELD.md"] and "single_person_data" not in pub["WITHHELD.md"]
fsql = [q for q in seen_sql if "pdo_public_finding_overrides" in q][0]
assert all(c not in fsql for c in ("reason", "edits", "review_ref")), fsql
assert "superseded_at is null" in fsql and "sha256" in fsql
# 16 an explicit (ops_id, sha256) release lets one caught finding through; a different sha stays withheld
f16 = [fd(31, "His group replicated it.", "publish_unchanged", sha="aa"), fd(32, "His group again.", "publish_unchanged", sha="bb")]
cfg16 = dict(cfg, release_findings=[{"ops_id": 31, "sha256": "aa"}, {"ops_id": 32, "sha256": "zz"}])
b16, w16, u16, fi16, sk16 = ex.classify(cfg16, snap, ranks, rows, f16, withhold)
assert [x["ops_id"] for x in fi16] == [31] and sk16["withheld"] == 1, (fi16, sk16)
b16, w16, u16, fi16, sk16 = ex.classify(cfg, snap, ranks, rows, f16, withhold)
assert fi16 == [] and sk16["withheld"] == 2
# 17 a row with no why and no test is a textless position, whatever else it carries
rows17 = [dict(rows[0], why="", test="  ")] + rows[1:]
b17, w17, u17, fi17, sk17 = ex.classify(cfg, snap, ranks, rows17, finds, withhold)
e17 = [e for e in b17["b1"] if e["rank"] == 1][0]
assert e17["row"] is None and e17["status"] == "no_text", e17
out17, _ = ex.render(cfg, {"id": 10, "at": "x"}, snap, b17, w17, u17, fi17, sk17, None, {})
assert ex.NO_TEXT_LINE in out17["boards/b1.md"]
# 18 a finding superseded by a newer row never publishes; the newer row publishes only once reviewed
def fds(i, txt, review, sup=None):
    d = {"id": "slug-x", "date": "2026-12-22", "verdict": "Corrected", "line": "L", "title": f"T{i}", "text": txt}
    if sup is not None: d = {"id": "slug-x", "supersedes": sup, **{k: v for k, v in d.items() if k != "id"}}
    return {"ops_id": i, "at": f"2026-12-22T0{i % 10}:00:00", "review": review, "detail": json.dumps(d)}
old18, new18 = fds(41, "OLDWRONGTOKEN.", "publish_unchanged"), fds(42, "NEWRIGHTTOKEN.", None, sup=41)
_, _, _, fi18, sk18 = ex.classify(cfg, snap, ranks, rows, [old18, new18], withhold)
assert fi18 == [] and sk18["superseded"] == 1 and sk18["awaiting_review"] == 1, sk18
_, _, _, fi18, sk18 = ex.classify(cfg, snap, ranks, rows, [old18, dict(new18, review="publish_unchanged")], withhold)
assert [x["ops_id"] for x in fi18] == [42] and sk18["superseded"] == 1, sk18
_, _, _, fi18, sk18 = ex.classify(cfg, snap, ranks, rows, [old18, fds(43, "X.", None, sup=["41"])], withhold)
assert sk18["superseded"] == 1 and fi18 == []
# 19 a tissue/nuclei claim with no public accession in the same record is withheld; naming one releases it;
#    a proposed test on archived tissue in general is not a claim
for txt, out in (("Our own nuclei put CA12 at 46 per cent.", False), ("MET is 54 per cent in the chr3-loss tumour clone.", False),
                 ("Stain IL6R on the banked block.", False), ("Our own nuclei (GSE214906) put CA12 at 46 per cent.", False),
                 # a filename and a depth no longer satisfy it: the record must say HOW the figure was derived
                 ("Our own nuclei (GSE214906, two_clone_de_depthmatched.tsv, 2,881 UMI) put CA12 at 46 per cent.", False),
                 ("Our own nuclei (GSE214906, detection rates at 2,881 UMI) put CA12 at 46 per cent.", True),
                 ("Our own nuclei (GSE214906, raw per-nucleus detection, no downsampling) put CA12 at 46.", True),
                 ("Our own nuclei (GSE214906, detection rates) put CA12 at 46 per cent.", False),
                 ("Our own nuclei (detection rates at 2,881 UMI) put CA12 at 46 per cent.", False),
                 ("Our own nuclei (GSE214906, two_clone_de_depthmatched.tsv) put CA12 at 46 per cent.", False),
                 ("Our own nuclei (GSE214906, x-reads.tsv; raw detection rates, no downsampling) put CA12 at 46.", True),
                 ("Stain IL6R on archived blocks, compartments scored separately.", True)):
    assert ex.unsourced_tissue_claim(txt) != out, txt
rows19 = [dict(rows[0], why="Our own nuclei put MET at 54 per cent.")] + rows[1:]
b19, w19, u19, fi19, sk19 = ex.classify(cfg, snap, ranks, rows19, [fd(51, "Our own nuclei say so.", "publish_unchanged"),
                                                                   fd(52, "GSE214906 nuclei (detection rates, 2,881 UMI) say so; our own nuclei agree.", "publish_unchanged")], withhold)
assert any(x["kind"] == "tissue_unsourced" and x["rank"] == 1 for x in w19) and sk19["tissue_unsourced"] == 1
assert [x["ops_id"] for x in fi19] == [52]
o19, _ = ex.render(cfg, {"id": 11, "at": "x"}, snap, b19, w19, u19, fi19, sk19, None, {})
assert "Of these board entries, 1 is withheld because the row claims tissue" in o19["WITHHELD.md"]
assert "MET at 54" not in o19["boards/b1.md"]
# 20 rows and findings held by name, and an unpinned analysis table never counts as a source
good = "Our own nuclei (GSE214906, a.tsv, detection rates at 2,881 UMI) put CA12 at 46 per cent."
assert not ex.unsourced_tissue_claim(good) and ex.unsourced_tissue_claim(good, ("A.TSV",))
rows20 = [dict(rows[0], why=good)] + rows[1:]
cfg20 = dict(cfg, hold_rows=[{"board": "b1", "k": "drug a", "why": "t"}], hold_findings=[{"ops_id": 61}])
b20, w20, u20, fi20, sk20 = ex.classify(cfg20, snap, ranks, rows20, [fd(61, "Plain.", "publish_unchanged"), fd(62, "Plain.", "publish_unchanged")], withhold)
assert any(x["kind"] == "held" and x["rank"] == 1 for x in w20) and [x["ops_id"] for x in fi20] == [62] and sk20["held"] == 1 and sk20["tissue_unsourced"] == 0
b20, w20, u20, fi20, sk20 = ex.classify(dict(cfg, unpinned_tables=["a.tsv"]), snap, ranks, rows20, [], withhold)
assert any(x["kind"] == "tissue_unsourced" and x["rank"] == 1 for x in w20)
b20, w20, u20, fi20, sk20 = ex.classify(cfg, snap, ranks, rows20, [], withhold)
assert not any(x["rank"] == 1 and x["board"] == "b1" for x in w20)
# 21 a row caught by the private-term rule is released only for its exact reviewed text
rt = ex.record_text(rows[1], cfg["row_fields"])
sha = ex.hashlib.sha256(rt.encode()).hexdigest()
b21, w21, *_ = ex.classify(dict(cfg, release_rows=[{"board": "b1", "k": "drug b", "sha256": sha}]), snap, ranks, rows, [], withhold)
assert not any(x["board"] == "b1" and x["rank"] == 2 for x in w21)
rows21 = [rows[0], dict(rows[1], test="Edited later.")]
b21, w21, *_ = ex.classify(dict(cfg, release_rows=[{"board": "b1", "k": "drug b", "sha256": sha}]), snap, ranks, rows21, [], withhold)
assert any(x["board"] == "b1" and x["rank"] == 2 and x["kind"] == "clearance_stale" for x in w21)
rows21 = [rows[0], dict(rows[1], why="Duty Officer R. Q. Placeholder of the Fictitious Example Institute approved this on their say. Our own nuclei agree.")]
rt2 = ex.record_text(rows21[1], cfg["row_fields"]); sha2 = ex.hashlib.sha256(rt2.encode()).hexdigest()
b21, w21, *_ = ex.classify(dict(cfg, release_rows=[{"board": "b1", "k": "drug b", "sha256": sha2}]), snap, ranks, rows21, [], withhold)
assert any(x["board"] == "b1" and x["rank"] == 2 and x["kind"] == "tissue_unsourced" for x in w21)

# 22 the derivation and the depth must sit in ONE clause: stating them in separate sentences does not say which
# analysis the depth belongs to
same = "Our own nuclei (GSE214906, detection rates, downsampled to 2,881 UMI) put CA12 at 46 per cent."
apart = "Our own nuclei put CA12 at 46 per cent, as detection rates (GSE214906). The rebuild was downsampled to 2,881 UMI."
assert not ex.unsourced_tissue_claim(same)
assert ex.unsourced_tissue_claim(apart)

# 23 a retracted clearance is its own stated reason, counted, and distinct from a never-cleared personal reference
rt23 = ex.record_text(rows[1], cfg["row_fields"])
sha23 = ex.hashlib.sha256(rt23.encode()).hexdigest()
cfg23 = dict(cfg, release_rows=[{"board": "b1", "k": "drug b", "sha256": sha23}])
rows23 = [rows[0], dict(rows[1], test="Edited after the reading.")]
b23, w23, u23, fi23, sk23 = ex.classify(cfg23, snap, ranks, rows23, [], withhold)
assert sum(x["kind"] == "clearance_stale" for x in w23) == 1
assert sum(x["kind"] == "row_text" for x in w23) == 0
assert sk23["clearance_stale_rows"] == 1 and sk23["clearance_stale_findings"] == 0
o23, _ = ex.render(cfg23, {"id": 23, "at": "x"}, snap, b23, w23, u23, fi23, sk23, None, {})
assert "re-locked because the record's text was edited after that reading" in o23["WITHHELD.md"]
assert "This run re-locked 1 board entry and 0 findings this way." in o23["WITHHELD.md"]
# and a row that was never cleared is still counted as a personal reference, not as a retracted clearance
b23b, w23b, _, _, sk23b = ex.classify(cfg, snap, ranks, rows23, [], withhold)
assert sum(x["kind"] == "row_text" for x in w23b) == 1 and sk23b["clearance_stale_rows"] == 0
# a finding whose reviewed text changed is counted the same way
f23 = fd(71, "Duty Officer R. Q. Placeholder of the Fictitious Example Institute approved this on their say.", "publish_unchanged")
cfgf = dict(cfg, release_findings=[{"ops_id": 71, "sha256": "stale-hash"}])
_, _, _, fi23c, sk23c = ex.classify(cfgf, snap, ranks, rows, [f23], withhold)
assert sk23c["clearance_stale_findings"] == 1 and [x["ops_id"] for x in fi23c] == []

# 24 the tissue rule has a reader-keyed release: one row, one text, withdrawn by any edit, never by a pattern
rows24 = [dict(rows[0], why="We propose to read the chr3-loss tumour clone in clustered single-nucleus data."), rows[1]]
b24, w24, u24, fi24, sk24 = ex.classify(cfg, snap, ranks, rows24, [], withhold)
assert any(x["kind"] == "tissue_unsourced" and x["rank"] == 1 for x in w24)
rt24 = ex.record_text(rows24[0], cfg["row_fields"])
sha24 = ex.hashlib.sha256(rt24.encode()).hexdigest()
cfg24 = dict(cfg, release_tissue=[{"board": "b1", "k": "drug a", "sha256": sha24, "why": "read; proposal, no figure"}])
b24, w24, u24, fi24, sk24 = ex.classify(cfg24, snap, ranks, rows24, [], withhold)
assert not any(x["board"] == "b1" and x["rank"] == 1 for x in w24)
assert sk24["tissue_clearance_stale_rows"] == 0
# an edit to the cleared text withdraws the reading and names its own reason
rows24b = [dict(rows24[0], test="Added after the reading. Our own nuclei say so."), rows[1]]
b24, w24, u24, fi24, sk24 = ex.classify(cfg24, snap, ranks, rows24b, [], withhold)
assert any(x["kind"] == "tissue_clearance_stale" and x["rank"] == 1 for x in w24)
assert sk24["tissue_clearance_stale_rows"] == 1
o24, _ = ex.render(cfg24, {"id": 24, "at": "x"}, snap, b24, w24, u24, fi24, sk24, None, {})
assert "No release of either kind is ever granted by a pattern" in o24["WITHHELD.md"]
assert "this run withdrew 1 of them" in o24["WITHHELD.md"]
# a release never reaches another row, and never the privacy rule
rows24c = [dict(rows24[0]), dict(rows[1], why="Our own nuclei put MET at 54 per cent.")]
b24, w24, *_ = ex.classify(cfg24, snap, ranks, rows24c, [], withhold)
assert any(x["kind"] == "tissue_unsourced" and x["rank"] == 2 for x in w24)
# 25 THE GATE'S VOCABULARY IS PART OF THE GATE. The form this project actually writes its derivations in must
# pass; two correctly repaired records were withheld on 2026-12-23 because none of the gate's phrases matched
# "the share of nuclei in which the gene is detected". And the depth words alone must still NOT satisfy the
# derivation half, or a sentence that states only its depth would satisfy the whole rule by itself.
house = ("SOURCE, DERIVED IN WORDS AND AT BOTH DEPTHS: from the public deposited hemangioblastoma single-nucleus "
         "data GSE214906, the chr3-loss clone is the 143 tumour and pericyte-cluster nuclei whose chr3 dosage z "
         "falls below -1.5, each percentage being the share of nuclei in which the gene is detected after both "
         "sides were binomially thinned to 2,881 UMI, seed 0, and again to 4,937 UMI.")
assert not ex.unsourced_tissue_claim(house)
assert ex.unsourced_tissue_claim("Our own nuclei put CA12 at 46 per cent (GSE214906). Both sides were "
                                 "binomially thinned to 2,881 UMI, seed 0.")
assert ex.unsourced_tissue_claim("Our own nuclei put CA12 at 46 per cent, downsampled to 2,881 UMI (GSE214906).")

# 26 A SLUG IS PUBLISHED TEXT. deep-dives.md, deep-dives.csv and llms-full.txt all print the finding id, so a
# slug rewritten in the review layer must reach the output; on 2026-12-23 a slug carrying a living person's name
# survived the repair of the sentence it came from, because the export read the id out of the ops_log alone.
raw26 = [{"ops_id": 999001, "at": "2026-12-19T00:00:00-05:00", "sha": "x" * 64,
          "detail": '{"id": "sid-no-prrt-ever-given-to-an-hb", "date": "2026-12-19", "verdict": "Caveat", '
                    '"line": "L", "title": "T", "text": "A published report says so (35319492)."}',
          "review": "publish_with_overrides", "wclass": None, "o_title": None, "o_line": None, "o_text": None,
          "o_slug": "no-prrt-ever-given-to-an-hb"}]
*_, f26, s26 = ex.classify(cfg, snap, ranks, [], raw26, withhold)
assert [x["id"] for x in f26] == ["no-prrt-ever-given-to-an-hb"], f26
raw26b = [dict(raw26[0], o_slug=None)]
*_, f26b, _ = ex.classify(cfg, snap, ranks, [], raw26b, withhold)
assert [x["id"] for x in f26b] == ["sid-no-prrt-ever-given-to-an-hb"], f26b

# 27 WE GENERATE THE HEADER, SO NO PASS THAT READ ENTRIES EVER READ IT. It carried our export-run and
# source-snapshot record ids - internal identifiers of the kind the finding-text rule keeps out of published text
# - and the sequence preamble announced to a public reader that records are withheld, which invites the one
# question an aggregate count is meant to close. Neither is reachable from any row, so only an output-level test
# holds them out.
o27, _ = ex.render(cfg, {"id": 987654, "at": "2026-12-23T02:30:00-05:00"},
                   {"id": 123456, "at": "2026-12-23T01:00:00-05:00"},
                   {"b1": []}, [], [], [], {"unparseable": 0, "withheld": 0, "withheld_by_review": 0,
                   "awaiting_review": 0, "superseded": 0, "tissue_unsourced": 0, "held": 0, "review_classes": {},
                   "clearance_stale_rows": 0, "clearance_stale_findings": 0, "tissue_clearance_stale_rows": 0},
                   None, {})
for name, body in o27.items():
    if name.startswith("export-code/"):   # the shipped copy of this suite contains the fixture ids above
        continue
    assert "987654" not in body and "123456" not in body, name
    assert "record 9" not in body and "record 1" not in body, name
    assert "are withheld from this export" not in body or name == "WITHHELD.md", name

# 28 A SNAPSHOT MISSING A CONFIGURED BOARD'S AXIS REFUSES THE WHOLE EXPORT, and says what it saw.
# 2026-12-27: payload 324000 declared axes_full true and row_counts B7 92 while carrying no B7 axis, and the
# export published a B7 page reading "0 entries carry row text here" for a board holding 16 assessed rows.
# An empty board page is FALSE PROVENANCE, not a missing record, so this fails closed like every other gate.
cands28 = [{"id": 99, "at": "2026-12-27T07:42:10", "axes_present": ["B1"], "row_counts": {"B1": 2, "B7": 92}},
           {"id": 98, "at": "2026-12-26T07:35:24", "axes_present": ["B1", "B7"], "row_counts": {"B1": 2, "B7": 1}}]
gap28 = ex.snapshot_axis_gap(cfg, cands28[0])
assert [g["board"] for g in gap28] == ["b7"] and gap28[0]["declared"] == 92, gap28
assert ex.snapshot_axis_gap(cfg, cands28[1]) == [], "a complete snapshot must read as complete"
_o28 = ex.psql_json
ex.psql_json = lambda db, sql: cands28
try:
    try:
        ex.pick_snapshot(cfg, "x")
        raise SystemExit("28 FAILED: an axis gap must refuse")
    except ex.ExportRefused as e:
        assert "B7" in str(e) and "92" in str(e) and "99" in str(e), str(e)
    # 29 THE LEVER IS A PERSON'S DECISION AND IT PUBLISHES ITS REASON. It falls back to the newest COMPLETE
    # snapshot - never to publishing the gap - and the fallback is written into the board pages and WITHHELD.md,
    # because a reader cannot tell a carried-forward order from a current one unless the file says so.
    cfg29 = dict(cfg, allow_snapshot_axis_gap=True)
    s29 = ex.pick_snapshot(cfg29, "x")
    assert s29["id"] == 98 and "B7" in s29["gap_note"] and "92" in s29["gap_note"], s29
    assert "row text is current" in s29["gap_note"], s29
    b29, w29, u29, fi29, sk29 = ex.classify(cfg29, s29, ranks, rows, finds, withhold)
    out29, _ = ex.render(cfg29, {"id": 29, "at": "2026-12-27T12:00:00"}, s29, b29, w29, u29, fi29, sk29, None, {})
    assert s29["gap_note"] in out29["boards/b1.md"] and s29["gap_note"] in out29["WITHHELD.md"]
    # and with no complete snapshot in reach it refuses even with the lever on
    ex.psql_json = lambda db, sql: [cands28[0]]
    try:
        ex.pick_snapshot(cfg29, "x")
        raise SystemExit("29 FAILED: no complete snapshot must still refuse")
    except ex.ExportRefused as e:
        assert "covers every configured board" in str(e), str(e)
finally:
    ex.psql_json = _o28

# 30 NO FINDING CARRIES ITS INTERNAL RECORD ID. Lines about a finding speak to a reader; CORRECTIONS.md is the
# audit trail and keeps its own ids by ruling. Fixture ops_id 9 must not reach any output outside export-code/.
f30, _, _, _ = run()
assert "Finding id: f1" in f30["findings/deep-dives.md"], "the public slug must stay"
for k, v in f30.items():
    assert "record: 9" not in v and "record: 10" not in v, k
assert "recorded 2026-12-21T00:00:00" in f30["findings/deep-dives.md"]
# and not as a CSV column either: until 2027-01-01 deep-dives.csv carried source_ops_id, which the prose check
# above could not see. Check the header AND that no data row carries the fixture ops ids as a field.
_h30 = f30["findings/deep-dives.csv"].splitlines()
assert _h30[0] == "date,finding_id,verdict,line,title,ids,export_run", _h30[0]
for _r30 in csv.reader(_h30[1:]):
    assert "9" not in _r30[:-1] and "10" not in _r30[:-1], _r30


# 31 A REFUSAL THAT HAS OUTLASTED A DAY ESCALATES, CARRYING THE CAUSE AND NOT A REMEDY. The 12-26 and 12-27
# refusals were recorded correctly with the cause in the row and nobody read them, so the repository sat three
# days stale while looking fine. Under 26 hours it must stay SILENT: a daily all-clear is noise, and noise is
# how a real alarm gets ignored.
logged31 = []
_o31, _g31, _l31 = ex.psql_json, ex.git, ex.ops_log
class _P31:
    stdout = "abc1234\n"
try:
    ex.git = lambda cfg, *a, **k: _P31()
    ex.ops_log = lambda db, kind, detail: logged31.append((kind, detail))
    ex.psql_json = lambda db, sql: ({"hours": 0.4, "last_success": "2026-12-27 12:13:54"} if "json_build_object" in sql else 0)
    assert ex.stale_alarm(cfg, "a reason") is None and logged31 == [], "fresh success must stay silent"
    ex.psql_json = lambda db, sql: ({"hours": 57.2, "last_success": "2026-12-24 03:30:10"} if "json_build_object" in sql else 2)
    with contextlib.redirect_stderr(io.StringIO()):   # 2027-01-01: this print read as a real alarm in the nightly log
        e31 = ex.stale_alarm(cfg, "rank snapshot 324000 carries no axis for B7")
    assert logged31 and logged31[0][0] == "public_export_stale", logged31
    assert e31["reason"].startswith("rank snapshot 324000"), e31          # the cause, verbatim
    assert e31["hours_since_last_success"] == 57.2 and e31["refusals_since"] == 2, e31
    assert e31["repo_still_on_commit"] == "abc1234", e31                  # what a reader is still being served
    # 40 THE REFUSAL COUNT INCLUDES UNSIGNED REFUSALS, which are the class that actually ran for four nights
    _sql40 = []
    ex.psql_json = lambda db, sql: (_sql40.append(sql) or ({"hours": 30.0, "last_success": "x"} if "json_build_object" in sql else 4))
    with contextlib.redirect_stderr(io.StringIO()):
        e40 = ex.stale_alarm(cfg, "build does not match the signed content fingerprint")
    assert e40 and e40["refusals_since"] == 4 and "public_export_unsigned" in _sql40[-1], _sql40
finally:
    ex.psql_json, ex.git, ex.ops_log = _o31, _g31, _l31
# 32 A DECLARED REDACTION APPLIES TO THE PUBLISHED CORRECTIONS LOG, AND TO NOTHING ELSE. The source log is never
# touched and no entry is dropped: silently losing a correction from a public corrections log is worse than
# publishing the phrase, so the marker stands in the entry and says so. The append-only guard compares against
# the previous file WITH THE SAME REDACTION APPLIED, or a declared redaction would read as a rewrite.
cfg32 = dict(cfg, publication_redactions=[{"text": "the regional supervisor", "as": "[redacted in publication]"}])
prev32 = ("# Corrections log\n\nAPPEND-ONLY.\n"
          "## 2026-12-01 | finding x | Corrected\nI told the regional supervisor it was wrong (ids: none)\n")
b32, w32, u32, fi32, sk32 = ex.classify(cfg32, snap, ranks, rows, finds, withhold)
out32, _ = ex.render(cfg32, {"id": 32, "at": "2026-12-27T13:00:00"}, snap, b32, w32, u32, fi32, sk32, prev32, {})
corr32 = out32["corrections/CORRECTIONS.md"]
assert "the regional supervisor" not in corr32, corr32[:200]
assert "[redacted in publication]" in corr32 and "I told [redacted in publication] it was wrong" in corr32
assert "## 2026-12-01 | finding x | Corrected" in corr32, "the entry itself must survive redaction"
assert corr32.startswith(ex.redact(cfg32, prev32)), "the guard must accept a redacted prefix"
assert not corr32.startswith(prev32), "and the unredacted prefix must no longer match, which is the whole point"
assert ex.redact(dict(cfg), prev32) == prev32, "no redaction declared means no text changed"

# 33 THE PUBLISHED DEDUCTION LADDER MUST CLOSE. Two threads could not account for a thirty-finding gap between
# "cleared by the privacy layer" and "published here"; the ladder is the answer and an unclosed ladder is worse
# than none, so render() asserts it and this pins that the rendered table carries every gate and the total.
b33, w33, u33, f33, s33 = ex.classify(cfg, snap, ranks, rows, finds, withhold)
o33, _ = ex.render(cfg, {"id": 33, "at": "2026-12-27T13:00:00"}, snap, b33, w33, u33, f33, s33, None, {})
out33 = o33["WITHHELD.md"]
assert "## How many records reach this file" in out33
for step in ("records read from the source", "corrected by a later record", "withheld by a reader's review",
             "not yet reviewed", "withheld as a personal reference", "held back for revision",
             "rest on tissue data", "published in this export"):
    assert step in out33, step
import re as _re33
nums33 = [int(x) for x in _re33.findall(r"\| ([+-]?\d+) \|", out33.split("## How many records reach this file")[1])]
pub33 = int(_re33.search(r"\*\*published in this export\*\* \| \*\*(\d+)\*\*", out33).group(1))
assert sum(nums33) == pub33, (nums33, pub33)

# 34 THE TISSUE GATE MUST ASK ABOUT A FIGURE THAT NEVER SAYS "OUR". The old detection needed the possessive, so a
# bare percentage against a count of nuclei was never tested at all - 34 findings published that way, with an
# accession in one of them and a depth in none. Pins the new detection AND that the house sentence still passes,
# because a detection change that quietly withheld compliant records would be the same fault facing the other way.
bare34 = ("POSTN passes the floor in both compartments that matter: 25.3 per cent of genotype-defined tumour "
          "nuclei and 23.2 per cent of endothelial nuclei, with the highest mean counts in endothelium.")
assert ex.TISSUE_CLAIM.search(bare34), "a figure stated against a count of nuclei is a tissue claim"
assert ex.unsourced_tissue_claim(bare34, []), "and with no accession, derivation or depth it is withheld"
house34 = ("GSE214906, each percentage being the share of nuclei in which the gene is detected after both sides "
           "were binomially thinned to a common 2,000 UMI: CA12 29.4 per cent of tumour nuclei against CA9 5.0.")
assert ex.TISSUE_CLAIM.search(house34) and not ex.unsourced_tissue_claim(house34, []), \
    "the house derivation sentence must still publish"
assert not ex.unsourced_tissue_claim("Anaemia was 86.4 per cent of 59 patients in the cited cohort.", []), \
    "a literature figure about patients is not a claim about our nuclei"


# 35 the signature gate fails closed, and it is proved on a deliberately wrong fingerprint first
SIGNED = {"commit": "abc1234", "content_fingerprint": "f" * 64, "signed_at": "2026-12-27T18:50:00Z"}
ok, why = ex.publish_allowed(SIGNED, "f" * 64, False)
assert ok and "matches" in why, why
ok, why = ex.publish_allowed(SIGNED, "e" * 64, False)          # known-bad: one byte of the build differs
assert not ok and "nothing was written, committed or pushed" in why, why
ok, why = ex.publish_allowed({}, "e" * 64, False)              # no signature recorded is NOT a pass
assert not ok, "an absent signature must refuse, not publish"
ok, why = ex.publish_allowed({"content_fingerprint": None}, "e" * 64, False)
assert not ok, "an unreadable signature must refuse, not publish"
# 36 an attended candidate build still goes through, and only an attended one
ok, why = ex.publish_allowed(SIGNED, "e" * 64, True)
assert ok and "attended" in why, why
# 37 the signature is read from outside the repository, and a missing file is not an error
import tempfile as _tf
assert ex.load_signoff({}) == {} and ex.load_signoff({"signoff_path": "/nonexistent/none.json"}) == {}
with _tf.NamedTemporaryFile("w", delete=False, suffix=".json") as _f:
    json.dump(SIGNED, _f)
assert ex.load_signoff({"signoff_path": _f.name})["content_fingerprint"] == "f" * 64
with _tf.NamedTemporaryFile("w", delete=False, suffix=".json") as _g:
    _g.write("not json")
assert ex.load_signoff({"signoff_path": _g.name}) == {}      # unreadable reads as unsigned, never as signed


# 38 no shipped file names a filesystem path of ours, the config copy included
cfgtext = json.dumps({"private_terms_path": "~/DrVon/private/terms.txt", "repo_dir": "/Users/someone/x",
                      "boards": {"b1": "B1"}, "hold_rows": [{"board": "b1", "k": "drug a"}],
                      "nested": {"state_dir": "~/DrVon/state", "keep": "a value that stays"}}, indent=1)
red = ex.strip_paths(cfgtext)
assert "DrVon" not in red and "/Users/" not in red, red
assert '"private_terms_path": "(internal path; not published)"' in red      # the key stays readable
assert '"keep": "a value that stays"' in red and '"b1": "B1"' in red        # nothing else is touched
red2 = ex.strip_paths(json.dumps({"release_tissue": [{"board": "b1", "k": "drug a",
        "why": "A reviewer's 1,000-character account of why this record was released."}]}, indent=1))
assert "reviewer's account" not in red2 and "1,000-character" not in red2, red2
assert '"why": "(reviewer\'s reason; recorded internally, not published)"' in red2, red2
assert '"k": "drug a"' in red2                                             # the entry itself stays legible


# 39 a signature is satisfied by either fingerprint of the same build, and by nothing else
assert ex.publish_allowed({"content_fingerprint": "a" * 64}, "a" * 64, False)[0]
assert not ex.publish_allowed({"content_fingerprint": "a" * 64}, "b" * 64, False)[0]

# 2027-01-01: the count was a hard-coded 39 and went stale when test 40 was added; count the numbered test
# headers instead (any case after the number: tests 1-24 and 35-39 are written in lower case).
import re as _re_n
_n = len(set(_re_n.findall(r"^\s*# (\d+) \S", open(__file__).read(), _re_n.M)))
print(f"ALL {_n} TESTS PASSED")
