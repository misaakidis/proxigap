## 2026-10-21 (session wozniak, CA25) — transfers: Odlyzko's lemma and Pólya counting make every symmetric bad set free; KKH is the coset family

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA25 (harness `experiments/cA19_transfer.py`, about 10 s; N = 32 log in
`notes/o026_scripts/cA_sym_20261021/`). **Proved:**
- *Orbit lemma.* Every affine map of `Z/2^K` other than the identity and the two flips `x ↦ (1+N/2)x (+N/2)` has at most `N/2 + 1` orbits.
- *Pólya bound.* So the subsets with a non-flip affine symmetry number at most `N²·2^{N/2}`, the margin-2 bound of Conjecture A. Every symmetric family
  (antipodal, coset, dihedral, Galois-descended at depth ≥ 2) is free at once. The flips are the CA24 descent to a pencil one level down.
- *Reduction.* At margin 2, Conjecture A is a statement about free `Aff`-orbits of bad sets.
- *Odlyzko.* Odlyzko's lemma, in its Bézout form, is Conjecture A for `e_1`.
**Measured:**
- `N = 16`: every rigid core at margins 2–4 is symmetric.
- `N = 32`, margin 2: 82 % of rigid cores have a non-flip symmetry, 6 % are flip-only, 12.5 % are asymmetric. On untruncated lines the asymmetric ones have
  exactly `a + 2` singles (cheap). Asymmetric cores with 6–10 singles occur only on the middle window `e_7`: 99 free orbits, mostly asymmetric at level 16 too.
**KKH (ePrint 2026/782):**
- Their bad points are the rigid cores of the coset family (a Pólya count of a translation).
- Their Lemma 1 is the basis fact carried to `F_p` by norms.
- Conjecture A for monomial lines says KKH's construction is extremal up to `N^c`.
**Dead ends recorded:** Szemerédi–Trotter on the `s = a + 2` stratum (already cheap); prime-power Chebotarev (nothing exists).
**Open:** free orbits of rigid cores with many singles, and the cylinder weights at high margins. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA24) — the Siegel-zero literature as a dictionary; a Stark analogue for exceptional cores

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA24 (harness `experiments/cA18_stark.py`, about 10 s). From the Wikipedia article on Siegel zeros:
- Landau's "at most one exceptional zero" (biquadratic twisting) ↔ at most one exceptional completion (secant + parity);
- Deuring–Heilbronn repulsion ↔ the distance theorem;
- Stark (exceptional zeros come from quadratic subfields) ↔ (b);
- class number / Brauer–Siegel ↔ the square-root law;
- Heath-Brown's dichotomy ↔ CA23(c);
- the sieve parity problem ↔ the mod-2 fold layer's blindness to signs.
**Proved (b):** a bad set with fewer than `2a` singles has its minority parity class free. A rigid core with fewer than `2a` singles is fixed by
`ζ ↦ ζ^{1+N/2}`, so it is defined over `Q(ζ_{N/2})` up to rotation. Checked on all 816 such sets at `N = 16` and all 841 rigid sets of the `N = 64` slice
(126 descend further, to `Q(ζ_16)`). **Open:** cores with at least `a` singles in each parity class. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA23) — Siegel zeros: Conjecture A is the square root of the configuration space

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA23 (harness `experiments/cA17_sqrt_law.py`, about 11 s). It uses the shape of the recent, unrefereed
Siegel-zero exclusions: the OpenAI manuscript (Banks, arXiv:2610.15483), Kerr (arXiv:2610.21099), and Tao's sketch of Green's version (2026-10-19). Their
engine is a product-formula integer, divisible by every inert prime via `(m + n√D)^p ≡ m − n√D`; it shows the inert primes carry at most half the
Mertens weight. **Proved:**
- `C(N/2, t/2)² / C(N, t) → 2/√(πN/2)`, so Conjecture A at margin 2 is `|Z_0| ≤ N^c|X|^{1/2}`.
- `|Z_0| ≤ |X|/q + max|S_c|` at any degree-one prime, so square-root cancellation of the window sums at one prime of norm ≈ `|X|^{1/2}` implies Conjecture A.
  Conversely the antipodal family forces some sum `≥ N^{−1/4}|X|^{1/2}` at every large prime: the structured zeros are the barrier of §219.
- Frobenius for `p ≡ −1 (mod N)` reverses the `e`-sequence `p`-adically.
**Reading:** the Siegel engine needs an unknown Frobenius distribution, which Conjecture A lacks (every Frobenius is known). Its natural target is the gcd form of
B, the "fourth kind of argument" of the strategy note. Conjecture A sits exactly at the square-root barrier, so its proof has to be adelic. Conjecture A is not
proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA22) — Bekenstein–Hawking: the gap is a horizon, free points are its radiation

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA22 (harness `experiments/cA16_horizon.py`, about 10 s). **Proved:** for every bad set on every monomial line
the window has rank exactly one, and with `F = (λ + μy^d)E_T = L + y^{p+a}H`, a point `x` is free iff `L(−1/x) = 0` iff `H(−1/x) = 0`. Hence:
- **Bekenstein bound:** `#free ≤ min(t − c₁ − 1, c₂ − a)` (sharp: attained on 744 of 2 032 sets at `N = 16`, on 22 of 136 pairs at `N = 32`).
- **Core:** dividing the free points out of both sides leaves the core, with a gap widened by their number (a two-line proof of the unique core).
- **Evaporation law:** `Σ #free = (M + a + 1)|Z_{a+1}|`, so `|Z_{a+1}| ≤ R/(M + a + 1)·|Z_a ∖ Rigid_a|`, no bad set above `min(M − c₁ − 1, c₂)`, and the exact count is a finite sum
  over `k ≤ R`.
- **Area law:** coset families have entropy = horizon area `N/L` + radiation `log₂ C(M + L, L − a)`.
Conjecture A in holographic form: no sporadic core plus radiation exceeds the largest horizon. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA21) — singles and doubles separate; the structure theorem for monomial lines, consolidated

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA21 (harness `experiments/cA15_separation.py`, about 35 s). **Proved:** for `T = lift(Q) ⊔ S` (doubles one
level down, `s` singles) on a `d`-even line, `T` is bad iff `Q` is bad at `(N/2, (a+s)/2)` for the half-line, or the row space of `Q`'s half-window meets a subspace
`V(S)` made by the singles. Here `dim V(S) = max(0, (s − a)/2)`. Hence at most `a` singles force a cylinder over the doubles (new proof of CA19(f)), and
rigid sets have `s = 0` or `s ≥ a + 2`. Two extra singles act as one extra row on the half-window: a divided-difference vector `Σ x^{∓1} w^i/W′(w)`.
(d) collects everything proved for monomial lines: isolation and distance, unique core and exact count, lifts of rigid cores, separation, and the reduction. **Open:**
count the pairs `(Q, S)` with `s = Θ(N)` that satisfy the codimension-`(a−1)` Schubert condition; that is all of Conjecture A for monomial lines. Conjecture A is not
proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA20) — the rigidity conjecture is false at N = 64; Conjecture A for monomial lines is now a count of sporadic rigid cores

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA20 (harness `experiments/cA14_degenerate.py`, about 30 s; the complete `s = 5` slice search at `N = 64`,
margin 3, `rsearch.c`, about 7 h of CPU, source and logs in `notes/o026_scripts/cA_rigid64_20261021/`). **Retracted `[X]`:** CA17(e) and (R) of CA19(g). At `N = 64`
there are rigid, non-antipodal bad sets at margin 3 on untruncated lines, with `s = 5 = a + 2` singles. They are of two kinds:
- degenerate: two `μ_8`-cosets times a 13-set with `e_6 = e_7 = 0`, so two window columns vanish (generalized Bloch family `[P]`);
- Galois-descended, not degenerate: five `μ_4`-cosets plus 9 points of `μ_16`, fixed by `σ₁₇`.
**Proved:** the free-point formula `[y^{p−1}](λ + μy^d)E_T/(1 + xy) = 0`, and parity extremality (degenerate cores sit exactly at the Lucas gaps, so the distance
theorem is sharp). **Unconditional reduction:** by CA19(d), (e), Conjecture A for monomial lines is equivalent to bounding
`C(M + a′, a′ − a)·|Spor(N/2^j, a′/2^j)|` by `N^c·max|𝓕|`. **Measured:** the slice holds 5.08·10⁹ sets and 2 164 rigid (set, line) hits; per untruncated line at most
25 600, against `|𝓕_8| = 36 848 448`. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA19) — the distance theorem; unique rigid core; exact count; Conjecture A for monomial lines ⟸ (R) + (S)

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA19 (harness `experiments/cA13_distance.py`, about 10 s; `N = 32` test `core32.c`, about 10 min of CPU,
source and log in `notes/o026_scripts/cA_distance_20261021/`). **Proved:** two bad sets at margin `a` that differ in `k ≤ a − 1` points are both cylinders over
their common part, which is bad at margin `a + k` (secant spaces of the rational normal curve + the parity of `C(M − 1 − b, k)`); the general form allows
different margins. Hence every bad set is uniquely a rigid core plus free points, and `|Z(N,a)| = Σ_k C(N − M + a + k, k)·|Rigid(N, a+k)|` exactly. A point is free
iff the rest lies in a margin-2 bad set avoiding it. Rigid antipodal sets are exactly the lifts of rigid sets at `N/2`. On `d`-even lines every bad set with at most
`a` singles is a cylinder over its doubles; rigid sets have `s = 0` or `s ≥ a + 2` (sharp). **Reduction:** granting the rigidity conjecture **(R)** (open only for
`s ≥ a + 2`), every bad set of a monomial line is a coset-family member or a lifted sporadic margin-2 rigid set plus free points. Conjecture A for monomial lines
at every margin then follows from **(S)**, a bound on the sporadic rigid margin-2 sets at each scale. **Exact at `N = 32`:** the formula is exact on all 136 (line,
margin) pairs, with 0 violations of the distance theorem; the rigidity conjecture holds on untruncated lines. Conjecture A is not proved in general. The prize is
not proved.

## 2026-10-21 (session wozniak, CA18) — Green's theorems: a link's resolvent has at most one pole on the 2-adic unit circle; rigid sets are isolated

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA18 (harness `experiments/cA12_green.py`, about 50 s; exhaustive `N = 32` margin-2 census, about 3 min of CPU, sources and
logs in `notes/o026_scripts/cA_green_20261021/`). **Proved:** the resolvent `q(z) = D(T₀ ∪ {z})` of a face is the bordered determinant `det[r₁; r₂; (1, −z, z²)]`
of its margin-3 window. With a repeated row this gives an identity, and that identity plus `C(M − 1, k)` odd (Lucas) shows that its Newton polygon has at most
one unit root of residue 1. Hence at margin 2 every face has 0, 1 or all bad completions, on every line, and every rigid bad set has no bad neighbour. The same
holds at every margin on untruncated lines, via the secant of the rational normal curve. For antipodal sets the second pole is at `0` or `∞`, and the rigid
antipodal sets are counted exactly by a recursion through `N/2`. The sign layer obeys a Fredholm alternative, and `e_k(T) = (−1)^k h_k(T^c)` (complement
reciprocity). **Exact at `N = 32`:** 56 lines, 5 589 376 zeros, matching the independent census. Rigid sets have no bad neighbours. The sporadic rigid sets number at
most 6 528 per untruncated line, and the second roots of their faces have valuation `±4, ±6, ±10, ±14`. **Open for monomial lines:** the rigidity conjecture
CA17(e), and a bound for the sporadic rigid sets at margin 2. These are the fixed points of the completion map `T₀ ↦ T₀ ∪ {x₀(T₀)}`, where `x₀` is the unique
2-adic unit root. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA17) — graph theory: Johnson-graph links, cylinders, lifts; CA15(d) retracted

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA17 (harness `experiments/cA11_johnson.py`, about 45 s). **Proved:** in the Johnson graph, every
`(t−1)`-set has either at most two bad completions, or all completions are bad, exactly when it is bad one margin up (link lemma; pencil + Kronecker). So
`Z(N,a) = ⋃_k Cyl^k(Rigid(N,a+k))`, and Conjecture A for monomial lines reduces to the rigid sets. For even margin the antipodal bad sets at `(N, a)` are exactly the
lifts of the bad sets of the half-line at `(N/2, a/2)` (lift lemma). **Retracted:** CA15(d). At `N = 64` the lift of a sporadic `D_{2,9}` zero plus one point is a
non-family, non-antipodal bad set of an untruncated margin-3 line. **Conjecture (rigidity):** at margin `≥ 3`, rigid bad sets of untruncated lines are antipodal. It
holds at `N = 16, 32`, and it would make margins `≥ 3` follow from margin 2 at smaller `N`. The whole difficulty is then the rigid core at margin 2. Conjecture A is not
proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA16) — the periodic lines modulo 4; evidence at N = 64

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA16 (harness `experiments/cA10_mod4_lines.py`, about 15 s). **Measured exactly:** on the untruncated open
lines the mod-4 count equals the true count (`N = 16` all, `N = 32` three lines). The conjecture CA15(d) is therefore a finite fold-and-sign statement there. On
`(2,6)` at margin 3 the 560 family folds have free signs and the other 256 surviving folds have inconsistent sign systems. At `N = 64`, structured exhaustive
searches (`9.35 × 10⁸` sets on lines at margins 3–7) find only antipodal and coset-family bad sets. The line-free gap lemma fails at `N = 32` (`|T| = 10`), so a
proof must use the rate. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA15) — Bloch–Floquet: periodic lines carry exactly the coset families at margins ≥ 3

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA15 (harness `experiments/cA09_bloch.py`, about 4 s; exact `N = 32` census about 2 h CPU, logs in
`notes/o026_scripts/cA_mod4_20261021/bloch32*`). **Proved:** a bad set is a gap of width `a` in `(1 + γy^d)E_T` (Floquet form). For every power of 2 `L | d`
with `a < L < N/2`, every set `(μ_L-cosets) ∪ (L − a points)` is bad (Bloch blocks). **Exact census:** at `N = 16` (margins 3–6) and `N = 32` (margins 3–7, all
lines, all sets), every bad set is antipodal or in one of these families. The only exceptions are four truncated lines at margin 3 whose conditions contain the
single windows `e_6 = e_7 = 0`. Margin 2 has sporadic sets. **Conjecture:** at margin `≥ 3` every untruncated line has exactly antipodal ∪ coset families, which is
the sharp form of Conjecture A there. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 — Conjecture B by lattice reduction (round note §208, harness `o026vo`)

**Read first:** §208, then the circle-method form of B in `notes/CONJECTURES_A_B_STRATEGY_20261020.md`. **Proved:** the linear aliasing lemma (the Fourier transform of `e_1` is the cosine generating function, maximum only on the dual of `(1−ζ)`); the incapable-shell bound (a collision is a difference in `𝔭 ∩ (1−ζ)^3`, so mass below `λ_1` is invisible); the content lemma at conductor 32 (`v_{1−ζ}(D_n) ≥ 3` for every window `n = 2..6`, sharp). **Computed:** on twelve primes the visible pair mass over `p` reproduces `Coll_off` with ratio in `[0.817, 1.793]`; the resonant primes `65537` (`y = 2`) and `21523361` (`y = 3`) have shortest vectors exactly `±ζ^k(ζ − y)`, and after imposing the content the shells stay monochromatic of weights `5` and `4` against mixed weights `7+10` and `10+13` at the neighbours. The weight-2 shell itself is not a difference of minors. The odd-window collision excess is not a valuation split and not a short-difference split. **Next:** the `r`-mass of the content shell at conductor 32 (one vector per resonant prime; the shape, not `λ_1`, is the remaining input). The prize is not proved.

## 2026-10-21 (session f8) — Conjecture B frontier after the counterexample round

**Read first:** `notes/APOLAR_FORM_20261020.md` (the prize as divisors of `z^N − 1` on a catalecticant locus; robust Statement S, Conjecture AB, the
power-saving form AB_θ with `θ*(δ) = H(δ)/((1 − ρ − δ)b)` — `θ = 1/4` reaches the frontier, `θ = 0.05` gives `δ ≈ 0.42`), then
`notes/CONJECTURES_A_B_STRATEGY_20261020.md` from "The circle-method form of B" to the end. **Banked this round:** §190 (gcd structure, `o026uz`),
§192 (line decodability and the list decomposition, `o026vk`), §198 (counterexamples in Conjecture A: (M2) false, sporadic zeros `≈ 2^{0.36N}`,
`o026vb`); Lean `Proxigap/ApolarWindow.lean`, `RSParity.lean`, `SubgroupLocator.lean` (key equation, one-point and padding lemmas, subgroup
mechanism; sorry-free). **Counterexample searches, all clean:** conductor-32 sweep (Poisson in orbit units, Porter–Thomas, `K(p) = 1 ± 2·10^{−5}`),
small-field laboratory (`K ≤ 0.0017`, `θ ≥ 0.28` at margins ≥ 3), G4′ at `N = 32` (`10^8` pairs at chance; amended to G4″), far-pair energy (at or below
random). **Running:** margin-5 certificate at `r` (`…/c8845839-…/scratchpad/lanes/G/even512/status82.sh`; if `run82_bkz60/progress.log` ends with
COMPLETE and `findings.log` has no vector, bank `δ* < 0.490234` with `harness_even512.py`); conductor-32 sweep (lane B, resumable); polyphase–apolar
lemma verification (lane K). **Next:** robust S at high margin via fold invariance + the polyphase–apolar lemma; the induction for separated
families (§192); any per-condition saving `θ > 0` at one field. The lattice-reduction counterexample task was stopped by a safety classifier and
is not to be resumed in this session. The prize is not proved.

## 2026-10-21 (session wozniak, CA14) — the renormalization step: Frobenius terms are irrelevant

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA14 (harness `experiments/cA08_rg.py`, about 3 s). **Proved:** on the fine ideal `w^{2^{c−1}}A_c` the flip
operator acts by its Euler derivative `θℓ = Σ_{m odd} C_mσ_m`; the Frobenius terms vanish there. Hence `dim ker ℓ ≤ [κ₁=0] + [κ₂=0] + Σ_i dim ker(θℓ|A_i)`:
all kernel growth sits in Galois operators, one per 2-adic block. For `e_3`, `θℓ = σ_3 − λ`, and `dim ker ≤ 2i − 1` holds exhaustively for `i = 3, 4` (a
quasi-polynomial sign layer if it holds for all `i`). Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA13) — the Dirac form of a line: at margin a only the lines with d ≡ 0 mod 2^{⌊log₂a⌋+1} stay open

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA13 (harness `experiments/cA07_dirac_lines.py`, about 15 s). **Proved:** the bad-set condition is the
first-order equation `ψᵀR(T) = 0` with `ψ = (1, γ)` primitive over `Z_2[ζ_N]`. At the residue field the binomial-parity matrix of the window must have rank
`≤ 1`, and at the next digit CA9's one line applies to **every** `2 × 2` minor (gap windows), not just the consecutive ones. Closed form at rate ½ and margin `a`,
with `d = c₂ − c₁`, `P = 2^{⌈log₂a⌉}`:
* `d ≢ 0 mod P` ⟹ no bad set;
* `a = P` and `d ≡ a mod 2a` ⟹ only antipodal bad sets;
* `d ≡ 0 mod 2^{⌊log₂a⌋+1}` ⟹ open.

At `N = 256` the open lines drop from `3008, 2496, 2496, 3520, 4800, 3520` to `1984, 960, 960, 960, 960, 448` at margins 3–8. At `N = 16` the criterion decides every line
without non-antipodal bad sets (exact). `[X]` CA12(b): counterexample at `M = 16`. **Open:** the periodic lines, and margin 2's quarter. Conjecture A is not
proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA12) — e_3: its flip operator, and the perturbation conjecture

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA12 (harness `experiments/cA06_e3_operator.py`, about 2 s). **Proved:** for `e_3` at `t ≡ 2 mod 4`, the flip
operator at every tower level is `(σ_3 − 1) + δ + α·Fr` with `δ = 1 + ē_2`, `α = ē_1`, both in `wA`; the generic kernel is the `⟨3⟩`-fixed part,
`2log₂(N/2) − 1`. **Conjecture:** no perturbation `δ, α ∈ wA` enlarges the kernel. Checked exhaustively at `M = 8`; random pairs at `M = 16, 32` and
random folds at `N = 128` agree. It would make the `e_3` sign layer a factor `M²/2`, leaving only the count of surviving folds. Conjecture A is not
proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA10–CA11) — the 2-adic tower: one affine system per level, one operator

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA10–CA11 (harness `experiments/cA05_tower.py`, about 7 s). **Proved:** `D mod π^{2^c}` depends only on
`T mod 2^c`. Refining from level `c−1` to level `c` changes it by `π^{2^{c−1}}·ℓ_{n̄}(β)`, where `β` is the parity vector of the refinement and `ℓ` is the
CA9 flip operator of the coarser histogram. So Conjecture A mod 4 is a tower of `K` affine `F_2`-systems governed by one operator. The descent theorem is
"the even refinement is the only solution at every level". Each level's count is in closed form as `2^{−2^{c−1}}·(previous level)` plus terms counting sets
paired at that level (the families live in these). Checked against brute force at `N = 16`, every level. **Milestone CA11:** the closing proof is not
achieved. What remains is exactly (i) rank lower bounds for `ℓ` when `κ = 0` and (ii) the pairing terms at fine levels. A literature scan found no count of
subsets of a multiplicative subgroup with prescribed `e_1, …, e_m`, `m ≥ 2`. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, CA9) — the window Newton identity; the descent theorem in one line; the exact mod-4 count

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA9 (harness `experiments/cA04_window_newton.py`, about 35 s, helper `cA04_z4count.c`). **Proved:**
`(j+j′)D_{j,j′} = Σ_m(−1)^{m−1}p_m(T)(D_{j−m,j′} + D_{j,j′−m})` exactly; mod 2 every odd window lies in the ideal of `s = p_1(singles)`. Flipping a single `x`
changes `D` by `2x·W(T∖x)` mod 4 (`W = e_{j−2}e_{j′+1} − e_je_{j′−1}`), so `D̄(F) = ℓ_F(s)` for one `F_2`-linear operator `ℓ_F`. CA6's two parities are the value and
derivative at `u = 1` of one polynomial `C⁰(u)` and are equal (`κ₁ = κ₂`). If `κ = 1`, `ℓ_F` is injective, which is the whole descent theorem in three lines.
The exact mod-4 count is `C(N/2,t/2) + Σ_F [consistent]·2^{dim ker ℓ_F}`, reproducing every mod-4 count at `N = 16, 32`. `[X]` the header clause
"`max|𝓕| ≍ C(N/2,t/2)`": `e_7` at `N = 32` has a coset family 47 times larger. **Open:** `κ = 0`, where `ℓ_F` has no leading term. Its generic kernel is
`2log₂(N/2) − 1` on about a quarter of those windows (tame: `e_3`, `D_{3,6}`, `D_{4,7}` at `N = 32`) and linear on the wild ones (`e_7`, `e_15`). Conjecture A
is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, night) — CA8: odd t and every margin; the descent decides 50–75 % of monomial lines

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA8 (harness `experiments/cA03_margins.py`, about 45 s). **Proved:** for odd `t`, a window with
`(K, κ₁) ≠ (0,0)`, `K = C(t,j−1)C(t,j′+1) + C(t,j)C(t,j′)`, is odd at every `T` (no zeros); at any margin a monomial line is decided by its consecutive minors.
At `N = 256`: margin 2, 1/2 of the lines have no bad set and 1/4 only antipodal ones; margin 3, 5/8 have no bad set; margins 4–6, 57–69 % decided. Every line
with a family larger than the antipodal one is in the open part. **Next:** the next `w`-digit for the open windows. Conjecture A is not proved in general.
The prize is not proved.

## 2026-10-21 (session wozniak, later) — CA5–CA7: Conjecture A modulo 4; the characteristic-2 descent theorem

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` CA5–CA7 (harness `experiments/cA02_char2_descent.py`, about 2.5 min, helper `cA02_folds.c`;
scratch logs `notes/o026_scripts/cA_mod4_20261021/`). **Proved:** `Z_0 ⊂ {D(T) ≡ 0 mod 4}`, the threshold modulus (`|Z[ζ_N]/4| = 2^N`), which splits
into a fold condition in `F_2[Z/(N/2)]` and a condition affine over `F_2` in the signs of the singles. **Theorem (all `N`):** for `t` even and
an odd two-column window `D_{j,j′}` with `κ₁ = C(t−1,j−2)C(t−1,j′+1) + C(t−1,j)C(t−1,j′−1) ≡ 1` and
`κ₂ = [y^jz^{j′+1}](y²+z²)(1+yz)(1+y)^{t−2}(1+z)^{t−2} ≡ 1`, `D(T)` is odd for every non-antipodal `T`, so the zero set is exactly the `C(N/2, t/2)`
antipodal sets (e.g. `e_j`, `j ≡ 1 mod 4`, at rate ½ and margin 2; 8/12, 32/56, 128/240 of the odd windows at `N = 16, 32, 64`). **Measured:** mod 4 is exact on
all 12 odd windows at `N = 16` and on 6 of 9 tested at `N = 32`, within 25 % on the rest. **Open:** windows with `κ₁κ₂ = 0` (next `w`-digit of the
same descent), odd `t`, general lines. Conjecture A is not proved in general. The prize is not proved.

## 2026-10-21 (session wozniak, new numbering CA*) — Conjecture A symbolically: coset-depth factorization, singles count, exact e_3 reduction

**Read:** `notes/CONJECTURE_A_SYMBOLIC_20261021.md` (sections CA1–CA4; harness `experiments/cA01_depth_transfer.py`, about 6 s). Numbering CA* and
harness prefix `cA` are this session's, independent of round-note §§198+ (parallel session). **Proved:** every `T ⊂ μ_N` factors as
`E_T(y) = Π_i E_{Σ_i}(±y^{2^i})` with `Σ_i ⊂ μ_{N/2^i}` pair-free (unions of `μ_M`-cosets with `M > j` are spectators for `e_j`); `e_j(T) = 0` iff a
transferred window functional dies by depth `⌊log₂ j⌋ + 1`, the antipodal family being exactly death at depth 1; the singles count
`#{T : d singles} = C(N/2, d)2^{N/2}`, so at rate ½ and bounded margin the **inequality form** of Conjecture A (the form §198 leaves standing) holds
automatically for every family with `O(1)` singles or `O(1)` non-singles (including §198's main sporadic shape) and is a statement only about
the balanced regime `d, t − d = Θ(N)`; for `e_3`, `Z(e_3) = 2^{N/2} + Σ_{admissible Σ_0} 2^{a(Σ_0)}` exactly (1 056 at `N = 16`), and integrality
`e_1(Σ) | e_3(Σ)` forces the ideal `(e_1(Σ))` to be `σ_3`-invariant (Newton: `p | 2σ_3(p)`). **Open:** count pair-free sums with `σ_3`-invariant
ideal in the balanced regime; the general-`j` integrality lemma. Conjecture A is not proved. The prize is not proved.

## 2026-10-20 (late night, session proxigap-05) — CHECKPOINT: Conjecture A assembled as the equivariant count; §§187–196 banked

**Read first:** the direction note's Statement 4 paragraphs "The equivariant count" and "Programme for Statement 4, restated", then round
note §§187–196 in order. **Proved, line-free:** polyphase reduction (§187: invariant sets on a line in one polyphase class are the quotient
problem at codimension = rows in the class); effective margin `a_eff(L)` = joint Hankel image dimension, bad iff `≤ 1` (§188); Schur-lemma
bound for every subgroup of `D_N` `[P]`, attained for generic syndromes `[T]` (§194); existence for monomial lines at every margin: bad sets exist iff
the band minus the frequencies has no `t`-subset balanced at every 2-adic scale, the first `t` van der Corput points then bad (§193, lane G);
structured count (§189, lane A): the translation formula is a proved lower bound with exact small entries, its equality with the count `[C]`; the variational exponents at all four rates `[D]`. **Measured at
`N = 32` (§191, §196):** the equivariant count explains 77 % of minimal supports of margin-2 monomial lines; the residue concentrates on
lines whose condition is one `e_j = 0`; on the dominant line (`e₇` of 14 points) product closure, a new recursive mechanism (exotic core with
`e₆ = 0` plus a mirror pair of fixed product) and 13 affine orbits of candidate isolated zeros, not built from the 16-point zoo.
**Gate (lane R, night; addenda in §§187–196):** the chain step "torsion coset ⟹ `a_eff ≤ 1`" is `[D]` (rank on the coset's variety does not pass to its span in general; `\lemBilinear` covers two factors); census counts are rank-`≤ 1` counts including correlated agreement and `γ = ∞`; the `N = 32` data fit "completeness of selection rules plus rarity of accidents" only after two amendments to the mechanism list (product closure, the recursive mirror-pair entry), so rarity is neither supported nor refuted. **Lane advice (G, S, R, T):** iterate the §196(c) recursion symbolically, via the coproduct of symmetric functions and Littlewood's GL→Sp branching (S), to decide whether it closes into finitely many pattern types or generates exponentially many non-symmetric families (R); make `Z(N′, t′, j) = #{t′-subsets of μ_{N′} with e_j = 0}` the single counting target (G); search for a three-point tie at `N = 64` (G); the cheap `N = 64` slice test of the five-term condition (T); and the field half at `r` remains the prize's weakest link (G). **Dead ends recorded:** the 2-adic leading-term (Lucas) filter (§195); the Galois-stabiliser prediction for unexplained zeros (§191, `[X]`).
**Open:** M1/M2 (completeness of selection rules, now including support-based reductions of special lines); `A_spor′` = growth of the
isolated `e_j` zeros and of the recursive layer with `N`. **Next:** the recursive mechanism as a lemma across degrees; isolated `e₇` zeros vs
`N = 64` sampling; binomial-line existence (only the safe direction holds). Two sessions write sections concurrently: check the last
heading and `ls experiments/o026v*` immediately before writing; letter `va` is used twice. §197 (`o026ve`): the tie lemma reduces `A_spor′` for single-`e_j` windows to counting isolated solutions of linear systems on a core's elementary symmetric functions; for general windows the induced systems are quadratic, and finiteness is not settled (gate, lane R). §199 (`o026vf`): first like-for-like growth of isolated zeros, `1 → 4` and `10 → 43` from `N = 32` to `64`, five-term condition holds. §200 (`o026vg`): small-class lemma; §201 (`o026vh`): the d-factor Flanders lemma closes the coset-to-span step for affine-factored cosets; open (gate): `A_pos` as a classification of tie types, the step from `a_eff ≤ 1` to a listed family, the separable mixed count, and `A_spor′` including the recursive layer. **Unified target:** Conjecture L (direction note): linear subspaces of polynomials rich in divisors of `x^N − 1` come from subgroups of `D_N`, up to `2^{o(N)}`; lane G on its hyperplane case. §202 (`o026vi`): Conjecture L for hyperplanes (existence for `e_j` iff `C(t, j)` even; hard direction = anti-concentration with exponential savings); the peer's §198 does not support the `2^{o(N)}` form of `A_spor′` (sporadic zeros `≈ 2^{0.36N}`), so Conjecture A stands in its inequality form only. Harness letter `vb` is used twice (o026vb_vdc_witness, o026vl_A_counterexamples). §203 (`o026vj`): the structured families at `r` — unit-valued minors have no excess zeros; the unit-lattice certificate at `N = 256` (no nonzero vector of `{−2..2}^{63}`, one lattice for all primes above `r`) keeps small-exponent unit products distinct at `r`; open at `r`: the Klein dipole-sum relations (Conjecture U at `r`), Conjecture B line-uniform, Conjecture A in characteristic 0. Next free: §204, letter `vk` (superseded below). §206 (`o026vp`): the Graeffe descent for every conductor — the zeros of `e₂`, `h₂` are free μ₄-coset families over `2^{O(√N log N)}` cores (weak form of Conjecture A for these windows; generalises §153–§154); `e₃` reduces to a core count with a `σ₃`-invariant divisor; for `j ≥ 4` the condition recurs as a hyperplane at level `N/2`. Section/letter state: the peer banked §204–§205 and letters `vk` (o026vk_line_decodability), `vl`–`vo`; mine are §206 and `vp`. Next free: §207, letter `vq` (superseded below). §209 (`o026vr`): odd power sums see only the singles — Schur Q-function windows depend on one algebraic integer and its Galois twists; energy dominance; the hook line `D_{1,2}` has zero set exactly the pairing family padded by at most one point (every `N = 2^m`); `e₃`, `h₃` cores `O(N^{3/4})`; tower identity. Open: an energy inequality for the `T²`-recursion when the window degree grows with `N`. Collisions: the peer holds §207–§208 and letter `vq` (o026vq_elimination). Next free: §210, letter `vs` (check the last heading and `ls experiments/o026v*` first). The prize is not proved.

## 2026-10-20 (evening, session proxigap-05) — §181 and §182 banked; the 8193 test passed; the 2-adic descent for the sporadic part

**§181 (`o026up`):** the exact distinct-challenge count of the Klein-four-group family at `(64, 32, 3)` is `1 686 268 908 = 2^{30.65}`
among `3 865 732 032` members (all certificates), `2.29` per challenge against `1.71` at `(32, 16, 3)`; the `(256, 3)` attack needs at most
`2^{25.25}` per challenge at `n = 256`, so the count does not refute `a* = 8193`; the last two doublings are extrapolation `[D]`. Engine,
generator, per-task log and per-bucket summaries in `notes/o026_scripts/klein_census_20261020/`; the raw 59 GB is in
`~/.cache/laneX_mixed64` and can be deleted (the harness `--full` regenerates it). **§182 (`o026uq`):** the parity descent: a Schur
equation on `μ_{2^k}` is two bilinear equations one level down; every zero of `h₂` has an antipodally closed parity class and the other
class solves the inhomogeneous equation one level down (the exotic zeros of fold-clock §82.3 included); the open step is a product of
two subset sums equal to a given one, conjectured `2^{o(M)}` solutions per level (`M^{O(1)}` refuted: `24, 304, 13 920` unit
`{0, ±1}`-vectors at `M = 8, 16, 32`). **Next:** the bilinear form of the open step for the general margin-2 window; the peer owns M1/M2 of
§179; the Lean agreement-131 arm. **§184 (`o026us`, later the same evening):** the Klein-four-group challenge factors over the orbits as a product of cyclotomic numbers over a dipole sum; the `(256, 3)` count rests on unit relations among dipole sums (Conjecture U, the same associate-class question as §182's open step). Two sessions write round-note sections concurrently: check the last heading and `ls experiments/o026u*` immediately before writing (a §183 collision was renumbered on 2026-10-20). **§185 (`o026ut`, night): the programme for Conjecture A restated for every line** — torus engine first (Laurent, §179 initial forms, M1/M2), Galois descent second on isolated points only; subset-sum form for coordinate lines (half-shift-invariant signed convolutions); closed classes kill the odd component for every line, reflection graphs only on reciprocal lines; the forced dichotomy only in degree 2. Read the "Programme for Statement 4, restated" paragraph of the direction note first. Open: M1, M2 and the isolated-point count in descent form. The prize is not proved.

## 2026-10-20 (late, session proxigap-05) — §178 banked; the Klein-four-group family is a product torsion coset; the strong-clause reduction's lemmas proved

**Read first:** `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` Statement 4 (`\lemBilinear`, `\lemRatio`, `\lemScalar`, the (β₁) test, the slice
lemma with one class condition, "Conjecture A tested") and Statement 5 (lane C's prime sweeps), then round note §178 (harness `o026um`).
**Banked:** §178 — height lemma; `E_fam` at `(256, 2)` of density `≤ 2^{−35.9}` with the exact per-octave form; the `(256, 3)` transfer at all
but `2^{−91.5}` of admissible primes given the characteristic-zero count, with **proved** house bounds (replaces `2^{−81.2}`); `E_lin` stays `[D]`.
**Proved (direction note):** the bilinear form of Flanders' theorem (common image / common kernel / separable), so the frozen-factor lemma is
closed; on each torsion coset the bad challenge is one linear-fractional function of `e(T)`; the antipodal-scalar lemma: an antipodally
closed part enters the window only through `q(y), q_0, q_m`, so the class congruence is the linear hyperplane `q_m = κ^m q_0` and the
Klein-four-group family on the level-2 line is **one product coset per even size** (lane G: rank 1 at all random non-torsion points of the
charged hyperplane at `N = 16, 32`, rank 2 off it, odd sizes empty) — `A_spor′` holds outright for it; the slice lemma with one class condition
(`N/2 ≥ 2m + 2d`); the list version of the pull-back lemma. **Lane results:** Conjecture A survives at `N = 16` on all 349 440 sparse lines
and both margins, zero sets all torsion cosets read on cores, the margin-2 two-term line's zero set exactly the charge coset with 448
challenges (lane T); Conjecture B's zero count equals the characteristic-zero count at every prime above the height at `N = 16, 32`, the
exceptional primes exactly the norm divisors (lane C); `(64, 32, 3)`: certificates `3 865 732 032 = 2^{31.85}` exact, distinct count bracketed
`[2^{29.6}, 2^{31.85}]`, final count still running (lane X); `f₂(32, ½) = 5 992 353` per class. **Withdrawn:** my "mixed types add no
challenges" and the homogeneity argument for frozen cosets (both in the note with `[X]`). **Next:** read lane X's count and settle `8193`;
general lines: Conjecture A′ (peer's (M1), (M2), sporadic count) — the mechanism to generalise is `\lemScalar` (which syndrome shapes make a
subgroup part act by scalars); Lean agreement-131 arm. Lane B's closed-form sharing predicts, for the peer's exact count at `(64, 32, 3)`: `s_cross(64) = 1.055 [1.045, 1.10]`, i.e. about `1.73·10^9 [1.66, 1.76]` distinct values in the mixed stratum (refuted if `s_cross(64) ≫ 1.1`); at `(256, 3)` it gives `|V| ≈ 2^{144.0}`. The Markov transfer lemma is banked as §180 (`o026uo`; §178/`um` were taken concurrently by the other session). Second moment over primes banked as §183 (`o026ur`; §181/§182 taken concurrently). Next free: check main (≥ §184, letter ≥ `us`). The prize is not proved.

## 2026-10-20 (night, session f8) — Conjectures A and B strategy note; §179 banked; owed items

**Owed (running, days):** the level-512 margin-5 box-emptiness enumeration at `r` (lane G, `…/c8845839-…/scratchpad/lanes/G/even512/`, `status82.sh`, ETA 2–8 days); if empty, bank it as a round-note section with `harness_even512.py`: `δ* < 0.490234` at `r`. Also `notes/APOLAR_FORM_20261020.md` (the prize in apolar form: Statement S + Conjecture AB).

**Read first:** `notes/CONJECTURES_A_B_STRATEGY_20261020.md` (B with the random term `|X|/p^{a−1} + C√|X|`, six forms, refutation regimes,
proof levels, the aliasing idea; A split A_pos / A_spor′ with the initial-form theorem of round note §179 / harness `o026un` proved and
(M2) the one exactly stated missing lemma). **Owed:** §178 (Markov transfer for ratio families, harness `o026um`, lane B draft in session
f8's scratchpad `…/c8845839-…/scratchpad/lanes/B/`); comparison of B's closed-form sharing `s(N)` with the ended peer session's exact
distinct count at `(64, 32, 3)` (`…/f1c64680-…/scratchpad/lanes/X/`); lane M's collision statistic `K(p)` and small-ω primes at conductors
16/32 (`…/lanes/M/DRAFT_collision_check.md`). Next free: round note §180, harness letter `uo`. The prize is not proved.

## 2026-10-20 CHECKPOINT (orchestrator session proxigap-05 + eight standing lanes; peer session proxigap-f8 collaborating by cross-session messages, user-authorised): the chain restated as five parametric statements in standard terminology; `a^* = 8193` under challenge; three of the day's own `[P]` claims retracted by review

**Read first:** `notes/DIRECTION_FIVE_STATEMENTS_20261020.md` (statement of record: §0 parameters and short names, §1 the five statements,
§7 the prize instance, §8 glossary — the body uses only standard terms), then `notes/THE_PROVED_SPINE_20261020.md` §6.4 (the mixed-stratum
check), round note `notes/PRIZE_PROOF_O026_20260902.md` §176 (pull-back lemma, harness `o026uk`) and §177 with its two addenda (attack
exponents, harness `o026ul`), `notes/AGAINST_THE_PRIZE_PAPER_20261020.md` (position against ePrint 2026/680), `notes/SUBPROBLEM_MAP_20261020.md`
(R section updated). Lean: `Proxigap/PerCodeChallenge.lean` (the per-code grand challenges; `Challenges.lean`'s uniform predicates documented
as a different, degenerate statement).

**Proved this day:** `\lemPullback` (§176): badness pulls back along `x ↦ x^P` at the same radius, so the MCA error is non-increasing in the
conductor at fixed rate, field and radius; the mixed-stratum draft needs no level transfer. `\lemOnePoint` (peer f8, verified): for any linear
code with `d(C) ≥ t + 3` (RS: margin `≥ 2`), any line, any field, a core has `≤ 2` extensions to a rank-`≤ 1` set or all of them. Statement 3
coordinate-free: a bad challenge is an incidence of the line's syndrome plane with a `t`-secant flat of the parity-check columns (for RS the
torsion secant flats of the rational normal curve, Plücker coordinates = Schur polynomials). `\lemSubgroup`, `\lemMirror`, `\lemSlice`,
`\lemRowId` (reflection and antipodal cases; Klein-four-group family under a freeness proviso), the density-one case of the strong clause
(Flanders–Atkinson; gap only at general rate). Attack exponents `c(a) = 2a·h(a) ∈ [2.8, 4]` for `a ≤ 8` with rate-free pattern lists, a new even
family at `a = 5` with cyclotomic-unit values (§177). Mixed-stratum draft survives its direct check at `n = 256` (pin rule exact on 68 000,
zero collisions) `[M]`.

**Retracted this day `[X]`:** the two-position lemma (replaced by the line-specific support lemma: `R(w) = (e_{t−1}, e_t, 0^{a−4}, e_0, e_1)`,
no bad challenge at margin `≥ 6` on that line, `(0,0)` at `(32,6),(32,7)`); "the fully degenerate locus is at most a single coset" (it is the
coset-difference family, `μ_16 ∖ μ_4`); "a unit-product subfamily is certifiably distinct" (non-vanishing is free, distinctness is not); the
count recursion of 3½ as an induction (vacuous); my reduction of the strong clause needs a frozen-factor lemma for mixed-type cosets.

**Status of the answer point:** unconditional `0.31 ≤ δ*_mca < 0.4922` (Johnson/DKT below; `(256, 2)` attack with `3^{82}` values distinct
mod `𝔭_r` above). `(256, 3)` (deployed margin 12288, `δ = 0.4883`): characteristic-zero set count `2^{143.08}/s` `[C]` (law confirmed at
`N = 128`); **given the characteristic-zero distinct count `|V| ≥ 2^{128}`, attacked at all but a `2^{−81}` fraction of admissible primes
`[P | count]` (Markov form of the height lemma, house `≤ 2^{63}`); at `r` `[D]`, no feasible certificate (ratio values).** The window
`[0.4842, 0.4883]` is conditional on Conjectures A and B (lower end), on no new row mechanism, and on the `(256, 3)` count (upper end); none
of its endpoints is asserted by a harness. `a^* = 8193` stands only until the `(64, 32, 3)` exact distinct count (lane X) and the Klein law at
`N = 128` are in.

**Conjectures named:** A (`A_pos`: positive-dimensional torsion cosets of the incidence variety are of pair/coset type — attack by the
Newton-polytope form of the torsion-coset criterion; `A_spor′`: maximal cosets of small dimension number `2^{o(N)}` — only an exhaustive count
can refute, the six seven-sets of fold-clock §82.3 are the known instances); B (excess zeros `≤ √|X|` outside explicit `E`), B′
(multiplicativity on orbit families), G (sporadic part of the induction run over `F_p` with the gap base certified by `λ₁`).

**Pending at the end of the session (lane scratch dirs under the session scratchpad `…/f1c64680-…/scratchpad/lanes/`, logs persist; the lane
agents do not):** lane T — Conjecture A refutation test at `N = 16, 32` (monomial, sparse-Plücker, random lines; hyperplane maximum at `N = 16`,
`a = 2`), `N = 32` enumeration > 2 h; lane C — Conjecture B across all primes `≡ 1 (mod 16)` up to `2·10^6`, B′ factorisation, the parametric
antipodal-pair family `f₂(N, ρ)`; lane X — exact distinct count at `(64, 32, 3)` (sort-based, `≈ 1.5·10^9` values); lane G — span of κ-symmetric
locator images = κ-palindromic space at `N = 16, 32`; Flanders conclusion on the Klein line. Peer f8's lanes: K (done), L (Newton-polytope test
of `A_pos` at `N = 16` incl. the exotic seven-sets, relation lattice of zero sets), B (sharing estimate at `N = 128`).

**Next actions, in order:** (1) read lane X's count; restate `(256, 3)` and the window accordingly; (2) fold in T, C, G, L results; (3) bank the
height lemma and `E_fam`, `E_lin` with a harness (reviewed, fixes listed by lane R: `E_all` vs `E(g₀)`, PNT `[D]`, `≥ 8` finite inputs), the list
version of `\lemPullback`, the DKT row once the PDF is in `refs/`; (4) `terminal-lean`: add the agreement-131 arm (cell `(256, 3)`), T4 is refuted by
the `(256, 2)` attack; (5) A2 for `H = μ_M ⋊ ⟨reflection⟩`; the frozen-factor lemma; then `A_pos` by the Newton-polytope criterion and `A_spor′` by
exhaustive count at `N = 32`. Rules in force: parametric, instance only in a final section; general first (any linear code → MDS → RS →
char 0 → all primes outside `E` → instance); standard terms only; no subfamily censuses as arguments; reviewer and harness gates on everything
including the orchestrator's own lemmas (three were wrong today). **The prize is not proved.**

## 2026-10-20 (later) — the list follows MCA one rung later (round note §175, harness o026uj; o026ug and o026uh on main are other harnesses; next free letter o026uk)

**`[X]` the note below's "R536 `[X]`" and `[C]` 4114.** Product words attack the list through rung `a^*_{MCA} − 2` at every rate (`8191`; `4095` at 1/16), with lists `≥ 2^{129.98}`; the list answer is `a^*_{MCA} − 1` given CA safety of `RS[n/2−1]` at `a^*_{MCA}`. There is no separate list problem: it is (RB) for the neighbouring dimension. O6 stays closed in the prize range. The prize is not proved.

## 2026-10-20 — the list challenge at 8193 (round note §174, harness o026ui)

**O6 closed in the prize range:** for `ε^{*2}|𝔽| < 1` (`|𝔽| < 2^{256}` at `ε^* = 2^{−128}`) a random projection reduces every interleaving degree `m` to `m = 1`. **R536 `[X]` at 8193:** the list does not follow MCA one rung later — counting attacks the list at every rung `≤ 4113` (BLS12-381, rate ½), the two-term bracket does not transfer (the list pays the certificate), and list safety at rung `a` ⟸ CA safety of `RS[n/2−1]` at `a+1`. The list answer is rung `∈ [4114, 8192]` given that, `[C]` `4114`. **Next action for the list:** a list bound for smooth RS between the counting threshold `4114` and `8191`, or a structured word beating the count there. The prize is not proved.
## 2026-10-20 framework §403 (o026uh): the level-256 window minor is 2^37-2^79, not 2^117 [X on §376.4/§367]; Euclidean repulsion and short-basis progressions give nothing; next free letter o026ui

Exact samples on every stratum of 126-subsets of mu_256: records 2^19-2^28 (not the CLT 2^57), minor medians 2^42-2^55 in the bulk, max 2^79;
checked against the complex embeddings. Accidents at one prime ideal are p^{1/phi}-separated (about 4-11), but the family is sparse at that
scale in every stratum but the exact zero one (expected neighbours < 2^-1900), and it is isotropic and Sidon-like with no short-basis
progression, so neither separation nor spreading modulo r saves anything. The prize is not proved.

## 2026-10-20 peel note §13 (o026ug): the base-locus statement (§12.3, item 3 of §12.5) is a characteristic-zero content statement; next free letter o026uh

An integer form vanishing on all secant flats in characteristic zero vanishes on them modulo every prime, so the monomial line leaves `Bs_p`
whenever `p` does not divide its restriction content `c_L(D)`, a char-0 integer (non-increasing in `D` under divisibility). Exact toys
(`N = 8, 16`; forms verified on every flat modulo the BLS12-381 scalar) have contents in `{1, 2, 3}`, all primes `≤ D`. Conjecture: `c_L(D)` is
supported on primes `≤ D` and 2, which would close item 3 at every prime above `2^{122.2}`. The toys are far from the prize regime (`c = 3`,
`h + 1 = 128`). **[X] Same day, peel §13.5:** the toys' restrictions are forced to
at most two terms by the torus, so they are no evidence for the conjecture, and `r ∤ c_L` is a field-half statement like (A2), only
weaker; item 3 stays open in the field half. The prize is not proved.

## 2026-10-17 CHECKPOINT 13 (2-adic lane, symbolic session, sole worker): framework §§363–380, harnesses o026tb–o026th; next free letter o026ti; user direction (after §379): no subfamily/stratum censuses, proofs general and elegant

**Read first:** §372 (status in rungs: proved = attack half at every prime `> 2^{249}` and Johnson safety; Johnson is `4.7`–`5.6` brackets above the answer point; field half necessary = `(E)` for every pencil + `|F| > 2^{252.4}` + `p ∤ G_{2^{128}}`; sufficient = `(E)` + accident budget), §367 (the core at the horizon: one equation `D(E) ≡ 0 mod 𝔭` on `2^{252}` `126`-subsets of `μ_{256}`, budget `2^{128} ≈ p^{1/2}`), §368 (**norm bound** `‖a‖ ≥ p^{1/φ(N')}` for `a ∈ 𝔭`: layer one closed at level `128` for every `256`-bit prime; supersedes o026sz's certificate), §379.3 (the second-moment framing: `#acc ≤ √(|S| + C)`, collisions at most `2^8 ×` random suffice) with §380.1 (the second moment has no almost-all theorem by heights; the accident count has §288's), §374.1 (`(E)` is an integer statement: the minor vanishes in `Z[ζ_N]` iff its group-ring histogram is `N/2`-periodic).

**Proved this stretch:** odd shell law `d(j) = 2^b − b` (§363); octave law and leading-order multiplicativity `e_{a+2^s} ≡ e_ae_{2^s} mod ε^{2^s+2}` (§363); the second turn is affine in the sheet set with the one-point holes as amplitudes, `e_j(E) ≡ e_j(M) − 2Σ_{c∈S₁}ζ^ce_{j−1}(M∖c) mod 4` (§366); the norm bound and its consequences (§368); the relative-norm descent `L_E·L_{σE} = L_{E_even}²·L_{E_odd²}(−X²)` (§370); layer-one accidents only at resonant primes, exact on `1 147` primes (§370, §373); the integral form of `(E)` (§374); the two-singles factorisation `(u + v)(p_np_{n−4} − p_{n−2}²)` and the `(a+b)(b+c)(c+a)` family with ratio collapse (§374, §378); the four-singles rank-three pairing (§379); the witness polynomial of plain records as a symmetric-function specialisation at `μ_N`, with `W_{2,1}` in closed form (§373).

**Measured:** first-turn entropy profile (§365, o026tc); prime-axis spectroscopy at conductor `32`: layer one lattice-driven, layers `≥ 2` Poisson with dispersion one and no resonant prime (§370, §373); the 2-part of records equidistributed over the whole Sylow subgroup (§376); Weyl sums of the minor at the random baseline on every stratum at conductor `32` (§379).

**Retracted/corrected:** §377.3's uniform Weyl conjecture (random maximum `2^{129.7} > 2^{128}`) and §378.3's stratum coherence (small-family effect) — both withdrawn in §379; §364.5's "exceptional primes are the resonant ones" is a theorem at layer one and empty above it (§373); the full binary factorisation `e_j = Πe_{2^s}` is false beyond `h = 4` (§363); heights of the minor are `2^{117}`, not `2^{122}` (§376).

**[X] §389: the minor of §§381–383 is the horizon *model* minor (positions `n, n−2`); §367's true minor is `e_{2n}e_{2n−3} − e_{2n−4}e_{2n+1}` (positions `2n, 2n−4`), whose first-turn unit is `0` at `t/2 = 2^k − 1`, and whose hypersurface also contains `μ_4`-cosets + two free singles (`D = (u+v)uv·(model minor of the pair base)`) and `μ_4`-cosets + pair `{±e}` + reflection quadruple `κ = e²` (odd `n`); at the prize these are `≈ 2^{74}`, `2^{78}`, census and margin unchanged (o026tp).** Proved after the checkpoint (§381–§383, o026ti–o026tk): the PAIRING LEMMA for the model minor — at every 2-power conductor the exact zeros of the model minor `e_ne_{n−3} − e_{n−2}e_{n−1}` on configurations of size `h − 2` are exactly the unions of antipodal pairs, via the first-turn unit law `D̄ = ē_1·(unit)` and the odd Lucas lemma `v(T_{2i+1}) > v(T_1)` (odd power sums of `y^m − 1` beyond the first cancel in Galois pairs); the exact half of the monomial pencil in the horizon model is closed, census `C(128, 63)` with distinct ratios (§351).**

**Per-prime theorem (§385, o026tm): the conjugacy lever.** A nonzero element in `K` conjugate primes has `‖a‖² ≥ p^{2K/φ}`; for the coordinate line every level of O026 §125's mod-`p` content is certified from rung `a_cert` (`39 282` BN254, `39 088` BLS12-381, `155 650` Goldilocks), so that line is safe at `δ ≤ 0.4625`/`0.4627`/`0.3516` (rate `½`) at every prime of those sizes, beyond Johnson. The lever needs conjugate window equations; the extremal pencils at the answer point have none. §386 settles that direction: the lever closes exactly the `γ`-free conjugate windows (coordinate line and its reversal); when `γ` enters the odd prescriptions it gives only fibre bounds, and middle bands (the extremal pencils) get at most one bit (`≤ 31` accidents per dilation orbit of `64`). No further per-prime handle; the productive path is `(E)` for general pencils via §384. **[X] §387: §288's `2^{−93}` covers level `256` for one fixed integer pencil (`2^{−53.5}` over all monomial pencils); levels `≥ 512` and `F_p`-pencils are outside it, so "(E) + §288 ⟹ answer point for almost every field" is withdrawn.** STARK reading (§387, o026to): proven parameters unchanged (Johnson); the attack-tight `δ*` costs `+3` queries over capacity at 256-bit fields, `+10` at BabyBear quartic (rate `½`). **[X] §393 (o026ts): for extension fields of small primes the binding attack is [CS25] Thm 3 (base-field Elias), `δ ≈ 0.4678` (KoalaBear⁶, BabyBear⁴) / `0.4844` (Goldilocks) at rate `½`, superseding §387's small-field rows; the prize is per code ([ABF26] p. 5) with the deployed stake KoalaBear⁶, where safety needs list-decoding capacity of the smooth base code (derandomisation, [ABF26] §7.6), not a per-prime field half.** **Langlands reading (§390, o026tq):** `Frob_p` is trivial on `μ_n` at the prize prime; on the Kummer cover `X ↦ X^n` the inert-fibre Frobenius is a shift (`f^p ≡ f(ωX) mod X^{n'} − c`, Guruswami–Rudra as Artin reciprocity), and shifts of order `≥ k` drive every capacity theorem while order `< k` is interleaving; at the answer rung shift windows certify only sets with `≤ 32` long arcs, so no coset union of `μ_{m≥64}` (attack, whole level-256 horizon) is reachable. A characteristic-free bound must exceed `2^{125.75}` (random model): fine for BLS12-381, needs `|F| ≳ 2^{126.68}` for BN254. Not a bypass of the field half. **Interleaved base code (§392, o026tt):** a codeword agreeing with a line on `k/m` full cosets of `μ_m` has only the line's rows, so a one-class line agrees on each coset entirely or not at all; any line's witnesses with `≥ k/m + 1` full cosets give `≤ C(n/m, k/m+1)` ratios (`2^{124.15}` at `m = 8192`), leaving `2^{124.94}` (BN254) / `2^{126.62}` (BLS12-381). **[X] The monomial pencil's level-256 statement at the answer rung is rung THREE: `125`-subsets, window of three layers at offset `4`, two minors (random `2^{−256}`), not §340.5/§367.1's one minor on `126`-subsets (that is rung `8192`); §§389/391 stand for the window-of-two minor.** [X] §390.5's BN254 conclusion: over all levels the random-model maximum is `2^{127.96}` at `p = 2^{127.96}` (top-level Elias count), so every characteristic-free bound needs `|F| ≳ 2^{129}` for both fields, and above it only the counted `2^{124.15}` remains. **Closing-proof shape (§394, o026tv):** for one-class lines the fold is exact, `B(N, r) ≤ T(N, r) + B(N/2, ⌈r/2⌉)`, telescoping to the counted base plus one pair-poor top stratum per level `N = 256 … 2^{20}` (rung `N/128 + 1`); rotations `μ_{N/64}` act freely, so each level may carry `2^{rem+1}` configurations; the one remaining lemma is **(SR)**: each window minor's fibres on the zero set of the previous ones are at most `2^c·√|Z_j|`, needed for `⌈log₂(N/126)⌉ ≤ 14` minors per level (level 256: one minor, `c ≤ 0.15` BN254 / `1.83` BLS12-381). Parallel lane: no exact rung-3 witness below 61 pairs at conductor 32. **Assembly (2026-10-18, `notes/CLOSING_PROOF_ASSEMBLY_20261018.md`, o026tx):** the attack half is CLOSED at BLS12-381 — (★′)'s exact enumeration finished 2026-09-24 (0 leaves) and was never banked; the safety half reduces by proved links (clique layer `≤ C(128,63)` for every line, Lane G G1.2) to one statement **(RB)**: non-clique bad parameters `≤ 2^{126.62}` on every line over `F_r`, known lower bound `≈ 2^{124.1}` (π-pencil twisted layer; total margin `1.74` bits), split into (L1) structure over any field, (L2) Step B in characteristic 0, (L3) the field lemma. **Conic peeling (§398, o026tz):** layer-one piercing completions of a base are the polygon points of a conic on one line — at most two over every field; the census-bearing layer's field half is now the factor-two **chord lemma** (mean ≤ 1 polygon point per projected line ⟹ twisted layer `7.18·C_1 ≤ 11.2·C_1`). **Steering allowed (§400, o026ub):** pointed 58-bases carry their census on one involution's free orbits with a fixed record point, so a pencil-free per-base cap bounds the linear-type twisted layer by `9.69·C_1` (census `≤ 2^{126.68}` at BLS12-381) modulo two finite checks at `r`; quadratic type, layers ≥ 3, (L1), (SR) open.

**Open, as sharp as it gets:** the exact half `(E)` for *general* pencils — for the one pairing `D(E) = [X^nZ^{n−2}]L_P(X)L_P(Z)(X − Z)B_U(X, Z)` (§380.2), which configurations have a balanced histogram, with distinct ratios — a finite algebraic question over `Q(ζ)`, the vanishing-sum principle its mechanism; the field half at one prime — the accident bound (sparse, §288 on average, no analytic handle) or the collision bound (dense, analytic, no average), both the individual-versus-average shape of binary Goldbach (§373–§377); no symmetry, sieve, lattice, incidence or smooth-domain property reaches it (§371, §375, §376). Do not repeat: subfamily/stratum censuses (user direction); the uniform Weyl maximum; "exceptional = resonant" above layer one; the earlier list (Theorems B/B′ as iff, top-window free row, subset-sum attack, metric/SDP, rung-complex UCT, Frobenius lifts at 2, `U₂`). The prize is not proved.

## 2026-10-17 CHECKPOINT 12 (2-adic lane, symbolic session, sole worker): framework §§352–363, harnesses o026sz (level-128 lattice, fpylll), o026ta (first-turn census), o026tb (odd law and half period); next free letter o026tc

**Read first:** §356 (the free-row pencil written out: monomial pencil times the point factor `(x^a(1+x₀x), x^{a+mℓ₀}(1+x₀x))`, rows pure combs, `γ(G) = −f_{k−s₁}/f_{k−s₂}`, census `C(127,62)`; §356.4 corrected in §357), §357 (a word with one point per coset is free on every carried family; comb-type witnesses of any pencil give `≤ C(128,63)` ratios, below the scoreboard's `1.35·C(128,62)`; the step reduced to richness), §358 (**richness theorem**, any field: no nonzero polynomial of degree `≤ n − r` in the `e`'s vanishes on all `r`-subsets of an `n`-set; the qualitative bottom statement (E) at every level and prime; the quantitative form is the field half), §360 (the pencil is a matrix pencil: regular pencils give `≤ 63` ratios per family, singular ones sweep scrolls, few-class words are singular everywhere; the only threat is accumulation over the `2^{20}` one-point families), §362–§363 (first turn on unsigned configurations: image of `e_j` is `2^{h−d(j)}`, `d = 2^{v₂(j)}` even `[P]`, `2^b − b` odd `[P]` in §363; octave law `e_{j+2^s} ≡ e_j mod ε^{2^s}`; `e_{a+2^s} ≡ e_ae_{2^s} mod ε^{2^s+2}`; the half-period enhancement is the coarseness of the middle record's digits, each top digit a function of `M mod 2^{bitlength(k+1)}`).

**Computed:** §353/o026sz — `λ₁` of the level-128 prime ideal `(p, ζ_{128} − r)`: `√7` for BabyBear and Goldilocks (explicit relations), `> 11.31` certified for BN254 scalar, BLS12-381 scalar and the control prime, BKZ-20 shortest `≈ 36.9`, Gaussian heuristic `≈ 30.5`: no resonance at level 128 for the named fields. §362/o026ta — the census at `h = 8, 16`. §363/o026tb — odd law, octave law, defect, half-period event.

**Retracted/corrected this stretch:** §356.4 ("two points ⇒ two teeth") corrected in §357; §361's "only the top reading is coarse" corrected in §362 (the middle record is as coarse as the product); the full binary factorisation `e_j = Π e_{2^s}` is false beyond `h = 4` (§363.3). Earlier do-not-repeat list stands (Theorems B/B′ as iff; top-window free row; subset-sum attack; metric/SDP; rung-complex UCT; Frobenius lifts at 2; `U₂`; subfamily censuses).

**Open, sharpest form (§367):** the field half at the horizon is one equation `D(E) ≡ 0 mod 𝔭` on the `2^{252}` `126`-subsets of `μ_{256}` with a budget of `2^{128} ≈ p^{1/2}` accidents — a square-root bound on the zero set of one polynomial on a Boolean slice, `124` bits above the random `2^{−4}`; proved on average over primes (§288), proved at layer one for BN254/BLS12-381 by the lattice (§367.5), open at the minor for any one prime. Also: the quantitative inverse theorem for hyperplanes/subspaces with many divisor points (§360.6, §361, §362.4): over `Q(ζ)` a finite statement about records of 62-subsets of 127 roots of unity, modulo `p` the field half; per-prime accidents at level 256 (random model `2^{−4}`, no tool); the second-turn (sheet) structure of the half-period and octave relations (§363.5); extension of the first-turn census to `h = 32` by sampling. The prize is not proved.

## 2026-10-17 CHECKPOINT 11 (2-adic lane, symbolic session, sole worker from §336): framework §§319–351, places §§119–135; retractions in §345 and §348; the attack side's distinctness proved by counting (§351); one lattice computation (λ₁ of the level-128 prime ideal for named fields) running; next free letter o026sz

**Read first:** §351 (free-row pencil as O026 §123(b) defines it; pencil-counting theorem: for every prime `p > 2^{249}` all but a `2^{−4}` fraction of free-row pencils have all `C(128,62)` ratios finite and distinct, so the attack half at rung 8193 needs no equidistribution and excludes no prime; "given distinctness" is discharged), then §345 (RETRACTION of §336 Theorem B and §337 B′ as "iff": a window straddling a tooth imposes `c_k = 0` and the amplitudes of the run before it; with them §338.1, §339.1's rung, §342 statements 2 and 4, and §341's scoreboard application fall), §348 (top-window lemma: at the top window the ratio is a constant; §346.2's free-row derivation retracted; every row of period `≤ ℓ₀/2` has valence `≥ 2` per class under every pencil, so rows two and below of the configuration table are never free), §350 (retracted in §351: the subset-sum ratio map has the pair-swap fibres of the `x^k` line).

**Proved this stretch (characteristic-free unless noted):** Theorem A (§336: a one-sheet configuration is a witness iff its holes lie in one coset of `μ_ℓ`); Theorem C (§337: coset union plus fewer than `ℓ₀` points is a Kronecker row, ratio fixed by the union, witness iff a rung-two minor); the polyphase descent and the double-twist law (§339); the level-256 descent and the two-singles law (§340); the invariance theorem for monomial pencils (§341); the hole calculus and `h_j(E) = e_{j mod N}(E^c)` (§345); the monomial pencil's bottom-stratum census `≈ C(64,31)` (§346.1); the valence bound for rows below the first (§348.3); the height horizon `p > 2^{N'(N'+1)/2}` ⟹ no accidents at level `N'`, conductor `≤ 16` at `2^{256}` (§349); the pencil-counting theorem (§351). 2-adic: the degenerate depth `D = ℓ − g + 1` and the leading statistic `C(n_1, D)` (§332); the zone theorem (§335); the tower of group rings (§327–§328); the Pascal structures of §§320–326, §343.

**Open, as sharp as it gets:** safety half = (E) at conductor 128 over `Q(ζ)` (which pencil quadrics vanish on `V_{128}` beyond the census; the free-row family is the known maximum) plus the per-prime accidents at level 256 and above (random model `2^{−4}` at 256, no proof; §340.5, §349.4); exact half for hull-free sets (the Prony form, §336.1); non-monomial words beyond the free-row family. The two halves are the two directions of one incidence graph between pencils and configurations (§351.4).

**Resolved/retracted items of earlier entries:** "Next actions (5) the `γ`-map on the `C(128,62)` family: sets or distinct `γ`'s" — distinct, §351.3. The margin "3.8 bits / 2^{252.2}" lines below are to be read with §351 (distinctness proved, numbers unchanged) and §345/§348 (no halving applies to the free-row census). Do not repeat: Theorems B/B′ as iff; the top-window free row; the subset-sum attack.

# Current state and next action (handoff)
## 2026-10-16 §305: the two-weight orbit bound and the third record; harness o026sy; next free letter o026sz

The far half of the smallest inverse theorem (§296(iii)) is a count. A difference of two pure-weight record products vanishes on at most
`gcd(d, N)/N` of the pair-free `t`-sets, outside the locus where both products vanish; on the extreme layers that locus is empty (§279).
At most `2^{−4}` when the class offset is not divisible by `N/8`. Equal weights remain: the zero set is a union of orbits. The third record of a
pair-free set is a `π`-unit when the size is `3` mod `4`; a zero forces both parity classes to have size at least `3` and descends to a ratio
of records, not to a smaller zero. No such zero exists at conductor `≤ 32` (`o026sy`). Framework §305, places §105. The prize is not proved.

Next: the equal-gap minor (weight-homogeneous, union of orbits), and the ratio `e₃/e₁ = unit · e₂` for two classes of size `≥ 3`.

## 2026-10-16 CHECKPOINT 10 (2-adic lane, symbolic session continued): framework §§282–318, places §§82–118, no harness; next free letter o026sz (o026sy is the parallel session's)

**Read first:** framework §318 (the proof's shape, mechanism, status, tests, do-not-repeat), then §§310, 312, 316, 317 (a turn is a degree; the
jet expansion and the two turns; the rank theorem for pair-free configurations; the first turn and degenerate digits), §§282, 290 (UCT at one
place; the carries of the DFT computed), §§307–308 (resonant primes, the critical level `2log₂p`, where the prize lives), places §§110–118.
**Proved on the page this session:** the integral DFT's torsion `⊕_{d<n}Z[ζ_d]/(n/d)` (§290); the relation complex and its three places
(§§282–284); arcs as Gaussian binomials with the π-adic Kummer theorem (§292); the graded structure of exact vanishing (§310); the exact
jet expansion of the imbalance (§312); the force kernel at layers 1–3 and its fold (§313); the digit formulas of the forces (§314); the
block self-similarity (§315); **the rank theorem for pair-free configurations** (§316); digit zero of the first turn as a criterion on the
pencil (§317); the prime-averaged budget (§288); the Weyl–Myerson limit and the replica identity (§295).
**Corrected:** (E) is a count, not a structure theorem (§286); no Frobenius lift at 2 stands (§278); `U_2` is not the lane's spectral theory
(§301); the margin is ≤ 3.6 bits at `2^{256}` and the window's lower end `2^{252.4}` (known families only).
**Open:** the degenerate-digit count of a pencil on pair-free sets (finite); the rank theorem with doubles (routine); the field half for a
given prime above `N* = 512` and for general `F_p`-pencils.
**Next:** harness o026sz testing §318's list (1)–(7). Do not repeat: Fourier on the moment cube, Frobenius lifts at 2, metric/SDP, the
rung-complex UCT, `U_2` identification, subfamily censuses. The prize is not proved.

## 2026-10-15 CHECKPOINT 9 (2-adic certificate lane, symbolic session): framework §§262–281, places note §§33–81, harness o026sx only (user asked for symbolic work; §272 is the one tested section); next free letter o026sy

**Read first (next session):** this entry; the plan entry below ("THE PROOF PLAN"); places note §§76 (the proof in digit form), 74 (carries and
positions), 64 (torsion dynamics), 81 (stabilisers); framework §§262 (reformulation), 269 (dichotomy), 274 (the cell), 279 (layer-2 theorem),
280 (two telescopes), 278 (correction). Everything in §§262–281 except §272 is `[P]` on the page or `[C]`/`[D]`, **untested by harness**; a
harness pass over the exact identities (descent §262.3, single-twist §267, general twist §268, Burnside §281, layer-2 nonvanishing §279)
at conductors 16–64 is the first thing to run when runs are allowed.

**Proved this session (on the page).** Dual-code/key-equation form: agreement = window `[t,t+g)` of `Λ_E^{rev}·ā`; bad `γ` ⟺ parallel windows;
exact `ℓ`-fold descent (periodic locator ∈ `F[Z^ℓ]`, common-`γ` sub-pencils, rungs `⌈(g−c)/ℓ⌉`); single-twist theorem (§267: a witness with one
unpaired point = periodic agreement one rung down + the link `x₀P_q = Q_q`), general twist theorem (§268: `u` links "odd window = √ even
window"), the error-value reading (§269: twists are zeros of the closure's error on one sheet, bad `γ`'s from CA events are evaluator ratios
`−Ω₁(1/y)/Ω₂(1/y)`), the dichotomy (every bad `γ` is an evaluator ratio on a jointly-good periodic set of the descended pencil at some level,
or rides a pair-free witness with twist > rung); one-class pencils never twist (§273 A); uniform Laurent census `≤ c(t,g)n^{D(f)}` (§273 C);
coset criterion via the record variety's linear defect (§273 D); Weil-kernel × cyclotomic-unit form of every Boolean layer, low layers random
given Bourgain-type equidistribution (§270); balance theorem of the prime-power polygon and corollaries (§263); layer-2 nonvanishing for
pair-free sets at every conductor (§279); the locator's octave equation and harmonicity = periodicity, with Graeffe as the operator (§§277,
278); Burnside for symmetric pencils and torsion-coset bad sets (§281); the one-rung telescope: pierced set = `g`-fold coincidence of the
residual-ratio map relative to any `k`-subset, `bad(g) = #{γ : max_{S₀}|level set| ≥ g}` (§280). Exact: Poisson on the polygon lattice with
reciprocal `Z^N + Z v_ω/p` (§266); Möbius expansion of a record with `(−2)^{|J|}` coefficients, digits = Boolean degree (§60); balance theorem.
**Tested** (§272, o026sx): no pair-free set of size ≤ 8 has a vanishing record at any layer at conductor 32; check B (scratch): full-base sheet
cube random at 16 primes `1 mod 64` below 3500, resonant or not.

**Retracted this session.** "MCA = twice a list one fold down" as a `γ` count (§265: the factor `q+1`, the `γ`-map); the SDP/metric route (dead at
the answer point, §268); the rung-complex UCT (§55); the Tor reading of single-prime orphans (§57); Buium's `δ₂` on the ramified ring and the
differential form of the count law (§278: no Frobenius lift on `Z₂[ζ_{2^K}]`); the Goldilocks alarm of §53 reduced to a constant-factor
expectation (§55); the pencil-parity labels of §§264–265 (§269: "even word" there means odd frequencies).

**The final form (§76).** One vector per configuration, the imbalance `Δ` of its window strings. (E) balanced ⟹ periodic up to bounded twists
(Freiman step on subset-sum histograms, §273); (F) unbalanced imbalances equidistribute at the base `ω` (new carries of base `ω` are long,
§74). (E)+(F) ⟹ the answer point. Both are top-level, twist > rung, statements; the fold telescopes everything else (§280).

**Next actions.** (1) Harness o026sy: the identities above at conductors 16–64 (exact, minutes). (2) Census of relation lattices with record
defect `≥ g` at conductors 32–64 (does any non-periodic lattice reach it?). (3) The (EQ) citation (Bourgain, sparse odd polynomials on
`μ_{2^K}`). (4) The perturbation test of the inverse theorem: how fast the pair-free count of a sparse pencil collapses under a dense
perturbation at small `p`. (5) The `γ`-map on the `C(128,62)` family: sets or distinct `γ`'s. [2026-10-17: answered, distinct for all but 1/16 of free-row pencils at every p > 2^249, framework §351.3] (6) Goldilocks: exact structured census at levels 16, 64.

**Do not repeat.** Metric/SDP bounds; rung-complex UCT; Frobenius lifts on the ramified ring; single-configuration inductions between 2 and
`p` (finite modules split, §57); sub-family censuses; mixing the regimes twist ≤ rung (descends) and twist > rung (does not).

## 2026-10-15 THE PROOF PLAN (after framework §§262–273, places §§33–60): six steps, two done, one reduced, one open

**Target.** Attack half: exact over `Z[ζ]` (§116), done. Safety half at the answer point: for every pencil and every prime of the range,
`#bad γ ≤ 2^{−128}|F|` at `δ ≤ δ*`, where `δ*` is where the periodic-plus-single-point census crosses `2^{−128}|F|` (rung 8193 at rate ½ near `2^{256}`).

0. **Reformulation** `[P]` (§262): bad `γ` = pierced set = torsion locator in the window kernel; only the torsion of the locator matters.
1. **Descent and dichotomy** `[P]` (§§262–271): every bad `γ` is (B) an evaluator ratio at a jointly-good periodic set of the descended pencil at
   some level, counted by interleaved lists down the tower times `t`, or (C) carried by a pair-free witness (twist > rung). One-class pencils
   have no twists at all (§273 A).
2. **Exact half (the structured part over `Z[ζ]`)** `[P ⇐ Freiman step]` (§273): census `≤ c(t,g)·n^{D(f)}` by uniform Laurent; a torsion coset
   is pierced iff the window functionals kill the record variety's hull, whose codimension is the number of Lam–Leung cancellations in the
   subset-sum histogram of the exponent vectors. **Missing:** (2a) *large defect ⟹ periodic sublattice* (additive combinatorics over `Z^D` with
   signs, Freiman/BSG), (2b) the product count on periodic cosets in general (KKH for coordinate lines, §116; general periodic cosets open).
   First move: census of relation lattices with defect `≥ g` at conductors 32–64, to see whether any non-periodic lattice reaches the defect.
3. **Field half, sparse pencils and low layers** `[P ⇐ (EQ)]` (§270): Weil kernel times cyclotomic unit; random to `p^{−δ}` given Bourgain-type
   equidistribution of odd sparse polynomials on `μ_n`. **Missing:** the exact citation and hypotheses of (EQ) for exponents `1, 3, …` on `μ_{2^K}`,
   and the passage from single layers to the window functionals of a sparse syndrome (finitely many records per functional: same argument).
4. **Field half, dense pencils, pair-free witnesses** `[C]` — **the open problem.** Random pencils are safe by counting (expected witnesses
   `p^{2m}C(n,t)p^{1−g} ≪ p^{2m}`), sparse pencils by 3; the worst case needs an **inverse theorem**: a pencil with `≥ 2^{127}` pair-free witnesses has
   a large spectral component on one frequency class (is nearly sparse). Shape of a proof: the pair-free count as a uniformity-type functional of
   the syndrome; large value ⟹ correlation with a structured pencil ⟹ descent. Test first: how fast the pair-free count of a sparse pencil
   collapses to random under a dense perturbation at small `p` (if immediately, the dichotomy is sharp and an inverse theorem is plausible).
   Fallback, weaker but valuable: the prize for all pencils outside an explicit sparse family, plus random pencils.
5. **Named primes** `[T]` (§§55, 272): lattice-generic at every 2-power level by the Gaussian heuristic; the field half as a theorem over
   `Z[ζ][1/R]` with a finite census at the resonant primes `R` (§59); checks A and B show no full-base resonance and constant-factor small-support excess.
6. **Certificate.** Attack half and the structured census at the bottom level are finite computations over `Z[ζ]` (Lean-certifiable); steps 3 and
   5 cite Bourgain; step 4 is the part that is a theorem still to be found.

**The cell (§274):** one fold gives `bad(n) ≤ bad₂(h) + Σ_{J(h)} #(evaluator ratios) + pf(n)` at every place; the field half is exactly the accidental members of `J(h)` (A1, dominated) and of `pf(n)` (A2 = (Twist)); the exact half is the Freiman step.

**Correction (§278):** no Frobenius lift on `Z₂[ζ_{2^K}]`, Buium δ₂ withdrawn; Graeffe on configurations is the operator. Do not repeat: treating the fold as a ring endomorphism of the coefficient ring.

**What to do first:** (2a) census at 32–64; the (EQ) citation; the perturbation test of step 4. Do-not-repeat: metric/SDP bounds (dead at the answer
point, §268); the rung-complex UCT (§55); single-configuration inductions between 2 and `p` (§57). Next free letter o026sy.


## 2026-10-15 §262 (symbolic only, no harness): the prize in one chain, the ℓ-fold descent in the key-equation basis, and the one lemma left

§272 (two checks: exact rigidity of small pair-free sets, harness o026sx; full-base sheet cube random at 16 primes) and §§264–271, 273 (fold descent, single-twist and general twist theorems, dichotomy, Weil-kernel low layers, exact half theorems A, C, D) banked later the same day with places note §§33–58; next free letter o026sy. §263 (balance theorem of the prime-power polygon, chords to a sub-polygon, dual weights as chords, places §34; geometric, [P]) added the same day. Framework §262 and places note §33, written without running anything (user's instruction). Proved on the page: agreement on `S` = the
window `[t, t+g)` of `Λ_E^{rev}·ā` (dual-code form, `h_r(S) = (−1)^r e_r(E)`); bad `γ` ⟺ parallel windows, so `ε_mca|F| ≤ B(n,k,g)` = the
max number of pierced `t`-sets (torsion secant planes met by a line); the exact `ℓ`-fold descent for every `ℓ | n` (periodic locator = a
polynomial in `Z^ℓ`; periodic `S` pierces at `n` ⟺ its fold pierces the `ℓ` folded sub-pencils at `n/ℓ` with one common `γ`, rungs
`g_c = ⌈(g−c)/ℓ⌉`); the twist decomposition `E = P ⊔ U` with the twisted syndromes `Λ_U^{rev}ā` and shifted sub-windows; the attack half as
the eigen-pencils of the shift (one live sub-pencil, void common-`γ`), with the Burnside reading (MCA count = orbits, lists = orbit size).
Left: **(Twist)** `[C]`, the quantitative form of (S1-rec) with the single-point twists kept — pair-free parts of size `≥ 2` cost more
conditions than they free, up to the random term `C(n,t)p^{1−g}`. (Twist) at every level ⟹ the answer point is where the periodic-plus-one-
point census crosses `2^{−128}|F|` (rung 8193 at rate ½ for `|F| ∈ [2^{252.2}, 2^{256})`, margin 3.8 bits [distinctness of the census's γ's proved 2026-10-17, framework §351], so no polynomial loss per level is
affordable). Over `C` (Twist) is Manin–Mumford for the explicit rank-one determinantal variety in `G_m^t` (Laurent: torsion cosets of the
shift subtori = the periodic families; no effective form known at this size); at `p` it is equidistribution of `⟨ζ_n⟩` in `g − 1` conditions
below `√p`, open for generic `p`, false at named primes. Not a proof. Next free harness letter still **o026sx**. The prize is not proved.

## 2026-10-15 CHECKPOINT 8 (2-adic certificate lane): framework §§254–261, harnesses o026sp–o026sw, places note §§24–32; next free letter o026sx

**Read first (next session):** `notes/PLACES_AND_TRANSFORMS_20261014.md` §§24–32 (the intuition), framework §§254–261 (the claims with tags), this entry.
Conventions: bank each result as a numbered framework section before the footer marker `*Status: framework. Theorems A, B, C…`, a places-note section
appended at the end, a harness `experiments/o026XX_<name>.py` whose asserts encode the numbers, gated commit (`bash -e -c "git pull … && python3 harness
> /dev/null && git add … && git commit -F msg && git pull … && git push"`), never force-push, no model names, end with "The prize is not proved."
User wants: intuition and signature moves, symbolic derivations, no sub-family censuses, test a theory before proving it, background jobs.

**The signature move.** Square the roots: `E_T(X)E_T(−X) = E_{T²}(X²)` (Graeffe = FRI = Frobenius = the tower identity), and its Galois form
`Σ_i(−1)^i e_i(T)e_i(T^{−1}) = ±ω̄ e_{n/2}(T²)`, read at 2 (count + Gibbs corrections), ∞ (`N(e_j) = 2^{h/2}N⁺(Σ)`), `p` (orphan ⟺ corrections = −count).

**Proved this round.** Rigid fold `V = [0,h)∖{0,h/2}`: one norm for all sections; half-turn lemma `e_m ≡ [m even] mod π^{h/2}` (sharp);
`|e_j|² = 2Σ_{i<j}(−1)^i|e_i|²`; content ≤ 2 at conductor 128 at every layer by exact certificate; jet recursion (half-turn digit = parity of the
pair count `c_n`); forces = Dirichlet kernels; **count law** `v(e_j) = (h + v(K + C))/2`, `K` = alternating count of unit layers of the fold (`h/4`
on the rigid fold), ceiling `(k−1)h/2`, `(k−a)h/2` on the `2^a`-torsion family; fibre averages = fold invariants; orphan count mod `p` = Fermat
moment (Hasse–Witt shape); `e_j(T) = (−1)^j h_j(D∖T)`; middle-layer residue balance `h_j(E) = 2Σ_{one sheet}Res x^{e/2−1}/Λ_E`; free layer at `p`
= cyclotomic unit of the odd field `K_m`, exact orphan count `(2^N + N·Tr u)/p`; layer 2 at `p` = Gauss sum (`p^{−1/2}`); low layers `j ≤ |V|/log p`
equidistributed by the moment-curve walk (orphan locus is a graph, `p^{j−1}` points) given subgroup non-concentration.

**Retracted.** The ceiling conjecture / `(K1⁺⁺)` as `8 ∤ e_j` / "third turn bounded" (content THREE at 256: 32 periodic sections, `v = 3h`);
"max `v = 5h/2` at every conductor" (it is `(k−1)h/2`); degree-2 certificate at 256 (trivial solution); "one-sheet = non-pair-free"; "cusps create lists".

**Open, in order.** (1) The tie: can the corrections `C` cancel the count `K` exactly (`v(C) = v(K)`)? If never, the count law is a theorem.
(2) The pair-free regime `e ≥ h` at `p`: the residue balance with `h` terms per sheet; the Gaussian heuristic for pair-free points of the polygon
lattice `L_ω ⊃ I = (x^{N/2}+1)` at the Weil scale. (3) General MCA at `2^{−128}` for a generic prime contains the equidistribution of `⟨2⟩` mod `p`
below `√p` (open; Bourgain gives `p^{−δ}` only). (4) Named prime: the radix lattice's short Boolean vectors = the defining relation of `p = Φ_n(x)`
(finite, certifiable by enumeration in the relation's window); extend from the radix block to the 16 cosets of `μ_{2^{28}}` in BLS `r`.
(5) The `2^k`-order Gauss-sum phases = the fold tower read inside `Q(ζ_p)` (Gauss: `k = 1`, Matthews: `k = 2`, open beyond).

**Next actions (concrete).** (a) Prove or refute the tie: expand `C` for periodic sections of the rigid fold symbolically (odd spectrum
`δ_u = 2Σ_aζ^{au}/(1−ζ^{8u})`, Basel-weighted self-convolution) and show `v(C) > (k−2)h` for all of them. (b) Write the moment-curve theorem
with Bourgain's subgroup estimate cited precisely. (c) Toy named-prime certificate: `p = Φ₁₂(x)` with small sparse `x`, enumerate the Boolean
vectors of the radix lattice in the relation's window, confirm they are generated by the relation. (d) Conductor 256 middle layer: find a
content-three section outside the mod-8-periodic family (or prove none) — the Brown/Z4 Gauss-sum formula `#content-3 = 4^{−B}Σ_c G(Q̃_c)`.

**Do not repeat.** Sub-family censuses; the degree-2 certificate with the constant as an unknown; "Boolean vectors of the radix lattice are all
structured" (false when `3^d ≫ p`: small support only); cusp values of pencils; claiming `5h/2` beyond conductor 128; mixing the regimes
`e ≪ h` (middle-layer orphans all exact) and `e ≥ h` (pair-free, random counts).

**Harness letters used:** o026sp (square roots of zero), sq (Galois move + layer scan), sr (count ceiling, content three), ss (count law in
general, trace), st (fibre moments, complement, deficit 12), su (sheet-twisted alternant), sv (layer-2 Gauss sum, toy radix lattice), sw (odd-field
unit, exact orphan count, pencil sweep). Commits 27fddf06, 665fa788, 3e1d22f5, fc407cad, 6caf3659, 545d5b74, b040e9ef, 5b7dcb7e.

## The whole thing in six lines

1. **The prize** (`LANDING.md` §1.1): for `RS[𝔽, μ_n, k]` on a smooth domain, rate `ρ ∈ {½, ¼, ⅛, 1/16}`,
   `ε* = 2^{−128}`, determine the largest `δ*` with `ε_mca ≤ ε*` **and** prove `ε_mca > ε*` above it. Two-sided; exact.
2. **Safety(3) is proved over `ℤ`** for every prime power (O026 §§79, 86; `THE_GEOMETRIC_PROOF.md`,
   `THE_BAND_THEOREM.md`): a fold-injective set never has a silent triple record. Three places, five steps. O1 is closed.
3. **The answer point moved one bracket** (O026 §115): the two-term line `x^{k+M} − x^{n−M}`, `x^k` is pierced by every
   `μ_M`-periodic set with one sign condition, census `3^{n/2M}/(n/M)`; at the menu it attacks rung 8192, so
   **`a* = 2^{s*}+1 = 8193`, `δ* = 0.49219`** at rate ½, not THE_PROOF §9's `4097`. Exact over `ℤ[ζ]` (§116 Galois shells).
4. **The periodic side of O2 is closed** (§116): the lines pierced by every `μ_M`-periodic set form a `(2M+1−a)`-dimensional
   space, empty beyond rung `2M`, with the two-term line the only census-bearing direction. No line of any shape moves the bracket
   on periodic sets. Ground truth for **every** line at conductor 16 over `𝔽_97`, `𝔽_113`, rates ½ and ¼ (§118): the periodic
   family is extremal, the residue `≤ 3`.
5. **What remains of the safety half** is one conjecture over `ℤ[ζ]` plus two residues mod `p`: **(O2ℤ)** the gap theorem for
   augmented multisets (§117(d)), reduced for coordinate lines to (L1) classify sets with one silent record and (L2) count them by
   `N^{O(1)}3^{N/4}` (§119); **(O2𝔭)** the per-line residue; **(O3)** cleanness of `(p, ζ_256 − g)`, one computation of cost
   `≈ 2^{84}` (§108). The attack half at the corrected point is `[P mod ★]`, ★ = distinctness at the same prime ideal.
6. **Pencils (§123).** The prize quantifies over pairs; §§109–122 treated second word `x^k` only. Free-row pencils realize every
   pierced set as a distinct bad `γ` (census = family size `C(N, r)`, fibre one). At the menu: rungs `4097…8191` attacked by `≈ 2^{254}`,
   rung `8192` by `2^{195}`, rung `8193` has census `C(128,62) ≈ 2^{124.2}`. **The answer point `8193` stands with 3.8 bits of margin,
   not 33; the safety proof must be exact and fibre-free** [fibre one proved by counting the forms, 2026-10-17, framework §351] (the corpus's own accounting, `keystone_must_be_exact`).
7. **TIV in hand (§125).** The even/odd descent is exact mod `p`: the coordinate line's pierced sets are chains of pair-free defects
   with prescribed odd power sums over a free base, and the prime enters only as "no ternary vector in the intersection of
   `⌊a/2^{k+1}⌋` conjugate primes at conductor `n/2^k`", one statement per level, all of density `0.79` and weight floor `16`. The
   corpus's O3/K3 is the last level (conductor 256), the least clean and the only computable one; the higher levels are unlisted.
   With ★ at the base the attack at 8192 is closed; (S1) is field-independent and remains the whole of O2.
8. **The pencil descent (§126).** A rung-`a` pencil on a set is two twisted rung-`a/2` pencils on its pair-base sharing the
   certificate, the twist being the pair-free part through `A_U(1/Y), B_U(1/Y)`; after `⌈log₂ a⌉` levels, `2^s` base pencils at rung
   `≤ 2` with one certificate. (S1) is the recursion **(S1-rec): a nonempty pair-free twist costs more than it buys, at every level.**
9. **The four tools on (S1-rec) (§127).** Records are the Fourier coefficients of the chord product; the energy tool decides
   three records from each end of a pair-free set and stops at `j = 4`, where additive energy enters; Kummer holds on every row.
   The twist's price in the descent is the additive energy of the pair-free part. The missing inequality: pair-free sets of a
   given additive-energy profile against the base sets that profile admits.
10. **The overlap (§128).** Every line is a coordinate line on the set augmented by the line's transformed roots: one configuration
    in the multiplicative group, folding by squaring; pairs are symmetry, unpaired points are twist, the origin is the free row.
    Aligned defects complete the line's cyclotomic roots into orbits and are at most `2^{#partial orbits}`; the keystone is symmetry
    from lacunarity for one configuration with a fixed part, up to a bounded exception count.
11. **The places of the descent (§129).** Every determinant of the descent is a 2-unit (`\mathrm{Res}_Y(A_U,B_U) = ε·Π_{i<j}(u_i+u_j)`,
    the Vandermonde on the polygon): the prime enters only through values. The odd frequencies of a set are its twist's alone, the even
    ones its fold's; over `ℤ[ζ]` a nonempty pair-free twist has no vanishing odd frequency, so the twist condition of (S1-rec) has no
    archimedean shadow. The norm transfer (§100) cleans a level iff `|U_k|^{φ(n_k)} < p` — true at no level of the prize's tower.
12. **The twist condition, directly (§130).** TIV at level `k` is a negacyclic Reed–Solomon code of length `N_k/2` over `𝔽_p` with
    `⌊h_k/2⌋` consecutive zeros having no ternary codeword; the BCH floor `⌊h_k/2⌋+1` and the Minkowski floor `16` (§125(d); corrects
    §129(c)) are the only unconditional bounds, and the BCH bound is the only uncertainty principle at the finite place. The odd shell of
    a set is a degree drop of its Wronskian with its mirror: `\mathrm{Wr}(V_U(X),V_U(−X)) = −2V_UV_U(−X)Σ_{m\ \mathrm{odd}}p_m(U)X^{−m−1}`;
    on the shadow, `D_S \mid F^2 − YD_S'^2` with `\deg F ≤ u−1−h`.
13. **The fibre theorem (§131).** On a line through `x^k` with word `F` of degree `d` (§109's conventions), pierced ⟺
    `Ẽ_T ≡ L/F^{rev} \pmod{Z^d}` with `\deg L ≤ d−a`; pierced sets with the same low records `e_1..e_{d−a}` differ by whole cosets of the
    subgroup of order `M_d` (least power of two `≥ d`); the certificate is constant on such a class unless `d = 2^j`. Words of degree
    `≤ a` have census `≤ 1` (or `≤ 2^{n/d}` at `d = 2^j`), with any roots. O2 for the star is the count of classes in a Padé subspace.
14. **Alternatives to counting (§132).** Two sets pierced by one word of degree `d` are `a`-separated or within `d−a`; close pairs share
    a core pierced at rung `a+s`, and every `t`-set through the core is pierced at rung `a` with the same certificate, so the census is an
    `a`-separated system of cores. The pierced sets are the torsion points of the gap variety `X_{F,a} ⊂ 𝔾_m^t`; Laurent's theorem gives
    "finitely many torsion cosets of subtori", the periodic classes being the top ones — the keystone as a classification. Sperner, the
    polynomial method (Johnson radius) and code bounds do not reach.
15. **The free points (§133).** On a line through `x^k` with word of degree `d = a+r`, pierced ⟺ `p_m(T) = p_m(G) + p_m(Y)` for
    `m ≤ d−1`, `Y` a configuration of at most `r` free complex points (the roots of `Ẽ_TF^{rev} \bmod Z^d`): the middle gap is a bottom gap of
    the set augmented by the word's fixed part and diminished by `Y`; the certificate is the first discrepancy `p_d(T)+p_d(R̂)−p_d(Y)`.
    Free points on the polygon force periodicity up to the parts; the fold gives `2y_ey_o = −p_2(G)_o` for one free point.
16. **The free points are Galois-equivariant (§134).** For a cyclotomic word of degree `a+r`, `p_m(σ̃_cY) = p_m(Y^c)` for `cm ≤ d−1`;
    if `r(r+1) ≤ d−1` the free points are polygon points, `1_T + 1_{R̂} − 1_Y` is `μ_{M_d}`-periodic, and census `≤ Σ_{j≤r}C(n+1,j)` — the
    first unconditional O2ℤ theorem off the coordinate strata (`r ≤ 7` under budget, structure to `r ≤ 90` at the prize). General `r`:
    PTE rigidity of `σ̃_cY` vs `Y^c` to order `(d−1)/c`. At odd rungs the coordinate word's certificate is `∓e_a(U)`, the twist alone.
17. **Galois–norm compatibility (§135).** The keystone for the star is the subgroup (GN): `σ_c(L)(Z^c) ≡ N_c(L)` mod `Z^{a+r}`; its
    untruncated polynomial members are polygon-type. The free points' power sums are Galois-generated by the 2-power ones; their pair-free
    part is the class multiset of `p_1(T⊎R̂)` when `d ≥ 2r+2w` (recursive, capped at `r ≤ a`); top-supported cyclotomic words are closed
    (census `≤ 3^{64}` at the prize). **The dangerous regime is long words, `r ≈ t`**, where the statement is (BAL`_j`): antipodal
    balancing of `a−1` consecutive middle subset-sum distributions of `T⊎R̂` — one convolution condition per residue class mod `M`.
18. **The block theorem (§136).** For a word on residue class `0` mod `M` at rung `M+1`, with `P` the full-coset part and `U` the rest:
    pierced ⟺ the block matrix of `E_U` kills `(g(1), g(2), …)`, `g(s) = Σ_qf_q\,e_{(q−s)M}(P)`; the certificate is `g(0) + Σ_{j≥1}e_{jM}(U)g(j)`.
    Twists with `δ < M` are free and invisible; block-independent twists are invisible and cost the base one condition per block; only
    self-pierced twists (blocks dependent ⟺ `U` pierced by a decimated word at the same rung) move the certificate. **Census
    `≤ 2^{n/M} + R_{sp}(F)` over every field; the field enters only through `R_{sp}`.** A self-pierced twist with one dependent block pair
    contains a coset, so self-pierced twists have `≥ 2M` points.
19. **Self-pierced sets (§137).** A coset-free `U` is self-pierced iff a polynomial `g̃(X) + X^{|S|−1}Γ(X^M)` (`\deg g̃ ≤ |S|−M−1`,
    `0 ≠ Γ`, `\deg Γ ≤ q`) vanishes on the set `S` of points `U` lacks from the cosets it meets (via `E_U = D(X^M)/E_S` and the explicit
    Vandermonde kernel). Never self-pierced: cosets minus `≤ M` points in total, and any `U` with `q = 1` — over every field. The general
    case (Claim A) has codimension `M−q−1`; self-pierced twists at the prize need `≥ 2M` points and `> M` missing points.
20. **The self-pierced twists are the finer layer (§138).** `[X]` §137(c): a union of `k ≥ 4` half-cosets in distinct `μ_M`-cosets is
    coset-free and self-pierced. `𝐔 = X·\mathrm{diag}(β')ΨVT`; self-pierced ⟺ a label Reed–Solomon codeword lifted to the missing set lies
    in the dual GRS code with `M` checks. Such twists collapse the window to two conditions and move the certificate; `T` is
    `μ_{M/2}`-periodic, so `R_{sp}` contains the finer layers under `2^r` conditions (layer squares per level). The two conditions are
    §126's twisted base pencil with the half-coset labels `c ⊂ μ_{2N}` as the pair-free twist: **(S1-rec) at the base conductor**, explicit
    identities in `ℤ[ζ_{256}]` at the prize. Open: (A1′) self-pierced ⟹ finer-aligned up to `f(q)` points; and the base-conductor count.
21. **The finer layer closes over the ring (§139).** For the class-`0` two-term line through `x^k` at rung `M+1`, a pierced
    `T = \mathrm{lift}_{M/2}(T'')∖\{x\}` descends to `T'' ⊆ μ_{2N}` with `e_{s''−1}(T'') = −εe_1(T'')`, `c_x^2 − e_1(T'')c_x − επ_{T''} = 0`,
    certificate `e_2(T'') + επ_{T''}`; Lam–Leung forces the pair-free part to be reflection-symmetric and then `≤ 2` points: all certificates
    are functions of the pair part, the `≥ 4` half-coset twists contribute nothing, census `≤ 2^{125}` over `ℤ[ζ]`. §123's actual
    free-row pencils (two decimated words) reduce, for sets containing the defect, to one quadratic identity `a_1b_2 = a_2b_1` (open);
    sets not containing the defect are the unaligned tail.
22. **The census-bearing pencil, reduced (§140).** For §123's free-row pencils and sets containing the defect: small twists pierce iff the
    base does and the attacker's first `δ` top coefficients vanish, and are invisible; half-coset twists pierce iff the 2-plane
    `\mathrm{span}\{W̃A_c, W̃B_c\}` (even/odd parts of the twisted base locator) is Plücker-incident to the attacker's plane
    `\mathrm{span}\{φ^{(1)}, φ^{(2)}\}`, certificate `−⟨W̃A_c,φ^{(1)}⟩/⟨W̃A_c,φ^{(2)}⟩`. **Remaining for safety at 8193:** the incidence bound
    at conductor 256 (field-side, K3-type: no attacker plane meets more than `2^{128} − |𝒫_F|` of the family's planes), the sets `T ⊉ D`,
    the deeper levels, (A1′); and ★ for the attack.
23. **The Plücker coordinates of the descended set (§141).** For monomial free-row pencils `(e_{j_1}, e_{j_2})`, half-coset twists pierce
    iff `ω_{j_1j_2}(T'') = e_{2j_1}e_{2j_2+1} − e_{2j_2}e_{2j_1+1}` vanishes on the descended set `T'' ⊆ μ_{256}`, certificate
    `−\bar e_{2j_1}/\bar e_{2j_2}`. `ω_{0j'}(T'') = e_{2j'+1}(T'' ⊎ \{−e_1(T'')\})`; `ω_{01} = −(p_3 − p_1^3)/3`, so its vanishing forces
    `σ_3(e_1) = e_1^3`, `e_1(T'')` a root of unity, and the even size of the pair-free part forbids it: **the `(e_0,e_1)` pencil has no
    twisted certificates in characteristic 0.** Other minors: open (an equivariant relation among power sums is needed).
24. **One free point, two silent records (§142).** Augmentation lemma: `ω_{jj'}(S) = 0` ⟺ two silent even records of `S` or two silent odd
    records of `S ⊎ \{y\}`. For every free-row pencil (any attacker functionals), a half-coset twist pierces iff `E − yO = O_{T''⊎\{y\}}` lies in
    the codimension-2 kernel `K_φ` for some `y ∈ ℙ^1`: §133's free points with one point and a two-position window. The minor identities are
    relations among the tower generators `x_a = p_{2^a}(T'')` and their dilation conjugates, single-generator only for `(0,1)`. Structured
    attacker strategies are bigger defects or correlated lines; pair-free subconfigurations cannot be forced. **(IB)** (no codimension-2
    kernel meets more than `2^{128} − C(128,62)` twisted planes with distinct certificates) is the field-side residue, at conductor 256,
    self-similar under further descent.
25. **The unaligned sets (§143).** A set `T ⊉ D` missing `m` defect points is pierced iff `T ∪ D_0` is pierced at rung `M+1−m` by the same
    `γ` and the part of `V_PF_γ` above the window vanishes at every missing point (Vandermonde evaluation rows). Small non-gapped twists
    force `ℓ_γ(W) = 0` and restricted-block-independent twists force all `g_γ(κ) = 0`: the certificate is an aligned set's, the twist is
    arbitrary (§132's core). **Unaligned sets add no certificate** except through gapped small twists (records silent on `[m+i_0−M, i_0]`,
    `m > M/2`) and restricted self-pierced twists, both overdetermined coincidences of (IB) type.
26. **The deeper levels and the polyphase form of self-piercing (§144).** A level-`k` twist pierces iff the `2^k`-plane of residue parts of
    its descended locator lies in one hyperplane `\ker φ^γ` (codimension `2^k − 1`); the monomial `(0,1)` pencil at level `k` is
    `V^{rev} ≡ (\text{low})(1 + e_{2^k}Z^{2^k})` mod `Z^{2^{k+1}}`: `2^k − 1` free points plus a `μ_{2^k}`-symmetric part (level 2 open: three
    relations among `p_1, p_2` and conjugates). A twist is self-pierced iff its polyphase matrix has rank `≤ q` iff `V_U\tilde G(X^M)` has a
    full-block record gap; `\deg \tilde G = 1` is impossible; unions of `2^kq` sub-cosets are self-pierced whenever `q ≥ 2^k`. (A1′) = the rank
    statement, open.
27. **The field statement, isolated (§145).** (IB): fewer than `2^{128} − C(128,62) ≈ 2^{127.9}` members `H_γ` of the attacker's pencil of
    hyperplanes through `K_φ ⊂ 𝔽_p^{63}` contain the even/odd plane of a twisted 124-subset of `μ_{256}` — equivalently the decimated word is
    pierced at rung 2 at conductor 256 (the descent stops where the twist equals the modulus). `2^{251.5}` twisted sets, `≈ 122` designable
    incidences, `≈ 2^{−3.5}` expected accidents, margin `2^{131}` in the count; no symbolic tool reaches it (no Galois over `𝔽_p`, the incidence is a
    determinant, the family is sparse, the shape is TIV's). Complete list of non-symbolic obligations: (IB) at every level, the §143
    coincidence families, (A1′)'s accidents, ★.
28. **The quadratic pencils force twists (§146).** `[X]` on §142(d): pair-free twists *can* be forced. `|c| = 2`: the even/odd plane is
    `W̃_S⟨1, Y⟩`, one certificate per pair part, `≤ C(128,61)` unconditionally. For `K_φ = q·𝔽[Y]_{≤60}` (`q` quadratic) the incidence form is
    multiplicative in the pair part, `B_φ(W̃A_c, W̃B_c) = N_q(W̃)B_φ(A_c, B_c)`, so a twist is forced for every pair part iff `q ∣ A_c − yB_c`
    (a line `L_c` for `|c| = 4`, a curve for larger `c`); two twist-classes can be designed together, four at `β = 0`; every family forced for
    all pair parts comes from a quadratic pencil. **Extremal census at 8193 `≥ C(128,62) + 4·C(124,60) ≈ 1.25·C(128,62) ≈ 2^{124.4}`** given
    distinctness; margin `≈ 3.6` bits. (IB) refined to (IB′): accidental incidences beyond the designed ones.
29. **The locator-spanning theorem (§147).** The `D`-th symmetric powers of the `m`-subset locators of an `(m+D)`-point set form a basis of
    `\mathrm{Sym}^D(F[Y]_{≤m})` (`D!` invertible); no nonzero degree-`D` form vanishes on all `m`-subset locators of `≥ m+D` points. Corollary: a
    twist forced on the pair parts of any `(m+2)`-label sub-polygon is forced everywhere, by a quadratic pencil — §146(d) is unconditional.
    `D = 1`: no certificate fibre contains a full 63-label sub-family.
30. **The link dichotomy (§148).** For a twist `c` and a core `S_0` of `m−1` pair labels, the incident one-label extensions are the polygon
    points of the line `ℙ(K ∩ U_g)` on the Segre quadric (`U_g = W̃_{S_0}⟨A_c, YA_c, B_c, YB_c⟩`): at most two, or the whole star (ruling: locally
    forced with constant free point, or correlated on one set; plane section: full star, three conditions on the pencil). Full or locally forced
    stars over an `(m+2)`-label sub-polygon force `c` globally (§147). Undesigned pencils have link degree `≤ 2`: `|ℱ_c| ≤ 2C(124,m−1)/m`
    (`≈ 3\%`), sharp for Steiner-like designs; the local method saturates at one label. (IB′) = the incidence hypergraphs are nowhere near designs.
31. **The valuation method (§149).** `ω_{02}(T'') = 0 ⟺ 6p_5(c^+) = 5p_3(c^+)(p_2(c^+) + 2P)` on the augmented twist `c^+ = c ⊎ \{−e_1(c)\}`;
    at the prime above 2 of `ℤ[ζ_{256}]` the sides have valuations `128 + v(x)` and `≥ 129 + v(x)` (`p_2 + 2P` is twice a sum of `62 + 2j^2` roots of
    unity), so the `(e_0,e_2)` pencil has no twisted certificates in characteristic 0 — a two-generator identity closed by 2-adic size, no
    Galois step. General `(0,j')`: a finite digit-law comparison, open.
32. **The block theorem for every census-bearing word (§150).** For the rank-one pattern words with arbitrary direction `Δ` (§124(b), the only
    lines pierced by a positive fraction of a periodic class at 8193), `\mathrm{row}_i(T) = Σ_λ g(λ)(V_U·Δ)_{i+λM}`: the twist enters through the
    polyphase blocks of `V_UΔ`; `Δ`-block-independent twists are invisible; the residue is the `Δ`-self-pierced twists (rank `≤ 2·`plain rank);
    §§136–149 extend with `V_U ↦ V_UΔ`. The safety map at 8193 covers every line pierced by a full class (or a class over an `(r+2)`-label
    sub-polygon); pencils of pattern rank `≥ 2` pierced by a positive fraction of a class have their periodic census as locators on the
    rank-one variety — an (IB)-type count, added to §145(e)'s list.
33. **The two counts as problems and as conditions on the prime (§151).** The answer point needs only (★_{8192}): `N_p := \#\{f ∈ ℤ[X]_{<128} :
    ‖f‖_∞ ≤ 2, f(g) ≡ 0 \pmod p\} < 3^{128}/2^{128} = 2^{74.9}` — a short-vector count in the degree-one prime ideal `𝔭 = (p, ζ_{256} − g)`, the
    density-½ knapsack/SIS lattice; expected `2^{42.2}`; certifiable by the `2^{84}` bounded enumeration, not by Henk-type bounds; its Poisson form
    is subgroup equidistribution at order 256 — and (IB′) ⟺ `d_2(C_𝒱) > |𝒱| − 2^{127.88}` for the evaluation code of the accidental augmented
    locators (second generalized Hamming weight; Max-2-Lin; NP-hard family). The corpus's distinctness ★ is **not** needed for the answer
    point. Both are properties of `𝔭`; the answer point itself is, so no `p`-independent proof exists.
34. **The ring side is a count too (§152).** The `(e_0,e_3)` pencil has `≥ 2^{35}` twisted certificates over `ℤ[ζ]` (pair parts `P^2` with
    `e_2(P^2) = 0`, e.g. 15 `μ_4`-cosets of `μ_{128}` plus a point, with any 2-point twist), so the characteristic-0 theorem is a bound. Pair split:
    `e_k(S) = Σ_i(−1)^ie_i(L)e_{k−2i}(R)` (`L` pair labels, `R` pair-free) — (L1) for `k = 2` closed: `L` = forced ternary representative of `e_2(R)` plus
    any balanced set; every monomial-pencil incidence is a tower of weighted silent records. **Characteristic-0 safety at 8193 = (L2) for
    weighted silent records summed over twists (monomial pencils) and the O2ℤ conjecture (general cyclotomic pencils).** `[X]` on the scope
    stated after §145/§151.
35. **(L2) for the second record is a quadratic Littlewood–Offord problem (§153).** Prescribed first record: exact count (forced ternary
    representative plus balanced set). Prescribed second record: `e_2(L) = σ ⟺ e_1(L_1) = Q_Λ(ε) − σ` with the sign form
    `Q_Λ(ε) = Σ_{λ<λ'}ε_λε_{λ'}s_λs_{λ'}` of the pair-free part; the count is exact in this form and dominated by pair-free parts whose sign form has
    small ternary support; bounding it needs exponential anticoncentration of a quadratic form in `±1` variables in the 64 basis coordinates
    of `ℤ[ζ_{128}]` — a quadratic Littlewood–Offord statement, open in that regime. The local extension bound saves only a factor `N'−m+1`.
    **The characteristic-0 safety theorem at 8193, even for monomial pencils, is this anticoncentration statement.**
36. **The energy bound closes (L2) for the second record (§154).** `‖x^2‖_2^2 = \tfrac1{64}Σ_ψ|ψ(x)|^4 ≥ ‖x‖_2^4`, so a ternary `x ∈ ℤ[ζ_{128}]` of
    weight `ρ` whose square has coordinates bounded by `B` has `ρ ≤ 8B`. An `e_2`-silent subset of `μ_{128}` has a pair-free part of at most 18
    points (`ρ^2 ≤ 256 + 5ρ`); the `e_2`-silent 61-sets number `≤ 2^{99.3}`; **the `(e_0,e_3)` pencil's `|c| = 2` twisted census over `ℤ[ζ]` is
    `< 2^{100}`**, the first unconditional twisted count. The bound controls the pair-free part at every tower level (`‖x^k‖^2 ≥ ‖x‖^{2k}`); the
    characteristic-0 theorem for monomial pencils is now bookkeeping over `(j, j', |c|)` with this tool. Archimedean: nothing for (IB′).
37. **The chain in final form, budget corrected (§155).** The allowance is `ε*·|𝔽| = r/2^{128} = 2^{126.86}` at BLS12-381 (not `2^{128}`; read every
    `2^{128}` of §§123–154 as `ε*|𝔽|`): the known extremal census `2^{124.41}` has `2.45` bits of room (the corpus's `2.2–2.85`), the attack
    condition is `N_p < 2^{76.0}`, the accident room `2^{126.57}`. Ten-step chain: 1–8 theorems (certificates, periodic classes, twists, descent,
    unaligned sets, forcing, local structure, ring count), 9 = (★_{8192}) a short-vector count in `𝔭 = (r, ζ_{256} − g)`, 10 = (IB′) a generalized
    Hamming weight. No field-free chain exists: the answer point is a property of `𝔭`. Corpus reconciled: (IB′) is a rank-drop, not a ternary
    witness; `K.lattice.bls12_381_condition` superseded in form; `M.period_unit` = §151(b)'s Gauss-period form of the attack count.
38. **Which monomial pencils are census-bearing; the `|c| = 4` identity; the attack certificate's price (§156).** The `(e_0,e_{j'})` certificate
    is a function of `e_{2j'}(T'')` alone, invariant under `μ_{M'}`-coset swaps for `M' > j'`: small `j'` are far below budget; the dangerous
    monomial pencils are the middle ones, whose twisted incidences are weighted silent records of order `j'−1` (six tower levels; §154 is
    first-order). At `|c| = 4`: `e_{j'−1}(L)(e_3−e_1e_2)(c) = −e_{j'−2}(L)e_1e_4(c)`. Attack certificate: the `ℓ^1` Fourier bound on fibres is
    `(1/3+2\sqrt3/π)^{128} = 2^{66.8}` under equidistribution of the `μ_{256}`-orbits (`v_0 = π^2/9` of the corpus is `\mathrm{Var}\log|D_1|`);
    moment certificates are killed by the diagonal `19^{128}`; the count must be enumerated.
39. **The attack at 8192 on a generic-absence lattice statement (§157).** The two-term line at rung `2M` (rechecked: sign condition
    `ΠY = −ε_L`, certificate `γ = e_1(Y)` exactly) with witnesses restricted to base sets whose ternary vector is supported on 82 chosen
    antipodal pairs; a parity gadget `\{126,127\}` and a binary gadget `\{0,1,…,64\}` with neutral couples realize every `ε ∈ \{−1,0,1\}^{82}` under
    the sign condition, so census `≥ 3^{82} = 2^{129.96}` against the allowance `2^{126.86}`. Distinctness ⟺ **(★′)**: the rank-84 lattice
    `\{(d,δ') : Σ_{a∈A_0}d_ag^a + δ_1'g^{127} + δ_2'g^{126} ≡ 0 \pmod r\}` has no nonzero vector in `\{−2..2\}^{82}×\{−1,0,1\}^2` — box `2^{193.6}`
    against `r = 2^{254.9}`: generic absence with 61 bits of margin, certified by one exact SVP in dimension 84 (expected `2^{−4}` lattice
    points in the ball of radius 18.17). **The attack half is a theorem modulo one feasible computation**; §151's `N_p < 2^{76}` (a `2^{84}`
    count amid `2^{42}` short vectors) is superseded.
40. **(IB′) at `|c| = 4` as a point–line incidence in `ℙ^2(𝔽_r)` (§158).** `B_φ(W̃A_c, W̃B_c) = ⟨β_S, I(c)⟩`, `I(c) = (e_2e_3 − e_1e_4, e_3, e_1)(c)`,
    `β_S` = three quadratic forms of the pair locator (a net of quadrics); (IB′) at `|c| = 4` ⟺ no line `I(c)^⊥` carries `> 2^{104.6}` of the
    `2^{124}` points `β_S`; designed pencils = all `β_S` coincide. Reformulates, does not bound.
41. **The problem from all its faces (§159).** The safety residue is one coincidence (a polygon-derived vector in an attacker-chosen
    subspace). Archimedean place: rigidity (Kronecker, energy). Prime over 2: the tree and the descent — field-independent, the whole
    structure half. Dilation: equivariance, which has no counterpart at the finite place. `𝔭`: size against `r`, the only tool — enough for
    the attack (§157) and nothing for the safety. Domain: coset offset invisible (lemma), group structure gives the block theorem over every
    field, the tower continues upward to `μ_{2^{32}} ⊂ 𝔽_r` and every attacker functional is a ternary vector of unbounded height, so
    cyclotomic-vs-field is height (lemma). The prime-field absence of additive structure (the deployed system's own conjecture) is why the
    heuristic is excellent and why nothing proves it. A safety proof must be a quantitative structure theorem over `𝔽_r` or a global identity;
    neither exists.
42. **The transfers (§160).** Every transfer of the safety residue (decoding, Fourier, random walk, Laurent, digital, number theory of `𝔭`,
    Galois, binary fields) keeps the prime and the accident or forgets both. Lemmas: every attacker functional lifts to a cyclotomic pencil of
    coefficient height `≤ μ(𝔭) ≈ 11` (it pairs with wedges of height `2^{124}`, so it buys nothing); the smoothness hypothesis `n ∣ r − 1` is
    exactly the condition under which Frobenius acts trivially on the polygon — the FFT condition and the absence of Galois rigidity coincide.
    What transfers: the attack (size against `r`), the structure half, the characteristic-0 count.
43. **The layer theorem and the effectivity form (§161).** For every pencil the census at 8193 is at most `Σ_j C(128−2j,62−j)·N^{(j)}_{max}`,
    `N^{(j)}_{max}` the largest number of twist subspaces `Z_j(c)` met by a line of `ℙ^j(𝔽_r)` — polygon-only; allowance equation
    `Σ_{j≥2} w_j N^{(j)}_{max} ≤ 4.92` (design `0.35`). The smooth domain makes all incidences polynomial conditions on a finite
    prime-independent configuration space: safety at 8193 holds for every sufficiently large prime `r ≡ 1 (mod 256)` given the
    characteristic-0 count; the missing piece is the effective threshold (`r_0` provable `≳ 2^{1400}`, heuristic `≪ 2^{200}`).
    `(★′)`: BKZ-40 `b_1 = 22.3` (evidence); the certificate is full enumeration, `≈ 2^{55}` nodes.
44. **The structural lines at layer 2 (§162).** Five-set identity `A_{F∖x} − xB_{F∖x} = B_F`: the pencil `B_F𝔽[Y]_{≤60}` forces the five
    4-sub-twists of any 5-set; extremal census at 8193 `≥ 1.35·C(128,62) = 2^{124.51}` (margin 2.35 bits; `[X]` §146(e)(i), the `β=0` fibre
    is one `μ_4`-orbit). Reflection identity `e_3 = κe_1`: 8064 twists on one line, realized only on pair parts pierced at layer 1 with
    record ratio `κ` (`[X]` §161(c)'s crude maximum). Layer-2 residue = quadratic accidents + `#{S : (Y+τ)W̃_S ∈ K_P, rank 2} ≤ 2^{112}`,
    a `2^{−12}`-fraction statement — the Littlewood–Offord/Halász regime for two-point functionals (direction).
45. **The layer-1 census is the crux at layer 2 (§163).** `[X]` §146(a): layer-1-pierced rank-2 pair parts carry ≈4032 twist classes at
    layer 2 and one functional makes every record ratio a polygon point; safety needs (β′) `#{S : B_φ(W̃_S,YW̃_S)=0, rank 2} ≤ 2^{114}`.
    Two-point pencils: subset-product pair on a Möbius curve, `≤ √(E_XE_Z)`, reduced to a one-dimensional subset-product concentration
    `2^{−20}` — Halász `k=4` in `𝔽_r^×`; relation counts trivial (random) to 3× (structured). Residue: no point of `𝔽_r^2` carries `2^{37}`
    accidental 8-term relations. Halász in `ℤ/(r−1)` with constants: to be written.
46. **The `π`-pencil and (β″) (§164).** `[X]` §163(b) and (β′): the `π`-pencil `[Y^0]+α[Y^{61}]`, `ev_{y_3}+β ev_{y_4}` pierces
    `C(127,59)/128 = 2^{115.7}` pair parts at layer 1 with polygon record ratio; its layer-2 census is `≈ 308·2^{115.7} = 2^{124.0} = 0.94·C(128,62)`
    (exact at conductor 32). Correct residue (β″): layer-1-pierced rank-2 sets weighted by the compatible twists `m_S(m_S−1) ≤ 1122`.
    Extremal census at 8193 stays `1.35·C(128,62)` (margin 2.35 bits). Explicit moment inequality in any finite cyclic group proved:
    `ρ ≤ 2^{−24.85}·R_4^±/R_4^{triv} + 2^{−33}` at `n = 128`; closes coefficient-type pencils if `R_4^± ≤ 64×` trivial at the attacker's points.
47. **Twist invariants at conductor 256; (β″) as an aligned capture (§165).** Exact over all 170,688,000 pair-free 4-twists: `τ=e_3/e_1`
    has the 256 reflection fibres of 8064 and `≤ 40` elsewhere; the `β=0` invariant has all fibres 4. The polygon-ratio part of (β″) is
    the count of 61-subsets of `μ_{256}` with ≤ 1 odd point whose locator lies in `K_P` with rank 2 — the aligned capture at size 61; the
    `π`-pencil is the weighted defect `{y_3,y_4}` plus the constant-term condition; the constant term is the only non-collapsing linear
    capture with a polynomial fraction (`1/128`). Conjecture (β″ sharp): `≤ 2^{124.5}`, attained by the `π`-pencil up to a constant.
48. **The geometric form (§166).** Pierced ⟺ the line `⟨E_T,O_T⟩` (even/odd parts of the locator) meets the codim-2 kernel `K`; at layer 2
    the twist `c` is the line `δ = τ(c)β − I(c)` in the `(β,δ)`-chart of quadratics, the pair part is its annihilator point `q_S`, the line
    at infinity is layer-1 piercing, the reflection families are the 256 polygon-slope parallel classes. Cauchy–Schwarz (two lines meet
    once): `census_2 ≤ C(128,60) + 2^{88.3} + Σ_q (F(q)−1)N(q)` — all excess is collision of `S ↦ q_S`, and `F(q) = N_60(K/q)` is the aligned
    capture of the derived flat. Layer-2 safety ⟸ `5·Σ_aff(N_60(K/q)−1) + 308·Σ_κ(N_60(K/(Y+κ))−1) + … ≤ 4.1·C(128,62)`. Conjecture: no
    codim-2 flat outside an evaluation hyperplane at a label captures more than `2^{−7}·C(128,60)` (the `π`-pencil is extremal).
49. **Ideal pencils in closed form (§167).** For `K = q𝔽[Y]_{≤60}`, `q(X^2) = (X^2−s^2)(X^2−s'^2)`: a twist `c` of any size is forced iff
    `Π_{x∈c} μ(x) ∈ μ(ℙ^1)`, `μ(x) = ((x+s)/(x−s), (x+s')/(x−s'))`. Hubs (odd `F` with `q | B_F`) have every one-point sub-twist and superset
    forced; the five-set pencil's census is `5·C(124,60) + C(123,59) ≈ 1.35·C(128,62)`, exact up to accidental returns to the curve. The
    bad point of a pierced set is `[O_T mod K] ∈ ℙ^1`; an ideal pencil's census is a product-set size in `𝔽_r^×`. Random-point signed
    relation counts at `n = 128` are exactly trivial. `(★′)` BKZ-50 stopped; BKZ-40 evidence stands; certificate `≈ 2^{55}` nodes.
50. **Non-ideal pencils: the induced small pencil (§168).** `census(P) = Σ_j Σ_{|S|=62−j} N_j(P∘W̃_S)`, `N_j` the pair-free census on
    `Gr(2,j+1)^*` (polygon-only). Ideal pencils: constant induced pencil; `π`-pencil: degenerate induced pencil at `j=2` for `2^{115.7}`
    pair parts. Degeneracy at layer `j` costs `j−1` conditions; no constant-term construction reaches `j ≥ 3`; the layer-3 reflection
    family (`B_c ∈ span{(Y+κ)^2, Y}`) costs four conditions on the pair part. Final form of the safety half: for every admissible `K`,
    `Σ_j Σ_S N_j((K/W̃_S)^⊥) < 2^{126.86}`; heuristic value `1.35·C(128,62)`, 2.35 bits below.
51. **The shift recursion (§169).** `φ(W̃_S) = φ(YW̃_{S''}) − x·φ(W̃_{S''})` gives `P_n(φ) ≤ 1/(N+1−n) + P_{n−1}(φ, φ∘Y)`; a two-point
    functional at non-polygon points has zero-fibre `≤ 1/(N+1−n)` unconditionally (subset-product ratio anti-concentration, `1/69` at the
    prize); at polygon points the joint term is exactly the collapse count. The layer-1 census is exactly `(1/60)Σ_{S''}` of the polygon roots
    of the quadratic `Q_{S''}` (coefficients = minors of the `2×3` shift matrix), so `P(layer 1) ≤ 2/69 + P_59(D_1)`: `2^{−5.1}`, 0.6 bits
    (mean multiplier) to 2.5 bits (max) short of (β″-poly). Missing: `Q_{S''}` rarely has polygon roots beyond the constant-term mechanism.
    Layer-3 hubs complete at conductor 32 (five-hub, seven-hub, random).
52. **Möbius rigidity and the handoff (§170).** The record ratio of `S''∪{x}` is `M_{S''}(x) = (a_2−xa_1)/(a_1−xa_0)`; polygon record
    ratios are polygon incidences of a Möbius map; dihedral maps ⟺ the shift of the functional vanishes on `W̃_{S''}`, and identically on
    `𝔽[Y]_{≤59}` exactly for the constant-term functionals — the `π`-mechanism characterized. Residue: the point `(a_0:a_1:a_2)` on a
    three-incidence Möbius locus (`2^{45}` targets), the accident in final linear form. Session handoff: `notes/HANDOFF_O026_20260906.md`;
    scripts, bases and logs in `notes/o026_scripts/`.
53. **Signed relation counts at `n = 128` (§171).** Random point: exactly trivial. Odd polygon point: `1.49×, 2.44×, 4.18×` at `k = 2,3,4`
    (`ρ ≤ 2^{−22.8}`; the coefficient-type closure of §164(d) holds). Antipodal point: `7.9×, 30.5×, 116×` (all unbalanced counts equal;
    `ρ ≤ 2^{−18}`; harmless by pair-invisibility). Polygon+label: degenerate (`λ = 0` at the label). Data in `notes/o026_scripts/relk128.log`.
    Conductor-64 line classification finished: genuine-quadratic lines carry ≤ 5 points (five-set lines 9 sets), reflection lines 480,
    non-polygon `τ`-fibres 8 and 14 sets (`notes/o026_scripts/collin64.log`) — the hub classification holds at 16, 32, 64.
54. **The prize is not proved.** Every document says so in its last line; a later statement wins.

## The live frontier: O2ℤ, the gap theorem

The mechanism is settled and verified from the horizon (conductors 16–64): a line is a weight on the circle; a set pierces it
when the weighted configuration on the agreement set is silent at frequencies `1..a−1`; silence at a 2-power conductor is a
vanishing sum of roots of unity, hence antipodal pairing (Lam–Leung); for periodic sets the window halves at the base (§111,
§119(b)); the terminal object is a single silent record whose solutions are "periodic part + mirror defects" (§119(c)); the census
of every line is governed by the size of that terminal family, which is the staircase `3^{N/4}` up to a polynomial (§119(d)).

### NEXT ACTION (the sharp checkpoint)
**NS1001 (2026-09-06, `notes/PRIZE_PROOF_NS1001_20260906.md`), read before acting on NEXT:** the safety half quantifies over `𝔽_p`-pencils with no lift to `ℤ[ζ]`, so (O2ℤ)+(IB′) covers cyclotomic pencils only and non-cyclotomic pencils have no ring side at all (§1); distinct certificates are `(a−a_0)`-separated, `a_0` the pencil's joint rung — O026 §126(c) holds with `a−a_0` (§2); the core lemma holds for pencils over every field (§3); the only field-free rung is unique decoding, the safety half is a property of the prime with no feasible certificate, the attack has a `2^{84}` one, and the resolving statement is a subspace-design theorem over `𝔽_p` at exponential family size (§4). The characteristic-0 NEXT below is a sub-problem of that statement (cyclotomic pencils). **NS1001 §§7–10:** five further routes closed (§7), the geometric structure and the Elias transfer (§8, TERMINAL); **§9 the characteristic-zero transfer** — `\#P_a` is upper semicontinuous, "every pencil has `≤ B_a` pierced sets" is one first-order sentence, so a proof over `ℂ` gives the safety half over `𝔽_p` for every prime `p > P_0(n,k,a)` (ineffective); the ideal-dependence of the answer point is a small-prime phenomenon; the residual (B) is O2ℤ counted by sets plus its affine-space extension for interleaved codes over `ℚ(ζ_n)`; **§10** for quadratic pencils the certificate is a Möbius function of `ρ_S = Π(z−s)/(z'−s)` and the designed families' `𝔽_p`-fibres are `≤ 1 + M_p`, a knapsack count in the log-lattice (twin of `N_p`). No route to a named 256-bit prime is known. **§§11–20 and handoff:** the elementary reframing (colouring, null sets, fibre functions, transport, syzygies) and the smooth-domain unification (block-locator pencil, 2-adic profiles, antichain, fold tower); §20 reduces block rigidity in the affine branch under tiling to `s ≠ 1` per level of the fold tower (proved at `M = 2` via Poonen–Rubinstein, open for `M ≥ 4`); full context and endgame directions in `notes/HANDOFF_NS1001_20260906.md`.

**NEXT (after §170): read `notes/HANDOFF_O026_20260906.md`; endgame directions listed there (A: layer-2 certificate computations; B: the linear (IB) via Möbius rigidity; C: the ℂ-rigidity lemma; D: `(★′)` enumeration on a cluster; E: layer-3 geometry). Earlier: NEXT (after §169): polygon roots of `Q_{S''}` — structure vs accident (close the 0.6–2.5 bits); structured relation counts and conductor-64 classification (running). Earlier: NEXT (after §168): the linear (IB) for codimension-2 flats (aligned capture `N_60`); the `ℂ`-completeness of hubs at conductor 64 (running); structured relation counts (running). Earlier: NEXT (after §167): non-ideal pencils in the same closed form (the derived flats `K/W̃_S`); structured-point relation counts (running); conductor-64 classification (running). Earlier: NEXT (after §166): the aligned-capture bound for codimension-2 flats of `𝔽[Y]_{≤60}` (the linear (IB) isolated by Cauchy–Schwarz); classify layer 3 in the same geometric form; relation counts and conductor-64 data pending. Earlier: NEXT (after §165): the linear-capture structure theorem (inverse Littlewood–Offord for locators) behind (β″ sharp); relation counts `R_k^±` (running); (α) as point–line incidence in the `(β,δ)`-plane. Earlier: NEXT (after §164): signed relation counts `R_k^±` at n = 128 (running); the two-point four-term equation; general functionals; (α). Earlier: NEXT (after §163): write Halász's inequality in `ℤ/(r−1)` with explicit constants (k = 4, 5) for the subset-product of a Möbius image of the 128-gon; extend (β′) beyond two-point pencils. Earlier: NEXT (after §162): (β) via Halász in `𝔽_r^×` for two-point functionals (fixed-size version, explicit constant); classify structural lines at conductor 64 (running) and 256; (α) accident certificate at layer 2. Earlier: NEXT (after §161): effective threshold — compute `N^{(2)}_{max}(ℂ)` exactly and shrink the layer-2 certificate by structure; small-height lemma for lines at `j ≥ 3`; the `(★′)` jobs are evidence only (certificate `2^{55}` nodes). Earlier: NEXT (after §160): (★′) computing (to be banked as §161); no transfer trivializes the safety residue (§160). Earlier: NEXT (after §159): (★′) is computing (BKZ then exact enumeration in dimension 84; result to be banked as §160 with the certificate data); the safety half needs a quantitative structure theorem over `𝔽_r` or a global identity (§159(g)). Earlier: NEXT (after §158): the attack half at 8192 is a theorem modulo (★′), one exact SVP in dimension 84 with 61 bits of heuristic margin — run it if computation is authorized (fplll/g6k, hours). The safety half remains (IB′); its `|c| = 4` layer is a point–line incidence in `ℙ^2(𝔽_r)` between `2^{22}` twist points and `2^{124}` pair-part points. Earlier: NEXT (after §156): the ring-side bookkeeping for the middle monomial pencils needs the energy bound at every level of a six-level tower (order `j'−1` weighted records); the attack certificate is an enumeration; (IB′) has no route. Earlier: NEXT (after §155): the chain is ten steps with two conditions on `𝔭`; the budget is `ε*|𝔽| = 2^{126.86}`. Symbolic work left: the bookkeeping of §154's energy bound over all monomial minors (the characteristic-0 theorem), then general cyclotomic pencils (O2ℤ). The two conditions need certificates about `𝔭`: (★_{8192}) a `2^{84}` enumeration; (IB′) none known. Earlier: NEXT (after §154): run the energy bound through the tower for every monomial minor `(j, j')` and twist size `|c|` (coordinate bounds on the weights `ã_l`, power-mean `‖x^k‖^2 ≥ ‖x‖^{2k}` per level), summing the bounded-pair-free-part counts against `2^{128} − 2^{124.4}`: the characteristic-0 theorem for monomial pencils is this bookkeeping; then the general cyclotomic pencils (O2ℤ). Earlier: NEXT (after §153): the characteristic-0 theorem now rests on one named statement — exponential anticoncentration of the sign form `Q_Λ(ε)` (and its weighted analogues for larger twists) in the `ℤ`-basis coordinates of `ℤ[ζ]`: a Halász-type induction conditioning one sign at a time (`Q = ε_{λ_1}A_1 + B`) is the only route seen; the finite-field (IB′) is its reduction mod `𝔭` with free weights. Earlier: NEXT (after §152): the characteristic-0 theorem needs (L2) with weights: bound the number of pair parts `L ⊆ μ_{128}` (size `62 − j`) with a silent weighted record `Σ_i(−1)^ie_i(L)a_i = 0`, `a_i` from the twist, summed over twists `c`, below `2^{127.9}` — attack via the tower of (c): at each level the balanced part is free (`≤ 2^{N/4}` at the top) and the forced part is the ternary representative of a weight; then the same for general cyclotomic pencils (O2ℤ). Earlier: NEXT (after §151): the two remaining obligations are now named problems — (★_{8192}) a `2^{84}` bounded enumeration in the 128-dimensional ideal lattice `𝔭` (a computation, if authorized), (IB′) the second generalized Hamming weight of `C_𝒱`, closable only by classifying its small-support 2-dimensional subcodes (the O2ℤ program over `ℚ(ζ)`; open over `𝔽_p`). Ring side unchanged. Earlier: NEXT (after §150): the safety map at 8193 covers every line pierced by a full class or a sub-polygon class (rank-one words); rank-`≥ 2` words on a positive fraction of a class are locators on the rank-one variety, (IB)-type; what remains is (IB′) (field), ★ (field), and the ring-side closures (§149's digit law for `(0,j')`, level 2, (A1′)). Earlier: NEXT (after §149): ring side — extend the valuation method to `(0,j')` (digit law of the even power sums of `c`) and to level 2 (§144(a)); field side — (IB′) needs a global argument beyond the link dichotomy. Earlier: NEXT (after §148): (IB′) is now "the incidence hypergraphs `ℱ_c` are not design-like": a global argument is needed (the local Segre bounds saturate at one label). Candidates: the joint structure over all twists `c` sharing a core (the planes `Π_{T''}` for fixed `S` and varying `c` — the `c`-side Segre/Plücker geometry), and the second moment over the pencil of hyperplanes. Earlier: NEXT (after §147): §146(d)'s hypothesis is closed by §147; remaining: (i) the attack half's distinctness for the quadratic pencil with designed twists (★′); (ii) (IB′) — the accidental incidences, TIV-shaped; (iii) over the ring: `|c| = 4` designed twists with cyclotomic `q` (Lam–Leung), the multi-generator identities, (A1′). Earlier: NEXT (after §146): (i) the attack half at 8193 is now a quadratic pencil with designed twist curves (§146(e)(iii)) — its distinctness is ★ for products at a field point; (ii) `|c| = 4` over the ring: `q ∣ A_c − yB_c` with cyclotomic `q` is a vanishing-sum condition on 4 points, Lam–Leung; (iii) whether a quadratic form can vanish on all locators `\{W̃_S\}` without vanishing identically (§146(d)'s hypothesis) — the last structural gap before (IB′). Earlier: NEXT (after §145): the ring side is the only symbolic frontier left for the census-bearing pencils — (i) the multi-generator minor identities (§142(c): a two-level tower relation between `p_1(T'')` and `p_1(T''^2)` and their dilation conjugates; the target is a rigidity beyond Kronecker, e.g. via the fold identity `p_2 = p_1(T''^2)` on the difference `σ_3x − x^3`); (ii) level `≥ 2` (§144(a)); (iii) (A1′) as a polyphase-rank statement (§144(c)). The field side is (IB) (§145), TIV-shaped, with no known symbolic route. Earlier: NEXT (after §144): (iii) the field statement (IB) isolated with its equations, heuristics and the coincidence families (§145); then the ring side: the multi-generator identities (§142(c), §144(a)) and (A1′) as a rank statement (§144(c)). Earlier: NEXT (after §143): (ii) deeper levels and (A1′) (§144); (iii) the field statement (IB) isolated with its equations and heuristics, now including the gapped-twist and restricted self-pierced coincidence families of §143 (§145). Earlier: NEXT (after §142): (i) the sets `T ⊉ D` (§143): the missing defect points as free points on the polygon, via the augmentation `T ∪ D` pierced at rung `M+1−m` with `m` extra vanishing coefficients; (ii) deeper levels and (A1′) (§144); (iii) the field statement (IB) isolated with its equations and heuristics (§145). Over the ring, the multi-generator minor identities (§142(c)) need a rigidity beyond Kronecker (a two-level tower statement). Earlier: NEXT (after §140): the incidence bound of §140(d) — over the ring for cyclotomic words by Lam–Leung on the bilinear vanishing sum `⟨Ω(W',c), Φ⟩ = 0`; at the prize (`𝔽_p`-words) it is a hyperplane-section bound for the Plücker image of the 256-gon's subsets, the field-side residue in its final form. Then `T ⊉ D`, deeper levels, (A1′). Earlier: NEXT (after §139): (i) close §123's free-row pencils over the ring: show `a_1b_2 = a_2b_1` (§139(d)) has no solutions with `|c| ≥ 4` by Lam–Leung on the product identity, and that sets not containing the defect `D` carry no census (§128(c) alignment); (ii) push the lift-minus-point descent to deeper levels (`μ_{M/4}`-periodic minus a point, four collapsed rows); (iii) (A1′); (iv) the field: the balancing steps are TIV-type accidents at conductor 256. Earlier text: `[X]` Claim A is false (§138(c)). NEXT: (i) prove (A1′) (§138(f)): a coset-free self-pierced `U` contains a `μ_{M/2}`-coset up to `f(q)` points (isotypic splitting of the two codes of §138(b)); (ii) the smallest object: bound the distinct certificates `g(0) + Σ_je_{2j}(c)g(j)` over `(W' ⊆ μ_{128}, c ⊂ μ_{256}$ pair-free, $|c| ≥ 4)` satisfying the two identities of §138(e) — over `ℤ[ζ_{256}]` by Lam–Leung rigidity of each product of sums, then mod `p`; this is (S1-rec) at the base conductor and the whole residue of the census-bearing lines at 8193. Superseded text:** Prove Claim A (§137(c)): no polynomial `g̃(X) + X^{|S|−1}Γ(X^M)` with `\deg g̃ ≤ |S|−M−1`, `0 ≠ Γ`, `\deg Γ ≤ q < M`, vanishes on a set `S ⊂ μ_n` lying in `k ≥ q+1` cosets of `μ_M` with `1 ≤ |S ∩ \text{coset}| ≤ M−1` each and `|S| > M` — closed for `|S| ≤ M` and `q = 1`; use the rotations `U ↦ ωU` and the coset-by-coset reduction `Ψ(X, z_i)|_{S_i} = 0`. This closes (S1) for words on one residue class mod `M` at rung `M+1` over every field (§136(c)). Then §138 (several residue classes, rungs in `(M, 2M]`) and §139 (general pencils). Then general words: (BAL`_j`) for long words (§135(e)): a middle gap of `a−1` consecutive records of `T ⊎ R̂` forces the power sums off `Mℤ` to vanish below `d` up to bounded defects, `M = 2^{⌊\log_2(a−1)⌋}` — the per-residue-class convolution form for words on one class mod `M`; for short words (`r ≤ a`) the free-point route (§§133–135) is the tool — equivalently the PTE rigidity: a multiset `Y` with `σ̃_cY` and `Y^c` agreeing to order `(d−1)/c` for every odd `c` is `μ_M`-symmetric up to a bounded number of points (proved when `r(r+1) ≤ d−1`, §134(b)) — equivalently (S1-rec) (O026 §126(d)): for every pair-free twist `U ≠ ∅`, the twisted base pair `(ℓ_e^U, ℓ_o^U)` with a shared certificate has census, summed over `U` of a given size, at most a constant times the class size — then (S1) follows by induction on the rung, giving at rung 8193 at most 14 classes (§124(e)).** Everything else on the integral side is now a theorem: pencils pierced by a whole class are
classified (§124(d): census `C(N,r)` below the bracket edge, ternary at it, 1 beyond; the rank-one lemma and the pair-variation
nondegeneracy for `r ≤ (N−3)/2`), so the safety half is exactly the inverse statement that a pencil cannot be pierced by many sets
outside a few classes. Attack it in the recurrence/annihilator form (§121: `V_T ∈ Ann(s)` for a two-generated module; for pencils, the
wedge of the two window maps), with the tools that are proved: the distance bound `|T ∩ T'| ≤ t − a` for distinct certificates (§122(b)),
the energy-defect theorem for rows with a low-index coefficient (§122(c)), the decimation of the recurrence (§121(e)), the shell and
mirror theorems. The margin is 3.8 bits (§123): no polynomial loss is affordable. On the attack side, ★ (distinctness of ternary sums
mod `𝔭` at conductor 256) is unavoidable at 8192 (§124(e)). Symbolic derivations only; no experiments or counts (instruction of
2026-09-06).

Do **not** re-derive: §115(b), §116(a)–(b), §116(e), §117(a), §120(b), §121(a),(e), §122(b),(c), §123(b), §124(a)–(d) — all `[P]`.
On the residue: a BKZ run is a search, not a certificate (§120(a)); do not launch the `2^{68}`–`2^{84}` enumeration.
Do not repeat the norm/product-formula (Liouville) argument at any level of the prize's tower: it cleans a level only when
`|U_k|^{φ(n_k)} < p`; with all of a level's primes it is the floor 16 of §125(d) (§130(a)). Do not repeat any norm- or
uncertainty-based bound on TIV beyond the floors `16` and `⌊h_k/2⌋+1` (§130(b)).
Do not repeat Newton–Galois on a word of degree `d > a`: it yields swap classes indexed by the free low records, not a count (§131(e)).

## What is proved and harnessed (do not redo)

| result | where | harness |
|---|---|---|
| ℤ-safety(3), every prime power | O026 §§79, 86; `THE_GEOMETRIC_PROOF.md` | `experiments/o026ce_geometric_proof.py` |
| unit criterion, rigidity of 12, alignment `[M]` | §§97–98 | `o026cg_alignment.py`, `o026ch_unit_criterion.py` |
| TIV count in the dense regime; sparse-regime audit; ideal-lattice form | §§101–104 | `o026ck`–`o026cn` |
| one bracket up certified by Minkowski; per-prime residues | §§106–107 | `o026cp`, `o026cq` |
| O2 in closed form; fold → conic; integral/modular dichotomy; trace of a unit; Barker | §§109–114 | `o026cs`–`o026cx` |
| two-term lines, answer point `a* = 8193` | §115 | `o026cy_two_term.py` |
| periodic side of O2 closed; Galois shells; ground truth `(16,8,4)/𝔽_17` | §116 | `o026cz_periodic_lines.py`, `o026cz_ground_truth16.py`, `o026cz_ternary32.py` |
| reciprocal lines; silent middle record; gap theorem stated | §117 | `o026da_reciprocal.py` |
| ground truth, every line, `𝔽_97`/`𝔽_113`, rates ½ and ¼ | §118 | `o026db_ground_truth_pairs.py` |
| the descent; terminal family at `N = 16, 32` | §119 | `o026dc_descent.py` |
| lattice cost reconciled; terminal family at `N = 64`; mirror theorem; decimation | §120 | `o026dd_terminal64.py` |
| the annihilator module; (SPLIT); decimation of the recurrence | §121 | none (symbolic, by instruction) |
| apolarity; distance `⟹` bracket; energy-defect theorem; the unit rows | §122 | none (symbolic, by instruction) |
| the pencils: Bezoutian form, free-row pencils, fibre-free census, 3.8-bit margin | §123 | none (symbolic, by instruction) |
| pencils on a class classified; rank-one lemma; (ND₂) by pair variation; ★ unavoidable at 8192 | §124 | none (symbolic, by instruction) |
| TIV in hand: exact even/odd descent; level-wise TIV; the field content located | §125 | none (symbolic, by instruction) |
| the pencil descent: twisted base pencils with a shared certificate; (S1-rec) | §126 | none (symbolic, by instruction) |
| the four tools on (S1-rec): Kummer law of a line, chord product, energy stops at `j = 4`, additive energy | §127 | none (symbolic, by instruction) |
| the overlap: augmentation for every line; set and line as one configuration; aligned defects bounded | §128 | none (symbolic, by instruction) |
| the places of the descent: transfer determinant a 2-unit; spectral split; twist's odd frequencies nonzero over `ℤ[ζ]`; reach of the norm transfer | §129 | none (symbolic, by instruction) |
| the twist condition directly: RS-code form of TIV, BCH floor, Wronskian theorem, shadow form | §130 | none (symbolic, by instruction; one identity check in-text) |
| the fibre theorem: Padé form of the star, swap classes, class-constant certificate, census `≤ 1` for words of degree `≤ a` | §131 | none (symbolic, by instruction) |
| alternatives to counting: distance dichotomy, cores and fibres, torsion-coset framing | §132 | none (symbolic, by instruction) |
| the free points: middle gap = bottom gap with `d−a` free points, certificate = first discrepancy, fold hyperbola | §133 | none (symbolic, by instruction) |
| Galois-equivariant free points: polygon free points and periodic pierced sets for `r(r+1) ≤ d−1`, census bound; odd-rung certificate | §134 | none (symbolic, by instruction) |
| (GN) subgroup; Galois-generated power sums; odd part of `Y`; top-supported words closed; regime map | §135 | none (symbolic, by instruction) |
| the block theorem: decimated words at rung `M+1`, invisible twists, self-pierced residue, field-independent reduction | §136 | none (symbolic, by instruction) |
| self-pierced sets: three forms, `|S| ≤ M` and `q = 1` closed, Claim A stated with codimension `M−q−1` | §137 | none (symbolic, by instruction) |
| the finer layer: `[X]` Claim A, factorization and two-MDS criterion, half-coset counterexample, self-similarity to (S1-rec) at the base conductor | §138 | none (symbolic, by instruction) |
| the finer layer closes over the ring: lift-minus-point descent, (A′),(B), Lam–Leung `|c| ≤ 2`, census `≤ 2^{125}` for the class-0 two-term line; free-row pencil reduction | §139 | none (one identity check in-text) |
| the census-bearing pencil reduced: attacker's free coefficients, small twists, Plücker incidence for half-coset twists, the map | §140 | none (symbolic, by instruction) |
| Plücker coordinates of `T''`: monomial pencils ⟺ one minor of the even/odd record matrix; `(0,1)` closed by Newton–dilation–Kronecker | §141 | none (symbolic, by instruction) |
| one free point, two silent records: augmentation lemma, `E − yO ∈ K_φ`, tower generators, structured attacks, (IB), self-similarity | §142 | none (symbolic, by instruction; two identity checks) |
| the unaligned sets: completion at rung `M+1−m`, evaluation rows, aligned certificates for small/independent twists, gapped and restricted self-pierced residue | §143 | none (symbolic, by instruction; toy identity check) |
| deeper levels (codim `2^k−1`), `(0,1)` at level `k` as free points, polyphase form of self-piercing, level-`k` unions, (A1′) as rank | §144 | none (symbolic, by instruction; exact identity checks) |
| the field statement (IB) isolated: three forms, sizes, heuristics, why no symbolic tool reaches, obligations | §145 | none (map; binomial formulas) |
| quadratic pencils force twists: `|c| = 2` bound, multiplicativity, `q ∣ A_c − yB_c`, designed twist-classes, extremal census `≥ 1.25·C(128,62)`, (IB′) | §146 | none (symbolic, by instruction; exact identity checks) |
| locator-spanning theorem: symmetric powers of subset locators span; forcing on an `(m+2)`-sub-polygon ⟹ forcing everywhere | §147 | none (symbolic, by instruction; exact identity checks) |
| link dichotomy: Segre-quadric model of one-label extensions, `≤ 2` or full star, propagation, `|ℱ_c| ≤ 2C(124,m−1)/m` | §148 | none (symbolic, by instruction; exact identity check) |
| valuation method: `(0,2)` minor impossible over `ℤ[ζ_{256}]` by 2-adic valuations of `6p_5 = 5p_3(p_2+2P)` | §149 | none (symbolic, by instruction; identity checks) |
| block theorem for arbitrary directions `Δ`: `\mathrm{row}_i = Σ_λ g(λ)(V_UΔ)_{i+λM}`, `Δ`-self-pierced residue | §150 | none (symbolic, by instruction; exact identity check) |
| the two counts as problems: `N_p < 2^{74.9}` (ideal-lattice enumeration), `d_2(C_𝒱) > |𝒱| − 2^{127.88}` (GHW / Max-2-Lin); ★ not needed | §151 | none (reformulations; constants) |
| ring side is a count: explicit twisted family for `(e_0,e_3)`, pair split, (L1) for `k=2`, towers, corrected map | §152 | none (symbolic, by instruction; identity check) |
| (L2) for the second record: exact first-record count, sign form `Q_Λ(ε)`, quadratic Littlewood–Offord bottleneck, local bound | §153 | none (symbolic, by instruction; identity checks) |
| energy bound: `‖x^2‖^2 = ` fourth moment of embeddings `≥ ‖x‖^4`; `e_2`-silent pair-free part `≤ 18`; count `≤ 2^{99.3}`; tower | §154 | none (symbolic, by instruction; exact identity checks) |
| chain in final form; budget `ε*|𝔽| = 2^{126.86}`; ten steps; two conditions on `𝔭`; corpus reconciled | §155 | none (map; constants) |
| monomial fibres, `|c|=4` identity, attack certificate price (`ℓ^1` bound, `π^2/9`, moments fail) | §156 | none (symbolic; identity checks; numerical constants) |
| attack at 8192 on 82 pairs: gadgets, census `3^{82}`, (★′) rank-84 lattice, generic absence, one SVP certificate | §157 | none (symbolic; toy identity check; constants) |
| (IB′) at `|c|=4` as point–line incidence in `ℙ^2(𝔽_r)`; net of quadrics | §158 | none (symbolic; identity check) |
| the problem from all its faces: four places, three structures, prime, rank, margins; coset and height lemmas | §159 | none (map) |
| the transfers: catalogue; bounded-height lifting; smoothness kills Frobenius | §160 | none (map; two lemmas) |
| the layer theorem; allowance equation; ineffective universality; (★′) cost | §161 | identity check (conductor 16, 𝔽_97); BKZ evidence only |
| structural lines at layer 2: five-set and reflection identities; residue split | §162 | collinearity classification at conductors 16/32/64 mod 61-bit primes (C); symbolic 5-set check |
| layer-1 census is the crux; (β′); Littlewood–Offord reduction | §163 | fibres at conductors 16/24 (exhaustive), `R_2` at 32/128 |
| the `π`-pencil; (β″); explicit moment inequality | §164 | `π`-pencil exhaustive at conductor 32; numeric constants |
| twist invariants at 256; (β″) as aligned capture | §165 | exact fibres over all pair-free 4-twists of `μ_{256}` (C, 61-bit prime) |
| the geometric form: even/odd lines, `(τ,I)`-arrangement, Cauchy–Schwarz collision reduction | §166 | none (symbolic) |
| ideal pencils: `μ`-curve, hubs, certificate mod `K`, product sets | §167 | identity checks at conductor 32; relation counts (random point) |
| non-ideal pencils: induced small pencil, self-similar census, degenerate loci | §168 | none (symbolic) |
| the shift recursion; two-point anti-concentration; layer-1 = polygon roots of `Q_{S''}` | §169 | exact identity checks at conductor 32; layer-3 hub census |
| Möbius rigidity; constant-term characterization; handoff | §170 | none (symbolic) |
| signed relation counts at `n=128` (four points) | §171 | `relk.c`, 61-bit prime, ~50 min per point |

Lean (`Proxigap/`): the reduction MCA ⇒ list kernel, interior/Newton majorization, the `R_2 = 2s²−s` energy — std axioms,
0 sorry. Root `Proxigap.lean` is shared; do not commit it without sync.

## Corrected / do-not-repeat

- **(2026-10-13, lane §§204–238)** The suggestion to prove the depth ceiling by Stickelberger with several Gauss sums (session chat) is struck: that family gives floors only (above). The staircase is a floor and may be proved that way; the ceiling may not. Also struck: the two-sided half-turn law (§235 `[X]`), the midpoint-shadow lemma, the Puiseux-splitting mechanism, the naive dyadic stack extension (see CHECKPOINT 6).
- THE_PROOF §9 / CHAIN_PAPER Theorem B / PRIZE_GRAPH §1 answer point `a* = 2^{s*−1}+1` — **one bracket too optimistic** (§115).
- "Two-term lines do not beat the coordinate line" (§109/§112) — true only at conductor 16, `[X]` as a statement (§115(c)).
- "The coordinate line is not extremal at ρ = ½" (§110(b)) — a modular accident at `p = 97`, retracted (§112).
- "No pair-free set is flat" (§97) — false at `n = 2, 3, 7` (Barker), retracted; the sporadics are Barker sequences (§114).
- The naive 2-gap lemma "`e_u = e_{u+1} = 0 ⟹ μ_2`-periodic" — false with defects (§119(a)); the gap theorem is about census.
- §119's (L2) bound `N^{O(1)}3^{N/4}` on the terminal family — **false** at `N = 64` (§120(b)); the family is binomial, `2^{0.52N}`.
- "One BKZ run decides the residue" (corpus) — a search guarantee, not a certificate; BKZ-40 does not even reach the Gaussian heuristic in dimension 128 (§120(a)).
- Every margin computed on `x^k` lines (§§119–122: "33 bits", "`2^{67}` vs `2^{128}`") — **`[X]`**: pencils leave 3.8 bits (§123). The ground truths of §116(c), §118 tested `x^k` lines only.
- The certified enumeration for O3 at BLS12-381 `r` costs `≈ 2^{84}` nodes on a BKZ-40 basis — do not launch it (§108 addendum).
- **Read `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md` before working on the growth law.** It names the open step
  as `(T2)` (the `Q`-law) and the needed shape as `(T4)` (an *upper* bound on `v₂(e_j)`, which proves `(K1)` outright), and
  its review lists the one upper-bound-shaped tool found (KMM 2013 Lemma 5). NS1004 §§1–10 re-walked that wall in three
  coordinate systems without citing it (NS1004 §11, `THE_SYNTHESIS.md` §9 third pass).
- **`(T4)` is already proved at `j = 1`** — `notes/ORCH_the_submask_inversion.md` Cor 35.1, `v(e₁) ≤ h−1` or `e₁ = 0`
  (2026-08-11), with Thm 34 identifying the zero locus as the antipodally closed sets. **And its own §0(b) names why it
  stops: only `j = 1` is wraparound-free.** Read that note, and `ORCH_the_valuation_ladder.md` (Thm 41) and
  `HANDOFF_ONE_VALUATION_20260828.md`, before any further work on `(T4)` — none is cited by NS1003/NS1004/O026.
- `[X]` **§58's `5h/2 − 6` is not an Iwasawa `μp^a + λa + ν`**, and **`q`-Lucas is vacuous on `binom(h,l)_ζ`** — the two
  tools most obviously suggested by `(T2)`'s shape are both already closed by the 2026-09-08 review.
- **The Stickelberger / Ax–Katz / McEliece / Moreno–Moreno / Adolphson–Sperber family gives LOWER bounds only** — floors,
  not ceilings. It provably cannot supply `(T4)`. Documented dead end, do not re-search it.
- **Read `THE_BOOLEAN_CHART.md` and `corpus/views/ATLAS.md` before naming a tool as a lane's own.** NS1004's "π-basis
  valuation trick" is `M.escape_digit_law` (O026 §38), banked `PROVED` a week earlier; only its generalization to every
  `j` and every prime power is new (NS1004 §10, `THE_SYNTHESIS.md` §1b). Third such re-derivation in the campaign.
- No sup-norm Fourier bound certifies TIV-freeness in the prize's sparse regime (§103); the 3-adic unit laws were retracted
  at larger conductors (§§71–74).

## Scope discipline

The Johnson bound is proved, so deployed FRI/STIR soundness is not at stake; the open core is the above-Johnson-to-capacity
frontier at the exact answer point. Work symbolically first; measure only what has no closed form; run every census from the
horizon (the smallest conductor where the phenomenon is visible) before stating a closed form. Every new result: a numbered
section before `## AUDIT` in the round note, an audit row, a chart bullet, a passing harness in `experiments/`, then commit and
push (`AGENTS.md`). Retractions stay in the text with `[X]`; nothing is deleted.

## Reading order

`LANDING.md` → `PRIZE_GRAPH.md` (§1 answer point, §1½ the safety proof, §2 the graph) → `THE_GEOMETRIC_PROOF.md` →
`THE_BAND_THEOREM.md` → `notes/PRIZE_PROOF_O026_20260902.md` §§109, 115–119 → `THE_GENERAL_CHAIN.md` (the ledger) →
`THE_BOOLEAN_CHART.md` §16. Older tracks (`cover_note.md`, the monodromy execution, `SAFETY_2ADIC.md`) are superseded where
they conflict; a later statement wins.
