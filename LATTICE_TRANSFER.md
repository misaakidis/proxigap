# LATTICE TRANSFER
### What the proximity-prize campaign actually gives to LWE, BDD, SIVP, CVP and SVP — and what it does not


> **UPDATED BY ROUND 349 (2026-08-19).** This file is the *transfer* ledger (what we give to
> LWE/BDD/SIVP/CVP/SVP). For the fuller picture — the five equivalent forms of the prize's own
> lattice question (`ℓ_∞`-SVP, cube emptiness, ternary Ring-SIS, density-`0.502` modular
> knapsack, theta), the **certify-absence direction** that makes the standard toolkit point the
> wrong way, and the post-337 exportable results (337-B's unconditional `ℓ_∞` bound for the
> family; 338-A/340-A's exact theta identities; 338-B's proved no-go for ternary Weyl-sum
> cancellation; `(H)` recognized as a smoothing-parameter statement) — see
> `notes/PRIZE_PROOF_ROUND349_20260819.md`. Nothing below is retracted.

**2026-08-18, round 312.** Question: *how can we leverage our discovery for lattice challenges like
LWE, BDD, SIVP, CVP and SVP?*

The short answer, stated before the details so it cannot hide behind them:

> **Four of our levers transfer, one of them is new, and the biggest one points the other way.**
> The norm window, the fold, the log-unit reduction and the flatness objective are all real and all
> apply to *ideal / ring* instances (Ring-LWE, NTRU, the Ideal Lattice Challenge). **None of them
> applies to a generic lattice**, so the SVP Challenge and the Darmstadt LWE Challenge are untouched.
> And this round's own measurement produced the sharpest transferable statement of all, which is a
> *negative* one about our own algorithm: **for a certificate of emptiness, the ring structure is
> worth `2^{16}` and the lattice geometry is worth `2^{46}` — combinatorial search over the
> alphabet is the wrong tool, and the same arithmetic applies to every ternary-SIS instance.**

---

## 0. The object, restated in each community's vocabulary

Everything below concerns one lattice. It is worth writing it four ways, because each community's
name for it comes with a different toolbox.

| said as | statement |
|---|---|
| **number theory** | `𝔭 = (p,\; ζ - α)`, a degree-one prime ideal of `ℤ[ζ_{256}]` above `p`, `N(𝔭) = p` |
| **lattice** | an **ideal lattice** of dimension `h = 128` in `ℤ[x]/(x^{128}+1)`, `\det = p ≈ 2^{255}` |
| **crypto** | a **Ring-SIS** instance: `q = p`, `\mathbf a = (1, α, α^2, \dots, α^{127})`, solutions ternary, `β = 4` |
| **combinatorics** | a **modular knapsack**: `\sum_{i<128} ε_i α^i ≡ 0 \pmod p`, `ε ∈ \{0,\pm1\}^{128}` |

Two structural facts we use throughout, both verified numerically this round:

- **`α^{h} = -1`** (checked at `h = 8, 16, 32`). Hence multiplication by `ζ` is the negacyclic shift,
  an **isometry** of `ℤ^h`, and `𝔭` is stable under it. The lattice therefore carries a free
  symmetry group of order `2h = 256`.
- The residue **splits along the fold**: writing `D(z) = A(z^2) + z\,B(z^2)` with `γ = α^2`,
  `\;D(α) = A(γ) + α\,B(γ)`, and `A, B` are ternary vectors of length `h/2` over the **subfield**
  `ℚ(ζ_{n/2})`.

**The direction of our question is the unusual one.** Cryptanalysis asks *find a short vector*. We
ask *prove there is none below `β`* — a **hardness certificate**. Everything about which tool wins
changes when the answer must be "empty, and here is why".

---

## 1. The five transferable assets

| # | asset | where it came from | status in the literature |
|---|---|---|---|
| **T1** | **norm window.** `\|v\|_2^2 ≥ \|N(v)\|^{2/h} ≥ N(I)^{2/h}` by Parseval + AM–GM; and `\log_2\|N(v)\|` is **one FFT**, so it is a *rejection test*, not just a bound | R288-A (I1) | the **bound** is textbook for ideal lattices; the **2-bit-window rejection test** is the operational form |
| **T2** | **the fold.** `N_{K/K^+}(D) = A(γ)^2 - γB(γ)^2`: a *canonical* meet-in-the-middle split whose halves are ring data one level down, recursing through the whole tower | R311 S-2, **implemented and run this round** | the tower is heavily used, but as a *lossy* norm descent (subfield attacks); the **lossless, exhaustive** use is ours |
| **T3** | **log-unit reduction.** Inside a norm class every element is a unit multiple, and by AM–GM *shortest = flattest*; so reduction is a **CVP in dimension `h/2-1 = 63`**, not `128` | R308, R311 S-3 | this is **CDPR / Biasse–Song** — known, and it is exactly why ideal-SVP is subexponentially easier. Ours is **Lemma P**, a uniqueness-up-to-torsion sharpening with a `29\%` margin |
| **T4** | ~~**flatness, not length.** Climb `Δ(v) = \tfrac h2\log_2\|v\|_2^2 - 2\log_2\|N(v)\|` (zero exactly at flatness) instead of `\|v\|`~~ **RETRACTED as a search objective** (QUANTUM_ALGOS round 1): `Δ` is scale-invariant, `corr(Δ,\log\|v\|) = +0.011`, loses 6/6 on real challenge instances. Survives only as a *distinguisher* claim (§5), untested. Note the coefficient here is also wrong: the AM–GM form is `-\log_2\|N(v)\|`, not `-2\log_2\|N(v)\|` | R305-A, R310 (measured); refuted on external data 2026-08-18 | see [`QUANTUM_ALGOS.md`](QUANTUM_ALGOS.md) §3.2 |
| **T5** | **the counting law.** For ternary solutions mod `q` in dimension `h`, the expected count is `3^h/q`; the prize's design scaling `\log_2 q = 2h` makes this exactly `(3/4)^h` | measured this round | the pigeonhole is elementary; the **exact `(3/4)^h` design ratio** is the useful form |

---

## 2. What this round measured (and what it corrects)

**Algorithm S's lever S-2 is now implemented, validated and run.**
`experiments/prize_round312_algS_fold_mitm_20260818.py`.

| `n` | `h` | `p` | `\log_2 p` | floor `p^{2/h}` | vectors searched | MITM cost | saving | **ternary relations** | time |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 8 | `65537` | 16.000 | 16.000 | `2^{12.7}` | `2^{7.3}` | `2^{5.3}` | **0** | `<0.1` s |
| 32 | 16 | `4294967681` | 32.000 | 16.000 | `2^{25.4}` | `2^{13.7}` | `2^{11.7}` | **0** | `<0.1` s |
| **64** | **32** | `18446744073709550593` | 64.000 | 16.000 | **`2^{50.7}`** | **`2^{26.4}`** | **`2^{24.4}`** | **0** | **59.5 s** |

- `h = 8, 16` **reproduce round 311's brute-force ground truth exactly** — the fold split is correct.
- `h = 32` is **new**: round 311's exhaustive loop over `3^{32} = 2^{50.7}` vectors timed out; the
  fold does it in `2^{26.4}` operations and one minute. **The `h = 32` relation lattice contains no
  ternary vector at all.**
- **Positive control.** At `n = 32, p = 97` (where relations must exist) the MITM returns
  **`443\,777`** relations; R282's exact character sum `\frac1p\sum_λ\prod_i(1+2\cos(2πλα^i/p))`
  returns **`443\,777.0`**; the heuristic `3^h/p` gives `443\,780.6`. Two independent methods agree
  to the unit. The zero-counts above are trustworthy.
- **The law.** `(3/4)^h` predicts `10^{-1}, 10^{-2}, 10^{-4}` relations at `h = 8, 16, 32`. Measured
  `0, 0, 0`. At the prize scale `(3/4)^{128} = 2^{-53.12}`: **the prize's relation lattice is
  expected to contain no ternary vector whatsoever, with a 53-bit margin.**

> **A numerical coincidence, flagged as such.** `128\log_2(4/3) = 53.125` against R310's measured
> random AM–GM defect `64\log_2 e^γ = 53.296`. The two arise from unrelated computations (a counting
> density and a flatness expectation) and agree because `e^{γ/2} = 1.33457` is within `0.09\%` of
> `4/3`. **This is not an identity and no argument here rests on it.**

### The correction

Round 311's cost table for Algorithm S at `h = 128` **quoted a list size as a total cost**. Recomputed:

| variant | time | memory |
|---|---|---|
| brute force over ternary `w ≤ 16` | `2^{82.4}` | `O(1)` |
| **2-way fold MITM, all weight splits** | **`2^{66.1}`** | `2^{40.0}` entries (`9.1` TB) at the balanced split |
| 4-way Schroeppel–Shamir over the fold tree | `2^{66.5}` | reducible to tens of GB |
| full ternary, no weight bound | `2^{202.9}` | — |

**R311's `≈2^{45.2}` was `C(32,16)2^{16}`, the size of one 32-coordinate block list, not the cost of
the certificate.** The honest saving from the fold is **`2^{16.4}`**, not `2^{37}`. At `2^{66.5}` the
exhaustive certificate is out of reach by roughly `2^{30}`.

### The lesson, and it is the transferable one

Compare the two certified routes at `h = 128`:

- **combinatorial** (Algorithm S): cost scales with the **alphabet**, `3^h` cut by the fold to `2^{66.5}`;
- **geometric** (Algorithm E): cost scales with the **emptiness of the ball**, and the radius-`4`
  ball in a lattice of determinant `2^{255}` in dimension `128` holds `2^{-189.3}` expected points,
  so a full (unpruned, hence certified) enumeration on a reduced basis has an almost empty tree.

> ### **When the target ball is empty by 189 bits, lattice geometry beats alphabet enumeration by about `2^{30}`.** The ring structure is worth `2^{16.4}` here; the reduction is worth the rest.

This is a general statement about **certified** short-vector search, and it is the single most
portable thing this round produced. It also says where each tool belongs: **S is dearer but is pure
modular arithmetic** — no floating point, no basis quality assumption, machine-checkable end to end,
which is what a prize-grade formal proof wants; **E is cheaper but its certificate rests on a
floating-point reduction and on the enumerator's correctness.** For a proof, that difference is not
a detail.

---

## 3. SVP

**Generic SVP (the SVP Challenge, Goldstein–Mayer lattices): nothing transfers.** There is no
algebraic norm, no subfield tower, no unit group. T1, T2, T3 are vacuous. T4 has no content without a
norm to define the defect. Said plainly so it is not mistaken for modesty: **our work gives no
advantage on generic SVP.**

**Ideal SVP (the Ideal Lattice Challenge, and any cyclotomic instance): all four levers apply.**

```
IDEAL-SVP PIPELINE using T1-T4
  1. free lower bound      lambda_1(I)^2 >= N(I)^(2/h)          (T1; costs nothing, and it tells
                                                                 you when to stop)
  2. free symmetry         the zeta-orbit gives 2h vectors per   (negacyclic shift; a 2h-fold
                           candidate, all of equal length         saving in any sieve or database)
  3. reduce                BKZ on the ideal lattice
  4. score candidates      by Delta(v), the AM-GM defect (T4),    (one h-point FFT per candidate)
                           NOT by ||v||
  5. within a norm class   CVP in the (h/2-1)-dim log-unit        (T3 = CDPR; Lemma P makes the
                           lattice -> the flat representative      answer unique up to torsion)
  6. certified emptiness   unpruned enumeration at radius R,      (the ball is empty by many bits;
                           OR the fold-MITM (T2) if the target      the fold version needs no
                           alphabet is small                        floating point at all)
```

Step 2 alone is a `2h`-fold constant saving that costs nothing, and step 4 is a one-line change to
an existing pipeline's scoring function. Steps 1 and 6 are the ones that give a **certificate**
rather than a record.

**What we can honestly claim on the challenge itself:** the challenges reward *finding* short
vectors; our tools answer *is this region empty*. The overlap is step 4 (a cheap re-scoring worth
testing) and step 2 (a free constant). We would not be answering a posted challenge.

---

## 4. CVP

**Our own algorithm contains a CVP, and that is the point.** T3 says: within a fixed norm class, all
elements are unit multiples of one another, and the shortest is the flattest. Flatness is smallness
of the logarithmic embedding. So the search *inside a norm class* is a **closest-vector problem in
the `63`-dimensional log-unit lattice**, replacing a `128`-dimensional problem by a `63`-dimensional
one with an explicit, well-conditioned cyclotomic-unit basis.

The transferable pattern is the general one:

> **If a lattice carries a multiplicative invariant, factor the search by it.** The invariant's
> level sets are orbits of the invariant's kernel (here the units), and searching one orbit is a CVP
> in the kernel's own (much smaller, much better-conditioned) lattice. This is what makes
> ideal-CVP/SVP subexponential where generic CVP is not.

Ours adds one thing to the standard version: **Lemma P** (R308) — via Amoroso–Dvornicich's
`\log 5/12` height lower bound, the flat representative in a norm class is **unique up to the `2h`
torsion units**, with a `29\%` margin. That converts "the CVP returns a candidate" into "the CVP
returns *the* candidate, and the sweep over the remaining ambiguity is `2h = 256` cheap tests". For
ideal-lattice CVP with a small norm class, that is a usable strengthening.

*Citation flagged for verification: Amoroso–Dvornicich; Cramer–Ducas–Peikert–Regev; Biasse–Song.*

---

## 5. BDD and LWE

BDD is LWE. Here the transferable asset is **T4, flatness — as a statistic, not as an objective.**

**The observation.** An honest LWE/BDD error `e` is i.i.d. Gaussian in the coefficient embedding.
Under the `h` complex embeddings its coordinates `e(ζ^j)` become `h` nearly independent complex
Gaussians of equal variance, so `\{|e(ζ^j)|\}` is tightly concentrated and the AM–GM defect

> `Δ(e) = \tfrac h2 \log_2 \|e\|_2^2 - \log_2 |N(e)|`

sits at its **random value**, which R170/R310 measured as `\tfrac h2 \log_2 e^γ` (`53.3` bits at
`h = 128`, measured `51.9`). A *spurious* candidate — a lattice vector produced by reduction, a
wrong guess in a Babai lift, a decoding error — is a structured object and is **not** flat: R310's
annealing needed thousands of steps to push a random ternary vector from defect `53` down to `10`,
and could not reach the required `≤2`. So:

- **as a distinguisher**: `Δ` separates "this residual is the real error" from "this residual is a
  reduction artefact", at the cost of **one FFT**;
- **as a pruning score** inside Babai/enumeration for ring instances: rank partial candidates by `Δ`
  of the completed vector's projection rather than by length;
- **as a hard filter (T1)**: if the instance is ring-based and the error is bounded, `N(e)` is a
  bounded nonzero integer, so the norm window rejects with **no false negatives** — it is the actual
  condition, not a proxy for it.

**Where this applies and where it does not.**

| instance | applies? |
|---|---|
| Ring-LWE, Module-LWE, NTRU (cyclotomic) | **yes** — there is a norm, a tower and a unit group |
| the Darmstadt **LWE Challenge** (generic `A`) | **no** — no ring structure, so T1–T4 are all vacuous |
| Ring-SIS / ternary-SIS parameter selection | **yes** — see T5 below |

**T2 and the subfield attacks.** The fold is the same map used by the norm-descent attacks on
overstretched NTRU (Albrecht–Bai–Ducas; Cheon–Jeong–Lee; Kirchner–Fouque — *citations flagged*).
The distinction worth making: those attacks push the **problem** down a level, which is lossy and
works only when the parameters are overstretched. Our use pushes the **enumeration** down a level,
which is lossless and works always — at the price of being an enumeration. Both are the same
`N_{K/K^+}(D) = A(γ)^2 - γB(γ)^2`; they differ in whether you keep the fibre.

**T5 as a parameter check.** For ternary-secret SIS with modulus `q` in dimension `h`, solutions
exist in expectation iff `3^h > q`, i.e. `\log_2 q < 1.58496\,h`. The prize's design sits at
`\log_2 q = 2h`, **`26\%` above the line**, giving the `(2 - \log_2 3)h = 0.415\,h` bits of margin —
`53.1` bits at `h = 128`. This is the elementary pigeonhole line, but stated as a **ratio**
`\log_2 q / h` it is a one-glance safety check for any ternary deployment, and it is *different*
from the usual `β\sqrt{h\log q}` Minkowski line: pigeonhole says *no solution exists*, Minkowski says
*a solution exists and is short*. Between the two lies the interesting regime; the prize sits above
both.

---

## 6. SIVP

For an ideal lattice this is the cheapest transfer of all, and it strengthens our own certificate.

Multiplication by `ζ` is an isometry (the negacyclic shift, verified above via `α^h = -1`) and `𝔭`
is stable under it. So for any nonzero `v ∈ 𝔭`, the orbit `\{ζ^j v\}_{j<h}` consists of `h` vectors
of **equal length**, and it spans a finite-index sublattice because `ℤ[ζ]` is a domain of degree `h`.
Hence

> `λ_1(𝔭) = λ_2(𝔭) = \dots = λ_h(𝔭)`  — **all successive minima of an ideal lattice coincide.**

(Standard; recorded here because of what it buys.) Two consequences:

- **SIVP ≡ SVP on ideal lattices**, so nothing extra is needed for the SIVP form of any cyclotomic
  challenge; and
- **one emptiness certificate settles every minimum at once.** Our target statement "no vector with
  `\|v\|_2^2 ≤ 16`" is therefore simultaneously a statement about `λ_1` *and* about `λ_{128}`,
  which is why a single exact-SVP run settles every weight `≤ λ_1^2` in one go (R310 §4).

The campaign's conservation laws (R290 memory, R298 chords, R299 pencils) are all **orbit sums** for
exactly this `ζ`-action — that is what they are, structurally, and it is why they always deliver a
*total* and never a *selection* (R300, the selection problem).

---

## 7. The other side of the ledger: LP and SDP bounds

The user's standing intuition — *the close will come from the geometry of SDP* — points at the one
place where transfer runs **from us to the lattice world** rather than the reverse.

| our side | lattice side |
|---|---|
| rung-`a` list `≡` binary constant-weight code `A(n, 2a+2, k+a)` | sphere packing in `ℝ^d` |
| Delsarte LP on the Johnson scheme `J(n,w)` | Cohn–Elkies LP on `ℝ^d` |
| Hoffman bound `≡` shadow bound `≡` clique–coclique (agree to `0.02` bits) | the three classical packing bounds |
| **295-A: extremal functionals are two-point evaluations on `ℙ^1`** | the "magic function has few zeros" phenomenon (Viazovska) |
| kissing certificates at rung `a` | kissing numbers, Musin's SDP |

The census result (295-A) — that the extremal dual functionals have *tiny support*, concentrated at
two points of `ℙ^1` — is the finite-field mirror of the fact that the optimal Cohn–Elkies functions
are determined by a sparse set of forced zeros. If it sharpens anything, it sharpens
**constant-weight code bounds**, not lattice packings.

**And the fence that governs this whole column:** Graham–Sloane gives
`A(n,2δ,w) ≥ C(n,w)/q^{δ-1}`, a floor **`108.62` bits** below what the prize needs, and that floor is
invisible to every LP/SDP refinement because it is a *realizability* statement, not a counting one.
So: our LP/SDP machinery is portable outward, but **no amount of LP/SDP sharpening closes the prize.**
That has been the campaign's standing conclusion since R274 and this round does not change it.

---

## 8. Concrete things that could actually be run

> **A challenge that is literally this lattice.** Round 312 found that the TU Darmstadt **Ideal
> Lattice Challenge** is generated by *the same basis matrix* as `𝔭`, with `\det^{1/d} = 1024`
> instead of `3.978`. The entry criteria, the current records, a lever-by-lever assessment and a
> three-experiment plan are in **`LATTICE_CHALLENGE_ATTEMPT.md`**. Summary: no realistic Hall-of-Fame
> entry, but the challenge is the right external bench for the one untested lever (T4).


Ordered by ratio of value to effort. None of these is started; none is authorized here.

1. **`Δ`-rescoring in an existing ring-LWE / NTRU pipeline.** One FFT per candidate, a one-line
   change to the scoring function, immediately falsifiable. The cheapest real test of T4.
2. **The `2h`-orbit dedup** in any ideal-lattice sieve database. A free constant factor, already
   standard in good implementations — worth confirming it is switched on rather than reinventing it.
3. **Fold-MITM certificates for small ideal lattices** (`h ≤ 32` measured here; `h ≤ 40` reachable
   with more memory). Gives *exact, arithmetic-only* emptiness certificates where a sieve gives only
   a heuristic minimum. Useful as ground truth for calibrating sieves — which is exactly how we used
   it against R311.
4. **The `(3/4)^h` / `\log_2 q = 1.585\,h` line** as a published sanity check for ternary-SIS
   parameters.
5. **Certified enumeration at `h = 128` (Algorithm E)** — by §2's arithmetic this is the only
   feasible certified route for the prize itself, and its cost is dominated by BKZ preprocessing,
   not by the enumeration tree.

---

## 9. Fences

- **Generic lattices get nothing from this work.** T1–T4 all require a number field. The SVP
  Challenge and the Darmstadt LWE Challenge are untouched, and any claim otherwise would be false.
- **T1 (the norm bound) and T3 (log-unit reduction) are known** — textbook and CDPR respectively.
  What is ours is the *operational* form of T1 (a two-bit rejection window computed by one FFT),
  Lemma P's uniqueness margin inside T3, and the lossless form of T2.
- **T4 is a proposal, not a result.** It is measured on our instance (R310) and has not been tested
  against any lattice-challenge instance or against the literature.
- **T5 is elementary.** The pigeonhole `3^h` vs `q` is not new; only the design-ratio phrasing is.
- **Round 311's Algorithm-S cost table is corrected here** (`2^{45.2}` was a list size; the
  certificate costs `2^{66.5}`). The corrected numbers are recomputed in §2 and the `h = 32`
  measurement is the only one that was run.
- **The `53.1` vs `53.3` bit agreement is a numerical coincidence**, flagged, and load-bearing on
  nothing.
- Citations flagged for verification: Amoroso–Dvornicich, CDPR, Biasse–Song, Albrecht–Bai–Ducas,
  Cheon–Jeong–Lee, Kirchner–Fouque, Graham–Sloane, Viazovska, Musin, and all challenge-record ranges.
- The `h = 32` result is a statement about **one** prime, `p = 18446744073709550593`. It is evidence
  about the *typical* prime and a certificate about *that* prime. The prize needs **all** admissible
  primes, which is the selection problem (R300) and is not touched here.

**The prize is not proved.** But the question "what does this buy elsewhere?" has a defensible
answer for the first time: four levers, one of them new, all of them confined to rings — and a
measured lesson that cuts against our own algorithm, which is that for a certificate of emptiness the
geometry of the lattice is worth thirty binary orders of magnitude more than the arithmetic of the
alphabet.
