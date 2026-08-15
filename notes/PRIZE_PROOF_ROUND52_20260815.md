# THE PRIZE, RIGOROUSLY — ROUND 52: the crystallographic protocol run end to end, and the difference map is not flat
**2026-08-15.** Instruction: prove the prize like a crystallographer. A crystallographer does not
prove a structure by argument; they run a protocol — index, assign the space group, solve, refine,
and then **validate against the difference map**. Run end to end, that protocol reaches step five and
stops there, and the reason it stops is specific and actionable.

> **Verdict: the structure is not solved to publication standard.** Steps 1–4 complete cleanly. Step 5
> fails: there is residual density. Chasing it shows the residual is **not a missing atom but an
> under-occupied site** — the partial-pullback mechanism, whose witnesses are enriched **23×** over
> control and which the model undercounts by about **50%**.
>
> A crystallographer would not deposit this. They would re-refine the occupancy and try again.

---

## 1. The protocol, step by step

| step | crystallographic act | here | status |
|---|---|---|---|
| 1 | **index the cell** | the fold tower; crystal scale `d₀ = ` least divisor of `n` exceeding `w` | **complete** |
| 2 | **space group from systematic absences** | Shubnikov classification (R-X, R-Y): every configuration is a pullback from a unique level, crystal iff `2^L > w`; antisymmetry confines the pattern to one layer line | **complete**, verified 2700/2700 |
| 3 | **solve** | the five-term mechanism list — entropy, quotient, fibre, partial pullback, localized | model in hand |
| 4 | **refine, report R-factors** | the Rietveld bench (R44): witnesses classified by coset occupancy, counts set against the model term that should produce them, with an `R_free` control on random pairs | `R_wp = 0.11–1.06` |
| 5 | **validate: is the difference map flat?** | — | **NO** |

## 2. Chasing the residual

The worst cell is `(q,n,k,σ) = (257,16,4,2)`: measured `B = 85` against an entropy background of
`31.2`. Classify every witness agreement set by its **occupancy signature** — how the `k+σ = 6` sites
distribute across the four cosets of `μ_4`:

| signature | observed | random control | enrichment |
|---|---|---|---|
| **(4, 2)** | 16.5% | 0.7% | **23.5×** |
| **(2, 2, 2)** | 47.1% | 10.6% | **4.44×** |
| (3, 1, 1, 1) | 34.1% | 12.9% | 2.64× |
| (2, 2, 1, 1) | 2.4% | **43.1%** | **0.05×** |

And at coset size 8 — two cosets — **82 of the 85 witnesses** have signature `(4,2)`.

The residual is not noise. The single most common shape for a *random* agreement set, `(2,2,1,1)`,
is **suppressed twentyfold**; the shape `(4,2)` — **one full `μ_4`-coset plus two further points** —
is enriched twenty-threefold.

## 3. The diagnosis: an under-occupied site, not a missing one

`(4,2)` is not an unmodelled shape. **It is exactly the partial-pullback stratum** — `a` full cosets
plus `e = 2` loose points — which Round 17 introduced as Theorem P-P3 and Round 30 verified descends
*exactly* to the quotient level, 40/40 trials with zero extra directions.

So the mechanism is in the model and in the right place. What is wrong is its **weight**:

> model's quotient/partial term at this cell: **56.0**. Measured `B`: **85**. Ratio **1.52**.

In crystallographic terms: the atom is correctly identified and correctly positioned, and its
**occupancy refines about 50% too low**. That is a refinement fault, not a structural one — and it is
the kind of fault a difference map is for.

**Correction to R44.** That round reported the residual as `+53.8`, computed against the *entropy*
term alone (`31.2`) rather than against the full model (`56.0`). Against the full model the miss is
`85` versus `56` — a factor `1.52`, inside the season's usual `0.8–1.7` band. The residual is real
but half the size R44 implied, and R44's framing of it as a difference-map *peak* rather than an
occupancy error was the wrong reading.

## 4. What "proving it like a crystallographer" therefore requires

Not a new argument — a **re-refinement**. The concrete task the protocol hands back is:

> **Re-derive the partial-pullback count.** Theorem P-P3 gives the descent exactly, and Round 30
> confirmed it, but the five-term model's *count* for that stratum is evidently low by ~50% at
> `σ = 2`. The witnesses are available and classified; the derivation is finite.

Until that term is right, no completeness claim can be made, because the model does not yet account
for what is measured — and in this discipline that is the whole of the standard. Steps 1 and 2 are
finished and unconditional; step 5 is the gate.

## 5. What this does not do

It does not touch either half of the prize. The attack half is evaluated (R41 §1) and the safety half
needs a smooth-domain list bound (R41 §2, R43). **A flat difference map would establish that the
mechanism list is complete at the cells measured — which is the completeness question, not the
prize** — and even then only at `n ≤ 32`, where Round 27's hardness result says measurement cannot
reach the deployed scale.

The honest summary is the one a referee would write: *the model is essentially correct, the phasing is
sound, the space group is secure, but the occupancies are not refined and the difference map is not
clean. Not acceptable as it stands; the fault is identified and is fixable.*

## 6. Also this round: the orbit law holds on five more cells

R51's conjecture was refuted (see R51 addendum / the witness at `p = 786433`). The replacement — the
first moment taken over **rotation orbits**, `n^{s−1}/(s!·p^{s−2})`, the powder-pattern count rather
than the single-orientation count — now stands at:

| `p` | `n` | index | orbit null | root sets found |
|---|---|---|---|---|
| 114689 | 16384 | 7 | 0.0095 | 0 |
| 1179649 | 131072 | 9 | 0.028 | 0 |
| 5767169 | 524288 | 11 | 0.050 | 0 |
| 163841 | 32768 | 5 | 0.073 | 0 |
| **786433** | **262144** | **3** | **4.49** | **30** |

Five for five. Cells straddling `null ≈ 1` are still computing and are the ones that matter.

## 7. Fences

§1's table records status, not new results; steps 1 and 2 cite R-X and R-Y, proved and verified
elsewhere. §2's signatures are exact counts over all 85 witnesses of the argmax pair at that cell,
against a 2000-draw random control of matched size; `B = 85` is a bounded adversarial search and
hence a lower bound. §3's identification of `(4,2)` with the partial-pullback stratum is by
definition of that stratum, and the claim that the model undercounts is the ratio `85/56`, measured
at **one cell** — it is not established across the sweep. §4 is a task statement, not a result. §6's
orbit law is a first-moment heuristic; it has been wrong twice in this investigation already, and the
transition cells that would test it properly have not returned. **The prize is not proved.**
