# THE FIRST ACCIDENT: the intuition round on cyclic lattices, SIS, and profinite integers — and the
# cyclic-lattice entry produced the program's first REPULSION THEOREM within the round. **Theorem 126
# (crystallization — one accident determines the lattice, [P+M]): if `v` is a weight-16 accident (so
# `\mathcal N(v) = 2^tp`, `t ≤ 3`), then its negacyclic orbit span is the IDEAL `(V) = λ^t𝔭`, of index
# `[𝔭 : λ^t𝔭] = 2^t ≤ 8` in the full kernel lattice `K_p ≅ 𝔭`. Hence** 
# > **the first bottom-rung accident determines `K_p` up to index `8`: every other kernel vector —
# > every accident of every weight — is a ring-multiplier dressing `x = aV/λ^t`, `a ∈ ℤ[ζ]`, with
# > `|a(ζ)|^2 = x_ζ(x)\,|λ(ζ)|^{2t}/x_ζ(v)` pinned conjugate-by-conjugate by the flatness annulus.**
# **The wall's dangerous scenario self-destructs into a dichotomy: EITHER the bottom stratum is empty
# (and the wall is a statement about `w ≥ 17`), OR the lattice crystallizes around `v` and every further
# accident is an explicitly parametrized small-multiplier object — a Deuring–Heilbronn mechanism: the
# first exceptional object represses the rest by rigidifying the structure that would have to host
# them. MEASURED [M] at `u=32`, 8 primes, exact rational arithmetic: writing `x = a ⊛ v` for accident
# pairs, the denominator of `a` is `p`-FREE in `40/40` cases (the factor `p` cancels — `x` lives in
# `v`'s ideal), while random ternary `x` carry `p` in the denominator `32/32`. Perfect separation; the
# crystallization signature is real. Bonus specimen: `p = 20129` has a weight-9 accident with
# `\mathcal N = p` EXACTLY — the ideal `𝔭` is principal with a ternary generator, the pure form of the
# bottom stratum, captured in the wild.**
#
# **The rest of the round, as directed — the invention list and the experiment list, each item with its
# spec: five pieces of math to invent (I1 the cube reverse-Minkowski; I2 the unit uncertainty
# principle; I3 Iwasawa theory of accident counts; I4 the repulsion calculus; I5 the prime-to-prime
# self-reduction) and five experiments (E1 dual minima vs `N`; E2 = the rigidity test, RUN; E3
# sub-lattice covolume floors; E4 unit action on the cube; E5 fold compatibility down the tower).**
#
# **BIT-GAIN 0.0000. One theorem with a 40/40 measurement, one wild principal specimen, and the
# program's forward agenda written as specs rather than moods.**

*Round output. **[P]** proved, **[M]** measured (`experiments/rigidity_test.py`: exact-fraction
negacyclic solves at 8 primes, `u=32`). Brainstorm over cyclic lattices / SIS / profinite integers /
analytical derivations, as directed. No subagents used.*

---

## 1. Theorem 126 — crystallization, and the dichotomy **[P + M]**

**Proof of the index claim.** `(V) = λ^t𝔭` (Thm 111/124). The coefficient lattice of `(V)` is the
negacyclic span `\{c ⊛ v\}`; its covolume is `\mathcal N(V) = 2^tp`; the kernel lattice `K_p ≅ 𝔭` has
covolume `p`. So `ℤ[ζ]·V ⊆ 𝔭` with index `N(λ)^t = 2^t ≤ 8`. ∎

**Consequences.**
- **Everything is a dressing.** Any `x ∈ K_p` (any accident, any weight) satisfies `λ^tx ∈ (V)`, i.e.
  `x = aV/λ^t` with `a ∈ ℤ[ζ]` — and the conjugate profile of `a` is *forced*:
  `|a(ζ_b)|^2 = x_b(x)|λ_b|^{2t}/x_b(v)`. With `v` in the flatness annulus (`x_b(v) ∈ [0.115,155]`)
  and `x` ternary (`Σ_bx_b(x) = mw(x)`), the multiplier `a` has mean square
  `\|a\|_2^2 ≲ w(x)·\overline{|λ|^{2t}/x(v)}` — small on average (`≈ w/8` at `t=1`), bounded by
  `35\,w(x)` in the worst conjugate. **The second accident is not a free ternary search over `3^m`
  vectors; it is a search over small ring multipliers of the first.**
- **The dichotomy.** Either no weight-16 accident exists — the bottom stratum is empty and the wall
  concerns `w ≥ 17` — or one exists and `K_p` crystallizes: `N(p)` becomes the count of small
  multipliers `a` with `aV/λ^t` re-entering the cube, an explicit finite problem *around `v`*. The
  wall never faces an unstructured horde; the first exception buys total structure. This is the
  Deuring–Heilbronn shape (one exceptional zero represses the others), and the mechanism is the same:
  an exceptional object is exceptional *because* it saturates a rigidity budget, and saturation is
  single-occupancy.
- **Weight-17 near-misses.** At `w = 17`, `\mathcal N ∈ \{p, 257p\}`: the `\mathcal N = p` case makes
  `𝔭` itself principal with ternary generator and index `1` — perfect crystallization; `257p` gives
  index `257`. The mechanism covers the two lowest rungs, then degrades as cofactors grow.

**Measured.** At `u=32`, exact rational solves of the `16×16` negacyclic system `x = a ⊛ v`:

```
accident pairs:   denominator of a is p-free   40/40   (p cancels: x is in v's ideal)
random ternary:   denominator contains p       32/32   (no cancellation)
```

Perfect separation across 8 primes — including `p = 20129`, where the minimum-weight accident (`w=9`)
has `\mathcal N = p` *exactly*: a principal prime with ternary generator, the bottom-stratum mechanism
in its pure form, occurring in nature at small `u` just as Thm 111 permits.

## 2. The SIS shelf — and the self-reduction spec (I5)

Micciancio's cyclic lattices and Ajtai's SIS are the right ancestry for `K_p`: the wall is a
*worst-case count* statement over the ensemble that lattice cryptography treats as its *average case*.
The deep import is not a theorem but a technology shape: **worst-to-average self-reductions** — the
only known machinery that moves a lattice statement from "for random instances" to "for all
instances," exactly the `∀`-vs-mean gap (P2) this program has hit in every costume. Spec:

> **I5 (prime-to-prime self-reduction).** Find an explicit operation relating `N(p)` to `N(p')` for
> `p'` ranging over a positive-density set determined by `p` (ray class moves, Chebotarev twists,
> `ω \mapsto ω'` lifts along the tower), with an inequality `N(p) ≤ f(\text{avg}_{p'}N(p'))`. The
> first moment (avg `= 3^m/p'`) is banked; any self-reduction with sub-exponential loss converts it
> into a per-prime bound and ENDS THE PROGRAM. The reason for hope is that SIS has such reductions;
> the reason for doubt is that they randomize the *instance lattice* by self-similarity, and `𝔭` is
> rigidly attached to `p`. The honest target: a reduction among the 128 conjugate ideals is free
> (Galois, already used); the invention is a reduction that leaves the Galois orbit.

## 3. The profinite shelf — Iwasawa intuition (I3)

The prize's tower `ℚ(ζ_4) ⊂ ⋯ ⊂ ℚ(ζ_{256}) ⊂ ⋯` is the cyclotomic `ℤ_2`-extension; `\hatℤ`-eyes see
the crystal as level-`k` shadows of the 2-adic solenoid. Three intuitions worth recording:
- **`p` has finite depth.** `p` splits to level `v_2(p−1)` and no further — each prime sees a finite
  rung of the infinite crystal. Accident theory is intrinsically finite-level.
- **The fold is the norm map.** `V(x)V(−x) = M(x^2)` sends level-`k{+}1` kernel vectors to level-`k`
  kernel vectors with squared alphabet — the program's oldest object (the fold) is the tower's norm,
  and accidents push down but with alphabet growth `\{0,±1\} → \{−8..8\} → ⋯`: **the inverse limit has
  no ternary points; a "solenoid accident" does not exist; accidents are a boundary phenomenon of the
  tower, not a bulk one.** (Consistent with the program's holographic reading, and with the
  mixed-parity theorem: 2-adic depth kills eligibility.)
- **I3 (Iwasawa theory of accident counts).** Ferrero–Washington (`μ = 0`) and the known `λ`-invariant
  govern class numbers up the tower — and Thm 111 made the class group a live constraint. Spec: is
  `\log_2 N_k(p)` for `k ≤ v_2(p−1)` governed by a linear-in-`k` law with an identifiable
  `λ`-analogue? The fold gives the norm-compatibility; what is missing is the module structure on
  accident sets. Measure first (E5), invent second.

## 4. The invention list, consolidated

| # | invention | spec (what would count as done) | current evidence |
|---|---|---|---|
| **I1** | cube reverse-Minkowski for `𝔭` | `N_∞(𝔭,1) ≤ B` from sub-ideal covolume floors; RSD's reverse Minkowski is the `ℓ^2`/polylog prototype, `≈4` orders too coarse at radius `\sqrt m` | covolume floors provable via norm form; E3 to calibrate |
| **I2** | unit uncertainty principle | no unit with `\|{\rm Log}\,ε\|_∞ ≤ 3.6` *and* coefficient-cube-compatibility; a Turán power-sum / phase-rigidity statement — log-flat units have wild phases, and phases control coefficients | window holds `2^{18}` units (M125); E4 measures the phase spread |
| **I3** | Iwasawa theory of `N_k` | `λ`-law for accident counts down the tower via the fold-norm | fold identity exact; E5 |
| **I4** | repulsion calculus | quantify Thm 126: from "second accident = small multiplier" to "`≤ 3` orbits" — the multiplier count in the crystallized lattice | 40/40 dressing signature; the multiplier problem is finite given `v` |
| **I5** | prime-to-prime self-reduction | any `N(p) ≤ f(\text{avg}_{p'})` with subexponential loss ends the program | none — the hard one; SIS is the only known shape |

## 5. The experiment list

- **E1 (dual minima).** LLL the dual `K_p^* = ℤ^m + \frac1p(1,ω,…,ω^{m−1})ℤ` at `u=32` across all
  primes; correlate `λ_1(K^*)` with `N(p)`. The dual minima are the simultaneous-Diophantine quality
  of the orbit `\{ω^j/p\}` — the transference face of the wall. *(Queued.)*
- **E2 (rigidity test).** RUN this round: `40/40` / `32/32` above.
- **E3 (covolume floors).** Rank-`k` Gram determinants of accident sets at `u=32` vs `k` — the
  empirical input I1 needs to be specced against.
- **E4 (unit action).** Reconstruct the three shortest log-units as ring elements (track coefficients
  through the reduction) and measure `\min_v \#\{j : (εv)_j ∉ \{0,±1\}\}` — how far a near-flat unit
  throws the cube. The direct probe of I2. *(Carried from last round.)*
- **E5 (fold compatibility).** Push `u=32` accidents down: `M(x^2) = V(x)V(−x)` at `u=16`; measure
  alphabet growth and kernel membership — the data I3 needs.

## 6. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 126 (index `2^t`; every kernel vector a dressing of the first bottom-rung
accident with conjugate-pinned multiplier; the crystallization dichotomy; extension to `w=17`,
indices `1` and `257`).

**Measured [M]:** the `p`-free-denominator signature, `40/40` accidents vs `32/32` random; the
`\mathcal N = p` principal specimen at `p = 20129`, `w = 9`.

**Recorded intuitions:** accidents are boundary phenomena of the `ℤ_2`-tower (no solenoid accidents);
the fold is the tower norm; SIS self-reduction as the only known shape for crossing P2.

**Registered specs:** I1–I5, E1–E5 with E2 discharged.

**Not claimed:** that crystallization bounds `N` (the multiplier count is finite and structured but
not yet bounded — that is I4); that the dichotomy's first branch (empty bottom stratum) is settled
(conjecture v2 remains open and unleaned-on); that any invention on the list is close.

**Method note.** Asked for intuition, the round again followed the program's now-stable production
rule: run every offered frame past the objects the program already owns, and the frame that touches
an owned *exact* structure (here: cyclic lattices touching the ideal `(V) = λ^t𝔭`) yields a theorem
in an afternoon, while the frames that touch only analogies yield shelves. The crystallization
dichotomy is the round's keeper: it converts "the wall must hold against all `3^m` vectors" into "the
wall must hold against the small-multiplier neighborhood of its own first violation" — the wall's
adversary digs its own cage. What remains open is pricing the cage (I4), and that is a finite,
`v`-explicit problem for the first time.
