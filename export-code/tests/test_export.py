"""Offline tests: no database. Run: python3 -I tests/test_export.py <path-to-export.py-dir>"""
import json, os, sys, tempfile
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import export as ex

TERMS = "abort: Alicesecret\nabort: Zed Q\nwithhold: \\bhis\\b\nwithhold: \\bowner\\b\n"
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
         "why": "The owner approved this on his say.", "test": "", "ids": [], "updated_at": "2026-12-22"}]
finds = [{"ops_id": 9, "at": "2026-12-21T00:00:00", "detail": json.dumps({"id": "f1", "date": "2026-12-21",
          "verdict": "Corrected", "line": "L", "title": "WITHDRAWN: x", "text": "A corrected claim (12345678).", "secret": "XQZUNLISTED"}) + " [trailing]"},
         {"ops_id": 10, "at": "2026-12-21T01:00:00", "detail": "not json"}]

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
assert not any("owner approved" in v for v in files.values())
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
print("ALL 11 TESTS PASSED")
