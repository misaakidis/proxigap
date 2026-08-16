# THE PRIZE — ROUND 99: the proof-complexity barrier — why R98's certificate had to be archimedean, and why it stops at weight 15
**2026-08-16.** Prompted to look at Bonacina–Galesi–Lauria (MFCS 2022, *On Vanishing Sums of Roots
of Unity in Polynomial Calculus and Sum-of-Squares*) — Tseitin over Fourier variables, knapsack,
Sokolov's lifting, Blekherman's theorem, SoS over `ℂ`. It supplies a **fourth barrier class**, of a
kind the programme did not have: not "this technique fails" but **"no short proof exists in this
system."**

> **THEIR THEOREMS.** For `SRU^{κ,r}_n` = `{Σ_{j∈[n]} x_j = r, x_j^κ = 1}`:
> - **Theorem 1 (degree).** If `κd ≤ min{r₁+r₂+(κ−1)n+κ, n−r₁−r₂+κ}` there is no `SoS_ℂ`
>   refutation of degree `≤ d`; in particular `SRU^{κ,0}_n` needs degree **`Ω(n/κ)`**.
> - **Theorem 2 (size).** For `κ` prime and `n ≫ κ`, `SRU^{κ,0}_n` has no `SoS_ℂ` refutation of
>   monomial size `2^{o(n)}`.
> - Both hold for `PC_ℂ`, since `SoS_ℂ` simulates it.
> - Machinery: a pseudo-expectation built **from the symmetries** of the polynomial set, correctness
>   via a generalisation of **Blekherman's theorem** to `SoS_ℂ`, and **Sokolov's gadget lifting**
>   from degree to size. Their headline: ***`SoS_ℂ` and `PC_ℂ` cannot capture divisibility
>   arguments.***
>
> **AND OUR CRITERION IS EXACTLY A VANISHING SUM OF ROOTS OF UNITY** (R96): `±α^i ∈ μ_n` since
> `−1 = α^{n/2}`, so a weight-`b` ternary relation is `b` distinct `n`-th roots of unity summing to
> zero mod `p`.
>
> **BUT THEIR BOUNDS ARE VACUOUS AT OUR PARAMETERS**, and I want that on the record before anything
> else: the degree bound is `Ω(n/κ)` with, for us, `κ = n = 256` and at most `b ≤ 128` terms —
> **`Ω(128/256) < 1`.** Their hardness is *many variables, small `κ`*; we are *few variables, huge
> `κ`*. And the case `κ` a **prime power — ours — is explicitly deferred to their journal version.**
>
> **WHAT DOES TRANSFER IS THE DIAGNOSIS, AND IT IS SHARP.** R87/R94 found that the *entire* attack
> ladder is divisibility (`d₀ ∣ r`, `w ∣ k`, `2^J ∣ s`). Their headline is that these systems cannot
> do divisibility. **That predicts the shape of R98's proof**: Theorem 98.1 had to go through
> **complex embeddings and AM–GM** — an *archimedean inequality*, not an algebraic identity — and
> its reach is exactly where that inequality beats `p`: `b^{n/4} < p`, i.e. **weight `≤ 15`.**

---

## 1. The pincer

A certificate for the ternary criterion must live somewhere. Both natural homes are blocked, for
different reasons:

| system | can it express the true reason? | is it short? |
|---|---|---|
| **PC / SoS over `𝔽_p`** | **No.** R98's proof is `Σ_σ\|σ(β_d)\|² = (n/2)b` plus AM–GM — an inequality between complex absolute values. There is no ordering on `𝔽_p` and no archimedean absolute value; the argument is not expressible. | — |
| **PC_ℂ / SoS_ℂ** | Yes — inequalities are what SoS is for. | **Provably not**, for the vanishing-sums family in the regimes where BGL's theorems apply (degree `Ω(n/κ)`, size `2^{Ω(n)}`). |

> **So the true statement is archimedean, and the system that can express archimedean statements is
> the one proved hard for exactly this family.** That is a coherent explanation of why every
> algebraic route in this programme (moments, duality, characters — R88, R89, R91) collapsed back
> onto the same count, and why the one thing that *did* produce an unconditional theorem (R98) came
> from outside the algebra.

## 2. The items, mapped

| item | where it lands here |
|---|---|
| **Tseitin over Fourier variables** | The canonical hard family for counting principles. Ours is a mod-2 counting principle (`b` even, antipodal pairing, `d₀ ∣ s`) sitting inside characteristic `p` — the classic mismatch these lower bounds exploit. |
| **Knapsack** | R97 already identified the criterion as a **low-density modular knapsack** (density `0.7956`). BGL's `κ=2` size bound follows from Sokolov's lifting plus **Grigoriev's linear-degree SoS bound for knapsack** — so the Boolean shadow of our problem is a known hard instance. |
| **SRU degree/size bounds** | Directly our family, but at `κ` prime and `n ≫ κ`; **our regime (`κ = 2^8`, few terms) is the deferred case.** |
| **Boolean encodings** | Their proof passes through `bool-SRU`. Our natural encoding (`x³ = x`, ternary) versus Fourier (`x^κ = 1`) is a genuine choice with different complexity — and BGL open by stressing that "picking the right encoding is essential". |
| **Sokolov gadgets** | The degree→size lifting (their Def. 6, `g_i = κ^{-1}(Σ_j y_{ij} − (ℓ_i − 2κ))`). The tool that would upgrade any degree bound for our system to a size bound. |
| **Blekherman's theorem** | The engine certifying a pseudo-expectation (their Thm 13 generalises it to `SoS_ℂ`); the source of SoS's weakness is that nonnegative ≠ sum of squares. |
| **SoS over `ℂ`** | The correct system for roots-of-unity variables; simulates `PC_ℂ`. |

## 3. The executable proposal this suggests

BGL build their pseudo-expectation **from the symmetries of the polynomial set**. Our system has a
large and explicit symmetry group — the Galois action `(ℤ/n)^×`, which R96–R98 pinned down
completely (signed permutations of the ternary cube; `m ≤ 1` per orbit).

> **Open (99-A).** Construct a degree-`d` pseudo-expectation for
> `{x_i³ = x_i, Σ_i x_i α^i = 0, x ≠ 0}` over `ℂ` (or `𝔽_p`) from its Galois symmetry, following
> BGL §4 / Blekherman. Success would show **no low-degree algebraic certificate for the ternary
> criterion exists** — a barrier result explaining, rather than removing, the programme's
> conditionality at `q ∈ {1,…,5}`.

This is a *barrier* target, not a solution: it would prove that the `2.85`-bit deficit cannot be
closed by an algebraic identity, and that any resolution must be archimedean (R98's route, capped at
weight 15) or computational (R97's lattice route, which reaches `b ≈ 64`).

## 4. Where this leaves the four barrier classes

| class | instrument | what it forbids |
|---|---|---|
| **analytic** | P-M1, R86 §§1–2, R88 | counting and `K`-body arguments, capped at Johnson |
| **metric** | R-T, the two-sided LP collapse | any convex relaxation that sees only distances |
| **arithmetic** | R96 (Dvornicich–Zannier), R98 | Galois rigidity — capped at `m ≤ 1`, so unreachable |
| **proof-complexity** *(new)* | BGL, Grigoriev, Sokolov, Blekherman | short algebraic certificates for divisibility |

## 5. Fences

**BGL's theorems do not apply at our parameters** — `Ω(n/κ) < 1` when `κ = n = 256` — and I have
**not** verified that our refutation problem instantiates any hard family of theirs; the prime-power
case is deferred in the paper I read (conference version; a journal version exists in *computational
complexity* 2023 which I have not obtained). §1's pincer is **structural reasoning, not a theorem**:
"the argument is not expressible over `𝔽_p`" is a statement about R98's particular proof, not a
proof that no algebraic proof exists — which is exactly what Open 99-A would have to establish.
§2's mapping of Tseitin/knapsack to our setting is by analogy of shape (counting mod 2 in
characteristic `p`), not by reduction. §3 is a proposal. **Nothing here bounds anything, and the
prize is not proved.**
