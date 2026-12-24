noncomputable def regularizedInv (y : ℝ) : ℝ :=
  (1 - (max (1 - y) 0) ^ 4) / y
