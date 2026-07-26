# Entropy and the CLT: Conj:SA is "a pairwise-independent family acting 3-wise independent", and the syndrome wastes < 0.07 bits

*2026-07-26. The thermodynamic/probabilistic reading of the decoding stack. Three exact facts
(§1–§3), one honest degeneracy (§4), and a proof vehicle that is neither of the two standing ones
(§5). Companions: `fri_reading_of_conj_SA.md`, `what_math_must_be_invented.md`,
`rotation_coincidence_picture.md`, `pi_primes_circles_cones.md`.*

`[NOVELTY CHECK IN FLIGHT — do not quote §1–§5 as new until it lands.]`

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
> hash on 3-multisets of `μ_n`, with collision probability at the birthday bound.** That is the
> framing to use for a STARK audience — it makes the conjecture sound like something one expects.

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

> **"RS is list-decodable to capacity" *is* the statement quenched `=` annealed** — the no-glass
> statement. **And the max is over syndromes `z`, not over primes `p`.**
>
> `[CORRECTION to `pi_primes_circles_cones.md` §3a's framing]` I measured that the worst case over
> **primes** costs a factor `2.4` and concluded "the self-averaging name points at the wrong
> coordinate". That stands as a measurement, but the conclusion was drawn too broadly: the
> glass/order-parameter question is real, it just lives over `z`. This is consistent with
> `self_averaging_gate_after_two_tracks.md:42–47`, where `Λ_max = max_z G(z)` is the extremal
> functional and recovering it costs a union bound over `≈ p²` **syndrome fibres**. Disorder
> average over `p`: cheap. Extremal over `z`: the whole problem.

**The moment ladder is the radius ladder**, and the "6" is only a Fourier exponent: `Ĝ = S³`, so by
Plancherel `‖G‖₂² = ‖S‖₆⁶`. **The 6th moment of `S` *is* the second moment of `G`.** Johnson is the
second moment of the *position*-occupancy; Conj:SA is the second moment of the *syndrome*-occupancy.
Same tool, different fibration — which is why the corpus's `[THM negative]` reads as: past Johnson
you must control `max_z G`, and no finite family of moments encodes a sub-Gaussian tail.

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

`[SCOPE CHECK REQUIRED]` `self_averaging_gate_after_two_tracks.md` forecloses **concentration**
routes because `Λ_max` is an extremal functional. A martingale CLT for the **distribution of `|S|`
over `(u,v)`** is a distributional statement about a smooth functional, not a concentration
statement about an extremum — so the foreclosure may not transfer. **This must be verified against
that note before the vehicle is relied on.**

---

## 6. Status

| item | tag |
|---|---|
| `φ_{u,v}(x) = ux+vx²` is **exactly pairwise independent** on `μ_n` | **[THM, VERIFIED]** `0/120` singular pairs |
| `R₁ = n`, `R₂ = 2n²−n` are **forced by 2-universality alone** | **[DERIV, VERIFIED 4/4]** |
| 3-wise independence structurally impossible (2 parameters) ⟹ Conj:SA = "2-wise acts 3-wise in the 6th moment" | **[DERIV]** |
| Conj:SA ⟺ collision-entropy deficit `= log₂(1 + Exc/D₃) = O(1)` bits | **[DERIV]** |
| **measured worst-case deficit `= 0.068` bits** (`n=64`, `p=7937`) | **[MEASURED]** |
| capacity `=` where the **annealed** entropy density crosses zero | **[DERIV]** |
| "list-decodable to capacity" `=` quenched `=` annealed `=` the no-glass statement, **over `z` not `p`** | **[DERIV]** — corrects my earlier over-broad framing |
| `‖G‖₂² = ‖S‖₆⁶` — the 6th moment of `S` **is** the 2nd moment of `G` | **[THM, Plancherel]** |
| thermodynamic limit is **degenerate**: extensive entropy `≡ 0` below capacity, all content sub-extensive | **[DERIV]** — honest caveat |
| martingale CLT along the fold filtration + hypercontractivity | **[OPEN vehicle]**, scope-check against the concentration foreclosure required |
