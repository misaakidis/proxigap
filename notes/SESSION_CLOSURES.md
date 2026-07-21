# Session 2026-07-21: four routes closed, three corrections, one convergent diagnosis

*What was established, what was refuted, and what the pattern of refutations implies. All four
lines opened this session terminated negatively; the value is in the structural reasons and in
the theorems proved along the way. Companions: `THE_RESIDUE.md` (updated), `THE_ROOT.md`,
`PHYSICS_REALITIES.md`, `PROGRAM_sidon_primes.md` (now marked refuted).*

---

## 1. Theorems proved

| result | statement | where |
|---|---|---|
| monotonicity in `w` | `Λ_max(m,w+1) ≤ Λ_max(m,w)`; fibres nest under the added constraint | `sidon_Bm_propagation.md` |
| perfect Sidon, unconditional | `P_w` is `B_2[1]` for **every** odd `p` and **every** `w ≥ 2`; hence `Λ_max ≤ 2C(n,m)/((n−m+1)(n−m+2))`, arithmetic-free | ” |
| complement duality | `m ↔ n−m` is an exact fibrewise involution on `Λ_max` (`z ↔ −z`), via triangular unipotent `φ` on `(e_1..e_w)`; `N_sp(n,m) = N_sp(n,n−m)` | `sporadic_variety_m5_m6.md` |
| the fold is a bijection | `M ↔ (M², d)`; even power sums descend verbatim, odd ones become moments of the signed fibre-difference against **odd frequencies on a half-window**. In char 0 the lift is unique from `j=1` alone, recovering `Λ = Λ₀` | `fold_descent_contraction.md` |
| the sporadic variety | `V_{m,w} = π⁻¹(L)`, a complete intersection: `dim = m−1−w`, `deg = w!`. At `w=2` a single quadric, **degree 2 and absolutely irreducible for every `m ≥ 4`**; dimension grows linearly | `sporadic_variety_m5_m6.md` |
| `N_sp` at `m=4`, quenched | `Q(b,c)` monic in `c` ⟹ `T ≤ 2n` ⟹ `N_sp(n,4,p) ≤ (n−3)/12` **uniformly in `p`**, nearly sharp | `Nsp_prime_dependence.md` |
| condensate = torsion | the condensate is the torsion locus of `V`, the gas the non-torsion `μ_n`-points; re-derives Conway–Jones as a case of Laurent's theorem | `sporadic_variety_m5_m6.md` |

## 2. Routes closed, with the reason

**Sidon / `B_h[g]` structure.** `B_2[1] ⇏ B_m[f(m)]`: upper bound `C(k,m−2)/C(m,2)`, lower
bound by pigeonhole, and they meet within a factor 2 for Singer and Bose–Chowla sets. The
sharpest witness is the **full parabola over `𝔽_q`** — our own curve with `μ_n` enlarged —
which is perfect Sidon and attains the ceiling. So Sidon-ness is not the distinguishing
property. What distinguishes `μ_n` is *saturation* `A = C(n,m)/p^w`, and `A < 1` holds
precisely when `γ ≳ 1/log p`: **the route is non-trivial exactly on the KKH boundary and
nowhere better.** Total purchase over the trivial bound: a factor `(n−m)²/2`.

**Fold / RG descent.** The lift multiplicity `C_u` matches its pigeonhole lower bound to
within a percent (2024 vs 2049; 33.99 vs 34; 338.8 vs 351) — there is **no arithmetic
rigidity in the lift beyond counting**, which was the entire hoped-for mechanism.
`Σ_u log₂ C_u ≈ n/p^γ`, so the descent needs `γ log₂ p ≳ log₂ n` where the truth needs only
`≳ 1`; the loss factor is exactly the number of rungs, the diagonal being re-paid at each.
One rung worsens the quantity in 18/18 cases. The density `μ = m/n` doubles per rung
(support escape closed: `p_j(M) = p_j(S) + 2p_j(D)`), and the extremal profile is the duality
fixed point — so the descent is weakest at `m = n/2` *because* that point is self-dual.

**Subgroup point count on the sporadic variety.** Degree stays 2 and absolute irreducibility
holds for all `m ≥ 4`, so the Weil licence is present — but *dimension* grows linearly, and
comparison against the trivial bound gives the criterion `d² < (m−1)/2`, i.e. at `w=2`
**`m = 4` alone**. The crossover is the constant 4, not a growing function. Even at full Katz
strength the route reaches only `γ > μ/2`, which at `μ = 1/2` misses the open window by a
factor 2 and lands inside the already-proved Delsarte region: **it proves nothing new even at
its theoretical maximum.**

**Prime exclusion.** `3 | p−1` refuted (O/E `0.968` against `1.002`, 73 pairs, 4816 orbits);
`v₂(p−1)` excess, `5|p−1`, `7|p−1`, `ω(p−1)` all null; Fermat-ness O/E `1.000`. The recorded
`p = 65537` anomaly is **100% a density effect**. The `p`-dependence of `N_sp` is pure
density, `N_sp ≈ Poisson(n³/24p²)`. Bad primes are the *small* primes — and smallness is not
a congruence class, so there is nothing to exclude: `p = n+1 = 65537` at `n = 65536` is a
standard NTT modulus and a legitimate challenge instance with `N_sp = 2730`.

**The λ / signed-rung layer (coordinator's conjectured identification — REFUTED).** I proposed
that the corpus's λ-twist machinery *is* the odd-frequency sector of (R8), on the grounds that
`ker λ = μ_{n/2} = im(fold)`. False, in one line: `λ = ρ^{n/2}` gives `λ(−1) = (−1)^{n/2} = +1`
for every `v ≥ 2`, so **λ is trivial on the fold fibre `{a,−a}`** and factors through `a ↦ a²`.
The trap is that `ker λ = im(fold)` is a true but empty coincidence — it says only that the
quadratic character has the squares as its kernel. The fold's *fibres* are cosets of
`ker(fold) = μ₂`, precisely where λ is constant. λ detects whether an element is a square; it
cannot detect *which square root was chosen*, and that choice is the entirety of `C_u`.
λ-twisting shifts `j ↦ j + n/2`, which **preserves the parity of `j`** — transverse to
fibre-sensitivity, not aligned with it.

Two by-products worth more than the conjecture was:

- `P` and `Q` are both **exactly even in `t`** (verified to `2·10⁻¹⁵`). So the entire
  `(P,Q)/S_k/F/Φ_T/SIGNED_k` programme is a function on `μ_n/{±1}`: **the fold has already
  been quotiented away before that machinery starts.** This explains the λ programme's own
  recurring wall — its recorded note "the involution carries sign `+1` … no negation —
  reality, not vanishing" *is* the blindness, written in its own language and never recognised
  as such. Its failure to find a negating symmetry is a **theorem, not bad luck**; anyone
  returning to that route should stop.
- `[−1]`-distinctness (`acbd2c9`) genuinely *is* the fold-fibre involution, unlike λ — but its
  content is equidistribution, which **predicts** `C_u ≈` the pigeonhole value (676 vs 675.6;
  2049 vs 2024). It would prove the descent dead rather than rescue it.

**ℓ² / spectral / operator methods, as a class.** The one recorded crack in the signed
literature — Shkredov's `T^g` admitting signed `g` — does formally apply to (R8), whose kernel
`Π 2cos` is a genuine even signed weight. It is nonetheless dead, and the reason generalises:
`T^g` is an ℓ² instrument, a max is reachable only through `max ≤ (Σ c_z²)^{1/2}`, and
`Σ c_z² ≥ 2^k` from the `f = 0` term alone. **Every ℓ²/spectral/operator bound is therefore
`≥ 2^{n/4}` against a truth of `O(1)`.** Measured loss grows 3.9× → 138× over `n = 16..32`.

**The genuine duplication, and what it converts.** The real precursor of (R8) is not λ but
`fold_moment_recursion.md` §1, whose "sign layer" is the same sector (verified) and whose
banked `S_max = C(2κ,κ)` is the aggregate-level precursor of `C_u`. That note concluded only
that "the recursion cannot be proved by bounding `S` by its global maximum" — a caveat about
proof method, since `R_κ` is a *sum* and the degeneracy dilutes. `Λ_max` is a *max* and has no
aggregate to retreat to. **That distinction converts an old caveat into a closed route**, and
is a fifth independent instance of the recurring diagnosis in §4 below.

**Random self-reduction and the distinguished/generic decomposition (coordinator's proposal —
CLOSED).** Motivated by lattice cryptography: since our diagnosis is "methods average, question
is extremal", use the technology built for that bridge. Random self-reducibility (not Ajtai —
we need an upper bound transferred *from* average *to* worst, the opposite direction) is
**structurally absent [THM]**: RSR requires a group acting transitively on the instance space,
and the only symmetry is `μ_n` dilation, order `n` acting on `p^w` instances, orbits covering
`2^{−Θ(γn log n)}`. Discrete log has `Z_{p−1}` acting transitively on `𝔽_p^×`; here there is no
candidate group at all.

The fallback — decompose into distinguished fibres handled exactly plus generic fibres bounded
by averaging — **dies on a count**. Distinguished ⟺ `e_j = 0` for every **odd** `j ≤ w`, and
the locus `D_2` has size `p^{⌊w/2⌋} = n^{γn}`. Two sharpenings make it decisive: `D_2` *is* the
entire instance space at redundancy `w/2`, which by the monotonicity theorem is a **strictly
harder** problem — so the decomposition moves work the wrong way along the one axis where we
have monotonicity; and the poly-sized strata (down to `z=0`) provably do **not** contain the
maximum, `d=2` beating both `z=0` and generic. The `μ_d` symmetry yields Burnside *congruences*,
not bounds, and its fixed locus is exactly `Λ₀` — already banked, with the gas untouched.
Affordable only at `w = O(1)`, inside the KKH strip where (R) is false: method domain and truth
domain disjoint, the same shape as the degree/capacity dichotomy. It also does not touch
`m`-uniformity at all, `D` being defined without reference to `m`.

**Moment circularity, now exact rather than suspected.** The most valuable by-product. For
`A ≲ 1`, `Σ_z G(z)^k = (1+o(1))·N_max·Λ_max^k` already by `k ≈ 8–16` **[MEASURED]**, ratios
`0.48 → 1.0000`, converging fastest exactly in the low-`A`, higher-`w` cases that matter. So
any `k`-th moment bound sharp enough to give `poly(n)` **is** a bound on `Λ_max` up to
`N_max^{1/k} = O(1)`: the moment method converges precisely because the moment has *become* the
truth. At `k=2` the ratio is `0.002–0.03`, so low moments are genuinely not circular — **the
circularity switches on exactly at the order where the bound becomes useful.** Independently
matched by the earlier finding `k* > 128` when `A ≲ 1`.

## 3. Corrections to the corpus

1. ~~**`G(0) = Λ₀ + n·N_sp` is false for `m ≥ 6`**~~ — **NOT a new correction; see
   `audit_G0_orbit_correction.md`.** The result is right (counterexample `n=64, m=6, p=193`:
   `(G−Λ₀)/n = 33.5`; correct form `G(0) = Λ₀ + Σ|O|`; holds at `m=4` and for `m` odd), but it
   was **already banked** — `rem_extreme_value.md` STEP 1(1) L1023–1052 and `RESULTS.md`
   L227–228. Listing it here as a correction *this session made* was an incomplete literature
   check. The audit found the stale text is confined to `rem_extreme_value.md` §§10.2/12/14/15;
   **no banked theorem, Lean result, or conclusion changes.** What is new: the correction is a
   factor `≤ 2` at `w=2` [THM] and empirically `≥ 0.94`.
2. **`Λ_max = O(n^{7/4})` at `m=4` was crossover-specific.** Uniformly in `p` the method
   gives `O(n²)`, and `Θ(n)` is attained. "`m=4` closed" stands; the exponent was overstated.
3. **The earlier "`N_sp` shows no growth in `n`" was a sampling artefact** of only ever
   testing large `p` relative to `n`. `sup_p N_sp = Θ(n)`.
4. An apparent `m=8` excess was investigated and **retracted by its own author** — it does not
   track `4|m`; it is a broad ≈2× under-prediction of the density null in the low-density
   tail for all `m ≥ 7`, mechanism unverified.

## 4. The convergent diagnosis

Four independent routes, four different failure modes on the surface, one diagnosis
underneath: **the object is counting-generic.** The Sidon bound is non-trivial exactly where
the counting threshold sits. The fold's lift multiplicity equals its counting prediction to a
percent. `N_sp` at `m=4` is Poisson with the density parameter, to four decades. The variety
route's crossover is where the Weil error meets the counting bound.

In every case the counting heuristic already predicts the truth, and the failure is that we
cannot *prove* the heuristic. This is the pseudorandomness statement of `THE_ROOT.md` §4.3,
now with four independent confirmations rather than as a suspicion. It also explains the
recurring complaint recorded in `PHYSICS_REALITIES.md` §4 — *our methods average, the question
is extremal* — from the other side: averaging methods reproduce the heuristic exactly, and the
heuristic is right, but reproducing it is not proving it.

**Consequence for strategy.** No internal structural argument has any visible purchase,
because there is no structure: every place we have looked, the object matches its own random
model. This is not an argument that the challenge is unprovable, but it is an argument that
the remaining moves are (i) an external arithmetic input strong enough to certify the
heuristic, or (ii) a proof technique that certifies pseudorandomness without exhibiting
structure. Nothing in the corpus currently supplies either.

**What is *not* closed.** The `m`-dependence — uniformity in `m` — remains untouched by
everything above, and every route that closed did so at fixed small `m` or by an argument
whose loss scales with `m`. The residue is unchanged: `γ*(n) = O(1/log n)`, uniformly in `m`,
with `m = n/2` now understood as the self-dual point where it is hardest.
