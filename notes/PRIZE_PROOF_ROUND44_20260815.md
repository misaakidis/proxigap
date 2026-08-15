# THE PRIZE, RIGOROUSLY — ROUND 44: what the band is, and the technique that goes with it
**2026-08-15.** Question posed: *understand what the band is in crystallography, and the techniques.*
The answer corrects a loose identification I made in R32 and brings in the one probe class that
arrives with its own answer key.

> **The band is a resolution shell, not systematic absences.** `F̂(r) = 0` for `r = 1..w` is a
> **contiguous low-order window** — the innermost resolution shell, the region behind the beamstop.
> Systematic absences are something else entirely: symmetry-forced congruence conditions on the
> indices, which in our setting are the **R-Y selection rules**. R32 §1 mapped the band to systematic
> absences; that was wrong and is corrected here.
>
> **The technique that goes with resolution shells is Wilson statistics**, and the intensity
> distribution tests built on it — the standard diagnostics for twinning, pseudosymmetry and
> pseudo-translation. They are the first probe this programme has imported that carries **exact
> theoretical reference values**, so they are a test with an external answer key rather than an
> internal control. Run on our strata, they read **correctly**.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. Three different objects, previously conflated

| crystallographic object | what it is | our analogue |
|---|---|---|
| **systematic absences** | reflections forced to zero by screw axes and glide planes; a *congruence condition on the indices* | **Theorem R-Y's selection rule** — antisymmetry confines `F̂` to one layer line (R39 §2) |
| **resolution shell** | reflections binned by `|k|`; the innermost shell is the low-order data | **the band** `r = 1..w`, and more generally the fold levels `v₂(r) = ℓ` |
| **the beamstop shadow** | the innermost reflections, *systematically unmeasured* because the direct beam is blocked | the band as a *hole in the data* rather than a symmetry consequence |

The band is the second and third of these, never the first. The distinction is not cosmetic: absences
are *derived from* the structure's symmetry and therefore carry information about it, while a missing
low-resolution shell is *imposed* and carries none. That is exactly R38 §3's maximum-entropy point in
crystallographic vocabulary — the band tells you `w·log₂p` bits and nothing else — and it explains why
six probes found nothing: they were reading a hole.

## 2. The level-energy ledger is a Wilson plot

Wilson statistics asks how much intensity a resolution shell should carry. Theorem R-E gives our
version exactly:

> `E_ℓ = (n/2^{ℓ+1})·‖g^{(ℓ)}‖²`, with `Σ_ℓ ‖g^{(ℓ)}‖²/2^{ℓ+1} = 2a`.

R39 §3 measured the generic sporadic's spectral weight per level as `0.519, 0.274, 0.140, 0.067`
against the *number of reflections* per level, `1/2, 1/4, 1/8, 1/16`. In Wilson's terms:

> **The generic sporadic has a flat Wilson plot** — intensity per reflection independent of shell,
> i.e. `B = 0`. Which is correct and not a coincidence: our "atoms" are points on a lattice with no
> thermal motion and no form factor, so the theory predicts exactly no fall-off. The crystal, by
> contrast, puts all its intensity in two shells.

## 3. The intensity-distribution test, with an external answer key

The standard diagnostic is `⟨|E²−1|⟩`, where `E² = |F̂|²` normalised to mean 1 over the measured
shells. Its reference values are theoretical. **Derived here by simulation rather than quoted**
(400 000 draws):

| distribution | `⟨|E²−1|⟩` |
|---|---|
| acentric (complex `F̂`, exponential `|F̂|²`) | **0.7335** — theory `2/e = 0.7358` |
| centric (real `F̂`, `χ²₁`) | **0.9688** |
| perfectly twinned | ≈ 0.54 |
| strong pseudo-translation | pushed **up**, above centric |

**Measured, by Shubnikov stratum:**

| cell | stratum | `M` | `⟨|E²−1|⟩` | reads as |
|---|---|---|---|---|
| `(16,2,4)` | random | 600 | 0.7098 | acentric |
| | **(1,1) generic** | 1440 | **0.6733** | acentric |
| | **(2,2) pullback** | 8 | **1.0909** | above centric |
| | **(1,2) antisymmetric** | 40 | **1.1410** | above centric |
| | **crystal** | 6 | **1.5152** | far above |
| `(32,2,4)` | random | 600 | 0.7132 | acentric |
| | (1,1) | 39008 | 0.7187 | acentric |
| | (2,2) | 48 | 1.0761 | above centric |
| | (1,2) | 144 | 1.1818 | above centric |
| | crystal | 28 | 1.5354 | far above |

Two things to read off.

**(a) The diagnostic is correct, on its own terms.** In crystallography a value *above* the centric
expectation is the textbook signature of **pseudo-translational symmetry** — a translation that is
almost, but not exactly, a lattice vector, which makes one class of reflections systematically strong
and another systematically weak. Our two structured strata have exactly that, provably: the `(1,2)`
stratum satisfies `B = A + t₀` (R40 §2.2 — the components *are* translates), and the `(2,2)` stratum
has `F` invariant under `n/2` (R40 §2.3). **An off-the-shelf diagnostic, with reference values derived
independently of this problem, identifies the strata correctly and for the right reason.**

**(b) It is the first single scalar that separates all four classes.** Every earlier probe separated
crystal from the rest, or needed a matched control to say anything. This one orders them —
`0.71 → 1.08 → 1.15 → 1.52` — against fixed external numbers.

## 4. What this does and does not do

**Does.** It supplies the missing *name* for the band, corrects R32 §1, gives the ledger its
crystallographic reading, and adds a classifier with an external answer key. It also closes the loop
on why the probes nulled: a missing resolution shell is a hole in the data, and holes carry no
information about the structure.

**Does not.** It classifies the same strata that R-X and R-Y already classify **by theorem**, so it
adds a measurement where a proof exists. It touches neither half of the prize.

## 5. The remaining untried technique, and its shape

The band-as-missing-shell reading names one more technique class: **density modification** — recover
missing low-resolution terms by iterating between a real-space constraint and the reciprocal-space
data (solvent flattening, and in its model-free modern form, **charge flipping**). We have a strong
real-space constraint — `F` is ternary — and a reciprocal-space one — `F̂ ≡ 0` on the band. Iterating
between them is a well-posed algorithm.

**But it is a search algorithm, not a bound.** It would find sporadics faster than enumeration; it
would not bound how many there are. Given R41 §2 — the prize's open half needs an *upper* bound — that
is the wrong direction, and it is recorded as available rather than registered as next.

## 6. Fences

§1 is a correction of vocabulary and carries no measurement. §2's identification of R-E with a Wilson
plot is an analogy of form; the `B = 0` reading is a consequence of the model having no form factor
and no displacement parameters, which is a property of the setup, not a fitted result. §3's reference
values are derived by simulation here (`0.7335` against the exact `2/e = 0.7358`, so the simulation
carries about `0.3%` error); the twinned and pseudo-translation figures are **quoted from standard
crystallography and not derived**, and the pseudo-translation reading is qualitative — "above centric"
— not a fitted match to a predicted value. Measurements are over the complete sporadic population at
one prime per cell, capped at 800 members for the largest stratum, with a 600-draw random control.
`(32,3,4)` has no `(1,2)` stratum and its row is absent. **The prize is not proved.**
