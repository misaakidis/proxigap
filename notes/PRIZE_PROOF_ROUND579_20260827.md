# PRIZE ROUND 579 — FROM THE HORIZON, BY THE FOLD: the horizon configuration IS a binary word; the fold erases it exactly (`F(t)F(−t) = 1 − t^{2h}` for all `2^h` words); the lost bit is the GLOBAL ANTIPODAL FLIP, carried by the odd part alone — so unique decoding is an odd-sector statement. Plus: a middle-step conjecture RAISED AND REFUTED, with the exact classification that replaces it

**2026-08-27. Horizon route, R573–R578 continued; requested frame: stay 2-adic, work on the
ultrametric tree, avoid combinatorics, and see how the fold proves unique decoding.** The round
does that, and along the way raises and kills one conjecture of its own. The result worth keeping
is §5: the accounting of exactly what the fold decodes and what it cannot, proved rather than
measured. Verification: `experiments/r579_unique_decoding.py`, `r579_middle_step_refuted.py`,
`r579_classification.py`, `r579_horizon_fold.py`.

---

## 1. The tree dictionary `[P; exact translations]`

`ℤ/2^k` is the leaf set of a complete binary tree (branch on bit 0, then bit 1, …); closeness is
2-adic valuation, so leaves agreeing in the low bits split late.

> ### **antipodal = siblings** (`x − y = 2^{k−1}` ⟺ agree in every bit but the last branching), so **pair-free = the configuration contains no two siblings**; **folding = deleting the bottom level**, and pair-freeness is exactly the statement that folding is injective on the configuration; **the top bit — the one distinguishing siblings — is the sign bit**, which is why sign data appears at depth `h` and not before: it is the last branching.

## 2. Rigidity as unique decoding `[P]`

> ### `e_j(U) = 0` ⟹ every `j`-subset sum of the **folded** configuration repeats — each value hit an even number of times.

(R573 §3(i)'s square-doubling, restated: vanishing pairs the subset products antipodally, and
squaring collapses each pair.) This is unique decodability, exactly: the subset-sum map of `πU`
must fail to be injective everywhere at once.

## 3. A middle step, raised and REFUTED in-round `[own correction]`

Measured at `h = 8, 16` with `m ≤ 8`, every solution of §2's condition was `h/2`-shift symmetric,
suggesting **"all sums repeat ⟹ the folded set is `h/2`-symmetric"**, which would have closed the
argument via "quarter-symmetric ⟹ pair-closed". **It is false.**

| cell | solutions | **not** `h/2`-symmetric |
|---|---|---|
| `h=16, j=4, m=8` | 192 | **192** |
| `h=16, j=3, m=10` | 24 | **16** |
| `h=16, j=5, m=10` | 120 | 96 |
| `h=16, j=7, m=10` | 24 | 16 |

Witness: `(0,1,2,3,4,6,11,13)` at `h=16, j=4` — all multiplicities even, not symmetric. The earlier
evidence rested on `m ≤ 8`, where `m = 6` was the only mass with solutions at all. **It breaks at
`m = 10`, the first residue mass.**

**What replaces it** `[M; exhaustive at one cell]`. Looking at the survivors instead of assuming
their shape: at `h = 16, j = 3, m = 10` all 24 solutions are exactly

> ### a full parity class (all 8 evens, or all 8 odds), **plus two points of the other class whose difference is divisible by 4** — verified 24/24, and the predicted count `2 × 12 = 24` is exact.

In tree language: **one entire half of the tree, plus two leaves sharing a single quarter-subtree
of the other half.** The `m = 6` solutions are the same object one level down (the `h = 8`
solutions scaled into one half-subtree) — self-similar. So the right word is not *symmetric* but
**complete**: solutions are built from complete subtrees plus a bounded perturbation. Filter
strength `24 / C(16,10) = 1 in 334`.

## 4. The horizon `[P + verified h = 2,4,8]`

At the horizon the mass is maximal, `m = n/2`, so the configuration takes **exactly one leaf from
every sibling pair** — a full section of the bottom level. Hence

> ### a horizon configuration **is** a binary word of length `h`: `z_c = ε_c·ζ^c`, `ε_c = ±1`, `c = 0…h−1`. A fixed half-circle with one sign per point, and nothing else.

**The fold erases the word, exactly.** Since `ε² = 1`,

> ### `F(t)·F(−t) = ∏_c(1 − t²ζ_h^c) = 1 − t^{2h}` — **the same for all `2^h` sign words** (verified: `h = 2, 4, 8`, one fold each, equal to `1 − t^{2h}` on the nose).

Consequently the Pell relation is completely explicit, **`A² − uB² = 1 − u^h`**, and its solutions
*are* the configurations: `1 − u^h = ∏_c(1 − uζ_h^c)`, and a solution is a choice of how to split
those `h` factors between `A + √u B` and `A − √u B` — `2^h` splittings, `2^h` sign words, one
object. That is B164(iii)'s Hilbert-90 line and B169's Pell tower at the top level, with nothing
hidden.

## 5. What the fold decodes, and what it cannot `[P; the round's result]`

Flipping every sign sends `F_ε(t) ↦ F_{−ε}(t) = F_ε(−t) = A(t²) − tB(t²)`. So:

> ### **the even part `A` is invariant under `U ↦ −U`; the odd part `B` changes sign.** The even readouts lose exactly the global-antipodal-flip bit; the odd readouts carry it. (This is B158(i)'s `e_j(−V) = (−1)^je_j` seen at the horizon.)

And that is the *only* collapse — measured:

| `h` | sign words | distinct even parts `A` | distinct odd parts `B` |
|---|---|---|---|
| 2 | 4 | 2 | **4** |
| 4 | 16 | 8 | **16** |
| 8 | 256 | 128 | **256** |

Exactly `2^{h−1}` and `2^h`. At `h = 2` one can see which bit: `A = 1 + ε₀ε₁·iu` depends only on
the *product* of the signs; `B = ε₀ + ε₁i` carries both.

> ### **The fold is the decoder. It decodes the even part perfectly and the odd part not at all.** Unique decoding is therefore an odd-sector statement, and rigidity at odd index asserts that the odd readout is never silent — a zero there is the loss of the one bit the fold cannot supply.

This re-derives from the horizon alone why `j = 2` fell to the teleport in five lines (it lives in
`A`, which the fold handles) and why `j = 3` is the residue (it lives in `B`, the fold's kernel).
And it collapses the arc's catalogue of blindnesses: **sign-blindness, half-turn-blindness,
mirror-blindness, the top bit, and the fold's kernel are five names for the one bit per level that
folding throws away.**

## 6. Fences

§1 and §2 are exact. §3's refutation is exhaustive at the cells listed; its replacement
classification is exhaustive at **one** cell (`h=16, j=3, m=10`) and should be re-checked at
`h = 32` before it is relied on. §4's fold identity is proved (`ε² = 1`) and verified at three
scales; the factor-splitting count is a bijection, not a measurement. §5's invariance statement is
proved; the claim that it is the *only* collapse is measured at `h = 2, 4, 8` only. Nothing here
closes a cell.

**The prize is not proved.**

## 7. Next

**(a)** re-check §3's classification at `h = 32` — if "complete subtree plus bounded perturbation"
survives, the middle step becomes a counting statement rather than a symmetry one; **(b)** prove
that `2^{h−1}` is the exact count of even parts for all `h` (the global flip is the only collapse);
**(c)** the horizon's explicit Pell `A² − uB² = 1 − u^h` as the place to ask whether a coefficient
of `B` can vanish — that is rigidity at the horizon, with no machinery left in it.
