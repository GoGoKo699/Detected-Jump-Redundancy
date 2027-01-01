# The detector model and logical dimension

With identified emitting sites and no intermediate recovery, the largest half-filled quantum code correcting two or three emissions has dimension Θ(binom(N,N/2)/N) along Hadamard orders, including powers of two.

```math
\log_2 K_t(N)=N-\tfrac32\log_2 N+O(1),\qquad t=2,3.
```

## Identified emissions

Use equal independent amplitude decay for two-level sites with initial fixed excitation N/2. The exact detector record lists each decayed site. No re-excitation occurs before final recovery. No-click segments act as common factors at each remaining weight. On a fixed set S of up to t distinct emissions the jump has squared modulus $`\prod_{i\in S}n_i`$ for site occupation projectors n_i. Thus exact coherent recovery is equivalent to every such monomial compressing to a scalar on the code. Necessity follows from input-independent branch probabilities or flagged Knill–Laflamme, sufficiency by reversing the scaled isometry on every nonzero branch. No cross-pattern conditions apply. The code must preserve an external reference.

```math
P\left(\prod_{i\in S}n_i\right)P=\lambda_S P,\qquad |S|\le t.
```

Here P projects onto the code. Distinct detector labels make the cross terms vanish in the enlarged error space. The common no-click factors multiply the scalars on both sides and do not affect the criterion.

## What a second emission costs

For one identified jump, pair each balanced string with its complement and take their normalized equal superposition. Every site has occupation probability 1/2 on each pair. Distinct pairs have disjoint support, so all off-diagonal occupation matrix elements vanish. This gives half the dimension of the full balanced subspace and establishes the single-jump order.

Together the bounds give log₂ K=N−(3/2)log₂ N+O(1) on these orders. A second identified jump therefore costs another log₂ N logical qubits beyond single-jump redundancy, while the third changes at most a bounded term. The theorem does not cover missed photons, coherent mixtures of site labels, or feedback between jumps.

## Limits of the record

The site flag is part of the channel output. This is an exact guarantee for each permitted record, with no statement on the probability of staying below the budget in any specified time interval. The receiver can use a separate recovery for each recorded loss set.

## A concrete case

The eight-site Walsh table gives seven complementary pairs per design. Two disjoint designs give two logical levels. Every triple is contained in exactly one of each design’s 14 rows, so that branch has probability 1/14 before the common loss factor. The detector can report the same triple without revealing the logical value.

[Continue to the proof](packing.md) · [Prior work](../references/README.md) · [Finite checks](../verification/README.md)
