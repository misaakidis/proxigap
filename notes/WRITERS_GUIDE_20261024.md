# Writer's guide: the intuitions behind the spectral-tower / safety thread (2026-10-24)

For the agent who writes the papers. This note holds no new claims; every statement below is banked with its tag in `notes/CONDITIONAL_THEOREM_20261022.md`
(§§1–9.23), `notes/SPECTRAL_TOWER_20261021.md`, `notes/STARK_SAFETY_20261024.md` (§§0–9), round note §218, and the harnesses `experiments/o026wl`–`o026xg`.
Quote numbers from the harness docstrings, never from memory. Status tags: `[P]` proved, `[T]` computed, `[M]` measured, `[C]` conjecture, `[D]` derived,
`[X]` retracted; a later statement wins. Never put a model identifier in a paper, note or commit.

## 1. The one picture to hold

A bad set is two things at once. Its **odd part** is a ternary vector `t ∈ {0, ±1}^d` on the diameters of the domain (small in the additive, archimedean
structure: a box). The window conditions say the cyclotomic integer `T = Σ t_e ζ^e` lies in the product of `m` prescribed prime ideals above `p`
(divisible in the multiplicative, `p`-adic structure: an ideal). Conjecture B says the box and the ideal meet only at zero once the prime is large. The two
structures touch only through the ring `Z[ζ]`, and every technique uses one of them exactly and the other through a single invariant — the norm (heights),
the ideal class (class group), the one-coset Fourier coefficient (analysis). That sentence is the whole story of why things stop (§9.21). Say it early in
every paper.

**Master parameter.** `β = g·b`, the constraint bits per spin: gap `g = 1 − ρ − δ` times field bits `b`. Also `κ = β/log₂ 3`. At the prize `β = 3.98`,
`κ = 2.51`, the same at every level. Three thresholds, all in `β` (§7 of the safety note): hard phase `β > log₂ 3`; heights prove level `d` iff
`d < 2^{2β}`; proved-or-128-bit-protected iff `β ≥ 4.5`; full proof iff `β ≥ ½ log₂(N/2)`. In the prize's own variable: `δ ≤ 1 − ρ − log₂(N/2)/(2b)` proved,
`δ ≤ 1 − ρ − 4.5/b` protected, `δ* = 1 − ρ − c*(ρ)/(2(b−λ))` conjectured (safety note §9).

## 2. The mechanisms, each in one paragraph

**The fold is a change of basis, and the odd sector is where the information is.** Squaring maps the domain onto the domain of half the size. A set's
even part (multiplicities after folding) is the same problem one level down; its odd part is new at each level. The window conditions split cleanly
because odd power sums see only the odd part. When no odd part can satisfy its window (`P_v = ∅`), every bad set is a union of diameters and descends; the
recursion is exact, and what survives to the bottom is the fold-closed sets, the characteristic-zero count (Theorem 1, §9.7). Picture: a binary tree of
levels; the crystal (closed sets) lives on the trunk; B says the glass (accidents) is empty at every branch.

**Heights are the Liouville principle.** A ternary element is small at every embedding, so its norm has at most `(d/2) log₂ d` bits of room, while
membership in the window ideal demands `m·b = β d` bits of divisibility. When the demand exceeds the room there is nothing to divide: `β > ½ log₂ d`
(§9.2, §9.13). At equality only the full section (all `±1`) survives, and it carries a forced factor `2^{d−1}` in its norm because it is `2/(1−ζ)` modulo 2:
the 2-adic bit. The knife edge is literally the crossing of the AM–GM gap `√(d/2πe)` with the ternary gap `3.82` below the Gaussian heuristic (§9.10).
Why the window widens with the level: the room grows like `log d`, the demand is fixed per spin.

**Above the knife edge, failures stop being extremal.** At `d = 256` a failure must be flat to within 2.5 % (AM/GM ratio ≤ 1.025) and flat objects carry
structure; at `d ≥ 445` a typical `±1` polynomial (AM/GM ratio `e^γ = 1.78`) already meets the norm requirement. So above conductor 512 a counterexample
would be an ordinary-looking object in the wrong ideal, and membership in an ideal has no archimedean shadow (§9.10). Flatness is not a lever: the Sanov
count (Gamma(y, y) tilt) shows flat ternary vectors are abundant from conductor 1024 on. The lane's flatness search finding them means nothing.

**The class group is one Frobenius datum.** Principality of the window ideal lifts to every subfield `Q(ζ_{2^s})`, where the small odd primes dividing
`h⁻` (17 at 64, 21121 at 128, `c₃ = 29102880226241` at 256; exact `h⁻` through 1024 in `o026wq`) give one-dimensional components on which the window acts by
the character sum `c_ℓ(W) = Σ_{k∈W} ψ_ℓ^{−1}(k)`; for the prize window these are `9, 18729, …`, all nonzero (§9.11). So the knife edge at BLS12-381 is closed
iff the prime of `Q(ζ_64)` above `r` is non-principal — one degree-32 computation (item 15), which by Chebotarev fails for one prime in 17. Above the knife
edge the cofactor of a failure has norm up to `2^{264}` and its class ranges over the whole group: the shadow is a `2^{−208}` necessary condition at 1024,
uncomputable (§9.12). Conventions that bit us: `𝔭_k = σ_k^{−1}(𝔭)`, `θ_W = Σ σ_k^{−1}`, the action character `ψ` is the one with `B_{1,ψ^{−1}} ≡ 0 mod ℓ`;
check against Herbrand–Ribet before trusting any sign.

**The count law is a local limit theorem, and the hard phase is not about one coset.** `#bad + 1 = 3^d p^{−m} Σ_θ Π_e g(⟨θ, w_e⟩/p)` with the step
characteristic function `g = (1 + 2cos)/3`. The periodic part of the walk is the frequency shell (fold-closed sets); the odd sector is aperiodic; quantitative
aperiodicity is the uniform one-coset gap `η < 1 − τ` of round note §218, which Bourgain supplies for boundedly many conditions. That proves exactly the
easy phase, where the walk has mixed on `(Z/p)^m` (§9.17, §9.19). In the hard phase the walk occupies `3^d < p^m` positions, the uniform limit is false by
counting, and the direction functions have root-mean-square `3^{d/2}` exactly (second moment = pairs of equal energy, exact under B′), so no pointwise
bound can give `#bad < 1`. The hard-phase statement is Theorem C: `S = Σ_{θ≠0}(φ − 1) = 1 − 3^d` — square-root cancellation across `p^m` directions.
Intuition for "half the margin": Cauchy–Schwarz on the second moment loses exactly a square root because moments measure the whole spectrum of the walk
and B is about one level, the zero level.

**Number partitioning is the same problem.** The odd sector at a level is the modular ternary number-partitioning problem with weights `a^{ke}`; its
random-weight version is a theorem (Borgs–Chayes–Pittel: phase transition at `κ = 1`, random-energy statistics); B says the single cyclotomic instance is
typical — quenched equals annealed (§9.15). Measured at `N = 16, 32` over hundreds of primes: level density `1.015 ± 0.027` of REM, orbit-level Poisson
counts, and an exact doublet symmetry `E ↦ 2 − E` from the unit weight `a^0 = 1` that halves the independent levels. Crystal versus glass: unreduced
geometric weights `2^e` (Fermat primes) have distinct signed-binary sums, so `ν ≡ 0` and B is exact there (§9.14); reduction mod a generic prime makes a
glass with REM statistics. Lindeberg fails for the crystal, holds for the glass.

**Why every technique stops at the same place.** The unproved window is `log₂ 3 < β < ½ log₂ d`, of width `½ log₂(d/9)`, empty iff `d ≤ 2^{2β} = p^{1/32}`
(§9.21). Sum-product wall: `μ_N` has size `p^{1/8}`, below Weil's completeness threshold `√p`; the only tool there gives power savings for few-term
relations, B needs exponential savings for 251-term relations. Level-resolution wall: moments, norms, classes, densities average over levels. Instance
wall: averages prove the random model for families; the exceptional set has measure zero, so "almost all" is trivial. Genericity of a named object is
certified by size, by algebraic completeness, or by exhaustion — nothing else. This is the paragraph a referee will want in the introduction.

**Safety as computation.** Certifying a level is exact-SVP-sized (`2^{150}` at `d = 512`); exploiting a failure is a planted-uSVP problem (`2^{65}` at
`d = 512`): breaking is cheaper than certifying by 85 bits. At BLS12-381 every level is proved, knife-edge, or lattice-protected except conductor 1024
(§9.23). Protection is bought with `β`, not `b`: designs at the attack frontier have `β* → c*/2 = 1.98` and are never protected; a 320-bit field at gap 1/64,
or gap 1/32 at 255 bits, makes every level proved or protected (safety note §7). In `δ`: proved to 0.439, protected to 0.482, conjectured 0.484, false
above 0.492, at rate ½ (safety note §9).

## 3. Phrases that worked (use them)

- "Two structures, one invariant each."  ·  "Constraint bits per spin."  ·  "The knife edge is the crossing of two gaps."
- "Above the knife edge a failure is an ordinary object in the wrong ideal; membership in an ideal has no archimedean shadow."
- "Moments see the spectrum, not the level."  ·  "The walk has not mixed."  ·  "Crystal versus glass."
- "The random model is Cramér's model for the ternary cube; the fold-closed sets are Maier's correlations, removed exactly."
- "Protection is bought with β, not with b."  ·  "Breaking is cheaper than certifying."
- "Genericity of a named object: size, completeness, or exhaustion."

## 4. Pitfalls already paid for (do not repeat them in a paper)

1. "Generic direction `|Z_j| ≈ √C`" was wrong; direction functions are subexponential in the easy phase, `3^{d/2}` RMS in the hard phase (§5.97 `[X]`, §9.17).
2. Dropping the `u ≠ 0` terms of the MacWilliams dual sum is not an inequality; the absolute-value "ceiling" `p^m 1.436^d` is a random-model value, not a bound (§9.10 `[X]`).
3. Conductor versus dimension: the knife edge is `d_dim = N_v/2 = 2^{2β}`; §9.2 writes `d` for the conductor. State which.
4. The lightest accident has weight `2^{2β}`, which is 251 only at BLS12-381; the 288- and 320-bit costs are `2^{133}` and `2^{273}`, not `2^{119}`, `2^{229}` (safety note §7 `[X]`).
5. Norms of `±1` polynomials: the variance per frequency is `π²/6 − 1`, not `π²/6`; Parseval forces the Dirichlet model (§9.9).
6. The unit weight `a^0 = 1` makes exact doublets; naive REM normalisation is off by a factor 2; `p = N + 1` (whole group) gives direction functions `±1` exactly — never use it as a test case.
7. At the toy knife edge heights remove part of the difference alphabet; the i.i.d. second moment overshoots (§9.17).
8. The prime-average "fence" of §9.6 was wrong; the fibrewise fence `log₂ ℓ ≤ (r−1)2^{r−2}` of §9.8 is right.
9. `h⁺ = 1` for `Q(ζ_{2^s})` is known to 256 (Miller), GRH at 512; say so when a component argument needs the full class group.
10. "Beyond Johnson" (proved `δ ≤ 1 − ρ − log₂(N/2)/(2b)`) composes the tube reduction (corpus `M.mca_bounded_by_gapped_set_count`) with Theorems 1–2; re-read the reduction's exact error term before the claim leaves the repo. **Checked 2026-10-24: the tube reduction is derived for the model line only; for general lines "beyond Johnson" is conditional on (G0′) (Ethereum note §7). Never write "proved beyond Johnson" for the protocol.**
11. Two agents write in the same notes: re-grep headings and harness letters before inserting; my sections are §9.9–9.15, 9.17, 9.19, 9.21, 9.23 and the safety note; the peer's are §9.16, 9.18, 9.20, 9.22 and the fold/unfold note.
12. Related work past Johnson (2026), to cite in P1 and the STARK note: Dao–Kominers–Thaler (ePrint 2026/2056, first-derivative threshold, large characteristic), Jeronimo (ECCC TR26-169, `n^{C(γ)}` per line, prime `q ≥ n`), Jo (ePrint 2026/1432), and Dao–Kominers–Thaler–Zheng (ePrint 2026/2424, failure over binary fields). Our addition is the exact set counts (heights) and the `n`-exponent-one form (G0′)/(G0″); see Ethereum note §12.9. Earlier text saying no per-line bound past Johnson exists is `[X]`.

## 5. Four papers, and what goes in each

**P1 — Exact recursion and heights: proximity gaps beyond the Johnson bound for large fields.** Theorem 1 (exact shell recursion), Theorem 2 (heights +
2-adic bit, every window shape), the `δ`-form `δ ≤ 1 − ρ − log₂(N/2)/(2b)`, the 992-bit corollary, the knife-edge table (`o026wn`, `o026wo`, `o026wr`, `o026xg`).
Figures: the level tree; the two-gap crossing at `d = p^{1/32}`; `δ` against `N` at 255 bits. Audience: coding theory / proof systems.

**P2 — The knife edge: class-group lifts, components, and the tree of primes.** Theorem 3, the exact `h⁻` through 1024 and the new primes at 512, the
character sums `c_ℓ(W)`, the coverage of windows by components, the Chebotarev densities, Fermat primes as the characteristic-zero primes, the shadow
above the edge (`o026wp`, `o026wq`, `o026ws`). Depends on item 15. Audience: algebraic number theory.

**P3 — Conjecture B as a random energy model: the phase diagram and why every technique stops.** The direction-space laws, Theorem C, the REM
identification with its measurements, the Sanov count of flat vectors, the LLT/aperiodicity dictionary, the unproved window `(log₂ 3, ½ log₂ d)`, the
three walls (`o026wl`, `o026wt`, `o026wv`, `o026wx`, `o026wz`). Depends on item 16 for `N = 64, 128`. Audience: additive combinatorics / probability /
statistical physics.

**P4 — Per-configuration computational safety of proximity gaps.** Exploit versus certify, the per-level cost table, the single unprotected level, the
`β` rules and the `δ` table, the challenge instance, the frontier remark (`o026xb`, `o026xd`, `o026xg`; the published page). Audience: ZK practitioners.
Keep the evidence list of safety note §5 verbatim; it is the honest core.

## 6. What the pending items decide

- **Item 15** (PARI, `bnfisprincipal` in `Q(ζ_64)` at the prime above `r`): nonzero class → level 512 closed at BLS12-381, P1/P2 headline; zero class
  (probability 1/17) → repeat on the 21121 component in `Q(ζ_128)` (degree 64), then `c₃` in `Q(ζ_256)` (degree 128, likely infeasible).
- **Item 16** (REM at `N = 64, 128`, meet-in-the-middle): REM holds → P3's measured section extends; a deviation → a structural discovery, re-open §9.15.
- **The challenge instance** (`𝔞_{{1,…,15}} ⊂ Z[ζ_{1024}]` at `r`, weight ≥ 251): a solution breaks the prize-ratio gap at level 1024; none is expected.
- **The fold/unfold lane** (`(K1)_FI`, peer): an independent route; if its closing lemma lands, the recursion gains a second proof of its base.

## 7. The sentence for the abstract

For a Reed–Solomon code on a 2-power domain over a prime field, the prize-ratio proximity gap reduces exactly to the emptiness of one ternary-vector problem
in an ideal lattice per level of the domain; heights empty every level with fewer than `p^{2g}` diameters, which proves the gap beyond the Johnson bound for
`δ ≤ 1 − ρ − log₂(N/2)/(2b)`; the first open level is a planted-lattice problem whose cost of exploitation exceeds `2^{128}` at every level but one for the
BLS12-381 parameters; and the remaining level is the deterministic-instance form of a random-energy-model theorem that is proved for random weights.
The prize is not proved.
