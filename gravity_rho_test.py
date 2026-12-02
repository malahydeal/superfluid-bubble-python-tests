#!/usr/bin/env python3
"""Gravity sets rho test, first pass.

Question:
Can Joe's gravity state set the density profile, and can that profile give
S_c = 190 without plugging in rho_crit, x_c, or S_c?

Model for this first pass:
- Use the C19 cell: 3x3x3 sites with the 8 corners removed.
- Bonds use the existing C19 weights: face weight 2, edge weight 1.
- Gravity is the still point. Flux flows toward it.
- The density profile is the steady response of the C19 Laplacian to a
  central still point source, with zero density outside the cell.
- The mode amplitude is sqrt(density), normalized. A second sensitivity
  case uses density itself as the amplitude.

Threshold form reused from rho_crit_derivation.py:
Delta(S) = S*Q1/2 - S^2*sum4/4
S_c = 2*Q1/sum4
x_c = S_c/361
rho_crit = x_c * 9.5e-27

No fitted width is used. No target value is used to build the profile.
"""

from itertools import product
import math

CHI0 = 19.0
C = CHI0**2
RHO_LAB = 9.5e-27
TARGET_SC = 190.0

OFFSETS = []
for d in product([-1, 0, 1], repeat=3):
    if d == (0, 0, 0):
        continue
    nz = sum(v != 0 for v in d)
    if nz == 1:
        OFFSETS.append((d, 2.0))
    elif nz == 2:
        OFFSETS.append((d, 1.0))

SITES = [
    (x, y, z)
    for x, y, z in product([-1, 0, 1], repeat=3)
    if not (x != 0 and y != 0 and z != 0)
]
INDEX = {site: i for i, site in enumerate(SITES)}


def laplacian():
    n = len(SITES)
    mat = [[0.0] * n for _ in range(n)]
    for site in SITES:
        i = INDEX[site]
        diag = 0.0
        for d, w in OFFSETS:
            nb = tuple(site[k] + d[k] for k in range(3))
            diag += w
            if nb in INDEX:
                mat[i][INDEX[nb]] -= w
        mat[i][i] = diag
    return mat


def solve(mat, rhs):
    n = len(rhs)
    aug = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot][col]) < 1e-12:
            raise ValueError("singular matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        div = aug[col][col]
        aug[col] = [v / div for v in aug[col]]
        for row in range(n):
            if row == col:
                continue
            factor = aug[row][col]
            if factor != 0.0:
                aug[row] = [v - factor * p for v, p in zip(aug[row], aug[col])]
    return [aug[i][-1] for i in range(n)]


def mode_stats(amps):
    bonds = set()
    for c in amps:
        for d, w in OFFSETS:
            n = tuple(c[i] + d[i] for i in range(3))
            bonds.add((tuple(sorted([c, n])), w))
    q1 = sum(w * abs(amps.get(a, 0) - amps.get(b, 0)) ** 2 for (a, b), w in bonds)
    sum4 = sum(abs(v) ** 4 for v in amps.values())
    s_c = 2 * q1 / sum4
    return q1, sum4, s_c, s_c / C, (s_c / C) * RHO_LAB


def normalized(values):
    norm = math.sqrt(sum(v * v for v in values.values()))
    return {k: v / norm for k, v in values.items()}


def report(name, amps):
    q1, sum4, s_c, x_c, rho_c = mode_stats(amps)
    miss = s_c - TARGET_SC
    pct = 100 * miss / TARGET_SC
    print(
        f"{name}: Q1={q1:.6f}, sum4={sum4:.6f}, S_c={s_c:.6f}, "
        f"x_c={x_c:.6f}, rho_crit={rho_c:.3e}, miss={miss:+.3f} ({pct:+.2f}%)"
    )
    return s_c


def main():
    print("Gravity sets rho test, first pass")
    print(f"C={C:.0f}, rho_lab={RHO_LAB:.1e}, target S_c={TARGET_SC:.1f}")
    print(f"required Q1/sum4 for target: {TARGET_SC / 2:.1f}")
    print()

    mat = laplacian()

    center_source = [1.0 if site == (0, 0, 0) else 0.0 for site in SITES]
    rho_center = solve(mat, center_source)
    density_center = {site: rho_center[INDEX[site]] for site in SITES}

    uniform_source = [1.0 for _ in SITES]
    rho_uniform = solve(mat, uniform_source)
    density_uniform = {site: rho_uniform[INDEX[site]] for site in SITES}

    cases = [
        ("gravity center, amp=sqrt(rho)", normalized({k: math.sqrt(v) for k, v in density_center.items()})),
        ("gravity center, amp=rho", normalized(density_center)),
        ("uniform source, amp=sqrt(rho)", normalized({k: math.sqrt(v) for k, v in density_uniform.items()})),
        ("uniform source, amp=rho", normalized(density_uniform)),
        ("control uniform mode", normalized({site: 1.0 for site in SITES})),
        ("control single site", {(0, 0, 0): 1.0}),
    ]

    results = {}
    for name, amps in cases:
        results[name] = report(name, amps)

    print()
    best_name = min(results, key=lambda name: abs(results[name] - TARGET_SC))
    print(f"closest case: {best_name}, S_c={results[best_name]:.6f}")
    if abs(results[best_name] - TARGET_SC) < 1e-6:
        print("PASS: S_c=190 falls out exactly.")
    else:
        print("FAIL for exact closure: S_c=190 does not fall out of this first gravity profile.")
        print("This does not kill the route. It says the still point profile needs a sharper rule.")


if __name__ == "__main__":
    main()
