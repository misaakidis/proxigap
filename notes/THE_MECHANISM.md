# The hidden mechanism, and what the other fields were pointing at

*2026-07-21. Two questions answered together, because the answer to the second is that every field
was pointing at the first. Companion to `THE_FORMULA.md`, `domain_and_prime.md`.*

---

## 1. The mechanism, in one sentence

Fixing the syndrome fixes the first `w` power sums, hence (Newton, `p > w`) the top `w` elementary
symmetric functions — the **top `w` coefficients of the locator** `σ_M`. So:

> **A fibre is the set of monic degree-`m` polynomials with prescribed top `w` coefficients that
> split completely over `μ_n`.**
>
> That is: **a linear family — an affine subspace of dimension `m − w = ρn` in coefficient
> space — meeting the totally-split-over-`μ_n` locus, which is highly non-linear and purely
> arithmetic.**

And there are exactly **two ways to be in that intersection**:

| | how it splits | why it is in the family |
|---|---|---|
| **forced** | `σ = ∏_k (X^{d₀} − c_k)` — a product of binomials, whose roots *are* `μ_{d₀}`-cosets, so it splits **for free** | core-invisibility: those factors contribute nothing to the top `w` coefficients, so they sit in the family **automatically** |
| **accident** | splits for **no structural reason** | coincidence |

**[VERIFIED]** at `n=16, m=6, w=2, p=97`: the max fibre has 5 members, and **all 5 are
accidents** — no forced splittings exist there, because `d₀ = 4 ∤ 6`, so no union of full blocks
has size 6. (This is the `Λ₀ = 0` case, consistent with everything measured.)

> **The residue is exactly: are the accidents rare?**

That is the hidden mechanism. It explains the formula's two terms (`invisible entropy` = the
forced part; `capacity deficit` = when accidents are forced by counting), the block structure
(blocks *are* the binomial factors of `X^n − 1`), and why the block-free stratum is the residue
(block-free = no binomial factor = no forced splitting = pure accident).

## 2. What the other fields pointed at — all the same thing

Every **exact** correspondence found the *same two-part decomposition* and located the difficulty
entirely in the second part:

| field | what it named | forced part | accident part |
|---|---|---|---|
| **statistical mechanics** (Matsubara–Matsuda lattice gas — an exact partition-function equality) | two fluids | **condensate** | **gas** |
| **superfluidity / roton softening** | commensurate vs incommensurate order | lattice-locked (coset) modes | stripe / generic modes |
| **information theory** | entropy accounting | **invisible entropy** (binomials are syndrome-blind) | capacity deficit / unexplained leak |
| **quantum chaos** | spectral form factor | **diagonal approximation** (permutation terms) | off-diagonal `κ₆` |
| **pseudorandomness / condensers** | lossless vs lossy | structured (PV-style relations) | the generic remainder |
| **complexity** | derandomisation | the bad locus (structured) | the generic locus |

> **Six independent fields, one decomposition.** None of them was *suggesting* the split — each
> arrived at it because it is genuinely there, and each named the same boundary between "forced by
> structure" and "true for no reason".

That convergence is the strongest evidence the decomposition is the real anatomy of the problem
rather than an artefact of how we set it up.

## 3. What the fields did *not* give — and this matters

**They gave no tools.** Every candidate technique the campaign has — the polynomial method,
determinism, rank reduction, SOS/Lasserre, Johnson on sub-domains — came from mathematics proper.
The cross-field work was **diagnostic, not instrumental**: it told us *what the object is* and
*where the difficulty sits*, never *how to bound it*.

Two of the six even supplied **impossibility** rather than method:

- **Kahale's spectral `d/2` barrier** (expander theory, 1995) is our `ℓ²`/operator exclusion,
  proved independently and decades earlier.
- **MacWilliams blindness** (coding theory) is the statement that any functional of `(n,k,q)` alone
  cannot see the evaluation set — which is why Diamond–Gruen's MDS-only result cannot bear on
  smooth domains either way.

And the analogies that were **vocabulary rather than correspondence** — the Maxwell-demon engine,
"gap", "freezing", "condensate" as a word — added nothing and cost corrections. That is the rule
the session earned: *exact correspondence pays; shared vocabulary misleads.*

## 4. Why the mechanism explains the impasse

Accidents are, by construction, **what has no structure**. So:

- Methods that exploit structure (coset, torsion, Galois, binomial, spectral) see only the forced
  part — they are *complete* on it and *blind* to accidents.
- Methods that count (moments, entropy, packing) see only the aggregate — they reproduce the
  accident *rate* but cannot bound its *maximum*.
- The two known boundaries are each one mechanism crossing threshold, hence computable; the
  interior asks for the **absence** of accidents, which is a different kind of claim.

> **This is why the problem is open and why it feels tautological: we have isolated exactly the
> part of the object that is defined by having no reason, and asked for a proof that it is small.**

## 5. Net

- **Mechanism:** a fibre is a *linear family of polynomials meeting the totally-split locus*;
  membership is either **forced** (products of binomials, syndrome-invisible, split for free) or
  **accidental**. The residue is whether accidents are rare. **[VERIFIED]** on the max fibre at
  `n=16, m=6` — all five members are accidents.
- **Six independent fields all pointed at the same two-part decomposition**, each naming the same
  forced/accidental boundary. That convergence is evidence the anatomy is real.
- **They supplied diagnosis, not tools** — and two supplied impossibilities (Kahale;
  MacWilliams) that we had derived independently.
- The impasse follows from the mechanism: structure-methods are complete on the forced part and
  blind to accidents; counting-methods get the rate but not the max.
