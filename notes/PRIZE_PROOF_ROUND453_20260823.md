# PRIZE ROUND 453 — the safety half's direction is inverted, and the census drift decides the answer point

**2026-08-23. Analytical.** Attempting to complete the safety half symbolically produced a
structural correction and a quantitative alarm, both of which change what must be proved.
Everything below is parametric; the instance appears only in §7.

---

## 1. The exact safety identity `[P]`

For a binomial line the bad set *is* the certificate's image (items 7, 26), so with
`ℱ_j = {T : e_j(T) = 0, |T| = m}`:

> ### `|Bad| = |{e_{j+1}(T) : T ∈ ℱ_j}| = \dfrac{|ℱ_j|}{⟨\text{fibre}⟩}` — exactly.

Safety at a radius is `|Bad| ≤ ε^*|𝔽|`. Since the family count is what it is, **an upper bound on
the image is equivalent to a lower bound on the average fibre of `cert`.**

## 2. The direction correction `[P]` — binding is the wrong target

Equivariance (item 27) gives every free orbit a fibre of exactly `g = gcd(j+1, n)`: the `n`
rotations of `T` produce only `n/g` distinct certificates. If the collision law held in its
"binding" form — *fibres are exactly the symmetry orbits* — then

> `|Bad| = |ℱ_j| / g` **exactly**, with no slack whatever.

So binding is not a safety statement: it is an **exact evaluation**, and if `|ℱ_j|/g` exceeds the
allowance it is an **attack**. Safety at the answer point therefore requires the opposite of
binding — *collisions beyond the symmetries must be abundant, and abundant at a specific rate.*
This inverts the target of items 68/M4 as previously stated: what must be proved is not
collision-resistance but **collision abundance** (equivalently, that the certificate's fibres are
large — the "image collapse" horn of item 31, which is the horn that actually carries the census).

*Mechanism for abundance, where it is understood:* on the antipodal stratum `j+1` is even and
`E_T ∈ 𝔽[z²]`, so `cert(T) = ±e_{(j+1)/2}(π T)` — **the certificate factors through the fold**, and
all configurations with the same folded image collide. That is a genuine, structural source of
large fibres; the open question is whether it (and its higher-stratum analogues) supplies *enough*.

## 3. The collapse decomposition `[P + M]`

Write `X = ` crystal `= C(h, m/2)` (the antipodal stratum, item 49) and
`⟨fibre⟩ = g·μ` with `μ` the excess collapse. Then identically

> `\log_2\frac{|Bad|}{X} = \log_2\frac{|ℱ_j|}{X} − \log_2 g − \log_2 μ`.

Exhaustive exact measurement at the middle pencil, **2-power orders only**:

| `n` | `|ℱ_j|` | `|Bad|` | `X` | `|ℱ|/X` | `|Bad|/X` | `⟨fibre⟩` | `g` | `μ` |
|---|---|---|---|---|---|---|---|---|
| 16 | 392 | 36 | 56 | `2^{2.81}` | `2^{−0.64}` | 10.89 | 4 | `2^{1.45}` |
| 32 | 723,280 | 15,900 | 11,440 | `2^{5.98}` | `2^{+0.48}` | 45.49 | 8 | `2^{2.51}` |

Per doubling: **family `+3.18` bits, `g` `+1.00`, `μ` `+1.06`, hence the image `+1.11` bits over
the crystal.** The family outruns the collapse, and the residue lands on the census.

## 4. The alarm `[M, two clean points]`

The chain has been carrying "the measured maximum tracks the crystal with **no trend**" (from
`−0.21, −0.49, −0.18, +0.61, +0.13, +0.475` bits at `n = 12…32`). **Four of those six orders are
not powers of two**, and working rule R1 — proved as a theorem in item 32 — says non-2-power
orders are *different problems*, not small ones. Restricted to 2-powers there are exactly **two**
data points, and they do not look flat: `−0.64 → +0.48` at the middle pencil (`−0.49 → +0.475`
taking the max over pencils). Extrapolating the drift linearly in bits:

| `n` | crystal | image (extrapolated) |
|---|---|---|
| 64 | `2^{29.08}` | `2^{30.7}` |
| 128 | `2^{60.62}` | `2^{63.3}` |
| 256 | `2^{124.15}` | `2^{128.0}` |

**Against an allowance of `2^{A}` with `A ≈ 127` this is over budget.** Two points cannot
establish a trend — but they equally cannot establish flatness, and the previous flatness reading
rests on orders R1 forbids. *The margin the program has been quoting (≈2.4–2.85 bits) is the
crystal-vs-allowance gap; the drift, if real, consumes it by `n = 256`.*

## 5. The consequence, parametrically `[P]`

The identity of §1 makes this a **dichotomy, not a doubt**:

> Either the excess collapse `μ` grows at the family's rate — in which case the image stays at
> crystal scale and the answer point is rung 2 — **or** it does not, in which case the binomial
> line at rung 2 is an **explicit unconditional attack** (its image is the exact bad count), and
> `δ^*` sits at a **higher rung**, where the census is far smaller.

The next rungs are comfortable: cell-closure at height `b` makes the rung-`2^b` census a
level-`b` object, i.e. `C(n/2^b, m/2^b)`-scale, which falls by roughly a square root per level —
so a failure at rung 2 does not threaten the architecture, it **moves the answer one or two grid
points**. The two-sidedness then needs the intermediate rung attacked (the O3 item), which is
exactly why that item is load-bearing rather than peripheral.

## 6. What analysis says, and where it stops `[P / O]`

- **Exact recursion, `t ≤ 1`** (item 49): `Ξ_0 = C(h, m/2)`, and
  `Ξ_1 = |ℱ^{(n/2)}_{(j−1)/2}|·4C(h − m/2 + 1, 2)`; the middle pencil descends to the middle
  pencil (`(j^*−1)/2 = j^*(n/2)`), so this is a genuine self-recursion. Its ratio to the crystal
  is `ρ_{n/2}·\frac{X(n/2)}{X(n)}·4C(h−m/2+1,2)` — the crystal ratio `X(n/2)/X(n)` is
  *exponentially small*, so **the descent stratum becomes negligible for large `n`**: at `n = 32`
  it is `6.2×` the crystal, at `n = 64` already `≈0.8×`.
- **The mass sits at `t = 2, 3`** (measured), i.e. in the strata whose condition is one linear
  relation on a level-down window (item 49). Those are populated not at random but by *nested
  vanishing* — the window's entries vanishing individually — which is the same problem one level
  down at a **higher rung**. So the family asymptotics is a saddle over `t` of
  `C(h,2t)2^{2t}·F_t(n/2)`, with `F_t` the level-down count for `t` consecutive vanishings.
- **Heuristics are worthless here** (and this is item 15 again): treating `e_j(T) = 0` as `h`
  random integer balances predicts an empty family, whereas the antipodal stratum alone is
  `2^{Θ(n)}`. Only the structural recursion can produce the constant.
- **What is missing analytically is exactly `F_t`** — the level-down counts for consecutive
  vanishings, i.e. the higher-rung families. That is the same object the rate menu needs (C8's
  bracket) and the same object the intermediate-rung attack needs. **One asymptotic closes three
  open items.**

## 7. The instance (parameters only here)

At `n = 256`, `ρ = 1/2`, rung 2, `Q ≈ 255`, `E = 128` (`A ≈ 127`):

- crystal `C(128, 63) = 2^{124.15}`, allowance `2^{127}` — the quoted `2.85`-bit margin;
- the drift extrapolation gives image `≈ 2^{128.0}`, i.e. **over by ≈1 bit**;
- if that holds, the rung-2 binomial line is an unconditional attack and `δ^* ≤ (n−κ−3)/n`;
- the fallback rungs are safe by a wide margin: rung 4's cell-closed census is
  `C(64,31) = 2^{60.6}` and its ladder `3^{32}/2 = 2^{49.7}`, both far under `2^{127}`. So the
  answer at the instance is one of **three adjacent grid points**, `(n−κ−2)/n`, `(n−κ−3)/n`,
  `(n−κ−4)/n`, decided by (a) the drift and (b) the rung-3 attack.
- **Unaffected**: Theorem A (the rung-1 attack) is unconditional and stands; the deployed-length
  reading of `PRIZE_STATUS_20260823.md` is unchanged in kind (it runs at high dyadic rungs, where
  the census is small), though its bracket top must be re-derived with the corrected census.

**The decisive computation** is the middle-pencil image at `n = 64` — infeasible by brute force
(`C(64,30) ≈ 6·10^{17}`) but plausibly reachable by enumerating strata with the digit cascade as
a pruner (the horizon condition of item 68a kills most sign patterns before any arithmetic).

## Fences

§1–§2 are proved identities and change the target of the safety half. §3's numbers are exhaustive
and exact. §4 is an alarm on two clean points — *not* a refutation, and explicitly not a claim
that the answer point is wrong; it is the retirement of a flatness reading that rested on
R1-forbidden orders. §5–§6 are parametric consequences. **The prize is not proved, and the answer
point at the instance is now bracketed rather than pinned.**
