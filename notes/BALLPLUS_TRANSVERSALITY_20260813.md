# TRANSVERSALITY MEASURED EXACTLY — the ball+one experiment, and the no-excess law
**2026-08-13.** Executes the registered program of `WHAT_IS_HARD` §3: interpolate from the
exactly-solvable ball gap toward the interval gap and see where solvability breaks. Result: a
clean, assumption-free measurement of transversality at exact counts up to `3·10^28`, with
**two findings that point the same way** — transversality is *exact* for the frequency class the
interval is made of, and every deviation elsewhere is a **deficit**, never an excess. Code
`experiments/ballplus_transversality_20260813.py`, data
`notes/data_ballplus_transversality.txt`. One self-caught error and one refuted
pre-registration, both recorded. HANDOFF untouched per instruction.

---

## 1. The design

Background: `K = ball_s` (nonzero multiples of `2^s`) forces `v_s ≡ c` — `A` meets every
`μ_M`-coset (`M = 2^s`) in exactly `c` points; `N(ball_s) = Σ_c C(M,c)^N`, `N = n/M`.
Perturbation: add **one** frequency `k` with `v₂(k) = t < s`. Writing `A = ⊔_i ω^i B_i`,
`p_k(A) = Σ_i ω^{ik} m_k(B_i)` — a DP over the `N` cosets with state in `𝔽_p` returns the
**entire distribution** of `p_k` over the background. No sampling, no census limit: the tables
below are exact counts of sets, up to `3·10^28`.

The measurement is assumption-free: compare `count(0) − structured` against
`mean_{v≠0} count(v)` taken from *the same distribution*. Ratio 1 means the non-structured
configurations hit `0` exactly as often as any other value.

**Self-caught error (first draft of the script).** I defined `structured` as "unions of
`μ_{2^{t+1}}`-cosets". That is the complete char-0 family only for `t = 0`. The condition reads
`Σ_{y ∈ μ_m} v_t(y)·y^{k'} = 0` (`m = n/2^t`, `k'` odd, so `y ↦ y^{k'}` permutes `μ_m`), and over
`ℤ`, writing in the basis `1, ζ, …, ζ^{m/2−1}` with `ζ^{m/2} = −1`, this forces
**`v_t(y) = v_t(−y)`** — *level-`t` symmetry*, a much larger class than coset-unions. Corrected:

> `structured = Σ_u ( [x^u] f(x)^q )^N`, `f(x) = Σ_a C(2^t,a)² x^a`, `q = 2^{s−t−1}`.

The first draft's numbers looked like a large *excess* at `t ≥ 1`; that "excess" was almost
entirely this uncounted structure. Both versions are in the git history; only the corrected one
is reported.

## 2. What the data says

**Finding 1 — for odd `k` (maximal multiplicative order `n`), transversality is EXACT.**
In all 11 odd-`k` cells (`n = 64, 128`; `p = 193 … 12289`; `s = 1…4`):

> `accidental / mean = 1.000` **and** `max/mean = 1.000`.

The distribution of `p_k` over the background is flat to within a part in `10^5`, with the
structured family sitting as an atom on top of a uniform floor. This is the transversality
principle, in its counting form, verified exactly rather than modelled — at counts like
`1.37·10^{27}` (`n=128, p=257, s=3`).

**Finding 2 — for even `k` (lower order), there is a systematic DEFICIT that grows with `t`.**

| `p` | `s` | `k` | `ord k` | acc/mean | max/mean |
|---|---|---|---|---|---|
| 193 | 2 | 2 | 32 | 0.945 | 1.042 |
| 641 | 2 | 2 | 32 | 0.893 | 1.194 |
| 12289 | 2 | 2 | 32 | **0.583** | 5.394 |
| 193 | 3 | 4 | 16 | 0.643 | 1.090 |
| 641 | 3 | 4 | 16 | **0.320** | 1.575 |
| 193 | 4 | 8 | 8 | **0.111** | 1.585 |

Never above 1. The deficit deepens with `v₂(k)`, with `p`, and with a *smaller* level-`t` group;
and the distribution simultaneously loses flatness (`max/mean` up to 5.4).

**Pre-registration refuted.** I predicted low-order additions would carry a large accidental
**excess** (the degeneracy-profile conjecture read naively). The direction is **opposite**: they
carry a large *structured* population and a *suppressed* accidental one. "Degenerate frequencies
are combinatorially easy" survives — but the ease is all in the char-0 structure, and the
accidentals are rarer, not commoner.

## 3. The mechanism — weights times heights

Both findings have one explanation, and it is the height obstruction seen through the
multiplicity weights.

At level `t`, a configuration is a symmetric part plus the antisymmetric `d_t`, and the number of
`A` realizing a given profile carries the weight `Π_y C(2^t, v_t(y))`. Two regimes:

- **`t = 0`: flat weights.** `f(x) = 1 + x`, every profile weighs the same. The
  height-forbidden light configurations are a negligible share of the mass, so the count is
  annealed on the nose. ⟹ Finding 1.
- **`t ≥ 1`: weights concentrate on `d_t = 0`.** `C(2^t,a)²` peaks sharply at the balanced `a`,
  i.e. **most of the mass sits on nearly-symmetric profiles** — exactly the configurations the
  height bound forbids from vanishing mod `p`. Concretely at `t = 1`, `d` entries are `±2` on a
  support of `j` pairs and the vanishing sum is `2Σ_{i∈J} ±y_i`: for `j = 1` it is `±2y_i ≠ 0`;
  for `j = 2` it is `2(y_i ± y_j)`, whose norm `N(1 − ζ)` is a **power of 2**, so an odd `p`
  cannot divide it. Light profiles are not merely improbable — they are *arithmetically
  impossible*, while carrying the bulk of the weight. ⟹ Finding 2, including its monotonicity in
  `t` (weight concentration) and in `p` (more shells forbidden).

This is Theorem S and the three-place squeeze acting where they are strongest, now visible as a
*macroscopic deficit in exact totals* rather than as a bound on individual solutions. The 2-adic
place does the killing: small `±1` combinations of 2-power roots of unity have 2-smooth norms.

## 4. The law this suggests

> **The no-excess law (conjecture, strongly supported).** Against a factorized background, the
> accidental population never exceeds annealed:
> `N_acc ≤ (N_bg − N_str)/p^{|K|}·(1+o(1))`, with equality driven by the level-0
> (odd-frequency) conditions and a strict deficit contributed by every deeper level, the deficit
> increasing with the level's weight concentration.

Two reasons this matters more than a symmetric-looking statement would:

1. **It has the sign the bound side needs.** The prize's open half asks for an *upper* bound on
   accidentals. Every measurement here says accidentals are annealed *at best* and suppressed
   otherwise — the crystal/annealed sandwich is not merely a heuristic, it is the observed
   ceiling. The old worry (some deep scale hides an excess) is contradicted wherever we can
   compute exactly.
2. **It identifies the one hard class.** Deviations vanish precisely for level-0 conditions, so a
   proof needs nothing at all for deeper levels *except monotonicity* — the deficit is free.
   What must be proved is the **flat-weight case**: the count of `ε ∈ {±1}^{n/2}` with
   `Σ ε_i ω^i ≡ 0 (mod p)` is `2^{n/2}/p·(1+o(1))`. That is now the sharpest posed sub-problem
   in the program: one variable, `±1` alphabet, one condition, and it is *exactly* the
   `s = 1, c = 1` cell measured above (ratio `0.99999` at `n = 64`).

## 5. Where solvability breaks — answering the registered question

The ball is solvable because its conditions are a union of whole levels; adding one frequency
breaks the product structure but **not** the countability: the DP still gives exact answers, and
the count is (annealed + structured) with a computable correction. Solvability breaks only when
enough interval frequencies accumulate that the DP state (`𝔽_p^r`) exceeds reach — i.e. the
obstruction is *complexity*, not a change of kind, for any fixed number of added conditions. The
qualitative change is at the *large-deviation* boundary: while `N_bg/p^r ≫ structured` the count
is annealed-dominated and everything above applies; when `N_bg/p^r` falls below the structured
population, the count is structure-dominated and the accidental term is the whole question. **The
strip is exactly the window where those two terms cross** — the ball family lets us walk that
crossing exactly, which no other model in the program can do.

## 6. Registered next steps

1. **Two added frequencies** (`r = 2`, small `p`): does the deficit compose multiplicatively
   across levels? The no-excess law predicts the product of the per-level factors.
2. **Walk the crossing**: choose `(s, r, p)` so `N_bg/p^r` brackets the structured count, and
   measure the accidental term on both sides — a direct model of the strip.
3. **The flat-weight sub-problem** (§4 item 2): prove or measure at larger `n` by
   meet-in-the-middle (`n = 128` gives `2^{64}` sign vectors — MITM at `2^{32}`, feasible).

**Fences.** All counts are exact (DP, integer arithmetic); the null is empirical, taken from the
same distribution. The corrected `structured` formula is proved above (char-0 rigidity for the
one-frequency condition). Findings 1 and 2 are measurements over 20 cells at `n = 64, 128` —
**not** theorems, and one added condition is not `h` added conditions; the no-excess law is a
conjecture, and its extension across many levels is precisely the untested part. The mechanism
in §3 is proved for the light shells named (`j = 1, 2`) and is a mechanism, not a quantitative
account of the full deficit. HANDOFF untouched per instruction.
