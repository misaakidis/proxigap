# PRIZE ROUND 535 — the decomposition: `Bad = (base rung-1 image) ∪ (free-strata values)`; the tower bottoms out where nothing is open, and the mass-constrained base census is verified exactly

**2026-08-25. Analytical + verification.** The census splits cleanly into a part that is an exact
integer and a part that is the residue. The split is by fold-cleanliness, the exact part is a
rung-1 count, and the boundary is now the derived one (B136).

---

## 1. Rung 0, rung 1, and why the tower ends there `[P — identification]`

The **rung is the number of parity checks** the agreement set imposes: agreement `k` gives none,
agreement `k+a` gives `a`.

- **Rung 0** — the incidence matrix is `2×0`, rank `0` by default, so `L ⊆ W_S` *always*:
  correlated agreement holds trivially because `W_S` is everything. Nothing is claimed. **The
  vacuum.**
- **Rung 1** — the matrix is `2×1`, so `rank ≤ 1` is automatic and *every* configuration
  contributes exactly one challenge. The first rung with content, and a **fixed point of the rung
  map** `a ↦ (a+u)/2` (minimal carry `u = 1`). Every rung flows down to it.

By B136's identity, each fold consumes the odd half of the window and passes the even half down;
after `⌈\log_2a⌉` folds the block is exhausted and what remains is **rung 1 with no conditions at
all** — the one place in the problem with no admissibility question, no cancellative branch, and
no residue.

## 2. The base census, mass-constrained `[P; verified exactly]`

At rung 1 the certificate is `e_1(B)`, and with `|B| = M` the reachable ternary vectors are those
of weight `w ≡ M \pmod 2`, `w ≤ \min(M, N/2)`:

> ### `|\{e_1(B) : |B| = M\}| = \sum_{w ≡ M (2),\ w ≤ \min(M,N/2)} \binom{N/2}{w} 2^w`

Verified exactly at `(N,M) = (16,8), (16,6), (16,5)`: measured **3281, 3025, 2256** against
predicted **3281, 3025, 2256**.

**Fence discovered while checking**: at `p = 7681` the same counts measured 2673 and 2497 — a
shortfall of exactly birthday size (`3281²/2p ≈ 700` predicted, 608 observed). **The formula is
the *integral* count; it holds mod `p` only when `p ≫ (\text{count})^2`.** At deployed parameters
that margin is `2^{−54}`, so it holds — but any toy-scale check must use a large prime.

## 3. The decomposition `[P for the pinned half; the free half is the residue]`

By B136, `u = 0` at a level means `A ≡ 1`, so the locator **is** the descendant's and the
certificate descends untouched. Iterating:

> ### **pinned at every level ⟺ coset union ⟺ the certificate is a base rung-1 value.**
> ### `Bad = \underbrace{\{±e_1(B)\}}_{\text{exact, §2}} ∪ \underbrace{\{\text{values from free strata}\}}_{\text{the residue}}`

A configuration may be pinned at level 0 and free deeper — verified with an explicit witness
(`T'' = \{0,1,3,7\} ⊂ μ_{16}` lifted to `μ_{32}`: carry `0` at level 0, carry `4 > a'' = 2` at
level 1). So "pinned" must be read **at every level**; a single clean fold is not enough.

At deployed parameters the pinned part is `2^{128}` configurations collapsing to `2^{101.4}`
values (fibre `2^{26.6}`), and the free part is expected `≈ 1`.

## 4. Fences on the free half `[important]`

- The converse ("admissible ⟹ coset union") is **prime-dependent** (B137): it fails at 97, 193,
  353, 577 and holds at 257, 449, tracking norm divisibility exactly. It is neither definitively
  false nor a vanishing small-prime artifact.
- Every toy-scale measurement of the free half sits in the regime where the Poisson estimate is
  **locally meaningless** (B137's calibration). Observed: 0 where 21 predicted, 32 where 3
  predicted, 16 where 19 predicted.
- Consequently the claim that the free half contributes `≈ 1` value at deployed parameters rests
  on the **asymptotic** regime, and none of our checks can test it.

## Fences

§1 is identification; §2 is proved and verified exactly, with the `p ≫ \text{count}^2` condition
stated; §3's pinned half follows from B136 in one line, and the free half is the standing open
residue. §4 is the honest complement — the dirty-side numbers in this note are estimates whose
local unreliability is B137's subject. **The prize is not proved.**
