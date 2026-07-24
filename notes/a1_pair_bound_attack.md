# (A1★) pair completing-sum attack

*2026-07-24. Scripts: `experiments/a1_occupancy_collisions.py`.
Follows `a1_bound_strategy.md`. C1 [OPEN].*

---

## 1. What to bound

Exact:

    Off − C²/p = C (Q p − 1),
    Q = (κp − 1)(C/p²) + 1/p.

(A1★) on a cell with mixed mass M (U≈0) and gap δ:

    Q ≤ (1 − δ) − M
      ⟺  Off − C²/p  ≤  C p · ((1−δ)−M) − C.

**Caveat:** density amplifies residual `(κp−1)` via `C/p²`. Proof must kill the
bias, not hope dens washes it out.

---

## 2. Occupancy split  [DERIV + EMPIR]

Even `n`: squares give `μ_{n/2}` with mult. 2. Occupancy
`ν: μ_{n/2}→{0,1,2}`, `Σν=m`, weight `w(ν)=∏ binom(2,ν_s)`,
`L(ν)=Σ ν_s·s`. Then `C=Σw=C(n,m)` and

    Off = within + cross,
    within = Σ_ν w(ν)(w(ν)−1),           # same ν, different preimages
    cross  = Σ_{ν≠μ, L(ν)=L(μ)} w(ν)w(μ). # additive relations on μ_{n/2}

**Measured** (`a1_occupancy_collisions.py`):

| cell | within/Off | cross/Off | within/(C²/p) | Q |
|---|---|---|---|---|
| all tested | **≤4%** | **≥96%** | **≪1** (0.001–0.04) | — |
| FALSE (24,12,193) | 1.1% | 98.9% | 0.011 | 0.99 |
| LIQ⋆ (32,8,97) | 0.1% | 99.9% | 0.001 | 0.62 |
| LIQUID (24,12,73) | 0.4% | 99.6% | 0.004 | 0.016 |

So:
1. **within is negligible** vs the null `C²/p` and vs Off — the mult-2 cover does
   **not** create the Fano failure.
2. **(A1★) = bound `cross`**, i.e. weighted additive energy of configurations on
   `μ_{n/2}`.

Identity checked: `Off = within + cross` to machine precision.

---

## 3. δ-types: what relations?

For `ν≠μ` with `L(ν)=L(μ)`, set `δ=ν−μ ∈{−2..2}^N`, `Σδ=0`, `Σ δ_s s = 0`.
Classify by `(supp, L1, shape=sorted|δ|)`.

On n=16 (exact) and n=20/24 (sampled), mass spreads across many shapes; the
simplest large piece is

    supp=4, L1=4, shape=(1,1,1,1)
    ⟺  s_i + s_j = s_k + s_l      (two +1, two −1)

i.e. **additive quadruples in `μ_{n/2}`**. Also common: shapes with a `2`
(using a double-occupied site) and 6–8 term ±1 relations.

**FALSE vs LIQUID have similar δ-type spectra** (same shapes, comparable
fractions). The pathology is **not** a new relation type — it is an
**excess total energy** (`κp>1`), amplified by `C/p²`.

---

## 4. Reduced theorem target

**(A1★′)** Let `Γ=μ_{n/2}⊂F_p^*` and `𝒲` the set of weight-`w` occupancies
`ν:Γ→{0,1,2}` with `Σν=m`. Bound the weighted additive energy

    E(𝒲) := Σ_{ν,μ∈𝒲} w(ν)w(μ) 1_{L(ν)=L(μ)}
          = C + Off = C + within + cross

so that `cross ≤ C²/p + C·p·((1−δ)−M) − C − within`, or on dens≥10 with room
for M, simply

    cross − C²/p  ≪  C p      (enough for Q=O(1) after (☆)).

Equivalent completing-sum form:

    cross − C(C−1_eff)/p  = (1/p) Σ_{v≠0} (|A(0,v)|² − C_eff),

with `A(0,v)=Σ_ν w(ν) ψ(v L(ν))` the half-circle GF coefficient.

**Analytic toolkit:** additive energy of multiplicative subgroups / markov
spectra on `Γ` (Shparlinski–Shkredov–type bounds; Weil on
`Σ_{s∈Γ} ψ(v s)` and higher convolutions). Leading model case = energy of
`Γ` itself (4-term equations); need the 0-1-2 weighted lift.

**Negative check — bare E₄(Γ) does not track Q.** Measured additive energy of
`Γ=μ_{n/2}` itself:

| cell | E₄(Γ)/(N⁴/p) | Q |
|---|---|---|
| FALSE (24,12,193) | 3.69 | 0.99 |
| FALSE (32,8,353) | 3.88 | 0.59 |
| LIQUID (32,8,257) | 3.58 | 0.10 |
| LIQ⋆ (32,8,97) | 1.63 | 0.62 |
| LIQUID (24,12,73) | 1.56 | 0.02 |

`max_v|Σ_{s∈Γ}ψ(vs)|/√p ∈[0.46,0.76]` (Weil-friendly). High bare energy at
(32,8,257) with small Q shows the failure lives in the **weighted m-occupancy**
energy (and dens amplification), not in E₄(Γ) alone. Do not reduce past `𝒲`.

Pointwise Deligne on `A(0,v)` remains too weak for the constant (as before).

---

## 5. Completing sums / mult-2 GF  [DERIV]

    Off = C(C−1)/p + (1/p) Σ_{v≠0}(|A(0,v)|² − C),
    A(0,v) = [t^m] ∏_{s∈Γ}(1 + 2 t ψ(v s) + t² ψ(v s)²).

Mult-2 identity checked previously to `≲1e-10`.

---

## 6. Status

| item | status |
|---|---|
| Off−C²/p = C(Qp−1) | **[DERIV]** |
| dens amplifies bias | **[EMPIR]** |
| Off = within + cross; within negligible | **[DERIV]+[EMPIR]** |
| (A1★) ⇒ weighted additive energy on `μ_{n/2}` | **[DERIV]** |
| δ-type spectrum (quadruples + higher) | **[EMPIR]** |
| bare E₄(Γ) tracks Q? | **[EMPIR] NO** — must keep weighted `𝒲` |
| energy bound E(𝒲)−C²/p | **[OPEN]** — next proof step |
| (A2) M, (B) κ₄ | still separate |

C1 [OPEN].
