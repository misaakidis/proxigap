/-
# TerminalLean.Chain.Bridge — THE_PROOF §2¾: the census **is** the error

**What this file says, in plain mathematics.**  `THE_PROOF.md` §2¾ is the hinge
that licenses everything after it — the reason the document computes a *census*
at all:

> `rank M(S) = 0` ⟺ `L ⊆ W_S` — correlated agreement on `S` (the good event);
> `rank M(S) = 1` (with `λ(f_1) ≠ 0`) ⟺ **exactly one** bad challenge `γ_S`;
> otherwise none.
>
> ### Hence `Bad(L) = image(S ↦ γ_S)` — an equality: the MCA error is exactly the census of certificate values divided by `\|F\|`.
>
> Two lines of rank algebra, no smoothness, no counting, **every pair**.

Here are those two lines, for every pair:

| THE_PROOF | statement | Lean |
|---|---|---|
| §2¾ | the trichotomy at one set: pair agrees / exactly one challenge / none | `set_trichotomy` |
| §2¾ | a witness set names **exactly one** challenge | `existsUnique_cert` |
| **§2¾** | **`Bad(L) = image(S ↦ γ_S)`, for every line** | **`mcaBadSet_eq_image`** |
| §2¾ | hence the error's numerator *is* the certificate census | `mcaBadCount_eq_ncard_image` |

**The mechanism** is the subtraction lemma, once: two distinct members of a line
agreeing on the same set force the *pair* to agree there
(`Basic.pairAgreesOn_of_two_combos`), so off the correlated stratum a set can
certify at most one challenge (`Basic.badGamma_unique`).  Definition 4.3's mutual
clause deletes the correlated sets, which is exactly THE_PROOF's rank-0 case —
so the certificate is a **total function on the rank-1 stratum**, and the bad set
is its image.  No smoothness, no domain, no prime: `C` is any submodule.

**What is *not* here.**  THE_PROOF phrases the trichotomy through the classical
GRS dual `λ_i(f) = Σ_{x∈S}x^i f(x)/V_S'(x)` and reads the certificate as a ratio
of dual coordinates.  That packaging is not formalized; `Chain/Locator`'s A9 is
the same content in locator coordinates (the syndrome is the top `a` coefficients
of `V_T·f̂ mod Z_𝒟`), and `Chain/BinomialLine` computes it for the monomial
family.  What this file adds is the **set-level equality** for arbitrary pairs,
which is what "the census is the error" asserts.

*Related:* `Filtration.certifiedSet_dichotomy` is the same fork seen from the
proximity-gap side (a line's close set is all of `F` or exactly its bad set);
`Chain/Budget.mem_badImage_iff` is this bridge made concrete for the rung-2
binomial line, where the rank-0 stratum is provably empty.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.MCA

namespace TerminalLean.Chain

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ### The trichotomy at one set -/

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **THE_PROOF §2¾'s trichotomy**, at a single set `S`.  Exactly one of three
things happens: the **pair** agrees (rank 0 — correlated agreement, the good
event); or it does not and exactly one challenge is certified (rank 1); or none
is (rank 2).

*Mechanism: the subtraction lemma.  Two certified challenges would put `S` in
the rank-0 stratum.* -/
theorem set_trichotomy (C : Submodule F (ι → F)) (S : Finset ι) (f₁ f₂ : ι → F) :
    PairAgreesOn (C : Set (ι → F)) S f₁ f₂
      ∨ (∃! γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
      ∨ (∀ γ : F, ¬ AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)) := by
  by_cases hpair : PairAgreesOn (C : Set (ι → F)) S f₁ f₂
  · exact Or.inl hpair
  · by_cases hex : ∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)
    · obtain ⟨γ, hγ⟩ := hex
      exact Or.inr (Or.inl ⟨γ, hγ, fun γ' hγ' => badGamma_unique hγ' hγ hpair⟩)
    · refine Or.inr (Or.inr fun γ hγ => hex ⟨γ, hγ⟩)

/-! ### The witness sets and the certificate map -/

/-- **A witness set** — THE_PROOF's rank-1 stratum: a large set at which some
member of the line agrees with the code while the pair does not. -/
def WitnessSet (C : Submodule F (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) (S : Finset ι) : Prop :=
  s ≤ S.card ∧ (∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
    ∧ ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **A witness set names exactly one challenge.**  This is what makes the
certificate a *function* — CHAIN A7, and THE_PROOF's rank-1 clause. -/
theorem existsUnique_cert {C : Submodule F (ι → F)} {s : ℕ} {f₁ f₂ : ι → F} {S : Finset ι}
    (h : WitnessSet C s f₁ f₂ S) :
    ∃! γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂) := by
  obtain ⟨-, ⟨γ, hγ⟩, hpair⟩ := h
  exact ⟨γ, hγ, fun γ' hγ' => badGamma_unique hγ' hγ hpair⟩

open scoped Classical in
/-- **The certificate map** `S ↦ γ_S`, total (junk `0` off the witness sets, as
Lean requires; every statement below fences it to witness sets). -/
noncomputable def cert (C : Submodule F (ι → F)) (f₁ f₂ : ι → F) (S : Finset ι) : F :=
  if h : ∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂) then h.choose else 0

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- On a set that certifies anything, `cert` certifies. -/
theorem cert_spec {C : Submodule F (ι → F)} {f₁ f₂ : ι → F} {S : Finset ι}
    (h : ∃ γ : F, AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)) :
    AgreesOn (C : Set (ι → F)) S (f₁ + cert C f₁ f₂ S • f₂) := by
  classical
  rw [cert, dif_pos h]
  exact h.choose_spec

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- On a witness set `cert` returns *the* certified challenge. -/
theorem cert_eq {C : Submodule F (ι → F)} {s : ℕ} {f₁ f₂ : ι → F} {S : Finset ι} {γ : F}
    (hS : WitnessSet C s f₁ f₂ S) (hγ : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂)) :
    cert C f₁ f₂ S = γ :=
  badGamma_unique (cert_spec hS.2.1) hγ hS.2.2

/-! ### The bridge -/

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- **THE_PROOF §2¾ — the census *is* the error.**  For **every** line, the
Definition-4.3 bad set is exactly the image of the certificate map on the
witness sets:

`Bad(L) = cert '' {S : S is a witness}`.

No smoothness, no domain, no prime — `C` is any submodule.  *This is why the
rest of the program computes a census: it is the error.* -/
theorem mcaBadSet_eq_image (C : Submodule F (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) :
    mcaBadSet (C : Set (ι → F)) s f₁ f₂ = cert C f₁ f₂ '' {S | WitnessSet C s f₁ f₂ S} := by
  ext γ
  constructor
  · -- a bad challenge comes with a witness, and there `cert` returns it
    rintro ⟨S, hcard, hA, hpair⟩
    have hS : WitnessSet C s f₁ f₂ S := ⟨hcard, ⟨γ, hA⟩, hpair⟩
    exact ⟨S, hS, cert_eq hS hA⟩
  · -- a witness's certificate is bad: it is certified, and the pair does not agree
    rintro ⟨S, hS, rfl⟩
    exact ⟨S, hS.1, cert_spec hS.2.1, hS.2.2⟩

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
/-- **The error's numerator is the certificate census.**  Counting the previous
theorem: `ε_mca`'s numerator is the number of *values* the certificate map takes
on witness sets — THE_PROOF's "the MCA error is exactly the census of
certificate values divided by `|F|`". -/
theorem mcaBadCount_eq_ncard_image (C : Submodule F (ι → F)) (s : ℕ) (f₁ f₂ : ι → F) :
    mcaBadCount (C : Set (ι → F)) s f₁ f₂
      = (cert C f₁ f₂ '' {S | WitnessSet C s f₁ f₂ S}).ncard := by
  rw [mcaBadCount, mcaBadSet_eq_image]

end TerminalLean.Chain
