#!/usr/bin/env python3
"""
Lattice Animation: Greg's Lattice vs Joe's Lattice with Density
================================================================

Creates a side-by-side animated visualization comparing:
- LEFT: Greg Partin's lattice (two spinor sectors, no density selection)
- RIGHT: Joe Bolle's lattice (density mechanism selects which sector manifests)

The animation shows how the two lattices behave differently over time.
Greg's lattice has both sectors coexisting equally.
Joe's lattice has density picking a winner — one sector dominates.

Requirements:
    pip install matplotlib numpy

Usage:
    python lattice_animation.py

Output:
    - Opens an animation window showing both lattices side by side
    - Saves lattice_comparison.mp4 (if ffmpeg is available)
    - Saves lattice_comparison.gif (fallback, always works)

Controls:
    - Close the window to stop the animation
    - The animation loops automatically
"""

import math
import random

try:
    import matplotlib.pyplot as plt
    import matplotlib.animation as animation
    import numpy as np
except ImportError:
    print("ERROR: This script needs matplotlib and numpy.")
    print("Install them with: pip install matplotlib numpy")
    print()
    print("If pip doesn't work, try: python -m pip install matplotlib numpy")
    exit(1)

# ============================================================================
# SETUP
# ============================================================================

# Lattice grid: 10x10 = 100 sites per lattice
GRID_SIZE = 10
N_SITES = GRID_SIZE * GRID_SIZE

# Animation parameters
N_FRAMES = 200  # Total frames in the animation loop
INTERVAL = 50   # Milliseconds between frames (50ms = 20 fps)

# Density parameters (Joe's mechanism)
RHO_S = 9.5e-27      # Superfluid density (Joe's value)
RHO_CRIT = 5.0e-27   # Critical density threshold
ALPHA_A = 1.0        # Sector A coupling (strong)
ALPHA_B = 0.3        # Sector B coupling (weak)

# Random seed for reproducibility
random.seed(42)
np.random.seed(42)

# Each lattice site has a random phase (for oscillation)
phases_greg = np.random.uniform(0, 2 * math.pi, N_SITES)
phases_joe = np.random.uniform(0, 2 * math.pi, N_SITES)

# Each site has a random bias (small individual preference)
bias_greg = np.random.uniform(-0.15, 0.15, N_SITES)
bias_joe = np.random.uniform(-0.15, 0.15, N_SITES)

# Site positions (grid coordinates)
x_coords = np.tile(np.arange(GRID_SIZE), GRID_SIZE)
y_coords = np.repeat(np.arange(GRID_SIZE), GRID_SIZE)

print("=" * 70)
print("LATTICE ANIMATION: GREG vs JOE")
print("=" * 70)
print()
print(f"Grid: {GRID_SIZE}x{GRID_SIZE} = {N_SITES} sites per lattice")
print(f"Frames: {N_FRAMES} ({N_FRAMES * INTERVAL / 1000:.0f} seconds per loop)")
print()
print("LEFT: Greg's lattice - both sectors coexist equally")
print("RIGHT: Joe's lattice - density selects the dominant sector")
print()
print("Blue = Sector A (Electron)")
print("Orange = Sector B (Neutrino-like)")
print()
print("Close the animation window to stop.")
print()

# ============================================================================
# FIGURE SETUP
# ============================================================================

fig, (ax_greg, ax_joe) = plt.subplots(1, 2, figsize=(14, 7))
fig.suptitle("Greg Partin Lattice vs Joe Bolle Lattice + Density",
             fontsize=16, fontweight='bold')

# Greg's lattice (left)
ax_greg.set_title("Greg's Lattice\n(Both sectors coexist)", fontsize=12)
ax_greg.set_xlim(-0.5, GRID_SIZE - 0.5)
ax_greg.set_ylim(-0.5, GRID_SIZE - 0.5)
ax_greg.set_aspect('equal')
ax_greg.set_xticks([])
ax_greg.set_yticks([])
ax_greg.set_facecolor('#0f0f23')

# Joe's lattice (right)
ax_joe.set_title("Joe's Lattice + Density\n(Density selects sector)", fontsize=12)
ax_joe.set_xlim(-0.5, GRID_SIZE - 0.5)
ax_joe.set_ylim(-0.5, GRID_SIZE - 0.5)
ax_joe.set_aspect('equal')
ax_joe.set_xticks([])
ax_joe.set_yticks([])
ax_joe.set_facecolor('#0f0f23')

# Density indicator text
density_text = fig.text(0.5, 0.02,
    f"Density: rho_s = {RHO_S:.1e} kg/m3 | Critical: rho_crit = {RHO_CRIT:.1e} kg/m3",
    ha='center', fontsize=10, color='#888888')

# Initialize scatter plots
# Colors: blue (Sector A) to orange (Sector B)
# We'll update colors each frame based on sector dominance
scatter_greg = ax_greg.scatter(x_coords, y_coords, s=200, c='blue', alpha=0.8)
scatter_joe = ax_joe.scatter(x_coords, y_coords, s=200, c='blue', alpha=0.8)

# Add grid lines (lattice bonds)
for ax in [ax_greg, ax_joe]:
    for i in range(GRID_SIZE):
        ax.axhline(i, color='white', alpha=0.1, linewidth=0.5)
        ax.axvline(i, color='white', alpha=0.1, linewidth=0.5)

# ============================================================================
# ANIMATION FUNCTION
# ============================================================================

def calculate_greg_sectors(frame):
    """
    Greg's lattice: both sectors coexist equally.
    Each site oscillates between Sector A and Sector B.
    No density selection — both sectors are equally present.
    """
    time = frame * 0.1
    # Each site oscillates sinusoidally between sectors
    # prob_A = 0.5 + oscillation (ranges 0.3 to 0.7, centered on 0.5)
    oscillation = np.sin(time + phases_greg) * 0.2
    prob_A = 0.5 + oscillation + bias_greg
    prob_A = np.clip(prob_A, 0, 1)
    return prob_A

def calculate_joe_sectors(frame):
    """
    Joe's lattice: density selects the dominant sector.
    At high density (rho > rho_crit), Sector A dominates.
    The density oscillates slightly over time to show the transition.
    """
    time = frame * 0.1

    # Density oscillates around the critical value to show both regimes
    # This lets Joe see the transition from Sector A to Sector B
    density_factor = 1.0 + 0.8 * math.sin(time * 0.3)  # Oscillates 0.2 to 1.8
    rho_current = RHO_S * density_factor

    # Threshold model: above rho_crit, Sector A wins; below, Sector B wins
    if rho_current > RHO_CRIT:
        excess = (rho_current - RHO_CRIT) / RHO_CRIT
        frac_A = 0.5 + 0.5 * min(excess, 1.0)
    else:
        deficit = (RHO_CRIT - rho_current) / RHO_CRIT
        frac_B = 0.5 + 0.5 * min(deficit, 1.0)
        frac_A = 1.0 - frac_B

    # Apply coupling strengths
    coupling_A = frac_A * ALPHA_A
    coupling_B = (1 - frac_A) * ALPHA_B
    total = coupling_A + coupling_B
    frac_A = coupling_A / total

    # Each site: base dominance + individual oscillation + bias
    oscillation = np.sin(time + phases_joe) * 0.1
    prob_A = frac_A + oscillation + bias_joe
    prob_A = np.clip(prob_A, 0, 1)

    return prob_A, rho_current

def prob_to_color(prob_A):
    """
    Convert sector probability to RGB color.
    prob_A = 1.0 -> pure blue (Sector A)
    prob_A = 0.0 -> pure orange (Sector B)
    prob_A = 0.5 -> purple (mixed)
    """
    # Blue: (79, 195, 247), Orange: (255, 138, 101)
    r = 79 + (255 - 79) * (1 - prob_A)
    g = 195 + (138 - 195) * (1 - prob_A)
    b = 247 + (101 - 247) * (1 - prob_A)
    return np.stack([r / 255, g / 255, b / 255], axis=1)

def prob_to_size(prob_A):
    """
    Convert sector dominance to dot size.
    Strong dominance (near 0 or 1) = large dot.
    Even mix (near 0.5) = small dot.
    """
    dominance = np.abs(prob_A - 0.5) * 2  # 0 (even) to 1 (dominant)
    return 100 + dominance * 300  # Size 100 to 400

def update(frame):
    """Update function called each animation frame."""
    # Greg's lattice (left): both sectors coexist
    prob_A_greg = calculate_greg_sectors(frame)
    colors_greg = prob_to_color(prob_A_greg)
    sizes_greg = prob_to_size(prob_A_greg)
    scatter_greg.set_color(colors_greg)
    scatter_greg.set_sizes(sizes_greg)

    # Joe's lattice (right): density selects sector
    prob_A_joe, rho_current = calculate_joe_sectors(frame)
    colors_joe = prob_to_color(prob_A_joe)
    sizes_joe = prob_to_size(prob_A_joe)
    scatter_joe.set_color(colors_joe)
    scatter_joe.set_sizes(sizes_joe)

    # Update density text
    if rho_current > RHO_CRIT:
        status = "Sector A (Electron) dominates"
    else:
        status = "Sector B (Neutrino-like) dominates"
    density_text.set_text(
        f"Density: rho = {rho_current:.1e} kg/m3 | "
        f"Critical: {RHO_CRIT:.1e} kg/m3 | {status}"
    )

    return scatter_greg, scatter_joe, density_text

# ============================================================================
# RUN ANIMATION
# ============================================================================

print("Starting animation...")
print("(Close the window to stop)")
print()

ani = animation.FuncAnimation(
    fig, update, frames=N_FRAMES,
    interval=INTERVAL, blit=False, repeat=True
)

# Try to save as MP4 (requires ffmpeg)
try:
    print("Saving as MP4...")
    ani.save('lattice_comparison.mp4', writer='ffmpeg', fps=20)
    print("Saved: lattice_comparison.mp4")
except Exception as e:
    print(f"MP4 save failed (ffmpeg not available): {e}")
    print("Trying GIF instead...")
    try:
        ani.save('lattice_comparison.gif', writer='pillow', fps=20)
        print("Saved: lattice_comparison.gif")
    except Exception as e2:
        print(f"GIF save failed: {e2}")
        print("Animation will only display in the window (no file saved).")

print()
print("Showing animation window...")
plt.tight_layout()
plt.show()

print()
print("Animation closed.")
print()
print("What to look for:")
print("  LEFT (Greg): Dots stay purple-ish, oscillating gently.")
print("    Both sectors coexist. No clear winner.")
print()
print("  RIGHT (Joe): Dots shift between blue and orange.")
print("    When density is high, most dots turn blue (Sector A).")
print("    When density drops below critical, dots turn orange (Sector B).")
print("    The density mechanism picks a winner.")
print()
print("The difference: Greg's lattice has no selection mechanism.")
print("Joe's density provides the selection — that's the new physics.")
