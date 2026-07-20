# Layer 2: what we know — its nature and its mathematical representations

*2026-07-20. Consolidation of everything the corpus knows about Layer 2 — the
program's single open core at `w=2` — currently scattered across
`layer1_all_k_680.md`, `prove_B2_assemble.md`, `layer2_strategy.md`,
`layer2_route_D_audit.md`, `monodromy_w2_problem.md`, `tannakian_assembly_identify.md`,
`conditioned_Rk_route.md`, `first_class_theorem.md`, `targetE_*`. One statement,
six faces, one obstruction.*

## 0. The one statement

Layer 1 bounds each twist class `F_κ(J;J')` individually (`|F_κ| ≤ C^κ p^{κ−1/2}`,
now unconditional). **Layer 2 is the cancellation of the SUM of those classes** over
the non-paired coset:

> **Layer 2 (`κ`-uniform mixing).** For `μ_s ⊂ 𝔽_p^×`, `s ≈ √p`, `d=(p−1)/s`,
> `\big|\sum_{(J;J')\ \mathrm{non\text{-}paired}} F_κ(J;J')\big| \le C^κ\,
> \mathrm{poly}(s)\,d^{\,2κ−3/2}\,p^{κ−1/2}`
> — square-root cancellation in the coset size, uniformly in `κ ≤ O(s)`.

At `κ=3` this is `|NP| ≤ d^{4−δ}p^{7/2}` — **one factor of `d` past the triangle
bound** `d^5 p^{7/2}` (which Layer 1 alone gives). Given it, `R_3 = (1+o(1))(D_3+N_3)`
and the tilted-Halász assembler delivers the smooth-domain list bound.

## 1. Its nature (what *kind* of statement it is)

1. **A cancellation, not a size bound.** Layer 1 already bounds every term; Layer 2
   says the `~d^{2κ−1}` terms **don't align** — their phases cancel to square-root
   scale. It is a statement about *coherence*, not magnitude.
2. **Genuine mixing, not a classical pattern.** Measured (`layer2_strategy.md §5.5`,
   `monodromy_w2_problem.md`): the phases of `F_3(J;J')` equidistribute on the circle
   (all low harmonics at the `1/√N` level, `d ≤ 62`) and are **not** Gauss-monomial-
   shaped (residual concentration `≤ 0.11` against the natural Gauss-product law). So
   it is random-phase coherence, not an angle rigidity.
3. **Joint independence, not single-sheaf largeness.** `T_0` is rank-1 (abelian), so
   no *single* twist has large monodromy; the cancellation lives in the **interference**
   of the family `{T_j}` — a Fouvry–Kowalski–Michel *joint*-independence statement, not
   a Katz single-sheaf Larsen statement.
4. **A critical-density phenomenon.** It bites only at `s ≈ √p` (`d ≈ √p`), the phase
   transition where the diagonal `D_κ` and annealed `N_κ` cross (`κ=4` balance). For
   `d ≤ p^{1/4}` (`s ≥ p^{3/4}`) the triangle already suffices (`B2_weak`, proved); the
   whole difficulty is the coset growing as `s ↓ √p`.
5. **Equivalent to the additive `O(1)`.** `prove_B2_assemble.md §3.1` [THM]: the
   resonant kernel is supported on matched cosets where the twist sum degenerates to a
   pure counting weight `d^5`, so **`NP` *is* the seed Vinogradov error of `μ_s`**.
   Hence Layer 2 = subgroup Vinogradov = Target E = the additive `max N = O(1)`. The AG
   and additive faces are one open statement.

## 2. Its mathematical representations (the equivalent faces)

**(a) Coset / twist sum.** `F_κ(J;J') = \frac{p−1}{p^2}\sum_{t≠0}\prod_{i≤κ}
T_{j_i}(t)\overline{T_{j'_i}(t)}`, `T_j(t)=\sum_{a∈𝔽_p^×}ρ^j(a)ψ(a+ta^2)`. Layer 2 =
`√`-cancellation of `\sum_{\rm coset} F_κ`.

**(b) Coset-sum vector (the Fourier-dual face).** `\sum_j e(mj/d)T_j = d\,W_m`,
`W_m(t)=\sum_{a:\,ρ(a)=e(−m/d)}ψ(a+ta^2)` — the twist index `j` and coset index `m` are
**Fourier-dual** (`layer2_strategy.md §2`, exact). Layer 2 = joint equidistribution of
the vector `W(t)=(W_0,…,W_{d−1})` as `t` runs, uniform in `d`.

**(c) Tannakian / Mellin (the AG face).** On the dense line `T_J(t)=\prod_i T_{j_i}(1,t)`
is the trace of `\mathcal G_J = \mathcal F_{j_1}⊗\mathcal F_{j_2}⊗\mathcal F_{j_3}` on
`𝔾_m`; `\mathrm{Mellin}(T_J)=C3_J=M_{j_1}\circledast M_{j_2}\circledast M_{j_3}`,
`M_j(χ)=g(ρ^jχ^2)g(\overlineχ)` (verified). Then `\sum_t T_J\overline{T_{J'}} =
\langle C3_J,C3_{J'}\rangle/\mathrm{const}` (Plancherel). Layer 2 = **Tannakian
orthogonality of distinct `\mathcal G_J`** / Katz Convolution-and-Equidistribution
for the tensor family — near-orthogonality of the triple convolutions `C3_J`.

**(d) FKM sums-of-products.** The error is `\sum_ξ \prod_i W(η, j_iξ)` at *correlated*
frequencies, `W(η,ν)=\sum_{r∈μ_s}e_p(ηr^2+νr)` (`conditioned_Rk_route.md §7`). FKM
Prop. 1.1 shape — but the `H^2_c`-vanishing hypothesis **fails in "tier 2"** (when
`j_1/j_2 ∈ μ_s`), by `p^{1/4}`: the subgroup symmetry is a trivial quotient (§9).

**(e) Cohomological / point-counting.** `R_κ = \#V_κ(𝔽_p)`, `V_κ` the subgroup-restricted
matching variety `\{p_1(a)=p_1(b),\,p_2(a)=p_2(b),\,a_i^s=b_i^s=1\}`. Layer 2 = no
accidental top-dimensional component beyond diagonal `D_κ` + annealed `N_κ` (Deligne
scale). Equivalently the Jacobi-sum expansion of the diagonal system (exponents `d,2d`)
has no resonant conspiracy (lit sweep #14).

**(f) NP / coherence-exponent.** `|NP| ≤ d^{α}p^{7/2}`: triangle `α=5`, Layer 2 target
`α=4`, random-phase `α=5/2`. Layer 2 = pushing `α` from `5` to `4` (one factor of `d`).

## 3. What is proved, measured, open

**Proved:**
- Layer 1 per-class `|F_κ| ≤ C^κ p^{κ−1/2}`, `d`-uniform (`A0(1)–(5)` + FKM Prop 1.1
  + Goursat–Kolchin–Ribet, all unconditional).
- `B2_weak`: `R_κ=(1+o(1))(D_κ+N_κ)` for `d ≤ p^{1/4−ε}` (triangle; the *large*-`s`
  regime, complementary to the prize).
- `NP` = seed Vinogradov error of `μ_s` (`prove_B2_assemble §3.1`) — a theorem, not a
  framing.
- **One class, `κ=3`, `d=4`**: near-orthogonality proved (`first_class_theorem.md`,
  rank-one sector, Hasse–Davenport duplication + spectral C–S + fixed-dim Weil II).
- **One rank-2 class**, `p≡5 (8)`: `\sum_t T_1^2\overline{T_2} = −g(ρ)^2g(η)` exactly
  (`rank2_cone_vanishing.md`, Theorem D).

**Measured:**
- Phases equidistribute (`1/√N`), not Gauss-monomial (`d ≤ 62`).
- `KEY = |NP|/(d^4 p^{7/2}) = O(1)`, no margin (`δ=0` boundary; `NP` sign flips) — the
  cancellation is *exactly* at the needed threshold, no slack.
- `(V)` is tight (`targetE_premise_audit.md`): the true `R_3 − D_3 ∼ N_3 ∼ s^2`, so
  Layer 2 targets a *true* statement.

**Open:**
- **Uniformity in `d`** at the prize `d ≈ √p` — the sole obligation. Per-class is
  `d`-uniform (Layer 1); the *sum's* cancellation uniform in `d` is not proved.
- Routes closed: Route A (coset averaging supplies no `d`) refuted; Route C (joint law
  of `W(t)`) is Door A, circular; Route D (is the `d` real?) — yes, method-side.

## 4. The one obstruction, seen from both faces

Both faces stall on the **subgroup structure at critical density**, and it is the
*same* obstruction:

| face | tool | how the subgroup blocks it |
|---|---|---|
| additive | Stepanov / Corvaja–Zannier | density-blind: ceils at `s^{2/3}` (`→ s^{11/3}`) |
| AG / monodromy (twist route) | FKM Prop. 1.1 + GKR | Layer 1 **clean** (A0(5)); only the **coset mixing** is open — *not* tier-2 |

*(**Correction, `tier2_trace_through_NP.md`:** an earlier version of this row said the
AG face suffers `H^2_c≠0` in "tier 2". That was the **conditioned / `W(η,·)` route**, a
different sheaf family; the **twist route** that defines `NP` has `⟨T_j,T_{j'}⟩ =
p^{3/2}` uniformly — no tier-2 — and the conditioned route's tier-2 cancels in
aggregate anyway. Layer 2 has **no independent tier-2 wall** on either face; its sole
open content is the coset mixing.)*

The full-group analogue (`\sum_{r∈𝔽_p^×}`) obeys the additive bound sharply; **the
subgroup is the culprit on both sides — through the density (additive) and the coset
mixing (AG), which are the same statement**. That is the precise content of "Layer 2 is hard": the
multiplicative subgroup, at index `d ≈ √p`, is exactly rigid enough to defeat the
generic tool (Stepanov / FKM) yet — measured — still additively/monodromically generic
(`max N=O(1)`, phases equidistribute). Layer 2 is the statement that *this genericity
holds*; both standard tools are one step short of certifying it, in the same place.

## 5. One-line summary

> **Layer 2 is the single statement that the twist family `{T_j}` (equivalently the
> coset-sum vector `W(t)`, equivalently the tensor sheaves `\mathcal G_J`, equivalently
> the subgroup Vinogradov count `R_κ`) is *jointly generic* — its per-class values
> cancel to square-root scale across the `d`-coset, uniformly in `d ≈ √p`.** It is a
> critical-density joint-equidistribution / big-monodromy statement, measured true,
> equivalent to the additive `O(1)`, and obstructed on both faces by the subgroup
> symmetry — the atom the whole `w=2` prize reduces to.
