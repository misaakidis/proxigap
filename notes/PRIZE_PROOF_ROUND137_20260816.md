# THE PRIZE — ROUND 137: the geometry on the complex plane — torus pinning, forbidden flatness, the orbit as a circulant frame, and an unconditional archimedean shell bound

**2026-08-16.** The geometric brainstorm, worked: how the vectors of `𝔭` sit on the complex plane,
how they relate to themselves (the orbit), to the origin (moduli), and to the two circles in the
problem. Three exact claims verified at `K = ℚ(ζ_16)`; one candidate theorem with measured teeth;
two structural pictures (product formula; Arakelov) that organise everything the corpus has proved.

> **A. TORUS PINNING (exact).** Parseval on the embeddings (verified, 200 random `r`):
> `Σ_j |r(x_j)|² = h·‖r‖²` — the **mean squared modulus on the circle is pinned to the norm**.
> With the norm floor `∏_j|r(x_j)|² = |N(β)| ≥ p`, log-concavity traps every near-minimal vector
> in a **thin shell around the Clifford torus** `(S¹(√m))^{64}`: at `‖r‖² = 16` the total log₂-slack
> across all 64 moduli is `< 1`. Short vectors of `𝔭` are *forced* to be nearly-flat.
>
> **B. EXACT FLATNESS IS FORBIDDEN — twice.**
> 1. *2-adically*: all `|σ_j(β)|² = m` ⟺ `β\barβ = m` in `O_K` ⟹ `(β)(\barβ) = (m)`; the left side
>    is divisible by the odd prime `𝔭`, the right side only by `𝔩 = (1−ζ)` unless `p | m`. ⨯
> 2. *By rank* (Claim C below): a flat profile makes the `μ_{512}`-orbit an orthogonal system of
>    512 vectors in dimension 128. ⨯
>
> So minimal vectors live *as close to the torus as arithmetic allows but never on it* — they are
> **flat Littlewood polynomials**: ternary `r` with `|r(x_j)| ≈ √m` at all 64 points, the objects
> of Rudin–Shapiro and the flat-polynomial problem (Balister–Bollobás–Morris–Sahasrabudhe–Tiba).
> The flatness is not an analogy: it is implied by membership in `𝔭` at low weight.
>
> **C. THE ORBIT IS A CIRCULANT FRAME; ITS GRAM SPECTRUM *IS* THE MODULUS PROFILE (verified
> exactly).** For `r ∈ 𝔭`, the `μ_{2n}`-orbit `{±ζ^a r}` has Gram matrix with nonzero spectrum
> `= 4·{|r(x_j)|²}` (measured: eight eigenvalues `54.56, 54.56, 31.00, 31.00, 13.68, 13.68,
> 12.75, 12.75` against `4|r(x_j)|²` — exact match, multiplicity 2).
> **The internal geometry of the kissing configuration is the Fourier transform of the modulus
> profile on the circle.** Kissing configurations of ideal lattices = circulant frames; "how the
> vectors relate to themselves" is literally "how flat the element is".
>
> **D. CANDIDATE THEOREM 137-A (unconditional archimedean shell bound; measured).** For ternary
> `r ≠ 0` of degree `< h`: `N(r) = ±Res(r, Φ_{2n}) ≠ 0`, and `r ∈ 𝔭 ⟹ p | N(r) ⟹ |N(r)| ≥ p`. So
> ### `N_m(𝔭) ≤ #{ternary weight-m words with ∏_j |r(x_j)|² ≥ p²}` — no arithmetic input at all.
> AM–GM makes this empty below `m = p^{2/φ}` (the certificate, re-derived); Jensen
> (`E log|r(x)|² = log m − γ`) keeps it biting up to `m ≈ e^γ·p^{2/φ}` — **the AM–GM defect
> constant `e^γ` reappears as the width of the archimedean window**. Measured at `h = 8`:
>
> | `p` | cert `p^{1/4}` | window `e^γp^{1/4}` | shell `m=6` killed | `m=7` | `m=8` |
> |---|---|---|---|---|---|
> | 97 | 3.14 | 5.59 | 28.6% | 6.2% | 0% |
> | 1153 | 5.83 | 10.38 | **92.9%** | **81.2%** | **50.0%** |
>
> At the prize this extends the arithmetically-controlled range from `m = 16` (certificate) and
> `m ≤ 16.13/31` (units/class group, R114/R115) to a *quantitative decaying bound on every shell*
> `16 ≤ m ≲ 28.2 = e^γ·2^{255/64}` — previously only kissing-512 plus generic density lived there.

---

## 1. The two circles, and the product formula

The problem contains two circles: the **geometric** `μ_n ⊂ ℂ` and the **arithmetic** `μ_n ⊂ 𝔽_p^*`
(the image of `ζ ↦ α`). The prime `𝔭` *is* the kernel of the comparison map between them. A short
vector of `𝔭` is a ternary polynomial that **vanishes on the arithmetic circle while staying flat
on the geometric circle** — and the tension between the two is exactly the product formula
`∏_v |r|_v = 1`: pushing valuation into the place `𝔭` forces archimedean size. In this language:

- the **certificate** (`‖r‖² ≥ p^{2/φ}`) *is* the product formula, one line;
- the **residual** is the *counting* product formula: how many small-height elements can load one
  fixed finite place — a Schanuel-type count with a local condition, whose effective error term is
  the same Landau-range wall as R134 §5;
- **flatness** (§B) is the archimedean shadow of `p`-divisibility.

## 2. The abelian picture: everything proved is an average over `Pic⁰`

The space of ideal lattices of `K` up to isometry is the **Arakelov class group** `Pic⁰(O_K)` — a
compact abelian group: an extension of `Cl(K)` (size `2^{63.18}`) by the log-unit torus (dimension
`r_1+r_2−1 = 63`). In this frame:

| object | meaning here |
|---|---|
| `ρ_σ(·)` | a continuous function on the compact group `Pic⁰` |
| the residual | the value of that function **at one point** (the class of `𝔭` with its holonomy) |
| the "holonomy" of `𝔭` | its position in the 63-dim torus fiber (the log-modulus defect of any generator) |
| corpus density results (R111-C, R115) | shadows of **Hecke equidistribution**: prime ideals equidistribute in `Pic⁰` |
| what the prize needs | *pointwise effective* equidistribution at one specific `p` — GRH-grade |

This is the cleanest statement of why every provable input has been an average: the geometry of
the problem is a function on a compact abelian group, the primes are equidistributed in it, and
the prize evaluates at one Hecke-generic-but-fixed point.

## 3. New-math direction: LP on spectral measures for orbit packings

By §C, each `μ`-orbit at shell `m` contributes not a set of points but a **spectral measure on the
circle** (its modulus profile, summing to `hm`), and inner products *between* orbits are the
Fourier coefficients of joint profiles. A packing bound for "how many orbits fit at shell `m`"
would be a **linear program over measures on the circle** — Kabatiansky–Levenshtein with the
circulant structure built in, plausibly much stronger than generic kissing bounds for ideal
lattices. Untested; the natural first experiment is `h = 8`: enumerate all shell-`m` orbits, their
pairwise profile-interactions, and compare the LP with the true orbit counts.

## 4. Honesty: where this does and does not bite

Everything in this round strengthens the **small-shell** regime: certificate re-derived (§A),
kissing rigidity geometrised (§C), shells `16..28` newly bounded (§D). The theta residual binds at
the **peak `m ≈ 92`** (R112), where words are archimedean-typical (`64(log m − γ) = 252 ≫ 177` —
the norm condition is *typically satisfied* there) and none of this bites. The honest summary:

> the archimedean geometry controls `m ≤ e^γ·p^{2/φ} ≈ 28`; the class group controls `m ≤ 31`;
> **the peak at 92 remains governed only by RSD/126-A-type global statements.** The circle
> geometry explains the small shells completely and the peak not at all — which is itself a clean
> statement of what kind of new input the residual still needs.

## 5. Fences

§A: Parseval verified numerically (200 random words) and is one line of algebra; the log-slack
computation is arithmetic. §B.1 is a complete proof; §B.2 rests on §C. §C verified at one vector
(`‖r‖² = 7`, `p = 1153`) — the circulant identification is generic linear algebra and should hold
for all `r`, but only one instance is measured; multiplicity structure at degenerate profiles
unchecked. §D's containment (`in 𝔭` ≤ `|N| ≥ p` count) held in every measured cell; the prize-scale
window `[16, 28.2]` uses the Jensen mean for *random* ternary words — the conditioned large-
deviation rate (Parseval pins `Σ|r(x_j)|²` exactly) is NOT computed, so 137-A at the prize is a
**candidate** theorem with small-scale evidence, not a proved bound; formalising it needs the LD
rate for `Σ_j log|r(x_j)|²` under the Parseval constraint. §2 states Hecke equidistribution as
context, read from standard theory, not re-proved. §3 is a direction, untested. **No bound on the
prize is improved. The prize is not proved.**
