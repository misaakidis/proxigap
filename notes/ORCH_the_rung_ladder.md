# The rung ladder: `δ*` and `c` are one coordinate, and ST20 rung 127 is refuted by our own
# banked construction

*Asked what `δ*` and `c` **are**, the answer is that they are the same integer in two charts, and
the exchange rate is `ℓ + 1 = (1−ρ)·n/c`. Following that identity to its consequence produces a
correction to a banked framing: `ROUTES.md` R2 identifies the grand list challenge at `ρ = 1/2`
with the statement "**ST20 rung 127 holds for `μ_{2^20}`**", calls 127 "the last conceivably-true
rung", and concludes "the budget `2^128` is irrelevant — the prize is a radius question, not a
counting question". **Rung 127 is false**, by the prize paper's own Corollary C.7 at `s = 256`,
which is also the corpus's own banked staircase rung. So is every rung from **7** upward. And the
budget is not irrelevant: its `4.83` bits are the only thing keeping the conjectured `δ*` alive.*

Script `experiments/rung_ladder.py`, output `notes/data_rung_ladder.txt`.
**No corpus claims this round** (instructed). `ROUTES.md` **not edited** — flagged for its owner.

---

## 1. What the two objects are

**`c` is a scale, spent in two currencies at once.** The sublattice index enters the construction
twice, Fourier-dually: in reciprocal space as **resolution** (the centering extinguishes every row
not divisible by `c`, pinning `q = c−1` of them, which is what buys degree window hence radius), and
in real space as **entropy** (the block count `B = n/c` is what there is to choose from, list
`C(B−1,t)`). Their product is pinned, `c·B = n` — a discrete uncertainty relation, and not by
analogy: a union of cosets of `μ_c` **is** a comb, the Donoho–Stark equality case already banked in
`Uncertainty.lean`. The construction's trade is Poisson summation.

And `c | n = 2^t` puts `c` on a **chain**, the same 2-adic depth coordinate as the `v₂`-shells,
Wyckoff strata and `FoldNetwork` sectors. Hence the margin behaves like currency with no small
denominations: **you need 1 grid point, the coins come in 4096s, and the smallest coin costs half
your entropy** (`c: 4096 → 8192` buys 4096 grid points you don't need and drops `log₂` list from
250.67 to 123.17).

**`δ*` is an integer wearing a real number's clothes.** Not a real — a point of `(1/n)ℤ`, the
threshold of a monotone predicate. And behind that, a **rung index**:

> **`ℓ + 1 = (1−ρ)·n/c = (1−ρ)·B`**, and the identity is exact:
> `δ_{C.7}(s) = (1−ρ) − 1/s` equals `δ_ℓ = (ℓ/(ℓ+1))(1−ρ)` **iff** `ℓ + 1 = (1−ρ)s`.

So `δ*`, the coset family's block count, and the Shangguan–Tamo rung are **one coordinate**, and `c`
is its reciprocal. R5's "four-way coincidence" (capacity, first-moment crossing, coset ceiling,
`δ_127`) is one integer read in four charts.

## 2. The consequence: Corollary C.7 sits *exactly on* the rung boundary

Because the identity is exact rather than approximate, the antipodal family at block size `s` does
not merely come near rung `ℓ = (1−ρ)s − 1` — **it sits on the largest grid point that rung covers**,
and carries `C(s/2−1, ρs/2)` codewords there. Verified at every dyadic `s` and all four rates
(`rung-boundary hit exact: True` throughout), using `ROUTES.md`'s own rung formula
`j_ℓ = ⌊(n−k+1)·ℓ/(ℓ+1)⌋`:

| `s` | `m` | `r` | family `j` | `log₂` list | rung it lands on | `j_ℓ` | rungs refuted |
|---|---|---|---|---|---|---|---|
| 8 | 131072 | 5 | 393216 | 1.58 | 3 | 393216 | none (`3 ≤ 3`) |
| **16** | 65536 | 9 | **458752** | 5.13 | **7** | **458752** | **[7, 2^5.1]** |
| 32 | 32768 | 17 | 491520 | 12.65 | 15 | 491520 | [15, 2^12.7] |
| 64 | 16384 | 33 | 507904 | 28.16 | 31 | 507904 | [31, 2^28.2] |
| 128 | 8192 | 65 | 516096 | 59.67 | 63 | 516096 | [63, 2^59.7] |
| **256** | **4096** | **129** | **520192** | **123.17** | **127** | **520192** | **[127, 2^123.2]** |
| 512 | 2048 | 257 | 522240 | 250.67 | 255 | 522240 | [255, 2^250.7] |
| … | | | | | | | |

The refuted ranges are **contiguous**: their union at `ρ = 1/2` is `[7, 2^{524277}]`.

> **THEOREM-SHAPE.** For `μ_{2^20}` at `ρ = 1/2`, **every Shangguan–Tamo rung `ℓ ≥ 7` fails.** The
> largest rung this family leaves standing is **`ℓ = 6`**.

Smallest surviving rung at the other three rates: `ℓ = 10` at `ρ=1/4` (first refuted 11, `s=16`),
`26` at `ρ=1/8` (first refuted 27, `s=32`), `58` at `ρ=1/16` (first refuted 59, `s=64`).

*Nothing published is contradicted.* Thm 3.9 (ST20) is the implication *small list ⟹ small radius*,
which is a theorem. "Rung `ℓ` holds" is its **converse** — the evaluation configuration attaining
the generalized Singleton bound, i.e. higher-order MDS — which is a property of `μ_n`, known to fail
for structured domains ([KKH26], [Kam26], Thm 3.15). What is refuted is the corpus's framing, not
the literature.

## 3. The three claims in `ROUTES.md` R2, adjudicated

| R2 claim | verdict |
|---|---|
| "Rung 128 is already known FALSE" | **stands** — and it is false by a wider margin than stated. |
| "The grand list challenge at `ρ=1/2` **IS** the single statement 'rung 127 holds for `μ_{2^20}`'" | **FALSE.** Rung 127 is refuted while the conjectured `δ*` survives. The two statements are not equivalent; one is strictly stronger and already dead. |
| "127 is the last conceivably-true rung" | **FALSE.** It is 6. |
| "The budget `2^128` is irrelevant… every bit unused… the prize is a radius question, not a counting question" | **BACKWARDS.** The `u=256` family sits at `j = 520192` — exactly the conjectured `δ*` — with `2^{123.17}` codewords. The budget's **4.83 bits** are the *only* margin. Lower the budget five bits and `δ*` falls a rung. |

**Diagnosis of the error, because it is instructive.** R2 compared the rung ladder against the coset
construction **only at the `u` that maximises radius**. But the two ladders are the *same* ladder
(§1), so every rung has its own family sitting exactly on it. A family at smaller `u` has a smaller
radius — and is therefore useless for pushing the ceiling — yet its count still dwarfs the *rung's*
list bound. **Radius-maximising and rung-refuting are different optimisations, and R2 ran the first
while concluding about the second.**

## 4. What this changes for the program

**The ST20 / higher-order-MDS route cannot deliver `δ*`.** R2 proposed the challenge as
Lean-stateable today via rung 127; that statement is false, so the route is not merely hard, it is
closed. Any proof of the conjectured `δ*` must be a **counting argument at the `2^128` budget** — a
rung bound of the form `|Λ| ≤ ℓ` with `ℓ ≤ 2^{128}` cannot come from ST20 attainment at any `ℓ ≥ 7`.

**The load-bearing quantity at `ρ = 1/2` is the 4.83-bit slack**, and it is now the whole margin
rather than an incidental rounding artifact. `ORCH_the_coset_staircase.md` §3 already derived it
(`128 − log₂C(127,64) = 4.8286` against `1 + ½log₂(64π) = 4.8257`) and called it a quantization
artifact; that reading stands, but its *status* changes — it is not a curiosity, it is the entire
distance between the conjecture and its refutation.

**And it sharpens where the last grid point lives.** The coset family reaches
`(1−ρ) − (c−1)/n`; the `−1` is the **strict** inequality in Lemma C.5's window `(r−q−1)m < k`, which
is nothing but Reed–Solomon's `deg < k`. Buying that unit means pinning one more row — fixing
`Σ_i β_i^c` over the chosen cosets, i.e. the antipodal trick applied on the **block** lattice — and
that two-level family is *exactly* the coset staircase, arriving at `j = 520192` with
`C(127,64) = 2^{123.17}`. The staircase is not a separate construction; it is the second level of
the extinction tower, and the 4.83 bits are the price of the last grid point.

## 5. Standing

**BIT-GAIN 0.0000** on the wall; **0 grid points** on `δ*`, which is unmoved and, if anything, better
understood.

**Proved [P]:** `δ_{C.7}(s) = δ_{ST20}(ℓ)` identically when `ℓ+1 = (1−ρ)s` (algebraic identity, not
a fit); hence Corollary C.7 at `s` lands on rung `ℓ = (1−ρ)s − 1` exactly; hence every rung
`ℓ ≥ 7` fails for `μ_{2^20}` at `ρ = 1/2` (and `≥ 11 / 27 / 59` at the other three rates), by
monotonicity from the dyadic rungs.

**Measured [M]:** the family's `j` equals `⌊(n−k+1)ℓ/(ℓ+1)⌋` at every dyadic rung and all four rates;
refuted ranges contiguous, union `[7, 2^{524277}]` at `ρ=1/2`; `j = 520192` carries `2^{123.17}`
against rung 127's claim of `≤ 127`; budget slack `4.83` bits.

**Corrected (flagged, not edited):** `ROUTES.md` R2 points 1 (the identification), 2's "last
conceivably-true rung", and 3 ("the budget is irrelevant"). `ROUTES.md` belongs to another track and
I have not modified it.

**Not claimed:** that `δ*` moves (it does not); that anything in [ABF26] or [ST20] is wrong (the
refuted statement is the converse of ST20, a property of the domain); that rung 6 is *true* (only
that this family does not reach it); that the `GDCeiling.lean` / coset relation is settled (still
unread).

**Method note.** The error and today's other two findings share one shape: **a ladder was evaluated
at its top rung and the conclusion drawn for all rungs.** Same for the stale bracket
(`ORCH_the_coset_staircase.md` §0, weaker than our own Lean by 2047 grid points) and for the
tower's exhaustion. Add to the standing rules: *when two ladders index the same coordinate, compare
them rung by rung — the optimum of one is not the optimum of the other.*
