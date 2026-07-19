# Monodromy setup for the subgroup moment-curve exponential-sum family

*2026-07-19. Draft of the algebraic-geometry problem that both the higher-energy
and AG lenses reduced the prize regime to (`higher_energy.md`,
`lens_ag_combinatorial.md`): compute the geometric monodromy of the family
`P(ξ) = Σ_{a∈μ_s} e_p(ξ·(a,…,a^w))` and show it is large, which yields the
subgroup Vinogradov main conjecture (V) and closes `w = Θ(s)`. This is a roadmap
with a concrete tractable first case (`w=2`), not a proof.*

## 1. The sum as a twisted family (detect the subgroup)

`μ_s = {a : a^s = 1} ⊂ 𝔾_m(𝔽_p)`, `s | p−1`, index `d = (p−1)/s`. The characters
trivial on `μ_s` are exactly `{ρ^j : j = 0,…,d−1}`, `ρ = χ_1^s` of order `d`
(`χ_1` a generator of `\widehat{𝔽_p^×}`), since `χ_1^m|_{μ_s}=1 ⟺ s | m`. So

  `P(ξ) = \tfrac1d \sum_{j=0}^{d-1} T_j(ξ), \qquad T_j(ξ) = \sum_{a∈𝔾_m(𝔽_p)} ρ^j(a)\, ψ\big(ξ_1 a + ξ_2 a^2 + ⋯ + ξ_w a^w\big).`

Each `T_j` is a **multiplicative-character-twisted exponential sum of the
moment-curve phase** — a Katz-type sum over `𝔾_m`, parametrized by `ξ ∈ 𝔸^w`.

## 2. The sheaf

Fix `j`. `T_j(ξ)` is the trace function of a constructible `ℓ`-adic complex on
`𝔸^w_ξ` obtained by iterated `ℓ`-adic Fourier transform of
`𝓛_{ρ^j} ⊗ 𝓛_{ψ(ξ_2 a^2 + ⋯)}` in the linear variable `ξ_1`, then in `ξ_2,…`.
Equivalently, `T_j = \mathrm{FT}` (in `ξ`) of `j_!(𝓛_{ρ^j})` pushed along the
moment-curve map `a ↦ (a,…,a^w)`. Deligne (Weil II) gives:

- `T_j(ξ)` is **pure of weight `w`** on a dense open `U ⊆ 𝔸^w` (`|T_j(ξ)| ≤ C·p^{w/2}`
  there — this is the term-by-term Weil bound that is `p^{k/2}`-lossy for (V), §5);
- the associated middle-extension sheaf `𝓕_j` is lisse of some rank `r = r(w)` on
  `U`, mixed of weights `≤ w`.

The **normalized** trace `t_j(ξ) = T_j(ξ)/p^{(w-... )/2}` (unitary normalization to
be pinned down; see §4) takes values that, by Deligne's equidistribution theorem,
become equidistributed as `p → ∞` according to the trace measure of the maximal
compact of the **geometric monodromy group** `G = G_{\mathrm{geom}}(𝓕_j) ⊆ GL_r`.

## 3. What (V) needs from the monodromy

The obligation is `R_k = (1/p^w)\sum_ξ |P(ξ)|^{2k} ≤ \mathrm{poly}(s)(D_k + N_k)`,
`D_k` diagonal, `N_k = s^{2k}/p^w`. Expanding `P = \tfrac1d\sum_j T_j` and using
Deligne equidistribution, `\sum_ξ |P(ξ)|^{2k}/p^w` converges (as `p→∞`, `ξ` the
equidistributing variable) to a **moment of the trace** of a random matrix in `G`,
i.e. to `\dim(\text{invariants in } V^{⊗k} ⊗ \bar V^{⊗k})` where `V = \mathrm{std}`.

> **(M) Big-monodromy ⟹ (V).** If `G` is *as large as possible* — a full classical
> group (`GL_r`, `Sp_r`, or `SO_r`) as its autoduality dictates — then the trace
> moments are the "diagonal" ones (no unexpected invariants), which are **exactly**
> the combinatorial `D_k + N_k` we measured. Conversely a small/reducible `G`
> would produce extra invariants = accidental excess in `R_k`. The measured
> tightness `R_k ≈ D_k + N_k` (`higher_energy.md`) is therefore *direct numerical
> evidence that `G` is large.*

So **(V) ⟺ `G_{\mathrm{geom}}` contains the relevant classical group**, uniformly
in `j` and (crucially for `w = Θ(s)`) with control as `w` grows.

## 4. Which Katz criteria apply

The standard toolkit for proving `G` large (Katz, *Gauss Sums, Kloosterman Sums,
and Monodromy Groups* (GKM); *Exponential Sums and Differential Equations* (ESDE);
*Twisted L-functions and Monodromy*; *Convolution and Equidistribution*):

1. **Larsen's alternative + 4th moment.** If the geometric 4th moment
   `M_4 = \lim (1/p^w)\sum_ξ |t_j(ξ)|^4 = 2` (autodual case) or `= 1`, then `G` is
   either finite or contains the full classical group; a separate irreducibility /
   "not finite" argument (large `r`, wild ramification) forces the classical group.
   **This signal is already measured.** With `R_1 = s` (the 2nd moment/diagonal)
   and `R_2 = 2s^2 − s` (proved, diagonal-exact), the normalized geometric 4th
   moment is `R_2/R_1^2 = 2 − 1/s → 2`. **`M_4 = 2` is exactly the Larsen /
   large-monodromy value** (the autodual "GUE-type" moment) — so the family already
   passes the 4th-moment test for big `G`, quantitatively, for every `s`.
2. **Local monodromy at `∞`.** Compute the local monodromy of `𝓕_j` at the
   singularities of the FT (governed by the degree-`w` phase). Total wildness /
   a single break, or a specific Swan conductor, pins `G` via GKM/ESDE (this is how
   Kloosterman `Sp/SL` and hypergeometric monodromies are computed).
3. **Autoduality.** `\overline{P(ξ)} = P(−ξ)`, so the family carries a symmetry
   `ξ ↦ −ξ`; combined with the multiplicative twist `ρ^j` this fixes whether the
   invariant form is symmetric or alternating — i.e. whether `G ⊆ SO` or `Sp`,
   selecting which classical group Larsen's alternative lands on.

## 5. The concrete tractable case: `w = 2` reduces to known sheaves

For `w = 2`, complete the square (`ξ_2 ≠ 0`):
`T_j(ξ_1,ξ_2) = ψ(−ξ_1^2/4ξ_2)\sum_a ρ^j(a)\,ψ(ξ_2(a + ξ_1/2ξ_2)^2)`. The inner sum
is a **multiplicatively-twisted Gauss sum** — a **Salié sum** when `ρ^j` is the
quadratic character, and a Gauss-times-character sum in general — objects whose
sheaves and monodromy Katz computed explicitly (GKM; the Salié/Kloosterman
`SL_2`/`SO_3` story). So:

> **`w = 2` is the entry point.** The `T_j` are (twists of) Gauss/Salié/Kloosterman
> sheaves with *known* geometric monodromy; assembling `P = \tfrac1d\sum_j T_j` and
> reading off that the combined family has large `G` should give **(V) for `w=2`
> as a theorem**, hence the `w=2` list bound at `w = Θ(s)`… wait — `w=2` *is* fixed
> `w`, already a theorem by tilted Halász. The value of the `w=2` monodromy
> computation is therefore as a **template and a check**: it must reproduce the
> known `w=2` closure through the AG route, validating (M) before attacking growing
> `w`, where the sheaf is a genuine higher (Airy/higher-Kloosterman-type) local
> system and no off-the-shelf monodromy exists.

## 6. Honest gaps

- **Growing `w` is the real content.** For fixed `w` the moment/Halász route
  already wins; the AG payoff is only at `w = Θ(s)`, where `r = r(w)` and the
  Swan conductors grow with `w`, and **uniformity of "large `G`" in `w`** is the
  crux. Katz's computations are for fixed sheaves; a `w`-uniform big-monodromy
  statement for this family is not in the literature.
- **The subgroup average over `j`.** `P` is `\tfrac1d\sum_j T_j`, a sum of `d`
  twisted families. Their monodromies must combine without cancellation
  conspiracies; the relevant object may be a single sheaf on `𝔾_m×𝔸^w`
  (`(t,ξ) ↦ \sum_a t^{?}ψ(ξ·v_a)`) whose monodromy controls all `j` at once.
- **Rank/weight bookkeeping.** The exact `r(w)`, the normalizing power of `p`, and
  the middle-extension vs `!`-extension corrections at the FT singular locus need
  to be pinned before Larsen's alternative can be applied cleanly.

## 7. First computation to attempt

Compute `G_{\mathrm{geom}}` for the `w = 2`, `ρ^j` = trivial family
`T_0(ξ_1,ξ_2) = \sum_{a∈𝔾_m} ψ(ξ_1 a + ξ_2 a^2)` explicitly (it is a classical
Gauss-sum sheaf), verify it is large and that its 4th moment reproduces the
measured `R_2 = 2s^2 − s` through Deligne equidistribution — establishing the (M)
template end-to-end in the one case where every ingredient is known. Then add the
`ρ^j` twist, then the `\sum_j`, then increment `w`. Feeds the LIST challenge; the
`w = Θ(s)` uniformity is the open frontier and is where a genuinely new
big-monodromy theorem would be required.
