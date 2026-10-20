# The chain in five statements, parametric (2026-10-20)

Supersedes `notes/DIRECTION_HORIZON_LADDER_20261020.md` (same day). Standard terminology throughout; the glossary (§8) maps the
repository's own terms to it. Tags as in `AGENTS.md`: `[P]` proved, `[T]` computed exactly, `[M]` measured, `[C]` conjecture, `[D]`
derived reading, `[X]` retracted. **The prize is not proved.**

> **Revision log.** *Evening 1:* corrected after the reviewer lane's audit (true minor is the margin-2 cell; Statement 3 for pull-back
> lines with the general form separate; pull-back transports lower bounds only; patterned = orbit-type patterns + charge; explicit
> constants in Conjecture A; Conjecture B normalised by all error sets; MCA/list columns; `2^{68.52}`; `terminal-lean` leaves at 129/130;
> citations). *Evening 2:* **the body is now parametric** in the code class, the rate `ρ`, the subgroup domain `N`, the agreement margin
> `a`, the field size `b = log₂|F|`, and the target `ε* = 2^{−λ}`; every instance value lives only in §7. Two parametric formulas are
> owed (marked ⟦owed⟧): the size of the margin-2 pairing family at general rate, and the Klein generating function at general rate.
> *Evening 3:* canonical target `λ = b/2` and the two length regimes (§0); the maximal margin `a_max` (Statement 1); **Statement 3½**,
> the one-point step (quadratic extension, degenerate locus, the inductive form of Conjecture A); the reach at `λ = b/2`.
> *Evening 4:* the one-point step proved for every line (rigidity: three extensions make a higher-margin certificate; the base is
> Lam–Leung); `c := 2a·h` restored; the known row mechanisms, their rate-free pattern lists, the even family at `a = 5` with cyclotomic-unit
> values, and the bounded exponents `c(a) ∈ [2.8, 4]` (lane A); the instance frontier window `[0.4843, 0.4883]`.
> *Evening 5:* the subgroup mechanism as a general lemma (coset unions are certificates iff the window offset is `≡ 0 mod M`; the
> problem transports to the quotient circle; carrier lines, clique layer and fold recovered) and the reflection mechanism (mirror law);
> the fully degenerate locus corrected to "contained in" the coset unions.
> *Evening 6:* the reach lemma — a congruence controls at most two window positions of the second row, so a row-killing identity sustains
> an exponential family only up to margin 5, and `c(a) ≤ 3.96` for all `a` follows modulo two linear-algebra statements; Conjecture C
> (alphabet) replaced by it. *Evening 7:* step (ii) corrected (it is Conjecture A's inductive step, not Schwartz–Zippel); the
> row-killing identities classified as anti-symmetric components of symmetric words (one reflection or one translation per line) `[D]`.
> *Evening 8:* the slice lemma (no low-degree identities on the torsion slice, `N′ ≥ t′ + d + 1`) and the Flanders–Atkinson derivation of
> the strong clause in the subgroup case (a line pierced by all coset unions is a carrier line). *Evening 9 (reviewer):* rank-zero and
> second-row-nonzero caveats written in; Statement 3 needs all `C(a,2)` minors; the fully degenerate locus is at most one coset; the subgroup
> lemma's window and nonvanishing hypotheses and the `a > M` case (§392.3); the reach conclusion and the window retagged `[D]`/`[C]`; the
> subgroup single-row kill added to the classification; freeness hypothesis stated once. *Evening 10:* `\lemRowId` — the two row
> identities (reflection: anti-self-reciprocal syndrome with class twist; antipodal: geometric syndrome) proved via trace variables and
> the slice lemma; A2 reduced to λ-spans of patterned families; LaTeX short names for all statements.

---

## 0. Parameters, quantities, regimes

**Parameters.** A code class (an `F`-linear code `C ⊆ F^n`; from Statement 3 on, the Reed–Solomon code `RS[F, μ_N, k]` on the subgroup
domain `μ_N ⊂ F^×` of `N`-th roots of unity, `N` a power of two); the rate `ρ = k/N`; the **agreement margin** `a = t − k ≥ 1` where
`t = ⌈(1 − δ)N⌉` is the agreement, so that the radius is `δ = 1 − ρ − a/N` (the round note's "rung" convention, rung = gap + 1; NS1003
§65 counts window length — spine §8); the field `F` with `b = log₂|F|`, assumed to contain `μ_N`; the target error `ε* = 2^{−λ}`, so that
the **allowance** is `ε*|F| = 2^{b−λ}`; the interleaving `m`. The dihedral group of `μ_N` is `Dih_N`.

**Canonical target.** `λ = b/2`, i.e. `ε* = |F|^{−1/2}` and allowance `√|F|`: the square-root scale on every side (birthday scale for
collisions of challenge values, the Weil scale, the conjectured `√|X|` for excess zeros with `|X| ≈ |F|` at the horizon, and the paper's
own `2^{−128}` against `|F| < 2^{256}`). `λ` is kept in the formulas; the parametric prize is the function `δ*(ρ, b)` at `λ = b/2`.

**Regimes in the length.** For a fixed line every witness count is `≤ 2^n`, so if `b − λ ≥ n` the allowance exceeds every count and
`δ* = 1 − ρ − 1/n` trivially. The problem is non-trivial only for **`n ≫ b`**, and there the threshold is a horizon statement: the
crossing domain `N* ≈ (b − λ)/h` of Statement 5 is far smaller than `n`.

**Quantities** (ABF26 Def. 4.3 and Def. 2.8), both counts:

* `Λ_mca(N, a; ρ, F) := max_{u,w ∈ F^N} #{γ ∈ F : ∃ S ⊆ μ_N, |S| ≥ k + a, u + γw agrees with a codeword on S, (u, w) agrees with no pair
  of codewords on S}` — the maximal number of **bad challenges** of a line; `ε_mca(δ) = Λ_mca/|F|` exactly.
* `Λ_list(N, a; ρ, F, m) := max_f |{c ∈ C^{≡m} : c agrees with f on ≥ k + a positions}|` — the maximal list size of the `m`-interleaved code.

**The challenges, per code** (ABF26 p. 5; Lean: `Proxigap.Domain.IsMCADeltaStar`, `IsDeltaStar`, `Proxigap.PerCodeChallenge`):
`δ*_mca(C, ε*) := max{δ : Λ_mca ≤ 2^{b−λ}}` and `δ*_list(C, ε*, m) := max{δ : Λ_list ≤ 2^{b−λ}}`, maxima over the `1/N`-grid (Remark 4.2).

**Short names** (LaTeX macros for the statements): `\thmCount` (1), `\lemPullback` (2), `\lemWindow` (3), `\lemOnePoint` (3½),
`\conjStructure` (A), `\conjReduction` (B), `\conjMult` (B′), `\conjCoprime` (B″), `\conjGeneric` (G: the sporadic part of the induction
modulo `𝔭_p` is small); lemmas `\lemSubgroup`, `\lemMirror`, `\lemTwoPos`, `\lemReach`, `\lemSlice`, `\lemFlanders`, `\lemRowId` (A2), `\lemGapBase`
(Lam–Leung); sets `\Eatt`, `\Elin`, `\Ecell{N}{a}`; quantities `\Lmca`, `\Llist`, `\allow`. Paper's vocabulary: *lower bounds / attacks* and
*upper bounds* (not "safety"); *bad* challenge (Def. 4.3).

**Two regimes.** (I) `μ_N ⊂ F` with `F` a prime field, or any field in which the domain generates a large multiplicative subgroup — this
chain. (II) An extension field `F ⊃ B` with the domain inside the base field `B` — the regime of CS25's attack and of the paper's own
concrete instance; outside this chain, to be treated separately. Everything below is regime (I).

---

## 1. The five statements

### Statement 1 — the error is a count `[P, Lean]` ⟨any `F`-linear code, any `m`, any `ε*`⟩

`ε_mca(C, δ) = max_ℓ #bad(ℓ)/|F|`, no union bound, no square-root loss; on a line the bad challenges are distinct values, at most one per
agreement set (`M.bridge_census_is_error`, `TerminalLean.MCA.mcaBadCount_le_ncard_witness`). Monotone in `δ`: bad at margin `a` ⇒ bad
at every margin `≤ a` (`M.one_rung`); so each bad `γ` has a **maximal margin** `a_max(γ)` (the largest agreement of `u + γw` with a
codeword, minus `k`, over agreement sets without correlated agreement) and **`Λ_mca(N, a) = #{γ : a_max(γ) ≥ a}`** — a column of the
count table is the tail distribution of one integer-valued function on the bad set of the worst line. Interleaving leaves `ε_mca`
unchanged (Jo26 Thm 4.7). For the list: with `L₀ := ⌊2^{b−λ}⌋ + 1`, a
uniformly random projection `F^m → F` identifies two distinct interleaved codewords with probability `≤ 1/|F|`, so if `C(L₀, 2) < |F|` —
i.e. **`b < 2λ + 1`** up to rounding — then `Λ_list(C^{≡m}) ≤ 2^{b−λ} ⟺ Λ_list(C) ≤ 2^{b−λ}` for every `m` (O026 §174(a)). Outside that range
the interleaved list is a separate question (Lemma 2.10 of the paper).

### Statement 2 — attacks are monotone in the evaluation domain `[P]` ⟨any field with `μ_n ⊂ F`, any rate⟩

**Pull-back lemma** (round note §176, harness `o026uk`). Let `n = P·n′`, `k = P·k′`, `π: μ_n → μ_{n′}`, `x ↦ x^P`, `C = RS[F, μ_n, k]`,
`C′ = RS[F, μ_{n′}, k′]`. For a line `(U, W)` on `μ_{n′}`, its pull-back `(U∘π, W∘π)`, and any `S₂ ⊆ μ_{n′}` with `|S₂| ≥ k′`: agreement of
`U + γW` with `C′` on `S₂` ⟺ agreement of the pull-back with `C` on `π^{−1}(S₂)`; likewise joint agreement of the pair (the polyphase
components of a codeword agreeing with a fibre-constant word on `P` distinct points of `≥ k′` fibres vanish). Hence

> `Λ_mca(n, Pa; ρ, F) ≥ Λ_mca(n′, a; ρ, F)`, `Λ_list(n, Pa; ρ, F, m) ≥ Λ_list(n′, a; ρ, F, m)`, and the same inequalities for `ε_mca`, `ε_list`
> at equal `δ`; so **`δ*(RS[F, μ_n, ρn]) ≤ δ*(RS[F, μ_{n′}, ρn′])` for every `n′ | n`**: the threshold is non-increasing along the divisor
> lattice of the domain, and its value at `n` is set by the subgroup domain where the attack first crosses the allowance.

*Scope.* Lower bounds only. Safety must be stated for every line on `μ_n`; only pull-back (one-class) lines descend to subgroup domains
(framework §392.1/§394), each level leaving a pair-poor top stratum. The reduction of safety to subgroup domains is the strong form of
Conjecture A (the old L1). (The list version of the lemma is one line and is owed as a banked statement.)

### Statement 3 — one polynomial system per cell `[P]` for pull-back lines; general-line form ⟨any field with `μ_N ⊂ F`, any `ρ`, `a`⟩

Error set `T ⊆ μ_N` (complement of the agreement set, `|T| = N − k − a`), error-locator polynomial
`σ_T(x) = Π_{τ∈T}(1 − τx) = Σ_j (−1)^j e_j(T)x^j`. The challenge `γ` is bad with agreement set `μ_N ∖ T` iff the `2 × a` matrix of the line's
two syndromes multiplied by `σ_T` and read in the top `a` positions has rank **exactly one** (rank zero = correlated agreement).

* *Pull-back lines:* the syndromes reduce to elementary symmetric polynomials of `T` (complement identity `σ_Tσ_{T^c} = 1 − x^N`), so the
  condition is rank exactly one of a `2 × a` window of consecutive `e_j(T)`: **margin 2 — one minor; margin `a` — all `C(a, 2)` minors of the
  window vanish** (the `a − 1` consecutive minors alone do not suffice when an interior column vanishes: rows `(1,0,0), (0,0,1)` have rank 2),
  **and the second row is nonzero.** Each minor is a Schur polynomial `s_λ(T)` (dual Jacobi–Trudi), and `s_λ(T)·V(T) = det F_N[T, K]`, a minor of
  the `N`-point DFT matrix with a fixed column set `K` (an interval with holes whose positions are set by `(ρ, a)` and the window). The
  challenge value is a ratio of two such minors.
* *General lines:* the conditions read `Σ_{i<j} p_{ij}M_{ij}(T) = 0` with `M_{ij}` the `2 × 2` minors of the `a × (N − k)` matrix "multiply by
  `σ_T`, read the top `a` coefficients" and `p_{ij}` the Plücker coordinates of the line's syndrome plane (fold-clock §10.9).

Over `F_p` with `μ_N ⊂ F_p` let `𝔭_p = (p, ζ_N − ρ_p)` be the degree-one prime of `Z[ζ_N]` above `p`. For a line defined over `Z[ζ_N]`: `T`
carries a bad challenge over `F_p` ⟺ the conditions hold in `Z[ζ_N]/𝔭_p`; over every such field ⟺ they hold in `Z[ζ_N]`. So statements
about a fixed line are made in `Z[ζ_N]` and reduced; **the field enters only through one prime ideal.** The **characteristic-zero zero set**
`Z₀(line)` is field-independent; the **excess zeros** modulo `𝔭_p` are `Z(line) mod 𝔭_p ∖ Z₀(line)`. (For prime `N` and one-class lines
`Z₀ = ∅` — Chebotarev; for `N = 2^k` a column shape admits exact zeros iff it is non-uniform across the cosets of some divisor —
Alexeev–Cahill–Mixon 2012 Thm 9 `[D]` — and the shapes of margins `≥ 2` are such.)

### Statement 3½ — the one-point step: the induction on the number of error points `[P]` for pull-back lines, `[D]` in general ⟨any field with `μ_N ⊂ F`⟩

**For any line** (symbolic check 2026-10-20 evening, `[P]`, two lines): the window entries of `T₀ ∪ {x}` are `c_j(T₀) − x·c_{j−1}(T₀)`
(multiplying the syndromes by one more locator factor), so every `2 × 2` minor of the `2 × a` window is a **quadratic in `x`** whose
`x²`-coefficient is the same minor **one position down** and whose `x`-coefficient is the mixed minor. Hence a core `T₀` has **at most
two** points `x` for which the extended window has rank `≤ 1` (a certificate needs in addition rank exactly one with the second row
nonzero, which only lowers the count), or **all** of them; and all `C(a,2)` quadratics vanish identically iff the extended `2 × (a+1)` window of
`T₀` has rank `≤ 1` — i.e. **iff `T₀` is itself a certificate one margin up, or in correlated agreement (rank 0)**. *Rigidity: a core with
three extensions has an extended window of rank `≤ 1`.* For pull-back lines this is explicit: `D(T₀ ∪ {x}) = D(T₀) + x·A(T₀) + x²·B(T₀)` with `B`
the minor one position down and `A` the third minor of the `2 × 3` window (for the horizon window `A = e₂² − e₄`, `B = e₁e₂ − e₃`,
fold-clock §76). Iterating degeneracy down to position `0` forces the top gap `e₁ = … = e_{δ−1} = 0`, which Lam–Leung classifies
(`M.top_gap_forces_coset_union`) together with the geometric relation `e_{δj+r} = e_δ^j e_r` above the gap; the relations `e_{t+1} = e_{t+2} = e_{t+3} = 0` then force `δ | t`
(otherwise the locus is empty) and `e_{δj} = e_δ^j`, i.e. a quotient locator `(1 − e_δx)^{t/δ}` with distinct roots only for `t = δ`: the fully
degenerate locus is **at most a single coset**. The exponential families are degenerate only to bounded depth; what the gap theorem
supplies is the base case of the depth recursion — **the base of Conjecture A's induction is proved**, and its content is the bounded-depth
structure. Counting the zero set at size `t` over cores of size `t − 1`:

> `|Z₀(a)|_t ≤ 2·#{non-degenerate cores} + N·|Z₀(a+1)|_{t−1}`: the degenerate cores at margin `a` **are** the certificates at margin
> `a + 1`, so the recursion in the number of points and the recursion in the margin are the same recursion, and exponentially many
> certificates at `(a, t)` require exponentially many at `(a + 1, t − 1)` or an exponential sporadic part of degree `≤ 2` over its cores.

This is the induction that connects the margin to Statement 4: the degenerate locus is where the next equation holds identically,
which is what a symmetry provides (§80: the antipodal unions are the degenerate locus of the pair step `D(T ∪ {x, −x}) = D(T) − x²e₃ + x⁴e₁`).
Conjecture A in inductive form reads: *the degenerate cores at every size are patterned.* For general lines the same step holds
with the Plücker combination of minors (each minor quadratic in `x`, hence the combination too) `[D]`.

### Statement 4 — the characteristic-zero zero set is orbit-patterned `[C]`, provable by one induction ⟨0⟩, parametric in `(N, a, ρ)`

**Patterned family.** Fix `H ≤ Dih_N`; its orbits on `μ_N` fall into finitely many *types*. A **pattern list** assigns to each type a finite set
of allowed intersections `T ∩ O` up to the stabiliser; a **charge** is a homomorphism from the pattern choices to a finite abelian group
`G`. `𝓕(H, patterns, charge, g₀)` is the set of `T` with allowed intersections on every orbit and charge `g₀`; its size is a coefficient of
the **orbit generating function** `Π_O P_{type(O)}(y, χ)` extracted at the character `χ`, hence `≈ β^{N/|H|}` up to `|G|^{−1}·poly(N)`; the size
constraint `|T| = N − k − a` selects the `y`-degree, which is how `ρ` enters. Known instances: the pairing family (`H = {±1}`, patterns
`{∅, O}` with a sign, charge a congruence mod `N/2` — O026 §157(b)) and the Klein family (`H ≅ (Z/2)²`, patterns `∅` / reflection pair /
antipodal pair / full orbit, charge the signed-offset sum mod `N`; generating function `(1 + 3y + y²)^{N/4−1}` at rate ½ ⟦owed: general `ρ`⟧).

> **Conjecture A (structure), refutable form.** There are constants `c(a, ρ)` (expected `≤ a`) such that for every `N = 2^k` and every line
> over `Q(ζ_N)`, `|Z₀(line)| ≤ N^{c(a,ρ)}·max |𝓕|`, the maximum over patterned families inside `Z₀` of some pull-back line; and (strong form)
> every line with `|Z₀(line)| ≥ N^{−c(a,ρ)}·Λ_mca(N, a; ρ, Q(ζ_N))` is, up to a carrier factor, a pull-back line whose zero set is a union of
> patterned families. A refutation is one line at one `N` violating the inequality.

*The two generators of `Dih_N` as mechanisms.* **Subgroup mechanism `[P]`:** if `T` is a union of `μ_M`-cosets then `σ_T(x) = Π_c(1 − c^Mx^M)`
is a polynomial in `x^M`, so `e_j(T) = 0` unless `M | j` and `e_{Mm}(T) = e_m(T^M)`, the symmetric functions of the quotient set on
`μ_{N/M}`. For a window of width `a ≤ M` at row positions `p` and `p + δ`: if `δ ≢ 0 (mod M)` the two rows have disjoint supports and
coset unions give at most the single challenge `γ = 0`; if `δ ≡ 0 (mod M)` and the window contains a multiple of `M` (for `a ≤ M` at most one per row), each row has one
nonzero entry, in the same column, so **every coset union whose second-row entry `e_m(T^M)` is nonzero** is a certificate, with value a
ratio of two `e_m(T^M)` — the problem transported to the quotient circle; for `a > M` the aligned rows carry `⌈a/M⌉` entries each and the
condition is the quotient problem at margin `⌈a/M⌉` (framework §392.3). This is a consequence, for pull-back lines, of the banked
`M.carrier_line_ratio_characterisation` (spine item 18) and consistent with `M.rank_one_forces_carrier_times_envelope`; the clique layer
`C(N/M, t/M)` is its count, and the fold calculus and the pull-back lemma are the same recursion seen from its two ends (the
`μ₂`-invariant stratum of the pull-back is the fold). **Reflection mechanism:** if `T = κ/T` then `e_{t−j}(T) = e_t(T)·κ^{−j}·e_j(T)` (mirror law `[P]`), a palindromic
`e`-sequence up to a geometric factor; it does not by itself make a general window rank-one, but it kills one polyphase row of a line
that evaluates at a fixed point (round note §177.1, `A′(y) = 0` or `B′(y) = 0`), which is why reflection families are line-specific while
coset families are universal `[D]`. With a class congruence (the charge) these are, so far, the only sources of exponential families;
Conjecture A says they are the only ones.

*The reach lemma (why the exponents are bounded): two-position lemma `[P]`, reach `[D]`.* Standing hypothesis for this paragraph and the
classification below: the interior coefficients `e_i(T)` (resp. the half-coefficients on a κ-symmetric family) are algebraically free on the
family, so that "depends on `T` only through the end coefficients" has no cancellations — this freeness is part of step (i). On a patterned
family the rank-one condition must hold identically in the free pattern choices; a condition on the **interior** coefficients `e_i(T)` is a genuine equation and cuts the family exponentially, while a
condition on the **end** coefficients `e₀ = 1`, `e_t = ζ^{ΣT}`, `e₁`, `e_{t−1} = e_t·ē₁` is met by one congruence (the charge). **Two-position
lemma `[P]`:** for any word `w` and window of width `a ≤ t − 2`, at most two window positions `j` have `R(w;T)_j = Σ_i(−1)^ie_i(T)w̃_{j−i}`
depending on `T` only through the end coefficients (the dependence runs over `i ∈ {j − c : c ∈ supp w̃}`; confinement to `{0, 1, t−1, t}`
forces `j ∈ {c, c+1, c+t−1, c+t}`, of which a width-`a` window holds at most two). Hence: a symmetry that makes `R(u;T)` vanish identically on
all but every other position (the reflection identity on a polyphase-evaluation line) sustains an exponential family only if
`⌊a/2⌋ ≤ 2`, i.e. **`a ≤ 5`**, with alphabet the κ-symmetric and antipodally closed patterns at `a = 3` (six, five effective:
`P₃ = 1 + 3Y + Y²`) and the antipodally closed ones at `a = 5` (`B′ ≡ 0` forced: `P₅ = 1 + Y + Y²`), and nothing at `a = 4` beyond a bounded
zoo (the two controlled positions `{c, c+1}` have opposite parity) — round note §177's observations derived. The subgroup mechanism reaches
`a ≤ M` with two patterns per coset, `c ≤ 2`; pull-backs preserve `c`. Therefore, conditionally,
`c(a) ≤ max(2, 2·3·log₂6/4, 2·5·log₂3/4) = 3.96` for every margin — the hypothesis of the frontier window, which thereby stays `[C]` — provided `[D]`: (i) the only
row-killing identities a two-row line can carry are of this polyphase-reflection type, and (ii) the subfamily on which an extra interior
equation holds identically has a smaller alphabet. *(Correction, same evening: (ii) is not "one equation cuts exponentially" — by
Schwartz–Zippel one equation on a product family may cut only a constant fraction, and the value `0` can be popular, e.g. `e₁ ≡ 0` on
antipodal unions; (ii) is Conjecture A's inductive step one level down. So the reach lemma proves that beyond margin 5 a further interior
equation is required on the family, and the exponent drop is the induction.)*

*The strong clause in the subgroup case, by deduction `[P]` modulo one standard theorem.* **Slice lemma `[P]`:** a polynomial in `e₀, …, e_{t′}`
of degree `≤ d` in each root (a quadratic form in the `e`'s has `d = 2`) that vanishes on all `t′`-subsets of `μ_{N′}` vanishes identically,
provided `N′ ≥ t′ + d + 1` (fix all roots but one; the univariate polynomial of degree `≤ d` has `≥ N′ − t′ + 1 ≥ d + 1` admissible zeros;
induct; numerically: no quadratic identity for any `N′ ≥ t′ + 2` tested up to `N′ = 16`, one for `N′ = 2, t′ = 1`). Now let a 2-plane of words
`Π` be pierced by every union of `μ_M`-cosets of size `Mt′` with `N/M ≥ t′ + 2`. For coset unions the window map is `L_T = Σ_{m′} ±e_{m′}(T^M)·S_{Mm′}`
(window shifts by multiples of `M`), so the rank conditions are quadratic forms in `λ = e(T^M)`; by the slice lemma they vanish identically in
`λ`, so the **linear space** `{Σ_{m′}λ_{m′}S_{Mm′}|_Π}` consists of maps `Π → F^a` of rank `≤ 1`, and by Flanders–Atkinson (a linear space of
rank-`≤ 1` maps has a common image line or a common kernel) either a member of `Π` is killed by every shift — the `γ = 0` case, no family —
or every `v ∈ Π` restricted to each residue class mod `M` is a multiple of one pattern `ℓ` of length `a ≤ M`: **`Π = ℓ(x)·(pull-back of a 2-plane
along x ↦ x^M)`, a carrier line with carrier of degree `< a`.** This re-proves `M.rank_one_forces_carrier_times_envelope` parametrically and
shows the shape of the strong clause in general: a family whose parameters are Zariski-dense in a linear space, plus the rank-one-pencil theorem.

*`\lemRowId` — row identities are symmetries of the word's syndrome (A2), two cases proved.* Rows: with `û` the DFT of `u` and
`σ_T(x) = Σ_i λ_i x^i`, the key equation gives `R_j(u;T) = Σ_{i=0}^{t} λ_i(T)·û_{j+i}`, `j = k, …, k+a−1`; a row is **killed on a family `𝓕`** iff
the syndrome lies in the annihilator of `span{λ(T) : T ∈ 𝓕}` — so A2 is the computation of λ-spans of patterned families, field-free.
**Reflection `[P]`:** for `T = κ/T`, `σ_T = Π_h(1 + κx² − s_hx)` with trace variables `s_h = h + κ/h`; hence the mirror law `λ_{t−i} = μκ^{−i}λ_i`,
`μ = (−κ)^t/e_t`, and `λ_i = (−1)^ie_i(s) + (lower e's)` is triangular with unit diagonal, so `λ₀..λ_{⌊t/2⌋}` are linearly independent
multilinear polynomials in the `s_h`; by `\lemSlice` (`d = 1`, `N/2 ≥ t/2 + 2`) no linear relation among them holds on the family, and pairing
`i` with `t − i`: **row `j` is killed on the κ-symmetric `t`-sets of a class iff `û_{j+t−i} = −μ^{−1}κ^{i}û_{j+i}` for all `i`** — the syndrome
anti-self-reciprocal about the centre `j + t/2` with twist `κ`, the class entering through `μ` (the charge). **Antipodal pairs `[P]`:**
`R_j(u; T∪{±τ}) = R_j(u;T) − τ²R_{j+2}(u;T)`, so pairs act by the scalar `(1 − τ²y)` on every `T` iff `û_{m+2} = y·û_m` on the window — a
geometric syndrome, an evaluation-type word. The Klein line is a word carrying both (lane A's (α), (β) derived); two killed rows with
different centres compose to a twisted periodicity; so every row identity is an element of the twisted dihedral symmetry group of the
syndrome sequence `[D]` until the λ-spans of the remaining pattern types are computed (next: the mixed Klein family's span as products
of per-orbit spans, and that its annihilator is generated by the two identities above).

*Classification of row-killing identities `[D]` (earlier sketch, superseded by `\lemRowId` above).* On a κ-symmetric set the mirror law pairs `e_i` with `e_{t−i} = e_t κ^{−i} e_i`, so a
window row reads `R(u)_j = Σ_{i<t/2} e_i·[(−1)^i ũ_{j−i} + (−1)^{t−i} e_t κ^{−i} ũ_{j−t+i}]` + middle term; with the half-coefficients free on
the family the row vanishes identically iff every bracket does: **the syndrome `ũ` is self-reciprocal about the centre `j − t/2` with the
class `e_t` as twist** — the word carries the reflection, and the class enters (the charge). A second killed row needs a second centre,
and self-reciprocity about two centres is a translation symmetry — the subgroup mechanism. So the row-killing identities are the
anti-symmetric components of words symmetric under the group that patterns the family: *the symmetry of a certificate family is the
symmetry of its line*, and two rows admit one reflection or one translation, not two independent reflections; the third way to kill a row is the subgroup
mechanism on that row alone (its window positions avoiding the multiples of `M`, the `δ ≢ 0` case of the subgroup lemma). Proving this (the
freeness of the half-coefficients on the family, and that no other identity type exists) is step (i).

*Proof engine (one induction) `[D]`.* Frenkel's proof of Chebotarev reduces modulo the ramified prime `(1 − ζ)` and descends
`(1 − ζ)`-adically, using that a polynomial of degree `< N` over the residue field has fewer roots at a nonzero point than nonzero
coefficients. At `N = 2^k` the residue field is `F_2` and the lemma fails for polynomials in `x²` — the Frobenius square, the pull-back of
Statement 2 — with Lucas's theorem (`(1 + x)^m` has `2^{s₂(m)}` nonzero coefficients; `M.digital_theorem`) as the replacement. Reading `[C]`:
`Z₀` is the set of configurations passing every level of the descent, so Conjecture A is to be proved by **one induction on `k`** through
the `(1 − ζ)`-adic filtration, with Laurent's theorem for the structure (torsion points on a hypersurface lie on finitely many torsion
cosets), the torsion-coset criterion (fold-clock §83) classifying the positive-dimensional cosets as orbit families, and the sporadic
zeros (dimension-one cosets, §85.3) as base case — replacing the separate lemmas now in the repository. The warning: sporadic zeros
without symmetry exist (§82's zoo); if they grow exponentially in `N` the first clause fails and only the "maximum" clause can survive.

### Statement 5 — reduction modulo `𝔭_p` adds no more than an explicit exceptional set allows `[P]` for signed-sum families and two safety strata, `[C]` in general ⟨all `p ≡ 1 (mod N)` outside `E`⟩

**The height lemma (general form) `[P]`.** Let `α ∈ Z[ζ_N] ∖ 0` have power-basis coefficient vector of squared Euclidean norm `≤ Q`. The
power basis is trace-orthogonal, so `Σ_σ |σ(α)|² = (N/2)·‖α‖²`, and by AM–GM `|N(α)|^{2/(N/2)} ≤ ‖α‖²`, i.e. **`log₂|N(α)| ≤ (N/4)·log₂Q`**.
Distinct degree-one primes containing `α` have coprime norms dividing `N(α)`, so `α` lies in at most `(N/4)·log₂Q / b` of them with `≥ b`
bits. Consequently, for a family of challenge values that are signed sums of roots of unity on `s` positions with coefficients `|·| ≤ h`
(differences in a box of size `≤ (4h + 1)^s`, `Q ≤ 4h²s`):

> `|E_fam ∩ [2^b, 2^{b+1})| ≤ (4h + 1)^s · (N/4)·log₂(4h²s)/b`, to be compared with the number of primes `≡ 1 (mod N)` in the octave
> (`≈ 2^b/(φ(N)·b·ln 2)`, PNT in progressions `[D]`); **outside `E_fam` the family's values are pairwise distinct modulo every `𝔭_p` for every
> identification of `ζ_N`**; at a named prime the distinctness for one identification is a finite lattice certificate.

*Consequences.* (i) **Attack transfer.** Any family of `|𝓕|` signed-sum challenge values at cell `(N, a)` gives
`Λ_mca(N, a; ρ, F_p) ≥ |𝓕|` for all `p ∉ E_fam`, hence an attack at `δ = 1 − ρ − a/N` whenever `|𝓕| ≥ 2^{b−λ}`. The pairing family at
margin 2 is of this type (`γ = e₁(Y)`); the Klein family is **not** (its value is a chord-product ratio), and its `E` is not derived.
(ii) **Safety strata whose only field input is a finite list** of characteristic-zero nonzero elements of bounded height transfer by the
same lemma (`E_lin` for the linear-type layer-2 carrier stratum; `E = ∅` for the coordinate line's multi-place norm bound, which holds from a
margin `a_cert(n, b) ≈ n·log₂(n/2)/(2b)`). (iii) **Excess zeros, per line.** For a one-class line at the horizon level, Markov over the
primes in a window bounds the excess zeros for all but a fraction `≈ 2^{−(b−λ) + (first moment)}` of admissible primes
(`M.mass_theorem_horizon_average`) — per line, hence evidence only.

> **Conjecture B (reduction).** For every cell `(N, a)` and every line of Conjecture A's strong form, the excess zeros modulo `𝔭_p` number at
> most `√|X|`, `X` the set of all error sets of the cell, for every `p ∉ E(N, a)` with `E` explicit. **Conjecture B′ (multiplicativity):** on a
> patterned family the minors factor over the orbits into local factors of bounded height (prototype: the arc closed form, fold-clock
> §80, a product of `q`-integers with 2-power norm), so a minor lies in `𝔭_p` only when one of finitely many small algebraic integers does,
> and `E` is a finite explicit list.

**The reach of structured attacks (parametric corollary of 2 + 5(i)).** Write a family's size at cell `(N, a)` as `2^{h(a,ρ)·N}` (if the
limit exists; Conjecture A says it is a growth constant of an orbit generating function). It crosses the allowance at
`N* = (b − λ)/h(a, ρ)`, rounded **up to a power of two**, and by Statement 2 attacks the deployed code at margin `a·n/N*`, i.e. radius

> `δ_attack(a) = 1 − ρ − a/N*`, `N* = 2^{⌈log₂((b−λ)/h(a,ρ))⌉}`; without the rounding, `δ_attack(a) = 1 − ρ − c(a, ρ)/(2(b − λ))` with
> **`c(a, ρ) := 2a·h(a, ρ)`**; at the canonical target `λ = b/2`: **`δ_attack(a) = 1 − ρ − c(a, ρ)/b`**.

**The known mechanisms and their exponents (lane A, 2026-10-20 evening; formulas `[P]` as row algebra, counts `[T]` at `N = 16, 32, 64`
at two primes, growth constants `[D]`).** On the subgroup domain the families come from identities between the rows of the
syndrome window: *record rows* (two-term lines: a top gap plus one class congruence; certificates are the `μ_M`-periodic sets of a
class, `γ = ±e_M(T)`, at rate ½ only at `a = 2M`) and *polyphase rows* (the level-2 line: reflection `T = κ/T`, the antipodal scalar
`(y − x²)`, evenness; what survives is one class congruence — the charge). The pattern lists are **rate-free**; `ρ` enters only through
the extracted degree: `h(a, ρ) = ¼·log₂ min_{Y>0} P_a(Y)/Y^{2(1−ρ)}`. Per-orbit polynomials: `a = 2`: `3^{N/2}` per class (`h = ½log₂3`
for `ρ ∈ [⅓, ⅔]`); `a = 3`: `P₃ = 1 + 3Y + Y²` with the charge; `a = 5` (new, the *even family*: antipodally closed sets containing the hole
pair, with the class congruence): `P₅ = 1 + Y + Y²`, and its challenge value is a **product of cyclotomic units** `(1 − ζ^{odd})` up to a
root of unity — norm a power of two — so Conjecture B′ holds on it with no exceptional prime; `a = 4`: a bounded zoo plus the
pull-back of `a = 2`; `a = 6`: the pull-back of `a = 3`. Exponents `c = 2a·h` at rate ½: `c(2) = 3.17` (the characteristic-zero family is
`3^{128}/class ≈ 2^{194.9}` at `N = 256`; the banked `3^{82}` is the mod-`r`-certified subfamily), `c(3) = 3.48`, `c(4) = 3.17`,
**`c(5) = 3.96`**, `c(6) ≥ 3.48`, `c(7) = 2.77`, `c(8) = 3.17`: **`c(a)` does not grow with `a`**, it sits in `[2.8, 4]` for every known
mechanism. The even family survives at margins 3 and 5 only, by a row-position count — the first indication of a proof that the
polyphase mechanism caps. The open attack-side question is now precise: *is there a row mechanism with `c(a) ≥ 0.991·a` for some
`a ≥ 4`?* With `c ≤ 4`, no structured attack reaches below `1 − ρ − 4/b` (unrounded): the threshold is confined to a window of width
`≈ 4/b` above that.

The size-only (Elias) attack has `c = ρ`-independent `1·(…)`: it reaches margin `n/b` at `λ = b/2`, i.e. `c_Elias = ½` in this normalisation.
The threshold is `δ* ≤ min_a δ_attack(a)`; whether `c(a, ρ)` grows with `a`, peaks, or saturates is the open parametric question.

**The safety frontier, parametric, all lines, all fields `[P]` (external).** Johnson: `δ_J(ρ) = 1 − √ρ − η` with `Λ_mca ≤ n·poly(1/η)` (BCHKS25,
Hab25), so safe whenever `n·poly(1/η) ≤ 2^{b−λ}`. Beyond Johnson at every characteristic (DKT, ePrint 2026/2056, Thm 1.1/5.8): agreement
`a₁(ρ) + η₁` with `a₁(ρ) = (3ρ + 2√(ρ(5−ρ)(2−ρ)))/(8 − ρ)` for `ρ ≥ 11 − 3√13`, exceptional count `O_ρ(n²/η₁⁴)`, list `O_ρ(n/η₁²)`, under
`p > max(k − 1, O_ρ(1/η₁))`; so `δ_1(ρ) = 1 − a₁(ρ)` is safe whenever that count is `≤ 2^{b−λ}`. Above `δ_1(ρ)` nothing field-free is known.

---

## 2. The count table, parametric

`Λ(N, a; ρ, F)`, lower bounds (attacks) and upper bounds (safety), two readouts (MCA / list). Symbolic entries; instance values in §7.

| cell | MCA lower bound | MCA upper bound | list lower bound |
|---|---|---|---|
| `(N, 1)` | trivial (`min(C(N, k+1), |F|)`) | — | antipodal unions, `C(N/2, ⌊(k+1)/2⌋)`-type (KKH26 C.7); product words one margin below the MCA frontier (O026 §175) |
| `(N, 2)` | pairing family `f₂(N, ρ)` ⟦owed: closed form in `(N, ρ)`; at rate ½ it is `3^{N/2 − O(log N)}`, with a certified-distinct subfamily set by the box⟧, transfer for `p ∉ E_fam` | — | `≥` the same |
| `(N, 3)` | Klein family: coefficient of the orbit generating function ⟦owed at general `ρ`⟧ `[C]` beyond the measured domains | partial strata only (coset-union, linear-type) | |
| `(N, a ≥ 4)` | not examined | — | |
| `δ ≤ δ_J(ρ)` | — | field-free (Johnson) | — |
| `δ ≤ δ_1(ρ)` | — | DKT first order, count `O_ρ(n²/η⁴)` | — |

`δ*_mca(ρ, b, λ)` is the first `δ` from the top with no attacked cell at or above it and a safety bound for every line at it.

---

## 3. What the parametric form removes

* L1/L2/L3 and the margin table → one function `Λ(N, a; ρ, F)` with a lower and an upper bound per cell; L1 = the strong form of A;
  L2 = the orbit generating function; L3 = Statement 5.
* The list as a second problem → the same table one column over (`|Λ_list(RS[k+1], u)| = Σ_γ |Λ_list(RS[k], u + γx^k)|`, O026 §174(b)); what
  stays list-specific is "list safety at margin `a − 1` ⟸ CA safety of `RS[k − 1]` at margin `a`" (CS25 Thm 5.3), a cell of the neighbouring code.
* The instance-shaped stratifications (layers, pencil types, model vs true minor) → the symmetry group `H` and the charge.
* "At `r`" certificates → the one line `p ∉ E(N, a)`, with `r ∉ E` a finite check.
* Names → cells `(N, a; ρ)`, the five statements, corpus ids.

## 4. Style rules

1. Every statement carries `(N, a, ρ, b, λ)` explicitly and a place tag ⟨any⟩ / ⟨0⟩ / ⟨`p ∉ E`⟩ / ⟨instance⟩; a statement without them is bookkeeping.
2. From the general to the special: any linear code → RS on a 2-power subgroup → characteristic zero → all primes outside `E` → the instance (§7 only).
3. From the smallest domain up; computation checks a closed form, it is never the argument.
4. One ring, one prime ideal, one induction, one exceptional set per cell.
5. Attacks before safety: a lower bound that lowers the threshold gets its decisive computation within a day.
6. Reviewer gate and harness gate on everything, direction notes included.
7. Lean: `terminal-lean` is per-cell at one `N` with leaves at two agreements; parametrise the cell `(N, a)`, formalise Statement 2 once, add
   the next margin's arm. `Proxigap/Challenges.lean`'s uniform predicates are a different, degenerate statement; the per-code statements are
   `Proxigap.Domain.IsMCADeltaStar` / `IsDeltaStar` and `Proxigap/PerCodeChallenge.lean`.

## 5. Immediate work (parametric deliverables)

1. The orbit generating functions per margin `a = 2, 3, 4, 5`, with `ρ` as a parameter, derived from the window equations and verified at
   `N = 16, 32` (lane A); the closed form `f₂(N, ρ)` of the pairing family with its box, hence `E_fam(N, ρ, b)` (lane C).
2. Conjecture A's refutation test at `N ≤ 64` in the explicit-constant form (lane T, running); Conjecture B/B′ across all primes `≡ 1 (mod N)`
   up to `2·10^6` at `N = 16, 32` (lane C, running); the exact Klein count at `(64, 32, 3)` (lane X, running).
3. Bank: the height lemma and `E_fam`, `E_lin` with a harness; the list version of Statement 2; the DKT frontier row.
4. Then the induction for Conjecture A.

## 6. What was general all along, what was forced, what is restored

Forced by the problem: RS enters at Newton on the interval window (first characteristic-zero step); the field half's quantifier over
lines cannot be averaged away. Restored by this note: the prime (→ `E`), the margin (→ `a`), the rate (→ `ρ` in every formula that has
one; two owed), the target (→ `λ`), the polynomial (→ the `2 × a` window per cell, general lines by Plücker), the stratification (→ `H`
and the charge), the length (→ Statement 2 for attacks). Not restorable by writing: safety for all lines above `δ_1(ρ)` — that is
Conjecture A's strong form.

**The inductions the chain uses**, each general: in the margin (monotone; the tail of `a_max`, Statement 1); in the number of error
points (the one-point quadratic step and its degenerate locus, Statement 3½); in the conductor (pull-back, Statement 2, attacks only);
in the `(1 − ζ)`-adic level (Frenkel's descent, Statement 4); in the field size (only through the allowance, Statement 5, with the two
length regimes of §0).

---

## 7. The prize instance (the only section with numbers)

`ρ = ½`, `n = 2^{20}`, `F = F_r` (BLS12-381 scalar field), `b = 254.857`, `λ = 128`: allowance `2^{126.857}`; `b < 2λ + 1`, so the list
challenge is `m`-free. Regime (I). Units: `C₁ = C(127, 62) = 2^{123.13}`.

| cell | `δ` | deployed margin | MCA lower bound | MCA upper bound | list lower bound | status |
|---|---|---|---|---|---|---|
| `(256, 2)` | `0.4922` | `8192` | `3^{82} = 2^{129.97}` (pull-back of the 256-gon line `X^{129} + εX^{255}, X^{128}`); `E_fam ∩ [2^{252}, 2^{256})` of density `≤ 2^{−35.9}` (`s = 84`, `Q = 330`, `64·log₂330 = 535.44` bits, two primes per box vector, `2^{192.57}` boxes); `r ∉ E(g₀)` certified | — | `≥` the same | **attacked** `[P]`; refutes `terminal-lean` T4 |
| `(256, 3)` | `0.4883` | `12288` | Klein family `≥ 2^{143.08}/s` `[C]`; membership rule exact on 68 000 samples, no collisions, per-orbit law confirmed at `N = 128` `[M]`; exact count at `N = 64` running | partial strata at the deployed margin: coset-union `2.03·C₁`, linear-type layer 2 `≤ 11.42·C₁` for `p ≥ 2^{254.64}`, `p ∉ E_lin` (density `≤ 2^{−139}`) | | **decisive, open** |
| `(256, a ≥ 4)` | `≤ 0.4844` | `≥ 16384` | not examined | — | | open |
| `(128, 3)` | `0.4766` | `24576` | `≈ 492·C₁(64) = 2^{68.52}` | — | | below allowance `[T]`/`[M]` |
| `(512, 1)` | `0.498` | `2048` | trivial | — | `C(255, 128) = 2^{250.67}` | attacked (list) `[P]`; dominated by product words at margin 8191 |
| `δ ≤ 0.2929` | Johnson | — | — | field-free | — | **safe** `[P]` |
| `δ ≤ ≈ 0.31` | DKT first order | — | — | `a₁(½) = 0.6899`; scaled certificate: error `≈ 2^{−193}`, list `2^{30}` (lane I `[D]`) | — | **safe** (external) |

Reach of structured attacks at this instance (`c = 2a·h`, crossing with power-of-two rounding): `a = 2`: `N* = 256`, `+76` bits, margin
`8192`; `a = 3`: `N* = 256`, `+16.2` bits, margin `12 288` (if the Klein count holds); `a = 4`: `N* = 512`, margin `8192`; `a = 5`: `N* = 512`
(at `256` the even family is `≈ 2^{98}`, 29 bits short), margin `10 240`, `δ = 0.4902`; `a = 6`: `512`, `12 288`; `a = 7, 8`: `1024`. The
structured frontier is `(256, 3)`; deeper needs `Λ(256, a) ≥ 2^{126.86}` for some `a ≥ 4`, and every known family is `≈ 30` bits short
there. With `c ≤ 4` the attack side cannot reach below `≈ 0.4843` (margin `16 384`): **the threshold lies in `[0.4843, 0.4883]` unless a
new row mechanism exists** (and `(256, 3)` holds). Elias, size only: margin `4112`; KKH's list family after rounding: `2048`. Brackets today: `0.2929 ≤ δ*_mca < 0.4922` proved,
`≤ 0.4883` if `(256, 3)` holds; `0.2929 ≤ δ*_list < 0.4922 + 2^{−20}` for every `m`. Toy-protocol reading (ABF26 §6): at `δ = 0.4922`,
`t = 131` queries and `≈ 90 KiB`; at Johnson `t = 257`, `≈ 177 KiB`.

**The prize is not proved.** Proved: Statements 1–2, Statement 3 for pull-back lines, the instance cells marked `[P]`. Open: Statements 4–5.

---

## 8. Glossary — repository terms → standard terms

| repository term | standard term used here |
|---|---|
| rung `a` (= gap + 1), "agreement `κ + a`" (round-note convention; NS1003 §65 counts window length) | **agreement margin** `a = t − k`, agreement `t = k + a`, radius `δ = 1 − ρ − a/N` |
| answer point `δ*`, `a* = 8193` | **threshold radius** `δ*_C` (ABF26), deployed margin `a·n/N` |
| budget `B`, `ε*|F|` | **allowance** `ε*|F| = 2^{b−λ}` |
| census, certificate census, E0 | **count of bad challenges**; `ε_mca = max_ℓ #bad/|F|` |
| certificate, hole set `T` | **bad challenge** `γ` with its **agreement set** `S` and **error set** `T = μ_N ∖ S` |
| locator `V_T`, records `e_j` | **error-locator polynomial** `σ_T`, **elementary symmetric polynomials** `e_j(T)` |
| window, window minor; model/true minor | **syndrome window** (the line's syndromes against `σ_T`); for pull-back lines **Schur polynomials** = **DFT minors** `F_N[T, K]`; the true minor `D_n` is the margin-2 one-class minor, the model minor is not the prize's |
| horizon, horizon polygon, level `N` | **subgroup domain** `μ_N`, the subcode `RS[F, μ_N, ρN]` |
| fold, polyphase rows, sheets | **pull-back along the power map** `x ↦ x^P`; **polyphase components**; the **fibre** of the squaring map |
| carrier line `c(X)·U(X^M)`, one-class line, pencil | **pull-back line** times a **carrier factor** `c(X)` (`deg c < M`, its roots are punctures); a line `u + γw` |
| clique layer, clique union | **coset-union error sets** (unions of fibres of `π`) |
| twist, singles, mirror pair, Klein orbit, mixed stratum, pin rule | **`H`-patterned** error sets with a **charge**; the Klein family; its pin = the charge |
| exact half / field half; accidents | **characteristic-zero zero set** `Z₀` / **excess zeros modulo** `𝔭_p` |
| the prime `𝔭_r`, (★′) | the **degree-one prime** `(r, ζ_N − ρ_r)`; **distinctness of signed-sum challenge values modulo `𝔭_r`** (a lattice certificate) |
| turns, 2-adic ladder | the **`(1 − ζ)`-adic filtration**; **Frenkel's descent** at order `2^k`; **Lucas's / Kummer's theorems** |
| subtorus criterion, special subtori | **torsion cosets** (Laurent's theorem) |
| mass theorem | **first-moment (Markov) bound averaged over primes in a window**, per fixed line |
| conjugacy lever | **multi-place norm bound** |
| crystal prime | **generalised Fermat prime** `y^{N/2} + 1` |
| (H) | the conjectured **square-root bound on the excess zeros** modulo `𝔭_r`, over all error sets of the cell |
| (SP1), (SP2) | **Conjecture A** (structure), **Conjecture B / B′** (reduction / multiplicativity) |
| horizon ladder | the **count table** `Λ(N, a; ρ, F)` |
| general-first | **from the general to the special** |
