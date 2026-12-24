noncomputable def regularizedLog (y : ℝ) : ℝ :=
  ∫ u in (0 : ℝ)..y, regularizedInv u
