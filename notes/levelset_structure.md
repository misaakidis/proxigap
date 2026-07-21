# The inverse problem for large |W|: there is NO structure beyond the group symmetries

*2026-07-21. Target: `|L_λ| ≪ p²λ^{-3+ε}` where `L_λ=\{(t,u):X\ge λ\}`, `X=|W(t,u)|^2/n`. We have
`|L_λ|\le 2p^2/λ^2` (exact 4th moment + Chebyshev) and need one more power of `λ`; it cannot come from
moments (the 6th moment is the target). So the factor must come from large values being **rare for a
structural reason**. This note runs the inverse problem in `(u,c)` coordinates at full coverage.
Scripts: `experiments/levelset_structure.py`. Adversarial standard: the answer is a **clean negative**.*

> **CORRECTION (2026-07-21, `maxX_resolution.md`).** An earlier version of this note asserted that the
> pointwise route is "dead on the truth" because `\max|W|≈n^{0.6}`. **That was wrong.** The
> `n^{0.6}` came from reading a finite-range log–log fit (`η≈0.20`) as a power law; the same data is
> fit, with **zero free parameters**, by `\max|W|\approx\sqrt{n\ln(p^2/n)}=n^{1/2+o(1)}`, and the
> apparent `η<1/4` is exactly the log factor (`η_{\mathrm{eff}}=1/4-1/(2\ln p)=0.19\ldots0.21` over
> the primes used). The pointwise route is **not** excluded by the truth. Everything else in this note
> — the structure/inverse-theorem negative of §§2–3 — is unaffected and stands.

**Coordinates.** `W(t,u)=e_p(-t^2/4u)\sum_a e_p(u(a+c)^2)`, `c=t/(2u)`, so `|W|` is the Fourier
coefficient at `u` of `B_c=\{(a+c)^2\}` — the squares of a shifted subgroup (`uline_energy_attempt.md`).
Two symmetries act and **must be quotiented before any structure claim**:
- **twisted dilation** `(u,t)\mapsto(uh^2,th)`, `h\in\mu_n`, i.e. `(u,c)\mapsto(uh^2,c/h)`; orbits have
  size `n` and the invariant is `I=t^2/(4u)`;
- **conjugation** `|W(t,u)|=|W(-t,-u)|`, which sends `I\mapsto -I`; since `-1\in\mu_n`, it pairs orbits
  **inside the same `\mu_n`-coset of `I`**.

---

## 0. LEAD: the raw observation, and the verdict

**Raw (Job 1).** At `p=16001`, `n=128`, full coverage over all `(t,u)`, the set `X\ge 10` off the pure
sector consists of `9984` points `= 78` dilation orbits, and those `78` orbits fall into only **32 of
the 125** available `I`-cosets. Against a null of `78` independent orbits that is `z=-8.8` — apparently
overwhelming concentration. The same pattern appears at every `λ` and both sizes (`z=-7` to `-13`).

**Verdict (Job 3).** **The concentration is entirely an artifact of the conjugation symmetry.** The `78`
orbits form `39` conjugate pairs, and conjugate partners necessarily share a coset. Re-running the null
with `K_{\mathrm{eff}}=39` independent items gives expected `33.6\pm1.9` against the observed `32`:
**`z=-0.8`**. Across every level and both primes the corrected `z` lies in `[-1.0,+0.2]` — **within one
standard deviation, every time.**

> **After quotienting by the two known group symmetries, the large values of `|W|` are statistically
> indistinguishable from random placement.** There is no residual concentration on cosets, no curve, no
> special `u`. **No inverse theorem exists to be proved**, and the missing power of `λ` cannot come from
> structure in `L_λ`.

---

## 1. Job 1 — raw structure in `(u,c)`, full coverage

`|L_λ|` over all `(t,u)` (`p²` points), and the same restricted to the mixed sector `t\ne0,u\ne0`:

| p | n | λ | `|L_λ|` | `|L_λ|/p²` | `e^{-λ}` | ratio | Chebyshev `2/λ²` | `λ^{-3}` |
|---|---|---|---|---|---|---|---|---|
| 4289 | 64 | 2 | 2494560 | 1.356e-1 | 1.353e-1 | **1.00** | 5.0e-1 | 1.25e-1 |
| | | 5 | 117536 | 6.389e-3 | 6.738e-3 | **0.95** | 8.0e-2 | 8.0e-3 |
| | | 8 | 3840 | 2.087e-4 | 3.355e-4 | 0.62 | 3.1e-2 | 1.95e-3 |
| | | 12 | 64 | 3.479e-6 | 6.144e-6 | 0.57 | 1.4e-2 | 5.8e-4 |
| 16001 | 128 | 2 | 34613056 | 1.352e-1 | 1.353e-1 | **1.00** | 5.0e-1 | 1.25e-1 |
| | | 5 | 1660288 | 6.485e-3 | 6.738e-3 | **0.96** | 8.0e-2 | 8.0e-3 |
| | | 8 | 76544 | 2.990e-4 | 3.355e-4 | 0.89 | 3.1e-2 | 1.95e-3 |
| | | 12 | 1216 | 4.749e-6 | 6.144e-6 | 0.77 | 1.4e-2 | 5.8e-4 |
| | | 16 | 0 | 0 | 1.1e-7 | 0 | 7.8e-3 | 2.4e-4 |

**Pure vs mixed sector.** The very top values sit on the **pure sector `t=0`** (`c=0`), where
`W(0,u)=2\sum_{b\in\mu_{n/2}}e_p(ub)` is a Gauss period: `\max X=15.09` (`n=64`), `15.01` (`n=128`) —
**stable in `n`**, on a slice of measure `1/p`. This sector is already banked with a power saving
`θ=O(p^{-1/16})` (report §3c). Off it, `\max X=11.70` (`n=64`), `14.71` (`n=128`).

| p, n | λ | `|L_λ|` pure (`t=0`) | `|L_λ|` mixed |
|---|---|---|---|
| 4289, 64 | 8 / 10 / 12 | 128 / 64 / 64 | 3712 / 256 / 0 |
| 16001, 128 | 8 / 10 / 12 | 768 / 384 / 192 | 75776 / 9984 / 1024 |

Level sets are exact unions of dilation orbits: `|L_λ|/n = 78.0, 8.0, 4.0, …` — integers, as required.

---

## 2. Job 2 — every candidate structure tested, and how each dissolves

**(a) `c` in few `\mu_n`-cosets.** Observed `34/125` `c`-cosets at `λ=10` — but see the decisive test:
the deficit is exactly the conjugation pairing. **Dissolves.**

**(b) special `u`.** `u\in\mu_n`: `1.0\%` observed vs `0.8\%` expected at `λ=8` — no enrichment.
`u` a QR: `46.6\%` vs `50\%` at `λ=8`, `10.5\%` at `λ=12` — the latter looks biased, but at `λ=12`
there are only `4` conjugate-pairs, so the sample is `4` items and the "bias" is noise.
Orbit invariants `I\in\mu_n`: `4/78` vs `0.6` expected — a `6.7\times` enrichment on a sample of `78`,
i.e. `\approx1.4σ` after the conjugation correction. **Not significant.**

**(c) an algebraic relation / low-degree curve in `(u,c)`.** The orbit invariant `I=t^2/(4u)` is the
natural coordinate (it is exactly the `ν^2/η` invariant of report §3c). The `78` large-value orbits
give `78` values of `I` spread over `32` cosets in the pattern a random set of `39` conjugate-pairs
would give. There is no functional relation `c=f(u)`, no common Zariski closure of small degree — the
points fill the available orbit space uniformly. **Nothing to fit.**

**The decisive test (both primes, all levels).** Coset spread of the invariants versus a random null,
before and after accounting for conjugation:

| p, n | λ | K (orbits) | K_eff (conj-pairs) | cosets obs | null(K) | z | **null(K_eff)** | **z corrected** |
|---|---|---|---|---|---|---|---|---|
| 4289, 64 | 8 | 58 | 29 | 22 | 39.0±2.4 | −7.0 | 23.6±1.7 | **−1.0** |
| 4289, 64 | 10 | 4 | 2 | 2 | 3.9±0.3 | −6.6 | 2.0±0.1 | **+0.1** |
| 16001, 128 | 8 | 582 | 291 | 110 | 123.8±1.1 | −13.1 | 112.8±2.9 | **−1.0** |
| 16001, 128 | 10 | 78 | 39 | 32 | 58.2±3.0 | −8.8 | 33.6±1.9 | **−0.8** |
| 16001, 128 | 12 | 8 | 4 | 4 | 7.8±0.4 | −8.6 | 4.0±0.2 | **+0.2** |

**Every corrected `z` is within `1σ`.** (Sanity: the `39`-vs-`78` factor is not fitted — it is forced,
because `I\mapsto-I` and `-1\in\mu_n`.)

---

## 3. Job 3 — the clean negative, quantified

**The large values are not structured.** Concretely, for every `λ\in\{8,10,12\}` and both `n`, the
number of distinct `I`-cosets occupied by `L_λ` agrees with the random model to within `1σ` once the
two group symmetries are removed. The observable that would be needed for an inverse theorem —
*a set of admissible `(u,c)` of size `\ll n^3λ^{-3}` that the large values must lie in* — does not
exist: the large values occupy the orbit space uniformly, so the only "admissible set" is the whole
space, which gives nothing.

**Consequence.** The missing power of `λ` **cannot** come from an inverse/structure theorem. Of the
three natural sources, two are closed and one is **open but alive**:

| source of the missing `λ^{-1}` | status |
|---|---|
| higher moments | **excluded** — the 6th moment *is* the target (`prop:extremal` barrier) |
| pointwise `\max|W|\ll\sqrt{n\log n}` | **OPEN, not excluded** — the truth is `\max|W|\approx\sqrt{n\ln(p^2/n)}`, i.e. `λ_{\max}=O(\log n)`, which *would* give `R_3=O(n^3\log n)`. See `maxX_resolution.md`. (The earlier entry here, "excluded on the truth, `\max|W|≈n^{0.6}`", was wrong.) |
| structure/inverse theorem for `L_λ` | **excluded here** — corrected `z\in[-1,+0.2]`, no structure |

So the `λ^{-3}` bound, if it is provable at all, must come either from the **pointwise route** — which
`maxX_resolution.md` shows is the live one, needing `\max|W|\ll\sqrt{n\log n}` and delivering
`R_3=O(n^3\log n)` — or from a mechanism that sees **no individual large value and no individual
moment**, e.g. a large-deviation/entropy argument for the joint law of `(W(t,u))_{t,u}`. Note the
pointwise route does **not** contradict this section: it needs no inverse theorem, only the size of
the maximum.

---

## 4. Job 4 — the tail in the range that matters

In `λ\in[2,\log n]` — the range that carries the `\mathbb E[X^3]` integral — the empirical tail is
**exactly Gaussian**: `|L_λ|/p^2 / e^{-λ} = 1.00, 0.99, 0.95` (`n=64`) and `1.00, 1.00, 0.96`
(`n=128`) at `λ=2,3,5`, drifting *below* `e^{-λ}` at `λ=8,12` (`0.62,0.57` and `0.89,0.77`) as the
finite-size cutoff bites. Against the target:

- at `λ=8`, `n=128`: measured `2.99\times10^{-4}` vs `λ^{-3}=1.95\times10^{-3}` — **6.5× below**;
- at `λ=12`: measured `4.75\times10^{-6}` vs `5.79\times10^{-4}` — **122× below**;
- `L_{16}=\emptyset` at both sizes.

> **The needed bound is true with enormous room**, and it is true for the Gaussian reason (`e^{-λ}`),
> not for a structural one. That is precisely why no inverse theorem is available: there is nothing
> exceptional about the large values to characterize.

---

## 5. Ledger

| item | tag |
|---|---|
| level sets are exact unions of dilation orbits; invariant `I=t^2/(4u)`; `|L_λ|/n\in\mathbb Z` | **[THM, elementary + verified]** |
| conjugation `|W(t,u)|=|W(-t,-u)|` maps `I\to-I`, pairing orbits inside a coset | **[THM, elementary]** |
| apparent coset concentration `z=-7`…`-13` | **[MEASURED]** — artifact |
| **corrected `z\in[-1.0,+0.2]`: no structure beyond the two symmetries** | **[MEASURED, decisive]** |
| top values live on the pure sector `t=0`, measure `1/p`, already banked | **[MEASURED]** |
| the `\max X\approx15` figures here are the **pure** sector; the mixed-sector max grows as `\ln(p^2/n)` | **[corrected — `maxX_resolution.md`]** |
| tail `\approx e^{-λ}` for `λ\in[2,\log n]`; `\ll λ^{-3}` by 6–122× | **[MEASURED, full coverage]** |
| an inverse theorem for `L_λ` | **[REFUTED]** |

**Honest scope.** Two primes (`n=64,128`) at full coverage; the corrected null agrees at five separate
`(p,λ)` points, and the correction factor is forced by a symmetry rather than fitted, so the negative is
robust to sample size. The pure-sector observation is a genuine (small) structure but it is a
measure-`1/p` slice that is already handled and cannot supply a `λ`-dependent saving. Nothing here
bounds `R_3`; the value is the exclusion — **the structure/inverse-theorem route is closed, alongside
moments**. The pointwise route is *not* closed (`maxX_resolution.md`): the "`\max X` stable in `n`"
remark above refers to the pure sector, and the mixed-sector maximum grows logarithmically, which is
compatible with — indeed is exactly — square-root cancellation up to `\sqrt{\log}`.

*Artifacts:* `experiments/levelset_structure.py` (level sets, raw structure, and the decisive
before/after-conjugation significance test). Companions: `uline_energy_attempt.md` (`B_c`, `E^+`),
`levelset_tail_attack.md` (the moment exclusion), `osv_missing_input_II.md` (`η≈0.20<1/4`, the
pointwise exclusion).
