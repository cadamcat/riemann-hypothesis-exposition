structure GaloisPrimeEstimateInputs : Prop where
  arith : ∃ A : ArithmeticGaussianGeometry, PreservesStepJoinsAtPrimes A ∧ IsFrobeniusRankInvariant A
  degree : ∀ A : ArithmeticGaussianGeometry, Nonempty (ArakelovDegree A)
  estimates : ∀ (A : ArithmeticGaussianGeometry) (d : ArakelovDegree A), d.NumberFieldAlgebraMapCondition 2000
  params : IooCondition
  baseChange : NumberFieldIsGaloisCondition_4
