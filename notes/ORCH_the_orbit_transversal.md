# **UPDATE (214e043, adjudicated in `ORCH_the_pair_lemma_splits.md`): §5's PAIRS ≤ MISSES is
# REFUTED on RAW subset counts (evaluation pin: 4290 pairs, 0 misses) — the level-EXACT form stated
# here survives, untested; the raw/exact conflation in the dispatch was the orchestrator's error.
# The product pin is measured as a perfect transversal (m_O ≡ 1 on all 715 orbits at u=16).**
#
# THE ORBIT TRANSVERSAL: attacking the momentum-shell upper bound. Three structural theorems, each
# machine-verified, and the conjecture reduces to ONE named statement. **(1) The incidence identity**
# `N(c) = Σ_w C(a_w, a)` explains both measured anomalies in one line (`21 = 1 word × C(7,5)`;
# `7 = 7 words × 1`). **(2) The stem dichotomy**: completing a `(b−1)`-stem is Möbius-linear in the
# new element — every non-degenerate stem has AT MOST ONE good completion — giving the unconditional
# partial bound **`N₁(c) ≤ C(u,b)/(u−b+1) ≈ (1/ρ)·C(u,b)/u` for every syndrome without degenerate
# stems** (gap syndromes provably have none): within ONE BIT of the conjecture at `ρ = 1/2` for that
# class. **(3) The orbit decomposition**: the torus `μ_u` acts FREELY on the `C(u,b)` split locators
# (`b` odd — the same parity that made the shell count exact), `N(H) = Σ_O m_O` with
# **`m_O = #μ_u-roots of the sparse polynomial `P_B(γ) = Σ_i h_iλ_i(B)γ^i − t``**, and the measured
# profiles are exact: product pin ⟹ `m_O ≡ 1` (perfect transversal), evaluation pin ⟹ `m_O ≡ b`.
# **The extremality of the product pin has a two-part mechanism, one part corrected by measurement
# THIS round: `σ_d` is the unique symmetric function that is GROUP-VALUED (products of units of `μ_u`
# stay in `μ_u`), so its candidate root never leaves the group — sum-type pins at `j < d` scatter
# into `𝔽_p` and miss most orbits (measured: 4 of 7).** The conjecture is now: **pairs ≤ misses** on
# the level-exact strata — the Pair Lemma.

*Analytical round on the upper half. All claims marked **[P]** are proved below; **[M]** verified by
machine at `(u,b,p) = (8,3,17)` this round; **[corrected]** marks a claim of mine that the same
round's measurement refuted and repaired. No agents dispatched (experimentalist mid-brief); queue
at the end.*

---

## 0. SETUP

`𝒞 = RS[𝔽_p, μ_u, k]`, `a := k+1`, `b := u−k−1` (odd). Syndrome `c = (c_1..c_{b+1}) ≠ 0`,
`C(z) = Σ c_t z^t`. For `B ⊂ μ_u`, `Λ_B(z) := ∏_{β∈B}(1−βz) = Σ_i λ_i(B) z^i`,
`λ_i = (−1)^iσ_i(B)`, `λ_0 = 1`. Level-1 condition: `φ_c(B) := [z^{b+1}](C·Λ_B) = 0` — an affine
hyperplane `H = (h, t)` on the coefficients (`h_i = c_{b+1−i}`, `t = −c_{b+1}`).
`N(c) := #{|B| = b : φ_c(B) = 0}`. The target: `Λ(f) ≤ C(u,b)/u` (the momentum-shell conjecture),
verified exhaustively at `u = 8`.

## 1. THE INCIDENCE IDENTITY — both anomalies in one line

Every good `B` yields the word `w = interp(f|_{B^c})`, and conversely every `a`-subset of a word's
agreement set `Agr(w)` yields a good complement. So

> **`N(c) = Σ_{w ∈ list} C(a_w, a)`,** `a_w := |Agr(w)|`. **[P]**

The weight-1-error syndrome at `(8,3)`: one word with `a_w = 7`, `N = C(7,5) = 21` ✓ the measured
`21`. The product pin: seven words, all `a_w = a` (level-exactness proved in
`ORCH_the_product_pin.md`), `N = 7` ✓. **The raw hyperplane count is NOT the right object — the
word count is — and the discrepancy is exactly the agreement-excess multiplicity `C(a_w, a)`.**

## 2. THE STEM DICHOTOMY — a one-bit-from-sharp partial theorem

For a stem `E` (`|E| = b−1`) and completion `β`: `Λ_{E∪{β}} = Λ_E·(1−βz)`, so
`φ_c(E∪{β}) = A(E) − β·B(E)` with `A(E) := [z^{b+1}](CΛ_E)`, `B(E) := [z^b](CΛ_E)` —
**goodness of the completion is affine-linear in `β`.** **[P]** Hence:

- if `(A,B)(E) ≠ (0,0)`: at most ONE good completion (`β = A/B`, if it lies in `μ_u∖E`);
- if `(A,B)(E) = (0,0)` (*degenerate stem*): ALL completions are good.

Two good sets share a stem only if it is degenerate, so the stems of degenerate-stem-free good sets
are pairwise distinct: **[P]**

> **`N₁(c) ≤ C(u,b−1)/b + W₂(c)·(u−b+1)`** where `W₂` = #degenerate stems (= the level-2 stratum),
> and for any `c` with `W₂ = 0`: **`N₁(c) ≤ C(u,b−1)/b = C(u,b)/(u−b+1)`.**

Gap syndromes have `W₂ = 0` (`[z^{b+1}](CΛ_E) = c_{b+1} ≠ 0` identically since `σ_b(E) = 0` for
`|E| = b−1`) **[P]** — so for the entire gap class the bound holds unconditionally, and at `ρ = 1/2`
it is `2·C(u,b)/u`: **one bit above the conjectured sharp value, and utterly harmless to the `δ*`
crossing.** The recursion in `W_j` compounds a factor `(u−b+j)` per level and is useless unrolled
**[P — and honestly flagged]**; the degenerate strata need the orbit tool instead.

## 3. THE ORBIT DECOMPOSITION — the conjecture's native coordinates

The torus acts by `B ↦ γB`, i.e. `Λ_B(z) ↦ Λ_B(γz)`, `λ_i ↦ γ^iλ_i`. Stabilizers are trivial:
`γB = B` forces `|⟨γ⟩|` (a `2`-power) to divide `|B| = b` (odd). So **the action is FREE and there
are exactly `C(u,b)/u` orbits — the shell count is Burnside on a free action, and the product pin
picks one point per orbit.** **[P]** For any hyperplane `(h,t)`:

> **`N(H) = Σ_orbits m_O`, `m_O = #{γ ∈ μ_u : P_B(γ) = 0}`, `P_B(γ) := Σ_{i=1}^{b} h_iλ_i(B)·γ^i − t`**
> — the number of `μ_u`-roots of a polynomial whose sparsity is the sparsity of `h`. **[P]**

Exact consequences, all machine-verified this round: **[M]**

| pin | `P_B(γ)` | `m_O` profile at `(8,3)` | `N` |
|---|---|---|---|
| product (`h = e_b`, `t ∈ ±μ_u`) | `h_bλ_b γ^b − t` | `1,1,1,1,1,1,1` | `7 = C(u,b)/u` |
| evaluation at `x₀` (`h_i = x₀^{−i}`) | `Λ_B(x₀^{−1}γ)` | `3,3,3,3,3,3,3` | `21 = b·C(u,b)/u` |
| sum (`h = e_1`) | `h_1λ_1 γ − t` | mixed `0/1` | `4` |

- **Full-orbit criterion.** An orbit lies entirely in `H` iff `t = 0` and `h_iλ_i(B) = 0` for all
  `i ≥ 1` (the characters `γ^i` are independent) — i.e. `h` supported where `λ(B)` vanishes. Since
  `λ_0 = 1` and `λ_b = ±∏B ≠ 0` always, full orbits require `h_b = 0` and live on Lam–Leung-type
  vanishing strata — thin. **[P]**
- **The evaluation accounting.** `h_i = x₀^{−i}` makes `P_B` the locator itself: `m_O ≡ b`, and the
  incidence identity shows all `b·C(u,b)/u` subsets collapse to ONE word (`a_w = u−1`). The two
  extreme hyperplane types — maximally sparse and maximally smooth `h` — are both exactly solvable
  and bracket the behaviour. **[P, M]**

## 4. THE UNIQUENESS MECHANISM — corrected by this round's measurement

The transversality of the product pin needs TWO properties:

1. **One root per orbit:** `P_B(γ) = h_bλ_bγ^b − t` has `gcd(b,u) = 1` roots in `𝔽̄`, and `b` odd,
   `u` a `2`-power gives exactly one — the same parity coincidence as the equidistribution count.
2. **The root is IN the group:** `γ^b = t/(h_bλ_b)` is solvable in `μ_u` iff `t/(h_bλ_b) ∈ μ_u` —
   and `λ_b = ±∏B ∈ ±μ_u` ALWAYS, so a `t ∈ ±h_b·μ_u` catches every orbit.

**[corrected]** I claimed mid-round that every odd-`j` `σ_j`-pin is near-extremal by property 1.
The measurement refuted it: the sum pin scores `4`, not `7 − Z_1/u = 7`. The repair is property 2:
for `j < b`, `λ_j(B)` is a SUM of roots of unity — scattered in `𝔽_p`, almost never a `μ_u`-multiple
of `t` — so the unique candidate root falls OUTSIDE the group and the orbit is MISSED.

> **`σ_b` — the product — is the unique symmetric function of the roots that is GROUP-VALUED.**
> That, plus `gcd(b,u) = 1`, is the whole mechanism: group-valued ⟹ no missed orbits; coprime
> degree ⟹ no doubled orbits. Every other pin loses on one side or the other: `j < b` misses
> (values leave the group), `j` even doubles or empties (`gcd > 1`), dense `h` pays multiplicity
> that the incidence identity converts into agreement excess, not new words.

## 5. THE REDUCTION — what is left to prove

For level-exact strata the multiplicity is `1`, so the word count obeys the orbit bound directly:

> **`Λ_level-1-exact ≤ (#orbits hit) + (#same-orbit pairs) ≤ C(u,b)/u + Σ_{γ≠1} #{B : B, γB both good}`.**
> **[P]** The momentum-shell conjecture (level-1) is exactly: **PAIRS ≤ MISSES.**

**The Pair Lemma (the new single target).** For every `(h,t)` and `γ ≠ 1`: `B` and `γB` both good
subtracts to the homogeneous difference condition `Σ_i h_i(γ^i − 1)λ_i(B) = 0`, whose top
coefficient `h_b(γ^b − 1)` survives whenever `h_b ≠ 0` (again `gcd(b,u) = 1`). So pairs live on
proper homogeneous hyperplane sections with a guaranteed live top frequency — the same object one
level of structure down. Conjecture: `Σ_{γ≠1} pairs_γ ≤ Σ misses`, verified exhaustively at
`u = 8` (the global max over ALL `82817` syndromes equals `#orbits`). Deeper strata: the same orbit
argument applies at each level with `C(u, b+1−j)/u` orbits, and `Σ_j C(u,b+1−j)/u ≤ poly(u)·C(u,b)/u`
— **a poly(`u`)-lossy shell bound moves the `δ*` crossing by `O(log u)` bits, i.e. by nothing: for
the prize, PAIRS ≤ MISSES up to poly(`u`) is enough.** **[P — the reduction; the Lemma itself open]**

Honest flags: the prime-cyclic uncertainty principle (Chebotarev/Tao) is NOT available — `u` is a
`2`-power, and sparse polynomials on composite cyclic groups can have many roots (`2`-sparse can hit
`u/2`); any proof of the Pair Lemma must route through the `gcd` filtration of frequencies, which is
the fold tower yet again. And the stem and orbit tools are complementary: stems control
degenerate-free syndromes (§2, one bit from sharp), orbits control the structured ones (§3–4); the
missing piece is their composition on the degenerate strata.

## 6. Standing

**BIT-GAIN 0.0000.** No banked bound moves. The upper half acquires: the incidence identity; the
stem dichotomy with an unconditional factor-`1/ρ` bound on the stem-free class (one bit from sharp
at `ρ = 1/2`, and the entire gap class is in it); the free-action orbit decomposition with the exact
`m_O` formula and three exactly-solved pin types; the corrected two-part uniqueness mechanism
(group-valued + coprime — `σ_b` is the only symmetric function with both); and the reduction of the
momentum-shell conjecture to **PAIRS ≤ MISSES**, with poly-loss sufficing for `δ*`.

Owned: everything marked **[P]**; the mid-round false claim about odd-`j` pins, caught and repaired
by measurement within the hour. **Not claimed:** the Pair Lemma; the composition on degenerate
strata; sharpness of any partial bound; anything at levels `j ≥ 2` beyond the counting skeleton.

**Queued (no new agents):** the idle reasoner gets the Pair Lemma as a self-contained problem (with
the difference-hyperplane observation and the `u = 8` exhaustive as ground truth); the
experimentalist — after its current brief — gets the pairs/misses tables at `u = 16` for random,
sparse, and evaluation-type `h`, and the `W₂`-census (are degenerate stems EVER nonzero off the
weight-`≤ b−1`-error strata?).
