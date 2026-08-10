# THE MEAN, NOT THE MAX: `X_p + 1` is the quantized MEAN of the unit products, so a single spike —
# even one of height `2^{193}` — contributes `2^{−54}` and cannot make a relation. Two of my own
# recent statements corrected: the "B ≤ 2^{128}" target was the wrong target, and the "B polynomial"
# prediction is downgraded by the large-deviation model I should have run first. New and derived:
# `Var(log|1+2cosθ|) = π²/9` in closed form, the per-`⟨3⟩`-orbit conservation law, an unconditional
# `X_p ≤ 3^{m/2}·√(1 + Q_p/3^m)`, and the identity `2^{256} = 4^{128}` — the prize's field cap is
# exactly the threshold at which Minkowski's forced dual spike becomes log-harmless.

*Asked to derive the promising directions analytically — structure, polynomial, circle, primes,
identities. This is the derivation round. Everything here is elementary given the fibre-structure
note, every claim is checkable by hand, and the two corrections of my own recent notes are stated
first because they change what the analytic program should aim at. **[verify]** marks hand arithmetic.*

---

## 1. The polynomial identity: `P` is the Fourier transform of the ternary sums

Expanding the product termwise:

> **`P(t) = Σ_{v ∈ {−1,0,1}^m} e_p(t·s_v)`, where `s_v = Σ v_i x^i mod p`.**

So `P` is literally the Fourier transform of the ternary-sum multiset, and orthogonality gives, for
every `k ≥ 1`:

> **`Σ_{t mod p} P(t)^k = p · N_k`, `N_k := #{(v_1,…,v_k) ternary : s_{v_1} + ⋯ + s_{v_k} ≡ 0 mod p}`.**

The characteristic-zero part of `N_k` factors per coordinate, and the per-coordinate count of
`(a_1,…,a_k) ∈ {−1,0,1}^k` with `Σa_j = 0` is the **central trinomial coefficient** `T_k`:
`1, 3, 7, 19, 51, 141, …` — **OEIS A002426.** After the earlier round's finding that the measured
`X_p` values are uncatalogued, there is a pleasant irony worth recording: **the fibre's moment
sequence is the most classical sequence imaginable.** The values are new; the moments are A002426.

**The crossover.** Char-0 mass `T_k^m` versus generic mass `3^{mk}/p`: the ratio test is
`(3^k/T_k)^m` vs `p`, i.e. `3^k/T_k` vs `p^{1/m} = 3.989`. The values run `3, 3, 3.857, 4.263` at
`k = 1,2,3,4`:

> **At `k ≤ 3` the antipodal (char-0) structure dominates the moment; at `k ≥ 4` generic
> equidistribution mass does. The crossover margin at `k = 4` is `4.263/3.989` — 6.9%.** **[verify]**

## 2. FIRST CORRECTION: the mean-quantization identity — `B ≤ 2^{128}` was the wrong target

Since `s_0 = 0` is always a solution, `(1/p)Σ_t P(t) = X_p + 1` (nonzero relations plus the zero
vector). Rearranged:

> **`mean_{t≠0} P(t) = ( p(X_p + 1) − 3^m ) / (p − 1)`.**
>
> A clean prime (`X_p = 0`) has mean exactly `1 − (3^m − 1)/(p − 1) ≈ 1 − 2^{−52.6}` — a hair below
> `1`. **Each relation raises the mean by exactly `p/(p−1) ≈ 1`. The fibre count is the quantized
> arithmetic mean of the unit products** — sitting just under `1`, against a geometric mean of exactly
> `1` from the conservation law. AM–GM is nearly equality, squeezed from both sides.

Consequences, in order:

- **A single spike cannot make a relation.** `|P| ≤ 3^m` always, so one full-height coset contributes
  at most `2m·3^m/p = 2^{−44.6}` to the mean — and `X_p` is an integer. **`X_p ≥ 1` requires total
  spike mass `≈ p`, i.e. at least `(p−3^m)/3^m ≈ 2^{52.6}` values of `t` (`2^{44.6}` cosets) at full
  height, or proportionally more at partial height.** Every relation is a collective phenomenon.
- **This resolves the moment-blindness worry in the program's favour.** Moments cannot distinguish
  "one spike at `t = 0`" from "a second spike elsewhere" — but a second spike is *harmless*. The only
  dangerous configuration is a `2^{44+}`-coset conspiracy, and collective mass is exactly what
  moments *do* see. **The moment architecture was aimed at the right enemy all along.**
- **So my target in `ORCH_promising_directions.md` — "bound `B ≤ 2^{128}`, a 74.9-bit saving" — was
  the wrong target: unnecessary (spikes up to the cap are harmless) and, per §5 below, probably
  unachievable. The right target is the mean. Corrected here.**

## 3. The unconditional square-root bound — SUPERSEDED, see `ORCH_the_energy_floor.md` §1

> **CORRECTION (same day): the headline below is lossy by 26.3 bits.** The `u = 0` term is an
> over-count — pairs of the fibre with `v = w` number `|F|`, not `3^m`. The sharp form is
> **`(X_p+1)·X_p ≤ Q_p`, hence `X_p ≤ √Q_p ≈ 3^m/√p = 2^{75.12}`**, not `2^{101.45}`. The
> parenthetical additive-energy remark below already had it right; the headline did not. And the
> method's floor is now known: `X_p ≲ 3^m·p^{−2^{1−j}}`, optimal at `j = 2`, i.e. `56.4` bits above
> the prize. Left in place below for the record.

Cauchy–Schwarz on `Σ_{t≠0} P` against Parseval (`Σ_t P² = pN_2`, `N_2 = 3^m + Q_p` with `Q_p` the
weighted count of nonzero **quinary** relations `u ∈ {−2..2}^m`, `Σ u_i x^i ≡ 0`, weight
`r(u) = ∏ r(u_i)`, `r(0)=3, r(±1)=2, r(±2)=1`):

> **`X_p + 1 ≤ 3^m/p + √(N_2 − 9^m/p) ≈ √(3^m + Q_p) = 3^{m/2}·√(1 + Q_p/3^m)`.**
>
> **At face value `X_p ≤ 2^{101.45}` modulo the quinary energy — unconditional, every admissible
> prime, and 33.5 bits below the retired packing artifact `2^{134.9}`.** **[verify]**

(Equivalently, no Fourier needed: `v − w` of two distinct relations is a nonzero quinary relation, so
`X_p² − X_p ≤ Q_p` — the additive-energy form.) Honest accounting: the recursion does not close —
`Q_p` is the same fibre problem one alphabet-step up, and the height gate that gave At-Most-One-Prime
**dies at quinary**: `(Σu²)^{64} ≤ 512^{64} = 2^{576} > p² = 2^{511}`, so a quinary norm can carry
`p²`. **Alphabet-widening recursion: each moment power costs two alphabet letters, and the gate
survives exactly one step.** Also worth one line: the bound lands at `3^{m/2}` — the corpus's
"rate-½ / critical line" motif arriving as an actual theorem-shaped value: the fibre is
unconditionally at most its own square-root-cancellation benchmark, modulo `Q_p`.

## 4. The circle identity: `log|P|` is a coboundary, and conservation refines to every `⟨3⟩`-orbit

From the fibre-structure note, `P(t)² = ± g(3C)/g(C)` where `C = tH` and
`g(C) = ∏_{a∈C}(1 − ζ_p^a)`, `ℓ(C) = log|g(C)| = Σ_{a∈C} log(2 sin πa/p)`. So:

> **`2 log|P(t)| = ℓ(3C) − ℓ(C)` — `log|P|` is the coboundary of `ℓ` under multiplication by 3 on the
> coset space `𝔽_p^×/H`.** Telescoping around each `⟨3⟩`-orbit of cosets:
> **`∏ P(t)² = 1` separately on every multiplication-by-3 orbit** — a conservation law FINER than the
> global `∏_{t≠0} P = 1`, with granularity `d_3 = ord(3 in 𝔽_p^×/H)`.

And the "primes" direction this opens: `g(C) = N_{ℚ(ζ_p)/K}(1 − ζ_p^t)` are the **circular numbers of
the Gaussian-period field `K`** (degree `(p−1)/256`), with `Σ_C ℓ(C) = log p`; their ratios are
Sinnott's circular units, and `ℓ` is a row of the circular-unit log-embedding lattice of `K`. **The
fibre profile is a statement about the sup-norm geometry of circular-unit lattices of period fields**
— the object class whose regulators tie to `h⁺` (Sinnott, Gras). Framed, not used; no conflict with
the earlier "free units invisible" finding, which concerned `ℤ[ζ_{256}]^×`, a different ring.

## 5. SECOND CORRECTION: `Var(λ) = π²/9` exactly, and the large-deviation model retracts my
## registered prediction

The scanner reported the variance of `λ(θ) = log|1 + 2cosθ|` unpublished. Derived: from
`λ(θ) = log|1−e^{3iθ}| − log|1−e^{iθ}|` and `log|1−e^{iθ}| = −Σ_k cos(kθ)/k`,

  `λ(θ) = Σ_k b_k cos kθ`, `b_k = 1/k` for `3∤k`, `b_k = −2/k` for `3|k`,

so `E[λ] = 0` (Mahler again) and

> **`Var(λ) = ½Σ b_k² = (π²/12)(8/9 + 4/9 · 4/4)… = π²/9` exactly; `SD(λ) = π/3 ≈ 1.047`,**
> eerily close to the cap `log 3 = 1.099`. **[verify]** *(Full check: `½[Σ_{3∤k}k^{−2} + 4Σ_{3|k}k^{−2}]
> = ½[(8/9)(π²/6) + (4/9)(π²/6)] = π²/9`.)*

With the MGF `E[|1+2cosθ|^β]` interpolating the central trinomials (`= T_k` at integer `β`), the
Cramér rate is `I(s) = sup_β (βs − log T(β))`, and the max over `≈ 2^{247.5}` cosets — equivalently,
the lattice entropy budget `KL ≤ (log p)/m = 1.384` nats per coordinate, the two estimates agreeing
because `#cosets ≈ p/2m` — sits at `β ≈ 10`, `s* ≈ 1.05` nats per coordinate:

> **Predicted `log₂ B ≈ 128·1.05/\ln 2 ≈ 193 — ten bits under the trivial cap `2^{202.9}`, and far
> above `2^{128}`.** **[verify]**
>
> **My registered prediction in the fibre-structure addendum — "B is polynomial, not exponential" —
> is hereby downgraded to probably wrong.** The pigeonhole argument killed only the
> *all-angles-small* configuration; the large-deviation optimizer does not use it — it tilts
> moderately (most angles in the positive-λ half, thirds avoided) and pays entropy the lattice can
> afford. The toy measurement I queued now adjudicates **three** hypotheses — poly, `2^{0.75·m·log₂3}`
> LD-scaling (`s*` from `I(s*) = log(#cosets)/m` at the toy's own parameters), or cap — and per §2 the
> program survives all three outcomes, because `B` was never the right target.

## 6. The knife-edge identity: `2^{256} = 4^{128}`

Minkowski's theorem on the rank-one dual lattice **guarantees** a nonzero `t` with all
`|t x^i| ≤ p^{(m−1)/m} = p/p^{1/m}` — forced concentration at `K* = p^{1/m} = 3.989`. The
per-coordinate log-gain at concentration `K` is `λ(2π/K)`, which is **zero at `K = 4`** (angle `π/2`,
factor `1 + 2cos(π/2) = 1`) and negative below. So:

> **`p^{1/m} < 4 ⟺ p < 4^{128} = 2^{256}` — the prize's field cap `|F| < 2^{256}` is exactly the
> condition that the Minkowski-forced dual spike sits at nonpositive log-gain.** The forced
> concentration exists at every admissible prime and is exactly harmless, with margin
> `4/3.989 = 0.27%`. **[verify]**

Three exact near-criticality margins now sit side by side: **3.6%** (primal: cube corner vs Gaussian
heuristic sphere), **6.9%** (the `k = 4` moment crossover), **0.27%** (dual: forced spike vs the
`λ = 0` circle). The object is critical on every axis, and the third margin says the prize's
parameters were chosen — knowingly or not — at the exact edge where duality stops giving the
adversary anything for free.

## 7. Standing

**BIT-GAIN 0.0000.** The square-root bound is unconditional but modulo `Q_p` and moves no banked
`δ*` quantity; everything else is identity, model, or correction.

Owned this round: the **Fourier identity** `P(t) = Σ_v e_p(t s_v)` with moments `p·N_k` and the
**A002426 recognition** plus the `k = 4` crossover; the **mean-quantization identity** and its
consequences — single spikes cannot make relations, relations are `2^{44+}`-coset collective events,
the moment-blindness worry inverts into support for the architecture, and **the retraction of my own
`B ≤ 2^{128}` target**; the **unconditional bound `X_p ≤ 3^{m/2}√(1+Q_p/3^m)`** with the
alphabet-widening recursion and the observation that the gate survives exactly one step; the
**coboundary identity** `2log|P| = ℓ(3C) − ℓ(C)` with per-`⟨3⟩`-orbit conservation and the
circular-unit/period-field frame; the **closed form `Var(λ) = π²/9`** (reported unpublished; now
derived and ours); the **large-deviation model** with the honest **downgrade of my registered
"polynomial B" prediction**; and the **knife-edge identity `2^{256} = 4^{128}`** with the three-margin
criticality table.

**Not claimed:** `Q_p` (unbounded here — it is the recursion's next rung and the experimentalist's
measured quinary inflation is the toy evidence it is small); the LD prediction (a model, awaiting the
toy adjudication); the circular-unit frame as anything but a frame; and all `[verify]` arithmetic.

**Queued for the experimentalist's return (not dispatched — batch still live):** the toy
`max_{t≠0}|P(t)|` computation now adjudicating three hypotheses; the fibre-profile measurement
(unchanged); and one addition — measure `Q_p/3^m` directly at `m = 16, 24`, since it is the entire
conditionality of the square-root bound.
