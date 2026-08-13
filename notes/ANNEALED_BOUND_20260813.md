# ACCIDENTAL MASS ≤ ANNEALED — proved in aggregate, **false** per prime
**2026-08-13.** Attacks the statement `PRIMITIVE_W` §8.3 named as the sharpest form of the strip's
open half. Outcome: the statement **splits into three claims with three different truth values**.
Per prime it is **false** (35 explicit counterexamples, and the mechanism is not the one I guessed).
Summed over primes it is **true and unconditionally proved at every `N`** — Theorem W6, whose proof
is four lines of Galois + norms + Jensen. Localized to a tail it is **true, proved, and nearly
sharp** — Theorem W6′, which is what actually explains the measured collapse. And in the *opposite*
direction there is a fourth theorem: the annealed value is a **lower** bound for the total mass,
always. Code `experiments/annealed_bound_20260813.py`, data `notes/data_annealed_bound.txt`.
HANDOFF untouched per instruction.

---

## 0. Three statements, not one

At `N = 2^b`, `D = {1}`: `T(p) = #{u ∈ {0,±1}^N : Σ_c u_c y_c = 0}` `= 3^{N/2}` (crystal) `+ A(p)`
(accidental); annealed total `= 3^N/p`. The claim "accidental ≤ annealed" can mean:

| | statement | verdict |
|---|---|---|
| **S1** | `A(p) ≤ annealed(p)` for every `p` | **FALSE** (§2) |
| **S2** | `Σ_p A(p)log p ≤ Σ_p annealed(p)log p` | **PROVED**, every `N` (§3) |
| **S3** | the same restricted to `p ≥ P` | **PROVED**, and nearly sharp (§4) |

## 1. W7 — the annealed value is a *lower* bound for the total

> **Theorem W7.** For any demand set all of whose members are odd,
> `T(p) = p^{−r}Σ_ξ Π_{c∈μ_N}(1 + 2cos(2π⟨ξ,v_c⟩/p)) = p^{−r}Σ_ξ Π_{j<N/2}G_j(ξ)² ≥ 3^N/p^r`.
> *Proof.* `v_{c+N/2} = −v_c` and `cos` is even, so the factors at `c` and `c+N/2` coincide and the
> product over each antipodal pair is a square. Every frequency term is `≥ 0`, so the sum is at
> least its `ξ = 0` term, which is `3^N/p^r`. ∎

At `D = {1}` the per-pair factor is exactly `F(t) = 3 + 4cos t + 2cos 2t = (1 + 2cos t)²`
(checked to `1.8·10^{−15}`). Measured `T·p/3^N`: `1.0001, 1.1176, 1.0221, 1.1607, 2.0192, 9.99,
119.86` at `p = 97 … 786433` — always `≥ 1`, as proved. **So the annealed model can never be an
upper bound for the total; only the accidental part can be bounded, and the crystal always makes up
the deficit.** (This is `PRIMITIVE_W`'s W5 — positivity ⟺ crystal — in its counting form.)

## 2. S1 is false — and not for the reason I guessed

Every prime `≡ 1 mod 16` up to the height ceiling `614,656` was checked **exactly**: 536 carry
anything at all, and **35 of them (6.5%) violate `A(p) ≤ annealed(p)`**, with ratios `1.009–1.675`:

`257, 1217, 2273, 2689, 4177, 7793, 8081, 8209, 9377, 9473, 11057, 12577, 13009, 13681, 15073,
25889, 38177, 40433, 40801, 41281, 41681, 42017, 42193, 42337, 44753, 47681, 54721, 55681, 64817,
67409, 71761, 78929, 115057, 116177, 122497`.

**My stated explanation was wrong.** In the previous round I identified `p = 257` as the single
violator and attributed it to dyadic registration (`μ_N = ⟨2⟩`, `ord_p(2) = 16`). The complete check
shows 257 is one of 35, and **dyadic registration explains only that one**: the other 34 have
`ord_p(2)` ranging from 87 to 57,528 with no pattern. The registered-prime hypothesis is refuted.

The actual mechanism is **quantization**. `A(p)` is supported on a coarse value set — among carriers
with `p ≥ 10^4` the only values taken are `32, 64, 96, 128, 160, …, 4096` (multiples of 32, from
Galois-orbit size × multiplicity). A coarse-valued function cannot track the smooth `1/p` curve; near
the crossover it overshoots on a few percent of primes. That also caps the damage: the violations are
by factors `< 1.7`, never by orders of magnitude.

## 3. W6 — the aggregate statement, proved

> **Theorem W6.** With `α_u = Σ_{c∈μ_N} u_c ζ_N^c`,
> `Σ_{p ≡ 1 mod N} A(p)·log p ≤ Σ_{u : α_u ≠ 0} log|α_u| ≤ (3^N/2)·log(2N/3)`.
>
> *Proof.* (i) **Galois.** `p ≡ 1 mod N` splits completely; `σ_t(α_u) = α_{u∘t^{-1}}` and
> `u ↦ u∘t^{-1}` permutes `{0,±1}^N`, so the count `A_𝔭` is the same for every prime `𝔭` above `p`.
> Hence `φ(N)·A(p) = Σ_{𝔭|p}A_𝔭 = Σ_u ω_p(α_u)`, `ω_p` = number of degree-one primes above `p`
> dividing `α_u`.
> (ii) **Norms.** `Π_p p^{ω_p(α_u)}` divides `|N(α_u)|`, so `Σ_p ω_p(α_u)log p ≤ log|N(α_u)|`.
> (iii) **Symmetry.** `Σ_u log|N(α_u)| = Σ_u Σ_t log|σ_t α_u| = φ(N)·Σ_u log|α_u|`.
> (iv) **Jensen.** `mean log|α_u| ≤ ½ log E|α|² = ½log(2N/3)`, since `E|α|² = Σ_c E[u_c²] = 2N/3`. ∎

**Verified at `N = 16` with exact constants:**
`Σ_p A(p)log p = 31,710,784` ≤ `Σ_u log|α_u| = 39,058,555` ≤ Jensen `50,948,455`, against an annealed
aggregate of `54,254,203`. So the proved bound is **0.72×** annealed (Jensen's cruder form: 0.94×),
and the measured value is **0.58×**.

> **Corollary (the requested inequality, in aggregate).** `Σ_{p≤X}A(p)log p ≤ Σ_{p≤X}annealed(p)log p`
> for every `X ≥ (2N/3)^{N/4}`.
> *Proof.* The left side is `≤ (3^N/2)log(2N/3)` by W6; by Mertens in arithmetic progressions the
> right side is `3^N·log X/φ(N)·(1+o(1)) ≥ 3^N·(N/4)log(2N/3)/(N/2) = (3^N/2)log(2N/3)`. ∎
> The threshold `(2N/3)^{N/4}` is exactly the **Mahler scale** — the typical size of `|N(α_u)|`.

> **Corollary (exceptional set).** If `E` is the set of primes violating S1 then
> `Σ_{p∈E}(log p)/p ≤ ½log(2N/3)`. At `N = 16`: bound `1.18`, measured `0.049`, against a total of
> `1.26` over all primes `≡ 1 mod 16` below the ceiling.

## 4. W6′ — the localized statement, which explains the collapse

> **Theorem W6′.** For every `P`: `Σ_{p ≥ P}A(p)log p ≤ (1/φ(N))·Σ_{u : |N(α_u)| ≥ P}log|N(α_u)|`.
> *Proof.* A prime `p ≥ P` divides `α_u` only if `|N(α_u)| ≥ p ≥ P`; restrict the sum in W6(ii). ∎

| `P` | measured tail | W6′ bound | annealed tail | bound/annealed | proves `≤`? |
|---|---|---|---|---|---|
| 1,000 | 11,704,659 | 28,524,791 | 33,766,260 | 0.845 | **yes** |
| 3,000 | 6,998,835 | 20,932,746 | 28,372,745 | 0.738 | **yes** |
| 10,000 | 3,030,164 | 10,410,320 | 22,108,016 | 0.471 | **yes** |
| 30,000 | 807,235 | 3,650,940 | 16,147,351 | 0.226 | **yes** |
| 100,000 | 76,796 | 444,300 | 9,696,486 | 0.046 | **yes** |
| 300,000 | 3,267 | 15,676 | 3,849,368 | 0.004 | **yes** |

**So the inequality is proved for every tail, unconditionally, and the bound tracks the measurement
to within a factor 2–4.** This is the theorem behind the accidental-mass curve reported last round:
the collapse is a *height* effect, and W6′ is its proof, not merely its description.

## 5. The Mahler scale, and the honest transfer to the prize

The turnover is at the typical norm: predicted `(2N/3)^{N/4} = 12,945` at `N = 16`, measured median
`9,826`. Ratio of accidental to annealed by band, against `p/typical`:

| `p/typical` | 0.01 | 0.04 | 0.13 | 0.42 | 1.34 | 4.23 | 19.2 |
|---|---|---|---|---|---|---|---|
| accidental/annealed | 0.995 | 0.937 | 0.874 | 0.637 | 0.375 | 0.115 | 0.008 |

**Below the Mahler scale the accidental mass sits *at* annealed** (0.94–1.00, with quantization
overshoots up to 1.67); above it, it collapses.

At prize scale the even channel has `N = 2^19`, so the Mahler scale is `2^{~2.4·10^6}` while the
prize's `p ≈ 2^{255}`. **The prize sits at `p/typical ≈ 2^{−2.4·10^6}` — the extreme left of that
curve**, where the height mechanism is inactive and the measured law is "accidental ≈ annealed,
never far below". Two consequences, stated plainly:

1. **W6/W6′ are true at every `N`, including prize scale, but their content is aggregate.** Applied
   to a single prime they degrade to `A(p) ≤ 3^N·E[log|α|]/log p`, which at `p = 2^{255}` reads
   "at most 5% of all configurations" — useless.
2. **The realistic target for D1/D2 is `A ≤ C·annealed` with a small explicit `C`, not `A ≤ annealed`.**
   The census says `C = 1.7` suffices at `N = 16`; the strip's slack (`~4` bits per point mid-strip,
   `PRIMITIVE_W` §3d) absorbs any constant, and even any `2^{o(n)}` factor. Asking for the sharp
   inequality was asking for more than the prize needs — and more than is true.

## 6. Where this leaves the attack

- **Four theorems banked** (W6, W6′, W7, plus the corollaries), all unconditional and `N`-uniform.
- **One conjecture killed** (S1) with 35 explicit counterexamples, and **one of my own explanations
  retracted** (dyadic registration accounts for 1 of the 35, not for the phenomenon).
- **The right open statement is now sharp and modest:** for `p` far below the Mahler scale — the
  prize's regime — is `A(p) ≤ C·annealed(p)` with `C` polynomial? Everything measured says yes with
  `C < 2`; W6 proves the average version; nothing yet proves the pointwise one, and by
  `PRIMITIVE_W` W3 no moment method can.

**Fences.** W6, W6′, W7 are proved as stated for `D = {1}` and (W7) any odd demand set; the
extension of W6/W6′ to `|D| > 1` needs the analogous catalogue and is not done here. All numerics are
`N = 16`, exact: the 536 carriers are complete up to the height ceiling, and `A(p) = 0` for every
other prime `≡ 1 mod 16`. The norms are computed as rounded complex products (error `1.5·10^{−9}`).
The Mertens step in the Corollary is asymptotic; the `N = 16` verification uses the exact prime sum
instead. Nothing here bounds the strip. HANDOFF untouched per instruction.
