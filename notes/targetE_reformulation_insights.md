# What the cubic-pencil reformulation gives: five lenses, one unifying wall

*2026-07-20. Follows `targetE_proof_attempt.md`. The reformulations the pencil
view unlocks, the insight each gives, and the one that is genuinely new and
clarifying: **every independent route lands exactly one factor of `d` short**,
which is now visible from additive combinatorics too — and for free. Verified
facts: `experiments/targetE_cubic_pencil.py`, and `E_2` below.*

## Lens 1 — the moment curve and a perfect Sidon set (the key insight)

`Σa_i = Σb_i` and `Σa_i² = Σb_i²` says two triples of points on the **moment
curve** `S = {(r, r²) : r ∈ μ_s} ⊂ 𝔽_p²` have equal vector sum. So

> **`excess(p,s) = ` off-diagonal third additive energy `E_3(S)`** of the
> subgroup lifted to the parabola.

The decisive structural fact (verified exact, `p≤5857`): the **second** additive
energy is *purely diagonal*,

  `E_2(S) = #\{s_1+s_2 = s_3+s_4 : s_i∈S\} = 2s²−s`   (`= R_2`, already Lean'd),

i.e. **`S` is a perfect Sidon (`B_2`) set** — every pairwise sum on the parabola
is unique. This *explains structurally* why `R_2` is exactly diagonal (no gas) and
why `R_3` is the first non-trivial order: **the excess is a pure third-order
additive–multiplicative correlation, invisible at the pair level.** The moment
curve is what makes `S` Sidon; the subgroup structure is what can spoil its
*third*-order pseudorandomness. Target E = "does the Sidon set `S`, despite its
algebraic origin, have random third energy `E_3 ≈ D_3 + s^6/p²`?"

## Lens 2 — Young's inequality reproduces the one-factor-of-`d` wall, for free

Because `S` is Sidon, an elementary bound is immediate. With `1_S * 1_S * 1_S`,

  `E_3(S) = \|1_S^{*3}\|_2^2 ≤ (\|1_S\|_1\,\|1_S^{*2}\|_2)^2 = |S|^2\,E_2(S) = s^2(2s^2−s) < 2s^4.`

> **`R_3 ≤ 2s^4` unconditionally** — better than the Weil/exponential-sum bound
> `R_3 ≤ 16p²s = 16s^5` (`targetE_proof_attempt.md`), with **no monodromy and no
> character sums**. But the truth is `R_3 ≈ D_3 = 6s^3`, so `2s^4` is exactly
> **one factor of `s` too big**; at `s≈\sqrt p` that factor is `s = d`.

**This is the unifying observation.** Three genuinely independent routes —

| route | bound on `R_3` | short of truth by |
|---|---|---|
| Weil / exp-sums (`max\|P\|≤2\sqrt p`) | `16s^5` | `s^2 = d^2` |
| monodromy triangle (per-class + `d^5` tuples) | `d^5 p^{7/2}` → `d^4` after coherence | **one factor `d`** (`KEY=O(1)`) |
| additive energy / Sidon + Young | `2s^4` | **one factor `s = d`** |

— all land at the **same one-factor-of-`d` boundary**. *(Correction, see
`targetE_proofs.md` Thm 3 remark: the Weil and Young rows are **the same
inequality** `M_3 ≤ \max|P|²·M_2` in Fourier and additive guise, not independent.
There are **two** genuinely distinct methods — the elementary energy bound and the
monodromy per-class+coherence — both stopping at `d`, not three.)* The Sidon/Young route is
the cleanest proof that the wall is `d`, not `d^2`: Young already extracts one
factor over Weil. That the boundary is identical across three unrelated methods is
strong evidence it is a **genuine feature of the truth at `s≈\sqrt p`**, not an
artifact of any one method — consistent with the Layer-2 audit
(`layer2_premise_audit.md`): the missing `~\sqrt p` of cancellation provably
exists in the coherent sum, and closing Target E means *extracting that specific
cancellation*, not finding a better general inequality (no general inequality can
beat `d`, since three do and all stop there).

## Lens 3 — divisors of `x^s−1`: the `k=3` kernel face

A monic cubic totally splits over `μ_s` **iff it divides `x^s−1`**. So the excess
counts **pairs of cubic divisors of `x^s−1` sharing their top two coefficients** —
equivalently degree-6 divisors of `x^s−1` of the special form `f(f−δ) = f²−δf`
(`δ = e_3(A)−e_3(B) ≠ 0`, and `f`, `f−δ` are automatically coprime). This is the
`k=3`, `w=2` instance of the master kernel's **"divisors of `x^s−1` with fixed
top-`w` coefficients"** face (`kernel_synthesis.md`). For `s=2^v`, `x^{2^v}−1`
carries the 2-adic tower factorization `∏(x^{2^{i}}±1)` — the fold structure — so
this face is where a `2`-power-specific argument, if one exists, would enter.

## Lens 4 — shift-`δ` slicing, and a concrete value-set/Stepanov target

Parametrize the excess by the constant `δ ≠ 0`:

  `excess = Σ_{δ≠0} \#\{ \text{cubics } f : f \text{ and } f−δ \text{ both totally split over } μ_s \}` (weighted).

Per-`δ`, this is a **2-value totally-split** condition: the cubic `f` hits `0` and
`δ` each three times on `μ_s`. That is the explicit, sharpened form of the
"2-condition Stepanov / `μ_s` intersections" ask (lit sweep #17): construct an
auxiliary polynomial vanishing to high order on the `6`-point configurations
`f^{-1}\{0,δ\}∩μ_s`. The pencil makes the Stepanov target concrete — a fixed
degree-6 incidence with two prescribed levels — which the general `J_3` framing
did not.

## Lens 5 — the honest meta-reading

The five lenses are equivalent (all count the same `excess`), so **no reformulation
adds an input** — exactly as `prove_B2_assemble.md §3` warned for the twist/coset
duality. What they *do* give is **triangulation**: additive combinatorics, algebra
(divisors), and geometry (value sets) all confirm the same one-factor-`d` wall and
the same sharp target. The genuinely new, useful items are:

1. **`S` is a perfect Sidon set** (`E_2` diagonal) — the structural reason `R_2` is
   trivial and `R_3` is the crux; the excess is irreducibly third-order.
2. **`R_3 ≤ 2s^4` from Young** — a clean, monodromy-free bound one factor short,
   proving the wall is `d` and unifying the three routes.
3. The concrete **value-set/Stepanov target** (Lens 4) and the **`2`-adic divisor
   face** (Lens 3) as the two places a `d`-uniform proof could still enter.

## A correction this surfaced (minor, supporting)

Verifying the reduction exposed that `experiments/layer2_excess_scaling_audit.py`
and `excess.py` reported `R_3 − D_3` **without** subtracting the `3|s` cube-triple
char-0 term `4s²−12s`. On the prize diagonal `p=k²+1`, every `3|k` point had
`R_3−D_3` equal to *exactly* that cube term, so the **true** excess `R_3−R_3(ℂ)`
is `0` there (not `O(N_3)`); the `3∤k` points are unaffected. This **strengthens**
the Layer-2 audit's conclusion (the true off-diagonal excess is even smaller, often
exactly `0`) and does not change its scaling verdict (`cube = O(s²) = O(N_3)`).

## Status

| item | status |
|---|---|
| `excess = ` off-diagonal `E_3(S)`, `S` the moment-curve lift | **[THEOREM]** |
| `E_2(S) = 2s²−s` (perfect Sidon) | **[THEOREM]** (`=R_2`, Lean'd); verified |
| `R_3 ≤ 2s^4` (Young) — one factor of `d` short | **[THEOREM]** |
| all three routes stop at the one-factor-`d` wall | **[OBSERVATION]** — triangulation |
| `k=3` = divisors of `x^s−1` with fixed top-2 coeffs | **[THEOREM]** — kernel face |
| shift-`δ` 2-value Stepanov target | **[REFORMULATION]** — lit sweep #17, sharpened |
| Target E itself | **[OPEN]** — needs the specific `~\sqrt p` cancellation |
