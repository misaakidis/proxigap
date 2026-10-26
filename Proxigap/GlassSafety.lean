/-
Finite certificate interfaces for the glass/packing safety programme.

Companion to notes/RSB_SIMPLE_GLASSES_STARK_20261026.md, section 28.
This file proves the finite counting and budget glue. A useful arithmetic
mass certificate, the constrained-protocol extraction bridge, and causal
composition must be supplied explicitly. It does not instantiate a Parisi
comparison, a deployed STARK, or a prize answer.

Rational majorants allow an eventual analytic certificate to be rounded
upward. No new axioms, sorry, or numerical experiments are used.
-/
import Proxigap.Agreement

namespace Proxigap.GlassSafety

open Finset

/-- A finite upper certificate for an event count. The nontrivial input is
the total mass bound, after proving pointwise domination of the event. -/
structure MassCertificate {Ω : Type*} [Fintype Ω] (event : Ω → Prop) (budget : ℚ) where
  weight : Ω → ℚ
  nonneg : ∀ x, 0 ≤ weight x
  covers : ∀ x, event x → 1 ≤ weight x
  total_le : ∑ x, weight x ≤ budget

namespace MassCertificate

variable {Ω : Type*} [Fintype Ω] {event : Ω → Prop} {budget : ℚ}

/-- Pointwise coverage and a total mass certificate bound the number of
occupied fibers, without multiplying by their witness multiplicity. -/
theorem card_le (cert : MassCertificate event budget) :
    by classical exact ((univ.filter event).card : ℚ) ≤ budget := by
  classical
  calc
    ((univ.filter event).card : ℚ) = ∑ x ∈ univ.filter event, (1 : ℚ) := by simp
    _ ≤ ∑ x ∈ univ.filter event, cert.weight x := by
      exact sum_le_sum fun x hx => cert.covers x (mem_filter.mp hx).2
    _ ≤ ∑ x, cert.weight x := by
      exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun x _ _ => cert.nonneg x)
    _ ≤ budget := cert.total_le

open Classical in
/-- Build the mass certificate from a fractional cover of bad challenges by
anchor incidences. The difficult application-specific inputs are coverage
and the weighted sum of the anchor-fiber sizes. -/
noncomputable def ofCover {Anchor : Type*} [Fintype Anchor]
    (incidence : Anchor → Ω → Prop) (charge : Anchor → ℚ)
    (hnonneg : ∀ a, 0 ≤ charge a)
    (hcover : ∀ x, event x →
      1 ≤ ∑ a, if incidence a x then charge a else 0)
    (hbudget : ∑ a, charge a * ((univ.filter (incidence a)).card : ℚ) ≤ budget) :
    MassCertificate event budget := by
  classical
  refine {
    weight := fun x => ∑ a, if incidence a x then charge a else 0
    nonneg := ?_
    covers := hcover
    total_le := ?_
  }
  · intro x
    exact sum_nonneg fun a _ => by split_ifs <;> simp_all
  · calc
      (∑ x, ∑ a, if incidence a x then charge a else (0 : ℚ)) =
          ∑ a, ∑ x, if incidence a x then charge a else 0 := sum_comm
      _ = ∑ a, charge a * ((univ.filter (incidence a)).card : ℚ) := by
        apply sum_congr rfl
        intro a _
        rw [← sum_filter]
        simp [mul_comm]
      _ ≤ budget := hbudget

end MassCertificate

section CodeInterfaces

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The actual MCA event, including exclusion of jointly explained supports. -/
def BadChallenge (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) (γ : F) : Prop :=
  ∃ S : Finset ι,
    (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
    AgreesOn C S (f₁ + γ • f₂) ∧ ¬ PairAgreesOn C S f₁ f₂

/-- Missing arithmetic input: a finite mass certificate for EVERY line of
this fixed code. There is no average over received words or lines. -/
def MCACertificates (C : Set (ι → F)) (δ B : ℚ) : Prop :=
  ∀ f₁ f₂ : ι → F, Nonempty (MassCertificate (BadChallenge C δ f₁ f₂) B)

omit [DecidableEq ι] [DecidableEq F] in
/-- A uniform occupied-fiber certificate implies the existing MCA predicate. -/
theorem mcaErrorLE_of_certificates {C : Set (ι → F)} {δ B : ℚ}
    (certs : MCACertificates C δ B) :
    MCAErrorLE C δ (B / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂
  obtain ⟨cert⟩ := certs f₁ f₂
  have hcard := cert.card_le
  unfold mcaBadFrac
  exact div_le_div_of_nonneg_right (by simpa [BadChallenge] using hcard) (by positivity)

/-- Certificate interface for list size at every received word, at any
specified interleaving. A tuple of polynomials is counted only once. -/
def ListCertificates (C : Set (ι → F)) (m : ℕ) (δ L : ℚ) : Prop :=
  ∀ y : ι → Fin m → F,
    Nonempty (MassCertificate
      (fun c : ι → Fin m → F => c ∈ interleave C m ∧ relDist y c ≤ δ) L)

omit [Field F] in
/-- The list interface is connected to the repository's actual listSize. -/
theorem listSize_le_of_certificates {C : Set (ι → F)} {m : ℕ} {δ L : ℚ}
    (certs : ListCertificates C m δ L) (y : ι → Fin m → F) :
    (listSize (interleave C m) δ y : ℚ) ≤ L := by
  classical
  obtain ⟨cert⟩ := certs y
  have hcard := cert.card_le
  have heq : listSize (interleave C m) δ y =
      (univ.filter fun c : ι → Fin m → F =>
        c ∈ interleave C m ∧ relDist y c ≤ δ).card := by
    rw [listSize, Set.ncard_eq_toFinset_card']
    congr 1
    ext c
    simp
  rw [heq]
  convert hcard using 1
  congr

/-- Pointwise code parameters. Producing this record with useful small
budgets is an open arithmetic task, not an assumption hidden in a theorem. -/
structure CodeCertificate (C : Set (ι → F)) (δ : ℚ) where
  mcaBudget : ℚ
  listBudget : ℚ
  mca_nonneg : 0 ≤ mcaBudget
  list_nonneg : 0 ≤ listBudget
  mca : MCACertificates C δ mcaBudget
  list : ListCertificates C 2 δ listBudget

namespace CodeCertificate

/-- Combined algebraic budget before query sampling. -/
def algebraic {C : Set (ι → F)} {δ : ℚ} (cert : CodeCertificate C δ) : ℚ :=
  (cert.mcaBudget + cert.listBudget) / (Fintype.card F : ℚ)

theorem mca_bound {C : Set (ι → F)} {δ : ℚ} (cert : CodeCertificate C δ) :
    MCAErrorLE C δ (cert.mcaBudget / (Fintype.card F : ℚ)) :=
  mcaErrorLE_of_certificates cert.mca

theorem list_bound {C : Set (ι → F)} {δ : ℚ} (cert : CodeCertificate C δ)
    (y : ι → Fin 2 → F) :
    (listSize (interleave C 2) δ y : ℚ) ≤ cert.listBudget :=
  listSize_le_of_certificates cert.list y

end CodeCertificate

/-- Obligation for a concrete knowledge-error model. The conclusion must
refer to acceptance AND extraction failure, not arbitrary acceptance.
This structure packages a proof of the bridge; it does not assert one. -/
structure ExtractionBridge (C : Set (ι → F)) (δ : ℚ)
    (knowledgeError : ℕ → ℚ) : Prop where
  bound : ∀ (cert : CodeCertificate C δ) (t : ℕ),
    knowledgeError t ≤ cert.algebraic + (1 - δ)^t

/-- Main one-block scaffold: the arithmetic certificate and the extraction
bridge discharge separate hypotheses. No particular distance is assumed. -/
theorem block_safe_of_certificates {C : Set (ι → F)} {δ : ℚ}
    {knowledgeError : ℕ → ℚ} (bridge : ExtractionBridge C δ knowledgeError)
    (cert : CodeCertificate C δ) (t : ℕ) {εalg εquery ε : ℚ}
    (halg : cert.algebraic ≤ εalg)
    (hquery : (1 - δ)^t ≤ εquery)
    (hbudget : εalg + εquery ≤ ε) :
    knowledgeError t ≤ ε := by
  exact (bridge.bound cert t).trans ((add_le_add halg hquery).trans hbudget)

end CodeInterfaces

section Composition

variable {Round : Type*} [Fintype Round]

/-- A concrete protocol must establish this inequality from its causal
state/extractor proof. Merely instantiating the record is not that proof. -/
structure CausalComposition (total outer : ℚ) (localError : Round → ℚ) : Prop where
  bound : total ≤ outer + ∑ i, localError i

theorem composed_safe {total outer outerBudget ε : ℚ}
    {localError budgets : Round → ℚ}
    (composition : CausalComposition total outer localError)
    (houter : outer ≤ outerBudget)
    (hlocal : ∀ i, localError i ≤ budgets i)
    (hbudget : outerBudget + ∑ i, budgets i ≤ ε) :
    total ≤ ε := by
  exact composition.bound.trans
    ((add_le_add houter (sum_le_sum fun i _ => hlocal i)).trans hbudget)

/-- Cryptographic compilation can have multiplicative or nonlinear losses.
Its actual reduction function and its monotonicity must be proved. -/
theorem compiled_safe {interactive argument ε target : ℚ} (reduction : ℚ → ℚ)
    (hcompile : argument ≤ reduction interactive)
    (hmono : Monotone reduction) (hinteractive : interactive ≤ ε)
    (hbudget : reduction ε ≤ target) :
    argument ≤ target :=
  hcompile.trans ((hmono hinteractive).trans hbudget)

end Composition

end Proxigap.GlassSafety
