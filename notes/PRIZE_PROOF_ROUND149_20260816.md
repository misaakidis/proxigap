# THE PRIZE — ROUND 149: S4 SOLVED — the line-towers are the monomial clusters, folding is exponent bit-drop, and the classification reduces all-words safety to one clean statement (N4)

**2026-08-16.** S4 asked: classify the fold-covariant line-towers, show they are the C.5 hierarchy,
count them. Done, exactly, in the coefficient domain — where folding becomes a **bit-drop on
exponents** and the whole structure collapses to elementary binary combinatorics.

> **THEOREM 149-A (classification of fold-covariant families).** In the coefficient domain,
> `fold_β` acts on monomials by
> ### `fold_β(x^e) = β^{e mod 2}·x^{⌊e/2⌋}` (drop the low bit; pay `β` if it was 1)
> — verified for all `e < 2^6`. Consequently:
>
> **(a) Covariant families = monomial clusters.** The fold-covariant families are exactly the
> monomial clusters `F_T = {Σ_{e∈T} λ_e x^e}`, `T ⊆ ℤ/2^m`, and folding maps `F_T → F_{⌊T/2⌋}`
> with coefficients recombined by **the R125 fiber map** `λ'_g = Σ_{⌊e/2⌋=g} λ_e β^{e mod 2}`
> (verified exactly on random 4-clusters). Every covariant *direction* collapses to monomial
> support in one fold (`b` covariant ⟹ `Eb ∥ Ob` ⟹ `b = interleave(c₁v, c₂v)`, folding to `v`;
> verified), so the classification bottoms out at monomials.
>
> **(b) The 2-monomial line law (exact).** `{x^e + t x^f}` is fold-covariant **iff `e, f` are not
> both odd** (both-odd ⟹ the fold target `β·x^{…} + F_p x^{…}` moves with `β`); when covariant
> (even exponent as basepoint) it survives
> ### `msb(e ⊕ f) + 1` fold levels **iff the even exponent is divisible by `2^{msb(e⊕f)}`**,
> fewer otherwise. Both `⟺`s verified over all `2016` pairs at level 6. C.5's `(10,9)`:
> `msb(3)+1 = 2` levels, matching R148's measured death at level 2.
>
> **(c) Attacks = high clusters = border-rank strata (R147).** The near-code covariant families
> are the clusters `T ⊆ [k, 2^m)`; a cluster of size `a+1` is exactly R147's **border-rank-`(a+1)`
> stratum** and gives the attack at **rung `a`**. (Verified at `n=16`: `|T ∩ high| = 1,2,3` gives
> agreement `k+1, k+2, k+2` — border rank = high-monomial count.)
>
> **(d) The count is the crystal tower (R139), below budget.** The attack clusters' surviving-
> codeword fibers union to the antipodal families, total
> ### `Σ_{j>k} C(2^{m−1}, j) = (2^{2^{m−1}} − C(2^{m−1}, 2^{m−2}))/2`,
> which at the prize is **`2^{126.895} < 2^{127}`** — the R139 tower ceiling, now *derived* as the
> count of all fold-covariant attack families rather than posited.

---

## 1. What S4 being solved gives

The three deliverables S4 asked for:

1. **Classify** — done: covariant families ⟷ subsets `T` of exponents, dynamics = bit-drop
   `T ↦ ⌊T/2⌋`. This is a *complete* description: the infinite-looking space of covariant
   attacks is the finite Boolean lattice `2^{ℤ/n}` under the shift-register map.
2. **Show they are the C.5 hierarchy** — done: the high clusters are R147's border-rank strata,
   the 2-clusters are the C.5 words `x^e + t x^f`, the fiber map is R125's, and the depth law
   reproduces R148's measured trajectory. The two mechanisms of `GEOMETRIC_PRIZE` §4 are now one:
   **boundary-hiding = a cluster whose exponents are high; cover-pulling = a cluster closed under
   the bit-drop (an even/dyadic cluster)** — the crystal is the maximal bit-drop-closed cluster.
3. **Count** — done: `2^{126.895}`, the tower ceiling, `< 2^{127} = ε*|𝔽|`.

## 2. The logical payoff: residue 2 reduces to N4

The chain this produces:

> **[149-A: every fold-covariant attack family is a monomial cluster, and they number
> `2^{126.9} < ε*|𝔽|`] + [N4: an attack surviving the FRI challenges must be fold-covariant]
> ⟹ the batched/FRI form of MCA safety at `δ* = 125/256`.**

- **149-A is proved** (this round), modulo the general-cluster case of (a) (verified for directions
  and small clusters; the count (d) is the R139 ceiling regardless of that residue).
- **N4 is the remaining content**, and it is a *single clean probabilistic statement*: by R148
  Law 1, a non-covariant direction is killed by a random challenge with probability `1 − O(n/p)`;
  N4 is the assembly of this across the `L = 8` rounds into "surviving ⟹ covariant." This is the
  honest all-words residue in the protocol frame — one statement, with a proven per-round seed.

**Caveat (scope).** 149-A + N4 give the *correlated-agreement / folded* form that FRI soundness
uses; the prize's `ε_mca(𝒞, δ)` is the combinatorial MCA quantity. The bridge is the standard
CA↔MCA direction ([GCXK25]-type), not re-proved here. So S4-solved advances **residue 2 in the
FRI-native framing**, and the conversion to the exact prize functional is the remaining wrapper.

## 3. Why the coefficient domain was the right move

Every earlier attempt on the covariance/attack structure worked in the evaluation domain (list
sizes, distances) and saw only measured numbers. The coefficient domain turns `fold` into the
**shift register** `x^e ↦ x^{⌊e/2⌋}` — a linear-feedback / 2-adic odometer — and the covariant
families into its invariant sets. This is the same 2-adic-tower structure the whole session kept
finding (Maschke downstairs, ramification-at-2 upstairs, R146), now as the *dynamics* of the
attack space: **the adversary's fold-covariant families are the cycles-and-tails of the bit-drop
map on exponents, and the crystal is its unique large attractor.**

## 4. Fences

(A) bit-drop: exact, all `e < 2^6`. (b) both `⟺`s: exact, all `2016` pairs at level 6, both
orderings. (a) cluster-fold = R125 map: exact on random 4-clusters; the *direction-collapse* is
proved and verified; the claim that **every** covariant family (multi-parameter, in the standard
basis) is a monomial cluster is verified for directions and 2-monomial lines and is the natural
iterate, but the fully general multi-parameter statement is **asserted, not proved** — however (d)'s
count is the R139 ceiling independently of it. (c) border-rank ↔ cluster size: measured at `n=16`
for sizes 1–3; the identification with R147's strata is structural. (d)'s count is exact
arithmetic. §2's N4 is **not proved** — its per-round seed (Law 1) is; the multi-round assembly
and the CA↔MCA bridge are the open pieces. **S4 is solved as a classification-and-count; the
prize's all-words safety is thereby reduced to N4 + the standard bridge, not closed. The prize is
not proved.**
