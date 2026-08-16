# THE PRIZE — ROUND 94: the derandomisation gap is the crystal, and `δ*` is a staircase in the field size
**2026-08-16.** Candidate (c) — derandomising [GG25]'s random-domain result — quantified. It turns
out to be measurable exactly, and it produces a fact about the prize's own answer that had not been
stated: **`δ*` is not a single number; it steps with `|𝔽|`, and the prize's allowed range straddles
a step.**

> **A. THE DERANDOMISATION GAP *IS* THE CRYSTAL.** For a random domain the max class is `O(1)`; for
> `μ_n` it is the antipodal crystal. Per rate, at `|𝔽| ≈ 2^{255}`:
>
> | `ρ` | `s_res` | random | **crystal** | penalty | budget `2^{127}` | **margin** | budget consumed |
> |---|---|---|---|---|---|---|---|
> | **1/2** | 256 | `2^0` | **`2^{124.15}`** | `2^{124.15}` | `2^{127}` | **`2^{2.85}`** | **97.8 %** |
> | 1/4 | 256 | `2^0` | `2^{101.76}` | `2^{101.76}` | `2^{127}` | `2^{25.24}` | 80.1 % |
> | 1/8 | 256 | `2^0` | `2^{69.06}` | `2^{69.06}` | `2^{127}` | `2^{57.94}` | 54.4 % |
> | 1/16 | 512 | `2^0` | `2^{86.88}` | `2^{86.88}` | `2^{127}` | `2^{40.12}` | 68.4 % |
>
> **`ρ = 1/2` is the binding rate by 22 bits — and it is the deployed one.**
>
> **B. AND IT IS NOT A PERTURBATION.** Breaking `t` of the 128 antipodal pairs costs ≈1 bit each
> at first and accelerates; **63 of 128 pairs — half the domain — must be de-symmetrised** before
> the crystal reaches the random baseline. Derandomisation cannot be a local argument.
>
> **C. THE BINDING NUMBER IS RESOLUTION-INVARIANT.** Every rung below `0.4921875` is short, and
> `C(128,65) = 2^{124.15}` recurs at **six** of them — `(s,q) = (128,0), (256,1), (512,3),
> (1024,7), (2048,15), (4096,31)` — each with deficit **exactly `2^{2.85}`**. The pinned (`q ≥ 1`)
> rungs never beat the unpinned ones, so the attack side collapses to
> **`δ* = 1−ρ−2/s_min`, `s_min` = least power of two with `C(s, ρs+1) ≥ ε*|𝔽|`.**
>
> **D. SO `δ*` IS A STAIRCASE IN `|𝔽|`, AND THE PRIZE STRADDLES A STEP.**
>
> | `log₂|𝔽|` | `s_min` | **`δ* ≤`** |
> |---|---|---|
> | `(252.15, 256)` | 256 | **0.4921875** ← only the top **3.85 bits** of the allowed range |
> | `(188.62, 252.15]` | 128 | **0.4843750** |
> | `(157.08, 188.62]` | 64 | **0.4687500** ← **KoalaBear⁶ (`2^{185.93}`) lives here** |
> | `(≈147, 157.08]` | 32 | 0.4375000 |
> | `< ≈147` | — | `ε*` unattainable at any `δ` (Lemma 4.16's linear floor) |

---

## 1. What derandomisation must actually overcome

[GG25] Thm 4.15 gives MCA to capacity for **random** domains; [ABF26] §7.6 names derandomisation as
open, and LANDING notes MCA "does not appear to be a local property", so it does not transfer
black-box. This round says what the non-transferable part is, in bits.

The quantity that separates the two settings is the max class `max_λ #{S : |S|=r, Σ_{a∈S}a = λ}`
(R87). For a random `n`-subset of `𝔽_p` this is `max(1, C(n,r)/p) = 1` at prize scale. For `μ_n` it
is the antipodal crystal `C(n/2, r/2)`, because `−1 ∈ μ_n`.

> **The whole derandomisation gap is `−1 ∈ ℒ`.** At `ρ=1/2` that single fact costs `124.15` of the
> `127` available bits — **97.8 % of the security budget** — leaving `2.85`.

And the other three rates have 25–58 bits of room. **`ρ = 1/2` is where the problem lives**, which
is exactly the rate [ABF26] §6.4's deployed instance uses.

## 2. It is not a perturbation argument

Break `t` antipodal pairs (replace `α^{i+n/2}` by a generic element); the crystal becomes
`C(128−t, 65)`:

| `t` | 0 | 1 | 2 | 8 | 16 | 32 | 48 | 63 |
|---|---|---|---|---|---|---|---|---|
| crystal | `2^{124.15}` | `2^{123.13}` | `2^{122.09}` | `2^{115.62}` | `2^{106.19}` | `2^{83.60}` | `2^{52.56}` | `2^{0}` |
| bits lost | 0 | 1.02 | 2.06 | 8.53 | 17.96 | 40.55 | 71.59 | 124.15 |

> **Half the domain must be de-symmetrised before the crystal dies.** Any derandomisation that
> perturbs `o(n)` points of `μ_n` leaves the gap essentially intact. This is why "random domains
> reach capacity" does not approach the smooth case: the two are separated by a bulk property, not
> a boundary effect.

## 3. The complete rung ladder, and its one number

Enumerating every `(s, q)` with `s ∣ n` a power of two, `d₀(q) ∣ r`, `r = ρs+q+1`, radius
`1−ρ−(q+2)/s`, family `C(s/d₀, r/d₀)`:

| radius | `(s,q)` | `log₂` crystal | deficit vs `2^{127}` |
|---|---|---|---|
| 0.4921875 | (256, 0) | **251.66** | — **BREAKS** |
| 0.4843750 | **(128, 0)** | **124.15** | **`2^{2.85}`** |
| 0.4882812 | (256, 1) | 124.15 | `2^{2.85}` |
| 0.4902344 | (512, 3) | 124.15 | `2^{2.85}` |
| 0.4912109 | (1024, 7) | 124.15 | `2^{2.85}` |
| 0.4765625 | (128, 1) | 60.62 | `2^{66.38}` |
| 0.4609375 | (128, 3) | 29.08 | `2^{97.92}` |

Two structural facts:

1. **`C(128,65)` is resolution-invariant**: at every rung of that family `s/d₀ = 128` and
   `r/d₀ = 65`, so it is one combinatorial object seen at six resolutions. **The attack side's
   entire remaining question is one binomial coefficient against one threshold: `C(128,65) =
   2^{124.1491}` versus `2^{127}` — a factor of 7.2.**
2. **Pinning never pays.** Going one rung deeper in `q` at fixed `s` costs more than halving `s`
   gains, so the minimum radius always comes from `q = 0` at the least admissible `s`. Hence the
   closed form in **C** above, and R83's `s_min` analysis is the whole story.

## 4. The staircase, and what it says about the prize's statement

Rung `(s,0)` breaks iff `C(s, ρs+1) ≥ |𝔽|/2^{128}`, giving transitions at
`log₂|𝔽| = 128 + log₂C(s,ρs+1)`: **`252.15` (`s=128`), `188.62` (`s=64`), `157.08` (`s=32`)**.

> **The prize fixes `|𝔽| < 2^{256}` with no lower bound.** So its allowed range contains the
> `252.15` transition, and **`δ* ≤ 0.4921875` holds only in the top `3.85` bits of that range**.
> Across the rest of the stated regime the bound is `0.484375` or lower, and at [ABF26] §6.4's own
> deployed field (`KoalaBear⁶ ≈ 2^{185.93}`) it is **`0.46875`**.

Consistency check at the bottom: Lemma 4.16's linear floor `ε_mca ≥ ⌊δn⌋/|𝔽|` makes
`ε* = 2^{−128}` unattainable at **any** `δ > 0` once `|𝔽| ≲ 2^{147}`, which is where the staircase
stops meaning anything. The staircase and the floor meet without overlap.

## 5. Fences

§1's "random domain max class `= 1`" uses the first moment `C(n,r)/p`, which is the *expected*
class size for a uniform domain, not a proved max for every random domain — [GG25]'s theorem is
about `ε_mca`, and I have not read it (LANDING §12: not local). The identification "derandomisation
gap = crystal" is therefore a statement about *this programme's* max-class statistic, not a
restatement of [GG25]. §2's perturbation model breaks pairs and keeps the rest of `μ_n` intact; a
real derandomisation would not perturb this way, so the table measures the **fragility of the
crystal**, not the difficulty of any specific derandomisation. §3's ladder assumes the KKH
construction shape (radius `1−ρ−(q+2)/s`) and carries R83 §4's one-index ambiguity. §4's staircase
is an **upper**-bound staircase: it says which attacks exist, not that `δ*` equals these values —
the safety side is still Johnson, so every entry is `δ* ≤`, never `=`. **The prize is not proved.**
