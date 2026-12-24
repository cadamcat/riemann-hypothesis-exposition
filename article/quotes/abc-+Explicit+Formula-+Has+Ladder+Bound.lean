def HasLadderBound {G : Type*} [Group G] (x₀ : ℝ) (e : G → ℝ → ℝ) : Prop :=
  ∃ C ≥ 0, ∀ x ≥ x₀, ∀ {N : ℕ} (τ : Fin N → G) {y : Fin N → ℝ}, (∀ i, 0 < y i) →
    ∑ j, ∑ i > j, y i * y j * e (τ j * (τ i)⁻¹) ((i - j) * x) ≤
      C * ∑ i, y i ^ 2 * ((i + 1) * x + log N)
