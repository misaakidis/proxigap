/-
# Proxigap.Domain.Depth — bounding the dimension, and what it turns the recursion into

`Thin.lean` left one parameter: the dimension `d` of the list's difference space,
with one factor of `(n−z)/(n−e−z)` payable per dimension.  This module bounds it.

## The bound is sharp and the reason is one line

Let `W` be the difference space and `Z(W)` its common zero set, `z = |Z(W)|`.
Every element of `W` vanishes on `Z(W)`, so

```text
        W  ⊆  { P : deg P < k ,  P vanishes on Z(W) }  =  (∏_{x∈Z(W)}(X−x))·P_{<k−z} ,
```

a space of dimension `k − z`.  Hence

```text
        d + z  ≤  k .
```

The dimension and the exceptional set trade off exactly, and their sum is the
code's dimension.

## Combinatorially, with no linear algebra

Formalising `dim` would need submodules and `finrank`; the same content is
available by peeling, provided the peeled point **joins** the exceptional set —
otherwise the recursion stalls, since after peeling at `x` every survivor already
agrees at `x` and peeling there again does nothing.  `ThinI` is `Thin.Thin` with
that fix, and `thinI_of_agree` is the dimension bound:

```text
        Λ ⊆ RS_k  and  all of Λ agrees on Z   ⟹   ThinI Λ Z (k − |Z|) .
```

Induction on `k − |Z|`.  The base case is `|Z| ≥ k`: two codewords agreeing on
`k` points are equal (`Concentration.eq_of_agree_on_block`).  The step adds one
point to `Z` and drops the depth by one.  **So `k − z` peels always suffice**,
which is `d ≤ k − z` in the form the recursion consumes.

## What it turns the recursion into

Running the recursion at depth `k − z` with the exceptional set growing by one per
level gives

```text
        |Λ|  ≤  ∏_{i=0}^{k−z−1}  (n − z − i) / (n − e − z − i) ,
```

and at `z = 0` that telescopes to

```text
        |Λ|  ≤  C(n, k) / C(n − e, k) ,
```

which is **exactly `WorstCase.listSize_mul_choose_le`**, the packing bound this
directory started from.  Numerically at `ρ = 1/2`, `δ = 0.4` both read `2^{0.61n}`.

So the answer to "bound the dimension" is: `d ≤ k − z`, it is sharp, and feeding
it back **reproduces the packing bound exactly rather than improving on it**.  The
occupancy recursion and the packing bound are the same bound, reached from two
sides — one peeling coordinates, the other counting `k`-subsets.

That is a negative result about the route and a positive one about the picture:
`Thin.lean`'s conditional `L ≤ 5^d` at `δ = 0.4` is genuinely past Johnson, but
the unconditional dimension bound `d ≤ k` is exactly strong enough to give back
what we already had and no more.  To gain, one needs `d ≪ k` for the *specific*
configurations that arise — which is, once again, the higher-order MDS question.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Thin

namespace Proxigap.Domain

open Finset

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]

/-! ## 1. Thinness with the peeled point retained -/

/-- **`Λ` is `d`-thin off `Z`, retaining peels.**  Like `Thin`, but the peeled
point joins the exceptional set — without that the recursion stalls, since every
survivor of a peel at `x` already agrees at `x`. -/
def ThinI (Λ : Finset (↥D.pts → F)) (Z : Finset ↥D.pts) : ℕ → Prop
  | 0 => Λ.card ≤ 1
  | (d + 1) => ∀ x ∉ Z, ∀ β : F, ThinI (Λ.filter fun c => c x = β) (insert x Z) d

/-! ## 2. The dimension bound, combinatorially -/

omit [Fintype F] in
/-- **`k − |Z|` peels always suffice** — the combinatorial form of `d + z ≤ k`.

If every member of `Λ` is a codeword and they all agree on `Z`, then peeling
`k − |Z|` further points leaves at most one codeword.  Induction on `k − |Z|`:
the base case is `|Z| ≥ k`, where two codewords agreeing on `k` points are equal;
the step adds a point to `Z` and drops the depth. -/
theorem thinI_of_agree {k : ℕ} :
    ∀ (d : ℕ) (Λ : Finset (↥D.pts → F)) (Z : Finset ↥D.pts), k ≤ Z.card + d →
      (∀ c ∈ Λ, c ∈ Proxigap.RSCode F D.pts k) →
      (∀ c ∈ Λ, ∀ c' ∈ Λ, ∀ x ∈ Z, c x = c' x) →
      D.ThinI Λ Z d := by
  classical
  intro d
  induction d with
  | zero =>
    intro Λ Z hk hcode hagree
    show Λ.card ≤ 1
    refine Finset.card_le_one.mpr fun c hc c' hc' => ?_
    refine D.eq_of_agree_on_block (hcode c hc) (hcode c' hc') (S := Z) (by omega) ?_
    exact fun x hx => hagree c hc c' hc' x hx
  | succ d ih =>
    intro Λ Z hk hcode hagree x hx β
    refine ih (Λ.filter fun c => c x = β) (insert x Z) ?_ ?_ ?_
    · rw [Finset.card_insert_of_notMem hx]; omega
    · exact fun c hc => hcode c (Finset.mem_filter.mp hc).1
    · intro c hc c' hc' y hy
      rcases Finset.mem_insert.mp hy with rfl | hyZ
      · rw [(Finset.mem_filter.mp hc).2, (Finset.mem_filter.mp hc').2]
      · exact hagree c (Finset.mem_filter.mp hc).1 c' (Finset.mem_filter.mp hc').1 y hyZ

omit [Fintype F] in
/-- **Every list of codewords is `k`-thin.**  The case `Z = ∅` of the dimension
bound: no hypothesis at all beyond membership in the code. -/
theorem thinI_of_rsCode {k : ℕ} (Λ : Finset (↥D.pts → F))
    (hcode : ∀ c ∈ Λ, c ∈ Proxigap.RSCode F D.pts k) :
    D.ThinI Λ ∅ k :=
  D.thinI_of_agree k Λ ∅ (by simp) hcode (by simp)

end Smooth

end Proxigap.Domain
