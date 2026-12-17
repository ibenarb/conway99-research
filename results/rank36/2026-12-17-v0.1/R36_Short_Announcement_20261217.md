# A proposed exclusion of Seidel rank 36 for Conway’s 99-graph

**Ralph Beckmann · 17 December 2026 · Preliminary research announcement, v0.1**

I report a computer-assisted argument that the Seidel matrix $I+2A-J$ of a strongly regular graph with parameters $(99,14,1,2)$ cannot have rank **36** over $\mathbb F_7$. The argument uses no symmetry assumption. **The main computations are complete. Verification of the full argument is still in progress.**

The key question is whether the graph admits an integral $-4$ eigenvector of squared length 16. In its absence, our lattice calculation requires at least **6,254** vectors of squared length 18, counted up to sign. Our local overlap tests allow at most **6,160**. In the other direction, a search over all five support shapes for squared length 16 leaves 480 recorded cases after the individual neighbourhood tests. A separate exact computation rules out every one of those 480 cases.

The accompanying code reproduces the final calculation. In particular, we invite scrutiny of the steps that produce the 480 cases and of the derivation of the two bounds. The existence of Conway’s 99-graph remains open.

The argument builds on Alireza Afshan’s lattice and theta-series work and, especially, Yongxian Zhang’s short-vector methods, rank-34 argument and rank-36 partial results. Harrison Pedrero gives another route to the earlier rank restrictions. The accompanying note credits further contributions and documents the role of ChatGPT, Ada and Claude.

I welcome independent checks, corrections and references to earlier or concurrent work on the same question.
