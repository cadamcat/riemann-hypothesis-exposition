import Mathlib

/-!
# The published extended Riemann hypothesis implies Mathlib's Riemann hypothesis

`ExtendedRiemannHypothesis.Statement` below is copied verbatim from the statement file
`ExtendedRiemannHypothesis.lean` published on 7 December 2026 (`statements_only.tar.gz`, SHA-256
8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796; the definition is its lines 8–12,
inside the same namespace; the placeholder `theorem statement : Statement := sorry` is omitted). The theorem
`riemannHypothesis_of_extendedRiemannHypothesis` derives Mathlib's `RiemannHypothesis` from it, using
only the case `F = ℚ`. Checked against Lean v4.34.1 and Mathlib d13f23b7, the versions of the readable
edition's project 14.
-/

set_option autoImplicit false
set_option relaxedAutoImplicit false

namespace ExtendedRiemannHypothesis

def Statement : Prop :=
  ∀ (F : Type) [Field F] [NumberField F],
    ∃ Z : ℂ → ℂ, Differentiable ℂ Z ∧
      (∀ s : ℂ, 1 < s.re → Z s = (s - 1) * NumberField.dedekindZeta F s) ∧
      (∀ s : ℂ, 0 < s.re → Z s = 0 → s.re = 1 / 2)

end ExtendedRiemannHypothesis

namespace ERHBridge

open Complex NumberField

/-- The ideal `(n)` of `𝓞 ℚ` has absolute norm `n`. -/
lemma absNorm_span_natCast (n : ℕ) : Ideal.absNorm (Ideal.span {(n : 𝓞 ℚ)}) = n := by
  rw [Ideal.absNorm_span_singleton]
  have h : ((n : 𝓞 ℚ)) = algebraMap ℤ (𝓞 ℚ) (n : ℤ) := by simp
  rw [h, Algebra.norm_algebraMap, RingOfIntegers.rank, Module.finrank_self, pow_one]
  simp

/-- For `n ≠ 0`, `𝓞 ℚ` has exactly one ideal of absolute norm `n`. -/
lemma card_ideals_of_absNorm (n : ℕ) (hn : n ≠ 0) :
    Nat.card {I : Ideal (𝓞 ℚ) // Ideal.absNorm I = n} = 1 := by
  rw [Nat.card_eq_one_iff_exists]
  refine ⟨⟨Ideal.span {(n : 𝓞 ℚ)}, absNorm_span_natCast n⟩, ?_⟩
  rintro ⟨I, hI⟩
  apply Subtype.ext
  change I = Ideal.span {(n : 𝓞 ℚ)}
  have hmem : ((n : ℕ) : 𝓞 ℚ) ∈ I := by
    have := Ideal.absNorm_mem I
    rwa [hI] at this
  have hle : Ideal.span {(n : 𝓞 ℚ)} ≤ I := (Ideal.span_singleton_le_iff_mem I).2 hmem
  obtain ⟨J, hJ⟩ := Ideal.dvd_iff_le.2 hle
  have hnorm := congrArg Ideal.absNorm hJ
  rw [absNorm_span_natCast, map_mul, hI] at hnorm
  have hJ1 : Ideal.absNorm J = 1 := by
    have h' : n * 1 = n * Ideal.absNorm J := by rw [mul_one]; exact hnorm
    exact (Nat.eq_of_mul_eq_mul_left (Nat.pos_of_ne_zero hn) h').symm
  rw [Ideal.absNorm_eq_one_iff] at hJ1
  rw [hJ, hJ1, Ideal.mul_top]

/-- On `Re s > 1` the Dedekind zeta function of `ℚ` is the Riemann zeta function. -/
lemma dedekindZeta_rat {s : ℂ} (hs : 1 < s.re) : dedekindZeta ℚ s = riemannZeta s := by
  rw [← LSeries_one_eq_riemannZeta hs, dedekindZeta]
  refine LSeries_congr (fun {n} hn => ?_) s
  simp [card_ideals_of_absNorm n hn]

/-- An entire function equal to `(s - 1) ζ(s)` on `Re s > 1` equals it on `s ≠ 1`. -/
lemma eq_on_compl_one {Z : ℂ → ℂ} (hZ : Differentiable ℂ Z)
    (hZeq : ∀ s : ℂ, 1 < s.re → Z s = (s - 1) * riemannZeta s) :
    ∀ s : ℂ, s ≠ 1 → Z s = (s - 1) * riemannZeta s := by
  have hU : IsOpen ({1}ᶜ : Set ℂ) := isOpen_compl_singleton
  have hconn : IsPreconnected ({1}ᶜ : Set ℂ) :=
    (isConnected_compl_singleton_of_one_lt_rank (by rw [Complex.rank_real_complex]; norm_num) 1).isPreconnected
  have hf : AnalyticOnNhd ℂ Z {1}ᶜ := (hZ.differentiableOn).analyticOnNhd hU
  have hg : AnalyticOnNhd ℂ (fun s => (s - 1) * riemannZeta s) {1}ᶜ := by
    refine DifferentiableOn.analyticOnNhd (fun s hs => ?_) hU
    exact ((differentiableAt_id.sub_const 1).mul
      (differentiableAt_riemannZeta hs)).differentiableWithinAt
  have h2 : (2 : ℂ) ∈ ({1}ᶜ : Set ℂ) := by norm_num
  have hev : Z =ᶠ[nhds (2 : ℂ)] fun s => (s - 1) * riemannZeta s := by
    have hopen : IsOpen {s : ℂ | 1 < s.re} := isOpen_lt continuous_const continuous_re
    filter_upwards [hopen.mem_nhds (show (1 : ℝ) < (2 : ℂ).re by norm_num)] with s hs
    exact hZeq s hs
  intro s hs
  exact hf.eqOn_of_preconnected_of_eventuallyEq hg hconn h2 hev hs

/-- No zero of `ζ` with real part greater than `1/2`, from the extended Riemann hypothesis for `ℚ`. -/
lemma zeta_ne_zero_right (h : ExtendedRiemannHypothesis.Statement) :
    ∀ s : ℂ, 1 / 2 < s.re → riemannZeta s ≠ 0 := by
  obtain ⟨Z, hZ, hZeq, hZzero⟩ := h ℚ
  have hZeq' : ∀ s : ℂ, 1 < s.re → Z s = (s - 1) * riemannZeta s := fun s hs => by
    rw [hZeq s hs, dedekindZeta_rat hs]
  intro s hs hζ
  by_cases h1 : s = 1
  · subst h1
    have h1re : (1 : ℝ) ≤ (1 : ℂ).re := by simp
    exact riemannZeta_ne_zero_of_one_le_re h1re hζ
  · have hZs : Z s = 0 := by rw [eq_on_compl_one hZ hZeq' s h1, hζ, mul_zero]
    have := hZzero s (by linarith) hZs
    linarith

/-- Zeros of `ζ` to the left of the line are reflected to the right by the functional equation. -/
lemma re_eq_half_of_right (hright : ∀ s : ℂ, 1 / 2 < s.re → riemannZeta s ≠ 0) :
    RiemannHypothesis := by
  intro s hs htriv _
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · -- reflect: ζ(s) = 0 with Re s < 1/2 gives a factor of the functional equation at 1 - s
    have hs0 : s ≠ 0 := by
      rintro rfl
      rw [riemannZeta_zero] at hs
      norm_num at hs
    set w := 1 - s with hw
    have hwre : 1 / 2 < w.re := by rw [hw, sub_re, one_re]; linarith
    have hw1 : w ≠ 1 := by
      intro h; apply hs0; rw [hw] at h; linear_combination -h
    have hwn : ∀ n : ℕ, w ≠ -(n : ℂ) := by
      intro n h
      have := congrArg re h
      rw [neg_re, natCast_re] at this
      have : (0 : ℝ) ≤ n := n.cast_nonneg
      linarith
    have hfe := riemannZeta_one_sub hwn hw1
    have hsw : 1 - w = s := by rw [hw]; ring
    rw [hsw, hs] at hfe
    have hpi : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
    have hA : (2 : ℂ) * (2 * (Real.pi : ℂ)) ^ (-w) ≠ 0 :=
      mul_ne_zero two_ne_zero (cpow_ne_zero_iff.2 (Or.inl (mul_ne_zero two_ne_zero hpi)))
    have hG : Gamma w ≠ 0 := Gamma_ne_zero_of_re_pos (by linarith)
    have hZw : riemannZeta w ≠ 0 := hright w hwre
    have hcos : cos ((Real.pi : ℂ) * w / 2) = 0 := by
      have h0 := hfe.symm
      rcases mul_eq_zero.1 h0 with h | h
      · rcases mul_eq_zero.1 h with h' | h'
        · rcases mul_eq_zero.1 h' with h'' | h''
          · exact absurd h'' hA
          · exact absurd h'' hG
        · exact h'
      · exact absurd h hZw
    rw [cos_eq_zero_iff] at hcos
    obtain ⟨k, hk⟩ := hcos
    -- π w / 2 = (2k+1) π / 2, so w = 2k + 1 and s = -2k
    have hwk : w = 2 * (k : ℂ) + 1 := by
      have h3 : (w - (2 * (k : ℂ) + 1)) * (Real.pi : ℂ) = 0 := by linear_combination 2 * hk
      rcases mul_eq_zero.1 h3 with h | h
      · linear_combination h
      · exact absurd h hpi
    have hsk : s = -2 * (k : ℂ) := by rw [hw] at hwk; linear_combination -hwk
    have hsre : s.re = -2 * (k : ℝ) := by rw [hsk]; simp
    rcases lt_trichotomy k 0 with hk0 | hk0 | hk0
    · have : (k : ℝ) ≤ -1 := by exact_mod_cast (show k ≤ -1 by omega)
      linarith
    · exact hs0 (by rw [hsk, hk0]; simp)
    · apply htriv
      refine ⟨(k - 1).toNat, ?_⟩
      have hnk : ((k - 1).toNat : ℤ) = k - 1 := Int.toNat_of_nonneg (by omega)
      have h' : (((k - 1).toNat : ℕ) : ℂ) = (k : ℂ) - 1 := by
        have := congrArg (fun m : ℤ => (m : ℂ)) hnk
        push_cast at this
        exact this
      rw [hsk, h']
      ring
  · exact hright s hgt hs

/-- **The bridge.** The published extended Riemann hypothesis implies Mathlib's `RiemannHypothesis`. -/
theorem riemannHypothesis_of_extendedRiemannHypothesis
    (h : ExtendedRiemannHypothesis.Statement) : RiemannHypothesis :=
  re_eq_half_of_right (zeta_ne_zero_right h)

end ERHBridge

#print axioms ERHBridge.riemannHypothesis_of_extendedRiemannHypothesis
