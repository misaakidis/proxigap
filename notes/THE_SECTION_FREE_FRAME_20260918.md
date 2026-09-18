# The section-free frame — the general-line problem (B), stated for every line at once

*2026-09-18. Harness `experiments/ns1006a_section_free_frame.py` (`PASS A1–A6`, ~1 min, numpy, exact in
`𝔽_{12289}`, `n = 16`). Status tags as in `AGENTS.md`. This note works on the input that
`notes/THE_STATEMENT_20260918.md` §0 and `THE_PROOF.md` open item 3 call **(B)**: a bound on
`|Cert_a(ℓ)|` that holds for **every** line, not only the cyclotomic ones. It proves two small lemmas,
re-reads one banked retraction, and states the conjecture in the form the data supports.
**Nothing here proves (B), `(K1)`, `(K2)` or the prize.***

---

## 1. The necessary-and-sufficient problem, with no cyclotomy in it `[P]`

`n = 2^m`, `𝒞 = RS[𝔽, μ_n, k]`, `N = n − k`, rung `a`, `t = N − a`. Send a word to its syndrome
`s ∈ 𝔽^N` and write `ε_τ = (τ^i)_{i<N}` — the `n` points of the moment curve at the domain. For
`T ⊂ μ_n`, `|T| = t`, put `W_T = span\{ε_τ : τ ∈ T\}` (dimension `t`, codimension `a`; any `N` of
the `ε_τ` are independent). Then, unpacking [ABF26] Def 4.3 and nothing else,

> **`ε_mca(𝒞, 1−ρ−a/n)·|𝔽| = \max_{ℓ = \{u+γw\}} \#\{γ : ∃T,\ u+γw ∈ W_T,\ ℓ ⊄ W_T\}`.**

This is `(E0)`. The prize is *how many points of a line can lie on the `t`-secant planes of `μ_n` on
the moment curve*. Dually `W_T^⊥ = L_T(X)·𝔽[X]_{<a}` (`L_T` the locator), so `T` pierces at `γ` iff
`E_T(X)·(u(X)+γw(X))` has a coefficient gap of length `a` at `[t, N)`; a cyclotomic line is the case
where `u, w` are monomials and the gap sits in `E_T` itself. `(K1)` lives only in that case.

## 2. Lemma 1 — separation `[P]`

> Let `(T,γ)`, `(T',γ')` pierce `ℓ` with `γ ≠ γ'` and `|T ∪ T'| ≤ N − 1` (equivalently
> `|T ∖ T'| < a`). Then `u, w ∈ W_R`, `R = T ∪ T'`.

*Proof.* `u+γw ∈ W_T ⊂ W_R` and `u+γ'w ∈ W_{T'} ⊂ W_R`; subtract. ∎

**Corollary (the sparse component).** If `ℓ ⊂ W_R` with `R` minimal, `t < |R| ≤ N−1`, write
`u = Σ_R u_τε_τ`, `w = Σ_R w_τε_τ` (unique). Every piercing `(T,γ)` with `|T ∪ R| ≤ N` has
`u+γw ∈ W_{T∩R}`, so the level set `R_γ = \{τ : u_τ + γw_τ = 0\}` has `|R_γ| ≥ |R| − t`; level sets are
disjoint, hence **at most `|R|/(|R|−t) ≤ t+1` such certificates** — the classical `O(n)/|𝔽|` term,
recovered beyond the unique-decoding radius for the lines where it applies. *(Piercing sets with
`|T ∪ R| > N` are not covered by this corollary.)* Harness A2, A4.

So on a line that is **not** sparse — e.g. any line with a monomial syndrome, since `δ_0 ∉ W_R` for
every `|R| ≤ N−1` — **any two piercing sets with distinct certificates are far: `|T ∖ T'| ≥ a`.**

## 3. Lemma 2 — three far conditions are independent `[P]`

The conditions "`(T_i,γ_i)` pierces" are `(u,w) ⊥ L_{T_i}(X)(1+γ_iZ)·𝔽[X]_{<a}` in `𝔽[X]_{<N} ⊗ 𝔽^2`.
A dependency is a pair of syzygies `Σc_iL_{T_i} = 0 = Σγ_ic_iL_{T_i}`, `\deg c_i < a`. Eliminating one
index from a three-term dependency leaves `(γ_1−γ_3)c_1L_1 = −(γ_2−γ_3)c_2L_2`, so
`L_{T_2∖T_1} \mid c_1`, impossible when `|T_2∖T_1| ≥ a`. Hence **any three pairwise-far piercing
conditions have full rank `3a`**, and a four-term dependency forces `|(T_j ∩ T_k) ∖ T_i| < a` on every
triple. Dependencies among far conditions are therefore sunflower-shaped at scale `a` — which is
what a family of unions of `μ_M`-cosets, `M ≥ a`, with a common kernel looks like.

## 4. The free budget, and B130's retraction re-read `[M]` + `[D]`

A line has `2N − 2` essential parameters and each piercing set costs `a` linear conditions once its
certificate is named, so `m_0 = ⌊(2N−2)/a⌋` **arbitrary** far sets can be pierced by solving a linear
system. Measured (A3): through `m_0` random pairwise-far sets the designed line carries **exactly**
`m_0` certificates — `40/40` at `(n,k,a) = (16,8,3)`, `24/25` at `(16,4,4)` — no bonus. Through two
**close** sets it carries up to `4` more, and every one of them is a level set of the `R`-sparse line
of §2 (A4). At `(16,8,3)` that gives `8` certificates against the best monomial pair's `4` (A1).

`[D]` This is the mechanism behind `CHAIN.md` B130's retraction of extremality ("the coordinate
section is not always maximal", `(16,4,4)`: `9 >` the coordinate count). The excess is the **free +
sparse component**, of size `≤ m_0 + t + 1 = O(n)`. It is *additive*, and at the prize
(`N = 2^{19}`, `a = 8193`) it is `≈ 128 + 2^{19}` against a budget of `2^{126.857}`. So the honest form
of (B) is not extremality of the coordinate section but

> ### (B⁺) `|Cert_a(ℓ)| ≤ \mathrm{cen}(n,N,a) + O(n) + \binom nt/|𝔽|^{a−1}` for every line `ℓ`, `[C]`
> with `cen` the coset census of `THE_COMPLETE_CHAIN.md` §3, the `O(n)` being §2's sparse component
> plus §4's free budget, and the last term the expected number of accidental piercings (the Elias
> term; `≪ 1` at the prize).

`[M]` The Elias term is real and must be priced: at `(32,24,2)`, `p = 12289`, far-designed lines carry
`65–88` certificates, all accident (`\binom{32}{6}/p = 74`); at `p = 1179649` the same lines carry
`7–13 ≤ m_0 + t + 1 = 14`, while the best monomial pair carries `520` at both primes.

Both B130 counterexample points are consistent with (B⁺); neither tests it, because at `n = 16` the
census is smaller than the additive term.

## 5. The fold, for every line: a qubit per site `[P]` for the identities, `[D]` for the reading

Split syndrome indices by parity: `𝔽^N = 𝔽^{N/2} ⊗ 𝔽^2` and **`ε_τ = ε'_{τ^2} ⊗ (1, τ)`**; iterating,
`ε_τ = ε^{(r)}_{τ^{2^r}} ⊗ (1,τ^{2^{r−1}}) ⊗ ⋯ ⊗ (1,τ)` — the moment vectors of a smooth domain are
**product states**, the Fourier basis of `r` qubits with qubit `b` on the equator at angle `2^bθ`.
This is the one place the hypothesis "smooth" enters the general-line problem. Consequences:

- `RS[μ_n,k] ≅ RS[μ_{n/2},k/2]^{≡2}` as codes over the site alphabet `𝔽^2`, and by [Jo26] (LANDING
  Thm 4.7) interleaving is free for MCA **in the site metric**.
- A point error at `τ` over the site `y = τ^2` is a site error `e_y ∈ 𝔽^2` on the cone
  **`Q_y(e) = e_1^2 − y\,e_0^2 = 0`**; the cone's two lines are the two lifts `±τ`, a full site error
  costs `2`. *The whole difference between the point metric and the site metric is this quadric.*
- A pair-free `T` is `t` isotropic site errors: twice the site radius, which is beyond the folded
  code's capacity as soon as `δ > (1−ρ)/2`. So the site-metric theorem alone stops at unique
  decoding, and any proof of (B⁺) must use the cone. For sets with `b ≥ (t−a)/2` antipodal pairs
  and a parity-homogeneous line, the odd component forces the unpaired coefficients to vanish and the
  problem descends exactly to `(n/2, N/2, ≥ a/2)`.
- `Q_y` is the relative norm form of `𝔽(√y)/𝔽`: split over `𝔽 ⊇ μ_n`, **anisotropic over `ℚ(ζ_{n/2})`**
  (NS1003 §37's `P^2 − ξQ^2`). Over the cyclotomic field a site has no isotropic vectors at all; they
  appear only after the split prime is chosen. That is the geometric reason the `\barℚ` face and the
  named-prime face of the campaign are different problems.

Dictionary, for orientation only: clock operator `Z_n = ⊗_b \mathrm{diag}(1, ω^{2^b})` is a product,
the shift `X_n` is the ripple-carry adder and is not; `W_T` is a spectral subspace of the
*truncated* shift; `THE_BOOLEAN_CHART.md` §1's "two group laws agree only at `h`" is
`X_n^{h} = X ⊗ 1 ⊗ ⋯ ⊗ 1`.

## 5½. The mechanism: the window against the period `[P]` for the identity, `[T]` for the table

`T` pierces `ℓ` iff the `a` window shifts `X^rL_T`, `r < a`, all kill `u+γw`. If `T` is `μ_M`-periodic
then `L_T = \hat L(X^M)`, and in `𝔽^N = 𝔽^{N/M} ⊗ 𝔽^M` the shift `X^r` moves `\hat L` to tensor slot `r`.
So for a line supported in slot `0`,

> **`a ≤ M`: the `a` conditions collapse to one, at rung `1` of the folded code `(n/M, N/M)` — and
> rung `1` has no piercing condition at all.** Every `\hat T` pierces; the certificate is a ratio of
> two linear forms in `e(\hat T)`; its number of values is a Lam–Leung count. In general the rung
> folds as `a ↦ ⌈a/M⌉`.

That is the whole attack, the dyadic staircase (the census is constant for `a ∈ (M/2, M]`), and the
answer point `a^* − 1 = M^*` in one sentence: *`δ^*` is where the largest fold whose rung-`1` count
still beats the budget runs out of window.* Best monomial pair against the folded rung-`1` count
(`p = 1179649`; scratch `foldlaw.py`, not yet a harness):

| `(n,N,a)` | `(16,8,2)` | `(16,8,3)` | `(16,8,4)` | `(32,8,3)` | `(32,8,4)` | `(16,12,3)` | `(16,12,4)` | `(32,8,2)` |
|---|---|---|---|---|---|---|---|---|
| direct | 40 | 4 | 4 | 8 | 8 | **16** | **16** | **520** |
| folded, `M = 2^{⌈\log_2a⌉}` | 40 | 4 | 4 | 8 | 8 | 5 | 5 | 464 |

Exact in five cases. In the other three the winning sets are *periodic ⊔ free*:
`E_T = E_F·\hat E(X^{M'})` with `M' > M` and `|F| ≤ M' − a` free points, which spend the window's slack
and multiply the certificate's values. So the law is a maximum over `M' ≥ a` and the remainder
`|F| = t \bmod M'`, not the single fold `M`. (Not checked against `cen(h,s)`'s parameters here.)

**Safety is then one sentence too:** *no line collapses the `a` window conditions of a family of
non-periodic sets.* Dually (partial fractions in the challenge): a dependency among the conditions
of `(T_i,γ_i)_{i∈I}` is a polynomial `Φ(X,Z)`, `\deg_X < N`, `\deg_Z ≤ |I| − 3`, vanishing on the
incidence set `⋃_i T_i × \{γ_i\}` — `t|I|` conditions on `N(|I|−2)` coefficients, overdetermined
exactly when `|I| > 2N/a`. Rigidity is the statement that such a `Φ` exists for a far family only
when the `T_i` share a period. For monomial lines this is the two-proportional-windows form of
`E_T`, whose one-window case is the gap and whose base case is `(K1)`.

## 5⅝. `[X]` The monomial pair is not the census — and the mechanism that beats it `[T]`

A search over `3780` sparse lines at `(n,k,a) = (32,24,2)`, `p = 1179649` (scratch `n32b.py`) found
**`26 245` distinct certificates on `28 301` piercing sets**, against `520` for the best monomial
pair. Every table entry in §5½ and A1 of the harness is a **monomial-pair** maximum, *not* the census;
(B⁺)'s `cen` must be the maximum over structured lines, as `THE_COMPLETE_CHAIN.md`'s two-term line
already is. The winning lines are `u = αδ_0`, `w = βδ_1 + β'δ_7` (and mirrors). The two window
conditions read `γ(βe_6 + β') = 0` and `αe_6 + γβe_5 = 0`, i.e.

> **`e_t(T) = −β'/β`, and then `γ = −αe_t/(βe_{t−1})`.**

`e_t(T) = ∏_{τ∈T}τ` lies in `μ_n`: it takes `n` values, not `p`. With `−β'/β ∈ μ_{32}` the condition
holds for `\binom{32}{6}/32 = 28\,318` sets (measured `28 301`), so **a window condition placed on the
top coefficient costs `\log_2 n` bits instead of `\log_2|𝔽|`**, and the certificate `∝ 1/e_{t−1}` is
almost injective on what survives.

`[D]` This is the general law behind both mechanisms. *The price of a window condition is the
logarithm of the number of values its functional takes on the locator family it is tested on* — not
`\log|𝔽|`. Zero for a periodic family against a slot-`0` line (§5½: the functional is identically
`0`); `\log n` for the top coefficient (a norm, valued in `μ_n`); at most `(n̂/2)\log_23` for `e_1` on a
folded domain of `n̂` points (Lam–Leung); `\log|𝔽|` only for a functional with no structure. A line
is dangerous exactly when it buys its `a − 1` conditions cheaply, and the prize's crossing sits at the
folded conductor `n̂ ≈ \log_2|𝔽|`, where *every* functional on the `2^{n̂}` folded sets is cheap
because there are no more than `≈ |𝔽|` sets to separate. Rigidity, restated: **a functional that is
not one of the structured ones (slot-orthogonal, norm, low-degree symmetric on a small folded domain)
takes `≈ \min(|𝔽|, \#\text{family})` values on every far family.** That is an anti-concentration
statement for linear forms on locators, and it is the form in which `(K2)` and (B) are one problem.

## 5⅞. The horizon: where the open problem is visible `[T]` at `n = 16`, `[C]` for the reading

Smallest instance in which a line buys **two** conditions and neither is free: `(n,k,a) = (16,8,3)`,
`t = 5`, `p = 1179649`. Best of `62 204` sparse lines (scratch `horizon.py`, `refl.py`):
`u = ω^5δ_1 + δ_6`, `w = ω^{15}δ_3 + ω^{14}δ_4` — **`20` certificates on `23` piercing sets**, against `4`
for the best monomial pair, an additive allowance of `10`, and an Elias term of `3·10^{−9}`. All `23`
sets have `∏T = ω^{11}`; `21` are **reflective about the one axis `r = 14`** (`r − T = T`); the other two
are `\{0,4,8,12\} ∪ \{3\}` and `\{2,6,10,14\} ∪ \{11\}` — a full `μ_4`-coset plus one free point.

So at the horizon every piercing set is bought with one of **three** currencies, and they are the
isometries of the domain plus its determinant:

| currency | symmetry of `T` | linear relation on the locator | price of a condition |
|---|---|---|---|
| period | rotation by `μ_M` (`σ`) | `e_j = 0` for `M ∤ j` | `0` |
| reflection | `τ ↦ ρ/τ` (`κ`) | `e_{t−j} = e_t ρ^{−j} e_j` | `0` for every condition pairing `j` with `t−j` |
| norm | — | `e_t ∈ μ_n` | `\log_2 n` |

`σ` and `κ` are the two involutions of `notes/CM_BLINDNESS_20260917.md`: there they obstruct a proof of
`(K1)`; here they are the two free sources of piercing sets. **The open problem is the claim that
there is no fourth currency**: *a piercing family larger than the additive terms consists of sets
invariant under a dihedral subgroup of `μ_n ⋊ ⟨κ⟩` (up to a free remainder inside the window's slack),
cut by norm conditions.* At `n = 16` nothing else appears in any line searched; that is a search, not
a proof, and `n = 16` is too small to contain the corner configurations of `(K1)`.

## 5⁹⁄₁₀. Which framework sees the whole problem — and the one core statement `[D]`

**Attribution first.** §5⅞'s three currencies are not new as a list: `GEOMETRIC_PRIZE.md:632-636` and
`notes/PRIZE_PROOF_ROUND278_20260818.md:95-100` already place the problem on `\mathrm{Sym}^t(𝔾_m)`, call
the list "a codimension-`a` flat's torsion points", and classify the positive-dimensional torsion
cosets as **character fibres** (`e_t`, the only `S_t`-invariant character — my "norm") and **degree-2
isogeny / Möbius pullbacks** (`1 + n` of them — my "period" and "reflection"). What §5⅞ adds is that
the same three, and nothing else, appear on a **non-coordinate** line; R278's classification is for
coordinate flats, and the briefing's §7(E) records that its exhaustion is asserted, not proved.

Three existing frameworks each see the whole object. None has a technique at the required sharpness.

| framework | what it sees | why its technique stops |
|---|---|---|
| **Manin–Mumford / unlikely intersections** on `𝔾_m^t → \mathrm{Sym}^t` (Laurent; uniform versions) | piercing sets = torsion points of the pencil variety `X_ℓ`; currencies = torsion cosets inside `X_ℓ`; the free budget = isolated torsion points. **Qualitatively this is the theorem "no fourth currency".** | (i) its strength is order `→ ∞` at fixed dimension; here the dimension `t ≍ n` *is* the order — high-dimensional, low-order torsion. (ii) a general line is defined over a field that already contains `μ_n`, so torsion points have **trivial Galois orbits over the field of definition**: the Galois/height engine has nothing to act on (for monomial lines it does — that is the butterfly). (iii) uniform bounds are towers in `t`. |
| **Higher-order MDS / GM-MDS** (Brakensiek–Gopi–Makam; the engine behind random-domain capacity) | list size and MCA = whether the spans `W_{T_1},…,W_{T_ℓ}` meet in generic dimension; §3's Lemma 2 is its `ℓ = 3` case; the currencies are exactly `μ_n`'s failures of `MDS(ℓ)` | proofs need generic evaluation points; `bridging_lemma.md:985` already logs "[NOT FOUND] any transfer … to a structured domain". |
| **Anti-concentration** (Littlewood–Offord and its inverse theorems) | at folded rung `1` the certificate is `e_1(\hat T)`, a linear form on the cube: the census is a distinct-subset-sum count, and `(K2)` is *inverse Littlewood–Offord in `𝔽_p` for the multiset `μ_{n̂}`* (concentration `⟺` a short vector of the ideal lattice) | for `e_j`, `j ≥ 2`, the forms are degree-`j` polynomials on the slice; polynomial Littlewood–Offord gives `n^{−1/2}`-type savings, not `|𝔽|^{−1}`. |

**The core statement that covers every case.** Let `𝓛_{n,t} = \{e(T)\} ⊂ ℙ^t`.

> ### (CORE) *The locator set is in general position with respect to Hankel pencils, modulo its torsion cosets.*
> For every line `ℓ` and rung `a`: the piercing sets lie in `O(1)` families, each the `n`-torsion of a
> torsion coset of one of the three types inside `X_ℓ`, plus at most `\mathrm{poly}(n)` isolated sets;
> and modulo the split prime, at most `≈ \#\text{family}/|𝔽|^{a−1}` further sets per family.

Its specialisations are the campaign's named opens: **`(K1)`** = (CORE) for a coordinate hyperplane and
`0`-dimensional cosets (no isolated pair-free torsion point on `e_j = 0`); **exhaustion of R278's
coset list** = (CORE)'s structural half on coordinate flats; **(B)** = the same on pencil scrolls;
**`(K2)`/TIV** = the mod-`p` clause at folded rung `1`; the **free budget** of §4 = the isolated sets.
(CORE) has two halves of different nature: a *finite algebraic classification* (which torsion cosets
make `\mathrm{rank}[Ue\,|\,We] ≤ 1` identically — by Lam–Leung applied fibrewise this is a graded
antipodal-matching problem, of which `(K1)` is the ungraded case), and a *uniform polynomial bound on
isolated points*, for which no framework above has a tool. The second half is the mathematics that
does not exist yet: **Manin–Mumford in the regime dimension `≍` order, uniform over a field that
contains the torsion.**

## 5¹⁹⁄₂₀. Three pictures of `(K1)`: stars, matchings, spin functions `[P]` identities, `[D]` readings

Grep over `*.md` before writing: `hafnian`, `Schur Q`, `Hall–Littlewood`, `stellar` — `0` files each;
`Dicke` — `1` (unrelated); `Majorana` — `7` (Kitaev-chain sense only).

**(a) Stars.** `E_T(Y) = ∏(1 + x_tY)` is the **Majorana polynomial** of the symmetric `|T|`-qubit state
obtained by symmetrising `⊗_t(|0⟩ + x_t|1⟩)`: its stars are `T` on the equator, and
`e_j(T) = \binom{|T|}{j}^{1/2}⟨D_j|ψ_T⟩` is the amplitude on the Dicke state. `(K1)` reads *a constellation
of distinct dyadic equatorial stars with no antipodal pair has full Dicke support.* Two antipodal
stars are orthogonal qubits, whose symmetrisation has no one-excitation component. §5⅞'s three
currencies are the constellation's point group: `C_M` about the axis (selection rule `M \mid j`), an
in-plane `C_2` (`c_{n−j} ∝ c_j`), and the total `J_z` phase (the norm). The language is exact; it is
not a proof, because for non-dyadic angles accidental zeros of Dicke amplitudes exist.

**(b) Matchings.** `J!\,e_J(T) = \mathrm{haf}[x_a + x_b] = e^{iσ(T)/2}\,\mathrm{haf}[2\cos\tfrac{θ_a−θ_b}{2}]` for
`|T| = 2J` — the centre-of-gravity phase factors out of *every* perfect matching, leaving a real
signed matching sum on `K_{2J}`. No edge vanishes `⟺` `T` is pair-free. If `T` lies in an open
half-circle every edge is positive and `e_J ≠ 0` with no arithmetic (the matching form of the Grace
half-plane fact); the sign is frustrated exactly on triangles that contain the origin. It is **not**
a Pfaffian: at `J = 2` the sign pattern is `(+,+,−)` with the minus on a non-crossing matching, so
there is no determinant shortcut. Useful as a statement of where cancellation can live; not an
engine.

**(c) Spin functions — the unexplored one.** Schur's Pfaffian identity
> `\mathrm{Pf}\Big[\frac{x_a − x_b}{x_a + x_b}\Big] = ∏_{a<b}\frac{x_a − x_b}{x_a + x_b}`
is finite and nonzero **exactly** on the locus "distinct and pair-free" — both hypotheses of `(K1)` in
one identity — and every entry `i\tan\frac{π(t_a−t_b)}{2h}` is a **`2`-adic unit** there
(`v(x_a−x_b) = v(x_a+x_b) = 2^{v_2(t_a−t_b)}`). It is the denominator of Nimmo's Pfaffian formula for
**Schur `Q`-functions**, the spin analogue of the bialternant `s_λ = \det/\det` in which `(K1)` is
"Chebotarev". `Q`-functions are precisely the symmetric functions with the cancellation property
`f(x, −x, \text{rest}) = f(\text{rest})`: the ring in which the antipodal relation — by Lam–Leung the
only relation — has been quotiented out. The decomposition is exact:
> `E_T(Y)^2 = E_V(−Y^2)·G_T(Y)`, `G_T = ∏_t\frac{1+x_tY}{1−x_tY} = Σ_k q_k(T)Y^k`,
fold-only factor times spin factor, with `q_k(T) = 2Σ_t c_t x_t^k`, `c_t = ∏_{s≠t}\frac{x_t+x_s}{x_t−x_s}` units.
For odd `p` the same role is played by **Hall–Littlewood functions at `t = ζ_p`**, whose cancellation is
a full `μ_p`-coset and whose fold is a plethysm with `p_p` (Lascoux–Leclerc–Thibon) — so this passes
the briefing's acceptance test: it knows the conductor is a prime power and is uniform in `p`.
`[T]` It is *not* a nonvanishing theorem as it stands: `q_k(T) = 0` occurs on pair-free sets at
`k ≡ 0` modulo the period (scratch `qfun.py`: `16/208`, `1024/32928`, `888/128000` at `h = 4, 8, 16`), so
a naive "spin Chebotarev" is false. Untested: whether the tie at the residue field `𝔽_2`, which
blocks every `e_j` argument, is broken in the `Q`-basis, where the natural integral form is
`Q_λ = 2^{ℓ(λ)}P_λ` and the powers of `2` are explicit.

## 5³⁹⁄₄₀. Winding, centre of mass, and two leads closed `[P]` identities, `[X]` for the leads

**Winding is the Adams operation; the centres of mass are ghost components.** Wind the circle `k`
times: `x ↦ x^k`. The centre of mass of the wound set is `p_k(T) = Σ_t x_t^k`, and
`\log E_T(Y) = Σ_k (−1)^{k−1}p_k(T)Y^k/k`. Odd windings send antipodal pairs to antipodal pairs, so they
are blind to pairs; even windings are the fold. For `k` odd, `p_k = σ_k(p_1)` is a Galois conjugate of
the **one** number `c_0 = Σ_t x_t`, and in general `p_{2^s·\text{odd}} = σ_{\text{odd}}(c_s)` with
`c_s = Σ_t x_t^{2^s}` the centre of mass of the `s`-th fold. So

> **`E_T` is the exponential of the tower of centres of mass `(c_0, c_1, …, c_{k+1})`,** `c_0` carrying
> the signs, `c_s` (`s ≥ 1`) sign-free, `c_k = \#\text{even} − \#\text{odd}`, `c_{k+1} = |T|`, with
> denominators `2^s` at level `s` — the ghost components of a Witt vector; §5¹⁹⁄₂₀(c)'s split
> `E_T^2 = E_V(−Y^2)·G_T` is "even windings × odd windings".

In the representation ring `R(ℤ/2h) = ℤ[z]/(z^{2h}−1)`, `E_T = λ_Y(ρ_T)` with `ρ_T = ⊕χ_t`, winding `= ψ^k`,
and `(K1)` reads: **if `\mathrm{Res}_{H'}ρ_T` is multiplicity-free (`H'` the index-`2` subgroup) then
`Λ^jρ_T` is not induced from `H'`.** For the general line, a syndrome entry `s_i` *is* the winding-`i`
centre of mass of the weighted error; the code hides windings `< k`, a `μ_M`-comb has zero centre of
mass unless `M \mid i`, and that is §5½'s window-against-period.

**`[X]` The `Q`-function lead of §5¹⁹⁄₂₀(c) is the section ladder.** Flipping `R ⊂ T` gives
`E_{T_ε} = E_{T_+}·G_R(−Y)`, i.e. `e_j(T_ε) = Σ_k(−1)^kq_k(R)e_{j−k}(T_+)`; with
`q_k = Σ_{λ⊢k}2^{ℓ(λ)}m_λ` this is NS1003 §53's ladder term for term, and it resums to
`e_j(T_ε) = e_j(T_+) − 2Σ_{i\ \mathrm{odd}}e_i(R)e_{j−i}(T∖R)` — the banked "signs cost `h` digits". The
explicit powers of `2` in the `Q`-basis *are* the rungs, and §57 already showed no finite number of
rungs suffices. What survives is the language (the ring blind to pairs; Hall–Littlewood at `ζ_p` for
odd `p`), not a tie-breaker.

**`[X]` The evaluation-side expansion is pure cancellation.** Exactly (`potential.py`, PASS at
`h = 8, 16`): `2h·e_j(T) = (−1)^jΣ_{c∉T}ζ^{cj}∏_t(1−ζ^{t−c})`, each term a unit times `π^{Φ(c)}`,
`Φ(c) = Σ_t2^{v_2(t−c)}` the `2`-adic potential of `c` against `T`. On the wall family the potentials are
`\{8,16,18\}` at `h = 8` and `\{24,40,44,46\}` at `h = 16`, while integrality forces the sum to valuation
`≥ h(k+1) = 32, 80`. Every term is far shallower than the sum: the dual expansion has the same disease
as the subset-sum one, and cannot host a domination argument.

## 5⁹⁹⁄₁₀₀. The fundamental statement, conjectured — and one tempting form of it refuted `[C]` / `[X]`

**`[X]` "Every exact cancellation is forced by a symmetry" is false at the level of single records.**
Exhaustively over all subsets of `ℤ/16` (scratch `primitive2.py`): of `4 741` vanishing records, all but
`775` are *inherited* termwise from a split `X = F ⊔ C`; of the `775` primitive ones, `647` are forced by a
reflection with both fixed points present (the antipalindrome) or a rotation — and **`128` are not**.
Witness: `X = \{0,2,6\} ∪ \{±1, ±3, ±4\}`, `e_2(X) = 0`. Mechanism `[P]`: for **any** `A`, adjoining the antipodal
pair `±\sqrt{x_ax_b}` on the bisector of every two points of `A` gives `e_2 = e_2(A) − Σ_{a<b}x_ax_b = 0` — a
genuine cancellation between nonzero terms, with no global symmetry. (At `ℤ/8` all `15` primitive zeros
are symmetric.) So the fundamental statement cannot be a classification of individual zeros; it has
to be a statement about **bulk**.

**The conjecture `[C]`.** Everything in this note and in `THE_TOTAL_DEPTH_LAW` is consistent with one
sentence about coefficient gaps of products:

> ### (PERIOD) On a domain `μ_{2^m}`, a window of `L` vanishing coefficients in `∏_{τ∈T}(X−τ)·s(X)` is bought in bulk only by a period longer than the window.
> Precisely: for fixed `s = u + γw` ranging over a line and `L = a`, all but `\mathrm{poly}(n)` of the sets `T` that
> achieve it with distinct `γ` have the form `T = F ⊔ π_M^{−1}(\hat T)`, `π_M : x ↦ x^M`, with **one common
> `M = 2^μ ≥ a`** and `|F| ≤ M − a`; a reflection axis or a norm constraint can discount `O(1)` further
> conditions and no more, because a window shifts all indices the same way while a reflection pairs
> `j` with `t − j`.

(PERIOD) + Lam–Leung's count of the periodic families (proved) + the mod-`p` accident count (`(K2)`, a
lattice computation) is the whole prize, both sides: the attack is the families (PERIOD) allows, safety
is that there are no others, and `δ^*` is where the largest allowed family stops beating the budget.
`(K1)` is *not* implied and *not* needed: it concerns single sets, which live inside the `\mathrm{poly}(n)`
allowance.

Status, honestly: supported by exact searches at `n = 16, 32` only (§§4, 5⅝, 5⅞); the `O(1)`-discount
claim for reflections is an argument, not a theorem; nothing here approaches a proof, and §5⁹⁄₁₀
explains why no existing framework supplies the uniform bound it needs.

## 5⁹⁹⁹⁄₁₀₀₀. The fold of a piercing, done with the adjugate `[P]` — and what (PERIOD) still needs

`[X]` §5¾(c) absorbed the unpaired part into the line and got a window that is not an MCA window. The
right move is to multiply by the **adjugate** of the twist.

**Theorem 5 (gap descent with free points).** *`T = A ⊔ ±P`, `A` unpaired, `E_T = E_A(Y)F_P(Y^2)`. If `E_T` has `L`
consecutive vanishing coefficients then `F_P` — the record polynomial of `P` one conductor down — vanishes at
every index `m` whose look-back windows `[m−d_α, m]`, `[m−d_β, m]` fit inside the halved gap, `d_α, d_β ≤ |A|/2`:
about `(L − |A|)/2 − 1` consecutive zeros.* *Proof.* Bezout for the coprime even and odd parts of `E_A`
(`\mathrm{Res} = ±∏_{a<a'}(x_a+x_{a'}) ≠ 0` because `A` is pair-free — over `\barℚ` **and over the split prime**), applied to the
even and odd parts of `E_T`. ∎ `0` failures on `885` predicted interior zeros over all subsets of `ℤ/16`
(scratch `gapdescent.py`).

**Theorem 6 (fold of a general piercing).** *If `T = A ⊔ ±P` pierces the line `s = u + γw` at rung `a`, then the
fold `V = T^2 ⊂ μ_{n/2}` pierces **both** parity lines `s_e, s_o` at the same `γ`, in `RS[μ_{n/2}, k/2]`, at rung
`a' = (a − |A|)/2`.* *Proof.* `E_T·s = F_P·\mathbf E_A(s_e, s_o)^{\!\top}`; multiply by `\mathrm{adj}\,\mathbf E_A`: `F_P·\det\mathbf E_A = F_PF_{V_A} = F_V`, and the
look-back of `\mathrm{adj}\,\mathbf E_A` (degree `≤ |A|/2`) turns the window `[t, N)` into exactly `[t', N')`, `t' = |V| = (t+|A|)/2`,
`N' = N/2`. ∎ **Every unpaired point costs exactly half a rung**, and the statement is a genuine MCA
piercing one conductor down, for every line.

**Consequence for (PERIOD) `[P]` + `[D]`.** Iterating, a piercing at rung `a` survives `μ` folds only if
`|A_0| + 2|A_1| + ⋯ + 2^{μ−1}|A_{μ−1}| ≤ a − 2^μ a_μ` — the low-level mass is bounded by the rung it spends, which is
(PERIOD)'s `|F| ≤ M − a` when the descent ends at rung `1`. For gap lines over `\barℚ` the descent can only end
at a pair-free set with an interior vanishing record, which `(K1)` forbids: **(PERIOD) for monomial lines
`⟸ (K1)` + Theorem 5**, with the free points now accounted for. For general lines Theorem 6 is
necessary, not sufficient: it drops the cone condition (each unpaired site's error must be isotropic).
Heuristically a half-rung gains `|𝔽|^{1/2}` candidates and the cone condition costs `|𝔽|^{−1}`, so an
unpaired point outside the slack is penalised by `|𝔽|^{−1/2}`; **what is missing is the independence of
the cone conditions from the folded window conditions** — one transversality statement, per fold.

## 5⁹⁹⁹⁹⁄₁₀₀₀₀. One statement for both routes: (LIFT) `[C]`, with its exact bookkeeping `[P]`

The two open lemmas of this date are the same lemma. In both, a solution is known one conductor down
(sign-free, at the level of *sites*), and the question is what it costs to lift it through one fold, where
each site is either doubly occupied (`±τ` both present) or singly occupied (one lift chosen).

**Bookkeeping `[P]`.** Let `V = V_A ⊔ P` pierce both parity lines at rung `a'` (Theorem 6's conclusion), and let
`T = A ⊔ ±P` be a lift, `α = |A|`. Put `X := F_P·\mathbf E_A(s_e,s_o)^{\!\top}`, so that `T` pierces `s` iff `X` vanishes on the window. Then
`\mathrm{adj}\,\mathbf E_A·X = F_V·(s_e,s_o)^{\!\top}` and `F_{V_A}·X = \mathbf E_A·F_V(s_e,s_o)^{\!\top}`: on the window, the coefficients of `X` satisfy the linear
recurrence with characteristic polynomial `F_{V_A}`, of order `α`. So the obstruction to lifting lives in a space
of dimension `≤ 2α`, and passing from the `2a'` folded conditions to the `a = 2a' + α` conditions of `T` adds
**exactly `α`** — one per singly occupied site. Doubly occupied sites add none. The twist is invertible
modulo the folded locator **because `A` is pair-free**: `\mathrm{Res}(A_e, A_o) = ±∏_{a<a'}(x_a + x_{a'}) ≠ 0`.

> ### (LIFT) At every fold, the `α` conditions carried by the singly occupied sites are independent of the conditions already imposed one conductor down.

- **Valuation form** (fixed fold, varying section; the monomial route): (LIFT) is the butterfly inequality
  `D(S⊔U) ≤ D(S)+D(U)+|S||U|` of `THE_TOTAL_DEPTH_LAW` — each cross pair can deepen the total by at most its own
  valuation — and it gives `(K1)`.
- **Counting form** (fixed line, varying set; the general route): a folded piercing family of size `K` at rung
  `a'` has at most `≈ K·|𝔽|^{−α}·\#\{\text{lifts}\}` lifts that pierce at rung `2a'+α`, up to the additive terms of §2–§4 — and it
  gives (PERIOD), because only `α ≤ M − a` survives `μ` folds.
- **Base** of both inductions: rung `1` on a folded circle of `≈ \log_2|𝔽|` points, where there is no condition
  and the count is Lam–Leung's over `\barℚ` and `(K2)` at the named prime.

So what has to be closed is: **(LIFT)** once, in each of its two forms, and **`(K2)`** once. Everything else in
the chain — the identity `(E0)`, the fold (Theorems 5, 6), the window-against-period collapse, the separation
lemmas, the census over `\barℚ` — is proved.

## 5⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀. Theorem 8 — periods are the twist-invariant piercings `[P]`

In the style of `THE_TOTAL_DEPTH_LAW` Theorem 7 (compare any configuration with the structured one by an
average over a family in which the structured one is the unique maximiser).

**The twist pencil.** For a line `s = s_e(Z) + Xs_o(Z)` and `c ∈ 𝔽^×` put `s^{(c)} := s_e + cXs_o` (scale the odd tensor slot).

**Theorem 8.** *Let `T = A ⊔ ±P`, `α = |A|`. (i) If `α = 0`, `T` pierces `s^{(c)}` at `γ` for one `c` iff it does so for every `c`.
(ii) If `1 ≤ α ≤ a` and `T` is essential (every point carries a nonzero error), `T` pierces `s^{(c)}` for **at most one** `c`;
the mirror set `−T` for at most one other.* *Proof.* (i) `E_T = F_P(Z)` is even, so `E_T·s^{(c)} = F_Ps_e + cX·F_Ps_o` and the window
condition splits into the two parities, neither of which sees `c`. (ii) `α ≤ a` is `|V| ≤ N/2`, so the site decomposition
`(s_e, s_o)_γ = Σ_{y∈V}ε'_y ⊗ e_y` is unique; under the twist `e_y ↦ (e_{y,0}, c\,e_{y,1})`, and a singly occupied site with lift `τ_y` needs
`c\,e_{y,1} = τ_ye_{y,0}`; essentiality makes `e_{y,1} ≠ 0`, which fixes `c`. ∎

Measured (A5): the horizon line of §5⅞ — `23` piercing sets, all with unpaired points — keeps all `23` at
`c = ±1` and **none** at `20` other twists; a line designed through fully paired sets keeps the same `56`
incidences at every twist.

**Corollary (averaged (PERIOD), one fold).** For every folded joint piercing `(V,γ)` and every `c` the minimal
lift is forced — a site is singly occupied exactly where its error is isotropic for the twisted quadric —
and it has an unpaired point for at most `2|V|` values of `c`. So over a twist pencil the fully paired
incidences are constant and the others occupy at most a fraction `2N'/(|𝔽|−1)` of the pencil each.
With the `M`-slot torus `s = Σ_{r<M}X^rs_r(X^M) ↦ Σc_rX^rs_r(X^M)` in place of one twist, `μ_M`-periodic sets pierce at
every point of the torus: **the census is the torus-invariant part of `\mathrm{Cert}`.**

`[D]` What this does and does not give. It is the structural reason behind (PERIOD): a period is the only
thing that survives rescaling the tensor slots, exactly as a root of unity is the only point that is
close to the circle at every scale. It does **not** bound the worst line — the adversary picks one point
of the pencil, and an average over the pencil says nothing about a maximum. (LIFT)'s counting form is
the statement that no single twist is much better than the average.

## 5⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀. Theorem 9 — an unconditional safety statement for every line, and the exact residue `[P]` / `[C]`

Work on the prize directly, for an arbitrary line, with no `(K1)`.

**Tower masses.** For `T ⊂ μ_n` let `α_0` be its number of unpaired points, `α_1` that of `T^2 ⊂ μ_{n/2}`, and so on; the **low mass
below level `μ`** is `f_μ(T) := α_0 + 2α_1 + ⋯ + 2^{μ−1}α_{μ−1}` (`f_μ = 0` iff `T` is `μ_{2^μ}`-periodic). Write `M = 2^μ`, `\hat n = n/M`, `\hat N = N/M`, and
`s = Σ_{r<M}X^rs_r(X^M)` for the `M` **slot lines** of a line `s = u + γw`.

**Theorem 9.** *If `T` pierces `s` at `(γ, a)` and `a − f_μ(T) ≥ M`, then `\hat T := T^M ⊂ μ_{\hat n}` pierces **every** slot line `s_r` at the same `γ`, at rung
`\hat a = (a − f_μ)/M ≥ 1` in `RS[μ_{\hat n}, k/M]`.* *Proof.* Theorem 6, `μ` times: each fold sends rung `a_i` to `(a_i − α_i)/2` and doubles the number
of lines. ∎ (`8 420/8 420` slot windows at `M = 4`, `n = 16`; scratch `fold9.py`.)

**Corollary (the foldable part is bounded by counting sets on a small circle).** *For every line, the distinct
certificates at rung `a` carried by sets with `f_μ(T) ≤ a − M` number at most `Σ_{\hat a ≥ 1}\binom{\hat n}{\hat N − \hat a} < 2^{\hat n}`* — each folded set has at
most one certificate on a nonzero slot line. **At the prize (`n = 2^{20}`) with `M = 2^{14}`: at most `2^{64}`, at every rate,
against a budget of `2^{126.857}` — unconditionally, for every line.** With `M = 2^{13}` the same count is `≈ 2^{126.9}`: exactly
marginal, which is why the answer point needs the *exact* census (distinct centres of gravity, Lam–Leung)
and why the margin at `a^*` is a few bits. The bound also shows what a dangerous line must look like: every
nonzero slot line must agree on `γ` for the same `\hat T`, so the slot lines are proportional to one folded line,
`s = C(X)·\hat s(X^M)` — the orbit of a slot-`0` line under the twist torus of Theorem 8.

**The residue, exactly.** What Theorem 9 does not reach is the class
> `\mathcal N_{a,μ} := \{T : f_μ(T) > a − M\}` — sets carrying more unpaired mass below level `μ` than the rung can pay for,
for which some fold has rung `≤ 0` and the relaxation says nothing. **The safety half of the prize, for every
line, is now one statement about `\mathcal N`:**
> ### (RESIDUE) for every line, the certificates carried by `\mathcal N_{a,μ}` number at most `\mathrm{poly}(n) + n^{O(1)}\binom nt/|𝔽|^{a−O(1)}`.
`[M]` At `n = 32`, `N = 8`: for `a = 3` the best line found carries `24` non-foldable certificates (all with `α_0 = 3`: reflection and
norm, two discounted conditions) against `16` foldable on the best foldable line; for `a = 4` every one of the
three best lines found carries `8` certificates, **all foldable** (`25 532` lines; scratch `foldable.py`). So the
discounts available to `\mathcal N` are exhausted by `a = 4` at this size, which is what (RESIDUE) predicts.

`[D]` (RESIDUE) is the precise form of "generic error patterns obey the random-code bound": a set in `\mathcal N` has
many singly occupied sites, each imposing a nondegenerate condition (the twist is invertible because
the unpaired part is pair-free), and the claim is that on no line do more than `O(1)` of them come for free.
It replaces (PERIOD) and the counting form of (LIFT) as the one open statement on the safety side.

## 5⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀. The inverse direction: which symmetries make window conditions free, and how many `[P]` / `[D]`

Turn the question round: not "which sets pierce this line" but **"which identities among `e_0,…,e_t` hold on a whole
family of sets, and how many window conditions can they pay for?"** Argued on the circle.

**One mirror pairs the window; two mirrors are impossible `[P]`.** A set reflective about an axis `ρ` has a twisted-palindromic
locator, `e_{t−j} = κρ^{−j}e_j`. Substituting `j ↦ t−j` in the window condition `C_r = Σ_je_js_{t+r−j}` turns it into `κ'Σ_jρ^je_js_{r+j}`, so `C_r` and
`C_{r'}` coincide on every such set iff the line's sequence is itself `ρ`-twisted mirror-symmetric about the centre `(t+r+r')/2`.
A sequence symmetric about **two** centres is invariant under their composite, a twisted translation, hence
geometric — a pure tone — and a pure tone pierces nothing (off the grid) or is a sparse line (on it). *Two
mirrors make a rotation.* So a line has at most one mirror centre, and the best it can do is pair the window:
`r ↔ a−1−r`. **A reflection halves the number of conditions and never does better.** (The horizon line of §5⅞ is
exactly this: `u, w` symmetric about index `3½`; condition `r = 1` is self-mirrored and splits into the norm and the
reflection relation; `r = 2` is the mirror image of `r = 0`, which defines `γ`.) `[X]` This corrects (PERIOD)'s clause "reflection
discounts `O(1)` conditions": it discounts half of them.

**The symmetry-root law `[D]`.** A subgroup `G` of the dihedral group of the circle acting on line and set divides
both the entropy and the cost by `|G|`: such families carry about `\binom nt^{1/|G|}\big/|𝔽|^{⌈a/|G|⌉−1}` certificates. The ceiling is the whole
mechanism: the cost vanishes exactly when `|G| ≥ a`. Rotations `μ_M` give the census; a reflection alone gives
`\binom{n/2}{t/2}/|𝔽|^{⌈a/2⌉−1}`, the square root of the generic count, which at the prize is `2^{524288}/2^{255·4096} ≪ 1`; and a dihedral group of order
`2M` reaches one octave further than `μ_M` with the same entropy as `μ_{2M}` — but those sets are `μ_M`-periodic, hence
**inside Theorem 9's foldable class and already counted by its bound.** *(To check against the repo's census at the
answer point: whether a line can be both slot-`0` for `μ_{2M}` and mirror-symmetric, in which case the two
families add — at most one bit, against a margin of two to four.)*

**The inverse formulation of a piercing family `[P]`.** `m` sets pierce one line at distinct `γ_i` iff there are weights `λ_{i,τ}`
(`τ ∈ T_i`) with `Σ_{i,τ}λ_{i,τ}τ^xγ_i^z = 0` for all `x < N`, `z ≤ m−3`: a measure on `m` rings of the cylinder `μ_n × 𝔽` that annihilates every
monomial of bidegree `(<N, ≤ m−3)`. Read as an array `ν_z(τ) = Σ_iγ_i^zλ_{i,τ}`: **every row is a codeword of a Reed–Solomon
code of dimension `k` on the circle; every column is an exponential sum in `z` with as many terms as rings
through that point.** Horizontal sparsity of spectrum against vertical sparsity of frequencies — a
two-dimensional Prony problem. (RESIDUE) says: if the rings carry more unpaired mass than the rung pays
for, such an array exists only for `m ≲ 2N/a`, up to the symmetric families above.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀. The exact-structure route: dependencies are algebraic functions with fibres on the circle `[P]` / `[D]`

The open statement need not be "generic-like". Read exactly, it is a **rank** statement, and a failure of
rank is an algebraic object with rigid structure.

**Dependencies, exactly `[P]`.** By §5⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀ (and Lemma 2's computation) the window conditions of `(T_i,γ_i)_{i≤m}` are linearly dependent iff
there is `Φ(X,Z) ≠ 0`, `\deg_X < N`, `\deg_Z ≤ m−3`, with `Φ(τ,γ_i) = 0` for every `τ ∈ T_i`; then `Φ(X,γ_i) = c_i(X)L_{T_i}(X)`, `\deg c_i < a`. So:
- `m = 3`: `Φ = Φ(X)` vanishes on `T_1∪T_2∪T_3`, i.e. `|⋃T_i| ≤ N−1` — the triple lemma.
- **`m = 4`: `Φ = Φ_0 + ZΦ_1`, and the dependency is a rational function `ψ = −Φ_0/Φ_1` of degree `< N` that is constant, `= γ_i`, on
  each `T_i`.** Four far sets are dependent iff they sit in four fibres of one low-degree rational function, each
  fibre lying on the dyadic circle up to `< a` points.
- general `m`: an algebraic function of degree `m−3` over the circle, one of whose branches equals `γ_i` on `T_i`.

**Why the currencies are rotation and reflection `[P]` + `[D]`.** For `m = 4` the *pair curve* `\{ψ(x) = ψ(y)\} ⊂ 𝔾_m^2` contains every pair `(τ,τ')`
from a common `T_i` — `4t^2` torsion points. Its torsion-coset components are the diagonal, `y = ωx` (when `ψ(ωx) = ψ(x)`: **`ψ` is a
function of `X^d`, a period**) and `y = ρ/x` (when `ψ(ρ/x) = ψ(x)`: **a reflection**); nothing else is a torsion coset in `𝔾_m^2`. By
the Ihara–Serre–Tate theorem a curve with infinitely many torsion points contains one, and Beukers–Smyth
make it effective (*from memory, not checked at source:* at most `22·\mathrm{Area}(\text{Newton polygon})` torsion points off the
torsion cosets). So for curves the structure theory is exact, effective and polynomial — this is the
dimension-one case of §5⁹⁄₁₀'s Manin–Mumford, where the bounds are good. `[D]` It explains §5⅞'s classification
as a theorem-shaped statement: periods are `ψ = \tilde ψ(X^d)`, reflections are Dickson/Chebyshev-type `ψ(X) = \tilde ψ(X^d + (ρ/X)^d)`.

**What it does not yet give.** With `4t^2 ≤ 4N^2` points against `22·\mathrm{Area} ≈ 44N^2`, the count alone contradicts nothing, and for
general `m` the pair curve has degree `≈ 2(m−3)N`, so the bound grows like `m^2N^2` against `mt^2` points: no bound on `m`.
The route to try is therefore not counting on the pair curve but **classifying `ψ` (and its degree-`(m−3)` analogues)
by their monodromy** — Ritt-type decomposition: a function almost all of whose fibres over many points lie in
one cyclic group should factor through `X^d` or a Dickson map. That would be the structural proof of the
rank statement, with the free budget as the dimension of the space of `Φ` and nothing probabilistic in it.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀. Structure of a dependent quadruple: a sunflower whose petals are balanced on the tree `[P]`

No counting. Let four pairwise-far sets `T_1,…,T_4` with distinct `γ_i` be dependent, so (previous section)
`Φ_0 + γ_iΦ_1 = c_iL_{T_i}`, `\deg c_i < a`, and `ψ = −Φ_0/Φ_1 ≡ γ_i` on `T_i`.

**(i) Sunflower.** If `τ ∈ T_i ∩ T_j` then the linear polynomial `Φ(τ, Z)` has two roots, so `Φ_0(τ) = Φ_1(τ) = 0` and every `c_lL_{T_l}` vanishes at
`τ`: `τ` lies in `T_l` or is one of the `< a` roots of `c_l`, for each `l`. Hence **any point in two of the sets is in all four, up
to fewer than `a` exceptions per set**: `T_i = K ⊔ P_i` with a common core `K` and pairwise disjoint petals `P_i`, up to `O(a)` points.
Dividing `Φ` by `L_K` reduces to disjoint petals with `N ↦ N − |K|`.

**(ii) The cross-ratio.** `c_3L_{T_3}` and `c_4L_{T_4}` lie in the pencil `⟨c_1L_{T_1}, c_2L_{T_2}⟩`, at parameters whose cross-ratio with `0, ∞` is that
of `(γ_1,γ_2;γ_3,γ_4)`: a two-dimensional space of polynomials of degree `< N` with **four** members that split over the
dyadic circle up to a cofactor of degree `< a`.

**(iii) Balance on the tree (over `\barℚ`, line defined over `ℚ(ζ_n)`).** `R := c_1L_{T_1}/(c_2L_{T_2})` is constant on `T_3` and on `T_4`. Since
`v\big(L_T(τ)\big) = Σ_{σ∈T}2^{v_2(τ−σ)} =: U_T(τ)` is the `2`-adic potential of `T` at `τ`, and `v(c(τ))` is the potential of the `< a` roots of `c`
(anywhere in the `2`-adic disc),
> **`U_{T_1} − U_{T_2} + U_{\mathrm{roots}(c_1)} − U_{\mathrm{roots}(c_2)}` is constant on `T_3`, and on `T_4`.**
For `τ, τ' ∈ T_3` first separating at level `ℓ`, charges outside their common ball cancel, and the condition reads: *the
charge-weighted excess depth seen from `τ` inside its half of the ball equals that seen from `τ'` inside the other
half.* One linear balance condition at every internal node of the tree of `T_3` (and of `T_4`) — `2(t−1)` conditions —
on a charge distribution made of `T_1` (`+1`), `T_2` (`−1`) and fewer than `2a` free charges. A translation by a period, or
a reflection, maps one half-ball to the other carrying charges to charges, so periodic and reflective
families balance **identically**; an unsymmetric family has to balance `2(t−1)` nodes with `< 2a` free charges.

`[D]` This is the exact-structure form of the residue: not "generic sets behave randomly" but *a signed
configuration on the boundary of the tree cannot be balanced at every node of a third set unless a symmetry
of the tree does it for free.* It is a necessary condition only, it is stated for `m = 4`, and it lives over `\barℚ`
— at the split prime there is no `2`-adic potential and the transfer is the accident count. Proving that
node-by-node balance forces a symmetry is the structural theorem to aim at; it is a statement about finite
subsets of `ℤ/2^m` and the ultrametric, with no field in it.

**Theorem 8′ (twist, no hypothesis on `α`) `[P]`.** For fixed `T` and `γ` the window vectors `p = (E_Ts_e)|_W`, `q = (XE_Ts_o)|_W ∈ 𝔽^a` satisfy
`p + cq = 0` for at most one `c`, unless `p = q = 0`, i.e. unless `T` pierces **both parity lines separately**. So the
twist-invariant piercings are exactly the sets that pierce each parity line on its own.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀. Necessary and sufficient, by induction: the exact lift, and the exact balance `[P]`

**Theorem 10 (exact lift — necessary and sufficient).** *Let `T = A ⊔ ±P` with `α = |A| ≤ a`, `V = T^2`, and let `s ∈ 𝔽^N`. Then `s ∈ W_T` iff*
1. *both parity rows lie in the span of the sites: `s_{2i} = Σ_{y∈V}e_{y,0}y^i`, `s_{2i+1} = Σ_{y∈V}e_{y,1}y^i` — i.e. `V` pierces both parity lines at rung
   `(a−α)/2`, and the decomposition is **unique** because `|V| = (t+α)/2 ≤ N/2`; and*
2. *at every singly occupied site the **ratio** `r_y := e_{y,1}/e_{y,0}` is the chosen lift (with the sign convention of the
   locator, `r_y = −x_τ`), in particular `r_y^2 = y`.*

*Conversely the minimal support of `s` is read off from `(V, r)`: a site is singly occupied, at the point `−r_y`, exactly when
`r_y^2 = y`, and doubly occupied otherwise; so the point weight of `s` is `2|V| − \#\{y : r_y^2 = y\}`.* (`400/400` random instances, both
directions; scratch `lift10.py`.) *Proof.* `ε_τ = ε'_{τ^2} ⊗ (1, τ)` and uniqueness of the site decomposition. ∎

**Induction.** Applying Theorem 10 at each level: for a set whose tower masses satisfy `α_i ≤ a_i` at every level
(`a_{i+1} = (a_i − α_i)/2`), *`T` pierces `s` iff `T^M` pierces all `M` slot lines at rung `a_μ` **and** at every level every singly occupied site has
its ratio equal to its lift.* That is a complete inductive description of the foldable class: a piercing on the
small circle, plus `f_μ(T)` explicit equations "ratio `=` a prescribed root of unity". Under the twist `c` the ratios scale,
`r_y ↦ c\,r_y`, so the singly occupiable sites at twist `c` are the level set `\{y : y/r_y^2 = c^2\}` — Theorem 8 in one line.

**The exact balance (necessary and sufficient for constancy of a tree potential).** For a charge distribution `q` on
`ℤ/2^m` write `Q(B)` for the charge of a residue class `B`. Since `2^v = 1 + Σ_{j=1}^{v}2^{j−1}`,
> **`U(τ) = Σ_zq_z2^{v_2(τ−z)} = Q(\text{all}) + Σ_{j≥1}2^{j−1}\,Q\big(B_j(τ)\big)`,** `B_j(τ)` the class of `τ` mod `2^j`:
the potential is a weighted sum of the charges of the balls along the path to `τ`. Hence, by induction down the
tree, **`U` is constant on a set `S` iff at every node where `S` branches the two children carry equal values of
`2^{ℓ}Q(\text{child}) + (\text{the constant below it})`.** For the dependent quadruple of the previous section `Q(B) = |T_1∩B| − |T_2∩B|` plus the
free charges: the balance condition is a statement about **class sizes** of `T_1` and `T_2` along the paths of `T_3`
and `T_4` — the same size-tree data that governs the depth of records (`THE_TOTAL_DEPTH_LAW` §3¹⁰²³⁄₁₀₂₄).

`[D]` Both halves of the campaign now rest on one combinatorial object, the integer-labelled binary tree of
class sizes: depth of records is a carry count on it, and dependency of piercing conditions is a balance
condition on it. A structural proof should be an induction on that tree in which the symmetric cases
(period: the two children are translates; reflection: mirror images) are exactly the ones where the
inductive inequality is an equality.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀. Aiming at the prize directly: the residue is pair-free, and the slack is enormous `[P]` / `[D]` / `[C]`

**(a) The residue reduces to pair-free sets `[P]`.** `E_T·s = E_A·(F_P(X^2)s)`: a set `T = A ⊔ ±P` pierces `s` iff its unpaired part `A` pierces the line
`\tilde s_P := F_P(X^2)·s`, with effective window `|A| + a`. So the class Theorem 9 cannot reach is, after absorbing the paired part
into the line, **pair-free sets `A` with `|A| > a`** — sections of the antipodal double cover over their sites, beyond
"unique decoding" in their own window. `(K1)` is the statement that on a *monomial* line no such set pierces at all;
for a general line the adversary can always design `≈ 2N/a` of them.

**(b) How much has to be proved `[D]`.** At the prize (`n = 2^{20}`, `ρ = ½`, `N = 2^{19}`, `a ≈ 2^{13}`, `|𝔽| ≈ 2^{255}`) there are at most `2^n` sets and
each generic condition costs `2^{255}`, so the generic count is `≈ 2^{n − 255a} = 2^{−n}`. **The slack is about a million bits.**
A proof does not need "every condition is paid"; it needs "**at least half** of the `a` conditions are paid"
(`κ > 0.502` at `a = 8193`, `κ > 0.251` at `a = 16385`), for sets outside the foldable class. In rank language: a family
of `m` far sets with distinct certificates on one line has rank `≤ 2N − 1`, so the prize needs only
> **(LOG-RANK)** *the window conditions of `m` far sets with distinct certificates have rank at least `≈ (a−1)\log_2m`*,
which is tight on the periodic families (a Boolean cube of `\hat n` cosets has `m ≈ 2^{\hat n}` and rank `≈ a\hat n ≈ n`) and is
vastly weaker than independence for small `m` (where rank `= am`, Lemma 2). It is a Sauer–Shelah-shaped
statement — *a family whose conditions fit in `d` blocks of size `a−1` has at most `2^d` members* — and it would give
`|\mathrm{Cert}_a| ≲ 2^{n/(a−1)}`, i.e. safety for `a > n/126.857 ≈ 8266` against the claimed `a^* = 8193`: **the answer point to within 1%,
with no `(K1)`.** (The form with `2N` in place of `n` is false at high rate: there the census `\binom{\hat n}{\hat N}` exceeds `2^{2\hat N}`.)

`[M]` A first test of the `2N` form, `|\mathrm{Cert}_a| ≤ 2^{(2N−1)/(a−1)}`, against the best line found by a sparse + designed search at
fourteen parameter points (`n = 16, 32`; scratch `logrank.py`): **no violation, and no stress either** — best counts
`449, 18, 5, 4, 3` against `32768, 181, 32, 13.5, 8` at `(16,8,a)`, `a = 2…6`; `16, 16, 8` against `2896, 203, 24` at `(16,4,a)`, `a = 3,4,6`;
`8, 2` against `128, 11.3` at `(16,12,a)`; `8, 8, 4` against `181, 32, 13.5` at `(32,24,a)`, `a = 3,4,5`. The closest approach is
the earlier `26 245` against `32 768` at `(32,24,2)` (§5⅝), a case where `a − 1 = 1`. At these sizes the bound is loose by a
factor `≥ 3` wherever `a ≥ 3`, so this is a consistency check, not evidence.

**(c) What is rigorous about the torus average `[P]`.** For the `M`-slot torus `s ↦ Σc_rX^rs_r(X^M)` and a fixed `(T,γ)`, the window
vectors `p_r = (E_T·X^rs_r)|_W ∈ 𝔽^a` satisfy `Σ_rc_rp_r = 0` on an affine subspace of the torus of dimension `M−1−\mathrm{rank}\{p_r\}`. Sets
with all `p_r = 0` (each slot pierced separately — the periodic ones) occupy the whole torus; a set with
independent `p_r` and `M − 1 ≤ a` occupies at most one point. So **averaged over the torus orbit of any line,
the sets that see the slots independently obey the generic (Elias) count.** As with Theorems 7 and 8 this is
an average, not a maximum; (LOG-RANK) is the statement that the maximum is no worse than the cube.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀. Induction from both ends of the binary expansion `[P]` / `[D]`

A point of the domain is an exponent `t ∈ ℤ/2^m`, i.e. `m` bits. The two self-similarities of a smooth domain peel
the expansion from **opposite ends**, and each is exact at every level.

| | **top bit** (root → leaves) | **low bit** (leaves → root) |
|---|---|---|
| map on the domain | the fold `x ↦ x^2` (quotient by `±1`) | restriction to the subgroup `μ_{n/2}` and its coset `ζμ_{n/2}` |
| map on syndromes | split frequencies by parity: slot lines `s_e, s_o` | fold frequencies by `n/2`: `(D_±s)_i = s_i ± s_{i+n/2}`, length `N' = N − n/2` |
| exact statement | **Theorem 6/10**: `T` pierces `s` at `(γ,a)` ⇒ `T^2` pierces `s_e, s_o` at `(γ, (a−α)/2)`; iff, with the ratio conditions | **Theorem 12**: `s ∈ W_T`, `T = S ⊔ U` ⇒ `D_+s` is a syndrome of `S` alone and `D_−s` of `U` alone, in `RS[μ_{n/2}, k]` |
| what it sees for free | **periodic** sets (full branching at the top bits): the rung halves with the domain | **localised** sets (no branching at the low bits): the window is kept while the domain halves |
| where it is lossy | unpaired points: each costs half a rung | spread sets: `a_S + a_U = a − k`, the rate doubles |
| the structured extreme | unions of `μ_M`-cosets — **the attack** | a set inside one coset of `μ_{n/M}` — a sparse line, **harmless** (full window, unique recovery) |

*Proof of Theorem 12.* For `τ ∈ μ_{n/2}`, `τ^{i+n/2} = τ^i`; for `τ ∈ ζμ_{n/2}`, `τ^{i+n/2} = −τ^i`. So `D_−` kills `W_S` and doubles `W_U` on `[0,N')`, and `D_+` the reverse. ∎
(`538/538` cases with positive rung; scratch `lowbit.py`. It needs `N ≥ n/2`, i.e. rate `≤ ½` — every prize rate.)

The two inductions are Fourier-dual: decimation in frequency is periodisation in position and conversely.
Each is *necessary and sufficient on its own structured class and lossy off it by the same mechanism* — a doubling
of the relative error against a doubling of the rate. A coset of `μ_M` is exactly the object that is simple for
both: its top `\log_2M` bits branch fully and its low bits not at all. More generally the sets that can be peeled
completely, from either end, are those whose tree branches **always or never at each bit position** — the *tiles* of
`ℤ/2^m` (Coven–Meyerowitz) — and the general-line problem is trivial or a pure count on them.

`[D]` **So the residue is now located on the tree, not described as "generic":** it is the class of sets that at
some bit position branch at *some* nodes and not at others — neither periodic nor localised at that scale — in
more places than the rung can pay for (top-bit cost `α_i/2` per level, low-bit cost `\min(a_S,a_U) ≤ 0`). Every
structural property of the domain used so far is a statement that a *uniformly* branching level can be peeled
exactly. What is missing is one lemma for a **non-uniformly branching level**: *at such a level the two children
are not images of each other under a symmetry of the tree, and then the conditions they carry are
independent.* That is (LIFT), (LOG-RANK) and the balance condition of §5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀ in one sentence, and it is the
statement to prove by induction on the level.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀. The mechanism, geometrically: a small circle of blocks, and an uncertainty principle inside each block `[P]` / `[D]`

**The picture.** Fix `M = 2^μ`, `\hat n = n/M`, `\hat N = N/M`. Then `𝔽^N = 𝔽^{\hat N} ⊗ 𝔽^M` and `ε_τ = \hat ε_{z} ⊗ e_τ` with `z = τ^M` and `e_τ = (1, τ, …, τ^{M−1})`. Over each site `z` of
the small circle sits a **block** `\hat ε_z ⊗ 𝔽^M` with two bases: the **slot basis** `δ_0,…,δ_{M−1}` (which frequency class mod `M`) and the
**point basis** `\{e_τ : τ^M = z\}` (which point of the fibre) — a `z`-twisted discrete Fourier pair on `ℤ/M`. The blocks are in MDS
position: any `\hat N` of the `\hat ε_z` are independent. A syndrome is an array `s = Σ_z\hat ε_z ⊗ b_z`, and
> **`s ∈ W_T` `⟺` every `b_z` is supported, in the point basis, on the fibre `T_z` of `T` over `z`.**
The point weight is the total point-support of the `b_z`; the site weight is the number of nonzero blocks.

**Two independent mechanisms, one global and one local.**
- *Global (the small circle).* Which sites are occupied is a piercing of the `M` slot lines on a circle of `\hat n`
  points (Theorem 9) — at the prize `\hat n ≈ \log_2|𝔽|`, and everything about it is a count of subsets of that circle.
- *Local (inside a block).* Given the block vector `b_z`, how few points of the fibre can carry it is an
  **uncertainty principle on `ℤ/M`** between its slot support and its point support.

**Theorem 13 (slot band ⇒ nearly full fibres).** *Let the line live in the slots `[0,d]` (i.e. `s_i = 0` unless `i \bmod M ≤ d`). If `T` pierces
it and the essential support occupies at most `\hat N` sites, then every occupied fibre contains at least `M − d` points.*
*Proof.* With at most `\hat N` sites the block decomposition is unique, so each `b_z` inherits the slot support `[0,d]`; its
point-basis coefficients are the values at the `M` roots of `X^M = z` of a polynomial of degree `≤ d`, which has at most `d`
zeros. ∎ (`0` exceptions in `11 200` fibres over `4 856` piercings, six parameter sets; scratch `slotband.py`.) At `d = 0` this
is the attack: a slot-`0` line is pierced only by full fibres, i.e. by `μ_M`-periodic sets.

**Where every earlier statement sits in this picture `[D]`.** The interval case of the local uncertainty principle is
Vandermonde and holds at every order (Theorem 13). For a general slot pattern `R` the local statement is the
non-vanishing of the minors of the `M`-point DFT with columns `R` and rows `T_z` — **`(K1)` and the Toeplitz
statements are the local uncertainty principle of one block**, true for intervals, false in general at
`2`-power order, conjectured on pair-free rows. The norm and reflection discounts are the two symmetries of
a single block (its determinant and its inversion). The residue is the *global* failure of uniqueness:
more occupied sites than `\hat N`, so the `b_z` are determined only up to a codeword of dimension `|\hat V| − \hat N` in each
slot. **The prize is the product of a counting problem on a circle of `\log_2|𝔽|` points and an uncertainty
principle on `ℤ/2^μ`, glued by that ambiguity.**

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀. The quantum-mechanical formulation: what it gives, and the wall it hits `[P]` / `[D]`

**Operators.** On `ℂ^n` (or `𝔽^n`) with position basis `|τ⟩` and momentum basis `|i⟩`: the **position operator** `Z|τ⟩ = τ|τ⟩`, which acts on momenta
as the shift `Z|i⟩ = |i+1⟩`; the **parity** `P = (−1)^{\text{momentum}}`, which acts on positions as the antipode `P|τ⟩ = |−τ⟩`. Then
> `PZP = −Z`, `P^2 = 1`, `Z^2 = Y` (the position operator of the folded circle), and so on down the tower: `Z_j^2 = Z_{j−1}`, `\{Z_j, P_j\} = 0`.
`Z` is an odd square root of `Y` — a Dirac-type operator for the grading `P`; the tower is an iterated Clifford
structure. A word is a codeword plus an error: `f = c + e`, `c` band-limited to the hidden momenta `[0,k)`, `L_T(Z)e = 0`; the key
equation is `L_T(Z)f ∈ \text{band}[0,k+t)`.

**Chirality.** Over a site `y` the operator `Y` has the doublet `|τ⟩, |−τ⟩`; `P` exchanges them and `Z` maps its even combination to its
odd one. **A site error is a `Y`-eigenstate (a doublet, two parameters); a point error is a `Z`-eigenstate (chiral, one
parameter)**, and the ratio condition of Theorem 10 — odd component `= τ ×` even component — *is* the eigenvalue equation
`Ze = τe` at that site. The quadric of §5 is `\det(Z − τ)` on the doublet. Doubly occupied sites are non-chiral.

**A conservation law `[P]`.** Theorems 6, 9, 10 read: **`a = M·a_μ + Σ_i2^iα_i`.** The window excess is a charge; going down one level it
halves, and each chiral site at level `i` carries charge `2^i`. When the low-level chirality exceeds the rung, `a_μ ≤ 0` and
`−a_μ` is the dimension (per slot) of the ambiguity of the decomposition at the bottom: the residue class is exactly
*negative excess at the bottom, compensated by chirality conditions above* — `f = a + M|a_μ|` equations `Ze = τe` against
`M|a_μ|` free parameters.

**Coherent states `[P]`.** For `M \mid N` the moment vectors of a `μ_M`-coset are **orthogonal** in the window
(`Σ_{i<N}(τ/τ')^i = 0` for `τ/τ' ∈ μ_M ∖ 1`). Periodic sets are the perfectly conditioned, minimum-uncertainty configurations; clustered sets
are the ill-conditioned ones (Slepian). The Euclidean geometry therefore cannot single out the attack: to
a positive-definite inner product the dangerous sets look like the best-behaved ones.

**The wall `[D]`.** Every argument that uses the Hilbert-space structure only through positivity — Gram matrices
with small off-diagonal entries, linear programming, sphere packing — *is* the Johnson bound and its
relatives, and the repository already records that these terminate at Johnson (`negative_ledger`: Delsarte/SDP
`108.6` bits short; the crystallographic transfer "exact, and terminates at Johnson"). So the quantum
formulation contributes **algebra, not inequalities**: the Clifford tower, chirality as the point/site
distinction, and the charge `a = Ma_μ + Σ2^iα_i`. The inequalities of this date come from elsewhere (no-tie splitting,
Bezout resultants, Vandermonde in a block), and the open lemma — chirality conditions are independent of
the conditions one level down — has no positive-definite proof to borrow.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. Is there a conservation law that proves the prize? `[P]` for the laws, `[C]` for the one that would

**Exact conservation laws on record `[P]`.** (i) *Charge:* `a = M·a_μ + Σ_i2^iα_i` — the window excess halves per level and each chiral site at
level `i` carries `2^i`. (ii) *Kummer mass:* the zeros of a record in the `2`-adic disc have total valuation `v_2\binom nj`
(`THE_TOTAL_DEPTH_LAW`). (iii) *Stored slack:* `σ(T'∪x) = σ(T') + U^-(x) − U^*(x)`. (iv) *Parameters:* a line has `2N − 2` of them and a
certificate's conditions have rank `a`. Law (i) **proves** the foldable half (Theorem 9); none of them bounds the residue.

**The law that would prove it `[C]`.** In the periodic families each coset of `≈ a` points stores exactly one bit of
the certificate (in or out). The conjecture is that nothing stores information more densely:
> ### (BITS × WINDOW) `\log_2|\mathrm{Cert}_a(ℓ)|·(a − 1) ≤ n + o(n)`, up to an additive `O(n)` certificates (sparse lines carry `t+1` of them for free).
*A certificate bit costs `a − 1` points of the domain.* It is tight on the Boolean cubes of cosets, it is implied by law (i)
on the fully periodic class (`|\mathrm{Cert}| ≤ 2^{n/M}`, `M ≈ a`), it is consistent with every count of this date (`14.7·1 ≤ 32`, `4.3·2 ≤ 16`,
`4·3 ≤ 16`, `3·5 ≤ 16`), and it is the prize to within `1\%`: safety for `a − 1 > n/126.857`. It is the rank statement (LOG-RANK) read as
an exchange rate between information and window.

`[D]` By law (i) a set fails to be covered by Theorem 9 only if, at some level `μ`, its chirality exceeds the rung there
(`α_μ > a_μ − 2`). So (BITS × WINDOW) reduces, level by level, to a single base statement: **sets whose chirality is at
least the rung store `O(\log n)` bits, not `n/a`.** A conservation law in the strict sense — an invariant of the line that
every certificate spends — is not known for that base case; the additive parameter count (iv) is the only one, and
it is exactly what the periodic families evade by sharing conditions.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. A first look at the base statement: syzygies among far triples `[M]`

A single syzygy `c_1L_{T_1} + c_2L_{T_2} + c_3L_{T_3} = 0`, `\deg c_i < a`, with `3a ≤ N − |T_1∩T_2∩T_3|` (so that none is forced by dimension). Two trivial
filters first `[P]`: a common core `K` divides everything (work in `N − |K|`), and `L_{(T_i∩T_j)∖T_k} \mid c_k`, so a syzygy needs
`|(T_i∩T_j)∖T_k| < a` for all three choices — the sunflower condition of §5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀. Among random far triples at `n = 16` that pass
both filters (scratch `syz3c.py`, `p = 1179649`, so accidents are `≈ 10^{−6}` per triple):

| `(N, a, t)` | pair-free | generic | fully paired (`μ_2`-periodic) |
|---|---|---|---|
| `(8, 2, 6)` | `7 / 6 419` | `26 / 8 507` | `190 / 3 095` |
| `(12, 3, 9)` | — | `31 / 14 714` | **`29 892 / 29 892`** |
| `(12, 4, 8)` | `25 / 47 181` | `14 / 52 641` | `0 / 30 136` |

Read: with period `2` the conditions collapse when the window is `a ≤ 3` (shifts of even polynomials split by parity
and overfill one parity class) and do not when `a = 4` — *the period must exceed the window*, here seen at the level
of rank. Off the periodic class a syzygy beyond the filters occurs in `0.03–0.3\%` of triples. `[X]`-style
caution: those are **not** accidents (far too frequent for `1/p`) and they are **not explained** here; one
inspected example consists of sets reflective about different axes. Whatever (BITS × WINDOW) rests on must
account for them; at this size they are rare, and that is all that is measured.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. The "unexplained" syzygies explained: concurrent chords, and why period and reflection are the two currencies `[P]` / `[T]`

`[X]` first: in the previous section's table the "fully paired" row at `(12,3,9)` used sets of `8` points (`t` odd), so its `29 892/29 892` is
forced by dimension and proves nothing; the `a = 3` versus `a = 4` contrast is withdrawn.

**Reduction `[P]`.** For a far triple with core `K` and forced factors `L_{D_k} \mid c_k` (`D_k = (T_i∩T_j)∖T_k`), the syzygy becomes `Σ_kc'_kL_{R_k} = 0` with petals
`R_k = T_k ∖ ⋃(\text{pairwise intersections})` and `\deg c'_k < a − |D_k|`. With petals of size `2` and constant `c'_k` this is: *three monic quadratics
`(x − x_a)(x − x_b)` are linearly dependent*, i.e. (Desargues) the three pairs are pairs of one projective involution, i.e.
**the three chords are concurrent** (at a point of the plane, or at infinity).

**Classification of what was found `[T]`** (scratch `syz_explain.py`, `125` syzygies at `n = 16`): **`87` are three concurrent chords**; the other `38`
all have petals `(3,3,2)` with one free degree on the 2-petal — a degree-3 rational function `ψ = L_{R_1}/L_{R_2}` taking equal
values at the two points of `R_3` — the cubic analogue. Nothing else occurred. They are torsion points on the
pair curve `ψ(x) = ψ(y)` of §5⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀ in degree `2` and `3`: finite-size coincidences of six to eight points, not a new mechanism.

**The geometric theorem behind the two currencies `[T]`, `n = 8 … 64`.** Through the **centre** pass `n/2` chords (the diameters — antipodal
pairs — the period); in each **direction** there are `n/2` or `n/2 − 1` parallel chords (a reflection); and
> **through every other point of the plane, inside or outside the circle, pass at most `3` chords of the regular `2^m`-gon.**
(`16, 544, 6 720, 64 640` triple points at `n = 8, 16, 32, 64`, none of higher order; harness A6 proves the pencil form exactly mod `p`
at `n = 8, 16`.) So a family of sets that differ from one another by one chord, all of whose triples are dependent,
has at most `3` members unless its chords are diameters or parallel — **at the level of pairs, period and
reflection are the only pencils that carry bulk, and this is a statement of plane geometry about the
`2^m`-gon.** By Lam–Leung the concurrency equation is a `12`-term signed vanishing sum of roots of unity, so its
solutions are the "Ceva-trivial" arc permutations; a proof of the bound `3` for every `m` should be a finite case
analysis of the antipodal matchings of those `12` terms (not done here).
**Later (same date): proved for every `m` `[P]`** in `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` — six sines instead of twelve roots of unity; the
triple points are orthocentres of inscribed triangles or mirror points on a diameter; exact census `n(n−4)(n−8)/6 + n(n−4)^2/8`.

`[D]` For petals of size `r` the same statement reads: *a pencil `⟨L_{R_1}, L_{R_2}⟩` of degree-`r` polynomials has `O(1)` members that split over
`μ_{2^m}` unless `ψ = L_{R_1}/L_{R_2}` factors through `x^d` or a Dickson map* — the `m = 4` rigidity of §5⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀, now with its base case measured.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. (BITS × WINDOW) where it can be proved today `[P]`

**Theorem 14 (cubes).** *Let a non-sparse line be pierced, with pairwise distinct certificates, by a combinatorial cube of sets
`T_ε = \text{base} ⊔ ⨆_{j≤d}R_j^{ε_j}`, `ε ∈ \{0,1\}^d` (two alternative petals per coordinate). Then every petal has at least `a` points, so `2ad ≤ n − |\text{base}|`: the
cube carries at most `n/2a` bits.* *Proof.* Two vertices differing in one coordinate differ by one petal; if it had fewer than `a`
points the separation lemma (§2) would put the line inside `W_{T∪T'}`. ∎ *A certificate bit stored as a choice between two
alternatives costs `2a` points of the domain* — and the coset families attain it (swap one `μ_M`-coset for another, `M ≥ a`).

**What is proved of the law, altogether.** (i) the fully periodic class (Theorem 9: `≤ 2^{n/M}`, `M ≈ a`); (ii) cube-structured families
(Theorem 14); (iii) families whose members differ by single chords: at most `3` unless diameters or parallels (previous
section, measured to `n = 64`). **What is not:** a family of far sets with no product structure. Pairwise farness alone
allows `2^{Θ(n)}` sets (a constant-weight code of distance `2a`), so the law is not a packing statement; the algebra
has to enter through dependencies among three or more sets, and the only general facts about those are
Lemma 2, the sunflower lemma and the pencil structure for four. **The prize is not proved.**

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. The information accounting: a pencil of linear systems, predicted roots, and the price of a condition `[P]` / `[D]`

**The object, once more, as information `[P]`.** For each `γ` the key-equation solutions `K_γ = \ker\big(\mathrm{Hankel}(u) + γ\,\mathrm{Hankel}(w)\big)` form a **linear system** of
polynomials of degree `t`, of projective dimension `e = t − a` when the Hankel pencil has full rank. `T` pierces at `γ` iff `L_T ∈ K_γ`. So
> `\mathrm{Cert}_a(ℓ) = \{γ : \text{the linear system } K_γ \text{ contains a polynomial that splits completely over } μ_n\}`.
A member of `K_γ` is determined by `e = t − a` of its roots; **the other `a` roots are predicted** — algebraic functions of the chosen
ones and of `γ` — and a certificate is a choice of `t − a` roots of unity whose `a` predicted roots are roots of unity
too. One of the `a` predictions is absorbed by the freedom of `γ`; `a − 1` remain. This is (BITS × WINDOW)'s
accounting: `a − 1` predictions per certificate.

**The price of a prediction `[D]`.** *Generic:* a predicted root is an unstructured element of `𝔽_p` and lands in `μ_n` with
probability `n/p` — price `\log_2(p/n)` bits; this is the Elias count and it is where the prime enters, and the only
place. *Floor (from memory, not checked at source: the Schwartz–Zippel bound for varieties, `|X ∩ S^t| ≤ \deg X·|S|^{\dim X}`):*
pulling the scroll `⋃_γK_γ` back to root space gives a variety of dimension `t − a + 1`, so a condition can never cost less
than about `\log_2(n/2t)` bits on the grid `μ_n^t` — useless at the prize, and sharp in spirit: the norm condition costs
`\log_2n`. *Free:* a prediction forced by a symmetry of the domain costs nothing — `x` predicts `ωx` for `ω ∈ μ_M` (period), and
`x` predicts `ρ/x` (reflection, half of them); Theorem 14 and the chord theorem say that *stored choices* and
*single chords* admit no other free predictions.

**What the budget requires.** With at most `2^n` sets and a budget of `2^{127}`, the `a − 1 ≈ 8192` predictions must together cost
`≈ n − 127 ≈ 10^6` bits: **an average of `≈ 128` bits — half of `\log_2p` — per prediction**, for every family not covered by
Theorem 9. The floor supplies `20`. The whole safety half of the prize is the statement that, off the
symmetric families, *a root predicted by a linear system from roots of unity is a root of unity no more
often than chance, for at least half of the predictions.* The domain contributes the list of free
predictions (its symmetries); the prime contributes the price of the others and the accidents. Nothing
proved on this date prices a single non-symmetric prediction above the floor.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. The smallest case with one free root, and the induction it suggests `[P]` / `[T]` / `[D]`

**The case `(t, a) = (3, 2)`, `N = 5`.** One equation: `F_ℓ(x,y,z) := \det\begin{pmatrix}U_0e & W_0e\\ U_1e & W_1e\end{pmatrix} = 0`, `e = e(x,y,z)` — a **symmetric surface of multidegree `(2,2,2)` in `𝔾_m^3`**, and
the piercing sets are its points in `μ_n^3`. Fix one root `x = ξ`: the other two lie on a curve of bidegree `(2,2)` in `(y,z)`, generically of
genus one. Over `\barℚ`, by the torsion theorem for curves (Beukers–Smyth, *quoted from memory*: at most `22·\mathrm{Area}` torsion
points unless the curve has a binomial factor; here `\mathrm{Area} = 4`), each such curve carries `≤ 88` pairs of roots of unity
unless it contains a torsion coset. The binomial factors a symmetric `(2,2,2)` form can have are few and each is a
known mechanism `[P]`: `xyz − ω` (**norm**), `(x+y)(x+z)(y+z)` (**an antipodal pair — the period**), `(x−ω)(y−ω)(z−ω)` (**a fixed point —
a sparse line**); one-dimensional cosets (`yz = ρ` with `x = ±\sqrtρ`: a **reflection**) carry `O(n)` points. So over `\barℚ`:
> *for `(t,a) = (3,2)`, either `F_ℓ` has one of these factors, or `|\mathrm{Cert}_2(ℓ)| = O(n)`.*

**Measured `[T]`** (`163 773` lines at `n = 16`, `24 054` at `n = 32`, `p = 1179649`; scratch `smallest.py`): the top lines are **exactly** the norm
family, `35 = \binom{16}3/16` and `155 = \binom{32}3/32` certificates; the best line that is not norm-type carries `21`, resp. `43`
certificates (`≈ 1.3n`), of which at most `12`, resp. `26` come from sets with neither an antipodal pair nor a reflection.
The dichotomy is visible at the first size where it can be.

**The induction this suggests `[D]`.** For general `(t,a)` the piercing tuples are the `n`-torsion points of a variety `X_ℓ ⊂ 𝔾_m^t` of
dimension `t − a + 1`; by Laurent's theorem they lie on finitely many torsion cosets contained in `X_ℓ`, and the count is
governed by the **largest dimension of a torsion coset inside `X_ℓ`**. Slicing by the free roots does *not* give a global
bound (there are `\binom n{t−a}` slices), and peeling one known root is exact only in the windowed class and only
reproduces the trivial `n^t`. What can be inducted on is the **coset**: a torsion coset is a monomial parametrisation
`x_i = η_iu^{m_i}`, `u ∈ 𝔾_m^d`, and "`E_T·s_{γ(u)}` vanishes on the window identically in `u`" can be read off **leading terms in `u`** —
a purely combinatorial condition on the exponents `m_i` and the roots of unity `η_i`, *valid over any field, with no
accidents*. The classification to prove, by induction on `d`:
> *a torsion coset of dimension `d` lies in some `X_ℓ` (non-sparse `ℓ`, rung `a`) only if its exponent vectors come in blocks — each
> free parameter carries a full `μ_M`-orbit with `M ≥ a` (period), or a mirror pair (reflection, half the window), and at
> most one further relation is a norm.*
That is (BITS × WINDOW) with the counting removed: it bounds `d` by `≈ t/a`, hence the information by `≈ n/a` bits, and it
reduces the isolated points to the curve theorem above. It is the structural form of the residue statement
and the first version of it with a concrete inductive handle (leading terms, one parameter at a time).

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. One-parameter cosets by leading terms: the structure sits in rigid blocks `[P]`

A one-parameter torsion coset of sets: `x_i = η_iu^{m_i}`, `m_i ∈ ℤ`, `η_i` roots of unity; `e_j(u) = Σ_{|S|=j}η_Su^{m(S)} ∈ 𝔽[u^{±1}]`. A **block** is a maximal set of coordinates
with the same exponent — a rigid configuration `G` rotating as a whole, `e_r(u^mG) = u^{mr}e_r(G)`. Sort the exponents decreasingly;
`μ^+(j) = m_{(1)} + ⋯ + m_{(j)}` is concave, and `\deg_ue_j ≤ μ^+(j)` with equality iff the top coefficient does not vanish. Everything below
is an identity of Laurent polynomials, so it holds **over every field — no accidents**.

**Lemma A (gap lines).** *If `e_j(u) ≡ 0` then `j` is not a block boundary in the decreasing order, nor in the increasing one; so a gap
`[g+1, g+L]` lies strictly inside one block `G` in each order, and the fixed set satisfies `e_r(G) = 0` for the corresponding `L`
consecutive `r`.* *Proof.* At a block boundary the maximal-degree subset is unique, so the top coefficient is a single
root of unity `η_S ≠ 0`; inside a block it is `η_{\text{(earlier blocks)}}·e_r(G)`. Same for the lowest degree. ∎

**Lemma B (tropical rank one).** *For any line, piercing identically along the coset means `A_iB_{i'} = A_{i'}B_i` for all `i, i'` in the window
(`A_i = Σ_je_j(u)U_{i−j}`, `B_i` likewise); since `𝔽[u^{±1}]` is a domain, **`\deg A_i − \deg B_i` is constant on the window**, and so is the lowest
degree.* For a monomial pair `(δ_P, δ_Q)`, `q = Q − P`, without top cancellation this reads `m_{(j)} = m_{(j+q)}` for `a − 1` consecutive `j`;
the exponents being sorted, **one block covers `q + a − 1` consecutive positions**, and inside it the fixed set `G` satisfies the
proportional-window condition `e_r(G) ∝ e_{r+q}(G)` by itself.

**Consequences.** (i) *Moving parts never create window structure:* along a one-parameter coset the conditions are
carried by a single rigid block, and the parameter only rotates it, so the certificate is `γ(u) = c·u^{−mq}` and **a
one-parameter coset carries `O(n)` certificates.** (ii) Bulk therefore needs `d ≫ 1` independent parameters, each rotating
its own block, and each block must carry the window on its own; for gap lines a block is a fixed set of roots
of unity with `L` consecutive vanishing records, which over `\barℚ` is `(K1)` + Theorem 5, i.e. a `μ_M`-periodic set with at most
`M − 1 − L` free points. (iii) So the coset classification of the previous section **reduces, for monomial-type lines and
over any field, to the rigid (`d = 0`) problem** — the same keystone as before, reached without cyclotomy — and the
bound on `d` is then `t/M`: the number of blocks. For general lines Lemma B is the available constraint; what remains
is the case in which top coefficients cancel (the norm family is of this kind: three distinct exponent vectors
`(1,0), (0,1), (−1,−1)` and no block at all), where the tropical condition must be applied to the true degrees.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. The conjectured proof of the safety half, written forwards and read backwards `[C]` with statuses

**Forwards.** Fix a line `ℓ` and a rung `a`; work over `\barℚ` first.
1. `[P]` Certificates are the `γ`-values of the `n`-torsion points of the pencil variety `X_ℓ ⊂ 𝔾_m^t`, `\dim X_ℓ = t − a + 1` (§1, §5¹⁹…: linear systems `K_γ`).
2. `[theorem, Laurent]` Those torsion points lie on finitely many maximal torsion cosets `C ⊂ X_ℓ`: positive-dimensional ones and isolated points.
3. `[P]` for monomial-type lines, `[C]` in general — **block structure.** Along a positive-dimensional coset the window is carried by rigid
   blocks, each rotating with its own parameter (Lemmas A, B); the only non-block relations are the norm (the unique
   `S_t`-invariant character, R278-C) and one reflection (one mirror pairs the window; two are impossible).
4. `[C]` — **the rigid statement (R).** *A fixed set `G` of `2`-power roots of unity that carries a window of length `L` by itself is
   `μ_M`-periodic, `M > L`, up to `M − 1 − L` free points* (for gap windows this is `(K1)` + Theorem 5; for two proportional windows it is
   the same statement for `e_r(G) ∝ e_{r+q}(G)`).
5. `[P]` given 3–4: a coset in `X_ℓ` has dimension `≤ t/M` with `M ≥ a`, its sets are the unions of `μ_M`-cosets over subsets of the small circle,
   and the fold (Theorem 9) counts their certificates: `< 2^{n/M}`, exactly the Lam–Leung census on the extremal lines.
6. `[C]` — **the isolated statement (I).** *The torsion points of `X_ℓ` not on a block coset number `\mathrm{poly}(n)`, uniformly in `ℓ`.* (They contain
   the free budget `≈ 2N/a`, the sparse-line certificates `≤ t+1`, the concurrent-chord coincidences, and nothing else observed.)
7. `[C]`, a lattice computation — **transfer to the split prime**: the mod-`p` piercings that do not lift number at most
   `\#\text{family}/|𝔽|^{a−1}` per family (`(K2)`/TIV at the folded conductor; none below the norm threshold).
8. Then `|\mathrm{Cert}_a(ℓ)| ≤ \text{census}(a) + \mathrm{poly}(n) + \text{accidents}`, and `δ^*` is where the census crosses the budget.

**Backwards.** Step 8 needs 5, 6, 7. Step 5 needs 3 and 4. So the safety half rests on exactly **three atomic statements**:
- **(R)** rigid blocks — a statement about one finite set of roots of unity; for gap windows it *is* `(K1)` with Theorem 5; the
  total-depth law is the candidate route; proved for `|G| ≤ 4` and caterpillars.
- **(I)** isolated points — uniform in the line. For `(t,a) = (3,2)` it follows from the torsion theorem for curves (`≤ 88` per fixed root,
  hence `O(n)`), and the measured non-norm maximum is `≈ 1.3n`. In general it is Manin–Mumford with a polynomial bound in the
  regime dimension `≍` order — **the statement for which no technique is known.** The only structural handle found: an isolated
  point is one at which *no* symmetry of the domain acts, and every proved lemma (separation, three-set independence,
  the chord bound `3`, Theorem 14) says that such points do not come in families.
- **(K2)** — arithmetic of the named prime at the folded conductor.

**Where a proof would most plausibly break.** Not at (R) (tested to conductor `128`, several independent forms) and not at (K2)
(a computation). At **(I)**: it is the only link that must hold for an adversarial line with no structure to exploit, and
it is equivalent to beyond-Johnson list decoding for the non-symmetric error patterns. If the claimed `δ^*` is wrong, it
is wrong here — a line with a large family that is neither periodic, reflective nor norm-like.

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. (I) at the next size, an induction on the rung, and the lattice / post-quantum angle `[P]` / `[M]` / `[D]`

**Induction on the rung `[P]`.** Let `ℓ^-` drop the last syndrome coordinate and `ℓ_+` the first. For `a ≥ 2`,
> `(T,γ)` pierces `ℓ` at rung `a` `⟺` `(T,γ)` pierces both `ℓ^-` and `ℓ_+` at rung `a − 1`,
so by induction **`T` pierces `ℓ` iff the `a` certificate functions `γ_r(T) := −(E_T·u)_{t+r}/(E_T·w)_{t+r}`, `r < a`, take one common value.** Rung `1` is a function on
sets; rung `a` is the locus where `a` shifted copies of it agree. (I) says: *on sets with no symmetry, `a` shifted copies of
one ratio of linear forms in `e(T)` agree only `\mathrm{poly}(n)` times.* The tree gives no induction here — an unsymmetric
pair-free set is invisible to both the fold and the restriction, which is what "residue" means — so the rung is the
only inductive variable available for (I).

**Measured `[M]`** (unsymmetric `=` no antipodal pair, no reflection axis; `p = 1179649`; scratch `isolated.py`; the `n = 32` rows searched few lines — `614` at `(5,3)`):

| `n` | `(t,a)` | free budget | norm-type lines (one product) | **other lines (isolated)** | lines |
|---|---|---|---|---|---|
| 16 | (3,2) | 4 | 22 | **11** | 100 275 |
| 32 | (3,2) | 4 | 126 | **26** | 16 750 |
| 16 | (4,2) | 5 | 64 | **32** | 35 680 |
| 32 | (4,2) | 5 | 896 | **40** | 2 647 |
| 16 | (4,3) | 4 | 2 | **5** | 30 834 |
| 32 | (4,3) | 4 | 0 | **4** | 2 652 |
| 16 | (5,3) | 4 | 1 | **5** | 24 602 |
| 32 | (5,3) | 4 | 1 | **5** | 614 |

The norm column grows like `\binom nt/n`; the isolated column stays `O(n)` and collapses when a second condition is added
(`32 → 5` at `n = 16`). Small sizes, short searches at `n = 32`: a consistency check on (I), nothing more.

**The lattice / post-quantum angle `[D]`.** *Where a lattice really is:* `(K2)` — relations `Σv_ig^i ≡ 0 \pmod p` among the folded points form the
ideal lattice `𝔭 ⊂ ℤ[ζ_{2h}]`, covolume `p`, and the count needed is `\#(𝔭 ∩ [−2,2]^h)`: a Ring-SIS instance with the maximally
structured key `a_i = g^i`. *Unconditional tools:* the norm gives `λ_1(𝔭) ≥ p^{1/h}` and, for the dual, `λ_1(𝔭^*) ≥ p^{−1/h}`; feeding the latter into
Banaszczyk's bound (smoothing parameter `≲ \sqrt{\ln 4h/π}·p^{1/h} ≈ 5.6` at `h = 128`) bounds the points of `𝔭` in the ball of radius `2\sqrt h` by
`≈ e^{πr^2/s^2}·2s^h/p ≈ 2^{138}` against a budget of `2^{68}` — *short by about seventy bits*, the same order of deficit the repository
already records for packing and for absolute values (NS1003 §59). Geometry of numbers cannot certify `(K2)` at this
size; exact enumeration can (and did, for the attack half). *What a hardness assumption cannot do:* the prize is an
existence statement about one explicit finite object, maximised over an unbounded adversary; "finding a bad line
is hard" never implies "no bad line exists", and worst-case-to-average-case reductions (SWIFFT-style) concern a
random key, whereas here the key is the fixed domain and the input is adversarial. *The main problem is code-shaped,
not lattice-shaped:* piercing is syndrome decoding, `H e = u + γw` with `e` of Hamming weight `≤ t`; the Euclidean geometry of the
Construction-A lattice does not see Hamming weight. So the lattice / PQ route is the right language for `(K2)` and
offers nothing for (R) or (I).

## 5⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁹⁄₁₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀₀. The coding-theoretic form: Schubert conditions on a Grassmannian, and the line eliminated `[P]` / `[D]`

**The line is a point of `\mathrm{Gr}(2,N)` `[P]`.** A set pierces `ℓ` iff the 2-plane `⟨u,w⟩ ⊂ 𝔽^N` meets the codimension-`a` subspace `W_T` nontrivially (and is not
contained in it). That is the **Schubert condition** `Σ(W_T) = \{Π ∈ \mathrm{Gr}(2,N) : Π ∩ W_T ≠ 0\}`, of codimension `a − 1` in a Grassmannian of dimension `2(N−2)`. So
> **the number of piercing sets of a line is the number of Schubert varieties `Σ(W_T)`, `T ⊂ μ_n`, through one point of `\mathrm{Gr}(2,N)`.**
For `a = 2` it is a hyperplane condition in the Plücker embedding: `⟨L_T ∧ XL_T,\ u ∧ w⟩ = 0`, with `L_T ∧ XL_T ∈ Λ^2𝔽^N` having coordinates
`l_il_{j−1} − l_{i−1}l_j` — integer quadratic forms in the records `e(T)`.

**Consequences.** (i) *The free budget is an intersection number:* generic Schubert conditions of codimension `a − 1` meet iff
`m(a−1) ≤ 2N − 4`, so a line designed with free certificates carries `⌊(2N−4)/(a−1)⌋` of them — `5, 5, 6` at `N = 7, 7, 8`, `a = 3`, against the measured
isolated maxima `5, 4, 5` of the previous section. *(This corrects §4's `(2N−2)/a`, which fixed the `γ_i` in advance.)* At the prize it is `≈ 128`.
(ii) *This is higher-order MDS in its native form:* Brakensiek–Gopi–Makam's theorem is that for generic evaluation points such
Schubert conditions meet as generically as dimension allows; (I) is the same statement for the points `μ_{2^m}`, **modulo the
symmetric families**. (iii) **The line can be eliminated.** "Some 2-plane meets all of `W_{T_1},…,W_{T_m}`" is a closed condition on the
points alone, cut out by polynomials with **integer** coefficients in the `τ`'s (minors of matrices of shifted locators; resultants
in the `γ_i`). Evaluated at roots of unity each is a signed sum of unit monomials, so over `\barℚ` it vanishes iff its monomials
are antipodally balanced (Lam–Leung). *The adversary disappears:* (I) becomes a statement about which patterns of subsets
make explicit integer determinants vanish on the `2^m`-th roots of unity — the same kind of statement as `(K1)` (the
`1×1` case) and the Toeplitz statements, some of which are true and some false. It is not easier than `(K1)`; it is the
same arithmetic, applied to the configuration of Schubert conditions instead of to one record.

`[D]` So information and coding theory give the accounting (predictions, prices, the intersection number) and the right
ambient geometry (a Grassmannian with `\binom nt` Schubert conditions on it), and they remove the quantifier over lines. What
they do not give is the arithmetic: that these particular integer determinants are non-zero at `2`-power roots of unity
for all but the symmetric patterns.

## 5¾. What the quadric does, and what it cannot do `[P]` throughout, `[C]` where marked

Work in `𝒜 = 𝔽[Y][X]/(X^2 − Y)`, free of rank 2 over `𝔽[Y]`, with conjugation `X ↦ −X` and norm
`N(G) = G(X)G(−X) = G_0^2 − YG_1^2` — the quadric `Q_y` of §5, now on polynomials. Split
`T = A ⊔ ±B` (`A` the unpaired points, `B ⊂ μ_{n/2}` the fully occupied sites). Then
`E_T = E_A(X)·F_B(Y)` with `F_B` a locator **one conductor down**, and

> **`N(E_A) = F_{V_A}(Y)`**, `V_A = A^2`: *the unpaired part of a piercing set is a square root, in `𝒜`,
> of the locator of its sites; the `2^{|V_A|}` square roots are the sections.* (`𝒜` is the even Clifford
> algebra of `Q`; `E_A` is an element of spinor norm `F_{V_A}`.)

**(a) The multiplicative fold is lossy — do not use it.** Taking norms of the key equation
`Λ_Tf_γ = Q_γ` sends `(n,k,t) ↦ (n/2, k, t)`: the rate doubles **and** the relative error doubles, so
the folded statement is non-trivial only for `δ < ½ − ρ`, below Johnson at every prize rate. Likewise
a coefficient gap survives `N` only when it is longer than its own offset. Every appearance of
`E(X)E(−X)` as a descent step inherits this loss.

**(b) Lemma 1′ (triples).** If `(T_i,γ_i)`, `i = 1,2,3`, pierce `ℓ` and `|T_1∪T_2∪T_3| ≤ N`, the three
error words are collinear **as words**, and §2's corollary applies with `R = ⋃T_i`. *(Proof: the
cyclic combination `Σ(γ_2−γ_3)e_1` is a codeword supported on `R`, and a nonzero codeword has weight
`≥ N+1`.)* In particular for `ρ ≤ ½` **every family whose union is pair-free is sparse** — at most
`(n/2)/(n/2−t)` certificates, `≤ n/2a` at `ρ = ½`. I first derived this from `N(c) = Σ_{i<j}α_iα_jB(e_i,e_j)`
being supported on the *conflict sites* (where two sets take opposite lifts); it is only MDS distance,
and the quadric is not needed. Recorded so that nobody re-derives it the long way.

**(c) The additive fold is lossless, and it is closed only on the class of ALL lines.** Writing
`s = s_0(Y) + Xs_1(Y)` and `E_A = P + XQ`,

> `E_T·s = F_B(Y)·\big[(Ps_0 + YQs_1) + X(Qs_0 + Ps_1)\big]`, `\mathbf E_A = \begin{pmatrix}P & YQ\\ Q & P\end{pmatrix}`,
> `\det\mathbf E_A = F_{V_A}`.

So **`T` pierces `ℓ` `⟺` both rows of `F_B·(\mathbf E_Aℓ)` vanish on the window `[t/2, N/2)`** (length `a/2`;
`a`, `t` even). `[X]` *Caution, caught while writing:* this is **not** an MCA piercing of the twisted
line one conductor down — that would need the window `[t', N')` with `t' = |B| = (t−|A|)/2`,
`N' = (N+|A|)/2`, of length `a/2 + |A|`, and only its middle `a/2` is forced. The fold-closed class is
therefore the **windowed problem** `𝒢(ℓ; g, L)`: *`E_T·s_γ` vanishes on `[g, g+L)`* — MCA is the offset
`g = t`, `L = N − t`; the fold sends `(g, L) ↦ (g/2, L/2)` and twists the line. This is the general-line
form of the gap-at-arbitrary-offset that `AUDIT_COMPLETE_CHAIN_SCOPE` §(d) flagged for the
cyclotomic route.

Two consequences. *First*, the fold of a cyclotomic line is **not** cyclotomic as soon as `A ≠ ∅`: the
monomial-line route cannot be closed under its own descent, which is why it kept meeting the
Toeplitz/general-line objects. (B) is not an extra obligation next to `(K1)`; it is the only
fold-closed statement. *Second*,

> `\mathrm{Cert}^{(n)}(ℓ; g, L) = \bigcup_{A\ \text{pair-free}} \mathrm{Cert}^{(n/2)}\big(\mathbf E_A ℓ;\ g/2,\ L/2\big)\big|_{B ∩ V_A = ∅}`,

with base case `B = ∅` (a pair-free set piercing `ℓ` directly). Iterating, a piercing set is a word
`E_{A_0}(X)E_{A_1}(X^2)E_{A_2}(X^4)⋯` of spinors, one per level, and the rung halves at each level
until it reaches `1`, where there is no condition (§5½).

**(d) Rigidity in fold-closed form `[C]`.** *For every line `ℓ` over `μ_n` and rung `a ≥ 2`, the
pair-free sets `A` for which `\mathbf E_Aℓ` is pierced on the halved window by more than the additive terms
number at most `\mathrm{poly}(n)`, and have `|A| ≤ M − a` for the period `M` that pierces.* With (c)
this gives (B⁺) by induction on the conductor, the census being the product of the per-level counts.
What the quadric supplies is the *shape* of the induction (spinor twists with prescribed norm); what
it does not supply is any bound on the number of twists — that is a statement about how many square
roots `E_A` of site locators can align one fixed line with the periodic families below, and no
identity above touches it.

## 6. What remains

(B⁺) is now three components. **Sparse** — bounded, §2, modulo the `|T ∪ R| > N` case. **Free** —
bounded by a parameter count, §4; turning the count into a proof needs the rank statement of §3
beyond three sets. **Far and dependent** — the census; the open statement is *rigidity*: a
pairwise-far piercing family of size `> m_0` is a family of `μ_M`-coset unions over a common kernel.
For cyclotomic lines that rigidity is what `(K1)` + the gap descent supply. For general lines nothing
supplies it, and §5's cone is the only structure available to do so.

Next measurement: `n = 32`, where the census (`≥ 3^{4}`) first exceeds `m_0 + t + 1` at some rungs, so
(B⁺) becomes falsifiable.

## Fence

§1 is a restatement of a definition. §2 and §3 are proved above in full; the corollary's bound is
for the stated case only. §4's counts are exact at `n = 16`, `p = 12289`, on random designed lines
(25–40 per point), not exhaustive over lines; the reading of B130 is `[D]` — B130's own lines were
not re-run. §5's and §5¾'s identities are one-line verifications (§5¾(c) is a polynomial identity; its window bookkeeping `a ↦ a/2` is stated for `a`, `t − |A|` even and not written out otherwise); the [Jo26] statement is quoted from
`LANDING.md`, not checked at source. (B⁺) is a conjecture supported by no data beyond consistency, and its `cen` term is NOT the monomial-pair maximum tabulated here (§5⅝).

**The prize is not proved.**
