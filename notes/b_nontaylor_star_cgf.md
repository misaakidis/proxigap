# Non-Taylor at ★ — exact CGF window vs L4 / max

*2026-07-24. Script: `experiments/b_nontaylor_star_cgf.py`.
Parents: `b_exception_certificate.md`, `l4_window_reduction.md`,
`l4_saddle_cgf_probe.md`. C1 [OPEN].*

---

## 1. What was asked

Can exact windowed CGF

    K(θ) = log E_z[e^{θ(G−λ)}]

save ★ for L4 / max without the Taylor surrogate `|κ₄|θ*²/(24λ)`, and without
treating ★ as a bare max-check exception?

Deterministic Markov (empirical measure):

    #{z: G(z) ≥ λ+t}  ≤  N_z exp( −sup_θ (θ t − K(θ)) ).

---

## 2. Measurements at ★(32,8,97)

| quantity | value |
|---|---|
| θ* | 0.128 |
| F | 0.76 |
| c* := max_{[0,θ*]} K/(θ²λ/2) | **1.37** |
| R/headroom max on [0,θ*] | **2.53** |
| N̄ / poisMax | 0.988 |
| ub(t=poisMax−λ) on [0,θ*] | **5.57 > 1** |
| minimal t with ub<1 on [0,θ*] | 156.5 |
| certified ceiling λ+t | **1274** (= poisMax+13) |
| actual N̄ | 1246 |

Same probe on good liquids: `c*∈[0.37,0.63]`, ub(poisMax)≪1, strict L4 holds.

---

## 3. Verdicts  [EMPIR + DERIV]

1. **Strict windowed L4 fails at ★** (`c*=1.37>1`). Exc_B is an L4 exception,
   not only a Taylor-proxy exception. Matches `l4_window_reduction.md`.

2. **Large-θ Chernoff is circular.** For `θ≳0.2`, `K(θ)≈θ(N̄−λ)+log(#max/N_z)`
   (max-dominated). Bounds at `θ≫θ*` that “prove” `N̄<poisMax` use the max
   inside `K` — not a proof route.

3. **Exact-K Markov on the honest window `[0,θ*]`** does **not** reach
   `poisMax` (ub=5.57), but does certify

       N̄ ≤ 1274 ≈ poisMax + 1.1%,

   a soft max bound from the measured CGF. Still weaker than the direct check
   `N̄≤poisMax` already used in Exc_B.

4. **Soft Gaussian envelope `c* θ²λ/2`** is too crude (`Nz^{1−1/c*}>1` at
   poisMax). Exact `K` is better than `c*`·Gauss but still short of poisMax
   inside `[0,θ*]`.

---

## 4. Consequence for the certificate

Keep **Exc_B = {★}** with **direct** `N̄≤poisMax` as the dense-band max path.

Non-Taylor analytic work, if pursued, must bound `K` on `[0,θ*]` at a strength
**between** Taylor (far too weak) and strict L4 (false at ★) — e.g. prove
`c*≤1.4` and accept a soft poisMax factor, or prove `K` well enough that
windowed Markov reaches `t=√(2λ log N_z)`. That is optional; it does not block
the max certificate.

Do not advertise large-θ empirical Chernoff as a non-circular proof.

---

## 5. Status

| item | status |
|---|---|
| strict L4 at ★ | **[FAIL]** c*=1.37 |
| Taylor-(B) at ★ | **[FAIL]** (prior) |
| large-θ Chernoff ⇒ poisMax | **[CIRCULAR]** |
| exact-K on [0,θ*] ⇒ soft ceiling ~poisMax+1% | **[EMPIR]** |
| Exc_B direct max check | **[KEPT]** |
| analytic non-Taylor L4/soft-max | **[OPEN]** optional |

C1 [OPEN] — dense-band **max** certificate unchanged; L4-through-★ still open.
