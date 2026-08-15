# BRAINSTORM — problems in science with the same band
**2026-08-16.** An earlier round asked this when the band was only "static → uncertainty →
explosion". After R83–R87 the band has a **six-feature signature**, so the search can be run
properly: match the signature, not the silhouette.

---

## 0. The signature, as it now stands

| # | feature | our instance |
|---|---|---|
| **S1** | provable control below a **second-moment/convexity** threshold | Johnson `1−√ρ = 0.2929`; R86 §2 derives it from Jensen on `Σ_x C(d_x,K)` |
| **S2** | provable failure above, driven by **structured, not random,** configurations | KKH at `0.4921875`, built from `μ_m`-cosets |
| **S3** | **annealed ≠ quenched by an exponential amount** inside the band | `2^{−1040561}` vs `≥2^{−20}` at the attack radius — a million bits |
| **S4** | the true answer is set by a **discrete/commensurate** family, and the counting optimum is *unreachable* | R87 §4: `w = 4113` is odd, so no coset resolution hits it |
| **S5** | the extremiser is a **crystal**, and "is the crystal optimal?" *is* the open problem | R87 Thm 87.1's upper half |
| **S6** | a **Diophantine / short-vector** criterion decides whether non-crystal solutions exist | R85: nonzero ternary vectors of a rank-128 lattice, det `p` |

A problem is a real match only if it has **S3 and S5** — those are what make the band a band
rather than a mere unsolved interval.

## 1. Random CSP satisfiability thresholds — the closest match

**The band.** For random `k`-SAT: solvable in polynomial time below `≈ 2^k ln k / k` clauses per
variable, unsatisfiable above `2^k ln 2 − (1+ln2)/2` (Ding–Sly–Sun), and the interval between —
**exponentially wide in `k`** — is where instances are satisfiable but no algorithm finds a
solution.

**Signature.** S1 ✓ (second moment gives the lower bound), S2 ✓ (the obstruction is *clustering*
— solutions freeze into exponentially many well-separated clusters), **S3 ✓✓** (the plain first
moment overshoots the threshold, and the plain second moment *fails* because the variance is
dominated by correlated pairs), S5 ✓ (the dominant structures are the frozen clusters), S6 ✗.

> **What transfers — and it is the one importable technique not blocked by P-M1.** The repair for
> the failing second moment was the **weighted second moment / small-subgraph conditioning**:
> reweight the count so the known dominant structure stops dominating the variance, with the
> cavity prediction supplying the weight. Our situation is the same shape and **we are further
> along than they were**: P-M1's route (i) asks for "witness constraints dependent in a helpful
> direction", the dependency *is* the crystal, and **R87 Theorem 87.1 gives the crystal's
> contribution in closed form, `C(n/d₀, s/d₀)`**. So the conditioning step is already computed;
> what is missing is the second moment of the *non-crystal remainder*.

## 2. Sphere packing in general dimension — the cautionary match

**The band.** Density between Minkowski–Hlawka `2^{−n}` and Kabatiansky–Levenshtein
`2^{−0.599n}`, open in every dimension except `1,2,3,8,24`.

**Signature.** S1 ✓ (the upper bound is Delsarte **LP** — a convex relaxation, exactly the role
R59's R-T assigns to the metric SDP, which returns Johnson), S2 ✓, S3 ✓ (the lower bound is a
random/greedy construction and is believed far from tight), S5 ✓, S6 ✓ (in dims 8/24 the answer is
a lattice and the proof is a **tight LP certificate**, Viazovska's modular forms).

> **The transfer is a warning, and it is the sharpest datum in this note.** In dimensions **10, 11
> and 13 the best known packings are NOT lattices.** So "the crystal is optimal" is a claim that
> is *known to fail* in some instances of the closest available analogue. **R87's upper half must
> not be treated as morally obvious** — the honest prior is that crystal-optimality is
> dimension-dependent and needs its own proof, and that the sporadic non-lattice optima appear
> exactly in *middling* dimensions, which is where `s_res = 256` sits relative to `n = 2^20`.

Second transfer, positive: Viazovska's certificates exist only where the symmetry group is
enormous (`E8`, Leech). Our `μ_n` with its full rotation action is that kind of object — and R59's
R-T says the *metric* relaxation is not tight. **The gap between "LP not tight" (general `n`) and
"LP exactly tight" (8, 24) is a symmetry gap, so the place to look is a non-metric,
symmetry-adapted certificate.**

## 3. The crystallization conjecture — the same open half, verbatim

**The band.** Prove that the minimiser of a pairwise interaction energy is a lattice. Proved in
1D; proved in 2D for specific potentials (Theil, triangular lattice); **essentially open in 3D**.

**Signature.** S5 ✓✓ — this *is* R87's open half stated in physics. S3 ✓ (the amorphous/glassy
competitor is entropically vast).

> **Transfer.** The successful 2D proofs are **local**: bond-counting and an Euler-characteristic
> argument, not a global count. That is a genuine hint — our failures are all global counts, and
> P-M1 says global counting cannot work. **A local certificate on the fold tree** (each level's
> ternary criterion, chained) is the analogous shape, and it is what R87's recursion already is.

## 4. KAM, small divisors, and Arnold diffusion — the arithmetic match

**The band.** Below a perturbation threshold, invariant tori with **Diophantine** frequencies
provably survive; above the Chirikov resonance-overlap criterion, chaos; between is the open band.
The last torus to break is the most irrational one (golden ratio).

**Signature.** S6 ✓✓ — the mechanism is *exactly* an arithmetic condition controlling whether a
perturbation series converges. S4 ✓ (commensurate = resonant = destroyed; incommensurate =
survives). S3 ✗.

> **Transfer — the shape of statement to aim for.** KAM does not prove "no resonance"; it proves
> **"almost every frequency is Diophantine, with an explicit measure bound", and then handles the
> Diophantine ones.** Our analogue is not "no prime is exceptional" (R85 §D's certificate needs
> `p > 2^{448}` and the prize gives `2^{255}`) but **"the exceptional primes have density `≤ …`,
> and for non-exceptional `p` the crystal is the max"**. That is a *weaker and probably provable*
> statement of exactly the right shape, and the prize fixes a single `p`, so it would have to be
> paired with a certificate for that `p` — which is precisely the lattice computation R85 §D
> isolated. Note our `μ_n` is the **maximally commensurate** case, the opposite of the golden
> torus: our crystal is the resonance, and it survives rather than breaking.

## 5. Cramér's model and Maier's theorem — the annealed failure, in number theory

**The band.** Cramér's random model predicts the count of primes in short intervals. **Maier
(1985) proved the prediction is wrong** for intervals of length `(log x)^λ`, `λ > 1`.

**Signature.** S3 ✓✓ — a probabilistic (annealed) model provably failing against the truth. **S4
✓✓ — and the mechanism is the same one R87 just found**: Maier's matrix method works because the
interval length is **commensurate with the primorial**, so small-prime divisibility biases the
count. Our attack radii are quantized because `d₀ ∣ s`; Maier's excess appears because the
interval is arithmetically aligned with `∏p`.

> **Transfer.** Maier's is the cleanest precedent for "**the counting model is not merely loose,
> it is structurally wrong, and the reason is divisibility**". It also carries a caution: after 40
> years the *correct* model for primes in short intervals is still open. Matching Maier means
> matching a problem that has not been solved.

## 6. Lattice cryptography — a match by identity, not analogy

R85 turned the frontier into: *does a rank-128 lattice of determinant `p` contain a nonzero
ternary vector?* That is an SVP-flavoured question, and the band between what LLL/BKZ certifies
and what the Gaussian heuristic predicts is the same band.

> **Transfer.** Two concrete tools. (i) **The Gaussian heuristic vs `ℓ_∞`**: `λ₂ ≈ 10.9` against
> `‖ternary‖₂ ≤ 11.3` is *marginal*, which is exactly why the `ℓ₂` reading misleads and the
> ternary first moment `3^{128}/p = 2^{−52}` is the right count (recorded in the packing
> brainstorm). (ii) **Worst-case/average-case reductions**: the cryptographic idiom is to show a
> property holding for *all* lattices follows from it holding on average. If an analogue applied,
> "almost every `p` is non-exceptional" would upgrade to a statement about the prize's `p`.

## 7. Weaker or already-spent matches, recorded so they are not re-run

| analogue | status |
|---|---|
| spin glasses, REM/GREM, quenched vs annealed | **spent** — R60; `DISORDER.IS.BOUNDARY.NOT.COUPLINGS` |
| quasicrystals, cut-and-project | **spent** — R34: sporadics are stealthy hyperuniform glasses, not quasicrystals |
| chaos, logistic map, strange attractors | **spent and negative** — R79/R82: `z′ = z²`, no parameter, no cascade |
| crystallography, Wilson statistics, Rietveld | **spent** — R42/R44 |
| turbulence inertial range, intermittency | **shape only** — matches S1/S2 silhouette, fails S4/S5/S6 |
| percolation critical window | **shape only** — no crystal, no arithmetic |
| BBP / random matrix transitions | **not a band** — a sharp threshold |

## 8. What this says to do next, ranked

1. **The conditioned second moment** (§1). P-M1's route (i), with the conditioning already
   computed by R87. Compute the second moment of the *non-crystal* configuration count.
2. **A density statement for exceptional primes** (§4), in KAM's shape: not "none exist" but
   "they have density `≤ …`" — paired with a certificate for the prize's specific `p`.
3. **Take crystal-optimality as unproven, not obvious** (§2). Dimensions 10/11/13 say the crystal
   can lose. Look for the smallest `(n,q,p)` where the max class is **not** the crystal; R87 found
   none in 31 divisible rows, so widen the search rather than bank the law.
4. **A symmetry-adapted, non-metric certificate** (§2). R-T killed the metric relaxation; Viazovska
   succeeded only with a non-metric, symmetry-built one.
5. **Interpolate smooth ↔ random domain.** [GG25] Thm 4.15 gives MCA to capacity for *random*
   domains and [ABF26] §7.6 names derandomisation as open. Guerra-style interpolation needs a
   monotone parameter between two endpoints, one of which is already solved — **that endpoint
   exists here**, which is unusual and worth exploiting.

**Fences.** These are analogies chosen by signature match, and §§1–6 each name what fails as well
as what matches. The only *importable* items are §1's weighted second moment, §4's statement
shape, and §6's tools; §2's contribution is a **caution against** an assumption R87 leans on.
Nothing here is evidence about the prize's answer. **The prize is not proved.**
