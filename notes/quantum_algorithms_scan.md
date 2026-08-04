# Scan: Quantum algorithm (Wikipedia)

Scanner batch (2026-08-04), transcribed verbatim by the
orchestrator from the read-only scanner's report (raw curl +
HTML-strip, no truncation; full-text greps run for absences).
Feeds R234 with notes/quantum_algorithms_round.md.

## 1. Framing / BQP

- DEFINITION, found: "a quantum algorithm is an algorithm that
  runs on a realistic model of quantum computation, the most
  commonly used model being the quantum circuit model... the
  term quantum algorithm is generally reserved for algorithms
  that seem inherently quantum, or use some essential feature of
  quantum computation such as quantum superposition or quantum
  entanglement."
- BQP, found, exact: "The complexity class BQP (bounded-error
  quantum polynomial time) is the set of decision problems
  solvable by a quantum computer in polynomial time with error
  probability of at most 1/3 for all instances. It is the
  quantum analogue to the classical complexity class BPP."
- Query-vs-circuit-complexity as a stated dichotomy: ABSENT from
  the page (query complexity used per-algorithm; circuit model
  named as primary; the pairing not framed). Encyclopedia-absent.

## 2. QFT

- Found: "The quantum Fourier transform is the quantum analogue
  of the discrete Fourier transform, and is used in several
  quantum algorithms. The Hadamard transform is also an example
  of a quantum Fourier transform over an n-dimensional vector
  space over the field F₂. The quantum Fourier transform can be
  efficiently implemented on a quantum computer using only a
  polynomial number of quantum gates." [Wikipedia's own
  citation-needed flag]
- The HADAMARD = QFT OVER F₂ statement is directly relevant
  (the crystal's place-2 face).
- Algorithms grouped under the QFT header: Deutsch–Jozsa,
  Bernstein–Vazirani, Simon's, phase estimation, Shor's, HSP,
  Estimating Gauss sums, Fourier fishing/checking.
- No standalone "exponential speedup" claim on the QFT itself;
  speedups are attached per-algorithm.

## 3. Shor + HSP

- SHOR, found: "Shor's algorithm solves the discrete logarithm
  problem and the integer factorization problem in polynomial
  time... one of the few quantum algorithms that solves a
  non-black-box problem in polynomial time."
- "PERIOD-FINDING" and any explicit QFT-mechanism sentence
  inside Shor's entry: CONFIRMED ABSENT (grep "period" zero).
  Encyclopedia-absent (period-finding is the standard textbook
  mechanism — so the corpus's period=subgroup-tower reading is
  OWN-KNOWLEDGE, fence accordingly).
- HSP, found, dedicated section, exact: "The abelian hidden
  subgroup problem is a generalization of many problems that can
  be solved by a quantum computer, such as Simon's problem,
  solving Pell's equation, testing the principal ideal of a ring
  R and factoring. There are efficient quantum algorithms known
  for the Abelian hidden subgroup problem." (Places FACTORING =
  Shor as an abelian-HSP instance, WITH Pell's equation and
  principal-ideal testing — both directly resonant with the
  banked Pell/silver and ring material.)
- NON-ABELIAN, found: "no efficient algorithms are known for the
  symmetric group, which would give an efficient algorithm for
  graph isomorphism and the dihedral group, which would solve
  certain lattice problems."
- QFT over ℤ/2^k / cyclic groups specifically: CONFIRMED ABSENT
  (grep zero). The ℤ/2^v-nativeness is OWN-KNOWLEDGE (R185's
  banked reading) — cite R185, not the page.

## 4. Grover / amplitude amplification

- AMPLITUDE AMPLIFICATION, found: "a technique that allows the
  amplification of a chosen subspace of a quantum state.
  Applications... usually lead to quadratic speedups... a
  generalization of Grover's algorithm."
- GROVER √N, found, exact: "Grover's algorithm searches an
  unstructured database (or an unordered list) with N entries
  for a marked entry, using only O(√N) queries instead of the
  O(N) queries required classically."
- GROVER OPTIMALITY (BBBV Ω(√N)): CONFIRMED ABSENT for Grover
  (the only lower-bound language is on element-distinctness,
  Ambainis/Shi). Own-knowledge.
- "amplitude estimation" exact term: ABSENT; "quantum counting"
  is the near-neighbor (Θ(ε⁻¹√(N/k)) queries).
- BQP-VS-NP, found: "neither search method would allow either
  model of quantum computer to solve NP-complete problems in
  polynomial time" (in the hypothetical-Bohmian ∛N discussion);
  and Shor's "It is unknown whether these problems are in P or
  NP-complete."

## 5. Phase estimation

- Found, exact: "The quantum phase estimation algorithm is used
  to determine the eigenphase of an eigenvector of a unitary
  gate, given a quantum state proportional to the eigenvector
  and access to the gate."

## 6. Quantum walks

- Found: "A quantum walk is the quantum analogue of a classical
  random walk... Quantum walks are known to give exponential
  speedups for some black-box problems." Sub-algorithms:
  element distinctness, triangle-finding.

## 7. HHL / Simon / DJ / BV

- HHL, found: "estimates the result of a scalar measurement on
  the solution vector... Provided that the linear system is
  sparse and has a low condition number κ... runtime
  O(log(N)κ²)... exponential speedup..."
- SIMON, found: "solves a black-box problem exponentially faster
  than any classical algorithm... was the motivation for Shor's
  algorithm." (Abelian-HSP → native family.)
- DEUTSCH–JOZSA, found: single query quantumly, but "no speedup"
  vs bounded-error classical.
- BERNSTEIN–VAZIRANI, found: "designed to create an oracle
  separation between BQP and BPP."

## BONUS (unprompted, directly relevant)

§"Estimating Gauss sums" (right after HSP): "A Gauss sum is a
type of exponential sum. The best known classical algorithm for
estimating these sums takes exponential time. Since the discrete
logarithm problem reduces to Gauss sum estimation... quantum
computers can estimate Gauss sums to polynomial precision in
polynomial time." — DIRECTLY resonant with the banked Gauss-sum
material (R73/R125; the provable √p magnitude). A quantum
algorithm exists for the ESTIMATION of exactly the object whose
magnitude the corpus banks as provable. Flag for R234 —
type carefully (estimation-of-value vs magnitude-is-provable are
different statements; the DLOG-reduction is the interior-crypto
stake again).

## Scanner's three-line digest (verbatim)

1. Six of seven requested entries verbatim-confirmed plus DJ,
Simon, Bernstein–Vazirani; the HSP section names Pell's-equation
and principal-ideal-testing as abelian-HSP instances alongside
factoring, with symmetric-group/graph-iso and dihedral/lattice
as the open non-abelian cases.
2. Three confirmed gaps: no "period-finding" or QFT-mechanism
sentence inside Shor's entry, no Grover-optimality/BBBV bound,
no cyclic-group/ℤ/2^k language anywhere — all encyclopedia-
absent, not literature-absent.
3. Two bonus findings: a dedicated "Estimating Gauss sums"
section (resonant with banked Gauss-sum material) and an
explicit BQP-vs-NP-complete statement via the hypothetical
Bohmian ∛N search.
