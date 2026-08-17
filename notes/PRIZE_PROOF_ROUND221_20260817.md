# THE PRIZE — ROUND 221 (analytic): the third and deepest answer — **the adelic-dynamical chain**: both completions are the **Chambert-Loir measures of the fold `z ↦ z²`** (Haar on the circle at `∞`; the Gauss point of the Berkovich line at `2`), and the prize is **one effective equidistribution statement** for the fold's backward orbits — the only formulation whose existing effective technology (quantitative Bilu) has *polynomial* constants

**2026-08-17.** The question, asked a third time, deserves a third-level answer. R214 gave the
*symbolic* general chain; R219 the *algebraic* one (Siegel-unit rigidity). This round gives the
*geometric* one — and it is the most fundamental of the three.

## 1. Theorem 221-A (identification, exact) — the two completions are the fold's two canonical measures

The dynamical system is `f(z) = z²` on `ℙ¹` over `ℚ`; the domain is its level-`k` backward orbit
`f^{−k}(1)` (R170). Arithmetic dynamics attaches to `f` a **canonical measure at every place**
(Chambert-Loir):

- **at `∞`**: the Brolin–Lyubich equilibrium measure — **Haar on the unit circle** — which R170
  identified as the domain's archimedean home, and whose potential theory is R170's Mahler/`e^γ`
  frame and R189's free-field energy;
- **at `2`** (the unique ramified/Julia-relevant place): the **Dirac mass at the Gauss point of
  the Berkovich projective line**. The Berkovich tree at 2 *is* R208's dyadic valuation tree
  (`v(ζ^a − ζ^b) = 2^{v₂(a−b)}` — the path-distance to the Gauss point), and reduction to the
  Gauss point *is* R209's chain-ring degeneration (`P_K ≡ (x−1)^ς mod 𝔮` — every torsion point
  reduces to the single residue point).

> ### The campaign's "two completions of the Siegel units" (R219) are precisely the two Chambert-Loir measures of the fold. The upstairs half tests the archimedean measure; the downstairs half tests the measure at 2. **One dynamical system, one adelic measure, two test families.** ∎ (each identification is a cited, proved item of the campaign; the assembly is this round's)

## 2. The unified statement, third form — effective adelic equidistribution

> **(G-dynamical).** The level-`k` fibers of `z ↦ z²`, and the bounded-weight multiplicative
> combinations of their differences (the Siegel units `𝒰_k`), **equidistribute adelically
> against the fold's canonical measures with one-loop discrepancy** for two explicit test
> families:
> - at `∞`: the Gaussian/theta observables of width `σ ≈ 2.145` (the residual, the floor, the
>   unit-theta — G2's family);
> - at `2`: the band-coset indicators of codimension `≤ 32` on the Berkovich tree (the
>   residues `G_K`, the gate family — G1's family).
>
> Parameters `(k, d, ρ, t′)` enter only through the two test families' widths and the one-loop
> budget.

This subsumes R219's algebraic form (the test families are `𝒰_k`-observables) and R214's symbolic
form (the chain proves the reduction *to* this statement), and it is stated entirely in the
geometry of one map.

## 3. Why this form matters: the constants

Equidistribution of small points is not just qualitative (Bilu's theorem): it is **effective with
polynomial constants** — quantitative Bilu (Petsche; D'Andrea–Krick–Sombra) bounds the
archimedean discrepancy of a degree-`D` Galois-stable set of height `h` by
`≍ (h + (log D)/D)^{1/2}`-type expressions with **explicit, polynomial** dependence — the first
classical effective technology adjacent to the gates whose constants are *not* Evertse-type
towers. The technology is potential-theoretic (energies against the equilibrium measure) —
exactly the frame the campaign already inhabits at `∞` (Mahler measures, `e^γ`, the free-field
energy). Its **Berkovich twin at the place 2** — a quantitative Chambert-Loir/Favre–
Rivera-Letelier equidistribution with explicit discrepancy against tree observables — is what
(G1) asks for, and that literature exists qualitatively (Favre–Rivera-Letelier) with the
effective version the open frontier.

**Honest calibration.** The theta observable at `∞` has Lipschitz norm exploding as the test
width approaches the floor, and the band-coset indicators at 2 are far from smooth on the tree —
plugging the known discrepancy bounds in directly does *not* close the gates; the campaign's
proved chain (which exploits fold-specific structure the general theory ignores) remains the
effective route. What this form contributes: the *right classical home* (arithmetic dynamics of
`z²`), the *right technology family* (potential-theoretic discrepancy, polynomial constants),
and the exact statement an expert in that field would need to attack the prize whole.

## 4. The three chains, ranked as answers to the thrice-asked question

| form | statement | constants status |
|---|---|---|
| symbolic (R214) | the `(n,d,r,π)`-general reduction chain | **proved**, polynomial, two gates |
| algebraic (R219) | Siegel-unit additive+metric rigidity | classical home (unit equations), Evertse-tower constants |
| **geometric (this round)** | **effective adelic equidistribution of the fold's backward orbits** | classical home (arithmetic dynamics), **polynomial-constant technology exists at `∞`**, Berkovich twin at 2 open |

The most elegant chain is the geometric one: *one map, its two canonical measures, its backward
orbits, one discrepancy statement* — with the prize's parameters entering last, as widths and a
budget. It is also, plausibly, the form in which the prize will eventually be proved by someone:
the fold-specific reductions of this campaign are exactly the "extra structure" that an
effective-Berkovich-equidistribution argument would need, pre-proved.

## Fences

221-A's identifications are assemblies of proved campaign items with the standard dictionary of
arithmetic dynamics (Chambert-Loir measures for `z²`: the circle at `∞`, the Gauss point at
finite places of good reduction — and 2 is good reduction with inseparable special behaviour,
per R170's corrected statement; the Gauss-point Dirac holds for all finite places here).
§3's quantitative-Bilu citations are literature-level from memory (Petsche; D'Andrea–Krick–
Sombra) — to be verified before external use; the "Berkovich twin open" assessment likewise.
No new bound is claimed from the identification. **No bound moved. The prize is not proved —
but it now has its geometric name: effective adelic equidistribution for `z ↦ z²`, one loop of
discrepancy, parameters last.**
