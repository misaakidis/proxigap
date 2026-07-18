/-
Proxigap: the rung / two-word descent identity.

Formalizes the agreement identity of `notes/rung_theorem.md` (elementary
fiber trichotomy): for `c(x) = q₀(x²) + x·q₁(x²)` against an arbitrary
received word `r` on a char-≠2 multiplicative domain closed under `x ↦ -x`,

  agr(c, r) = 2 · agr⁽²⁾ + S

where `agr⁽²⁾` counts fibers with `(A,B)=(0,0)` and `S` counts proper
norm-form fibers `A² = y·B²`.  This is the Lean T2 deliverable of the
Descent Certificate roadmap (`notes/descent_certificate_roadmap.md` §2).

**Proved here.** Pair split, fiber trichotomy, square-domain census, `rung_agr`.

**Out of scope.** Per-rung Curve/`S`-sector bounds (certificate obligation);
iteration / FFT decimation census; quenched list ceilings.
-/
import Proxigap.EnergyIdentity

set_option linter.unusedSectionVars false

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### Agreement count -/

/-- Absolute agreement count of two words on domain `D`. -/
def agr (D : Finset F) (c r : F → F) : ℕ :=
  #{x ∈ D | c x = r x}

/-! ### Pair split (even / odd parts of a word) -/

/-- Even part of the pair split: `(r(x) + r(-x)) / 2`. -/
noncomputable def pairEven (r : F → F) (x : F) : F :=
  (r x + r (-x)) / 2

/-- Odd part of the pair split: `(r(x) - r(-x)) / (2x)`. -/
noncomputable def pairOdd (r : F → F) (x : F) : F :=
  (r x - r (-x)) / (2 * x)

lemma pairEven_neg (r : F → F) (x : F) :
    pairEven r (-x) = pairEven r x := by
  simp [pairEven, add_comm]

lemma pairOdd_neg (r : F → F) (x : F) (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    pairOdd r (-x) = pairOdd r x := by
  have h2x : (2 : F) * (-x) ≠ 0 := mul_ne_zero h2 (neg_ne_zero.mpr hx)
  have h2x' : (2 : F) * x ≠ 0 := mul_ne_zero h2 hx
  unfold pairOdd
  field_simp [h2x, h2x', hx]
  ring

lemma pairSplit_recon (r : F → F) (x : F) (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    r x = pairEven r x + x * pairOdd r x := by
  have h2x : (2 : F) * x ≠ 0 := mul_ne_zero h2 hx
  unfold pairEven pairOdd
  field_simp [h2x, hx]
  ring

/-! ### Coefficient / evaluation split -/

/-- Rung evaluation: `q₀(x²) + x · q₁(x²)`. -/
noncomputable def evalRung (q0 q1 : Polynomial F) (x : F) : F :=
  q0.eval (x ^ 2) + x * q1.eval (x ^ 2)

/-! ### Fiber residuals `A`, `B` -/

/-- `A` residual at a square-root representative `x` (`y = x²`). -/
noncomputable def fiberA (q0 : Polynomial F) (r : F → F) (x : F) : F :=
  q0.eval (x ^ 2) - pairEven r x

/-- `B` residual at a square-root representative `x`. -/
noncomputable def fiberB (q1 : Polynomial F) (r : F → F) (x : F) : F :=
  q1.eval (x ^ 2) - pairOdd r x

lemma fiberA_neg (q0 : Polynomial F) (r : F → F) (x : F) :
    fiberA q0 r (-x) = fiberA q0 r x := by
  simp [fiberA, pairEven_neg, sq]

lemma fiberB_neg (q1 : Polynomial F) (r : F → F) (x : F)
    (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    fiberB q1 r (-x) = fiberB q1 r x := by
  simp [fiberB, pairOdd_neg r x hx h2, sq]

lemma evalRung_sub_pair (q0 q1 : Polynomial F) (r : F → F) (x : F)
    (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    evalRung q0 q1 x - r x = fiberA q0 r x + x * fiberB q1 r x := by
  rw [pairSplit_recon r x hx h2]
  simp only [evalRung, fiberA, fiberB]
  ring

lemma evalRung_sub_pair_neg (q0 q1 : Polynomial F) (r : F → F) (x : F)
    (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    evalRung q0 q1 (-x) - r (-x) =
      fiberA q0 r x + (-x) * fiberB q1 r x := by
  have := evalRung_sub_pair q0 q1 r (-x) (neg_ne_zero.mpr hx) h2
  rwa [fiberA_neg, fiberB_neg q1 r x hx h2] at this

/-! ### Domain helpers -/

lemma EnergyDomain.two_ne_zero {G : Finset F} (hG : EnergyDomain G) :
    (2 : F) ≠ 0 := by
  intro h2
  have : (1 : F) = -1 := by linear_combination h2
  exact hG.one_ne_neg_one this

lemma EnergyDomain.ne_neg {G : Finset F} (hG : EnergyDomain G) {x : F}
    (hx : x ∈ G) : x ≠ -x := by
  intro h
  have h2x : (2 : F) * x = 0 := by linear_combination h
  have hx0 := hG.ne_zero hx
  have h2 : (2 : F) = 0 := (mul_eq_zero.mp h2x).resolve_right hx0
  exact hG.two_ne_zero h2

/-! ### Squared domain and chosen square roots -/

/-- Image of `G` under squaring — the half-level domain `μ_{n/2}`. -/
def squareDomain (G : Finset F) : Finset F :=
  G.image fun x => x ^ 2

/-- A chosen square root of `y ∈ squareDomain G` lying in `G`. -/
noncomputable def someSqrt (G : Finset F) (y : F) (hy : y ∈ squareDomain G) : F :=
  Classical.choose (mem_image.mp hy)

lemma someSqrt_mem (G : Finset F) (y : F) (hy : y ∈ squareDomain G) :
    someSqrt G y hy ∈ G :=
  (Classical.choose_spec (mem_image.mp hy)).1

lemma someSqrt_sq (G : Finset F) (y : F) (hy : y ∈ squareDomain G) :
    (someSqrt G y hy) ^ 2 = y :=
  (Classical.choose_spec (mem_image.mp hy)).2

lemma someSqrt_ne_zero {G : Finset F} (hG : EnergyDomain G)
    (y : F) (hy : y ∈ squareDomain G) :
    someSqrt G y hy ≠ 0 :=
  hG.ne_zero (someSqrt_mem G y hy)

/-- Preimage of `x²` under squaring inside `G` is exactly `{x, −x}`. -/
lemma sq_preimage_eq {G : Finset F} (hG : EnergyDomain G) {x : F}
    (hx : x ∈ G) :
    G.filter (fun z => z ^ 2 = x ^ 2) = {x, -x} := by
  ext z
  simp only [mem_filter, mem_insert, mem_singleton]
  constructor
  · intro ⟨hzG, hsq⟩
    have : (z - x) * (z + x) = 0 := by
      have : z ^ 2 - x ^ 2 = 0 := by rw [hsq, sub_self]
      convert this using 1; ring
    rcases mul_eq_zero.mp this with h | h
    · exact Or.inl (eq_of_sub_eq_zero h)
    · exact Or.inr (eq_neg_of_add_eq_zero_left h)
  · intro h
    rcases h with rfl | rfl
    · exact ⟨hx, rfl⟩
    · exact ⟨hG.neg_mem hx, by simp [sq]⟩

lemma mem_sq_preimage_eq_or_neg {G : Finset F} (hG : EnergyDomain G)
    {x z : F} (hx : x ∈ G) (hz : z ∈ G) (hsq : z ^ 2 = x ^ 2) :
    z = x ∨ z = -x := by
  have : z ∈ G.filter (fun w => w ^ 2 = x ^ 2) := mem_filter.mpr ⟨hz, hsq⟩
  simpa [sq_preimage_eq hG hx] using this

/-! ### Per-fiber agreement count (trichotomy) -/

/-- Agreements of `evalRung q0 q1` with `r` on the fiber `{x, -x}`. -/
noncomputable def fiberAgr (q0 q1 : Polynomial F) (r : F → F) (x : F) : ℕ :=
  (if evalRung q0 q1 x = r x then 1 else 0) +
    (if evalRung q0 q1 (-x) = r (-x) then 1 else 0)

/-- **Fiber trichotomy.** -/
theorem fiberAgr_trichotomy (q0 q1 : Polynomial F) (r : F → F) (x : F)
    (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    fiberAgr q0 q1 r x =
      (if fiberA q0 r x = 0 ∧ fiberB q1 r x = 0 then 2
        else if fiberA q0 r x ^ 2 = (x ^ 2) * fiberB q1 r x ^ 2 then 1
        else 0) := by
  set A := fiberA q0 r x with hAdef
  set B := fiberB q1 r x with hBdef
  have eqx : (evalRung q0 q1 x = r x) ↔ (A + x * B = 0) := by
    rw [← sub_eq_zero, evalRung_sub_pair q0 q1 r x hx h2, hAdef, hBdef]
  have eqnx : (evalRung q0 q1 (-x) = r (-x)) ↔ (A + (-x) * B = 0) := by
    rw [← sub_eq_zero, evalRung_sub_pair_neg q0 q1 r x hx h2, hAdef, hBdef]
  unfold fiberAgr
  simp only [eqx, eqnx]
  by_cases hAB : A = 0 ∧ B = 0
  · obtain ⟨hA0, hB0⟩ := hAB
    simp [hA0, hB0]
  · rw [if_neg hAB]
    by_cases hN : A ^ 2 = (x ^ 2) * B ^ 2
    · rw [if_pos hN]
      have hBne : B ≠ 0 := by
        intro hB0
        apply hAB
        refine ⟨?_, hB0⟩
        have hA2 : A ^ 2 = 0 := by simpa [hB0] using hN
        exact pow_eq_zero_iff (by norm_num) |>.mp hA2
      have hxB : x * B ≠ 0 := mul_ne_zero hx hBne
      have hsq : A ^ 2 = (x * B) ^ 2 := by rw [hN]; ring
      rcases (sq_eq_sq_iff_eq_or_eq_neg).mp hsq with hRoot | hRoot
      · have hc1 : A + x * B ≠ 0 := by
          rw [hRoot, ← two_mul]; exact mul_ne_zero h2 hxB
        have hc2 : A + (-x) * B = 0 := by rw [hRoot]; ring
        rw [if_neg hc1, if_pos hc2]
      · have hc1 : A + x * B = 0 := by rw [hRoot]; ring
        have hc2 : A + (-x) * B ≠ 0 := by
          have hrw : A + (-x) * B = -((2 : F) * (x * B)) := by rw [hRoot]; ring
          rw [hrw]; exact neg_ne_zero.mpr (mul_ne_zero h2 hxB)
        rw [if_pos hc1, if_neg hc2]
    · rw [if_neg hN]
      have hc1 : A + x * B ≠ 0 := by
        intro h; apply hN
        have hA : A = -(x * B) := by linear_combination h
        rw [hA]; ring
      have hc2 : A + (-x) * B ≠ 0 := by
        intro h; apply hN
        have hA : A = x * B := by linear_combination h
        rw [hA]; ring
      rw [if_neg hc1, if_neg hc2]

lemma fiberAgr_eq_rungParts (q0 q1 : Polynomial F) (r : F → F) (x : F)
    (hx : x ≠ 0) (h2 : (2 : F) ≠ 0) :
    fiberAgr q0 q1 r x =
      (if fiberA q0 r x = 0 ∧ fiberB q1 r x = 0 then 2 else 0) +
        (if fiberA q0 r x ^ 2 = (x ^ 2) * fiberB q1 r x ^ 2 ∧
            ¬(fiberA q0 r x = 0 ∧ fiberB q1 r x = 0) then 1 else 0) := by
  rw [fiberAgr_trichotomy q0 q1 r x hx h2]
  split_ifs <;> simp_all

/-! ### Square-domain censuses -/

/-- Indicator: joint vanishing at the chosen square root of `y`. -/
noncomputable def jointInd (G : Finset F) (q0 q1 : Polynomial F) (r : F → F)
    (y : F) : ℕ :=
  if hy : y ∈ squareDomain G then
    if fiberA q0 r (someSqrt G y hy) = 0 ∧
        fiberB q1 r (someSqrt G y hy) = 0 then 1 else 0
  else 0

/-- Indicator: proper norm-form at the chosen square root of `y`. -/
noncomputable def sectorInd (G : Finset F) (q0 q1 : Polynomial F) (r : F → F)
    (y : F) : ℕ :=
  if hy : y ∈ squareDomain G then
    if fiberA q0 r (someSqrt G y hy) ^ 2 = y * fiberB q1 r (someSqrt G y hy) ^ 2 ∧
        ¬(fiberA q0 r (someSqrt G y hy) = 0 ∧
          fiberB q1 r (someSqrt G y hy) = 0) then 1 else 0
  else 0

/-- Joint vanishing census `agr⁽²⁾`. -/
noncomputable def agr2 (G : Finset F) (q0 q1 : Polynomial F) (r : F → F) : ℕ :=
  ∑ y ∈ squareDomain G, jointInd G q0 q1 r y

/-- Norm-form sector census `S`. -/
noncomputable def sectorS (G : Finset F) (q0 q1 : Polynomial F) (r : F → F) : ℕ :=
  ∑ y ∈ squareDomain G, sectorInd G q0 q1 r y

lemma jointInd_of_mem {G : Finset F} {q0 q1 : Polynomial F} {r : F → F} {y : F}
    (hy : y ∈ squareDomain G) :
    jointInd G q0 q1 r y =
      if fiberA q0 r (someSqrt G y hy) = 0 ∧
          fiberB q1 r (someSqrt G y hy) = 0 then 1 else 0 := by
  simp [jointInd, hy]

lemma sectorInd_of_mem {G : Finset F} {q0 q1 : Polynomial F} {r : F → F} {y : F}
    (hy : y ∈ squareDomain G) :
    sectorInd G q0 q1 r y =
      if fiberA q0 r (someSqrt G y hy) ^ 2 = y * fiberB q1 r (someSqrt G y hy) ^ 2 ∧
          ¬(fiberA q0 r (someSqrt G y hy) = 0 ∧
            fiberB q1 r (someSqrt G y hy) = 0) then 1 else 0 := by
  simp [sectorInd, hy]

/-! ### Main identity -/

lemma agr_eq_sum_fiberAgr {G : Finset F} (hG : EnergyDomain G)
    (q0 q1 : Polynomial F) (r : F → F) :
    agr G (evalRung q0 q1) r =
      ∑ y ∈ (squareDomain G).attach,
        fiberAgr q0 q1 r (someSqrt G y.1 y.2) := by
  classical
  unfold agr
  rw [card_eq_sum_card_fiberwise
      (f := fun x : F => x ^ 2) (t := squareDomain G)
      (fun x hx => mem_image.mpr ⟨x, (mem_filter.mp hx).1, rfl⟩)]
  rw [← Finset.sum_attach (squareDomain G)
      (fun y => ((G.filter (fun x => evalRung q0 q1 x = r x)).filter
        (fun a => a ^ 2 = y)).card)]
  refine sum_congr rfl fun y _ => ?_
  rw [filter_filter]
  set x := someSqrt G y.1 y.2 with hxdef
  have hxG : x ∈ G := someSqrt_mem G y.1 y.2
  have hx2 : x ^ 2 = y.1 := someSqrt_sq G y.1 y.2
  have hEq :
      G.filter (fun z => (evalRung q0 q1 z = r z) ∧ z ^ 2 = y.1) =
        ({x, -x} : Finset F).filter (fun z => evalRung q0 q1 z = r z) := by
    ext z
    simp only [mem_filter, mem_insert, mem_singleton]
    constructor
    · rintro ⟨hzG, hag, hsq⟩
      exact ⟨mem_sq_preimage_eq_or_neg hG hxG hzG (hsq.trans hx2.symm), hag⟩
    · rintro ⟨hz, hag⟩
      rcases hz with rfl | rfl
      · exact ⟨hxG, hag, hx2⟩
      · exact ⟨hG.neg_mem hxG, hag, by rw [neg_sq]; exact hx2⟩
  rw [hEq]
  simp only [fiberAgr]
  by_cases h1 : evalRung q0 q1 x = r x <;>
    by_cases h2' : evalRung q0 q1 (-x) = r (-x) <;>
    simp [h1, h2', hG.ne_neg hxG, filter_insert, filter_singleton]

lemma fiberAgr_eq_inds {G : Finset F} (hG : EnergyDomain G)
    (q0 q1 : Polynomial F) (r : F → F) {y : F} (hy : y ∈ squareDomain G) :
    fiberAgr q0 q1 r (someSqrt G y hy) =
      2 * jointInd G q0 q1 r y + sectorInd G q0 q1 r y := by
  have h2 := hG.two_ne_zero
  set x := someSqrt G y hy with hxdef
  have hx0 := someSqrt_ne_zero hG y hy
  have hx2 : x ^ 2 = y := someSqrt_sq G y hy
  rw [fiberAgr_eq_rungParts q0 q1 r x hx0 h2, jointInd_of_mem hy,
    sectorInd_of_mem hy, hx2]
  split_ifs <;> simp

/-- **Rung agreement identity** (`notes/rung_theorem.md`).
For every word `r` and every coefficient split `(q₀, q₁)`,
`agr(evalRung q₀ q₁, r) = 2·agr⁽²⁾ + S`. -/
theorem rung_agr {G : Finset F} (hG : EnergyDomain G)
    (q0 q1 : Polynomial F) (r : F → F) :
    agr G (evalRung q0 q1) r =
      2 * agr2 G q0 q1 r + sectorS G q0 q1 r := by
  classical
  rw [agr_eq_sum_fiberAgr hG q0 q1 r]
  simp_rw [fiberAgr_eq_inds hG]
  rw [Finset.sum_attach (squareDomain G)
      (fun y => 2 * jointInd G q0 q1 r y + sectorInd G q0 q1 r y)]
  unfold agr2 sectorS
  rw [sum_add_distrib, Finset.mul_sum]

/-! ### Even-word specialization -/

/-- A word is even when it is constant on antipodal pairs. -/
def IsEvenWord (G : Finset F) (r : F → F) : Prop :=
  ∀ x ∈ G, r (-x) = r x

lemma pairOdd_eq_zero_of_even {G : Finset F} (hG : EnergyDomain G)
    {r : F → F} (he : IsEvenWord G r) {x : F} (hx : x ∈ G) :
    pairOdd r x = 0 := by
  have hx0 := hG.ne_zero hx
  have h2 := hG.two_ne_zero
  have h2x : (2 : F) * x ≠ 0 := mul_ne_zero h2 hx0
  unfold pairOdd
  rw [he x hx]
  field_simp [h2x]
  ring

lemma pairEven_of_even {G : Finset F} (hG : EnergyDomain G)
    {r : F → F} (he : IsEvenWord G r) {x : F} (hx : x ∈ G) :
    pairEven r x = r x := by
  have h2 := hG.two_ne_zero
  unfold pairEven
  rw [he x hx]
  field_simp [h2]
  ring

/-- Even-word, even-sector form matching Corollary 1 of `rung_theorem.md`:
`agr_G(q₀(x²), r) = 2 · agr_{G²}(q₀, rₑ)`.  The `S`-sector vanishes for an
even word in the even sector (`q₁ = 0`), so agreements are exactly twice the
half-domain agreements of `q₀` against the even part `rₑ = pairEven r`. -/
theorem rung_agr_evenWord_evenSector {G : Finset F} (hG : EnergyDomain G)
    (q0 : Polynomial F) {r : F → F} (he : IsEvenWord G r) :
    agr G (fun x => q0.eval (x ^ 2)) r =
      2 * ∑ y ∈ (squareDomain G).attach,
        (if q0.eval y.1 = pairEven r (someSqrt G y.1 y.2) then 1 else 0) := by
  classical
  have heval : evalRung q0 0 = fun x => q0.eval (x ^ 2) := by
    funext x; simp [evalRung]
  have hmain := rung_agr hG q0 0 r
  rw [heval] at hmain
  have hS : sectorS G q0 0 r = 0 := by
    unfold sectorS
    refine sum_eq_zero fun y hy => ?_
    rw [sectorInd_of_mem hy]
    have hPodd : pairOdd r (someSqrt G y hy) = 0 :=
      pairOdd_eq_zero_of_even hG he (someSqrt_mem G y hy)
    have hB0 : fiberB (0 : Polynomial F) r (someSqrt G y hy) = 0 := by
      simp [fiberB, hPodd]
    rw [if_neg]
    rintro ⟨hsq, hne⟩
    apply hne
    refine ⟨?_, hB0⟩
    have hA2 : fiberA q0 r (someSqrt G y hy) ^ 2 = 0 := by rw [hsq, hB0]; ring
    exact pow_eq_zero_iff (by norm_num) |>.mp hA2
  have hagr2 : agr2 G q0 0 r =
      ∑ y ∈ (squareDomain G).attach,
        (if q0.eval y.1 = pairEven r (someSqrt G y.1 y.2) then 1 else 0) := by
    unfold agr2
    rw [← Finset.sum_attach (squareDomain G) (fun y => jointInd G q0 0 r y)]
    refine sum_congr rfl fun y _ => ?_
    rw [jointInd_of_mem y.2]
    have hx2 : (someSqrt G y.1 y.2) ^ 2 = y.1 := someSqrt_sq G y.1 y.2
    have hPodd : pairOdd r (someSqrt G y.1 y.2) = 0 :=
      pairOdd_eq_zero_of_even hG he (someSqrt_mem G y.1 y.2)
    have hB0 : fiberB (0 : Polynomial F) r (someSqrt G y.1 y.2) = 0 := by
      simp [fiberB, hPodd]
    have hA : (fiberA q0 r (someSqrt G y.1 y.2) = 0) ↔
        (q0.eval y.1 = pairEven r (someSqrt G y.1 y.2)) := by
      simp only [fiberA, hx2, sub_eq_zero]
    by_cases hc : q0.eval y.1 = pairEven r (someSqrt G y.1 y.2)
    · rw [if_pos hc, if_pos ⟨hA.mpr hc, hB0⟩]
    · rw [if_neg hc, if_neg (fun h => hc (hA.mp h.1))]
  rw [hmain, hS, hagr2, add_zero]

end Proxigap
