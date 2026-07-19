# Program frame: 680, FRI domains, (G), and physics transfer

*2026-07-19. One-page orientation. Details live in linked notes.*

---

## Goal (ABF 2026/680, FRI / smooth RS)

For Reed–Solomon on **smooth** evaluation domains (2-power subgroups/cosets —
the FFT domains FRI uses), push **MCA** and **list size** past the Johnson
radius toward capacity with negligible error. Random domains and folded RS are
largely settled; **plain smooth RS** is the open cryptographic case.

## Two engines (do not conflate)

| Engine | Object | Role |
|---|---|---|
| **\(N_t\) / 680** | Sporadic codewords on a line in \(\mathbb F^n\) | Direct MCA packaging (`primer_approach_680.md`) |
| **(V) / Vinogradov** | Moments of \(P=\sum_{a\in\mu_s}\psi(\sum\xi_j a^j)\) | Analytic fuel for list / fiber bounds on structured domains |

Both aim at the same Boneh window. Analytic seed on the Vinogradov engine:

> **(G)** — Gram of twist tensors \(T_J\) near-orthonormal, uniform in \(d\)
> (`theorem_G_tame.md`) **[THM]**.

**Honesty.** (G) ⇒ B2_weak (\(R_3\) for \(d\le p^{1/4-\varepsilon}\)) only.
Prize seed \(R_3\) at \(d\sim\sqrt p\) is **Vinogradov on \(\mu_s\)**, not a
Deligne corollary of (G) (`prove_B2_assemble.md` §3). Chain:
B2_assemble → A3 → B4 → B5 → MCA (`boneh_to_gram.md`).

## Status of (G) and seed (V)

| step | status |
|---|---|
| **(G)** uniform in \(d\) | **[THM]** `theorem_G_tame.md` |
| B2_weak (\(d\le p^{1/4-\varepsilon}\)) | **[THM]** |
| B2_MM (\(R_3\ll s^{4-1/9}\)) | **[THM]** Mudgal |
| Door A (G_tame ⇒ prize \(R_3\)) | **[REFUTED]** coset support |
| B2_assemble (sharp prize \(R_3\)) | **[OPEN]** = Vinogradov — `live_routes_B2.md` |
| A3 / B4 / B5 | **[OPEN]** |

## Physics domain transfer — honesty check

**What it is.** Bookkeeping for relations on \(\mu_s\): **condensate** =
cyclotomic/Lam–Leung forced floor (exact); **gas** = accidental vanishings
(Poisson-like / local REM). Never mix them in one moment. Ancestors: Sourlas,
Merhav REM↔coding — but those study *random* ensembles.

**Where solid.** Exact energy identity + empirics for the gas; organizes
admissibility / fiber / A.5.3\*\* work (`physics_primer_rem_two_fluid.md`,
`lit_crypto_physics_transfer.md`).

**Where not a 680 proof.** Does not imply MCA past Johnson. Does **not** prove
(G) by itself — that is Deligne–Katz (`theorem_G_tame.md`). Shared moral only
(forced vs accidental).

**Verdict.** Solid organizing principle for \(\mu_s\) energies; not a bridge
from physics to FRI soundness in one jump.
