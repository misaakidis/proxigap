# Roton softening, crystallization, and the residue as "no incommensurate instability"

*2026-07-21. The roton picture: an excitation gap `Δ(q)` at finite wavevector `q_rot` softens to
zero under tuning, and at `Δ → 0` the system crystallizes (commensurate) or forms a stripe /
supersolid (incommensurate). Mapped onto our object this is exact, not decorative, and it
routes to a proof technique the reality-argument analysis (`REALITY_ARGUMENT.md`) did not reach:
the **convergent cluster/cumulant expansion**. Companion to `PHYSICS_REALITIES.md`,
`REALITY_ARGUMENT.md`, `THE_ROOT.md`.*

---

## 1. The identification: super-polynomial `Λ_max` IS crystallization

A large `Λ_max` means the fibre distribution `G(z)` develops a sharp peak at some syndrome
`z*` — mass concentrates at a single "wavevector". That is precisely a **density modulation /
Bragg peak**: the disordered ("liquid") phase has `G(z)` spread out (`Λ_max = poly`), the
ordered ("crystal") phase has `G(z)` peaked (`Λ_max` super-poly). By Feynman
`ω(q) = q²/(2 S(q))`, the gap softens exactly where the structure factor `S(q) = ` (our `G`'s
Fourier weight) diverges. So:

> **residue `Λ_max = poly` ⟺ the roton gap stays open ⟺ the arithmetic system stays in the
> disordered phase.**

And the transition point is one we already know exactly:

> **The KKH boundary `γ_c ≈ 1/log n` IS the roton-softening transition.** Below it (closer to
> capacity) the gap has softened and `Λ_max` is super-poly (KKH-refuted, the ordered phase);
> above it the gap is open (`Λ_max = poly`). Moreover the softening is **condensate-driven**:
> `Λ₀ = 2^{(1/2)(1/γ)}` (`lambda0_growth.md`) blows up as `γ → 0`, and that blow-up is the
> soft mode. The transition is at the `γ` where `Λ₀` crosses from poly to super-poly — exactly
> `γ_c ≈ c/log n`. **[DERIV; the `Λ₀` scaling is `[MEASURED, exact]`, flagged PROVISIONAL only
> for the KKH-functional identification, not for the scaling itself.]**

This is a genuine, precise correspondence: we have the order parameter (`G(z)` peak), the
control parameter (`γ`), the transition point (`γ_c`), and the driving mode (the condensate).

## 2. The dichotomy the roton picture forces: commensurate vs incommensurate

The roton minimum sits at a *specific* wavevector. In an arithmetic system the natural
wavevectors split by their relation to the `μ_n` lattice:

- **Commensurate modes** — syndromes `z*` that are torsion / coset-structured (locked to the
  `μ_n` lattice). These are exactly the condensate `Λ₀` fibres and the dilation-stabilised
  strata `D_d`.
- **Incommensurate modes** — generic `z*` not locked to the lattice; the "**stripe /
  supersolid**" channel the question names.

The two channels have completely different status in our corpus:

| channel | soft mode = | status |
|---|---|---|
| **commensurate** (torsion `z`) | condensate crystallization | **PROVED CONTROLLED.** Torsion-coset theorem: subtorus cosets in `V_{m,w}` have `dim H ≤ ⌊m/(w+1)⌋ − 1`, so carry `≤ n^{O(1)}` points; maximal cosets = condensate = `O(1)` at constant gap (`torsion_translate_components.md`). The commensurate channel cannot soften to super-poly. |
| **incommensurate** (generic `z`) | stripe / density wave | **OPEN.** "No stripe" = the gas stays generic = counting-generic. This is the residue. |

So the residue, in roton language, is: **no incommensurate (gas-driven) soft mode in the
window `(γ_c, 1/8)`** — no second transition after the condensate one.

**The `p = 7937` outlier is a bounded commensurate softening.** The Newton audit found `N_sp = 3`
(three clean `μ_n`-orbits, 161× the density null) at `p = 7937 ≈ 1.94 n²`, `n = 64`, `m = 6`.
This is mass concentrating at the commensurate fibre `z = 0` beyond the generic expectation —
a partial soft mode in the commensurate channel — but it stays `poly` (3 orbits), exactly as
the `dim H` theorem requires. It is the first *arithmetic* (non-density) soft mode observed,
and it is in the channel we have proved cannot run away. That is reassuring, and it also says
the commensurate channel is where arithmetic (as opposed to density) effects live.

## 3. Why physics expects no stripe — and the technique that could prove it

Incommensurate order (stripe, supersolid) is *harder* to form than commensurate order: it
requires **frustration** — competing interactions at incommensurate scales. A system with
short-range, unfrustrated effective interactions does not develop a stripe; its correlations
decay exponentially and no second transition occurs. We **measured** short-range (Poisson,
not log-correlated) gas correlations (`PHYSICS_REALITIES.md`). So the physics *expects* the
residue to be true, with no incommensurate instability. Expectation, not proof — but it names
the right technique.

**The rigorous statistical-mechanics tool for "no phase transition in a regime" is the
convergent cluster (cumulant) expansion** — Mayer / Glimm–Jaffe / **Kotecký–Preiss** /
Dobrushin. If the connected cumulants decay fast enough to satisfy the Kotecký–Preiss
criterion, the free energy is analytic across the window, correlations are exponentially
short-range, and **no crystallization (of either type) can occur** — which is `Λ_max = poly`.

This is the right shape for three reasons:

1. **We already started it.** The Wick/connected decomposition (`aed5b2d`, `WickLayer.lean`)
   *is* the cluster expansion: the connected 6-cumulant `κ₆` is the first non-trivial cluster
   term, and the recorded wall was precisely bounding `κ₆`. The roton framing says what that
   wall *means* — it is the question of whether the cluster expansion converges, i.e. whether
   the gas crystallizes.
2. **It is not the capped LP.** The Delsarte LP uses sum rules + Fourier positivity and caps at
   `γ ≳ 1/8`. Kotecký–Preiss is a *different* sufficient condition: a bound on the
   **exponentially-weighted sum of connected weights**, not on the max moment. It can be
   satisfiable where the direct moment bound (moment circularity, dead at `k ≈ 8–16`) is not,
   because it weights cumulants by cluster size rather than reading off the extreme moment.
3. **It is not killed by the parabola witness.** `REALITY_ARGUMENT.md` §3 showed the full
   parabola satisfies every sum rule yet has large max, killing consistency-only arguments.
   But the parabola's *cumulants* differ from `μ_n`'s — the cluster expansion uses the actual
   connected correlations, which are arithmetic input, not universal sum rules. So the
   parabola is not a counterexample to a cluster-expansion argument the way it is to a sum-rule
   one.

## 4. The honest caveat, and the concrete test

**Caveat.** For a genuinely random system the cluster expansion converges (that is *why*
random systems don't crystallize), so proving Kotecký–Preiss ultimately needs control of the
cumulants — which is counting-generic-adjacent. The bet is that KP's criterion, being an
exponentially-weighted sum over cluster sizes rather than a max, is provable from the low
cumulants we *can* control (`κ₂` exact, `κ₃` diagonal exact, the `κ₆` structure) plus the
measured short-range decay, in a regime where the direct moment bound provably is not. Whether
that bet pays is not resolvable by thought — it needs the actual cumulant scaling substituted
into the KP inequality.

**The test (concrete, bounded, decisive either way):**

1. From `WickLayer.lean` / the `κ₆` census, extract the scaling of the connected cumulants
   `κ_k` of the gas in `n`, `p`, and cluster size `k`, at fixed `γ` in the window.
2. Substitute into the Kotecký–Preiss convergence criterion
   `Σ_{clusters ∋ x} |κ(cluster)| e^{|cluster|} ≤ |cluster|`-type inequality (exact form to be
   pinned down for this activity).
3. **If KP is satisfied:** the cluster expansion converges, correlations are exponentially
   short-range, `Λ_max = poly` — the residue closes, by a route immune to the parabola witness
   and distinct from the LP.
4. **If KP fails at some cluster order `k*`:** that order localizes the potential stripe
   instability — the sharpest possible statement of *where* the danger is, and the natural next
   target. A clean failure is as informative as a success.

This is the one physics-native route with a pulse after `REALITY_ARGUMENT.md`, and unlike the
integrability tension there (which first needs the sector-matching sanity check) it can be
attacked directly with machinery already in the corpus.

## 5. Bottom line

- Super-poly `Λ_max` = crystallization; the residue = the gap stays open = disordered phase.
- The KKH boundary `γ_c ≈ 1/log n` is the softening transition, condensate-driven, with exact
  scaling `Λ₀ = 2^{(1/2)/γ}`.
- Soft modes split commensurate (proved controlled by the `dim H` theorem; `p = 7937` is a
  bounded example) vs incommensurate (the open residue = "no stripe").
- The technique this points to is the **convergent cluster/cumulant expansion**
  (Kotecký–Preiss), which is not the capped LP and not killed by the parabola witness, and
  whose first cluster term `κ₆` is exactly the wall the corpus already hit.
- Concrete decisive test: plug the measured cumulant scaling into the KP criterion.
