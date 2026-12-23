<!-- GENERATED FILE - do not edit by hand. export run: record 344589 at 2026-12-22T20:57:52.074592-05:00 | source snapshot: record 344219 at 2026-12-22T17:26:11.472288-05:00 -->
# VHL and Hemangioblastoma Research Commons

Candidate treatment ideas for research, ordered board by board, with dated findings and an append-only corrections log, for von Hippel-Lindau disease and hemangioblastoma of the brain and spine.

RESEARCH CANDIDATES, NOT CLINICAL ADVICE. The boards list candidate ideas for research together with this project's internal assessments of the evidence; a verdict on a row (KEEP, PROMOTE, DEMOTE, GATED, KILL) is a research judgement about that evidence, not advice, and no agent here is recommended for use in any patient. A position in a sequence carries no assessment by itself: only a row's own text does. 76 board positions carry no written assessment at all; each is marked on its own row with the line "NO ASSESSMENT - this position carries no written assessment on the source board and is NOT a recommendation; its place in the sequence says nothing about benefit or safety."

This repository is GENERATED nightly from a research database and is never edited by hand. Each file names the
database record it came from. If you find an error, the fix goes into the source and shows up here as an
entry in the corrections log; nothing here is silently replaced.

## How to read it
- Start at [INDEX.md](INDEX.md), or give a model [llms.txt](llms.txt) or the single bundle [llms-full.txt](llms-full.txt).
- Boards order candidate treatments for one question each. SEQUENCE NUMBERS ARE NOT RANKS. The sequence preserves the board's relative order only. Some records are withheld from this export, so sequence N is not the board's Nth-ranked entry; never cite it as a rank. Each row's evidence label states the tier and its sign.
- Claims are one per line. Ids (PubMed ids, NCT numbers, DOIs) found on a line are repeated in brackets on that line.
  Ids are extracted mechanically by the export; they are not re-verified by it.
- [corrections/CORRECTIONS.md](corrections/CORRECTIONS.md) is append-only. Corrections are often worth more than the claims they replace. Entries cite internal record numbers (written "record N", or "pdo_ops_log N" in older entries); these point into the project's own operations log, which is not public, and are published so that a reader can ask about a specific correction.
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

Export run record 344589 at 2026-12-22T20:57:52.074592-05:00.
