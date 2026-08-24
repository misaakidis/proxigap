# PRIZE STATUS — what is pending, against the challenge as stated

> **SUPERSEDED (2026-08-24) by `notes/PRIZE_STATUS_20260824.md`.** §1's deployed-length table and
> §2's "not pending" list stand. **§3 is reorganized**: items #1 (the forcing) and #3
> (intermediate-rung attacks) merge — R470/R471 showed both sides are the *same* census read at two
> adjacent rungs — and the open statement is now the width-≥2 census in incidence coordinates.

**2026-08-23.** The chain (`CHAIN_PAPER.md`) read against [ABF26]'s two grand challenges
(`LANDING.md` §1): four rates `ρ ∈ {1/2,1/4,1/8,1/16}`, `ε* = 2^{−128}`, regime `k ≤ 2^40`,
`|𝔽| < 2^256`, **two-sided** in each case.

---

## 1. The deployed-length reading (new this round; from the chain's own formulas)

At rung `a = 2^b` the cell-closed witnesses are the level-`b` rung-1 configurations
(CHAIN_PAPER item 57), so their census is the ladder — the distinct subset-sum count over
`μ_N`, `N = n/2^b`. The crossing `ladder(N) ≤ 2^A` defines the operative rung
`a* = ` least power of two `≥ n/N_c`, and the answer radius is `1 − ρ − a*/n`, i.e. a **deficit
of `1/N_c` below capacity, independent of `n`**:

| rate | `N_c` (largest safe level) | deficit `1/N_c` | chain's `δ*` | Johnson (proved today) | Elias barrier |
|---|---|---|---|---|---|
| 1/2 | 160 | 0.00625 | **0.49375** | 0.2929 | 0.4961 |
| 1/4 | 172 | 0.00581 | **0.74419** | 0.5000 | 0.7468 |
| 1/8 | 242 | 0.00413 | **0.87087** | 0.6464 | 0.8728 |
| 1/16 | 382 | 0.00262 | **0.93488** | 0.7500 | 0.9362 |

**Every entry sits strictly below the Elias barrier and far above Johnson** — the architecture is
consistent with the information-theoretic ceiling at all four rates (a nontrivial check: a census
route that crossed Elias would be refuted on the spot), and its payoff is exactly the challenge's
open window. At `ρ = 1/2` the deficit is `log₂3/(2A) = 1/160` exactly.

Concretely at rate `1/2`, `A = 127`: `n = 2^20 ⟹ a* = 2^13`, `δ* = 0.492188`, bracket
`(2^12, 2^13]`; `n = 2^41 ⟹ a* = 2^34`, same `δ*`. **The radius is stable in `n`; the rung grows
linearly** — consistent with the cliff test (which forbids a *fixed* rung from being robust in
`n`, not a fixed radius).

## 2. Not pending — unconditional today

- **The reduction and the answer-point structure** (items 1–15, 26, 50): the census architecture,
  the four vacuity theorems, three derivations of the codimension-2 radius.
- **The attack side, every rate, every length** (item 66 + the ladder): the product word with its
  quotient line kills rung 1 outright, and the ladder kills every dyadic rung below `a*`, giving
  `δ* ≤ 1 − ρ − (a_att+1)/n` with `a_att = a*/2` — explicit, structured, no genericity, no prime
  condition, at the exact `ε*` threshold. (Comparable in placement to the counting barriers of
  [DG25]/[CS25], but explicit and for smooth domains.)
- **No assumptions**: no hardness assumption, no conjecture-conditional step anywhere (item 65).

## 3. Pending — five items, by what each blocks

| # | item | blocks | status |
|---|---|---|---|
| 1 | **The forcing** — that a collision, or an accident at the floor, forces valuation-neutrality at every place (item 69). Rigidity is classical here (item 64); only the forcing is open. | **every safety statement**; without it the record stands at Johnson | `[O]` — the one open mathematical statement; base cases proved, `[M]` exact at the deep strata |
| 2 | **The certificate** — cleanness (TIV) at the named prime (item 62), forced per-instance by item 63. | instantiating safety over a *named* field | decidable finite computation; unconditional above the floor |
| 3 | **Intermediate-rung attacks** — our attacks are dyadic, so the answer arrives in a factor-2 rung bracket (`[1−ρ−1/80, 1−ρ−1/160]` at rate 1/2). The challenge demands the exact grid point, i.e. an attack at rung `a*−1`. | **exactness / two-sidedness** — the largest peripheral gap at deployed lengths | `[O]`, route known (descended ladders, banded images) |
| 4 | **The list side's universal half** — every word (not only the monomial family) and every constant interleaving degree. | **the second grand challenge** (MCA is interleaving-free by [Jo26]; the list challenge is not) | `[O]`, same law with more windows (items 29, 33) |
| 5 | **The quantifiers and the lower rates** — general lines and words at the operative rung; and `ρ < 1/2`, where the collapse `ε_pg = ε_ca` is unavailable and the census route must run alone. | the four-rate menu as stated | route in place (items 29–31, 57); not written |

Clerical: the Lean formalization of the frozen spine (`notes/LEAN_HANDOFF_20260820.md`) and the
paper write-up from `CHAIN_PAPER.md`.

## 4. The cascade, once

```
[1] + [2]              ⟹  δ*_mca determined at rate 1/2, over a named field, up to the dyadic bracket
      + [3]            ⟹  δ*_mca EXACT (two-sided) — the first grand challenge at rate 1/2
      + [5]            ⟹  all four rates
      + [4]            ⟹  the second grand challenge
```

**The prize is not proved.** One statement of mathematics, one computation, and three write-outs
stand between the chain and both challenges.
