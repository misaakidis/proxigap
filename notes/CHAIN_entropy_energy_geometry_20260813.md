# THE CHAIN — entropy, energy, and the geometry of one morphism
**2026-08-13.** Continuation of `AG_MACHINERY`. A proof *shape*, written as elementary
mathematics. Not a theorem. The claim is that the prize is not three problems (geometry,
energy, entropy) but **one morphism’s three numbers**, and that the argument which bounds
the kernel is a two-case estimate on the occupancy entropy of that morphism’s source.

The additive-energy identity already in Lean (`Proxigap/EnergyIdentity.lean`, 0 `sorry`)
is the chain at its smallest cell. What follows is the lift, the logarithm, and the
fold as a chain rule.

---

## 0. The sentence

A configuration `A ⊂ μ_n` has an **occupancy entropy** along the Kummer tower (how mixed
its fibres are). The moment map `Φ_h` is `h log p` bits of constraint, once it mixes.
The kernel of `Φ_h` is therefore empty of residual points whenever leftover entropy is
negative, and is crystal whenever occupancy entropy is zero. The open statement is that
there is **no intermediate-entropy residual** — no configuration that is mixed enough to
escape Theorem A, and concentrated enough to escape mixing. That statement is the
fold-balance lemma, and it is an energy estimate. The sandwich `max(crystal, annealed)`
is the variational principle for the same two extremes.

---

## 1. One morphism, three numbers  **[DEF]**

Let `C = C_{n,j}` be the configuration scheme of `AG_MACHINERY` §1: finite étale over
`S = Spec ℤ[1/n]`, rank `C(n,j)`. Let

```text
    Φ = Φ_h :  C  →  𝔸^h_S
```

be the moment morphism. Write `X` for a split fibre `C(𝔽_p)` (so `|X| = C(n,j)`), and
`Y = 𝔽_p^h` (so `|Y| = p^h`). Three integers:

| number | scheme | logarithm (nats) | name in the corpus |
|---|---|---|---|
| `|X|` | source | `S := log C(n,j) ≈ n H₂(δ)` | source entropy |
| `|Y|` | target | `T := h log p` | target entropy |
| `|X ×_Φ X|` | fibre product `ℰ` | `log R`, `R = Σ_v f(v)²` | **energy** |

The kernel count is a fourth integer `N = |𝒯(𝔽_p)| = f(0)`, which is *not* independent:
it is the fibre of `Φ` over the origin. The prize is a bound on `N`. Energy `R` is the
sum of squares of *all* fibres. Entropy `S, T` are the logs of the two ranks.

Cauchy–Schwarz gives `N ≤ √R`, which is the wrong inequality (it turns annealed
`C/p^h` into `C/p^{h/2}`). Energy does not bound the kernel by CS. Energy bounds the
kernel by **certifying mixing**: if the pushforward is equidistributed off crystal
directions, then `N = N_cryst + C(n,j)/p^h + o(·)`, which *is* the prize. Equidistribution
is the statement that the collision entropy of `Φ_* Unif(X)` equals `min(S, T)`.

So: geometry names `Φ`, `𝒯`, `ℰ`; energy is the rank of `ℰ`; entropy is the log; the
theorem is mixing of `Φ` off a computed closed set.

---

## 2. The energy identity, lifted from four-tuples  **[ELEM]**

The Lean identity is the case `h = 1`, unordered 2-sets viewed as ordered 4-tuples:

```text
    E⁺(μ_n)  =  3n² − 3n  +  n · T_acc
             =  forced floor     +  gas.
```

The floor is the `M = 2` crystal (antipodes). `T_acc` is residual. This *is* the
sandwich at the addition grid (`AG_KNOTS` §3: `E⁺ = trivial + crystal + gas`,
measured). The lift to general `(j,h)` is an exact combinatorial partition of the
fibre product, not a conjecture.

> **Lemma E (exchange decomposition).**  **[ELEM]**
> Every pair `(A, A') ∈ X × X` with `Φ(A) = Φ(A')` decomposes uniquely as
> ```text
>     A  = K ∪ U,     A' = K ∪ V,     U ∩ V = ∅,     |U| = |V| = m,
> ```
> with `K = A ∩ A'` and `Φ_h(U) = Φ_h(V)`. Hence
> ```text
>     R  =  Σ_{m=0}^{min(j, n−j)}  Mult(n; m, m, j−m, n−2m−(j−m)) · Q_h(m),
> ```
> where `Mult` is the multinomial (choose disjoint `U, V, K` in the complement) and
> `Q_h(m)` is the probability — or the normalised count — that two disjoint `m`-sets
> have the same first `h` power sums.
>
> The `m = 0` term is the diagonal: `Q` is 1, contribution `C(n,j)`.
> The terms in which `U, V` are unions of the same `μ_M`-cosets, `M > h`, are the
> **crystal energy** `R_cryst`. Everything else is **residual energy** `R_res`.
> ```text
>     R  =  C(n,j)  +  R_cryst  +  R_res.
> ```

This is the same split as `T = T_triv + T_acc`, with `m` playing the role of the
exchange size. For `h = 1` and `m = 2`, `Q_1(2)` *is* additive energy of `H` (two
disjoint pairs with the same sum), and Lemma E specialises to the Lean identity
up to the usual ordered/unordered and scaling factors.

**What the identity gives for free.**

- `R_cryst` is a function of the crystal census (Theorem A + rungs). It is
  `p`-independent. Intensive: it is a polynomial in `C(n/M, j/M)`.
- `R_res = 0` over `ℚ̄` (Theorem A: the only matching `m`-sets with equal moments
  and `m` small are crystal). Over `𝔽_p` it is the gas.
- The kernel `N = f(0)` is the `v = 0` slice, not the sum of squares. Lemma E does
  not bound `N`. It names the term that must be bounded: `Q_h(m)` for residual
  exchanges.

**Recursion in `j`.** Matching at scale `j` is kernel-equality at scales `m ≤ j`.
The second moment of `Φ` on weight `j` is assembled from first-moment coincidences
at smaller weight. This is why the `h = 1`, `m = 2` cell (additive energy) is not
a side calculation: it is the base of the recursion. Higher `h` is the same
recursion with more equations on `(U, V)`.

---

## 3. Entropy is the logarithm of Lemma E  **[DEF]**

Write `H₂` for binary entropy. Stirling:

```text
    S  = log C(n,j)           = n H₂(δ) + O(log n),     δ = j/n,
    T  = h log p,
    K  = log N_cryst          = (n/M) H₂(δ_M) + O(log n)   at a crystal rung.
```

The annealed kernel prediction is `exp(S − T)`. The crystal kernel is `exp(K)`.
The sandwich conjecture (`DELTA_SANDWICH`) is

```text
    log N  =  max(K, S − T)  +  O(log n).
```

That is not two competing bounds. It is the statement that **`N` is dominated by
whichever of two measures on `X` puts more mass on `ker Φ`:**

| measure | what it is | mass on `ker Φ` |
|---|---|---|
| **crystal** | uniform on Kummer pullbacks `C_{n/M, j/M}` | `exp(K)` |
| **uniform / gas** | uniform on all of `X`, pushed by a mixing `Φ` | `exp(S − T)` |

A mixture of two measures has total kernel mass the *sum*, hence log-asymptotically
the *max*. The variational principle is elementary. What is not elementary is that
these are the only two measures that contribute — i.e. that there is no third
family of configurations, of intermediate entropy, on which `Φ` vanishes for a
geometric reason other than Kummer.

That “no third family” is the content of Theorem A over `ℚ`, of Leitner/Laurent
in the qualitative AG, and of fold-balance in the quantitative count.

---

## 4. Occupancy entropy — the tree, not the subset  **[DEF]**

The Kummer tower `μ_n → μ_{n/2} → ⋯ → μ_1` is a binary tree of depth `b` on the
exponents. A subset `A` assigns to each ball of level `ℓ` (a coset of `μ_{2^ℓ}`)
an occupancy `k ∈ {0, 1, …, 2^ℓ}`. The number of configurations with a given
occupancy tuple `(k_α)` is `Π_α C(2^ℓ, k_α)`, so define the **level-`ℓ` occupancy
entropy**

```text
    Σ_ℓ(A)  :=  Σ_α  log C(2^ℓ, k_α(A))   ≈   Σ_α  2^ℓ · H₂(k_α / 2^ℓ).
```

This is the Shannon entropy of the fibre-occupancy process, and it is exact (a
log-count), not a heuristic.

> **Lemma Z (crystal = zero occupancy entropy).**  **[PROVED, Theorem A restated]**
> `A` is a union of `μ_M`-cosets iff every level-`ℓ` occupancy with `2^ℓ ≤ M` is
> in `{0, M}`. In that case `H₂(0) = H₂(1) = 0`, so `Σ_ℓ(A) = 0` for all
> `2^ℓ ≤ M`. Conversely, `Σ_ℓ(A) = 0` at level `ℓ` iff `A` is a union of
> level-`ℓ` balls. Theorem A says: `Φ_h(A) = 0` in characteristic 0 iff
> `Σ_ℓ(A) = 0` for `2^ℓ > h` (i.e. `A` is clopen at a scale coarser than the
> gap). The zero-entropy locus of the occupancy process *is* the crystal.

> **Lemma M (maxent of a typical subset).**  **[ELEM]**
> A uniformly random `A` of size `j` has, with probability `1 − exp(−Ω(n))`,
> occupancies `k_α = δ · 2^ℓ + O(√(2^ℓ log n))` at every level `ℓ = o(log n)`,
> and `Σ_ℓ(A) = n H₂(δ) + O(√(n log n))`. Typical configurations are maxent.
> Their signed folds satisfy `‖ε^{(ℓ)}‖² ≍ n / 2^ℓ` — this is the *typical*
> case of fold-balance, and it is a binomial computation, not an open lemma.

Residual solutions, if they exist, are configurations with `Φ_h(A) = 0` and
`Σ_ℓ(A) > 0` at every crystal-eligible level. They live somewhere between Lemma Z
and Lemma M. The question is where.

---

## 5. The two-case argument  **[the chain]**

Fix `(n, j, h)` on the open strip: `S < T` (so annealed `exp(S−T) < 1`) and
height at `ℓ = 0` does not bite (`δ_B < δ < r_E`). Split residual configurations
by occupancy entropy at a level `ℓ` to be chosen.

**Case Low.** `Σ_ℓ(A)` is small — `A` is almost a union of level-`ℓ` balls, plus
a defect of size `s_ℓ ≪ n / 2^ℓ`.

Then `A = [2^ℓ]^{−1}(B) Δ D` with `|D|` small. The pullback is crystal for
`h < 2^ℓ` (Proposition A). The gap equations on `A` become gap equations on the
defect `D`, of the same `h` (or `h' ≈ h`) and much smaller support. This is a
lower-`j` instance, or a height instance: Theorem B′ on the defect has
`s ← s_ℓ` small, so `h · b > (n_ℓ/2) log s_ℓ` *bites* (the RHS dropped). Low
occupancy entropy is the **height-friendly** case. If the defect is empty, `A`
was crystal and was already deleted.

**Case High.** `Σ_ℓ(A)` is close to maxent — `A` looks like a typical subset at
level `ℓ`. Then `Φ_h` on this family is a polynomial map from a set of entropy
`≈ n H₂(δ)` to a group of entropy `T`. If it *mixes* (collision entropy of the
pushforward `≈ min(S, T)`), the expected kernel in this family is `exp(S − T) < 1`
on the strip, hence empty after deleting `n^{O(1)}` annealed points.

High occupancy entropy is the **energy-friendly** case. Mixing is certified by
bounding `R_res` (Lemma E), which at the base `m = 2, h = 1` is additive energy
of a multiplicative subgroup, which is Stepanov / Garcia–Voloch / HBK, which
*does* survive `ε = 0.078`. At higher `h` it is the folded Vinogradov system on
`J_{ℓ,s}` (`AG_MACHINERY` §6–8).

**The gap between Low and High.** An intermediate-entropy configuration is mixed
on some balls and clopen on others — a partial crystal. The fold-balance lemma
is the statement that residual solutions are not of this type: either the mixed
mass is typical (High) or it is a small defect (Low). Equivalently, in the
language of `TRANSVERSALITY_attack`: `‖ε^{(ℓ)}‖²` is either `≍ n/2^ℓ` or `≪`
enough for height. There is no band in between where both mechanisms miss.

That is the whole chain:

```text
    occupancy entropy  = 0     →  crystal          →  counted (Theorem A)
    occupancy entropy  small   →  defect + height  →  Theorem B′ bites
    occupancy entropy  typical →  mixing + S < T   →  annealed-empty
    occupancy entropy  in between →  forbidden by fold-balance (energy)
```

Fourier/BGK is not asked to bound the kernel on the strip (it cannot: additive
floor). It is asked, at most, to prove typicality of *occupancy*, which is a
concentration statement above its own threshold. Height is not asked to bound
typical configurations at `ℓ = 0` (scale-invariant). It is asked to bound
defects. Stepanov is asked to certify mixing in the typical case, where the
variable-count has been reduced by the fold (`AG_MACHINERY` §4–8). Each tool
stays in the regime where it already works.

---

## 6. Why energy is the mixing certificate  **[ELEM]**

Let `μ = Φ_* Unif(X)` on `Y`. Collision probability `Σ_v μ(v)² = R / |X|²`,
collision entropy `H₂(μ) = −log(R/|X|²)`.

- If `Φ` is injective, `H₂(μ) = S`.
- If `Φ` is equidistributed, `H₂(μ) = T` (when `S > T`; when `S < T` the image
  cannot fill `Y` and `H₂(μ) = S` again, plus crystal spikes).

The identity `H₂(μ) = min(S, T)` off crystal atoms is **pigeonhole-sharpness of
`Φ`**, which is the prize (`UNIFICATION` §3). Lemma E rewrites it: `H₂(μ) = min(S,T)`
iff `R_res` is annealed, iff `Q_h(m)` is annealed for residual `m`.

At `m = 2`, `h = 1`, annealed `Q` is `E⁺(H) ≪ n² + n⁴/p`, and the literature
gives `E⁺ ≪ n^{5/2}` (HBK) or `n^{49/20}` (MRSS), which is *not* annealed
(`n²`) but *is* a power saving. The base of the recursion does not close the
strip by itself (gap `n^{0.45}` to annealed). It closes the **mixing at the
smallest exchange**, which is the inductive step’s fuel: if small exchanges mix
as well as Stepanov says, larger exchanges are products of small ones plus a
fold, and the question is whether the product stays mixed.

This is efficient congruencing / Wooley descent, with the Kummer map as the
congruencing step (`BRAINSTORM` §3). It is also the energy form of folded
Stepanov (`AG_MACHINERY` §8). Same descent, two dictionaries.

**Collision entropy of occupancy** is a different energy: the additive energy
of the fold silhouette, i.e. how often two configurations share a tree profile.
Fold-balance is the statement that residual kernel points have occupancy-energy
close to that of the uniform measure — they do not concentrate on a few
profiles. So there are two energies, and they must not be confused:

| energy | of what | certifies |
|---|---|---|
| `R = \|ℰ\|` | fibres of `Φ` | mixing of moments (Case High) |
| occupancy energy of `ε^{(ℓ)}` | tree profiles | no intermediate entropy (the gap) |

The first is Vinogradov / Stepanov. The second is concentration of the fold,
and is the easier of the two (it is typicality, Lemma M plus a restriction to
the kernel). The named open lemma is the second, because the first is idle on
the strip until the second puts solutions into Case High or Case Low.

---

## 7. Why the geometry is the identification, not the bound  **[AG]**

Algebraic geometry does three jobs in this chain, all identification:

1. **`𝒯^{cryst}` is a closed subscheme**, the Kummer pullback, computed exactly
   (Proposition A). This *is* Lemma Z. Without it, “crystal” is a combinatorial
   list; with it, Case Low is a defect of a closed set, which is a deformation
   problem with a height bound.
2. **`ℛ` is empty over `ℚ`.** That is Laurent for this complete intersection
   (Theorem A), so residual points over `𝔽_p` are modular accidents — they have
   no characteristic-zero reason to exist, hence no occupancy-zero reason, hence
   they cannot hide in Lemma Z. This is why the two-case split is exhaustive:
   a residual point has `Σ_ℓ > 0`, so it is in Low, High, or the gap.
3. **Mixing in Case High is an intersection bound** on `ℰ_res ⊂ 𝔾_m^{m} × 𝔾_m^{m}`
   (two disjoint `m`-sets with equal power sums). Defining degrees `1,…,h`
   (`AG_MACHINERY` Lemma D). After `ℓ` folds, `m` variables on a group of size
   `n/2^ℓ`. This is the Stepanov/CZ input. Geometry does not replace energy
   here; it *is* the energy, written as `#(W ∩ G^{2m})`.

The rational normal curve (`BRAINSTORM` §5) is the same identification after
linearisation: `Φ_h(A) = 0` iff the points `γ(a)`, `a ∈ A`, are linearly
dependent in `ℙ^h` with `{0,1}`-coefficients. Crystal = the points fill a
union of Kummer orbits, which lie on a hyperplane for `h < M`. Cayley–Bacharach
rigidity is Case Low in projective language. It is not a different chain.

---

## 8. The fold as entropy chain rule  **[ELEM]**

Occupancy entropy satisfies an exact chain rule. A level-`0` configuration is a
choice of occupancy on each pair `{ζ, −ζ}`, and then (if needed) nothing more
at that scale. Generating function per fibre:

```text
    1 + x_ζ + x_{−ζ} + x_ζ x_{−ζ}.
```

Summing logs: `S = Σ_ℓ(A)` at `ℓ = 0` plus the entropy of *which* profile, which
is the entropy of the folded configuration on `μ_{n/2}`. Iterating,

```text
    S(A)  =  Σ_{ℓ=0}^{b−1}  (entropy of occupancies at level ℓ, given coarser).
```

Crystal: every term with `2^ℓ ≤ M` is zero, and the remaining entropy is
`S` of a configuration on `μ_{n/M}` — **intensive**, fold-invariant, the
scaffold `L(δ)` of the sandwich. Gas: every term is the binomial maxent
`H₂(δ)` times the mass at that level — **extensive**, `n H₂(δ)`. The two
branches of the sandwich are the two extreme evaluations of the same chain
rule. There is no third extensive scale: an intermediate evaluation would be
a third rate, and fold-balance forbids it.

This is why the crystal curve is `n`-free and the gas curve is not
(`DELTA_SANDWICH` §2). It is also why height is scale-invariant without
balance (both `h` and `n` and typical `s` halve; the chain-rule terms that
height sees are homogeneous of degree one in `(h, n, log s)`), and why
*certified* balance moves the height bite (`log s` drops by `ℓ` extra). The
transversality no-go is homogeneity of the chain rule; the hybrid is an
inhomogeneous perturbation (balance supplies a `−ℓ` in `log s`).

---

## 9. The remaining inequality, named once

Everything above is either proved, elementary, or a restatement. The one
inequality that is not:

> **Lemma FB* (no intermediate occupancy entropy on the residual kernel).**
> There is `c > 0` such that every `A ∈ ℛ(𝔽_p)` (residual, `Φ_h(A) = 0`)
> satisfies, at every `ℓ ≤ log₂ h`,
> ```text
>     Σ_ℓ(A)  ∈  [0, c log n]  ∪  [n H₂(δ) − n^{1−c}, n H₂(δ)].
> ```
> Equivalently: residual solutions are Case Low or Case High; the open
> interval in between is empty.

Given FB*, the chain is:

- Low → defect of size `n^{O(1)}` → Theorem B′ or a lower-`j` induction.
- High → mixing of `Φ` on a maxent family. Mixing at `h = 1, m = 2` is
  HBK/Stepanov. Mixing at general `(h,m)` is folded Stepanov / FS
  (`AG_MACHINERY` §8), and on the strip `S < T` gives `N_res ≤ n^{O(1)}`.
- Zero → crystal, counted.

FB* is stronger than the `TRANSVERSALITY` fold-balance (which bounds
`‖ε^{(ℓ)}‖²`) and implied by it together with Lemma M (typical profiles have
maxent; a bound on `‖ε‖²` away from zero and away from crystal is a bound
away from intermediate entropy). Proving FB* is an energy estimate on tree
profiles of kernel points, i.e. occupancy-energy restricted to `ker Φ`. That
restriction is the only place the kernel enters the typicality statement;
off-kernel, Lemma M already gives maxent.

---

## 10. What is already a theorem in this chain

| step | status |
|---|---|
| `Φ`, `𝒯`, `ℰ` as schemes | `AG_MACHINERY` §1–2, definitions |
| `ker Φ = crystal` over `ℚ` | Theorem A, one identity |
| crystal = zero occupancy entropy | Theorem A + the tree, Lemma Z |
| additive energy = floor + gas | Lean `EnergyIdentity`, 0 `sorry` |
| Lemma E (exchange decomposition) | elementary, not yet Lean |
| maxent of a typical subset | Lemma M, binomial |
| height on small support | Theorem B′ |
| mixing at `h=1, m=2` | GV/HBK/Stepanov, literature |
| sandwich as `max(K, S−T)` | measured 4/4 at totals; lower half proved |
| FB* | **open** |
| mixing at general `(h,m)` on maxent families | **open**, folded Stepanov |

The chain does not wait on a new AG theorem past curves in order to *start*.
It waits on FB* (occupancy energy of the kernel) and on the inductive step
of Lemma E (mixing at scale `m` from mixing at scale `2`, via the fold).
The first is the named lemma of the hybrid. The second is the named lemma
of folded Stepanov. They are the same descent: one on tree profiles, one on
moments. Doing them as one induction — occupancy and moments, together,
one fold at a time — is the natural writeup.

---

## 11. The smallest next lemma

Do not start with general `(j,h)`. Start where the Lean identity already sits.

> **Lemma E₂ (energy of `Φ_1` on 3-sets).**  **[TRY]**
> Let `f(v) = #{A ⊂ H : |A| = 3, Σ A = v}`. Then `R = Σ f(v)²` equals
> `C(n,3)` plus a crystal term (empty: 3 is odd, no `M | 3` with `M > 1`
> except `M = 1`) plus a residual term that is a linear combination of
> `E⁺(H)` and the 6-tuple count `#{(U,V) disjoint 3-sets, Σ U = Σ V}`.
> Bound the residual by HBK. Conclude `f(0) = N(n,3,1)` is annealed plus
> `O(n^{5/4})` or whatever CS-free slice the geometry gives (the 3-set
> kernel is the curve `u+v+w=0` in `H³`, degree `n`, GV/CZ).

This is `AG_MACHINERY` §12 item 2, now sitting at the base of Lemma E’s
recursion rather than as an isolated curve. If `N(n,3,1)` is annealed at
prize `ε`, the recursion has a base. If it is not, novelty (a) is a
3-set, and the chain’s Case High mixing fails at the first step — which
would be the most useful possible failure.

Then: occupancy entropy of those 3-sets. A 3-set is automatically high
entropy (it cannot be a union of `M ≥ 2` cosets). FB* is vacuous, Case
High is the only case, and the chain reduces to a single curve. That is
the cell where geometry, energy, and entropy have not yet diverged, and
it is the cell to close first.

---

## 12. Continuation

Pigeonhole is deleted in `notes/IDENTITIES_not_pigeonhole_20260813.md`: `N` is
the coefficient `[u^0 w^j] Ξ_n`, the annealed term is the trivial character,
the fold is a group-ring recurrence, and the strip sits between two
evaluations of two identities. Entropy in this file is the logarithm of those
coefficients.
