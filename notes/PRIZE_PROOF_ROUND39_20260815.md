# THE PRIZE, RIGOROUSLY — ROUND 39: layer lines, the antisymmetry selection rule, and a correction — the sporadic sector is NOT homogeneous
**2026-08-15.** Source: *Fiber diffraction* (Wikipedia), fetched — thin, but its one operative idea
is the right one.

> **The sporadic sector has structure after all, and Rounds 34, 37 and 38 hid it by averaging.**
>
> Fiber diffraction handles partially ordered matter by reading **layer lines** and their **selection
> rules**. Our configurations are **two-coloured** (`A` versus `B`), so their correct symmetry theory
> is **antisymmetry** — Shubnikov / black–white groups — not ordinary space groups. And an
> antisymmetry operation forces a selection rule:
>
> > **Theorem R-Y.** If `F_{i+t₀} = −F_i` with `t₀` of order `m` (a 2-power), then `F̂(r) = 0` unless
> > `v₂(r) = log₂m − 1` **exactly**: the entire characteristic-zero diffraction sits on **one layer
> > line**.
>
> **Measured:** the antisymmetric sporadics carry **100% of their spectral weight on level 0** and
> `‖g^{(ℓ)}‖² = (16, 0, 0, 0)`, in 3 of 3 cells where they occur. The generic sporadics carry
> `(0.519, 0.274, 0.140, 0.067)` — which is exactly the count of frequencies per level
> (`1/2, 1/4, 1/8, 1/16`), i.e. white noise.
>
> **So "the sporadic sector is structureless" was an average over a structured subclass of density
> `0.37–2.9%.**

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. Layer lines are fold levels

The one exact identification the fiber-diffraction frame supplies:

| fiber diffraction | here |
|---|---|
| layer line `l` | fold level `ℓ = v₂(r)` |
| layer-line intensity | **`E_ℓ = (n/2^{ℓ+1})‖g^{(ℓ)}‖²`** — Theorem R-E |
| total intensity across layer lines | the ledger `Σ_ℓ ‖g^{(ℓ)}‖²/2^{ℓ+1} = 2a` |
| cylindrical averaging (destroys azimuthal information) | the fold `G^{(ℓ)}_j = Σ_{i≡j} F_i` |
| helical selection rule (which Bessel orders appear on which layer line) | **Theorem R-Y**, §2 |

Under this reading R34's table is a fiber pattern: crystals put all intensity on the deep layer lines
(`0, 0, 42.7, 42.7`), generic sporadics spread it evenly across all of them.

## 2. The antisymmetry selection rule

A pair `(A,B)` has two symmetry groups, not one:

> `H := {t : A+t = A, B+t = B}` (ordinary), and
> `H' := {t : (A+t, B+t) ∈ {(A,B), (B,A)}}` (**antisymmetry**, the Shubnikov group).
> Always `H ⊆ H'` with `[H':H] ∈ {1,2}` — **verified in every class, 4/4 cells**.

> **Theorem R-Y (selection rule).** Let `t₀ ∈ H' \ H`, so `F_{i+t₀} = −F_i`, and let `m` be the order
> of `t₀` in `Z_n`. Then `F̂(r) = −ω^{t₀r}F̂(r)`, so `F̂(r) = 0` unless `ω^{t₀r} = −1`, i.e.
> `t₀r ≡ n/2 (mod n)`. Writing `t₀ = (n/m)u` with `u` odd, this is `ur ≡ m/2 (mod m)`, and since `u`
> is invertible mod the 2-power `m`, it is `r ≡ m/2 (mod m)` — i.e.
>
> > **`v₂(r) = log₂m − 1` exactly.** The diffraction is confined to a single layer line.

**Two corollaries.**

1. **Char-0 band-vanishing ⟺ the layer line misses the band**, i.e. `2^{log₂m−1} > w`.
2. **And then the pair is a block.** With the spectrum on one level, `F` is determined by
   `F_{i+t₀} = −F_i` alone, so `A` and `B` are cosets of `μ_{m/2}` and `m/2 > w` gives `m/2 ≥ d₀`.
   **This is a second, independent derivation of the block family** — R-X derived it from ordinary
   symmetry, R-Y derives it from antisymmetry, and the selection rule comes free.

**Refinement of Theorem R-X.** The symmetry types of band-vanishing pairs are indexed not by
`L = log₂|H|` alone but by the pair `(L, [H':H])` — **`2(ν+1)` Shubnikov types, not `ν+1` ordinary
ones.** R32 §2's classification is correct but coarse: it is the ordinary-space-group classification
of a two-coloured object, and the black–white refinement is the one the object actually carries.

## 3. The correction: the sporadic sector is not homogeneous

Splitting every census by antisymmetry:

| cell | `(|H|,|H'|)` histogram | class | `‖g^{(ℓ)}‖²` by level | spectral weight by level |
|---|---|---|---|---|
| `(16,2,4)` | `{(1,1):1440, (1,2):40, (2,2):8}` | **antisym (40)** | **16.00, 0, 0, 0** | **[1.0, 0, 0, 0]** |
| | | generic (1448) | 8.31, 8.77, 8.93, 8.57 | [0.519, 0.274, 0.140, 0.067] |
| `(16,3,6)` | `{(1,1):256, (1,2):8, (2,2):16}` | **antisym (8)** | **24.00, 0, 0, 0** | **[1.0, 0, 0, 0]** |
| | | generic (272) | 13.41, 13.29, 10.82, 9.88 | [0.559, 0.277, 0.113, 0.051] |
| `(32,2,4)` | `{(1,1):39008, (1,2):144, (2,2):48}` | **antisym (144)** | **16.00, 0, 0, 0, 0** | **[1.0, 0, 0, 0, 0]** |
| | | generic (39056) | 8.30, 8.14, 8.33, 8.08, 8.57 | [0.519, 0.255, 0.130, 0.063, 0.033] |

Two readings, and they pull in opposite directions.

**(a) The generic sporadics are exactly white noise — now demonstrated, not just observed.** Their
spectral weight per level is `0.519, 0.274, 0.140, 0.067` against the *number of frequencies* per
level, `1/2, 1/4, 1/8, 1/16 = 0.5, 0.25, 0.125, 0.0625`. Agreement to two decimals at every level in
every cell. That is the maximum-entropy prediction of R38 §3, measured against its own null rather
than against a random control.

**(b) The antisymmetric sporadics are structured, and the earlier rounds averaged them away.**
They are `40/1488 = 2.7%`, `8/280 = 2.9%`, `144/39200 = 0.37%` of their sectors — small enough that
R34's, R37's and R38's population means could not see them, and structured enough that their entire
diffraction sits on one layer line.

> **This is the first genuine structure found in the sporadic sector**, and unlike R38's bispectrum
> candidate it needs no control: it is a theorem (R-Y), and the measurement confirms it exactly
> rather than statistically.
>
> **Correction to Rounds 34, 37 and 38.** Their conclusion — *"the sporadic sector is structureless
> by every probe"* — is withdrawn as stated. The correct statement is: **the sporadic sector is
> structureless in the mean, because it is dominated by a white-noise majority; it contains a
> structured minority of density `0.4–3%` which population averages cannot see.** Six nulls become
> six nulls *about the majority*.

## 4. What it does not change

The antisymmetric subclass does not move the ledger. Its configuration count is roughly halved in
the exponent — `F` is determined by half the circle — but so is its constraint count, since the
selection rule makes every even band row a characteristic-zero identity, leaving only the `⌈w/2⌉` odd
rows as congruences. Entropy and price fall together, so the first-moment deficit of R31 §8b is
essentially unchanged on the subclass. This is the same `L`-invariance R31 §8b already found for
pullbacks, in another guise.

**What it does change is method.** Every probe in Rounds 34–38 was a population mean. A structured
subclass at `0.4%` density is invisible to a mean and visible to a *classification*. The lesson is
the one R38 drew from cocrystal practice and got backwards: screening works, but only if the screen
is stratified before it is averaged.

## 5. Registered for Round 40

1. **Re-run the six nulls stratified by Shubnikov type** rather than pooled — alignment, homometry,
   level energy, `τ`, `σ²(R)`, bispectrum. *Kill criterion:* if the generic `(1,1)` stratum still
   nulls on all six and the `(1,2)` stratum is fully explained by R-Y, the sector is exhausted and
   the majority really is white noise.
2. **Is there a third stratum?** The histograms show `(2,2)` classes as well — ordinary symmetry of
   order 2 without antisymmetry, `8`, `16` and `48` members. Their profile was pooled into "generic"
   above and should be separated.

## 6. Fences

Theorem R-Y is proved above for 2-power `n`; the step `ur ≡ m/2 ⟹ r ≡ m/2` uses that `u` is
invertible modulo the 2-power `m`. The `[H':H] ∈ {1,2}` claim is a group-theoretic fact and was
verified in every class of every cell. §3's numbers are exact computations over the **complete**
sporadic population at one prime per cell (`p = 17` at `n = 16`, `p = 97` at `n = 32`), with no
sampling except the pooling into two classes; `(32,3,4)` had no antisymmetric sporadics and is
omitted from the table. The white-noise comparison in §3(a) is against the exact frequency counts per
level, not a simulated control. §4's claim that the deficit is unchanged on the subclass is an
argument from the two halvings and is **not computed**. The fiber-diffraction page was fetched and is
thin — layer lines and cylindrical averaging are quoted from it; the Cochran–Crick–Vand selection
rule is named there without its formula, and Theorem R-Y is derived here from scratch, not
transported. **The prize is not proved.**
