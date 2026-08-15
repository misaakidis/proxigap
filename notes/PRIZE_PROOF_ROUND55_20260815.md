# THE PRIZE, RIGOROUSLY — ROUND 55: the elementary translation — centring, reflection conditions, and accidental absences
**2026-08-15.** Flagged: the elementary physical crystallography — the first-course material — had
been skipped in favour of the advanced apparatus. It had, and stating it reorganises the whole
programme. **This is the note that should have come first.**

> **The crystals are centred lattices. The band condition is the systematic-absence rule. `d₀` is the
> centring index. And the prize's open question is the standard undergraduate warning: _are these
> absences systematic, or accidental?_**

---

## 1. The structure factor of a lattice with a basis

For a set that is a coset `c·μ_d` of a subgroup:

> `F(r) = Σ_{x ∈ cμ_d} x^r = c^r · Σ_{ζ ∈ μ_d} ζ^r = c^r · d · [d ∣ r]`

That is the centring calculation from any first course, verbatim. For body-centred cubic the basis is
`{(0,0,0), (½,½,½)}` and `F = f(1 + (−1)^{h+k+l})`, zero unless `h+k+l` is even — **a character
summed over a subgroup, vanishing unless the character is trivial on that subgroup.** Same identity,
same one-line proof.

So:

| crystallography | here |
|---|---|
| centred lattice, centring index `d` | a union of `μ_d`-cosets |
| **reflection condition** (`h+k+l` even for I, etc.) | **`r ≡ 0 mod d`** |
| centring thins the reciprocal lattice by `d` | `F̂` supported on `dℤ_n` |
| lattice sum × basis structure factor | `[d·(d∣r)] × (c₁^r − c₂^r)` for a two-coset pair |
| the 14 Bravais types | one lattice type per divisor `d ∣ n` — Theorem R-X, in first-course terms |

**And `d₀` is the centring index.** The band `[1,w]` is systematically absent exactly when `d > w`, so
`d₀` — the least divisor of `n` exceeding `w`, the quantity this whole investigation is built on — is
**the least centring that pushes the first allowed reflection past the band.** Nothing more exotic
than that.

## 2. The prize, in first-course terms

Every course teaches the rule and then the caveat:

> *Systematic absences reveal lattice centring, glides and screws. But beware **accidental
> absences** — a structure factor can vanish because the basis happens to cancel, not because of
> symmetry.*

The prize is that caveat, made quantitative:

> **Can a structure have the low-order absences of a centred lattice without being centred?**

- **Yes it can, and the ones that do are exactly what the attacks use.** The known attack family is
  genuine centring — cosets of `μ_{d₀}` — which is why the threshold sits where it does.
- **The open question is whether anything else can**: whether an *accidental* cancellation can wipe
  out `w` consecutive low-order reflections at deployed parameters.

## 3. The textbook test, run

An undergraduate distinguishes the two cases by **looking beyond the band**: a centring absence
recurs at every forbidden index; an accidental one stops.

| specimen | allowed reflections | condition | absent beyond the band | verdict |
|---|---|---|---|---|
| two `μ_4` cosets | `4, 8, 12` | `r ≡ 0 mod 4` | **10 of 13** | **systematic** |
| antisymmetric | `1,3,5,…,15` | **`r` odd** | 6 of 13 | **systematic** (a screw condition) |
| generic sporadic | almost all `r` | none | **1 of 13** | **accidental** |

The middle row is worth its own line: `r` odd is precisely a **2₁ screw-axis condition** — `00l`
absent for `l` odd — and Theorem R-Y is that rule derived from scratch.

## 4. The characteristic-zero / mod-`p` split, in one sentence

All three specimens have the band absent **over `F_p`** — that is the hypothesis of the problem. Over
`ℂ`, only the crystal keeps it.

> **A crystal's absences are centring; a sporadic's are accidental — and an accidental absence is a
> coincidence of the basis structure factor at one wavelength.**

That single sentence reorganises most of what this investigation has proved:

| result | elementary statement |
|---|---|
| **R-C** (char 0) | over `ℂ` you cannot fake centring: `w` consecutive low-order reflections cannot be *accidentally* absent |
| **R-F** (finite line spectrum) | accidental absences are wavelength-specific; centring absences are not. R-F is that distinction made quantitative — the wavelengths are a finite computable list |
| **R-Y** (selection rule) | an antisymmetry is a screw axis, and gives the corresponding reflection condition |
| **R-X** (space groups) | the lattice types are the divisors of `n`; a configuration sits on one of them or on none |
| **R-A** (Galois orbits) | reflections at one fold level overlap and cannot be resolved — a powder-pattern fact (R54) |
| **R50/R51** (the counterexample) | an accidental absence *can* fake centring — but only when the lattice fills its ambient group, or nearly |

## 5. Why this reframing is worth having

It is not decoration. Three things become obvious that were laborious before.

1. **Why `d₀` and not `w+1`.** The centring index must *divide the lattice order*. `w+1` need not
   divide `n`; `d₀` is the least divisor that does and exceeds `w`. R47's proof — `s ≤ w+1` forces a
   coset, hence `s ∣ n`, hence `s ≥ d₀` — is exactly this, and reads in one line once the object is
   named a centring.
2. **Why the contiguous band is the strongest** (R45). Absences are a *reflection condition*, and a
   condition is only as strong as the number of independent reflection classes it kills. `[1,w]`
   contains `2^ℓ` for every level, so it kills one class at every centring depth; `w` odd rows all
   fall in the same class.
3. **Why counting fails** (`MILE.NO.COUNTING`). Centring is a symmetry, and symmetry-forced absences
   are not rare events — they carry no entropy cost. A first moment prices every absence as a
   coincidence and therefore cannot see the centred family at all. That is the whole of "structure is
   invisible to counting", in the language of a first course.

## 6. Fences

§1's identity is elementary and verified by the reflection lists in §3, which are computed exactly
over `ℂ` for one specimen of each class at `(n,w,a,p) = (16,2,4,17)`. The "absent beyond the band"
counts are over the `13` reflections `r = 3..15` and are illustrative of the test, not a statistical
claim — one specimen per class. §4's table restates results proved elsewhere in elementary language
and establishes nothing new. §5's three readings are explanations of existing results, not new
results. **The prize is not proved.**
