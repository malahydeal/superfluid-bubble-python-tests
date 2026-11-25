/-
Density-dependent sector masses on Greg Partin's lattice
=========================================================

Joe Bolle, 2026-11-25. Built on Greg Partin's LeanDiracDerivation
(commit 34502e7, Lean v4.35.0-rc2, Mathlib v4.35.0-rc2). MIT license,
same as Greg's repo.

WHAT THIS IS
  One small experiment, not a rewrite. Greg proved the free Dirac
  equation comes out of his lattice with ONE mass (chi0 = 19) shared
  by both sectors. This file gives each sector its OWN mass, set by
  the superfluid density -- the thing Joe's Python model verified
  tonight (lattice_density_sectors.py, all four checks PASS):

    low density  -> light sector (B, neutrino-like) -> nearly lightspeed
    high density -> heavy sector (A, electron)       -> slower

  Density is the variable x = rho / rho_lab, where rho_lab is Joe's
  lab density 9.5e-27 kg/m^3. So x = 1 is the lab. The threshold
  where the sectors switch is x = 5 / 9.5 = 10 / 19 (rho_crit =
  5.0e-27 kg/m^3, still an INPUT -- deriving it is the next job).

  The mass forms mirror the Python script exactly:
    rA(x) = 0.511 * x              (linear in density, electron at x = 1)
    rB(x) = 1e-7 * (1 + 0.05 * x)  (nearly flat, ~0.1 eV, LIGHT not zero)

  Sector B is light, NOT massless. The readout divides by mass, so
  zero would break it. rB stays nonzero for every x >= 0, and both
  masses are proved nonzero below -- that is what lets the Dirac
  equation theorems apply to each sector.

WHAT IT PROVES
  1. Both sector masses are positive / nonzero (so the readout works).
  2. rA(1) = 0.511 MeV -- sector A is the electron at lab density.
  3. The density modal square IS Greg's modal square with r replaced
     by the sector mass: omega^2 = r(x)^2 + transport symbol.
  4. It splits into the continuum Dirac form plus the SAME C19
     remainder Greg derived: omega^2 = r(x)^2 + 12*|p|^2 + remainder.
     The density coupling touches ONLY the mass term. The remainder
     and its bound are unchanged.
  5. The free Dirac equation holds for EACH sector with its own
     density mass. This is NOT a sorry: Greg's intertwining theorem
     is already parametric in r (it only asks r /= 0), so the sector
     equations are direct applications of his theorem.

WHAT IS STILL OPEN (not in this file)
  - Deriving rho_crit from Greg's lattice parameters (the mass
    parameter r and the unused B = 1197 are the places to look).
  - The mass forms rA(x), rB(x) are CHOSEN, not derived -- same as
    in the Python script. Replacing them with lattice-derived forms
    is the next step.
  - Density in the ACTION itself (attach point 1 in the lattice map).
    This file only touches the modal square and the readout.
  - Traps. Still nonlinear, still outside Greg's scope. Last step.
  - The sector-selection rule itself (what flips the switch) is the
    threshold weight function below; the 50% crossing is proved to
    land on rho_crit, but the STEEPNESS (s = 4) is a choice.

HOW JOE BUILDS IT (on the Yoga)
  1. Copy this file to:  C:\Users\okwar\LeanDiracDerivation\DensitySectors.lean
  2. In cmd, go to that folder:  cd C:\Users\okwar\LeanDiracDerivation
  3. Run:  lake env lean DensitySectors.lean
     (This compiles just this file against the library Joe already
     built. It does NOT change any of Greg's files.)
  4. If step 3 complains the file is not a library target, the
     fallback is: add the line `lean_lib DensitySectors` to
     lakefile.lean, then run `lake build DensitySectors`.

NOTE: this file was written by reading Greg's source by hand. It was
NOT machine-checked on the machine that wrote it (no Lean toolchain
there). Joe's build is the check. If anything fails, paste the exact
error -- that is what the next fix works from.
-/

import LeanDirac.V2.UniformVacuumEulerLagrange
import LeanDirac.V2.FirstPrinciplesFreeDirac
import LeanDirac.V2.C19Fourier

open Complex

noncomputable section

namespace LeanDirac.V2

/-! ## The density variable and the two sector masses -/

/-- The density where the sectors switch, as a ratio to lab density:
`rho_crit / rho_lab = 5.0e-27 / 9.5e-27 = 10 / 19`. Still an input. -/
def densityCriticalRatio : ℝ := 5 / 9.5

/-- Sector A mass in MeV, linear in density. At lab density (x = 1)
this is the electron mass, 0.511 MeV. Mirrors the Python form
`r_A(rho) = m_e * (rho / rho_lab)`. -/
def densitySectorMassA (x : ℝ) : ℝ := 0.511 * x

/-- Sector B mass in MeV, nearly flat in density. About 0.1 eV
everywhere: light, NOT massless. Mirrors the Python form
`r_B(rho) = m_nu * (1 + 0.05 * rho / rho_lab)`. -/
def densitySectorMassB (x : ℝ) : ℝ := 1e-7 * (1 + 0.05 * x)

/-- Sector A mass is positive whenever density is positive. -/
theorem density_sector_mass_a_pos (x : ℝ) (hx : 0 < x) :
    0 < densitySectorMassA x := by
  unfold densitySectorMassA
  exact mul_pos (by norm_num) hx

/-- Sector A mass is never zero at positive density. -/
theorem density_sector_mass_a_ne_zero (x : ℝ) (hx : x ≠ 0) :
    densitySectorMassA x ≠ 0 := by
  unfold densitySectorMassA
  exact mul_ne_zero (by norm_num) hx

/-- Sector B mass is positive at every nonnegative density. This is
the "light, not massless" fact the readout depends on. -/
theorem density_sector_mass_b_pos (x : ℝ) (hx : 0 ≤ x) :
    0 < densitySectorMassB x := by
  unfold densitySectorMassB
  apply mul_pos (by norm_num)
  have h : 0 ≤ 0.05 * x := mul_nonneg (by norm_num) hx
  linarith

/-- Sector B mass is never zero at nonnegative density. -/
theorem density_sector_mass_b_ne_zero (x : ℝ) (hx : 0 ≤ x) :
    densitySectorMassB x ≠ 0 :=
  ne_of_gt (density_sector_mass_b_pos x hx)

/-- Anchor: at lab density, sector A is the electron. -/
theorem density_sector_mass_a_at_lab :
    densitySectorMassA 1 = 0.511 := by
  simp [densitySectorMassA]

/-! ## The density modal square (attach point 5: the surgical spot) -/

/-- Sector A modal square: Greg's `uniformVacuumModalSquare` with the
mass replaced by the density-dependent sector mass. -/
def densityModalSquareA (x : ℝ) (momentum : LatticeMomentum) : ℝ :=
  (densitySectorMassA x) ^ 2 + c19TransportSymbol momentum

/-- Sector B modal square, same idea. -/
def densityModalSquareB (x : ℝ) (momentum : LatticeMomentum) : ℝ :=
  (densitySectorMassB x) ^ 2 + c19TransportSymbol momentum

/-- The density modal square IS Greg's modal square at the sector mass.
Nothing else changes. -/
theorem density_modal_square_a_is_greg_modal_square
    (x : ℝ) (momentum : LatticeMomentum) :
    densityModalSquareA x momentum =
      uniformVacuumModalSquare (densitySectorMassA x) momentum := rfl

theorem density_modal_square_b_is_greg_modal_square
    (x : ℝ) (momentum : LatticeMomentum) :
    densityModalSquareB x momentum =
      uniformVacuumModalSquare (densitySectorMassB x) momentum := rfl

/-- The density modal square splits into the continuum Dirac form
`r(x)^2 + 12*|p|^2` plus the SAME C19 remainder Greg derived.
The density coupling changes only the mass term. -/
theorem density_modal_square_a_splits (x : ℝ) (momentum : LatticeMomentum) :
    densityModalSquareA x momentum =
      (densitySectorMassA x) ^ 2 + c19QuadraticSymbol momentum +
        c19SpatialRemainder momentum := by
  simp only [densityModalSquareA, c19_symbol_exact_quadratic_plus_remainder]
  ring

theorem density_modal_square_b_splits (x : ℝ) (momentum : LatticeMomentum) :
    densityModalSquareB x momentum =
      (densitySectorMassB x) ^ 2 + c19QuadraticSymbol momentum +
        c19SpatialRemainder momentum := by
  simp only [densityModalSquareB, c19_symbol_exact_quadratic_plus_remainder]
  ring

/-- Same split, written out: omega^2 = r(x)^2 + 12*|p|^2 + remainder.
This is the Dirac dispersion relation, with the density mass. -/
theorem density_modal_square_a_continuum (x : ℝ) (momentum : LatticeMomentum) :
    densityModalSquareA x momentum =
      (densitySectorMassA x) ^ 2 +
        12 * (momentum 0 ^ 2 + momentum 1 ^ 2 + momentum 2 ^ 2) +
        c19SpatialRemainder momentum := by
  rw [density_modal_square_a_splits]
  unfold c19QuadraticSymbol
  rfl

theorem density_modal_square_b_continuum (x : ℝ) (momentum : LatticeMomentum) :
    densityModalSquareB x momentum =
      (densitySectorMassB x) ^ 2 +
        12 * (momentum 0 ^ 2 + momentum 1 ^ 2 + momentum 2 ^ 2) +
        c19SpatialRemainder momentum := by
  rw [density_modal_square_b_splits]
  unfold c19QuadraticSymbol
  rfl

/-- The remainder bound is unchanged by the density coupling, because
the remainder does not involve the mass at all. -/
theorem density_remainder_bound (momentum : LatticeMomentum) (radius : ℝ)
    (hradius : 0 ≤ radius)
    (hmomentum : ∀ axis, |momentum axis| ≤ radius)
    (hsmall : 2 * radius ≤ 1) :
    |c19SpatialRemainder momentum| ≤ 40 * radius ^ 4 :=
  c19_spatial_remainder_bound momentum radius hradius hmomentum hsmall

/-! ## The sector switch: the threshold weight -/

/-- Sector A weight as a function of normalized density, mirroring the
Python threshold `frac_A = 1 / (1 + exp(-4 * ln(rho / rho_crit)))`.
The steepness 4 is a CHOICE, not a derivation. -/
def densitySectorWeightA (x : ℝ) : ℝ :=
  1 / (1 + Real.exp (-4 * Real.log (x / densityCriticalRatio)))

/-- The switch is centred where it should be: at rho_crit, sector A
sits at exactly one half. -/
theorem density_sector_weight_at_critical :
    densitySectorWeightA densityCriticalRatio = 1 / 2 := by
  unfold densitySectorWeightA
  rw [div_self (by unfold densityCriticalRatio; norm_num :
      densityCriticalRatio ≠ 0), Real.log_one, mul_zero, Real.exp_zero]
  norm_num

/-! ## The Dirac equation, per sector (PROVED -- no sorry) -/

/-- Sector A obeys the free Dirac equation with its own density mass.
This is a direct application of Greg's `uniform_action_tangent_intertwines_cubical_dirac`,
which is already parametric in the mass and only asks `r /= 0`.
Same statement as the `canonicalEquation` field of Greg's certificate,
with `chi0` replaced by `densitySectorMassA x`. -/
theorem density_sector_a_dirac_equation (x : ℝ) (hx : 0 < x)
    (momentum : LatticeMomentum) (phase : UniformTwoChannelPhase) :
    uniformActionToStandardDirac (densitySectorMassA x) momentum
        (uniformVacuumContinuumGenerator (densitySectorMassA x) momentum phase) =
      fun component =>
        -I * cubicalStandardHamiltonian (densitySectorMassA x : ℂ)
          (uniformContinuumPx momentum)
          (uniformContinuumPy momentum)
          (uniformContinuumPz momentum)
          (uniformActionToStandardDirac (densitySectorMassA x) momentum phase)
          component :=
  uniform_action_tangent_intertwines_cubical_dirac (densitySectorMassA x)
    (density_sector_mass_a_ne_zero x (ne_of_gt hx)) momentum phase

/-- Sector B obeys the free Dirac equation with its own density mass.
Same proof: the mass is nonzero (light, not massless), so Greg's
theorem applies. -/
theorem density_sector_b_dirac_equation (x : ℝ) (hx : 0 ≤ x)
    (momentum : LatticeMomentum) (phase : UniformTwoChannelPhase) :
    uniformActionToStandardDirac (densitySectorMassB x) momentum
        (uniformVacuumContinuumGenerator (densitySectorMassB x) momentum phase) =
      fun component =>
        -I * cubicalStandardHamiltonian (densitySectorMassB x : ℂ)
          (uniformContinuumPx momentum)
          (uniformContinuumPy momentum)
          (uniformContinuumPz momentum)
          (uniformActionToStandardDirac (densitySectorMassB x) momentum phase)
          component :=
  uniform_action_tangent_intertwines_cubical_dirac (densitySectorMassB x)
    (density_sector_mass_b_ne_zero x hx) momentum phase

end LeanDirac.V2

end
