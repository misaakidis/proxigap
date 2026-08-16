# THE PRIZE — ROUND 104: U3 executed three ways — the contour, the geometric series, the complex plane — and the target sharpens 6×
**2026-08-16.** Asked to explore U3, geometric series, and the complex plane, with licence to invent
what is missing. All three turn out to be the same object seen from different sides — which is by now
the programme's signature — but the contour form **sharpens R103's target by a factor 6**, and the
geometric series converts the remaining question into an elementary Diophantine one.

> **A. THE CONTOUR: only `m ≲ 22` matter.** `e_s = (2πi)^{−1}∮G_w(T)T^{−s−1}dT` gives
> `log|e_s| ≤ −s·log r + Σ_{m≥1}(r^m/m)|K(mw)|`, optimised at `1/(1−r) = s/B`. Computing the tail:
>
> | `B` | `r*` | `1/(1−r*)` | **`M` with tail `< 0.01` nats** |
> |---|---|---|---|
> | 16 | 0.877 | 8.1 | 61 |
> | 32 | 0.754 | 4.1 | 28 |
> | **39** | **0.700** | **3.3** | **22** |
> | 48 | 0.631 | 2.7 | 17 |
>
> > **R103's target `max_{1≤m≤130}|K(mw)| ≤ 39` sharpens to `max_{1≤m≤22}|K(mw)| ≤ 39`** — twenty-two
> > exponential sums of 256 terms each, and everything beyond contributes less than `0.01` nats.
>
> **B. THE GEOMETRIC SERIES (verified).**
> `Σ_{m≤M}|K(mw)|² = Σ_{v,v'∈μ_n} Σ_{m≤M} e_p(m·w(v−v'))`, and **the inner sum is a geometric
> series**: `|·| ≤ min(M, 1/(2‖w(v−v')/p‖))`. **Verified at three cells: ratio `0.32`–`0.45 ≤ 1`.**
> This converts the exponential-sum question into a **Diophantine question about the difference set
> `w(μ_n − μ_n)` mod `p`.**
>
> **C. THE COMPLEX PLANE.** `G_w(T) = ∏_{j<n}(1+Tz_j)` has **all `n` zeros on the unit circle**
> (at `−\bar z_j`). `|e_s|` is large exactly when they *cluster*, and the cluster measure is the
> **Erdős–Turán discrepancy** — bounded by the same `K(mw)` with weights `1/m` and a cutoff. So the
> generating function, the contour integral and the zero-discrepancy are **one object**, and all
> three agree on the cutoff `M ≈ 22`.

---

## 1. Why the cutoff matters

R103 left `max_{1≤m≤s}|K(mw)| ≤ 39` with `s = 130`. The saddle point shows the weights `r^m/m`
decay fast enough that **`m > 22` is irrelevant**: with `B = 39`, `r* = 0.700`, and the tail
`n·Σ_{m>22}r^m/m < 0.01` nats — utterly negligible against a budget of `88` nats.

> Twenty-two sums instead of a hundred and thirty. That is not a proof, but it is a 6× smaller
> object, and each of the 22 is a completely explicit finite sum: `Σ_{v∈μ_{256}} e_p(mwv)`.

*(The saddle-point form is ~7.6 bits lossier than R103's exact `C(B+s−1,s)`; the crossover `B ≤ 39`
comes from the exact binomial and stands. The saddle's contribution is the cutoff, not the value.)*

## 2. The geometric series, and its honest limit

The identity is exact and verified. Its content:

`Σ_{m≤M}|K(mw)|² ≤ n·M + Σ_{v≠v'} min(M, 1/(2‖w(v−v')/p‖))`

— the diagonal gives `nM`, and every off-diagonal pair contributes a **geometric-series tail**
governed by how close `w(v−v')` comes to `0 mod p`.

> **This is a genuine change of subject**: from "bound an exponential sum" to "show a dilate of the
> difference set `μ_n − μ_n` avoids a neighbourhood of zero."

**But as an estimate it is currently worse than trivial**, and I want that stated: the average of
`1/(2‖y/p‖)` over uniform `y` is `≈ log p = 177`, so the off-diagonal contributes `≈ n²·log p =
2^{23.5}`, giving an average `|K|² ≈ 2^{19}`, i.e. `|K| ≈ 724 > n = 256`. **The bound is dominated
by pairs whose difference is near zero**, and it says nothing until those are controlled.

> **What it needs is exactly: how much of `w(μ_n − μ_n)` lies in a short interval mod `p`.**
> That is **R100's Gap 2, verbatim** — "does `μ_{256}` lie in a bounded-rank GAP / short interval?"
> — reached from a completely different direction. **Convergence, not progress**, but it is the
> third independent route into the same question, which raises confidence that the question is the
> right one.

## 3. The complex plane, and the partial converse

`G_w` has all zeros on `|T| = 1`, so it is determined (up to a constant) by the `n` angles
`θ_v = 2πwv/p`, `v ∈ μ_n`. Coefficient size and zero-clustering are the same phenomenon:

- **clustering ⟹ large coefficients**: if `wμ_n` lies in an interval of length `p/(2m)`, then all
  the points `mwv` lie within half a period and `|K(mw)|` is close to `n`;
- **large coefficients ⟹ clustering** is the Erdős–Turán direction, and it is *lossy* — `|K| ≥ 39`
  is `0.15n`, far weaker than "clustered".

So the clean statement is one-directional and I record it as such: **a short-interval concentration
of `wμ_n` would break the bound**, but the bound does not reduce *to* short-interval concentration.
The honest target remains the exponential sum itself.

## 4. The target, in its sharpest form

> **Open (104-A).** For `μ_{256} ⊂ 𝔽_p`, `p ≈ 2^{255}`, show
>
> > **`max_{1 ≤ m ≤ 22} |Σ_{v∈μ_{256}} e_p(m·w·v)| ≤ 39`  for every `w ≢ 0`.**
>
> Twenty-two explicit sums of 256 terms; `39 = n^{0.6607}`; and this **closes the attack side
> outright** — it subsumes the ternary criterion (R103 §2), pinning `δ* ≤ 0.4921875` unconditionally
> against every coset-structured attack.

For scale: the *typical* size of these sums is `√n = 16`, which would leave **60 bits of room**; the
trivial bound `256` fails by 224 bits. The whole question is the factor between 16 and 256.

## 5. Fences

§1's cutoff computation is exact arithmetic on the saddle-point bound; the value `39` is R103's and
carries its fences (including R83 §4's one-index ambiguity in `s`). §2's identity is proved and
verified at three cells, but its **estimate is currently worse than trivial** and I have recorded
that rather than presenting the identity as a bound. §3's forward implication is elementary; the
converse is Erdős–Turán and is lossy at our threshold, so the "clustering" reading must not be
quoted as an equivalence. §4 is a target, not a theorem: `n^{0.66}` savings for a subgroup of size
`p^{0.031}` is, as R103 said, very likely beyond current technology — what this round changes is
that it is now **22 sums rather than 130**, and that three independent routes (inverse
Littlewood–Offord, the geometric series, and short-interval concentration) all terminate on the same
Diophantine question about `μ_{256}`. **The prize is not proved.**
