# THE MODULE CAGE: projection/injection and the endomorphism ring exploited — giving the program's
# FIRST per-field sufficient condition for the wall, the exact reason it is never met, and a four-part
# closure of the incidence/design/LP family. **Theorem 165 (the module cage, [P]): the counting
# problem has been treated as a rank-`m` ℤ-LATTICE question; it is really a rank-ONE `ℤ[ζ]`-MODULE
# question. If `𝔭 = (γ)` with `γ` a ternary accident (`\mathcal N(γ) = p`), then multiplication by `γ`
# is an INJECTION `\mathcal O ↪ 𝔭` and every accident is `v = αγ` for a unique `α ∈ \mathcal O`. Since
# `v` ternary forces `\|v\|_2^2 ≤ m`, and `\|v\|^2 = \tfrac1mΣ_b|α(ζ_b)|^2|γ(ζ_b)|^2`:**
# > **`Σ_b|α_b|^2|γ_b|^2 ≤ m^2`, hence `\|α\|_2^2 ≤ m/\min_b|γ(ζ_b)|^2` — the accidents are confined to
# > a `γ`-ELLIPSOID in the `α`-coordinates, and the sharper the generator's smallest conjugate, the
# > smaller the cage.**
# **COROLLARY (the flat-generator theorem — the first per-field sufficient condition for the wall):
# if `\min_b|γ(ζ_b)|^2 > m/2`, then `\|α\|^2 < 2`, so `α = ±ζ^j` and EVERY accident is `±ζ^jγ`:
# `N = u = 256 ≤ 1023` and THE WALL HOLDS AT `p`, unconditionally, with no averaging and no
# hypothesis. A genuine dichotomy: at every field whose `𝔭` has a ternary generator, either the wall
# holds outright, or the generator has a small conjugate.**
# **Theorem 166 (why the flat branch is empty — the exponential-minimum law, [P+M]): for a ternary
# `v` the conjugate profile `\{|v(ζ_b)|^2\}` has MEAN exactly `w` (Parseval) but is approximately
# EXPONENTIAL, so its MINIMUM over `m` conjugates is `≈ w/m` — a factor `m` below the mean, not `O(1)`
# below. At the prize: `\min ≈ 85/128 = 0.66`, against the `m/2 = 64` the cage needs — a factor `≈100`.
# MEASURED at `u=32` over 60 principal specimens (`\mathcal N(γ) = p` exactly): `\min_b|γ_b|^2` ranges
# `0.0004`–`1.140`, median `≈0.15`, NEVER exceeding `m/2 = 8` — the flattest specimen is `7×` short.
# **So the flat branch is essentially never realized, the cage radius is `m/\min ≈ m^2/w = 193`, and
# the module route gives no bound. THE MECHANISM, banked: the program's flatness results are
# GEOMETRIC-MEAN statements (Hadamard, the `Δ`-gates, the `k`-point floors); the cage needs a MINIMUM
# statement; and order statistics separate the two by a factor `m`. Flat in the geometric mean does
# not mean flat in the minimum.**
# **Theorem 167 (the incidence/design/LP family, closed four ways, [P]): (a) DELSARTE LP on the
# accident code in the Hamming scheme is the MacWilliams identity of the kernel code, which is
# Theorem 73 (Thm 140) — design/LP methods reduce EXACTLY to the identity the closed loop already
# owns, and cannot gain. (b) FRANKL–WILSON / Ray-Chaudhuri–Wilson need few distinct intersection
# values; the accident inner products span a full range, so no restricted-intersection bound applies.
# (c) The GRAM/RANK bound (`N ≤ m(w^2-c^2)/(w^2-mc^2)`, the Fisher/Bose argument) needs
# `|⟨v,v'⟩| ≤ w/\sqrt m = 1.41`, while the separation lemma plus 2-dimensional Hermite give EXACTLY
# `|⟨v,v'⟩| ≤ 8` — provably tight, a factor `5.7` short. (d) BAND-LIMITED (Selberg-type) majorants:
# `\hatg` supported in `[-δ,δ]` with `δ < \tfrac12p^{-1/m}` (so `𝔭^*` has no point in the support)
# forces `\hatg(0) ≥ 1/δ > 2p^{1/m}`, hence a bound `≥ (2p^{1/m})^m/p = 2^m = 2^{128}` — WORSE than
# the Gaussian's `2^{37.8}`. The soft tail is essential and the Gaussian is near-optimal in the
# majorant family, confirming `2^{37.8}` as the counting floor from a second direction.**
#
# **BIT-GAIN 0.0000. A new correctly-signed per-field theorem (the first of its kind), the exact
# order-statistics reason its hypothesis fails, and the incidence/design/LP/majorant family closed
# with four independent arguments.**

*Round output. **[P]** proved, **[M]** measured (`experiments/module_cage.py`: 60 principal specimens
at `u=32` — norm-exactly-`p` generators, conjugate minima, orbit counts). Responds to the
projection/injection/endomorphism and incidence-matrix/block-design directives. No subagents used.*

---

## 1. Theorem 165 — the module cage **[P]**

**The shift of viewpoint.** Every counting bound so far (theta, packing, Minkowski) treats
`𝔭 ⊂ ℤ^m` as a rank-`m` ℤ-lattice. It is more: a rank-ONE module over `\mathcal O = ℤ[ζ_u]`. The
endomorphisms available are all of `\mathcal O`, not just the shift `ζ` (which the program has used
as orbit quantization, Thm 113).

**The injection.** If `𝔭 = (γ)` — which holds exactly when some accident has `\mathcal N(γ) = p` —
then `α ↦ αγ` is an injective `\mathcal O`-module map `\mathcal O ↪ 𝔭` (injective because
`ℤ[ζ]` is a domain), and it is ONTO `𝔭`. So **the accident set is the pullback of the ternary box:**
`A = \{αγ : α ∈ \mathcal O,\ αγ ∈ \{0,±1\}^m\}`, and `N = \#\{α ≠ 0 : αγ\ \text{ternary}\}`.

**The cage.** Ternary `v = αγ` has `\|v\|_2^2 ≤ m`; Parseval on the conjugates gives
`\|v\|_2^2 = \tfrac1mΣ_b|α(ζ_b)|^2|γ(ζ_b)|^2`. Hence

> **`Σ_b|α_b|^2|γ_b|^2 ≤ m^2`  (the `γ`-ellipsoid)  ⟹  `\|α\|_2^2 ≤ \dfrac{m}{\min_b|γ(ζ_b)|^2}`.**

**Corollary (flat generator ⟹ the wall).** If `\min_b|γ(ζ_b)|^2 > m/2` then `\|α\|^2 < 2`, so
`α ∈ \{0, ±ζ^j\}` and

> **every accident is `±ζ^jγ`: `N = u = 256 ≤ 1023`, and the wall holds at `p` — per-field,
> unconditional, no averaging.**

This is the program's **first per-field sufficient condition for the wall.** It is correctly signed
(an upper bound on a count), it uses the ring structure no previous tool used, and it gives a clean
dichotomy: at any field where `𝔭` has a ternary generator, *either the wall holds outright, or that
generator has a small conjugate.*

## 2. Theorem 166 — the flat branch is empty **[P + M]**

**The obstruction, exactly.** For ternary `v`, `\tfrac1mΣ_b|v(ζ_b)|^2 = \|v\|^2 = w` — the profile's
**mean is the weight**. But the profile is a sum of `w` unit phasors per conjugate, hence
approximately a complex Gaussian, hence `|v(ζ_b)|^2` is approximately **exponential with mean `w`**.
The minimum of `m` such:

> **`\min_b|v(ζ_b)|^2 ≈ w/m` — a factor `m` below the mean, not `O(1)` below.**

At the prize, `w ≈ 85`, `m = 128`: `\min ≈ 0.66`, against the `m/2 = 64` the cage requires — short by
a factor `≈100`.

**Measured** (`u=32`, `m=16`; sixty primes possessing an accident with `\mathcal N(γ) = p` exactly,
i.e. a genuine principal ternary generator):

```
w(gamma):        5 - 13          min_b |gamma_b|^2:  0.0004 - 1.140   (median ~ 0.15)
required m/2:    8.0             flattest specimen is 7x short;  0 of 60 satisfy the hypothesis
cage radius m/min:  14 - 73000   (vs the <2 needed)         orbits N/u observed: 46 - 90
```

> **Zero of sixty. The flat branch is not rare — it is empty in the measured range**, and the
> exponential-minimum law says why: the cage needs the profile's *minimum* to be within a factor `2`
> of `m`, while it sits a factor `m` below the *mean*.

**The banked mechanism (a distinction the program had not made explicit).** Every flatness result the
program owns is a **geometric-mean** statement — Hadamard/AM–GM (Thm 109), the `Δ`-gates (Thm 114),
the `k`-point floors (Thm 144), the polarized floor (Thm 121). The cage needs a **minimum**
statement. Order statistics separate the two by a factor `m`:

> **flat in the geometric mean ⇏ flat in the minimum.** This is why every radial tool the program has
> built stops short of controlling the cage, and it is the sharpest available statement of what a
> future flatness theorem would have to say (a *lower bound on the smallest conjugate*, which no
> AM–GM-type argument can produce).

*(Regime note, applied before interpreting: the sixty specimens are wet-regime primes (`46–90`
orbits), so their orbit counts say nothing about the wall. What transfers is the profile order
statistics, which is a property of ternary vectors and their conjugates — regime-independent.)*

## 3. Theorem 167 — the incidence/design/LP family, closed **[P]**

**(a) Delsarte LP = the identity.** The accident set is a code in the ternary Hamming scheme; the
Delsarte linear-programming method operates on its distance distribution via MacWilliams duality.
But Thm 140 established that the complete-weight-enumerator MacWilliams identity of the kernel code
**is Theorem 73**. So the entire LP/design apparatus, applied here, reproduces the identity the
closed loop (Thm 108) already owns — **it cannot gain, by the closed-loop theorem.**

**(b) Restricted intersections.** Frankl–Wilson and Ray-Chaudhuri–Wilson bound families whose
pairwise intersections take `s` distinct values by `\binom ms`. The accident inner products
`⟨v_i,v_j⟩` are integers spanning a full range `[-(w-8), w-8]`, with no modular or design-theoretic
restriction available. **Not applicable.**

**(c) The Gram/rank (Fisher–Bose) bound.** For `N` vectors of norm² `w` with `|⟨v_i,v_j⟩| ≤ c`,
`(\mathrm{tr}\,G)^2 ≤ m\,\mathrm{tr}(G^2)` gives `N ≤ m(w^2-c^2)/(w^2-mc^2)`, **valid only when
`c < w/\sqrt m`** — at the prize's bottom stratum `c < 16/11.31 = 1.41`. What the structure actually
provides: `v_i ± v_j ∈ 𝔭∖0` gives `|⟨v_i,v_j⟩| ≤ w - 8`, and the 2-dimensional Hermite bound on the
sublattice `ℤv_i+ℤv_j` (`λ_1^2 ≤ γ_2\sqrt{\det}`, `γ_2 = 2/\sqrt3`) gives **exactly `|⟨v_i,v_j⟩| ≤ 8`**
— and Hermite is attained in dimension 2, so this is tight. **Short by a factor `5.7`, provably.**

**(d) Band-limited majorants.** If `\hat g` is supported in `[-δ,δ]` with `δ` small enough that `𝔭^*`
has no nonzero point in the support (heuristically `2δ < p^{-1/m}`), the count is exactly
`\hat g(0)^m/p`. But `g ≥ 0` with `\hat g` supported in `[-δ,δ]` and `g(0) ≥ 1` forces
`1 ≤ |h(0)|^2 ≤ δ\|\hat h\|_2^2 = δ\hat g(0)` (writing `g=|h|^2`, Cauchy–Schwarz on the support), so
`\hat g(0) ≥ 1/δ > 2p^{1/m}` and

> **bound `≥ (2p^{1/m})^m/p = 2^m = 2^{128}`** — far worse than the Gaussian's `2^{37.8}`.

**The Gaussian's soft tail is essential**, and `2^{37.8}` is confirmed as the majorant family's floor
from a second, independent direction (Thm 164 gave the first).

## 4. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 165 (the rank-one module view; `α ↦ αγ` injection; the `γ`-ellipsoid cage
`\|α\|^2 ≤ m/\min_b|γ_b|^2`; the flat-generator corollary — the first per-field sufficient condition
for the wall, and the resulting dichotomy); Thm 166's mechanism (mean `= w` by Parseval vs minimum
`≈ w/m` by exponential order statistics; geometric-mean flatness ⇏ minimum flatness); Thm 167 (a)–(d)
(Delsarte = the identity; Frankl–Wilson inapplicable; Gram/rank short by a provably tight factor
`5.7`; band-limited majorants give exactly `2^m`).

**Measured [M]:** sixty principal specimens at `u=32` — generator weights `5–13`, conjugate minima
`0.0004–1.140` (median `≈0.15`), **none** reaching `m/2 = 8`; cage radii `14–73000` against the `<2`
required.

**Not claimed:** that the flat-generator theorem is useful in practice (Thm 166 shows its hypothesis
is heuristically unreachable — it is a genuine theorem with an empty domain in the measured range,
and I am reporting it as such); that the cage helps without principality (it requires
`\mathcal N(γ) = p`, i.e. the crystallized bottom stratum); that `\min ≈ w/m` is proved (it is the
Gaussian/order-statistics heuristic, matched by sixty measurements).

**Method note.** The projection/injection directive pointed at the one piece of structure every
counting tool had ignored: `𝔭` is not merely a lattice, it is a rank-one module, and multiplication
by a generator is an exact injection that converts "count ternary points of `𝔭`" into "count integer
points of `\mathcal O` in a `γ`-ellipsoid". That conversion produces the program's first per-field
sufficient condition for the wall — and then, honestly measured, shows the condition is never met,
for a reason worth more than the theorem: **the program's entire flatness arsenal controls geometric
means, while the cage needs a minimum, and order statistics separate those by a factor `m`.** The
incidence/design side closed cleanly and in four independent ways, the sharpest being that Delsarte
LP here *is* Theorem 73 — the block-design machinery, applied to this object, returns the identity the
program started from.
