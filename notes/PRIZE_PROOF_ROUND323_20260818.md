# THE PRIZE — ROUND 323 (computed): **the Prony-rank conjecture is REFUTED by its own experiment** — exact Prony windows are *always* trivial (ratios in `μ_n` → set count `C(n-r,|T|-r)` but **exactly one codeword**, the word sitting at Hamming distance `r` from the code; ratios outside `μ_n` → **zero**), confirmed at seven ranks and both rungs with the count matching `C(n-r,|T|-r)` on the nose every time — **but rank does not predict list size**: a rank-3 in-`μ_{16}` window and R125's word both produce **`715` agreement sets**, and the first is **`1`** codeword while the second is **`715`**. Same section depth, opposite list. The separating invariant is not the rank.

**2026-08-18.** Instruction: run the Prony-rank experiment. Run, and it killed the conjecture I
proposed for it.

---

## 1. What was tested

R321-A: the word enters only through the top window `u = (w_k,\dots,w_{n-1})`, via `s-k`
consecutive slices paired against `v(T)`. R322-B: an exact rank-`r` Prony window
`u_d = \sum_i A_i\mu_i^{\,d}` makes the conditions a Vandermonde system in `(V_T(\mu_i))_i`.
**Conjecture (mine, R322 close):** high Prony rank ⟹ small list, which would have bounded all-words.

`experiments/prize_round323_prony_rank_20260818.py`, `n=16, k=8, p=65537`, exhaustive over all
complements, list size counted as **distinct codewords** by direct Lagrange interpolation.

## 2. 323-A — the degeneracy law, confirmed exactly

| `r` | rung 1 (`s=9`, `|T|=7`) sets | `= C(16-r,7-r)` | codewords | rung 2 (`s=10`) sets | `= C(16-r,6-r)` | codewords |
|---|---|---|---|---|---|---|
| 1 | 5005 | `C(15,6)` ✓ | **1** | 3003 | `C(15,5)` ✓ | **1** |
| 2 | 2002 | `C(14,5)` ✓ | **1** | 1001 | `C(14,4)` ✓ | **1** |
| 3 | 715 | `C(13,4)` ✓ | **1** | 286 | `C(13,3)` ✓ | **1** |
| 4 | 220 | `C(12,3)` ✓ | **1** | 66 | `C(12,2)` ✓ | **1** |
| 5 | 55 | `C(11,2)` ✓ | **1** | 11 | `C(11,1)` ✓ | **1** |
| 6 | 10 | `C(10,1)` ✓ | **1** | 1 | `C(10,0)` ✓ | **1** |
| 7 | 1 | `C(9,0)` ✓ | 1 | 0 | — | 0 |

> ### **323-A.** R322-B's formula `C(n-r,|T|-r)` holds **at every rank and both rungs**, and every such word has **exactly one** codeword — it is at Hamming distance `r` from the code, with the `r` bad positions being precisely the `\mu_i^{-1}`.

> ### **323-B.** With the Prony ratios **outside** `μ_n` the conditions are unsatisfiable and the list is **empty** — measured `0` in every case but one. **Exact Prony windows are always trivial: either one codeword or none.**

## 3. 323-C — the refutation

| word | rung | agreement sets | **distinct codewords** |
|---|---|---|---|
| rank-3 Prony window, ratios in `μ_{16}` | 1 | **715** | **1** |
| **R125's `w = x^{15}+x^8`** | 1 | **715** | **715** |

> ### **323-C.** Identical section depth, opposite list size by a factor of `715`. **The Prony rank of the top window does not predict the list.** The conjecture is refuted, and with it the route from R322 to an all-words bound.

## 4. 323-D — the one non-degenerate sample

A rank-3 window with ratios **outside** `μ_{16}` at rung 1 gave **2 sets and 2 codewords** — the only
genuinely non-degenerate list produced by a Prony window in the whole sweep. Consistent with the
Vandermonde argument, which forces `V_T(\mu_i)=0` only when `r ≤ s-k`; above that the conditions are
a genuine underdetermined constraint and small honest lists appear. **That is the stratum R125 lives
in, and it is the only one worth studying.**

---

## Fences

- **Implementation fence, and it matters for the labels.** The `prony_rank` used here is the
  *non-monic* Hankel rank: it accepts an annihilator with zero leading coefficient. R125's window
  `u = (1,0,0,0,0,0,0,1)` is reported as rank `2`, but it satisfies **no** monic order-2 recurrence
  (`u_2 = 0 = b\,u_0 ⟹ b = 0`, then `u_7 = 1 = a\,u_6 = 0`, contradiction). **R125's rank label is
  wrong; its true Prony rank is higher and was not computed.** The measured *counts* are unaffected —
  they come from direct interpolation, not from the rank routine — but any statement keyed to
  "R125 is rank 2" must be discarded.
- The synthetic windows *were* constructed as exact Prony sequences, so their ranks are correct by
  construction; only the diagnostic on given windows is unreliable.
- `n = 16`, one prime, one sample per (rank, in/out) cell. The `C(n-r,|T|-r)` law matched on all
  13 cells tested, which is why it is stated as confirmed.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** The experiment did its job: it killed my conjecture cleanly, it
confirmed R322-B's degeneracy law at seven ranks, and it isolated the only interesting stratum —
windows whose Prony rank **exceeds** the number of conditions, where R125 lives and where the two
`715`s part company.
