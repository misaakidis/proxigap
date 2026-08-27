# PRIZE ROUND 627 — THE REALIZATION THEOREM, PART I: the exact unit-equation form **`κ₂(f) ≡ τ^v·(σ₃u/u) (mod w^{h−v})`** with the twist `τ = 1+x+x²` (from `σ₃(w) = w·τ`); the coboundary side's digit law (`v(τ^d−1) = 2^{v₂(d)}`: per-term depth `d + \mathrm{lowbit}(d)`); **the complete monomial classification** (`σ₃(f)/f = x^d` ⟺ `d` even and `S` is a translate of a `⟨3⟩`-orbit union — odd `d` impossible by `v₂(3^N−1) = κ`); and the **digit-0 kills of the spurious invariant solutions** (full circle, single classes, single orbits: all fail `κ₂ ≡ 1` at the unit digit) — the theorem is NOT fully proved; the two sides' structures now are

**2026-08-27. Symbolic round on the campaign's single remaining statement.** What is proved is
the realization problem's exact form and its monomial/invariant stratum; the general
digit-matching (non-monomial coboundaries vs carries) remains open and is precisely framed.

---

## 1. The unit equation `[P]`

`σ₃(w) = 1+x³ = w·τ`, `τ := 1+x+x²` (a unit). Writing `f = w^v·u` in the chain ring, the
collision equation `σ₃(f) = f·κ₂(f)` cancels `w^v` against its annihilator:

> ### `κ₂(f) ≡ τ^v·\dfrac{σ₃(u)}{u} \pmod{w^{h−v}}` — **the carry equals the `τ^v`-twisted `σ₃`-coboundary of the unit part, to depth `h−v`.** The realization theorem is the classification of this matching.

## 2. The coboundary side's digits `[P]`

`τ − 1 = xw`, so `τ^d − 1 = Σ_{j≥1} C(d,j)(xw)^j` and **`v(τ^d − 1) = 2^{v₂(d)}`** (Lucas: the
lowest set bit). Hence for `u = Σ α_d w^d`: `σ₃(u) − u = Σ α_d w^d(τ^d−1)` with per-term depth
`d + \mathrm{lowbit}(d)` — the coboundary's digit at depth `D` is an explicit `𝔽₂`-form in the
`α_d` over the fiber `\{d = D − 2^i : v₂(d) = i\}`. The multiplicative side is fully graded.

## 3. The monomial classification `[P]`

`σ₃(f)/f = x^d` ⟺ `3S = S + d`. **Odd `d` is impossible**: iterating to the order `N` of `3`
gives `d·(3^N−1)/2 ≡ 0 (mod h)`, and `v₂(3^{2^{κ−2}}−1) = κ` makes `(3^N−1)/2` exactly
`2^{κ−1}·\text{odd}` — forcing `d` even. For even `d`, conjugating by the translation `c` with
`2c = d` gives `3T = T`:

> ### monomial-ratio supports are exactly the **translates of `⟨3⟩`-orbit unions**. The orbit lattice of `⟨3⟩` on `ℤ/2^κ` is tiny: `\{0\}`, `\{h/2\}`, and **two orbits per 2-adic shell** (since `(ℤ/2^κ)^× = ⟨−1⟩×⟨3⟩`); balls are the full-shell unions — the co-ball law's habitat — while half-shell unions are the **spurious** monomial solutions the carry side must kill.

## 4. The invariant stratum, killed at digit 0 `[P]`

For `σ₃`-invariant `f` (`d = 0`), the equation reads `f(1 + κ₂(f)) = 0`, i.e.
**`κ₂(f) ≡ 1 (mod w^{h−v})` — the carry must be a deep one.** At the unit digit
(`ε(κ₂) = ε(γ₂) + ε(σ₂)`):

- the **full circle**: `κ₂(Z) = Z_e`, `ε = 0` ✗ (re-deriving that the full circle is no
  collision — its counts are odd);
- a **single full class**: `σ₂ = 0` (balls square to zero), `ε(γ₂) = 0` ✗;
- a **single half-shell orbit** (`κ ≥ 4`): both `ε`-terms even ✗ — **the spurious monomial
  solutions of §3 die at the unit digit of the carry** (the `κ = 3` residual cases are
  sub-mass-3 noise).

## 5. Status of the theorem `[honest]`

Proved: the exact realization form (§1), both sides' digit structures (§2 quadratic side via
the established carry split), the monomial stratum's complete classification (§3), and its
spurious members' digit-0 kill (§4). **Open**: the general matching — non-monomial coboundaries
against carries, where the ball-up-to-one-cherry conclusion and the odd second digit must come
from the digit-by-digit comparison of §2's graded fibers with the carry's ball-graded digits;
this contains (EXH) and the value unification and is *the* remaining mathematics. The
established filters apply (any proof must be `⟨3⟩`-equivariant; parity shadows collapse — §4's
digit-0 kills are the last free ones; deeper strata will need the second digit, per the source
principle). Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**
