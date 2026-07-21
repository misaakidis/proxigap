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

## 4. Block-free syndrome repulsion — CORRECTED after the conditional-null re-check
## (`sieber_richter_measurements.md` §8; this section's first version was ~16× units-inflated)

**⚠ CORRECTION (mine, units — the corpus's classic orbit-vs-subset conflation, caught by the
re-check before anything was built on it).** Collisions arrive in dilation multiplets of ~`n`
pairs; the Poissonizable unit is the ORBIT EVENT, not the pair. Re-analysis at event level:

- "Expected 92, saw 0" is really **expected 4.07 orbit events at `p=97`, saw 0**; across the
  band and `m ∈ {6,8}`: ~7.7–11.5 floor events, observed 0 → `P ≈ 5·10⁻⁴..2·10⁻²`. **Real, but
  2.5–3.5σ — not `e^{−92}`.**
- My "expected 18 at `p=257`, saw 0" was **0.70 expected events, `P(0) = 0.50` — no anomaly.**
- Collateral: every z=0 "outlier" in the corpus dissolves at event level (the `P = 1.2·10⁻¹⁸`
  row becomes `P = 0.085`; the w=2 `P = 6.8·10⁻²⁶` row becomes `P = 0.055`). Gas death at
  `p ≥ 257` happens exactly where the uniform floor drops below 1 event.
- What genuinely survives, two-sided: uniform is the FLOOR under any iid null (Σq² is minimized
  by uniform, so no marginal conditioning can explain a deficit), and the measured relative pair
  deficit `1 − obs/E_U` **grows** from 0.08% to 1.6% toward the death threshold, continuing into
  ~100% suppression of the O(4)-event floor at `n=16` — **mild genuine hyperuniformity**, plus a
  few-sigma sparse-regime suppression.

**Revised input to §5:** a collective argument can lean on percent-scale hyperuniformity that
strengthens as cells sparsify — not on strong repulsion. The uniform floor with orbit
quantization already explains gas death and every z=0 record; the truth sits just below that
floor. The missing `log n` will not come from a large measured surplus of structure; it must
come from the argument itself.

## 5. Standing strategy consequence

The height toolkit's role is now clear: it proves the SHAPE (phase-in-`p`, structure of forced
collisions, `m`- and `z`-uniformity for free) and caps out one `log n` short. The endgame
question for the programme is single and precise:

> **Find a collective (stratum-level) argument worth a factor `log n` in the exponent of `p`,
> or prove per-pair is all there is and the challenge needs a different fifth source.**

Everything else — constants, primitive resultants, rung bookkeeping — is now plumbing.
