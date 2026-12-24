noncomputable def primeSide : ℝ :=
  ∑' m : ℕ, ∑ σ, Λ σ m * ∑ τ, correlation (f τ) (f (σ * τ)) m
