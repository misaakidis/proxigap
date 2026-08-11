# THE BITMASK INSTRUMENT: eight lenses, three that pay. **The one that pays most is an algorithm.
# Theorem 35 says `v_λ(σ_1(S)) = min{m : N_m(S) odd}`, and `N_m` is a superset-sum zeta transform over
# the Boolean lattice — computable in `O(u log u)` BIT operations with no ring arithmetic at all. That
# moves the program's instrument ceiling from `u = 32` to the FLAGSHIP RUNG: `v_λ` at `u = 2^20`
# computes in 18 ms, and `u = 2^24` in 0.16 s, verified identical to the ring at `u = 8 … 128`.**
# Second: **`v_λ(x) = v₂(Norm(x))` exactly** — so the sparsity floor's archimedean bound
# `|Norm| ≤ m^{u/4}` (Parseval + AM-GM) and the λ-adic filtration depth are **one inequality with two
# readings**, joined by the product formula: `v_λ(σ_1) ≤ (u/4)·log₂ m`. The archimedean and
# non-archimedean halves of this program were never two programs. Third, the units lens names the
# single mechanism behind Theorems 19, 25, 34, 36 and the face-residue stage: **the residue field is
# `𝔽₂`, so every unit is `≡ 1 (mod λ)`, so two terms sharing a λ-layer ALWAYS cancel.** In odd residue
# characteristic every one of those theorems fails. Also: **Circle STARKs are covered verbatim** — the
# circle group is the norm-1 torus of `𝔽_{p²}`, cyclic of order `p+1`, so its 2-power subgroup is our
# `μ_{2^κ}` with `𝔽 = 𝔽_{p²}` and the prize ceiling reads `p < 2^128`. Curves proper, vectors, and
# functors are **placements, not leverage**, and are marked as such.
#
# **BIT-GAIN 0.0000.** No bound moves. One instrument ceiling moves by 15 rungs.

*Round output on the requested lenses. **[P]** proved, **[M]** measured this round. §8 lists what is
not claimed and which lenses returned nothing.*

---

## 1. Bitwise operations and ultrametric bitmasks — **the instrument** **[P] [M]**

`N_m(S) = #{q ∈ S : m ⊆ q} = #{q ∈ S : m \& q = m}` is the **superset-sum zeta transform** of the
indicator of `S` over the Boolean lattice `2^{[κ]}`, taken mod 2. It is computed by the standard
`κ`-pass in-place DP:

```
f[q] = [q ∈ S]
for j in 0..κ-1:  for m with bit j clear:  f[m] ^= f[m | (1<<j)]
v_λ(σ_1(S)) = min{ m < u/2 : f[m] = 1 }        (None ⟺ σ_1 = 0 ⟺ S antipodally closed)
```

`O(u log u)` **bit** operations, no integers, no polynomial arithmetic, no cyclotomic ring.

**Verified [M]** against exact ring arithmetic at `u = 8, 16, 32, 64, 128` — 1 320 subsets per rung
including antipodal lifts to exercise the `σ_1 = 0` branch: **identical in every case.**

**The ceiling moves [M].** The handoff's instrument section records a hard ceiling near `u = 32`, and
last round `u = 32, a = 14` exhausted memory. With the bitmask form:

| rung | random 126-subset | antipodal lift | time |
|---|---|---|---|
| `u = 2^16` | `v_λ = 1` | `None` (`σ_1 = 0`) ✓ | 2 ms |
| **`u = 2^20`** (flagship `n`) | `v_λ = 1` | `None` ✓ | **18 ms** |
| `u = 2^24` | `v_λ = 2` | `None` ✓ | 0.16 s |

Ring arithmetic at `u = 2^20` would need a length-`2^19` integer vector per subset. **This is the
first time any object in this program has been evaluated at the flagship rung.** The scope is
honest and narrow — it computes `σ_1`-type valuations only, because Theorem 35 is a `σ_1` theorem
(higher `σ_j` wrap, per the retraction two rounds ago) — but within that scope the ceiling is gone.

**Why bitmasks are the native language.** The submask order *is* the 2-adic/ultrametric order on
`ℤ/2^κ`: `v₂(i) = ` trailing-zero count `= log₂(i \& -i)`, Theorem 24 says λ-depth `2^j` ↔ shell `j`,
and Theorem 34's inversion is Möbius inversion on the Boolean lattice. Every structure this program
found is a statement about bits.

## 2. Archimedean / Euclidean — **one inequality, two readings** **[P] [M]**

Since `Norm(λ) = Φ_u(1) = 2` and the residue degree is 1:

> **`v_λ(x) = v₂(Norm(x))`.**

Verified on 707 subsets at `u = 16` **[M]**: exact in every case. This is the product formula in
miniature — the non-archimedean depth of `x` is read off the 2-part of a purely archimedean quantity,
`Norm(x) = ∏_σ σ(x)`.

**The consequence unifies two banked results.** `ORCH_the_sparsity_floor.md` proves, by Parseval plus
AM-GM over the `u/2` conjugates, that `|Norm(V(ζ))| ≤ m^{u/4}` where `m` is the antipodal defect
weight. Combining:

> **`v_λ(σ_1) ≤ (u/4)·log₂ m`.**

At `u = 256`: `m = 2` gives 64, `m = 4` gives 128, against Corollary 35.1's unconditional 127. So the
sparsity floor — which the program had filed as an *accident-channel* result about which primes can
host accidents — is **the same inequality** as the filtration-depth bound, read at a different place.
`(u/4)·log₂ m < log₂ p` says "no accidents"; the identical statement says "the filtration is shallow".
The archimedean and λ-adic halves of this program are one object seen from two places.

## 3. Units — **the single mechanism** **[P]**

`ℤ[ζ_u]/(λ) = 𝔽₂`. Therefore **every unit is `≡ 1 (mod λ)`**, and consequently: *if two terms have the
same λ-valuation, their leading layers are equal, hence cancel.* That one sentence is the engine of:

| theorem | where the mechanism appears |
|---|---|
| Thm 19 (parity law) | `φ(σ_j) = C(a,j)`; the map to `𝔽₂` is the residue map |
| Thm 25 (Galois cell) | `x` a root of unity ⟹ `φ(x) = 1 ≠ 0 = a mod 2` |
| Thm 34/35 (submask) | the layer coefficients live in `𝔽₂`, so "odd" is the whole datum |
| **Thm 36 (separation)** | `p_3` and `3σ_1σ_2` share layer `λ^s` ⟹ sum is `2λ^s` ⟹ cancels |
| Newton-polygon face stage | every root of unity is `≡ 1`, so the face equation is a *sum* of residues |

**In odd residue characteristic every one of these fails** — units would have `q−1` possible residues
and coincidence of valuations would not force cancellation. This is the deepest reason the prize is
posed on 2-power domains, sharper than the "Vandermonde is a unit away from 2" observation of
`ORCH_the_proof_from_the_book.md`: not merely that the arithmetic is integral away from 2, but that
**at 2 the residue field is as small as a field can be, and that smallness is what makes coincidences
into identities.**

## 4. Shannon entropy — the strata, measured **[M]**

At the prize rung `u = 256` (`a = 126`, `b = 127`):

| stratum | `log₂` size |
|---|---|
| all supports, `C(256,126)` | **251.63** |
| pin family, `C(256,127)/256` | **243.66** |
| antipodal lifts, `C(128,63)` | **124.15** |

Two readings. First, the checksum is a **perfect hash**: the pin condition `Σ_{i∈B} i ≡ c (mod u)`
costs exactly `log₂ u = 8` bits of entropy and not a fraction more — that is the tower theorem's exact
equidistribution restated as an information identity. Second, **boundary dominance is an entropy gap
of 119.51 bits**: the pin is the high-entropy stratum, the lifts the low one, and maximality is the
claim that no other single algebraic condition sits above the pin. (These reproduce the banked ledger
rows `2^{243.66}` and `2^{124.15}` exactly — a consistency check on both.)

## 5. Curves — Circle STARKs are covered, elliptic curves are not the domain **[P]**

The circle group `C(𝔽_p) = {(x,y) : x²+y² = 1}` is the **norm-1 torus of `𝔽_{p²}`**, cyclic of order
`p+1`. Circle STARKs exist precisely because `p+1` can be 2-power smooth when `p−1` is not
(`p ≡ 3 mod 4`). But a 2-power subgroup of a cyclic group of order `p+1` inside `𝔽_{p²}^*` is exactly
`μ_{2^κ} ⊂ 𝔽_{p²}^*` — **our object, verbatim, with `𝔽 = 𝔽_{p²}`.** Concretely, the prize constraint
`|𝔽| < 2^{256}` reads `p < 2^{128}` in the circle setting, and every theorem in this program applies
without modification.

Elliptic curves proper: the prize specifies a *multiplicative* coset, so curve groups are not
admissible domains. The 2-isogeny reading of the fold (`x ↦ x²` is multiplication-by-2 on `𝔾_m`, and
the tower is `𝔾_m`'s 2-adic Tate module) is **correct and decorative** — it renames the fold without
supplying a tool. Recorded as a placement, not a route.

## 6. Cryptography — what the construction side actually says **[P-shape]**

The honest security-relevant statement: this program **constructs** `2^{243.66}` codewords at the
shell radius, explicitly and verifiably, and that family is `2^{115.66}` bits over the prize's
`2^{128}` budget. That is a parameter-selection fact — it says how aggressively FRI/STARK proximity
parameters may be set before the condensate appears, and it pins the boundary at
`δ* = 1/2 − 1/log₂|𝔽| − 1/n`. **It breaks nothing**: the construction lives at a radius the standard
parameterisations do not use. I am recording it as a constraint on parameter choice, not an attack,
and not as an improvement to any published soundness bound.

## 7. Vectors and functors — placements, no leverage

**Vectors.** The ternary vectors `{0,±1}^{u/2}` (antipodal-defect vectors) and the index-`p` lattice
`L_p` are already the banked language of the accident channel and of Theorem 21. This lens returns
what is already there; nothing new.

**Functors.** Two genuine structural facts, both already in use under other names: (i) `S ↦ ∏_{α∈S}(1+αt)`
is a **monoid homomorphism** from finite subsets under disjoint union to polynomials under
multiplication — which is exactly why Theorem 28's descent factorises as `E = Π·C_e`, `O = Π·C_o`;
(ii) the submask transform is the **zeta element of the incidence algebra** of the Boolean lattice,
and Theorem 34's proof is Möbius inversion. Beyond naming these, the categorical lens supplied no
step I could not take without it. Recorded honestly as vocabulary.

## 8. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, and every ledger row are unchanged.

**Proved [P]:** the bitmask algorithm's correctness (Theorem 35 + Boolean-lattice zeta transform);
`v_λ(x) = v₂(Norm(x))` and the combined bound `v_λ(σ_1) ≤ (u/4)log₂ m`; the units mechanism of §3;
the Circle-STARK identification of §5; the monoid-homomorphism and Möbius facts of §7.

**Measured [M]:** bitmask ≡ ring at `u = 8…128` (1 320 subsets/rung, lifts included); timings and
values at `u = 2^16, 2^20, 2^24`; `v_λ = v₂∘Norm` on 707 subsets; the three entropy figures.

**Not claimed:**
- that the bitmask instrument extends beyond `σ_1` — it does **not**, because Theorem 35 fails for
  `j ≥ 2` (subset sums wrap past `u`); the minors `W_{i,k}` still need ring arithmetic, so the
  maximality sweeps are **not** accelerated by this;
- that `v_λ ≤ (u/4)log₂ m` improves on Corollary 35.1 in general — it does so only for small defect
  weight (`m ≤ 3` at `u = 256`);
- any cryptographic break, or any improvement to a published FRI/STARK soundness bound;
- that curves, vectors, or functors opened a route — §§5–7 say plainly that they did not;
- anything about the still-open `i−k=2` cells `2 ≤ k ≤ a−5`, `ω_m`, the MCA line count, or the
  non-aligned sector.

**Method note.** Of eight lenses, three paid, two were placements, three were vocabulary. The one
that paid most was the most elementary — a `κ`-pass XOR loop over a bit array — and it paid because a
theorem from two rounds ago (`v_λ = min{m : N_m odd}`) had already replaced ring arithmetic by
combinatorics without anyone noticing that this made the computation cheap. The lens did not find new
mathematics; it found that existing mathematics had a fast implementation.
