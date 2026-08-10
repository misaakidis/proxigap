# THE TOWER THEOREM: residue (i) is PROVED in characteristic zero, and the proof is two lines.
# **For `u = 2^κ`, a vanishing integer combination `Σx_iζ^i = 0` in `ℤ[ζ_u]` forces `x_i = x_{i+u/2}`
# — because `Φ_{2^κ}(x) = x^{u/2}+1` and the relation polynomial has degree `< u`. Hence two subsets
# of `μ_u` with equal sums differ by antipodal pairs; the sum pin IS the fold; the pairs are `μ_{u/2}`
# under `{γ,−γ} ↦ γ²`; the product pin descends to the product pin one rung down; and a character
# computation makes the descent EXACT.** Consequence, for every coset and every rung:
#
# > **`level-2 max at rung u  =  C(u/2, u/4−1)/(u/2)  =  the level-1 shell count at rung u/2`,**
# > **attained exactly on the `ψ`-lifts of the rung-`u/2` shell supports.**
#
# **THE LADDER IS THE TOWER — not an analogy, an isomorphism.** Verified to the unit: `u = 16 → 7 =
# C(8,3)/8`, `u = 32 → 715 = C(16,7)/16`, with `max = min` across all classes (the equidistribution
# is perfect, as proved). And the confounder that hid it is now named: every earlier level-2
# measurement sat at `q = 17, u = 16` where `q ≈ u`, so `C/u²` and `C/(uq)` were indistinguishable.
# Sweeping `q` at fixed `u` separates them — the measured maximum falls `32 → 9 → 7 → 7 → 7 → 7`
# across `p = 17, 97, 257, 769, 2081, 65537` and then never moves again: **the mod-`p` accident term
# `C(u,a)/(u·q)` evaporates and the char-0 tower floor is what is left.** At the prize rung
# `u = 256`, that floor is `C(128,63)/128 = 2^{117.15}` — **10.85 bits under the `2^{128}` budget,
# and 119.49 bits below the best previously provable bound `2^{236.64}`.**
#
# **Paid for with an owned correction of my own, larger than the agent's:** the full-fibre dichotomy
# of `ORCH_the_two_obligations.md` §4–§5 is SCALE-DEGENERATE. A `g`-fold forces `F ≥ u − t` full
# fibres, which is vacuous unless `u > t`; at the flagship (`t = 520191`) that holds only at `g = 2`,
# where it yields `F ≥ 4097` out of `524288` — no constraint whatever. **So residue (ii) is not a
# residue. The non-aligned sector at the flagship is the general RS list-decoding problem at radius
# `0.496`, far beyond Johnson (`0.2929`), and our rung machinery does not reach it.** What the
# machinery does prove is now stated exactly: **the ALIGNED sector of the upper half is closed.**

*Analytical round on "prove the open items". **[P]** proved this round, **[M]** machine-verified this
round (exact integer arithmetic in `ℤ[x]/(x^{u/2}+1)`, no floats), **[M-x]** the experimentalist's.
General statements first, prize instantiation after.*

---

## 1. THEOREM 4 — the locator-section identity (the exact form of every level)

Base code `𝒞 = RS[μ_u, k]`, `b := u−k−1`, coset syndrome `c ∈ 𝔽^{b+1}` (`c_m = Σ_i e_iα_i^m`,
`m = 0..b`). For `A ⊆ μ_u` write `λ^A(z) = Π_{α∈A}(z−α) = Σ_{m=0}^{|A|}λ_m z^m`.

> **Theorem 4.** Put `a := b+1−j`. An `a`-set `A` carries an error of syndrome `c` (i.e. contributes
> a codeword at agreement `≥ u−a = k+j`, *level `j`*) **iff its locator vector lies in the
> codimension-`j` subspace** `K_c := {v ∈ 𝔽^{a+1} : Σ_{m=0}^{a} v_m c_{m+i} = 0, i = 0..j−1}`.
> Equivalently `[z^{a+i}](λ^{A*}·C) = 0` for `i = 0..j−1`, `C(z) = Σc_mz^m` — the Padé/key-equation
> form. Write `N_j(c) := #{A : |A| = a, λ^A ∈ K_c} ≥ Λ_j(c)`. **[P]**

*Proof.* The syndromes of errors supported in `A` form the `a`-dimensional space `S_A` = column span
of the Vandermonde `(α^m)_{m≤b,α∈A}`; `c ∈ S_A` iff `c` annihilates `S_A^⊥`, and `S_A^⊥` is spanned
by the `j` shifts `z^i·λ^A(z)`, `i = 0..j−1` (each is orthogonal to every column, and they are
independent). ∎

*The torus, for free:* `λ_m(γA) = γ^{a−m}λ_m(A)`, so the good rotates in an orbit are the `μ_u`-roots
of the `j` polynomials `H_i(γ) = Σ_m λ_m(A)c_{m+i}γ^{a−m}` — level 1 recovers the spread theorem
(`H_0`'s support has width `spread(c)`), level `j` asks for `j` polynomials to share a root.

## 2. THEOREM 5 — the extension identity, nesting, and deep-level uniqueness

> **Theorem 5.** `B = A ⊎ {α}` satisfies the level-1 condition **iff `L_1(A) = α·L_0(A)`**, where
> `L_i(A) := Σ_mλ_m(A)c_{m+i}`. Hence a level-2 set (`L_0 = L_1 = 0`) extends by *every* `α`, a
> level-1-only set by *at most one*. Consequences: **(a)** `N_2 ≤ N_1/(u−a)`; **(b)** distinct
> level-`j` agreement sets have pairwise intersections `< k+1`, so their `(k+1)`-subsets are
> disjoint families and `N_j ≤ N_1^{sets}/C(k+j,k+1)`; **(c)** for `j > b/2` the level-`j` list has
> **exactly one** element (two errors of weight `≤ b+1−j` differ by a codeword of weight
> `≤ 2(b+1−j) < b+2 = d_min`). **[P]**

*Proof of the identity.* `λ_m(A⊎{α}) = λ_{m−1}(A) − αλ_m(A)`, so `L_0(A⊎{α}) = L_1(A) − αL_0(A)`. ∎

Theorem 5 is the honest *previous* state of residue (i): at the prize rung it gives
`N_2 ≤ 2^{243.66}/130 = 2^{236.64}`, over budget by 108.6 bits. Everything below is what replaces it.

## 3. THEOREM 6 — at most one pin is multiplicative (the second pin is forced to be the sum)

Call a condition of Theorem 4 *multiplicative* if its coefficient vector is supported in `{0,a}`: it
then reads `∏A = const`, a condition **in the group `μ_u`** (whose fibres are exactly `C(u,a)/u`, by
the product-pin theorem — the free pin), rather than in the field.

> **Theorem 6.** For `2 ≤ j ≤ a`, at most one of the `j` windows of `c` is multiplicative. If window
> `0` is, then `c_1 = … = c_{a−1} = 0`, `c_0c_a ≠ 0`, and **window `1` reads
> `Σ_{α∈A}α = c_{a+1}/c_a` — the elementary sum.** **[P]**

*Proof.* Window `i` is the vector `(c_i,…,c_{i+a})`. Multiplicativity of window `i₀` forces
`c_{i₀+1} = … = c_{i₀+a−1} = 0` with `c_{i₀}, c_{i₀+a} ≠ 0`. A second multiplicative window
`i₁ = i₀+d`, `1 ≤ d ≤ j−1 ≤ a−1`, needs `c_{i₁} = c_{i₀+d} ≠ 0` — forbidden. With window `0`
multiplicative, window `1` is `(0,…,0,c_a,c_{a+1})`, i.e. `c_aλ_{a−1} + c_{a+1}λ_a = 0`, and
`λ_{a−1} = −σ_1(A)`. ∎

**Reading.** The mechanism that was measured ("product pin free, sum pin rigid") is not a
coincidence of the extremal example: *the syndrome is one sequence, and its windows are its own
shifts*, so a second end-supported window is arithmetically impossible. **At level 2 the adversary
gets one group condition and is then forced into the field.** This is why the level-2 count carries
a `1/q` and the level-1 count does not.

## 4. THEOREM 7 — THE TOWER THEOREM

Let `u = 2^κ`, `ψ: x ↦ x²` the fold `μ_u ↠ μ_{u/2}` (fibres = antipodal pairs `{γ,−γ}`).

> **Lemma 7.1 (antipodal rigidity — the whole engine).** For `x ∈ ℤ^u`, `Σ_{i<u}x_iζ_u^i = 0` **iff
> `x_i = x_{i+u/2}` for all `i`.** **[P]**

*Proof.* The kernel of `ℤ[z]/(z^u−1) ↠ ℤ[ζ_u]` is generated by `Φ_u(z) = z^{u/2}+1`. A relation is a
polynomial `X` of degree `< u` divisible by `z^{u/2}+1`, i.e. `X = (z^{u/2}+1)Y` with `deg Y < u/2`;
comparing coefficients gives `x_i = y_i = x_{i+u/2}`. ∎
*(This is the `2`-power case of Lam–Leung, but at a prime power it needs no citation — the
cyclotomic polynomial is a binomial and the argument is one line.)*

> **Corollary 7.2 (the sum pin is the fold).** If `|A| = |A'|` and `Σ_{α∈A}α = Σ_{α∈A'}α` in `ℤ[ζ_u]`,
> then **`A∖A'` and `A'∖A` are each unions of antipodal pairs.** So the fibres of the sum map are
> the *antipodal-swap classes*. If `A` has `P₀` antipodal pairs and `A^c` has `P₁`, the fibre has
> exactly `Σ_i C(P₀,i)C(P₁,i) = C(P₀+P₁, P₀)` members, with
> `P₀+P₁ = 2P₀ + (u−2a)/2 ≤ u/2`, **equality iff `A` is fully paired, i.e. `A = ψ^{−1}(S)` is a
> lift.** **[P]**

*Proof.* Apply 7.1 to `x = 1_{A∖A'} − 1_{A'∖A} ∈ {0,±1}^u`: `x_i = x_{i+u/2}` and the two supports
are disjoint, so each is antipodally closed. The count is Vandermonde's identity; `A` has `a−2P₀`
unpaired elements whose antipodes lie in `A^c`, leaving `P₁ = (u−2a)/2 + P₀` pairs there. ∎

> **Theorem 7.3 (the tower theorem).** Let `a` be even, `P₀ = a/2` (the lifted stratum), so
> `P₁ = (u−a)/2` . Under the pair bijection `{γ,−γ} ↦ γ²` onto `μ_{u/2}`, one has
> `∏A = (−1)^{a/2}∏_{s ∈ S}s` for `A = ψ^{−1}(S)`, so **the product pin at rung `u` is the product
> pin at rung `u/2`**, and the joint (product, sum) fibre is
> `#{(Q,Q') : Q ⊆ S, Q' ⊆ S^c, |Q| = |Q'|, ∏Q = ∏Q'}`. **If `P₁` is odd this equals
> `C(u/2, a/2)/(u/2)` EXACTLY.** **[P]**

*Proof of exactness.* For a character `χ` of `μ_{u/2}` of order `d`,
`Σ_{(Q,Q')}χ(∏Q/∏Q') = Σ_i e_i(χ(S))·e_i(χ(S^c)^{−1}) = [T^0]\,Π_{s∈S}(1+Tχ(s))·Π_{s∈S^c}(1+T^{−1}χ(s)^{−1})`.
Pulling `T^{−1}χ(s)^{−1}` out of the second product turns it into
`T^{−P₁}χ(∏S^c)^{−1}Π_{s∈μ_{u/2}}(1+Tχ(s))`, and
`Π_{s∈μ_{u/2}}(1+Tχ(s)) = (1−(−T)^d)^{(u/2)/d}`, whose `T^{P₁}` coefficient vanishes unless `d | P₁`.
As `u/2` is a `2`-power, `d > 1` is even, so `P₁` odd kills **every** nontrivial character and the
distribution over `μ_{u/2}` is perfectly uniform. ∎

> **Corollary 7.4 (residue (i), char 0).** At `ρ = 1/2`, level 2 has `a = b−1 = u/2−2`, so
> `a/2 = u/4−1 = b'` (the rung-`u/2` shell parameter) and `P₁ = u/4+1` is odd for `u ≥ 16`. Hence
>
> > **`max_c N_2^{char-0}(c) = C(u/2, u/4−1)/(u/2)` — the rung-`u/2` level-1 shell count — attained
> > exactly on the `ψ`-lifts of the rung-`u/2` shell supports.** **[P]**

**Verification ledger [M]** (exact integer arithmetic in `ℤ[x]/(x^{u/2}+1)`):

| check | predicted | measured |
|---|---|---|
| `u=16`, max sum-fibre | `C(8,3) = 56` | **56** |
| `u=16`, max (product,sum) fibre | `C(8,3)/8 = 7` | **7** |
| symmetric differences antipodally closed | all | **all** (8008 subsets) |
| argmax antipodal pairs | `a/2 = 3` (fully paired ⟹ a lift) | **3** |
| `u=32`, lifted classes | `C(16,7)/16 = 715` | **715**, and `max = min` (uniform ✓) |
| `u=16` mod `p`, (product,sum) family | `C(16,6)/(16p) + 7` | `p=17: 32`, `97: 9`, `257/769/2081/65537: 7,7,7,7` |
| `u=16` mod `p`, two-consecutive-`σ` family | `→ 0` (Theorem A parity) | `p=17: 32`, then `0,0,0,0,0` |

The last row is Theorem A doing its job in public: `a = 6 = 110₂`, so `C(6,j)` is odd for
`j ∈ {0,2,4,6}`; two *consecutive* `σ`'s always include one such `j`, which cannot vanish in char 0
— so the monomial family is 100% accident and dies as soon as `p` leaves the norm-divisor list.
**The old level-2 record `32` was an accident of `q ≈ u`, and it is gone.**

## 5. PRIZE INSTANTIATION — the aligned sector closes

| quantity at rung `u = 256`, `g = 4096`, `n = 2^{20}` | value |
|---|---|
| level-1 shell (over budget — this is why `δ*` sits one step below) | `C(256,127)/256 = 2^{243.66}` |
| level-2, previous provable bound (Theorem 5(a)) | `2^{236.64}` |
| **level-2, char-0 tower floor (Theorem 7.3)** | **`C(128,63)/128 = 2^{117.15}`** |
| unconditional cap without the product pin (`C(128,64)`) | `2^{124.17}` |
| accident term `C(256,126)/(256·q)`, `log₂q = 147 / 200 / 256` | `2^{96.63}` / `2^{43.63}` / `2^{−12.37}` |
| budget `ε*|𝔽| = 2^{128}` | **margin 10.85 bits** |

The identification is exact and not a coincidence of size: `C(128,63)/128` is *also* the rung-`128`
shell count, and the rung-`128` shell words sit at the same top-scale weight `516096` as the
rung-`256` level-2 words. **The two objects the ladder note guessed were "the same" are literally
the same set of supports** — the level-2 stratum at rung `u` is the lift of the shell at rung `u/2`.

Note where the margin comes from: the accident term is `20.5` bits *below* the char-0 floor at the
field floor `2^{147}`, and negligible at `2^{256}`. **The prize's own field is large enough that the
arithmetic accidents which dominated every toy measurement are irrelevant at the flagship.**

## 6. THE OWNED CORRECTION — the full-fibre dichotomy is scale-degenerate

> **Fold-deficiency identity.** In the `g`-fold of `μ_n` (`u = n/g` fibres), a word of weight `t` has
> `a_y ≤ g−1` on every non-full fibre, so agreement `≤ n − (u−F)`, i.e. **`F ≥ u − t`.** **[P]**

The dichotomy of `ORCH_the_two_obligations.md` §4–§5 ("aligned `F ≥ ρu+2`" vs "partial credit")
therefore has content **only when `u > t`**. At the flagship `t = 520191`:

| `g` | `u` | forced `F` |
|---|---|---|
| `2` | `524288` | `4097` |
| `4` | `262144` | vacuous |
| `4096` | `256` | vacuous |

`F ≥ 4097` out of `524288` is a joint agreement `128×` below the base code's own unique-decoding
threshold — no constraint at all. **So my §5 was wrong about its own arithmetic: "partial credit" is
not a residue lemma at the flagship, it is the entire non-aligned sector.** The toy cells that
measured it were exactly the corner where the dichotomy bites (`g = 2`), and the experimentalist's
data confirms the identity rather than the lemma: at `(32,16,2)` the measured F-floor is `3`, and
`u − t = 16 − 13 = 3`. **[M-x]** Their finding stands as restated: the partial-credit sector is
populated at the annealed background (`350–420` words against annealed `334.9`, every constructed
`f` within 5%), with the structured rows (lifted shell, product-pin gap) carrying **zero** words —
a fourth independent J1 confirmation, now over the full weight range.

**Consequence for the standing.** What the rung machinery proves is the **aligned** sector:
`F ≥ ρu+2` ⟹ base level-2 (via compression-at-the-base, `ORCH_the_two_obligations.md` §4) ⟹
`≤ 2^{117.15}` by Theorem 7.3. The **non-aligned** sector at the flagship is the general list-size
question for `RS[μ_n, n/2]` at radius `0.496` — beyond the Johnson radius `0.2929` by a factor `1.7`,
annealed value `2^{−371}`, and no theorem of ours reaches it. That is the honest location of the
upper half's gap, and it is the same gap as the paper's Table 1.

## 7. Standing

**BIT-GAIN +119.49** on the aligned sector at the prize rung (`2^{236.64} → 2^{117.15}`), in char 0;
**0.0000 unconditional**, because the mod-`p` accident term is bounded only by measurement.

Scorecard movement: **residue (i) — PROVED in char 0** (Theorems 4–7), with the flagship margin
`10.85` bits and the accident term `20.5` bits below the floor at the worst admissible field.
**Residue (ii) — WITHDRAWN as posed**, replaced by the fold-deficiency identity and the honest
statement of what is left. `O2` unchanged (proved). `J2` ("the ladder is the tower") moves from
conjecture to **theorem**.

**Owned:** Theorems 4–7 with proofs; the verification ledger; the `q ≈ u` confounder that hid the
law in every prior level-2 measurement (mine included); the scale-degeneracy of my own §4–§5
dichotomy; the demotion of residue (ii) to the general problem.

**Not claimed:** (1) that the char-0 maximum is the maximum *over all syndromes* at large `q` — the
theorem computes the (product, sum) family and Theorem 6 forces that shape at level 2, but the
exhaustive sweep is dispatched, not done; (2) any bound on the mod-`p` accident term at `u = 256` —
**and I now know why our tools fail there**: valuation arguments need per-element height below
`log₂p`, and the relevant norms have height `(u/2)·log₂(2a) = 1024 ≫ 147`. What would close it is a
square-root-cancellation bound for the *symmetric-function character sum*
`e_a({ψ(β)}_{β∈μ_u})`, `ψ` a nontrivial additive character — we need `≤ 2^{128}` against a trivial
bound of `2^{251.6}` and a heuristic value of `2^{125.8}`, i.e. square-root cancellation with `2.2`
bits to spare. **Named as the missing tool: the subset-sum Gauss sum.** (3) The non-aligned sector.

**Dispatched (experimentalist, running):** the field sweep — level-2 maximum over all 3-sparse
syndrome classes at `u = 16` for `q = 97, 257, 769, 2081, 65537` (registered prediction: exactly `7`
for every `q ≥ 257`, nothing anywhere beating the lifted rung-8 shell); the same at `u = 32` for
`q = 12289, 65537` (prediction `715`, against the `151,880` measured at `q = 97` — a `200×` drop
driven purely by `q`, so a null result is unmistakable); and the accident maximum-vs-mean ratio
across the five fields, which is the only evidence available for the one thing I cannot prove.
