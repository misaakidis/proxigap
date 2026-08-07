# R301 — Re-pricing the (128,2) q=1 cell

Brief: `notes/BRIEF_R301_reprice_128_2.md`, committed at 19c5ec6 **before** this round (R298's remedy).
Experiments: `experiments/r301_reprice_128_2.py`, `experiments/r301_verify_128_2.py`,
`experiments/r301_frontier_extension.py` (+ `_out.txt` for each).

---

## 0. The one-line answer

**The brief's premise is false, and the round it was trying to prevent is the round that
should have been run.** R281's ~96 bits is not a search space; it is the bit length of an
archimedean height bound on a single integer. So lattice reduction buys nothing and the type
verdict is UNCHANGED, exactly as the brief's own escape hatch predicted. But the *cost sentence
attached to the same cell* had never been re-derived either — and when it is, **(128,2) q=1
costs 35 seconds, not "outside the budget" — mispriced by ~4000×. It has now been enumerated.**

**P_max(128,2) q=1 = 437 660 453 045 302 721 537 = 2^68.5684, exact.**
**Goldilocks (2^64 − 2^32 + 1) is BELOW it. R292's "Goldilocks: zero cells below, 25 of 25
above" no longer holds at the cell R292 itself named as the one that would decide it.**

---

## 1. What R281's exponent actually counts (re-derived, not carried — R289)

R281(d), verbatim from the ledger:

> "THE BOUND HALF IS A THEOREM, derived in two lines from R89's banked Parseval identity
> mean_{m odd}|c^(m)|^2 = 4t − ||c_fold||^2 <= 4t via AM-GM — N^2 = prod|c^(m)|^2 <= (mean)^phi
> <= (4t)^phi, hence EVERY q=1 LEDGER VALUE WITH x_1 != 0 OBEYS N <= (4t)^{phi/2}."

Re-derived here from the definitions rather than inherited:

- N = |N_{Q(ζ_n)/Q}(s₁)| = ∏_{m odd mod 2n} |c^(m)|, a product over φ = φ(n) archimedean places,
  so N² = ∏_m |c^(m)|² over φ factors.
- AM-GM on the φ nonnegative reals |c^(m)|²: ∏ |c^(m)|² ≤ (mean)^φ.
- Parseval (R89): mean_{m odd}|c^(m)|² = 4t − ||c_fold||² ≤ 4t.
- Hence N ≤ (4t)^{φ/2}, and for n = 2^v, φ/2 = n/4, so **log₂ N ≤ (n/4)·log₂(4t)**.

At (n,t) = (128,2): (n/4)·log₂(4t) = 32 · 3 = **96**, and (4t)^{φ/2} = 8³² = **2⁹⁶ exactly**.

The consuming row states its own type unambiguously. `experiments/pmax_crossing.py`, verbatim:

> `P_max(n, t, q=1)  <=  (4t)^{n/4}          [THEOREM, R281]`
> "so log2 P_max <= (n/4) * log2(4t) **WITHOUT ENUMERATING ANYTHING**."

**The bounded object on the left is P_max — a prime.** The 96 bits is the bit length of an
upper bound on the magnitude of an integer (the algebraic norm of the witness, hence any prime
dividing it). It counts nothing.

---

## 2. The type verdict: NOT a point count

Three independent discriminators, all in section 2 of the experiment.

**(A) The defining row.** The inequality is obtained *without enumerating anything*. A
search-space cardinality is the one thing an unenumerated bound cannot be.

**(B) Every cardinality at the cell is a different, smaller number.** Ordered pairs of disjoint
2-subsets of Z/128 = C(128,2)·C(126,2) = 64 008 000 = **2^25.93**. Modulo translation and sign,
2^19.93. The ambient coefficient lattice Z^64 is infinite; the legal configurations in it number
2^25.93. 96 and 25.93 differ by **70.07 bits**: were 96 the search space, the enumeration would
be 2^70 times larger than the object it enumerates over.

**(C) The units test, which is decisive.** Vary t at fixed n = 128 and the two columns are not
the same function and do not even move together — the bound rises like (n/4)log₂(4t),
*logarithmic* in t, while the pair count rises nearly *linearly* in t before turning over. The
bound overshoots the count at t = 1, 2 and is overtaken by it from t = 4 on. **A quantity that
crosses a cardinality is not that cardinality.**

Per the brief's own instruction: **reduction buys nothing. UNCHANGED on the reduction question.**

---

## 3. The error in the brief, and it is R299's error again

The brief writes: *"96 bits of naive search over a set of short lattice vectors is not 96 bits
of work — it is SVP/enumeration."* Checked on five coordinates, because R299 caught the previous
brief merging two objects that shared a numeral across different cells:

| coordinate | R299's index-p lattice Λ | R281's budget |
|---|---|---|
| what is bounded | ‖v‖, a **vector norm** in Z^φ | \|N(s₁)\|, an **algebraic norm** — a product of φ archimedean absolute values, a scalar |
| characteristic | mod p (covolume p, index p) | characteristic **zero** |
| role of p | p **defines** the lattice | p is the **output** — the thing bounded |
| extremal direction | **minimise** (λ₁, SVP) | **maximise** (P_max is the largest prime factor of the largest value) |
| cell of record | (32,8) — R299 §b,§d | (128,2) — R292 §d |

**Disjoint on all five rows.** The conflation is the same *shape* as the one R299 caught: a
lattice statement banked at one cell carried onto a magnitude statement at another, because both
sentences contain the word "norm". ‖v‖ and |N(v)| are not the same norm.

And the *direction* kills it even if the object were granted: LLL/BKZ find **short** vectors;
P_max asks for the **largest** prime factor of the **largest**-height value in a finite list.
Lattice reduction answers the opposite extremal question, in a different norm, in a different
characteristic.

**Dependence on R300, stated as a dependence and then discharged against its actual answer.**
Whether Λ is an ideal lattice changes which SVP algorithm applies, so both branches were written
out before R300 landed: *if ideal*, the usual quasi-structural speedups apply and are irrelevant
here; *if not*, generic BKZ applies and is irrelevant for the same reason — **the target is not
an SVP instance in either branch.** R300 committed into this tree mid-round (64f978c) with the
answer **it IS an ideal lattice, exactly — a prime ideal of norm p — and "the ideal structure is
AMBIENT so it cannot see the sporadics."** The pre-written branch is the one that fired, and it
changes nothing here. Recorded this way rather than rewritten, because the branch was fixed
before the answer was known.

**One thing the brief got right that I want on the record:** R292 did *not* make this error.
R292's cost sentence says "a CRT lift to ~2^96", using 2^96 correctly as a *word size* — the
magnitude of the integers being CRT-reconstructed. The brief made the error when reading R292.

---

## 4. The cost sentence had not been re-derived either (R289 applies to it too)

R292 parked the cell with: *"(128,2) q=1 (64,000,000 folded rows at 64 coordinates ~ 4 GB in the
array form this machinery uses, and a CRT lift to ~2^96 — outside the ~15-minute budget)"*.

That parenthesis is honest about itself — **"in the array form this machinery uses"** — but it
has been carried as a property of the *cell* for nine rounds. R289's rule binds it: a quantity
used as a baseline must be re-derived at every inheritance. So it was, by measurement.

**Two things the estimate priced that the cell does not require:**

1. **The 4 GB is an array-form artifact.** An exact **negacyclic halving recursion** —
   for f = f₀(x²) + x f₁(x²), f(x)f(−x) = f₀(x²)² − x² f₁(x²)², so with g(y) = f₀(y)² − y f₁(y)²
   one has |N_m(f)| = |N_{m/2}(g)| — descends φ = 64 → 32 → … → 1 in six levels holding **one
   vector of ≤ 64 exact integers at a time**. Peak working set under a kilobyte per norm; the
   pair array is never materialised. **The cell needs O(1) memory.**
2. **The translation + sign quotient was not taken.** Norms are invariant under multiplication by
   the unit ζ^k and under swapping A/B, so it suffices to sweep 2t-subsets containing 0 with
   sign-classed splits: C(127,3)·3 = **1 000 125** evaluations instead of 64 008 000 — a
   **6.00-bit** reduction, and it grows as log₂(2n). **Verified lossless by brute force** at
   n = 32 (V2): raw sweep of all 215 760 ordered pairs and quotient sweep of 13 485 give the
   *identical* set of 90 norms.

**Measured throughput: 21 969 norms/s at φ = 64. Projected 46 s. Actual enumeration: 36 s.**

---

## 5. The enumeration, and its verification

```
(128,2) q=1   1,000,125 evaluations, 36 s
              distinct nonzero norms V = 1,521
              max |N| = 2^96.0000 — R281's bound ATTAINED EXACTLY
              P_max = 437,660,453,045,302,721,537 = 2^68.5684   [EXACT]
              unfactored composite residues: 0
```

Five verifications, in `r301_verify_128_2.py`, none sharing code with the producing route:

- **V1 — the engine against an independent routine.** Exact halving recursion vs. the product
  over the φ complex conjugates, log scale. Worst disagreement over eight configurations
  spanning 2^1 to 2^96: **5.5 × 10⁻¹³ bits**.
- **V2 — the symmetry quotient by brute force** at n = 32: raw and quotient sweeps give the same
  norm set, exactly (above).
- **V3 — the P_max witness exhibited.** 437 660 453 045 302 721 537 is prime, ≡ 1 mod 128
  (admissible), and divides the norm of the explicit configuration
  **s = ζ⁰ + ζ¹ − ζ³¹ − ζ⁶⁴**, whose |N(s)| = 1 750 641 812 181 210 886 148 = 2² · P_max.
- **V4 — R281's bound is attained, and a second row predicted it.** R282e independently
  characterised the attainment set as the *absolute* t-set {1, 2, 3, 7} for n ≥ 16, derived from
  perfect negacyclic autocorrelation with no knowledge of n = 128. **t = 2 is in that set, so
  R282e predicts attainment at (128,2). It attains, exactly.** Two independently derived rows
  agree on a value neither had computed. R282e's structure test for t = 2 ("attains iff support
  spacing exactly φ/2") also holds: both attaining configurations, ((0,32),(64,96)) and
  ((0,96),(32,64)), have both pair-spacings multiples of 32.
- **V5 — the crossing marks as exact integer comparisons** (below).

**Two banked values reproduced from scratch by this engine before it was trusted:**
P_max(16,4) q=1 = **15 761** (R292's rebuilt gate value) with V = **283** (R284's banked
distinct-value count), and P_max(64,2) q=1 = 2^**36.1508** (R292's banked largest entry, 36.15).

---

## 6. The frontier: does it move, and by how much

### Axis 2 — field degree. IT MOVES.

Measured throughput at every rung (`r301_frontier_extension.py` §A), with the cells actually run:

| cell | φ | evaluations | log₂ | norms/s | projected | status |
|---|---|---|---|---|---|---|
| (32,2) q=1 | 16 | 13 485 | 13.72 | 87 321 | 0 s | run |
| (64,2) q=1 | 32 | 119 133 | 16.86 | 47 371 | 3 s | run — **reproduces banked 36.15** |
| (128,2) q=1 | 64 | 1 000 125 | 19.93 | 21 969 | 46 s | **run — NEW (35 s actual)** |
| (256,2) q=1 | 128 | 8 193 405 | 22.97 | 15 079 | 543 s | **run — NEW (550 s actual)** |
| (512,2) q=1 | 256 | 66 325 245 | 25.98 | 10 214 | 1.80 h | priced, not run |
| (1024,2) q=1 | 512 | 533 730 813 | 28.99 | 5 310 | 1.2 d | priced, not run |

**The frontier on the field-degree axis moves 2 cells outright (φ: 32 → 64 → 128, i.e. n = 64 →
128 → 256, both now enumerated), with 2 further cells priced inside an ordinary compute budget
(φ = 256 at 1.8 h; φ = 512 at 1.2 d) and not run here.** The honest claim is **+2 enumerated,
+4 priced-reachable**. Nothing above φ = 512 is claimed: at (2048,2) the projected cost passes
two weeks on this implementation, and an extrapolation is not a bound (R287).

### The measured table

| cell | log₂ P_max | grade | V | R281 bound | slack | R281 attained? |
|---|---|---|---|---|---|---|
| (32,2) q=1 | 17.5729 | EXACT | 90 | 24 | 6.43 | yes, exactly |
| (64,2) q=1 | **36.1508** | EXACT | 369 | 48 | 11.85 | yes, exactly |
| (128,2) q=1 | **68.5684** | EXACT | 1 521 | 96 | 27.43 | yes, exactly |
| (256,2) q=1 | **147.6034** | LOWER BOUND | 6 210 | 192 | 44.40 | yes, exactly |

| cell | BabyBear | Mersenne31 | Goldilocks | BN254-Fr | Stark252 |
|---|---|---|---|---|---|
| (32,2) q=1 | ABOVE | n/a | ABOVE | ABOVE | ABOVE |
| (64,2) q=1 | BELOW | n/a | ABOVE | ABOVE | ABOVE |
| (128,2) q=1 | BELOW | n/a | **BELOW** | ABOVE | ABOVE |
| (256,2) q=1 | BELOW | n/a | **BELOW** | ABOVE | ABOVE |

(64,2)'s BabyBear BELOW reproduces R292's "BabyBear is BELOW at EXACTLY ONE CELL and THAT CELL IS
THE LARGEST IN THE TABLE" — the same cell, from an independent engine.

**A LOWER BOUND ON P_max IS SUFFICIENT FOR A "BELOW" VERDICT, and that is why the capped grade
does not weaken the headline.** BELOW fires when p ≤ P_max, so a *lower* bound on P_max can only
turn cells BELOW, never ABOVE. The Goldilocks crossing therefore stands on the capped grade
alone, and the ABOVE marks for BN254-Fr and Stark252 are the ones that would move if the cap
were lifted — stated in that asymmetric direction on purpose, because it is the direction that
runs against the round's own headline.

**And the two axes separate cleanly at (256,2), which relocates the frontier's real second
barrier.** The *enumeration* completed in 550 s and is exact: V = 6 210, max |N| = 2^192.0000,
**R281's bound attained exactly a fourth time**. The *factorisation* is where the cost now lives:
382 s with **428 of 6 210 values resisting** a declared cap. The first pass, at a 27× larger cap,
**did not finish inside the round at all** and was killed; the re-run declares its cap and counts
every resisting value, so the cell is graded LOWER BOUND and never reported as exact. Both passes
agree exactly on V and on the attained bound. **Past φ = 64 the binding cost is neither the sweep
nor the field degree — it is integer factorisation of the ledger values, a THIRD cost axis that
neither R292 nor this brief had on the map.** Registered in §8, not claimed as a result.

**The extrapolation is refused, in R292(d)'s own manner and for its own reason.** P_max sits at
0.73, 0.75, 0.71, 0.77 of R281's bound across the four rungs, and continuing that would put
(512,2) near 2^288 — **above both BN254-Fr (2^253.6) and Stark252 (2^251)**. That figure is
offered here **only labelled as what it is: an extrapolation, and an extrapolation is not a bound
(R287)**. It is named rather than suppressed precisely because it would flip two more headline
marks, which is exactly the situation R287's rule exists for. **(512,2) q=1 is priced at 1.73 h of
enumeration and is a DECIDABLE question, not a question for a fit.** That is the round's
first-priority next measurement.

### Axis 1 — pair count. IT DOES NOT MOVE, and the work saved is not frontier movement.

Nothing here sweeps more configurations per unit work as a function of the pair count itself;
lattice reduction does not apply (§3). The translation+sign quotient is a **constant-factor**
saving of exactly log₂(2n) bits — 6 bits at n = 128, 9 bits at n = 1024 — which helps every cell
identically and is a lossless re-indexing of the same sweep, not an extension of what can be
swept. **MOVEMENT ON THE PAIR-COUNT AXIS: 0 CELLS.** The frontier's two axes were correctly
identified by R292; only the *degree* axis was mispriced.

### The STARK-relevant cells that enter the unconditional regime

From the table above (exact integer comparisons; admissibility is p ≡ 1 mod n). The decisive
entry:

**Goldilocks (2^64 − 2^32 + 1, v₂(p−1) = 32, admissible at every cell here) is BELOW
P_max(128,2) q=1 = 2^68.5684.** R292's per-prime binding constraint for Goldilocks was
**"COMPUTABILITY BINDS — every enumerable cell is already ABOVE, so the limit is what can be
enumerated, not the prime."** The enumeration has now been done, and it reads the other way:
**for Goldilocks, at n ≥ 128, THE PRIME BINDS.**

This is the applied payoff running in the direction the program did not expect. "For cells where
the ledger is computable, the gap is a theorem" — the set of computable cells just grew, and at
the two new cells the theorem **does not cover Goldilocks**. BN254-Fr (2^253.6) and Stark252
(2^251) remain ABOVE at every cell computed here. Mersenne31 remains n/a for R292(b)'s structural
reason: v₂(p−1) = 1, so the census does not exist.

**The scope fence travels verbatim** (`pmax_crossing.py`): *"a cell marked BELOW is NOT a
vulnerability and is not worded as one: BELOW means only that THE CUTOFF DOES NOT EXCLUDE a
collision at that (cell, prime), and whether one exists is a further exact check this file does
not perform."* Nothing here is a claim about any deployed system.

---

## 7. What this round is actually an instance of

Not a reduction and not a speedup. **A parked infeasibility verdict was carrying two numbers, and
the round was commissioned to re-derive the wrong one.** The brief's instinct — "a parked
infeasibility verdict computed under the wrong cost model is worth re-pricing before anything
else gets built" — was **correct**, and its proposed mechanism was **wrong**, and the correct
instinct survived the wrong mechanism because the round was instructed to check the type first.

The generalisable observation, offered without minting a rule (R299 declined a fifth instance of
an existing rule; this is a *sixth* instance of R289's, not a new kind):

> **R289's rule was applied to the target quantity and not to the cost sentence in the same
> parenthesis.** Both are numbers that crossed a round boundary. Six rounds re-derived R281's
> bound; none re-derived R292's "4 GB / outside the budget", because a *cost* does not look like
> a *claim*. It parked a cell for nine rounds at 4 000× its true price.

I did look at citations: nine checkable citations in the brief and its inherited chain
(R281(d), R282e, R289f, R292(a),(a2),(c2),(d), R299(a), `pmax_crossing.py`'s theorem column).
Eight located verbatim and correct. **One load-bearing error, the brief's own §"Why this round
exists"/§"The honest possibility": the identification of R281's 96 bits with a search over
lattice points.** Root cause: a numeral shared between a height bound and a word size.

**My own error, recorded rather than edited out:** I initially wrote the (128,2) sweep to
enumerate 4-subsets containing 0 and asserted the translation+sign quotient was lossless from the
invariance argument alone. The invariance argument is correct but does not by itself establish
that *every orbit is hit* (orbits with nontrivial stabiliser are the risk). V2 was added to check
it by brute force at n = 32 before the headline was trusted. It passed; had it not, the P_max
would have been a lower bound and the Goldilocks verdict unsupported.

---

## 8. Registers

- **NEW, and it is the round's most useful register: THE FRONTIER HAS A THIRD AXIS.** Past
  φ = 64 the binding cost is integer factorisation of the ledger values, not the sweep and not
  the field degree. R292 named two axes (pair count, field degree) and both were correct; neither
  is what stops (256,2). 428 of 6 210 values resisted a declared rho budget. **The remedy is
  named and is standard: ECM / quadratic sieve on the resisting cofactors, which is a solved
  engineering problem at 2^192 and becomes the real question at 2^384.** No claim is made about
  where that axis ends.
- **FIRST-PRIORITY MEASUREMENT: (512,2) q=1**, priced at 1.73 h enumeration. It is the cell where
  the extrapolated P_max would cross **BN254-Fr and Stark252**, and it is decidable rather than
  fittable. Its factorisation is the hard half (values to 2^384) and needs the ECM step above.
- **OPEN:** (128,3), (256,3) and beyond at t ≥ 3 are unpriced by this file; the degree-axis
  measurement is t = 2 only, and R281's bound at t = 3 is (n/4)log₂12, a different column.
- **OPEN:** q ≥ 2 at n ≥ 128. No banked budget exists at q ≥ 2 (R281's fence), and the HNF
  machinery is a different cost curve entirely.
- **CLOSED:** "does lattice reduction re-price (128,2)?" — **no, by type.** Terminal.
- **CLOSED:** "(128,2) q=1 is outside the computable frontier" — **false; enumerated in 35 s.**
- **AMENDED:** R292(a2)'s per-prime binding constraint for **Goldilocks**, "COMPUTABILITY BINDS
  — every enumerable cell is already ABOVE, so the limit is what can be enumerated, not the
  prime." At n ≥ 128, **THE PRIME BINDS.** R292's reasoning was correct on its evidence; its
  evidence stopped at φ = 32 because of a cost estimate that was never re-derived.
- **THE VIEW CORRUPTION IS STILL LIVE AND WAS CAUGHT BEFORE COMMIT, third round running.** The
  MCP's stale `build` module rewrote `corpus/views/ATLAS.md` with **68 typed-link cells against
  HEAD's 386 — 318 dropped**, blanking the `link` column to `—` across the file.
  **`corpus/views/` is reverted and is not in this commit. Ledger only.**
- **UNCHANGED:** R292(b) on Mersenne31 (v₂(p−1) = 1, the census does not exist), and the ABOVE
  marks for BN254-Fr and Stark252 at every cell computed here.
