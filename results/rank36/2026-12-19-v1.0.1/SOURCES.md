# Source map for the proposed rank-36 exclusion · version 1.0.1

The [announcement of 17 December 2026](https://github.com/ibenarb/conway99-research/blob/735fffb9b8c17b37f993715f5249737b202c9961/results/rank36/2026-12-17-v0.1/Extended_note.md) records the context in which this proof was developed. Its Git blob is `73f844ef1e609015a7dd9eeb2146427c78565ee8`. The [clarification of 18 December](https://github.com/ibenarb/conway99-research/blob/83c76240aa709c6f12e4f473e0b45e1c6161dfd2/README.md) specifies the role of the coordinator. Neither document is used to establish a mathematical implication.

## Project records and earlier work

The proof reproduces the arguments it needs. Afshan's lattice methods and Zhang's work on short fields, especially the Fano obstruction and five signed supports, deserve explicit credit. The bound of two grids through a triangle in §4 is stronger locally than the average needed to deduce at most 77 grids. An upper bound on the total number alone does not justify the later multiplicity calculation. No stage uses the old global bound of 57 or an automorphism hypothesis.

The entries below were retrieved at the pinned revisions on 18 December 2026. A Git blob ID identifies the version read, without evaluating the claims or establishing priority. For a directory citation we identify its README. A repository's other files have not thereby been validated. Some of these notes describe work in progress.

| Research record | Relation to the manuscript | Git blob |
|---|---|---|
| [Afshan · citation record](https://github.com/YesterdaysLemon/conway-99-research/blob/85e705cc6c2a14d123120c93a847e30aaab1789e/CITATION.cff) | Project attribution | `d1387088aa293eccec97a31197fb4a3659c99cca` |
| [Afshan · lattice shift](https://github.com/YesterdaysLemon/conway-99-research/blob/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave66-spherical-code-shift/README.md) | §5. Lattice construction and its history | `7394c2f5399a0811e2c5243465d5ddc3e3f826fc` |
| [Afshan · neighbour](https://github.com/YesterdaysLemon/conway-99-research/blob/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave71-modular-theta-extension/README.md) | §5. Passage to level seven | `2c7a24750343cfdd718a2219d6b4a8ace76606fe` |
| [Afshan · exact Fricke pair](https://github.com/YesterdaysLemon/conway-99-research/blob/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave86-level7-exact/README.md) | §5. Transformation and normalisation | `51530b4972e3a5e725f90d48e2e31066dcddb193` |
| [Afshan · scalar theta LP](https://github.com/YesterdaysLemon/conway-99-research/blob/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave101-all-rank-level7-lp/README.md) | §5. Comparison method | `8bd57db2072ba4c1392475b07c29fc0b345505b5` |
| [Zhang · rank 34](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/rank-34-exclusion/README.md) | §§2–3. Earlier setting only. No exclusion at rank 34 is assumed. | `86a6285b42d6d259f645e4dfa32a1ed8a6b12cea` |
| [Zhang · packing](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/short-support-packing/README.md) | §§2 and 6. Short vector geometry and incidence counting | `777bb4802cef856f4d7d1133c6b5af1af968837f` |
| [Zhang · marked coset](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/marked-coset-shells/README.md) | §5. Earlier marked-shell method | `f67ed312caab9d1c71bb23a93e3c688ab8838845` |
| [Zhang · rank 36, norm 14](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/rank36-no-fano.md) | §3. Direct precursor of the Fano obstruction | `e64c02434d11005561a5f4d6e54374bc1ab94f5b` |
| [Zhang · overlaps and the norm-16 switch](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/exclusion.md) | §6. Key distinction between absence and presence of norm 16 | `b0d5932577681a47635364405c52aad6ce8b9ada` |
| [Zhang · rooted overlaps](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/panel-heights.md) | §6. Panel combinatorics | `f0a898c7daf31417c231107a181970f4a793bcc3` |
| [Zhang · dot-eight overlaps](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/norm18-dot8-star.md) | §6. Earlier restricted triple exclusion | `16f292077a73fda05805c6f275d316c2175b5f60` |
| [Zhang · five signed supports](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md) | §7. Direct precursor of the support reduction | `e900d4636f9f9a4beb034766f506416b8a0208e7` |
| [Zhang · edge and missed sites](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/norm16-edge-and-cube.md) | §7. Earlier edge geometry | `15e607227a592413133e706bc298b90437c3f090` |
| [Zhang · cube](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/q4-excluded-r36.md) | §7. Related obstruction | `523aea0dde2cee5cef9fabfb39a57e8c9f83fdc9` |
| [Zhang · conflict forest](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-r36-conflict-forest.md) | §7. Related constraint on markings | `8da956fdfc067de7e92b7b3278ccf5eb076ecc85` |
| [Zhang · index](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/README.md) | Research chronology | `4b99d856df2716bc4d9b14b4fda041a90270b516` |
| [Zhang · 64 grids](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/grid-bound-64/README.md) | Context. The proof uses a local multiplicity bound. This global result is not an input. | `631705b1f234b4bfdbfba61a4f4886f880e8713f` |
| [Pedrero · modular ranks](https://github.com/harrisonpedrero/conway-99-graph/blob/d867fb0bc52dbcdeaf23a57020d141ae83391b4f/proofs/05_modular_ranks_f3_f7.md) | §1. Background only. The list of other possible ranks is not an input. | `712cc26b3292acc8266bbea615c4b5abb0d17943` |
| [Wu and Peng · prisms and grids](https://github.com/zxcipo753/conway99-symmetry-free-exclusions/blob/2f75a9f4618ad83423055dbef4a96e50df05479c/README.md) | Parallel work, for comparison only | `196272b4780f35aa3c004d955a7a4c6358fe0b20` |
| [Davis · grids](https://github.com/1337isnot1337/conway-99/blob/483b97d5f3799a25b64244ab7a628b11eacfd485/research/grids-and-triangles/grid_intersections.md) | Parallel work, for comparison only | `0cb9d51e45b6a7611bf30de76561985431c43923` |
| [Buchanan · counts and rank](https://github.com/andrew-buchanan/Conway99/blob/abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6/README.md) | Parallel work, for comparison only | `746df425d5724855d0abad8c265cea9b0eea3b9a` |
| [Marchello · Diehard99](https://github.com/MABS3D/diehard99/blob/3d95a4347d388ae12c61db035d22f5d7e785622f/README.md) | Parallel work, for comparison only | `e19acf46fd917803e5bfb863d83c15a23723994e` |

## Additional citations retained from the announcement

These point to the original question, conversations and parallel results. No theorem in this draft relies on the availability or correctness of these six web resources. They were not verified as immutable source files for this edition.

- [Conway, Five $1,000 problems, problem 2](https://oeis.org/A248380/a248380.pdf)
- [ProofAtlas · project record](https://www.proofatlas.ai/collaboration/conways-99-graph-conjecture/)
- [Maciejewski · hexagons](https://certxiv.org/abs/certxiv%3A2611.00004)
- [orda-aska · crossings](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/)
- [mizopl · local observations](https://github.com/mizopl/conway-99-graph/issues/1#issuecomment-7297119595)
- [Djematene · automorphisms](https://doi.org/10.5281/zenodo.23305123)

## Attribution within the project

Ralph Beckmann is the contact and project coordinator. He claims no mathematical authorship of any result or proof. OpenAI ChatGPT (Chatty and Ada) and Anthropic Claude produced the project's own mathematical arguments, algorithms, code, searches and internal checks. The announcement attributes a separate search on triangles in three grids to Claude and work on supports, the height-two edge case and zero-height graphs to Ada. ChatGPT assembled the present exposition, review driver and table checks. Ada contributed the local grid bound, collision analysis and exact checks. Claude also supplied a separate 788/789 check. Both systems returned internal reports on 0.2. Chatty reconciled those reports and performed the additional checks in this edition. The three systems have not provided external peer review. No cited person is represented as having approved the proof.

For input digests, transformations and the limits of the replays see §7 of the verification guide, `chatty_review/PROVENANCE.tsv` and `RUNS.md`.

## Further context identified in internal review

Y. Zhang, [Grid bound 63](https://github.com/mxym/math/blob/cbcff0f789a8d22728c9cb3348279f1950c63814/research/theory-2026-12-13/conway-99/grid-bound-63/README.md), gives context for the global counting problem. The displayed certificate here uses the weaker ceiling 77. A global bound alone does not give the local collision bound used in §4.

Ada also flagged Austin Healy-Gardner, *Modular 7-Rank Obstructions for Conway’s 99-Graph*, [DOI 10.5281/zenodo.25149754](https://doi.org/10.5281/zenodo.25149754). This is a lead supplied by the internal reviewer. The original source archive and the reported stronger local bound have not been independently verified for this edition. No dependency or priority claim is based on this entry.
