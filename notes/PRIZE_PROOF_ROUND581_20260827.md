# PRIZE ROUND 581 — THE HORIZON FOLD, ON THE WORD: halving the sign word gives `T(W) = T(W_even) + ζ·T(W_odd)`, and a two-line induction proves the trace is NEVER ZERO and the map word↦trace is INJECTIVE — unique decoding at the horizon, with no machinery. The same split sends rung 2 to a product (one line) and rung 3 to exactly B172's coupled pair

**2026-08-27. Horizon route, R573–R580 continued; requested frame: stay in the horizon fold,
recursively, and do not reach past it.** Every earlier attempt in this arc folded the
*configuration*; this round folds the **word**, and the recursion closes immediately. The proof
uses nothing but the halving of the sign word and the fact that `{1, ζ}` is a basis over the
smaller ring — no Newton, no defects, no valuations, no Lucas, no matchings. Also banked: a
refutation of the previous round's disjoint-products reduction. Verification:
`experiments/r581_word_split.py`, `r581_disjoint_refuted.py`.

---

## 1. The fold, performed on the word `[P]`

At the horizon a configuration is a sign word: `z_c = ε_c ζ^c`, `ε_c = ±1`, `c < h` (R579 §4).
Its trace is `T(W) = Σ_{c<h} ε_c ζ^c`. Split `W` by the parity of `c`; since `ζ² = ζ_h`, each half
is a horizon word **one level down**, and

> ### `T(W) = T(W_even) + ζ · T(W_odd)`

with `{1, ζ}` a basis of `ℤ[ζ_n]` over `ℤ[ζ_h]`, so the two components are determined separately.
*That is the fold: halve the word, land on the smaller circle.*

## 2. The theorem `[P; two lines]`

> ### **(a) `T(W) ≠ 0`.  (b) `W ↦ T(W)` is injective.**

**Proof.** Induction on the level. *Base*: a one-letter word has trace `±1`; both hold. *Step*:
write `T(W) = T(W_even) + ζ·T(W_odd)`. For (a): if `T(W) = 0` both components vanish, contradicting
the hypothesis. For (b): if `T(W) = T(W′)` the components agree, so by induction each half-word
agrees, hence `W = W′`. ∎

> ### **Unique decoding on the smooth domain, at the horizon: the readout determines the word and is never silent, at every level of the tower.**

## 3. The same split at every rung `[P; verified h = 4, 8, 16, zero mismatches]`

`F(t) = F_A(t)·F_B(ζt)` where `A = W_even`, `B = W_odd`, giving

```
rung 1 :  e₁(U) = e₁(A) + ζ·e₁(B)
rung 2 :  e₂(U) = [e₂(A) + ζₕe₂(B)] + ζ·[e₁(A)·e₁(B)]
rung 3 :  e₃(U) = [e₃(A) + ζₕe₁(A)e₂(B)] + ζ·[e₂(A)e₁(B) + ζₕe₃(B)]
```

Each bracket must vanish on its own. Hence:

- **rung 1** splits into two *independent* copies of the level below — §2.
- **rung 2**: the `ζ`-bracket is `e₁(A)·e₁(B)`, a product of two nonzero elements of a domain.
  **`e₂(U) ≠ 0`, in one line**, with no teleport and no computation.
- **rung 3**: the brackets give the coupled pair
  > ### `e₃(A) = −ζₕ·e₁(A)e₂(B)` and `e₃(B) = −ζₕ⁻¹·e₂(A)e₁(B)` — **exactly B172's two congruences.**

So the campaign's terminal system *is* the rung-3 bracket pair of this recursion, and B172's
measured law ("individually satisfiable, jointly never") is precisely the statement that would let
the recursion close there. The split stops separating the halves at rung 3 and starts coupling
them — that is where the residue lives, structurally, not by accident of route.

## 4. Correction owned: the disjoint-products reduction is FALSE `[REFUTED]`

R580's exchange proposed reducing rung `j` to "the `j`-fold products are pair-free", which would
recurse locally. It fails at the smallest example:

> ### `U = {0,1,2,3}` on the 8-point circle is pair-free, yet `A = {0,1}` and `B = {2,3}` are disjoint with **opposite products** (address sums 1 and 5, differing by `h = 4`).

And it is not an edge case: of 1,792 pair-free configurations at `n = 16`, the 3-fold products are
pair-free in **0**; at `n = 8, j = 2`, in **0** of 16. The error was replacing the *global* matching
condition (all `C(m,j)` products pair off) by a *local* one (no opposite pair exists) because the
local one recurses. It is the third claim of that shape refuted in this arc (R574 §6, R576 §2,
here) and the failure mode is identical each time.

## 5. Fences — what §2 does and does not prove

§1 and §3's identities are exact and verified at three levels. §2 is a complete proof of the stated
theorem. **Its scope is rung 1**: the trace determines the word and never vanishes. The campaign's
rigidity assertion `e_j(U) ≠ 0` for higher `j` is a *different* statement and is **not** covered —
§3 disposes of rung 2 and reaches, but does not close, rung 3. Everything here is at the
**horizon**; interior masses are untouched by this argument.

**The prize is not proved.**

## 6. Next

**(a)** the rung-2 one-liner of §3 deserves checking against B152's teleport — if they agree, the
teleport is this recursion at one level; **(b)** whether the bracket recursion extends to rungs
`j ≥ 4` in the same shape (each rung a polynomial in lower rungs of the two halves); **(c)** the
rung-3 coupled pair is B172 — so the recursion gives a second, independent derivation of the
terminal system, and any proof of B172 closes this recursion too.
