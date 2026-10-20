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

## 4. What is proved, in this language

| piece | statement | status |
|---|---|---|
| translation | bad challenges ⟺ Waring decompositions on `D` (Sylvester) ⟺ divisors of `P_D` on the catalecticant locus | `[P]` classical |
| rigidity | the locus meets each line `{(z − x)σ_{T₀}}` in `≤ 2` points or contains it; every linear code with `d(C) ≥ t+3` | `[P]` (§183(a)) |
| pull-back / coset divisors | divisors in `F[z^M]` on the locus ⟺ the quotient problem; Littlewood's `M`-quotient theorem for their Schur values | `[P]` |
| positive-dimensional families | torsion cosets in the locus must tie coordinates (initial-form theorem); closed criteria for antipodal and coset cosets | `[P]` (§179); (M2) open |
| strong clause at density one | a pencil whose locus contains every coset-union divisor is a pull-back pencil (slice lemma + rank-≤1 subspaces) | `[P]`; Statement S open |
| attack | families of size `≥ 2^{b−λ}` give `δ* ≤ 1 − ρ − a/N*`; transfer of values to all primes outside an explicit set; certificates at named primes | `[P]` (§176, §180, `(256, 2)` at `r`) |
| reduction, averaged | for a fixed pencil over `Z[ζ_N]`, excess divisors are within the bound at all but an explicit fraction of primes; second moment: near pairs and orbits | `[P]` (Statement 5(iii), `M.mass_theorem_horizon_average`; §183) |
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
