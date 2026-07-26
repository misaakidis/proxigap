# Entropy and the CLT: Conj:SA is "a pairwise-independent family acting 3-wise independent", and the syndrome wastes < 0.07 bits

*2026-07-26. The thermodynamic/probabilistic reading of the decoding stack. Three exact facts
(§1–§3), one honest degeneracy (§4), and a proof vehicle that is neither of the two standing ones
(§5). Companions: `fri_reading_of_conj_SA.md`, `what_math_must_be_invented.md`,
`rotation_coincidence_picture.md`, `pi_primes_circles_cones.md`.*

`[NOVELTY CHECK LANDED.]` Ranked verdict, folded in below:
**§3's Plancherel bridge is the cleanest new item** · **§2's `H₂` typing is new and better-typed than
the corpus's `H_∞`** · **§1's 3-wise-impossibility is new but the determinant is not, and it is
domain-blind** · **§4's correction resolves a live corpus inconsistency, but "capacity" must become
`δ_LDC` — capacity is REFUTED** · **§5 is NOT new, and its filtration is measured to be the wrong
index.**

---

## 1. Pairwise independence is exact, and it *explains* `R₁` and `R₂` `[THM, VERIFIED]`

Let `φ_{u,v}(x) = ux + vx²` on `x ∈ μ_n`, with `(u,v)` uniform on `F_p²`. For distinct nonzero
`x, y`:

```text
det [ x  x² ; y  y² ]  =  xy(y − x)  ≠  0 ,
```
so `(φ(x), φ(y))` is **uniform on `F_p²`**: the family is **exactly pairwise independent
(2-universal)**. `[VERIFIED]` `0 / 120` singular pairs at `(16,337)`.

Two moments follow with no arithmetic at all:

| `(n,p)` | `E\|S\|²` | `n` | `E\|S\|⁴` | `2n²−n` | `E\|S\|⁶ = R₃` | Wick `6n³` |
|---|---|---|---|---|---|---|
| (8, 73) | 8 | 8 | 120 | 120 | 2 528 | 3 072 |
| (16, 337) | 16 | 16 | 496 | 496 | 22 912 | 24 576 |
| (16, 257) | 16 | 16 | 496 | 496 | 22 480 | 24 576 |
| (32, 1217) | 32 | 32 | 2 016 | 2 016 | 192 128 | 196 608 |

> `[PRIOR ART]` **The determinant is already in the corpus** — `collision_code_MDS.md` Theorem C
> proves `det = x_a x_b(x_b − x_a) ≠ 0` verbatim, cashed as *dual distance 3 ⇒ MDS/GRS*. What is
> absent is the **probabilistic** reading: no hits anywhere for `pairwise independent`, `2-universal`,
> `universal hash`, `limited independence`, `ε-biased`, `leftover hash`.
>
> **`R₁ = n` and `R₂ = 2n² − n` are forced by 2-universality alone.** The corpus derives them by
> twist-pairing combinatorics and flags them as "no geometry needed" (`STATE.md` §4,
> `monodromy_w2_execution.md`). This says *why*: they are the Gaussian 2nd and 4th moments of a
> pairwise-independent family, and nothing about `μ_n` beyond `x ↦ (x,x²)` being injective is used.

**And 3-wise independence is structurally impossible.** The family has **two** parameters, so
`φ(x₃)` is a linear function of `φ(x₁), φ(x₂)` — the image is a 2-plane in `F_p³`. Hence:

> ### The statement
> ```text
> Conj:SA  ⟺  a pairwise-independent family behaves like a 3-wise independent one
>              in the 6th moment, up to a constant.
> ```
> The 6th moment is the *first* one where three points can conspire, and `Exc` is exactly that
> conspiracy count. This places the difficulty where the algebra says it must be, and puts the
> conjecture in the limited-independence / pseudorandomness idiom rather than the Gauss-sum one.

> ### `[FENCE — binding, and the corpus pre-emptively wrote it]`
> `sidon_is_newton.md:29–38` **downgrades a banked theorem for exactly this failure mode**: `P_w` is
> `B_2[1]` for every odd `p` and every `w ≥ 2` — true, but "a fact about moment curves, **not about
> `μ_{2^v}`**, and it carries no arithmetic information. **It should not be cited as a property of
> our domain.**" The corpus's own derivation of `R₂` is Newton's identities, and `sidon_is_newton.md`
> verifies `R₂`'s excess is `0` on **random, non-subgroup** sets.
>
> **2-universality is in that same class: true, domain-blind, therefore not arithmetic leverage.**
> Use it to *explain* `R₁, R₂` and to *state* the target. Do not use it as input to a bound — the
> conjecture's content is entirely in what 2-universality does **not** see.

---

## 2. Rényi-2: the syndrome map wastes **less than 0.07 bits** `[DERIV + MEASURED]`

Normalise the fibre count, `μ(z) = G(z)/n³`. Collision probability `= Σ_z μ(z)² = R₃/n⁶`, so the
**collision (Rényi-2) entropy** is `H₂ = −log₂(R₃/n⁶)`. Against the forced diagonal `D₃`:

```text
H₂^max − H₂  =  log₂(R₃ / D₃)  =  log₂(1 + Exc/D₃) ,
```
so **Conj:SA ⟺ the syndrome map loses at most `O(1)` bits of collision entropy.**

`[MEASURED]` At the worst point in the entire corpus — `n = 64`, `p = 7937`, `Exc/n³ = 0.281`,
the one genuinely exceptional prime — `Exc/D₃ = 0.048`, so the deficit is

```text
log₂(1.048)  =  0.068  bits .
```

> **Conj:SA asks the syndrome to waste at most a constant number of bits. Measured, it wastes under
> a tenth of one bit, at the worst prime known.** In crypto terms: `(e₁,e₂)` is a **good universal
> hash on 3-multisets of `μ_n`.** `[CORRECTION]` I first wrote "at the birthday bound" — wrong.
> The output space `p² ≈ n⁴` is **larger** than the input space `N ≈ n³/6`, so we are input-limited,
> not output-limited: the ideal is `cp = 1/N`, and `cp(Σ) = R₃/n⁶ ≈ 6/n³ = 1/N`. The correct phrase
> is **"as close to injective as counting allows"** — `Σ` is `ε`-almost-universal with `ε` within
> `O(1)` of the information-theoretic optimum. That is a *stronger* statement than the birthday
> bound, and the right one. That is the
> framing to use for a STARK audience — it makes the conjecture sound like something one expects.

> ### `[NOVELTY: new, and *better-typed* than what the corpus uses]`
> The corpus works in **min-entropy**, not collision entropy: `THE_ROOT.md:71` — "`Λ_max = 2^{H_∞}` |
> **min-entropy needs all Rényi orders = all moments = the problem**"; and
> `johnson_landauer_residual_entropy.md:22–55` ties `log₂Λ_max` to `H_∞` and to residual
> ground-state entropy, graded `[ANALOGY, sharp]`.
>
> **That is the wrong Rényi order for Conj:SA.** `Λ_max` is an `ℓ^∞` functional and needs the whole
> Rényi ladder — the corpus says so itself. `Exc` is an `ℓ²` functional and needs exactly `H₂`. The
> corpus repeatedly conflates the two, and `fibre_max_sharpening.md:12,167–169` measures the price of
> the passage: `ℓ² → ℓ^∞` costs `n^{3/2}`. **Banking the order distinction is the point of this
> section.** `[CAUTION]` `THE_ROOT.md:71` carries a sign slip (`2^{−H_∞}` on one line, `2^{H_∞}` on
> another) — do not inherit it.

---

## 3. Entropy fixes the radii: annealed → capacity, second moment → Johnson, quenched → the truth

For a random received word, `E[Λ] ≈ q^{k+δn−n} = q^{n(ρ+δ−1)}` (code dimension + flat dimension vs
ambient). So the **annealed entropy density** is `s_ann(δ) = ρ + δ − 1`, and **capacity is exactly
where it crosses zero**. (Small `q`: `ρ + H_q(δ) − 1`; the large-field limit linearises `H_q`.)

| level | method | radius |
|---|---|---|
| annealed (1st moment) | `E[Λ]` | capacity, `e = ρ` |
| second moment | Cauchy–Schwarz on the position-occupancy `m_a` | Johnson, `e = √ρ` |
| quenched (all moments) | — | the truth, open |

> **"RS is list-decodable to `δ_LDC`" *is* the statement quenched `=` annealed** — the no-glass
> statement. **And the max is over syndromes `z`, not over primes `p`.**
>
> `[HARD CORRECTION — capacity is REFUTED, not open]` I wrote "list-decodable to capacity"
> throughout this session, including in `fri_reading_of_conj_SA.md`. **The original capacity
> conjectures are false**: `proximity_prize_report.md:16`, and `proximity_prize_note.md:9` —
> `δ* ≤ H_q^{-1}(1−ρ) + o(1)` by first-moment counterexamples (Diamond–Gruen 2025/2010;
> Crites–Stewart 2025/2046; BCHKS 2025/2055), with failure already at `O(1/log n)` *below* capacity
> for certain prime-field families. The correct endpoint is
> ```text
> δ_LDC = H_q^{-1}(1−ρ) ≈ (1−ρ) − h₂(δ)/log₂ q ,
> ```
> i.e. `h₂(ρ)/log₂q` **below** capacity — at `q = 2^61` that is `≤ 0.016`, numerically small but
> conceptually essential. **Say `δ_LDC`, never "capacity".** The annealed derivation itself is
> present and exact (`rs-list-decoding-smooth-domains-notes.md:103`, verified at
> `n=256,k=128,q=257`: crossing at `δ=0.3828` vs `δ_LDC=0.3805`), and the average-case story is
> **closed** there: "annealed = quenched = `H_q^{-1}(1−ρ)`".
>
> `[CORRECTION to `pi_primes_circles_cones.md` §3a — and it resolves a live corpus inconsistency]`
> `NAME.md:22` and `NAME_v2_assessment.md:11` state C1 as "quenched = annealed" with the max over
> **primes 𝔭**; `self_averaging_gate_after_two_tracks.md:13,42–47` states it with the max over
> **syndromes `z`**. Those are inconsistent, and the second is correct. I measured that the worst case over
> **primes** costs a factor `2.4` and concluded "the self-averaging name points at the wrong
> coordinate". That stands as a measurement, but the conclusion was drawn too broadly: the
> glass/order-parameter question is real, it just lives over `z`. This is consistent with
> `self_averaging_gate_after_two_tracks.md:42–47`, where `Λ_max = max_z G(z)` is the extremal
> functional and recovering it costs a union bound over `≈ p²` **syndrome fibres**. Disorder
> average over `p`: cheap. Extremal over `z`: the whole problem.

### 3a. The Plancherel bridge `[NEW — the cleanest item here, and it costs one line]`

```text
Ĝ = S³        ⟹        ‖G‖₂²  =  ‖S‖₆⁶ / p²  .
```
**The 6th moment of `S` *is* the second moment of `G`.** The corpus asserts *both* sides constantly
and uses them interchangeably — `R₃ = (1/p²)Σ|P|⁶` (`core_object.md:170`,
`targetE_facec_conditioned_energy_attack.md:31`, `[THEOREM] verified exact`) and `R₃ = Σ_z G(z)²`
(`core_object.md:183,204`, `collar_bound_and_collective_routes.md:135`) — but **never writes
`Ĝ = S³` and never names the equality as Parseval.** Greps for Parseval/Plancherel return only the
archimedean Mahler bound and an unrelated per-frequency cost. The nearest framing is the
two-replica partition function (`c1_inspiration_menu.md:131`) — the replica reading, not the Fourier
one.

And then the occupancy correspondence, which is **absent from the corpus entirely**:

> **Johnson is the second moment of the *position*-occupancy `m_a`; Conj:SA is the second moment of
> the *syndrome*-occupancy `G`.** Same tool, different fibration.

That is why the `[THM negative]` on bounded moments reads as it does: past Johnson you must control
`max_z G` — an `ℓ^∞` functional — and no finite family of moments encodes a sub-Gaussian tail.
`[CAVEAT]` the *derivation* of Johnson as a second-moment bound is standard textbook material, not
novel; it is simply not written down in this corpus.

---

## 4. The thermodynamic limit is degenerate — state this, don't hide it

Below capacity `s_ann < 0`: the typical list is **empty** and the extensive entropy is identically
zero. All the content is **sub-extensive** — `Λ` is `poly(n)` or `O(1)`, never `e^{cn}`.

> **The thermodynamic limit kills the question rather than answering it.** The leading order is free;
> the subleading order is the entire problem. That is why the physics analogies keep half-working,
> and it is consistent with the corpus's own observation that sub-extensive residual entropy at fixed
> filling is unusual in physics (`sweep32_consequences.md`).

**Use entropy as bookkeeping, not as physics.** It gives capacity exactly and the Rényi-2 statement
exactly. There is no free energy to minimise, no temperature, no dynamics — the corpus's standing
fence (`prime_thermo_zeta_fence.md`, and the Matsubara–Matsuda caution) is right and this note does
not weaken it.

---

## 5. A proof vehicle that is neither of the two standing ones

What is needed (`what_math_must_be_invented.md` §2) is the **moderate-deviation** tail
`#{|S| ≥ λ√n} ≪ p²e^{−cλ²}` for `λ ∈ [1,4]` — i.e. a CLT that holds *off* the bulk. And §1 says we
already have exact 2-wise independence.

> `[NOVELTY: NOT new. The corpus has this as a listed, un-executed lead.]`
> `c1_inspiration_menu.md:145–158`, item 6 "**Tower martingale — self-average along `v`, not along
> `p`**": Azuma along a filtration, Guerra-style interpolation in `v`, the explicit rationale that
> it "**dodges the banked obstruction**", and a concrete test (`F_v(p) = log(1+Exc(2^v;p))`,
> measure increments). And hypercontractivity is present **and measured**: `c1_hypercontractive.md`
> gives `C_*` = the hypercontractive deficit, `C_* ∈ [0.92, 1.54]` across cells, with
> Bonami–Beckner-on-the-cube as its avenue 1. **What is new here is only the *target*** — the menu
> item aims at `Exc` increments; this aims at the **law of `|S|` over `(u,v)`** in the
> moderate-deviation range.

> **Vehicle: a martingale CLT along the fold filtration `μ_n ⊃ μ_{n/2} ⊃ … ⊃ μ_1`,** with
> **hypercontractivity** as the tool that upgrades low-order independence into Gaussian tails
> (Bonami–Beckner: degree-`d` functions satisfy `‖f‖_q ≤ (q−1)^{d/2}‖f‖₂`, hence `e^{−cλ²}` tails,
> with *absolute* constants and no `ε` — the constant-producing family of §1 of
> `what_math_must_be_invented.md`).

**The obstruction, named honestly.** The randomness lives in `(u,v)` — two degrees of freedom
driving `n` phases — so the martingale increments are not free. That dependence **is** the rank
collapse `φ(n) → 1` (THE ROOT), which is the same obstruction under a third name. Bridging it is the
invention; but the *shape* is right, and it is the only route on the list that natively outputs
`e^{−cλ²}`.

`[SCOPE CHECK — RESOLVED, in our favour]` `self_averaging_gate_after_two_tracks.md:42–47,103` is
about `Λ_max = max_z G(z)` as an "**extremal / order-parameter functional**", and every named dead
tool (Guerra–Toninelli, Pastur–Shcherbina, Efron–Stein, McDiarmid, Ghirlanda–Guerra, ALR/KP) is
*concentration of an extremum*. **A distributional CLT for `|S|` over `(u,v)` is a different object
and is not foreclosed** — `c1_inspiration_menu.md:145` says so in the corpus's own words.

> ### `[CONTRADICTION — the fold filtration is MEASURED to be the wrong index]`
> `partial_c1_dispersion_route.md:41–44`: the fold is "a **filtration `ℤ/2^k ↠ ℤ/2^{k−1}`
> (carry-coupled, not a product)**, and **MEASURED here to factor the WRONG index** — it thins the
> *outer* sector torus (which already self-averages, `R_inc = O(1)`) and leaves the **inner
> per-sector conductor (the wall) untouched**."
>
> Two consequences. (i) "**Carry-coupled, not a product**" is the direct obstacle to a martingale:
> the 2-adic digit increments are not independent, so Azuma needs bounded increments **proved**, not
> assumed — and `c1_inspiration_menu.md:154` lists exactly that as its unverified hypothesis
> ("*If* increments are uniformly bounded"). **Nobody has measured them.** (ii) The measured
> wrong-index result is against `Exc`; whether it also blocks the `|S|`-law target is untested.
>
> **`[RESOLVED, same day — the increments were measured and the hypothesis is FALSE.]`**
> `tower_increments_measured.md`: below the window the increment is exactly `6 log 2 = 4.159` (pure
> birthday, `Exc ∼ n⁶` at fixed `p`; measured `3.85–4.34`), but at the **ignition rung — the
> in-window one, the only one with arithmetic content — the increment is `≈ log2 + 2log n`** and
> grows without bound (measured `8.44–11.77` at five ignition scales, matching `Exc ≈ 2n²`). Azuma
> on this filtration therefore pins `Exc` only to within `n^{O(1)}`.
>
> **And retargeting to the `|S|` law does not repair it**: the defect is a property of the
> *filtration*, not the statistic — all the content enters at one rung, so any martingale on the
> fold tower has one unbounded increment there. This corroborates
> `partial_c1_dispersion_route.md:41–44`'s wrong-index measurement from the other side. **Vehicle
> closed as stated**; what would revive it is a different filtration that splits the ignition, and
> none is known.

---

## 6. Status

| item | tag |
|---|---|
| `φ_{u,v}(x) = ux+vx²` is **exactly pairwise independent** on `μ_n` | **[THM, VERIFIED]** `0/120`; the determinant is **already** `collision_code_MDS.md` Thm C |
| 2-universality is **domain-blind** ⟹ explanation and framing only, **never leverage** | **[FENCE]** `sidon_is_newton.md:29–38` |
| `R₁ = n`, `R₂ = 2n²−n` are **forced by 2-universality alone** | **[DERIV, VERIFIED 4/4]** |
| 3-wise independence structurally impossible (2 parameters) ⟹ Conj:SA = "2-wise acts 3-wise in the 6th moment" | **[DERIV]** |
| Conj:SA ⟺ collision-entropy deficit `= log₂(1 + Exc/D₃) = O(1)` bits | **[DERIV, NEW]** — and `H₂` is the *right* order; corpus uses `H_∞`, which needs all orders |
| **measured worst-case deficit `= 0.068` bits** (`n=64`, `p=7937`) | **[MEASURED]** |
| capacity `=` where the **annealed** entropy density crosses zero | **[DERIV]** |
| "list-decodable to **`δ_LDC`**" `=` quenched `=` annealed `=` no-glass, **over `z` not `p`** | **[DERIV]** — resolves the `NAME.md` vs `self_averaging_gate` inconsistency |
| **capacity is REFUTED**; the endpoint is `δ_LDC = H_q^{-1}(1−ρ)` | **[CORRECTION]** `proximity_prize_report.md:16` — propagate to `fri_reading_of_conj_SA.md` |
| **`Ĝ = S³` ⟹ `‖G‖₂² = ‖S‖₆⁶/p²`**, and Johnson ↔ Conj:SA as position- vs syndrome-occupancy | **[THM, Plancherel — the cleanest NEW item]**; both sides used constantly, bridge never named |
| thermodynamic limit is **degenerate**: extensive entropy `≡ 0` below capacity, all content sub-extensive | **[DERIV]** — honest caveat |
| martingale CLT along the fold filtration + hypercontractivity | **[NOT NEW]** `c1_inspiration_menu.md:145–158`; tool measured in `c1_hypercontractive.md` |
| the concentration foreclosure does **not** cover a distributional CLT | **[RESOLVED in our favour]** |
| **the fold filtration is carry-coupled and MEASURED to factor the wrong index** | **[CONTRADICTION]** `partial_c1_dispersion_route.md:41–44` — answer before pursuing |
| tower increments **measured**: `6 log 2` below the window, **`≈ 2 log n` at ignition** | **[MEASURED — hypothesis FALSE]** `tower_increments_measured.md` |
| the `\|S\|`-law retarget does **not** repair it (defect is in the filtration) | **[DERIV]** — vehicle §5 closed as stated |
