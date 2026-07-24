# Syndrome-gas behavior probe — measured phase diagram, Exc, transfer

*2026-07-24. Script: `experiments/syndrome_gas_behavior.py`. Literal object
`G(z)=#{m-subsets of μ_n:(Σa,Σa²)≡z}` (w=2). Answers the continuation checks:
phase diagram, Exc condensation at w=2, annealed↔fibre transfer, Poisson-max
baseline. C1 [OPEN].*

---

## 0. Ontology (locked)

| layer | content |
|---|---|
| **Physical / literal object** | syndrome occupation field `G(z)` |
| **Order parameter** | `R = N̄/λ` with `N̄=max_{z≠0}G`, `λ=mean over p²−1 sites` |
| **C1 slogan** | no condensation: `R→1` off Exc, in the **dense** regime |
| **Proof object** | sheaf / CGF of `G` (L4 sub-Poisson tail) — not the gas metaphor |
| **Analogies** | DPP, BEC, black hole, spin glass — facets only |

---

## 1. Phase diagram — MEASURED

Density ratio `dens = λ/(2 log p)`. Selected cells:

| regime | (n,m,p) | dens | Fano F | R=N̄/λ | N̄/poisMax |
|---|---|---|---|---|---|
| liquid | (24,12,73) | 59.1 | **0.34** | **1.09** | **0.92** |
| liquid | (24,12,97) | 31.4 | **0.38** | **1.16** | **0.93** |
| liquid | (20,10,61) | 6.0 | **0.29** | **1.29** | **0.82** |
| liquid | (20,10,41) | 14.8 | **0.44** | **1.21** | **0.88** |
| marginal | (20,10,101) | 2.0 | 1.14 | 2.21 | 1.10 |
| marginal | (24,12,241) | 4.2 | 1.41 | 1.95 | 1.16 |
| sparse | (20,10,241) | 0.29 | 1.70 | 5.34 | 1.47 |

**Laws that hold:**
1. **True liquid needs dens ≳ 6**, not ≳1.5. Below that, F often >1 even when dens>1.
2. In true liquid: `F∈[0.29,0.44]`, `R∈[1.09,1.29]`, **`N̄ ≤ Poisson-max`** (ratio 0.82–0.93) — sub-Poisson favorable, C1-consistent.
3. Sparse/crossover `R` inflation is the **extreme-value artifact** (§5k), not C1 failure.

**Fence on “determinantal”:** nearest-neighbor correlation `g2_nn` is **positive** in every cell (≈0.06–0.77). Sub-Poisson Fano is a statement about the **occupation histogram**, not spatial anti-bunching on the syndrome torus. Do **not** upgrade to a lattice DPP without a kernel-level test.

---

## 2. Exc condensation at w=2 — NOT a clean locus

Classified Exc `{1217,1249,2113,2273,2657}` is a **w=4** census. At w=2 (n=32,m=8) those primes sit at `dens∈[0.09,0.50]` (sparse/crossover). Matched smooth controls at the same dens look similar:

| class | dens band | mean F | mean R |
|---|---|---|---|
| EXC (5) | 0.09–0.50 | 1.56 | 8.62 |
| CTRL matched+small (12) | mixed | 1.37 | 3.83 |

Matched pairs (fair):
- 1217 Exc `R=5.07` vs 1153 Ctrl `R=4.17` (similar)
- 1249 Exc `R=4.60` vs 1409 Ctrl `R=5.10` (Ctrl higher)
- 2113/2273 Exc sit somewhat above Ctrl at dens~0.15 (`R~11–13` vs `~7`)

**Verdict:** w=2 does **not** cleanly mark the w=4 Exc set as condensation points. Most of the Exc `R` inflation is the shared sparse-crossover artifact. Exc condensation remains **weight-specific (w=4 syndrome)**. To test “Exc = condensation,” run the gas in **w=4** (sparse dict / streaming max — cannot allocate `p^4`).

---

## 3. Annealed κ₄ ↛ fibre Fano — transfer FAILS off true liquid

Kloosterman κ₄ ≈ −1 on every tested p (USp target hit). Fibre Fano agrees in sign **only** in true liquid:

| p | dens | κ₄_Kl | F_fibre | sign-agree |
|---|---|---|---|---|
| 73 | 59 | −1.01 | 0.34 | YES |
| 97 | 31 | −1.01 | 0.38 | YES |
| 61 | 6 | −1.02 | 0.29 | YES |
| 241 | 4.2 | −1.00 | 1.41 | **no** |
| 101 | 2.0 | −1.01 | 1.14 | **no** |
| 1217 Exc | 0.50 | −1.09 | 1.87 | **no** |

**Verdict:** annealed symplectic repulsion is **not** a proof input for fibre anti-bunching outside the dense liquid. Drop “κ₄<0 ⇒ F<1” as a lemma step. Keep κ₄ as the annealed bias of the moment expansion (R1); fibre Fano is an independent dense-regime measurement.

---

## 4. Correct theorems vs what this probe touches

| statement | status after probe |
|---|---|
| `G(z)` is the C1 field | confirmed / definitional |
| dense liquid is sub-Poisson + `N̄≲poisMax` | **measured** (in-range) |
| crossover `R` inflation ≠ C1 fail | **measured** (reconfirmed) |
| Exc = w=2 condensation | **refuted as clean claim** |
| annealed κ₄ ⇒ fibre F | **refuted off liquid** |
| lattice DPP | **not supported** (`g2_nn>0`) |
| L4 / Lemma X (uniform sub-Poisson CGF) | still **[OPEN]** |
| Exc condensation at **w=4** | still **owed** (streaming probe) |

---

## 5. What to do next

1. **w=4 Exc gas probe** — stream `N̄`, Fano (via reservoir / sketch) for Exc vs Ctrl at n=32,m=8,w=4; this is the honest condensation test.
2. **L4** — prove/measure connected moments of `G` vs Poisson scale to depth ~log p off Exc (sheaf route).
3. Do **not** spend cycles on annealed→fibre transfer or lattice-DPP upgrades until (1)–(2) move.

C1 [OPEN]. Script output banked from the 2026-07-24 run (~222s).
