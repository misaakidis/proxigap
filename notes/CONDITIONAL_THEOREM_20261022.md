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

## 8. Status

Everything above is banked with its tag. The theorem is conditional on `(H)`; the attack is unconditional in its `2H(ρ)` form and conjectural in
its `c*(ρ)` form; the regimes of §6 are proved; the limits of §7 are proved. The prize is not proved.
