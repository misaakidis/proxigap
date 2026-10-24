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

`[X]` (2026-10-25, §9.45) The clause "every line has `ε(δ) ≤ 2^{−λ}`" does not follow from `(H)`: input 1, the tube reduction, is derived for the model line
`f₁ = x^j` only (`notes/STEP_char0_rigidity_proved_20260812.md` §1 fence), so the proof bounds the model line's count, not every line's. The theorem with a
hypothesis that covers every line is §9.45: the characteristic-0 count over all complex lines, the characteristic-0 strong clause, and the prime outside the
finite exceptional set of the lifting lemma. `(H)` is a weak form of that last condition (accidents allowed at the random rate) for the model line alone.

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

## 9. A technique: positivity of the odd sector, and B as a Sanov theorem for codes (2026-10-22) `[P]` for the lemma, `[D]`/`[C]` for the programme

**The lemma `[P]`.** For a direction `η` supported on odd frequencies (`g_η(−x) = −g_η(x)`) and real `Y > 0`, pairing `x` with `−x` gives
> `Z(η; Y) = Π_{y∈μ_{N/2}} |1 + Y ψ(g_η(x_y))|² > 0`,
and summing over the `p^{h_o}` odd directions,
> **`Σ_{η odd} Z(η; Y) = p^{h_o} · N_odd(Y)`, `N_odd(Y) = Σ_{A : p_k(A) = 0, k odd ≤ 2h_o−1} Y^{|A|}`,**
a sum of **positive** terms. The antipodally closed sets contribute exactly `(1 + Y²)^{N/2}` to `N_odd`, the direction `η = 0` contributes `(1 + Y)^N`,
and `E_{i.i.d.}[Π_y (1 + Y² + 2Y cos θ_y)] = (1 + Y²)^{N/2}` exactly. (Checked at `N = 16`, `p = 17`, `h_o = 2`: every term real and positive,
the identity exact.) Hence, writing `κ = 2Y/(1 + Y²) ∈ (0, 1]` and `n = N/2`,
> **B_odd ⟺ `Σ_{η ≠ 0} Π_{y} (1 + κ cos(2π g_η(x_y)/p)) ≤ P(N)·p^{h_o}`,**
the **exponential moment of the tilt functional** `L(η) = n^{−1} Σ_y log(1 + κ cos θ_y(η))` over the nonzero odd codewords is at most polynomial;
for i.i.d. phases it is exactly `1`. Since every term is positive, Markov converts this into a large-deviation statement and back:
> `#{η ≠ 0 : L(η) ≥ t} ≤ P(N)·p^{h_o}·e^{−nt}` for all `t ∈ (0, L_max]`,
with no cancellation anywhere. **In the odd sector with doubles, B is a statement about the size of the terms, not their phases.** This sharpens
§7 and spectral §5.97: the cancellation diagnosis is correct for the full complex partition function and for the sign problem conditioned on a
fixed singleton set (the pair-free alphabet `1 + 2Y cos θ` changes sign), and it disappears exactly when the doubles are left free, because
`1 + 2Y cos θ + Y² = |1 + Ye^{iθ}|²`. The same holds on every pure shell: for `ξ ∈ V_v ∖ V_{v+1}`, `Z(ξ; Y) = Z_{N/2^v}(ξ↓; Y)^{2^v}` with `ξ↓` odd, hence real,
hence positive for `v ≥ 1`. Mixed-shell directions are the only complex ones.

**The statement in the language of types.** A codeword `g` of the odd window code `C_o = {Σ_{k odd ≤ 2h_o−1} η_k x^k}` has an empirical value
distribution `ρ_g` on `F_p` (its type), and `Π_y (1 + κ cos θ_y) = exp(n ∫ log(1 + κ cos 2πv/p) dρ_g(v))`. B_odd says
> **the number of codewords of type `ρ` is at most `P(N)` times the fair share `|T_ρ|·|C_o|/p^n`**, for every tilted type `ρ`
(`|T_ρ| ≈ e^{nH(ρ)}` the size of the type class), i.e. **a Sanov theorem for the uniform distribution on `C_o`**: the probability that a random
codeword has type `ρ` is `≤ P(N) e^{−n·KL(ρ ‖ uniform)}`. The `h_o`-wise independence of the code gives the first `h_o` cumulants of `L` exactly
(the i.i.d. values); the MDS property gives the exact weight distribution, i.e. the type of the zero value; the full Sanov statement is the content.
For the **whole field** as evaluation set this is a theorem: the count of permutation polynomials and of polynomials with prescribed value-set
statistics (Konyagin–Pappalardi; Cohen; Wan) is the fair share up to Weil error, via complete character sums. For the subgroup `μ_N` it is B_odd.

**The technique (programme) `[D]`.**
1. *Fold martingale.* A uniform random `j`-set is a nested hypergeometric refinement along the tower (binomial splitting of each multiplicity into
   its two fibres); the window conditions split by shells, and `M_v = Pr[A bad | depth-v quotient]` is a martingale whose increments B predicts.
2. *Per level, the new input is the positive odd sector*: the Sanov statement above for `C_o(N/2^v, h_v)`. It is the one place where the
   difficulty is a pure large deviation of types, provable in principle by the method of types if the type-class intersections of `C_o` are
   controlled.
3. *Independence of the completion.* Given the odd accidents, the even conditions (the lower level) must hold at their random rate. This is the
   residual signed statement; it is a conditional Sanov theorem for the joint type of the odd and even parts, and it is where mixed-shell
   directions, the only complex ones, enter.
4. *The induction closes* at the horizon, where the odd window has one frequency and Sanov is the one-condition theorem.

**Why I believe the Sanov statement.** The exponential moment is exactly `1` for i.i.d. phases; the code matches the i.i.d. cumulants to order `h_o`;
the structured excess lives entirely on lower shells, which the odd sector excludes by construction; the measured maximum tilt over all cosets
(experiment lane, `N` up to `2^{22}`) is the i.i.d. extreme value `1.348√(2 ln(p/N)/N)` with no excess; and the only tilted codewords with a
mechanism (`c·x^{N/2^k}` at depth `k ≥ log₂(1/g)`, §5.97) are imprimitive. The intuition is that a tilted codeword of an RS code on a
subgroup is an unexpectedly short vector of an ideal lattice (§5.999), and ideal lattices of prime norm have no mechanism for short vectors other
than the fold, which the odd sector has removed.

**What a proof would need, and the honest wall.** The method of types needs `#(C_o ∩ T_ρ)` for tilted `ρ`; `h_o`-wise independence controls products
over at most `h_o` coordinates, and a type is a product test over all `n`. Known results that fool product tests with `k`-wise independence lose
`2^{−Θ(k)}`, not `2^{−Θ(n)}`; the exact quantity is the complete weight enumerator at the positive point `z_v = 1 + κ cos(2πv/p)`. So the
programme localises B into one positive counting problem per level, with Konyagin–Pappalardi as the whole-field prototype, and leaves that
problem open for the subgroup. No new inequality is claimed.

### 9.1 Derivations in the positive sector (2026-10-22) `[P]` unless marked

Notation: `n = N/2`, `x_y` the chosen root over `y ∈ μ_n`, `C_o` the odd window code (dimension `h_o`), `κ = 2Y/(1+Y²)`,
`Acc(Y) = Σ_{A not closed, odd sums vanish} Y^{|A|}`, `A_k^{pf} = #{pair-free T, |T| = k, odd sums vanish}`.

**(a) The random count is a lower bound.** Dropping all terms but `η = 0` in the positive sum,
> `N_odd(Y) ≥ (1 + Y)^{2n}/p^{h_o}`, i.e. **`Acc(Y) ≥ (1 + Y)^{2n} p^{−h_o} − (1 + Y²)^n`.**
In the major-arc regime (random count above the closed count) the odd accidents are at least `random − closed`; B_odd says they are at most
`P(N)·random`. **B_odd is two-sided and its lower half is a theorem.** (At `N = 16`, `p = 17`, `Y = 0.7`: `N_odd = 28.47 ≥ 16.84`.) In the tail
regime the bound is vacuous, as it must be. Nothing of the kind holds for the interval window, whose Fourier sum is not positive.

**(b) The exponential moment is `1 + O(κ^{h_o+1})` exactly.** `E_η[Π_y (1 + κ cos θ_y(η))] = Σ_{T pair-free, odd sums vanish} (κ/2)^{|T|} = 1 + Σ_{k>h_o} A_k^{pf} (κ/2)^k`,
since `A_k^{pf} = 0` for `k ≤ h_o` by the Vandermonde in the distinct `y`. The accident generating function is the Taylor remainder of the
positive moment beyond the independence degree, with nonnegative coefficients; the random value of each coefficient is `C(n, k) p^{−h_o}`.

**(c) Galois orbits are Littlewood–Offord.** For a fixed codeword `g` with value vector `(g_y)_y`, summing the positive term over its dilates,
> `Σ_{c∈F_p^×} Π_y (1 + κ cos(2π c g_y/p)) = p·Z_g(κ) − (1 + κ)^n`, `Z_g(κ) = Σ_{(R, ε) : Σ_{y∈R} ε_y g_y = 0} (κ/2)^{|R|}`,
the `κ`-weighted number of **zero-sum signed subsets of the codeword's values** (checked at `N = 16`, `p = 97`). Hence
> **B_odd ⟺ `E_{g ∈ C_o ∖ 0}[Z_g(κ)] ≤ 1 + P(N)·((1 + κ)^n − 1)/p`:**
the value vectors of nonzero odd Reed–Solomon codewords have, on average, no more zero-sum signed subsets than random vectors (for which the
expectation is exactly `1 + ((1+κ)^n − 1)/p`). This is the Littlewood–Offord concentration of the signed sums `Σ ε_y g_y` at `0`, averaged over the
code. The inverse Littlewood–Offord theorem (Tao–Vu) says polynomial concentration `≥ n^{−A}` forces all but `n^{o(1)}` of the values into a generalised
arithmetic progression of rank `O_A(1)` and size `n^{O(A)}`; the exponential concentration `≈ 1/p` that B needs is far below that theory's reach.

**(d) Dual heights: no concentrated codeword.** If a nonzero odd window codeword has all its values represented by integers `|a_y| ≤ L`, then
`α = Σ_y a_y ζ^{e_y} ∈ Z[ζ_N]` is nonzero and lies in the complementary ideal `𝔞_{W^c} = Π_{m odd ∉ W} 𝔭_m`, of norm `p^{n − h_o}`, so
`(nL)^{N/2} ≥ |N(α)| ≥ p^{n−h_o}` and
> **`max_y |a_y| ≥ p^{1 − 2h_o/N}/n`.**
At the prize (`h_o = N/128`, `b = 255`) this is `2^{228}`: no odd window codeword has all its values in an interval of length `2^{229} ≈ p/2^{26}`,
nor, by dilation, in any rank-one progression of that size. (At `N = 16`, `p = 97`, `h_o = 2`: minimum over codewords of the largest value `22`,
bound `3.9`.) This is the dual face of the heights argument and it is tight in the same sense: it reaches arcs of relative length `p^{−2h_o/N}·n^{−1}`
and says nothing about arcs of relative length `½`, which is where tilted codewords live.

**(d′) Dual heights for progressions of bounded rank `[P]`.** Suppose the values of a nonzero odd window codeword all lie in a generalised
arithmetic progression `{Σ_{i≤r} k_i q_i : |k_i| ≤ K_i}` of rank `r`, `q_i ∈ F_p`. Lift the `q_i` to integers and write
`α = Σ_y a_y ζ^{e_y} = Σ_i q̃_i β_i` with `β_i = Σ_y k_{y,i} ζ^{e_y}`, `|σ(β_i)| ≤ nK_i` in every embedding. Then `α ∈ 𝔞_{W^c}` says the reductions
of the `β_i` modulo `𝔞_{W^c}` are `F_p`-dependent, so every `r × r` minor `Δ_M = det(σ_m(β_i))_{i, m∈M}`, `M ⊂ W^c`, lies in `𝔭`. Galois moves
minors to minors, `σ_u(Δ_M) = Δ_{uM}`, so `Δ_M ∈ Π_{u : uM ⊂ W^c} 𝔭_{u^{−1}}`, an ideal of norm at least `p^{n − r h_o}`. If the progression has
genuine rank `r` (the `β_i` are `Q`-independent; otherwise lower `r`), some `Δ_M ≠ 0`, and comparing with `|N(Δ_M)| ≤ (r!·n^r·Π K_i)^n` gives
> **`r!·n^r·Π_i K_i ≥ p^{1 − r h_o/n}`:** no odd window codeword has all its values in a progression of rank `r` and size below `p^{1 − 2rh_o/N}/(r! n^r)`.
At the prize this excludes rank `2` up to size `2^{200}` and ranks up to about `9`; for `r = 1` it is (d). This is the form in which inverse
Littlewood–Offord produces structure (rank `O_A(1)`, size `n^{O(A)}`), so the only obstacle left in (e) is the exceptional-coordinate clause, not
the rank. `[D]` A version of inverse Littlewood–Offord with **no** exceptional coordinates for `n`-term sums of a vector whose entries are the values
of a low-degree polynomial on a subgroup would, with (d′), give polynomial anti-concentration for every odd codeword; the exponential statement
would still be out of reach.

**(e) Where (c) and (d) meet, and the gap between them `[D]`.** If a codeword had polynomial zero-sum concentration, inverse Littlewood–Offord would
put almost all of its values into a small progression, and (d) forbids a codeword with **all** values in a progression of size below `2^{229}`. The
clause "all but `n^{o(1)}`" is exactly what (d) cannot absorb: the few exceptional values can be as large as `p/2` and the norm bound is then empty.
Closing that clause, a version of (d) robust to `n^{o(1)}` exceptional coordinates, would prove polynomial anti-concentration for every odd codeword,
still far from the exponential statement, but the first anti-concentration result on the subgroup beyond the compounding reach. I do not have it.

**(f) The whole-field prototype `[D]`.** For `μ_N` replaced by `F_p^×` the Galois-orbit identity is the same, the Littlewood–Offord average is
controlled by complete sums, and the Sanov statement is the Konyagin–Pappalardi count; (d) becomes vacuous there (`n = p − 1`). The subgroup is
precisely the case where (d) has content and Weil has none.

### 9.2 The knife-edge at conductor 512: heights plus one 2-adic bit (2026-10-22) `[P]`

Setting: `d` a 2-power conductor, `W` **any** set of `h_o` odd frequencies modulo `d` (interval or not), `p ≡ 1 mod d`, `𝔞_W = Π_{k∈W} 𝔭_k ⊂ Z[ζ_d]`
of norm `p^{h_o}`, degree `φ = d/2`. A pair-free set `T` is a ternary vector `x` of weight `s ≤ d/2` with Parseval `Σ_σ |σ(x)|² = φ·s`.

**Theorem (heights to the full section).** If `x ∈ 𝔞_W` is nonzero then AM–GM gives `s ≥ p^{4h_o/d}`. Hence, whenever
> **`p^{4h_o/d} ≥ d/2`**, i.e. `h_o·b ≥ (d/4)·log₂(d/2)`,
the only possible ternary vectors in `𝔞_W` are the **full sections** (`s = d/2`, every diameter a singleton), and these are excluded by the
prime above 2: a full section `x = Σ_{e<d/2} s_e ζ^e` satisfies `x ≡ Σ_{e<d/2} ζ^e = 2/(1−ζ) mod 2`, so `v_{(1−ζ)}(x) = φ − 1` exactly and
`N(x) ≥ 2^{φ−1} p^{h_o} > (d/2)^{φ/2} ≥ N(x)`, a contradiction. **So `𝔞_W` contains no nonzero ternary vector: no nonempty pair-free subset of
`μ_d ⊂ F_p` has vanishing power sums at the frequencies in `W`.** (Checked at `d = 32`, `h_o = 1`: at `p = 97` the count is `443 776`, the random
value; at the first prime `≡ 1 mod 32` above `2^{32}`, where the theorem applies, the count is `0`.)

**At the prize ratio** `h_o = d/128` the condition reads `p^{1/32} ≥ d/2`, i.e. **`d ≤ 2^{b/32 + 1}`**: conductor `512` for `b ≥ 256`, conductor `256` for
`b = 255`. For any 256-bit prime with `μ_{512} ⊂ F_p` the odd prize-ratio window at conductor 512 is therefore **proved empty**, interval or ball alike.
At BLS12-381 (`b = 254.86`) the bound is `p^{1/32} = 249.7`, and weights `250` to `255` survive AM–GM by at most `3.9` bits.

**What survives forces principality.** For a surviving `x` (weight `250 ≤ s ≤ 255` at the prize prime), `N(x) = p^4·m` with `m ≤ 2^{3.9} < 15`, so
`(x) = 𝔞_W·𝔟` with `N(𝔟) = m < 15`; the only ideals of `Z[ζ_512]` of norm below `7681 = 15·2^9 + 1` are the powers of `(1−ζ)` (an odd `ℓ` has
residue degree `ord_{512}(ℓ)`, so norm `≥ min(7681, 3^{128})`). Hence
> **a ternary vector in `𝔞_W` at conductor 512 at the prize prime exists only if `𝔞_W·(1−ζ)^j` is principal for some `j ≤ 3`, with a generator whose
> conjugates are nearly balanced (AM–GM defect `≤ 3.9` bits over 256 embeddings).**
In class-group terms `𝔞_W = 𝔭^{θ_W}`, `θ_W = Σ_{k∈W} σ_k^{−1} ∈ Z[G]`, `G = (Z/512)^×`. If `θ_W` lies in the Stickelberger ideal `S` (modulo the norm
element), `𝔞_W` is principal for **every** prime, with a generator that is a product of Jacobi sums (whose prime factorisations are the carry sets
`{t : {at/d} + {bt/d} ≥ 1}`); if not, `𝔞_W` is principal only when the class of `𝔭` lies in a proper subgroup of `Cl⁻`, which for one prime is a
class-group statement we cannot decide. Membership of `θ_W` in `S` is a finite integer-lattice question in `Z^{256}` (experiment request below).
Either way the first open ball-free instance at the prize ratio is now: *a near-balanced ternary generator of `𝔞_{1,3,5,7}(1−ζ)^j` in `Z[ζ_512]`
at `r`*, and for every 256-bit prime the instance is closed.

**Reading.** The heights regime for the odd window ends exactly at `d = 2^{b/32+1}`, the full section is always one 2-adic bit beyond its edge, and
the first conductor past the edge reduces to principality of a product of four conjugate primes. Past that, at conductor 1024 and beyond, the AM–GM
slack is hundreds of bits and no principality conclusion follows; that is where B proper begins.

### 9.3 At the edge: the balanced generator and the near-perfect-sequence form (2026-10-22) `[P]` + `[D]`

Continuing §9.2 at conductor 512, `W = {1, 3, 5, 7}`, prize prime, surviving weights `250 ≤ s ≤ 255`.

- **The unit argument (`j = 0`) `[P]`.** If `𝔞_W = (γ)` with `|σ(γ)|²` constant (`= p^{1/32}`), a ternary `x ∈ 𝔞_W` of weight `s` is `x = γu` with `u` a unit and
  `|σ(u)|² = |σ(x)|²/p^{1/32}`; Parseval and the defect bound force all `|σ(u)|` within about `1 %` of `1`, so the Mahler measure of `u` is below
  `e^{3}`, while Amoroso–Dvornicich gives `M(u) ≥ e^{256·(log 5)/12} = e^{34}` for a non-torsion unit of an abelian field. Hence `u` is a root of unity and
  **the ternary vector, if it exists, is the balanced generator of `𝔞_W` up to a root of unity**: one explicit element, uncomputable at `r` (it is a
  product of Jacobi sums over `F_r`), whose coordinates in the power basis would have to be `0, ±1`. For `j ≥ 1` the factor `(1−ζ)^j` destroys balance and
  the unit `u` must compensate it; whether `(1−ζ)^j` has a nearly balanced generator is a question about the torsion point `Log(1−ζ)` modulo the log-unit
  lattice (its order divides 256), not settled here.
- **The prime-free form `[P]` for the identity.** `Σ_{k odd} |σ_k(x)|⁴ = 256·Σ_τ C(τ)²` with `C` the negaperiodic autocorrelation of the ternary
  sequence `x` (`C(0) = s`). To second order the AM–GM defect is `(128/(s² ln 2))·Σ_{τ≠0} C(τ)²`, so a ternary vector in `𝔞_W` would be a ternary
  sequence of length 256, weight `≥ 250`, with `Σ_{τ≠0} C(τ)² ≲ 1350`: RMS negaperiodic autocorrelation about `2.3` at nonzero shifts. **A lower bound
  `Σ_{τ≠0} C(τ)² > 1400` for all such sequences would close conductor 512 at every prime whose AM–GM slack is below the corresponding defect, the prize
  prime included, with no class group involved.** This is a relaxed Ryser (circulant-Hadamard) problem in the negaperiodic, non-self-conjugate setting
  (`p ≡ 1 mod 512` is never self-conjugate), the classically hardest case; the exact perfect case is excluded for binary sequences of length `> 2`, the
  relaxed ternary case with up to six zeros is open to my knowledge.
- **How to continue (assessment).** Induction along the tower is exact bookkeeping and cannot cross the edge `N_v = 2^{b/32+1}`, because the per-level
  input is scale-invariant. Contradiction works exactly to the edge and reduces the edge to (i) non-principality of `𝔞_W(1−ζ)^j`, `j ≤ 3`, or (ii) the
  flatness lemma above. Beyond the edge (conductor 1024, slack 264 bits) nothing in the toolkit applies; that is B proper, localised by §9 to the
  exceptional-coordinate clause of inverse Littlewood–Offord. Recommended: close the edge, by (ii) if a field-descent argument can be made to work in the
  non-self-conjugate case, else by (i) through the Stickelberger test; then the conditional theorem is the deliverable above the edge.

### 9.4 The edge, corrected and sharpened; and what is above it (2026-10-22) `[P]` unless marked

**Two corrections to §9.3 `[X]`.**
- *No balanced generator exists.* A balanced element `γ` (all `|σ(γ)|²` equal) has `γγ̄ = c ∈ Z`, so `N(γ) = c^{128}` is a 128th power; `𝔞_W(1−ζ)^j` has
  norm `p^4·2^j`, never a 128th power. The bullet "if `𝔞_W = (γ)` with `γ` balanced" is vacuous, and the unit argument built on it proves nothing.
  (Gauss and Jacobi sums are balanced, which is exactly why they generate products of about `128` conjugate primes, never four.)
- *The Stickelberger test is decided by weight, and the answer is no.* Every element of the Stickelberger ideal of `Q(ζ_{512})` has coefficient sum
  divisible by `128 = φ/2` (`θ_c = (c − σ_c)θ` has sum `128(c − 1)`, `512θ` has sum `128·512`; checked for `c = 3, 5, 7, 9, 255`), and the norm element
  has sum `256`; the window indicator `θ_W` has sum `4`. So `θ_W ∉ S + Z·norm`: `𝔞_W = 𝔭^{θ_W}` is **not** principal for every prime, only for those `𝔭`
  whose class lies in the proper subgroup `ker(θ_W) ⊂ Cl⁻`. Experiment item 10 of the spectral note is therefore resolved without computation.
- *The defect factor.* The AM–GM defect is `D(x) = 2·log₂(s^{128}/N(x))`, twice the slack quoted in §9.3, so the autocorrelation thresholds there are low
  by a factor two. Correct table below.

**The edge at the prize prime, exactly.** `x ∈ 𝔞_W(1−ζ)^j` ternary of weight `s`, `N(x) = p^4 2^j`. Parity: `x ≡ s mod (1−ζ)`, so `s` even ⟺ `j ≥ 1`.
Slack: `D(x) = 2(128 log₂ s − 4b) − 2j ≥ 0`. The full section `s = 256` is excluded by `v_{(1−ζ)} = 255`. What remains, with the second-order
autocorrelation threshold `Σ_{τ≠0} C(τ)² ≲ D·ln 2·s²/128`:

| `(s, j)` | `D` (bits) | `Σ_{τ≠0} C(τ)² ≲` | RMS `|C(τ)|` |
|---|---|---|---|
| (251, 0) | 1.86 | 634 | 1.6 |
| (252, 1) | 1.33 | 456 | 1.3 |
| (253, 0) | 4.79 | 1660 | 2.6 |
| (254, 1) / (254, 2) / (254, 3) | 4.25 / 2.25 / 0.25 | 1484 / 785 / 86 | 2.4 / 1.8 / 0.6 |
| (255, 0) | 7.70 | 2711 | 3.3 |

`s = 250` is excluded outright (even, so `j ≥ 1`, but `D(250, 1) < 0`). Every surviving case requires **`𝔞_W` principal at `r`**, i.e. `[𝔭_r] ∈ ker(θ_W)`, a
class-group coincidence of heuristic probability `1/|θ_W·Cl⁻|`, and in addition a generator of defect at most `7.7` bits, a near-odd-perfect ternary
sequence of length 256 (binary parity: for a `±1` sequence `C(τ) ≡ 2 mod 4` at odd `τ`, giving `Σ ≥ 512`; with zeros this constraint disappears). So:
> **cube emptiness at `(512, {1,3,5,7}, r)` holds unless `𝔞_W` is principal at `r` with a near-flat ternary generator; for every 256-bit prime it holds
> unconditionally (§9.2); deciding principality at `r` is a class-group computation in degree 256 that is out of reach.**

**Above the edge.** Fix the prize ratio `h_o = N_v/128` and let the conductor grow.
- *AM–GM is scale-invariant and the cube is not.* The bound `s ≥ p^{4h_o/N_v} = p^{1/32} ≈ 250` does not move; the cube's circumradius² `N_v/2` grows. The
  required improvement over AM–GM is a factor `N_v/500` in norm²: `2` at conductor 1024, `4` at 2048, `3·10^4` at the prize conductor. The Gaussian
  heuristic for `λ_1(𝔞_W)²` is `≈ 7N_v`, so B_odd says `λ_1 ≥ GH/3.7` for the ideal lattice, a weak SVP lower bound that no theorem provides.
- *Archimedean information dies at about conductor 1600.* Excluding a ternary `x` by its norm needs AM–GM defect `≥ (N_v/4) log₂(N_v/500)`, i.e.
  geometric-mean spectral flatness `≤ √(500/N_v)`. Random ternary sequences have geometric-mean flatness `e^{−γ} ≈ 0.56`, so for `N_v > 1600` **typical**
  ternary vectors have norm above `p^{h_o}` and nothing archimedean can exclude them. What excludes them must be the arrangement of their zeros among
  the conjugate primes, i.e. `p`-adic structure, which is B.
- *The class-group framing and its margin.* A ternary `x ∈ 𝔞_W` has `(x) = 𝔞_W 𝔟` with `N(𝔟) = N(x)/p^{h_o} ≤ 2^{slack}`, slack `(N_v/4) log₂(N_v/500)`
  bits (`264` at 1024). So B_odd(`N_v`) says no smooth twist `𝔞_W 𝔟` of that size is principal with a ternary generator. The number of ideals of norm
  `≤ 2^{slack}` against `h⁻(Q(ζ_{N_v}))` (about `2^{420}` at 1024) gives a heuristic margin of order `150` bits at conductor 1024, shrinking with the
  conductor and gone at the prize conductor, where smooth ideals cover every class; there only the ternary-generator condition remains, which is
  Siegel-type equidistribution of the ternary cube across the Arakelov class group, not a counting statement.
- *Field size does not move the ratio.* Heights cover `g ≥ log₂(N/2)/(2b)` and the structured threshold is `g* = c*(ρ)/(2(b−λ))`; their ratio
  `log₂(N/2)/c*(ρ) ≈ 6` at `N = 2^{24}`, rate ½, is independent of `b`. A larger field raises the edge conductor `2^{b/32+1}` but not the fraction of the
  margin that heights control.

**How to work with it `[D]`.** Below the edge: theorems (§9.2). At the edge: the residual is one class-group statement; the honest options are to
leave it as the single named coincidence or to attack principality of `𝔭^{θ_W}` for `θ_W` of weight 4 by the Iwasawa-module structure of `Cl⁻`, which would
settle it for all primes if `θ_W·Cl⁻` could be shown to be all of `Cl⁻`-sized, i.e. if the kernel is small. Above the edge: the problem is `p`-adic and
Siegel-type, and the conditional theorem is the deliverable; the one quantitative handle is the class-group margin, which is a heuristic, not a proof.

### 9.5 Above the edge: the `p`-adic and Siegel-type structures, derived (2026-10-22) `[P]` unless marked

Objects: conductor `N_v = 2^v`, window `W` of `h_o` odd frequencies, `𝔞_W^{(v)} = Π_{k∈W} 𝔭_k^{(v)} ⊂ Z[ζ_{2^v}]`, ternary `x` of weight `s`.

**(a) The window ideals form a norm-compatible tower, and the relative norm is the Pell form.** `Gal(Q(ζ_{2N})/Q(ζ_N)) = {1, ζ ↦ −ζ}`, and the
degree-one prime `𝔭_k^{(N)}` splits into `𝔭_k^{(2N)}, 𝔭_{k+N}^{(2N)}`, each of relative norm `𝔭_k^{(N)}`. For an interval `W` with `2h_o ≤ N/2`
(no wrap), `N_{2N→N}(𝔞_W^{(2N)}) = 𝔞_W^{(N)}` with the **same** `W`. For `x = E(ζ²) + ζ·O(ζ²)`,
> `N_{2N→N}(x) = x(ζ)x(−ζ) = E(Y)² − Y·O(Y)²`, `Y = ζ²`,
the Pell form of §5.95, with coefficients bounded by `s`. So **a ternary vector in `𝔞_W` at conductor `2N` descends to a small-coefficient vector
(entries `≤ s`) in `𝔞_W` at conductor `N`**, same window. Checked at `p = 193`, conductors 64 → 32, `W = {1}` and `{1, 3}`: all relative norms land in
the lower window ideal, entries `≤ 15`. The descent amplifies the alphabet (ternary → `[−s, s]`), so heights at the lower level gain nothing (the
product formula is level-independent), and the descended statement is B for a larger alphabet, the circularity of the moment method in tower form.
In the limit the classes `[𝔞_W^{(v)}] = θ_W·[𝔭^{(v)}]` form a norm-compatible element of the Iwasawa module `X⁻ = lim Cl_v^−` of the cyclotomic
`Z_2`-tower, and `θ_W ∉ S` by weight (§9.4), so `θ_W·X⁻ ≠ 0` unless `Ann(X⁻)` is strictly larger than the Stickelberger ideal, which the main
conjecture (Mazur–Wiles) makes unlikely at the level of characteristic ideals `[D]`.

**(b) The arrangement statement, three ways.** Let `Z(x) = {k odd : σ_k(x) ∈ 𝔭}` be the support of the divisor of `x` on the Galois orbit of `𝔭`.
- *Runs.* Heights give `|Z(x)| ≤ N log₂ s/(4b)` (density `≤ 1/23` at the prize). B_odd says **`Z(x)` contains no run `{k, k+2, …, k+2h_o−2}` of
  `h_o` consecutive odd frequencies**, i.e. the complement of `Z(x)` has no gap of length `N/128` among the odd frequencies. A random set of density
  `1/23` has runs of length `O(log N)`; the structured sets (fold-closed) have `Z ⊇` a whole shell. The statement is about arrangement, which the
  archimedean side cannot see.
- *`q`-Pochhammer.* In `F_p[X]`, `Λ_W(X) = Π_{j<h_o} (X − ω̄·β^j)`, `β = ω̄²` of order `N/2`: the window polynomial is a **`q`-shifted factorial at
  `q = β`**, its coefficients are Gaussian binomials `[h_o choose i]_β` up to monomials, and B_odd says no nonzero ternary polynomial of degree
  `< N/2` is divisible by it. The `q`-Lucas theorem at roots of unity is the fold law in this language; for `h_o < N/2` it does not reduce `Λ_W`.
- *`p`-adic non-vanishing.* With `ω` the Teichmüller lift, B_odd says: for ternary `v ≠ 0`, the `h_o` `p`-adic integers `Σ_e v_e ω^{ke}`, `k ∈ W`, are
  not all in `pZ_p`. This is a `p`-adic non-vanishing statement for **additive** combinations of roots of unity with coefficients `0, ±1`. The
  theory of `p`-adic linear forms (Yu) concerns multiplicative combinations `α_1^{b_1}⋯α_n^{b_n} − 1`; for additive sums of roots of unity the only
  known `p`-adic input is the norm bound, i.e. heights, which reach the edge and stop.

**(c) Siegel-type: what averaging can and cannot do `[D]`.** The ideal lattices of a fixed field lie on a finite union of compact torus orbits
(one per ideal class; the Arakelov class is the position on the orbit) in the space of lattices `SL_{N/2}(Z)\SL_{N/2}(R)`: a submanifold of
dimension about `N/4` inside a space of dimension about `N²/8`. Siegel genericity in the usual sense is therefore meaningless for them, and the three
averages that exist are: over the **torus orbit** (the Littlewood-type case, no theorem), over the **class group** at fixed field (Chebotarev in `p`,
which is the proved prime average), and over **fields** (Duke, ELMV, which needs the discriminant to grow and does not apply). For the specific
lattice `𝔞_W(r)` no average applies. The compact phase torus `U(1)^{N/4}` preserves the canonical norm but not the coefficient cube, so even the
phase average of the cube count is a different quantity from the lattice-point count.

**(d) What is left to work with above the edge `[D]`.** The arrangement statement (b) has one algebraic handle: the Iwasawa module. If `θ_W` acts with
small kernel on `Cl_v^−` for the relevant levels, then `𝔞_W` is non-principal for all primes outside a small subgroup, and the edge instance becomes
"is `[𝔭_r]` in that small kernel", which is still a per-prime class-group statement. For one prime nothing decides it short of the Hilbert class field.
Above the edge the ternary condition itself is needed and the lattice is one point on one torus orbit. **Conclusion: the `p`-adic and Siegel-type
structures above the edge are fully named, each reduces either to the prime average or to the arrangement statement, and none supplies the
arrangement.** The conditional theorem stands as the deliverable there.

### 9.6 Ultrametricity, equidistribution, and where the problem sits in the tree of primes (2026-10-22) `[P]` for the fence, `[D]` for the reading

**Two trees.** The fold tower `μ_N → μ_{N/2} → ⋯ → μ_1` is the 2-adic tree of the problem (the place above 2: Lucas–Kummer carries, exact). Every
odd prime `ℓ` attaches to it at its **rung** `r(ℓ) = v_2(ℓ − 1)` (for `ℓ ≡ 3 mod 4`, `v_2(ℓ + 1)` with the mirror): Frobenius `x ↦ x^ℓ` is
multiplication by `ℓ` on exponents, its orbits on `μ_N` are the fold fibres over level `2^{r}`, the primes above `ℓ` in `Q(ζ_N)` number `2^{r−1}` with
residue degree `f = N/2^{r}` (`r < n`), and `F_ℓ ∩ μ_N = μ_{2^r}`: the levels `≤ r` of the fold tree are rational at `ℓ`, the levels above are not.
The field prime `p` has `r(p) ≥ n` (`32` for BLS12-381): it attaches at the leaves, every level is rational, Frobenius is trivial.

**Does ultrametricity give equidistribution? No; it gives rigidity where the two trees are aligned, and nothing where they are not.**
- At the place above 2, the valuations of window entries are determined by carries (Lucas, Kummer): exact, not random.
- At a prime of rung `r < n`, the window conditions live in `F_{ℓ^f}` and the Frobenius descent law (fold note §6⅞, exact) gives the accident rate
  `ℓ^{−d}` for sets of Frobenius period `d`, an **exact structured deviation** from the naive `ℓ^{−f}`: the `ℓ`-adic tree, through Frobenius, reproduces
  the fold tree from rung `r` up, and equidistribution fails in a computable way.
- At the field prime, rung `≥ n`, the Frobenius orbit of a point is the point: the residue field contains the whole fold tree as rational points, the
  `p`-adic tree (Teichmüller digits of `ω^k`) carries no information about the arrangement of the `N/2` conjugate primes among the Galois group, and the
  residues `V(ω̄^k)` have no ultrametric structure in `k`. Equidistribution there is a sum-product question, not an ultrametric one.

**The fence in the tree of primes `[P]`.** For a ternary element `V` of weight `s`, heights give `|N(V)| ≤ s^{N/4}`, so a prime above `ℓ` of rung `r`
can divide `V` only if its norm fits: `ℓ^{N/2^r} ≤ s^{N/4}`, i.e.
> **`log₂ ℓ ≤ 2^{r−2}·log₂ s`.**
`[X]` (2026-10-22, §9.8) This fence is not sharp: the primes above a rung-`r` prime are **extended** from `Q(ζ_{2^r})` (inert in the rest of
the tower), so divisibility descends fibrewise and the relevant weight is that of a fibre, `≤ 2^{r−1}`, not `s`. The sharp fence is
`log₂ ℓ ≤ (r−1)·2^{r−2}`, independent of `N` and `s`; see §9.8. At 255 bits the fence is between rungs 7 and 8, not 5 and 6.
At `s = N/4 = 2^{22}` the allowance is `22, 44, 88, 176, 352, …` bits at rungs `2, 3, 4, 5, 6, …`. **For 255-bit primes the fence is between rungs 5
and 6**: no 255-bit prime `≡ 1 mod 32` but `≢ 1 mod 64` divides any ternary element of weight `≤ 2^{22}`, while primes `≡ 1 mod 64` can. By
Chebotarev, primes at rung `≥ r` have density `2^{1−r}`, so the accident-capable 255-bit primes are a `1/32` fraction, and the field prime sits far
below the fence (rung `32`). Small primes sit above their rung's fence only when `ℓ ≤ s^{2^{r−2}}`: this is the fold note's "sporadics are small-prime
coincidences" with the exponent made explicit.

**Where the problem sits.** The divisor of `V_T` is one object spread over the tree: its total mass is capped by the archimedean size (product
formula), each prime point at rung `r` costs `(N/2^r) log ℓ`, low rungs are expensive and host accidents only for small `ℓ`, and the leaves (`r ≥ n`)
host them cheaply, at most `N log₂ s/(4b) ≈ N/46` points per element. **The averaged theorem is the statement about the ensemble of leaves**
(Chebotarev over primes of rung `≥ n`, Poisson statistics measured); the mass law of the fold note is the Euler product over rungs, truncated at
rung `log₂ N` with geometric error. **B is the statement about one leaf**: that its `N/2` cheap prime points, which the budget allows in number,
are not arranged in an interval of length `N/128`. Nothing in the tree above the leaf constrains the arrangement at the leaf: the lower rungs are
explained by the fold, the leaves are mutually independent in every proved sense, and the one leaf we need has no Frobenius, no descent, and no
ultrametric handle. That is the precise location of the conjecture: at a leaf of the prime tree, below the fence, in the arrangement variable.

### 9.7 At the leaf: the arrangement variable disappears in the tail, and the leaf problem is a quantitative uncertainty principle over `F_p` (2026-10-22) `[P]` unless marked

**The reduction `[P]`.** For a pair-free ternary `T` let `ν(T) = |Z(T)| = #{k odd : p_k(T) ≡ 0 mod p}`, the number of odd-frequency zeros of the
`F_p`-DFT of `1_T − 1_{−T}`, and `ν(N, p) = max_T ν(T)` over nonzero pair-free `T`. If `ν(N_v, p) < h_o,v = N_v/128` at a level, then no non-closed set
satisfies the odd window there, so the shell recursion is **exact**: `𝒩(p; N_v, j, h_v) = 𝒩(p; N_v/2, j/2, ⌊h_v/2⌋)`. Hence
> **if `ν(N_v, p) < N_v/128` for every level `N_v ≤ N`, then `𝒩(p; N, j, h)` equals its characteristic-zero value (the fold-closed sets) exactly, and
> B holds at the prize ratio with no error term and no independence hypothesis.**
In the tail regime the window shape, the runs, the dilates and the interval structure all drop out; what remains is one Galois-invariant number per
level, the maximal number of conjugate primes above `p` dividing a ternary sum of roots of unity. The arrangement variable was the right description
of the major-arc regime (counting bad sets above one); at the prize ratio every level is in the tail and the problem is a size statement after all.

**The three values of `ν`.**
| | `ν(N, p)` | at `b = 255`, `N = 2^{24}`, `s = N/4` |
|---|---|---|
| over `C` | `0` (Lam–Leung) | `0` |
| heights (Parseval, AM–GM) | `≤ N log₂ s / (4b)` | `N/46` |
| random model (where `#T·C(N/2, m)p^{−m} ≈ 1`) | `≈ 0.8 N/b` | `N/320` |
| needed for B at the prize ratio | `< 2N/b` (`= N/128`, since `c*/(4(b−λ)) ≈ 2/b`) | `N/128` |
Exhaustive at `N = 16`: `ν = 2, 1, 0, 0, 0` at `p = 17, 97, 257, 7681, 65537`, each at or below the heights value, zero once `b ≥ 8`.

**The conjecture in this form.** **(U)** For every 2-power `N`, every prime `p ≡ 1 mod N` with `b = log₂ p`, and every nonzero pair-free ternary `T ⊂ μ_N`:
`ν(T) < 2N/b`. Equivalently: *the `F_p`-DFT of a `±1/0` pair-free vector of length `N` has fewer than `2N/log₂ p` zeros among the odd frequencies.*
(U) at all levels implies B at the prize ratio exactly. Heights prove (U) when `N log₂(N/2)/(4b) < 2N/b`, i.e. `log₂(N/2) < 8`, **conductor `≤ 256`**;
at conductor 512 the heights value is `4.0` against the threshold `4.01` (the knife-edge of §9.2), and from 1024 on (U) is open. The random model
has a factor `2.5` of room. (U) is the uncertainty principle of the problem: over `C` a pair-free ternary vector has no odd-frequency zeros at all;
over `F_p` with `N | p − 1` the Vandermonde minors can vanish, intervals of zeros are bounded by MDS (`< 2s` consecutive), coset indicators reach
`N − w` zeros but are excluded by pair-freeness, and the truth for pair-free ternary vectors sits between `N/320` and `N/46`.

**The ramification form `[P]`.** With `φ_T(X) = Π_{x∈T}(1 − xX)/(1 + xX)`, a rational function of degree `s` with `φ_T(−X) = 1/φ_T(X)`,
`log φ_T = −2Σ_{k odd} p_k(T) X^k/k`, so the number of leading vanishing odd power sums is `(e_0 − 1)/2` with `e_0` the ramification index of
`φ_T` at `X = 0` over the value `1`; over `C`, `e_0 = 1`. Riemann–Hurwitz gives total ramification `2s − 2`; B for the interval from `1` says the
fibre over `1` carries less than `1/32` of it at the single point `0`, modulo `p`. The ideals `I_m(T) = (p_1, p_3, …, p_{2m−1})(T)` increase with `m` from
`(p_1(T))`, of norm `≤ s^{N/4}`, to the full odd window, where the ideal is a power of `(1−ζ)`: no odd prime divides all odd power sums of a pair-free
set (the `±1`-vector argument works modulo every odd prime). B interpolates between these two exact endpoints.

**What is tractable here `[D]`.** (U) is a statement about one integer-valued function of `T`, invariant under Galois and rotation, with proved
value at conductors `≤ 256`, a measured value at tiny conductors, and a clean random prediction. The lane can measure `ν(N, p)` exhaustively at
`N = 32` and by search at `N = 64, 128` over many primes to find the constant in `ν ≈ cN/b` and whether it ever exceeds the random value; that is the
first time the leaf problem has a single number to compare. On the proof side the target is any improvement of the heights bound on the number of
conjugate primes dividing `p_1(T)` by a factor `2.8`, which cannot come from the archimedean size of `p_1(T)` alone (it is tight for typical `T`) and
must use that the divisor's points are all **degree-one primes above the same `p`**: `Π_{k∈Z}𝔭_k | p_1(T)` with `|Z| = m` means `p_1(T) ∈ 𝔞_Z`, and
the question is whether `𝔞_Z` for `|Z| ≥ 2N/b` can contain a ternary element at all, for any `Z`. This is cube emptiness for every window of size
`2N/b`, the union over `C(N/2, 2N/b)` windows of the statements of §9.2; the random model says the union has `2^{−1.2N}` expected members.

### 9.8 (U) across the tree: it is not a property of the split prime; what the split prime alone has is the interval (2026-10-22) `[P]` unless marked

**Non-split primes have only ball windows.** For `ℓ` of rung `r < n` (`ℓ ≡ 1 mod 2^r`, `≢ mod 2^{r+1}`), `⟨ℓ⟩ = U_r = {k ≡ 1 mod 2^r}` in `G = (Z/N)^×`,
the primes above `ℓ` in `Q(ζ_N)` are indexed by `G/U_r`, and `σ_k(V) ∈ 𝔩_c ⟺ k ∈ cU_r`: the zero set of `V_T` at `ℓ` is a union of cosets of the
ball subgroup. **A non-split prime cannot see an interval; its only windows are balls.** Moreover `ℓ` splits completely in `Q(ζ_{2^r})` into the
degree-one primes `𝔮_c`, each inert up the rest of the tower, so `𝔩_c = 𝔮_c O_N` and, by the basis `{ζ^e : e < N/2^r}` over `Z[ζ_{2^r}]`,
> `V_T ∈ 𝔩_c ⟺ every fibre sum `c_e = ζ^{−e}Σ_{x∈T∩ζ^eμ_{2^r}} x ∈ Z[ζ_{2^r}]` lies in `𝔮_c`,`
a pair-free sum of `2^r`-th roots of unity of weight `≤ 2^{r−1}` lying in a degree-one prime of norm `ℓ`. So **"`𝔩 ∤ V_T` for all pair-free
`T ⊂ μ_N`" is exactly the one-condition statement at conductor `2^r` for the prime `ℓ`, which is a leaf prime of conductor `2^r`.** The tree of primes
of conductor `N` is self-similar: its rung-`r` primes are the leaves of conductor `2^r`, and the statement at rung `r` is the leaf statement there.
Pair-free sets also have full Frobenius period at every rung (their Frobenius orbits are maximal), so the descent law's enhancement never applies
to them: there is no structured excess at non-split primes beyond the fold.

**The fence, corrected `[P]`.** Heights at conductor `2^r`: `|N(c_e)| ≤ (2^{r−1})^{2^{r−2}}`, so a rung-`r` prime can divide a ternary `V_T` only if
> **`log₂ ℓ ≤ (r−1)·2^{r−2}`:** `1, 4, 12, 32, 80, 192, 448, 1024, 2304` bits at rungs `2..10`.
Checked exactly at `N = 16` for `ℓ = 5, 13, 29, 37` (rung 2, fence 1 bit): no pair-free `T` has `V_T` in a prime above `ℓ`, via the relative norm to
`Z[i]`. So the "random count" `3^{N/2}/ℓ^{N/4}` of §9.6-style reasoning is wrong for non-split primes: the descent forces structure, and e.g. `ℓ = 5`
is accident-free although that count is exponentially large. For 255-bit primes: **rungs `≤ 7` are accident-free for every ternary element; rung 8
is the open tail (the conductor-256 instance of §5.9999); rungs `≥ 9` are major-arc at a single prime** (conductor-512 one-condition problem,
`3^{256}/2^{255} ≈ 2^{151}` accidents expected), as is the leaf.

**(U) across the tree.** For the leaf prime of conductor `2^r`, (U) reads `ν < 2·2^r/b`, heights give `ν ≤ (2^r/4)(r−1)/b`, so
> **heights prove (U) at conductor `2^r` for every prime, for all `r ≤ 9`;** the ratio heights/needed is `(r−1)/8`: `1` at conductor 512, `1.125`
> at 1024, `2.75` at `2^{24}`.
For a rung-`r` prime `ℓ` of conductor `N` the same statement bounds the number `m` of primes above `ℓ` dividing `V_T`: `m ≤ (r−1)2^{r−2}/log₂ ℓ`,
and (U) asks `m < 2^{r+1}/log₂ ℓ`; these agree for `r ≤ 9`. **The first open instance of (U) in the prize tree is rung 10:** a 255-bit prime
`ℓ ≡ 1 mod 1024`, `≢ mod 2048`, with heights allowing `9` of its `512` primes to divide a pair-free sum of 1024th roots of unity and (U) requiring at
most `8`; the slack is `9` bits, the weight must exceed `ℓ^{9/256} ≈ 499` of `512`, the full section is excluded by the 2-adic bit, and the survivors
force `𝔞_Z (1−ζ)^j` principal for a 9-set `Z` of conjugate primes, `j ≤ 9` (the only ideals of norm below `12289 = 12·1024+1` are powers of `(1−ζ)`):
the same shape as the B knife-edge of §9.2–9.4, one conductor higher.

**So: is (U) a property of the split prime?** No. (U) is a property of pairs (conductor, leaf prime of that conductor), self-similar down the tree,
proved by heights for conductors `≤ 512` at every prime, with difficulty ratio `(r−1)/8` growing with the conductor. **What is special to the fully
split prime is not (U) but the existence of windows that are not balls.** Every non-split prime is forced into a ball window, which descends to its
rung and is governed there by (U) at that conductor; the field prime, split to the top, is the only place where the Reed–Solomon interval window
can be imposed, and the interval does not descend. (U) at the leaf implies B at the prize ratio (§9.7); the interval enters only through the
knife-edge correction (`ν ≤ h_o − 1` versus `ν ≤ h_o`) and through nothing else.

**Consequences.** If B holds: a Sanov theorem for Reed–Solomon codes on 2-power subgroups, hence value-set statistics of odd polynomials on `μ_N`
at exponential precision, equidistribution of ternary vectors modulo the interval ideals, a sum-product statement for 2-power subgroups at
exponential strength, the prize's safety half, and FRI soundness up to the structured threshold. If B fails: a prime `p` and a conductor `N` at
which the odd Reed–Solomon code has exponentially many tilted codewords, i.e. an exceptional ideal lattice with short vectors beyond the fold, a
finite-field analogue of a Pisot phenomenon for the root of unity `ζ̄_N` (the balanced-ternary expansions in base `ζ̄_N` modulo `p` would fail to
equidistribute), an attack on the proximity gap beyond the structured families at that prime, and the collapse of the random model for small
subgroups at exponential scale. The distributions in play: Bernoulli for the signs, hypergeometric and binomial for the tower refinement and the set
sizes, Poisson for accident counts across primes, normal for the archimedean side (the Gaussian spectrum of a generic direction, which is heights),
log-normal for the products, and Sanov's large deviations of types for the per-level input, which is the right one.

### 9.9 Statistics over primes, orbits and lattices: what averaging proves and where it stops (2026-10-24) `[P]`/`[D]`/`[M]` as marked

**The question.** A STARK's soundness error is a probability over the verifier's coins for a fixed, public field. Can B be replaced by a
statement averaged over primes (the pattern of primes below the prize prime), by equidistribution or divergence in homogeneous dynamics, or by
recurrence (Poincaré, or its quantum form)? Harness `o026wn` for the numbers.

**9.9.1 Which randomness the protocol has `[P]`.** The field prime is a parameter the adversary knows before choosing the words; the only coin
is the challenge, and the challenge is exactly what the count `𝒩(p; N, j, h)` averages (tube reduction). A theorem "B holds for all but a
`2^{−λ'}` fraction of 255-bit primes `p ≡ 1 mod 2^{32}`" is a soundness theorem for a *different* protocol, one that derives the field from the
transcript: that protocol gets error `ε* + 2^{−λ'}`; the fixed-field protocol gets nothing, as "most 255-bit integers are not squares" says
nothing about one integer. Its cryptographic value would be the standard one: it would turn Assumption SR (§3′) into "the deployed prime is a
random member of a provably mostly-good family", the formal content of "no special structure", as for random RSA moduli. So a prime average is
worth proving if it is cheaper than the per-prime statement. It is not (9.9.2).

**9.9.2 The prime average is the per-prime problem `[P]` for the identity and the bounds, `[D]`/`[M]` for the model.** Let `F_v(p) = 1` when (U)
fails at `(N_v, p)`: some pair-free ternary `T` of conductor `N_v` has `ν_p(T) ≥ h_o = d/64`, `d = N_v/2`. Exactly,
```
Σ_p F_v(p)  ≤  Σ_T #{p : ν_p(T) ≥ d/64},
```
and heights bound the inner count: `N(T) ≤ s^{d/2}` gives `Σ_p ν_p(T) ≤ (d/2) log₂ s / b`, hence
```
#{p : ν_p(T) ≥ d/64} ≤ ⌊32 log₂ s / b⌋ ≤ ⌊32 log₂ d / b⌋ :   1 prime per T for d ≤ 2^15,  2 for d ≤ 2^23,  3 at the prize conductor d = 2^31   (b = 255).
```
So a (U)-failure at `(N_v, p)` is charged to a ternary `T` of weight `s ≥ p^{1/32} ≈ 251` and norm `≥ p^{d/64}`, and each `T` pays for at most
three primes in the whole prize range. The question is how many `T` have such norms. At conductor 1024 (`d = 512`, threshold `N(T) ≥ r^8 =
2^{2040}`): Parseval for the trace form gives `Σ_{k odd} |T(ζ^k)|² = d·s` exactly, and modelling the `d/2` pair-values `|T(ζ^k)|²/s` as
`(d/2)·Dirichlet(1, …, 1)` (exponentials conditioned on Parseval) gives, in nats, with `n = d/2`,
```
E[ln N(T)] = n(ln s − γ) + 1/2 + O(1/n),        Var[ln N(T)] = (π²/6 − 1)·n + O(1)        [D]
```
(independent exponentials would give `π²/6` per frequency; the one constraint removes exactly `1`, the variance of the common scale, since
`Σ ln E_k = n ln(mean E) + Σ ln(E_k/mean E)`). Measured, 4000 random `±1` polynomials per conductor `[M]`: at `d = 512` mean `2091.1` bits
(closed form `2091.5`), sd `18.5` (closed form `18.5`; independent model `29.6`), and the fraction with `N(T) ≥ 2^{2040}` is `0.996`; at
`d = 128, 256` the means agree to `0.3` bits and the sds to `2 %`. Hence essentially every full-weight ternary `T` at conductor 1024 has norm
above `r^8`: the heights' charge is vacuous, `Σ_p F_{10}(p) ≤ 3^{512} ≈ 2^{812}` against `≈ 2^{238}` primes `≡ 1 mod 1024` of 255 bits. The
random model predicts `Σ_T Σ_p 1[ν_p(T) ≥ 8] ≈ 3^{512}·2^{238}·C(256, 8)·2^{−2040} ≈ 2^{−940}` pairs `(T, p)` in the whole range `[C]`. The
gap between `2^{812}` and `2^{−940}` is the statement that the integers `N(T) ≈ 2^{2091}` are not divisible by the eighth power of a 255-bit
prime: a powerful-value statement for the norm form of degree 512 restricted to ternary inputs, with no analytic handle. It is B's arithmetic,
not less. Averaging over primes buys nothing that heights do not already give per prime: all primes at conductors `≤ 512` (§9.2, §9.8), none
at `1024` and above.

**9.9.3 Equidistribution and divergence `[D]`.** Two readings of B in the space of lattices.
(i) *Non-divergence.* `𝔞_W ⊂ Z^d` has index `p^{h_o}`; a ternary vector has coefficient norm² `≤ d`; the Gaussian heuristic for the shortest
vector is `λ₁² ≈ (d/2πe)·p^{2h_o/d}`, so the ratio ternary/GH is `2πe·p^{−2h_o/d} = 2πe·2^{−255/32} = 1/14.7`: B at every level follows from
"every `𝔞_W` with `|W| = d/64` has `λ₁ ≥ GH/3.83`", i.e. the packet `{𝔞_W}` of `C(d/2, d/64) ≈ 2^{0.116 d}` ideal lattices stays out of a
fixed cusp neighbourhood. This is the shape of quantitative non-divergence (Kleinbock–Margulis), which bounds the *fraction* of a polynomial
trajectory inside the cusp by a power of the cusp depth. Our family is not a trajectory but a finite set indexed by subsets, and the fraction
needed is below `1/|packet| = 2^{−0.116 d}`; no non-divergence or equidistribution theorem has exponential error terms. The torus orbits
themselves (ideal lattices of a fixed field under the Arakelov torus) are compact, so divergence, the phenomenon of singular vectors (Dani
correspondence), does not occur here at all.
(ii) *Exact membership in a compact group.* In the Arakelov class group `Pic⁰(K_v)` (torus of dimension `d/2 − 1`, which is `255` at conductor
1024), `T ∈ 𝔞_W` reads `θ_W·[𝔭] = [(T)𝔟^{−1}]` for an integral `𝔟` of norm `N(T)/p^{h_o} ≤ 2^{264}`; for a `W` without symmetry `θ_W` is
invertible on the torus (its character values `Σ_{k∈W} χ(k)` vanish only for `W = uW`), so the exceptional set `E_v` is a finite set of at most
`2^{812+264+48}` points, of Haar measure zero. "For almost every Arakelov class B holds" is therefore trivial, and the measure-rigidity type of
theorem (Einsiedler–Katok–Lindenstrauss for Littlewood: exceptions of dimension zero, no rate) has nothing to add: the question is whether one
specific point `[𝔭]` lies on `E_v`, an exact algebraic condition (principality of `𝔞_W·𝔟·(T)^{−1}`) that nearness statements cannot see. Hecke
equidistribution of prime classes in `Pic⁰` is the strongest equidistribution available; resolving `E_v` to precision `p^{−1}` in `d/2 − 1`
directions needs `≈ p^{d/2−1}` Hecke characters against `≈ 2^{238}` primes: the §7′ statement "GRH is silent below `√p`" in geometric form, the
torus has as many dimensions as the prime has bits. Equidistribution reproduces the random model (Siegel's mean value theorem *is* the random
count) and cannot certify one lattice.

**9.9.4 Recurrence `[P]` for the identities, `[D]` for the thresholds.** Write `Z(ξ; 1)/2^N = ⟨+|U_ξ|+⟩` with `U_ξ = ⊗_{x∈μ_N} diag(1, ψ(f_ξ(x)))`
on `N` qubits and `|+⟩` the uniform superposition: `Z_j(ξ)` is the return amplitude in the weight-`j` sector and the dilation orbit `c ↦ cξ`
is time evolution under `H = diag(f_ξ(x)/p)`. The time average of the return amplitude is the projection on the zero-energy eigenspace (von
Neumann's mean ergodic theorem): `p^{−1}Σ_c Z_j(cξ) = #{A : |A| = j, f_ξ(A) = 0}`, which is Law 4 (trace law). Poincaré recurrence and its
quantum form (Bocchieri–Loinger) say the state returns ε-close to itself: here exactly, at `c = p`, since the spectrum is `p^{−1}Z`. The
nontrivial version is Dirichlet's theorem: all `N` phases within `1/4` of zero at some `1 ≤ c ≤ 4^N`, which is below the period `p` only for
`N ≤ b/2 = 127`, conductor 128 and below, inside the heights' reach. Above that the clock has fewer ticks than the system has modes and
recurrence is trivial. Recurrence is therefore the orbit average, which reaches half the margin (§4, Law 4); the missing half is the sign of
`E_j(ξ)` across directions, invisible to any average. The same holds for moments over directions: the absolute-value method's error is
*additive*, at most `(1/3 + 2√3/π)^d = 1.436^d` for the ternary count (the mean of `|1 + 2cos θ|`), independent of the number of conditions
`m` (MacWilliams: `Σ_c Π_e w(c_e) = p^{m−d} Σ_{u∈C^⊥} Π_e ŵ(u_e) ≤ p^m ŵ(0)^d / p^d`), so it proves the random count where the random count exceeds
`1.436^d` and never proves an exclusion (count zero) at any order; Markov on a lower moment inherits the additive error.

**9.9.5 What averaging does prove.** (a) All primes, every rung, at conductors `≤ 512`: heights, the only statement uniform over the pattern of
primes (§9.2, §9.8). (b) At every prime, the dilation-orbit average (Law 4) and the second moment over directions: half the margin (§4).
(c) The identity `Σ_{|W|=h_o} #{T ∈ 𝔞_W} = Σ_T C(ν(T), h_o)`: the average over windows *is* the statement, not a relaxation of it. (d) Random
pencils are Poisson at the random rate (experiment lane, fold note §6.985): random words, not adversarial ones. The pattern of primes below the
prize prime is safe exactly where each prime is safe individually, and no average crosses conductor 1024.

**Status.** The prize is not proved.

### 9.10 The powerful-value statement: exact forms, why it has no lever, and what it costs (2026-10-24) `[P]`/`[D]` as marked

**The statement.** Fix a conductor `N_v = 2d`, a prime `p ≡ 1 mod N_v` with `ζ ↦ a`, and the prize ratio `m = h_o = d/64`. (PV): no pair-free
ternary `T = Σ_{e<d} t_e ζ^e`, `t_e ∈ {0, ±1}`, has `T(a^k) ≡ 0 mod p` for `m` odd `k` (for the window itself, `W = {1, 3, …, 2m−1}`). Four
exact forms `[P]`:
1. *Ideal.* `T ∈ 𝔞_W = Π_{k∈W} 𝔭_k`: the norm `N(T) = Π_{k odd<d} |T(ζ^k)|²` is divisible by `p^m` through `m` distinct degree-one primes,
   `N(T) = p^m·N(𝔟)`, `𝔟` integral (at conductor 1024, `N(𝔟) ≤ 2^{264}`, typically `2^{51}`).
2. *Polynomial.* `R_W(x) = Π_{j<m}(x − a q^j)`, `q = a²`, a `q`-Pochhammer polynomial with coefficients `(−1)^i q^{i(i−1)/2}[m, i]_q a^i`,
   divides `T(x)` in `F_p[x]`: `T` is a ternary multiple of `R_W` of degree `< d`. Pigeonhole guarantees a ternary multiple only in degree
   `≥ m·b` (`2040` at conductor 1024); the random model puts the least degree near `m·log₃ p ≈ 1290`; (PV) says `512` is too small.
3. *Code.* The multiples of `R_W` of degree `< d` form the negacyclic code of length `d` whose roots are `m` consecutive odd powers of `a`;
   the Berlekamp (negacyclic BCH) bound gives Hamming distance `≥ m + 1`, which is the MDS statement `s > h_o` of §5½, and says nothing about
   the Euclidean minimum. (PV) is a statement about the Euclidean minimum of the Construction-A lattice of a BCH-type code, for which no
   bound beyond the Hamming one is known.
4. *Lattice.* `𝔞_W ⊂ Z^d` has determinant `p^m`; ternary vectors have coefficient norm² `s ≤ d`; the Gaussian heuristic puts
   `λ₁² ≈ (d/2πe)·p^{2m/d} = 14.6·d`. So (PV) follows from `λ₁(𝔞_W) > GH/3.82`: a gap-SVP question with the **same gap at every conductor**,
   in dimension `d` from `512` to `2^{31}`. Harness `o026wo` for every constant below.

**No small model `[D]`.** For a prime of any size `b`, (U) at conductor `N_v` asks for `m ≈ 2N_v/b` zeros, so `det 𝔞_W = p^m ≈ 2^{2N_v} = 2^{4d}`,
independent of `b`; and the heights ratio `(r−1)/8` is `b`-free (§9.8). Every instance of the first open case is therefore a 512-dimensional
lattice of determinant `≈ 2^{2048}` with the ternary question. The horizon of the open statement is dimension 512; there is no toy.

**Why heights stop at 512, as a gap statement `[P]`.** For every nonzero `α ∈ 𝔞_W`, `N(α) ≥ N(𝔞_W)` and AM–GM give coefficient norm²
`|a|² ≥ N(𝔞_W)^{2/d} = p^{2m/d} = p^{1/32} = 249.7` at the prize ratio, for every `d`. This is the free gap-SVP certificate that every ideal
lattice carries, of gap `√(d/2πe)` below GH. It excludes ternary vectors iff `249.7 > s` for all admissible `s`, i.e. iff `d < 249.7`:
conductor 256 outright, conductor 512 up to the full section and the 2-adic bit (§9.2), nothing from 1024 on, where the ternary box reaches
above the floor. The AM–GM gap `√(d/2πe)` equals the ternary gap `3.82` exactly at `d = p^{1/32}`: the knife edge is the crossing of the two gaps.

**Extremality is lost above 512 `[D]`.** Write `A(T) = s/N(T)^{2/d}`, the AM/GM ratio of `(|σT|²)_σ`. `T ∈ 𝔞_W` forces `A(T) ≤ s/249.7`. A random
`±1` polynomial has `A → e^γ = 1.78` (§9.9.2), so typical elements meet the constraint as soon as `d ≥ 1.78·249.7 = 445`: from conductor 1024
on a failure need not be flat, it need only lie in the wrong ideal, and membership in an ideal has no archimedean shadow. At conductor 512 a
failure had to be extremal (`A ≤ 1.025`), and extremal objects carry structure: the 2-adic bit and principality of §9.2–9.4.

**Flatness is not a lever `[D]` (Sanov count).** To exponential order, the number of ternary `T` of weight `s` with `A(T) ≤ A` is
```
C(d, s)·2^s·exp(−(d/2)·D(A)),    D(A) = y ln y − y + 1 − ln Γ(y) − (y − 1) ln A,    ln y − ψ(y) = ln A,
```
the relative entropy to `Exp(1)` of the tilt `Gamma(y, y)` (mean 1 is forced by Parseval, §9.9.2; `D(e^γ) = 0`, `y = 1`). The expected number of
ternary `T` flat enough to have `N(T) ≥ p^{d/64}` at the prize prime (log₂):

| `d` (conductor) | `s = 250` | `251` | `252` | `253` | `254` | `255` | `s = d` |
|---|---|---|---|---|---|---|---|
| 256 (512) | −204 | −64 | −15 | +13 | +31 | +44 | +52 |
| 512 (1024) | −229 | +62 | +169 | +236 | +285 | +324 | +507 (Gaussian regime: `0.996·2^{512}`, §9.9.2) |
| 1024 (2048) | −905 | −323 | −108 | +27 | +125 | +202 | +810 |

At conductor 512 flat-enough ternary vectors exist in abundance from weight 253 on and the exclusion came from arithmetic (heights to 250, the
2-adic bit for the full section, principality for the rest, §9.4); at 1024 and above they exist at every admissible weight. The lane's flatness
search (spectral note item 11) will find flat sequences; that is the expected outcome and is evidence of nothing.

**Why no analytic tool reaches it `[D]`.** (a) Liouville/heights: exhausted above. (b) Transcendence-style extrapolation (zeros at `m` points
force a zero at an `(m+1)`-st, then MDS) fails: `T = R_W·Q` leaves the cofactor `Q`, of degree `< d − m`, free; nothing propagates. (c) Theta
series: `Θ_{𝔞_W}` has weight `d/2` and level `p²` up to a power of 2; (PV) is the vanishing of its coefficients at `n ≤ d`, far below the level,
where the Eisenstein/Siegel mass is `≈ 2^{−990}` (conductor 1024) and the Deligne bound on the cuspidal part is `≍ n^{(d−2)/4}`: theta series are
blind below the Hermite scale. (d) Equidistribution, prime averages, recurrence: §9.9. (e) Coding bounds: Hamming only (form 3).

**Complexity placement `[D]`.** GapSVP with a constant gap is NP-hard in the worst case (Khot 2005, randomised reductions; Haviv–Regev for
`2^{(log d)^{1−ε}}`) and has coNP certificates only for gaps `≥ √d` (Aharonov–Regev; `√(d/log d)` later); our gap `3.82` is constant while `d`
runs to `2^{31}`. The ideal structure contributes exactly the AM–GM certificate of gap `√(d/2πe)`, sufficient for `d < 249.7` and never again;
the other known structure of power-of-two cyclotomic ideals (units, Stickelberger, the quantum CDW reduction) produces short vectors rather
than excluding them.

**The cost of the first open instance at `r` `[D]`.** Conductor 1024, `W = {1, 3, …, 15}`, `d = 512`, `det = r^8`, radius² `512`. In the GSA model
with a BKZ-`β` basis the enumeration tree has `max_k vol(B_k(√512))/Π_{last k}‖b_i*‖ = max_k (35/k)^{k/2}·δ_β^{k(d−k)}` nodes: `2^{715}` for
`β = 70`, `2^{507}` for `120`, `2^{329}` for `200`, `2^{219}` for `300`, `2^{185}` for `350`; no `β ≤ 800` brings the tree to `2^{64}`. The certificate
is a full SVP solve in dimension 512, about `2^{0.292·512} = 2^{150}` by the best sieves, against records near dimension 190. A hybrid (guess `g`
ternary coordinates, enumerate the rest) does not help: `3^g` guesses against an enumeration that stays infeasible for `d − g ≥ 400`. And this
would certify one of the 23 open levels; the top level has dimension `2^{31}`.

**Corrections and clarifications.** `[X]` The parenthetical in §9.9.4, "MacWilliams: `Σ_c Π_e w(c_e) = p^{m−d}Σ_{u∈C^⊥}Π_e ŵ(u_e) ≤ p^m ŵ(0)^d/p^d`",
is not an inequality: the dual sum is signed and dropping its `u ≠ 0` terms is not a bound. The correct statement is §5.9995's: the absolute
first moment equals `p^m·1.436^d·(1 + T_abs)` exactly, `T_abs` the signed dual sum, and `p^m·1.436^d` is the method's ceiling under the random
model `[D]`, not a proved bound; the conclusion of §9.9.4 (absolute values never certify an exclusion) stands as a ceiling. The phrase "all
primes at conductors `≤ 512`" in §9.9.2/§9.9.5 means: every 256-bit prime at conductor 512 (§9.2), and at `b = 254.86` the §9.4 residue
(principality of `𝔞_W(1−ζ)^j` with a near-flat generator, weights 251–255).

**Verdict.** (PV) is not tractable: not analytically (nothing sits between heights and the random model, and above conductor 512 a failure
would be a typical object in the wrong ideal), not through a weaker flatness statement (flat ternary vectors are abundant), not computationally
at `r` (an SVP in dimension 512 for the first level alone), and not through a small model (none exists below dimension 512). What stays
tractable is the conditional theorem (§4), the designers' rule (§3′), and the placement above. The prize is not proved.

### 9.11 What can be done algebraically: the knife-edge residue at BLS12-381 is one class in `Cl(Q(ζ_64)) ≅ Z/17` (2026-10-24) `[P]` for the lift, `[T]` for the characters and counts

**Squares, taken literally.** Four "square" techniques and what each does here. (i) *Genus theory / 2-descent* (squares in the class group): vacuous,
because `h(Q(ζ_{2^n}))` is odd (Weber); `Cl` has no 2-torsion and every class is a square. The same fact is what makes the odd part clean: for
odd `ℓ`, `Z_ℓ[G]` is a product of discrete valuation rings (`G` is a 2-group), `Cl ⊗ Z_ℓ = ⊕_χ Cl_χ`, and Mazur–Wiles gives
`|Cl_χ| = |B_{1,χ^{−1}}|_ℓ^{−1}`. (ii) *Pell / the relative norm* `T(ζ)T(−ζ) = E(ζ²)² − ζ²O(ζ²)²`: the fold is a difference of squares, the norm to
the next level; it descends ball windows and not the interval (§5⅞). (iii) *Gauss and Jacobi sums*: the AM–GM-extremal (perfectly flat, `|σJ|² = p`)
elements of `Z[ζ_N]`; they generate the Stickelberger windows, half-size sets with `θ ∈ S`; the interval is not one (`θ_W ∉ S`, §9.4). (iv) *The
square sieve*: detects squares through Jacobi symbols; the detector does not match "divisible by the `m`-th power of a 255-bit prime through `m`
distinct degree-one primes". What (i) leaves is the right tool, and it closes a level.

**The lift `[P]`.** Let `𝔭 = (r, ζ_512 − a)`, `𝔭_k = σ_k^{−1}(𝔭) = (r, ζ − a^k)`, `𝔞_W = Π_{k∈W}𝔭_k = 𝔭^{θ_W}` with `θ_W = Σ_{k∈W}σ_k^{−1}` (so
`T ∈ 𝔞_W ⟺ T(a^k) ≡ 0` for `k ∈ W`). For `s ≤ 9` let `K_s = Q(ζ_{2^s})`, `𝔭^{(s)} = 𝔭 ∩ O_{K_s}` (a degree-one prime above `r`), `ι_s: Cl(K_s) → Cl(K_9)`
the extension map, `N_s = Σ_{u ≡ 1 mod 2^s} σ_u ∈ Z[G_9]`. Then `N_s[𝔭] = [Π_u 𝔭_u] = ι_s[𝔭^{(s)}]`, `θ_W` commutes with `N_s`, and `θ_W ι_s = ι_s θ_W^{(s)}`
with `θ_W^{(s)} = Σ_{k∈W} σ^{−1}_{k mod 2^s} ∈ Z[G_s]`. On the `ℓ`-part for odd `ℓ`, `ι_s` is injective (`N_{K_9/K_s} ∘ ι_s = [K_9 : K_s]`, a power of 2).
Hence
> **if `𝔞_W` is principal then `θ_W^{(s)} [𝔭^{(s)}] = 0` in `Cl(K_s)[ℓ^∞]` for every `s ≤ 9` and every odd `ℓ`.**
When `ℓ ∥ h(K_s)`, `Cl(K_s)[ℓ] = F_ℓ` with `G_s` acting through a character `ψ_ℓ`, `[σ_k^{−1}𝔮] = ψ_ℓ(k)^{−1}[𝔮]`, and the condition reads
`c_ℓ(W)·[𝔭^{(s)}] = 0` with **`c_ℓ(W) = Σ_{k∈W} ψ_ℓ^{−1}(k) mod ℓ`**. By Stickelberger (`θ = Σ_a {a/2^s} σ_a^{−1}` acts on `Cl_ψ` as `B_{1,ψ^{−1}}`) and
Mazur–Wiles, `ψ_ℓ` is the unique odd character with `B_{1,ψ_ℓ^{−1}} ≡ 0 mod ℓ` (Herbrand–Ribet: the `ω^i`-component of `Cl(Q(ζ_p))[p]` is nontrivial iff
`p | B_{p−i}`, i.e. iff `p | B_{1,ω^{−i}}`; the convention is checked there).

**The components `[T]`** (harness `o026wp`). `h(K_6) = 17`, `h(K_7) = 359057 = 17·21121`, `h⁻(K_8) = 10449592865393414737 = 17·21121·c₃`, `c₃ = 29102880226241`
prime, `c₃ ≡ 1 mod 64`; `h⁺(K_s) = 1` for `s ≤ 8` (Weber's problem, Miller 2014 for `s = 8`). For each of `(6, 17)`, `(7, 21121)`, `(8, c₃)` exactly one odd
`ψ` has `B_{1,ψ^{−1}} ≡ 0 mod ℓ`, and for the prize window `W = {1, 3, 5, 7}`:
```
c_17(W) = 9,      c_21121(W) = 18729,      c_{c₃}(W) = 8619613113108        (all nonzero).
```
So `θ_W` acts invertibly on all three components; in particular `θ_W ∉ Ann(Cl⁻(K_9)) ⊇ S⁻`, which settles the Stickelberger question of §9.2/§9.4
(spectral note item 10) without computing `S⁻`: principality of `𝔞_W` is **not** automatic, it is a condition on `r`.

**Theorem (one class computation closes the knife edge at `r`).** If the degree-one prime of `Q(ζ_64)` above `r` is not principal — `[𝔭^{(6)}] ≠ 0` in
`Cl(Q(ζ_64)) ≅ Z/17` — then `𝔞_W` is not principal for `W = {1, 3, 5, 7}` and all its dilates `jW` (`c_ℓ(jW) = ψ_ℓ^{−1}(j) c_ℓ(W)`), hence by §9.2–9.4 the
odd prize-ratio window at conductor 512 is **empty at BLS12-381**, and level 512 of B at `r` is closed. The same conclusion follows from `[𝔭^{(7)}]`
having nonzero 21121-part in `Cl(Q(ζ_128))`, or `[𝔭^{(8)}]` nonzero `c₃`-part in `Cl(Q(ζ_256))`. The class `[𝔭^{(6)}]` is a degree-32 class-group
computation (PARI `bnfisprincipal`): spectral note item 15. By Chebotarev in the Hilbert class field, the primes `≡ 1 mod 512` whose prime in `Q(ζ_64)`
is principal have density `1/17`, and those escaping all three tests density `1/(17·21121·c₃) ≈ 10^{−19}` `[D]`: the knife edge is closed by algebra for
all but a `10^{−19}` fraction of primes, and for `r` itself by one computation.

**Coverage of the all-window form (U) at conductor 512 `[T]`.** Of the `C(256, 4) = 174 792 640` windows, `10 285 568` (`5.88 %`) have `c_17 = 0`,
`504 064` have `c_21121 = 0`, `132 224` both, and `32 320` all three. The vanishing is structured, not random (the random expectation for all three is
`10^{−9}`): a vanishing `c_ℓ` means the four values `ψ_ℓ^{−1}(k)` form two antipodal pairs in `μ_{2^j}`, and the only ratios `u` with `ψ_ℓ(u) = −1` for all
three characters are `u ∈ {−1, −257}`. By stabiliser in `G_9`: `8 064` windows are `⟨−1⟩`-symmetric and `64` are cosets of `{±1, ±257}` — these descend to
real subfields (`K_9^+`, `K_8^+`) of class number 1, so there `𝔞_W` is principal for **every** prime and the class group can never help; `8 064` are
`⟨−257⟩`-symmetric and `16 128` are mixed (one antipodal pair, one `−257`-pair) — visible only to the new characters of conductor 512 (`ψ(257) = −1`),
whose class-group components are not computable. B needs only the interval, which the 17-component alone covers.

**The tree `[D]`.** The first open (U) instance of §9.8 (a rung-10 prime `ℓ`, conductor 1024, a 9-set `Z`, cofactor `(1−ζ)^j`) has the same shape:
`𝔞_Z` principal only if `c_17(Z)·[𝔭_ℓ^{(6)}] = 0`; `94.12 %` of the 9-sets have `c_17(Z) ≠ 0`, so for every rung-10 prime whose prime in `Q(ζ_64)` is
non-principal the instance is closed for those `Z`; the remaining 9-sets need the next components. The argument needs the cofactor to be a power of
`(1−ζ)`, which holds exactly at ratio `≤ 1.125` (slack below `log₂ 12289 = 13.6` bits); from rung 11 on the cofactor is free and the class group says nothing.

**What this changes for B at `r`.** Level 512 was the knife edge (§9.2: proved for 256-bit primes, residue at `b = 254.86`); it is now closed subject to
one class computation. Levels 1024 to `2^{32}` are untouched: there the cofactor `𝔟` of a failure has norm up to `2^{264}` and its class ranges over all of
`Cl` (§9.10), so principality is not forced and the components give no condition. The prize is not proved.

### 9.12 Siegel zeros, prime theorems, cyclotomic structure, divisibility: what each does above the knife edge (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**Exact class numbers `[T]`** (harness `o026wq`; `h⁻(2^n) = 2^n Π_{s≤n} N_{Q(χ_s)/Q}(−½B_{1,χ_s})`, one Galois orbit of new odd characters per
conductor, the norms as exact integer determinants; the three known values are reproduced):

| conductor | `h⁻` | bits | new primes |
|---|---|---|---|
| 64 | 17 | 4.1 | 17 |
| 128 | 359057 | 18.5 | 21121 |
| 256 | 10449592865393414737 | 63.2 | `c₃ = 29102880226241` |
| 512 | 6262503984490932358745721482528922841978219389975605329 | 182.0 | `76532353 · 7830753969553468937988617089` |
| 1024 | 146 digits (harness) | 483.6 | new part 301.6 bits, not factored |

None of `17, 21121, c₃` divides the new parts at 512 or 1024: the three small components are the same groups `Z/17, Z/21121, Z/c₃` at every
conductor up to 1024 (for the full class group modulo `h⁺ = 1`, known to 256, GRH at 512). Washington's theorem (for odd `ℓ` the `ℓ`-part of the
class number is bounded along the cyclotomic `Z_2`-tower) says this persists: each odd prime contributes a bounded, eventually stable component,
and the growth of `h⁻` (`×2^{119}` at 512, `×2^{302}` at 1024) is entirely new primes.

**Siegel zeros `[P]`, standard.** Exceptional zeros exist only for real characters; the real odd characters of 2-power conductor are `χ_{−4}` and
`χ_{−8}`, whose fields have class number 1. Every other odd character here is complex, and for complex `χ` one has `L(1, χ) ≫ 1/log f` effectively
(Landau–Page: no exceptional zero). So every new component has its generic size: `log₂(h⁻(2^s)/h⁻(2^{s−1}))` is `44.7, 118.8, 301.6` at
`s = 8, 9, 10` against the model `2^{s−3}(s/2 − log₂ 2π) + 1 = 44.2, 119.3, 301.7`. No component is small by accident; the computable ones are the
arithmetic accidents of small conductor (`17 | h⁻(64)` is the irregular-prime phenomenon of this tower). A Siegel zero would have made a component
small, hence computable; there are none. This is the mechanism behind the §7′ verdict "GRH is silent": the class groups are exactly as large as the
formula says.

**Prime theorems `[P]`/`[D]`.** (a) The pattern of primes `r ≡ 1 mod 2^{32}` is effectively equidistributed: Siegel–Walfisz is ineffective only
through a possible exceptional zero of a real character mod the modulus, and mod `2^{32}` those have conductor `≤ 8`. (b) Chebotarev in the Hilbert
class field gives the density of primes failing a component test: `1/17` for the 17-test, effective under GRH at 255 bits since the field has
degree 544 over `Q`. For the big components the class field has degree `h⁻ ≈ 2^{182}` (conductor 512) or `2^{484}` (1024), and no prime-counting
theorem, GRH included, says anything at 255 bits (`√x log D_H ≫ x`). So the prime-average form of the class-group argument is rigorous exactly for
the small components, which is what the knife edge uses and nothing above it does.

**Where the components see the interval `[T]`.** `c_ℓ(W) = Σ_{k∈W} ψ_ℓ^{−1}(k)` for the interval windows of successive levels:

| `ℓ` (conductor) | `{1,3,5,7}` (512) | `{1..15}` (1024) | `{1..63}` (4096) | `{1..127}` (8192) |
|---|---|---|---|---|
| 17 (64) | 9 | 0 | 0 | 0 |
| 21121 (128) | 18729 | 10097 | 0 | 0 |
| `c₃` (256) | 8619613113108 | 10186939291857 | 0 | 0 |
| 76532353 (512) | 61937098 | 9667000 | 28334144 | 0 |
| 7830753969553468937988617089 (512) | 1418505610385162784811976986 | 6566860286765092065900779352 | 3625219098104042357490995550 | 0 |

The 17-component is already blind to the level-1024 window; a component of conductor `2^s` is blind to intervals of length `≥ 2^{s−3}`. The two new
components at 512 cover, with the three old ones, every window at conductor 512 except the `8128` real-descending ones (`8064` antipodal, `64` Klein
cosets), where `𝔞_W` is principal for every prime. With the full class group of `Q(ζ_512)` one would have (U) at conductor 512 at `r` for every
non-real-descending window as soon as `[𝔭]` is nonzero in all five components; the two new components live in a degree-256 computation, out of
reach. The interval needs only the 17-component (§9.11).

**Divisibility: the class-group shadow of a failure above the knife edge `[D]`.** At level `2d ≥ 1024` a failure `T` has `(T) = 𝔞_W 𝔟` with
`N(𝔟) ≤ X := d^{d/2}/r^{d/64}`, so `−θ_W[𝔭_r] ∈ S_X := {[𝔟] : 𝔟 integral, N𝔟 ≤ X}`. Since `#{𝔟 : N𝔟 ≤ X} ≤ X·exp(Σ_{N𝔩≤X} 1/N𝔩 + O(1)) ≤ 2^{log₂ X + 10}`
(the prime-ideal sum is `≈ log log X + ½ ≈ 4`), while `|Cl| ≥ h⁻`:

| level | `X` | `h⁻` | `|S_X|/|Cl| ≤` |
|---|---|---|---|
| 1024 | `2^{265}` | `2^{484}` (exact) | `2^{−208}` |
| 2048 | `2^{1042}` | `2^{1213}` (model) | `2^{−162}` |
| 4096 | `2^{3109}` | `2^{2927}` (model) | vacuous |

A failure at level 1024 or 2048 at `r` requires the single class `−θ_W[𝔭_r]` to lie in a subset of relative size `2^{−208}`, resp. `2^{−162}`, of
`Cl(Q(ζ_{2d}))`; from 4096 on the cofactor set exceeds the class group and the condition is empty, the class-group form of the archimedean death
near conductor 1600 (§9.4), since the cofactor bound is the heights bound. The computable components (total `2^{63}`) are far too small to constrain
`𝔟` (`2^{265}` ideals meet every class of them), and no Chebotarev reaches the big ones. This is the class-group shadow of the random model: a
necessary condition of weight `2^{−208}` for an event the random model prices at `2^{−1228}`, the rest being the generator having to be ternary.
Quantified, unverifiable at `r`.

**Verdict.** Siegel zeros: absent, so neither help nor harm; they would have made components computable. Prime theorems: rigorous for the small
components only, i.e. exactly for the knife edge. Cyclotomic structure (Stickelberger, Mazur–Wiles, Washington, the exact `h⁻`): the full picture
of which components exist and which windows they see; it closes the knife-edge level at `r` pending item 15 and is blind to the interval above
level 2048. Divisibility: the cofactor's class is a necessary condition of weight `2^{−208}` at level 1024 and `2^{−162}` at 2048, in groups of
`10^{145}` and `10^{365}` elements that no one can compute. Levels 1024 to `2^{32}` of B at `r` remain open. The prize is not proved.

### 9.13 What is known about an individual prime, and what pattern B needs (2026-10-24) `[P]` for the corollary, `[T]` for the check

**Theorem (corollary of §9.2 and §9.7) `[P]`.** Let `N` be a 2-power and `p ≡ 1 mod N` with `b = log₂ p`. If
> `b ≥ 32·log₂(N/2)`,
then every level `N_v ≤ N` has `N_v ≤ 2^{b/32+1}`, so heights and the 2-adic bit empty every odd prize-ratio window at every level (§9.2, every
window shape), the shell recursion is exact (§9.7), and `𝒩(p; N, j, h)` equals its characteristic-zero value: **B at the prize ratio holds with no
error term, for every such prime, with no property of the prime used but its size.** Harness `o026wr`.

| domain `N` | `2^16` | `2^20` | `2^24` | `2^28` | `2^32` |
|---|---|---|---|---|---|
| field size making B unconditional | 480 bits | 608 | 736 | 864 | 992 |

Conversely at `b = 255` the largest domain covered outright is `N = 256`; `512` is the knife edge, covered for `b ≥ 256` and at `r` pending item 15 (§9.11). The prize sits at `b = 255` against `992`: a factor `3.9`, which is the
`3.9` of §9.2 (the heights allow `3.9` primes per ternary element at the top level where one is needed). For designers: a `2^{32}`-adic domain
over a 992-bit scalar field has the prize-ratio proximity gap as a theorem; over 255 bits it has Assumption SR (§3′).

**What mathematics knows about one prime `[D]`.** Four kinds of fact, and only these, bear on a statement at a single prime.
1. *Size.* Heights and the product formula: an algebraic number of small height vanishing modulo a prime of degree one forces the prime to divide
   a small norm. Uniform in the prime, used above; it is the only input of the theorem.
2. *Uniform subgroup bounds.* Gauss periods and Bourgain-type sum-product estimates hold for every prime and every subgroup of size `> p^ε`; they
   give the random rate for one condition and for `≈ 11` at the prize (§6), with power savings `p^{−δ}` where the window needs exponential ones.
3. *Frobenius data in explicit extensions.* `p mod m` for every `m`; the splitting of `p` in any explicitly constructed field (factor a polynomial
   mod `p`); the class of `𝔭` in the class group of any field whose class group one can compute (degree `≤ 64` here). This is what §9.11 uses: the
   knife edge at `r` is one Frobenius datum, the class of `𝔭` in `Cl(Q(ζ_64))`. Beyond computable fields the Frobenius profile of a prime is an
   infinite sequence with no theory of its individual values; Chebotarev describes its distribution across primes, never its value at one.
4. *Special shape.* Fermat primes (`2` is a 2-power root of unity, the window conditions become signed binary digit sums), Proth primes `k·2^n+1`
   with small `k` (the roots of unity are the `k`-th powers, a subgroup of small index, with explicit Gauss-sum formulas for its exponential sums),
   roots of unity with small integer lifts (short vectors `ζ − a` in `𝔭`). These are the only primes with "internal structure" relevant here, and
   they make B *analysable*, not necessarily true. The prize prime has none `[T]`: no `2^{32}`-th root of unity mod `r` has a lift below `2^{20}`
   (expected minimum `≈ 2^{223}`), the Proth cofactor `(r−1)/2^{32}` is odd with 223 bits, and `μ_{2^{32}}` has index `2^{223}` in `F_r^×`
   (`N = r^{1/8}`, deep in the small-subgroup regime where no equidistribution theorem reaches a single coset, §7).

**What pattern B needs.** B at `r` says: at every level `N_v`, no ternary element of `Z[ζ_{N_v}]` lies in `N_v/128` prescribed conjugate primes
above `r`. The only certifiable patterns are the two extremes: *size* (the theorem above; `r` is `3.9×` too small) and *special shape* (absent at `r`,
and double-edged). Between them the required pattern is **genericity**: that the Frobenius profile of `r` in the Hilbert class fields of
`Q(ζ_{2^s})`, `s ≤ 32` (degrees up to `2^{10^{9}}`), together with the archimedean position of the resulting generators, avoids a set of exceptions
whose only description is the statement itself. Genericity is not a property one can check or impose; it is what the random model asserts and what
cryptographers accept for every deployed prime (random RSA moduli, random curves) after a finite checklist of known special structures. For B the
checklist is: small-lift roots of unity (clear), short vectors in the window ideals at conductors `≤ 256` (clear, lane package of 2026-10-22), the
class of `𝔭` in `Cl(Q(ζ_64))` (item 15), and the fold-closed sets (present at every prime, counted exactly). Everything above conductor 512 at `r`
is the uncheckable middle. The prize is not proved.

### 9.14 Prime ideals, coprimality, cyclotomic numbers, Fermat primes, automata, physics: the dictionary and what it yields (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**Fermat primes are the characteristic-zero primes of the tower `[P]`.** Let `p = F_k = 2^{2^k} + 1` be prime and `N = 2^{k+1}`, so
`μ_N = {±2^i : i < 2^k} ⊂ F_p`. For every nonzero pair-free ternary `T` and every odd `m`,
```
Σ_x T(x) x^m = 2 Σ_{i<2^k} t_i 2^{im} ≠ 0 mod p :
```
for odd `m` the map `i ↦ im mod 2^k` is a bijection and `2^{im} ≡ (−1)^{⌊im/2^k⌋} 2^{im mod 2^k}`, so the sum is a signed binary number with distinct
positions below `2^k`, of absolute value `< 2^{2^k} < p`; it vanishes mod `p` only if it is `0`, and a signed binary sum with distinct positions
vanishes only trivially (its lowest nonzero digit would have to be even). Hence `ν_p(T) = 0`, (U) holds at every level with no accidents, and the
line-free count equals its characteristic-zero value for every window, every `j`, every `h`. Checked exhaustively at `F_3 = 257` (`N = 16`) and by
the inequality at `F_4 = 65537` (`N = 32`) `[T]`, harness `o026ws`. The mechanism is heights in its most explicit form, distinct powers of 2 below
`p`; at `F_4` it proves with 16 bits what heights need 128 bits for, the one case where special shape beats size. *Cyclotomic numbers* locate these
primes exactly: `2` has 2-power order `2^k` mod `ℓ` iff `ℓ | F_{k−1}`, so the primes with Fermat structure at conductor `2^k` are the prime divisors
of the Fermat number `F_{k−1}`. For the prize conductor that is `F_{31}`, composite, `6.5·10^8` digits, no usable prime factor known; a generalized
Fermat base `b` gives distinct lifts `b^i` only for `i < log_b ℓ`, a `2^{−24}` fraction of the domain at 255 bits. At `r`, `2^{2^{32}} ≢ 1` and the order
of 2 has 2-adic valuation 28 with a nontrivial odd part: no Fermat structure `[T]`.

**Prime ideals and coprimality `[P]`, and why it is empty `[D]`.** A failure at conductor 1024 has `(T) = 𝔞_W 𝔟` with `N(𝔟) ≤ 2^{264}`, so every prime
`𝔩 | 𝔟` has `N𝔩 = ℓ^{f_ℓ} ≤ 2^{264}`, `f_ℓ = ord_{1024}(ℓ)`: `T` is coprime to every prime of larger norm. In particular `T mod ℓ` is coprime to
`x^{512} + 1` over `F_ℓ` for `ℓ = 3, 5, 7, 11, 13` (residue degrees `256, 256, 128, 256, 256`), and the admissible odd rational primes are those with
`f_ℓ log₂ ℓ ≤ 264`: `17` (`f = 64`, `261.6` bits, alone exhausting the budget), `31, 97, 191, 193, 223, 449, 577, …` (282 with residue degree `≥ 16` below `10^5`, 579 admissible in all), and the
degree-one primes `ℓ ≡ 1 mod 1024` up to `2^{264}`. This is the whole coprimality structure of a failure, and it constrains nothing: a ternary `T`
read mod 3 is a polynomial over `F_3`, divisible by a given degree-256 irreducible with probability `3^{−256}`.

**Gaps between primes `[D]`.** The gap theorems (Baker–Harman–Pintz, Zhang–Maynard, Maier) are averages or existence statements with nothing to
say about one prime. Their lesson is Maier's: the Cramér model fails at scales `(log x)^λ` through local correlations at small moduli. The exact
analogue here is the fold-closed sets, the correlations at small conductors, which the shell recursion removes exactly; B asserts no further
Maier-type irregularity, which is the random model.

**Automata `[D]`.** At a Fermat prime the window conditions are carry-free signed-digit equations, a trivial automaton, hence the theorem above. At
`r` the roots of unity are the orbit of a 255-bit modular multiplier, an irreducible computation, and B asserts the absence of accidental invariants:
the epistemic situation of the Rule 30 conjectures, where only structural or exhaustive proofs exist.

**Physics `[D]`.** Four dictionaries, one of them a theorem about the random case. (i) *Lee–Yang*: every direction function
`Z(ξ; Y) = Π_x (1 + Yψ(f_ξ(x)))` has all its zeros on the unit circle; the count law averages Lee–Yang polynomials over an `h`-wise independent
phase ensemble (the window code is MDS), which is why the moments of order `≤ h` are exact and those above are B itself. (ii) *Number partitioning
and the random energy model*: B at `r` is a structured instance of modular number partitioning (ternary signs `t_e`, weights `a^{ke} mod r`, `m`
constraints), whose random-weight version is a theorem (Borgs–Chayes–Pittel: the number of perfect partitions is Poisson at the random rate and the
landscape is Derrida's REM). Their proof is the local limit theorem, which needs Fourier decay of the weight distribution; for the deterministic
progression `a^{ke}` that decay is the one-coset equidistribution we lack (§7). So the spin-glass theorem is the random model, proven exactly where
the weights are random. (iii) *Bost–Connes, the primon gas of `Q(ζ_{1024})`*: integral ideals are states of energy `log N𝔟`, the class group is the
charge; the class-group shadow of §9.12 says a failure needs a state of energy `≤ 264 ln 2` in the charge sector `−θ_W[𝔭_r]`, one sector in `2^{484}`,
carried by the partial zeta function `ζ_K(s; c)`, which no theorem controls at that energy. (iv) *GUE, Montgomery–Odlyzko*: about zeta zeros; the
statistics seen here (fold note §6.985) are Poisson with no repulsion, and a proof of Poisson for the structured instance would be the random
model once more.

**Status.** Nothing here moves a level above 512 at `r`. The prize is not proved.

### 9.15 Conjecture B is the random-energy-model statement for the cyclotomic number-partitioning problem (2026-10-24) `[P]` for the dictionary and the doublets, `[M]` for the statistics, `[C]` for the conjecture

**The problem is the same problem.** Number partitioning asks for signs `σ ∈ {±1}^n` with `Σ σ_i a_i = 0`, a perfect partition. The odd sector of B
at conductor `N = 2d` asks for `t ∈ {0, ±1}^d` with `Σ_e t_e a^{ke} ≡ 0 mod p` for the `m = d/64` odd window frequencies `k ∈ W`: a modular,
vector-valued, three-letter number-partitioning problem whose weights are the geometric progression of a root of unity. The dictionary:

| number partitioning | B, odd sector at conductor `N = 2d` |
|---|---|
| weights `a_1, …, a_n`, `m` bits each | `w_e = (a^{ke})_{k∈W} ∈ (Z/p)^m`, `e < d`, `b` bits each |
| configuration `σ ∈ {±1}^n` | pair-free ternary `t ∈ {0, ±1}^d`, the odd part of a set |
| energy `E(σ) = Σ σ_i a_i` | `E(t) = Σ_e t_e w_e ∈ (Z/p)^m`, `‖E‖ = max_k min(E_k, p − E_k)` |
| perfect partition `E = 0` | bad odd part, `T ∈ 𝔞_W` |
| control parameter `κ = m/n` | `κ = m·b/(d log₂ 3) = b/(64 log₂ 3) = b/101.4`, the same at every level |
| transition `κ_c = 1` (Mertens 1998; Borgs–Chayes–Pittel 2001) | `b_c = 101.4` bits: the random count `3^d p^{−m} = 1` |
| easy phase `κ < 1`: Poisson-many perfect partitions at the annealed rate | `b < 101`: accidental bad odd parts at every level, Poisson |
| hard phase `κ > 1`: none; ground state `2^{−(κ−1)n}·scale` | `b > 101`: none; ground state `‖E‖_min ≈ (p/2)·3^{−d/m} = p·2^{−102.5}` |
| REM: i.i.d. energies (Derrida); local REM conjecture (Bauke–Franz–Mertens), proved for i.i.d. weights (Borgs–Chayes–Mertens–Nair 2009) | Conjecture B in its strong form, Assumption SR |
| Fourier form of the density of states, `Π_i cos(θ a_i)` | the count law and the direction functions `Z(ξ; Y)`, Laws 1 and 3 |
| local limit theorem, averaged over the weights | one-coset equidistribution of `{θ a^{ke}}_e`, the missing input (§7) |
| weights `2^i`: the integrable crystal, all energies distinct integers | Fermat primes (§9.14): `ν ≡ 0` by digit uniqueness |
| — | the even part is the same problem one level down (shell recursion, §9.7) |

The prize prime sits at `κ = 2.513` at every level: the "factor 2.5 of room" of §9.7 is `κ`, and the margin `b − b_c = 153` bits is the gap exponent.

**Two exact structures `[P]`.** (i) *Doublets.* With `t_0 = +1` fixed (quotient by the global sign), the involution `t ↦ t̃ = (t_0, −t_1, …, −t_{d−1})`
gives `E_k(t̃) = 2 − E_k(t)` for every `k`, because the weight `a^{k·0} = 1` is a unit: the spectrum is symmetric about `1` in every window coordinate
and consists of doublets `{E, 2 − E}`; a perfect partition has a partner with every window sum equal to `2`; the number of independent levels is `M/2`.
(ii) *No crystalline zero modes in the odd sector.* Over `C` a pair-free ternary vector has no odd-frequency zero (Lam–Leung), so unlike the even
sector, whose fold-closed sets are symmetry-forced zero modes, the odd-sector spectrum is pure REM if it is REM at all.

**Measured `[M]`** (harness `o026wt`; full-weight sector `t ∈ {±1}^d`, `m = 1`). At `N = 32`, `b = 40`, over 150 primes, the ground-state gap normalised
by the configuration count has mean `1.96` (the doublet law predicts `2.00`, naive REM `1.00`) and the level density near zero is `1.015 ± 0.027` of
the REM value; at `N = 16`, `b = 30`, 400 primes, mean `2.28` with 64 doublets; random weights, which have no unit weight and no doublets, give `0.97`
and `1.03`. The low-weight sector deviates for the trivial reason that the unit weight gives single-spin configurations energy `1`; the sector relevant
to B (weight `≥ 251` at conductor 1024) is the bulk. To measurement precision, the cyclotomic instance is a random energy model once its one exact
degeneracy is removed.

**Conjecture B, REM form `[C]`.** At every level `N_v` of the tower at the prime `r`, the odd-sector cyclotomic partitioning problem with the window
`W_v = {1, 3, …, 2m_v − 1}`, `m_v = N_v/128`, is a random energy model: its energies, modulo the sign and the unit-weight doublets, are distributed in
`(Z/r)^{m_v}` as independent uniform points, so that `N_v(x) = #{t : ‖E(t)‖ ≤ x}` equals `3^{d_v}(2x/r)^{m_v}(1 + o(1))` above the gap scale and the
low-lying levels form a Poisson process of that intensity. Equivalently: **the single cyclotomic instance is typical; quenched equals annealed.** In
decreasing strength: (SR) the full level statistics, which is what a designer's "no special structure" assumption asserts; (gap) `‖E‖_min ≈ r·2^{−102.5}`
at every level, 152 bits of clearance in each window coordinate; (B) `N_v(0) = 0` at every level, which with the exact shell recursion is Conjecture B
at the prize ratio. B is the weakest consequence; for random weights the theorem gives all three.

**What the language buys.** (a) The order parameter `κ = b/101.4`, level-independent: the odd sector is uniformly `2.5` times past the transition.
(b) The exact location of the missing input: Borgs–Chayes–Pittel prove the REM by the local limit theorem for the walk with steps `±a_i`, averaging the
characteristic function `Π_i cos(θ a_i)` over the weights; for the cyclotomic instance the weights are fixed and `Π_e cos(2πθ a^{ke}/p)` must be small for
every `θ ≠ 0` by itself, the one-coset equidistribution of §7. The physics theorem is the prime average (random weights are a random instance); B is
the deterministic-instance version, as open there as here. (c) The crystal–glass picture: unreduced geometric weights (Fermat primes) are integrable and
partition-free by digit uniqueness; reduction modulo a generic prime turns the crystal into a glass with REM statistics and, in the hard phase, no
perfect partition; heights (§9.2, §9.13) are where a global, product-formula form of the crystal argument survives reduction. (d) Predictions sharper
than counting zeros: the gap law and the Poisson level statistics of the structured instance at `N = 64, 128` (spectral note item 16), the designer's
statistical statement in its natural form.

**Status.** The dictionary and the doublets are exact; the REM statistics are measured at `N = 16, 32`; the conjecture is restated, not proved. The
prize is not proved.

### 9.16 The Rule 30 prize problems as the dictionary for B at one prime: three exact entries, one exact difference (2026-10-24) `[P]`/`[T]`/`[M]`/`[D]` as marked

**The objects `[P]`.** Rule 30 maps three cells to `p ⊕ (q ∨ r) = p + q + r + qr mod 2`; Rule 150 is the carry-free sum `p + q + r` and
Rule 90 is `p + r`, and **Rule 30 = Rule 150 ⊕ carry(q, r)**, the `qr` term being the carry bit of `q + r` (checked on the eight
neighbourhoods; Wolfram's own remark is that `qr` is the source of the complexity). Rule 30 is left-permutive: `p ↦ output` is a bijection for
every `(q, r)`. The 2019 prize problems concern the centre column `c(t)` of the single-seed pattern: (1) `c` is not eventually periodic;
(2) the two colours have density ½; (3) no finite machine computes `c(n)` with `limsup effort/n < ∞`. None is proved; `10^9` cells are
computed (the colours occur `500 025 038` and `499 974 962` times), every block of length `≤ 22` occurs. Harness `o026wu` for every number below.

**The dictionary `[D]`.**

| Rule 30 | Conjecture B at `r` |
|---|---|
| the rule, 3 bits | the multiplier `a` of order `2^{32}` in `F_r`, 255 bits |
| the single seed | the single prime `r`, the single coset `μ_N` |
| the centre column `c(t)` | the odd window sums `Σ_e t_e a^{ke}` of the pair-free ternary `t` at level `N_v` |
| the additive rules 90, 150 (no carry) | Fermat primes: signed binary sums with distinct positions (§9.14) |
| the carry `qr` | the reduction of `a^{ke}` modulo `r`: the carries of the multiplier |
| the periodic left diagonals, 2-power periods | the fold-closed sets, `μ_{2^v}`-invariant, counted exactly by the shell recursion |
| uniform measure on seeds: the trace is i.i.d. | the count law over challenges: each `T` bad with probability `p^{−(a−1)}` (§2, item 2) |
| Jen 1986: no two columns both periodic | characteristic zero: a bad set is fold-closed (§2, item 6) |
| Problem 1 (no hidden period) | no accidental invariant: no ternary relation among the orbit elements beyond the fold-closed ones |
| Problem 2 (density ½) | (U): the odd sums equidistributed modulo `p` at one coset (§3, equivalent form; §9.15's local limit theorem) |
| Problem 3 (`O(n)` effort) | no certificate shorter than exhaustion (§9.10: the first open level is a `2^{150}` computation) |
| the ordered front, `0.748` cells per step | heights: the knife edge at conductor 512 for 255 bits (§9.2, §9.13) |
| the random numbers of the Wolfram Language | the proximity gap of deployed STARKs: both run on the unproved statement |

**Three theorems transfer, and they are the three already proved here `[P]`.**
(a) *The metric theorem.* Left-permutivity makes the time trace of a uniformly random configuration i.i.d. uniform: `F^t(x)_0` is a bijection of
`x_{−t}` for fixed `x_{−t+1..t}`, and the latter determines the earlier trace; so every `(t+1)`-bit trace is realised by exactly `2^t` of the
`2^{2t+1}` windows (checked `t ≤ 9`). This is Wolfram's "equal frequencies when all initial conditions are weighted equally", and it is the count
law: each averages over the one variable its problem lets one average (seeds, challenges) and says nothing about one seed or one prime.
(b) *The left edge is a one-sided recursion with a carry.* With `d_k(t)` the cell at distance `k` from the left edge,
> `d_k(t) = d_{k−2}(t−1) ⊕ (d_{k−1}(t−1) ∨ d_k(t−1))`, `d_{−1} = d_{−2} = 0`,
so the first `K` diagonals form a closed system (checked against the direct simulation). *Doubling lemma:* if `d_{k−1}, d_{k−2}` are eventually
`P`-periodic, then `d_k` is eventually `P`-periodic when `d_{k−1}` is not eventually `0` (every `1` of `d_{k−1}` resets `d_k` to `¬d_{k−2}`), and
when `d_{k−1}` is eventually `0` it is an integrator, `d_k(t) = d_k(t−1) ⊕ d_{k−2}(t−1)`, so `d_k(t+P) = d_k(t) ⊕ (parity of d_{k−2} over a
period)`: period `P` or `2P`, doubling iff the parity is odd. By induction every left diagonal is eventually periodic with a 2-power period, the
order Jen and Wolfram describe; the integrator is a carry, a mod-2 accumulator whose overflow doubles the period: Kummer in automaton form.
Checked `[T]` for `k < 512` over `2^{18}` steps: periods in `{1, 2, 4, 8, 16}`, the lemma predicting each one; preperiod `pre(k) ≈ 1.26 k` `[M]`
(Wolfram's boundary drifts left `0.252` cells per step against the edge's `1`, so the ordered width grows at `0.748` per step, `pre(k) ≈ 1.34 k`).
(c) *Carry-free rules have trivial centre columns:* Rule 90 gives `c(t) = [t = 0]` (`C(2s, s)` is even for `s ≥ 1`: adding `s + s` carries,
Kummer), Rule 150 gives `c ≡ 1` (the central trinomial coefficients are odd). The Fermat theorem of §9.14 is this statement: no carry, the lowest
digit decides, every window condition is trivially nonzero.

The fold tower is object (b): level `2^{v+1}` is driven by level `2^v`, the fold-closed sets are the periodic diagonals, the shell recursion is
the lemma's bookkeeping, and the odd Lucas lemma, the Gaussian binomials and the carry element of `FOLD_UNFOLD_TOWER_20261021.md` §3.2.48–3.2.50
are its digits. In Rule 30 the ordered region is *all* the structure there is, and it never reaches the centre: `c(t) = d_t(t)` samples diagonal
`t` at time `t`, and `pre(k) > k` for every `k` in `[64, 512)` `[T]`: the centre column runs `≈ 0.26 t` ahead of the front. That is why the
left-edge theorems prove nothing about Problems 1–3, as the fold tower proves nothing about the non-fold directions (§7).

**Where the dictionary breaks, and it breaks in our favour: the third structure `[P]`/`[T]`.** Rule 30 has two structures, the 2-adic one (the
left edge) and the metric one (the uniform measure). B has a third, archimedean: heights. Conductor 16 shows it whole. A zero of an odd window sum
of `t` at a prime `p ≡ 1 mod 16` is exactly a degree-one prime above `p` dividing `t(ζ_{16}) ∈ Z[ζ_{16}]` (identity checked for the `6560`
pair-free ternary vectors and the `81` such primes below `5000`). The norms of the `6560` elements are `≤ 2401 = 7^4` (median `128`), so **no
accident exists at any prime above `2401`**; none occurs at any `p ≥ 929`. Below the norm scale the random model `8/p` per vector is within 11% at
`17, 97, 113, 193`, while single primes range from `0` (`449, 593, 641, 673`; and `257` by the Fermat mechanism although `257 < 2401`) to `2.15×`
(`881`): the one-seed variability Problem 2 asks about, at a conductor where it is computable whole; every count is a multiple of
`128 = |Gal × ⟨ζ⟩|`. The ratio to the random model over the 81 primes is `0.731`: the deficit is heights, not noise. At the prize this structure
reaches conductor 512 at 255 bits (§9.2, §9.13), 992 bits would carry it to `2^{32}`, and above the knife edge at `r` B is a Rule 30 statement with
no edge to lean on.

**Problem 3 and the cryptographic reading `[D]`.** Problem 3 is a lower bound on computation, a different logical type from B, which is a truth
statement; the prize asks for truth, and Assumption SR (§3′) is a soundness statement, not a hardness one. The computational relaxation of B, that
no efficient prover finds a bad line, would be its Problem 3; Wolfram's remark that an NP-complete inversion problem would make Rule 30 a provably
secure cryptosystem is the same move. The prize does not accept it; deployed STARKs live on it, as the Wolfram Language's random numbers lived on
Rule 30.

**What the two problems share, as a lesson `[D]`.** Forty years, a 3-bit rule, and the proofs that exist are of two kinds only: structural (the left
edge, Jen) and exhaustive (`10^9` cells, blocks to length 22). For B at `r` the same two: structural (the fold tower, heights to 512, Fermat and
the other special shapes of §9.13) and exhaustive (the levels `≤ 512` through the class of `𝔭` in `Cl(Q(ζ_{64}))`, §9.11; the first open level a
`2^{150}` computation, §9.10). The genericity §9.13 says B needs above 512 is the genericity Problems 1–2 need for the centre column, and the
irreducibility suspicion of Problem 3 is its formal content: a certificate shorter than the orbit would be a hidden regularity. Wolfram's warning
about transients (Rule 150898; `Li(n) − π(n)` changing sign only below `10^{317}`) is §9.9's: B can hold at every computable level at `r` and fail
at `2^{20}` with nothing in the data to show it. Mahler's `(3/2)^n` and Erdős's ternary digits of `2^n` are the number-theoretic members of the same
family: one deterministic multiplier orbit, metric theorems for almost every start, nothing for the one that is asked.

**Status.** A dictionary with three exact entries (metric theorem, carry recursion, carry-free triviality) and one exact difference (heights); no
theorem transfers in either direction, since no map between the objects exists, and none is expected. Nothing moves a level above 512 at `r`.
The prize is not proved.

### 9.17 The local limit theorem at one coset: proved in the easy phase, not a one-coset statement in the hard phase (2026-10-24) `[P]` unless marked

**The statement.** Odd sector at conductor `N = 2d`, window `W` of `m` odd frequencies, direction `θ ∈ (Z/p)^m`, `f_θ(x) = Σ_{k∈W} θ_k x^k`, direction
function `φ(θ) = Π_{x∈H}(1 + 2cos(2πf_θ(x)/p)) = Σ_t e(⟨θ, E(t)⟩/p)` (real; for `m = 1` constant on the cosets `cμ_N`, hence "one coset"). Exactly,
`Σ_θ φ(θ) = p^m(1 + #bad)`, `#bad = #{t ≠ 0 : E(t) = 0}`. The LLT at one coset is the statement that for every `θ ≠ 0` the values `{f_θ(x)}_{x∈H}` are
equidistributed enough that `φ(θ)` is small; it gives `#bad = 3^d p^{−m} + O(max_{θ≠0}|φ(θ)|)`. Harness `o026wv` for every identity below.

**Theorem A (easy phase, one condition) `[P]`** (round note §218 with Bourgain–Glibichuk–Konyagin). For every `ε > 0` there is `δ > 0` such that for
every prime `p`, every `N | p − 1` with `N ≥ p^ε`, and every `c ≠ 0`: `|φ(c)| ≤ exp(C N p^{−δ} log² p) = e^{o(N)}`. Hence
```
#{t ∈ {0, ±1}^d : Σ_e t_e a^e ≡ 0 mod p} = 3^d/p + O(e^{o(N)}) = (3^d/p)(1 + o(1))   whenever 3^d ≥ p^{1+ε'}.
```
*Proof.* BGK: `max_{c≠0}|Σ_{x∈μ_N} e(cx/p)| ≤ N p^{−δ}`; Erdős–Turán turns it into a discrepancy `D(cμ_N) ≪ p^{−δ} log p` for every coset; Koksma's
inequality for the truncation at `−L` of `log|1 + 2cos 2πu|`, whose integral is `0` (the Mahler measure of `z² + z + 1` is `1`), gives
`log|φ(c)| ≤ N·D·O(L) + N·O(e^{−L}L)`, and `L = δ log p` makes it `o(N)`. The 0/1 sector is the same with `2 + 2cos` (Mahler measure of `(z+1)²` is 1). ∎ Measured at `N = 32` over the first 14 primes `≡ 1 mod 32` above `2^{16}` `[M]`: the bad
configurations come in rotation orbits of size `N` (every count is a multiple of 32) and the number of orbits is Poisson at the rate `3^{16}/(32p)` to
within `2.2σ`, the orbit-level Poisson of the fold-clock note; the one exception is the Fermat prime `65537`, where the count is exactly `0` (§9.14),
`4.5σ` below the rate: the crystal inside the glass.
For a bounded number `m` of conditions §218 does the same with Bourgain's sparse-polynomial bound `η < 1 − τ` and the amplification lemma, which
turns any pointwise saving into an exponential one; as `η → 0` its exponent tends to the entropy `H_e(τ)`, so **the pointwise method reaches exactly
`m log₂ p < d log₂ 3`, i.e. `κ < 1`** `[P]`: it is an easy-phase method by construction. In practice `δ(1/8)` is far too small to say anything at 255 bits.

**What the easy phase still lacks `[D]`.** For `m` conditions the directions are odd polynomials of degree `< 2m` on `μ_N`, and the needed input is
(η): `max_{θ≠0}|Σ_{x∈μ_N} e(f_θ(x)/p)| ≤ (1 − τ − ε)N`. Bourgain's bounds need bounded degree; the easy phase at the prize ratio runs to `m = N/322`
(`κ = 1`), and concentrated directions (all `|f_θ(x)| < p/6`, which violate (η)) first appear at `m ≈ N/161`. So the easy-phase LLT is proved for bounded
`m`, conjectural for `m` growing with `N` up to `N/322`, and (η) itself fails above `N/161`, harmlessly there.

**Theorem B (the hard phase is not a one-coset statement) `[P]`.** Second moment: `Σ_θ φ(θ)² = p^m Σ_{s∈{0,±1,±2}^d} r(s)·1[E(s) = 0]`, `r(s) = Π_e(3 − |s_e|)`,
so `Σ_{θ≠0} φ² = p^m(3^d + #bad′) − 3^{2d}` with `#bad′` the `r`-weighted count of nonzero bad difference configurations. In the hard phase for both
alphabets (`κ > 1` and `κ′ = κ/2 > 1`, i.e. `b > 203` bits at the prize ratio; the prize has 255), under B′: `Σ_{θ≠0} φ(θ)² = 3^d(p^m − 3^d)` exactly, and the
root-mean-square of the direction functions over `θ ≠ 0` is `3^{d/2}(1 − 3^d p^{−m})^{1/2}`. A pointwise bound `max|φ| ≤ M` gives only `#bad ≤ 3^d p^{−m} + M`,
and `M ≥ 3^{d/2} ≫ 1`: **no pointwise bound can prove `#bad < 1` in the hard phase.** In the easy phase the same identity makes the direction functions
small, which is the LLT: measured at `N = 16, p = 97, m = 1` the root-mean-square is `7.8` against `81 = 3^{d/2}`. At `N = 16, p = 97, m = 2` (hard for
B, easy for B′) the second moment is the i.i.d. value less the part excluded by heights — a difference configuration lies in `𝔞_W` only if
`(Σ s_e²)^{d/2} ≥ p^m`, here `Σ s_e² ≥ 10`, which removes about half the `r`-weight — and the measured root-mean-square `62.5` matches that prediction.
For `N = p − 1` (the whole group) every nontrivial direction function is the norm of the unit `1 + ζ + ζ^{−1}` and equals `±1` exactly (`p = 17`).

**Theorem C (hard-phase form of B) `[P]`.** Let `S = Σ_{θ≠0}(φ(θ) − 1)`. Then `#bad = (S + 3^d − 1)/p^m` exactly, so
> **B at the level ⟺ `S = 1 − 3^d`, and B ⟸ `|S| < p^m − 3^d + 1`.**
Cauchy–Schwarz with the exact second moment gives `|S| ≤ √((p^m − 1)(3^d − 1)(p^m − 3^d + 1)) ≈ p^m 3^{d/2}`, half the margin (§4). Square-root cancellation
across directions, `|S| ≤ C·p^{m/2} 3^{d/2}`, gives B as soon as `C² 3^d < p^m`, i.e. throughout the hard phase. In the hard phase the local limit theorem
is therefore the inequality `|Σ_{θ≠0}(φ(θ) − 1)| < p^m − 3^d + 1`: a cancellation among `p^m − 1` direction functions of individual size `3^{d/2}`, not a
statement about any one coset. The expansion of `S` in `λ = 1 − ζ_p` to order `m` is exact by `m`-wise independence (MDS, §9.1(b)); `S` itself is the conjecture.

**Verdict.** The LLT at one coset is proved where it is a one-coset statement: the easy phase with a bounded number of conditions, for every prime
with `N ≥ p^ε` (Theorem A, §218), with an ineffective exponent. It is conjectural in the rest of the easy phase, and in the hard phase — the prize at
every level, `κ = 2.51` — it is not a one-coset statement but the cross-direction cancellation of Theorem C, which is B. The prize is not proved.

### 9.18 The carry: what `qr` is in B, the equation of a diagonal, and the wrap form of an accident (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**Randomness is kept overflow, not lost information `[P]` for the identities, `[D]` for the reading.** Rule 150 is the low digit of `p + q + r`
with the carry discarded; the discarded carries are what Kummer counts and Lucas reads, so the pattern is nested and Frobenius-compatible:
`(1 + x + x^{−1})^{2t} = (1 + x^2 + x^{−2})^t` over `F_2`, time doubling is Frobenius is the fold, and the centre column is the constant term of
`(1 + 2cos θ)^t`, the `t`-th moment of the symbol. Rule 30 is the low digit of `p + q + r + qr`: the carry of `q + r` is folded back into the
digit. Nothing is lost (left-permutive, hence surjective; the single-seed pattern has entropy zero). What the kept carry does is couple the digit
positions that the additive rule keeps separate, so there is no symbol and no Frobenius compatibility. In sign variables (`P = (−1)^p`, the bits as
the characters `e^{iπb}`): Rule 150 is `O = PQR`, one character, a pure tone; Rule 90 is `PR`; Rule 30 is
> `O = P (Q + R + QR − 1)/2`, Walsh weights `−½, ½, ½, ½` on `P, PQ, PR, PQR`.
The carry alone is `(−1)^{qr} = (1 + Q + R − QR)/2`, every Walsh coefficient of modulus `½ = 2^{−n/2}`: the two-variable bent function, flat
spectrum, square-root cancellation on every character, the Boolean Gauss sum. Rule 30 is linear × bent: the carry is the quadratic form, and
since a pointwise product in position is a convolution in frequency, the carry spreads the spectrum at every step: overflow in frequency space.
Problem 1 in this language: the 2-adic number `Σ c(t) 2^t` is irrational (eventually periodic digits are the rationals); by Christol the left edge
is the algebraic part of the pattern, and the sharper expectation is that `Σ c(t) x^t` is transcendental over `F_2(x)`. Harness `o026ww`.

**What `qr` is in B `[P]` for the identities, `[D]` for the roles.** Two objects share the carry's two roles. (i) *The Boolean constraint*
`1_A^2 = 1_A`, in frequency space the self-convolution identity `p_m(A) = N^{−1} Σ_j p_j(A) p_{m−j}(A)` on the power sums: quadratic, the only
reason `𝒩(p; N, j, h)` is a counting problem and not linear algebra; over `C`, together with the gap, it produces the whole structured family
(§2 item 6): the ordered left edge. (ii) *The reduction* `Z[ζ] → F_r`, `ζ ↦ a`: the wrap. With `A_{ke} ∈ (−r/2, r/2)` the symmetric lift of
`a^{ke}`, an odd window sum vanishes iff
> `Σ_e t_e A_{ke} = m_k r` for an integer `m_k`, `|m_k| ≤ d/2`:
`m_k = 0` is an integer relation among the lifts, `m_k ≠ 0` a wrap, the quotient of the adder by `r`, the overflow. At a Fermat prime the lifts
are `±2^i` with distinct `i`: no carry in the addition, no relation, no wrap, hence §9.14. At `r` the multiplier is a 255-bit number of weight
`≈ 127`, `a·x mod r` is a 127-term adder followed by a reduction, and a typical wrap has `|m| ≈ √(d/18) ≈ 2^{13.4}` at `d = 2^{31}`. In this
language: *characteristic zero* (§2 item 6) = no accident with every `m_k = 0` beyond the fold-closed ones; *Fermat* = `m_k = 0` forced and no
relation; *heights* (§9.2, §9.13) = the norm of a ternary element is below `r^h`, so it cannot be divisible by the `h` window primes unless it is
`0`: **overflow is impossible, in `h` conditions at once, exactly when `b ≥ 32 log₂(N/2)`**; *B above the knife edge* = the wrap counts of the
orbit's ternary combinations hit multiples of `r` only at the random rate `[C]`. Conductor 16, the 81 primes below 5000 `[T]`: `5376` accidents with
wrap counts `{−2: 24, −1: 1088, 0: 3152, 1: 1088, 2: 24}`; `58.6%` are integer relations (`61.8%` at `p ≥ 97`), because `3^8 ≫ 4p` there: the easy
phase of §9.17, pigeonhole over `Z`. At the prize ratio the expected number of integer relations on a window is `2^{d(1.585 − 4.19)}`, so every
accident would be a wrap: the overflow regime proper, where the `m_k` carry `(d/64)·log₂ d` bits of freedom and the random model is B.

**The equation of a diagonal `[P]` for the theorem, `[T]` for the data.** Over `F_2`, `x^{2^j} − 1 = (x − 1)^{2^j}`: the tower `μ_{2^j}` collapses
to the one point `x = 1`, and an eventually periodic sequence of 2-power period has generating function
> polynomial `+ N(x)/(1 + x)^m`, `N(1) = 1`,
with `m`, the *depth*, the least number of differences `d(t) + d(t+1)` after which the sequence is eventually `0`; the period is `2^{⌈log₂ m⌉}`.
The integrator `d_k(t) = d_k(t−1) + d_{k−2}(t−1)` is division by `1 + x` (prefix sums, `x D/(1 + x)`), so it raises the depth by exactly one; the
parity of `d_{k−2}` over its period is odd iff its depth equals its period (the numerator does not vanish at `1`); so the doubling lemma of §9.16
is a carry in the exponent, period `= 2^{⌈log₂ depth⌉}`. Data, `k < 512`, `2^{18}` steps: period `= 2^{⌈log₂ depth⌉}` for every `k`; the
pure-integrator diagonals are exactly `k = 3, 8, 29, 400` and they are exactly the four doublings (periods `2, 4, 8, 16`); depths `0`–`16`, with
the mass at `8` (`200` diagonals) and `16` (`56`). Trigonometrically the depth is the order of the pole at the frequency `θ = 0`, and at the place
above `2` every 2-power frequency *is* `θ = 0` with multiplicity (`π = 1 − ζ`, the ramified place, the `π`-adic digits of the fold/unfold note).
A diagonal of depth `m` is a trigonometric polynomial on `μ_{2^j}`, `j = ⌈log₂ m⌉`; an unfolding at odd parity adjoins the odd sector of
`μ_{2^{j+1}}`: antiperiodicity `d(t + P) = ¬d(t)` is the odd window sector, the one that is new at each level (the antipodally closed `A = −A`
have the odd conditions for free, §3′).

**How it behaves with primes `[P]`.** At an odd prime `ℓ` the tower does not collapse: `x^{2^j} − 1` is separable with `gcd(2^j, ℓ − 1)` rational
roots, all of them iff `2^j | ℓ − 1`, the rung of §9.6, the rest in Frobenius orbits of length `ord_{2^j}(ℓ)`. A diagonal of depth `m`, one pole of
order `m` at the ramified place, becomes `2^j` distinct simple poles at `ℓ`, distinct frequencies, rational up to the rung and permuted by
Frobenius above it. At `r ≡ 1 mod 2^{32}` every frequency of the prize tower is rational: the window sums `p_m(A)` are evaluations at the distinct
points `a^m`, the depth (the 2-adic carry) has no meaning, the tower is fully resolved and yields exactly the fold-closed sets and nothing else;
the only carry left at `r` is the wrap. That is the two-trees statement of §9.6 in the carry language, and why the 2-adic calculus of the
fold/unfold note is exact while B is not: the carry it computes is the ramified one, the carry B needs is the archimedean one.

**Status.** Identities and one classification: the carry is the bent quadratic part (Rule 30) and is the Boolean constraint plus the wrap (B); the
knife edge is "overflow impossible"; the equation of a diagonal is a pole order at the ramified point, resolved into distinct frequencies at every
odd prime. Nothing moves a level above 512 at `r`. The prize is not proved.

### 9.19 Aperiodicity, the local limit theorem, and the Gaussian/extreme dividing line (2026-10-24) `[P]`/`[D]` as marked

**Tao's LLT and ours.** For an integer-valued step `X` with span 1 (aperiodic: not supported on a coset `a + qZ`, `q ≥ 2`), the local limit theorem
`P(S_n = k) = (2πnσ²)^{−1/2} e^{−(k−nμ)²/2nσ²} + o(n^{−1/2})` is proved from `P(S_n = k) = (2π)^{−1}∫_{−π}^{π} φ(t)^n e^{−ikt} dt`: aperiodicity is exactly
`|φ(t)| < 1` for `0 < |t| ≤ π`, compactness upgrades it to `sup_{δ≤|t|≤π}|φ| ≤ 1 − c`, and `(1 − c)^n` kills the integral away from `t = 0`, where the
central limit expansion takes over. A periodic step confines the walk to a coset and the theorem holds only after removing that lattice part.
The count law of §1 is the same integral over the finite dual group `(Z/p)^m`:
```
#bad + 1 = 3^d p^{−m} Σ_{θ∈(Z/p)^m} Π_{e<d} g(⟨θ, w_e⟩/p),     g(u) = (1 + 2cos 2πu)/3,
```
with `g` the characteristic function of one ternary step and `w_e = (a^{ke})_{k∈W}` the weights. Harness `o026wx` for the constants.

**Where aperiodicity sits `[P]`.** (i) *The periodic part is the shell.* Directions supported on the even-frequency shell factor,
`Z_N = Z_{N/2}²` (Law 2): the walk has a lattice component, the fold-closed sets, exactly as the coset-supported step in Tao's theorem; the shell
recursion of §9.7 removes it exactly, so B is "exact periodic part plus aperiodic LLT". (ii) *The odd sector is aperiodic.* The weights `w_e` span
`(Z/p)^m` (the window code is MDS), so for every `θ ≠ 0` some `|g(⟨θ, w_e⟩/p)| < 1` and the walk is irreducible; over `C` a pair-free ternary vector has
no odd-frequency zero (Lam–Leung): qualitative aperiodicity is free. (iii) *Quantitative aperiodicity is the one-coset gap.* Tao's uniform gap
`1 − c` comes from compactness with the step fixed; here the step sequence is one specific instance and the gap must hold uniformly over the `p^m − 1`
nontrivial directions: `Π_e |g(⟨θ, w_e⟩/p)| ≤ (1 − c)^d` for all `θ ≠ 0`, which is the saving `η < 1 − τ` of round note §218 and the one-coset
equidistribution of §7 and §9.17. Bourgain's sparse-sum bound supplies it for a bounded number of conditions, nothing supplies it for `m` growing with
`N`, and for `m ≥ N/161` the concentrated directions make it false.

**The proof aperiodicity gives `[P]`.** Exactly §218 and Theorem A of §9.17: with the gap, the error is at most `p^m(1 − c)^d` against the main term
`3^d p^{−m}·p^m = 3^d`, so the LLT holds iff `m log p < d(log 3 + log(1−c)^{−1}·…)`, i.e. in the easy phase `κ < 1`, where the walk has mixed on `(Z/p)^m`.
Aperiodicity proves B at the random rate for bounded `m` at every prime, after the shell recursion has removed the periodic part. It proves nothing
in the hard phase: there `3^d < p^m`, the walk occupies fewer than `p^m` positions and has not mixed, the uniform local limit is false by counting,
and any per-direction bound gives `#bad ≤ 3^d p^{−m} + max|φ|` with `max|φ| ≥ 3^{d/2}` (§9.17, Theorem B).

**Notes 4 against Notes 5: the dividing line is the phase transition `[D]`.** The direction sum `S = Σ_{θ≠0}(φ(θ) − 1)` has `p^m − 1` terms of variance
`3^d − 1` (exact under B′), each capped by `3^d`. The Gaussian scale is `3^{d/2}p^{m/2}`; the sum is in the Gaussian domain of Notes 4 iff the cap is below
that scale, `3^d < 3^{d/2}p^{m/2} ⟺ 3^d < p^m`: **exactly the hard phase.** In the i.i.d. model the Lyapunov ratio is `(E|1+2cos|³/3^{3/2})^d p^{−m/2} = 1.404^d p^{−m/2}`,
`2^{−769}` at the prize level 1024. In the easy phase the cap exceeds the scale and the sum can be dominated by its largest terms, the concentrated
directions: the extreme-value regime of Notes 5, where the LLT must control `max|φ|`, which is aperiodicity, and does (Theorem A). The stable laws of the
generalized CLT never enter: the direction functions are bounded by `3^d`, and the number of directions `p^m` exceeds every moment ratio
(`E(1+2cos)^4 = 19` per step is the count of coordinatewise-trivial quadruples `a + b = c + d`, so the fourth moment over directions is the trivial
`19^d`, not an LLT). Measured at `N = 16`: `|S|` is between `0.34` and `0.84` of the Gaussian scale in both phases, and in the hard case `(p, m) = (97, 2)`
`S = 1 − 3^8` exactly, the equation of B. The sharp hard-phase condition is `|S − (1 − 3^d)| < p^m`; §9.17's `|S| < p^m − 3^d + 1` is the sufficient form.

**Crystal, glass, and the failure of Lindeberg `[D]`.** Unreduced geometric steps `±2^e` (a Fermat prime) are a walk with one dominant step: the
Lindeberg condition fails, there is no central limit, the sum is a signed binary integer, and `P(S = 0) = 3^{−d}` exactly by digit uniqueness, the
crystal of §9.14. Reduction mod a generic `p` makes the steps comparable in size (Lindeberg holds mod `p`), the walk is aperiodic and mixes in
`m log_3 p` steps; B says the reduced walk, stopped before it has mixed, still returns to `0` only trivially, as the crystal does. Aperiodicity is
what distinguishes the glass from the crystal; it is not what proves B in the glass.

**Verdict.** Aperiodicity enters as the uniform gap in the one-coset characteristic functions after the shell (periodic) part is removed; it proves the
easy-phase LLT for bounded `m` at every prime; in the hard phase, where the prize sits at every level, the walk has not mixed, the maximal direction
function is below the Gaussian scale, and B is the Gaussian-scale cancellation `|S − (1 − 3^d)| < p^m`, which no aperiodicity statement reaches. The
prize is not proved.

### 9.20 Can the wrap be controlled 2-adically through the depth? The cyclotomic contact at every prime, the resultant budget, and the digits of the wrap (2026-10-24) `[P]`/`[T]`/`[M]`/`[D]` as marked

**Answer.** Through a budget, yes; through a congruence, no. The budget is the product formula on the norm, it is the knife-edge argument of
§9.2 ("heights plus one 2-adic bit"), and it is exhausted at `r` above conductor 512. The digits of the wrap are the least significant bits of the
orbit, a functional of maximal ANF degree in the exponent bits, which no finite depth reaches. Harness `o026wy`.

**One invariant at every prime `[P]`.** For `t` pair-free ternary of conductor `N = 2d`, `T(x) = Σ_e t_e x^e`, `α = T(ζ_N)`, define at each prime `q`
the *cyclotomic contact* `c_q(t) = deg gcd(T mod q, Φ_N mod q)`. At `q = 2`, `Φ_N ≡ (1 + x)^d` and `c_2(t)` is the multiplicity of the root `1`: the
depth of §9.18, equal to `v_π(α) = v_2 N(α)` (it is `< d` since a nonzero pair-free ternary `T` has odd entries, `T ≢ 0 mod 2`). At `q ≡ 1 mod N`,
`c_q(t) = #{k ∈ (Z/N)^× : T(a^k) ≡ 0}`, the accidents in the full orbit, distinct simple roots. At `q` of rung `j < n`, `Φ_N mod q` is a product of
irreducibles of degree `f_q = ord_N(q)` and `c_q(t) ∈ f_q Z`: Frobenius orbits of accidents in `F_{q^f}`. **Depth and accident count are the same
quantity at two primes**: the ramified contact (one root with multiplicity) and the split contact (many simple roots), the sentence of §9.18 about
the pole at `x = 1` resolving into distinct frequencies. Checked at `N = 16` `[T]`: depth `= c_2 = v_2 N(α)` for all `6560` vectors (maximum `7`,
the full sections of §9.2); `c_q ∈ f_q Z` and `c_q ≤ v_q N(α)` for all `5600` odd prime divisors of all norms.

**The budget `[P]`.** `N(α) = Res(T, Φ_N) = ± Π_q q^{v_q}` with `v_q ≥ c_q`, and Parseval plus AM–GM give `|N(α)| ≤ s^{d/2}` for weight `s`. So
> `c_2(t) + Σ_{q ≡ 1 (N)} c_q(t) log₂ q + (other primes) ≤ (d/2) log₂ s`:
every unit of 2-adic depth is one bit less for accidents at `r`, and a vector of depth `m` has no accident at any split prime `q > s^{d/2}/2^m`.
At the knife edge the budget is tight to within one bit and the full section's depth `d − 1` closes it: **the theorem of §9.2 is 2-adic control
of the wrap, in the only form it exists.** Above the edge the slack is hundreds of bits (§9.2), and the depth of a failure is capped only at the
slack: at conductor 1024 at `r`, depth `≤ 264` (§9.12, §9.14), which excludes a `2^{−264}` fraction of vectors (depth `≥ m` has density `2^{−m}`,
`Z[ζ]/π ≅ F_2` at every step). Conductor 16 `[T]`: the largest prime with an accident at depth `m = 0, 1, 2, 3, 4, 7` is `881, 577, 193, 17, 17, 17`
against the bound `2401/2^m = 2401, 1200, 600, 300, 150, 19`; depth `≥ 1` (even support) alone excludes every prime above `1200`. The knife edge
in miniature; depths `5, 6` have no accident at all.

**The digits of the wrap `[P]` for the identities, `[T]`/`[M]` for the statistics.** `m_k ≡ S_k mod 2` (`r` odd) and
`S_k = Σ_e t_e A_{ke} ≡ Σ_{e ∈ supp t} LSB(A_{ke}) mod 2`, so
> `m_k mod 2 = ⟨s, λ_k⟩` over `F_2`, `s` the support indicator, `λ_k(e)` the least significant bit of the lift of `a^{ke}`:
the bit sequence of the power generator across the window. In the Möbius (ANF) basis, Lucas gives `C(e, j) ≡ [j ⊆ e]`, so the `j`-th binomial
moment `μ_j(t) = Σ_{e ⊇ j} s_e mod 2` is the Hasse derivative `D^{(j)}T(1) mod 2`, `depth(t) ≥ m ⟺ μ_j = 0 for all j < m`, and
> `m_k ≡ Σ_j c_j μ_j(t) mod 2`, `c` the ANF of `λ_k`.
The depth controls the parity of the wrap iff the ANF of the orbit's LSB pattern is supported on `j < m`: the depth sees the low ANF monomials of
the exponent bits, the wrap pairs with all of them. The LSB of `e ↦ a^{ke} mod r` is the hard bit of modular exponentiation and its Boolean
function of the exponent bits has near-maximal degree (results of Lange, Winterhof and Shparlinski on the Boolean degree of the discrete
exponential and logarithm `[D]`), so the top coefficients are present and no finite depth controls `m mod 2`, let alone the higher digits, which add
the carries of the adder. Conductor 16 `[T]`: identities exact for all `(t, p, k)`; over the `648` windows the ANF of the LSB pattern is that of a
random Boolean function of the three exponent bits (`c_7` present in `53.1%`, random `50%`; support inside `j < 4` in `24` windows, random `40.5`),
so the depth controls the parity in `3.7%` of the windows and never below depth `4`. `[M]` Among the `5376` accidents the parity of `m` is not a
function of the depth (both parities at depths `0`–`4`; at depth `7`, the full sections, `m` is even because `4` of the `8` lifts at `p = 17` are odd,
a property of the window and not of `t`); the share of `m = 0` by depth is `1760/3072, 768/1280, 352/640, 96/128, 64/128, 112/128` for
`m = 0, 1, 2, 3, 4, 7`: deeper vectors have smaller norms and therefore fewer wraps, the budget once more.

**With prime moduli `[P]`/`[D]`.** (i) The contact is one invariant across all primes with one budget, so the primes compete: a failure at `r`
(`c_r ≥ h` on the window) leaves at most `(d/2) log₂ s − h log₂ r` bits for `2` and every other prime; this is §9.14's coprimality in contact
language, and it is empty above the edge because the slack is large. (ii) The wrap itself has no prime structure: `m_k r = S_k` is an integer
attached to `(t, k, r)` through the lifts, which change with `r`; reducing it modulo another prime `ℓ` reads the residues of the lifts modulo `ℓ`,
a second unstructured sequence, except at `ℓ = 2`, where it reads the LSBs as above. What carries across primes is the depth: `c_2(t)` is a property
of `t` alone and caps the accidents at *every* prime through the budget. So the whole 2-adic control of the wrap is one sentence: deep vectors are
small-norm vectors, and small norms have no room for large primes.

**Status.** Budget yes, congruence no; the budget is the knife-edge theorem and ends at conductor 512 at `r`. Nothing moves a level above 512.
The prize is not proved.

### 9.21 Why every technique stops at the same place (2026-10-24) `[P]` for the exponents, `[D]` for the diagnosis

**The same place.** Measure the problem in constraint bits per spin, `β := m·b/d` (so `κ = β/log₂ 3`; at the prize ratio `β = b/64 = 3.98`, the same at
every level). Heights decide B at a level iff `β > ½ log₂ d` (§9.2, §9.13). The Fourier methods — the local limit theorem, aperiodicity, one-coset
bounds, absolute values, §218 — decide the count iff `β < log₂ 3`, the easy phase (§9.17, §9.19). The second moment reaches `3^{d/2}` and never `0`
(§9.17, Theorem B). The class group decides only when the cofactor is forced trivial, which is the heights edge again (§9.11). Averages over primes,
windows, dilations or lattices decide nothing about one instance (§9.9, §9.12). So the unproved window is exactly
```
log₂ 3  <  β  <  ½ log₂ d ,          i.e.   1 < κ < log₂(d)/(2 log₂ 3),
```
of width `½ log₂(d/9)` bits per spin, growing with the level, and empty iff `d ≤ 2^{2β} = 250 = p^{1/32}`: the knife edge is the point where the two
edges meet. The prize's `β = 3.98` lies inside the window at every level from 512 on, by the ratios `1.13` (1024), `1.26` (2048), `2.51` (`2^{21}`),
`3.89` (`2^{32}`), the last being the "3.9 primes per ternary element" of §9.2. Harness `o026wz`.

**Two structures, one invariant each `[D]`.** A failure is a vector `t` that is *small* in the additive, archimedean structure — the coefficient box
`{0, ±1}^d` — and *divisible* in the multiplicative, `p`-adic structure — the ideal `𝔞_W`. The two structures meet only through the ring `Z[ζ]`, and every
technique uses one of them exactly and the other through a single invariant.
- Heights use the box exactly and the ideal only through the norm `N(T)`, one integer: above `β = ½ log₂ d` the integers of the allowed size can be
  divisible by `p^m`, and the norm does not know which ones are.
- The class group uses the ideal exactly and the box only through the norm bound on the cofactor: above the knife edge the cofactor ranges over
  every class (§9.12).
- Fourier uses both, linearly: the product structure of the box is exact (independent coordinates), the ideal enters through the values `f_θ(a^e)`,
  and the problem becomes equidistribution of a polynomial on one coset of `μ_N` — a statement about the multiplicative structure alone, in which the
  box has disappeared into the main term.
- Lattice reduction uses both exactly, which is why it is the only method without a conceptual wall and the only one with a computational one
  (gap-SVP with gap 3.8 in dimension `d`, no certificate below `√d`, §9.10).

**The sum-product wall `[D]`.** `μ_N` is a multiplicative subgroup of size `p^{1/8}`. Every Fourier-side statement reduces to incomplete exponential sums
over one coset of it. Weil's square-root cancellation, the one known source of exponential-strength pseudorandomness for a deterministic algebraic
object, needs complete sums: over a subgroup it gives `deg·√p`, trivial once `N < √p`. Below `√p` the only tool is sum-product (Bourgain–Glibichuk–
Konyagin): power savings `p^{−δ}` with tiny `δ`, for relations with a bounded number of terms. B needs an exponential saving, `3^{−d/2}` (Theorem C),
for relations with `s ≥ 251` terms. Two gaps at once — power against exponential, bounded against many terms — and nothing in additive combinatorics
bridges either for a single subgroup.

**The level-resolution wall `[D]`.** The walk `t ↦ E(t)` has `p^m` levels and B is about one of them. Moments over directions measure the whole
spectrum: the second moment counts pairs of equal energy, including the `3^d` diagonal pairs, and Cauchy–Schwarz loses exactly a square root — half the
margin, for every `m` and every level. Higher even moments are determined by coordinatewise-trivial tuples (`19^d`, §9.19), odd moments are easy-phase
counts for larger alphabets. The only quantity that resolves the zero level is the first moment, and it is the conjecture. Norms, classes and
densities are averages over levels of the same kind.

**The instance wall `[D]`.** Averages over primes (§9.9), windows, dilations (Law 4), Galois orbits, the Hilbert class field (§9.12) and the space of
lattices (§9.9) prove the random model for a family and say nothing about one member: the exceptional set has measure zero, so "almost all" is
trivial, and the error terms are polynomial where the single instance deviates by `2^{−0.116d}` or `2^{−200}`. The one input uniform over all
instances, heights, is the one that stops at the knife edge.

**What is going on `[D]`.** B asserts that one specific deterministic object — the geometric progression of a root of unity, read in a ternary box —
is pseudorandom at exponential precision: no additive relation with `≥ 251` ternary terms beyond those forced by symmetry. Mathematics certifies
the pseudorandomness of a named deterministic object in exactly three ways: by *size*, when the structure cannot fit (heights, Liouville, digit
uniqueness at Fermat primes); by *algebraic completeness*, when the object is a whole variety whose cohomology forces cancellation (Weil); or by
*exhaustion*. The first stops at `β = ½ log₂ d`, the second needs `N > √p`, the third costs `2^{150}` at the first open level. Everything else —
averages, moments, equidistribution, class-field theory, random-energy models, local limit theorems — is a statement about families, and a family
statement has error terms that are structurally polynomial where the instance needs exponential. It is the wall of the normality of `π`, of the centre
column of Rule 30, of a single Collatz orbit: the genericity of a named object. A proof of B would be a new source of exponential cancellation for
incomplete sums over small subgroups with many-term relations, an exponential sum-product theorem, and its first consequences would lie outside this
problem (additive energy of small subgroups, Waring over subgroups, an uncertainty principle over `F_p` for structured supports). Short of that, what
is honest and banked is: the knife-edge theorem (size), the exact reductions (shell recursion, (U), the REM form, Theorem C), the conditional
theorem, and the designers' rule.

**Status.** The prize is not proved.

### 9.22 Across moduli: a ternary vector is one integer and its accidents at all primes are its factorization; the complete table at the horizon and the two dependences (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**The object `[P]`.** For `t` pair-free ternary of conductor `N`, `α = T(ζ_N)`, the accidents of `t` at every prime at once are the factorization of
`N(α) = Res(T, Φ_N)`: `v_q(N(α)) ≥ c_q(t)`, with equality unless a prime ideal above `q` divides `α` twice (the window condition vanishing to
second order), and the primes of rung `j` enter as `f_q`-th powers (§9.20). So "B at all moduli" is one question, the distribution of the values of
the norm form on ternary vectors, which integers occur and with which factorizations; B at `r` is one fibre, how often `r^h` divides with the `h`
factors at the prescribed conjugates. Across moduli there are exactly two dependences between primes, and the horizon shows one of them whole.
Harness `o026xa`.

**The complete table at conductor 16 `[T]`.** `Gal × ⟨ζ⟩` (order `128`) acts on the `6560` vectors: `69` orbits (`37` free of size `128`, `26` of size
`64`, `4` of size `32`, `2` of size `16`), `41` distinct norm values, all `≤ 2401 = 7^4`, median `128`. On every orbit the number of accident pairs `(t, k)`
at a split prime is a multiple of `128` (a stabiliser of order `2` pairs the frequencies): the quantum in every per-prime count of §9.16.
`Σ_q c_q log₂ q + depth = log₂ N(α)` exactly for `6432` vectors; the other `128` (one orbit) have a prime ideal above `17` dividing `α` twice. Every rung
at once, vectors with `q^f | N(α)` against the descent rate `6560·(8/f)·q^{−f}`: split primes `17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881`
with `2560, 512, 512, 256, 128, 128, 256, 128, 128, 128, 128` against `3087, 541, 464, 272, 218, 156, 149, 131, 121, 91, 60`; `f = 2`: `7, 23, 31` with
`448, 64, 64` against `536, 50, 27`; `f = 4`: `3` with `160` against `162`; `5^4`, `41^2`, `47^2` fit the budget with rates below one orbit and do not occur;
observed/rate `= 0.875` over the primes with `q^f ≤ 2401/8`. The descent law of §9.6 at every rung and the budget `q^f ≤ 2401` as the knife edge of
each rung, in one table.

**Dependence one, archimedean, the size law `[P]`+`[T]`.** The only pair of odd primes dividing one norm is `(17, 97)`, one orbit; no vector has three;
every pair with product of `q^f` above `2401` is excluded exactly. Within the budget the joint counts are below naive independence, `(17, 97)` `128`
against `200`, `(17, 113)` `0` against `200`, `(7, 17)` `0` against `175`, not because the primes interact but because norms are small: `320` vectors have
norm `≥ 1649`, and the AM–GM defect `4 log₂ s − log₂ N` averages `2.85` bits. The across-moduli model is therefore a *size law first*, the distribution
of `log N(α)` at the archimedean place, *and local independence given the size*: the primes see each other only through the integer they must
multiply to, and at the horizon this can be checked to one orbit and no further. The depth × prime table shows the same corner suppression. This
is the one across-moduli structure that is a theorem, and it is heights: §9.2 at the edge, §9.9.2 as "at most `⌊32 log₂ s/b⌋` primes per vector"
(`1` for `d ≤ 2^{15}`, `3` at the prize conductor), §9.14 as coprimality of the cofactor. At `r` the size law is spent above 512: a failure's norm has
hundreds of bits of slack and every factorization of the slack is allowed.

**Dependence two, the class group `[P]` from §9.11.** From conductor `64` (`h = 17`; conductors `≤ 32` have class number `1`, so the horizon table
carries no trace of it) the ideal `(α)` is principal, so across moduli the classes sum to zero: a joint accident at primes `q_1, q_2` with window
patterns `W_1, W_2` and cofactor `𝔟` needs `[𝔞_{W_1}(q_1)] + [𝔞_{W_2}(q_2)] + [𝔟] = 0` in `Cl`. The Frobenius classes of the primes in the Hilbert class
field couple the admissible frequency patterns across primes; at one prime this is §9.11, and above the knife edge the cofactor class absorbs it (§9.12).

**What across moduli does not give `[D]`.** (i) Composite moduli: an accident modulo `M = Π p_i` is a joint accident at every `p_i` and the budget
reads `log M`, the same inequality; Reed–Solomon codes over rings are another problem. (ii) A "Rule 30 modulo `q`": the dictionary of §9.16 is a
dictionary of mechanisms, not a map, and a nonlinear automaton over `F_q` is not our object. (iii) The random model across moduli is Cramér for the
norm form, independent primes given the size; Maier's lesson is that Cramér fails through small-modulus correlations, and here the small moduli are
the fold tower, removed exactly by the shell recursion (§9.14); at the horizon no further correlation is visible, and the first open level at `r` is
beyond any horizon.

**Status.** Across moduli the problem is the factorization statistics of a norm form on ternary vectors; two dependences are theorems (size, class
group), both exhausted at `r` above 512; the rest is local independence, which is B. The prize is not proved.

### 9.23 Safety as a computational problem: certifying B against breaking it, level by level (2026-10-24) `[P]` for the reductions, `[D]` for the estimates

**Two computations.** For a configuration `(p, N, ρ, δ)` the proximity gap at the prize ratio is B at every level `N_v ≤ N` (§9.7), and each level is a
finite statement: no ternary vector of weight `≥ p^{1/32}` in the ideal lattice `𝔞_{W_v} ⊂ Z^{d_v}`, `d_v = N_v/2`. Two different computations attach to it.
*Certification*: prove the lattice has no such vector — exact-SVP-sized, `2^{150}` at `d = 512` (§9.10), beyond any budget above the heights edge.
*Attack*: if a bad odd part exists at level `v`, an adversary must find it — the attack words of §5 are built from the bad set `[P]`, and the bad set is
recovered from attack words by decoding the combinations `[D]` — and that is a planted-short-vector problem in `𝔞_{W_v}`, the planted vector of norm²
`s ∈ [251, d_v]` against `det^{1/d} = p^{1/32} = 249.7`, the same at every level. Finding is far cheaper than certifying. With the standard unique-SVP
estimate (BKZ-`β` succeeds iff `√s·√(β/d) ≤ δ_β^{2β−d−1}·p^{1/32}`; core-SVP cost `2^{0.292β}` classical, `2^{0.265β}` quantum; harness `o026xb`), at BLS12-381:

| conductor | `d` | B | attack on an accident, classical (lightest / full weight) | quantum |
|---|---|---|---|---|
| `≤ 256` | `≤ 128` | proved (heights) | — | — |
| 512 | 256 | knife edge, item 15 | `2^{30}` | `2^{28}` |
| 1024 | 512 | open | `2^{65}` / `2^{76}` | `2^{59}` / `2^{69}` |
| 2048 | 1024 | open | `2^{134}` / `2^{170}` | `2^{121}` / `2^{154}` |
| 4096 | 2048 | open | `2^{273}` / `2^{369}` | `2^{248}` / `2^{334}` |
| `≥ 8192` | `≥ 4096` | open | `≥ 2^{553}` | `≥ 2^{502}` |

**Reading.** Soundness against a `2^{128}`-bounded adversary — which a STARK assumes anyway through Fiat–Shamir and hash commitments — needs at each
level either a proof of B or an attack cost above `2^{128}`. At BLS12-381 every level from 4096 on is protected by lattice hardness alone; 2048 is
protected classically and marginally against quantum sieving for the lightest accidents; the levels `≤ 256` are proved; 512 is proved for `b ≥ 256` and
at `r` pending one class computation (an accident there would be found in `2^{30}`, so it must be proved, not protected). **The residual risk of the
configuration concentrates at conductor 1024, dimension 512: the one level that is neither proved nor computationally protected**, where B rests on the
random model (`2^{−1228}`, §9.9) and the class-group shadow (`2^{−208}`, §9.12). The asymmetry is intrinsic to lattices: certifying emptiness at `d = 512`
costs `2^{150}`, finding a planted vector `2^{65}`.

**The field-size rule `[D]`.** The knife edge is `d = 2^{b/32}` and the first open level is conductor `2^{⌊b/32⌋+2}`, so the attack cost at the first open
level is a function of `b` alone: `b ∈ [256, 288)`: conductor 1024, `2^{64}` down to `2^{58}`; `[288, 320)`: 2048, `2^{119}` to `2^{110}`; `[320, 352)`: 4096,
`2^{229}` to `2^{215}`; `b ≥ 352`: 8192, `≥ 2^{446}`. Hence
> **a scalar field of at least 320 bits makes every level of the prize-ratio proximity gap either proved by heights or protected by a planted-lattice
> problem of cost `≥ 2^{229}` (`2^{208}` quantum); at 288 bits the first open level is protected at `2^{119}`; at 255 bits level 1024 is protected only by
> the random model.**
This is the companion of §9.13: 992 bits buys "proved at every level", 320 bits buys "proved or lattice-hard at every level".

**The assumption that remains `[D]`.** The computational layer protects against *accidental* bad sets — the ones the random model prices at `2^{−1228}`,
which, if they existed, would be unstructured and findable only by lattice reduction. It does not protect against a *structured* family of bad sets,
which would be findable by its structure; the structured families known are the fold-closed sets, counted exactly, and the Fermat-type crystals, absent
at `r` (§9.14). So the security statement for a configuration is
```
(proved levels)  ∧  (protected levels)  ∧  S,      S = "no algebraic family of bad odd parts beyond the fold-closed ones at the unprotected levels".
```
`S` is the mathematical content of B; at BLS12-381 it is needed at conductor 1024 and, quantum-marginally, at 2048. The class-group shadow (§9.12),
the REM measurements (§9.15) and the Chebotarev density of the knife-edge test (§9.11) are the evidence for `S` at those levels; none is a proof. The
layer can be made concrete as a challenge: *find a ternary vector of weight `≥ 251` in `𝔞_{{1,3,…,15}} ⊂ Z[ζ_{1024}]` at `r`* — the 512-dimensional
lattice of §9.10 — *or exhibit a structured one.*

**Status.** Safety per configuration is a computational statement at every level but one; at that level, and only there, it is the random model. The
prize is not proved.

### 9.24 What the technique must do, and the one exact identity at the split prime: the direction function is a cyclotomic unit (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**The specification `[D]`, each item forced by a theorem of this note.** (1) *An identity, not a bound.* Square-root cancellation in the direction
sum gives `r^{h/2} = 2^{1.99 d}` against `3^d = 2^{1.585 d}`, so every absolute-value method loses by arithmetic; at the horizon the absolute sum
`L1 = Σ_{ξ≠0} |F(ξ)|` exceeds the true count by a factor `≥ 12` for every `p ≥ 1000` at conductor 16 (`47×` at `257`) `[T]`. (2) *Compute the overflow
vector* `μ(t) = (Σ_e t_e A_{ke}/r)_{k∈W}` and show it avoids `Z^h` off the structured family (§9.18). (3) *Quadratic in the spectrum:* the alphabet enters
only through `1_A² = 1_A`; by Newton, B says that a divisor of `X^N − 1` over `F_r` with a gap of `h` after its leading coefficient is a polynomial in
`X^{2^v}`, a Rédei/Lam–Leung statement at the split prime. (4) *Galois-equivariant, with a descent for the interval window.* (5) *Reproduce the
structured family exactly,* fenced by place: Lucas at `2`, the norm at `∞`, the class at the edge. (6) *Pass the horizon first:* Fermat, the knife
edge, ball windows at 128, the conductor-16 tables of §9.16–§9.22. Harness `o026xe`.

**The interval descent exists and is the Pell pair `[P]`.** Write `T = T_0(x²) + x T_1(x²)` with `T_0, T_1` ternary at level `d`; then
`T(ζ^k) = T_0(ω^k) + ζ^k T_1(ω^k)`. For an antipodally closed window `{k, k + d}` this splits into `T_0(ω^k) = T_1(ω^k) = 0`, a ternary-preserving
descent, which is why ball windows are proved (§6). For the interval it is the twisted ratio `T_0(b^k) ≡ −a^k T_1(b^k)`, the Pell condition
`T_0² − y T_1² ≡ 0` at `y = b^k`: the pair must interpolate the square root of `y` on the window. Iterated to the bottom the descent is the norm
(`N(T_0(ω)² − ω T_1(ω)²) = N(T(ζ))` exactly, all `6560` vectors), that is heights; stopped at one level it is the core of the fold-calculus lane
(Pell coordinates, Hensel dichotomy, square class). So the one constructive demand of the specification is the campaign's core problem in its own
coordinates: there is no new descent, and the technique must act on the Pell pair with the twist.

**The overflow does not descend `[P]`+`[T]`.** `S_k(T) = S_k^{(0)} + A_k S_k^{(1)} − r Σ_{e'} t_{2e'+1} q_{k,e'}`, with `S^{(0)}, S^{(1)}` the level-`d`
window sums of `T_0, T_1` and `q_{k,e'} = (A_k B_{ke'} − lift(A_k B_{ke'}))/r` the multiplier's own wraps, of size up to `r/4` (`1199` at `r = 4993`):
two terms of order `r² √d` cancel to an overflow of order `√d` (`8.6·10^6` against `9707`). The wrap is a fine invariant of one level, not a
recursive one.

**The one exact identity at the split prime `[P]`.** The Lee–Yang factor is a cyclotomic unit:
`1 + 2cos(2πu/p) = ζ_p^{−u} Φ_3(ζ_p^u) = ζ^{−u}(ζ^{3u} − 1)/(ζ^u − 1)`, a unit of `Z[ζ_p]^+` for `u ≠ 0`, `p ≠ 3`. Hence the direction function
`F(ξ) = Π_{e<d} (1 + 2cos(2π u_e(ξ)/p))`, `u_e(ξ) = Σ_{k∈W} ξ_k a^{ke}`, is `3^{|Z(ξ)|}` times a cyclotomic unit, `Z(ξ) = {e : u_e(ξ) = 0}`, and since the
punctured line `{cξ : c ∈ F_p^×}` is the Galois orbit of `F(ξ)` under `Gal(Q(ζ_p)/Q)`,
> `Π_{c ∈ F_p^×} F(cξ) = 3^{(p−1)|Z(ξ)|}`,  and  `p^h 𝒩 − 3^d = Σ_{[ξ] ∈ P^{h−1}(F_p)} Tr_{Q(ζ_p)/Q} F(ξ)`.
Refinement: over every `⟨3⟩`-orbit `{3^i ξ}` the product is `3^{o|Z(ξ)|}`, `o = ord_p(3)` (the difference quotient `Φ_3` telescopes under `×3`, and
`Σ_{i<o} 3^i ≡ 0 mod p`), and the number of negative terms on every line and every `⟨3⟩`-orbit is even. Checked `[T]`: `h = 1` at all 81 primes;
`h = 2` (`W = {1, 3}`) on all `p + 1` lines at `p = 97, 113`, where exactly `d = 8` lines carry `|Z| = 1`. Reading: the count is a sum of traces of
explicit cyclotomic units of `Q(ζ_p)`; the geometric mean of `|F|` along every line is exactly `1` (the exact form of the Mahler-measure fact used in
§9.17), so the large values at tilted directions are paid for, in log, by small values on the same line. This is the exact bookkeeping of the
*sizes*; the signs along a line are constrained only in parity, and B needs the additive statement, the traces, which the multiplicative identity
does not give. The problem has two multipliers: `×2` on exponents, the fold of `μ_N`, and `×3` on directions, the alphabet, whose factor is the
Dirichlet kernel of order `3`.

**A second exact instance, dual to Fermat `[P]`+`[T]`.** For one condition, if `3 ∈ μ_N` then `×3` is a shift of the orbit and `F(ξ) ≡ ±1`; with `3` of
order `N`, `F ≡ −1` and `𝒩 = (3^d + 1)/p − 1` exactly (`p = 17`: `385`; `p = 193`: `33`; the only primes below `5000` with `3 ∈ μ_16`). The random count with
no error term, obtained from the alphabet's prime instead of the domain's: `2 ∈ μ_N` makes the lifts carry-free (§9.14), `3 ∈ μ_N` makes the
direction function telescope. For `h ≥ 2` the dilation by `3` shifts `e` by `j/k`, differently for each `k`, and only the line identity survives.

**Status.** The specification stands with one item settled: the "new descent" is the Pell pair, already the core. The first exact per-prime identity
on the direction sum is that it is a sum of traces of cyclotomic units with unit norm on every line; nothing additive follows from it yet. Nothing
moves a level above 512 at `r`. The prize is not proved.

### 9.25 What would prove that nothing additive follows, and what an accident would entail (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**A. Nothing additive follows from the unit identity: proved by blindness `[P]`.** The identity `Π_{c∈F_p^×} F(cξ) = 3^{(p−1)|Z(ξ)|}` and the
even-parity law of §9.24 use only that each factor `ε(u) = 1 + 2cos(2πu/p)` is a unit of `Q(ζ_p)` whose Galois orbit is the line; they hold for
*every* configuration of columns `v_e ∈ F_p^h`, not only for the orbit `(a^{ke})_k` (checked on 30 random configurations). Two configurations with
identical multiplicative data and different counts: `h = 1`, columns `(1, λ)` have `Z` empty on every line and line product `1` for every `λ`, with
count `3` at `λ = 1` and `1` at `λ = 2`; `h = 2`, three columns in general position with `v_3 = v_1 + v_2` against three generic columns have the
same matroid and counts `3` and `1`. The count is not a function of the multiplicative data, so no additive statement follows from it at any prime
or window. The principle: the identity sees the `F_p`-matroid of the columns (which `ξ` are orthogonal to which `v_e`) and B is a statement about
their *ternary* dependencies, which the matroid does not determine. Any technique must therefore use that the columns are a geometric
progression, `v_e = A^e 𝟙` with `A = diag(a^k)_{k∈W}`, and not their linear algebra alone: the split-prime twin of the field-free no-go (L1), a
progression-free no-go. Harness `o026xf`.

**B. The direction function is a Riesz product along the `A`-orbit of the direction; B is uniqueness of a digit expansion `[P]`.**
`F_N(ξ) = F_d(ξ)·F_d(Aξ)` with `F_d` the level-`d` direction function (nodes `b^k = a^{2k}`, exponents `e′ < d/2`); iterated,
> `F(ξ) = Π_{i<d} ε(⟨A^i ξ, 𝟙⟩)`,
the Fourier transform of the Minkowski sum `S_N = Σ_{i<d} A^i {0, ±𝟙}`. So the points `Σ_e t_e v_e` are the digit expansions in base `A` with digit
set `{0, ±𝟙}`, `𝒩` counts the expansions of `0`, and `𝒩 = #{(t_0, t_1) : V_d t_0 = −A V_d t_1}`: B at level `N` says the level-`d` image set and its
twist by `A` meet only at `0` beyond the structured coincidences. Checked for all directions and all `t` at `p = 97, 113`. This is the Bernoulli
convolution on the finite torus with base `A`; its archimedean twin, `Σ ± λ^i` for algebraic `λ` (Erdős, Solomyak, Hochman, Breuillard–Varjú, in
the arsenal since August), has its collisions governed by the Mahler measure of `λ` through the product formula, that is by heights, and only up
to constants; the root of unity `ζ_N` has Mahler measure `1` and its collisions are the fold-closed sums (characteristic zero), and modulo `𝔭` the
heights are gone. In the Rule 30 dictionary the base-`A` expansion is the carry-free representation that binary lacks: the digits add without
carry (a Minkowski sum), the base is the multiplier, and uniqueness of the expansion is B.

**C. What an accident entails, item by item, each with its wall `[P]` unless marked.** Assume `t` ternary, not fold-closed, with
`Σ_e t_e v_e = 0` at `r`, level `N_v`, window `W`.
1. *Mean.* `F(ξ) = 𝒩 +` oscillation, so the mean of `F` over `F_r^h` rises by exactly `1` per accident and by the orbit quantum per Galois-unit
   orbit, while every subproduct of `≤ h` factors keeps mean exactly `1` (`h`-wise independence; the mean over `h + 1` columns is `1 +` the ternary
   relations among them, `0` of `56` triples at `p = 97`). The contradiction would be an upper bound on the mean of the full product, i.e. on the
   sum of the traces of the units `F(ξ)`: additive, and blind-proof by A.
2. *Galois amplification.* The conjugates `T^{σ_j}` are accidents for `W` and `T` is one for every dilated window `jW`; one accident is a quantum
   of them. Summed over all `h`-subsets `W′` of the odd frequencies, `Σ_{W′} 𝒩(W′) = Σ_t C(c_r(t), h)`, the `h`-th factorial moment of the contact
   (the number of roots of the ternary polynomial in `μ_N ⊂ F_r`), of random value `C(d, h)·3^d/r^h = 2^{−2.28 d}`; the single-condition moments of
   order `≤ h` are exact, and the `h`-th factorial moment of the contact is B for all `h`-subsets at once.
3. *Pell descent.* `(T_0, T_1)` interpolates the square root on `W`; `R = T_0² − ωT_1² ∈ Z[ω]` has height `≤ d` and lies in the level-`d` window
   ideal; `R` is a relative norm from `Q(ζ)`, so it satisfies the local norm conditions (Hasse), nontrivial only at the prime above `2`: the square
   class and Hensel items of the fold calculus, exact information about the `π`-adic digits of `R` and none about `r`; iterated to the bottom it
   is heights (§9.2).
4. *Overflow.* `μ(t) ∈ Z^h`, a ternary relation among the fractional parts `{a^{ke}/r}`; there is no theory of such relations at height `1` (the
   subspace theorem is vacuous there, §9.20).
5. *Across moduli, class group.* The cofactor has norm `≤ s^{d/2}/r^h`, hundreds of bits of slack above 512, and class `−[𝔞_W]`; coprimality and
   class constraints exclude `2^{−264}`-fractions (§9.12–§9.14, §9.22).
6. *Occupancy `[T]`.* The `3^8` points `V t` at `p = 97`, `h = 2`, fill the `9409` cells with multiplicities `{0: 3744, 1: 4833, 2: 768, 3: 64}` against
   Poisson `{4685, 3267, 1139, 265}`: the first moment is exact (mean `𝒩 = 1`) and the pair statistics at a prime below the norm scale are
   sub-Poisson (weighted `{0, ±1, ±2}`-relations `1920` against `4574` random), the pair law at a small prime; not pursued.

**D. What a contradiction must therefore be `[D]`.** Items 3 and 5 are exact at the ramified and class-group places and say nothing about `r`;
items 1, 2, 4 are at the split place and are B restated. A contradiction has to transport a statement from the first group to the second, from the
`×2` structure (fold, Galois, the base of the digit system) to the `×3` structure (the alphabet; the signs and sizes of `F` along `⟨3⟩`-orbits).
The one exact bridge is the Riesz factorisation `F_N = F_d · (F_d ∘ A)`, which turns B at level `N` into decorrelation of `F_d` under the diagonal
map `A`: a mixing statement for the diagonal action on the finite torus with the observable `F_d`, whose Fourier coefficients are the level-`d`
ternary points, i.e. B one level down. The descent is exact and conserves the problem, as the norm conserves the budget. What is proved here is
negative and sharp: nothing additive follows from the unit structure (A); the digit-system form identifies B with uniqueness of expansion in base
`diag(a^k)` (B); every consequence of an accident is either exact and elsewhere, or B itself (C).

**Status.** No lever. The prize is not proved.

### 9.26 The ×2 → ×3 transport exists, exactly, and reaches the first octave resonance: the r-adic digits of the direction unit (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**Where a transport must live `[P]`.** The direction unit `F(ξ)` lies in `Q(ζ_p)`, where `p` is totally ramified: `𝔓 = (ζ_p − 1)`, and every element
has an expansion in `π = ζ_p − 1` with digits in `F_p`. This is the twin of the fold tower: in `Q(ζ_N)` the ramified prime is `2` and the `π`-adic
digits are Lucas–Kummer data; in `Q(ζ_p)` the ramified prime is `p` itself, and the digits of `F(ξ)` are harmonic data of the window. So the `×3`
object has a `×2`-structured expansion at the one place of its own field where expansions are exact. Harness `o026xh`.

**The expansion `[P]`.** `ε(u) = 1 + (1+π)^u + (1+π)^{−u} = 3 + Σ_{m≥2} c_m(u) π^m`, `c_m(u) = C(u, m) + (−1)^m C(u+m−1, m)`, an even polynomial in
`u` of degree `m` (`c_2 = u²`, `c_3 = −u²`, `c_4 = (u⁴ + 11u²)/12`). Hence the `π^m` coefficient of `F(ξ)/3^d − 1` is a polynomial in the even power
sums `P_j(ξ) = Σ_{i<d} u_i(ξ)^j`, `j ≤ m`, and modulo `p`
> `P_j(ξ) ≡ d · Σ_{k_1 + ⋯ + k_j ≡ 0 (mod N), k_m ∈ W} ξ_{k_1} ⋯ ξ_{k_j}`,
the `j`-fold resonances of the window at octave multiples (the geometric sum over the orbit kills every other multiset). Therefore
`v_𝔓(F(ξ) − 3^d) = j_min(ξ)`, the first even `j` whose resonance polynomial does not vanish at `ξ`: all lower digits of every direction unit are
those of the constant `3^d`. For the interval window `j_min = 2⌈N/(2(2h−1))⌉` (`j` odd frequencies sum to an even multiple of `N` only for even `j`;
checked against brute force for `N = 16…1024`, `h = 1…5`). Exact at the horizon by division in `Z[ζ_p]`: at `p = 97` and `113`, `W = {1}` gives
`v = N = 16` for every `ξ ≠ 0` (at `p = 17` this is `F ≡ −1 ≡ 3^8 mod 17`, §9.24); `W = {1, 3}` gives `v = 6` when `ξ_1 ξ_3 ≠ 0` (the resonance
`3+3+3+3+3+1 = 16`, polynomial `48 ξ_1 ξ_3^5`) and `v = 16` when one coordinate vanishes; `P_2 = P_4 = 0` identically.

**Across the folds, harmonics, octaves, rungs `[P]`/`[D]`.** *Harmonics and octaves:* the digit of order `j` is supported on the `j`-term sums of
window frequencies that hit an octave multiple; the first digit sits at the additive diameter of the window, `j_min ≈ N/(2h−1)`. *Folds:*
`F_N = F_d · (F_d ∘ A)` (§9.25) multiplies the expansions, and `j_min(W, N/2)` is about half of `j_min(W, N)`: one fold costs one octave of reach.
*Octaves at the prize ratio:* `j_min = 66` for `N = 2^{12}…2^{16}` and `64`–`66` at every level, independent of the level, since `2h − 1 ≈ d/32`.
*Rungs:* at a prime `ℓ` of rung below `n` the window sums lie in `F_{ℓ^f}` and the factor is `ε(Tr u)`, so the digits are power sums of traces and
the resonance condition is a sum over Frobenius orbits of frequencies, the same mechanism `[D]`. *The two `×3`'s:* dilating the window
`W ↦ jW` (the Galois element `σ_j` of `Q(ζ_N)`) reindexes the orbit and leaves `F(ξ)` unchanged for every `ξ` (checked `j = 3, 5, 7`): the `×3` on
harmonics is a symmetry of `F`, the `×3` on directions is the cocycle of §9.24. For the alphabet `{0, 1}` the factor is
`1 + ζ^u = (ζ^{2u} − 1)/(ζ^u − 1)`, whose multiplier is `2`, the domain's own; the ternary sector is the one whose alphabet multiplier differs from
the domain's.

**Reach `[P]`.** `F(ξ)` known modulo `𝔓^m` determines `Tr F(ξ)` modulo `p^{⌊(m+p−2)/(p−1)⌋}` (the different of `Q(ζ_p)`), and the count needs
`Σ_ξ F(ξ)` modulo `p^{h+1}`, i.e. `m ≥ (h+1)(p−1)`. The transport gives `m = j_min ≈ 64`, a constant, against `h(r − 1) ≈ 2^{255} h`. So the transport
exists, it is exact, it is the harmonic content of the window, and it reaches a bounded number of `r`-adic digits at every level while the count
lives at depth `h r`. It is the `r`-adic twin of the knife edge: the ramified calculus of the dual field is exact to the first octave resonance and
silent beyond, as the ramified calculus at `2` is exact on the fold-closed family and silent beyond.

**Status.** The transport is a theorem and a dead end at depth `66` of `2^{255} h`. Nothing moves a level above 512 at `r`. The prize is not proved.

### 9.27 The Pascal triangle equivalent of the problem: three exact layers, and where the centre column has none (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**Layer 1: Pascal is the random model, Lucas is the structured family, Kummer counts the unfoldings `[P]`.** The count is
`𝒩(N, j, h) = C(N, j) p^{−h}(1 + o(1)) + 𝒩_struct`, and both terms are Pascal's triangle. Under rotation the `j`-subsets of `μ_N` split by exact
fold depth `v` (stabiliser `μ_{2^v}`): `f_v(j) = C(N/2^v, j/2^v) − C(N/2^{v+1}, j/2^{v+1})`, `Σ_v f_v(j) = C(N, j)`, `f_v(j) ≡ 0 mod N/2^v` (the orbit
size), `v_2 C(N, j) = n − v_2(j)`, and the Sierpiński row of a 2-power is `{0, N}` (checked for `N = 16, 32, 64` and by enumerating the `2^{16}`
subsets at `N = 16`). The involution proof of Lucas, `A ↦ −A` fixing the antipodal sets, is the fold; Kummer's carries count the levels between
the deepest structured shell and the top; the gasket is the depth-`n` skeleton. The shell law (§2 item 3) is this decomposition applied to the
count: a set of exact depth `v ≥ 1` is bad for `[1, h]` iff its fold `A²` (depth `v − 1`, size `j/2`) is bad for `[1, ⌊h/2⌋]` at level `N/2`, exactly
(checked `h = 1…4` at `p = 97` over all subsets of `μ_16`), and only the free shell `v = 0` is modelled, by `C(N, j)/p^h` (`p = 97`, `h = 1`: `16/18.8`,
`80/82.6`, `128/132.7` at `j = 4, 6, 8`). **The problem's triangle is Pascal's triangle shell by shell, each shell weighted by the window probability
of its quotient, and B is the statement that the free shell's weight is `p^{−h}` at `r`.** Harness `o026xi`.

**Layer 2: the `q`-Pascal triangle at `ζ_N` is the exact calculus of arcs `[P]`.** `[n]_{ζ^m} = p_m(arc of length n)`, the Dirichlet kernel, and
`Π_{i<n}(1 + xζ^i) = Σ_k ζ^{k(k−1)/2} [n, k]_ζ x^k`: the Gaussian binomials are the elementary symmetric functions of arcs, with the `q`-Pascal rule
`[n, k] = [n−1, k−1] + ζ^k [n−1, k]` (adding one point to the arc). At the ramified prime, `q`-Kummer:
> `v_π [n, k]_ζ = Σ_{j=n−k+1}^{n} 2^{v_2(j)} − Σ_{i=1}^{k} 2^{v_2(i)}`
(checked for all `105` nontrivial Gaussian binomials at `N = 16` through the norm). This is the triangle of `FOLD_UNFOLD_TOWER_20261021.md`
§3.2.48–3.2.50 (half Gaussian binomials, the carry element, the digit matrix): the left edge of the dictionary, exact.

**Layer 3: the trinomial triangle of the orbit, and where it has a Lucas theorem `[P]`.** The count is the constant term of
`P(X) = Π_{e<d} (1 + X^{v_e} + X^{−v_e})` in the group ring `Z[F_p^h]`, `v_e = (a^{ke})_{k∈W}`: the ternary alphabet's triangle, as Pascal's is the
alphabet `{0, 1}`'s and Rule 150's is `(1 + x + x^{−1})^t`. Rule 150's centre column is exactly the case of a single frequency equal to `0` over `Z`,
the central trinomial coefficients `#{t ∈ {0, ±1}^t : Σ t = 0}`, odd for every `t` by the pairing `t ↦ −t`, the ancestor of the doublets of §9.15 and of
the orbit quantum of §9.16. In `F_2[F_p^h]` squaring is the dilation of the torus by `2`, `P(X)² = P(X²)`, so `P mod 2` is an idempotent, `P² = P`, a
Lucas theorem for the problem's triangle, iff the configuration `{v_e}` is invariant under `2`; for `h = 1` iff `2 ∈ μ_N` (checked: idempotent at
`p = 17` and `257`, not at `97`, `113`). So the problem has a Pascal triangle modulo `2` exactly at the primes with Fermat structure (§9.14), where
the orbit is a shift under the Frobenius of the alphabet's characteristic; at `r`, where `2 ∉ μ_N`, the dilation by `2` scrambles the orbit and the
triangle modulo `2` has no self-similarity: Rule 30. In the words of §9.26: the alphabet `{0, 1}` telescopes under `×2` and the ternary alphabet
under `×3`, the domain's multiplier is `2`, and the two coincide only through `2 ∈ μ_N`.

**Reading `[D]`.** Pascal appears exactly where the problem is proved: the shells (Lucas), the arcs (`q`-Kummer), the Fermat primes (the
idempotent). The centre column, the free shell at `r`, has no triangle: its modulo-`2` shadow is the trivial `𝒩 ≡ 1` of the pairing, its
modulo-quantum shadow is `1 +` structured, and its value is B. That is the first line of the dictionary, Rule 150 against Rule 30, in the
problem's own objects.

**Status.** Three exact identifications, no lever. The prize is not proved.

### 9.28 Generalisation and parametrisation: the formulas that appear (2026-10-24) `[P]`/`[T]`/`[D]` as marked

Parameters: digit set `D` with polynomial `D(x) = Σ_{s∈D} x^s`; conductor `N`, any, folded by its divisors; window `W ⊂ Z/N` with window polynomial
`W_ξ(x) = Σ_{k∈W} ξ_k x^k`; prime `p ≡ 1 mod N`; odd-window fraction `γ = h_o/N`. Harness `o026xj`.

**F1. Designer's law `[P]`.** The knife-edge theorem (§9.2, §9.13) in parameters: the prize-type gap with odd-window fraction `γ` is unconditional iff
> `b ≥ log₂(N/2)/(4γ)`, equivalently `N ≤ 2^{4γb + 1}`.
At `γ = 1/128` this is `32 log₂(N/2)` (`480, 608, 736, 864, 992` bits for `N = 2^{16}…2^{32}`), and at `b = 255` the largest unconditional 2-power domain
is `256`. In words: bits times window fraction must exceed a quarter of the log of the domain.

**F2. Line identity for every alphabet `[P]`.** `Π_{c∈F_p^×} F_D(cξ) = D(1)^{(p−1)|Z(ξ)|} · Res(D, Φ_p)^{d − |Z(ξ)|}`, with `Res(D, Φ_p) = N(D(ζ_p))`. It is
`±1` iff `D` is Kronecker (a product of cyclotomic polynomials, Mahler measure `1`), and `|Res|^{1/(p−1)} → M(D)` otherwise: **the Mahler measure of the
alphabet is the growth rate of the direction function along lines.** The problem's alphabets `{0, 1}`, `{0, ±1}`, `{0, 1, 2}` are Kronecker with
multipliers `2, 3, 3`; the symmetric alphabet of `2m+1` digits is `[2m+1]_x x^{−m}`, multiplier `2m+1`, with digit series
`2m+1 + (m(m+1)(2m+1)/6) u² π² + …`. Checked at `p = 97`: ternary, five digits and binary give `Res = 1`; the non-Kronecker `{0, 1, 3}` gives
`Res(1 + x + x³, Φ_97) = 4 222 319 549 905 213` (`log₂ = 51.9`, against `(p−1) log₂ M = 52.9`, `M = 1.4656`), and the line products are `Res^d` exactly.

**F3. The r-adic digits are octave coefficients of powers of the window polynomial `[P]`.** Over the half orbit (pair-free sector) and even `j`,
> `P_j(ξ) = Σ_{i<d} u_i(ξ)^j ≡ d · Σ_{t≥1} [x^{tN}] W_ξ(x)^j (mod p)`,
and over the full orbit (set sector) the same with `N` for every `j`. Hence the reach of the transport is the additive order of the window in `Z/N`,
`j_min(W) = min{j : [x^{tN}] W(x)^j ≠ 0 for some t}`: `2⌈N/(2(2h−1))⌉` for the odd interval, `⌈N/h⌉` for the full interval `[1, h]`, `2^s` for the coset
`{k ≡ 1 mod 2^s}` (at `N = 64`, windows of size `8`: `6, 8, 8`). The coset windows, which have the exact ternary-preserving descent (§9.24), and the
intervals, which do not, have reaches of the same order, and both are bounded while the count sits at depth `h·p`.

**F4. Shells for every conductor `[P]`.** For any `N`, with `g = gcd(N, j)`,
> `C(N, j) = Σ_{m | g} f_m(j)`, `f_m(j) = Σ_{m | m′ | g} μ(m′/m) C(N/m′, j/m′)`, `f_m(j) ≡ 0 (mod N/m)`,
the exact-stabiliser shells under rotation, with the necklace number `(1/N) Σ_{m|g} φ(m) C(N/m, j/m)` of orbits; and the general shell law: a
`μ_m`-closed set is bad for `[1, h]` iff its quotient in `μ_{N/m}` is bad for `[1, ⌊h/m⌋]`, for every divisor `m` (checked by enumeration at `N = 12`,
`p = 97`, `m = 2, 3, 4, 6`). So the whole structure transfers to smooth conductors: the structured family is the unions of `μ_m`-cosets, the shells
are indexed by the divisor lattice, and the random model is Pascal with quotient-window weights (§9.27 for the 2-power chain).

**F5. The unproved window for every alphabet `[D]`.** For the symmetric alphabet of `2m+1` digits, in constraint bits per spin `β = hb/d`,
> `log₂(2m+1) < β < ½ log₂(m² d)`,
the lower edge the Fourier/LLT easy phase (§9.17, §9.19, generalised as a reading), the upper edge heights with Parseval `‖t‖² ≤ m² d` `[P]`; the width is
`½ log₂(m² d/(2m+1)²) → ½ log₂(d/4)`: at `d = 2^{31}` it is `13.9` bits for ternary and `14.4` for seventeen digits. The alphabet cannot close the window;
only the dimension can, at `d ≤ (2m+1)²/m²`, i.e. `d ≤ 9`.

**F6. Other fold bases `[T]`/`[D]`.** For conductor `3^n` the coset-sum sector of `μ_3` has the Eisenstein alphabet `{0} ∪ μ_6 ⊂ Z[ζ_3]`, and its direction
factor `1 + η_6(v)`, `η_6` the Gauss period of `μ_6` in `F_p`, is not a unit (line product far from `1` at `p = 97`): the two-multiplier telescoping of
§9.24–§9.26 is special to the 2-adic domain, whose sector alphabet `{0, ±1}` is rational. For the group-ring triangle (§9.27) the Frobenius of
`F_ℓ[F_p^h]` is the dilation by `ℓ`, so the triangle has a Lucas theorem modulo `ℓ` iff `ℓ ∈ μ_N`; at BLS12-381 no prime below `24` lies in `μ_{2^{32}}`
`[T]`, so there is none modulo any small prime.

**Reading.** Every formula is a theorem about the structure or about the limits, and each confirms the same picture at every parameter value: the
unconditional region is `b ≥ log₂(N/2)/(4γ)`, the structured family is the divisor lattice, the alphabet enters only through a Kronecker unit
(ternary) or a Mahler measure (otherwise), and the free shell at the field prime is untouched. The prize is not proved.

### 9.29 The missing lemma in six languages (2026-10-24) `[P]` for the equivalences, `[C]` for the lemma

**The lemma.** `N = 2d` a 2-power, `p ≡ 1 mod N`, `a ∈ F_p` of order `N`, `b = a²`, `W = {1, 3, …, 2h−1}` with `h = d/64`, and `3^d < p^h` (above the
counting threshold; at the prize `3^d p^{−h} = 2^{−2.4 d}`). For pair-free ternary `t ∈ {0, ±1}^d`, `T(x) = Σ_e t_e x^e`:
> **`𝒩 := #{t : T(a^k) ≡ 0 (mod p) for all k ∈ W} = 1`.**
The odd sector has no structured part: every nonzero pair-free ternary `T` has `T(ζ_N) ≠ 0` over `C` (degree below `d = deg Φ_N`; all `6560` norms
positive at `N = 16`), so the fold-closed family lives in the even sectors and the free shell is this count alone. B at `r` is this lemma at every level
`1024 ≤ N_v ≤ 2^{32}`. Each form below equals `𝒩` exactly (harness `o026xk`, `N = 16`, `p = 97, 113`, `W = {1}` and `{1, 3}`).

**1. Combinatorial.** No nonempty antipode-free subset `A ⊂ μ_N` (`A ∩ −A = ∅`) has `p_1(A) = p_3(A) = ⋯ = p_{2h−1}(A) = 0` in `F_p`. Equivalently
the `h × d` Vandermonde `(a^{ke})` has no ternary kernel vector; equivalently no ternary polynomial of degree `< d` has the `h` roots `a^k`, `k ∈ W`;
equivalently the BCH code of length `d` over `F_p` with zeros `b^0, …, b^{h−1}` (after `x ↦ ay`) has no ternary codeword.

**2. Power series.** `Π_{e<d}(1 − b^e z) = 1 − z^d`, and
> `Σ_{e<d} t_e a^e / (1 − b^e z) = Q_t(z)/(1 − z^d)`, `Q_t(z) = Σ_{m<d} T(a^{2m+1}) z^m`:
a sum of `d` geometric series with ratios the `d`-th roots of unity and coefficients `t_e a^e` has a periodic Maclaurin series whose period block is
the odd-frequency transform of `t`. The lemma: `z^h ∤ Q_t(z)` for `t ≠ 0`; the first `h` terms of the series never all vanish. Over `Z[ζ_N]` the same
series with `ζ, ω` in place of `a, b` has `Q_t(0) = T(ζ) ≠ 0` always: the lemma is the mod-`p` persistence of that.

**3. Trigonometric.** With `u_e(ξ) = Σ_{k∈W} ξ_k a^{ke}`,
> `Σ_{ξ ∈ F_p^h} Π_{e<d} (1 + 2cos(2π u_e(ξ)/p)) = p^h`, equivalently `Σ_ξ Π_e sin(3π u_e(ξ)/p)/sin(π u_e(ξ)/p) = p^h`
(factor `3` at `u_e = 0`): the Riesz product of the ternary alphabet along the `A`-orbit of the direction, summed over the finite torus, is exactly `p^h`.
In unit form (§9.24): `Σ_{[ξ]} Tr_{Q(ζ_p)/Q} F(ξ) = p^h − 3^d`, a sum of traces of cyclotomic units.

**4. Digits.** (i) Base `A = diag(a^k)_{k∈W}` with digit set `{0, ±𝟙}`: the expansion of `0` of length `d` is unique, `#{(t_0, t_1) : V_d t_0 = −A V_d t_1} = 1`.
(ii) Wraps: with `A_{ke}` the symmetric lifts, `Σ_e t_e A_{ke} = m_k p` for all `k ∈ W` has the single solution `t = 0`, `m = 0`: the ternary signed
addition of the lifts never produces a multiple of `p` in every window coordinate at once. (iii) The integer `Σ_ξ F(ξ)` is the single digit `1` at
position `h` in base `p`. (iv) Its `𝔓`-adic digits agree with those of `p^h` to all orders, while each summand agrees with `3^d` only to the first
octave resonance (§9.26).

**5. Integral.** Let `Ṽ_e ∈ Z^h` be the lifted columns and `G(ξ) = Π_e (1 + 2cos 2π⟨ξ, Ṽ_e⟩)` on the real torus `T^h`, with Fourier coefficients
`ĝ(n) = #{t : Σ_e t_e Ṽ_e = n}`. By Poisson summation the Riemann sum over the grid `(1/p)Z^h/Z^h` is the aliasing sum:
> `𝒩 = Σ_{m ∈ Z^h} ĝ(pm) = ∫_{T^h} G(ξ) Σ_m e(−p⟨m, ξ⟩) dξ = 1`,
the integral `ĝ(0) = ∫_{T^h} G` being the `m = 0` term, the integer relations among the lifts. Exact logarithmic companion:
> `Σ_{ξ≠0} log|F(ξ)| = d (p^{h−1} − 1) log 3`
(from the line identity, since `|Z|` is constant on lines and `Σ_{ξ≠0}|Z(ξ)| = d(p^{h−1} − 1)`), so the logarithmic mean of the direction function is
positive while the lemma fixes its arithmetic mean at exactly `1`: for a positive function this is impossible by Jensen, and the lemma is therefore
an exact statement about the signs of `F`, the parities of the first ternary digits of the window sums (§9.25), cancelling the positive excess to
the last unit.

**6. Characteristic zero, the model.** Over `Z[ζ_N]` all six statements hold with count `1` for every window and every `h ≥ 1`, by the norm; the
lemma asks that the reduction `ζ ↦ a` modulo one prime of degree one preserve them above the knife edge, where the norm no longer can.

**Status.** Six exact forms of one conjecture; the equivalences are theorems and the lemma is B. The prize is not proved.

### 9.30 The lemma through the Dirac delta: sifting, nascent deltas, the comb, the derivatives (2026-10-24) `[P]` for every identity, `[C]` for the lemma

Each construction on the Dirac-delta page (measure and sifting, Fourier representation and resolution of the identity, nascent deltas with the
Dirichlet and Fejér kernels, the Dirac comb and Poisson summation, scaling, composition, distributional derivatives, Sokhotski–Plemelj, the
Kronecker delta) gives one exact form of the lemma of §9.29. Harness `o026xl` (`N = 16`, `p = 97, 113`, `W = {1, 3}`).

**Sifting.** On the finite group `F_p^h` the delta is the Kronecker delta `δ_0`, and the count is the sifting of the ternary cube by it:
`𝒩 = Σ_t δ_0(Vt) = ⟨δ_0, V_*(counting measure of {0, ±1}^d)⟩`, the mass at the origin of the pushforward of the cube under the window map (the
occupancy of §9.25). The lemma: that mass is `1`.

**Fourier representation, resolution of the identity.** `δ(x) = ∫ e^{2πiξx} dξ` becomes `δ_0(x) = p^{−h} Σ_ξ e(⟨ξ, x⟩/p)`, the resolution of the
identity in the character basis, `δ(x − y) = Σ_n φ_n(x) φ_n^*(y)`. Inserted in the sifting sum it is the direction sum of §9.29 form 3: the
trigonometric form of the lemma is the Fourier representation of the delta applied to the window map.

**Nascent deltas: the alphabet is a Dirichlet kernel.** For the alphabet `{−m, …, m}` the direction factor is
`D_m(u) = Σ_{|s|≤m} e(su/p) = sin((2m+1)πu/p)/sin(πu/p)`, the Dirichlet kernel of order `m`, a nascent delta on `F_p` that is the exact delta
`p·δ_{u,0}` at `m = (p−1)/2`. So `𝒩_m := #{t ∈ {−m..m}^d : Vt = 0} = p^{−h} Σ_ξ Π_e D_m(u_e(ξ))`, exact for every `m`, and at `m = (p−1)/2` it is
`p^{d−h}` by linear algebra (checked: `97^6`, `113^6`). The ratio `𝒩_m / ((2m+1)^d/p^h)` at `p = 97` is `1.434, 0.795, 0.968, 0.999, 1.000, 1.000` for
`m = 1, 2, 3, 5, 10, 20` (at `113`: `1.946, 1.602, 1.030, 1.002, 1.000`): the nascent delta is within one part in a thousand of its limit's random
model from `m = 5`, and the lemma concerns the roughest member, `m = 1`, the ternary alphabet. **Fejér against Dirichlet.** The pair count
`#{(t, t′) : Vt = Vt′} = p^{−h} Σ_ξ Π_e D_1(u_e)²`, and `D_1² = 3 + 4cos + 2cos 2(·)` is the positive Fejér-type kernel with weights `(1, 2, 3, 2, 1)`
(checked: `8481` at `97`, `9217` at `113`). The page's own statement, that the Dirichlet kernel does not converge weakly as measures while the
Fejér kernel does, is the dictionary's: the second moment is a Riesz product of a positive kernel and is controlled by absolute values (the pair
law, proved), the first moment is a Riesz product of the signed Dirichlet kernel and is B. **The sign law** is the kernel's negative lobe: `D_1 < 0`
exactly on `(1/3, 2/3)`, so `sign F(ξ) = (−1)^{#\{e : u_e/p ∈ (1/3, 2/3)\}}`, the first ternary digit of §9.25.

**Dirac comb, Poisson.** `Ш = Σ_n δ(x − n)` with `(f ∗ Ш)^ = f̂ · Ш`. On `Z/N` the structured family is the combs: a `μ_{2^v}`-closed set has
`2^v`-periodic indicator, hence power sums supported on the multiples of `N/2^v`, a comb in frequency that vanishes on the window as soon as the
spacing exceeds `h` (checked: every antipodal set has all odd power sums zero). The shell law is Poisson summation on `Z/N`, and the integral form
of §9.29 is Poisson summation on `R^h/Z^h` with the comb `Σ_m e(−p⟨m, ξ⟩)`: `𝒩 = Σ_m ĝ(pm)`.

**Scaling and composition.** `δ(αx) = δ(x)/|α|` degenerates on a finite field to `δ_0(αx) = δ_0(x)`: the finite delta is scale-invariant, which is
why the dilation by `3` and the diagonal `A = diag(a^k)` act on the direction sum without a Jacobian (the cocycle of §9.24, the Riesz
factorisation of §9.25). The composition rule `δ(g(x)) = Σ_i δ(x − x_i)/|g′(x_i)|` with `g = V` on the real cube gives `∫_{[−1,1]^d} δ(Vt) dt` = the
`(d−h)`-volume of the kernel section over `√det(VVᵀ)`, the continuous shadow of `ĝ(0)`, the `m = 0` term: integer relations among the lifts.

**Derivatives, multipoles, Sokhotski–Plemelj.** `⟨f, δ^{(n)}⟩ = (−1)^n f^{(n)}(0)`. With `Q_t(z) = Σ_{m<d} T(a^{2m+1}) z^m` the window conditions are
`⟨Q_t, δ^{(j)}⟩ = 0` for `j < h` (`Q_t^{(j)}(0) = j!\,[z^j]Q_t`, `j!` invertible mod `p`): the first `h` distributional derivatives of the delta at the origin of
the geometric-series transform. Equivalently the signed delta-comb `μ_t = Σ_e c_e δ_{w_e}` on the `d`-th roots of unity, `c_e = t_e a^e`,
`w_e = b^e`, has vanishing moments `∫ w^j dμ_t = 0` for `j < h`: a ternary charge distribution on the roots of unity whose monopole, dipole, …,
`(h−1)`-pole moments all vanish (the page's doublet `δ′` is the dipole). Its Cauchy transform is `Q_t/(1 − z^d)`, and Sokhotski–Plemelj,
`1/(x ∓ i0) = p.v. 1/x ± iπδ`, recovers the comb from the boundary values of the transform in characteristic zero, where the charges cannot
hide (§9.29 form 6); the lemma says they cannot hide modulo one prime either.

**Reading.** The delta picks out exactly one number, the mass at the origin of the pushforward of the ternary cube, and every construction on the
page is a way of writing it. Two of them explain the difficulty: the alphabet is the roughest nascent delta, and it is the signed one. The prize is
not proved.

### 9.31 A proof in the language of Dirac measures and Kronecker deltas: what it proves, and the twist it reduces the lemma to (2026-10-24) `[P]` for Propositions 1–5 and the reduction, `[C]` for the lemma

**Objects.** `G = F_p^h`; the Dirac measure `δ_x(A) = 1_A(x)`, a point mass; the Kronecker delta `δ_{x,y}` on `G` with its sifting rule `Σ_x a_x δ_{x,y} = a_y`
and its finite limit form `δ_{x,0} = p^{−h} Σ_{ξ∈G} e(⟨ξ, x⟩/p)`; the cube measure `μ = 3^{−d} Σ_t δ_t` on `{0, ±1}^d`; the window map `V: t ↦ Σ_e t_e v_e`,
`v_e = A^e 𝟙`, `A = diag(a^k)_{k∈W}`; the pushforward `ν_N = V_*μ = 3^{−d} Σ_t δ_{Vt}`, a discrete measure, which is also the Bernoulli convolution
`ν_N = ∗_{e<d} (δ_0 + δ_{v_e} + δ_{−v_e})/3`, since `δ_x ∗ δ_y = δ_{x+y}`. The lemma of §9.29 reads: **the atom of `ν_N` at `0` is the image of the single
atom `δ_0` of `μ`, `ν_N({0}) = 3^{−d}`.** The measure `ν_N` is carried by at most `3^d` points of a group of size `p^h ≫ 3^d`: it is singular with respect
to the uniform measure, so the statement is about one atom of a singular measure, not a local limit theorem. Harness `o026xm`.

**Proposition 1 (sifting).** `𝒩 = 3^d ν_N({0}) = Σ_t δ_{Vt,0} = p^{−h} Σ_ξ Σ_t e(⟨ξ, Vt⟩/p) = p^{−h} Σ_ξ Π_e (1 + 2cos(2π⟨ξ, v_e⟩/p))`.
*Proof.* Sifting with the Kronecker delta and its limit form; the inner sum factorises over the coordinates of the cube. ∎ (Checked as full
measures and transforms at `N = 16`.)

**Proposition 2 (the fold is a convolution of Dirac measures).** `ν_N = ν_d ∗ (A_*ν_d)`, with `A_*δ_x = δ_{Ax}`. Hence
> `𝒩 = 3^d Σ_{s∈G} ν_d({s}) · ν_d({−A^{−1}s}) = Σ_{s_0, s_1 ∈ S_d} δ_{s_0 + A s_1, 0}` (with multiplicities),
and **Lemma(N) ⟺ Lemma(d) together with Twist(d): `S_d ∩ (−A S_d) = {0}`**, `S_d = supp ν_d` the level-`d` image set.
*Proof.* `t = (t_0, t_1)` by parity of the exponent, `Vt = V_d t_0 + A V_d t_1`, and `δ_{Vt} = δ_{V_d t_0} ∗ δ_{A V_d t_1}`. ∎ (Checked pointwise as
measures, and the twist count equals `𝒩` at `p = 17` (385), `97`, `113`.)

**Proposition 3 (combs: the structured family and the shell law).** The Kronecker comb `Δ_m = Σ_k δ[n − km]` on `Z/N` is the indicator of `μ_m ⊂ μ_N`,
and its `F_p`-valued transform is a comb: `Σ_{x∈μ_m} x^k = m · Δ_{N/m}[k]` (the finite form of the Dirac comb being its own transform; checked
`m = 2, 4, 8`). A `μ_m`-closed set is a convolution with `Δ_m`, so its power sums are supported on the multiples of `m`, and on `[1, h]` its
conditions are those of its quotient on `[1, ⌊h/m⌋]`. ∎ The structured family is the comb family (§9.27, §9.30).

**Proposition 4 (the knife edge as a point mass on a lattice).** Let `𝔞_W ⊂ Z[ζ_N]` be the window ideal, `N(𝔞_W) = p^h`, and `B_s` the Parseval
sphere `Σ_j |σ_j(α)|² = d s`, which contains `T(ζ)` for every pair-free ternary `t` of weight `s`. If `p^h > d^{d/2}`, i.e. `b > 32 log₂(N/2)` at the prize
ratio, then `Σ_{α∈𝔞_W} δ_α` restricted to `⋃_{s≤d} B_s` is `δ_0`, hence `𝒩 = 1`.
*Proof.* AM–GM on the `d` embeddings: `|N(α)| ≤ s^{d/2} ≤ d^{d/2} < p^h ≤ |N(α)|` for `α ≠ 0` in `𝔞_W`. ∎ (At the horizon: `p > 2401` gives `𝒩 = 1`
for `W = {1}`; checked at `2417, 2593, 2657`. The full-section bit of §9.2 handles equality.)

**Proposition 5 (dissociation).** The lemma says the `d` columns `v_e` form a dissociated set: `Σ_{T≠T′⊂[d]} δ_{Σ_T v, Σ_{T′} v} = 0`, all `2^d` subset
sums distinct (two equal subset sums give the ternary zero-sum `1_T − 1_{T′}`, and conversely `t = 1_{supp t⁺} − 1_{supp t⁻}`). Pigeonhole gives
`2^d ≤ p^h`, `d ≤ h log₂ p`, and at the prize ratio `h log₂ p / d = b/64 = 3.98`: a geometric progression is asked to be dissociated at a quarter of the
pigeonhole length, at every level. (Checked: dissociated iff `𝒩 = 1` at the horizon.) For the smallest conceivable accident, weight `s = h + 1`, the
kernel of `V` on the support is spanned by the generalized Kronecker delta, the vector of signed maximal minors `t_i = (−1)^i det V_{(i)}`
(Cauchy–Binet), so the accident is ternary iff the Lagrange weights `1/Π_{j≠i}(x_i − x_j)` of the support have one absolute value in `F_p`.

**The technique, and where it stops.** Propositions 1–5 are the lemma's exact calculus in this language, and they prove it in the comb family
(Prop. 3), above the knife edge (Prop. 4) and in characteristic zero. The induction they suggest is Proposition 2: **Lemma(N) ⟸ Lemma(d) ∧ Twist(d)**,
descend to the horizon where everything is checked, and climb back. The descent is exact at every level. But Twist(d) is an equality of Dirac
measures, `⟨ν_d, R A_* ν_d⟩ = 3^{−d}` with `R` the reflection, and by Plancherel it is `p^{−h} Σ_ξ ν̂_d(ξ) ν̂_d(Aᵀξ)`, the level-`N` direction sum: the
convolution identity conserves the problem exactly, as the norm conserves the budget. What would decide it is a decorrelation inequality for the
diagonal map `A` on the observable `1_{S_d}`, whose transform is the Riesz product itself. The language is the right one for the objects (atoms,
pushforwards, combs, sifting) and it expresses the missing step as one sentence, `S_d ∩ (−A S_d) = {0}`; it does not supply the inequality.

**Status.** Five propositions proved, one reduction proved, the lemma open and stated as the twist. The prize is not proved.

### 9.32 The lemma in ternary (2026-10-24) `[P]` for every identity, `[C]` for the lemma

A pair-free ternary vector is a balanced-ternary integer: `t ↔ n(t) = Σ_{e<d} t_e 3^e`, a bijection of `{0, ±1}^d` onto `|n| ≤ (3^d − 1)/2`. In this
coordinate the whole problem is about `d`-digit balanced-ternary integers, their digit strings re-read in other bases, and the ternary expansions
of fractions. Harness `o026xn`.

**Transliteration.** The window sum is the digit string of `n` re-read in base `a^k`: `T_t(a^k) = φ_k(n) := Σ_e dig_e(n) a^{ke} mod p`. The lemma:
> no nonzero `|n| ≤ (3^d − 1)/2` reads as `0` modulo `p` in every one of the `h` bases `a^k`, `k ∈ W`.
When `3` is itself a window base, `a^k ≡ 3`, the reading is the identity, `φ_k(n) = n`, and the one-condition count is exactly the number of
multiples of `p` among the `d`-digit balanced-ternary integers, `2⌊(3^d − 1)/(2p)⌋ + 1`: `385` at `p = 17`, `33` at `p = 193`, the exact instance of §9.24
explained in one line. For the conjugate windows `{jk}` the count is the same by Galois symmetry: the number of `d`-digit balanced-ternary integers
divisible by `p` equals the number whose digit string, spread to base `3^j`, is divisible by `p`, for every odd `j` (checked at `17`, `193`). At `r` no
power of `a` is `3` (§9.24), and every window base is a 255-bit number: the `h` readings are `h` independent-looking "random-base" transliterations.

**Gelfond form.** For weights `w_e ∈ F_p` the weighted digit sum `s_w(n) = Σ_e dig_e(n) w_e` over the complete range `|n| ≤ (3^d − 1)/2` has the
exact exponential sum
> `Σ_n e(ξ s_w(n)/p) = Π_{e<d} (1 + 2cos(2π ξ w_e/p))`,
the direction function (Gelfond's identity for complete digit ranges). B says the `h` weighted digit sums `s_{w^{(k)}}`, `w^{(k)}_e = a^{ke}`, vanish
simultaneously only at `n = 0`. Gelfond's theorem (equal weights, modulus coprime to `2`) is the Rule 150 / Pascal case, equidistribution by the
uniform bound on every factor; the lemma has `3^d ≪ p^h`, the sparse side, and the information ratio is
> `κ = (h/d) log_3 p = 2.513` constraint trits per trit at the prize ratio, at every level
(the `κ` of §9.15: the `h` conditions cost `2.513` ternary digits per digit position, and `κ = 1` is the pigeonhole threshold).

**The fractions.** `u/p` has a purely periodic ternary expansion of period `ord_p(3)`; the Dirichlet factor `D_1(2πx) = 1 + 2cos 2πx` is negative iff the
first ternary digit of `x` is `1`; and the `×3` on directions is the ternary shift. Hence
> `sign F(3^i ξ) = (−1)^{#\{e : the (i+1)-th ternary digit of u_e(ξ)/p equals 1\}}`,
and the orbit identity `Π_i F(3^i ξ) = 3^{o|Z|} > 0` (§9.24) becomes an arithmetic theorem: **for every prime `p ≠ 3` and every `u ≠ 0` the number of
digits equal to `1` in one period of the ternary expansion of `u/p` is even** (direct proof: `Π_{i<o} D_1(2π 3^i u/p) = sin(3^o πu/p)/sin(πu/p) =
(−1)^{(3^o−1)u/p} = +1`, since `(3^o − 1)/p` is even; checked at `p = 5, 7, 11, 13, 97, 113` for all `u`), and for the `d` fractions `u_e(ξ)/p` the total number
of `1`-digits over one period each is even for every direction `ξ`. The sizes `|D_1| = |sin 3πx / sin πx|` telescope under the shift. So the direction
function is read off the `d × ord_p(3)` matrix of ternary digits of the fractions `u_e(ξ)/p`: the first column gives the sign, the shift moves along
the `⟨3⟩`-orbit, and the column parities multiply to `+1`.

**The fold in base 9.** `n = n_0 + 3 n_1` with `n_0, n_1` the even- and odd-position digit strings read in base `9` (sparse base-9 integers with digits
`{0, ±1}`); the Pell pair `(T_0, T_1)` of §9.24 is `(n_0, n_1)`, and the tower of levels is the binary indexing of the ternary digit positions: a `d`-digit
ternary string whose positions carry `log₂ d` binary digits, folded one binary digit at a time, read in `h` bases modulo one prime.

**Reading.** In ternary the lemma is a digit-transliteration statement: a nonzero balanced-ternary integer of `d` digits cannot be divisible by `p`
in all `h` re-readings; it is trivially true when one re-reading is the identity (`3 ∈ μ_N`), it is Gelfond's theorem when the readings are
structured, and at `r` the `h` bases are generic. The prize is not proved.

### 9.33 The lemma as an NP statement: the general problem is NP-complete, the instance is a constant-gap lattice problem below the certificate threshold (2026-10-24) `[P]` for the theorems, `[D]` for the reading

**Definition.** TERNARY-KERNEL: given a prime `p` and an `h × d` matrix `M` over `F_p`, decide whether some nonzero `t ∈ {0, ±1}^d` has `Mt ≡ 0`. The
accident problem is the instance `M = (a^{ke})_{k∈W, e<d}`; the lemma of §9.29 is its negative answer. Harness `o026xp`.

**Theorem 1 (NP-completeness of the general problem).** TERNARY-KERNEL is in NP and is NP-complete already for `h = 1`.
*Proof.* Membership: the certificate is `t`, verified with `hd` multiplications modulo `p`. Hardness: reduce EQUAL SUBSET SUM (given positive integers
`w_1, …, w_d`, are there two disjoint nonempty subsets with equal sums? NP-complete, Woeginger–Yu 1992). Take `p` the first prime above `2Σw_i`
(polynomially many bits by Bertrand) and `M = (w_1 … w_d)`. A ternary `t ≠ 0` with `Σ t_e w_e ≡ 0 (mod p)` has `|Σ t_e w_e| ≤ Σ w_i < p/2`, so the relation
holds over `Z`, and `(supp t⁺, supp t⁻)` are disjoint subsets with equal sums, both nonempty because the weights are positive and `t ≠ 0`; conversely two
such subsets give `t = 1_{S} − 1_{S′}`. ∎ (Checked on 300 random instances by brute force on both sides.) The reduction uses `p` exponential in `d`; for
`p` polynomial and `h = 1` the problem is in P by dynamic programming over residues, and in general the pseudo-polynomial algorithm costs `d·p^h`.

**Theorem 2 (the instance as a lattice problem, and the certificate threshold).** The accident problem at `(p, N, W)` is the question whether the
window ideal lattice `𝔞_W ⊂ Z^d`, of determinant `p^h`, contains a nonzero vector of the ternary shape, hence of length `≤ √d`, while its Gaussian
heuristic is `GH = √(d/2πe)·p^{h/d}`; at the prize ratio `GH/√d = p^{1/64}/√(2πe) = 3.82` at every level (§9.10). The lemma is therefore the negative
instance of a shortest-vector problem with constant gap `3.82`. Known results: GapSVP with gap `c√d` has coNP certificates (Aharonov–Regev 2005) and
gap `√(d/log d)` is in coAM (Goldreich–Goldwasser 1998), while GapSVP with any constant gap is NP-hard under randomised reductions (Khot 2005; Haviv–
Regev 2007 for `2^{(log d)^{1−ε}}`). The threshold `√d` is `22.6` at the first open level and `2^{15.5}` at the prize conductor, against `3.82`. So **a proof
method that certifies the absence of ternary vectors in every lattice of this shape would put a constant-gap NP-hard problem in coNP (randomised)**:
any proof of the lemma must use the Vandermonde structure, the complexity-theoretic form of the progression-free no-go of §9.25.

**Proposition 3 (parameters and the family).** At the prize ratio the pseudo-polynomial cost `d·p^h = d·2^{3.98 d}` exceeds exhaustion `3^d = 2^{1.585 d}`;
the instance is described by `< 300` bits (`p, a, N, h`) while its matrix has `hd log₂ p` bits (`2^{20}` at conductor 1024, `2^{64}` at `2^{32}`): the
family `L = {(p, a, N, h) : an accident exists}` is a succinct NP language, not sparse (about `2^n` inputs of length `n`), so Mahaney's theorem says nothing
and its NP-hardness is open. On the positive side the peer's §9.23 shows the search problem is easy at low levels: a planted accident at conductor 512 is
found in `2^{30}` operations by lattice reduction, so the NP side of the question is cheap there and the coNP side is the prize.

**Reading `[D]`.** Complexity theory places the lemma exactly where the dictionary placed it. The general problem is NP-complete, so no structure-blind
argument can prove nonexistence in general; the instance has constant gap, below every known certificate threshold by a factor that grows with the
level; and the one feature that could carry a short proof is the geometric progression, which complexity theory does not see and no theorem uses. The
cryptographic reading needs the two usual caveats: NP-completeness is worst-case and says nothing about the structured family's average case, and B
is a truth statement, not a hardness statement, so the deployed protocol is not "based on an NP-complete problem" in the sense of Wolfram's remark
about Rule 30 inversion; it is based on the conjectured answer to one instance of one.

**Status.** Two theorems and a proposition about the problem's complexity; the lemma itself unchanged. The prize is not proved.

### 9.34 Inspiration from quantum algorithms: the lemma is an amplitude, Fourier sampling sees only the Fejér side, and the quantum number-theory toolkit computes the class-group shadow without reaching the gap (2026-10-24) `[P]` for the identities, `[D]` for the readings

**The state `[P]`.** Put the pushforward measure of §9.31 into a register: `|ψ⟩ = 3^{−d/2} Σ_t |Vt mod p⟩` on `F_p^h`, the Bernoulli-convolution state of
the orbit. Then, exactly (harness `o026xq`, `N = 16`, `p = 97, 113`, `W = {1, 3}`):
> `⟨ψ|ψ⟩ = (pair count)/3^d`, `⟨0|ψ⟩ = 𝒩/3^{d/2}`, `QFT|ψ⟩ = p^{−h/2} 3^{−d/2} Σ_ξ F(ξ)|ξ⟩`, `Pr[ξ] = F(ξ)²/(p^h · pairs)`.
The lemma says the amplitude at `|0⟩` is exactly `3^{−d/2}`. Fourier sampling of the state returns directions with probability proportional to
`F(ξ)²`, the positive Fejér kernel of §9.30, the second moment, the proved side; it never sees the signed sum `Σ_ξ F(ξ)`, which is an amplitude.
Reading that amplitude is amplitude estimation to precision `3^{−d/2}`, i.e. quantum counting with `Θ(ε^{−1}√(M/k))` queries at `k = 1`: `3^{d/2} = 2^{0.79 d}`,
`2^{406}` at the first open level. Quantum mechanics separates the problem exactly where the dictionary does: probabilities are the Fejér side,
observable; the lemma is interference, an amplitude of size `3^{−d/2}`.

**Hidden subgroups `[P]`+`[D]`.** The page's abelian hidden-subgroup problem is solved by Fourier sampling; the structured family is exactly the
family of indicators periodic under a subgroup of `Z/N`, so it is what Fourier sampling finds (Simon, Shor). A free accident is periodic under no
subgroup (checked: the `64` accidents at `p = 97`, `W = {1}` have trivial stabiliser). The page's dihedral case, "no efficient algorithm is known,
which would solve certain lattice problems", is our regime: an accident is a short vector in an ideal lattice (§9.10, §9.33), and the dihedral coset
problem is where lattice problems sit on the quantum side (Regev's reduction of unique-SVP, Kuperberg's subexponential sieve). The free shell is,
quantumly as classically, outside the structure that Fourier methods detect.

**The quantum number-theory toolkit `[D]` with citations.** The page lists Pell's equation and testing principality of an ideal among the abelian
hidden-subgroup problems; the algorithms are Hallgren's (unit group and principal ideal problem of real quadratic fields), extended to unit groups
of arbitrary number fields (Eisenträger–Hallgren–Kitaev–Song 2014) and to class groups and the principal ideal problem in arbitrary degree
(Biasse–Song 2016). So the class-group shadow of §9.11–§9.12, "groups no one can compute" at degree `512` and above, is computable in quantum
polynomial time at every level: the class of `𝔭` in `Cl(Q(ζ_{2^s}))` for `s ≤ 32`, and the principality of `𝔞_W` (lane item 15 and its analogues). It
settles the knife edge at every prime; above the knife edge principality constrains nothing (§9.12). The quantum algorithms for short vectors in
ideal lattices use precisely the campaign's objects, the Stickelberger ideal and the log-unit lattice of the cyclotomic units in `Z[ζ_{2^n}]`
(Cramer–Ducas–Peikert–Regev 2016 for short generators, Cramer–Ducas–Wesolowski 2017 for ideal-SVP), and they reach approximation factor
`2^{Õ(√d)}`: against the constant gap `3.82` this is `√d = 23` at `d = 512` and `46 341` at the prize conductor in the exponent, exponentially short. The
Pell pair `(T_0, T_1)` of §9.24 is a Pell-type object the quantum toolkit would handle if it were a unit-group question; it is a ternary-coefficient
question, which it is not. On the search side the gain is the sieving exponent, `2^{0.292β}` to `2^{0.265β}` (§9.23); certification, the prize, is
addressed by no quantum algorithm (GapSVP certificates, classical or quantum, start at gap of order `√d`, §9.33).

**Estimation of sums `[D]`.** The page's Gauss-sum estimation (van Dam–Seroussi) estimates exponential sums "to polynomial precision in polynomial
time"; the direction function is a product of cyclotomic units (§9.24), not a Gauss sum, and the precision the lemma needs is `3^{−d/2}` relative,
exponentially small, as for the BQP-complete additive approximations of partition functions (Jones polynomial, Ising): the Lee–Yang ensemble of
§9.14 is in that class, at the wrong precision. Fourier fishing finds the directions with large `|F(ξ)|`, the tilted ones, efficiently; the lemma is
the signed sum over all of them. Adiabatic and QAOA approaches optimise the number-partitioning energy of §9.15, whose landscape is the random
energy model, where the quantum version has a first-order transition and exponential time (Jörg–Krzakala–Kurchan–Maggs 2008).

**Reading.** The quantum view adds one exact sentence and one map. The sentence: the lemma is an amplitude, and every efficiently observable
quantity is a probability, i.e. a second moment, i.e. the proved side. The map: the structured family is the abelian hidden-subgroup problem, the
free shell is the dihedral and lattice regime, and the quantum number-theory algorithms compute the class group and unit group of the problem's
own rings, which decides the knife edge and nothing above it. The prize is not proved.

### 9.35 Inspiration from ergodic theory: the shells are the ergodic decomposition, the lemma is one step rather than a limit, and the open case is the entropy-deficient one (2026-10-24) `[P]` for the identities, `[D]` for the readings

**Time average, space average, and which average we have `[P]`+`[D]`.** The page's theorem: for an ergodic measure-preserving `T`, the time average
`f̂(x) = lim (1/n) Σ f(T^k x)` equals the space average `∫ f dμ` for almost every `x`. The campaign has exactly this statement three times and no more.
The count law (§2 item 2) is the space average over challenges. The prime average (§9.9) is Birkhoff for the family of primes: it holds for almost
every prime and says nothing about one, as the page's "almost everywhere" says nothing about a chosen `x`. The orbit identities of §9.24 are the
multiplicative time averages along `⟨3⟩`-orbits, exactly zero in the log. The lemma is the value at one point, the prime `r`, of a quantity whose
average is known.

**Ergodic decomposition is the shell law `[P]`.** The rotation group `Z/N` acts on the `j`-subsets of `μ_N`; the ergodic components of the uniform
measure are the orbits, and grouping them by stabiliser gives the shells `f_v(j)` of §9.27: Burnside's count of orbits `(1/N) Σ_g fix(g)` equals
`Σ_v f_v(j)·2^v/N` for every `j` (checked at `N = 16`). On each component the time average of the bad-set indicator is its space average over the
shell, and the quotient law transports it one level down: the shell law is the ergodic decomposition of the count. Harness `o026xt`.

**The page's torus criterion, and why the finite system is not a dynamical system in time `[P]`.** A toral automorphism is ergodic iff no eigenvalue
is a root of unity. Our map `A = diag(a^k)` on `F_p^h` has every eigenvalue a root of unity, of order `N`: it is periodic, maximally non-ergodic, and
there is no `n → ∞`. Sharper: the level-`d` image set `S` is invariant under `A²` (multiplication by `b^k` shifts the level-`d` exponent, with the sign
wrap at the end), so the correlation `|S ∩ A^i S|` alternates between `|S|` for even `i` and the count `𝒩` for odd `i` (`81, 1, 81, 1, …` at `p = 97`,
`W = {1, 3}`). Mixing, recurrence and sojourn times are vacuous: **the lemma is the single odd step of a period-two structure**, the twist of
§9.31, and the only "time" in the problem is the level of the tower. Ergodic theory's limits are not available at fixed `p`; they appear only along
`p → ∞` or `N → ∞`, which is the prime average and the characteristic-zero limit.

**Where single orbits are theorems, and why not here `[D]`.** The page's examples where every point behaves are the uniquely ergodic ones, the
irrational rotation and Furstenberg's horocycle flow, and Ratner's unipotent flows: polynomial divergence. Multiplication maps are hyperbolic,
and for diagonalizable actions the page records the state of the art: Furstenberg's and Margulis's conjectures, with Lindenstrauss's partial result
**assuming positive entropy**. The finite analogue of entropy is exact here: the pushforward `ν_N` has Shannon entropy at most `d log 3` while the
ambient group has `log p^h = κ · d log 3`, `κ = (h/d) log_3 p`; the easy phase `κ < 1` is full entropy (`H/log p^h = 1` at `p = 17`, `W = {1}`, and
the measure is uniform), the hard phase `κ > 1` is entropy-deficient, ratio `1/κ = 0.398` at the prize (`0.978` and `0.970` of `log 3^d` at the horizon
primes `97`, `113`, where `κ = 1.04, 1.08`). The open case of measure rigidity is the zero-entropy case; the open phase here is the entropy-deficient
one. The problem has the two commuting multipliers that rigidity needs, `×2` on the exponent index (the fold) and `×3` on the argument (the alphabet),
but they act on the two coordinates of the Riesz product, index and argument, a skew structure and not Furstenberg's two actions on one circle; and
the effective equidistribution results for `×a, ×b` orbits of `1/p` (Bourgain–Lindenstrauss–Michel–Venkatesh) reach logarithmic savings, the
Bourgain wall of §9.13. So the architecture that proves individual equidistribution for diagonal actions, extra symmetry plus positive entropy plus
rigidity, is the right shape and is unavailable twice over: ineffective, and in the wrong entropy regime.

**Reading.** Ergodic theory gives the campaign its cleanest self-description: the known theorems are averages, the lemma is a value at a point, the
ergodic decomposition is the shell law, and the finite system has no time, only levels. The one inspiration with teeth is negative and precise: the
hard phase is the entropy-deficient phase, which is where rigidity is open in the continuous theory as well. The prize is not proved.

### 9.36 Correction to §9.13 and §9.23: the proximity-gap reading is conditional on the general-line reduction (2026-10-24) `[X]`

§9.13's theorem is a statement about the line-free count `𝒩(p; N, j, h)`, and it stands. `[X]` Its sentence "a `2^{32}`-adic domain over a 992-bit scalar field
has the prize-ratio proximity gap as a theorem", and §9.23's reading of the proved levels as protocol soundness, pass from counts to the MCA error through the
tube reduction (corpus `M.mca_bounded_by_gapped_set_count`), which is derived for the model line `f₁ = x^j` only (`notes/STEP_char0_rigidity_proved_20260812.md`
§1 fence: for a general line a cofactor appears). For general lines the step is (G0′), a rich-line statement for the arrangement of subspaces
`top(z_A·F[x]_{<n−m})`, open (`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §7). So those sentences read "conditional on (G0′)". The prize is not proved.

### 9.37 The structured part (Conjecture A) through the fold: the closed-class descent is Littlewood's 2-quotient, and every isolated zero at the horizon contains an antipodal pair (2026-10-24) `[P]`/`[T]`/`[C]` as marked

**What "the structured part" is, by the campaign's own records.** Conjecture A (strategy note §1, round note §179, §202) has four pieces: (A1) the
classification of the positive-dimensional torsion cosets of the secant-incidence varieties `V_ℓ ⊂ G_m^t` (ties necessary `[P]`; antipodal and
coset-union criteria `[P]`; `(M2′)`, barycentric charges, `[C]`); (A2) the sizes of the structured families, the attack exponent `c*(ρ)` `[P]`; (A3) the
sporadic clause, now in descent form `[C]` (§202(e)): every isolated torsion point reaches, within `log₂N` steps of the Galois engine
`σ_{1+N/2^j}`, a closed class or a dihedral graph; (A4) the recursion that carries a closed class one level down `[P]` on the data. The user's
"sporadics come from the rung below" is (A3). Note the two window families: the quadric windows `D_{j,j′}` have a sporadic class already at `N = 16`
(§82.3, `t = 7`, window `(6, 6)`), while the linear window `e_{t/2}` has `S(16) = 0` and `2^{0.36N}` sporadics above. Harness `o026xv`.

**What this session's frameworks prove of it `[P]`.** (i) *The closed-class descent is Littlewood's 2-quotient.* For an antipodally closed set
`e_k(x, −x) = (−1)^{k/2} e_{k/2}(x²)` for even `k` and `0` for odd `k`, so on a closed class the quadric `D_{j,j′}` vanishes identically for `j + j′` odd
and equals `± e_{⌈j/2⌉}(y) e_{⌊j′/2⌋+…}(y)`, a product of two linear windows one level down, for `j + j′` even: the shell law of §9.27 and the comb of
§9.30 in the quadric setting, which is (b) and (c) of §202 for every shape at once. (ii) *The fold of a locator is a Pell norm for every set:*
`E_T(z)E_T(−z) = E_{T²}(−z²)`, hence
> `e_m(T²) = (−1)^m Σ_{a+b=2m} (−1)^a e_a(T) e_b(T)`:
the elementary symmetric functions of the fold are explicit quadrics in the `e`-vector of `T`, the same space in which the window quadrics live
(checked on `200` random sets). The descent of a quadric window is therefore a statement inside one space of quadrics in `e_1, …, e_t`. (iii) *The
counts* (A2) are Burnside over the symmetry groups, §9.27 and §9.35.

**What the data say about (A3) `[T]`.** With "isolated" meaning that no torsion direction `v ∈ {0, ±1}^t` other than the global rotation keeps
`D_{j,j′}` identically zero (a family containing the antipodal, coset-union and mirror cosets of §179; weights `±2` on supports `≤ 4` add nothing at
`N = 16`), and every isolated zero re-verified exactly in `Z[ζ_N]`: at `N = 16`, all `t ≤ 8`, all windows, there are `584` isolated incidences in `30`
dihedral orbits, the §82.3 class among them, and **every isolated set contains an antipodal pair**; at `N = 32`, all `t ≤ 6` and `1500` sampled sets at
`t = 7`, `172` isolated incidences on `90` sets, **every one containing an antipodal pair**. The pair-free sector has no sporadic zero in this range.
Every isolated set reaches a closed residue class modulo `2^j` for some `j < log₂N` (at `32`: `21, 5, 32, 32` sets at `j = 1, 2, 3, 4`), the pair itself
being the last step, and a closed parity class at the first step for `21` of `90`.

**The sharpened conjecture `[C]`.** *Conjecture A_spor (pair-free form):* no pair-free subset of `μ_N` is an isolated torsion point of a two-column
variety `V_ℓ`. Equivalently, every sporadic zero contains a `μ_2`-coset, a fibre of the fold, which is the precise content of "sporadics come from
the rung below": an isolated point is never new at its level; it carries a doubled point of the level below, and the descent of (ii) applies to it.
At the horizon there is no pair-free sporadic, and the §82.3 class is `{0, 1, 2, 5, 7, 8, 10}` with its pair `{0, 8}`.

**What the frameworks cannot do.** They cannot prove (A1)'s `(M2′)` or the pair-free form of (A3): both are statements about torsion points of a
variety off the antipodal hyperplanes, a Manin–Mumford problem uniform in `t`, for which the engines are the torus engine (initial forms, §179)
and the Galois engine, not the per-prime frameworks of §9.16–§9.35. What the session adds is the exact algebra of the descent step, (i) and (ii),
and the reduction of the sporadic clause to the pair-free sector. Nothing here touches B. The prize is not proved.

### 9.38 The sporadics of Rule 30 are the transients of the diagonals (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**The identification `[D]`, with its three properties `[P]`+`[T]`.** In the dictionary of §9.16 the structured family is the eventual periodicity of the
left diagonals, the free statement is the centre column, and the sporadics of §9.37, isolated zeros that are not new at their level but carry a
doubled point of the level below, are the **transients**: the finite initial segment of each diagonal before its period sets in, `t < pre(k)`. They
have exactly the three properties the sporadics have. Harness `o026xy` (`K = 512` diagonals, `2^{18}` steps).
1. *Inherited from the rung below.* Once the two drivers `d_{k−1}, d_{k−2}` are periodic, an integrator diagonal is periodic at once and a reset diagonal
   is periodic from its first reset, at most one driver period later, so
   > `pre(k) ≤ max(pre(k−1), pre(k−2)) + max(P_{k−1}, P_{k−2}) + 1`,
   checked for every `k < 512` (increments over the drivers' maximum from `−6` to `8`, mean `0.76`; `pre(k) ≈ 1.26 k`). A transient is never new: it is the
   longer of its drivers' transients plus a bounded piece, and the transients accumulate linearly down the tower of diagonals, as the sporadic zeros
   accumulate up the tower of levels.
2. *None at the horizon.* `pre(0) = 0`: the edge diagonal is periodic from the start; the first transients are `0, 1, 2, 2, 2, 2, 2, 0`.
3. *Made of antipodal copies.* A transient cell written by a reset carries the negation of the diagonal two below, `d_k(t) = ¬d_{k−2}(t−1)`: a sign-flipped
   copy of a cell two rungs down, the pair `{x, −x}` of §9.37 (all `49 683` reset cells verified; `30 %` of transient cells are resets, the rest
   integrator cells).

**The one place the dictionary turns `[P]`+`[T]`.** The centre column is `c(t) = d_t(t)`, and `pre(t) > t` for every `64 ≤ t < 512`: **every centre cell is a
transient cell.** In the left half of the pattern the transient strip is the fraction `1 − 1/1.26 = 0.21` of the cells, the band between the ordered
front and the centre. So in Rule 30 the sporadics *are* the disordered region: the whole chaotic part of the pattern is the union of finite transients
of provably periodic diagonals, and Problems 1–3 ask about the statistics of the transients along the line `k = t`. In our problem the sporadics are
exact characteristic-zero objects, countable in principle (`2^{0.36N}`, §9.37) and inherited, and B is a separate layer on top, the reduction modulo
one prime. Rule 30 has no prime, so its sporadic layer and its random layer coincide: the transients are where its randomness lives. This is the
precise sense in which Rule 30 is the simpler problem: it has two layers, structure and transients, where we have three, structure, sporadics and
the prime.

**Reading.** The sporadics are the part of a structured system that is finite, inherited and non-recurrent. In Rule 30 that part grows linearly with
the diagonal and fills the centre; in the proximity problem it grows exponentially with the level, stays a vanishing fraction of the structured
family, and carries no accident at any prime by itself. The prize is not proved.

### 9.39 Rule 60: the automaton of the ramified place (2026-10-24) `[P]`/`[T]`/`[D]` as marked

**What Rule 60 is `[P]`.** `a_x(t+1) = a_{x−1}(t) ⊕ a_x(t)`: on rows written as polynomials over `F_2` the step is multiplication by `1 + z`. The
single-seed pattern is `a_x(t) = C(t, x) mod 2 = [x ⊆ t]`, Pascal's triangle modulo `2` itself. Column `x` has generating function `z^x/(1+z)^{x+1}`:
depth exactly `x + 1`, period `2^{⌈log₂(x+1)⌉}`, periodic from `t = 0` with no transient, density of ones `2^{−popcount(x)}`. Each column is a pure
integrator of the previous one: the integrator chain of §9.16 with no carry gate. Rule 60 is left-permutive, so the metric entry holds for it exactly
as for Rule 30 (i.i.d. trace under the uniform measure, checked `t ≤ 8`), while its single seed is periodic in every column: **the metric theorem does
not distinguish Rule 60 from Rule 30; the seed does.** Harness `o026xz`.

**Where it sits in the dictionary `[P]`.** The additive rules are the alphabets: Rule 60 has symbol `1 + z`, the binary alphabet `{0, 1}`; Rule 90 has
symbol `z^{−1}(1+z)²`, one Frobenius of Rule 60 (two steps and a shift: the fold); Rule 150 has symbol `z^{−1}Φ_3(z)`, the ternary alphabet of the odd
sector (§9.27). Over `Z[ζ_N]/(2) = F_2[z]/(1+z)^{N/2}` the step of Rule 60 is multiplication by the uniformiser `1 − ζ`: Rule 60 is the ramified place of
the problem run as an automaton, its time is the `π`-adic valuation, and its spacetime diagram `[j ⊆ e]` is the Möbius matrix of the Boolean lattice.
The depth of §9.20 is read off it: `depth(t) = min{j : Σ_e s_e · R60(e, j) odd}`, `s` the support indicator, equal to `v_2` of the norm for all `6560`
vectors at `N = 16`. So the whole 2-adic calculus of the campaign (Lucas, Kummer, the fold/unfold digits) is the arithmetic of Rule 60.

**Rule 60 against Rule 30 `[P]`+`[T]`.** In Rule 30's diagonal recursion the integrator step `d_k ← d_k ⊕ d_{k−2}` is a Rule 60 step and the reset is
the carry. Rule 60 integrates always, so its depth grows linearly, `k + 1`; Rule 30's resets interrupt the integration, and its depth stays below `16`
for `k < 512` (§9.18). Rule 60 has one layer, structure; its "centre column" problems are trivially decided (Problem 1 fails, every column is periodic;
Problem 2 fails, the density is `2^{−popcount}`). Rule 30 has two layers, structure and transients; the arithmetic problem has three. In the
dictionary Rule 60 is the Fermat prime: the carry-free instance in which the multiplier is a shift, every window sum is a Lucas digit, and everything
is decided by the lowest digit.

**Reading.** Rule 60 is the Pascal-triangle equivalent of §9.27 as a machine, and it closes the family: Rule 60 (additive, binary) is the ramified
place; Rule 150 (additive, ternary) is the alphabet's carry-free world; Rule 30 (Rule 150 plus the carry) is the prize prime. The prize is not proved.

### 9.40 The algebra of `1 + z` and `(1 + z)²`: local ring, Frobenius layers, the involution, Weierstrass invariants, Euler products of digit systems, the chain of rules, the Chebyshev variable (2026-10-24) `[P]` for every identity, `[D]` for the readings

Every identity below is checked at the horizon (harness `o026ya`, `N = 16`, `d = 8`).

**The local ring and its nilpotent `[P]`.** `F_2[z]/(1 + z)^d = Z[ζ_{2d}]/(2)` is local with maximal ideal `(1 + z)`, the augmentation ideal of the group
ring `F_2[Z/2d]`, nilpotent of index `d`. The depth of §9.20 is the position in this filtration, so the depth of every nonzero pair-free ternary vector
is below `d` (all `6560` at `d = 8`): the 2-adic calculus has a horizon, the Loewy length, and nothing 2-adic sees beyond it. The Frobenius
`(1 + z)^{2^k} = 1 + z^{2^k}` carries the ideal `(1+z)^{2^k}` to the subgroup `μ_{2d/2^k}`: Jennings' filtration of the 2-group by the powers of the
augmentation ideal is the fold tower, and Rule 60 (§9.39) runs through it one power at a time.

**The involution `[P]`.** The Rule 60 matrix `S = ([j ⊆ e])_{e,j}`, Pascal modulo `2`, the zeta matrix of the Boolean lattice, satisfies `S² = I` over
`F_2`: Möbius inversion modulo `2` is the zeta transform itself. The support indicator `s` of a ternary vector and its binomial-moment vector
`μ = sS` are exchanged by the same matrix, and `depth(t) = min{j : μ_j = 1}`: the depth filtration is the algebraic-normal-form filtration of the support
as a Boolean function of the exponent bits, the same transform that in §9.20 carried the LSB pattern of the orbit.

**Weierstrass preparation, the Iwasawa reading `[P]`+`[D]`.** Write `z = 1 + T`. The series `T_t(1 + T) = Σ_j (Σ_e t_e C(e, j)) T^j ∈ Z_2[[T]]` has
`μ`-invariant `0` (some coefficient is odd) and `λ`-invariant equal to the depth, for every vector: the vector's content is `μ = 0`, its depth is
`λ`. The variable `T` is the Iwasawa variable of the cyclotomic `Z_2`-tower, `1 + T` the generator of `Γ`, and `ω_k(T) = (1 + T)^{2^k} − 1 ≡ T^{2^k}` the
layer polynomial: the fold tower is the tower of layers, Rule 60's time is the `T`-adic valuation, and the relative class numbers of §9.12 are the
`λ, μ, ν` of that tower, with `μ = 0` by Ferrero–Washington, already in the bibliography. `[D]`

**Euler products of digit systems, and Stern's sequence `[P]`.** `Π_{i<k}(1 + z^{2^i}) = Σ_{n<2^k} z^n` is the uniqueness of the binary expansion, and
`Π_{i<k}(z^{−3^i} + 1 + z^{3^i}) = Σ_{|n| ≤ (3^k−1)/2} z^n` the uniqueness of balanced ternary (§9.32), both checked at `k = 8`. The digit system of the
problem, base `diag(a^k)` with digits `{0, ±𝟙}`, has no such product identity: B says only that `0` has a unique expansion. The instructive middle case is
signed binary, digits `{0, ±1}` in base `2`, the Fermat-prime window sums: `0` has a unique expansion (the Fermat theorem), the other integers do not,
and the multiplicities obey Stern's recursion `a_k(2n) = a_{k−1}(n)`, `a_k(2n+1) = a_{k−1}(n) + a_{k−1}(n+1)`: at a Fermat prime the pair statistics
of the window sums (the Fejér side, §9.30) are Stern's diatomic sequence, exactly.

**The chain of rules `[P]`.** `(1 + z) → (1 + z)² = 1 + z² → (1 + z)² + z = Φ_3(z) → Φ_3 ⊕ carry`: Rule 60 → Rule 90 (one Frobenius) → Rule 150 (plus the
identity) → Rule 30 (plus the carry `qr`), checked as maps on rows. The binary alphabet, its fold, the ternary alphabet, the prize prime.

**The Chebyshev variable `[P]`.** With `x_e = 2cos(2π u_e(ξ)/p)` the ternary direction factor is `1 + x_e` (the binary one has `|1 + ζ^u|² = 2 + x_e`), so
the direction function is the elementary symmetric generating function at `1`,
> `F(ξ) = Π_e (1 + x_e) = Σ_k e_k(x_1, …, x_d)`,  and  `Σ_ξ e_k(x(ξ)) = p^h · 𝒩_k`,
`𝒩_k` the accidents of weight exactly `k`: the weight grading of B. `𝒩_k = 0` for `k ≤ h` always (any `h` columns of the Vandermonde are independent), so
the first `h` elementary symmetric functions of the cosines have mean exactly `0` over direction space, and the lemma is the same statement for every
`k > h`. At `p = 17`, `W = {1}`, the weight profile is `0, 0, 32, 80, 96, 96, 64, 16` for `k = 1…8`; at `p = 97`, `W = {1, 3}`, it is zero throughout.

**Reading.** `1 + z` is the uniformiser, the augmentation generator, the Iwasawa variable shifted by one, the binary alphabet, the Chebyshev
kernel of order one and the step of Rule 60, and all of these are the same object; `(1 + z)²` is its Frobenius, the fold and Rule 90; `Φ_3 = (1+z)² + z`
is the ternary alphabet and Rule 150; and the one thing none of this algebra contains is the carry. The prize is not proved.

### 9.41 The algebra that contains the carries, and its cellular automaton (2026-10-24) `[P]` for the construction and identities, `[D]` for the readings

**The construction `[P]`.** The additive algebra of §9.39–§9.40 is `A_d = F_2[z]/(1+z)^d = Z[ζ_N]/(2)`, `N = 2d`, the ring in which Rule 60 is
multiplication by `1 + z` and nothing carries. Its carry algebra is its 2-adic lift,
> `C_d = Z_2[ζ_N] = Z_2[π]/(E(π))`, `π = 1 − ζ`, `E` Eisenstein of degree `d`,
the Witt-type lift of `A_d` (`C_d/2 = A_d`; for `d = 1` it is `Z_2 = W(F_2)` itself). Every element has a unique expansion `Σ_i x_i π^i` with
Teichmüller digits `x_i ∈ {0, 1}` (division by `π` is exact iff the coefficient sum is even; checked by expansion and re-synthesis on `300`
elements modulo `π^{48}` at `d = 8`). The carries are the single structure constant
> `2 = π^d · u`,  `u = Π_{k odd < N} [k]_ζ = Π_{k odd} (1 − ζ^k)/(1 − ζ)`,
the product of the odd `q`-integers, a cyclotomic unit, since `Π_{k odd}(1 − ζ^k) = Φ_N(1) = 2`. Its `π`-adic digits are the carry pattern: at `N = 16`,
`u = 1000100000101000110101111000001111001000\ldots` in `π`-digits. **Addition in `C_d` is digit addition in which a digit sum of `2` at position
`i` is replaced by the pattern `u` injected from position `i + d`** (checked against exact sums on `300` pairs): the carry jumps `d` positions, the
Loewy length of `A_d`, and spreads as the digits of the odd `q`-integer product. For `d = 1`, `u = 1` and this is binary addition. The fold/unfold
note's carry element (§3.2.49) is this `u` seen from the wall base; the `q`-integers are the window sums of arcs (§9.27).

**Why this is the right algebra `[D]`.** `A_d` is the characteristic-2 shadow of the cyclotomic tower; in Fontaine's language the tower
`Q_2(ζ_{2^∞})` is perfectoid with tilt `F_2((t^{1/2^∞}))`, `t ↔ (ζ_{2^k} − 1)_k`, and the carries are precisely what untilting adds. The structured part
of the problem (Lucas, the fold tower, Rule 60) lives on the tilt; the lifts, wraps and overflows of §9.18 live in the untilt; the prime `r` is a third
place, the reduction of the untilt at a split prime, and that is why the carry algebra, exact as it is, does not reach B: it contains the 2-adic
carries, not the archimedean wrap.

**The automaton `[P]`+`[T]`.** The natural dynamics of `C_d` is multiplication by the alphabet's prime, `3 = 1 + 2 = 1 + π^d u`:
> `x ↦ 3x = x + π^d · u · x`,
Rule 60 at distance `d`, twisted by `u`, plus carries. For `d = 1` this is Wolfram's digits-of-`3^n` system, the classical "simple program" whose binary
pattern he compares to Rule 30. In `C_8` the `π`-adic digit strings of `3^t`, `t < 128`, have every digit periodic in `t` with a 2-power period that grows
with the position (`1` for the first eight digits, then `2, 4, 8, 16` appearing at positions `8, 24, 32, 40`), density of ones `0.25`: the structured
low digits are the left edge of this automaton, exactly as in Rule 30 and in the `Z_2` case (`3^t mod 2^k` has period `2^{k−2}`), and the top digits,
which grow with `t`, are its chaotic front. The ternary alphabet's multiplier `3` is `1 +` carry in this algebra, and the two multipliers of §9.26,
`×2` on the domain and `×3` on the alphabet, meet in it as `2 = π^d u` and `3 = 1 + π^d u`.

**Rule 30 in this algebra `[P]`.** `p ⊕ (q ∨ r) = (p + q + r mod 2) ⊕ qr`: Rule 30 is a full adder in which the two-input carry `qr` is folded back into
the sum digit instead of being propagated. The carry algebra propagates it `d` positions up with the pattern `u`; Rule 30 keeps it in place. That is
the whole difference between the additive-with-carries world, which is exactly solvable (Kummer counts the carries, Granville corrects Lucas
modulo `2^s`), and Rule 30, which is not: propagation preserves the ring structure, folding back destroys it. Harness `o026yb`.

**Reading.** The algebra that contains the carries is the untilt of the additive algebra, with carry pattern the product of the odd `q`-integers,
and its automaton is multiplication by `3`. It is exactly solvable because its carries propagate; Rule 30 and the prize prime are not, because their
carries are folded back, into the digit and into the residue respectively. The prize is not proved.

### 9.42 The carry automaton plotted and classified (2026-10-25) `[P]`/`[T]` as marked

**Figure.** `tex/figures/carry_automaton.png` (script `notes/o026_scripts/carry_automaton/plot_carry.py`, harness `o026yc`): four spacetime diagrams,
`256 × 256`. Rule 60 from a single seed, the Sierpiński triangle, no carries. Rule 30 from the left edge to the centre, the carry folded back.
The binary digits of `3^t` (`Z_2`, `d = 1`), carries jumping one place. The `π`-adic digits of `3^t` in `Z_2[ζ_16]` (`d = 8`), carries jumping eight places
as the pattern `u` of §9.41.

**Is it a new rule?** As an elementary two-state finite-radius rule, no, because it is not one: carries propagate upward without bound, as in
Wolfram's digits-of-`3^n` system, which is the `d = 1` member. As a dynamical system on digit strings it is multiplication by `3` in `Z_2[ζ_N]`, standard
as an object and, as a rule family with the Eisenstein carry pattern `u = Π_{k odd}[k]_ζ` at distance `d`, not one we have seen written down. It becomes a
genuine cellular automaton in carry-save form, and that form has a name: **chip-firing** with threshold `2` and toppling kernel `u·z^d` (two chips at
position `i` become the digits of `u` from position `i + d`). Every toppling preserves the represented element, since `2π^i = π^{i+d}u`, and the
stable configuration (all digits `≤ 1`) is the unique `π`-adic expansion, so the process is abelian in Dhar's sense (checked: `200` digit sums,
five random toppling orders each, one normal form) `[P]`. Multiplication by `3` is "add the pile to its own `u`-shifted copy and stabilise". For `d = 1`
the kernel is one chip one place up: the radius-one automaton on `{0, 1, 2}` that is the binary counter. For `d > 1` the unit `u` has a
non-terminating `π`-adic expansion, so the kernel is infinite and the automaton is local only modulo `π^M`, with information flowing upward: digit `i`
of the result depends on digits `≤ i` of the inputs, the one-sidedness of Rule 30's diagonal recursion.

**What the pictures show `[T]`.** In `Z_2` the digits of `3^t` are periodic in `t` at the bottom, with period `≥ 2, 4, 8, 16, 32, 64` first at positions
`1, 3, 4, 5, 6, 7`, and finite at the top: the archimedean front of slope `log_2 3`. The picture has two edges, like Rule 30. In `C_8` the period doubles
once per `8` digits (positions `8, 24, 32, 40, 48, 56`, since `3^{2^k} ≡ 1 mod 2^{k+2} = π^{8(k+2)}`), the expansion of `3^t` is infinite (ones beyond position
`200` for every `t ≥ 1`), and there is no front: a structured band of about `48` digits and then a disordered field with density `0.451` against `0.345`
in `Z_2`. The ramified algebra has the 2-adic structure and nothing archimedean; the rational one has both. In the dictionary this is §9.16's one
difference once more: the binary panel carries heights, the `π`-adic panel does not.

**Status.** A figure, a classification, and one exact property (abelian stabilisation). The prize is not proved.

### 9.43 Conjectures A and B in one framework: the valuation vector of the window element, the carry descent that can close A, and why the same descent conserves B (2026-10-25) `[P]` for the identities, `[C]` for the two lemmas, `[D]` for the programme

**One object, one statement, two ideals `[P]`.** Let `α(T) ∈ Z[ζ_N]` be the window element of an error set (a window minor `D_{j,j′}(T)` for a line,
the window sums for the odd sector). It has a valuation at every place: at the ramified prime `π = 1 − ζ` (the depth, computed by the chip-firing
digits of §9.41), at the split primes `𝔭_k` above `r` (the accidents), at infinity (heights). Conjecture A says `α(T) ≠ 0` off the structured family:
the valuation vector is finite. Conjecture B says `v_{𝔭_k}(α(T)) = 0` for `k ∈ W` off the structured family. They are the same statement, "`α(T)` lies in
the ideal `I` only for structured `T`", for `I = (0)` and for `I = 𝔞_W = Π_{k∈W} 𝔭_k`. The structured family is the same on both sides (the symmetric `T`
and their descents), and the product formula `Σ_v v(α) log Nv = 0` is the one relation between the places, the budget of §9.20. Harness `o026yd`.

**The carry descent for A `[P]` for the identity, `[C]` for the lemma.** For `T = T′ ∪ {x_1, −x_1, …, x_m, −x_m}` with `Y = {x_i²} ⊂ μ_{N/2}`, the locator
factors, `E_T(z) = E_{T′}(z) E_Y(−z²)`, so `e_k(T) = Σ_i (−1)^i e_i(Y) e_{k−2i}(T′)` and
> `D_{j,j′}(T) = Σ_{i,i′} (−1)^{i+i′} e_i(Y) e_{i′}(Y) · [e_{j−2i} e_{j′−2i′} − e_{j−1−2i} e_{j′+1−2i′}](T′)`,
a polynomial in the elementary symmetric functions of the pair squares whose coefficients are the shifted window quadrics of the pair-free
core (checked on `300` configurations; the §82.3 sporadic class `{0,1,2,5,7,8,10}` peels its pair `{0, 8}` to the core `{1,2,5,7,10}` with `y = 1`, and
`D_{6,6}(T′) − Q(T′) + D_{4,4}(T′) = 0`). An antipodal pair contributes `2x^k` to the even power sums and nothing to the odd ones, and `2 = π^d u`: **a
pair is a carry of the chip-firing, and a pair-free set has no carry.** The empirical theorem of §9.37, every isolated zero contains a pair, therefore
reads: every sporadic zero is produced by a carry, and the induction on the level is the carry descent. A closing proof of the sporadic clause of A
has, in this framework, exactly two steps:
1. **Lemma P (pair-free rigidity) `[C]`:** a pair-free torsion point of a two-column variety lies on a positive-dimensional torsion coset. (Data: no
   pair-free isolated zero at `N = 16`, all `t ≤ 8`, and at `N = 32`, `t ≤ 7`.) Its proof belongs to the torus engine of §179: on a pair-free `T` the initial
   form of `D` has no tied group of even type, and the window boundary must fall inside a tied group of the mirror or charge type, which is a
   positive-dimensional coset.
2. **The pair polynomial.** An isolated zero with `m` pairs over a core `T′` is a torsion point `(e_i(Y))` of the polynomial above, with `Y ⊂ μ_{N/2}`:
   a torsion point one level down of a hypersurface whose coefficients are the core's shifted quadrics. Its sporadic torsion points are counted
   by the uniform bounds for torsion on hypersurfaces in `m ≤ t/2` variables (Laurent; Aliev–Smyth), and the induction descends `Y` to the horizon.
   The exponent comparison of A (`0.36` against `0.455`) is the comparison of this count with the symmetric families' Burnside count.
With Lemma P the structured clause (A1), the counts (A2) and the recursion (A4) are already theorems, so **A reduces to Lemma P plus a torsion
count on the pair polynomial**, both characteristic-zero statements about the carry descent. The structured family of A is where the descent
is exact (the Littlewood factorisation of §9.37); the sporadic layer is where it carries.

**Why the same descent conserves B `[P]`.** At a split prime `r` the elements `2`, `π = 1 − ζ` and `u = Π_{k odd}[k]_ζ` are units of `F_r` (checked at the
`81` primes `≡ 1 mod 16` below `5000`, with `π^d u = 2` holding in `F_r`): the chip-firing has no threshold modulo `r`, the residue field has no
filtration, a pair is not a carry there, and the pair-peeling identity reduces `D(T) ≡ 0 mod 𝔭` to a polynomial condition on `(T′, Y)` of the same
kind at the same prime. The only carry at `r` is the archimedean wrap of §9.18, controlled by heights to the knife edge and by nothing beyond; the
Pell descent of §9.24 is this same conservation seen from the odd sector. So the framework puts A and B in one object and one statement, gives A
an exact calculus of carries that can close it modulo Lemma P and a torsion count, and shows that B is the value of the same element at the one
place where the calculus is trivial. The programme for B remains the specification of §9.24.

**Status.** A reduced to two characteristic-zero statements in the carry framework, one supported by exhaustive data at the horizon; B unchanged.
The prize is not proved.

### 9.44 Conjecture P′: pair-free sets are never zeros; Lemma P is vacuous; the closing structure of A (2026-10-25) `[T]` for the census, `[P]` for the shadow and the reduction, `[C]` for P′

**The finding `[T]`.** Lemma P of §9.43 asked that a pair-free zero of a two-column window lie on a positive-dimensional torsion coset. The exact
census says more: **there is no pair-free zero at all.** At `N = 16`, all `6544` pair-free sets of sizes `2…8` (the whole range), every window: `0` exact zeros
among `81 648` (set, window) incidences, exact in `Z[ζ_16]`. At `N = 32`: all pair-free sets of sizes `2…4` exactly (`0` zeros among `188 640` incidences),
and sizes `5…9` numerically (`0` zeros among more than `10^7` incidences; the census to size `16` is running, `notes/o026_scripts`). Harness `o026ye`.

**Conjecture P′ (pair-free non-vanishing) `[C]`.** For `N = 2^n`, no pair-free `T ⊂ μ_N` (one element per antipodal class) satisfies `D_{j,j′}(T) = 0`
for any `1 ≤ j ≤ j′ ≤ t − 1`. Equivalently, since pair-free means fold-injective (`T ↦ T²` injective), **fold-injective sets have no exact zero**: this is
the statement `(K1)_FI` of the fold/unfold lane at the infinite place, which that lane pursues through exact `2`-adic valuations of records.

**The depths `[T]`.** The window elements of pair-free sets are deep but finite: at `N = 16` the valuation `v_π(D(T))` reaches `15` (at `t = 8`), at `N = 32`
it reaches `16` for `t ≤ 4` and `26` at `t = 5`; the histograms are in the harness. These are the record depths of the fold/unfold note (its HR levels `22`,
`38`, `46`), and the Lucas shadow decides depth `0` window by window: `D(T) ≡ C(t,j)C(t,j′) − C(t,j−1)C(t,j′+1) (mod π)`, independent of `T`, so depth `0`
occurs iff that binomial expression is odd (checked for every window). A proof of P′ by the carry calculus has to bound the depth of `D(T)` for
fold-injective `T` at every level, which is exactly the lane's programme; the depths grow with the level, so no finite Lucas-type check closes it.

**The closing structure of A with P′ `[P]` for the reduction.** Take a zero `T` of a two-column window and peel its antipodal pairs (§9.43):
`T = T′ ∪ {±x_i}`, `Y = {x_i²} ⊂ μ_{N/2}`, and `D_{j,j′}(T) = P_{T′}(e_1(Y), …, e_m(Y))`, a polynomial whose constant term is `D_{j,j′}(T′)`.
1. By P′ the core `T′` is not a zero, so `P_{T′}` is a nonzero polynomial and its zero set in `Y` is a proper hypersurface of degree `≤ 2m` in `G_m^m`.
2. The positive-dimensional torsion cosets of that hypersurface are the structured zeros with pairs (the antipodal coset of §202(b) is the case
   `T′ = ∅`, `P_∅ ≡ 0` for `j + j′` odd); its isolated torsion points are the sporadic zeros, which therefore all contain a pair, as observed in §9.37.
3. Their number is bounded by the uniform torsion-point bounds for hypersurfaces in `m` variables of degree `≤ 2m` (Laurent, Aliev–Smyth), summed over
   the pair-free cores `T′`, which are at most `3^{d}` in number; the sporadic exponent of A is the exponent of this sum against the Burnside exponent
   `0.455` of the symmetric families.
So **A's sporadic clause reduces to P′ and to the torsion count on the pair polynomial**, and the structured clause and the counts are theorems.
The descent is the carry descent: a sporadic zero is a torsion point of a polynomial over a fold-injective core, one level down, and the horizon
(`N = 16`) is where the census is complete and P′ is exhaustively true.

**Status.** One lemma, P′, now carries the sporadic clause of A; it is exact at the horizon and identified with `(K1)_FI`. B is untouched. The prize is
not proved.

### 9.46 Conjecture P′ is a theorem on complete sections: the carry calculus closes the horizon case at every level, with the exact depth of every window (2026-10-25) `[P]` for the theorem and the identities, `[T]` for the census and the finite confirmations

**Census complete `[T]`.** The scratch run of §9.44 finished: at `N = 32` no pair-free set of any size `2…16` is a zero of any window (`C(16,t)·2^t` sets
per size, all `3^16 − 33` pair-free sets; sizes `≤ 4` exact, `5…16` numerical with the structured-stage tests). P′ holds throughout the horizon `N = 32`.

**Coordinates and the flip expansion `[P]`.** A pair-free `T` is a base `S ⊂ Z/d` (`d = N/2`) with a flip set `F ⊂ S`: `T = {±ζ^m}`, minus on `F`.
A **complete section** is the case `S = Z/d`, `|T| = d`, `T ∪ −T = μ_N`; `T_+ = {ζ^m : m < d}` is the all-plus one. Write `k = j′ + 1`. Then
> `D_{j,k−1}(T) = [z^j w^k] (w − z) E_T(z) E_T(w)`:
the two-column minors are the coefficients of `(w − z)E(z)E(w)`. Flipping `y` replaces `(1 + yz)(1 + yw)` by `(1 − yz)(1 − yw) = (1 + yz)(1 + yw) − 2y(z + w)`,
so for any set `S` with flips `F ⊂ S`, and any `s ≥ 1`,
> `D^{(s)}(S_F) = Σ_{F′ ⊂ F} (−2)^{|F′|} ζ^{ΣF′} · D^{(s+|F′|)}(S ∖ F′)`,  `D^{(s)}_{j,k}(S) := [z^j w^k] (w − z)(w + z)^{s−1} E_S(z) E_S(w)`, `D^{(1)} = D`:
**each flip is one more defect, one more factor `(w + z)` (the fold of `w − z`) and one carry `2 = π^d u`.** In particular `D mod 2` depends on the base
only (the fold digit) and `D mod 4` is affine in the flip indicator (the carry digit); both checked exactly. Rotation: `ζ·T_F` is the section with
flip set `F + 1` toggled at `0`, and `D^{(s)}_{j,k}(ζS) = ζ^{j+k} D^{(s)}_{j,k}(S)`.

**The records and the all-plus section `[P]`.**
* **(L1)** In `F₂[x]/(x+1)^d`: `e_i(Z/d) = (x + 1)^{d − 2^{v₂(i)}} =: P_i` for `0 < i < d` (`P_0 = 1`, `e_d = x^{d/2}`). Proof: `n_i(h) = #{i-subsets with
  sum ≡ h}` is constant on cosets of `2^a Z/d`, `a = v₂(i)` (translate by `1`), so `e_i = c_i(x)(x+1)^{d−2^a}` with `c_i = Σ_{r<2^a} n_i(r)x^r`; for `i` odd
  `c_i = C(d,i)/d` is odd (Kummer); for `i` even the half-turn `U ↦ U + d/2` fixes exactly the sets `Ũ ⊔ (Ũ + d/2)`, whose sums are `2ΣŨ + (i/2)(d/2)`,
  so `c_i(x) ≡ c^{(d/2)}_{i/2}(x²)` for `a ≥ 2` and `c_i ≡ 1` for `a = 1`; induction on the level. Checked to `N = 256`. Hence on every complete
  section `v_π(e_i(T)) = V(i) := d − 2^{v₂(i)}` (`0 < i < d`; `V(0) = V(d) = 0`), the fold/unfold lane's full-base valuations, and `P_s P_{s′} = 0`
  in `F₂[x]/(x+1)^d` whenever `0 < s, s′ < d`.
* **The all-plus section** is the `q`-binomial row, `E_+(z) = Σ_j ζ^{j(j−1)/2} [d, j]_ζ z^j`, with consecutive ratio `ρ_j = (1 + ζ^{j−1})/(1 − ζ^j)`, so
  > `D_{j,k−1}(T_+) · (1 − ζ^j)(1 − ζ^k) = e_{j−1} e_{k−1} · (1 + ζ)(ζ^{j−1} − ζ^{k−1})`,
  `D(T_+) ≠ 0`, with the exact depth
  > `δ(j,k) = V(j−1) + V(k−1) + 1 + 2^{v₂(k−j)} − 2^{v₂(j)} − 2^{v₂(k)}`.
  A window is **resonant** when the two products of the minor have the same valuation, `V(j) + V(k−1) = V(j−1) + V(k)`: `j ≡ k (mod 2)` and
  `v₂(j−1) = v₂(k−1) =: a` (`j` odd) or `v₂(j) = v₂(k) =: a` (`j` even), `a ≥ 1`, `2 ≤ j < k ≤ d−1`; then `δ = 2d − 1 − 2^{a+1} + 2^{v₂(k−j)}` with
  `v₂(k − j) ≥ a + 1`. Off resonance `δ = min` of the two product valuations `≤ 2d − 3`. The maximum over all windows is `δ_max = 5d/2 − 5`
  (`15, 35, 75, 155` at `N = 16…128`), always `< 3d`.

**Theorem (P′ on complete sections) `[P]`.** *For every `N = 2^n` and every complete section `T ⊂ μ_N`, every window minor satisfies*
> *`D_{j,k−1}(T) ≡ D_{j,k−1}(T_+) (mod π^{δ(j,k)+1})`, hence `v_π(D_{j,k−1}(T)) = δ(j,k) ≤ 5d/2 − 5` and `D_{j,k−1}(T) ≠ 0`.*
*In particular the window element of a complete section is never divisible by `8`.*

Proof. Non-resonant windows: the dominant product's leading digit is determined mod `2`, i.e. by (L1), so `D(T) ≡ D(T_+)` to order `δ + 1`. Resonant
windows: expand `D(T_F)` around `T_+`. The terms with `|F′| ≥ 3` have valuation `≥ 3d > δ`. The remaining two are controlled by the pair `{0, m}`:
1. **(R2₀), a group-ring identity.** For `S = Z/d ∖ {0, m}`, `m ≠ 0`, in `F₂[x]/(x+1)^d`: `g_i := e_i(S) = Σ_s P_s H_{i−s}` with `H_l = 1 + y + … + y^l`,
   `y = x^m`; `D^{(3)}_{j,k}(S)` is the sum of `g_i g_{i′}` over `(i,i′) = (j,k−3), (j−1,k−2), (j−2,k−1), (j−3,k)`; by `P_sP_{s′} = 0` only `s = 0` or `s′ = 0`
   survive, the terms with `s ≥ 1` lie in `(x+1)^{d − 2^{v₂(s)}} ⊂ (x+1)^{d/2}`, and the `s = 0` term is the polynomial identity
   > `H_jH_{k−3} + H_{j−1}H_{k−2} + H_{j−2}H_{k−1} + H_{j−3}H_k = (1 + y)·y^{j−2}·(1 + y^{k−j})`  (char `2`),
   which lies in `(x+1)^{2^{v₂(m)}(1 + 2^{v₂(k−j)})}`. So `v_π(D^{(3)}(T_+ ∖ {1, ζ^m})) ≥ min(1 + 2^{v₂(k−j)}, d/2) > r := 2^{v₂(k−j)} − 2^{a+1} = δ − 2d + 1`.
2. **(R2) for every pair, by rotation.** `T_+ ∖ {ζ^m, ζ^{m′}} = ζ^m·(T_F ∖ {1, ζ^{m′−m}})` with `F = [d−m, d)`; expanding `D^{(3)}` around `T_+ ∖ {1, ζ^{m′−m}}`
   the extra terms carry a factor `2`, so `v_π(D^{(3)}(T_+ ∖ {ζ^m, ζ^{m′}})) ≥ min(d, r + 1) > r`, i.e. every double-flip term `4ζ^{m+m′}D^{(3)}` has
   valuation `> δ`.
3. **(R1) exactly, by rotation.** `T_+ ∖ ζ^m = ζ^m·(T_F ∖ 1)`, and `D^{(2)}(T_F ∖ 1) = D^{(2)}(T_+ ∖ 1) + Σ_{m′ ∈ F} (−2ζ^{m′}) D^{(3)}(T_+ ∖ {1, ζ^{m′}}) + …`:
   the base term is the rotation identity `c_0 = (ζ^{j+k−1} − 1) D(T_+) = −2 D^{(2)}(T_+ ∖ 1)`, of valuation `δ + 1 − d` exactly (`j + k − 1` odd), the
   next terms have valuation `≥ d + r + 1 > δ + 1 − d` by (R2₀), the rest `≥ 2d > δ + 1 − d`. So **every single-flip term `−2ζ^m D^{(2)}(T_+ ∖ ζ^m)` has
   valuation exactly `δ + 1`**, for every `m`.
Hence `D(T_F) − D(T_+)` has valuation `> δ` and the all-plus closed form gives the depth. ∎

Confirmations `[T]`: exhaustive at `N = 16` (`256` sections) and `N = 32` (`65 536` sections, all `120` windows); through the expansion for all `2^d`
sections at `N = 32, 64, 128` (all single flips exactly `δ + 1`, all double flips `≥ δ + 6`); (R2₀) and the `s = 0` identity checked for every `m` and
every resonant window to `N = 128`. The independent mod-`2` law **(L2)**, `D^{(2)}_{j,k}(Z/d ∖ m) = x^{m(k−1)}P_{j−1} + x^{m(k−2)}P_j + x^{m(j−1)}P_{k−1} + x^{m(j−2)}P_k`
(`2 ≤ j < k ≤ d−1`), vanishes on every resonant window (two terms are `(x+1)^{d−1}` and cancel, the other two give `(x+1)^{d−2^a}x^{m(j−1)}(1 + x^{m(k−j)}) ∈ (x+1)^{d+2^a}`):
this is the rank-`0` carry layer measured at `N = 64, 128`, and by itself it already proves the theorem on the resonant windows with `v₂(k−j) = a+1`
(depth `2d − 1`).

**The Walsh descent `[P]`.** Over the `2^d` complete sections, `D(ε) = Σ_W D̂(W) ε^W` with
> `D̂(W) = (−1)^α ζ^{ΣW} [C(|W|, j−α) − C(|W|, j−α−1)] · h_α(ζ^{2W})`,  `α = (j + k − 1 − |W|)/2`
(all `7168` coefficients at `N = 16`): the spectrum of the window element at level `N` is made of complete homogeneous functions of the squares of
the flipped positions, records of subsets of `μ_{N/2}`; `D̂(∅) = 0` for every window.

**Beyond the complete sections `[T]`.** The carry layer alone does not close the partial bases: at `N = 32` the sections with `v_π(D) ≥ 2d = 32` number
`1024, 1024, 20480, 16384, 49152, 557056` at `t = 7, 8, 9, 11, 12, 13` (none at the other sizes `< 16`; `4·2^16` at `t = 16`, the windows `(2,9), (3,10),
(6,13), (7,14)` with `δ = 35`), and rigidity relative to the all-plus section of the base fails on partial bases (`N = 16`: only at `t = 5`, `384` incidences;
`N = 32`: at `t = 11…14` in the sampled bases, `8785` of `4.7·10^6` incidences). The complete sections are where the fold digit is the group ring
`F₂[Z/d]` and (L1), (L2), (R2₀) are identities; a defect breaks the translation symmetry behind (L1). Harness `o026yh`.

**What this gives A.** The horizon of the carry descent of §9.43–9.44 is closed at every level: a complete section is never a zero of a window, with
the exact depth law. P′ for partial bases (`t < d`) remains the census of §9.44, and A's sporadic clause remains reduced to P′ and the torsion count.

**Status.** P′ is a theorem on complete sections at every `N`, with `v_π(D_{j,j′}(T)) = δ(j, j′+1)` for every window; partial bases open; B untouched.
The prize is not proved.

### 9.47 The record automaton: the defect calculus, Conjecture P′ one rung below the horizon (theorem), and the loss of rigidity two rungs below (2026-10-25) `[P]` for the calculus and the one-defect theorem, `[T]` for the two-defect measurements, `[D]` for the tower

**The automaton `[D]`/`[P]`.** Space `Z/d` (the exponent of `ζ`), time `i` (the record index): adding the point `ζ^m` to a set is the one-point extension
`e_i ← e_i + ζ^m e_{i−1}`, the `q`-Pascal rule with velocity `m`. Modulo `2` it is a linear automaton over `F₂[x]/(x+1)^d` ("Rule 60 with velocity `m`"),
modulo `4` the carry digit rides on top. For the complete section the rows are the ruler profile of (L1), `e_i(Z/d) = (x+1)^{d−2^{v₂(i)}}`: row `i` is the comb
of spacing `2^{v₂(i)}` (all ones for odd `i`, period `2` for `i ≡ 2 (4)`, …). A **defect** `m` (a missing antipodal class) is a particle of velocity `m`:
`e_i(Z/d ∖ m) = Σ_s x^{m(i−s)} P_s`, the ruler rows carried along the line of slope `m`; two or more defects `Y` give `e_i(Z/d ∖ Y) = Σ_s P_s h_{i−s}(x^Y)`
with `h` the complete homogeneous functions of the particle monomials. Figure `tex/figures/record_automaton.png` (script
`notes/o026_scripts/carry_automaton/plot_records.py`): the fold and carry digits of the complete section, a one-defect and a two-defect set at `d = 64`.

**The defect calculus `[P]`.** Since `P_s P_{s′} = 0` in `F₂[x]/(x+1)^d` for `0 < s, s′ < d`, every window minor of a base `S = Z/d ∖ Y` satisfies
> `D_{j,k−1}(S) ≡ M_Y + R_Y (mod 2)`,  `M_Y = h_j h_{k−1} + h_{j−1} h_k = [z^j w^k] (w − z) Π_{y∈Y} (1 − yz)^{−1}(1 − yw)^{−1}` at `y = x^Y`,  `R_Y ∈ (x+1)^{d/2}`:
**the fold digit of the minor is the minor of the hole**, up to order `d/2`. Whenever `v(M_Y) < d/2` it is the depth of `D` on every section over the base
(the fold digit does not see the flips), and P′ holds there outright. Checked on random holes `|Y| ≤ 6` at `N = 32, 64`.

**One rung below the horizon `[P]`.** For one defect `M_Y = y^{j+k−1} + y^{j+k−1} = 0`: the fold digit is deep and the carry decides, exactly as for the
complete section. The arc `A_{d−1} = {1, ζ, …, ζ^{d−2}}` is explicit (`q`-binomials `[d−1, i]_ζ`, all `π`-units by Lucas), with
> `D_{j,k−1}(A_{d−1}) · (1 − ζ^j)(1 − ζ^k) = 2 · e_{j−1} e_{k−1} · (ζ^{j−1} − ζ^{k−1})`,  since `ρ_j − ρ_k = (ζ^{j−1} − ζ^{k−1})(1 − ζ^d)/((1−ζ^j)(1−ζ^k))`:
**a defect is a carry** (`2 = 1 − ζ^d`), and `v_π(D(A_{d−1})) = δ₁(j,k) := d + 2^{v₂(k−j)} − 2^{v₂(j)} − 2^{v₂(k)}`. The one-defect analogue of (R2₀) is
> **(L2′)** for `S = Z/d ∖ {0, m}`: `D^{(2)}_{j,k}(S) mod 2 ∈ (x+1)^{min(2^{v₂(k−j)}, d/2)}`, from the `s = 0` identity `H_jH_{k−2} + H_{j−2}H_k = y^{j−1}(1 + y^{k−j})`
(valuation `2^{v₂(m)}·2^{v₂(k−j)}`), the `s ≥ 1` terms lying in `(x+1)^{d/2}`. Checked for all `m`, all `1 ≤ j < k ≤ d−1`, `N ≤ 128`.
> **Theorem.** *For every `N = 2^n` and every pair-free `T ⊂ μ_N` of size `d − 1`, every window has `v_π(D_{j,k−1}(T)) = δ₁(j,k)`; in particular `D(T) ≠ 0`.*
Proof. Rotation moves the defect to `0` at the cost of flips, `T_+ ∖ ζ^{m₀} = ζ^{m₀}(T_F ∖ 1)`, `F = [d−m₀, d)`; expanding around the arc, the single-flip
terms `−2ζ^m D^{(2)}(T_+ ∖ {1, ζ^m})` have valuation `≥ d + 2^{v₂(k−j)} > δ₁` by (L2′) and the double-flip terms `≥ 2d > δ₁`, so every all-plus one-defect
set has depth `δ₁`. For a general flip set over the base `Z/d ∖ m₀` the same expansion applies, the single-flip terms are `D^{(2)}` of two-defect sets
`T_+ ∖ {m₀, m}`, which rotation reduces to `{0, m − m₀}` with extra terms of valuation `≥ d`, and (L2′) gives `v > δ₁` again. ∎
Confirmations: all `1024` sets of size `7` at `N = 16` (`21 504` incidences), all `16` all-plus sets and `3.4·10^6` sampled incidences at `N = 32`, `0` violations.

**Two rungs below `[P]`/`[T]`.** For `Y = {0, m}` the minor of the hole is `M_Y = y^j H_{k−j−1}(y)`, `y = x^m`, of valuation `p := 2^{v₂(m)}(2^{v₂(k−j)} − 1)`:
the depth of `D_{j,k−1}` on the all-plus set `T_+ ∖ {1, ζ^m}` **and on every section over that base** is `p` whenever `p < d/2` `[P]`, and it is measured to
be `p` whenever `p < d` (`1335` windows at `N = 32`, `13 247` at `N = 64`, no exception). On the windows with `p ≥ d` (`30` at `N = 32`, `238` at `N = 64`) the fold
digit vanishes and the all-plus depths lie in `[d, 2d)` (`[16, 24]`, `[32, 58]`): the carry decides. There the rigidity condition for the flips,
> **(L2″)** `v(D^{(2)}_{j,k}(Z/d ∖ {0, m, m′}) mod 2) ≥ v(D(T_+ ∖ {1, ζ^m})) − d + 1`,
**fails**, and it fails exactly at the Frobenius pairs: at `N = 32` only for `m = d/2 = 8` and the windows `(j, j+8)` (`48` of `420` cases), at `N = 64` only for
`m ∈ {8, 16, 24}` and windows with `v₂(k−j) ≥ 3` (`2080` of `7140`). Two rungs below the horizon the flips change the depth — these are the partial-base
rigidity failures of §9.46 at `t = d − 2`. At `N = 32` the carry layer of §9.46 is inconsistent at `t = 14`, so every two-defect section has depth `< 2d` and P′ holds on
rung `2` there. At `N = 64` (`496` bases, `215 760` (base, window) pairs, `3808` with vanishing fold digit) the carry layer is consistent on exactly `32`
pairs: the Frobenius bases `{m, m + d/2}` at the window `(7, 22)` (gap `16 = d/2`), with `2^{24}` of the `2^{30}` sections each reaching depth `≥ 2d`. So
on rung `2` the third digit is already needed at `N = 64`, and precisely at the Frobenius pair.

**The tower `[D]`.** Rung `r` is the set of bases with `r` defects. On rung `r`, P′ follows from (a) the depths of the all-plus sets `T_+ ∖ Y` and (b) rigidity
under flips, and rigidity on rung `r` is a fold-digit statement on rung `r + 1` (the single-flip term is `2·D^{(2)}` of an `(r+1)`-defect set) as long as the
depths stay below `2d`. Rungs `0` and `1` are theorems because (b) holds there identically ((R2₀), (L2′)); on rung `2` (b) fails at the Frobenius pairs, so from
rung `2` on the proof has to follow the carry digit itself, the regime of the fold/unfold lane's two-defect records. The prize regime `t ≪ d` is the dual
one, hole `≫` set, where the calculus is the subset-sum parity of the small set (the lane's layer `1`) and no all-plus anchor exists. Harness `o026yi`.

**Status.** P′ is a theorem on rungs `0` and `1` at every `N` with exact depths; on rung `2` it holds at `N = 32` by the carry layer, the loss of rigidity is located at the Frobenius
defect pairs, and at `N = 64` those pairs need the third digit; partial bases in general remain the census of §9.44. B untouched. The prize is not proved.

### 9.48 The Frobenius base: the fold digit in closed form at every level, the carry decides exactly the windows with `4 | g`, and the carry rulers of the records (2026-10-25) `[P]` for the closed form, `[T]` for the carry depths and the rulers

**The half-carry `[P]`.** The Frobenius base is `S = Z/d ∖ {0, d/2}` (every base `{m, m + d/2}` is a rotation of it); its second particle is `y = x^{d/2}`.
In the group ring `F₂[x]/(x+1)^d` it is `y = 1 + (x+1)^{d/2}`: **the Frobenius particle is one plus half a carry**, invisible to products with the ruler
rows, `P_s·y = P_s` and `P_s·(1 + y) = 0` for `0 < s < d`. In the carry algebra it is `i = ζ^{d/2}` with `i² = −1` and `(1 + i)² = 2i`, `v_π(1 + i) = d/2`.
So the defect calculus of §9.47 closes in one line: with `h_l(1, y) = H_l(y) = 1 + y + … + y^l` and `P_s y = P_s`,
> `D_{j,k−1}(S) ≡ M + R (mod 2)`,  `M = y^j H_{g−1}(y) = (x+1)^{d/2}` for `g ≡ 2 (4)`, a unit for `g` odd, `0` for `4 | g`;  `R = Σ_{j<s<k, s ≢ j+k (2)} P_s + [j odd]·P_k`,
and for `4 | g` the sum `R` has an even number of terms at each exponent `d − 2^{v₂(s)}` (the odd `s` in `(j, k)` or `(j, k]`, `g/2` of them), so `R = 0`.
> **Theorem.** *Every section over the Frobenius base has depth `0` on the windows with `g` odd, exactly `d/2` on the windows with `g ≡ 2 (mod 4)`, and
> `≥ d` on the windows with `4 | g`, where the fold digit vanishes identically and the carry decides.*
Exact for all windows at `N = 32, 64, 128`. Over `Z[ζ]` the hole minor vanishes exactly for `4 | g` (`Σ_{q<g} i^q = (1 − i^g)/(1 − i) = 0`), so the carry
digit on those windows is entirely the interaction of the two particles with the ruler rows, i.e. with the carry digits of the complete section's records.

**The carry depths of the all-plus Frobenius set `[T]`.** `T_+ ∖ {1, i}`, windows with `4 | g`, `N = 32, 64, 128`:
* `g ≡ 4 (mod 8)`: depth **exactly `d`** for every `j` — the carry digit is a unit;
* `8 | g`: depth `d + f` with `f` depending on `j` modulo powers of `2`, `f ∈ {6, 8, 10, 14, 16, 18, 26, 30, 32, 34, 42, 52, 58}`, e.g. `f = 6` for `j ≡ 1, 2 (4)`
  and `g ≡ 8 (16)`; the maxima are `24, 58, 122 = 2d − 8, 2d − 6, 2d − 6`, all `< 2d`.
So the all-plus Frobenius set is never divisible by `4`; the sections with depth `≥ 2d` found in §9.47 (`2^{24}` of `2^{30}` at `N = 64`, window `(7, 22)`) are
flipped ones, and the flips act through the carry layer whose rank is `6` there.

**The carry rulers of the records `[T]`.** For the complete section, `e_i(T_+) = P_i + 2 b_i + 4(…)` with `P_i` the `0/1` lift of `(x+1)^{d − 2^{v₂(i)}}`.
In the `(x+1)`-adic basis of `F₂[x]/(x+1)^d` the carry digits are rulers again: `b_1 = 0`, `b_{d−1} = 1 + x(x+1)^{d/2−1}`, and for `i = 2^a`, `4 ≤ i < d/2`,
> `b_i = (x+1)^{d − 3i/2} + (x+1)^{d − i/2} + (x+1)^{d − i/4}`,
three terms, leading exponent `d − 3i/2` against the fold digit's `d − i` (`N = 32, 64, 128`). These are the digits of `[d, i]_ζ` modulo `4`, the second
layer of the `q`-Pascal automaton, and the inputs of any closed form for the carry digit of a window minor on the Frobenius base.

**Reading.** Two rungs below the horizon the automaton has three regimes on one base: the window gap `g` odd (fold unit), `g ≡ 2 (4)` (half carry,
depth `d/2`), `4 | g` (full carry). The first two are theorems for every section; the third is where the proof must enter the second digit, and the
all-plus data say that for `g ≡ 4 (8)` that digit is a unit while for `8 | g` it has its own ruler structure. The rung-`2` target is therefore: *the
carry digit of `D_{j,k−1}` on sections over the Frobenius base, windows `4 | g`*; the depth census of those sections is delegated (next section).
Harness `o026yj`.

**Status.** The Frobenius base is reduced to its carry digit on the windows `4 | g`; everything else on rung `2` is explicit. B untouched. The prize is
not proved.

### 9.49 The ruler kernel, the two-defect theorem, and the carry of two rulers: the second digit of every quadratic in the records is a combination of rulers (2026-10-25) `[P]` for the identities and the theorem, `[T]` for the carry layer

**The ruler kernel `[P]`.** Let `K(z) = Σ_s P_s z^s = E_{Z/d}(z) mod 2` be the record kernel of the complete section in `F₂[x]/(x+1)^d` (`P_s = (x+1)^{d−2^{v₂(s)}}`,
`P_0 = 1`). Since `P_s P_{s′} = 0` for `0 < s, s′ < d`,
> `(K(z) − 1)(K(w) − 1) = 0`,  i.e.  `K(z)K(w) = K(z) + K(w) − 1`:
the fold digit of the complete section is "one plus a nilpotent", and every quadratic in records linearises. For a base `S = Z/d ∖ Y`, `E_S = K·H_Y`
with `H_Y(z) = Π_{y∈Y}(1 − yz)^{−1}` the complete homogeneous series of the particle monomials `y = x^Y`, so
> `E_S(z)E_S(w) ≡ (K(z) + K(w) − 1)·H_Y(z)H_Y(w)`,  `D_{j,k−1}(S) ≡ M_Y + Σ_{s≥1} P_s c_s`,  `M_Y = [z^j w^k](w−z)H_YH_Y`,  `c_s = [z^j w^k](w−z)(z^s + w^s)H_YH_Y`:
the `s`-th correction to the minor of the hole is the hole minor twisted by the ruler coupling `z^s + w^s`, a polynomial in the particles.

**Two defects, in closed form `[P]`.** For `Y = {0, m}`, `y = x^m`, `g = k − j`, with `(1 + y^L)/(1 + y) = 1 + y + … + y^{L−1}`:
> `M = y^j (1 + y^g)/(1 + y)`;  `c_s = y^{j−s}(1 + y^g)(1 + y^s)/(1 + y)` (`s < j`);  `c_j = (1 + y^j)(1 + y^g)/(1 + y)`;
> `c_s = (y^j + y^{k−s})/(1 + y)` (`j < s < k`, zero at `s = g`);  `c_k = (1 + y^j)/(1 + y)`.
`M` has valuation `p := 2^{v₂(m)}(2^{v₂(g)} − 1)`, and every correction `P_s c_s` has valuation `> p` whenever `p < d` (case analysis on `v₂(s)` against `v₂(g)`,
using `2^{v₂(s)} ≤ d/2` and `2^{v₂(m)+v₂(g)} ≤ d`; the terms `s ≤ j` are deeper by at least `d − 2^{v₂(s)}(1 − 2^{v₂(m)}) ≥ d/2`). Hence
> **Theorem (two defects).** *For every `N` and every section over a two-defect base `{m₀, m₀ + m}`, every window with `p = 2^{v₂(m)}(2^{v₂(k−j)} − 1) < d`
> has depth exactly `p`.* The windows with `p ≥ d` have vanishing fold digit; on the Frobenius base (`v₂(m) = n − 2`) they are exactly `4 | g` (§9.48).
Identity and no-interference checked for all `m, j, k` at `N = 32` and for `m ∈ {1,2,3,8,16,24}` at `N = 64`. This is the fold-digit law of §9.47 now proved up to `d`.

**The carry of two rulers `[P]`.** The `0/1` lift of `P_s` is the comb `C_a = Σ_{q<d/2^a} ζ^{q2^a} = 2/(1 − ζ^{2^a}) = Π_{c=a}^{n−2}(1 + ζ^{2^c})`, `a = v₂(s)`.
With `i = ζ^{d/2}`, `(1 + i)² = 2i`:
> `Q_{ab} := C_aC_b/2 = i · Π_{c=a}^{n−3}(1 + ζ^{2^c}) · Π_{c=b}^{n−3}(1 + ζ^{2^c})`,  so  `Q_{ab} ≡ (x+1)^{d−2^a−2^b}·(1 + (x+1)^{d/2}) (mod 2)`:
**the carry of the product of two rulers is the ruler of the sum**, with the half-carry correction `(x+1)^{d−2^a}` when `2^b = d/2`. Checked for all
`a ≤ b` at `N = 32…256`. Consequently, on the complete section, with the carry digits `b_s` of §9.48 (`e_s = C_{v₂(s)} + 2b_s + 4(…)`),
> `e_s e_{s′} ≡ 2 (Q_{v₂(s)v₂(s′)} + P_s b_{s′} + b_s P_{s′}) (mod 4)`  (`0 < s, s′ < d`):
every quadratic in the records has an explicit second digit, a combination of rulers (`P`, `B`, `Q`) — the carry layer of the record automaton is as
computable as its fold layer. For a base with hole `Y` the same holds after multiplying by the exact series `H_Y(z)H_Y(w)` (for the Frobenius base its
coefficients are `h_l(1, i) ∈ {1, 1+i, i, 0}`, the period-`4` clock with the half-carry `1 + i`).

**The carry layer of the Frobenius base from the calculus `[T]`.** By the flip expansion the single-flip column of the carry layer at `ζ^m` is
`x^m·D^{(2)}(Z/d ∖ {0, d/2, m}) mod 2`, a three-defect fold digit, hence explicit. Ranks by window gap at `N = 32`: `g = 4`: `7` or `9`, `g = 8`: `4` or `5`,
`g = 12`: `7`; no window admits `D ≡ 0 (mod 4)`. At `N = 64` exactly two windows do, `(j, k) = (7, 23)` and `(8, 24)` (gap `16`, rank `6`, all-plus depth
`58 = 2d − 6`): these are the `32 = 16 × 2` consistent cases of the `496`-base run of §9.47, now located. Harness `o026yk`.

**Reading.** The fold layer of the record automaton is linear (the kernel `K` is one plus a nilpotent), which is why layer `1` closed everywhere; the carry
layer is explicit through three families of rulers and the hole series; the question of rung `2` is whether the explicit carry digit of a window minor
can vanish together with its fold digit on a section — at `N = 64` it does, at two windows of the Frobenius base, and the third digit decides there.

**Status.** Two-defect bases: depth law proved below `d`; the carry layer explicit; the two windows at `N = 64` needing the third digit identified. B
untouched. The prize is not proved.

## 10. Status

Everything above is banked with its tag. The theorem is conditional on `(H)`; the attack is unconditional in its `2H(ρ)` form and conjectural in
its `c*(ρ)` form; the regimes of §6 are proved; the limits of §7 are proved. The prize is not proved.

### 9.45 The lifting lemma: every line over `F_p` is a characteristic-0 line or an elimination accident; §4 restated for every line (2026-10-25) `[P]` for the lemma, Theorem 1 and Corollary 2, `[X]` on §4, `[D]` for the readings

**Why.** §4 bounds the model line only (its input 1 is the tube reduction, derived for `f₁ = x^j`). The adversary's line has arbitrary coefficients in
`F_p`, and the strategy note's remark that such a line "lifts to height `≈ p`" lifts its coefficients. The right lift is of the line *as a point of its own
incidence scheme*, which is defined over `Z[ζ_N]`; then the prime enters only through the flatness of that scheme.

**Setting.** `N = 2^ν`, `1 ≤ k < N`, `D = N − k`, margin `a ≥ 2`, `t = D − a`. `O = Z[ζ_N]`, `K = Q(ζ_N)`, `𝔭 ⊂ O` a degree-one prime over `p ≡ 1 (mod N)`,
`O_𝔭` its local ring (a DVR), `F = O/𝔭 = F_p`. Parity check `H ∈ O^{D×N}`, `H_{l,x} = x^l` (`1 ≤ l ≤ D`): for `c = Σ_{i<k} c_i x^i`, `Σ_{x∈μ_N} c(x)x^l = N·c_{N−l} = 0`
because `N − l ≥ k`; `H` has rank `D` over `K` and modulo `𝔭`. For a `t`-set `T ⊂ μ_N` let `σ̃_T(X) = Π_{x∈T}(X − x)` and `K_T ∈ O^{a×D}` the matrix whose row `j`
(`0 ≤ j < a`) holds the coefficients of `X^{1+j}σ̃_T(X)` on `X, …, X^D`. Then `K_T H_T = 0`, the rows are shifts of a monic vector, so `K_T` has rank `a` over `K`
and modulo `𝔭` and its rows span the left kernel of `H_T` in both. For a line `ℓ = (u, w)` over `F`: `s_u = H̄u`, `s_w = H̄w`, `U_T = K̄_T s_u`, `V_T = K̄_T s_w ∈ F^a`.
By Statement 3, `T` is an error set for `γ` iff `U_T + γV_T = 0` and `V_T ≠ 0`. Since `U_T ∧ V_T = Λ²K̄_T(s_u ∧ s_w)`,
> `rank[U_T V_T] ≤ 1  ⟺  Λ²K̄_T · π(ℓ) = 0`,   `π(ℓ) := s_u ∧ s_w ∈ Λ²F^D` (the Plücker vector of the syndrome plane).

If `π(ℓ) = 0` the line has at most one bad challenge (`s_w = 0`: none; `s_u = λs_w`: only `−λ`); assume `π(ℓ) ≠ 0`. Write `𝒯(ℓ) = {T : Λ²K̄_T π(ℓ) = 0}` (error sets,
correlated sets, and sets with `V_T = 0`). For a family `𝒮` of `t`-sets, the **incidence scheme** `𝒳_𝒮 ⊂ P(Λ²O_𝔭^D)` is cut out by the linear forms `Λ²K_T π`
(`T ∈ 𝒮`) and the Plücker quadrics, with ideal `I_𝒮`: its generic fibre `X_𝒮` is the set of lines over `K̄` on which every `T ∈ 𝒮` has rank `≤ 1`, its special
fibre `X̄_𝒮` the same over `F̄`. `𝒳̃_𝒮` is the closure of `X_𝒮` (the largest `O_𝔭`-flat closed subscheme, ideal the saturation `I_𝒮 : 𝔭^∞`), with special
fibre `X̃_𝒮 ⊆ X̄_𝒮`. `Λ₀(N, a; ρ)` is the largest number of distinct bad challenges of a line over `C` (Def. 4.3 over `C`); it is at most `C(N, t)` and is
attained on lines over `Q̄`.

**Lemma (lifting) `[P]`.** Let `ℓ` be a line over `F` with `π(ℓ) ≠ 0` and `𝒮 = 𝒯(ℓ)`.
- **(L)** If `[π(ℓ)] ∈ X̃_𝒮`, there are a finite extension `K′/K`, a prime `𝔓 | 𝔭` of `K′` and a line `ℓ₀` over `K′` with `𝔓`-integral syndromes reducing to
  `(s_u, s_w)`, such that `𝒯(ℓ) ⊆ 𝒯(ℓ₀)`, and every error set of `ℓ` for `γ` is an error set of `ℓ₀` for some `γ₀ ≡ γ (mod 𝔓)`. Hence
  `|Bad(ℓ)| ≤ |Bad(ℓ₀)| ≤ Λ₀(N, a; ρ)`.
- **(E)** Otherwise `[π(ℓ)] ∈ X̄_𝒮 ∖ X̃_𝒮`: some homogeneous `g` with `𝔭^m g ⊆ I_𝒮` (a `𝔭`-torsion element of `O_𝔭[π]/I_𝒮`, an elimination constant) has
  `ḡ(π(ℓ)) ≠ 0`. If no line over `C` has all of `𝒮` of rank `≤ 1`, this says `𝔭` divides the constant `c_𝒮 ∈ O ∖ 0` of the projective Nullstellensatz
  (`c_𝒮·π_{ij}^e ∈ I_𝒮` for every coordinate).

*Proof.* (L) `𝒳̃_𝒮` is flat and of finite type over the DVR `O_𝔭`, so a closed point of its special fibre is the specialization of a point of the generic
fibre over the integral closure of `O_𝔭` in a finite extension `K′` (flatness makes the uniformizer a non-zero-divisor in the local ring at the point,
so some prime of that ring lies over `(0)` with a one-dimensional quotient; its normalization is a DVR dominating `O_𝔭`). Let `P₀ ∈ X_𝒮(K′)` be such a
point. It is decomposable; its syndrome plane `Π₀` meets `O_{K′,𝔓}^D` in a rank-2 lattice whose reduction is the plane with Plücker vector `π(ℓ)`, namely
`span(s_u, s_w)`. Lift `s_u, s_w` to lattice vectors `s₀_u, s₀_w` (a basis, by Nakayama) and let `ℓ₀` be a line on `μ_N` over `K′` with these syndromes (`H`
has full rank). Every `T ∈ 𝒮` has `Λ²K_T P₀ = 0`, so `𝒮 ⊆ 𝒯(ℓ₀)`. If `T` is an error set of `ℓ` for `γ`, then `V_T ≠ 0`, so `V₀_T = K_T s₀_w` has a `𝔓`-unit
coordinate `j`; `rank[U₀_T V₀_T] ≤ 1` with `V₀_T ≠ 0` gives `U₀_T = −γ₀V₀_T`, `γ₀ = −U₀_{T,j}/V₀_{T,j}`, integral and reducing to `γ`. So reduction maps part of
`Bad(ℓ₀)` onto `Bad(ℓ)`. (E) A point of `X̄_𝒮` off `X̃_𝒮` is off the zero set of some homogeneous element of the saturation, and those are the `g` with
`𝔭^m g ⊆ I_𝒮`. If `X_𝒮 = ∅`, the Nullstellensatz over `K` puts a power of every coordinate into `I_𝒮 ⊗ K`; clearing denominators gives `c_𝒮`, and if
`c_𝒮 ∉ 𝔭` the special fibre is empty too. ∎

**Theorem 1 (every line, all but finitely many primes) `[P]`.** For fixed `(N, k, a)` there is a finite set `E(N, k, a)` of primes such that for every
`p ≡ 1 (mod N)` outside it, every line over `F_p` has at most `Λ₀(N, a; ρ)` bad challenges: `Λ_mca(N, a; ρ, F_p) ≤ Λ₀(N, a; ρ)`. Outside a further finite
set, `Λ_mca(N, a; ρ, F_p) ≥ Λ_O(N, a; ρ)`, the maximum over lines defined over `O`.
*Proof.* There are finitely many families `𝒮`. By generic flatness each `𝒳_𝒮`, of finite type over `O`, is flat over `O[1/f_𝒮]` for some `f_𝒮 ≠ 0`; a flat
scheme over `O_𝔭` has no `𝔭`-torsion, so `X̃_𝒮 = X̄_𝒮` when `𝔭 ∤ f_𝒮`, and case (E) never occurs. Let `E` be the primes dividing some `N_{K/Q}(f_𝒮)`. For the
lower bound, a line over `O` keeps each of its error sets modulo `𝔭` unless a coordinate of `V_T` or a difference of two challenge values falls into `𝔭`,
finitely many conditions. ∎

So for a fixed domain the general-line problem at a prime has exactly B's shape: a characteristic-0 extremal problem, now over **all** complex lines, not
only the structured ones, and a finite exceptional set of primes. No line over `F_p` is richer than the richest complex line except at finitely many primes.
`E` is effective (Gröbner bases over `O`) but its size is not usable at a named prime.

**Corollary 2 (pinned lines: where per-line B enters) `[P]`.** Suppose `𝒮 ⊆ 𝒯(ℓ)` **pins** `ℓ`: `[π(ℓ)]` is an isolated point of `X̃_𝒮`. Then the points of
`X_𝒮` specializing to `π(ℓ)` are finitely many, `P₀^{(1)}, …, P₀^{(m)}` (`m` at most the local degree), and every `T ∈ 𝒯(ℓ)` either has rank `≤ 1` on some
lift, or is an **accident at every lift**: `Λ²K_T P₀^{(i)} ≠ 0` and `≡ 0 (mod 𝔓)` for every `i`. Hence `|Bad(ℓ)| ≤ m·Λ₀ + |Acc|`, where `Acc` consists of excess
zeros of finitely many fixed algebraic lines modulo `𝔓` — Statement 5's object, for algebraic lines that need not be defined over `O`. Before pinning
(`X̃_𝒮` positive-dimensional at `π(ℓ)`) an accident is an **excess component of a family**: the incidence divisor of `T` on `X̃_𝒮` acquires modulo `𝔭` a
component through `π(ℓ)` that is not the reduction of a characteristic-0 component.
*Proof.* `X̃_𝒮` is quasi-finite at an isolated point of its special fibre, so finitely many generic points specialize to it. A point of
`X_{𝒮∪{T}}` specializing to `π(ℓ)` is one of those lifts with `T` of rank `≤ 1`; if there is none, `T` is an accident at every lift (`Λ²K̄_T π(ℓ) = 0` is the
reduction of `Λ²K_T P₀^{(i)}`). An error set of rank `≤ 1` on a lift contributes the reduction of one of that lift's challenges, as in (L). ∎

**Reading `[D]`: what heights can and cannot do here.** For a pinned lift `P₀` the accident condition on `T` is that the algebraic integers of
`Λ²K_T P₀` (denominators cleared) lie in `𝔓`. Their size is bounded by the house of `e(T)` (`≤ 2^t`) and the height of `P₀`, which arithmetic Bézout
bounds by the degrees and heights of the pinning equations. For lines pinned by few sets of small height — the structured lines, pull-backs and monomial
pencils — this is the existing height lemma (Statement 5). For a line pinned only by about `2(D − 2)/(a − 1)` unrelated sets, the lift is a Cramer vector
of minors of size about `C(D, 2)`, of height about `C(D, 2)·2t` bits — about `2^{21}` bits at the prize horizon `D = 128`, against `b = 255`. So heights do
not exclude accidents there. That is the precise content of "an arbitrary line lifts to height `≈ p`": the lift exists and is algebraic, but its height is
the height of its pinning configuration.

**Theorem 3 (§4 restated for every line) `[P]` given the hypotheses.** For `RS_k(μ_n)` over `F_p`, `b = log₂ p`, `λ`, suppose
- **(A_C)** at the horizon cells `(N, a)` near the threshold, `Λ₀(N, a; ρ) ≤ 2^{o(N)}·max|𝓕|`, the maximum over the structured (orbit) families — Conjecture A for
  all complex lines;
- **(S₀)** the strong clause in characteristic 0: `Λ₀(n, A; ρ) ≤ poly(n)·max_{N | n} Λ₀(N, ⌈AN/n⌉; ρ)` for the deployed margins `A` near the threshold;
- **(T_p)** transversality at `p`: every line over `F_p` in case (E) of the lemma at those deployed margins has at most `2^{b−λ}` bad challenges (implied by
  `p ∉ E(n, ρn, A)`).

Then every line over `F_p` has `ε(δ) ≤ 2^{−λ}` for `δ ≤ 1 − ρ − c*(ρ)/(2(b − λ)) − O(log b / b)`, and with §4's input 4 and distinctness of the attack values
modulo `p`, `δ*(ρ, b, λ) = 1 − ρ − c*(ρ)/(2(b − λ)) + O(log b / b)`. *Proof.* Case (L) gives `Λ_mca(n, A; F_p) ≤ Λ₀(n, A)` and (T_p) covers case (E); (S₀) and (A_C)
bound `Λ₀` by the structured count, which §4's computation turns into the formula. ∎ `(H)` is not needed. It is the model line's part of (T_p) in a weak form
(accidents allowed at the random rate), and the model line's characteristic-0 count is input 6.

**Where the open core now sits `[D]`.** (A_C) and (S₀) are statements about complex lines only, with no prime in them. The record's tests of A are on lines
over `Q(ζ_N)`, mostly sparse or structured, so (A_C) for arbitrary complex lines is untested; Laurent's theorem applies to every complex line, so the shape
of A (positive-dimensional cosets and sporadic points) is unchanged. (T_p) is the only arithmetic input. Before pinning it is B for incidence schemes of
families; after pinning it is Statement 5 for the lifted algebraic lines. The line-free work (heights, the spectral tower, P′) settles the model line's
families, and the height lemma settles the structured lines. Unstructured lines at a named prime are exactly what no current tool reaches. Experiments
requested: spectral note item 19. The prize is not proved.

**Theorem 1′ (equality on a positive-density set: (A_C) is testable on every line) `[P]`.** A complex line attaining `Λ₀(N, a; ρ)` can be taken over a
number field `K′ ⊇ K`. For every prime `p` that splits completely in `K′`, outside a finite set, `Λ_mca(N, a; ρ, F_p) = Λ₀(N, a; ρ)`: reducing that line at a
degree-one prime of `K′` keeps its error sets and keeps its challenges distinct except at finitely many primes, and Theorem 1 gives the reverse
inequality. These primes have density at least `1/[K′ : Q]` (Chebotarev) and are `≡ 1 (mod N)`. Consequences: (i) an exact maximum over **all** lines at a
large prime `p ≡ 1 (mod N)` is `Λ₀` whenever `p ∉ E` and `p` splits in `K′`; values that agree across several large primes estimate `Λ₀`. So (A_C) can be
tested on every line, not only on the structured lines of the record's tests. (ii) At a named prime `r ∉ E`, `Λ_mca(F_r) ≤ Λ₀`, with equality if an
extremal complex line is defined over a field in which `r` splits. For extremal lines over `K = Q(ζ_N)`, as all structured families are, `r ≡ 1 (mod N)`
suffices. (iii) The general-line content of §192's decomposition `Λ_mca ≤ Σ_s ⌊(t+s)/s⌋·Λ_list(N, a − s) + max|Γ_sep|` is in the separated challenges, whose error
sets form a constant-weight code of Johnson distance `≥ a`. Field-free packing gives only about `C(N, t)/C(t, a − 1)·(t/(N − t))^{a−1}`, about `2^{238}` at
`(256, 3)`, so the separated part is where (T_p) acts. The prize is not proved.
