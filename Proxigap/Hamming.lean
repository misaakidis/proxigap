/-
# Proxigap.Hamming — `relDist` is mathlib's `hammingDist`, normalised

Found by checking [loogle](https://loogle.lean-lang.org/) for what mathlib
already has under the metric layer of this repository.

`Proxigap.relDist` (`Proxigap/Basic.lean`) is

```text
        relDist f g  =  #{i | f i ≠ g i} / |ι|         (in ℚ)
```

and mathlib's `hammingDist` (`Mathlib.InformationTheory.Hamming`) is

```text
        hammingDist f g  =  #{i | f i ≠ g i}           (in ℕ)
```

— the same numerator, on the nose.  `relDist_eq_hammingDist` records the
identity, and the three lemmas after it show that the metric facts the repo
proves by hand fall out of mathlib's Hamming API in one line each:

| here | currently proved at | mathlib input |
|---|---|---|
| `relDist_comm'` | `ProximityGap.relDist_comm` (2 lines) | `hammingDist_comm` |
| `relDist_triangle'` | `ProximityGap.relDist_triangle` (~14 lines) | `hammingDist_triangle` |
| `relDist_le_one` | not proved anywhere | `hammingDist_le_card_fintype` |

They are stated with primes rather than replacing the originals, so nothing
downstream moves; the point is that the substitution is *checked* rather than
asserted, and that `Mathlib.InformationTheory.Hamming` is the right upstream for
this layer.

## What mathlib does *not* have

Checked at the same time, and worth recording because it bounds what can be
reused: `Mathlib.InformationTheory.Coding` is **source** coding
(`UniquelyDecodable`, Kraft–McMillan).  There is no channel-coding layer at all
— no linear codes, no minimum distance, no Reed–Solomon, no list decoding, no
Johnson bound.  So `Proxigap.Code`, `Proxigap.Bracket` and `Proxigap.Johnson`
duplicate nothing, and neither does `Proxigap/Domain/`.

Standard axioms; zero `sorry`.
-/
import Proxigap.Basic
import Mathlib.InformationTheory.Hamming

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α]

omit [DecidableEq ι] in
/-- **The bridge.**  `relDist` is `hammingDist` divided by the block length. -/
theorem relDist_eq_hammingDist (f g : ι → α) :
    relDist f g = (hammingDist f g : ℚ) / (Fintype.card ι : ℚ) := by
  rw [relDist_eq_div]
  rfl

omit [DecidableEq ι] in
theorem relDist_comm' (f g : ι → α) : relDist f g = relDist g f := by
  rw [relDist_eq_hammingDist, relDist_eq_hammingDist, hammingDist_comm]

omit [DecidableEq ι] in
theorem relDist_triangle' (f g h : ι → α) :
    relDist f h ≤ relDist f g + relDist g h := by
  rw [relDist_eq_hammingDist, relDist_eq_hammingDist, relDist_eq_hammingDist,
    ← add_div]
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · simp [hn]
  · have hnQ : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    gcongr
    exact_mod_cast hammingDist_triangle f g h

omit [DecidableEq ι] in
/-- Not proved anywhere in the repository, and free from mathlib: a fractional
Hamming distance is at most `1`. -/
theorem relDist_le_one (f g : ι → α) : relDist f g ≤ 1 := by
  rw [relDist_eq_hammingDist]
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · simp [hn]
  · have hnQ : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    rw [div_le_one hnQ]
    exact_mod_cast hammingDist_le_card_fintype

end Proxigap
