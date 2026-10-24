/-
# TerminalLean.Chain.Shrink — one witness size suffices

**What this file says, in plain mathematics.**  For a Reed–Solomon code with
injective evaluation points and an agreement threshold `s ≥ k + 1`, a witness
set of a line that is larger than `s` contains a witness set one point smaller
that names the same challenge (`witnessSet_shrink`).  Iterating, every bad
challenge is named by a witness set of size *exactly* `s`
(`exists_witness_card_eq`), so the bad set of a line is the image of the
certificate map on the witness sets of size exactly `s`
(`mcaBadSet_eq_image_card_eq`).  Together with `Chain/Bridge`'s
`mcaBadSet_eq_image` this removes any sum over agreement sizes from the
per-line count.

**Mechanism.**  If every one-point deletion of `S` were a joint agreement set,
the interpolating polynomials of two different deletions would agree on
`|S| − 2 ≥ k` points, hence coincide, and each word of the pair would agree
with one codeword on all of `S` (`agreesOn_of_forall_erase`) — contradicting
that `S` is a witness.

Source: `notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §6, Lemma 3.
-/
import TerminalLean.Chain.Bridge
import TerminalLean.RS
import Mathlib.LinearAlgebra.Lagrange

namespace TerminalLean.Chain

open Finset Polynomial

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Fintype ι] [Fintype F] in
/-- **Agreement survives one-point deletions.**  If a word agrees with the
Reed–Solomon code on every one-point deletion of `S`, and `|S| ≥ k + 2`, it
agrees with one codeword on all of `S`. -/
theorem agreesOn_of_forall_erase {v : ι → F} (hv : Function.Injective v) {k : ℕ}
    {S : Finset ι} (hS : k + 2 ≤ S.card) {f : ι → F}
    (h : ∀ a ∈ S, AgreesOn (RS v k : Set (ι → F)) (S.erase a) f) :
    AgreesOn (RS v k : Set (ι → F)) S f := by
  obtain ⟨a, ha, b, hb, hab⟩ : ∃ a ∈ S, ∃ b ∈ S, a ≠ b :=
    Finset.one_lt_card.mp (by omega)
  obtain ⟨ca, hca, hfa⟩ := h a ha
  obtain ⟨cb, hcb, hfb⟩ := h b hb
  obtain ⟨qa, hqa, hca'⟩ := mem_RS_iff.mp (SetLike.mem_coe.mp hca)
  obtain ⟨qb, hqb, hcb'⟩ := mem_RS_iff.mp (SetLike.mem_coe.mp hcb)
  -- the points common to both deletions
  set T := (S.erase a).erase b with hT
  have hbSa : b ∈ S.erase a := Finset.mem_erase.mpr ⟨fun h => hab h.symm, hb⟩
  have hTcard : k ≤ T.card := by
    have h1 : (S.erase a).card = S.card - 1 := Finset.card_erase_of_mem ha
    have h2 : T.card = (S.erase a).card - 1 := Finset.card_erase_of_mem hbSa
    omega
  -- the two interpolants coincide: they agree on `|T| ≥ k` distinct points
  have hq : qa = qb := by
    apply Polynomial.eq_of_degree_sub_lt_of_eval_finset_eq (s := T.image v)
    · rw [Finset.card_image_of_injective _ hv]
      calc (qa - qb).degree ≤ max qa.degree qb.degree := Polynomial.degree_sub_le _ _
        _ < (k : WithBot ℕ) := max_lt hqa hqb
        _ ≤ (T.card : WithBot ℕ) := by exact_mod_cast hTcard
    · intro x hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      have hi1 := Finset.mem_erase.mp hi
      have hiSa : i ∈ S.erase a := hi1.2
      have hi2 := Finset.mem_erase.mp hiSa
      have hiSb : i ∈ S.erase b := Finset.mem_erase.mpr ⟨hi1.1, hi2.2⟩
      rw [← hca' i, ← hcb' i]
      exact (hfa i hiSa).symm.trans (hfb i hiSb)
  -- so `ca` agrees with `f` on `S ∖ {a}` and, through `cb = ca`, at `a`
  refine ⟨ca, hca, fun i hi => ?_⟩
  by_cases hia : i = a
  · have hiSb : i ∈ S.erase b := Finset.mem_erase.mpr ⟨by rw [hia]; exact hab, hi⟩
    rw [hfb i hiSb, hcb' i, ← hq, ← hca' i]
  · exact hfa i (Finset.mem_erase.mpr ⟨hia, hi⟩)

omit [Fintype ι] in
/-- **One point can be removed.**  A witness set larger than the threshold
`s ≥ k + 1` contains a witness set one point smaller naming the same
challenge. -/
theorem witnessSet_shrink {v : ι → F} (hv : Function.Injective v) {k s : ℕ}
    (hks : k + 1 ≤ s) {f₁ f₂ : ι → F} {S : Finset ι}
    (hW : WitnessSet (RS v k) s f₁ f₂ S) (hlt : s < S.card) :
    ∃ a ∈ S, WitnessSet (RS v k) s f₁ f₂ (S.erase a) ∧
      cert (RS v k) f₁ f₂ (S.erase a) = cert (RS v k) f₁ f₂ S := by
  obtain ⟨hcard, ⟨γ, hγ⟩, hpair⟩ := hW
  have hW0 : WitnessSet (RS v k) s f₁ f₂ S := ⟨hcard, ⟨γ, hγ⟩, hpair⟩
  -- some one-point deletion is not a pair agreement set
  have hex : ∃ a ∈ S, ¬ PairAgreesOn (RS v k : Set (ι → F)) (S.erase a) f₁ f₂ := by
    by_contra hno
    push Not at hno
    exact hpair ⟨agreesOn_of_forall_erase hv (by omega) fun a ha => (hno a ha).1,
      agreesOn_of_forall_erase hv (by omega) fun a ha => (hno a ha).2⟩
  obtain ⟨a, ha, hna⟩ := hex
  have hγa : AgreesOn (RS v k : Set (ι → F)) (S.erase a) (f₁ + γ • f₂) := by
    obtain ⟨c, hc, hfc⟩ := hγ
    exact ⟨c, hc, fun i hi => hfc i (Finset.mem_of_mem_erase hi)⟩
  have hWa : WitnessSet (RS v k) s f₁ f₂ (S.erase a) :=
    ⟨by rw [Finset.card_erase_of_mem ha]; omega, ⟨γ, hγa⟩, hna⟩
  exact ⟨a, ha, hWa, (cert_eq hWa hγa).trans (cert_eq hW0 hγ).symm⟩

omit [Fintype ι] in
/-- **A witness of the exact size.**  Every witness set contains a witness set
of size exactly `s` naming the same challenge (induction on `|S| − s`). -/
theorem exists_witness_card_eq {v : ι → F} (hv : Function.Injective v) {k s : ℕ}
    (hks : k + 1 ≤ s) {f₁ f₂ : ι → F} :
    ∀ (d : ℕ) {S : Finset ι}, S.card = s + d → WitnessSet (RS v k) s f₁ f₂ S →
      ∃ S' : Finset ι, WitnessSet (RS v k) s f₁ f₂ S' ∧ S'.card = s ∧
        cert (RS v k) f₁ f₂ S' = cert (RS v k) f₁ f₂ S := by
  intro d
  induction d with
  | zero => intro S hS hW; exact ⟨S, hW, by omega, rfl⟩
  | succ d ih =>
    intro S hS hW
    obtain ⟨a, ha, hWa, hca⟩ := witnessSet_shrink hv hks hW (by omega)
    obtain ⟨S', h1, h2, h3⟩ := ih (by rw [Finset.card_erase_of_mem ha]; omega) hWa
    exact ⟨S', h1, h2, h3.trans hca⟩

omit [Fintype ι] in
/-- **The bad set from witnesses of one size.**  For a Reed–Solomon code with
injective evaluation points and threshold `s ≥ k + 1`, the bad set of every line
is the image of the certificate map on the witness sets of size exactly `s`. -/
theorem mcaBadSet_eq_image_card_eq {v : ι → F} (hv : Function.Injective v) {k s : ℕ}
    (hks : k + 1 ≤ s) (f₁ f₂ : ι → F) :
    mcaBadSet (RS v k : Set (ι → F)) s f₁ f₂ =
      cert (RS v k) f₁ f₂ '' {S | WitnessSet (RS v k) s f₁ f₂ S ∧ S.card = s} := by
  rw [mcaBadSet_eq_image]
  apply Set.Subset.antisymm
  · rintro γ ⟨S, hW, rfl⟩
    obtain ⟨S', hW', hcard, hc⟩ :=
      exists_witness_card_eq hv hks (S.card - s) (by have := hW.1; omega) hW
    exact ⟨S', ⟨hW', hcard⟩, hc⟩
  · rintro γ ⟨S, ⟨hW, -⟩, rfl⟩
    exact ⟨S, hW, rfl⟩

end TerminalLean.Chain
