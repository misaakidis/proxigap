# Orchestrator probe: six non-trivial harith instances, and one that finiteness does not explain

*My own computation, not a commissioned round. Recorded because it produces a concrete
object the program has repeatedly said it wanted and has never been able to point at.*

Scripts: `experiments/orch_zero_fibre_sweep.py` (direct) and
`experiments/orch_zero_fibre_mitm.py` (independent meet-in-the-middle). Exhaustive, no
sampling.

## 0. Where this came from

R309 established that condensation **has** been observed — `CONDENSATION.CONFIRMED` rows at
R85/R112/R149 — but also that at (16,4,q=1) **8,658 of 8,783 non-trivial instances sit above
`P_max`**, i.e. are explained by finiteness, with only 125 below it. The distinction that
matters for harith is therefore not "has `N = 0` with `E[N] > 1` been seen" but **"has it been
seen where the cutoff does not already force it"**.

This probe answers that at a cell small enough to enumerate completely.

## 1. The measurement

Cell: `n = 32`, `m = 6`, `w = 2`, population `C(32,6) = 906,192`. For every admissible prime
(`p ≡ 1 mod 32`) up to 3617, count `G(0) = #{S : p₁(S) ≡ p₂(S) ≡ 0 mod p}` exhaustively.

| p | E[N] = pop/p² | G(0) | G(0)/E |
|---|---|---|---|
| 97 | 96.311 | **160** | 1.661 |
| 193 | 24.328 | **64** | 2.631 |
| **257** | **13.720** | **0** | **0.000** |
| 353 | 7.272 | **32** | 4.400 |
| 449 | 4.495 | **32** | 7.119 |
| 577 | 2.722 | 0 | 0 |
| 641 | 2.205 | 0 | 0 |
| 673 | 2.001 | 0 | 0 |
| 769 | 1.532 | 0 | 0 |
| 929 | 1.050 | 0 | 0 |
| 1153 … 3617 | < 1 | 0 | 0 |

Every nonzero count is divisible by `n = 32` — they are full `μ_n` orbits: **5, 2, 1, 1**.

**Independent verification.** A meet-in-the-middle route splitting 6 = 3+3, sharing no code
path with the direct enumeration, returns 1600 / 640 / **0** / 320 / 320 / **0** at
97/193/257/353/449/577 — exactly 10× the direct counts, which is `C(6,3)/2 = 10`, the number
of unordered splits per set. **The zero at 257 is confirmed twice.**

## 2. The result

**Six non-trivial instances — `N = 0` with `E[N] > 1`: p = 257, 577, 641, 673, 769, 929.**

But they are not alike, and the split is the point:

- **Five (577, 641, 673, 769, 929) sit above the largest hot prime, 449.** Those are
  *finiteness*: nothing in the ledger is big enough to be divisible by them. Exactly R309's
  8,658.
- **257 sits BELOW 449, between two hot primes (193 and 353), and is cold anyway**, at a
  suppression of **13.72×**.

> **`p = 257` at (32,6,w=2) is a minimal non-trivial harith instance that finiteness does not
> explain.** The cutoff cannot reach it — larger primes than 257 are hot — so whatever kills
> its fibre is arithmetic, not size.

This is the object R309's successor question asks for, exhibited concretely and small enough
to hold: 906,192 configurations, 16 primes above p, one exhaustive enumeration.

## 3. What does NOT explain it

- **`v₂(p−1)` does not separate.** Hot: 97 (v₂=5), 193 (6), 353 (5), 449 (6). Cold with E>1:
  257 (8), 577 (6), 641 (7), 673 (5), 769 (8), 929 (5). Both 5 and 6 appear on both sides.
  Consistent with the corpus's banked refutation of the v₂ account.
- **The cofactor `c = (p−1)/32` does not separate either.** Hot `c ∈ {3, 6, 11, 14}`, cold
  `c ∈ {8, 18, 20, 21, 24, 29}` — and 257's `c = 8` sits *between* two hot values. Consistent
  with `THE.COFACTOR.ENTERS.AS.A.SIZE.NOT.A.SHAPE`.
- **Size does not separate it**, by construction: 353 and 449 are larger and hot.

## 4. A negative I set out to prove and did not

I tested whether `max_z G(z)` is attained at `z = 0` — which, if true, would collapse the
max-versus-total problem to a single structured fibre and sidestep §5's "reaches a max only
via a sum" defect. **It is false.** Over eight cells the max sits at zero in 3 and elsewhere
in 5:

| cell | G(0) | max | #argmax |
|---|---|---|---|
| (16,4,97,w2) | 4 | 4 | **1** |
| (32,6,97,w2) | 160 | 160 | **1** |
| (32,4,193,w2) | 8 | 8 | **1** |
| (16,6,97,w2) | 0 | 5 | 48 |
| (16,8,97,w2) | 6 | 8 | 16 |
| (16,5,97,w2) | 0 | 4 | 32 |
| (16,6,193,w2) | 0 | 3 | 88 |
| (16,6,97,w3) | 0 | 3 | 24 |

**When the max is at zero it is unique (3/3); otherwise the argmax is large and diffuse.**
The separating quantity looks like the occupancy `A = pop/p^w`: at (32,6,97) `A = 96.3` and the
max is at zero; at (16,8,97) `A = 1.37` and it is not. That is the banked
`Λ_max ≈ max(A, Λ₀)` law seen from a new angle, and it means **the reduction I hoped for holds
only in the regime where the annealed term already dominates** — the same "non-vacuous exactly
where unnecessary" shape as R300 and R305. Recorded as a kill, not a lead.

Verified char-0 side-fact along the way: `G(0)` matches `C(#μ₄-cosets, m/4)` exactly wherever
`4 | m` at n=16 — 4 at (16,4), 6 at (16,8) — and is 0 when `4 ∤ m`.

## 5. Standing, and what I did not do

**BIT-GAIN 0.0000.** This is a toy cell; it owns nothing against R288's 60,906 bits and makes
no claim about the prize. **Span: one cell, one w.**

**I did not compute the norm ledger for this cell**, so "449 is the cutoff" is *observed over
the swept range to 3617*, not proved, and the claim that 257 is below the cutoff rests on 449
being hot — which is measured, twice. Computing the ledger and checking that 257 divides none
of it is the obvious next step and would upgrade §2 from an observation to a mechanism.

The n=16 weight-3 ledger was computed exactly (Wolfram, `Resultant` against `Φ₁₆`): norms
`{1, 17, 49, 81, 257, 289, 625}`, giving admissible primes `{17, 257}`. **97 is not among
them**, which refutes my first guess that a weight-3 relation at `n/2` governs the (32,6)
zero fibre. The governing family is something else and is unidentified.
