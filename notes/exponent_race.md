# The exponent race: what stands between the §8 theorem candidate and the challenge

*2026-07-21, orchestrator. Companion to `heights_and_the_window.md` §8.3. Quantifies the residual
gap, kills the deployed-payoff hope precisely, and records one measured anomaly that bears on
where the missing factor must come from. [DERIV/computed] throughout; the §8 candidate itself is
still pending re-audit + kill-tests.*

---

## 1. No deployed cells are inside the theorem's phase [computed]

Threshold `log₂p > (4/γ)(1 + ½log₂n)` against the real fields (uniform `k ≤ n` form):

| field | `log₂p` | `γ = 0.207` | `γ = 0.125` | `γ = 1/16` |
|---|---|---|---|---|
| Goldilocks | 64 | `n ≤ 16` | `n ≤ 4` | none |
| BabyBear / KoalaBear | 31 | `n ≤ 2` | none | none |

The `k ≤ 2m` refinement does not rescue anything: for `k ≤ 2w + 2` collisions are already
impossible by Newton identities (elementary; consistent with measured accident sizes
`≥ 2(w+1)`), and for the first nontrivial `k` the threshold is already far above 64 bits at any
real `n`. **The §8 candidate has zero deployed payoff. It is an asymptotic phase theorem —
say so in every summary; do not let a "first past-Johnson" headline imply a deployed-parameter
result.** (This resolves §7(f)'s flagged hope negatively.)

## 2. The residual gap is exactly one factor of `log n` [computed]

Conjectured truth (random model + saturation; = the window's low-end boundary in the corpus):
gas dies at `log₂p > H(μ)/γ` — **constant in `n`** at fixed `(γ, μ)`. The §8 candidate needs
`(4/γ)(1 + ½log₂n)`. Ratio, verified numerically across `γ ∈ {0.207, 0.125, 1/17}` and
`n ∈ {2^17, 2^20, 2^32}`: exactly `2(1 + ½log₂n)/H ≈ log₂n`.

> **The entire remaining distance between the height mechanism and the challenge is one factor
> `log n` in the exponent of `p`.**

At the residue endpoint `γ ≍ 1/log n` the conjectured-truth threshold is `p > n^{H}` — poly —
and deployed `p ~ n^{2..4}` sits above it throughout the window (consistent with the challenge
being true as posed). The theorem needs quasipoly `p` there.

## 3. Why per-pair height arguments are stuck at this exponent [DERIV, tightness analysis]

The rung economy: each rung buys `⌈w_r/2⌉` zeros for `n_r·log₂√k` bits of height. Both sides
are individually tight:

- **Height side:** Parseval — `∏_j|f(ζ^j)|² ≤ (avg)^{n} = k^{n}`, i.e. `√k` per frequency is the
  true typical size of a ±1 `k`-sparse polynomial on `μ_n`; no slack.
- **Zero side:** a collision supplies exactly the window, `w_r/2` odd indices per rung; the
  recursion already spends every window index exactly once (index `j = 2^t·odd` at rung `t`).

So the per-pair exponent `(1/γ)·log k` is the mechanism's floor, and `k = Θ(n)` differences make
it `(1/γ)log n`. Two consequences:

1. **Primitive-frequency sharpening (Res(h, Φ_{n_r}) instead of Res(h, X^{n_r}−1)) saves only
   the additive `2/γ` term, not the exponent** — worth doing for the constant, recorded here so
   nobody spends a day rediscovering it.
2. **Reaching `H/γ` requires a collective argument** — union-bound-shaped over the whole
   stratum, not per-pair. A first-moment version ("how many pairs can have `p^w | (height-`
   `bounded integer package)`") gives `k^{n/2}/p^w`-type counts — same exponent again unless the
   packages of different pairs are correlated. The missing factor `log n` must come from
   treating the `2^{Θ(n)}` pairs *jointly* — exactly where the corpus's counting impossibilities
   (moments = the problem) live. The wall is now geographically precise: **per-pair heights stop
   at `(1/γ)log n`; joint counting is barred by the moment impossibilities; the challenge lives
   in between.**

## 4. A measured anomaly that bears on §3: block-free syndrome repulsion [flagged, needs check]

Sub-random rigidity in the new measurements (`sieber_richter_measurements.md`): at `n=16, w=3,
m=8, p=97`, the uniform-syndrome heuristic expects `≈ C(16,8)²/(2·97³) ≈ 92` accidental
same-fibre pairs; measured: **0** (all 423 pairs are char-0 condensate). At `n=32, w=3, z=0,
m=16, p=257`: expected block-free zero-fibre occupancy `≈ 18`; measured 0. The block-free sector
is not merely "as good as random" — it is **strongly sub-random** (matches the measured
sub-Poisson Fano 0.65–1.0). ⚠ Caveat: the uniformity heuristic ignores syndrome-map
non-uniformity; before leaning on this, re-derive the expected counts conditional on the actual
`p_1`-marginal. If repulsion survives that correction, it says the missing `log n` is real
structure (quasi-random spreading of block-free syndromes, "one level up" equidistribution) —
i.e. the truth is NOT the random model but better, and a collective argument has more to work
with than the union bound assumes. Candidate mechanism worth one thought-cycle: the condensate
absorbs coincidences — exact pairs occupy syndrome cells and the remaining map is conditioned
away from them.

## 5. Standing strategy consequence

The height toolkit's role is now clear: it proves the SHAPE (phase-in-`p`, structure of forced
collisions, `m`- and `z`-uniformity for free) and caps out one `log n` short. The endgame
question for the programme is single and precise:

> **Find a collective (stratum-level) argument worth a factor `log n` in the exponent of `p`,
> or prove per-pair is all there is and the challenge needs a different fifth source.**

Everything else — constants, primitive resultants, rung bookkeeping — is now plumbing.
