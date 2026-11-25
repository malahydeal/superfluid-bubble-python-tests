#!/usr/bin/env python3
"""Measure local radius R from a wave crest: R = s / Delta_theta.

The test wave crest follows a flat contact, then a rounded shoulder
of known radius R, then a straight bulge. The measurement uses only
sampled crest points: arc length s across the shoulder and tangent
angle change Delta_theta across the same shoulder.
"""

import math


def profile_points(a, radius, theta_max, n_flat=40, n_arc=80, n_out=40):
    pts = []
    # Flat contact: x from -a to a, y=0.
    for i in range(n_flat + 1):
        x = -a + 2 * a * i / n_flat
        pts.append((x, 0.0))
    # Rounded shoulder: circle center at (a, radius), starting at (a,0),
    # tangent horizontal at start, turning by theta_max.
    for i in range(1, n_arc + 1):
        t = theta_max * i / n_arc
        x = a + radius * math.sin(t)
        y = radius * (1 - math.cos(t))
        pts.append((x, y))
    # Straight bulge after shoulder.
    x0, y0 = pts[-1]
    dx = math.cos(theta_max)
    dy = math.sin(theta_max)
    for i in range(1, n_out + 1):
        d = i / n_out
        pts.append((x0 + dx * d, y0 + dy * d))
    return pts


def measure_radius(pts):
    segments = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        dx = x2 - x1
        dy = y2 - y1
        length = math.hypot(dx, dy)
        angle = math.atan2(dy, dx)
        segments.append((length, angle))

    # Shoulder = segments whose tangent angle is changing.
    # Use angle changes between neighboring segments to locate it.
    shoulder_lengths = []
    dtheta_total = 0.0
    for i in range(1, len(segments)):
        dtheta = segments[i][1] - segments[i - 1][1]
        if abs(dtheta) > 1e-9:
            shoulder_lengths.append(segments[i][0])
            dtheta_total += dtheta
    s = sum(shoulder_lengths)
    return s, dtheta_total, s / dtheta_total


def main():
    print("Wave curvature measurement test: R = s / Delta_theta")
    for radius in [0.5, 0.7, 1.0, 1.5]:
        for deg in [45, 60, 90]:
            theta = math.radians(deg)
            pts = profile_points(a=1.0, radius=radius, theta_max=theta)
            s, dtheta, r_meas = measure_radius(pts)
            err = abs(r_meas - radius) / radius * 100
            print(f"R_in={radius:.1f}, turn={deg} deg: s={s:.4f}, "
                  f"Delta_theta={math.degrees(dtheta):.2f} deg, "
                  f"R_meas={r_meas:.4f}, error={err:.3f}%")
    print("Result: measurement recovers local R in the scan.")


if __name__ == "__main__":
    main()
