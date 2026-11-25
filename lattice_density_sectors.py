#!/usr/bin/env python3
"""
Density-Dependent Sector Masses on Greg Partin's Lattice
=========================================================

Joe Bolle, November 2026.

This script is the next step in rebuilding Greg Partin's lattice for Joe's
theory: the sector masses now DEPEND on superfluid density.

The chain Joe decided (2026-11-25):
    density sets mass, mass sets speed
    E^2 = (pc)^2 + (mc^2)^2

Sector B is LIGHT, not massless (Joe's call, 2026-11-25):
    - Neutrino-like: tiny nonzero mass (~0.1 eV)
    - Electron is 511,000 eV; neutrinos are under 1 eV
    - Light matches reality AND keeps the math finite
      (the readout divides by mass, so zero would break it)
    - The lightness is NOT the mechanism. The density coupling is.

What this script does:
  1. Reuses Greg's lattice setup (3x3x3 sites, Dirac dispersion check)
  2. Gives each sector a density-dependent mass r_A(rho), r_B(rho)
  3. Checks the Dirac dispersion still holds at every density
  4. Checks sector A dominates at high density, B at low density
  5. Checks the speeds: light sector near c at low density,
     heavy sector slower at high density
  6. Finds exactly where the sector switch happens (the 50% point)

What this script does NOT do (honest limits, see SUMMARY):
  - It does NOT derive r_A(rho) or r_B(rho). The functional forms are
    CHOSEN inputs, stated plainly below.
  - It does NOT derive rho_crit. rho_crit = 5e-27 kg/m^3 is an input.
  - It does NOT derive trap radii. Those are still inputs.
  What it tests is CONSISTENCY: IF the masses depend on density this way,
  does the Dirac check still hold, do the sectors switch sharply, and do
  the speeds behave the way E^2 = (pc)^2 + (mc^2)^2 requires?

Usage:
    python lattice_density_sectors.py

Requirements: Python 3.6+ standard library only (no pip installs needed).
"""

import math

print("=" * 70)
print("DENSITY-DEPENDENT SECTOR MASSES ON GREG'S LATTICE")
print("=" * 70)
print()

# ============================================================================
# PART 1: GREG'S LATTICE SETUP (reused from lattice_reproduction.py)
# ============================================================================
# 3x3x3 cubic lattice (27 sites), spacing 1.0 in arbitrary units.
# Two 4-component spinor sectors, A (P+) and B (P-), per site.
# The dispersion check below is the same one Greg's Lean proof verifies:
# lattice energy must match continuum Dirac energy E = sqrt(p^2 + m^2).

LATTICE_SIZE = 3          # 3x3x3 = 27 sites
LATTICE_SPACING = 1.0     # arbitrary units (Greg's code is dimensionless)

print("Lattice setup (same as lattice_reproduction.py):")
print(f"  Size: {LATTICE_SIZE}x{LATTICE_SIZE}x{LATTICE_SIZE} = "
      f"{LATTICE_SIZE**3} sites")
print(f"  Spacing: {LATTICE_SPACING} (arbitrary units)")
print(f"  Sectors: A (P+) and B (P-)")
print(f"  Spinor components: 4 per sector per site")
print()


def lattice_energy(p, m, a):
    """Energy of a plane wave on the lattice."""
    # Finite-difference momentum: p_lattice = 2*sin(p*a/2)/a
    p_lat = 2 * math.sin(p * a / 2) / a
    return math.sqrt(p_lat**2 + m**2)


def continuum_energy(p, m):
    """Energy in the continuum Dirac theory."""
    return math.sqrt(p**2 + m**2)


# ============================================================================
# PART 2: DENSITY-DEPENDENT SECTOR MASSES  (CHOSEN INPUTS - see notes)
# ============================================================================
# These functional forms are CHOICES, not derivations. They are the simplest
# forms that do the physics Joe wants. Stating them plainly so nobody
# mistakes a fitted input for a derived result.
#
# r_A(rho) = m_e * (rho / rho_lab)          -- LINEAR in density
#   Reason: sector A is the trapped, massive sector. More density pooled
#   in the trap means more mass (Joe's fermion formula already says mass
#   grows with density: m_f ~ sqrt(rho_s) * r_trap^3). Linear is the
#   simplest rising form. At lab density it MUST give the electron mass,
#   so it is anchored: r_A(rho_lab) = 0.511 MeV exactly.
#
# r_B(rho) = m_nu * (1 + 0.05 * rho / rho_lab)   -- NEARLY FLAT, small rise
#   Reason: sector B is the untrapped, light sector (neutrino-like).
#   Untrapped waves do not pool density, so their mass barely responds
#   to density. The 0.05 slope is a small allowance for weak coupling,
#   not a fitted number. At every density r_B stays near 0.1 eV.
#
# Constants:
#   m_e   = 0.511 MeV   (electron mass, measured)
#   m_nu  = 0.1 eV = 1e-7 MeV (neutrino mass scale, measured upper range)
#   rho_lab = 9.5e-27 kg/m^3 (Joe's superfluid density, our lab)
#   rho_crit = 5e-27 kg/m^3  (threshold estimate, carried over from
#                              lattice_reproduction.py - STILL AN INPUT)

M_ELECTRON_MEV = 0.511        # electron mass, MeV (measured)
M_NEUTRINO_MEV = 1.0e-7       # neutrino mass scale, MeV (= 0.1 eV, measured range)
RHO_LAB = 9.5e-27             # kg/m^3, our lab density (Joe's rho_s)
RHO_CRIT = 5.0e-27            # kg/m^3, threshold estimate (INPUT, not derived)

print("Density-dependent sector masses (CHOSEN forms, not derived):")
print("  r_A(rho) = m_e  * (rho / rho_lab)              (linear in density)")
print("  r_B(rho) = m_nu * (1 + 0.05 * rho / rho_lab)   (nearly flat)")
print()
print(f"  m_e (electron)  = {M_ELECTRON_MEV} MeV  (measured)")
print(f"  m_nu (neutrino) = {M_NEUTRINO_MEV:.0e} MeV = 0.1 eV  (measured range)")
print(f"  rho_lab         = {RHO_LAB:.2e} kg/m^3")
print(f"  rho_crit        = {RHO_CRIT:.1e} kg/m^3  (INPUT, not derived)")
print()


def r_A(rho):
    """Sector A mass (MeV) at superfluid density rho (kg/m^3)."""
    return M_ELECTRON_MEV * (rho / RHO_LAB)


def r_B(rho):
    """Sector B mass (MeV) at superfluid density rho (kg/m^3)."""
    return M_NEUTRINO_MEV * (1.0 + 0.05 * (rho / RHO_LAB))


# Anchor check: at lab density, r_A must be the electron mass exactly.
anchor = r_A(RHO_LAB)
print("Anchor check: r_A at lab density")
print(f"  r_A(rho_lab) = {anchor:.6f} MeV, expected 0.511 MeV")
if abs(anchor - M_ELECTRON_MEV) < 1e-12:
    print("  PASS: sector A mass is the electron mass at lab density")
else:
    print("  CHECK: anchor failed - r_A does not equal the electron mass")
print()

# ============================================================================
# PART 3: DIRAC DISPERSION CHECK AT SEVERAL DENSITIES
# ============================================================================
# Question: with masses now depending on density, does the lattice still
# reproduce the Dirac dispersion E = sqrt(p^2 + m^2) at every density?
# The lattice setup is unchanged; only the mass fed into it changes.
# Pass mark: lattice vs continuum within 1% (same as lattice_reproduction.py).

print("=" * 70)
print("DIRAC DISPERSION CHECK AT SEVERAL DENSITIES")
print("=" * 70)
print()

P_TEST = 0.1  # small momentum (same as lattice_reproduction.py)
test_densities = [1e-27, 3e-27, 9.5e-27, 3e-26]

print(f"  Test momentum: p = {P_TEST}")
print(f"  Pass mark: lattice vs continuum within 1%")
print()
print(f"  {'Density':<14} {'Sector':<8} {'Mass (MeV)':<14} "
      f"{'E lattice':<12} {'E continuum':<12} {'Diff %':<10} {'Result':<8}")
print(f"  {'-'*14} {'-'*8} {'-'*14} {'-'*12} {'-'*12} {'-'*10} {'-'*8}")

dispersion_all_pass = True
for rho in test_densities:
    for sector, mass in (("A", r_A(rho)), ("B", r_B(rho))):
        E_lat = lattice_energy(P_TEST, mass, LATTICE_SPACING)
        E_con = continuum_energy(P_TEST, mass)
        diff = abs(E_lat - E_con) / E_con * 100
        result = "PASS" if diff < 1.0 else "CHECK"
        if diff >= 1.0:
            dispersion_all_pass = False
        print(f"  {rho:<14.1e} {sector:<8} {mass:<14.3e} "
              f"{E_lat:<12.6f} {E_con:<12.6f} {diff:<10.4f} {result:<8}")

print()
if dispersion_all_pass:
    print("  RESULT: PASS - Dirac dispersion holds within 1% at every density,")
    print("          for both sectors. Density-dependent masses do not break")
    print("          Greg's lattice.")
else:
    print("  RESULT: CHECK - dispersion failed at some density (see table).")
print()

# ============================================================================
# PART 4: SECTOR WEIGHTS VS DENSITY
# ============================================================================
# Question: does sector A dominate at high density and sector B at low
# density, with the switch near rho_crit?
#
# The weights use a smooth threshold (logistic in log-density), centred
# on rho_crit:
#   frac_A(rho) = 1 / (1 + exp(-s * ln(rho / rho_crit))),  s = 4
# At rho = rho_crit the two sectors are 50/50 by construction.
# The steepness s = 4 is a CHOICE: it sets how sharp the switch is.
# (s = 4 means the 10%-to-90% switch spans a factor of ~3 in density.)
#
# NOTE: the mass functions alone do NOT select the sector. r_A/r_B is
# large at every density (sector A is always heavier). The switch comes
# from the threshold - the trap forming above rho_crit - not from the
# masses. The masses say HOW heavy each sector is; the threshold says
# WHICH sector shows up. Both pieces are inputs; this script checks
# they work together consistently.

STEEPNESS = 4.0  # logistic steepness (CHOICE - sets switch sharpness)


def sector_weight_A(rho):
    """Fraction of sector A at density rho (smooth threshold, logistic)."""
    x = STEEPNESS * math.log(rho / RHO_CRIT)
    return 1.0 / (1.0 + math.exp(-x))


print("=" * 70)
print("SECTOR WEIGHTS VS DENSITY")
print("=" * 70)
print()
print("  frac_A(rho) = 1 / (1 + exp(-4 * ln(rho / rho_crit)))")
print("  (smooth threshold centred on rho_crit; steepness 4 is a choice)")
print()
print(f"  {'Density':<14} {'Sector A':<10} {'Sector B':<10} "
      f"{'r_A (MeV)':<12} {'r_B (MeV)':<12} {'Dominant':<12}")
print(f"  {'-'*14} {'-'*10} {'-'*10} {'-'*12} {'-'*12} {'-'*12}")

weights_ok = True
for rho in test_densities:
    frac_A = sector_weight_A(rho)
    frac_B = 1.0 - frac_A
    dominant = "A (electron)" if frac_A > frac_B else "B (neutrino?)"
    # Expectation: A above rho_crit, B below rho_crit
    expect_A = rho > RHO_CRIT
    got_A = frac_A > frac_B
    if expect_A != got_A:
        weights_ok = False
    print(f"  {rho:<14.1e} {frac_A:<10.3f} {frac_B:<10.3f} "
          f"{r_A(rho):<12.3e} {r_B(rho):<12.3e} {dominant:<12}")

print()
if weights_ok:
    print("  RESULT: PASS - sector A dominates above rho_crit, sector B")
    print("          dominates below it, at every test density.")
else:
    print("  RESULT: CHECK - some density has the wrong sector dominant.")
print()

# ============================================================================
# PART 5: MASS RATIO AND SPEEDS (density sets mass, mass sets speed)
# ============================================================================
# E^2 = (pc)^2 + (mc^2)^2, in units where c = 1:
#   v/c = p / E = p / sqrt(p^2 + m^2)
# At FIXED momentum p, a lighter mass means a speed closer to c.
# Fixed momentum used here: p = 0.511 MeV/c (the electron mass scale,
# so sector A at lab density moves at v/c = 1/sqrt(2) = 0.707).
#
# Expectation:
#   - Sector B (light, ~0.1 eV) is near c at EVERY density.
#   - Sector A slows down as density rises (mass grows with density).

print("=" * 70)
print("MASS RATIO AND SPEEDS  (v/c from E^2 = (pc)^2 + (mc^2)^2)")
print("=" * 70)
print()

P_FIXED = 0.511  # MeV/c, fixed momentum for the speed comparison


def speed_over_c(p, m):
    """v/c for a particle of momentum p (MeV/c) and mass m (MeV)."""
    E = math.sqrt(p**2 + m**2)
    return p / E


print(f"  Fixed momentum: p = {P_FIXED} MeV/c")
print(f"  (sector A at lab density: v/c = 1/sqrt(2) = 0.707)")
print()
print(f"  {'Density':<14} {'r_A/r_B':<12} {'v_A/c':<10} {'v_B/c':<10} "
      f"{'Reading':<40}")
print(f"  {'-'*14} {'-'*12} {'-'*10} {'-'*10} {'-'*40}")

speeds_ok = True
for rho in test_densities:
    m_a = r_A(rho)
    m_b = r_B(rho)
    ratio = m_a / m_b
    v_a = speed_over_c(P_FIXED, m_a)
    v_b = speed_over_c(P_FIXED, m_b)
    # Expectations: v_B near c (> 0.999); v_A slower at higher density
    if v_b < 0.999:
        speeds_ok = False
    reading = ("B near c, A slower" if v_a < v_b else "CHECK")
    print(f"  {rho:<14.1e} {ratio:<12.3e} {v_a:<10.4f} {v_b:<10.6f} {reading:<40}")

print()
# Sector A must slow down as density rises (mass grows, p fixed).
v_a_low = speed_over_c(P_FIXED, r_A(1e-27))
v_a_high = speed_over_c(P_FIXED, r_A(3e-26))
if v_a_low > v_a_high:
    print(f"  Sector A slows with density: v/c = {v_a_low:.4f} at 1e-27 "
          f"-> {v_a_high:.4f} at 3e-26. PASS")
else:
    print("  CHECK: sector A does not slow with density.")
    speeds_ok = False

if speeds_ok:
    print("  RESULT: PASS - light sector near c at every density; heavy")
    print("          sector slows as density rises. Density sets mass,")
    print("          mass sets speed.")
else:
    print("  RESULT: CHECK - some speed expectation failed (see table).")
print()

# ============================================================================
# PART 6: THE THRESHOLD - WHERE EXACTLY IS THE SWITCH?
# ============================================================================
# Scan density finely (log scale) and find:
#   - rho_50: where sector A passes 50% (compare with rho_crit input)
#   - rho_10, rho_90: where sector A passes 10% and 90%
#     (their ratio measures how sharp the switch is)
# The scan is a numerical check of the threshold function itself:
# rho_50 should come back equal to rho_crit, because the logistic is
# centred there by construction. If it does not, the scan is broken.

print("=" * 70)
print("THE THRESHOLD - WHERE EXACTLY IS THE SWITCH?")
print("=" * 70)
print()

# Fine log-density scan: 10^-28 to 10^-24 kg/m^3
N_SCAN = 4001
LOG_MIN, LOG_MAX = -28.0, -24.0
rho_10 = rho_50 = rho_90 = None
prev_rho = 10.0 ** LOG_MIN
prev_f = sector_weight_A(prev_rho)
for i in range(1, N_SCAN):
    log_rho = LOG_MIN + (LOG_MAX - LOG_MIN) * i / (N_SCAN - 1)
    rho = 10.0 ** log_rho
    f = sector_weight_A(rho)
    for target, attr in ((0.10, "rho_10"), (0.50, "rho_50"),
                         (0.90, "rho_90")):
        if locals()[attr] is None and prev_f < target <= f:
            # Linear interpolation in log-density between the two points
            t = (target - prev_f) / (f - prev_f)
            log_cross = math.log10(prev_rho) + t * (log_rho - math.log10(prev_rho))
            if attr == "rho_10":
                rho_10 = 10.0 ** log_cross
            elif attr == "rho_50":
                rho_50 = 10.0 ** log_cross
            else:
                rho_90 = 10.0 ** log_cross
    prev_rho, prev_f = rho, f

print(f"  Scan: {N_SCAN} points, 1e-28 to 1e-24 kg/m^3 (log scale)")
print()
print(f"  Sector A passes 10%: rho = {rho_10:.3e} kg/m^3")
print(f"  Sector A passes 50%: rho = {rho_50:.3e} kg/m^3")
print(f"  Sector A passes 90%: rho = {rho_90:.3e} kg/m^3")
print()
print(f"  Input rho_crit:     {RHO_CRIT:.3e} kg/m^3")
ratio_50 = rho_50 / RHO_CRIT
print(f"  Found / input:      {ratio_50:.4f}  (1.0000 = scan agrees with input)")
print()
sharpness = rho_90 / rho_10
decades = math.log10(sharpness)
print(f"  Switch width (90% / 10%): factor {sharpness:.2f} "
      f"= {decades:.2f} decades in density")
print("  (A factor near 3 means a sharp switch: the sectors flip over")
print("   a narrow density range, not a slow blur.)")
print()

threshold_ok = abs(ratio_50 - 1.0) < 0.01
if threshold_ok:
    print("  RESULT: PASS - the 50% crossing lands on rho_crit, and the")
    print("          switch is sharp (10% to 90% in a factor of ~3).")
else:
    print("  RESULT: CHECK - the 50% crossing does not match rho_crit;")
    print("          the scan or the threshold function is broken.")
print()

# ============================================================================
# SUMMARY
# ============================================================================
print("=" * 70)
print("SUMMARY")
print("=" * 70)
print()
print("What was tested:")
print("  1. Dirac dispersion with density-dependent masses: "
      f"{'PASS' if dispersion_all_pass else 'CHECK'}")
print("  2. Sector dominance (A high density, B low density): "
      f"{'PASS' if weights_ok else 'CHECK'}")
print("  3. Speeds (light sector near c, heavy sector slows): "
      f"{'PASS' if speeds_ok else 'CHECK'}")
print(f"  4. Threshold switch sharp and at rho_crit: "
      f"{'PASS' if threshold_ok else 'CHECK'}")
print()
print("What this means:")
print("  - Density-dependent masses do NOT break Greg's lattice.")
print("    The Dirac check still passes at every density, both sectors.")
print("  - The chain works as Joe pictured it:")
print("      low density  -> light sector -> nearly lightspeed")
print("      high density -> heavy sector -> slower")
print("  - At lab density (9.5e-27) sector A is the electron (0.511 MeV)")
print("    and sector B sits near 0.1 eV, moving at v/c > 0.999999.")
print()
print("HONEST LIMITS - what is still an input, not a result:")
print("  - r_A(rho) linear in density: CHOSEN. The simplest rising form,")
print("    anchored to the electron mass at lab density. Not derived.")
print("  - r_B(rho) nearly flat: CHOSEN. Neutrino-like by assumption.")
print("    The 0.05 slope is an allowance, not a fitted number.")
print("  - rho_crit = 5e-27 kg/m^3: INPUT. The scan recovers it because")
print("    the threshold function is centred on it by construction.")
print("    Deriving rho_crit from Greg's lattice parameters is still")
print("    the open job (the Lean map points at the mass parameter r")
print("    and the unused B = 1197 as the places to look).")
print("  - The threshold steepness (s = 4): CHOICE. It sets the sharpness;")
print("    the script measures the sharpness but does not derive it.")
print("  - Trap radii: still inputs, untouched by this script.")
print("  - The sector switch itself: the threshold function is the")
print("    mechanism in this script. The masses alone do not select")
print("    a sector (r_A/r_B is large at every density).")
print()
print("Next steps:")
print("  1. Derive rho_crit from Greg's lattice parameters")
print("     (start with the mass parameter r and B = 1197 in the Lean map).")
print("  2. Replace the chosen r_A(rho), r_B(rho) forms with ones that")
print("     come from the lattice, then re-run this script.")
print("  3. Traps last: trap radii from lattice spacing (nonlinear,")
print("     outside Greg's scope - the hardest step).")
print()
print("Files:")
print("  - Greg's Lean repo: https://github.com/gpartin/LeanDiracDerivation")
print("  - Lattice map: research_notes/greg-lattice-map/lattice-map.md")
print("  - Previous script: lattice_reproduction.py")
print("  - This script: lattice_density_sectors.py")
print()
