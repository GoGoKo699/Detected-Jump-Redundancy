# How many quantum states survive three identified emissions?

**What does a detector buy when the emitting sites are known?** At half filling, correcting a second spontaneous emission costs about log₂ N more logical qubits than correcting one. A third emission adds at most a constant cost for arrays of Hadamard order, including every power of two.

```math
\log_2 K_t(N)=N-\tfrac32\log_2 N+O(1),\qquad t=2,3.
```

The code superposes disjoint collections of balanced occupation strings. Every allowed site record has the same probability on every logical state. The converse allows arbitrary complex amplitudes. The construction assumes identical independent decay rates, perfect monitoring and no recovery between emissions. Finding the collections can take exponential time or more.

## Read and reproduce

- [The detector model and logical dimension](science/result.md)
- [The rank converse and a packing of disjoint codes](science/packing.md)
- [Learning guide and 30 milestones](learning/README.md) · [Related work](references/README.md)

Run `python3 verification/check.py` using Python 3.10 or later and the standard library. The [verification guide](verification/README.md) explains the finite examples and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
