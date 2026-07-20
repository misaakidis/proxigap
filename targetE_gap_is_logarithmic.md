# The crude bound's constant is BOUNDED (`→ 6`), not `n^{1/3}` — and what that costs

> **Superseding note (same day).** The first version of this file concluded "the gap
> is logarithmic". Deriving `C` analytically (§5) shows it is **bounded**, converging
> to `6p/n² = 6` on the critical line; the apparent log growth is the `O(1/n)`
> approach to that limit. The `n^{1/3}` refutation below stands; the "logarithm"
> reading is superseded by §5–§6.

*2026-07-20. Adversarial stress-test of `dfe642e` ("Crude total bound for Target E:
closes most of the gap, short by `n^{1/3}`"). Verification:
`experiments/targetE_crude_exponent_stresstest.py`.*

## What was claimed

`dfe642e` measures `C := n · crude_bound` on the critical line `s ≈ √p`, over
`n = 16, 32, 64, 128` (3 primes each), and fits

```
n=16 -> 2.16   n=32 -> 2.90   n=64 -> 3.83   n=128 -> 4.31
log2(4.31/2.16)/log2(128/16) = 1/3   =>   C ~ n^{1/3}
```
concluding: truth `n^{-2}`, Target E needs `n^{-1}`, crude bound gives `n^{-2/3}`
— **short by `n^{1/3}`**. The point `p = 65537` (`n=256`, `C = 2.649`) was excluded
as a Fermat prime "breaking the trend".

## Stress-test: 5 primes per `n`, extended to `n = 256`

| n | C (median of 5 primes nearest `n²`) | local log-log slope |
|--:|--:|--:|
| 16 | 2.154 | — |
| 32 | 3.014 | 0.485 |
| 64 | 3.556 | 0.238 |
| 128 | 4.264 | 0.262 |
| 256 | 4.968 | 0.220 |
| **512** | **5.332** | **0.102** |

(Restricting to the **3** nearest primes per `n`, matching `dfe642e`'s protocol,
gives medians `2.154, 3.014, 3.715, 4.264, 4.968` and slopes
`0.485, 0.302, 0.199, 0.220` — same conclusion.)

**1. The Fermat exclusion was sound.** At `n=256` the five nearest primes give
`C = 2.649` (65537, Fermat), `5.128`, `4.968`, `4.577`, `5.435`. `65537` really is
anomalously *low*, so dropping it was right — and the non-Fermat `n=256` points
**extend** the trend rather than break it. That part of `dfe642e` survives.

**2. But the exponent is not `1/3`, and not constant.** The local slopes
`0.485, 0.238, 0.262, 0.220` **decrease** from the first segment and settle near
`0.22–0.26`, well below `1/3`. The quoted `0.333` is the `16→128` *endpoint* slope, which is dominated by
the anomalously steep first segment; dropping the smallest `n` gives `0.240`
(`32→256`).

**3. The decisive discriminator — increments.** For a power law `C ~ n^α`,
successive increments `C(2n) − C(n)` **grow** geometrically (by `2^α`); for
`C ~ log n` they are **constant**.

```
measured increments : 0.860, 0.542, 0.708, 0.703, 0.364   (flat, then FALLING)
n^{1/3} would give  : 0.560, 0.705, 0.889, 1.120, 1.412   (growing)
```

The measured increments do not grow. This separates the two hypotheses in a way
the endpoint fit cannot.

**The `n = 512` point settles it.** Three primes (262657, 260609, 265729; spread
3%) give median `C = 5.332`, an increment of **0.364** over `n=256` — against
`≈0.70` predicted by the log model and `≈1.40` by `n^{1/3}`. The local log-log
slope there is **0.102**, versus the constant `0.333` a power law `n^{1/3}`
requires. `n^{1/3}` is refuted by a factor of ~4 on the increment.

Moreover the top increment is *half* the log model's, so growth at the top is
**slower than logarithmic** — consistent with `C` saturating to a constant. If
`C` is in fact bounded, the crude route closes Target E outright. One decelerating
increment is not proof of saturation (an `n=1024` point would separate "bounded"
from "log"), but the direction is unambiguous.

**4. The log model fits to ~3% everywhere.** `C = −0.535 + 0.688·log₂ n` predicts
`(2.22, 2.90, 3.59, 4.28, 4.97)` against actual `(2.15, 3.01, 3.56, 4.26, 4.97)` —
across the full 16× range in `n`.

## Consequence

The crude total bound gives `LO ≤ C/n` with `C ~ log n`, i.e.

```
crude bound  =  O(log n / n),   NOT  O(n^{-2/3}).
Target E needs  O(1/n).
```

> **The crude route is short by at most a LOGARITHM — and possibly by nothing —
> not by `n^{1/3}`.**

That is a materially different position. `n^{1/3}` is a genuine power-law deficit
that no bookkeeping removes; a single logarithm is the kind of loss that a dyadic
decomposition, or a slightly less crude bound (one that retains part of the
diagonal instead of dropping all of it), can plausibly absorb.

## Honest caveats

- **Range.** Five doublings (`16 → 512`). The `256→512` increment (0.364) refutes
  `n^{1/3}` (1.412) decisively and undershoots the log model (0.70), but
  separating "bounded" from "`log n`" needs `n = 1024`.
- **Spread is real.** At `n=64` the five primes span `1.967 – 4.224`. Medians over
  the ≥3 primes nearest `n²` are the right statistic, and points far off the
  critical line must not be mixed in (the low `n=64` outlier `p=3457` sits at
  `s/√p = 1.089`).
- **This does not close Target E.** It relocates the residual from a power to a
  logarithm. Whether that logarithm is removable is open.


## 5. Sharper: `C` is bounded, and its limit is derivable

Two identities, verified exactly (`p=257,n=16` and `p=1153,n=32`; the `totS` values
`22480`, `187520` also agree with an independent `Σ_ξ|P(ξ)|⁶/p²` computation):

```
totS = R_3 = #{(a,b,c,a',b',c') ∈ μ_n⁶ : Σa = Σa', Σa² = Σa'²}
ndP  = E_3⁺(μ_{n/2}) − D_3(n/2)
```

so `C = n·R_3 / (64·(E_3⁺ − D_3))`. Now feed in what is already known:
`R_3 → D_3(n) ≈ 6n³` (Target E's own content) and `E_3⁺(μ_h) ≈ h⁶/p` (annealed —
`c8996d3`), with `h = n/2`:

```
C  ≈  n·6n³ / (64 · h⁶/p)  =  6p/n²   →  6   on the critical line p ≈ n².
```

Measured against that prediction, at the prime nearest `n²`:

| n | p | C measured | `6p/n²` | ratio |
|--:|--:|--:|--:|--:|
| 64 | 4289 | 3.556 | 6.283 | 0.566 |
| 128 | 16001 | 4.431 | 5.860 | 0.756 |
| 256 | 67073 | 4.968 | 6.141 | 0.809 |
| 512 | 262657 | 5.261 | 6.012 | 0.875 |

The ratio rises to 1 **from below**, with deficits `0.434, 0.244, 0.191, 0.125` —
halving per doubling, i.e. an `O(1/n)` correction. So `C` is **bounded**; the
"logarithmic growth" of §1–§4 is the approach to the constant, not growth.

## 6. The honest consequence: this lands *on* (V), not around it

`C` bounded `⟺ R_3 = O(n³) ⟺` **Target E itself**. So measuring `C → 6` is
measuring Target E's truth (which was already known: `R_3/D_3 → 1`), not proving it.

What the crude route genuinely achieves is removing the *diagonal-subtraction*
circularity (§17's obstruction): the surviving object `Σ_Sol S = R_3` has a clean
closed character expression. But bounding `R_3` by characters **is** the 6th-moment
/ big-monodromy problem (V). So the crude bound is a legitimate *reformulation* that
lands squarely on (V) — it does not provide a path around it.

Net: the residual is not `n^{1/3}`, and not a logarithm; it is the whole of (V),
now stated as "bound `Σ_Sol S` by characters" with the correct constant known
(`6p/n²`) and the target `O(1)` rather than a growing quantity.

**Independently confirmed.** `c24ebab` reaches the same verdict by a different
route: simplifying `A(u,v)` to `W(u,v)/n` and applying orthogonality gives
`Σ_Sol S = (1/p²)Σ_{u,v}|W(u,v)|^{2κ} = R_κ(w=2, μ_n)` — verified exact 5/5 against
an independent codepath. That is the *character* derivation of the same identity
this note obtains *combinatorially* (`totS = R_3`, §5). Two independent methods,
one conclusion: **the quantity needing an upper bound is the `w=2` moment itself —
the base of the fold tower, i.e. the whole smooth-domain prize — not a new or
easier object.**


## 7. Correction to §5: the constant is set by the antipodal condensate

§5's `C ≈ 6p/n²` is **too crude** — it takes `ndP ≈ h⁶/p` (purely annealed) and so
predicts `C` growing without bound off the critical line. Measured, `C` *saturates*
there (n=64: 5.23 at `p=65729`, while `6p/n² = 96`). Diagnosis (direct measurement
of the parts):

- `totS = R_3 = D_3(n)` **exactly** (1536256) for `p ≥ 4289` — no accidental solutions.
- `ndP` saturates at `≈ 293760` instead of following `h⁶/p → 16335`.

The reason is **structural, not annealed**: `E_3⁺` has a `p`-independent floor from
**antipodal** triples — `(a, −a, b)` all share the sum `b`, and `−1 ∈ μ_h`. That
contributes `≈ 9h³ = 294912`, matching the measured `293760`. So

```
ndP  ≈  h⁶/p  +  9h³            (annealed  +  antipodal condensate)
C    ≈  6n / (n³/p + 72)
```

| n | p | s/√p | C measured | `6n/(n³/p+72)` | err |
|--:|--:|--:|--:|--:|--:|
| 64 | 4289 | 0.977 | 3.556 | 2.885 | 18.9% |
| 128 | 16001 | 1.012 | 4.431 | 3.782 | 14.6% |
| 256 | 67073 | 0.988 | 4.968 | 4.768 | 4.0% |
| 512 | 262657 | 0.999 | 5.261 | 5.269 | **0.2%** |
| 64 | 16193 | 0.503 | 4.849 | 4.354 | 10.2% |
| 64 | 65729 | 0.250 | 5.230 | 5.053 | 3.4% |

The fit improves monotonically with `n` and is exact to 0.2% at `n=512`. It also
explains the off-critical saturation: for `p ≫ n³` the model gives `C → n/12`
(`n=64`: predicted 5.33, measured 5.23).

**The conclusion of §5–§6 is unchanged and strengthened.** On the critical line
`C ≈ 6n/(n+72) → 6`: bounded, with an explicit `O(1/n)` approach. What changes is
the *explanation* of the finite-`n` deficit — it is not a slow logarithm but the
**antipodal condensate** term `9h³` in `ndP`, i.e. the crude bound's constant is
governed by `diagonal / (annealed + condensate)`. The condensate that (V) must
subtract is also what sets this constant.
