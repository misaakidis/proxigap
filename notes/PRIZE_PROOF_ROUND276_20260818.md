# THE PRIZE — ROUND 276 (analytic + verified): the Grover lens — **the adversary's two free operations are a phase gate and a butterfly, i.e. they generate a Clifford group; and the campaign's kissing catalogue turns out to be a stabilizer-state count exactly**: `τ(BW_{2^m}) = ∏_{i=1}^m (2^i+2)` **is the number of real stabilizer states on `m` qubits** (verified `m = 1…8`: `4, 24, 240, 4320, …, 1260230400`), which upgrades R273's "Barnes–Wall is the fold" to "**the fold's lattice side is the stabilizer polytope**"; the prize's open half restates as **free versus magic**; Gottesman–Knill retro-explains why every attack ever found was explicitly enumerable; and the reason the prize needs a 2-power domain is named — **the subgroup flag is the qubit tensor factorisation, so FRI's FFT choice and the adversary's stabilizer formalism are the same structure**

**2026-08-18.** Instruction: think in phases, angles, diagonals, state vectors and their available
operations, as in Grover's algorithm. Done — and it pays, in one exact identity and one
reformulation of the open question.

---

## 1. The dictionary

`ℂ[μ_256]` is a 256-dimensional Hilbert space carrying `ℤ/2^8` — i.e. **eight qubits**.

| the prize | the quantum object |
|---|---|
| the domain `μ_256` | the **computational basis** `\|x⟩`; `2^8` states, so 8 qubits |
| a word `w` | a **state vector** (unnormalised) |
| the code `RS_k` | a **band projector** `Π_B` — diagonal in the **Fourier** basis (support in a window of `k` frequencies) |
| an agreement set `S`, error support `T` | a **support projector** `Π_T` — diagonal in the **computational** basis |
| the parity-check column at `x = e^{iθ}` | the **plane wave** `\|v_x⟩ = Σ_j e^{ijθ}\|j⟩` — a momentum eigenstate |
| `x ↦ ζx` (rotate the circle) | a **diagonal phase gate** (a `Z`-rotation); in Fourier, a shift |
| the fold `x ↦ x²` | a **radix-2 butterfly** — one layer of the QFT |
| `∏T ∈ μ_n` (R275) | the **self-inversion phase** of `P_T` — a global phase label |
| the list at rung `a` | the fibre of an **`a`-fold orthogonality condition** `P_T ⊥ z^l dμ_w` |

## 2. Grover's actual mechanism, transplanted

Grover is the product of **two reflections**: `R_ω` about the marked set (diagonal ±1 in the
computational basis) and `R_s` about the uniform state (diagonal ±1 in the Fourier basis,
conjugated). By **Jordan's lemma** any two projectors decompose the space into 1- and 2-dimensional
invariant blocks with **principal angles**, and the product of the two reflections is a **rotation
by `2θ_i`** in each block. Grover works because the start state lies in one block.

Our problem has the same two projectors:

> `w` has a codeword at rung `a` **iff** the error `e := w − u` satisfies `Π_T e = e` (supported on
> `T`) and `Π_{B^c} e = Π_{B^c} w` (prescribed syndrome). That is: **one condition in the position
> basis, one in the Fourier basis** — a two-projector problem, with `‖Π_B Π_T‖ = \cos θ_{\min}`.

Two things this immediately explains:

- **MDS = "no principal angle is zero."** `Φ|_{V_T}` is injective for `|T| ≤ 128` exactly because
  a nonzero vector supported on `≤128` points with zero syndrome would be a codeword of weight
  `≤128`, which the distance forbids. The rational-normal-curve arc property is the statement that
  `V_T ∩ V_{B}` is trivial for every small `T`.
- **Why the uncertainty principle is useless here.** Donoho–Stark gives
  `‖Π_B Π_T‖ ≤ √(|T||B|/n) = √(128·128/256) = 8 > 1` — vacuous, which is R171's finding. The
  quantum reading names the cause: **it is not a failure of mutual unbiasedness** (position and
  Fourier are unbiased for any cyclic group) **but the presence of a subgroup flag.** On `ℤ/2^k`,
  `1_H` and `1_{H^⊥}` saturate the product bound; on `ℤ/p` there are no subgroups and Tao's much
  stronger *sum* bound holds.

> ### **`ℤ/2^k`'s subgroup flag is exactly the qubit tensor factorisation.** A cyclic group of prime order has no tensor factorisation and no stabilizer formalism; a `2`-power one has both. **FRI chose a 2-power domain to get the FFT, and the FFT's tensor structure is precisely what hands the adversary a stabilizer formalism.** The design choice and the attack are the same structure, seen twice.

## 3. The available operations — and what group they generate

The adversary's *free* moves, as catalogued by the campaign and re-derived in R275 §4d ("turn it
and fold it"):

1. **turn** — `x ↦ ζx`, multiplication by a character: a **diagonal phase gate**;
2. **fold** — `x ↦ x²`, the deck map of the double cover: a **butterfly / Hadamard-type layer**.

Phase gates plus Hadamard layers on a 2-power space generate a **Clifford group**. And R273 arrived
at the same group from the lattice side, independently: `Aut(BW_{2^m})` is the **real Clifford
group** `2^{1+2m}_+ . Ω^+_{2m}(2)`, and `BW_{2^m}` is the `m`-fold tensor power of the butterfly
`B = [[√2,0],[1,1]]` over `ℤ[√2]`.

> ### Two routes — the adversary's free operations downstairs, the fold's lattice image upstairs — arrive at the **same group**. That is not a metaphor; it is the same tensor-power-of-a-butterfly structure read in char `p` and in char `0`.

## 4. The identity this round exists to record

R275 gave the kissing formula along our tower. It is a stabilizer count:

> ### `τ(BW_{2^m}) = ∏_{i=1}^{m}(2^i+2) = 2^m ∏_{k=1}^{m}(2^{k−1}+1)` **= the number of real stabilizer states on `m` qubits.**

Verified for `m = 1,…,8`, both sides computed independently:

| `m` | dim | `τ(BW_{2^m})` | real stabilizer states | check |
|---|---|---|---|---|
| 1 | 2 | 4 | `\|0⟩,\|1⟩,\|+⟩,\|−⟩` = 4 | ✓ |
| 2 | 4 | 24 | 24 | ✓ = `τ(D_4)` |
| 3 | 8 | 240 | 240 | ✓ = `τ(E_8)` |
| 4 | 16 | 4 320 | 4 320 | ✓ = `τ(Λ_16)` |
| 7 | **128** | **1 260 230 400** | **1 260 230 400** | ✓ |

(The *complex* stabilizer count `2^m∏(2^k+1)` — `6, 60, 1080, 36720, …` — is the larger sibling and
is *not* the kissing number; the match is with the **real** one, as it must be for a real lattice.)

**Consequences.**

- **The Barnes–Wall minimal vectors are the real stabilizer states.** R273's "BW is the fold" becomes
  "**the fold's lattice side is the stabilizer polytope**", and `τ(BW_128) = 1.26·10^9` is a count
  of 7-qubit stabilizer states, not an accident of a product formula.
- **The campaign's kissing catalogue is a stabilizer count.** R254's
  `N_max(P) = Σ_{r\text{ even}≥2}C(P,r)2^r` counts even-weight ternary vectors — the same species
  of object (signed supports), and its `12`/`40` sit on the `D`-ladder that begins the BW tower.
- **And the placement of `𝔭̃` sharpens.** `τ(ℤ^{128}) = τ(𝔭̃) = 256` (R182) against
  `τ(BW_{128}) = 1.26·10^9`: on this axis the prize's lattice has the kissing number of the
  *coordinate cross* while the stabilizer polytope is nine orders of magnitude richer. **The prize's
  lattice is maximally un-magical.**

## 5. The open question, restated: free versus magic

**Gottesman–Knill**: circuits built only from Clifford operations are efficiently *classically
simulable*. Read that against the campaign's record:

> every attack ever found — the C.5/C.7 ladder, the `1+n` crystals (R177-B), the product class
> (R275), the fold-covariant cluster families (R149/R150) — is **explicitly enumerable, in closed
> form, at every level.**

That is Gottesman–Knill, and it is the same sentence as the campaign's law *"everything adversarial
is torsion"*. The attacks are stabilizer objects because the adversary's operations are Clifford.

Therefore:

> ### **The prize's safety half is the statement that the adversary has no magic.** Formally: is the extremal configuration reachable by turns and folds — a stabilizer-type object — or does something outside the free polytope do better? That is *exactly* Open **174-A′** ("pure and large ⟹ pullback") and the sufficient condition **S3** (boundary-hiding or cover-pulling are the only mechanisms), now with a name from another subject and, importantly, **a quantitative literature attached**: stabilizer fidelity `F(ψ) = \max_{s∈\mathrm{Stab}}|⟨s|ψ⟩|²`, stabilizer rank, extent, robustness of magic — all of them *max-overlap-with-a-free-polytope* problems, which is precisely the shape of our max-fibre problem, and all of them carrying their own LP/SDP machinery (Bravyi–Gosset–Howard and successors).

This is the first time the campaign's terminal downstairs statement has landed in a literature that
studies *exactly* its shape rather than a relaxation of it. R274 proved that the combinatorial
category is 108.62 bits away; the magic literature is not in that category — it is a statement about
a *group of free operations* and the states that resist them, which is what we actually have.

## 6. Angles and diagonals, concretely

**Diagonals.** In the position basis `Π_B` is a Toeplitz/Dirichlet-kernel matrix and `Π_T` is
diagonal; in the Fourier basis they swap. **The adversary's free operations are exactly the
operators diagonal in one of the two bases; everything hard is off-diagonal in both.** The
campaign's `g`-invariant `P(ρ)/P(−ρ) = (y_0−ρ)/(y_0+ρ)` (R202/R226-A) and the tangent chain
`ψ(c) = (1−ζ^c)/(1+ζ^c) = −i\tan(πc/256)` (R228–R229) are then what they look like: **relative
phases between the two diagonalisations** — a tangent is the natural coordinate on a ratio of
amplitudes, and R229-A's full-rank theorem is the statement that those 63 phases are independent.

**Angles.** Grover's rotation angle is `sinθ = √(M/N)`. Evaluate at our objects
(`N = C(256,\,|T|)`):

| object | `M/N` | `sin θ` | angle |
|---|---|---|---|
| rung-1 product class | `2^{−8}` | `2^{−4} = 1/16` | `3.5833°` — **`\arcsin(1/√n)`**, the canonical one-marked-item angle |
| the crystal (the ridge) | `2^{−128.49}` | `2^{−64.25}` | `≈ 1/√{\|𝔽\|}` |
| the allowance `2^{127}` | `2^{−124.66}` | `2^{−62.33}` | — |

Two readings worth keeping. The product class is **exactly a one-in-`n` marking** — because it is
one self-inversion phase class out of `n`, so its Grover angle is `\arcsin(1/√n)` on the nose. And
the prize's margin, `3.83` bits of *count*, is **`1.915` bits of *amplitude*** — the "one loop"
halves when you look at it as a state rather than as a population, which is the correct way to
compare it with a quadratic-speedup scale.

## 7. Where the analogy breaks — stated so it is not silently misused

The transplant is **exact at the level of the operator algebra** (two bases, two projectors, the
free group, the tensor factorisation) and **inexact at the level of the metric**: Hamming distance
is not a Hilbert-space distance, and the campaign has already established that the right norm here
is `ℓ¹`, not `ℓ²` (Theorem 169-A: a same-weight collision needs an even number of odd coordinates
and first occurs at `μ(d) = ‖d‖_1/2`). So: use the quantum lens for the **group of operations and
the classification of free objects**; do **not** import Hilbert-space inequalities (Cauchy–Schwarz,
`ℓ²` uncertainty) through it — that road was measured and closed at `e^γ` in R170.

## 8. Status and directions

```
The lens              8 qubits; code = Fourier band projector; errors = position projector;
                      the list is a two-projector (Jordan / principal-angle) problem
Free operations       turn (diagonal phase) + fold (butterfly) => a CLIFFORD group, the same
                      group R273 reached from Aut(BW_{2^m}) -- two routes, one group
IDENTITY (verified)   tau(BW_{2^m}) = prod (2^i+2) = # REAL STABILIZER STATES on m qubits,
                      m = 1..8; tau(BW_128) = 1,260,230,400 = 7-qubit real stabilizer states
                      => BW minimal vectors ARE the real stabilizer states; the fold's lattice
                      side is the stabilizer polytope
Restatement           the safety half = "the adversary has no magic" = 174-A' = S3, now with the
                      magic-monotone literature (stabilizer fidelity/rank/extent) attached --
                      a max-overlap-with-a-free-polytope literature, exactly our shape
Retro-explanation     Gottesman-Knill: every attack ever found is enumerable in closed form
                      because the free operations are Clifford ("everything adversarial is torsion")
Diagnosis             the 2-power domain's subgroup flag IS the qubit tensor factorisation; Z/p has
                      neither (Tao's sum bound) -- FRI's FFT choice hands over the stabilizer
                      formalism. The design and the attack are one structure.
Angles                rung-1 product class sits at arcsin(1/sqrt n) exactly; the 3.83-bit margin
                      is 1.915 bits of amplitude
Next                  (i) price stabilizer fidelity / extent against the <= 0.65-bit design half;
                      (ii) ask whether the crystal is literally a stabilizer state of the 8-qubit
                      space (it is the level-1 dyadic sigma-algebra, R186 -- looks like one);
                      (iii) K1's second-shell reduction, now that the first shell is a stabilizer
                      count on both sides
```

## Fences

§4's identity is verified numerically for `m = 1…8` with both sides computed from their own
formulas, and checked against the four known kissing numbers `4, 24, 240, 4320`; the algebraic
identity `∏_{i=1}^m(2^i+2) = 2^m∏_{k=1}^m(2^{k−1}+1)` is immediate. The *interpretation* — that
BW's minimal vectors are literally the real stabilizer states — is the standard reading of the real
Clifford group's orbit and is **flagged for citation** (Nebe–Rains–Sloane and the real-stabilizer
literature) rather than proved here; what is proved here is the equality of counts. §3's "phase
gates plus butterflies generate a Clifford group" is stated at the level of generators, not with the
group presentation pinned. §5's restatement is a *reformulation* of 174-A′/S3, not progress on it;
no bound is claimed from the magic literature, only that its shape matches. §6's angles are exact
arithmetic. §7 is a warning, and it is the round's most load-bearing sentence for anyone who picks
this frame up later.

**The prize is not proved.** What changed is the company the open question keeps: it is no longer
only a coding-theory extremal problem and a lattice conjecture, it is also the question of whether
a stabilizer formalism handed over by an FFT can be beaten by something outside it — and the count
that has been standing at the centre of this campaign since R254, `4, 24, 240, 4320`, has turned
out to be the number of ways to be free.
