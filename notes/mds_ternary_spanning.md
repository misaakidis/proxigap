# The MDS ternary-spanning sweep — the exported wall, answered NO

Instrument note. The empirical attack on the wall R209 relocated out of L1 and into pure
coding theory:

> **Does the {−1, 0, +1} sublattice of an MDS code already span it?**

The classical theorem (minimum-weight codewords span an MDS code) supplies a spanning set
with *arbitrary* entries, which is not allowed here. L1 — measured at 30/30 rows in
`notes/lambda_module_stability.md` — is the special case where the code is the band kernel
W = { v ∈ F_p^m : v̂(j) = 0, j ∈ C } and the spanning set is the sporadic differences
1_A − 1_B, ternary by construction. The corpus's own counting-frame object is the same one:
*"the ternary codewords of the [n, n−q, q+1] GRS code"*.

**Measurement, not adjudication.** Files: `experiments/mds_ternary_spanning.py`,
`..._out.txt`, `..._manifest.json`. Every number tagged `EXACT`/`SAMPLED` and `[G]`/`[O]`.

---

## 0. Pre-registration and feasibility, both before any result

**Pre-registered question** (either answer is the result): does span(ternary codewords)
equal the full code at every cell, or is there a counterexample? A counterexample settles
L1's *generality* negatively and is the headline if found.

**Feasibility, stated first.** The naive enumeration is 3^m — 43 million at m = 16. It is
replaced by an **exact meet-in-the-middle**: enumerate 3^⌈m/2⌉ ternary half-vectors,
store partial syndromes H_L c_L, then enumerate the right half and look up −H_R c_R. Every
ternary codeword is found exactly once, so the counts are **exhaustive and exact** at cost
2·3^{m/2}: 6 561 per side at m = 16, 531 441 at m = 24. The sweep runs m ≤ 20; m ≥ 28 is
**not delivered**. Rank is streamed (no memory cost); the weight profile is windowed and
capped, and where the cap binds the cumulative rank is a **lower bound**.

---

## 1. Validation — all checks pass

| # | check | result |
|---|---|---|
| V1 | meet-in-the-middle vs **brute force over all 3^m** at m = 10, p = 11 | counts and ranks **AGREE** |
| V2 | the band kernel is MDS, by **exhaustive minors** | True at all three cells checked |
| V3 | **L1's gate**: ternary rank and aperiodic-only rank at (m=16, C={0,1,2}) | **13/13 at p = 97 and p = 17** — agrees with L1 |
| V4 | the reporting symmetry is a theorem (cyclic code + negation-closed), verified before use | 594 codewords × 2 symmetries, **0 failures** |

---

## 2. The verdict: **counterexamples exist, abundantly, and the smallest is in our own family**

**43 cells: 24 span, 19 deficit.**

**The smallest counterexample, in full:**

```
band  m=8  C={0,1,2}  p=17        [m,k,d] = [8,5,4],  MDS = True
nonzero ternary codewords: 2      (EXACT, exhaustive)
rank spanned: 1 of 5              deficit 4
minimum ternary weight: 8
```

Two ternary codewords in a 5-dimensional MDS code — they cannot span, and no appeal to
MDS-ness can make them.

**And L1's own family fails as soon as p grows.** Same n = 16, same C = {0,1,2}, same
[16,13,4] MDS code, only the prime changes:

| p | ternary codewords | rank | k | verdict |
|---|---|---|---|---|
| 17 | 18 050 | 13 | 13 | spans |
| 97 | 594 | 13 | 13 | spans (L1's cell) |
| **193** | **146** | **10** | 13 | **DEFICIT 3** |
| **769** | **18** | **3** | 13 | **DEFICIT 10** |

L1 was measured at p = 17 and p = 97. **It fails at p = 193.** So the spanning clause is
not a property of the band kernel, and *a fortiori* not of MDS-ness.

Deficits by family: A (band kernel) 5/9, B (monomially scrambled) 10/18, C (random points,
multipliers 1) 2/8, D (generic GRS) 2/8.

---

## 3. Why — the forward laws, and they are sharp

**The inversion wall, named.** Given that a code spans or does not, there is no route back
to the structural property responsible. So the laws are **generated forward from the cell
parameters alone** and compared. `[G]` / `[O]`.

- **G1** (naive annealed): count ≈ 3^m/p^{m−k} − 1.
- **G1b** (the corrected law, and the one that works): *G1 is wrong whenever a parity row
  is satisfiable over ℤ rather than only mod p.* With all column multipliers 1 the j = 0
  row **is** such a row — Σ_x c_x = 0 has ternary solutions over ℤ — so it costs **no**
  factor of p and the count becomes **T(m)/p^{r−1}**, T the central trinomial coefficient
  #{c ternary : Σc = 0}. With random multipliers the row becomes Σ λ_i c_i = 0, generically
  **not** ℤ-satisfiable, and the count falls back to G1.
- **G3**: spanning needs at least k codewords. **Holds at 43/43 cells.**

**Observed / G1b, by family** (cells with G1b ≥ 5, so the ratio means something):

| family | n | min | max | mean |
|---|---|---|---|---|
| A band kernel, multipliers 1 | 6 | 0.99 | 2.31 | **1.24** |
| B monomially scrambled | 9 | 0.61 | 1.13 | **0.98** |
| C random points, multipliers 1 | 8 | 0.98 | 2.05 | **1.23** |
| D random points **and** multipliers | 6 | 0.91 | 1.17 | **1.01** |

The count is annealed to within ~25 % once the one ℤ-satisfiable row is accounted for.
**The enhancement comes from the multipliers being 1 — not from the evaluation set being
μ_m**: family C (random points, multipliers 1) shows the same 1.23× as family A, and
family D (add random multipliers) drops to 1.01.

### The monomial argument, which is why the wall could not have been closed as stated

MDS-ness is invariant under monomial equivalence (scale coordinate i by λ_i). Ternary-ness
is **not**. So *if* ternary spanning followed from MDS-ness alone it would have to survive
every scramble — and family B shows it does not: at p = 769 three independent scrambles of
a spanning [16,13,4] code give **0, 0, 0** ternary codewords. Same code up to monomial
equivalence, same [m,k,d], same MDS-ness, spanning rank 13 → 0.

**This is close to a proof and the note says so without taking the step**: the sweep
establishes the existential statement (some monomial image of a spanning MDS code fails),
which is all the wall's generality turns on.

### The p-independent floor, exact

At every n = 16, C = {0,1,2} band cell — p = 17, 97, 193, 769 alike — there are **exactly
12 ternary codewords whose Fourier coefficients vanish in characteristic 0**, spanning
**rank 3**, and they lie in the code for *every* admissible prime. So

> ternary population = a p-independent char-0 core (12 words, rank 3)
> + a p-dependent annealed population of size ≈ T(m)/p^{r−1}.

Spanning needs the second part, which dies as p grows. At p = 769 the total is 18 = the
12-word core plus 6 accidental ones, and the rank is exactly the core's 3. **In the prize's
regime (huge p) only the core survives, and it spans 3 of 13.**

---

## 4. The weight structure (the classical theorem's analogue)

Recorded per cell: d, the minimum ternary weight, and whether the minimum-weight ternary
codewords alone span. **Minimum-weight ternary codewords generally do NOT span** — true at
only **7 of the 35** cells that have any ternary codeword, and the minimum ternary weight
is **strictly above the code's d at 25 of those 35** (e.g. d = 4 with minimum ternary weight 6, 8, 10, 12, even 16).
So the classical theorem's mechanism has no ternary analogue here: heavier words are needed,
which is the proof-relevant distinction the commission asked for.

---

## 5. Feasibility limits

**Exact and exhaustive**: every count is complete (V1 checks it against brute force over
all 3^m); every rank is exact over F_p; every MDS verdict is an exhaustive minor check.

**Bounded**: the weight-profile store is capped at 300 000 and windowed to weight ≤ min + 6.
Where the cap binds, the cumulative-rank column is a **lower bound**; the total count and
total rank are unaffected because both are streamed.

**Not delivered, stated explicitly:**

(a) **m ≥ 28 is out of reach** — meet-in-the-middle costs 2·3^⌈m/2⌉ (4.3 × 10⁷ per side at
m = 32). The asymptotic regime the prize lives in (n = 2²⁰) is **not touched by this
instrument and cannot be**.

(b) **Small primes and short codes only.** The transition located here is located *at these
sizes*; nothing is an asymptotic statement.

(c) **Family B uses three random scrambles per cell**, not all p^m. The claim is
existential, which is what the wall's generality turns on — a scramble that preserved
spanning would contradict nothing here.

(d) **No proof is offered.** The monomial argument is stated as a generated prediction and
confirmed empirically; turning it into a theorem is one short step this instrument does not
take.

(e) **What this does NOT touch:** L1 itself. L1 was measured exhaustively at its own cells
and remains exactly as measured there. What falls is its **generality** — the conjecture
that the spanning clause holds for MDS codes at large, or even for the band kernel at
large p.
