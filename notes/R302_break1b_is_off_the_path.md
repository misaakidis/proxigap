# R302 — BREAK 1b is OFF the path to the prize

Brief: `notes/BRIEF_R302_is_break1b_on_the_path.md`, committed at b3f38b9 **before** the round.
Experiment: `experiments/r302_is_break1b_on_the_path.py` (+ `_out.txt`).

## VERDICT: (b) OFF THE PATH. (c) is refuted. (a) is refuted.

**Fifteen open rows leave the prize queue.** They stay on the Λ_max queue.

---

## 1. The separator, run on the brief's central move (duty 1)

Both predicates as written in Lean, not as described:

**Predicate S** — `Rigidity15.orbit_rigid_of_mult_of_norm_lt`:
`hmult : ∀ r ∈ [1,q], (p:ℤ)^(q/2) ∣ sepRes (2^(v+1)) (twistPoly f r)` and
`hsize : ∀ r ∈ [1,q], |sepRes (2^(v+1)) (twistPoly f r)| < (p:ℤ)^(q/2)`.

**Predicate D** — `RigidityBridge.rigidity_of_pairSep`:
`H : ∀ P ∈ band, ¬Blk P → ∃ r ∈ Icc 1 q, ¬(cyclotomic n ℤ ∣ expPoly r P.1 − expPoly r P.2) ∧ ¬((p:ℤ) ∣ pairSep n r P.1 P.2)`.

**The identity that makes the separator decidable.** From the Lean definitions —
`pairSep n r A B := sepRes n (expPoly r A − expPoly r B)` (HistogramStability:384),
`twistPoly f u := f.comp (X^u)` (Rigidity15:127), and
`twistPoly (pteDiff A B) r = expPoly r A − expPoly r B` (Rigidity15:157) — the two routes
constrain **literally the same integer**:

> **sepRes n (twistPoly f r) = pairSep n r A B.**

Checked by construction, not by reading the rewrite chain: **0 difference over 1,875 (pair,row)
instances at n = 16.**

### The result: not the same statement — mutually exclusive

| | demands of X = pairSep n r A B |
|---|---|
| **S** (`hmult`) | p^(q/2) **divides** X, at **every** row |
| **D** (clause b) | p **does not divide** X, at **some** row |

For q ≥ 2, p^(q/2) ∣ X ⟹ p ∣ X. **So wherever S's hypothesis holds, D's fails, and vice versa.
S's hypothesis (universal over rows) outright refutes D's (existential over rows).**

**Separating objects exhibited, both directions** (n = 16, p = 17, q = 4):
- **D yes / S no:** A = [0,1], B = [2,3], |pairSep| = **8**. 17 ∤ 8 ✓ D; 17² ∤ 8 ✗ S.
- **S yes / D no:** A = [0,1], B = [2,9], |pairSep| = **1156 = 4·17²**. 17² ∣ 1156 ✓ S; 17 ∣ 1156 ✗ D.

**Outcome (c) is refuted, and the distinction is sharper than the brief stated it.** The brief
framed it as "size versus divisibility". The true split is that **the two routes demand opposite
divisibility of one integer**, and only one additionally carries a size condition.

## 2. What `hsize` actually requires at the prize (re-derived, R289)

|sepRes| = GM^φ for GM the geometric mean of the φ conjugate absolute values, so
`hsize` ⟺ GM < p^{q/(2φ)}. At the prize (n = 2²⁰, t = 520192, q = 4096, log₂p = 256, φ = 2¹⁹):

> log₂ GM < 256 · 4096/1048576 = **1.000000** — i.e. **GM < 2**, exactly.

That reproduces the corpus's own sentence from `Rigidity15.lean`: *"At the prize `hsize` reads
`GM < 2` against a measured `GM ≈ 2^{9.58}`: **it is not merely unproven, it is false for generic
pairs.**"* Re-derived from the parameters, not cited.

**Available:** GM ≤ 2√t, log₂ GM ≤ **10.4943** — and **that bound is tight**: R301 measured it
attained exactly at 2²⁴, 2⁴⁸, 2⁹⁶, 2¹⁹², with R282e's independent {1,2,3,7} predicting it.

**Shortfall: 9.4943 bits per conjugate = a factor √t = 721.2 in GM = 4,977,770 bits on |sepRes|.**

> **The decisive point, and it is stronger than "the numbers don't work": the archimedean estimate
> is not underpowered, it is exact. No improvement of the archimedean analysis can close this,
> because the true supremum of GM is 2√t and the requirement is 721× smaller. A better estimate is
> not available because the estimate is already the truth.**

Actionable form: the route needs **log₂ p > 2,687 bits** against 256 — short by **10.49×**.

## 3. The error in the brief (duty: say whether you looked — I did)

The brief: *"the size boundary log₂p = (n/4)log₂(4t) sits at 786,432 bits against 256 available,
short by 3,072×."* **Wrong, by two independent errors that partly cancel.**

1. **t = 2 substituted for the prize's t.** (n/4)log₂(4t) is 786,432 at t = 2 and **5,502,058** at
   t = 520192. t = 2 is *my* R301 cell, not the prize's — the same cell-substitution the arc keeps
   producing, carried from the round that last used the formula rather than from R288's prize row.
   Understates by 7.0×.
2. **The q-fold amplification on p was dropped.** `hsize` compares against **p^(q/2)**, not p.
   Dividing by q/2 = 2048 is worth 11 bits. Overstates by 2048×.

**Net: the brief says 786,432 bits needed; the truth is 2,687. It overstates the gap by 293×.**

The verdict is unchanged (2,687 > 256) **and the correction matters anyway**: "the prime would
have to be ~2,687 bits instead of 256" is a comprehensible gap that names what would change the
answer; "short by 3,072×" reads as hopeless and names nothing. **The error ran in favour of the
brief's own conclusion, which is the direction that most needs reporting.**

## 4. Does closing BREAK 1b change anything? No — row 0 already fails at the prize

| | t | q | log₂(4t)^φ | log₂ p^q | fires |
|---|---|---|---|---|---|
| beyond-Johnson | 481,506 | 42,782 | 10,945,662 | 10,952,192 | **yes** |
| **PRIZE** | 520,192 | 4,096 | 11,004,116 | 1,048,576 | **NO, by 9,955,540 bits** |

**Row 0 — the one row that *is* discharged, the only one BREAK 1b does not cover — fails at the
prize by 9,955,540 bits. BREAK 1b is a break in rows 1–15 of a route whose row 0 was never true at
the destination.**

And the route **is** wired to the prize — this is not a missing edge.
`Rigidity15.rigidPair_of_orbit_rigid`: *"Orbit rigidity for the move (M∖M', M'∖M) **is**
`Anchored.RigidPair` at the block scale — so `prize_of_pairSep`'s `harith` is discharged for every
pair whose criterion fires."* **The wire exists and carries nothing, because its `hsize` input is
false there.**

**A discrepancy I chased rather than glossed.** My exact beyond-Johnson margin is **6,530** bits;
PhasePlane's docstring says **3,584**. Both right, different objects: `archBound_row_one_BJ` proves
`1926024^128 < 2^2673`, certifying log₂(4t) ≤ 2673/128 = 20.8828125 against the true 20.8771942,
because a Lean numeral proof needs a dyadic rational over-approximation. **3,584 is the *proved*
margin, 6,530 the *true* one; the certificate spends 2,946 bits on rounding — headroom a future
round can recover with no new mathematics.**

## 5. What the audit still buys (duty 3 — a negative prize verdict is not a retraction)

1. **The 1.57× beyond-Johnson region at row 0 is real and machine-checked.** Untouched by this
   verdict. It is a **Λ_max** statement for smooth-domain RS codes past the Johnson radius — and it
   is exactly where the size route *does* fire, because there q = 42,782 is ten times the prize's
   4,096 while t is comparable. **The size route is a large-q instrument and the prize is a small-q
   cell.** That is the whole routing fact in one line.
2. **BREAK 1b remains the obstruction for *that* result** (rows 1–15 at the beyond-Johnson
   parameters). It leaves the **prize** queue only, and keeps whatever priority the Λ_max lane has.
3. **The mutual exclusivity is itself a routing fact worth keeping:** at most one route can apply
   to any given (pair, prime), so they are **not** redundant coverage of one target and effort on
   one is **not** insurance for the other.

## 6. Registers

- **Duty 4 discharged: I did not repair route S.** It is not repairable by a better estimate —
  §2 — and saying so is the round's point. Route S is dead at the prize for a reason that no
  analysis can move.
- **Route D's clause (b) is OPEN, not known false**, and is the only live route. Its char-0 clause
  (a) is supplied by Crystal (left as a hypothesis for vocabulary reasons per RigidityBridge's
  header — a real but bridgeable gap); clause (b) is what "R15's valuation attack will try to
  discharge". **That is the prize path, and it is size-free.**
- **DEPENDENCE ON R303: NONE.** This verdict rests on Lean hypothesis structure and prize-cell
  arithmetic; no branch of R303's no-mixing verdict changes which route carries a size condition
  or what GM the prize requires. Stated and discharged rather than deferred.
