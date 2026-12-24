def IsFrobeniusRankInvariant (A : ArithmeticGaussianGeometry) : Prop :=
  ∀ (P : Nat.Primes) {κ κ' : Type} [Fintype κ] [Fintype κ'] (t : Matrix κ' κ (AlgebraicClosureZMod P)) (S : A.M.Sub κ),
    FiniteMassSubmoduleSystem.rank (M := (A.res P).M) ((A.red P S).map (t.map fun x => x ^ (P : ℕ))) =
      FiniteMassSubmoduleSystem.rank (M := (A.res P).M) ((A.red P S).map t)
