# THE PRIZE — ROUND 152: why rungs exist (quantization lemma), the four prize rates (one knife edge, three confirmations), and the geometric proof directions stated in words

**2026-08-16.** Three foundational questions answered: rungs are discovered, not imposed; the
prize's other rates are resolved by the same ladder with wide margins; and the candidate
geometric proofs are laid out by classical technique, each with its single missing lemma named.

## 1. Why rungs — the quantization lemma

> **Lemma 152-A.** Hamming distance on a length-`n` code takes values in `(1/n)ℤ`. Hence for
> `δ ∈ [j/n, (j+1)/n)` the events `Δ(f,𝒞) ≤ δ` and `Δ(f,𝒞) ≤ j/n` coincide, so
> `ε_mca(𝒞,·)` and `|Λ(·)|` are **constant on each interval `[j/n, (j+1)/n)`**. The safe set
> `{δ : ε_mca(𝒞,δ) ≤ ε*}` is therefore a half-open interval `[0, δ_c)` with `δ_c ∈ (1/n)ℤ`; it
> has **no maximum**, and "the largest `δ*`" means either the supremum `δ_c` (not attained) or
> the largest lattice point `δ_c − 1/n` — identical information, one rung apart by convention.

So the rungs `t` (agreement `= k + t`, `δ = 1−ρ−t/n`) are not a modelling choice: they are the
exact image of the prize's continuous question under the discreteness of the metric. Consistency
check with the prize's own phrasing: "assuming `|𝔽|` is sufficiently large so that such a `δ*`
exists" is precisely the step-function statement `ε_mca(0) = 1/|𝔽| ≤ ε*`, i.e. `|𝔽| ≥ 2^{128}`.
(Our stated answers: safe set `= [0, 126/256)` for MCA, `[0, 127/256)` for the list challenge;
"`δ* = 125/256`" is the inclusive-rung convention.)

## 2. The prize's four rates (computed at `k = 128`, `ε*|𝔽| = 2^{127}`)

Attack at divisor-level `d | n`, rung `t = d+1`, family `C(n/d, (ρn+d)/d)`:

| `ρ` | `n` | binding: last attack → first safe | margin at the safe rung |
|---|---|---|---|
| **1/2** | 256 | `d = 1 → 2` | **2.85 bits** — the knife edge |
| 1/4 | 512 | `d = 2 → 4` | 25.2 bits |
| 1/8 | 1024 | `d = 4 → 8` | 57.9 bits |
| 1/16 | 2048 | `d = 4 → 8` | 40.1 bits |

Readings: (i) the ladder is **rate-covariant** — every rate's answer has the same form
`δ* = 1 − ρ − (d*+1)/n`-lattice, with the binding divisor `d*` growing as the rate falls; (ii)
**only `ρ = 1/2` is tight** — the other three rates have 25–58 bits of room, so even lossy
versions of the class machinery settle them, and their binding structures are deeper-level
crystals whose residual lattices carry the squared certificates (`norm p^{d−1}`, the R140
certificate-kill mechanism): **the prize's four rates are one knife edge plus three
confirmations**; (iii) `δ*` depends on `n` as well as `ρ` — the corpus's `(1/2, 256)` is the
boundary instance `n ≈ 2log₂(ε*|𝔽|)` where the crystal misses by exactly the one-loop factor
(R111's availability law); at larger `n` the binding divisor grows and the margins open.
[The deep-rate rows use the level-`d` class framing; their safety sides inherit the same two
residues with wider margins — derived, spot-checked here, not fully re-proved per rate.]

## 3. Geometric proof directions, in words, by classical technique

Each: the picture; what is already proved; the **one missing lemma**.

**(1) Infinite descent on the 2-adic tower** *(Fermat's technique; the favourite).* The fold is
a degree-2 cover of stages; suppose a violating word exists at the top; push it down the tower;
below the Johnson radius the base theorem ([BCIKS20]) says violators do not exist; contradiction.
*Proved:* the descent map is exact (R139, verified 715/715); the fold-covariant part of any
violator is classified (tries, R149–150) and counted below budget (`2^{126.9}`); one challenge
kills a non-covariant half-pair except on the arc (Law 1, exact). *Missing lemma (**the descent
inequality**):* a non-covariant violator retains a constant fraction of its excess under most
challenges — one statement, one level, iterated to the base.

**(2) Contradiction + extremal principle, through positive-dimensionality and torsion
rigidity.** Suppose some form `F ∈ ℙ^{127}` lies on more than `2^{127}` torsion-node secant
flats; take the extremal such `F`. Too many discrete solutions on an incidence variety of
bounded degree force — in characteristic 0 — a **positive-dimensional family** of solutions;
Laurent's theorem says positive-dimensional torsion families are **torus-coset families**, i.e.
the crystal and its relatives; those are counted below budget; contradiction. In words: *many
points ⟹ a curve ⟹ a torus coset ⟹ the crystal.* *Proved:* the qualitative char-0 statement
(R145); the coset count (R139/R149). *Missing:* (a) an **effective coset count polynomial in the
degree** (ESS-type bounds are wildly super-polynomial); (b) the char-`p` transfer at the given
prime — the 143-A divisor mechanism, whose uniformity in the word is the open part.

**(3) Symmetrization** *(the isoperimetric shape; Palais's symmetric criticality).* Prove that
an extremal word may be chosen **fold-even**; then the extremal problem descends the cover, and
induction terminates at Johnson. The "ball" of this isoperimetric argument is the crystal.
*Proved:* every measured extremal object is already symmetric (delta profiles, C.5 covariance,
the crystal itself). *Missing lemma (**the symmetrization lemma**):* a compression/rearrangement
on words that never decreases the list and moves any word toward fold-evenness.

**(4) Deformation over moduli** *(the continuity method).* In the space of 256-point
configurations on `ℙ¹`, generic configurations have constant, tiny lists (the BGM-genericity
theorems); the list size is upper-semicontinuous; the smooth domain sits on the jump locus.
Bound the **jump multiplicity** at the torsion configuration by intersection theory — one Bézout
number on the incidence variety. *Missing:* that single intersection-multiplicity bound; it
would convert "how special is `μ_n`" into one computable degree.

**(5) Double counting** *(the technique that already won the attack half).* Theorem A **is** a
double count (sets against lattice cosets). The safety half needs the transposed count — and
R136's alternating tail functional makes the multiplicity bookkeeping exact. *Missing:* the
right second index; the natural candidate is the fold level (count violator–level pairs: each
violator survives only as many levels as its covariant structure allows, by R150's monotone trie
width).

**(6) The extremal shell, upstairs** *(for residue 1, geometrically).* Suppose
`ρ_σ(𝔭) > 6.2147`; take the minimal violating shell; its vectors form near-tight orbit frames
(measured, R146); a shell packed beyond the budget violates the **profile-variance rigidity**
(quantified forbidden flatness — Parseval caps the variance that frames force). *Missing:* the
quantitative frame-packing inequality on the circle (R137 §3's LP made rigorous) — a
two-line-shaped inequality nobody has written.

All six are elementary in mechanism (descent, contradiction, rearrangement, multiplicity,
counting, extremality); none is numerical; each is blocked by exactly one named lemma. The two
residues thread through all of them: (a) and (b) of direction (2) are literally residues 2 and
1 in geometric clothing.

## 4. Fences

§1 is a complete proof (two lines). §2's table is exact binomial arithmetic; the deep-rate
safety claims inherit the class-framing caveats and are not re-proved per rate; `n` per rate was
fixed at `k = 128` — other `n` in the regime shift `d*` as noted. §3 is a map of directions:
"proved" items cite their rounds; "missing" items are honestly single lemmas but not small ones.
**No bound moved. The prize is not proved.**
