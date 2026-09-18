# The section-free frame — the general-line problem (B), stated for every line at once

*2026-09-18. Harness `experiments/ns1006a_section_free_frame.py` (`PASS A1–A5`, a few s, numpy, exact in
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
