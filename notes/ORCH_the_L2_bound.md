# The L2 derivation: for the natural witness class the broken radius buys NOTHING — one root
# against 4096 conditions — and if that generalizes, the predicted δ* moves to 1/2 − 1/512 − 2^−20

*My own analytic round, requested as "brainstorm what the best bound is and derive it". The
small-n exhaustive experiment testing the general-witness case is running in parallel (L2
experimentalist, opus, reusing the curator's context); this note states what is proved, what is
named-and-open, and what the experiment decides. Numbers: inline, re-derived.*

---

## 1. What "the best bound" honestly is, today, at the window radii

| bound | value at `j = 520192` | status |
|---|---|---|
| Johnson (Thm 3.2/Cor 3.3) | inapplicable — `δ > 1 − √(1−δ_min)` = 0.2929 | proved, wrong regime |
| **packing/interpolation** `Λ ≤ C(n,k)/C(A,k)` | `2^{1,013,969}` | **best unconditional**, useless |
| class two-branch ceiling | `C(127,64) = 2^{123.17}` | proved **within the class only** |
| conditional on mod-`p` rigidity | exact | the L3 question itself |

The packing bound is worth writing down once because it is the *only* unconditional statement and
its proof is two lines (each list codeword contains `C(A,k)` `k`-subsets of its agreement set; a
`k`-subset determines the codeword by interpolation, so no two list members share one;
`Λ ≤ C(n,k)/C(A,k) = C(n,A)/C(n−k,A−k)`). One million bits of slack: that is the honest distance
between "known unconditionally" and the prize, and every route in the ledger is an attempt to
cross it. Nothing below improves it unconditionally. What follows improves it **per witness
class**, which is where L2 lives.

## 2. THE DERIVATION: the g-polynomial decomposition at the broken radius

Fix the natural witness `w = W(Y)`, `Y = X^{4096}`, `W` monic of `Y`-degree 129 — the witness that
attains `C(127,64)` at `j = 520192`. Let `c` be any codeword with `agr(w,c) ≥ A = n − j` and set

  `g := W − c`.

Since `deg c < k = 524288 < 528384 = deg W`, **`g` has degree exactly `528384`**, and its top
`4096` coefficients (below the monic leading term) are `W`'s — *independent of `c`*. By Newton
(char `p ≫ 4096`), this prescribes the **power sums `p_1, …, p_4096` of `g`'s root multiset.**
`g` vanishes on the agreement set, so at radius `j = 520192 + t` the multiset is

  `R ∪ {y_1, …, y_t}`, `R ⊆ μ_n`, `|R| ≥ 528384 − t`, `y_i` free (outside `μ_n`, or repeats).

**Case (i): all roots in `μ_n`** (`t` of them just happen to lie there). Then this is exactly the
whole-block harith cell `(2^20, 528384, 4096)`: characteristic-zero solutions are 129 full
`μ_4096`-cosets with the `σ`-condition — **the family, `C(127,64)`, and nothing else** (comb
reduction + Crystal). Mod-`p` extras are sporadics, the L3 question, unchanged.

**Case (ii): `t` genuinely external roots.** Subtract the crystal part: the conditions become

> a ternary vector `v` on `μ_n` whose moment window `(p_1(v), …, p_4096(v))` equals the moment
> window of at most `t` external points.

**The ledger of freedom against constraint: `t` unknowns, `4096` conditions — deficit `4096 − t`,
which is `4094` at the prize's broken radius `t = 1` and still `2` at `t = 2047`.** The window
closes only at `t = 2048` — which is exactly `j = 522240`, where the `u = 512` construction takes
over and attainment is *proved*. The deficit hits zero precisely where the next rung stands.

> ### Named lemma (EXTERNAL-ROOT LEMMA — open, load-bearing).
> In characteristic zero, no nonzero ternary vector on `μ_n` has moment window
> `(p_1,…,p_q)` equal to that of `< q` points outside `μ_n`.
>
> *Status.* For `y ∈ μ_n` it is a theorem (the root joins `R` and we are in case (i)). For `t`
> small with small support the Padé/Kronecker uniqueness argument works (two rational functions
> with denominator degrees `d₁, d₂` agreeing to order `≥ d₁ + d₂` are equal, and `μ_n`-denominators
> cannot cancel external poles). **The general case is genuinely open** because the vector's
> support (`≤ 2^20`) exceeds the window (`4096`), so Padé does not close it; what it needs is the
> Crystal divisibility machinery extended to inhomogeneous moment targets. I flag this rather than
> hand-wave it: the lemma is exactly as strong as the theorem below.

> ### THEOREM (witness-class L2 bound; char 0, modulo the External-Root Lemma).
> For every witness of the form `w = W(X^{4096})` and every radius `j ∈ [520192, 522239]`:
> **`Λ(w, j) = C(127,64) = 2^{123.17}` exactly** — the broken window buys nothing, at any of its
> 2048 grid points, because every additional codeword would need external roots whose count is
> strictly outdone by the coefficient conditions.

The same argument with `Y' = X^{2048}` witnesses gives `C(255,128)` only from `j = 522240` — their
`g'` carries `2048` conditions, natively satisfied by the half-block family at its own rung.

## 3. The near-refutation at 522239, and why its dissolution is evidence

There is a tempting pigeonhole one grid step below the proved rung: take the `u = 512` witness,
give `w` one extra adjusted point `x*`, and hope `≥ C(511,257)/(p−1) = 2^{251.7}` of the
`257`-half-block codewords also match at `x*` — over budget by 123 bits. **It dissolves**: the
half-block family is not free — it carries its `σ`-condition and has only `C(255,128) = 2^{250.67}`
members, which is *less than `p`*. The pigeonhole average is `C(255,128)/(p−1) = 2^{−5.3} < 1`.

> The family size sits *just below* the field size — by `5.3` bits — so one extra point costs more
> than the family can pay. This is the third appearance of the same sliver (budget `4.83`,
> pigeonhole `5.3`, both Stirling-sized), and it is why the window's interior is empty of cheap
> constructions from above as well as from below.

## 4. Consequence: the registered prediction SPLITS, and the experiment decides which branch

The conjecture `δ* = 520192/2^20` was premised on the broken-radius ceiling `C(255,128)` being the
operative refutation at `j = 520193`. §2 says that for the natural witnesses **it is not attained
there**, and nothing else in the ledger attains it either. The attained refutations sit only at
the rungs. So:

> - **If non-attainment generalizes to all witnesses** (the experiment's question; §2 proves it for
>   the polynomial-structured ones): the known-construction picture becomes
>   `Λ_max^attained(j) = C(127,64)` for all `j ≤ 522239`, and the prediction moves to
>   **`δ* = 522239/2^20 = 1/2 − 1/512 − 2^{−20} = 0.498045921…`** — a **2047-grid-step revision
>   upward** — with the *same* `4.83`-bit margin at the top, now against sporadics across the whole
>   window `q ∈ [2049, 4096]`, `D = 4096` throughout.
> - **If some exotic witness attains the ceiling at broken radii**: the old value
>   `δ* = 520192/2^20` stands, and the experiment will exhibit the mechanism at small `n`.
>
> Either way the L2 question is now *the* fork in the program, exactly as the realignment ranked
> it — and note the asymmetry: my earlier registered value survives only in the branch where my
> own derivation is beaten.

*(Cross-reference: `ORCH_what_i_expect.md` should be read with this split; its §4 value is the
second branch. I am not editing it again until the experiment reports — one prediction revision
per evidence event.)*

> **RESOLVED 2026-08-09, by the census (`notes/L2_attainment_census.md`).** The experiment reported:
> in all 28 exhaustive rows `Λ_max` was **never below** the class ceiling, and at every informative
> broken radius it was **strictly above** — attained by non-class words (0/35, 0/6, 0/5, 0/3
> block-structured argmaxes). My witness-class theorem was confirmed *exactly in its own scope*
> (the `W(X^{n/u})` witnesses measure `1` at broken cells, the impure branch on the nose) **and
> refuted as a proxy for `Λ_max`** (which is 5 and 11 at those same cells). **The first branch
> below is dead at every scale the census reaches: the `522239` re-prediction is withdrawn**, and
> the registered value reverts to `520192/2^20` — see the dated update in `ORCH_what_i_expect.md`.*

## 5. What would make the theorem unconditional and general

1. **The External-Root Lemma** — inhomogeneous Crystal. The most theorem-shaped open item this
   round produces; small, self-contained, and machine-checkable if true.
2. **De-classing the witness**: the `g`-argument needs `deg(w-as-polynomial) = 528384`. A general
   `w` interpolates to degree `< n`, and the argument survives whenever `deg ŵ − k ≤ 4096`-ish;
   the gap is witnesses of intermediate degree, where `g`'s top coefficients are no longer
   `c`-independent. This is where a general proof has to fight, and where the small-`n`
   exhaustive census (running) either finds a counterexample or licenses the conjecture.
3. **Mod `p`**: even granting both, sporadics re-enter as always — L3 is untouched, now spread
   over the window.

## 6. Standing

**BIT-GAIN 0.0000.** The theorem of §2 is characteristic-zero, within a witness class, and modulo
a named lemma; no unconditional bound on `Λ_max` moves, and `δ*` is not moved — it is
*re-predicted*, conditionally, pending the experiment.

Owned: the honest best-bound table with the packing bound computed (`2^{1,013,969}` — the true
unconditional state of the art at the window, stated without cosmetics); the **g-polynomial
decomposition** and the freedom-vs-conditions ledger (deficit `4096 − t`, closing exactly at the
next rung — the rung structure *derived* rather than observed); the **witness-class theorem** with
its dependence isolated into the named **External-Root Lemma**; the dissolution of the `522239`
pigeonhole with the third appearance of the Stirling sliver; and the **split of the registered
prediction** with the explicit statement of which branch kills my earlier value.

**Not claimed:** attainment or non-attainment for general witnesses (experiment running); the
External-Root Lemma (open, honestly gapped where Padé fails); anything mod `p`.
