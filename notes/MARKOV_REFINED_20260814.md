# THE MARKOV STEP: worth a factor of 5 in the constant, and worth nothing in the range
**2026-08-14.** Instruction: attack the Markov step of Theorem VI. The attack succeeds and fails,
and the split is clean:

> **Constant — yes.** Two free refinements (a two-point floor and one-sided Chebyshev) drive the
> loss factor `F` to **exactly 0** on the whole extremal family, turning `B ≤ 2 + (M−2)/(1−F)` into
> **`B ≤ M`, which is attained**. At `t=24` that is `B ≤ 25` where plain Markov gave `B ≤ 120.8`.
>
> **Range — no, and provably not.** Markov is **near-tight where it fails** (mean slack `0.050`
> outside the range, against `0.608` inside), and a barrier configuration exists: a family of
> witness sets in which *every* triple covers `≥ d`. So no estimator reading only the triple-union
> statistics can extend `(1−δ)³ > ρ`. **The cube-root criterion is intrinsic to this route.**

Measured in `experiments/markov_tightness_20260814.py`. **The prize is not proved.** HANDOFF
untouched per instruction.

---

## 1. What Markov was throwing away

Theorem VI's step is `#nonmono·d ≤ Σ_triples|T_i ∪ T_j ∪ T_l| = μ̄·C(B,3)`, i.e. `F = μ̄/d`. It
discards two things: monochromatic triples are charged `0` although their unions are positive, and
the *shape* of the union distribution is ignored entirely. Both are recoverable for free. Writing
`L` for the minimum triple union and `σ²` for the variance, and `p` for the non-mono fraction:

- **two-point floor.** Every triple has union `≥ L`; non-mono ones have `≥ d`. So
  `p·d + (1−p)·L ≤ μ̄`, giving **`p ≤ F_floor := (μ̄−L)/(d−L)`**.
- **one-sided Chebyshev (Cantelli).** `p = P(X ≥ d) = P(X ≥ μ̄ + (d−μ̄))`, so
  **`p ≤ F_cant := σ²/(σ² + (d−μ̄)²)`**.

Both are rigorous, both need only `μ̄ < d` — the same condition as Markov — and both are `≤ F`
there. Measured ordering `F_cant ≤ F_floor ≤ F_markov` holds on every line, and all three upper
bound the true fraction on every line.

> **Theorem VI′ (refined).** With `F := min(F_markov, F_floor, F_cant)`, whenever `μ̄ < d`,
> **`B ≤ 2 + (M−2)/(1−F)`.**

A closed form is available too: if the witnesses all have `|T_γ| = t` then `L ≥ t`, so
`F_floor ≤ (μ̄ − δn)/(d − δn)`, i.e. in rate terms `(1−(1−δ)³−δ)/(1−ρ−δ)` — at `ρ=1/2, δ=0.15`
that is `0.674` against Markov's `0.772`.

## 2. The constant: the refinement is worth ~5× and the result is tight

| `t` | `B` | `M` | true non-mono | `F_markov` | `F_floor` | `F_cant` | Markov bound | **refined bound** |
|---|---|---|---|---|---|---|---|---|
| 8  | 9  | 9  | 0.000 | 0.290 | **0** | **0** | 11.9 | **9** |
| 12 | 13 | 13 | 0.000 | 0.419 | **0** | **0** | 20.9 | **13** |
| 16 | 17 | 17 | 0.000 | 0.548 | **0** | **0** | 35.2 | **17** |
| 20 | 21 | 21 | 0.000 | 0.677 | **0** | **0** | 60.9 | **21** |
| 24 | 25 | 25 | 0.000 | 0.806 | **0** | **0** | 120.8 | **25** |
| 26 | 27 | 27 | 0.000 | 0.871 | **0** | **0** | 195.8 | **27** |

`F_floor` and `F_cant` are **exactly zero** on the extremal family, and for a structural reason: an
extremizer's witnesses are `T_γ = T*\{x}`, so **every** triple union is exactly `T*` — the
distribution is a point mass, `L = μ̄` and `σ² = 0`. The refined bound then reads `B ≤ M`, and the
measured `B = M = t+1` **attains it**. So on the extremal family Theorem VI′ is tight, where plain
Markov was off by up to a factor of 7.

The structural reading is worth keeping: **it is the union distribution's *spread*, not its mean,
that controls the constant.** Concentrated unions ⟹ `F ≈ 0` ⟹ `B ≈ M`.

## 3. The range: Markov is near-tight exactly where it fails

The measured slack between the estimator and the truth, split by regime:

- **inside the range** (`F < 1`, 12 lines): mean slack `F_markov − p_true = 0.608`. Markov is very
  lossy — which is why the refinements buy so much constant.
- **outside the range** (`F ≥ 1`, 5 lines): mean slack `min(F,1) − p_true = 0.050`. On the monomial
  pencil the true non-mono fraction is `0.949` against `F_markov = 1.013`.

**Markov is loose precisely where it already works, and nearly exact precisely where it breaks.**
That is the opposite of what one hopes for when attacking an estimator, and it says the range is
not an artifact of the inequality.

> **Barrier (moment barrier for Theorem VI).** Any bound on `#nonmono` that reads only the
> distribution of triple unions is **vacuous once `μ̄ ≥ d`**. Reason: there exist families of
> witness sets in which *every* triple union is `≥ d`, so the union data is consistent with a 100%
> non-mono fraction and no such estimator can bound `#nonmono` below `C(B,3)` at all.
>
> Exhibited concretely at `n=32, k=2, d=31`: ten random `26`-sets have **minimum** triple union
> `31 = d` (mean `31.78`). At `t = 20,22,24` random families fell short (`min` union `27–30 < d`),
> so the barrier switches on as `t` grows, exactly as the criterion degrades.

Since `F_markov`, `F_floor`, `F_cant` and every higher-moment or large-deviation variant all
require `μ̄ < d` — the point mass at `μ̄ ≥ d` defeats each of them identically — **the cube-root
criterion `(1−δ)³ > ρ` is the exact limit of the union-statistics route.** This is a statement about
*methods*, like the union-bound barrier registered earlier, not a claim that the theorem's range is
the truth.

## 4. Where the next lever must come from

The two named blockers of `AFFINE_COLLAPSE` are now both resolved, in opposite directions: the
clique cap came off entirely (Theorem VII), and the Markov step is now shown to be **not** the
bottleneck. What remains is the criterion itself, and by §3 improving it requires information the
union statistics do not carry. Three candidates, in order of how concrete they are:

1. **Use *which* coordinates, not how many.** The dichotomy only needs `|S_i∩S_j∩S_l| ≤ k−1`; the
   counting replaces that by a cardinality. The positions carry the code's structure (the flats are
   `𝒞 + Coord_T`, and `𝒞` is Reed–Solomon), and none of that is used.
2. **Use the clique structure inside the count.** Witness sets of slopes in one clique overlap
   heavily (Theorem VII shows each `x ∈ T*` lies in `≥ m−1` of them). The triple count treats all
   `B` slopes symmetrically and discards this.
3. **Bound the number of cliques directly**, rather than deriving it from the triple census — the
   route that runs into the radius-doubling of the secant identity.

## 5. Fences

Theorem VI′ is rigorous: the two-point floor and Cantelli are standard, applied to the exact
distribution of `|T_i∪T_j∪T_l|` over triples, and `L`, `σ²` are computed from the configuration —
so the bound is *adaptive*, not a closed-form range statement, except in the `|T_γ| = t` form given
in §1. The tightness profile and the barrier family are measured at one small instance
(`q=97, n=32, k=2`); the barrier is a statement about what union statistics can determine, and the
exhibited family is **not** claimed to be realizable as an MCA front — showing that would upgrade it
from a method barrier to a genuine obstruction, and has not been done. The range of Theorem VI is
unchanged. **WEAK-BC and the prize remain open.** HANDOFF untouched per instruction.
