# THE PRIZE — ROUND 396 (analytic; the two owed identification steps, done): **the solvable-set family is not a new object — its determinant IS the window-matrix determinant, localized to the support: `\det W_S = \sum_{\{t,t'\}\subseteq S\cap T_0} (t'-t)\,κ_{t,t'}/(w_S'(t)w_S'(t'))` with `κ_{t,t'} = u(t)v(t')-u(t')v(t)` the line's Plücker coordinates — so 392-C's family is the rank-`≤1` stratum of the campaign's original object, graded by `|S ∩ T_0|` exactly as the boundary tower grades; clearing denominators separates the free points into independent Cauchy kernels, `\;\sum_{\{t,t'\}} a_{t,t'}\prod_{f∈F} \tfrac1{(f-t)(f-t')} = 0\;` — a moment condition of the Plücker measure at the free points — whence the stratification is automatic: per free line the condition has degree `≤ |P|-2 ≤ 124 < 127` (the sporadic cap), and a cylinder's top coefficient is THE SAME equation with the free point deleted, so cylinders recurse down to the support-intrinsic gravity determinant `E(P,∅)` — an invariant of the line alone, not the window; and the level-uniform schedule is a law, not a check: within the coupled (word-CA) regime the singles budget is `g^* ≤ a` and the rung HALVES per fold, `a' = (a-g^*)/2`, so at rate `2^{-t}` (answer bracket `a ∈ (2^{t-1}, 2^t]`) the line arm survives exactly `t` levels — the syndrome budget is the merge count, the fold depth to the rate's own horizon — while the word/packing arm stays valid at every level (marginal `R = d-1` at `a = 0`); the tower's effective base is the level-`t` census, and 394-A's unqualified alternation is refined accordingly** — **(396-A, the determinant, proved)** on a `130`-window the annihilator of `𝒞|_S` is spanned by the two divided-difference functionals `λ_j(h) = \sum_{t∈S} t^j h(t)/w_S'(t)` (`j = 0,1`), so `u + γv = c` is solvable on `S` iff `\det[λ(u)\,|\,λ(v)] = 0` (nondegenerate branch) — and since `u, v` vanish off `T_0`, the determinant collapses to the support pairs with Plücker weights: **the one polynomial condition of 392-C is the window-matrix rank condition, computed**; **(396-B, the separated form and the stratification, proved)** writing `S = P ⊔ F` (`P = S∩T_0`, `|F| = 130-|P| ≥ 4`) and swapping the product order, solvability reads `\sum_{\{t,t'\}⊆P} a_{t,t'}(P)\prod_{f∈F}\bigl((f-t)(f-t')\bigr)^{-1} = 0`: each free point acts through its own Cauchy kernel (391's gravity frame, literally); as a polynomial in one free point the condition has degree `≤ |P|-2 ≤ 124`, and identical vanishing forces its top coefficient `±E(P, F∖f) = 0` — **deletion of the free point** — so cylinder chains ground at `E(P,∅)`, the line's own gravity determinant on its support; `|P| ≤ 1` gives `\det ≡ 0` = exactly 390-A's voted channel, already budgeted; **(396-C, the rung-halving law, proved)** a fold splits a witness into `f^*` joint pairs and `g^*` singles (`2f^* + g^* ≥ s`), the downstairs word object has threshold `s' = f^* ≥ κ' + (a-g^*)/2`, i.e. rung `a' = (a-g^*)/2`: **the rung halves per level and singles spend it**; the word arm needs `a' ≥ 0` (`g^* ≤ a`; beyond it, route to the line arm / norm-form caps), the line arm needs `a ≥ 1`, so at rate `2^{-t}` the line arm runs exactly `t` levels and the descent below the rate horizon carries only the packing form and the scheduled ladders

> **REFINED IN ROUND 400 (2026-08-20).** 396-C's halving law carries a ceiling:
> `a' = ⌈(a-g^*)/2⌉`, since `f^* ≥ ⌈(s-g^*)/2⌉` is an integer. Consequently `a = 1` persists
> at every level on the pure-pair branch (`g^* = 0`) — the certificate/line lemma survives
> *at least* `t` levels and indefinitely on the main branch; singles spend the rung and route
> to the caps as stated. The floor version's "exactly `t` levels" is the worst case, not the
> schedule.

**2026-08-20.** Analytic; no computation beyond the bracket table already in the paper
(§all-rates). Discharges the two identification steps flagged in 392-C and the level-uniformity
fence of 395. Sources: 390-A, 391 (gravity/residue frame), 392-A/C, 393-C, 394-A/C, the paper's
dichotomy and bracket table.

---

## 1. 396-A — the solvable-set determinant, computed [proved]

Let `|S| = 130 = κ + 2`. The functionals `λ_j(h) = \sum_{t∈S} t^j h(t)/w_S'(t)` (`j = 0,1`,
`w_S(x) = \prod_{s∈S}(x-s)`) annihilate all polynomials of degree `≤ 127` (divided differences),
and they span the `2`-dimensional annihilator of `𝒞|_S`. Hence

> `\;u + γv = c \text{ solvable on } S \iff ∃γ:\ λ_j(u) + γλ_j(v) = 0\ (j=0,1) \iff \det\begin{pmatrix} λ_0(u) & λ_0(v)\\ λ_1(u) & λ_1(v)\end{pmatrix} = 0`

on the nondegenerate branch `(λ_0(v), λ_1(v)) ≠ (0,0)` (the degenerate branch is `v|_S` close
to the code — routed to T3-dust, as in 392). This `2×2` matrix **is the window matrix** `W_S`
of the pair at rung `a = 2`: the solvable-set family is the rank-`≤ 1` stratum of the
campaign's original filtration object — "challenges are rank strata," now for windows. Since
`u, v` vanish off `T_0` (390's translation), the bilinear expansion collapses to the support:

> ### `\;\det W_S \;=\; \sum_{\{t,t'\}\,⊆\,S∩T_0} \dfrac{(t'-t)\,\bigl(u(t)v(t') - u(t')v(t)\bigr)}{w_S'(t)\,w_S'(t')}\;` — the window sees the line only through its **Plücker coordinates** `κ_{t,t'}` on the support.

`|S∩T_0| ≤ 1` makes the sum empty or antisymmetrically zero: those windows are always
solvable, with `γ` voted by the single support point — exactly 390-A's `≤ 126`-challenge
channel. The family's content begins at `|S∩T_0| = 2`, graded by `|S∩T_0|`: **the boundary
tower's own grading parameter.**

## 2. 396-B — the separated form: free points are Cauchy kernels [proved]

Write `S = P ⊔ F` with `P = S∩T_0` (pinned, `2 ≤ |P| ≤ 126`) and `F` free
(`|F| = 130 - |P| ≥ 4`). Then `w_S'(t) = w_P'(t)\,g_F(t)` for `t ∈ P`, `g_F(x) = \prod_{f∈F}(x-f)`,
and multiplying by `\prod_{r∈P} g_F(r) ≠ 0` and swapping the product order
(`\prod_{r∈P∖\{t,t'\}}(r-f) = ± w_P(f)/((f-t)(f-t'))`):

> ### `\;\det W_S = 0 \iff \sum_{\{t,t'\}⊆P} a_{t,t'}(P)\,\prod_{f∈F} \dfrac{1}{(f-t)(f-t')} \;=\; 0,\qquad a_{t,t'} = \dfrac{(t'-t)\,κ_{t,t'}}{w_P'(t)\,w_P'(t')}.`

The free points act **diagonally and independently** on the pair index: the condition is a
moment condition of the *Plücker measure* `\;μ_{u,v} = \sum a_{t,t'} δ_{\{t,t'\}}\;` under a
product of Cauchy kernels — 391's origin-of-gravity frame, now the literal shape of the
family. Partial fractions (`((f-t)(f-t'))^{-1} = \tfrac{1}{t'-t}\bigl(\tfrac1{f-t'} - \tfrac1{f-t}\bigr)`)
express it through Cauchy transforms of the support alone. Consequences:

* **sporadic cap.** As a polynomial in one free point `f` (others fixed) the cleared condition
  has degree `≤ |P| - 2 ≤ 124 < 127`: at most `124` sporadic windows per free line — under the
  norm-form root cap, with room;
* **cylinder recursion = free-point deletion.** The top `f`-coefficient of the cleared form is
  `±E(P, F∖\{f\})` — the same equation with `f` deleted. So a line on which the condition holds
  identically forces the deleted-point condition, and full cylinders ground, after `|F|` steps,
  at the **support-intrinsic gravity determinant** `\;E(P, ∅) = \sum_{\{t,t'\}} a_{t,t'}(P)\;`
  — an invariant of the line on its own support, with no window left in it: the scheduled
  stratum is cut by intrinsic equations of `μ_{u,v}`, exactly the cell-closed/ladder species
  the machine classifies;
* **surgery fodder.** Cylinder in `f` also kills each residue at `f → t ∈ P`:
  `\sum_{t'≠t} a_{t,t'}\,(\text{rest}) = 0` — per-point conditions on the measure, the
  boundary-surgery shape.

## 3. 396-C — the rung-halving law and the level schedule [proved]

Fold a witness `S` (`|S| = s = κ + a`): `f^*` full pairs, `g^*` singles, `2f^* + g^* ≥ s`.
The downstairs pair object (395-A's vector word) has joint-agreement threshold

> `\;s' = f^* ≥ \dfrac{s - g^*}{2} = κ' + \dfrac{a - g^*}{2},\qquad κ' = κ/2\;\Longrightarrow\; a' = \dfrac{a - g^*}{2}.`

**The rung halves per fold, and singles spend it.** The regimes:

| arm | needs | consequence |
|---|---|---|
| word/packing (393-B, 395-A) | `a' ≥ 0`, i.e. `g^* ≤ a` | valid at **every** level; marginal at `a = 0` (`R = d - 1`, packing still strict) |
| line/certificate (331-A1, 392-A) | `a ≥ 1` (γ unique needs `κ+1` points) | available for exactly `⌊\log_2 a⌋ + 1` levels |
| `g^* > a` | — | routed: singles are norm-form roots (390-D), `≤ \binom{\deg P_c}{g^*}` placements, the `B`-caps |

At rate `2^{-t}` the answer rung sits in the bracket `a ∈ (2^{t-1}, 2^t]` (paper, §all-rates;
tight at `t = 1`), so the line arm survives **exactly `t` levels: the syndrome budget is the
merge count** — the user's reading of the rate menu ("how many cells a fold merges"), now a
theorem: the certificate machinery runs precisely to the rate's own horizon and no further.
Below it, only the packing form and the scheduled (algebraic) ladders descend — which is what
the deep-level measurements always showed (fold-MITM ternary vacuum to `h = 32`).

**Refinement of 394-A** (notice added there): the lexicographic termination stands, but the
two-lemma alternation does not persist below the rate horizon; the tower's effective base is
the **level-`t` census** (at the prize, level `2`: `n_2 = 64`), not the `n = 8` floor — the
`n = 8` enumeration remains useful only for the scheduled species.

## 4. 396-D — what the ledger now owes

```
DONE   392-C step 1: the solvable-set determinant  = det W_S, support-localized (396-A).
DONE   392-C step 2: the stratification            = 124-cap per free line + cylinder
       recursion by free-point deletion, grounded at E(P, {}) (396-B).
DONE   395's fence: level-uniform schedule         = rung-halving law a' = (a-g*)/2 (396-C).
OWED   the window census W-hat_k: run the machine (boundary tower by |P|, surgery on the
       residue conditions, ladder on the cylinder strata, dirt scalar) on the separated
       form -- the same playbook, now with its input computed.
OWED   N_0(p) per prime; the level-t base census; O2-Lean; kernel certificate.
```

## Fences

396-A/B are exact linear algebra (nondegenerate branch made explicit; degenerate branch routed
as in 392); the cylinder recursion is proved in the stated direction (identical vanishing ⟹
deleted-point condition via the top coefficient) — the converse is not claimed, and the full
classification of cylinder strata (which `(P, μ_{u,v})` make `E` vanish for all `F`) is the
machine's designated work, not done here. 396-C's routing table budgets the `g^* > a` regime
by norm-form placements but does not re-derive the `B`-caps level-uniformly below the rate
horizon; the bracket facts are quoted from the paper's table. The window census `\hat W_k` and
the per-prime dirt remain unbounded. No experiments run.

**The prize is not proved.** But the two identification steps are identifications no longer:
the "new" family was the window matrix all along, its windows act on the line's Plücker
measure through independent Cauchy kernels, its sporadics are `124`-capped per line, its
cylinders recurse by deleting free points down to an invariant of the line alone — and the
schedule is a law: the rung halves per fold, so each rate's certificate arm runs exactly to
its own horizon, where the ladders take over.
