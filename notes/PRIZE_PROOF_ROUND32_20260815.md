# THE PRIZE, RIGOROUSLY — ROUND 32: pre-X-ray crystallography as the precedent, and the space groups of band-vanishing pairs
**2026-08-15.** Source: *History of crystallography before X-rays* (Wikipedia), fetched and read.

> **Why this history is the right precedent, and not an analogy.** Round 27 established that
> mechanism-completeness **cannot be settled by measurement** at prize scale: computing `B` is
> bounded-distance decoding of RS beyond Johnson, NP-hard below `σ ≈ log n/log log n` and open in the
> prize's own window. Between 1830 and 1894, crystallographers were in exactly that position — no
> instrument could see an atom — and they nevertheless produced a **complete classification**: the 32
> classes (Hessel 1830, Frankenheim 1826), the 14 lattices (Bravais 1848), the 230 space groups
> (Fedorov, Schoenflies, Barlow, 1891–94), all by symmetry enumeration alone, all confirmed exactly
> when X-rays arrived. **The precedent says: complete the classification by symmetry, not by
> measurement.** This round does that for band-vanishing pairs, and prices what the rest of the
> toolkit is worth.

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. The dictionary, with each entry priced

| pre-X-ray law | what it measured | our analogue | status |
|---|---|---|---|
| **Steno** (1669), constancy of interfacial angles | angles invariant across specimens of a species | `P(n,w,a)` depends on the band **only through `d₀`** (R31 L1) | **already banked**, R31 §7 |
| **Haüy** (1784), law of rational indices / decrements | faces relate by small integers | the shape is ternary with entries in `{−1,0,1}`; the reduced vector `g^{(ℓ)}` has small integer entries | operative, R31 §2 |
| **Bravais's law** (1848), face prominence ∝ reticular density | which faces actually appear | which sporadics actually appear = **shortest vectors of the ideal lattice** | operative, R31 §7b |
| **Crystallographic restriction** (Hessel 1830) — only 2,3,4,6-fold axes, by integrality of `tr R` | which rotations a lattice admits | on `μ_n` with `n = 2^ν` the subgroup lattice is a chain, so the restriction is automatic; the content moves to **R-G** (stabiliser `> w` ⟹ crystal) | banked, R31 §3 |
| **32 classes / 230 space groups** (1826–1894), by symmetry enumeration | all symmetry types compatible with periodicity | **§2 below — the complete classification of band-vanishing pairs** | **new, this round** |
| **Neumann's principle** (Voigt 1885) — a property must be invariant under the crystal's symmetry | which tensors may be nonzero in which class | **Theorem R-A**: `x_u = σ_u(x_1)`, so the vanishing pattern is constant on Galois orbits — `d_ℓ ∈ {0, D_ℓ}` | banked R31 §8b; **the crystallographic name for it is Neumann** |
| **Pyro/piezoelectricity** — a property that vanishes identically in centrosymmetric classes | presence/absence of an effect | the **band ideal** `I(F)`: zero iff crystal, nonzero iff sporadic | banked, R31 §5 |
| **Optical anisotropy, conoscopy** | birefringence, uniaxial vs biaxial | the **conjugate fringe** `|σ_u(x_r)|` and its spread — the interferometer | banked, R31 §7a |
| **Mitscherlich isomorphism** (1819) — same form ⟹ same structure | crystal forms of related compounds | cells with equal `d₀` have equal `P` — same law as Steno above | banked |
| **Pasteur** (1848), enantiomorphism; **twinning laws** | mirror-image crystals; two individuals joined by an operation outside the group | the **swap `A ↔ B`**; the orbits of size `n/2` where a rotation by `n/2` exchanges `A` and `B` — measured at `(16,2,4)`, 8 such pairs | identified, §2 |
| **Voigt's constant counting** — 21 elastic constants (triclinic) down to 3 (cubic) as symmetry rises | how symmetry reduces the number of free parameters | **§3 — quantified and insufficient** | **new negative, this round** |
| **Barlow's sphere packings** (1880s), extremal density | structure by maximum-density packing | an extremal principle on the shape space — **not yet attempted** | §4, the one live import |
| **Conical refraction** (Hamilton 1832 predicted, Lloyd verified) | a prediction made before the measurement | the round's registered-prediction discipline (`P(32,1,2) ∈ [2^13,2^18]`, measured `2^{17.57}`) | methodological |

## 2. The space groups of band-vanishing pairs — complete, and verified

> **Theorem R-X (the classification).** Let `n = 2^ν`, band `[1,w]`. Every band-vanishing pair `(A,B)`
> on `μ_n` has rotation stabiliser `μ_{2^L}` for a unique `L`, and is then the **pullback** `π^*` of a
> **primitive** pair (trivial stabiliser) on `μ_{n/2^L}` with band `⌊w/2^L⌋` and size `a/2^L`.
> Moreover
>
> > **the pair is a crystal (char-0 band-vanishing) if and only if `2^L > w`.**
>
> Hence the symmetry types are indexed by `L ∈ {0,…,ν}` alone: a **chain of length `ν+1`**, and the
> classification is complete.

*Proof.* Stabiliser `μ_m` means `F` is `(n/m)`-periodic in the index, i.e. `F = π^*(F')` with `F'` on
`μ_m`… (writing `m = 2^L`); the band descends because `F̂(r) = 0` unless `2^L ∣ r` and then equals
`2^L F̂'(r/2^L)`. Crystallinity is R-G in both directions: `2^L > w` gives
`Σ_{x ∈ cμ_{2^L}} x^r = 0` for all `r ≤ w`; conversely a crystal is a union of `μ_{d₀}`-cosets, so its
stabiliser contains `μ_{d₀}` and `2^L ≥ d₀ > w`. ∎

**Verified exhaustively — 2700 pairs, zero deviations.** Every pair tested for: periodicity under its
own stabiliser, correct descent parameters, primitivity of the descended pair, and
`crystal ⟺ 2^L > w`.

| cell | `p` | pairs | `|Stab|` histogram | all four checks |
|---|---|---|---|---|
| `(16,1,2)` | 17 | 364 | `{1: 336, 2: 28}` | 364/364 |
| `(16,2,4)` | 17 | 1494 | `{1: 1480, 2: 8, 4: 6}` | 1494/1494 |
| `(16,3,4)` | 17 | 126 | `{1: 112, 2: 8, 4: 6}` | 126/126 |
| `(16,3,6)` | 17 | 280 | `{1: 264, 2: 16}` | 280/280 |
| `(16,4,6)` | 17 | 40 | `{1: 40}` | 40/40 |
| `(32,3,4)` | 97 | 396 | `{1: 320, 2: 48, 4: 28}` | 396/396 |

Two readings. The `|Stab| = 4` entries at `(16,2,4)` and `(16,3,4)` are exactly the `C(4,2) = 6` block
pairs — the crystals, since `4 > w` in both. The `|Stab| = 2` entries are **sporadics that
nevertheless carry a symmetry**: pullbacks from level 1 of primitive pairs at `(8,1,2)`. They are the
twins — a rotation by `n/2` maps the pair to itself — and they are why §R31 §3's orbit counts came out
as `56 = 32+16+8` rather than multiples of 16.

**What this does and does not settle.** It completes the *symmetry* classification, which is the exact
analogue of the 230 space groups, and it is unconditional. It does **not** settle
mechanism-completeness for the MCA prize: the primitive stratum `L = 0` is where all the difficulty
lives, and the classification says nothing about which primitive pairs occur. In crystallographic
terms: we now have the space groups; we do not have the structures.

## 3. Voigt's constant counting, priced — and it is not enough

The most tempting import is Voigt's: **symmetry reduces the number of independent constants**, 21 to 3
from triclinic to cubic. If symmetry could reduce the *configuration entropy* of R31 §8b, it would
close the prize. It cannot, and the amount is exact.

The full symmetry group acting on configurations is rotation × swap × Galois relabelling, of order

> `|G| = n · 2 · φ(n) = 2^20 · 2 · 2^19 = 2^40`,

so quotienting by it removes at most **40 bits** of shape entropy. The first-moment deficit at the
best rate (1/8) is **88012 bits**. The symmetry quotient is short by a factor of **2200**.

> **Symmetry-based entropy reduction is dead as a route, by a factor 2200, and the reason is
> structural: `|G|` is polynomial in `n` while the deficit is linear in `n`.** Voigt's counting works
> in crystallography because the tensor rank is bounded (21 constants); here the object has `n`
> coordinates and no bounded-rank surrogate exists.

## 4. The one live import: Barlow's extremal principle

Barlow (1880s) predicted structures — including rock salt — from **maximum-density sphere packing**,
before any instrument could check them, and X-rays later confirmed several. The logical form is an
*extremal principle*: among all geometrically admissible arrangements, nature selects the densest.

The transfer is the one thing on the list not yet attempted here. R31 §8b.4 identified what is needed:
**a structural restriction on the shape worth 0.084 bits per coordinate at rate 1/8.** An extremal
principle is exactly the shape such a restriction would take — the pairs that can be band-vanishing
are not arbitrary ternary vectors of the right density but the *extremal* ones in some packing sense.
Two concrete candidates, both untested:

1. **Packing in the ideal lattice.** R31 §7b showed the sporadics are shape-restricted shortest
   vectors. A sphere-packing bound in `Z[ζ_n]` — how many ternary vectors of squared norm `≤ 4a` can
   lie in a lattice of covolume `p^{d}` — is a kissing-number question, and kissing numbers in
   dimension `φ(n)` are exponentially smaller than the trivial count. **This is the first candidate
   with the right order of magnitude, because a kissing bound is linear in the dimension in the
   exponent, exactly like the deficit.**
2. **Density of the agreement sets.** The count `n·H(a/n)` uses nothing about the pairs arising as
   symmetric differences of *codeword-carrying* agreement sets. Barlow's move — restrict to
   arrangements that can actually be packed — is here the restriction to `A ⊆ M`, `B ⊆ M'` with
   `M, M'` both agreement sets of an actual codeword.

Neither is attempted in this round. Both are registered.

## 5. What the precedent actually recommends

Read as method rather than as metaphor, the 1830–1894 programme did three things in order, and only
the third produced completeness:

1. **Measure an invariant that does not depend on the specimen** (Steno's angles) — done here, R31 L1.
2. **Find the integrality constraint** (Haüy, then Bravais's law) — done here, R31 §7b and §7c.
3. **Enumerate the symmetry types and prove the list exhaustive** (Hessel → Fedorov) — done here for
   the symmetry classification, §2; **not done for the mechanism list**, which is the prize's actual
   open question.

The gap between §2 and the prize is precisely the gap between "we have the 230 space groups" and "we
know the structure of NaCl" — and the history is blunt about that gap: *"Until the use of X-rays there
was no way to determine the actual crystal structure of even the simplest substances such as salt."*
Round 27 says we have no X-rays and cannot build them. So the prize needs the analogue of Barlow's
packing argument — a structural principle that picks out the true configuration without observing it —
and §4 is where to look.

## 6. Fences

The dictionary in §1 is a mapping of *logical forms*, not a claim that any crystallographic theorem
applies verbatim; the entries marked "banked" point at results proved elsewhere in this repository and
add nothing but a name. Theorem R-X is proved above and verified on 2700 pairs at six cells and two
primes — the verification is exhaustive within those cells, not a sample. §3's factor 2200 uses
`|G| = 2nφ(n)`, the full rotation × swap × Galois group; a larger symmetry group would change the
number, but no larger one acts on configurations. §4 is registration, not result: **no packing bound
is claimed or computed here.** The historical statements are taken from the fetched page and were not
checked against primary sources. **The prize is not proved.**
