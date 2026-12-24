noncomputable def degreeProduct : ℝ :=
  (∫ μ in Ioi 0, trapezoid q μ) * log q * (∑ i, h i * T.scale i) * ∑ j, h j
