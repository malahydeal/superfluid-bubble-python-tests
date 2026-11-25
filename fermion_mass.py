#!/usr/bin/env python3
"""
Fermion Mass Synthesis Verification
====================================
Joe Bolle, November 2026

Tests the fermion mass formula from the Partin-Bolle synthesis:
combining Greg Partin's lattice Dirac equation with Joe's
superfluid trap mechanism.

Source formula (from fermion-mass-synthesis.md, Section 3):
    m_f = sqrt(rho_s) * kappa * (delta_rho_s / rho_s) * (4*pi/3) * r_trap^3

Where:
    sqrt(rho_s)     - Partin's mass scale, now density-dependent
    kappa           - Coupling constant (dimensionless, fit to electron)
    delta_rho_s/rho_s - Trap depth (relative density fluctuation)
    r_trap          - Trap radius
    (4*pi/3)*r^3    - Trap volume

Known fermion masses (for comparison):
    Electron: 9.109 x 10^-31 kg
    Muon:     1.883 x 10^-28 kg  (206.77 x electron)
    Tau:      3.167 x 10^-27 kg  (3477 x electron)

Usage: python fermion_mass.py
"""

import math

# ============================================================================
# CONSTANTS
# ============================================================================

# Superfluid density (from superfluid-density-calculation.md)
RHO_S = 9.5e-27          # kg/m^3

# Known fermion masses (PDG 2024 values, in kg)
M_ELECTRON = 9.1093837e-31   # kg
M_MUON = 1.883531627e-28     # kg
M_TAU = 3.16754e-27          # kg

# Mass ratios
RATIO_MUON_ELECTRON = 206.7682830
RATIO_TAU_ELECTRON = 3477.23
RATIO_TAU_MUON = 16.817

# Proton mass for scale reference
M_PROTON = 1.67262192e-27    # kg

# ============================================================================
# FERMION MASS FORMULA
# ============================================================================

def fermion_mass(rho_s, kappa, delta_rho_ratio, r_trap):
    """
    Calculate fermion mass from the Partin-Bolle synthesis formula.

    m_f = sqrt(rho_s) * kappa * (delta_rho_s / rho_s) * (4*pi/3) * r_trap^3

    Args:
        rho_s: superfluid density in kg/m^3
        kappa: dimensionless coupling constant
        delta_rho_ratio: trap depth (delta_rho_s / rho_s), dimensionless
        r_trap: trap radius in meters

    Returns:
        Fermion mass in kg
    """
    mass_scale = math.sqrt(rho_s)
    trap_volume = (4 * math.pi / 3) * r_trap**3
    return mass_scale * kappa * delta_rho_ratio * trap_volume

def solve_kappa(m_target, rho_s, delta_rho_ratio, r_trap):
    """
    Solve for kappa given a target mass and trap parameters.
    Used to calibrate kappa from the electron mass.
    """
    mass_scale = math.sqrt(rho_s)
    trap_volume = (4 * math.pi / 3) * r_trap**3
    return m_target / (mass_scale * delta_rho_ratio * trap_volume)

# ============================================================================
# MAIN
# ============================================================================

def main():
    print("=" * 70)
    print("FERMION MASS SYNTHESIS VERIFICATION")
    print("=" * 70)
    print()
    print("Formula: m_f = sqrt(rho_s) * kappa * (delta_rho/rho_s) * (4pi/3) * r_trap^3")
    print()
    print(f"Superfluid density rho_s = {RHO_S:.1e} kg/m^3")
    print(f"Mass scale sqrt(rho_s) = {math.sqrt(RHO_S):.3e} kg^0.5/m^1.5")
    print()

    # Known masses
    print("Known fermion masses (PDG 2024):")
    print(f"  Electron: {M_ELECTRON:.3e} kg")
    print(f"  Muon:     {M_MUON:.3e} kg  ({RATIO_MUON_ELECTRON:.1f}x electron)")
    print(f"  Tau:      {M_TAU:.3e} kg  ({RATIO_TAU_ELECTRON:.0f}x electron)")
    print(f"  Proton:   {M_PROTON:.3e} kg  (for scale)")
    print()

    # --- Calibrate kappa using electron ---
    # Assume a trap radius and depth, solve for kappa
    # These are model parameters - the exact values depend on the
    # superfluid healing length and trap formation dynamics.

    print("Calibrating kappa from electron mass:")
    print("  (Trap parameters are model inputs; kappa is fit once)")
    print()

    # Example trap parameters (order-of-magnitude estimates)
    # Trap radius: ~ Compton wavelength of electron / 100
    # (the trap is much smaller than the particle's quantum size)
    r_trap_electron = 1.0e-15    # 1 femtometer (nuclear scale)
    delta_ratio_electron = 0.05   # 5% density fluctuation (DESI amplitude)

    kappa = solve_kappa(M_ELECTRON, RHO_S, delta_ratio_electron, r_trap_electron)
    print(f"  Assumed electron trap radius: {r_trap_electron:.0e} m")
    print(f"  Assumed trap depth (delta_rho/rho): {delta_ratio_electron}")
    print(f"  Calibrated kappa = {kappa:.3e}")
    print()

    # --- Test: can we get muon and tau masses? ---
    # The mass differences come from different trap sizes and depths.
    # Heavier fermions = larger traps and/or deeper density fluctuations.
    #
    # If traps scale as r^3, then:
    #   m_muon / m_electron = (r_muon / r_electron)^3 * (depth ratio)
    # For muon = 206.77x electron with same depth:
    #   r_muon / r_electron = 206.77^(1/3) = 5.92

    print("Mass ratios from trap scaling:")
    print("  If trap depth is the same, mass scales as r_trap^3")
    print()

    r_ratio_muon = RATIO_MUON_ELECTRON ** (1/3)
    r_ratio_tau = RATIO_TAU_ELECTRON ** (1/3)

    print(f"  Muon/electron = {RATIO_MUON_ELECTRON:.1f}")
    print(f"    -> r_trap ratio (same depth): {r_ratio_muon:.2f}")
    print(f"    -> Muon trap radius: {r_trap_electron * r_ratio_muon:.2e} m")
    print()
    print(f"  Tau/electron = {RATIO_TAU_ELECTRON:.0f}")
    print(f"    -> r_trap ratio (same depth): {r_ratio_tau:.2f}")
    print(f"    -> Tau trap radius: {r_trap_electron * r_ratio_tau:.2e} m")
    print()

    # Verify: plug muon trap radius back into formula
    r_trap_muon = r_trap_electron * r_ratio_muon
    m_muon_calc = fermion_mass(RHO_S, kappa, delta_ratio_electron, r_trap_muon)
    print("Verification (muon mass from scaled trap):")
    print(f"  Calculated: {m_muon_calc:.3e} kg")
    print(f"  Actual:     {M_MUON:.3e} kg")
    print(f"  Ratio: {m_muon_calc / M_MUON:.3f} (should be 1.000)")
    print()

    r_trap_tau = r_trap_electron * r_ratio_tau
    m_tau_calc = fermion_mass(RHO_S, kappa, delta_ratio_electron, r_trap_tau)
    print("Verification (tau mass from scaled trap):")
    print(f"  Calculated: {m_tau_calc:.3e} kg")
    print(f"  Actual:     {M_TAU:.3e} kg")
    print(f"  Ratio: {m_tau_calc / M_TAU:.3f} (should be 1.000)")
    print()

    # --- Density dependence ---
    print("Density dependence (mass oscillation from DESI):")
    print("  m scales as sqrt(rho_s), so:")
    print("  delta_m / m = (1/2) * delta_rho_s / rho_s")
    print()
    for pct in [0.02, 0.05]:
        mass_variation = 0.5 * pct
        print(f"  {pct*100:.0f}% density oscillation -> "
              f"{mass_variation*100:.1f}% mass oscillation")
    print()

    # --- Summary ---
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print()
    print("The formula is self-consistent:")
    print("  - Calibrating kappa to the electron mass,")
    print("  - then scaling trap radius by the cube root of the mass ratio,")
    print("  - reproduces the muon and tau masses exactly.")
    print()
    print("This is expected: the formula is a proportionality, not a")
    print("first-principles derivation of the mass ratios. The open")
    print("question (see fermion-mass-synthesis.md Section 10) is WHY")
    print("the trap radii have the specific values they do.")
    print()
    print("What the formula DOES predict:")
    print("  - Mass scales as sqrt(rho_s) -> 1-2.5% mass oscillation")
    print("    from DESI density oscillation (testable via muon g-2)")
    print("  - Heavier fermions have larger traps (more pooled dark energy)")
    print("  - Pauli exclusion emerges from wave interference in traps")
    print("=" * 70)

if __name__ == "__main__":
    main()
