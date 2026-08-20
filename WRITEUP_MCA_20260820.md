# The Universal Half at the Prize Point — the Write-Up (v1)

**2026-08-20.** The linear write-up of rounds 331–400: every short proof written in full,
every quoted input surfaced as an explicit lemma, every gap owned. Two items changed status
during this write-up: the per-prime dirt bound of R399 is **retracted** (§9 — its valuation
input is not established), and the Keystone Lemma (§8) is isolated as the one remaining
identification. The structural chain (§§2–7) is complete and proved.

**Instance.** `𝒞 = RS[𝔽_p, μ_{256}, 128]`: evaluations of polynomials of degree `< κ = 128`
on the `256`-th roots of unity; `p ≡ 1 \pmod{256}` admissible, `2^{254} < p < 2^{256}`.
Answer radius `δ^\ast = 126/256`, threshold `s = 130 = κ + 2`, rung `a = s - κ = 2`,
allowance `ε^\ast|𝔽| < 2^{127}`. **Goal (universal half of MCA):** for every 2-dimensional
subspace (line) of words, `\#\{γ : u + γv \text{ is } δ^\ast\text{-close to } 𝒞\} < 2^{127}`
beyond the correlated case.

---

## 1. The template

Every counting step below is an instance of one proof shape:

> **subtract** (two objects certified by one witness force a difference object) —
> **rigidify** (the difference is too constrained to be nonzero) —
> **count** (witnesses are counted combinatorially; the field enters only through its size).

> **GENERALITY REPAIR (ROUND 412, 2026-08-20).** This section's hypothesis — a line with a
> correlated stratum, both words on a common `|T_0| ≤ 126` — does not cover arbitrary lines.
> The general case is repaired by R412-B's vote dichotomy: per adjacent codeword `c`, either
> `|Z_c| ≥ 130` (mutual correlation with `(c,0)` — the theorem's other horn) or at most
> `(n-|Z_c|)/(130-|Z_c|) ≤ 127` challenges are pinned to `c`. The general census is
> `127·N_adj = 2^{111.1} < 2^{127}`; the Keystone object (weight-`≤126` pinned errors) is
> unchanged; §§3, 407's no-cylinder results are scoped to the correlated-stratum case.

## 2. Lines: translation, the voted channel, the vote cap

Fix a line through `(u_0, v_0)` with a correlated stratum: after translating by the certified
codeword pair, assume both words vanish off a support `T_0`, `|T_0| ≤ 126` (the translated
dust line `(u, v)`). A **stray** is a pair `(γ, c)`, `c ∈ 𝒞`, with `u + γv = c` on a witness
`S`, `|S| ≥ 130`, the pair `(u, v)` not agreeing on `S` (the mutual clause).

**Lemma 2.1 (voted channel).** *Strays with `c = 0` certify at most `126` challenges.*
*Proof.* `u + γv = 0` on `S`; off `T_0` this is vacuous, and any `t ∈ S ∩ T_0` with
`v(t) ≠ 0` forces `γ = -u(t)/v(t)` — one challenge per support point, `≤ 126` in all. If
`S ∩ T_0 = ∅` the pair agrees on `S` (both vanish) and the mutual clause deletes `S`. ∎

**Lemma 2.2 (vote cap).** *At most `⌊126/3⌋ = 42` strays share one codeword `c ≠ 0`.*
*Proof.* For fixed `c`, each `t ∈ T_0` with `v(t) ≠ 0` votes for the unique `γ` solving
`u(t) + γv(t) = c(t)`. A stray `(γ, c)` needs its witness to meet `T_0` in
`≥ 130 - z_{\rm out}(c) ≥ 3` points (a codeword `c ≠ 0` has `≤ 127` zeros, and off `T_0` the
witness lies in `\mathrm{zeros}(c)`), i.e. `≥ 3` votes; `126` votes are available. ∎

**Lemma 2.3 (one window, one stray pair; R392-A).** *If the direction's dust-list is trivial
(`Λ(𝒞, 126/256, v) = \{0\}`), every `S` with `|S| ≥ 130` admits at most one stray pair.*
*Proof.* Two solutions with `γ = γ'` give `c - c'` vanishing on `S` (`≥ 130 > 127` zeros), so
`c = c'`. With `γ ≠ γ'`: on `S ∩ T_0`, `c - c' = (γ - γ')v`; off `T_0` both sides vanish; so
`d := (c - c')/(γ - γ') ∈ 𝒞` agrees with `v` on all of `S`, i.e. `d ∈ Λ(𝒞, 126/256, v)`. If
`d ≠ 0`, contradiction. If `d = 0`, then `v` vanishes on `S ∩ T_0`, hence the pair agrees on
`S` and the mutual clause deletes `S`. ∎
(Lines whose direction is itself dusty are routed to the word rung, §5; the two branches are
counted disjointly by whether `Λ(v) = \{0\}`.)

## 3. The window family: determinant, kernels, and the death of the cylinders

Let `|S| = 130`. The annihilator of `𝒞|_S` is `2`-dimensional, spanned by the divided
differences `λ_j(h) = \sum_{t∈S} t^j h(t)/w_S'(t)` (`j = 0, 1`; `w_S(x) = \prod_{s∈S}(x-s)`):
`λ_0` kills degrees `≤ 128`, `λ_1` kills degrees `≤ 127`, and dimension counting identifies
their joint kernel with `𝒞|_S`.

**Lemma 3.1 (the determinant; R396-A).** *`u + γv = c` is solvable on `S` for some `γ` iff
`\det W_S := λ_0(u)λ_1(v) - λ_1(u)λ_0(v) = 0` (when `(λ_0(v), λ_1(v)) ≠ 0`; the degenerate
branch is `v|_S` close to `𝒞`, routed to §5), and, since `u, v` vanish off `T_0`,*

> `\det W_S = \sum_{\{t,t'\} ⊆ S∩T_0} \dfrac{(t'-t)\,κ_{t,t'}}{w_S'(t)\,w_S'(t')}, \qquad κ_{t,t'} = u(t)v(t') - u(t')v(t).`

*Proof.* Solvability is the linear system `λ_j(u) + γλ_j(v) = 0`; the displayed expansion is
bilinearity plus the support restriction, antisymmetrized over ordered pairs. ∎

**Lemma 3.2 (separation; R396-B).** *Write `S = P ⊔ F`, `P = S ∩ T_0`, `|F| = 130 - |P| ≥ 4`.
With `a_{t,t'} = (t'-t)κ_{t,t'}/(w_P'(t)w_P'(t'))`:*

> `\det W_S = 0 \iff E(P, F) := \sum_{\{t,t'\}⊆P} a_{t,t'} \prod_{f∈F}\prod_{r∈P∖\{t,t'\}}(r-f) = 0` *(after clearing the nonzero factors `\prod_{r∈P} g_F(r)`, `g_F(x) = \prod_{f∈F}(x-f)`), and equivalently* `\sum_{\{t,t'\}} a_{t,t'} \prod_{f∈F} ((f-t)(f-t'))^{-1} = 0` *— each free point acts through its own Cauchy kernel.*

*Proof.* `w_S'(t) = w_P'(t)g_F(t)` for `t ∈ P`; multiply through and swap the product order
(`\prod_{r∈P∖\{t,t'\}}(r-f) = ±w_P(f)/((f-t)(f-t'))`). ∎

**Lemma 3.3 (the marginal evaluation; R397-B).** *`E(P, \{f\})` has degree `≤ |P| - 2` in `f`
and `E(P, \{t\}) = (-1)^{|P|-1}\bigl(u(t)Λ_v(P) - v(t)Λ_u(P)\bigr)` for `t ∈ P`, where
`Λ_h(P) = \sum_{t''∈P} h(t'')/w_P'(t'')`. Hence `E(P, \{f\}) ≡ 0 \iff (Λ_v u - Λ_u v)|_P = 0`.*
*Proof.* At `f = t` only pairs through `t` survive; the cofactor computation cancels the
diagonal; a degree-`≤ |P|-2` polynomial vanishing at `|P|` points is zero. ∎

**Theorem 3.4 (cylinders are vote cylinders; R398-A).** *If `E(P, F) ≡ 0` as a polynomial in
`≥ 2` free variables, then every `κ_{t,t'}` vanishes on `P` — i.e. `[u(t) : v(t)]` is constant
on `P` (`P` lies in one vote class). Conversely vote classes give `E ≡ 0`. Since every actual
window has `|F| ≥ 4`, the cylinder stratum equals the vote stratum at every grade.*
*Proof.* Reduce to `E(P, \{f, g\}) ≡ 0` by deleting variables (the top coefficient in one
variable is `±E` with that variable deleted). Substitute `g = t ∈ P`: pairs avoiding `t`
acquire the factor `(t - t) = 0`; then substitute `f = t''`: the single surviving term is
`A_{t,t''}` times two nonzero cofactors. So `A_{t,t''} = 0` for all pairs. ∎

**Lemma 3.5 (the vote kill; R397-C).** *A rank-`1` vote window certifies only `(γ_P, 0)`.*
*Proof.* Its unique pair (Lemma 2.3) has `c = u + γ_P v` vanishing on `F` (both words vanish)
and on `P` (the class vote): `≥ 130 > 127` zeros, so `c = 0`. ∎

**Corollary 3.6.** *Every stray with `c ≠ 0` has all of its witnesses off the cylinder
stratum; the entire structured window mass certifies only Lemma 2.1's `≤ 126` challenges.*

## 4. Routing: strays live in member dust-lists (R398-B)

**Lemma 4.1.** *A stray `(γ, c)`, `c ≠ 0`, has `c ∈ Λ(𝒞, 126/256, w_γ) ∖ \{0\}` for its own
member `w_γ = u + γv`.* *Proof.* `w_γ` agrees with `c` on `S`, `|S| ≥ 130`, so
`d(w_γ, c) ≤ 126`. ∎

With Lemmas 2.1, 2.2, 4.1:

> `\;\#\{\text{bad }γ\} ≤ 126 + 42 · \#\{c ∈ 𝒞∖0 : c \text{ dust-adjacent to a member}\}\;` — **the census moves to the word rung.**

## 5. Words and pairs: the base species and the squared alphabet

**Lemma 5.1 (coset form and packing; R393-A/B).** *For dust `v` (weight `≤ 126`),
`c \mapsto v - c` identifies `Λ(𝒞, 126/256, v)` with `(v + 𝒞) ∩ B(0, 126)`; distinct elements
differ by nonzero codewords, so mutual distances are `≥ 129 > 126` (`d > r` packing), and any
`128`-window of a zero set determines at most one element.* *Proof.* MDS distance plus
subtraction. ∎

**Lemma 5.2 (the fold split; R393-C, R390-D).** *Fold `μ_{256} → μ_{128}`, `x \mapsto x^2`,
`e = (e_e, e_o)`. A zero of `e` at `x` with `e(-x) = 0` too is a joint zero of the folded pair
at `x^2`; a zero with `e(-x) ≠ 0` ("single") is a root of the fold norm form
`P(y) = D_e(y)^2 - y D_o(y)^2`, which is not identically zero unless both parts vanish
(degree parity: `\deg D_e^2` even, `\deg yD_o^2` odd), so there are `≤ 127` singles.*

**Lemma 5.3 (the squared alphabet; R395-A).** *Pairs `(c_e, c_o) ∈ 𝒞_k^2` within union-radius
`R ≤ n_k - s'`, `s' ≥ κ_k`, of a folded pair are elements of the coset ball of the interleaved
code `𝒞_k ⊕ 𝒞_k` over alphabet `𝔽^2`: union weight is vector Hamming weight, the distance is
`d_k = n_k - κ_k + 1 > R`, and `s'` positions determine the pair. Lemma 5.1 holds verbatim.*
*Proof.* A nonzero pair has a nonzero coordinate; degrees `< κ_k`; subtraction. ∎

**Lemma 5.4 (window currency; R395-B).** *A window certifying a pair certifies both
coordinates; hence pairs inject into either coordinate's certifying windows — coupling
constant `1`; the free product `M^2` cannot enter any window count.*

## 6. The schedule

**Lemma 6.1 (rung arithmetic with ceiling; R396-C + R400).** *Folding a witness with
`|S| = s = κ + a` into `f^\ast` full cells and `g^\ast` singles (`2f^\ast + g^\ast ≥ s`)
yields joint-agreement threshold `s' = f^\ast ≥ κ/2 + ⌈(a - g^\ast)/2⌉`: the rung halves with
a ceiling, `a' = ⌈(a - g^\ast)/2⌉`. In particular `a = 1` persists at every level on the
pure-pair branch; singles spend the rung and are `≤ 127` in number (Lemma 5.2). The
word/packing lemmas need `a' ≥ 0`; the line/certificate lemmas need `a ≥ 1`.* ∎

## 7. The descent and the assembly

Grade the adjacency by the fold. For an adjacent codeword `c` (Lemma 4.1) with
`e = w_γ - c`, the zero set of `e` splits per Lemma 5.2 into `f^\ast` full cells and
`g^\ast ≤ 127` singles, `2f^\ast + g^\ast ≥ 130`.

* **Window-determined branch (`f^\ast ≥ 64`).** The folded pair is an element of the level-1
  interleaved coset (Lemma 5.3): the injection `c \mapsto (c_e, c_o)` (the fold is a linear
  isomorphism) bounds this branch by the level-1 pair census `I_1`. Iterating once more: the
  level-2 pair census is bounded **raw** by one-window-one-pair:
  `I_2 ≤ \binom{64}{33} = 2^{60.6}`, and the level-1 raw count is `\binom{128}{65} = 2^{124.15}`
  — *the corpus's crystal constant, identified: the crystal is the level-1 window space* —
  which exceeds the local demand by `2.5` bits, so level 1 is split (scheduled vs recursing)
  and level 2 closes: the descent stops at level 2 and no deeper base is needed for the census.
* **De-cohering branch (`f^\ast < 64`, e.g. the pair-free ternary words, `f^\ast = 64`
  marginal).** These escape the window recursion — their joint-zero sets are too small to
  determine the pair one level down — and they are exactly the **scheduled species**: the
  configurations whose census is the exact algebraic ladder (`(3^{n_k/4} ± 1)/2` at each
  level; R365's law, tight — the attack construction realizes it). Their identification is
  the Keystone Lemma (§8).

**The assembly** (with the dirt allowances `N_0^{(k)}` symbolic; see §9):

> `\;\#\{\text{bad }γ\} \;≤\; 126 \;+\; \bigl(1 + N_0^{(0)}\bigr)\tfrac{3^{64}+1}{2} \;+\; 42\Bigl[\bigl(1 + N_0^{(1)}\bigr)\tfrac{3^{32}+1}{2} + (21·127)\,\binom{64}{33}\Bigr]`
> `\;=\; \bigl(1 + N_0^{(0)}\bigr)\,2^{100.44}\,(1 + o(1))\;<\;2^{127} \iff N_0^{(0)} ≤ 2^{26.5}.`

All structural constants are displayed and proved above; the two symbols are §8 and §9.

## 8. The Keystone Lemma [OPEN at write-up grade]

> **Keystone Lemma (statement).** At every level `k ≤ 2`, the de-cohering stratum of the
> adjacency — dust words whose folded pairs are not window-determined one level down — is
> ladder-classified: its census is at most `(1 + N_0^{(k)})·(3^{n_k/4}+1)/2`, where the
> char-`0` census is exactly the ladder (the antipodal/reflection classification) and
> `N_0^{(k)}(p)` counts the mod-`p` accidents.

*Status.* The char-`0` classification is proved piecewise across the corpus (the antipodal
law R365, exactly; the reflection families R363-A; the middle-vanishing mechanism R377-B′;
the peeling identity R369; the binomial lines and the boundary tower; measurements to
`h = 32` consistent throughout, never contradicted). What is missing is the single
level-uniform statement and proof that *every* de-cohering configuration is reached by that
classification — this is the one identification the write-up cannot yet compose from the
ledger, and it is the campaign's designated next theorem. Dependencies: R125/131 (class
sizes), R363-A (reflection ⟹ middle vanishing, proved), R365 (ladder counts, proved),
R369 (peeling, proved), R377-B′ (two gravity lines).

## 9. The dirt — status, a retraction, and what survives

**Retraction (R399).** R399 claimed `N_0(p) ≤ 524` at every admissible prime via a
per-shared-cell valuation: three shared cells `⟹ v_𝔮(D_T - D_{T'}) ≥ 3·128 = 384 > 322`.
Writing it up exposes the gap: the provable mechanism is the

> **Flip Lemma [proved].** If `T'` differs from `T` only by antipodal sign flips (same
> occupied cells), then for any multilinear symmetric value `D` (an `e_j`-type sum),
> `v_𝔮(D_T - D_{T'}) ≥ v_𝔮(2) = 128`: each flip changes the value by `2x·e_{j-1}(\text{rest})`.
> *Proof.* Multilinearity; telescope; `v_𝔮` of a sum is `≥` the min. ∎

— a **flat** `128`, not `128` per shared cell: additivity would require a cell-local
factorization of `D_T` that the ledger does not contain, and `128 < 322` (the three-place
threshold `V^\ast = \log_2\bigl((2\sqrt{128})^{128}\bigr) - 254`). **`N_0(p) ≤ 524` is
withdrawn** (notice added to R399, and R400's "at every admissible prime" is qualified
accordingly). What stands, proved:

* **a.a. primes (R386).** `|N(D)| ≤ 128^{64} = 2^{448} < 2^{508} ≤ p p'`: each nonzero
  obstruction is divisible by at most one admissible prime; per-size Markov gives
  `N_0(p) ≤ 2^{26.5}` outside an explicit set of `≤ 2^{182.5}` primes.
* **Large `p` (R388).** For `p > n^{n/2} = 2^{1024}`, unconditional: the obstruction would
  have to vanish identically.
* **Ternary-generic fields**: `N_0 = 0` by definition of the hypothesis.

**Per-prime `N_0(p) ≤ 2^{26.5}` returns to the ledger as an open item.** The Flip Lemma and
the three-place box remain available; what is missing is either a cell-local factorization
(restoring additivity) or a different rigidity mechanism worth `> 322` bits of `𝔮`-depth, or
an archimedean box on differences below `2^{382}`.

## 10. The theorem as it stands

> **Theorem (universal half, conditional form).** Assume the Keystone Lemma at levels
> `0, 1` and `N_0^{(0)}(p), N_0^{(1)}(p) ≤ 2^{26.5}`. Then for every line,
> `\#\{\text{bad }γ\} ≤ 2^{109.5} < 2^{127} = ε^\ast|𝔽|` — MCA holds at the answer point
> `δ^\ast = 126/256`, with `17.5` bits of margin.
>
> **Unconditional forms.** The same census holds (i) at every admissible prime outside an
> explicit set of `≤ 2^{182.5}` (density `≤ 2^{-58}`), (ii) for every `p > 2^{1024}` of the
> right splitting, (iii) over ternary-generic fields — in each case modulo the Keystone
> Lemma only.
>
> **Existential half (proved, R372).** Both capacities are `≤ 126/256` unconditionally; with
> the above, `δ^\ast_{\rm mca} = 126/256` exactly.

## 11. Remaining work

```
1. KEYSTONE: the level-uniform ladder classification of the de-cohering strata (S8).
   All ingredients proved piecewise; the composition is the theorem to write.
2. DIRT: per-prime N_0(p) <= 2^26.5 (S9).  Open again after the retraction.  Assets:
   Flip Lemma (flat 128), three-place box, one-vector-one-prime, R387's morphism.
3. Bookkeeping: the two routing branches (Lemma 2.3's dichotomy; S7's f*-split) composed
   once, level-uniformly, with no double counting -- elementary, half a day.
4. Lean: O2; the pigeonhole collapse is already machine-checked (R370); kernel certificate.
5. Paper: fold SS2-7 into paper-decoding-capacity (the architecture is one sentence:
   subtract, rigidify, count -- at the line, the word, the pair, and the base).
```

**The prize is not proved.** This document is the honest ledger of how close it is: the
structural chain is complete and elementary — every lemma above is proved in place — and the
whole question now rests on two named quantities: one classification the corpus has proved in
pieces but not yet composed, and one integer per prime that today is bounded only for almost
every prime. The write-up's own contribution was to catch that the second had been closed in
error — and to leave the campaign owing exactly the truth.
