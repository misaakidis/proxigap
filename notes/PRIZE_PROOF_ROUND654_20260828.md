# THE PRIZE — ROUND 654 (2026-08-28): THE MERGE — node injectivity in the Boolean ring; a collision is ONE CARRY serving TWO ANF DEFECTS; the merge determinant *is* the defect operator `D = cube + σ₃`; and pair-freeness is exactly a DEPTH CAP on the children

**Script:** `experiments/r654_merge.py` (assert-driven, 16 s, all sections pass). Continues the
Merkle/node-injective line (R593 §1–2, CHAIN_PAPER 47b/48b″/54) inside the Boolean-ring/ANF frame
opened by R650 and R653. **No counting, no Newton work, no sums, no sporadics, no residuals** —
the round asks one question: *what would have to happen for two children to merge into a
colliding parent?*

---

> ⚠️ **CORRECTED BY R655 — read `PRIZE_PROOF_ROUND655_20260828.md` first.** §§10, 11 and §12's
> "B152 in one line" measured the **wrong ring**: the prize's configuration at conductor `2h` is a
> ternary vector of length `h` in `ℤ[ζ_{2h}]`, so pair-freeness is *spent* identifying it with its
> support and is **not** a further hypothesis on the children. Those sections are **retracted**;
> §6's "pair-free among them: 0" is a vacuous remark (the **40** in that section is correct and is
> B166's row). Everything algebraic here — the merge law, `e_j(T) = P_j² + xQ_j²`, node
> injectivity, the digit interleave, `Λ = D(e₁)`, the `K`-factorisation, the resonance, the size
> laws, R590's family, the flat-corner contrast — **stands and is re-verified in R655.**


## 0. The frame in four lines

A **node** is a configuration `T ⊆ ℤ/n` in `R_n = 𝔽₂[x]/(x^n−1) = 𝔽₂[w]/(w^n)`, `w = 1+x`, whose
`w`-digits ARE the ANF (Zhegalkin) coefficients of the indicator (`digit_k(g) = #{s ∈ supp g :
k ⊆ s} mod 2`, the upward zeta — R653 §2). Its two **children** are the parity split

> `1_T = α² + x·β² = (α+β)² + w·β²`,  `α = 1_A`, `β = 1_B`, `T = 2A ⊔ (2B+1)`

— one positive-Davio / Reed–Muller step, i.e. one butterfly of the fast Möbius transform
(SYNTHESIS §III). **The merge is `(α, β) ↦ α² + xβ²`.** Pair-freeness descends to both children
`[P + M]`, so the recursion is well-founded.

## 1. THE MERGE LAW, AND NODE INJECTIVITY `[P + verified n = 16, 32, 64]`

> ### `e_j(T) = Σ_{i+i'=j} e_i(A)²·e_{i'}(B)²·x^{i'}` — the child enters the parent **only through its Frobenius image**, and `x^{i'}` is the only twist.

Splitting the weights by parity of `i'` (`x^{2t}` is a square, `x^{2t+1} = x·`square) puts this in
canonical parity form:

> ### `e_j(T) = P_j² + x·Q_j²`,  `P_j = Σ_t e_{j−2t}(A)e_{2t}(B)x^t`,  `Q_j = Σ_t e_{j−2t−1}(A)e_{2t+1}(B)x^t`.

Since `(P,Q) ↦ P² + xQ²` is a **bijection** `R_{n/2}² → R_n` (verified exhaustively at `n = 16`),

> ### `e_j(T) = 0 ⟺ P_j = 0` **and** `Q_j = 0`.

That is R593 §1's "fold-death at a node ⟺ fold-death of both components", now mod 2 and derived
rather than posited. In ANF coordinates the merge is a **perfect digit interleave**: the parent's
**even** digits are `digits(α+β)`, its **odd** digits are `digits(β)` `[verified]`. So node
injectivity holds *at the ring level, unconditionally* — nothing is lost when children merge.
**The only compression is the window**: a parent window of depth `J` reads depth `⌈J/2⌉` in each
child. Collisions are a property of the window, never of the merge.

## 2. THE MERGE DETERMINANT IS THE ANF DEFECT OPERATOR `[P + verified]`

> ### `Λ(S) := e₁e₂ + e₃ = e₁³ + σ₃(e₁) = D(e₁(S))`

— CHAIN_PAPER 48b″'s pair-free determinant and R653 §1's defect operator `D = cube + σ₃` are the
**same object**. `D` always lands in the maximal ideal (`ε(Dg) = ε(g)³+ε(g) = 0`), and
`v(σ₃ g) = v(g)` exactly (`σ₃(w) = w(1+x+x²)`, the cofactor a unit), so

> `v(D(g)) = v(g)` whenever `v(g) ≥ 1`;  `v(D(g)) ≥ 1` when `g` is a unit.

**Correction, owned (§8a):** at `|S| = 3`, `Λ = ∏_{i<j}(u_i+u_j)` still holds mod 2, but the char-0
reading ("zero ⟺ an antipodal pair") does **not** transfer: mod 2 no factor ever vanishes (distinct
monomials). The product dies only by **depth overflow**, `Λ = 0 ⟺ Σ_{i<j} lowbit(s_i−s_j) ≥ n`, and
pair-freeness caps each term at `n/4`, so `3·n/4 < n`:

> ### the rung-3 determinant is nonzero for **every** pair-free triple, with a quarter of the depth budget to spare.

## 3. THE COLLISION EQUATION: ONE CARRY, TWO DEFECTS `[P + verified n = 16, 32, 64]`

Substituting `e₃ = e₁e₂ + Λ` into `P₃, Q₃` makes a single element factor out of both brackets:

> ### `E₃ = α·K + D(α)`,  `O₃ = β·K + x·D(β)`,  with `K := e₂(A) + x·e₂(B)`.
> ### **A rung-3 merge collision ⟺ `αK = D(α)` and `βK = x·D(β)` — ONE `K` serving BOTH.**

This is the mechanism, and it separates the two arithmetics exactly where the synthesis said it
would. `D = cube + σ₃` is **pure ANF** (both summands are linear cellular automata in digit
coordinates — R653's rules 102/150). `K` is **pure carry**: `2e₂ = e₁² − p₂`, so `e₂ mod 2` is the first carry
(the second Witt digit, in the corpus's language) — the first object the ANF description does not
reach. *A collision is one carry that simultaneously
divides both children's ANF defects, with the twist `x`.*

## 4. THE `K`-FREE RESONANCE — three equivalent forms `[P + verified]`

`D(g) ∈ (g)` always `[verified]`, so the **logarithmic defect** `ℒ(g) := D(g)/g` is defined
(modulo `Ann(g) = (w^{m−v(g)})`, `m = n/2`). Eliminating `K`:

> ### (a) `ℒ(α) ≡ x·ℒ(β)  (mod w^{m−max(v(α),v(β))})`
> ### (b) `β·D(α) = x·α·D(β)`
> ### (c) `α·β·f = W_x(α,β) := β·σ₃(α) + x·α·σ₃(β)` — *the parent is the `x`-twisted `σ₃`-Wronskian of its children over their product.*

Basic values: `ℒ(x^c) = 0`, `ℒ(1+x^d) = x^d`, `ℒ(w^{m−1}) = 1` `[verified]`. Form (c) makes the
parity law visible: the two terms of `W_x` always have the *same* valuation `v(α)+v(β)`, and over
`𝔽₂` equal valuations always cancel at the leading digit, so `v(W_x) > v(α)+v(β)` — the parent
cannot be a unit. (The clean derivation is §5, which reads `v(K)` off both equations instead.)

## 5. THE DEPTH TRADE-OFF, AND THE SIZE LAWS `[P + exhaustive at conductor 16]`

A child of valuation `t` imposes its congruence **only to depth `m−t`**: deep children ask less.
Reading `v(K)` off both equations (using §2's valuation law) gives, in two lines each:

> ### both children nonempty ⟹ `|A| ≡ |B| (mod 2)`; both even ⟹ **exactly one** of `|A|,|B|` is `2 mod 4`; both odd ⟹ `|A| ≡ |B| (mod 4)`.

(`v(K) = 0 ⟺ v(α) ≥ 1 ⟺ |A|` even, symmetrically for `β`; then `digit₀(K) = C(|A|,2)+C(|B|,2)`.)
Checked against the **exhaustive conductor-16 census: 40 collisions** — the banked B166/R650 number,
reproduced — with **zero violations** of the brackets, the `K`-equations, the resonance or the three
size laws. Sizes `{6:8, 10:24, 14:8}`: the 24 at mass `10 = h/2+2` are R590's family.

## 6. WHAT PAIR-FREENESS IS, IN ONE LINE — AND THE MECHANISM NAMED `[P + M]`

`Ann(w^{m/2}) = (w^{m/2})` in a chain ring, so

> ### `v(g) ≥ m/2 ⟺ supp(g)` is a union of antipodal pairs.  Hence a nonempty **pair-free** child has `v ≤ m/2 − 1` (attained), and the ANF resonance is imposed to depth `≥ m/2 + 1` — over half the digit word.

Now measure the 40 collisions: `(v(α), v(β)) ∈ {(2,7)×16, (4,7)×16, (4,8)×8}` at `m = 8`. **Every
single one has a child at the socle (`v = m−1`, i.e. `α = w^{m−1}`, the full parity class) or
empty** — an antipodally invariant child, whose congruence depth is `m − (m−1) = 1`.

> ### **THE MECHANISM: a collision buys its way out at the ANF layer by making one child as deep as possible. The horizon child switches the resonance off (depth-1 congruence — the augmentation alone), leaving the carry `K` to do everything. Pair-freeness is precisely the prohibition on that purchase.**

## 7. THE LADDER, AND TWO BANKED RESULTS RE-DERIVED `[P + verified]`

The channels `P_j, Q_j` have `⌊j/2⌋+1` and `⌈j/2⌉` terms, so the ladder is:

| rung | `(P_j, Q_j)` | what dies |
|---|---|---|
| 1 | `(α, β)` | only the empty node — R421's **termination lemma** |
| 2 | `(K, α·β)` — *the carry is the rung-2 bracket itself* | needs `αβ = 0`; pair-free children give `v(α)+v(β) ≤ m−2 < m`, so **rung 2 never dies** — **B152 in one line** |
| 3 | two terms per channel | **the first mortal rung** — exactly R593 §2's bracket pair |

**R590's family, derived.** The horizon child `α = w^{m−1}` is a **fixed point of `D`**
(`D(w^{m−1}) = w^{m−1}`, so `ℒ = 1`), and `v(e₂(full class)) = m−2`. The whole family condition
collapses to one valuation inequality `v(e₂(A)) ≥ m − v(β)`, i.e. `v(β) ≥ 2`, i.e. **`u ≡ v (mod
4)`** — verified at `m = 8, 16, 32, 64`. This replaces R590 §1's three-line counting mechanism with
an operator identity, and it says *why* the family exists: it is the depth-purchase of §6.

**The conductor-32 pair-free stratum, without enumerating it** `[M, exhaustive]`. The depth cap
forces the resonance to hold to depth `≥ 9`; hash-joining the 6561 pair-free children on that
prefix (the split is a bijection `pair-free T ↔ (A,B)`) and then closing the carry equation:
1,438,720 pairs pass the resonance prefix, 256 close the carry too — **all of mass 2**, where `e₃`
is vacuous (the `|U| ≤ 1` degenerate stratum of 48b″). So

> ### **zero rung-3 collisions of mass `≥ 3` over all 43,046,721 pair-free configurations at conductor 32**, in 16 s, by depth cap + one resonance rather than by a sweep.

## 8. WHY THE SAME EQUATION IS EASY IN THE FLAT CORNER `[P + verified]`

R650's flat counterexamples solve *the same bracket equation*; what differs is the ring it must
vanish in. **Deep**: `R_n` is a chain ring, `v(gh) = v(g)+v(h)` exactly, `gh = 0` costs the full
depth — a two-term bracket can die only by an **exact valuation tie**. **Flat**: Frobenius has
**rank 1** (`g² = ε(g)·1`), so the merge cannot place a child at doubled depth at all, and
`t² = 0` for `t = 1+y` makes annihilation cost **one degree** instead of full depth. Same equation,
free solutions.

## 8a. Corrections owned in-round (both machine-caught)

1. The char-0 pair-free determinant statement was carried over to mod 2 verbatim; it is false
   there (no factor vanishes). Caught by the assert; replaced by the stronger depth-budget
   statement of §2.
2. The first conductor-32 join reported **288 pair-free collisions**, which would have contradicted
   the conductor-16 pattern. Independent reconstruct-and-retest showed all 288 have mass `≤ 2`,
   where `e₃` is vacuous — a missing mass filter, not a defect in the mathematics. *(The tripwire
   discipline of SYNTHESIS §V, applied to my own output.)*

## 9. Open, in order

1. **Rung-3 Boolean-layer safety as ONE statement**: is `ℒ(α) ≡ x·ℒ(β)` unsatisfiable to depth
   `≥ m/2 + 1` with both children pair-free and mass `≥ 3`? Conductor 64 (`m = 32`) is the same
   hash-join at Rust size — the next measurement, and the first real test of the depth cap.
2. **`ℒ` as a cellular automaton.** `D` is rules 102/150 (R653); `ℒ = D/g` needs the unit-inverse
   CA. Written that way the resonance is a single intertwining relation — R653's open item 1 in
   sibling form.
3. **The general-`j` channels.** A collision is a tie among the ways to distribute the rung across
   the two siblings; the term counts `⌊j/2⌋+1` and `⌈j/2⌉` predict where the next mortal rungs are.
4. **The carry layer.** `K = e₂(A) + x e₂(B)` is the sufficient half and the second Witt digit —
   the natural home for the mod-4 kill in merge coordinates, and the point where this round hands
   back to the banked kill machinery.

**The prize is not proved.** What this round adds: the merge is injective, so a collision is a
window phenomenon; the window equation is one carry against two ANF defects; the ANF half is a
single resonance whose depth is capped by pair-freeness; and every known collision at conductor 16
evades it in exactly the way pair-freeness forbids.
