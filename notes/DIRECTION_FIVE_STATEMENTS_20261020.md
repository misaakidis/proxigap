# The proof chain in five statements, parametric (2026-10-20) — statement of record

Standard terminology only in the body (prize paper ABF26, coding theory, algebraic geometry, algebraic number theory); the glossary
§8 maps every retired repository term to its standard replacement. Tags as in `AGENTS.md`: `[P]` proved, `[T]` computed exactly,
`[M]` measured, `[C]` conjecture, `[D]` derived reading, `[X]` retracted. Place tags ⟨any⟩ any field, ⟨0⟩ characteristic zero,
⟨`p ∉ E`⟩ all admissible primes outside an explicit exceptional set, ⟨instance⟩ the prize parameters (§7 only). **The prize is not proved.**

> **History (one paragraph; the per-revision log of the day is in the git history of this file).** Written 2026-10-20 as five statements;
> made parametric the same evening (body in the code class, rate `ρ`, subgroup domain `N`, agreement margin `a`, field size `b`, target
> `ε* = 2^{−λ}`; instance values only in §7); corrected twice by the reviewer lane (the single true minor is the margin-2 entry, margin 3 is a
> `2 × 3` window; attacks pull back, upper bounds do not; the count recursion of the one-point step is vacuous, rigidity is what it
> proves; all tags audited) and once by the peer session f8 (Statement 4 recentred on one statement over spaces of quadrics and split
> into a positive-dimensional and a sporadic part; the `(256, 3)` attack is a characteristic-zero set count whose distinctness modulo
> the prime above `r` is a birthday heuristic; the one-point step proved coordinate-free for every MDS code). Terminology pass at the
> user's instruction: custom words removed from the body.

---

## 0. Parameters, quantities, regimes, names

**Parameters.** A code class — from Statement 1 any `F`-linear code `C ⊆ F^n`; from Statement 3 any **MDS** code with parity-check matrix `H`
(`(n − k) × n`, any `n − k` columns independent), and then the Reed–Solomon code `RS[F, μ_N, k]` on the **subgroup domain** `μ_N ⊂ F^×` of
`N`-th roots of unity (`N` a power of two; a smooth evaluation domain, ABF26 Def. 2.12), whose parity-check columns are the points of the
**rational normal curve** `ν(x) = (1, x, …, x^{n−k−1})` at `x ∈ μ_N`. The rate `ρ = k/N`; the agreement `t = ⌈(1 − δ)N⌉` and the **agreement
margin** `a = t − k ≥ 1`, so that the radius is `δ = 1 − ρ − a/N`; the field `F` with `b = log₂|F|`, assumed to contain `μ_N`; the target error
`ε* = 2^{−λ}`, so that the **allowance** is `ε*|F| = 2^{b−λ}`; the interleaving `m`. The dihedral group of `μ_N` is `Dih_N`.

**Canonical target.** `λ = b/2`, i.e. `ε* = |F|^{−1/2}`, allowance `√|F|`: the square-root scale on every side (birthday scale for collisions
of challenge values, the Weil scale, the conjectured `√|X|` for excess zeros with `|X| ≈ |F|` at `N = 256`, and the paper's own `2^{−128}`
against `|F| < 2^{256}`). `λ` is kept in the formulas; the parametric prize is the function `δ*(ρ, b)` at `λ = b/2`.

**Regimes in the length.** For a fixed line every count of agreement sets is `≤ 2^n`, so if `b − λ ≥ n` the allowance exceeds every count and
`δ* = 1 − ρ − 1/n` trivially. The problem is non-trivial only for **`n ≫ b`**; there every attack is made on a subgroup domain of size
`N* ≈ (b − λ)/h` far smaller than `n` (Statement 5), and whether the threshold itself is decided there is the strong form of Conjecture A.

**Quantities** (ABF26 Def. 4.3 and Def. 2.8), both counts:

* `Λ_mca(N, a; ρ, F) := max_{u,w ∈ F^N} #{γ ∈ F : ∃ S ⊆ μ_N, |S| ≥ k + a, u + γw agrees with a codeword on S, (u, w) agrees with no pair
  of codewords on S}` — the maximal number of **bad challenges** of a line; `ε_mca(δ) = Λ_mca/|F|` exactly.
* `Λ_list(N, a; ρ, F, m) := max_f |{c ∈ C^{≡m} : c agrees with f on ≥ k + a positions}|` — the maximal list size of the `m`-interleaved code.

**The challenges, per code** (ABF26 p. 5; Lean: `Proxigap.Domain.IsMCADeltaStar`, `IsDeltaStar`, `Proxigap.PerCodeChallenge`):
`δ*_mca(C, ε*) := max{δ : Λ_mca ≤ 2^{b−λ}}`, `δ*_list(C, ε*, m) := max{δ : Λ_list ≤ 2^{b−λ}}`, maxima over the `1/N`-grid (Remark 4.2).
The paper's vocabulary: *lower bounds / attacks* (§6.3) and *upper bounds* (§3.1, §4.2); a challenge is *bad* (Def. 4.3).

**Two regimes.** (I) `μ_N ⊂ F` with `F` a prime field, or any field in which the domain generates a large multiplicative subgroup — this
chain. (II) An extension field `F ⊃ B` with the domain inside the base field `B` — the regime of CS25's attack and of the paper's concrete
instance; outside this chain. Everything below is regime (I).

**Short names** (LaTeX macros): `\thmCount` (1), `\lemPullback` (2), `\lemSecant` (3), `\lemOnePoint` (3½), `\conjStructure` (A, parts
`A_pos`, `A_spor`), `\conjReduction` (B), `\conjMult` (B′), `\conjCoprime` (B″), `\conjGeneric` (G); lemmas `\lemSubgroup`, `\lemMirror`,
`\lemTwoPos`, `\lemReach`, `\lemSlice`, `\lemFlanders` (spaces of matrices of rank `≤ 1`: Schur; Flanders; Atkinson–Lloyd), `\lemRowId` (A2), `\lemGapBase` (Lam–Leung); sets `\Eatt`, `\Elin`,
`\Eentry{N}{a}`; quantities `\Lmca`, `\Llist`, `\allow`.

---

## 1. The five statements

### Statement 1 — `\thmCount`: the MCA error is a count `[P, Lean]` ⟨any `F`-linear code, any `m`, any `ε*`⟩

`ε_mca(C, δ) = max_ℓ #bad(ℓ)/|F|`, no union bound, no square-root loss; on a line the bad challenges are distinct values, at most one per
agreement set (`M.bridge_census_is_error`, `TerminalLean.MCA.mcaBadCount_le_ncard_witness`). Monotone in `δ`: bad at margin `a` ⇒ bad at
every margin `≤ a` (`M.one_rung`); so each bad `γ` has a **maximal margin** `a_max(γ)` and `Λ_mca(N, a) = #{γ : a_max(γ) ≥ a}` — a column of
the count table is the tail distribution of one integer-valued function on the bad set of the worst line. Interleaving leaves `ε_mca`
unchanged (Jo26, Thm 4.7). For the list: with `L₀ := ⌊2^{b−λ}⌋ + 1`, a uniformly random projection `F^m → F` identifies two distinct
interleaved codewords with probability `≤ 1/|F|`, so if `C(L₀, 2) < |F|` — **`b < 2λ + 1`** up to rounding — then
`Λ_list(C^{≡m}) ≤ 2^{b−λ} ⟺ Λ_list(C) ≤ 2^{b−λ}` for every `m` (O026 §174(a)). Outside that range the interleaved list is a separate question
(ABF26 Lemma 2.10).

### Statement 2 — `\lemPullback`: attacks are monotone in the evaluation domain `[P]` ⟨any field with `μ_n ⊂ F`, any rate⟩

Let `n = P·n′`, `k = P·k′`, `π: μ_n → μ_{n′}`, `x ↦ x^P`, `C = RS[F, μ_n, k]`, `C′ = RS[F, μ_{n′}, k′]`. For a line `(U, W)` on `μ_{n′}`, its
pull-back `(U∘π, W∘π)`, and any `S₂ ⊆ μ_{n′}` with `|S₂| ≥ k′`: agreement of `U + γW` with `C′` on `S₂` ⟺ agreement of the pull-back with `C`
on `π^{−1}(S₂)`; likewise joint agreement of the pair (the **polyphase components** of a codeword that agrees with a fibre-constant word on
`P` distinct points of `≥ k′` fibres vanish). Hence (round note §176, harness `o026uk`)

> `Λ_mca(n, Pa; ρ, F) ≥ Λ_mca(n′, a; ρ, F)`, `Λ_list(n, Pa; ρ, F, m) ≥ Λ_list(n′, a; ρ, F, m)`, and the same inequalities for `ε_mca`, `ε_list`
> at equal `δ`; so **`δ*(RS[F, μ_n, ρn]) ≤ δ*(RS[F, μ_{n′}, ρn′])` for every `n′ | n`** `[P]`: the threshold is non-increasing along the
> divisor lattice of the domain. That its value at `n` is *decided* on the subgroup domain where the attack first crosses is the strong form
> of Conjecture A, `[C]`.

*Scope.* Lower bounds only. Upper bounds must be stated for every line on `μ_n`; only lines of the form `c(x)·U(x^M)` descend to subgroup
domains (framework §392.1/§394), each level leaving a stratum open. The reduction of upper bounds to subgroup domains is the strong form of
Conjecture A (the old L1). *List version `[P]`:* for a word `f` on `μ_{n′}` and a codeword `g ∈ C′` with `d(f, g) ≤ δ`, the pull-backs
satisfy `d(f∘π, g∘π) = d(f, g)` (each disagreement is replicated on its fibre of size `P`), `g∘π ∈ C` (degree `< Pk′ = k`), and `g ↦ g∘π` is
injective; the same holds componentwise for `m`-interleaved words. Hence `Λ_list(n, Pa; ρ, F, m) ≥ Λ_list(n′, a; ρ, F, m)` at equal `δ`,
and a list-challenge attack on a subgroup domain is an attack on the full domain at the pulled-back margin.

### Statement 3 — `\lemSecant`: a bad challenge is an incidence of the line with a secant flat `[P]` ⟨any MDS code, any field⟩

Let `H` be a parity-check matrix of an MDS code, with columns `h_x`, and for an error set `T` (`|T| = t = n − k − a`) let `col(H_T)` be the span
of its columns — a **`t`-secant flat** of the column configuration, of dimension exactly `t` since any `n − k` columns are independent. Set
`V_T := F^{n−k}/col(H_T)`, of dimension `a` — the **syndrome quotient**. A word `u` agrees with a codeword off `T` iff its syndrome `Hu` lies in
`col(H_T)`, i.e. iff `ū = 0` in `V_T`. Hence, writing `Π = span(Hu, Hw)` for the line's **syndrome plane**,

> `γ` is bad with error set `T` ⟺ `w̄ ≠ 0` and `ū ∈ F·w̄` in `V_T` ⟺ `dim(Π ∩ col(H_T)) = 1` with `Hw ∉ col(H_T)` (rank `[ū w̄] = 0` is correlated
> agreement, excluded by Def. 4.3): **a bad challenge is an incidence of the fixed line `P(Π)` with a `t`-secant flat**, and its value is
> `γ = −ū/w̄`.

For Reed–Solomon on `μ_N` the columns are the points `ν(x)` of the rational normal curve at torsion points, `col(H_T)` is the **torsion secant
flat** at `T`, and its Plücker coordinates — the maximal minors of `H_T`, Vandermonde minors — are the **Schur polynomials** `s_λ(T)` times the
Vandermonde determinant (bialternant formula; dual Jacobi–Trudi gives them as minors in the elementary symmetric polynomials `e_j(T)` of the
error-locator polynomial `σ_T(x) = Π_{τ∈T}(1 − τx)`). For a line whose syndrome plane is spanned by two coordinate vectors (two frequencies —
the pull-back of a line on a subgroup domain) the incidence condition is the vanishing of the `2 × 2` minors in two consecutive rows of the
**syndrome window**, i.e. of fixed Schur polynomials: **margin 2 — one minor** (at `N = 256`, rate ½, on 126-subsets, the pull-back minor is
`D_n = e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}`, framework §389; the "model minor" of §§381–383 is not it); **margin `a` — rank exactly one of a
`2 × a` window, i.e. all `C(a, 2)` minors** (the consecutive ones do not suffice when an interior column vanishes) and the second row nonzero
(framework §392.4 for margin 3). For a general line the conditions are the Plücker-linear combinations `Σ_{i<j} p_{ij}M_{ij}(T) = 0` with
`p_{ij}` the Plücker coordinates of `Π` (fold-clock §10.9). The challenge value is a ratio of two such minors.

Over `F_p` with `μ_N ⊂ F_p` let `𝔭_p = (p, ζ_N − ρ_p)` be the degree-one prime of `Z[ζ_N]` above `p`. For a line defined over `Z[ζ_N]`, `T`
carries a bad challenge over `F_p` iff the incidence holds in `Z[ζ_N]/𝔭_p`, and over every such field iff it holds in `Z[ζ_N]`: **the field
enters only through one prime ideal**; the **characteristic-zero zero set** `Z₀(line)` is field-independent and the **excess zeros** modulo
`𝔭_p` are `Z(line) mod 𝔭_p ∖ Z₀(line)`. (Chebotarev's theorem on roots of unity: `Z₀ = ∅` for prime `N` and coordinate planes; for
`N = 2^k` a column shape admits exact zeros iff it is non-uniform across the cosets of some divisor — Alexeev–Cahill–Mixon 2012, Thm 9
(⇒ for all `N`, ⇐ for prime powers) — and **each entry's column set must be checked**: e.g. `K = {0,1,2,3,5}` at `N = 8`
is uniform over every divisor and has no exact zero; the margin-2 shape at `N = 256`, rate ½, is non-uniform at `d = 2, 4` `[T]`.)

### Statement 3½ — `\lemOnePoint`: adding one error point `[P]` ⟨any field, any linear code with minimum distance `d(C) ≥ t + 3`, any line⟩ (peer session f8, verified)

Adding a point: `col(H_{T₀∪{x}}) = col(H_{T₀}) + ⟨h_x⟩`, so `V_{T₀∪{x}} = V_{T₀}/⟨h̄_x⟩`. Let `M₀ = [ū₀ w̄₀]` be the line's image in `V_{T₀}`.
If `rank M₀ ≤ 1`, every `x` keeps rank `≤ 1`: the core `T₀` is itself bad, or in correlated agreement, at agreement one higher. If
`rank M₀ = 2` with image plane `P ⊂ V_{T₀}`, then `x` extends to a rank-`≤ 1` set iff `h̄_x ∈ P`, i.e. iff `h_x ∈ W := col(H_{T₀}) + P̃`, a
`(t + 1)`-dimensional subspace containing the `t − 1` columns of `T₀`; three further columns in `W` would be `t + 2` dependent columns of `H`, so
if **any `t + 2` columns of `H` are independent — minimum distance `d(C) ≥ t + 3`; for Reed–Solomon `t + 2 ≤ n − k`, i.e. margin `a ≥ 2`** —
`W` holds at most two further columns (sharp: at `a = 1` every `x` extends a rank-2 core, the trivial attack; a planted dependency `h₂ = h₀ + h₁`
or the binary `[7,4,3]` Hamming code give rank-2 cores with three extensions at `d = t + 2`). Therefore

> **a core has at most two extensions to a rank-`≤ 1` set, or all of them, and "all" happens iff the core is bad or correlated one margin
> up** (rigidity: three extensions force the extended quotient to have rank `≤ 1`). Refined by rank of the core's image: rank `0` — no bad
> extension; rank `1` — every extension except at most one (the `x` with `h̄_x ∈ ⟨w̄₀⟩`) is bad, all with the core's own challenge
> (monotonicity, same `γ`); rank `2` — at most two extensions, with distinct challenges. A bad challenge needs rank exactly one with `w̄ ≠ 0`
> (rank one with `w̄ = 0` is the challenge at infinity).

In Vandermonde coordinates this is the computation that every window minor is a quadratic in the added point `x` whose `x²`-coefficient
is the minor one position down and whose `x`-coefficient is the mixed minor (`D(T₀ ∪ {x}) = D + xA + x²B`, with `A = e₂² − e₄`, `B = e₁e₂ − e₃`
for the `N = 256` window, fold-clock §76). The count recursion `|Z₀(a)|_t ≤ 2·#{non-degenerate cores with an extension} + N·|Z₀(a+1)|_{t−1}`
is true and **vacuous as a count** (its first term is `t·|Z₀(a)|_t` in disguise); what the lemma gives is structure, and new distinct challenges at margin `a` come only from rank-2 cores (the degenerate branch
carries the core's own challenge). The extension-graph data (`N = 16` exact in `Z[ζ₁₆]`, `N = 32` at two primes, totals equal to `o026ul`'s):
coordinate and two-monomial lines have no degenerate cores at any `(N, a)` and only single-extension cores; the Klein-four-group line has
83–94 % of its bad sets containing a bad core; never three extensions without degeneracy. So the picture "zeros are cones over
higher-margin bad error sets" is refuted for the pull-back lines — and a degenerate core is **not** the signature of a positive-dimensional
torsion coset: the two-monomial line's zero set is a `(t − 1)`-dimensional coset (the class hypersurface `Πx_i = const`) on which every core
has exactly one extension, because the relation ties each coordinate to all the others. Iterating degeneracy to the bottom row forces `e₁ = … = e_{δ−1} = 0` (Lam–Leung: a union of cosets,
`M.top_gap_forces_coset_union`) together with `e_{δj+r} = e_δ^j e_r`. `[X]` An earlier version concluded "at most a single coset"; that is false:
the geometric coefficients make the locator a **truncated geometric series** `σ_T = Σ_{j≤m}(−e_δ)^jx^{δj} = (1 − (−e_δx^δ)^{m+1})/(1 + e_δx^δ)`, whose
roots are a coset of `μ_{(m+1)δ}` minus a coset of `μ_δ` — e.g. `T = μ_{16} ∖ μ_4` with `σ_T = 1 + x⁴ + x⁸ + x¹²`. The fully degenerate locus is
the **coset-difference family**, of polynomial size; Lam–Leung's theorem is the base case of the depth recursion.

### Statement 4 — `\conjStructure`: the characteristic-zero zero set is a union of torsion cosets of pair or coset type `[C]` ⟨0⟩, parametric in `(N, a, ρ)`

**The one statement.** A window minor is a quadratic form in `e(T)`; a general line at margin `a` is an `(a − 1)`-dimensional space `Q` of
such quadrics with the line's syndromes as coefficients (the Plücker form of Statement 3). Statements 3, 3½, 4 and the strong clause are
then one assertion:

> **for every space `Q` of window quadrics, the `t`-subsets of `μ_N` whose `e`-vectors lie on `Q` number at most `N^{c}·max|𝓕|`, the maximum
> over torsion-coset families `𝓕` contained in `Q`** — equivalently, the incidences of a fixed line with the torsion secant flats of the
> rational normal curve lie on torsion cosets of pair or coset type up to a polynomial factor.

The quantifier over lines is a quantifier over coefficients; `\lemSlice` and `\lemFlanders` are the density-one case; and the statement splits
into **`A_pos`** — every positive-dimensional torsion coset in the incidence variety is of pair or coset type (relations of weight `≤ 2` or
coset type, `O(1)` exceptional coordinates), attackable by the torsion-coset criterion in Newton-polytope form (a vertex of `Newt(D)` that
projects alone cannot cancel; fold-clock §83 for all relation lattices) — and **`A_spor`** — the isolated torsion points number `2^{o(N)}`,
for which no general tool exists (Laurent gives finiteness with no uniformity in `t`; Aliev–Smyth counts are exponential in `t`) and which
only an exhaustive count can refute (the six seven-point sets of fold-clock §82.3 at `N = 16` are the known instances).

**Orbit families.** Fix `H ≤ Dih_N`; its orbits on `μ_N` fall into finitely many types. An **orbit family** `𝓕(H; patterns; class)` consists of
the error sets whose intersection with every `H`-orbit is one of a prescribed list of subsets (per orbit type, up to the stabiliser) and whose
**class** `e_t(T) = ±ζ^{ΣT}` satisfies one fixed linear congruence. Its size is a coefficient of the **orbit generating function**
`Π_O P_{type(O)}(y, χ)` extracted at the character `χ` of the class group, hence `≈ β^{N/|H|}` up to `poly(N)`; the size `|T| = N − k − a`
selects the `y`-degree, which is how `ρ` enters. Instances: the antipodal-pair family (`H = {±1}`, intersections `∅` or the whole pair with a
sign, class congruence mod `N/2`, O026 §157(b)) and the Klein-four-group family (`H ≅ (Z/2)²`, intersections `∅` / reflection pair /
antipodal pair / full orbit, class the signed-offset sum mod `N`; generating function `(1 + 3y + y²)^{N/4−1}` at rate ½ ⟦owed: general `ρ`⟧).

> **Conjecture A, refutable form.** There are constants `c(a, ρ)` (expected `≤ a`) such that for every `N = 2^k` and every line over `Q(ζ_N)`,
> `|Z₀(line)| ≤ N^{c(a,ρ)}·max|𝓕|`, the maximum over orbit families inside `Z₀` of some line of the form `c(x)·U(x^M)`; and (strong form)
> every line with `|Z₀(line)| ≥ N^{−c(a,ρ)}·Λ_mca(N, a; ρ, Q(ζ_N))` is, up to a cofactor of degree `< M`, the pull-back of a line on a subgroup
> domain whose zero set is a union of orbit families. A refutation is one line at one `N` violating the inequality.

*The two generators of `Dih_N` as mechanisms.* **`\lemSubgroup` `[P]`:** if `T` is a union of cosets of `μ_M` then `σ_T(x) = Π_c(1 − c^Mx^M) ∈ F[x^M]`,
so `e_j(T) = 0` unless `M | j` and `e_{Mm}(T) = e_m(T^M)`, the elementary symmetric polynomials of the quotient set on `μ_{N/M}`. For a window of
width `a ≤ M` with rows at positions `p` and `p + δ`: if `δ ≢ 0 (mod M)` the rows have disjoint supports and coset unions yield at most the
single challenge `γ = 0`; if `δ ≡ 0 (mod M)` and the window contains a multiple of `M`, each row has one nonzero entry, in the same column, so
**every coset union whose second-row entry `e_m(T^M)` is nonzero carries a bad challenge**, with value a ratio of two `e_m(T^M)` (coset
unions of size `t` exist only if `M | t`; at rate ½, `M | N/2` then forces `M | a`, i.e. `a = M` for `a ≤ M`) — the problem
transported to the quotient domain; for `a > M` the condition is the quotient problem at margin `⌈a/M⌉` (framework §392.3). This is a
consequence of `M.carrier_line_ratio_characterisation`, and the same dichotomy as `M.rank_one_forces_carrier_times_envelope` under a
stronger density hypothesis; its count
`C(N/M, t/M)` is the coset-union stratum of every line over every field; and the polyphase decomposition and the pull-back lemma are one
recursion seen from its two ends (the `μ₂`-invariant stratum of the pull-back is the polyphase step). **`\lemMirror` `[P]`:** if `T = κ/T`
(κ ∈ μ_N) then `e_{t−j}(T) = e_t(T)·κ^{−j}·e_j(T)`, a palindromic `e`-sequence up to a geometric factor; it does not by itself make a general
window rank-one, but it kills one polyphase row of a line that evaluates the polyphase components at a fixed point (round note §177.1), which
is why reflection families are line-specific while coset families are universal `[D]`. With one class congruence these are, so far, the only
sources of exponential families; Conjecture A says they are the only ones.

*`\lemTwoPos` `[X]`, replaced by the support lemma; `\lemReach` `[D]`.* **Retraction.** The two-position lemma ("for any word `w` at most two
window positions depend on `T` only through the end coefficients") is false as stated: its proof required `j − c ∈ {0, 1, t−1, t}` for *every*
support point `c` of the syndrome, but a term whose index falls outside `[0, t]` is simply absent, so a syndrome supported at both ends of the
range gives `R(w;T) = (e_{t−1}, e_t, 0, …, 0, e_0, e_1)` — four end-only positions and `a − 4` identically-zero ones (`[T]` at `N = 32`, `a = 3..6`);
identically-zero positions are vacuous constraints and must be counted, and `e_1 = 0` is a genuine equation, not a congruence. **Support lemma
`[P]`, line-specific:** on the line that evaluates the polyphase components at a point, with `w` of two-end syndrome support, the second row is
`R(w) = (e_{t−1}, e_t, 0^{a−4}, e_0, e_1)`; a reflection or evenness kills one parity class of the first row; rank one therefore forces the first row
to vanish on the `a − 4` interior zero positions, which is possible identically on an exponential family only if those positions miss the
surviving parity class — **`a ≤ 5`** — and for `a ≥ 6` the line has **no** bad challenge (`(0, 0)` at `(32, 6)`, `(32, 7)` `[T]`). On this line the
lists of allowed intersections at `a = 3` (κ-symmetric and antipodally closed subsets, `P₃ = 1 + 3Y + Y²`) and `a = 5` (antipodally closed,
`P₅ = 1 + Y + Y²`) are `[T]` at `N ≤ 32` and `[D]` in general; at `a = 4` there is no interior zero position, so a one-parity kill forces `e_0 = 0` or
`e_t = 0` and only a bounded set survives `[M]`. The subgroup mechanism reaches `a ≤ M` with two choices per coset, `c ≤ 2`; pull-backs preserve
`c`. **Consequently "`c(a) ≤ 3.96` for every margin" is a statement inside Conjecture A**, resting in addition on: (i) that the only row-killing
identities a two-row line can carry are those of `\lemRowId` (with the freeness of the half-coefficients, quantitatively doubtful at rate ½),
(ii) Conjecture A's inductive step (the subfamily on which a further interior equation holds identically has a smaller list of intersections —
by Schwartz–Zippel one equation on a product family may cut only a constant fraction, and `0` can be popular, `e₁ ≡ 0` on antipodal unions),
(iii) the value collapse at `a = 5` (set exponent 5, proved 3 on one line), and (iv) maximality of the `a = 2` family; `c(6), c(7), c(8)` are
lower bounds only.

*`\lemSlice` and `\lemFlanders` — the strong clause at density one `[P]` modulo one standard theorem.* **Slice lemma:** a polynomial in
`e₀, …, e_{t′}` of degree `≤ d` in each root (a quadratic form in the `e`'s has `d = 2`) that vanishes on all `t′`-subsets of `μ_{N′}` vanishes
identically, provided `N′ ≥ t′ + d` (fix all roots but one; the univariate polynomial of degree `≤ d` has `≥ N′ − t′ + 1 ≥ d + 1` admissible
zeros; induct; numerically no quadratic identity for `N′ ≥ t′ + 2` up to `N′ = 16`, one for `N′ = 2, t′ = 1`; bound as corrected by peer lane G). Let a syndrome plane `Π` be
incident with the secant flat of **every** union of `μ_M`-cosets of size `Mt′`, `N/M ≥ t′ + 2`. For coset unions the window map is
`L_T = Σ_{m′} ±e_{m′}(T^M)·S_{Mm′}` (window shifts by multiples of `M`), so the rank conditions are quadratic forms in `λ = e(T^M)`; by the slice
lemma they vanish identically in `λ`, so the **linear space** `{Σ_{m′}λ_{m′}S_{Mm′}|_Π}` consists of maps `Π → F^a` of rank `≤ 1`, and by
Flanders–Atkinson (a linear space of rank-`≤ 1` maps has a common image line or a common kernel) either a member of `Π` is killed by every
shift — one fixed challenge `γ₀` ("`γ = 0`" after re-basing) — or every `v ∈ Π` restricted to each residue class mod `M` is a multiple of one vector `ℓ` of length `a ≤ M`:
**`Π = ℓ(x)·(pull-back of a plane along x ↦ x^M)` on the visible residues** (checked at seven entries at two primes: with `a < M` the
window sees only residues `j..j+a−1 mod M`, the `(M − a)t′` invisible classes are unconstrained and can add challenges — so the gap exists
iff `a < M`, i.e. `ρN ≡ M − a (mod M)`; **at rate ½ `M | t` forces `a = M` and there is no gap**; only `deg ℓ < M` is a line invariant, the
coset-constant-ratio criterion being representative-dependent). This is the **density-one case** of the strong clause; an attack line is incident with `2^{127}` of `2^{252}` sets, exponentially many but
exponentially sparse, and there Schwartz–Zippel gives nothing — the old L1 obstruction in its sharp form.

*The strong clause, reduced to `A_pos` and `A_spor` `[D]` (2026-10-20, late).* The exponential families are not sparse sets of isolated zeros:
a κ-symmetric set with `d` free pairs is a torsion point of a `d`-dimensional torsion coset `{(θ_i, κ/θ_i)}` of `G_m^t`, and **every** torsion
point of that coset is a zero (the identity holds on the coset). So let `V_Π ⊂ G_m^t` be the incidence variety of a syndrome plane `Π` (the
quadrics of `Q(Π)` in the `e`'s, symmetric, over `Q(ζ_N)`), `Z₀(Π)` its `N`-torsion points with distinct coordinates. (1) Laurent: the torsion
points of `V_Π` lie on finitely many maximal torsion cosets `x₀H ⊂ V_Π`. (2) A coset of dimension `d` carries `≤ c·N^d` `N`-torsion points, so if
`|Z₀(Π)| ≥ 2^{hN}` and the maximal cosets of dimension `< d₀` number `2^{o(N)}` (**`A_spor′`** — strictly stronger than `A_spor`, which bounds
isolated points only: it bounds the number of maximal cosets of every small dimension, and it is the conjecture this step actually consumes;
the bound `N^d` per `d`-dimensional coset is exact for `N`-torsion, `g·H[N]`), some coset in `V_Π` has dimension `d ≥ (hN − o(N))/log₂N`
(`≥ 18` at `N = 256`). `[X]` (2026-10-21, gate of §202) The `2^{o(N)}` form of `A_spor′` is not supported by the data: §198.3 measures about `2^{0.36N}` sporadic zeros (`[T]` at 32, `[M]` at 64). The step survives in the inequality form: if the maximal cosets of dimension `< d₀` number at most `2^{h′N}` with `h′ < h`, some coset has dimension `≥ ((h − h′)N − o(N))/log₂N` `[D]`. The empirical test of this step is the relation lattice of the zero set (which multiplicative relations `x^α = root of unity`
hold on the zeros), not the extension graph. (3) `A_pos`: it is of pair or coset
type. (4) **Span lemma `[P]` for the two basic types:** the λ-image of such a coset is Zariski-dense in a *linear* space `W` — the `F[x^M]`-module
for coset unions; the κ-palindromic space `{λ_{t−i} = μκ^{−i}λ_i}` for κ-symmetric sets, because every κ-palindromic polynomial
factors as `Π(1 + κx² − s_hx)` with the `s_h` free (slice lemma, `d = 2` per `s_h`, `N/2 ≥ d + 2`). (5) `\lemFlanders`: `L_λ = Σ_iλ_iS_i` is linear in
`λ`, so **for a pure type** `{L_λ|_Π : λ ∈ W}` is a linear space of rank-`≤ 1` maps; common kernel (one fixed challenge) or common image line `ℓ`,
and the latter is a linear symmetry of every syndrome in `Π` *up to the direction `ℓ`*: for `W = F[x^M]`, `Π = ℓ(x)·(pull-back)`; for `W`
κ-palindromic, the syndromes of `Π` are κ-anti-self-reciprocal modulo `ℓ` — the lines that evaluate the polyphase components at a point, with
`ℓ` the direction of `R(w)`. **For a mixed-type coset the step as written fails:** the λ-image of `σ_Σ ⋆ q_A(x²)` has Zariski closure the
product variety `{p ⋆ q}`, not its linear span, and a quadric vanishing on a variety need not vanish on its span (`xy` on the two axes);
`\lemRowId` could use the span because row-killing is linear in `λ`, the rank condition is quadratic. The fix is the bilinear form of
Flanders' theorem, proved below (`\lemBilinear`), which adds exactly one alternative — a *separable* structure — and that alternative
does not enlarge the challenge count. Hence
**strong clause ⟸ Laurent + `A_pos` + `A_spor′` + span lemma + the rank-`≤ 1` space theorem + `\lemBilinear`**, the last three proved:
the "exponentially many but sparse" gap is closed by the dimension count, and the old L1 is no longer a separate statement. **Checks done
(lane G) `[T]`:** at `N = 16, 32`, for `κ ∈ {ζ, ζ²}` and `t ∈ {6, 8, 10}`, three primes `≡ 1 (mod N)`, the λ-images of the κ-symmetric sets span
exactly `V_{κ,μ}` per class (dimensions `t/2 + 1` and `t/2`; one class when κ is not a square, two classes with `V₊ ⊕ V₋ = F^{t+1}` when it is),
with no rank deficiency at any prime, so the span lemma is a characteristic-zero statement; and on the Klein-four-group line (`κ = −ζ`,
hole pair `{1, −ζ}`, 21 sets at `(16, 8, 3)`, 5005 at `(32, 16, 3)`) every κ-symmetric set is a genuine rank-one certificate — `R(u;T)` and
`R(w;T)` are exactly proportional in `Z[ζ]`, both non-zero — with **one common image direction `ℓ ∝ (1, 0, y)`, `y = ζ`**, the middle window
row identically zero, for all sets and both conductors; and the rank-one identity holds for `Φ_u`, `Φ_w` on a basis of the **full** `V_{κ,μ}`,
not only at the torsion points. So on this line (5) is the first Flanders alternative with a field-free `ℓ`, and the row identity is a property
of the syndrome of `u` alone (`\lemRowId`), independent of the hole. Spanning is not Zariski density; density follows from the triangularity
`λ_i = (−1)^i e_i(s) + lower` in the trace variables with the slice lemma, `N/2 ≥ t/2 + 2`.

*`\lemBilinear` — the frozen-factor lemma `[P]` ⟨any infinite field `F`; applied over `Q(ζ_N)`, never over `F_p` directly⟩.* Let `W₁, W₂, U, V` be
`F`-vector spaces and `B : W₁ × W₂ → Hom(U, V)` bilinear with `rank B(p, q) ≤ 1` for all `(p, q)` (a closed condition, so it suffices on a
Zariski-dense subset of `W₁ × W₂`; and since the `2 × 2` minors are homogeneous in each argument, it suffices on `W₁ × A₂` for an affine
subspace `A₂` not through `0`, the condition then holding on `W₁ × span(A₂)`). Then one of: **(i)** a common image line `ℓ ⊂ V` with
`im B(p, q) ⊂ ℓ` for all `p, q`; **(ii)** a common kernel hyperplane `K ⊂ U` with `B(p, q)K = 0` for all `p, q`; **(iii)** a separable form
`B(p, q) = ℓ(q) ⊗ ω(p)` with `ℓ : W₂ → V` and `ω : W₁ → U*` linear, or the same with the roles of `p` and `q` exchanged. In cases (i) and (ii)
the *linear span* of `B(W₁ × W₂)` consists of rank-`≤ 1` maps; in case (iii) it does not (the product `xy` on the two axes). *Proof.* For fixed
`q` the set `S_q = {B(p, q) : p ∈ W₁}` is a linear space of rank-`≤ 1` maps, so by Flanders–Atkinson it has a common image line `ℓ_q` or a
common kernel hyperplane; let `Q_I`, `Q_K ⊂ W₂` be the sets of `q` of each kind. Both are Zariski-closed (`q ∈ Q_I` iff the linear map
`W₁ ⊗ U → V`, `p ⊗ u ↦ B(p, q)u`, which depends linearly on `q`, has rank `≤ 1`; dually for `Q_K`), and `Q_I ∪ Q_K = W₂` is irreducible, so one of
them is all of `W₂`; likewise `P_I` or `P_K` is all of `W₁`. If `Q_I = W₂` and `P_I = W₁`: on the open set `O = {B(p, q) ≠ 0}` we have
`ℓ_q = im B(p, q) = ℓ_p`; a function on an open subset of a product that depends only on `q` and only on `p` is constant (connect any two
points through a common `q′` in the intersection of their nonempty open fibres), hence (i). If `Q_K = W₂` and `P_K = W₁`: the same argument on
the kernels gives (ii). If `Q_I = W₂` and `P_K = W₁`: for each `q`, `B(p, q) = ℓ̂_q ⊗ ω_q(p)` with `ω_q : W₁ → U*` linear, and `ker ω_q(p) = K_p` is
independent of `q` whenever `ω_q(p) ≠ 0`. If some `ω_{q₀}` has rank `≥ 2`, then every `ω_q` is a scalar multiple `s(q)·ω_{q₀}` (two linear maps
to `U*` that are pointwise proportional on a dense set, one of rank `≥ 2`, are proportional: compare on `p, p′, p + p′` with independent
images), so `B(p, q) = (s(q)ℓ̂_q) ⊗ ω_{q₀}(p)`, and `q ↦ s(q)ℓ̂_q` is linear because `B(p, ·)` is; this is (iii). If every `ω_q` has rank `≤ 1`,
`ω_q(p) = f_q(p)·ω̂^{(q)}` and `K_p = ker ω̂^{(q)}` on the dense set `f_q ≠ 0`, so all `ω̂^{(q)}` share one kernel `K`, killed by every
`B(p, q)`: (ii). The case `Q_K = W₂`, `P_I = W₁` is symmetric. ∎

*Use in the reduction (as corrected by lane R).* The torsion-coset families of the zero set are of two shapes, and the lemma covers
only the first. **(α) Product cosets:** `σ_T = p·q` with `(p, q)` ranging over the torsion points of a product `H₁ × H₂` of positive-dimensional
subtori whose image is Zariski-dense in `W₁ × W₂` (κ-palindromic space × `F[x^M]_{≤ t₂}`, density of each factor by the slice lemma at
`N/2 ≥ t₁/2 + 2` and `N/M ≥ t₂/M + 2`, disjointness of the parts removing a proper closed subset) — *provided the identity holds on the whole
product*, i.e. the coset `H₁ × H₂ ⊂ V_Π`. Then `\lemBilinear` applies to `B(p, q) = L_{pq}|_Π`: (i) the common image direction of the pure
case; (ii) one fixed bad challenge; (iii) the separable form, image from one factor and kernel from the other. **(β) Charged families, which is what the Klein-four-group family is:** coset parts `A` (unions of antipodal pairs, `q_A(x) = Π(1 − θ_i²x²)`)
*satisfying the class congruence* `e_{|A|}(A) = c`, times κ-symmetric sets on the complement. Two readings, to be decided by one test
(owed, lane G): **(β₁)** the identity holds on the whole charged product coset `H₁ × {Πθ_i² = c} ⊂ V_Π`; its coefficient image is dense in
`W₁ × W₂^{(c)}` with `W₂^{(c)} = {q : q_{2m} = c′q_0}` a **linear hyperplane** of `W₂` — the charged slice fixes both the constant term and
the top coefficient, so its linear span is this hyperplane and not `W₂` (an earlier sentence here, "homogeneity would extend the identity
to every `A`", was wrong for that reason: no uncharged torsion polynomial lies on the hyperplane). Then the family is **one product
coset per size `2m`**, of shape (α) with the class congruence as a linear condition, `\lemBilinear` applies to `W₁ × W₂^{(c)}`, and
`A_spor′` is trivially satisfied by it (at most `t` cosets, each of positive dimension). **(β₂)** the identity fails at non-torsion points of
the charged coset; then the family is a union over the admissible `A` of pure reflection cosets `{A} × H₁`, each in `V_Π` (ordinary
Flanders–Atkinson in `p` for fixed `q_A`), exponentially many, of dimension `(t − |A|)/2` — consistent with `A_pos` (pair type on a
sub-domain) and with `A_spor′` (dimension linear in `N`), with the torsion-specific content of Conjecture A located in the selection of
the frozen parts. The test: rank of `L_{pq}|_Π` for random non-torsion `p ∈ W₁` and `q ∈ W₂^{(c)}` on the level-2 line at `N = 16, 32`.
The margin-2 two-term line is the case with `H₁` trivial (lane T, below): its zero set is exactly the charge coset `{T : e_t(T) = ∓ε}`,
coset type with `M = 1`, the rank condition holding on the linear hyperplane `{λ_t = c′λ_0}` — reading (β₁) there `[P]`.

*`\lemScalar` — the antipodal scalar: why the class congruence is linear, and reading (β₁) for the support-lemma line `[P | window facts]`, confirmed `[T]`.*
Let `T = A ∪ S` with `A` antipodally closed, `|A| = 2m`, `σ_A(x) = q(x²)`, `q = Σ_{j≤m} q_jx^j`, `q_0 = 1`, `q_m = (−1)^m e_m(θ²) = e_{2m}(A)`. Since
`λ(T) = q ⋆ λ(S)` with even shifts, the window rows of `T` are `R(·;T) = Σ_j q_j R^{(2j)}(·;S)`, the rows of `S` at the window shifted by `2j`.
On a line whose first syndrome is geometric in steps of two (`û_{r+2} = y·û_r`: the evaluation of the polyphase components at `y`) and whose
second has two-end support (support lemma: the window sees only `λ_0, λ_1, λ_{t−1}, λ_t`), this gives **`R(u;T) = q(y)·R(u;S)`** (a row scalar)
and **`R(w;T) = R(w;S)·diag(1, …, q_m, …)`** (the columns carrying `λ_0, λ_1` of `S` unchanged, those carrying `λ_{t−1}, λ_t` multiplied by `q_m`,
because the odd coefficients of `q(x²)` vanish). Row scaling does not change rank; so `T` is a certificate iff `R(u;S)` is proportional to
`R(w;S)` rescaled by `q_m` on the top-end columns. If `S` is itself a certificate with common direction `ℓ` supported on a bottom-end and a
top-end column (lane G: `ℓ ∝ (1, 0, y)`), this holds **iff `q_m` equals one constant fixed by the line** — the ratio converting the pure
family's class at size `t₁` into the class at size `t′ = t₁ + 2m` (the mirror law `λ_{t−i} = μκ^{−i}λ_i` has `μ = κ^{t/2}`, so `q_m = κ^m`), i.e.
**`e_{2m}(A) = κ^m`, equivalently `e_{t′}(T′) = κ^{t′/2}`: the same single class as the pure family** — and then for **every** `q` with
`q_m = κ^m q_0`, torsion or not, since nothing but `q_0`, `q_m` and the nonzero scalar `q(y)` enters. Hence the charged family is the product coset
`H₁ × {A : e_{2m}(A) = κ^m}`, its coefficient image is dense in `W₁ × {q_m = κ^m q_0}`, and reading (β₁) holds on this line; `\lemBilinear`
applies with `W₂^{(c)} = {q_m = κ^m q_0}` and lands in case (i). **Test (lane G) `[T]`:** on the level-2 line, `a = 3`, `κ = −ζ`, at
`(N, m) = (16, 2), (32, 2), (32, 4)` (`t₁ = 2, 10, 6`), at the primes `1 179 649` and `97`: every torsion set with `Πθ_i² = κ^m` (3, 3 465, 1 605 sets)
has rank 1, every other charge rank 2 (12, 18 090, all), 20 of 20 random non-torsion `(p, q) ∈ W₁ × W₂^{(c)}` rank 1, 20 of 20 random
`(p, q) ∈ W₁ × W₂` rank 2 (one accident modulo 97); odd `m` is empty on this line (no charge gives rank 1 for `m = 1, 3`). So the Klein-four-group
family on this line is **one product coset per even `m`**, at most `t/4` of them, each of positive dimension — `A_spor′` holds for it outright,
and the strong clause on this line reduces to the span and slice lemmas, Flanders–Atkinson and `\lemBilinear`, all proved. *Slice lemma
with one class condition `[P]`:* let `f` be a polynomial in `e_1, …, e_{m−1}` of the squares `θ_i = x_i²`, of degree `≤ d` in each root, vanishing
on every `m`-subset of `μ_{N/2}` with `Πθ_i = c`. Substituting `θ_m = c/(θ_1⋯θ_{m−1})` makes `f` a Laurent polynomial of degree in `[−d, d]` in
each free root; for fixed admissible `θ_2, …, θ_{m−1}` the admissible values of `θ_1` (distinct from the others and making `θ_m` distinct from
all) number `≥ N/2 − 2m + 1`, so if **`N/2 ≥ 2m + 2d`** the polynomial `θ_1^d f` of degree `≤ 2d` has more zeros than its degree and vanishes
identically; inducting over the free roots, `f` vanishes on the whole charged subtorus `{Πθ_i = c}`, whose image under `e` is Zariski-dense in
the affine hyperplane `{e_m = c}`. For window quadrics `d = 2`, so every charged coset with `m ≤ N/4 − 2` antipodal pairs is covered — the
extreme sizes it misses have a symmetric part of bounded dimension and do not carry the count. If instead `ℓ`
were supported on one end only, no charge would arise and the family would be the full product `H₁ × H₂` (`c′` free). The lemma is general:
on any line of this syndrome shape, antipodally closed parts enter the window only through the three scalars `q(y)`, `q_0`, `q_m`.

*`\lemRatio` — on each torsion coset of the zero set the bad challenge is one linear-fractional function of the error-locator coefficients
`[P]`.* Write `Π = {v₀ + γv₁}` (challenge `γ` in the affine coordinate of the line). On a coset whose λ-image is dense in a linear space `W`,
Flanders–Atkinson gives either one constant challenge (kernel type) or `L_λ|_Π = ℓ ⊗ φ_λ` with `φ_λ ∈ Π*` linear in `λ` (image type), and then
the killed challenge is `γ(T) = −φ_{λ(T)}(v₀)/φ_{λ(T)}(v₁)` wherever `φ_{λ(T)}(v₁) ≠ 0` (otherwise the challenge is the point at infinity of the
line and `T` carries no bad `γ`): the ratio of two fixed linear forms in `λ(T) = (coefficients of σ_T)`, i.e. in `e(T)`. On a product coset the
forms are bilinear in `(p, q)`, hence linear in `λ(T) = p·q`; in the separable case they depend on one factor only. On a charged union (β) the
forms `(A_A, B_A)` depend on the frozen part `A`. Consequently the number of bad challenges of a line is `Σ_{cosets} #{distinct values of
A(e(T))/B(e(T))}`, so **the characteristic-zero distinct count `|V|` of Statement 5 and the collision condition of Conjecture B
(`A(e(T))B(e(T′)) − A(e(T′))B(e(T)) ∈ 𝔭_p`) are statements about finitely many linear-fractional functions fixed by the line** — `\lemSubgroup`'s
ratio of two `e_m(T^M)`, the margin-2 value `γ = ∓1/(εe₁(T))` and the Klein-four-group ratio at margin 3 are the computed instances. `[X]` An
earlier consequence "(b): mixed types never raise the challenge count above the pure types" is withdrawn: it applied only to product cosets of
shape (α), and read on the Klein-four-group family (shape β) it would cap the challenges near `2^{N/2}` against the computed `2^{0.56N}`.

*The equivariant count (round note §187, harness `o026uv`) — the current form of the programme.* Agreement margin `a = |S| − k` = codimension of
the error set's secant flat = number of Hankel rows. **Polyphase reduction `[P]`:** a union of `μ_M`-cosets on a line in one polyphase class
`x^ρF[x^M]` is bad iff its quotient set is bad for the quotient line on `RS[μ_{N/M}, ⌈(k − ρ)/M⌉]`, at agreement margin `a′` equal to the
number of Hankel rows in that class; `a′ ≤ 1` is the subgroup mechanism, `a′ = 2` with a binomial quotient line is the class-congruence
family, and the attack exponent is a pull-back invariant. **Existence `[P]`** (Alexeev–Cahill–Mixon, Thm 9): a margin-2 monomial line has
bad sets iff its two frequencies leave a polyphase class mod some `2^i` short. **Conjecture A, equivariant form `[C]`:** every exponential
family of bad sets of a line is, up to free single points and `2^{o(N)}` exceptions, the family of `H`-invariant sets for a subgroup
`H ≤ D_N` preserving the line, cut by class congruences to a locator span `L` with **`a_eff(L) = dim(R_u(L) + R_w(L)) ≤ 1`** (round note §188;
translations: rows in the polyphase class; reflections: `⌈a/2⌉` or `⌊a/2⌋` by the central sign; congruences count only when they remove an
escaping direction). Translations and reflections are proved; the converse is the open content, and every zero of a margin-2 monomial
line is unbalanced at some 2-adic scale (Alexeev–Cahill–Mixon). Open on the characteristic-zero side: `A_spor′` and M1/M2. **Existence for monomial lines at every margin `[P]` (§193):** a bad set exists iff the band minus the two frequencies has no `t`-subset balanced at every 2-adic scale, and then the first `t` van der Corput points form one; only the count remains open for these lines. **Gate (lane R, night):** the step "torsion coset ⟹ `a_eff ≤ 1`" of the chain is `[D]`; the conductor-32 data fit the narrative only after two amendments to the mechanism list, so the rarity of accidents is open. **The unified target (2026-10-21) `[C]`.** For a line `(u, w)` and an image direction `ℓ ∈ P^{a−1}`, the locators `λ` with `R_u(λ), R_w(λ) ∈ Fℓ` form a
linear subspace `W(ℓ)` of codimension at most `2(a − 1)` in the space of polynomials of degree `≤ t`, and every squarefree degree-`t` divisor of
`x^N − 1` in `W(ℓ)` is a bad error set with image direction `ℓ`; the bad sets of kernel type (one fixed challenge) are the divisors in one
further linear space. So the zero set of a line is a union of incidences of linear subspaces with the finite set `Div_t(x^N − 1)`; for lines
whose condition is a single `e_j`, `W` is a hyperplane in the coefficient coordinates. Gate items (1)–(2) of §201 and `A_spor′` for those
lines therefore meet in one statement. **Conjecture L:** for `N = 2^m`, a linear subspace `W` of the polynomials of degree `≤ t` contains at most
`N^{O(1)}·max_H |Div_t ∩ W^H|` squarefree degree-`t` divisors of `x^N − 1`, the maximum over subgroups `H ≤ D_N` and `W^H` the part of `W`
fixed by `H`; it is lane G's `Z(N, t, L)` for a general linear system. `[X]` An additive `2^{o(N)}` sporadic term is withdrawn: the peer's §198 finds sporadic zeros growing like `2^{0.36N}`, absorbed by the symmetric term (`2^{0.455N}`) but not subexponential. (Gate of §202: read "not supported by the data"; no finite census refutes an `o(N)` exponent.) Hyperplanes: §202 (existence for coordinate hyperplanes is exactly `C(t, j)` even; the hard direction is anti-concentration with exponential savings). Degree-two windows: §206 (`o026vp`) — every zero of `e₂`, `h₂` is a free μ₄-coset family over one of `2^{O(√N log N)}` cores (Graeffe descent plus the energy bound), a weak form of Conjecture A with factor `2^{O(√N log N)}`; from degree four the descent recurs one level down as a hyperplane (Conjecture L at `N/2`). Pair-blind windows: §209 (`o026vr`) — odd power sums see only the singles, so Schur Q-function windows reduce to a difference equation in one algebraic integer and energy dominance bounds their cores; the hook line's bad sets are exactly the pairing family padded by at most one point; `e₃`, `h₃` cores `O(N^{3/4})`. Every fixed degree: §211 (`o026vt`) — a zero of a degree-`j` window has `O(N^{1−1/j})` singles (any prime power: points outside full μ_p-cosets, exponent `2/p − 1/j`), so odd fixed-degree windows have the antipodal family as their zero set at even sizes up to `2^{O(N^{1−1/j} log N)}`; coset-blind Schur functions are the p-cores; growing degree is open. Middle windows: §212 (`o026vv`) — twisted `e_{t/2}` = alternating sum of arc masses of `|F_T|` on the circle; dihedral symmetries give every exponential family (reflection family `≈ (N/4)2^{N/2}` joins the comparator); a dominant arc at any conjugate certifies non-vanishing (exact at 16); one-point completions are zeros iff `(e_{j−1})` is conjugation-invariant, so sporadic zeros are divisor coincidences. Induction from the horizon: §214 (`o026vw`) — for the dominant sporadic shape at `N = 32` every zero has symmetric singles (reflection, reflected squares, or one parity class; the other 74 % of singles host none), and for reflection-symmetric singles the remaining condition at the horizon is exactly a 2-power norm of the bulk's middle coefficient. Lift theorem: §217 (`o026vz`) — pairs plus four reflection-symmetric singles of centre `c` form a zero iff the pairs' squares plus `−ζ^c` form a zero of the same family at `N/2` (exact at 32 from the 16 horizon, checked at 64; class ≤ `(N³/32)|Z_{N/2}|`); for any singles, `Q ∪ W_R` must lie on the middle-window variety one level down; if all non-family zeros lift, sporadic exponent ≤ 1/4. Full census at 32: §220 (`o026wd`) — `e₇` on 14-subsets of `μ₃₂` has 723 280 zeros (exact), 93.05 % dihedral at level 32 or over structured level-16 configurations; class (c) 6.95 % (sporadic 1.45 %). Joint induction: §222 (`o026wf`, with f8) — real-phase bulks = completed zeros one level down; conditional on the mode lemma (`A₁`), the sporadic 4-singles layer is a polynomial times `|Z_{N/2}|`; mod `p`: norm bound at 16 (`p > 2^{35}`), B above; inductive class `A_r`. Signature classes: §225 (`o026wi`) — phase class = signature of `e_k(U)` at every level; fold law (signature additive down the tower); classes shrink with the signature norm; mod-𝔭 zeros of the bulk window ⊇ char-0 zeros + classes through 𝔭 (equality at 16), so B ⇒ mode lemma at large norms and at `M = 32` entirely. It leaves the separable mixed count and the number of distinct image
directions with exponential incidences to be bounded separately.

**The chain step closed (§201, `[P]`):** by the d-factor Flanders lemma, a torsion coset whose locator factors into affine pieces has `a_eff(span) ≤ 1`, one fixed challenge, or a separable form with the challenge on one part; the open content of Conjecture A is (gate, lane R): `A_pos` as a classification of tie types (curved pieces such as scaled patterns are not affine), the step from `a_eff ≤ 1` on the span to a listed family, the count of separable mixed families, and `A_spor′` including the recursive layer of low-dimensional cosets over exotic cores. **Small classes (§200, `[P]`):** isolated zeros have both parity classes of size `≥ 3`. **Conductor 64 (§199):** isolated orbits with trivial stabiliser grow `1 → 4` and `10 → 43` on the matching parity slices, against structured zeros about `10^5` times more numerous; every one has at least five nonzero descent terms `[C]`. **The tie lemma (§197) `[P]`:** a family moving on a torus orbit over a core is a zero of `e_j` iff the core satisfies a linear system on its elementary symmetric functions; positive-dimensional zeros are towers of ties over isolated solutions of the induced system; for windows that are one `e_j` the systems are linear and `A_spor′` reduces to their count, while for general windows they are quadratic (gate). **The e₇ zoo (§196):** the residue on the dominant line is product closure, a recursive two-point mechanism (exotic core plus a mirror pair of fixed product), and 13 affine orbits of candidate isolated zeros. **Dead end (§195):** the 2-adic leading-term (Lucas) filter certifies only balanced error sets and cannot bound the sporadic count. **Every subgroup of `D_N` (§194):** `a_eff ≤ Σ_φ dim φ·min(m_φ(rows), dim L·m_φ(Π ⊗ ψ))` by Schur's lemma, attained for generic syndromes; special lines add a support-based reduction. **Census at `N = 32` (§191):** the equivariant count explains 77 % of the minimal supports of margin-2 monomial lines; the residue concentrates on lines whose condition is one elementary symmetric function, `e₇(T) = 0` for 14 points on the dominant line, so the first open case of `A_spor′` is the vanishing of `e_j` on subsets of `μ_{2^m}` without symmetry.

*Free-fermion form (round note §186, harness `o026uu`, `notes/CONJECTURE_A_PHYSICS_20261020.md`).* Statement 3 is Pauli blocking: `T` is bad iff the
two-fermion probe `c†_{s(u)}c†_{s(w)}` cannot be added to the Slater determinant of the band-projected position orbitals of `T`. Proved
there: the padding lemma (a core plus free points is bad iff the core is, so free coordinates are spectators and every
positive-dimensional family is determined by its core) and the Bloch-sector rank formula for coset cores (the universal mechanism). M1
and M2 read as completeness of selection rules. Random-wave statistics fail on the descent targets, which are chiral-odd (`[T]` at `N = 32`).

**Programme for Statement 4, restated (2026-10-20, night; round note §185, harness `o026ut`).** Conjecture A is Manin–Mumford for the
incidence varieties `V_ℓ ⊂ G_m^t` of a line with the torsion secant flats of the rational normal curve, **uniform in `t` and for every
line**. Two line-free engines, in this order. *Torus engine* (positive-dimensional part): Laurent's maximal torsion cosets; the
initial-form theorem of §179 forces ties; M1 and M2 open give `A_pos`; on each coset the span and slice lemmas, Flanders–Atkinson and
`\lemBilinear` give the strong clause. *Galois engine* (isolated points): `σ_u` for `u = 1 + N/2^j` multiplies each coordinate by a
`2^j`-th root of unity read off the `j` lowest binary digits of its exponent; `j = 1` is the parity descent, a pair of bilinear equations in
the Schur vectors of the two parity classes, for every line. Proved in this form: a closed odd class kills the odd component for every
line over `Q(ζ_{N/2})` (coset families are universal), reflection graphs only on lines with the matching reciprocity (line-specific); the
forced dichotomy holds only in degree 2; and the engine acts on isolated points only, because free coordinates of positive-dimensional
cosets have no parity (`31 232` of `76 318` zeros at `N = 16` in no first-step branch `[T]`). *Subset-sum form* (coordinate lines): `T` is bad
iff `r_j ∗ r_{j′} − r_{j−1} ∗ r_{j′+1}` is invariant under the half-shift, so Conjecture A is an inverse theorem for signed convolutions of
subset-sum counts, Lam–Leung being its linear case. **Open, in this form:** M1, M2; and `A_spor` in descent form `[C]`: every isolated torsion
point reaches, within `log₂N` steps, a closed class or the graph of a dihedral element, except for `2^{o(N)}` configurations. The
line-specific results below (`\lemScalar`, `\lemKleinFactor`, the `(256, 3)` counts) are checks of the programme on one line; Conjecture U is
an input of the attack side, beside Conjecture B.

*`\lemParity` — the 2-adic descent for the sporadic part `[P]`, its open step `[C]` (round note §182, harness `o026uq`).* Split `T = T_e ⊔ ζT_o`
by the parity of the exponents. The branching rule gives `s_λ(T) = Σ_μ ζ^{|λ/μ|}s_μ(T_e)s_{λ/μ}(T_o)`, so a zero at level `N` is a pair at level
`N/2` on two bilinear equations, the even and odd components over `Q(ζ_{N/2})`. For `h₂`: `h₂(T) = h₂(T_e) + ζ_{N/2}h₂(T_o) + ζp₁(T_e)p₁(T_o)`,
the odd component is a product, and by antipodal balance every zero has an antipodally closed parity class, the other class solving
the same equation with an inhomogeneous term one level down; the exotic zeros at `N = 16` (fold-clock §82.3) are of this kind. The next
step is a product of two subset sums equal to a given subset sum; the conjecture that it has `2^{o(M)}` solutions up to antipodal pairs
gives the sporadic count `2^{o(N)}` for this window, the top level dominating, and its bilinear analogue is the general step (the
`M^{O(1)}` form is refuted: the `{0, ±1}` power-basis vectors that are units number `24, 304, 13 920` at `M = 8, 16, 32` `[T]`). This is the π-adic
half of the proof shape; the initial-form theorem of §179 is the torus half.

**Conjecture A tested (lane T) `[T]`.** Formulation checked against the certificate engine (the `(16, 8, 3)` structured line: 138 certificates,
26 challenges, Plücker-sum form = rank form). At `N = 16`: all 28 monomial lines at `a = 2` (`|Z₀| ∈ {0, 56, 296, 392}`, the maximum decomposing
exactly as 56 antipodal + 240 `μ₄`-coset-plus-two-singles + 96 reflection quadruples, 40 challenges) and at `a = 3` (`|Z₀| ∈ {0, 48}`, one
`μ₄`-coset plus one single, 4 challenges); **all 349 440 sparse decomposable lines** at `a = 2` and `a = 3`; 1 000 random dense lines (no zeros);
and the structured line at `N = 16, 32` (138 / 26 and 55 310 / 6 271, with exact error supports — cores — 28 and 9 824, all of Klein-four-group
profile, every other certificate a padded core with a removable point, `\lemOnePoint`): **no zero set outside the torsion-coset types read on
cores, no sporadic zero, no excess zero at either prime.** The one line beating the monomial maximum at `a = 2` is the two-term line
`(e₇ | e₀ + εe₆)`, i.e. `(x^k | x^{k+1} + εx^{N−1})`: 504 sets and **448 challenges** (against 40), zero set exactly `{T : Π_{x∈T}x = ∓ε}` `[P]`
(window `(0, ±1)` over `(±e_t ± ε, ±εe₁)`, `γ = ∓1/(εe₁(T))`), a codimension-one torsion coset with trivial subgroup and one charge; 256 of its
504 sets fall outside the pair / coset / κ / mixed *pattern* lists, so the strong form's list must include the charge-only coset, which is a
torsion coset all the same. At `a = 3` the maximum over sparse lines is 78 sets with **one** challenge (padded stars of 4-point cores).
`N = 32` monomial sweep at `a = 2` unfinished. Verdict: Conjecture A survives at `N ≤ 16` for every sparse line and at `N = 32` on the structured
line, in the form *patterns + charge, read on cores and challenges*; the set count of the margin-2 charge coset is `≈ C(N, t)/N`, its challenge
count is the distinct-value count of `e₁` on it (`≤ 3^{N/2}`, the antipodal-pair bound), which is why `f₂(N, ρ)` and not the set count enters
the table.

*`\lemRowId` — row identities are symmetries of the word's syndrome (A2); two cases proved, one family complete.* With `û` the DFT of `u`
and `σ_T = Σ_i λ_ix^i`, the key equation gives the rows `R_j(u;T) = Σ_{i=0}^{t} λ_i(T)·û_{j+i}`, `j = k, …, k + a − 1`; a row is **killed on a family
`𝓕`** iff the syndrome lies in the annihilator of `span{λ(T) : T ∈ 𝓕}` — so A2 is the computation of these spans, field-free.
**Reflection `[P]`:** for `T = κ/T`, `σ_T = Π_h(1 + κx² − s_hx)` with trace variables `s_h = h + κ/h`; hence the mirror law `λ_{t−i} = μκ^{−i}λ_i`,
`μ = (−κ)^t/e_t`, and `λ_i = (−1)^ie_i(s) + (lower e's)` is triangular with unit diagonal, so `λ₀..λ_{⌊t/2⌋}` are linearly independent
multilinear polynomials in the `s_h`; by `\lemSlice` (`d = 1`, `N/2 ≥ t/2 + 2`) no linear relation among them holds on the family, and pairing
`i` with `t − i`: **row `j` is killed on the κ-symmetric `t`-sets of a class iff `û_{j+t−i} = −μ^{−1}κ^{i}û_{j+i}` for all `i`** — the syndrome
anti-self-reciprocal about the centre `j + t/2` with the reflection's parameter `κ` as geometric factor, the class entering through `μ`. **Antipodal pairs `[P]`:**
`R_j(u; T ∪ {±τ}) = R_j(u;T) − τ²R_{j+2}(u;T)`, so pairs act by the scalar `(1 − τ²y)` on every `T` iff `û_{m+2} = y·û_m` on the window — a
geometric syndrome, an evaluation-type word. **The Klein-four-group family `[P]` under a quantitative freeness proviso, else `[D]`:** its sets are `T = Σ ∪ A` with `Σ` κ-symmetric and `A`
antipodally closed on disjoint orbits, so `λ(T) = λ(Σ) ⋆ q_A(x²)`; the even polynomials `q_A` span (slice lemma on the squares), hence a row is
killed on the family iff it is killed on the κ-symmetric family at every even shift — the reflection identity about one centre **together
with** the step-2 geometric law: the annihilator is generated by exactly these two (with the proviso that enough orbits are free). Two
killed rows with different centres compose to a periodicity with a geometric factor; so every row identity is an element of the
reflection–translation symmetry group of the syndrome sequence `[D]` until the spans of the remaining intersection types are computed — for `H = μ_M ⋊ ⟨reflection⟩`, coset
intersections span an `F[x^M]`-module, reflection intersections the κ-anti-palindromic space, and "no other identities" is the
statement that the annihilator has no further elements, decided by triangularity plus the slice lemma per `H`. (A third way to kill a row is
the subgroup mechanism on that row alone — its positions avoiding the multiples of `M`.)

*Candidate proof engines for `A_pos` `[D]`.* (a) The torsion-coset criterion in Newton-polytope form (above). (b) Frenkel's proof of
Chebotarev's theorem reduces modulo the ramified prime `(1 − ζ)` and descends `(1 − ζ)`-adically, using that a polynomial of degree `< N` over
the residue field has fewer roots at a nonzero point than nonzero coefficients; at `N = 2^k` the residue field is `F₂` and the lemma fails for
polynomials in `x²` — the Frobenius square, the pull-back of Statement 2 — with Lucas's theorem (`(1 + x)^m` has `2^{s₂(m)}` nonzero
coefficients; `M.digital_theorem`) as the replacement; `Z₀` is the set of configurations passing every level of the descent `[C]`.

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

### Statement 5 — `\conjReduction`: reduction modulo `𝔭_p` adds no more than an explicit exceptional set allows `[P]` for signed-sum families and two upper-bound strata, `[C]` in general ⟨`p ∉ E`⟩

**The height lemma `[P]`.** Let `α ∈ Z[ζ_N] ∖ 0` have power-basis coefficient vector of squared Euclidean norm `≤ Q`. The power basis is
trace-orthogonal, so `Σ_σ|σ(α)|² = (N/2)·‖α‖²`, and by AM–GM **`log₂|N(α)| ≤ (N/4)·log₂Q`**. Distinct degree-one primes containing `α` have
coprime norms dividing `N(α)`, so `α` lies in at most `(N/4)·log₂Q/b` of them with `≥ b` bits. For a family of challenge values that are signed
sums of roots of unity on `s` positions with coefficients `|·| ≤ h` (differences in a box of size `≤ (4h + 1)^s`, `Q ≤ 4h²s`):

> `|E_fam ∩ [2^b, 2^{b+1})| ≤ (4h + 1)^s·(N/4)·log₂(4h²s)/b`, against `≈ 2^b/(φ(N)·b·ln 2)` primes `≡ 1 (mod N)` in the octave (PNT in
> progressions `[D]`); **outside `E_fam` the family's values are pairwise distinct modulo every `𝔭_p` for every identification of `ζ_N`**; at a
> named prime the distinctness for one identification is a finite lattice certificate.

*Consequences.* (i) **Attack transfer.** A family of `|𝓕|` signed-sum challenge values at `(N, a)` gives `Λ_mca(N, a; ρ, F_p) ≥ |𝓕|` for all
`p ∉ E_fam`, an attack at `δ = 1 − ρ − a/N` whenever `|𝓕| ≥ 2^{b−λ}`. The antipodal-pair family at margin 2 is of this type (`γ = e₁(Y)`). The
Klein-four-group family is **not** of this type. Its values `[P]` ⟨any⟩ (from the window, checked at `(16, 32) × (3, 4, 5)`): for `a ≥ 4` they
are **algebraic integers**; a genuine ratio occurs only at `a = 3` in the pinned class, `γ = x₀^{−1}V_{T′}(x₀)/(e_{t′}·Σ_{τ∈T′}τ^{−1})` — a chord
product over a dipole sum over the mirror sheets — and the family lives entirely there; heights: house `≤ 2^{23}` sampled, worst `2^{63}`, i.e.
3 to 36 primes per pair (an earlier "`≈ 118`" used the minor height `2^{117}` retracted in framework §403). Pairwise transfer is vacuous
(`2^{290}` pair–prime incidences against `2^{229}` admissible primes), but the **Markov form of the height lemma** (any family of bounded-house
ratios) gives — round note §178, harness `o026um`, with **proved** house bounds (chord-product numerator `≤ 2^{t′}`, dipole-sum denominator
`≤ t′`, `t′ = 126`, so a cross term `α_iβ_j − α_jβ_i` has house `≤ 2^{133.98}`, norm `≤ 2^{17150}`, and lies in at most 68 prime ideals of norm
`≥ 2^{252}`; a prime at which fewer than half of `2^{128}` chosen values stay distinct has `≥ 2^{127}` colliding pairs; Markov over the
`2^{225.55}` admissible primes of the octave): outside a fraction `2^{−91.5}` of the primes `p ≡ 1 (mod 2^{20})` in the octave `[2^{252}, 2^{253})`,
at least half of any `2^{128}` characteristic-zero values stay distinct modulo `𝔭_p` (an earlier `2^{−81.2}` rested on a sampled house bound).
So, **conditional only on the characteristic-zero distinct count `|V| ≥ 2^{128}` at `(256, 3)`, the entry is attacked at
all but a `2^{−91.5}` fraction of admissible primes `[P | count]`; at `r` itself `[D]`** (birthday: `≈ 2^{30}` collisions expected, harmless, but no
feasible certificate: the dipole box is `5^{128}·256 = 2^{305} > r`, any subfamily above `√r` collides, the largest single fibre is `≈ 2^{108}`).
`[X]` An earlier suggestion that a unit-product subfamily would be certifiable "by multiplicity vectors with no exceptional prime" is
retracted: a unit never lies in `𝔭_p`, so **non-vanishing** of unit-type values needs no exceptional prime (the remark on the even family in
Conjecture B′ stands), but **distinctness** is not free — two unit products collide iff their ratio is `≡ 1 (mod 𝔭_p)`, and the reduction of
the rank-`N/4 − 1` unit group into the cyclic `F_p^×` has a large kernel (`r − 1` is `2^{28}`-smooth, the relations are decidable, rank 65, and do
not reach the allowance). No family's distinct-value count at `r` is certified by its value type. **Superseded in part (§203, `o026vj`):** at `N = 256` the unit lattice modulo a prime above `r` has no nonzero vector in `{−2..2}^{63}` `[T]` and one lattice covers all primes above `r` `[P]`, so unit products with exponents in `{0, 1, 2}` and equal degree are pairwise distinct at `r`: the margin-5 family's count and the Klein numerators within one dipole class are certified; across dipole classes the count stays `[D]`.
(ii) **Upper-bound strata whose only field input is a finite list** of characteristic-zero nonzero elements of bounded height transfer by the
same lemma (`E_lin` for the stratum of margin-2 incidences of linear type at the deployed margin, O026 §162(d)(β); `E = ∅` for the coordinate line's multi-place
norm bound, which holds from a margin `a_cert(n, b) ≈ n·log₂(n/2)/(2b)`). (iii) **Excess zeros, per line.** For a pull-back line at `N = 256`,
Markov over the primes in a window bounds the excess zeros for all but a fraction `≈ 2^{−(b−λ)+(first moment)}` of admissible primes
(`M.mass_theorem_horizon_average`) — per line, hence evidence only.

*`\lemKleinFactor` — the Klein-four-group challenge factors over the orbits `[P]` (round note §184, harness `o026us`).* On the level-2 line,
`γ(T) = ω·C(hole)·Π_o (1 − ζ^{a_o})^{n_o}/Dip(T)` with `ω ∈ μ_{2n}`, `a_o` the odd class of orbit `o`, `n_o` its number of pairs and
`Dip(T) = 1 + Σ_{τ∈T}τ^{−1}`; by cyclotomic-unit independence distinct multiplicity vectors give non-associate constants. So the
characteristic-zero distinct count at `(256, 3)` splits into an exact multiplicative part, capped at `3^{K−1}·2n = 2^{108.85}` for any fixed
dipole sum, and an additive part: the attack needs `≥ 2^{19.15}` dipole sums with no relation `Dip′/Dip = root·Π u_a^{d_a}`, and such relations
occur (`22 %` over-count at `n = 32`). **Conjecture U `[C]`** (one obstruction on both sides): every associate class of `{0, ±1}`-vectors in the
power basis of `Z[ζ_M]` has `2^{o(M)}` elements; it is the open step of `\lemParity` (safety) and the dipole-sum distinctness here (attack).

> **Conjecture B (reduction), parametric form with the random term** (peer session f8; the `√|X|` form is its case `p ≈ |X|`, `a = 2`, and is
> false at small `p` without the random term): for every `(N, a)` and every line of Conjecture A's strong form,
> `#{T ∈ X : D(T) ≡ 0 (mod 𝔭_p)} ≤ |Z₀| + |X|/p^{a−1} + C·√|X|` for every `p ∉ E(N, a)` with `E` explicit. Equivalent or neighbouring forms:
> square-root cancellation of `Σ_T ψ(D(T))`, `ψ ≠ 1` (sufficient); collisions `≤ K(|X|²/p + |X|)`, i.e. the window minor is a condenser losing
> `≤ b/2` bits of min-entropy; no degree-one prime of norm `≥ 2^b` divides more than `√|X|` of the nonzero `{D(T)}`; equidistribution of the
> `F_p`-points of `{D = 0} ⊂ G_m^t` in the cosets of `μ_N^t` — a subgroup of index `≫ √p` per coordinate, so Weil–Deligne is vacuous and only
> sum-product applies at `p^{−ε}` against the `2^{−126}` needed (the sharpest statement of the difficulty); the coding form: the
> `(k+2)`-dimensional code `C + ⟨u, w⟩` has no more weight-`t` words than structured ones plus `C(N, t)/p^{a−1}`. Proof levels: all primes but a
> density set (Markov, done); B′ on orbit families (non-vanishing only, not distinctness); a named prime (must beat Weil in the small-subgroup
> regime — one mechanism-level idea: an aliasing lemma for the second moment, bounding the characters `a` for which `a·D` is well approximated
> by a function constant on cosets of a sublattice, by geometry of numbers; unproved). Tested at conductors 16 and 32 (lane C) `[T]`: at
> `N = 32`, margin 2, `t = 14`, `|X| = 471 435 600`, `√|X| = 21 713`, over 32 primes `≡ 1 (mod 32)` from `1.5·10^6` to `2·10^{18}`, the zero
> count equals the characteristic-zero count `Z₀` at 26 of them (all primes `≥ 5.45·10^9`, smallest agreeing prime `94 437 281`), the largest
> excess anywhere is `448` (at `p = 2 013 313`), every excess is a multiple of `32` (whole rotation orbits) and within Poisson of
> `(|X| − Z₀)/p`; at `N = 16`, over all `18 597` primes `≡ 1 (mod 16)` up to `2·10^6` and all eight identifications of `ζ`, the primes with excess
> zeros are **exactly** the primes dividing some norm `N(D(T))` (observed = predicted for all four minors; norms `≤ 19` bits), only `p = 17`
> exceeds `√|X|`, and the exceptional-prime density of the signed-pair-sum collisions is `536/18 597 = 0.0288`, identical for all eight
> identifications, with no short-vector signature in the prime ideal (`λ₁/GH` `1.373` exceptional vs `1.367` control). So the random term
> is `0` at every prime above the height and the exceptional set is the finite list of norm divisors `[T]` at these conductors; untested:
> `K(p)` as a function of `p`. **Conjecture B′ (multiplicativity):** on an orbit
> family the minors factor over the orbits into local factors of bounded height (exact instance `[T]`, lane C: for `T = A ∪ {u, v}` with `A` a
> union of antipodal pairs and `u, v` single points, two bases and two single pairs, all disjoint, satisfy
> `D(A ∪ {u,v})·D(A′ ∪ {u′,v′}) = ±ζ^j·D(A′ ∪ {u,v})·D(A ∪ {u′,v′})` in `Z[ζ_N]`, all 150 quadruples at each of `N = 16, 32`, model and true
> minors; the norms on that family have no odd prime above `10^6` in 598 sets at `N = 32`, against 149–168 of 200 random sets) (prototype: a coset of a rotation subgroup gives a product of
> `q`-integers with 2-power norm, fold-clock §80; the margin-5 even family's values are products of cyclotomic units), so a minor lies in
> `𝔭_p` only when one of finitely many small algebraic integers does, and `E` is a finite explicit list. **Conjecture G (genericity, the
> statement left over if the induction of Statement 4 is run over `F_p` with the gap base certified by the ideal lattice's `λ₁`):** the
> cores whose extension quadratic acquires a root in `μ_N` modulo `𝔭_p` number at most `√|X|` for `p` outside an explicit set.

**The reach of structured attacks (parametric corollary of 2 + 5(i)).** Write a family's size at `(N, a)` as `2^{h(a,ρ)·N}` (Conjecture A says
`h` is the growth constant of an orbit generating function). It crosses the allowance at `N* = (b − λ)/h(a, ρ)`, rounded **up to a power of
two**, and by Statement 2 attacks the deployed code at margin `a·n/N*`, i.e. radius

> `δ_attack(a) = 1 − ρ − a/N*`, `N* = 2^{⌈log₂((b−λ)/h(a,ρ))⌉}`; without the rounding `δ_attack(a) = 1 − ρ − c(a, ρ)/(2(b − λ))` with
> **`c(a, ρ) := 2a·h(a, ρ)`**; at the canonical target **`δ_attack(a) = 1 − ρ − c(a, ρ)/b`**.

**The known mechanisms and their exponents** (round note §177; formulas `[P]` as row algebra, counts `[T]` at `N = 16, 32, 64` at two primes,
growth constants `[D]`). Every family comes from an identity between the two rows: a top gap with one class congruence (the two-monomial
lines `x^{k+M} + εx^{N−(a−M)}, x^k`; bad error sets the `μ_M`-periodic sets of a class, `γ = ±e_M(T)`, at rate ½ only at `a = 2M`), or the
reflection, the antipodal scalar and evenness on a line evaluating the polyphase components at a point, with one class congruence surviving.
The lists of allowed intersections are **rate-free**; `ρ` enters only through the extracted degree, `h(a, ρ) = ¼·log₂ min_{Y>0} P_a(Y)/Y^{2(1−ρ)}`.
Per-orbit polynomials: `a = 2`: `3^{N/2}` per class (`h = ½log₂3` for `ρ ∈ [⅓, ⅔]`); `a = 3`: `P₃ = 1 + 3Y + Y²`; `a = 5` (the even family:
antipodally closed sets containing the distinguished pair, with the class congruence): `P₅ = 1 + Y + Y²`, values products of cyclotomic
units; `a = 4`: a bounded set plus the pull-back of `a = 2`; `a = 6`: the pull-back of `a = 3`. Exponents at rate ½: `c(2) = 3.17` (the
characteristic-zero distinct count is `≈ 3^{N/2}` up to a polynomial factor; the banked `3^{82}` is the mod-`r`-certified subfamily), `c(3) = 3.48`,
`c(4) = 3.17`, **`c(5) = 3.96`**, `c(6) ≥ 3.48`, `c(7) = 2.77`, `c(8) = 3.17`: **`c(a)` does not grow with `a`** as far as computed. The precise open
question on the attack side: *is there a row mechanism with `c(a) ≥ 0.991·a` for some `a ≥ 4`?* The size-only (Elias) attack reaches margin
`n/b` at `λ = b/2` (`c_Elias = ½` in this normalisation).

**The upper-bound frontier, parametric, all lines, all fields `[P]` (external).** Johnson: `δ_J(ρ) = 1 − √ρ − η` with `Λ_mca ≤ n·poly(1/η)`
(BCHKS25, Hab25), so an upper bound whenever `n·poly(1/η) ≤ 2^{b−λ}`. Beyond Johnson in characteristic 0 or `p > max(k − 1, B_∂)` (DKT, ePrint 2026/2056,
Thm 1.1/5.8, **`[D]` until the PDF is in `refs/`** — the abstract requires "sufficiently large characteristic"; the formula and counts rest on
a transcription): agreement `a₁(ρ) + η₁` with `a₁(ρ) = (3ρ + 2√(ρ(5−ρ)(2−ρ)))/(8 − ρ)` for `ρ ≥ 11 − 3√13`, exceptional count
`O_ρ(n²/η₁⁴)`, list `O_ρ(n/η₁²)`, `B_∂ = O_ρ(1/η₁)`; so `δ_1(ρ) = 1 − a₁(ρ)` is an upper bound whenever that count is `≤ 2^{b−λ}`. Above `δ_1(ρ)`
nothing field-free is known.

---

## 2. The count table, parametric

`Λ(N, a; ρ, F)`: lower bounds (attacks) and upper bounds, two readouts (MCA / list). Symbolic entries; instance values in §7.

| entry `(N, a)` | MCA lower bound | MCA upper bound | list lower bound |
|---|---|---|---|
| `(N, 1)` | trivial (`min(C(N, k+1), |F|)`) | — | antipodal unions, `C(N/2, ⌊(k+1)/2⌋)`-type (KKH26 C.7); product words one margin below the MCA frontier (O026 §175) |
| `(N, 2)` | antipodal-pair family `f₂(N, ρ)`: distinct values per sign class `449` at `N = 16`, `5 992 353 = 2^{22.51}` at `N = 32` `[T]`; `3^{N/2}/N ≤ f₂ ≤ (3^{N/2} + 1)/2 − 2^{N/2}` at rate ½ `[P]` (ratio to the upper bound `0.148 → 0.279`); general `ρ`: `f₂ ≤ Σ_{u ≡ y (2), u ≤ min(y, N−y)} C(N/2, u)2^u`, `y = (1−ρ)N − 2` `[D]`; transfer for `p ∉ E_fam` | — | `≥` the same |
| `(N, 3)` | Klein-four-group family: coefficient of the orbit generating function ⟦owed at general `ρ`⟧ `[C]` beyond the measured domains; distinctness mod `𝔭_p` heuristic | partial strata only (coset-union, linear-type) | |
| `(N, a ≥ 4)` | not examined | — | |
| `δ ≤ δ_J(ρ)` | — | field-free (Johnson) | — |
| `δ ≤ δ_1(ρ)` | — | DKT first order, count `O_ρ(n²/η⁴)` | — |

`δ*_mca(ρ, b, λ)` is the first `δ` from the top with no attacked entry at or above it and an upper bound for every line at it.

---

*The structured count in closed form (round note §189, harness `o026ux`).* Translation part `[P]`: `Λ_trans(N, a; ρ) = max_{M = 2^j ≤ k}
max([a ≤ M]·C(N/M, (1 − ρ)N/M − 1), [a ≤ 2M]·f₂(N/M, (1 − ρ)N/M − 2))`, exact against every small entry. All families `[D]`: a variational formula
over the translation, reflection and Klein families pulled back by `M`; it reproduces the rate-½ exponents and gives, at the other prize
rates, the predicted attack frontiers `(512, 5)` (rate ¼), `(256, 2)` (⅛), `(1024, 5)` (1/16); the instance numbers are in §7.

## 3. What the parametric form removes

* L1/L2/L3 and the margin table → one function `Λ(N, a; ρ, F)` with a lower and an upper bound per entry; L1 = the strong form of A; L2 = the
  orbit generating function; L3 = Statement 5.
* The list as a second problem → the same table one column over (`|Λ_list(RS[k+1], u)| = Σ_γ |Λ_list(RS[k], u + γx^k)|`, O026 §174(b)); what stays
  list-specific is "list upper bound at margin `a − 1` ⟸ CA upper bound of `RS[k − 1]` at margin `a`" (CS25 Thm 5.3), an entry of the neighbouring code.
* The instance-shaped stratifications (layers, pencil types, model vs true minor) → the symmetry group `H` and the class congruence.
* "At `r`" certificates → the one line `p ∉ E(N, a)`, with `r ∉ E` a finite check.
* Names → entries `(N, a; ρ)`, the five statements, corpus ids.

## 4. Style rules

1. Every statement carries `(N, a, ρ, b, λ)` explicitly and a place tag; a statement without them is bookkeeping.
2. From the general to the special: any linear code → any MDS code → RS on a 2-power subgroup domain → characteristic zero → all primes
   outside `E` → the instance (§7 only).
3. From the smallest domain up; computation checks a closed form, it is never the argument; no subfamily censuses as arguments.
4. One ring, one prime ideal, one induction, one exceptional set per entry.
5. Attacks before upper bounds: a lower bound that lowers the threshold gets its decisive computation within a day.
6. Reviewer gate and harness gate on everything, direction notes included.
7. **Terminology:** the body uses only the standard column of §8 — parity-check matrix, syndrome, dual distance / MDS, error-locator
   polynomial, correlated agreement, proximity gap, evaluation domain, rational normal curve / secant flat, Schur polynomial, torsion coset,
   cyclotomic unit; not rung, polygon, horizon, fold, carrier, pin, clique, cell, charge, pattern.
8. Lean: `terminal-lean` is per-entry at one `N` with leaves at two agreements; parametrise the entry `(N, a)`, formalise Statement 2 once, add
   the next margin's arm. `Proxigap/Challenges.lean`'s uniform predicates are a different, degenerate statement; the per-code statements are
   `Proxigap.Domain.IsMCADeltaStar` / `IsDeltaStar` and `Proxigap/PerCodeChallenge.lean`.

## 5. Immediate work (parametric deliverables)

1. The orbit generating functions per margin with `ρ` as a parameter, derived from the row identities and verified at `N = 16, 32` (lane A,
   banked for `a ≤ 8` at rate ½ in round note §177); the closed form `f₂(N, ρ)` of the antipodal-pair family with its box, hence `E_fam(N, ρ, b)` (lane C).
2. Conjecture A's refutation test at `N ≤ 64` in the explicit-constant form (lane T: done at `N = 16` for all sparse lines, Statement 4; `N = 32` monomial sweep unfinished); Conjectures B/B′ across all primes `≡ 1 (mod N)`
   up to `2·10^6` at `N = 16, 32` (lane C, done, Statement 5); the exact Klein-four-group count at `(64, 32, 3)` (lane X: the certificate
   count is exact, `3 865 732 032 = 2^{31.85}`, with no non-certificate and no degenerate leaf, so pin sufficiency is exhaustive `[T]`; the
   distinct count is exact, `|V| ≥ 1 686 268 908 = 2^{30.65}` `[T]` (distinct modulo `q₁`, hence in characteristic zero; round note §181,
   harness `o026up`), `2.29` certificates per challenge against `1.71` at `(32, 16, 3)` (`1760` certificates, `1030` distinct); the lower
   bound at `(128, 64, 3)` is now exact, `492.184·C₁ = 2^{68.521}` `[T]`; the verdict rule for `8193`: certificates per challenge at
   `n = 256` at most `2^{25.25}`, observed `+0.42` bits per doubling, `+12.0` needed — **the count does not refute `8193`**, the two
   remaining doublings are extrapolation `[D]`); the extension-graph
   tabulation and the Newton-polytope test of `A_pos` at `N = 16` (peer lanes K, L).
3. Bank: ~~the height lemma and `E_fam`~~ (done, §178, `o026um`; `E_lin` still `[D]`, its lists are not on file); the list version of Statement 2; the DKT frontier row; Statement 3½ in its
   MDS form; `\lemRowId`.
4. A2 for `H = μ_M ⋊ ⟨reflection⟩`; then `A_pos` by the Newton-polytope criterion; `A_spor` by census at `N = 32`.

## 6. What was general all along, what was forced, what is restored

Forced by the problem: Reed–Solomon enters only in Statement 3's identification of the secant flats with torsion points of the rational
normal curve (Statements 1–3½ hold for every MDS code); the quantifier over lines in the field half cannot be averaged away. Restored by
this note: the prime (→ `E`), the margin (→ `a`), the rate (→ `ρ` in every formula that has one; two owed), the target (→ `λ`), the polynomial
(→ the `2 × a` window per entry, general lines by Plücker), the stratification (→ `H` and the class congruence), the length (→ Statement 2
for attacks). Not restorable by writing: upper bounds for all lines above `δ_1(ρ)` — that is Conjecture A's strong form.

**The inductions the chain uses**, each general: in the margin (monotone; the tail of `a_max`, Statement 1); in the number of error points
(the one-point step, Statement 3½, rigidity); in the conductor (pull-back, Statement 2, attacks only); in the `(1 − ζ)`-adic level
(Frenkel's descent, Statement 4); in the field size (only through the allowance, Statement 5, with the two length regimes of §0).

---

## 7. The prize instance (the only section with numbers)

`ρ = ½`, `n = 2^{20}`, `F = F_r` (BLS12-381 scalar field), `b = 254.857`, `λ = 128`: allowance `2^{126.857}`; `b < 2λ + 1`, so the list
challenge is `m`-free. Regime (I). Units: `C₁ = C(127, 62) = 2^{123.13}`.

| entry | `δ` | deployed margin | MCA lower bound | MCA upper bound | list lower bound | status |
|---|---|---|---|---|---|---|
| `(256, 2)` | `0.4922` | `8192` | `3^{82} = 2^{129.97}` (pull-back of the line `X^{129} + εX^{255}, X^{128}` on `μ_{256}`); `E_fam ∩ [2^{252}, 2^{256})` of density `≤ 2^{−35.9}` (`s = 84`, `Q = 330`, `64·log₂330 = 535.44` bits, two primes per box vector, `2^{192.57}` boxes); `r ∉ E(g₀)` certified | — | `≥` the same | **attacked** `[P]`; refutes `terminal-lean` T4 |
| `(256, 3)` | `0.4883` | `12288` | Klein-four-group family **set count** `≥ 2^{143.08}/s` `[C]`; membership rule exact on 68 000 samples, no collisions, per-orbit law confirmed at `N = 128` `[M]`; exact counts at `n = 32, 64`: `1030` and `1 686 268 908 = 2^{30.65}` distinct challenges, `1.71` and `2.29` certificates per challenge `[T]` (§181, `o026up`), so `|V(256)| ≥ 2^{128}` needs at most `2^{25.25}` certificates per challenge at `n = 256` against `+0.42` bits per doubling observed `[D]`; **attacked at all but `2^{−91.5}` of admissible primes given the characteristic-zero count `[P \| count]` (§178, `o026um`); at `r` `[D]`** (ratio values, no feasible certificate) | partial strata at the deployed margin: coset-union `2.03·C₁`, linear-type incidences with two unpaired points (O026 "layer 2") `≤ 11.42·C₁` for `p ≥ 2^{254.64}`, `p ∉ E_lin` (density `≤ 2^{−139}`) | | **decisive, open** |
| `(256, a ≥ 4)` | `≤ 0.484375` | `≥ 16384` | not examined | — | | open |
| `(128, 3)` | `0.4766` | `24576` | `492.184·C₁(64) = 2^{68.521}` exact lower bound `[T]` | — | | below allowance `[T]` |
| `(512, 1)` | `0.498` | `2048` | trivial | — | `C(255, 128) = 2^{250.67}` | attacked (list) `[P]`; dominated by product words at margin 8191 |
| `δ ≤ 0.2929` | Johnson | — | — | field-free | — | **upper bound** `[P]` |
| `δ ≤ ≈ 0.31` | DKT first order | — | — | `a₁(½) = 0.6899`; scaled certificate: error `≈ 2^{−193}`, list `2^{30}` (lane I `[D]`) | — | **upper bound** (external) |

Reach of structured attacks at this instance (`c = 2a·h`, crossing with power-of-two rounding): `a = 2`: `N* = 256`, `+76` bits, margin `8192`;
`a = 3`: `N* = 256`, `+16.2` bits, margin `12 288` (if the set count holds *and* the values are distinct mod `𝔭_r`); `a = 4`: `N* = 512`, margin
`8192`; `a = 5`: `N* = 512` (at `256` the even family is `≈ 2^{98}`, 29 bits short), margin `10 240`, `δ = 0.4902`; `a = 6`: `512`, `12 288`;
`a = 7, 8`: `1024`. **The window `[0.4842, 0.4883]` (unrounded lower end `½ − 2/126.857 = 0.48423`; the deepest 2-power entry inside is `(256, 4)` at
`0.484375`) is conditional on every side:** its lower end on Conjectures A **and B** (through `c(a) ≤ 3.96` and the excess zeros) and the absence
of a new row mechanism; its upper end on the `(256, 3)` attack — at all but `2^{−91.5}` of admissible primes given the characteristic-zero count
`[P | count]`, at `r` `[D]`; none of its endpoints is asserted by a harness. **Unconditional today:
`0.31 ≤ δ*_mca < 0.4922`, and `0.31 ≤ δ*_list < 0.4922 + 2^{−20}` for every `m`.** Elias, size only: margin `4112`; KKH's list family after
rounding: `2048`. Toy-protocol reading (ABF26 §6): at `δ = 0.4922`, `t = 131` queries and `≈ 90 KiB`; at Johnson `t = 257`, `≈ 177 KiB`.

**The prize is not proved.** Proved: Statements 1–3½ (3 and 3½ for every MDS code), the instance entries marked `[P]`. Open: Statements 4–5.

---

## 8. Glossary — repository terms → standard terms (the body uses only the right-hand column)

| repository term | standard term |
|---|---|
| rung `a` (= gap + 1), "agreement `κ + a`" (round-note convention; NS1003 §65 counts window length) | **agreement margin** `a = t − k`, agreement `t = k + a`, radius `δ = 1 − ρ − a/N` |
| cell `(N, a)`, horizon ladder, count table | the **entry** `(N, a)` of the table of `Λ(N, a; ρ, F)` |
| answer point `δ*`, `a* = 8193` | **threshold radius** `δ*_C` (ABF26), deployed margin `a·n/N` |
| budget `B`, `ε*|F|` | **allowance** `ε*|F| = 2^{b−λ}` |
| safety / attack half | **upper bound** / **lower bound (attack)** (ABF26 §3.1, §4.2, §6.3) |
| census, certificate census, E0 | **count of bad challenges**; `ε_mca = max_ℓ #bad/|F|` |
| certificate, hole set `T` | **bad challenge** `γ` with its **agreement set** `S` and **error set** `T = μ_N ∖ S` |
| locator `V_T`, records `e_j` | **error-locator polynomial** `σ_T`, its coefficients the **elementary symmetric polynomials** `e_j(T)` |
| window, window minor | the **syndrome quotient** `V_T = F^{n−k}/col(H_T)` (dimension `a`); for coordinate planes its `2 × 2` minors in consecutive rows, which are **Schur polynomials** = **Vandermonde / DFT minors**; the true minor `D_n` is the margin-2 one |
| horizon, horizon polygon, level `N`, polygon | **subgroup domain** `μ_N`, the subcode `RS[F, μ_N, ρN]`; the points `ν(x)`, `x ∈ μ_N`, of the **rational normal curve** |
| fold, polyphase rows, sheets | **pull-back along the power map** `x ↦ x^P`; **polyphase components**; the **fibre** of the squaring map |
| carrier line `c(X)·U(X^M)`, carrier factor, one-class line, pencil | a line of the form `c(x)·U(x^M)` — the **pull-back** of a line on a subgroup domain times a **cofactor** `c` of degree `< M` (its roots are punctures); a line `u + γw` |
| clique layer, clique union | **coset-union** error sets (unions of fibres of `π`), the `μ_P`-invariant stratum |
| twist, singles, mirror pair, Klein orbit, mixed stratum, pin rule, charge, patterned family | **orbit family** `𝓕(H; intersections; class)` for `H ≤ Dih_N`: prescribed intersections with every `H`-orbit and one **class congruence** on `e_t = ±ζ^{ΣT}`; the **Klein-four-group family** |
| exact half / field half; accidents | **characteristic-zero zero set** `Z₀` / **excess zeros modulo** `𝔭_p` |
| the prime `𝔭_r`, (★′) | the **degree-one prime** `(r, ζ_N − ρ_r)` of `Z[ζ_N]`; **distinctness of signed-sum challenge values modulo `𝔭_r`** (a lattice certificate) |
| turns, 2-adic ladder | the **`(1 − ζ)`-adic filtration**; **Frenkel's descent** at order `2^k`; **Lucas's / Kummer's theorems** |
| subtorus criterion, special subtori | **torsion cosets** (Laurent's theorem; Newton-polytope criterion) |
| mass theorem | **first-moment (Markov) bound averaged over primes in a window**, per fixed line |
| conjugacy lever | **multi-place norm bound** |
| crystal prime | **generalised Fermat prime** `y^{N/2} + 1` |
| (H) | the conjectured **square-root bound on the excess zeros** modulo `𝔭_r`, over all error sets of the entry |
| (SP1), (SP2) | **Conjecture A** (structure), **Conjecture B / B′** (reduction / multiplicativity) |
| general-first | **from the general to the special** |
| window (again) | also: the **key-equation residual**, the syndrome modulo the `t`-secant flat; its Plücker coordinates `s_λ·V` (Macdonald I.3; Kac–Raina Lect. 6) |
| pull-back line (again) | a line in the **`μ_M`-invariant subcode** `RS[μ_{n/M}, k/M]`; components = **polyphase decomposition** (the FRI "fold") |
| bad challenge (again) | BCHKS25's **exceptional** `z`; warning: BCHKS25's `a` is the exceptional *count*, not our margin |
| coset union (again) | a **`μ_M`-periodic** set (Lam–Leung's "symmetric") |
