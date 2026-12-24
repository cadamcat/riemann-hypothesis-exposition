theorem differentiableOnEqPrimes {Γ : Type*} [Fintype Γ] [Nonempty Γ] {sh : Γ → ℕ → ℝ}
    (hsh : PrimeCondition_3 sh) {𝒬 : Set ℕ} (offInProof : AtTopIccCondition 𝒬) {δ : ℝ} (hδ : 0 < δ) (hLe_2 : δ ≤ 1 / 2)
    (h : WeightedPrimeSumBound sh 𝒬 δ) (c : Γ) :
    ∃ u : ℂ → ℂ, DifferentiableOn ℂ u {w : ℂ | 1 - δ < w.re} ∧ ∀ w : ℂ, 1 < w.re →
      u w = ∑' p : Nat.Primes, (sh c p * Real.log p : ℂ) * (p : ℂ) ^ (-w) -
        1 / (Fintype.card Γ : ℂ) / (w - 1) := …
