# THE PRIZE — ROUND 250 (analytic): **the required table was computed and it caught an error — 249-C is retracted.** The theta omitted the **ownership multiplicity `C(u, u/2)`** (an `ẽ`-class is realized by many `e`-vectors; the equations see only `ẽ`, the entropy belongs to the pairs); with it, the coincidence lemma re-opens at **24.5 bits (head) / ~44 bits (hump)** — the 26 bits are a conserved charge, now in their cleanest form: **the Landing Lemma** (forced interpolation roots rarely all land on torsion). 249-A and 249-B stand

**2026-08-18.** R249 demanded the full 17-term table before anything hardened. The table is
below; it falsifies R249-C's sum. Per the campaign's discipline (the pass system exists to
catch exactly this), the correction leads.

---

## 0. Correction 250-0 — the ownership multiplicity

A coincidence condition constrains only the class-vector `ẽ ∈ \{0, ±1, ±2\}` (`F_e = ∏φ^{ẽ}`).
But `P₂` counts **pairs** `(K, K′)`, and a `±1`-class of `ẽ` is realized two ways (`K` owns
`y_b`, or `K′` owns `−y_b`); with balance, each coincident `ẽ` of one-sided support `u` is
realized by `C(u, u/2)` ownership patterns — **`≈ 2^{u}` pairs per class-vector**, all
satisfying the same equations. R247–249 compared `ẽ`-counts against `e`-level weights and
omitted this factor. Corrected contribution per support `s` (no flips, `u = s`):

`\log₂ N_s^{(ẽ)} + \log₂ C(s, s/2) + \log₂[C(128−s, 33−\tfrac{s}{2})2^{33−s/2}] − 134.78`.

**The full table (ς = 33; `N_s^{(ẽ)}` = the determinacy-shadow bound 249-B, re-computed):**

| `s` | 34 | 36 | 38 | 40 | 44 | 48 | 50 | 54 | 58 | 62 | 66 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `N_s^{(ẽ)}` | 58.6 | 63.9 | 68.9 | 73.8 | 82.9 | 91.2 | 95.1 | 102.3 | 108.9 | 114.9 | 120.1 |
| + ownership | 31.6 | 33.5 | 35.4 | 36.6 | 40.4 | 44.3 | 46.3 | 50.2 | 54.1 | 58.0 | 61.9 |
| + weight | −60.1 | −63.9 | −67.8 | −71.7 | −79.7 | −88.0 | −92.2 | −101.3 | −111.0 | −121.7 | −134.8 |
| contribution | **30.1** | 33.5 | 36.5 | 38.7 | 43.6 | 47.5 | 49.2 | 51.2 | 52.0 | 51.2 | 47.2 |

> ### `Θ_{33}` is not `2^{5.2}`: with the determinacy bound as the only input it is `≈ 2^{52}` against the allowance `2^{5.6}`. **R249-C is retracted.** What stands: 249-A (support ≥ 34 — proved, and it did void 248-B), 249-B (the `ẽ`-determinacy bound — proved), R247's per-size ledger (correct), and the per-`ẽ` weights above (exact). What re-opens: the coincidence lemma, at the tolerances the table now makes exact: the `ẽ`-count must be `≤ 2^{34.1}` at `s = 34` (have `2^{58.6}`: **24.5 bits**) and `≤ 2^{51}`-grade in the hump (have `2^{95}`-`2^{109}`: **~44 bits**).

## 1. The conservation law, stated plainly

The 26-bit gap has now appeared three times in three coordinate systems: as the max-count gap
(R239), dissolved by size-stratification (R247); as the theta allowance (R248–249), dissolved
by determinacy shadows; and reborn here as ownership entropy against the `ẽ`-count. Each
dissolution was a genuine theorem; each time the residue reassembled elsewhere — **the
difficulty is a conserved charge** (Law 6 in its sharpest form yet), and its invariant
description is now visible:

> the coincident `ẽ`'s are split points of an `(s−16)`-dimensional linear system; the
> determinacy bound counts *shadows* and charges **nothing** for the 16 forced roots landing
> in the 512-point signed-torsion set. The conserved charge = the unpriced landing.

## 2. The Landing Lemma (the residue's cleanest form)

> **Landing Lemma (open; = the downstairs gate).** Fix the fiber. For an `(s−16)`-subset shadow
> `σ` of signed torsion, the determined polynomial `A⁺_σ` has `16` forced roots. Then the
> fraction of shadows for which **all 16 forced roots land in signed torsion** is at most
> `2^{−24.5}` at `s = 34` (and `2^{−44}`-grade in the hump) — i.e. **≈ 1.5 bits of provable
> landing-cost per forced root**. Heuristic truth: `(512/p)^{16} ≈ 2^{−3960}`; measured truth:
> single digits of exotics ever; provable today: nothing (the landing event is `N4′`'s kernel —
> where every road in this campaign has ended).

Assets standing against it, none yet spent on landing specifically: the QR sign conditions
(each landed root satisfies a Legendre identity — 235-B applies to `A⁺` verbatim); the orbit
rarity (243-A) for orbit-averaged forms; the `𝔮`-adic Newton-polygon fingerprints of forced
roots (232–233: landing on torsion forces the root's `𝔮`-depth profile to match the tree —
a *combinatorial* condition on the shadow, possibly the first real landing tax); and the
self-adjoint/crystal collar structure excluding landings near the 129 branches.

## 3. Status (honest reset)

```
Downstairs:  per-size ledger correct (R247); support ≥ 34 and ẽ-determinacy proved (249-A/B);
             the gate = the Landing Lemma: 24.5 bits at the head, ~44 in the hump,
             average strength, per fiber.
Upstairs:    (G2) unchanged.
Discipline:  the required-pass system caught the error one round after it was made;
             every "closes at grade level" claim now requires its full table first.
```

## Fences

The table is `±0.3` bits per entry (Stirling, with the R249 `N_{34}` figure corrected
`57.3 → 58.6`); interior odd `s` interpolate smoothly and are omitted. 250-0's multiplicity
argument is exact (the two ownership options per `±1`-class and the balance count `C(u,u/2)`
are displayed; flip classes carry no ambiguity and enter the quadratic layer as in R242). The
Landing Lemma's tolerances are read off the table against the 248-A allowance, which still
carries the two load-bearing conventions. The `𝔮`-adic landing tax is a direction, not a
theorem. **No bound moved. The prize is not proved — the table did its job, the retraction is
owned, and the whole downstairs residue now has one name: sixteen forced roots that must pay
for landing on torsion, at a rate of a bit and a half each.**
