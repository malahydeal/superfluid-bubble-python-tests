#!/usr/bin/env python3
"""Rounded-shear helix wave scan for the rho_crit trap mode.

This scan matches wave shapes to the rho_crit threshold formula

    S_c = 2*Q1 / sum|amp|^4,    x_c = S_c / 361.

Q1 is the C19 bond cost sum weight*|Delta amp|^2.
sum|amp|^4 measures how concentrated the wave density is.

Two rounded wave families are scanned:
1. Center mode: Gaussian envelope with one azimuthal helix turn.
2. Shoulder ring mode: amplitude concentrated near the trap shoulder,
   where laminar shear peaks, with one azimuthal helix turn.

The scan finds the curve of S_c values. It does not by itself derive
rho_crit: the envelope width/shoulder radius still has to come from
bubble-contact geometry, not from fitting S_c = 190.
"""

import cmath
import math
from itertools import product

C = 361.0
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


def mode_zero(amps):
    bonds = set()
    for c in amps:
        for d, w in OFFSETS:
            n = tuple(c[i] + d[i] for i in range(3))
            bonds.add((tuple(sorted([c, n])), w))
    q1 = sum(w * abs(amps.get(a, 0) - amps.get(b, 0)) ** 2 for (a, b), w in bonds)
    sum4 = sum(abs(v) ** 4 for v in amps.values())
    s_c = 2 * q1 / sum4
    return q1, sum4, s_c, s_c / C


def normalized(amps):
    norm = sum(abs(v) ** 2 for v in amps.values()) ** 0.5
    return {c: v / norm for c, v in amps.items()}


def center_mode(w, k):
    amps = {}
    for x, y, z in product(range(-3, 4), repeat=3):
        r2 = x * x + y * y + z * z
        theta = math.atan2(y, x) if (x or y) else 0.0
        amp = math.exp(-r2 / (2 * w * w)) * cmath.exp(1j * (theta + k * z))
        if abs(amp) > 1e-5:
            amps[(x, y, z)] = amp
    return normalized(amps)


def ring_mode(r0, w, k):
    amps = {}
    for x, y, z in product(range(-3, 4), repeat=3):
        rho = math.hypot(x, y)
        theta = math.atan2(y, x) if rho else 0.0
        amp = (
            math.exp(-((rho - r0) ** 2) / (2 * w * w))
            * math.exp(-(z * z) / (2 * w * w))
            * cmath.exp(1j * (theta + k * z))
        )
        if abs(amp) > 1e-5:
            amps[(x, y, z)] = amp
    return normalized(amps)


def main():
    print("Rounded-shear helix wave scan")
    print(f"target S_c={TARGET_SC:.1f}, x_c={TARGET_SC / C:.4f}, "
          f"rho_crit={TARGET_SC / C * RHO_LAB:.2e}")
    print()
    print("Center Gaussian helix modes (k=0):")
    for w in [0.6, 0.7, 0.75, 0.8, 0.9]:
        q1, sum4, s_c, x_c = mode_zero(center_mode(w, 0.0))
        print(f"  w={w:.2f}: Q1={q1:.2f}, sum4={sum4:.4f}, "
              f"S_c={s_c:.1f}, x_c={x_c:.4f}")
    print()
    print("Shoulder ring helix modes (k=0):")
    for r0, w in [(0.5, 0.25), (0.7, 0.25), (0.7, 0.35), (1.0, 0.5)]:
        q1, sum4, s_c, x_c = mode_zero(ring_mode(r0, w, 0.0))
        print(f"  R0={r0:.1f}, w={w:.2f}: Q1={q1:.2f}, sum4={sum4:.4f}, "
              f"S_c={s_c:.1f}, x_c={x_c:.4f}")
    print()
    print("Curve found: S_c rises as the wave spreads out.")
    print("Target crossing exists, but width/shoulder radius must come")
    print("from bubble-contact geometry. Fitting them to 190 is not a derivation.")


if __name__ == "__main__":
    main()
