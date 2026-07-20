# Brainstorm: new directions at the Layer-2 frontier (post-report)

*2026-07-20, follow-on to `layer2_agent_report_2026-07-20.md`. Eight directions, ranked by
(impact × tractability). None re-runs a row of the handoff's "routes tried" table. Every claim
tagged; the flagship (A) is [DERIV] and must survive adversarial verification before any bank.
Numerics: `experiments/layer2_report_census.py` + session FFT test at `p=65537, n=256` (exactly
critical, Fermat).*

Throughout: `W(η,ν) = Σ_{r∈μ_n} e_p(ηr² + νr)`, `n = s ≍ √p`.

---

## A. [FLAGSHIP, DERIV] The bad-frequency census may close the conditioned-R_k lemma for all κ ≳ log p — unconditionally

**Mechanism.** The tower route (`conditioned_Rk_route.md` §3) needs `max_{(η,ν)≠0}|W| ≤ θn`,
`θ<1` fixed — believed open. But the max is **not needed**. For every fixed `η` (η=0 included):

    Σ_ν |W(η,ν)|⁴ = p·T₂^η,   T₂^η := Σ_{r₁+r₂=r₃+r₄, r_i∈μ_n} e_p(η(r₁²+r₂²−r₃²−r₄²)),
    |T₂^η| ≤ E(μ_n) ≤ 2n² + O(n^{49/20})     [MRSS, unconditional]

    ⟹  #{ν : |W(η,ν)| ≥ θn} ≤ p·E(μ_n)/(θn)⁴ = (2+o(1))/θ⁴ · (p/n²) = O(1)  per η-row.

In the verified §7 expansion of `E[R_k]` over the constrained family, each term is a product of
`~2κ` factors `W(η, jξ)` at frequencies that are **small multiples of one shared ξ on one shared
η-row** (`ν = (m−2l)ξ`, `|m−2l| ≤ 2k`). The bad set per row has `≤ 2/θ⁴ = O(1)` elements, so at
most `O(1)` factors of any term are bad (bounded trivially by `n`); the `≥ 2κ − O(1)` good
factors each contribute `θn`; the `j=0` factors are pure Gauss periods with `θ = O(p^{−1/16})`
(report §3c). Every off-annealed term is then `≤ n^{2κ}·θ^{2κ−2/θ⁴}`, and summing over all `p²`
frequency pairs costs `p²`; the annealed main term wins as soon as

    2κ·log(1/θ) > 3·log p,   i.e.   κ ≥ C·log p    (θ = 1/2, C ≈ 4.4 suffices).

The same mechanism lower-bounds `|Sol|` (denominator) and handles the free average. **If the
bookkeeping holds, the parameter-uniform conditioned additive-energy lemma — handoff lead (2) —
is a THEOREM for all κ ≥ C log p, hence at every tower rung, with no new exponential-sum input.**
It sidesteps the tier-2 `H²_c` failure entirely: no ℓ² assembly, no FKM, no per-field criterion —
Goldilocks included.

**Why this evades the wall:** the wall is pointwise (`max|W|`); the census replaces "max ≤ θn"
by "≤ O(1) exceptions per row", which is a *moment* statement — and the needed moment
(`T₂^η ≤ E`) is the one energy that is unconditionally known at `√p` (MRSS). Round 12 and §9
failed on ℓ²-cross-correlations of *products*; here products are bounded factor-by-factor.

**Measured** (p=65537, n=256=√p exactly): `max_ν|W(η,ν)|/n ≤ 0.25` for all η≠0 tested;
`#bad(θ=0.35) = 0` on every η≠0 row; `T₂^η ≈ 2n²` (twisted energy collapses to the diagonal)
vs `E(μ_n) = 4.11n²`; orbit invariance `2.5e−15`.

**Must survive before banking:** (1) re-derive §7's expansion and check the frequency pattern
claim (`ν` always a `≤2k`-multiple of a shared `ξ`; no hidden terms with independent
frequencies); (2) the `L(η,ξ,m)` binomial mixing (center terms `W(η,0)` are the pure sector ✓);
(3) `|Sol|` lower bound via the same census; (4) exact small-`n` numeric test of the final
inequality `E[R_k] ≤ (1+o(1))·annealed` at `n=32, 64` with `k ≈ log p`; (5) confirm what the
tower actually consumes: this gives per-rung `δ_N` at `κ ≥ C log p` — check
`fold_moment_recursion.md` that no rung needs `κ < C log p`. **Consequence if it survives:**
the program frontier compresses to bounded-κ — i.e. exactly the κ=3 conic face `R_3 ≤ Cs³`,
where FJLS is vacuous. It does NOT touch the prize face directly.

## B. The u-line reduction: the mixed sector is `d` one-parameter families over quadratic images of μ_n

Twisted-dilation orbits (report §3c) have invariant `u = ν²/η` and coset invariant
`c = ν/η mod μ_n`: every mixed sum equals

    𝒲_c(u) = Σ_{r∈μ_n} e_p(u·(r² + c̃r)) = e_p(−uc̃²/4)·Σ_{y∈μ_n+c̃/2} e_p(uy²),

a **linear Weyl sum over the quadratic image `B_c = {r²+c̃r}` = squares of the shifted subgroup
`μ_n + c̃/2`**. Two well-posed new sub-lemmas, both adjacent to active literature:

- **(B1) Energy of the quadratic image:** `E⁺(B_c) ≪ n^{5/2−δ}` uniformly in `c`. Since
  `y²−y'² = (y−y')(y+y')`, `E⁺(B_c)` is a multiplicative-energy count on the difference/sum
  grid of a shifted subgroup — Rudnev point–plane / Stevens–de Zeeuw + subgroup sum-product
  territory (Shkredov–Zhelezov shifted-subgroup papers). Any `δ>0` makes the bad-`u` census of
  direction A sharper (`#bad u ≤ p^{1−...}`) and is a publishable lemma on its own.
- **(B2) Structure of near-extremal `u`:** if `|𝒲_c(u)| ≥ θn` then `u·B_c` has a large Fourier
  coefficient ⟹ Chang/Bogolyubov localization of `u`; combined with (B1), a route to killing
  the last `O(1)` bad frequencies and upgrading A's census to the full pointwise `θ<1` — i.e.
  missing input (II) itself.

**Per-prime certificates (practical track):** `𝒲_c(·)` over all `u` is ONE length-`p` FFT.
For a concrete prize field, the bad-frequency sets of the specific rows entering the `R_k`
expansion are exactly enumerable (minutes per row at `p ≈ 2^31`). A certified tower lemma for
BabyBear-class fields — theorem + finite computation — may be acceptable for the prize's
concrete-code face.

## C. Downward s-descent anchored at B2_weak (new base camp, reversed ladder)

New small theorem available immediately: **B2_weak ⟹ pointwise sub-trivial `P`-bounds in the
dense regime**: for `s ≥ p^{3/4+ε}`, `Σ_{t,u}|P(t,u)|^6 = p²R_3 ≤ Cp²s³` gives
`#{(t,u): |P| ≥ θs} ≤ Cp²/(θ^6 s³) < 1` — the max bound holds *for free* above `p^{3/4}`.
The critical point `s = √p` sits between TWO proved regimes (MM sparse below, B2_weak dense
above), and excess is monotone under subgroup restriction (`E_{s/2} ≤ E_s`, inclusion — trivial
but previously unstated). The ladder down from `s₀ = 2`-part of `p−1` (often `≥ p^{3/4}` for
FFT primes) to `√p` needs the per-rung refinement

    excess(μ_{s/2}) ≤ (1+ε_r)·(1/8)·excess(μ_s),   Σ_r ε_r = O(1),

i.e. excess solutions equidistribute among the 8 sign-classes of the index-2 quotient to
relative accuracy `1/log p` per rung — a *quantified* form of the [2]-descent/δ_N ask, now with
a proved base case and only `~¼log₂p` rungs. Naive coset-splitting loses factor 2/rung (shown);
the target is recovering that factor with `(1+1/log p)` precision. Not solved here — but this is
a genuinely different induction axis (s-direction, downward, anchored) than the corpus's
w-direction fold tower, and A's mechanism plausibly supplies the rung lemma in the range where
`κ ≥ log p` arities are available.

## D. FFK on 𝔾_a² — the one packaged framework not yet swept

The positivity face lives on the plane: `R_3 = Σ_{(t,u)}|μ̂(t,u)|^6` for the measure `μ` = image
of `μ_s` on the parabola `(a,a²)`. Forey–Fresán–Kowalski (arXiv:2109.11961) + Sawin quantitative
sheaf theory handle equidistribution of Fourier transforms over `𝔾_a^2` (dim ≥ 2 is exactly
their new regime) — the sweeps checked only the 𝔾_m/Mellin side (Katz C&E, FKM). Expected
outcome: the Tannakian group of a support-`√p` measure grows with `p` and the effective Weyl
bound reproduces the triangle — but this should be *checked against their actual error terms*,
because their Betti-bound bookkeeping (Sawin) is finer than the generic `dim(Λ)·√p` heuristic.
One targeted lit pass; cheap; would either open a packaged route or close the last framework gap
in the [NOT FOUND] certificate.

## E. Self-duality remark (structural, free): the wall is the Fourier fixed point

Twist basis (`d` classes) and coset basis (`s`-subgroup) are Fourier-dual
(`layer2_route_D_audit.md`), and `s·d = p−1`: the map `s ↔ d` exchanges the two proved regimes
(B2_weak `d ≤ p^{1/4}` ↔ MM `s ≪ √p` — check exact ranges) and **fixes the critical point
`s = d = √p`**. Worth stating as a lemma if the exchange can be made exact (a functional
equation for `R_3(μ_s)` vs the twist-averaged moment at parameter `d`): it would prove the wall
can only be crossed by a method symmetric under `s↔d` — a useful filter on future routes (both
A and B are `s↔d`-asymmetric in a suggestive way: they work on the coset side where the energy
input E(μ_n) lives).

## F. Rational-phase subgroup sums for the admissible frame potential (secondary)

Report §4: `|k(t,t')| ≪ d√(ps)` uniformly would settle the admissible-FP face at constant
level. The phase is a fixed Möbius-type rational function evaluated on `μ_s` — check Bourgain
"Mordell-type" and Ostafe–Shparlinski rational-function sums over subgroups (thresholds
`|H| ≥ p^{1/4+ε}` exist for some phase classes). Secondary because FP alone provably cannot
reach the first-moment target (report §3b) — value is the face-correction bank, not the core.

## G. Averaging over p (virgin, currently lossy)

`excess(p) = #{α ∈ S_n : 𝔭_p | N(α)}` (deltaN_finiteness face). An almost-all-`p ≡ 1 (mod n)`
theorem via divisor-counting loses `n^{3.4}` on the crude union bound (each α has `≤ n·C/log p`
admissible prime divisors, but `|S_n| ~ n^5` realized pairs). Needs the multiplicity structure
of *realized* α's (measured: excess ~ `72n·n^{0.6}`) — i.e. exactly the class sublinearity of
`targetE_excess_classes.md` — as input rather than output. Parked unless a multiplicity lemma
appears; recorded because averaging over `p` appears in no routes-tried row.

## H. What NOT to open (checked and closed this session)

- Petersson/Kuznetsov-style exact spectral identity for the twist family: collapses to the
  Fourier-dual circularity (the `κ_δ = dΣ_m ω^{mδ}|P_m|²` identity IS the baby version; the
  6th-moment analogue is the problem itself).
- Growing-rank Sato–Tate for the pushforward `⊕_j 𝓕_j` (rank `2d`): reducible; its joint
  decomposition is Layer 2 verbatim. The u-line "sheaf" of 𝒲 is a sum of rank-1 Kummers — no
  monodromy content; all content is `E⁺(B_c)` (→ direction B).
- KM-style density increment: wrong density regime (sparse `√p/p`).

---

## Priority queue

| # | action | cost | payoff if it survives |
|---|---|---|---|
| 1 | Adversarially verify A's bookkeeping against `conditioned_Rk_route.md` §7; numeric test `n=32,64` | days | per-rung δ_N theorem, κ ≥ C log p, all fields |
| 2 | Check what the fold tower consumes (κ per rung) vs A's `κ ≥ C log p` range | hours | decides whether A closes approach 10 |
| 3 | Lit pass: `E⁺` of quadratic images / squares of shifted subgroups (B1); FFK-on-𝔾_a² error terms (D) | days | new lemma or tightened [NOT FOUND] |
| 4 | State + prove the C-base ("B2_weak ⟹ dense pointwise") and the s↔d fixed-point remark (E) | hours | two small banked [THM]s, sharper map |
| 5 | BabyBear FFT bad-frequency enumeration prototype (B, practical) | days | per-prime certificate pipeline |

*Honest scope: A is the only item that could move the frontier this month, and it is [DERIV]
until items 1–2 pass; its failure mode is a hidden term in the §7 expansion with independent
frequencies (which would resurrect the max-requirement). B–G are lemma-sized. Nothing here
claims progress on the κ=3 prize face itself; if A survives, that face — `max N(u,v) = O(1)`
on the disc-−3 conic pencil — becomes the entire residual program.*
