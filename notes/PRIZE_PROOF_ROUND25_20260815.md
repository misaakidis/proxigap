# THE PRIZE, RIGOROUSLY — ROUND 25: bad locators are not aligned, and two routes close
**2026-08-15.** First harvest from the structure instrument
(`experiments/prize_overnight_structure_20260815.py`, 6 processes, 8 h; 308+ of 424 jobs at the
time of writing, `notes/data_prize_structure.jsonl`). The `profile` probe answers the question
Rounds 23 and 24 both hinged on.

> **The prize is not proved, and two live routes close.** The instrument's alignment probe returns
> a clean negative: **bad locators are statistically indistinguishable from random `t`-subsets in
> their fold profile**, with a *marginally anti*-aligned bias of at most `0.08` cosets out of
> `7–13`. There is no tower structure in the generic sector's witnesses to exploit — which removes
> the structural hope behind Round 23's **W3 selection route** and Round 24's **T5 degree
> conjecture**. What it does confirm is the model: the generic sector's witnesses behave exactly
> as the entropy floor assumes.

`HANDOFF.md` untouched per instruction.

---

## 1. The measurement

For each bad slope the instrument records the witness `U` and its **fold profile**
`m_j := #{distinct 2^j-th powers of U} = #{cosets of μ_{2^j} met by U}` (Round 20 T3: `m_j` is the
degree of the squarefree part of `S^j(Λ_U)`, so `m_j` small = flat = aligned; `m_0 = t`, `m_ν = 1`).
It records the same for a matched sample of uniformly random `t`-subsets.

Over **30 cells with ≥ 500 bad locators each** (`n = 16`, `k ∈ {2,4,8}`, `σ ∈ {1,2,3,4}`,
`q ∈ {97,113,193,241,257}`), the difference `bad − random` per level:

| level `j` | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| mean difference | `+0.0000` | **`+0.0772`** | `+0.0218` | `+0.0003` | `+0.0000` |
| s.d. over cells | `0.0000` | `0.1304` | `0.0417` | `0.0016` | `0.0000` |

against profile values of `7.0–7.8` at `j=1` and `3.9–4.0` at `j=2`. In relative terms the bias is
`+0.7%` at `j=1`, `+1.3%` at `j=2`, and zero elsewhere.

> **Reading.** Aligned would mean *smaller* `m_j`. The bias is **positive**: bad locators are, if
> anything, very slightly *less* aligned than random ones — plausibly because a witness containing
> an antipodal pair is more likely to be jointly explained and hence excluded. Either way the
> effect is under 1.3% and the conclusion is the same:
>
> > **In the generic sector the witness sets carry no tower structure.**

## 2. What this closes

**Round 23's W3 (the selection route).** W3 gives `B ≤ n·d/t = 2190` *if* a witness can be chosen
with coefficients polynomial of degree `≤ d` in `γ`. Its plausibility rested on the witness family
being constrained. It is not: the witnesses are distributed like random `t`-subsets, so there is no
structural reason for an algebraic selection to exist, and no candidate for one. **W3 is not
refuted — it is unsupported, and there is now positive evidence against its hypothesis.**

**Round 24's T5 (the degree conjecture).** `B ≤ deg(V)·(expected)` would follow from `Div_t ∩ V`
being no larger than a Bezout count. The natural way to prove that is to show the intersection is
forced onto structured configurations; the measurement says the intersection is *unstructured*.
T5 survives only as a statement about the *variety* `V`, with no help from the arithmetic of
`Div_t`.

**What it confirms.** The entropy floor's derivation assumes the witnesses behave like random
`t`-subsets. That assumption is now measured, not assumed, across five primes and four surpluses.
The five-term model's generic term is on firm ground; the structured terms remain exactly the two
functors.

## 3. Where that leaves the programme

Every technique the season has generated is now closed or unsupported:

| class | status |
|---|---|
| LP / weight enumerators (R15) | closed — `B` is not a function of `A_w(W)` |
| moments / union bound (R18) | closed — needs `b + log₂C(n,t) ≤ 0`, false always |
| pairwise / Johnson / gcd (R19 S2) | closed — needs `m ≥ √(kn)` |
| Fourier / equidistribution (R19 S3) | closed — discrepancy `≥ √C(n,t)`, i.e. `2^{180683}·√q` |
| tower / `Λ_o` induction (R21 U1) | closed — the norm descent is vacuous off the aligned sector |
| unit equations / ESS (R24 T1) | closed — `10^6` terms |
| Manin–Mumford / BMZ (R24 T2) | closed — false over `𝔽̄_p` |
| heights, `p`-adic lifts (R24 T3–T4) | closed — the syndrome has no canonical lift |
| selection (R23 W3) | **unsupported** — this round |
| degree / Bezout (R24 T5) | **unsupported** — this round |

The classification of the structured sector stands (Round 18 R3: the safe half is proved there),
and the generic sector is open with no technique attached.

## 4. Round 26 registration

1. **Finish the instrument** and read the `image` rows: the minimal vanishing degree of the divisor
   image against a random baseline is the last unrun test of whether `Div_t`'s image carries *any*
   algebraic structure in the pencil coordinates. Given §1 the prediction is now **"no invariant"**
   — registered before the rows arrive.
2. **The one thing §1 does not rule out.** The profile is a *tower* statistic. A sixth mechanism
   need not be tower-structured — Round 24's honest answer stands: no completeness proof exists,
   and the quotient mechanism was itself invisible at `n = 16`. The only way to see such a
   mechanism is to reach larger `n`, which the current engine cannot: `C(n, k+σ)` is the wall.
   *Registered:* a witness-enumeration engine that is polynomial in `n` rather than binomial —
   without it, no small-cell measurement can settle completeness.

## 5. Fences

The profile probe uses **random pairs**, so it measures the witnesses of the *generic* sector; it
says nothing about witnesses that an adversary could construct, and by construction it cannot see
mechanisms whose pairs are exponentially rare. The 30 cells all have `n = 16`; the fold profile
there has only 5 levels, and levels `j = 0, 4` are trivially fixed (`m_0 = t`, `m_4 = 1`), so the
entire signal lives in `j ∈ {1,2}`. The comparison is mean-vs-mean per cell with the spread across
cells quoted; no per-locator test was performed. **The prize is not proved.** `HANDOFF.md`
untouched per instruction.
