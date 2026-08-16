# CHECK — is the centre of mass of the sporadics the origin?
**2026-08-16.** Asked directly. There are **two** origins in play and the answers differ — and the
difference turns out to be exactly the crystal/sporadic dichotomy.

> **MOD `p`: YES, exactly and by construction.** `p_1(S) = Σ_{x∈S}x = 0` **is** the first band
> condition. Verified over all 105 of R84's sporadics at `(256,257,4,7)`: the set of values of
> `p_1` is `{0}`.
>
> **IN `ℂ`: NO, and never.** `β_S := Σ_{i∈S}ζ_n^i` is a **nonzero** algebraic integer, because
> `ζ^i`, `i < φ(n)`, are a `ℤ`-basis of `ℤ[ζ_n]`. Measured: `|β_S| ∈ [0.99, 3.19]` for the
> sporadics; `|β_d| ∈ [0.336, 6.256]` for the exceptional ternary vectors.
>
> **AND THE DISTANCE IS PINNED EXACTLY, BY A RAMANUJAN SUM.** For `n = 2^a`,
> `c_n(m) = Σ_{c∈(ℤ/n)^×}ζ^{cm}` equals `φ(n)` if `n ∣ m`, `−n/2` if `m ≡ n/2`, and `0` otherwise.
> Hence
>
> > **`Σ_{c∈(ℤ/n)^×} |σ_c(β_S)|² = (n/2)·(s − 2A)`,  `A` := # antipodal pairs `{i, i+n/2} ⊆ S`,**
> >
> > so **RMS over conjugates `= √(s − 2A)`** — pure random-walk scaling.
>
> **AND THAT IS THE DICHOTOMY:**
>
> > **the complex centre of mass is the origin ⟺ `s = 2A` ⟺ `S` is a union of antipodal pairs
> > ⟺ `S` is the CRYSTAL.**
>
> **The sporadics are exactly the configurations whose complex centre of mass is *not* the origin.**

---

## 1. The measurements

**R84's sporadics** — 105 sets (15 rotation orbits) at `(n,p,w,s) = (256,257,4,7)`:

| | `\|β_S\|` | RMS over the 128 conjugates | `√s` |
|---|---|---|---|
| typical set | 0.99 – 3.19 | **2.6458 `= √7`** | 2.6458 |
| one set | — | **2.2361 `= √5`** | — |

Mean of RMS² over all 105 = **6.8667**, against `s = 7`. The identity gives `s − 2A`, so
`mean A = 0.0667 = 7/105` — **exactly one orbit's worth of sets contains a single antipodal pair**,
and every other sporadic is antipodal-free.

**The exceptional ternary vectors** (`d ∈ {−1,0,1}^{n/2}`, `Σ d_iα^i ≡ 0 mod p`):

| `(n,p)` | `#d ∈ L_p` | `Σ_i d_i = 0` ? | `\|β_d\|` range | `RMS²/‖d‖₀` |
|---|---|---|---|---|
| (16,193) | 32 | 4/32 | [2.473, 3.231] | **1.0** |
| (16,353) | 32 | 2/32 | [2.642, 2.805] | **1.0** |
| (16,577) | 16 | 2/16 | [2.601, 2.601] | **1.0** |
| (32,41281) | 1,152 | 124/1152 | [0.336, 6.256] | **1.0** |

`RMS²/‖d‖₀ = 1.0` **exactly**, in all 1,232 cases — confirming R98's Theorem 98.1 with **no
correction term**, because ternary vectors are indexed by `i < n/2` and therefore contain **no**
antipodal pair (`A = 0` automatically). The two identities are one.

**And there is no hidden balance condition**: `Σ_i d_i = 0` holds in only ~11% of cases
(124/1152), i.e. at chance level.

## 2. What it means

> **The sporadics sit at exactly random-walk distance `√s` from the origin in `ℂ`, and reach the
> origin only after reduction mod `p`.**

They are **arithmetically special, not geometrically special**. That is the precise sense in which
"exceptional prime" (R84/R85/R96) is the right name for them and "geometric structure" is the wrong
one — and it is why every geometric route checked (MMP, R99; secants and Bézout, R101 §3) came back
empty while the arithmetic ones did not.

It also gives the crystal its cleanest characterisation yet, which is worth stating on its own:

> **crystal ⟺ complex centre of mass at the origin; sporadic ⟺ complex centre of mass elsewhere,
> at RMS distance `√(s−2A)`.**

R87's law, R90's phase-free term and R98's norm identity are three consequences of that one
geometric fact.

## 3. Fences

The Ramanujan-sum identity is exact and elementary (the three-case evaluation of `c_n(m)` for
`n = 2^a`); it is verified against the measurements to the digit (`√7`, `√5`, mean 6.8667). The
`|β|` ranges are from the sampled sets shown plus the full ternary enumerations, both exhaustive at
their cells. The `Σ_i d_i` statistic is reported as *not* a constraint; the ~11% rate was not tested
against an exact null. §2's reading ("arithmetically not geometrically special") is an
interpretation of the identity, though a tight one. **Nothing here bounds anything; it answers a
structural question. The prize is not proved.**
