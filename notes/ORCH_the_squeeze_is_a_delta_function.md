# The squeeze is a delta function at capacity — and a correction to my own forward claim

*I ended the last round by naming "the **identity ∧ packing LP**, the first field-free tool
that could bite between Johnson and capacity" as the promising next object. **I audited it
first, and it is wrong on both halves.** The LP is inert, the packing bound already
dominates the identity everywhere below capacity, and the packing bound is banked dead-end
#2. What survives is sharper and more interesting than what I claimed: the conservation law
is **exact at the capacity radius and vacuous one grid point away**, by the same 233 bits
with the sign flipped.*

> **`b = 0`: `ratio − 1 ≤ 2^{−233}`.  `b = 1`: `ratio ≤ 2^{+233}`.**
> The flagship's `δ*` sits at **`b = 4157`**, where the bound is `2^{1,012,588}`.

Script `experiments/subcapacity_envelope.py`, data `notes/data_subcapacity_envelope.txt`.

---

## 1. The correction, first

`ORCH_the_mds_coset_identity.md` §5 listed as forward item (ii): *"the identity ∧ packing
LP … the first field-free tool that could bite between Johnson and capacity."* Both clauses
fail.

**(a) The LP is inert.** The identity generalises: for `|T| = m ≥ r` the matrix `H_T` has
full **row** rank `r`, so `H_T x = s` is always consistent with exactly `q^{m−r}` solutions,
giving a whole family `B_m := Σ_j A(j)C(n−j,m−j) = C(n,m)q^{m−r}` for every `m ∈ [r,n]`
(verified; the `m = r` member is the identity, residuals non-negative and exactly zero at
`m = r`, 4/4 cells). But `A(j)` for `j > r` occurs **only** in the constraints `m > r`, so
those are satisfiable by moving high-weight mass and impose nothing on `Σ_{j≤t}A(j)`.
**The LP value with the whole family equals the value with `m = r` alone.** The family is
real and adds no bound.

**(b) Packing already dominates.** Against the exhaustive truth, at every sub-capacity row
of every cell, the binding constraint is packing or nested-Johnson — **never the identity**:

| cell | `t` | truth | identity | packing | nested-J | binding |
|---|---|---|---|---|---|---|
| `F₁₃,μ₆,3` | 1 / 2 / **3** | 1 / 3 / **20** | 2 / 5 / **20** | 1 / 3 / 20 | 1 / 3 / 20 | pack / pack / **all tie** |
| `F₁₇,μ₈,4` | 2 / 3 / **4** | 1 / 7 / **70** | 4.67 / 14 / **70** | 1 / 9 / 70 | 1 / **8** / 70 | pack / **nestedJ** / **all tie** |
| `F₁₇,μ₈,5` | 1 / 2 / **3** | 1 / 4 / **56** | 2.67 / 9.33 / **56** | 1 / 4 / 56 | 1 / 4 / 56 | pack / pack / **all tie** |
| `F₁₇,μ₈,6` | 1 / **2** | 1 / **28** | 4 / **28** | 1 / 28 | 1 / 28 | pack / **all tie** |

And at the flagship the gap is enormous — at the Johnson radius, identity `2^{401709}` vs
packing `2^{174817}`, a factor of `2^{226892}`. **The packing bound is `ORCH_the_distance_
theorem.md`'s Theorem 39 and is banked DEAD-END #2 (`2^{1013869}` at the flagship against a
`2^{128}` budget).** My "new field-free tool" was a strictly weaker version of a bound the
corpus retired two sessions ago. The consulting-backwards check should have run before the
forward item was written, not after.

## 2. What actually survives, and it is sharp

At `t = r` **all three bounds coincide at `C(n,r)` and all are attained** (4/4 cells). So
the correct statement is not that the identity is a new tool but that

> **the whole distance/Johnson/packing family — the corpus's banked dead-end family — is
> not uniformly dead. It is EXACT at `δ = 1−ρ` and degrades monotonically as `δ` falls.**

The identity's contribution is to make the `δ = 1−ρ` endpoint an *equality* rather than an
inequality, which is what powers the squeeze `1 ≤ Λ_max/annealed ≤ 1 + Θ(r/q)`.

## 3. Theorem 192 — the squeeze has width zero **[P]**

Write `t = r − b`. Then `Λ_max ≤ C(n,t)/C(r,t) = C(n,r−b)/C(r,b)` and
`annealed ≈ C(n,r−b)q^{−b}(1−1/q)^{r−b}`, so

> **`Λ_max/annealed ≤ q^b / C(r,b)`**, i.e. `log₂ = b·log₂q − log₂C(r,b)`.

Since `log₂C(r,b) ≈ b·log₂(er/b) ≤ b·log₂(er)` and `log₂ q ≫ log₂(er)` at the prize, this
is **positive for every `b ≥ 1`** — the crossing would need `b < 2^{−231.5}`.

| `b` | `δ` | `log₂` of the ratio bound | |
|---|---|---|---|
| **0** | 0.500000 | **−233.0** | `ratio − 1 ≤ 2^{−233}` — **the squeeze** |
| **1** | 0.499999 | **+233.0** | one grid point below capacity |
| 2 | 0.499998 | +467.0 | |
| 10 | 0.499990 | +2352 | |
| 4096 | 0.496094 | +997641 | **crystal** break radius |
| **4157** | **0.496036** | **+1012588** | **gas** break radius `= δ*` at `ρ = 1/2` |

> **The bound swings 466 bits across a single grid point.** `−233` at capacity, `+233` one
> step below — the same number, sign-flipped, because `r/q` becomes `q/r`. The identity's
> power is a **delta function at `δ = 1−ρ`**, and `δ*` sits 4157 steps away from it.

## 4. What this says about the prize

`ACC.PHASE` puts the flagship's `δ*` at `1 − ρ − 4157/n`, i.e. **0.396% below capacity**.
That is simultaneously (a) astonishingly close to capacity in `δ`, and (b) 4157 grid points
— which §3 shows is 4157 too many. **The gap between "the truth is the mean" (proved, at
`b=0`) and "the truth is the mean at `δ*`" (the prize's open half) is not a small gap that a
sharper constant closes: it is 1,012,588 bits wide and it opens at the first grid point.**

This is the *fifth* appearance of the program's standing pattern, and the first time it has
been priced per grid point: every method that is exact at capacity loses `log₂q − log₂(r/b)`
bits per step away from it, because each step trades one coordinate of positional entropy
(`~log₂ r` bits) for one coordinate of field coincidence (`log₂ q = 252` bits). **The
exchange rate `252 : 19` is the whole difficulty**, and it is the same exchange rate
`ACC.PHASE`'s gas condition runs on (`b·log₂|B| ≲ nH₂(δ) − 128`). The identity and the gas
bound are the same accounting seen from two sides.

## 5. Standing

**Proved [P]:** the generalised identity family `B_m = C(n,m)q^{m−r}` for all `m ≥ r`;
its inertness for the low-weight LP; Thm 192 (the squeeze has width zero — bound
`q^b/C(r,b)`, positive for every `b ≥ 1`).

**Measured [M]:** the family verified 4/4 cells; the envelope table above, exhaustive;
packing/nested-Johnson binds at every sub-capacity row, identity never; all three coincide
and are attained at `t = r`; the flagship sweep in `b`.

**CORRECTED — my own forward claim:** `ORCH_the_mds_coset_identity.md` §5(ii) named the
identity ∧ packing LP as a tool that "could bite between Johnson and capacity". **It cannot.**
The LP is inert and the packing half alone dominates the identity everywhere below
capacity — and packing is banked dead-end #2. The `ACC.COSETID` fence is amended.

**Unchanged:** the identity (Thm 190), the field-free cap, and the squeeze at capacity
(Thm 191) all stand exactly as banked. What is withdrawn is only the claim about their
reach below capacity.

**What this changes for the attack.** The sub-capacity band is not a place where a
sharper combinatorial constant helps — §3 prices the deficit at `≈ b·(log₂q − log₂(er/b))`
bits, and no method in the distance family can pay it. Any advance on the prize's open half
must come from the **field side** — something that uses `𝔽`'s arithmetic rather than only
the support geometry — which is precisely where `ACC.THETASTAR`, the damage-graded fibre
method, and CS25's `H_q(δ)` modification all live. **This round is a negative result that
narrows the target rather than moving it.**
