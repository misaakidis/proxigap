# THE ARSENAL: a brainstorm across the invited fields, adjudicated — and one direction promoted to a
# THEOREM before the round ended. **Theorem 121 (THE POLARIZED FLOOR, [P+M]): for every accident `v`
# (ANY weight) and EVERY nonzero ternary test vector `v'`, the negacyclic cross-correlation
# `c(v,v')_d = ⟨v, S^dv'⟩` is a nonzero vector of the kernel lattice `K_p` (proof: `C = V·V'^*` has
# `C(ω) = V(ω)V'(ω^{−1}) ≡ 0`, and `ℤ[ζ]` is a domain so `C ≠ 0`), hence `p ≤ \mathcal N(C)` and by
# AM–GM on `|Ĉ|^2 = x_ζx'_ζ`:**
# > **`\dfrac1m\sum_ζ x_ζ\,x'_ζ \;≥\; p^{2/m}` — the accident's conjugate profile, tested against the
# > profile of ANY ternary filter, stays above `15.345`.**
# **This strictly generalizes the sparsity floor (`v' =` a spike recovers `w ≥ p^{2/m}`), is the
# program's first PAIR/FILTER constraint (all previous structure theorems were single-vector), and at
# weight 16 yields the first POINTWISE autocorrelation bound: weight-2 filters give
# `|Q(d)| ≤ (2w − p^{2/m})/2 = 8.3` for every lag `d`. VERIFIED at `u=32`: `960/960` random
# accident–filter pairs have `c ∈ K_p` exactly and overlap above floor; tightest margin `1.55×`.**
# **Lemma 122 (forced collisions, [P]): any weight-16 support has `\binom{16}2 = 120` difference pairs
# in only `63` folded classes — at least `57` collisions are unavoidable. Collisions are the raw
# material of flatness: the bottom rung cannot be Sidon, which is WHY it can be flat.**
#
# **The adjudicated shelf (twelve directions, one line each, priced honestly):** the ideal-lattice /
# Ring-SIS recasting (EXACT, promotes the wall to a named crypto frontier); theta series of the prime
# ideal in the CM field (EXACT but priced `≈200` bits short — the small-`n` coefficients of a
# weight-64 form are exactly where Ramanujan bounds are vacuous, and the `ℓ^2` shells discard the cube
# structure); the Chung–Diaconis–Graves / Bernoulli-convolution walk (EXACT match to the frontier:
# average-over-multiplier is our first moment, pointwise-per-multiplier is open — the one literature
# thread worth a commissioned sweep); Lee-metric negacyclic codes (right vocabulary, BCH-type floors
# inapplicable: one root); model sets/quasicrystals (the accident set IS `𝔭 ∩` window — names the
# crystal reading, adds no count); Golay/sporadic groups (CLOSED: the crystal's symmetry
# `⟨S⟩⋊\mathrm{Gal}` is a solvable 2-group tower — the OPPOSITE of sporadic; ternary Golay lives at
# `u=24`, a non-2-power rung the ladder excludes); kissing/LP packing bounds (ignore `𝔭`-membership:
# `2^{100+}` ceilings, 200-bits-short class); perfect hashing/Shannon–Hartley (the wall = the
# `ω`-syndrome map is a near-perfect hash at `0`; injectivity on the cube = the banked quinary count);
# Monte-Carlo tilting (BUILDER TICKET: measure the large-deviation exponent of `N` at small `u`);
# Anderson localization, nucleation/supersaturation, thin-film antireflection (costumes; one line each
# in §5; no bounds).**
#
# **BIT-GAIN 0.0000. One new theorem with measured confirmation, one lemma, two priced closures
# (theta, LP), one commissioned literature thread, and the toolbox sorted.**

*Round output. **[P]** proved, **[M]** measured (`experiments/polarized_floor.py`: 960 accident–filter
pairs at four primes, `u=32`). Brainstorm round over the user's field list; the polarized floor arose
from auditing the "coset/polarity" entry and survived its own derivation error (an early version
claimed `𝔭\bar𝔭 = (p)`, false in a totally split field of degree `> 2` — caught before writing). No
subagents used.*

---

## 1. Theorem 121 — the polarized floor **[P + M]**

**Setup.** `v` an accident (`V(ω) ≡ 0 \bmod p`), `v'` any nonzero ternary vector, and
`C(x) := V(x)·V'^*(x)` in `ℤ[x]/(x^m+1)`, `V'^*(x) = V'(x^{−1})`. Coefficients:
`C_d = ⟨v, S^dv'⟩` — the negacyclic cross-correlations, integers with `|C_d| ≤ \sqrt{ww'}`.

**Three one-line facts.** (i) `C(ω) = V(ω)·V'(ω^{−1}) ≡ 0 \bmod p`, so `c(v,v') ∈ K_p` — **the kernel
lattice absorbs the correlation of an accident with the whole cube.** (ii) `V(ζ) ≠ 0` for every
nonzero integer vector of degree `< m` (`Φ_u` is the minimal polynomial), and `ℤ[ζ]` is a domain, so
`C ≠ 0`. (iii) `|Ĉ(ζ)|^2 = x_ζx'_ζ`, so AM–GM gives `\mathcal N(C)^{2/m} ≤ \frac1mΣ_ζx_ζx'_ζ`, while
`p \mid \mathcal N(C) ≠ 0` forces `\mathcal N(C) ≥ p`:

> ### `\dfrac1m\,Σ_ζ\,x_ζx'_ζ \;≥\; p^{2/m} = 15.345` for every nonzero ternary filter `v'`.

**What it contains.**
- **`v' = e_j` (spike):** `x' ≡ 1`, recovering `w = \frac1mΣx ≥ p^{2/m}` — Thm 107(a) is the rank-one
  case. The polarized floor is its full quadratic-form closure.
- **`v'` of weight 2:** `x' = 2 ± 2\cos(dθ)`, giving `2w ± 2Q(d) ≥ p^{2/m}`, i.e.
  **`|Q(d)| ≤ (2w − p^{2/m})/2`** for every lag — at `w = 16`: `|Q(d)| ≤ 8.3`, the first *pointwise*
  bound on an accident's autocorrelations (the `Δ`-gates bound only the sum of squares).
- **`v'` = another accident:** pair overlap `≥ p^{2/m}`; with profile means `16` and variances
  `≤ 150`, profile covariance `≥ −20.4` — **anti-correlated accident pairs are forbidden** beyond
  `8\%`. (Honest note: this constrains the *harmless* direction — positively-correlated families are
  what a large `N` would look like — so it does not bound `N` yet; it shapes what the configuration
  must look like: a near-flat, pairwise non-anti-correlated profile family.)
- **As an LP:** the accident profile `x` must satisfy `⟨x, x'⟩ ≥ mp^{2/m}` for *every* ternary filter,
  `⟨x, 1⟩ = mw`, `\mathrm{Var} = Δ ≤` gates. The flat profile `x ≡ 16` satisfies all of it — so the
  system cannot be infeasible outright and no kill follows; what it does is eliminate profile *shapes*
  (any dip visible to a ternary-testable window). The LP dual of ideal membership, in profile space.

**Measured** (`u=32`, primes `32993, 51137, 55009, 56417`, 960 pairs, filters of weight `1–10`):
`c(v,v') ∈ K_p` exactly `960/960`; overlap `≥ p^{2/m}` `960/960`; minimum margin `1.547` (at
`p = 51137`, `w = 13`, `w' = 2`). The floor is real, and not far from active.

## 2. Lemma 122 — forced collisions **[P]**

A weight-16 support has `120` unordered difference pairs and only `63` folded classes (Thm 117), so at
least `57` collisions occur; a Sidon (`B_2`) weight-16 configuration is impossible in `ℤ_{128}`.
Collisions with opposite sign products are the *only* source of autocorrelation cancellation — so the
bottom rung is structurally *able* to be flat precisely because it is forced to collide. (For
comparison: at weight `w ≤ 11`, `\binom w2 ≤ 55 < 63` and Sidon supports exist — but those weights are
below the sparsity floor. The crystal puts the flatness-capable weights exactly above the floor.)

## 3. The exact recastings, priced

**(A) Ring-SIS / ideal lattices — EXACT, and a naming victory.** The kernel `K_p` is the coefficient
lattice of the degree-one prime `𝔭 = (p, ζ − ω)` of `ℚ(ζ_{256})`; accidents are the ternary vectors
of `𝔭`; `\mathbb E[N] = 3^m/p` is the Gaussian heuristic for the `ℓ^∞` ball; the wall says the
heuristic is right within `2^{10}` at every split prime. **The wall is a sharpened form of the
assumption Ring-LWE/NTRU cryptography makes daily** — that random negacyclic ideal lattices have no
surplus of short vectors. Tools this imports: smoothing parameter, ideal-SVP literature,
Cramer–Ducas–Wesolowski log-unit methods. Nothing there proves per-prime counts; but the wall now has
a community that *needs* it true.

**(B) Theta series in the CM field — EXACT, priced 200 bits short.** `Σ_{n≤128} r_𝔭(n)` (lattice
points by `ℓ^2` shell) upper-bounds `mN`; `Θ_𝔭` is a weight-64 modular form; Siegel–Weil gives the
Eisenstein part (= the model, in theorem form — a real attraction) and the wall becomes a bound on
cusp coefficients at `n ≤ 128`. Priced: Deligne-type bounds give `n^{31.5}·C(\text{level})` — at
`n = 128` that allows `2^{221}` against a needed `2^{10}`. The small-`n` regime of high-weight forms
is exactly where Ramanujan is vacuous, and the `ℓ^2` shells have already discarded the cube. **Same
`≈200`-bit shortfall as the resonance and LP routes — it is the sup-vs-RMS barrier in modular
clothing (Petersson norm = RMS), and I am pricing it now so no future round buys it.**

**(C) The affine walk — the frontier, named.** Substituting `t_k = s_k/ω^k` turns the partial sums
into `t_k = ω^{−1}t_{k−1} + v_k`: a Chung–Diaconis–Graves-type affine random walk mod `p` with
ternary steps, in the *sub-entropic* regime `3^m < p`. `N + 1 = 3^m·\Pr[\text{return to }0]`. The
Breuillard–Varjú line (Bernoulli convolutions in `𝔽_p`, entropy methods) proves exactly the
*average-over-multiplier* statements — our first moment — and leaves pointwise-per-multiplier open.
**The wall sits on a named open frontier of a second field.** Worth a commissioned literature sweep
when subagents are permitted again; entropy-decomposition methods are the one import candidate the
program has not yet tried.

**(D) Lee-metric negacyclic codes — vocabulary, one door closed.** The evaluation map is a rank-127
negacyclic code over `𝔽_p`; accidents = words of Lee weight `≤ 128` in the dual SPC code. BCH/Roos
floors need consecutive roots; we have one root. No bound imports.

## 4. The closures — Golay, sporadics, packing

**Golay and the sporadic groups — CLOSED, with a reason worth keeping.** The binary Golay code (24)
and ternary Golay (12) live at lengths `24, 12` — `u = 48, 24`, non-2-power rungs that the prize's
ladder *excludes by construction* (the smoothness of `ℒ` forces the 2-power tower). The crystal's
symmetry group is `⟨S⟩ ⋊ \mathrm{Gal} ≅ ℤ_{256} ⋊ ℤ_{128}` — a solvable 2-group tower, the exact
opposite of sporadic symmetry. Golay/Leech/`M_{24}` structures are the exceptional objects of the
*3-smooth* world; the 2-power ladder is the systematic world. **Sporadic help is not coming, and
that is itself information: every symmetry available here is abelian-by-abelian, so representation
theory buys Fourier and nothing beyond it — consistent with every closure the program has proved.**

**Kissing/LP/packing — CLOSED at the 200-bit price.** The accident code has min `ℓ^2`-distance²
`≥ 16` (differences lie in `𝔭` with quinary alphabet; the same AM–GM applies). Universal
configuration bounds (Delsarte LP, Cohn–Elkies style) see only (cube, distance, norms) and ignore
`𝔭`-membership: their ceilings in dimension 128 are `2^{100+}` against a needed `2^{10}`. Any
technique blind to the ideal structure pays the same price as the moment/theta/LP family.

## 5. One-line costumes (named, shelved)

Supersaturation: the prize regime `1 ≪ p ≪ m^{m/2}`... `\mathbb E[N] ≪ 1` below the deterministic
emptiness ceiling — accidents as metastable droplets; `w ≥ 16` = minimum nucleus. Anderson: flat
profiles = extended states; the mixed-parity theorem = "extended states cannot localize at `p`."
Antireflection: an accident is a coating with a perfect null at one mod-`p` frequency; the polarized
floor says no ternary probe sees a dark fringe. Perfect hash: the wall = the `ω`-syndrome map hashes
the cube with `≤ 1023` collisions at `0`. Each is a restatement; none carries a bound; all are now
indexed.

## 6. Builder tickets (queued, no subagents until permitted)

1. **Tilted Monte Carlo for the tail:** importance-sample `\Pr[N ≥ k]` at `u = 32, 64` to measure the
   large-deviation exponent of the accident count — the first direct probe of the far tail the wall
   actually needs.
2. **Theta low-shell census:** count *all* `𝔭`-vectors of `ℓ^2` norm `≤ m` at small `u` vs `mN` — an
   empirical price tag on the cube-to-shell loss in route (B).
3. **Polarized-floor LP:** minimize `⟨x, x'⟩` over measured accident profiles and adversarial ternary
   filters at `u = 64` — how close to `1.0×` does the margin get as `m` grows?

## 7. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 121 (correlation closure `c(v,v') ∈ K_p∖0`; the polarized floor
`\frac1mΣx_ζx'_ζ ≥ p^{2/m}` for all nonzero ternary filters; the pointwise lag bound
`|Q(d)| ≤ (2w−p^{2/m})/2`; the pair-covariance floor); Lemma 122 (≥ 57 forced collisions at weight
16; no Sidon supports above the sparsity floor).

**Measured [M]:** `960/960` kernel membership and floor satisfaction at `u=32`; minimum margin
`1.547`.

**Priced/closed:** theta route (200 bits, = sup-vs-RMS); universal packing/LP (200 bits, ignores
`𝔭`); Golay/sporadics (wrong smoothness class — solvable tower only); Lee-BCH (one root).

**Flagged for import:** Breuillard–Varjú entropy methods on the affine-walk recasting — the single
strongest literature thread found, matching the wall's exact open/closed boundary.

**Caught in-flight:** an early derivation used `𝔭\bar𝔭 = (p)` — true in imaginary quadratic fields,
false in a degree-128 totally split field — which would have "proved" all accidents perfect. The
banked instrumentation (Thm 110 would have contradicted it instantly) flagged it before writing.

**Method note.** A brainstorm across twenty fields produced, as usual, mostly costumes — but the
discipline of pricing each one (does it see the ideal? does it reach a point? what does it cost in
bits?) sorted them fast, and one entry survived every filter and became Theorem 121 within the round.
The polarized floor is the sparsity floor's closure under the ring structure: not a reformulation
(the closed-loop theorem forbids those from gaining) but a genuinely larger family of non-invertible
inequalities, of which the old floor is the rank-one member. The pattern of productive rounds is now
stable: take an exact structure the cycle already owns, discard information in a direction the wall
does not care about, and keep the inequality.
