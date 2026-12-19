# Questions for a critical reader

Public version 1.0.1 concerns one Seidel rank over the field of seven elements. The project is seeking objections, missing cases and reproducible discrepancies. The following questions may help locate a place where a check of one part could change the conclusion.

1. **Sections 1–3.** Can a full-rank principal block have the wrong square class under the stated rank assumption? Is every permitted norm-14 field covered by the signed Fano construction and its edge choices?
2. **Section 4.** Can three grids through one triangle evade the local classification? Try to produce a missing degree, a wrongly merged marking or a star lost at an anchor. Distinguish the bound on each triangle from an average bound on grids.
3. **Section 5.** Derive the transformations and shell multiplicities before consulting the supplied coefficients. Check the change from signed to unsigned counts and every inequality used when combining them. Identify any dependence on the absence of norm 16 before the branch is taken.
4. **Section 6.** Under the assumption of no norm-16 field, can three fields share a rooted four-set outside the ten product patterns? Check orientations, repeated labels and stabilisers. If the switch uses a second hypothesis, identify it. Could an omitted exterior choice pass all necessary conditions?
5. **Section 7.** Starting from an arbitrary norm-16 field, try to avoid the height-two edge test or all the retained 35-vertex cores. Check the reductions by symmetry on decorated objects. Compare the generation of incidences before quotienting with the chosen representatives.
6. **Section 8.** Could a true extension be lost through a floating-point decision, a split at an interval boundary or an assumption in the star recursion? Check a bypassed case and a near-boundary case in exact arithmetic. Distinguish this question from recomputing the last step. For that step, derive the forced common neighbour directly and check a 42-vertex rank using an unrelated method.
7. **Section 9.** Trace the hypotheses of each branch back to the original graph. Could the contradiction in one branch be using a lemma that is valid only in the other?

## What still needs an independent check

The full [replay](REPLAY.md) recovered all 480 occurrences and matched the reference on all 52,047 jobs. Can the passage from an arbitrary decorated core to a record on that list fail despite that agreement? In particular, look for a legal move rejected by the search, a class lost under symmetry, or a numerical comparison that can alter a decision. A new implementation of one rejection test is valuable. The 37 discrepancies at the intermediate order-35 filter have explicit exact witnesses in this edition.

## Suggested return format

Give the release version and the package SHA-256, the exact lemma, equation or input address, and the scope of your check. Separate assumptions, derivations, computations and observations. Mark anything you did not check. If reporting a failure, give a smallest known witness or the first divergent file and record, a command that reproduces it, the toolchain and the exit status. Please state whether the issue affects the conclusion, the completeness of a computation, the exposition or credit. A negative search for a counterexample is useful with a precise description of its scope. Silence is never counted as confirmation.


[Open a public report](https://github.com/ibenarb/conway99-research/issues/new?title=R36%201.0.1%20review%20%E2%80%94%20). Please keep private correspondence and personal data out of public reports.
