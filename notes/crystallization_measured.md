# The zone, and what crystallization actually is in this domain — measured

*2026-07-21. Direct measurement of the fibre distribution `G(z)` for `n=32`, `w=2`, `m∈{5,6,8}`,
across primes from the dense (`A≫1`) to the challenge (`A≲1`) regime. Scripts:
`experiments/crystallization_probe.py`, `crystallization_decondense.py`. Answers the three
questions: what zone are we reaching, what happens there, what is crystallization here.
Companion to `ROTON_SOFTENING.md`. Numbers are exact enumeration.*

---

## 1. The zone we are trying to reach

`γ = w/n` decreasing toward `γ_c ≈ 1/log n` — proximity `δ` approaching capacity `1−ρ`. In
STARK/FRI terms this is the **near-capacity zone**: the smaller the gap to capacity, the higher
the code rate one may deploy, the smaller the blow-up, the cheaper the prover — with provable
soundness. It is the practically valuable zone and it is the **edge of the crystalline phase**.

## 2. What happens there

As `γ → γ_c⁺`, the condensate `Λ₀ = 2^{(1/2)(1/γ)}` grows; at `γ_c` it goes super-polynomial and
the system **crystallizes** (this is the KKH-refuted strip). Above `γ_c` — our open window — it
is polynomial. The residue is exactly: **the liquid (poly) phase extends all the way down to
`γ_c`, with no earlier, gas-driven transition at larger `γ`.** We are pushing a probe from the
liquid side toward the phase boundary and asking whether it stays liquid until it hits `γ_c`.

## 3. What crystallization IS here — measured, and it is commensurate

Crystallization = a syndrome `z*` accumulating anomalously many `m`-subsets — a Bragg peak in
`G(z)`. The measurement is unambiguous about *where* the peaks sit:

| regime | `Λ_max` sits at | value there | interior (incommensurate) max vs Poisson |
|---|---|---|---|
| `m=8`, `A≲1` (`p=3329, 6529`) | **`z=0` (commensurate)** | `= Λ₀ = 28` exactly | `10–11` vs Poisson `7–10`, ratio `1.1–1.4` |
| `m=6`, `A≲1` | **`p2=0` axis (commensurate)** | `11–12` | `7–9` vs `6–8`, ratio `1.1–1.2` |
| `m=5`, `A≲1` | **`(1,1)`, a fixed arithmetic resonance** | `7` | `= global`, ratio `≤1.75` |

Three robust conclusions:

1. **The crystal is commensurate.** For even `m` the peak is `z=0` or the `μ_n`-structured
   axes `{p1=0}∪{p2=0}` — exactly the condensate and its dilation strata. At `A≲1` (the
   challenge regime) `Λ_max = Λ₀` *on the nose* (`28 = C(8,2)` at `m=8`). The peak is the
   condensate, nothing more.
2. **No incommensurate stripe.** Removing the commensurate axes, the interior (generic `z`)
   maximum stays within a **small bounded factor (≤1.75)** of the Poisson prediction, **with no
   runaway as `A→0`** — the ratio does not grow toward the phase boundary. There is no
   generic-wavevector Bragg peak. The stripe/supersolid channel is empty in the measured range.
3. **The peaks that are not `z=0` are still arithmetic, not random.** The `m=5` peak sits at a
   *fixed* `(1,1)` across every prime tested (`p=353,641,1153,2113`), a translate-of-commensurate
   configuration (the identity element `1` adjoined to an `i`-structured antipodal set), **not** a
   random incommensurate fluctuation — a random peak would move with `p`. Crystallization always
   condenses onto arithmetically-structured syndromes.

> **So crystallization in this domain is condensation onto the coset/torsion-structured
> syndromes — it *is* the condensate — and the torsion-coset theorem
> (`dim H ≤ ⌊m/(w+1)⌋−1`) proves that channel is polynomially bounded. The incommensurate
> channel shows no crystallization at all.**

## 4. The honest nuance — the gas is not pure Poisson

The clean "gas = Poisson, cluster expansion trivially converges" story is **too strong, and the
data says so.** After removing the commensurate axes, the interior value-distribution cumulants
are *bounded but not `1`*: `κ₆/mean` runs `≈ 30–630`, not `≈1`. So there is genuine connected
sub-structure in the interior. Its source is visible: **a hierarchy of translated condensate
clusters** (the `(1,1)`-type resonances — commensurate configurations shifted by adjoining
specific structured elements), a "secondary condensation" on top of the primary `z=0` one.

This is more hopeful than either alternative:

- it is **not** an unstructured heavy tail (which would signal a genuine incommensurate
  instability and break the residue), and
- it is **not** trivial Poisson (which would make the proof easy but is false),

but a **bounded, arithmetically-structured** correction: connected clusters that are themselves
coset-translates, hence *enumerable* in the same way the condensate is. Critically, the
interior-max/Poisson ratio does **not** grow as `A→0`, so these clusters do not drive a
transition.

## 5. What this means for the Kotecký–Preiss / cluster-expansion route

The measurement sharpens the `ROTON_SOFTENING.md` proposal. The connected cumulants of the gas
are **bounded and do not diverge toward the phase boundary** — the necessary condition for
cluster-expansion convergence holds empirically. But convergence is **not** from Poisson-ness;
it must come from the connected clusters being *structured translates* whose contributions are
summable because they are coset-organised. So the KP programme becomes concrete:

> Enumerate the connected clusters as translated-condensate configurations, bound their
> activities by the same coset-counting (`dim H`) technology that bounds `Λ₀`, and verify the
> exponentially-weighted sum (the KP criterion) converges. The clusters are arithmetic objects,
> not random ones, so the parabola witness does not apply and the bound is a `μ_n`-specific
> count — i.e. the polynomial-method input `PROOF_STRATEGY.md` §3 asks for, now with an explicit
> target list (the translate-cluster hierarchy) rather than an abstract variety.

This is the first time the "certify pseudorandomness without structure" and "polynomial method"
routes have pointed at the *same* concrete object: the cluster activities are exactly the
higher-order coset-translate counts, and bounding them is both the KP criterion and a
subgroup point-count.

## 6. Bottom line for the three questions

- **Zone:** near-capacity, `γ → γ_c ≈ 1/log n`; the edge of the crystalline phase, where STARK
  soundness is most valuable and least proven.
- **What happens there:** the condensate `Λ₀` grows and crystallizes exactly at `γ_c`; the open
  question is whether the liquid phase survives down to that boundary with no earlier
  gas-driven transition.
- **What crystallization is:** condensation of `m`-subsets onto arithmetically-structured
  (coset/torsion) syndromes — the condensate — which is proved bounded. Measured: **no
  incommensurate (stripe) crystallization**; the generic sector stays within a bounded factor
  of Poisson with no runaway. The residual interior structure is a bounded hierarchy of
  *translated* condensate clusters, an enumerable arithmetic object — which is precisely what a
  cluster-expansion (or polynomial-method) proof would need to bound, and now has as an explicit
  target.
