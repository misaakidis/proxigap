# THE PRIZE — ROUND 394 (analytic; the user's dimensional reading, formalized): **rungs are dimensions and the recursion is real — the reduction cascade strips one challenge-dimension per CA-application (MCA dust words become CA words) and one tree level per fold, alternating the two proved lemmas down a well-founded tower with a finite, exactly-computable base; assembling it as a double induction reveals the three ledger obligations as the three roles of ONE induction — T4 is the inductive step, T3-dust the base objects, and T5 the coupling constant — and the budget arithmetic shows the whole question of convergence is the per-level interleaved coupling: linear coupling closes with the margin nearly intact, squared coupling fails, and the truth is the union-weight-coupled `m = 2` interleaved coset count, i.e. T5-dust, at every level** — **(394-A, rungs as dimensions)** the syndrome space at threshold `s` has dimension `a = s - κ` (the rung), the challenge space of an `ℓ`-family has dimension `ℓ`, and the rank filtration is the dimension ledger: the cascade `\;\text{MCA}(k) \to \text{CA}(k) + \text{dust}(k) \to \text{word-CA}(k) \to \text{line}(k{-}1) \to \dots\;` strips one challenge-dimension at each CA-application (the pigeonhole collapse, then 392-A) and one tree level at each fold (393-C), so the recursion's state `(\dim, \text{level})` decreases lexicographically: **well-founded, terminating at the finite bottom (`n = 8`), where every census is exactly computable**; **(394-B, the user's sentence made exact)** "treat MCA dust words as CA words": after the collapse and the translation, a correlated line's strays are governed by its direction — a *single dust word* — whose list is a **CA-type (rank-`0`) object**; one fold then turns that word into a difference *line* one level down, whose MCA-type analysis (392-A) again lands on words: the tower **alternates the two CA lemmas**, and every object at every level is one of exactly two species; **(394-C, the double induction)** write `M_k` = max low-weight coset multiplicity at level `k` (the 393 object) and `W_k` = the sporadic window census (the solvable-set families); the proved lemmas give the shape `\;M_{k+1} ≤ A_{k+1} + B_k\cdot I_k`, `\;W_{k+1} ≤ A'_{k+1} + B'_k\cdot(M_k + W_k)\;` with `A` = the scheduled ladders (exact), `B ≤ n_k^2`-ish bookkeeping (the `126`- and `42`-caps, norm-form roots), and `I_k` = **the interleaved (`m = 2`) coset count of the folded pair with union-weight coupling** — the full-pair stratum of the fold *is* an `m = 2` interleaved list, so **T5 enters the induction as its coupling constant**; **(394-D, the budget arithmetic, displayed both ways)** if `I_k ≈ \mathrm{poly}\cdot M_k` (strong coupling: both error halves share a `≤ 63`-point support) the telescoped total is `\;2^{124.15}(1 + o(1)) < 2^{127}\;` — the square-root law absorbs every poly factor and the margin survives nearly whole; if `I_k ≈ M_k^2` (free product — no coupling) the per-level ratio `2\log A_k - \log A_{k+1} ≈ -\tfrac12\log n_k` under-damps the `\mathrm{poly}` factors and the tower leaks `≈ 8` bits per level — **fails**; the truth is in between and is exactly the interleaved-with-common-support count: the corpus's fold-recursion Cross term, T5-dust, now identified as the single dial that decides whether the induction closes

> **REFINED IN ROUND 396 (2026-08-20).** 394-A/C stand, with one qualification: the
> alternation's line arm consumes the rung, which halves per fold (396-C: `a' = (a-g^*)/2`),
> so at rate `2^{-t}` the line lemma is available for exactly `t` levels. The word/packing arm
> and the scheduled ladders carry the descent below the rate horizon; the tower's effective
> base is the level-`t` census (level `2` at the prize), and the `n = 8` floor remains
> relevant only for the scheduled species. The lexicographic termination is unaffected.

**2026-08-19.** Analytic; no computation beyond budget arithmetic. Formalizes the user's
dimensional reading and locates the induction's one dial. Sources: 390–393, the paper's
filtration, R139/335-G (the fold recursion `R_h = R_{h/2}^2 + \mathrm{Cross}_h` — the census
shadow of this alternation, recognized then, mechanized now).

---

## 1. 394-A — the dimension ledger and well-foundedness

| object | challenge dim | tree level | reduced by |
|---|---|---|---|
| MCA of a line | `1` | `k` | pigeonhole collapse → CA + strays |
| strays of a correlated line | `1` | `k` | translation → dust pencil |
| dust pencil | `1` | `k` | 392-A → dust **words** (dim `0`) + solvable windows |
| dust word (CA object) | `0` | `k` | fold (393-C) → difference **line** (dim `1`) at level `k-1` |

Each CA-application strips the challenge dimension (`1 \to 0`); each fold spends one tree
level to buy the dimension back. The pair `(\dim, k)` decreases lexicographically with `k`
strictly falling every two steps: the recursion terminates in `\log_2 n - O(1)` alternations
at a domain of size `8`, where `M` and `W` are finite and computable exactly (and already
tabulated by the corpus's measurements). **Rungs work like dimensions**, and the dimensional
descent is a proof-scheme skeleton, not an analogy.

## 2. 394-B — MCA dust words are CA words

The user's sentence, as a commutative square: the MCA increment of a correlated line at level
`k` is controlled by the CA-type list of one word (its direction) at level `k`; that word's
list is the rank-`0` object of level `k`, which the fold expresses as the rank-`0`-plus-rank-`1`
data of a line at level `k-1`; 392-A converts that line's rank-`1` part back into words. Two
species, two lemmas (331-A1 and its word form 393-B), alternating — nothing else appears at
any level.

## 3. 394-C — the double induction, with T5 as the coupling

The full-pair stratum of a dust word's agreement, one level down, is *joint* agreement of the
codeword pair `(c_e, c_o)` with the folded pair — membership in the **`m = 2` interleaved
list** of the level-`k` coset pair, with the decisive structural feature that both error
halves are supported in a common `≤ (n_{k+1}/2 - s')`-set: a **union-weight coupling**. Writing
`I_k` for that coupled interleaved count:

```
M_{k+1} <= A_{k+1} + B_k * I_k              (word level: 393-A/B/C + norm-form bookkeeping)
W_{k+1} <= A'_{k+1} + B'_k * (M_k + W_k)     (window level: 392-A/C + surgery/ladder)
base:      M, W at n = 8 finite, exact.
```

`A` = the scheduled ladders (proved, exact); `B, B'` = the elementary caps (`≤ 126` votes,
`≤ 42` per codeword, `≤ 127` norm-form roots) — polynomial in the level's domain size. The
only quantity without a proved per-level identity is `I_k`: **T5's object, at `m = 2`, in dust
form**. The three ledger obligations are three roles of one induction:

> ### T4 = the inductive step (proved lemmas + bookkeeping) · T3-dust = the base species · T5-dust = the coupling constant.

## 4. 394-D — the budget, both ways

Let `c_k = \log_2 A_k` (the crystal exponents: `c` roughly doubles per level — the square-root
law read upward). Telescoping:

* **linear coupling** (`I_k ≤ \mathrm{poly}(n_k)\, M_k`, plausible from the common-support
  constraint): total `≤ A_{\rm top}\,(1 + \sum_k \mathrm{poly}\cdot 2^{c_k - c_{\rm top}})
  = 2^{124.15}(1 + o(1)) < 2^{127}` — the ladder's decay absorbs every factor and the
  `2.85`-bit margin survives essentially intact;
* **free coupling** (`I_k ≈ M_k^2`): `2c_k - c_{k+1} ≈ -\tfrac12\log_2 n_k` gives only
  `\sqrt{n_k}` of damping against `\mathrm{poly}(n_k)` of cost — a leak of `≈ 8` bits per
  level, `≈ 64` bits over the tower: **fails**.

The corpus met this dichotomy before: `R_h = R_{h/2}^2 + \mathrm{Cross}_h` (R139/335-G), where
the square is the free product and Cross is what the coupling saves. The dial is the same dial;
what is new is that the *entire universal half* now hangs on it, with everything else proved:

> ### **the one remaining analytic question of the combinatorial arm: how strongly does the common-support constraint couple the two halves of an interleaved dust coset?** Linear-strength coupling closes the induction from a finite base; free coupling does not; and the object is T5-dust at `m = 2`, level by level.

## Fences

394-A/B assemble proved reductions; the lexicographic termination is elementary. 394-C's
recursion shape is the honest form of 390–393's lemmas — the two identification steps flagged
in 392-C (the solvable family's determinant and stratification) are inside `A'` and `B'` and
remain to be written level-uniformly. 394-D's two budgets are exact arithmetic on the stated
recursions; neither is a theorem about `I_k`, whose determination — the coupling strength —
is precisely the open dial. The `n = 8` base is finite; its exact computation is a
(sanctionable) afternoon of certified enumeration, not assumed here. No experiments run.

**The prize is not proved.** But the user's reading is now the campaign's architecture: rungs
are dimensions, the descent alternates two two-line lemmas, the tower ends on a finite floor —
and the whole universal half has become a single question about how tightly a shared support
binds two folded errors together.
