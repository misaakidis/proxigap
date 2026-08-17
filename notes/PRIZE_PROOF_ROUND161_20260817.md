# THE PRIZE — ROUND 161: six elementary proof chains, end to end — each link marked, one naive chain killed by counterexample, two chains converging on rung 4, and one untried technology

**2026-08-17.** Brainstorm of complete proof architectures (not isolated lemmas): elementary,
fundamental, elegant. Format: the chain, link status, the weak link, evidence.

---

## Chain 1 — Halász with the certificate (downstairs, rung 4 first)

1. Rung quantization [proved, 152-A] → the answer is a lattice point.
2. Theorem A [proved] → classes = signed subset-sum fibers of `{αⁱ}` (the LO form, R160).
3. **The certificate as dispersion** [proved]: no relations of weight `< 16` ⟹ the `ℓ`-fold
   energies vanish for `ℓ ≤ 7` — *Halász-type inequalities consume exactly these*, so the
   arithmetic input is already in hand and perfect at the levels the inequality needs.
4. **[MISSING]** the sparse-regime Halász inequality: fixed-weight signed sums, `2^{188}`
   vectors in `2^{255}` space, conclusion `max fiber ≤ mean-scale · poly(n)` given vanishing
   low energies.
5. Conclusion: `N_m(𝔭) ≤ 2^{m/2+66}` (Open 140-A′) ⟹ **rung 4 closes unconditionally**
   [proved reduction, R140/141].

*Weak link:* step 4 — classical LO is dense-regime; ours is sparse. *Why plausible:* the slack
is 122 bits; poly losses are free; the energy inputs are not circular (certificate covers them).
**The most fundable chain in the programme.**

## Chain 2 — Frames and forbidden flatness (upstairs, rung 4 again)

1. 132-A [proved] → stability; shells exist above the certificate only.
2. Orbit-circulant [proved, exact] → shell configurations are frames with Gram spectrum = the
   modulus profile; multi-orbit shells measured near-tight.
3. Parseval + product formula [proved] → profile mean pinned, geometric mean floored.
4. **[MISSING a]** quantitative forbidden flatness: profile variance `≥ c·m²·(AM–GM gap)` —
   second-order log-concavity, elementary-shaped.
5. **[MISSING b]** the Welch/frame sum rule: `M` orbits at one shell force total variance
   `≥ M·(floor)`, capped by Parseval ⟹ `M ≤` explicit.
6. Conclusion: shell bounds through the window ⟹ the warm-nome theta ⟹ **140-A′ again**.

*Weak links:* two, both two-line-shaped and unwritten. **Chains 1 and 2 independently target
rung 4 — the convergence is itself evidence that `δ = 124/256` is provable with current
mathematics.**

## Chain 3 — Pure 2-adic descent (downstairs, all rungs)

1. Trivial bound closes at every level `≤ 128` [proved, R153].
2. Collision lemma [proved] → the fold is injective on any sub-list for most challenges.
3. Per-level coherence: `F_ℓ`-coherent mass at level `ℓ` bounded by the level-`ℓ` trivial bound
   [153-A proved at `ℓ = 1`; the deeper levels sum to `2^{126.7}` total].
4. **[MISSING]** the never-coherent residue: sets 2-adically generic at *every* scale — the
   chain terminates at statement (D) exactly. *Honest verdict:* this chain re-derives the final
   map; its value is organizational.

## Chain 4 — Symmetrization / equality propagation (the only sharp-constant architecture)

1. Split off boundary-degenerate words (poles, low rank): multi-pinned classes [conditional
   today, R140/141/159].
2. **[MISSING]** the symmetrization lemma *for the remainder*: an extremal word may be taken
   fold-even.
3. Even extremal ⟹ the problem descends the cover [proved recursion] with the involution
   pairing the non-even list elements.
4. Induction to the level-128 base [proved] ⟹ the sharp bound, with the crystal as the
   equality case.

**Killed in-round as naively stated:** at rung 1 the extremal word `x^{15}+x^8` is *not*
fold-even (its 715 beat every even word — even words provably have *empty* rung-1 lists:
`w = x^k` gives `w − c·∏(x−s)` vanishing exactly on `S`, agreement exactly `k`). So
symmetrization is **false at odd/boundary rungs** and can only hold *after* step 1 removes the
angular mechanism — which is exactly why the chain orders the steps as it does. *Why still
plausible at rung 3:* the boundary mechanism is provably spent by rung 3 (one-shot, R142), and
every measured rung-3 extremal structure is radial. **This is the only architecture that could
deliver the exact 2.85-bit constant** — sharp theorems are equality-case theorems.

## Chain 5 — Heat flow on the Arakelov group (upstairs, given field)

1. `ρ_σ` is a function on `Pic⁰` [proved framing]; **theta functions satisfy the heat
   equation** — `σ` is time, the torus fiber is space.
2. The heat flow smooths the torus directions [decay computed, R138]; the average over `Pic⁰`
   is proved (Hecke).
3. **[MISSING]** a parabolic Harnack/maximum principle *across the `h⁻` components* — the flow
   does not smooth the discrete class directions, and comparisons across classes are
   genus-theory (the Siegel–Weil door, already closed for averages).

*Honest verdict:* elegant, new framing (the maximum principle for theta on `Pic⁰`), same wall —
the discrete class sum. Kept because the *framing* may matter: Harnack-type inequalities for
class thetas is a well-posed question no one has asked.

## Chain 6 — The untried technology: footprint / slice-rank (downstairs)

The Croot–Lev–Pach / Ellenberg–Gijswijt revolution proves sharp exponential combinatorial bounds
by pure polynomial-degree counting — with constants that are *binomial tails* (Pascal again).
Nobody, in this corpus or (to my knowledge) the literature, has applied **footprint/Gröbner
bounds** to the interpolable-set counts: `N_j(w)` is the point count of an explicit variety
(R125's criterion), and the footprint bound (`#points ≤ #standard monomials`) is elementary,
characteristic-free, and sometimes sharp. The crystal's count being a central binomial — the
same shape as CLP constants — is suggestive. *Status:* untried; the first computation (the
footprint of the apolarity ideal at small `n` vs the true `N_j`) is a one-day experiment.
**The one genuinely new elementary tool this brainstorm surfaces.**

---

## Synthesis

- **Rung 4 (`124/256`)**: chains 1 and 2 converge on 140-A′ from opposite chiralities, both with
  only unwritten-but-elementary-shaped links. I assess it provable with current mathematics.
- **Rung 3 sharp (`125/256`)**: only chain 4 (equality/stability) can produce the exact
  constant; its precondition (retire the angular mechanism first) is met conditionally today.
- **Given field**: chain 5's framing plus cyclotomic-stable RSD (INTUITIONS §3) remain the
  routes; the class-discreteness wall is common to all.
- **Wildcard**: chain 6 — cheap to test, characteristic-free, Pascal-shaped constants.

## Fences

Chain statuses cite their rounds; the rung-1 counterexample to naive symmetrization is proved
in-line (the even-word emptiness computation is two lines and matches R148/R139 measurements);
chain 5's heat-equation claim is the classical theta property, its application unformalized;
chain 6 is a proposal with zero computation behind it. **No bound moved. The prize is not
proved.**
