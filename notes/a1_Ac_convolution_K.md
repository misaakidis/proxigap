# (B★) = coherent B∗B on one μ_N-coset

*2026-07-24. Script: `experiments/a1_Ac_convolution_K.py`.
Parents: `a1_signed_bias_cosets.md`, `a1_subset_cancellation.md`. C1 [OPEN].*

---

## 1. Convolution identity  [DERIV]

Even `n`, `N=n/2`, `Γ=μ_N`. Write

    B(v,j) = Σ_{|S|=j ⊂ Γ} ψ(v Σ_{s∈S} s) = [t^j] ∏_{s∈Γ}(1 + t ψ(v s)).

Then the coset value of the quadratic-axis sum is the Cauchy product

    A_c = Σ_{j=0}^m B(c,j) B(c, m−j).                         (♡)

Same coset-constancy / reality as `A`: `B(·,j)` is constant on `F_p^*/Γ` and
real when `−1∈Γ` (`4|n`).

---

## 2. Sharp Cauchy on the worst coset  [DERIV + EMPIR]

Let `K(j) := max_{v≠0} |B(v,j)|/√C(N,j)` and

    L(c) := |A_c| / √(C p),
    L_null := Σ_j √( C(N,j) C(N,m−j) ) / √(C p),
    L_maj := Σ_j K(j) K(m−j) √( C(N,j) C(N,m−j) ) / √(C p).

Always `L(c) ≤ L_maj`. On every checked dens≥18 cell the **worst** coset
saturates:

    L_max = L_maj
    (up to `≲1%` on `(24,12,73)`).

So the Weil ratio of `A` is exactly the coherent sum of the `K`-profile — no
extra cancellation inside `(♡)`.

Null model `K≡1`: `L_null ≈ 0.18–0.29` on the four controls (★: `0.250`).
Effective growth: `K_eff := √(L_max / L_null)`.

| cell | L_max | L_null | K_eff | K(⌊m/2⌋) | K-profile |
|---|---|---|---|---|---|
| ★(32,8,97) | **1.93** | 0.25 | **2.78** | 2.94 | ↑ monotone |
| (24,12,97) | 1.33 | 0.25 | 2.30 | 2.35 | ↑ then flat |
| (32,8,193) | 0.63 | 0.18 | 1.89 | 1.95 | peak then ↓ |
| (24,12,73) | 0.26 | 0.29 | 0.94 | 0.92 | ↓ |

Taylor-(B) at ★ needs `L_max≲1.22` ⇒ `K_eff≲√(1.22/0.25)≈2.21`.
Measured `2.78` overshoots; good liquids sit under.

---

## 3. Alternating signs = anti-aligned coset  [EMPIR → DERIV sketch]

On ★'s giant coset `c=28`:

    B(c,j) = (−1)^j |B(c,j)|,     |B(c,j)| = K(j) √C(N,j)  (all j),

and `mean_{s∈Γ} ψ(c s) ≈ −0.43 < 0`. Because `m` is even,

    A_c = Σ_j B(j)B(m−j) = Σ_j |B(j)||B(m−j)| = L_maj · √(C p):

alternating signs **constructively** interfere in `(♡)`. (Odd/even cancellation
would require a sign defect.)

Same coset realises the global `K(j)` for every `j` (argmax may be another
representative of `cΓ`; magnitudes match).

So ★'s (B) failure is: **one anti-aligned μ_N-coset on which the Pascal
K-profile grows and stays phase-locked as `(−1)^j`.**

This is the same structural disease as FALSE liquids in `a1_subset_cancellation.md`
(monotone ↑ `K(j)`), now hitting criterion (B) through `A=B∗B` rather than
only RMS `Q`.

---

## 4. Reframes (B★)  [DERIV]

Equivalent targets (any one closes Taylor-(B) at ★):

1. **Profile:** `K_eff ≤ 2.21` on dens≥18 (or `K(j)` cannot grow past ~2.2
   coherently through weight `m`).
2. **Signs:** break global alternating lock on the anti-aligned coset
   (`Σ_j B(j)B(m−j) ≪ Σ |B(j)||B(m−j)|`).
3. **Direct:** `|Σ_j B(c,j)B(c,m−j)| ≤ 1.22 √(C p)` uniformly in `c`.

Live analytic route = Pascal decorrelation `(♠′)` on `Γ=μ_N`, now with a
**sharp numerical goalpost** from (B) (`K_eff≲2.2`), stronger than the old
(A1) mid-`K≲3` heuristic.

Mid-term alone is only ~25% of `|A|` — must control the full convolution, not
just `j=⌊m/2⌋`.

---

## 5. Status

| item | status |
|---|---|
| A=B∗B (♡) | **[DERIV]+checked** |
| L_max=L_maj on worst coset | **[EMPIR]** |
| ★ alternating + full K(j) lock | **[EMPIR]** |
| (B) ⇔ K_eff≲2.21 / break alt | **[DERIV]** |
| Pascal bound at that strength | **[OPEN]** |

C1 [OPEN].
