# PRIZE ROUND 454 — parity decoupling, the census recursion, and why an odd rung is the easy case

**2026-08-23. Analytical.** Continues R453's named target `F_r` (level-down counts for `r`
consecutive vanishings). Three proved structural results, one asymptotic model checked against
data, and a consequence that makes the proof *easier* rather than harder. Parametric throughout;
the instance is confined to §6.

---

## 1. Parity decoupling `[P]`

Split the carry word into polyphase components, `D_U(z) = D_e(z²) + z·D_o(z²)` (item 56's `A, B`).
With `G(y) = ∏_{b∈P̄}(1 − by)` the folded paired part:

> ### `E_T(z) = G(z²)·[D_e(z²) + z·D_o(z²)]`, hence `e_{2s}(T) = [y^s](G·D_e)` and `e_{2s+1}(T) = [y^s](G·D_o)`.

**Even-index and odd-index conditions decouple into two independent convolutions against the same
level-down `G`.** Degrees: `deg D_o = t−1`, `deg D_e = t` for `|U| = 2t`. Everything below follows.

## 2. The census recursion `[P; exact]`

The rung-2 family's stratum `t` is `{(U, P̄) : Σ_{r<t} d_{2r+1}(U)·g_{s−r}(P̄) = 0}` — one linear
condition on a width-`t` window of the level-down configuration. Its **nested branch** (the window
vanishing entrywise, so every `U` qualifies) is

> `Ξ_t^{nested}(N) = C(h − p_t,\ 2t)·2^{2t}·F_t(N/2)`,  `p_t = M/2 − t`, `h = N/2`,

with `F_r` the level-`N/2` count for `r` consecutive vanishings. **Verified exactly at `t = 1`:**
`C(10,2)·4·F_1(16) = 180·392 = 70560 = Ξ_1(32)` — the measured value on the nose. At `t = 0` the
odd conditions are vacuous (`D_o ≡ 0`), giving the crystal `C(h, M/2)`: the recursion reproduces
both known strata exactly.

## 3. The saddle, and why family/crystal grows in `N` `[analysis; lower bound]`

Summing the nested branch, the combinatorial factor peaks at `Σ_t C(N/4, 2t)2^{2t} ≈ 3^{N/4}`
while the crystal ratio `X(N/2)/X(N) ≈ 2^{−N/4}`, so the family/crystal excess grows **linearly in
`N` in bits**, not by a constant per doubling:

| `N` | `log₂Σ_t C(N/4,2t)4^t` | `log₂ X(N/2)/X(N)` | model excess | measured |
|---|---|---|---|---|
| 16 | 5.36 | −3.81 | **1.55** | 2.81 |
| 32 | 11.68 | −7.67 | **4.01** | 5.98 |
| 64 | 24.36 | −15.59 | 8.77 | — |
| 128 | 49.72 | −31.55 | 18.17 | — |
| 256 | 100.44 | −63.52 | 36.91 | — |

The model is a **lower bound** (it drops the generic-cancellation terms and every `φ_t < 1`), and
it sits below the two measured points as it must. Its content is qualitative and decisive:
*the family outruns the crystal exponentially in `N`, while the collapse `g·μ` has `g ≤ n` and a
measured `μ` growing ~1 bit per doubling.* Hence **the image/crystal ratio must grow**, and the
rung-2 census must eventually fail — the cliff of item 58, now with a rate.

Two independent extrapolations of `log₂(|Bad|/X)` agree: **+3.8 bits** (both ratios linear in `N`)
and **+4.9 bits** (linear per doubling). Either exceeds the crystal-to-allowance gap.

## 4. Odd rungs are safer by a level-down condition `[P]` — the structural payoff

`|U| ≡ m (mod 2)`, so at **odd rung** (`m` odd) there is no antipodal stratum at all: the minimal
stratum has one unpaired point, `D_o = u`, `D_e = 1`, and the two consecutive conditions read

> `e_s(P̄) = 0` **and** `e_{s+1}(P̄) = 0` — *two* level-down vanishings.

So while the rung-2 census starts at the crystal `C(h, m/2)` with **no** level-down condition, the
rung-3 census starts at `2(h−p)·F_2(N/2)` — a level-down *rung-3* family. Generally: **rung `a`'s
census is a level-down count with `≈⌈a/2⌉` nested conditions** (item 30's width law in counting
form), and the parity of `a` decides whether the leading stratum is condition-free. This explains
the dyadic bracket (item 58) from the inside — even rungs have cell-closure and a big census, odd
rungs do not — and it is consistent with monotonicity (item 3): the census falls in `a`, with the
*large* drops at even→odd steps.

> **Consequence.** If the rung-2 census fails, the answer moves to the **next odd rung**, whose
> census is smaller by a whole level-down condition — i.e. by an exponential factor, not a
> constant. **The margin there is not a few bits but tens of bits, so a lossy classification
> suffices.** The problem gets *easier* if the drift is real: near-exactness was demanded only by
> the rung-2 reading.

## 5. The answer point, corrected `[P]`

Two constraints, previously conflated:

> `a^* = max(2, \text{the least rung whose census fits the allowance})`.

The **geometry** (a line misses a codimension-2 subspace, items 11–12) is a *lower* bound on the
answer rung and nothing more; the **census** determines the value. The three derivations of
`a = 2` (geometry, Lucas, the fold's fixed point) establish exactly that safety is *conceivable*
from rung 2 — they never claimed the census fits there, and it is the census that decides.

## 6. The instance (parameters only here)

`n = 256`, `ρ = 1/2`, `Q ≈ 255`, `E = 128`, allowance `2^{127}`:

| rung | leading stratum | census (est.) | verdict |
|---|---|---|---|
| 1 | all witnesses | `2^{243.7}` | attacked, **unconditional** (item 66) |
| 2 | crystal `C(128,63) = 2^{124.15}` | `2^{128}` (+3.8…+4.9 over crystal) | **over budget ⟹ attacked** (needs the drift confirmed) |
| 3 | `2(h−p)·F_2(128)` | `≲ 2^{86}` | **safe, ≈41 bits of slack** |
| 4 | `C(64,31) = 2^{60.6}` | `≲ 2^{79}` | safe, ≈48 bits |

So the answer at the instance is plausibly `δ^* = (n−κ−3)/n`, with the rung-2 binomial line as its
explicit attack — and the safety side then needs only a **lossy** bound, which the chain's
machinery (items 29–31, 49, 68a) can plausibly supply. Deciding it needs: (i) the middle-pencil
image at `n = 64` (confirms or kills the drift), and (ii) a lossy rung-3 census bound.

## Fences

§1–§2 and §4–§5 are proved; §2's recursion is verified exactly against both known strata. §3's
model is an explicit lower bound on one branch — its role is the *direction* (the excess grows in
`N`), not the constant. §6's rung-3/4 estimates use the §3 model and are therefore estimates, not
bounds. **The prize is not proved**; the answer point is bracketed, and the likely resolution
moves it to an odd rung where the margin is large.
