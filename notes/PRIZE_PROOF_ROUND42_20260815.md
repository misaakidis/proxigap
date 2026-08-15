# THE PRIZE, RIGOROUSLY — ROUND 42: what the crystallography machinery proves — and one thing it proves that was open
**2026-08-15.** Question posed: *what can we prove with the crystallography machinery?* Answer: ten
theorems, of which one is new this round and settles a statement the corpus carried as open.

> **New: Theorem R-C (confinement, characteristic zero).** Let `n = 2^ν` and `S ⊆ μ_n` with
> `Σ_{x∈S} x^r = 0` in `Z[ζ_n]` for `r = 1..w`. Then **`S` is a union of `μ_{d₀}`-cosets.** Hence the
> neutral sets are exactly the `2^{n/d₀} − 1` nonempty such unions, `min|S| = d₀`, and the minimisers
> are exactly the single cosets.
>
> This is the corpus's `harith_conf` — its *"smallest nontrivial rigidity statement in the family"* —
> and it is proved here in three lines by composing the ray criterion with nonnegativity. It also
> proves in characteristic zero what `CENSUS.GAS.VERDICT` measured at 12 cells: **the zero-syndrome
> bucket contains precisely the pure blocks and no sporadics.**
>
> **Verified 22/22 exhaustively in char 0, and 56/56 mod `p` including `p = 17`** — the smallest
> admissible prime, where the *signed* problem has 1488 sporadics and the unsigned one has none.

**The prize is not proved.** `HANDOFF.md` untouched per instruction.

---

## 1. Theorem R-C, and its proof

*Proof.* By the ray criterion (R-D, R31 §2), the rows with `v₂(r) = ℓ` vanish identically in
`Z[ζ_n]` iff the `ℓ`-fold satisfies `G^{(ℓ)}_j = G^{(ℓ)}_{j + m/2}`, `m = n/2^ℓ`. At `ℓ = 0`,
`G^{(0)} = 1_S`, so the condition reads `1_S(j) = 1_S(j + n/2)`: **`S` is invariant under the
antipodal map.** Because `1_S` is `0/1`, this is *set* equality, not a cancellation — that is where
nonnegativity enters and it is the whole content. The fold is then `G^{(1)} = 2·1_{S'}` with `S'` the
quotient set, and level 1 repeats the argument on `S'`. Rows `1..w` cover levels
`0..⌊log₂w⌋`, so `S` is invariant under `μ_{2^{⌊log₂w⌋+1}} = μ_{d₀}`, i.e. a union of `d₀`-cosets. ∎

The classification is complete, so the count follows: the neutral sets are the nonempty unions of the
`n/d₀` cosets, of which there are `2^{n/d₀} − 1`.

**Verified exhaustively over every subset of `Z_n`, `n = 8, 16`, `w = 1..n−1` — 22 cells:**

| `n` | `w` | `d₀` | neutral sets | `2^{n/d₀} − 1` | `min|S|` | minimisers single cosets | all coset unions |
|---|---|---|---|---|---|---|---|
| 8 | 1 | 2 | 15 | 15 | 2 | yes | yes |
| 8 | 2, 3 | 4 | 3 | 3 | 4 | yes | yes |
| 8 | 4–7 | 8 | 1 | 1 | 8 | yes | yes |
| 16 | 1 | 2 | 255 | 255 | 2 | yes | yes |
| 16 | 2, 3 | 4 | 15 | 15 | 4 | yes | yes |
| 16 | 4–7 | 8 | 3 | 3 | 8 | yes | yes |
| 16 | 8–15 | 16 | 1 | 1 | 16 | yes | yes |

Every count matches `2^{n/d₀} − 1` exactly; no exceptions in 22 cells.

## 2. Mod `p`, and the signed/unsigned asymmetry

R-C is a characteristic-zero theorem; Theorem R-F says any mod-`p` exception must live at one of
finitely many computable primes, so small primes are exactly where to look. Measured by exhaustive
meet-in-the-middle over all `2^16` subsets:

| `w` | `d₀` | `p` = 17, 97, 113, 193, 257, 353, 401, 577 |
|---|---|---|
| 1 | 2 | 2, 2, 2, 2, 2, 2, 2, 2 |
| 2, 3 | 4 | 4 everywhere |
| 4–7 | 8 | 8 everywhere |

**56/56 at `min|S| = d₀`, never below, including `p = 17`.** That prime matters: it is the smallest
admissible one and sits deep in the small-field gas regime, where the *signed* problem at the same
parameters carries **1488 sporadic pairs** (R40 §2). So:

> **The unsigned problem is rigid exactly where the signed problem is not.** For `F = 1_A − 1_B` the
> ray condition `G_j = G_{j+m/2}` permits cancellation between the two components, and sporadics
> live in that slack. For `1_S` there is nothing to cancel against. **Nonnegativity is the whole
> difference**, and it is the same hypothesis that makes a particle configuration a configuration —
> R35 §3's reading of the stealthy `χ = 1/2` constant as the doubled Singleton bound is now
> **unconditional in characteristic zero**, since its missing input was exactly R-C.

## 3. The full ledger: what is proved, measured, argued

| # | statement | round | status |
|---|---|---|---|
| R-D | ray criterion: row `v₂(r)=ℓ` vanishes iff the `ℓ`-fold is antipodally symmetric | R31 §2 | **proved** |
| R-G | rotation stabiliser of order `> w` ⟹ crystal | R31 §3 | **proved** |
| R-F | band ideal zero or finite line spectrum; `P(n,w,a) ≤ (4a)^{φ(n)/2}` | R31 §5 | **proved**, exact at 2 cells incl. gaps |
| R-S | tower of shape-restricted SVPs: `p^{d_ℓ} ∣ N_{K_ℓ}(G^{(ℓ)})` | R31 §7c | **proved**, 85/85 |
| R-E | level energies `E_ℓ = (n/2^{ℓ+1})‖g^{(ℓ)}‖²`; the ledger `Σ = 2a` | R31 §7d | **proved**, exact |
| R-A | Neumann: `x_u = σ_u(x_1)`, so `d_ℓ ∈ {0, D_ℓ}` | R31 §8b | **proved**, 1760/1760 |
| R-X | space groups: every pair is a pullback from a unique level; crystal iff `2^L > w` | R32 §2 | **proved**, 2700/2700 |
| R-P | superspace: `π: Z_N → Z_n` maps cosets to cosets | R34 §1.2 | **proved** |
| R-Y | antisymmetry selection rule: one layer line; `B = A + t₀`; bispectrum ≡ 0 | R39 §2, R40 §2.2 | **proved** |
| **R-C** | **confinement in char 0; neutral sets are exactly the `2^{n/d₀}−1` coset unions** | **this round** | **proved**, 22/22 |

Measured but not proved: `min|S| = d₀` **mod `p`** (56/56); the sporadic strata's populations; the
five nulls. Argued but not proved: R38 §3's maximum-entropy explanation of the nulls; R37's `χ → 0`
placement.

## 4. What this proves about the prize — and what it cannot

**What it proves.** R36 §2 identified the corpus's band-vanishing object with `[KKH26]`'s
`(G,r,q)`-**useful family** (LANDING Def C.3), by Newton. R-C therefore settles the `λ = 0` case of
that definition completely:

> **In characteristic zero the neutral configurations are exactly the coset unions.** So
> `[ABF26]` Appendix C's Corollaries C.6 and C.7 are not merely *examples* of useful families at
> `λ = 0` — **they are the complete characteristic-zero list.** Nothing else exists there, and
> anything else must be a mod-`p` accident confined by R-F to finitely many primes.

That is a genuine statement about the published construction, and it is the strongest thing the
crystallography machinery says about the prize.

**What it cannot prove.** Every theorem above classifies *which configurations can be band-vanishing*
— which is the **lower-bound** side of the list-decoding challenge. The prize's open half needs an
**upper** bound on `|Λ(𝒞,δ)|` for smooth domains (R41 §2, `[BCHKS25]` Thm 1.9). The machinery is
pointed the wrong way for that, and the general upper-bound core is a packing statement — agreement
sets pairwise meeting in `≤ k−1` points — which is exactly Johnson and vacuous beyond it. **No
theorem in §3 tightens it, and none of them can be made to.**

## 5. Fences

R-C's proof is given in full in §1 and rests on R-D, which is proved in R31 §2; the step that uses
nonnegativity is flagged there because it is the only place the `0/1` hypothesis is used. §1's table
is a complete enumeration of all `2^n − 1` nonempty subsets at `n = 8, 16` with divisibility tested
exactly over `Z`; it is verification of a proved statement, not evidence for an unproved one. §2 is a
measurement, not a theorem: `min|S| = d₀` mod `p` is confirmed at 8 primes and `n = 16` only, and
R-F guarantees only that exceptions are finite in number, not that there are none — at prize scale
the finite check is infeasible. The 1488 figure for the signed problem is from R40 §2 at the same
`(n,w,a,p)`. §4's identification of R-C with the `λ = 0` case of Def C.3 uses Newton's identities;
the general useful family has `λ` pinned to arbitrary common values and is the **signed** problem,
which R-C does **not** cover. **The prize is not proved.**
