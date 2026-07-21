# OSV "Weil sums over small subgroups" vs missing input (II): conditional analysis

*2026-07-20, follow-on to `uline_energy_attempt.md` (Theorem 4, the u-line ray identity) and
`lit_sweep20_pointwise_FF_circle_annulus.md` §1A/A5. Target paper: Ostafe–Shparlinski–Voloch,
arXiv:2211.07739, "Weil sums over small subgroups". Tags per corpus discipline; ~50% retraction rate.*

> **UPGRADE (2026-07-20, post-fetch).** The verbatim statement is now in hand
> (`fetch_OSV_Shkredov_2003.md`). **All five checklist items of §2 PASS against the verbatim text
> (§5).** The conditional analysis (§§1–3) is therefore promoted to the **final theorems of §6**:
> missing input (II) is closed with explicit `θ = p^{−1/54}`; the tower-regime conditioned-`R_k`
> lemma is closed for `κ > 81`; and — a bonus not in the original conditional — OSV makes the
> `annulus_R3_extension.md` anchor extension **UNCONDITIONAL** on `(p^{2/3+ε}, p^{3/4})`. `R_3 ≤ Cs³`
> at `κ=3` and the `δ_N` critical rung remain open (§8). Read §§5–8 for the upgraded statements;
> §§1–4 are retained as the derivation.

*Original framing (retained): (a) conditional analysis assuming the stated shape, (b) checklist,
(c) measured decay `η`.*

**Stated OSV shape (as surfaced).** For `f ∈ 𝔽_p[x]`, `deg f = n_f ≥ 1`, and `G ≤ 𝔽_p^×` of order
`τ ≥ p^{3/7+ε}`,
```
    S(G;f) = Σ_{x∈G} e_p(f(x))  ≪  τ · p^{−η_{n_f}(ε)},        η_{n_f}(ε) > 0.
```
**Our object.** `W(η,ν) = Σ_{r∈μ_n} e_p(η r² + ν r)` is exactly `S(μ_n; f)` with `f(x)=η x²+ν x`,
`n_f = 2` (when `η≠0`), `G = μ_n`, `τ = n ≍ p^{1/2}`. Since `1/2 ≥ 3/7 + ε` for `ε ≤ 1/2−3/7 = 1/14`,
**OSV applies at the critical shape** and yields, for a fixed `ε∈(0,1/14]`,
```
    |W(η,ν)|  ≪  n · p^{−η_2(ε)}    for all η ≠ 0  (uniform in the coefficients — TO BE VERIFIED, §2).
```
Write `θ := p^{−η_2(ε)}`. This is a **power saving**, stronger than the fixed `θ<1` the corpus asks.

---

## 1. Conditional analysis: what it closes, what it does not

### 1a. Missing input (II) — CLOSED (given uniformity). Tower-regime lemma killed outright.

`conditioned_Rk_route.md` §3 needs exactly `max_{(η,ν)≠0}|W(η,ν)| ≤ θ n` with `θ<1` fixed, and notes
the tower regime has `κ = Θ(n) = Θ(√p)`. Its off-diagonal contribution is
`≤ p²·θ^{2κ}·n^{2κ}/p²`, negligible once `2κ·log(1/θ) > 2 log p`. **Substituting the OSV power
saving `θ = p^{−η_2}`:**
```
    2κ·η_2·log p > 2 log p   ⟺   κ > 1/η_2   =  O(1).
```
Including brainstorm-A's §7 correction (the `W`'s appear in **products at correlated frequencies**,
and the total cost of summing over the `≤ p²` frequency pairs is `p²`, i.e. the sharper
`2κ log(1/θ) > 3 log p`): the condition becomes `κ > 3/(2η_2) = O(1)`. Either way it is a **fixed
constant** (`≈ 5–8` at the measured `η_2≈0.20`, §3). **The tower regime has `κ = Θ(√p) ≫ 1/η_2`, so
every rung satisfies it with astronomical room.** So — conditional on OSV holding uniformly in the
coefficients — the **tower-regime conditioned-`R_k` lemma (`conditioned_Rk_route.md` §3, the input
brainstorm A targets) is a THEOREM for all `κ ≥ ⌈3/(2η_2)⌉`, i.e. the entire tower.** Two upgrades on
brainstorm A:
- A needed only a fixed `θ<1` and got "`≤ O(1)` bad frequencies per row"; OSV's power saving gives
  `max|W| ≤ θn` with **no exceptional set at all** — the census is not "`O(1)` bad `u`", it is **zero
  bad `u`** for `p` large (§1c).
- A's mechanism required `κ ≥ C log p`; the power saving drops this to `κ ≥ O(1)` (constant),
  because each good factor now contributes `p^{−η_2}` not merely `< 1`.

**Consequence (hedged).** IF the fold-descent tower's per-rung consumption is `κ ≥ 3/(2η_2)` at every
rung (brainstorm A priority-queue item 2 — *still to verify against `fold_moment_recursion.md`*),
then OSV closes approach 10 (the `w=Θ(n)→2` fold descent) and, via the `smooth_prize_composition.md`
skeleton, the smooth-domain prize's single open input. **This route does NOT pass through
`R_3 ≤ Cs³`** (§1b) — it is the parallel fold/`δ_N` face.

### 1b. `R_3 ≤ Cs³` — NOT closed. Needs `η_2 ≥ 1/4` (square-root cancellation / Gaussian level).

`R_3 = (1/p²)Σ_{t,u}|P(t,u)|^6`, `P(t,u) = Σ_{a∈μ_s}e_p(ta+ua²)` (this is our `W` with
`(t,u)=(ν,η)`, `s=n`). The `max²·ℓ⁴` interpolation is the natural route:
```
    R_3 = (1/p²)Σ|P|^6 ≤ (max_{≠0}|P|²)·(1/p²)Σ|P|⁴ = max|P|²·R_2,   R_2 = 2s²−s  (Lean-exact).
    R_3 ≤ Cs³   ⟸   max|P|² · 2s² ≤ Cs³   ⟺   max_{(t,u)≠0}|P(t,u)| ≤ C·√s.
```
So the interpolation route needs **full square-root cancellation** `max|W| ≪ √n`. In `θ`-units:
`max|W| ≤ n·p^{−η_2}` and `√n = p^{1/4}`, `n = p^{1/2}`, so `max|W| ≤ √n ⟺ p^{1/2−η_2} ≤ p^{1/4} ⟺`
```
    η_2 ≥ 1/4.
```
**This is the Gaussian/6th-moment wall.** `η_2 = 1/4` is `max|W| ≍ √n`, i.e. the mixed sum achieving
square-root cancellation at `n=√p` — far beyond what any Bourgain-P5-style / subconvex method
delivers (P5 gives *some* `η>0`; SRC at `√p` is a different order). OSV is a P5-breaker (`η_2>0`),
**not** an SRC theorem, so it will **not** reach `1/4`. Note the interpolation is *sufficient, not
necessary*: `R_3 ≤ Cs³` is measured TRUE (`R_3 ≈ 6s³`, Gaussian); the point is that **OSV cannot prove
it**, consistent with `R_3` being the genuinely deeper 6th-moment object (core §B(ii)).

> **CORRECTION (2026-07-21).** This subsection previously added "and the empirical `η_2<1/4`, so the
> route is dead on the truth". That is **withdrawn** (see §3): the truth is `max|W|≈\sqrt{n\ln(p^2/n)}`,
> i.e. `η\to1/4` up to a `\sqrt{\log}`, which yields `R_3=O(n^3\log n)` through this very
> interpolation. The route is **alive**; only OSV's *proven* exponent (`1/54`) falls short. The
> sharpest live target is therefore `max|W| \ll \sqrt{n\log n}`.

**Bonus — my direction-B energy resolved by OSV.** Trivially `E⁺(B_c) ≤ max|W|²·(1/p)Σ_u|W|² =
(n p^{−η_2})²·n = n^{3−4η_2}`, uniform in `c`. So OSV gives `E⁺(B_c) ≪ n^{3−4η_2}` for **every** `c`
(the uniform-in-`c` bound `uline_energy_attempt.md` §3 could not supply): any `η_2>0` beats trivial
`n³`; `η_2 = 1/4` recovers the measured truth `E⁺ = O(n²)`; the measured `η_2≈0.20` gives
`E⁺ ≪ n^{2.2}`. This ties the two tasks together: **the same OSV exponent controls both the pointwise
wall (II) and the u-line energy.**

### 1c. Impact on the bad-`u` census and on the ladder's critical rung.

- **Census (both mine and A's) is superseded — for the better.** With `max_c max_u |W_c(u)| ≤ n
  p^{−η_2}`, the exceptional set `{u : |W_c(u)| ≥ θ' n}` is **empty** for any fixed `θ'>0` once
  `p^{−η_2} < θ'`. So neither `E⁺(B_c)=O(n²)` (my Theorem 1/4) nor `E(μ_n)=O(n²)` (A's MRSS input,
  only conjectural) is *needed* for the census — OSV gives zero bad `u` directly and unconditionally
  (given its hypotheses). The energy route remains the fallback only if OSV's coefficient-uniformity
  (§2) fails for some coset class.
- **Ladder critical rung (direction C).** C obtained the max bound "for free above `p^{3/4}`"
  (`Σ|P|^6 ≤ Cs³ ⟹ #{|P|≥θs}<1`) and needed a per-rung descent to reach `√p`. OSV supplies the max
  bound directly at `τ ≥ p^{3/7} < √p`, i.e. **at and below the critical rung** — removing the
  max-bound premise of the ladder at the exact point it was missing. The ladder's *other* need — the
  signed excess-equidistribution refinement `excess(μ_{s/2}) ≤ (1+ε)(1/8)excess(μ_s)` — is a
  `δ_N`-type count, not a max bound, so OSV touches it only through the census and does not close it.

---

## 2. Verification checklist for the fetched paper (hand to fetch agent)

The conditional verdict in §1 rests on properties the surfaced summary does not pin down. In priority
order:

1. **[CRITICAL] Uniformity in the coefficients of `f`.** Is the implied constant in
   `S(G;f) ≪ τ p^{−η_{n_f}}` **uniform over all `f` of degree `n_f`** (with nonzero leading
   coefficient), or does it depend on `f`'s coefficients / is it "for all but a few `f`"? We need it
   uniform over **all** `(η,ν)` with `η≠0` — equivalently over all monic-normalised `f(x)=x²+(ν/η)x`
   as the coset `ν/η ∈ 𝔽_p^×/μ_n` ranges over **all** cosets — because the tower consumes `W` at
   *specific* frequencies, not generic ones. If the bound is only generic/almost-all in `f`, the
   analysis of §1a needs the tower's actual frequency set checked against the exceptional set.
2. **[CRITICAL] Explicit form and size of `η_2(ε)`, evaluated at `ε = 1/14`.** `η_2(1/14)` is the
   number that (i) closes the tower lemma for `κ > 3/(2η_2(1/14))` and (ii) must be `≥ 1/4` to touch
   `R_3` (§1b — expected NOT to hold). Record the explicit dependence (is it `η_2 = c·ε`, `c·ε²`,
   `ε/n_f`, …?) and the numeric value at `ε=1/14`. *Prediction:* small (proven savings ≪ the measured
   truth `η≈0.20`, §3), certainly `< 1/4`.
3. **[degenerate coefficient cases]** Behavior when `ν=0` (`f=ηx²`, a monomial composed with `x²`)
   and `η=0` (`f=νx`, `n_f=1`). The `ν=0` case is `f(x)=η x² = η·(x²)` — potentially the excluded
   "`g(x^k)` with `k | τ`" degeneracy (here `k=2 | τ=2^v`); note `x²` maps `μ_n → μ_{n/2}` 2-to-1, so
   `W(η,0) = 2 Σ_{y∈μ_{n/2}} e_p(η y)`, **already proved with saving `p^{−1/16}`** (report §3c). The
   `η=0` case is a linear/Gauss sum, also already proved. **So the only case we actually need from OSV
   is `n_f = 2` with `η≠0` AND `ν≠0`** — a genuinely degree-2, non-`g(x^k)` polynomial. Confirm OSV
   covers this (it should — `+νx` breaks the `x²`-degeneracy).
4. **[degeneracy hypotheses]** Does OSV require `f` **not** of the form `g(x^k)+ (additive)`, or `f`
   not constant on cosets of some subgroup, or exclude additive/linearised polynomials? Our
   `f=ηx²+νx` (`ην≠0`) is none of these, but record the exact exclusion list to be sure the mixed
   sector is inside scope.
5. **[range]** Confirm the threshold is `τ ≥ p^{3/7+ε}` (not `3/8`, `1/2+ε`, …) so that `τ=√p` is
   strictly inside with `ε=1/14>0`, and that the bound is genuinely **pointwise per `f`** (not an
   `ℓ^k`-average over `f`, which would be the already-known moment and useless here).

---

## 3. Measured decay exponent `η` — the truth OSV must match

Full u-line FFT per coset, `max_{u≠0}|W_c(u)|/n`, over an escalating series of **critical** pairs
`p ≡ 1 (mod n)`, `n=2^v ≈ √p` (`experiments/uline_energy.py --scaling`):

| v | n | p | p/n² | MAX_c max_u |W|/n | mean_c (per-coset max)/n | std |
|---|---|---|---|---|---|---|
| 6 | 64 | 4289 | 1.047 | 0.4276 | 0.3494 | 0.021 |
| 7 | 128 | 16001 | 0.977 | 0.3051 | 0.2695 | 0.013 |
| 8 | 256 | 65537 | 1.000 | 0.2314 | 0.2082 | 0.012 |
| 9 | 512 | 262657 | 1.002 | 0.1756 | 0.1554 | 0.008 |
| 10 | 1024 | 1051649 | 1.003 | 0.1238 | 0.1158 | 0.005 |

Log-log fit `log(max/n) = −η·log p + const` (5 points, `p` spans 4289→1.05M, i.e. 2.4 decades):
```
    η (MAX over cosets)      = 0.220
    η (mean per-coset max)   = 0.200
```
Successive ratios per `p×4` step: `0.71, 0.76, 0.76, 0.71` → a clean straight line on a log–log plot,
so `max|W_c(u)|/n` **does** decay by a genuine power-like factor — NOT a constant `θ`.

> **CORRECTION (2026-07-21, `maxX_resolution.md`): the fitted `η ≈ 0.20` is a LOG-FACTOR ARTIFACT, and
> the reading "`η < 1/4`, so the truth has not reached square-root cancellation" is WITHDRAWN.**
> The same six-size series is fit, with **zero free parameters**, by
> `max|W| = \sqrt{n\ln(p^2/n)}` (equivalently `max X = |W|^2/n = \ln(p^2/n) \approx 3\ln n`) — measured
> ratios `1.023, 0.968, 1.005, 0.995, 0.957, 1.001`, i.e. within `4.3\%` with no trend. If
> `|W| = \sqrt{3n\ln n}` then `|W|/n = \sqrt{3\ln n}\,p^{-1/4}`, so a finite-range log–log fit returns
> `η_{\mathrm{eff}} = 1/4 - 1/(2\ln p)`, which over exactly the primes used is
> `0.190, 0.198, 0.205, 0.210, 0.214` — **averaging `0.20`**. So the data is consistent with
> `η \to 1/4`, i.e. square-root cancellation up to `\sqrt{\log}`, and the sub-`1/4` fit is the
> logarithm, not a power deficit. Consequently `max|W| ≈ n^{0.60}` is **wrong**; the truth is
> `n^{1/2+o(1)}`. (The series is also the *mixed*-sector maximum: these coset representatives never
> include `c=0`. Full-coverage values agree exactly where both were computed.)

**Interpretation (as corrected).**
- The mixed sum **does** beat the trivial bound — exactly the qualitative statement OSV asserts.
  OSV's *proven* `η_2(1/14)=1/54` is far below the truth, but **any `η_2>0` suffices for §1a**
  (tower lemma), which is unaffected by this correction.
- **§1b is affected.** `R_3 ≤ Cs³` needs `η ≥ 1/4` via interpolation; the truth now appears to sit
  *at* that line (up to `\sqrt{\log}`), giving `R_3 = O(n^3\log n)`. So the interpolation route is
  **not dead on the truth** — it is open, and it is the sharpest live target
  (`max|W| \ll \sqrt{n\log n}`). What remains true is that **OSV does not supply it**: `1/54 \ll 1/4`.

---

## 4. Verdict

**Conditional (on OSV holding uniformly in the coefficients, `n_f=2`, `ην≠0`):**
- **Missing input (II) is CLOSED**, and with a power saving `θ=p^{−η_2}` it **kills the tower-regime
  conditioned-`R_k` lemma outright** for all `κ > 3/(2η_2) = O(1)` — the whole `κ=Θ(√p)` tower — with
  *zero* exceptional frequencies (superseding brainstorm A's `O(1)`-bad-frequency census and A's need
  for `κ≥C log p` and for the only-conjectural `E(μ_n)=O(n²)`). It also gives `E⁺(B_c) ≪ n^{3−4η_2}`
  uniformly in `c`, resolving direction B's energy question as a corollary.
- **`R_3 ≤ Cs³` is NOT closed by OSV.** The `max²·ℓ⁴` route needs `η_2 ≥ 1/4` (square-root
  cancellation); OSV delivers `1/54`. The face stays open — but note (correction, §3) that the
  *truth* sits at `η=1/4` up to `\sqrt{\log}`, so this route is **not excluded**, it is merely
  not supplied by OSV. Live target: `max|W| \ll \sqrt{n\log n}`, giving `R_3=O(n^3\log n)`.
- **Net:** if the fold tower's rung consumption is `κ ≥ 3/(2η_2)` (item 2, unverified), OSV closes the
  fold-descent route to the prize *without* going through `R_3`. This is a major conditional advance;
  its two load-bearing unknowns are (i) OSV's coefficient-uniformity (§2.1) and (ii) the tower's
  per-rung `κ` (brainstorm A item 2).

**Measured:** `max|W_c(u)|/n ~ p^{−η}`, `η ≈ 0.20` — a genuine power saving (P5-broken empirically),
below the `1/4` SRC line. This is the ground truth OSV's `η_2(1/14)` must be consistent with (and will
be weaker than).

**Status ledger.**

| item | tag |
|---|---|
| `W(η,ν) = S(μ_n; ηx²+νx)`, `n_f=2`, `τ=n≍p^{1/2} > p^{3/7}` ⟹ OSV in range | **[THM, elementary]** |
| §1a: OSV `⟹` tower lemma for `κ>3/(2η_2)`, zero bad freqs | **[COND on OSV + uniformity]** |
| §1b: `R_3≤Cs³` via interpolation needs `η_2 ≥ 1/4` (SRC), unreached | **[THM, computation]** |
| §1b bonus: `E⁺(B_c) ≪ n^{3−4η_2}` uniform in `c` | **[COND on OSV]** |
| §1c: census → zero bad `u`; ladder max-premise supplied at critical rung | **[COND on OSV]** |
| §3: `max|W_c|/n ~ p^{−η}`, `η≈0.20` (power saving, `<1/4`) | **[MEASURED, 2.4 decades]** |
| OSV coefficient-uniformity + explicit `η_2(1/14)` | **[TO FETCH — §2]** |

*Artifacts:* `experiments/uline_energy.py --scaling` (the η-fit); companion
`uline_energy_attempt.md` (Theorem 4 ray identity feeding §1b bonus).

---

## 5. [VERIFICATION] All five checklist items PASS against the verbatim text

Adversarial read of `fetch_OSV_Shkredov_2003.md` §1 (OSV Thm 1.1 verbatim + answers (i)–(iv) +
Lemmas 3.6/3.7) against the §2 checklist. **Nothing REFUTED.**

| # | checklist demand | verbatim evidence | verdict |
|---|---|---|---|
| 1 | uniform over ALL `(η,ν)`, `ην≠0`, all cosets `ν/η` | Ans.(i): inductive hyp. (Lemma 3.2/(3.3)) "for **all** nonzero vectors `(a₁,…,a_r)`"; "`f(x)=ax²+bx` with `a,b` ranging over `𝔽_p^*` is covered uniformly (binomial base case)". Lemma 3.7 stated for **all** binomials `aX^m+bX^n, (a,b)≠(0,0)`. Constant depends only on `(ε, deg)`. | **PASS** — every coset `ν/η∈𝔽_p^×/μ_n` covered |
| 2 | explicit `η₂(ε)` at `ε=1/14` | `η₁=η₂=7ε/27` (eq. 1.5); `7/27·1/14 = 1/54`. Cross-check: direct binomial Lemma 3.7 `≪τ^{20/27}p^{1/9}` = `n^{26/27}` at `τ=n=√p` = same `θ=p^{−1/54}`. | **PASS** — `θ=p^{−1/54}` |
| 3 | `ν=0` (`ηx²`) / `η=0` degeneration not excluded | Ans.(ii): "Monomials and binomials are **included, not excluded** — they are the induction base." `ηx²+νx` has exponents `{1,2}`, `gcd=1`, so **not** `g(x^k)`. `ν=0`→Lemma 3.6 (monomial, saving `p^{1/12}` at `√p`); `η=0`→linear. Both already banked (report §3c) anyway. | **PASS** — no `g(x^k)` clause; the only case we need is `ην≠0`, squarely a Lemma-3.7 binomial |
| 4 | exclusion list | Ans.(ii): "Non-constant; exponents `≥1`; **no generic-`f` caveat** in Thm 1.1." Our `f=ηx²+νx` qualifies. | **PASS** |
| 5 | range `τ≥p^{3/7+ε}`, pointwise-per-`f` | Thm 1.1 verbatim: `τ≥p^{3/7+ε}`, `S(𝒢;f)≪τ p^{−η_n(ε)}` for a given `f` (not an `ℓ^k`-average). At `τ=√p`, `ε≤1/14>0` strictly interior. | **PASS** |

---

## 6. [THM, conditional only on OSV being correct] The upgraded theorems

Throughout `W(η,ν)=S(μ_n; ηx²+νx)`, `n=|μ_n|`. "[THM]" below means proved modulo the cited published
OSV/Shkredov results (corpus discipline: an external theorem we now rely on, not re-proved in-note).

**Theorem A (missing input II — pointwise wall, closed).** For every `(η,ν)` with `η≠0` and every
`n = τ ≥ p^{3/7+ε}`,
```
    |W(η,ν)|  ≪  n · p^{−7ε/27}      [OSV Thm 1.1, n_f=2, uniform in coefficients];
    for ην≠0 directly:  |W(η,ν)| ≪ n^{20/27} p^{1/9}    [OSV Lemma 3.7, binomials].
```
At the critical shape `n=√p` (`ε=1/14`): **`|W(η,ν)| ≪ n·p^{−1/54} = n^{26/27}`, uniformly in
`(η,ν)`, `η≠0`.** So `max_{(η,ν)≠0}|W| ≤ θn` with the **explicit power saving `θ = p^{−1/54}`** —
the corpus's missing input (II) (report §3d.II / `conditioned_Rk_route.md` §3-box) is **closed**.
The pure sectors `ν=0` (`θ=p^{−1/12}`, Lemma 3.6, or the banked `p^{−1/16}`) and `η=0` (Gauss period)
are *stronger*, so the binding constant is the mixed `p^{−1/54}`.

**Theorem B (tower-regime conditioned-`R_k` lemma, closed for `κ>81`).** In the fold/tower regime
`n=s≍√p`, `conditioned_Rk_route.md` §3 controls the off-annealed part of `E[R_k]` by
`max_{≠0}|W| ≤ θn`; with the §7 product structure (brainstorm A) every one of the `≈2κ` factors is
now `≤ θn` **with no exceptional frequencies** (Theorem A is a pointwise bound, so the "`O(1)` bad
`u` per row" caveat of censusA **vanishes**), giving each off-annealed term `≤ (const)^κ n^{2κ}θ^{2κ}`.
Summing over the `≤p²` frequency pairs and normalising by the solution count `|Sol|` (whose annealed
lower bound `|Sol| = (1+o(1))·main` follows from the **same** uniform `|W|≤θn`), the off-annealed
total beats the annealed main term as soon as
```
    2κ·log(1/θ) > 3·log p     ⟺     2κ/54 > 3     ⟺     κ > 3/(2η₂) = 3·54/2 = 81.
```
(The looser `2 log p` accounting gives `κ>54`.) **Since the tower regime has `κ = Θ(√p) ≫ 81`, every
rung is covered: the tower-regime conditioned-`R_k` lemma is a THEOREM.** This is precisely the input
`censusA_conditioned_Rk_attempt.md` / brainstorm A sought — and OSV now supplies it **two ways**:
directly (Theorem A), and via A's own **forced-Gauss lever** (the `j=0` factors are pure Gauss periods
at `θ=O(p^{−1/16})`, report §3c) which is now a **second, independent** proof of the same `κ>C`
closure. **Consequence (hedged):** if the fold tower's per-rung `κ` is `≥81` at every rung
(brainstorm A priority-item 2, still to verify against `fold_moment_recursion.md`), the fold-descent
route to the prize closes — *without* passing through `R_3≤Cs³`.

**Theorem C (UNCONDITIONAL anchor extension `p^{3/4} → p^{2/3+ε}`).** The window
`s ∈ (p^{2/3+ε}, p^{3/4})` satisfies `s ≥ p^{2/3+ε} > p^{3/7+ε'}`, so OSV applies with saving
```
    M_2(s,p) = max_{(t,w)≠0}|Σ_{a∈μ_s}e_p(ta+wa²)| ≪ s·p^{−η},   η ≥ 7/27·(2/3−3/7) = 5/81 > 0
```
uniformly on the window (all three sub-cases `(t,0),(0,w),(t,w)` covered by Lemmas 3.6/3.7 / KS). This
is **exactly the "specific OSV-type mixed-quadratic bound" that `annulus_R3_extension.md`'s Conditional
Anchor-Extension assumes** — so that conditional becomes **UNCONDITIONAL**:
```
    R_3(μ_s) = (1+o(1))·N_3 = (1+o(1))·s^6/p²,   i.e.  excess(μ_s)=(1+o(1))N_3,   for s∈(p^{2/3+ε}, p^{3/4}),
```
via Shkredov's operator bootstrap fed by the Lean-exact `R_2 = 2s²−s`. **The two-speed ladder anchor
moves from `p^{3/4}` down to `p^{2/3+ε}`, closing the entire "Rung-dense" open family.** (This does
**not** reach `√p`: below `p^{2/3}` the Shkredov method is inapplicable because `D_3 ≫ N_3`, so `N_3`
is not the main term — §8.)

**Bonus (direction-B energy, uniform in `c` but weak).** `E⁺(B_c) ≤ max|W|²·(1/p)Σ_u|W|² =
(n p^{−1/54})²·n = n^{3−2/27} = n^{79/27} ≈ n^{2.93}`, uniform in `c`. Sub-trivial but far above the
measured truth `Θ(n²)` — for the *energy* question, OSV is much weaker than `uline_energy_attempt.md`
Theorem 4 (average `2n²`) and the measured max (`3.15n²`); OSV's decisive value is the *pointwise*
application (Theorems A/B/C), where **any** `η₂>0` suffices.

---

## 7. Reconciliation (item 3): `η₂ = 1/54 ≈ 0.019` proved vs `η ≈ 0.20` measured — an order-of-magnitude gap

In the units of §3 (`max|W|/n ≤ p^{−η}`): **OSV proves `η₂ = 1/54 ≈ 0.0185`; the measurement gives
`η ≈ 0.20`.** Theory is weaker than truth by a factor `≈ 11` in the exponent — `max|W| ≪ n^{26/27}=
n^{0.963}` (OSV) vs `max|W| ≈ n^{0.60}` (measured). The gap is expected and *located*: OSV answer (iv)
identifies the `n=2` bottleneck as the binomial sixth-moment count `Q_3(m,n;𝒢)` fed through the
**Corvaja–Zannier curve bound `#{F=0} ≤ 4d^{4/3}p^{2/3}+3p`** (Lemma 2.1) — which is **exactly the
"points of a curve on a subgroup grid" input flagged as the missing lemma in
`uline_energy_attempt.md` §3/§6.** So the `1/54`-vs-`0.20` slack is precisely the looseness of the
`p^{2/3}` Corvaja–Zannier count against the true near-`√n` conic incidence; OSV note (iv): "better
sixth-moment or better linear `M(Γ)` improves `η₂` directly." The two investigations converge on the
same object. **Crucially, none of this matters for Theorems A–C: any fixed `η₂>0` closes them; only
`R_3` at `√p` cares about the *size* of `η₂` (§8), and there even `0.20 < 1/4`.**

---

## 8. [OPEN] What remains — honestly

- **`R_3 ≤ Cs³` at `κ=3`, `s=√p` (the prize conic face).** Needs `η ≥ 1/4` (square-root cancellation,
  §1b). OSV gives `1/54`; the measured truth is `≈0.20`; **both `< 1/4`.** So neither OSV nor even the
  empirical decay reaches the SRC line — the interpolation route is dead, consistent with `R_3` being
  the deeper 6th-moment/Gaussian object. (`annulus_R3_extension.md` §2(d): below `p^{2/3}` even a full
  `M_2≤θs` gives only `R_3 ≪ s^4` by crude Hölder at `√p`, not `s³`; and the Shkredov method is
  structurally inapplicable there since `D_3 ≫ N_3`.) **[OPEN / NOT FOUND].**
- **The `δ_N` critical rung** (`s: p^{2/3+ε} → √p`). Theorem C anchors the ladder at `p^{2/3+ε}`, but
  descending from there to `√p` still needs the signed per-rung excess-equidistribution refinement
  `excess(μ_{s/2}) ≤ (1+ε_r)(1/8)excess(μ_s)` — a `δ_N`-type count, **not** a max bound. OSV supplies
  the max premise at each rung but not the equidistribution. **[OPEN].**
- **Tower per-rung `κ`** (Theorem B's hedge). Whether every fold-tower rung consumes `κ≥81` is
  unverified (brainstorm A item 2). **[TO VERIFY].**

---

## 9. Final ledger (post-upgrade)

| item | tag |
|---|---|
| `W = S(μ_n; ηx²+νx)`, `n_f=2`, binomial, covered uniformly by OSV | **[THM, verbatim-checked ×5]** |
| Thm A: `max_{≠0}|W| ≤ n·p^{−1/54}` at `n=√p` — missing input (II) closed | **[THM, on OSV Thm 1.1 / Lemma 3.7]** |
| Thm B: tower-regime conditioned-`R_k` lemma closed for `κ>81` (whole tower); `|Sol|`, pure sectors handled; censusA = 2nd proof | **[THM, on OSV]** (rung-`κ` hedge = TO VERIFY) |
| Thm C: **UNCONDITIONAL** `R_3(μ_s)=(1+o(1))s^6/p²` on `(p^{2/3+ε},p^{3/4})`; anchor `p^{3/4}→p^{2/3+ε}` | **[THM, on OSV + Shkredov Prop 18]** |
| bonus `E⁺(B_c) ≪ n^{79/27}` uniform in `c` (weak vs measured `n²`) | **[THM, on OSV]** |
| `η₂=1/54` proved vs `η≈0.20` measured; gap = Corvaja–Zannier `p^{2/3}` slack | **[reconciled]** |
| `R_3≤Cs³` at `√p` (needs `η≥1/4`); `δ_N` critical rung; tower rung-`κ` | **[OPEN] / [TO VERIFY]** |
