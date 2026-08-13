# THE GAP SHAPE AS A FREQUENCY SET — profiles, two metrics, and the redundancy split
**2026-08-13.** Brainstorm on the ball gap and the frequencies, with the load-bearing claims
computed. Code `experiments/gapshape_frequencies_20260813.py`, data
`notes/data_gapshape_frequencies.txt`. One off-by-one caught by an impossible sign (§5).
HANDOFF untouched per instruction.

> **Headline.** The gap `K` enters the problem through exactly one invariant in char 0 — its
> **level set** `T = v₂(K)` — and the prize's interval `{1..h}` reaches its level set using only
> `⌈log₂(h+1)⌉` of its `h` frequencies. **The other `h − log₂h` conditions buy annealed savings
> and zero rigidity.** That surplus *is* the strip. Separately: the interval's **saturation
> profile is constant**, `τ_t ≡ h/n` at every level — the interval is the fixed point of the fold
> acting on gap shapes, which explains the scale-invariance no-go as a fact about the gap's
> *shape*, not about heights. And no sub-gap of an interval can ever saturate a level, so the
> ball's exact solvability is structurally unavailable.

---

## 1. The frame

`A` is a solution iff `p_k(A) = 0` for all `k ∈ K`; equivalently `1_A` lies in the **cyclic code
over `𝔽_p` of length `n` with defining zero set `K`**, and we are counting its *binary* vectors.
By Theorem T a condition at `k = 2^t k'` (`k'` odd) constrains level `t = v₂(k)` alone, so `K`
decomposes into a **level profile**

> `c_t := #{k ∈ K : v₂(k) = t}`,  `capacity_t := n/2^{t+1}`,  `τ_t := c_t/capacity_t`.

Two extremes: the **interval** `{1..h}` (the prize) and **ball_s** `= {nonzero multiples of 2^s}`
(exactly solvable).

## 2. What the gap's shape can and cannot control

**(P1) Char-0 rigidity sees only the level set `T = v₂(K)` [PROVED, verified].** Over `ℤ`,
`p_k(A) = 0` with `k = 2^t k'` says `Σ_y v_t(y) y^{k'} = 0` in `ℤ[ζ_m]`, `m = n/2^t`. Since `k'`
is odd it is invertible mod `m`, so `y ↦ y^{k'}` permutes `μ_m` **and commutes with negation**
(`(−y)^{k'} = −y^{k'}`); writing in the basis with `ζ^{m/2} = −1` forces `v_t` symmetric,
*independently of `k'`*. So two gaps with the same level set have literally the same char-0
solution set, however different their frequencies.

Verified, and the consecutive case has a closed form confirmed by the data:
`char0({0,…,r−1}) = 2^{n/2^r}` — measured `256 = 2^8` for `T = {0}` and `16 = 2^4` for `T = {0,1}`
at `n = 16`. Non-consecutive level sets are not coset-union counts (`T = {0,2} ↦ 36`,
`T = {0,3} ↦ 70`).

**(P2) Dilation invariance [PROVED, verified].** `N(K) = N(uK)` for every odd `u`; counts are
constant on dilation classes. Verified over all size-2 shapes at four primes, zero violations.

## 3. The redundancy split — the sharpest thing here

The interval `{1..h}` has level set `T = {0, 1, …, ⌊log₂h⌋}`. By (P1) the **dyadic sub-gap**

> `K_dyad = {1, 2, 4, 8, …, 2^{r−1}}`, `r = ⌈log₂(h+1)⌉`

has *the same char-0 solution set* — the `μ_{2^r}`-coset unions — using `r ≈ 15` conditions
instead of `h ≈ 21 475`. So:

| | conditions | char-0 solution set | annealed background |
|---|---|---|---|
| `K_dyad` | `≈ log₂h ≈ 15` | crystal (exactly the same) | `2^{10^6 − 3825}` — useless |
| `{1..h}` | `h ≈ 21 475` | crystal (identical) | `2^{−9·10^6}` |

> **`log₂h` conditions fix the answer's *shape*; all `h` are needed for the annealed
> *background*; and the gap between what the shape gives (`2^{29}`) and what the background
> predicts (`2^{−9·10^6}`) is exactly the strip.** The `h − log₂h` surplus conditions are
> structurally inert and arithmetically decisive — which is a precise restatement of why the
> problem splits into a rigid part we can compute and an arithmetic part we cannot.

This also says something about strategy: since `N(K') ≥ N(K)` for `K' ⊆ K`, *any* sub-gap gives a
valid upper bound, so we are free to choose. (P1) says the choice cannot improve rigidity beyond
the level set — the interval is already optimal per condition in char 0, and the freedom is
illusory.

## 4. The two metrics, and why the ball cannot be imported

For the interval, `c_t = #{k ≤ h : v₂(k) = t} ≈ h/2^{t+1}` against `capacity_t = n/2^{t+1}`:

> **`τ_t ≈ h/n`, constant across every level the interval touches** (measured at the prize:
> `0.020481, 0.020481, 0.020477, 0.020508, …` against `h/n = 0.020480`).

Consequences:

1. **The interval is the fixed point of the fold on gap shapes.** Descent sends `K ↦ K/2`, and
   `{1..h} ↦ {1..h/2}` — the same shape at half the size on half the domain. **This is why the
   height bite `h·b` vs `(n/2)log₂s` is scale-invariant under descent**: the recorded no-go is a
   statement about the *shape of the gap*, not about heights at all. Any mechanism that descends
   sees the identical problem, by construction.
2. **Two metrics.** `{1..h}` is a ball in the **archimedean** metric on `ℤ/n`; `ball_s` is a ball
   in the **2-adic** metric. An archimedean ball is 2-adically *generic* — uniform saturation —
   which is the transversality of the problem stated at the level of the gap itself.
3. **The saturation obstruction [PROVED, trivially].** `ball_s` is solvable because it *saturates*
   levels (`τ_t = 1` for `t ≥ s`), which forces `v_s` constant — a purely combinatorial
   condition with no arithmetic content, hence no accidentals ever. But a sub-gap of `{1..h}`
   supplies at most `h/2^{t+1}` of level `t`'s capacity `n/2^{t+1}`, so
   **`τ_t ≤ h/n ≈ 0.02` for every level, for every sub-gap.** Saturation needs frequencies up to
   `n`; the gap stops at `h`. *The exactly-solvable model is structurally unavailable to the
   prize* — not merely hard to adapt.

## 5. Correction, and what the measurement did and did not show

**Off-by-one, caught by an impossible sign.** My first run reported `acc/annealed` values that
were *negative* — i.e. more char-0 solutions than char-`p` solutions, which cannot happen since
integer vanishing implies vanishing mod `p`. Cause: the zero-set loop started at `mask = 1`,
dropping `A = ∅` (which satisfies every condition) from `N(K)` while the char-0 count kept it.
Fixed, and an assertion `N(K) ≥ char0` now guards every row.

**What the `n = 16` sweep shows.** (P1) and (P2) hold exactly, at four primes. The number of
distinct zero-sets collapses with `p` (`170 → 40 → 40 → 16`), a clean rigidity indicator. But the
accidental populations are tiny (0, 32, 128 out of `2^16`) and vanish entirely at `p = 641`, so
**the sweep cannot order gap shapes by difficulty** — my pre-registered (P3) is neither confirmed
nor refuted. One observation registered for a larger run: at `p = 97, 193` the *only* shapes with
accidentals were those whose level set **skips a level** (`{0,2}`, `{0,3}`), while consecutive
level sets (`{0,1}` — the genuine interval) had none. If that survives at larger `n`, it would
say consecutive levels couple through the reconstruction inequality while a skipped level absorbs
— but on one small `n` with counts of order 32 it is a hypothesis, not a finding.

## 6. Registered next

1. **Test the gapped-level-set observation at `n = 32`** by meet-in-the-middle over size-2 and
   size-3 shapes at several primes — the cheapest way to turn §5's hypothesis into data.
2. **Deep levels are char-0-forced, and the threshold is Theorem D.** A level-`t` condition lifts
   to `ℤ` once `p` exceeds the norm bound `(n·2^t)^{n/2^{t+2}}`; at the prize this forces
   `t ≥ 16`, while the interval only reaches `t ≈ 14`. So *no level of the prize's gap is
   forced* — Theorem D restated in frequency language, and a clean way to see how narrowly it
   misses.
3. **The redundancy split as a proof architecture:** use `K_dyad` for the structure (exact,
   crystal) and the surplus `{1..h} ∖ K_dyad` purely as annealed weight. That is what the graded
   product formula does informally; §3 gives it a canonical basis.

**Fences.** (P1) and (P2) are proved above and verified exhaustively at `n = 16` over all size-1
and size-2 shapes, four primes. §3's redundancy split is an immediate corollary of (P1) plus the
closed form `char0({0..r−1}) = 2^{n/2^r}` (verified at two values). §4's profile computation is
exact arithmetic; the "fixed point" and "two metrics" statements are reformulations, not new
theorems. §4.3 is trivially proved. §5's level-skip observation is one small `n` with tiny counts
and is explicitly not a finding. The strip is untouched by this round. HANDOFF untouched.
