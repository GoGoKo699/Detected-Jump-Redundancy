# Reproducing the finite checks

Use Python 3.10 or later and the standard library from the repository root. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

The program samples permuted Walsh designs with a fixed seed and discards collections intersecting an earlier support. On up to 15 accepted designs at each size it checks every pattern through size three, including the empty one. It checks all accepted supports for disjointness. The sampled counts are examples of feasible dimensions, not optima or a proof of asymptotic packing.

## Example output

```text
8 2 accepted 28 unique blocks
16 108 accepted 3240 unique blocks
32 1794 accepted 111228 unique blocks
```

The [analytical argument](../science/packing.md) supports the general statement.

[Code](check.py) · [Model](../science/result.md)
