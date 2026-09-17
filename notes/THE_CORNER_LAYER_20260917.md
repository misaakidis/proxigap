# The corner layer `j = 3`: the section collapses to one order, and a section-free polynomial decides it

*2026-09-17. Harness `experiments/ns1003fa_cornerlayer.py` (`PASS Q1 … Q5`). Continues
`THE_PERIODIC_CORNER_PROVED`, whose residual was exactly `j = 3`. **The corner is not closed; the
prize is not proved.***

---

## 1. Why `j = 3` had to be the residual

`ns1003ez` proves the periodic corner at every layer whose leading binomial is odd. At `j = 3` that
binomial is `m\binom{m-1}{1} = m(m-1)` — **always even**. So the leading argument can never reach
`j = 3`, which is precisely the corner layer. This note goes one order deeper.

## 2. The second-order identity `[P]`

With `λ = 1 − 𝔦`, `𝔦 = ζ^{h/2}`, and `λ² = −2𝔦`:

> **`e_3(T) = λ·\big[\,U R − Q − 2𝔦\,E_3\,\big]`**
>
> `R = Σ_w ρ_w ζ^w`, `U = Σ_w u_w ζ^{2w}`, `Q = Σ_w ρ_w u_w ζ^{3w}`, `E_3 = e_3(\{ρ_wζ^w\})`

Exact over `ℤ`, verified on every section of three families (64/64 each). Since
`v(2𝔦E_3) ≥ v(2) = h`, **modulo 2 the bracket is `S_1 := UR − Q = Σ_{w≠w'}ρ_w u_{w'}ζ^{w+2w'}`**, and
`v(e_3) = h/2 + v(\text{bracket})`.

## 3. The collapse: the section becomes `m` bits `[P]`

`ρ_w = (ε_w + δ_w𝔦)/(1−𝔦) ∈ **μ_4**`, and `u_w = 𝔦ε_wδ_w = **±𝔦**`. Writing both as `ζ^{(h/4)·}`, their
shifts are `(h/4)·\{0,2,4,6\} = \{0, h/2, 0, h/2\} \bmod h`:

> **Every shift is `0` or `h/2`.** So the entire section reduces to `m` bits `τ_w ∈ \{0,1\}`.

In `𝔽_2[x]/(x^h−1)`, `x^{h/2} = 1 + w^{h/2}` with `w = x+1`. Therefore

> ### `S_1 = C + w^{h/2}·D`, `C := Σ_{w≠w'} x^{w+2w'}` — **completely section-free**
>
> `D := U R_1 + Q_1`, depending only on the bit set `\{w : τ_w = 1\}`

Exact on 2176 sections. **The section enters at exactly one order, `w^{h/2}`, and nowhere else.**

## 4. The closure `[P]`

> ### If `\mathrm{ord}_w(C) < h/2` then `S_1 ≠ 0` for **every** section, so `e_3(T) ≠ 0` — the corner layer is closed on that family with **no section analysis at all**.

| `h` | `W` | `\mathrm{ord}_w(C)` | `h/2` | |
|---|---|---|---|---|
| 8 | `\{0,1,2\}` | 4 | 4 | boundary |
| 8 | `\{0,1,3\}` | 4 | 4 | boundary |
| 16 | `\{0,2,4\}` | 8 | 8 | boundary |
| 16 | `\{0,1,3\}` | **4** | 8 | **closed** |
| 16 | `\{1,2,5\}` | **6** | 8 | **closed** |
| 16 | `\{0,1,2,5\}` | **2** | 8 | **closed** |
| 32 | `\{0,2,6\}` | **8** | 16 | **closed** |
| 32 | `\{0,1,3,7\}` | **1** | 16 | **closed** |
| 32 | `\{0,1,2,3,8\}` | **4** | 16 | **closed** |
| 32 | `\{1,5,9,13\}` | **12** | 16 | **closed** |

**7 of 10 families closed outright.** The three boundary cases are the smallest ones; the closure
looks easier, not harder, as `h` grows relative to `W` — consistent with `C` being a sum of
`m(m−1)` monomials in `ℤ/h`, which spreads as `h` grows.

## 5. The residue, stated exactly

The whole remaining question at this layer is the **single boundary order** `\mathrm{ord}_w(C) = h/2`,
where the section term `w^{h/2}D` can interfere with `C`'s leading term. Measured there: **`S_1`
never vanishes, 0 of 2176 sections.**

So `j = 3` on the periodic corner is reduced from "a statement about `2^{2m}` sections" to
"**one order of one section-free polynomial**" — and, at the boundary, to whether a rank-1
perturbation in a chain ring can cancel a fixed leading term.

## 6. What this is and is not

**Is:** a proof, for every `h` and every `W` with `\mathrm{ord}_w(C) < h/2`, that the corner layer
cannot vanish — obtained by an exact identity and a collapse, not by measurement.

**Is not:** a closure of the corner. This is the `j = 3` layer of the **half-periodic** sub-family.
`THE_CORNER_20260917` §4 shows the corner is not all periodic (8 of 200 at `h = 16`, `|V| ≤ 9`).

## Fence

§§2–4 are proofs holding for every `h`, `W` and section, with no conductor bound and no Weber. The
table in §4 is `[T]` on the listed families; the claim that closure gets easier as `h` grows is a
**reading of that table, not a theorem**. §5's boundary non-vanishing is `[M]` over 2176 sections and
is the open point.

**The prize is not proved.**
