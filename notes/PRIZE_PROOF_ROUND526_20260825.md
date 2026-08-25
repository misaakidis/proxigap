# PRIZE ROUND 526 — where the base-incidence file was headed: the dual **is** the locator (`h_j(S) = (−1)^je_j(T)`), so every line is a **linear section**; the safety side reduces to one extremality statement

**2026-08-25. Analytical; three exact identities verified.** Reading `R524_base-1-rung-incidence.py`
for its destination — particularly the safety half — and completing the computation it was set
up to make. The dual functionals turn out to be **linear forms in the locator coefficients**, so
the general-pair problem is *linear sections of one variety*, and the safety half's residue is a
single extremality statement, elementary to state.

---

## 1. What the file was doing

Its script is the **base**, **rung-1** incidence: at the bottom of the telescope (after `s^*`
folds) it takes an arbitrary pair, forms `φ(γ) = c_0 + γc_1` on the top syndrome coordinate, and
checks that *distinct certificate values give distinct challenges, one apiece.* Two readings:

- **value → challenge** (what the script asserts): the base census becomes bad challenges
  one-for-one — this is the **attack**'s last step (with `c_1 ≠ 0` asserted, since `c_1 = 0`
  means the direction is degenerate);
- **challenge → value** (the converse of the same bijection): every bad challenge yields a
  certificate value, so `\#\mathrm{bad} ≤ \#\mathrm{values}` — this is the **safety** step.

So the file is the hinge where a *census* (about configurations) becomes an *error* (about the
protocol), placed at the base — the telescope's terminal. R525 generalized it (rung `a`, any
pair, the 2×`a` rank dichotomy) into the equality `\mathrm{Bad}(L) = \mathrm{image}(S ↦ γ_S)`.

## 2. The identity it needed: the dual is the locator `[P — verified exact]`

Three classical steps, now on the record:

> **(i)** `λ_i(X^d) = h_{i+d−|S|+1}(S)` (the GRS dual pairs monomials into complete homogeneous
> symmetric functions of the agreement set); **(ii)** on a smooth domain
> `∏_{x∈D}(1−xz) = 1−z^n`, so `H_S(z) = V_T(z)/(1−z^n)` and hence
> **`h_j(S) = (−1)^j e_j(T)` for `j < n`** — *the complete homogeneous functions of the agreement
> set are the elementary symmetric functions of the disagreement set*; **(iii)** therefore, for
> `f = Σ_d c_dX^d`,
> ### `λ_i(f) = Σ_e c_{k+e}·(−1)^{i+e−a+1}e_{i+e−a+1}(T)` — **each dual functional is a fixed linear form in the locator's coefficients**, with the pair's high coefficients `(c_{k+e})_e` as its weights. *(All three verified exactly, `p = 97`, `n = 16`, `k = 8`, `a = 3`.)*

**Immediate corollary — B6 derived, not posited.** For the monomial pair `(x^{k+a}, x^k)`:
`Λ_{f_1}(z) = ±z^{a−1}` and `Λ_{f_0}(z) = Σ_{i<a}(−1)^{i+1}e_{i+1}(T)z^i`, so proportionality
forces `e_1 = ⋯ = e_{a−1} = 0` and gives `γ = ±e_a(T)`: **the gap and the certificate fall out
of the rank condition.** (Matches R525's measurement at rungs 2 and 4.)

## 3. Where the safety side now stands `[the exact residue]`

Combining §2 with R525's bridge, for **any** pair:

> ### `\mathrm{Bad}(L) = \Big\{\ \ell_0(V_T)/\ell_1(V_T)\ :\ T\ \text{admissible},\ \ \ell^{(1)}(V_T) = ⋯ = \ell^{(a−1)}(V_T) = 0\ \Big\}`

— the bad set is the image of the **locator variety**, cut by a codimension-`(a−1)` **linear
section** and read through one linear-fractional coordinate; the pair enters *only* through
those linear forms. Two consequences:

**(a) A general-pair bound exists immediately, and costs only the fibre.** One bad challenge per
admissible configuration (the rank dichotomy) gives
`\#\mathrm{bad} ≤ \#\{\text{admissible }T\}` — the *family* count, which is the image census
times the unit orbit: `≤ 2^{β(a) + O(\log n)}`. The `O(\log n)` is inside the same `Θ(\log N)`
defect the staircase already carries. **So safety for arbitrary pairs needs no new census — it
needs the census on that pair's section.**

**(b) The residue, stated exactly.** The chain evaluates the census on the **coordinate**
section (`e_1 = ⋯ = e_{a−1} = 0` — the gap, where the whole fold/gate/staircase machinery
lives). The general pair presents a *different* codimension-`(a−1)` section of the same variety.
Hence the safety half's one remaining mathematical statement:

> ### **Extremality**: no codimension-`(a−1)` linear section of the locator variety carries more admissible configurations than the coordinate one. Equivalently: **the deep-hole (monomial) pair is the adversary's optimum.**

This is the same statement as "the attack pair is extremal", which the attack side already needs
to be *true* for tightness — so the two halves of the prize now rest on **one** shared assertion,
sharpened from R412's vote dichotomy (the ledger's existing route for general lines) into a
single sentence about linear sections. Evidence, honest and thin: at the one unsaturated rung
measured (rung 4, `p = 97`, `n = 16`), generic pairs admit **0** bad challenges and the monomial
pair **4**; at rung 2 the toy field is saturated (63/50 generic vs 56 monomial) and cannot
discriminate.

**Why extremality is plausible from the frame** (not a proof): the coordinate section is the one
aligned with the fold — its conditions are exactly the pinned mass-digits of the gate (Lucas
runs), so it is the *most degenerate* section, and every mechanism the chain proves
(clean folds, corner landings, torsor values) is a statement that alignment maximizes survival.
A transverse section breaks the run at some level and pays slack — the same tax, in the same
coordinates.

## 4. Consequences for the remaining list

The safety write-out item splits cleanly:
1. **(a) is done** by §3 — general pairs cost only the fibre factor, provided the section's
   census is bounded;
2. **(b) extremality** is now the single open mathematical statement of the safety half (the
   Bellman composition write-out is bookkeeping under it);
3. ★, the `ρ = ½` edge, the list half, and writing are unchanged.

## Fences

§2's three identities are classical and verified exactly at the stated size. §3(a) is immediate
from R525's dichotomy plus the fibre law. §3(b) is **open** — stated precisely for the first
time, with the frame's reason and the honest (thin) measured evidence; it supersedes the vote
dichotomy as the safety half's canonical residue. **The prize is not proved.**
