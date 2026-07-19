# Lit note: cryptography / coding papers that take a “physics-transfer” approach

*2026-07-19. Search for crypto-adjacent work that mirrors Proxigap’s REM / two-fluid /
annealed–quenched / condensate–gas transfer into coding or FRI soundness.*

---

## Verdict in one line

There is a **rich classical lineage** (physics → *random* codes / LDPC / turbo), and a
**rich modern FRI/STARK lineage** (combinatorial / algebraic RS proximity) — but
**almost no overlap**. Nobody in the ePrint FRI/STARK literature appears to run a
REM / two-fluid / annealed–quenched program on *algebraic* smooth-domain RS the way
Proxigap does. That combination is the distinctive move.

---

## Cluster A — Physics → coding (the true ancestors of the transfer)

These take the same *methodological* approach (disorder / phases / free energy ↔
decoding), but on **random ensembles**, not multiplicative subgroups / FRI.

| Paper | Link | Approach | vs Proxigap |
|---|---|---|---|
| Sourlas, *Spin-glass models as error-correcting codes*, Nature **339** (1989) | https://doi.org/10.1038/339693a0 | Spin-glass Hamiltonian ↔ MAP decoding; Shannon saturation | Founding transfer; random / mean-field codes |
| Ruján, *Finite temperature error-correcting codes*, PRL **70** (1993) | https://doi.org/10.1103/physrevlett.70.2968 | Nishimori temperature > 0 beats T=0 Viterbi | Finite-T decoding; convolutional |
| Merhav, *Relations between random coding exponents and the statistical physics of random codes*, arXiv:0708.0850 | https://arxiv.org/pdf/0708.0850 | REM phases (ferro / para / glassy) ↔ random-coding exponents | **Closest REM↔coding dictionary**; annealed ensemble |
| Merhav, *The GREM and hierarchical codes*, arXiv:0712.4209 | https://ar5iv.labs.arxiv.org/html/0712.4209 | GREM hierarchy ↔ hierarchical code ensembles | Hierarchical disorder — analogous to FRI tower only metaphorically |
| Merhav, *REM in a magnetic field and joint source–channel coding*, Physica A (2008) | ScienceDirect | Magnetization ↔ source bias | Same REM toolkit |
| Montanari–Sourlas, *Statistical mechanics of turbo codes*, Eur. Phys. J. B **18** (2000) | Stanford PDF | Turbo as disordered spin system; decoding threshold | Practical capacity-approaching codes |
| Kabashima–Saad, *Statistical mechanics of LDPC codes*, J. Phys. A **37** (2004) | IOPscience | LDPC ↔ multi-spin Ising; dynamical vs thermo thresholds | BP / survey-propagation era |
| Mézard–Montanari, *Information, Physics, and Computation* (OUP 2009) | https://stanford.edu/~montanar/RESEARCH/book.html | Unified book: REM, cavity method, LDPC, SAT | Textbook of Cluster A |
| Extreme synergy in the REM (PRL 2024) | https://doi.org/10.1103/physrevlett.133.257401 | REM ↔ secret sharing | Crypto application of REM, not coding/FRI |

**Transfer assessment.** Proxigap’s *language* (REM, local Poisson level statistics, annealed vs quenched, condensate) sits in this cluster. The *object* does not: Cluster A studies **random codebooks / random sparse graphs**. Proxigap studies **deterministic cyclotomic disorder** on \(\mu_s\) inside algebraic RS.

Corpus already flagged GREM as decorative for dyadic certificates (`lit_verify_dyadic_object.md` R3) — correct: Merhav’s GREM is hierarchical *random* energy, not arithmetic fold towers.

---

## Cluster B — Modern FRI / STARK / proximity (crypto object, different method)

These attack the **same cryptographic object** (RS proximity / MCA / FRI soundness) with **combinatorial or algebraic** tools — no REM / two-fluid.

| Paper | Link | Method |
|---|---|---|
| BCIKS / proximity gaps (J. ACM / ePrint lineage) | e.g. https://sites.math.rutgers.edu/~sk1233/GS-FRI.pdf | Correlated agreement, list decoding |
| Crites–Stewart 2025/2046 | https://eprint.iacr.org/2025/2046 | Disprove up-to-capacity CA / MCA conjectures |
| BCHKS 2025/2055 | https://eprint.iacr.org/2025/2055 | Improved proximity gaps; list ↔ proximity link |
| KKH / Kambiré (below-capacity failures) | ePrint 2026/782; arXiv 2604.09724 | Algebraic / cyclotomic constructions |
| ABF Proximity Prize 2026/680 | ePrint | Challenge statement |
| GMW FRI round-by-round 2025/1993 | https://eprint.iacr.org/2025/1993 | MCA / mutual correlated agreement |
| Threshold-halving FRI above Johnson 2026/858 | https://eprint.iacr.org/2026/858 | Protocol recalibration; Lean CA bounds |
| Yuan–Zhu syndrome-space (2026) | https://arxiv.org/html/2605.07595v2 | Random RS / random linear; local profiles |

**Transfer assessment.** Same battlefield as Proxigap Track B / prize face. **Methodological opposite** of the physics transfer: union bounds, CA lemmas, algebraic constructions. No paper in this cluster subtracts a Lam–Leung condensate and prices a Poisson gas of accidents on \(\mu_s\).

---

## Cluster C — Near-misses (partial overlap)

| Idea | Where it appears | Why not the same |
|---|---|---|
| List decoding as typical-vs-worst | Elias/Wozencraft; Guruswami surveys | Conceptual annealed/quenched *slogan* without REM calculus or cyclotomic condensate |
| Weil / character sums as “pseudorandom” | Kopparty course notes; classical crypto | Pointwise RH exponent — exactly the wall Proxigap *refuses* as a method for (V) |
| Subgroup exponential sums | Ostafe–Shparlinski–Voloch; Weil-sums-over-small-subgroups | Number theory adjacent to \(P(\xi)\); not packaged as FRI soundness via two-fluid |
| Secret-sharing via REM (2024 PRL) | Extreme synergy paper | Crypto use of REM; wrong coding object |

---

## What was [NOT FOUND]

1. Any ePrint FRI/STARK/SNARK paper that cites Derrida REM / Merhav / Sourlas as a *proof method* for proximity or list size on smooth RS domains.  
2. Any paper that partitions RS agreement fibers into **cyclotomic condensate + Poisson gas** and proves only the condensate threatens cryptographic list budgets.  
3. Any paper that treats FRI fold towers as a **GREM-like hierarchy of arithmetic disorder** with a free-energy formula for worst-case \(\Lambda\).  
4. Physics-transfer analysis of **MCA / correlated agreement** (all MCA work is combinatorial).

Confirmed absence is itself a result: the Proxigap bridge (Cluster A method × Cluster B object) is unoccupied.

---

## How to cite this for positioning

> Classical statistical-physics coding (Sourlas–Merhav–Mézard–Montanari) transfers REM/phase structure to **random** code ensembles. Modern FRI soundness (BCIKS–Crites–Stewart–BCHKS–GMW) attacks **algebraic** RS proximity with combinatorial CA. Proxigap applies the REM / annealed–quenched / two-fluid dictionary to the **deterministic cyclotomic disorder** of smooth-domain RS — the missing intersection.

**Honesty (2026-07-19).** The transfer is a solid **organizing principle** for \(\mu_s\) energies/fibers (condensate exact, gas Poisson-like). It is **not** a one-step proof of MCA past Johnson, and it does **not** prove (G): that is Deligne–Katz (`theorem_G_tame.md`). Shared moral only. One-page frame: `program_frame_680_G.md`.

Natural outreach contacts for Cluster A methods: Merhav, Montanari, Kabashima.  
For Cluster B objects: already on the A1 expert list (Kopparty, Haböck, Boneh/ABF circle).
