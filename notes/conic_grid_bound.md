# The conic-grid count T(c,δ): what it is, what is provable, and why it cannot reach R₃

*2026-07-21, route (2). Object: `T(c,δ)=\#\{(x,y)\in\mu_n^2:(x-y)(x+y+c)=δ\}`, `δ≠0`, uniform in
`c,δ`, at `n≍\sqrt p`. Jobs run in the order instructed — **the payoff check (Job 3) first, and it is
decisive and negative**. Jobs 1/2/4 are completed anyway because the object is `[NOT FOUND]` in the
literature (`lit_sweep20` §1B) and its characterization + full-coverage measurement are worth
recording. Scripts: `experiments/conic_grid.py` (exhaustive over all cosets). Adversarial standard.*

---

## 0. JOB 3 FIRST — the payoff is INSUFFICIENT for every reachable θ

Chain: `E^+(B_c)=\sum_δ T(δ)^2 ≤ T(0)^2+(\max_{δ≠0}T)\cdot\sum_{δ≠0}T`, with `\sum_δ T=n^2`,
`T(0)=n+O(1)`, so `T\ll n^θ ⟹ E^+(B_c)\ll n^{2+θ}`. Four independent blockers stop it there.

**(i) The sum over `c` is already an exact identity — there is no room to improve.**
`uline_energy_attempt.md` Theorem 4 (exact, integer-verified):
```
    Σ_{c≠0} E^+(B_c) = p(2n^2-n) + n^4 - E^+(μ_n) - E^+(μ_n^2)  ≈ 3n^4  at p≍n^2.
```
A per-`c` bound `E^+\ll n^{2+θ}` summed over the `≍n^2` cosets gives `n^{4+θ}`, which for **any `θ>0`
is weaker than the exact value**. Only `θ=0` matches — and `θ=0` is what Theorem 4 already delivers on
average, for free. **`T`-bounds contribute nothing in aggregate.**

| n | `θ=0` | `θ=1/2` | `θ=2/3` | EXACT (Thm 4) |
|---|---|---|---|---|
| 64 | 1.7e7 (informative) | 1.3e8 | 2.7e8 | 5.0e7 |
| 256 | 4.3e9 (informative) | 6.9e10 | 1.7e11 | 1.3e10 |
| 1024 | 1.1e12 (informative) | 3.5e13 | 1.1e14 | 3.3e12 |

**(ii) The `ℓ^4→ℓ^6` step needs square-root cancellation, independent of `θ`.** Decomposing the
plane into rays and using `Σ_u|W_c|^6 ≤ (\max_u|W_c|)^2\cdot p\,E^+(B_c)`:
```
    R_3 ≤ (1/p)\,M^2 Σ_{c}E^+(B_c) = 3M^2 n^4/p = 3M^2n^2 ,   M:=\max_{(t,u)≠0}|P(t,u)| .
    R_3 ≪ n^3  ⟺  M ≪ \sqrt n  ⟺  η ≥ 1/4.
```
**Even a perfect conic bound `T=O(1)` (`θ=0`) gives only `E^+=O(n^2)` and still leaves
`R_3 ≤ 3M^2n^2`, requiring `M≪\sqrt n`.** OSV gives only `η_2=1/54`. The conic count does not touch
`M` at all — and `M` is the binding quantity. *(Correction 2026-07-21: an earlier version cited
"measured `η≈0.20<1/4`" here as further evidence. That reading is withdrawn — `maxX_resolution.md`
shows the truth is `M≈\sqrt{n\ln(p^2/n)}`, i.e. `η\to1/4` up to `\sqrt{\log}`. This does **not**
weaken the blocker: the point stands that `T` cannot reach `M`, and it is now sharper — the live
route runs through `M`, not through `T`.)*

**(iii) `ℓ^4→ℓ^∞` is lossy.** `M ≤ (pE^+)^{1/4} ≤ (n^2\cdot n^{2+θ})^{1/4}=n^{1+θ/4}≥n` — trivial for
every `θ≥0` (`levelset_tail_attack.md`: `ℓ^4` never controls `ℓ^∞`).

**(iv) The Shkredov route `T` would feed is structurally inapplicable at `√p`.** It needs `N_3` to be
the main term, but `D_3≍n^3 ≫ N_3=n^6/p^2≍n^2` below `p^{2/3}` (`annulus_R3_extension.md` §2(d);
paper `prop:no-crossing`, verified in `review_correctness.md`).

> **Verdict: no reachable `θ` — not `2/3`, not `1/2`, not even `T=O(1)` — yields `R_3≪n^3`.** The
> conic count is the right analogue of `|H∩(H+δ)|` for the *constrained* (Shkredov) problem, but our
> `R_3` is *unconstrained* and at `√p` the binding quantity is the pointwise `M`, which `T` cannot
> reach. **Route (2) should not be invested in for the prize.** §§1–4 record what the object is
> anyway, since it is a clean open problem in its own right.

---

## 1. Job 1 — what `T` actually is

Substituting `(u,v)=(x-y,\;x+y+c)` (a linear isomorphism, `p` odd) turns the conic into the
**modular hyperbola** `uv=δ`, with inverse `x=(u+v-c)/2`, `y=(v-u-c)/2`. So
```
    T(c,δ) = \#\{\,u≠0 : (u+δ/u-c)/2 ∈ μ_n \text{ and } (δ/u-u-c)/2 ∈ μ_n \,\}
           = \#\bigl( \{uv=δ\} \cap M(\mu_n\times\mu_n) \bigr),  M = \text{shear } (x,y)\mapsto(x-y,x+y+c).
```
The curve is a smooth conic, **genus 0**, rationally parametrized by `u`.

**`c=0` degenerates to the classical case.** `(x-y)(x+y)=x^2-y^2=δ`, and `x\mapsto x^2` maps `μ_n`
2-to-1 onto `μ_{n/2}`, so
```
    T(0,δ) = 4\,\bigl|\mu_{n/2} \cap (\mu_{n/2}+δ)\bigr| .
```
**Verified exactly** for all `δ<400` at `p=257,929,4289` (`conic_grid.py`): `True, True, True`. So at
`c=0` the object *is* the shifted-subgroup intersection that Heath-Brown–Konyagin / García–Voloch /
Vyugin–Shkredov bound.

**`c≠0` is a genuine deformation.** The shear `M` sends the multiplicatively structured grid
`μ_n\times\mu_n` to an affine image with **no multiplicative structure**: `μ_n\times\mu_n` is a
subgroup of `𝔾_m^2`, but `M(\mu_n\times\mu_n)` is not a coset of any subgroup for `c≠0` (the `+c`
translate breaks it). This is exactly why the Cilleruelo–Garaev "hyperbola in a box" technology does
not transfer — we have a *sheared subgroup grid*, not a box.

**Answer to (a)/(b)/(c):** (a) only at `c=0`, where it is exactly `|H∩(H+δ)|` for `H=μ_{n/2}`;
(b) yes, genus-0 curve meeting the grid; (c) for `c≠0` it is **genuinely new** — a modular hyperbola
against a sheared subgroup grid, with the shear destroying the structure every available tool needs.

---

## 2. Job 2 — what can be proved, tool by tool

| tool | applies at `|H|≍\sqrt p`? | what it gives |
|---|---|---|
| Weil + completion | yes | `T ≪ n` — **trivial** at critical density (index `D≍\sqrt p` cancels the `\sqrt p` saving) |
| HBK / García–Voloch / Vyugin–Shkredov `|H∩(H+δ)|≪|H|^{2/3}` | **yes, but only `c=0`** | `T(0,δ)≪n^{2/3}` ✓ (via the exact degeneration above) |
| Cilleruelo–Garaev modular hyperbolae | **no** — needs a box/interval; we have a sheared subgroup grid | — |
| Corvaja–Zannier / Kerr–Mérai–Shparlinski subgroup-curve | applies formally (`d=2`, grid `μ_n\times\mu_n`) but **vacuous**: `4d^{4/3}p^{2/3}+3p ≈ 3p ≍ 3n^2 ≫ 2n` | worse than trivial (`curvecount_eta_improvement.md` §4: loose by `p^{3/4}`) |
| **⚠ REFINED 2026-07-21 (`audit_refs_recent.md`)** — the "vacuous" verdict above is **too pessimistic as a blanket statement**. **Makarychev–Vyugin** (*Solutions of Polynomial Equations in Subgroups of `𝔽_p^*`*, Arnold Math J 2019, `refs/019-0112.pdf`) **Thm 2 gives `\|G\|^{2/3}`** — in our normalisation `n^{2/3}`, which is **non-vacuous and better than our banked Weil `O(n^{3/4})`**, with the side conditions satisfied at `p ≈ n²`. | **(R7) still does not close**: M–V Thm 2 hypothesises `P(0,0) = 0`, which excludes our `m=4` conic `b²+bc+c²+b+c+1` (constant term `1`), and translation does not preserve the subgroup grid — only the scalings already in the theorem do. Correct verdict: **not vacuous, but needs M–V Thm 2 extended to non-zero constant term.** That is a specific, answerable external ask. Note M–V is strictly **plane curves**, so the `m ≥ 5` / dimension-`≥2` `[NOT FOUND]` is unaffected. |
| Rudnev point–plane | formally yes, but `|P|=n^2=p` is full-plane scale | `≫n` — trivial (same collapse as `curvecount_eta_improvement.md` §1) |
| Stevens–de Zeeuw point–line | needs `|P|` well below `p`; ours is `≍p` | nothing |

> **Provable today: `T(0,δ)≪n^{2/3}` (the `c=0` slice only). For `c≠0` nothing beats the trivial
> `T≪n`.** This is precisely the `[NOT FOUND]` of `lit_sweep20` §1B, and §1 explains *why*: every tool
> in the list needs either multiplicative structure (destroyed by the shear) or a box (we have none) or
> a sub-`p` point count (we are at `p`).
>
> I did **not** obtain `T≪n^{2/3}` for `c≠0`. The `c=0` proof works only because squaring converts the
> conic into the *linear* shifted-subgroup problem; for `c≠0` there is no such conversion, and I see no
> substitute. Given §0, I did not push further.

---

## 3. Job 4 — full-coverage numerics (and a correction to my earlier reading)

Exhaustive over **all** `D=(p-1)/n` cosets `c` (`T` depends on `c` only through its coset, since
`(x,y)\mapsto(λx,λy)` gives `T(c,δ)=T(c/λ,δ/λ^2)`), and over **all** `δ≠0`:

| p | n | #cosets | `max_{c,δ} T` | `/\sqrt n` | `/n^{2/3}` | trivial `n` |
|---|---|---|---|---|---|---|
| 257 | 16 | 16 | 6 | 1.50 | 0.94 | 16 |
| 929 | 32 | 29 | 7 | 1.24 | 0.69 | 32 |
| 4289 | 64 | 67 | 9 | 1.13 | 0.56 | 64 |
| 16001 | 128 | 125 | 10 | 0.88 | 0.39 | 128 |

- **`max T ≪ n^{2/3}` comfortably** (ratio `0.94→0.39`, decreasing) — the truth is below the line-case
  exponent, as expected.
- **Correction to `uline_energy_attempt.md`:** I earlier reported `max_δ T = Θ(\sqrt n)` from a *sample*
  of cosets. With full coverage the maximum is `6,7,9,10`, with `max/\sqrt n = 1.50,1.24,1.13,0.88`
  **decreasing through 1**. A log-log fit gives `n^{0.257}`, but **that exponent is not trustworthy**:
  the values are single-digit integers over a 3-octave range, where fit noise dominates. The defensible
  statement is `max T ≲ \sqrt n` and `≪ n^{2/3}`, with the growth plausibly slower than `\sqrt n`;
  the earlier `Θ(\sqrt n)` should be read as an upper envelope, not an order of growth.

---

## 4. Ledger

| item | tag |
|---|---|
| `T(0,δ)=4|μ_{n/2}∩(μ_{n/2}+δ)|` — the `c=0` slice IS the classical shifted-subgroup intersection | **[THM, exactly verified]** |
| `c≠0`: modular hyperbola `uv=δ` vs **sheared** subgroup grid; genus 0; multiplicative structure destroyed | **[THM, elementary]** |
| `T(0,δ)≪n^{2/3}` via HBK/GV/VS | **[THM, cited]** — `c=0` only |
| `T(c,δ)≪n^{2/3}` for `c≠0` | **[OPEN / NOT FOUND]** — every listed tool fails, with the reason identified |
| full-coverage `max_{c,δ}T = 6,7,9,10` for `n=16..128`; `≪n^{2/3}`, `≲\sqrt n` | **[MEASURED, exhaustive]** |
| earlier `Θ(\sqrt n)` reading | **corrected** — upper envelope, not an order of growth |
| **`T≪n^θ ⟹ R_3≪n^3` for some reachable `θ`** | **[REFUTED]** — four independent blockers (§0) |

**Honest scope.** The negative in §0 is the load-bearing output and it is robust: blocker (i) is an
exact identity, (ii) is arithmetic, (iii) is the standard `ℓ^4`/`ℓ^∞` gap, (iv) is a banked structural
fact. Notably **even `T=O(1)` — the strongest conceivable conic bound — leaves `R_3` needing
`M≪\sqrt n`**, so this route cannot be rescued by a better exponent. The positive outputs are the
exact `c=0` degeneration (which pins the object against the classical literature and shows precisely
where the deformation begins), the identification of the shear as the obstruction, and the corrected
full-coverage measurement. Nothing here bounds `R_3`; the binding quantity remains the pointwise
maximum `M`, i.e. missing input (II).

*Artifacts:* `experiments/conic_grid.py`. Companions: `uline_energy_attempt.md` (Thm 1, Thm 4),
`osv_missing_input_II.md` (`η` and the `1/4` line), `annulus_R3_extension.md` (`p^{2/3}` floor),
`curvecount_eta_improvement.md` (CZ/Rudnev vacuity), `lit_sweep20` §1B (`[NOT FOUND]`).
