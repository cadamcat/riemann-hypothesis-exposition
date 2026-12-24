theorem exists_castelnuovoSeveri :
    ∃ q ≥ (2 : ℝ), ∃ Q : ℕ, (2 * q) ^ 2 ≤ Q ∧ ∃ C > (0 : ℝ),
      ∀ (N : ℕ) (T : Ladder Gal(L/ℚ) N q) (h : Fin N → ℝ), (∀ i, 0 < h i) →
        primeSide (LSeries.roughPart Q <| frobeniusVonMangoldt L ·) (T.trapezoids h) ≤
          T.degreeProduct h + C * T.errorTerm h := …
