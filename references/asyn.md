# Alpha-synuclein (SNCA) starter structure index
Checked 2026-12-10: public entry metadata, not full validation reports/maps or coordinates. These are provisional recommendations, not a systematic review. Recheck linked papers, revisions, integrity and wwPDB reports before scientific use. Human canonical UniProt [P37840](https://www.uniprot.org/uniprotkb/P37840/entry), 140 aa; [FASTA](https://rest.uniprot.org/uniprotkb/P37840.fasta), [structure cross-references](https://www.uniprot.org/uniprotkb/P37840/external-links).

| State / sample | ID and entry | Method | Provisional recommendation |
|---|---|---|---|
| Free disordered monomer | [PED P37840](https://proteinensemble.org/browse?uniprot_acc=P37840), e.g. PED00024/PED00232 | ensemble models informed by experiment | S1–S2 pending individual ensemble validation; prefer ensembles for free monomer, not one fixed fold. |
| Micelle-bound monomer | [1XQ8](https://www.rcsb.org/structure/1XQ8) | solution NMR, BMRB 5744 | S2; conditional for membrane-mimetic binding, not free monomer; deposited average structure. |
| SLAS micelle-bound monomer | [2KKW](https://www.rcsb.org/structure/2KKW) | solution NMR | S2; conditional to that membrane mimic. |
| Soluble oligomer | [EMD-16466](https://www.ebi.ac.uk/emdb/EMD-16466) | cryo-EM 18.3 Å, map | S1 for atomic interpretation; candidate overall morphology only. No atomic PDB implied. DOI 10.1021/jacs.4c02262. |
| Recombinant fibril, twister | [6CU8](https://www.rcsb.org/structure/6CU8) | cryo-EM 3.60 Å (entry) | S2; recombinant fibril model, not automatically PD patient fold. |
| Recombinant fibril | [2N0A](https://www.rcsb.org/structure/2N0A) | solid-state NMR | S2; useful independent method for fibrils; verify conditions before comparing folds. |
| PD/DLB patient-derived Lewy fold | [8A9L](https://www.rcsb.org/structure/8A9L), [EMD-15285](https://www.ebi.ac.uk/emdb/EMD-15285) | cryo-EM 2.20 Å (RCSB rounded) | S2; high-priority candidate for disease-derived fibril core, not free monomer nor every PD case. |
| MSA patient-derived type I | [6XYO](https://www.rcsb.org/structure/6XYO) | cryo-EM 2.60 Å | S2; candidate for MSA type I; check original paper and correction scope. |
| MSA patient-derived type II-1 | [6XYP](https://www.rcsb.org/structure/6XYP) | cryo-EM 3.29 Å | S2; distinct MSA polymorph, same study as 6XYO; not independent replication. |
| Computed monomer | [AlphaFold DB P37840](https://alphafold.ebi.ac.uk/entry/P37840) | prediction (check current availability/version) | S1 at most; not evidence of a unique physiological fold. |

Primary literature for patient folds: [Nature 2022](https://doi.org/10.1038/s41586-022-05319-3) and [Nature 2020](https://doi.org/10.1038/s41586-020-2317-6). For free-state ensemble examples, [Nature Communications 2025](https://doi.org/10.1038/s41467-025-64098-3) reports PED00543–PED00545; these are modeled ensembles constrained by data, not independent experimental structures for each conformer. Use PED entry details to check the specific ensemble and validation.

Download coordinates from each PDB entry or run the bundled script. Never label a fibril chain as a free monomer. A full-length deposited sequence can have only a partially resolved fibril core. Structural differences between MSA and Lewy folds do not independently establish a clinical diagnostic test. No full report has been reviewed for this starter index; no S3 is awarded.
