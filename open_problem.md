# An open problem: the ℓ∞ mass of power-sum fibers on a multiplicative subgroup

*A self-contained open problem in additive combinatorics / analytic number theory,
equivalent to the list-decodability of Reed–Solomon codes on a smooth domain above
the Johnson bound (Arnon–Boneh–Fenzi, "Open Problems in List Decoding and
Correlated Agreement", ePrint 2026/680), and to the soundness margin of FRI-based
STARK proofs. Updated 2026-07-20.*

## The problem

Let `p` be prime and `μ_s ⊆ 𝔽_p^×` the multiplicative subgroup of order `s | p−1`.
For an integer `w ≥ 1` define the **truncated power-sum map** on `m`-element
subsets,

  `E_w : \binom{μ_s}{m} → 𝔽_p^w,  E_w(M) = \big(\textstyle\sum_{a∈M} a,\ \sum_{a∈M} a^2,\ …,\ \sum_{a∈M} a^w\big),`

and its fiber counts `X_z = \#E_w^{-1}(z)`. The average fiber is
`A = \binom{s}{m}/p^w`.

> **Conjecture (smooth-domain list bound).** For all `p, s | p−1, m ≤ s` and
> `1 ≤ w ≤ m`,
> `\displaystyle \max_{z∈𝔽_p^w} X_z \ \le\ (m\,s)^{O(1)}\cdot \max\!\big(1,\ A\big).`

Equivalently: *no low-moment pattern is achieved by more than polynomially many
`m`-subsets, beyond what a uniformly random map would give.*

The interesting and open regime is a **small subgroup with several constraints**:
`s ≈ √p`, `w ≥ 2`, and `m = Θ(s)` (equivalently code dimension `k = m − w = Θ(s)`);
and one may take `s = 2^v` (the FFT/FRI-native case), which is where the
application and the cleanest structure live. There `A` can be `≪ 1` (so the bound
asserts `poly(s)`) or `≫ 1`.

## Three equivalent faces

Let `ζ` be a primitive `s`-th root of unity in `𝔽_p`. The following count the same
`X_z`, up to explicit bijection.

1. **Vanishing sums of roots of unity.** By the symmetry `E_w(ζM) = (ζ^j z_j)_j`
   every fiber is a translate of `X_0`, and
   `X_0 = \#\{M ⊆ μ_s : |M|=m,\ \sum_{a∈M} a^j = 0\ (1 ≤ j ≤ w)\}` —
   the number of weight-`m` **simultaneous vanishing sums** of `s`-th roots of
   unity in `𝔽_p`.

2. **Reed–Solomon cosets.** With `H_{j,i} = ζ^{ij}` the `w×s` Vandermonde,
   `X_z = \#\{v∈\{0,1\}^s : \mathrm{wt}(v)=m,\ Hv=z\}` — the number of
   weight-`m` binary vectors in a fixed coset of the `[s,\,s−w,\,w+1]` MDS
   Reed–Solomon code `C = \ker H`. So `\max_z X_z` is the maximum, over cosets,
   of the number of constant-weight binary words.

3. **A subgroup-curve collision count.** The dominant term reduces to
   `\sum_{A} Y_A`, `Y_A = \#\{c : \prod_{a∈A}(x−a)=c \text{ splits into } w{+}1
   \text{ roots in } μ_s\}`, and `Y_A ≤ E(A)/(w(w+1))` where
   `E(A) = \#\{(x,y)∈μ_s^2 : \prod_A(x)=\prod_A(y)\}` is the number of
   `μ_s×μ_s`-points on a plane curve of degree `w+1`.

## What is known

- **Interior (`s > w√p`).** `\max_z X_z ≤ A + \binom{w√p + m − 1}{m}`, by Weil on
  the subgroup (`|\sum_{a∈μ_s} e_p(k·φ(a))| ≤ w√p` for a degree-`≤w` phase `φ`)
  plus the Newton identity. This is `poly·A` in the deep interior.
- **Average.** `X_z = X_{ζ⋆z}`; the generic fiber averages to exactly `A`.
- **The structured configurations, now exactly counted [LEAN].** The
  `μ_d`-coset-invariant subsets (`\prod_A = x^d − c`) sit in the fiber over
  `z = 0` and number exactly `C(s/d₀, j/d₀)`, `d₀` = least divisor of `gcd(j,s)`
  exceeding `w`. Both halves are machine-checked (`Proxigap/Condensate.lean`,
  `CondensateCount.lean`), as is the **converse** for `s = 2^v`
  (`Proxigap/Converse.lean`: `p_1=…=p_w=0 ⟹ μ_d`-invariant), whose one classical
  input — Lam–Leung at the prime 2 — had to be built, mathlib having no
  vanishing-sums theory. *The converse is sharp*: it holds iff `s` is a prime
  power or squarefree with two primes, and **fails at `s = 30`**. So the 2-power
  domain is what makes the characterisation true, not merely cheap.
- **But "only these are large" is WITHDRAWN.** `condensate_rigidity.md`'s
  `Λ_max = coset count, exact to s = 42` does not survive re-running its own
  script: `argmax = 0` fails in 7 of 15 rows, and `Λ_max > X_0` at
  `(s,m) = (24,4)` and `(36,4)` where the condensate is nonzero. At the one
  configuration with `A ≳ 1` — `(40,6)`, `A = 1.50` — the max is attained off
  `z = 0` and is entirely gas-driven. `Λ_max = X_0` survives **only at `A ≪ 1`**;
  the refined form (argmax = the largest *structured sector*, at quarter/mixed
  `z ≠ 0` for `v₂`-rich primes) is what remains open.
- **Second moment.** `\sum_z X_z^2` is `poly·A^2 p^w` (annealed), provable via a
  `w`-dimensional dual character sum whose main-dominance uses that
  `\int \log|1+2\cosθ|\,dθ = 0` (Mahler measure of `1+z+z^2` is 1) and Weil.
- **Fixed `w` (any bounded number of constraints), all `m` — settled.** The joint
  energies `R_k = \#\{a∈μ_s^{2k} : \sum a_i^j = \sum b_i^j,\ j≤w\}` are
  *diagonal-exact* for `k ≤ w` (trivially: `w` power sums determine `w` points).
  Feeding the diagonal-exact 4th moment into a **tilted Littlewood–Offord / Halász
  large-deviation** bound (tilt `ε_a` to Bernoulli(`m/s`), a layer-cake on the
  resonances, then decouple `X_z·q^m(1−q)^{s−m} ≤ ρ_{\mathrm{tilt}}`) gives
  `\max_z X_z ≤ C_{w,ρ}·(p^w/s)·\max(1,A)` — hence `\mathrm{poly}(s)·\max(1,A)`
  whenever `p = \mathrm{poly}(s)`, for **every fixed `w` and code dimension
  `k = Θ(s)`**, with *no* Weil bound and *no* `√p`. So the conjecture holds up to
  `δ` within `O(1/s)` of capacity. (Also, subgroup-points-on-a-curve bounds —
  García–Voloch, Corvaja–Zannier, Makarychev–Vyugin `≪ D^3|H|^{2/3}` — give the
  bounded-`w` case independently, via face (3).)

### The current sharpest form (2026-07-19, end of Track A round)

Stepping all the way back, the open object at the seed is one elementary
counting statement:

> **Open (seed, simplest form).** For `s ≈ √p`, show
> `\#\{(a_1,a_2,a_3,b_1,b_2,b_3) ∈ μ_s^6 :\ a_1+a_2+a_3 = b_1+b_2+b_3,\ \
> a_1^2+a_2^2+a_3^2 = b_1^2+b_2^2+b_3^2\}\ =\ (6+o(1))\,s^3` —
> i.e. the quadratic Vinogradov count `R_3` on a subgroup of square-root
> size is **diagonal-only**. Best published: `R_3 ≪ s^{4−1/9}`
> (Mansfield–Mudgal). Best provable from this corpus: `R_3 ≪ s^{11/3}`
> (the conic route, `notes/layer2_conic_route.md`: ordered fibers are
> `μ_s^2`-points on an explicit conic pencil; degree-2 toric-point bound).
> Truth (measured extensively): `6s^3` — and the measured gas-fiber max is
> **O(1)** (6–12, flat across all domains), so the seed reduces to one
> concrete toric statement: *nondegenerate conics of the pencil meet the
> `μ_s×μ_s` grid in `O(1)` points* (degenerate locus fully classified:
> `σ = q = 0` only).

**Three structural facts added 2026-07-20**, which change how this seed should be
read:

1. **`w = 2` is the base of a tower, not a slice.** The 2-adic fold `a ↦ a²`
   descends `w = Θ(n)` to `w = 2` in `log n` rungs
   (`notes/targetE_w2_to_wn_transfer.md`). Stress-tested: the bottom rung
   contracts the excess by **16–110×** (favourable), but rungs above it are
   *untestable* — informativeness needs `κ > w`, so a chain topped at `w = 2^j`
   needs `κ > 2^j` (`notes/fold_rung_stresstest.md`). The collapse rests on one
   measured rung plus an overdetermination heuristic.
2. **The list-track and fold-track cores are one object.** Target E's
   signed-root Littlewood–Offord bound **is** direction (b)'s `δ_N` at `κ = 3`
   — same atoms, alphabet, conditioning, diagonal exclusion
   (`notes/targetE_is_deltaN.md`). And Target E needs a bound `√p` *weaker* than
   `δ_N ≤ o(1)`.
3. **The seed's excess is a cubic-pencil count, with three attack classes proved
   closed.** `R_3 − D_3` is carried by degenerate `(u,v)` where
   `g_{u,v}(r) = r³ − ur² + vr` takes two values three times each on `μ_s`.
   Proved obstructions: Weil/exponential-sum is lossy (`max|P| ≤ 2√p` gives
   `R_3 ≤ 16s⁵`, so improvement *is* (V)); no subgroup descent; no archimedean
   height gap (`N(x) ≤ 6^{s/2}` too weak — equivalently, the density of primes
   admitting accidental completions rises to `61%` by `n = 64`,
   `notes/deltaN_finiteness.md`).

Everything else at the seed is now proved. The two-layer decomposition
(`notes/brainstorm3_two_layers.md`) writes `R_3` as an average of `∼d^5`
twisted class sums `F(J;J')`, and:

| claim | status |
|---|---|
| **Layer 1** (every non-paired class): `\|F(J;J')\| ≤ C\,p^{5/2}`, `C` absolute, **uniform in the twist order `d`**; and the constant is now **explicit, `C(κ) ≤ 4^κ`** (Euler–Poincaré on `𝔾_m`: `rank(𝓣)=4^κ`, `Swan_∞=0`, `Swan_0 ≤ rank`; `notes/layer1_explicit_C0.md`) | **[THM]** — FKM Prop 1.1 (conductor-only constants) + the monodromy package: each twist sheaf `𝓕_j` irreducible with `G_{\mathrm{geom}} ⊇ SL_2`, pairwise twist-distinct, `\det = \mathrm{Kummer}(j)⊗L_{ψ(−1/4t)}` (`notes/a0_monodromy_family.md`, `a0_closures.md`; base cases `first_class_theorem.md`, `rank2_p1mod8_closure.md`) |
| Twist Gram **(G)**, B2_weak (`d ≤ p^{1/4−ε}`), B2_MM | **[THM]** (`notes/theorem_G_tame.md`; Mansfield–Mudgal) |
| **Layer 2**: square-root cancellation of the class values *across* the twist coset (equivalently `R_3 = (1+o(1))(D_3+N_3)` at `d ∼ √p`) | **[OPEN]** — *the* open object. Measured: class phases equidistribute (all low harmonics at `1/\sqrt N`), and are **not** Gauss-monomial-shaped — genuine mixing (`experiments/class_phase_equidistribution.py`) |
| A3 (all `k`), then `w = Θ(s)` | **[OPEN]** after seed — the full-prize layers above the seed |

*(A technical footnote so it doesn't distract: the Layer-1 theorem carries a
hypothesis `p ≥ 7` — an artifact of excluding the exceptional finite
monodromy groups `A_4, S_4, A_5`, whose orders `12/24/60` have no prime
factor `≥ 7`. All parameters of interest have `p ≥ 2^{31}`; the hypothesis
is vacuous in practice.)*

**What a Layer-2 proof must look like.** Per-class bounds summed blindly
over the coset are exactly `√p` short. The class values must cancel like
random unit vectors — which they measurably do — and the statement is a
quantitative equidistribution over a coset of size `∼ √p` of the character
group, **jointly** in six twist slots: a Convolution-and-Equidistribution-
type question (Katz AM-180 shape) in the asymptotic `d → ∞`, where the
growing parameter *helps*. See the boxed "Layer-2 problem" in
`monodromy_w2_problem.md`; lit sweeps #16 confirm no packaged theorem
exists ([NOT FOUND] in all strands: effective C&E on cosets, FKM twist
averages, order-`d` large sieve, Mellin mixing).

## Where the difficulty actually lives

The recurring `p^{w/2}` "`√q` wall" is an artifact of the **assembler**, not of the
arithmetic. Cauchy–Schwarz (energy `→` ℓ∞) loses `p^{w/2}`; but the energies are
diagonal-exact at low order (above), and the large-deviation assembler (Halász)
does not pay that loss — which is why fixed `w` closes. What remains open is the
regime where the *number of constraints grows*, `w = ηs` with `η = Θ(1)` (a
constant gap `η` below capacity — the bulk of the above-Johnson zone). There the
tilted-Halász prefactor `p^w` is super-polynomial, and the layer-cake needs the
**higher joint energies `R_k` for `k > w`**, where diagonal-exactness fails and the
*accidental* (characteristic-`p`, non-coset) coincidences first appear.

> **The crux is therefore a subgroup higher-energy estimate:** bound
> `R_k = \#\{a∈μ_s^{2k} : \sum a_i^j=\sum b_i^j\ (j≤w)\}` for `k > w` — after
> removing the structural (Lam–Leung/Sivek coset) family — closely enough that the
> Halász layer-cake still returns `\mathrm{poly}·\max(1,A)` at `w = Θ(s)`.

At the first cohomological stratum (`w=2`, `k=3`, `s\sim\sqrt p`) this is exactly
**B2_assemble** above: need \(R_3=(1+o(1))(D_3+N_3)\), where Mudgal–Mansfield
already give the weaker \(R_3\ll s^{4-1/9}\). The twist-Gram theorem (G) is
proved and useful for medium \(d\), but the prize seed is Vinogradov, not Gram.

*(Caveat added 2026-07-20: the two-fluid "structural + accidental" split is a
char-0 lifting convention, not a canonical decomposition. Over `𝔽_p` the halves
give only `X_0 ≥ C(s/d₀,j/d₀)`; equality is a small-`λ` phenomenon and fails once
the gas populates the fiber — e.g. `(s,j,w) = (32,6,2)` has condensate `0` but
`X_0 = 64` at `p = 193` and `32` at `p = 449`.)*

This is Vinogradov / Bourgain–Chang / Wooley territory (mean values and additive
energies of subgroups), not a rigidity barrier. It is genuinely open at
`w = Θ(s)` — the higher subgroup energies at this scale are [NOT FOUND] in the
literature — but it is a *specific, studied kind* of question, and the "second
moment is not enough" difficulty is now understood as the price of the wrong
assembler rather than an intrinsic ℓ∞ obstruction.

*(Aside: the multiplicative fold `x ↦ x²` — which underlies the subgroup tower and
FRI — reduces a curve's degree only when the curve is already fold-invariant, i.e.
exactly on the condensate `\prod_A = f(x²)`; so the fold-based Stepanov route is
blind to the generic "gas". This is why the correct assembler is Halász, which uses
the diagonal-exact energy directly and never forms the fold-sensitive curve.)*

## Entry points

- **Sharpen \(J_3(\mu_s)\)** past Mudgal \(s^{4-1/9}\) toward \(s^{3+\varepsilon}\)
  (character sums / additive structure — not naive MM incidence: \(E_\times(\mu_s)\)
  is maximal). Packaged: `notes/live_routes_B2.md`.
- **Joint monodromy / Larsen for the twist family** \(\{T_j\}\): one theorem
  gives all \(R_k\) (A3-mono). See `monodromy_w2_problem.md`.
- **Poly-slack:** fixed-\(w\) Halász already needs only \(R_2\); growing \(w\)
  needs near-sharp \(R_k\). Schema in `live_routes_B2.md`.
- **Prove `E(A) ≤ C(w)` for a *fixed generic* `A` at `s ≈ √p`** by a two-variable
  Stepanov argument, identifying precisely the degenerate locus (`\prod_A = x^{w+1}
  − c`) that must be excluded. This settles bounded `w` cleanly and isolates the
  condensate.
- **Count the accidental (characteristic-`p`) vanishing sums** — those that vanish
  mod `p` but not over `ℚ` — and show they are annealed after removing the
  Lam–Leung/Sivek structural family. This is face (1) of the problem. *Status
  2026-07-20:* the char-0 side is now settled — over `ℤ[ζ_{2^v}]` a signed sum
  vanishes **iff** antipodally paired (`Proxigap/ConverseBase.lean`), so the
  accidental count is exactly `X_0` minus an explicitly known baseline. The
  `z = 0` fiber further stratifies by stabiliser, each stratum being *the same
  problem one fold down*: `X(0) = ∑_{e∣gcd(j,s)} T(s/e, j/e, ⌊w/e⌋)`
  (`notes/zero_fiber_recursion.md`). The `e = 1` stratum does not reduce — it is
  the open part.
- **Bounded-height Reed–Solomon codewords.** Bound `|C ∩ \{−1,0,1\}^s|` *by weight*
  (face (2)): the maximum number of weight-`m` ternary vectors in a coset. Even the
  unweighted count `|C ∩ \{−1,0,1\}^s| ∼ 3^s/p^w` is provable by the dual character
  sum; the weight-resolved maximum is the open piece.

Pointers in this repo: `notes/live_routes_B2.md`, `notes/program_frame_680_G.md`,
`notes/theorem_G_tame.md`, `notes/prove_B2_assemble.md`, `notes/boneh_to_gram.md`,
`notes/CORPUS.md`.

## Scope

The Johnson bound is proved unconditionally, so this problem is *not* about the
soundness of currently deployed proximity tests; it is the barrier to pushing
Reed–Solomon list decoding — and hence FRI/STIR/WHIR rate — from the Johnson bound
up to capacity on a worst-case smooth domain. A positive answer would resolve the
list-decoding challenge of ePrint 2026/680 for smooth domains; a
counterexample (a genuinely accidental, non-coset family of `n^{Ω(1)}` vanishing
sums) would refute it and locate the true list-decoding radius.
