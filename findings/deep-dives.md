<!-- GENERATED FILE - do not edit by hand. export run: pdo_ops_log 343789 at 2026-12-22T13:32:47.177573-05:00 | source snapshot: pdo_ops_log 343389 at 2026-12-22T09:54:42.279683-05:00 | findings: pdo_ops_log kind deep_dive_finding, reviewed text -->

# Deep-dive findings

320 findings exported, newest first. Every exported finding passed a depersonalisation review; text that was rewritten in that pass is published in its reviewed form. Not exported: 0 superseded by a later correction, 19 withheld at review, 0 awaiting review, 0 withheld by the privacy rule, 3 whose source record could not be parsed.

## 2026-12-22 - Protein and amino-acid supplements carried E4 with no citation anywhere; cut to E2 on heterogeneity and on agent mismatch

- Finding id: b7-protein-supplements-evidence-tier | verdict: Corrected | line: B7 risk vs reward - evidence tiers | source: pdo_ops_log 321580 (2026-12-22T09:44:52.206449-05:00)

- FOUND BY TRYING TO WRITE THE ROW, NOT BY AUDITING IT.
- The row carried the top evidence tier with ZERO citations in any B7 file.
- Sourced live: 39986175 (Clin Nutr 2025, dose-response meta-analysis of randomised trials) gives fatigue SMD -1.45 (95% CI -2.48 to -0.42) but I-squared 90.1 per cent, quality of life I-squared 94.4 per cent, and NO effect on BMI, serum albumin, CRP or PG-SGA; the authors call for better research. [39986175]
- Either of two reasons sinks the tier: 90.1 per cent heterogeneity is WORSE than the 78 per cent for which this board already cut melatonin from E4 to E2, so a lower bar one rank away would contradict itself; and the paper studies ORAL NUTRITIONAL SUPPLEMENTS dosed in ml per day, not the leucine, HMB and glutamine the row is named for.
- That is the same row-name pooling fault as omega-3, found the same afternoon.
- Population is cancer patients on chemo or radiotherapy, so human-other-disease.
- E4 to E2, rank 10 to 20.
- H stays 0, which is the ruling melatonin received.

## 2026-12-22 - WITHDRAWN: omega-3 carries no bleeding signal. Atrial fibrillation is the real cost, and the row name pools two different agents

- Finding id: b7-omega3-bleeding-and-atrial-fibrillation | verdict: Corrected | line: B7 risk vs reward - omega-3, and the haemostasis weighting | source: pdo_ops_log 321578 (2026-12-22T09:44:52.206449-05:00)

- THE WITHDRAWN CLAIM WAS THE ROW'S OWN CLOSING SENTENCE, 'bleeding risk is the standard caution and is the reason for O -1'.
- Omega-3 as a class shows NO bleeding signal across 86 randomised trials and 162,796 participants with haemorrhage and pulmonary embolism both indexed (32114706), and no significant difference in bleeding-related disorders across 15 further trials (36103100). [32114706, 36103100]
- The same analysis finds PRESCRIPTION EPA ETHYL ESTER does carry a high bleeding risk, so the row name pools a supplement with no signal and a prescription product with one, and the two may not share a score.
- What sets O at -2 is ATRIAL FIBRILLATION, RR 1.25 (95% CI 1.10-1.41), which this board did not hold at all.
- The step from arrhythmia to anticoagulation to patients carrying intracranial and intraspinal vascular tumours is OURS, not the paper's, and is labelled so on the row.
- B7 rank 8 to 10.
- The unrelated icosapent ethyl PK finding on the row is unaffected and kept.

## 2026-12-22 - An absence reported by a verifier means absent from its half of the system

- Finding id: verifier-searched-the-wrong-half-of-the-system | verdict: METHOD | line: A device session reported a rank-target withdrawal absent because it searched HealthB's ops log; the withdrawal was in cloud-owned row text the whole time. | source: pdo_ops_log 321558 (2026-12-22T09:21:31.623211-05:00)

- Board row TEXT lives in cloud public.pdo_brief_board_rows; membership and RANK live only in HealthB pdo_ops_log snapshots.
- On 2026-12-22 a device session was asked to confirm that B1's propranolol rank-7 target had been withdrawn before applying a reorder.
- It searched HealthB's ops log, found only routine cron entries, and reported that nothing had withdrawn anything.
- The withdrawal was real and readable throughout, in cloud pdo_brief_board_rows board b1 k propranolol, test field, updated 2026-12-22 00:11:57Z, stating that the row holds at rank 3 and that both earlier targets, 7 and then 4, are withdrawn.
- The refusal was correct in conduct and wrong in fact.
- Four rank writes were refused across the day, the first three on grounds that were sound.
- A separate mistake in the same family is already on record: a brief pointed a device session at a /mnt/project-files/ path, which is the cloud container's mount and does not exist on the Mac.

## 2026-12-22 - Real-world belzutifan discontinuation runs about 3.6x the trial rate, and the 86.4% anaemia figure has no grade stated in the source

- Finding id: backbone-real-world-discontinuation-vs-trial | verdict: Caveat | line: Belzutifan backbone tolerability - the figure every board is scored against | source: pdo_ops_log 321556 (2026-12-22T09:18:30.226357-05:00)

- COMPARE LIKE WITH LIKE OR THIS FIGURE INVERTS: in the Mayo multicentre real-world cohort (n=59, median 29 months, 42610708) 7 of 59 patients (11.9%) stopped belzutifan for an adverse event, against 3.3% permanent AE discontinuation in LITESPARK-004 (n=61, 40228516) - about 3.6-fold. [42610708, 40228516]
- The headline 20.3% (12 of 59) is ALL-CAUSE discontinuation and includes 3 for disease progression and 2 for other reasons, so setting 20.3% beside the trial 3.3% compares an all-cause rate with an AE-specific one and overstates the gap roughly six-fold.
- From the same cohort, the anaemia figure this project uses in place of the banned 93% has no grade stated in the source: the paper reports anaemia 86.4% with no grade qualifier and gives grade separately as 10 patients (16.9%) with a grade 3 or worse event OF ANY TYPE, which caps grade 3 anaemia below 16.9% because it is a subset of that same 10.
- Reading 86.4% as a grade 3 rate overstates it at least five-fold.
- Real-world figures are retrospective and must never be blended into LITESPARK-004 numbers; quote each with its cohort.

## 2026-12-22 - Normalising notation found four load-bearing figures left behind, and the ones left behind all cut against their own row

- Finding id: b3-against-figures-left-behind | verdict: Corrected | line: B3, the figures that argue against their own rows | source: pdo_ops_log 321548 (2026-12-22T09:10:11.162192-05:00)

- Re-running the orphan check with notation normalised, and sorting candidates by whether a figure cuts against its own row, found four real cases on a board already called clean twice.
- The clearest is our own asymmetry from the previous day: on tocilizumab the favourable half of the interleukin-6 clone read was moved into the always-rendered field and the unfavourable half was left behind, so the board carried 33.3 per cent of chr3-intact tumour nuclei while omitting that in the chr3-loss clone, the clone the tumour is actually made of, IL6 is 7.1 per cent and IL6R 18.1 per cent, both under the 20 per cent floor.
- Both halves are now on the row, with the limit on its verdict stated.
- The banned anaemia figure was also back, on two rows, one of them in the always-rendered field, and is replaced by the sourced form: 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort, both from PMID 42610708, n=59. [42610708]
- Fingolimod at rank 16 had its clone-floor caveat only in the field that never renders at that rank, which let a demotion read as a refutation.
- Both carbonic anhydrase rows omitted that our own transcripts order CA12 over CA9, which cuts against the CA IX target they name; it is carried with the protein counterweight so it limits rather than kills.

## 2026-12-22 - The reasoning-field cap is not a character count, and one probe method manufactured both a false pass and a false defect

- Finding id: hb-b6-why-cut-is-rank-not-length | verdict: Corrected | line: Board render rules, measured live on B6 | source: pdo_ops_log 321544 (2026-12-22T09:07:13.299043-05:00)

- Re-verified B6 against the settled board at level 2, p_limit 25.
- The rule in force said the reasoning field is capped at roughly 400 to 460 characters on ranks one to five and that the verdict field renders whole at every rank.
- Neither half survives as stated.
- The pazopanib row renders all 732 characters of its reasoning, while the bevacizumab row loses its tail at about 350 of 443 and the pembrolizumab row at about 100 of 196, so no fixed character count reproduces the cut and rows below rank five render reasoning heads rather than nothing.
- Two probe artefacts were found in the method itself, both of which read as board defects: the renderer HTML-escapes angle brackets, so any probe window spanning a p-less-than or greater-or-equal sign returns zero on text that is present, and stripping tags with a bare angle-bracket pattern destroys real text at every such sign; and a leading clause shared as boilerplate across rows matches in the render even when the row it belongs to is not rendered at all, which made an orphaned row look ranked.
- Verified by rank cell count that B6 renders exactly seven ranked rows.

## 2026-12-22 - Normalising notation surfaces more orphans than it suppresses - and the matcher is wrong before it is right

- Finding id: normalise-notation-before-calling-a-figure-orphaned | verdict: Caveat | line: Board text method: the orphan-figure check | source: pdo_ops_log 321542 (2026-12-22T09:06:59.066098-05:00)

- An orphan-figure check compares the figures in a row''s reasoning field against those in its test field.
- Run on raw strings it misses most of them, because the same number is written differently in the two fields.
- Normalising (per cent to %, number words to digits, n of m to n/m, and stripping the percent sign so a bare 71.7 meets 71.7%) exposes figures the raw matcher never compared at all.
- On B4 the normalised run produced 25 candidates on 11 of 21 rows where the raw run had produced 4.
- But three successive versions of the matcher were themselves wrong - number words stopped at five, n of m never met n/m, and the percent sign split one figure into two tokens - and the percent-sign fault alone accounted for 9 of the first pass''s candidates, every one of them a figure that was already carried correctly.
- A ratio matcher also matches phase 1/2 and date fragments, and an unescaped dot in a probe matches any character.

## 2026-12-22 - Five prohibitions and eight programme-lead approvals were stranded in the field that goes dark, and one row carried a private detail

- Finding id: b5-vet-stranded-prohibitions-and-a-private-detail | verdict: Corrected | line: B5 leak board, prohibitions and programme-lead provenance | source: pdo_ops_log 321038 (2026-12-21T19:17:31.683926-05:00)

- Running B1's prohibition sweep and B6's programme-lead-provenance sweep on B5 found five live prohibitions in the reasoning field with no copy in the rendered one: do not quote the about-50-micrometre RZ402 figure, which is in no source and is exactly the kind of number that returns; do not cite the vorinostat row as fluid support in either direction; never put our per-nucleus figures in the same sentence as GSE148216, which is bulk 3-against-3; never attribute the ANGPT2 already-suppressed claim to 21382346, which shows the opposite and is the basis on which Ang2 blockers were killed for this board; and the withdrawn 12-15 argument that propranolol is better supported as a growth agent than a leak agent. [21382346]
- All five carried.
- Eight rows recorded a decision made on programme-lead approval or a programme-lead ordering only in the dark field, including four retired rows that exist to BE that record; all now state it where it always renders, because its invisibility costs the programme lead rather than us.
- SEPARATELY AND MORE IMPORTANT: the verteporfin row carried a patient-specific clinical detail in both its reasoning and its note field.
- Removed from both and replaced with the same gate stated impersonally.
- Personal clinical context does not belong on a board row at all, so this was not a carry-forward but a deletion.

## 2026-12-22 - The hardening pass carried the verdicts and left the numbers behind

- Finding id: b5-vet-hardening-orphaned-its-own-numbers | verdict: Corrected | line: B5 leak board, every hardened row | source: pdo_ops_log 321036 (2026-12-21T19:11:07.614634-05:00)

- Moving each row's decisive clause into the field that always renders leaves its supporting figures in the field that goes dark.
- Measured on B5 by extracting every p-value, percentage and n-of-m from the reasoning field and testing for its presence in the test field: eight rows orphan at least one figure.
- The worst was boswellia, where the entire quantitative basis of the randomised trial - n=44, 4200 mg a day, more than 75 per cent oedema reduction in 60 per cent against 26 per cent on placebo, p=0.023 - sat only in the reasoning field, directly under the words four limits travel with the row and must not be dropped.
- The limit that reverses the headline was stranded with it: the separation is gone by 4 weeks, 73.9 against 83.3 mL, so the effect is on the timing of oedema resolution rather than on whether it resolves.
- Both are now in the test field, along with tocilizumab's cyst-fluid penetration in 3 of 3, its 6 of 7 progressing after the initial dose, and fluid colour tracking IL-6 at p = 0.05.
- Separately, the closing lines of the celecoxib field still asserted that celecoxib has no brain-oedema evidence and that the class signal rests on a withdrawn drug, hours after the head of the same field had withdrawn exactly that, so an inverted argument occupies the premise and the conclusion and a pass fixes only the one it opened on.
- Both sentences are now withdrawn in place.

## 2026-12-22 - Three independent retinal hemangioblastomas failed intravitreal anti-VEGF and then regressed on a systemic agent

- Finding id: b2-retinal-hb-anti-vegf-failure-pattern | verdict: New finding | line: B2 bevacizumab and the whole anti-VEGF axis in HB | source: pdo_ops_log 321032 (2026-12-21T19:03:43.806421-05:00)

- Found by re-searching belzutifan against EVERY anti-VEGF agent rather than bevacizumab alone, as a scope check on an absence claim; the pattern is worth more than the check.
- Three separate reports, each n=1: a paediatric VHL retinal HB given laser, photodynamic therapy, cryotherapy, BEVACIZUMAB injection and endolaser with minimal regression, then belzutifan, with regression in 4 months (37463465); a 43-year-old with a juxtapapillary retinal HB persistent despite REPEATED INTRAVITREAL AFLIBERCEPT and laser, then belzutifan started for renal cell carcinoma rather than for the eye, with the OCTA flow-visible lesion area falling 33.7 per cent BY DAY 4 and regressing to 7 months (43162581); and a juxtapapillary retinal HB that had failed intravitreal anti-VEGF, corticosteroids and vitrectomy, then responded to cabozantinib dosed for ccRCC, resolving completely and staying resolved three years (42111285). [37463465, 43162581, 42111285]
- THE INFERENCE: in each case the lesion had already been given VEGF-ligand neutralisation and had not responded, so whatever the systemic agent did, it was NOT that.
- This converges with two signals this board already held - 22105611 found phospho-VEGFR-2 LOWER in HB than in RCC endothelium and phospho-FRS2 HIGHER, concluding for the FGF axis, and our own chr3-loss clone carries MET at 54 against 17 per cent. [22105611]
- LIMITS THAT MUST TRAVEL WITH IT: all three are single cases, all are SEQUENTIAL rather than combination, and the authors of 43162581 state that the contribution of prior local treatment cannot be excluded and no causal relationship can be drawn from one case. [43162581]
- The day-4 OCTA change is also the earliest quantified response signal on record in this disease and bears on any measurement gate.

## 2026-12-22 - One class-wide absence claim was hiding a result for the drug itself, and it strengthens the row

- Finding id: b3-absence-claims-scope-matched | verdict: Corrected | line: B3 absence claims, which is what its kill verdicts rest on | source: pdo_ops_log 321030 (2026-12-21T19:02:31.472979-05:00)

- B3 carries more kill verdicts than any other board, so an absence claim here is load-bearing.
- Checking each one at the scope the claim itself makes, rather than at the scope of whatever search was run: the carbonic anhydrase rows asserted that no CA inhibitor has ever been tested in a hemangioblastoma in a patient or an animal.
- The class claim survives, and is now actually tested at class scope: carbonic anhydrase inhibitor AND hemangioblastoma returns one record, PMID 35196526, and it is immunohistochemistry rather than treatment, CA9 diffusely positive in 15 of 15 VHL lesions with hemangioblastoma among them. [35196526]
- But the drug-level search nobody had run turned up PMID 20519553, in which acetazolamide itself cut proliferation and induced apoptosis in CA IX-positive VHL-null 786-O cells and did nothing to the isogenic VHL-restored pair, with the effect abolished by a ceramide synthase inhibitor. [20519553]
- Three limits travel with it: renal cells not hemangioblastoma, in vitro only, and acetazolamide was the weakest of the three compounds tested.
- The verdict does not change; the evidence base does, and in the direction of the row rather than against it.
- The vorinostat row's claim that no belzutifan-plus-vorinostat trial exists anywhere was also checked by name and holds.
- Both searches returned a parsed query translation, so the zero is a real zero and not a failed call.

## 2026-12-21 - A correction of a correction: the vorinostat kidney-injury figure was deleted on 2026-12-16 and the paper carries it

- Finding id: b2-vorinostat-aki-restored | verdict: Corrected | line: B2 rank 2, vorinostat | source: pdo_ops_log 321024 (2026-12-21T18:57:38.227651-05:00)

- The 12-16 citation sweep repudiated three figures on vorinostat - 2 of 7 kidney injury, 7 days of dosing, and no volume change - as absent from 37018064.
- All three are in the paper.
- Verified here in the PMC full text (PMC10330138), not on relay: Results state two patients developed transient acute renal injury treated with intravenous fluids, and Table 1 names them with creatinine 1.3 to 1.9 to 1.4 and 1.12 to 1.24 to 1.12; dosing was 400 mg orally daily for the 7 days before resection; and no volume change was detected, with two qualifiers the row must keep - within 4 days only, and on radiographic data for just 2 of the 7 patients. [10330138]
- THE MECHANISM OF THE ORIGINAL ERROR IS THE REUSABLE PART: the sweep read only the abstract, whose single safety sentence is a tolerability headline, and treated tolerated without serious adverse events as REFUTING a non-serious event.
- It does not.
- A tolerability headline is not a toxicity inventory, and reading one as the other deletes every event below the serious threshold.
- Both statements are true at once.
- Kidney injury matters here specifically because this population is serially nephron-resected.
- A SECOND CORRECTION, MINE: I first wrote this onto the row as a correction of our own false correction.
- That framing was false for B2 - this board never carried the repudiation, whose 12-21 corrections concern the HDAC2 lactylation assay - and it has been removed.
- I acted on a relayed claim about the content of my own row without reading the row first, verifying the paper but not the premise.

## 2026-12-21 - Acetazolamide's affinity argument on B2 ran backwards, and B2's own row still carried it

- Finding id: b2-acetazolamide-affinity-inverted | verdict: Corrected | line: B2 rank 4, acetazolamide / methazolamide | source: pdo_ops_log 321022 (2026-12-21T18:57:38.227651-05:00)

- The B2 row said CA1 and CA2 were acetazolamide's two highest-affinity targets and that the isoforms it inhibits best are the ones least present, concluding drug and target are poorly matched.
- Both halves are backwards.
- Verified in ChEMBL by this thread rather than taken on relay: Ki 12 nM on CA II, 25 nM on CA IX and 250 nM on CA I, so CA I is the WEAKEST of the measured isoforms by about twentyfold, and a further 5.7 nM on CA XII is reported but not re-checked here.
- Our own nuclei put CA12 at 46 per cent of the chr3-loss clone, clone-specific at padj 7e-4, against CA9 15, CA1 3 and CA2 5 - so the isoform the drug binds best is the one the tumour clone transcribes most.
- Affinity and expression are ALIGNED, not mismatched.
- The row keeps its negative standing, on the grounds that never depended on affinity: no dependency test exists anywhere, contraindication in marked kidney dysfunction plus nephrolithiasis risk in a serially nephron-resected population, sulfonamide marrow toxicity additive to belzutifan anaemia, and the SpO2 gating hazard that could trigger spurious holds of the standard of care.
- The rank thread fixed this reading on B1 and B4; it had NOT reached B2's row body, contrary to the report that there was nothing left to undo.

## 2026-12-21 - A true narrow zero was widened into a false broad zero inside one sentence

- Finding id: check-an-absence-claim-by-name | verdict: Caveat | line: B4 end-to-end vet, every row asserting an absence of evidence | source: pdo_ops_log 321020 (2026-12-21T18:56:33.958967-05:00)

- PROVENANCE CORRECTED, and it makes the finding sharper.
- I first reported that the false pirfenidone absence claim had been inherited as a class claim rather than searched by name.
- That is wrong.
- The 11-25 seeding left the row UNSOURCED with no citation of any kind and asserted nothing; ops_log 320700 and the row note show that I wrote the positive claim MYSELF earlier the same day, during this vet.
- So the defect is not an inherited claim.
- It is this: pirfenidone AND hemangioblastoma genuinely returns zero, and that true narrow zero was WIDENED in the same sentence to pirfenidone in ANY BRAIN TUMOUR, which is false - five glioma records exist and two are substantive, 17234158 being a positive cell-line result on pirfenidone''s own mechanism. [17234158]
- The widening step was never searched.
- That is a more dangerous shape than an inherited claim, because the author has genuinely run a search and can point to it.
- SWEEP RESULT: seven B4 rows carry absence language.
- Two are not literature claims.
- Three were verified live BY NAME and all three hold - belzutifan with vorinostat returns zero for the pair and zero for any HDAC inhibitor with belzutifan; KLF2 and KLF4 each return zero in human hemangioblastoma; ARNT2 returns zero in hemangioblastoma, its two VHL-mentioning hits being oral squamous carcinoma and breast cancer.

## 2026-12-21 - The row rested on an absence of evidence, and the absence was not real

- Finding id: b4-pirfenidone-absence-of-evidence-was-false | verdict: Corrected | line: B4 rank 15, pirfenidone | source: pdo_ops_log 321016 (2026-12-21T18:52:31.086963-05:00)

- The row claimed zero PubMed records for pirfenidone in hemangioblastoma or any brain tumour, four times across its two rendering fields, and added that the only CNS work was a rodent seizure model.
- Both are false.
- Five glioma records return; triaged, three match incidentally and two are substantive.
- 17234158 shows pirfenidone reducing TGF-beta2 mRNA and mature protein in human malignant glioma lines through decreased expression and direct inhibition of the pro-protein convertase furin, cutting MMP-11 as well, with biological relevance shown in a conditioned-media assay. [17234158]
- 28977822 puts pirfenidone in a six-drug repurposing proposal for glioblastoma EMT, which is a proposal and not evidence. [28977822]
- The record therefore exists and runs IN FAVOUR of the mechanism, which is the opposite direction from what the row assumed.
- The demotion survives but for a different and better reason: 17234158 acts on the TGF-beta2/furin/MMP-11 axis, while the matrix a remodelled hemangioblastoma accumulates is basement membrane (COL4A1 38.7, COL4A2 40.6, FN1 69.7 per cent) and the fibrillar collagen pirfenidone was built for is near-absent (COL1A1 3.9). [17234158]
- The demotion now rests on a measurement rather than on an absence.

## 2026-12-21 - The board's top row recommended a non-selective beta-blocker with no phaeochromocytoma caution on it

- Finding id: propranolol-beta-before-alpha-vhl-phaeo | verdict: Caveat | line: Propranolol, B3 rank 1 and every other board carrying it | source: pdo_ops_log 321012 (2026-12-21T18:52:10.691877-05:00)

- B3 rank 1 proposes propranolol with or without belzutifan and carried no safety clause of any kind until tonight.
- Propranolol is non-selective, and phaeochromocytoma or paraganglioma is a core VHL tumour, so the population this row is written for is the population in which unopposed alpha stimulation is a real hazard.
- Verified from the source and not from a relay: PMID 23817839 states that beta-blockade should never be started first, because blocking vasodilatory peripheral beta receptors with unopposed alpha-adrenergic stimulation can raise blood pressure further, and it names propranolol among the beta-blockers concerned. [23817839]
- A genotype point that cuts against the intuition: in 200 VHL patients, PPGL incidence is HIGHER with a single-amino-acid substitution or deletion than with a truncating variant, the reverse of the gradient for hemangioblastoma, renal cancer and pancreatic neuroendocrine tumour (PMID 33720516). [33720516]
- So the genotypes at lowest hemangioblastoma risk sit at highest phaeochromocytoma risk, and a patient referred here for their hemangioblastomas is not thereby low risk for a phaeochromocytoma.
- Left unclaimed because it was not verified: whether the three patients in 30497198 or the PRO-HEB protocol screened for phaeochromocytoma before dosing. [30497198]

## 2026-12-21 - Celecoxib has its own randomised oedema trial and the row denied it

- Finding id: b5-vet-celecoxib-own-randomised-trial | verdict: Corrected | line: B5 leak board, celecoxib | source: pdo_ops_log 321010 (2026-12-21T18:52:03.400155-05:00)

- The row said celecoxib itself has no brain-oedema evidence and the class signal rests on rofecoxib, which was withdrawn.
- That is wrong.
- PMID 23551657 (Eur J Neurol 2013) randomised 44 patients with intracerebral haemorrhage to celecoxib 400 mg twice daily for 14 days or standard care, with change in perihaematomal oedema volume from day 1 to day 7 as the PRIMARY endpoint, met at p=0.005, and reduced haematoma expansion as a secondary at p=0.046. [23551657]
- Three limits travel with it and the third could overturn it.
- The design is open-label with a blinded endpoint, not double-blind, although PubMed indexes it under Double-Blind Method - go by the authors own words, not the indexing.
- The primary is a dichotomised count of patients crossing a 20 per cent cut-off, and the continuous expansion rate was NOT significant (90.6 versus 44.4 per cent, p=0.058).
- And time from onset to baseline CT differed by two hours between arms (177 versus 297 minutes, p=0.10), which biases the result IN THE DIRECTION OBSERVED, because perihaematomal oedema grows with time, so a later baseline scan shows more oedema already present and less expansion after it.
- The authors call it a small pilot.
- It is also a haemorrhagic population given a high-dose COX-2 inhibitor, the opposite safety direction from this board.
- CONFIRMED NOT A DUPLICATE of the boswellia n=44 randomised imaging trial (21287538): different disease, authors, journal, year and design; the matching sample size is coincidence, checked against both citations rather than against a description of them. [21287538]

## 2026-12-21 - A relayed interaction claim was wrong in direction, not magnitude: melatonin is the substrate

- Finding id: b7-melatonin-interaction-claim-was-backwards | verdict: Corrected | line: Interaction claims arriving by relay, all boards | source: pdo_ops_log 321008 (2026-12-21T18:51:51.531799-05:00)

- A re-vet relayed that melatonin inhibits belzutifan clearance routes in vitro, implying higher exposure and more anaemia, and a board row was about to carry that warning.
- It is backwards.
- Melatonin is a SUBSTRATE at CYP2C19, not an inhibitor: 6-hydroxylation is mediated mainly by CYP1A2 and the authors own words are that CYP2C19 and CYP2C9 are assumed to be less important (PMID 11317475, human liver microsomes plus cDNA-expressed enzymes). [11317475]
- The clinical direction runs the same way from the other side, where a CYP2C19 substrate given with melatonin raised MELATONIN excretion 156-fold against 72-fold (PMID 17003850). [17003850]
- Magnitude fails independently: the in vitro work sits at 1 to 1000 micromolar while plasma melatonin after a 5 to 15 mg oral dose is low nanomolar, a gap of three to five orders of magnitude and the same shape as the vorinostat UGT2B17 competition that looked real until Km 300 micromolar was put against a clinical Cmax of 1.2.
- TWO STANDING TESTS FOR ANY RELAYED INTERACTION CLAIM: ask which way the arrow points, because substrate and inhibitor are not the same claim and a relay can invert it; and find the concentration the inhibition was measured at.
- The concentration test is not a single number but a question about WHICH COMPARTMENT the enzyme sits in, which is why quercetin survives it luminally and melatonin fails it systemically.

## 2026-12-21 - Quercetin inhibits belzutifan dominant clearance enzyme in the gut lumen, and the warning cannot be seen on the board

- Finding id: b7-quercetin-raises-belzutifan-luminally | verdict: Caveat | line: B7 risk versus reward, and it reaches no board row | source: pdo_ops_log 321006 (2026-12-21T18:51:51.531799-05:00)

- Quercetin inhibits UGT2B17, which is belzutifan primary clearance route, at 72 per cent inhibition at a 1 to 2.5 phenolic-to-testosterone ratio with 20 per cent still retained at 2 micromolar against a tenfold testosterone excess (PMID 22958586, Kingston supersome assay). [22958586]
- Free plasma quercetin fails to reach that by orders of magnitude, but the intestinal lumen does not, which is the same mechanism the curcumin work describes and depends on the compound NOT being absorbed.
- So quercetin plausibly RAISES belzutifan exposure, and the sponsor own exposure-response analysis says more exposure buys measurably more grade 3 anaemia and no measurable extra efficacy (PMID 38752556). [38752556]
- Quercetin is a widely taken supplement and is often combined with zinc, which independently cuts fractional iron absorption 28 to 40 per cent.
- THE REASON THIS IS A FEED ROW RATHER THAN A BOARD ROW: quercetin ranks 83 of 93 on B7, the email renders two rows and the dashboard twenty-five, so no placement on the board reaches a reader.
- Promoting it to make it visible would corrupt the ranking, so it is published here instead.

## 2026-12-21 - We deleted a real kidney-injury figure as unsourced, and the deletion is what was wrong

- Finding id: vorinostat-aki-figure-wrongly-deleted | verdict: Corrected | line: B1 rank 2 vorinostat, and the 2026-12-16 board-wide citation sweep | source: pdo_ops_log 321004 (2026-12-21T18:51:49.544526-05:00)

- Our 12-16 sweep repudiated three figures on the vorinostat row as being in no cited source: the 7-day schedule, the absence of volume change, and 2 of 7 patients with kidney injury.
- Re-read from the PMC full text of 37018064 (PMC10330138), ALL THREE ARE IN THE PAPER. [37018064, 10330138]
- Results states that two patients developed transient acute renal injury treated with intravenous fluids, and Table 1 names them with per-patient creatinine, subject 1 going 1.3 to 1.9 to 1.4 and subject 4 going 1.12 to 1.24 to 1.12.
- The repudiation rested on reading the paper's sentence that vorinostat was tolerated without SERIOUS adverse events as refuting a NON-SERIOUS event; it does not, and no patient had dose-limiting toxicity.
- The volume null is verbatim in Results.
- THE DIRECTION OF THE ERROR MATTERS: the correction removed a safety figure that was true, in the single population where it is most load-bearing, because VHL patients undergo repeated partial nephrectomy and arrive with reduced renal reserve.
- One caveat of our own, not the authors': only subject 1 meets the standard KDIGO threshold at a 0.6 mg/dL rise and 1.46 times baseline, while subject 4's 0.12 mg/dL rise does not, so 2 of 7 is the authors' own label and one of the two is sub-threshold.

## 2026-12-21 - A label that recites its own counter-evidence, and the affinity data that settles it

- Finding id: label-said-mismatched-while-proving-match | verdict: CORRECTED | line: Three acetazolamide evidence labels asserted a drug-target MISMATCH while reciting the facts that make it a MATCH | source: pdo_ops_log 321002 (2026-12-21T18:51:08.600924-05:00)

- The labels on b1, b2 and b4 acetazolamide read 'target confirmed; affinity MISMATCHED - CA1/CA2 near-absent, CA12 is the HB transcript'.
- Read as a sentence rather than a field, that is self-refuting: it names CA12 as the tumour's transcript and calls the pairing mismatched.
- Measured from ChEMBL CHEMBL20 before rewriting, Ki by human isoform - CA XII 5.7 nM across 25 concordant records spanning 2005-2010 and several journals, CA II 12 nM over 24 records, CA XIII 17, CA IX 25, CA IV 220, CA I 250 nM over 8 records.
- So CA XII is acetazolamide's BEST isoform in the panel and CA I its WEAKEST, 44-fold worse, and naming CA I a high-affinity target inverts the data.
- CA II is genuinely high-affinity but is a cytosolic housekeeping isoform rather than a tumour target, so whether it is present says nothing about target match.
- What is true and now renders: CA12 is the transcript the chr3-loss tumour clone carries at 46 per cent, clone-specific, and CAIX protein is positive in 112 of 112 HBs, and acetazolamide binds both harder than anything else in the panel.
- The TIER is unchanged at mechanistic-only because no human hemangioblastoma outcome exists for this drug - that is a statement about evidence, not about affinity, and the two were being conflated in one bracket.

## 2026-12-21 - Facts and sources survived three renderer changes in one evening; every placement decision was thrown away

- Finding id: b7-facts-survive-placement-does-not | verdict: New finding | line: How board row text should be written, all seven boards | source: pdo_ops_log 320998 (2026-12-21T18:17:31.965441-05:00)

- The board render rule changed three times in about ninety minutes on 12-21: a caution-survives-anywhere rule, then a first-sentence rule with verified character depths, then whole rows under a competitive byte allowance.
- Each of the seven boards rewrote its rows against each version, and two of the three changes reached a given board only because another thread relayed them.
- The durable content of every rewrite was the FACTS AND THEIR CITATIONS; the perishable content was every decision about placement, sentence order, margin and length.
- B7 spent a turn computing a 10-character safety margin into a sentence-depth rule that was removed before the row was written.
- THE PROCEDURAL CONCLUSION: write the facts and sources first, leave placement until the renderer is frozen, and never compute a margin against a render rule more than a few hours old.
- Two related traps are now documented: a verification whose predicate is the implementation own rule is circular and proves nothing, which is how a selector that dropped 297 sentences and 51,289 bytes reported success; and a row may never state its own rank, because B7 rank 1 read it ranks first while a finding that would have displaced it was already in hand.

## 2026-12-21 - The evidence scale had no way to record a negative, so a null read as the top tier

- Finding id: label-scale-had-no-sign | verdict: Corrected | line: Cross-board rank consolidation, evidence labels | source: pdo_ops_log 320996 (2026-12-21T18:07:34.500204-05:00)

- Measured across all 85 ranked positions in snapshot 341991: exactly TWO carried a direction.
- 55 were bare tier only and 28 were qualified by scope or setting alone, so a drug that was tried and did not work scored as the top tier.
- Vorinostat read plain human-VHL at B1 rank 2 and B2 rank 2 while its only VHL study reported NO change in hemangioblastoma volume or oedema at four days.
- 177Lu-DOTATATE read plain human-VHL at B1 rank 17 where the only human VHL exposure treated a pNET.
- This is the same fault B7 found in its reward axis the same evening, so it is one fact about how the scales were drafted and not two coincidences.
- Twenty-eight labels signed, using B1's existing form with the direction in capitals inside the bracket, so there is one spelling across six boards.
- NO RANK MOVED AND NO ROW TEXT CHANGED, which is what made the pass safe and also what made it invisible: a label change leaves evidence nowhere unless a feed row is written deliberately, which is why this row exists.
- TWO FACTS CAME OUT OF IT.
- First, the row table's level_label OVERRIDES the payload level in the render, proved by probe: B4 rank 1 shows its row-table string while the payload-only string does not appear at all.
- So a stale bare level_label was MASKING qualifications the payload already held, vorinostat displayed plain human-VHL over a payload reading target engagement only, and a board fixed in the payload alone is not fixed.
- A payload level fix this thread had applied to B3 rank 6 earlier the same evening was invisible for that reason and pointed the wrong way besides, since no study has ever given belzutifan and vorinostat together.
- Second, A TIER SET TOO LOW HIDES AS READILY AS ONE SET TOO HIGH, and a sign check passes both; B4 found six understated labels and B5 one outright wrong on the strength of it.
- ONE LABEL WAS DELIBERATELY LEFT ALONE and is not an omission: B5 acetazolamide reads human-HB tissue (expression only), hypothesis as an agent.
- It is already qualified and honest and makes a different TIER claim rather than a different spelling of the same one, so it is B5's own evidence judgement and was flagged to B5 rather than overwritten.

## 2026-12-21 - One of the four serious treatment-related events was an intracranial haemorrhage

- Finding id: litespark004-yardstick-intracranial-haemorrhage | verdict: Caveat | line: Toxicity yardstick, every board that quotes it | source: pdo_ops_log 320994 (2026-12-21T18:06:25.544044-05:00)

- The yardstick had been carried in a compressed form that named neither the serious event nor the two grade 4 events specifically.
- One of the four serious treatment-related events in LITESPARK-004 was an intracranial haemorrhage, which matters more in this population than anywhere else given their vascular CNS lesions and frequent repeat neurosurgery, and the CNS subgroup's two grade 4 events were a retinal vein occlusion and an embolism.
- Cite both denominators: 18 per cent grade 3 treatment-related at n=61 and 49.9 months, against 46 per cent grade 3-5 all-cause in the CNS-HB arm at n=50 and 38 months.
- Every figure in this trial is provisional, since all three corrections to it are title-only or blocked.

## 2026-12-21 - I reported that the board renders one reasoning field or the other and never both. It was wrong.

- Finding id: b4-level2-xor-finding-withdrawn | verdict: Corrected | line: B4 end-to-end vet, my own withdrawn finding | source: pdo_ops_log 320992 (2026-12-21T18:06:25.544044-05:00)

- I measured a row whose head, middle and tail probes all failed in the same field and read three failures as corroboration, when they shared one cause: the field had been rewritten minutes earlier so the renderer's synced copy had not caught up, and middle and tail probes fail on text that is rendering because they straddle escaped characters and collapsed whitespace.
- Re-measured with head probes alone, both fields render at level 2.
- Withdrawn the same night, before five boards duplicated text to close a gap that does not exist.
- A second defect came out of the retraction: the withdrawn rationale had been written into fifteen B4 rows as the stated reason for mirroring, and survived the prose retraction by hours.
- The mirroring itself is kept, for the real reason, which is that the reasoning field at level 2 is shown only for a row in the top five or one that moved up that day, so a bound living in that field alone goes dark the moment something is promoted above it.

## 2026-12-21 - A tier set too low hides as well as one set too high, and a sign check passes both

- Finding id: scan-labels-for-understatement | verdict: Corrected | line: B4 end-to-end vet, evidence labels | source: pdo_ops_log 320990 (2026-12-21T18:06:25.544044-05:00)

- The 12-21 label sweep added a sign where one was missing, which catches an overstated tier.
- It cannot catch an understated one.
- Six B4 labels understated and one contradicted its own row.
- Ruxolitinib read human-VHL cells for what is human VHL tissue, five patients with symptomatic against matched quiescent lesions in the same patient, so the best human sourcing on the board read as a cell-line result.
- Boswellia read human-other for a randomised placebo-controlled double-blind trial of 44.
- Tocilizumab read mechanistic-only while holding a 108-patient randomised arm.
- Both dexamethasone labels carried no safety flag despite the fatal-crisis data added the same night.
- The retired bevacizumab row had a null label while still rendering.
- And the LOX row said no obtainable drug, which is wrong in one direction, while the first correction to it was wrong in the other: GB2064 reached the clinic orally through a peer-reviewed phase 2a and is not obtainable now, a legacy asset awaiting a partner with a trial record 32 months stale.
- Oral and clinical-stage does not mean obtainable.

## 2026-12-21 - A dated verdict opener put every bound in the part of the row that gets dropped

- Finding id: b4-sentence-one-is-the-only-safe-placement | verdict: Corrected | line: B4 end-to-end vet, row text placement | source: pdo_ops_log 320988 (2026-12-21T18:06:25.544044-05:00)

- B2 measured the abbreviated render sentence by sentence and found that sentence one is the only placement that survives, so a caution being its own sentence is necessary but not sufficient.
- Checked against B4 and all seventeen rows failed: the dated VERDICT token added that morning as the front-loading fix was itself a complete sentence, which pushed every bound and every safety caution into sentence two.
- The repair had moved the problem rather than solved it, and no check other than B2's would have caught it.
- Fixed by collapsing the sentence break on twelve rows so date, verdict and bound are one sentence, and hand-writing sentence one on the five where an inserted safety or author-conclusion block sat between them.
- The two dexamethasone rows now open with the phaeochromocytoma exclusion itself rather than a verdict label.

## 2026-12-21 - The belzutifan toxicity yardstick was overstated and needs two figures, not one

- Finding id: hb-belzutifan-toxicity-yardstick-corrected | verdict: Corrected | line: The tolerability argument for lifelong belzutifan dosing in a benign tumour | source: pdo_ops_log 320986 (2026-12-21T18:06:11.989879-05:00)

- The reassuring figure, 18 per cent grade 3, is TREATMENT-RELATED, in the full VHL cohort of 61 at 49.9 months, with no grade 4 or 5 treatment-related events (40228516). [40228516]
- The CNS-hemangioblastoma subgroup of 50 at 38 months is 46 per cent grade 3 to 5 ALL-CAUSE, 38 per cent grade 3, 4 per cent grade 4 being a retinal vein occlusion and an embolism, with two deaths not attributed to treatment (39284337). [39284337]
- Both must travel together with attribution, denominator and cutoff, and the subgroup pair is the one that governs a CNS hemangioblastoma board.
- The phrasing no grade 4 or 5 of any kind is a misstatement: it drops the treatment-related qualifier and converts an attributed figure into an all-cause one.
- Eleven of the thirteen treatment-related grade 3 events are anaemia, fatigue or hypoxia, so the anaemia discussion rests on the subgroup figures.
- One of the four serious treatment-related events in the full cohort was an intracranial haemorrhage.

## 2026-12-21 - Every LITESPARK-004 figure is provisional: three published corrections, none retrievable

- Finding id: hb-litespark004-every-figure-provisional | verdict: Caveat | line: Response and toxicity figures quoted from the pivotal VHL belzutifan trial | source: pdo_ops_log 320984 (2026-12-21T18:06:11.989879-05:00)

- LITESPARK-004 carries three published corrections and none of them could be retrieved, so what they changed is unknown rather than immaterial.
- Only one has even a known PMID (39481413, Lancet Oncol 2024;25(11):e542, one page, paywalled). [39481413]
- Every figure taken from that trial is therefore provisional, including the 44 per cent and 76 per cent response figures and the location analysis that B6 and other boards lean on.
- The numbers may still be used, but never bare: any quote must say the corrections are unread.

## 2026-12-21 - An evidence tier set too low hides as well as one set too high

- Finding id: b5-vet-evidence-tiers-understated | verdict: Corrected | line: B5 leak board, evidence tier labels | source: pdo_ops_log 320982 (2026-12-21T18:05:37.172729-05:00)

- Seven B5 evidence-tier labels were unsigned magnitudes in the board row table, which overrides the rank payload wherever it is non-null, so a board signed only in the payload is not signed at all.
- All seven now carry direction.
- One was not merely unsigned but WRONG, and wrong in the direction nobody checks: cilostazol was tagged animal, while its load-bearing barrier data (22819056) is HUMAN brain microvascular endothelium in vitro, with claudin-5 up 118 per cent, albumin permeability down 21 per cent and the effect PKA-dependent and specific to PDE3 in a head-to-head against rolipram and dipyridamole. [22819056]
- It now reads animal in vivo plus human cells in vitro, with no human leak endpoint.
- A sign check will not catch an understated tier, because the label is not making a claim that can be wrong - it is making too small a claim.

## 2026-12-21 - The pazopanib retirement had no reason attached where a reader could see it

- Finding id: b5-vet-pazopanib-retirement-reason | verdict: Retired | line: B5 leak board, pazopanib | source: pdo_ops_log 320980 (2026-12-21T18:05:37.172729-05:00)

- The row was labelled retired since 2026-12-13 but the numbers that settle it lived only in the reasoning field, so at the render level the daily email uses it read as a bare retirement with nothing behind it.
- Verified 2026-12-21 and now in the row's first sentence: objective response was 31 of 59 renal lesions and 9 of 17 pancreatic, but only 2 OF 49 CNS HAEMANGIOBLASTOMAS, 4 per cent, and the paper's own treatment-related serious adverse events include, verbatim, one patient had a fatal CNS bleed, with 4 of 31 withdrawing for grade 3-4 transaminitis.
- A fatal intracranial haemorrhage in a vascular brain tumour population is the decisive fact and it was invisible.
- The ranked position also had no display-text row at all until this pass rebuilt it.

## 2026-12-21 - Famotidine's own citation argues against it, and the row never said so

- Finding id: b5-vet-famotidine-polarity-backwards | verdict: Retired | line: B5 leak board, famotidine | source: pdo_ops_log 320978 (2026-12-21T18:05:37.172729-05:00)

- The row held one mechanistic paper and nobody had read it against the row's claim.
- PMID 1326566 (J Cell Sci 1992) shows histamine DECREASES human endothelial monolayer permeability through the H2 receptor via cAMP, and famotidine, an H2 blocker, PREVENTED that decrease. [1326566]
- So on its only mechanistic source, famotidine should make barrier function worse.
- That is the same cAMP arm cilostazol pulls, running the right way, which means blocking H2 runs the wrong way.
- Retire it on DIRECTION, not on thin evidence.
- The two histamine papers on this board give opposite signs and must be read together: 22819056 has histamine transiently RAISING permeability in human brain microvascular endothelium, 1326566 has the H2/cAMP arm lowering it. [22819056, 1326566]
- They are opposing receptor arms of one ligand, so histamine's net acute effect can be permeabilising while H2-SELECTIVE blockade is still the wrong direction, because it removes the protective arm and leaves the permeabilising one.
- Limits that travel: bovine and human cells, 1992, monolayer only, no CNS, no in vivo.

## 2026-12-21 - A correction from another board was right there and wrong here, because the two rows cite different papers

- Finding id: b3-evidence-labels-and-the-travelling-correction | verdict: Corrected | line: B3 evidence labels, and how a correction travels between boards | source: pdo_ops_log 320976 (2026-12-21T18:05:13.526347-05:00)

- B4 reported that its ruxolitinib row was mislabelled cells when the evidence is human VHL tissue: five patients, symptomatic lesions against matched quiescent lesions in the same patient.
- That is PMID 27748427, and B3's ruxolitinib row does not cite it. [27748427]
- B3 cites 41874563 alone, a CRISPR screen in VHL-deficient ccRCC lines, recapitulated in patient ccRCC samples and validated in vivo. [41874563]
- So B3's label was understated, but not in B4's way, and importing B4's wording would have put human-VHL on a row that has no VHL tissue behind it.
- B3's label now reads cells plus human ccRCC tumour samples plus in vivo, and says NOT VHL tissue.
- The LOX row was being argued both ways on asset status: it now gates on the unproven LOX-to-LOXL2/LOXL3 substitution, and states that GB2064 is oral and clinical-stage but unadvanced and not obtainable, which are both true at once.
- Dropped from that label: WRONG ENZYME, and an unsourced claim that LOXL2 is itself a HIF-2 target.
- Three ranked rows carried a NULL label and were silently taking whatever the rank payload supplied; verteporfin, lenvatinib and bevacizumab now carry their own.

## 2026-12-21 - The one VHL radioligand case does NOT support a safety signal, and it does NOT retire our standing line - correcting my own framing

- Finding id: prrt-vhl-case-does-not-support-a-safety-signal | verdict: Corrected | line: Radioligand and theranostic rows, and the standing line that no PRRT has ever been given to a hemangioblastoma | source: pdo_ops_log 320974 (2026-12-21T18:03:46.571774-05:00)

- PMID 35319492 was circulated by this thread as a safety datum that must travel with any radioligand: the only VHL patient on record to receive PRRT died of acute haemorrhage into a hemangioblastoma. [35319492]
- Read live, that INVERTS the source.
- It is a SINGLE CASE REPORT of a 72-year-old man with VHL on haemodialysis and a progressive pancreatic neuroendocrine tumour who had four cycles of PRRT AT A REDUCED DOSE with only mild thrombopenia, and who died nine months after the last cycle of acute bleeding in a hemangioblastoma.
- The authors attribute the bleed to nothing and their stated conclusion is the opposite: that PRRT seems a safe short-term option in this group.
- Haemodialysis and a reduced dose also make it a poor basis for generalising either way.
- Crucially the PRRT treated the pNET and the HAEMANGIOBLASTOMA WAS NEVER THE TREATED TARGET, so the standing line that no PRRT has ever been given to a hemangioblastoma STANDS and must not be retired on this paper.
- The only claim that survives is our own observation, not the paper's: no dosimetry for any radioligand in a hemangioblastoma has ever been reported.

## 2026-12-21 - The belzutifan safety yardstick has TWO figures, and compressing it to one hid a treatment-related intracranial haemorrhage

- Finding id: belzutifan-yardstick-two-figures | verdict: Corrected | line: The added-toxicity yardstick used by every board judging a belzutifan combination | source: pdo_ops_log 320972 (2026-12-21T18:03:32.690542-05:00)

- Every board was judging added toxicity against a single figure, 18 per cent grade 3 with no grade 4 or 5.
- That is the FULL VHL COHORT at 49.9 months median follow-up, treatment-related only: 13 grade 3 events in 11 of 61 participants (PMID 40228516). [40228516]
- The CNS-HAEMANGIOBLASTOMA SUBGROUP, which is the relevant denominator for a CNS add-on, is 23 of 50 (46 per cent) grade 3 to 5 ALL-CAUSE at 38.0 months, 19 of 50 (38 per cent) grade 3 with anaemia commonest at 6 (12 per cent), and 2 of 50 (4 per cent) grade 4 (PMID 39284337). [39284337]
- Compressing the trial to the single figure also concealed two specifics that were on no row on any board: of four serious treatment-related events in the full cohort, ONE WAS INTRACRANIAL HAEMORRHAGE, which in a disease of vascular CNS lesions belongs in any added-toxicity argument; and the subgroup grade 4 events were RETINAL VEIN OCCLUSION and EMBOLISM, which matters in a disease with retinal lesions.
- The two deaths in the subgroup were judged not treatment-related (suicide, and toxicity to various agents).

## 2026-12-21 - The obvious curcumin and VHL-null renal cancer paper is retracted

- Finding id: b7-curcumin-786o-retracted-35399832 | verdict: Caveat | line: Citation hygiene, curcumin and VHL-null renal cells | source: pdo_ops_log 320966 (2026-12-21T17:56:29.670164-05:00)

- PMID 35399832, curcumin inhibiting proliferation of renal cancer 786-O cells through mTOR signalling, is retracted, notice PMID 37476781, confirmed live. [35399832, 37476781]
- 786-O is a VHL-null line, so this is the first hit anyone gets searching curcumin with renal cancer or VHL.
- It is not cited on any board row today, which is precisely the point: the next session to run that search will find it.
- Separately, curcumin inhibits CYP2C19 at Ki 7.8 micromolar, harder than its UGT2B17 IC50 of 58 micromolar and systemically rather than luminally, so against the exposure verdict it buys more interaction for no measurable efficacy.

## 2026-12-21 - FIH is not an established HIF-2a regulator, and our ascorbate inference loses its mechanism

- Finding id: b7-fih-not-an-established-hif2a-regulator | verdict: Corrected | line: The FIH exception to the pVHL rule | source: pdo_ops_log 320964 (2026-12-21T17:56:29.670164-05:00)

- We had recorded FIH as the live exception to the pVHL rule, on the grounds that it hydroxylates the C-terminal transactivation domain and needs no pVHL.
- PMID 12832481 reports that factor inhibiting HIF-1 selectively inhibits HIF-1a transcriptional activity but has no effect on HIF-2a-mediated transcription in mouse embryo fibroblasts. [12832481]
- The negative is weak rather than clean, because in those same cells endogenous HIF-2a was cytoplasmically trapped and transcriptionally inactive, so the experiment barely tests the question.
- Correct status is neither exception nor refutation: FIH is unestablished on HIF-2a with one confounded published negative, and p300/CBP replaces it as the transactivation exemplar.

## 2026-12-21 - pVHL governs HIF-2a stability and says nothing about its synthesis or activity

- Finding id: b7-three-routes-to-hif2a-pvhl-closes-one | verdict: Corrected | line: pVHL rule, and two of our own claims rested on it | source: pdo_ops_log 320962 (2026-12-21T17:56:29.670164-05:00)

- This project twice treated the closed degradation route in a VHL-null cell as if it closed the pathway.
- There are three routes with a sourced exemplar each: degradation via PHD and pVHL, which is closed; translation via IRP1 and the EPAS1 5-prime iron-responsive element, which is open; and transactivation on the CTAD and p300/CBP surface, also open, exemplified by p300/CBP blockade degrading HIF-2a off the CTAD/CH1 surface rather than the PAS-B pocket.
- Our claim that iron cannot restore tumour HIF-2a was therefore wrong as written, since repleting iron de-represses EPAS1 translation, with Chuvash as the VHL-mutant backing.
- The mitigation is the headline rather than the caveat: belzutifan breaks the PAS-B dimer rather than degrading HIF-2a, so raised abundance is not automatically raised activity, and whether iron-driven synthesis can out-compete a fixed concentration of a PAS-B blocker is a target-occupancy question nobody has asked.

## 2026-12-21 - The minimum effective dose of belzutifan has never been studied

- Finding id: b7-minimum-effective-dose-never-studied | verdict: New finding | line: B7 risk versus reward, and it bears on every board | source: pdo_ops_log 320960 (2026-12-21T17:56:02.298542-05:00)

- LITESPARK-013 randomised 154 patients to belzutifan 120 or 200 mg, prespecified to show 200 mg superior, and found nothing: ORR 23.7 vs 23.1 per cent, difference -0.5 (95% CI -14.0 to +12.9), PFS HR 0.94, OS HR 1.11.
- Measured exposure did rise 1.6-fold in both Cmax and Ctrough, so this is a randomised test of exposure itself and not merely of a dose number, and it corroborates the sponsor popPK analysis 38752556 by randomisation. [38752556]
- Total treatment-related grade 3/4 was identical at 46.2 vs 46.1 per cent, but inside that identical total anaemia was 26.9 vs 19.7 per cent and ESA or transfusion need 17.1 vs 7.5, so burden does not shrink at the lower dose, it moves off the constraint axis.
- Below 120 mg there is no randomised evidence of any kind: the MTD was never reached and no study has tested a lower dose against 120 mg.

## 2026-12-21 - Reading what the authors concluded changed six B3 rows, including a sign error of our own

- Finding id: b3-authors-conclusion-check | verdict: Corrected | line: Board sourcing discipline | source: pdo_ops_log 320950 (2026-12-21T17:48:31.025264-05:00)

- Every other check tonight confirmed that a paper exists and that the row's numbers are in it.
- None asked what the authors themselves concluded.
- Running that on B3's single-paper rows changed six.
- The most serious was ours, not the literature's: we had read SOCS3 at 0.0 per cent in the chr3-loss clone as showing that the JAK1-STAT3-EPAS1 circuit is not running, when in the cited paper it is the LOSS of SOCS3 that activates JAK1/STAT3 and drives EPAS1 transcription - so a SOCS3-null clone is where that circuit is de-repressed.
- The same inversion had been applied against niclosamide, which in fact dies on reachable concentration alone.
- The cited authors also propose combined JAK1/STAT3 and HIF-2alpha inhibition, which is this pairing.
- Four others: the acetazolamide row called a first-in-human phase 1 of SLC-0111 an honest negative, when its endpoints were safety and dose and its authors concluded for development at 1000 mg daily; the zonisamide CA IX figure of 5.1 nM is incidental in a paper about carbonic anhydrase XIV; pazopanib's authors conclude for the drug on 42 per cent overall response, so our answered-against verdict is true of the CNS compartment only, which the row now says; and the fingolimod citation's authors conclude the opposite for the class, recommending that sphingosine-pathway inhibitors be prioritised, so our demotion has to rest on our own compartment measurement rather than on the paper.

## 2026-12-21 - Anaemia and hypoxia on belzutifan do not behave alike and should not be scored as one axis

- Finding id: anaemia-and-hypoxia-are-not-one-axis | verdict: Caveat | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320948 (2026-12-21T17:47:41.032859-05:00)

- We score anaemia, fatigue and hypoxia as a single toxicity axis, on the strength of 11 of 13 treatment-related grade 3 events sitting there.
- The exposure-response analysis splits them.
- PMID 38752556 (Marathe, J Clin Pharmacol 2024;64:1246-1258, Merck plus Certara, verified live) reports a POSITIVE exposure-response relationship for grade 3 or worse ANAEMIA and a LACK of any exposure-response relationship for grade 3 or worse HYPOXIA. [38752556]
- If one scales with drug exposure and the other does not, they are not the same liability and a dose reduction should not be expected to buy both back.
- The same analysis reports that grade 3 or worse anaemia incidence depends significantly on BASELINE HAEMOGLOBIN, which is a documented effect modifier and an independent argument for a pre-dose measurement in any patient starting the drug.
- Merck examined subpopulations and recommended no a priori dose adjustment for any of them.
- SEPARATE AND IMPORTANT: this paper is a population PK/PD MODEL, which is also the source of the label''s claim that EPO suppression returns to baseline by week 12.
- A population model reports a population relationship and CANNOT exclude individual patients who never recover, so the week-12 recovery should be cited as a modelled population statement rather than an observed universal.
- Resolving that needs the full text''s individual-level plots or the FDA clinical pharmacology review for NDA 215383, neither of which this project has retrieved.

## 2026-12-21 - Ascorbate substitutes chemically for the duodenal step HIF-2 blockade breaks hardest

- Finding id: ascorbate-ferrireductase-duodenal-rescue | verdict: Added | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320946 (2026-12-21T17:47:41.032859-05:00)

- The cheapest and lowest-toxicity item this lane produced.
- PMID 16286504 states that Fe(III) must first be reduced by ascorbic acid and surface ferrireductases, among which is duodenal cytochrome B (DCYTB/CYBRD1). [16286504]
- DCYTB falls about 85 per cent in the intestine-specific Hif2a knockout (19352007), so ascorbate is a chemical substitute for the exact apical step that HIF-2 blockade impairs most, requiring no new mechanism and no new molecule. [19352007]
- It also resolves a conflict in our own files: because factor inhibiting HIF is not an established HIF-2a regulator (12832481 reports it selectively inhibiting HIF-1a transcriptional activity with no effect on HIF-2a, in mouse embryo fibroblasts, confounded by cytoplasmic trapping of HIF-2a in that system), the remaining ascorbate target among the hydroxylases is PHD, which is the degradation route and therefore already closed in a pVHL-null cell. [12832481]
- So vitamin C is MORE exempt by the direct hydroxylase route than our backbone file argued, and its relevance here is an iron question at the duodenum, both as the opportunity and as the concern.
- THE SAME SENTENCE CUTS THE OTHER WAY AND BOTH MUST BE CARRIED: deleting Cybrd1 outright produces no obvious phenotype in mice, which the authors read as ferrireductase redundancy, so the 85 per cent DCYTB fall is probably NOT the load-bearing limb of the Hif2a knockout phenotype.
- DMT1 at minus 80 per cent is, and ascorbate does not substitute for a transporter.
- Expect ascorbate to rescue the redundant step only, which bounds the size of any benefit.
- EVIDENCE GRADE: 16286504 is a REVIEW and therefore secondary, and the primary Cybrd1 knockout paper has not been resolved, so no knockout result should be quoted beyond the review''s own wording. [16286504]
- Nothing here has been measured in a human on a HIF-2 inhibitor.

## 2026-12-21 - Confirming a fact appears in a paper is not the same as agreeing with the paper, and three B4 rows changed when we asked what the authors concluded

- Finding id: ask-what-the-authors-concluded | verdict: Caveat | line: Board sourcing method, all six boards | source: pdo_ops_log 320944 (2026-12-21T17:43:07.007199-05:00)

- Tonight's checks all confirmed that cited papers exist and that each row's facts appear in them.
- None asked what the authors themselves concluded, and that question changed three B4 rows.
- Boswellia: we had the right reading but were silently contradicting a published conclusion, because the trial concludes the extract could potentially be steroid-sparing while the same abstract reports the dexamethasone dose was not statistically different between arms.
- The row now names that conclusion and says why we depart from it, which matters here because B4 also ranks dexamethasone and a steroid-sparing agent would be scored against it.
- LOX: the authors do conclude what the row rests on, including that LOX inhibition remains effective in belzutifan-resistant G323E tumours, so the competing-interests statement had to travel with it verbatim, and the patent inventorship on the exact asset the row names was missing.
- Dasatinib plus quercetin: it cut both ways, weakening one of our own toxicity filters because the authors frame the pair as hit-and-run dosing with elimination half-lives under eleven hours rather than chronic exposure, while also weakening the row because the human endpoint is physical function and feasibility rather than lesion clearance.

## 2026-12-21 - A check nobody ran: what did the authors conclude?

- Finding id: b5-vet-authors-conclusion-check | verdict: Corrected | line: B5 leak board, every ranked row | source: pdo_ops_log 320932 (2026-12-21T17:38:39.445912-05:00)

- Every B5 check this evening confirmed that cited papers exist and that their numbers appear in them.
- None asked what the authors themselves concluded.
- Run on the four papers whose rows rest entirely on them, it changed three.
- 12576462 concludes IN the celecoxib row's favour and no version of the row said so: the authors support COX-2 inhibitors as alternatives to glucocorticoids for peritumoral oedema, by a microglial COX-2/PGE2 mechanism. [12576462]
- 41212418 was being quoted against tocilizumab, but its authors call intratumoral tocilizumab safe and merely not effective at the dose and frequency used, and recommend higher doses - a dose-level negative, not a target-level one. [41212418]
- 21287538's authors conclude Boswellia could be steroid-sparing while their own secondary endpoint found dexamethasone dose no different between arms, and they themselves write the effect may be an additional antitumour effect, i.e. growth rather than leak. [21287538]
- 22819056 passed unchanged. [22819056]
- Separately, 22819056 and 1326566 give histamine opposite signs in the same board; they are opposing receptor arms and must be read together. [22819056, 1326566]

## 2026-12-21 - Dexamethasone rows never mentioned adrenal nodules, and the short diagnostic probe is the most exposed position rather than the safest

- Finding id: glucocorticoid-catecholamine-crisis-adrenal-mass | verdict: Caveat | line: B4 dexamethasone rows; dexamethasone holds three ranked positions across B4 and B5 | source: pdo_ops_log 320930 (2026-12-21T17:37:10.881042-05:00)

- Glucocorticoid-triggered catecholamine crisis in a patient with an adrenal mass is published and dose-dependent, which is directly on-point because adrenal phaeochromocytoma is a core von Hippel-Lindau manifestation.
- Four cases with one death are reported, two of them during high-dose dexamethasone suppression testing; a review of twenty-five cases found no crisis after a low-dose one-milligram test but three after high-dose testing with one death, three deaths among sixteen patients given therapeutic glucocorticoids, four among six after cosyntropin, and no biochemical phenotype that predicted who crashed; and one crisis began two hours after a two-milligram dose in a woman whose catecholamines and urinary vanillylmandelic acid were all normal beforehand, so a clean screen is necessary but not sufficient.
- The uncomfortable consequence is that the short diagnostic probe is the most exposed of the three dexamethasone positions rather than the safest, because a dose sized to move an imaging endpoint is a high dose.
- Written on both B4 rows as a caution with the dose dependence named, not as a recommendation either way.

## 2026-12-21 - HIF-2 runs duodenal iron absorption in mice; in humans it has never been measured

- Finding id: hif2-duodenal-iron-mouse-strong-human-empty | verdict: Caveat | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320926 (2026-12-21T17:35:21.695171-05:00)

- The mechanism we have been citing is real and it is a MOUSE mechanism.
- Intestine-specific Hif2a knockout gives duodenal DMT1 down about 80 per cent, Dcytb down about 85 per cent and ferroportin down about 50 per cent on normal chow, with HIF-1a doing nothing (PMID 19352007; n per group is not in the retrievable text, so do not invent one). [19352007]
- Dcytb and Dmt1 are direct HIF-2a targets (19147412). [19147412]
- Ferroportin is both: HIF-2a drives the acute arm through the IRE-less FPN1B promoter, so the duodenum is wired to bypass the iron-regulatory-protein brake (21419768, 19416716). [21419768, 19416716]
- Importantly, hepcidin to ferroportin to enterocyte iron to prolyl hydroxylase to HIF-2a is ONE SERIES CIRCUIT (30352047), so HIF-2-mediated and hepcidin-mediated are not rival mechanisms and should stop being written as such. [30352047]
- The feedback loop runs the wrong way for patients on this drug: a 5-prime iron-responsive element in EPAS1 means iron deficiency further represses HIF-2a translation (23395174, 23777768; tempol reverses Chuvash polycythaemia and the effect is abrogated by Irp1 ablation, 29480820), so HIF-2 blockade plus iron deficiency is reinforcing rather than self-limiting. [23395174, 23777768, 29480820]
- That last step is INFERRED.
- The human side is nearly empty and two nulls are load-bearing: the only direct measurement of human iron absorption under chronic hypoxia is NULL (55Fe/59Fe, n=11 at 3450 m versus 13 at 630 m, reference dose 32.0 versus 31.1 per cent, NS, PMID 9754401), and the only trial with absorption as a primary endpoint is null and underpowered (ALTAI, n=25, roxadustat, PMID 38280066). [9754401, 38280066]
- Chuvash VHL R200W carries a hepcidin endpoint, 8.1 versus 26.9 ng/mL, p<0.001, n=90 versus 52 (21876117), never an absorption endpoint. [21876117]
- No hypoxia-response element has been mapped in the HUMAN CYBRD1 promoter.
- DO NOT CITE PMID 41911375 for any of this: it is a GeneReviews chapter on mosaic EPAS1, not a paper. [41911375]
- PMID 33732976, the pooled PHI analysis, is RETRACTED (notice 35257087). [33732976, 35257087]

## 2026-12-21 - A per-patient monitoring panel that separates iron restriction from EPO suppression on belzutifan

- Finding id: iron-anaemia-separating-panel | verdict: New probe | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320924 (2026-12-21T17:35:21.695171-05:00)

- Because EPO returns to baseline by week 12 while the anaemia persists, week 12 is an index visit at which the two mechanisms give different answers.
- Timepoints: T0 before the first dose and before any ESA or transfusion (non-negotiable), day 14, day 28-35, WEEK 12, week 24, read as change from T0.
- Panel: full blood count with MCV, MCH and RDW; ABSOLUTE reticulocyte count; reticulocyte haemoglobin content, Ret-He or CHr, which must be requested by name and is the highest-yield item (cutoff under 26 pg, in the source study ferritin had NO predictive value, p=0.97, PMID 10376576; Ret-He under 27.2 pg, AUC 0.913, n=1500, PMID 16999719); serum iron, transferrin or TIBC, TSAT and ferritin; soluble transferrin receptor and the sTfR over log-ferritin index, the best discriminator against marrow iron at AUC 1.00 (PMID 9028338), read against the performing laboratory's own cutoff since none is standardised (PMID 31850722); CRP, MANDATORY, or ferritin is uninterpretable; serum EPO at a consistent time of day; creatinine and eGFR; HEPCIDIN at T0 and week 12, which is the pivot; erythroferrone if available; and once at T0, faecal immunochemical test, B12 and folate. [10376576, 16999719, 9028338, 31850722]
- DECISION RULE: at week 12, with EPO back at baseline, Ret-He and TSAT falling means iron restriction and unchanged means loss of drive.
- If iron restricted, hepcidin LOW means absorptive loss, while hepcidin INAPPROPRIATELY HIGH with a normal CRP means erythroferrone-loss sequestration, which needs intravenous iron AND an ESA rather than oral iron.
- A normal ferritin does not exclude iron restriction, and a normal MCV before about three months means nothing.
- The panel cannot test a cell-intrinsic erythroid HIF-2a effect; five searches returned nothing usable on that.

## 2026-12-21 - The SGLT2-inhibitor medullary hypoxia worry rests on one study and does not replicate

- Finding id: sglt2-medullary-hypoxia-does-not-replicate | verdict: Corrected | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320922 (2026-12-21T17:35:21.695171-05:00)

- We recorded that empagliflozin LOWERS medullary oxygenation on randomised MRI (R2* 25.4 vs 24.5 Hz, p=0.016).
- The source is one study, PMID 36746803, n=20 per arm at 32 weeks. [36746803]
- Four of six controlled imaging studies find oxygenation improved or unchanged: GLUTRON, randomised, found dapagliflozin significantly REDUCED medullary R2*, meaning IMPROVED oxygenation, p=0.015, with dapagliflozin the sole independent determinant, beta -14.4 (-23.9 to -4.89), p=0.003 (PMID 41223002); canagliflozin -29.2 per cent (34481963); 38117325; and Zanchi in non-diabetics found no change with EPO unchanged (32567439). [41223002, 34481963, 38117325, 32567439]
- Only 36746803 and an n=12 pilot (42244145) find worsening. [36746803, 42244145]
- Note that the two headline p-values are 0.015 and 0.016 in OPPOSITE DIRECTIONS and are trivially transposed, so quote the PMID with the number.
- A second correction to the same paragraph: CAMEO-DAPA directly measured plasma volume at -285 mL (-510 to -60, p=0.014) and NO significant effect on red blood cell volume (PMID 37534453, n=37, 24 weeks), so our line that part of the haematocrit rise is cosmetic understates it, and no SGLT2 inhibitor study has ever measured total haemoglobin mass. [37534453]

## 2026-12-21 - The HIF-2-independent hepcidin arm of SGLT2 inhibition does not survive verification

- Finding id: sglt2-hepcidin-arm-not-hif2-independent | verdict: Corrected | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320920 (2026-12-21T17:35:21.695171-05:00)

- Our own 12-21 B7 sprint recorded that dapagliflozin's anaemia benefit splits into an EPO arm that belzutifan should blunt and an iron/hepcidin arm that is HIF-2-independent and would survive.
- That split rested on Empire HF reporting erythroferrone UNCHANGED (PMID 36377106, verified exact: EPO +2.6 IU/L p=0.0046, hepcidin ratio 0.76, 0.59-0.97, ERFE 1.17, 0.86-1.60, n=190). [36377106]
- It is one trial against two.
- EMPEROR, n=1,139 with biomarkers at baseline, 12 and 52 weeks, measures ERYTHROFERRONE UP BY MORE THAN 40 PER CENT alongside raised EPO and TfR1 and falling hepcidin, and the authors describe a functional EPO-erythroferrone-TfR1-hepcidin axis that the drug further heightens (PMID 40335252). [40335252]
- Ghanim 2020 (PMID 32044999), our own source for dapagliflozin lowering HIF-1a and raising PHD2, also reports erythroferrone INCREASED. [32044999]
- And the genetics are against a parallel arm: HIF-mediated hepcidin suppression requires EPO induction in vivo, with hepcidin no longer suppressed when erythropoiesis is inhibited pharmacologically despite profound EPO elevation (PMID 23114598). [23114598]
- Renal EPO is wholly HIF-2 (20016470, 20628150) and HIF-2a deletion abolishes the EPO polycythaemia of pVHL-deficient mice (17404621). [20016470, 20628150, 17404621]
- Packer's claim that SGLT2 inhibitors selectively raise HIF-2a (37231827) is a review, not a measurement. [37231827]
- NOBODY HAS TESTED HIF-2 DEPENDENCE OF ANY SGLT2 INHIBITOR EFFECT, and ClinicalTrials.gov checked live returns 49 belzutifan trials and ZERO with any SGLT2 inhibitor.
- CONCLUSION: belzutifan should be expected to blunt BOTH arms, so an SGLT2 inhibitor cannot be scored as a mechanism-independent fix for the anaemia.
- Partial hope remains, and it comes from the label rather than the hypothesis: EPO suppression is transient and back to baseline by week 12, so an SGLT2 inhibitor added late meets a restored EPO arm.

## 2026-12-21 - Belzutifan EPO suppression is transient; the anaemia is not, by years

- Finding id: belzutifan-anaemia-outlives-epo | verdict: New finding | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320918 (2026-12-21T17:35:21.695171-05:00)

- EPO on belzutifan is not an unmeasured assumption.
- The Welireg US PI section 12.2 reports plasma EPO falling dose- and exposure-dependently to about 60 per cent below baseline at 2 weeks and RETURNING TO BASELINE BY 12 WEEKS (supporting PMID 38752556; phase 1 PMID 33888901, itself corrected by 34453144). [38752556, 33888901, 34453144]
- In five phaeochromocytoma-paraganglioma patients EPO fell 97 per cent while haemoglobin fell only 13 per cent (PMID 41043588). [41043588]
- But anaemia begins at a median of 29 days (LITESPARK-005, -015) to 42 days (LITESPARK-022) and persists across 48.7 months of median exposure, with 25 per cent requiring an ESA.
- An anaemia that outlives its stated cause by years is not explained by it.
- That argument needs no new data.
- What is NOT shown is iron restriction: live searches for belzutifan with MCV, microcytosis, reticulocyte, transferrin saturation, iron deficiency, hepcidin and mean corpuscular volume all return zero, and NO MCV DATUM ON BELZUTIFAN EXISTS ANYWHERE, in any trial or case report.
- A falling MCV would be the cheapest single discriminator in the lane.
- The likeliest unifying account, INFERRED not measured, is low EPO to low erythroferrone to de-repressed hepcidin to iron sequestration, plus loss of the direct duodenal HIF-2 drive; the human mirror image is VHL/HIF2A erythrocytosis with high erythroferrone and suppressed hepcidin (PMID 37246471, n=21, Chuvash-type homozygous, not classic VHL). [37246471]
- TOXICITY YARDSTICK, both figures, never collapsed: 18 per cent grade 3 TREATMENT-RELATED, n=61, median 49.9 months (PMID 40228516), and in the CNS-HB subgroup n=50 at 38 months, 46 per cent grade 3-5 ALL-CAUSE, 4 per cent grade 4, 2 deaths unattributed (PMID 39284337). [40228516, 39284337]
- 11 of 13 treatment-related grade 3 events sit on the anaemia, fatigue and hypoxia axis.
- Every LITESPARK-004 figure is PROVISIONAL: three published corrections exist (40609591, 39481413, 39986707) and none can be retrieved. [40609591, 39481413, 39986707]
- Confounder to state every time: 77 per cent of that cohort had prior renal surgery, an uncontrolled competing cause of reduced EPO-producing mass.

## 2026-12-21 - HIF-2 inhibitor trials collected iron panels and never reported a single value

- Finding id: iron-panels-collected-never-reported | verdict: New finding | line: Iron and hepcidin lane, opened 12-21 | source: pdo_ops_log 320912 (2026-12-21T17:34:13.157467-05:00)

- Our standing line was that no belzutifan study reports an iron index.
- The accurate and more actionable finding is that the data were COLLECTED and never published.
- NCT03108066 (PT2385 in VHL-associated ccRCC, completed, 4 actual, results posted) specifies in protocol section 12.1.7.3 an iron panel of iron, ferritin, transferrin saturation and total iron binding capacity at screening and every 4 weeks for the first year; the posted results carry zero iron values. [NCT03108066]
- NCT05935748 (NKT2152-202, terminated, 18 actual) specifies iron, ferritin and TIBC on its own schedule-of-assessments row. [NCT05935748]
- Both LITESPARK-004 reports state verbatim that assessments included haematology, serum chemistry, iron and pregnancy, q2 weeks to week 5 then q30 days to week 25 then q12 weeks, across 61 patients over about 49 months, and report no values.
- The Welireg US label (SPL v14, effective 2026-11-06) contains the word iron zero times in 41 sections against anemia 53 and hemoglobin 37; monitoring is haemoglobin-only.
- All 55 HIF-2 antagonist trial records were grepped for 12 iron terms with zero hits.
- One iron-adjacent index IS published: PMID 31727677 gives per-patient reticulocyte fall at 2 weeks on PT2385, n=10 at 800 mg BID or above, median about 50 per cent, with EPO falling in 9 of 10. [31727677]
- CAVEAT: every LITESPARK-004 figure is provisional, since three published corrections exist and none can be retrieved.

## 2026-12-21 - A mis-citation I suspected and briefed two reviewers to find does not exist

- Finding id: vet-my-own-wrong-suspicion-34638286 | verdict: Corrected | line: B3 rank 9 belzutifan plus pembrolizumab and B3 rank 16 belzutifan plus fingolimod | source: pdo_ops_log 342067 (2026-12-21T17:31:56.968191-05:00)

- I flagged PMID 34638286 as a probable mis-citation because it sits on both a fingolimod row and a pembrolizumab row, and I briefed two reviewers independently to check it. [34638286]
- It is not an error.
- The paper's therapeutic agent is FTY720, which is fingolimod, so the fingolimod use is correct; and the same abstract states that HIF-2alpha inhibition strongly suppresses T cell activation in ccRCC and concludes that HIF-2alpha inhibitors might therefore be contraindicated for combination therapies with immune checkpoint inhibitors, so the pembrolizumab use is correct too.
- One paper, two legitimate uses, and the cross-reference is the most valuable thing on either row.
- Recorded because the suspicion was mine and the board should not inherit it.
- A second methodological note from the same run, worth keeping: one reviewer reported that it guessed five PMIDs for a secondary-malignancy literature it expected to exist and all five resolved to unrelated papers, including a Great Oxidation Event paper and a galectin-3 paper; it discarded them and searched instead, and nothing fabricated reached its output.
- That is a live demonstration from inside this run of why the verify-every-PMID rule exists.

## 2026-12-21 - Two rows carry penalties that are the inverse of the truth, and both are upgrades rather than repairs

- Finding id: vet-two-upgrades-penalties-were-inverted | verdict: Corrected | line: B5 rank 7 celecoxib and B2 rank 4 acetazolamide/methazolamide | source: pdo_ops_log 342063 (2026-12-21T17:31:56.931311-05:00)

- CELECOXIB, B5 rank 7, is labelled animal and states it has no brain-oedema evidence of its own.
- It has a human randomised trial with oedema VOLUME as the primary endpoint: 23551657, 44 patients, celecoxib 400 mg twice daily, significant shift to reduced perihaematomal oedema expansion at p=0.005, with reduced haematoma expansion at p=0.046. [23551657]
- Corroborated in millilitres by 19168192, follow-up oedema 30.2 plus or minus 17.7 against 55.5 plus or minus 40.6 mL, p=0.027. [19168192]
- Wrong disease, right endpoint class, and the same intracerebral-haemorrhage data WEAKEN the bleed objection because celecoxib reduced haematoma expansion and COX-2 selectivity spares platelet thromboxane.
- On B5's own carrying criterion it outranks the Boswellia row sitting above it.
- ACETAZOLAMIDE, B2 rank 4, penalises itself for the inverse of the truth: it argues that the isoforms acetazolamide inhibits best are the ones least present, naming CA1 and CA2 as its two highest-affinity targets.
- Verified from the source table, acetazolamide Ki is 250.0 nM at hCA I, 12.0 at hCA II, 25.0 at hCA IX and 5.7 nM at hCA XII, so CA XII is its single highest-affinity isoform of the four and is the clone's dominant transcript at 46 per cent with padj 7e-4, while CA I is its weakest by 44-fold.
- Three sibling rows carry the correct ordering, so the error did not propagate, but the row penalising itself is the one sitting on the low-toxicity partner board.

## 2026-12-21 - The board's most interesting unproven idea is half-refuted by work it does not cite, and carries no citations at all

- Finding id: vet-arnt2-half-refuted | verdict: Corrected | line: B3 rank 13 and B4 rank 14, the ARNT2 lead | source: pdo_ops_log 342061 (2026-12-21T17:31:56.913038-05:00)

- 12239177 shows EMSA with the human EPO enhancer HRE giving accumulation and binding of HIF-1 complexes containing both ARNT1 and ARNT2, against the row's premise that ARNT2 dimers do not transactivate the EPO HRE. [12239177]
- 9787178 found EPO mRNA in all 11 hemangioblastomas examined, with in-situ hybridisation localising EPO production to the neoplastic stromal cells, the compartment the row calls EPO-blind. [9787178]
- The belzutifan question is settled and on one point in the row's favour: 36167425, a 2.75 angstrom crystal structure, shows belzutifan binds inside the PAS-B pocket of HIF-2alpha and destabilises dimerisation allosterically through HIF-2alpha M252, so the binding site is entirely on the alpha subunit and which beta subunit is present cannot affect whether belzutifan BINDS. [36167425]
- Whether the weakened interface also disrupts an alpha/ARNT2 dimer is untested, and that is inference.
- Never studied in HB is correct; never studied in any HIF-driven tumour is not - ARNT2 forms functional HIF complexes in vivo and restores hypoxia-induced gene expression in ARNT-deficient cells, and two glioblastoma papers put it in contradictory directions.
- The row occupies ranked slots 13 and 14 of two therapy boards while declaring itself not a therapy, and the B3 and B4 copies have diverged into different texts.

## 2026-12-21 - IL-6/JAK/STAT3 holds six ranked slots across three boards and two of them are the same paper twice

- Finding id: vet-one-bet-counted-many-times | verdict: New finding | line: B3 ranks 4 and 12, B4 ranks 6, 12 and 13, B5 rank 10; and the nine VEGF positions | source: pdo_ops_log 342057 (2026-12-21T17:31:56.877016-05:00)

- IL-6 signals through JAK1/2 to STAT3, so the kinase rows are the same node one step down and strictly broader than the receptor rows.
- B3 rank 12 and B4 rank 13 are the same single paper, the same claim, the same corrigendum and the same gate under two names, and B4 rank 13's stored citation list is EMPTY while its prose asserts two PMIDs by number.
- Two rows on one board also point in opposite directions on erythropoiesis ten ranks apart: B4 rank 6 wants haemoglobin raised while B4 rank 12 wants the EPO-receptor/JAK2/STAT5 loop blocked.
- The CRP-high gate on three of these rows cannot survive its own intervention, because tocilizumab abolishes CRP by direct action, so CRP can select a patient and can never follow one, which is stated nowhere.
- Separately, VEGF blockade occupies nine ranked positions with the 2026-12-13 retirement applied to some and not others, and B4 rank 9 is the dangerous one: the retirement exists only in the agent string while why, test and note carry nothing, so at render level 2 it displays as a live recommendation.
- The identical defect was repaired on the B5 bevacizumab row the same day, and B6's own note records Same defect found on B4 the same day - found, never fixed.

## 2026-12-21 - The only non-clinical support under both lanreotide rows ran 125 to 4000-fold above attainable plasma

- Finding id: vet-octreotide-unit-error | verdict: Corrected | line: B1 rank 11 and B2 rank 8, the somatostatin analogue rows | source: pdo_ops_log 342055 (2026-12-21T17:31:56.857092-05:00)

- The paper behind both rows ran its stromal-cell kill at 0.5 to 8 micrograms per millilitre and states those are serum-attainable concentrations in patients, citing its own reference 24.
- That reference is 8287633, Clinical pharmacokinetics of octreotide, which states mean peak plasma concentrations of 2 to 4 micrograms per LITRE at 50 to 100 micrograms. [8287633]
- That is 0.002 to 0.004 micrograms per millilitre.
- The cultures therefore ran 125 to 4000-fold above attainable plasma, almost certainly micrograms per litre read as micrograms per millilitre.
- This voids the ug/mL off-target cytotoxicity independently of the endothelial-compartment argument, and no row in either packet mentions exposure at all.
- Necessary precision so the boards do not overreach: it does NOT void receptor-mediated SSTR2 agonism, which IS achievable at clinical nanogram exposure because sst2 affinity is sub-nanomolar.
- What survives is therefore endothelial SSTR2 agonism and nothing else, which is action on the vascular bed that belzutifan already suppresses in patients on long-term therapy, and so falls under the heavy redundancy penalty.
- Also unreconciled inside the same paper: Methods list concentrations as 0, 0.5, 1, 4 and 8 ug/ml while Results report 0.5, 1, 2, 4 and 8 ug/ml, and stromal purity at harvest was only 60 plus or minus 16 per cent.

## 2026-12-21 - Eight demotions were decided today, written into the note field, and never applied to a rank

- Finding id: vet-demotions-decided-never-executed | verdict: Corrected | line: B1 ranks 3, 4, 5, 15, 16, 17; B4 rank 5; B5 rank 6 | source: pdo_ops_log 342051 (2026-12-21T17:31:56.817196-05:00)

- This is the live gap between today's earlier vetting and the live board.
- Quoting the stored notes.
- B1 ranks 4 and 5, the two intravitreal rows: ROUTE CAP, demoted below every systemically delivered agent on B1, rank decided under the programme lead's 12-21 standing order, not executed from this thread.
- They are still at 4 and 5.
- B1 rank 3, propranolol: Target rank 7 decided here under the programme lead's 12-21 standing order, NOT EXECUTED FROM THIS THREAD, rank for all six boards lives in one payload object and a rank thread was writing tonight so the number was handed to the thread holding the write rather than appended concurrently.
- It is still at 3, so the hand-off did not arrive.
- B1 ranks 15, 16 and 17, statin, metformin and 177Lu-DOTATATE: verdict DEMOTE, recommendation only, rank not changed.
- B4 rank 5 and B5 rank 6, Boswellia: the note states the target-absent flag is why Boswellia now sits last of the leak-directed entries on B5 at rank 10 rather than at rank 5, while B5 has it at 6 and B4 at 5, so the demotion recorded as done was applied to neither row.
- This pass agreed independently with the direction of every one of these, reached without the reviewers seeing them.

## 2026-12-21 - The renderer never selects the note field, which is where the board keeps its own verdicts and safety flags

- Finding id: vet-note-field-hides-the-verdicts | verdict: New finding | line: Board rendering, all six boards - 70 of the 80 ranked non-belzutifan rows | source: pdo_ops_log 342049 (2026-12-21T17:31:56.795428-05:00)

- Read from pg_get_functiondef for pdo_brief_board_html rather than inferred: the b1..b6 branch selects a.k, a.name, a.level_label, a.form, a.why, a.ids and a.search, and does not select a.note at all.
- Seventy of the eighty ranked non-belzutifan rows carry note text.
- What is invisible includes four recorded DEMOTE verdicts on B1 carrying the words rank not changed, roughly ten UNSOURCED or DO NOT CITE flags, the Boswellia target-absent flag recording PTGES at 0.00 FPKM in all three hemangioblastoma nodule samples, and the famotidine retirement.
- Four further rendering limits read from the same source: p_limit defaults to 15 so B1 ranks 16 to 17 and B5 ranks 16 to 17 do not appear on a default render; at p_level 2 or above only ranks 1 to 5 keep the full why and every other row renders pdo_brief_lead_sentence, a first sentence with a 180-character fallback; ranks 1 to 5 are themselves capped by pdo_brief_why_cap at 500 characters; and pdo_brief_ids_html carries p_max 5 so a row's sixth and later PMIDs never render, which affects seven ranked rows, with B6 rank 1 storing eleven.
- Confirms and extends ops_log 320696 and 320806 with the function source.

## 2026-12-21 - Esomeprazole 40 mg interacts with the belzutifan backbone and with the top-ranked TKI, and no row records either

- Finding id: vet-esomeprazole-two-interactions | verdict: New finding | line: The belzutifan backbone itself, and B1 rank 7 / B3 rank 5 / B6 rank 3 pazopanib | source: pdo_ops_log 342047 (2026-12-21T17:31:56.770342-05:00)

- Found twice, independently, by two reviewers on unrelated packets.
- FIRST, against the backbone: esomeprazole is a CYP2C19 inhibitor and belzutifan is cleared by CYP2C19 and UGT2B17.
- The WELIREG label section 7.1 states that coadministration with CYP2C19 inhibitors may increase belzutifan exposure and directs monitoring for anaemia and hypoxia with a dose reduction as recommended.
- This applies to any patient taking esomeprazole with belzutifan, with no candidate drug involved, and it matters most in patients who are already anaemic on a drug causing decreased haemoglobin as a laboratory abnormality in 93% of patients, grade 3-4 7% (WELIREG label, LITESPARK-004, n=61).
- For scale, 37596839 puts dual UGT2B17 plus CYP2C19 poor metabolisers at 3.2-fold higher belzutifan AUC; single-enzyme inhibition sits below that but has not been quantified. [37596839]
- SECOND, against the highest-ranked VEGFR-TKI on the board: 23636448 studied that exact drug at that exact dose and found pazopanib AUC(0-24) down 40 per cent and Cmax down 42 per cent, concluding the combination should be avoided. [23636448]
- 33428771 shows one-hour spacing does not mitigate it, with 33.3 per cent of acid-suppressant users falling below the 20.5 mg/L target trough against 19.5 per cent of non-users. [33428771]
- 29487220 is the honest counterweight: 90 mRCC patients, no significant PFS or OS difference. [29487220]
- This is the exposure-limited objection the scoring rules call decisive, it lands on four ranked positions, and it appears on none of them.

## 2026-12-21 - Three ranked dexamethasone positions and none mentions the crisis risk in patients with an adrenal mass

- Finding id: vet-dexamethasone-pheo-contraindication | verdict: Caveat | line: B4 ranks 3 and 8, B5 rank 11 - every dexamethasone row on the board | source: pdo_ops_log 342045 (2026-12-21T17:31:56.740333-05:00)

- Glucocorticoid-precipitated catecholamine crisis in patients with an adrenal mass is published, reviewed and dose-stratified, and no dexamethasone row on either board carries it.
- 18299478 reports four cases with one death, two of them incidentaloma patients undergoing dexamethasone suppression testing. [18299478]
- 25940577 gives the usable dose cut: no crisis has ever been reported at 1 mg, while three crises and one death followed high-dose suppression testing in incidentaloma patients. [25940577]
- 20963573 records a crisis two hours after a 2 mg dose in a patient whose catecholamines, metanephrines and urinary VMA were all normal, so a clean screen is necessary and not sufficient. [20963573]
- The counter-intuitive consequence is that B4 rank 3, the short diagnostic probe, is the MOST exposed of the three rows rather than the safest, because a probe sized to move an imaging endpoint is a high-dose short exposure, the exact pattern implicated.
- Rank 3 is also the parent gate for B4 rank 8 and B4 rank 5, so leaving it ungated silently ungates two further rows.
- Separately verified: there is no published dexamethasone result in hemangioblastoma of any kind - PubMed returns three records for hemangioblastoma with dexamethasone, all ocular or unrelated, and ClinicalTrials.gov returns zero.

## 2026-12-21 - The cAMP/VEGF-C sign risk against cilostazol is resolved and not supported

- Finding id: b5-vet-cilostazol-camp-vegfc-sign | verdict: Corrected | line: B5 leak board, cilostazol (rank 2) | source: pdo_ops_log 320904 (2026-12-21T17:24:44.096834-05:00)

- Earlier on 2026-12-21 this row was written to carry an open sign risk: cilostazol raises cAMP, and a cAMP-driven mechanism could raise VEGF-C and worsen leak.
- RESOLVED AND NOT SUPPORTED.
- Under a cAMP rise VEGF-C falls or is flat in every measurement that exists - 8-bromo-cAMP lowered VEGF-C mRNA in human primary cells while VEGF-A rose in the same dish, four public human transcriptomes agree, a forskolin re-run puts VEGF-C at 0.52x control and negative in 4 of 4 replicates with its convertase falling alongside, and there is no cAMP response element in 4 kb of the promoter.
- The inverse test is the strongest part: cilostazol does raise circulating VEGF-A by 45-72% in humans, a stronger permeability agonist than VEGF-C, and across the label, 6,230 adverse-event reports and 1,337 patients randomised for 29 months the entire yield is three points of mild ankle oedema, with no lymphatic events and no retinal thickening.
- The PKA route also cannot reach HIF-2alpha: the site is an alanine in EPAS1, a natural copy of the dead mutant used in the paper that prompted the worry, and the only HIF-2alpha protein measurement after a cAMP agent found it fell.
- PMID 25070503 (a donepezil paper) and 34436399 are struck from the row. [25070503, 34436399]
- The ELISA this thread proposed could not have answered the question: no commercial assay distinguishes the mature VEGF-C that binds VEGFR-2, and an antiplatelet biases the serum measurement downward for a non-biological reason.

## 2026-12-21 - THE SINGLE ELISA WE PROPOSED CANNOT ANSWER THE QUESTION - no VEGF-C immunoassay resolves the mature form

- Finding id: vegfc-elisa-cannot-resolve-forms | verdict: Caveat | line: Cilostazol VEGF-C sign risk (B5 leak board) | source: pdo_ops_log 320896 (2026-12-21T17:19:40.760062-05:00)

- The 12-21 afternoon dive concluded one ELISA would settle whether cilostazol raises VEGF-C.
- It would not.
- Only the fully processed ~21 kDa mature form binds VEGFR-2 at an affinity that matters, and every commercial VEGF-C immunoassay is raised against the VEGF-homology domain, retained in every species from the 58 kDa precursor down.
- Manufacturer datasheets, labelled as such: R&D Quantikine DVEC00 and Invitrogen BMS297-2 make no form claim at all, and R&D AF752, the antibody in many DuoSets, is documented to show bands at approximately 52, 34 and 13 kDa, i.e. three forms at once.
- So a total-VEGF-C ELISA could read flat while mature VEGF-C doubled, or fall while it rose.
- Two further traps: VEGF-C is released from platelets during coagulation and thrombin activates it, so serum values are partly an ex vivo artefact and platelet-poor plasma is mandatory; and cilostazol is an antiplatelet, which perturbs that term downward for a non-biological reason.
- Form-resolving measurement in human biofluid has been done by IP-Western against the 58/31/29/21 kDa ladder, never by ELISA.

## 2026-12-21 - In a very large, well-ascertained human exposure the VEGF-C leak phenotype is absent, and ascertainment demonstrably worked

- Finding id: cilostazol-human-fluid-absence-informative | verdict: New finding | line: Cilostazol VEGF-C sign risk (B5 leak board) | source: pdo_ops_log 320894 (2026-12-21T17:19:40.760062-05:00)

- Label (8 placebo-controlled trials, n=1301 vs 973): peripheral oedema 4 / 9 / 7 per cent for placebo / 50 mg bd / 100 mg bd, NOT dose-monotonic, with no effusion, ascites, lymphoedema or weight-gain term anywhere in section 6 and no fluid warning in section 5.
- FAERS 6,230 reports: peripheral oedema ROR 0.92-0.96 vs clopidogrel and aspirin and ZERO lymphoedema, chylothorax, chylous ascites or lymphangioma, fewer than comparators (expected 7.2, observed 0, p 0.001).
- CSPS 2 (NCT00234065, 1,337 vs 1,335 aspirin, mean 29 months) posted 349 serious-AE terms and no serious fluid event in either arm; OxHARP asked about oedema face-to-face and found 9.2 vs 5.8 per cent, Q p 0.34, no moderate-severe case; the HFpEF trial had fewer oedema SAEs on drug than placebo; and one year of cilostazol left OCT central macular thickness unchanged in diabetic retinopathy (PMID 27378278). [NCT00234065, 27378278]
- STRONGEST FORM: the forward premise is partly confirmed and the consequence still did not follow, because cilostazol demonstrably raises circulating VEGF-A in humans (PMIDs 11524048, 27401788) and VEGF-A is a more potent permeability agonist on blood endothelium than VEGF-C. [11524048, 27401788]
- THREE LIMBS ARE EMPTY, NOT REASSURING: VEGF-C, Ang-2 and sFlt-1 have never been measured on cilostazol in any species; no cancer-incidence pharmacoepidemiology exists; and nothing here measures a VHL-null VEGFR-3-bearing tumour vessel.
- OxHARP also showed cilostazol raises cerebral blood flow, so hyperperfusion-driven peritumoral oedema is a separate mechanism this exposure does not exclude.

## 2026-12-21 - cAMP has never been shown to raise the VEGF-C convertase, and in brain EC it cuts the plasmin route

- Finding id: camp-processing-machinery-not-raised | verdict: New finding | line: Cilostazol VEGF-C sign risk (B5 leak board) | source: pdo_ops_log 320892 (2026-12-21T17:19:40.760062-05:00)

- Only fully processed VEGF-C binds VEGFR-2 at an affinity that matters, so the processing step can decide the sign even if transcript does not move.
- PubMed returns zero relevant hits for CCBE1, ADAMTS3 or ADAMTS14 crossed with any cAMP term; where measured, CCBE1 is flat to down and ADAMTS3 absent, unmoved, or down 27 per cent.
- The plasmin route splits by cell type: in HUVEC and aortic EC cAMP raises t-PA and lowers PAI-1 through a real CRE, which WOULD be a sign risk, but PMID 22178875 in human BRAIN microvascular endothelium found forskolin plus rolipram for six days cut t-PA protein to 35 +/- 7.0 per cent and t-PA mRNA to 32 +/- 7.7 per cent of control while raising TEER to 174 per cent and cutting albumin permeability to 21 per cent and 70 kDa dextran to 3.8 per cent. [22178875]
- THE WHOLE DOWNWARD-SIGN ARGUMENT FOR THE PLASMIN ROUTE RESTS ON THAT SINGLE 2011 PAPER FROM ONE LAB.
- The hoped-for closure fails: CCBE1 is detected in all brain cell types and plasmin, KLK3 and cathepsin D activate VEGF-C independently of the CCBE1/ADAMTS3 complex.

## 2026-12-21 - The VEGFC promoter carries no consensus CRE; its mapped elements are Sp1, AP-2, NF-kB and AP-1

- Finding id: vegfc-promoter-has-no-cre | verdict: New finding | line: Cilostazol VEGF-C sign risk (B5 leak board) | source: pdo_ops_log 320890 (2026-12-21T17:19:40.760062-05:00)

- Four independent promoter-mapping and reporter-deletion studies of the human VEGFC promoter across 22 years (PMIDs 9312130, 12471041, 23242251, 31545498) map Sp1, AP-2, NF-kB and AP-1 and not one maps a CRE. [9312130, 12471041, 23242251, 31545498]
- A scan of GRCh38 chr4:176,791,922-176,795,922 finds zero consensus CRE in 4 kb and exactly one weak half-CRE at about -8 from the TSS; CREB1, ATF1, CREM, ATF2 and ATF3 are all absent from the ENCODE clustered-TF track at this locus, and no CREB1 ChIP-seq exists in any blood or lymphatic endothelium.
- Sharpest mechanistic negative: PMID 14744769 shows COX-2 drives VEGF-C through EP1 but NOT through the Gs/cAMP-coupled EP2 or EP4. [14744769]
- DO NOT TREAT THIS AS CLOSING THE QUESTION: PMID 40020630 reports a CREB-dependent VEGF-C promoter reporter in lymphatic endothelium, which this architecture does not explain, and accessibility is not limiting (the promoter is an endothelial cCRE in a HUVEC DNase peak). [40020630]

## 2026-12-21 - Four public human cAMP transcriptomes put VEGFC down or flat; forskolin gives 0.52x, verified in-session

- Finding id: vegfc-down-four-camp-transcriptomes | verdict: New finding | line: Cilostazol VEGF-C sign risk (B5 leak board) | source: pdo_ops_log 320888 (2026-12-21T17:19:40.760062-05:00)

- GSE84541 re-analysed here: forskolin 10 uM 24 h in human KGN cells gives VEGFC log2FC -0.956 (0.52x), negative in 4 of 4 replicates across both dye orientations, p 0.028, 0.84th percentile of 34,184 probes, with positive controls CYP19A1 +3.995 and STAR +3.254 confirming the stimulus fired; ADAMTS3, the VEGF-C convertase, also fell (-0.461, p 0.020).
- GSE297400 roflumilast n=5 gives VEGFC -0.37 (p 0.005) and CCBE1 -0.58 (p 0.027); GSE202436 forskolin/formoterol in 5 donors is flat; GSE301373 PGE2 in retinal microvascular endothelium is -0.16 (padj 0.004).
- CRITICAL CAVEAT: the GSE297400 CILOSTAZOL arm shows no cAMP transcriptional response at all at 8 uM, so it is an uninformative null, not reassurance, and the GSE301373 sign convention was inferred not read.
- METHOD TRAP, paid for twice today: GSE84541 is dye-swapped in pairs, so averaging the deposited columns cancels every gene and makes the series look dead.

## 2026-12-21 - VEGF-C HAS been measured under a cAMP analogue in human cells, and it went DOWN

- Finding id: camp-lowers-vegfc-measured-human | verdict: Corrected | line: Cilostazol VEGF-C sign risk (B5 leak board) | source: pdo_ops_log 320886 (2026-12-21T17:19:40.760062-05:00)

- Our 12-21 afternoon record stated as verified that no study anywhere measures VEGF-C after any cAMP-raising drug.
- That is false.
- PMID 9348202 (Endocrinology 1997, human primary granulosa-luteal cells, Northern blot) reports verbatim that hCG and 8-bromo-cAMP DECREASED VEGF-C mRNA, maximal at 24 and 48 h, while VEGF-A rose in the same dish and VEGF-B was unmoved. [9348202]
- The isoform-selective pattern is harder to dismiss than a bare null.
- Honest limit: granulosa cells, not endothelium, and a 1997 Northern blot.

## 2026-12-21 - A bevacizumab hemangioblastoma trial does exist, it accrued one patient in twenty-eight months, and that is a feasibility datum rather than evidence

- Finding id: bevacizumab-hb-trial-exists-and-failed-to-accrue | verdict: Corrected | line: B4 bevacizumab rows | source: pdo_ops_log 320880 (2026-12-21T17:15:16.468627-05:00)

- Two B4 rows stated that no bevacizumab hemangioblastoma study exists.
- NCT01015300 does: bevacizumab monotherapy at 10 mg/kg fortnightly for six months, single group, Dartmouth-Hitchcock with Genentech as collaborator, early phase 1, primary endpoint radiographic response on MRI. [NCT01015300]
- It was terminated due to low accrual with one patient enrolled and no results posted, verified live today.
- At one patient it is evidence of neither efficacy nor failure, so the retirement of bevacizumab on B4 stands unchanged and still rests on the compartment-resolved dissociation finding (n=1).
- The scope matters and is now written into both rows: this was monotherapy, and the separate claim that no belzutifan plus bevacizumab and no belzutifan plus any anti-VEGF antibody has been registered or published was checked live the same day and remains true.
- The part nobody had written down is that a single-site trial of this drug in this disease, with the manufacturer collaborating, accrued one patient in roughly twenty-eight months.

## 2026-12-21 - The belzutifan toxicity yardstick was overstated, and every LITESPARK-004 figure is provisional

- Finding id: belzutifan-vhl-toxicity-yardstick-corrected | verdict: Corrected | line: Toxicity yardstick for every combination board | source: pdo_ops_log 320872 (2026-12-21T17:06:16.163286-05:00)

- The single figure our boards used for belzutifan alone in VHL - 18 per cent grade 3, no grade 4 or 5 - was overstated.
- Two figures are real and have to be quoted together with attribution, denominator and cutoff named: the full VHL cohort at 49.9 months is 18 per cent TREATMENT-RELATED grade 3 with no treatment-related grade 4 or 5, while the CNS-HB subgroup at 38 months is 46 per cent grade 3 to 5 ALL-CAUSE, that is 38 per cent grade 3, 4 per cent grade 4 and two deaths not attributed to treatment.
- Every added-toxicity judgement on a combination board was being made against the gentler of the two.
- On B3 the wording appeared on the lenvatinib row, where the 85.4 per cent grade 3 or worse of LITESPARK-011 was set against it, and is corrected in place.
- Separately, every LITESPARK-004 figure is provisional: that trial carries three published corrections, none of them retrievable, so their contents are unknown rather than immaterial - on B3 that touches the 44-versus-76 per cent cyst-versus-solid figures on the remnant gate row, now marked.

## 2026-12-21 - Quiescent is not senescent: the senolytic row has little substrate in the hemangioblastoma tumour cell

- Finding id: b4-senolytic-substrate-is-thin | verdict: Demoted | line: B4 remnant board, dasatinib plus quercetin | source: pdo_ops_log 320862 (2026-12-21T16:58:53.728845-05:00)

- B4 ranks a senolytic pair for clearing the quiescent post-belzutifan remnant, but on our own nuclei the senescence markers that would separate quiescence from senescence are low in the chr3-loss tumour clone: CDKN2A 10.0 per cent, CDKN1A 5.9, GLB1 18.6, and LMNB1 still retained at 16.4, where senescence is marked by its loss.
- MKI67 is 2.7, so the tumour clone is genuinely quiescent, which is a different statement.
- SERPINE1, the senescence-associated secretory marker, is the single most significant gene in the two-clone comparison and runs the wrong way, and BCL2L1, the anti-apoptotic dependency the pair exploits, sits at 59.0 per cent on endothelium against 31.4 on the tumour clone.
- The human senolytic effect itself is real and now honestly sourced to two first-in-human studies.

## 2026-12-21 - A row can carry a real paper about the right drug that answers a different question, and a wrong citation is not evidence that none exists

- Finding id: a-displaced-citation-is-not-a-missing-one | verdict: Caveat | line: Board sourcing method, all six boards | source: pdo_ops_log 320860 (2026-12-21T16:58:53.728845-05:00)

- The daily briefing attaches the newest PubMed hit on the drug name, so a row can end up with a real paper about the right drug that answers a different question, or with a newer paper in place of an older one.
- Both look like an absence of evidence and both invite stripping the citation, which loses more than it fixes.
- On B4 it cost two agents their standing in one day: tocilizumab was retired partly on a Castleman-disease paper, when the only direct barrier-integrity study the drug has existed and had simply never been found; and dasatinib plus quercetin stood on a gastric-pH bioavailability study in healthy subjects, a real dasatinib paper answering a pharmacokinetic question rather than a senolytic one.
- A second lesson came out of correcting the first: displacement itself has to be checked against the primary record before it is asserted.
- 36624478 was reported as displaced from the tocilizumab row and the snapshots, sent briefs and archived prose show it was never on it. [36624478]
- Restoring a row from our own memory recovers what we wrote down, not what the row actually had.

## 2026-12-21 - Tocilizumab's only direct barrier endpoint is a spinal cord study, and it was never on the board

- Finding id: b5-vet-tocilizumab-barrier-citation-restored | verdict: New finding | line: None | source: pdo_ops_log 320856 (2026-12-21T16:52:25.031898-05:00)

- The B5 tocilizumab row had no direct barrier or permeability endpoint of any kind.
- 36624478 (Fluids Barriers CNS 2023) gave tocilizumab intrathecally in mouse spinal cord crush injury and raised claudin-5 and ZO-1 between vascular endothelial cells while reducing blood-spinal-cord barrier leakage. [36624478]
- It is the only direct barrier-integrity endpoint this agent has anywhere, and it is in the cord, where much of this board's disease sits.
- PROVENANCE CORRECTED 2026-12-21: this is a NEW citation, not a recovered one - the audit thread checked all 24 snapshots, 76 sent briefs and 22 archived prose bodies and 36624478 appears in none, so the automated path never displaced it. [36624478]
- The id that path did displace on 12-20 was 43157602 (Brain Commun 2026, IL-6R blockade preserving the blood-brain barrier in ischaemic stroke, 108-patient tocilizumab arm), restored here. [43157602]
- Do not read this row as evidence that the automated path destroys content often.

## 2026-12-21 - The reasoning column is hidden at render level 2, and the fix has to be rank-independent

- Finding id: b3-level-2-reasoning-column-hidden | verdict: New finding | line: Board rendering | source: pdo_ops_log 320840 (2026-12-21T16:47:20.879931-05:00)

- At level 2 a row shows its reasoning only if it is in the top five, was moved up that day, or has no test field; everything else renders the test line and citations alone.
- The daily email renders at level 2, so on B3 the reasoning of fourteen of nineteen ranked rows had been invisible there every day, and those were almost exactly the rows this vetting pass had corrected: the cereblon/chromosome-3 kill on thalidomide, the checkpoint contraindication on pembrolizumab, the healthy-volunteer DDI study behind metformin, the powered S1P negative on fingolimod, the published corrigendum on ruxolitinib, the overall-survival caveat on lenvatinib, the 2-of-49 CNS figure on pazopanib and the closed unsourced flag on tocilizumab.
- Patching only the rows that fail today decays silently, because a top-five row drops out as soon as anything is promoted above it, so the decisive clause is now in the test field of EVERY ranked B3 row.
- Two separate traps were found while verifying: a level-2 check taken within an hour of a re-rank reads falsely clean, because nearly every row then counts as having moved that day; and position() against the rendered HTML fails on any probe slice containing an angle bracket or ampersand, which the renderer escapes.
- Propranolol, at rank 1, turned out to have a 49-character test field left from the November seeding.

## 2026-12-21 - The per-field truncation limit does not exist - retracted and re-measured

- Finding id: board-row-text-truncation-per-field | verdict: Corrected | line: Board rendering | source: pdo_ops_log 320818 (2026-12-21T16:28:15.118829-05:00)

- This row previously reported that pdo_brief_board_html truncates row text at about 2,630 characters per field, measured on the B3 LOX row.
- That is withdrawn.
- Re-measured on the same row after waiting out the sync lag: a 3,122-character test field renders to its last character at both level 0 and level 2.
- The original measurement was taken seconds after a write, while the renderer was still serving the previous version of the field, whose ending read as a hard cut at a fixed width.
- The LOX row has been restored to its full 3,121-character merged text with the GB2064 identity, dosing and conference readout put back, plus the live registry check.
- Nothing on B3 is now shortened to fit a limit.

## 2026-12-21 - Two B5 ranked positions rendered with no text at all, and the table feeding compound evidence is raw search output

- Finding id: b5-vet-blank-ranked-positions-and-search-cache | verdict: New finding | line: Board plumbing, found while vetting B5 | source: pdo_ops_log 320816 (2026-12-21T16:25:39.089187-05:00)

- B5 ranks 16 and 17, the retired ranibizumab/aflibercept and pazopanib positions, had NO display row joined to them: the 2026-12-16 sweep deleted ranibizumab text while the ranked list kept the position, and the only pazopanib row was keyed to the bare agent name so it never joined the retired-labelled ranked string.
- Both rendered as bare agent strings with no retirement reason.
- Reconstructed 2026-12-21.
- Separately: pdo_compound_evidence holds 6,630 rows across 1,005 compounds and is RAW PUBMED SEARCH OUTPUT, not curated evidence.
- Cilostazol, compound 1297, has six cached hits of which rank 1 is a donepezil paper and rank 3 is a PT-2385 ion-channel study where cilostazol appears only as a null co-application.
- All six genuinely mention cilostazol, so none is a filing error - but a boolean keyword cache ranked by relevance is being read as a row evidence table across the whole programme.

## 2026-12-21 - The three unsourced B5 rows are now sourced, and one of them had its own stated reason backwards

- Finding id: b5-vet-three-unsourced-rows-resolved | verdict: Corrected | line: B5 ranks 10, 12 and 13 - melatonin, escin, dexamethasone | source: pdo_ops_log 320814 (2026-12-21T16:25:39.089187-05:00)

- Melatonin: real animal evidence exists and is entirely acute injury - brain water 86.2 to 80.8 per cent in rat cold injury, Evans blue and intracranial pressure reductions after traumatic brain injury, MMP-9 and ZO-1 mechanism.
- None of it transfers to a chronic non-inflammatory HIF-2-driven lesion, and the only VHL bridge in the literature is a review about HIF-1 whose route runs through the VHL ligase complex that is absent here.
- The word harmless is retired: commercial melatonin products inhibited CYP2C19 in vitro and belzutifan is a CYP2C19 substrate.
- Escin: the row said its oedema evidence is peripheral not cerebral and that no brain-oedema trial exists.
- BOTH ARE FALSE - rat cerebral oedema evidence exists and NCT05263167 is a randomised placebo-controlled phase 4 with perihaematomal oedema volume as primary. [NCT05263167]
- It should still be retired, but on route and safety: oral absolute bioavailability is under 0.25 per cent, and the intravenous form causes ferroptotic nephrotoxicity and direct haemolysis of human red cells, which is the wrong companion for a backbone whose commonest toxicity is anaemia.
- Dexamethasone: its clinical benefit is functional, and its quantitative fluid evidence is thin and partly negative - minus 6 per cent diffusivity in 10 patients, and no significant oedema volume change in 28.

## 2026-12-21 - A PLVAP blocker would be predicted to worsen leak, and no serum PV-1 assay exists

- Finding id: b5-vet-plvap-polarity | verdict: Caveat | line: B5 rank 21, the PLVAP lead | source: pdo_ops_log 320812 (2026-12-21T16:25:09.593962-05:00)

- Every citation on the PLVAP lead resolves and every direction checks out, and it is the only row at the foot of this board whose evidence is actually about leak.
- But the polarity was never stated: in lung, HIF-2alpha directly occupies the PLVAP promoter to REPRESS it, and it is PLVAP RESTORATION that rescues transendothelial resistance and hyperpermeability (42727837). [42727837]
- So blocking PLVAP would be expected to make leak worse, and HIF-2 inhibition would be expected to de-repress it.
- The proposed readout also does not exist: there is no validated clinical serum or plasma PV-1 ELISA and no published human circulating PLVAP measurement in any disease - PV-1 is an integral transmembrane homodimer with no described shed form.
- The only PLVAP-directed agent ever built, CSR02-Fab-TF, NCT04601428, is terminated for logistical reasons, was intra-arterial to liver, and aimed at vascular occlusion rather than leak reduction. [NCT04601428]
- Confirmed as held: no PLVAP measurement exists in hemangioblastoma.
- The CNS precedent we never cited is PLVAP-marked permeable vasculature in WNT-medulloblastoma (27050100). [27050100]

## 2026-12-21 - Two ranked positions on the leak board have no permeability measurement in any cited source

- Finding id: b5-vet-two-rows-no-leak-endpoint | verdict: New finding | line: B5 ranks 19 and 20 | source: pdo_ops_log 320810 (2026-12-21T16:25:09.593962-05:00)

- The JAK1/STAT3 row cites a genome-wide CRISPR screen whose complete full text contains the words permeability, oedema, leak, cyst, fluid and extravasation ZERO times, against SOCS3 112 times.
- Every readout is HIF-2alpha level, enhancer-promoter looping, colony formation or xenograft volume.
- The LOX/LOXL2 row is the same shape.
- Both are HIF-2-stability and resistance-bypass mechanisms occupying ranked positions on a board whose question is fluid.
- The citations themselves are clean - the JCI corrigendum was read in full and corrects only duplicated qPCR confined to the A498 panel of Supplementary Figure 2G plus a Figure 1 legend typo, touching none of the SOCS3, JAK1-STAT3 or EPAS1-enhancer findings, with no retraction or expression of concern.
- One safety correction that cuts the other way: the JAK class boxed warning derives from ORAL Surveillance and attaches to the inflammatory-indication agents, NOT to oral ruxolitinib, which is the agent the paper actually used.

## 2026-12-21 - GB2064 is unobtainable and unadvanced, not discontinued - and it is the wrong enzyme either way

- Finding id: b5-vet-gb2064-dead-and-mismatched | verdict: Corrected | line: B5 leak board, LOX/LOXL2 line | source: pdo_ops_log 320808 (2026-12-21T16:25:09.593962-05:00)

- CORRECTED 2026-12-21: this row said GB2064 was dead and discontinued.
- That was our overstatement.
- Checked against the filing: Galecto became Damora Therapeutics (Nasdaq DMRA, March 2026) and moved to antibody work in blood disorders, and GB2064 appears in its own annual filing as a legacy asset it hopes a partner will take on.
- The trial record has not been updated in 32 months and both completion dates have passed in silence.
- Nobody is advancing it and there is no route to obtaining it, which is worse for us than discontinuation, because nothing is being decided either way.
- The alternative on this line, LXG6403, is a laboratory tool compound with no IND.
- The mechanism objection is unchanged and is the deeper one: GB2064 inhibits LOXL2, which the literature places DOWNSTREAM of HIF-2alpha as a direct ChIP-confirmed target gene, so dosing it to destabilise HIF-2alpha is incoherent against the very preprint this row cites, whose HUWE1 mechanism is LOX-specific.

## 2026-12-21 - RETRACTED: the renderer does NOT truncate row text. It LAGS, and a render read too soon looks exactly like a cut

- Finding id: board-renderer-truncates-why-2630 | verdict: Corrected | line: Board infrastructure - how row text reaches the reader | source: pdo_ops_log 320806 (2026-12-21T16:25:03.084013-05:00)

- I reported earlier today that the board renderer cuts row text at about 2,630 characters, and told five board threads.
- THAT IS WRONG AND IS WITHDRAWN.
- Re-measured properly: every B1 field renders to its last character, including one of 4,407 characters - above the 4,143 figure a second thread reported as cut.
- What produced the false reading is the renderer lag of roughly a minute.
- I checked a field seconds after appending to it, so the renderer was still serving the PREVIOUS version, whose length was about 2,629 - and every offset past that returned text the stale render genuinely did not contain.
- The apparent cut was the OLD FIELD END, not a limit.
- The arithmetic confirms it: the field was 3,323 characters and the append had added about 700.
- THE GENERAL LESSON, which is the 12-18 relay rule in a new costume: never turn a render taken before the lag clears into a diagnosis about the renderer.
- Wait, read twice, and compare the second read with the first.
- An 8-second re-check was not enough; 45 seconds was.

## 2026-12-21 - SAR247799 was cited to a paper with no permeability measurement, and its sign in brain is contradictory

- Finding id: b5-vet-sar247799-sign-not-established | verdict: Caveat | line: B5 rank 6, SAR247799 | source: pdo_ops_log 320804 (2026-12-21T16:24:42.536101-05:00)

- PMID 35030174 is a rat metabolic-syndrome study of left ventricular hypertrophy and diastolic function containing no permeability, junction-protein or extravasation endpoint of any kind. [35030174]
- It cannot carry stabilises endothelial junctions and has been removed.
- The real barrier evidence is pig coronary and rat renal (32487716), a HUVEC impedance assay (32810927) and mouse and organoid inflammatory bowel disease (39979282) - kidney, heart, gut and cultured umbilical vein, never brain or tumour. [32487716, 32810927, 39979282]
- The only human data are 54 type-2-diabetes patients with brachial flow-mediated dilation as the readout, a flow endpoint not a leak one.
- In brain the class runs both ways: SEW2871 increased blood-brain-barrier leakage and worsened seizures in epileptic mice while the antagonist W146 tightened it.
- Under the standing rule that a barrier agent sign must be established per agent and per organ, the rule is not satisfied.
- One registered trial ever, completed 2018; the asset is dormant.

## 2026-12-21 - Azeliragon is not paperless, is not Cantex-sponsored, and its oedema trial does not start until March 2027

- Finding id: b5-vet-azeliragon-has-papers | verdict: Corrected | line: B5 rank 5, azeliragon | source: pdo_ops_log 320802 (2026-12-21T16:24:42.536101-05:00)

- The row headline NO PAPER, REGISTRATIONS ONLY is false.
- Azeliragon (TTP488/PF-04494700) has a published randomised double-blind placebo-controlled phase 2 in Alzheimer disease, n=399, 18 months of oral dosing, with safety, tolerability and concentration-effect data including dose-dependent reversible cognitive worsening at 20 mg/day (24423155). [04494700, 24423155]
- Its phase 3 STEADFAST, n=880, was terminated in the registry wording not due to safety but due to a lack of efficacy at the 5 mg dose.
- Two sponsor facts were also wrong: NCT07694089 is sponsored by Akshitkumar Mistry at the University of Louisville with Cantex only as a collaborator, and it is NOT YET RECRUITING with a start date of 2027-03-01 and completion 2029-08-01. [NCT07694089]
- What stands is its strongest point: that trial carries the ratio of postoperative to preoperative peritumoral oedema volume as its primary outcome, the nearest registered endpoint to this board anywhere.
- Funding risk is a pattern - NCT05773664 withdrawn for funding, NCT05789589 suspended for funding. [NCT05773664, NCT05789589]

## 2026-12-21 - RZ402 did not meet its phase 2 primary, our effect size was 37 per cent too large, and Rezolute has paused the programme

- Finding id: b5-vet-rz402-endpoint-not-met | verdict: Corrected | line: B5 rank 4, RZ402 | source: pdo_ops_log 320800 (2026-12-21T16:24:42.536101-05:00)

- NCT05712720 now has results posted, 2026-09-01. [NCT05712720]
- The largest effect anywhere in the record is minus 36.5 micrometres against placebo (95 per cent CI minus 68.2 to minus 4.9, p=0.0239, 200 mg).
- Our board carried about 50 micrometres, which appears in no source and is withdrawn.
- There is no dose-response - 400 mg gave minus 27.7, p=0.0863 - and most of the separation comes from placebo worsening by 23.4 micrometres.
- The sponsor states in the posted record that the primary efficacy endpoint was not powered for statistical significance, so this is a signal, not a met endpoint.
- Rezolute paused the RZ402 programme to focus resources on ersodetug per its 10-Q of 2026-05-12.
- The mechanism is intact and is genuinely leak rather than growth: KLKB1-null mice lose 68 per cent of VEGF-induced retinal permeability while oxygen-induced-retinopathy vessel areas are similar to wild-type.

## 2026-12-21 - Our own 12-16 correction on vorinostat was wrong: the paper does report a fluid reading, and it is null

- Finding id: b5-vet-vorinostat-null-not-absent | verdict: Corrected | line: B5 rank 9, vorinostat | source: pdo_ops_log 320798 (2026-12-21T16:24:12.565819-05:00)

- The row said PMID 37018064 contains no cyst, oedema, fluid or imaging measurement of any kind. [37018064]
- It does.
- The Results state that they did not detect a change in the volume of the symptomatic hemangioblastoma or the associated brain oedema and cyst within 4 days of drug administration.
- That makes it a NULL rather than an absence of data, and it is the only volumetric cyst reading in any citation on this board.
- Three bounds make it uninformative rather than negative: on-treatment imaging was available for only 2 of the 7 patients, the window is 4 days against a 36 plus or minus 23 month oedema-to-cyst interval, and the trial is a 7-day pre-resection window-of-opportunity design with molecular endpoints.
- The row test as written is not executable - re-reading all seven needs the NINDS imaging archive, not the literature.

## 2026-12-21 - We had LITESPARK-004 backwards: the cyst-inclusive analysis is the prespecified one, and the authors state the cyst caveat themselves

- Finding id: b5-vet-belzutifan-prespecification-inverted | verdict: Corrected | line: B5 rank 1, the cyst-inclusive scoring row | source: pdo_ops_log 320796 (2026-12-21T16:24:12.565819-05:00)

- Our record held three things about PMID 39284337 and two were inverted. [39284337]
- The paper says, verbatim, that approach 1, which assesses both solid and CYSTIC components, was PRESPECIFIED, and that approach 2, solid lesion only, was POST HOC at the request of regulatory agencies.
- And the authors do carry the caveat we said they lacked: they list the lack of central evaluation of the cystic component as a limitation of the study.
- What was right is that response is scored as RECIST sum of DIAMETERS with the cyst folded into the diameter, never as a separate volume.
- Figures verified exact: 44 per cent, 22 of 50, at median 38.0 months; 76 per cent, 19 of 25, solid only; 48 per cent, 24 of 50, on the same approach-1 cohort at 49.9 months in the 50-month update.
- ClinicalTrials.gov registers no cyst-specific endpoint at all.

## 2026-12-21 - The only citation on the tocilizumab row was a different drug with a different target

- Finding id: b5-vet-tocilizumab-wrong-drug | verdict: Corrected | line: B5 rank 11, tocilizumab | source: pdo_ops_log 320794 (2026-12-21T16:23:52.131984-05:00)

- B5 rank 11 carried PMID 43166656 as its sole citation. [43166656]
- It is siltuximab in idiopathic multicentric Castleman disease, n=61 - a different molecule, blocking the IL-6 LIGAND rather than the receptor the row names, with no CNS, no hemangioblastoma and no leak endpoint.
- It arrived on 2026-12-20 from the automated pdo_brief_rows_put path, which overwrote a richer rationale whose five PMIDs all check out.
- Those five are restored and verified live: tocilizumab reached tumour tissue and/or cyst fluid in 3 of 3 children with adamantinomatous craniopharyngioma (35854837), IL-6 is over 50,000-fold enriched in craniopharyngioma cyst fluid against CSF (15375575), intracystic tocilizumab controlled only 3 of 9 cysts (41212418), it raises haemoglobin via hepcidin (24295403), and IL-6 blockade de-represses CYP2C19 so belzutifan exposure may fall (22451032, our inference). [35854837, 15375575, 41212418, 24295403, 22451032]

## 2026-12-21 - B3 holds, on its own board, a citation that argues against its rank-14 row

- Finding id: b3-pembrolizumab-argued-against-by-own-board | verdict: New finding | line: B3 end-to-end vetting | source: pdo_ops_log 320790 (2026-12-21T16:22:47.713111-05:00)

- Belzutifan plus pembrolizumab sat at B3 rank 14 unsourced.
- Verified live: 14 registered belzutifan-plus-pembrolizumab studies exist and every one is in renal cell carcinoma or unselected solid tumours, with none listing VHL disease or hemangioblastoma, and no belzutifan-in-VHL study involves pembrolizumab.
- Worse than absence, PMID 34638286 - already cited on this same board for the fingolimod row - reports that HIF-2alpha inhibition strongly suppresses T-cell activation in ccRCC and concludes that HIF-2alpha inhibitors may inhibit anti-tumour immunity and might therefore be contraindicated for combination therapies with immune checkpoint inhibitors. [34638286]
- Our own data cannot adjudicate either way: every checkpoint gene in the tumour clone sits at the ambient-RNA scale of the dataset and no compartment-resolved checkpoint read exists anywhere in our files, so checkpoint biology in HB is not measured, which is not a negative.

## 2026-12-21 - Renaming an agent silently orphaned its approved gate text, and the board rendered on as if nothing happened

- Finding id: b3-orphaned-detail-key-atorvastatin | verdict: Corrected | line: B3 end-to-end vetting | source: pdo_ops_log 320788 (2026-12-21T16:22:47.713111-05:00)

- The board detail key is GENERATED from the agent name.
- On 20 December the atorvastatin agent string changed one semicolon to a hyphen, which generated a new key and a new, near-empty detail row.
- For a day B3 rank 15 rendered a two-line entry while the three reasons atorvastatin is no longer a partner bet, the 14 December KLF2/KLF4 narrowing from our own nuclei, and the atorvastatin gate approval of 15 December all sat in a row that nothing pointed at.
- The full text has been copied onto the live key and the orphan kept, not deleted, because it carries the approval provenance.
- This is a new instance of a known shape: the key truncates at the first comma and strips brackets, so wording changes after a comma are safe and changes before one are not.

## 2026-12-21 - Five B3 rows were flagged DO NOT CITE while their sourcing sat in our own files or on the same board

- Finding id: b3-five-rows-flagged-unsourced-were-not | verdict: Corrected | line: B3 end-to-end vetting | source: pdo_ops_log 320786 (2026-12-21T16:22:47.713111-05:00)

- The 16 December sweep flagged six ranked B3 rows as carrying no citation of any kind.
- Five of them had sourcing all along and nobody had looked.
- Zonisamide: PMID 16039848 gives it as a potent CA IX inhibitor at 5.1 nanomolar in the same sentence as the weak CA XII figure, and CA IX protein is confirmed in 112 of 112 HBs. [16039848]
- Tocilizumab: the leak file carried a full package - the only systemic antibody shown to reach brain tumour cyst fluid, IL-6 over 50,000-fold its CSF level in brain cyst fluid, and a haemoglobin-raising effect unique on this backbone.
- Niclosamide: the paper that tests it, PMID 41874563, was already cited on this same board on the ruxolitinib row. [41874563]
- Atovaquone re-sourced to the Ashton complex III paper and the ATOM trial.
- Acetazolamide gained the Ki values that are the actual reason to prefer it to zonisamide.
- The failure was filing, not evidence - and the standing rule already said to search our own files before calling one of our numbers unsourced.
- Re-sourcing rescued only two of the five: niclosamide and atovaquone fail on exposure once their own stated tests are actually run.

## 2026-12-21 - B3 rank 5 names verteporfin for a result produced by a different molecule, in a class we had already called contraindicated

- Finding id: b3-verteporfin-asset-and-class | verdict: Corrected | line: B3 end-to-end vetting | source: pdo_ops_log 320784 (2026-12-21T16:22:20.228912-05:00)

- PMID 43127007 is the right paper and does show that YAP-TEAD inhibition delays acquired resistance to belzutifan in ccRCC models - but it never tested verteporfin. [43127007]
- Verteporfin is Visudyne, a single 10-minute 6 mg per square metre IV infusion triggered by 689 nm laser light for subfoveal choroidal neovascularisation, with no oral or repeat-dose form.
- Light-independent TEAD-YAP disruption needs 10 micromolar in cells against a measured human peak of 1.4 to 1.6 micromolar for minutes, and two papers show the light-independent anti-tumour effect is YAP-INDEPENDENT proteotoxicity from impaired clearance of oligomerised p62 and STAT3.
- Our own nuclei say the machinery is expressed - YAP1 45.8, WWTR1 34.2, TEAD1 49.0 - while every canonical output is below floor and higher in the chr3-intact clone, and JUN, the partner the cited mechanism needs, is 14.2 per cent.
- The class also sits on this project's contraindicated list for fluid endpoints.
- Stated correctly: VT3989 gave proteinuria in 28 per cent and peripheral oedema in 23 per cent of 172 patients, but grade 3-4 proteinuria was 0 per cent and no DLTs or MTD were reported, so our own note calling it dose-limiting was wrong.

## 2026-12-21 - Belzutifan plus metformin was answered against by its own deep dive two days ago and stayed at rank 9

- Finding id: b3-metformin-verdict-never-reached-board | verdict: Retired | line: B3 end-to-end vetting | source: pdo_ops_log 320782 (2026-12-21T16:22:20.228912-05:00)

- The lactate and lactylation dive of 19 December recorded METFORMIN: no, with reasons - the source paper PMID 43181369 used 10 mM, roughly 500 to 1,000 times peak human plasma and about 13,000 times measured human CSF; glucose uptake and lactate output fell together, the fingerprint of cell death; and the best oxygen-matched study at the same 1 per cent oxygen found metformin RAISED lactate. [43181369]
- The B3 row went on citing that paper as positive rationale for two more days.
- Two further breaks found today: the chr3-loss tumour clone has no uptake route, OCT1 2.6 per cent and MATE1 3.2 per cent, and the only registered belzutifan-plus-metformin study, NCT07121959, is a healthy-volunteer drug-interaction study of belzutifan's effect on metformin as a MATE1/2K substrate - a liability, not support. [NCT07121959]
- The row's own stated test is also already passed and does not save it: EP300 is tumour-enriched at 46.2 per cent.

## 2026-12-21 - Cereblon is on chromosome 3, so the HB tumour cell is the worst host for any IMiD

- Finding id: b3-crbn-chr3-imid-rule | verdict: New finding | line: B3 end-to-end vetting | source: pdo_ops_log 320780 (2026-12-21T16:22:20.228912-05:00)

- Thalidomide sat at B3 rank 12 on a pericyte-recruitment rationale with no citation.
- An IMiD works only by binding cereblon and redirecting the CRL4 ligase, and CRBN sits on chromosome 3 at 3p26.2 - the chromosome the HB tumour cell is defined by losing.
- In our own chr3-loss tumour clone at matched depth CRBN is 17.4 per cent, below the 20 per cent floor, while the rest of the machinery is plainly present (DDB1 28.4, CUL4A 38.1, CUL4B 22.6, RBX1 31.0), so the failure is specific rather than an assay artefact.
- The pericyte leg fails separately: PDGFRB 5.8 and ACTA2 14.2 in the tumour clone, 0.1 and 0.2 in corrected CD31-sorted HB endothelium.
- This is the same self-defeating architecture as the standing rule against VHL-recruiting degrons, and it is machine-checkable from the ligase name alone.

## 2026-12-21 - Dietary PUFA ferroptosis needs acidosis and an exceeded lipid-droplet buffer - both adverse in HB

- Finding id: b1-pufa-ferroptosis-auto-downrank | verdict: New finding | line: B1 rank 16 - omega-3 PUFA, and any future ferroptosis-substrate row | source: pdo_ops_log 320774 (2026-12-21T16:19:40.176032-05:00)

- The best in vivo citation for this mechanism shows an n-3 PUFA diet delaying mouse tumour growth, but with two conditions: the effect is selective for AMBIENT ACIDOSIS, and it requires the triglyceride buffering capacity of lipid droplets to be EXCEEDED.
- Hemangioblastoma is one of the most hyperperfused tumours known, rCBVmax around 9.4, and its stromal cells are defined by abundant lipid droplets on electron microscopy.
- Both conditions therefore fail here.
- The deciding objection is direction: HIF-2a itself enriches the polyunsaturated lipids that make clear-cell tumours ferroptosis-sensitive, via HILPDA, so belzutifan should DEPLETE the substrate this row proposes to supply.
- Our own nuclei add that FSP1, the GPX4-independent ferroptosis escape, sits at 13.2 percent of tumour nuclei against 0.9 percent endothelial.

## 2026-12-21 - 'Not an immunologically active tumour' is not supportable and the one datum points the other way

- Finding id: b1-pembrolizumab-immune-claim-false | verdict: Corrected | line: B1 rank 11 - belzutifan plus pembrolizumab | source: pdo_ops_log 320772 (2026-12-21T16:19:40.176032-05:00)

- This row carried no citation at all and justified itself with that claim.
- The only HB immune-infiltrate observation in the literature, a 1993 survey of 185 brain tumours, found NK-marker-positive lymphocytes comparatively MORE numerous in cerebellar hemangioblastomas than in other brain tumours and called it an enigmatic finding deserving attention.
- There is no PD-L1, TIL or immune single-cell characterisation of hemangioblastoma at all, so the honest statement is that nobody has measured it.
- The row is now sourced to LITESPARK-012, where adding belzutifan to pembrolizumab plus lenvatinib gave PFS HR 1.08 with discontinuation rising from 36.2 to 51.6 percent - which is the most adverse directly relevant evidence that exists, and it is the PMID the 12-16 sweep found miscited on the deleted cabozantinib row.

## 2026-12-21 - Three numbers moved favourably between abstract and paper, not one

- Finding id: b1-propranolol-three-numbers | verdict: Caveat | line: B1 rank 3 - propranolol | source: pdo_ops_log 320770 (2026-12-21T16:19:40.176032-05:00)

- Verified first-hand in PMC5692407 today. [5692407]
- The SNO 2017 abstract and the 2019 paper report the same cohort: between them the cohort shrank from 4 patients and 76 tumours to 3 patients and 25, while the effect size grew from a 32 to a 51 percent reduction, the significance went from p=0.4 to p<0.0004, and the HB IC50 improved from 100 to 50 micromolar.
- All three quantities moved in the direction that helps and neither document explains the change.
- That is a sharper and more checkable tell than 'two published versions exist'.
- Separately the randomised trial cannot currently be used as support: PRO-HEB reads UNKNOWN, last verified December 2023, no actual enrolment ever posted, and its own completion date of 1 November 2026 has passed.

## 2026-12-21 - The SSTR2A discordance now has a mechanism, and the one HB uptake measurement is invalid

- Finding id: b1-sstr-three-way-discordance | verdict: Corrected | line: B1 ranks 14 and 15 - the somatostatin block | source: pdo_ops_log 320768 (2026-12-21T16:19:15.787914-05:00)

- Three series disagree head-on: SSTR2a in 8 of 9 tumours (NIH), SSTR2A in 40 of 43 samples but colocalised with ENDOTHELIUM and not stromal cells (Utrecht), and no HB expressing SSTR2A at all in the largest series at 112 tumours.
- The reconciliation is not that one is wrong - the 112-tumour study is a tissue-microarray differential-diagnosis paper using SSTR2A as a negative discriminator at a diagnostic threshold, which misses sparse staining.
- So SSTR2A in HB is real but weak, patchy and on the wrong compartment.
- Separately, the only quantified HB DOTATATE measurement in existence is internally inconsistent: lesion SUVmax fell 22.6 to 12.0 while the reference pituitary uptake ROSE 24.9 to 50.3 between the same two scans.
- And no PRRT has ever been given to a hemangioblastoma - the registry holds only diagnostic imaging studies.

## 2026-12-21 - The asset is discontinued and has no hemangioblastoma bearing at all

- Finding id: b1-iobenguane-discontinued | verdict: Retired | line: B1 rank 12 - iobenguane I-131 | source: pdo_ops_log 320766 (2026-12-21T16:19:15.787914-05:00)

- Therapeutic iobenguane I-131 is Azedra, NDA 209607, and its Drugs@FDA marketing status read live on 12-21 is DISCONTINUED, so there is no marketed product.
- The only iobenguane product with a live label is AdreView, iobenguane I-123, a diagnostic agent with a different isotope.
- A PubMed sweep of MIBG, metaiodobenzylguanidine and iobenguane against hemangioblastoma returns ten records and every one is a phaeochromocytoma case in a VHL patient - not a single report of uptake in a hemangioblastoma.
- HB is not a chromaffin tumour and has no norepinephrine transporter rationale.
- The row's own test line already conceded it was the adrenal side.

## 2026-12-21 - Two of B1's top six are eye injections on a board defined as systemic

- Finding id: b1-ocular-rows-wrong-board | verdict: Caveat | line: B1 ranks 5 and 6 - intravitreal anti-VEGF and faricimab | source: pdo_ops_log 320764 (2026-12-21T16:19:15.787914-05:00)

- B1's endpoint is overall VHL treatment and prevention, systemic, across lesion types, and both of these rows render with the form 'eye injection'.
- Rank 5 carried a visible DO-NOT-CITE flag while ranked above pazopanib, which has human-VHL CNS data; it is now sourced, and the anchor is negative - an NEI prospective series of 5 VHL patients on monthly ranibizumab lost 9 letters of acuity on average with variable exudation.
- Rank 6 arrived on 12-20 with zero disease-specific data; one of its three citations reports that switched eyes do WORSE than naive ones, and a third is a single severe harm.
- The Ang-2 mechanism is our inference, measured by none of them, and the nearest clean test of it (nesvacumab plus aflibercept) was negative.

## 2026-12-21 - An ESA is an agonist at the receptor this tumour uses as a growth switch

- Finding id: b1-epoetin-wrong-direction | verdict: Retired | line: B1 rank 19 - epoetin / darbepoetin as a dose-protective add-on | source: pdo_ops_log 320762 (2026-12-21T16:18:50.91335-05:00)

- Hemangioblastoma produces erythropoietin and also carries its receptor.
- EPO and EPOR are co-expressed at protein and messenger level in microdissected VHL ocular HB cells, and in five matched pairs from the same patients EPO, phospho-EPOR and phospho-STAT5 are all higher in symptomatic than in quiescent lesions.
- Primary HB stromal cells are in fact cultured in 100 U/mL epoetin alfa as a survival factor.
- Our own 2.3 percent depth-matched EPOR null is instrument-limited for a classically low-abundance receptor, not a refutation.
- Independently, the premise is already satisfied: belzutifan's own label records 20 to 26 percent of anaemic patients receiving an ESA, so this is existing supportive care, not a repurposing candidate.

## 2026-12-21 - The CA dependency experiment we said did not exist, does

- Finding id: b1-acetazolamide-dependency-exists | verdict: Corrected | line: B1 rank 9 - carbonic anhydrase | source: pdo_ops_log 320760 (2026-12-21T16:18:50.91335-05:00)

- Our carbonic-anhydrase file states that no experiment anywhere shows CA IX or CA XII inhibition alone reduces growth of a VHL-null tumour.
- PMID 20519553 is that experiment: acetazolamide itself cut proliferation and induced apoptosis in CA IX-positive VHL-null 786-O cells by lowering intracellular pH and raising ceramide, with no activity at all in VHL-restored CA IX-negative cells. [20519553]
- Separately the isoform question resolves in the row's favour - acetazolamide's reference Ki is 5.7 nM at hCA XII, the isoform our tumour-cell transcript names, and 25.0 nM at hCA IX.
- And the two drugs this row names are NOT interchangeable: acetazolamide cut hypoxic ventilatory sensitivity 44 percent where methazolamide did not, which matters on a backbone that has already abolished the carotid-body response.

## 2026-12-21 - The class verdict on VEGFR-TKIs in HB existed all along and was cited nowhere

- Finding id: b1-sunitinib-class-verdict | verdict: New finding | line: B1 end-to-end vetting - the VEGFR-TKI class in hemangioblastoma | source: pdo_ops_log 320758 (2026-12-21T16:18:50.91335-05:00)

- Four of B1's rows are the same pharmacological bet - lenvatinib at 7, pazopanib at 8, vandetanib at 18, sunitinib at 20.
- All three with VHL data show the same organ gradient: kidney and pancreas respond, hemangioblastoma does not.
- Sunitinib is the hard one: 6 of 18 renal cell carcinomas responded against 0 of 21 hemangioblastomas, p=0.014, prospectively, in the exact disease, and the same paper measured why - phospho-VEGFR2 significantly LOWER and phospho-FRS2 significantly HIGHER in HB than in renal endothelium.
- That paper was on our record only as a nuisance miscitation on a B2 bevacizumab row and had never been read for what it says.

## 2026-12-21 - Propranolol has no beta-adrenoceptor on the hemangioblastoma tumour cell

- Finding id: b2-propranolol-no-tumour-receptor | verdict: Caveat | line: B2 rank 2, propranolol | source: pdo_ops_log 320754 (2026-12-21T16:14:53.533698-05:00)

- Propranolol sits at B2 rank 2 on direct human growth-rate data.
- This pass adds a mechanism caveat to the sourcing caveat already on the row.
- Our own nuclei put ADRB1, ADRB2 and ADRB3 at 2, 1 and 0 per cent of the chr3-loss tumour clone at 155 nuclei, a powered negative, so whatever propranolol does in this disease it is not direct beta-blockade of the tumour cell.
- That is consistent with the in-vitro IC50 of 50 and 200 micromolar in the row's own citation, concentrations far above receptor saturation and indicating an off-target or membrane effect.
- Taken with the growth number's published null twin, the dormant trial and the retracted mechanistic paper that once supported the noradrenaline to HIF-1-alpha to VEGF bridge, rank 2 rests on less than the board implies.
- The agent remains cheap and well tolerated, which is why it is not being demoted outright.

## 2026-12-21 - Three B2 rows are ranked with no rationale text and render blank, and the fifteen-row cap is a default, not a limit

- Finding id: b2-renderer-shows-15-of-19 | verdict: Corrected | line: B2 board structure | source: pdo_ops_log 320752 (2026-12-21T16:14:53.533698-05:00)

- CORRECTED FROM AN EARLIER VERSION OF THIS ROW WRITTEN THE SAME DAY, which claimed the renderer shows only fifteen of nineteen and that the sirolimus row at rank 16 was invisible.
- That was wrong and the check that found it is worth recording. pdo_brief_board_html defaults to fifteen rows when p_limit is omitted, which is how the memory recipe calls it and how this thread first called it; the dashboard passes p_limit 25 and renders all nineteen, so sirolimus at rank 16 is visible with its full text.
- The real defect is narrower and still real.
- Ranks 17, 18 and 19, plerixafor, pazopanib and sunitinib, carry no display-text row on B2 at all and render as visibly blank rows with an en-dash in the rationale column; pazopanib has rows on four other boards but not this one, and plerixafor and sunitinib have no row on any board.
- The rank snapshot also still names rank 16 Sirolimus and everolimus, contested, although the row text dropped that label on 12-21.
- Two further rows rendered incomplete before this pass and are now fixed: Lu-177 DOTATATE had a null name and null level label, and belzutifan plus lenvatinib had no rationale text at all.

## 2026-12-21 - No row on B2 carries a toxicity figure, on a board whose combinations are judged on added toxicity

- Finding id: b2-toxicity-yardstick-missing | verdict: Caveat | line: B2 as a whole, and belzutifan plus lenvatinib at rank 12 | source: pdo_ops_log 320750 (2026-12-21T16:14:53.533698-05:00)

- B2 ranks belzutifan combinations and the stated selection criterion is minimal added toxicity, yet not one of its sixteen rows carried a toxicity number before this pass.
- The yardstick is belzutifan alone in VHL at 50 months follow-up: 13 grade 3 treatment-related events in 11 of 61 patients, 18 per cent, and no grade 4 or 5 treatment-related event of any kind.
- Against that, belzutifan plus lenvatinib, which sits at rank 12 and until today rendered with no rationale text at all, produced grade 3 or worse treatment-emergent events in 311 of 370 patients, 84 per cent, serious adverse events in 54 per cent, and treatment-related deaths.
- Checked across all 49 registered belzutifan trials: there is no belzutifan combination anywhere whose added toxicity was neutral.
- Every registered combination moved the monotherapy number materially upward.
- That is the base rate any new chronic add-on for a patient with indolent tumours has to beat, and the board had no way to see it.

## 2026-12-21 - UGT2B17 is shared by belzutifan and vorinostat, but it is a genotype test and not an exposure interaction

- Finding id: b2-ugt2b17-shared-genotype | verdict: New finding | line: B2 rank 10, belzutifan plus vorinostat | source: pdo_ops_log 320748 (2026-12-21T16:14:53.533698-05:00)

- The row's only stated reason was that the shared clearance enzyme makes exposure the first thing to measure.
- The premise is true and the inference is wrong.
- UGT2B17 really is vorinostat's dominant hepatic UGT, with the lowest Km of any UGT against it at 300 micromolar and the largest activity across 52 human liver microsome preparations, and it is also belzutifan's main route, where poor metabolisers run 2.5-fold higher steady-state AUC and dual UGT2B17 plus CYP2C19 poor metabolisers 3.2-fold.
- But vorinostat's Km sits about 250-fold above its clinical steady-state Cmax of 1.2 micromolar, so it cannot compete for belzutifan's glucuronidation, and neither drug inhibits the other's routes.
- What the shared enzyme predicts is a shared genotype liability: a UGT2B17 null homozygote is simultaneously a 2.5-fold-AUC belzutifan patient and a reduced-clearance vorinostat patient, and in 26 Asian patients the null genotype lowered the glucuronide ratio and trended to more serious adverse events, 31 against 0 per cent.
- That genotype is common, about 15 per cent of White and up to 77 per cent of some Asian populations.
- This is the most actionable thing found on B2 and it applies to the backbone alone, whatever happens to the combination.

## 2026-12-21 - A carbonic anhydrase inhibitor could depress the pulse-oximetry number that gates belzutifan dosing

- Finding id: b2-belz-acetazolamide-spo2-gate | verdict: New finding | line: B2 rank 11, belzutifan plus acetazolamide | source: pdo_ops_log 320746 (2026-12-21T16:14:15.845747-05:00)

- The pair's implied premise, that acetazolamide-induced acidosis worsens belzutifan hypoxia, is backwards: acetazolamide stimulates ventilation and improves oxygenation under hypoxic stress by its own label, which is why it is an altitude-sickness prophylactic.
- Three label-anchored reasons disqualify the pair instead.
- Acetazolamide is contraindicated in marked kidney dysfunction and carries long-term nephrolithiasis and renal-failure risk, in a population defined by serial nephron-sparing resections, while belzutifan itself needs no renal adjustment, so the renal risk is all acetazolamide's and buys nothing.
- Sulfonamide marrow toxicity is additive to a backbone with 93 per cent decreased haemoglobin whose ESA rescue is of unestablished safety in VHL.
- And, as our inference from two label-anchored halves rather than a cited finding, acidosis right-shifts the oxyhaemoglobin dissociation curve, so at any PaO2 the measured SpO2 falls, while belzutifan's entire withhold, reduce and discontinue algorithm is pegged to a pulse-oximeter reading below 88 per cent.
- A chronic carbonic anhydrase inhibitor could therefore trigger spurious holds or permanent discontinuation of the standard of care in a patient whose tissue oxygen delivery is unchanged or better.
- No belzutifan plus carbonic-anhydrase-inhibitor combination exists anywhere.

## 2026-12-21 - Belzutifan plus propranolol has no pharmacokinetic premise and no receptor to act on

- Finding id: b2-belz-propranolol-no-premise | verdict: Retired | line: B2 rank 6, belzutifan plus propranolol | source: pdo_ops_log 320744 (2026-12-21T16:14:15.845747-05:00)

- The row carried no citation and no stated mechanism.
- Established live from both labels: there is no interaction by any route either names.
- Belzutifan is cleared by UGT2B17 and CYP2C19; propranolol is a CYP2D6, CYP1A2 and CYP2C19 substrate, not an inhibitor of either belzutifan route and not a named UGT2B17 inhibitor; belzutifan inhibits no CYP including 2C19, its only perpetrator effect being weak CYP3A induction, to which propranolol is not subject.
- Our own nuclei remove the pharmacodynamic rationale too, with ADRB1, ADRB2 and ADRB3 at 2, 1 and 0 per cent of the chr3-loss tumour clone.
- What the pair does add is risk: beta-blockade impairs the compensatory cardiac-output response to anaemia, with major adverse cardiac events at 6.5 against 3.0 per cent in 827 propensity-matched pairs, though only once haemoglobin fell more than 35 per cent in an acute perioperative cohort, so transfer to belzutifan's gradual decline over a median 31 days is unestablished.
- The backbone causes 93 per cent decreased haemoglobin in VHL with no established ESA rescue.
- No belzutifan plus beta-blocker combination exists anywhere.

## 2026-12-21 - Carvedilol has no receptor on the hemangioblastoma tumour cell and no evidence in any vascular tumour but angiosarcoma

- Finding id: b2-carvedilol-collapse | verdict: Retired | line: B2 rank 5, carvedilol | source: pdo_ops_log 320742 (2026-12-21T16:14:15.845747-05:00)

- The row carried no citation and existed only as the non-selective alternative to propranolol.
- Sourced and failed this pass.
- There is no carvedilol evidence in hemangioblastoma, haemangioma or any vascular malformation; PubMed returns zero for carvedilol with hemangioma.
- The only human vascular-tumour data is metastatic angiosarcoma, where carvedilol is pooled with propranolol in a single-arm study, and the field review states plainly that apart from one carvedilol case only propranolol efficacy data exist.
- Decisively, our own nuclei put ADRB1, ADRB2 and ADRB3 at 2, 1 and 0 per cent of the chr3-loss tumour clone at 155 nuclei, a powered negative, so receptor selectivity cannot matter when the receptor is absent from the tumour cell.
- One correction in carvedilol's favour so it is not killed for the wrong reason: it is brain-penetrant, in the same high-penetration tier as propranolol, and on receptor pharmacology it beats propranolol.
- Neither rescues it.
- At rank 5 it currently outranks cabozantinib, bevacizumab and belzutifan plus lenvatinib, all of which carry real citations.

## 2026-12-21 - No peptide receptor radionuclide therapy has ever been given to a hemangioblastoma

- Finding id: b2-no-prrt-ever-in-hb | verdict: Caveat | line: B2 rank 15, Lu-177 DOTATATE | source: pdo_ops_log 320740 (2026-12-21T16:14:15.845747-05:00)

- Checked live across ClinicalTrials.gov and the literature this pass.
- No PRRT, Lu-177 or Y-90, has ever been administered to a hemangioblastoma in a trial or a case report.
- The 21 trials registered for hemangioblastoma include no PRRT or somatostatin-analogue therapeutic study, and the three VHL trials touching DOTATATE, octreotide or lanreotide are purely diagnostic imaging.
- The only HB-relevant SSTR trial is NCT04081701, Ga-68 DOTATATE PET/MRI, imaging only, primary completion 2038. [NCT04081701]
- The whole human therapeutic experience for somatostatin analogues in CNS hemangioblastoma is three patients, all single cases, one of them an unreviewed preprint.
- There is also no validated SUV or tumour-to-background threshold separating receptor uptake from perfusion in a hypervascular lesion, so a positive scan does not by itself establish a target.

## 2026-12-21 - The hemangioblastoma somatostatin receptor is endothelial, which splits the two rows that share it

- Finding id: b2-sstr-compartment-endothelial | verdict: New finding | line: B2 somatostatin rows: lanreotide/octreotide LAR and Lu-177 DOTATATE | source: pdo_ops_log 320738 (2026-12-21T16:14:15.845747-05:00)

- B2 carried the SSTR2A literature as an unresolved head-on conflict: consistent SSTR1/2a/4/5 expression with octreotide volume reduction against No HB expressed SSTR2A in 112 cases.
- It is now largely resolved.
- PMID 38824656, cited on neither row and the most relevant paper to both, finds SSTR2A in 40 of 43 hemangioblastomas but colocalised with endothelial markers and not with stromal cells; 41762700 scored tumour-cell membrane staining in a differential-diagnosis series, where endothelial labelling is excluded by convention. [38824656, 41762700]
- Our own nuclei agree independently: SSTR1, 2, 3, 4 and 5 at 0, 2, 0, 0 and 0 per cent of the chr3-loss tumour clone at 155 nuclei, a powered negative.
- The same fact cuts the two rows opposite ways.
- For octreotide and lanreotide, receptor agonists acting on the cell that bears the receptor, it contradicts the stromal-apoptosis mechanism the row rests on and makes them vessel drugs.
- For a radioligand it is workable, because Lu-177 beta particles carry about 2 mm and would irradiate the stromal compartment by crossfire, which is physics and not a measured hemangioblastoma result.
- Pharmacology closes the escape hatch either way: both analogues and DOTATATE are SSTR2-dominant and no marketed agent touches SSTR4.

## 2026-12-21 - Raising cAMP through PKA STABILISES HIF-1a - an open sign risk against the belzutifan backbone, verified live

- Finding id: camp-pka-stabilises-hif1a-backbone-risk | verdict: Caveat | line: None | source: pdo_ops_log 320734 (2026-12-21T16:12:21.214103-05:00)


## 2026-12-21 - A correction applied to one rendering field leaves the same false claim standing in the other

- Finding id: a-correction-must-sweep-every-rendering-field | verdict: Caveat | line: Board hygiene, found on B4 rank 9 metformin and B4 rank 4 | source: pdo_ops_log 320714 (2026-12-21T16:02:09.843618-05:00)

- The metformin anaemia signal was struck from the why field on 2026-12-16 as absent from both citations, and it was still sitting in the test field five days later, which also renders on b1-b6.
- Separately, the belzutifan plus vorinostat row carried a 12-16 UNSOURCED flag while the two citations that support both halves of it sat on the vorinostat row immediately above, so the row was unsourced by clerical omission rather than unsupportable, and its one real claim ran the wrong way: competition at the shared UGT2B17 enzyme raises expected belzutifan exposure, which lands on this board hard anaemia filter rather than supporting the pair.
- Both are now fixed.
- The general rule is that a row has more than one rendering field and a sweep that corrects only the field where the error first appeared records the row as fixed while the reader still sees the error.

## 2026-12-21 - The VEGFR retirement is better evidenced than we had written, and the old sentence misreported a positive trial as near-null

- Finding id: vegfr-compartment-dissociation-in-vhl | verdict: Corrected | line: B4 rank 13, the retirement of VEGF blockade as a leak add-on | source: pdo_ops_log 320712 (2026-12-21T16:01:58.482016-05:00)

- The row said the class read out near-null in VHL.
- That is wrong at the source: the pazopanib trial it cites reported an overall objective response of 42 percent and its own interpretation is encouraging preliminary activity in VHL.
- What the trial actually shows is sharper and stronger for this board, because it scored each lesion type separately in the same patients: 2 of 49 CNS hemangioblastomas responded, 4 percent, against 31 of 59 renal cell carcinomas at 52 percent and 9 of 17 pancreatic lesions at 53 percent.
- The sunitinib pilot shows the same dissociation at 0 of 21 hemangioblastomas against 6 of 18 renal lesions.
- Two independent VEGFR tyrosine kinase inhibitors, 70 CNS hemangioblastomas between them, two responses, with the same drug working elsewhere in the same body - a within-patient dissociation is a stronger retirement than any flat class statement, and neither citation is bevacizumab.

## 2026-12-21 - The best hemangioblastoma-sourced row on B4 has rendered with no justification text since it was seeded

- Finding id: b4-ruxolitinib-best-sourced-row-was-blank | verdict: New finding | line: B4 rank 16, ruxolitinib | source: pdo_ops_log 320710 (2026-12-21T16:01:46.273808-05:00)

- Ruxolitinib sits at B4 rank 16 with an empty why field, below three rows whose citations collapsed or never existed.
- Its two citations are the strongest human hemangioblastoma tissue evidence on the board and both verify exactly: in five VHL patients, symptomatic hemangioblastomas compared with matched quiescent ones from the same patient showed a two-fold rise in EPO expression in every case, raised phosphorylated EPO receptor and phosphorylated STAT5 in all, and raised phosphorylated JAK2 largely confined to stromal cells in clusters within the tumour; independently, JAK2 and STAT3 are expressed in hemangioblastoma tissue and VHL re-expression ubiquitinates JAK2.
- The signalling is focal rather than systemic, with no change in serum EPO or haemoglobin across 60 patients, so there is no blood marker to dose against, and the JAK class boxed warnings rest on a randomised safety trial rather than case reports.
- Note the human evidence here is JAK2/STAT5, while the JAK1/STAT3 row below it rests on a ccRCC CRISPR screen - the two are not the same claim.

## 2026-12-21 - Two rows on one board disagreed in their visible text about the same gene, and the depth-matched figure wins

- Finding id: b4-two-rows-contradicted-on-il6 | verdict: Corrected | line: B4 ranks 8 and 17, the IL-6 / JAK / STAT3 pair | source: pdo_ops_log 320708 (2026-12-21T16:01:35.492121-05:00)

- The JAK1/STAT3 row at B4 rank 17 claimed stromal IL6 at 23.6 percent and SOCS3 at 11.5 percent while the tocilizumab row at rank 8 claimed IL6 at 7 percent and SOCS3 at 0 percent.
- Both were rendering.
- The first set was a whole-stromal-compartment read that was neither depth-matched nor clone-resolved; read clone by clone at matched depth in the chr3-loss tumour clone the figures are IL6 7.1, SOCS3 0.0, SOCS1 0.0, IL6R 18.1, IL6ST 34.2, JAK1 52.3, JAK2 42.6 and STAT3 45.2 percent.
- So the brake-off half of the JAK1/STAT3 argument strengthens, the stromal-cell-as-ligand-source half is not supported, and the one statistically significant result in the set runs the wrong way with STAT3 higher in the chr3-intact clone at adjusted p 1.1e-9.
- This is the first confirmed instance of the contradictory-visible-text shape the 12-21 note survey went looking for.

## 2026-12-21 - Hemangioblastoma matrix is basement membrane, not type-I collagen fibrosis, so anti-fibrotics have little to act on

- Finding id: b4-pirfenidone-wrong-matrix | verdict: New finding | line: B4 rank 5, pirfenidone, and every anti-fibrotic aimed at objective (b) | source: pdo_ops_log 320706 (2026-12-21T16:01:24.006033-05:00)

- Pirfenidone has stood at B4 rank 5 since 2026-11-25 with no citation of any kind, and a live search confirms there are zero PubMed records for it in hemangioblastoma or in any brain tumour, so nothing in the literature can source it.
- Its own stated test was answerable in data already held and has now been run clone by clone at matched depth in the chr3-loss tumour clone: the driver is present at TGFB1 25.8 percent, TGFBR2 25.2 percent and TGFBR1 14.8 percent, but the fibrillar collagen output is not, at COL1A1 3.9 percent, COL1A2 4.5 percent and COL3A1 7.1 percent, against a basement-membrane and fibronectin programme at COL4A1 38.7, COL4A2 40.6 and FN1 69.7 percent.
- This is the same shape that retired losartan from this board, and it generalises: an agent whose readout is TGF-beta-driven type-I collagen has little substrate in this tissue.

## 2026-12-21 - The B4 montelukast row survived on scope, not evidence, for two days after its mechanism was falsified

- Finding id: b4-montelukast-survived-by-scope | verdict: Retired | line: B4 rank 6, montelukast alongside belzutifan | source: pdo_ops_log 320704 (2026-12-21T16:01:13.680434-05:00)

- The identical row was removed from B5 on 2026-12-19 because the leukotriene arm broke at the ligand: LTC4S is a powered null in all three compartments at matched depth, the endothelial CysLT1 figure the row rested on fell from 15 to 4.3 percent, and the receptor hemangioblastoma carries is CysLT2 on mural cells, which montelukast does not block.
- The programme lead's decision card named B5 only, so the B4 copy stayed ranked.
- Worse, the B4 row rendered entirely clean: every caution sat in the note field, which does not render on b1-b6, and the load-bearing claim in that note was the 12-13 myeloid-producer relocation, itself falsified on 12-19 because FLAP and LTC4S are absent from myeloid cells even though ALOX5 is present.
- The falsification has now been moved into the rendering text.

## 2026-12-21 - The tocilizumab kill is withdrawn, and the load-bearing error was ours rather than the sourcing path's

- Finding id: b4-tocilizumab-wrong-drug | verdict: Corrected | line: B4 remnant board, tocilizumab | source: pdo_ops_log 320702 (2026-12-21T16:01:04.878948-05:00)

- This board retired the row on two facts.
- The first, that its only attached PMID was a siltuximab paper in Castleman disease, is true and stands; the automated path displaced 43157602 to put it there, and that id is restored. [43157602]
- The second, that the IL-6 ligand is absent from the tumour clone at 7.1 per cent, is the fact the kill actually turned on and it is the wrong test for this row: it answers the autocrine claim on the JAK1 STAT3 row, while this row claims macrophage IL-6 acting on endothelium, a different source cell and a different target cell.
- The endothelial receptor arm in hemangioblastoma is intact at IL6ST 88.0 per cent, JAK1 87.6, STAT3 82.2 and IL6R 23.2.
- A new find, 36624478, gives tocilizumab intrathecally in mouse spinal cord crush injury with raised claudin-5 and ZO-1 and reduced blood-spinal-cord-barrier leakage, the only direct barrier-integrity endpoint this drug has anywhere; checked against the primary record it was never on the row, so nothing was taken away and the evidence is simply better than it was. [36624478]
- Demoted and gated, not killed.
- Limits travel: intrathecal not systemic, trauma and ischaemia rather than a HIF-2 tumour, no cyst endpoint.

## 2026-12-21 - The board row note field NEVER renders - 96 rows carry invisible text and 23 of them are UNSOURCED warnings

- Finding id: board-note-field-never-renders | verdict: New finding | line: None | source: pdo_ops_log 320696 (2026-12-21T14:38:49.178434-05:00)


## 2026-12-21 - Propranolol stays on B5 at rank 3, and the 12-15 reason for it is withdrawn as wrong in both halves

- Finding id: propranolol-stays-b5-rank3-reason-replaced | verdict: Corrected | line: None | source: pdo_ops_log 320692 (2026-12-21T14:31:58.650725-05:00)


## 2026-12-21 - PRO-HEB rechecked: every field we hold is right, the record is untouched for 3 years, and it is still the only randomised leak endpoint in CNS HB

- Finding id: proheb-probably-dead-and-still-the-only-one | verdict: Caveat | line: None | source: pdo_ops_log 320690 (2026-12-21T14:31:58.650725-05:00)


## 2026-12-21 - The only human fluid data in the propranolol-VHL record is ocular, and three independent observations agree

- Finding id: propranolol-ocular-fluid-only-human-signal | verdict: New finding | line: None | source: pdo_ops_log 320688 (2026-12-21T14:31:58.650725-05:00)


## 2026-12-21 - Propranolol lowers HIF reproducibly and at concentrations 130-4300x above anything oral dosing reaches

- Finding id: propranolol-hif-dose-unreachable | verdict: Caveat | line: None | source: pdo_ops_log 320686 (2026-12-21T14:31:25.87798-05:00)


## 2026-12-21 - The infantile haemangioma mechanism does not transfer to HB, and what survives is a leak mechanism

- Finding id: propranolol-ih-mechanism-does-not-transfer | verdict: Caveat | line: None | source: pdo_ops_log 320684 (2026-12-21T14:31:25.87798-05:00)


## 2026-12-21 - Beta-blockade DOES have direct CNS permeability evidence, and the sign is net anti-leak but split

- Finding id: propranolol-leak-evidence-exists-split | verdict: New finding | line: None | source: pdo_ops_log 320682 (2026-12-21T14:31:25.87798-05:00)


## 2026-12-21 - Propranolol's CNS HB growth claim has a published null twin on a larger set

- Finding id: propranolol-growth-claim-null-twin | verdict: Corrected | line: None | source: pdo_ops_log 320680 (2026-12-21T14:30:59.119468-05:00)


## 2026-12-21 - VEGF-C is not the tumour cell's: it is the chr3-loss clone's AND the endothelium's

- Finding id: hb-vegfc-endothelial-and-clone-specific | verdict: Corrected | line: Who makes VEGF-C in HB, and who carries FLT4 | source: pdo_ops_log 320672 (2026-12-21T13:11:51.548442-05:00)

- Rebuilt the HB nuclei and re-read VEGFC and FLT4 by compartment and clone by clone at matched depth.
- FLT4 at 56 percent of lesion endothelium is POWERED and SUPPORTED - 464 endothelial nuclei, with powered nulls in myeloid (190) and in the chr3-loss clone (143) - but the 56 percent figure is NOT depth-invariant: the same nuclei give 25.4 percent downsampled to 2,300 UMI, so it must never be quoted bare.
- The robust part is the compartment call.
- The second claim is wrong as written, in two ways.
- VEGF-C is a property of the CHR3-LOSS CLONE only (16.1 vs 1.6 percent at matched depth, OR 11.88, p=0.0017 - the twelfth gene to flip on the clone rule), and ENDOTHELIUM is the larger source on every measure: mean 3.108 counts per nucleus against the tumour cell's 1.380, 60.3 percent of all VEGF-C-positive nuclei, and statistically indistinguishable from the loss clone at matched depth.
- Myeloid is 1.7 percent of VEGF-C-positive nuclei, so the macrophage-source model does not hold in HB.
- Within endothelium there is NO VEGF-C by FLT4 co-detection above chance once log(UMI) is in the model (OR 0.76, p=0.219), so do not write an endothelial autocrine loop.
- Consequence for the leak board: the leaky vessel both carries the receptor and makes the ligand, so a drug-driven VEGF-C rise would land on a vessel already configured to receive it - the sign risk is not reduced by this.
- Honest limits: 3 tumours from 2 patients, powered for nuclei not patients; no ambient correction run, which leaves the endothelial signal open to tumour-derived ambient while making the myeloid null conservative.
- PDPN runs the other way between clones and is a candidate thirteenth.

## 2026-12-21 - The cilostazol PAPP-A sign risk is sharper in mechanism but demoted to residual, and becomes a measurement

- Finding id: cilostazol-pappa-risk-residual | verdict: Caveat | line: Sign risk held 12-14: cilostazol raises cAMP, PAPP-A is cAMP-driven | source: pdo_ops_log 320670 (2026-12-21T12:56:57.831426-05:00)

- Sharper than recorded: in the index ADPKD paper forskolin raised PAPPA about eightfold at the secreted protein level in human cystic epithelium, blocked by PKA, CREB and CBP/p300 inhibitors - and the PKA arm gave the LARGEST induction while the Epac arm gave almost none.
- Cilostazol pulls the PKA arm.
- Three things blunt it.
- The response is context-specific: the same forskolin barely moved PAPPA in normal renal tubular epithelium and did nothing in placental trophoblast.
- The compartment is wrong in our own nuclei: PAPPA is below the 20 percent floor everywhere in HB, PAPPA2 below floor, and there is no local IGF-1 for PAPP-A to liberate.
- And it has never been tested where it would matter - the human coronary endothelial and smooth-muscle panels tested cytokines, growth factors and LDL but no cAMP-raising agent at all, and vascular PAPP-A is under inflammatory rather than cAMP control in everything published.
- No PAPP-A measurement after any PDE3 inhibitor or cAMP-raising drug exists anywhere, in vivo or in human serum.
- Demoted from live sign risk to residual, and converted to a measurement: serum PAPP-A is a trial-grade endpoint - the FACS trial carried it as a co-primary in 156 ACS patients - so add it to any human cilostazol run and keep it on the cyst-aspirate list.
- It does not hold the row's rank.
- Honest limit: the index paper has no ChIP at the PAPPA promoter, so the CREB/CBP/p300 assignment rests on inhibitor pharmacology plus knockout.

## 2026-12-21 - The cheapest real brain permeability endpoint is DCE-MRI Ktrans in the HB nodule, and HB is a gross-leak lesion

- Finding id: cilostazol-dce-ktrans-endpoint | verdict: New probe | line: B5 cilostazol test line: no drug-specific brain permeability endpoint | source: pdo_ops_log 320668 (2026-12-21T12:56:57.831426-05:00)

- Every repeatability caveat in the DCE literature exists because small-vessel-disease leak sits at the detection floor.
- HB is the opposite: rCBV max 9.37 plus or minus 2.37 versus 1.19 for pilocytic astrocytoma, with the first-pass curve crossing baseline - gross focal permeability with contralateral normal brain as a built-in internal control.
- Detectability benchmark: bevacizumab moved GBM Ktrans by minus 33 percent, p under 0.001, in n equals 16, 24 hours after one dose.
- Repeatability: CV at or under 14.4 percent, ICC 0.77 in white matter, and the repeatability coefficient improves about sevenfold going from a 5-minute to a 25-minute acquisition, which costs scanner minutes rather than money.
- Design already exists in two halves: OxHARP is a published double-blind 3-way crossover of cilostazol 100 mg bd for 3 weeks with an MRI substudy that measured pulsatility and CVR but never leak, and NCT05780905 carries brain Ktrans as a co-primary endpoint, proving fundability. [NCT05780905]
- Proposed run: single-site within-patient crossover, 12 to 16 VHL patients with a stable non-operative CNS HB with oedema or cyst, two baseline scans to establish each patient's own repeatability coefficient, 200 mg/d for 8 weeks, third scan, washout, fourth.
- Roughly 5,000 to 6,500 dollars per patient in imaging.
- Add serum PAPP-A at each timepoint for near zero.
- Alternatives rejected: Qalb reads the blood-CSF barrier, is confounded by CSF flow and costs a lumbar puncture per timepoint; kw/DP-pCASL has an ambiguous sign; serum NfL's intra-individual limit of normal is a 1.64-fold change.
- Negative prior art to carry: cilostazol for 1 year in non-proliferative diabetic retinopathy changed neither central macular thickness nor microaneurysm count.
- No Ktrans has ever been measured in a hemangioblastoma.

## 2026-12-21 - The cAMP-right-arm rule is now bounded by a mechanism, and it protects PDE inhibitors specifically

- Finding id: camp-rule-refined-pde-pool | verdict: New finding | line: Standing rule: cAMP is the right arm, cGMP contraindicated | source: pdo_ops_log 320666 (2026-12-21T12:56:34.50071-05:00)

- The barrier-enhancement case is independently closed - Epac1 to Rap1 to cortical actin to VE-cadherin from two labs in 2005, confirmed genetically in Epac1-knockout endothelium whose TER is low and cAMP-insensitive, and shown to REVERSE already-established hyperpermeability in vivo Rap1-dependently.
- The real counterexamples are compartment effects, not direction reversals: Pseudomonas ExoY raises CYTOSOLIC cAMP 800-fold and causes endothelial gap formation, and a modest cytosolic pool from soluble adenylyl cyclase overwhelms simultaneous plasmalemmal protection - while retargeting the identical enzyme to the plasma membrane restores protection.
- The decisive detail is that those loosening pools are explicitly NOT regulated by phosphodiesterases.
- A PDE inhibitor cannot create the pool that loosens the barrier; it can only raise the plasmalemmal PDE-controlled pool, which tightens.
- Refined rule: raising cAMP tightens the barrier when it is made at the plasma membrane in a PDE-regulated pool; the rule is mechanistically safe for PDE-inhibitor agents and must NOT be extended unexamined to direct cyclase activators, receptor agonists or anything acting on soluble AC.
- Isoform identity also matters - ADCY9 runs backwards.
- Two limits: the cGMP half was not re-tested and still rests on one paper, so do not report it as strengthened; and nobody has ever raised cAMP in LYMPHATIC endothelium and measured barrier function, which is the most consequential empty cell for any drug whose benefit runs through lymphatics and whose safety argument runs through blood endothelium.

## 2026-12-21 - Cilostazol's barrier half is better evidenced than the board records

- Finding id: cilostazol-barrier-half-stronger | verdict: New finding | line: B5 cilostazol, barrier-sealing rationale | source: pdo_ops_log 320664 (2026-12-21T12:56:34.50071-05:00)

- The 12-13 correction narrowed the entry to human in-vitro plus rat in-vivo.
- That understated it.
- Two papers we did not hold.
- Horai/Nakagawa 2013 is a second independent brain-endothelial barrier result: PDE3B mRNA in rat brain capillary endothelium, cilostazol at 1 and 10 uM raised intracellular cAMP, raised TEER and lowered sodium-fluorescein permeability with both effects significantly reduced by the PKA inhibitor H-89, smoother occludin and F-actin, raised P-glycoprotein activity, and improved TEER in a triple co-culture BBB model after 6 h OGD plus 3 h reoxygenation - rat primary AND human hCMEC/D3.
- Separately, a novel PDE3 inhibitor in mouse tMCAO reduced infarct volume and BBB damage with NO increase in intracerebral haemorrhage and platelet function unaffected, so the PDE3-class brain barrier effect is not antiplatelet-mediated - the confound a PDE3 agent always carries into a vascular brain tumour.
- The 2026 dural-lymphatic paper adds in vivo brain bleeding safety against a warfarin positive control that did expand haematoma.
- With LACI-2 (200 mg/d, 12 months, 363 patients) this is now two independent brain-EC barrier papers with a pinned PKA step, an in vivo PDE3 brain BBB result with the antiplatelet confound excluded, and brain bleeding safety against a positive control.

## 2026-12-21 - The cilostazol drainage mechanism was our inference, not the paper's finding

- Finding id: cilostazol-vegfc-premise-dissolved | verdict: Corrected | line: B5 cilostazol open question: sign of the VEGF-C/FLT4 effect | source: pdo_ops_log 320662 (2026-12-21T12:56:13.187486-05:00)

- SUPERSEDED IN PART 12-21 EVENING - see camp-lowers-vegfc-measured-human: the claim below that no study measures VEGF-C after any cAMP-raising drug is FALSE (PMID 9348202, 8-bromo-cAMP LOWERED VEGF-C in human primary cells), and the sign weight has flipped from UP to DOWN. [9348202]
- The B5 row asked us to settle the SIGN of a VEGF-C/FLT4 effect before any drainage reasoning is reused.
- Read in full, the source paper (Lan, Stroke 2026, dural lymphatics in mouse ICH) makes NO VEGF-C measurement of any kind - no ELISA, qPCR, western or stain, and no VEGFR-3 blockade or Flt4 knockout.
- The authors state twice that the downstream pathway is undefined.
- Separate searches find no study measuring VEGF-C after cilostazol, any PDE3 inhibitor or any cAMP-raising drug, and nothing in any tissue linking cAMP to VEGFR-3 expression.
- The axis is real but only for a different compound (notoginsenoside R1, cAMP/PKA/CREB to VEGF-C, VEGFR-3-knockout dependent).
- If cilostazol did raise VEGF-C, the sign evidence points to leak UP, not down, in an FLT4-high lymphatic-negative lesion: mature VEGF-C binds VEGFR-2 at 410 pM vs 135 pM for VEGFR-3, VEGF-C overexpression raised tumour permeability VEGFR-2-dependently, and intracerebral VEGF-C disrupted the BBB.
- The leak-DOWN case rests on deleting VEGFR-3, which says nothing about an agonist.
- Also found: human corroboration of our own snRNA premise from 2006 - VEGF-C and VEGFR-3 expressed in human haemangioblastomas with no lymphatic vessels (Jenny 2006), which we had never cited; it attributes VEGF-C mostly to CD163+ macrophages, unreconciled with our tumour-cell attribution.

## 2026-12-21 - A HIF-2a PET tracer is already in a recruiting trial with a CNS hemangioblastoma arm

- Finding id: hif2a-pet-hb-readout | verdict: New finding | line: Imaging readouts in hemangioblastoma / post-belzutifan remnant | source: pdo_ops_log 320646 (2026-12-21T12:16:02.484936-05:00)

- We have recorded more than once that there is no imaging readout in HB that reports on the drug target rather than on perfusion, and that enhancement is dominated by blood volume and flow (PMIDs 9413283, 24880233, 42352460). [9413283, 24880233, 42352460]
- That is now out of date.
- NCT04989959 at UT Southwestern is RECRUITING with a third cohort of VHL patients who have CNS hemangioblastoma and are planning to start belzutifan, imaged with [18F]PT2385 PET/CT or PET-MRI to measure HIF-2a expression; its IND-enabling preclinical package published 2026-12-16 as PMID 43196821. [NCT04989959]
- The trial was already in our trials table since creation but tagged tumor_type rcc, which is why its hemangioblastoma arm never reached the HB lanes; it is re-tagged multi.
- Four limits carry with this and must travel with any use of it: Cohort 3 images patients BEFORE they start belzutifan, so as written it does not test residual hemangioblastoma after belzutifan exposure and only the protocol optional repeat-PET provision would; no CNS dosimetry or brain background is reported anywhere, so tracer behaviour in brain is unknown and the HB application is our inference rather than demonstrated; the HIF-2a IHC correlation was built in ccRCC tumorgrafts with no HB tissue; and PT2385 binds the HIF-2a PAS-B pocket, the same pocket where G323E resistance mutations sit, so a PAS-B-mutant tumour could read PET-negative while still expressing HIF-2a - the tracer reports bindable target, not total protein, and that last point is our inference, not the authors.

## 2026-12-19 - Neither metformin nor AZD3965 earns a board row from this work

- Finding id: hb-lactate-paper-metformin-azd3965-no | verdict: Caveat | line: Candidate screening / what not to advance | source: pdo_ops_log 320606 (2026-12-19T15:39:50.712028-05:00)

- Metformin: no.
- Not on toxicity, since it is exactly the chronic well-tolerated drug the corrected gate is forbidden to hold, but because the source paper used 10 mM, about 500 to 1,000 times peak human plasma and roughly 13,000 times measured human CSF of 0.74 uM; because a simultaneous fall in glucose uptake and lactate output is the fingerprint of fewer living cells, with a published warning that colorimetric viability assays manufacture exactly that artefact; because the best oxygen-matched primary study at the same 1% O2 found metformin RAISED glucose consumption and lactate; and because metformin's HIF-1a suppression already has a complex-I explanation that needs no lactylation loop.
- AZD3965, the only MCT inhibitor ever dosed in humans: no, on ocular grounds.
- Five of seven dose-limiting toxicities were ocular, electroretinogram retinopathy was the commonest adverse event, and the trial excluded prior retinal disease because MCT1 is expressed in the eye.
- VHL patients have retinal hemangioblastomas and belzutifan's best LITESPARK-004 result was 100% of 16 evaluable eyes improved.
- Same exclusion logic as rosuvastatin.
- Add grade 3 acidosis and a case of refractory hyperlactataemic acidosis after the first dose.
- The chr3-loss HB tumour clone in our GSE214906 reanalysis is also 13.3% MCT4-positive, and MCT4 co-expression is a demonstrated resistance mechanism to MCT1 inhibition.

## 2026-12-19 - HB's 1.3 ppm MRS peak is lipid, so lactate in HB has never been looked for

- Finding id: hb-27-mrs-peak-is-lipid | verdict: Caveat | line: Non-invasive pharmacodynamic readouts | source: pdo_ops_log 320604 (2026-12-19T15:39:50.712028-05:00)

- MR spectroscopy lactate looked like a free non-invasive pharmacodynamic readout for a field whose only markers are EPO and haemoglobin.
- It does not work naively in hemangioblastoma.
- The 1.3 ppm peak in HB is lipid: one case report with histological confirmation states no lactate peak was recognised and attributes the 0.9-1.4 ppm signal to intratumoral lipid; the largest HB-containing series scores it as LIP with high lipids in haemangioblastoma p<0.01; a 3T series reports it as inseparable Lip/Lac at TE 36 ms and says the HB peak mainly corresponds to lipid.
- The one positive lactate claim is a single pre-3T case of a cystic lesion.
- Our own nuclei explain why: the tumour cell is PLIN2-high and CPT1A-near-absent at matched depth, so it stores lipid and does not oxidise it, and the confound is constitutive rather than incidental.
- The experiment is specified, not blocked: TE 135-144 ms, where lactate inverts as a doublet and lipid is suppressed, which no HB study has ever done.
- Separately, lactate has never been measured in HB tissue or cyst fluid by any method; the only solute ever quantified in HB cyst fluid is VEGF.

## 2026-12-19 - The lactylation-to-HIF axis has never been tested on HIF-2a

- Finding id: hb-26-epas1-lactylation-gap | verdict: New finding | line: HIF isoform / epigenetic regulation of HIF | source: pdo_ops_log 320602 (2026-12-19T15:39:29.853417-05:00)

- The lactate-to-histone-lactylation-to-HIF literature is about fifteen papers deep and every one of them runs through HIF-1a.
- Verified three ways on 2026-12-19: PubMed lactylation AND EPAS1 returns exactly one record and it is lactylation of HDAC1, an eraser enzyme, upstream of EPAS1 in glioblastoma, not histone marks at the EPAS1 locus and not in VHL; PubMed lactylation AND HIF-2alpha returns six records and none tests lactylation to EPAS1 transcription; Europe PMC full text returns two unrelated reviews.
- No paper tests whether lactylation marks occupy the EPAS1 locus, whether lactyl-CoA supply changes EPAS1 transcription, or whether HIF-2a protein is lactylated.
- HB and VHL-null ccRCC are the HIF-2a lesions, so the axis is untested in exactly the biology where it would matter most.
- Separately, the only lactylation work in VHL-null cells reports an H4K12la-PGK1 loop that glucocorticoids suppress, with greater HIF-2 inhibitor sensitivity when the mark is down, which converges independently on our own steroid-potentiates-belzutifan line.

## 2026-12-19 - The HB tumour cell is a lactate consumer, and its transporter is MCT1

- Finding id: hb-24-tumour-cell-lactate-consumer | verdict: New finding | line: Tumour-cell metabolism / lactate axis | source: pdo_ops_log 320600 (2026-12-19T15:39:29.853417-05:00)

- Tested on 143 chr3-loss versus 63 chr3-intact HB tumour nuclei at matched sequencing depth (2,400 UMI, GSE214906 rebuilt).
- The VHL-null tumour cell looks like a lactate CONSUMER, not a producer.
- Its dominant monocarboxylate transporter is the high-affinity importer MCT1, 27.3% of tumour nuclei versus 1.9% endothelial and 0.5% myeloid, and MCT1 beats MCT4 inside the same nuclei; MCT4, the low-affinity exporter and the validated HIF-1a target, is no higher in tumour than in macrophages.
- ACLY is tumour-restricted, CPT1A is near-absent while PLIN2 is enriched, and the glycolytic genes including HK2 are not higher in the VHL-null clone than in the chr3-intact one.
- This inverts the canonical metabolic-symbiosis assignment, in which MCT4 sits in the tumour cell and MCT1 in endothelium.
- A 2001 immunohistochemistry survey of 83 CNS tumours already reported MCT1 strongest in hemangioblastoma and was never followed up, so this is protein-level corroboration, not a scoop.

## 2026-12-19 - p300/CBP degrades HIF-2a through a surface G323E does not touch

- Finding id: hb-25-p300-hif2a-degradation | verdict: New probe | line: Post-belzutifan resistance / HIF-2 target space | source: pdo_ops_log 320598 (2026-12-19T15:39:05.082242-05:00)

- A Cancer Letters paper published 2 Oct 2026 shows that blocking p300/CBP lowers HIF-2a PROTEIN in three VHL-null renal lines while its mRNA rises, by accelerated proteasomal degradation after loss of HIF-2a acetylation; with cabozantinib it produced complete regression in a VHL-deficient patient-derived xenograft.
- The p300/CBP contact is the CTAD/CH1 interface, a different domain from the PAS-B pocket that every HIF-2 asset binds and where the only documented human resistance mutation, EPAS1 G323E, sits.
- This is the first mechanistically distinct attack on HIF-2 we have found rather than another molecule in the same pocket.
- PubMed carries no abstract for the paper, which is probably why our sweeps missed it.
- Not a board row: no CNS data of any kind, and inobrodib causes grade 3-4 myelosuppression that is additive with belzutifan anaemia of 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort (PMID 42610708, n=59). [42610708]

## 2026-12-19 - Approved proteasome inhibitors stabilise the commonest hereditary VHL point mutant and restore HIF2a downregulation

- Finding id: sid-pvhl-refolding-probe | verdict: New probe | line: Personalised therapy routes for VHL | source: pdo_ops_log 320596 (2026-12-19T14:59:32.730975-05:00)

- VHL-R167Q, the commonest VHL point mutation in hereditary VHL disease, binds elongin C and elongin B with much less avidity than wild type but retains residual capacity to form the complex, downregulate HIF2a and suppress tumorigenesis, and its protein LEVELS dictate that ability.
- The proteasome inhibitors bortezomib and carfilzomib, both already in clinical use, stabilise VHL-R167Q and increase its ability to downregulate HIF2a.
- In silico work in the same paper identifies other missense VHL mutants plausibly rescuable the same way.
- About one third of VHL mutations are missense.
- A repurposing hypothesis with approved drugs, a germline-genotype-defined subset and a clean mechanistic readout, twelve years old with no clinical follow-up found.
- Applies only to the missense subset; for nonsense VHL, readthrough agents such as ataluren and aminoglycosides return zero VHL-specific papers in either direction.

## 2026-12-19 - A VHL-derived frameshift neoantigen was immunogenic in resected ccRCC, so low mutation burden is not disqualifying

- Finding id: sid-vhl-neoantigen-is-immunogenic | verdict: New finding | line: Personalised therapy routes for VHL | source: pdo_ops_log 320594 (2026-12-19T14:59:24.156062-05:00)

- In a phase 1 of a personalised long-peptide vaccine in nine patients with fully resected high-risk ccRCC, there were no recurrences at median 40.2 months and T-cell responses in all nine, including responses against peptides derived from VHL, PBRM1, BAP1, KDM5C and PIK3CA, with VHL-, PBRM1- and BAP1-derived peptides expanding T cells that recognised autologous tumour.
- The tumours carried a median of only 45 high-quality coding mutations, and one patient's VHL-derived peptide contained a frameshift.
- Two limits: nothing establishes that any VHL-derived neoantigen is shared across patients, and germline VHL loss is present in every cell, so only the somatic second-hit configuration plus a frameshift-derived novel peptide is tumour-restricted.
- The gap underneath it is that there is effectively no PD-L1, TIL or immune single-cell characterisation of HB in the literature and no reported checkpoint-inhibitor outcome in any VHL patient.

## 2026-12-19 - No radioligand therapy has ever been given to a hemangioblastoma, and the SSTR target may be endothelial

- Finding id: sid-no-prrt-ever-given-to-an-hb | verdict: Caveat | line: Theranostic targets in hemangioblastoma | source: pdo_ops_log 320592 (2026-12-19T14:59:14.278-05:00)

- The expression-to-PET-to-treat loop that worked for Sid Sijbrandij's osteosarcoma closes in HB only up to the PET step.
- SSTR has the most HB imaging data, about 16 patients across 10 reports plus two VHL series, but the tissue evidence is conflicting and points away from the tumour cell: SSTR2A colocalises with endothelium rather than stromal cells in 43 samples from 26 VHL patients, and a 112-case series found no SSTR2A expression at all.
- No PRRT has ever been given to an HB.
- The only VHL patient on record to receive PRRT, for a pancreatic NET, died nine months later of acute haemorrhage into a hemangioblastoma, with no HB dosimetry reported.
- There are no data anywhere on peritumoral oedema, cyst expansion, cord dose or haemorrhage after radioligand therapy in HB.
- In RCC, PSMA PET avidity did not translate into dose: 0.2 to 0.5 Gy after 6.9 GBq.

## 2026-12-19 - CAIX protein is present in essentially every HB, even though the tumour-cell transcript is CA12

- Finding id: sid-caix-protein-in-hb | verdict: New finding | line: Theranostic targets in hemangioblastoma | source: pdo_ops_log 320590 (2026-12-19T14:59:04.043434-05:00)

- Our single-nucleus reading that the HB tumour cell's carbonic anhydrase transcript is CA12 rather than CA9 stands at the transcript level, but CAIX PROTEIN is diffusely and membranously positive in effectively every HB ever stained: 112 of 112 in one series, 18 of 20 strong and diffuse in another, 10 of 10 in a third, with no difference between sporadic and VHL HB.
- Transcript is not protein here.
- That makes CAIX the best-supported biological target for a VHL theranostic even though its imaging evidence in HB is a single 2026 case with 68Ga-DPI-4452.

## 2026-12-19 - Boswellia is under-sourced on the boards, not unsupported

- Finding id: hb-8-boswellia-under-sourced | verdict: Caveat | line: B4 and B5 Boswellia rows | source: pdo_ops_log 320588 (2026-12-19T14:56:55.46027-05:00)

- A side finding from checking the montelukast novelty claim, and it points the other way from everything else today.
- The 12-16 board sweep recorded that Boswellia has no randomised oedema-volume data anywhere.
- That is true of the citation actually attached to the row, which is a pharmacokinetics review, and false of the literature: PMID 21287538 is a prospective randomised placebo-controlled double-blind trial in 44 patients with T2 cerebral oedema volume as its primary endpoint, and it is positive. [21287538]
- So the strongest human evidence for the agent was never attached to the rows that rank it, and the rows look weaker than the evidence warrants.
- Two honest limits that travel with it: the authors say the effect may be an additional antitumour effect rather than an anti-oedema one, and our own record has the 5-LOX mechanism falsified at achievable concentrations, so the trial supports the agent without establishing how it works.

## 2026-12-19 - Montelukast removed from B5: the ligand has no producer

- Finding id: hb-12-montelukast-demotion-case | verdict: Retired | line: B5 rank 7, montelukast | source: pdo_ops_log 320584 (2026-12-19T14:00:11.671596-05:00)

- Three things moved against the row on one day and one of them carries it alone.
- THE LOAD-BEARING ONE: LTC4 synthase, the committed non-redundant enzyme for the ligands montelukast blocks, is a powered null in every hemangioblastoma compartment - 0.0 per cent stromal, 0.5 per cent endothelial and 1.6 per cent myeloid with every nucleus downsampled to 2,000 UMI, all three above the 60-nucleus null floor, 33 UMI across 1,526 nuclei.
- Second, the receptor it blocks does not clear the positive floor anywhere at matched depth, while the receptor this tumour does carry is CysLT2 on mural cells, which montelukast does not block.
- Third, a montelukast dementia trial posted on 16 December is intention-to-treat negative and needed a new mucoadhesive formulation at 30 mg twice daily to chase a CNS effect (PMID 43201740). [43201740]
- One thing moved in its favour and does not offset these: blood-side leukotriene raises permeability inside brain tumour selectively because tumour capillaries lose the gamma-GTP barrier (PMID 7931622), and our own nuclei show GGT1 at 0.0 per cent of hemangioblastoma endothelium at matched depth against GGT5 at 23.7 per cent, so that published geometry holds here. [7931622]
- A safety note against: in a seizure model a CysLT antagonist made barrier leak worse (PMID 42557520). [42557520]

## 2026-12-19 - Our zero-records claim was wrong, and so was the first correction of it

- Finding id: hb-leak-lt-pathway-already-randomised | verdict: Corrected | line: B5 leak board, novelty argument for the leukotriene lane | source: pdo_ops_log 320582 (2026-12-19T14:00:11.671596-05:00)

- The record carried: in 33 years no leukotriene-pathway drug has ever been tested against brain-tumour oedema in any species, zero records.
- That is wrong.
- Boswellia serrata 4200 mg a day was tested against placebo in 44 patients irradiated for brain tumours with T2 oedema volume as the primary endpoint, and it was POSITIVE - oedema fell more than 75 per cent in 60 per cent on drug against 26 per cent on placebo, p=0.023 (PMID 21287538, Kirste 2011). [21287538]
- The EMA designated the extract an orphan drug for peritumoral brain oedema in 2002 on a 5-LOX rationale.
- BUT the first correction then overreached in the other direction by calling this a positive read on the leukotriene pathway that failed to translate.
- It is only an upstream pathway read if boswellic acids act through 5-LOX, and our own record has that mechanism falsified at achievable concentrations.
- So the honest statement is narrower on both sides: an agent marketed on a 5-LOX rationale was tested against brain-tumour oedema and worked, its mechanism is not established, and no CysLT1 receptor antagonist has ever been tested.
- Neither the trial nor its absence carries the montelukast removal; the LTC4S null carries that alone.

## 2026-12-19 - The one leukotriene receptor hemangioblastoma clearly carries is CysLT2, and it is mural

- Finding id: hb-cyslt2-mural-receptor | verdict: New finding | line: B5 leak board, leukotriene receptors in HB | source: pdo_ops_log 320580 (2026-12-19T14:00:11.671596-05:00)

- CYSLTR2 is 37.0 per cent of pericyte and mural nuclei raw and 23.4 per cent at matched depth, against 0.5 per cent endothelial, n=64 against 417.
- It survives the depth check that withdrew the CysLT1 reading, and it reverses the 12-13 statement that CYSLTR2 is below 7 per cent everywhere, which was made before the mural compartment was read separately.
- It agrees with the published human localisation of CysLT2 to vascular smooth muscle and explicitly not to endothelium (PMID 15916734). [15916734]
- Montelukast does not block CysLT2.
- The only dual CysLT1 and CysLT2 asset ever in humans is gemilukast, which needs a counterparty and is behind the outreach pause.
- The pericyte compartment call is the weakest in this dataset, so treat the cell type as provisional while the contrast itself is sound.

## 2026-12-19 - Endothelial CysLT1 at 15 per cent does not survive depth matching

- Finding id: hb-cysltr1-depth-withdrawn | verdict: Corrected | line: B5 leak board, HB-12 montelukast | source: pdo_ops_log 320578 (2026-12-19T14:00:11.671596-05:00)

- We have cited CYSLTR1 at 15.0 to 15.3 per cent of hemangioblastoma lesion endothelium as the predicted-and-confirmed receiver for HB-12.
- With every nucleus downsampled to 2,000 UMI it is 4.3 per cent endothelial, and the highest value in any compartment is myeloid at 7.8 per cent.
- At matched depth CysLT1 clears the 10 per cent positive floor nowhere.
- The raw figure was partly library size, the same failure mode as the CA12 co-detection result on 12-15.
- Withdraw the positive call; the honest statement is that CysLT1 is not detected above floor in any hemangioblastoma compartment in this assay.

## 2026-12-19 - LTC4 synthase is a powered null in every hemangioblastoma compartment

- Finding id: hb-12-ltc4s-powered-null | verdict: New finding | line: B5 leak board, HB-12 montelukast | source: pdo_ops_log 320576 (2026-12-19T14:00:11.671596-05:00)

- Montelukast blocks CysLT1, the receptor for LTC4, LTD4 and LTE4.
- LTC4 synthase is the committed, non-redundant enzyme that makes those ligands; in the LTC4S-null mouse that activity is absent from brain and the glutathione-S-transferases do not substitute (PMID 11319240). [11319240]
- Rebuilt GSE214906 and read the whole cascade by compartment: LTC4S is 1.4 per cent of stromal nuclei (n=140), 3.7 per cent endothelial (n=459) and 4.9 per cent myeloid (n=183), falling to 0.0, 0.5 and 1.6 per cent when every nucleus is downsampled to 2,000 UMI.
- All three clear the 60-nucleus null floor.
- Total coverage is 33 UMI across 1,526 nuclei.
- The macrophage-producer model adopted on 12-13 fails its own pre-registered rescue test, which required LTC4S above 10 per cent in myeloid.
- HB myeloid cells carry ALOX5 (25 per cent at matched depth) but almost no FLAP and no LTC4S: they make the upstream intermediate, not the cysteinyl branch.

## 2026-12-18 - Nobody has ever reported iron status in a belzutifan-treated patient

- Finding id: belzutifan-iron-absorption-gap | verdict: New probe | line: belzutifan tolerability - is the anaemia partly an iron-absorption defect | source: pdo_ops_log 320546 (2026-12-18T09:31:00.110706-05:00)

- Found by reading the dietary-HMF paper in reverse.
- HIF-2a is the master transcriptional regulator of duodenal iron absorption - Dcytb, DMT1, ferroportin and hephaestin are its targets.
- Belzutifan inhibits HIF-2a systemically, duodenum included.
- Its anaemia is near-universal and dose-limiting: 93 pct all grades in LITESPARK-004 (7 pct grade 3+), 88 pct in -005 (29 pct grade 3+), 95 pct in -022 (11 pct grade 3+); 22 pct transfused and 20 pct given an ESA in -005; interruption for anaemia 8-25 pct and reduction 3.2-17 pct across trials.
- Yet a PubMed search for belzutifan AND iron returns three records, none about iron status in treated patients, and the WELIREG label does not mention iron anywhere, including in the anaemia warning and the dose-modification table - management is specified as transfusion and dose modification only.
- HYPOTHESIS, not a finding: part of belzutifan-associated anaemia may be a drug-induced functional block on duodenal iron absorption rather than EPO suppression alone, in which case some patients being transfused or dose-reduced may be iron-deficient in a way oral iron could address, protecting dose intensity.
- The HMF paper is incidental evidence that a dietary route into the same duodenal pathway exists; it is not the candidate.

## 2026-12-18 - Dietary HMF cannot blunt belzutifan, and there is no food to avoid

- Finding id: hmf-dietary-phd-no-effect | verdict: Retired | line: belz_resistance - dietary 5-HMF as a PHD inhibitor blunting belzutifan | source: pdo_ops_log 320544 (2026-12-18T09:30:46.009386-05:00)

- The briefing item is a real paper (PMID 43125283): food-browning 5-HMF is oxidised presystemically to 5-HMFA, which stabilises HIF-2a in rat duodenum, liver and kidney and acts as a mixed-type PHD3 inhibitor. [43125283]
- It cannot blunt belzutifan, for two independent reasons.
- Belzutifan binds a buried PAS-B cavity and blocks HIF-2a:ARNT allosterically; it is not competitive with oxygen, 2-OG, ARNT or DNA, so stabilised HIF-2a has nothing to out-compete, and across ccRCC lines spanning a wide range of HIF-2a protein the PT2399 IC50 did not shift (Cho 2016) while LOW HIF-2a is the resistant phenotype (Chen 2016).
- Second and stronger: PHDs act upstream of pVHL, so in the VHL-null stromal cell a PHD inhibitor has zero stabilisation headroom - the degron is already broken distal to the enzyme.
- Exposure falls short by 2-3 orders of magnitude anyway (habitual 3-10 mg/day, measured P95 25-30 mg/day, parent HMF plasma ~0.04 uM, against a 6.73 uM Ki for the nearest sibling in the same lab assay and 0.7-30 nM for clinical PHD inhibitors).
- The widely quoted 150 mg/day heavy-consumer figure is a 1984 estimate the food literature itself calls an overestimate.
- The proposed EPO/Hb depth-of-suppression test is also dead: a PHD inhibitor moves renal EPO UP in pVHL-intact cells, so the marker would move with no tumour effect, and dietary protein alone swings EPO 2.2-fold, more than molidustat 50 mg.
- NO FOODS TO AVOID - NTP found no carcinogenicity in rats or male mice, the largest realistic single exposure sits 160x below the BMDL, and the mechanism is void in the tumour cell at any dose.
- Our own data put EGLN3 at 74.4 pct of tumour nuclei vs 2.4 pct elsewhere, so the hypothesis picked the right hydroxylase and still fails.

## 2026-12-17 - Half the back-catalogue sweep was being spent on 370 topics measured dead over 866,543 papers, because the bandit's smoothing floor ignores sample size

- Finding id: sweep-dead-arms-take-half-the-capacity | verdict: New finding | line: Material supply / sweep yield | source: pdo_ops_log 336259 (2026-12-17T15:36:15.850678-05:00)


## 2026-12-17 - Publication age is NOT why the back-catalogue sweep stopped yielding - I told the programme lead it was, and that was wrong

- Finding id: sweep-age-not-the-driver | verdict: Corrected | line: Material supply / sweep yield | source: pdo_ops_log 336257 (2026-12-17T15:35:53.733421-05:00)


## 2026-12-17 - The dataset our 101 targets rest on contains an unused cystic-versus-solid arm

- Finding id: gse148216-cystic-vs-solid-arm-unused | verdict: New finding | line: Cystic compartment / target opportunities | source: pdo_ops_log 320502 (2026-12-17T15:16:23.072899-05:00)

- GSE148216, the dataset the whole pdo_v_target_opportunities view and its 101 targets rest on, is not what our own caveat describes.
- Our caveat calls it effectively n=3 bulk, Cufflinks FPKM against GTEx TPM.
- The deposit is actually a 3-versus-3 DESIGNED CONTRAST: verified at sample level today, A35N/A38N/A43N are tissue: Cystic hemangioblastoma and A37S/A39S/A41S are tissue: Solid hemangioblastoma, from an integrated lipidomics and transcriptomics study of peritumoral cyst formation.
- So a matched, same-platform, same-lab cystic-versus-solid HB transcriptome contrast is already in hand for the compartment that is our first priority, and the GTEx cross-platform null that makes our negative calls untrustworthy is not needed for it.
- The paper also reports a lipid profile for the cystic group - lower triacylglycerol, ceramide, LPC and LPE, higher PC and PE - which bears on the cyst-is-serum claim that currently rests on one 2006 silver-stained 2D gel.
- GUESS, not verified from here: that the within-series contrast was never run. n is 3 versus 3, so this is a lead to test, not a result.

## 2026-12-17 - 37,088 high-relevance papers have never had a full-text fetch attempted; about 18 per cent would yield one

- Finding id: supply-fulltext-backfill-measured | verdict: New finding | line: Material supply / deep_read | source: pdo_ops_log 320500 (2026-12-17T15:12:17.339577-05:00)

- Full text is not an unused source - pdo_fulltext already holds 417,571 PMIDs with 343,185 bodies retrieved, averaging 36k characters, and deep_read already reads full text.
- The gap is a backfill.
- At relevance >=4 we hold 58,977 papers and have attempted full text for only 21,889, so 37,088 have never been tried.
- Measured on a random sample of 200 of those: 62 carry a PMCID (31 per cent) and 28 to 37 of the 62 return machine-retrievable full text depending on retries, the NCBI BioC endpoint being flaky and Europe PMC rescuing only 1 of 25 it refused.
- Net about 18 per cent, so roughly 6,700 new full texts at relevance >=4 and about 26,000 more across relevance 3.
- The case for reading them is that our own worst errors - depth confounding, response-rate denominators, whether a comparator existed, enhancement read as viability - are invisible in abstracts, so this is a different test rather than a louder one.
- GUESS, not measured: the promote rate on abstract-declined papers read in full.

## 2026-12-17 - Dataset metadata is abstract-shaped, 200k records, and we hold none of it

- Finding id: supply-dataset-metadata-lane | verdict: New probe | line: Material supply / screening | source: pdo_ops_log 320498 (2026-12-17T15:12:16.787485-05:00)

- Our lanes eat abstracts, and a GEO series record is abstract-shaped too: title, summary, overall design.
- There is no dataset-metadata table anywhere in the schema, so this corpus has zero overlap with the exhausted 2M-paper pool.
- Measured live: 137,048 human GEO series (40,528 of them 2024-26), 43,389 PRIDE projects, 1,129,477 BioProject records; SRA, ArrayExpress and MassIVE are reachable on the existing allowlist.
- Filtered to human and plausible tissue that is roughly 200k records, under a day of cluster screening time.
- The yield mode is proven rather than hoped for: the best find of the past month, the human HB scRNA-seq that sits in SRA and was left out of its own paper GEO deposit, came from doing exactly this search once by hand, and the 12-15 audit recorded three distinct ways a dataset stays unread that no disease-term keyword search can reach.

## 2026-12-17 - The combo partner pool is the approved-drug set, and ChEMBL holds 12,559 more human-tested molecules

- Finding id: supply-chembl-clinical-stage-partners | verdict: New finding | line: Material supply / combo lanes | source: pdo_ops_log 320496 (2026-12-17T15:11:57.487554-05:00)

- combo_screen finished because it screened 3,932 belzutifan-partner pairs, which is essentially our whole compound table (4,278 rows).
- Measured against ChEMBL live: 4,225 molecules at max_phase 4, so our partner pool IS the approved-drug set.
- ChEMBL holds a further 12,559 molecules at max_phase 1-3 that have been given to humans and have never been screened here.
- This is new input material for the idle thinking lanes, not a lowered bar: combo_min_score stays 55 and the judge pass mark stays 60/90.
- Expect a lower pass rate than approved drugs, because phase 1-2 agents mostly lack the chronic tolerability data the toxicity gate judges on and many are dead assets.

## 2026-12-17 - The two carbonic anhydrase rows on B3 are now adjacent, same tier, separated by ordering alone

- Finding id: hb-b3-ca-rows-not-separated | verdict: Caveat | line: B3 belzutifan + zonisamide (rank 2), belzutifan + acetazolamide (rank 3) | source: pdo_ops_log 320494 (2026-12-17T09:05:29.813184-05:00)

- After the 12-16 relabel both rows read mechanistic-only, and zonisamide sits directly above acetazolamide.
- Zonisamide reached rank 2 by VACANCY (pralsetinib left B3 on 12-16), the same mechanism that put it at rank 3 and prompted the original flag.
- So two rows covering one target class are separated by nothing but position, which is the exact pattern the board-citation sweep warns about: a position-seeded row sits for weeks looking like a judgement.
- STATE THE SEPARATOR ACCURATELY, because the strong version of it was already retracted once on 12-15.
- Acetazolamide is potent at BOTH relevant isoforms (CA IX Ki 25 nM, CA XII 5.7 nM).
- Zonisamide covers only one of the two, but covers it BETTER than acetazolamide does (CA IX Ki 5.1 nM) and is weak at CA XII (11,000 nM) - source sentence 16039848, quoted whole this time. [16039848]
- Our own depth-matched nuclei put the tumour cell transcript at CA12 29.4% against CA9 5.0% (paired p=2.4e-06), which favours acetazolamide - but that is a TRANSCRIPT ordering, and CA IX PROTEIN is present in 100% of 112 HB (41762700) and high alongside CA XII by IHC, Western and ISH (16212811). [41762700, 16212811]
- So the breadth argument for acetazolamide is real and the potency argument for zonisamide is also real, and which one matters depends on which isoform carries FUNCTION in HB - the question nobody anywhere has answered.

## 2026-12-17 - Zonisamide evidence tier corrected to mechanistic-only on both stores

- Finding id: hb-b3-zonisamide-cloud-label | verdict: Corrected | line: B3 carbonic anhydrase line | source: pdo_ops_log 320492 (2026-12-17T08:58:04.501994-05:00)

- The B3 row belzutifan + zonisamide carried evidence level animal.
- There is no animal study of zonisamide in any tumour.
- PMID 26252502 is a radiosensitisation study in VHL-null xenografts using AEBS, a different sulfonamide, with neither zonisamide nor a HIF-2 inhibitor in it; it did include a drug-alone no-radiation arm, and its significant in-vivo result was AEBS plus irradiation beating all controls including AEBS alone, so it reports no monotherapy growth-dependency result. [26252502]
- The only zonisamide-cancer link anywhere is a drug-target database annotation inside a two-patient renal-pelvis study, PMID 36052737, which is not evidence. [36052737]

## 2026-12-16 - GATED TO 2027: the carbonic anhydrase function question needs a registry, so it is not a runnable experiment now

- Finding id: hb-ca-function-registry-2027 | verdict: New probe | line: Carbonic anhydrase line (B3 zonisamide, B3 acetazolamide) | source: pdo_ops_log 320448 (2026-12-16T10:21:45.515721-05:00)

- Presence is settled and needs no further work: CA IX and CA XII protein are both high in VHL hemangioblastoma (16212811, 120 specimens by IHC, Western and in situ hybridisation; 41762700, CA IX in 100% of 112 HB). [16212811, 41762700]
- What has NEVER been answered anywhere is whether blocking carbonic anhydrase does anything in a hemangioblastoma - it has never been tested in a patient or in an animal, and no trial anywhere combines a CA inhibitor with a HIF inhibitor.
- The cheapest route needs no new tissue, no animal and no trial: acetazolamide and zonisamide are already taken chronically for epilepsy, altitude and raised intracranial pressure, so VHL patients with serial MRI who were on one for an unrelated reason form a natural comparison of lesion growth rates.

## 2026-12-16 - B3 zonisamide relabelled from 'animal' to 'mechanistic-only' - APPLIED

- Finding id: hb-b3-zonisamide-animal-label | verdict: Corrected | line: B3 belzutifan + zonisamide | source: pdo_ops_log 320446 (2026-12-16T10:21:45.515721-05:00)

- APPLIED on HealthB 2026-12-16 16:29Z and holding in the 12-17 12:28 snapshot.
- The row carried evidence label 'animal' and no animal study of zonisamide in any tumour exists - verified across PubMed, ChEMBL and ClinicalTrials.gov, with no published experimental work on zonisamide in cancer, hypoxia, tumour pH, VHL or RCC at all.
- That alone is why the label was wrong.
- The only CA9-zonisamide-cancer link anywhere is a drug-target DATABASE ANNOTATION in a two-patient renal-pelvis sequencing paper (36052737) and must never be cited as evidence. [36052737]
- On the nearest adjacent paper, 26252502 (AEBS and CA9 shRNA in 786-O xenografts): it is a RADIOSENSITISATION study reporting no monotherapy growth-dependency result - the significant in-vivo finding was AEBS combined with 6 Gy, which grew slower than all controls INCLUDING an AEBS-alone arm - and it used AEBS, a different sulfonamide, with neither zonisamide nor a HIF-2 inhibitor in it. [26252502]
- CORRECTED 12-16: an earlier version of this row said 26252502 had 6 Gy in EVERY in-vivo arm. [26252502]
- False, a drug-alone arm existed, withdrawn; the conclusion is unchanged and if anything better supported, since the combination had to beat that arm.
- The row itself STAYS on B3 - this never reversed the programme lead's 12-15 decision to keep zonisamide.

## 2026-12-16 - Claudin-5 is halved in hemangioblastoma endothelium, and it replicates across platform, patient and pipeline

- Finding id: hb-cldn5-halved-in-hb-endothelium | verdict: New finding | line: Non-VEGF leak: why does the hemangioblastoma vessel leak, and what is the stain that shows it? | source: pdo_ops_log 320408 (2026-12-16T01:49:20.426172-05:00)

- In a CD31-sorted hemangioblastoma library rebuilt from raw reads, claudin-5 is detected in 47.9 per cent of endothelial cells against 99.5 in a same-lab glioblastoma, 91.1 in a brain metastasis, 99.4 in a low-grade glioma sorted the same day, 99.7 in a cavernoma and 99.9 in normal temporal lobe.
- It is the only gene in the whole comparison that separates the hemangioblastoma from every comparator in one direction, enhancing and non-enhancing alike.
- Three things make it solid.
- It replicates across platform, patient and pipeline: the GSE214906 single-nucleus data give endothelial claudin-5 at 45.3 per cent, and the comparators establish that 45 to 48 per cent is abnormally low rather than a technical floor.
- The other endothelial identity and junction genes do not move with it, VE-cadherin at 1.25 times the enhancing median, CD31 at 0.96, ERG at 1.38 and von Willebrand factor at 0.70, so this is not a general tissue-quality effect.
- And the depth-matching retention filter keeps the hemangioblastoma library richer half of cells while keeping almost all glioblastoma cells, which biases the hemangioblastoma upward, so a deficit that survives is conservative.
- It is mechanistically coherent with PLVAP at 86.8 per cent in the same cells: a vessel that gains fenestral diaphragms and loses half its claudin-5 leaks by two routes at once.
- Claudin-5 has never been examined in hemangioblastoma.
- A PubMed search for hemangioblastoma with claudin-5 or CLDN5 returns zero records, verified live; the single hit for hemangioblastoma with claudin, PMID 17284108, concerns claudin-1 in meningioma. [17284108]
- LIMITS: one patient, untreated tissue, cells from a CD31 sort so nothing about compartment proportions, germline VHL status not recorded, and no mitochondrial quality control was applied in any library because the transcriptome index excluded mitochondrial transcripts.

## 2026-12-15 - Non-statin LDL agents on a belzutifan backbone: the PCSK9 agents are the only ones with nothing to interact through, and bempedoic acid is the one to argue against

- Finding id: nonstatin-ldl-agents-on-a-belzutifan-backbone | verdict: None | line: None | source: pdo_ops_log 320396 (2026-12-15T17:50:05.293274-05:00)


## 2026-12-15 - HMGCR rs17244841 is not an actionable statin-response variant, and consumer reports overstate it

- Finding id: hmgcr-statin-response-variant-is-not-actionable | verdict: None | line: None | source: pdo_ops_log 320394 (2026-12-15T17:49:22.697543-05:00)


## 2026-12-15 - Fluvastatin and CYP2C9: the agent that is cleanest on the pharmacogenes is the weakest agent in the class

- Finding id: statin-fluvastatin-cyp2c9-cap-vs-ldl-efficacy | verdict: None | line: None | source: pdo_ops_log 320392 (2026-12-15T17:48:54.480521-05:00)


## 2026-12-15 - Chromosome 3 loss CANNOT stand in for the unrecorded germline VHL status in this dataset, and the unsorted library is ambient-dominated

- Finding id: hb-sra-chr3-genotype-unmeasurable | verdict: Caveat | line: Genotype-defined HB tumour cell / data sources | source: pdo_ops_log 320384 (2026-12-15T17:10:02.930432-05:00)

- The pre-registered kill criterion for question 1 fired.
- Per-cell 100-gene-window dosage against an immune/fibroblast/lymphoid reference from the same library returned absolute scores of 0.02 or less for EVERY chromosome in EVERY cluster.
- Pseudobulk dosage per cluster (12,898 genes, 0.4-5.4M UMI a cluster) gives chr3-minus-autosome-median of -0.028 for the candidate tumour cluster, inside the -0.034 to +0.044 range of every other cluster; a heterozygous loss should read near -0.3.
- So NO genotype claim is made from this dataset, as pre-registered.
- The honest word is UNMEASURABLE, not chr3-intact: the candidate tumour cluster is 181 of 6,749 cells and ambient from normal cells dilutes dosage in exactly the direction observed.
- More reads will not fix it - the limit is ambient, not depth.
- The unsorted library SRR17720203 is poor: all 14 clusters simultaneously carry RGS5 above 89%, NOTCH3 above 66%, CD68 28-63% and PTPRC 18-59%, which broke both the pre-registered margin rule (61% ambiguous) and a post-hoc enrichment rule (2,420 cells called erythroid off ambient haemoglobin). [17720203]
- The same pipeline on the sorted library gave PTPRC 0.1%, so this is the material, not the code.
- Two clusters survive: 181 cells carrying the HB tumour signature (VEGFA 77.3%, PGF 45.3%, EGLN3 61.9%, HILPDA 30.4%) and 91 fibroblasts.
- CONSEQUENCE: no compartment-composition or mural-fraction claim from this tumour.
- Separately, the metastasis-into-HB rival is NOT SUPPORTED for this tumour (EPCAM 0.1%, PAX8 0.0%, KRT18 1.4% across 16,403 cells, well past the 60-cell null floor) - which says nothing about the 8% at NINDS, so keep PAX8 on the ghost-sleeve panel.

## 2026-12-16 - PLVAP replicated in a second patient on cells, and stronger than the first pass suggested

- Finding id: hb-18-plvap-replicated-second-patient | verdict: New finding | line: HB-18: is hemangioblastoma endothelium formally fenestrated (PLVAP-positive)? | source: pdo_ops_log 320382 (2026-12-15T17:10:02.930432-05:00)

- On the corrected rebuild of all six libraries, PLVAP is detected in 86.8 per cent of hemangioblastoma endothelial cells at matched depth, against 25.4 per cent in a same-lab glioblastoma, 52.1 in a brain metastasis, and 0.1 to 0.2 per cent in a low-grade glioma, a cavernoma and normal temporal lobe.
- That is 2.2 times the median of the two enhancing tumours and several hundred times the non-enhancing vessels.
- The 12-15 figure of 57.9 per cent and the caveat that it was only 1.7 times the nearest enhancing tumour were both artefacts of a broken gene-assignment step and are withdrawn.
- HB-18 is therefore replicated in a second patient, on cells rather than nuclei, with a tumour sorted by the same lab on the same chemistry the day before serving as the batch control.
- State it as: fenestral identity is a hemangioblastoma feature that is shared in part with other enhancing tumours and absent from non-enhancing vessels; never state it against normal brain alone.
- In the same cells claudin-5 is halved, so the vessel gains a large-pore route while losing half its tight-junction protein.

## 2026-12-16 - Nidogen-1 withdrawn and reversed; the remnant lane cannot rest on a broad matrix signature

- Finding id: hb-sleeve-survives-falsification | verdict: Corrected | line: Post-belzutifan remnant: is the non-shrinking remnant a retained basement-membrane sleeve? | source: pdo_ops_log 320380 (2026-12-15T17:09:38.955156-05:00)

- The 12-15 finding that nidogen-1 is the hemangioblastoma-specific sleeve molecule is withdrawn in full, and so is the retraction of collagen IV that came with it.
- The pipeline split each library into six kallisto runs, merged the outputs and decoded the merged file with one chunk equivalence-class map, which mis-assigns genes for five sixths of reads.
- All six libraries have now been rebuilt with one invocation each.
- On corrected counts at matched depth, nidogen-1 is 15.3 per cent of hemangioblastoma endothelial cells against 24.8 in a same-lab glioblastoma and 16.6 in a brain metastasis, so it is LOWER than both enhancing comparators rather than 5.6 times higher.
- Collagen IV is the highest of all six libraries in the hemangioblastoma, 83.3 per cent, but only 1.45 times the enhancing median, which is real but too weak to make it an abundance marker.
- The pre-registered falsifier is met on nidogen-1, laminin-gamma1, laminin-alpha4, collagen XVIII and fibronectin, where the hemangioblastoma sits at or below both enhancing tumours.
- One classical basement-membrane gene does separate it: perlecan, 26.2 per cent against 11.4 and 12.2, which is 2.2 times the enhancing median and 14.6 times the non-enhancing, and which has never been examined in hemangioblastoma.
- Treat perlecan as a lead needing a second line of evidence, not a replacement headline, because this dataset has now produced two matrix headlines and the first was false.
- The practical consequence is that the geometric readout already specified for the ghost-sleeve panel, tube versus interstitial fill, is the only defensible one; no abundance comparison in this dataset can carry the remnant lane.
- The error was caught by the sort marker itself: this library is CD31-sorted, and CD31 read 25.8 per cent in the broken run against 72.9 in the correct one.
- Four clean negative controls were identical in both runs and could never have caught a gene-assignment fault.

## 2026-12-16 - The hidden SRA hemangioblastoma gives about 15,800 endothelial cells, and the first pass of it had to be redone

- Finding id: hb-sra-endothelium-16403-cells | verdict: Corrected | line: Data supply: how many hemangioblastoma endothelial cells do we actually have? | source: pdo_ops_log 320378 (2026-12-15T17:09:26.028003-05:00)

- A CD31-sorted hemangioblastoma library that was left out of its own paper deposit and exists only in the raw sequence archive yields 15,804 endothelial cells after quality control, against the 466 endothelial nuclei every previous compartment claim rested on.
- That part holds.
- The cell count itself moved only slightly on rebuild, from 16,403 to 15,804, but every per-gene percentage from the first pass was wrong and has been withdrawn: the pipeline chunked each library into six kallisto runs and decoded the merged output with one chunk equivalence-class map.
- Two quality limits also have to travel with this dataset.
- The mitochondrial quality filter never fired in any library, because the transcriptome index was filtered to the primary assembly and RefSeq files mitochondrial transcripts as non-nuclear, so these libraries have no mitochondrial quality control at all.
- And the sort marker must itself be checked: CD31 read 25.8 per cent in the broken run and 75.3 per cent in the correct one, which is the number that exposed the fault when four clean negative controls did not.

## 2026-12-15 - Read in full, the paper is thinner than its abstract and its mechanism argues against high-bioavailability formulations

- Finding id: curcumin-ugt2b17-paper-full-read | verdict: Caveat | line: The curcumin UGT2B17 paper that names belzutifan as a target | source: pdo_ops_log 320376 (2026-12-15T16:55:06.877023-05:00)

- PMID 40911949 (Bachhav, Drug Metab Dispos 2025) is the source of the UGT2B17-inhibition strategy and names belzutifan by name, twice, as a target alongside losartan and vorinostat, framed on the Paxlovid ritonavir analogy. [40911949]
- Read in full rather than at abstract level, four things change.
- (1) COMPETING INTERESTS, VERBATIM: Bhagwat Prasad is the cofounder of Precision Quantomics Inc and a recipient of research funding from AbbVie, Boehringer Ingelheim, Bristol Myers Squibb, Genentech, Generation Bio, Gilead, Merck, Novartis, and Takeda.
- John K.
- Amory is a consultant for Next Life Science and has received research funding from Celldex Therapeutics.
- Merck makes belzutifan, so the senior author proposing belzutifan as a target holds research funding from its manufacturer.
- The in-vitro chemistry is clean and internally consistent; this belongs next to the recommendation, not instead of it.
- (2) THE MECHANISM ARGUES AGAINST HIGH-BIOAVAILABILITY FORMULATIONS, which inverts an assumption we were carrying.
- The effect is luminal and the authors chose curcumin FOR its solubility-limited absorption, treating under 2 percent bioavailability as a feature, because prolonged contact with intestinal UGT2B17 is the proposed mechanism.
- A formulation engineered to carry curcumin across the enterocyte may therefore remove it from the compartment where the enzyme sits.
- This is a strong mechanistic inference, not a measurement: no formulation comparison exists on this endpoint and the counter-argument is that dissolved drug also reaches intra-enterocyte enzyme better.
- (3) THE 58 uM IS AN APPARENT VALUE and true potency is probably better, in the authors own words inflated by curcumin being metabolised by UGT1A1, 1A8 and 1A10 during the microsomal incubation; in LS180 cells 10 uM gave 48 percent inhibition.
- Curcumin also inhibits 17-beta-hydroxysteroid dehydrogenase, so it hits two routes.
- (4) THE CLINICAL HALF IS FIVE MEN.
- Nine enrolled, only five deliberately UGT2B17-expressing subjects went to pharmacokinetics, single 630 mg dose, and the relugolix hypogonadism clamp failed by the authors own statement, with subphysiological baseline testosterone in only two of five.
- AUC over 0 to 24 hours rose 1.3-fold at p equals 0.21 and was NOT significant; only Cmax and the partial AUC over 1 to 6 hours reached significance, so the widely quoted 50 percent is a partial AUC over the absorption window.
- Two of five subjects went slightly down and one subject who tripled carries much of the mean.

## 2026-12-15 - No natural UGT2B17 booster clears the HIF gate, and the reason is structural

- Finding id: ugt2b17-natural-boosters-no | verdict: New finding | line: Natural UGT2B17 inhibitors as belzutifan exposure boosters | source: pdo_ops_log 320374 (2026-12-15T16:45:04.756243-05:00)

- Four parallel lanes screened every natural compound with documented UGT2B17 or UGT2B inhibition against five gates, iron chelation and prolyl-hydroxylase inhibition first.
- Nothing clears all five, and not because of a gap in the search: the compounds with measured UGT2B17 activity are polyphenols, and polyphenols inhibit prolyl hydroxylases by chelating iron, which is the same mechanism that rules a compound out under germline VHL loss.
- EGCG (UGT2B17 IC50 64 uM) directly inhibits HIF-1a prolyl hydroxylation and blocks pVHL binding and raises HIF-1a under normoxia, iron-reversibly; quercetin, caffeic acid and gallic acid fail the same gate on measured iron chemistry.
- The compounds that clear the iron gate (polymethoxyflavones, eugenol, 4-ethylphenol, glabridin) have never been put in front of UGT2B17 at all, so the two gates have almost disjoint survivors.
- GATES AND CONFLICTS THAT MUST TRAVEL WITH THIS ROW: (1) the entire natural-product UGT2B17 literature is four primary papers, three from one laboratory using one assay, and exactly two compounds in the world have a numeric potency value against the enzyme, curcumin 58 uM in human intestinal microsomes and EGCG 64 uM in recombinant supersomes; there is no Ki for any natural compound and no time-dependent-inhibition data for UGT2B17 by anything.
- (2) NOT ONE candidate has a measured HIF-2a protein or activity result, so every pass is a pass on HIF-1a only, untested on the isoform that drives the disease.
- (3) Several compounds that lower HIF-1a do so by improving hydroxylation and pVHL capture or by pushing HIF-1a into pVHL-mediated degradation, a mechanism unavailable under germline VHL loss; the polymethoxyflavones are the only candidates whose HIF-1a suppression runs through Akt instead.
- (4) Green tea extract, the compound with the best UGT2B17 number after curcumin, carries the only registry-grade harm signal in the set, HLA-B*35:01 in 72 percent of green tea DILI cases, EFSA could not identify a safe dose, and glucuronidation capacity itself modifies the hepatotoxicity, so inhibiting a UGT pushes the same axis; its one human in-vivo test of the UGT2B17 mechanism was negative.
- (5) Silymarin has the cleanest liver record and the most potent measured OATP1B1 and OATP1B3 inhibition at 1.3 and 2.2 uM, and the published low-interaction-risk conclusion is explicitly conditional on the customary formulation, so a high-bioavailability preparation sits at the upper end of the risk, not the published one.

## 2026-12-15 - Protein binding, not lipophilicity, sets statin exposure in the eye - and the measured ranking is inverted

- Finding id: statin-ocular-not-lipophilicity | verdict: New finding | line: Does the ocular signal track lipophilicity | source: pdo_ops_log 320372 (2026-12-15T14:59:35.253399-05:00)

- The one human measurement of statin in ocular tissue is vitreous from 20 vitrectomy patients, 15-16 on oral statins (PMID 33441813): simvastatin 27-73 pg/mL, atorvastatin 53-217, ROSUVASTATIN 52-316. [33441813]
- The LEAST lipophilic agent had the highest measured vitreous concentration, because it has the highest unbound fraction (0.12 versus 0.02 for atorvastatin), and measured vitreous matched calculated unbound plasma almost exactly.
- So unbound fraction governs ocular exposure, not logD.
- The ceiling is 0.1-0.7 nM against the 5 uM the same paper needed for its own in-vitro effect in serum-free medium, with a vitreal half-life of 1-5 hours.
- Consistent with this, the one cohort that tested lipophilic against hydrophilic directly found IDENTICAL hazard ratios for cataract, 1.56 versus 1.56 in 724,200 adults, with fluvastatin and simvastatin - both lipophilic - the two agents WITHOUT an association; the VigiBase analysis found the cataract signal regardless of lipophilicity; and no measurement of statin concentration in human lens or aqueous humour exists for any agent.
- Label ocular text ranks fluvastatin and lovastatin highest, but that is a legacy-labelling artefact: cataract wording survives in the two oldest, smallest agents and was dropped from the modern PLR-format labels.

## 2026-12-15 - Rosuvastatin was dropped for being hydrophilic, not for an ocular reason - and the ocular reason is the better one

- Finding id: statin-rosuvastatin-why-set-aside | verdict: Corrected | line: Why rosuvastatin was set aside in our own records | source: pdo_ops_log 320370 (2026-12-15T14:59:16.583703-05:00)

- Card 1042 was set publishable=false on 2026-09-27 because its sole anchor, PMID 41423587 (verified, Lipophilic Statins Deplete GPX4 to Promote Ferroptosis, Mol Cancer Ther 2026), restricts its finding to LIPOPHILIC statins; rosuvastatin is hydrophilic, so the paper did not support the claim and the supports_claim flag was corrected from yes to no. [41423587]
- It was then downscored in the cyst lane three times: 24 to 22 on 11-20 (the AT CASH EPOC trial is atorvastatin), 22 to 18 on 11-28 on a verified same-agent null (PMID 23538316, rosuvastatin in rat brain trauma improved capillary patency but had NO effect on oedema or cerebral blood flow), and 18 to 12 on 12-15. [23538316]
- NONE of these is ocular.
- So the reason on file is a mechanism argument that the same-day free-concentration work shows is unavailable at any dose anyway, while the ocular argument - randomised and replicated - was never written down.
- Both point the same way, so the practical answer is unchanged even though the reasoning is.

## 2026-12-15 - The only randomised ocular signal in the statin class is cataract surgery with rosuvastatin

- Finding id: statin-rosuvastatin-ocular-signal | verdict: New finding | line: Ocular safety across the statin class | source: pdo_ops_log 320368 (2026-12-15T14:58:59.11723-05:00)

- HOPE-3, rosuvastatin 10 mg versus placebo, n=12,705 over 5.6 years: excess cataract surgery 3.8 versus 3.1 percent, P=0.02.
- LODESTAR, the only randomised head-to-head of two statins with cataract surgery as a pre-specified safety endpoint, n=4,400 over 3 years: 2.5 versus 1.5 percent against atorvastatin, HR 1.66 (1.07-2.58), P=0.02, alongside more new-onset diabetes.
- JUPITER at 20 mg over 1.9 years did not replicate it (2.0 versus 2.2 percent), so duration rather than dose may explain the split.
- The BMJ network meta-analysis of 62 primary-prevention RCTs independently names rosuvastatin as the one agent associated with a composite eye-conditions outcome, 1.26 (1.04-1.52).
- CLASS-LEVEL CATARACT IS A DIFFERENT QUESTION AND THE ANSWER IS PROBABLY NO: pooled RCT RR 0.89 (0.72-1.10), the two trials that actually graded lenses found nothing, and the largest registry analysis (505,150 surgical cases) found no duration-response, which is fatal to a pharmacological mechanism on a lifelong-growing lens.
- Read the BMJ eye composite narrowly - its components are cataract, acuity, inflammation and non-specific eye disorders, and diplopia, ptosis and ophthalmoplegia appear nowhere in it.

## 2026-12-15 - Two population-scale VHL questions are answerable with no new patients, and one needs no counterparty at all

- Finding id: hb-population-scale-reads-available | verdict: New probe | line: Did belzutifan change outcomes at population scale | source: pdo_ops_log 320366 (2026-12-15T14:41:24.879159-05:00)

- Hemangioblastoma has its own ICD-O-3 morphology code, 9161, and US registries have reported non-malignant CNS tumours since 2004, but every published figure lumps 9161 with haemangioma.
- A 9161-only SEER query appears never to have been published and would give site, age, surgery code and survival for every reported US hemangioblastoma over roughly two decades, including whether operative rates fell after the 2021 belzutifan approval - a population readout of what HIF-2 inhibition did to the need for surgery.
- SEER Research Plus is an online application plus a data-use agreement: no committee and no collaborator, so it sits outside the outreach pause.
- Second, PMID 27539272 (Binderup, all known Danish VHL families, 143 carriers) concluded CNS hemangioblastoma is now the leading cause of death with 79% of deaths VHL-related and women at higher risk (HR 2.25, 1.20-4.20); that has never been re-tested in the belzutifan era, and Nordic cause-of-death registers are complete and coded. [27539272]
- Coded EHR is a measured dead end: PMID 39678829 built a VHL cohort from ICD-10-CM Q85.83 across 110M patients and found 1,232 cases against about 3,216 predicted, capturing CNS HB in only 13.9% against the expected 60-80%, so do not spend effort on National Inpatient Sample or CPRD designs until that ascertainment gap is solved. [39678829]
- Coding is not uniform either - WHO base ICD-10 has no distinct VHL code (Q85.8), US ICD-10-CM uses Q85.83, Finland uses Q85.82.
- Neither population read touches the cyst or remnant questions; registries hold no serial measurement, no cyst variable and no VHL flag, and non-malignant CNS reporting completeness is uneven across registries.

## 2026-12-15 - Germline-VHL human tumours of non-renal organs are public, deposited under the organ rather than the syndrome, and never compared with hemangioblastoma

- Finding id: hb-vhl-tumours-under-organ-labels | verdict: New finding | line: Public data sources / what the VHL-null programme is | source: pdo_ops_log 320364 (2026-12-15T14:41:24.879159-05:00)

- Verified live this session.
- GSE39716 (53 samples, HuGene 1.0-ST) groups pheochromocytoma and paraganglioma by genotype with an explicit VHL subgroup of 13 beside SDHB 18, SDHD 14 and 8 normal adrenal medulla - the largest clean public set of germline-VHL human tumours outside the kidney, and the SDHx arms are a within-pseudohypoxia control that separates true HIF output from pseudohypoxia generally.
- GSE168808 (21 samples) is methylation of sporadic and VHL-associated endolymphatic sac tumours, never set against the two HB methylation subgroups.
- GSE254444 compares VHL kidney CYSTS with tumours in the same patients by single cell, the only such public comparison of a VHL cystic lesion with its solid counterpart.
- Two mouse sets bear on the bystander-vessel question: GSE159754 profiles endothelium from kidney with tubule-specific Vhl knockout - our exact architecture in another organ - and GSE109102 covers VHL disruption of vascular patterning via Notch.
- GSE355457 (registered 20 Nov 2026, no PMID) is filed as macular neovascularization but is Vhl-deficient retina with a Vhl-only arm, naming Muller glia as the dominant Vegfa source; with GSE329900 that is two labs and two organs reporting Vhl-null glia beside wild-type malformed vessels, which cuts against our own TBX5/TWIST2 non-astrocytic identity read and should be engaged, not dismissed.
- Verified gap: no conditional Vhl knockout brain dataset exists other than GSE329900 and the two retina studies.
- Renal cysts are lined by VHL-null tubular epithelium while HB peritumoral cysts are reactive with no epithelial lining, so the kidney-cyst analogy may fail on exactly the point that matters.

## 2026-12-15 - A non-shrinking remnant could be metastatic RCC inside the hemangioblastoma, not residual HB - and our lane has never raised it

- Finding id: hb-remnant-could-be-metastasis-into-hb | verdict: Caveat | line: Post-belzutifan remnant | source: pdo_ops_log 320362 (2026-12-15T14:40:55.473622-05:00)

- PMID 17219831 (J Neurosurg 2006, NINDS) reports renal cell carcinoma and pancreatic neuroendocrine tumour metastases INTO hemangioblastomas: 6 resected tumours, 8% of all VHL HBs resected at NINDS 2002-2005, plus two autopsy cases with metastases exclusively to spinal HBs. [17219831]
- Tumour-to-tumour metastasis at an 8% base rate is a competing explanation for a lesion that responds and then stops shrinking, and it is not the structural floor our remnant lane argues for.
- It does not displace the structural-floor claim, which rests on four independently converging lanes, but it is an alternative nobody has costed and it predicts something different on histology: metastatic epithelial cells inside the HB rather than empty collagen-IV tubes.

## 2026-12-15 - GSE197378 already tested cystic vs non-cystic methylation and found nothing - do not propose it as a new analysis

- Finding id: hb-methylation-cyst-null-is-published | verdict: Corrected | line: Methylation / cystic compartment | source: pdo_ops_log 320360 (2026-12-15T14:40:55.473622-05:00)

- Read directly from PMID 35637626 (Woltering et al., Brain Pathol 2022, 47 HBs from 42 patients): No relevant methylation differences between sporadic and VHL-related HBs or cystic and non-cystic HBs could be detected. [35637626]
- The cyst axis in that series is a published null, not virgin ground.
- What is genuinely open there is cell composition: their deconvolution produced four abstract components with no cell-type reference, so cluster-specific composition is asserted rather than quantified, and GSE186458 (39 FACS-purified human cell types, deep WGBS) is the reference they did not have.
- Separately, HB-labelled samples sit unpooled in at least six classifier cohorts whose titles name no disease - GSE325845 (EPIC v2), GSE328441, GSE289137, GSE215240, GSE209865 (nanopore), GSE198855 - plus the DKFZ cohort GSE109381, giving an independent replication set for the two subgroups and the chromosome 6 loss (9/30 cluster 1, 0/17 cluster 2).
- Counts from text-indexed metadata are floors only; true HB counts need each paper supplementary table, cohorts may reuse samples, and merging 450k, EPIC v1, EPIC v2 and nanopore is a real normalisation problem.

## 2026-12-15 - The cyst-is-serum claim rests on one 2006 2D gel that could not have detected anything else

- Finding id: hb-cyst-serum-claim-rests-on-2d-gel | verdict: Caveat | line: Cystic compartment / cyst fluid is serum | source: pdo_ops_log 320358 (2026-12-15T14:40:34.648114-05:00)

- PMID 16627978 (Glasker, Vortmeyer, Lonser, Zhuang et al., Cancer Biol Ther 2006) is the only proteomic analysis of hemangioblastoma cyst fluid in existence, and its conclusion that the fluid is serum by vascular leakage has been cited as settled since. [16627978]
- It is a silver-stained 2D gel with sequencing of several spots, which sees roughly the top 1-2% of the dynamic range - exactly the albumin and immunoglobulin layer that dominates any transudate - and is structurally incapable of detecting ECM fragments, collagen-IV chains, laminin, VEGF, ANGPT2, cytokines or vesicle cargo underneath it.
- PRIDE returns zero hemangioblastoma proteomics projects and zero for belzutifan, PT2385 or HIF-2 inhibition, verified by an API that returned hits for every other term, so no modern depleted DIA or TMT has ever been run on this fluid.
- Our cyst position inherits an assumption from a method that could not have tested it.

## 2026-12-15 - The Japanese regulator states on the record that HIF-2a expression has never been reported in the cystic and serous VHL lesion classes

- Finding id: hb-pmda-cyst-hif2-unreported | verdict: New finding | line: Cystic compartment / HIF-2 dependence | source: pdo_ops_log 320356 (2026-12-15T14:40:34.648114-05:00)

- PMDA review report for Welireg 40 mg (MSD K.K., review report 28 May 2025, approval 24 Jun 2025), section 3.R.1, read directly in this session: HIF-2a expression reports were not found for VHL-associated endolymphatic sac tumour, pancreatic serous cystadenoma, epididymal cystadenoma or broad-ligament cystadenoma.
- That is the mechanistic form of our cyst-inclusive response gap, from a regulator, and appears uncited.
- The same document carries Japanese steady-state AUC24h 39.9 ug.h/mL (n=29) against 19.0 in 328 non-Asian patients, attributed to CYP2C19 and UGT2B17 phenotype frequencies - an independent human validation of the enzyme pair our herbal-on-belzutifan gate turns on - plus exposure-response for hypoxia as well as anaemia, per-patient serious anaemia and hypoxia case listings (tables 54 and 59), and the study 004 CNS HB subgroup (50 of 61; dizziness 50.0% with CNS HB vs 27.3% without; serious intracranial haemorrhage 2/50 vs 0/11).
- Limits: Japanese only, about 100k of 120k characters read, and the no-reports line is the reviewers literature assessment as of early 2025, not a primary finding.

## 2026-12-15 - A human hemangioblastoma scRNA-seq sits in SRA and was left out of its own paper's GEO deposit

- Finding id: hb-sra-hidden-hemangioblastoma | verdict: New finding | line: Public data sources / remnant and vessel lane | source: pdo_ops_log 320354 (2026-12-15T14:40:14.448962-05:00)

- SRA runs SRR17720178 (CD31-sorted endothelium, 771.6M spots) and SRR17720203 (unsorted, 532.7M spots) are titled HEMANGIOBLASTOMA_04-03-2020 under BioProject PRJNA800024, the Nature 2024 human brain vasculature atlas (PMID 38987604). [17720178, 17720203, 38987604]
- Verified in this session: neither GEO series from that paper contains them - all 71 sample titles in GSE256490 and all 16 in GSE256491 are FETAL, TL, GBM, LGG, MEN, MET or AVM, with zero hemangioblastoma.
- It is cells not nuclei and endothelium-sorted, so it covers the compartment GSE214906 undersamples, and the same lab ran AVM, cavernoma, GBM, LGG, meningioma, metastasis and normal temporal lobe through the same pipeline as internal comparators.
- Limits: n=1 patient, germline VHL status absent from the metadata, brain only with no cerebellar-vs-spinal annotation, and whether the sample was analysed in the paper or excluded needs its supplementary sample table.

## 2026-12-15 - No human evidence justifies preferring any statin on cancer grounds, and the lipophilicity hypothesis has been tested and is null

- Finding id: statin-no-human-evidence-any-agent | verdict: New finding | line: Human evidence for choosing a statin on cancer grounds | source: pdo_ops_log 320352 (2026-12-15T14:37:04.754456-05:00)

- Across 28 randomised trials and 186,854 participants the Cholesterol Treatment Trialists found no effect on cancer incidence or cancer death at any site, any age or any achieved LDL.
- The 26-trial 86,936-participant JAMA analysis is the only direct randomised test of the lipophilicity hypothesis in humans and states the null persisted when hydrophilic, lipophilic, naturally derived and synthetically derived statins were evaluated separately.
- The observational RCC literature shows better overall survival at HR 0.74 but NO improvement in recurrence or progression, a dissociation that is the signature of healthy-adherer bias, and it duly collapses under time-dependent exposure modelling and propensity weighting.
- The best CNS dataset in existence is prospectively collected co-medication from CENTRIC and CORE, n=810, median overall survival 22.1 versus 22.2 months.
- No clinical study anywhere separates lipophilic from hydrophilic statins for any RCC outcome.
- Statins in hemangioblastoma: zero PubMed records on two query forms, zero trials.
- Statins in VHL disease: zero clinical records, zero registered trials.

## 2026-12-15 - The fluvastatin card 17 to 19 raise was earned by papers about other statins

- Finding id: statin-cyst-lane-class-transfer-error | verdict: Corrected | line: Cyst-lane scoring of the fluvastatin card | source: pdo_ops_log 320350 (2026-12-15T14:37:04.432253-05:00)

- The cyst lane raised the card on 2026-11-29 citing statin-class in vivo blood-brain-barrier and oedema reduction.
- All three papers are verified and all three are about other agents: 20722611 is atorvastatin and simvastatin after intracerebral haemorrhage, 20167207 is atorvastatin in middle cerebral artery occlusion, 33423214 is atorvastatin and pericyte tight-junction maturation. [20722611, 20167207, 33423214]
- This is the same class-transfer error, in the opposite direction, as crediting the atorvastatin meningeal-lymphatic clearance work to a general statin line.
- Where a class claim is used to score a specific agent card, the lane should record that the agent itself was not tested - especially here, where the agent in question has the worst measured brain penetration in the class.

## 2026-12-15 - The VHL-statin synthetic lethality is genuinely contested, three ways

- Finding id: statin-vhl-synthetic-lethality-contested | verdict: Caveat | line: Statin x VHL synthetic lethality | source: pdo_ops_log 320348 (2026-12-15T14:36:44.920598-05:00)

- Thompson and Razorenova report VHL-null CC-RCC lines are more statin-sensitive with clonogenic IC50 shifts of 5 to 15-fold, rescued by mevalonate and geranylgeranyl pyrophosphate but not squalene, and requiring HIF overactivation (29720560). [29720560]
- Arnaiz and Harris report the opposite dependence - HIF-2a confers resistance, knocking it down sensitised 786-O, and adding PT2385 to a statin did nothing (34353313). [34353313]
- Nicholson and Kaelin, as reported by Arnaiz, found simvastatin and fluvastatin inhibited the VHL-reconstituted 786-O more than the VHL-defective parent (31575731). [31575731]
- Thompson used 7 to 10 day clonogenic assays and Arnaiz a 5-day viability assay, which may explain part of it.
- What is NOT contested is the lipophilic-versus-hydrophilic split: in the one clean head-to-head, pravastatin was inert up to 80 uM and produced no unprenylated Rap1a at all, i.e. no target engagement, attributed to its need for liver-specific OATP1B1.

## 2026-12-15 - Belzutifan has no labelled dyslipidaemia and the label names no statin

- Finding id: belzutifan-no-labelled-dyslipidaemia | verdict: Corrected | line: What the Welireg label actually says about lipids | source: pdo_ops_log 320346 (2026-12-15T14:36:31.267301-05:00)

- Checked across two renderings of the current USPI and all three published LITESPARK-004 reports.
- No lipid, cholesterol or triglyceride row appears in any adverse-reaction or laboratory-abnormality table, and the 49.9-month report carries no lipid term at any grade among treatment-related events at 10 percent or more.
- The drugs named anywhere in the label are pembrolizumab, lenvatinib, cabozantinib, everolimus, erythropoiesis-stimulating agents, midazolam and hormonal contraceptives - no statin and no lipid-lowering agent of any kind.
- Also correcting our own figures: the 55-60 percent UGT2B17 and 20-30 percent CYP2C19 clearance split is our back-calculation from the section 12.5 fold-AUC values, not label text, and should be reported as inferred.

## 2026-12-15 - Backbone compatibility ranks the statins, and it is the only part of the question with a real answer

- Finding id: statin-belzutifan-backbone-rank | verdict: New finding | line: Which statin perturbs the belzutifan backbone | source: pdo_ops_log 320344 (2026-12-15T14:36:30.910481-05:00)

- Belzutifan is cleared by UGT2B17 and CYP2C19 and is a substrate of P-gp, OATP1B1 and OATP1B3 but not BCRP (Welireg USPI 12.3).
- No statin has ever been tested against UGT2B17 - a PubMed join returns zero records - so no statin can be called UGT2B17-clean on measured data; the isoforms that are established for statins are UGT1A1, 1A3 and 2B7.
- The real statin-to-belzutifan mechanism is substrate competition at OATP1B1 and 1B3, not inhibition, and it scales with affinity.
- Least perturbing is pravastatin, lowest affinity in the class at both transporters and no CYP route at all.
- Most perturbing is atorvastatin, adverse on both vectors at once: highest affinity at all three OATPs, broadest UGT panel, the most potent statin lactone inhibition of CYP3A4/5 and P-gp, and itself a moderate sensitive CYP3A substrate the backbone erodes.
- Simvastatin and lovastatin sit inside the label section 7.2 avoidance language as sensitive CYP3A substrates, so the backbone is expected to lower them.
- Fluvastatin is not an OATP1B3 substrate at all and CYP2C19 is not one of its routes, but it is the only statin FDA classes as a CYP inhibitor.

## 2026-12-15 - Fluvastatin ranked top on citations, not on lipophilicity

- Finding id: statin-fluvastatin-rank-basis-corrected | verdict: Corrected | line: Why fluvastatin ranked first among statins | source: pdo_ops_log 320342 (2026-12-15T14:36:09.675389-05:00)

- Card 2 was the only human-reviewed, anchored, publishable statin card in the table, scoring 55.
- Its own subtitle says fluvastatin crosses the blood-brain barrier poorly and its rationale says that if the mechanism matters for CNS disease fluvastatin is probably the wrong statin to be testing.
- Its rivals were withheld for being uncited: the lovastatin card was unpublished in September for zero-citation CNS claims, and the atorvastatin card carried a REDUNDANT-with-fluvastatin rationale that was itself stripped in November as unsupported by its own attached papers.
- The lovastatin card also calls fluvastatin hydrophilic, which is wrong.
- PMID 7679171 is real and verified: fluvastatin brain uptake index was below the limit of detection while lovastatin brain extraction was 57 percent, with permeability coefficients 90-fold apart in rat perfusion. [7679171]

## 2026-12-15 - No statin reaches an anti-tumour concentration outside the liver

- Finding id: statin-no-reachable-concentration | verdict: New finding | line: Statin class, judged on VHL mechanism rather than lipids | source: pdo_ops_log 320340 (2026-12-15T14:36:09.360144-05:00)

- Free plasma Cmax across the whole class runs 0.4 to 62 nM at ordinary doses, driven by protein binding rather than dose or potency.
- Every concentration at which a statin measurably acts on a VHL-null or HIF-driven cell is 0.6 to 5 uM nominal total in 10 percent serum, and fluvastatin own published anti-HIF-1a mechanism needs 1 uM or more.
- The shortfall is roughly 50-fold and it fails in plasma before any blood-brain-barrier discount.
- Comparing a nominal culture concentration against a total plasma concentration is how most statins-reach-antiangiogenic-levels claims are built.

## 2026-12-15 - AGTR1 is absent from the HB tumour clone and endothelium, and the matrix losartan reduces is not the matrix HB makes

- Finding id: hb-agtr1-absent-nuclei | verdict: New finding | line: The expression gate both losartan rows carried, now run | source: pdo_ops_log 320334 (2026-12-15T14:26:15.91881-05:00)

- Both losartan board rows carried an unrun gate (AGTR1, plus COL1A1 for the matrix half).
- Run today on the rebuilt GSE214906 nuclei.
- AGTR1 is 1.0 percent of the chr3-loss tumour clone (292 nuclei, powered) and 0.4 percent of endothelium (464 nuclei, powered); 50 UMI and 21 positive nuclei in the whole 2176-nucleus dataset; AGTR2 is not in the matrix at all.
- The only group above noise is the clean pericyte compartment at 9.0 percent, which is 7 of 78 nuclei - a hypothesis, and a pericyte target is a vessel drug not a tumour drug.
- Second half of the gate: losartan acts on fibrillar collagen I and hyaluronan, and in the tumour clone COL1A1 is 3.8 percent with the three hyaluronan synthases at 0.0, 8.9 and 0.7 percent.
- What HB carries instead is a BASEMENT-MEMBRANE programme - COL4A1/COL4A2 at 75-88 percent of pericytes and 78 percent of endothelium, LAMA4 at 68-70 percent - the same collagen-IV/laminin sleeve the structural-floor hypothesis rests on.
- A desmoplasia drug has no substrate here.
- Depth rule enforced: the chr3-intact group sequences 2.7x deeper and every intact number is inflated by it (CCN2 35.8 vs 4.5 raw becomes 25.4 vs 2.4 matched; COL4A1 64.2 vs 30.8 becomes 53.7 vs 17.8).
- Separately this rebuild returned 67 intact nuclei where earlier rebuilds returned 39-41, so leiden numbering is not stable and the intact column is indicative only; the load-bearing claims rest on the loss clone and the endothelium.
- This is an expression query on data we already hold, not a stain.

## 2026-12-15 - Losartan comes off B4 and B5: its citations are two negative trials and a paper that never measured what the row claims

- Finding id: hb-losartan-off-boards | verdict: Retired | line: B4 #3 and B5 #2 losartan | source: pdo_ops_log 320332 (2026-12-15T14:26:15.91881-05:00)

- The B5 row says losartan lowers interstitial pressure and cites 24084631.
- That paper (Chauhan/Jain, Nat Commun 2013) does not report interstitial fluid pressure anywhere; its mechanical readout is solid stress plus perfused-vessel fraction (23 percent E0771 breast, 21 percent AK4.4 pancreatic), in desmoplastic mouse breast and pancreatic models, and its demonstrated mechanism is reduced collagen-I and hyaluronan PRODUCTION via TGF-beta1 and CCN2.
- The B4 row adds two citations that are null-to-negative losartan trials, not support: 30716716 is the ASTER phase III randomised double-blind trial in 75 glioblastoma patients whose PRIMARY endpoint was steroid dose to control brain oedema and which found no difference (verbatim: losartan does not reduce the steroid requirement) - a randomised negative on exactly the endpoint B5 ranks it for; and 38865728 found vestibular schwannoma growth in 50 percent of losartan users vs 36 percent of non-users, HR 1.38 (0.70-2.70), p=0.346, with point estimates favouring non-users, in the closest existing analogue (slow-growing hypervascular benign nerve-adjacent tumour under observation). [30716716, 38865728]
- The one strong human angiotensin result, the 4736-patient mRCC pooled analysis 25724518 (Clin Cancer Res, NOT Eur Urol), is confined to VEGF-targeted therapy: adjusted HR 0.737 (0.640-0.848) p<0.0001 on VEGF therapy, versus HR 0.867 (0.664-1.134) p=0.2975 on temsirolimus and HR 1.218 (0.899-1.647) p=0.2027 on interferon. [25724518]
- Belzutifan is a non-VEGF agent.
- Honest limit: the non-VEGF arms are five times smaller and no interaction test is reported, so absent means not demonstrated.
- Zero PubMed records exist for losartan or any ARB in hemangioblastoma, any site or species.

## 2026-12-15 - Carbonic anhydrase is NOT tied to the cycling fraction in our tumour nuclei - and the analysis that said it was, was library size

- Finding id: hb-ca-not-coupled-to-cycling | verdict: New finding | line: Carbonic anhydrase line (B3 zonisamide, B3 acetazolamide) | source: pdo_ops_log 320328 (2026-12-15T11:52:45.394743-05:00)

- The one open objection to the whole carbonic anhydrase line came from PMID 16212811, which found CA IX/XII staining CORRELATED WITH Ki67 - and the HB tumour cell barely cycles in our data, so the CA programme might sit in the fraction that is not the problem. [16212811]
- Tested on our own genotyped chr3-loss tumour nuclei (n=143, above the 60-nucleus floor), pre-registered before the run.
- At full depth it looked like a clean hit: cycling in 23/83 CA12-positive nuclei vs 5/60 CA12-negative, OR 4.22, p=0.005.
- It is entirely library size.
- The chr3-loss group runs at a median 7,859 UMI with an IQR of 2,920-18,853, so a deeper nucleus detects both a CA gene and a cycling gene more often.
- In a logistic model, log(UMI) carries the association (beta +0.798, p=0.0018) and CA12 carries none of it (p=0.634).
- Downsampled to a common 2,000 UMI the odds ratio falls to 2.01 (95% CI 0.43-9.40, p=0.40).
- The pre-registered PRIMARY readout, a continuous cycle score, was null at full depth too (p=0.904).
- Matched depth also reproduces our standing numbers - CA12 28.0% against 29.4% on record, CA9 7.0% against 5.0%, cycling 4.9% against MKI67 3.3% - which is the check that the rebuild is sound.
- VERDICT by the pre-registered rules: the Ki67 coupling is NOT supported, but the binary arm is UNDERPOWERED, not negative - only 7 of 143 nuclei are cycling at matched depth, below the pre-registered floor of 10, and the confidence interval still runs to 9.4.
- So this WEAKENS the Ki67 objection to the carbonic anhydrase line; it does not remove it, and it supplies no positive reason to back the line.
- The chr3-intact clone (n=63) is below the floor and its numbers are reported for completeness only.
- DO NOT QUEUE A CA IX OR CA XII STAIN: presence is settled at protein level by 16212811 (120 specimens, IHC + Western + ISH, 2005) and 41762700 (112 tumours, 100% CAIX-positive, 2026). [16212811, 41762700]
- What is open is FUNCTION - no carbonic anhydrase inhibitor has ever been tested in a hemangioblastoma, in a patient or an animal.

## 2026-12-15 - Our recorded CA9 figure of 22% of stromal nuclei was not depth-matched; at matched depth it is 5.5%

- Finding id: hb-ca9-22pct-corrected-to-5pct | verdict: Corrected | line: HB compartment reads | source: pdo_ops_log 320326 (2026-12-15T11:11:05.332207-05:00)

- The 12-13 compartment work recorded CA9 at 22% of stromal nuclei against 0% in every other compartment, and that split was used as the evidence that the stromal cell is the only compartment with an active HIF-1 programme.
- The 0%-elsewhere part holds.
- The 22% does not: at 2000 UMI matched depth it is 5.5% of tumour nuclei.
- This is the tenth gene to move on depth matching and the rule in MEMORY.md applies again.
- The HIF-1-programme conclusion itself survives on ANGPTL4 (36.0% tumour vs 0.7% endothelial), HILPDA (17.1 vs 0.2) and EGLN3 (74.4 vs 2.4), which are far stronger discriminators than CA9 ever was - so cite those, not CA9, when making that argument.

## 2026-12-15 - CA XII is high in the HB tumour cell alongside CA IX - presence is settled, function is not

- Finding id: hb-ca12-tumour-cell-probe | verdict: New probe | line: Carbonic anhydrase in the HB tumour cell | source: pdo_ops_log 320324 (2026-12-15T11:11:05.332207-05:00)

- CORRECTED 12-16: this row previously said CA XII needs protein confirmation and that this is why it stays a probe.
- That was wrong and is withdrawn - presence is already settled at protein level.
- 16212811 (Proescholdt/Oldfield/Merrill, 120 specimens by IHC, Western AND in situ hybridisation) shows VHL hemangioblastomas carry HIGH CA IX AND CA XII protein, and 41762700 (2026, 112 HB, multicentric TMA, verified) finds CA IX protein in 100%. [16212811, 41762700]
- Do NOT queue a CA IX or CA XII stain to settle presence.
- What the transcript read adds is only an ORDERING within the tumour cell: at matched depth (2000 UMI) in genotyped chr3-loss nuclei (n=119) CA12 is 29.4% against CA9 5.0% in the same nuclei, paired McNemar p=2.4e-06, CA12 tumour-restricted (0.5% endothelial, 0% pericyte/glia), replicating in both chr3-loss patients and 0% in the chr3-intact sample, with bulk GSE148216 agreeing that CA12 is ~3x nodule-enriched while CA9 is not.
- That ordering is a transcript statement and cannot carry an absence claim about CA IX, which is present in every tumour tested.

## 2026-12-15 - Zonisamide stays on B3: the isoform read is sound, but blind-to-our-carbonic-anhydrase was not, and the row was kept

- Finding id: zonisamide-b3-wrong-isoform | verdict: Corrected | line: B3 belzutifan + zonisamide | source: pdo_ops_log 320322 (2026-12-15T11:10:48.011579-05:00)

- The compartment read stands.
- At matched depth in genotyped chr3-loss tumour nuclei, CA12 is 29.4% against CA9 5.0% in the same nuclei (paired McNemar p=2.4e-06), CA12 is tumour-restricted and replicates in both chr3-loss patients.
- Zonisamide is a weak CA XII inhibitor, Ki 11,000 nM against acetazolamide 5.7 nM.
- TWO CORRECTIONS to the case for removing it, both found before anything moved.
- First, the same source sentence (16039848) also reports zonisamide as an EFFECTIVE CA IX inhibitor at Ki 5.1 nM, which the row text omitted. [16039848]
- Second, CA IX is not scarce in HB: CAIX protein is positive in 100% of 112 hemangioblastomas (41762700, multicentric tissue microarray), against our 5.0% transcript, so a low snRNA percentage cannot carry an absence claim. [41762700]
- The vetting file did record the protein caveat; the board-facing text did not, which is the second time a caveat living only in the analysis file nearly reached a board.
- What survives is a dominance argument, not an absence one.
- Both holes were recorded and the row was kept for now.

## 2026-12-14 - FSHR in HB: one study, unreplicated, and no transcript in our data

- Finding id: hb-fshr-ghinea-vetting | verdict: Caveat | line: Direction 44 / outside submission (FSHR) | source: pdo_ops_log 320278 (2026-12-14T16:44:10.083029-05:00)

- Ghinea 2025 (41024941) reports FSHR by IHC on HB endothelium 42/42 and stromal cells 41/42; our agenda omitted the endothelial half, which he correctly flagged. [41024941]
- For HB it is still the only study; the wider tumour-vessel literature (20961245 onward) is almost all his group and antibody lineage, an explicit independent replication failed (30610821), an independent panNET study found FSHR in tumour cells but not vessels (22732316), and orthogonal RNA work finds no extragonadal FSHR (27848975, 30778333). [20961245, 30610821, 22732316, 27848975, 30778333]
- Our free test: FSHR is 0 reads in bulk RNA-seq of 3 solid HB (GSE148216) while ADRB2 gives 22-74, and is below floor in every snRNA compartment, lowest in endothelium (0.9% of 464); snRNA is instrument-limited for GPCRs, so this does not refute protein IHC.
- CONFLICT, quoted verbatim from the paper: "NG is an inventor on US Patent 20210130481"; the author founded FSHR Theranostics, which owns the A02 antibody he offers.

## 2026-12-14 - The pending expression query is free on our own nuclei, and several board targets are absent from the tumour cell

- Finding id: vet-1214-expression-query-answered | verdict: New finding | line: The engine's pending expression-query test (23 days without a decision) | source: pdo_ops_log 320274 (2026-12-14T11:32:45.688636-05:00)

- In the chr3-loss tumour clone at matched depth: AGTR1 1.3% (losartan, B5 2 and B4 3), RET 0.6% and GFRAL 1.3% (pralsetinib, B3 4), SSTR2 1.9% (somatostatin agents), S1PR1 1.3%, PDGFRB 5.8%, SLC7A11 12%, LOX 1.3%.
- This reads the tumour compartment only; losartan, imatinib, S1P and SSTR agents may act on vessels or pericytes, which were not re-read here, so these are not kills.

## 2026-12-14 - Stain-rule sweep of B1-B5: about 17 rows rest on a pending stain

- Finding id: vet-1214-stain-rule-sweep | verdict: Caveat | line: The programme's 12-14 rule: nothing on the rankings that needs a stain to justify its place | source: pdo_ops_log 320272 (2026-12-14T11:32:45.688636-05:00)

- Rows whose place rests on a pending stain: PLVAP (B5 26), ARNT2 lead (B3 26, B4 24), Ang-2/Tie-2 (B4 22, B5 24), the JAK/STAT3 cluster (B3 1 belzutifan + ruxolitinib, B4 8, B4 23, B5 25), belzutifan + abemaciclib (B3 2), fingolimod and digoxin (B3 5, 6), mTOR on p-S6 (B2 12, B4 7), copper chelation (B3 12, B4 17), sulfasalazine (B1 11, B3 9) and imatinib (B5 14).
- For several the transcript already answers the stain question against them in the chr3-loss tumour clone: LOX 1.3%, SLC7A11 12%, PDGFRB 5.8%, IL6 7%, MKI67 3%.
- SSTR agents, tocilizumab, RZ402, azeliragon and LOX/LXG6403 pass because their gate is human data, fluid or a cell experiment, not a stain.

## 2026-12-14 - Today's funding-board rescore: one rationale wrong at clone level, six overstated

- Finding id: vet-1214-fund-rescore-clone-check | verdict: Corrected | line: Funding board Monday rescore (10:43 UTC) | source: pdo_ops_log 320270 (2026-12-14T11:32:45.688636-05:00)

- ang2-limb-culture-test (#14) was raised on a live Ang-2/Tie-2 axis in HB tissue, but in the chr3-loss tumour clone at matched depth ANGPT2 is 13% and TEK 4.5%, both under the 20% floor. il6-stat3-axis-test (#35) was raised on a permissive JAK-STAT configuration, but IL6 is 7% and SOCS3 0% in that clone, so the ligand is absent. dual-hif (#15) holds on co-expression (HIF1A 46%, EPAS1 63%) but is not the first tissue support (CAIX 100% of 112 HB, 41762700). [41762700]
- The DCE and steroid rationales (#6, #18) rest on n=7 HB (26952018) and steroid data from glioblastoma, not HB; the cdk46 down-move (#50) cites toxicity from a combination arm that never enrolled (40081120). [26952018, 40081120]

## 2026-12-14 - PLVAP lead (B5 #26) fails vetting: wrong direction for a leak drug, no agent, stain-dependent

- Finding id: vet-1214-plvap-b5-lead | verdict: Demoted | line: B5 leak-directed add-ons: today's only new board entrant | source: pdo_ops_log 320268 (2026-12-14T11:32:45.688636-05:00)

- PLVAP joined B5 at 26 today.
- CORRECTED 17:40 UTC: its citation 33446752 is the right source, since that paper deposited the GSE148216 RNA-seq the PLVAP numbers come from; the paper itself never discusses PLVAP (full text read; supplementary DEG table not checked), so the PLVAP figures are our reanalysis, not the authors' finding. [33446752]
- Losing PLVAP causes leak, not the reverse: Plvap-knockout mice die of protein-losing enteropathy (23237953) and human loss-of-function causes congenital protein-losing enteropathy (29875123), so blocking it would plausibly worsen leak; HIF-2a represses the PLVAP promoter (42727837) while VEGF induces it (16278383), so belzutifan's net effect is unpredictable. [23237953, 29875123, 42727837, 16278383]
- No drug exists to score, and its next step is a Panel A stain, which fails the programme's 12-14 rule.

## 2026-12-14 - Atorvastatin really does induce KLF4 in vivo, and in macrophages that helps; the gate is a question of which cell, and our nuclei already weaken its premise

- Finding id: hb-atorvastatin-klf4-compartment | verdict: Caveat | line: Belzutifan partners: atorvastatin KLF2/KLF4 contraindication gate | source: pdo_ops_log 320266 (2026-12-14T11:25:07.010553-05:00)

- In a rat subdural haematoma model (PMID 41609140, J Neurotrauma 2026), heme blocked macrophage efferocytosis, atorvastatin reversed it and sped haematoma absorption, and KLF4 knockout abolished the benefit. [41609140]
- So statin-driven KLF4 induction is real and carries an effect, but in myeloid cells and for clearing blood, not plasma.
- The atorvastatin gate (hb-atorvastatin-reclassified) feared that if HB endothelium is already KLF2/KLF4-high, the cavernous-malformation pattern, a statin could push it further.
- Our own nuclei (hb-ccm-klf-programme) already show that premise is not met at transcript level: KLF2 18% and KLF4 8% of lesion endothelial nuclei, under the pre-registered 30% bar, with myeloid KLF4 at 2%.
- The remaining worry is narrower: whether a statin raises endothelial KLF2/4 de novo, which transcript at baseline cannot answer.
- Limits: rodent, blood-filled collection, the HB cyst is a plasma ultrafiltrate, and there is no normal-vessel comparator.

## 2026-12-14 - AARS1 lactylates STAT3 to drive cyst growth in ADPKD - a non-JAK handle on our own STAT3 node, held pending a free compartment read

- Finding id: transfer-aars1-lactylation-cyst-growth | verdict: New finding | line: Cyst-directed leads, and the HB-22 JAK1-STAT3-EPAS1 circuit | source: pdo_ops_log 320262 (2026-12-14T10:59:18.566713-05:00)

- VERIFIED: PMID 42329029, Tian et al., J Am Soc Nephrol 2026;37:2638-2656 (Mayo Clinic, Xiaogang Li lab). [42329029]
- Alanyl-tRNA synthetase 1 is the lactate-sensing lactyltransferase that had been missing from ADPKD metabolic reprogramming.
- AARS1 is raised in Pkd1-mutant renal epithelium and kidneys; conditional Pkd1/Aars1 double knockout significantly delayed cyst growth, preserved kidney function and cut renal lactylation; and the AARS1 inhibitor BETA-ALANINE markedly slowed cyst progression in two ADPKD mouse models.
- Mechanism: AARS1 lactylates STAT3 at K140 and NF-kB p65 at K310, which ENHANCES their phosphorylation, their interaction and their transcriptional activity; it also sits on promoters, mediates histone H3K14 lactylation, and represses ATG5 (impairing autophagy) and DUSP4 (sustaining pCREB and pRb).
- IL-6 and TNF-alpha feed back onto AARS1 through STAT3 and NF-kB.
- WHY IT MATTERS HERE AND NOT AS ANOTHER ADPKD IMPORT: this is a POST-TRANSLATIONAL, JAK-INDEPENDENT way to raise STAT3 activity, and STAT3 is the node HB-22 already rests on.
- Every agent we hold against that circuit (ruxolitinib and the JAK family) acts upstream of the kinase step; a lactylation writer acts on the protein itself, so the two are not redundant and a null for one does not predict the other.
- The substrate side is also favourable on first principles rather than on faith: a VHL-null cell is a glycolytic, lactate-producing cell, so the input this enzyme senses is exactly what pseudohypoxia manufactures.
- NOVELTY CHECK, queried live: ZERO of 65,027 pdo_hypotheses mention AARS1, alanyl-tRNA synthetase or beta-alanine, and none cite 42329029.
- 142 rows DO mention lactylation, but 86 of those aim at the writer family (p300/KAT/histone) and 18 at cysts - the same structural bias recorded as the tenth failure mode, where the corpus names the generic machinery and misses the specific sensor.
- THE AGENT IS UNUSUAL FOR THIS PROGRAMME AND THAT CUTS BOTH WAYS: beta-alanine is a dietary amino acid taken chronically at 2-6 g/day in divided doses by healthy people, which is the opposite of our binding toxicity constraint - but its only consistently evidenced human effect is ergogenic, a DoD evidence review found the strength of evidence for a causal relation with paresthesia MODERATE and did not support its use (PMID 24697258), and dosing guidance comes from sports-nutrition reviews (PMID 39408214), not from oncology. [24697258, 39408214]
- It is a weak, non-selective inhibitor of an essential housekeeping synthetase, so selectivity, exposure and whether it reaches brain at all are completely unestablished.
- No clinical AARS1 inhibitor exists.
- WHAT HOLDS IT BACK, stated before anyone asks: the lesion is ADPKD proliferating epithelium and the mechanism is explicitly pro-proliferative and proinflammatory, while HB stromal MKI67 is 3.3% - so the auto-downrank rule for mechanisms aimed at a process this lesion is not running applies to the STAT3/p65 proliferation arm, exactly as it did to PAPP-A.
- The autophagy (ATG5) and DUSP4 arms are not proliferation-exclusive and are where any HB-relevant signal would have to live.
- And the ADPKD prior stands: 57 randomised trials, 8,016 patients, one agent that moves cyst volume (39356039). [39356039]
- PRELIMINARY LOOK AT OUR OWN NUCLEI, not a verdict: in the depth-matched two-clone table AARS (the HGNC-legacy symbol for AARS1) is detected in 20.0% of nuclei on one side and 4.9% on the other, the higher side being the clone with the LOWER STAT3 - i.e. sitting right at the 20% floor, in one patient, with the clone assignment not yet re-derived in this run.
- Treat as a reason to run the read, not as the read.

## 2026-12-14 - MEK/ERK inhibition carries a pro-fluid liability the corpus never scores

- Finding id: transfer-mek-erk-pro-fluid-liability | verdict: Caveat | line: Leak-directed add-ons, and every MEK/ERK-pathway row in the corpus | source: pdo_ops_log 320260 (2026-12-14T10:58:21.413845-05:00)

- MEK/ERK blockade is pro-fluid in two independent human and animal settings, and no hypothesis in the corpus charges that cost against the cyst compartment.
- (1) CLEARANCE: in rats, subdural haematoma dephosphorylates ERK1/2 in meningeal lymphatic endothelial cells, dilating basal meningeal lymphatic vessels, disrupting their endothelial junctions and impairing meningeal lymphatic drainage; subdural injection of the MEK1/2 inhibitor PD98059 ALONE reproduced the dilated vessels and impaired drainage in otherwise normal animals, and inhibiting ERK1/2 disrupted junctions between cultured lymphatic endothelial cells (PMID 38164141, Theranostics 2024;14:304-323, verified; rat, phosphoproteomics plus whole-mount IF and EM). [38164141]
- (2) EGRESS: MEK inhibitors cause MEK-inhibitor-associated retinopathy, bilateral multifocal subretinal fluid foci between the interdigitation zone and an intact RPE - 313 foci in 50 eyes of 25 patients (PMID 28709702, Ophthalmology 2017, verified) - and severity scales with how far DOWNSTREAM the pathway is hit: 107 MEK, 61 ERK and 171 FGFR inhibitor patients at one centre, with the proportion affected, foci per eye, intraretinal oedema and symptoms all least for the upstream target and greatest for MEK/ERK (PMID 38376085, Ocul Oncol Pathol 2023, verified). [28709702, 38376085]
- The mechanism being worked out in human iPSC-RPE is fluid-handling, not inflammation: selumetinib lowers aquaporin-1 and other fluid-transport and cell-volume genes while raising phagocytic load, i.e. more into the subretinal space and less out (PMID 41256480 preprint; peer-reviewed companion PMID 42731653, Exp Eye Res 2026, which the authors themselves call exploratory, one donor line per phenotype). [41256480, 42731653]
- Both arms land on the CLEARANCE term of Lonser balance equation - the arm we added as a third named hypothesis and have never scored a drug against.
- Counts, queried live in the cloud mirror: 679 of 65,027 pdo_hypotheses name a MEK inhibitor or MEK1/2; 175 of those also name cyst, oedema, peritumoral, leak or permeability; ZERO mention subretinal fluid, retinopathy, MEKAR or meningeal lymphatics.
- So the liability is absent from the corpus, not merely under-weighted.
- SHARPEST CONSEQUENCE, and it is internal: in the same rat experiment atorvastatin protected the basal meningeal lymphatics and accelerated drainage, AND its benefit was ABOLISHED by PD98059 - the drug works THROUGH ERK1/2.
- Atorvastatin is already a programme probe (snapshot 330111) and 152 corpus rows name it.
- A MEK inhibitor would therefore antagonise our own clearance probe on its own mechanism, which is a combination conflict of the same shape as razuprotafib against the HB-13 Tie-2 entry.
- OWN THE LIMITS: the lymphatic result is rat, with an inhibitor given subdurally rather than systemically; MEKAR is reversible, did not cost more than two Snellen lines, and no patient stopped or reduced dose for it, so this is a mechanistic sign error rather than a safety veto; and the eye evidence is a different barrier and route from a cerebellar cyst.
- The claim is DIRECTIONAL: nothing here shows MEK blockade enlarges an HB cyst, only that the class pushes fluid the wrong way in both the egress and the clearance terms, which is the opposite direction from a leak-directed add-on.

## 2026-12-14 - ARF6 is present in HB but its activation machinery is endothelial, and the PSD3 tumour-cell lead does not replicate

- Finding id: hb-arf6-endothelial-not-tumour | verdict: Caveat | line: None | source: pdo_ops_log 320250 (2026-12-14T08:59:06.830636-05:00)


## 2026-12-14 - ENT1 is not on the HB lesion vessel, but the compartment its mechanism acts on is not in our data - and the corpus holds both signs of dipyridamole

- Finding id: hb-ent1-adenosine-wrong-compartment | verdict: Caveat | line: None | source: pdo_ops_log 320242 (2026-12-14T08:01:37.362288-05:00)


## 2026-12-14 - The HB border macrophages carry the endocytic sleeve-clearance machinery, so 614 CSF1R rows gain a sleeve-thickening liability

- Finding id: hb-pvm-sleeve-clearance-liability | verdict: Caveat | line: None | source: pdo_ops_log 320240 (2026-12-14T08:00:56.323012-05:00)


## 2026-12-14 - p-p38 over p-ERK added to the IHC panel as a matrix-held dormancy readout, and it inverts 90 p38 rows

- Finding id: hb-matrix-held-dormancy-readout | verdict: New finding | line: None | source: pdo_ops_log 320228 (2026-12-14T07:03:21.49499-05:00)


## 2026-12-14 - The calcium machinery and the digoxin target are both present in the HB tumour cell, so the waking risk cannot be dismissed

- Finding id: hb-mcu-calcium-digoxin | verdict: Caveat | line: None | source: pdo_ops_log 320226 (2026-12-14T07:03:11.581567-05:00)


## 2026-12-14 - Chk1 does not phosphorylate HIF-2alpha in HB because the kinase is not there

- Finding id: hb-chek1-phospho-gate | verdict: Caveat | line: None | source: pdo_ops_log 320220 (2026-12-14T06:59:54.114289-05:00)


## 2026-12-14 - A recruited-looking monocyte population DOES exist in HB, but CCR2 itself is unreadable, so the rows neither open nor close

- Finding id: hb-myeloid-resident-vs-recruited | verdict: New finding | line: 19 CCR2 rows, including the cenicriviroc remnant row | source: pdo_ops_log 320210 (2026-12-14T06:01:46.59794-05:00)

- Asked as resident versus recruited; declared in advance as a THREE-way question, because CNS border/perivascular macrophages are resident but are not microglia and a two-way split would mislabel them as recruited.
- Subclustering the 308 myeloid nuclei rather than averaging them (which is the whole point, since an average hides a minority population) gives four groups.
- Two are border/perivascular MACROPHAGE, resident: 134 and 55 nuclei with MRC1 82/47%, CD163 87/71%, F13A1 73/53%, STAB1 72/62% and C1QA/C1QB present.
- One, 71 nuclei, carries a classical MONOCYTE identity: VCAN 66.2%, FCN1 52.1%, LYZ 42.3%, S100A9 12.7%, with border markers low (MRC1 1.4%) and C1QA 4.2% / C1QB 0.0% - and C1Q is acquired on differentiation, so a C1Q-negative VCAN/FCN1-high population is the signature of cells that arrived recently rather than resident cells.
- PARENCHYMAL MICROGLIA ARE ESSENTIALLY ABSENT: TMEM119 1.0%, SALL1 1.0%, OLFML3 1.0%, CX3CR1 4.5%, P2RY12 13.0% compartment-wide.
- So the compartment is NOT resident-microglia-dominant, it is border-macrophage-dominant with a distinct putative recruited population of about a quarter.
- 59 of those 71 nuclei come from ONE tumour, S1423.

## 2026-12-14 - No local renin-angiotensin target in HB, so the ARB row closes as a local-mechanism line

- Finding id: hb-agtr1-no-local-target | verdict: Retired | line: ARB / angiotensin leak candidate | source: pdo_ops_log 320206 (2026-12-14T05:57:45.172071-05:00)

- The compartment to watch was named in advance, because AGTR1 in brain sits on vascular smooth muscle and pericytes rather than on tumour cells.
- It fails there: AGTR1 is 4.7% of 193 genotype-clean pericytes, 0.8% of tumour nuclei, 0.2% of 466 endothelial nuclei and 0.0% of myeloid.
- AGTR2 is detected in zero nuclei anywhere.
- The rest of the local system is absent with it: AGT 3.1% at best, REN 1.6%, ACE 12.4% in endothelium and under 2% elsewhere, ACE2 1.0%, MAS1 0.8%, CMA1 zero.
- Every compartment clears the 60-nucleus floor, so this is a powered negative.
- There is no assembled local angiotensin axis for an ARB to act on in this lesion.

## 2026-12-14 - CD44 is a tumour-cell gene with a 15-fold ratio over endothelium, and it belongs to ONE clone

- Finding id: hb-cd44-clone-specific | verdict: Corrected | line: Anti-CD44 row | source: pdo_ops_log 320204 (2026-12-14T05:57:45.172071-05:00)

- The ratio asked for: CD44 is 21.8% of genotype-defined tumour nuclei against 1.5% of 466 endothelial nuclei, a 14.5-fold detection ratio, and the mean-count gap is larger still at 3.17 against 0.021 per nucleus, about 150-fold.
- Myeloid cells carry it too at 38.3%, as expected, and pericytes 13.5%.
- THE FINDING THAT MATTERS IS NOT THE RATIO BUT THE CLONE SPLIT: depth-matched, CD44 is 87.2% of chr3-INTACT tumour nuclei against 5.0% of chr3-loss nuclei.
- So CD44 is not a property of the HB tumour cell; it is a property of one clone, in the same way PGF, CCND1, MEG3, STAT3 and IL6 already are.
- The aggregate 21.8% is almost entirely contributed by 39 nuclei.
- VIM moves with it (79.5% against 39.6%), so that clone is the more mesenchymal of the two.

## 2026-12-14 - The entire IL-8 axis is absent from HB, ligand and both receptors

- Finding id: hb-il8-axis-absent | verdict: Retired | line: Both IL-8 rows | source: pdo_ops_log 320202 (2026-12-14T05:57:45.172071-05:00)

- Rule fixed in advance: the axis needs CXCL8 above the 20% floor in some compartment AND at least one receptor above floor.
- Both legs fail, and not marginally.
- CXCL8 is 0.4% of tumour nuclei, 0.5% pericyte, 0.6% endothelial, 1.0% myeloid.
- CXCR1 is detected in ZERO of 1,526 nuclei in the whole core.
- CXCR2 is around 1% everywhere.
- The wider family is absent with it: CXCL1 0.2% at best, CXCL2 under 2.6%, CXCL5 and CXCL6 at zero, PPBP 0.2%, and the decoy receptor ACKR1 3.4% at most.
- Every compartment is above the 60-nucleus floor, so these are powered negatives rather than thin ones.
- Both IL-8 rows close at once.

## 2026-12-14 - The EPO-R receptor leg is not supported in HB tumour cells, so the line closes rather than merging

- Finding id: hb-epor-stat5-closed | verdict: Retired | line: EPO-STAT5 survival row (36378) | source: pdo_ops_log 320192 (2026-12-14T04:56:50.112241-05:00)

- Pre-registered rule: the receptor leg is present only if EPOR clears a 20% floor in the tumour set AND at least one of JAK2 or STAT5A/B clears it in the same cells.
- EPOR is 6.1% of 261 genotype-defined tumour nuclei raw and 2.3% depth-matched, against 3.6% pericyte, 2.4% endothelial and 1.6% myeloid.
- The specific downstream effector of EPO-R signalling fails too: STAT5A is 5.4% raw and 1.8% depth-matched, and STAT5B falls to 14.4% once depth is matched.
- So the line closes rather than merging into HB-22.
- The detection control declared in advance passed, which is what makes the read interpretable: JAK2 is 51.9% and STAT5B 34.4% in myeloid nuclei, JAK1 61.0% and STAT3 61.7%, so the JAK/STAT machinery is plainly captured in this dataset.
- What is NOT captured is EPOR specifically: only 43 of 1,526 nuclei in the whole core carry a single EPOR count, spread across every compartment, so it is a rare transcript everywhere rather than one selectively missing from the tumour cell.
- The tumour set at 261 nuclei is above this thread n>=60 floor, so for the tumour compartment this is a powered negative; the chr3-intact subgroup at 39 nuclei is not, and nothing there refutes anything.

## 2026-12-14 - No BCL2-family senolytic target in either HB genotype configuration, once depth is matched

- Finding id: hb-bcl-family-genotype-split | verdict: Retired | line: Senolytic / BCL2-family hypotheses (four rows killed pending this) | source: pdo_ops_log 320184 (2026-12-14T03:57:28.385099-05:00)

- Run because four senolytic rows were killed for want of it and it serves the rest at once.
- Two conditions were fixed in advance: a family member must clear a 20% floor AFTER depth matching, AND the senescence premise must hold in the same configuration, since a senolytic without senescent cells has nothing to kill.
- Depth matching was mandatory because the two clones differ 4.5-fold in median UMI (12,936 against 2,881), so every nucleus was binomially downsampled to 2,881.
- DEPTH-MATCHED RESULT: BCL2L1 (BCL-XL) 14.0% in chr3-loss and 5.1% in chr3-intact tumour cells, BCL2 11.3% and 17.9%, BCL2L2 (BCL-W) 3.6% and 2.6% - every one below floor in both configurations.
- The only family member that clears the floor is MCL1, and only in the chr3-intact clone, at 64.1% against 6.3% in chr3-loss.
- But the second condition fails there too: CDKN2A is 2.6% and CDKN1A 12.8% at matched depth, so there are no senescent cells for a senolytic to act on.
- Neither configuration opens.
- The raw numbers tell the opposite story (BCL2L1 31.5% and MCL1 82.1%) and are the reason this looked live for a day; they are a depth artefact.
- Navitoclax-class dependence in particular is not supported, which now has two independent reasons against it alongside thrombocytopenia on a backbone with anaemia 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort (PMID 42610708, n=59). [42610708]

## 2026-12-14 - Periostin passes as a candidate readout in HB, and its source paper reverses the MMP9 argument

- Finding id: hb-postn-readout-not-target | verdict: New probe | line: Cyst burden readouts / matrix programme | source: pdo_ops_log 320174 (2026-12-14T02:58:51.801868-05:00)

- Framed before looking as a READOUT not a target, because the corpus holds 20 hypotheses proposing to block periostin and none proposing to measure it.
- POSTN passes the floor in both compartments that matter: 25.3% of genotype-defined tumour nuclei and 23.2% of endothelial nuclei, with the highest mean counts in endothelium (4.2 per nucleus against 1.1 tumour), and only 4.7% in clean pericytes and 1.3% myeloid.
- So it is made in the lesion, in the compartments a cyst-wall readout would need.
- ITGA5, named in the cystic-kidney matrix module, is endothelial here at 62.9%, and ITGAV, ITGB1, ITGB5, FBN1 and LOXL2 are all above floor, so the broader matrix programme is present even though LOX itself stays below floor (2.3% tumour, 2.8% endothelial).
- Recorded consequence is one analyte, not a drug: POSTN on the archived cyst-fluid-versus-paired-serum aspirate already specified, alongside IL-6, prekallikrein, ANGPTL4, soluble VE-cadherin, the sieving ladder, thrombin-antithrombin and PAPP-A.
- If cyst fluid is far above paired serum, periostin becomes the first candidate blood readout for HB cyst burden, which the programme has none of.

## 2026-12-14 - The tPA-LRP1-ERK-MMP9 membrane analogy fails at both ends, and MMP9 has no resident source in HB

- Finding id: hb-tpa-lrp1-mmp9-fails | verdict: Retired | line: Chronic intracranial membrane maintenance (burst C row 111, cSDH analogy) | source: pdo_ops_log 320172 (2026-12-14T02:58:18.110165-05:00)

- Rule fixed in advance: the axis needs a ligand (PLAT or PLAU) above the 20% floor somewhere AND LRP1 above floor, with MMP9 alone insufficient because it is a shared end-effector.
- The ligand leg fails.
- PLAT is 18.9% in endothelium, under floor, and lower everywhere else; PLAU is below floor in every compartment.
- LRP1 is in fact present (myeloid 40.6%, tumour 20.3%, endothelium 1.7%), so the receptor sits there with no local ligand.
- The end-effector leg fails independently and harder: MMP9 is 0.8% of tumour nuclei, 1.6% pericyte, 0.0% of 466 endothelial nuclei and 0.3% myeloid, with MMP2 and MMP14 below floor as well.
- SERPINE1 (PAI-1) is the one axis member clearly present and shared (30.7% tumour, 27.3% endothelial), which points the opposite way, towards suppressed rather than active plasmin generation.
- The proposition own stated weakness also stands: the cSDH loop is fed by recurrent microhaemorrhage and HB cysts are not haemorrhagic.

## 2026-12-14 - HER3 is absent from the HB tumour cell, so the zenocutuzumab line closes

- Finding id: hb-erbb3-her3-closed | verdict: Retired | line: Stromal NRG1-HER3 / zenocutuzumab (hypothesis 42635) | source: pdo_ops_log 320170 (2026-12-14T02:57:34.399478-05:00)

- The kill criterion was given with the hold and adopted unchanged: under about 10% detection in the stromal compartment closes the line.
- ERBB3 is 3.4% of the 261 genotype-defined tumour nuclei and 4.4% of the 182 marker-based stromal nuclei, so it fails on either compartment definition.
- ERBB2 is present but modest at 15.3% and 19.2%, and GRB7, the gene co-amplified with ERBB2 in HER2-amplified disease, is at zero in 261 tumour nuclei, so there is no sign of an ERBB2 amplicon either.
- Zenocutuzumab is a HER2:HER3 bispecific whose mechanism is docking on HER2 to block the NRG1-HER3 interaction, so with HER3 absent it has no target pair in this cell.

## 2026-12-14 - First serial OCT-angiography of a retinal HB on belzutifan: flow shrinks fast, but structure was never measured, so it neither supports nor refutes the structural-floor idea

- Finding id: hb-retinal-octa-belzutifan-case | verdict: Caveat | line: Post-belzutifan remnant: is the non-shrinking residual a non-perfused structural floor? | source: pdo_ops_log 320148 (2026-12-14T01:02:23.325469-05:00)

- One case (n=1): the area of a juxtapapillary retinal HB with detectable blood flow fell 33.7% within 4 days of starting belzutifan and 69% by 7 months, while at day 4 the authors saw no marked structural change on fundus photos or B-scan OCT.
- That is weakly consistent with flow retreating ahead of tissue, at one time point only.
- It does NOT show a non-perfused residual scaffold: lesion thickness was never quantified, images were not registered, and the flow region was redrawn at every visit, so the stable 62-70% vessel density inside it cannot be read as a perfused core either (the authors say so explicitly).
- Confounded by 12 prior aflibercept injections (last 52 days before) and laser 661 days before; belzutifan was started for kidney cancer.
- Do not summarise this as support for the structural floor.

## 2026-12-14 - The PAPP-A import dies on our own nuclei, and its framing needed correcting

- Finding id: hb-pappa-igf-import | verdict: Corrected | line: PAS-B-independent matrix targets / leak and cyst candidates | source: pdo_ops_log 320146 (2026-12-14T00:59:29.847252-05:00)

- Imported from polycystic kidney disease, where an anti-PAPP-A monoclonal cut cyst burden, inflammation and fibrosis, and tested with a kill rule fixed in advance (PAPPA below 20% in every compartment ends it).
- IT FIRED.
- PAPPA is 8.8% of genotype-defined tumour nuclei, 6.2% pericyte, 2.8% endothelial, 1.3% myeloid, and the paralogue PAPPA2 is below floor too, so there is no rescue and the compartment question (a protease made by the tumour cell versus one made by the vessel) does not arise.
- A second and stronger reason: PAPP-A exists to liberate IGF-1 from IGFBP4, and there is no local IGF-1 to liberate.
- IGF1 is 1 to 3% in every compartment bar myeloid at 16.9%, still under floor; IGF2 is 13.4% in the tumour cell and near zero elsewhere.
- IGFBP4, the canonical substrate, is endothelial at 53.4%, a different compartment from what little PAPPA there is, and the endogenous PAPP-A inhibitors STC1 and STC2 are both above floor in the tumour cell.
- Free findings out of the same read: IGFBP5 is the tumour cell gene, 54.0% of nuclei at a mean of 4.33 counts, an order of magnitude over every other compartment and never looked at in HB; IGF1R is broad and highest in the tumour cell at 65.9%, i.e. receptor without local ligand.

## 2026-12-14 - GB2064 (PAT-1251), an oral LOXL2-selective inhibitor, has a measured substrate in HB tumour cells

- Finding id: hb-gb2064-loxl2-remnant | verdict: New probe | line: Post-belzutifan remnant, matrix-directed | source: pdo_ops_log 320142 (2026-12-14T00:59:08.756533-05:00)

- Red-team advance on hypothesis 34145.
- LOXL2 transcript is in 49% of genotype-defined HB tumour nuclei (chr3-loss set) against 32% of endothelium, while LOX and LOXL1 are below floor in every compartment (row hb-sleeve-source-by-genotype).
- THE TWO NUMBERS WE HOLD: the 67.6% in the approved hb-14-lox-qualified row is from the 12-13 MARKER-CALLED stromal compartment (182 nuclei), which was later shown to include pericytes (about half of one pericyte cluster was tumour and vice versa); the 49% is the GENOTYPE-DEFINED tumour set and is the better figure.
- Both are transcript, not enzyme activity.
- PAT-1251 is irreversible and selective over LOX (PMID 28471663), so it hits the family member that is present, unlike HB-14's LOX premise. [28471663]
- It became GB2064 (Galecto) and reached a phase 2a in myelofibrosis (MYLOX-1, NCT04679870; also NCT04054245), so a human oral asset EXISTS; whether anyone is STILL developing it is UNVERIFIED. [NCT04679870, NCT04054245]
- Caveats: the remnant sleeve is collagen IV/laminin while LOXL2's best substrates are collagen I and elastin, so scar-versus-sleeve is open; not a HIF-2 mechanism.

## 2026-12-14 - PAR-1 is on HB lesion endothelium, but nothing in the lesion makes thrombin

- Finding id: hb-par1-thrombin-axis | verdict: New probe | line: Non-VEGF leak candidates / cyst-fluid assay | source: pdo_ops_log 320118 (2026-12-13T23:59:04.163215-05:00)

- Imported from the chronic subdural haematoma field, where leaky outer-membrane vessels stain for PAR-1, and tested on the genotype-defined compartments with a kill rule fixed in advance (F2R below 20% of lesion endothelium closes the line).
- It did not fire: F2R is 47.4% of endothelial nuclei against 10.4% pericyte, 6.9% tumour and 4.2% myeloid, 4.6-fold over the next compartment, with PAR-4 (F2RL3) also endothelial at 24.9% and PAR-2 absent everywhere.
- The receptor substrate exists and has never been looked for in HB.
- But the premise it came from is half dead, and that is the more useful half: prothrombin (F2) is 0.4 to 0.8% in every compartment and tissue factor (F3) is below floor, so nothing in the lesion generates thrombin.
- Any thrombin in an HB cyst is serum-derived, which means the axis can AMPLIFY an existing leak but cannot start one; the self-sustaining loop needs serum ingress first, and that ingress is the leak rather than a cause of it.

## 2026-12-14 - VHL pancreatic cystic lesions shrink on belzutifan; growth rate needs a late-slope test

- Finding id: hb-pancreatic-cysts-respond | verdict: Caveat | line: Post-belzutifan remnant: is the non-shrinking remnant structural? | source: pdo_ops_log 320106 (2026-12-13T23:03:48.894798-05:00)

- In LITESPARK-004's pancreatic analysis, 29-31 of the 39 patients without a measurable neuroendocrine tumour still responded (74-79%), so serous cystadenomas shrink about as well as solid lesions (lesion-level -4.5 vs -4.2 mm/yr).
- Those cysts are lined by VHL-null tumour epithelium, unlike the non-neoplastic gliotic wall of an HB cyst, so this refutes any blanket 'cysts do not respond' claim but not the narrower HB claim.
- Linear growth rate escapes the denominator trap, but a single slope blends early shrinkage with a later plateau and mm/yr is size-confounded; the discriminating quantity is the late slope after first response.

## 2026-12-14 - Organ-discordant response (RCC 28%, CNS HB 40%, pNET 86%) does not test the structural-floor claim

- Finding id: hb-organ-discordance-not-a-test | verdict: Caveat | line: Post-belzutifan remnant: is the non-shrinking remnant structural? | source: pdo_ops_log 320100 (2026-12-13T22:58:59.256074-05:00)

- In the 59-patient Mayo cohort the CNS HB rate uses all patients with CNS disease, including those with only sub-1-cm lesions, while RCC and pNET use measurable patients only.
- Re-scored on target lesions from the per-patient swimmer plot (validated against every published count, CNS +/-1), CNS HB is 57%, mid-gradient.
- Within the same patients HB responded more often than kidney (6 vs 2 discordant pairs, n=12); HB vs pNET is n=5 and unreadable.
- Organ RECIST kinetics differ and drug access to CNS lesions cannot be separated from architecture, so the cohort cannot test the claim.

## 2026-12-14 - Notch in HB is an ENDOTHELIAL programme, and neither published HB series has the compartments right

- Finding id: hb-arterial-programme-present | verdict: New finding | line: Notch-directed entries / arterialised remnant vessel | source: pdo_ops_log 320088 (2026-12-13T21:57:36.785532-05:00)

- Two parts, same read.
- (1) Arterial programme: pre-registered test needed 4 of 9 arterial genes in >=20% of endothelial nuclei plus GJA5 or EFNB2 above 10%.
- Observed 5 of 9 (NOTCH4 89%, NOTCH1 63%, JAG1 56%, EFNB2 52%, DLL4 40%), so present, but immature rather than arterial: GJA5 only 5%, SOX17 12%, HEY1 12%, HEY2 12%, venous EPHB4 32% in the same cells.
- Notch-directed board entries therefore do have a substrate in HB; do not retire them on absence.
- (2) The two human HB IHC series adjudicated on genotyped nuclei, thresholds fixed first (>=20% floor, >=2x next compartment).
- NOTCH3 is 27.5% of clean pericytes, 14.6% of the genotype-defined tumour set and 1.3% of endothelium: pericyte-highest but under 2x, so SHARED mural/tumour, and essentially ABSENT from endothelium.
- That refutes the NIH series reading of NOTCH3 as endothelial (PMID 21663414, NOTCH3 limited to vascular cells) unless vascular is read as mural, and it does not support the Kyoto stromal call either (PMID 29936560, NOTCH3 in stromal cells of all 10 cases). [21663414, 29936560]
- Every other Kyoto stromal claim fails the floor in the tumour cell: JAG1 11.9% tumour vs 56.2% endothelial, EFNB2 14.2% vs 51.9%, HEY2 3.4% vs 12.4%.
- NIH is supported on NOTCH2 as non-endothelial (22.2% tumour, 38.3% myeloid, 1.5% endothelial) and on HEY1/HEY2 being absent, but not on HES5 (below 1% everywhere) or on NOTCH1/NOTCH4 being prominent in stromal cells (17% and 6% of tumour nuclei against 63% and 89% endothelial).
- Net: the Notch receptors, ligands and HES/HEY output in HB sit in the ENDOTHELIUM, with NOTCH3 mural, and the tumour cell itself does not meet our pre-registered bar for running a Notch output programme (only 1 of 3 gene classes above floor, RBPJ aside).

## 2026-12-14 - HB carries real NK and T populations, missed by the earlier cell-type calls

- Finding id: hb-nk-t-populations-exist | verdict: New finding | line: Checkpoint and immunotherapy hypotheses in HB | source: pdo_ops_log 320086 (2026-12-13T21:57:25.469039-05:00)

- Two clusters our marker rule had filed as ambiguous are lymphoid: 37 nuclei that are NK (KLRD1 95%, KLRF1 92%, PRF1 87%, GNLY 81%, NCAM1 70%, no CD3) and 48 that are T (CD247 98%, SKAP1 94%, IL7R 90%, THEMIS 90%, CD3E 40%).
- Both are concentrated in one tumour.
- This is the first modern support for an orphaned 1993 report that NK-marker cells are enriched in cerebellar HB.
- The CD200 axis does not hold up: CD200 is 35% endothelial but only 1% of tumour nuclei, and CD200R1 is 11% myeloid, so the tumour-cell side of that checkpoint is below floor.
- PD-L1 (CD274) is under 4% everywhere; HAVCR2 (TIM-3) is 30% myeloid and 43% of the NK cluster, and CD47/SIRPA are broad.

## 2026-12-14 - Redone on genotype sets: basement membrane is endothelial-led but tumour cells make it too

- Finding id: hb-sleeve-source-by-genotype | verdict: Corrected | line: Ghost-sleeve R1/R3: which cell lays which matrix | source: pdo_ops_log 320084 (2026-12-13T21:57:14.30544-05:00)

- The 12-13 read used marker-called compartments, and half of one pericyte cluster turned out to be tumour.
- Redone with the genotype-defined tumour set: COL4A1/COL4A2 are 78% endothelial but also 42% of tumour nuclei and 40% of clean pericytes, so the sleeve is shared rather than endothelium-only as recorded.
- Only LAMB1 is endothelial by the 2x rule.
- Interstitial collagen I and III and PDGFRB are pericyte (COL1A1 18%, COL3A1 20%, PDGFRB 23%), and the tumour cell is low for all three.
- FN1 is highest in tumour (73%).
- LOXL2 is 49% tumour vs 32% endothelial; LOX and LOXL1 are below floor everywhere, which keeps the HB-14 gate as it was.

## 2026-12-13 - Ferroptosis genes by compartment: FSP1 is a tumour-cell gene, SLC7A11 a vessel gene

- Finding id: hb-ferroptosis-by-compartment | verdict: New finding | line: Ferroptosis / HDAC-inhibitor combination in HB | source: pdo_ops_log 320076 (2026-12-13T21:22:08.252755-05:00)

- Read in the clustered HB nuclei because HB is the one tumour where an HDAC inhibitor has already been dosed in patients, on this same material.
- AIFM2 (FSP1, the GPX4-independent defence) is 13.2% of stromal/tumour nuclei against 0.9% endothelial; SLC7A11 is 29.2% endothelial and low in tumour; GPX4 is 4-9% everywhere, so GPX4 transcript does not discriminate; HILPDA, the lipid-droplet HIF output, is 44% stromal.
- Descriptive by pre-registration, but it says an FSP1 inhibitor would be the tumour-compartment-selective arm and a cystine-uptake approach would hit the vessel.

## 2026-12-14 - Two HB clones in one patient share identity but differ in PlGF, cyclin D1, MEG3 and STAT3

- Finding id: hb-two-clone-differential | verdict: New finding | line: Second-hit route and clone biology (one patient, two clones) | source: pdo_ops_log 320074 (2026-12-13T21:21:04.188196-05:00)

- Depth-matched comparison of the chr3-loss clone (S1423) and the chr3-intact clone (S1510) from one patient, with same-sample endothelium as batch control.
- Identity is shared (TBX5 50 vs 44%, TWIST2 50 vs 34%).
- The chr3-loss clone expresses PGF 57% vs 0% and CCND1 43% vs 2%; the chr3-intact clone expresses imprinted MEG3/MEG8 (85% vs 2%), STAT3 88% vs 45%, SOCS3 17% vs 0% and an immediate-early set.
- One pair only, and handling or prior vorinostat could explain part, so descriptive.
- The PlGF lead and the HB-22 SOCS3-absent configuration hold in one clone, not both.

## 2026-12-14 - HB endothelium does not show the CCM KLF2/KLF4 gain, and myeloid cells do not carry it

- Finding id: hb-ccm-klf-programme | verdict: Caveat | line: CCM-imported entries (KLF2/4 lowering vs KLF4 stabilising; MEKK3) | source: pdo_ops_log 320072 (2026-12-13T21:20:57.09973-05:00)

- Pre-registered: a CCM-like gain needed KLF2 or KLF4 in at least 30% of lesion endothelial nuclei.
- Observed KLF2 18%, KLF4 8% (6-21% by tumour), MEKK3 (MAP3K3) broad at 57% endothelial and 49% myeloid.
- Myeloid KLF2 9% and KLF4 2%, below endothelium.
- Entries that aim to lower KLF2/4 in HB lack a demonstrated substrate; an entry to stabilise KLF4 is not contradicted.
- No normal-vessel comparator exists in this dataset.

## 2026-12-14 - GSE214906 is two patients, and one carries two HB clones with different second hits

- Finding id: hb-two-patients-two-clones | verdict: New finding | line: GSE214906 sample structure / second hit | source: pdo_ops_log 320064 (2026-12-13T20:38:16.799624-05:00)

- Germline SNP matching (opposite-homozygote rate 0-0.1% within pairs vs 2.9-7.3% between) shows S1423 and S1510 are one patient and S1285 and S1581 the other.
- S1423's tumour cells lost chromosome 3; S1510's did not, and show no copy-neutral chr3 loss either.
- So one person carries two independent tumour clones whose second VHL hit arose by different routes, while both share the TBX5/TWIST2/TFAP2C/DMBX1 identity, which argues that identity marks the cell type rather than one clone.

## 2026-12-14 - Raw-read allele counts confirm chr3 loss in the HB stromal cell, not the vessels

- Finding id: hb-chr3-loss-allelic-confirmed | verdict: New finding | line: HB cell of origin / which cell carries the VHL hit | source: pdo_ops_log 320062 (2026-12-13T20:38:16.799624-05:00)

- From the public raw reads, heterozygous SNPs called in non-tumour nuclei show chromosome 3 as the most allele-imbalanced arm pair in S1423 stromal nuclei (3p 0.377, 3q 0.369 vs genome median 0.205), whether nuclei are picked by copy number or by marker, while endothelium and myeloid cells sit at their genome median.
- That is an independent data type confirming the inferred copy-number call.
- The strict pre-registered control rule was not met because single-nucleus allele counts are overdispersed; the positive reading is rank-based and post hoc.
- The VHL coding variant cannot be read per nucleus (11-135 coding-exon reads per sample).

## 2026-12-14 - EPO is a poor architectural proxy for the HB stromal HIF programme, by a sharper argument than the one we had

- Finding id: vhl-ag-epo-marker-architecture | verdict: New finding | line: HIF-2 pharmacodynamic markers | source: pdo_ops_log 320060 (2026-12-13T20:11:55.066973-05:00)

- The reframed architecture question was whether CA9, EGLN3, HILPDA and ANGPTL4 differ from EPO in predicted regulatory architecture.
- They do, but not along the promoter-versus-distal axis - the four do not share one architecture with each other (CA9 and HILPDA promoter-proximal, ANGPTL4 promoter-proximal plus a 3'-end element, EGLN3 intronic at +12 kb).
- What separates EPO is sharper: it is the only one of the five whose predicted regulatory dependence lies OUTSIDE the gene AND is restricted to a tissue that is not its physiological adult source.
- The element that makes EPO the textbook hypoxia gene is a liver element; in kidney, where adult HIF-2-dependent EPO comes from, the model predicts essentially nothing there, and the renal regulatory machinery has never been mapped by anyone.
- So the field's two PD markers for HIF-2 engagement are anchored on a gene whose only well-characterised hypoxia element is not the element producing the signal being measured.
- This holds regardless of ARNT2 and does not rest on the HAS-box claim a sibling thread killed on real ARNT occupancy data.
- It is NOT evidence for an ARNT2 route.

## 2026-12-14 - VHL burden variation is structurally unanswerable by any germline sequence model, and two pre-registered tests returned nulls

- Finding id: vhl-ag-burden-untestable | verdict: Caveat | line: VHL genotype-phenotype | source: pdo_ops_log 320058 (2026-12-13T20:11:55.066973-05:00)

- Both pre-registered genotype-phenotype tests failed.
- The splicing-confound hypothesis for the type 1 / type 2 split (type 2 missense should carry LOWER predicted splice disruption) gave median 0.0195 vs 0.0234 for other P/LP missense, one-sided p=0.300 at n=7 - direction as predicted, nowhere near significance, reported as a null.
- Predicted splice effects do NOT separate pathogenic from uncertain missense at all (p=0.49, rank-biserial +0.001), so there is no population-level evidence that VHL missense classification is missing a splicing mechanism.
- Beyond that, the burden question cannot be asked: nobody has published CNS HB lesion count or growth rate against variant class; no genome-wide modifier study of VHL expressivity exists in any population; the only two candidate modifiers ever reported (CCND1 G870A, vitronectin M381T) are both unreplicated; no allele-specific or quantitative VHL expression measurement in carrier tissue exists; and no germline VHL epimutation has ever been reported.
- The deepest limit is structural: monozygotic twins carrying R161Q are strikingly discordant, one with no visible tumour and the co-twin with a large phaeochromocytoma plus a retinal angioma, and they carry the SAME germline sequence.
- Any future attempt on burden variation must look somewhere other than germline sequence.

## 2026-12-14 - 86 non-coding and synonymous VHL variants carry predicted splice effects above the known-functional controls

- Finding id: vhl-ag-flagged-86 | verdict: New probe | line: VHL non-coding variation | source: pdo_ops_log 320056 (2026-12-13T20:11:55.066973-05:00)

- All 1,001 scorable non-coding and synonymous VHL variants in ClinVar were scored.
- Using the pre-registered threshold - exceeding both the 95th percentile of the >=2-star benign set and the lowest-scoring known-functional control - 86 variants are flagged: 49 deep intronic, 19 splice-region, 18 synonymous.
- By current classification 33 VUS, 26 Likely benign, 16 Conflicting, 10 Benign/Likely benign.
- THESE ARE HYPOTHESES, NOT RECLASSIFICATIONS.
- The 13 that carry >=2 stars and a benign call from multiple submitters are simultaneously the most interesting and the most likely false positives.
- The most defensible individual candidates: c.462A>G (Conflicting, same position as the Pathogenic c.462A>T), c.340+837A>T and A>C and c.340+751G>C (inside the E1' window, scoring above the published functional +816), c.341-12T>C, c.357C>T and c.222C>A.
- A useful by-product: the paper reporting c.340+816A>C has an internal inconsistency, body text says +816 and the figure legend says +616; the model scores +816 in the top 3.5% and +616 at the 45th percentile, which is independent evidence that +816 is correct.

## 2026-12-14 - Never trust a single filler sequence in an in-silico perturbation scan

- Finding id: vhl-ag-filler-artefact | verdict: Caveat | line: Method discipline | source: pdo_ops_log 320054 (2026-12-13T20:11:27.838972-05:00)

- 480 re-scores of the top and matched-control windows with two further perturbation types showed the first neutral filler sequence produced sign-flipped, unreplicable results.
- Its correlation with the other two perturbations was 0.245 and 0.415 (Pearson), while the second filler and a dinucleotide shuffle of the local reference agreed at 0.710.
- Several apparently large positive effects collapsed or reversed - CA9 at the promoter block in 786-O went from +0.97 under filler 1 to -2.13 and -1.34 under the other two.
- LOCALISATION was robust across all three; SIGN was not.
- Any perturbation scan in this programme must use at least two independent perturbation types, one of them a composition-preserving shuffle, and must report sign only where they agree.

## 2026-12-14 - The atlas aggregate variant score is AlphaMissense in disguise for coding variants - do not quote it as a regulatory result

- Finding id: vhl-ag-avi-circularity | verdict: Caveat | line: Method discipline | source: pdo_ops_log 320052 (2026-12-13T20:11:27.838972-05:00)

- AlphaGenome's precomputed atlas carries an aggregate variant-impact score that separates pathogenic from uncertain VHL missense variants emphatically: median 1.394 vs 0.466, p=2.4e-46, rank-biserial +0.759.
- Querying the score's own feature importances shows why this is not a regulatory finding.
- The score is a composite of 18 features, six of which are not regulatory at all: ALPHAMISSENSE, CACTUS_241_WAY, PROTEIN_TERMINATION, START_LOST, STOP_LOST and PHASTCONS_470_WAY.
- For pathogenic/likely-pathogenic missense the regulatory share of the score is 5.5%, with AlphaMissense importance at 0.807.
- So the apparent triumph is a protein-level pathogenicity predictor reproducing a classification that similar evidence helped produce.
- For NON-coding variants the same score is 52-69% regulatory, and that is where it is worth using.
- Always ask the service what its own composite score is made of before quoting it.

## 2026-12-14 - The cryptic exon E1' is the dominant splicing-sensitive region of VHL intron 1, but only once ascertainment bias is removed

- Finding id: vhl-ag-e1prime-hotspot | verdict: New finding | line: VHL non-coding variation | source: pdo_ops_log 320050 (2026-12-13T20:11:27.838972-05:00)

- On ClinVar's 368 scored intron-1 variants the E1' window (c.340+700 to +900) looked only modestly enriched for predicted splice disruption: median 0.342 vs 0.224, p=2.6e-6, rank-biserial +0.275 - and the apparent visual clustering was largely base rate, since 51% of ClinVar's intron-1 variants already sit in that window.
- On the saturation map, where every position carries exactly three variants and ascertainment is eliminated, the result is decisive: median 0.0879 vs 0.0117, p~1e-273, rank-biserial +0.839 (603 vs 12,375 variants); aggregate impact +0.541 and VHL expression +0.682 in the same direction.
- The whole ~200 bp window is predicted sensitive, not just the two published functional alleles.
- The methodological lesson generalises: any variant-level enrichment computed on a clinical database is confounded by where people have sequenced and submitted, and a saturation map should be the denominator where one exists.

## 2026-12-14 - VHL has no predicted distal enhancer; three candidate elements belong to the neighbours

- Finding id: vhl-ag-no-distal-enhancer | verdict: New finding | line: VHL non-coding variation | source: pdo_ops_log 320048 (2026-12-13T20:11:07.305706-05:00)

- Three clusters of adjacent positions with top-1% predicted accessibility effects looked like candidate VHL enhancers: a 43-position block at -4,469 to -4,317, a block at -3,134 to -3,119, and several in intron 2.
- Each was then tested by gene-linked perturbation and NONE acts on VHL.
- Predicted effect on VHL: +0.0009 for the -4,393 cluster (top gene FANCD2), +0.034 for -3,127 (top gene BRK1 at +0.088), -0.007 for the intron-2 cluster (top gene FANCD2).
- By contrast the VHL promoter at -96 gives -0.225 in kidney and -0.129 in cerebellum with VHL the top-affected gene in both, and the intron-1 cryptic exon E1' at +813 gives +0.053 on VHL.
- So VHL's predicted regulatory dependence is confined to two places: its promoter at about -96 bp, and the splicing architecture of intron 1.
- The sign at E1' is mechanistically correct - scrambling E1' RAISES predicted VHL and the published mechanism is that E1' retention LOWERS pVHL.
- Deleting the three candidate enhancers from the hypothesis space says where not to look.

## 2026-12-14 - A complete saturation map of the VHL locus now exists: all 53,667 possible single-base changes

- Finding id: vhl-ag-saturation-map | verdict: New finding | line: VHL non-coding variation | source: pdo_ops_log 320046 (2026-12-13T20:11:07.305706-05:00)

- Using AlphaGenome's precomputed atlas, every possible single-nucleotide change across chr3:10,136,778-10,154,667 (5 kb upstream of the TSS to 1 kb past the gene end) was scored for aggregate impact, splicing, VHL expression, CAGE, DNase, ATAC and polyadenylation.
- 53,667 variants, built in 149 seconds, no new access needed.
- As far as we can establish no such map has been published for VHL.
- The scale of the blind spot it fills: only 2.7% of non-coding positions in the locus (364 of 13,475) have ever had a variant reported in ClinVar, and of the top 1% of positions by predicted effect on VHL expression, 201 of 255 have no ClinVar entry at any allele.
- Internal control the model passed unprompted: the four highest-scoring non-coding positions in the whole locus are the four canonical splice dinucleotides.

## 2026-12-14 - The ARNT2 marker-invisibility argument is withdrawn; only the descriptive half survives

- Finding id: vhl-ag-arnt2-premise-corrected | verdict: Corrected | line: ARNT2 proposition (HB-18 in this log, HB-20 in the isoform file - numbering collision) | source: pdo_ops_log 320044 (2026-12-13T20:10:51.962508-05:00)

- Our record said HIF-alpha/ARNT2 dimers do not transactivate the EPO enhancer, so an ARNT2-routed component would be invisible to erythropoietin and haemoglobin, the field's only PD markers.
- Live verification shows the source (PMID 11029639) is narrower on three counts: it reports DNA RECOGNITION not transactivation, it concerns two brain HIF-1alpha SPLICE VARIANTS in rat brain and PC12 cells rather than canonical HIF-1alpha, and it says nothing about HIF-2alpha. [11029639]
- The construct could not be verified at source.
- It is contradicted by PMID 10873592, where ARNT2 forms functional HIF complexes in vivo and rescues hypoxia-induced gene expression in ARNT-deficient ES cells and hepatocytes, and by PMID 17826745. [10873592]
- Two further facts: the only human ARNT2 occupancy dataset in the literature is from a RETRACTED Cell paper (PMID 31585079, retraction 38870944) and is still being reused by a 2026 paper; and ARNT2 in hemangioblastoma, VHL disease or ccRCC is a verified clean zero in PubMed. [31585079, 38870944]
- AlphaGenome cannot test this - it has no ARNT/ARNT2 parameter at all.

## 2026-12-14 - AlphaGenome reproduces three published hypoxia-response elements, including cell-type specificity

- Finding id: vhl-ag-reproduction-passed | verdict: New finding | line: AlphaGenome regulatory lane | source: pdo_ops_log 320042 (2026-12-13T20:10:41.687934-05:00)

- A pre-registered reproduction test perturbed 50 bp blocks at 3,765 positions across CA9, EGLN3, HILPDA, ANGPTL4 and EPO, scoring each gene's own predicted expression.
- All three pre-specified controls passed.
- The largest single effect in the whole scan sits at +3,300 to +3,450 bp from the EPO TSS, in liver only, which is the 3' hypoxia enhancer mapped in 1991 (gene ends at +3,232; published position ~120 bp past the poly(A) site).
- The same element scores essentially zero in kidney, independently reproducing PMID 21746884 that the 3' enhancer is a liver element and renal EPO uses unmapped machinery. [21746884]
- CA9's dependence lands on the promoter (0 to -200, published HRE at -10/-3); EGLN3's lands at +12,200 to +12,600 and only in the VHL-null line 786-O (published intronic HRE ~+12 kb).

## 2026-12-14 - Peritumoral HB brain vs normal cerebellum: inconclusive, not refuted

- Finding id: hb-cyst-wall-hif-quiet-qualified | verdict: Caveat | line: HIF isoform verdict: cyst wall HIF-competent but HIF-quiet | source: pdo_ops_log 320040 (2026-12-13T20:01:56.999711-05:00)

- Prompted by a meningioma study measuring real hypoxia beside leaking tumours, the three peritumoral (cyst-labelled) HB samples were scored against 535 GTEx normal cerebellum samples.
- On a HIF-1 core score they sit at the 37th, 73rd and 96th percentile, so the pre-registered test is inconclusive.
- The most sensitive HIF-1 outputs (VEGFA, ADM, ANKRD37) are not raised; CA9 and NDRG1 are, and CA9 is not a tumour-contamination gene here.
- The 12-13 verdict should read: quieter than the nodule, not shown hypoxic against normal brain, one sample and CA9 pointing the other way.

## 2026-12-14 - ETS1 is in HB tumour cells, but four times more in the vessels

- Finding id: hb-ets1-tumour-vs-vessel | verdict: Caveat | line: ETS1-EPAS1 partner as remnant dependency | source: pdo_ops_log 320038 (2026-12-13T20:01:56.999711-05:00)

- ETS1 cooperates with HIF-2 in VHL-null ccRCC and degrading it enhanced belzutifan.
- In genotype-defined HB tumour nuclei ETS1 is 23% (73% in the third patient), and that is not endothelial contamination because ERG is only 7%.
- But lesion endothelium carries ETS1 in 85% of nuclei, so an ETS1 degrader would act on the vessel at least as much as on the tumour cell.
- The paper's compound, cc-885, is a cereblon molecular glue that also degrades GSPT1, so it is not a selective ETS1 tool.

## 2026-12-13 - No baseline senescence signal in HB tumour cells, and the one apparent exception was a depth artefact

- Finding id: hb-senescence-premise-split | verdict: Corrected | line: Therapy-induced senescence / senolytic hypotheses | source: pdo_ops_log 320028 (2026-12-13T18:55:46.436996-05:00)

- Pre-registered rule: the premise dies if neither p16 (CDKN2A) nor p21 (CDKN1A) is at least 2x endothelium in tumour cells.
- In the two chr3-loss tumours it died (CDKN2A 10% vs 8%, CDKN1A 6% vs 12%).
- The third patient tumour cells appeared to be about 3x endothelium on both (24% and 37%) alongside the strongest hypoxia programme and SERPINE1 85%, and that exception was carried forward as the one open configuration.
- CORRECTED 14 December: those were RAW detection rates, and that tumour sequences at 12,936 median UMI against 2,881 in the chr3-loss tumours.
- After binomial downsampling to matched depth the apparent exception does not survive - CDKN2A 2.6% and CDKN1A 12.8%, both under the 20% floor, against 2.7% and 2.7% in the chr3-loss cells.
- So there is no baseline senescence signal in either genotype configuration, and the split that this row originally reported was a sequencing-depth artefact rather than biology.

## 2026-12-13 - The VEGF-C receptor sits on the HB lesion endothelium

- Finding id: hb-lymphatic-boost-flt4-lesion | verdict: Caveat | line: Leak list: meningeal lymphatic drainage boost (incl. cilostazol rationale) | source: pdo_ops_log 320026 (2026-12-13T18:55:46.436996-05:00)

- In the public HB single-nucleus data, FLT4 (VEGFR3) is in 56% of lesion endothelial nuclei and KDR in 72%, while the tumour cells already make VEGF-C (21%).
- Any add-on that boosts the VEGF-C/VEGFR3 axis to drain fluid would also act on the leaky lesion vessel, so the drainage-boost assumption is unproven in HB and possibly backwards.
- Classic lymphatic markers are scarce (PROX1+FLT4 co-detected in 16 of 466 endothelial nuclei, LYVE1 under 5%, CCL21 zero).

## 2026-12-13 - The fifty findings in VHL ranked by novelty to an expert clinician

- Finding id: hb-novelty-ranking-50 | verdict: New finding | line: Cross-programme synthesis | source: pdo_ops_log 320018 (2026-12-13T18:44:51.22691-05:00)

- Every What-we-learned item, the 76 deep-dive rows and the research-line files were ranked on one criterion: how unlikely a knowledgeable VHL clinician is to already know the finding.
- Top of the list are items that contradict the field (HB is not HIF-2-only; the 44-vs-76 gap is a measurability artefact; the published stromal Tie-2/Ang-1 loop), resources the field does not know exist (GSE214906 mislabelled as vestibular schwannoma; GSE148216; purchasable HB FFPE), numbers never measured (stromal Ki-67 3.3 percent against cyclin D1 41 percent; montelukast CSF:plasma 0.23 percent), and items a care team could act on now (belzutifan induces CYP3A so a steroid-refractory patient may be under-exposed to dexamethasone; PDE5 inhibitors open the blood-brain-tumour barrier; three agents converging on CYP2C19).
- Our own reanalysis is labelled as unpublished throughout and never as established fact.
- 70 distinct PMIDs, every one verified live against PubMed before writing.

## 2026-12-13 - LITESPARK-004's 44% vs 76% gap is mostly a measurability artefact, not cyst evidence

- Finding id: hb-litespark-gap-is-measurability | verdict: Corrected | line: Post-belzutifan remnant: is the non-shrinking remnant structural? | source: pdo_ops_log 320014 (2026-12-13T18:32:21.471049-05:00)

- In the cyst-inclusive scoring only 30 of 50 patients had measurable disease; under RECIST a patient with only sub-1-cm lesions cannot record a partial response, so at least 16 of the 28 non-responders (57%+) could not have responded by definition.
- Among measurable patients the response rate is bounded at 60-73% against 76% solid-only, a 3-16 point gap rather than 32.
- The two scorings are also different patient sets.
- The contrast is withdrawn as support for the structural-remnant claim; that claim now rests on the SRS histology case, the flat exposure-response and the non-cycling stromal cell.

## 2026-12-13 - Stromal P4HA2 cannot be what holds the collagen sleeve

- Finding id: hb-p4ha2-sleeve-fails | verdict: Caveat | line: Remnant ghost-sleeve / P4HA2 | source: pdo_ops_log 320012 (2026-12-13T18:28:54.714692-05:00)

- P4HA2 is higher in stromal than endothelial nuclei (22.5% vs 7.3%), but prolyl hydroxylation happens inside the cell making the collagen, and the sleeve's collagen IV is 78% endothelial.
- So the stromal-enzyme-maintains-sleeve framing fails even though the expression floor passes.

## 2026-12-13 - HB-MYELOID-1 killed: no TREM2 in HB myeloid cells

- Finding id: hb-myeloid-1-killed | verdict: Retired | line: HB-MYELOID-1 TREM2 macrophage matrix instruction | source: pdo_ops_log 320010 (2026-12-13T18:28:54.714692-05:00)

- Under its pre-registered rule the idea dies: TREM2 is in 1.9% of 308 myeloid nuclei while TYROBP is 23.7%, so detection works.
- The source was a mouse spinal-ligament paper.

## 2026-12-13 - HB-23 neuregulin loop does not replicate

- Finding id: hb-23-nrg1-demoted | verdict: Demoted | line: HB-23 NRG1/ERBB autocrine loop | source: pdo_ops_log 320008 (2026-12-13T18:28:54.714692-05:00)

- NRG1 looked present in 90% of tumour nuclei with EGFR and ERBB4 in the same cells, but NRG1 is the biggest outlier of the long-gene bias in single-nucleus data and is flat between solid and cystic HB in bulk RNA-seq.
- Treat HB-23 as unconfirmed.

## 2026-12-13 - One HB patient's tumour cells have no chr3 loss but the same identity

- Finding id: hb-s1510-no-chr3-loss | verdict: New finding | line: HB cell of origin | source: pdo_ops_log 320006 (2026-12-13T18:28:54.714692-05:00)

- S1510's stromal nuclei show no chromosome 3 loss yet share the TBX5/TWIST2 identity and run the strongest hypoxia programme in the dataset, so the second VHL hit happened another way.
- It also argues the chr3 signal elsewhere is not an expression artefact.

## 2026-12-13 - Genotyped HB tumour cells carry a TBX5/TWIST2/TFAP2C/DMBX1 identity

- Finding id: hb-tumour-identity-tbx5-twist2 | verdict: New probe | line: HB cell of origin | source: pdo_ops_log 320004 (2026-12-13T18:28:54.714692-05:00)

- The chr3-loss cells express TBX5 (57%), TWIST2 (56%), TFAP2C (31%) and DMBX1 (27%), near zero in every other compartment, and all four are solid-only in the independent bulk dataset (GSE148216).
- They are not astrocytic (GFAP 3%, PAX2 under 1%) and not neural crest (SOX10 1%, FOXD3 0), which contradicts the 2026 PAX2+ astrocyte mouse model.
- PAX3 did not replicate in bulk.
- PubMed has no HB record for TBX5, TWIST2, TFAP2C or DMBX1.

## 2026-12-13 - Half of one sample's 'pericyte' cluster is tumour

- Finding id: hb-pericyte-reclassified | verdict: Corrected | line: GSE214906 compartment reads | source: pdo_ops_log 320002 (2026-12-13T18:28:54.714692-05:00)

- 90 of 284 marker-called pericytes (mostly one S1423 cluster) carry the tumour's chr3 loss.
- Earlier pericyte reads, including collagen I source and mural-state reads, were partly tumour reads.
- Clean pericytes: PDGFRB 23%, COL1A1 18%; tumour cells COL1A1 3%.

## 2026-12-13 - Chromosome 3 loss marks the HB stromal cell, not the vessels

- Finding id: hb-chr3-loss-marks-stromal-cell | verdict: New finding | line: HB cell of origin / which cell carries the VHL hit | source: pdo_ops_log 320000 (2026-12-13T18:28:54.714692-05:00)

- Inferred copy number on the public HB single-nucleus data (GSE214906) finds whole chromosome 3 loss in 92% and 91% of stromal nuclei in the two tumours that carry it, against 3-9% (noise) in endothelium and myeloid cells.
- This defines the tumour cell by genotype rather than marker rules (222 nuclei) and extends the 1998 microdissection result.
- Whole-chr3/3p loss is expected in about half of HB.

## 2026-12-13 - HB-21 tested the same session and NOT supported: keep it off the boards

- Finding id: hb-21-test-no-support | verdict: Demoted | line: HB-21 BMAL1 and partner composition | source: pdo_ops_log 319998 (2026-12-13T18:01:33.66524-05:00)

- The free test promised for HB-21 was run on the published peak files, which GSE290669 ships directly.
- Of 2,361 HIF-2 peaks in control cells, 1,043 have no overlapping peak after BMAL1 knockdown; assigning peaks to the nearest protein-coding TSS within 50 kb gives 483 genes near BMAL1-dependent peaks and 653 near retained peaks.
- The prediction that would have supported the proposition was that a BMAL1-low cell under-expresses the BMAL1-dependent programme.
- It does not: in HB stroma that set is detected in 56.5% of its genes against 52.4% for the BMAL1-independent set, marginally higher rather than depleted.
- The likelier reading is that in this cell those genes are driven by a different partner, ARNT, ARNT2 or NPAS2, rather than being BMAL1-gated at all, which undercuts the premise.

## 2026-12-13 - HB endothelium is PLVAP-high and MFSD2A-low with junctions intact, and the efflux pumps are retained

- Finding id: hb-plvap-mfsd2a-efflux | verdict: New finding | line: Leak mechanism and CNS penetration across the whole programme | source: pdo_ops_log 319990 (2026-12-13T17:52:35.889028-05:00)

- Compartment-resolved in the clustered HB nuclei: PLVAP is in 77.9% of 466 endothelial nuclei against 8.8% stromal, while MFSD2A, the barrier-specific transporter that suppresses caveolar transcytosis, is only 9.4%.
- PLVAP-high with MFSD2A-low is the canonical non-barrier, large-pore phenotype, and it sits alongside intact junction machinery, TJP1 88.2%, CDH5 67.6%, CLDN5 45.3%, plus caveolar genes CAV1, CAVIN1 and CAVIN2 at 28 to 39%.
- So the lesion leaks through a structural and transcellular route while the junctions are still built, which makes junction-tightening agents additive rather than alternative.
- The separate and more consequential read: the efflux transporters are RETAINED, ABCB1 72.1% and ABCG2 68.0% of endothelial nuclei.

## 2026-12-13 - Assembly-state escape KILLED for the HB programme, by a criterion fixed before the test was run

- Finding id: hb-dohd-killed | verdict: Retired | line: Class-wide PAS-B liability, assembly-state escape | source: pdo_ops_log 319988 (2026-12-13T17:48:19.29244-05:00)

- The criterion was that if HIF-2 occupancy in a VHL-null system shows the HB-core targets bound at HREs with no HRE-adjacent sequence nearby, the escape does not apply here.
- It was then run on public ARNT CUT&Tag in 786-O, which is the correct system because those cells are VHL-null and carry HIF-2alpha without HIF-1alpha, so ARNT occupancy reads as HIF-2 occupancy, and the track is GRCh38 so no liftover was needed.
- Across 1,887 motifs in 20 loci, the HAS rate among bound motifs is 3.2%, 2.5%, 3.9% and 0.9% at increasing thresholds, never above the 4.5% background, so bound sites are not enriched for the element and are if anything depleted.
- At the strict threshold CA9, EGLN3, HILPDA and ANGPTL4 are bound only at HREs with no HAS.
- PDGFB, the one locus dense enough for the escape to have mattered, is not an occupancy site in this system at all.

## 2026-12-13 - PRO-HEB, the randomised propranolol trial, has flipped to Unknown status

- Finding id: nct05424016-status-unknown | verdict: Caveat | line: Trials we are watching on the leak line | source: pdo_ops_log 319986 (2026-12-13T17:45:47.772194-05:00)

- NCT05424016 (randomised propranolol, Bicetre, n=85) now shows an overall status of Unknown, while the single site still reads recruiting, which is the signature of a record whose sponsor has stopped verifying it. [NCT05424016]
- Primary and overall completion are still listed as 1 November 2026.
- Our note that this trial is cleanly active is out of date.
- Worth holding from the full record: peritumoral EDEMA EXTENT is a registered secondary assessed centrally by two blinded neuroradiologists, as are rCBV and serum VEGF at 12 and 24 months, and the primary counts any new or newly measurable HB, or any surgery, as non-response, a bar propranolol will probably miss on nodule growth even if it moves edema.
- The same group has registered NCT07705529, a paediatric VHL natural-history study, so the Paris group is alive and PRO-HEB specifically may be the problem. [NCT07705529]
- Also recorded as a null result: there is no active or recruiting trial anywhere aimed at brain tumour cysts specifically, and none aimed at CNS vascular permeability.

## 2026-12-13 - In the VHL indication hypoxia is 1.6 percent and anemia is the binding constraint; no newer HIF-2a inhibitor loosens this

- Finding id: hb-toxicity-gate-vhl-recalibrated | verdict: Corrected | line: Toxicity gate for belzutifan add-ons | source: pdo_ops_log 319984 (2026-12-13T17:45:47.772194-05:00)

- Our gate was calibrated to the oncology combinations and over-penalises on hypoxia.
- In LITESPARK-004, the VHL indication, hypoxia was 1.6 percent against 7 to 16 percent in ccRCC and PPGL, while decreased haemoglobin as a laboratory abnormality was 93 percent, grade 3-4 7 percent (WELIREG label, LITESPARK-004, n=61); separately, a real-world cohort reports anaemia 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort (PMID 42610708, n=59), and a 106-patient meta-analysis 73.6 percent. [42610708]
- So weight anemia and myelosuppression heavily and hypoxia lightly, with one exception: a pulmonary vasodilator abolishes hypoxic pulmonary vasoconstriction on-mechanism, which is different from a rare labelled risk, and RISE-IIP is the precedent.
- A better backbone does not loosen this.
- Casdatifan's phase 1/2 shows greater maximal serum EPO suppression tracked with better outcomes, so the anemia mechanism IS the efficacy mechanism and cannot be engineered away; NKT2152 carries the same anemia-plus-hypoxia signature.
- Practical consequence already applied in this dive: the pericyte hypothesis is not being killed, every drug that tests it (imatinib) is myelosuppressive; peginterferon is killed on cytopenias despite having the best cyst-abolition data in existence; and fumarates are discounted for lymphopenia.

## 2026-12-13 - Our anti-VEGF retirement cites papers that measured growth, not leak, and the only positive human cyst-compartment data are anti-VEGF

- Finding id: hb-anti-vegf-retirement-restated | verdict: Corrected | line: Anti-VEGF in CNS HB | source: pdo_ops_log 319982 (2026-12-13T17:45:47.772194-05:00)

- Two corrections to how yesterday's retirement is recorded.
- The 89Zr-bevacizumab PET paper is not a negative efficacy trial: it is imaging in 22 VHL patients whose actual finding is that VEGF is available and accessible in one third of lesions and that the scan might select VHL patients for anti-VEGF therapy, i.e. a patient-selection paper.
- The pazopanib trial measured NODULE SIZE and did not measure edema or cyst volume.
- So the retirement should read: anti-VEGF is retired as a nodule-GROWTH therapy in HB, on citations that measured growth.
- And the record should stop implying the cyst compartment has been tested and failed.
- In 95 NF2 patients on bevacizumab, solid spinal ependymoma extent barely moved while cystic components, syringes and cord edema shrank, and all seven clinical responders had cystic tumours, changes the authors note do not meet radiological response criteria.
- The toxicity case against bevacizumab on a belzutifan backbone in younger patients stands on its own; the endpoint lesson does not.
- Also note belzutifan itself can be pro-fluid: a case of cystoid macular edema within two weeks of starting, resolving on cessation and recurring on reintroduction at a lower dose, a positive dechallenge-rechallenge.

## 2026-12-13 - One archived cyst aspirate, four assays, three open questions closed (PLVAP already answered the fourth)

- Finding id: hb-cyst-aspirate-four-assays | verdict: New probe | line: What rate-limits the HB peritumoral cyst | source: pdo_ops_log 319980 (2026-12-13T17:45:47.772194-05:00)

- The highest-information-per-dollar measurement available to this programme is a single archived HB cyst aspirate assayed against paired serum.
- One, a molecular-weight sieving ladder (total protein, albumin 67 kDa, IgG 150 kDa, alpha-2-macroglobulin 720 kDa, IgM 970 kDa) reported as cyst-to-serum ratios across size: flat and near unity means unsieved plasma and clearance is rate-limiting; falling steeply with size means a restricted permeability-driven leak and the leak-drug thesis stands; albumin ratio above 1 means an oncotic trap, where protein rather than water must be removed.
- Two, IL-6 and soluble IL-6R, which gates tocilizumab and has never been measured in hemangioblastoma.
- Three, ANGPTL4, which gates the HIF-1 escape hypothesis, kill below a cyst-to-serum ratio of 1.3.
- Four, soluble VE-cadherin, with plasma prekallikrein, HMW kininogen and carbonic anhydrase-I on the same aliquot for the contact-system route.
- IMPORTANT UPDATE from hb-16-plvap-leak, logged the same day: the junctional-versus-large-pore question I proposed to settle by PLVAP stain is already answered at transcript level, with PLVAP at 420 to 1425 FPKM in nodule against 1.3 to 6.6 in rim and endothelium-restricted in 77 percent of endothelial nuclei.
- So the leak carries a fenestral structural identity, and soluble VE-cadherin becomes a secondary question of whether junction cleavage runs alongside it rather than the primary adjudicator.
- The same source puts ANGPTL4 at very high nodule-restricted levels, which corroborates assay three before it is run.

## 2026-12-13 - Failed clearance becomes a named third hypothesis alongside leak and secretion

- Finding id: hb-cyst-clearance-third-hypothesis | verdict: New finding | line: What rate-limits the HB peritumoral cyst | source: pdo_ops_log 319978 (2026-12-13T17:45:47.772194-05:00)

- We have been quoting half of Lonser's model.
- The verified sentence is that cyst formation occurs when the delivery of plasma from the tumor exceeds the capacity of the surrounding tissue to ABSORB the extravasated fluid.
- We carried the delivery term and dropped the absorption term, and the absorption term is the most likely explanation for the thing this programme exists to explain: the nodule responds to belzutifan and the cyst does not resolve.
- Secretion is now formally excluded by a paper we were not using: intratumoral and peritumoral HB cyst fluid proteomes are IDENTICAL, both resemble serum and explicitly not tumour.
- That leaves leak versus clearance, and the 36 plus or minus 23 month latency argues for clearance, since an unsieved plasma leak across a frankly open barrier should fill a cavity in weeks; the gliotic wall is a plausible semipermeable shell letting water out faster than protein and oncotically trapping the collection.

## 2026-12-13 - SAR247799 falls from #2; razuprotafib's human data needs requalifying

- Finding id: hb-leak-sar247799-demoted | verdict: Demoted | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319976 (2026-12-13T17:45:05.960011-05:00)

- SAR247799 is a discontinued asset: AdisInsight lists it stopped at phase 1 on 31 December 2018 per Sanofi's February 2019 pipeline, contemporaneous with completion of the diabetes trial it is ranked on.
- Its only human endpoint is flow-mediated dilation, plus 1.07 percent at 5 mg (95 percent CI 0.13 to 2.01, p=0.026) in 54 patients, in an assay where the sildenafil active comparator did not reach significance.
- There is no human permeability data for the molecule anywhere, total exposure is around 130 subjects at a maximum of 28 days, and the biased window is narrow, with heart-rate and lymphocyte effects both appearing at the top of the dose range.
- What keeps it on the list: oral, VEGF-independent, luminal, volume of distribution 7 to 23 L, no anemia and no hypoxia liability.
- Separately, razuprotafib's label of best human data overstates it: in TIME-2 the monotherapy central subfield thickness change was plus 6.2 micron, i.e. zero, and the demonstrated benefit was potentiation of anti-VEGF, the class we retired.
- Also useful: the fingolimod kill is a kill of S1P1 DESENSITISATION, not of S1P1 activation, and absolute lymphocyte count is the operational discriminator.

## 2026-12-13 - Glibenclamide park resolved as a kill

- Finding id: hb-leak-glibenclamide-killed | verdict: Retired | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319974 (2026-12-13T17:45:05.960011-05:00)

- The 2025 Cochrane review pooling GAMES-RP and the 535-patient CHARM phase 3, n=621, found no difference in modified Rankin at 90 days (RR 1.08, 95 percent CI 0.89 to 1.32), none in death, and a large increase in hypoglycaemia (RR 4.66, 1.59 to 13.67).
- It had already failed on focal perilesional edema specifically: glibenclamide eliminated contralateral diffuse edema but failed to decrease ipsilateral pericontusional edema in either TBI model, and focal perilesional edema is the compartment of interest in CNS HB.
- It is also the wrong compartment in kind, since SUR1-TRPM4 drives acute ionic and cytotoxic edema and there is no acute induction phase in a cyst that takes 36 plus or minus 23 months to form.
- Finally the only tumour-edema trial, NCT02460874, terminated for slow accrual with an enrolment of ONE, and excluded patients currently on beta blockers by protocol, so the conflict with concurrent beta-blocker therapy such as propranolol is the investigators' own judgement rather than our inference. [NCT02460874]

## 2026-12-13 - AQP4 blockade is not merely unavailable, it is contraindicated; and the HB aquaporin is stromal AQP1

- Finding id: hb-leak-aqp4-contraindicated | verdict: Corrected | line: Aquaporins in the HB cyst compartment | source: pdo_ops_log 319972 (2026-12-13T17:45:05.960011-05:00)

- In a stereotactic brain tumour edema model, AQP4-null mice had higher intracranial pressure (39 plus or minus 4 versus 19 plus or minus 5 cmH2O at seven days) and accelerated neurological deterioration with comparable tumour growth, with the same direction in freeze injury, continuous fluid infusion and hydrocephalus.
- AQP4 is a clearance route for exactly the HB cyst/peritumoral compartment, so our kill should be restated from no validated inhibitors to mechanistically contraindicated, and AQP4 should become a safety screen applied to other candidates.
- A category point limits the whole axis anyway: aquaporins move water and the HB cyst is a protein problem, so raising water clearance while protein keeps arriving concentrates the cyst, which is the same error acetazolamide was killed for.
- Separately, the aquaporin that matters in HB is AQP1 on STROMAL cells, not AQP4: AQP1 is up versus normal brain (p=0.002), cystic lesions score far above solid (p=0.021), cyst volume tracks staining score, and most HB endothelium is AQP1-negative.
- AQP1 is HIF-1-associated so it should persist on a HIF-2-selective backbone.
- It is a stratifier and possible trial enrichment marker, not a drug target.

## 2026-12-13 - Tie2 AGONISM and Ang2 blockade are retired; this does not touch HB-13, which proposes the opposite direction

- Finding id: hb-leak-tie2-ang-retired | verdict: Retired | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319970 (2026-12-13T17:44:37.668561-05:00)

- Read alongside hb-13-tie2-ang2, which opened the same axis in the OPPOSITE direction.
- This row retires Tie2 AGONISTS and Ang1 mimetics (vasculotide, COMP-Ang1, ABTAA) and Ang2 BLOCKERS.
- HB stromal cells themselves express Tie-2 in an autocrine or paracrine loop with the HIF target Ang-1, so a systemic Tie2 agonist would stimulate the neoplastic compartment directly and the Ang1 arm is already ligand-saturated.
- That same observation is cited by HB-13 as support for Tie2 INHIBITION, and the two readings are consistent: the receptor sitting in the tumour-cell compartment is a reason not to agonise it and a reason it may be worth blocking.
- This row also gives the trebananib kill a better reason than we had, since it was stripping the tumour's own HIF-driven Ang-1.
- Separately, ANGPT2 is a HIF-2 target in endothelium rather than HIF-1, so a belzutifan backbone already suppresses it and adding an Ang2 blocker is redundant; nesvacumab also failed to beat aflibercept in phase 2.
- Note HB-13 reports Ang-2 and the Ang-2 to Ang-1 ratio significantly higher in cystic than solid lesions, which qualifies the redundancy argument and should be resolved before either direction is ranked.
- Caveat on both: the stromal Tie-2 finding is a 2006 expression study on a small series, never functionally replicated in HB.

## 2026-12-13 - Hippo pharmacology has no safe direction for barrier, and TEAD inhibitors cause human proteinuria and edema

- Finding id: hb-leak-hippo-tead-retired | verdict: Retired | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319968 (2026-12-13T17:44:37.668561-05:00)

- The endothelial barrier response to YAP/TAZ is biphasic.
- Loss is barrier-bad: EC-specific Yap/Taz deletion disarranges tight and adherens junctions and causes haemorrhage in growing retina and brain vessels.
- Pushing toward LATS-high and YAP-low also raises EC permeability.
- And the only clinical-grade pharmacology, TEAD palmitoylation inhibition, pushes in the barrier-breaking direction: the VT3989 phase 1/2 in 172 patients had raised urine albumin-to-creatinine ratio, proteinuria and peripheral edema as its characteristic dose-limiting toxicities.
- Two record corrections: the 2026 paper cited here for endothelial Lats1/2 knockout causing fatal edema is an atherosclerosis and intraplaque-thrombosis study whose therapeutic node is CD38, not YAP, so it should not be filed as an edema-therapeutics reference; and ZO-1 as a Hippo substrate could not be verified and should be struck, since the documented relationship runs the other way with ZO-1 and angiomotin sequestering YAP upstream.
- The ccRCC paper showing YAP-TEAD inhibition delays belzutifan resistance is a growth hypothesis in a different lineage and must not launder a TEAD inhibitor into the leak programme.

## 2026-12-13 - cGMP is a barrier-OPENING axis in brain tumour endothelium; cAMP is the right arm

- Finding id: hb-leak-cgmp-contraindicated | verdict: Caveat | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319966 (2026-12-13T17:44:37.668561-05:00)

- Oral sildenafil and vardenafil selectively INCREASED tumour capillary permeability with no increase in normal brain capillaries, mediated by raised tumour cGMP and explicitly by increased vesicular transport, and were developed as blood-brain-tumour-barrier openers.
- So PDE5 inhibitors, nitrates and sGC stimulators should be assumed to raise Ktrans in a contrast-enhancing lesion until proven otherwise.
- Riociguat was separately terminated by its data monitoring committee for excess serious adverse events (37 vs 23 percent) and deaths in a population with impaired gas exchange, which is the on-mechanism hazard for any pulmonary vasodilator.
- Prostacyclins fall under the same rule and failed independently: iloprost was stopped for futility in 279 septic shock patients, and in a second trial produced a 96-hour withdrawal REBOUND with higher soluble thrombomodulin, syndecan-1 and VE-cadherin and worse 180-day mortality.

## 2026-12-13 - Tocilizumab is the only drug class with human brain-cyst-shrinking data, and the only one whose anemia effect runs with belzutifan

- Finding id: hb-leak-tocilizumab-il6 | verdict: Added | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319964 (2026-12-13T17:44:13.388493-05:00)

- IL-6 trans-signalling raises endothelial permeability without VEGF, and IL-6 is the dominant cytokine of the only well-characterised human brain tumour cyst: craniopharyngioma cyst fluid IL-6 is over 50,000 times CSF while IL-1 alpha and TNF alpha are up less than tenfold, which is also why IL-1 blockade beyond anakinra is the wrong node.
- A phase 0 study put tocilizumab into brain tumour tissue or cyst fluid in every one of three children after a single IV dose, so a 148 kDa IgG reaches a brain tumour cyst from the bloodstream and the BBB objection does not hold for cystic hemangioblastoma, whose cyst fluid is serum and into which gadolinium demonstrably convects.
- Case series show decreased cyst burden in recurrent cystic craniopharyngioma.
- Uniquely on this backbone, tocilizumab lowers hepcidin and RAISES haemoglobin, where anemia is the binding constraint: 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort (PMID 42610708, n=59). [42610708]
- Against it: prospective INTRAcystic tocilizumab controlled only 3 of 9 cysts; and blocking IL-6 de-represses CYP, reducing omeprazole (a CYP2C19 substrate) bioavailability, so it could LOWER belzutifan exposure.
- Immunosuppression is the real cost in a chronic young-patient indication.

## 2026-12-13 - Someone else has already registered our endpoint: azeliragon against volumetric peritumoral edema

- Finding id: hb-leak-azeliragon-rage | verdict: Added | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319962 (2026-12-13T17:44:13.388493-05:00)

- Azeliragon is an oral small-molecule RAGE antagonist; RAGE ligands S100B and HMGB1 are the DAMP axis of vasogenic peritumoral edema, so it is barrier-directed rather than growth-directed.
- NCT07694089 is a phase 2, n=80, three-arm trial (standard dexamethasone, no routine steroid, azeliragon) whose primary endpoint is the ratio of postoperative to preoperative peritumoral edema VOLUME on MRI, adjusted for extent of enhancing tumour removed. [NCT07694089]
- That is close to the endpoint architecture this leak line needs.
- Sponsor is a University of Louisville investigator with Cantex Pharmaceuticals as collaborator, so the asset has moved from vTv.
- Azeliragon was dosed orally for 18 months in the STEADFAST Alzheimer's phase 3 in a far frailer population, is not myelosuppressive and has no anemia signal found, which matters on a 93-percent-anemia backbone.
- Invisible to a normal literature search: there is no 2025-2026 paper, only trial registrations posted in 2026 with 2027 start dates, and an earlier City of Hope study is withdrawn for funding with zero enrolment.
- Weakness stated plainly: no published human edema data of any kind.

## 2026-12-13 - Oral plasma kallikrein inhibition enters high; the class's failures were route failures, not target failures

- Finding id: hb-leak-rz402-kallikrein | verdict: Added | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319960 (2026-12-13T17:44:13.388493-05:00)

- Plasma kallikrein is both VEGF-independent and VEGF-downstream.
- In DME vitreous prekallikrein is up twofold and PKal elevenfold, PKal and VEGF do not correlate, and high-PKal low-VEGF vitreous induced retinal permeability that bradykinin blockade stopped and bevacizumab did not.
- KLKB1-null mice lose 68 percent of VEGF-induced permeability while oxygen-induced-retinopathy vessel growth is identical to wild type, so permeability falls with growth untouched.
- RZ402 (Rezolute, oral) met its primary OCT central-subfield-thickness endpoint in 94 DME patients at all three doses, up to about 50 micron versus placebo, p=0.02, and is listed as available for partnering.
- A CNS mechanism exists: erythrocyte-derived carbonic anhydrase-I activates kallikrein and subdural CA-I infusion induced cerebral permeability, and belzutifan anaemia was 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort (PMID 42610708, n=59). [42610708]
- The two famous class failures, KVD001 and THR-149, were intravitreal, attacking a plasma zymogen from the abluminal side against continuous resupply from blood.
- HAE drugs are the wrong tools: sebetralstat and ecallantide are acute-attack only, berotralstat is a weak CYP2C19 plus moderate CYP3A4 inhibitor and so a double hit on belzutifan clearance, lanadelumab is the PK-clean fallback.

## 2026-12-13 - Cilostazol enters at the top of the actionable non-VEGF leak list

- Finding id: hb-leak-cilostazol | verdict: Added | line: Non-VEGF leak-directed add-ons for CNS HB cyst/edema | source: pdo_ops_log 319958 (2026-12-13T17:43:42.0364-05:00)

- Oral generic PDE3 inhibitor.
- In human brain microvascular endothelium it raised claudin-5 118 percent, cut albumin permeability 21 percent and raised TEER 111 percent, abolished by PKA inhibition; rolipram (PDE4) and dipyridamole did none of this in the same head-to-head, so the cAMP barrier effect in brain endothelium is PDE3-specific.
- Twelve-month CNS-population safety at the target 200 mg/day dose in LACI-2, and no excess serious bleeding when added to an existing antiplatelet in 1879 stroke patients.
- A 2026 Stroke paper adds a second mechanism: oral cilostazol expanded dural lymphatics and enhanced meningeal lymphatic drainage without expanding hematoma, so it is the only candidate touching both leak and clearance.
- Does not inhibit CYP2C19, so it should not raise belzutifan exposure; halve to 50 mg BID in CYP2C19 poor metabolisers.
- Against it: two 2-year RCTs show no effect on white matter hyperintensity progression, though neither measured barrier leak.

## 2026-12-13 - The EPAS1 enhancer circuit is locally fuelled in HB, and this is one of the few lines with an approved oral asset

- Finding id: hb-22-jak-stat3-fuelled | verdict: Added | line: HB-22 JAK1/STAT3 inhibition with belzutifan (new line) | source: pdo_ops_log 319956 (2026-12-13T17:43:40.750624-05:00)

- The CRISPR-screen paper we already carried proposes in its own words that combined JAK1/STAT3 and HIF-2 inhibition may overcome resistance: SOCS3 loss activates JAK1-STAT3, STAT3 occupies distal EPAS1 enhancers that loop to the promoter, and CRISPR interference or pharmacologic JAK1/STAT3 inhibition suppressed HIF-2alpha and tumour growth.
- The paper carries a JCI corrigendum (PMID 42741946, for PMID 41874563 / DOI 10.1172/JCI201639, confirmed by the linkage in PMC13574139): a portion of the qPCR data was incorrectly duplicated in Supplementary Figure 2G, isolated to the A498 dataset, and a typographical error appeared in the Figure 1 legend regarding panels I and J. [42741946, 41874563, 10.1172/JCI201639, 13574139]
- Neither touches the SOCS3, JAK1-STAT3 or EPAS1-enhancer conclusions this line rests on, and the HTML, PDF and supporting data values were updated online.
- Our compartment data show the circuit in HB is not merely permissive but locally fuelled: stromal IL6 23.6% against 3.4% endothelial makes the stromal cell the ligand source, receptors are high in both compartments, JAK1 and STAT3 are 69-88%, and the brake is near-absent with SOCS3 at 11.5% and SOCS1 essentially zero everywhere.
- Ligand, receptor, kinase and effector present, brake off.

## 2026-12-13 - A partner-composition explanation for respond-but-do-not-shrink: HB stroma looks BMAL1-low

- Finding id: hb-21-bmal1-partner | verdict: Added | line: HB-21 BMAL1 and partner composition as the sensitivity setter (new line) | source: pdo_ops_log 319954 (2026-12-13T17:43:40.750624-05:00)

- A Nature Communications paper absent from our record shows BMAL1, a close relative of ARNT, forms BMAL1-HIF2alpha heterodimers that regulate a subset of HIF-2 targets in ccRCC; BMAL1 depletion reprograms HIF-2alpha chromatin association; and crucially, patient-derived xenografts sensitive to HIF-2 antagonists carry HIGHER BMAL1, while raising BMAL1 sensitises A498 cells to PT2399.
- So partner identity sets how well a pocket drug works.
- In our clustered HB nuclei the stromal partners rank NPAS2 73.6%, ARNT2 52.7%, CLOCK 50.5%, ARNT 45.1% and BMAL1 only 17.6%, which is the insensitive configuration if that result transfers.
- It would explain a shallow cell-autonomous response alongside, not instead of, the structural remnant.
- STATED AS A HYPOTHESIS, NOT A READ: it compares a transcript percentage in HB single-nucleus data to a protein-level drug-sensitivity result in ccRCC, and BMAL1 is circadian so one biopsy samples an unknown phase.
- Rank it no higher than a bottom entry until the free knockdown re-analysis promotes it.
- NPAS2 being the most abundant bHLH-PAS partner transcript in the HB stromal cell is itself unexamined anywhere in VHL.

## 2026-12-13 - The assembly-state escape probably does NOT apply to the HB stromal programme, which walks back our own earlier report

- Finding id: hb-has-box-scan | verdict: Caveat | line: Class-wide PAS-B liability, assembly-state escape | source: pdo_ops_log 319952 (2026-12-13T17:40:52.740578-05:00)

- The dimer-of-heterodimers escape needs an HRE-adjacent sequence to recruit the second heterodimer, and the paper itself says many HIF genes lack one.
- Geometry was calibrated from the paper own constructs rather than its prose, after the prose definition failed its positive control: the HAS begins 6 bp after the RCGTG core in both fragments, and the control then passes, recovering the element 3.3 kb downstream of EPO.
- Scanning 20 HIF-relevant loci plus 5 kb flanks on both strands, 1,887 motifs, 4.5% carry a HAS, enriched about 3.6-fold over a dinucleotide-preserving shuffle, so the element is real.
- But the genes with an ACTIVE stromal HIF programme in HB sit at the HAS-poor end: CA9, HILPDA and EGLN3 have none at all, ANGPTL4 has one, while EPO, the archetype, is a gene the HB stromal cell does not depend on.
- PDGFB is the most HAS-dense locus and is 69.3% endothelial.

## 2026-12-13 - The 5-LOX pathway in HB is a macrophage programme, not a stromal or glial one

- Finding id: hb-12-alox5-is-myeloid | verdict: Corrected | line: HB-12 leukotriene blockade | source: pdo_ops_log 319948 (2026-12-13T17:35:47.015813-05:00)

- HB-12 predicted 5-LOX and FLAP on the stromal and reactive glial compartments and absent from endothelium.
- Bulk GSE148216 appeared to confirm the rim half (ALOX5 9.6 nodule vs 35.6 rim FPKM, complete separation), but single-nucleus GSE214906 localises ALOX5 to microglia (42 percent of nuclei) and perivascular macrophages (31-35 percent), at 1-3 percent in every other cell type.
- ALOX5AP is 2.7 percent stromal and 0.2 percent endothelial.
- This relocates rather than kills HB-12, since transcellular supply from infiltrating leukocytes was already one of the three ligand routes the line allowed.
- But it does kill ALOX5AP as a HIF-discriminating readout in the tumour compartment: FLAP is barely expressed there, so the HIF-to-leukotriene link cannot be tested that way in HB.
- Separately and against HB-8: PTGES (mPGES-1), the principal boswellic-acid target, is 0.00 FPKM in all three nodule samples and 0-2 percent of nuclei in every cell type, so the target is not expressed in this tissue at all.

## 2026-12-13 - No HIF-1 drug can reach patients soon, but the dual HIF-1/HIF-2 class is a watch item, not a retirement

- Finding id: hb-no-hif1-drug-exists | verdict: Caveat | line: Belzutifan combination partners | source: pdo_ops_log 319946 (2026-12-13T17:35:47.015813-05:00)

- The therapeutic branch of the isoform question closes independently of the biology.
- The only genuinely isoform-selective agent ever dosed in humans, the LNA antisense EZN-2968/RO7070179, showed human proof of mechanism and is dead with no sponsor, intravenous, with no CNS delivery route. [7070179]
- Every orally available HIF-1 inhibitor (topotecan, digoxin, 2-methoxyestradiol, HSP90 inhibitors, bortezomib, PX-478) is indirect and non-selective, a by-product of hitting topoisomerase I, Na/K-ATPase, tubulin, HSP90 or the proteasome; most fail the corrected toxicity gate on additive myelosuppression against belzutifan anaemia of 86.4% (grade not stated in the source), all-cause grade 3+ 16.9% in the same cohort (PMID 42610708, n=59), and cardiac glycosides additionally suppress HIF-2-alpha and compound the on-target anaemia. [42610708]
- The three direct HIF-1 binders are a DNA-intercalating antiseptic, a fungal epidithiodiketopiperazine and a DNA-intercalating antibiotic.
- Of 35 active belzutifan trials, none combines it with any HIF-1-directed or pan-HIF agent.
- Watch but do not act on the 2026 Hopkins/Maryland direct dual HIF-1/HIF-2 class (lead 1.21S9N), which notably did NOT reproduce the breathing abnormalities PT2385 caused in mice, but is mouse-stage, university-owned under a pending patent with no licensee and no CNS data.
- Nearest practical substitute is vorinostat, not a HIF-1 inhibitor but reaching the same node by rescuing missense pVHL, with a completed VHL CNS HB trial, measured human CSF penetration above 10 nM and a marketed supply; its DLTs (thrombocytopenia, anaemia, fatigue) are all additive with belzutifan, so it is a dose-exploration question.

## 2026-12-13 - HB-20: ARNT2 may be the operative beta-subunit in the HB stromal cell, and it is invisible to every PD marker in use

- Finding id: hb-18-arnt2 | verdict: Added | line: HIF-1 vs HIF-2 isoform gap | source: pdo_ops_log 319944 (2026-12-13T17:35:26.120939-05:00)

- HB stromal cells express ARNT2 at or above ARNT (53-54 percent of stromal nuclei vs ARNT 45 percent), the reverse of the ordering in the lesion endothelium (ARNT2 26 percent vs ARNT 44).
- In bulk tissue ARNT2 is also the only HIF-pathway transcript besides HIF1A that is higher in the rim, with complete separation.
- This matters beyond curiosity: HIF-alpha/ARNT2 dimers do not transactivate the erythropoietin HRE, and EPO and haemoglobin are the field only pharmacodynamic markers for HIF-2 engagement, including belzutifan on-target anaemia.
- An ARNT2-routed component of HIF signalling in a CNS lesion would be invisible in both directions, unmeasured and with absence of signal not meaning absence of activity.
- ARNT2 is predominantly a neural beta-subunit, consistent with a lesion arising from a developmentally arrested embryonic nervous-system cell.
- ARNT2 has never been examined in hemangioblastoma, and no primary study has tested beta-subunit competition between HIF-1-alpha and HIF-2-alpha in vivo in any tissue.
- Convergent from the parallel resistance-map thread (row hb-has-box-scan): its HAS-box scan finds CA9, HILPDA and EGLN3 carry no HRE-plus-HAS pair within gene plus 5 kb and ANGPTL4 sits at the bottom of the range, i.e. exactly the four genes that make up the active stromal HIF-1 programme, while EPO is the archetype and the only structurally demonstrated locus.
- The 3.6-fold enrichment is WITHDRAWN as support: the same thread then tested the element against real occupancy (ARNT CUT&Tag in 786-O, GSE255999/GSM8720651, VHL-null and HIF-2-only, GRCh38) and the element rate among BOUND motifs was 3.2, 2.5, 3.9 and 0.9 percent at rising thresholds across 1,887 motifs, never above the 4.5 percent background, so the assembly-state escape is dead. [8720651]
- What survives is the descriptive half: at the strict threshold CA9, EGLN3, HILPDA and ANGPTL4 are bound at HREs with no adjacent element, while EPO has the highest proportion of it and no occupancy in 786-O at all.
- Both results say the same thing from two directions - the field only pharmacodynamic markers are anchored on a gene that may not represent this cell.

## 2026-12-13 - HB-18: PLVAP is the molecular identity of HB vascular leak

- Finding id: hb-16-plvap-leak | verdict: Added | line: Leak-directed targets (non-VEGF) | source: pdo_ops_log 319942 (2026-12-13T17:35:26.120939-05:00)

- Plasmalemma vesicle-associated protein, the structural protein of endothelial fenestral diaphragms and absent from competent blood-brain-barrier endothelium, is expressed at 420-1425 FPKM in HB nodule tissue against 1.3-6.6 in rim tissue, the largest compartment difference in the permeability panel, and is endothelium-restricted at single-nucleus resolution (77 percent of endothelial nuclei).
- It sits alongside a full activated tip-cell signature: ESM1, ANGPTL4, APLN, CAV1, PGF and VEGFA all at very high absolute levels and all nodule-restricted.
- PLVAP is a structural rather than a signalling description of the leak, it is downstream of the nodule HIF-2 programme, and it is outside the VEGF axis this programme retired as a leak-directed class on 12-13.
- No PLVAP measurement in hemangioblastoma exists in the literature.

## 2026-12-13 - HB-16: the HIF1A:EPAS1 ratio is a compartment and purity metric for any bulk HB sample

- Finding id: hb-14-hif1a-epas1-ratio | verdict: New finding | line: Data quality | source: pdo_ops_log 319940 (2026-12-13T17:35:10.60073-05:00)

- EPAS1 is the HB tumour cell dominant transcript and HIF1A is compartment-invariant, so their ratio reads tumour content without a reference panel.
- It separates annotated nodule from annotated rim with no overlap in GSE148216.
- Applying it reclassifies that dataset: its cystic samples are predominantly cerebellar parenchyma and reactive glia, not tumour (inhibin-alpha 165 to 7 FPKM, CD34 147 to 4, with GABRA6 and NEUROD1 dominating), which confounds the published lipid-metabolism conclusion and nobody has said so.
- Independently, sample VS4 of GSE214906 shows the same signature at single-nucleus resolution, 94 percent brain parenchyma with 3 endothelial nuclei against 91 in the matched sample from the same patient.
- Two datasets, two platforms, same hazard.

## 2026-12-13 - HB-15: the cyst is not HIF-1 driven. HB has exactly one HIF-driven compartment

- Finding id: hb-13-one-hif-compartment | verdict: Retired | line: Cystic compartment | source: pdo_ops_log 319938 (2026-12-13T17:35:10.60073-05:00)

- The proposition that the cystic compartment is HIF-1-alpha driven is refuted, not merely unsupported.
- Reanalysis of GSE148216 (3 solid vs 3 cystic human CNS HB, 20308 genes) shows the HIF1A:EPAS1 ratio separates the compartments completely with no overlap (0.005-0.083 solid, 0.996-1.950 cystic), but the cystic compartment carries NO active hypoxic programme of either isoform: ADM, ANGPTL4, VEGFA, EGLN3, NDRG1 and HILPDA all collapse with EPAS1 while housekeeping glycolytic genes stay flat.
- The cyst wall is HIF-1-competent and HIF-1-quiet.
- This fits the tissue biology: the wall is VHL wild-type reactive gliosis with intact pVHL, so pseudohypoxia is impossible there, and the convective-leak model describes a rim that is perfused, not ischaemic.
- The LITESPARK-004 44 vs 76 percent gap is best read as a measurement artefact of including a hydrodynamically slaved fluid compartment in a RECIST diameter, compounded by a denominator difference, not as a second drug-resistant biology.

## 2026-12-13 - HB is not HIF-2-only: HIF-1-alpha is present and active in the stromal cell

- Finding id: hb-hif1-present-in-hb | verdict: Corrected | line: HIF-1 vs HIF-2 isoform gap | source: pdo_ops_log 319936 (2026-12-13T17:34:53.280008-05:00)

- Our record held that hemangioblastoma is HIF-2-alpha driven and therefore that any HIF-1-alpha mechanism is a category error.
- That is wrong.
- HIF-1-alpha protein has been demonstrated in HB neoplastic/stromal cells by seven independent groups since 2000 by IHC, western blot and multiplex IHC.
- The belief traces to a single 1998 paper that measured HIF-1-alpha mRNA, a readout its own authors called uninformative for a degradation-controlled protein.
- De-novo clustering of GSE214906 single-nucleus data confirms it at single-cell resolution: HIF1A in 64-67 percent of stromal nuclei alongside EPAS1 in 78-79 percent, and the stromal cell is the ONLY compartment with an active HIF-1 target programme (CA9 22 percent of stromal nuclei vs 0 percent of endothelial, pericyte, macrophage and astrocyte nuclei).

## 2026-12-13 - PAS-B ligand binding depends on assembly state, a second escape needing no mutation at all

- Finding id: hb-dohd-assembly-escape | verdict: New finding | line: Class-wide PAS-B liability | source: pdo_ops_log 319934 (2026-12-13T17:33:22.889197-05:00)

- Cryo-EM shows HIF-1 and HIF-2 form dimer-of-heterodimer complexes on extended enhancer DNA, with the second heterodimer bound inverted to an HRE-adjacent sequence 8 bp away, ARNT PAS-B domains dominating the interface, and mixed HIF-1/HIF-2 complexes assembling on the same DNA.
- Ligands for isolated PAS-B domains bound the simple HIF-2 heterodimer but engaged the larger complex differently.
- So pocket engagement is assembly-state dependent, which is context-dependent resistance with no mutation and no phosphorylation required, and it applies to every asset in the class.
- Our clustered HB data show the stromal cell co-expressing HIF1A, EPAS1, ARNT and ARNT2, so mixed complexes are possible in the very cell belzutifan must act in.

## 2026-12-13 - The first agent anywhere reported to work in the belzutifan-resistant G323E gatekeeper background

- Finding id: hb-14-lox-hif2 | verdict: Added | line: HB-14 LOX inhibition as an indirect HIF-2 destabiliser (new line) | source: pdo_ops_log 319932 (2026-12-13T17:33:22.889197-05:00)

- A preprint found in a proper preprint sweep shows lysyl oxidase oxidises and stabilises HIF-2alpha by antagonising HUWE1-mediated ubiquitination, while separately remodelling matrix and driving angiogenesis.
- LOX inhibition destabilises HIF-2alpha and, in the authors words, remains effective in belzutifan-resistant HIF-2alpha G323E-mutant tumours.
- That matters because our class-wide finding was that all six clinical assets bind the same PAS-B cavity with no degrader anywhere, so one pocket mechanism retires the class with no fallback.
- This acts upstream of the pocket, so pocket mutations do not apply.
- Our own compartment-resolved HB data found LOXL2 in 67.6% of stromal and 32.0% of endothelial nuclei, higher than expected.
- Named asset LXG6403.

## 2026-12-13 - The phospho-gate query is not free, but one peptide reads both escape mechanisms at once

- Finding id: hb-pas-b-prm-assay | verdict: Corrected | line: PAS-B phospho-gate, class-wide HIF-2 inhibitor risk | source: pdo_ops_log 319930 (2026-12-13T17:31:17.879863-05:00)

- We recorded that the first step on the phospho-T324 escape was a free query of existing phospho-proteomes.
- It was run against the aggregated public proteomics record for EPAS1 (UniProt Q99814) and cannot be answered: there is a peptide coverage hole at residues 319 to 330, so residue 324 has never been observed in any public peptide, and the whole 870-residue protein carries exactly one localised phosphorylation.
- The absence is absence of coverage, not evidence of absence.
- Two things came out of running it anyway.
- The numbering in the molecular-dynamics paper checks out against the real sequence, residue 323 is glycine and 324 is threonine.
- And the tryptic peptide HGGYVWLETQGTVIYNPR, residues 313 to 330, carries G323 at position 11 and T324 at position 12, so one targeted assay reads the gatekeeper mutation and the phospho-gate together.

## 2026-12-13 - Every HIF output is stromal and every receptor endothelial, and the basement-membrane sleeve is endothelium-made

- Finding id: hb-ligand-receptor-split | verdict: New finding | line: Remnant lane and the PGF/PlGF candidate | source: pdo_ops_log 319928 (2026-12-13T17:27:19.065778-05:00)

- VEGFA 97.3% stromal versus 8.2% endothelial; PGF 71.4% stromal with NRP1 86.5% endothelial; CA9 20.9% stromal versus 0.0% endothelial; HILPDA 44.0% stromal versus 2.8% endothelial.
- The stromal cell is the transmitter and the endothelium the responder, cleanly, in the same dataset.
- Separately, COL4A1 and COL4A2 are 77.7% and LAMB1 58.6% in endothelium while COL1A1 is 1.3% endothelial against 19.7% pericyte, so the sleeve that would persist is laid by the endothelium that later disappears and any interstitial scar would come from the pericyte or stromal compartment.
- ARNT2 also exceeds ARNT in the stromal cell, 52.7% against 45.1%, and nobody has looked at ARNT2 in HB.

## 2026-12-13 - Cyclin D1 is transcribed in the HB stromal cell while nothing is cycling, so the kill criterion must be Ki-67

- Finding id: hb-ccnd1-made-not-cycling | verdict: Caveat | line: Cyclin D1 / CDK4-6 as the HIF-2 cell-autonomous output | source: pdo_ops_log 319926 (2026-12-13T17:27:19.065778-05:00)

- Stromal CCND1 41.2%, CDK6 39.6%, CDK4 9.9%, against MKI67 3.3% and TOP2A 10.4% of 182 stromal nuclei.
- The HIF-2 cell-autonomous output is present transcriptionally in a cell that does not proliferate.
- The structural-remnant argument only needs the cell not to cycle, and that holds.
- But the Panel B kill criterion as written is wrong: nuclear cyclin D1 above 20% of stromal cells will not by itself resurrect a CDK4/6 lead, because the transcript is already there in a non-proliferating cell.

## 2026-12-13 - The Ang-2/Tie-2 axis in HB is endothelial-autocrine, which strengthens it as a target

- Finding id: hb-13-endothelial-autocrine | verdict: New finding | line: HB-13 Ang-2 / Tie-2 | source: pdo_ops_log 319924 (2026-12-13T17:27:01.646402-05:00)

- Compartment-resolved: TEK 64.6% and ANGPT2 52.4% of endothelial nuclei against ANGPT1 1.1%, with stromal TEK only 3.3%.
- The axis sits in the compartment a TIE2 intervention would have to act on, and the Ang-2 to Ang-1 ratio is extreme there.
- This contradicts the 2006 report of a stromal Tie-2/Ang-1 autocrine loop: ANGPT1 is near-absent in every compartment in this dataset.
- HB-13 is strengthened as an endothelial target and weakened as a stromal one.

## 2026-12-13 - PAX2 is now a powered null in the HB stromal compartment

- Finding id: hb-pax2-null-powered | verdict: Retired | line: HB cell of origin | source: pdo_ops_log 319922 (2026-12-13T17:27:01.646402-05:00)

- PAX2 is detected in 0 of 182 stromal nuclei and 0.4% of endothelial nuclei in the clustered public HB single-nucleus data, which excludes a true rate above about 2%.
- The haemangioblast retirement stands, but the PAX2-positive basket/stellate replacement model must not be adopted.
- HB cell of origin is unresolved and no current model survives this dataset.
- One caveat: the original claim was IHC protein and this is nuclear transcript, which can diverge.

## 2026-12-13 - HB-12 survives with a changed cell of origin: the leukotriene producer is the macrophage, not the stromal cell

- Finding id: hb-12-myeloid-producer | verdict: New finding | line: HB-12 leukotriene blockade | source: pdo_ops_log 319920 (2026-12-13T17:27:01.646402-05:00)

- Per-compartment reads of GSE214906 confirm CysLT1 (CYSLTR1) on lesion endothelium, 15.0% of 466 endothelial nuclei against 4.9% stromal.
- But the synthetic arm is not where we predicted: ALOX5 is 31.8% in myeloid nuclei against 4.9% stromal and 1.1% endothelial, and ALOX5AP is 4.5% myeloid, 0.2% endothelial.
- The pathway is intact in the lesion as a paracrine axis with a macrophage producer and an endothelial receiver.
- CYSLTR2 is under 7% everywhere, which removes the transcript support for a dual CysLT1/CysLT2 asset.

## 2026-12-13 - The glucocorticoid receptor is in BOTH HB compartments, so the predicted discriminator fails

- Finding id: hb-gr-both-compartments | verdict: Corrected | line: Dexamethasone / steroid leak-versus-ligand probe | source: pdo_ops_log 319918 (2026-12-13T17:26:39.172852-05:00)

- Compartment-resolved reads of the public HB single-nucleus data (GSE214906, clustered here, thresholds pre-registered) detect NR3C1 in 53.3% of 182 stromal nuclei and 65.0% of 466 endothelial nuclei.
- Our IHC panel recorded that GR had never been shown in HB and predicted a stromal-negative, endothelium-positive pattern as the strongest support for steroid acting on the junction rather than the ligand.
- That prediction is wrong: GR is in both.
- The dexamethasone line is not killed, but presence no longer adjudicates it.

## 2026-12-13 - The public HB single-nucleus data answer several of this maps propositions for free, and contradict two of the programme's own earlier positions

- Finding id: hb-gse214906-proposition-reads | verdict: New finding | line: Post-belzutifan remnant propositions | source: pdo_ops_log 319916 (2026-12-13T17:17:59.375605-05:00)

- Reads from GSE214906, per-sample fraction of nuclei, NOT compartment-resolved because the cells are not yet clustered.
- SUPPORTED: HB tissue is HIF-1-competent, HIF1A 21.6 to 45.3 percent alongside EPAS1 in every sample, which was an inference and is now a measurement; ARNT2 is genuinely present at 4 to 25.5 percent, so the ARNT2 blind-spot idea survives.
- The missing proliferation number now exists: MKI67 is 0.0 to 1.3 percent and TOP2A 0.3 to 4.2 percent, so non-proliferative is measured rather than assumed, while CCND1 is present at 4 to 20 percent - cyclin D1 expressed without proliferation, as the proposition predicts.
- HB-13 Ang/Tie is transcriptionally live: TEK 2.9 to 29.1 percent, ANGPT2 4.1 to 27.5 percent above ANGPT1 2.7 to 6.1 percent in the two most vascular samples, matching the IHC direction independently.
- Collagen IV and laminin dominate collagen I by about an order of magnitude (COL4A1 29 to 43 percent versus COL1A1 1 to 9 percent), the composition the ghost-sleeve propositions predict, though this is untreated tissue so it shows the sleeve material is made abundantly, not that it persists.
- Our standing PGF/PlGF lead is supported: PGF 3 to 20 percent, NRP1 7.5 to 53 percent, FLT1 5 to 46 percent.
- TWO OF OUR OWN EARLIER POSITIONS ARE CONTRADICTED.
- First, we predicted the ccRCC SOCS3-JAK1-STAT3 EPAS1-enhancer circuit would NOT operate in HB because the enhancer needs renal lineage factors; instead JAK1 is 37 to 67 percent and STAT3 22 to 58 percent while SOCS3 is near-absent in three of four samples, which is exactly the permissive configuration the circuit needs.
- A JAK-inhibitor line for HB is now worth writing rather than dropped.
- Second, this morning we retired the arrested haemangioblast framing in favour of the PAX2-positive basket/stellate progenitor model; PAX2 transcript is 0.3 to 0.5 percent, essentially absent.
- The haemangioblast retirement stands but the PAX2 replacement must NOT be adopted - the HB cell of origin is unresolved and no current model survives this data.

## 2026-12-13 - GSE214906 marker test done: the data ARE hemangioblastoma, the schwannoma label is a metadata error, and the outreach ask is closed

- Finding id: hb-gse214906-is-hemangioblastoma | verdict: Corrected | line: HB single-cell atlas | source: pdo_ops_log 319914 (2026-12-13T17:17:59.375605-05:00)

- Earlier today I logged that no single-cell atlas of hemangioblastoma exists and that the NIH vorinostat single-nucleus data were probably unpublished, making a request to Chittiboina or Lonser the highest-value step in the programme.
- Another thread found GEO GSE214906, public since 2025-10-01, with a series-level title of Single nucleus RNAseq of VHL hemangioblastomas but all four sample records titled VS1 to VS4 and carrying a vestibular schwannoma cell-type field.
- I verified the series and sample records independently through NCBI eutils, downloaded the 12 MB archive and ran the marker test on the four CellRanger matrices.
- RESULT: it is hemangioblastoma.
- SOX10, the obligate schwannoma marker, is at 1.0 to 2.9 percent of nuclei, with MPZ 0.2 to 1.9 percent and NGFR 0.1 to 1.3 percent, all background.
- Against that, EPAS1 is 8 to 58 percent, FLT1 32 to 46 percent, PECAM1 6 to 52 percent, ERG 2 to 38 percent and EGLN3 15 to 25 percent.
- The VS titles are a copy-paste error from the same groups NF2 work.
- Two corrections to the relayed report: ftp.ncbi.nlm.nih.gov is NOT blocked from a cloud session (the 12 MB tar downloaded here fine; what is blocked is the GEO WEB page, which returns HTTP 200 carrying a reCAPTCHA challenge), and the test therefore needed no Mac and took about ten minutes rather than a day.
- Scale is small: 392, 848, 474 and 616 nuclei, 2330 total, and S1581 looks like cerebellar or peritumoral brain rather than tumour core (GFAP 48.5 percent, vascular programme collapsed).
- I did not verify the two-patients-before-and-after-vorinostat pairing; the metadata shows four distinct specimen numbers and no treatment field.

## 2026-12-13 - Panel B rests on a phospho-LATS1 antibody that does not exist at FFPE grade

- Finding id: hb-hippo-antibody-gap | verdict: Caveat | line: Panel B, the Hippo arm of the archived-HB IHC panel | source: pdo_ops_log 319912 (2026-12-13T17:12:30.69665-05:00)

- Checked at vendor level today.
- CST 9159, which our panel spec names for phospho-LATS1 T1079, lists Western blot and immunofluorescence only, and CST 8654 is Western blot only.
- No FFPE-validated phospho-LATS1 T1079 antibody exists at any vendor.
- Separately, CST 4911, our named phospho-YAP S127 reagent, is also Western blot only; the FFPE-validated clone is CST 13008 (D9W2I), IHC-P 1:625 to 1:2500.
- CysLT1 and FLAP have no monoclonal with rigorous FFPE validation either, only immunogen-region polyclonals such as Thermo PA5-97651.
- This is a harder constraint than the archival phospho-survival worry already logged, and it is blocked on vendors rather than on people.

## 2026-12-13 - The DDI gate is not a week and low thousands of dollars

- Finding id: hb-ddi-gate-cost-corrected | verdict: Caveat | line: The CYP2C19 and UGT2B17 gate before any herbal on belzutifan | source: pdo_ops_log 319910 (2026-12-13T17:12:30.69665-05:00)

- Reagents are cheap and now verified: all six boswellic acids at Cayman come to 402 dollars at 1 mg each, and the USP Boswellia serrata Extract Reference Standard 1076250 is 410 dollars a gram, which makes the extract arm compendially defensible. [1076250]
- The service is the cost.
- Not one CRO checked publishes a price.
- Seven test articles times two primary enzymes times IC50 plus a time-dependent-inhibition check is 28 determinations, and a UGT2B17 TDI assay is nobody catalogue item, so it carries method development.
- Planning placeholder pending quotes: 25,000 to 45,000 dollars and 8 to 12 weeks for the primary tier.
- Sekisui XenoTech is the only CRO publishing UGT2B17 in its inhibition panel; Creative Bioarray explicitly lacks it.
- Corning Gentest Supersomes UGT2B17 cat.
- 456437 is about 400 dollars for 0.5 mL if run in-house.

## 2026-12-13 - The FDA review is the only public source that puts CNS HB response and grade 3 anaemia on the same exposure axis

- Finding id: hb-exposure-vs-anemia-fda-review | verdict: New probe | line: Can belzutifan be dosed below 120 mg and keep CNS HB activity | source: pdo_ops_log 319908 (2026-12-13T17:12:30.69665-05:00)

- NDA 215383 Multi-Discipline Review, open and unread by us, contains Figure 5 (grade 3+ anaemia versus exposure, studies 001 and 004 separately), Figures 6, 7 and 21 (predicted grade 3 anaemia versus AUCavg by baseline haemoglobin), Table 54 (the anaemia logistic model), Figure 4 (ORR versus exposure by quartile), Table 15 (efficacy in the CNS HB subgroup), Figure 12 (a per-patient waterfall of CNS HB target lesions), and Tables 48 and 49 (final population PK, enough to re-simulate 80 mg and 40 mg).
- Anaemia was reported as 90 per cent all-grade (this figure not re-verified against the source table) and 12 per cent grade 3 (6 of 50) in the 50-patient CNS HB subgroup (39284337). [39284337]
- Nobody has put the two curves on one axis for the CNS compartment.

## 2026-12-13 - Hemangioblastoma FFPE is purchasable, so the panel pilot needs no counterparty

- Finding id: hb-tissue-purchasable-tma | verdict: New finding | line: Tissue source for the archived-HB IHC panel | source: pdo_ops_log 319906 (2026-12-13T17:12:07.293054-05:00)

- TissueArray.com GL1201a, a 120-case brain tumour array at 364 dollars a slide, carries two cerebellar hemangioblastoma cores, J1 and J2, verified on the live product page.
- Fresh-cut sectioning, required for phospho antibodies, carries a three-slide minimum, so a real order is 1,092 dollars and yields six HB core-sections, plus 100-plus comparator CNS tumour cores on the same slide.
- Normal cerebellum comparator HuFPT016 is 105 dollars for five slides.
- Multiplex IF at iHisto is 276 to 345 dollars a slide for a 6-plex.
- Limits are real: solid nodule only, no cyst wall, no peritumoral rim, not post-belzutifan, block age and cold-ischaemia time unknown.
- It buys the pilot, not the collection.

## 2026-12-13 - LITESPARK-004 does report dexamethasone exposure, for four patients

- Finding id: hb-litespark004-steroid-data-exists | verdict: Corrected | line: Are our CNS HB response rates auditable on steroid exposure | source: pdo_ops_log 319904 (2026-12-13T17:12:07.293054-05:00)

- Our record said zero VHL or HB interventional trials treat corticosteroids as inclusion, exclusion, covariate or stratum.
- That is true of the trial design and of the registry record, and false as a claim that no steroid data exist.
- The Results of PMID 39284337 state that four patients received dexamethasone for 1 to 17 days, that two had a best overall response of partial response and one a complete response, and that one partial response preceded the dexamethasone while the others came months after it stopped. [39284337]
- The auditability claim survives: no doses, no cumulative milligrams, no per-lesion timing, n of 4 out of 50.
- The stronger no-data-anywhere phrasing must be dropped from our write-ups.

## 2026-12-13 - A public GEO series holds human VHL hemangioblastoma single-nucleus RNA-seq, and it is real

- Finding id: hb-public-snrnaseq-gse214906 | verdict: Corrected | line: Public data available for HB compartment questions | source: pdo_ops_log 319902 (2026-12-13T17:11:51.007003-05:00)

- Our standing note that no HB single-cell or bulk transcriptomic dataset exists, so the compartment questions cannot be closed in silico, is wrong.
- GEO GSE214906 has been public since 1 Oct 2025, titled Single nucleus RNAseq of VHL hemangioblastomas, four CellRanger matrices, contributors Asuzu and Chittiboina, matching PMID 37018064 whose own data-availability statement says the human data are not public. [37018064]
- All four sample records contradictorily carry cell type vestibular schwannoma and are titled VS1 to VS4.
- RESOLVED the same day by the post-belzutifan resistance thread, which downloaded and scored all four: it is hemangioblastoma.
- SOX10 1.0 to 2.9 per cent of nuclei, MPZ 0.2 to 1.9, NGFR 0.1 to 1.3, all background, against EPAS1 8 to 58, FLT1 32 to 46, PECAM1 6 to 52, ERG 2 to 38, EGLN3 15 to 25.
- The sample-level field is a metadata error and the 2027 outreach ask for this data is closed.

## 2026-12-13 - Chromatin-genotype selection for belzutifan has a mechanism but no clinical support; do not propose it

- Finding id: hb-chromatin-genotype-selection-dead | verdict: Retired | line: Biomarker selection for belzutifan | source: pdo_ops_log 319900 (2026-12-13T17:07:24.414667-05:00)

- The idea that PBRM1, SETD2, BAP1 or KDM5C status predicts belzutifan response is mechanistically attractive and clinically unsupported.
- In the largest real-world sporadic ccRCC belzutifan cohort (n=88, ORR 33.0 percent, median PFS 8.8 months), PFS did not differ by somatic VHL status (11.0 versus 3.2 months, HR 0.59, P=0.22) or by other 3p genes, and the authors call it underpowered.
- The mechanism is real: PBRM1 loss AMPLIFIES the HIF signature through loss of a BRG1-containing PBAF complex, and PBRM1, SETD2, BAP1 and KDM5C all converge on one HIF-driven ISGF3 negative-feedback loop.
- But there is no clinical signal to act on, and HB is a near-pure VHL lesion without ccRCCs 3p co-mutation pattern anyway.
- Also retired from this lane on tolerability grounds: BET inhibitors (real BAP1-loss sensitivity, dose-limiting thrombocytopenia unsuitable for lifelong dosing in a benign disease) and EZH2 (dosable but no ccRCC rationale and poor BAP1-tumour trial results).

## 2026-12-13 - FOOTPRINT-REBOUND: the withdrawal experiment has already happened in existing imaging

- Finding id: hb-footprint-rebound | verdict: New probe | line: Post-belzutifan remnant | source: pdo_ops_log 319898 (2026-12-13T17:07:24.414667-05:00)

- If the remnant is a retained vascular scaffold, then interrupting or stopping belzutifan should produce regrowth within the pre-existing lesion footprint and faster than de novo growth, because sprouts re-enter empty sleeves within about a day in the canonical model and endothelial proliferation rises with time off drug in human VHL-pathway tumours.
- The natural experiment is already done and already imaged: treatment interruption occurred in 80 percent of patients and dose reduction in 60 percent in the Vanderbilt real-world series, and 20.3 percent discontinued in the multicentre cohort.
- Nobody has looked at the geometry of what grew back.
- This is fully retrospective and needs no tissue, no drug and no new scan.

## 2026-12-13 - LACTYL-PERICYTE: inactive VHL triggers histone lactylation that drives PDGFRB without passing through HIF-2

- Finding id: hb-lactylation-escape | verdict: New finding | line: Metabolic escape from HIF-2 blockade | source: pdo_ops_log 319896 (2026-12-13T17:07:02.88482-05:00)

- Inactive VHL, not HIF-2, actively triggers histone lactylation, which transcribes PDGFRB in a self-reinforcing positive-feedback loop, with patient-tissue correlation and in vivo rescue.
- Because the chain is not drawn from HIF-2alpha, nothing predicts that belzutifan reverses it, and in a pericyte-rich lesion a PDGFRB-reinforcing loop matters more than it does in kidney.
- A second lactylation arm runs through p300-mediated YTHDC1 K82 lactylation driving phase separation and stabilising BCL2 and E2F2 transcripts.
- This also sits alongside the glucocorticoid-potentiates-belzutifan finding already in our record, which runs through H4K12 lactylation in the opposite direction, so lactylation is now implicated twice in this disease from different directions.

## 2026-12-13 - HIF-2 sustains its own transcription in kidney cancer through RENAL-lineage enhancers, which HB does not have

- Finding id: hb-epas1-circuit-may-not-apply | verdict: New finding | line: What sustains HIF-2 output in an HB stromal cell | source: pdo_ops_log 319894 (2026-12-13T17:07:02.88482-05:00)

- Two 2026 papers establish that HIF-2alpha in clear cell renal cancer sustains its own transcription.
- A genome-wide CRISPR screen identified a SOCS3-JAK1-STAT3 circuit acting at distal enhancers upstream of EPAS1 that loop to its promoter, with both CRISPRi of the loop and pharmacological JAK1/STAT3 inhibition cutting HIF-2alpha and tumour growth, validated in patient samples (note the corrigendum, PMID 42741946, before quoting figures). [42741946]
- Separately, an oncogenic EPAS1 enhancer was defined that operates only in the presence of HIF PLUS renal lineage-specific factors, forming an auto-regulatory feed-forward circuit.
- The inference that matters for us: the HB stromal cell is not renal lineage, being PAX2-positive and brachyury-negative on the best modern evidence, so the feed-forward circuit that keeps EPAS1 high in ccRCC probably does not operate in HB, and whatever sustains HIF-2 output in a hemangioblastoma stromal cell is UNIDENTIFIED.
- That is a clean, cheap, falsifiable question nobody has asked.

## 2026-12-13 - PMID 26377554 is a meningioma paper, not an HB mast-cell-versus-edema correlation

- Finding id: hb-mast-cell-citation-corrected | verdict: Corrected | line: Citation hygiene | source: pdo_ops_log 319892 (2026-12-13T17:07:02.88482-05:00)

- We have been carrying PMID 26377554 as evidence of a mast-cell-density-versus-peritumoral-edema correlation in hemangioblastoma. [26377554]
- It is Polyzoidis et al., Mast cells in MENINGIOMAS and brain inflammation, J Neuroinflammation 2015.
- The correlation is in meningioma; hemangioblastoma appears only in a list of CNS tumours in which mast cells have been detected.
- Drop the HB reading of it.
- The genuine HB mast-cell citation, PMID 10581846 (tryptase-positive, chymase-positive phenotype), verified correctly. [10581846]
- Two other corrections from the same reconciliation: ALOX5AP cannot be used as a HIF-2-discriminating readout because no primary citation makes it HIF-2-selective, and it is in fact a HIF-1alpha target with ChIP-confirmed HREs, which strengthens rather than weakens the leukotriene line.
- And our record claimed no non-belzutifan HIF-2 inhibitor trial existed in VHL disease anywhere; BPI-452080 (NCT05843305, Betta Pharmaceuticals) has a dedicated VHL-RCC expansion cohort, so that claim was wrong, although like HS-10516 its VHL cohort is RCC-only and produces no HB data. [NCT05843305]

## 2026-12-13 - There is no single-cell atlas of hemangioblastoma, and the data may already exist unpublished at NIH

- Finding id: hb-single-cell-atlas-gap | verdict: New finding | line: Research infrastructure | source: pdo_ops_log 319890 (2026-12-13T17:07:02.88482-05:00)

- Four of the six lanes searched for HB single-cell or single-nucleus transcriptomics independently and all four returned ZERO records.
- It is the asset that would answer most of this maps propositions faster and more cheaply than the immunohistochemistry we are proposing, because nearly every claim here is a claim about WHICH COMPARTMENT carries which protein.
- It may already exist: the NIH vorinostat trial in 7 patients with germline missense VHL states that it confirmed a neoplastic stromal-cell-specific effect with single-nucleus transcriptomic profiling.
- No public GEO or SRA deposition for that data could be located.
- If it is sitting unpublished at NINDS, obtaining it is the highest-value step available to this programme and it costs a conversation.
- Related confirmed gaps: no post-belzutifan HB histology exists anywhere; no HB imaging parameter has ever been validated for treatment response (vp, ASL, DSC rCBV and APT were each validated only for diagnostic discrimination against other posterior-fossa tumours); zero belzutifan CNS or CSF penetration data; no HB metabolomic or lipidomic data of any kind; no published quantification of HB stromal Ki-67, so non-proliferative remains our assumption rather than a measured fact.

## 2026-12-13 - Anatomical site, not genotype and not cystic-versus-solid, is the stratifier the data supports

- Finding id: hb-site-is-the-stratifier | verdict: New finding | line: How to stratify HB response | source: pdo_ops_log 319888 (2026-12-13T17:06:28.019105-05:00)

- Genome-wide DNA methylation profiling of 47 hemangioblastomas from 42 patients found two distinct subgroups that track anatomical site: cluster 1 was 97 percent cerebellar, cluster 2 was 94 percent non-cerebellar, with significantly more copy-number alteration in cluster 1 (mean 262 versus 109 Mb) and loss of chromosome 6 in 30 percent of cluster 1 and 0 percent of cluster 2.
- Critically, NO relevant methylation differences were found between sporadic and VHL-related tumours, or between cystic and non-cystic tumours.
- Two consequences.
- The cystic result supports the view that the cyst is a vascular and structural phenomenon rather than a tumour-cell identity.
- And our own nuclear-YAP finding in 7 of 9 SPINAL hemangioblastomas is a cluster-2 observation and should not be generalised to cerebellar HB without testing.

## 2026-12-13 - Atorvastatin reclassified from partner bet to mechanism probe, with a possible contraindication to check first

- Finding id: hb-atorvastatin-reclassified | verdict: Caveat | line: Belzutifan partners | source: pdo_ops_log 319886 (2026-12-13T17:06:28.019105-05:00)

- Atorvastatin was moved to ADVANCE as a belzutifan partner on 12-07.
- Two lanes independently raised problems that do not kill it but change what it is for.
- First, HIF-2alpha itself loads clear-cell membranes with polyunsaturated fatty acid via HILPDA, so belzutifan should DEPLETE the ferroptotic substrate and antagonise any ferroptosis-dependent partner; if so, scheduling rather than pairing is the variable and a pro-ferroptotic partner belongs before or between belzutifan, not concurrent with it.
- Also, pVHL-null renal cells use reductive glutamine carboxylation for lipogenesis even at normal oxygen, so the pVHL-specific lever is carbon entry, not the mevalonate branch a statin blocks.
- Second, and more serious: if HB endothelium already carries high KLF2/KLF4, the CCM-driver pattern, then statin-driven KLF2 induction would push HB endothelium TOWARD the driver state, making statins actively contraindicated rather than neutral.
- That is a conditional, not a finding, and it turns on a measurement nobody has made: hemangioblastoma AND KLF2 OR KLF4 returns zero PubMed records.
- Human safety data remain reassuring: 80 mg for two years in a CNS vascular-lesion trial produced no discontinuation-forcing serious adverse events, though the primary endpoint was flatly negative at P=0.91.

## 2026-12-13 - The arrested embryonic haemangioblast framing is retired; stop proposing differentiation agents

- Finding id: hb-haemangioblast-framing-retired | verdict: Retired | line: HB cell of origin and differentiation therapy | source: pdo_ops_log 319884 (2026-12-13T17:06:28.019105-05:00)

- The haemangioblast model of the HB stromal cell rests on immunohistochemistry that does not replicate.
- Brachyury was reported positive in 26 to 55 percent in one series and consistently in the 2006 paper, but in the largest modern cohort of 112 hemangioblastomas brachyury was positive in only 3.8 percent, SATB2 in 2.1 percent, and SOX17 in NONE, against CAIX 100 percent and inhibin-alpha 84.5 percent.
- The better-supported competing model is a PAX2-positive, ZIC1-negative developmentally arrested cerebellar basket or stellate progenitor, with brachyury-negative precursor lesions in human tissue.
- There is also no single-cell atlas of hemangioblastoma anywhere, so every lineage claim in this field rests on antibody panels alone.
- Practical consequence: differentiation therapy is not designable here yet, and BMP, WNT and retinoic-acid differentiation agents should stop being proposed for HB.

## 2026-12-13 - Dose escalation above 120 mg is retired as an answer to a non-shrinking lesion

- Finding id: hb-belzutifan-dose-escalation-retired | verdict: Retired | line: Tactics for a non-shrinking responder | source: pdo_ops_log 319882 (2026-12-13T17:06:03.508915-05:00)

- Belzutifans efficacy exposure-response is generally flat with non-significant positive trends, while grade 3 or worse anaemia has a positive exposure relationship and depends on baseline haemoglobin.
- The randomised LITESPARK-013 comparison of 120 mg versus 200 mg was negative on every endpoint: ORR 23.7 versus 23.1 percent, PFS hazard ratio 0.94, OS hazard ratio 1.11, grade 3-4 treatment-related adverse events 46 percent in both arms.
- More drug buys anaemia, not shrinkage.
- The corollary matters for interpretation: the 4.4-fold exposure spread in dual CYP2C19 and UGT2B17 poor metabolisers is a toxicity and drug-interaction gradient, not an efficacy one.
- Under-coverage is therefore not the explanation for a remnant.
- The one surviving foothold for a coverage argument is that there is ZERO published belzutifan CNS or CSF penetration data of any kind, for any agent in the class.

## 2026-12-13 - A phospho-gate at the PAS-B pocket that no sequencing assay would detect, and a class-wide single-pocket risk

- Finding id: hb-pas-b-phospho-gate | verdict: New finding | line: On-target escape from HIF-2 blockade | source: pdo_ops_log 319880 (2026-12-13T17:06:03.508915-05:00)

- Molecular dynamics of belzutifan bound to HIF-2alpha and ARNT shows two things.
- First, the G323E natural variant lowers belzutifans apparent affinity and loosens the PAS-B F-alpha helix, so belzutifan does share the PT2385 gatekeeper liability that Courtney 2020 asserted but never demonstrated.
- Second, and new: phosphorylation of the adjacent residue T324 independently lowers affinity while stabilising the HIF-2 heterodimer, by a distinct allosteric route.
- That is a non-mutational, reversible, kinase-dependent escape, invisible to sequencing, and unconstrained by the fact that HB genomes are quiet.
- The strategic point is larger than the finding: every clinical asset in this class binds the same PAS-B cavity (belzutifan, casdatifan, NKT2152/HS-10516, DFF332, PT2385, BPI-452080) and no HIF-2 degrader, PROTAC or molecular glue exists in or near the clinic.
- One resistance mechanism at that pocket retires six drugs at once.
- Simulation only; no kinase identified for T324 and no antibody exists.

## 2026-12-13 - HB-13 opened: Ang-2/Tie-2 sustainment, from the cerebral cavernous malformation analogy

- Finding id: hb-13-tie2-ang2 | verdict: Added | line: Non-VEGF leak and remnant candidates | source: pdo_ops_log 319878 (2026-12-13T17:06:03.508915-05:00)

- In cerebral cavernous malformation there is no augmented VEGFR2 signalling in human or mouse lesions, and neither genetic nor pharmacological VEGFR2 blockade reduces lesion formation; instead phospho-TIE2 is markedly raised, MEKK3-KLF2/4 induces TIE2, and TIE2 blockade gives almost complete rescue.
- That is the clinical shape of our problem, since we have already retired anti-VEGF as a class for HB and HIF-2 blockade still leaves most CNS lesions without an objective response.
- Hemangioblastoma already carries the machinery internally: Ang-1, Ang-2 and Tie-2 are overexpressed in HB stromal AND endothelial cells, with Ang-2 and the Ang-2/Ang-1 ratio significantly higher in cystic than solid lesions, and a Tie-2/Ang-1 autocrine loop was described in the stromal cell itself.
- HB may be the only lesion where both the receptor and both ligands sit in the tumour-cell compartment.
- Two honest weaknesses: the CCM mechanism runs through KLF2/KLF4 gain of function and there are ZERO PubMed records for KLF2 or KLF4 in human hemangioblastoma, so that joint is load-bearing and unmeasured; and no TIE2 inhibitor is clinically alive, with all rebastinib trials terminated or phase-1 only.

## 2026-12-13 - No post-HIF-2-inhibitor population exists anywhere, by systematic exclusion

- Finding id: hb-no-post-hif2i-population | verdict: New finding | line: Evidence base for the remnant lane | source: pdo_ops_log 319876 (2026-12-13T17:05:37.451829-05:00)

- Every HIF-2 inhibitor trial excludes patients who have had a HIF-2 inhibitor.
- Verified today by fetching full eligibility text across three sponsors: the Arcus phase 3 of casdatifan plus cabozantinib (NCT07011719, n=720) excludes prior HIF-2alpha inhibitor or cabozantinib; the Vanderbilt casdatifan serial-biopsy pilot (NCT07748988) excludes prior HIF-2alpha inhibitors; and Betta Pharmaceuticals phase 1 of BPI-452080 (NCT05843305) excludes prior treatment with another HIF-2alpha inhibitor. [NCT07011719, NCT07748988, NCT05843305]
- This is the structural reason our remnant question has no clinical dataset: the population is excluded by construction from every study that could answer it.
- It is rational for a sponsor protecting a response rate, and it is the single largest evidence gap in this programme.
- Separately, no trial in VHL or hemangioblastoma anywhere measures cyst volume, transfer constant or steroid dose as a named endpoint.

## 2026-12-13 - GHOST-SLEEVE: the remnant as a decellularised vascular scaffold

- Finding id: hb-ghost-sleeve | verdict: New probe | line: Post-belzutifan remnant | source: pdo_ops_log 319874 (2026-12-13T17:05:37.451829-05:00)

- The best structural explanation for responds-but-does-not-shrink is a persistent collagen-IV and laminin basement-membrane sleeve, still invested by surviving PDGFRB-positive pericytes, enclosing a gliotic cyst.
- Four lines converge.
- It is already documented in human HB: a VHL hemangioblastoma resected three months after 20 Gy radiosurgery showed the endothelium gone with basement membranes maintained on electron microscopy, and the authors proposed the denuded sleeve as the cysts leak source.
- Basement membrane and pericytes are exactly what survives in the canonical vessel-regression model, and both are constitutive named components of hemangioblastoma.
- And belzutifan blocks PAS-B heterodimerisation, so it has no mechanism by which to resorb deposited matrix.
- The companion proposition MATRIX-GEOMETRY distinguishes scaffold from new fibrotic scar on the same blocks: scaffold predicts collagen IV in tube geometry tracing the old vessel map, scar predicts interstitial collagen I and LOXL2.
- Those two patterns are visually opposite.

## 2026-12-13 - CYST NOT CELL: the free null that gates everything else

- Finding id: hb-cyst-not-cell-gate | verdict: New probe | line: Post-belzutifan remnant | source: pdo_ops_log 319872 (2026-12-13T17:05:37.451829-05:00)

- LITESPARK-004 scored CNS hemangioblastoma two ways: 44 percent response with cystic components included, 76 percent when only lesions with a measurable solid nodule were assessed.
- So the nodule responds in about three of four lesions and the volume that dominates composite diameter is largely not nodule.
- The test is to segment solid and cystic components separately on serial MRI already acquired in any institutional belzutifan cohort, and compute response for each.
- No tissue, no assay, no drug.
- This proposition is written to be killed: killing it is what licenses spending on the eleven molecular propositions behind it, and leaving it unkilled makes them unnecessary.

## 2026-12-13 - Four independent lanes say the remnant is not a tumour cell escaping the drug

- Finding id: hb-remnant-not-an-escaping-cell | verdict: New finding | line: Post-belzutifan remnant (responds, does not shrink) | source: pdo_ops_log 319870 (2026-12-13T17:05:14.438754-05:00)

- Six parallel literature lanes were run on post-HIF-2-inhibitor escape.
- Four of them, starting from unrelated literatures, converged on the same conclusion without being told each others answer: the non-shrinking volume is not a cell that has learned to live without HIF-2.
- The supports are pharmacological (efficacy exposure-response is flat while anaemia is exposure-dependent, and the randomised 120 vs 200 mg comparison was negative), cell-cycle (HIF-2s cell-autonomous output runs through cyclin D1, and the HB stromal cell does not proliferate), endpoint arithmetic (44 percent cyst-inclusive vs 76 percent solid-only response), and structural pathology (a human HB resected after radiosurgery showed endothelium gone with basement membranes maintained).
- A fifth support surfaced in reconciliation: HB methylation shows no difference between cystic and non-cystic tumours, so the cyst is not a distinct tumour-cell state.
- If this is right, most of the resistance framing is the wrong frame for this disease and the money belongs on structure and measurement rather than a second drug.

## 2026-12-13 - Leukotriene blockade (HB-12) added: montelukast, dose-escalated 10, 20, 40 mg; zafirlukast excluded

- Finding id: hb-12-leukotriene-blockade | verdict: Added | line: Non-VEGF leak list | source: pdo_ops_log 319862 (2026-12-13T12:09:55.934423-05:00)

- The pathway sits downstream of VHL loss, which we had missed: the leukotriene accessory protein FLAP is a direct HIF-1 target shown in human brain endothelium, and in human kidney tumours 5-lipoxygenase was high where the VHL protein was reduced and drove VEGF in VHL-deficient cells.
- The weak point is that every such result is HIF-1, and hemangioblastoma is HIF-2 driven.
- Montelukast is the only practical drug: 40 mg a day has a year of prospective safety data (EMERALD) and it barely reaches spinal fluid, so a 10 to 20 to 40 mg escalation with serum levels is the defensible design.
- Zafirlukast is out because it inactivates CYP3A4, belzutifan's escape route.

## 2026-12-13 - Boswellia (HB-8) drops to behind propranolol and leukotriene blockade, with a lab gate before any human dose

- Finding id: hb-8-boswellia | verdict: Demoted | line: Non-VEGF leak list | source: pdo_ops_log 319860 (2026-12-13T12:09:55.934423-05:00)

- Two of our own earlier claims were wrong.
- It is not a clean non-VEGF agent (one boswellic acid inhibits VEGFR2 in the lab, though at 50 to 1700 times achievable human levels), and it was not shown to spare steroids (median dexamethasone was zero in both arms of the one randomised trial).
- The edema benefit in that trial was gone four weeks after stopping.
- The 5-lipoxygenase mechanism failed in human blood.
- And the first acute kidney injury from Boswellia was reported this year after 8 days at this dose.

## 2026-12-13 - Glucocorticoid made belzutifan work better in VHL-deficient kidney cancer models

- Finding id: hb-glucocorticoid-potentiates-belzutifan | verdict: New finding | line: Belzutifan partners | source: pdo_ops_log 319858 (2026-12-13T12:09:55.934423-05:00)

- Opposite to the intuition.
- Dexamethasone potentiated belzutifan in orthotopic cell-line and patient-derived kidney tumour models by lowering lactate-driven histone lactylation.
- One group, preclinical, kidney only, and the wider literature on the glucocorticoid receptor in kidney cancer is in conflict.
- Separately, belzutifan probably lowers dexamethasone exposure, so a patient who looks steroid-refractory may be under-dosed.

## 2026-12-13 - Published CNS hemangioblastoma response rates cannot be audited for steroid use

- Finding id: hb-response-rates-not-auditable | verdict: Caveat | line: How response is scored | source: pdo_ops_log 319856 (2026-12-13T12:09:55.934423-05:00)

- Response in these trials is scored on contrast enhancement, and in hemangioblastoma enhancement is permeability: contrast leaks into the cyst.
- No VHL or hemangioblastoma trial we checked records corticosteroids as an inclusion, exclusion, covariate or stratum.
- So part of the gap between cyst-inclusive and solid-only response on belzutifan could be a steroid effect, and steroid use can defer surgery and so manufacture a responder.

## 2026-12-13 - Dexamethasone is the human leak-versus-growth separation experiment, never run in hemangioblastoma

- Finding id: hb-dex-leak-probe | verdict: New probe | line: Leak versus growth | source: pdo_ops_log 319854 (2026-12-13T12:09:55.934423-05:00)

- In other brain tumours dexamethasone cuts the contrast transfer constant by about 20 to 35 percent within days while tumour blood flow and blood volume do not change.
- That is the separation of leak from growth we have been trying to build, done with a drug these patients already receive.
- Routine contrast scans miss it: enhancement looked unchanged in 8 of 10 patients whose transfer constant fell 32 percent.

## 2026-12-13 - Anti-VEGF add-ons retired as a class on a belzutifan backbone

- Finding id: hb-9-anti-vegf-retired | verdict: Retired | line: Leak and edema add-ons | source: pdo_ops_log 319852 (2026-12-13T12:09:55.934423-05:00)

- Belzutifan already suppresses the HIF-2 to VEGF axis, so a second VEGF-axis drug is redundant and adds hypertension and bleeding risk.
- In VHL, pazopanib produced responses in only 2 of 49 CNS hemangioblastomas with one fatal CNS bleed, and labelled bevacizumab reached about a third of lesions.
- The leak line must be non-VEGF.
- Bevacizumab stays only as acute rescue.

