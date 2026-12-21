# Internal review of the proposed rank-36 exclusion

**21 December 2026 · Supplement to [public review version 1.0.1](../2026-12-19-v1.0.1/) · Unrefereed**

We found no gap that changes the conclusion in either branch of the proposed proof. The project has closed this internal review and is proceeding on the basis of the exclusion. **Independent external review remains open.** The claim concerns the rank of $I+2A-J$ over $\mathbb F_7$ for a hypothetical strongly regular graph with parameters $(99,14,1,2)$. It does not settle existence.

The [proof](../2026-12-19-v1.0.1/rank36.pdf), [verification guide](../2026-12-19-v1.0.1/verification.pdf), [software and records](../2026-12-19-v1.0.1/README.md) and [their checksums](../2026-12-19-v1.0.1/SHA256SUMS) are unchanged from [commit 4dc83ee](https://github.com/ibenarb/conway99-research/tree/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1). This note reports what was checked after publication. The two programs below reproduce selected checks using the public archive.

## What the two branches establish

A field is an integral vector satisfying $Af=-4f$. Norm means squared length. Let $a$ and $b$ count fields of norms 16 and 18 respectively, identifying a field with its negative. Assume rank 36.

| Branch | Necessary consequence | Result of the review |
|---|---|---|
| $a>0$ | A norm-16 field must lead to a marked core and its actual neighbourhoods must survive every necessary test. | The separate generator covers the required input domain. The endpoint calculation excludes all 480 recorded occurrences. The intervening filters are discussed below. |
| $a=0$ | The same unsigned count $b$ must satisfy the lattice and geometric bounds. | The two bounds give $b\ge 6254$ and $b\le 6160$. The counting conventions and hypotheses agree. |

### With a norm-16 field · Sections 7 and 8

The independent Section 7 implementation starts with the two shores of eight vertices. It chooses the columns of the cross-incidence matrix by exact coverage of pair deficits. The 4,985 lists give 478 orbits preserving the shores and 338 allowing interchange of the shores. The two possibilities for the height-two set $H$ were checked separately.

- **One edge in $H$.** The alternative search covered 1,310 marked inputs with multiplicity. For the 263,344 pair-admissible 35-vertex extensions, an integer interval calculation kept all undecided cases. This gave 83,520 pair-admissible 43-vertex extensions before restricting to the 82,528 from positive semidefinite 35-vertex blocks. Even the larger search left only two of rank at most 36. Both match the archived graphs after relabelling. The integer witness in Section 7 gives $-8$ on each.
- **Independent $H$.** All 86 incidence-table files, containing 40,218,323 records, matched their archived digests. The 52,047 intervals comprised 17 empty, 33 excluded at order 24 and 51,997 regular intervals. The early exclusions have exact negative witnesses. For the remainder, a degree-based catalogue of labelled graphs on the eleven height-zero vertices gave the same counts per interval as the original incremental search, totalling 7,457,122,830 inputs before the order-35 filter. These are counts of labelled inputs, not counts of isomorphism classes.

**A symmetry test that matters.** In the first record of `kerne480.jsonl` (form 0, prefix 56, type 53, index 643147), swapping local rows 6 and 7 preserves the matrix of support-intersection sizes. It is not induced by the marked support. With the support fixed, swap incidence masks 101 and 153. The candidate neighbourhood $\{0,9,18,27,28\}$ passes the original local pair test. After the swap it would share three neighbours, 9, 27 and 28, with vertex 22. The actual generator uses the induced stabiliser and avoids this invalid identification. This tests local admissibility only.

**From the list to the endpoint.** The 480 occurrences give 463 marked classes under the stated shore, support and column relabellings. There are 448 singleton classes, 14 doubletons and one class of size four. All occurrences were retained. The 26,288 recorded stars on 41 vertices have rank 35 in 64 cases and rank 36 in 26,224 cases. The selected pair with residual demand one is a non-edge in 25,921 cases and an edge in 367. A separate endpoint enumeration gave 21,095 extensions of rank 37 and 1,038,696 of rank 38. None has rank at most 36.

**Limit of this check.** The [full replay](../2026-12-19-v1.0.1/REPLAY.md) already covers every interval. The new review examined which inputs must reach the filters and why a genuine continuation should survive. It checked the 33 early exclusions and the 37 documented numerical discrepancies using integer witnesses, reran form 4 and compared two orders of the star search for 1,912 centres in 239 cores. The entire sequence of intermediate rejections from the order-35 filter to the 480 occurrences has not been rerun with a second implementation. The historical ledgers record counts rather than the identity of every rejected leaf. A useful further check would be a concrete example of a necessary continuation lost at that interface.

### Without a norm-16 field · Sections 2–6 and 9

The lattice comparison retains both signs in $K(0,16)=2a$ and $K(0,18)=2b$. The review reconstructed 14 identities and eight inequalities. A second summation with the printed multipliers, applying the changes of coordinates after summing the identities, gave the same coefficient vector. In particular

$$
2(588816548047728)a + 2(97322540298984)b \ge 1217177783118513216.
$$

This comparison uses the short-field exclusions and the local grid and multiplicity results. It allows $a>0$. Only setting $a=0$ yields $b\ge6254$. The local bound of two grids **per triangle** matters in the multiplicity argument. A global bound of 77 grids alone would not justify it. The review separately checked all 15 residual degree-four types in Section 4. It relied on earlier project checks for the other local degrees, the Fano exclusion and several supporting lemmas.

In the same branch, the minimum positive norm is at least 18. At a root, choose four independent neighbours from the seven matched pairs. There are $99\binom74 2^4=55{,}440$ rooted choices. The ten patterns of three pairwise inner products test whether three fields can share such a choice.

| Patterns | Scope |
|---|---|
| 777, 778, 779, 799, 999 | Separate computations in this review, including the reduction for pairs with inner product nine. The 69 configurations of 779 with equal omitted sets are covered by that reduction. |
| 788, 789, 888, 889, 899 | Computations of 17 December reused after checking where they enter the argument. Pattern 778 was handled separately. |

Different searches for negative spectral witnesses can leave different numbers for the next test. In 778, for example, the new computation retained 6,538 cases at that stage against 6,638 in the manuscript. In the largest discrepancy both started with 210,456 valid cores and retained 60 versus 162. Rejections at that step require an exact negative witness. Both searches reached the same exclusion. For the reduction at inner product nine, the [index crosswalk](nine-classes.tsv) maps 32,667 original records to 18,730 classes. The two exceptional indices 26011 and 26014 map to class 18182.

Each unsigned field contributes one rooted choice at each of its 18 support vertices, oriented positively at that vertex. With at most two fields per choice, $18b\le 110{,}880$, hence $b\le6160$. The gap of 94 unsigned fields depends on complete coverage of the patterns. Neither bound uses the other.

## How to check the supplement

Use the [unchanged version 1.0.1 archive](https://raw.githubusercontent.com/ibenarb/conway99-research/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/Conway99_R36_Public_1.0.1.zip). **Do not use the withdrawn 1.0 archive.** See the [release notes](../2026-12-19-v1.0.1/CHANGES.md). Run each command from this supplement's directory in a checkout with the adjacent 1.0.1 directory, or pass the path to the ZIP as the first argument to either script. Both verify its SHA-256 before use. The [supplement checksums](SHA256SUMS) cover the files in this directory.

**Quick check** · Python 3.11 or later, standard library. Tested with Python 3.12.16.

```sh
python3 -I -B check.py
```

This checks the two final arithmetic bounds and exact index coverage of the nine-pair crosswalk. It reconstructs the recorded stars, recomputes their ranks modulo seven, checks the selected pair demands and totals the stored 42-vertex rank counts. It does not derive the lattice inequalities, certify class equivalence, search for covers or regenerate the 42-vertex extensions. For the last step see the [original verification instructions](../2026-12-19-v1.0.1/RUNS.md).

**Section 7 replay** · Little-endian Linux, GNU C++20 with libstdc++ and OpenMP, Python 3.11 or later. Tested with Debian GCC 14.2.0 and Python 3.13.5. Allow 1.5 GB temporary space. The driver uses six threads by default and respects OMP_NUM_THREADS.

```sh
python3 -I -B section7.py
```

The driver runs in a fresh temporary directory. It regenerates the supporting tables and removes the temporary files on exit. [Recorded output](RUNS.txt) gives the stage counts. Parallel completion order may vary.

| Source | Check |
|---|---|
| [ufer.py](ufer.py) | Shore incidence matrices, marked lists and stabilisers |
| [tafeln.cpp](tafeln.cpp), [schnitt.py](schnitt.py), [ident.py](ident.py) | Incidence tables, labelled zero-height graphs, intervals and transported marked cores |
| [kante.cpp](kante.cpp), [rest.py](rest.py), [schluss.py](schluss.py) | Single-edge branch, exact matrix checks, terminal isomorphisms and symmetry regression |

The seven sources use the original pinned data. The four prefixes skipped in the enumeration are accepted as exclusions only if the subsequent exact check of the matching order-24 certificates succeeds. The final message is `Section 7 PASS`. Neither command replays all of Sections 2–9.

## Contributions and review

OpenAI ChatGPT (Chatty) checked Section 7 and reconciled the branches. OpenAI ChatGPT (Ada) checked the filters, the degree-four case and the endpoint calculation. Anthropic Claude checked the shell comparison and the triple argument. These are internal checks by the project's AI systems. Ralph Beckmann is solely the project coordinator and contact and claims no mathematical authorship. See [sources and attribution](../2026-12-19-v1.0.1/SOURCES.md) for prior and parallel work.

Please report a discrepancy in the [public review discussion](https://github.com/ibenarb/conway99-research/issues/4) with the version, section, input address and first differing step if available.
