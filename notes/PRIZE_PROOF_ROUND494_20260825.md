# PRIZE ROUND 494 — the depth–weight law: `depth(S) ≤ h − h/2^{v_2(|S|)}`, cancellation costs parity, and "a smooth domain can only collide with itself"

**2026-08-25. Analytical only; elementary throughout — no counting, no statistics.** The paper's
arch is *unique decoding capacity of smooth domains*. This round supplies the arch's elementary
keystone: a depth–weight law for subsets of the domain, proved by the fold in half a page, whose
extremals are the domain's own cosets. It converts the last statistical residue (`D`, the deep
coincidences) into a **classification**, and it is the mechanism behind the separation lemma's
extremals, the engine's deficits, and the strata — one law.

---

## 0. The intuition

For two commitments to collide, their difference must be *deep* — silent in many leading digits.
On a smooth domain, how deep can a `w`-point difference pattern sit? The answer should be governed
by the only structure the domain has — the chain of folds — and the deepest patterns should be the
fold's own fibres. Both turn out to be exactly true, with a one-digit accounting rule doing all
the work.

## 1. The `+1` lemma — cancellation buys one digit, never more `[P]`

Work in `𝔽_2[X]/(X^h−1) = 𝔽_2[u]/(u^h)` (`u = X−1`, `h = 2^κ`; B66: the ideal lattice is a
**chain**, so "depth" `d(S) := v_u(χ_S)` is a single number — the strong antichain is what makes
the law one-dimensional). Split `S` by parity: `χ_S = A(X²) + X·B(X²)`, with level-down depths
`d_e, d_o` (and `v_u(f(X²)) = 2·v_{u'}(f)`, `X` a unit). Then:

- if `2d_e ≠ 2d_o`: `d(S) = \min(2d_e, 2d_o)`;
- if `2d_e = 2d_o = 2d` and the leading digits agree, the even part cancels at `u^{2d}` — **but
  the odd part `X·B(X²) = B(u²) + u·B(u²)` repeats its leading digit at the next position**, so
  the `u^{2d+1}` term survives unconditionally:

> ### `d(S) ≤ 2\min(d_e, d_o) + 1` — **cancellation buys exactly one digit, never more.**

## 2. The depth–weight law `[P — half a page, by the fold]`

> ### **Theorem.** For `∅ ≠ S ⊆ ℤ/h`: `d(S) ≤ h − h/2^{v_2(|S|)}`, and the bound depends on `|S|` **only through its 2-adic valuation**. Equality holds at (unions of) cosets of the 2-adic subgroups — the fold's own fibres.

*Proof by induction on `κ`.* Odd `|S|`: `χ_S(1) = 1`, depth `0` ✓. One parity class: `S` is a
pullback, `d = 2d(S′)`, and the target doubles ✓ (equality propagates through pullbacks). Mixed
parities with `2d_e ≠ 2d_o`: the min is within its child's bound ✓. The `+1` case: it requires
`d_e = d_o` at their maxima, hence `v_2(|S_e|) = v_2(|S_o|) = a` — **and then
`v_2(|S|) ≥ a + 1`**: the target increases by exactly enough,
`2(h/2 − h/2^{a+1}) + 1 ≤ h − h/2^{a+1}` ⟺ `h/2^{a+1} ≥ 1` ✓. ∎

> **Cancellation costs parity.** To gain the extra digit, the two halves must match in 2-adic
> size, which raises `v_2(|S|)` — the law is the conservation ledger of that exchange. Nothing is
> counted; one digit is traded for one bit of size-valuation, level by level.

Checks: `w` odd → depth 0; a pair → `h/2` (antipodal at the extreme); `w = 4` → `h − h/4` (the
coset `{0,2,4,6}` at `h = 8`, depth 6); `w = 6` → `h − h/2 = 4` (only the 2-part matters); the
full domain → `h − 1` (`(1+X)^{h−1}`).

## 3. What it closes

**(a) The deficits are strata — `D` declassified.** The engine's rank deficits require a subset
`I` of movable points with `v(Σ_I s_i)` deep beyond its shells. By the truncated-Sierpiński
isomorphism this is `(1+X)^K \mid χ_I`, i.e. `d(I) ≥ K` — and the law says this **forces
`v_2(|I|)` large, with the extremal `I` a coset = a full cell of some fold level.** A deficit
direction is not an accident to be counted; it is a stratum, and B85 re-books it:
`(a, u) ↦ (a+u)/2^τ`. *The last statistical residue becomes a transition.*

**(b) The separation extremals are cosets.** R493's subtree-packings — the configurations
realizing the separation lemma's log factor — are exactly the law's equality cases.

**(c) The profile law and shell rigidity are corollaries in spirit**: B75's first-order profile
(Pascal row) is the law's leading digit; item 32's shell rigidity is its integer-coefficient
sibling. One statement now stands under all three.

## 4. The arch, stated

> ### **Unique decoding capacity of smooth domains.** On a smooth domain the locator-window code is uniquely decodable modulo exactly two things: the domain's **symmetries** (rotations — grain) and the domain's **quotients** (the fold's cells — strata). *A smooth domain can only collide with itself.*

Mechanism inventory, all elementary, all from smoothness:

| smooth-domain property | what it gives |
|---|---|
| the ideal lattice is a **chain** (strong antichain) | depth is one number; the `+1` lemma closes; no cross terms ever |
| the fold exists (`n = 2^ν`) | the induction's ladder; pullbacks double depth |
| **cancellation costs parity** (§2) | deep relations force 2-power structure — collisions are cosets |
| rotations are the only valuation-neutral units (Kronecker, B60) | the symmetric part of the kernel is grain |
| group vs semigroup (B80) | the two failure modes are the two actions: invertible (grain) and non-invertible (cells) — and the law proves there is no third |

The paper's Part-B introduction can now be: *the depth–weight law + the separation lemma + the
staged engine*, in that order — three elementary statements, each proved by the fold, from which
the census landscape and the answer point follow by the renormalization formula.

## 5. Owed

1. Wire (a) formally into R487/R491: the masking condition's `K = 3·2^{σ_{\min}}` threshold →
   which coset scales are admissible → the re-booking table (mechanical, the law does the work).
2. The count-digit ranks and the `β = 0` cascade (unchanged).
3. The divisibility refinement (weights in `(u^K)` are `2`-power divisible — the McEliece/Ax-type
   statement for the chain) falls out of the same induction; state it as the law's companion when
   writing the paper section.
4. Capstone v2 with §4 as the opening.

## Fences

§§1–2 are proved in full (the induction closes; equality cases as stated). §3(a)'s wiring into the
engine's masking condition is mechanical but not yet written — the *classification* is proved, the
*bookkeeping* is owed. §4 is the arch statement with each row's provenance marked; "no third
failure mode" is the law plus Kronecker, at the linearized level of the engine. **The prize is not
proved.**
