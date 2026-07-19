# Target B4: \(w=2\) Vinogradov mean value on \(\mu_s\)

*2026-07-19. Next load-bearing lemma on the Boneh←(G) path
(`boneh_to_gram.md` §6). (G) is proved (`theorem_G_tame.md`); B2_weak is
proved for \(d\le p^{1/4-\varepsilon}\). Full B4 at \(s\sim\sqrt p\) still needs
B2_assemble + A3 (`prove_A3_pert.md`).*

---

## Statement

Let \(p\) be an odd prime, \(s\mid(p-1)\), \(\mu_s\subset\mathbb F_p^\times\), and
\[
P(\xi_1,\xi_2)=\sum_{a\in\mu_s}\psi(\xi_1 a+\xi_2 a^2),\qquad
R_k=\frac1{p^2}\sum_{\xi\in\mathbb F_p^2}\lvert P(\xi)\rvert^{2k}.
\]
Write \(D_k\) for the multiset-diagonal count (\(\sim k!\,s^k\)) and
\(N_k=s^{2k}/p^2\) for the annealed main term.

> **Target (B4, \(w=2\)).** Under B2_assemble and A3,
> \[
> R_k=(1+o(1))\bigl(D_k+N_k\bigr)
> \]
> as \(p\to\infty\) along \(s\sim\sqrt p\) (i.e. \(d=(p-1)/s\sim\sqrt p\)), for all
> \(k\le(\log p)^{O(1)}\).

Equivalently: the number of solutions
\[
\sum_{i=1}^k a_i=\sum_{i=1}^k b_i,\qquad
\sum_{i=1}^k a_i^2=\sum_{i=1}^k b_i^2,\qquad a_i,b_i\in\mu_s
\]
is \((1+o(1))(D_k\cdot p^2+s^{2k})\) after accounting for the \(\xi\)-average —
diagonal coincidences plus random collisions, **no extra main term**.

## Already known

| \(k\) / range | status |
|---|---|
| \(k\le 2\) | elementary / Lean — no (G) needed |
| each non-paired \(\lvert F_3\rvert\ll p^{5/2}\) | **[THM]** G_tame |
| \(R_3\) for \(d\le p^{1/4-\varepsilon}\) | **[THM]** B2_weak |
| \(R_3\ll s^{4-1/9}\) (\(s\ll\sqrt p\)) | **[THM]** B2_MM (Mudgal) |
| \(R_3\) for \(d\sim\sqrt p\) sharp | **[OPEN]** B2_assemble |
| all \(k\), \(d\sim\sqrt p\) | **[OPEN]** A3 after B2_assemble |

## What literature gives (short of B4)

- **Mudgal–Mansfield** (QJM 2024): quadratic Vinogradov in \(\mathbb F_p\) with a
  power saving at \(s\sim\sqrt p\) — **not** full \(D_k+N_k\), and not packaged
  as \(R_k\) for the subgroup sum \(P\) (`lit_sweep13` Strand 3).
- Fixed-\(d\) Gram theorems: special cases of (G), hence of classwise \(F_3\),
  not coherent assembly at \(d\sim\sqrt p\).

## Dependency

```
(G)  ──►  |F_3| ≪ p^{5/2} each class          [THM]
  │
  ├──triangle──►  R_3 for d ≤ p^{1/4−ε}         [B2_weak THM]
  │
  └──B2_assemble──►  R_3 at d ∼ √p              [OPEN]
         │
         └──A3──►  R_k = D_k+N_k all k           [B3 OPEN]
                    │
                    └──►  B4 as stated
                            │
                            └──►  B5: coding lemma → |Λ| or N_t
```

## Checkable corollary (before full B4)

For each fixed \(k=3,4,5\) and primes with \(s\approx\sqrt p\), measure
\[
\frac{R_k}{D_k+N_k}\in[c,C]
\]
(`experiments/b4_moment_ratio.py`; \(D_k\approx k!\,s^k\)). B4 predicts
this ratio \(\to 1\). Failure at some \(k\) falsifies B2_assemble or A3 upstream.

### Measured 2026-07-19 (`b4_moment_ratio.py`)

| \(p\) | \(s\) | \(s/\sqrt p\) | \(R_3/(D_3+N_3)\) | \(\eta=\lvert R_3-(D_3+N_3)\rvert/(D_3+N_3)\) | \(R_6/(D_6+N_6)\) |
|---|---|---|---|---|---|
| 73 | 8 | 0.94 | 0.81 | \(1.9\cdot 10^{-1}\) | 0.44 |
| 101 | 10 | 1.00 | 0.84 | \(1.6\cdot 10^{-1}\) | 0.46 |
| 163 | 18 | 1.41 | 0.92 | \(8.4\cdot 10^{-2}\) | 0.86 |
| 257 | 16 | 1.00 | 0.91 | \(9.5\cdot 10^{-2}\) | 0.76 |
| 577 | 24 | 1.00 | 0.96 | \(4.4\cdot 10^{-2}\) | 1.00 |

**Reading.** Ratios sit in \([0.8,1]\) at the seed \(k=3\) and improve as \(p\)
grows at \(s\sim\sqrt p\); \(\eta(p)\) drops from \(\sim 0.2\) to \(\sim 0.04\).
Consistent with B2_assemble / A3-pert (no falsification). Caveat: \(D_k=k!\,s^k\)
is the leading diagonal, not the exact combinatorial \(D_k\).
