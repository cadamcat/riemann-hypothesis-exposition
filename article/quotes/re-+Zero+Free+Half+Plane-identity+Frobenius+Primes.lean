def identityFrobeniusPrimes : Set ℕ :=
  {p : ℕ | p.Prime ∧ frobeniusWeight L 1 p = 1}
