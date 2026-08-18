# THE TWO IDENTIFICATIONS
### What naming the QFT — and naming inverse Littlewood–Offord — actually bought

**2026-08-18, round 325.** Question: what are the interesting points, applications and contributions
of identifying the QFT (and inverse LO)?

*(Reading "inverse PO" as **inverse Littlewood–Offord** — the LO thread that runs through R282's
character sum, R284's Lee–Yang criterion, R309's Fourier inversion, `SHAPES_OF_THE_PRIZE.md` §
"largest fiber of a subset-sum map", and `notes/lit_sweep10/11`.)*

The two identifications are the campaign's only two *changes of category*. Everything else is work
inside a category; these two moved the problem into a different one. Here is the ledger of each —
what it proved, what it refuted, and what it cost.

> ### **The QFT identification** — `ℂ[μ_{2^v}] ≅ (ℂ^2)^{⊗v}`: the code is a **stabilizer projector**, FRI is a **de-entangled QFT**, and the fold is the transform's own decimation step.
> ### **The inverse-LO identification** — the relation count is a **small-ball probability**, and for `μ_{2^v}` the inverse theorem is not existential but **explicit**: the only additive structure is the antipodal pairing, a rank-one GAP.

---

## 1. What the QFT identification bought

| # | consequence | grade |
|---|---|---|
| 1 | **`ℓ_2` proximity is one stabilizer measurement.** `\mathcal C` of rate `2^{-r}` is `\mathrm{QFT}^\dagger(|0\rangle\langle0|^{⊗r}⊗I)\mathrm{QFT}`; measuring the top `r` qubits returns `1-\mathrm{dist}_{\ell_2}^2/\|f\|^2`. **The proximity gap is the price of Hamming** (316-A) | structural, and the best one-line statement of what the prize *is* |
| 2 | **QA-1, the Fiber Lemma** — the entanglement in period finding is exactly the part of the period no place value divides; in radix 2, the odd part. **Proved** and generalised off radix 2, verified `12036/12036` (PR #4), after 314-A measured the radix-2 case at `351/351` | **PROVED** — a measured law promoted to a theorem |
| 3 | **Reed–Solomon states have bond dimension `\deg+1`** ⟹ the prize's own regime is classically simulable and **closed to quantum advantage** | PROVED (PR #4) |
| 4 | **Shor, scored.** The arithmetic requirement (`r` even) and the quantum resource (`m` odd) are **disjoint**; MPS simulation costs `O(m)`, which is the answer; `N=15` demos are literal product states (bond dimension 1) | measured (314) |
| 5 | **The fold as a canonical MITM.** `D(α) = A(γ)+αB(γ)` did `3^{32} = 2^{50.7}` in `2^{26.4}` operations, exhaustively, validated against R282's exact character sum to the unit | run (312) |
| 6 | **The norm oracle.** `\log_2|N(v)| = \sum_j\log_2|v(ζ^j)|` is one FFT, hence a reversible **Grover predicate for the actual condition** — `2^{37.22}` with no memory | analytic (316); **superseded** by 317's `2^{28.63}` BKZ+enumeration |
| 7 | **`Δ` is the AM/GM ratio of the QFT power spectrum** — flatness *is* uniformity of the transformed state | identity stands; **T4 as a search objective is REFUTED** (PR #4) |
| 8 | The fold is the `(u\,|\,u+v)` Plotkin recursion ⟹ quantum Reed–Muller, magic-state distillation | plausible, untested |

**The single most portable item is #2**, because it is now a theorem about *any* period-finding
transform, not about us: **entanglement is arithmetic incompatibility between the period and the
transform's place values** — the quantum-resource twin of Pohlig–Hellman. Its practical form is a
**dequantization test**: estimate the Prony/Hankel rank first; if it is low, simulate classically.

---

## 2. What the inverse-LO identification bought

**The count is a small-ball probability.** `N_{\mathrm{tern}} = 3^h\cdot\Pr[\sum_i ε_iα^i ≡ 0]` with
`ε` uniform ternary — R309's reading of R282's character sum
`\frac1p\sum_λ\prod_i(1+2\cos(2πλα^i/p))` as Littlewood–Offord's Fourier inversion. Both terminal
statements of the campaign are then **max-fibre problems** for a subset-sum map
(`SHAPES_OF_THE_PRIZE.md`), and 319-B/321-A confirm it on the all-words side: two agreement sets
collide **iff** their signed difference is a vanishing sum — the same small-ball event.

**The gap, named.** Erdős–Littlewood–Offord gives `\Pr \lesssim h^{-1/2}` for distinct nonzero
coefficients. The prize needs `\Pr ≈ p^{-1} = 2^{-255}`.

> ### **325-A.** The distance between the *generic* LO bound and the requirement is the campaign's whole difficulty, and it is why counting alone never closes it — the same `108`-bit realizability gap Graham–Sloane exhibits. **LO tells you the probability is small; the prize needs it to be `250` orders of magnitude smaller, and that has to come from the *structure* of `μ_n`, not from the number of terms.**

**Inverse LO is the right shape and the wrong tool — and then the campaign supplied the right tool.**
The general inverse theorems (Tao–Vu, Nguyen–Vu, through Freiman / Green–Ruzsa) say: large
small-ball probability ⟹ the coefficients sit in a GAP. They do **not** bound `|\mu_s ∩ Q|` for a
*small* GAP `Q`; `notes/lit_sweep11_condensate_joint_LO.md` records that verdict as **"not
applicable"**. But for `n = 2^v` the general machinery is not needed:

> ### **325-B — the contribution.** **281-A/B is an explicit inverse-Littlewood–Offord theorem for `μ_{2^v}`:** the only additive structure in `μ_{2^v}` is the **antipodal pairing**, so the only GAP is that pairing, of **rank one**. This is *strictly stronger* than the general theorems — existential structure replaced by a named, rank-one structure — and it is available **only because `n` is a prime power**. It is the campaign's genuine additive-combinatorics contribution, independent of whether the prize closes.

**And it locates the only escape.** If the classification is explicit in characteristic zero, the
adversary's sole remaining move is to make the GAP acquire *new* elements mod `p` — which is 281-C's
sparse `𝔭`-divisibility, i.e. a ternary vector of the relation lattice. That is now a finite
decision: `2^{28.63}` certified enumeration nodes (317-B), heuristically empty with a `53`-bit
margin (`(3/4)^{128} = 2^{-53.12}`, 312-B). **Inverse LO is what turns "the adversary might do
anything" into "the adversary must produce one specific ternary vector."**

R284's Lee–Yang criterion (positivity iff fugacity `x ≤ 1/2`, with the campaign's `q = 0.5052`
sitting `0.0052` supercritical) is the statistical-mechanics form of the same small-ball computation
— and it says the prize's rate `ρ = 1/2` sits exactly at the phase boundary.

---

## 3. Where the two meet — three coincidences that are not coincidences

| object | as a QFT thing | as an LO thing |
|---|---|---|
| **the fold** `D(z) = A(z^2)+zB(z^2)` | decimation-in-frequency; peeling one qubit | the conditioning/decoupling step that splits a subset-sum into two halves |
| **the norm** `\prod_j|v(ζ^j)|` | the FFT product; `\log` of it is one transform | LO's characteristic function `\prod_i(1+2\cos)` |
| **the antipodal pairing** `α^{n/2} = -1` | the `2`-part of the period — the classical, product-state part (Fiber Lemma) | the rank-one GAP — the *only* additive structure (281-A) |

The third row is the sharpest. **The same object — `α^{n/2} = -1` — is simultaneously the part of a
period that carries no entanglement and the whole of the additive structure of `μ_{2^v}`.** Which is
why the campaign keeps arriving at the same computation from opposite directions: 318-D (the
attack), 319-D (all-words), 317-B (the certificate) are three routes to one ternary-emptiness
question.

---

## 4. Applications outside the prize

- **The Fiber Lemma as a dequantization test** — before claiming advantage, price the amplitude
  function's Prony rank; low rank ⟹ MPS-simulable. It reproduces the Smolin–Smith–Vargo critique of
  small-`N` Shor demonstrations *with a number* (`N=15 → 1`, `21,35 → 3`, `143 → 5`).
- **`\ell_2`-vs-Hamming as a design principle for proximity tests** — the whole cost of FRI is the
  conversion; anything that narrows it is worth more than a better sieve.
- **An explicit inverse-LO theorem for `μ_{2^v}`** — a standalone additive-combinatorics statement,
  sharper than the general theorems on this set.
- **The ternary-SIS parameter line** `\log_2 q > h\log_2 3 = 1.585\,h`, the pigeonhole boundary, with
  the prize sitting `26\%` above it.
- **Quantum Reed–Muller / magic-state distillation** — the fold is the `(u|u+v)` recursion, so better
  proximity gaps should give better distillation thresholds. Untested and the most valuable open
  item on this list.

---

## 5. What each identification **cost** — the honest half

Naming a category also makes wrong claims sayable, and both did.

| identification | what it cost |
|---|---|
| QFT | **T4 refuted** (PR #4: `\mathrm{corr}(Δ,\log\|v\|) = +0.011`, `6/6` losses, and `Δ` is scale-invariant so it could never order by length) — Algorithm S's four levers become three, and `QUANTUM_DIRECTIONS` §Q3 loses its premise. **316-C superseded**: Grover's `2^{37.22}` lost to BKZ+enumeration's `2^{28.63}`. And R307-F's blanket "no quantum algorithm" had to be **withdrawn** in R308 |
| inverse LO | The general machinery is **"not applicable"** to `|\mu_s ∩ Q|` (`lit_sweep11`). And the natural LO-flavoured bound for the all-words quantifier — **square-root cancellation** — is refuted by the campaign's own proved rung-1 attack, by `118` bits (319 §2) |

Both survived their costs because what remains in each case is a **theorem** (QA-1; 281-A/B as an
explicit inverse-LO statement) rather than a heuristic.

---

## Fences

- §1 rows carry their own grades; only rows 2 and 3 are proved, and both come from PR #4 (merged
  `1b907263`), whose prior-art search for the Fiber Lemma is **flagged as not done**.
- **325-A is a framing, not a theorem.** The `108`-bit figure is Graham–Sloane's, quoted from the
  campaign; the identification of that gap with the LO/requirement gap is an analogy of size, not a
  derivation.
- **325-B rests on 281-A/B**, which is the prime-power classification of vanishing sums of roots of
  unity. That classification is **classical** (Lam–Leung / de Bruijn lineage); calling 281-A/B an
  "explicit inverse-LO theorem" is *our reading of what it does in this context*, and the
  literature has **not** been searched for someone having said it that way. Flagged.
- §3's table is a structural observation, not a proof of anything.
- §4's distillation item is untested; the rest are restatements of results graded elsewhere.
- Citations flagged and unverified this round: Erdős; Littlewood–Offord; Tao–Vu; Nguyen–Vu; Freiman;
  Green–Ruzsa; Lam–Leung; de Bruijn; Smolin–Smith–Vargo; Pohlig–Hellman.

**The prize is not proved.** But the two identifications did the two things a change of category is
supposed to do: the QFT turned a measured rank law into a theorem and told us the prize's own regime
is classically closed; and inverse LO turned "the adversary might do anything" into "the adversary
must produce one ternary vector" — which is now a `2^{28.63}`-node decision.
