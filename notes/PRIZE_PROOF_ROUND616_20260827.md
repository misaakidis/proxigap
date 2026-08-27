# PRIZE ROUND 616 — **THE TERNARY COLLISION EQUATION**: all of `𝔅_{j=3}` is the solution set of ONE equation in the chain ring — `e₁(3S) = e₁(S)·(e₂(S) + e₁(2S))` in `𝔽₂[ℤ/h]` — the seam equation mod 2, uniting the primes ×1, ×2, ×3 with no strata, no classes, no cases; uniform consequences fall out in a line each (the mass sieve `m ≡ 1, 2 (mod 4)`; orbit-constancy of `v(e₁(3^iS))` with UNIT cofactors along the whole `⟨3⟩`-orbit; the `e₂`-free crossed-cofactor descent identity) — the previous rounds' class-by-class kills are hereby recognized as instances, and the converse brick is now: SOLVE ONE EQUATION

**2026-08-27. The round the last five rounds were preparing: the user's diagnosis is correct —
the family, complement, and tower kills were remnant subcases; the general object is one
equation.** Derivation: Newton mod 2. Verification: the equation ⟺ collision with **zero
mismatches** exhaustively at `h = 8, 16` and on 200k random supports at `h = 32`
(`experiments/r616_ternary.py`).

---

## 1. THE EQUATION `[P]`

Newton's identity `p₃ = e₁³ − 3e₁e₂ + 3e₃` reduces mod 2 to `e₃ ≡ p₃ + e₁e₂ + e₁³`, and in the
group algebra the power sums are **multiplied supports**: `p_c(S) = e₁(cS)`. Hence
`e₃(S) ≡ e₁(3S) + e₁(S)e₂(S) + e₁(S)³`, and since `e₁(S)² = e₁(2S)` (Frobenius):

> ### `e₃(S) ≡ 0 (mod 2)` ⟺ **`e₁(3S) = e₁(S)·(e₂(S) + e₁(2S))`** in `𝔽₂[ℤ/h] = 𝔽₂[w]/(w^h)` — a chain ring where every element is a unit times `w^v`. One equation; the ×3 twist of the readout equals the readout times (the Frobenius carry + the ×2 twist). **This is R591's seam equation `σ₃(T) = T(t − e₂)` reduced mod 2** — the Boolean phase of the whole residue, as a single divisibility with identified cofactor.

## 2. Uniform consequences — one line each `[P]`

- **Orbit constancy and unit cofactors.** `σ₃` is a ring automorphism, so a collision's whole
  `⟨3⟩`-orbit collides; valuations telescope around the finite orbit, forcing
  `v(e₁(3^iS))` **constant** and **every cofactor `e₂(3^iS) + e₁(2·3^iS)` a unit**. (Verified:
  the family, complement, and deep-tower members all show constant orbit depth.)
- **The mass sieve.** A unit has augmentation 1: `C(m,2) + m ≡ 1 ⟺ m(m+1)/2` odd ⟺
  **`m ≡ 1, 2 (mod 4)`** — B153's sieve territory recovered in one line (measured collisions
  occupy only `m ≡ 2`; excluding `m ≡ 1` is part of the classification, not the sieve).
- **The `e₂`-free descent.** Splitting `S` and eliminating both children's `e₂`'s between the
  two crossed-cofactor equations: `ρ₀ + x·ρ₁ = e₁(S₀)² + x·e₁(S₁)²` with
  `ρ_i = e₁(3S_i)/e₁(S_i)` — the descent of the equation lives in **rung-1 readouts alone**.

## 3. What this reframes `[assessment]`

The kills of R590/R612/R614/R615 (family layers, complement class) and the tower census are
instances: each class **is** a solution family of §1's equation, and each parametric kill was a
layer evaluation on one solution family. The converse brick — previously "classify `𝔅` then
kill each class" — is now:

> ### **solve one equation over a chain ring.** The valuation half is TieMin machinery (`v(e₁)` of supports and their ×2/×3 twists); the unit half is the cofactor conditions along the `⟨3⟩`-orbit; the solution set must come out as the tower ∪ ball-embeddings, and the layer kills (already proved for the known families, and uniform in shape) finish terminal `j = 3`.

The same reduction extends to every odd record: Newton mod 2 writes `e_j(S)` in `e₁`'s of
multiplied supports (`e₁(jS), e₁((j−2)S), …`) and lower `e`'s — **all odd-rung Boolean phases
are ternary-collision-type equations in multiplied readouts** `[route]`.

## 4. Fences

§1 is proved and verified with zero mismatches at the stated scales; §2's three consequences
are proved as displayed. §3 is a reframe: the equation's **solution classification is open** —
it is the converse brick, in its final form — and the `m ≡ 1 (mod 4)` exclusion, the tower
generation law, and the deep classes' kills are all parts of it. Nothing here touches the
per-prime side or the assembly.

**The prize is not proved.**

## 5. Next

**(a)** Solve the equation: chain-ring valuation analysis of `e₁(3S) = e₁(S)·(\text{unit
cofactor})` — the constraint `v(e₁(3S)) = v(e₁(S))` on the ⟨3⟩-orbit is already a strong
support condition (the three known members share depth signatures); characterize supports with
⟨3⟩-stable TieMin, then feed the unit equation; **(b)** the `m ≡ 1 (mod 4)` exclusion as the
equation's first classification theorem; **(c)** the odd-`j` generalization (`e₁(5S)`-equations)
once (a) lands.
