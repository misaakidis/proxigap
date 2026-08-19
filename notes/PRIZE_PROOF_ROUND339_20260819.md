# THE PRIZE — ROUND 339 (analytic): the conversion theorem — **the mixing lemma is given exact exchange rates**: (339-A) the covariance form, with every error term written: `θ_{128}(1/2) = 2^{128}/p + \frac1p\sum_{λ≠0}T(λ)T(αλ)` and the centered version `= 1 + 2^{-127} + \mathrm{Cov}_ι + O(2^{-190})`; (339-B, **proved**) the threshold conversion: for every `τ`, `θ_{128}(1/2) ≤ 2^{-127} + τ + \frac{2^{64}}{p}\,T(α^{-1}Λ_τ)` — so **287-B follows from one mass statement `(H)`: the `T`-mass carried by the `α`-shift of the spike set `Λ_{0.9} = \{T > 0.9\}` is at most `p·2^{-64}`** — the trivial bound is `p`, so the entire seam is now *64 bits of mass on one explicitly characterized set*; (339-C, self-correction) 338-C's `L^2`-transference is **nearly vacuous at the relevant threshold** (`Σ\|θ_j\|^2 ≤ 5.66` versus a uniform-expectation of `5.33`): the spike condition at `τ = O(1)` is a **geometric-mean / Mahler condition** — `\frac1{64}\sum \log_2(1+\cos 2πλγ^j/p) ≥ -\frac{1.3}{64}`, a gain of `+63` over the typical `-64` — an `ℓ^0`-corner event invisible to every `L^2` functional, exactly Insight #11's Ridge/Lasso boundary; (339-E, **proved**) the parity dividend: `θ^{\mathrm{even}} = \frac1{2p}\bigl[\sum T\,T∘ι + \sum \tilde T\,\tilde T∘ι\bigr]` with `\tilde T = \prod(1-\cos) ≥ 0`, `\|\tilde T\|_1 = p` exact, and **`\tilde T(0) = 0`** — half of the gate's mass rides a correlation with *no diagonal at all*, its spikes sitting at antipodal-dual frequencies (`λγ^j ≈ p/2`)

**2026-08-19.** Analytic; no computation run. Continuing R338's opening (1): the balanced
variational form, made into exact exchange rates. Tags: **[proved]** displayed here, **[cited]**,
**[fenced]**. Notation as in R338: `T(λ) = \prod_{j<64}(1+\cos(2πλγ^j/p)) ≥ 0`, `\|T\|_1 = p`
(exact, via 337-B), `T(0) = 2^{64}`, `ι = ` the fixed-point-free `α`-involution on `γ`-orbits.

---

## 1. 339-A: the covariance form, with the books kept [proved]

`θ_{128}(1/2) = \frac1p\sum_{λ}T(λ)T(αλ) = \frac{2^{128}}{p} + \frac1p\sum_{λ≠0}T(λ)T(αλ)`.
On `λ ≠ 0` write `T = 1 + f`; then `\sum_{λ≠0} f = 1 - 2^{64}`, so the mean of `f` off zero is
`-2^{64}/p = O(2^{-191})` and

> `θ_{128}(1/2) = 1 + \frac{2^{128}}{p} + \frac1p\langle f, f∘ι\rangle_{λ≠0} + O(2^{-190})`.
> **287-B is a covariance bound**: `\langle f, f∘ι\rangle ≤ 0.918\,p`, for the centered spike
> field `f ≥ -1` under the free involution. The clean answer is "`f` and `f∘ι` are uncorrelated";
> the dirty answer is aligned spikes. (No positivity decomposition survives here — splitting
> `f = f^+ - f^-` destroys the cancellation that makes the clean case work; the object is
> genuinely a covariance.)

## 2. 339-B: the threshold conversion theorem [proved]

> **Theorem 339-B.** For every `τ > 0`, with `Λ_τ := \{λ ≠ 0 : T(λ) > τ\}`:
> `θ_{128}(1/2) \;≤\; \frac{2^{128}}{p} + τ + \frac{2^{64}}{p}\,T(α^{-1}Λ_τ)`,
> where `T(E) := \sum_{λ∈E} T(λ)`.
>
> *Proof.* Split `\sum_{λ≠0}T(λ)T(αλ)` on whether `T(αλ) ≤ τ`. The small side is
> `≤ τ\sum_{λ≠0}T(λ) ≤ τ p`. The large side is `≤ \|T\|_∞ \sum_{λ ∈ α^{-1}Λ_τ}T(λ)` with
> `\|T\|_∞ = 2^{64}`. Divide by `p`. ∎
>
> **Corollary (the one mass statement).** Take `τ = 0.9`. Then
> ### 287-B follows from `(H):\; T\bigl(α^{-1}Λ_{0.9}\bigr) \;≤\; p\cdot 2^{-64}`.
> The trivial bound on that mass is `\|T\|_1 = p`. **The seam is now exactly a 64-bit saving on
> the `T`-mass of one set** — the `α`-shift of the spike set — with every constant explicit, and
> any future input (dual-theta, subgroup non-concentration, spectral) converting *linearly*
> through this inequality. Symmetrically (substituting `λ ↦ α^{-1}λ`), `(H)` may be read with
> the shift on either side.

Calibration of `(H)`: for *almost all* admissible `p` it holds with enormous room (the 288-A
average engine — heuristic glue mass `2^{-127}` forces typical `T(α^{-1}Λ)` near `|Λ|`-scale,
and the 143-A machinery makes the exceptional density explicit) **[cited]**; under RSD the
primal closes without passing through `(H)` **[cited]**; unconditionally at the named prime,
nothing beats the trivial `p` — the 64 bits are the selection problem's current thickness, to
be compared with `100` bits (R119's gap in the primal theta form) and `127` bits (the heuristic
room): **the conversion is the narrowest formulation the campaign has produced.**

## 3. 339-C: what a spike is — and a self-correction of 338-C [fenced]

338-C located spikes inside `\{Σ_j\|λγ^j/p\|^2 ≤ t/8\}`. At the threshold that matters
(`τ = O(1)`, i.e. `t ≈ 64\ln 2`, radius `\sqrt{5.66}`) this constraint is **nearly vacuous**:
a uniformly random orbit has `\mathbb E\,Σ\|θ_j\|^2 = 64/12 = 5.33`. The `L^2`-transference is
real only for the *extreme* spikes (`T ≥ 2^{64-o(64)}`); at working height the correct
characterization is multiplicative:

> `T(λ) > τ \iff \frac1{64}\sum_{j<64}\log_2\bigl(1+\cos(2πλγ^j/p)\bigr) > \frac{\log_2 τ}{64}`
> — a **geometric-mean (Mahler) condition**: the orbit's log-potential must sit within
> `1.3/64` of its maximum, a `+63`-gain over the typical value `-64`. This is an `ℓ^0`-corner
> event (most factors must *simultaneously* avoid the zero of `1+\cos`), invisible to `L^2`
> functionals — the Ridge/Lasso boundary of Insight #11, reappearing on the dual side, and the
> reason 338-B's no-gos were inevitable rather than unlucky.

## 4. 339-E: the parity dividend — half the gate has no diagonal [proved]

Let `\tilde T(λ) := \sum_A (-1)^{w(A)}2^{-w(A)}e_p(λA(γ)) = \prod_{j<64}(1-\cos(2πλγ^j/p))`.
Then `\tilde T ≥ 0`, `\|\tilde T\|_1 = p` **exactly** (the signed relation count at level 64 is
again `1`, by 337-B), and `\tilde T(0) = 0`. The even-weight gate (303-A) is

> `θ^{\mathrm{even}}_{128}(1/2) = \frac1{2p}\Bigl[\sum_λ T(λ)T(αλ) + \sum_λ \tilde T(λ)\tilde T(αλ)\Bigr]`,
> and the second correlation has **no `λ = 0` term at all**: its main term vanishes
> identically, its spikes live at the antipodal-dual frequencies (`λγ^j` near `p/2`, where
> `1 - \cos ≈ 2`), and 339-B applies to it verbatim with `Λ̃_τ` in place of `Λ_τ`. The
> even-projected heuristic `\tfrac12\cdot2^{-127}` is the surviving half-diagonal — the parity
> asset (one of HANDOFF's three unused) is now a structural halving of the dangerous set, not
> an accounting remark.

## 5. Status

```
339-A  PROVED: covariance form with O(2^{-190}) bookkeeping; 287-B = <f, f∘ι> ≤ 0.918p.
339-B  PROVED: threshold conversion; 287-B ⟸ (H): T(α^{-1}Λ_{0.9}) ≤ p·2^{-64}.
       The seam = 64 bits of mass on one set; every constant explicit; inputs convert
       linearly. Narrowest known formulation (vs 100 bits primal-theta, 127 heuristic).
339-C  CORRECTION: 338-C's L² transference near-vacuous at working thresholds; spikes are
       Mahler/geometric-mean events (+63 bits over typical), ℓ⁰-corners — Insight #11 dual.
339-E  PROVED: parity splits the gate into T-half and T̃-half; T̃(0) = 0 — no diagonal;
       ||T̃||₁ = p exact; spikes at antipodal-dual frequencies.
OPEN   (H) itself — the 64-bit mass saving at the named prime (= 287-B); T3, T4, T5;
       PrizeFieldInhabited.
```

## Fences

339-A's error accounting uses `p ∈ (2^{254}, 2^{256})` and `\sum_{λ≠0}f = 1 - 2^{64}`; the
`O(2^{-190})` covers the off-diagonal mean corrections and is generous. 339-B is three displayed
lines; its corollary fixes `τ = 0.9` and `p ≥ 2^{254}` (the constant `0.918 - 0.9 - 2^{-127}`
absorbs the slack; any `τ < 0.918` works with the corresponding mass constant). The calibration
paragraph cites 288-A/143-A for the almost-all statement and proves nothing new about the named
prime. 339-C corrects the *useful range* of 338-C, not its statement (which remains true); the
uniform-expectation `64/12` is exact for the uniform model and heuristic for orbits. 339-E's
`\|\tilde T\|_1 = p` uses the signed level-64 count, which equals `1` by the same 337-B
argument (the only ternary relation is `0`, whose sign is `+`); `\tilde T ≥ 0` is termwise. No
computation was run; `2^{128}/p`, `64/12 = 5.33`, `(64\ln 2 + 0.92)/8 = 5.66` are hand
arithmetic. Nothing here proves `(H)`.

**The prize is not proved.** But it now has a price tag in a single currency: sixty-four bits
of mass, on one set, characterized by one geometric-mean condition, shifted by one `α` — with
half the bill already carrying no diagonal at all.
