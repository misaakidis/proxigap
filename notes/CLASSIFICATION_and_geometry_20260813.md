# THEOREM W, THE GEOMETRY OF THE DOMAIN, AND THE FUNDAMENTAL QUESTION
**2026-08-13.** Three deliverables: (1) the general-`n` classification of achievable `v₂`
minima — **closed form, proved, verified with zero mismatches**; (2) the algebro-geometric
reading of the domain and its shapes, including a one-sentence simplification of Theorem V;
(3) the fundamental question of the prize, stated once. Code
`experiments/classify_minima.py`, data `notes/data_classify_minima.txt`. HANDOFF untouched.

---

## 1. Theorem W — the classification, in closed form

Setting: `m = b−1` bits, supports `S ⊆ 𝔽₂^m`, `V(S) := min{k : #{β ∈ S : β ⊇ k} odd}` (min
over the integer value of the bit pattern `k`); Theorem V says `v₂(d₁(A)) = V(supp ε)`.

> ### THEOREM W [PROVEN below; verified 0 mismatches on all 272 (s,v) cells at m=4, 71 448
> ### checks at m=5]
> Let `s = |S|`, `1 ≤ v < 2^m`. Let **`a`** = length of the maximal run of set bits of `v`
> **anchored at the top** (bits `m−1, m−2, …, m−a` all set; `a = 0` if bit `m−1` is clear),
> and `v' = v` minus those bits (its top bit is then strictly below `m−a−1`). Then `(s, v)`
> is achievable **iff**
> > **`2^a | s`**, and with `σ := s/2^a ≤ 2^{m−a}`:
> > - if `v' = 0`: **`σ` odd**;
> > - if `v' > 0`: **`σ` even and `2^{pc(v')} ≤ σ ≤ 2^{m−a} − 2^{pc(v')}`**, `pc` = popcount.
> (And `v = 0` ⟺ `s` odd.)

**Corollary 1 (minimum support).** `min{|S| : V(S) = v} = 2^{popcount(v)}` — exactly,
verified for `v` up to 31. *The 2-adic valuation a subset can fake is priced in support:
each set bit of `v` costs a factor 2.*

**Corollary 2 (the congruence layer).** When `v` is an anchored run (`v' = 0`, e.g.
`v = 2^{m−1}`, `2^{m−1}+2^{m−2}`, …, `2^m − 1`): achievable iff `s ≡ 2^a (mod 2^{a+1})`.
This is every "gap" the data showed: `v=4` needs `s ≡ 2 (mod 4)`; `v = 2^m − 1` forces
`s = 2^m` (the full cube — the measured `v₂ = 7` cells).

### 1.1 The proof (three lemmas, all elementary)

**Lemma A (layer peeling).** `V(S) ≥ 2^t` ⟺ every bottom-`t`-bit class of `S` has even
size. *Proof:* patterns `k < 2^t` see only the bottom-`t` projection with multiplicity; the
zeta transform mod 2 on `𝔽₂^t` is invertible (unitriangular), so all values vanish iff the
projected multiset is even everywhere. ∎

**Lemma B (anchored step).** If bit `m−1` of `v` is set: `V(S) = v` ⟺ `S` is a union of
`s/2` **antipodal pairs** `{c, c+2^{m−1}}` and `V(C) = v − 2^{m−1}` for the pair-base set
`C ⊆ 𝔽₂^{m−1}`, `|C| = s/2`. *Proof:* by Lemma A with `t = m−1`, bottom classes are the
antipodal pairs and even means full (each class has just 2 members); the bit-`(m−1)` part
`S_{m−1}` contains exactly one member per pair, with distinct bases, so its projection is
the honest set `C`; patterns `k ≥ 2^{m−1}` compute the zeta transform of `C`. ∎
**This step is exact — it forces `2 | s` and transfers the problem to `(s/2, v−2^{m−1})` in
one fewer bit.** Iterating over the anchored run gives the `2^a | s` and `σ`-conditions.

**Lemma C (unanchored step).** If `t` = top bit of `v` satisfies `t ≤ m−2`: achievable ⟺
`s` even and `2μ ≤ s ≤ 2^m − 2μ`, where `μ = min{|T| : T ⊆ 𝔽₂^t, V_t(T) = v − 2^t}`.
*Necessity:* `s` even by `k=0`; each element of the (parity-reduced) witness `T` is a
bottom-`t` class with odd bit-`t` count, hence even size `≥ 2`, so `s ≥ 2|T| ≥ 2μ`; the
upper bound is the complement symmetry (`ê_{S^c} = ê_S + 1_{k=2^m−1}`, so `V(S^c) = V(S)`
whenever `< 2^m − 1`). *Sufficiency:* realize each `T`-class by a size-2 class with exactly
one bit-`t` member (fibers have `2^{m−t} ≥ 4` slots, so this exists), then **pad** to any
even `s` with same-class pairs of equal bit-`t` status — pads contribute evenly to every
`k < 2^t` (class parity) and nothing odd to `k ∈ [2^t, v]` — up to half the cube, and the
complement covers the upper half. ∎

**Assembly.** Peel the anchored run by Lemma B (`a` exact halvings ⟹ `2^a | s`, ambient
`m−a`); if `v' = 0` the remaining condition is `V(C) = 0` ⟺ `σ` odd; else apply Lemma C
once — all deeper structure (including anchored runs *inside* `v'`) constrains only the free
witness size `τ`, and the doubling recursion `μ(2^{t}+w) = 2μ_t(w)` (both lemmas double)
gives `μ(v') = 2^{pc(v')}`. ∎

**What it says about the universal discriminant:** the ramified-prime mass of `d₁(A)` is
not merely bounded (`≤ 2^{n/2−1}`) but **priced**: to reach `v₂ = v` the fold silhouette
must spend `2^{pc(v)}` support — high 2-adic structure is exponentially expensive in
popcount, and the congruence layer quantizes it. The measured menus at `m = 4`
(`data` §W0: `|S|=2 → {1,2,4,8}`, `|S|=4 → {1,…,6,9,10,12}`, `|S|=16 → {15}`, …) are
reproduced cell-for-cell.

## 2. The geometry — what the domain actually *is*, and what the shapes are

### 2.1 Theorem V in one sentence (verified, 40 911 checks, 0 mismatches)

> **`v₂(d₁(A)) = ord_{x=1}(P_A mod 2)`** — the intersection multiplicity of the subset
> divisor `{P_A = 0}` with the point `x = 1`, in characteristic 2.

(`ord` via Hasse derivatives: `min{k : Σ_{a∈A} C(a,k)` odd`}`; Lucas makes it the same
zeta-transform — but now over the *unfolded* exponents, no `ε` needed. The fold formulation
and this one agree on every subset tested at `n = 16, 32`.)

### 2.2 The domain is a family, and its special fiber is one fat point

The right object is not `μ_n ⊂ 𝔽_p` but the **arithmetic family**
> `X = Spec ℤ[x]/(x^n − 1) ⟶ Spec ℤ`,   `n = 2^b`.

- **Generic fiber:** `n` distinct points (the group `μ_n` over `ℚ̄`).
- **Fiber over a split prime `p ≡ 1 (mod n)`:** `n` distinct `𝔽_p`-points — **the prize's
  smooth evaluation domain is exactly a split fiber of this family.**
- **Fiber over 2:** `x^n − 1 ≡ (x−1)^n` — **one point of multiplicity `n`. The whole domain
  collapses to a single fat point.** `2` is the unique ramified prime; the degeneration is
  total.

Every structural object of the program is now a geometric feature of this family:

| program object | geometric meaning |
|---|---|
| the fold `ε_β = 1_A(β) − 1_A(β+n/2)` | the first infinitesimal layer of the fat point (reduction mod `Φ_n ≡ (x−1)^{n/2}`) |
| the fold *tower* | the jet filtration of the fat point — `x = 1` seen to orders `1, 2, 4, …, n` |
| Theorem V / the `v₂` law | the **contact order** of the subset divisor with the fat point |
| Theorem W | the **price list of contact**: order-`v` contact costs support `2^{pc(v)}` |
| the crystal (Theorem A) | the flat/limit locus — subsets that are pullbacks from a quotient level of the tower, i.e. divisors constant along vanishing directions |
| accidentals at `p` | transversal (non-flat) intersections of the incidence divisor `𝒯` over split primes |
| Theorem C | the degree bound of `𝒯` over the base (a horizontal count) |
| S-B″ / the sandwich | **flatness of `𝒯` away from 2, up to annealed transversal noise** |

### 2.3 The two shapes, named

The problem lives between exactly two geometric shapes, one at each "end" of `ℙ¹`:

1. **The fat point at `x = 1` over char 2** (the domain's shape). The Kummer tower
   `x ↦ x²` iterated — ramified only over `0` and `∞`, with `μ_n` the fiber over `1` — is
   the multiplicative solenoid boundary; at the prime 2 the entire tower telescopes into
   nilpotents. *All structure the program has ever found is contact with this point.*
2. **The osculation condition at `x = ∞`** (the code's shape). The gap condition — the top
   `h` coefficients of `z_A` below `x^s` vanish — says precisely that `z_A` has **contact of
   order `h` with the monomial `x^s` at infinity**. Reed–Solomon membership *is* tangency
   at `∞`.

So a solution is a **binary divisor of `x^n − 1` with prescribed high-order contact at `∞`**,
and the crystal is the statement that deep contact at `∞` can only be manufactured from
contact at the char-2 fat point — the two special points of the Kummer tower talking to each
other. (In the vanishing-cycle idiom: the crystal solutions are the cycles that vanish at
the degeneration; the conjecture is that the split fibers carry no *other* algebraic cycles
a binary divisor can see. Offered as a frame, not a theorem.)

The moment-curve picture is the same geometry after linearization: the `h` gap conditions
embed `μ_n` on the **rational normal curve** in `ℙ^h`, and a solution is a binary point
configuration summing to zero — a degenerate secant datum. The RNC is the *most rigid*
curve in `ℙ^h` (any `h+1` points independent = our D3), which is why the only degenerations
available are the ones imported from the fat point.

### 2.4 What the `𝔽₁`-flavored view adds

`ℤ[x]/(x^n−1) = ℤ[ℤ/n]` is the group ring — "the `n`-torus over `𝔽₁`" in Borger/Soulé
style. The three places the program has used are the three completions of this one object:
char 0 (Theorem A — the crystal), the ramified place 2 (Theorems V/W — computed), the split
places (the gas — open). The product formula that organized every certificate
(`SYNTHESIS` §2) is literally the arithmetic degree theory of this object. Nothing mystical
— but it says the program's decomposition is not an artifact: it is the place decomposition
of `Spec ℤ[ℤ/n]`.

## 3. The fundamental question, stated once

Strip every reduction away and one question remains. The prize instance has **two maximally
structured objects**: the most structured possible evaluation domain (a 2-power
multiplicative subgroup — the boundary of the 2-adic solenoid, the fiber of the Kummer
tower) and the most structured possible code (polynomials — divisors with prescribed contact
at `∞`). The question is whether their structures *interact*:

> **Do the algebraic coincidences between a 2-adic domain and polynomial tangency exceed
> (a) the coincidences forced by their shared degeneration at the prime 2, plus (b) chance?**
>
> Equivalently: **is the incidence divisor `𝒯` flat away from 2, up to annealed transversal
> intersections?** Equivalently, in one word each: *structure = ramification; noise =
> equidistribution; conjecture = nothing else.*

Everything this program has proved is the two computable thirds of that sentence: the
ramification term is now in closed form (Theorems A, V, W — the crystal, its valuations,
its price list), and the chance term is priced on average (Theorems B′, C — heights and
degrees, the attack side closed at all four rates). The open third is that the two exhaust
the truth pointwise at every split place — the second-moment/equidistribution statement that
every lens (VMVT, BGK, extractors, Cayley–Bacharach, circulant factorizations) names in its
own vocabulary. The prize's `δ*` is then a *reading off*: the two-sided answer is where the
ramification term (the crystal staircase, `n`-free) and the chance term (the annealed curve,
extensive) cross the budget `2^{b−128}` — the δ-sandwich, whose lower half is a theorem.

The fundamental question is thus an **arithmetic transversality principle**: *away from
their common ramification, the multiplicative and additive structures of a finite field
meet generically.* That principle — in its various dialects: sum-product, subgroup
exponential-sum cancellation, Vinogradov mean values over subgroups — is the deepest open
frontier this problem touches, and the prize instance is its sharpest quantitative test.

**Fences.** Theorem W's proof is complete modulo the routine capacity bookkeeping in Lemma
C's padding construction (the pads' room up to the half-cube; complement handles the rest) —
written as an argument, machine-checked as a truth table (all cells at `m = 4`, forward+
converse at `m = 5`). §2.2–2.4 are exact dictionaries where tabulated and explicit frames
where marked (vanishing cycles, `𝔽₁`). §3 is a synthesis, not a theorem; its factual claims
(what is proved, what is open) match the status tables of the prior notes. HANDOFF
untouched per instruction.
