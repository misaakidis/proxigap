# (A1) bound strategy — collision bias amplified by density

*2026-07-24 (revised same day: correct goalpost + RMS). Scripts:
`experiments/a1_bound_diagnostics.py`, `a1_quadratic_axis.py`,
`a1_headroom_budget.py`. C1 [OPEN].*

---

## 1. Pair form  [DERIV]

`r(k)=#{S:q(S)=k}`, `q=Σa²`, `C=C(n,m)`. Ordered pairs with equal quadratic sum:

    Σ_k r(k)² = C + #{S≠T: q(S)=q(T)} =: C + Off.

Define the collision bias

    κ := Off / C²,    κp := p · κ.

Independent uniform `q` on `F_p` ⇒ `κp → 1` (**null heuristic only** — actual
`q=Σa²` on `μ_n` is structured). Exact Fano mass:

    Q = Var(r)/C = Off/(C p) + 1/p − C/p²
      = (κp − 1)·(C/p²) + 1/p.                      (☆)

For dense cells `C/p² ≫ 1`, the Poisson floor `1/p` is negligible and

    Q ≈ (κp − 1) · (C / p²).

So **Q is the microscopic collision excess `(κp−1)`, amplified by the density
factor `C/p² ≈ 2 dens log p`.** Identity (☆) is exact; the independent-uniform
story is only a null model.

---

## 2. Measured amplification

| cell | dens | C/p² | κp | (κp−1)·(C/p²) | Q |
|---|---|---|---|---|---|
| FALSE (24,12,193) | 6.9 | ~73 | **1.014** | ~1.0 | **0.99** |
| FALSE (32,8,353) | 7.2 | ~76 | **1.007** | ~0.53 | **0.59** |
| LIQUID (24,12,73) | 59 | ~620 | 1.000 | ~0 | **0.016** |
| LIQUID (32,8,193) | 27 | ~280 | 1.000 | ~0 | **0.039** |
| LIQUID⋆ (32,8,97) | 122 | ~1300 | 1.001 | ~1.3? | **0.62** |

(⋆ needs κp to ~4 decimals; maxW=1.93 shows residual coherence.)

**Weil / RMS** (`a1_bound_diagnostics.py`): FALSE maxW~3.5–3.9, RMS~0.77–1.00;
LIQUID dens≥10 maxW~0.26–1.93, RMS~0.13–0.79. L¹ meanW≪RMS on FALSE (0.2–0.3).
Damage is **bias κp−1**, not a fully coherent spike.

### Headroom budget at δ=1/4 (`a1_headroom_budget.py`)

| cell | Q | M | room=(1−δ)−M | slack | F₀ | Q≤½? |
|---|---|---|---|---|---|---|
| FALSE (24,12,193) | 0.99 | 1.14 | −0.39 | −1.38 | 2.13 | N |
| FALSE (32,8,353) | 0.59 | 1.89 | −1.14 | −1.73 | 2.48 | N |
| LIQUID (typical) | ≤0.23 | 0.16–0.48 | 0.27–0.59 | **>0** | ≤0.52 | Y |
| ⋆(32,8,97) | 0.62 | 0.14 | 0.61 | **−0.01** | 0.76 | N |

⋆ sits on the empirical Fano ceiling `F₀=0.76`: with rigid δ=1/4 it barely misses
(A1★), while still being the κ₄/(B) failure. Soften to “dens≥10 ⇒ F₀≤0.76” (census)
rather than forcing δ=1/4 into the theorem statement. Mult-2 GF identity checked to
`≲1e-10` on even n≤24.


---

## 3. Correct (A1) goalpost  [revised]

Full Fano: `F₀ = Q + U + M` with measured `U≈0`. Liquid / criterion (A) needs

    F₀ ≤ 1 − δ     (empirical dens≥10: δ≈1/4 ⇒ F₀≤0.76).

Hence the **quadratic budget** is

    Q ≤ (1 − δ) − M − U.                                 (A1★)

**Not** the earlier working target `Q≤1/2`. ⋆`(32,8,97)` has `Q=0.62>1/2` and,
at rigid δ=1/4, slack≈−0.01 — it lives on the census ceiling `F₀=0.76`, while L4
fails via **κ₄** (criterion B). False liquid `(32,8,353)` has `Q=0.59` but `M=1.89`
— closing Q alone does not kill it.

On dens≥10 with small M, (A1★) is often near `Q≲0.5`, which is why the old
target looked right in-range. It is still the wrong theorem statement.

**L² / RMS form** (script `meanW` was L¹ — do not use):

    RMS² := (1/(p−1)) Σ_{v≠0} |A(0,v)|² / (C p)
          = Q · p/(p−1) ≈ Q.                                 (A1″)

So RMS≈√Q monitors Q, not Fano. Equivalent collision form of (A1★):

    κp − 1  ≤  [(1−δ)−M−U − 1/p] · (p²/C).

A pointwise `|A| ≤ L √(Cp)` only yields `Q ≤ L²`. Measured `L~2–4` does **not**
give a useful Q bound. Mean-square cancellation matches (☆)/(A1★).

---

## 4. Proof routes for (A1★)/(A1″)

1. **Generating function (multiplicity 2).**
   `A(0,v)=[t^m] ∏_{a∈μ_n}(1+t ψ(v a²))`. For even n, `{a²:a∈μ_n}=μ_{n/2}` with
   multiplicity 2, so
       ∏_{a∈μ_n}(1+t ψ(v a²)) = ∏_{s∈μ_{n/2}} (1+t ψ(v s))².
   Reduce mean-square of the coeff to a shorter cyclotomic product.

2. **Mean-square / pairs (preferred analytic).**
   Bound `Off − C²/p` = `#{S≠T: q(S)=q(T)} − C²/p` by completing sums on the
   difference of square-sums. This is exactly (☆) rearranged — no pointwise Weil
   needed.

3. **Pointwise Deligne (insufficient alone).**
   Trace-function bounds give `|A|≪ √(C p)·n^{O(1)}` (conductor-dependent). That
   plugs into `Q≤L²` with an L too large for (A1★) in the prize range. Keep as
   a crude majorant, not as the closing argument.

**Priority:** prove a *mean-square* bound at the strength of (A1★) on dens≥10
(or prove full `F₀≤1−δ` and treat Q as a diagnostic). Then (A2)=mixed M, then
(B)=windowed κ₄. dens≥10 itself remains a census floor, not a theorem.

---

## 5. Three separate debts

| debt | object | status |
|---|---|---|
| (A1★) | mean-square / collision bias of `r` | **[OPEN]** — identities [DERIV] |
| (A2) | mixed mass `M` | **[OPEN]** — false liquids often M-dominated |
| (B) | windowed κ₄ / CGF remainder | **[OPEN]** — ⋆ fails here with Fano OK |

Do not conflate with the period/`pQ_NP` Lemma-X spine in §0–2 of the completion
plan: same C1 slogan, different object (syndrome-gas L4 vs connected period).

C1 [OPEN].
