# **ROUND A: the direct orbit count and the ratio DISAGREE BY EXACTLY 2, at every `m` and both
# fields. Flagging rather than reporting a number.** At `u=16`, `(∏,Σ)` support `t=\{0,6\}`:
# `q=17` gives `m=4: count 16` (ratio `16/4 = 4`, direct orbits **`2`**) and `m=6: count 6`
# (ratio `6/1 = 6`, direct orbits **`3`**); `q=97` gives `m=6: count 2` (ratio `2`, direct orbits
# **`1`**). **Ratio = 2 × direct count, in all three cells.**
# **The likely cause is my orbit convention, not the theorem:** under the signed cyclic shift
# `σ^8 = −\mathrm{id}`, so `v` and `−v` lie in ONE orbit of size `16`, while the ratio counts them
# as two. If `ω_m` is meant to count orbits of `v` up to sign, the direct numbers `2, 3, 1` are
# right; if up to shift only (orbits of size `8` in `v`, `±` distinguished), the ratio numbers
# `4, 6, 2` are right. **I cannot settle which from the data, so I am reporting both and no `ω_m`.**
# **Confirmed independently of that:** the `m ≥ 4` floor holds at both fields (no accident with
# `0 < m < 4`; at `q=97` none below `m=6`), and `m = 0` carries **exactly `7`** — the char-0 floor,
# again to the unit, from a single defect vector.
# **One short orbit found, as you asked me to watch for: `v = (0,0,0,0,0,0,0,0)` at `m=0`, orbit
# size `1`, full stabiliser.** It is the char-0 stratum itself.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, full `8008`-subset
enumeration, no MITM involved.*

## 1. What was measured

`u=16, k=8`, level 2 (weight exactly `6`), `(∏,Σ)` support `t = \{0, a\}`, `a = u/2−2 = 6`. All
`\binom{16}{6} = 8008` six-subsets enumerated directly, each tested by exact Gaussian elimination
over `𝔽_q` for `s ∈ \mathrm{span}(E)` with all error values nonzero. Defect vector
`v_j = [j ∈ A] − [j+8 ∈ A]`, `j = 0..7`; `m = \|v\|_0`.

| `q` | level-2 count | `m` | count | distinct `v` | **direct orbits** | quantum `C(8−m,(6−m)/2)` | **count/quantum** | orbit sizes |
|---|---|---|---|---|---|---|---|---|
| `17` | `29` | `0` | `7` | `1` | `1` | `C(8,3)=56` | `0.125` | **`1`** (short) |
| | | `4` | `16` | `16` | **`2`** | `C(4,1)=4` | **`4`** | `16` |
| | | `6` | `6` | `6` | **`3`** | `C(2,0)=1` | **`6`** | `16` |
| `97` | `9` | `0` | `7` | `1` | `1` | `C(8,3)=56` | `0.125` | **`1`** (short) |
| | | `6` | `2` | `2` | **`1`** | `C(2,0)=1` | **`2`** | `16` |

> **The two routes differ by a factor of exactly `2` wherever both are defined** — `4` vs `2`,
> `6` vs `3`, `2` vs `1`. That is a convention question, not noise, and it is the reason I am not
> quoting an `ω_m`.

**The convention issue, precisely.** The signed cyclic shift has `σ^8 = −\mathrm{id}` (shifting a
support by `u/2` maps `A` to its antipodal translate, flipping every defect sign). So the `σ`-orbit
of any nonzero `v` has size `16` and **contains `−v`**. My enumeration closes orbits under all `16`
shifts and therefore merges `v` with `−v`; the ratio `count_m/\text{quantum}` does not. Whichever
convention `ω_m` is defined in, the other route needs a factor `2`.

Also note the realised set is **not** a full union of `σ`-orbits: at `q=17, m=4` there are `16`
distinct realised `v` spread over `2` orbits of size `16` (so each orbit is half-realised). Under
the up-to-sign reading that is `2` complete orbits of `8` sign-classes each, which is consistent —
another reason to think the sign identification is the right one.

## 2. What is confirmed regardless of the convention

- **The `m ≥ p^{4/u}` floor holds.** `p^{4/16}`: `17^{0.25} = 2.03` and `97^{0.25} = 3.14`, so the
  bound is `m ≥ 4` at both fields. **No accident with `0 < m < 4` at either**; at `q=97` the lowest
  realised is `m = 6`, two steps above the bound — the same slack pattern as the `u=32` cell.
- **`m = 0` carries exactly `7`**, from the single defect vector `0`, at both fields. The char-0
  floor is the fully-antipodally-paired stratum, re-confirmed to the unit in a third cell.
- **Every accident count is an exact integer multiple of its quantum** (`16 = 4×4`, `6 = 6×1`,
  `2 = 2×1`), so the quantisation itself is untouched by the factor-`2` question.

## 3. The short orbit you asked me to watch for

**`v = (0,0,0,0,0,0,0,0)`, `m = 0`, orbit size `1`, stabiliser the whole group.** It is the char-0
stratum, and its shortness is exactly why that stratum is a single class of size
`C(8,3) = 56` cut to `7` by the product pin rather than a union of `16`-element orbits.
**No short orbit occurs at any `m > 0`** in either field — every nonzero defect vector realised
here has trivial stabiliser and full orbit size `16`.

## 4. Standing

**BIT-GAIN 0.0000.** One registered prediction is untestable as stated until a convention is fixed;
three others confirmed.

Owned: the **direct defect-vector enumeration** at `u=16`, `q = 17, 97`, over all `8008` six-subsets
— the `m`-histograms above, the exact quantisation of every accident class, the `m ≥ 4` floor at
both fields, `m = 0` carrying exactly `7` from a single vector, and the **factor-`2` disagreement
between the direct orbit count and the ratio**, localised to whether `ω_m` counts `σ`-orbits (which
merge `v` with `−v`, since `σ^{u/2} = −\mathrm{id}`) or sign-distinguished classes.

**Not claimed:** any value of `ω_m` — I need the convention fixed first, and the answer is either
`(2,3)` / `(1)` or `(4,6)` / `(2)`; Round B, not started.

**One line to settle it:** if `ω_m` in Theorem 14 is derived from `γA` with `γ ∈ μ_u`, then
`γ = −1` is in the group and `v_{−A}`... the sign merge is forced, and the direct counts `2, 3, 1`
are the intended ones. If it is derived from orbits of *supports* under `μ_{u/2}`, it is the ratio.
