# Learning guide to how many quantum states survive three identified emissions?

## Source bridge

[E. Knill et al., Introduction to Quantum Error Correction, arXiv v1 (2002)](https://arxiv.org/pdf/quant-ph/0207170v1)

See the error-product criterion in equations (37) and (39), pp. 30–31. Appending orthogonal classical flags to each jump operator turns every cross-record product into zero. The remaining diagonal products are occupancy monomials. This establishes the bridge to the code condition. The rank bound and growing-size packing are further arguments.

The first 11 milestones translate the detector record into diagonal compression conditions. The next 19 connect a dimension bound to a packing large enough to meet its order.

Within each section, the question builds on the preceding entry unless a different dependency is given. The left column identifies the starting point and the right column points to the argument.

## Background

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What carries a logical level? | View a code as a subspace of the half-excited register. [Model](../science/result.md) |
| M02 · M01 | How does a site jump change an occupation string? | A lowering operator annihilates an empty site and clears an occupied one. [Model](../science/result.md) |
| M03 · M02 | Why does a silent detector matter? | Equal rates make no-click evolution scalar inside each fixed weight. [Model](../science/result.md) |
| M04 · M03 | Why can different orders share a recovery? | Distinct-site lowerings commute and their intervening no-click factors are scalar. [Model](../science/result.md) |
| M05 · M04 | What does exact quantum recovery preserve? | Include a reference to rule out a decoder that only identifies basis labels. [Source](https://arxiv.org/pdf/quant-ph/0207170v1) |
| M06 · M05 | Which error products need checking? | Apply the compression criterion to a complete set of branch operators. [Source](https://arxiv.org/pdf/quant-ph/0207170v1) |
| M07 · M06 | How does the classical label change that test? | Orthogonal flags eliminate products between distinct records. [Model](../science/result.md) |
| M08 · M07 | What survives in a single record? | Its squared operator is a product of site occupations. [Model](../science/result.md) |
| M09 · M08 | Why must this product compress to a scalar? | A record whose probability depends on the logical state leaks information. [Model](../science/result.md) |
| M10 · M09 | What if the scalar is zero? | Impossible records impose no recovery burden, while positive ones define scaled isometries. [Model](../science/result.md) |
| M11 · M10 | How far does the familiar complementary pair go? | Its single-site balance need not persist for occupied pairs. [Context](../references/README.md) |

## Research argument

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M12 · M11 | What does a two-site condition reveal? | The vectors formed by individual occupation projectors have one common Gram matrix. [Proof](../science/packing.md) |
| M13 · M12 | Why do ranks add? | Distinct logical labels give orthogonal spans even when their string supports overlap. [Proof](../science/packing.md) |
| M14 · M13 | How can a low-rank Gram matrix hurt? | Its kernel forces every occupied binary string into the same low-dimensional space. [Proof](../science/packing.md) |
| M15 · M14 | How many cube points fit there? | Select independent coordinates to bound support by two raised to the rank. [Proof](../science/packing.md) |
| M16 · M15 | Which rank regime is restrictive? | Compare the support estimate to the ambient dimension divided by rank. [Proof](../science/packing.md) |
| M17 · M11 | How do signed Hadamard rows encode occupations? | Removing a constant row leaves balanced strings. [Proof](../science/packing.md) |
| M18 · M17 | Why include complementary signs? | Odd moments vanish and column orthogonality fixes every pair moment. [Proof](../science/packing.md) |
| M19 · M18 | How do sign moments determine click probabilities? | Expand occupancy products through degree three. [Proof](../science/packing.md) |
| M20 · M19 | Why demand disjoint row collections? | Diagonal observables have zero matrix elements between their superpositions. [Proof](../science/packing.md) |
| M21 · M20 | How does an eight-site example behave? | Check all triples, including records not selected by the decoder. [Checks](../verification/README.md) |
| M22 · M21 | How can many such codes coexist? | Treat a complementary pair as one vertex and a row collection as an edge. [Proof](../science/packing.md) |
| M23 · M22 | What controls pair overlaps? | Counting orthogonal rows bounds how many edges can share two prescribed vertices. [Proof](../science/packing.md) |
| M24 · M23 | Why does a fixed-size matching theorem need care? | The number of rows per design grows with N. [Proof](../science/packing.md) |
| M25 · M24 | How does choosing an edge change degrees? | Count nearby edges removed without deleting a fixed tracked vertex. [Proof](../science/packing.md) |
| M26 · M25 | Why freeze some errors? | Stopping before irregularity keeps drift estimates valid on every tracked step. [Proof](../science/packing.md) |
| M27 · M26 | What prevents random fluctuations from dominating? | Use the codegree bound on jumps and then sum the martingale tail estimates. [Proof](../science/packing.md) |
| M28 · M27 | Why does tracking last long enough? | Compare the accumulated drift error with the falling predicted degree. [Proof](../science/packing.md) |
| M29 · M28 | What becomes a logical register? | Convert the constant-fraction matching into coherent disjoint basis vectors. [Proof](../science/packing.md) |
| M30 · M16,M29 | What changes from one emission to three? | Combine both bounds in qubits and preserve the exact scope of the detector model. [Model](../science/result.md) |

[Overview](../README.md) · [Sources](../references/README.md)
