# Sweep of the open admissibility issue: the inadmissible rows are exactly the tautological rows

*2026-07-19. Closes the one unchecked item the direction-(b) self-review (commit
`07318ba`) left open. Verification: `experiments/admissibility_sweep.py`.*

## The open item, as stated

> "The dictionary `w = m − k` implies `k = κ − w ≥ 1` for the parameters to describe
> an actual code. I noted this for round 1 but never swept back: rounds 3, 6, 7 all
> ran the `w=4` rung with `κ = 2,3,4` rows, i.e. `k ≤ 0` — **20–40% of the early
> envelope tables sit OUTSIDE THE ADMISSIBLE REGION.** … I do not believe this
> changes the structural conclusions … **but I have NOT verified that**, and the
> early tables should not be quoted as-is." — `07318ba`

## The resolution: two conditions that turn out to be one

Admissibility asks `k = κ − w ≥ 1`, i.e. **`κ > w`**.

Round 7 independently established, from Newton's identities, that
`R_κ(w, μ_n) = D(κ, n)` **exactly** whenever `w ≥ κ` and `p > κ` — its own headline
being *"ALL of (V)'s content lives strictly at `κ > w`; any rung with `κ ≤ w` is a
tautology."*

These are the **same condition**. So every inadmissible row is exactly a row that
round 7 had already proved measures nothing:

```
inadmissible  ⟺  k = κ − w ≤ 0  ⟺  κ ≤ w  ⟺  tautological (R_κ = D(κ,n) identically)
```

## Verification

`experiments/admissibility_sweep.py`, on the flagged `w=4` rung and a `w=2` control:

| p | n | w | κ | k=κ−w | admissible | excess `R_κ − D(κ,n)` | |
|--:|--:|--:|--:|--:|:--|--:|:--|
| 37 | 12 | 4 | 2 | −2 | no | **0** | tautology |
| 37 | 12 | 4 | 3 | −1 | no | **0** | tautology |
| 37 | 12 | 4 | 4 | 0 | no | **0** | tautology |
| 61 | 12 | 4 | 2,3,4 | ≤0 | no | **0** | tautology (p-independent) |
| 13 | 12 | 2 | 2 | 0 | no | **0** | tautology |
| 13 | 12 | 2 | 3 | 1 | **yes** | **10 908** | content |
| 13 | 12 | 2 | 4 | 2 | **yes** | **2 198 592** | content |
| 37 | 12 | 2 | 3, 4 | ≥1 | **yes** | 864, 215 424 | content |

- `κ ≤ w`: excess is **exactly 0 at every `p` tested** — structural, `p`-independent
  (Newton), i.e. the row is an identity, not a measurement.
- `κ > w`: excess is **strictly positive** once the regime permits collisions —
  genuine content.

**A methodological caveat worth recording.** The first pass ran only the `w=4` rung,
where the *admissible* `κ=5` row **also** showed excess 0 — which looks like a
counterexample but is not: with `p^w = 37⁴ ≈ 1.9·10⁶` cells and only
`C(16,5) = 4368` multisets, collisions are impossible by pigeonhole. A zero there is
a *discreteness artifact*, not a tautology. Separating the two causes of a zero
requires a regime with `#multisets ≫ p^w` — hence the `w=2, p=13` control. Reporting
the `w=4` table alone would have been the same failure mode the self-review
diagnoses.

## Verdict

1. **The structural conclusions are unaffected — now verified, not believed.** The
   inadmissible rows are identities that carry no information, so nothing can rest
   on them. The self-review's expectation was right, and for a precise reason.
2. **The tables should still be marked, not quoted as-is.** The flagged rows report
   `ρ`-values that look like measurements but are tautologies (`ρ → 1` by Newton).
   They should carry an "identity, not measurement" marker rather than be deleted —
   they are correct, just contentless.
3. **The surviving results are clean.** Rounds 11/15/16 (the `w=2` rung, on which
   the `δ_N` results rest) all have `κ > w`, hence sit in the content region.

This closes the last open item from the direction-(b) self-review.
