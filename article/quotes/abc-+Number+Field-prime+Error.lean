noncomputable def primeError (Q : ℕ) (q : ℝ) (σ : Gal(L/ℚ)) (u : ℝ) : ℝ :=
  (smoothedSum q (roughPart Q (frobeniusVonMangoldt L σ)) u.exp -
    (∫ y in Set.Ioi 0, autocorrelation q y) * (u.exp + 1)) / (u / 2).exp
