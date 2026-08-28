# PRIZE ROUND 637 — **LAYER 3 SPLITS BY PARITY**: the collision equation separates *exactly* into two copies of itself, `σ₃f_e = f_e(E+f_e²)` and `σ₃f_o = f_o(E+f_o²)` with the **same** `E = e₂(S_e)+e₂(S_o)` — the cross terms cancel identically; the missing structural statement is then a single sentence, **every collision has a parity class that is empty or complete** (verified on the full census at `h = 8, 16` and the whole `h = 32` habitat); and granting it, the classification **descends exactly**: with `S_o` complete and `A := S_e/2`, `e₃(A) = |A_e|·Z_{\mathrm{odd}} + |A_o|·Z_{\mathrm{even}}` at half conductor. **Honest negative**: those shifted targets do *not* inherit the dichotomy, so the induction is not yet closed

**2026-08-28. First round aimed at layer 3 (the `⊆` direction of the co-ball law / R627's realization
theorem) since the R634–R636 reframing.** The parity split is the tool R636 §1 stumbled on while
closing layer 4's gap; turned on layer 3 it produces an exact decomposition and localises the whole
remaining difficulty in one sentence. Verification: `experiments/r637_parity.py`.

---

## 1. The split is exact `[P]`

Write `f = f_e + f_o` (even/odd exponents) and `E := e₂(S_e) + e₂(S_o)` — the **even part of `e₂`**;
the odd part is `f_e f_o`, since a pair of opposite parity is counted once there (R636 §2).

Now split `σ₃f + f e₂ + f³ = e₃` by parity. `σ₃` preserves parity; `f²  = f_e²+f_o²` is
even-supported. The odd part of `f e₂` is `f_oE + f_e·(f_ef_o) = f_oE + f_e²f_o`, and the odd part
of `f³ = f(f_e²+f_o²)` is `f_o f_e² + f_o³`. **The two `f_e²f_o` terms cancel.** Symmetrically for
the even part. Hence, identically:

> ### `e₃(S) = 0` ⟺ `σ₃(f_e) = f_e·(E + f_e²)` **and** `σ₃(f_o) = f_o·(E + f_o²)`
> — two copies of the collision equation itself, coupled only through the shared `E`.

*(Verified on every collision: 4/4, 40/40, 192/192.)*

**Immediate corollary.** `σ₃` is an automorphism, so `v(σ₃f_e) = v(f_e)`; hence if `f_e ≠ 0` then
`E + f_e²` is a **unit**, and likewise for `f_o`. Taking augmentations when both are nonzero,
`ε(E) + |S_e|² = 1 = ε(E) + |S_o|²`, so **`|S_e| ≡ |S_o| (mod 2)`**.

## 2. The missing statement, in one sentence `[measured — full census]`

> ### **THE PARITY DICHOTOMY.** On every collision, one parity class of `ℤ/h` is **empty** or **complete** in `S`.

| | `h = 8` | `h = 16` | `h = 32` (habitat) |
|---|---|---|---|
| collisions | 4 | 40 | 192 |
| dichotomy holds | 4/4 | 40/40 | 192/192 |
| `f_e·f_o = 0` | 4/4 | 40/40 | 192/192 |

`h = 8` and `h = 16` are **complete censuses** over all `2^h` supports, so this is not a
habitat-conditional statement there. Equivalently, in `w`-coordinates: one of `v(f_e), v(f_o)` is
`h` (empty) or `h−2` (the socle of the even subalgebra, i.e. complete).

**This is the whole of layer 3's difficulty, restated.** It is a statement about the **fold**, not
about balls: *one fibre of the fold is either untouched or fully occupied.* Everything the co-ball
law asserts follows from iterating it (§3); nothing else is needed.

## 3. Granting it, the descent is exact `[P]`

Let `S_o` be complete. Then `σ₃f_o = f_o` (multiplication by 3 permutes the odd residues), so the
odd equation reads `f_o(1 + E + f_o²) = 0`. With `f_o = x·w^{h−2}` and `f_o² = 0`, this is
`v(1+E) ≥ 2`, i.e. `ε(E) = 1` — and since `ε(e₂(S_o)) = C(h/2,2)` is even for `κ ≥ 3`:

> ### `C(|S_e|,2) ≡ 1`, i.e. **`|S_e| ≡ 2, 3 (mod 4)`**.

For the even equation, count pairs of odds summing to `r`: `h/2` ordered minus the diagonal, giving

> ### `e₂(\text{all odds}) = 𝟙_{\{r ≡ 2\ (4)\}} = x²w^{h−4}` `[P, verified]`,

so the even equation becomes `e₃(S_e) = f_e·x²w^{h−4}`. Halving (`x² = y`, `w² = w_y`,
`x²w^{h−4} = y·w_y^{h'−2} = Z_{\mathrm{odd}}^{(h')}`, `h' = h/2`) and using
`g·Z_{\mathrm{odd}} = |A_e|Z_{\mathrm{odd}} + |A_o|Z_{\mathrm{even}}`:

> ### **`e₃(A) = |A_e|·Z_{\mathrm{odd}} + |A_o|·Z_{\mathrm{even}}` at conductor `h/2`, `A := S_e/2`.**

*(Verified exactly: 2/2, 16/16, 96/96.)* The other branch (a parity class **empty**) is the pure
fold descent `e₃(S/2) = 0` — R589's fold, unchanged.

## 4. The honest negative `[measured]`

The descent lands in the **shifted** problems `e₃(A) = c_e Z_{\mathrm{even}} + c_o Z_{\mathrm{odd}}`,
and those do **not** inherit the dichotomy:

| target `(c_e,c_o)` | `(0,0)` | `(0,1)` | `(1,0)` | `(1,1)` |
|---|---|---|---|---|
| solutions at `h = 16` (`\|S\| ≥ 3`) | 40 | 65 | 65 | 33 |
| violating the dichotomy | **0** | 48 | 48 | 32 |

So the four-state descent is *exact* but not *closed*: the dichotomy is a property of the **zero**
target specifically. An induction on conductor therefore cannot be run naively on the four states —
it needs either a dichotomy substitute for the shifted targets, or an invariant that the descent
preserves and the shifted solutions violate.

*(At `h = 8` all four targets happen to satisfy it — a small-conductor coincidence, and exactly the
kind of thing B137's calibration warning says not to extrapolate from.)*

## 5. What layer 3 now needs

1. **Prove the parity dichotomy** (§2). It is one sentence, it is verified on two complete censuses,
   and it is the only thing between the split (§1, proved) and the descent (§3, proved).
   The natural attack is §1's corollary: if both `f_e, f_o ≠ 0` then `E+f_e²` and `E+f_o²` are both
   units differing by `f²` — plus `f_ef_o = 0`, which is itself measured and wants its own proof.
2. **Close the descent** (§4): find what the shifted targets satisfy instead.

Neither is addressed here. What this round buys is that layer 3 is no longer "classify the solutions
of a cubic equation over a chain ring" — it is **one statement about the fold's fibres**, plus a
bookkeeping recursion that is already written down.

## 6. Fences

- `[P]`: §1's split and its corollary; §3's `ε(E) = 1` condition, the value of `e₂(\text{all odds})`,
  and the descent identity.
- `[measured]`: §2's dichotomy and `f_ef_o = 0` — **complete censuses at `h = 8, 16`** (all supports
  with `|S| ≥ 3`), and the full known habitat at `h = 32`; §4's counts.
- Not claimed: that the dichotomy is proved, that the descent closes, or that the co-ball law's `⊆`
  direction follows yet. Layer 4 (R634–R636) and the per-prime side are untouched.

**The prize is not proved.**
