# THE PRIZE — ROUND 187: the Coulangeon literature for 181-A — the design machinery runs the **cold** direction (which is *our* direction), dim-2 RSD verified as ground truth, and the full brainstorm: five routes to the prize, two of them new proof shapes

**2026-08-17.** Two tasks: map the Coulangeon ideal-lattice extremality literature against
Conjecture 181-A, and brainstorm the prize proof. Sources at the end; one new ground-truth
measurement (`experiments/prize_round187_dim2stable_20260817.py`).

## 1. The literature map, with the direction of every arrow

- **[Coulangeon 2006, *Spherical designs and zeta functions of lattices*]**: if every shell of `L`
  is a spherical **4-design**, `L` is a *strict local minimum* of the Epstein zeta `ζ(L,s)` for
  all `s > n/2`.
- **[Coulangeon–Schürmann 2012, *Energy minimization, periodic sets and spherical designs*,
  arXiv:1005.4373]** (+ their 2018 local-optimality sequel): 4-design shells ⟹ *local minimum of
  the Gaussian energy at every parameter* — local theta-minimality, all `t`.
- **[Shapira–Weiss, *Stable lattices and the diagonal group*, JEMS]**: diagonal orbits accumulate
  on the stable set; Minkowski's conjecture reduces to "`ℤⁿ` has maximal **covering radius** among
  stable lattices" — the same *`ℤⁿ`-is-worst-among-stable* template as RSD, for a different
  functional.
- **[RSD 2017, arXiv:1611.05979]** proves the `Θ(log n)` reverse Minkowski;
  **[Kominers, arXiv:2606.01347]** proves the sharp `Θ_L ≤ Θ_{ℤⁿ}` for **integral unimodular**
  lattices through rank 32. **Nothing found for ideal lattices of `ℚ(ζ_{2^k})` specifically** —
  R180 §4's question appears genuinely open.

**The key structural point:** the design machinery proves **minimality** — the *cold* direction.
For RSD-as-stated (bound an arbitrary stable lattice *above*) that is the wrong direction. **But
181-A does not need to bound an arbitrary lattice — it needs to bound *ours*, and ours it needs
to be *cold*.** The Coulangeon–Schürmann arrow points exactly where we want to go:

> If the shells of `𝔭̃` were 4-designs, `𝔭̃` would be a local theta-*minimum* at every `t` —
> locally the coldest lattice — and the campaign has already **measured the design defect**: single
> Galois orbits are not tight frames (the frame defect *is* the profile variance, R137/146), but
> multi-orbit shells sit at Welch ratios **1.010–1.024** at `h = 8`. The shells are
> *approximate* 2-designs with a 1–2 % defect.

So the usable form of the literature is: **a quantitative/approximate version of
Coulangeon–Schürmann** — "shells that are `ε`-near designs give theta-minimality up to
`f(ε)`" — spent against 181-A's factor-7.18 slack. That theorem does not exist yet, but it is a
perturbation of an existing proof (their argument is a Hessian computation; the defect enters
linearly), which is a very different prospect from proving RSD.

## 2. Ground truth: dim-2 RSD, verified, with the monotone picture visible

Stable 2D lattices (`λ₁² ≥ 1`, covolume 1) scanned at `t = 0.5, 1, 2`:
**the theta max is at `ℤ²` in every case**, and the hexagonal lattice — the *largest* `λ₁`, the
far corner of stability — is the **coldest** (`1.1596` vs `ℤ²`'s `1.1803` at `t=1`). The
R181 monotone picture (packing excess buys heat deficit), drawn in the one dimension where the
whole stable region is visible. `ℤ²` sits at the corner where the stability constraint is tight —
the "worst stable packer is hottest" corner — consistent with Shapira–Weiss's template.

## 3. Two new proof shapes (the brainstorm's core)

**(A) The log-unit convexity + Grayson–Stuhler induction, for IDEAL-RSD.** An ideal lattice is
`O_K` twisted by an Archimedean profile `u ∈ ℝ^{64}` — a point of the **log-unit torus** (the
corpus: primes Hecke-equidistribute on it). For fixed `t`,

`Θ(u) = Σ_{x∈𝔭} exp(−πt Σ_j e^{u_j}|x_j|²)`

~~is a sum of log-convex functions of `u`, hence log-convex on the torus coordinates~~
**[STRUCK — R188 §2: each term is log-CONCAVE in `u` (the exponent is minus a convex function),
the sum has no convexity either way, and measurement shows 262/400 midpoint violations. The
max-on-wall conclusion itself is CONFIRMED empirically; the working mechanism is R182's one-shell
dominance, not convexity.]** The maximum over the *stable*
region sits on the **boundary** (measured, R188), whose walls are where the **Grayson–Stuhler
filtration degenerates**. That sets up exactly the induction RSD's own proof uses: theta max
pushed to a stability wall; on the wall a canonical sublattice splits off; recurse in lower rank;
rank-1 base = `θ₃`. **For the ideal family the walls are `O_K`-submodules (132-A's argument), so
the recursion stays inside cyclotomic ideal lattices of smaller conductor — a closed induction.**
This is, I believe, the first *proof shape* the campaign has produced for the given-field
residual that is neither "cite RSD" nor "compute": convexity in the toral directions + descent
along the stability filtration.

**(B) The fold recursion on the split locus, for the downstairs half.** `P | X^n − 1` factors
uniquely as `P = P⁻·P⁺` with `P⁻ | X^{n/2}−1`, `P⁺ | X^{n/2}+1`, and the coefficient vector of
`P` is the **convolution** of those of `P⁻, P⁺`. So "how many divisors on a hyperplane"
(R172's incidence form of the prize) is a **max-fiber-of-a-convolution** problem between the two
half split-loci — recursively, down the fold tower. The crystal should be the fixed point of
this recursion. This puts the downstairs half in the same convolution/LO format as the upstairs
half, on the *same tower*, and it is testable at `n = 16` immediately: compute the recursion's
transfer inequality one level and check it reproduces 35.

## 4. The full brainstorm, ranked

1. **Quantitative Coulangeon–Schürmann** (§1): `ε`-design shells ⟹ near-minimal theta; input =
   the measured 1–2 % Welch defect; target = 181-A with 7.18 to spend. *New theorem needed, but
   perturbative.*
2. **Log-unit convexity + GS descent** (§3A): a closed induction for IDEAL-RSD. *Proof shape
   complete; the wall analysis is the work.*
3. **Split-locus fold recursion** (§3B): the downstairs incidence count as a convolution tower.
   *Testable this week at `n=16`.*
4. **Compute the actual instance.** The prize fixes one `(p, α)`. `λ₁(𝔭)`/min-`μ` is a
   dimension-128 lattice reduction (BKZ; flagged "newly practical" in the corpus). A verified
   `λ₁² ≥ 1.78·p^{1/64}`-type fact for the *instance* converts several almost-all statements into
   instance facts and feeds route 1–2's hypotheses. *Heavy but mechanical.*
5. **The LP certificates** (R182/184's program): Eberlein-positive dual witness for the rung-1
   max on the Johnson scheme; Gaussian dual witness for 181-A. *Rank 8 = E8 is the encouraging
   precedent; rank 128 has no precedent.*

Held in reserve (priced, not dead): R168's alignment/clique bound (rung 4's core); 174-A′ via the
split-locus formulation (route 3 is its engine).

## Fences

§1's literature statements are from the cited papers' abstracts/known statements — the 4-design
theorems are as published; "nothing found for `ℚ(ζ_{2^k})` ideal lattices" is a search outcome,
not a proof of absence. §2 is a grid scan (`51×71` points, `t ∈ {0.5,1,2}`), not a proof — dim-2
RSD may well be classically known; the value here is the visible monotone picture. §3A's
log-convexity is a two-line fact; the *induction* is a proposed shape, with the wall analysis
(what exactly happens to theta on a stability wall) entirely open. §3B's factorisation is CRT,
exact; the transfer inequality is unproven. §4's ranking is judgment. **No bound moved. The prize
is not proved.**

*Sources:* [Coulangeon–Schürmann, arXiv:1005.4373](https://arxiv.org/pdf/1005.4373) ·
[Coulangeon 2006 (Semantic Scholar)](https://www.semanticscholar.org/paper/9b1558fe139ec1500726f1c8548c4ae3d28d2157) ·
[Shapira–Weiss JEMS](http://www.math.tau.ac.il/~barakw/papers/SW_JEMS.pdf) ·
[RSD, A reverse Minkowski theorem](https://arxiv.org/pdf/1611.05979) ·
[Kominers, arXiv:2606.01347](https://arxiv.org/pdf/2606.01347) ·
[Regev, Some questions related to the reverse Minkowski theorem](https://ems.press/content/book-chapter-files/33319)
