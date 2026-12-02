#!/usr/bin/env python3
"""Magnetic polarization gate for the gravity rho test.

This script does not fit the twist to S_c = 190.
It checks angle rules that could come from geometry or magnetic flux.
The diagnostic angle from the earlier scan is printed only as a target
for comparison. It is not used to build any candidate.
"""

import cmath
import importlib.util
import math

PATH = "/home/hatch/workspace/research_notes/gravity-rho-test-20261201/gravity_rho_test.py"
spec = importlib.util.spec_from_file_location("gravity_rho_test", PATH)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


def normc(vals):
    n = math.sqrt(sum(abs(v) ** 2 for v in vals.values()))
    return {k: v / n for k, v in vals.items()}


def base_mode():
    mat = g.laplacian()
    center = [1.0 if s == (0, 0, 0) else 0.0 for s in g.SITES]
    rho = g.solve(mat, center)
    return normc({s: math.sqrt(rho[g.INDEX[s]]) for s in g.SITES})


def sc_for_k(base, k):
    amps = normc({s: v * cmath.exp(1j * k * s[2]) for s, v in base.items()})
    q1, sum4, s_c, x_c, rho_c = g.mode_stats(amps)
    return q1, sum4, s_c, x_c, rho_c


def main():
    base = base_mode()
    print("Magnetic polarization gate")
    print("Target S_c = 190. Candidate angles must come from a rule.")
    print()

    candidates = [
        ("bond ratio arctan(2)", math.atan2(2, 1)),
        ("pi/3", math.pi / 3),
        ("pi/4", math.pi / 4),
        ("acos(9/19)", math.acos(9 / 19)),
        ("acos(8/19)", math.acos(8 / 19)),
        ("flux 1/6 turn", 2 * math.pi / 6),
        ("flux 3/17 turn", 2 * math.pi * 3 / 17),
        ("flux 7/40 turn", 2 * math.pi * 7 / 40),
    ]

    for name, k in candidates:
        q1, sum4, s_c, x_c, rho_c = sc_for_k(base, k)
        print(
            f"{name}: k={k:.9f} rad, deg={math.degrees(k):.6f}, "
            f"S_c={s_c:.6f}, miss={s_c - 190:+.6f}, rho_crit={rho_c:.3e}"
        )

    print()
    print("Diagnostic only: k=1.101749518225 rad gives S_c=190.")
    print("That angle is not a pass unless geometry or magnetic flux forces it.")


if __name__ == "__main__":
    main()
