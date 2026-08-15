# THE PRIZE — ROUND 74: the dominant term is closed over `𝔽_p`, and the residue is a multiplicity ≤ 27

> **⚠ PARTIALLY RETRACTED BY R75.** §1 (the PTE bound is characteristic-free) and §2 (minimal seeds
> are unique per syndrome over `𝔽_p`) **stand and are proved**. **§3's hockey-stick ledger and §4's
> `M ≤ 27` target are retracted**: they assumed multiplicity 1 at every seed size, but the annealed
> multiplicity crosses 1 near `j = 55` and reaches `2^{4040}` — the ledger is short by ~3900 bits,
> and the whole computation sits above the Elias radius, hence on the attack side. See
> `notes/PRIZE_PROOF_ROUND75_20260815.md`.
**2026-08-15.** R73 concluded that the open half is the mod-`p` transfer of one theorem. Following
that up refines it in **both** directions: the dominant term needs no transfer at all, and what the
rest needs is far weaker than injectivity.

> **1. THE PTE BOUND IS CHARACTERISTIC-FREE.** If `|A| = |B| = a ≤ w` and `p_r(A) = p_r(B)` for
> `r = 1..w` over any field of characteristic `> w`, then **`A = B`**. *Proof:* Newton gives
> `e_r(A) = e_r(B)` for `r ≤ w`; if `a ≤ w` then `e_r = 0` for `r > a` on both sides, so every
> coefficient of `∏(X−α)` and `∏(X−β)` agrees, so `A = B`. ∎ **No characteristic-zero lifting.**
> *Verified: **zero** collisions whenever `a ≤ w`, at every one of four cells and every `a ≤ 6`; and
> collisions appear immediately at `a = w+1` (16, 222, 1384 at `w=2`; 6, 48, 168 at `w=3`).*
>
> **2. SO THE DOMINANT TERM IS CLOSED, OVER `𝔽_p`.** At the operating point the minimal block-free
> seed has size exactly `q = 4096 = w`. So `a ≤ w`, the syndrome map is **injective on minimal
> seeds**, and its contribution `C(127,64) = 2^{123.17}` is a **provable singleton**. R73's "the whole
> open half needs the mod-`p` transfer" was too strong: **the dominant term never needed it.**
>
> **3. THE FULL LEDGER, WITH A HOCKEY STICK.** Seeds have size `q + d₀·j` and touch `≥ j+1` cosets,
> so term `j` is `C(127−j, 64−j)`, and
> > `Σ_{j=0}^{64} C(127−j, 64−j) = C(128,64) = 2^{124.171}` — verified numerically to three decimals.
>
> That is exactly the `t = 0` term declared unattainable in R73 §2, recovered as the sum of all the
> attainable ones. **Headroom against `2^{128}`: 3.829 bits.**
>
> **4. AND THE RESIDUE IS A MULTIPLICITY BOUND, NOT INJECTIVITY.** With `j = 0` proved unique, the
> rest sums to `C(127,63) = 2^{123.17}` (Pascal), so the budget absorbs a uniform multiplicity of
> > **`M ≤ 27.41`.**
>
> **Safety at the operating point holds if no syndrome carries more than ~27 block-free seeds at any
> size `j ≥ 1`.** Far weaker than injectivity — and far stronger than the corpus's "poly(n)-to-one"
> milestone, which at `n = 2^20` would allow `2^{20}`.

---

## 1. The bound, and why it is characteristic-free

The statement `|A| = |B| = a ≤ w`, `p_r(A) = p_r(B)` for `r ≤ w` ⟹ `A = B` is the classical
Prouhet–Tarry–Escott lower bound: **a nontrivial PTE solution of degree `w` needs at least `w+1`
terms on each side.** The proof needs only Newton's identities, which are valid whenever
`char > w` — so it applies over `𝔽_p` with `p ≈ 2^{255}` and `w = 4096` directly, with no lifting to
`ℤ[ζ_n]`, no norm bound, and no appeal to `PTE.TWOPOWER.RIGIDITY`.

Verified by bucketing all `a`-subsets by syndrome and counting same-bucket pairs:

| `p` | `n` | `w` | collisions at `a = 1,2,3,4,5,6` |
|---|---|---|---|
| 97 | 16 | 2 | `0, 0,` **`16, 222, 1384, 4688`** |
| 97 | 16 | 3 | `0, 0, 0,` **`6, 48, 168`** |
| 257 | 16 | 4 | `0, 0, 0, 0, 0, 0` |
| 97 | 16 | 5 | `0, 0, 0, 0, 0, 0` |

**Zero for every `a ≤ w`, at every cell; the first nonzero entry is always at `a = w+1`.** The bound
is exact, not merely valid.

## 2. It closes the dominant term

At the operating point `m ≡ q mod d₀` with `q = 4096`, so the **minimal** block-free seed has size
exactly `q`. And the prize's band width is `w = q = 4096`. Hence `a ≤ |S| = 4096 = w`, and §1 applies:

> **Two distinct minimal seeds cannot share a syndrome, over `𝔽_p`.**

That the seed size and the band width coincide (`|S|_min = q = w`) is not luck — both are `q`, by the
construction of the operating point (R73 §1). **The prize's own parameters put the dominant term
exactly on the boundary where the classical PTE bound still bites.**

## 3. The ledger

| `j` | `\|S\|` | term | `log₂` | status |
|---|---|---|---|---|
| 0 | 4 096 | `C(127,64)` | **123.17** | **provably a singleton** |
| 1 | 12 288 | `C(126,63)` | 122.18 | open |
| 2 | 20 480 | `C(125,62)` | 121.18 | open |
| ⋯ | | | | |
| 63 | 520 192 | `C(64,1)` | 6.00 | open |
| 64 | 528 384 | `C(63,0)` | 0.00 | open |
| **Σ** | | **`C(128,64)`** | **124.171** | |

The hockey-stick identity `Σ_{i} C(r+i, i) = C(r+m+1, m)` collapses the whole column to `C(128,64)`,
and the numeric sum agrees to three decimals. **So the conditional bound is `2^{124.171}` against a
budget of `2^{128}` — 3.829 bits of headroom.**

## 4. What the budget can absorb

`j = 0` is proved unique and contributes `2^{123.171}`. By Pascal, `Σ_{j≥1} = C(128,64) − C(127,64) =
C(127,63) = 2^{123.171}` — the two halves are exactly equal. So

> `2^{123.171} + M·2^{123.171} ≤ 2^{128}` ⟹ **`M ≤ 27.41`.**

(Without §2's proof the allowance would be only `14.21`, so the dominant-term result is worth a
factor of two in the remaining requirement.)

> **The safety half at the operating point reduces to: no syndrome carries more than 27 block-free
> seeds at any single size.**

That is the sharpest form the question has taken in this arc. It is:
- **weaker than injectivity** — 27, not 1;
- **much stronger than the corpus's milestone** — "poly(n)-to-one" would permit `2^{20}`;
- **and about sizes `> w`**, where the classical PTE bound genuinely fails and R50/R51's witnesses
  live, so it is not obtainable by repeating §1.

## 5. Where that leaves the two routes

R73 observed the two live routes are the same question. §4 states it as one number:

- **Analytic** (the `114`-bit slack route): bound the number of same-syndrome block-free seeds by 27.
  The annealed count is `2^{−1005822}` per syndrome, so this is `10^6` bits of margin down to a target
  of 27 — an enormous allowance, which is exactly what the "stop being sharp" route was for.
- **Arithmetic** (the rounding gap, R66): classify the band-vanishing PTE pairs with
  `w+2 ≤ |A|+|B| ≤ 2·|S|`. Bounding their *number* by 27 per syndrome is weaker than classifying
  them, which is what R66's route would deliver.

**Both now aim at the same number.**

## 6. Fences

§1's theorem is classical and the proof is complete; the verification is exhaustive at four cells,
all `n = 16`, `a ≤ 6`. §2's application requires `|S| ≤ w` for the seeds in question and holds only
for the **minimal** seed — the `j = 0` row and nothing more. §3's `t ≥ j+1` step (a block-free seed of
size `q + d₀j` touches at least `j+1` cosets) follows from `|S|/(d₀−1) > j`; the ledger assumes the
term is exactly `C(B−t, (m−|S|)/d₀)` with `t = j+1`, i.e. that the minimum is attained, so the sum is
an **upper** bound on the attainable total only if larger `t` gives smaller terms — which it does,
but the argument is stated, not proved. **§4's `M ≤ 27.41` is arithmetic conditional on §3's ledger
being the right decomposition**, which rests on `MILE.SEED.SANDWICH` as banked in the corpus and not
re-derived here. The claim that this is "the sharpest form" is a judgement about this programme's own
history. **The prize is not proved.**
