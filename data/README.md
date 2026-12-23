# Derived tables

Six tables derived from one public dataset, and the script that produced them.

Source: **GSE214906** (Gene Expression Omnibus), single-nucleus RNA-seq of von Hippel-Lindau
hemangioblastoma. Nothing here comes from any other dataset, and nothing here is patient-level: every column is
an aggregate over a group of nuclei. There are no barcodes, no per-nucleus rows and no per-patient columns. The
only sample identifiers that appear anywhere are that series' own public sample ids, in the header comment of a
table, where they state which nuclei a group is made of.

## THE TABLES ALONE DO NOT REPRODUCE A FIGURE

The two depths (2,881 and 4,937 UMI), the detection floor, the compartment labels and the chr3-loss call
(z < -1.5 against each sample's own endothelial and myeloid nuclei) live in
[`derive_clone_table.py`](derive_clone_table.py), not in the tables. A reader who takes the numbers without the
script has this project's figures and not its method, which is the state this project spent two days getting
itself out of. Read the script before citing a number from these files.

Two conventions that change what a figure means:

- **A percentage is a DETECTION rate**: the share of nuclei in a group with at least one transcript of that gene.
  It is not expression level, and it is not protein. A transcript below the floor does not mean the protein is absent.
- **Both groups are binomially thinned to the stated depth** before counting, because the deeper group is handed
  every gene otherwise. Nuclei already below a depth are left as they are. Raw (unthinned) columns are kept beside
  the matched ones so the difference can be seen; a raw comparison can overstate a difference and can invert it.
- The intact group is small (n = 63). A difference resting on that side alone is **not supported**, never refuted.

## What each file is

| File | Rows | What it holds |
|---|---|---|
| `clone_table_symmetric_2881_4937.tsv` | 21,730 | Every gene detected in at least 1 per cent of either group: detection per cent in chr3-loss and chr3-intact at both depths and raw, with a two-sided Fisher exact p at each depth, uncorrected |
| `board_gene_derivation_audit.csv` | 158 | **The negative audit.** For every gene named on this project's boards: whether it is in the rebuild, which table carries it, what was actually measured, and the verdict, including `NEVER MEASURED` where a figure was quoted with no derivation behind it at all |
| `rederived_board_figures.tsv` | 96 | The figures quoted on boards and findings, re-derived at both depths, with a floor call |
| `orphan_genes_compartment_resolved.csv` | 58 | Genes with no table behind them before this pass, resolved by compartment |
| `jak_stat_circuit_clone_resolved.csv` | 43 | The JAK/STAT3 circuit by compartment, clone-resolved |
| `arnt2_vs_arnt_paired_within_nucleus.csv` | 20 | ARNT2 against ARNT within the same nucleus, with the exact McNemar test on discordant nuclei. Shipped 12-23 because an exported entry rests on it and a reader could not otherwise open it |
| `ca_isoform_paired_2026-12-15.txt` | - | The carbonic-anhydrase isoform read of the 2026-12-15 build at a common 2,000 UMI, with `ca_isoform_paired.py` beside it. Its section C is a WITHIN-NUCLEUS PAIRED test of CA9 against CA12 in the same 119 chr3-loss nuclei, exact McNemar p 2.43e-06, which the 2026-12-22 between-group rebuild does not supersede because it answers a different question. Shipped 12-23 because entries rest on it and three readers checking only the newer tables took it for a figure with no derivation |
| `uncovered_figures_2026-12-22.csv` | 28 | Figures a sweep found uncovered, with what the rebuild says about each |

`board_gene_derivation_audit.csv` is published deliberately. A list of the genes this project never measured is
the most useful file here for anyone deciding how much of the rest to trust, and it is the easiest one to leave
out by accident.

## Two of these tables count a different set of nuclei, and some of our own claims rest on both

`board_gene_derivation_audit.csv` reports its `raw_transcripts` and `raw_nuclei` over the 2,330 nuclei of the
deposited filtered matrices. `orphan_genes_compartment_resolved.csv` reports its `lane_transcripts` and
`lane_nuclei` over the 2,176 nuclei of the quality-controlled object this project's compartment work is built on.
Both columns are called a lane count, and they are not the same denominator. SSTR2 is the clearest case: the audit
gives 133 transcripts in 82 nuclei, the compartment-resolved table 131 in 80, and the difference is the 154 nuclei
that the second file does not carry.

Neither figure is wrong. A sentence that pairs one file's counts with the other file's denominator is wrong, and we
have written such sentences: a propranolol claim reported ADRB3 as one transcript in one nucleus of 2,176, where
that count comes from the audit and belongs to 2,330. Until the two files state one reconciled denominator, read
every count in them together with the header of the file it came from, and treat any claim naming a denominator
from the other file as unverified. This note stays here until the reconciliation ships.

## Why these tables are published at all

They are here so that a reader can check our numbers against them. Doing exactly that is what found nineteen faults
in our own boards, and those entries are withheld from this repository until each figure is re-derived against the
table it cites, at a stated depth, or withdrawn. A repository that cannot be checked is not evidence of anything.

## Licence

Tables: CC BY 4.0, with the repository's content. `derive_clone_table.py`: MIT, with the repository's code.
GSE214906 itself is covered by its own submitters' terms at GEO.
