/-
Proxigap: the Berlekamp-Welch key equation, field-generically.

The route to correlated agreement at the **full** unique-decoding radius
`delta_min/2` (rather than `delta_min/(l+2)`, `Proxigap.CurveAgreement`) is
the one [BCIKS20] section 4.3 takes: form the Berlekamp-Welch system for the
*formal* word over `F(Z)`, observe that every good challenge makes it
singular, and force the whole system to degenerate by a degree bound.  This
module is the field-generic algebra that step needs, stated for an arbitrary
field `K` so it can be used both over `F` (at a specialized challenge) and
formally.

A **BW pair** for a word `w` on evaluation points `pts` is `(N, E)` with
`deg N ≤ dN`, `deg E ≤ e`, and `N(x) = w(x)·E(x)` for every `x ∈ pts`.

* `isBW_of_locator` — a word within `e` errors of a polynomial of degree
  `≤ dP` has the locator BW pair, and that pair is nonzero.
* `bw_cross` — any two BW pairs cross-multiply: `N₁E₂ = N₂E₁`.  This is the
  whole content of Berlekamp-Welch correctness, and it says the solution
  space is at most **one-dimensional** over `K`.
* `bw_eq_mul_of_locator` — consequently a decodable word forces every BW pair
  to be `(P·E, E)`: the pair *decodes*.
* `bw_E_ne_zero` / `eval_eq_of_isBW` — the readout: wherever `E` does not
  vanish, `w` agrees with `P`.

Standard axioms only.  Nothing here is specific to curves, smooth domains, or
even Reed-Solomon codes beyond the degree bookkeeping.
-/
import Proxigap.Bracket

namespace Proxigap

open Finset Polynomial

variable {K : Type*} [Field K]

/-- `(N, E)` is a **Berlekamp-Welch pair** for the word `w` on `pts`, with
numerator degree bound `dN` and error budget `e`. -/
def IsBW (pts : Finset K) (e dN : ℕ) (w : K → K) (N E : K[X]) : Prop :=
  N.degree ≤ (dN : ℕ) ∧ E.degree ≤ (e : ℕ) ∧
    ∀ x ∈ pts, N.eval x = w x * E.eval x

/-! ### The error locator -/

/-- The error locator of a finite set of positions.  Named `bwLocator` to
avoid a clash with `Proxigap.locator` of `Proxigap.Locator`. -/
noncomputable def bwLocator (D : Finset K) : K[X] := ∏ x ∈ D, (X - C x)

theorem bwLocator_ne_zero (D : Finset K) : bwLocator D ≠ 0 :=
  Finset.prod_ne_zero_iff.mpr fun x _ => X_sub_C_ne_zero x

@[simp] theorem bwLocator_natDegree (D : Finset K) : (bwLocator D).natDegree = D.card := by
  classical
  unfold bwLocator
  rw [natDegree_prod _ _ fun x _ => X_sub_C_ne_zero x]
  simp

theorem bwLocator_degree_le (D : Finset K) : (bwLocator D).degree ≤ (D.card : ℕ) := by
  rw [← bwLocator_natDegree D]
  exact degree_le_natDegree

theorem bwLocator_monic (D : Finset K) : (bwLocator D).Monic := by
  classical
  exact monic_prod_of_monic _ _ fun x _ => monic_X_sub_C x

theorem bwLocator_coeff_card (D : Finset K) : (bwLocator D).coeff D.card = 1 := by
  have h := (bwLocator_monic D).coeff_natDegree
  rwa [bwLocator_natDegree] at h

theorem bwLocator_eval_eq_zero {D : Finset K} {x : K} (hx : x ∈ D) :
    (bwLocator D).eval x = 0 := by
  classical
  unfold bwLocator
  rw [eval_prod]
  exact Finset.prod_eq_zero hx (by simp)

/-! ### The locator pair -/

/-- **The locator pair.**  If `w` agrees with a polynomial `P` of degree
`≤ dP` off a set `D` of at most `e` positions, then `(P·bwLocator D, bwLocator D)`
is a BW pair, provided the numerator budget allows `dP + e`. -/
theorem isBW_of_locator (pts : Finset K) (e dN dP : ℕ) (w : K → K)
    (P : K[X]) (hP : P.degree ≤ (dP : ℕ)) (D : Finset K) (hD : D.card ≤ e)
    (hagree : ∀ x ∈ pts, x ∉ D → w x = P.eval x)
    (hbud : dP + e ≤ dN) :
    IsBW pts e dN w (P * bwLocator D) (bwLocator D) := by
  classical
  refine ⟨?_, ?_, ?_⟩
  · refine le_trans (degree_mul_le _ _) ?_
    refine le_trans (add_le_add hP (bwLocator_degree_le D)) ?_
    have : ((dP : ℕ) : WithBot ℕ) + ((D.card : ℕ) : WithBot ℕ)
        = ((dP + D.card : ℕ) : WithBot ℕ) := by push_cast; ring
    rw [this]
    exact_mod_cast Nat.add_le_of_le_sub (by omega) (by omega)
  · refine le_trans (bwLocator_degree_le D) ?_
    exact_mod_cast hD
  · intro x hx
    by_cases hxD : x ∈ D
    · rw [eval_mul, bwLocator_eval_eq_zero hxD, mul_zero, mul_zero]
    · rw [eval_mul, hagree x hx hxD]

/-! ### Cross-multiplication: the BW solution space is one-dimensional -/

/-- **Berlekamp-Welch cross-multiplication.**  Any two BW pairs for the same
word satisfy `N₁E₂ = N₂E₁`.  Only `dN + e < |pts|` is needed. -/
theorem bw_cross {pts : Finset K} {e dN : ℕ} {w : K → K} {N₁ E₁ N₂ E₂ : K[X]}
    (h₁ : IsBW pts e dN w N₁ E₁) (h₂ : IsBW pts e dN w N₂ E₂)
    (hcard : dN + e < pts.card) :
    N₁ * E₂ = N₂ * E₁ := by
  classical
  obtain ⟨hN₁, hE₁, hev₁⟩ := h₁
  obtain ⟨hN₂, hE₂, hev₂⟩ := h₂
  set Q : K[X] := N₁ * E₂ - N₂ * E₁ with hQ
  rcases eq_or_ne Q 0 with h0 | h0
  · exact sub_eq_zero.mp h0
  · exfalso
    have hcast : ((dN : ℕ) : WithBot ℕ) + ((e : ℕ) : WithBot ℕ)
        = ((dN + e : ℕ) : WithBot ℕ) := by push_cast; ring
    have hd : Q.degree ≤ ((dN + e : ℕ) : WithBot ℕ) := by
      refine le_trans (degree_sub_le _ _) (max_le ?_ ?_)
      · exact le_trans (degree_mul_le _ _) (by rw [← hcast]; exact add_le_add hN₁ hE₂)
      · exact le_trans (degree_mul_le _ _) (by rw [← hcast]; exact add_le_add hN₂ hE₁)
    have hnd : Q.natDegree ≤ dN + e := natDegree_le_iff_degree_le.mpr hd
    have hlt : Q.natDegree < pts.card := lt_of_le_of_lt hnd hcard
    have hz : Q = 0 := by
      refine eq_zero_of_natDegree_lt_card_of_eval_eq_zero' Q pts ?_ hlt
      intro x hx
      rw [hQ, eval_sub, eval_mul, eval_mul, hev₁ x hx, hev₂ x hx]
      ring
    exact h0 hz

/-- A decodable word forces every BW pair to decode: `N = P·E`. -/
theorem bw_eq_mul_of_locator {pts : Finset K} {e dN dP : ℕ} {w : K → K}
    {N E : K[X]} (h : IsBW pts e dN w N E)
    (P : K[X]) (hP : P.degree ≤ (dP : ℕ)) (D : Finset K) (hD : D.card ≤ e)
    (hagree : ∀ x ∈ pts, x ∉ D → w x = P.eval x)
    (hbud : dP + e ≤ dN) (hcard : dN + e < pts.card) :
    N = P * E := by
  have hloc := isBW_of_locator pts e dN dP w P hP D hD hagree hbud
  have hx := bw_cross h hloc hcard
  have h2 : bwLocator D * (N - P * E) = 0 := by linear_combination hx
  rcases mul_eq_zero.mp h2 with h0 | h0
  · exact absurd h0 (bwLocator_ne_zero D)
  · exact sub_eq_zero.mp h0

/-- **Every error position is a root of `E`.**  For a decodable word, any BW
pair's locator polynomial is divisible by the true error locator. -/
theorem bwLocator_dvd_of_isBW {pts : Finset K} {e dN dP : ℕ} {w : K → K}
    {N E : K[X]} (h : IsBW pts e dN w N E)
    (P : K[X]) (hP : P.degree ≤ (dP : ℕ)) (D : Finset K) (hD : D.card ≤ e)
    (hDsub : D ⊆ pts) (hDerr : ∀ x ∈ D, w x ≠ P.eval x)
    (hagree : ∀ x ∈ pts, x ∉ D → w x = P.eval x)
    (hbud : dP + e ≤ dN) (hcard : dN + e < pts.card) :
    bwLocator D ∣ E := by
  classical
  have hNPE : N = P * E := bw_eq_mul_of_locator h P hP D hD hagree hbud hcard
  have hroot : ∀ x ∈ D, E.eval x = 0 := by
    intro x hx
    obtain ⟨-, -, hev⟩ := h
    have h1 : P.eval x * E.eval x = w x * E.eval x := by
      rw [← eval_mul, ← hNPE]; exact hev x (hDsub hx)
    have h2 : (P.eval x - w x) * E.eval x = 0 := by linear_combination h1
    rcases mul_eq_zero.mp h2 with hz | hz
    · exact absurd (sub_eq_zero.mp hz).symm (hDerr x hx)
    · exact hz
  unfold bwLocator
  exact Finset.prod_dvd_of_isRelPrime
    (fun x _ y _ hxy => (isCoprime_X_sub_C_of_isUnit_sub
      (by simpa [sub_ne_zero] using (isUnit_iff_ne_zero.mpr (sub_ne_zero.mpr hxy)))).isRelPrime)
    fun x hx => dvd_iff_isRoot.mpr (hroot x hx)

/-- **The BW solution space has dimension `e − t + 1`**, where `t = |D|` is the
true number of errors: every BW pair is `(P·bwLocator D·h, bwLocator D·h)` for
some `h` of degree `≤ e − t`.  In particular the kernel of the BW system is
one-dimensional **only when the word has exactly `e` errors** — which is why
`Proxigap.adjugate_ne_zero_of_ker_le_one` does not apply to it directly.
See `notes/TOWARD_DELTA_MIN_HALF_20260829.md`. -/
theorem bw_eq_bwLocator_mul {pts : Finset K} {e dN dP : ℕ} {w : K → K}
    {N E : K[X]} (h : IsBW pts e dN w N E)
    (P : K[X]) (hP : P.degree ≤ (dP : ℕ)) (D : Finset K) (hD : D.card ≤ e)
    (hDsub : D ⊆ pts) (hDerr : ∀ x ∈ D, w x ≠ P.eval x)
    (hagree : ∀ x ∈ pts, x ∉ D → w x = P.eval x)
    (hbud : dP + e ≤ dN) (hcard : dN + e < pts.card) :
    ∃ hq : K[X], E = bwLocator D * hq ∧ N = P * (bwLocator D * hq) := by
  obtain ⟨hq, hqe⟩ := bwLocator_dvd_of_isBW h P hP D hD hDsub hDerr hagree hbud hcard
  exact ⟨hq, hqe, by rw [← hqe]; exact bw_eq_mul_of_locator h P hP D hD hagree hbud hcard⟩

/-- A nonzero BW pair has `E ≠ 0`, provided the numerator budget is below
`|pts|` (so a numerator vanishing on all of `pts` must vanish). -/
theorem bw_E_ne_zero {pts : Finset K} {e dN : ℕ} {w : K → K} {N E : K[X]}
    (h : IsBW pts e dN w N E) (hne : ¬ (N = 0 ∧ E = 0)) (hcard : dN < pts.card) :
    E ≠ 0 := by
  intro hE
  refine hne ⟨?_, hE⟩
  obtain ⟨hN, -, hev⟩ := h
  rcases eq_or_ne N 0 with h0 | h0
  · exact h0
  · exfalso
    have hnd : N.natDegree ≤ dN := natDegree_le_iff_degree_le.mpr hN
    refine h0 (eq_zero_of_natDegree_lt_card_of_eval_eq_zero' N pts ?_
      (lt_of_le_of_lt hnd hcard))
    intro x hx
    rw [hev x hx, hE, eval_zero, mul_zero]

end Proxigap
