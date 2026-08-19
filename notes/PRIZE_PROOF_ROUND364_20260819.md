# THE PRIZE — ROUND 364 (derived, then measured): **the `γ`-image is an equivariant *shadow*, its spheres are torsion cosets of `μ_{n/g}` inside `𝔽_p^×`, and its grain at the prize's own shape is exactly `4`** — **(364-A, proved)** for the rung-2 monomial pencil `(x^{s_0+j-1},\,x^{s_0-2})` the bad set is the image of one map on one locus: in complement coordinates `T = S^c` the family is the hyperplane section `\;ℱ_j = \{T : e_j(T) = 0\}\;` and the challenge is the **next address coordinate** `\;γ = Φ(T) = (-1)^je_{j+1}(T)\;` (the hook Schur `s_{(j,1)}` collapsing on the locus) — so **T4 bounds a shadow, not a family**; **(364-B, proved)** `Φ` is `μ_n`-**equivariant of weight `j+1`**, `Φ(ζT) = ζ^{j+1}Φ(T)`, hence `\;Φ(ℱ_j)\setminus\{0\}\;` is an exact union of cosets of `\;μ_{n/g},\ g = \gcd(j+1,n)\;` — the image is **quantised to a grain**, and `\;\#\text{bad }γ \le 1 + \tfrac ng\,\#\mathrm{orb}_{μ_n}(ℱ_j) = 1 + \tfrac{τ}{g}|ℱ_j|\;` (`τ = n/`orbit size) — **verified exactly in `21/21` measured rows and consistent with all `14` of R361-B**; **(364-C, proved)** at the prize's own shape — rate `ρ = k/n = 1/2` *exactly* and rung `a = 2`, i.e. `k = n/2`, `s_0 = n/2+2`, `m = |T| = n/2-2` — the middle index is `j = m/2 = n/4-1`, so the weight is `j+1 = n/4`, `g = n/4`, and **the grain is `4` at every order** (measured `4/4`): the middle-`e` family's `n/4`-fold gain is divided by exactly `n/4` in its image — **gain and discount are the same number**; **(364-D, the correction)** R362/R363 measured at `m = n/2`, which is rate `\tfrac12-\tfrac2n`, **not** the prize's shape; there the weight is `n/4+1`, coprime to `n` at two-powers, so the grain is `n` instead of `4` — **R363's `6`-bit alarm was that factor `n/4 = 64`**, and re-measured *at the prize's shape* the middle-vs-antipodal gap is `-0.53, -0.15, +0.61, +2.06` bits at `n = 12,16,20,24` (against `0.00, 2.46, 2.43, 4.16` before), with the middle pencil **losing** at both two-power orders computable so far; **(364-F)** `p`-independent `8/8` at `p ≈ 10^6` vs `10^9`, and **O1 (`R125FamilyCount`) holds exactly** at the prize shape for `n = 12,16,20` (`15 = \binom62`, `56 = \binom83`, `210 = \binom{10}4`), failing at `n = 24` only through `3 \mid n` species that `n = 256` cannot have; **(364-G)** the live threat is therefore **not** the grain but the **family's excess over its reflection prediction** — measured `1.75×, 2.69×, 4.98×, 5.23×` at `n = 16,20,24,28` against a rigorous budget of
`2^{2.85} = 7.2×` (and `\sim34×` once the measured degeneracy `D ≈ 3`–`5` is granted)

**2026-08-19.** Derived first, then measured, per standing instruction. Script:
`experiments/gamma_image_rate_half_20260819.py`. Answers the question "what is the `γ`-image,
which face does it live on, what makes it grow" and, in doing so, retracts the shape on which
R362/R363 raised the alarm.

---

## 1. 364-A — what the `γ`-image *is* [proved]

Rung `a = 2`, code `= \{\deg < k\}`, `k = s_0-2`, threshold `|S| = s_0`, pencil
`f_1 = x^{d_1}`, `f_2 = x^{s_0-2}`, `d_1 = s_0+j-1`.

`f_1 + γf_2` agrees with a codeword on `S` iff its degree-`<s_0` interpolant has degree `< s_0-2`,
i.e. iff the two top coefficients of `x^{d_1} \bmod V_S` (plus `γ` in the second) vanish. Those
coefficients are classical:

> `\;[x^{s_0-1}]\,\bigl(x^{s_0+r} \bmod V_S\bigr) = h_{r+1}(S),\qquad
>   [x^{s_0-2}]\,\bigl(x^{s_0+r} \bmod V_S\bigr) = -\,s_{(r+1,1)}(S) = -\bigl(h_{r+1}e_1-h_{r+2}\bigr)(S).`

So the two conditions are `h_j(S) = 0` and `γ = -\,s_{(j,1)}(S)`, and **on the locus the hook
collapses**: `s_{(j,1)} = h_je_1 - h_{j+1} = -h_{j+1}`. Passing to the complement by R320
(`h_r(S) = (-1)^re_r(T)`, `T = S^c`, `r < n`):

> ### `\;ℱ_j = \{\,T ⊂ μ_n,\ |T| = m,\ e_j(T) = 0\,\},\qquad Φ(T) = (-1)^j\,e_{j+1}(T),\qquad \#\text{bad }γ = |Φ(ℱ_j)|.`

**The family is one hyperplane section of the address torus; the `γ`-image is its shadow on the
next address coordinate.** That is the whole content of a pencil's bad set: *read coordinate
`j+1` where coordinate `j` dies.* (Checked against R361-A's independently derived pencil, and
against brute force through the reproduction of every number in R362/R363's tables.)

## 2. 364-B — which face the spheres live on: **torsion cosets in `𝔽_p^×`** [proved]

`μ_n` acts on subsets by rotation, `T \mapsto ζT`, and `e_r(ζT) = ζ^re_r(T)`. Hence

* `ℱ_j` is **invariant** (the condition `e_j = 0` is homogeneous), and
* `Φ` is **equivariant of weight `j+1`**: `Φ(ζT) = ζ^{j+1}Φ(T)`.

The character `ζ \mapsto ζ^{j+1}` has image `μ_{n/g}`, `g = \gcd(j+1,n)`. Therefore

> ### `\;Φ(ℱ_j)\setminus\{0\}\;` is an **exact union of `μ_{n/g}`-cosets**, and
> ### `\;\#\text{bad }γ \;\le\; 1 + \frac ng\,\#\mathrm{orb}_{μ_n}(ℱ_j)\;=\;1 + \frac{τ}{g}\,|ℱ_j|,\qquad τ = \frac{n}{\text{orbit size}}.`

So the `γ`-image does **not** live on the crystal face (subsets of `μ_n`, lattice points of `𝔭`).
It lives on the pencil's **challenge line**, inside `𝔽_p^×`, and its spheres are **shells of the
multiplicative torsion** — the same `μ_n ⊂ 𝔽_p^×` the domain is made of, seen one level up.
Each realised `γ` drags its entire `μ_{n/g}`-orbit with it; the image is **quantised to grain
`n/g`**, plus at most the single fixed point `γ = 0` (the pole of the line).

**Measured `21/21`**: in every row of the run the image is *exactly* a union of `μ_{n/g}`-cosets
(column `exact`), and every image size is `ε + (n/g)\cdot N`, `ε ∈ \{0,1\}`. Re-reading R361-B's
fourteen rows with the same rule (`weight = j` there) gives `14/14` as well — including the
oddities `35 = 5\cdot 7`, `462 = 42\cdot 11`, `117 = 13\cdot 9`, `289 = 1+24\cdot12`.

## 3. 364-C — the grain at the prize is `4`, and it cancels the gain [proved]

The prize's answer point is `k = 128`, `s_0 = 130`, `δ^* = 126/256`, i.e. **rate exactly `1/2`,
rung exactly `2`**, so the scale models must take

> `\;k = n/2,\qquad s_0 = n/2+2,\qquad m = |T| = n/2-2,\qquad δ = \tfrac12-\tfrac2n.`

Then the middle index is `j = m/2 = n/4-1`, the `γ`-weight is `j+1 = n/4`, and since `n/4 \mid n`,

> ### `\;g = \gcd(n/4,\,n) = n/4,\qquad \textbf{grain} = n/g = 4\quad\text{for every }4 \mid n.`

Measured `4/4` (`n = 12,16,20,24`). Now compare the two structured pencils at `n = 256`:

| pencil | family | `|ℱ|` | `τ` | `g` | grain | `\#\text{bad }γ \lesssim |ℱ|τ/g` |
|---|---|---|---|---|---|---|
| **antipodal** `j=1` | `e_1(T)=0` | `\binom{128}{63}` | `2` (stabiliser `⟨-1⟩`) | `2` | `128` | `\binom{128}{63} = 2^{124.15}` |
| **middle** `j=63` | `e_{63}(T)=0` | `\tfrac n4\binom{128}{63} = 2^{130.15}` | `1` | `\mathbf{64}` | `\mathbf 4` | `\binom{128}{63} = 2^{124.15}` |

> ### **The middle-`e` family's `n/4 = 64`-fold gain is exactly its own discount.** Both pencils land on the *same* number `\binom{128}{63} = \binom{128}{65} = 2^{124.15}` — the campaign's crystal count — and T4's margin against `ε^*|𝔽| = 2^{127}` is back to `2.85` bits.

The structural gap between the two is then `\log_2(τ_{\rm anti}/τ_{\rm mid}) = 1` bit, **constant
in `n`**, not `\log_2(n/4)`.

## 4. 364-D — the correction: R362/R363 measured the wrong shape

Those rounds fixed `m = n/2`, i.e. `s_0 = n/2`, `k = n/2-2` — rate `\tfrac12-\tfrac2n`, **not**
`1/2`. There the middle weight is `n/4+1`, which is **coprime to `n` at two-powers**, so:

| shape | `m` | rate | middle weight | `g` | **grain** at `n=16 / 24 / 256` |
|---|---|---|---|---|---|
| R362/R363 | `n/2` | `\tfrac12-\tfrac2n` | `n/4+1` | often `1` | `16 / 24 / 256` |
| **prize** | `n/2-2` | `\mathbf{1/2}` | `n/4` | `n/4` | `\mathbf{4 / 4 / 4}` |

**A shift of `2` in `m` moves the grain by a factor `n/4 = 64` at the prize — which is precisely
R363's `6`-bit alarm.** Re-measured at the prize's shape (exhaustive, `p`-independent):

| `n` | `s_0` | `k` | `m` | crystal `\binom{n/2}{m/2}` | `|ℱ_1| / |Φ(ℱ_1)|` | `|ℱ_{\rm mid}| / |Φ(ℱ_{\rm mid})|` | grain | **gap (bits)** | old gap |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 8 | 6 | 4 | 15 | 15 / **13** | 51 / 9 | 4 | **`-0.53`** | `0.00` |
| **16** | 10 | 8 | 6 | 56 | 56 / **40** | 392 / 36 | 4 | **`-0.15`** | `2.46` |
| 20 | 12 | 10 | 8 | 210 | 210 / 121 | 2820 / **185** | 4 | **`+0.61`** | `2.43` |
| 24 | 14 | 12 | 10 | 792 | 1152 / 289 | 23640 / **1209** | 4 | **`+2.06`** | `4.16` |
| 28 | 16 | 14 | 12 | 3003 | 3003 / 1093 | 110047 / **3281** | 4 | **`+1.59`** | — |

At both two-power orders reachable so far the **antipodal pencil wins** (`\arg\max_j |Φ| = 1` at
`n = 12, 16`); the middle only takes the lead at `n = 20, 24`, whose surplus is `3 \mid n` and
`8 \mid n` species, and the sequence **turns back down at `n = 28`** (`+1.59`) — consistent with a
constant `1`-bit structural gap plus order-dependent species, and inconsistent with R363's
`\log_2(n/4)` reading. `n = 32` is running.

## 5. 364-E — T4 in miniature: the image never clears the crystal

Maximising over **all** `j` (i.e. over every rung-2 monomial pencil of this shape) at each order,
and comparing with the campaign's own crystal count `\binom{n/2}{m/2}`:

| `n` | 12 | 16 | 20 | 24 | 28 |
|---|---|---|---|---|---|
| `\arg\max_j` | `1` | `1` | `4` (mid) | `5` (mid) | `6` (mid) |
| `\max_j |Φ(ℱ_j)|` | 13 | 40 | 185 | 1209 | 3281 |
| crystal `\binom{n/2}{m/2}` | 15 | 56 | 210 | 792 | 3003 |
| **bits over crystal** | `-0.21` | `-0.49` | `-0.18` | **`+0.61`** | `+0.13` |

> ### Exhaustively, at five orders, **no rung-2 monomial pencil's `γ`-image exceeds the crystal count by more than `0.61` bits.** The prize's margin is `2.85`.

This is the closest thing the campaign has to direct evidence for T4, and it is measured at the
prize's own rate and rung. It is *evidence*, not a bound: five small orders, monomial pencils only.

## 6. 364-F — two side results

* **`p`-independence `8/8`.** `|ℱ|` and `|Φ(ℱ)|` are identical at `p ≈ 10^6` and `p ≈ 10^9` for
  `n = 12,16,20,24`, both pencils. The families are structural, not background (R142's inflation
  is absent at these `p`).
* **O1 (`R125FamilyCount`) confirmed at the prize's shape.** `|\{T : e_1(T)=0\}| = \binom{n/2}{m/2}`
  *exactly* at `n = 12, 16, 20, 28` (`15, 56, 210, 3003`). At `n = 24` it reads `1152 > 792`, the excess
  being `μ_3`-coset unions — a species that cannot exist at `n = 256` (`3 \nmid 256`). This is the
  first direct check of O1 at rate `1/2` and rung `2`.

## 7. 364-G — what actually makes the image grow

> ### `\;|Φ(ℱ_j)| \;=\; ε \;+\; \underbrace{\tfrac ng}_{\textbf{grain (arithmetic: a gcd)}} \times \underbrace{N}_{\textbf{orbits realised (combinatorial)}},\qquad N = \#\mathrm{orb}(ℱ_j)/D,`

with `D` the fibre degeneracy — measured `1.40`–`3.38` (antipodal) and `2.50`–`3.37` (middle),
never large. Growth therefore has exactly **two knobs and one damper**:

1. **grain `n/\gcd(j+1,n)`** — free, arithmetic, and *maximally hostile to the attacker at the
   prize's shape* (`4`, the minimum) precisely at the index where the family is largest;
2. **orbit count `|ℱ_j|/n`** — combinatorial, and the only place growth can now come from;
3. **damper `D`** — small, and the only unexplained quantity.

Hence the live threat is the **family's excess over its reflection prediction `\tfrac n4\binom{n/2}{m/2}`**:

| `n` | 12 | 16 | 20 | 24 | 28 |
|---|---|---|---|---|---|
| excess factor | `1.13×` | `1.75×` | `2.69×` | `4.98×` | `5.23×` |
| in bits | `0.18` | `0.81` | `1.43` | `2.32` | `2.39` |

against a **rigorous** budget of `2^{2.85} = 7.2×` (the bound of 364-B takes `D ≥ 1`); granting the
measured degeneracy `D ≈ 3`–`5` the budget is `\sim34×`. The excess is still climbing, but its
increments are collapsing (`0.63, 0.62, 0.89, 0.07` bits) and `n = 24` is the `3 \mid n` outlier. **That number — the size of `\{T ⊂ μ_{256} : |T| = 126,\ e_{63}(T) = 0\}`
— is now the whole of T4's safety side**, and it is the generalised form of R361-C's obligation
T4-b. The grain question is closed.

## 8. Status

```
364-A  PROVED: the gamma-image = Phi(F_j), F_j = {e_j(T) = 0}, Phi = (-1)^j e_{j+1}(T).
       A shadow of a hyperplane section on the NEXT address coordinate.
364-B  PROVED: Phi is mu_n-equivariant of weight j+1 => image \ {0} is an exact union of
       mu_{n/g}-cosets, g = gcd(j+1,n); #bad gamma <= 1 + (tau/g)|F_j|.  Measured 21/21
       exact; R361-B's 14 rows also fit.
364-C  PROVED: at rate 1/2, rung 2, the middle weight is n/4, so the grain is 4 always --
       the n/4 family gain is exactly its own discount.  Both structured pencils land on
       C(128,63) = 2^124.15 at the prize; margin restored to 2.85 bits; structural gap 1 bit.
364-D  CORRECTION: R362/R363's shape was m = n/2 (rate 1/2 - 2/n), grain ~ n.  Re-measured
       at the prize's shape the gap is -0.53, -0.15, +0.61, +2.06, +1.59 -- antipodal WINS at
       both two-power orders so far, and the sequence turns back down.  R363's 6-bit alarm
       was the shape, not the mathematics.
364-E  MEASURED, exhaustive over all rung-2 monomial pencils at 5 orders: max gamma-image
       exceeds the crystal by at most +0.61 bits (prize margin 2.85).
364-F  p-independent 8/8; O1 exact at n = 12, 16, 20, 28 at the prize's own shape (fails only
       at n = 24, by mu_3 species that n = 256 cannot have).
364-G  The remaining growth is the FAMILY, not the grain: excess over the reflection
       prediction 1.13x .. 5.23x at n = 12..28 vs a rigorous 7.2x budget.
OPEN   |{T : |T| = 126, e_63(T) = 0}| at n = 256 (T4-b generalised); n = 32 running;
       and the standing (H)/287-B, T3, T5, PrizeFieldInhabited, O1, O2.
```

## Fences

364-A is proved modulo two classical coefficient identities (`h` and the hook `s_{(j,1)}` in the
reduction of `x^{s_0+r}` modulo `V_S`), which are verified symbolically at `r = 0, 1` here and
reproduce every measured number in R362/R363. 364-B is a two-line equivariance argument and is
airtight; the *bound* it yields uses `\#\mathrm{orb} \le τ|ℱ|/n` and is therefore only as good as
the family count. 364-C's cancellation is exact algebra (`m/2+1 = n/4` iff `s_0 = n/2+2`, which is
the prize's own point) — but the conclusion "both pencils land on `2^{124.15}`" additionally
assumes each family equals its structured prediction at `n = 256`, which is exactly obligation
T4-b/O1 and is **not proved**. 364-D/E's re-measurement is exhaustive at five orders, three of which
(`20, 24, 28`) carry species (`3 \mid n`, `8 \mid n`, `7 \mid n`) that `n = 256` cannot have; the
two-power line is `n = 12, 16` only, and `n = 32` is unfinished. 364-E is exhaustive over
*monomial* pencils of the shape `(x^{s_0+j-1}, x^{s_0-2})` only — general pencils reduce to R361-D's
Wronskian locus and are **not** covered. 364-G's "excess factor" trend is five points and is
**not** a bound. Nothing here re-opens or closes T3, T5, (H), or the Lean obligations.

**The prize is not proved.** But the alarm raised in R362–R363 was measured on a code of the wrong
rate: at the prize's own shape the middle-`e` attack's `n/4` gain is annihilated by an `n/4`
torsion collapse in its own `γ`-image, the two structured pencils tie at `\binom{128}{63}`, and
what remains of T4 is one count — how many `126`-subsets of `μ_{256}` have vanishing `63`rd
symmetric function.
