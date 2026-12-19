# Computations and stored evidence

**Public review version 1.0.1 · 19 December 2026**

The [full replay record](REPLAY.md) supersedes the earlier limits on single-star file coverage. The complete search used the same mathematical sources as the reconciled review draft. A separate data audit covered all keys and masks. Both endpoint computations passed on all 480 inputs. The release checks also included the printed algebraic certificate, the 37 exact witnesses, the two 43-vertex records, the 105 selected jobs, the stored interfaces and the reconstruction of the printed tables. Two script descriptions were anonymised for 1.0. Version 1.0.1 uses the Python shell reconstruction and omits the withdrawn legacy checker and dependent drivers. See [CHANGES.md](CHANGES.md) for all changes. The current payload has 530 manifest rows, with 15 adapted files.

The historical checks below have not all been repeated in preparing this release. In particular, the fresh run concerns §8. The record of the two 507-block searches in §6 and their distinction from the supplementary 788/789 calculation remain as described below.

## Internal record from 18 December 2026

The name in the first column identifies a stage in `verify.py`. Some runs invoked the underlying driver directly. The verification guide identifies each program. Logs in `evidence/` are text extracts from the 0.2 build with local paths, temporary names and carriage returns normalised. They distinguish recomputed decisions from checks of stored material. The outer SHA-256 manifest covers the extracts. A successful stage cannot certify an earlier reduction it takes as input.

## Additional checks in 0.3

See [CHECKS.md](CHECKS.md) for the merged internal returns, source restoration, set comparison and limits. The inherited logs below are the record of 0.2. The 0.3 payload had 545 manifest entries. The old manifest counts and hashes in the inherited logs remain historical.

## Checks recorded for 0.2

| Stage | Observation and scope |
|---|---|
| check, kurz | Verified 539 payload entries and the provenance map. Checked the interval ledger, stored 70-block sample, stored endpoints and triple ledgers. Fresh double-nine calculations rejected 13 reduced cores. |
| intervalle | Rebuilt 28 Fano and ten marked-edge intervals. Compared the structured results excluding elapsed time. |
| fano | Rebuilt the catalogue checks, degree-three word comparison, type-15 frontier, degree-six endpoint checks and arithmetic. Includes comparisons of stored search records. |
| shells | Historical record of the 78 grid counts from 0 to 77. Current `shells` uses Python. The comparison with the full historical coefficient row at 77 is in `certificate.py`. |
| hedge | Generated 82,528 labelled records from 1,310 seeds and compared 30 streams. Both rank-36 candidates give −8 on an explicit integer vector for the matrix 27I − 9A + J. |
| tafeln | Rebuilt the 86 H–Z families with 40,218,323 comparisons, from 338 rows and 953 lifted actions. |
| starts | Checked both compiler contraction settings on 334 regular and four bypassed inputs. Checked the bounds for 40 pivots and 41 stopping indices. |
| numerik | Regenerated both sets of numerical bounds for all 52,047 intervals, representing 7,457,122,830 graph records in each pass. The bound tables matched their references. These passes do not enumerate all the stars. |
| schluss | Both compiled endpoint checks passed on 480 records. Of 1,059,791 extensions, 21,095 have rank 37 and 1,038,696 have rank 38. |
| border | A third check enumerated all extensions of the recorded stars at the chosen pair using a different order and a modular image test. It agreed with the two recorded counts for each of the 26,288 stars. |
| 777 | Generated all three classes. The retained counts are 143,192, 0 and 56 for h = 0, 1 and 2. The largest class splits into 95,624, 32,192 and 15,376. No open decision or model. The checked subprocess returned successfully and the outer log ends in PASS 777. The outer shell exit status was unavailable after the session changed. |
| 77x | Regenerated the 37 input rows for each of 778 and 779. The three rejection counts sum to 6,638 and 3,803 respectively. |
| p9, p9full | Rebuilt the intermediate catalogue from source. Rejected 32,665 ordinary inputs in 203,048,283 nodes, then cases 26011 and 26014 in 8,699,549 and 7,839,715 nodes. |
| edge8 | All 4,127 tested cases negative in 30,446,955 nodes. |
| pairs | Recreated the twelve binary pair files totalling 2,000,194 records and checked their hashes and both sets of 507 job keys. |
| build8 | Tested the first 4,000 records of the first file in each group through generation and exterior decisions. One image and 486 images respectively. This is a pipeline test. |
| audit_tables.py | Regenerated the appendix and recomputed modular ranks for all 26,288 recorded 41-vertex stars. There are 64 of rank 35 and 26,224 of rank 36. This test assumes the recorded list is exhaustive. |

## Third check of the border at 42 vertices

The command `python3 -B verify.py border` builds `second_border.cpp`. The first development run failed an assertion because the reader misplaced the H–Z masks. The corrected reader takes eight Q–P rows, eight H–support rows, eight H–Z rows and eleven Z–Z rows after the table index. It checks row symmetry, the demand at the designated pair and that the centre has no remaining demand.

The checker fixes the certified pair and chooses contacts in H, W and Z in that order. Two bit sets record the vertices already covered once or twice by closed neighbourhoods. Inserting a contact meeting the second set would exceed the allowed count. A forbidden-pair table also tests diagonal demands. For each of the resulting columns, row reduction of the 41 by 41 matrix with an attached identity tests membership of the column in the image. A failed membership test raises the rank by two. Otherwise the checker tests the scalar in the final paragraph on single ranks in proof §8. The results are as follows.

| Old rank | New rank 37 | New rank 38 |
|---|---:|---:|
| 35 | 2,533 | 0 |
| 36 | 18,562 | 1,038,696 |

This independently checks the last enumeration and rank calculation conditional on the supplied stars. It does not generate their list. The two programs run by `schluss` also regenerate the star lists from the 480 cores.

## Boundaries of the 0.2 and 0.3 checks

The complete degree-three recursion, extended degree-four and degree-six searches, both full 507-block exterior searches and the complete single-star search were **not** rerun when preparing 0.2 or reconciling the two internal returns. Their stored records and programs are available for scrutiny. The long drivers are described in the guide. The independent single-star and 788/789 close-out packages from a later working state were not available here. Their absence cannot be remedied by labelling an older record as a new replay. The separately archived Claude comparison has different enumeration conventions.

The numbers in the manuscript refer to the search domains and their original ledgers. This list describes which calculations have additionally been checked at the stages indicated. The remaining review questions include whether those domains cover all hypothetical graphs, whether pruning is valid, whether the implementations represent the reductions correctly and whether results from long runs can be reproduced independently.
