# THE PRIZE — ROUND 312 (computed + transfer): **Algorithm S's fold lever implemented, validated and run — the `h = 32` level that round 311 could not reach is settled (zero ternary relations over all `3^{32} = 2^{50.7}` vectors, in `2^{26.4}` operations and 59.5 seconds)**, the implementation is certified against R282's exact character sum on a positive control (`443\,777` relations found, `443\,777.0` predicted — agreement to the unit), the design law is exact — **the expected number of ternary relations is `(3/4)^h`, so the prize's relation lattice is expected to be ternary-free with a `53.1`-bit margin** — and **round 311's Algorithm-S cost table is corrected**: `2^{45.2}` was a block-list size, the certificate actually costs `2^{66.5}`, so the fold buys `2^{16.4}` over brute force and not `2^{37}`; the correction yields the round's most portable result, **for a certificate of emptiness the lattice geometry beats alphabet enumeration by `≈2^{30}`** (the radius-4 ball is empty by `189` bits while the ternary alphabet is only cut from `3^{128}` to `2^{66.5}`), which reinstates Algorithm E as the only feasible certified route and gives S its real role — *the arithmetic-only, floating-point-free certificate a formal proof wants*; plus **`LATTICE_TRANSFER.md`**, the answer to what this campaign gives to LWE, BDD, SIVP, CVP and SVP: four levers, all confined to rings, **nothing at all for generic lattices**; and — searching for a challenge to attempt — **the discovery that our relation lattice IS a TU Darmstadt Ideal Lattice Challenge instance, matrix for matrix** (Plantard–Schneider ePrint 2013/039 Algorithm 1 is our `relation_lattice(p, α, h)`), differing only in the determinant — `\det^{1/d} = 1024` there against `3.978` here, which is exactly why the challenge asks for a vector `2.80\times` **above** the algebraic floor and we must prove there is nothing **at** it

**2026-08-18.** Instructions: (carried over) run Algorithm E — the `h = 32` datapoint had failed on a
timeout; then: *explain how we can leverage our discovery for lattice challenges like LWE, BDD,
SIVP, CVP and SVP*. Both.

---

## 0. The failed run, and why it failed

Round 311's background job `buz6xx8jm` exited `124` (timeout) after printing `h = 8` and `h = 16`.
The cause was not mathematical: the exact-`Fraction` LLL in
`experiments/prize_round311_algE_lll_20260818.py` recomputes the **full** Gram–Schmidt inside the
size-reduction inner loop, which is `O(k^4)` rational operations per step and dies at `k = 32`. The
exhaustive ternary check at `h = 32` was hopeless for a different reason — `3^{32} = 2^{50.7}`.

Both are fixed by the fold, which is what Algorithm S was designed around.

---

## 1. Algorithm S, lever S-2 — implemented

`experiments/prize_round312_algS_fold_mitm_20260818.py`.

`α` has order `n = 2h`, so `α^h = -1` (**verified at `h = 8,16,32`**), and with `γ = α^2`,

> `D(α) \;=\; \underbrace{\textstyle\sum_j ε_{2j}γ^j}_{A(γ)} \;+\; α\underbrace{\textstyle\sum_j ε_{2j+1}γ^j}_{B(γ)}`

so a ternary relation is exactly a **collision** `A(γ) = -α\,B(γ) \pmod p` between two sets of size
`3^{h/2}`. The even side is materialised and sorted in place (`3^{16}` `uint64` = 344 MB at
`h = 32`); the odd side is streamed in `3^{8}`-blocks and probed by `searchsorted`; wrap-safe `uint64`
modular addition carries `p` up to `2^{64}-1`. No index array is stored — hits are rare, so the
matching even index is recovered by regeneration.

### Correctness, before the result

**Positive control.** `n = 32`, `p = 97`, `α = 28` — a modulus small enough that relations must exist:

| method | count (including the zero vector) |
|---|---|
| fold-MITM | **`443\,777`** |
| R282's exact character sum `\frac1p\sum_{λ}\prod_{i<h}\bigl(1+2\cos(2πλα^i/p)\bigr)` | **`443\,777.0`** |
| heuristic `3^h/p` | `443\,780.6` |

Two independent methods, exact agreement. The minimum weight found is `3`, against the AM–GM floor
`p^{2/h} = 1.772` — consistent. Also: `h = 8` and `h = 16` reproduce round 311's brute-force
ground truth (zero relations) exactly.

### The result

| `n` | `h` | `p` | `\log_2 p` | floor `p^{2/h}` | searched | MITM | saving | **relations** | s |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 8 | `65537 = Φ_{32}(2)` | 16.000 | 16.000 | `2^{12.7}` | `2^{7.3}` | `2^{5.3}` | **0** | `<0.1` |
| 32 | 16 | `4294967681` | 32.000 | 16.000 | `2^{25.4}` | `2^{13.7}` | `2^{11.7}` | **0** | `<0.1` |
| **64** | **32** | `18446744073709550593` | 64.000 | 16.000 | **`2^{50.7}`** | **`2^{26.4}`** | **`2^{24.4}`** | **0** | **59.5** |

> ### **312-A.** At `h = 32` with `\log_2 p = 64` the relation lattice contains **no ternary vector at all** — exhaustively, over all `3^{32}` of them. Round 311's level is settled.

---

## 2. The `(3/4)^h` law

The design scaling `\log_2 p = n = 2h` makes the heuristic count of ternary relations

> `\dfrac{3^h}{p} \;=\; \dfrac{3^h}{4^h} \;=\; \Bigl(\tfrac34\Bigr)^{h}`

exactly, at every level of the tower — which is why the floor `p^{2/h} = 16` is also level-independent.

| `h` | 8 | 16 | 32 | 64 | **128 (prize)** |
|---|---|---|---|---|---|
| `(3/4)^h` | `2^{-3.32}` | `2^{-6.64}` | `2^{-13.28}` | `2^{-26.56}` | **`2^{-53.12}`** |
| measured | 0 | 0 | 0 | — | — |

> ### **312-B.** The prize's relation lattice is expected to contain **no ternary vector whatsoever**, with a margin of `53.12` bits. The weight bound `w ≤ 16` is not what makes the certificate true; the design ratio `\log_2 p / h = 2` against the pigeonhole line `\log_2 3 = 1.585` is.

**Flagged coincidence.** `128\log_2(4/3) = 53.125` against R310's random AM–GM defect
`64\log_2 e^γ = 53.296`, because `e^{γ/2} = 1.334568` is within `0.09\%` of `4/3`. Two unrelated
computations; **not an identity; nothing rests on it.**

---

## 3. The correction to round 311

R311's table gave the "4-way fold tree, complete" at `≈2^{45.2}`. That number is
`C(32,16)2^{16}` — **the size of one 32-coordinate block list**, not the cost of the certificate.
Recomputed for `h = 128`, ternary, weight `≤ 16`:

| variant | time | memory |
|---|---|---|
| brute force | `2^{82.4}` | `O(1)` |
| **2-way fold MITM (all weight splits)** | **`2^{66.1}`** | `2^{40.0}` entries `= 9.1` TB at the balanced split |
| 4-way Schroeppel–Shamir over the fold tower | `2^{66.5}` | reducible to tens of GB |
| full ternary, no weight bound | `2^{202.9}` | — |

The dominant term is the *unbalanced* weight split — one half may carry all sixteen nonzeros — which
the balanced estimate `C(64,8)2^8 = 2^{40.0}` silently omitted.

> ### **312-C.** The fold buys `2^{16.4}`, not `2^{37}`. Algorithm S's exhaustive certificate at the prize scale costs `2^{66.5}` and is out of reach by about `2^{30}`.

---

## 4. What the correction teaches — the round's most portable result

Two certified routes to the same statement at `h = 128`, and they scale on different quantities:

| route | scales with | cost |
|---|---|---|
| **S** (combinatorial) | the **alphabet**: `3^h`, cut by the fold | `2^{66.5}` |
| **E** (geometric) | the **emptiness of the ball**: radius `4` in `\det = 2^{255}`, dimension `128`, holding `2^{-189.3}` expected points | dominated by BKZ preprocessing; the unpruned enumeration tree is nearly empty |

> ### **312-D.** For a certificate of *emptiness*, lattice geometry beats alphabet enumeration by `≈2^{30}`. The ring structure is worth `2^{16.4}`; the reduction is worth the rest.

This reinstates **Algorithm E as the only feasible certified route to the given-field statement**,
and it gives Algorithm S its real role, which is not speed:

- **S is pure modular arithmetic.** No floating point, no basis-quality assumption, no reliance on an
  enumerator's numerical correctness. Every step is an integer addition and a comparison. That is
  what a *formal* proof of emptiness can be built on.
- **E is cheaper but its certificate has real-analytic dependencies.** For a prize submission that
  distinction is not cosmetic.

So the two are complementary in the way a proof needs: **E to find the answer, S (at the levels where
it fits) to certify it without reals.** At `h ≤ 32` we now have both.

---

## 5. `LATTICE_TRANSFER.md`

The second instruction — what this buys for LWE, BDD, SIVP, CVP, SVP — is answered in the new
top-level document. Summary of its ledger:

| | transfers? | to what |
|---|---|---|
| **generic SVP** (SVP Challenge) | **no** — nothing, and said plainly | — |
| **ideal SVP** (Ideal Lattice Challenge) | yes | T1 norm window, T2 fold, T3 log-unit CVP, T4 flatness, plus the free `2h`-orbit |
| **CVP** | yes | T3 *is* a CVP in dimension `63` instead of `128`; Lemma P makes it unique up to torsion |
| **BDD / LWE** | ring instances only | T4 as a **distinguisher** (an honest Gaussian error is flat; a reduction artefact is not), T1 as a false-negative-free filter |
| **SIVP** | yes, trivially | all successive minima of an ideal lattice coincide (`ζ` is an isometry, `α^h = -1`), so one emptiness certificate settles every minimum |
| **generic LWE** (Darmstadt) | **no** | — |
| **LP/SDP bounds** | outward only | 295-A's two-point extremal functionals are the finite-field mirror of sparse forced zeros; but Graham–Sloane's `108.62`-bit floor means no LP/SDP sharpening closes the prize |

---

## 6. The challenge — `LATTICE_CHALLENGE_ATTEMPT.md`

Third instruction: find a challenge online and suggest how to attempt it. The search returned
something better than a target.

**Plantard–Schneider, ePrint 2013/039, Algorithm 1** builds the Ideal Lattice Challenge basis as
`\det` in the corner, `-α^i` down the first column, `1` on the diagonal — **which is, line for line,
`relation_lattice(p, α, h)` from round 311.** Same `\det ≡ 1 \bmod n`, same primitive-root search
for `α`, same ideal `(\det, ζ-α) ⊆ ℤ[ζ_n]`.

> ### **312-E.** The prize's relation lattice is a TU Darmstadt Ideal Lattice Challenge instance with the determinant turned down from `2^{10d}` to `2^{2d}`. We have been working on a public challenge instance without knowing it.

The eight-bits-per-dimension difference is the whole story:

| | challenge (`d = 128`) | prize (`d = 128`) |
|---|---|---|
| `\det^{1/d}` | 1024 | 3.978 |
| algebraic floor `λ_1 ≥ \det^{1/d}` | 1024 | `λ_1^2 ≥ 15.83` ✓ (I1) |
| Gaussian heuristic | 2870 | `λ_1^2 ≈ 124.3` ✓ (`118.6` in the `\sqrt{d/2πe}` form) |
| `\mathrm{GH}/\text{floor} = Γ(d/2+1)^{1/d}π^{-1/2}` | **2.80** | **2.80** — depends only on `d` |
| what is asked | a vector **at** GH | prove nothing exists **at the floor** |

Both of `THE_ALGORITHM`'s published constants fall out of the challenge's own formulas. And the
assessment is negative in the honest direction: of our five levers, **T2 and T5 are void at
`\det^{1/d} = 1024`** (no small alphabet), **T3 is hopeless against `δ = 1.0069`**, **T1 is a
stopping rule with `2.80\times` slack**, and the `2d`-orbit is already standard practice. There is
**no realistic Hall-of-Fame entry**: SVP HoF is `d = 180` at norm 3536 (threshold 3553), α-SVP is
`d = 796` at 761 113 (threshold 815 104) — both barely under, both G6K-class work.

What the challenge *is* good for is a bench: A1 confirm the basis identity against a downloaded
file; **A2 the decisive A/B test of T4** (score by flatness `Δ` vs by length, identical budgets,
`d = 52\dots64`, 20 seeds, exact ground truth available); A3 the normalised-minimum survey, which
answers the challenge paper's *own* stated open question about whether different cyclotomic indices
differ — using the `λ_1/\det^{1/d}` statistic our campaign already measured at `1.06` and `1.69`.
Plus one free contribution: the norm floor `\|v\|_2 ≥ \det^{1/d}` is an unconditional, one-FFT,
false-negative-free membership check for ideal-lattice submissions — and the site's sibling Lattice
Challenge is **currently disabled for having accepted incorrect solutions.**

---

## Fences

- `312-A` is a statement about **one** prime. It is evidence about the typical prime and a
  certificate about that prime; the prize quantifies over **all** admissible primes — the selection
  problem (R300), untouched here.
- `312-B`'s `(3/4)^h` is a **heuristic count**, not a bound. It predicts; it does not prove. The only
  proved statement in this direction remains the AM–GM floor `\|ε\|^2 ≥ p^{2/h} = 16`.
- `312-C` corrects R311. R311's note and `THE_ALGORITHM.md` are patched to point here.
- `312-D`'s claim that E's enumeration tree is "nearly empty" is a **Gaussian-heuristic estimate**,
  not a measurement. Measuring the actual node count at `h = 128` on a BKZ-reduced basis has not
  been done, and until it is, "E is feasible" is a well-supported expectation and not a fact.
- The `h = 32` run needed `≈400` MB; `h ≥ 34` needs more memory than this machine has free. The fold
  is not the obstruction — RAM is.
- `LATTICE_TRANSFER.md` carries its own citation-verification list; none of Amoroso–Dvornicich,
  CDPR, Biasse–Song, Albrecht–Bai–Ducas, Cheon–Jeong–Lee, Kirchner–Fouque, Graham–Sloane has been
  re-checked against a source this round.
- `312-E` is read from the PDF of ePrint 2013/039. **No challenge file has been downloaded or
  parsed**, so the basis identity is a reading of a paper, not a verified fact, until A1 runs.
  Challenge records and criteria were fetched 2026-08-18; the Hall of Fame pages carry no dates.
- The GH/threshold table was computed here from the paper's formulas, not quoted from the site.
- No subagents, no workflows, no new claims in the corpus ledger.

**The prize is not proved.** But three things are truer than they were: the level round 311 could
not reach is settled and empty; the margin at the prize scale has a name and a number, `(3/4)^{128}
= 2^{-53.12}`; and our own headline cost estimate was wrong by `2^{21}` in our favour, which we
found by recomputing it rather than by quoting it.
