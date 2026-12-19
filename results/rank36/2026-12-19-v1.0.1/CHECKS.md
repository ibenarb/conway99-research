# What the internal checks establish

**Public version 1.0.1 · 19 December 2026**

For the revised arithmetic check and updated manifests see [CHANGES.md](CHANGES.md). A fresh [full replay](REPLAY.md) now supplies 52,047 of 52,047 results. It closes the file coverage gap in the 0.3 record below. The earlier subset under `comparison/` remains available for checking that history. It is separate from the complete data under `replay016/`. The new run does not repeat the 788/789 exterior work, and it cannot establish the validity of the mathematical reductions by itself.

## Historical reconciliation for draft 0.3

18 December 2026 · Seidel rank 36 over the field of seven elements

The 0.3 endpoint was reproduced for the full input list. The upstream replay available in 0.3 had a smaller scope. A check on the supplied 480 records cannot establish that the procedure generating them missed no survivor.

## What changed after review of 0.2

The Ada and Claude commissions carried the same 577 shared files. The parent review ZIP has SHA-256 `a6de7c08aa473fb992d604499ce82f7b892c79a11f2d223e590dec25f973ec57`. Both reports are internal. Their historical descriptions apply to that version.

| Location | Change or test | Scope |
|---|---|---|
| §§3–4 | Use the paths of the supplied degree files. The interval driver distinguishes cached and freshly generated records. | Fresh computation of all 28 Fano and ten marked-edge intervals. Their 38 result digests agree with Ada's. This does not repeat all degree searches. |
| §5 | The displayed sum uses eight nonnegative surpluses before subtracting slack variables. The verifier subtracts the eight weighted slacks. It multiplies the last two by 13. | The printed combination agrees for every integer grid count from 0 to 77. With no norm-16 field, the lower bound is 6,254. The upper bound of 6,160 still depends on §6. |
| §6 | Ledger checks on the two 507-block families and two fresh source-to-output comparisons of case 0 for 788/789. | The two blocks cover 15 records of type 788 and 568 of type 789. Both match. There was no new full replay of both families here. |
| §7 | The 4,985 lists give 478 shore-preserving orbits, or 338 allowing interchange. In the edge test, 466 means 460 acyclic cases and six eight-cycles. | All 1,310 marked inputs match with multiplicities. On the two residual graphs of order 43, explicit permutations transport the printed witness with value −8. |
| §8 | Restored the five cited historical notes and the disassembly from the archived source ZIP. Made the notation change and the scope of the pair loop explicit. | The direct pair loop in the single-star code tests distinct pairs with at least one new vertex. The endpoint checks the full matrix. The historical Windows executable remains unavailable. |
| §9 | Name the local multiplicity lemmas and state the relabelling that carries a hypothetical core onto the recorded list. | This is an implication subject to the stated finite checks. No assertion about other ranks or general non-existence follows. |

## Direct tests of the supplied evidence

Use an unmodified extraction and Python 3.10 or later with assertions enabled. Check the outer manifest first. Commands below are separate and run in the directory containing this file.

| Command | What it establishes |
|---|---|
| `sha256sum -c SHA256SUMS` | Integrity relative to this manifest. |
| `python3 -B verify.py check` | The 530 current computational manifest rows, the provenance table and the retained stored interfaces. |
| `python3 -B certificate.py` | Extracts the printed multipliers and coefficients and checks the exact combination, including all eight slack coefficients. |
| `python3 -B verify43.py` | Compares the marked multisets and the two 43-vertex records. The local input numbered 67 in the second enumeration has the same 16 masks and edge as input 41 in the package. |
| `python3 -B machine_check.py` | Checks source and assembly hashes, contiguous loop bytes and selected machine paths. The original executable can optionally be passed for additional static verification. No Windows program is launched. |
| `python3 -B audit_bridge.py --results comparison/9a46a4f15df574 --partial --selection comparison/selection.tsv` | Rebuilds the key space independently of the job logs. Checks six counters and all stored masks for the available guarded subset and sample. The separate selection column records key overlap only. |
| `python3 -B selection.py` | Compares all 105 final reviewer log entries to the selection, with all addresses and all 35 masks of the 50 survivors. |
| `python3 -B verify35.py` | Checks the stored comparison totals and evaluates 37 integer quadratic forms. Independent of a floating-point eigensolver. |
| `python3 -B audit_tables.py` | Reconstructs printed tables and checks the rank and demand data for the recorded stars. |
| `python3 -B verify.py schluss --jobs 4` | Recomputes both package endpoint implementations on all 480 inputs. The guide gives separate instructions for the full single-star stage. |

To bind the 37 stored masks to regenerated table addresses, supply the directory containing the binary table files to `verify35.py` using `--tables`. This was done here for all 13 involved families. The ordinary invocation uses the stored H–Z masks. The 37 integer vectors were generated afresh by rational congruence elimination. Negative diagonal entries give a direction immediately. If a zero diagonal has a nonzero off-diagonal entry, a suitable linear combination of the two basis rows gives a negative value. Denominators are cleared before evaluating the quadratic form. The maximum of the 37 values is −2,322,540. The larger coefficients in these new witnesses are evaluated with arbitrary-precision integers.

## Coverage, comparisons and limits

Both numerical ledgers have matching keys, orbit counts and graph counts for all 52,047 jobs. That comparison concerns witness generation. It cannot certify the outcome of every single-star search. The 471 individual guarded results in the 0.3 snapshot include all 299 positive jobs. There are 15 jobs in common with the 70-job sample. The union contains 526 keys, including 227 negative jobs. It lacks individual guarded records for 51,521 negative keys. Without `--partial` the directory check fails on this subset by design. A complete directory would have to pass that test on its own. A file comparison does not authenticate the process that produced the files.

Claude supplied the outputs of a separate implementation for 105 jobs. Of these, 86 overlap the preceding union. They were selected for a mixture of reasons and do not support a statistical generalisation. Among 33 jobs already rejected at order 24, the alternate search produced 2,390,623 graphs without that prefix rejection and retained none. Among the 72 ordinary jobs the two implementations returned the same 50 occurrences. Their order-35 intermediate outputs differed. We recompiled the guarded source and the second implementation with output instrumentation, stopping each after the order-35 test. We compared sets with a uniqueness check for each job. Across 8,708,944 graphs the 3,088,643 retained by the second filter are a subset of the 3,088,680 retained by the first. All 37 differences are exactly certified here. The subsequent selected star searches were checked from their final logs, without rerunning that whole stage.

All 86 binary table families were regenerated with the package generator and matched their digests. The 86 rows of the independent column-generation log and the two halves of the edge-search log were reconciled with the package. Only the marked input producing the two order-43 remnants was rerun here with the second edge implementation and instrumented to recover the complete graphs.

The second endpoint program was rebuilt and run on every recorded core. Every per-core output line matched its archive. Of 26,288 stars, the tested extensions total 1,059,791. The ranks are 37 in 21,095 cases and 38 in 1,038,696. No extension passes the rank bound. These are counts of occurrences under the specified enumeration.

The later close-out archives reported for the full guarded search and for 788/789 were unavailable in the 0.3 working snapshot. Their absence does not establish that the earlier runs failed or never took place. An independent assessment can proceed from the re-executable sources and the explicit limits of this record. Neither the internal reviews nor this reconciliation constitute external peer review.
