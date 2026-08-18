# QUANTUM DIRECTIONS
### What the campaign's findings supply to quantum algorithms — three primitives, six proposals, two design principles

**2026-08-18, round 316.** Question: *how can our findings improve or create new interesting quantum
algorithms, with applications in cryptography and coding theory?*

Everything below is graded. **[SOLID]** = follows from what we have measured or proved.
**[PLAUSIBLE]** = a correct construction whose *value* is untested. **[SPECULATIVE]** = a direction,
with the obstruction named. Nothing here has been implemented.

> ### The headline. Our own certificate is the first application. The classical given-field certificate costs `2^{66.05}` **and 9 TB of memory** (R312). Grover with the **norm-window oracle** — the two-bit test S-1, computed by one reversible FFT — costs **`2^{37.22}` with polynomial memory**, after the free `2h = 256` orbit reduction. That is a `2^{28.8}` speedup *and* it removes the blocker, which was never time but storage. It also lands **below** R311's `2^{37.4}` heuristic sieve — and unlike the sieve it returns a certificate.

---

## 1. The three primitives our findings supply

Everything else is built from these.

### P-I. The norm oracle *(from T1/I1)* **[SOLID]**

`\log_2|N(v)| = \sum_{j\ \mathrm{odd}}\log_2|v(ζ^j)|` is **one `d`-point FFT**. As a reversible
circuit acting on a classical index in superposition it is an ordinary arithmetic oracle:

> `|ε\rangle|0\rangle \;\longmapsto\; |ε\rangle\,\bigl|\,[\;\log_2|N(D_ε)| ≥ 2\log_2 p\;]\,\bigr\rangle`

This is a **Grover predicate for the actual condition**, not a proxy. Cost: `O(d\log d)` reversible
arithmetic. That it is the *actual* condition, and not a length test, is exactly S-1's point.

### P-II. The flatness/uniformity test *(from T4)* **[SOLID as stated, PLAUSIBLE as useful)**

Under the qubit factorisation, measuring a state after the QFT gives outcome `j` with probability
`p_j = |v(ζ^j)|^2/(d\|v\|_2^2)`. Then, exactly,

> `Δ(v) \;=\; \tfrac d2\log_2\dfrac{\mathrm{AM}\{|v̂_j|^2\}}{\mathrm{GM}\{|v̂_j|^2\}}` — **the AM–GM defect *is* the AM/GM ratio of the QFT power spectrum.**

Flat `\iff` the QFT'd state is uniform. Uniformity is testable **quantum-mechanically in `O(1)` copies**
by collision probability (a swap test estimates `\sum_j p_j^2`, which is `1/d` iff uniform), where the
classical test needs the whole spectrum.

**Honest caveat, and it matters:** the swap test measures *Rényi-2* flatness, not the AM–GM defect.
`Δ` is dominated by the **smallest** spectral values — precisely the outcomes sampling never sees. So
P-II is a one-sided test: it certifies non-flatness cheaply, and certifies flatness only in the
Rényi-2 sense.

### P-III. The fold as a claw *(from T2)* **[SOLID]**

`D(α) = A(γ) + α B(γ)` turns "is there a ternary relation?" into **claw-finding** between two
functions on `3^{h/2}` inputs. Claw-finding is one of the few problems with a genuine quantum
speedup *beyond* Grover (`M^{2/3}` by BHT). The fold hands over that formulation for free, and the
split is canonical rather than arbitrary.

---

## 2. Four proposals in cryptography

### Q1. Grover + norm window — the given-field certificate **[SOLID construction, PLAUSIBLE as practice]**

Search `\{ε ∈ \{0,\pm1\}^{128} : \mathrm{wt}(ε) ≤ 16\}` with predicate P-I. Quotient first by the
free negacyclic orbit of order `2h = 256` (`α^h = -1`, verified R312).

| method | time | memory |
|---|---|---|
| brute force, `w ≤ 16` | `2^{82.44}` | `O(1)` |
| classical 2-way fold MITM (R312) | `2^{66.05}` | `2^{40.0}` entries = **9 TB** |
| **Grover + norm oracle** | `2^{41.22}` | `O(\mathrm{poly})` |
| **… after the `256`-orbit reduction** | **`2^{37.22}`** | `O(\mathrm{poly})` |
| heuristic sieve, dim 128 (R311, *no certificate*) | `2^{37.4}` | large |

**Two things are notable.** First, `2^{28.8}` of speedup — but the real gain is that the classical
version's blocker was **memory**, and Grover has none. Second, this **partially reverses 312-D**:
classically, lattice geometry beat alphabet enumeration by `≈2^{30}` because the ball is empty by
189 bits. Quantumly, the alphabet search gets its square root back and returns to parity — and it
keeps S's property of being **pure arithmetic**, with no floating-point reduction anywhere.

**Fence.** Grover certifies emptiness with *bounded error*, not deterministically. For a prize-grade
proof that is a real weakening; repetition drives the error down exponentially but never to zero.

### Q2. Quantum fold-claw for the unrestricted question **[SOLID exponent, and honestly not practical]**

For "is there **any** ternary vector?" (no weight bound — the `(3/4)^h` question of 312-B):

| method | time | memory |
|---|---|---|
| brute force `3^{128}` | `2^{202.88}` | `O(1)` |
| classical fold MITM | `2^{102.44}` | `2^{101.4}` |
| Grover on `3^{128}` | `2^{101.44}` | `O(\mathrm{poly})` |
| **quantum claw (BHT) on the fold** | **`2^{67.63}`** | `2^{67.6}` **QRAM** |

The exponent is genuinely better than anything classical. The memory is `2^{67.6}` qubits of
quantum-accessible RAM, which is not a machine anyone will build. **Recorded because the exponent is
real and the formulation is free from the fold, not because it is usable.** (This is the standard
critique of quantum MITM: `M^{2/3}` time with `M^{2/3}` QRAM loses to classical parallel MITM on any
honest cost metric.)

### Q3. Quantum flatness filtering for Ring-LWE **[PLAUSIBLE]**

T4 says an honest Gaussian error is flat and a reduction artefact is not. P-II makes flatness a
**coherent** predicate. So inside any quantum search over candidates — a Grover-accelerated Babai
lift, an enumeration over a coset — the flatness test marks the survivors, and amplitude
amplification concentrates on them.

Value: a quadratic speedup on the *filtering* stage of any ring-LWE/NTRU attack whose target is
characterised by flatness. Cost: state preparation, which is `O(d)` and eats the gain **unless the
candidates already arrive coherently from an earlier stage**. That condition is the whole question,
and it is untested.

### Q4. Lemma P replaces CDPR's rounding **[PLAUSIBLE, concrete, and small]**

The quantum ideal-SVP pipeline is Biasse–Song (generator) → CDPR (round in the log-unit lattice to a
*short* generator). CDPR's rounding step is probabilistic. **Lemma P** (R308; Amoroso–Dvornicich's
`\log 5/12` height bound, `29\%` margin) says the flat representative is **unique up to the `2h`
torsion units**. Where the margin condition holds, the rounding can be replaced by a **deterministic
`2h`-element sweep**.

This is a small, checkable improvement to a published quantum algorithm, with a stated hypothesis.
It is the most concrete "improve an existing quantum algorithm" item we have.
*(Citations flagged: Biasse–Song, CDPR, Amoroso–Dvornicich.)*

---

## 3. Two proposals in coding theory

### Q5. The code is a stabilizer projector — "one-measurement proximity" **[SOLID, with the caveat that *is* the content]**

From the qubit factorisation: an RS code of rate `ρ = 2^{-r}` inside `μ_{2^v}` is

> `P \;=\; \mathrm{QFT}^\dagger\bigl(|0\rangle\langle0|^{⊗r} ⊗ I^{⊗(v-r)}\bigr)\mathrm{QFT}`

— the top `r` qubits pinned to `|0\rangle` in the frequency register. Therefore:

- **codeword membership is `r = \log_2(1/ρ)` commuting measurements**, not `Ω(n)` reads;
- QFT the state, measure the top `r` qubits: `\Pr[\text{all zero}] = 1 - \mathrm{dist}_{\ell_2}(f,\mathcal C)^2/\|f\|^2`. **One `r`-qubit measurement estimates the relative `\ell_2` distance to the code.**

> ### **316-A.** Proximity in `\ell_2` is a *single stabilizer measurement*. Proximity in **Hamming** is the prize. **The gap between the two is the proximity gap** — and it is exactly what forces FRI to spend `O(\log n)` rounds and many queries where the quantum primitive spends one measurement.

That reframing is ours and it is worth keeping: **FRI is what an `\ell_2`-native test degrades into
when you de-entangle it and demand a Hamming guarantee against an adversarial word.**

**Application, and its obstruction.** A quantum verifier holding the word coherently could test
proximity in `O(1)`. Real verifiers hold a *Merkle commitment*, not the word — so this belongs to
quantum interactive oracle proofs, and the commitment is the barrier. **[SPECULATIVE]**

### Q6. The fold is the `(u\,|\,u+v)` recursion — quantum Reed–Muller and distillation **[PLAUSIBLE]**

`D(z) = A(z^2) + zB(z^2)` is the Plotkin recursion that builds Reed–Muller codes and Barnes–Wall
lattices — and `τ(BW_{2^m}) = \prod_i(2^i+2) = \#` real stabilizer states ties the same tower to the
real Clifford group (Nebe–Rains–Sloane). Quantum RM codes are the workhorse of **magic-state
distillation** and transversal-`T` constructions (Bravyi–Haah; Knill–Laflamme).

Two things follow, and both are checkable:

- **FRI's folding, read through the qubit factorisation, is a recursive RM decoder** — one qubit
  peeled per layer. That gives a *proximity-testing* view of RM decoding.
- **Distillation protocols' error analysis depends on the code's list-decoding behaviour.** If the
  campaign's proximity gaps are proved at rung 1–3, they are statements about exactly that regime —
  so **better proximity gaps should give better distillation thresholds.** That is a specific claim
  someone can check, and it is the most valuable coding-theory item here.

*(Citations flagged: Nebe–Rains–Sloane; Bravyi–Haah; Knill–Laflamme; Micciancio–Nicolosi.)*

---

## 4. Two design principles that generalise beyond us

### P-1. Entanglement is arithmetic incompatibility with the transform's factorisation **[SOLID; measured]**

314-A, verified `351/351`: for a period `r = 2^e m` with `m` odd, the bond dimension is exactly `m`.
The `2`-part aligns with binary place value and factors out; the odd part is transverse and cannot.
Combined with R307-A (**bond dimension across a cut = Prony rank**) this is a portable rule:

> **A quantum algorithm's classical simulability is governed by the Prony rank of its amplitude
> function, and that rank measures how badly the problem's arithmetic disagrees with the transform's
> factorisation.**

**Usable consequence — a dequantization test.** Before claiming advantage on an instance, estimate
the Prony/Hankel rank of the target amplitude function; if low, simulate classically with an MPS.
314-A applied this and scored the published small-`N` Shor demonstrations at bond dimension `1`
(`N = 15`, a literal product state), `3` (`N = 21, 35`), `5` (`N = 143`).

### P-2. Lee–Yang criticality bounds quantum annealing too **[PLAUSIBLE]**

R282's count is a partition function; R284 located its Lee–Yang zeros and found positivity iff the
fugacity `x ≤ 1/2`, with the campaign's `q = 0.5052` sitting `0.0052` **supercritical**. Quantum
speedups for partition functions (Szegedy walks, quantum simulated annealing) are quadratic **in the
spectral gap**, and the gap closes at criticality. So the prize's rate `ρ = 1/2` is exactly where a
quantum annealer's advantage evaporates. A negative result, but a sharp and reusable one:
**criticality is a barrier for the quantum method too, and the Lee–Yang zero locates it.**

---

## 5. What would falsify each

| item | the experiment that kills it |
|---|---|
| Q1 | count the actual reversible-FFT gate cost; if the oracle is `≫2^{10}` gates the `2^{37.2}` becomes `2^{47}`+ and loses to classical |
| Q2 | already conceded on memory; nothing further needed |
| Q3 | measure whether candidates ever arrive coherently in a real ring-LWE pipeline. If state preparation dominates, Q3 is void |
| Q4 | check the Amoroso–Dvornicich margin on non-prize parameters; if `29\%` is special to us, Q4 does not generalise |
| Q5 | the Merkle-commitment barrier — find a QIOP where the verifier holds the word, or concede |
| Q6 | take a published distillation threshold and see whether its error analysis actually consumes a list-decoding bound of the rung-1–3 type |
| P-1 | find an algorithm with low Prony rank that resists MPS simulation |
| P-2 | find a quantum annealing speedup that survives at a Lee–Yang zero |

---

## Fences

- **Nothing here has been implemented.** The cost table in Q1/Q2 is arithmetic on standard
  Grover/BHT exponents and on R312's measured classical figures; it counts **oracle calls**, not
  gates, and the gate cost of the reversible FFT oracle is **not** estimated. That single omission
  could move Q1 by `10` bits and is the first thing to check.
- Q1's certificate is **bounded-error**, which is weaker than what a prize proof wants.
- Q2 is recorded for its exponent and is not practical; the QRAM critique is conceded up front.
- P-II's swap test measures **Rényi-2** flatness, not the AM–GM defect. The two agree in direction,
  not in value.
- 316-A is a **reframing**, not a theorem: it says where the difficulty sits (`\ell_2` vs Hamming),
  not how to remove it.
- Citations flagged and unverified this round: Brassard–Høyer–Tapp; Brassard–Høyer–Mosca–Tapp;
  Biasse–Song; CDPR; Amoroso–Dvornicich; Nebe–Rains–Sloane; Bravyi–Haah; Knill–Laflamme;
  Micciancio–Nicolosi; Szegedy; the QRAM cost critique (Bernstein).
- No subagents, no workflows, no ledger claims, no runs this round.

**The prize is not proved.** But the campaign's own bottleneck now has a quantum answer with a number
on it — `2^{37.22}` oracle calls and no memory, against `2^{66.05}` and nine terabytes — and the best
of the rest is a reframing worth keeping: **`\ell_2` proximity is one measurement; the proximity gap
is the price of Hamming.**
