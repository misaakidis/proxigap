# THE PRIZE, RIGOROUSLY — ROUND 33: Barlow run and killed, and the sporadics are quasicrystals
**2026-08-15.** Registered work (R32 §4): run Barlow's extremal/packing principle. Source added:
*Timeline of crystallography* (Wikipedia), fetched and read.

> **Barlow's route is dead, and so is the direct-methods route, both killed by one measurement.**
> The AM-GM step inside Theorem R-S is **saturated by genuine specimens** — the best sporadic in each
> cell has `‖g‖^{φ(K)}/|N| = 1.03–1.32`, i.e. within 3–32% of equality — so the archimedean bound
> **cannot be improved**, and no positivity or atomicity constraint forbids the flat conjugate
> profile that attains it. Separately, the packing/kissing gain is `log₂(n/w) = 8–9` bits against a
> deficit of `88012`: short by a factor **11002**, for the same structural reason that killed Voigt's
> constant-counting at 2200 — **every symmetry- or packing-derived gain is logarithmic in `n` while
> the deficit is linear in `n`.**
>
> **The timeline's real contribution is elsewhere: Shechtman.** Under the IUCr's 1992 redefinition —
> *"any solid having an essentially discrete diffraction pattern"* — **our sporadics are
> quasicrystals**, and the historical lesson is a warning aimed exactly at this programme.

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. Barlow, run

### 1.1 The packing bound, and what it can buy

A sporadic drags its entire rotation orbit into the lattice `Λ_band(p)`: rotating `(A,B)` multiplies
`x_r` by the unit `ω^{rt}`, so band-vanishing is preserved, and by R-G the orbit has size `≥ n/|Stab|`
with `|Stab| ≤ w`. So `Λ` contains at least `n/w` vectors of squared norm `≤ 4a`. The packing bound
on lattice points in a ball — `#(Λ ∩ B(r)) ≤ (1 + 2r/λ₁)^h` with `λ₁ ≥ N(Λ)^{1/h}` — then yields a
contradiction only if the forced orbit exceeds that count. The gain is therefore

> **`log₂(n/w) = 8` bits at rate 1/2, `9` bits at rate 1/16**, against the first-moment deficit of
> `88012` bits (R31 §8b). **Short by a factor 11002.**

This is the third route to die with the same shape: symmetry quotient 40 bits (R32 §3), packing
8–9 bits, both against a deficit that is `Θ(n)`. **Any argument whose gain is `log` of a group order
or an orbit size is structurally too small here**, and that now covers the whole
symmetry-and-packing half of the crystallographic toolkit.

### 1.2 The measurement that kills improving the bound itself

Theorem R-S rests on one inequality: `|N(x)| ≤ ‖g‖^{φ(K)}`, from AM-GM over the conjugates, with
**equality iff all conjugate moduli are equal** — a flat interference fringe. If real band-vanishing
configurations could not be flat, the bound would improve. They can:

| cell | `p` | sporadics | **min `S`** | median `S` | fraction `S < 1.5` | violations |
|---|---|---|---|---|---|---|
| `(16,1,2)` | 17 | 336 | **1.121** | 3.765 | 0.095 | 0 |
| `(16,2,4)` | 17 | 1488 | **1.028** | 3.543 | 0.145 | 0 |
| `(16,3,6)` | 17 | 280 | **1.059** | 6.670 | 0.114 | 0 |
| `(16,4,6)` | 17 | 40 | **2.242** | 8.308 | 0.000 | 0 |
| `(32,3,4)` | 97 | 368 | **1.320** | 50.890 | 0.130 | 0 |

`S := ‖g^{(ℓ)}‖^{φ(K_ℓ)} / |N_{K_ℓ}(G^{(ℓ)})| ≥ 1`, taken in the subfield where the first accident
row lives. **`S` reaches 1.03**, and 10–15% of all sporadics sit below 1.5.

> **Consequence.** The archimedean step of R-S is essentially attained by genuine atomic
> configurations. Its `7.03×` shortfall at rate 1/2 is therefore **irreducible by any sharpening of
> the inequality** — only a different inequality could help.

*Correction recorded:* the first run of this measurement reported `S < 1`, which is impossible. The
cause was comparing `N_{Q(ζ_n)}(x_r)` — the norm over the **full** field — against the bound for the
**subfield** `K_ℓ = Q(ζ_{n/2^ℓ})` in which the row actually lives, where
`N_{Q(ζ_n)}(x) = N_{K_ℓ}(x)^{2^ℓ}`. Corrected above; zero violations after the fix.

### 1.3 And it kills direct methods too

The timeline's other candidate was **direct methods** (Karle–Hauptman 1950, Nobel 1985), whose
logical form is *"algebraic constraints from positivity and atomicity"*: the electron density is
non-negative and atomic, which constrains the phases. We have both properties — `1_A` and `1_B` are
non-negative atomic measures on `μ_n` — and they are genuinely unused.

But the only thing they could buy here is a prohibition on flat fringes, and §1.2 measures flat
fringes at `S = 1.028` **in real specimens built from actual subsets**. Positivity and atomicity are
already satisfied by those specimens. **Direct methods cannot forbid what atomic configurations
actually do.** Registered and closed in the same measurement.

## 2. The timeline's real contribution: the sporadics are quasicrystals

The 230 space groups (Fedorov, Schoenflies, Barlow, 1891–94) were a **complete** classification of
periodic point systems, and they were correct. In 1984 Shechtman found quasicrystals — *"no unit cell
and no periodic translational order but … a defined diffraction pattern"* — and in 1992 the IUCr
redefined a crystal as **"any solid having an essentially discrete diffraction pattern."**

Map that onto this problem exactly:

| crystallography | here |
|---|---|
| discrete diffraction pattern | the band condition `F̂(r) = 0`, `r ≤ w` |
| periodic translational order | rotation stabiliser `μ_{2^L}` with `2^L > w` |
| **crystal** (pre-1992) | the block/coset family — R32 Theorem R-X, `2^L > w` |
| **quasicrystal** (post-1992) | **the sporadics** — measured stabiliser 1, yet band-vanishing |
| the 230 space groups | R32 Theorem R-X: symmetry types are a chain of length `ν+1`, complete |

> **The warning is exact.** The space-group classification was complete *and correct* **and did not
> rule out quasicrystals**, because quasicrystals are not periodic point systems and were simply
> outside its quantifier. R32 §2 proves the analogous completeness here — and by the same token it
> **says nothing about the primitive stratum `L = 0`**, which is where every open question of this
> programme lives. Anyone tempted to read R-X as evidence for mechanism-completeness should read
> 1894–1984 first: ninety years of a complete classification that was complete about the wrong thing.

This is also the sharpest available statement of what the prize's open half *is*: **it asks whether
this code crystal admits quasicrystals at prize scale.** The corpus's "are the blocks the only
structured family" is that question in older vocabulary; Shechtman's answer in the physical case was
*no*, and it arrived only by measurement — which Round 27 forbids us.

## 3. Which techniques the code crystal actually supports

The corpus's `CODE.CRYSTAL.GENERAL.DEFINITION` fixes the structure: an abelian group `G`, a band
`R ⊆ Ĝ`, protection `χ(M) = 0 ∀χ ∈ R`, crystals at a subgroup `H` admissible iff `R ∩ H^⊥ = ∅`.
Sorting the crystallographic toolkit by what structure each technique needs:

| needs only `(G, R, H)` | needs a **metric** | needs **positivity** | needs **aperiodic order** |
|---|---|---|---|
| symmetry enumeration (R-X) ✓ | packing / kissing ✗ *(§1.1, 8 bits)* | direct methods ✗ *(§1.3)* | quasicrystal theory — **open** |
| Neumann's principle (R-A) ✓ | Barlow density ✗ | Patterson / homometry ✓ *(measured 0/62)* | Penrose/cut-and-project — untested |
| Steno / isomorphism (L1) ✓ | Minkowski / Bravais law ✓ *(R31 §7b)* | Karle–Hauptman ✗ | Delone local theorem — **trivial here** |

Two entries deserve their verdicts spelled out.

- **Delone's local theorem** (1976): *local uniformity implies global order* — regularity of a point
  system follows from congruence of clusters within a finite radius. This is the shape of theorem the
  programme needs (Round 27: completeness cannot be measured at scale, so it must come from bounded
  local data). **But it is trivial in this setting**: our crystals are exactly the configurations of
  period `n/d₀`, and periodicity is already a purely local condition (`F_i = F_{i+P}` for all `i`).
  There is no local-to-global gap to exploit; the cyclic group has done the work in advance.
- **Cut-and-project / Penrose**: the one genuinely untested import. Quasicrystals are projections of
  higher-dimensional lattices through a window. The analogue — a sporadic pair obtained by projecting
  a crystal in `μ_{n·m}` through a window — is not ruled out by anything above, and it would be a
  *sixth mechanism*. **Registered for Round 34, with the kill criterion: if every cut-and-project
  configuration on `μ_n` is already a pullback or a block, the construction adds nothing.**

## 4. Fences

§1.1's packing bound is the standard `(1 + 2r/λ₁)^h` estimate with `λ₁ ≥ N(Λ)^{1/h}`; the "gain" of
`log₂(n/w)` bits is what a *contradiction* would require, not a proved improvement — the honest claim
is that even a perfectly tight packing argument cannot close a `Θ(n)` deficit. §1.2 is an exhaustive
measurement over all sporadics in the listed cells at one prime each, not a sample; `S` is computed
from exact integer norms and exact integer `‖g‖²`. §1.3 is an argument from §1.2, not an independent
computation: it shows positivity **cannot forbid** flat fringes, not that direct methods have no other
content. §2 is a mapping of definitions and a historical warning, and proves nothing about the prize.
§3's table assigns verdicts already established elsewhere in Rounds 31–33 except for the two entries
called open. The historical statements come from the fetched page and were not checked against
primary sources. **The prize is not proved.**
