# SYNTHESIS — rounds 517–536 (2026-08-25)

**In one sentence.** The session turned a chain of *marked* claims into a chain of *derived* ones
— the bridge made the census equal the error, the fold collapsed to one generating-function
identity, the last fitted formula was derived, and the residue was reduced to a single arithmetic
question about one prime — while the immune system retracted four claims, three of them our own
from this same session.

Artifacts: `CHAIN.md` B119–B139, notes `PRIZE_PROOF_ROUND517…536`, the scope note,
experiments R517/R519/R521/R525/R527. **The prize is not proved.**

---

## 1. Where it stands

> **`δ^* = 1 − ρ − a^*/n` with `a^* = 4097` at `n = 2^{20}`** — now reached by **three
> independent derivations** that agree: the structured census (`c·n/2^{s^*} ≤ A`), the
> information accounting (`a^*−1 = n/\log_2|F|`, the lie running out of bits to pay its
> conditions), and the list threshold. `δ^*(½) = 0.496093`, `δ^*(¼) = 0.746093`,
> `δ^*(⅛) = 0.871093`.

**The attack half** is a three-paragraph construction: two monomials `(x^{k+m}, x^k)` — the
classical deep holes — with the numerals as challenges, closed-form witnesses, and
correlated-agreement failure by a degree count. Its only non-elementary input is ★.

**The safety half** splits exactly:
`Bad = \{±e_1(B)\}` (an **exact integer**, `3^{N/2}` mass-constrained) `∪` (free-strata values,
**the residue**).

**The residue**, in final form: *does `p` divide the norm of some flat-ish ternary vector of
weight `≥ 16` at rank 128?* A finite, low-density lattice question about one named prime.

## 2. The six results

**The bridge (R525).** For any line, `rank\,M(S) = 0` ⟺ correlated agreement; `rank = 1` ⟺
exactly one bad challenge, the ratio. Hence `\mathrm{Bad}(L) = \mathrm{image}(S ↦ γ_S)` — an
**equality**. The census *is* the error. Two lines of rank algebra, no smoothness, every pair.

**The dual is the locator (R526).** `h_j(S) = (−1)^je_j(T)`, so every dual functional is a linear
form in the locator coefficients and **every line is a codimension-`(a−1)` linear section of one
variety**. B6 derived rather than posited.

**The base, exactly (R532).** `|\{e_1(B)\}| = 3^{N/2}` — an exact integer, verified — so
`c = \log_23/2`, **not** `H(μ)`. Retracts B122. The structured count is exactly `p`-independent
(255 / 8 / 25 at every prime tested) because *a clean build never wraps*.

**The fold in one identity (R533).** `∏(1−tz) = A(z)B(z²)`; `A(0)=1` makes `A` invertible, and
`B(z²)^{−1}` is even, so the rung-`a` condition ⟺ `A`'s odd coefficients vanish up to `a`, plus
the same problem at rung `⌈a/2⌉`. From it: the **carry dichotomy** (`u = 0` or `u ≥ a`, because
an even polynomial has antipodal roots — the antichain again) and **`F` derived**, closing the one
formula an audit had found was fitted.

**Prime accidents (R534).** An accident is `p \mid N(v)`; the norms are a fixed `p`-independent
set, so accidents are pure divisibility. Parseval + AM-GM give `|N(v)| ≤ w^{L/2}`, verified
attained — which **derives R404's weight floor**, and whose **equality case is spectral flatness,
explaining R405**. R404 + R405 + R413 are one mechanism.

**The list half (R536).** MCA pays `a−1` conditions, the list pays `a` — same bill, one line
longer. **MCA binds at every rate**, so `δ^*` is set by MCA and the list follows; DEEP comes free.
Both bounds verified. *The list is not a second open problem.*

## 3. The corrections (the immune system)

| claim | fate |
|---|---|
| R519's `ρ = ½` edge "resolves down" | **retracted** (R522) — omitted the rung-multiplicity term |
| extremality: coordinate section maximal | **retracted** (R527) — false at 2 of 6 points; the evidence had compared against *random*, never *structured*, sections |
| B122's `c = H(μ)` | **retracted** (R532) — family (`2^N`) conflated with image (`3^{N/2}`); the fibre is exponential, not the unit orbit |
| B126's "one instant check per prime" | **qualified** (R528) — the radix certificate is *prime-special*; only Goldilocks among production primes has the needed small integer |
| B117(ii)'s `F` | **upgraded** (R533) — was fitted to eight data points; now derived |
| "the converse is definitively false" / "a vanishing small-prime artifact" | both wrong; it is **prime-dependent** (R534), tracking norm divisibility exactly |
| batching multiplicity | **ledger correction** (R531) — the margin at `δ^*` is `14.6 − \log_2ℓ`, under 5 bits for a real AIR |

**And a calibration finding that fences much of our own evidence** (R534): with `3^L` vectors and
norms in `[1, L^{L/2}]`, the Poisson estimate is **asymptotically right and locally meaningless** —
every toy-scale measurement of the dirty side in this program sits in the failing regime.

## 4. The security scope (R528–R531)

Not proof work, but it is where the results meet practice:

- **Quantum**: Grover's only lever is Fiat–Shamir; interactive FRI keeps classical soundness.
  128-bit PQ proximity is unreachable with a 256-bit field. `δ^*` is a **classical-only**
  parameter (77 PQ bits), but **one bracket below it is the PQ optimum** — half the proof size of
  Johnson at equal PQ security.
- **The algebraic Fiat–Shamir risk**: our bad set is a *low-degree target* (64 cubics + one
  linear), so grinding becomes a polynomial system when FS uses an arithmetic hash. Criterion:
  the algebraic route wins iff `C(\text{spare}) < 2^{\text{spare}}`; the ROM is break-even.
  Exposure is the **recursion layers**, not outer proofs.
- **Three independent reasons — classical margin, post-quantum, and batching — all point to the
  same operating point: one bracket below `δ^*`.** Under 1.5 % proof-size cost.

## 5. What the steering did

The corrections were not accidents of diligence; each came from a specific instruction.
*"Avoid counting, everything should be clear from the horizon"* produced the width/register
reformulation (soundness = spare register width; a TIV is an overflow carry).
*"Make sure you understand all mechanisms and have derived all formulas"* found that `F` was
fitted — which produced R533. *"What do you need to check before banking?"* found the converse
error and the calibration finding. And the repeated returns to `R524_base-1-rung-incidence.py`
kept the work at rung 1, where — as the audit table showed — **our certainty is exact, and
decreases monotonically with distance from it.**

## 6. Remaining

1. **The residue** — the free-strata value count (equivalently: does `p` divide the norm of a
   flat-ish weight-`≥16` ternary vector at rank 128).
2. **★ at the named prime** — the radix congruence if it holds, else the conductor-256 route or
   one BKZ run (low density, `0.79`, so decidable).
3. **`ρ > ½`** — the constant `c` is uncomputed there.
4. **Writing** — including the paper, and `THE_PROOF.md`, which is deliberately stale: it predates
   B135–B139 and still carries ten `c = H(μ)` references.

**The prize is not proved.** But every mechanism in the chain is now derived rather than marked,
and the distance is one arithmetic question, one prime, and prose.
