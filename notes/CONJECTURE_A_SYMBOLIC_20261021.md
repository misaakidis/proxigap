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
`[X]` (CA9(g)) The clause "`max|𝓕| ≍ C(N/2, t/2)`" is false in general: the largest family depends on the line. At `N = 32`, `t = 14`, the
window `e_7` vanishes on every (coset of `μ_8`) ∪ (6 further points), a family of `4·C(24, 6) = 538 384` sets, 47 times `C(16, 7)`. The target is
`|Z_0(ℓ)| ≤ N^c·max|𝓕(ℓ)|` with the maximum taken over the families of the given line; `C(N/2, t/2)` is a lower bound for it on every odd window.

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

## CA5. Conjecture A modulo 4: the threshold relaxation `[P]`, near-exact `[T]`

**(a) Relaxation.** For any polynomial `D` in the `e_k` with integer coefficients, `Z_0(D) ⊂ Z_4(D) := {T : D(T) ∈ 4Z[ζ_N]}`. The modulus is
the threshold one: `|Z[ζ_N]/4| = 4^{N/2} = 2^N`, the number of subsets of `μ_N`, so the "random" term of `|Z_4|` is `O(1)` and everything
above it is structure.

**(b) Two layers.** Fix a fold (`S1` singles, `S2` doubles; `d = |S1|`) and a base point `T_+` with that fold. Flipping the singles in `B ⊂ S1`
multiplies `E_T` by `Π_{x∈B}(1 − xy)/(1 + xy)`, and `1 − xy = (1 + xy) − 2xy`, so

> `E_T(y) ≡ E_{T_+}(y)·(1 − 2Σ_{x∈B} xy/(1 + xy))  (mod 4)`,  hence `D(T) ≡ D(T_+) − 2ℓ_F(β)  (mod 4)`,

with `ℓ_F` linear over `F_2` in the flip vector `β`. Modulo 2 the value depends only on the fold. Since `Z[ζ_N]/2 = F_2[x]/(x^{N/2}+1) =
F_2[Z/(N/2)] =: A`, it is `D̄(M_F)`, computed from `Ē(y) = Π_r(1 + g^ry)^{m_r}` for the folded multiset `M_F` (multiplicities 0, 1, 2).
Therefore

> `|Z_4(D)| = Σ_{folds F : D̄(M_F) = 0} 2^{d − ρ_F}·[the affine system ℓ_F(β) = τ_F is consistent]`, `ρ_F = rank ℓ_F`.

For a single window `e_j`: `ℓ_F(β) = Σ_{m=1}^{j} ē_{j−m}(M_F)·p_m(B)`, `p_m(B) = Σ_{r∈B} g^{rm}`. This is Newton's identity in characteristic 2,
with `p_m = Fr^{v_2(m)}∘σ_{m/2^{v_2(m)}}` applied to `p_1(B)`.

**(c) Near-exactness `[T]`.** At `N = 16` (all `C(16,6)` sets) the characteristic-zero count equals the mod-4 count, and the mod-8 count,
on all 12 odd windows of rate ½ and margin 2. At `N = 32`, `t = 14`, exhaustively:

| window | `e_7` | `e_5` | `e_3` | `D_{2,9}` | `D_{3,6}` | `D_{4,7}` | `D_{5,8}` | `D_{1,10}` | `D_{6,7}` |
|---|---|---|---|---|---|---|---|---|---|
| characteristic 0 | 723 280 | 11 440 | 28 048 | 555 600 | 28 048 | 28 048 | 21 776 | 11 440 | 11 440 |
| mod 4 | 904 400 | 11 440 | 28 048 | 568 272 | 28 048 | 28 048 | 23 056 | 11 440 | 11 440 |

The two counts agree on 6 of 9 windows and are within 25 % on the rest; the excess sits at large single counts. **Conjecture A, as far
as it can be computed, is a statement modulo 4.**

## CA6. The characteristic-2 descent theorem: windows whose zeros are exactly the antipodal sets `[P]`

Notation: `M = N/2 = 2^m`; `A_c := F_2[Z/2^c] = F_2[w]/w^{2^c}` with `g = 1 + w`; `ε` = augmentation (`g ↦ 1`); the reductions `A_c → A_{c′}`
(`c′ < c`) are ring maps. In `A_c` with `H = 2^{c−1}`: `g^H = 1 + w^H`, `(w^H)² = 0`, and `w^H·x = 0 ⟺ x ∈ w^HA_c`, so `w^HA_c ≅ A_{c−1}`.

**Lemma (pair expansion).** In `A_c`, for a unit `u` and `P = 1 + uy`:
(i) `(1 + ug^Hy)² = P²` and `P·(1 + ug^Hy) = P²·(1 + w^H·uy/(1 + uy))`;
(ii) `u/(1 + uy) + ug^H/(1 + ug^Hy) = w^H·u/(1 + u²y²)`;
(iii) `u/(1 + u²y²) + ug^H/(1 + u²g^{2H}y²) = w^H·u/(1 + u²y²)`.
*Proof.* `g^H = 1 + w^H` with `(w^H)² = 0`. For (ii), `f(v) = v/(1 + vy)` gives `f(u + uw^H) = f(u) + uw^H/(1 + uy)²`, and `(1 + uy)² = 1 + u²y²` in
characteristic 2. For (iii), `g^{2H} = 1` in `A_c`. ∎

**Theorem.** Let `t` be even, `D = D_{j,j′}` an odd window (`j + j′` odd), and

> `κ₁ = C(t−1, j−2)C(t−1, j′+1) + C(t−1, j)C(t−1, j′−1)`, `κ₂ = [y^jz^{j′+1}](y² + z²)(1 + yz)(1+y)^{t−2}(1+z)^{t−2}`  (mod 2).

If `κ₁ = κ₂ = 1`, then `D(T) ∉ 2Z[ζ_N]` for every non-antipodal `t`-set `T`. Hence **the characteristic-zero zero set of `D` is exactly the
`C(N/2, t/2)` antipodal `t`-sets**, for every `N = 2^K`: no sporadic zeros, no other families.

*Proof.* By CA5(b) it suffices to show `D̄(M_F) ≠ 0` for every fold with `S1 ≠ ∅`. We use `D = [y^jz^{j′+1}](z − y)E(y)E(z)` (round note §179.1).
*Step 0.* Let `a` be the least level at which some residue class mod `2^a` holds an odd number of singles. Then `a ≥ 1` because `|S1| ≡ t ≡ 0`,
and `a ≤ m` because `S1 ≠ ∅`. Put `H = 2^{a−1}`, and let `O ⊂ Z/2^{a−1}` be the nonempty set of residues whose two lifts both hold an odd
number of singles. In `A_a`, Lemma (i) gives
`Ē(y) = R(y)²(1 + w^H·yS(y))`, with `R = Π_ρ(1 + g^ρy)^{n_ρ}` (`deg R = t/2`) and `S(y) = Σ_{ρ∈O} g^ρ/(1 + g^ρy)`.
The term `[y^jz^{j′+1}](y + z)R(y)²R(z)²` vanishes because `j + j′` is odd. Hence `D̄ = w^H·X` with
`X = [y^jz^{j′+1}](y + z)R(y)²R(z)²(yS(y) + zS(z)) ∈ A_{a−1}`, and `D̄ ≠ 0` iff `X ≠ 0`. Under `ε`: `R ↦ (1+y)^{t/2}`, `S ↦ |O|/(1+y)`, and
`y/(1+y) + z/(1+z) = (y+z)/((1+y)(1+z))`, so `ε(X) = |O|·κ₁`.
*Step 1.* If `|O|` is odd, `X ≠ 0`. Otherwise let `c ≥ 1` be the least level at which `O` meets a class mod `2^c` an odd number of times, and
`O′ ⊂ Z/2^{c−1}` the representatives of the odd pairs. By Lemma (ii), in `A_c`: `S ≡ w^{2^{c−1}}·T_{O′}` with `T_{O′}(y) = Σ_{σ∈O′} g^σ/(1 + g^{2σ}y²)`.
So `X ≡ w^{2^{c−1}}·Y(O′)`, with `Y(O′) = [y^jz^{j′+1}](y+z)R(y)²R(z)²(yT_{O′}(y) + zT_{O′}(z))`. Since
`y/(1+y)² + z/(1+z)² = (y+z)(1+yz)/((1+y)²(1+z)²)`, we get `ε(Y(O′)) = |O′|·κ₂`.
*Step 2.* By Lemma (iii), passing to the least odd level of `O′` maps `Y(O′)` to `w^{2^{c′−1}}·Y(O″)`, with the same form and augmentation `|O″|·κ₂`.
The levels strictly decrease, and a nonempty set at level 0 has one element. So some stage has odd size and augmentation `κ₂ = 1`, and
unwinding gives `D̄(M_F) ≠ 0`. Antipodal sets are zeros of every odd window (`e_odd = 0` on them). ∎

**Special cases and extent.** For `D = e_{j′}` (`j = 0`): `κ₁ = C(t−1, j′−1)` and `κ₂ = C(t−2, j′−1)`. At `t = N/2 − 2` the criterion holds iff
`j′ ≡ 1 (mod 4)`: e.g. `e_5`, `e_9`, `e_{13}` at `N = 64`. Two-column examples at `N = 32` are `D_{1,10}` and `D_{6,7}`. Among the odd windows of rate ½
and margin 2 the criterion holds on **8 of 12** (`N = 16`), **32 of 56** (`N = 32`) and **128 of 240** (`N = 64`), about half. At `N = 16` and `32`
(all folds) and at `N = 64` (200 000 random folds per window) it coincides on every window with the observed absence of non-antipodal
mod-2 zeros, so mod 2 decides exactly these windows. Harness `experiments/cA02_char2_descent.py`
(about 2.5 min; helper `experiments/cA02_folds.c`; scratch logs in `notes/o026_scripts/cA_mod4_20261021/`).

**General lines.** For a line whose window is a Plücker combination `Σ p_{ii′}M_{ii′}` with coefficients in `Z[ζ_N]`, scaled so that one coefficient
is a unit, the same descent applies term by term. The coefficients only enter through their augmentations, so the criterion becomes
`Σ ε(p̄_{ii′})κ_s(i, i′) = 1` for `s = 1, 2`, two linear conditions over `F_2` on the line `[D]` (to be written out with a harness).

## CA4. Milestone (first): how this moves toward the proof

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

## CA7. Milestone (second): where the proof stands, and the next step

* **Closed, for every `N = 2^K`:** every odd window with `κ₁ = κ₂ = 1` has exactly the antipodal sets as its characteristic-0 zeros (CA6). That
  is half of the odd windows of rate ½ and margin 2 (128 of 240 at `N = 64`). This is Conjecture A in its sharpest form for them:
  `|Z_0| = max|𝓕| = C(N/2, t/2)`, with no polynomial factor and no sporadic zeros. The proof is a parity computation down the 2-adic tower of
  the singles. At the first level where the singles are unbalanced the window is `w^{2^{a−1}}` times an element whose augmentation is `κ₁`, and
  each further level contributes one nilpotent first-order factor and the parity `κ₂`. No families, censuses or subcases enter.
* **Open:** the windows with `κ₁κ₂ = 0`, for example `e_3`, `e_7`, `D_{2,9}` and `D_{5,8}` at `N = 32`. Mod 2 admits non-antipodal folds there; mod 4 cuts the count to
  within 25 % of the exact count (CA5(c)); the reflection families, the coset families and the sporadic zeros of §198 all live here.
  **Next step, same method:** when `κ₁ = 0` (or `κ₂ = 0`) the augmentation of `X` (or `Y`) vanishes, so take the next `w`-digit. It is the first
  place where the residues of `O` and the shape of `R` enter, and its vanishing should be the precise condition for the non-antipodal
  families, with the sign layer of CA5(b) supplying the rest. Also open: odd `t` (margin 3 at rate ½; no antipodal sets, the imbalance
  starts at level 0), and the general-line criterion of CA6 written out with a harness.

**Status.** CA5(a)(b) and CA6 `[P]`; CA5(c) and the extent counts `[T]`, harness `experiments/cA02_char2_descent.py`; CA7 `[D]`. Conjecture A is
not proved in general. The prize is not proved.

## CA8. Odd `t` and every margin: which monomial lines the descent decides `[P]`, extent `[T]`

**(a) Odd `t` `[P]`.** Let `|T| = t` be odd and `D = D_{j,j′}` any window. Put `K = C(t, j−1)C(t, j′+1) + C(t, j)C(t, j′)` and `κ₁` as in CA6 (mod 2). If
`(K, κ₁) ≠ (0, 0)` then **`D(T)` is odd for every `t`-subset `T ⊂ μ_N`**, so `D` has no characteristic-0 zero at all.
*Proof.* `|S1| ≡ t` is odd, so the imbalance is at level 0. In `A_1 = F_2[w]/w²`, write `m_0, m_1` for the folded multiplicities of the even and odd
residues. Then `(1 + gy)^{m_1} = (1 + y)^{m_1} + m_1wy(1 + y)^{m_1−1}`, so `Ē(y) = (1+y)^t + m_1wy(1+y)^{t−1}`, and
`D̄ ≡ K + m_1κ₁w (mod w²)`, by the same identity `y/(1+y) + z/(1+z) = (y+z)/((1+y)(1+z))`. If `K = 1` we are done. If `K = 0` and `m_1` is odd we are done.
If `K = 0` and `m_1` is even, then `m_0 = t − m_1` is odd. Multiplying `T` by `ζ` swaps the parity classes and multiplies `D` by the unit `ζ^{j+j′}`,
which reduces to the first case. ∎ Checked over all folds at `N = 16` (`t = 5, 7`) and `N = 32` (`t = 13, 11`).

**(b) Every margin `[P]`.** At margin `a` the bad sets of the monomial line `(x^{k+c₁}, x^{k+c₂})` kill all consecutive `2 × 2` minors of the window,
`D_{t−c₂+1+s, t−c₁+s}` for `s = 0, …, a−2`. Hence:
* `t` odd: one minor with `(K, κ₁) ≠ (0, 0)` means **no bad set**;
* `t` even: one even minor with `K = 1` means **no bad set** (it is a 2-adic unit, §198.1(a) for every even `t`); one odd minor with
  `κ₁ = κ₂ = 1` means **only antipodal bad sets** (CA6).
Checked against exact bad-set counts for all 28 lines at `N = 16`, margins 3 and 4.

**(c) Extent `[T]`** (pure binomial parity, harness `experiments/cA03_margins.py`, about 45 s). At rate ½ the decided fractions are the same at
`N = 128, …, 1024`. At the prize horizon `N = 256` (8128 coordinate lines per margin):

| margin `a` | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| no bad set | 4096 (1/2) | 5120 (5/8) | 3072 (3/8) | 5632 (11/16) | 3072 (3/8) |
| only antipodal | 2048 (1/4) | 0 | 2560 (5/16) | 0 | 1536 (3/16) |
| open | 1984 | 3008 | 2496 | 2496 | 3520 |

**(d) What is left, read correctly `[D]`.** A decided line has `|Z_0| ≤ C(N/2, t/2)`. So every line carrying a family larger than the antipodal
one lies in the open part by necessity: the `e_7`-type windows with sporadic zeros, the reflection and Klein lines. The descent has
removed the lines whose zeros the first two 2-adic digits already decide, and Conjecture A is now a statement about the open
quarter, in the one form where every remaining family lives.

**Status.** (a), (b) `[P]`; (c) `[T]`; (d) `[D]`. Conjecture A is not proved in general. The prize is not proved.


## CA9. The window Newton identity: the descent in one line, and the exact mod-4 count `[P]`

**(a) Window Newton identity `[P]`.** For every finite `T` and every window `D_{a,b} := e_ae_b − e_{a−1}e_{b+1} = [y^az^{b+1}](z − y)E(y)E(z)`,

> `(j + j′)·D_{j,j′} = Σ_{m≥1} (−1)^{m−1} p_m(T)·(D_{j−m,j′} + D_{j,j′−m})`,  `p_m(T) = Σ_{x∈T} x^m`.

*Proof.* Apply the Euler operator `y∂_y + z∂_z` to `(z − y)E(y)E(z)`. On `y^jz^{j′+1}` it multiplies by `j + j′ + 1`. On the right it gives
`(z−y)E(y)E(z)·(1 + Σ_m(−1)^{m−1}p_m(y^m + z^m))`, because `yE′/E = Σ_m(−1)^{m−1}p_my^m`, and `[y^jz^{j′+1}](y^m + z^m)(z − y)E(y)E(z) = D_{j−m,j′} + D_{j,j′−m}`. ∎

Modulo 2, `p_m(T) ≡ p_m(S1)` (a double contributes `2x^m`), and for an odd window `j + j′` is a unit, so `D̄ = Σ_m p_m(S1)·(D̄_{j−m,j′} + D̄_{j,j′−m})`.
Every `p_m(S1)` is a Galois conjugate of `s := p_1(S1) = Σ_{r∈S1} g^r` raised to a power of 2 (`p_{2^e m′} = σ_{m′}(s)^{2^e}`). Since `A` is local with
ideals `(w^v)`, **`D̄ ∈ s·A` for every odd window and every fold.**

**(b) The flip operator `[P]`.** Let `x ∈ T` be a single. Replacing `x` by `−x` changes `D_{j,j′}` by `2x·W_{j,j′}(T ∖ x)` modulo 4, where
`W_{j,j′} := e_{j−2}e_{j′+1} − e_je_{j′−1}` is the same window with its columns three apart. (Indeed `E_{T′} = E_T − 2xyE_{T∖x}`; expanding the two products,
the middle terms cancel in pairs.) So the linear map of CA5(b) is

> `ℓ_F(b) = Σ_{r∈B} g^r·W̄(F ∖ r) = Σ_{r∈B} C_F(g^r)`, with `C_F(u) := [y^jz^{j′+1}](y+z)²Ē(y)Ē(z)·u/((1+uy)(1+uz)) = Σ_{m≥1}(D̄_{j−m,j′} + D̄_{j,j′−m})u^m`.

The second form holds because `Ē/(1 + g^ry) = Ē_{F∖r}` for `r ∈ F`. Identity (a) then reads **`D̄(F) = ℓ_F(s)`**: the window of a fold is the flip
operator applied to the sum of its singles. Flipping all singles sends `T` to `−T` and negates `D`.

**(c) One parity `[P]`.** For every fold, `ε(C_F(u)) = C⁰(u) := [y^jz^{j′+1}](y+z)²(1+y)^t(1+z)^t·u/((1+uy)(1+uz)) ∈ F_2[u]`. Its value and its derivative
at `u = 1` are the two parities of CA6.
* `C⁰(1) = κ₁`.
* `C⁰′(1) = κ₂`, because `d/du[u/((1+uy)(1+uz))] = (1 + u²yz)/((1+uy)(1+uz))²` in characteristic 2.

The two are equal for even `t`. Their difference is `κ₁ − κ₂ = [y^jz^{j′+1}](y+z)³(1+y)^{t−2}(1+z)^{t−2}`. Every monomial of
`(y+z)³(1+y²)^{t/2−1}(1+z²)^{t/2−1}` has odd total degree, while `j + j′ + 1` is even, so the coefficient is zero. Write **`κ := κ₁ = κ₂`**. Checked for all even
`t < 160`.

**(d) Theorem (the descent in one line).** If `κ = 1`, then for every fold `F` the operator `ℓ_F` is injective on `A`. Hence `D̄(F) = ℓ_F(s) ≠ 0`
unless `S1 = ∅`, and `v_w(D̄(F)) = v_w(s)`.
*Proof.* Write `ℓ_F(b) = Σ_m C_m·p_m(b)` with `p_m = Fr^e∘σ_{m′}`, which is additive.
* If `v(b) ≥ 1`: `σ_{m′}(b) − b` and `Fr^e(b)` (`e ≥ 1`) have valuation `> v(b)`. So `ℓ_F(b) ≡ C′_F(1)·b mod w^{v(b)+1}`, and `ε(C′_F(1)) = κ₂ = 1`.
* If `v(b) = 0`: `ε(ℓ_F(b)) = ε(C_F(1))·ε(b) = κ₁ = 1`.

Either way `v(ℓ_F(b)) = v(b) < M`. ∎

This is CA6 without the tower: the tower's binary number `2^{a−1} + 2^{c−1} + ⋯` is `v_w(s)`, read digit by digit. For odd `t`, `s` is a unit, and the same line gives the `κ₁` half of CA8(a).
Checked: `ℓ_F` has rank `M` on random folds for every `κ = 1` window at `N = 32`, and for 24 of them at `N = 64`. At `N = 32`, `v_w(D̄) ≥ v_w(s)` on every
window, with equality exactly when `κ = 1`.

**(e) The exact mod-4 count `[P]`, numbers `[T]`.** By (b) and CA5(b),

> `|Z_4(D)| = C(M, t/2) + Σ_{F : S1 ≠ ∅, ℓ_F(s) = 0} [τ_F ∈ ℓ_F(V_{S1})]·2^{dim ker(ℓ_F|V_{S1})}`, with `V_{S1} = span{g^r : r ∈ S1}` and `τ_F = D(T_F)/2 mod 2`
> for one base point `T_F` of the fold.

`s ∈ ker` on every surviving fold. Checked: the formula equals the brute-force mod-4 count on all 12 odd windows at `N = 16`. At `N = 32` it reproduces all
nine mod-4 counts of CA5(c) (all `3^16` folds, about 25 s). On the open windows at `N = 32` (kernel census: scratch run `kerL.c`, log
`notes/o026_scripts/cA_mod4_20261021/kerL32_raw.txt`):

| window | `e_3` | `e_7` | `D_{2,9}` | `D_{5,8}` |
|---|---|---|---|---|
| surviving non-antipodal folds | 19 080 | 365 544 | 347 112 | 18 632 |
| largest `dim ker(ℓ_F|V_{S1})` | 5 | 10 | 9 | 7 |
| `Σ 2^{dim ker}` over them | 70 240 | 3 829 280 | 3 242 528 | 79 072 |
| non-antipodal mod-4 zeros (after `[τ_F ∈ im]`) | 16 608 | 892 960 | 556 832 | 11 616 |

**(f) What remains: one operator with no leading term `[D]`, kernels `[T]`.** When `κ = 0`, `ε(C_F(1)) = ε(C′_F(1)) = 0`, so `ℓ_F` raises every valuation.
Both layers, the fold condition `ℓ_F(s) = 0` and the sign count `2^{dim ker}`, are then decided by its next terms.

The generic part of the operator is `ℓ⁰(g^r) := C⁰(g^r)`. Example: at `t = 2^m − 2`, `e_{2^e−1}` has `C⁰(u) = u(1+u)^{2^e−2} = Σ_{o odd < 2^e} u^o`, so
`ℓ⁰ = Σ_{o odd < 2^e} σ_o` acts level by level on `Z/M = ⊔_v 2^v(Z/2^{m−v})^×` as multiplication by `τ = Σ_o[o]` in `F_2[(Z/2^{m−v})^×]`.
* For `e_3`, `τ = 1 + [3]`, and the kernel is the `⟨3⟩`-fixed part: `dim ker ℓ⁰ = 2log₂M − 1` (two `⟨3⟩`-orbits on each level with `m − v ≥ 3`, one on the other three). This is a sign layer of polynomial size.
* For `e_7` at `M = 16`, `τ = (1 + [5])(1 + [−1][5²])`, and the kernel has dimension `5 + 3 + 2 + 1 + 1 = 12`.

Over all `κ = 0` windows, `dim ker ℓ⁰` takes its least value `2log₂M − 1` on 8 of 24 (`N = 32`), 32 of 112 (`N = 64`) and 128 of 480 (`N = 128`). At `N = 32`
these are `e_3`, `D_{3,6}`, `D_{4,7}` (call them **tame**). The largest values are `12, 26, 54` (`e_7`, `e_15`, …; **wild**).

The coset family of (g) is the extreme case: there `W̄(F ∖ r) = ē_6(F ∖ r) = 0` for every single, so `ℓ_F|V_{S1} = 0` and every sign is free.

**(g)** The `[X]` of the header: `max|𝓕|` is line-dependent (harness claim (6)).

**Status.** (a)–(d) `[P]`; the formula in (e) `[P]`, its numbers `[T]`; (f) `[D]` with the kernel dimensions `[T]`. Harness `experiments/cA04_window_newton.py`
(about 35 s; helper `experiments/cA04_z4count.c`). Conjecture A is not proved in general. The prize is not proved.

## CA10. The 2-adic tower: one affine system per level, all governed by the flip operator `[P]`

Notation: `π = 1 − ζ`; for `1 ≤ c ≤ K` put `H = 2^{c−1}` and `L = 2^{K−c}`. The **level-`c` histogram** of `T` is `n_σ = #{x ∈ T : x ≡ σ mod 2^c}`
(`σ ∈ Z/2^c`, `x` the exponent of `ζ^x`). Put `Z^{(c)} := {T : D(T) ≡ 0 mod π^{2^c}}`. Then `Z^{(K−1)}` is the mod-2 (fold) condition and `Z^{(K)} = Z_4`,
since `π^N` and `4` are associates. For a histogram `n̄` the flip operator `ℓ_{n̄}` is CA9(b) computed in `A_{c−1}`.

**(a) Tower lemma.** For `c ≤ K − 1`, `Z[ζ_N]/π^{2^c} = A_c = F_2[Z/2^c]`, so `D mod π^{2^c}` depends only on the level-`c` histogram. Let `T` and `T′`
have the same level-`(c−1)` histogram `n̄`, and suppose `T′` arises by moving, inside each class `ρ mod 2^{c−1}`, some points from residue `ρ` to
`ρ + H (mod 2^c)`. Put `β := Σ_{moved} g^ρ ∈ A_{c−1}` (only parities count). Then

> `D(T′) − D(T) ≡ π^{H}·ℓ_{n̄}(β)  (mod π^{2^c})`.

For `c = K` this is CA9(b), with `π^{M}` an associate of `2`.
*Proof.* In `A_c`, `g^{ρ+H} = g^ρ(1 + w^H)` and `(w^H)² = 0`, so each moved point multiplies `Ē` by `1 + w^H·g^ρy/(1 + g^ρy)`. Then
`Λ(ĒĒ·(g^ρy/(1+g^ρy) + g^ρz/(1+g^ρz))) = C(g^ρ)`, and products of these first-order factors add. ∎

So the zero condition at level `c`, given level `c − 1`, is **affine in the parity vector of the refinement, with linear part `ℓ_{n̄}`**: the same operator
at every level, computed for the coarser histogram. Conjecture A modulo 4 is a tower of `K` such systems, of sizes `1, 2, 4, …, N/2` (the new
`π`-adic digits).

**(b) The descent theorem, read on the tower.** If `κ = 1`, every `ℓ_{n̄}` is injective (the proof of CA9(d) works in every `A_{c−1}`). Start from `n^{(0)} = (t)`
and go up one level at a time. At an even histogram (all counts even) the even refinement is a solution, because `Λ` of a square vanishes on an odd window.
By injectivity it is the only solution, so the next histogram is again even. At level `K − 1` the fold has no singles. So "the antipodal sets are all
the zeros" means exactly: **at every level the only solution is the even refinement.**

**(c) Exact level count `[P]`.** In the fiber over `n̄`, the number of `T` whose refinement has parity vector `β` is `Π_ρ W_ρ(β_ρ)`, where
`W_ρ(b) = Σ_{k≡b} C(L, n_ρ − k)C(L, k) = ½(C(2L, n_ρ) + (−1)^{b + n_ρ/2}C(L, n_ρ/2)·[n_ρ even])`. Hence, with `τ_{n̄}` the defect of the base refinement,

> `|Z^{(c)}| = 2^{−H} Σ_{n̄ ∈ Z^{(c−1)}} Σ_{μ ∈ A_{c−1}^*} (−1)^{μ(τ_{n̄})} Π_{ρ: μ(C_{n̄}(g^ρ)) = 0} C(2L, n_ρ) · Π_{ρ: μ(C_{n̄}(g^ρ)) = 1} (−1)^{n_ρ/2}C(L, n_ρ/2)[n_ρ even]`.

* The `μ = 0` term is `2^{−H}|Z^{(c−1)}|`: each level costs its `2^{c−1}` new digits, as it would for a random function.
* Every other term counts sets that are **paired at level `c`** on the classes `R_μ = {ρ : μ(C_{n̄}(g^ρ)) = 1}`. Here `C(L, n/2)` is the number of
  `n`-subsets of a class that are unions of pairs of a fixed perfect matching between its two halves.
* The pairing ratio `C(L, n/2)/C(2L, n)` is at most `1/3` when `L ≥ 2` and `0 < n < 2L`. It equals 1 only on empty or full classes, and at the top level
  (`L = 1`), where a double is exactly a pair.

Checked against brute force at `N = 16` on every level and every odd window.

**(d) Reading `[D]`.** The tower separates two effects.
* **Coarse levels (`L` large).** The bias terms are exponentially small, and each level cuts the count by `2^{rank ℓ_{n̄}}`.
* **Fine levels (`L = 1, 2, 4, …`).** The bias terms are pairing structures: antipodal pairs at the top level, `μ_4`-type quadruples one level down, and so on.
  These are the families.

Conjecture A modulo 4 therefore needs exactly two inputs. (i) A rank estimate: `rank(ℓ_{n̄}|V_{supp n̄}) ≥ |supp n̄| − O(log N)` away from pairing structure; for
the tame windows this holds for the generic operator (CA9(f)). (ii) For the codes `𝒞(n̄) = {(μ(C_{n̄}(g^ρ)))_ρ}`, few words supported on high-bias
classes. Summing (c) over `μ` gives the level inequality
`|Z^{(c)}| ≤ Σ_{n̄∈Z^{(c−1)}} #T(n̄)·2^{−rank ℓ_{n̄}}·Σ_{λ∈𝒞(n̄)} Π_{ρ∈supp λ} δ_ρ`, with `δ_ρ = C(L, n_ρ/2)/C(2L, n_ρ)`.

**(e) Literature `[D]`** (scout report, this session). No published result counts subsets of a multiplicative subgroup with prescribed `e_1, …, e_m` for
`m ≥ 2`. Li–Wan (arXiv:0708.2456) solve `m = 1` and announce `m > 1` as future work. Zhu–Wan (arXiv:1101.0289) need large subgroups. Effective
Manin–Mumford (Aliev–Smyth arXiv:0704.1747, Martinez arXiv:1509.05898) counts cosets, with constants exponential in the dimension `t ≍ N`. Two identities
are worth recording. Since `E_T(y)E_{T^c}(y) = 1 − y^N`, `e_k(T) = (−1)^k h_k(T^c)` for `k < N` (De Carli–Laporta, arXiv:2609.09232). And `D_{j,j′}` is the
dual Jacobi–Trudi minor `s_{(2^j, 1^{j′−j})}`.

**Status.** (a)–(c) `[P]`; (d)–(e) `[D]`. Harness `experiments/cA05_tower.py` (about 7 s). Conjecture A is not proved in general. The prize is not proved.

## CA11. Milestone (third): where the proof stands

* **Closed, every `N = 2^K`, with a three-line proof (CA9(d)).** Every odd window with `κ = C(t−1, j−2)C(t−1, j′+1) + C(t−1, j)C(t−1, j′−1) ≡ 1` has the
  antipodal sets as its only zeros. The proof is one identity and one valuation count: `D̄ = ℓ_F(s)` (window Newton plus flip derivative), and `ℓ_F` is
  injective when `κ = 1`. With CA8 this decides one half to three quarters of the monomial lines at every margin.
* **Reformulated exactly (CA9(e), CA10).** For every window, the mod-4 zero set (the threshold relaxation, within 25 % of the true count at `N = 32` and exact on
  six of the nine windows tested) is a tower of `K` affine `F_2`-systems. All of them are governed by one operator, `ℓ_n(g^ρ) = C_n(g^ρ)`, built from one
  binomial-type polynomial `C_n(u)` of the histogram. The count at each level is "random term + pairing terms", in closed form.
* **Open, and now precisely located.** `κ = 0`, where `ℓ` has no leading term. A proof of Conjecture A in the inequality form for these windows needs (i)
  rank lower bounds for `ℓ_n` and (ii) control of pairing at the fine levels. For tame windows the generic kernel is `2log₂(N/2) − 1`, which predicts a
  polynomial sign layer. For wild windows (`e_{2^e−1}`) the kernel is linear in `N`, and these windows do carry the families larger than the antipodal one.
* **Not achieved: the closing proof.** Neither (i) nor (ii) is proved, even for `e_3`. The obstruction is concrete: the fold-dependent part of `ℓ_n` enters at
  the same `w`-order as the generic part once `κ = 0`.

**Status.** CA11 `[D]`. Conjecture A is not proved in general. The prize is not proved.

## CA12. The first open window, `e_3`: its operator, and the perturbation conjecture `[P]`, `[C]`

**(a) The operator `[P]`.** For the single window `e_3` at `t ≡ 2 (mod 4)` (for example rate ½, margin 2), `C_n(u) = ē_2u + ē_1u² + u³` for any histogram `n`.
Since `u³ + u = u(1 + u)²` and `g^r(g^r − 1)² = g^{3r} + g^r`, the flip operator at every level of the tower is

> `ℓ_n = (σ_3 − 1) + δ_n + α_n·Fr`,  `δ_n = 1 + ē_2(n)`, `α_n = ē_1(n)` = the sum of the odd-multiplicity points,

with `δ_n, α_n ∈ wA`: `C(t, 2)` is odd and `t` is even. The generic operator is `σ_3 − 1`. Its kernel is the `⟨3⟩`-fixed part, of dimension `2log₂M − 1`,
with one basis vector per `⟨3⟩`-orbit on `Z/M`.

**(b) Perturbation conjecture `[C]`.** For every `M = 2^m` and all `δ, α ∈ wA`: `dim ker((σ_3 − 1) + δ + α·Fr) ≤ 2log₂M − 1`.
Evidence `[M]`:
* `M = 8`: exhaustive over all `2^{14}` pairs; the maximum is `5 = 2log₂8 − 1`.
* `M = 16, 32`: random pairs (4 000 and 1 500); the maximum is the generic value, attained rarely.
* `N = 32, 64, 128`: on random folds `dim ker ℓ_F` is at most `7, 9, 10`.

A naive filtration argument fails. `σ_3 − 1` raises the valuation of `w^v` by `2^{v₂(v)}`, which can exceed the shift `v(δ) ≥ 1` of the perturbation.
So the perturbation dominates on the levels `v ≡ 0 mod 2^e`, and the bound has to come from the orbit structure rather than from leading terms.

**(c) What it would give `[P]` (conditional on (b)).** By CA10(a), at each level `c` of the tower the refinement parities of an `e_3` zero lie in a coset of a
space of dimension at most `2c` (the conjecture applied to `A_{c−1}`, whose generic kernel is `2(c−1) − 1` for `c ≥ 3`). At the top level (CA9(e)) this gives

> `|Z_4(e_3)| ≤ C(M, t/2) + (M²/2)·#{surviving non-antipodal folds}`,

so the sign layer costs only a polynomial factor. This is input (i) of CA10(d) for `e_3`. What remains for `e_3` is input (ii): the count of surviving folds.
That count is the mod-2 shadow of CA3's admissible `Σ_0` (19 080 folds at `N = 32`).

**Status.** (a) `[P]`; (b) `[C]` with `[M]` evidence; (c) `[P]` conditional on (b). Harness `experiments/cA06_e3_operator.py` (about 2 s). Conjecture A is not proved in general.
The prize is not proved.

## CA13. The Dirac form of a line: one first-order equation instead of its minors `[P]`

**(a) Dirac's move.** For a monomial line `(x^{k+c₁}, x^{k+c₂})` at margin `a` (`0 ≤ c₁ < c₂ < t + a`), let `R(T)` be the `2 × a` window matrix with rows
`r1_s = e_{t−c₁+s}` and `r2_s = e_{t−c₂+s}`, `s < a`. `T` is bad iff `rank R(T) ≤ 1`, that is, iff the **first-order** equation

> `ψᵀR(T) = 0`, `ψ = (1, γ)` or `(γ′, 1)`,

has a solution (`γ` is the bad challenge). CA8(b) used its second-order consequences one at a time: the `2 × 2` minors, and only the consecutive ones. These
play the role of Klein–Gordon to this Dirac equation. In the Grassmann form `D·θ₁θ₂ = Ψ_jΨ_{j′+1}` with `Ψ(y) = E(y)(θ₁ + yθ₂)`, the factor `z − y` of every
window is `Θ(y)Θ(z)/θ₁θ₂`, the Pauli factor. The first-order form is stronger once it is read 2-adically.
* Over the discrete valuation ring `O = Z_2[ζ_N]` a solution can be taken **primitive**.
* Reducing it modulo `π` gives `ε(ψ)ᵀB = 0` with `ε(ψ) ≠ 0`, where `B = (C(t, t−c₁+s); C(t, t−c₂+s)) mod 2` is the same for every `T`.

**Level 0.** If the two rows of `B` differ, the line has no bad set. (Every row is nonzero, and two distinct nonzero vectors over `F_2` are independent.)

**Level 1.** If the rows coincide, every `2 × 2` minor of columns `s < s′` (not only `s′ = s + 1`) is a **gap window**
`G = e_Ae_B − e_{A+g}e_{B−g} = −[y^{A+g}z^B](z^g − y^g)E(y)E(z)` (`g = s′ − s`), and CA9 applies to each one verbatim:
* The Euler operator gives `(A + B)G = Σ_m(−1)^{m−1}p_m(…)`.
* The flip derivative is `2x·[y^{A+g}z^B](z^g − y^g)(y+z)E_{T∖x}(y)E_{T∖x}(z)`.
* `κ₁^{[g]} = κ₂^{[g]}` by the parity of `(y + z)²`.

Hence, for `t` even and `A + B` odd, `κ^{[g]} := [y^{A+g}z^B](z^g + y^g)(y+z)(1+y)^{t−1}(1+z)^{t−1} = 1` leaves only antipodal bad sets. For `t` odd, a minor with
odd augmentation or with `κ^{[g]} = 1` leaves none (the proof of CA8(a) verbatim).

**(b) Closed form at rate ½ `[P]`.** Put `t = M − a`, `d = c₂ − c₁`, `P = 2^{⌈log₂a⌉}` and `P′ = 2^{⌊log₂a⌋+1}` (the least power of 2 above `a`). By Lucas, since `t` is the
complement of `a − 1` in `m` bits:
* `C(t, k)` is odd iff `k ∧ (a−1) = 0`;
* `C(t−1, k)` is odd iff `k ∧ a = 0`.

> **Theorem.** Every monomial line at rate ½ and margin `a` falls into one of three classes:
> * `d ≢ 0 (mod P)`: **no bad set**;
> * `a = P` a power of 2 and `d ≡ a (mod 2a)`: **only antipodal bad sets**;
> * `P′ | d`: open.
>
> The open lines number `P′·C(M/P′, 2) = M(M − P′)/(2P′)`, a fraction tending to `1/P′ ∈ (1/(2a), 1/a]`.

*Proof.*
* *The rows.* `r_c(s) = χ(c − s)` with `χ(k) = [k ∧ (a−1) = 0]`. On `[−(a−1), M−1]` this function is `P`-periodic, because the residues in `[P − a + 1, P − 1]` all meet
  `a − 1`. So the rows coincide when `P | d`. (The converse holds on every line checked below.) This settles level 0.
* *Level 1 for `a = P`.* Here `f(k) := C(t−1, k) = [k mod 2a < a]` is `2a`-periodic on `[−a, M−1]`, which contains every index that occurs. With `B = A + d + g`,
  `κ^{[g]} = f(A+g−1)f(A+d) + f(A+g)f(A+d−1) + f(A−1)f(A+d+g) + f(A)f(A+d+g−1)`.
  - If `2a | d`, then `f(k + d) = f(k)` and the terms cancel in pairs.
  - If `d ≡ a (mod 2a)`, then `f(k + d) = 1 + f(k)`, and `κ^{[g]} = δ(A) + δ(A + g)` with `δ(k) := f(k−1) + f(k) = [a | k]`. The columns `s = 0, …, a−1` meet every residue
    mod `a`, so the column with `a | A`, paired with a column of opposite parity, gives `κ = 1`.
* *Level 1 for `a` not a power of 2.* Here `f = [k ∧ a = 0]` is `P`-periodic, and `P | d` makes every `κ^{[g]}` vanish. ∎

At margin 2 this restates CA6 in closed form: `d` odd gives no bad set, `d ≡ 2 mod 4` only antipodal ones, and `d ≡ 0 mod 4` is the open quarter.

**(c) Extent and optimality `[T]`.**
* At `N = 16`, margins 2–6 (28 lines each), every decision agrees with the exact bad sets over `Z[ζ_16]`, and **every line whose exact bad sets are antipodal or empty is decided**.
  CA8(b) left `0, 4, 6, 6, 10` such lines undecided.
* The closed form equals the criterion of (a) on all 303 968 lines with `N = 16, …, 512` and `a = 2, …, 8`. At `N = 256`:

| margin `a` | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| open lines, Dirac form (of 8128) | 1984 | 1984 | 960 | 960 | 960 | 960 | 448 |
| open lines, CA8(b) | 1984 | 3008 | 2496 | 2496 | 3520 | 4800 | 3520 |

This supersedes the extent of CA8(c), whose criterion is the weaker one.
* At `N = 32`, an exhaustive mod-2 test over all `3^{16}` folds finds that every line the criterion leaves open (24 at margin 3, 8 at each of margins 4–7) has
  non-antipodal folds satisfying the full first-order equation modulo 2: `816` or `40 688` (margin 3), then `6 344, 1 408, 264, 48` per line at margins 4–7. So no mod-2
  information beyond the closed form decides more of them. Scratch run `dirac_fold.c`, log `notes/o026_scripts/cA_mod4_20261021/dirac_fold32_raw.txt`, about 20 min.

**(d) Reading `[D]`.**
* **The open monomial lines are exactly the periodic ones.** These are the lines `(f, x^d f)` whose exponent difference is divisible by the least power of 2 above
  the margin. They are the lines that can see subgroup structure, and they are where the strong form of Conjecture A expects every large family to live. All other
  monomial lines have the antipodal sets or nothing as bad sets, for every `N`: Conjecture A holds for them in its sharp form.
* At margin 2 there is a single minor, so the Dirac form coincides with its Klein–Gordon consequence. The open quarter there remains the problem of CA9–CA12.
* The gain at higher margins is the physics point made exact. Over the residue ring, the second-order consequences (consecutive minors) admit solutions that the
  first-order equation excludes, and the first-order equation, reduced at the residue field, is a rank condition on a binomial matrix.

**(e) `[X]` of CA12(b).** The perturbation conjecture is false. At `M = 16`, `δ = 0` and `α = g^7 + g^9` give `dim ker = 8 > 2log₂M − 1 = 7`. A fold realises it
(singles `{7, 9}`, doubles `{0, 2, 4, 8, 10, 12}`), and 5 952 folds at `N = 32` have kernel 8 on `A`; the random samples of CA12 missed them. The kernel that enters the
count CA9(e) is the one on `V_{S1}`. Over all folds it is at most 3 (`N = 16`) and at most 5 (`N = 32`). The polynomial sign layer of CA12(c) therefore rests on this
measured kernel, not on (b).

**Status.** (a) and (b) `[P]` (the converse "rows equal ⟹ `P | d`" is `[T]`, all lines `N ≤ 512`, `a ≤ 8`); (c) `[T]`; (d) `[D]`; (e) `[X]`. Harness
`experiments/cA07_dirac_lines.py` (about 15 s). Conjecture A is not proved in general. The prize is not proved.

## CA14. The renormalization step: the Frobenius terms are irrelevant `[P]`

The 2-adic tower (CA10) is a block-spin renormalization. Going from level `c` to level `c − 1` merges the residue classes mod `2^c` into classes mod
`2^{c−1}`, and the flip operator `ℓ(g^r) = C(g^r)`, `C(u) = Σ_m C_mu^m`, is the running coupling. Write `θC(u) := uC′(u) = Σ_{m odd} C_mu^m` for its
Euler derivative (in characteristic 2). The corresponding operator `θℓ = Σ_{m odd} C_mσ_m` is a combination of Galois automorphisms with **no Frobenius
term**.

**(a) RG step.** On the fine ideal `I = w^{2^{c−1}}A_c` (isomorphic to `A_{c−1}`),

> `ℓ(w^{2^{c−1}}b) = w^{2^{c−1}}·(θℓ)(b̄)`, with `θℓ` reduced to `A_{c−1}`.

*Proof.* For odd `m`, `[m]^*(w^{2^{c−1}}) = w^{2^{c−1}}(σ_m(w)/w)^{2^{c−1}}`, and `(σ_m(w)/w)^{2^{c−1}} ≡ 1 mod w^{2^{c−1}}`. For even `m`, `g^m − 1 ∈ w²A`, so
`[m]^*(w^{2^{c−1}}) ∈ w^{2^c}A_c = 0`. ∎ On the coarse quotient `A_c → A_{c−1}`, `ℓ` reduces to the operator of the image histogram (functoriality).

**(b) Graded bound.** Filter `A_c` by `A_c ⊃ wA_c ⊃ w²A_c ⊃ w⁴A_c ⊃ ⋯ ⊃ w^{2^{c−1}}A_c ⊃ 0`. The graded pieces are `F_2, F_2, A_1, …, A_{c−1}`, and by the argument of (a)
`ℓ` acts on them as `κ₁, κ₂, θℓ|_{A_1}, …, θℓ|_{A_{c−1}}`. A filtered map has kernel no larger than its associated graded, so

> `dim ker ℓ ≤ [κ₁ = 0] + [κ₂ = 0] + Σ_{i=1}^{c−1} dim ker(θℓ|_{A_i})`.

All kernel growth therefore sits in the Galois operators `θℓ`, one per 2-adic block. The Frobenius twists, which produced the counterexample of
CA13(e), drop out.

**(c) `e_3` `[T]`.** For `e_3` at `t ≡ 2 mod 4`, `θℓ = σ_3 − λ` with `λ = ē_2` a unit. Exhaustively over every `λ ∈ 1 + wA_i` for `i = 3, 4`,
`dim ker(σ_3 − λ) ≤ 2i − 1 = dim A_i^{σ_3}`, with equality at `λ = 1`. If this holds for every `i`, then (b) gives `dim ker ℓ ≤ (c − 1)² + 3` at level `c`,
a quasi-polynomial sign layer `2^{O(log² N)}` for `e_3`. The measured kernels are smaller: `5, 6, 8` at `c = 3, 4, 5`.

**(d) Reading `[D]`.** In the language of the renormalization group, `κ` is a relevant coupling with a unit coefficient at every scale (the descent theorem), and
`κ = 0` is the marginal case. The wild windows `e_{2^e−1}` are those whose operator vanishes identically on the coarse levels `c ≤ e`: the RG face of the
spectator lemma. Bound (b) is quadratic in `c` where the truth is about linear, because it adds the block kernels independently and ignores the
connecting maps of the snake lemma. A linear bound needs those maps.

**Status.** (a), (b) `[P]`; (c) `[T]`; (d) `[D]`. Harness `experiments/cA08_rg.py` (about 3 s). Conjecture A is not proved in general. The prize is not proved.

## CA15. Bloch–Floquet: on the periodic lines the bad sets are the coset families (margins ≥ 3) `[P]`, `[T]`, `[C]`

**(a) Floquet form `[P]`.** `e_k + γe_{k−d} = [y^k](1 + γy^d)E_T(y)`. So `T` is bad for the line `(c₁, c₂)` iff, for some `γ` (or `γ = ∞`), the product
`(1 + γy^d)E_T(y)` has a gap: zero coefficients at `y^p, …, y^{p+a−1}`, `p = t − c₁`. The factor `1 + γy^d` is a Floquet multiplier: adjoining its roots, a
coset of `μ_d`, to `T` must open a spectral gap of width `a`. On an open line both rows have their 2-adic units in the same columns (CA13), so `γ` is a 2-adic unit.

**(b) Bloch decomposition and the coset families `[P]`.** Write `E_T(y) = Σ_ρ y^ρE_ρ(y^L)` (polyphase components), with `L` a power of 2 dividing `d`. Column `s` of
the window uses only `E_{ρ_s}`, `ρ_s = (p+s) mod L`, at the Bloch positions `n_s` and `n_s − δ`, `δ = d/L`.

> **Theorem.** If `a < L < M` and `L | d`, every set of `𝓕_L := {U ∪ T′ : U a union of μ_L-cosets, |T′| = L − a}` is bad, and
> `|𝓕_L| = C(2M/L, M/L − 1)·C(M + L, L − a)`.

*Proof.* `E_U = Q(y^L)`. Since `deg E_{T′} = L − a < L`, `E_ρ = Q·e_ρ(T′)` for `ρ ≤ L − a` and `E_ρ = 0` for the `a − 1` residues `L − a + 1, …, L − 1`. A window of
`a` consecutive indices cannot meet active residues on both sides of a block boundary (that would need `a + 1` positions). So every nonzero column is
`e_{ρ_s}(T′)·(u_{n*}, u_{n*−δ})` for one block `n*`, and the matrix has rank `≤ 1`. ∎ These are the families "`μ_L`-cosets plus `L − a` free points"; every `L | d` with
`a < L < M` contributes one.

**(c) Exact census `[T]`.**

At `N = 16`, margins 3–6, every bad set is antipodal or in some `𝓕_L`: 192 at margin 3, all in `𝓕_4`; 16 at margin 4, all antipodal; none at margins 5 and 6.

At `N = 32`, all 120 lines per margin and all `t`-subsets (scratch run `bloch32.c`, `bloch32b.c`, about 2 h of CPU; logs `notes/o026_scripts/cA_mod4_20261021/bloch32*`):

| margin | lines with bad sets | bad sets | antipodal | outside antipodal ∪ `𝓕_L` |
|---|---|---|---|---|
| 7 | 8 | 768 | 0 | 0 |
| 6 | 8 | 8 832 | 384 | 0 |
| 5 | 8 | 64 768 | 0 | 0 |
| 4 | 24 | 341 568 | 3 648 | 0 |
| 3 | 24 | 1 391 872 | 0 | 8 704 |

Margin 3 in detail:
* the 16 lines with `d ≡ 4 mod 8` carry exactly `𝓕_4` (1 120 each);
* the 8 lines with `d = 8` carry exactly `𝓕_4 ∪ 𝓕_8` (170 656 each);
* the four **truncated** lines `(0,8), (1,9), (6,14), (7,15)` carry 2 432 or 1 920 further sets. Their windows run past `e_t` or below `e_0`, and their conditions contain
  single windows: `(0,8)` is bad iff `e_6 = e_7 = 0`, because its first row is `(e_t, 0, 0)`.

Margin 2 is different: at `N = 16` the line `(0, 4)` has 96 non-antipodal bad sets outside every `𝓕_L`.

**(d) Conjecture (Bloch–Floquet structure) `[C]`.** Let `a ≥ 3` and let a monomial line be **untruncated**: every window index lies in `[0, t]`, i.e. `c₁ ≥ a − 1` and
`c₂ ≤ t`. Then

> `Z_0 = (antipodal sets) ∪ ⋃_{L | d, a < L < M} 𝓕_L`.

It holds on every line of (c). With CA13 it gives, for all such lines, `|Z_0| ≤ (1 + log₂N)·max|𝓕|`, with the families explicit: **Conjecture A in its sharp form at every margin
≥ 3.**

**(e) Reading `[D]`.** A periodic line sees `T` through its polyphase components. A coset union kills the inactive components identically and puts every active column in
one Bloch block, where the Floquet multiplier `γ = −u_{n*}/u_{n*−δ}` kills them. After CA13 and this section, the open content of Conjecture A is concentrated in two
places. At margin ≥ 3 it is the converse in (d). At margin 2, and on the truncated lines (which contain single windows), it is the sporadic problem of CA9–CA14.

`[X]` (CA17(d)): conjecture (d) is false at `N = 64`; it is replaced by the rigidity conjecture CA17(e).

**Status.** (a), (b) `[P]`; (c) `[T]`; (d) `[C]`; (e) `[D]`. Harness `experiments/cA09_bloch.py` (about 4 s, plus the scratch census). Conjecture A is not proved in general.
The prize is not proved.

## CA16. The periodic lines modulo 4, and evidence at `N = 64` `[T]`

**(a) Modulo 4 is exact on the untruncated open lines `[T]`.** Count the bad sets modulo 4 through folds and signs. A fold survives if every minor vanishes mod 2. Its
sign vectors then solve one affine `F_2`-system, with one block of `N/2` equations per minor, whose rows are the flip derivatives of the minors (CA9(b)).
* At `N = 16` the mod-4 count equals the exact count on every open line at margins 2 and 3.
* At `N = 32` it equals the exact census of CA15 on the untruncated open lines: `(2,6)` and `(4,12)` at margin 3 (1 120 and 170 656), and `(3,11)` at margin 4 (42 536).
* On the truncated line `(0,8)` it overcounts: 173 600 against 173 088.

So on the untruncated lines the conjecture CA15(d) is, at these `N`, a **finite** statement: it concerns which folds survive mod 2, and when the sign system is consistent.

**(b) The mechanism `[T]`.** On `(2,6)` at margin 3, `N = 32`, exactly 816 folds survive mod 2, of two kinds:

| fold | number | sign-system rank | consistent | sets |
|---|---|---|---|---|
| three `μ_4`-cosets and one single (the family) | 560 | 0 | yes | 1 120 |
| one `μ_4`-coset, three singles, five doubles | 256 | 2 | no | 0 |

The family folds have both signs free. Every other surviving fold is removed by the sign layer.

**(c) Evidence at `N = 64` `[T]`.** Exhaustive search over structured slices: unions of `μ_4`- or `μ_8`-cosets held fixed, and every choice of the remaining points. This covers
13 runs on lines at margins 3–7 and `9.35 × 10⁸` sets. Every bad set found is antipodal or lies in a coset family `𝓕_L`. The slices include the ones most likely to produce
exceptions, for example `μ_4`-cosets on lines whose family needs `μ_8`-cosets. (Scratch run `bloch64b.c`; log `notes/o026_scripts/cA_mod4_20261021/bloch64_search.txt`.)

**(d) Why a proof must use the rate `[T]`.** The line-free "gap lemma" (a run of `r ≥ 3` interior zeros of `E_T` forces `T` to be antipodal, or a `μ_L`-invariant part plus
points whose gap contains the run) holds on every subset of `μ_16`. **It fails** on subsets of `μ_32`. For `|T| ≤ 16` there are 40 runs of length 3 outside both classes,
for example `T = {1, 17, 6, 22, 12, 28} ∪ {−2, 0, 2, 4}` with `e_4 = e_5 = e_6 = 0` (`|T| = 10`). All 40 have `|T| = 10`, and runs of length `≥ 4` have no exceptions at all. Runs of length 2 have 2 316 exceptions, at `|T| = 9, 11, 13` (log
`notes/o026_scripts/cA_mod4_20261021/gap32_runs_by_size.txt`). These sets have the wrong size for a rate-½ line at margin 3 (`t = 13`).
The structure of CA15 therefore depends on `t = N/2 − a`, not on the run alone.

**(e) Where this leaves the proof `[D]`.** With CA13–CA15, Conjecture A for monomial lines at margin `≥ 3` is reduced to the converse of CA15(d). At `N = 16, 32` the converse
is a statement about one affine `F_2`-system per surviving fold. It is supported at `N = 64` by `10⁹` structured cases. The proof has to show two things:
1. a surviving fold of an untruncated open line is a family fold, or one of a short list of further shapes (the second kind in (b));
2. on those further shapes the sign system is inconsistent.

**Status.** All `[T]` except (e) `[D]`. Harness `experiments/cA10_mod4_lines.py` (about 15 s; helper `experiments/cA10_line_z4.c`). Conjecture A is not proved in general.
The prize is not proved.

## CA17. Graph theory: links in the Johnson graph, cylinders and lifts `[P]`, `[X]`, `[C]`

Let `J(N, t)` be the Johnson graph: its vertices are the `t`-subsets of `μ_N`, and two are adjacent when they differ in one point. For a fixed monomial line write
`Z(N, a)` for its bad sets at margin `a` (rate ½, `t = N/2 − a`). Put `Cyl(Z) := {T_0 ∪ {x} : T_0 ∈ Z, x ∉ T_0}` and `Rigid(N, a) := Z(N, a) ∖ Cyl(Z(N, a+1))`.

**(a) Link lemma `[P]`.** Let `a ≥ 2`, `T_0` a `(t−1)`-set, and `N − t + 1 ≥ 3`. The completions `T_0 ∪ {x}` form a clique of `J(N, t)`. Since
`e_k(T_0 ∪ x) = e_k(T_0) + x·e_{k−1}(T_0)`, the window of `T_0 ∪ {x}` is the pencil `R_0 + xR_1`, where `R_1` is the window shifted one column. Every `2 × 2` minor is
therefore a polynomial of degree `≤ 2` in `x`. So exactly one of two things happens:
* **every** completion is bad, and this happens **iff `T_0` is bad for the same line at margin `a + 1`**;
* **at most two** completions are bad.

*Proof of the "iff".* If all minors vanish identically, then `R_0` and `R_1` both have rank `≤ 1`. They share the columns `c_1, …, c_{a−1}` of the `(a+1)`-column window
`(c_0, …, c_a)` of `T_0`, which is that line's window at margin `a + 1`. If their column spaces were distinct lines, the shared columns would vanish, and the mixed
term of the minor of columns `0, a−1` would be `det(c_0, c_a) ≠ 0`. So all `a + 1` columns lie on one line. The converse is immediate. ∎

**(b) Cylinders and the rigid core `[P]`.** By (a), `Z(N, a) = Cyl(Z(N, a+1)) ⊔ Rigid(N, a)`, and in `Rigid` every `(t−1)`-subset has at most two bad completions: a sparse,
"2-bounded" part of the Johnson graph. Iterating,

> `Z(N, a) = ⋃_{k≥0} Cyl^k(Rigid(N, a+k))`,  so `|Z(N, a)| ≤ Σ_k C(N, k)·|Rigid(N, a+k)|`.

The coset families are iterated cylinders: `𝓕_L` at margin `a` is `Cyl^{L−a}` of the coset unions that are bad at margin `L`. Conjecture A for a monomial line
therefore reduces to its rigid sets, margin by margin.

**(c) Lift lemma `[P]`.** Let `a` be even and `T` antipodal, `T = {x : x² ∈ Q}` with `Q ⊂ μ_{N/2}`. Then `E_T(y) = E_Q(−y²)`: the odd `e_k(T)` vanish and
`e_{2m}(T) = (−1)^m e_m(Q)`. The window keeps its `a/2` even columns, and these are the window of the **half-line** `(⌊c₁/2⌋, ⌊c₁/2⌋ + d/2)` at `(N/2, a/2)`, up to signs on
rows and columns. So **`T` is bad at `(N, a)` iff `Q` is bad for the half-line at `(N/2, a/2)`**, and untruncated lines have untruncated half-lines. Checked: at `N = 32`,
margin 4, on all 56 lines with `d` even, the antipodal bad sets are exactly the lifts of the bad sets of the half-line at `N = 16`, margin 2.

**(d) `[X]` of CA15(d).** `T = {1,3,5,12,14,15,16,17,18,19,21,26,30,31}` is a zero of `D_{2,9}` at `N = 32` (the untruncated line `(5,13)` at margin 2). It is not
antipodal, contains no three `μ_4`-cosets, and contains no `μ_8`-coset. By (c) its lift, 28 points of `μ_64`, is bad for the untruncated open line `(10, 26)` at margin 4.
By (a), every lift `∪ {x}` is then bad at margin 3; it is not antipodal and lies in no `𝓕_L`. All of this is checked exactly in `Z[ζ_64]`. The structured searches of CA16(c)
fixed coset unions, so they could not see lifts of sporadic sets.

**(e) Rigidity conjecture `[C]`.** At every margin `a ≥ 3`, every rigid bad set of an untruncated monomial line is antipodal.
* *Evidence.* At `N = 16` it holds on all lines (rigid sets at margins 3, 4, 5: 0, 16, 0, all antipodal). At `N = 32` it follows from the census of CA15(c): every bad
  set there is antipodal or a coset-family member, and family members with free points are cylinders.
* *Consequence, with (a)–(c).* For `a ≥ 3`,

  > `Z(N, a) = ⋃_{k ≥ 0, a+k even} Cyl^k(Lift(Z(N/2, (a+k)/2)))`.

  Every bad set is then an antipodal core lifted from `μ_{N/2}`, plus free points; at odd margins there are no rigid sets at all. Cylinders and lifts of families
  are families, so **Conjecture A at margins `≥ 3` follows from Conjecture A at margin 2 for every smaller `N`.**

`[X]` (CA20(a)): the rigidity conjecture is false at `N = 64`. There are rigid, non-antipodal bad sets at margin 3 on untruncated lines, both degenerate ones (runs of
vanishing `e_k`) and non-degenerate ones (Galois-descended). The consequence above is therefore unproved. CA20(f) replaces it with an unconditional count.

**(f) Reading `[D]`.** In graph terms, the families are the "thick" part of the bad sets: whole links of the Johnson graph (free points) stacked on antipodal cores
(lifts). The entire difficulty of Conjecture A for monomial lines is the **rigid core at margin 2**: bad sets each of whose `(t−1)`-subsets has at most two bad
completions. These are the antipodal family and the sporadic sets (192 at `N = 16`). The sporadic sets propagate upward only through lifts and cylinders, as in (d).

**(g) A parity obstruction for the sign layer `[P]`, extent `[T]`.** On an open line every flip vector of every minor has augmentation 0. That augmentation is the
minor's level-1 parity `κ^{[g]}`, which vanishes on open lines (CA13). So the functional `ε∘pr_m` kills every flip vector, and `ε(τ_m)`, the augmentation of half the
minor at the base point, is an invariant of the fold. A fold carries no bad set unless `ε(τ_m) = 0` for every minor `m`, in the manner of the handshake lemma.
* On `(2,6)` at margin 3, `N = 32`, this single functional (`m` = the minor of columns 1, 2) explains all 256 inconsistent folds of CA16(b).
* On `(4,12)` it removes 14 976 of the 40 688 surviving folds.
* On `(3,11)` at margin 4 it removes 2 036 of 7 600.
* The remaining inconsistent folds need deeper digits.

(Scratch runs `line_z4dump.c`.)

**Status.** (a)–(c) `[P]`; (d) `[X]` of CA15(d), checked `[T]`; (e) `[C]` with `[T]` evidence; (f) `[D]`. Harness `experiments/cA11_johnson.py` (about 45 s). Conjecture A is not
proved in general. The prize is not proved.

## CA18. Green's theorems: the resolvent of a link has at most one pole on the 2-adic unit circle `[P]`, `[T]`

Notation of CA17. At margin 2 the line `(c₁, c₂)` is the single window `D_{j,j′} = e_j e_{j′} − e_{j−1}e_{j′+1}` with `j = t + 1 − c₂`, `j′ = t − c₁` (so `d = j′ − j + 1`).
A **face** is a `(t−1)`-set `T₀`; its **link** is the clique `{T₀ ∪ {z}}` of `J(N, t)`; the face is **free** when every completion is bad (CA17(a): exactly when `T₀` is
bad one margin up). Write `v` for the `π`-adic valuation, `π = 1 − ζ`, normalized by `v(π) = 1` (so `v(2) = N/2`).

**(a) The resolvent of a link is a bordered determinant `[P]`.** Put `q_{T₀}(z) := D(T₀ ∪ {z})`; its reciprocal is the Green's function of the link, and the bad
completions are its poles on `μ_N ∖ T₀`. Since `e_k(T₀ ∪ z) = e_k + z·e_{k−1}` (the e's of `T₀`), the window of `T₀ ∪ z` is `[c₁ + zc₀, c₂ + zc₁]`, where
`c₀, c₁, c₂` are the columns of the margin-3 window of `T₀` with rows `r₁ = (e_{j′−1}, e_{j′}, e_{j′+1})`, `r₂ = (e_{j−2}, e_{j−1}, e_j)`. Expanding,

> `q_{T₀}(z) = det [ r₁ ; r₂ ; ν(z) ] = αz² + βz + γ`,  `ν(z) = (1, −z, z²)`,
> `α = D_{j−1,j′−1}(T₀)`, `β = D_{j,j′−1}(T₀) + D_{j−1,j′}(T₀)`, `γ = D_{j,j′}(T₀)`,

the three Plücker coordinates of the window (the Pieri rule for `D_{j,j′} = s_{(2^j 1^{j′−j})}`). Geometrically, `z` is a bad completion iff the point `ν(z)` of the conic
lies on the line `P(row space) ⊂ P²`; `T₀` is free iff `q ≡ 0`. Since `deg q ≤ 2 < N`, Gauss's mean value holds on the circle:
`(1/N)·Σ_{x∈μ_N} x^{−m} D(T₀ + x) = [z^m]q` (multisets when `x ∈ T₀`); in particular the mean of `D` over the link is `D(T₀)`.

The same determinant with a repeated row vanishes identically. This bordered-determinant identity plays the role of Green's identity, pairing the resolvent with the window:

> `α·e_{j′+1} − β·e_{j′} + γ·e_{j′−1} = 0`,  `α·e_j − β·e_{j−1} + γ·e_{j−2} = 0`  (e's of `T₀`, every `T₀`, every window).   (G)

**(b) Parity lemma `[P]`.** For a multiset `U` of 2-power roots of unity, `e_k(U) ≡ C(|U|, k) (mod π)` (reduce `ζ ↦ 1`). By Lucas, `C(M − 1 − b, k)` is odd iff
`k ∧ b = 0` (`0 ≤ k < M`). The next-submask step `k ↦ ((k ∨ b) + 1) ∧ ¬b` moves by at most `b + 1`. Hence **among any `b + 1` consecutive `k ∈ [0, M − 1 − b]` some
`e_k(U)` of an `(M − 1 − b)`-multiset is a `π`-adic unit.** For `b = 0`: every `C(M − 1, k)` is odd, so no multiset of `M − 1` roots of unity has a vanishing `e_k`.

**(c) Theorem (one pole on the 2-adic unit circle) `[P]`.** *For every window `D_{j,j′}` (`0 ≤ j ≤ j′ ≤ M − 2`) and every multiset `T₀` of `M − 3` roots of unity
with `q_{T₀} ≢ 0`, the resolvent has at most one root, counted with multiplicity in `Q̄₂`, that is a unit with residue 1.* In particular it has at most one root in
`μ_{2^∞}`.

*Proof.* Let `m = min(vα, vβ, vγ)`. The unit roots are counted by the horizontal part of the Newton polygon at height `m`. Two of them need `vα = vγ = m`. If moreover
`vβ > m`, divide (G) by `π^m` and reduce mod `π`; with (b), `α/π^m ≡ γ/π^m ≡ 1` and `e_k(T₀) ≡ C(t − 1, k)` give

> `0 ≡ C(t−1, j′+1) + C(t−1, j′−1) ≡ C(t+1, j′+1) = C(M−1, j′+1) ≡ 1 (mod 2)`,

a contradiction. If `vβ = m`, the reduction is `z² + z + 1`, whose roots have residues in `F₄ ∖ F₂`, not 1. ∎

**Corollary (isolation).** At margin 2 every face has **0, 1 or `N − t + 1`** bad completions, on every line. Hence:
1. every edge of `Z(N, 2)` in `J(N, t)` lies in the link of a free face;
2. a rigid bad set has **no bad neighbour at all**;
3. each face of a rigid set `T` has exactly one bad completion, `T` itself, and the second root of `q_{T∖x}` is `0`, `∞`, or a number of valuation `≠ 0`.

CA17(a) said "at most two" bad completions; the parity of `C(M − 1, k)` brings this down to one. The proof uses only the first digit `ζ ≡ 1 (mod π)`.

**Every margin.** For `a ≥ 2` let `T₀` be a non-free face with two distinct bad completions `x ≠ x′`. By CA17(a) the row space of its `(a+1)`-column window is the
secant through `ν(x), ν(x′)` of the rational normal curve `ν(z) = (1, −z, …, (−z)^a)`. Vectors on that secant satisfy `ρ_{i+2} + (x+x′)ρ_{i+1} + xx′ρ_i = 0`. For
row 1 this reads

> `e_m(T₀ ∪ {x, x′}) = 0` for the `a − 1` consecutive `m = p+1, …, p+a−1`  (`p = t − c₁`),

and row 2 gives the same run shifted by `−d`. Here `|T₀ ∪ {x,x′}| = M − 1 − (a − 2)`, so (b) with `b = a − 2` forbids either run once it lies in `[0, t + 1]`. Hence:

> **at margin `a ≥ 2`, on every line with `c₁ ≥ a − 2` or `a − 2 ≤ c₂ ≤ t + 1`** (every untruncated line, and at margin 2 every line), **every face has 0, 1 or all bad
> completions, and rigid bad sets are isolated vertices of `Z(N, a)`.**

**(d) Antipodal links: the second pole is at `0` or `∞` `[P]`.** Let `T` be antipodal on a line with `j + j′` odd; every antipodal set is bad there, because the odd `e_k(T)`
vanish. For `x ∈ T` put `A = T ∖ {±x}`, `a_k = e_k(A)` (so `a_odd = 0` and `a_{2m} = (−1)^m e_m(Q)`, `Q = A² ⊂ μ_{N/2}`, `|Q| = M/2 − 2`). Then
`e_k(T∖x ∪ z) = a_k + (z − x)a_{k−1} − xz·a_{k−2}`, and in `D` the `xz` terms cancel:

> `q_{T∖x}(z) = (z − x)·c`  (`j` even),  `c = (−1)^{(j+j′−1)/2} D_{j/2, (j′−1)/2}(Q)`;
> `q_{T∖x}(z) = −xz(z − x)·c′`  (`j` odd),  `c′ = (−1)^{(j+j′−3)/2} D_{(j−1)/2, (j′−2)/2}(Q)`.

So `T ∖ x` is free iff `Q` is a margin-2 zero, at `N/2`, of the half-window `(J, J′)` above. With `∂⁺` the upper shadow in `J(N/2, M/2 − 1)`, this gives an exact
recursion:

> `Rigid_anti(N, 2; j, j′) = { lifts of Q′ ⊂ μ_{N/2}, |Q′| = M/2 − 1, with Q′ ∉ ∂⁺Z(N/2, 2; J, J′) }`,  `|Rigid_anti| = C(M, M/2 − 1) − |∂⁺Z(N/2, 2; J, J′)|`.

The antipodal half of the rigid core is therefore counted exactly, and it is at most `C(N/2, t/2)`.

**(e) Census at `N = 32`, margin 2 `[T]`.** Exhaustive over all `14`-subsets and all 120 windows (scratch run `enum32.c` + `green32.c`, about 3 min of CPU; sources and
log in `notes/o026_scripts/cA_green_20261021/`).
* 56 lines carry zeros, all with `d` even, for 5 589 376 (set, line) pairs. Line by line this equals the independent census `notes/o026_scripts/census32_20261020`.
* With `Z = Cyl ⊔ Rigid_anti ⊔ Rigid_spor`:

| `d` | lines | zeros per line | cylinders | rigid antipodal | rigid sporadic |
|---|---|---|---|---|---|
| `≡ 2 mod 4` | 32 | 11 440 | 0 | 11 440 | 0 |
| `≡ 4 mod 8` | 16 | 21 776 – 28 048 | 10 640 (`= 𝓕_4`) | 10 880 | 256 – 6 528 |
| `8` | 8 | 555 600 – 723 280 | 544 464 – 572 432 | 9 280 – 10 240 | 0 – 6 016 (untruncated), 141 568 (the truncated `e_7` lines) |

* Every rigid set has 0 bad neighbours. No face has 3–18 bad completions, and no face has exactly 2: no 15-subset of `μ_32` has a vanishing `e_k`, which is the case
  `b = 0` of (b), checked directly over all 265 182 525 sets through 0 (`enumU32.c`).
* On the faces of the sporadic rigid sets the second root is `∞`, `0`, or a non-unit with `v = ±4, ±6, ±10, ±14`.
* The rigid antipodal counts agree with the recursion (d), computed at `N = 16`.
* At `N = 16` the untruncated lines have no sporadic rigid set; all 192 sit on the truncated lines `e_3 = 0`.

**(f) Fredholm alternative for the sign layer `[P]`, `[T]`.** In CA16 a fold `F` that survives mod 2 carries bad sets iff `Λ_F β = τ_F` is solvable over `F₂`. By Green's
identity `⟨Λβ, φ⟩ = ⟨β, Λᵀφ⟩` (the discrete Neumann condition), this holds iff `⟨τ_F, φ⟩ = 0` for every adjoint-harmonic `φ` (`Λ_Fᵀφ = 0`).

The **universal** harmonic functionals `H = (Σ_F im Λ_F)^⊥` do not depend on the fold; the augmentation of CA17(g) is one of them. At `N = 32`:

| line, margin | flip span | inconsistent folds | detected by `H` |
|---|---|---|---|
| `(2,6)`, 3 | 16 of 48 | 256 | all 256 |
| `(3,11)`, 4 | 30 of 96 | 2 684 | all 2 684 |
| `(4,12)`, 3 | 27 of 48 | 26 640 | 24 304 |

On `(4,12)`, 2 336 folds are inconsistent only through fold-specific harmonic functionals.

**(g) Complement reciprocity `[P]`.** `Π_{x∈μ_N}(1 + xy) = 1 − y^N` gives `E_T(y)E_{T^c}(y) = 1 − y^N`. So for `k < N`

> `e_k(T) = (−1)^k h_k(T^c)`,  `D_{j,j′}(T) = (−1)^{j+j′} s_{(j′,j)}(T^c)`

(dual Jacobi–Trudi): the two-column window on the `t` error points is the two-row Schur function on the `M + a` agreement points. In Green's form, for `s ∈ T^c`,
`1/P′_{T^c}(s) = s·P_T(s)/N`: the residue weights of the complement are the values of the locator of `T`.
`[D]` With the residue theorem `Σ_{s∈S} f(s)/P′_S(s) = 0` (`deg f ≤ |S| − 2`), this turns the window back into the interpolation problem on `T^c`. That is the definition of
a bad set, so (g) is a consistency check of the formalism and adds no new constraint.

**(h) Reading `[D]`.** Green's function of a link: at most one pole on the 2-adic unit circle.
* *What is now proved.* `Z(N, a) = ⋃_k Cyl^k(Rigid(N, a + k))` (CA17), and every rigid set is an isolated vertex, each of whose faces has a unique bad completion. At
  margin 2 the rigid core splits into:
  - the antipodal part, counted exactly by the recursion (d) through the upper shadow of `Z(N/2, 2)`, and below `C(N/2, t/2)`;
  - the sporadic part: none on untruncated lines at `N = 16`, at most 6 528 per untruncated line at `N = 32` (below `C(16, 7) = 11 440`).
* *What is left for monomial lines.* (i) the rigidity conjecture CA17(e) at margins `≥ 3`; (ii) a bound for the sporadic rigid sets at margin 2.
* *The reformulation (ii) points to.* By (c), a non-free face has at most one unit root `x₀(T₀)` of its resolvent. When it exists it lies in `Q₂(ζ_N)` (a root of a
  valuation that no other root has is Galois-fixed), and `T₀` has a bad completion exactly when `x₀(T₀) ∈ μ_N ∖ T₀`. So **the rigid core is the set of fixed points of the
  completion map `T₀ ↦ T₀ ∪ {x₀(T₀)}`, and counting it means counting the faces whose 2-adic unit root is a root of unity.**
* *The next digit.* Isolation used only the first digit `ζ ≡ 1`. The condition `x₀ ∈ μ_N` is a condition on all the further digits of `x₀`, which the flip operators of
  CA9–CA10 compute. That is the next step.

**Status.** (a)–(d), (g) `[P]`; (e) `[T]`; (f) `[P]` with `[T]` data; the interpolation remark in (g) and (h) `[D]`. Harness `experiments/cA12_green.py` (about 50 s;
the `N = 32` census is a scratch run with logs). Conjecture A is not proved in general. The prize is not proved.

## CA19. The distance theorem: nearby bad sets share a free core; every bad set is a unique rigid core plus free points `[P]`, `[T]`

Notation of CA17–CA18. `Z_a` = bad sets of a monomial line `(c₁, c₂)` at margin `a` (`|T| = M − a`), `p = |T| − c₁`. A point `x ∈ T` is **free** if `T ∖ x ∈ Z_{a+1}`; `T` is
**rigid** if it has no free point. `s(T)` = number of singles (`x ∈ T`, `−x ∉ T`). For a finite set `A` of distinct points and `n ≥ |A|` put
`S_n(A) = span{ν(α) : α ∈ A} ⊂ K^n`, `ν(z) = (1, −z, z², …, (−z)^{n−1})`. These are the solutions of the linear recurrence with characteristic polynomial
`Π_{α∈A}(z + α)`, and any `n` of the `ν(α)` are independent (Vandermonde).

**(a) Window factorization `[P]`.** For disjoint `C, A` with `|C ⊔ A| = M − a` and `k = |A|`,

> `W_a(C ⊔ A) = W_{a+k}(C) · B(A)`,  `B(A)_{i,s} = e_{s+k−i}(A)`  (banded Toeplitz, `(a+k) × a`),

where `W_{a+k}(C)` is the window of `C` for the same line one `k` margins up. This holds because `e_m(C ⊔ A) = Σ_i e_i(A) e_{m−i}(C)`.

The left kernel of `B(A)` is `S_{a+k}(A)`. Hence, **if `rank W_{a+k}(C) = 2`, `C ⊔ A` is bad iff the row space of `W_{a+k}(C)` meets `S(A)`**. If the rank is at most 1, then
`C ∈ Z_{a+k}` and every `C ⊔ A` is bad. This is the secant form of CA17(a) and CA18(c), for any number of added points.

**(b) Distance theorem `[P]`.** *Let `T ∈ Z_a` and `T′ ∈ Z_{a′}` with `a′ ≥ a`. Put `C = T ∩ T′`, `A = T ∖ C`, `B = T′ ∖ C`. If `|B| ≤ a − 1`, then `C ∈ Z_{a+|A|}`.* The
hypothesis on the line is `c₁ ≥ a − 1 − |B|` or `a − 1 − |B| ≤ c₂ ≤ M − a + |B|`, which every untruncated line meets.

*Proof.* Both `T = C ⊔ A` and `T′ = C ⊔ B` use the same window `W = W_{a+|A|}(C)`, since `a + |A| = a′ + |B|`. Suppose `rank W = 2`. Then by (a) the row space contains
`ρ₁ ≠ 0` in `S(A)` and `ρ₂ ≠ 0` in `S(B)`.

The `|A| + |B| ≤ a + |A|` points of `A ⊔ B` give independent `ν`'s, so `S(A) ∩ S(B) = 0`. Hence the row space is `span(ρ₁, ρ₂) ⊂ S(A ⊔ B)`, and each row satisfies the
recurrence of `A ⊔ B`. For row 1 this reads

> `e_m(T ∪ T′) = 0` for the `a − |B|` consecutive `m = p + |B|, …, p + a − 1`.

But `|T ∪ T′| = M − 1 − (a − 1 − |B|)`, so the parity lemma CA18(b) with `b = a − 1 − |B|` makes one of these `e_m` a unit, a contradiction. Row 2 gives the
alternative hypothesis. ∎

For `T′ = T ∖ x ∪ y` this is the isolation theorem of CA18; for `|A| = |B| = k ≤ a − 1` it says that **two bad sets at margin `a` differing in `k < a` points are
both `k`-fold cylinders over their common part**.

**(c) Free-point criterion `[P]`.** *`x ∈ T ∈ Z_a` is free iff `T ∖ x` lies in some `T′ ∈ Z_2` with `x ∉ T′`* (every line). Apply (b) to the pair `(T′, T)` with
`|T ∖ T′| = 1`: then `T ∩ T′ = T ∖ x ∈ Z_{2 + (a−1)}`. More generally, if `T ∈ Z_a` lies within `β ≤ a′ − 1` points of some `T′ ∈ Z_{a′}` with `a′ ≤ a`, the `β` points of
`T ∖ T′` are free.

**(d) Unique core and the exact count `[P]`.** *On a line with `c₁ ≥ a − 1` or `a − 1 ≤ c₂ ≤ M − a`, every `T ∈ Z_a` with free set `F(T)` has
`R(T) := T ∖ F(T) ∈ Z_{a+|F(T)|}`, and `R(T)` is rigid.* Moreover `T ↦ (R(T), F(T))` is a bijection from `Z_a` onto the pairs `(R, F)` with `R` rigid at margin `a + k`,
`|F| = k` and `F ∩ R = ∅`. Hence

> `|Z(N, a)| = Σ_{k ≥ 0} C(N − M + a + k, k) · |Rigid(N, a + k)|`.

*Proof.* Let `F = {x₁, …, x_f}`. Apply (b) to `X = T ∖ x₁ ∈ Z_{a+1}` and `Y = T ∖ (F ∖ x₁)`, which lies in `Z_{a+f−1}` by induction; here `|Y ∖ X| = 1 ≤ a`, so
`X ∩ Y = T ∖ F ∈ Z_{a+f}`.

`R(T)` is rigid: if `y` were free in `R(T)`, then `T ∖ y ⊃ R(T) ∖ y ∈ Z_{a+f+1}` would make `y` free in `T`.

Conversely, take `R` rigid and `T = R ⊔ F`. Then `F ⊂ F(T)`, so `R(T) ⊂ R`. Since `R(T)` is bad, `R` would be a cylinder over `R(T)` unless `R(T) = R`. ∎

CA17(b) only gave the union `⋃_k Cyl^k(Rigid)`; this makes it disjoint and exact. At `N = 32` the formula reproduces `|Z_a|` on all 56 lines and all margins 2–8.

**(e) Lifts of rigid sets `[P]`.** *For even `a′`, an antipodal `T = {x : x² ∈ Q}` is rigid at `(N, a′)` iff `Q` is rigid at `(N/2, a′/2)` for the half-line of CA17(c).*
- If `Q ∖ q ∈ Z(N/2, a′/2 + 1)`, its lift `T ∖ {±x}` is in `Z(N, a′+2)`, so `x` is free.
- Conversely, if `x` is free then so is `−x` (rotation by `N/2` fixes `T` and `Z`). By (d), `T ∖ {±x} ∈ Z_{a′+2}`, and by the lift lemma `Q ∖ x² ∈ Z(N/2, a′/2 + 1)`.

For `a′ = 2` this is CA18(d), with margin 1 at `N/2` read as "no face in `Z(N/2, 2)`".

**(f) Singles `[P]`.**
1. *If `d` is even and `s(T) ≤ a`, every single of `T ∈ Z_a` is free, so `T` is a cylinder over its doubles `D = T ∖ S ∈ Z_{a+s}`, and `D` is the lift of a bad set at
   `(N/2, (a+s)/2)`.* For a single `x`, the antipodal closure of `T ∖ x` has `M − a + s − 2 ≤ M − 2` points and avoids `x`. Pad it with antipodal pairs to `M − 2`
   points; antipodal `(M−2)`-sets are bad on `d`-even lines (their odd `e_k` vanish). Then apply (c). Note `s ≡ a (mod 2)`.
2. *Galois flip.* `σ : x ↦ x^{1+N/2}` preserves `Z_a`; it fixes the even-exponent points and negates the odd ones. So `σ(T)` is `T` with its odd singles `S₁` negated,
   and `|T ∖ σ(T)| = |S₁|`. If `1 ≤ |S₁| ≤ a − 1`, (b) makes all of `S₁` free. The same holds for the even singles, using `x ↦ −x^{1+N/2}`.
3. Hence **a rigid set on a `d`-even line has `s = 0` or `s ≥ a + 2`, and its odd and even singles each number 0 or at least `a`.** The bound is sharp: `s = a + 2`
   occurs at margin 2 (the sporadic rigid sets at `N = 32` have `s = 4` or `8`) and at margin 3 on the truncated lines `(0,8)` and `(7,15)` (512 sets each, `s = 5`).

**(g) The rigidity conjecture, sharpened, and the reduction it gives `[P]` + `[C]`.**
* *Equivalent forms.* On an untruncated line at margin `a ≥ 3`, CA17(e) is equivalent, by (c), (d) and (f), to each of:
  - every single of a bad set is free;
  - bad sets are invariant under negating one single (the sign layer of CA16 is trivial);
  - every bad set is a cylinder over its doubles.
* *Status.* By (f) it holds for every bad set with at most `a` singles. **What remains open is `s ≥ a + 2`.**
* *What it gives.* Granting it, (d) and (e) give:
  - `Rigid(N, a′) = ∅` when `a′` has an odd factor `≥ 3`;
  - `Rigid(N, 2^j) ≅ Rigid(N/2^{j−1}, 2)` (lifts);
  - `Rigid(N′, 2) = Lift(Rigid(N′/2, 1)) ⊔ Spor(N′, 2)`.
  So every bad set of a monomial line is either a bad union of `μ_L`-cosets plus `L − a` free points (a coset family member), or a `(j−1)`-fold lift of a sporadic
  rigid margin-2 set at `N/2^{j−1}` plus free points, and

  > `|Z(N, a)| = Σ_j C(M + 2^j, 2^j − a)·( |Lift^j Rigid(N/2^j, 1)| + |Spor(N/2^{j−1}, 2)| ) ≤ (log₂ N)·max|𝓕| + Σ_j C(M + 2^j, 2^j − a)·|Spor(N/2^{j−1}, 2)|`.

  In the first sum each term counts the cylinders over the rigid unions of `μ_L`-cosets (`L = 2^j`). That set is itself a coset family of the line, so it is
  at most `max|𝓕|`, and at most `C(N/L, N/2L − 1)·C(M + L, L − a) = |𝓕_L|`.
* **Consequence.** Conjecture A for monomial lines, at every margin, follows from two statements:
  - **(R)** the rigidity conjecture for `s ≥ a + 2`;
  - **(S)** `|Spor(N′, 2)| ≤ N^c·max|𝓕|` at every scale `N′ ≤ N`, for the sporadic rigid sets at margin 2.

  `[X]` (CA20(a)): (R) is false at `N = 64`, with `s = 5 = a + 2` at margin 3. The implication stands but has a false hypothesis. CA20(f) gives the unconditional form:
  a bound on the non-antipodal rigid sets at every margin.

**(h) Census at `N = 32` `[T]`.** Scratch run `core32.c`, about 10 min of CPU, using the margin-2 hits of CA18(e); source and log in
`notes/o026_scripts/cA_distance_20261021/`.
* `Z_3, …, Z_8` are derived from `Z_2` by the link lemma. They equal the CA15 census on every line at margins 3–7 (1 391 872; 341 568; 64 768; 8 832; 768).
* The distance theorem holds with 0 violations, for every `k ≤ a − 1` at margins 3–7. Unique core: 0 violations. The count formula is exact on all 136 (line, margin)
  pairs.
* All 2 293 088 bad sets with `s ≤ a` have every single free.
* Rigid sets per margin: `a = 3`: 1 024, all on the truncated lines; `a = 4`: 1 536, antipodal, equal to the lifted rigid sets of the half-lines at `N = 16`;
  `a = 5, 6, 7`: none; `a = 8`: 32 (4 per line). The rigidity conjecture holds on every untruncated line.
* Line `(5,13)` as an example: `|Z_2| = 555 600 = 11 136 + C(20,2)·32 + C(24,6)·4`. Here 11 136 = 10 240 antipodal + 896 sporadic rigid sets at margin 2, 32 is the
  number of rigid lifts at margin 4, and 4 the number of `μ_8`-cosets at margin 8.

**(i) Reading `[D]`.**
* After CA17–CA19, a monomial line's bad sets are completely organized by one parity fact: `C(M − 1 − b, k)` is odd along every run of `b + 1` consecutive `k`. Read
  through the secant spaces of the rational normal curve, it makes nearby bad sets share a free core.
* The count is exact. The coset families are exactly the terms coming from rigid coset unions.
* Two inputs remain:
  - **(R)** rigid sets with `s ≥ a + 2` singles at margin `≥ 3` on untruncated lines;
  - **(S)** the sporadic rigid margin-2 sets.
* For (R), the symmetries are exhausted: every symmetry `g` of the zero set moves a rigid set by 0 or at least `a` points, and at distance `≥ a` the parity runs are
  empty. A proof needs a deeper 2-adic digit (the sign layer, CA16) or an archimedean input.
* For (S), the measured sporadic counts are below the bound at `N = 16, 32`: on untruncated lines, 0 and at most 6 528 against `C(16, 7) = 11 440`.

**Status.** (a)–(f) and the reduction in (g) `[P]`; (R) and (S) `[C]`; (h) `[T]`; (i) `[D]`. Harness `experiments/cA13_distance.py` (about 10 s; the `N = 32` test is a
scratch run with logs). Conjecture A is not proved in general. The prize is not proved.

## CA20. The rigidity conjecture fails at `N = 64`; the reduction becomes a count `[X]`, `[P]`, `[T]`

Notation of CA19. A bad set is **degenerate** on a line if `a − 1` consecutive columns of its window vanish in both rows; the rank is then `≤ 1` without a multiplier.
`Spor(N, a)` denotes the non-antipodal rigid sets at margin `a`.

**(a) `[X]` of CA17(e) and of (R) in CA19(g).** Exponents of `ζ_64` throughout; all checks below are exact in `Z[ζ_64]`.
* **A degenerate counterexample.**

  > `T₁ = {0,1,2,3,4,5,6,8,9,11,12,16,17,19,25,27,28,33,35,37,41,43,44,48,49,51,57,59,60}`

  `T₁` has 29 points, five of them singles (`0, 2, 4, 6, 8`). It is bad at margin 3 on the untruncated lines `(7,15)`, `(7,23)`, `(8,16)`, `(8,24)` and `(15,23)`, and has
  no free point on any of them. Exactly `e_6 = e_7 = e_14 = e_15 = e_22 = e_23 = 0`; on `(8,16)` the window is `[(e_21, 0, 0); (e_13, 0, 0)]`.
* **A non-degenerate counterexample.**

  > `T₂ = {0,2,3,4,5,6,7,8,12,16,18,19,20,21,22,23,24,34,35,37,38,39,44,50,51,52,53,54,55}`

  `T₂` has five singles (`0, 4, 8, 16, 24`), no vanishing `e_k`, and is bad and rigid at margin 3 on the untruncated lines `(3,27)` and `(4,28)`. It is five `μ_4`-cosets
  plus 9 points of `μ_16`, so `σ₁₇ : ζ ↦ ζ¹⁷` (order 4) fixes it and `E_{T₂}` has coefficients in `Q(ζ_16)`. Its window conditions live over a field of degree 8 instead of
  32, which is why an accident becomes affordable.

The bound `s ≥ a + 2` of CA19(f) is attained in both examples (`s = 5`). Everything in CA19 except (R) stands.

**(b) Generalized Bloch families `[P]`.** *Let `L | d` be a power of 2 and `T = U ⊔ T″`, with `U` a union of `μ_L`-cosets. Suppose the polyphase components of `E_{T″}`
mod `L` vanish at `a − 1` cyclically consecutive residues. Then `T` is bad at margin `a`.*

*Proof.* `E_T = Q(y^L)·E_{T″}`, so the component at residue `ρ` is `Q·E″_ρ`. Both rows read the same residues, since `L | d`, and `a` consecutive indices meet at most one
active residue. ∎
* The coset family `𝓕_L` is the case where the residues are inactive by degree (`|T″| = L − a`, every point of `T″` free).
* `T₁` is `L = 8`: `U` is the cosets of residues 1 and 3, and `T″` has 13 points with `e_6(T″) = e_7(T″) = 0`. Nothing in `T″` is free.

**(c) Parity extremality `[P]`.** A degenerate window needs runs of `a − 1` vanishing `e_k` on a set of size `M − 1 − (a − 1)`. The parity lemma CA18(b) forbids runs of
length `a` and allows length `a − 1` only inside the gaps of the Lucas pattern `{k : k ∧ (a − 1) = 0}` (for `a = 3`: `k ≡ 2, 3 mod 4`; here `k = 6, 14, 22`). The distance
theorem forces a run one longer than the gaps allow; degenerate cores fill a gap exactly. That theorem is sharp.

**(d) Free-point formula `[P]`.** *If `T ∈ Z_a` has a rank-one window with left kernel `(λ : μ)` and `F(y) = (λ + μy^d)E_T(y)`, then `x ∈ T` is free iff*

> `[y^{p−1}] F(y)/(1 + xy) = Σ_{i<p} F_i(−x)^{p−1−i} = 0`.

*Proof.* The `(a+1)`-column window of `T ∖ x` has columns `c_j = (−x)^j c_0 + φ_j(x)·v`, where `v` spans the column space of `W_a(T)` and the `φ_j` are not all zero. So
the rank is at most 1 iff `(λ, μ)·c_0 = 0`. ∎

`T` is rigid iff this polynomial in `x`, of degree `< p`, has no zero on `T`. Checked on 11 968 (set, point) pairs at `N = 16`.

**(e) The complete `s = 5` slice at `N = 64`, margin 3 `[T]`.** By CA19(f), five singles must share one exponent parity. So `T = S ⊔ D`, with `S` five even-exponent singles
up to symmetry (292 representatives) and `D` any 12 antipodal pairs, is the whole `s = 5` case: 5 076 087 120 sets.
* Scratch run `rsearch.c` (about 7 h of CPU), validated at `N = 32`, where it returns exactly the truncated-line rigid sets of CA19(h). Source and logs in
  `notes/o026_scripts/cA_rigid64_20261021/`.
* Rigid (set, line) hits: 2 164, of which 296 are on untruncated lines. All are degenerate except the two hits of the orbit of `T₂`.
* Every rigid set found has a nontrivial Galois stabilizer: `⟨σ₃₃⟩`, `⟨σ₁₇⟩` or `⟨σ₃₁, σ₃₃⟩`.
* **Sizes.** Per untruncated line, the rigid `s = 5` sets number 25 600 on `(7,15)`, `(8,16)`, `(15,23)`, `(16,24)`; 19 968 on `(7,23)`, `(8,24)`; and 512 on `(3,27)`, `(4,28)`.
  On the same lines the family `𝓕_8` has 36 848 448 members (`𝓕_16` has `7.7·10^{11}` when `16 | d`). The new cores are about `1/1400` of the families.

**(f) The unconditional reduction `[P]`.** CA19(d) and (e) need no conjecture:

> `|Z(N, a)| = Σ_{k ≥ 0} C(M + a + k, k)·( [a + k even]·|Rigid(N/2, (a+k)/2)| + |Spor(N, a + k)| )`,

and the first term recurses through the half-lines. So **Conjecture A for monomial lines is equivalent, up to the factor `N^c` and the number of terms, to**

> `C(M + a′, a′ − a)·|Spor(N/2^j, a′/2^j)| ≤ N^c·max|𝓕|` for every margin `a′ ≥ a` and every lift level `j`.

The antipodal rigid sets are the coset families, term by term (CA19(g)). What remains is a single kind of object: rigid non-antipodal sets, at all margins and scales.
* *What is known about them* (all proved): no singles or at least `a + 2` of them; odd and even singles each 0 or at least `a`; pairwise at least `a` apart; no other
  bad set of margin `≥ a` within `a − 1` points; every face has a unique bad completion.
* *Measured:* none on untruncated lines at margin `≥ 3` up to `N = 32`. At `N = 64`, margin 3, `s = 5`: at most 25 600 per untruncated line, about `1/1400` of `𝓕_8`.

**(g) Reading `[D]`.**
* *What changed.* Structure stops at the rigid cores. The hope that cores at margin `≥ 3` are antipodal is false. They also come from accidents: degenerate ones (a
  coset union times a set with a maximal run of vanishing `e_k`, at the parity boundary) and Galois-descended ones (sets fixed by `σ_{1+N/4}`, whose conditions live over
  `Q(ζ_{N/4})`).
* *What a proof must do.* Count these sporadic cores against the cylinder weights `C(M + a′, a′ − a)`. A bound like `|Spor(N, a′)| ≤ 2^{(1/2 − ε)N}` at every margin would
  suffice for the margins where `max|𝓕| ≍ 2^{N/2}` up to polynomial factors. At `N = 64` the measured cores are far below any family.
* *How many Galois-descended sets there are.* A set fixed by `σ_{1+N/4}` is a subset of `μ_{N/4}`, plus antipodal pairs among the exponents `≡ 2 mod 4`, plus
  `μ_4`-cosets of odd exponents: `N/2` orbits, so at most `2^{N/2}` sets. That is the same order as the antipodal family, so these cores need a polynomial saving, not an
  exponential one.
* *The degenerate cores* are single-window objects (maximal runs of `e_k`). They join (S) as the sporadic problem of the round note (§197, §209, §211).

**Status.** (a) `[X]` with exact checks; (b)–(d), (f) `[P]`; (e) `[T]`; (g) `[D]`. Harness `experiments/cA14_degenerate.py` (about 30 s; the `N = 64` slice search is a
scratch run with logs). Conjecture A is not proved in general. The prize is not proved.

## CA21. Singles and doubles separate; the structure theorem for monomial lines, consolidated `[P]`

Notation of CA19–CA20, with `d` even. Every `T` splits as `T = D ⊔ S`: `D` is the doubles (antipodal, `D = {x : x² ∈ Q}`, `Q ⊂ μ_{N/2}`) and `S` is the `s` singles,
with squares `w_x = x²`.

**(a) Separation lemma `[P]`.** By CA19(a), `W_a(T) = W_{a+s}(D)·B(S)`. The odd `e_m(D)` vanish and `d` is even, so both rows of `W_{a+s}(D)` live on one parity class of
its `a + s` positions. Restricted there, they are, up to signs, the window of `Q` at `N/2` for the half-line with `(a+s)/2` columns, the **half-window** `H(Q)`.

Let `ν(x) = (1, −x, x², …)` and

> `V(S) = { right-parity part of ρ : ρ = Σ_{x∈S} c_x ν(x), ρ vanishing at every wrong-parity position }`.

*Then `T` is bad iff either `rank H(Q) ≤ 1` (so `D` is bad at margin `a + s`, and `T` is a cylinder over `D`), or the row space of `H(Q)` meets `V(S)` nontrivially.*

*Proof.* `T` is bad iff some nonzero combination `ρ` of the rows of `W_{a+s}(D)` lies in `S(S) = span ν(S)`, or the rank is at most 1 (CA19(a)). Such a `ρ` vanishes off the right
parity class, so it is exactly an element of `V(S)` read in the row space of `H(Q)`. ∎

**(b) The dimension of the singles' space `[P]`.** *`dim V(S) = max(0, (s − a)/2)`.*

The wrong-parity conditions say `Σ_x c_x x^{ε} w_x^i = 0` for `(a + s)/2` consecutive `i`, with `ε ∈ {0, 1}`. On the distinct squares these are independent moment
conditions. The map from the kernel to the right-parity part is injective, since `x^k` for `k < a + s` span all functions on `S`. Consequences:
* **`s ≤ a` ⟹ `V(S) = 0`**, so a bad set with at most `a` singles is a cylinder over its doubles. This reproves CA19(f)(1) without the superset argument.
* A rigid set therefore has `s = 0` or `s ≥ a + 2`.
* Each extra pair of singles adds one dimension to `V(S)`.

**(c) Two extra singles add one virtual row `[P]`.** For `s = a + 2`, `V(S)` is the line spanned by the divided differences

> `v(S)_i = Σ_{x∈S} x^{∓1} w_x^i / W′(w_x)`,  `W(z) = Π_{x∈S}(z − w_x)`,

the sign of the exponent being fixed by the parity class. (Lagrange: the kernel of `s − 1` moment conditions on `s` nodes is `c_x ∝ 1/W′(w_x)`.) So

> **`T = lift(Q) ⊔ S` is bad iff `rank H(Q) ≤ 1`, or `rank [H(Q); v(S)] ≤ 2`**:

two extra singles are one extra row on the half-window of `Q`. This is the twisted form of the lift lemma. The degenerate and the Galois-descended rigid sets of CA20 are
instances, with `s = 5 = a + 2`.

**(d) The structure theorem, consolidated `[P]`.** Take a monomial line at rate ½, with `d` even, margin `a ≥ 2`, on the lines named in CA18–CA19 (every untruncated line).
1. *Isolation.* A face has 0, 1 or all bad completions (CA18). More generally, two bad sets differing in `k < a` points are `k`-fold cylinders over their common part
   (CA19(b)).
2. *Unique core and exact count.* Every bad set is uniquely a rigid core plus free points, and
   `|Z(N, a)| = Σ_{k≥0} C(M + a + k, k)·|Rigid(N, a + k)|` (CA19(d)).
3. *Rigid cores.* Antipodal rigid cores are exactly the lifts of the rigid cores of the half-line at `N/2` (CA19(e)). A non-antipodal rigid core has `s ≥ a + 2` singles,
   with each exponent-parity class empty or of size at least `a` (CA19(f), (b) above). Rigid cores are pairwise at least `a` apart, and every face of one has a unique
   bad completion.
4. *Separation.* `T = lift(Q) ⊔ S` is bad iff `Q` is bad at `(N/2, (a+s)/2)` for the half-line, or the row space of `H(Q)` meets `V(S)`, with `dim V(S) = (s − a)/2`
   ((a), (b) above).
5. *Reduction.* Conjecture A for monomial lines is equivalent, up to `N^c`, to `C(M + a′, a′ − a)·|Spor(N/2^j, a′/2^j)| ≤ N^c·max|𝓕|` for all `a′ ≥ a` and `j ≥ 0`
   (CA20(f)). The antipodal terms are the coset families.

**(e) Reading `[D]`.** After (d), the open part of Conjecture A for monomial lines has a single shape:
* *The object.* Count the pairs `(Q, S)`: `Q ⊂ μ_{N/2}` (the doubles, one level down) and `S` a signed set of `s ≥ a + 2` singles, such that the 2-plane `rowspace H(Q)` meets
  the `(s − a)/2`-dimensional space `V(S)`. This is a Schubert condition of codimension `a − 1`.
* *The regime.* Pairs with boundedly many singles are cheap (CA2(b)); the whole difficulty is `s = Θ(N)`.
* *What the conjecture says.* Such pairs are as rare as if each of the `a − 1` conditions, which live in a field of degree `N/2`, cost half the bits of a random `t`-set.
* *Where structure stops.* Every structural input is now used. The parity of binomials gave isolation, the distance theorem and the singles bounds; the lift lemma gave
  the antipodal recursion; Galois gave the flip constraints. What remains is arithmetic: the second and later digits (CA9–CA10) or an archimedean energy bound valid
  for growing degree (round note §211(f)).

**Status.** (a)–(d) `[P]`; (e) `[D]`. Harness `experiments/cA15_separation.py` (about 35 s). Conjecture A is not proved in general. The prize is not proved.

## CA22. Bekenstein–Hawking: the gap is a horizon, free points are its radiation `[P]`

Notation of CA19–CA21: a monomial line `(c₁, c₂)`, `d = c₂ − c₁`, margin `a`, `|T| = t = M − a`, `p = t − c₁`. For a bad `T` with left kernel `(λ : μ)` of its window,

> `F(y) = (λ + μ y^d)·E_T(y) = L(y) + y^{p+a}·H(y)`,  `deg L ≤ p − 1`,  `deg H ≤ c₂ − a`.

**Dictionary `[D]`.**
* *Horizon:* the gap, the `a` vanishing coefficients of `F` at `y^p, …, y^{p+a−1}`.
* *Inside and outside:* the two sides `L` and `H`.
* *Radiation:* the free points, which are the factors `1 + xy` shared by both sides.
* *Black hole:* the rigid core, which is what is left when the radiation is gone.
* *Area:* the number of nodes at a level of the 2-adic tree. The `μ_L`-cosets of `μ_N` number `A_L = N/L`.

**(a) The window always has rank one; free points are seen from both sides `[P]`.** For every bad set on every line, both window rows are nonzero.
* Row 2 contains `e_0 = 1`, or `e_t ≠ 0`, or lies inside `[1, t − 1]`, where a run of `a` zeros on `M − 1 − (a − 1)` points is forbidden by CA18(b). Row 1 is nonzero likewise.
* Hence `λ ≠ 0` and `μ ≠ 0`, `L(0) = F_0 = λ ≠ 0`, and when `c₂ ≥ a` the side `H` has degree exactly `c₂ − a`, with leading coefficient `μ e_t`.

By the free-point formula CA20(d), `[y^{p−1}]F/(1 + xy) = (−x)^{p−1}L(−1/x)`. Since `F(−1/x) = 0` for `x ∈ T`,

> **`x` is free ⟺ `L(−1/x) = 0` ⟺ `H(−1/x) = 0`.**

**(b) Bekenstein bound `[P]`.** *Every bad set satisfies*

> `#free(T) ≤ R(ℓ, a) := min(t − c₁ − 1, c₂ − a)`  (only the first term when `c₂ < a`).

The radiation must be visible from both sides of the horizon, and the sides have room for `deg L ≤ p − 1` and `deg H = c₂ − a` quanta. Neither side vanishes, by (a). The
bound is sharp: at `N = 16` it is attained by 744 of the 2 032 bad sets; at `N = 32` on 22 of the 136 (line, margin) pairs of the census.

**(c) The black hole is what the radiation leaves `[P]`.** Let `F_T` be the free set and `f = |F_T|`. Distinct free points give coprime factors, so `E_{F_T}` divides both sides:
`L = E_{F_T}·L′`, `H = E_{F_T}·H′`, and

> `(λ + μ y^d)·E_R(y) = L′(y) + y^{p+a}·H′(y)`,  `deg L′ ≤ p − 1 − f`,  `R = T ∖ F_T`.

So the core `R` has a gap of width at least `a + f` at its own window `[p − f, p + a − 1]`, with the same multiplier: `R` is bad at margin `a + f`. This is the existence
half of the unique-core theorem CA19(d) in two lines, without the distance theorem. Emission shrinks the black hole and widens its horizon one step per quantum.

**(d) Evaporation law `[P]`.** Every `T₀ ∈ Z_{a+1}` has `N − t + 1 = M + a + 1` completions, all bad, and the added point is free in each. Hence

> `Σ_{T∈Z_a} #free(T) = (M + a + 1)·|Z_{a+1}|`,  so  `|Z_{a+1}| ≤ R(ℓ, a)/(M + a + 1) · |Z_a ∖ Rigid_a|`.

Consequences:
* The counts decay at least by the factor `R/(M + a + 1)` per unit of margin.
* `Z_a = ∅` for `a > a_max := min(M − c₁ − 1, c₂)`, a maximal mass.
* The exact count of CA19(d) is a finite sum:
  > `|Z(N, a)| = Σ_{k=0}^{R(ℓ,a)} C(M + a + k, k)·|Rigid(N, a + k)|`.

Checked exactly at `N = 16`, and at `N = 32` on the census log.

**(e) Area law for the horizon states `[P]`.** For `L = 2^j`, the rigid cores obtained by lifting `j` times from margin 1 (CA19(e)) are unions of `N/(2L) − 1` cosets of
`μ_L`, so they are points of the level-`L` horizon. Their number is at most `C(N/L, N/2L − 1) = 2^{A_L − O(log A_L)}`, and

> `log₂|𝓕_L| = A_L + log₂ C(M + L, L − a) − O(log N)`:  **entropy = horizon area + radiation.**

Lifting `N/2 → N` maps level `L` to level `2L`, with the same number of nodes `N/2L`: the lift preserves both the area and the entropy of a horizon state (CA19(e)).

**(f) The holographic form of Conjecture A `[D]`.** With (d), Conjecture A for monomial lines (CA20(f)) reads

> `S(Spor(N, a + k)) + log₂ C(M + a + k, k) ≤ max_L (A_L + S_rad(L)) + O(log N)` for `0 ≤ k ≤ R(ℓ, a)`, and the same after lifts:

no sporadic black hole, together with its radiation, carries more entropy than the largest horizon.
* The structured black holes, the coset cores, saturate the area law.
* The sporadic ones measured so far are far below it: none on untruncated lines at `N = 16`; at most 6 528 (margin 2) at `N = 32`, against `2^{A_2} ≈ 2^{16}`; at `N = 64`,
  margin 3, `s = 5`, at most 25 600 per line, against `|𝓕_8| ≈ 2^{25}`.

**(g) Reading `[D]`.** Black-hole thermodynamics fits the window as a dictionary between the two settings:
* the window's gap is a horizon separating two polynomials;
* a free point is a quantum that both sides see;
* the number of quanta is bounded by the room on each side (Bekenstein);
* removing the quanta leaves a core with a wider gap (evaporation);
* counts fall with the margin at a rate set by the room (the evaporation law);
* the coset families are the horizon states, with entropy equal to the number of nodes at their level of the 2-adic tree (Bekenstein–Hawking).

What the dictionary does not supply is a microscopic count of the sporadic black holes. That is the open input (S)/(D) of CA20–CA21.

**Status.** (a)–(e) `[P]`; (f), (g) `[D]`. Harness `experiments/cA16_horizon.py` (about 10 s; the `N = 32` checks use the census log of CA19). Conjecture A is not proved in
general. The prize is not proved.

## CA23. Siegel zeros and the adelic polynomial method: Conjecture A is the square root of the configuration space `[P]`, `[D]`

**Sources and status `[D]`.** The engine is reported in recent, unrefereed work, and only its shape is used here.
* The OpenAI manuscript "Uniform exclusion of Landau–Siegel zeros" (October 2026), in the account with explicit constants by W. Banks,
  [arXiv:2610.15483](https://arxiv.org/abs/2610.15483).
* B. Kerr's simplification by pigeonhole and Masser's zero estimate, [arXiv:2610.21099](https://arxiv.org/abs/2610.21099).
* T. Tao's sketch of B. Green's version, [terrytao.wordpress.com, 2026-10-19](https://terrytao.wordpress.com/2026/10/19/a-sketch-of-the-proof-of-non-existence-of-siegel-zeroes/).

**(a) The method in one paragraph `[D]`.** The key bound is

> `Σ_{ε^{−2} ≤ p ≤ εR, (D/p) = −1} log p / p ≤ (1 + O(ε)) log N`,  `R ≈ N²`:

the inert primes carry at most **half** of the Mertens weight `log R ≈ 2 log N`. It comes from one integer `M`, the squared covolume of a lattice of polynomials
`P(z₁, z₂)` sampled with multiplicity on the grid `E = {(m + n√D, m − n√D) : 0 ≤ m, n < N}`, with three properties:
* `M ≠ 0`, by a zero estimate;
* `log|M| ≤ (1 + O(ε))R²S log N`, by Hadamard;
* `v_p(M) ≥ (1 − O(ε))R²S/p` for every inert `p`. The Frobenius congruence `(m + n√D)^p ≡ m − n√D (mod p)` puts `E` on the curve `z₁^p = z₂` modulo `p`, so the basis
  `z₁^v(z₁^p − z₂)^k z₂^j` has values divisible by `p^k`.

The product formula `Σ_p v_p(M) log p = log|M|` gives the bound. A Siegel zero would make almost every small prime inert. The argument uses no character sums.

**(b) The same half in Conjecture A: the square-root law `[P]`.** For `t = N/2 − a` with `a` fixed,

> `C(N/2, t/2)² / C(N, t) = (2/√(πN/2))·(1 + o(1))`,

checked for `N = 2^5, …, 2^14`. So the antipodal family has size `Θ(N^{−1/4})·|X|^{1/2}`, where `|X| = C(N, t)`. At margin 2 on `d`-even lines, the coset families with `L ≥ 4` have
`|𝓕_L| ≤ 2^{N/L}·N^{O(L)} = o(C(N/2, t/2))` as `N → ∞`, so `max|𝓕| ∼ C(N/2, t/2)`. Hence Conjecture A at margin 2 reads

> **`|Z_0| ≤ N^c·|X|^{1/2}`**:

the zeros carry at most half of the log-weight of the configuration space, as the inert primes carry at most half of the Mertens weight.

**(c) Conjecture A is the characteristic-0 shadow of square-root cancellation `[P]`.** For a degree-one prime `𝔓 = (q, ζ − r)` put `S_c = Σ_{T∈X} e(c·D(T)/q)`.
Since `Z_0 ⊂ Z_𝔓`,

> `|Z_0| ≤ |Z_𝔓| = |X|/q + (1/q)·Σ_{c≠0} S_c`.

Two consequences follow.
* **Square-root cancellation implies A.** If `|S_c| ≤ N^{c′}|X|^{1/2}` for all `c ≠ 0` at one degree-one prime with `q ∈ [|X|^{1/2}, 2|X|^{1/2}]`, then `|Z_0| ≤ (1 + N^{c′})|X|^{1/2}`. That
  is Conjecture A at margin 2. Such primes exist by Linnik's theorem, since `|X|^{1/2} ≈ 2^{N/2}`.
* **The zeros force large sums.** For every degree-one prime, `max_{c≠0}|S_c| ≥ (q/(q−1))(|Z_0| − |X|/q)`. Once `q ≥ N^{1/2}|X|^{1/2}`, the antipodal family alone forces some
  `|S_c| ≥ (1 − o(1))·N^{−1/4}|X|^{1/2}`. **The structured zeros are the square-root barrier of round note §219.**

So single-prime equidistribution reaches Conjecture A exactly at its own barrier and no further. A proof with an `N^{o(1)}` loss must combine primes, which is what (a)
does. Checked exactly at `N = 16` on every margin-2 line with zeros, at the ten degree-one primes from 97 to 449: both inequalities hold, and
`max|S_c| ≤ 8.9·|X|^{1/2}`.

**(d) The Frobenius dictionary `[P]`.** For an odd prime `p`, `α^p ≡ σ_p(α) (mod p)` on `Z[ζ_N]`. For `p ≡ −1 (mod N)`, `σ_p` is complex conjugation, and on the unit circle
`e_{t−k}(T) = e_t(T)·ē_k(T)`. Hence

> `e_k(T)^p ≡ e_{t−k}(T) / e_t(T)  (mod p)`:

the elementary-symmetric sequence of every set is `p`-adically reversed. This is the analogue of `(m + n√D)^p ≡ m − n√D`. For `p ≡ 1 (mod N)` the congruence is trivial.
Checked on random sets at `N = 16, 32`.

**(e) What transfers and what does not `[D]`.**
* *What is shared.* The half (the square root, (b)); the barrier for single-prime methods (§219 here, and character-sum methods for Siegel zeros); and the product
  formula as the engine that gets past it.
* *Why the engine has no fuel in Conjecture A as stated.*
  - In the Siegel problem the unknown is the Frobenius distribution of one fixed quadratic field, and the grid is explicit.
  - In Conjecture A the field is cyclotomic and every Frobenius is known (`σ_p`; the reversal of (d) for `p ≡ −1 (mod N)`). The unknown is which points of the
    `e`-embedding lie on the quadric `D = 0`.
  - An integer built from the `e`-embedding as in (a) is divisible by the reversal primes for every set, zero or not, so it cannot tell the zeros apart.
* *Where it could act.* An unknown prime distribution attached to a fixed set: the minor ideals `I(T)` of the gcd form of Conjecture B (strategy note, "the gcd
  form of B past the barrier").
  - "Which degree-one primes contain `I(T)`" is the analogue of "which primes are inert".
  - The strategy note's no-go triangle asks for "a fourth kind of argument" that uses `log p` without character sums. The adelic polynomial method is such an
    argument.
  - The missing input is a grid-like family of sets whose reductions at those primes lie close to one low-degree curve. It is not yet identified.
* *What is gained for Conjecture A.* The precise position of the problem: by (b)–(c) it is the square-root shadow of a B-type cancellation at one prime of size
  `|X|^{1/2}`. It sits exactly on the barrier, so its proof, like the exclusion of Siegel zeros, has to be adelic.

**Status.** (b), (c), (d) `[P]`, with `[T]` checks; (a), (e) `[D]`. The Siegel-zero results cited are recent preprints and a blog sketch, not refereed. Harness
`experiments/cA17_sqrt_law.py` (about 11 s). Conjecture A is not proved in general. The prize is not proved.

## CA24. The Siegel-zero literature as a dictionary; exceptional cores are quadratic phenomena (a Stark analogue) `[P]`, `[D]`

Source for the classical statements: [Wikipedia, "Siegel zero"](https://en.wikipedia.org/wiki/Siegel_zero), read in full, with its references to Landau, Siegel,
Tatuzawa, Stark, Granville–Stark, Goldfeld, Colmez, Heath-Brown and Granville.

**(a) Dictionary `[D]`, with the proved counterpart in each row.**

| Siegel zeros | Conjecture A for monomial lines |
|---|---|
| an exceptional real zero `β` of `L(s, χ_D)` near 1 | a sporadic rigid core (CA19–CA21) |
| **Landau:** at most one exceptional zero among characters of nearby moduli, by twisting with the biquadratic field `Q(√D, √D′)`: the product character `χ_Dχ_{D′}` would have to be exceptional too, and positivity forbids it | **at most one exceptional completion** of a face (CA18(c)): two completions `x, x′` would make the product `T₀ + x + x′` have a vanishing `e_k`, and the parity of `C(M − 1, k)` forbids it |
| **Deuring–Heilbronn:** an exceptional zero repels all other zeros | **distance theorem** (CA19(b)): bad sets closer than `a` points share a core at margin `a + k` |
| **Stark:** an exceptional zero of `ζ_K` comes from a quadratic subfield `F ⊂ K` | **(b) below:** a rigid core with fewer than `2a` singles is defined over the index-2 subfield `Q(ζ_{N/2})` |
| class number formula `L(1, χ_D) = 2πh(D)/(w_D√|D|)`; Brauer–Siegel `log(hR) ∼ log√|Δ|` | the square-root law `C(N/2, t/2) ≍ N^{−1/4}C(N, t)^{1/2}` (CA23(b)) |
| Siegel: `L(1, χ) ≫_ε q^{−ε}`, ineffective (lower bound at the square root) | Conjecture A: `|Z_0| ≪ N^c·|X|^{1/2}` (upper bound at the square root) |
| **Heath-Brown:** Siegel zeros exist ⟹ infinitely many twin primes | CA23(c): Conjecture A fails ⟹ some window sum `≥ |Z_0|/2` at every degree-one prime of norm `≥ 2|X|/|Z_0|` |
| **parity problem:** sieves cannot see the parity of `Ω(n)`; Granville: under Siegel zeros the factor 2 is sharp | the mod-2 layer cannot see signs: `x ≡ −x (mod 2)`, so `D(T) mod 2` depends only on the fold (CA9). Sporadic cores differ from structured sets only in the sign layer (CA16) |
| Landau–Siegel "no Siegel zeros" ⟺ `L′/L(1, χ_D) = O(log|D|)` ⟺ `h(j(τ_D)) ≪ log|D|` (CM heights) | Conjecture A ⟸ square-root cancellation at one prime of norm `≈ |X|^{1/2}` (CA23(c)) |
| OpenAI / Banks / Kerr / Green: adelic polynomial method (2026 preprints) | the multi-prime argument Conjecture A needs (CA23(e)) |

In both columns the exceptional object is unique locally (Landau; isolation), repels its neighbours (Deuring–Heilbronn; distance), and descends to an index-2
structure (Stark; (b) below). In both, the conjectured size is a square root, and methods that use one character or one prime at a time stop at that square root.

**(b) Stark analogue: exceptional cores are quadratic phenomena `[P]`.** Let `σ : ζ ↦ ζ^{1+N/2}`, the generator of `Gal(Q(ζ_N)/Q(ζ_{N/2}))`. It negates the odd-exponent
points and fixes the even ones. On an untruncated line at margin `a`:

> *If `T` is bad with `s < 2a` singles, the smaller of its odd-exponent and even-exponent single classes has fewer than `a` points, and all of them are free.
> Removing them leaves a bad set, at a higher margin, all of whose singles have one exponent parity. Such a set is fixed by `σ` (or, after the rotation by `ζ`,
> by `σ` again), so its elementary symmetric functions lie in `Q(ζ_{N/2})` (respectively `ζ^k·Q(ζ_{N/2})`). In particular every rigid core with `s < 2a` singles
> is defined over the index-2 subfield, up to rotation.*

*Proof.* `s < 2a` makes one class smaller than `a`. If it is nonempty, the Galois flip CA19(f)(2) makes its points free. With no odd single, the odd-exponent
points come in antipodal pairs, which `σ` swaps, and the even ones are fixed; so `σ(T) = T` and `σ(e_k(T)) = e_k(T)`. ∎

Checked:
* at `N = 16`, margins 2–5, on all 816 bad sets with `s < 2a` on untruncated lines (288 rigid, each with one class empty);
* at `N = 64`, on all 841 rigid sets of the `s = 5` slice at margin 3 (CA20(e)). Each descends to `Q(ζ_32)`, and 126 of them (15 %) further to `Q(ζ_16)`: those fixed by `σ₁₇`.

So the sporadic cores of CA20, the degenerate one and the Galois-descended one, are not accidents of the search slice. Every rigid core with fewer than `2a` singles
lives over `Q(ζ_{N/2})`, just as every exceptional zero of a Dedekind zeta function lives on a quadratic subfield.

**(c) Reading `[D]`.**
* *Where the exceptional objects can be.* For rigid cores with `s < 2a` singles, their conditions live in a field of half the degree, `N/4` instead of `N/2` rational
  coordinates per condition. They are therefore the cheapest accidents, as Siegel zeros are the cheapest violations of GRH.
* *What remains.* The cores with `s ≥ 2a` singles, both classes of size at least `a`, need not descend. At `N = 32`, margin 2, the sporadic rigid sets with singles
  split `2 + 2` are of this kind.
* *What would be needed.* A Landau–Siegel-type statement for them: a lower bound on the arithmetic size of the window at non-zeros that is uniform in `N`. Its
  absence is the analogue of the ineffectivity in Siegel's theorem.

**Status.** (b) `[P]`, with `[T]` checks; (a), (c) `[D]`. Harness `experiments/cA18_stark.py` (about 10 s). Conjecture A is not proved in general. The prize is not proved.

## CA25. Transfers from the literature: Odlyzko's lemma and Pólya counting make every symmetric bad set free; KKH is the coset family; what is left is the asymmetric rigid cores `[P]`, `[T]`, `[D]`

Sources:
* A. M. Odlyzko, *On subspaces spanned by random selections of ±1 vectors*, J. Combin. Theory Ser. A 47 (1988). This is the lemma behind
  J. Kahn, J. Komlós, E. Szemerédi, *On the probability that a random ±1 matrix is singular*, J. Amer. Math. Soc. 8 (1995).
* Burnside's lemma and Pólya's enumeration theorem.
* D. Krachun, S. Kazanin, U. Haböck, *Failure of proximity gaps close to capacity*, [ePrint 2026/782](https://eprint.iacr.org/2026/782), read through
  the local copy and `refs/DIGEST_kkh_eprint_2026-782.md`.
* C. D. Tóth, *The Szemerédi–Trotter theorem in the complex plane*, Combinatorica 35 (2015).

**(a) Odlyzko's lemma and its Bézout form `[P]`.** *A linear subspace `W ⊂ C^N` of dimension `k` contains at most `2^k` points of `{0,1}^N`.*
More generally, for an affine variety `V ⊂ C^N` with irreducible components `V_i`,

> `|V ∩ {0,1}^N| ≤ Σ_i deg(V_i)·2^{dim V_i}`.

*Proof.* Induct on the dimension of an irreducible `V`. If every coordinate is constant on `V`, then `V` is a point. Otherwise pick a coordinate `x_j` that is
not constant on `V`. The Boolean points of `V` split between `V ∩ {x_j = 0}` and `V ∩ {x_j = 1}`. Each of these has components of dimension at most
`dim V − 1` and total degree at most `deg V` (the Bézout inequality for a hyperplane section). So the count is at most `2·deg V·2^{dim V − 1}`. ∎

*Use.* In indicator coordinates `b ∈ {0,1}^N`, `e_1(T) = Σ_{i<M}(b_i − b_{i+M})ζ^i`. So `Z(e_1)` is the cube intersected with a subspace of dimension `N − M = M`,
and `|Z(e_1)| ≤ 2^{N/2}`, with equality on the antipodal sets (harness claim (3)). **Conjecture A for the first window is Odlyzko's lemma.** A window of
growing degree defines a variety whose degree is exponential in `N`, so the Bézout form gains nothing there. Only the linear structure of a zero set is counted
cheaply `[D]`. (b) and (c) supply it.

**(b) The orbit lemma `[P]`.** *Let `N = 2^K ≥ 8` and `M = N/2`. Every affine bijection `g(x) = ux + r` of `Z/N` other than the identity has at most `N/2 + 1`
orbits, except the two flips `σ(x) = (1 + M)x` and `σ′(x) = (1 + M)x + M`, which have `3N/4`.*

*Proof.*
* *Translations* `x ↦ x + r` have `gcd(r, N) ≤ N/2` orbits.
* *Involutions* satisfy `u² ≡ 1` and `(u + 1)r ≡ 0`, so `u ∈ {−1, M − 1, M + 1}`, and they have `(N + #fix)/2` orbits. For `u = −1` and `u = M − 1` we have
  `v_2(u − 1) = 1`, so `#fix ≤ 2`. For `u = M + 1` the condition forces `r ∈ {0, M}` and `#fix = M`: these are the flips.
* *Order `n ≥ 4`.* `Aff(Z/2^K)` is a 2-group, so `n` is a power of 2, and Burnside gives `#orbits = (1/n)Σ_{i<n} #fix(g^i)`.
  - `#fix(id) = N`, and the unique involution `g^{n/2}` fixes at most `M` points.
  - Every other power fixes at most `N/4` points. A non-identity map `x ↦ u′x + r′` fixes `gcd(u′ − 1, N) ≤ N/4` points unless `u′ ∈ {1, 1 + M}`. For those
    `u′` it fixes nothing unless it is a flip, and a flip is an involution.
  - Hence `#orbits ≤ (N + M + (n − 2)N/4)/n = N/4 + N/n ≤ N/2`. ∎

Harness claim (1) checks the lemma by brute force for `N = 8, …, 256`.

**(c) Pólya counting and the reduction `[P]`.** The `t`-subsets fixed by `g` number `[z^t]Π_{O}(1 + z^{|O|})`, the product over the orbits `O` of `g`
(harness claim (2), every `g` at `N = 16`). By (b), the subsets of `μ_N` with an affine symmetry other than a flip number at most

> `(N²/2)·2^{N/2+1} = N²·2^{N/2}`,

which is the margin-2 bound of Conjecture A up to `N^{5/2}`, since `C(N/2, t/2) ≍ N^{−1/2}2^{N/2}`.

Every set of bad sets `Z_a(ℓ)` of a monomial line is `Aff`-invariant. A rotation `T ↦ ζ^rT` multiplies the window by `diag(1, ζ^{−rd})` on the left and by a
diagonal matrix on the right, and `σ_u` acts on its entries as a field automorphism. Hence, on every monomial line,

> `|Z_2(ℓ)| ≤ N²·2^{N/2} + |Z_2(ℓ) ∩ (Fix σ ∪ Fix σ′)| + (N²/2)·#{free Aff-orbits in Z_2(ℓ)}`.

* **Every symmetric family is free at once, with no arithmetic.** This covers:
  - the antipodal sets (`x ↦ x + M`, `N/2` orbits);
  - the coset unions (`x ↦ x + N/L`);
  - the reflection and dihedral families (`x ↦ κ − x`, at most `N/2 + 1` orbits), the "dihedral symmetry behind every exponential family" of round note §212;
  - the sets Galois-descended to depth at least 2 (`σ_{1+N/4}` has exactly `N/2` orbits; `T2` of CA20 is one of them).
* **The flips are the descent of CA24.** `Fix σ = {A ⊔ lift(B)}` is defined over `Q(ζ_{N/2})`, and its bad sets are bad sets of a pencil one level down
  (CA24(b); round note §215). The flips are the only symmetries that are not free. They are handled by induction on `N`, not by counting.
* **So at margin 2, Conjecture A is a statement about free `Aff`-orbits**, together with pencils one level down. The same holds for the rigid cores at every
  margin `a′`, with the size-refined count `[z^{M−a′}]Π_O(1 + z^{|O|})`.

**(d) Census `[T]`.**

*At `N = 16`* (every monomial line, margins 2–4): every rigid core has a non-flip affine symmetry. There are 768 at margin 2 and 16 at margin 4; at margin 3 every
bad set is a cylinder. The asymmetric bad sets are all cylinders: 512 of them at margin 2.

*At `N = 32`*, margin 2, on all 56 lines with zeros (log `notes/o026_scripts/cA_sym_20261021/symcensus32.txt`):

| | non-flip symmetry | flip only | trivial stabilizer |
|---|---|---|---|
| rigid cores | 794 368 | 54 784 | 121 856 |
| cylinders | 208 000 | 551 936 | 3 858 432 |

* On untruncated lines the asymmetric rigid cores occur on six lines, 2 048 on each (four free orbits): `(3,7)`, `(4,8)`, `(7,11)`, `(8,12)` with `d = 4`,
  and `(3,11)`, `(4,12)` with `d = 8`. Every one of them has exactly `a + 2 = 4` singles, the stratum CA2(b) already bounds by `N^{O(1)}·C(N/2, t/2)`.
* Asymmetric rigid cores with more singles (6, 8 or 10) occur only on `(0,8)` and `(7,15)`, whose window is the single middle coefficient `e_7` (round note §212,
  §220). Each of these lines has 50 688 asymmetric rigid cores (99 free orbits), 35 840 of them with at least 6 singles. Only 4 608 have a symmetric fold at
  level 16; the rest are asymmetric at both levels.
* The non-antipodal rigid cores at margin 3 (1 024, on the same two lines) all have 5 singles, so they are flip-fixed by CA24.

**(e) KKH is the coset family `[D]`.**
* *Their line.* `u_0 = x^{rm}`, `u_1 = x^{(r−1)m}` over a 2-power subgroup, with codewords of degree at most `(r−2)m`, is a monomial line with `d = m`. Its bad
  points come from unions of `r` cosets of `μ_m`, the rigid cores of the coset family `F_m`. In the language of (c) they are the Pólya count
  `[z^{rm}](1 + z^m)^{n/m} = C(n/m, r)` of the translation `x ↦ x + n/m`. Their list-size count `C(s, r − 1)` (§3, Remark 5) is the same count one coset lower.
* *Their Lemma 1.* The pair-free `r`-subsets of `μ_s` have `2^r·C(s/2, r)` distinct sums once `p > s^{s/2}`. This is the characteristic-0 basis fact (the
  half-system is a `Z`-basis of `Z[ζ_s]`, CA2(d), CA3(a)), carried to `F_p` by the norm bound `|N(P − Q)| ≤ (2r)^{φ(s)} < p`. That is the degree-one-prime
  reduction of CA23. Harness claim (6).
* *Consequence.* KKH find `2^{Ω(1/η)}` bad points at distance `δ − η`. For a monomial line at margin `a`, `η = a/N`, and the coset family has
  `2^{N/L}·N^{O(L)}` members, where `L < 2a` is the least admissible coset size `≥ a`; that is again `2^{Θ(1/η)}`. **Conjecture A for monomial lines says that
  KKH's construction is extremal up to `N^c`: no line carries more bad sets than its largest Pólya count.** The regimes differ: KKH take `|G| ≈ log n`, so the
  margin is about `n/log n`, while here the margin is bounded. The mechanism is the same: coset unions, separated by distinct sums.

**(f) Incidences: a dead end, recorded `[D]`.** With `s = a + 2` singles, CA21(c) says that `T = lift(Q) ⊔ S` (with `Q` good) is bad iff the point `[v(S)] ∈ P^a`
lies on the projective line `P(rowspace H(Q))`. That is a point–line incidence, and Szemerédi–Trotter over `C` (Tóth) bounds such incidences by
`|P|^{2/3}|L|^{2/3} + |P| + |L|`. But this stratum is already cheap (CA2(b)). For `s = Θ(N)` the incidence is between the Grassmannian `G(2, m)` and Schubert
cycles in dimension `m ≈ s/2`, where no incidence bound holds without a nondegeneracy hypothesis, and the families violate it. Not to be retried.

**(g) Searched, nothing to transfer `[D]`.**
* *Prime-power Chebotarev.* No characterization of singular DFT minors exists for prime-power order. Zhou ([arXiv:2608.06335](https://arxiv.org/abs/2608.06335))
  is on cyclic `n`-roots; Malavolta–Rosen ([arXiv:2606.08662](https://arxiv.org/abs/2606.08662)) on the prime-order NTT; Loukaki
  ([arXiv:2412.08600](https://arxiv.org/abs/2412.08600)) on `n = pr`.
* *Already used in the round note.* Littlewood's `p`-quotients are in §211(d), Forney's erasure syndromes in §216, the archimedean energy method in §211–§212.

**(h) Milestone (fourth): where the proof stands `[D]`.**
* *Free structure.* Everything structural now comes for free:
  - isolation, distance, the unique core and the exact count (CA18–CA19);
  - separation (CA21) and the flip descent (CA24);
  - by (c), every bad set at margin 2 with a non-flip affine symmetry, by orbit counting alone.
* *The open object is sharper.* It is the free `Aff`-orbits of rigid cores with many singles, plus the pencils one level down.
  - At `N = 32` such cores occur only on the middle window `e_7`: 99 free orbits, with up to 10 singles.
  - On every untruncated line they have exactly `a + 2` singles.
* *What the weights still need.* The exact count weights a core at margin `a′` by `C(M + a′, a′ − a)`, and a cylinder over a symmetric core is asymmetric. The
  size-refined Pólya count at high `a′` counts every fixed set, bad or not, so it overshoots by a binomial factor. The weighted count still needs badness at high
  margins. CA22 gives the maximal margin `min(M − c1 − 1, c2)` and the evaporation law, but not a rate.
* *The next step.* A Landau–Siegel-type statement for free orbits: a rigid core with trivial stabilizer and many singles costs the full `N/2` bits per condition.
  CA24(c) named this, and (c) shows that at margin 2 it is all that remains besides induction on `N`.

**Status.** (a)–(c) `[P]`; (d) `[T]`; (e)–(h) `[D]`. Harness `experiments/cA19_transfer.py` (about 10 s). Conjecture A is not proved in general. The prize is
not proved.
