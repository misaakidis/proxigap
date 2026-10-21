# The prize in apolar form (2026-10-20)

Standard terminology; parameters `(n, k, a, b, λ)`, the instance in §5 only. Tags as in `AGENTS.md`. Companion to
`notes/DIRECTION_FIVE_STATEMENTS_20261020.md` (Statements 1–5) and `notes/CONJECTURES_A_B_STRATEGY_20261020.md`. Reviewed before commit
(gate: fixes to the characteristic hypothesis, genericity of the pencil, the rigidity sentence, the scope of the conjecture, the
unit-equation sentence and two tags applied). **The prize is not proved.**

## 1. Bad challenges are Waring decompositions `[P]` ⟨any evaluation set `D`; Hankel form in any characteristic, binary-form form in characteristic `0` or `> n − k − 1`⟩

`C = RS[F, D, k]`, `|D| = n`, error-set size `t`, margin `a = n − k − t ≥ 1`, `d := n − k − 1 = t + a − 1`. Identify a syndrome vector
`s ∈ F^{n−k}` with the binary form `F_s(X, Y) = Σ_j C(d, j) s_j X^{d−j}Y^j`; the parity-check column of `x ∈ D` is then `(X + xY)^d` up to a
scalar (the rational normal curve of degree `d`). For `T ⊆ D` let `σ_T(z) = Π_{τ∈T}(z − τ)`, a degree-`t` divisor of `P_D(z) = Π_{x∈D}(z − x)`.

> **Sylvester's theorem (apolarity).** `F_s ∈ span{(X + τY)^d : τ ∈ T}` ⟺ `σ_T` is apolar to `F_s` ⟺ `Cat_{a,t}(F_s)·σ_T = 0`, where
> `Cat_{a,t}(F_s) = (s_{i+j})_{0≤i<a, 0≤j≤t}` is the catalecticant (Hankel) matrix. (The last condition is the key equation and holds in
> every characteristic; the binary-form reading needs characteristic `0` or `> d`.)

So a word agrees with a codeword off `T` iff its syndrome has a **Waring decomposition supported on `T`**, and for a line `(u, w)`:

> `γ` is a bad challenge with error set `T` ⟺ the `2 × a` matrix `[Cat(F_{s(u)})σ_T, Cat(F_{s(w)})σ_T]` has rank exactly one **and**
> `Cat(F_{s(w)})σ_T ≠ 0` (Def. 4.3: rank zero is correlated agreement; a zero `w`-column is the challenge at infinity) ⟺ the member
> `F_{s(u)} + γF_{s(w)}` of the line's **pencil of binary forms** has a Waring decomposition supported on `T` and `F_{s(w)}` has none.

This is Statement 3 (the syndrome window is the catalecticant; for two-frequency lines its entries are the `e_j(T)` and its minors Schur
polynomials) in classical form, for every evaluation set.

## 2. The count is a count of divisors on a determinantal locus `[P]`

`S(u, w) = {σ ∈ P^t : rank[Cat(F_{s(u)})σ, Cat(F_{s(w)})σ] ≤ 1}` is the determinantal locus of a `2 × a` matrix of linear forms, ruled by the
linear spaces `L_γ = P(ker Cat(F_{s(u)} + γF_{s(w)}))`, `γ ∈ P¹`. If the pencil is **1-generic** (no member, including `γ = ∞`, has catalecticant
rank `< a`) it is a cone over a rational normal scroll of codimension `a − 1` and degree `a`, with vertex the base locus (Eisenbud;
Eagon–Northcott; Kronecker's normal form of pencils); for `a = 2` a quadric of rank `≤ 4`. **The attack lines are not 1-generic:** every
pull-back line has `w = x^k`, so `F_{s(w)} = Y^d` has rank one. In every case

> **`Λ_mca(u, w) = #{γ ∈ F : L_γ` contains a degree-`t` divisor of `P_D` off the base locus`}`** (the ruling `L_∞` excluded), and the bad
> error sets are those divisors.

For `D = μ_n`, `P_D = z^n − 1`: **bad error sets are degree-`t` divisors of `z^n − 1` on the catalecticant locus of the pencil.** Coset unions are
divisors in `F[z^M]` (the subgroup mechanism; pull-back lines, Statement 2); antipodal and mirror symmetry are symmetries of the divisor.
*Rigidity in this language:* for a core `T₀` (`|T₀| = t − 1`) the divisors `(z − x)σ_{T₀}`, `x ∈ D ∖ T₀`, lie on a line of `P^t`; the locus `S(u, w)`
meets that line in `≤ 2` points or contains it (each ruling, being linear, in `≤ 1`). For every linear code with `d(C) ≥ t + 3` this is the
coordinate-free one-point lemma (round note §183(a), proved from the parity-check columns, not from the window algebra of Statement 3½).

## 3. What the problem reduces to — two statements, not one

> **`[X]` Statement S as first written (review, same night):** perturbing the pull-back of the `(256, 2)` line on `≤ 2048` positions leaves
> `≥ 3^{82} > 2^{126.86}` bad challenges at margin `6144` (no correlated agreement can appear, since `w = x^k`) while the pencil is no longer a
> pull-back. The robust form replaces it:
>
> **Statement S (robust strong clause, structure) `[C]`.** Every pencil over `F` at the deployed length `n` with more than `2^{b−λ}` bad challenges
> at margin `A` agrees, up to a cofactor of degree `< n/N`, with the pull-back of a pencil on a subgroup domain `μ_N` outside at most `e` positions,
> where that horizon pencil has more than `2^{b−λ}` bad challenges at margin `⌈(A + e)N/n⌉`.
>
> *As first written (retracted):* Every pencil over `F` at the deployed length `n` with more than `2^{b−λ}` bad challenges at
> margin `a·n/N` is, up to a cofactor of degree `< n/N`, the pull-back of a pencil on a subgroup domain `μ_N` (the horizon).
>
> **Conjecture AB (count at the horizon).** There is an absolute constant `K` such that for every `N = 2^k`, every finite field `F ⊇ μ_N`,
> every `a ≥ 2` and every pencil of binary forms of degree `t + a − 1` over `F`:
> `#{degree-t divisors of z^N − 1 on S(u, w), off the base locus} ≤ Σ_𝓕 |𝓕| + C(N, t)·|F|^{−(a−1)} + K·C(N, t)^{1/2}`,
> the sum over the maximal torsion-coset families `𝓕 ⊆ S(u, w)` of pair or coset type.

*Not equivalent (peer review):* the far-pair input `Ξ_ind ≤ s²` (§183) is averaged over primes, G4′ (§190) is a characteristic-0
statement implying it, and Conjecture LD (round note §192) is a statement at one prime, the analogue of AB; none of the first two reaches `r`.
*Scope (as reviewed).* AB is stronger than Conjecture B (it has no exceptional set of primes). It does **not** contain Conjecture A: over
`Q(ζ_N)` the square-root term remains, while A asserts `|Z₀| ≤ N^{c}·max|𝓕|` with no square-root term. It does not contain the strong clause:
applied at the deployed length it is vacuous (`C(n, t)^{1/2} ≈ 2^{2^{19}}` at `n = 2^{20}`), so the reduction to the horizon is Statement S,
separately. The constant must be absolute and small: at the instance cell `(256, 126)` the slack between `C(N, t)^{1/2}` and the allowance is
1.04 bits, so `K ≤ 2` (a factor `N^{c}` fits only for `c ≤ 0.13`). With S and AB, `δ*` at the instance is set by the largest torsion-coset
family at the horizon, i.e. by the attack exponents of Statement 5.

**`[X]` (2026-10-21, lane L, `…/c8845839-…/scratchpad/lanes/L/DRAFT_A_counterexamples.md`) on (M2) and on A_spor′.** *(M2) is false `[P]`:* at
`N = 32`, in the window `e₇ = 0`, the 3-dimensional torsion coset `T = R ∪ Q·y` (`Π yᵢ = 1`, `Q = {6, 9, 10, 11}`, `R` with `e₄ = e₅ = e₆ = 0`) is affinely
inseparable but not a mirror configuration — its characters form a weight-4 charge whose barycentre is the centre (verified in
`Z[ζ₃₂][y^{±1}]`; 43 orbits per window). A charge lemma explains it: a gap of length `w − 1` in `e(R)` gives such a coset. Replacement
**(M2′) `[C]`:** inseparable ⟹ barycentric charge, mirror pairs being `w = 2`; so "pair or coset type" must read "pair, coset or barycentric-charge
type". *A_spor′ is false `[M]`:* sporadic zeros number `S(16) = 0`, 25 088 (set, window) incidences at `N = 32`, `≈ 1.2·10^7` (±40 %) in one window at
`N = 64` — `S(N) ≈ 2^{0.36N}`, exponential, though below the largest family's `2^{0.455N}`. Consequences: Conjecture A's first clause survives in its
inequality form (`|Z₀| ≤ N^{c}·max|𝓕|`); **the reduction of the strong clause to A_pos + A_spor′ fails** and needs another route; Conjecture AB survives
because the sporadic exponent is below the square-root scale (`2^{0.36N}` against `C(N, t)^{1/2} ≈ 2^{0.5N}`), and in AB_θ sporadic zeros have saving
`θ ≈ 0.64 > 1/4` at the horizon. Also `[P]`: windows with `j + j′` even are `(1 − ζ)`-adic units at rate ½ and never vanish.

## 3½. The power-saving form: the knife-edge is avoidable `[D]` (formula), `[C]` (conjecture)

Peer review objected that AB needs `K ≤ 2` at 1.04 bits of slack. That slack belongs to margin 2 only, and margin-2 cells are attacked
anyway. Measure every family of bad error sets by its **saving per window condition**: a family at margin `a` (`a − 1` conditions) with
`C(N, t)·|F|^{−θ(a−1)}` members has saving `θ`; random error sets have `θ = 1`. Safety at radius `δ` at the deployed length `n` needs
`C(n, δn)·|F|^{−θ(A−1)} ≤ 2^{b−λ}` with `A = (1 − ρ − δ)n`, i.e. as `n → ∞`

> **`θ*(δ) = H(δ) / ((1 − ρ − δ)·b)`** (`H` the binary entropy) — the per-condition saving any non-structured family must have.

A structured family with attack exponent `c` (Statement 5) has `θ = 1/c` (up to `H ≈ 1`): the pairing family `0.32`, Klein `0.29`, the even family
`0.25`. So structure and randomness sit on one scale, and **`δ* = 1 − ρ − H(δ*)/(θ_min·b)`** with `θ_min` the smallest saving of any family.

> **Conjecture AB_θ.** For every field `F ⊇ μ_N`, every level and every pencil, the bad error sets off the torsion-coset families number
> at most `C(N, t)·|F|^{−θ(a−1)}·N^{O(1)}` for a fixed `θ > 0`.

With S, AB_θ gives safety at every `δ` with `θ*(δ) < θ`. At the instance (`b = 254.857`): `θ = 1/4` reaches `δ ≈ 0.4843` — the whole structured
frontier; `θ = 0.1` gives `δ ≈ 0.461`; `θ = 0.05` gives `δ ≈ 0.423`, against the proved `≈ 0.31`. The random model has `θ = 1`, so `θ = 1/4` has a factor
4 of slack in the exponent: what is needed is a **power saving per condition** at one field, the shape of BGK-type theorems, not
square-root cancellation with constant 2. (Field-free iterated rigidity saves at most `≈ 2^{0.13N}` in total, `θ → 0` — the no-go again.)

**Small-field laboratory (2026-10-21, `[T]`; lane F, `…/c8845839-…/scratchpad/lanes/F/DRAFT_lab.md`).** At the horizon `N = 32`, rate ½, margins
2–5, primes `p ≡ 1 (mod 64)` at `2^{30}` and `2^{24}`: **AB holds with empirical `K ≤ 0.0017`.** On the structured lines (two-term `M = 1, 2`, the level-2
line, the coordinate lines) every bad set at margins 3–5 lies on a local torsion coset; the only off-family sets are 37 characteristic-0 sporadic
zeros of the level-2 line at `(32, 2)`, plus, at `p ≈ 2^{24}`, two rotation orbits of 32 accidents (random expectation `C/p ≈ 28`); 30 random lines
gave 8 bad sets, all at margin 2 (expected 13.2). AB_θ: no off-family sets at `a ≥ 3`, so measured lower bounds `θ ≥ 0.47, 0.31` (`p ≈ 2^{30}`),
`≥ 0.59, 0.39, 0.28` (`p ≈ 2^{24}`); no counterexample. Measured exponents `c = 2.81, 2.37, 2.20, 2.31` against the parametric `3.17, 3.48, 3.17, 3.96`
(polynomial prefactors dominate at `N = 32`). **Three corrections to AB_θ:** (i) it needs an additive polynomial floor — a pencil built by
Gaussian elimination forces `⌊14/(a − 1)⌋ = 3` bad sets at `(32, 5)` and would read `θ = 0.21` (the dimension count `≈ 2(n − k)/a` of a single
line): read the bound as `C(N, t)|F|^{−θ(a−1)}N^{O(1)} + N^{O(1)}`; (ii) families must be counted in distinct *values* for `Λ_mca`, not in divisors
(the weight-one pencil has `C(N − 1, t − 1)` divisors and one value), and the family list must include padding and families that exist only
modulo `𝔭` (6 sets on `RC₂` cosets at `p ≈ 2^{24}`); (iii) the families' own savings at `N = 32` are `0.16–0.21`, so AB_θ is exactly as strong as its
definition of "family". *Peer idea:* the square-root term is the `L²` (far-pair) term — by the one-point lemma the window prefix is affine in an
added point, so after removing the constant core lines there are no distance-1 collisions, and collisions at distance `m < a` need a
rank-deficient core Hankel window: an induction on the margin, with the far-pair energy as the one open piece.

**Generalizations of the fold-step results (2026-10-21).** *(1) Block-circulant catalecticant, every line `[P]` (index bookkeeping; verification by
lane K):* write the syndrome as interleaved polyphase components `s^{(0)}, …, s^{(M−1)}` and `σ_T = Σ_r z^rA_r(z^M)`; a window row of residue `ρ` reads
`Σ_r Cat(F^{(ρ+r)})·A_r`, so **`T` is bad ⟺ one `γ` makes the block-circulant catalecticant `𝒞_M(F_γ) = [Cat(F_γ^{(ρ+r mod M)})]_{ρ,r}` annihilate
`(A_0, …, A_{M−1})`**; pull-back lines have only `s^{(0)} ≠ 0` (each row reads one component: §204), cofactor lines give block shifts. This suggests the
**polyphase-support form of Statement S `[C]`:** a line whose syndrome has at least two nonzero polyphase components at every level `M` has few bad
challenges; pull-backs (support 1) are the only exponential sources. *(2) Syndrome-gap principle, every line `[P]`:* a row reads only `σ_0, σ_t` iff the
syndrome vanishes on the `t − 1` positions between; two such rows closer than `t` make every row between them vacuous; so charges occur only at
syndrome gaps of length `≥ t − 1`, at most one per gap — the general form of §205. *(3) Descent, any number field `[P]`:* `β = u·γ` with `u` an
`S`-unit and `𝔭 ∉ S` gives `β ∈ 𝔭 ⟺ γ ∈ 𝔭`. *(4) Elimination, any family `[P]`:* on a `d`-dimensional family at margin `a ≥ d + 2` with no common zero, the
arithmetic Nullstellensatz (Krick–Pardo–Sombra) bounds `log|m|` in the degrees, heights and `d`, so the exceptional primes in the octave number
`≤ log|m|/b` explicitly — for every such family, not only torsion cosets. *(5) Equivariant codes `[D]`:* for a code invariant under a group `G` of the
evaluation points and `H ≤ G`, the `H`-isotypic decomposition of the locator data replaces the polyphase decomposition; the polyphase lemma, the
syndrome-gap principle and fold invariance hold for such codes, with the `H`-invariant subcode as the pull-back case.

**Block-circulant catalecticant: verified, and the polyphase-support conjecture refuted (2026-10-21; lane K, `…/lanes/K/DRAFT_block_catalecticant.md`,
k17–k18).** *`[P]` with one correction:* block `(ρ, r)` reads `s^{((ρ+r) mod M)}` with its Hankel index shifted by one when `ρ + r ≥ M`; in the engine's
convention pull-backs sit on residue `M − 1`; checked on 30 symbolic rows, 398 exact rows (`N = 16, 32`; `M = 2, 4`) and all 497 two-term bad sets.
**`[X]` the polyphase-support form of Statement S:** the two-term attack line has syndromes on at least two residues at every level, yet 449 bad
challenges at `(16, 2)` and `1.5·10^7` bad sets at `(32, 2)` — its two words are each a monomial times a pull-back, on different residues.
**Per-word form `[C]`:** a pencil with exponentially many bad challenges has a basis of words each of which is, up to a monomial cofactor (and a
Hamming perturbation), a pull-back at a common level `M` — the residues may differ between the two words. Evidence (sparse lines only): a pencil
containing a word on two residues has 0 bad sets at `N = 16` (all 256 sparse lines) and 22 or 15 at `N = 32`, against 63 challenges and 11 440 sets for
pull-backs.

**Sparse pencils in characteristic 0 (2026-10-21; lane K, `…/lanes/K/DRAFT_S_sparse.md`, k19–k20).** **`[X]` (S_sparse) as first worded**, three ways:
(1) it counted bad *sets* — coset unions can make the `u`-window vanish, giving exponentially many sets with the single challenge `γ = 0`, so the count must
be of distinct challenges; (2) the "iff" fails — monomial × pull-back needs `M | t` and alignment (the coordinate line at odd `t` has no bad sets);
(3) full syndrome support is the wrong notion, **window-visible support** is the right one: `u = δ₅ + δ₆`, `w = δ₉`, `a = 2` is a pull-back at no level, yet
position 6 is invisible on `μ₄`-coset unions, so every such union is bad with `γ = −v₄/v₈` (6/6 at `N = 16`, 56/56 at `N = 32`, distinct challenges
5 → 24), while a misaligned `w` gives none. *Proved `[P]` ⟨0⟩:* the exact classification of bad coset unions, the record-row charge family, and an
orbit lemma for the remaining sets. **(S_sparse″) `[C]`:** a sparse pencil has exponentially many *distinct* bad challenges only through aligned
window-visible coset families or a charge; otherwise `2^{o(N)}` (not `N^{O(1)}`, given the super-polynomial unit counts of §182). The per-word
Statement S is to be read the same way: window-visible support, distinct challenges. *Open:* one odd-gap pencil at `t = N/2` grows from 40 to 565
distinct nonzero challenges between `N = 16` and `32`, not yet attributed to a mechanism.

**Odd-gap pencil attributed; visible support for dense pencils (2026-10-21; lane K, `…/lanes/K/DRAFT_visible_support.md`, k21–k22).** No
counterexample to (S_sparse″). *Mechanism:* in 1168 of the 2773 bad sets at `N = 32` (140 of 192 at `N = 16`) `T` is a transversal of a fixed-point-free
reflection `x ↦ κ/x`, so `T^c = κ/T`; then `v_n = v₀κ^{−n}h_n(T)` `[P]` (400 checks), and badness becomes `κ·s_{(3,2)}(T) + s_{(3,3)}(T) = 0`, of degrees 5 and 6;
on the `2^{N/2}`-point sign cube of transversals its solutions are isolated (subcube dimension `≤ 1`): 19 per `κ` at `N = 16`, 82 at `N = 32` `[T]`; at `N = 64`
none in 640 000 random transversals (fraction `≤ 4.7·10^{−6}`), consistent with `≈ N²` per `κ`. The remaining 1605 bad sets at `N = 32` (challenge 0,
complement-bad) are not attributed further. *Visible support `[P]`:* on `μ_M`-coset unions the block catalecticant reduces to the residues
`ρ < min(a, M)`, giving the visible support `V_M(f)` and a stacked quotient pencil at level `N/M`. **Per-word Statement S `[C]`, parametric in `(N, a, M)`:**
exponentially many distinct challenges arise only through (A) one common visible residue, recursively down the tower; (B) charges; (C) reflection
subcubes; (D) bulk-plus-defect families; generic dense pencils give `2^{o(N)}`.

## 3¾. The conditional form (continuation approach) `[D]`

Assume the open input — the per-word Statement S and the single-field power saving AB_θ with `θ` above the savings of the structured
families — the way one assumes GRH. The problem then becomes a characteristic-0 extremal problem.

*1. The threshold as a formula.* With every non-structured family saving at least `θ` per condition, the count at each cell is the largest
structured family up to polynomial factors, so
> `δ*(ρ, b, λ) = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b / b)`, `c*(ρ) = sup_a c(a, ρ)`, `c(a, ρ) = 2a·h(a, ρ)`,

with `h(a, ρ)` the growth constant (per point of the domain) of the largest family of distinct challenges at margin `a`. The field enters only through
`b` and `λ`.

*2. A finite variational problem for `c*(ρ)`.* Only the four sources of the per-word S contribute, each with a generating function: (A) visible coset
families — `q`-binomials at roots of unity (cyclic sieving), recursively down the fold tower; (B) charges — one root-of-unity congruence, a polynomial
factor that changes no exponent; (C) reflection subcubes — sign-cube counts of palindromic configurations; (D) bulk-plus-defect — Littlewood's
factorisation, reducing to lower levels. Each gives `h(a, ρ) = ¼·log₂ min_Y P_a(Y)/Y^{2(1−ρ)}` by a saddle point, so `c*(ρ)` is the supremum of explicit
expressions over the margin and the combinations of sources; the known values lie in `[2.8, 4]`.

*3. What remains under the assumption.* (i) The supremum over `a`: the support lemma suggests the polyphase mechanisms cap at small margins and
the coset mechanisms keep `c ≤ 2` per level, so the supremum should be attained at small `a` — to be proved. (ii) Distinct values versus sets: the
families' characteristic-0 value multiplicities must be controlled (as cyclotomic-unit independence does for the even family). (iii) Polynomial
prefactors, which decide the rounding to the `1/N` grid, not the exponent.

*4. The continuation.* The formula of item 1 is proved for a random field: at all but an explicit fraction of the admissible primes, by the averaged
theorems (Statement 5, the second moment over primes). The conjecture's role is to extend it from almost every field to every field; the
quantity it extends is the computable function of `(ρ, b, λ)` given by the extremal problem of item 2.

*5. The source list after round note §213, §215 and §216 (2026-10-21) `[P]`/`[D]`.*
- *(D) and (E) are not separate sources `[P]`.* By Forney's modified syndromes (§216) a defect is an erasure. A set made of a coset bulk plus a
  defect of fraction `ε` is bad exactly when the bulk is a bad coset union, with the same challenge, of an ordinary pencil of rate
  `ρ + ε`. So `h_E ≤ H(ε) + sup_{ρ′∈[ρ, ρ+ε]} h_A(a, ρ′)`, and for a sublinear defect (D) and (E) are absorbed into (A).
- *What `c*(ρ)` ranges over:*
  - (A), the coset families, recursively; §189's variational formula gives their exponents, e.g. `c(1..8) = 2.00, 3.17, 3.48, 3.17,
    3.96, 3.48, 2.77, 3.17` at `ρ = ½`;
  - (B), charges, which contribute a polynomial factor;
  - (C), reflection subcubes;
  - **the large-defect layer**: bad sets whose defect is a positive fraction, including the coset-free sets.
- *The large-defect layer is exactly where Conjecture A's sporadic clause lives.* Its per-condition saving in characteristic 0 is AB_θ at
  the place ⟨0⟩ (measured `θ ≈ 0.64` at margin 2, `2^{0.36N}`).
- *Trivial bound.* At rate ½ the coset-free part has at most `≈ 2^{N/2}` members, so `c ≤ a` there. That is below `c*(½) ≈ 3.96` for
  `a ≤ 3`, so only margins `a ≥ 4` need a real bound. For `ρ < ½` every error set contains an antipodal pair, so the coset-free part is
  empty, and the whole layer consists of sets with a positive-fraction defect over a nonempty bulk.
- *Positive-dimensional structure (§213) `[P]`.* Every bad coset of every pencil has tropically rank-one window degrees, and each lost top
  degree is a tie or a charge. On product families each tie is silent or active, and distinct challenges move only along active ties.
  Assembling this into "every positive-dimensional coset is of type (A)–(C)" (A_pos with (M2′)) is open.

**A fifth source; the four-source per-word S refuted (2026-10-21; lane L, `…/lanes/L/DRAFT_S_s_sparse.md`).** *Extends to every `s` `[P]`:* (A) the
visible reduction, (B) charges, (C) the reflection transforms and (D) in its collapse range carry over to `s`-sparse pencils for every `s` (their proofs
never use `s`); collapse-range zeros lie on positive-dimensional cosets. **`[X]` the four-source form of the per-word Statement S:** a fifth source
**(E) — defect extensions of an (A)-family outside the collapse range** — exists already at `s = 1`: a bulk `A·μ_M` plus a small defect `S` where the window is
a coincidence of two or more terms between bulk and defect functions; its zeros are isolated. Instance: the one-hot pencil `u = δ_{t/2}`, `w = δ_{t+1}` at
rate ½ is bad ⟺ `e_{t/2}(T) = 0`, with `γ = −e_{t/2+1}(T)`; at `N = 32` (exhaustive) 10 496 isolated bad sets and 1 280 distinct challenges, at `N = 64` (one
sampled shape) `≈ 7·10^5` distinct challenges `[M]`, i.e. `≈ 2^{0.30N}`. (S_sparse″), which fixes positions relative to the window ends, is not refuted.
Conway–Jones / Lam–Leung apply only to unit relations, i.e. to (B) and collapse-range (D). *Effect on the conditional form (§3¾ of the apolar note):*
none at present — (E) is a margin-2 family with exponent `c = 2·2·0.30 ≈ 1.2`, below the coset families' `≈ 3.2`; `c*(ρ)` must range over five sources.
*Open:* a tie lemma for `s`-term windows, and an exponent bound for (E). *(2026-10-21)* The tie lemma in its local form is round note §213 (`o026vx`): tropical rank one and tie-or-charge at every weight for every pencil, and the silent/active splitting on product families; the global assembly to (A)–(D) and the exponent bound for (E) remain. *(2026-10-21, later)* The exponent bound for (E) is round note §215 (`o026vy`): a defect extension descends, with its challenge, to a bad set of a stacked pencil one level down, so `h_E ≤ H(ε) + ½·h` and (E) never sets the growth exponent; `c*(ρ)` ranges over (A)–(D), the reflection families and the coset-free layer, over the fold-closed class of stacked pencils. *(Sharper, round note §216, `o026wa`.)* By Forney's modified syndromes a defect is an erasure: (D) and (E) are source (A) of ordinary pencils at the rate raised by the defect, `h_E ≤ H(ε) + sup h_A`, so no stacked class is needed.

## 4. What is proved, in this language

| piece | statement | status |
|---|---|---|
| translation | bad challenges ⟺ Waring decompositions on `D` (Sylvester) ⟺ divisors of `P_D` on the catalecticant locus | `[P]` classical; **Lean** `Proxigap/ApolarWindow.lean` (`agreesOn_iff_syndrome`, `exists_badAt_iff`, `badAt_unique`, `hankel_key`, `grs_key_equation`), `Proxigap/RSParity.lean` (`rsCode_eq_grsCode`) |
| rigidity | the locus meets each line `{(z − x)σ_{T₀}}` in `≤ 2` points or contains it; every linear code with `d(C) ≥ t+3` | `[P]` (§183(a)); **Lean** `one_point`, `one_point_dichotomy`, `padding` |
| pull-back / coset divisors | divisors in `F[z^M]` on the locus ⟺ the quotient problem; Littlewood's `M`-quotient theorem for their Schur values | `[P]`; **Lean** `Proxigap/SubgroupLocator.lean` (`σ_T = expand_M σ_{T^M}`, `e_j(T) = 0` unless `M ∣ j`) |
| positive-dimensional families | torsion cosets in the locus must tie coordinates (initial-form theorem); closed criteria for antipodal and coset cosets | `[P]` (§179); (M2) open |
| strong clause at density one | a pencil whose locus contains every coset-union divisor is a pull-back pencil (slice lemma + rank-≤1 subspaces) | `[P]`; Statement S open |
| attack | families of size `≥ 2^{b−λ}` give `δ* ≤ 1 − ρ − a/N*`; transfer of values to all primes outside an explicit set; certificates at named primes | `[P]` (§176, §180, `(256, 2)` at `r`) |
| reduction, averaged | for a fixed pencil over `Z[ζ_N]`, excess divisors are within the bound at all but an explicit fraction of primes; second moment: near pairs and orbits | `[P]` (Statement 5(iii), `M.mass_theorem_horizon_average`; §183) |
| reduction, second moment | diagonal, pairs at bounded Johnson distance (`d`-point rigidity), orbit pairs; Chebyshev leaves `≤ 2^{18.9}` bad primes in the octave given the far-pair input | `[P]` (§183) |
| gcd structure | equivariance and mirror law; core–quotient factorisation `D = ε·s_core(S)·Π s_{λ^{(r)}}(A^M)` of near-periodic sets (Littlewood's skew theorem) | `[P]` (§190) |
| descent of accidents | on factorized families an accident at `𝔭_p` is an accident of a quotient minor one level down | `[P]` (strategy note) |
| list decomposition | `Λ_mca ≤ Σ_s ⌊(t+s)/s⌋·Λ_list(N, a − s) + max|Γ_sep|` for every MDS code; pairing family separated, Klein family collinear | `[P]` (§192) |
| fold step, pair-rich | at most `2a` half fibres: the same challenge is bad one level down | `[P]` (strategy note, fold tower) |
| fold step, singles-rich | both polyphase components in one downstairs ruling; Pell equation `A_H² − yB_H² = σ_H` in the contracted apolar space | `[D]` (verification running) |
| characteristic-0 structure | (M2) false, replaced by (M2′) barycentric charges; sporadic zeros `≈ 2^{0.36N}` (A_spor′ false); A's first clause survives in inequality form | `[P]`/`[M]` (§198) |
| evidence for AB / AB_θ | `N = 32`: `K ≤ 0.0017`, `θ ≥ 0.28` at margins `≥ 3`; sweep Poisson in orbit units; G4′ and far-pair energy at chance | `[T]`/`[M]` |
| reduction, one field | AB at a named field | `[C]` — the open core, with S |

Classical theorems of the same shape: Evertse–Schlickewei–Schmidt — for `z ∈ μ_{2N} ∖ μ_N` the values `σ_T(z)` are `{(1 − ζ_{2N})}`-units
and the window entries are fixed linear combinations of them, so a minor is a linear relation among the products `σ_T(z)σ_T(z′)`; solutions
of a unit equation are degenerate (a vanishing subsum, i.e. structure) or among at most `exp((6m)^{3m}·N/2)` non-degenerate ones, uniformly in
the coefficients — the shape of A, with numbers far too large to count with. Laurent (torsion cosets); the Ekedahl–Bhargava geometric
sieve and the Corvaja–Zannier–Levin gcd theorems (the shape of the reduction).

## 5. The prize instance

`ρ = ½`, `n = 2^{20}`, `F = F_r` (BLS12-381), `b = 254.857`, `λ = 128`, horizon `N = 256`, `t = 126`, `C(256, 126) ≈ 2^{251.6}`:
`C(N, t)^{1/2} ≈ 2^{125.8}` against the allowance `2^{126.86}`. Proved: `0.2929 ≤ δ* < 0.4922`. `[C]` until its certificate at `r` is complete:
`δ* < 0.4902` from the margin-5 unit-valued family at `N = 512`. **The prize is not proved.**
