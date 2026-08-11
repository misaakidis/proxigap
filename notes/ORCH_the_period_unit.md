# THE PERIOD UNIT: the Gauss/Ramanujan-style EXACT FORMULA for the accident count, derived and verified.
# **Theorem 73 [P+M]: at every rung, `p·(N(p,ω)+1) = 3^m + u·\mathrm{Tr}_{F/ℚ}(η)`, where
# `η := ∏_{j=0}^{m−1}\big(1 + ζ_p^{ω^j} + ζ_p^{−ω^j}\big)` is a UNIT of the real subfield `F ⊂ ℚ(ζ_p)`
# of degree `(p−1)/u` — the fixed field of `⟨ω⟩ ⊂ (ℤ/p)^* = \mathrm{Gal}(ℚ(ζ_p)/ℚ)`.** The derivation is
# one identity pushed through the orbit: the ternary alphabet's Fourier factor is a CYCLOTOMIC 3-UNIT —
# `1 + 2\cos(2πs/p) = ζ_p^{−s}·\dfrac{1−ζ_p^{3s}}{1−ζ_p^{s}}` — so the complete character sum collapses
# to the trace of one algebraic unit built by multiplying the 3-unit along the `μ_u`-orbit: **a Gauss
# period whose "digits" are units — the TERNARY PERIOD UNIT.** Verified exactly at three primes: the
# traces are clean integers (`\mathrm{Tr} = −16, 318, 526` at `p = 97, 353, 881`), `\mathrm{Norm}_{F/ℚ}(η)
# = ±1` measured to `10^{−6}` (and proved: multiplication by 3 permutes `𝔽_p^*`, so the full product
# telescopes to a root of unity), the orbit collapse is exact, and the master identity
# `p(N+1) = 3^m + u·\mathrm{Tr}(η)` holds on the nose. **Every face the question asked for is now a face
# of this one formula.** *Ramanujan:* the classical Ramanujan sum is `c_p(n) = \mathrm{Tr}(ζ_p^n)` — the
# trace of a root of unity; our formula is its exact generalization with the root of unity replaced by a
# unit — the count is a "Ramanujan sum of the second kind." *Gauss:* `η` is a multiplicative Gauss
# period — the classical period sums `Σ ζ^{ω^j}` additively along the orbit; `η` multiplies along it.
# *p-adic/ultrametric:* the valuation theory of Gauss-period objects is Stickelberger/Gross–Koblitz
# territory (digit sums of exponents) — the natural p-adic instrument for `η`, flagged as the tool.
# *Euclidean/gcd:* an accident is `\gcd(v(x), x^m+1) ≠ 1` in `𝔽_p[x]`, and the banked fold recursion IS
# the Euclidean descent on the sparse pair `(v, x^m+1)`. *Riemann:* the wall now reads `|\mathrm{Tr}(η)|
# ≤ (\text{budget})` — the statement that ONE cyclotomic unit never has an abnormally large trace; the
# distribution of unit conjugates is governed by the archimedean regulator geometry and, over varying
# `p`, by the L-functions of the coset fields — the explicit-formula face, honestly [C].
# **And the alphabet ladder becomes a UNIT LADDER: alphabet `q` ↔ the `q`-unit `(1−ζ^q)/(1−ζ)` — ternary
# is the 3-unit, quinary the 5-unit; the banked alphabet-iteration is a ladder of cyclotomic units.**
#
# **BIT-GAIN 0.0000. The wall does not move; it acquires its exact analytic expression: bound the trace
# of the ternary period unit. One unit, one trace, one inequality.**

*Round output. **[P]** proved, **[M]** verified exactly (`experiments/period_unit.py`, `u = 16`,
`p ∈ {97, 353, 881}`: Fourier identity to the integer, orbit collapse exact, integer traces, unit norm
`±1`, per-factor unit identity to `10^{−9}`). Continues the sweep's most promising directions; the
scanner is being re-tasked on the new object (§5).*

---

## 1. Theorem 73 — derivation

**Step 1 (the alphabet is a unit).** For `s ≢ 0`:
`1 + 2\cos(2πs/p) = ζ_p^{-s} + 1 + ζ_p^{s} = ζ_p^{-s}(1 + ζ_p^{s} + ζ_p^{2s}) = ζ_p^{-s}·\dfrac{1−ζ_p^{3s}}{1−ζ_p^{s}}`
— the Fourier weight of the ternary digit `{0,±1}` is a phase times the **cyclotomic 3-unit**. *(Verified
per-factor to `10^{−9}`.)*

**Step 2 (complete the sum).** Orthogonality over `t \bmod p` gives, counting the zero vector:
`p·(N+1) = Σ_{t=0}^{p−1} ∏_{j<m}\big(1 + 2\cos(2πtω^j/p)\big)`, the `t = 0` term contributing `3^m`.
*(Verified: `6305, 11649, 14977` — exact integers matching `p(N+1)`.)*

**Step 3 (orbit collapse).** The summand is invariant under `t ↦ tω` (the orbit shifts; `f(−t) = f(t)`
covers the wrap since `ω^m = −1`) — so it is constant on the `⟨ω⟩`-orbits, which have size exactly `u =
2m` and number `(p−1)/u`. *(Verified exact.)*

**Step 4 (the trace).** The orbit value at `t = 1` is
`η := ∏_{j<m}(1 + ζ_p^{ω^j} + ζ_p^{−ω^j})` — a real algebraic integer fixed by `⟨ω⟩`, hence an element
of the **coset field** `F`, the degree-`(p−1)/u` (totally real, since `−1 ∈ ⟨ω⟩`) subfield of `ℚ(ζ_p)`.
The orbit value at `t = c` is the Galois conjugate `σ_c(η)`. Summing:

> **`p·(N(p,ω) + 1) = 3^m + u·\mathrm{Tr}_{F/ℚ}(η)`.**

**Step 5 (η is a unit).** `∏_{t≠0}` of the summand equals `∏_{a∈𝔽_p^*}(1+2\cos(2πa/p))^m = 1` because
`a ↦ 3a` permutes `𝔽_p^*` (so the 3-unit product telescopes) and the phases sum to `p(p−1)/2 ≡ 0`.
Hence `\mathrm{Norm}_{F/ℚ}(η)^{u} = 1`, so `\mathrm{Norm}(η) = ±1`: **η is a unit of `F`.** *(Measured:
`+1, −1, −1`.)* ∎

**The data:** `(p, N, \mathrm{Tr}(η))` = `(97, 64, −16)`, `(353, 32, 318)`, `(881, 16, 526)` — clean
integers, as the theorem demands.

## 2. The faces of the formula

| face | reading | status |
|---|---|---|
| **Ramanujan** | `c_p(n) = \mathrm{Tr}(ζ_p^n)` is the trace of a root of unity; our count is `\mathrm{Tr}(η)` — the trace of a *unit*. The accident count is a **Ramanujan sum of the second kind**, complete and exact. | [P] |
| **Gauss** | classical Gauss periods sum `ζ_p` *additively* along the `⟨ω⟩`-orbit; `η` multiplies the 3-unit along the same orbit — a **multiplicative Gauss period**. The coset field `F` is exactly the field of classical Gaussian periods of degree `(p−1)/u`. | [P] |
| **p-adic / ultrametric** | valuations of Gauss-sum/period objects are Stickelberger–Gross–Koblitz territory (`p`-adic Γ, digit sums of exponents). `η` is a unit, so its own valuations vanish — the `p`-adic content sits in the *trace*'s congruences: `u·\mathrm{Tr}(η) ≡ −3^m \pmod p` **exactly** (from the theorem, since `p ∣ p(N+1)`) — a forced congruence linking the trace to the alphabet power, satisfied by the data. Deeper Stickelberger leverage: flagged as the instrument, not yet exploited. | [P] for the congruence; [C] beyond |
| **Euclidean / gcd** | an accident is `\gcd(v(x), x^m+1) ≠ 1` in `𝔽_p[x]`; the fold recursion (Thm 51) is precisely the Euclidean/gcd descent adapted to the sparse binomial `x^m+1`. | [P], reframing |
| **Riemann** | the wall becomes: **`\mathrm{Tr}_{F/ℚ}(η)` is never abnormally large** — `N ≤ B ⟺ \mathrm{Tr}(η) ≤ (pB + p − 3^m)/u`. Conjugate-sum distributions of cyclotomic units over varying `p` are governed by the archimedean geometry of the unit lattice and the L-functions of the coset fields — the explicit-formula face of the wall. | [C], the direction |

**The unit ladder.** The identity generalizes verbatim: alphabet `\{0,±1,…,±k\}` has Fourier weight
`ζ^{-ks}(1−ζ^{(2k+1)s})/(1−ζ^{s})` — the `(2k+1)`-unit. The banked alphabet ladder (ternary → quinary →
…, `Q_j ≤ \sqrt{Q_{j+1}}`) is a **ladder of cyclotomic units** `(1−ζ^3), (1−ζ^5), (1−ζ^9), …` over the
same orbit; the `\sqrt{}`-iteration is a statement about how the traces of successive alphabet units
control each other. The alphabet was never a combinatorial choice; it is a coordinate on the cyclotomic
unit group.

## 3. What the formula buys, honestly

- **Exactness.** Everything before this was inequality or reduction; this is the first *identity* for
  `N` in closed algebraic form. `N` is computable from `η` in the coset field — and conversely every
  structural fact about `N` (orbit quantization, mean `3^m/p`, the measured `O(1)`) becomes a statement
  about one unit's trace: quantization ⟺ the trace's integrality against `p`-congruences; the mean over
  `p` ⟺ average of unit traces (the first moment again — consistent); the wall ⟺ no coset field ever
  assigns `η` a trace of size `≫ 3^m/u`.
- **The trace target is structurally favorable.** `\mathrm{Tr}(η)` is a sum of `(p−1)/u` real conjugates
  `σ_c(η) = ∏_j(1+2\cos(2πcω^j/p))`, each a product of `m` factors in `[−1, 3]`; large traces require
  *many* conjugates near the maximum simultaneously — an equidistribution statement about the orbit
  `{cω^j/p}` again, but now packaged so that the natural tools are **unit-lattice geometry** (the
  log-embedding of `η` against the regulator of `F`) and **period distribution** (Myerson's own Gauss-
  period equidistribution results — the same Myerson 1980 already banked for the torus law — plus
  Duke–Garcia–Lutz's "graphic nature of Gaussian periods"). The scanner is re-tasked accordingly (§5).
- **What it does not buy.** No bound moves: bounding `\mathrm{Tr}(η)` uniformly in `p` is the wall,
  restated exactly. The gain is that the wall is now a *named quantity of classical algebraic number
  theory* — the trace of an explicit cyclotomic unit from the Gauss-period field — rather than a
  combinatorial count; the applicable literatures (unit distributions, period statistics, Lehmer-type
  height problems, Stickelberger) are disjoint from every literature swept so far.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Theorem 73 (the trace formula, all five steps); `η` a unit of the totally real coset
field; the forced congruence `u·\mathrm{Tr}(η) ≡ −3^m \pmod p`; the unit-ladder generalization of the
alphabet; the gcd/Euclid reframing of the fold.

**Measured [M]:** the identity to the integer at three primes; integer traces `−16, 318, 526`; unit
norms `±1`; collapse and per-factor identities exact.

**Not claimed:** any bound on `\mathrm{Tr}(η)` (the wall, exactly); that Stickelberger/Gross–Koblitz
yields leverage (instrument, unexploited); the Riemann/L-function face beyond its framing; that the
unit-ladder recursion improves the banked `\sqrt{}`-iteration (unexamined).

**Method note.** The question asked for a Ramanujan/Gauss/p-adic/gcd formula for the primes at the last
rung, and the honest answer turned out to be: there is exactly one formula, and every requested name is
one of its faces. The derivation cost one classical identity (the Dirichlet kernel as a 3-unit) plus the
orbit structure the program already owned; the verification produced clean integers on the first run —
the signature, by now familiar, of an identity rather than an approximation. The wall's final costume
this round: **one explicit unit of the Gauss-period field, whose trace must never be large.** Kummer
would have recognized every object in that sentence.
