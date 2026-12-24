theorem all_regularizedZeta_zeroFree_of_galois_bounds
    (h : ∀ (L : Type) [Field L] [NumberField L] [IsGalois ℚ L], ∀ δ : ℝ, 0 < δ → δ < 1 / 2 →
      WeightedPrimeSumBound (frobeniusWeight L) (identityFrobeniusPrimes L) δ) :
    AllRegularizedZetaZeroFreeRightOfHalf := …
