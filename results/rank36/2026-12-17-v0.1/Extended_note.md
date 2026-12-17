# A proposed exclusion of Seidel rank 36 for Conway’s 99-graph

**Ralph Beckmann · Conway 99 project · 17 December 2026**  
**Preliminary research announcement · Version 0.1 · Claim under review**

We report a computer-assisted argument for the following claim. The main searches have finished. The verification of completeness described below is still in progress.

> **Claim under review.** Let $A$ be the adjacency matrix of a strongly regular graph with parameters $(99,14,1,2)$. Then
>
> $$\operatorname{rank}_{\mathbb F_7}(I+2A-J)\ne 36,$$
>
> where $J$ is the all-ones matrix.

No automorphism hypothesis is used. Changing the sign of the Seidel matrix leaves its rank unchanged. In the convention using $A-3I$ on the full vertex space, the excluded value would be **37**. Indeed, modulo seven the constants split off because $99\equiv1$. The Seidel matrix kills the constants and agrees with $2(A-3I)$ on the zero-sum subspace. On the constants, $A-3I$ acts by $11\not\equiv0$.

The argument for rank 36 is independent of the earlier exclusions of other ranks. Combined with either of the reported reductions to $\{36,38,40,42\}$ by Zhang and Pedrero, it would leave $38,40,42$. The existence of the graph remains open.

## The proposed advance

Assume rank 36 throughout. Write $a$ and $b$ for the numbers of integral eigenvectors of $A$ with eigenvalue $-4$ and squared Euclidean lengths 16 and 18, respectively, **up to overall sign**. Thus the oriented counts used in earlier work are $N_{16}=2a$ and $N_{18}=2b$. All counts refer to the same graph.

The argument has two parts. A comparison of lattice counts with a local packing bound would force $a>0$. A separate search for an extension of a single norm-16 support would force $a=0$. The proposed contributions are the specific rank-36 inequality, the exclusion of three norm-18 supports at a common rooted set in the absence of norm 16, and the extension test covering all five norm-16 shapes.

### 1. Why a norm-16 vector would have to exist

The calculation uses the norm-14 exclusion at rank 36, due to Zhang. A second input is a local bound proved by case analysis in our project. Each triangle lies in at most two induced $3\times3$ rook graphs under the rank constraint. Counting the 231 triangles and the six triangles per rook graph gives $G\le77$ for the total number $G$. **The local bound is used again** to control marked families of prisms. A stronger bound on $G$ alone cannot replace it.

The calculation combines theta-series identities for the projected lattice and its extensions with counts of short vectors, including contributions from disjoint triangles with no edge joining them. Our proposed inequality is

$$
588816548047728\,(2a)+97322540298984\,(2b)
\ \ge\ 1217177783118513216.
$$

If $a=0$, division and rounding up give $b\ge6254$.

For the opposing bound, mark a vertex $x$ and four neighbours $Q$ from four different edges of the matching induced on its neighbourhood. There are exactly

$$
99\binom{7}{4}2^4=55\,440
$$

such choices. Each norm-18 support is connected, bipartite and 4-regular, with nine vertices of each sign. It contributes 18 marks, one at each vertex after orienting the vector positively there.

For two distinct supports sharing a mark, the common-root overlap bound gives inner product at least seven. Without squared lengths 14 and 16, their nonzero difference has squared length at least 18, so the inner product is at most nine. For three supports the only sorted triples of pairwise inner products are therefore

$$
777,\ 778,\ 779,\ 788,\ 789,\ 799,\ 888,\ 889,\ 899,\ 999.
$$

Here $789$ denotes $(7,8,9)$. The project’s finite intersection and covering tests reject all ten patterns. If this case division and its implementation are complete, every mark has multiplicity at most two. It follows that

$$
18b\le 2\cdot55\,440,\qquad b\le6160,
$$

contradicting $b\ge6254$. Equivalently, the oriented count would have to be at least 12,508 and at most 12,320. This argument uses no rank-34 lower bound.

### 2. Why a norm-16 vector would be impossible

Such a vector has independent sign classes of size eight. The other vertices meet each sign class in the same number of neighbours. There are eight vertices of height two ($H$), 64 of height one ($Y$) and eleven of height zero ($Z$). The case with an edge in $H$ is treated separately. For independent $H$, the two sign classes together with $H$ and $Z$ give a 35-vertex core.

Our enumeration covers the five support shapes classified by Zhang. Before the cycle restriction, Zhang’s table and our enumeration both give 4,985 labelled configurations. Our enumeration keeps 478 orbits preserving the two sides before identifying a support with its sign reversal, leaving 338. Zhang’s count of 466 side-preserving orbits applies a cycle restriction before taking these orbits. The different conventions account for the difference.

| Deficiency cycles | Orbits allowing sign reversal | Search intervals | Core occurrences passing the single-star tests |
|---|---:|---:|---:|
| 8 | 163 | 32,040 | 172 |
| 6 + 2 | 82 | 3,253 | 198 |
| 4 + 4 | 67 | 16,600 | 20 |
| 4 + 2 + 2 | 22 | 150 | 82 |
| 2 + 2 + 2 + 2 | 4 | 4 | 8 |
| **Total** | **338** | **52,047** | **480** |

Every vertex of $H$ has six neighbours in $Y$. Extending the core by the six neighbours of one such vertex gives a star on 41 vertices. The tests use degrees, common-neighbour counts, the rank over $\mathbb F_7$ and positive semidefiniteness of principal submatrices of $D=27I-9A+J$. The identity $A^2=12I-A+2J$ implies $D^2=63D$, and $D\equiv-(I+2A-J)\pmod7$.

The final test on **the supplied list of 480 occurrences** has been reproduced with a fresh build. Two explicit negative quadratic forms reject two cores. In 477 cases two stars cannot agree on their common neighbours. One case needs four stars. The search uses 958 star lists and 4,279,878 rank tests. All 11,996 matrices reaching the final positivity check were tested by exact integer arithmetic.

The last case illustrates the obstruction. With the supplied zero-based numbering, the pairs $(20,17),(17,19),(19,21)$ each require one common neighbour in $Y$. The middle pair has two candidate neighbourhoods on the core,

$$
W_1=\{2,12,17,19,27,31,33\},\qquad
W_2=\{1,8,17,19,26,30,34\}.
$$

Compatibility with the star at 20 forces $W_1$ at 17. Compatibility with the star at 21 forces $W_2$ at 19. A unique common neighbour cannot have both neighbourhoods.

## Verification status

We have rerun the short consistency checks on an export of the project sources with original line endings, checked the numerical bound for all 78 values of $G$ from 0 to 77, and matched the 480 records to the 299 contributing search intervals. The endpoint calculation above was rebuilt from source. These are internal checks. They use some of the same programs as the original searches.

Two questions matter for a full proof.

1. Does the derivation of the projected-lattice inequality, including the local triangle bound, hold under precisely the same assumptions as the ten exclusions? The underlying counts, signs, multiplicities and the completeness of the finite case divisions require joint review.
2. Could any admissible star have been lost **before** the list of 480 was produced? The earlier searches used floating-point arithmetic to propose integer witnesses. A proposed bound for the 41-vertex test is being checked. The audit must justify every rejection, including conversions and exceptional values, or replace the affected filters by a safely reproducible computation. The exact final test only deals with the list it receives.

The file `Arithmetic/Rank36Bound.js` supplies the arithmetic comparison. The accompanying `Evidence` directory contains the recorded transition and the code and data for the final 480 cases. It covers only that part of the argument.

The internal source snapshot used for the search journals is `3cc1ffe01a0f6484ca40020bf2f785eaed9fdf04`. The later endpoint calculation is separate. The SHA-256 digest of its ordered input file `kerne480.jsonl` is `14cb3386ee71c09ab9a2d8945e219c5838244ec1296c6fa2f8d871598e4249df`. The digest of the reproduced output `direkt.txt` is `163220f96aec0bb2c6252066a4c7fbc7b61e00344c34451bc2ab54425eb32103`. These identifiers allow comparisons across versions. They do not establish completeness.

## Sources and attribution

John H. Conway stated the [99-graph question as Problem 2 in his 2017 update](https://oeis.org/A248380/a248380.pdf). The following sources distinguish mathematical antecedents from related work. We welcome references to earlier or concurrent work on the same exclusion.

**Lattices and short eigenvectors.** Alireza Afshan’s [Conway 99 Research archive](https://github.com/YesterdaysLemon/conway-99-research/blob/85e705cc6c2a14d123120c93a847e30aaab1789e/CITATION.cff) records the [rank-44 lattice](https://github.com/YesterdaysLemon/conway-99-research/tree/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave66-spherical-code-shift), the [level-seven neighbour and short vectors](https://github.com/YesterdaysLemon/conway-99-research/tree/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave71-modular-theta-extension), the [Fricke calculation](https://github.com/YesterdaysLemon/conway-99-research/tree/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave86-level7-exact), and the [all-rank scalar comparison](https://github.com/YesterdaysLemon/conway-99-research/tree/85e705cc6c2a14d123120c93a847e30aaab1789e/attempts/wave101-all-rank-level7-lp). The archive states its own verification limits. These are important antecedents of the present use of several lattice counts.

**The closest antecedents are Yongxian Zhang’s.** His [rank-34 argument](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/rank-34-exclusion/README.md) compares a required number of short vectors with a packing bound. We use this strategy, and draw on his [signed-support and rooted counting methods](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/short-support-packing/README.md), [marked coset calculations](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/marked-coset-shells/README.md) and [norm-14 exclusion at rank 36](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/rank36-no-fano.md). For squared length 18 see his [overlap and switching arguments](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/exclusion.md), [rooted overlap analysis](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/panel-heights.md) and [special triple obstruction](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/norm18-dot8-star.md). For squared length 16 see his [five shapes](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md), [height-two edges](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/norm16-edge-and-cube.md), [cube exclusion](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/q4-excluded-r36.md) and [conflict-graph restriction](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-r36-conflict-forest.md). His [rank-by-rank summary](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/README.md) explicitly leaves the full rank-36 case open. His [global rook-grid bound](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/grid-bound-64/README.md) concerns a different quantity from the local bound needed here.

**Other approaches to rank.** Harrison Pedrero gives [another reduction to four possible ranks](https://github.com/harrisonpedrero/conway-99-graph/blob/d867fb0bc52dbcdeaf23a57020d141ae83391b4f/proofs/05_modular_ranks_f3_f7.md). We cite it for context. The argument for the single value 36 does not depend on either route to the four-value list. [ProofAtlas](https://www.proofatlas.ai/collaboration/conways-99-graph-conjecture/) records further modular-rank work and outstanding verification questions.

**Parallel work on the geometry.** Relevant comparisons include [Peiwei Wu and Qian Peng on prisms and rook graphs](https://github.com/zxcipo753/conway99-symmetry-free-exclusions/blob/2f75a9f4618ad83423055dbef4a96e50df05479c/README.md), [Cinna Davis on grids and triangles](https://github.com/1337isnot1337/conway-99/blob/483b97d5f3799a25b64244ab7a628b11eacfd485/research/grids-and-triangles/grid_intersections.md), [Tom Maciejewski on hexagons](https://certxiv.org/abs/certxiv%3A2611.00004), [the crossing-count argument contributed by @orda-aska](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/), and [Andrew Buchanan on grid counts, triangle pairs and rank 34](https://github.com/andrew-buchanan/Conway99/blob/abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6/README.md). [Andrea Marchello’s Diehard99](https://github.com/MABS3D/diehard99/blob/3d95a4347d388ae12c61db035d22f5d7e785622f/README.md) and [mizopl’s local Seidel-block and square observations](https://github.com/mizopl/conway-99-graph/issues/1#issuecomment-7297119595) also address related geometry. We acknowledge Dilan Djematene’s [work on automorphisms](https://doi.org/10.5281/zenodo.23305123) and discussions of geometric counting. The symmetry results are not hypotheses of this argument.

**Use of AI.** Ralph Beckmann directed the project. OpenAI’s ChatGPT, including the assistant known in the project as Ada, and Anthropic’s Claude contributed substantially to the mathematical arguments, program generation, case searches and checks. Claude implemented a separate search for triangles in exactly three grids. Ada examined the support classification, the height-two edge case and the generation of zero-height subgraphs. The OpenAI work also included the lattice comparison, triple tests, main extension search and final compatibility check. These contributions constitute internal project work. External peer review and formal verification of the full claim are outstanding.
