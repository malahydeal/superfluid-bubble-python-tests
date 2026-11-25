#!/usr/bin/env python3
"""Attempted derivation of rho_crit from Partin's lattice action.

Model used here (stated openly):
- Greg constants: chi0 = 19, capacity C = chi0^2 = 361, kappa = 1/63,
  B = chi0/kappa = 1197. B is the chi kinetic normalization; a static
  trap has zero kinetic energy, so B does not enter this static scan.
- Site potential: V = (rhoChi - C)^2/4 + rhoChi*rhoPsi/2 + rhoPsi^2/4.
  If chi adjusts to rhoChi = C - rhoPsi, V = C*rhoPsi/2.
  If chi does not adjust, V = C*rhoPsi/2 + rhoPsi^2/4.
  The chi-adjustment gain is therefore rhoPsi^2/4 per site.
- Exterior-area bond cost for transverse modes:
  weight/2 * |psi_target - psi_source|^2, with C19 weights face=2, edge=1.
- Density anchor: total transverse density in the trap S = x*C,
  where x = rho/rho_lab and rho_lab = 9.5e-27 kg/m^3.
  Sector B is taken as delocalized, so its relative energy is set to 0
  after the common C*S/2 term is removed.

Delta(x) = E_A - E_B = bond_cost - chi_adjustment_gain.
The zero of Delta is the derived threshold for the stated trap/mode.
This script does not hide the remaining input: the trap geometry/mode.
"""

from itertools import product

CHI0 = 19.0
C = CHI0**2
RHO_LAB = 9.5e-27
TARGET_X = 10 / 19
TARGET_RHO = 5.0e-27

OFFSETS = []
for d in product([-1, 0, 1], repeat=3):
    if d == (0, 0, 0):
        continue
    nz = sum(v != 0 for v in d)
    if nz == 1:
        OFFSETS.append((d, 2.0))  # face bond
    elif nz == 2:
        OFFSETS.append((d, 1.0))  # edge bond


def boundary_weight(sites):
    total = 0.0
    for x, y, z in sites:
        for (dx, dy, dz), w in OFFSETS:
            if (x + dx, y + dy, z + dz) not in sites:
                total += w
    return total


def uniform_trap_zero(sites):
    """Zero for a uniform trap: Delta = W*S/(2N) - S^2/(4N), S=x*C."""
    n = len(sites)
    w = boundary_weight(sites)
    s_c = 2 * w
    x_c = s_c / C
    return n, w, s_c, x_c, x_c * RHO_LAB


def mode_zero(amps):
    """Zero for a normalized mode shape on lattice sites.

    amps: dict coord -> complex amplitude, normalized to sum |amp|^2 = 1.
    Bond cost = (S/2) * Q1, gain = S^2 * sum|amp|^4 / 4.
    Zero: S_c = 2*Q1 / sum|amp|^4.
    """
    bonds = set()
    for c in amps:
        for d, w in OFFSETS:
            n = tuple(c[i] + d[i] for i in range(3))
            bonds.add((tuple(sorted([c, n])), w))
    q1 = sum(w * abs(amps.get(a, 0) - amps.get(b, 0)) ** 2 for (a, b), w in bonds)
    sum4 = sum(abs(v) ** 4 for v in amps.values())
    s_c = 2 * q1 / sum4
    x_c = s_c / C
    return q1, sum4, s_c, x_c, x_c * RHO_LAB


def main():
    print("rho_crit derivation scan from Partin lattice action")
    print(f"chi0={CHI0:.0f}, C=chi0^2={C:.0f}, rho_lab={RHO_LAB:.1e}")
    print(f"target: x=10/19={TARGET_X:.4f}, rho_crit={TARGET_RHO:.1e}")
    print(f"required S_c for target: {TARGET_X * C:.1f}")
    print()

    shapes = {
        "single site": {(0, 0, 0)},
        "flavor cube (8 corners)": set(product([0, 1], repeat=3)),
        "cross (center + 6 face)": {
            (0, 0, 0), (1, 0, 0), (-1, 0, 0),
            (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1),
        },
        "C19 cell (19 sites)": {
            (x, y, z) for x, y, z in product([-1, 0, 1], repeat=3)
            if not (x != 0 and y != 0 and z != 0)
        },
    }

    print("Uniform traps:")
    for name, sites in shapes.items():
        n, w, s_c, x_c, rho_c = uniform_trap_zero(sites)
        print(f"  {name}: N={n}, W={w:.0f}, S_c={s_c:.1f}, "
              f"x_c={x_c:.4f}, rho_crit={rho_c:.2e}")
    print()

    coords = {i: ((i >> 2) & 1, (i >> 1) & 1, i & 1) for i in range(8)}

    def embed_plus(z):
        vals = [z[0], z[1], 1j * z[1], -1j * z[0],
                z[2], z[3], 1j * z[3], -1j * z[2]]
        norm = sum(abs(v) ** 2 for v in vals) ** 0.5
        return {coords[i]: vals[i] / norm for i in range(8)}

    print("Flavor-cube sector modes:")
    for name, z in [
        ("basis mode z=(1,0,0,0)", (1, 0, 0, 0)),
        ("equal mode z=(1,1,1,1)/2", (0.5, 0.5, 0.5, 0.5)),
    ]:
        q1, sum4, s_c, x_c, rho_c = mode_zero(embed_plus(z))
        print(f"  {name}: Q1={q1:.1f}, sum|amp|^4={sum4:.3f}, "
              f"S_c={s_c:.1f}, x_c={x_c:.4f}, rho_crit={rho_c:.2e}")
    print()
    print("Result: the action gives the threshold form, but the numeric")
    print("zero depends on trap geometry/mode. Target x=10/19 needs")
    print("S_c=190.0. No tested Greg-natural trap/mode gives that exactly.")


if __name__ == "__main__":
    main()
