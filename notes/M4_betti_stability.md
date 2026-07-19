# M4/M5: Betti stability on the matching hypersurface

*2026-07-19. Load-bearing gap for (G) uniform in \(d\)
(`prove_G_matching_variety.md`). Probes: `experiments/m4_betti_probe.py`,
`experiments/m4_partial_strata.py`.*

---

## Target

For non-paired selection-resonant \((J,J')\), the sheaf on
\[
V:\ \sum_{i=1}^3 a_i^2=\sum_{i=1}^3 b_i^2\subset(\mathbb G_m)^6
\]
with coefficients \(\chi_J\overline{\chi_{J'}}\otimes\mathcal L_\psi\) is mixed of
weight \(\le 5\) with Betti sum \(\le B\) **independent of \(d\)**. Then Katz +
Deligne give (G) for all \(d\le p^{1/2+\varepsilon}\).

---

## Stratification of \(V\) [LEMMA]

Partition \(V(\mathbb F_p)\) by coincidence type:

| stratum | condition | dim | Deligne scale if char nontrivial |
|---|---|---|---|
| **Generic** \(V^\circ\) | no collapsing coincidence | 5 | \(p^{5/2}\) |
| **Single** \(V_1\) | exactly one value-coincidence \(a_i=b_j\) | 4 | \(p^2\) |
| **Signed diagonal** \(V_{\pm\sigma}\) | \(b_i=\varepsilon_i a_{\sigma(i)}\) | 3 | \(p^{3/2}\) |
| **Permutation diagonal** \(\Delta_\sigma\) | \(b=\sigma(a)\) | 3 | \(p^{3/2}\) |
| **Double** | two value-coincidences | — | collapses into signed diagonal |

**Double coincidence collapses.** If \(b_1=a_1\) and \(b_2=a_2\), matching forces
\(b_3=\pm a_3\). No independent double stratum (measured
\(|S_{\mathrm{double}}|=0\) after excluding signed diagonals).

**Singular locus.** The quadric cone is smooth on \(\mathbb G_m^6\); residual
singularities sit in lower-dimensional closed sets already in the table.

---

## When a stratum can be large [LEMMA]

Dimension-\(k\) stratum \(\Rightarrow\) size \(\asymp p^k\) only if the restricted
character is geometrically trivial; else Katz/Deligne \(\Rightarrow O(p^{k/2})\)
with constant depending on degrees, **not on \(d\)**.

- **Diagonals (perm / signed):** trivial character iff \(J\sim J'\) (up to sign
  2-torsion) \(\Rightarrow\) paired main term \(\asymp p^3\). If \(J\not\sim J'\),
  then \(O(p^{3/2})\), negligible vs \(p^{5/2}\).
- **Single coincidence:** residual sum on a 4-fold; for \(J\not\sim J'\) still
  \(O(p^2)\le p^{5/2}\).
- **Generic:** top stratum at \(p^{5/2}\); needs purity / bounded Betti (last
  open piece of M4).

**Corollary.** Exceeding Deligne \(p^{5/2}\) requires a trivial-character
dimension-3 diagonal, which occurs **iff** \(J\sim J'\). Non-paired classes
have no \(p^3\) term from any stratum above.

---

## Empirics

### A. Total vs \(d\) (`m4_betti_probe.py`)

Non-paired \(\lvert S_{\mathrm{match}}\rvert/p^{5/2}=O(1)\) for \(d=3\ldots 10\);
paired tracks \(\asymp\sqrt p\).

### B. Stratum split (`m4_partial_strata.py`)

| \((p,d,J,J')\) | paired? | \(\lvert S_{\mathrm{perm}}\rvert/p^{3/2}\) | \(\lvert S_{\mathrm{perm}}\rvert/p^3\) | \(\lvert S_1\rvert/p^2\) | \(\lvert S^\circ\rvert/p^{5/2}\) |
|---|---|---|---|---|---|
| \(13,4,(000),(022)\) | no | 8.2 | 0.17 | 6.2 | 1.33 |
| \(13,4,(000),(000)\) | yes | 195 | **4.15** | 34 | 4.39 |
| \(13,3,(000),(012)\) | no | 8.2 | 0.17 | 5.7 | 0.55 |
| \(17,4,(000),(022)\) | no | 10.0 | 0.14 | 5.4 | 0.50 |
| \(17,4,(011),(002)\) | no | 6.4 | 0.09 | 1.9 | 0.55 |

Non-paired: each stratum at its Deligne scale with \(O(1)\) ratio. Paired: perm
dominates at \(p^3\).

---

## Status

| item | status |
|---|---|
| Stratification of \(V\) | **[LEMMA]** |
| Double collapses to signed | **[LEMMA]** + measured |
| \(p^3\) iff \(J\sim J'\) | **[LEMMA]** |
| Non-paired total / stratum ratios \(O(1)\) | **[MEASURED]** |
| Purity of generic open \(V^\circ\) | **[THM]** — `theorem_G_tame.md` |
| M5 transversality of \((Q,\mathrm{coords})\) | **[LEMMA]** — `prove_G_purity.md` §4 |

**Next:** polish G\(_{\mathrm{tame}}\) into a self-contained proof (named vanishing +
compactification).
