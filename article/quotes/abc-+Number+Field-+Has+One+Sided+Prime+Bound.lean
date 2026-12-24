structure HasOneSidedPrimeBound (Q : ℕ) (q : ℝ) : Prop where
  /-- The bump is not zero. -/
  one_lt : 1 < q
  /-- So many primes are left out that the smoothed counts vanish for `u ≤ 0`. -/
  sq_le : (2 * q) ^ 2 ≤ Q
  /-- For some `C ≥ 0` the prime error of each `σ` at each `u > 0` is at most `C u`. -/
  exists_le : ∃ C ≥ 0, ∀ σ : Gal(L/ℚ), ∀ u > 0, primeError L Q q σ u ≤ C * u
