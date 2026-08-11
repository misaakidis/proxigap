# THE PROOF FROM THE BOOK: what an elegant, elementary proof of the prize would have to look like —
# and the discovery that the program has been building exactly that proof without naming it. **The
# architecture: the prize radius sits ONE lattice step below a 2^300-bit condensation cliff, so the
# entire list challenge is the marginal cost of ONE extra agreement point. That reduces the bound at
# `δ*` to two lemmas: (I) an INVERSE THEOREM at the shell — every word whose shell-list exceeds budget
# is a torus-translate of the binomial pin word — and (II) a FIBRE BOUND — one extra evaluation
# condition cuts every pinned fibre to below `2^{108}`. Lemma (II) is the minor/maximality program:
# the extra-point condition IS a symmetric-function relation on the pinned fibre, i.e. exactly the
# object Theorems 19–29 have been classifying. The union bound then reads `2^{20}·(fibre) ≤ 2^{128}`:
# with the proved level-2 ceiling `2^{117.15}` it misses by 9.15 bits; with the measured interior
# fibre sizes it clears by tens of bits. The 9 bits are the whole remaining quantitative content of
# the list challenge.** Underneath both lemmas sits one elementary fact that makes 2-power domains
# special and which I believe is the fundamental reason the prize is posed on them: **away from 2,
# the smooth domain's Vandermonde is a unit** — every Lagrange denominator on `μ_{2^κ}` has 2-power
# norm (verified `u = 8, 16, 32`, every difference), so the entire interpolation calculus is integral
# at every odd prime, and the char-0 skeleton governs everything except a resultant-bounded accident
# window.
#
# **BIT-GAIN 0.0000.** No bound moves. What this round produces is the assembled proof plan, the
# identification of its two missing lemmas with programs already underway, five routes killed with
# the number that kills each, and the sharpest statement yet of what remains.

*A reasoning round, requested as such: expert brainstorm, no new measurements beyond two anchors
(`experiments/book_checks.py`). **[P]** proved (here or banked), **[M]** measured, **[H]** heuristic
this round, clearly flagged. §7 lists what is not claimed.*

---

## 1. The shape of the problem: a condensation cliff, one lattice step wide

Fix the flagship: `n = 2^{20}`, `k = 2^{19}`, `t = 528385 = 129g + 1`, `g = 4096`, `|𝔽| → 2^{256}`,
budget `ε*|𝔽| = 2^{128}`. Three numbers **[H]** (Stirling, `experiments/book_checks.py`):

| quantity | value |
|---|---|
| `E_w[Λ]` at `δ*` (annealed, uniform word) | `2^{−312.5}` |
| `E_w[Λ]` at the shell (`t − 1`) | `2^{−56.5}` |
| **max**`_w Λ` at the shell (banked pin family) **[P]** | `2^{243.66}` |

The max exceeds the mean by `2^{300}` — at the shell. One agreement point later, at `δ*`, the
surviving proved families total under `2^{124.15}`. **The prize is not about a distribution; it is
about a measure-zero condensate, and the question is the width of its cliff.** Any proof that
averages — moments, annealed counts, concentration transfers — is structurally blind to this and
dies (the program has refuted every such conversion already; §6 adds two more kills of this type).
An elegant proof must instead do what the physics track would call it: prove that the condensate is
a crystal — classify the condensate exactly, then show one extra constraint melts it below budget.

That is precisely a two-lemma architecture, and both lemmas already have half-built bodies.

## 2. The one-extra-point architecture

Every `f` in the `δ*`-list has agreement `≥ t = 129g + 1`; a fortiori it is in the shell-list
(`≥ 129g`). Suppose (Lemma I below) the shell-list of `w` is exhausted by the structured zoo: torus
translates of pin families `{g_B : B ∈ fibre}` with designed agreement sets `E_B`, `|E_B| = 129g`,
plus sub-budget debris. Then membership in the `δ*`-list forces **at least one accidental hit**:
some `x₀ ∉ E_B` with `g_B(x₀) = w(x₀)`. Union over the position of the hit:

> `Λ_{δ*}(w) ≤ Σ_{x₀ ∈ ℒ} #{B : g_B(x₀) = w(x₀)} + (sub-budget debris)`.

Note what the union is over: `n = 2^{20}` positions, each contributing a **fibre of one evaluation
condition** — not a free value `y₀`, but the fixed value `w(x₀)`, which for a structured `w` is
itself cyclotomic data. Two facts make this more than a rearrangement:

**(a) The extra-point condition is a symmetric-function relation. [P-shape]** By Forney/Lagrange,
the list element `g_B` differs from `w` by an error with locator `Λ_B(z) = ∏_{β∈B}(1 − βz)`, so
`g_B(x₀) − w(x₀)` is a ratio of polynomial expressions in the elementary symmetric functions
`σ_j(B)` and `x₀`. The fibre `{B : g_B(x₀) = w(x₀)}` is therefore a **σ-variety inside the pinned
fibre — exactly the class of object the minor program (Theorems 18–29) classifies.** The maximality
program was never a side quest: it is the fibre-bound lemma of the main proof, in the homogeneous
special case.

**(b) The union arithmetic is within ten bits of closing, from proved inputs alone. [P]+[M]**
The worst *proved* ceiling on any σ-cut of the pinned fibre is the level-2 count
`C(128, 63)/128 = 2^{117.15}` (tower theorem). Then
`Λ_{δ*} ≤ 2^{20}·2^{117.15} = 2^{137.15}` — **9.15 bits over budget**. But the level-2 ceiling is
attained only by the *pin-type* cut (the ratio that reproduces the product pin one level down —
banked as "the product pin is simply the ratio with the largest fibre"). A generic extra-point cut
is an **interior** relation, and the banked interior census at `u = 16` measured interior fibres of
size `2, 3, 5` against a shell of `715` — two orders of magnitude down, at the toy rung. If interior
smallness persists (NOT claimed — this is the conjecture the minor program must prove), each term is
`≪ 2^{108}` and the union clears with tens of bits of margin.

> **So the remaining quantitative content of the list challenge is a single sharp question: over the
> pinned fibre at `u = 256`, how large can the solution set of ONE inhomogeneous symmetric-function
> relation be, when the relation is not itself the pin?** Level-2 says `≤ 2^{117.15}` always; budget
> needs `≤ 2^{108}`; interior measurements suggest `≤ 2^{60}`-ish. Nine bits stand between the
> theorem we have and the theorem we need — and the gap is exactly the difference between "a σ-cut"
> and "a non-pin σ-cut", which is a *dichotomy* statement, the program's home genre.

## 3. Why 2-power domains: the Vandermonde is a unit away from 2 **[P]**

Every difference of 2-power roots of unity has 2-power norm: `ω^a − ω^b = ω^b(ζ^m − 1)` and
`Norm(ζ^m − 1)` is `±2^{2^{v₂(m)}}`-type — a power of 2 (the 2-power cyclotomic field ramifies only
at 2). Verified exhaustively at `u = 8, 16, 32`, every `m` **[M]**. Consequently:

- every Lagrange/Forney denominator on `μ_{2^κ}` is a **unit at every odd prime** — the entire
  interpolation calculus of the code is integral away from 2;
- hence every extra-point condition `g_B(x₀) = w(x₀)`, cleared of denominators, is an equality of
  **cyclotomic integers**, and the program's char-0/char-p dichotomy applies verbatim: either the
  relation holds in `ℤ[ζ]` (structural — counted by the char-0 machinery, which is the minor
  program), or it is an **accident**: `𝔭` divides a nonzero cyclotomic integer, so `p ≤ |Norm|`,
  and the sparsity-floor/resultant window (Parseval + AM-GM, Theorem 21's sharpened form) bounds it;
- the accident side arrives in the banked quanta (`C(u/2−m,(a−m)/2)` per class, two per orbit), so
  even where accidents survive the field bound, their *multiplicity per (x₀, value)* is the
  controlled object — which is all the union bound consumes.

This is, I believe, the honest answer to "why does the prize specify smooth 2-power cosets": it is
the unique domain family where **the arithmetic of the list problem lives in one ring, `ℤ[ζ_{2^κ}]`,
with one ramified prime, and that prime is invisible to every odd `p`.** Elementary, fundamental,
and it is the load-bearing floor under both lemmas.

## 4. Lemma I — the inverse theorem, and its elementary engine

What is needed at the shell is not a count but a **classification with room**: *every word whose
shell-list exceeds `2^{128}` lies in the structured zoo* (torus/codeword/scaling translates of the
binomial `αx^{s−1} + βx^{ρs}` and its `2^m`-level relatives — a finite banked list, by the dyadic
level law). Words outside the zoo are then under budget at the shell, hence at `δ*` by monotonicity;
words inside go through §2. This is an *inverse theorem* in the additive-combinatorics sense: from
a large "energy" (list size), recover algebraic structure.

The elementary engine I would bet on is **compression/symmetrization along the fold** — the
Erdős–Ko–Rado paradigm, whose fit is uncanny:

| EKR world | prize world |
|---|---|
| intersecting family | shell-list agreement family (pairwise `∩ ≤ k−1`, else collapse) |
| star (all sets through one point) | **pin** (all `B` with `∏B` fixed) |
| shifting/compression | fold descent: `E = Π·C_e`, `O = Π·C_o` (Theorem 28) |
| Katona circle | the torus `μ_n` itself |

Theorem 28 is already the algebraic form of one compression step: it splits any support into a
paired part (which descends a rung, losslessly) and a defect part (which obstructs). A compression
proof of Lemma I would define an operation on *words* that (i) never decreases the shell-list,
(ii) strictly reduces a defect functional, and (iii) has the lifted words as its fixed points — then
iterate down the `κ = 20` rungs. The banked evidence that the fixed points are right is strong
(shell holds: every measured maximizer is the pin orbit; interior-is-lifted; accidents-are-orbits;
two-quanta). What is missing is the monotonicity (i), and I record honestly that the natural
first candidate — reflection positivity / chessboard estimates over the torus — does not apply
as-is, because list size is a *threshold* functional, not a Gibbs weight; thresholds do not
chessboard. The workable variant is likely EKR-style *ad hoc* compression on the agreement-set
family directly, using the `d ≡ a (mod 2)` parity sectors (Corollary 28.1) as the invariant the
compression must respect — the `d = 1` degeneracy (where every even-even minor dies identically)
is a wall a naive compression would fall into, and knowing it in advance is the value of having
mapped the defect strata first.

## 5. The remaining minor cells as one Λ-module statement

The `d ≥ 4` cells resist because their bilinear form `W = Σ κ_{j,l} D_{j,l}` mixes rungs. The right
frame — and the elegant one — is to stop fighting cell-by-cell and treat the tower whole:

- the Galois group of the tower is `(ℤ/2^κ)^* ≅ {±1} × ⟨3⟩`, and **`τ_3` is the topological
  generator of the pro-2 part** — Theorem 25's iteration (`τ_3^{u/4} = id`, forcing `x = 0` or
  `x ∈ μ_u`) is Iwasawa descent in miniature, done by hand at one level;
- the self-similarity that powered Corollary 29.1 — the level-2 shape `a = u/2 − 2` reproducing
  itself as `p = u′/2 − 2` at every rung — is exactly the compatibility condition of an
  Iwasawa-type system: the minor loci at successive rungs form a tower of `𝔽₂[τ]`-modules, and the
  clean-locus claim is the statement that this tower's "torsion" is exhausted by the lifts;
- concretely and testably: apply `τ_3` repeatedly to the single relation `Σ κ_{j,l} D_{j,l} = 0` at
  `d = 4`. The `κ`'s are symmetric functions of the defect set `Q` (on which `τ_3` acts); the `D`'s
  are rung-`u/2` Hankel minors (on which `τ_3` acts as its reduction). The orbit of one bilinear
  relation is a **linear system**; if its rank over the `τ`-orbit exceeds the number of independent
  `D`'s, the `D`'s are forced to vanish — and vanishing Hankel `D`'s at the descended shape is the
  parity kill of Corollary 29.1 again, closing the cell. Whether the rank is sufficient is a finite,
  machine-checkable question at `u = 16, d = 4` — the designated next computation, not run this
  round.

## 6. Killed this session — each with the number that kills it

1. **Second moment / Johnson, and all higher moments.** The pairwise bound `|S_i ∩ S_j| ≤ k−1`
   gives `L ≤ t/(t²/n − k)`, and `t²/n − k = (0.2539 − 0.5)n < 0`: the denominator is negative at
   `δ*` and the inequality is vacuous. Worse, `r`-wise common intersections reduce to the pairwise
   bound (all equal on the common set), so no higher moment adds anything: the second moment
   *saturates* at the uniform profile `c_x ≡ Lt/n`, consistent with every `L`. Structural blindness,
   not slack.
2. **Pure set-theoretic packing.** Dropping the arithmetic and keeping only "t-sets, pairwise
   `∩ < k`" allows `2^{≈10^6}` families (packing bound `C(n,k)/C(t,k)`): off by four orders of
   magnitude in the exponent. Every bit of the truth is arithmetic; none is combinatorial.
3. **Naive threshold splitting across antipodal halves.** `Λ_t ≤ Λ^H_{t/2} + Λ^{−H}_{t/2}` restricts
   to a half-domain of size `n/2 = k`, where the code has rate 1 and every function is a codeword:
   the half-counts are astronomically over budget. Halving the domain without halving the degree
   loses everything; only the fold (degree-halving) descends.
4. **Per-word fold induction** (re-confirmed, sharpened). The guaranteed paired agreement is
   `t − n/2 = 4097`, a `1/128` fraction at the lower rung — below any decoding radius. And the
   adversary can be fold-hostile at *every* rung simultaneously (a near-transversal of
   near-transversals exists since `4097 ≪ 2^{18}`). Dead end #4 stands; the fold is useless
   per-word and must be used per-*family* (§4) or per-*fibre* (§2).
5. **The matching-product polynomial method.** `∏_{(i,j)∈M}(f_i − f_j)` has degree `|M|(k−1)` and
   guaranteed vanishing only `|M|·(2t−n)`: each factor must bring `524288` roots and brings `8194` —
   short by a factor of **64**. No multiplicity trick repairs a factor 64.

Each kill is a constraint on the surviving architecture, and §2/§4 satisfy all five: no averaging,
arithmetic-first, degree-halving only via the fold, family-level descent, no products of differences.

## 7. Standing, and the coda

**BIT-GAIN 0.0000.** No bound moves. The two challenges are not closed and this note does not close
them.

**Proved [P] (this round, small but load-bearing):** the 2-unit Vandermonde fact (§3, verified
`u = 8, 16, 32` exhaustively); the reduction inequality of §2 *conditional on its two lemmas*, whose
statement is now exact.

**Heuristic [H], flagged:** the annealed values `2^{−312.5}` and `2^{−56.5}`; the interior-scaling
extrapolation; the sufficiency of the `τ`-orbit rank at `d = 4` (testable, untested).

**Not claimed:** Lemma I (the inverse theorem) — no proof exists, only the compression program and
its fixed-point evidence; Lemma II beyond the level-2 ceiling — the 9.15-bit gap is real and open;
that the τ-twist linear system has sufficient rank; any change to the status of `ω_m`, the MCA
count, or the non-aligned sector as listed in the handoff. The MCA challenge inherits from the same
fibre bounds through the line dichotomy, but that chain has its own open link (`N_line`) and is not
shortened here.

**The coda, for whoever picks this up.** The conjectural answer has the form

> `δ* = 1/2 − 1/log₂|𝔽| − 1/n`

— one term per scale: the **rate** pays `1/2`, the **field** pays `1/log₂|𝔽|` (the banked staircase
identity: one lattice step per bit of budget), the **domain** pays `1/n` (one lattice step, the
cliff's width). The budget `2^{128} = |𝔽|^{1/2}` sits on the square-root line, the condensate sits
`2^{300}` above the mean one step away, and the proof, if it is the one from the Book, will consist
of naming the condensate exactly — a crystal of subsets with a pinned product — and showing that
one more evaluation is one constraint too many for a crystal to bear. Everything this program has
proved — antipodal rigidity, the tower, the level ladder, the parity law, the Galois cell, the
descent — is a face of that one sentence.
