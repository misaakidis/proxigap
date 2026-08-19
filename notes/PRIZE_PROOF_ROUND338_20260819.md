# THE PRIZE — ROUND 338 (analytic): the mixing lemma attacked — **the glue is a positive involution correlation, and the round proves what the lemma can NOT be before saying what it must be**: (338-A, exact) `θ_{128}(1/2) = \frac1p\sum_λ T(λ)\,T(αλ)` where `T(λ) = \prod_{j<64}(1+\cos(2πλγ^j/p)) ≥ 0` is the **half-orbit product** — with `\|T\|_1 = p` **exactly** (by 337-B's clean children — the first place tower-cleanliness produces an exact identity), `T` is `γ`-invariant, and `α` acts on the `γ`-orbit space as a **fixed-point-free involution**: the heuristic `2^{-127}` is precisely the `λ = 0` diagonal, and 287-B says *the involution decorrelates the spikes*; (338-B, **proved no-go**) pointwise square-root cancellation for the half-orbit product is **false by 17 bits** — the fourth moment is bounded below by the ternary cube's own additive quadruples, `\sum_λ T_1(λ)^4 ≥ p\cdot 19^{64}`, forcing `\max_{λ≠0}|T_1(λ)| ≥ 19^{16} = 2^{68.0} ≫ 3^{32} = 2^{50.7}` — and Cauchy–Schwarz is vacuous by `36` bits: **the mixing lemma is irreducibly an `L^1`-tail statement, not a max bound and not an energy bound**; (338-C, transference) `T(λ) ≥ 2^{64}e^{-t} ⟹ \sum_j \|λγ^j/p\|^2 ≤ t/8`: the spike set is the near-zero set of the **dual** level-64 lattice, so the tail statement is the dual theta — the selection problem in its final, self-dual clothing; (338-D) the kissing ladder extends one rung and saturates: at `w = 18` Amoroso–Dvornicich still holds (margin `0.128 < 0.134`) and the ideal count gives `N_{18} ≤ 2^{20.6}`, mass `≤ 2^{2.6}` — `2.8` bits **over** that slice's budget, the gap being *ternary realizability of small ideals*; at `w = 20` the unit bound fails and the ladder ends; (338-E) the surviving open core, named exactly: **interval non-clustering for cosets of the 256-torsion** — a size-`p^{~1/32}` multiplicative subgroup, far below every Bourgain–Glibichuk–Konyagin threshold

**2026-08-19.** Analytic; no computation run. Instruction: attack the mixing lemma for the root
glue (R337-D). Tags: **[proved]** (displayed, this round), **[cited]**, **[fenced]**.

Setup: `p` admissible, `α` of order 256, `γ = α^2` of order 128. By 337-C the seam is
`ξ_{128}(1/2) = \sum\{2^{-w(A)-w(B)} : A,B ∈ \{0,±1\}^{64},\ A(γ) = -αB(γ) ≠ 0\} ≤ 0.918`,
where `A(γ) = \sum_{j<64} A_j γ^j`.

---

## 1. 338-A: the glue is a positive involution correlation [proved]

Define the **weighted half-orbit product** and its unweighted companion:

> `T(λ) := \sum_{A ∈ \{0,±1\}^{64}} 2^{-w(A)} e_p(λ A(γ)) = \prod_{j<64}\bigl(1 + \cos(2πλγ^j/p)\bigr) \;≥\; 0,`
> `T_1(λ) := \sum_A e_p(λA(γ)) = \prod_{j<64}\bigl(1 + 2\cos(2πλγ^j/p)\bigr).`

Four exact facts, each one line:

1. **Total mass.** `\sum_λ T(λ) = p \cdot \sum_{A : A(γ) ≡ 0} 2^{-w(A)} = p` — *exactly*, because
   337-B says the only ternary level-64 relation is `A = 0`. Tower-cleanliness upgraded from a
   vanishing statement to a normalization: `T ≥ 0` with `\|T\|_1 = p`, `T(0) = 2^{64}`.
2. **The glue as a correlation.** `e_p(λD(α)) = e_p(λA(γ))\,e_p(λα\,B(γ))`, so
   `θ_{128}(1/2) = \frac1p\sum_{λ ∈ 𝔽_p} T(λ)\,T(αλ)` and **287-B reads
   `\frac1p\sum_{λ≠0} T(λ)T(αλ) ≤ 1.918 - 2^{-127}`** — the `λ = 0` term `2^{128}/p = 2^{-127}`
   *is* the campaign's heuristic main term, now an identity, not a model.
3. **Orbit structure.** `T(γλ) = T(λ)` (multiplying `λ` by `γ` permutes the product), so `T`
   lives on the `(p-1)/128` cosets of `⟨γ⟩`; and since `α ∉ ⟨γ⟩` but `α^2 = γ ∈ ⟨γ⟩`, the map
   `ι : λ⟨γ⟩ ↦ αλ⟨γ⟩` is an **involution with no fixed coset**. The glue is
   `\frac{128}{p}\sum_{\{O, ιO\}} 2\,T(O)T(ιO)`: a sum over *unordered orbit pairs*, never a
   square.
4. **The clean picture.** If `T` were flat (`≈ 1` off `0`), the correlation would be `≈ p` and
   `θ = 1 + 2^{-127}`-grade: the clean answer. The entire seam is the possibility that the spike
   sets of `T` and `T∘ι` overlap.

## 2. 338-B: what the mixing lemma cannot be [proved]

**No pointwise cancellation.** `\sum_λ T_1(λ)^4 = p\cdot R_4` where `R_4` counts quadruples with
`(A + A' - B - B')(γ) ≡ 0`. The *coordinatewise* solutions `A + A' = B + B'` in `ℤ^{64}` alone
number `19^{64}` (per coordinate: `\sum_s r_s^2 = 1+4+9+4+1 = 19`). Hence
`\sum_{λ≠0} T_1^4 ≥ p\cdot 19^{64} - 3^{256} = 2^{526.9} - 2^{405.7}`, so

> `\max_{λ≠0} |T_1(λ)| \;≥\; 19^{16} \;=\; 2^{67.97} \;≫\; 3^{32} = 2^{50.72}.`
> ### Any conjecture of the form "`|T_1(λ)| ≤ 3^{32+o(1)}` for all `λ ≠ 0`" — square-root cancellation for the half-orbit Weyl product — is **false by at least 17 bits**, unconditionally, at every admissible prime. The trivial quadruples of the cube force spikes. The graveyard's warning (naive `\sqrt{}`-cancellation, HANDOFF §6) is now a theorem in this coordinate too.

**No energy bound.** Cauchy–Schwarz on the correlation gives
`\frac1p\sum_λ T(λ)T(αλ) ≤ \frac1p\|T\|_2^2 = (3/2)^{64}(1 + \text{stratum}) = 2^{37.4+}`,
against a demand of `1.918`: **vacuous by ≈ 36 bits**, because `L^2` cannot distinguish the
involution correlation from the autocorrelation, and the autocorrelation *is* the spike energy.

> ### **338-B, summarized.** The mixing lemma is irreducibly a statement about the **support
> overlap of the spike set with its `ι`-image** — an `L^1`-tail estimate. Max bounds are false;
> `L^2` bounds are blind; `L^4` is dominated by trivial quadruples. This is not pessimism about
> methods; it is the exact shape of the remaining question.

## 3. 338-C: the spikes are the dual lattice [proved transference, one direction]

From `1 + \cos 2πθ = 2\cos^2(πθ) ≤ 2e^{-8\|θ\|^2}` (elementary, valid on `\|θ\| ≤ 1/2`):

> `T(λ) ≥ 2^{64} e^{-t} \;⟹\; \sum_{j<64} \|λγ^j/p\|^2 \;≤\; t/8.`

So the spike set `Λ_t := \{λ : T(λ) ≥ 2^{64}e^{-t}\}` consists of `λ` whose orbit point
`(λγ^j/p)_j ∈ (ℝ/ℤ)^{64}` lies within `L^2`-distance `\sqrt{t/8}` of the origin — i.e. of the
**near-zero set of the dual of the level-64 relation lattice** (the dual contains
`\frac1p(γ^j)_j ℤ + ℤ^{64}`). The tail mass that 287-B needs is a theta of that dual near the
origin; Poisson sends it back to the primal theta at the complementary scale. **The circle
closes**: the mixing lemma, the dual small-value problem (R112's theta peak), and 287-B are one
object at three scales, and the campaign's coprime-pair bound (R119, `2^{102.46}`) is the best
unconditional statement about it — 100 bits from the demand.

## 4. 338-D: the kissing ladder extends to `w = 18` and saturates [fenced arithmetic]

335-A priced `w = 16` at `≤ 2^{-7}` via 114-A. One more rung is available: at `w = 18` the
generator-height argument still lands under the Amoroso–Dvornicich floor
(`\log(18/15.83) = 0.128 < 0.134 = \frac{\log 5}{12}`), so ternary weight-18 elements with a
common ideal form single torsion orbits (`≤ 512`), and the ideal `𝔭𝔞` has
`N(𝔞) ≤ 18^{64}/p ≤ 2^{12.9}`. Ideals of that norm are `𝔮`-powers times split primes above
`ℓ ≡ 1 \pmod{256}`, `ℓ ≤ 7600` — each such `ℓ` contributing `128` conjugate primes — for a count
of order `2^{11.6}` ideals and

> `N_{18} \;≲\; 512 \cdot 2^{11.6} \;≈\; 2^{20.6},\qquad N_{18}2^{-18} ≲ 2^{2.6} = 6.1.`

That **exceeds this slice's share of the `0.918` budget by ≈ 2.8 bits**: the kissing bound is
real but insufficient, and the gap is exactly **ternary realizability** — almost no ideal of
norm `p\cdot N(𝔞)` has *any* ternary generator, and nothing in the count sees that. At `w = 20`
the unit-height margin fails (`0.234 > 0.134`) and the AD mechanism ends. The ladder's verdict:
weights `16`–`18` are priced (loosely), weights `≥ 20` need the tail statement of §3.

## 5. 338-E: the open core, named — and the two ways in

Combining §§1–3: 287-B holds iff the spike sets decorrelate under `ι`; spikes are orbit cosets
`λ⟨γ⟩` clustering near `0`; and a coset of the 256-torsion clustering in an interval is a
**small-multiplicative-subgroup concentration event**. The named problem:

> ### **(P) Interval non-clustering for `μ_{256}`-cosets.** For the named `p`, bound the number
> of cosets `λμ_{256}` with abnormally many points in `(-p/K, p/K)` — equivalently the dual
> theta of §3. The subgroup has size `256 = p^{≈1/32}`: **far below every unconditional
> threshold** (Bourgain–Glibichuk–Konyagin and successors need `|H| ≥ p^{δ}` with effective `δ`
> far larger; Heath-Brown–Konyagin/Stepanov methods likewise). For *almost all* `p` the event
> is exponentially rare (143-A's engine); for the named `p` nothing is known — this **is** the
> selection problem, in its sharpest coordinates yet.

The two ways in, honestly priced:

1. **The balanced glue at `w ≈ 64`** (HANDOFF's standing recommendation, now sharper): in glue
   coordinates the open mass sits at half-weights `(a,b) ≈ (32,32)`. The three unused assets —
   ternarity, the `𝔮` factor, even parity — plus the new structure (positivity, `\|T\|_1 = p`
   exact, the free involution) give a variational problem: *maximize
   `\frac1p\sum T(λ)T(αλ)` over `T ≥ 0`, `γ`-invariant, `\|T\|_1 = p`, `\|T\|_2^2 ≤ (3/2)^{64}p`,
   `T(0) = 2^{64}`, subject to the transference constraint of §3 linking sup-level-sets to dual
   theta.* Without the last constraint the maximum is vacuous (§2); **the entire content is how
   much dual-theta constraint the named prime supplies** — but the variational form at least
   makes the accounting exact, and any nontrivial dual-theta input converts linearly into a
   287-B bound through it.
2. **RSD** (cited): closes the primal theta with `10.2` bits of slack; remains the conditional
   endgame. The involution form adds nothing to it and takes nothing from it.

Do not re-tread (now with proofs, not just fences): pointwise cancellation (§2 kills it),
`L^2`/energy (§2), extending the kissing ladder past `18` (§4), unweighted LP (R135).

## 6. Status

```
338-A  PROVED identities: theta_128(1/2) = (1/p) Σ T(λ)T(αλ); T ≥ 0; ||T||_1 = p EXACT
       (via 337-B); T is γ-invariant; α = free involution on orbit space; the 2^{-127}
       heuristic = the λ=0 diagonal, exactly.
338-B  PROVED no-go: max_{λ≠0}|T_1| ≥ 19^{16} = 2^{68} (pointwise cancellation false by
       17 bits); C-S vacuous by ~36 bits. The lemma is an L^1-tail statement.
338-C  PROVED transference (one direction): spikes ⟹ dual near-zeros; tail = dual theta;
       Poisson closes the circle onto R112/R119's object.
338-D  FENCED: w = 18 priced at ≲ 2^{2.6} mass (AD margin 0.128 < 0.134; ideal count
       2^{11.6}); 2.8 bits over its slice; ladder ends at w = 20.
338-E  the open core named: interval non-clustering for μ_256-cosets, |H| = p^{1/32},
       below all known subgroup-concentration thresholds. Two ways in: the balanced
       variational form (new packaging, real accounting) and RSD (conditional).
OPEN   287-B (= the L^1-tail / (P)); T3, T4, T5; PrizeFieldInhabited.
```

## Fences

338-A.1–4 are displayed one-line computations; the *exactness* of `\|T\|_1 = p` uses 337-B and
inherits its scope (every admissible `p`, ternary only). 338-B's `19^{64}` counts only the
coordinatewise quadruples — `R_4` is larger, so the no-go is conservative; `19^{16} = 2^{67.97}`
and `(3/2)^{64} = 2^{37.43}` are hand arithmetic. The C-S vacuity quotes the weighted `L^2`
including the height-2 stratum as an unevaluated `(1+\text{stratum})` factor — the `36`-bit gap
dwarfs it. 338-C's exponential inequality `\cos(πθ) ≤ e^{-4θ^2}` on `[0,1/2]` is elementary
calculus, stated conservatively; only the "spike ⟹ short dual" direction is claimed. 338-D is
order-of-magnitude: the AD margin at `w = 18` is thin (`0.128` vs `0.134`) and inherits 114-A's
domain (`\log_2 p ≥ 254.55`); the ideal census (`ℓ ≡ 1 \pmod{256}`, `ℓ ≤ 7600`, `128` primes
each, `𝔮`-powers) was enumerated by hand and not verified; the conclusion drawn from it is only
that the route *saturates*, which survives sloppiness in either direction. 338-E's threshold
claims about BGK-type results are literature statements from memory, **flagged for citation**;
the identification of (P) with the dual theta is §3's transference plus R112, not a new
equivalence proof. Nothing in this round bounds `ξ_{128}`; no computation was run.

**The prize is not proved.** But the mixing lemma now has its exact silhouette: a nonnegative
mass `p`, sitting on the orbit space of `γ`, correlated with itself through a fixed-point-free
involution; the question is only whether its spikes — which are the dual lattice's short
vectors, and provably cannot be wished away by cancellation — land on their own `ι`-image at
the one deployed prime. One mass, one involution, one overlap.
