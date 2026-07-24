# Strategic review — (A1) ladder vs what actually closes C1

*2026-07-24. After the Pascal dead-end. Corrects course.*

---

## 1. Verdict on the recent ladder

| step | status | keep? |
|---|---|---|
| L4 = Fano headroom + remainder (A)+(B) | **solid** | YES — master reduction |
| F=Q+U+M; (A1★) Q≤(1−δ)−M−U | **solid** | YES |
| Q=Var(r)/C=(κp−1)(C/p²)+1/p | **solid** | YES |
| mult-2 GF / A=Σ B(j)B(m−j) / Q_M3 identities | **solid** | YES as tools |
| dens≥10 ⇒ Fano | **refuted** (expanded census) | NO as theorem floor |
| asymptotic Weil / pointwise (♠′) / Pascal cos | **wrong primary** | diagnostics only |
| period Lemma-X spine | **separate** | do not conflate |

We over-reduced (A1) into a pointwise cancellation claim on peeled sets and then
tried to induct on `|cos(v)|`. That route is dead (max|cos|≈1 always). The
identities remain useful; the **proof strategy** was chasing the hardest
pointwise form of a mean-square debt, in a regime that is not even asymptotic.

---

## 2. Structural fact: dens≥10 is finite for fixed (n,m)

`dens = C(n,m)/(p² · 2 log p) ≥ D` ⇒ `p ≲ O(√C)`. For fixed prize `(n,m)`,
only finitely many primes with `n|(p−1)` can be dense. Example:

| (n,m) | dens≥10 primes (enumerable) |
|---|---|
| (24,12) | 73, 97 |
| (32,8) | 97, 193, 257 |
| (20,10) | 41 |

So the dens band is a **finite checklist** for bounded `(n,m)`, not a large-`p`
Weil limit. Asymptotic exponential-sum bounds are the wrong first tool for
prize-range (A).

---

## 3. Expanded finite census  [EMPIR — corrects dens≥10]

Script: `experiments/a1_finite_dens10_census.py` (even `n≤32`, `m≤n/2`,
`C≤1.2e7` — brute-force enumerable).

**72** dens≥10 cells:

| class | count | examples |
|---|---|---|
| F<1, F₀≤0.76 | 70 | prior liquids |
| F≥1 at dens≥10 | **2** | **(28,9,197)** dens=16.8 Q=1.06 M=0.50; **(30,8,211)** dens=12.3 Q=0.08 **M=1.89** |

**Hypothesis `dens≥10 ⇒ F≤0.76` is REFUTED.**

Raised empirical floor on this enumerable set:

| floor | dens≥ floor cells | F≥1 left |
|---|---|---|
| 10 | 72 | 2 |
| 15 | 62 | 1 |
| **18** | 55 | **0** |
| 20 | 52 | 0 |

Caveat: `C>1.2e7` (e.g. `(32,16)`) not brute-forced; floor may need
re-check with streaming/FFT methods there.

New fails confirm earlier debts: (28,9,197) is **Q-heavy**; (30,8,211) is
**M-heavy**. Closing only mid-j `(♠′)` would not have killed the M-fail.

---

## 4. Correct priority order (reoriented)

**P0 — Liquid predicate.** Replace dens≥10 by a floor that survives the finite
census (`dens≥18` or `≥20` on enumerable prize cells), or a structural
criterion (e.g. `F₀≤1−δ` with explicit exceptional list). Bank exceptions
`(28,9,197)`, `(30,8,211)` alongside prior FALSE at dens∈[6,10).

**P1 — Criterion (B) / κ₄.** On dens≥18 liquids, Fano holds in-census including
⋆`(32,8,97)` at F≈0.76 — but L4 still fails there by **κ₄**. This is the live
obstruction for windowed L4 inside the true-liquid Fano set. **Highest leverage
for C1 completion in the dense band.**

**P2 — (A2) mixed mass M.** Required to understand M-dominated fails
(`(30,8,211)`, `(32,8,353)`) and any attempt to push the floor below ~18.

**P3 — (A1) mean-square only as needed.** Prefer direct mean-square / finite
verification on the Q-heavy exceptions over pointwise `(♠′)` / Pascal peel.
Keep Q_M3 / B-convolution as optional analytic machinery, not the spine.

**P4 — Do not** continue worst-case Pascal, unweighted δ-norms, bare E₄(Γ), or
L¹ `meanW`. Do not merge with period/`pQ_NP` Lemma X unless a precise bridge
appears.

---

## 5. What “done” looks like for dense-band C1

1. Liquid predicate with **no false liquids** on the prize finite dens band
   (proved or exhaustively checked + stated exceptions).
2. **(B)** windowed remainder / κ₄ control on that liquid set (handles ⋆).
3. Then L4 ⇒ N̄ bound ⇒ C1 in the dense band off Exc.

(A1)/(A2) are supporting debts for lowering the dens floor or removing
exceptions — not the current bottleneck once dens≥18.

C1 [OPEN].
