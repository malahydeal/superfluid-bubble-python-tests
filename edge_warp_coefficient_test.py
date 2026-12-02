#!/usr/bin/env python3
"""Edge warp coefficient test.

C19 stencil moments:
- second moment = 12
- fourth moment ratio = 1 in axis and diagonal directions
- sixth moment ratio = 1 on axis, 3/2 on diagonal

Diagonal sixth order excess = 1/2.
Boundary coefficient candidate = excess * 6 / 361 = 3/361.
That equals xi^2/38 for xi^2 = 6/19.
"""

from itertools import product
import math

OFFSETS = []
for d in product([-1, 0, 1], repeat=3):
    if d == (0, 0, 0):
        continue
    nz = sum(v != 0 for v in d)
    if nz == 1:
        OFFSETS.append((d, 2.0))
    elif nz == 2:
        OFFSETS.append((d, 1.0))


def moment(n, power):
    return sum(w * (sum(d[i] * n[i] for i in range(3))) ** power for d, w in OFFSETS)


def main():
    axis = (1.0, 0.0, 0.0)
    diag = (1 / math.sqrt(2), 1 / math.sqrt(2), 0.0)
    axis_ratio = moment(axis, 6) / moment(axis, 2)
    diag_ratio = moment(diag, 6) / moment(diag, 2)
    excess = diag_ratio - axis_ratio
    coeff = excess * 6 / 361
    factor = 1 - coeff

    q1 = 15.34325989269505
    sum4 = 0.1612252861602497
    breakup_q1 = 3.2395105607910697
    q1_new = q1 - breakup_q1 * coeff
    sc = 2 * q1_new / sum4

    print(f"axis sixth ratio: {axis_ratio:.6f}")
    print(f"diagonal sixth ratio: {diag_ratio:.6f}")
    print(f"excess: {excess:.6f}")
    print(f"coefficient: {coeff:.12f}")
    print(f"factor: {factor:.12f}")
    print(f"S_c: {sc:.12f}")
    print(f"miss: {sc - 190:+.12f}")


if __name__ == "__main__":
    main()
