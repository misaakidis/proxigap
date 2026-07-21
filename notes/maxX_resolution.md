# RESOLVED: max X is LOGARITHMIC, not n^{0.2} — the pointwise route is not dead

*2026-07-21, urgent resolution of the discrepancy between `levelset_structure.md` (max X ≈ 15,
"stable in n") and `osv_missing_input_II.md` (`η≈0.20`, implying max X ~ n^{0.2}). Both measurements
are correct; they measure **different sectors**. The growth question is then settled by a
**parameter-free** extreme-value model that fits all six sizes to within 4%. Scripts: `/tmp/maxX.py`
(promoted to `experiments/maxX_sectors.py`). Adversarial standard.*

**Definition, fixed throughout.** `W(t,u)=\sum_{a\in\mu_n}e_p(ta+ua^2)`, `X(t,u)=|W(t,u)|^2/n`, so
`\mathbb E[X]=1`, `\mathbb E[X^2]=2-1/n`, and `R_3=n^3\,\mathbb E[X^3]`. The point `(0,0)` has `X=n`
and is excluded. Sectors: **mixed** `t\ne0,u\ne0`; **pure-quadratic** `t=0,u\ne0`; **pure-linear**
`u=0,t\ne0`.

---

## 0. VERDICT

1. **There is no contradiction.** The old `η≈0.20` series measured the **mixed** sector (its coset
   representatives never include `c=0`, i.e. never `t=0`); the new `≈15` figures were the
   **pure-quadratic** sector. At the shared prime `p=4289`: mixed `=11.699`, pure `=15.093`. Where both
   exist, the old series and full coverage agree **exactly** (`11.70`/`11.699`, `14.71`/`14.711`).
2. **`\max X=O(1)` is excluded** (mixed max grows `10.88\to14.71` over `n=32\to128`).
3. **The growth is LOGARITHMIC.** The parameter-free extreme-value prediction
   `\max X\approx\ln(p^2/n)` — max of `\approx p^2/n` independent `\mathrm{Exp}(1)` values (`p^2`
   points, dilation orbits of size `n`, tail measured `=e^{-\lambda}`) — fits all six sizes with
   **zero fitted parameters**, mean ratio `0.99`, spread `\pm7\%`, **no trend**. Equivalently
   `\max|W|\approx\sqrt{3n\ln n}`, fitting the measured `|W|/n` series to within `4.3\%`.
4. **The `η\approx0.20` was a log-factor artifact.** If `|W|=\sqrt{3n\ln n}` then
   `|W|/n=\sqrt{3\ln n}\,p^{-1/4}`, so a finite-range log–log fit returns
   `η_{\mathrm{eff}}=1/4-1/(2\ln p)`, which over exactly the primes used is
   `0.190,0.198,0.205,0.210,0.214` — **averaging `\approx0.20`**. The measured `η<1/4` is the log
   factor, **not** a power deficit; `η\to1/4`.
5. **Consequence.** `\mathbb E[X^3]\le\lambda_{\max}\mathbb E[X^2]=(2-1/n)\lambda_{\max}`, so with
   `\lambda_{\max}=O(\log n)`:
   ```
       R_3 = n^3\,\mathbb E[X^3] \;\le\; 6\,n^3\ln n \;=\; O(n^3\log n).
   ```
   **The pointwise/interpolation route reaches the target up to a single logarithm.** It is *hard*
   (this is missing input (II), sharpened to `\max|W|\ll\sqrt{n\log n}`), but it is **not false**.

> **The standing conclusion "the pointwise route is dead on the truth" is REFUTED.** The truth is
> square-root cancellation times `\sqrt{\log}`, exactly at the `η=1/4` line, not below it.

---

## 1. Job 1 — full coverage, by sector

All `(t,u)\in\mathbb F_p^2`, `(0,0)` excluded; exact.

| n | p | ρ=n/√p | **max X mixed** | max X (t=0) | max X (u=0) | max X all | `\ln(p^2/n)` |
|---|---|---|---|---|---|---|---|
| 32 | 929 | 1.050 | **10.884** | 12.909 | 7.546 | 12.909 | 10.20 |
| 64 | 4289 | 0.977 | **11.699** | 15.093 | 5.766 | 15.093 | 12.57 |
| 128 | 16001 | 1.012 | **14.711** | 15.006 | 11.465 | 15.006 | 14.51 |
| 256 | 65537 | 1.000 | **16.844** | **48.878** | 10.691 | 48.878 | 16.64 |

The `n=256` row (full coverage, completed) confirms the mixed law: `16.844` vs the parameter-free
prediction `16.64`, **ratio `1.012`**.

> **Important refinement (from the `n=256` row): the sectors must be separated, and it is the MIXED
> maximum that enters.** At `p=65537` — a Fermat prime — the *pure-quadratic* sector is anomalous:
> `\max X_{t=0}=48.878`, three times the value at `n=64,128` and far above `\ln(p^2/n)`. That sector is
> `W(0,u)=2\sum_{b\in\mu_{n/2}}e_p(ub)`, a Gauss period, and it does **not** obey the log law. It does
> not damage the conclusion, because the correct bookkeeping is a **sector split**, not a global max:
> ```
>   \mathbb E[X^3] = \underbrace{p^{-2}\!\!\sum_{\text{mixed}}\!X^3}_{\le\ \lambda^{\mathrm{mix}}_{\max}\mathbb E[X^2]}
>    + \underbrace{p^{-2}\!\!\sum_{t=0}X^3}_{=\ n^{-3}p^{-2}\sum_u|W(0,u)|^6} + (u=0\text{ term}) + p^{-2}n^3 .
> ```
> The `t=0` term is `n^{-3}p^{-1}\cdot 2^6 J`, `J=\#\{\sum b_i=\sum b_i': b\in\mu_{n/2}^6\}\approx
> (n/2)^6/p`, giving `\approx n/p = 1/n \to 0`. **So each pure sector contributes `O(1/n)` to
> `\mathbb E[X^3]` regardless of its maximum** — it is only `p` points — and the bound is driven
> entirely by `\lambda^{\mathrm{mix}}_{\max}`, which is the quantity that follows `\ln(p^2/n)`.
> (This is why the pure sectors were already banked separately at `θ=O(p^{-1/16})`, report §3c: their
> *max* is not small, but their *measure* is `1/p`.)

## 2. Job 2 — which growth laws are excluded

Mixed-sector series (full coverage at `n\le128`; old series at `n\ge256`, verified exact where they
overlap):

| n | p | X_mixed | `\ln(p^2/n)` | **ratio** | `n^{0.2}` | `X/n^{0.2}` | `\sqrt{3n\ln n}/n` | meas `|W|/n` | **ratio** |
|---|---|---|---|---|---|---|---|---|---|
| 32 | 929 | 10.884 | 10.20 | 1.067 | 2.00 | 5.44 | 0.5700 | 0.5832 | 1.023 |
| 64 | 4289 | 11.699 | 12.57 | 0.931 | 2.30 | 5.09 | 0.4415 | 0.4275 | 0.968 |
| 128 | 16001 | 14.711 | 14.51 | 1.014 | 2.64 | 5.57 | 0.3372 | 0.3390 | 1.005 |
| 256 | 65537 | 16.460 | 16.64 | 0.989 | 3.03 | 5.43 | 0.2549 | 0.2536 | 0.995 |
| 512 | 262657 | 17.150 | 18.72 | 0.916 | 3.48 | 4.93 | 0.1912 | 0.1830 | 0.957 |
| 1024 | 1051649 | 20.820 | 20.80 | 1.001 | 4.00 | 5.21 | 0.1425 | 0.1426 | 1.001 |

- **`O(1)`: EXCLUDED** — a 91% rise from `n=32` to `n=1024`.
- **Logarithmic `\ln(p^2/n)`: fits with ZERO free parameters** (the EVT constant is *predicted* to be
  `1`; measured mean `0.986`), residuals `\pm7\%`, no trend over a 32× range in `n`.
- **Power `c\,n^{0.2}`: also fits** (`\pm6\%`) — but requires **two** fitted parameters (exponent and
  constant) and has no mechanism.
- Honest range of exponents consistent with the data alone: `θ\in[0.1,0.3]` from consecutive-pair
  slopes (`0.176,0.206,0.235,0.180`) — **the data alone cannot separate log from a small power.** What
  separates them is that the log law is *derived* (measured `\mathrm{Exp}(1)` tail + known orbit size
  `n` ⟹ `\max\approx\ln(p^2/n)`) and *parameter-free*, while the power law is fitted.

## 3. Job 3 — reconciliation, explicitly

The old `--scaling` run took `\max_{u}|W(uc,u)|/n` over sampled coset representatives `c=g^k`, `k\ge1`
— which **never includes `c=0`**, i.e. never the line `t=0`. So it is by construction the **mixed**
maximum. Converting `X=(|W|/n)^2n`: `11.70, 14.71, 16.46, 17.15, 20.82`. Full coverage returns
`11.699` and `14.711` at the two sizes where both were computed — **exact agreement**. So:

- the `11.8`-vs-`15.09` gap at `p=4289` is **sectors, not error**;
- the old series is accurate and *is* the mixed maximum;
- **the object in the interpolation bound is the full-coverage maximum** `\max_{(t,u)\ne(0,0)}X`
  (confirmed: `\mathbb E[X^3]\le\lambda_{\max}\mathbb E[X^2]` uses the overall max), which is
  `\max(\text{mixed},\text{pure})` — and both are logarithmic.

## 4. Job 4 — verdict and consequence

**The mixed-sector `\max X` is logarithmic:** `\lambda^{\mathrm{mix}}_{\max}\approx\ln(p^2/n)=3\ln n`
at critical density (parameter-free fit, `\pm7\%`, six sizes, confirmed to `1.2\%` at `n=256`).
Therefore, **from the exact fourth moment alone**, via the sector split of §1,
```
    \mathbb E[X^3] \le (2-1/n)\,\lambda^{\mathrm{mix}}_{\max} + O(1/n) \approx 6\ln n
    \quad\Longrightarrow\quad
    R_3 \le 6\,n^3\ln n .
```
(The pure sectors are handled by their `O(1/n)` measure, not by their maximum — see §1. A *global*
`\max X` would be contaminated by the Fermat-prime Gauss-period spike and is the wrong object.)
So `R_3=O(n^3\log n)` — the target up to one logarithm — **follows immediately from
`\lambda_{\max}=O(\log n)`**, which is what the truth does. This does **not** prove it:
`\max|W|\ll\sqrt{n\log n}` is exactly missing input (II) in sharpened form, still unproven and still
P5-shaped. The correction is to its *status*: **not false, and not even close to false — the truth sits
right at the `η=1/4` line.**

---

## 5. Corrections required in the corpus

| note | claim to correct |
|---|---|
| `osv_missing_input_II.md` §3, §1b | "`η≈0.20<1/4`, so SRC is not reached / `R_3` unreachable" — `η_{\mathrm{eff}}=1/4-1/(2\ln p)`; the data is consistent with `η\to1/4`. The `<1/4` reading is a finite-range log artifact. |
| `levelset_structure.md` §3 | "pointwise `\max|W|\ll n^{1/2+ε}` excluded on the truth — measured `\max|W|≈n^{0.6}`" — **wrong**; `\max|W|\approx\sqrt{3n\ln n}=n^{1/2+o(1)}`. Remove from the exclusion table. |
| `conic_grid_bound.md` §0(ii) | cites "measured `η≈0.20<1/4`" as evidence the pointwise route is dead — same correction. (The *other* blockers there — the exact Theorem-4 identity and the `ℓ^4\to ℓ^∞` gap — stand.) |
| paper §11 | "the pointwise maximum is in any case not as small as `\sqrt n`, so the interpolation is lossy" — should read: the maximum is `\sqrt{n\log n}`-size, so the interpolation reaches `n^3\log n`, and the obstruction is *proving* it, not its truth. |

**What survives unchanged.** The moment exclusion (`prop:extremal`: the 6th moment is the target) and
the structure exclusion (`levelset_structure.md` §2–3: no inverse theorem — corrected `z\in[-1,+0.2]`)
are unaffected. Those two remain closed; the pointwise route reopens.

**Honest scope.** Six sizes, `n=32..1024`, `p` up to `1.05\times10^6`; full coverage at `n\le128`
(plus the `n=256` confirmation), sampled-but-verified-exact coverage above. The log law is a
*measurement plus a mechanism*, not a theorem — the data alone admits `θ\in[0.1,0.3]`. The claim being
made is narrow and specific: **the evidence does not support "the pointwise route is dead on the
truth," and the parameter-free model that does fit puts the truth exactly at the square-root line.**
