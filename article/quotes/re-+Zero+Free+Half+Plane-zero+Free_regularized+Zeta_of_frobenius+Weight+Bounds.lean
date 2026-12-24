theorem zeroFree_regularizedZeta_of_frobeniusWeightBounds (L : Type*) [Field L] [NumberField L] [IsGalois ℚ L]
    (K : IntermediateField ℚ L)
    (h : ∀ δ : ℝ, 0 < δ → δ < 1 / 2 → WeightedPrimeSumBound (frobeniusWeight L) (identityFrobeniusPrimes L) δ) :
    HasZeroFreeRegularizedZetaContinuation K (1 / 2) := …
