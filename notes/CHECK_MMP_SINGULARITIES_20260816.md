# CHECK — MMP singularities: no, and the two adjacent things that *are* live
**2026-08-16.** Asked whether the singularity theory of the Minimal Model Program bears on the
prize. Checked properly rather than dismissed, because the last two suggestions from this direction
(Dvornicich–Zannier, Bonacina–Galesi–Lauria) were both exactly on target.

> **VERDICT: no real connection**, and the resemblances are generic. But the check surfaced two
> things worth banking, one of which **corrects a hope recorded in R90**.

---

## 1. The bridges I checked, and why each fails

| bridge | the resemblance | why it fails |
|---|---|---|
| **lct / thresholds** | `lct = sup{c : (X,cD) is lc}` has the same shape as `δ* = sup{δ : ε_mca ≤ ε*}` | Shape only. The lct is a *valuative* invariant computed from discrepancies on resolutions; `δ*` is a counting threshold over `𝔽_p`. No shared machinery. |
| **ACC (Hacon–McKernan–Xu)** | a deep discreteness theorem about a set of critical rational parameters | R94 **already computed** our set exactly: `{1−ρ−2/s : s = 2^j}`, discrete, accumulating only at capacity from below. The question ACC would ask is answered, trivially, and the answer carries no consequence. |
| **jumping numbers / multiplier ideals** | an ideal jumps at a discrete set as a parameter increases — our attack ladder jumps at `1−ρ−2/s` | Ours is geometric (`s = 2^j`), not periodic, and the jumps are pure divisibility (R87). Multiplier-ideal technology needs a resolution and `K_X`; there is no variety here whose singularities we care about. |
| **secant varieties** (R95 identified `Syn_t` as secants of the rational normal curve) | genuinely algebro-geometric, and these *are* well-studied (determinantal, catalecticant minors, rational singularities) | Our question is **counting `𝔽_p`-points with nodes constrained to `μ_n`**. Birational geometry does not count points; that is Weil/Deligne territory — and see §2. |
| **char-`p` MMP / F-singularities** | Frobenius interacting with singularities | **Frobenius acts trivially here**: `μ_n ⊆ 𝔽_p^×` means every point of the domain is `𝔽_p`-rational, so `x^p = x` on `ℒ`. There is no Frobenius structure to exploit — which is R96's Reason 2 (total splitting) in geometric language. |
| **termination of flips** | a directed simplifying process | Our directed process is the fold, and it terminates trivially in `⌈log₂(q+1)⌉` steps (R87). MMP's hard part is not our hard part. |

**The general reason.** MMP singularity theory is about the birational geometry of varieties in
characteristic zero (and its hard-won char-`p` analogues). Our object is a Galois module / lattice /
counting problem over a finite field where the geometry is **totally degenerate**: the cover
`x ↦ x^n` is completely split, Frobenius is trivial, and R98 showed the deck group is exhausted at
`m ≤ 1`. There is no interesting geometry left to resolve.

## 2. What the check *did* surface

### (a) Weil is vacuous here by 119.5 bits — correcting R90

R90 §4 named the target as *"Weil territory"*, on the grounds that
`Σ_i z_i^m = Σ_{x∈μ_n} χ(m·P_u(x))` is a polynomial character sum. **That framing was wrong in a
way worth recording:**

> the entire sum is trivially bounded by `n = 256 = 2^8`, while any Weil-type bound carries an error
> term of order `√p = 2^{127.5}`. **Vacuous by 119.5 bits.**

Weil bounds sums over *all* of `𝔽_p` (or a curve over it); we sum over a subgroup of size `2^8` in a
field of size `2^{255}`. **That is precisely why Stepanov's method, Heath-Brown–Konyagin and
Bourgain–Konyagin exist** — they are the tools for small multiplicative subgroups, where Weil says
nothing. R92's comparison against Heath-Brown–Konyagin was therefore the right one, and R90's
"Weil territory" should be read as "Stepanov territory".

R91 had already shown the character route was not independent leverage; this gives the quantitative
reason the hope was misplaced from the start.

### (b) The geometric degeneracy is now uniform across three languages

| language | statement |
|---|---|
| arithmetic (R96) | `n ∣ p−1` forces `p` to split completely; Dvornicich–Zannier's engine dies |
| Galois (R98) | the deck group is exhausted: `m ≤ 1` of `φ(n) = 128` |
| geometric (here) | Frobenius acts trivially on `ℒ`; the cover `x ↦ x^n` is totally split |

> Three independent framings of *one* fact, and it is the fact the prize's own domain hypothesis
> creates. **Every route that needs non-trivial monodromy — Weil, Frobenius, MMP in char `p`,
> Dvornicich–Zannier — is disabled by the same hypothesis.**

## 3. Fences

I checked six bridges and found none load-bearing; that is a survey judgement, not a theorem, and a
specific construction I did not think of is not excluded. §2(a)'s numbers are arithmetic and the
conclusion ("Weil is the wrong tool, Stepanov is the right one") restates what R92's literature
search already found, now with the reason. §2(b) is a re-description of facts already proved in
R96 and R98, not a new result. **Nothing proved; the prize is not proved.**
