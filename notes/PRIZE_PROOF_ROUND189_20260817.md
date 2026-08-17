# THE PRIZE — ROUND 189: the deep mechanism — **a principal ideal lattice *is* a free lattice field on `ℤ/h`** (Theorem 189-A, verified isometric); the given-field residual becomes the **dispersion problem** (Conjecture 189-B, 0 violations in 18,100 trials); and the cumulative-count refinement is **false**, so any proof must be global

**2026-08-17.** Asked for the deep fundamental mechanisms in lattice theory (including lattice
fields) and geometry, worked analytically. The round produced the campaign's cleanest
reformulation of the given-field half, plus one decisive negative.

## 1. The one mechanism under everything

Poisson summation on `𝔭` (dual = `ℤ^h + ℤ·a/p`, `a = (1,α,…,α^{h−1})`) *is* R134's holonomy
identity `ρ_σ(𝔭) = (1/p)Σ_c ∏_i θ₃(cαⁱ/p)`. So the residual, the ℓ² certificate (R170's Mahler
measure), and the LO fibers (R185's `S_a(k)`) are all the same statement:

> **sums of one fixed log-convex function along one geometric orbit `{cαⁱ}` track their mean** —
> and the prize is the max-vs-mean gap of that single object, appearing as Halász (fibers),
> as the theta peak (residual), and as reverse Minkowski (pointwise-vs-average).

## 2. Theorem 189-A — the free-field structure (verified isometric)

> Let `𝔭 = (v)` be principal and take the orbit basis `{ζ^j v}`. Its Gram matrix is **symmetric
> negacirculant**, `G_{jl} = ¼Σ_k |v(σ_k)|²·cos(π(2k+1)(j−l)/h)`, with **eigenvalues the
> conjugate profile** `(h/8)|v(σ_k)|²`, each twice. Hence the ideal lattice **is the Gaussian
> free field on the cycle `ℤ/h` with dispersion relation the profile**; covolume = `∏` profile;
> `ℤ^h` = the flat (decoupled) dispersion; and 188-A says `λ₁ = 1` forces flatness.

Verified at `h = 8, p = 10177`: `v = (−2,0,0,1,−2,1,0,1)` generates (`∏|v(σ)|² = p` exactly);
Gram eigenvalues = profile to `2·10^{−14}`; and the **norm multisets agree** — all 64 vectors of
norm ≤ 18 on both sides, max deviation `10^{−14}` (`ISOMETRIC`). *(Two bugs found and fixed en
route: an `h/2` scaling in the Gram, and a float-boundary loss at integer norms — both visible in
the script history.)*

**The lattice-field dictionary is now exact, not analogy:** twist = anisotropic couplings;
covolume 1 = `∏ω = 1`; stability = unit action floor; the cube = the *decoupled* field; and
Poisson swaps `ω ↦ 1/ω`, `t ↦ 1/t` — **the cube is the self-dual (Kramers–Wannier) point** of the
family. RSD-for-the-family says the decoupled field has the maximal partition function among
stable ones: *coupling, under stability, only cools.*

## 3. Conjecture 189-B — the dispersion problem (the final elementary form)

> **For every dispersion `c > 0` with `∏c_k = 1` and `λ₁(G(c)) ≥ 1`:
> `Θ_{G(c)}(t) ≤ Θ_{ℤ^h}(t)` for all `t > 0`.**

This is IDEAL-RSD for principal ideals, exactly — one inequality about negacirculant quadratic
forms, with no number theory left in the statement. Stress-tested:

| `h` | stable dispersions tested | **Θ violations** | worst ratio |
|---|---|---|---|
| 4 | 16,000 (spreads 0.2–1.4) | **0** | 1.0000 (approached at near-flat) |
| 8 | 2,100 (spreads 0.2–0.9) | **0** | 0.9998 |

## 4. The decisive negative: shell-by-shell domination is FALSE

The natural stronger form — `N_G(r) ≤ N_{ℤ^h}(r)` for all `r` (cumulative counts), which would
give 189-B by summation by parts — **fails massively: 1,884 violations at `h = 4`** (2 at `h = 8`)
among the same samples that never violate the theta inequality.

> ### Stable dispersions can beat the cube's point count at individual radii; they can never beat its heat. Any proof of 189-B must therefore be **global in `r`** — trade shells against each other — which is exactly why counting arguments (R173's union bounds, R168's cliques) stall below the binding weights while the theta statement stays true. The mechanism has a name now: the inequality lives in the *Gaussian pairing*, not in the counting measure.

This also retro-explains the campaign's history: every counting route was measured tight and then
dead (R173b, R185), while every theta measurement kept confirming the conjecture (R180, R182,
R188) — because the counting refinement is *false* and the theta statement is (apparently) true.

## 5. Where the proof should come from, given §4

Global-in-`r` tools that respect the negacirculant structure, in order of promise:

1. **Interpolate along `c^s` (`s ∈ [0,1]`)**: the log-path from the cube to `c` stays in the
   family (`∏c^s = 1`); 189-B ⟺ `φ(s) = Θ(G(c^s), t)` has `φ(s) ≤ φ(0)`. `φ` is smooth and the
   endpoint is the self-dual point; the derivative at `s = 0` vanishes by symmetry, so the
   statement is a *second-order* one near the cube — matching Coulangeon–Schürmann's Hessian
   method (R187), which is precisely a local version of this path argument. The global claim is
   that no `c` re-crosses.
2. **The self-duality constraint**: `Θ(c,t) = Θ(1/c,1/t)·(scaling)` pins the functional on the
   `ω ↦ 1/ω` orbit; the cube is the unique fixed point, and 188-A pins the wall. A proof could
   squeeze between the two fixed structures.
3. **The stability constraint used globally**: `λ₁(G) ≥ 1` is countably many linear-in-`c`
   constraints `Σ_k c_k·q_k(m) ≥ 1` (with `q_k(m) = (2/h)|m̂(k)|² ≥ 0`) — the stable region is an
   intersection of half-spaces in `c` **(convex in `c`, not in `log c`)**! And `Θ` is... each term
   `e^{−πtΣc_kq_k}` is log-convex *in `c`*. **A convex-duality formulation exists in the `c`
   (not `log c`) coordinates** — the R188 convexity failure was a coordinate artifact. This is
   the sharpest observation of the round and the immediate next thing to push: maximise a
   sum of log-convex functions of `c` over a *polytope-like* region ⟹ max at extreme points ⟹
   characterise the extreme points of `{c : ∏c ≥ 1?…}` — the `∏c_k = 1` surface is the
   non-convex piece; handle it by relaxing to `∏c ≥ 1` (only helps `Θ`? decreasing any `c_k`
   raises `Θ` — so the max on the relaxation is on `∏c = 1` — the relaxation is exact!).

## Fences

§1 is an identification of existing campaign identities, exact. §2 is proved as linear algebra
(the Gram computation) and verified isometrically at one prime, `h = 8`; the principal hypothesis
is essential — non-principal `𝔭` gives an orbit basis of a sublattice of index `m([𝔭])`, and the
prize's field has `h⁻ = 2^{63.18}`, so **extending 189-A/B to non-principal classes is required
before this touches the prize's field** (the corpus's non-principality gain, R170 §4, suggests
non-principal is *easier*, but that is not proved). §3's zero violations are 18,100 samples at
`h = 4, 8`, box-truncated thetas, `t = 1` only. §4's refutation is decisive as stated (measured
violations). §5.3's convexity-in-`c` observation is checked at the level of formulas, not yet
turned into a proof — the extreme-point analysis of the stable polytope section is the open step.
**No bound moved. The prize is not proved — but the given-field half is now one inequality about
negacirculant forms, its false refinement is identified, and the correct convex coordinates are
found.**
