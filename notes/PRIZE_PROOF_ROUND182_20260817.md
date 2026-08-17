# THE PRIZE — ROUND 182: the heat deficit is **one shell at two radii**; and Pascal's triangle is the shared skeleton of inverse-LO stability and RSD — **the same LP duality, discrete and continuous**

**2026-08-17.** Continuing R181's frame, plus the Pascal link.

## 1. The mechanism, measured: same shell, different radius

Six split primes, `𝔭 ⊂ ℤ[ζ_16]`, rank 8, `t = 1`:

| `p` | kissing(`𝔭̃`) | `λ₁²(𝔭̃)` | heat deficit | one-shell prediction | pred/meas |
|---|---|---|---|---|---|
| 10177 | **16** | 1.095 | 0.1494 | 0.1787 | 1.20 |
| 10273 | **16** | 1.490 | 0.3997 | 0.5431 | 1.36 |
| 10289 | **16** | 1.291 | 0.3653 | 0.4141 | 1.13 |
| 10337 | **16** | 1.388 | 0.3640 | 0.4874 | 1.34 |

> ### `kissing(𝔭̃) = 2h = kissing(ℤ^h)` in **every** case — for opposite reasons: `ℤ^h`'s coordinate cross versus **one free Galois orbit** (the negacyclic action is free, R173-A step 6). The two lattices carry the *same number* of minimal vectors and differ only in the **radius** of that shell: `1` versus `λ₁² ≈ e^γ`.

And the deficit is the one-shell formula `2h(e^{−πt} − e^{−πtλ₁²})` to within **13–36 %**, the
remainder being higher-shell compensation. **RSD, for this family, is one shell at two radii.**

## 2. Pascal's triangle is the skeleton of both conjectures

`Θ_{ℤⁿ}(t) = θ₃(q)^n` — the **n-fold convolution** of the one-dimensional theta. Pascal's triangle
*is* that convolution structure: row `n` is the coefficient list of `(x+y)^n`, i.e. the `n`-fold
self-convolution of `(1,1)`.

On the LO side, the extremal increment system is `a₁ = … = a_n`, which makes the subset-sum
distribution the **binomial**, with maximal fiber `C(n,⌊n/2⌋)` — the maximum of Pascal's row
(Erdős, via **Sperner**: the fibers are antichains and the largest antichain is the middle layer).

> ### Both conjectures assert the same thing: **the `n`-fold convolution of the one-dimensional case is the maximum.** RSD — `θ₃^n` maximises heat among *stable* lattices. Inverse-LO — the binomial maximises concentration among *dispersed* increment systems. Stability and dispersion are the same normalisation, preventing collapse.

**The hinge identity.** Wikipedia's `Σ_k C(n,k)² = C(2n,n)` — Vandermonde's convolution — is
exactly the bridge. The LO **second moment** is
`Σ_λ N(λ)² = #{(ε,ε') : Σ(ε_i−ε'_i)a_i = 0}` — a **weighted count of lattice points in the
relation set**, i.e. a theta value. In the extremal case that count is `Σ_k C(n,k)² = C(2n,n)`.
**So the identity that evaluates the LO extremal is the identity that evaluates the lattice
count**; the campaign's Theorem A + Banaszczyk is precisely this bridge in the general case.

**And why the pure power is extremal in both: the CLT.** The `n`-fold convolution converges to the
Gaussian, and at fixed energy the Gaussian maximises central density. Both conjectures are
instances of *the most-Gaussian configuration concentrates most* — Pascal's triangle being the
`n`-fold convolution made explicit, and its normal limit the reason it wins.

## 3. The method link — the payload

| | inverse-LO stability (rung 3) | RSD (given field) |
|---|---|---|
| ambient | Boolean lattice `{0,1}ⁿ` | `ℝⁿ` |
| extremal | middle layer, `C(n,⌊n/2⌋)` | `ℤⁿ`, `θ₃^n` |
| classical theorem | **Sperner**, via **LYM** / symmetric chain decomposition | **RSD**, open |
| LP machinery | **Delsarte**, eigenbasis **Krawtchouk** | **Cohn–Elkies**, eigenbasis **Hermite/Gaussian** |

and **Krawtchouk polynomials converge to Hermite polynomials** in the standard scaling limit.

> ### inverse-LO stability : Sperner / LYM / Krawtchouk :: RSD : Cohn–Elkies / Hermite. **The same linear-programming duality, discrete and continuous, with Pascal's triangle as the shared skeleton and Krawtchouk → Hermite as the literal limit joining them.**

That is the beautiful link, and it *unifies the prize's two open halves*: rung 3 (inverse-LO
stability — R176's Conjecture 174-A′) and the given-field residual (RSD — R181's Conjecture
181-A) are the **discrete and continuous cases of one LP duality**. The campaign already stands on
both sides without having said so: R164 reached for Harper/compression on the Boolean side, R180–181
for theta extremality on the lattice side.

## 4. What it suggests doing

One method, two instantiations: **build an LP certificate.**

- *Continuous:* a Cohn–Elkies-type auxiliary function certifying `Θ_L(t₀) ≤ C·Θ_{ℤⁿ}(t₀)` for
  stable `L` with `λ₁² ≥ 1.78` — local RSD (181-A), where §1 says the whole content is one shell's
  radius.
- *Discrete:* a Krawtchouk/LYM certificate that the crystal is the unique near-extremal family —
  174-A′, where R176 says the whole content is purity.

**A suggestive coincidence, fenced as such:** rank 8 — where §1 and R180 verified ideal-RSD — is
exactly the dimension in which the LP method is known to be *sharp* (E8; Viazovska). The prize
needs rank 128, which is not a dimension where the method is known to close.

## Fences

§1 is six primes at rank 8, full enumeration; `kissing = 2h` is measured here and at `h = 16`
(R168/R179's shell counts begin `{9:32}` = `2h`), and follows the free action only up to "one
orbit rather than several" — **the single-orbit fact is measured, not proved**. §2's identities are
standard; the identification of the LO second moment with a weighted lattice count is exact, and
the CLT reading is heuristic. §3's correspondence is a **structural analogy with one rigorous
joint** (Krawtchouk → Hermite); no theorem is transported across it here. §4 is a programme.
**No bound moved. RSD is not proved. The prize is not proved.**
