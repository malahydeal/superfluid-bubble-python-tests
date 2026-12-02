-- Parallel channel arithmetic links
-- These prove the number links only.
-- The physical claim (healing flux uses both sector channels)
-- stays a model statement to prove from the action.

-- Two sector responses add: 19 + 19 = 38
theorem two_sector_response : 19 + 19 = 38 := rfl

-- Fourth order isotropy fixes the C19 weight ratio.
-- Face weight a, edge weight b.
-- Isotropy needs 2a + 8b = 12b, so a = 2b.
theorem isotropy_weight (a b : Nat) (h : 2 * a + 8 * b = 12 * b) :
    a = 2 * b := by
  omega

-- Transport over response: 12 / 38 = 6 / 19 (cross multiplied form)
theorem transport_ratio : 12 * 19 = 6 * 38 := rfl

-- Midpoint check, scaled by 2 to stay in Nat.
-- Midpoint (1,1) scaled, center (0,0), edge neighbor (2,2).
-- Squared distance to center equals squared distance to neighbor.
theorem midpoint_equidistant :
    (1 - 0) * (1 - 0) + (1 - 0) * (1 - 0)
      = (2 - 1) * (2 - 1) + (2 - 1) * (2 - 1) := rfl

-- Parallel width: 1/w = 1/xi + 1/xi gives w = xi/2.
-- Cross multiplied Nat form: if 2 * w = xi then w is half of xi.
theorem parallel_width (w xi : Nat) (h : 2 * w = xi) : w + w = xi := by
  omega
