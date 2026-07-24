# Criterion (A1) — Q = Var(r)/C for the quadratic fibre r(k)=#{S:Σa²=k}

*2026-07-24. Script: `experiments/a1_quadratic_axis.py`. Follows
`fano_floor_chars_probe.md`. C1 [OPEN].*

---

## 1. Exact reduction  [DERIV]

`A(0,v)=Σ_{|S|=m} ψ(v q(S))` with `q(S)=Σ_{a∈S} a²`, and `r(k)=#{S:q(S)=k}`, `C=C(n,m)`.

By Parseval on `F_p`:

    Σ_v |A(0,v)|² = p Σ_k r(k)²,
    Σ_{v≠0} |A|² = p Σ_k r(k)² − C².

Hence the quadratic-axis Fano mass is

    Q := (1/(C p²)) Σ_{v≠0} |A(0,v)|²
       = Σ_k r(k)² /(C p) − C/p²
       = Var(r) / C.                         (★)

Identity machine-checked to `≲1e-13`. Also `F_r := Var(r)/λ_r` with `λ_r=C/p`
satisfies `F_r = p Q`.

Uniform `r` (`r≡C/p`) ⇒ `Q=0`. Poisson `r` ⇒ `F_r=1` ⇒ `Q=1/p` (negligible).
So (A1) is exactly: **the 1D quadratic occupation field `r` is not too clumped.**

Full Fano splits as `F₀ = Q + U + M` (axis-v + axis-u + mixed). Measured `U≈0`
always.

## 2. Measurements

| cell | class | dens | F | Q | U | M | Q/F₀ | F_r |
|---|---|---|---|---|---|---|---|---|
| (24,12,193) | FALSE | 6.9 | 2.13 | **0.99** | 0.00 | **1.14** | 0.46 | 191 |
| (32,8,353) | FALSE | 7.2 | 2.48 | **0.59** | 0.01 | **1.89** | 0.24 | 207 |
| (24,12,73) | LIQUID | 59 | 0.34 | 0.02 | 0 | 0.33 | 0.05 | 1.1 |
| (24,12,97) | LIQUID | 31 | 0.38 | 0.23 | 0 | 0.16 | 0.58 | 22 |
| (32,8,193) | LIQUID | 27 | 0.52 | 0.04 | 0 | 0.48 | 0.07 | 7.5 |
| (32,8,257) | LIQUID | 14 | 0.47 | 0.10 | 0 | 0.38 | 0.20 | 24 |
| (32,8,97) | LIQUID⋆ | 122 | 0.76 | **0.62** | 0 | 0.14 | 0.81 | 60 |

⋆ same ultra-dense cell that soft-failed the L4 CGF window / κ₄ headroom.

## 3. Verdict

1. **(★) stands:** Q = Var(r)/C for the quadratic subset-sum fibre.
2. **False liquids inflate both Q and M** — quadratic axis is not the whole Fano
   failure; mixed `(u,v)` mass is often larger (`M~1–2`). Full (A) needs mixed too.
3. **Correct goalpost is (A1★), not Q≤½.** Liquid needs `F₀=Q+U+M≤1−δ`, i.e.
       Q ≤ (1−δ) − M − U.
   ⋆`(32,8,97)` has `Q=0.62>½` but `F₀=0.76<1` — Fano OK; L4 fails on κ₄.
   Old working target `Q≤½` wrongly branded ⋆ as an (A1) failure.
4. **Analytic meaning:** `r` is the pushforward of uniform m-subsets of `μ_n` under
   `S↦Σa²`. Bounding mean-square of `A(0,v)` / collision bias of `r` is cleaner
   than the full 2D field, but must leave budget for M.

## 4. Next sheaf/analytic targets (ordered)

1. **(A1★)** Mean-square / pair bound so `Q ≤ (1−δ)−M−U` on dens≥10 (census floor).
2. **(A2)** Bound mixed mass `M` — needed for false liquids and full (A).
3. **(B)** Windowed κ₄ / CGF remainder on `{dens≥10, F<1}` (⋆ fails here).

See `a1_bound_strategy.md` and `a1_headroom_budget.py`.

C1 [OPEN].
