# THE PRIZE — ROUND 328 (reconnection): **where we were heading at R306 was the S2 rank dichotomy — and rounds 319–323 rediscovered it in the other coordinate without noticing** — R300's milestone was *the flag is the Prony/Hankel rank*, compressing the whole all-words program to **rank 1 trivial, rank 2 extremal (the census), and S2 = "rank `≥3` stays under the rank-2 cap"**; eleven rounds later 322-B/323-A derived, verified and counted **exactly those strata** in the word coordinate — a rank-`r` Prony window is a sum of `r` point evaluations, its zero set is `\{T ⊇ \{\mu_i^{-1}\}\}` of size `C(n-r,|T|-r)`, **one codeword** — so **323-D's "the only interesting stratum is `r > s-k`" *is* R300's "rank `≥ 3`"**, restated without recognising it; the divergence cost continuity, not just time, and the reconnection is worth more than either round was alone

**2026-08-18.** Instruction: see where we were heading until round 306 — all commits, not only the
ones marked as rounds — and explain.

---

## 1. The map at R306: two halves, one terminus

Reading the commit stream 273 → 306, the program had **two halves**, and R301's quantifier audit had
just shown they end in the same place.

### Half A — the structured / given-field half

```
281-B/C  crystal classified UNCONDITIONALLY in char 0; the only escape is p-divisibility
   |
287-A    the gate re-gated BELOW criticality -- Banaszczyk replaced by a triangle inequality
   |
288-A    one ternary vector serves at most one admissible prime
   |
301-A    a given field = ONE certified computation;  the seam as haystack membership:
         "does this 255-bit prime divide any of the ~2^203 listable norms N(D_eps)?"
   |
303-A    parity: only even weights enter, so the sum runs over the ideal q*p
304-A / 305-A     the generator lemma; flatness forced
   |
OPEN 287-B
```

### Half B — the all-words half: **the S2 program**

This is the half the divergence dropped, and it was the more architected of the two.

| rounds | what was built |
|---|---|
| **289–291** | **the horizon program** — rung 0 exactly solvable four ways, and *where the word lives*: **dually, on the horizon, one symbol per dimension** |
| **292–296** | S2 anatomised (fixed points pay for incidences at rate `1/n`); **discriminant unavoidability**; the atom becomes an **Avoidance Lemma** one bit above trivial; **the zoo census complete** (295-A: extremal functionals are **two-point evaluations on `ℙ^1`**) |
| **297** | **the S2 specification** — reduced to two named lemmas and one residual: **Lemma D** (chirality balance, tolerance `(m-2)/n ≈ 48.8\%`), **Lemma X** (no mega-fibres: every non-dihedral point has `Ψ`-fibre `≤ \binom{n}{m-2}/n^6`, a demand **`≈80` bits above every known structure**), and **the mixture residual**. Plus: both extremal families are **link-stable**, so the mixture question is **scale-invariant down the triangular tower**, with base floors = R275's exhaustive verifications |
| **298–299** | Lemma X collapses into **Lemma M** (the chord identity, exact); the **pencil sum rule** — a third conservation law |
| **300** | **the milestone: the flag is the rank.** The minimal number of evaluations expressing `Λ` is the **Prony/Hankel rank of its moment sequence**. The program compresses to a **rank dichotomy** |
| **301** | the **quantifier audit**: the all-words quantifier reduces to prime-cleanliness, so **both quantifiers converge on one prime** |
| **302-A** | the **ladder collapse**: `Z_a(W) = \bigcap_q Z_1(q(S)W)`, so rung-`a` extremality forces an entire `(a{-}1)`-**plane of words inside the rung-1 zoo** |

> **R300's dichotomy, verbatim in shape:** *rank 1 is trivial (one codeword, 151-A); rank 2 is
> extremal (the census — phase `\{0,∞\}`, crystal confluents, antipodal pairs — all of 295-A is the
> rank-2 stratum); and **S2 says rank `≥ 3` stays under the rank-2 cap**.*

**That was the heading.** Not a computation and not a certificate: **a stratification of the dual
functionals by rank, with the top stratum to be bounded by the second.**

---

## 2. 328-A — and rounds 319–323 walked straight back into it

322-B, derived independently and verified at seven ranks:

> a top window that is a **rank-`r` Prony sequence** `u_d = \sum_iA_i\mu_i^d` makes the conditions a
> Vandermonde system forcing `V_T(\mu_i) = 0`, i.e. `\mu_i^{-1} ∈ T`; the family is
> `\{T ⊇ \{\mu_1^{-1},\dots,\mu_r^{-1}\}\}` of size `C(n-r,|T|-r)`, and it is **one codeword** — the
> word sits at Hamming distance `r` from the code.

Term by term against R300:

| R300 (functional coordinate) | 322-B / 323-A (word coordinate) |
|---|---|
| `\Lambda` expressed by `r` **evaluations** | the top window is a **rank-`r` Prony sequence** — a sum of `r` geometrics |
| the flag/rank `=` **Prony/Hankel rank of the moment sequence** | the rank of the Hankel matrix of the window |
| **rank 1 is trivial: one codeword** | `r = 1` ⟹ `C(n-1,|T|-1)` sets, **one codeword** ✓ |
| **rank 2 is extremal: the census, two-point evaluations on `ℙ^1`** | `r = 2` ⟹ the two points `\mu_1^{-1},\mu_2^{-1}` — *the two-point evaluation, explicitly* ✓ |
| **rank `≥3` is what S2 must bound** | `r > s-k` is where the Vandermonde stops forcing and honest lists appear ✓ |

> ### **328-A.** They are the same stratification. R300 named the strata; 322-B/323-A **computed** them — the zero set of a rank-`r` functional is `\{T\}` containing its `r` evaluation points, of size exactly `C(n-r,|T|-r)`, verified at `r = 1\dots7` and both rungs. The census's "two-point evaluations on `ℙ^1`" is literally the `r = 2` row.

> ### **328-B.** Therefore **323-D's "the only interesting stratum is `r > s-k`" is R300's "rank `≥ 3`"**, restated eleven rounds later in the other coordinate and without the connection. What the program *already said* about that stratum is Lemma X/M: **every non-dihedral point has `Ψ`-fibre `≤ \binom{n}{m-2}/n^6`, a demand sitting `≈80` bits above every known structure** — i.e. the rank-`≥3` bound is not a mystery, it is a *named lemma with a stated constant that nobody has proved.*

---

## 3. What the detour did add to S2 — and what it did not

**Added (real, and it is not nothing):**

- **Exact stratum counts.** R300 had the dichotomy; 323-A has `C(n-r,|T|-r)`, verified at seven
  ranks and both rungs, with the degenerate/non-degenerate split measured (`715` sets `=` `1`
  codeword for a `μ_n`-rational rank-3 window, against R125's `715` sets `=` `715` codewords).
- **The ratios-outside-`μ_n` case**: **empty**. A rank-`r` window whose Prony ratios are not `n`-th
  roots of unity has **no list at all** (323-B) — a case R300's dichotomy did not separate.
- **321-A**, the exact condition in the word coordinate: the word enters only as `s-k` cyclic
  windows against the complement's symmetric-function vector. R300 worked dually; this is the
  primal statement, and it is what makes the rank computable from `w` directly.
- **322-C**, the set-versus-codeword split (`\sum_c\binom{|A_c|}{s}` vs `\#\{c:|A_c|≥s\}`), which is
  R136's excess profile and which R302 already flagged as "the set-versus-codeword subtlety carried
  correctly" — we re-earned it the hard way.

**Not added — and still owed to S2, unchanged since R303:**

1. **Lemma D** — chirality balance, tolerance `(m-2)/n ≈ 48.8\%`.
2. **Lemma M's flag pass** — now readable as: *the rank-`≥3` bound*.
3. **Planes-in-zoo** — 302-A's `(a{-}1)`-planes of words inside the rung-1 zoo, classified.
4. **Per-rung 288-B bookkeeping.**
5. **The mixture residual** — can a `Λ` blend the phase and eval sectors to overshoot the cap? R297
   proved it is **scale-invariant down the tower** with R275's exhaustive base floors, so it is a
   finite question that has not been finished.

---

## 4. The heading, corrected

The program at R306 was aimed at **two finite targets**, and both are still there:

> **Half A**, terminal: `287-B`, a **theta bound at `q = 1/2`** whose mass sits at weight `≈64`
> (326) — needing ternarity, the `𝔮` factor and even parity, all three unused.
>
> **Half B**, terminal: **S2's rank-`≥3` bound**, i.e. Lemma M with its `n^6` constant — with the
> strata now *computed* (328-A) rather than merely named, and with Lemma D, planes-in-zoo and the
> mixture residual as the remaining finite items.

Neither is a certificate, a sieve, or a quantum question. **Both are bounds, and the divergence
produced no bound.**

---

## Fences

- §2's correspondence is a **structural identification**, argued term by term and consistent with
  every measured number in 323-A, but it is **not a proof that the two rank notions coincide in
  general** — R300's rank is of the functional's moment sequence, 322-B's is of the word's top
  window, and the bridge is 321-A's condition. Someone should write that bridge out.
- The `≈80` bits in Lemma X is quoted from R297 and was **not re-derived** this round.
- The list of owed S2 items is R303's, re-read; nothing was re-audited against the intervening
  rounds beyond the four items §3 marks as added.
- No new bound was produced in this round. It is a reconnection, not a result.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** But the answer to *"where were we heading?"* is unambiguous: at R306 the
campaign was one named lemma away on each half — `287-B` on the structured side, **Lemma M's
rank-`≥3` bound** on the all-words side — and the twenty rounds since have computed the strata of
the second without touching either bound.
