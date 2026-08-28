# THE PRIZE — ROUND 640 (2026-08-28, symbolic): THE COUSIN SYSTEM — depth 2 of the decorated tower in closed form; the level-k digest formula (depth is a dial); the branch calculus: degenerate branches restore rung-2 transparency, and the λZ decoration is DERIVED

**Script:** `experiments/r640_cousins.py` (level-k formula 200/200 exact at k = 1, 2; cousin
system ⟺ collision exhaustive at h = 16 + 300 random at h = 32; branch laws 128/128 and 8/8 on
the census). Symbolic round; every hand identity machine-checked. Continues R639's ladder into
the propagation ("Level 2") proof chain.

---

## 1. THE LEVEL-k DIGEST FORMULA [P]

Split `U ⊆ μ_n` by exponent class mod `2^k` into blocks `U_i` at conductor `n/2^k`. Then

> ### `e₃(U) = Σ_{multisets {i,j,l} ⊆ ℤ/2^k} d_M · ζ^{i+j+l}`,  `d_M = e₃(U_i) | e₂(U_i)e₁(U_l) | e₁e₁e₁`

by multiplicity pattern — **the top equation with points replaced by digest blocks.** The
depth-k system is its `2^k` components over `ℤ[ζ_{n/2^k}]`; `k` is a dial: `k = 0` is the ring
statement, `k = 1` is R639's sibling system, `k = κ` is the raw ternary-coordinate problem.
Every campaign worked at some fixed `k`; the propagation chain moves along the dial.

## 2. THE COUSIN SYSTEM (depth 2, mod 2) [P]

Grandchildren `P, Q, R, T` (classes `0, 2, 1, 3` mod 4) at conductor `h/4`, `p = f_P` etc.,
carries `V = e₂(P) + ȳe₂(Q)`, `W = e₂(R) + ȳe₂(T)`. In `𝔽₂[ȳ]/(ȳ^{h/4}+1)`, `e₃(S) ≡ 0` ⟺

> `e₃(P) = ȳ[p·e₂(Q) + p·rt + q·W]`   `ȳe₃(Q) = q·e₂(P)·? — as (Eod): q·e₂(P) + ȳe₃(Q) + p·W + ȳq·rt = 0`
> `e₃(R) = ȳ·r·e₂(T) + r·pq + t·V`   `(Oev): ȳt·e₂(R) + ȳ²e₃(T) + r·V + ȳt·pq = 0`

(the four components of §1 at `k = 2`; double-derived — by iterating the sibling split and by
the class-multiset count — the two agree line by line). **Each grandchild's triple-digest is
bilinear in ALL FOUR subtrees' digests**: siblings talk through carries, cousins through
decorations. The coupling is level-local, not subtree-local — R626's "matching through two
levels", now in closed form.

## 3. THE BRANCH CALCULUS [P + verified on the census]

Case on a thin sibling `B = {b, b'}` (`|B| = 2`; the two both-proper strata with a 2-element
class):

**(0,2)-branch** (`R = ∅`, `T` a pair — stratum I's cherry side): (Ood) and (Oev) COLLAPSE TO
PRODUCTS:

> ### `t·V = 0`  and  `ȳ·e₃(T) = t·p·q`

— **rung-2 transparency returns on degenerate branches.** Products in the chain ring are
valuation demands on whole subtrees: `v(t) + v(V) ≥ h/4`, and `|T| = 2 ⟹ t·p·q = 0 ⟹
v(t)+v(p)+v(q) ≥ h/4`. Verified 8/8 on the census stratum.

**(1,1)-branch** (`R = {r₀}`, `T = {t₀}` singletons — the 256-orbit's side): eliminating
between (Ood) `r·pq = t·V` and (Oev) `r·V = ȳt·pq` gives the SOCLE PIN

> ### `V·(1 + ȳ^{2(t₀−r₀)+1}) = 0` ⟹ `v(V) ≥ h/4 − 1` and `v(p) + v(q) ≥ h/4 − 1`,

and (Eev), (Eod) become the **sibling system with monomial-shifted carries**:

> ### `e₃(P) = ȳ·p·(e₂(Q) + ȳ^{r₀+t₀})`,  `ȳ·e₃(Q) = q·(e₂(P) + ȳ^{1+r₀+t₀})`

— the universal equation's `λZ` decoration (R586–R626), **derived**: the decoration is the
thin branch's own monomial, and the recursion is literally "the same system one conductor
down, carry shifted by what the thin side left behind." Verified 128/128.

## 4. What this proves about the corrected target

The census shapes stop being empirical: at grandchild conductor 8 the (1,1) pin forces
`v(p)+v(q) ≥ 7` — realized by `P` = the full circle (`v = 7`) exactly as the 256-orbit has it —
and stratum I's cube/cherry-web shapes are the `t·V = 0` demands. **The both-proper
classification is now a finite branch tree** (grandchild sizes/parities), each branch a
decorated sibling system one conductor down: the propagation chain's induction step is
explicit. Expansivity, precisely: every thin node converts an equation into a factorization,
and each factorization is a depth demand on an entire subtree — the gain per level is the
monomial shift and the socle pin.

## 5. Open, in order

1. Finish the branch enumeration at `m = 16` (the `|B| > 2` branches: thin side = cube, sibling
   = cherry-web; same calculus, more cases) — would make the five orbits a THEOREM.
2. The both-odd-children exclusion (empty in all censuses; no symbolic proof yet).
3. Conductor-uniformity: the branch calculus's demands scale as `h/4 − O(1)`; show the
   decorated recursion terminates at bounded depth for every conductor — the expansivity lemma.
4. The pincer (R639 §2) inherits all of this: the decorated sibling systems reduce mod 3 too.
