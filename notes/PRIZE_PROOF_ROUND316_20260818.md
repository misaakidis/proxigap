# THE PRIZE — ROUND 316 (analytic): **the findings, pointed at quantum algorithm design** — three primitives (the **norm oracle**, a reversible FFT computing S-1's two-bit test; the **flatness/uniformity test**, since `Δ` is *exactly* the AM/GM ratio of the QFT power spectrum and so is swap-testable in `O(1)` copies; and the **fold as a claw**, which hands over the one formulation with a genuine beyond-Grover speedup) — and the first application is our own bottleneck: **the given-field certificate drops from `2^{66.05}` time with 9 TB of memory to `2^{37.22}` Grover calls with polynomial memory** after the free `256`-orbit reduction, which **partially reverses 312-D** (the alphabet search gets its square root back and returns to parity with the geometry, while staying pure arithmetic) and lands below R311's `2^{37.4}` heuristic sieve *with* a certificate; plus **316-A**, the reframing worth keeping — **`\ell_2` proximity is a single stabilizer measurement and the proximity gap is exactly the price of Hamming**

**2026-08-18.** Instruction: explain how our findings can improve or create new interesting quantum
algorithms with applications in cryptography and coding theory. Written up in
`QUANTUM_DIRECTIONS.md`; this note records the numbers and the grading.

---

## 1. The cost table (arithmetic on R312's measured classical figures)

**Given-field certificate, `h = 128`, ternary, `w ≤ 16`:**

| method | time | memory |
|---|---|---|
| brute force | `2^{82.44}` | `O(1)` |
| classical 2-way fold MITM (R312) | `2^{66.05}` | `2^{40.0}` = **9 TB** |
| Grover + norm-window oracle | `2^{41.22}` | poly |
| **… after the `2h = 256` orbit reduction** | **`2^{37.22}`** | poly |
| heuristic sieve (R311, no certificate) | `2^{37.4}` | large |

**Unrestricted ternary (the `(3/4)^h` question of 312-B):**

| method | time | memory |
|---|---|---|
| brute force `3^{128}` | `2^{202.88}` | `O(1)` |
| classical fold MITM | `2^{102.44}` | `2^{101.4}` |
| Grover | `2^{101.44}` | poly |
| quantum claw (BHT) on the fold | `2^{67.63}` | `2^{67.6}` **QRAM** — conceded impractical |

> ### **316-B.** The classical blocker was never time, it was **storage**. Grover has none. `2^{28.8}` of speedup, and the `9` TB goes to zero.

> ### **316-C.** This **partially reverses 312-D.** Classically, geometry beat alphabet enumeration by `≈2^{30}` because the radius-4 ball is empty by 189 bits. Quantumly the alphabet search recovers its square root and returns to parity — while keeping S's real virtue, that it is **pure modular arithmetic with no floating point anywhere**.

## 2. The three primitives

- **P-I norm oracle** `[SOLID]`: `\log_2|N(v)| = \sum_j\log_2|v(ζ^j)|` is one FFT; as a reversible
  circuit it is a Grover predicate for **the actual condition**, not a length proxy.
- **P-II flatness test** `[SOLID as stated]`: `Δ(v) = \tfrac d2\log_2(\mathrm{AM}/\mathrm{GM})` of the
  QFT power spectrum, so flat `\iff` the QFT'd state is uniform — swap-testable in `O(1)` copies.
  **Caveat that matters:** the swap test sees Rényi-2, and `Δ` is dominated by the *smallest*
  spectral values, which sampling never sees. One-sided.
- **P-III the fold as a claw** `[SOLID]`: `D(α) = A(γ) + αB(γ)` is claw-finding on `3^{h/2}` inputs —
  one of the few problems with a genuine beyond-Grover speedup, handed over for free by the fold.

## 3. The six proposals, graded

| | proposal | grade |
|---|---|---|
| Q1 | Grover + norm window → the certificate at `2^{37.22}`, poly memory | construction SOLID, practice PLAUSIBLE |
| Q2 | quantum fold-claw at `2^{67.63}` | exponent SOLID, **impractical** (QRAM) |
| Q3 | coherent flatness filtering for ring-LWE | PLAUSIBLE — dies if state preparation dominates |
| Q4 | **Lemma P replaces CDPR's probabilistic rounding** with a deterministic `2h` torsion sweep | PLAUSIBLE, concrete, small — the best "improve an existing quantum algorithm" item |
| Q5 | the code as a stabilizer projector → **316-A** | SOLID; the application is SPECULATIVE (Merkle barrier) |
| Q6 | the fold is `(u\,|\,u+v)` → quantum RM, magic-state distillation; better proximity gaps → better thresholds | PLAUSIBLE, and the most valuable coding-theory item |

## 4. 316-A, the reframing

`\mathcal C` of rate `2^{-r}` is `\mathrm{QFT}^\dagger(|0\rangle\langle0|^{⊗r}⊗I)\mathrm{QFT}` — the
top `r` qubits pinned. Hence membership is `r` commuting measurements, and one `r`-qubit measurement
gives `\Pr[\mathbf 0] = 1 - \mathrm{dist}_{\ell_2}^2/\|f\|^2`.

> ### **316-A.** `\ell_2` proximity is **one stabilizer measurement**. Hamming proximity is the prize. **The gap between them is the proximity gap**, and it is what forces FRI into `O(\log n)` rounds where the quantum primitive spends one measurement. FRI is what an `\ell_2`-native test degrades into once you de-entangle it and demand a Hamming guarantee against an adversarial word.

## 5. Two portable design principles

- **P-1** (from 314-A + R307-A, measured): **entanglement is arithmetic incompatibility with the
  transform's factorisation**; bond dimension = Prony rank. Usable as a **dequantization test** —
  estimate the rank first, simulate classically if it is low.
- **P-2** (from R284): Lee–Yang criticality bounds quantum annealing too; the prize's `ρ = 1/2` sits
  where the spectral gap closes, so the quadratic annealing speedup evaporates there.

## Fences

- **Nothing implemented.** The table counts **oracle calls, not gates**; the reversible-FFT oracle's
  gate cost is **not estimated**, and that single omission could move Q1 by ~10 bits. First thing to
  check.
- Grover certifies emptiness with **bounded error** — weaker than a prize proof wants.
- Q2's QRAM requirement is conceded; it is recorded for the exponent only.
- P-II is one-sided (Rényi-2, not AM–GM).
- 316-A is a reframing, not a theorem.
- Citations flagged, none verified: Brassard–Høyer–Tapp; Brassard–Høyer–Mosca–Tapp; Biasse–Song;
  CDPR; Amoroso–Dvornicich; Nebe–Rains–Sloane; Bravyi–Haah; Knill–Laflamme; Micciancio–Nicolosi;
  Szegedy; the QRAM cost critique.
- No runs, no subagents, no workflows, no ledger claims this round.

**The prize is not proved.** But the campaign's own bottleneck now has a quantum number on it —
`2^{37.22}` calls and no memory against `2^{66.05}` and nine terabytes — and the best of the rest is
worth keeping regardless: **`\ell_2` proximity is one measurement; the proximity gap is the price of
Hamming.**
