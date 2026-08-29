# THE PRIZE — ROUND 662 (2026-08-28): **THE MECHANISM OF THE GAUSSIAN SPLIT** — `i` is a digit shift, a pair's depth is the lowbit of its gap, `(1+i)` is `√2`, and the fold turns `i`-invariance into a perfect square

**Script:** `experiments/r662_mechanism.py` (assert-driven, `h = 16 … 128`). Explains, from the
Boolean and 2-adic sides, *why* the Gaussian/non-Gaussian dichotomy of R658/R661 exists at all.

---

## 1. THE BOOLEAN SIDE: `i` IS A DIGIT SHIFT `[P + verified]`

`h/2` is a 2-power, so `x^{h/2} = (1+w)^{h/2} = 1 + w^{h/2}`:

> ### Multiplying by `i` is **adding `w^{h/2}` times**. `i` is not a rotation but a *nilpotent nudge one deep digit down*: `(τ−1)² = w^h = 0`.

## 2. A PAIR'S DEPTH IS THE LOWBIT OF ITS GAP `[P + verified for every (h,u,gap)]`

`x^u + x^v = x^u(1 + (1+w)^d)`, `d = v−u`, and by Lucas the lowest surviving term is `w^{lowbit(d)}`:

> ### `v(x^u + x^v) = lowbit(gap)`, ranging over `1, 2, 4, …, h/2` — and the maximum `h/2` is attained **only** at `gap = h/2`.

> ### **A Gaussian pair is the unique deepest pair in the ANF filtration.** Every other pair sits at depth `≤ h/4`.

The coset is deeper still (`v(e₁(H_i)) = h−n ≥ 3h/4`), so **the pair alone sets the depth of `S`**:
`v(e₁(S)) = lowbit(gap)`. And the fold is truncation at `h/2` (`ker π = I = (w^{h/2})`). Hence

> ### `π(e₁(S)) = 0 ⟺ lowbit(gap) = h/2 ⟺ the pair is Gaussian.`

The dichotomy is literally *"is the configuration deep enough to fall below the fold's horizon."*

## 3. THE 2-ADIC SIDE: `(1+i)` IS `√2` `[P]`

In `ℤ[ζ_{2h}]`, `𝔮 = (1−ζ)` is the unique prime over 2, totally ramified with `v_𝔮(2) = h`. Since
`(1+i)² = 2i`,

> ### `v_𝔮(1+i) = h/2` — exactly **half way to 2**.

A Gaussian pair is `x^u(1+x^{h/2}) = x^u(1+i)`: a configuration carrying **exactly one factor of
`√2`**. So "deepest possible pair" (Boolean) and "one factor of `(1+i)`" (2-adic) are the **same
statement**, under `w ↔ 𝔮`.

## 4. WHY `a' = 0` IS A WINDFALL — IT IS FROBENIUS `[P + verified]`

The payoff is not that a term vanishes. Gaussian means every fibre of `S` is **doubly covered**, so
under the fold the whole configuration becomes a **perfect square**: `π(e₂) = e₁(S₂)² = c²`
`[verified: all odd ANF digits vanish, h = 32, 64, 128]`. That one fact does everything:

- squares carry **only even ANF digits**, so their span is confined to half the digits;
- the rows factor — `x^t(x^{2t}+c²) = x^t(x^t+c)²`, monomial times square;
- the parity split **decouples** (no odd digits in `b'` to mix the halves).

2-adically it is the same: `(1+i)² ~ 2`, so one factor of `√2` squares up into 2-divisibility — and
mod 2 that **is** Frobenius.

> ### **The fold converts `i`-invariance into a perfect square.**

## 5. THE TWO CASES ARE HARD IN OPPOSITE WAYS

| | Gaussian | non-Gaussian |
|---|---|---|
| depth of `S` | `h/2` — maximal | `≤ h/4` |
| upstairs | invisible to `ε` and every shallow digit; the whole rotation orbit sums to **zero** from the origin (R659) | shallow, so usually `ε(F)=1` and it dies at level 0 |
| downstairs | a **perfect square** — rows trapped in a subgroup | not a square; the quadratic term survives, nothing confined |

**Gaussian: maximum camouflage upstairs, maximum rigidity downstairs** — and that rigidity is exactly
what R661's proof exploits (the rows cannot leave `nℤ`, so the coefficient at `x^{n/2}` escapes).
**Non-Gaussian: visible upstairs, structureless downstairs** — when `ε` catches them it is over at
once; when `ε` misses, by accident rather than by structure, there is nothing left to grip. Those
are the 2 / 8 / 22 still open at `h = 32 / 64 / 128`.

> ### In one line: **the fold's horizon sits at depth `h/2`, `lowbit(gap)` is the pair's depth, and `(1+i)` is the element sitting exactly on that horizon.** Gaussian means the pair sits *on* the horizon; everything else follows.

## 6. STATUS

Explanatory round: no new kill, no new coverage. It supplies the *reason* behind R658's normal form
and R661's theorem, and predicts where the remaining work is — the non-Gaussian residue is hard
precisely because it is generic, so it will not yield to a structural certificate of the R661 kind.

**Safety(3) is not proved; the prize is not proved.**
