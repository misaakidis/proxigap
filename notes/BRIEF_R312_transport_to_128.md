# BRIEF — R312: does the mechanism transport to n = 128?

Committed BEFORE the round. Thirteenth brief under R298's remedy.

## Why this round, and whose recommendation it is

The literature scan closed the per-prime multiplier: the banked λ² = 3 criterion unpacks to a
**weight-3 vanishing sum of n-th roots of unity mod p**; odd weight is forbidden in char 0 by
**Lam–Leung**; so the cyclotomic integers are nonzero and existence is `p | N(α)` for a **fixed
finite norm list**. The predicted prime list matched a direct search exactly —
{193, 257, 449, 641, 7937, 14657, 15809} — which inside our window is precisely the three
anomalous primes. Species-blindness came out **derived**: δ acts by `S ↦ S Δ δ` on every
configuration carrying the right local pattern, stratum-independent.

Its own recommendation, ahead of more literature search, and it cites the corpus against
itself:

> **two results that looked structural at n = 32 died at n = 64. Run n = 128.**

## Part one — the cheap decisive test

The mechanism is about **relations**, not configurations, so it is enumerable at n = 128
directly and does not need a census.

1. Enumerate the low-weight vanishing-sum relations among 128th roots of unity, exactly.
   Weight 3 first (Lam–Leung forbids it in char 0 for `n` a 2-power, so every such relation is
   a genuine mod-p object), then the weights the scan found actually bind at n = 64 — it
   reports support-4 relations are always the char-0 μ₄ coset and the **genuine mod-p minimum
   is 6 or 8**. Re-derive that rather than inheriting it.
2. Compute the norm ledger exactly (Bareiss or equivalent), and from it the **predicted
   exceptional prime list at n = 128**.
3. **Check the prediction against a direct mod-p search.** At n = 64 these matched exactly.
   Do they at n = 128?

## Part two — the confirmation, only if part one survives

Measure whether the predicted primes are in fact the anomalous ones at n = 128, at whatever
(m, w) is affordable. `C(128,8)` is 1.4×10¹² so no brute force; you solved (32,16) and (64,8)
with meet-in-the-middle, and the c = 0 sector is `C(n/2, m/2)` work per prime. **State the
method and prove exhaustiveness; if you must restrict the band or the cell, say exactly what
was dropped — no silent caps.**

## THE NULL, PRE-REGISTERED, AND IT IS THE CORPUS'S OWN

**The expected outcome is that it dies.** The row the scan cites warns that structure at n = 32
failed at n = 64 twice. Dying could look like: the predicted list not matching the direct
search; the exceptional set having a different density than `THE.EXCEPTIONAL.SET.DENSIFIES`
predicts; or the multiplier simply being absent. **Any of those is a complete round and I want
it stated plainly.**

## Two open defects in the mechanism, to be settled or restated

The scan was explicit about what it could **not** confirm, and both belong here:

- **The relation count is a SELECTOR, not a quantitative predictor.** At n = 64 it ranks
  7937 (960) ≫ 15809 (224) > 14657 (160), but **14657 and 15809 invert** against their measured
  multipliers (5.41 vs 4.79), and two primes at 128 relations are not flagged with **no account
  of the threshold**. Does n = 128 give a threshold, or reproduce the inversion?
- **"weight-3 ⟹ large support-6 count" is observed, not derived.** If n = 128 reproduces it,
  say so and it becomes a two-cell observation; if it derives it, that is the round's best
  outcome.

## Bindings

- **R289** — re-derive the n = 64 ledger before extending it; the scan's numbers are carried.
- **R294 span** — two cells is a span of two. Say so.
- **R269** — an empty predicted list at n = 128 must be shown to have had power.
- **The scan's own caution**: the char-0 object is a *nonvanishing* algebraic integer, so what
  happens mod p is **divisibility, not reduction** — a finite norm ledger, not a Chebotarev set.
  Do not let the framing drift back.
- Counting law · rendering-map law · GATE COUNTS DERIVED NEVER CARRIED · BIT-GAIN.

## The standing price, so no one reads this as progress on the prize

The mechanism is the **norm-ledger/cutoff shape again**: q = 1 only, vacuous at the prize by
~10.5M bits, **BIT-GAIN 0.0000**, and the direction is *wrong* for harith — it explains
**excess**, locating where Λ_max is large, not where it is zero. This round tests whether a
banked explanation transports. It does not attack the prize.
