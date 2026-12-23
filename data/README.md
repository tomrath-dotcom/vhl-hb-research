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
| `uncovered_figures_2026-12-22.csv` | 28 | Figures a sweep found uncovered, with what the rebuild says about each |

`board_gene_derivation_audit.csv` is published deliberately. A list of the genes this project never measured is
the most useful file here for anyone deciding how much of the rest to trust, and it is the easiest one to leave
out by accident.

## Licence

Tables: CC BY 4.0, with the repository's content. `derive_clone_table.py`: MIT, with the repository's code.
GSE214906 itself is covered by its own submitters' terms at GEO.
