# THE PRIZE, RIGOROUSLY — ROUND 62: chaos — the fold is a dynamical system, and it is nilpotent

> **⚠ §3 CORRECTED BY R79.** The crystal is **not** a center manifold. With the crystal content `c`
> as a parameter the fold obeys `α' = c + (α−c)²` (R79 E2), whose Jacobian on `(c,α)` has eigenvalues
> `1` tangential and `0` transverse to the fixed line `α = c` — a **normally attracting** invariant
> manifold, hence robust, not structurally unstable. §3's inference "our difficulty is a
> non-hyperbolicity" is **withdrawn**; §1, §2, §4, §5 stand. See
> `notes/PRIZE_PROOF_ROUND79_20260815.md`.
**2026-08-15.** R61 found that the band folds and that folding is an iterated map. So ask the
dynamicist's questions of it. Every answer inverts the naive expectation.

> **1. THE FOLD IS NILPOTENT, NOT CHAOTIC.** On exponents the fold is `r ↦ 2r mod n`. For `n = 2^m`
> every orbit reaches `0` in `≤ m` steps: **no nontrivial periodic orbit, no dense orbit,
> topological entropy zero**, and 2-adically `|2r|₂ = |r|₂/2` — a **contraction**, Lyapunov exponent
> `−log 2`. For `n` odd the same map is invertible with cycles of length `ord_n(2)` — genuinely
> mixing. **The smooth domain is the maximally NON-chaotic choice, and that is the difficulty: the
> pseudorandomness every proof needs is exactly what the domain's own dynamics refuses to supply.**
>
> **2. COSETS ARE CYLINDER SETS.** Exponents are `m`-bit strings; the fold is *"∀ over the top bit"*;
> a set survives `j` folds iff it is defined by its bottom `m−j` bits alone — a **cylinder**.
> Cylinder = coset. **Theorem R-C is the statement that the only fold-invariant agreement sets are
> cylinders**, i.e. a symbolic-dynamics classification.
>
> **3. THE CRYSTAL IS A CENTER MANIFOLD.** On densities the fold is `g(α) = α²`: `g′(0) = 0`
> (super-attracting), `g′(1) = 2` (repelling). Cosets obey `α ↦ α`: **multiplier exactly 1 —
> neutral, non-hyperbolic.** Hyperbolic dynamics is structurally stable; a center manifold is not.
> **That the answer turns on delicate arithmetic — char 0 versus mod `p`, R50/R51's sporadics — is
> precisely what non-hyperbolicity predicts.**
>
> **4. THE HIERARCHY IS THE SUBGROUP LATTICE.** `n = 2^m` is the **unique** shape whose subgroup
> lattice is a single chain, of length `m` — the deepest hierarchy at a given size (GREM). A prime
> `n` has no proper subgroup at all (REM), and prime/random-ish domains are exactly where the
> literature reaches capacity. **FFT-friendliness is not incidental to the prize: it is the
> hypothesis that maximises the hierarchy, hence the freezing, hence the difficulty.**

---

## 1. Is the fold chaotic? No — it is nilpotent

| `n` | shape | orbit structure of `r ↦ 2r` | topological entropy |
|---|---|---|---|
| `2^8`, `2^12`, `2^20` | `2^m` | transient `m`, **cycle length 0** | **0 (nilpotent)** |
| 255 = 3·5·17 | odd | transient 0, **cycle 8** | positive |
| 257 | prime | transient 0, **cycle 16** | positive |
| 1021 | prime | transient 0, **cycle 1020** | positive |
| `2^4·3^2` | mixed | transient 4, cycle 6 | positive on the odd part |

For `n = 2^m` the odd part is `1`, so **every** exponent is transient and reaches `0` in at most `m`
steps. There is no invariant measure with support beyond the fixed point, no mixing, and no
equidistribution. In the 2-adic metric the map is a strict contraction with rate `1/2`.

> **The one property a proof most needs from the domain — that iterating the fold scrambles
> structure — is exactly the property `n = 2^m` is chosen to destroy.** FFT-friendliness and
> pseudorandomness are in direct opposition, and the prize sits on the wrong side of that trade.

This is the dynamical statement of the corpus's `QUANTIZATION.PROTECTS.WINDOW` and of R74/R85's
"pseudorandomness input", now with a reason rather than an observation.

## 2. Symbolic dynamics: fold-invariant = cylinder = coset

Write exponents as `m`-bit strings. The two preimages of `j ∈ ℤ/2^{m−1}` are `j` and `j + 2^{m−1}`,
which differ only in the **top** bit. So

> `fold(S) = {j : both top-bit completions of j lie in S}` — the universal quantifier over the top
> bit — and `fold^j(S)` is the set of `(m−j)`-bit suffixes **all** of whose `2^j` top-completions lie
> in `S`.

Hence `S` is fold-invariant iff membership does not depend on the high bits — iff `S` is a
**cylinder set**, which for the multiplicative group is exactly a **coset of a subgroup `μ_d`**
(`μ_d = {i : the bottom log₂(n/d) bits of i are 0}`).

> **Theorem R-C — "in characteristic zero the neutral sets are exactly the `2^{n/d₀}−1` coset
> unions" — is a symbolic-dynamics classification: the only shift-invariant agreement sets are the
> cylinders.** And its open mod-`p` residue is the question of whether the shift has any *exotic*
> invariant set.

## 3. The multipliers: our difficulty is a non-hyperbolicity

| dynamics | fixed point | multiplier | type |
|---|---|---|---|
| generic, `g(α) = α²` | `α = 0` | `0` | super-attracting |
| generic, `g(α) = α²` | `α = 1` | `2` | repelling |
| **coset, `g(α) = α`** | **every `α`** | **`1`** | **neutral (parabolic)** |

The coset family is a **line of neutral fixed points**. In dynamical systems this is the one regime
with no general theory: hyperbolic invariant sets are robust under perturbation (structural
stability, shadowing, Markov partitions), and neutral ones are not — their fate is decided by
higher-order and arithmetic data. **The prize's dependence on characteristic, on `p`, and on
`d₀ | n` is the expected symptom, not an accident.**

## 4. Thermodynamic formalism: two branches and a first-order crossing

The radius ladder `1 − ρ^{1/t}` (R61 §5) is a **Rényi-index** ladder, and the machinery built for
fractional index is the thermodynamic formalism: a pressure function and a Legendre transform. Here
the pressure has two branches — the **gas** (annealed count) and the **crystal** (coset family):

> `F_gas(δ) = n·log₂q·(ρ − 1 + H_q(δ))`,  `F_cry(u) = log₂C(u−1, ρu)` at `δ = 1 − ρ − 1/u`.

| `ρ` | crystal dominates through | gas takes over at | binding level `u_min` | latent heat (budget − `F_cry` one level below) |
|---|---|---|---|---|
| 1/2 | `u = 128` (123.17 bits) | `u = 256` | **256** | `128 − 123.17 =` **4.829 bits** |
| 1/4 | `u = 256` (203.15) | `u = 512` | **256** | 28.19 bits |
| 1/8 | `u = 256` (135.23) | `u = 512` | **256** | 61.85 bits |
| 1/16 | `u = 512` (168.82) | `u = 1024` | **512** | 45.03 bits |

Two readings.

- **The binding level is the phase boundary.** At `ρ = 1/4, 1/8, 1/16` the binding level is the
  *last* level where the crystal branch dominates the gas. At `ρ = 1/2` it is the *first* gas
  level — off by one, and that is the same one-doubling Stirling defect R60 §4 isolated. **The
  birthday point is a phase boundary that has slipped by exactly one level.**
- **The `4.829` bits is reproduced**, but it is the *same* arithmetic as the corpus's Stirling
  defect `½log₂(64π)+1`, not an independent derivation.

**And the crossing is a kink, i.e. first order.** That has a consequence for R61 §7's target: in the
thermodynamic formalism a first-order transition in the pressure means the Legendre transform has a
**linear segment** — an interval of the conjugate variable that all maps to one point. **If the
`t`-ladder's conjugate pair is the one that kinks here, then fractional `t ∈ (1,2)` is vacuous on the
coexistence interval, and R61 §7's target closes.** That is the decisive test to run, and it is
exactly what the formalism is for.

## 5. The hierarchy is the subgroup lattice — and `2^m` maximises it

| `n` | subgroup lattice | chain depth | class |
|---|---|---|---|
| `2^20` | `chain(20)` | **20** | **GREM: maximal hierarchy** |
| `2^10` | `chain(10)` | 10 | GREM |
| `1296 = 2^4·3^4` | `chain(4) × chain(4)` | 8 | intermediate |
| `1155 = 3·5·7·11` | four `chain(1)`s | 4 | intermediate |
| `1021` (prime) | `chain(1)` | **1** | **REM: no proper subgroups** |

> **`n = 2^m` is the unique shape whose subgroup lattice is a single chain**, hence the deepest
> hierarchy at a given size. That is the GREM of R60, now derived from the arithmetic rather than
> asserted by analogy — and it is the same fact as §1's nilpotency, since a chain lattice is exactly
> what a nilpotent multiplier produces.

## 6. KAM: the crystal is an invariant torus, and R-F is its Diophantine condition

The last chaos-side transfer, offered as a frame rather than a result. In a near-integrable system
the invariant tori that survive perturbation are those whose frequencies satisfy a **Diophantine
(small-divisor) condition**; the tori that break are the resonant ones, and the measure of the
resonant set is what KAM bounds.

- **The crystal is the invariant torus** (§3: a neutral invariant family).
- **R-F is its Diophantine condition.** Theorem R-F bounds the exceptional primes by a norm:
  `P(n,w,a) ≤ (4a)^{φ(n)/2}`, and a sporadic exists only when `p` divides one of finitely many
  norms — **a small divisor, verbatim**.
- **R50/R51's mod-`p` sporadics are broken tori**, at exactly the resonances where the divisor is
  small.
- What KAM would demand next is a **measure** bound on the resonant set, and the programme's
  surviving heuristic — the orbit first moment `n^{s−1}/(s!p^w)` (R58 §3) — is precisely such a
  measure estimate. **It is a heuristic in exactly the place KAM needs a theorem.**

## 7. What chaos says to do

1. **Run the Legendre test of §4.** A first-order kink would close R61 §7's fractional-`t` target;
   a second-order one would open it. Either way it decides the only remaining analytic direction,
   and it is a finite computation on two explicit branches.
2. **The small-divisor measure bound (§6).** Turn the orbit first moment into a KAM-style estimate
   on the resonant set. This is the same target as closing R-C mod `p` on `w+3 ≤ s ≤ d₀−1`, now with
   a named technique and a named form for the answer.
3. **Do not expect pseudorandomness from the domain.** §1 is the reason every "the instance behaves
   like the ensemble" step has failed: the domain's dynamics has zero entropy by construction. Any
   proof must import its randomness from the *field* (`p`, the arithmetic) and never from `ℒ`.

## 8. Fences

§1's orbit computation is exact and elementary; "topological entropy zero" is the standard
consequence of nilpotency and is asserted, not proved here. §2's cylinder ↔ coset identification is
exact; calling R-C a symbolic-dynamics classification is a restatement, not a new theorem. §3's
multipliers are exact for the density map, which is itself the **generic** law of R61 §3 — a
heuristic for typical agreement sets, with the coset line as its exact exception. §4's two-branch
table is exact arithmetic; the `4.829` bits is the corpus's Stirling defect re-derived, not
independent evidence; and the "binding level = phase boundary" observation is a pattern over four
rates, not a proof. The first-order/Legendre consequence is stated **conditionally** — the conjugate
pair has not been identified, and until it is, §4's last paragraph is a proposed test, not a result.
§5 is exact. **§6 is an analogy throughout**; no KAM theorem is invoked or adapted, and the
identification of R-F with a Diophantine condition is a description of its shape. **The prize is not
proved.**
