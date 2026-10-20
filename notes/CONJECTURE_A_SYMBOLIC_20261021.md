# Conjecture A, symbolically: the coset-depth factorization, where the count lives, and the arithmetic engine (2026-10-21)

New numbering **CA1, CA2, …** (sections of this note) and harnesses `experiments/cA01_*.py`, independent of the round-note
sections (`§198` and later belong to the parallel session). Tags as in `AGENTS.md`. Standard terms as in
`notes/DIRECTION_FIVE_STATEMENTS_20261020.md` §8. Characteristic zero throughout, `N = 2^K`, `ζ = ζ_N`, `E_X(y) = Π_{x∈X}(1 + xy)`,
`e_k(X) = [y^k]E_X(y)`. A **class** is an antipodal pair `{x, −x} ⊂ μ_N` (there are `N/2`); a subset meets a class in nothing, a
**single** point, or a **double**. A set is **pair-free** if it has no double. **Conjecture A is not proved; the prize is not proved.**

**Target after round note §198.** §198 measured the sporadic zeros of the rate-½, margin-2 windows growing like `2^{0.36N}`, so
the subexponential count `A_spor′` is false. What survives, and what this note aims at, is the **inequality form**

> `|Z_0(ℓ)| ≤ N^{c}·max|𝓕|`, with `max|𝓕| ≍ C(N/2, t/2)` at rate ½ and margin `O(1)`,

that is, every zero carries at most half of the `N` bits of a subset, up to polynomial factors.

---

## CA1. The coset-depth factorization and the transfer of the window functional `[P]`

**(a) Factorization.** Every `T ⊂ μ_N` decomposes uniquely as `T = C_0 ⊔ C_1 ⊔ ⋯ ⊔ C_K`, where `C_i` is a union of `μ_{2^i}`-cosets whose
`2^i`-th powers form a **pair-free** set `Σ_i ⊂ μ_{N/2^i}`. With `y_0 = y` and `y_i = −y^{2^i}` for `i ≥ 1`,

> `E_T(y) = Π_{i=0}^{K} E_{Σ_i}(y_i)`.

*Proof.* `Σ_0` is the set of singles of `T`; the rest `T ∖ Σ_0` is a union of classes, and a class contributes
`(1 + xy)(1 − xy) = 1 − x²y²`, so `E_{T∖Σ_0}(y) = E_{Q_1}(−y²)` with `Q_1 = {x² : x ∈ T ∖ Σ_0} ⊂ μ_{N/2}` (one point per class). Apply the
same split to `Q_1` in the variable `z = −y²`; since `−z² = −y⁴`, the next argument is `−y⁴`, and so on down to `μ_1`. ∎
Harness claim (1).

**(b) Binary expansion.** Taking `[y^j]`:

> `e_j(T) = Σ_{(k_i): Σ_i 2^i k_i = j} Π_i (−1)^{k_i·[i ≥ 1]} e_{k_i}(Σ_i)`.

**(c) Spectator lemma.** If `2^i > j`, only `k_i = 0` occurs, so **`e_j` does not see unions of `μ_M`-cosets with `M > j`**: they can be
added or removed freely on unused classes. Harness claim (2). This is the subgroup mechanism in one line.

**(d) Transfer and death.** Define linear functionals on polynomials:
`φ_1(G) := [y^j](E_{Σ_0}(y)·G(−y²))` and, for `i ≥ 1`, `φ_{i+1}(G) := φ_i(E_{Σ_i}(z)·G(−z²))`. Then `e_j(T) = φ_i(G_i)` for every `i`,
where `G_i` is the product of the factors of depth `≥ i`. The functional `φ_i` sees only the monomials `z^m` with `2^i m ≤ j`, so with
`D = ⌊log₂ j⌋`:

> `e_j(T) = φ_{D+1}(1)`, and `e_j(T) = 0` **iff the functional dies** (becomes `0`) at some depth `i ≤ D + 1`.

The death equation at depth `i + 1` is linear in the `e`-vector of the pair-free set `Σ_i`:

> `φ_{i+1} = 0  ⟺  Σ_k e_k(Σ_i)·φ_i(z^{k+2m}) = 0` for every `m ≥ 0`.

*Structured zeros are early deaths.* Death at depth 1 means `e_{j−2m}(Σ_0) = 0` for all `m ≤ j/2`. For `j` odd, `m = (j−1)/2` gives
`e_1(Σ_0) = 0`, and a pair-free set with vanishing sum is empty (a vanishing sum of `2`-power roots of unity is a sum of antipodal
pairs), so **death at depth 1 for odd `j` is exactly the antipodal family**. For even `j`, `e_0 = 1` appears and death at depth 1 never
happens. A union of `μ_{2^v}`-cosets plus `s` further points is a zero for every position of those points iff `j ∉ [0, s] + 2^vZ`
(binary expansion: `k_0 ≤ s` and `2^v | j − k_0`). Sporadic zeros die only at the last depth, through a coincidence among the values of
the shallow components.

**(e) What each step costs `[D]`.** `φ_i` takes values in `Q(ζ_N)`, while `e(Σ_i)` lies in `Q(ζ_{N/2^i})`. Writing `φ_i` in the basis
`1, ζ, …, ζ^{2^i−1}` of `Q(ζ_N)` over `Q(ζ_{N/2^i})` gives up to `2^i` subfield-valued functionals, and death must kill all of them.
So along a generic path, **the number of conditions doubles at each depth while the unknown set halves**. This is the symbolic form
of the remark in the physics note that an accident must survive every octave.

## CA2. Where the count lives: the singles count `[P]`

**(a) Lemma.** `#{T ⊂ μ_N : T has exactly d singles} = C(N/2, d)·2^{N/2}`, and for fixed size `t`,
`#{T : |T| = t, d singles} = C(N/2, d)·2^d·C(N/2 − d, (t − d)/2)`.
*Proof.* Choose the `d` single classes and their points, then make each other class empty or double. ∎ Harness claim (3).

**(b) Corollary (the extremes are free).** Let `t = N/2 − a` (rate ½, margin `a`). For every `c`, the `t`-subsets with at most `c` singles,
or with at most `c` non-single points (`t − d ≤ c`), number at most `N^{O(a+c)}·C(N/2, t/2)`. **Any family of zeros whose single count,
or non-single count, is `O(1)` satisfies the inequality form of Conjecture A with no arithmetic at all.** This covers the antipodal
family (`d = 0`), the main sporadic shape of §198.3 (an antipodal bulk plus `d = 4` singles), the §198.3 sporadic zeros with bulks of
2–4 pairs (`t − d = O(1)`), and the pair-free part of the reflection families. It does **not** cover the whole reflection family: a mirror
orbit `{x, κ/x, −x, −κ/x}` can hold two doubles, and the reflection family (`≍ 2^{N/2}`) has most of its members at `d ≈ N/4`.

**(c) Consequence.** At rate ½ and bounded margin, the inequality form of Conjecture A is a statement **only about zeros with
`d = Θ(N)` singles and `Θ(N)` doubles**. These are the "random-looking" sets: a uniform subset has about `N/4` singles. There the
required saving is `C(N/2, d) = 2^{Θ(N)}` among the sets with `d` singles. Structured families also live there (the reflection family
with doubles, the coset and Klein families), so the balanced regime holds both structure and sporadic zeros.

**(d) Square-system form `[D]`.** Assign to each class an *odd fibre* `{x}, {−x}` or an *even fibre* `∅, {x, −x}`: a **type** (`2^{N/2}` of
them), and then one bit per class. Summing over all sizes, `|Z(e_j)| = Σ_type #sol(type)`, where `#sol(type)` counts the solutions of
`e_j = 0`, which is `N/2` rational equations (the coordinates in `Z[ζ_N]`), in the `N/2` bits. The inequality form over all sizes is
equivalent to **the average of `#sol(type)` over types being `N^{O(1)}`**. The all-even type gives the antipodal family (all `2^{N/2}`
bit patterns, contributing `1` to the average). The count `2^{N/2}` is therefore the count of a square system: one rational
equation per class, because the half-system `{ζ^r : 0 ≤ r < N/2}` is simultaneously a `Z`-basis of `Z[ζ_N]` and a set of class
representatives.

## CA3. The first open window, `e_3`, exactly; integrality forces Galois invariance `[P]`

**(a) Reduction.** By CA1(b), `e_3(T) = e_3(Σ_0) − e_1(Σ_0)·e_1(Σ_1)`, and depths `≥ 2` are spectators. If `Σ_0 = ∅`, `T` is antipodal. If
`Σ_0 ≠ ∅` then `e_1(Σ_0) ≠ 0`, so `e_1(Σ_1) = q := e_3(Σ_0)/e_1(Σ_0)`. A pair-free sum determines its set (the half-system is a basis),
so `Σ_1` is unique, and it exists iff `q ∈ Z[ζ_{N/2}]` has ternary coordinates; call such `Σ_0` **admissible**. Hence

> `Z(e_3) = 2^{N/2} + Σ_{Σ_0 admissible} 2^{a(Σ_0)}`, `a(Σ_0)` = number of `μ_4`-cosets avoiding `Σ_0` and `√Σ_1`.

At `N = 16` both sides equal `1 056` (brute force over all `2^{16}` subsets), with admissible sizes `{1: 16, 2: 112, 3: 32, 4: 96}`:
single points and pairs (free points on `μ_4`-cosets), triples `{x, xw, xw²}` with `e_1` a cyclotomic unit, and mirror quadruples
(quotient `κ`). Harness claim (4).

**(b) Integrality lemma.** *If `e_1(Σ)` divides `e_3(Σ)` in `Z[ζ_N]`, then the ideal `(e_1(Σ))` is fixed by `σ_3 : ζ ↦ ζ³`, so `σ_3(e_1(Σ))/e_1(Σ)`
is a unit.* *Proof.* Newton: `6e_3 = p³ − 3p·p_2 + 2p_3` with `p = e_1(Σ)`, `p_2 = Σx²`, and `p_3 = Σx³ = σ_3(p)`. So `p | 2σ_3(p)`. Write
`(p) = (π)^v𝔞` with `π = 1 − ζ` and `𝔞` prime to `2`. Since `(π)` is Galois-stable, `𝔞 | σ_3(𝔞)`, and equal norms give `𝔞 = σ_3(𝔞)`. ∎
Since `⟨3⟩ ⊂ (Z/N)^×` has fixed field `Q(√−2)`, the prime-to-2 part of `(e_1(Σ))` is extended from `Z[√−2]`. Harness claim (5): every
admissible `Σ_0` at `N = 16` passes.

**(c) Parity propagation.** Split an admissible `Σ = A ⊔ ζB` with `A, B ⊂ μ_{N/2}` (even part `ζ^{2a} ↔ ζ_{N/2}^a`, odd part `ζ·ζ_{N/2}^b`),
so that `e_k(Σ) = Σ_i ζ^i e_{k−i}(A)e_i(B)`. Comparing the two components of `e_3(Σ) = q·e_1(Σ)` in
`Q(ζ_N) = Q(ζ_{N/2}) ⊕ ζQ(ζ_{N/2})`:
`e_3(A) + ζ_{N/2}e_1(A)e_2(B) = q·e_1(A)` and `e_2(A)e_1(B) + ζ_{N/2}e_3(B) = q·e_1(B)`. Hence, when `A, B ≠ ∅`,

> `q = r_A + ζ_{N/2}e_2(B) = e_2(A) + ζ_{N/2}r_B`, with `r_X = e_3(X)/e_1(X) ∈ Z[ζ_{N/2}]`, and `g(A) = ζ_{N/2}·g(B)`, `g = s_{21}/s_1`.

Integrality descends to both parity classes, and the two halves are tied by one equation between the values of the ratio of
Schur functions `s_{21}/s_1`. Harness claim (6).

**(d) What remains for `e_3`.** The `d` classes of an admissible `Σ_0` meet at least `⌈d/2⌉` of the `N/4` cosets of `μ_4`, so each contributes at
most `2^{N/4 − d/2}`. The inequality form for `e_3` (all sizes) therefore holds if
`A_d := #{admissible Σ_0, |Σ_0| = d} ≤ N^{O(1)}·2^{N/4 + d/2}`. By (b), `A_d` is at most the number of pair-free `d`-sets whose
sum generates a `σ_3`-invariant ideal. A random pair-free sum generates an ideal of norm about `d^{N/4}`, and invariance under the
order-`N/4` group `⟨σ_3⟩` is a codimension-`Θ(N)` arithmetic condition. Proving that only `N^{O(1)}·2^{N/4+d/4}` sums pass is the open
step. It is a statement about Galois-invariant principal ideals generated by sums of roots of unity, not about families.

## CA4. Milestone: how this moves toward the proof

* **Proved here:** the factorization and spectator lemma (CA1); zeros are deaths of a transferred functional, and the antipodal
  family is exactly death at depth 1 (CA1(d)); the singles count, which proves the inequality form for every family with `O(1)` singles
  or `O(1)` non-singles at rate ½ (CA2(b)), including §198's main sporadic shape; the exact `e_3` reduction, the integrality lemma and the parity propagation (CA3).
* **Reformulated:** the inequality form is a square system, `N/2` rational equations in `N/2` bits, averaged over types (CA2(d)). The
  only regime needing proof is `d, t − d = Θ(N)` (CA2(c)).
* **The engine, as I read it `[D]`:** what separates sporadic zeros from structured ones is **integrality**. Deeper components contribute
  algebraic integers, so a late death forces a divisibility among shallow quantities, and divisibility in `Z[ζ_N]` forces Galois
  invariance of principal ideals (CA3(b)). Structured zeros pass with trivial quotients: zero, a root of unity (reflection, quotient
  `κ`), or a cyclotomic unit (short progressions).
* **Next:** (i) the general-`j` integrality lemma: at the last death `φ_D(z^0) + e_1(Σ_D)φ_D(z) = 0`, so `φ_D(z) | φ_D(1)`, and Newton's
  identities convert this divisibility into Galois invariance of an ideal built from the shallow power sums; (ii) a count of pair-free
  sums whose ideal is invariant under `⟨σ_3⟩`, in the balanced regime of CA2(c).

**Status.** CA1(a)–(d), CA2(a)–(b), CA3(a)–(c) `[P]`, harness `experiments/cA01_depth_transfer.py`; CA1(e), CA2(d), CA3(d), CA4 `[D]`.
Conjecture A is not proved. The prize is not proved.
