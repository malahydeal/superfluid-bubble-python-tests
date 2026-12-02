# Python Tests for the Superfluid Bubble Universe

**Joe Bolle, November 2026**

This folder contains Python scripts that verify the formulas and calculations
from the Superfluid Bubble Universe theory papers. Each script tests a
specific calculation and prints whether the result checks out.

Researcher page: https://muse.ai/s/researcher-page-xyxi6xpxg0q6f9g/Pun0q-2syetidiDebNEPpoLdsUUaMtOjnmYcmFxa-aE

One-page summary: SUMMARY.md and one-page-summary.pdf

Main paper: https://zenodo.org/records/24525538

Boundary test: https://zenodo.org/records/24760586

New boundary scripts: gravity_rho_test.py, magnetic_polarization_test.py, edge_warp_coefficient_test.py. Lean files: DensitySectors.lean and ParallelChannels.lean.

## Scripts

### 1. `desi_chi_squared.py`
Verifies the DESI DR2 chi-squared values for three models:
- **LCDM** (baseline): chi2 = 11.39
- **Velasquez** (one frequency): chi2 = 5.07
- **Joe** (two frequencies): chi2 = 3.75

Also shows the 55-point historical H(z) results:
- LCDM: 45.56, Velasquez: 36.79, Joe: 30.16

**Source:** `desi-two-bubble-analysis.md`, `desi-historical-data-analysis.md`

### 2. `superfluid_density.py`
Verifies the superfluid density calculation from the critical density:
- rho_s = 9.5 x 10^-27 kg/m^3
- Range: 3 x 10^-27 to 3 x 10^-26 kg/m^3
- Formula: rho_crit = 3 * H0^2 / (8 * pi * G)

Also shows the DESI 2-5% density oscillation and compares rho_s
to familiar densities (water, air, interstellar medium, baryonic matter).

**Source:** `superfluid-density-calculation.md`

### 3. `fermion_mass.py`
Tests the fermion mass synthesis formula:
- m_f = sqrt(rho_s) * kappa * (delta_rho_s / rho_s) * (4*pi/3) * r_trap^3

Calibrates the coupling constant kappa from the electron mass, then
checks if scaling the trap radius reproduces the muon and tau masses.
Also shows the density dependence: a 2-5% density oscillation produces
a 1-2.5% mass oscillation.

**Source:** `fermion-mass-synthesis.md`

### 4. `muon_oscillation.py`
Simulates the universal oscillation's effect on muon g-2 measurements:
- Checks if the 4 muon measurements (2001-2023) are consistent with
  a constant value (they are: chi2/dof = 0.20)
- Calculates the predicted cosmological drift over 21 years
  (undetectable: ~10^-6 x 10^-11, one-billionth of Fermilab precision)
- Tests Joe's hypothesis: true signal 0.3-0.5 sigma appears as
  0.29-0.59 sigma due to time dilation and phase interference

**Source:** `muon-hz-correlation-analysis.md`, `muon-run-data-search.md`

### 5. `black_hole_ring.py`
Verifies the black hole ring size calculations for M87* and Sgr A*:
- Calculates Schwarzschild radius, photon sphere, and GR shadow diameter
- Compares GR predictions to EHT observations
- Shows the BHEX 2031 prediction: subring brightness 5-43% over GR
- Explains why ring size cannot distinguish the meniscus model from GR

**Source:** `black-hole-light-bending-calculations.md`

### 6. `field_equations.py`
Verifies the field equations of the framework:
- Sound speed from logarithmic Schrodinger equation: c_s = sqrt(b/m) = c
- Acoustic metric in the static case (conformally flat)
- PPN parameters: gamma = beta = 1 (same as GR)
- Solar system tests: light deflection (1.75 arcsec), Mercury perihelion
  (43 arcsec/century), Shapiro delay
- Where the framework deviates from GR (testable predictions)

**Source:** `field-equations-derivation.md`

### 7. `lattice_reproduction.py`
Reproduces Greg Partin's two-field C19 lattice (simplified to a 3x3x3
lattice) and adds Joe's density mechanism:
- Dirac dispersion check: lattice E = 0.520685 vs continuum 0.520693,
  difference 0.0015% (PASS, under 1%)
- Sector dominance vs density with a threshold model: above
  rho_crit = 5e-27 kg/m^3 sector A (electron) dominates, below it
  sector B (neutrino-like) dominates
- Fermion mass formula check: electron 0.511 MeV, muon 105.7 MeV,
  tau 1777 MeV reproduced from the electron calibration

**Source:** Greg's Lean repo (github.com/gpartin/LeanDiracDerivation),
`fermion-mass-synthesis.md`

### 8. `lattice_density_sectors.py`
The next step in rebuilding Greg's lattice for Joe's theory: the sector
masses now depend on density. Sector B is LIGHT, not massless
(neutrino-like, ~0.1 eV; Joe's call, 2026-11-25). The chain tested is:
density sets mass, mass sets speed, via E^2 = (pc)^2 + (mc^2)^2.
- Dirac dispersion still holds within 1% at every test density
  (1e-27, 3e-27, 9.5e-27, 3e-26 kg/m^3), both sectors
- Sector A dominates above rho_crit, sector B below it
- Speeds at fixed momentum: sector B near c at every density,
  sector A slows from v/c = 0.9945 (low density) to 0.3019 (high)
- Threshold scan: sector A passes 50% at exactly rho_crit = 5e-27,
  and the 10%-to-90% switch spans a factor of 3 in density (sharp)

Honest limits (stated in the script): the r_A(rho) and r_B(rho) forms
are CHOSEN inputs, not derived, and rho_crit is still an input. The
script tests consistency, not derivation. Deriving rho_crit from
Greg's lattice parameters is the open job.

**Source:** `lattice_reproduction.py`,
`research_notes/greg-lattice-map/lattice-map.md`

### 9. `rho_crit_derivation.py`
Attempts to derive the rho_crit threshold from Greg's lattice action
instead of typing it in. Result (stated in the script): the action
gives the threshold form, but the numeric zero depends on trap
geometry/mode. Target x = 10/19 needs S_c = 190.0; no tested
Greg-natural trap/mode gives that exactly. The gap stays open.

### 10. `helix_wave_scan.py`
Scans rounded-shear helix wave shapes against the rho_crit threshold
formula. Result: S_c rises as the wave spreads out, and a target
crossing exists, but the width/shoulder radius must come from
bubble-contact geometry. Fitting them to 190 is not a derivation.

### 11. `wave_curvature_measure.py`
Tests measuring a local radius R from a wave crest (R = s / Delta_theta)
on a synthetic crest with a known shoulder radius. Result: the
measurement recovers the local R in the scan (errors about 1-2%).

### 12. `lattice_animation.py`
Text side-by-side comparing Greg's lattice (two sectors, no selection
mechanism) with Joe's density version (density picks which sector
manifests).

## How to Run

Each script is standalone. Run from the command line:

```bash
python desi_chi_squared.py
python superfluid_density.py
python fermion_mass.py
python muon_oscillation.py
python black_hole_ring.py
python field_equations.py
python lattice_reproduction.py
python lattice_density_sectors.py
python rho_crit_derivation.py
python helix_wave_scan.py
python wave_curvature_measure.py
python lattice_animation.py
```

Or run all at once:

```bash
for f in *.py; do echo "=== $f ==="; python "$f"; echo; done
```

## Requirements

- Python 3.6 or later
- Standard library only (math module)
- No external packages required (numpy, scipy, matplotlib not needed)

## What the Tests Verify

| Test | What it checks | Expected result |
|------|---------------|-----------------|
| DESI chi-squared | Two-frequency model fits better than LCDM and Velasquez | Joe chi2=3.75 < Velasquez 5.07 < LCDM 11.39 |
| Superfluid density | rho_s from critical density | 9.5 x 10^-27 kg/m^3 |
| Fermion mass | Formula reproduces muon/tau from electron calibration | Mass ratios match (206.77x, 3477x) |
| Muon oscillation | Cosmological drift is undetectable; measurements constant | chi2/dof = 0.20, drift ~10^-6 x 10^-11 |
| Black hole ring | GR shadow matches EHT observations | M87*: 39.7 uas vs 42 observed; Sgr A*: 53.3 vs 51.8 |
| Field equations | PPN gamma=beta=1, solar system tests pass | Light deflection 1.75", Mercury 43"/century |
| Lattice reproduction | Greg's lattice Dirac check + density threshold | Dispersion 0.0015%; A above rho_crit, B below |
| Lattice density sectors | Density-dependent masses, speeds, sharp switch | Dispersion <1% all densities; 50% at rho_crit; v_A 0.99 -> 0.30 |
| rho_crit derivation | Can the threshold be derived, not typed in? | Form yes; numeric zero depends on trap geometry — OPEN |
| Helix wave scan | Do helix modes give S_c = 190? | Crossing exists; fitting is not a derivation — OPEN |
| Wave curvature | Recover local R from a wave crest | Recovers R within about 1-2% in the scan |

## Publication

The results of these tests will be published as a separate Zenodo paper
after they are run and verified. This provides independent computational
verification of the calculations in the main theory papers.

## Notes

- All scripts use only the Python standard library (no pip installs needed)
- Each script prints clear PASS/CHECK results
- Formulas are cited in comments with source file references
- The scripts do not modify any files; they only print results
