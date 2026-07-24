# μ=6 structure — and why L≤1.22 cannot hold at ★

*2026-07-24. Script: `experiments/a1_mu6_structure.py`.
Parent: `a1_newton_gauss_S.md`. C1 [OPEN].*

---

## 1. Plancherel on the coset vector  [DERIV]

`S_c = Σ_{s∈μ_N} ψ(c s)`, `c` runs over `F_p^*/μ_N` (`μ=(p−1)/N` values).
When `−1∈μ_N` (`N` even), each `S_c∈ℝ`. Exact identities:

    Σ_c S_c = −1,
    Σ_c S_c² = p − N.                                 (P)

Checked on ★ / `(24,12,73)` / `(20,10,61)`.

For `μ=6` one has `p = 6N+1`, hence `‖S‖² = 5N+1`. Cauchy extremum:

    S_min ≥  (−1 − √(5(6(p−N)−1)))/6,

★: bound `≳ −8.37`, measured `−6.93` (not extremal).

---

## 2. Newton drive is a walk on C_μ  [DERIV]

Identify `F_p^*/μ_N ≅ C_μ`. Then `π_k = S(kv) = S_{α + dlog(k)}`, where `α`
is the coset of the starting `v`. The sequence feeding Newton is the
**translate of the fixed vector `S` along the addition table of `dlog(k)`**.

★ worst walk (`m=8`):

    cosets = (3,1,1,5,4,5,4,3),
    π      = (−6.93, −2.08, −2.08, +3.58, −1.02, +3.58, −1.02, −6.93).

Starts and ends on the unique deep spike `S_3=−6.93`; only 4 of 6 cosets appear.

---

## 3. μ=6 + p≡1 (mod 4) ⇒ 2-angle family  [DERIV]

Characters trivial on `μ_N` have orders dividing 6. With `G(χ₂)=√p`
(`p≡1 mod 4`) and `G(χ̄)=conj G(χ)`:

    S_j = 1/6 ( −1 + (−1)^j √p + Σ_{r∈{1,2,4,5}} ω^{−rj} G_r ),
    ω = e^{2πi/6}.

Only `θ_1=arg G(χ_N)` and `θ_2=arg G(χ_{2N})` are free in this model.
★ spike decomposition:

    S_* = −1/6 + quad(−1.64) + other(−5.12);

~74% of the spike is non-quadratic Gauss alignment.

**Angle scan (model, not theorem):** over a `72²` grid of `(θ_1,θ_2)` at
★'s `(N,m,p)`, `L_max` ranges `0.02–4.87`; fraction `≤1.22` is only ~63%.
★'s true angles give `L=1.93` (~76th percentile). Free-angle majorants
**cannot** prove Taylor-(B) at these parameters — need real Gauss angles
(Stickelberger) or a different certificate.

Same `μ=6` liquid `(24,12,73)` has true `L=0.26` while free-angle max is
huge: the actual angles sit in a good chamber; ★'s do not.

---

## 4. Unique prime for (32,8) at μ=6  [DERIV]

`μ=(p−1)/16=6` ⇒ `p=97` — **the only prime**. Small-μ casework for
`(n,m)=(32,8)` is a single cell: ★ itself. Direct computation already gives

    L_max(★) = 1.93  >  1.22 = Taylor-(B) η-budget.

---

## 5. Goalpost correction  [DERIV]

The previous ask “prove `L≤1.22` on dens≥18 (including ★)” is **false as a
uniform statement**: ★ violates it, and that violation is exactly why
Taylor-(B) fails (`η`-term / axis `m₄`).

Live options for dense-band L4:

1. **Exception certificate.** Keep dens≥18 liquids with Taylor-(B), and list
   ★ (possibly a short finite list) as Taylor-(B) exceptions, relying on the
   already-checked `N̄≤poisMax` (C1 max / no BEC) for those cells.
2. **Non-Taylor (B) at ★.** Bound the CGF remainder on `[0,θ*]` without the
   `|κ₄|θ*²/(24λ)` proxy — e.g. truncate at higher order or use the exact
   axis multiplet contribution with a softer window.
3. **Do not** chase a Weil/Newton proof of `L≤1.22` at ★ — refuted numerically.

Structural tools from §§1–3 (Plancherel, C_μ walk, 2-angle form) remain the
right language for any non-Taylor bound or exception classification.

---

## 6. Status

| item | status |
|---|---|
| Plancherel (P) | **[DERIV]+checked** |
| π-walk on C_μ | **[DERIV]+checked** |
| μ=6 ⇒ 2-angle model | **[DERIV]** |
| L≤1.22 at ★ | **[REFUTED]** (L=1.93) |
| free-angle ⇒ Taylor-(B) | **[REFUTED]** |
| exception list vs non-Taylor (B) | **[OPEN]** — next |

C1 [OPEN].
