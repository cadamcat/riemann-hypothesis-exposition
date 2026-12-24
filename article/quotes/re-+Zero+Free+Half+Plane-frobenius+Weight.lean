noncomputable def frobeniusWeight (c : L ≃ₐ[ℚ] L) (p : ℕ) : ℝ :=
  if p.Prime ∧ ¬ (p : ℤ) ∣ discr L then
    (Nat.card {P : Ideal (𝓞 L) // P ∈ (Ideal.span {(p : ℤ)}).primesOver (𝓞 L) ∧
        IsArithFrobAt ℤ c P} : ℝ) /
      Nat.card {P : Ideal (𝓞 L) // P ∈ (Ideal.span {(p : ℤ)}).primesOver (𝓞 L)}
  else 0
