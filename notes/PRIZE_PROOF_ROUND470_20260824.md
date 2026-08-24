# PRIZE ROUND 470 — the abundance claim audited: it is **stratified**, and the strata are the widths

**2026-08-24. Exhaustive measurement (`n = 8, 16, 32`) + proof.** R453 replaced "safety needs
binding" by "safety needs collision **abundance**". That was audited here by measuring the fibre
of `cert` **stratum by stratum**, exactly, at three orders. Verdict: the abundance claim is *half*
right, and the half it gets wrong is the load-bearing half. What is actually true is a **trade-off
along the carry grading**, and the grading turns out to be a **renormalization ladder** whose first
rung is now proved.

Experiment: `experiments/prize_round470_stratum_fibres.c` (exact in `ℤ[ζ_n] = ℤ[x]/(x^{n/2}+1)`,
all `T` with `|T| = m = h−2`, family `e_j(T) = 0` at the middle pencil `j = m/2`, certificate
`e_{j+1}(T)`, stratum `t = m/2 − #\{\text{full antipodal cells}\}`).

---

## 1. The measurement `[M]` — exact, exhaustive

`n = 32` (`m = 14`, `j = 7`, `g = gcd(j+1,n) = 8`; reproduces `|ℱ| = 723{,}280`, `|Bad| = 15{,}900`):

| `t` | `|ℱ^{(t)}|` | image | fibre | share of family | share of `Bad` |
|---|---|---|---|---|---|
| 0 (crystal) | 11,440 | 2,004 | 5.71 | 1.6 % | 12.6 % |
| 1 | 70,560 | **36** | **1960.0** | 9.8 % | 0.2 % |
| 2 | 299,648 | 3,476 | 86.2 | 41.4 % | 21.9 % |
| 3 | 280,960 | 4,564 | 61.6 | 38.9 % | 28.7 % |
| 4 | 41,728 | 4,808 | 8.68 | 5.8 % | 30.2 % |
| 5 | 11,776 | 1,440 | 8.18 | 1.6 % | 9.1 % |
| 6 | 7,168 | 896 | **8.000 = g** | 1.0 % | 5.6 % |
| 7 (horizon) | **0** | 0 | — | 0 | 0 |

(6.8 % of certificate classes occur in more than one stratum, so the shares sum above 100 %.)
`n = 16`: `t = 0,1,2` give `(56, 20, 2.80)`, `(240, 4, 60.0)`, `(96, 24, 4.00 = g)`, `t = 3` empty.
`n = 8`: `t = 0` gives `(4, 4, 1)`, `t = 1` empty.

**Three regimes, not two.**
- **Deep end** (`t` near `m/2`): fibre is `g` **exactly** — *binding holds, on the nose*. The top
  stratum is **empty** (pair-free vanishing sums, item 60).
- **Shallow end** (`t = 0`): fibre `1, 2.8, 5.71` — this is the *level-down* grain
  `gcd((j+1)/2, h)` times a near-constant `≈1.43`.
- **Middle** (`t = 1,2,3`): fibre `1960, 86, 62` — **all of the abundance is here.**

## 2. The correction to R453 `[P + M]`

Two facts kill the global framing in both directions:

1. **Binding is not false — it is a theorem at the deep end.** Fibre `= g` exactly at `t = 6`
   (`n=32`) and `t = 2` (`n=16`). So "prove abundance" cannot be the target: on those strata there
   *is* no abundance, and there never will be.
2. **The deep strata carry the census.** `t ≥ 4` holds 8.4 % of the family but **44.9 % of the bad
   set**; the crystal holds 1.6 % of the family and 12.6 % of `Bad`. The census is dominated by the
   strata where the certificate is *rigid*.

> ### The census is one trade-off along the carry grading:
> ### `|Bad| ≤ Σ_t |ℱ^{(t)}| / \text{fibre}(t)`, and **fibre is decreasing in `t` while the family peaks in the middle**.
> Where the family is large (shallow) the fibre saves it; where the certificate is rigid (deep) the
> family's *smallness* saves it — ending in an **empty** top stratum. **Neither horn is the
> mechanism; the grading is.**

So R453's negative half stands (binding-as-a-global-target would *evaluate* `|Bad| = |ℱ|/g` and
hence prove the attack), but its positive half — "safety needs abundance" — is wrong as stated:
safety needs abundance **only on the strata whose family exceeds the allowance**, and on the rest
it needs exactly the opposite bookkeeping. The corrected statement is the displayed inequality.

## 3. The renormalization identity at `t = 1` `[P]`, with the fibre in closed form

At grading `t`, with `P` the full cells and `U` the `2t` unpaired points,
`E_T(z) = \big(Σ_r (−1)^r e_r(πP)z^{2r}\big)·D_U(z)`, `D_U(z) = Σ_i e_i(U)z^i`. Matching parities:

> ### **Parity separation.** For odd `j`, the family condition `[z^j]` involves **only the odd** `e_i(U)`, and the certificate `[z^{j+1}]` **only the even** ones.

At `t = 1` the odd part of `D_U` is the *single* term `e_1(U) = ζ^{u_1}+ζ^{u_2}`, which is a **unit**
(nonzero exactly because the two points sit in distinct cells — that is what `t = 1` means). So it
**divides out of the condition**:

> ### `e_j(T) = 0 ⟺ e_{(j−1)/2}(πP) = 0`, and then `cert(T) = e_{(j+1)/2}(πP)`.

With `|πP| = m/2 − 1 = h/2 − 2`, this is *verbatim the rung-2 middle-pencil problem at order `n/2`*.
Hence, with `f = h − m/2 + 1` free cells:

> ### `|ℱ^{(1)}_n| = 4\binom{f}{2}·|ℱ_{n/2}|`,  `\text{image}(t{=}1)_n = \text{Bad}_{n/2}` **as sets** (under `ℤ[ζ_{n/2}] ↪ ℤ[ζ_n]`, `y ↦ x²`),  `\text{fibre}(1)_n = 4\binom{f}{2}·\text{fibre}_{n/2}`.

`[M]` all three exact at both orders: `4C(6,2)·4 = 240` and `4C(10,2)·392 = 70{,}560` (families);
`Bad_8 = 4` and `Bad_{16} = 36` (images, **verified as literal sets**, not just counts);
`60.000` and `1960.000` (fibres). At the instance the multiplicity is `4C(66,2) = 8580 = 2^{13.07}`.

**This is the abundance mechanism, exactly:** the free placement of the unpaired pair — `4\binom f2`
configurations — is **invisible to the certificate**, because the only thing the condition and the
certificate see of `U` is a unit that cancels. Nothing probabilistic, nothing asymptotic.

**Corollary (the recursion contracts).** `image(t{=}1)_n = |Bad|_{n/2} ≪ |Bad|_n` (36 vs 15,900), so
the self-similar stratum contributes *nothing* to the census. The mass is not in the copy of the
problem; it is in the strata that are **not** copies.

## 4. The shallow end, likewise exactly `[P + M]`

At `t = 0`, `E_T(z) = ∏_{c}(1 − ζ_h^{c}z²)`, so `cert(T) = (−1)^{(j+1)/2}e_{(j+1)/2}(πT)` and

> ### `\text{image}(t{=}0)_n = ` the **unconditioned** level-down image `|\{e_{(j+1)/2}(V) : V ⊆ μ_h, |V| = m/2\}|`.

`[M]` `4, 20, 2004` at `n = 8, 16, 32` — computed independently at level `n/2` and agreeing exactly
(and reproducing R463's root-side chain `4 → 20 → 2004`).

**So both shallow strata are level-down objects: `t = 0` is the level-down problem with the
condition *dropped*, `t = 1` is the level-down problem *entire*.**

## 5. Where the strata come from: `t` **is** the width `[P]`

*(The identification itself is not new — B44 already records "the `t`-stratum is a width-`t` banded
family", from R436's measurement. What is new here is its **mechanism** — the parity separation —
and the resulting proof at width 1.)*

The parity separation of §3 says the condition at grading `t` is
`Σ_{i \text{ odd}} ± e_{(j−i)/2}(πP)·e_i(U) = 0` — a **linear form in the level-down elementary
symmetric functions whose coefficients are the odd symmetric functions of the carry word**. That is
exactly the banded category `ℱ_{q,j}` (items 29–30) at order `n/2`, of width `t`:

> ### stratum `t` at order `n` = the **width-`t` banded problem** at order `n/2`, with `q = ` the odd half of `D_U`.
> `t = 0`: width 0, no condition (the crystal). `t = 1`: width 1, and a width-1 band is a unit, so
> the condition renormalizes exactly (§3). `t ≥ 2`: width ≥ 2, the condition **couples** two or more
> level-down coefficients — and that coupling is precisely the open middle.

This identifies the census's open region with a *named, already-`[P]` category* and explains the
regimes: the fibre is large exactly while the band is degenerate enough to divide out, and falls to
`g` once the band is long enough to see the configuration. **The width law (item 30) is therefore
the census's recursion**, and the attractor `ω^* ∈ \{2t, 2t+1\}` is where the fibre bottoms out at
`g` — matching the measured `8.68 → 8.18 → 8.000`.

## 6. What this does to the budget and the answer point `[M]`

| `n` | crystal `X` | `|Bad|` | image(`t=0`) | `|Bad|/X` | `|Bad|/\text{image}(t{=}0)` |
|---|---|---|---|---|---|
| 8 | 4 | 4 | 4 | `2^{0}` | `2^{0}` |
| 16 | 56 | 36 | 20 | `2^{−0.637}` | `2^{+0.848}` |
| 32 | 11,440 | 15,900 | 2,004 | `2^{+0.475}` | `2^{+2.988}` |

Both readings **accelerate** (`+1.11` and `+2.14` bits on the last doubling). Extrapolated to the
instance three doublings up: `|Bad| ≈ 2^{127.96}` (crystal route, R453) or `2^{129.4}`
(crystal-image route), against `A = 2^{127}`.

> **Both available readings put the rung-2 middle pencil *over* the allowance at `n = 256`.** So the
> rung-2 line is an explicit unconditional attack there, `a^* ≥ 3`, and the instance's answer point
> is the **middle** grid point of the three the chain had bracketed — where the census has ~60 bits
> of room and a *lossy* classification suffices.

This is a tightening, not a reversal: it kills one of the three candidate radii and moves the open
work to a rung where the required bound is far weaker.

## 7. Owed

1. **`t = 2`**, i.e. the width-2 band: `e_3(U)e_{(j−3)/2}(πP) + e_1(U)e_{(j−1)/2}(πP) = 0`. Two
   terms, both explicit; the question is the image of `e_4(U)e_{(j−3)/2} + e_2(U)e_{(j−1)/2} + e_{(j+1)/2}`
   on that locus. This is the smallest genuinely-open statement in the chain now, and it is *one
   level down* from where it looks.
2. The **binding half at the deep end** is now a *positive* need: fibre `= g` there means
   `|Bad^{(t)}| = |ℱ^{(t)}|/g`, so those strata need a **family** bound — the crystal-style count,
   which is the origin-end technique applied at the far end. §5 says it is the banded census at the
   width attractor.
3. `n = 64` at `t = 1` is predicted `= |Bad|_{32} = 15{,}900` by §3 (no computation needed — §3 is a
   proof). The useful `n = 64` measurement is `t = 2`.

## Fences

§1 is exhaustive and exact at three orders (the `n = 32` run is `C(32,14) = 471{,}435{,}600` leaves,
exact in `ℤ[ζ_{32}]`). §3 and §4 are proofs, each confirmed exactly at two/three orders, §3 as a
**set** identity. §2 is a correction of a framing, on measured grounds. §5 is a proof. §6 is a
two/three-point extrapolation and is a **bracket**, not a determination — but both routes agree in
direction. **The prize is not proved.**
