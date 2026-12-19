# A proposed exclusion of Seidel rank 36 for Conway’s 99-graph

**Public review version 1.0.1 · 19 December 2026 · Unrefereed**

[Read the proof](rank36.pdf) · [Verification guide](verification.pdf) · [Download the complete package](https://raw.githubusercontent.com/ibenarb/conway99-research/main/results/rank36/2026-12-19-v1.0.1/Conway99_R36_Public_1.0.1.zip) · [Review questions](REVIEW.md) · [Submit a report](https://github.com/ibenarb/conway99-research/issues/new?title=R36%201.0.1%20review%20%E2%80%94%20)

Can a strongly regular graph with parameters $(99,14,1,2)$ have Seidel rank 36 over $\mathbb F_7$? We propose a computer-assisted proof that the answer is **no**. For the adjacency matrix $A$ we use $S=I+2A-J$. The argument imposes no symmetry assumption. It addresses this rank alone and leaves the general existence question open.

**Software notice.** Version 1.0.1 replaces a withdrawn ZIP. Please use only this revision. [What changed and why](CHANGES.md) · [Public discussion](https://github.com/ibenarb/conway99-research/issues/4)

## Where the argument could fail

* **If a norm-16 field exists**, the reduction in §§7–8 must take it to a surviving case in a finite search. In a full replay, 299 of 52,047 intervals contributed 480 occurrences. Two endpoint programs checked all 480 inputs. The 1,059,791 extensions had rank 37 in 21,095 cases and rank 38 in 1,038,696. Can a valid core escape the catalogue, a symmetry reduction or a rejection test before that last step?
* **If no norm-16 field exists**, §5 requires at least 6,254 norm-18 fields up to sign. Section 6 and the final counting argument allow at most 6,160. Can a multiplicity, an orientation or a missing exterior choice invalidate one of these inequalities?

A field is an integral eigenvector for eigenvalue $-4$. Norm means squared Euclidean length. Sections 1 and 9 of the proof give the assumptions and the final contradiction.

## Independent checks welcome

A report on one lemma, an exact witness, a failed reproduction or a missing attribution is valuable. Please identify version 1.0.1, section or input address, what you assumed and what you checked. For a computational discrepancy include the command, toolchain and first divergent record. Reports can be submitted through [GitHub Issues](https://github.com/ibenarb/conway99-research/issues). We will track corrections by affected statement and version. Silence does not count as validation.

## What is included

| File | Purpose |
| --- | --- |
| [rank36.pdf](rank36.pdf) | The proposed proof in nine sections, 65 pages |
| [verification.pdf](verification.pdf) | Search domains, commands, limitations and case tables, 27 pages |
| [REPLAY.md](REPLAY.md) | Coverage and provenance of the full single-star replay |
| [CHECKS.md](CHECKS.md) and [RUNS.md](RUNS.md) | Internal comparisons, disagreements resolved and limits of each check |
| [SOURCES.md](SOURCES.md) | Earlier work and contributions, with pinned revisions |
| [Complete ZIP](https://raw.githubusercontent.com/ibenarb/conway99-research/main/results/rank36/2026-12-19-v1.0.1/Conway99_R36_Public_1.0.1.zip) | Both PDFs, TeX, source code, inputs, logs, all 52,047 replay results and a SHA-256 manifest |

## First checks after extraction

Verify the downloaded ZIP against the adjacent `SHA256SUMS` in the [release directory](https://github.com/ibenarb/conway99-research/tree/main/results/rank36/2026-12-19-v1.0.1). Extract into an empty directory. From its top level run the following separately on a compatible Linux system with Python 3.10 or later and assertions enabled.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py check
python3 -B check_replay.py
python3 -B certificate.py
```

These commands check stored evidence and exact arithmetic. For fresh computation of the two endpoint tests use `python3 -B verify.py schluss --jobs 4`. For the full guarded search use `python3 -B verify.py alle_sterne --jobs 4` in a fresh extraction. Read the guide before running native code. Some stages require hours, additional tools and substantial local storage. All 52,047 addresses are covered in the new replay. Whether the reductions and the programs cover every hypothetical graph still requires independent scrutiny.

The PDFs use pdfLaTeX with the 11-point article class and left-aligned equations. On a complete TeX installation run `pdflatex -halt-on-error rank36.tex` and `pdflatex -halt-on-error verification.tex` three times each. No shell escape is needed. Verify the distributed hashes before rebuilding.

## Contributions and status

Ralph Beckmann is the contact and project coordinator. His role was confined to coordination. He claims no mathematical authorship of any result or proof. OpenAI ChatGPT (Chatty and Ada) and Anthropic Claude produced the mathematical arguments, algorithms, code, searches and internal checks developed within this project. The work draws in particular on Alireza Afshan’s lattice methods and Yongxian Zhang’s work on short fields. See the [source map](SOURCES.md) for earlier and parallel contributions. No endorsement by any cited researcher is implied.

This release follows [the announcement of 17 December](https://github.com/ibenarb/conway99-research/blob/735fffb9b8c17b37f993715f5249737b202c9961/results/rank36/2026-12-17-v0.1/Extended_note.md) and [the clarification of contributions](https://github.com/ibenarb/conway99-research/blob/83c76240aa709c6f12e4f473e0b45e1c6161dfd2/README.md). This edition incorporates both internal reviews and the complete December 19 replay of the 016 single-star search. It is an invitation to independent review. There is no claim of external certification or journal acceptance.
