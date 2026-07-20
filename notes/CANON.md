# CANON — vocabulary, terminology, notation (arithmetic self-averaging narrative)

*2026-07-21. The naming authority for the paper and all future notes. Rule (as objects.md):
new terms land here first; old aliases are legal in historical notes, deprecated in new ones.
Narrative spine: NAME.md. Technical spine: seventh_projection_synthesis.md.*

## 1. The narrative in canonical terms

A **system** (the domain μ_n on the parabola) is observed under **disorder** (the prime).
Its statistics split exactly into **condensate** (symmetry-locked, enumerated, machine-checked)
and **gas** (Cramér-random). All gas laws are proved below the **symmetry–randomness boundary**
(located by the **fiber-dimension criterion**) and hold **annealed** (averaged over disorder)
with room. The one open statement is **arithmetic self-averaging (SA)**: the quenched system
equals the annealed one — *primes are interchangeable disorder*.

## 2. Canonical terms (term — definition — deprecated aliases)

| canonical | definition | deprecates |
|---|---|---|
| **system** | (μ_n, F₁, F₂): 2-power torsion domain with the two power-sum forms | "the object", "core object" |
| **disorder** | the prime 𝔭 (degree-1, FIXED splitting embedding μ_n ⊂ 𝔽_p) | "the prime/field choice" |
| **disorder ensemble** 𝒟_v | {𝔭 : p ≡ 1 (2^v), p ≍ 4^v} at critical density | "prize primes", "critical p" |
| **condensate** | symmetry-locked solutions: diagonal + antipodal/char-0 (Lam–Leung; CharZeroVacuity; E_ℂ closed form) | "structured sublist", "Λ_struct" |
| **gas** | everything else; each gas solution is an **accident** | "generic remainder", "NP mass" |
| **accident** | a gas solution = one simple (v_𝔭=1) sign-layer zero ⊗ even-layer of **Type A** (F₂ char-0 identity, antipodal modification) or **Type B** (mod-p even layer) | "excess solution", "mod-p contamination" |
| **quenched excess** Exc_v(𝔭) | #accidents of the system at level v under disorder 𝔭 (= R₃ − D₃, axes fixed) | "excess", "δ_N numerator", "NP" |
| **annealed excess** Ē_v | 𝔼_{𝔭∈𝒟_v}[Exc_v(𝔭)] | "mean excess" |
| **excess measure** Ē(T) | Σ_v Ē_v T^v; diagonal & condensate measures rational [Lean, WickLayer] | — |
| **SA (arithmetic self-averaging)** | THE conjecture: sup_{𝔭∈𝒟_v} Exc_v(𝔭) = O(8^v); two tiers: **SA-annealed** (Ē_v = O(4^v)·, pole 1/4 — measured-with-room theorem-candidate) and **SA-quenched** (worst-case — open) | "(V)", "Layer 2", "µ_excess=0 pole form", "δ_N ≤ o(1)", "coset mixing", "B2_assemble" |
| **boundary / fiber-dimension criterion** | proofs end where solution-fiber dimension jumps 0→1 (order 6; the conic) | "the √p wall" (kept as slang) |
| **critical density** | ρ = s/√p = 1; the renormalization **fixed point** (all self-maps exactly neutral) | — |
| **fold tower** | μ_{2^v} ⊃ μ_{2^{v−1}} ⊃ …; **rung** = one level; **anchor** = unconditional dense-zone theorem (p^{2/3+ε}); **ladder/closure calculus** = exact composition rung→prize | — |
| **Wick layer** | the exact algebra: 2-point diagonality, diagonal polynomial, rung identity [Lean] | "diagonal bookkeeping" |
| **connected residual** κ₆ | the 6-point connected cumulant of the class array; its lag-sum = the gas | "signed rung", "the last d" |
| **projection** | one tool-class rendering of SA, closed by theorem or exact-witness refutation; seven exist (pointwise, ℓ², signed, moment/tilt, lag/connected, fold-EC, norm-tower) | "route", "face" |
| **Exhaustive Projection** | the method: project until the residual is invariant and minimal | — |
| **certificate** | per-field finite audit (FFT bad-frequency table, accident census) | — |
| **self-averaged design** | protocol design sampling the disorder (field-sampling FRI; provable-domain fields) | — |

## 3. Canonical notation (symbol — meaning — collision resolution)

| symbol | meaning | note |
|---|---|---|
| p, 𝔭 | rational prime; the FIXED degree-1 prime above it | never "ℓ" |
| n = s = 2^v | domain order; **use n in SA contexts, s in coding contexts** | v = tower level |
| d = (p−1)/n | co-index; d = n at critical | — |
| μ_n | the domain; λ = order-2 character (ρ^{n/2} on μ_n) | λ never = eigenvalue |
| P(t,u) | Σ_{a∈μ_n} e_p(ta+ua²) | the system's Weyl sum |
| W(η,ν) | Σ_{r∈μ_n} e_p(ηr²+νr) | mixed sum; orbit invariant u = ν²/η |
| T_j, F(J;J′) | twist sums; class array | 6-tuples K=(J;J′) |
| R_κ, D_κ, E_ℂ | κ-th count; diagonal; condensate closed forms | R₂=2n²−n [Lean] |
| Exc, Ē_v, Ē(T) | quenched excess; annealed excess; excess measure | replaces δ_N-family |
| κ₆ | connected 6-cumulant | never "K6" |
| θ | rung efficiency exponent (2^{−θ} gain/rung) | — |
| 𝔥 | interference term in the rung (res = 7·Exc + 𝔥) | renames η(n) — **η is reserved for OSV/power-saving exponents** (η₂ = 1/54; measured η ≈ 0.20) |
| ε | sign vectors only | ε_r (rung error) → e_r if ambiguity |
| Type A / Type B | accident even-layer classes | — |

## 4. Deprecation ledger (do not use in new notes)

δ_N (→ gas excess / SA-quenched deficit), (V), Layer 1/Layer 2 (→ per-class theorems / SA),
NP (→ gas sum), "B2_assemble" (→ SA at critical), "coset mixing", "joint distinctness JD-mix"
(→ SA projections), "the √p wall" in formal text (→ symmetry–randomness boundary at critical
density). Historical notes keep their vocabulary; CANON governs the paper and future work.

## 5. RULING (2026-07-21, final): one coined term; academic plain style

- The paper coins exactly ONE term: **arithmetic self-averaging** (the conjecture and the
  contribution, in its own section). All other coinages are demoted to plain descriptions:
  "Exhaustive Projection" → systematic elimination across tool classes (no capital letters);
  "Critical Arithmetic" → dropped; "fiber-dimension criterion" → stated as a sentence;
  "condensate/gas" → internal shorthand only; in the paper: the structured (symmetry-forced,
  exactly enumerated) part and the exceptional (residual) part. "Two-fluid" may appear once,
  attributed as an analogy, not as a name.
- Style: academic, clear, to the point. No defensive or apologetic framing; no grandiosity.
  State what is proved, what is measured, what is conjectured — with tags — and stop.
- Title (working): **"Arithmetic Self-Averaging and Proximity Gaps for Reed–Solomon Codes
  over Smooth Domains"** (alternatives: "…and the List Decoding of Reed–Solomon Codes over
  Smooth Domains"; "…with Applications to Proximity Gaps"). Part I: the decomposition and
  the conjecture. Part II: proximity gaps / list decoding / MCA and field design.
