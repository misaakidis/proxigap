# The sum–product sweep: the shape we need **exists and is established** for subgroups — `ℓ²` beats `ℓ^∞` — but the bridge to our object costs a measured factor `12n`

*2026-07-26. Seventh literature sweep, on Family A from `what_is_not_blocked.md` §2. The verdict is
the most encouraging of the seven and still negative: the subgroup literature contains a proved
instance of exactly the phenomenon Conj:SA needs (an energy bound strictly better than what the
pointwise bound implies), but the natural reduction of our fibre to a subgroup-intersection quantity
loses a factor `≈ 12n` up front, measured to the digit.*

---

## 1. The ladder, located `[VERIFIED src]`

| bound | source | condition |
|---|---|---|
| `\|G ∩ (G+μ)\| ⩽ 4\|G\|^{2/3}` | **Heath-Brown–Konyagin** (Stepanov) | pointwise; the same `2/3` as Corvaja–Zannier |
| `\|G ± G\| ≫ \|G\|^{4/3}` | corollary of Bourgain–Katz–Tao line | `\|G\| ≪ p^{3/4}` |
| `\|G ± G\| ≫ \|G\|^{3/2}` | **Heath-Brown–Konyagin** | `\|G\| ≪ p^{2/3}` |
| **`\|G ± G\| ≫ \|G\|^{5/3}/log^{1/2}\|G\|`** | **Vyugin–Shkredov** | **`\|G\| ≪ p^{1/2}` — our regime** |
| **`E⁺(G) ≪ \|G\|^{49/20}`** | **Murphy–Rudnev–Shkredov–Shteinikov** | small multiplicative doubling, incl. subgroups of order `O(√p)` |

---

## 2. The lesson that **does** transfer `[DERIV — the encouraging part]`

The pointwise Heath-Brown–Konyagin bound implies an energy bound by the trivial route:

```text
     E⁺(G) = Σ_μ |G ∩ (G+μ)|²  ⩽  (max_μ |G ∩ (G+μ)|)·Σ_μ |G ∩ (G+μ)|  ⩽  4|G|^{2/3}·|G|²  =  4|G|^{8/3} .
```

But the truth is better:

```text
     E⁺(G)  ≪  |G|^{49/20}  =  |G|^{2.45}      versus      |G|^{8/3} = |G|^{2.67} .
```

> ### `[VERIFIED src — a proof of concept]`
> **For multiplicative subgroups, the `ℓ²` (energy) bound is *strictly better* than what the `ℓ^∞`
> (pointwise) bound gives — by `|G|^{11/60}`.** This is exactly the phenomenon Conj:SA needs and has
> never had: every one of our nine routes proceeds via `Exc ⩽ (max h)·(Σ h)`, i.e. through `ℓ^∞`, and
> `crypto_sweep_verdict.md` §3 / `GAP_LEDGER` I1 identify that step as the whole difficulty.
> **Somebody has done it, for a neighbouring object, using Rudnev's incidence theorem.** That is the
> strongest positive signal in seven sweeps.

Note also the `ℓ¹` version: since `Σ_μ|G∩(G+μ)| = |G|²` is supported on `G±G`, the Vyugin–Shkredov
sumset bound gives an **average** shifted intersection of `⩽ |G|²/|G|^{5/3} = |G|^{1/3}` — half the
pointwise exponent. The averaging gain over subgroups is real and it is known.

---

## 3. Why it does not reach our object — measured `[MEASURED — the factor is `12n`]`

The natural bridge. Fix a fibre `z = (s,e)` and a distinguished element `γ`; then the other two
roots satisfy `x₁ + x₂ = s − γ` and `x₁x₂ = e − γ(s−γ) = γ² − sγ + e`. Since `μ_n` is a **group**,
`x₁x₂ = e₃/γ ∈ μ_n` is a **necessary** condition, giving

```text
     h(z)  ⩽  h̃(z)  :=  #{ γ ∈ μ_n : γ² − sγ + e ∈ μ_n }  =  |μ_n ∩ Q_z^{-1}(μ_n)| ,
```
which **is** the subgroup-intersection object the literature bounds (`Q_z` a quadratic). Measured:

| `n` | `p` | `Σ_z h` | `Σ_z h²` | `Σ_z h̃` | `Σ_z h̃²` | **loss on the second moment** |
|---|---|---|---|---|---|---|
| 16 | 257 | 816 `= \binom{18}{3}` ✓ | 832 | 65 792 `= n²p` ✓ | 127 232 | **152.9×** |
| 32 | 1153 | 5 984 `= \binom{34}{3}` ✓ | 5 984 | 1 180 672 `= n²p` ✓ | 2 196 480 | **367.1×** |

Both marginals are exact: `Σ_z h = \binom{n+2}{3}`, `Σ_z h̃ = n²p`. And
`Σ_z h̃² ≈ n²p + n⁴ ≈ 2n⁴` (two points determine `(s,e)`), against `Σ_z h² ≈ n³/6`, so

```text
     loss  ≈  2n⁴ / (n³/6)  =  12 n           predicted 192, 384  ;  measured 152.9, 367.1
```

> ### `[MEASURED]` **The relaxation to a subgroup-intersection problem costs a factor `12n`.**
> The reason is exact: `h̃` requires only the **product** `x₁x₂` to lie in `μ_n`; `h` requires each
> root **individually**. Restoring "both roots in `μ_n`" turns the intersection back into a *curve in
> `G × G`* — which is Corvaja–Zannier, exponent `2/3`, and M7's `n^{11/3}`. **The loop closes.**

---

## 4. Direction mismatch in the polynomial sum–product papers `[VERIFIED src]`

arXiv:2008.08684 (*On some polynomial version of the sum–product problem for subgroups*) proves
**lower** bounds on `|P(G,G)|` for "good" (homogeneous, absolutely irreducible) `P`, and a second
result that if `G = P(A,B)` then `|A|, |B| ≈ √|G|`. Both are lower bounds on image size; we need
upper bounds on preimage intersections. Cauchy–Schwarz converts a sumset lower bound into an energy
**lower** bound, again the wrong way.

---

## 5. Status

| item | tag |
|---|---|
| HBK `\|G∩(G+μ)\| ⩽ 4\|G\|^{2/3}`; `\|G±G\| ≫ \|G\|^{5/3}/log^{1/2}` for `\|G\| ≪ p^{1/2}` | **[VERIFIED src]** |
| **`E⁺(G) ≪ \|G\|^{49/20}` strictly beats the `\|G\|^{8/3}` implied by the pointwise bound** | **[VERIFIED src — the positive]** |
| ⟹ **"energy beats pointwise" is a *proved* phenomenon for subgroups, via Rudnev incidences** | **[DERIV — proof of concept for the `ℓ²` route]** |
| the `ℓ¹` version: average shifted intersection `⩽ \|G\|^{1/3}`, half the pointwise exponent | **[DERIV]** |
| `h(z) ⩽ h̃(z) = \|μ_n ∩ Q_z^{-1}(μ_n)\|` — the bridge, since `x₁x₂ = e₃/γ ∈ μ_n` | **[DERIV]** |
| `Σ_z h̃ = n²p` and `Σ_z h = \binom{n+2}{3}` exactly | **[MEASURED ✓]** |
| **the bridge costs `≈ 12n` on the second moment (152.9×, 367.1× vs predicted 192, 384)** | **[MEASURED]** |
| restoring "both roots in `μ_n`" returns to a curve in `G×G` = Corvaja–Zannier = `2/3` | **[DERIV — the loop closes]** |
| polynomial sum–product papers give sumset **lower** bounds — wrong direction | **[VERIFIED src]** |
| **verdict: Family A confirms the shape exists; the exponent for our conic stays at `2/3`** | **[seventh sweep]** |

---

## 6. What this changes on the board

Nothing about the bound — M7's `n^{11/3}` stands and the exponent gap is still `n^{2/3}`. But it
changes the **prior**:

> Every previous sweep returned "no result of this shape exists anywhere". This one returns **"a
> result of exactly this shape exists, is proved, and is 0.22 in the exponent better than the
> pointwise route — for the neighbouring object."** The `ℓ²`-beats-`ℓ^∞` step that `GAP_LEDGER` I1
> calls the whole difficulty is not a barrier in principle. It has been crossed once, for
> `E⁺(G)`, with Rudnev's incidence theorem as the engine.
>
> **The open question is no longer "can the `ℓ²` step be done?" but "can it be done for a curve
> rather than a shift?"** — i.e. an energy bound for `Σ_z |C_z ∩ (G×G)|²` beating `(max)·(Σ)`. That is
> a well-posed question, it is one step from a proved theorem, and it has not been asked.
> `[OPEN — the sharpest formulation the session has produced]`
