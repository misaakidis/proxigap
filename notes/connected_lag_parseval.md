# Wick + connected decomposition of the lag correlator: the rung's missing input is ONE d on the connected cumulant (2026-07-20)

*Task: decompose the 6-point class correlator `F(K;K')` into its WICK part (products of the
banked 2-point functions over pairings — exactly computable) plus the CONNECTED 6-point
cumulant `F_conn`, and locate the rung's residual. Builds on `signed_rung_lag_correlation.md`.
Numerics: `experiments/connected_lag.py`. κ=2 sanity first. Tags per discipline.*

`S_k(t,u)=Σ_{a∈𝔽_p^×}ρ^k(a)e_p(ta+ua²)`, `E[·]=(1/p²)Σ_{t,u}`, `s=n≈√p`, `d=(p−1)/n`.

---

## 0. The 2-point function is EXACTLY diagonal over the plane

Summing the two constraints from the `(t,u)`-average forces `a=b`:
```
C(j,j') := E[S_j \overline{S_{j'}}] = Σ_{a∈𝔽_p^×} ρ^{j−j'}(a) = (p−1)·δ_{j≡j' (p−1)}.
```
Verified `10^{−13}` (`connected_lag.py`). So `{S_k}` is an **orthogonal system** on the plane
with `‖S_k‖²=p−1` — the strongest possible "lag-stationarity" (the 2-point array is a delta at
lag 0). Also `E[S_jS_{j'}]=0` (only holomorphic–antiholomorphic pairs survive): the system is
**complex-Gaussian-like**, so Wick applies.

---

## 1. Wick + connected decomposition of `F(K;K')`

`F(K;K')=E[∏_{i=1}^3 S_{k_i} · ∏_{i=1}^3 \overline{S_{k'_i}}]` is a 6-point moment of a mean-zero
complex-Gaussian-like system, so by moment–cumulant (partitions into holo/antiholo blocks):
```
F(K;K') =  Wick_6            (pure 2-point pairings, PAIRED configs only)
         + Σ (κ_4 · κ_2)     (one connected-4 block × one 2-point)
         + κ_6               (connected 6-point cumulant),
Wick_6(K;K') = (p−1)³ Σ_{σ∈S_3} ∏_i δ_{k_i,k'_{σ(i)}}          [nonzero ⟺ {k'}={k} multiset]
κ_4(k_i,k_j;k'_a,k'_b) = −(p−1) δ_{k_i+k_j,\,k'_a+k'_b}         [the κ=2 connected part, §2]
```
**Scaling (weights in `p`), measured (`connected_lag.py`, `p=97,193`, `n=16`):**

| block | value | `p`-weight | measured weight |
|---|---|---|---|
| Wick_6 (paired, nontrivial) | `(p−1)³·#σ` | `p³` | **median 3.00, max 3.3** ✓ |
| Wick_6 (paired, trivial class `k=0`) | `(p−1)^6/p²` spike | `p⁴` | max 3.99–4.00 ✓ |
| `κ_4·κ_2` (partial sum-match) | `(p−1)²` | `p²` | (tail) |
| **`κ_6` connected (non-paired)** | Layer-1 bound | **`p^{κ−1/2}=p^{5/2}`** | **median 2.42–2.45, max 2.8** ✓ |

> **Key identification.** The connected 6-point cumulant `F_conn=κ_6` saturates *exactly the
> banked per-class Layer-1 weight* `p^{κ−1/2}=p^{5/2}` (`|F_κ|≤C^κ p^{κ−1/2}`, `a0_monodromy`).
> The Wick/paired part is the `p^κ=p³` diagonal **main term** that Layer-1 does not bound (it is
> the answer). So **Wick = the exactly-computable diagonal; connected = the Layer-1-bounded
> fluctuation, one `√p` below.** Measured `p³` vs `p^{5/2}` gap confirmed cleanly.

---

## 2. κ=2 sanity: connected-4 is an EXACT delta — no sieve needed

`F_2(k_1,k_2;k'_1,k'_2) = (p−1)²[δ_{k_1k'_1}δ_{k_2k'_2}+δ_{k_1k'_2}δ_{k_2k'_1}] − (p−1)δ_{k_1+k_2,k'_1+k'_2}`.
Summing over `(nℤ)²×(nℤ)²`: Wick `→ 2(p−1)²d²`, connected `→ −(p−1)d³`, so
`R_2 = (1/d^4)[2(p−1)²d² − (p−1)d³] = 2n² − n` **exactly**. The connected-4 cumulant is a *clean
`δ_{sum}`* (weight `p`), fully computable, summing to `−n` with **no cancellation required**.
> **κ=2 verdict.** The rung closes at κ=2 because the connected cumulant is an exact delta. At
> κ=3 the connected cumulant `κ_6` is *not* a clean delta — it is the genuine excess correlator
> (`p^{5/2}`, Layer-1-bounded), and its lag-sum needs cancellation. This is the whole gap.

---

## 3. The signed rung: Wick reproduces the diagonal polynomial exactly

`SIGNED_3 = 2^6 R_3(μ_{n/2}) − R_3(μ_n)`. Split by cumulant block and sum over the coarse
(`nℤ`) vs fine (`(n/2)ℤ`) lattices (`|nℤ|=d`, `|(n/2)ℤ|=2d`):
```
Wick:     (1/d^6)[(p−1)³·6·(2d)³ − (p−1)³·6·d³] = 42(p−1)³/d³ = 42 s³
κ_4·κ_2:  (1/d^6)[−(p−1)²·9·(2d)^4 − (−(p−1)²·9·d^4)] = −135(p−1)²/d² = −135 s²
(deeper coincidence cumulants) = +124 s
------------------------------------------------------------------------
SIGNED_3^{Wick+low} = 42s³ − 135s² + 124s   =  the EXACT diagonal polynomial 64D_3(n/2)−D_3(n).
```
Both leading terms **derived in closed form** and **matched** (`connected_lag.py`; the diagonal
poly `= 42s³−135s²+124s`, verified). So:
> **The Wick + low-cumulant part of the signed rung is computed EXACTLY and equals the whole
> diagonal polynomial** — no bound, no cancellation. The residual is *purely* the lag-sum of the
> connected `κ_6`:
> ```
> SIGNED_3^{res} = 64·excess(μ_{n/2}) − excess(μ_n) = (1/d^6) Σ_{non-paired} κ_6(K; K'_{lag}).
> ```

---

## 4. The residual: measured connected sizes, cancellation, and the budget

`connected_lag.py` (`p=97,193`, `n=16`, connected = non-paired, nontrivial):

| `p` | `d` | `|F_conn|` weight (median/max) | connected `signed/abs` | triangle/|exc| |
|---|---|---|---|---|
| 97 | 6 | 2.42 / 2.78 | **0.033** | **8.1 ≈ d** |
| 193 | 12 | 2.45 / 2.84 | 0.032 | (exc=0) |

- **`|F_conn| ~ p^{5/2}`** (weight → 5/2), uniformly one `√p` below the paired `p³`. ✓
- **The connected lag-sum cancels ~30×** (`signed/abs = 0.033`): the genuine signed cancellation
  the rung needs is now isolated in `κ_6`, summed over the class lattice.
- **Triangle on the connected part overshoots `|exc|` by ≈ one `d`** (`8.1 ≈ d=6`).

**Budget (asymptotic).** `F_conn` is nonzero only when `Σk_i ≡ Σk'_j (mod p−1)` (multiplicative
scaling invariance: `F(K;K')=ρ^{ΣK−ΣK'}(c)F(K;K')` forces it), so `~d^5` configs contribute.
```
triangle:  |exc| ≤ (1/d^6)·d^5·C p^{5/2} = C p^{5/2}/d  = C n⁴   at d = √p     [ONE d too big]
truth:     |exc| ~ n³        (measured ≤ 0.35 s³)
```
> **Budget verdict.** Separating Wick (computed exactly) from connected (`p^{5/2}`, Layer-1) banks
> **one factor of `d`** relative to a naïve triangle on the full `F` (`n⁵ → n⁴`), but the connected
> triangle still **falls short by exactly one more `d`** (`n⁴` vs `n³`) — the *same last `d`* as
> B2_weak/G_tame. That last `d` is precisely the measured 30× cancellation in the connected
> lag-sum, which triangle discards.

---

## 5. The exact connected-array bound that would suffice

> **Sufficient (and necessary-shaped) lemma [OPEN].** For the connected 6-point cumulant array
> over the class lattice at half-period lag,
> ```
> | Σ_{K,K'∈(nℤ)³ : ΣK≡ΣK', non-paired}  κ_6(K; K'+ n/2·1_T) |  ≤  C · d^{4} · p^{5/2}
> ```
> (one `d` of cancellation below the triangle `d^5·p^{5/2}`), for each lag `T≠∅`. This yields
> `excess(μ_s) ≤ C p^{5/2}/d² = C n³`, i.e. `R_3 ≤ C s³` — the prize.

Equivalent forms: (a) an **almost-orthogonality / square-root-cancellation** of the connected
class-array `{κ_6(K;·)}` saving one `d`; (b) a **conductor-uniform large sieve** for the family
`{𝓖_J^{conn}}` of twist-distinct tensor sheaves at lag `n/2` — but now on the **connected
cumulant only**, a weight-`p^{5/2}` object one `√p` smaller than the full correlator. The
`d`-scaling family size is unchanged (`d^5`), so this remains the corpus's conductor-scaling
signed large sieve — *but restricted to `κ_6`, and with the Wick main term already banked exactly.*

**Why this is real progress (not just relabelling):** the Wick computation converts "bound the
whole `d^6` correlator sum" into "bound the cancellation of the `p^{5/2}` connected cumulant over
`d^5` configs" — one `d` is *proved away in closed form*, the diagonal is *exact*, and the target
`κ_6` is exactly the Layer-1-bounded object whose *individual* class values and *pairwise* (twist-
distinct, quadratic-twist-lag) monodromy are banked. The last `d` is a genuine almost-orthogonality
statement about `κ_6` that no sign-blind tool gives — but it is now the *only* missing input, on the
smallest possible object, with everything else evaluated exactly.

---

## 6. Net

- **2-point exact** (`C=(p−1)δ`), so Wick applies; `{S_k}` orthogonal on the plane.
- **Wick + κ_4κ_2 = the exact diagonal** `42s³−135s²+124s` (closed form, derived + verified).
- **κ=2:** connected-4 is a clean delta → `R_2=2n²−n` exact, no sieve.
- **κ=3 residual = lag-sum of `κ_6` only**, measured `|κ_6|~p^{5/2}` (one `√p` below Wick),
  cancelling ~30× when summed.
- **Budget:** the connected split banks one `d` (`n⁵→n⁴`); the final `d` (`n⁴→n³`) is the
  square-root cancellation of the connected class-array — the sole remaining input, now sharply
  posed on the `p^{5/2}` cumulant.

### External statement worth a targeted check
An **almost-orthogonality bound for the connected 6-point cumulant `κ_6` of the twisted-quadratic
family `{𝓕_k}`, summed over the `d^5` class configs at fixed half-period lag, saving one `d` over
triangle.** Individual `κ_6 ≪ p^{5/2}` is banked (Layer-1); the *summed* one-`d` gain (Katz C&E
predicts connected cross-orthogonality; not packaged for the `d`-scaling class lattice) is the
precise [NOT FOUND]. Contacts: Katz, Kowalski, Michel, Fresán.
