/-
# Proxigap.Domain.Ladder — the ST20 ladder, and why its `L = 2` rung is false here

[ST20]'s generalized Singleton bound says an `(δ, L)`-list-decodable code has
`δ ≤ L/(L+1)·δ_min`, and generic Reed–Solomon codes attain it ([BGM]).  That
makes the open window `[Johnson, first moment]` a **ladder**: at `ρ = 1/2` the
rungs run `0.3333` (`L = 2`, already past Johnson's `0.2929`) up to `0.4961`
(`L ≈ 127`), which is exactly where the first moment and the KKH families agree.

`experiments/st20_ladder_L2.py` measured rung `L = 2` exactly and it **fails**:
at `n = 16`, `k = 12`, `q = 17`, radius `3/16`, the largest list is `35`.  This
module makes that a theorem, without the brute force.

## The mechanism is counting, not construction

`FirstMoment.exists_listSize_gt_of_firstMoment` at `M = 2` says: if the *average*
list exceeds `2`, some received word has more than `2` codewords near it.  So the
rung is refuted by an inequality between binomials and field powers — no search,
no `native_decide`, and no adversarial word.

## What this does and does not settle

It settles the rung **for codes whose field is small relative to `C(n,r)`**, and
that is the entire content of the measurement: a random code would fail there
too, because the average list is already `≈ 28`.  The ladder is a statement about
codes whose average list is `≪ 1`, and `not_rung_of_firstMoment` is exactly the
obstruction to testing it at feasible parameters —

```text
        rung L can hold only if   C(n,r)·(|F|−1)^r  ≤  L·|F|^{n−k} ,
```

which at `n = 16, k = 12, r = 3` forces `q ≳ 560`, whereupon a brute-force search
over `q^{n−k}` syndromes is out of reach.  The two requirements oppose each other
by construction (`ST20.LADDER.L2.UNTESTABLE`).

So the rung stays open in the regime that matters — large fields — and is now
**closed in the regime that can be computed**, which is the honest reading of the
measurement.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.DeltaStar
import Proxigap.Domain.Instances

namespace Proxigap.Domain

open Finset

section Rung

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **Rung `Lst` of the ladder**: every received word has at most `Lst`
codewords within `δ`. -/
def IsRung (F : Type*) [Field F] [Fintype F] [DecidableEq F]
    (L : Finset F) (k Lst : ℕ) (δ : ℚ) : Prop :=
  ∀ f : ↥L → F, Proxigap.listSize (Proxigap.RSCode F L k) δ f ≤ Lst

/-- **A rung fails as soon as the average list exceeds it.**

`Lst·|F|^n < |F|^k·C(n,r)·(|F|−1)^r` is the statement that the average number of
codewords within `r/n` of a uniformly random word exceeds `Lst`; the maximum is
at least the average, so some word witnesses it.  Pure counting — the refutation
needs no construction. -/
theorem not_isRung_of_firstMoment {L : Finset F} {k r Lst : ℕ} {δ : ℚ}
    (I : Finset ↥L) (hI : I.card = k) (hr : (r : ℚ) / (L.card : ℚ) ≤ δ)
    (hbig : Lst * Fintype.card F ^ L.card
      < Fintype.card F ^ k * (L.card.choose r * (Fintype.card F - 1) ^ r)) :
    ¬ IsRung F L k Lst δ := by
  obtain ⟨f, hf⟩ := exists_listSize_gt_of_firstMoment I hI hr hbig
  exact fun h => absurd (h f) (not_le.mpr hf)

/-- **The necessary condition a rung imposes on the parameters.**

Contrapositive of the above: if rung `Lst` holds at radius `r/n`, the field must
be large enough that the average list is at most `Lst`. -/
theorem card_le_of_isRung {L : Finset F} {k r Lst : ℕ} {δ : ℚ}
    (I : Finset ↥L) (hI : I.card = k) (hr : (r : ℚ) / (L.card : ℚ) ≤ δ)
    (h : IsRung F L k Lst δ) :
    Fintype.card F ^ k * (L.card.choose r * (Fintype.card F - 1) ^ r)
      ≤ Lst * Fintype.card F ^ L.card :=
  not_lt.mp fun hcon => not_isRung_of_firstMoment I hI hr hcon h

end Rung

/-! ## The ladder's rungs -/

/-- **Rung `Lst` of the [ST20] ladder**, `Lst/(Lst+1) · δ_min` with
`δ_min = (n − k + 1)/n`.  [ST20]'s generalized Singleton bound says a
`(δ, Lst)`-list-decodable code has `δ ≤ st20Radius Lst n k`, and generic
Reed–Solomon codes attain it ([BGM]); the rungs are therefore the natural
candidates for the open window between Johnson and the first moment. -/
def st20Radius (Lst n k : ℕ) : ℚ :=
  (Lst : ℚ) / ((Lst : ℚ) + 1) * (((n - k + 1 : ℕ) : ℚ) / (n : ℚ))

/-- The `L = 2` rung at `n = 16, k = 12` is `(2/3)·(5/16) = 5/24 ≈ 0.2083`. -/
theorem st20Radius_two : st20Radius 2 16 12 = 5 / 24 := by
  unfold st20Radius; norm_num

/-! ## The measured counterexample, as a theorem -/

/-- **The radius `3/16` is a genuine point of the open window.**

It is strictly above the Johnson radius `1 − √((k−1)/n) = 1 − √(11/16) ≈ 0.1708`,
where our certified lower bound stops, and strictly below the `L = 2` rung
`5/24 ≈ 0.2083`.  So refuting rung `L = 2` at this radius is a statement about
the window, not about ground already covered. -/
theorem three_sixteenths_in_window :
    1 - Real.sqrt (11 / 16) < (3 / 16 : ℝ) ∧ (3 / 16 : ℚ) < st20Radius 2 16 12 := by
  constructor
  · have h : (13 / 16 : ℝ) < Real.sqrt (11 / 16) := by
      have h1 : ((13 : ℝ) / 16) ^ 2 < 11 / 16 := by norm_num
      nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 11 / 16 by norm_num),
        Real.sqrt_nonneg ((11 : ℝ) / 16)]
    linarith
  · rw [st20Radius_two]; norm_num

/-- **Rung `L = 2` is false for `RS[F₁₇, μ₁₆, 12]` at radius `3/16`.**

These are the parameters of `experiments/st20_ladder_L2.py`, where the measured
maximum list is `35`.  Here the same conclusion is reached by counting:
`2·17^16 = 167042·17^12` against `17^12·C(16,3)·16^3 = 2293760·17^12`.

Note `3/16 = 0.1875` is below the `L = 2` rung `(2/3)·δ_min = 0.2083` and above
the Johnson radius `1 − √(11/16) = 0.1708`, so this is a genuine point of the
open window — and the rung fails there. -/
theorem F17_not_isRung_two :
    ¬ IsRung (ZMod 17) F17.pts 12 2 (3 / 16) := by
  have hcard : F17.pts.card = 16 := F17_card
  obtain ⟨I, hI⟩ := exists_infoSet (L := F17.pts) (k := 12) (by rw [hcard]; norm_num)
  refine not_isRung_of_firstMoment (r := 3) I hI ?_ ?_
  · rw [hcard]; norm_num
  · rw [hcard]
    have hq : Fintype.card (ZMod 17) = 17 := ZMod.card 17
    rw [hq]
    norm_num [Nat.choose]

end Proxigap.Domain
