# STATE — session wozniak (Conjecture A, CA15–CA25)

Handoff entries of session wozniak for `notes/CONJECTURE_A_SYMBOLIC_20261021.md` (sections CA15–CA25), newest first. They were
prepended to `STATE.md` on branch `claude/awesome-wozniak-eiitk6`; at the merge into `main` that file conflicted, so `STATE.md` keeps
main's text unchanged and these entries live here.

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
