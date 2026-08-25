/-
# TerminalLean.Chain.Moments — the certificate is a second moment

**What this file says, in plain mathematics.**  `CHAIN_PAPER` items 47b–47d
read the family condition and the certificate as **moments of one weight
vector**.  Put `w_c := e_{j−1}(T ∖ c)`, the deletion invariants of the
configuration.  Then, on the family,

```text
    Σ_{c∈T} α_c·w_c   = j·e_j(T) = 0        (the first moment vanishes)
    Σ_{c∈T} α_c²·w_c  = −(j+1)·e_{j+1}(T)   (the second moment is the certificate)
```

— *"the certificate is the second moment of a weight vector whose first moment
vanishes"*, with the second row being the **fold** of the first (`α_c ↦ α_c²`)
rather than an arbitrary next row.  That is item 47c, and it is why the chain
calls the moment ladder "the tower".

| paper | statement | Lean |
|---|---|---|
| 47b | the up-operator: `Σ_c α_c·e_j(T∖c) = (j+1)e_{j+1}(T)` | `Chain/Esymm.balance` (B25) |
| 47c | on the family, `e_j(T∖c) = −α_c·e_{j−1}(T∖c)` | `esymmOn_erase_of_family` |
| **47c** | **the certificate is the second moment** | `second_moment` |
| 47d | the ladder at `r = 2`: two deletions, `j(j−1)e_j(T)` | `ladder_two` |

**The mechanism.**  Everything is `Chain/Esymm.balance` — B25, the derivative
of a product — used once, twice, or against a substituted weight.  The
substitution is Pascal (`esymmOn_insert`) read on the family: deleting a point
of a *solution* turns `e_j` into `−α_c e_{j−1}`, which is what replaces the
first moment by the second.  No new mechanism, and no characteristic
hypothesis: everything below holds in any commutative ring.

**Why the chain wants it.**  The second-moment form is the syndrome/key-equation
shape of classical BCH–RS decoding with the two rows separated by *squaring* —
the fold.  So the same identity that makes the tower self-similar
(`Chain/Carry`, `Chain/Stratum`) appears here at the level of a single
configuration, one scale down: `α_c²` is the folded point.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Esymm

namespace TerminalLean.Chain

open Finset

variable {ι : Type*} [DecidableEq ι] {R : Type*} [CommRing R]

/-- **Deleting a point of a solution** (paper 47c).  If `T` solves the family
condition at `j = i+1`, then for every `c ∈ T`

`e_{i+1}(T ∖ c) = −α_c·e_i(T ∖ c)`

— Pascal, read on the family.  *This is the substitution that turns the first
moment into the second.* -/
theorem esymmOn_erase_of_family {α : ι → R} {T : Finset ι} {i : ℕ}
    (hfam : esymmOn α T (i + 1) = 0) {c : ι} (hc : c ∈ T) :
    esymmOn α (T.erase c) (i + 1) = -(α c * esymmOn α (T.erase c) i) := by
  classical
  have hins : esymmOn α (insert c (T.erase c)) (i + 1)
      = esymmOn α (T.erase c) (i + 1) + α c * esymmOn α (T.erase c) i :=
    esymmOn_insert (Finset.notMem_erase c T) i
  rw [Finset.insert_erase hc, hfam] at hins
  linear_combination -hins

/-- **The certificate is a second moment** (paper 47c).  On the family
(`e_{i+1}(T) = 0`), with the weights `w_c = e_i(T ∖ c)`:

`(i+2)·e_{i+2}(T) = −Σ_{c∈T} α_c²·w_c`,

while `Σ_{c∈T} α_c·w_c = (i+1)·e_{i+1}(T) = 0` by B25.  **The condition is the
first moment of `w`; the certificate is its second — against the folded points
`α_c²`.** -/
theorem second_moment {α : ι → R} {T : Finset ι} {i : ℕ}
    (hfam : esymmOn α T (i + 1) = 0) :
    ((i : ℕ) + 2 : ℕ) * esymmOn α T (i + 2)
      = -∑ c ∈ T, (α c) ^ 2 * esymmOn α (T.erase c) i := by
  classical
  -- B25 at index `i+1`, with each `e_{i+1}(T∖c)` rewritten on the family
  have hbal := balance α T (i + 1)
  have hsub : ∑ c ∈ T, α c * esymmOn α (T.erase c) (i + 1)
      = -∑ c ∈ T, (α c) ^ 2 * esymmOn α (T.erase c) i := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun c hc => ?_
    rw [esymmOn_erase_of_family hfam hc]
    ring
  rw [← hsub, hbal]

/-- **The first moment vanishes on the family** — B25 with the hypothesis
substituted, stated for the record because it is half of item 47c's reading. -/
theorem first_moment_eq_zero {α : ι → R} {T : Finset ι} {i : ℕ}
    (hfam : esymmOn α T (i + 1) = 0) :
    ∑ c ∈ T, α c * esymmOn α (T.erase c) i = 0 := by
  rw [balance α T i, hfam, mul_zero]

/-- **The ladder at `r = 2`** (paper 47d).  Two deletions, in ordered form —
no binomial coefficient and no division:

`Σ_{c∈T} Σ_{c'∈T∖c} α_c·α_{c'}·e_i((T∖c)∖c') = (i+1)(i+2)·e_{i+2}(T)`.

*Mechanism: B25 twice* — once on each `T ∖ c`, once on `T`.  Unordered, this is
CHAIN's `C(j,r)·e_j(T) = Σ_{|S|=r} α^S·e_{j−r}(T∖S)` at `r = 2`; the ordered
form is the one that needs no division. -/
theorem ladder_two (α : ι → R) (T : Finset ι) (i : ℕ) :
    ∑ c ∈ T, ∑ c' ∈ T.erase c, α c * α c' * esymmOn α ((T.erase c).erase c') i
      = ((i : ℕ) + 1 : ℕ) * (((i : ℕ) + 2 : ℕ) * esymmOn α T (i + 2)) := by
  classical
  have hinner : ∀ c ∈ T, ∑ c' ∈ T.erase c, α c * α c' * esymmOn α ((T.erase c).erase c') i
      = α c * (((i : ℕ) + 1 : ℕ) * esymmOn α (T.erase c) (i + 1)) := by
    intro c _
    rw [← balance α (T.erase c) i, Finset.mul_sum]
    refine Finset.sum_congr rfl fun c' _ => ?_
    ring
  rw [Finset.sum_congr rfl hinner]
  have hpull : ∑ c ∈ T, α c * (((i : ℕ) + 1 : ℕ) * esymmOn α (T.erase c) (i + 1))
      = ((i : ℕ) + 1 : ℕ) * ∑ c ∈ T, α c * esymmOn α (T.erase c) (i + 1) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun c _ => by ring
  rw [hpull, balance α T (i + 1)]


/-! ### The ladder at every `r`

`Chain/Esymm.balance` is the ladder at `r = 1` and `ladder_two` at `r = 2`.
Both are instances of one recursion: peel one point, weight it, and repeat.
Writing the `r`-fold peel as a recursive sum keeps the statement division-free —
the paper's `C(j,r)·e_j(T) = Σ_{|S|=r} α^S·e_{j−r}(T∖S)` multiplied by `r!`,
which over `ℤ` is the same content and over an arbitrary ring is the only
honest form. -/

/-- The `r`-fold weighted deletion sum: peel a point, weight it by `α`, recurse.
`deletionSum α T i 0 = e_i(T)`; `deletionSum α T i 1 = Σ_c α_c·e_i(T∖c)`. -/
noncomputable def deletionSum (α : ι → R) (T : Finset ι) (i : ℕ) : ℕ → R
  | 0 => esymmOn α T i
  | r + 1 => ∑ c ∈ T, α c * deletionSum α (T.erase c) i r

@[simp] theorem deletionSum_zero (α : ι → R) (T : Finset ι) (i : ℕ) :
    deletionSum α T i 0 = esymmOn α T i := rfl

theorem deletionSum_succ (α : ι → R) (T : Finset ι) (i r : ℕ) :
    deletionSum α T i (r + 1) = ∑ c ∈ T, α c * deletionSum α (T.erase c) i r := rfl

/-- **The ladder, at every `r`** (paper 47d).  Peeling `r` points with their
weights multiplies `e_{i+r}` by the falling factorial:

`deletionSum α T i r = (i+r)(i+r−1)⋯(i+1)·e_{i+r}(T)`.

*Mechanism: B25, iterated* — nothing else.  At `r = 1` this **is** B25; at
`r = 2` it is `ladder_two`; and `Nat.descFactorial (i+r) r = r!·C(i+r, r)`, so
over `ℤ` it is CHAIN's `C(j,r)·e_j(T) = Σ_{|S|=r}α^S·e_{j−r}(T∖S)` with the
`r!` that counts the orderings kept explicit. -/
theorem deletionSum_eq (α : ι → R) (T : Finset ι) (i : ℕ) :
    ∀ r : ℕ, deletionSum α T i r = ((i + r).descFactorial r : ℕ) * esymmOn α T (i + r) := by
  intro r
  induction r generalizing T with
  | zero => simp
  | succ r ih =>
      rw [deletionSum_succ]
      have hstep : ∀ c ∈ T, α c * deletionSum α (T.erase c) i r
          = ((i + r).descFactorial r : ℕ) * (α c * esymmOn α (T.erase c) (i + r)) := by
        intro c _
        rw [ih (T.erase c)]
        ring
      rw [Finset.sum_congr rfl hstep, ← Finset.mul_sum, balance α T (i + r),
        show i + (r + 1) = (i + r) + 1 by omega, Nat.succ_descFactorial_succ]
      push_cast
      ring

/-- Cross-check: `ladder_two` is this recursion at `r = 2`, unfolded — the two
statements are the same identity in two shapes (`(i+2).descFactorial 2` is
`(i+2)(i+1)`). -/
example (α : ι → R) (T : Finset ι) (i : ℕ) :
    deletionSum α T i 2
      = ∑ c ∈ T, ∑ c' ∈ T.erase c, α c * α c' * esymmOn α ((T.erase c).erase c') i := by
  rw [deletionSum_succ]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [deletionSum_succ, Finset.mul_sum]
  exact Finset.sum_congr rfl fun c' _ => by rw [deletionSum_zero]; ring

/-! ### Item 47d — antipodal annihilation

At `r = 2` the certificate carries the weight `α_c + α_{c'}` — a **pairwise
sum**, which vanishes exactly on antipodal pairs.  So *the cells contribute
nothing to the certificate*: whatever a configuration does inside its own cells
is invisible downstream.  CHAIN calls this the abundance mechanism in its most
elementary form, and it is the same pairwise-sum invariant that
`Chain/SquareStratum.esymmOn_triple_det` computes as a determinant. -/

/-- Swapping the two deletions: the off-diagonal double sum is symmetric. -/
private theorem sum_offDiag_comm (f : ι → ι → R) (T : Finset ι) :
    ∑ c ∈ T, ∑ c' ∈ T.erase c, f c c' = ∑ c ∈ T, ∑ c' ∈ T.erase c, f c' c := by
  classical
  refine Finset.sum_comm' ?_
  intro x y
  simp only [Finset.mem_erase]
  constructor
  · rintro ⟨hx, hyx, hy⟩; exact ⟨⟨fun h => hyx (h ▸ rfl), hx⟩, hy⟩
  · rintro ⟨⟨hxy, hx⟩, hy⟩; exact ⟨hx, fun h => hxy (h ▸ rfl), hy⟩

/-- **Antipodal annihilation** (paper 47d).  On the family at `j = i+2`, the
`r = 2` reading of the certificate carries the pairwise-sum weight:

`Σ_{c∈T} Σ_{c'∈T∖c} α_c·α_{c'}·(α_c + α_{c'})·e_i((T∖c)∖c') = −2(i+1)(i+3)·e_{i+3}(T)`,

i.e. `−2(j²−1)·cert` in the paper's indexing.  Since `α_c + α_{c'}` vanishes
exactly when `c'` is `c`'s antipode, **the certificate is a sum over cross-cell
pairs only** — configurations that differ inside their cells collide.

*Mechanism: the `r = 2` ladder, then `second_moment`.* -/
theorem antipodal_annihilation {α : ι → R} {T : Finset ι} {i : ℕ}
    (hfam : esymmOn α T (i + 2) = 0) :
    ∑ c ∈ T, ∑ c' ∈ T.erase c, α c * α c' * (α c + α c') * esymmOn α ((T.erase c).erase c') i
      = -(2 * (((i : ℕ) + 1 : ℕ) * (((i : ℕ) + 3 : ℕ) * esymmOn α T (i + 3)))) := by
  classical
  -- split the weight, and fold the second half onto the first by the swap
  have hsplit : ∀ c ∈ T, ∑ c' ∈ T.erase c,
        α c * α c' * (α c + α c') * esymmOn α ((T.erase c).erase c') i
      = (∑ c' ∈ T.erase c, (α c) ^ 2 * α c' * esymmOn α ((T.erase c).erase c') i)
        + ∑ c' ∈ T.erase c, α c * (α c') ^ 2 * esymmOn α ((T.erase c).erase c') i := by
    intro c _
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun c' _ => by ring
  rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
  -- the two halves are equal: swap `c ↔ c'` (the deleted pair is unordered)
  have hswap : ∑ c ∈ T, ∑ c' ∈ T.erase c, α c * (α c') ^ 2 * esymmOn α ((T.erase c).erase c') i
      = ∑ c ∈ T, ∑ c' ∈ T.erase c, (α c) ^ 2 * α c' * esymmOn α ((T.erase c).erase c') i := by
    rw [sum_offDiag_comm (fun c c' => α c * (α c') ^ 2 * esymmOn α ((T.erase c).erase c') i)]
    refine Finset.sum_congr rfl fun c _ => Finset.sum_congr rfl fun c' _ => ?_
    rw [Finset.erase_right_comm]
    ring
  rw [hswap]
  -- each half is `(i+1)·Σ_c α_c²·e_{i+1}(T∖c)`, which `second_moment` evaluates
  have hhalf : ∑ c ∈ T, ∑ c' ∈ T.erase c, (α c) ^ 2 * α c' * esymmOn α ((T.erase c).erase c') i
      = ((i : ℕ) + 1 : ℕ) * ∑ c ∈ T, (α c) ^ 2 * esymmOn α (T.erase c) (i + 1) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    calc ∑ c' ∈ T.erase c, (α c) ^ 2 * α c' * esymmOn α ((T.erase c).erase c') i
        = (α c) ^ 2 * ∑ c' ∈ T.erase c, α c' * esymmOn α ((T.erase c).erase c') i := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun c' _ => by ring
      _ = (α c) ^ 2 * (((i : ℕ) + 1 : ℕ) * esymmOn α (T.erase c) (i + 1)) := by
          rw [balance α (T.erase c) i]
      _ = ((i : ℕ) + 1 : ℕ) * ((α c) ^ 2 * esymmOn α (T.erase c) (i + 1)) := by ring
  have hsec := second_moment (α := α) (T := T) (i := i + 1) (by simpa using hfam)
  have h3 : i + 1 + 2 = i + 3 := by omega
  rw [h3] at hsec
  rw [hhalf]
  linear_combination (2 * ((i + 1 : ℕ) : R)) * hsec

/-- **The cells are invisible** (paper 47d's mechanism).  A term of the sum
above whose two points are antipodal (`α_{c'} = −α_c`) is **zero**: the
pairwise-sum weight kills it.  This is why configurations differing only inside
their cells carry the same certificate. -/
theorem antipodal_term_eq_zero (α : ι → R) (T : Finset ι) (i : ℕ) {c c' : ι}
    (hanti : α c' = -α c) :
    α c * α c' * (α c + α c') * esymmOn α ((T.erase c).erase c') i = 0 := by
  rw [hanti]
  ring

end TerminalLean.Chain
