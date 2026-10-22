# THE CONDITIONAL THEOREM AND THE UNCONDITIONAL ATTACK: THE CLOSING SHAPE (2026-10-22)

Deliverable note. It assembles, with status tags, the one theorem the campaign can state in full: the proximity-gap threshold of Reed–Solomon
codes on `μ_N` over `F_p`, conditional on a single line-free hypothesis, together with the unconditional attack that shows the threshold is
tight on one side, and the regimes in which the hypothesis is proved. Everything cited is banked: round note `notes/PRIZE_PROOF_O026_20260902.md`
(§187–§225), `notes/APOLAR_FORM_20261020.md` §3¾, `notes/FOLD_UNFOLD_TOWER_20261021.md`, `notes/SPECTRAL_TOWER_20261021.md`, corpus
`M.mca_bounded_by_gapped_set_count`. Parametric in `(N = 2^n, ρ, δ, b = log₂ p, λ)`, `g = 1 − ρ − δ`, `a = gN`, `t = δN`, `h` the window length.

## 1. Objects

- **Line.** `u + γw`, `u, w ∈ F_p^{μ_N}`, code `RS_k(μ_N)`, `k = ρN`. A `t`-set `T` is bad at `γ` iff `u + γw` agrees with a codeword off `T`; the
  gap statement is `ε(δ) := Pr_γ[∃ T bad at γ] ≤ 2^{−λ}`, and `δ*(ρ, b, λ)` is the largest `δ` for which it holds for every line.
- **Line-free count.** `N(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_1(A) = ⋯ = p_h(A) = 0 in F_p}`: `j`-subsets whose indicator has a Fourier gap on `[1, h]`.
- **Structured families.** Subgroups `G ≤ Aff(Z/N)` (translations, antipode, reflection, Klein) with base margin `b_G` and orbit alphabet `P_G(Y)`;
  exponent `h_G(ρ) = |G|^{−1} min_Y log₂ P_G(Y)/Y^{s_G(ρ)}`, `c(a, ρ) = 2 b_G h_G(ρ)` at `a = b_G 2^j`, `c*(ρ) = max_G 2 b_G h_G(ρ)` (round note §189,
  fold note §4). Values at `ρ = ½`: translation `2.00` (`= 2H(ρ)`), antipode `3.17`, Klein-even `3.96 = c*(½)`.

## 2. Proved inputs `[P]`

1. **Tube reduction** (corpus `M.mca_bounded_by_gapped_set_count`, PROOFCHAIN 08-13 step 0): `ε(δ) ≤ poly(N)·max_j N(p; N, j, h)`, `h ≈ a`.
2. **Count law** (fold note §0.2): on a random line each `T` is bad with probability `p^{−(a−1)}(1 + O(1/p))`; the counting threshold is
   `a_c b = N H(δ) + λ`, i.e. `g_c ≈ (H(δ) + λ/N)/b`.
3. **Shell law / fold recursion** (spectral note §2, round note §215–§216): `N(p; N, j, h)` decomposes exactly by fold depth; the `μ_{2^v}`-closed
   sets are bad with probability `p^{−⌊h/2^v⌋}` and are the structured families seen line-free.
4. **Structured lower bound** (round note §189(a) with its gate addendum): the translation family gives, for `a ≤ M = 2^j ≤ k`, at least
   `C(N/M, (1−ρ)N/M − 1)` bad sets of a pull-back line, hence `log₂ L ≥ (N/a)·H(ρ)·(1 − o(1))`, i.e. `c ≥ 2H(ρ)`; distinct challenges are checked
   exactly at small conductors `[T]` and asymptotically assumed `[D]`. The richer alphabets (antipode, Klein) give `c* = 3.96` at `ρ = ½` `[T]` at
   small `N`, `[D]` asymptotically.
5. **Pair law** (fold note §4¾): two sets are window-independent iff they overlap in at most `t − a` points; Johnson `(1−δ)² = ρ` is where the typical
   pair becomes dependent; the pair structure is field-free (resultants of locators have 2-power norm). Below Johnson the gap holds unconditionally.
6. **Characteristic zero** (spectral note §5½, §5.99): every integer-valued function on `μ_N` with a Fourier gap on `[1, h]` is `μ_{2^{⌊log₂ h⌋+1}}`-
   invariant; over `C` the only bad sets are the fold-closed ones; every modular excess is an accident.

## 3. The hypothesis

**(H) Line-free B at every level.** For every 2-power `N′ ≤ N`, every window `h′`, every `j`, and the prime `p`:
> `N(p; N′, j, h′) ≤ 2^{o(N)}·( C(N′, j)·p^{−h′} + N_struct(N′, j, h′) )`,
where `N_struct` counts the fold-closed sets (the `μ_{2^v}`-closed `A` whose quotient satisfies the quotient window), i.e. the structured part of the
shell law. Equivalent forms, all exact reformulations (spectral note): the first moment over non-fold directions is `≤ 2^{o(N)} C p^{−h′}` (§5);
the signed sums of odd moments over the singletons are equidistributed modulo `p` and independent of the completion by doubles (§5½); the ternary
vectors of weight `s` are equidistributed modulo the product `𝔞_W` of the conjugate primes named by the interval window (§5⅞); the complete weight
enumerator of `RS_{h′+1}(μ_{N′})` is random-like at `z_v = 1 + Yψ(v)` (§5.98). `(H)` is Conjecture B of the campaign in its sharpest known form; it
implies Conjecture AB_θ of the apolar note with `θ = 1`.

## 3′. The conjecture, posed (2026-10-22)

Two registers, one statement. The mathematician's form is a counting statement about subsets of a cyclic group with no code and no
protocol in it; the cryptographer's form is an assumption on the Reed–Solomon family that STARK soundness analyses can cite, with the
term the current "up-to-capacity" heuristics are missing. Everything is parametric; `P(N)` denotes an absolute polynomial (the cryptographic
form) or `2^{o(N)}` (the asymptotic form).

### Mathematician's form: independence of the odd and even moment conditions

Let `N = 2^n`, `p` a prime with `N | p − 1`, `h ≥ 1`, `0 ≤ j ≤ N`. Write `p_m(A) = Σ_{x∈A} x^m ∈ F_p` and
> `𝒩(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_m(A) = 0 for 1 ≤ m ≤ h}`,
> `𝒩_even(p; N, j, h) = #{A ⊂ μ_N : |A| = j, p_m(A) = 0 for even m ≤ h}`.
Both are well-defined counts. For `A` antipodally closed (`A = −A`) the odd conditions hold automatically and the even ones are the conditions
of the quotient: `#{A = −A, |A| = j, even conditions} = 𝒩(p; N/2, j/2, ⌊h/2⌋)` (zero for `j` odd), exactly (spectral note Law 2).

**Conjecture B (recursive form).** For all `N, p, h, j`:
> **`𝒩(p; N, j, h) ≤ P(N) · [ 𝒩(p; N/2, j/2, ⌊h/2⌋) + p^{−⌈h/2⌉} · 𝒩_even(p; N, j, h) ].`**

In words: *on sets that are not antipodally closed, the odd moment conditions hold at the random rate `p^{−⌈h/2⌉}` and independently of the
even ones.* Iterated down the tower it bounds `𝒩(p; N, j, h)` by the fold-closed solutions plus the random rate at every level, and the
iteration terminates at the horizon where the window has one odd condition and the statement is a theorem (§6). Equivalent exact
reformulations, proved in the spectral note: the ternary vectors of weight `s` are equidistributed modulo the product `𝔞_W = Π_{k∈W} 𝔭_k` of the
conjugate primes above `p` indexed by the odd window `W` (§5⅞); the first moment over the non-fold directions of `F_p^h` is at most `P(N)·C(N,j)p^{−h}`
(§5); the complete weight enumerator of `RS_{h+1}(μ_N)` at `z_v = 1 + Yψ(v)` is random-like (§5.98). Over `C` the right side is exactly the first
term (Lam–Leung), so B says the field prime adds only the random rate. The ball-window analogue (odd frequencies in a 2-adic ball instead of an
interval) is a theorem up to conductor 128 by heights; the interval is the content.

**What it is not.** It is not a statement about one line, one prime, or one `N`: it is uniform in all of them with the same `P`. It is not
"the count is random": the first term is an exact structured excess, exponentially above the random rate near capacity, and it is the source
of the attack. It is falsifiable at every scale: a counterexample is a set `A`, not antipodally closed, satisfying the window at a rate above
`P(N)p^{−⌈h/2⌉}` of its even-conditioned peers, and at the horizon it is a ternary vector of an ideal lattice (§5.999). Every exhaustive census
at conductors 16 to 64, every random-line experiment at toy primes, the lumpiness census and the conductor-256 reduction are consistent with it.

### Cryptographer's form: the structured-plus-random proximity gap

For the code `𝒞 = RS[F_p, μ_N, k]`, rate `ρ = k/N`, gap `g = 1 − ρ − δ`, agreement margin `a = gN`, let `ε_mca(𝒞, δ)` be the mutual
correlated agreement error of ePrint 2026/680 (the fraction of `γ ∈ F_p` at which `u + γw` is `δ`-close while the line is not), and let
> `𝒮(ρ, g, N) = max_G 2^{N h_G(ρ)/2^{j_G}}`, `2^{j_G} = a/b_G` (the structured census, `= 2^{c*(ρ)/(2g)}` up to polynomial factors),
> `ℛ(ρ, δ, N, p) = C(N, δN) · p^{−(a−1)}` (the random census).

**Assumption SR (structured-plus-random gap).** For every `δ` with `g > 0` and every affine line,
> **`ε_mca(RS[F_p, μ_N, k], δ) ≤ P(N) · max( 𝒮(ρ, g, N), ℛ(ρ, δ, N, p) ) / p`.**

Consequences a designer can use:
1. **Parameter rule.** `ε_mca ≤ 2^{−λ}` iff `g ≥ c*(ρ)/(2(b − λ)) + O(log N/(b−λ))` and `g ≥ (H(δ) + λ/N)/b`; the first dominates. Security of
   the gap step: `λ ≤ b − c*(ρ)/(2g)`, with `c*(ρ)` the structured exponent (`3.17` proved modulo distinctness, `3.96` conjectured, at rate ½).
2. **The term is necessary.** Without `𝒮` the assumption is false: the two-monomial line attacks rung `a* = 8193` at the menu
   (`[P mod ★]`, PRIZE_GRAPH §1, §3½), and the Klein family reaches rung `≈ 12288` if its challenges are distinct. Any analysis that assumes
   `ε ≈ P(N)/p` up to capacity is off by the factor `2^{c*(ρ)/(2g)}`.
3. **Batching and rounds.** For `k` batched words the structured term is raised to the batch (fold note 2 3/4: `k` times the correction in bits);
   over FRI rounds the errors add, and the gap `g` of each round is the one of its own rate.
4. **Field choice.** Only `b = log₂ p` enters. Keep the evaluation domain a 2-power subgroup of the base field and sample the challenge in an
   extension if the base field is small; a domain inside an extension adds Frobenius families and raises `c*`.

### How it fits the prize

- The prize asks for `δ*` two-sided at `ε* = 2^{−128}`. Its **attack half** is the structured census: rung `8193` at the menu row, proved modulo
  the distinctness ★ (O4), with the Klein family as the conjectural sharper bracket. Its **safety half** (O2, the uniform bound over all lines)
  **is Assumption SR**, and Assumption SR follows from Conjecture B through the tube reduction and the shell law (§4 above). Under B the answer
  point is pinned: `a* = ⌈c*(ρ) n / (2A)⌉` up to the polynomial, `A = log₂(ε*|F|)`; under Conjecture A (completeness of the structured list in
  characteristic zero) the constant `c*(ρ)` is the finite variational formula of round note §189.
- Where B is proved (§6) the prize's safety half is proved: below Johnson, for one odd condition, for ball windows to conductor 128, over the whole
  group `F_p^×`, and on average over primes. Where it is not, the obstruction is the one described in §7: the cancellation among tilted directions
  that no absolute bound sees, equivalently the count of ternary vectors in an ideal lattice of index `p^{⌈h/2⌉}`, first open at conductor 256.

## 4. The theorem

**Theorem (conditional on (H)).** For `RS_k(μ_N)` over `F_p`, `b = log₂ p`, and every `λ`,
> `δ*(ρ, b, λ) = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b / b)`,
and for every `δ` below this value every line has `ε(δ) ≤ 2^{−λ}`.

*Proof.* By input 1 it suffices to bound `N(p; N, j, h)` for `h ≈ a = gN`. By input 3 and `(H)` it is at most `2^{o(N)}` times the larger of the
random count `C(N, j)p^{−h}` and the structured count. The random count is below `2^{b−λ}` as soon as `g > g_c`, which is `O(1/b)` and smaller than
the structured threshold. The structured count is `max_G 2^{N h_G(δ)·(2^j)^{−1}}` at the depth `2^j = a/b_G`, i.e. `2^{c*(ρ)/(2g)}` up to polynomial
factors (fold note §4, the invariant `log L / a`), and it is below `2^{b−λ}` iff `g ≥ c*(ρ)/(2(b − λ))`; the `log b / b` term is the polynomial
prefactor (the horizon coefficient `N_h^{−1/2}`, fold note §0.6). The reverse inequality is input 4. ∎

*What the field does.* `p` enters only through `b` (and `λ`); the value `c*(ρ)` is a characteristic-zero variational problem over subgroups of the
affine group of `μ_N`, and `(H)` says the prime adds nothing beyond the random rate.

## 5. The unconditional attack `[P]` + `[T]` + `[D]`

**Theorem (attack).** For every `ρ, b, λ`: `δ*(ρ, b, λ) ≤ 1 − ρ − 2H(ρ)/(2(b − λ))·(1 − o(1))` `[P]` for the count of bad sets, `[T]`/`[D]` for the
distinctness of their challenges; and `δ*(ρ, b, λ) ≤ 1 − ρ − c*(ρ)/(2(b − λ))·(1 − o(1))` with `c*(½) = 3.96` `[T]` at small conductors, `[D]` asymptotically.
At the prize instance (`b − λ = 126.86`, `ρ = ½`) the conjectured frontier is `(256, 3)`, `δ = 0.48828` (round note §189 table), i.e. the gap cannot reach
closer to capacity than about `1/64` in `δ`. **The gap does not reach capacity at rate `1/poly(b)` better than `Θ(1/b)`; the constant is `c*(ρ)/2`.**

## 6. Regimes in which (H) is proved `[P]`

| regime | statement | mechanism |
|---|---|---|
| one condition, any `N` | `N(p; N, j, 1) = C(N, j)/p·(1 + o(1))` | subgroup Gauss-period bound compounded over `N` points (round note §218) |
| `h ≤ cN/b` conditions, `c` the per-point saving | random rate | same compounding, given polynomial sums over `μ_N` (`≈ 11` conditions at the prize) |
| ball windows `U_m`, `m ≤ 7`, any `N`, `p > 2^{192}` | no sign-sector accidents | heights at conductor `2^m` after fibrewise descent (spectral §5⅞); includes the window of the prize's size |
| whole group `F_p^×`, `h ≪ √p/log p` | random rate | Weil for complete sums (spectral §5.99) |
| averaged over primes | all but a `2^{−(b−λ)}` fraction of admissible primes | Chebotarev and the product formula (earlier rounds, STATE item 7) |
| below Johnson, any `p` | gap holds | pair law, field-free |
| direction-space second moment | `h ≤ ½ log_p C(N, j)` | projective collisions of window vectors (spectral §4) |

## 7. Why (H) is open, in one table `[P]` for the limits

| tool | reaches | needed at the prize |
|---|---|---|
| heights / product formula | conductor `≤ 128` (ball windows), `N_h ≤ 46` (horizon) | conductor `2^{24}`, interval window |
| absolute-value Fourier, any equidistribution input | `h ≤ N·ln(π/2)/ln p = N/391` | `h* = N/64` |
| second moment over directions or primes | half the counting margin | four times the counting margin |
| moments over directions | circular at every order (B for larger alphabets) | first moment |
| Weil | the whole group `F_p^×` | one coset out of `(p−1)/N` |
| compounding of subgroup bounds | `≈ 11` conditions | `≈ 2^{18}` |

The one coset, the interval shape of the window, and the first moment are the three faces of the same missing input. The smallest instance
carrying all of it is the one-condition problem at conductor 512 at the prize prime, a count of about `2^{151}` ternary vectors of an ideal lattice.

## 7′. Routes to a proof by contradiction, and the wall of each (2026-10-22) `[P]` for the walls

Assume many non-closed bad sets and try to derive a contradiction. Every known route converts the hypothesis into one of three objects,
and each object has an exactly located wall.

| route | what the hypothesis becomes | the wall | reach |
|---|---|---|---|
| **product formula / heights** | a nonzero `±1`-vector `V_T ∈ Z[ζ_N]` in `h_o` conjugate primes above `p`: `p^{h_o} ≤ |N(V_T)| ≤ s^{N/4}` | the archimedean bound is tight for typical sets (conjugates are Fourier coefficients of size `≈ √s`); heights bound the **number** of conjugate primes dividing `V_T`, `|Z(T)| ≤ N log₂ s/(4b) ≈ N/46`, and are blind to their **arrangement**; B needs: no interval of length `N/128` in `Z(T)` | horizon, `h_o ≥ N/46`; factor `≈ 2.8` short |
| **algebraic geometry over `F_p`** | points of a zero-dimensional variety with all `N`-torsion rational | Frobenius trivial at a split prime: no cohomology, Weil and Deligne count nothing | none |
| **incidence / sum–product** | the zero set `Z(T) ⊂ (Z/N)^×` is multiplicatively structured (Galois acts on `(T, k)`) and must contain no long additive progression | Bourgain–Chang-type savings are `p^{−ε}`, the prize needs `2^{−Θ(N)}` | `≈ 11` conditions by compounding |
| **lattice point counting** | ternary vectors are the integer points of the cube `[−1,1]^{N/2}`; B is `#(𝔞_W ∩ cube) ≈ vol/det` for the ideal lattice `𝔞_W` of index `p^{h_o}` | Schmidt–Davenport error terms need `λ_n ≪ 1/n`; an integral lattice has `λ_n ≥ 1`; only Siegel's mean value holds, which is the average over primes | average only |
| **transference / ideal structure** | `λ_1(𝔞_W) ≥ 1/λ_n(𝔞_W^*)`; AM–GM on the ideal | transference loses the dimension; AM–GM is heights | horizon |
| **pigeonhole / differencing** | two ternary vectors agreeing on `m` further coordinates differ by a `{−2..2}`-vector in `𝔞_{W∪W″}` | alphabet doubling cancels the coordinate gain exactly; the chain ends at the trivial bound `p^{N/2−h_o}` | none |
| **moments over directions or primes** | `k`-fold collisions of window vectors | each moment is B for a larger alphabet (spectral §5.99); the second reaches half the counting margin | half of `h_c` |
| **Hecke-orbit / Siegel genericity** | B ⟺ the specific lattice `𝔞_W(p)` is Siegel-generic for the cube; the family `{𝔞_W(p) : p ≡ 1 mod N}` is a Hecke-type orbit, its classes equidistribute in `Cl(Q(ζ_N))` (Chebotarev), and each class has one shape | equidistribution theorems for Hecke orbits are statements about the **set**, never about one point; the set statement is the averaged theorem already proved | average only |

**What a contradiction must use.** The two extremes are theorems: a 2-adic ball of frequencies is a coset of a Galois subgroup, descends to a
subfield and heights finish it; an interval contains no coset of any nontrivial subgroup (for `k < 2h_o ≤ N/2`, `−k` and `k + N/2` leave the
window) and nothing descends. The proof has to use the **carries** that the interval forces between the fibres of `Z[ζ_N]` over `Z[ζ_{2^m}]`, the
Lucas–Kummer structure of the prime above 2, read modulo `p`. That algebra is exact in characteristic zero (the 2-adic lanes) and has no analogue
at the field prime; supplying one is the missing input, and no listed route supplies it.

**Differential geometry: the placement in homogeneous dynamics (2026-10-22) `[D]`.** Scaled to covolume one, the ideal lattice `𝔞_W(p)` is a
point of the locally symmetric space `X_n = SL_n(Z)\SL_n(R)`, `n = N/2`, and the sign sector of B says that the function "number of integer points of
the unit cube in the lattice" takes its Siegel mean value at that point. The ideal lattices of `K = Q(ζ_N)` are the points of the **compact orbits of
the maximal torus** `(K ⊗ R)^×`, one orbit per ideal class, and `𝔞_W(p)` is the canonical point of the orbit of its class; the cube count is not
constant along the orbit (only the roots of unity among the units preserve the cube). Equidistribution of **packets** of torus orbits is Duke's
theorem (quadratic) and Einsiedler–Lindenstrauss–Michel–Venkatesh (cubic), as the discriminant grows; here `K` is fixed and the classes of `𝔞_W(p)`
equidistribute in `Cl(K)` by Chebotarev, which is the averaged theorem. A statement about **one torus orbit**, let alone one point of it, is the hard
case of homogeneous dynamics: unipotent flows have Ratner's theorem, diagonal and torus actions do not, and the Littlewood conjecture is the rank-two
instance. B at the prize is a single-point statement on a single torus orbit in rank `2^{23}`. The flat torus `(R/Z)^n` and the cyclotomic line give
Weyl's criterion, i.e. the Fourier analysis already in the notes; the Cayley graph on `F_p^h` generated by the moment curve of `μ_N` has eigenvalues
the spectra `S(ξ)`, and B is its distinct-generator return probability, the direction-space problem under another name; Arakelov geometry is the
product formula, i.e. heights; the Boolean cube has no Lipschitz structure for the window map. Geometry classifies B; it does not supply the input.

**The Riemann hypothesis: no implication, a precise analogy, two quantitative facts (2026-10-22) `[D]`.**
- *GRH for Dirichlet `L`-functions modulo `p` is silent in the regime.* It controls character sums over intervals `I` with error `O(√|I| log p)`; the
  number of points of a coset `cμ_N` in an arc is `N|I|/p + O(√|I| log p)`, and for `N ≪ √p log p` the error exceeds the subgroup. The `√p` wall for
  small subgroups is not moved by GRH; Bourgain–Glibichuk–Konyagin is unconditional and is all there is.
- *RH over finite fields (Weil, Deligne) controls complete sums; ours are incomplete.* Restricting to `μ_N` can be written as a sum over the `N`
  elements of `μ_N` of complete sums (Gauss sums, hyper-Kloosterman sums), each bounded by Deligne; the trivial sum of `N` such bounds is what remains,
  and the needed `√N` cancellation across the `N` terms is a small-subgroup statement again (spectral note §5.99 for the diagonal-orbit version).
- *GRH for Hecke `L`-functions of `Q(ζ_N)` makes the averaged theorem effective, with error `O(√x polylog)` for primes up to `x`.* At `x = p ≈ 2^{255}`
  that error is `≈ 2^{127.5}`, and the prize's allowance for bad challenges is `ε*p = 2^{127}`: **the deviation of one prize-breaking prime fits inside
  the GRH error term of the prime average.** Even an idealised GRH-effective average cannot exclude a single exceptional prime at the prize scale; the
  prize is set exactly at the square-root scale `ε*p ≈ √p`.
- *The analogy.* B has the logical shape of a **no-exceptional-character statement**. The structured directions (fold-invariant, Landau list) are
  the explicit exceptional terms, like the contribution of an exceptional character; the averaged theorem is the Landau–Page statement that
  exceptional moduli are rare; B at one prime is "no Siegel zero for this modulus", which GRH asserts and nobody proves individually; and the measured
  repulsion of accidents between primes (fold note §6¾, §6⅞) is a Deuring–Heilbronn-type phenomenon. The analogy explains why B is GRH-hard. It is not
  an implication: there is no `L`-function with an Euler product whose zeros encode the bad sets, since the direction sum `Σ_ξ Z_j(ξ)` has no
  multiplicative structure in `ξ`, and B is square-root cancellation in that sum with the exceptional directions removed.

**The Siegel-zero dictionary in torsion and square-root terms (2026-10-22) `[D]`, with the one structural difference.**
Write the partition function of a direction as a characteristic polynomial, `Z(ξ; Y) = Π_{x∈μ_N}(1 + Yψ(f_ξ(x))) = det(1 + Y·U_ξ)`,
`U_ξ = diag(ψ(f_ξ(x)))_{x∈μ_N} ∈ U(N)`. Then:

| Dirichlet / Siegel | torsion / square roots |
|---|---|
| primes `p`, of varying norm | torsion points `x ∈ μ_N`, all of "norm one" (every local factor has degree one) |
| modulus `q`; characters `χ mod q` | level `N`, window `h`; directions `ξ ∈ F_p^h`; in the sign sector, sign vectors `s ∈ {±1}^S` |
| real characters `χ_D`, `χ_D(p) = (D/p)` = whether `D` has a square root mod `p` | sign vectors = the choice of square root `±√y` at each diameter; `Z` real; the odd sector |
| principal character; pole of `ζ` at `s = 1` | `ξ = 0`; the main term `C(N, j)` |
| imprimitive characters induced from `q′ ∣ q` | fold-invariant directions `V_v`, induced from level `N/2^v`: `Z = Z_lower^{2^v}`; their contribution is the structured law |
| `L(s, χ) = Π_p (1 − χ(p)p^{−s})^{−1}` | `Z(ξ; Y) = Π_x (1 + Yψ(f_ξ(x)))`; the "Riemann hypothesis" (zeros on `|Y| = 1`) holds trivially |
| explicit formula `log L = Σ_p Σ_m χ(p)^m p^{−ms}/m` | `log Z = Σ_m (−1)^{m+1} Y^m S(mξ)/m`; the "prime sums" `S(mξ)` are the Galois conjugates of `S(ξ)` |
| `L(1, χ) ≠ 0` for `χ ≠ χ_0` (Dirichlet) | `p_1(T) ≠ 0` over `C` for nonempty pair-free `T` (Lam–Leung, the `±1` basis argument, §5½) |
| Siegel zero: `L(1, χ_D)` archimedean-small | accident: `p_k(T)` `p`-adically small, i.e. `∈ 𝔭`, for `k` in the window |
| class number formula; Siegel's ineffective `L(1, χ_D) ≫ D^{−ε}` | product formula; heights, which reach the horizon and no further |
| Landau–Page: at most one exceptional modulus up to `Q` | the averaged theorem: all but a `2^{−(b−λ)}` fraction of primes |
| GRH: no exceptional zero for this modulus | B at the prize prime |
| Deuring–Heilbronn repulsion | measured repulsion of accidents between primes (fold note §6¾, §6⅞) |
| Katz–Sarnak: `L`-functions ↔ CUE matrices, **repelling** eigenvalues, secular coefficients `O(1)` (`E|Sc_j|² = 1`) | `U_ξ` is diagonal with eigenvalues the values of a polynomial mod `p`: **Poisson** statistics for a generic direction (`E|e_j|² = C(N, j)`), exact multiplicity `2^v` (eigenvalue attraction) for `ξ ∈ V_v` |

The last row is the structural difference and it is the whole difficulty. An `L`-function has repelling zeros, so its coefficients are small
termwise and the hard part is the family average; our "zeros" `ψ(f_ξ(x))` have no repulsion, so a generic direction is subexponential by the
log-normal effect (spectral §5.97) while rare tilted directions carry coefficients of size up to `C(N, j)`, and all the cancellation must come across
the family. In this dictionary B reads: **for primitive real characters (sign vectors on sets that are not antipodally closed), the window
`L`-values `p_k(T)`, `k` odd `≤ 2h_o − 1`, are simultaneously `p`-adically small only at the random rate.** Dirichlet's non-vanishing is the
characteristic-zero statement and is a one-line theorem here; Siegel's ineffective bound is the heights argument and stops at the horizon;
Landau–Page is the prime average and is proved; the individual-modulus statement is B. Nothing in the dictionary is an implication; it is the
reason the problem has the texture of an exceptional-zero problem, with the twist that the exceptional terms (the imprimitive directions) are
known exactly and the conjecture is about the primitive ones.

**Verdict.** B at the prize scale has the logical shape of "this specific large prime is not exceptional": proved on average, supported by every
measurement, out of reach for an individual prime by every current method. The deliverables stand: the conditional theorem with B as the single
hypothesis (§4), the averaged theorem, the proved regimes (§6), the attack (§5).

## 8. Status

Everything above is banked with its tag. The theorem is conditional on `(H)`; the attack is unconditional in its `2H(ρ)` form and conjectural in
its `c*(ρ)` form; the regimes of §6 are proved; the limits of §7 are proved. The prize is not proved.
