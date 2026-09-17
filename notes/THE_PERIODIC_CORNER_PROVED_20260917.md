# The periodic corner, proved: the section enters only through units

*2026-09-17. Harness `experiments/ns1003ez_periodiccorner.py` (`PASS P1 … P5`). A proof of `(K1)` on
the half-periodic corner family at every layer whose leading binomial is odd — 16 layers covered, 4
residual. **The general corner is not closed, and the prize is not proved.***

---

## 1. The factorisation

Let `V = W ⊕ \{0, h/2\}` be half-periodic, `|W| = m`, and let `T` be **any** section. Put
`𝔦 := ζ^{h/2}`, a primitive 4th root (`𝔦² = ζ^h = −1`). The two lifts of `w` and of `w+h/2` carry
independent signs, and they pair:

> `(1 + ε_w ζ^w Y)(1 + δ_w 𝔦 ζ^w Y) = 1 + c_w ζ^w Y + u_w ζ^{2w} Y²`,
> `c_w = ε_w + δ_w 𝔦`, `u_w = 𝔦 ε_w δ_w` (a **unit**)
>
> ### `E_T(Y) = ∏_{w∈W} \big[\,1 + c_w ζ^w Y + u_w ζ^{2w} Y^2\,\big]`

## 2. `v(c_w) = h/2` exactly `[P]`

`c_w = ε_w(1 + ε_wδ_w𝔦)`, and `v(1 ± 𝔦) = v(1 − ζ^{h/2\,(+h)}) = 2^{v₂(h/2)} = h/2`. Verified at
`h = 8, 16, 32`. Moreover `1+𝔦 = 𝔦(1−𝔦)`, so **`c_w = (1−𝔦)·ρ_w` with `ρ_w` an 8th root of unity.**

## 3. The mechanism: the section moves only units `[P]`

Expand with `a` linear picks and `b` quadratic, `a + 2b = j`. The `a`-group carries `(1−𝔦)^a`, so

> `v(a\text{-group}) ≥ a·h/2`, and `a ≡ j \pmod 2`

— minimal `a` is `0` for `j` even, `1` for `j` odd. **The section appears only in `ρ_w` and `u_w`,
both roots of unity, and every root of unity is `≡ 1 \pmod π`.** Hence the leading term of the
`a`-minimal group mod `π` is a pure **count** — a binomial — with no section in it.

> ### (P3) Whenever that binomial is odd, for **every** section:
> ### `j` even ⟹ `v(e_j(T)) = 0` (binomial `\binom{m}{j/2}`)  ·  `j` odd ⟹ `v(e_j(T)) = h/2` (binomial `m\binom{m-1}{(j-1)/2}`)
> ### so `e_j(T) ≠ 0`, and `(K1)` holds on the whole family at that layer.

**16 layers covered** across `(h,W) = (8,\{0,1,2\}), (16,\{0,2,4\}), (16,\{0,1,3\}), (32,\{0,2,6\})`.

## 4. Section-independence, measured `[T]`

Stronger than the proof needs, and worth recording: **the valuation spectrum over all `2^{|V|}`
sections is a SINGLETON at every layer of every family tested** — including layers where the
leading binomial is even and P3 is silent. The section never moves the valuation on this family,
only the phase.

| `h` | `W` | `j=1` | `j=2` | `j=3` | `j=4` | `j=5` |
|---|---|---|---|---|---|---|
| 8 | `\{0,1,2\}` | 4 | 0 | **8** | 0 | 4 |
| 16 | `\{0,2,4\}` | 8 | 0 | **16** | 0 | 8 |
| 16 | `\{0,1,3\}` | 8 | 0 | **12** | 0 | 8 |

Every entry finite, every entry a singleton.

## 5. The residual, stated honestly

When the leading binomial is **even** the leading term vanishes and P3 says nothing. **That is
exactly the corner layer.** At `h = 8`, `W = \{0,1,2\}`, `j = 3`: the binomial is `3\binom{2}{1} = 6`,
even; `v = 8 = h` for all 64 sections — finite, so `(K1)` holds there, **but by measurement, not by
the proof**. 4 such layers in the tested families.

So the honest statement is: *the periodic corner is proved wherever the leading count is odd, and
the corner layer itself is exactly where the count is even.* Closing it needs the **next** term of
the expansion — which is the same "second-order" gap `THE_COMPLETE_CHAIN` §5 names for Frenkel.

## 6. Scope

This closes the **half-periodic** part of the corner only. `THE_CORNER_20260917.md` §4 shows the
corner is **not** all periodic — at `h = 16`, `|V| ≤ 9`, only 8 of 200 corner elements are periodic.
So this is a proof on a sub-family, not on the corner.

## Fence

§§1–3 are proofs, every `h`, every `W`, every section, no conductor bound and no Weber. §4 is `[T]`
over the tested families only. §5's residual layers are finite by computation at the stated
conductors and are **not** proved finite in general. §6 is the scope limit and it is the important
one.

**The prize is not proved.**
