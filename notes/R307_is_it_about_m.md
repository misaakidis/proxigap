# R307 — IT IS NOT ABOUT m. IT IS ABOUT THE PRIME.

Brief: `notes/BRIEF_R307_is_it_about_m.md`, committed **before** the round at a6c3145
(eighth brief under R298's remedy).
Verification: `experiments/r307_is_it_about_m.py` (16 checks, zero inconsistent) and the
long job `experiments/r307_m8_sweep.py` with transcript `r307_m8_sweep_out.txt`.
Pure stdlib. **Wolfram MCP unauthorized this session**; nothing needed it.
Every carried number re-derived (R289): the 65-prime band, Λ₀, the nulls, N_sp(64,6,7937).

---

## THE VERDICT — outcome (b), and H is dead twice over

> **H is REFUTED.** m = 8 is a pure power of two and is the **most significant cell of
> the entire sweep** (Bonferroni **7.2e−15**). H predicted it clean. H also fails at
> m = 5 — odd factor, readable population, clean.
>
> **The banked ε/d₀ rival is refuted on the same two cells.**
>
> **The m-dependence reading RETIRES.** The same three primes — **7937, 14657, 15809** —
> carry N_sp > 0 at large p at *every* one of m = 6, 7, 8. A property of m does not pick
> out the same three primes three times. **The anomaly is a property of the PRIME.**
>
> **And "absent at m = 4" was never evidence**: at m = 4 the density null predicts
> **Σ_p μ = 0.575 sporadic orbits over the entire band** — the population is empty by
> construction, and R269 fires.

---

## 0. Method, and exhaustiveness PROVED rather than asserted

Meet-in-the-middle on the index set. Z/64 = L ⊔ R with L = {0..31}, R = {32..63}. Every
m-subset S decomposes **uniquely** as T_L ⊔ T_R with |T_L| = k for exactly one k ∈ 0..m,
so summing the cancelling-pair counts over k = 0..m counts every m-subset **exactly once**.
The certificate

    Σ_k C(32,k)·C(32,m−k) = C(64,m)

is recomputed and printed for every m — at m = 8 it reads **4,426,165,368 = C(64,8)**, a
direct check that no k-block was dropped. **m = 8 was swept at the FULL band, all 65
primes, ~10 s each; nothing was capped.** Cost was the round's risk and it came in at
~12 minutes.

## 1. The correction m = 6 did not need

At m = 6, Λ₀ = 0 and every orbit is free, so `N_sp = raw/n` is right. **At m = 4 and m = 8
it is wrong**, and R306 would have been wrong to reuse it:

| m | Λ₀ (crystalline sets) | crystalline orbits |
|---|---|---|
| 2, 3, 5, 7 | 0 | 0 |
| **4** | **16** | **1** |
| 6 | 0 | 0 |
| **8** | **120 = C(16,2)** | **8** |

Derived, not assumed: for n = 2^v the vanishing sums of n-th roots of unity are exactly
unions of antipodal pairs, so p₁ = 0 ⟺ S is a union of m/2 pairs, and then p₂ = 0 applies
the same criterion one level down in Z/32. Orbits are counted by **Burnside** with every
Fix term derived exactly — `Fix(a) = C(n/d, m/d)` for ord(a) = d > 1, a ≠ n/2 (both
syndrome conditions vanish automatically on a nontrivial rotation orbit), and `Fix(n/2)`
computed directly because there ω^{2a} = 1 leaves one live condition. The Burnside sum is
asserted divisible by n at every prime and every m; it is.

`N_sp(64,6,7937) = 3` reproduces under the corrected orbit count, so **R306's anchor
stands.**

## 2. The sweep — all seven m, the complete band, tails only

**CITE THE TAIL, NEVER THE RATIO** (R306, binding here).

| m | Σ_p μ over band | observed | best per-prime tail | **Bonferroni ×65** | verdict |
|---|---|---|---|---|---|
| 2 | 0.002 | 0 | — | 65 | clean, **unreadable** |
| 3 | 0.038 | 0 | — | 65 | clean, **unreadable** |
| 4 | **0.575** | 0 | — | 65 | clean, **unreadable** |
| 5 | 6.90 | 7 | 2.19e−1 | 14.2 | clean, readable |
| 6 | 67.8 | 81 | 1.06e−6 @ **7937** | **6.87e−5** | **SIGNIFICANT** |
| 7 | 561.8 | 545 | 9.19e−8 @ **15809** | **5.97e−6** | **SIGNIFICANT** |
| 8 | 4003 | 4121 | 1.11e−16 @ **7937** | **7.22e−15** | **SIGNIFICANT** |

## 3. R269 absence discipline — the m = 4 zero is not what it looks like

The brief required that a clean m be shown to have a non-empty candidate population.
**At m = 4 it does not**: Σ_p μ = 0.575 over the whole band, so the density null itself
predicts ~zero and the observed zero is exactly what randomness gives.

**But m = 4 is not wholly blind, and the distinction is the point.** At p = 7937,
μ₄ = 1.576e−4, so a *single* sporadic orbit there would give a tail of 1.58e−4 and a
Bonferroni of **1.03e−2 — significant**. Therefore:

- the m = 4 zero **REFUTES an ADDITIVE anomaly** (the m = 6 excess of +3 orbits, or the
  m = 8 excess of +23, transplanted to m = 4, would be blindingly visible);
- it is **entirely CONSISTENT with a MULTIPLICATIVE one** (an excess proportional to μ
  would be **0.0034 orbits** at m = 4 — undetectable).

That is exactly what a clean m = 4 buys and no more, and reading it as "the m-dependence
showing teeth" was reading a power failure as a signal.

## 4. The decisive table — one prime, every m

| m | μ(7937) | N_sp | tail | Bonferroni |
|---|---|---|---|---|
| 2 | 5.00e−7 | 0 | 1.00 | 65 |
| 3 | 1.03e−5 | 0 | 1.00 | 65 |
| 4 | 1.58e−4 | 0 | 1.00 | 65 |
| 5 | 1.89e−3 | 0 | 1.00 | 65 |
| **6** | 1.86e−2 | **3** | 1.06e−6 | **6.87e−5** |
| 7 | 1.54e−1 | 2 | 1.07e−2 | 6.97e−1 |
| **8** | 1.098 | **24** | 1.11e−16 | **7.22e−15** |

**The effect is not confined to one m** — and the m where it is strongest, m = 8, is the
pure power of two H predicted clean.

**MY OWN OVERREACH, RECORDED NOT EDITED OUT** (R299g, third time this session). I drafted
*"7937 is anomalous at every readable m except 5"*. **False**: at m = 7 its Bonferroni is
**0.70** — elevated (N_sp = 2 against μ = 0.154) but **not significant**. My own check
caught it.

### The recurrence, which is the stronger evidence

| m | top large-p primes by N_sp |
|---|---|
| 6 | **7937** (3), 15809 (1), 14657 (1) |
| 7 | **15809** (4), 14657 (2), 7937 (2) |
| 8 | **7937** (24), 14657 (5), 4993 (5) |

**Primes with N_sp > 0 at large p in ALL of m = 6, 7, 8: exactly {7937, 14657, 15809}.**
Those are the same three primes R306 identified at m = 6 alone. **A property of m does not
select the same three primes three times.**

## 5. H, and the costume check the brief demanded

| m | odd part | H predicts | 4 \| m | ε/d₀ rival predicts | **MEASURED** |
|---|---|---|---|---|---|
| 2 | 1 | clean | no | anomalous | clean (unreadable) |
| 3 | 3 | anomalous | no | anomalous | clean (unreadable) |
| 4 | 1 | clean | yes | clean | clean (unreadable) |
| 5 | 5 | anomalous | no | anomalous | **clean** |
| 6 | 3 | anomalous | no | anomalous | **SIGNIFICANT** |
| 7 | 7 | anomalous | no | anomalous | **SIGNIFICANT** |
| 8 | 1 | **clean** | yes | **clean** | **SIGNIFICANT** |

**THE COSTUME CHECK FIRES.** On {4,6,8} "odd part is 1" and "4 divides m" are the *same
predicate*, so on the brief's own three cells H is **indistinguishable** from the banked
ε/d₀ fact — exactly the merge the brief flagged. They separate at **m = 2** (H: clean;
rival: anomalous) and **m = 12** (rival: clean; H: anomalous). **m = 2 is cheap and was
swept** — it is clean, but unreadable (Σμ = 0.0018), so it does not adjudicate either.
m = 12 is not affordable.

**Both hypotheses are refuted anyway, on the readable cells**: m = 8 is significant
(both predicted clean) and m = 5 is clean (both predicted anomalous).

## 6. Over-merging and degrees of freedom, stated honestly

Seven values of m swept; **only four have a readable population** (5, 6, 7, 8); three are
significant (6, 7, 8). The brief's own warning — that {4,6,8} gives H *one* discriminating
data point — was right and is now moot, because H fails on cells that discriminate nothing
about odd parts and everything about power. **The significant m are exactly the m with the
largest expected counts.** That is the shape of a detection-power gradient, not an
arithmetic one.

---

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298)

Seven checkable citations. **Zero load-bearing errors** — second brief running with none.

**Correct (seven).** R306's quoted self-assessment, verbatim; N_sp(64,6,7937) = 3;
the 65-prime band; Bonferroni 6.87e−5 and the 47,306 figure; the retirement of the 161×
with both replacement primes (15809 at 213×, 14657 at 183×); the v₂(p−1) settlement (not
re-run, per instruction); THE_RESIDUE §6's ε/d₀ clause quoted accurately, and the
instruction to check it as a costume — which was the right instruction and it fired.

**One correction to a shared assumption, not a citation error.** Both R306 and this
brief carried `N_sp = raw/n` implicitly. That is **only valid where Λ₀ = 0 and all orbits
are free** — true at m = 6, false at m = 4 and m = 8. Had the m = 8 sweep used it, N_sp
would have been reported as 25.375 (a non-integer) instead of 24. Caught by the Burnside
divisibility assertion.

**NO RULE IS MINTED.** R269, R289, R294, R297, R298 all did the work they exist to do.

---

## WHAT IS NOT SETTLED

The anomaly is a property of specific primes — **7937 above all, with 14657 and 15809
behind it** — and **no prime class explains it** (R306 refuted v₂(p−1); nothing here
replaces it). The span is still **one n**. The natural next objects are the *sets*, not
the primes: R306 printed three sporadic 6-set representatives at 7937 and nobody has
looked at them, and m = 8 now supplies 24 orbits at the same prime — the largest explicit
sporadic population the corpus owns at any cell. **That is where I would look next, and it
is a measurement, not a route.**

---

## LEDGER / GATES / BIT-GAIN

**Counting law.** Retiring a reading and refuting two hypotheses supplies no constraint,
no bound and no computation on harith. The prime anomaly is prime-SELECTING at one n,
which is R288's zero-bit category. **BIT-GAIN 0.0000. NO ROUTE MINTED.**

**Rendering-map law.** No rendering map invoked — every object is an integer, a subset of
Z/n, or an element of F_p.

**Gate counts derived fresh** from `corpus/ledger.json`: counting law **401** applications
/ **0** passes; rendering map **50** invocations / **0** maps. Ledger **801 → 803**
(+2 claims, 3 typed edges), lint **0 problem(s) / 803 claims**.

**Views**: `git diff --stat corpus/views/` checked against HEAD before commit; typed-link
counts rise, not fall — the R298-era corruption has not recurred. Regenerations left out
of the commit as in R303/R306; the ledger was queried directly for typed-link structure.
