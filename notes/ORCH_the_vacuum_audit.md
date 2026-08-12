# The 2^-40 audit: adjudicating the fence on Thm 151

*Ticket 1 of the handoff, and the cheapest bit of hygiene available. **Verdict: the
`2^-40` prize vacuum figure is not supported and is withdrawn**, together with the
`3^{-cm}, c ≈ 0.19` fit. The `2^160` it rests on is almost certainly the banked
log-unit lattice **covolume** (`2^161.2`, `ACC.UNITWINDOW`) quoted as a **cardinality**;
Thm 151's own codimension mechanism gives `2^-101` at the prize, 61 bits away from its
own headline. **Nothing else in Thm 151 is touched** — the stratification, the
codimension reading, and every measured fraction survive, and one of them (`m=16`)
is independently reproduced here.*

Script `experiments/vacuum_audit.py`, output `notes/data_vacuum_audit.txt`.

---

## 1. What was under audit

`ACC.VACUUM`'s fence registered, but did not adjudicate, two figures inside Thm 151:

- **(A)** "at the prize the vacuum is a `~2^-40` fraction of the box — `2^160` units
  against `2^203` cube vectors";
- **(B)** "vacuum fraction `~ 3^{-cm}` with `c ≈ 0.19`".

A **ternary unit** is `v ∈ {0,±1}^m ∖ 0` with `|𝒩(v)| = 1`, `𝒩 = Res(x^m+1, V_v)` the
exact tower norm. Exact enumeration to `m = 8`; uniform sampling above.

| `m` | mode | units | of | fraction |
|---|---|---|---|---|
| 2 | exact | 4 | 8 | 0.5 |
| 4 | exact | 24 | 80 | 0.3 |
| 8 | exact | 304 | 6560 | 0.046341 |
| 16 | sampled | 114 | 400000 | 0.000285 (≈ `1.2e4` units) |
| 32 | sampled | 0 | 400000 | `< 2.5e-6` |

**Cross-check first.** The `m=16` fraction banked in `ACC.VACUUM` is 0.0303%; this run
gives 0.0285% from 114 hits (±9% Poisson). **They agree.** The audit therefore attacks
the *extrapolations*, not the measurements — which is the only honest place to attack,
and it means the note's data is not in question.

## 2. Test 1 — no constant `c` exists **[M]**

| `m` | fraction | implied `c` |
|---|---|---|
| 2 | 0.5 | 0.3155 |
| 4 | 0.3 | 0.2740 |
| 8 | 0.046341 | 0.3495 |
| 16 | 0.000285 | **0.4644** |

`c` is **not constant — it grows**, so the true decay is *faster* than any fixed-`c`
exponential and the functional form `3^{-cm}` is wrong as a law rather than as a local fit.
And the specific value fails on the note's own data: `c = 0.19` predicts 0.1883 at `m=8`
(observed 0.0463, 4× off) and 0.0354 at `m=16` (observed 3e-4, **124× off**).

> **`c ≈ 0.19` does not reproduce the measurements printed in the same theorem.** That is
> the tell: the fit and the data were never checked against each other.

## 3. Test 2 — the codimension reading is the sound half **[M]**

Thm 151's mechanism — the vacuum is the codimension-`m/2` condition `|𝒩| = 1` — predicts
`3^{-m/2}`:

| `m` | observed | `3^{-m/2}` | ratio |
|---|---|---|---|
| 2 | 0.5 | 0.3333 | 1.500 |
| 4 | 0.3 | 0.1111 | 2.700 |
| 8 | 0.046341 | 0.012346 | 3.754 |
| 16 | 0.000285 | 0.00015242 | 1.870 |

Ratios stay in `[1.5, 3.8]` over four rungs and eight orders of magnitude of fraction —
the right **order**, with a bounded, non-monotone prefactor. This is the half of Thm 151
that behaves. At the prize:

> **`3^{-64} = 2^{-101.4}`** — against the quoted `2^{-40}`. The two halves of the same
> theorem disagree by **61 bits**.

*Scope stamp: four rungs, the top one sampled, and the prefactor is not monotone. This
fixes the order, not a constant.*

## 4. Test 3 — where `2^160` came from **[M + interpretive]**

`ACC.UNITWINDOW` banks the log-unit lattice covolume of `ℚ(ζ_256)` as `2^{161.2}`. The
audited figure is `2^{160}` — **1.2 bits away**. A covolume is a volume in `ℝ^r`
(`r = m/2 − 1 = 63`); a count is a cardinality. They are not the same kind of object, and
`2^{161.2}` is the only quantity in the corpus near `2^{160}`.

Can a volume heuristic recover a genuine count near `2^{160}`? `#{lattice pts in a box of
side 2S} ~ (2S)^{63}/covol`:

| `S` | estimate |
|---|---|
| 2.165 | `2^{-28.0}` (fewer than one unit) |
| 3.0 | `2^{1.7}` |
| 5.0 | `2^{48.1}` |

The count is exponentially sensitive to the box radius, so this heuristic does not
determine it either — **but nothing in the family lands anywhere near `2^{160}`**, and the
`2^{-40}` follows arithmetically from `2^{160}/2^{203}` once `2^{160}` is granted.

> **Best reconstruction: a covolume was read as a cardinality.** I flag this as a
> reconstruction, not a proof of provenance — the derivation was never written down, which
> is itself the finding.

## 5. Verdict

**Withdrawn from Thm 151 / `ACC.VACUUM`:**
- the prize vacuum fraction `2^{-40}` and the count `2^{160}` units;
- the fit `3^{-cm}` with `c ≈ 0.19`.

**Replaced by:** *the prize vacuum fraction is vanishingly small and not reliably
estimated; the theorem's own codimension mechanism gives order `3^{-m/2} = 2^{-101.4}`,
and the measured decay is faster than any fixed-`c` law.*

**Untouched:** Thm 150's stratification; Thm 152's conclusion (proved structurally by
`ACC.TRANSVERSAL`); Thm 153; every measured fraction, including the `m=16` one this run
independently reproduces.

**Does the withdrawal cost anything downstream?** No. `2^{-40}` was never load-bearing:
nothing in the wall chain, the theta bound, the ledger, or the crystallographic thread
consumes it — it was a descriptive figure. Grepped and confirmed. And the correction runs
in the *safe* direction: the vacuum is **smaller** than advertised, so any argument that
would have wanted a large vacuum was already dead.

## 6. Standing

**BIT-GAIN 0.0000** on the wall. This is hygiene, not attack.

**Measured [M]:** exact unit counts 4/24/304 at `m=2,4,8` (fractions 0.5, 0.3, 0.046341);
sampled 114/400000 at `m=16`, 0/400000 at `m=32`; implied `c` = 0.3155, 0.2740, 0.3495,
0.4644 (non-constant, increasing); `observed / 3^{-m/2}` ∈ [1.500, 3.754]; the `m=16`
fraction reproduces `ACC.VACUUM`'s banked 0.0303% to within Poisson error.

**Adjudicated:** the `ACC.VACUUM` audit fence — `2^{-40}` **not supported, withdrawn**;
`c ≈ 0.19` **not supported, withdrawn**; `2^{160}` identified as the covolume `2^{161.2}`
to 1.2 bits.

**Not claimed:** a correct value for the prize vacuum count (the audit refutes a figure, it
does not supply one); that `3^{-m/2}` is exact (four rungs fix an order, with a bounded
non-monotone prefactor); documentary proof that the `2^{160}` provenance was the covolume
(it is the best reconstruction of an underivation).

**Method note for the ledger of lessons:** *`c ≈ 0.19` was refuted by the measurements
printed beside it.* The check that caught this cost one line of arithmetic. Add to the
standing rules: **evaluate a fit on the data it was fitted to before quoting it.**
