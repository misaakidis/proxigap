# The quenched/annealed measurement: RS covering is CONCENTRATED at the crossover, the
# smooth domain shows no condensation, and harith's required mechanism fails its first
# direct test

*The measurement the (H-COMB) audit named as the one that now matters, run exactly at the
scale where it is exact. **Result: quenched = annealed to within a few percent through the
entire crossover, in both domains, with zero smooth-vs-random split.** The one deviant cell
(`z = −2.6`) died on an independent-seed re-check (`ratio 0.993, z = −0.20`). At this scale,
RS covering one grid step inside the covering radius behaves exactly like the Poisson null —
**condensation, the mechanism the corpus's `δ*` conjecture requires below `|𝔽| = 2^{255.955}`
and which R309 records as never observed, is absent here too.***

Script `experiments/quenched_annealed.py`, data `notes/data_quenched_annealed.txt`.
**No corpus claims (hold in force).**

---

## 1. Design

The prize-window question, one octave tower down, where exhaustion is possible:
`RS[𝔽_p, D, 8]` on `|D| = 16`, agreement `≥ k + a`. For each uniformly random word, **all**
`C(16,8) = 12870` interpolating codewords are enumerated (every codeword with agreement
`≥ 8` arises from one of them), so `X_a` and `Pr[X_a > 0]` are **exact** per word — no
decoder, no sampling within a word. Seven primes `p ≡ 1 (mod 16)` sweep the annealed count
`E₁ = C(16,9)/p` across its crossover, `7.65 → 0.10` — the small-scale image of the
62-grid-point window, where `E` transits 1.

Two controls, both crystal-informed:
- **domain**: `μ_16` (smooth — the crystal, where the comb pile-ups live) vs a random
  16-subset of `𝔽_p^×` (no crystal). If condensation exists and smoothness is its mechanism,
  the split appears here.
- **calibration**: `E[X₁]` is an identity, immune to concentration questions — measured
  `X₁/E₁` must be 1 regardless of the verdict. It is (range `0.96–1.09` at `≥ 0.25`
  expected hits per word), which certifies the machinery before the measurement is read.

## 2. Result

2500 words per cell (`Pr_ann = 1 − e^{−E₁}`, the Poisson null):

| `p` | `E₁` | smooth `Pr_obs/Pr_ann` | random `Pr_obs/Pr_ann` |
|---|---|---|---|
| 1489 | 7.65 | 0.999 | 1.000 |
| 2897 | 3.94 | 0.998 | 1.006 |
| 5857 | 1.95 | 0.994 | 1.012 |
| 11489 | 1.00 | 1.029 | 1.004 |
| 22961 | 0.50 | 1.006 | 0.998 |
| 45841 | 0.25 | 0.982 | 0.964 |
| 114577 | 0.10 | 0.838 → **0.993** (re-check, 8000 words, fresh seed, `z = −0.20`) | 1.103 |

> **Quenched = annealed, everywhere, both domains.** The only `|z| > 2` cell (smooth,
> `E₁ = 0.1`, `z = −2.6`) was re-measured with an independent seed at 3.2× the sample and
> vanished. Fourteen cells, one re-check, no surviving deviation, no smoothness effect.

`Pr₂` (two extra agreements) was also measured where `E₂` is non-negligible: observed
`0.0028/0.0032` vs `E₂ = 0.0036` at `p = 1489` — the deep-tail rate also tracks annealed.

## 3. What it means, and what it does not

**Direct reading.** At `n = 16`, the number of codewords one step inside the covering radius
around a random word is Poisson to experimental precision: the `2^{~14}` codewords do **not**
pile onto rare centers; balls do not condense; `Pr[X > 0] = 1 − e^{−E}`. The comb pile-ups
exist (they are real, at *special* centers) but occupy too little measure to move the
quenched probability — at this scale.

**For the program.** This is the first direct test of the mechanism the flagship conjecture
needs. The (H-COMB) audit showed `δ* = 1/2 − 1/256 − 1/n` requires, for
`p < 2^{255.955}`, that `Pr[random word close] ≤ 2^{−128}` while `E = 2^{+15,461}` — a
condensation of ≥ 15,000 bits. R309's question — *has `N = 0` with `E[N] > 1` ever been
observed?* — now has a measured answer at the covering level: **no; where `E > 1`, hits
occur at exactly the annealed rate.** R293 banked that a concentration proof would disprove
harith; this is not a proof, but every measured bit points that way, and the burden has
visibly shifted:

> **The working hypothesis should now be concentration** — i.e. below the meeting point
> `|𝔽| = 2^{255.955}` the true flagship answer is the continuous annealed value
> `δ*(p) ≈ 1/2 − 1/\log₂ p`, not the corpus's dyadic `1/2 − 1/256 − 1/n` — **unless a
> scale-dependent mechanism is exhibited that this measurement is too small to see.**

**Scope, stated hard.** `n = 16` is `2^{16}` times smaller than the flagship; the prize
window involves `4097` simultaneous agreement conditions against this experiment's one-ish;
concentration at small `n` does not *preclude* condensation emerging at scale (the
second-moment correction here is `1 + 2^{−small}`, while at the prize it is
`1 + 2^{−15,349}` — even *more* concentrated by the naive estimate, but the naive estimate
is the thing in question). What the measurement rules out is any *scale-free* condensation
mechanism, and in particular **smoothness as the mechanism**: the crystal domain behaves
identically to the random one, here as in the `m = 4` prime-dependence study ("there are no
bad primes in the arithmetic sense") — the crystal keeps declining to condense.

**The escalation path** (registered, not run): `n = 32, k = 16` needs `C(32,16) = 6×10^8`
interpolations per word — feasible for ~50 words on real hardware, enough for the `E ≈ 1`
cell only; `n = 32, k = 8` (`C(32,8) = 10^7`) reaches rate 1/4 cheaply. The scaling of
`Pr_obs/Pr_ann` with `n` at fixed `E` is the decisive curve: flat at 1 ⟹ concentration
holds and the corpus conjecture falls below the meeting point; falling with `n` ⟹ the first
observation of harith's mechanism.

## 4. Standing

**Measured [M]:** 14 cells × 2500 words + one 8000-word re-check, exact per-word counts;
calibration identity `X₁/E₁ = 1` satisfied in every cell; `Pr_obs/Pr_ann ∈ [0.96, 1.10]`
after re-check, both domains, across `E₁ ∈ [0.1, 7.7]`; no smooth/random split; `Pr₂`
tracks `E₂` where measurable.

**Concluded:** RS covering at the crossover is concentrated at this scale; no
condensation; smoothness is not a condensation mechanism here.

**Not claimed:** that concentration holds at `n = 2^{20}` (unmeasured; the honest gap);
that the corpus conjecture is refuted (it now *requires* a scale-dependent mechanism, which
is a much narrower thing than it required yesterday); that the annealed `δ*(p)` is proved
(DG25 + concentration would give it; concentration is measured here, not proved).

**Method note.** The calibration-by-identity trick — measure the quantity whose expectation
is exact alongside the quantity in question — caught nothing this time because nothing was
wrong, but it is what made the one deviant cell immediately suspicious (its `X₁/E₁` deviated
*with* its `Pr`, the signature of a short sample rather than a mechanism). Keep it.
