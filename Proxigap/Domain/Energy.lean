/-
# Proxigap.Domain.Energy — the fibre census, and the ℓ² / ℓ^∞ gap

Corpus claims `REFRAME.NOMAX`, `SA.TAILSPLIT`, `T3.MOMENT.BAR`, `GAP.SA.TO.C1`.

The syndrome map partitions the `m`-subsets of the domain into fibres of sizes
`h_z`.  Two functionals of that census run through the whole corpus and they
are **not** interchangeable:

```text
    Λ_max = max_z h_z                 (ℓ^∞ — the security-relevant quantity)
    Exc   ≈ Σ_z h_z²  /  Σ_z C(h_z,2) (ℓ²  — the additive-energy quantity)
```

`GAP.SA.TO.C1` is the record that conflating them cost the campaign a
programme: `Conj:SA` controls the ℓ² functional, `C1` needs the ℓ^∞ one, and
the only route between them (`Λ_max ≤ √Σh²`) is *lossy by a square root*.
`T3.MOMENT.BAR` is the same obstruction at every finite moment order: bounding
the `r`-th moment controls the max only after taking an `r`-th root, so a
bounded-order moment can never give a polynomial bound on the max.

This module proves the four elementary relations exactly, so that the gap is a
statement about theorems rather than about prose:

| name | content |
|---|---|
| `sum_fibreCard` | `Σ_z h_z = C(n, m)` — the census identity (`REFRAME.NOMAX`) |
| `lambdaMax_pow_le_moment` | `Λ_max^r ≤ Σ_z h_z^r` — the *only* direction (`T3.MOMENT.BAR`) |
| `moment_le_lambdaMax_mul` | `Σ_z h_z^r ≤ Λ_max^{r−1} · C(n,m)` — the trivial converse |
| `tail_split` | `Σ_z h_z(h_z−1) ≤ (H−1)·C(n,m) + (Λ_max−1)·T_H` (`SA.TAILSPLIT`) |

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Basic

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- `2·C(n,2) = n(n−1)` — the form the tail split is stated in. -/
theorem two_mul_choose_two (n : ℕ) : 2 * n.choose 2 = n * (n - 1) := by
  have hdvd : 2 ∣ n * (n - 1) := by
    rcases Nat.even_or_odd n with h | h
    · exact Dvd.dvd.mul_right h.two_dvd _
    · obtain ⟨k, hk⟩ := h
      exact Dvd.dvd.mul_left (by omega) _
  rw [Nat.choose_two_right, Nat.mul_div_cancel' hdvd]

namespace Smooth

variable (D : Smooth F) [Fintype F]

/-- `h_z` — the size of the syndrome fibre over `z`. -/
def fibreCard (m w : ℕ) (z : Fin w → F) : ℕ := (D.fibre m w z).card

theorem fibreCard_le_lambdaMax (m w : ℕ) (z : Fin w → F) :
    D.fibreCard m w z ≤ D.lambdaMax m w := D.le_lambdaMax z

/-! ## 1. The census identity -/

/-- **`Σ_z h_z = C(n, m)`** — the fibres partition the `m`-subsets.  This is the
first half of `REFRAME.NOMAX`: the ℓ¹ norm of the census is *free*, which is
exactly why the ℓ¹-shaped targets carry a factor `n` of cushion that the
ℓ^∞-shaped ones do not. -/
theorem sum_fibreCard (m w : ℕ) :
    ∑ z : Fin w → F, D.fibreCard m w z = D.n.choose m := by
  classical
  have hpart : (D.pts.powersetCard m).card
      = ∑ z : Fin w → F, ((D.pts.powersetCard m).filter
          fun M => Rigidity.Ew w M = z).card :=
    Finset.card_eq_sum_card_fiberwise (fun M _ => mem_univ _)
  rw [Finset.card_powersetCard, card_pts] at hpart
  have hz : ∀ z : Fin w → F, D.fibreCard m w z
      = ((D.pts.powersetCard m).filter fun M => Rigidity.Ew w M = z).card :=
    fun _ => rfl
  exact (Finset.sum_congr rfl fun z _ => hz z).trans hpart.symm

/-- **The capacity lower bound** — pigeonhole, no arithmetic.  There are
`C(n,m)` subsets and only `|F|^w` syndromes, so

```text
        C(n, m)  ≤  Λ_max(m, w) · |F|^w .
```

This is the **first term of `THE_FORMULA`** (`notes/THE_FORMULA.md`):
`log₂ Λ_max ≳ source entropy − constraint capacity = log₂ C(n,m) − w·log₂ p`.
Together with `Condensate.choose_le_lambdaMax` — the *second* term, the
block-invisible entropy — both of `THE_FORMULA`'s leak modes are now theorems,
and they are genuinely independent: this one is pure counting and uses nothing
about the domain, that one is pure domain structure and uses nothing about the
field. -/
theorem choose_le_lambdaMax_mul (m w : ℕ) :
    D.n.choose m ≤ D.lambdaMax m w * (Fintype.card F) ^ w := by
  classical
  have hsum := D.sum_fibreCard m w
  have hle : ∑ z : Fin w → F, D.fibreCard m w z
      ≤ ∑ _z : Fin w → F, D.lambdaMax m w :=
    Finset.sum_le_sum fun z _ => D.fibreCard_le_lambdaMax m w z
  rw [hsum, Finset.sum_const, smul_eq_mul, Finset.card_univ] at hle
  rw [Fintype.card_fun, Fintype.card_fin] at hle
  rwa [Nat.mul_comm] at hle

/-! ## 2. The moment-to-max barrier -/

/-- **`Λ_max^r ≤ Σ_z h_z^r`** (`T3.MOMENT.BAR`).  A moment bound controls the
max only through an `r`-th root: `Σ_z h_z^r ≤ X` gives `Λ_max ≤ X^{1/r}` and
nothing better.  Since the number of syndromes is `|F|^w`, the root costs a
factor `|F|^{w/r}` — exponential for any bounded `r`, so **no bounded-order
moment, including the second, can give a polynomial bound on `Λ_max`.** -/
theorem lambdaMax_pow_le_moment (m w r : ℕ) :
    (D.lambdaMax m w) ^ r ≤ ∑ z : Fin w → F, (D.fibreCard m w z) ^ r := by
  classical
  have hne : (univ : Finset (Fin w → F)).Nonempty := Finset.univ_nonempty
  obtain ⟨z₀, hz₀, hmax⟩ := Finset.exists_mem_eq_sup' hne
    (fun z : Fin w → F => D.fibreCard m w z)
  have hlam : D.lambdaMax m w = D.fibreCard m w z₀ := by
    rw [lambdaMax, ← Finset.sup'_eq_sup hne]
    exact hmax
  rw [hlam]
  exact Finset.single_le_sum (f := fun z : Fin w → F => (D.fibreCard m w z) ^ r)
    (fun z _ => Nat.zero_le _) (mem_univ z₀)

/-- The trivial converse: `Σ_z h_z^r ≤ Λ_max^{r−1} · C(n,m)`.  Together with
`lambdaMax_pow_le_moment` this is *all* the information the two functionals
carry about each other — the `GAP.SA.TO.C1` statement, made precise. -/
theorem moment_le_lambdaMax_mul (m w r : ℕ) :
    ∑ z : Fin w → F, (D.fibreCard m w z) ^ (r + 1)
      ≤ (D.lambdaMax m w) ^ r * D.n.choose m := by
  classical
  calc ∑ z : Fin w → F, (D.fibreCard m w z) ^ (r + 1)
      = ∑ z : Fin w → F, (D.fibreCard m w z) ^ r * D.fibreCard m w z := by
        exact Finset.sum_congr rfl fun z _ => by rw [pow_succ]
    _ ≤ ∑ z : Fin w → F, (D.lambdaMax m w) ^ r * D.fibreCard m w z := by
        refine Finset.sum_le_sum fun z _ => Nat.mul_le_mul_right _ ?_
        exact Nat.pow_le_pow_left (D.le_lambdaMax z) r
    _ = (D.lambdaMax m w) ^ r * D.n.choose m := by
        rw [← Finset.mul_sum, D.sum_fibreCard m w]

/-! ## 3. The tail split -/

/-- **The tail split** (`SA.TAILSPLIT`).  For any threshold `H ≥ 1`,

```text
    Σ_z h_z(h_z − 1)  ≤  (H − 1)·C(n,m)  +  (Λ_max − 1)·T_H ,
    T_H := Σ_{z : h_z > H} h_z .
```

The left side is `2·Σ_z C(h_z,2)`, the corpus's ℓ² target.  The first term is
**free and unconditional** — it is `(H−1)` times the census identity — so the
whole ℓ² obligation reduces to the tail mass `T_H` above the threshold.  At
`H = 2` this is the corpus's "`(h_max − 1)·T_2 = O(n³)` suffices", with
`C(n,m)/2 ≈ n³/12` costing nothing. -/
theorem tail_split (m w H : ℕ) (hH : 1 ≤ H) :
    ∑ z : Fin w → F, D.fibreCard m w z * (D.fibreCard m w z - 1)
      ≤ (H - 1) * D.n.choose m
        + (D.lambdaMax m w - 1)
          * ∑ z ∈ univ.filter (fun z : Fin w → F => H < D.fibreCard m w z),
              D.fibreCard m w z := by
  classical
  set S := (univ : Finset (Fin w → F)).filter
    (fun z : Fin w → F => H < D.fibreCard m w z) with hS
  set Sc := (univ : Finset (Fin w → F)).filter
    (fun z : Fin w → F => ¬ H < D.fibreCard m w z) with hSc
  have hsplit : ∑ z : Fin w → F, D.fibreCard m w z * (D.fibreCard m w z - 1)
      = (∑ z ∈ Sc, D.fibreCard m w z * (D.fibreCard m w z - 1))
        + ∑ z ∈ S, D.fibreCard m w z * (D.fibreCard m w z - 1) := by
    rw [hS, hSc, add_comm]
    exact (Finset.sum_filter_add_sum_filter_not univ _ _).symm
  have hlow : ∑ z ∈ Sc, D.fibreCard m w z * (D.fibreCard m w z - 1)
      ≤ (H - 1) * D.n.choose m := by
    calc ∑ z ∈ Sc, D.fibreCard m w z * (D.fibreCard m w z - 1)
        ≤ ∑ z ∈ Sc, (H - 1) * D.fibreCard m w z := by
          refine Finset.sum_le_sum fun z hz => ?_
          have : D.fibreCard m w z ≤ H := by
            rw [hSc, Finset.mem_filter] at hz; omega
          rw [Nat.mul_comm (H - 1)]
          exact Nat.mul_le_mul_left _ (by omega)
      _ ≤ ∑ z : Fin w → F, (H - 1) * D.fibreCard m w z :=
          Finset.sum_le_sum_of_subset (Finset.filter_subset _ _)
      _ = (H - 1) * D.n.choose m := by rw [← Finset.mul_sum, D.sum_fibreCard m w]
  have hhigh : ∑ z ∈ S, D.fibreCard m w z * (D.fibreCard m w z - 1)
      ≤ (D.lambdaMax m w - 1) * ∑ z ∈ S, D.fibreCard m w z := by
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun z _ => ?_
    rw [Nat.mul_comm (D.lambdaMax m w - 1)]
    exact Nat.mul_le_mul_left _ (by have := D.fibreCard_le_lambdaMax m w z; omega)
  rw [hsplit]
  exact Nat.add_le_add hlow hhigh

end Smooth

end Proxigap.Domain
