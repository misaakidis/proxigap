# THE PRIZE — ROUND 105: the exceptional set closed at `n=16`, its interference structure, and an unconditional density theorem
**2026-08-16.** Asked how the exceptional vectors relate and interfere, whether congruences bite,
and whether the product of magnitudes over conjugates can be computed. That product **is** the
norm — and computing it closes the exceptional set completely at `n = 16` and yields the first
unconditional density bound on it.

> **A. THE PRODUCT OF MAGNITUDES IS THE NORM, AND IT CLOSES `Exc`.** `∏_c|σ_c(β_d)| = |N(β_d)| =
> |Res(x^{n/2}+1, f_d)|` — a rational integer. So:
>
> > **`p` is exceptional ⟺ `p ≡ 1 (mod n)` and `p` divides `N(β_d)` for some ternary `d`.**
>
> At `n = 16` there are only `3^8 = 6561` norms. Computing all of them exactly:
>
> > **the exceptional primes are exactly `{17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881}` —
> > eleven of them, largest 881.**
>
> **R85's independent scan found exactly 11 exceptional among 9,761 primes tested to `10^6`, largest
> 881.** Two completely different computations, exact agreement. **The exceptional set at `n=16` is
> now closed, finite, and explicitly listed.**
>
> **B. THE INTERFERENCE STRUCTURE.** `f_d(α)=0 ⟹ αf_d(α)=0`, and `x·f_d(x) mod (x^{h}+1)` is the
> **signed cyclic shift** `(−d_{h−1}, d_0, …, d_{h−2})` — still ternary. So **`Exc` is closed under
> multiplication by `α`**, i.e. it is a union of orbits of size dividing `n`. Verified:
>
> | `(n,p)` | `\|Exc\|` | orbits |
> |---|---|---|
> | (16,193) | 32 | **2 × 16** |
> | (16,577) | 16 | **1 × 16** |
> | (32,41281) | 1,152 | **36 × 32** |
>
> **C. THE NORMS OBEY R98's BOUND, TIGHTLY.** `|N(β_d)| ≤ b^{h/2}` verified for all 6,561, and
> **attained exactly** at `b = 1, 2, 3, 7` (`1, 16, 81, 2401`).
>
> **D. THEOREM 105 (unconditional density).** `|N(β_d)| ≤ b^{n/4} ≤ 2^{448}` at `n=256`, and an
> integer below `2^{448}` has **at most one** prime factor `≥ 2^{254}` (two would exceed `2^{508}`).
> So each of the `3^{128} = 2^{202.88}` ternary vectors contributes at most one exceptional prime
> there, against `≈ 2^{239.5}` primes `≡ 1 mod 256` in the range:
>
> > **at most `2^{−36.7}` of the admissible primes near `2^{255}` are exceptional.**
>
> **That is precisely the KAM-shaped statement R91 §3 asked for** — *"not 'none exist' but 'they
> have density `≤ …`'"* — and it is unconditional.

---

## 1. Congruences, and why the set is finite

Two congruence conditions pin `Exc` completely:

1. **`p ≡ 1 (mod n)`** — forced by `μ_n ⊆ 𝔽_p^×`, i.e. by the smooth domain.
2. **`p ∣ N(β_d)`** for some nonzero ternary `d` — because `β_d ∈ 𝔭` and `N(𝔭) = p`.

`β_d ≠ 0` always (the `ζ^i`, `i < φ(n)`, are a `ℤ`-basis), so every norm is a nonzero integer and
the divisibility is a genuine constraint. **The exceptional set is therefore the prime-factor set of
a finite explicit list of integers** — `3^{n/2}` of them, each bounded by `b^{n/4}`.

At `n = 16` that list is short enough to compute outright, and it closes:

| `b` | `#d` | `max\|N\|` | AM–GM bound `b^4` | tight? |
|---|---|---|---|---|
| 1 | 16 | 1 | 1 | **yes** |
| 2 | 112 | 16 | 16 | **yes** |
| 3 | 448 | 81 | 81 | **yes** |
| 4 | 1,120 | 196 | 256 | no |
| 7 | 1,024 | 2,401 | 2,401 | **yes** |
| 8 | 256 | 2,176 | 4,096 | no |

## 2. How they interfere

`Exc` is not a scattered set: it is a **module-like object**, closed under multiplication by `α`
(the signed cyclic shift). Combined with R98's Theorem 98.2 (`m ≤ 1` — each `d` lies in at most one
prime above `p`) this gives the full picture:

> **Within one prime, `Exc` is a union of full `α`-orbits of size `n`; across primes, no vector is
> shared.** The exceptional vectors interfere *constructively within an orbit* (they are the same
> object rotated) and **not at all between primes**.

That is why the counts observed are always exact multiples of `n` (32, 16, 1152 = 2·16, 1·16,
36·32) — a check that had gone unexplained since R84.

## 3. Theorem 105, and what it is worth

**Proof.** Let `P` be exceptional with `2^{254} ≤ p ≤ 2^{256}`. Then `p ∣ N(β_d)` for some nonzero
ternary `d`, and `|N(β_d)| ≤ ‖d‖_0^{n/4} ≤ 128^{64} = 2^{448}` by R98's Theorem 98.1. Since
`(2^{254})² = 2^{508} > 2^{448}`, that norm has at most one prime factor in the range. Hence the
exceptional primes in `[2^{254}, 2^{256}]` inject into the `3^{128}` ternary vectors, giving at most
`2^{202.88}` of them, against `≈ 2^{239.5}` primes `≡ 1 mod 256`. ∎

**What it gives.** The first **unconditional** statement about the exceptional set at prize scale.
It makes *"the ternary criterion holds for almost all admissible `p`"* a theorem, with an explicit
density `2^{−36.7}`.

**What it does not give.** The prize fixes **one** prime. A density bound says nothing about a fixed
instance — a `2^{−36.7}`-density set can certainly contain the prime you care about. So the residue
is exactly:

> **a single certificate for the deployed `p`** — which is R97's lattice proposal (BKZ on `L_p`,
> reaching the binding row `b ≈ 64`) or R104's exponential-sum bound (`max_{m≤22}|K(mw)| ≤ 39`).

**The shape of the remaining work is now**: *theorem for almost all `p`* (done, here) **+**
*certificate for the specific `p`* (open, and finite).

## 4. Fences

§A's `n=16` closure is an exhaustive exact computation over all `3^8` vectors, cross-checked against
R85's independent scan of 9,761 primes — the agreement (11 primes, largest 881) is strong evidence
both are right, but the norms were computed with `sympy`'s resultant and I did not verify them by a
second method. §B's orbit closure is proved (one line) and verified at three cells. §D is proved and
elementary; its prime-counting figure `2^{239.5}` uses `X/(256 ln X)` rather than `X/(φ(256) ln X)`,
which **understates** the prime count and therefore **overstates** the density — the bound is
conservative in the safe direction. The theorem concerns the *ternary criterion*, hence the attack
side; **the safety side is untouched, and the prize is not proved.**
