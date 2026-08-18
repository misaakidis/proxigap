# THE PRIZE — ROUND 278 (analytic only): the rung-1 half **reduced to a single elementary inequality** — the descent dichotomy and the determination map `φ(A) = Λ(zP_A)/Λ(P_A)` give an *exact* decomposition of the rung-1 list (**Theorem 278-A**), after which `\;|Λ_{k+1}| ≤ C(n,m)/n\;` is **equivalent** to `Q ≥ \frac{m−1}{n}P` — "a map that lands in `μ_n` lands inside its own argument at least at the chance rate" — with a double-point recursion for `Q`; **277-B's core proved**: the only `S_m`-invariant characters of `𝔾_m^m` are powers of `e_m`, so `e_m = \text{const}` is the *only* free linear condition and "one free condition = one rung" is now a two-line theorem; **277-H done analytically**: the first shell cannot obstruct (G2), it *helps*, by exactly `Δ_1(t) = 2h\,e^{−πt}(1−e^{−πt(λ_1^2−1)})`; and **two dead ends backtracked**, including the optimistic form of R277's own best-ranked route

**2026-08-18.** Analytic only, no computation. Guess the chain, then walk it and mark where it
breaks.

---

## 1. The rung-1 machine (all proofs are three lines each)

Fix the rung-1 functional `Λ` on `V_m := \{f : \deg f ≤ m\}`, `m = n−k−1`, and write
`Z_m(Λ) = \{T ⊂ μ_n : |T| = m,\ Λ(P_T) = 0\}` where `P_T = ∏_{t∈T}(z−t)`.

**Lemma 278-1 (the descent dichotomy).** For `|A| = m−1` and `y ∉ A`,
`Λ(P_{A∪\{y\}}) = Λ\big((z−y)P_A\big) = Λ(zP_A) − y\,Λ(P_A)` — **affine in `y`**. Hence exactly one
of:

- `Λ(P_A) ≠ 0`: **exactly one** `y` extends `A` into `Z_m(Λ)`, namely `y = φ(A)` below;
- `Λ(P_A) = 0` and `Λ(zP_A) ≠ 0`: **no** extension lies in `Z_m(Λ)`;
- `Λ(P_A) = Λ(zP_A) = 0`: **every** extension lies in `Z_m(Λ)`.

**Definition (the determination map).** `φ(A) := Λ(zP_A)/Λ(P_A) ∈ ℙ^1(𝔽_p)` when `Λ(P_A) ≠ 0`, and
`D := \{A : Λ(P_A) = Λ(zP_A) = 0\}`.

**Lemma 278-2 (determination).** If `T ∈ Z_m(Λ)` and `T∖\{x\} ∉ D` for some `x ∈ T`, then
`φ(T∖\{x\}) = x`. So **`T` is reconstructed from any one of its `(m−1)`-subsets**:
`T = A ∪ \{φ(A)\}`.

**Theorem 278-A (exact decomposition of the rung-1 list).** Put
`R := \{A : |A| = m−1,\ Λ(P_A) ≠ 0,\ φ(A) ∈ μ_n∖A\}`. Then

> ### the number of **distinct codewords at agreement exactly `k+1`** is `\;|R|/m\;` — exactly — and the sets over `D` contribute at most `|D|` further codewords, each of agreement `≥ k+2`.

*Proof.* Each `A ∈ R` yields `T = A∪\{φ(A)\} ∈ Z_m(Λ)`, and each such `T` arises from exactly its
`m` subsets of size `m−1` (Lemma 278-2), so the determined part has `|R|/m` members. Two determined
`T ≠ T'` cannot give the same codeword: that would force `|T∩T'| = m−1`, i.e. both are extensions of
one `A`, i.e. `A ∈ D` by Lemma 278-1 — excluded. Conversely all `T ⊇ A` for `A ∈ D` have their `S`
inside the fixed `(k+2)`-set `μ_n∖A`, hence pairwise agree on `k` points, hence give one codeword of
agreement `≥ k+2`. ∎

**This is exactly the structure R275's experiment displayed** — the spurious `21/7/1` were the `D`
blow-up, and the honest `7/35/155` were `|R|/m`. The lemma explains the measurement rather than
merely matching it.

## 2. The reduction to one inequality

Write `P := \#\{A : Λ(P_A)≠0,\ φ(A) ∈ μ_n\}` and `Q := \#\{A : Λ(P_A)≠0,\ φ(A) ∈ A\}`, so
`|R| = P − Q`. The target `|R|/m ≤ C(n,m)/n` is, using `C(n,m) = C(n,m−1)\frac{n−m+1}{m}`,

> `P − Q ≤ \frac{n−m+1}{n}\,C(n,m−1)`.

Since `P ≤ C(n,m−1)` always, the target follows immediately from

> ### **Inequality 278-B.** `\;Q ≥ \dfrac{m−1}{n}\,P.`
>
> In words: **among the `(m−1)`-sets whose determined extension lands back in `μ_n`, at least the chance fraction `\frac{m−1}{n}` have it land *inside `A`*** — i.e. the determined divisor `A + φ(A)` is non-reduced at least at the chance rate. Equivalently, `φ` cannot systematically avoid its own argument.

Two things make this the right atom.

**(a) It is exactly tight on the extremal.** For the phase functional
`Λ(f) = f(0) − γ·[z^m]f` one computes `Λ(P_A) = (−1)^{m−1}∏A` and `Λ(zP_A) = −γ`, so
`φ(A) = (−1)^mγ/∏A ∈ μ_n` **always** (`P = C(n,m−1)`), and then
`∏T = ∏A·φ(A) = (−1)^mγ` is constant — **the product class, re-derived from the machine**. Its `Q`
is the chance count exactly, so 278-B holds with equality: the phase class is the equality case, as
R275 measured. *(And the corresponding word is `w ∝ z^{n−1} − γz^{k}` — R125's binomial word,
re-derived.)*

**(b) It has its own recursion.** Decompose by the landing value: `φ(A) = ζ` ⟺
`u_ζ(P_A) = 0` where `u_ζ(f) := Λ(zf) − ζΛ(f)` — so `P = Σ_{ζ∈μ_n}\big(\#Z_{m−1}(u_ζ) − |D|\big)`,
a **downward recursion in `m`, with the phase functional as its fixed point**. And for the `Q` side,
`ζ ∈ A` means `A = B∪\{ζ\}` with `P_A = (z−ζ)P_B`, so the condition `Λ(zP_A) = ζΛ(P_A)` becomes

> `Λ\big((z−ζ)^2 P_B\big) = 0` — the **double-point** version of the same problem, one level lower.

> ### So the rung-1 half of the prize is: *a level-`(m−1)` simple-point count versus a level-`(m−2)` double-point count, in the ratio `n : m−1`.* Both sides are hyperplane sections of divisor clouds; the recursion is exact; the phase functional is its fixed point.

## 3. Why `e_m` is the only free direction (277-B's core, proved)

`Sym^m(𝔾_m)` has coordinates `e_1,…,e_m`, and the rung-`a` condition is a **codimension-`a` affine
flat** in those coordinates (R274). A flat is "free" — costing `\log_2 n` rather than `\log_2 p` —
exactly when it is a fibre of a **character**, because characters of `𝔾_m` take torsion values on
torsion points. So ask: which characters of `𝔾_m^m` descend to `Sym^m`?

> **Lemma 278-C.** A character of `𝔾_m^m` is `t ↦ ∏_i t_i^{a_i}`; it is `S_m`-invariant iff all
> `a_i` are equal, i.e. iff it is a power of `e_m = ∏_i t_i`. **Hence the multiplicative structure of
> `Sym^m(𝔾_m)` is one-dimensional, generated by `e_m`.**

Two immediate consequences, both of which the campaign had only as measurements:

- **"One free condition = one rung" is now a theorem of two lines.** There is exactly one
  character direction, so exactly one linear condition can be paid in phases; every further
  condition is a genuine `𝔽_p`-condition. This is the source of `δ^*_{list} − δ^*_{mca} = 1/n`.
- **The pancake/ridge picture of R275 §2 is forced.** The cloud is flat in the `e_m` direction and
  in no other, because `e_m` is the only coordinate that is a monomial.

And the **crystal is the other kind of torsion coset**: the antipodal locus is the image of
`\{(t,−t)\}`, a coset of the diagonal subtorus, under `Sym^{m/2}(𝔾_m) → Sym^m(𝔾_m)`. So the two
attack mechanisms are *character fibres* (rung 1) and *pullbacks along an isogeny* (the crystal) —
R177-B's `1+n` degree-2 Möbius pullbacks are the complete list of the second kind. **The
classification of positive-dimensional torsion cosets in these flats is therefore finite and known;
what is missing is only the quantitative Manin–Mumford step.**

## 4. The guessed chain, walked

```
 1. only symmetric character = e_m                        [PROVED here, Lemma 278-C]
 2. descent dichotomy + determination map                 [PROVED here, 278-1/278-2]
 3. exact rung-1 decomposition |R|/m                      [PROVED here, Theorem 278-A]
 4. Inequality 278-B:  Q >= (m-1)P/n                      [OPEN — elementary, finite, new atom]
 5. => rung-1 classification (max = phase class)          [follows from 4]
 6. descend rung 1 -> rung 2 by the rung-preserving fold  [OPEN — the R149/R150 joint]
 7. effective Manin-Mumford on Sym^m(G_m) for codim-a     [OPEN — the standing wall]
 8. cosets classified => extremal = crystal               [follows from 7 + 278-C + 177-B]
 9. the R268 ledger's +3.32 bits                          [OPEN]
10. upstairs: shells >= 2 with the first-shell credit     [reduced here, section 5]
```

Steps 1–3 are new and finished. Step 4 is the new open atom and is *strictly more elementary* than
anything the campaign has been carrying: no theta functions, no lattices, no LP — a counting
inequality about one rational map on subsets of a cyclic group. Step 7 is the same wall as always,
but §3 shortens it: the cosets to be excluded are now a **known finite list**, so what is needed is
a degree bound, not a classification.

## 5. 277-H, done: the first shell cannot obstruct (G2) — it pays

Write `Θ_L(t) = Σ_{j≥0} N_j(L)\,e^{−πtλ_j^2}` with `λ_0 = 0`, `N_0 = 1`, and let `R_L(t)` be the
tail from `j ≥ 2`. Two structural facts:

- `N_1(𝔭̃) = N_1(ℤ^h) = 2h` **exactly** — one free `⟨ζ,−1⟩`-orbit versus the coordinate cross
  (R182); and more generally, since `ι(𝔭̃)` is a torsion-free `ℤ[ζ]`-module on which `ζ` acts without
  nonzero fixed vectors (`Φ_n` irreducible), **every shell of `𝔭̃` has multiplicity divisible by
  `2h`**: `N_j(𝔭̃) = 2h\,M_j` with `M_j ∈ ℤ_{≥0}`, `M_1 = 1`.
- `λ_1^2(𝔭̃) > 1 = λ_1^2(ℤ^h)` — the certificate (R181's rank-1 stability), with the measured value
  `e^γ`.

Therefore, with `Δ_1(t) := 2h\,e^{−πt}\big(1 − e^{−πt(λ_1^2−1)}\big) > 0`, Conjecture 181-A
`Θ_{𝔭̃}(t) ≤ C·Θ_{ℤ^h}(t)` is **equivalent** to

> ### `R_{𝔭̃}(t) \;≤\; C·R_{ℤ^h}(t) \;+\; (C−1)\big(1 + 2h\,e^{−πt}\big) \;+\; Δ_1(t).`

> **The kissing numbers cancel identically, and the first shell contributes a strictly positive
> credit `Δ_1(t)` before the gate is opened.** (G2) is a **shells-`≥2` statement about the integer
> sequence `M_2, M_3, …`**, carrying that credit and the constant term as budget. This is a strictly
> smaller target than the one the campaign has been quoting, and it is pure bookkeeping — no new
> input was used.

## 6. Backtracking: what these rounds kill

**Route E's optimistic form is dead.** R277 hoped the rung-`a` maximum is attained at *low* Hankel
rank, which would let Theorem 151-A finish. But the crystal's condition on the syndrome sequence is
`W_{2i+2} = y_0W_{2i+1}` — the even entries determined by the odd ones, with the odd ones **free**.
A Hankel matrix built from such a sequence is generically of full rank. **The crystal is not a
low-rank object**, so the maximum is not attained at low rank and 151-A cannot finish this way. The
stratification survives as a *decomposition* (and rank 1 is genuinely trivial, as R275 measured),
but its interesting stratum is the generic one — which is where all the difficulty already was.

**Route F stays dead** (Donoho–Stark vacuous; the cause is the subgroup flag, R276 §2).

**Route C cannot carry a bound**, only a statement: the magic-monotone literature is `ℓ^2`-native
and Hamming is not Hilbert (R276 §7, R169-A). Use it for the classification question, never for an
inequality.

**And one thing that survives better than expected**: R277's Route B. §3 shows its core is not
merely a reframing — the character lemma *proves* the one-free-condition law that the campaign had
only measured, and it reduces the standing Laurent/Manin–Mumford wall from "classify the cosets" to
"bound the degree of a known list".

## Fences

Everything in §§1–3 and §5 is proved as displayed and uses nothing beyond linearity of `Λ`, the
factorisation `P_{A∪\{y\}} = (z−y)P_A`, and the character group of `𝔾_m^m`; no computation was run
this round. Theorem 278-A counts codewords of agreement **exactly** `k+1`; codewords of larger
agreement are the `D` term and are bounded only by `|D|`, which is a rung-`≥2` quantity — the
decomposition is exact, the bound on `D` is not. Inequality 278-B is **not proved**; it is
established as equivalent to the rung-1 classification (given `P ≤ C(n,m−1)`, which is trivial) and
verified only through R275's exhaustive measurements at `(8,4)`, `(16,12)`, `(32,28)`. Lemma 278-C
is about `𝔾_m^m` over an algebraically closed field; the descent of characters to the quotient
`Sym^m` is stated at the level of invariant monomials, not with the quotient's coordinate ring
written out. §5's equivalence is algebra, and `λ_1^2 = e^γ` is R170's **measurement**, not a theorem
— the equivalence itself needs only `λ_1^2 > 1`, which is the certificate. §6's Hankel-rank verdict
is a genericity argument, not a proof that no crystal-like family has low rank.

**The prize is not proved.** But the rung-1 half is now a machine with one moving part: an
elementary counting inequality about a single rational map on the subsets of a cyclic group, whose
equality case is the product class and whose failure would be the first thing anyone has ever found
on the cliff face.
