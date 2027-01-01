# The rank converse and a packing of disjoint codes

## A rank bound for arbitrary codes

For t≥2 and each logical basis state ψ_a the N vectors n_i ψ_a have the same Gram matrix G of rank r. Different a give orthogonal spans since n_i n_j compresses to a scalar. Thus Kr≤B=binom(N,N/2), K the number of logical levels.

```math
G_{ij}=\langle\psi_a|n_i n_j|\psi_a\rangle,\qquad Kr\le B.
```

Every occupied string in every ψ_a is orthogonal to the real kernel of G, by summing the squared norm of ∑ c_i n_i ψ_a. An r-dimensional real space meets the binary cube in at most 2^r points by projection on r independent coordinates. Therefore K≤2^r as well. Splitting at r=N/2 gives K≤2B/N for large N, even for codes using overlapping complex amplitudes. The same proof bounds all fixed weights by O(B/N), B the central binomial coefficient.

## A code from balanced rows

Normalize any N×N real Hadamard with first row all positive. Its remaining N−1 rows are balanced. Use both signs of each row, identifying plus sites with occupations. The resulting uniform distribution has zero first and third sign moments and pair moment −1/(N−1) for distinct coordinates by column orthogonality. Hence every permutation of these rows' coordinates has exactly the same occupancy moments through degree three.

Pick many such collections with disjoint supports and use a uniform coherent superposition on each as one basis state. Orthogonality, diagonal monomial compression and exact recovery follow. Sylvester doubling gives all dyadic orders.

For instance the common probability of occupying a prescribed triple is the average over all triples in a balanced string. It equals the ratio of the number of triples among N/2 sites to the number among N sites. After a known jump set, the surviving branches of distinct codewords have disjoint support since restoring the dropped occupations recovers their original strings.

## The packing problem

Take as vertices the v=B/2 balanced strings modulo complement, and as k=N−1 element hyperedges the permuted row sets modulo signs. This is a regular multihypergraph of degree D. The pair codegree is at most $`\Delta=2(k-1)D/\binom{N/2}{N/4}^2`$. Conditioned on one row all other rows are balanced and orthogonal to it and are uniform over those complementary pairs. Thus Δ≤poly(N)D/v. We prove a matching of size at least $`\lfloor10^{-4}v/k\rfloor`$, without using a fixed-uniformity theorem.

To compute the codegree, fix a balanced row. A second orthogonal row must contain exactly N/4 plus signs on each of its two halves. The stabilizer of the first row permutes the compatible rows transitively. Division by two identifies complementary signs, giving the stated factor.

## A stopped greedy process

Choose a random surviving edge uniformly at each step, deleting its vertices and intersecting edges. Set v_i=v−ki, d_0=D and $`d_{i+1}=d_i(1-k(k-1)/v_i)`$. Until T=$`\lfloor10^{-4}v/k\rfloor`$, d_i≥D exp(−0.001k) and v_i≥0.99v.

For each vertex x track X_x=deg_i(x)−d_i while alive and freeze the current error on its deletion step and thereafter. Stop all processes as soon as the maximal live absolute error E_i exceeds d_i/2. Before stopping, H_i, the number of surviving edges, lies in v_i(d_i±E_i)/k.

## Controlling one deletion

For a surviving edge through x the number of choices deleting it without deleting x lies between (k−1)(d_i−E_i)−k²Δ and (k−1)(d_i+E_i). This is the union bound with pairwise subtraction on the other k−1 vertices and exclusion of hits on x.

```math
\frac{v_i(d_i-E_i)}{k}\le H_i\le\frac{v_i(d_i+E_i)}{k}.
```

Dividing by H_i and summing over edges through x gives an expected loss within 20 k² E_i/v + 4 k³Δ/v of k(k−1)d_i/v_i.

The target decrement is counted only when x survives, with deletion probability at most 3k/v_i, adding at most 5k³D/v². In particular the absolute conditional drift of each error is at most 30 k² E_i/v + 10k³(Δ+D/v)/v. Each increment has absolute size at most kΔ+2k²D/v by the same codegree bound on a chosen edge avoiding x.

## Completing a constant fraction

Center these increments by their conditional means. By Azuma and a union bound over all v vertices and at most v times, with probability tending to one every centered cumulative sum stays below D v^(−1/4) in absolute value, since the squared jump sum is at most poly(N)D²/v.

Then the maximal absolute error including frozen vertices is bounded through the stopping step by $`[Dv^{-1/4}+10k^3(\Delta+D/v)]\exp(30k^2T/v)`$, by discrete Gronwall. This is o(D exp(−0.001k)) since log v∼N log 2.

Thus no stop occurs early and all T steps succeed. Choosing the disjoint designs gives K=Ω(B/N). This is an existence argument with potentially exponential or larger preprocessing, with no efficient implementation claim.

[Model and claim](result.md) · [Related work](../references/README.md) · [Reproduction guide](../verification/README.md)
