/-
# Proxigap.Domain.DualSweep — every bound, run at `min(m, n−m)`

Every upper bound in this directory is proved **at a parameter point**, and
`Duality.lambdaMax_compl` (`Λ_max(m,w) = Λ_max(n−m,w)`) is a free symmetry of
that parameter space.  So each one has a complementary form, obtained by one
rewrite.  `WorstCase.lambdaMax_mul_choose_le_compl` found that the packing bound
gains more than a factor two in the exponent this way; this module completes the
sweep and records which bounds gain and which cannot.

## The dichotomy

A bound gains from duality exactly when it is **not already symmetric** under
`m ↦ n − m`.  Three of the directory's bounds are symmetric, and provably so:

| bound | dual | verdict |
|---|---|---|
| `Averaging.lambdaMax_le_choose` — `Λ_max ≤ C(n,m)` | `C(n, n−m)` | `choose_self_dual`: **equal**, no gain |
| `Energy.choose_le_lambdaMax_mul` — `C(n,m) ≤ Λ_max·\|F\|^w` | `C(n, n−m)` | same identity, no gain |
| `Condensate.choose_le_lambdaMax` — `C(B,t) ≤ Λ_max(t·d,w)` | `C(B, B−t) ≤ Λ_max((B−t)d, w)` | `condensate_self_dual`: **equal**, no gain |

All three are `Nat.choose_symm`.  That is the reason packing gained and counting
did not: the counting bound is a binomial coefficient in `m`, the packing bound
is a *ratio* of two, and the ratio is not symmetric.

The asymmetric ones all gain:

| bound | complementary form |
|---|---|
| packing (`WorstCase`) | `lambdaMax_mul_choose_le_compl` — up to 828 bits at the Johnson edge |
| `t`-block (`Averaging`) | `lambdaMax_le_tblock_compl` |
| `IT.INJECTIVITY` (`Elimination`) | `lambdaMax_le_injectivity_compl` — the hypothesis weakens |
| syndrome injectivity (`Moment`) | `lambdaMax_le_one_compl`, `lambdaMax_le_one_of_min_le` |
| seed sandwich (`Sandwich`) | `lambdaMax_le_seedMaxOn_compl` — a *different residue class* of seed sizes |

## The one worth naming

`lambdaMax_le_one_of_min_le`: `E_w` is injective on `m`-subsets whenever
`min(m, n−m) ≤ w`, not merely `m ≤ w`.  **The fibres are singletons at both ends
of the range.**  `IT.INJECTIVITY`'s core fact was only ever stated at the bottom
end; the top end is the same theorem read through complementation, and it costs
one rewrite.

For the injectivity bound proper the gain is in the *hypothesis*, not the value:
`lambdaMax_le_injectivity` needs `m < (w+1)·B`, and the dual needs
`n − m < (w+1)·B`, so the bound becomes available in a second window at high
agreement where it previously said nothing.  (It is the `t = 1` case of
`Averaging.lambdaMax_le_tblock_compl`, recorded separately because nobody
looking for `IT.INJECTIVITY` would find it there.)

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.WorstCase
import Proxigap.Domain.Averaging
import Proxigap.Domain.Sandwich
import Proxigap.Domain.Moment

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. What duality cannot improve -/

omit [DecidableEq F] in
/-- **The counting bound is self-dual.**  `Λ_max(m,w) ≤ C(n,m)`
(`Averaging.lambdaMax_le_choose`) and the capacity lower bound
`C(n,m) ≤ Λ_max(m,w)·|F|^w` (`Energy.choose_le_lambdaMax_mul`) both have
`C(n,m)` on the free side, and `C(n, n−m) = C(n,m)`.  Duality buys nothing
there. -/
theorem choose_self_dual {m : ℕ} (hm : m ≤ D.n) :
    D.n.choose (D.n - m) = D.n.choose m := Nat.choose_symm hm

omit [DecidableEq F] in
/-- **The condensate is self-dual.**  Complementing a union of `t` blocks gives
a union of the other `B − t`, and `C(B, B−t) = C(B, t)`.  So
`Condensate.choose_le_lambdaMax` at `t` and at `B − t` are the same statement
seen through `lambdaMax_compl`. -/
theorem condensate_self_dual {d t : ℕ} (hd : d ∣ D.n) (ht : t ≤ D.blockCount d) :
    D.n - t * d = (D.blockCount d - t) * d ∧
      (D.blockCount d).choose (D.blockCount d - t) = (D.blockCount d).choose t := by
  refine ⟨?_, Nat.choose_symm ht⟩
  rw [← D.blockCount_mul hd, ← Nat.sub_mul]

/-! ## 2. Syndrome injectivity holds at both ends -/

/-- **The dual of `Ew_inj_of_card_le`.**  `E_w` separates `m`-subsets whenever
the *complement* is small: `n − m ≤ w` forces `Λ_max(m,w) ≤ 1`. -/
theorem lambdaMax_le_one_compl [Fintype F] {m w : ℕ}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hw : w < D.n) (hm : m ≤ D.n) (hcompl : D.n - m ≤ w) :
    D.lambdaMax m w ≤ 1 := by
  rw [← D.lambdaMax_compl hw hm]
  exact D.lambdaMax_le_one hchar hcompl

/-- **Fibres are singletons at both ends of the range.**

```text
        min(m, n − m) ≤ w        ⟹        Λ_max(m, w) ≤ 1 .
```

`IT.INJECTIVITY`'s core fact was only ever stated at the bottom end.  The top
end is the same theorem read through complementation. -/
theorem lambdaMax_le_one_of_min_le [Fintype F] {m w : ℕ}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hw : w < D.n) (hm : m ≤ D.n) (h : min m (D.n - m) ≤ w) :
    D.lambdaMax m w ≤ 1 := by
  rcases le_total m (D.n - m) with hle | hle
  · exact D.lambdaMax_le_one hchar (by omega)
  · exact D.lambdaMax_le_one_compl hchar hw hm (by omega)

/-! ## 3. The injectivity bound, at high agreement -/

/-- **`IT.INJECTIVITY` in its second window.**  The bound `B·2^{(B−1)d}` does not
depend on `m`; only its occupancy hypothesis does.  Duality replaces `m` by
`n − m` there, so the bound applies at *high* agreement as well as low.

This is `Averaging.lambdaMax_le_tblock_compl` at `t = 1`, stated separately
because nobody looking for `IT.INJECTIVITY` would find it there. -/
theorem lambdaMax_le_injectivity_compl [Fintype F] {d w m : ℕ}
    (hd : d ∣ D.n) (hd0 : 0 < d)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hw : w < D.n) (hm : m ≤ D.n)
    (hocc : D.n - m < (w + 1) * D.blockCount d) :
    D.lambdaMax m w ≤ D.blockCount d * 2 ^ ((D.blockCount d - 1) * d) := by
  rw [← D.lambdaMax_compl hw hm]
  exact D.lambdaMax_le_injectivity hd hd0 hchar hocc

/-! ## 4. The seed sandwich, on the other residue class -/

/-- **The sandwich, dualised.**  `Sandwich.lambdaMax_le_seedMaxOn` takes the sup
of `Ψ(d, s, w)` over seed sizes `s ≡ m (mod d)`.  Since `d ∣ n`, the complement
sits in the class `s ≡ −m (mod d)`, which is a **different class** unless
`2m ≡ 0 (mod d)`.  So this is a genuinely different bound and one may take the
minimum of the two.

**Neither form dominates** — this one is a genuine `min`, unlike packing.
Measured at `n = 16, w = 2, d₀ = 4` (`experiments/seed_sandwich_slack.py`): at
`p = 97` and `p = 193` the dual is strictly better at `m ∈ {3,7,11,15}` (at
`m = 7`: class `{3,7,11,15}` has `Ψ = 5`, class `{1,5,9,13}` has `Ψ = 4`, so
`64` against `80`) and strictly worse at `m ∈ {1,5,9,13}`; at `p = 113` and at
`w = 4` the two classes tie everywhere. -/
theorem lambdaMax_le_seedMaxOn_compl [Fintype F] {d w m : ℕ}
    (hd : d ∣ D.n) (hwd : w < d) (hw : w < D.n) (hm : m ≤ D.n) :
    D.lambdaMax m w ≤ 2 ^ D.blockCount d * D.seedMaxOn d w (D.n - m) := by
  rw [← D.lambdaMax_compl hw hm]
  exact D.lambdaMax_le_seedMaxOn hd hwd (by omega)

end Smooth

end Proxigap.Domain
