# The `p=7937` "arithmetic outlier" re-examined — and the `v₂(p−1)` hypothesis refuted

*2026-07-21. Follow-up on the only fresh non-density signal at `m>4`
(`newton_obstruction_audit.md`: `N_sp = 3` at `n=64, m=6, p=7937 ≈ 1.94n²`, reported as "161× the
density null"). Two findings: the `v₂(p−1)` hypothesis is refuted, and the **161× headline
conflates units** — most of it is forced orbit quantization. Script inline (see git).*

---

## 1. The `v₂(p−1)` excess hypothesis — REFUTED

`7937 − 1 = 2⁸·31`, so `v₂(p−1) = 8` against `v = 6`: the domain sits inside a strictly larger
2-power subgroup, which is a natural mechanism (extra square roots available in `𝔽_p`). Tested at
`n=32, m=6` over 28 primes `p ≡ 1 (mod 32)`, measuring `G(0,0)` exactly (all `C(32,6) = 906192`
subsets):

```
    corr(v₂ excess, G(0,0)/null)  =  −0.064   (all 28)
                                  =  −0.242   (13 points with null > 0.5)

    v₂ excess = 0 : mean ratio 0.43,  max 4.40
    v₂ excess = 1 : mean ratio 1.22,  max 7.12
    v₂ excess = 2 : mean ratio 0.00,  max 0.00     ← highest excess, ZERO signal
    v₂ excess = 3 : mean ratio 0.00,  max 0.00
```

The primes with the *largest* excess (`257`, `641`, `769`, `1153`) give `G(0,0) = 0`. **[MEASURED]
No support; if anything the correlation is negative.** This joins `3|p−1`, Fermat-ness, `5|p−1`,
`7|p−1`, and `ω(p−1)` on the refuted list — every arithmetic predictor of the gas tested so far
has come back null.

## 2. The units problem: "161×" has a 54× quantization floor built in

Sporadics at `z=0` arrive in `μ_n`-orbits (if `p_1(M)=p_2(M)=0` then `p_1(cM)=c·p_1(M)=0`,
`p_2(cM)=c²p_2(M)=0`). So `G(0,0)` is a multiple of `n`, and **any nonzero observation is
automatically `≥ n`**. At `n=64, p=7937` the uniform null is `C(64,6)/p² = 1.19` subsets, so

```
    minimum possible nonzero ratio  =  n / null  =  64 / 1.19  =  53.8×
    observed                        =  192 / 1.19 =  161×  =  3 orbits
```

**53.8 of the 161 is forced by quantization, not by arithmetic.** The residual signal is
*3 orbits where 1 would already have produced a 54× headline*. Reporting it as "161× the density
null" against a subset-level null overstates the effect by conflating subset and orbit units.

## 3. The `n=32` analogue is fully consistent with Poisson — in orbit units

Converting the sweep to orbits (`G(0,0)/n` observed, `null/n` expected):

| `p` | orbits seen | orbit-null | `P(≥ seen)` under Poisson |
|---|---|---|---|
| 97 | 5 | 3.01 | 0.18 — normal |
| 193 | 2 | 0.76 | 0.17 — normal |
| 353 | 1 | 0.227 | 0.20 — normal |
| 449 | 1 | 0.140 | 0.13 — normal |
| 24 others | 0 | < 0.1 | normal |

**[MEASURED] At `n=32, m=6` the `z=0` gas is entirely consistent with a Poisson orbit model.**
The apparent "enhancement ratios" of 1.7–7.1× reported in subset units are pure quantization —
once the orbit-null drops below 1, seeing a single orbit *is* the smallest possible nonzero
outcome and inflates the subset-unit ratio without meaning anything.

## 4. Status of `p=7937` — unresolved, and not to be chased yet

In orbit units the datum is `3` orbits against an orbit-null of `0.0186`, which under a pure
Poisson model is genuinely rare (`P(≥3) ≈ 1×10⁻⁶`). So it is **not** fully explained by
quantization. But before treating it as an arithmetic discovery:

1. **It has not been independently verified.** It came from one meet-in-the-middle run at
   `n=64, m=6`; re-deriving it is expensive (`C(64,6) ≈ 7.5×10⁷`) and has not been done.
2. **Multiple testing is unaccounted.** The number of primes swept at `n=64` is not recorded in
   the source note. A `10⁻⁶` event over an unknown number of trials is not yet a `10⁻⁶` finding.
3. **The Poisson orbit-null may under-predict `z=0`**, which is a distinguished (dilation-fixed)
   fibre. §3 shows the model holds at `n=32`, but `n=32` never reaches orbit-nulls as small as
   `0.019`, so the tail is untested at the relevant scale.

**Recommendation: do not build on it.** The honest statement is *"one unverified datum, rare
under a null whose tail has not been validated at that scale, with the reported effect size
inflated by a units conflation."* Verifying it would need an independent `n=64` re-run plus a
recorded prime count — worth doing before any theory, not after.

## 5. Net

- `v₂(p−1)` excess: **refuted** — the sixth arithmetic predictor of the gas to come back null.
- The "161×" headline: **overstated**, 54× of it is orbit quantization.
- `n=32, m=6` `z=0` gas: **Poisson in orbit units**, no anomaly — another instance of the
  counting-generic diagnosis, now at the distinguished fibre.
- `p=7937`: **unresolved**, flagged not-to-chase pending verification and a trial count.

The broader lesson repeats: *every* time this corpus has found an apparent arithmetic anomaly in
the gas, closer accounting has reduced it to density, quantization, or sampling. That is six for
six, and it is the strongest empirical support the counting-generic diagnosis has.
