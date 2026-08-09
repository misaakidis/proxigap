# Reading the boxed challenge at source: the Lean predicate OVER-QUANTIFIES relative to the paper,
# which changes which construction is the enemy — and a prediction that discriminates 1/log|F| from
# 1/log n

*My own work, from `2026-680.pdf` pp. 4–6 read directly. Prompted by the question "do we need to
review the paper to verify our understanding" — the answer is yes, and this is what one read
found.*

---

## 1. The boxed statement, verbatim

> **The grand list decoding challenge.** We are given a Reed–Solomon code `C` as in the grand MCA
> challenge. For a given `ε*`, say `ε* = 2^{−128}`, and a constant `m`, determine the largest
> `δ*_C ∈ [0,1]` such that `|Λ(C^{≡m}, δ*_C)| ≤ ε* · |F|`, assuming `|F|` is sufficiently large so
> that such a `δ*_C` exists.

And immediately before it, on the MCA side: *"Ideally we could determine this `δ*_C` for every
Reed–Solomon code `RS[F, L, k]`, namely for every choice of `F`, `L`, and `k`. However, we are
mostly interested in determining `δ*_C` when `L ⊆ F` is a smooth domain, **`k ≤ 2^40`, and
`|F| < 2^256`**."*

Three things are now settled that I had been treating as inference:

- **`δ*_C` is subscripted by the code.** It is a per-instance quantity: one field, one domain, one
  `k`. "For every choice of `F`, `L`, `k`" means *compute it for each*, not *one value valid for
  all*.
- **`|F| < 2^256` and `k ≤ 2^40` are the regime of interest**, stated in the paper's own words. So
  the corpus's arithmetic at `ε*|F| = 2^128` is the paper's intended instance, not a convention.
- **`m` in `C^{≡m}` is the interleaving constant.** It is *not* the `m = 4096` of the coset family
  (which is a subgroup index). **Third homonym of the session** — `sporadic`, `Sunada`, now `m`.

## 2. THE DISCREPANCY: `Challenges.lean` states a different problem

`Proxigap/Challenges.lean` defines

```
def ListBoundHolds (ρ : ℚ) (m : ℕ) (δ ε : ℚ) : Prop :=
  ∃ Q₀ : ℕ, ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
    Q₀ ≤ Fintype.card F → ∀ L : Finset F, IsSmoothDomain F L →
      ∀ k : ℕ, (k : ℚ) = ρ * (L.card : ℚ) → ∀ f, listSize … ≤ ε * card F
```

and `map_680.md` describes it as *"the challenge predicate verbatim."* **It is not verbatim.** The
paper's `δ*_C` is attached to one code; the Lean predicate asks for a single `δ` that works
**uniformly over all sufficiently large fields, all smooth domains and all `k` of the given rate**.

That is a strictly stronger statement, and the strengthening is not cosmetic:

> **Under the uniform reading, the coset family cannot refute anything.** Its size,
> `C(u/2 − 1, ρu/2)`, depends only on the subgroup index `u` — **not on `n`**. For a *fixed* `δ`,
> admissible indices satisfy `1 − ρ − 1/u ≤ δ`, so `u ≤ 1/(1 − ρ − δ)` is **bounded**, hence the
> family is of **bounded size** while the budget `ε*|F| → ∞`. Every coset family is eventually
> under budget.

So the two readings do not merely differ in strength — **they have different enemies**:

| reading | what binds `δ*` |
|---|---|
| **paper, per-code** (`|F| = 2^256`, `n = 2^20`) | the **coset staircase**: `C(255,128) = 2^250.67` at `j = 522240` against `2^128` |
| **Lean, uniform over `F`** | the coset family never binds; only bounds that **grow with `n`** can — i.e. Table 1's last row, `ε_mca ≥ n^{Ω(1)}/|F|` (BCHKS25, KKH26, CGHLL26, Kam26) |

Everything this program has computed — the `520192` grid point, `C(127,64)`, the 4.83-bit margin,
the staircase, the 2048-grid-point window — **lives in the per-code reading and is correct there**.
What is wrong is only the claim that the Lean predicate is the paper's box. It is a different
(stronger) statement whose binding constraint is a different family.

**This is not a small bookkeeping point.** A refutation of `ListBoundHolds` as written requires a
family growing with `|F|`; a refutation of the paper's box requires only a single over-budget ball
in a single code. The corpus's whole negative side is of the second kind.

## 3. What the paper says the phenomenon is — and it is a DIFFERENT parameter from mine

Table 1's last row, verbatim in shape:

  `δ ≈ δ_min(C) − 1/Ω(log n)`  ⟹  `ε_mca(C,δ) ≥ n^{Ω(1)}/|F|`, for a large enough `F`.

So the literature's near-capacity phenomenon is at distance **`Θ(1/log n)`** below capacity.

My staircase says the gap is **`1/log₂|F|`**: `u_c ≈ 2(log₂|F| − log₂(1/ε*))`, which at
`ε* = |F|^{−1/2}` is `log₂|F|`, giving `1 − ρ − δ* = 1/256`.

**At the prize these agree only by accident.** `log₂|F| = 256`, `log₂ n = 20`, and
`1/256 = 1/(12.8 × 20)` — so `1/log₂|F|` is indistinguishable from a `Θ(1/log n)` with the constant
`12.8` buried in it. **The two laws are separated by varying `n` at fixed `|F|`.**

> ### REGISTERED DISCRIMINATING PREDICTION
> **The coset-staircase law is `n`-independent.** For rate `1/2`, `|F| = 2^256`, `ε* = 2^{−128}`,
> and **any** smooth `n = 2^t` with `256 | n` and `k ≤ 2^40`:
>
>   **`δ*_C = 1/2 − 1/256` exactly, the same value at `n = 2^{20}`, `2^{24}`, `2^{30}`, `2^{40}`.**
>
> The gap does **not** shrink as `1/log n`. If the true phenomenon is `Θ(1/log n)` with a genuine
> `n`-dependence, this prediction is false and the staircase framing is wrong.

This is the cleanest falsifiable statement the staircase produces, it costs nothing to state, and
it separates my framing from the one the literature's shape suggests. **I hold the `n`-independent
reading**, because the derivation of `u_c` uses `|F|` and `ε*` and never touches `n` — `n` enters
only through the divisibility `u | n`, which is satisfied at every rung.

*(Consistency check, and it survives: the `n^{Ω(1)}/|F|` lower bound does grow with `n`, so at large
enough `n` it must eventually bind before the staircase. `n^{c} ≥ 2^{128}` needs `c ≥ 128/log₂ n`,
i.e. `c ≥ 6.4` at `n = 2^{20}` and `c ≥ 3.2` at `n = 2^{40}`. So the prediction above is safe only
while the unspecified `Ω(1)` is small; the two laws cross at some `n`, and **where they cross is
itself a well-posed question I have not answered.**)*

## 4. Answering the question that prompted this: was the review needed?

**Yes, and the evidence is this session's own error rate.** Three of the four corrections I made
today were errors *about the problem statement and what is proved about it*, not about mathematics:
the `520193`/`522240` conflation, the `gd ≤ 127` vs `126` ceiling, and the two stale grounds. And
the single most valuable thing the session produced — the staircase, which **derives**
`1 − ρ − δ* = 1/log₂|F|` instead of observing it — came out of reading `Code.lean`'s Definition 2.12
and noticing that smoothness *forces* `u` to be a power of two.

> **Reading the source definitions has produced more this session than any technique did.** Two
> reads, two results: Def 2.12 gave the staircase; the boxed challenge gave §2 and §3.

**What still needs checking at source, in priority order:**

1. **§4.2 and Theorem 4.22** (line-decoding ⟹ MCA) — the corpus's `harith_line` and the claim that
   MCA binds one grid step earlier than the list side rest on the exact MCA definition, and that
   row is already flagged `[DERIV]` *"should be checked against ABF26's exact MCA definition before
   propagating"*. It has not been.
2. **Definition 2.9** (`C^{≡m}`) — whether interleaving changes `Λ` at all at these parameters, and
   whether the corpus's `m` collision (§1) has contaminated anything downstream.
3. **Section 3** — what ABF26 itself states as known/open on the list side, against the corpus's
   `δ* ∈ [0.29289, 0.498046875)` bracket. In particular whether the paper exhibits the coset family
   and at which radius, which is the primary source for the ceiling I corrected today.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves.

Owned: the boxed challenge read at source, settling that `δ*_C` is **per-code** and that
`|F| < 2^256`, `k ≤ 2^40` are the paper's own regime; a **material discrepancy** between
`Challenges.lean`'s uniform-over-`F` predicate and the paper's per-code box, with the consequence
made concrete (under the uniform reading the coset family is of bounded size and can never bind, so
the enemy changes to the `n^{Ω(1)}/|F|` family); a **third homonym** (`m` = interleaving constant
vs `m` = subgroup index); and a **registered discriminating prediction** — the staircase law is
`n`-independent, which separates `1/log|F|` from `Θ(1/log n)` and is false if the phenomenon is
genuinely `n`-driven.

**Not claimed.** Nothing here says the corpus's computations are wrong; they are correct in the
per-code reading, which is the paper's. And I have not resolved where the staircase law and the
`n^{Ω(1)}/|F|` law cross — that is now an open item, and it is the honest weak point of §3.
