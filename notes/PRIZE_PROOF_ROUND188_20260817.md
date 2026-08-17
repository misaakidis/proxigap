# THE PRIZE — ROUND 188: the guessed proofs, backtracked — max-on-wall **confirmed**, my log-convexity mechanism **refuted by measurement**, and the backtrack yields **Theorem 188-A**: on the stable wall, a twisted cyclotomic ideal lattice *is* the cube

**2026-08-17.** Asked to guess the elegant elementary proofs and backtrack the most promising
directions. Both halves guessed in full below, every hole marked; the most load-bearing hole was
tested immediately (`experiments/prize_round188_walltest_20260817.py`), and the test both broke
one step and proved another.

## 1. Guessed Proof U (given field) — "orbit-domination wall descent"

> **Step 1.** The minimal vectors of `𝔭̃` form one free Galois orbit of size `2h` — same kissing
> number as `ℤ^h`, larger radius (R182, measured). **[H0: single-orbit minima — measured, unproved]**
> **Step 2.** The first orbit dominates the twisted theta on the stable slice:
> `Θ(u) ≈ 1 + 2h·e^{−πtλ₁²(u)}(1+η)`. **[H2: the domination constant — open]**
> **Step 3.** Hence the theta max over stable twists sits on the wall `λ₁ = 1`. **[H1 — tested §2]**
> **Step 4.** On the wall, the lattice **is `ℤ^h`** (Theorem 188-A, §3 — **proved this round**), so
> the maximum is `Θ_{ℤ^h}` and IDEAL-RSD follows for the family swept by the twists.
> **Step 5.** Bookkeeping: any per-step loss must fit in the 2.85-bit margin (factor 7.18).

## 2. The backtrack test — one step confirmed, one mechanism killed

At `h = 8`, `p = 10177`, 80,000 lattice vectors, twists `u` on the log-unit directions
(`Σu = 0`), grid over the stable slice `λ̃₁²(u) ≥ 1`, `t = 1`:

| | result |
|---|---|
| **(i) max-on-wall** | **CONFIRMED**: argmax at `λ̃₁² = 1.0021`; the top five all hug the wall; wall mean `Θ = 1.797` vs interior (`λ̃₁² > 1.4`) mean `1.556`; the *coldest* point is deep interior |
| **(ii) log-convexity of `Θ(u)`** | **REFUTED**: 262/400 midpoint violations |
| (iii) balanced point | `u = 0` is *not* the max (`1.792` vs `1.937`) — the wall beats balance |

**The correction:** R187 §3A claimed `Θ(u)` is a sum of log-convex functions of `u`. Wrong — each
term is `exp(−πt·Σₖe^{uₖ}cₖ)`, and `Σe^{uₖ}cₖ` is convex, so each term is **log-concave**; the sum
has no convexity either way, and the measurement confirms none. *(R187 amended in place.)* The
max-on-wall conclusion survives with a different, better mechanism: **R182's one-shell dominance**
— the theta is governed by the first orbit, whose radius is `λ₁`, so max ⟺ `λ₁` minimal ⟺ the
wall. That is Step 2's role, and it is the only analytic hole left in Proof U.

## 3. Theorem 188-A (proved, elementary) — the wall is the cube

> **Let `L` be a (log-unit-twisted) cyclotomic ideal lattice of covolume 1 — an `O_K`-module with
> multiplication-by-`ζ` an isometry — with `λ₁(L) = 1`. Then `L ≅ ℤ^h`.**

*Proof.* Let `v` attain `λ₁ = 1`. Multiplication by `ζ` multiplies every embedding value by a
phase, so it is an isometry of **every** twisted metric; hence all `ζ^j v` have length 1. Since
`v ≠ 0`, all its embeddings are nonzero, so `{ζ^j v : j < h}` are ℝ-independent; let `Λ` be the
lattice they generate. Hadamard: `det Λ ≤ ∏‖ζ^j v‖ = 1`. But `Λ ⊆ L` (an `O_K`-module), so
`det Λ = [L:Λ]·det L ≥ 1`. Hence `det Λ = 1`, `Λ = L`, and Hadamard's equality case makes
`{ζ^j v}` an **orthonormal basis**. ∎

Three lines, using only: `O_K`-module, `ζ`-isometry, covolume 1, `λ₁ = 1`. Consequences:

- **The stable wall of the ideal-lattice family is a single point — the cube.** The wall-descent
  proof needs no induction at all: Steps 3+4 alone give IDEAL-RSD *for the twist family*, and the
  only remaining analytic content is Step 2.
- **Strictness for free:** a genuine prime ideal `𝔭̃` is never `≅ ℤ^h`, so `λ₁(𝔭̃) > 1`
  **strictly** — the campaign's first ε-free strict-stability statement (no quantitative gap yet;
  the measured gap is `e^γ`).
- It sharpens R181: within the family, the stability floor is attained *only* at the extremal
  itself — exactly the rigidity a sharp maximum principle needs.

## 4. Guessed Proof D (all words) — "the fold-dichotomy induction"

> **Step 1.** The rung-`a` count is a hyperplane-incidence count on the split locus
> `{P : P | Xⁿ−1}` (R172). By CRT, `P = P⁻·P⁺` along `Xⁿ−1 = (X^{n/2}−1)(X^{n/2}+1)`, and
> coefficients **convolve** (R187 B).
> **Step 2 (dichotomy — R150's β-sweep/β-freeze, reborn).** One linear constraint at level `v`
> either (a) becomes **vacuous downstairs** — the pullback branch, which *is* the crystal
> (`(X−y₀)Q(X²)`, criterion spent on the marked point) — or (b) **survives folding** as a
> constraint at level `v−1`. **[H3: the transfer inequality — open, testable at `n = 16`]**
> **Step 3.** Branch (a) contributes the unconstrained level-`(v−1)` count = `C(n/2−1, m)`
> (Sperner's layer, R183); branch (b) recurses and is smaller. The maximum is the pullback branch,
> once — the crystal, and nothing else within one loop. **[H4: uniqueness/one-loop — this is
> 174-A′; the recursion is its engine]**
> Base case: `n = 2`, trivial.

The elegant final form, if it closes: *a linear section of the split locus is maximised by
spending the section on one fold level, and the levels are inequivalent — the top level pays
least.* The measured `1+n` crystals (R174) are branch (a) executed in the `1+n` different curve
coordinates (R186), so the induction must be run **per involution** — the quantifier R186 exposed.

## 5. The backtrack queue, re-ranked after this round

1. **H2 — shell domination on the stable slice** (`Θ ≤ 1 + 2h·e^{−πtλ₁²}(1+η)` with explicit `η`):
   now the *only* analytic hole in Proof U. Next test: measure `η(u)` across the stable slice at
   `h = 8, 16` — if `η` stays `< 6`, Steps 2–4 close IDEAL-RSD *numerically-modulo-H0* with the
   7.18 slack.
2. **H0 — single-orbit minima**: prove or refute that the minimal vectors of `𝔭̃` form one orbit
   (measured at `h = 8, 16`; a proof attempt should route through 188-A's rigidity).
3. **H3 — the transfer inequality at `n = 16`**: one exact computation decides whether the
   fold-dichotomy induction has the claimed shape.
4. **Instance computation** (BKZ-128) — unchanged from R187.

## Fences

§2's test is one prime, `h = 8`, a `13³` twist grid, `t = 1`, box `[−6,6]^8` (truncation safe at
these scales); "max-on-wall" is confirmed *on this grid* only. The log-convexity refutation is
definitive (measured violations + the sign error identified). §3's Theorem 188-A is **proved**;
its "wall = cube" reading applies to the twist family of one ideal, which is the family Proof U
sweeps — it does *not* by itself bound `Θ(𝔭̃)` anywhere off the wall. §4 is a guessed proof with
its two holes named; nothing in it is established beyond the cited rounds. **No bound moved. The
prize is not proved — but Proof U now has exactly one analytic hole, and its endpoint is a
theorem.**
