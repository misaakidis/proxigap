# THE δ*–GV CONNECTION: the threshold is a parameter, the difficulty is the domain
**2026-08-15.** Why does the GV radius govern Reed–Solomon at all? RS is **MDS** — maximally
*above* GV on the packing side. The resolution, and its experimental confirmation:

> **The connection.** GV has two faces from one volume identity. The **packing** face (codes of
> distance `δn` exist) is where MDS beats GV outright. The **covering** face (radius-`t` balls
> fill the syndrome space) is a volume statement **no code can beat or improve**: the syndrome
> density is `μ = Vol(t)/q^{n−k}`, a function of `(n,k,q)` alone. `ε_mca` is a *measure over γ* —
> a typical-word question — so it is decided on the covering face. **δ\* is therefore a property
> of the parameters, not of the code**, and the prize's `ε* ≈ q^{−1/2}` puts it half a coordinate
> below GV (the half-coordinate law).

## The test: hold `(n,k,q)` fixed, swap the code

At `n=16, q=97`, three codes with identical parameters — RS on the smooth domain `μ₁₆`, RS on 16
random points of `𝔽₉₇^*` (still MDS, no subgroup structure), and a random linear code (not MDS):

| `k=8, s=2` (floor 55.59) | E[B] | max random | hill-climb |
|---|---|---|---|
| RS / smooth `μ₁₆` | 54.63 | 65 | 68 |
| RS / random points | 54.53 | 65 | 71 |
| random linear | 53.01 | 66 | 74 |

| `k=8, s=3` (floor 0.46) | E[B] |
|---|---|
| RS / smooth | 0.492 |
| RS / random points | 0.458 |
| random linear | 0.467 |

**The entropy floor is code-independent** — MDS or not, smooth or not, `E[B]` sits on
`q(1−e^{−μ})`. Confirmed at two radii.

## The decisive half: where the structure lives

Same parameters (`n=16, k=4, q=97`), both codes MDS, **only the domain differs**. On the smooth
domain `x⁸` takes 2 values (genuine `μ₈`-cosets of size 8 each); on random points it takes 9
values (class sizes 1,1,2,2,2,3,2,1,2 — no subgroup structure). Applying the *same algebraic
recipe* (per-class codewords) to both:

| s | t | floor | smooth: E[B] / structured B | random points: E[B] / structured B |
|---|---|---|---|---|
| 3 | 9 | 1.208 | 0.96 / **16** | 1.16 / **2** |
| 4 | 8 | 0.014 | 0.00 / **16** | 0.00 / **0** |
| 5 | 7 | 0.000 | 0.00 / **16** | 0.00 / **0** |

**The structured excursion exists only on the smooth domain.** On generic evaluation points the
identical construction collapses to the floor. The smooth-domain value `16 = M(M−1)h` is the
coset ceiling of Theorem P-G2, holding flat while the floor falls through three orders of
magnitude.

## What this settles

1. **The location of δ\* comes from `(n,k,q)`** — the covering-side GV crossing, shifted by the
   allowance. Nothing about RS, MDS-ness, or the domain moves it.
2. **All the difficulty comes from the domain.** Every charging theorem of the season (coset
   charge, descent calculus, fusion, the rate-1/2 exclusion) prices structure that exists *only*
   because `ℒ = μ_n` carries a subgroup tower. On generic points there is nothing to charge —
   the adversary has only the floor and its fluctuation.
3. **This is why [Kam26] is domain-specific** and why the prize specifies a *smooth* domain: the
   smooth domain is not a convenience, it is the entire source of the structured sector.
4. **Consequence for (★).** The open concentration statement splits cleanly: the generic part is
   a parameter statement about coset weight distributions; the excess is a subgroup-tower
   statement already bounded at `≤ 2^{25}`. A proof of (★) need only handle the generic part —
   the structured part is done.

## Fences

`n=16, q=97`, exhaustive over agreement sets via a generic engine (any linear code: a basis of
the dual shortened to `S` gives `(u,v)`, catch iff rank-one) — it reproduces the season's
book/page engine on RS. Ensembles are 25–120 lines with short hill-climbs: `max` values are
**lower bounds**. The `k=8` structured rows in the first run were void (at `k = n/2` no descent
level exists — Round 7's rate-1/2 exclusion, re-confirmed by accident); the decisive comparison
is the `k=4` table. **The prize is not proved.** HANDOFF freeze lifted by explicit instruction
this session; see `HANDOFF_PRIZE_PROOF_20260815.md`.
