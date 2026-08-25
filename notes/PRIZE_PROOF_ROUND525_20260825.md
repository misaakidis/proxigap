# PRIZE ROUND 525 — the bridge, proved: **bad challenges = the ratio image**, exactly. Correlated agreement is rank 0, the gap is rank ≤ 1, the certificate is the proportionality constant — one 2×a matrix decides the prize

**2026-08-25. Analytical + exact verification (`p = 97`, `n = 16`, rungs 2 and 4; every clause,
zero exceptions).** Continuing `R524_base-1-rung-incidence.py`: its affine functional
`φ(γ) = c_0 + γc_1` generalizes into the missing **bridge** — the link from the census (which
the whole chain computes) to the MCA soundness error (which the prize asks about). Previously
that link was structural bookkeeping ("compare the census to the budget"). It is now an
**equality**, proved by two lines of linear algebra, valid for **every** pair — no smoothness,
no counting, no genericity.

---

## 1. The incidence theorem `[P — elementary; verified exactly]`

Fix the code `C = RS_k(D)`, a radius `δ = 1−ρ−a/n` (agreement `|S| = k+a`), and a line
`L = \{g_γ = f_0 + γf_1\}`. For each candidate agreement set `S`, let
`W_S = \{g : g|_S ∈ C|_S\}` — a subspace of **codimension `a`**, with dual functionals
`λ_i(f) = Σ_{x∈S} x^i f(x)/V_S'(x)`, `i < a` (the classical GRS dual). Assemble the **2×`a`
incidence matrix** `M(S) = \begin{pmatrix}λ(f_0)\\ λ(f_1)\end{pmatrix}`. Then, trivially and
completely:

> ### `\mathrm{rank}\,M(S) = 0` ⟺ `L ⊆ W_S` — **correlated agreement on `S`** (every point of the line agrees with the code on the same `S`).
> ### `\mathrm{rank}\,M(S) = 1` with `λ(f_1) ≠ 0` ⟺ **exactly one** bad challenge, `γ_S = −λ_i(f_0)/λ_i(f_1)` (any `i` with `λ_i(f_1) ≠ 0`; the value is independent of `i`).
> ### otherwise ⟺ no bad challenge from `S`.

Equivalently, in one sentence with the syndrome polynomials `Λ_f(z) = Σ_{i<a}λ_i(f)z^i`:
**the gap is the proportionality `Λ_{f_0} = −γ·Λ_{f_1}`, and the certificate `γ` is the
proportionality constant.** Hence

> ### **`\mathrm{Bad}(L) = \mathrm{image}` of the ratio map `S ↦ γ_S` on the rank-`≤1` stratum** — an **equality**, not a bound; and the MCA soundness error of `L` is exactly `|\mathrm{image}|/|F|`.

*Verified exhaustively (`p = 97`, `n = 16`, `k = 8`): for random pairs at rung 2, brute-force bad
sets `\{63, 50\}` = ratio images `\{63, 50\}`; at rung 4, `\{0\} = \{0\}`. **EQUAL in every
trial.***

**What it subsumes.** R408's dichotomy ("contained, or meets few") is sharpened to *"contained,
or meets in exactly one point, and that point is the certificate"*. The a=1 case
(`\mathrm{rank} ≤ 1` automatic on a 2×1 matrix — "hyperplanes are always met") is the attack line,
recovered. The **fibre** of `S ↦ γ_S` is the program's *image-vs-family* distinction, now
literal: measured `1.5–1.7` (generic, rung 2), `136/56 ≈ 2.4` (monomial, rung 2) — many sets,
one challenge; **only the image is the error**.

## 2. The certificate is the symmetric function — B6 re-derived, and the corner seen live `[verified]`

For the monomial pair `(x^{k+a}, x^{k})` of B127, the general theorem specializes exactly to the
program's normal form. Measured at `p = 97`, `n = 16`, `k = 8`:

| rung `a` | admissible `S` | gap condition | certificate | challenges | `|T|` |
|---|---|---|---|---|---|
| 2 | 136 | `e_1(T) = 0` **always** ✓ | `γ = ±e_2(T)` ✓ | 56 | 6 |
| 4 | 4 | `e_1 = e_2 = e_3 = 0` **always** ✓ | `γ = ±e_4(T)` ✓ | 4 | 4 |

— i.e. **the gap is the vanishing of the leading elementary symmetric functions and the
certificate is the next one** (B6/A9), now *derived* from the rank condition rather than posited.
And at rung 4, where `|T| = a`: the admissible `T` are **exactly the four `μ_4`-cosets**
(verified) with exactly `n/a = 4` challenges — **the corner theorem (B113) and its torsor value,
live**: maximal gap ⟹ coset ⟹ census `= n/a`.

The census decay across rungs is visible in the same table (`56 → 4` challenges as `a: 2 → 4`,
with generic pairs already at `0` by rung 4): the staircase's halving, at toy scale, with the
monomial pair extremal — which is precisely why the attack uses it.

## 3. How this closes the prize (the reasoning, end to end)

> **(1)** For any pair, `\mathrm{Bad}(L) = \{γ_S\}` — the ratio image (§1, elementary,
> unconditional). So the MCA error is *exactly* the number of distinct certificates over `|F|`.
> **(2)** The certificate at rung `a` is `±e_a(T)` on a gapped `T` (§2, the locator dictionary,
> now derived). So the error is governed by **the census of certificate values at rung `a`** —
> the object the entire chain computes.
> **(3)** That census is the **staircase**: `β(a,n) = H(μ)·n/2^{⌈\log_2a⌉} − Θ(\log n)` (the
> chart → the fold → the gate → Kraft; R517–R521).
> **(4) Safety**: `β(a^*) < A ⟹ \mathrm{Bad} < ε^*|F|` at radius `1−ρ−a^*/n` — for **every**
> pair, since (1) is pair-free reasoning.
> **(5) Attack**: at `a^*−1` the monomial pair realizes `≥ 2^A` distinct certificates (the
> spread numerals, B127) ⟹ `\mathrm{Bad} > ε^*|F|`.
> **⟹ `δ^* = 1 − ρ − a^*/n`, two-sided, with `a^* = 2^{s^*−1}+1`, `s^* = ⌈\log_2(H(μ)n/A)⌉`.**

The bridge was the last *structural* uncertainty on the safety side: the chain computed a census
and compared it to a budget; now the census **is** the error, by rank algebra. Both halves of
the prize meet through one object — the image of one ratio map.

## 4. What this does **not** close (honest)

- **General-pair census.** (1) is pair-free, but (2)–(3) compute the certificate census for the
  **structured** windows (the symmetric-function gap). For an arbitrary pair the gap is the
  proportionality of two *Cauchy-weighted* syndrome polynomials; bounding **that** image
  uniformly is the general-line safety statement — in the chain via the **vote dichotomy**
  (R412), and part of the safety write-out. §1 makes its *statement* exact; it does not evaluate
  it.
- **★** (numeral distinctness mod `p`), the **`ρ = ½` edge**, the **list-decoding half**, and the
  **write-outs** — unchanged.

## Fences

§1 is proved (rank algebra on a 2×`a` matrix; the dual formula is classical GRS duality) and
verified exhaustively at the stated sizes with brute force as the control. §2's identities are
verified exactly at two rungs, including the coset structure at the corner; they instantiate B6
and B113. §3 is the assembly, whose steps (3)–(5) carry their own standing statuses (staircase
`[P as marked]`; attack `[P]`; ★ open). §4 is the honest complement. **The prize is not
proved** — the distance is §4's list.
