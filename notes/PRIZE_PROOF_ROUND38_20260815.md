# THE PRIZE, RIGOROUSLY — ROUND 38: how crystallographers work with a disordered phase, and the first three-point probe
**2026-08-15.** Question posed: *how do crystallographers work with the disordered phase?* Sources
fetched: `Cocrystal`, `Crystallization`, `X-ray diffraction` (all three thin — see §6).

> **The answer names one probe this programme had never run, and running it produced a candidate
> signal that the control then killed.**
> - Crystallographers meet disorder with **total scattering/PDF**, **diffuse scattering with
>   short-range-order parameters**, **reverse Monte Carlo**, **maximum entropy**, and — because they
>   know two-point data is incomplete — **triplet invariants**, the `Σ₂` relationship and tangent
>   formula of direct methods.
> - **Every null this programme has measured is a two-point statistic.** Alignment, homometry, level
>   energy, `τ`, `σ²(R)` — all pair correlations, which is exactly what homometric structures share.
>   Five nulls at two points are one null.
> - **The bispectrum** `B(j,k) = F̂(j)F̂(k)F̂(j+k)*` is the first three-point statistic here. It gave
>   sporadics `16–39%` more ensemble coherence than unconstrained random, in 4/4 cells — **and the
>   band-matched control refutes it**: shifted and scattered row sets of the same size give *equal or
>   larger* excess. The effect is generic to "`w` linear conditions mod `p`", not to this band.
> - **Sixth null, now at third order.** And maximum entropy says why: the band fixes `w` Fourier
>   coefficients and nothing else, so the max-entropy ensemble consistent with it is random in every
>   other statistic. **The six nulls are one theorem, not six measurements.**

`HANDOFF.md` untouched per instruction. **The prize is not proved.**

---

## 1. The toolkit, with verdicts

| how crystallographers handle disorder | our analogue | verdict here |
|---|---|---|
| **Total scattering / PDF** — use *all* of reciprocal space, not just Bragg peaks | the full spectrum, not just the band | done — R34's level energies, R37's `S(k)` |
| **Diffuse scattering + Warren–Cowley SRO** — information lives *between* the peaks | the non-band frequencies | done implicitly; the band is `w` of `n` frequencies (R37: `w/n = 0.004` at the prize) |
| **Reverse Monte Carlo** — build ensembles consistent with the measured `S(k)` | the census itself | done, and blocked at scale by Round 27 |
| **Maximum entropy** — reconstruct from incomplete data by maximising entropy subject to constraints | §3 | **this is the theorem behind all six nulls** |
| **Triplet invariants / direct methods** — `Σ₂`, the tangent formula; the phase information the power spectrum loses | the **bispectrum** | **new — §2** |
| **Cocrystal screening** — which two components form one lattice | a band-vanishing pair *is* a cocrystal | §4 |
| **Nucleation / critical nucleus** | minimum weight `d₀` | §5 |

## 2. The bispectrum, and its control

**Why it is the right probe.** Homometric structures are *defined* by sharing their two-point
statistics; the Patterson determines and is determined by `|F̂|²`. So a programme that has measured
only two-point nulls has not yet asked the question. The crystallographic answer is the triplet
invariant `Φ₃ = arg[F̂(j)F̂(k)F̂(j+k)*]`, which is **translation-invariant** — so a rotation orbit does
not average it away — and which is the entire basis of direct methods.

**Correction, made mid-round.** The first implementation computed bicoherence *per configuration*,
which is trivially `1` by construction (`|B|/(|F̂||F̂||F̂|) ≡ 1`). The meaningful statistic is the
**ensemble**-averaged one, `b(j,k) = |⟨B⟩| / ⟨|B|⟩`, whose null for `M` members is `≈ 1/√M`.

**The candidate signal.** Over triangles avoiding the band:

| cell | sporadic `b/null` | random `b/null` | sporadic/random |
|---|---|---|---|
| `(16,2,4)` | 1.78 | 1.24 | **1.19** |
| `(16,2,5)` | 1.19 | 1.03 | **1.16** |
| `(32,3,4)` | 1.78 | 1.28 | **1.39** |
| `(32,2,4)` | 1.36 | 1.18 | **1.16** |

Positive in 4/4 — which would have been the first structure ever found in the sporadic sector.

**The control that kills it.** The excess could be *this band's* structure, or it could be what any
`w` linear conditions mod `p` do to a configuration. Control: pairs matching on a **shifted** or
**scattered** frequency set of the same size, measured on the triangles avoiding *that* set:

| cell | true band `1..w` | shifted `w+1..2w` | scattered |
|---|---|---|---|
| `(16,4,17)`, `w=2` | 1.78 | **2.14** | **2.33** |
| `(16,4,17)`, `w=3` | 2.20 | 1.85 | 1.85 |
| `(32,4,97)`, `w=2` | 1.81 | **1.95** | **4.27** |
| `(32,4,97)`, `w=3` | 1.78 | **2.57** | **5.63** |

> The true band shows **equal or *less*** three-point coherence than arbitrary row sets of the same
> size, in 3 of 4 cells, with scattered rows up to `5.63` against the band's `1.78`. **The excess is
> the constraint count, not the band.** Signal refuted, in the same round it was raised.

**Consequence for direct methods.** R33 §1.3 closed them on *magnitudes* — positivity cannot forbid
the flat fringes that real atomic configurations achieve. This closes them on *phases*: the triplet
invariants of the sporadic sector carry no more information than the number of constraints.

## 3. Why every probe nulls: maximum entropy

Six probes now report the same thing — alignment (R25), homometry (`0/62`), level energy (R34),
`τ` and `σ²(R)` (R37), bispectrum (§2). That is not six facts. It is one:

> **The band is `w` linear conditions and carries exactly `w·log₂p` bits about the configuration.
> The maximum-entropy ensemble consistent with those conditions and with the weight is random in
> every statistic not determined by them.** Every probe above is such a statistic, so every probe
> must null.

This is the same content as R37's `χ → 0` reading (the ensemble is ideal-gas-like) and as the
first-moment ledger (`n·H(a/n) − w·log₂p`), now in the form that says what to stop doing:

> **Stop probing the sporadic sector for structure.** MaxEnt predicts the nulls in advance. A probe
> can only find structure if it is *not* a function of the `w` constraints — and the only such
> structure would be an artefact of `p` being finite, which is Theorem R-F's finite line spectrum,
> already measured.

## 4. Cocrystals: the object's proper name, and the field's honest answer

A **cocrystal** is *"a crystalline single-phase material composed of two or more different molecular
or ionic compounds generally in a stoichiometric ratio which are neither solvates nor simple salts."*
A band-vanishing pair `(A,B)` is exactly that: two components in one lattice `μ_n` at stoichiometry
`1:1` (`|A| = |B| = a`), sharing the structure that makes the combination special.

And the field's state of knowledge is the useful part:

> The source gives **no predictive theory** of which pairs cocrystallize — only non-covalent
> interactions as the mechanism, and an **empirical screening procedure** (solubilities, phase
> diagrams, powder XRD), with the admission that *"the synthesis is far from routine."*

So the crystallographic answer to *"which pairs form?"* is: **nobody knows in principle; you screen.**
That is precisely this programme's position, and it validates the census methodology — the corpus's
`MILE.PTE.CENSUS` is a cocrystal screen. It also names the impasse exactly: **our screen is blocked
at scale by Round 27's hardness result, and the physical field has no theory to fall back on
either.**

## 5. Nucleation: the critical nucleus is `d₀`

Classical crystallization: clusters *"need to reach a critical size in order to become stable
nuclei"*, with supersaturation the driving force and rate `B = k_n(c − c*)^n`. The lattice analogue is
exact and already proved:

> **The critical nucleus size is `d₀`** — R35 measured `min weight = d₀(w)` exactly, 12/12, and no
> configuration below that size satisfies the band at all. Below the critical size nothing exists;
> at it, only the extremal configurations (the cosets) do; above it the manifold acquires dimension
> and fills with disorder. That is R35 §3's `χ = 1/2` derivation in nucleation vocabulary.

## 6. Fences and sourcing

All three pages fetched this round are **thin on the relevant theory**, and this note does not lean
on them beyond what is quoted: `X-ray diffraction` contains **no** treatment of the phase problem,
systematic absences, direct methods, diffuse scattering, or amorphous diffraction; `Crystallization`
omits Ostwald's rule of stages and the classical-nucleation free-energy barrier; `Cocrystal` states
outright that no predictive framework is presented. The toolkit in §1 beyond those quotes is general
knowledge and **was not sourced this round** — the operative items (§2's triplet invariants, §3's
maximum entropy) are used only as *motivation for a probe* and as an *explanation of measurements*,
never as authority for a claim. §2's numbers are exact computations: `b` averaged over all
band-avoiding triangles, ensembles capped at 1500 members sampled without replacement, controls
matched in size and weight. The refutation is comparative and does not depend on the null model
`1/√M` being exact. §3's maximum-entropy statement is an argument, not a theorem proved here.
**The prize is not proved.**
