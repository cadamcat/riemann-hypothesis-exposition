structure ArakelovDegree (A : ArithmeticGaussianGeometry) where
  deg : ∀ {ι : Type} [Fintype ι], A.M.Sub ι → ℝ
  summable : ∀ {ι κ} [Fintype ι] [Fintype κ] (t : Matrix κ ι ℤ) (S : A.M.Sub ι), A.IsStepGenerated S → A.globalImageDefectENNReal t S ≠ ∞
  nonpos : ∀ {ι} [Fintype ι] (S : A.M.Sub ι), A.IsStepGenerated S → deg S ≤ 0
  directSum : ∀ {ι κ} [Fintype ι] [Fintype κ] (S : A.M.Sub ι) (S' : A.M.Sub κ), A.IsStepGenerated S → A.IsStepGenerated S' →
    deg (directSumSubspace S S') = deg S + deg S'
  reindex : ∀ {ι κ} [Fintype ι] [Fintype κ] (e : ι ≃ κ) (S : A.M.Sub ι), A.IsStepGenerated S → deg (reindexSubspace e S) = deg S
  act : ∀ g {ι} [Fintype ι] (S : A.M.Sub ι), A.IsStepGenerated S → deg ((A.act.hom g).app ι S) = deg S
  step : ∀ U ∈ A.stepSubspaces, -Real.binEntropy (FiniteMassSubmoduleSystem.rank U) ≤ deg U
  rationalImage : ∀ {ι κ} [Fintype ι] [Fintype κ] (g : Matrix κ ι ℤ) (S : A.M.Sub ι), A.IsStepGenerated S →
    Function.Injective g.mulVec →
    deg S + A.globalImageDefect g S - FiniteMassSubmoduleSystem.rank S * Real.log (maxEntryNatAbs g) - logRowSupportCost g ≤ deg (ArithmeticGaussianGeometry.rationalImage g S)
  cut : ∀ {ι κ} [Fintype ι] [Fintype κ] (S : A.M.Sub (ι ⊕ κ)), A.IsStepGenerated S →
    deg S + A.globalImageDefect (projLeftMatrix ι κ) S - Fintype.card (ι ⊕ κ) * Real.log 2 ≤ deg (flat S) + deg (firstProjection S)
