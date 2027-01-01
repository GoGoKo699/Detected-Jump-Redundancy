"""The program samples permuted Walsh designs with a fixed seed and discards collections intersecting an earlier support. Run from the repository root."""
from itertools import combinations
import random, math
random.seed(709)
for n in [8, 16, 32]:
    p = list(range(n))
    taken = set()
    accepted = []
    for trial in range(1800):
        random.shuffle(p)
        rows = [sum((1 << i for i in range(n) if (a & p[i]).bit_count() % 2 == bit)) for a in range(1, n) for bit in (0, 1)]
        if taken.isdisjoint(rows):
            accepted.append(rows)
            taken.update(rows)
    for rows in accepted[:15]:
        for t in [0, 1, 2, 3]:
            ideal, remainder = divmod(math.comb(n // 2, t) * len(rows), math.comb(n, t))
            assert remainder == 0
            for c in combinations(range(n), t):
                b = sum((1 << i for i in c))
                assert sum((x & b == b for x in rows)) == ideal
    assert len(taken) == len(accepted) * 2 * (n - 1)
    print(n, len(accepted), 'accepted', len(taken), 'unique blocks')
