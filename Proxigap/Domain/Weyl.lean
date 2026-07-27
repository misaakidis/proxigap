/-
# Proxigap.Domain.Weyl — the bridge between the combinatorial and analytic halves

Gap `G-WEYL` of `Proxigap/Domain/GAPS.md`.  Everything else in this directory
is `Finset`-combinatorial: fibre counts, block unions, PTE pairs.  Every actual
*bound* in the corpus lives on the other side — Weyl sums
`P(ξ) = Σ_{x ∈ μ_n} e_p(ξ_1 x + … + ξ_w x^w)`, their large values, Deligne,
Halász.  Until now nothing in Lean connected the two.

**The connection is one fact: the syndrome map is additive.**
`E_w(A ⊔ B) = E_w(A) + E_w(B)` (`Basic.Ew_union`).  So any *additive character*
`χ` of the syndrome group `F^w` pulls back along `E_w` to a *multiplicative*
weight on the domain,

```text
        ε_χ(x) := χ(E_w {x}) ,        χ(E_w M) = ∏_{x ∈ M} ε_χ(x) ,
```

and from there everything analytic follows mechanically:

| here | is | corpus |
|---|---|---|
| `char_Ew_eq_prod` | additivity ⇒ multiplicativity | the bridge |
| `Ea` | `E_a(χ) = Σ_{\|M\|=a} χ(E_w M) = e_a(ε_χ)` | `PTE.EXCESS.IS.WEYL` `E_a(ξ)` |
| `weylSum` | `P_χ(j) = Σ_x ε_χ(x)^j = Σ_x χ(j·E_w{x})` | the Weyl sum `P(jξ)` |
| `newton_Ea` | `a·E_a = Σ_j (−1)^{j−1} E_{a−j}·P_χ(j)` | "`E_a` is a polynomial in `P(ξ),…,P(aξ)`" |
| `sum_fibreCard_mul_char` | `Σ_z h_z·χ(z) = E_a(χ)` | the census **is** the Fourier object |
| `census_plancherel` | `Σ_χ \|E_a(χ)\|² = \|G\|·Σ_z h_z²` | `PTE.EXCESS.IS.WEYL` identity `(1)` |

Read together: **the Fourier transform of the fibre census is an elementary
symmetric function of the character weights, hence (Newton) a polynomial in the
Weyl sums; and Plancherel turns a bound on those Weyl sums into a bound on the
second moment of the census.**  That is the transfer the corpus has always
argued informally and never had as a chain of theorems.

`notes/THE_PTE_NULL_WAS_WRONG.md` §1.1(b) states the same identification and
verifies it numerically to `5×10⁻¹⁴`; §1's identity `(1)` is
`census_plancherel` here.  Its `[FINDING]` — *"the PTE side-quest and the main
object are one object"* — is now a theorem rather than a slogan.

## What this does not do

It does not bound anything.  It is a *transfer* result: it says exactly what a
Weyl-sum bound buys, and the Weyl-sum bounds themselves (Weil, Deligne, the
tilted-Halász route) are not here.  `newton_Ea` is the place a bound would
enter.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Energy
import Proxigap.PowerSumRigidity
import Mathlib.Analysis.Fourier.FiniteAbelian.PontryaginDuality

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]
variable {R : Type*} [CommRing R]

/-! ## 1. The bridge: additivity of `E_w` ⇒ multiplicativity of `χ ∘ E_w` -/

/-- **The pointwise character weight** `ε_χ(x) = χ(E_w {x})`.

For the concrete case `F = 𝔽_p`, `χ = e_p(ξ · −)` this is
`ε_ξ(x) = e_p(ξ_1 x + ⋯ + ξ_w x^w)` — the summand of the Weyl sum. -/
def charWeight (w : ℕ) (χ : AddChar (Fin w → F) R) (x : F) : R :=
  χ (Rigidity.Ew w {x})

/-- **The bridge.**  A character of the syndrome group, pulled back along the
syndrome map, is *multiplicative over the set*:

```text
        χ(E_w M)  =  ∏_{x ∈ M} ε_χ(x) .
```

This is the whole content of the connection between the two halves, and it is
nothing but `Ew_union` plus `χ(a + b) = χ(a)·χ(b)`, run over an induction. -/
theorem char_Ew_eq_prod (w : ℕ) (χ : AddChar (Fin w → F) R) (M : Finset F) :
    χ (Rigidity.Ew w M) = ∏ x ∈ M, charWeight w χ x := by
  classical
  induction M using Finset.induction_on with
  | empty => simp
  | insert x s hx ih =>
      have hdisj : Disjoint ({x} : Finset F) s := Finset.disjoint_singleton_left.mpr hx
      have hsplit : Rigidity.Ew w (insert x s) = Rigidity.Ew w {x} + Rigidity.Ew w s := by
        rw [Finset.insert_eq]; exact Ew_union hdisj
      rw [hsplit, AddChar.map_add_eq_mul, Finset.prod_insert hx, ih, charWeight]

/-! ## 2. `E_a` and the Weyl sums -/

namespace Smooth

variable (D : Smooth F)

/-- **`E_a(χ)`** — the `a`-th elementary symmetric function of the character
weights over the domain.  Equivalently (`Ea_eq_sum_char`) the character sum of
the syndromes of all `a`-subsets. -/
def Ea (a w : ℕ) (χ : AddChar (Fin w → F) R) : R :=
  ∑ M ∈ D.pts.powersetCard a, ∏ x ∈ M, charWeight w χ x

theorem Ea_eq_sum_char (a w : ℕ) (χ : AddChar (Fin w → F) R) :
    D.Ea a w χ = ∑ M ∈ D.pts.powersetCard a, χ (Rigidity.Ew w M) :=
  Finset.sum_congr rfl fun M _ => (char_Ew_eq_prod w χ M).symm

theorem Ea_eq_esymm (a w : ℕ) (χ : AddChar (Fin w → F) R) :
    D.Ea a w χ = (D.pts.val.map (charWeight w χ)).esymm a :=
  (Finset.esymm_map_val (charWeight w χ) D.pts a).symm

/-- **The Weyl sum** `P_χ(j) = Σ_{x ∈ μ_n} ε_χ(x)^j`.  By
`weylSum_eq_sum_char` this is `Σ_x χ(j · E_w{x})`, i.e. the corpus's `P(jξ)` —
the Weyl sums *along the line through `ξ`*. -/
def weylSum (w : ℕ) (χ : AddChar (Fin w → F) R) (j : ℕ) : R :=
  ∑ x ∈ D.pts, (charWeight w χ x) ^ j

theorem weylSum_eq_sum_char (w : ℕ) (χ : AddChar (Fin w → F) R) (j : ℕ) :
    D.weylSum w χ j = ∑ x ∈ D.pts, χ (j • Rigidity.Ew w ({x} : Finset F)) := by
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [AddChar.map_nsmul_eq_pow]
  rfl

/-- `P_χ(1)` is the plain Weyl sum `Σ_{x ∈ μ_n} ε_χ(x)`. -/
theorem weylSum_one (w : ℕ) (χ : AddChar (Fin w → F) R) :
    D.weylSum w χ 1 = ∑ x ∈ D.pts, charWeight w χ x := by
  simp [weylSum]

/-! ## 3. `E_a` is a polynomial in the Weyl sums -/

section subtype

variable {α : Type*}

omit [Field F] [DecidableEq F] in
private theorem map_val_comp (M : Finset F) (f : F → α) :
    Multiset.map (fun x : {x // x ∈ M} => f (x : F)) univ.val = M.val.map f := by
  simp only [Finset.univ_eq_attach, Finset.attach_val]
  exact Multiset.attach_map_val' M.val f

omit [Field F] [DecidableEq F] in
private theorem sum_attach' [AddCommMonoid α] (M : Finset F) (f : F → α) :
    (∑ i : {x // x ∈ M}, f (i : F)) = ∑ x ∈ M, f x := by
  simp only [Finset.univ_eq_attach]
  exact Finset.sum_attach M f

end subtype

private theorem Ea_eq_esymm_attach (a w : ℕ) (χ : AddChar (Fin w → F) R) :
    D.Ea a w χ
      = (Multiset.map (fun x : {x // x ∈ D.pts} => charWeight w χ (x : F)) univ.val).esymm a := by
  rw [Ea_eq_esymm, map_val_comp]

private theorem weylSum_eq_attach (w : ℕ) (χ : AddChar (Fin w → F) R) (j : ℕ) :
    D.weylSum w χ j = ∑ i : {x // x ∈ D.pts}, (charWeight w χ (i : F)) ^ j := by
  rw [weylSum]
  exact (sum_attach' D.pts (fun x => (charWeight w χ x) ^ j)).symm

/-- **Newton's identity for `E_a` in terms of the Weyl sums**
(`PTE.EXCESS.IS.WEYL`).

```text
        a · E_a(χ)  =  (−1)^{a+1} Σ_{i+j=a, i<a} (−1)^i · E_i(χ) · P_χ(j) .
```

So `E_a(χ)` is an explicit polynomial in `P_χ(1), …, P_χ(a)` — the corpus's
"`E_a(ξ)` is a polynomial in `P(ξ), P(2ξ), …, P(aξ)`", verified there to
`5×10⁻¹⁴` and proved here.

**This is where an analytic bound enters.**  A pointwise bound `|P_χ(j)| ≤ Λ`
turns this recursion into a recursion for `|E_a|`; combined with
`census_plancherel` that is a bound on the second moment of the fibre census.
The corpus's whole "bound the Weyl sums" programme buys exactly this and
nothing else. -/
theorem newton_Ea {K : Type*} [Field K] (a w : ℕ) (χ : AddChar (Fin w → F) K) :
    (a : K) * D.Ea a w χ
      = (-1) ^ (a + 1) * ∑ q ∈ (antidiagonal a).filter (fun q => q.1 < a),
          (-1) ^ q.1 * D.Ea q.1 w χ * D.weylSum w χ q.2 := by
  classical
  have h := Proxigap.newton_multiset (fun x : {x // x ∈ D.pts} => charWeight w χ (x : F)) a
  rw [← D.Ea_eq_esymm_attach a w χ] at h
  rw [h]
  refine congrArg _ (Finset.sum_congr rfl fun q _ => ?_)
  rw [← D.Ea_eq_esymm_attach q.1 w χ, ← D.weylSum_eq_attach w χ q.2]

/-- **The transfer step, as an inequality.**  Taking norms in `newton_Ea`:

```text
        a · ‖E_a(χ)‖  ≤  Σ_{i+j=a, i<a}  ‖E_i(χ)‖ · ‖P_χ(j)‖ .
```

This is the precise sense in which *bounding the Weyl sums bounds the census*.
Feed it a pointwise bound `‖P_χ(j)‖ ≤ Λ` and it becomes a recursion for
`‖E_a‖`; feed the result to `census_plancherel` and it is a bound on
`Σ_z h_z²`; feed *that* to `Energy.lambdaMax_pow_le_moment` and it is a bound
on `Λ_max`, with the square-root loss of `GAP.SA.TO.C1` and no other. -/
theorem norm_Ea_newton_le (a w : ℕ) (χ : AddChar (Fin w → F) ℂ) :
    (a : ℝ) * ‖D.Ea a w χ‖
      ≤ ∑ q ∈ (antidiagonal a).filter (fun q => q.1 < a),
          ‖D.Ea q.1 w χ‖ * ‖D.weylSum w χ q.2‖ := by
  classical
  have h := D.newton_Ea a w χ
  have h1 : ‖(a : ℂ) * D.Ea a w χ‖ = (a : ℝ) * ‖D.Ea a w χ‖ := by
    rw [norm_mul]; congr 1; simp
  rw [← h1, h, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul]
  refine le_trans (norm_sum_le _ _) (le_of_eq (Finset.sum_congr rfl fun q _ => ?_))
  rw [norm_mul, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul]

/-! ## 4. The census is the Fourier object -/

/-- **The Fourier transform of the fibre census is `E_a`.**

```text
        Σ_z  h_z · χ(z)  =  E_a(χ) ,        h_z = #{ M : |M| = a, E_w(M) = z } .
```

The left side is the combinatorial half of this directory (`Energy.fibreCard`);
the right side is the analytic half.  They are the same number. -/
theorem sum_fibreCard_mul_char [Fintype F] (a w : ℕ) (χ : AddChar (Fin w → F) R) :
    ∑ z : Fin w → F, (D.fibreCard a w z : R) * χ z = D.Ea a w χ := by
  classical
  rw [Ea_eq_sum_char,
    ← Finset.sum_fiberwise_of_maps_to (s := D.pts.powersetCard a) (t := (univ : Finset (Fin w → F)))
      (g := fun M => Rigidity.Ew w M) (fun M _ => Finset.mem_univ _)
      (fun M => χ (Rigidity.Ew w M))]
  refine Finset.sum_congr rfl fun z _ => ?_
  have hconst : ∀ M ∈ (D.pts.powersetCard a).filter (fun M => Rigidity.Ew w M = z),
      χ (Rigidity.Ew w M) = χ z := fun M hM => by rw [(Finset.mem_filter.mp hM).2]
  rw [Finset.sum_congr rfl hconst, Finset.sum_const, nsmul_eq_mul]
  rfl

end Smooth

/-! ## 5. Plancherel -/

/-- **Plancherel on a finite abelian group**, in the conjugation-free form
`Σ_χ f̂(χ) · f̂⁻(χ) = |G| · Σ_z f(z)²` with
`f̂(χ) = Σ_z f(z)χ(z)` and `f̂⁻(χ) = Σ_z f(z)χ(−z)`.

(For `ℂ`-valued characters of a finite group `χ(−z) = conj(χ(z))`, so the left
side is `Σ_χ |f̂(χ)|²`; stating it this way avoids the unitarity detour.) -/
theorem plancherel {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G]
    (f : G → ℂ) :
    (∑ χ : AddChar G ℂ, (∑ z, f z * χ z) * ∑ z', f z' * χ (-z'))
      = (Fintype.card G : ℂ) * ∑ z, f z * f z := by
  classical
  have hchar : ∀ z z' : G, (∑ χ : AddChar G ℂ, χ z * χ (-z'))
      = if z - z' = 0 then (Fintype.card G : ℂ) else 0 := by
    intro z z'
    have hmul : ∀ χ : AddChar G ℂ, χ z * χ (-z') = χ (z - z') := by
      intro χ; rw [sub_eq_add_neg, AddChar.map_add_eq_mul]
    rw [Finset.sum_congr rfl fun χ _ => hmul χ, AddChar.sum_apply_eq_ite]
  calc (∑ χ : AddChar G ℂ, (∑ z, f z * χ z) * ∑ z', f z' * χ (-z'))
      = ∑ χ : AddChar G ℂ, ∑ z, ∑ z', (f z * f z') * (χ z * χ (-z')) := by
        refine Finset.sum_congr rfl fun χ _ => ?_
        rw [Finset.sum_mul_sum]
        exact Finset.sum_congr rfl fun z _ => Finset.sum_congr rfl fun z' _ => by ring
    _ = ∑ z, ∑ z', (f z * f z') * ∑ χ : AddChar G ℂ, (χ z * χ (-z')) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun z _ => ?_
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun z' _ => (Finset.mul_sum _ _ _).symm
    _ = (Fintype.card G : ℂ) * ∑ z, f z * f z := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun z _ => ?_
        rw [Finset.sum_congr rfl fun z' _ => by rw [hchar z z']]
        rw [Finset.sum_eq_single z
          (fun b _ hb => by
            rw [if_neg (fun hcon => hb (sub_eq_zero.mp hcon).symm), mul_zero])
          (fun hz => absurd (Finset.mem_univ z) hz)]
        rw [sub_self, if_pos rfl]
        ring

namespace Smooth

variable (D : Smooth F)

/-- **The census identity** (`notes/THE_PTE_NULL_WAS_WRONG.md` `(1)`).

```text
        Σ_χ  E_a(χ) · E_a⁻(χ)   =   |F|^w  ·  Σ_z h_z²
```

with `E_a⁻(χ) := Σ_z h_z χ(−z)` the reflected transform (`= conj E_a(χ)` for
unitary characters).  The right side is the **ℓ² functional of the fibre
census** — the `R_a` of the corpus, the `Exc` of `Conj:SA`, the quantity
`Energy.lean` relates to `Λ_max`.  The left side is a sum of squares of
polynomials in the Weyl sums.

**This is the transfer.**  Combined with `Energy.lambdaMax_pow_le_moment`
(`Λ_max² ≤ Σ_z h_z²`) it says: *a bound on the Weyl sums bounds `Λ_max`*, with
the loss being exactly the square root that `GAP.SA.TO.C1` records. Both halves
of the corpus are now the same chain of Lean theorems. -/
theorem census_plancherel [Fintype F] (a w : ℕ) :
    (∑ χ : AddChar (Fin w → F) ℂ, D.Ea a w χ * ∑ z' : Fin w → F,
        (D.fibreCard a w z' : ℂ) * χ (-z'))
      = ((Fintype.card F : ℂ) ^ w) * ∑ z : Fin w → F, (D.fibreCard a w z : ℂ) ^ 2 := by
  classical
  have h := plancherel (G := Fin w → F) (fun z => (D.fibreCard a w z : ℂ))
  have hEa : ∀ χ : AddChar (Fin w → F) ℂ,
      (∑ z, (D.fibreCard a w z : ℂ) * χ z) = D.Ea a w χ :=
    fun χ => D.sum_fibreCard_mul_char a w χ
  simp only [hEa] at h
  rw [h, Fintype.card_fun, Fintype.card_fin, Nat.cast_pow]
  refine congrArg _ (Finset.sum_congr rfl fun z _ => ?_)
  ring

end Smooth

end Proxigap.Domain
