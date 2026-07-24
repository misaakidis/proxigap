# Prize-range C1 — approach review and new directions

*2026-07-24. After dense-band Exc_B + mid-band SOFT_B. Lenses: number theory,
information theory, physics. C1 [OPEN].*

Parents: `c1_rethink_midband.md`, `b_exception_certificate.md`,
`softb_2473_diagnose.md`, `a1_newton_gauss_S.md`.

---

## 1. Audit of the current approach

### Solid (keep)

| item | why |
|---|---|
| Windowed L4 ⟺ Fano headroom vs remainder | exact identity, master reduction |
| `ε=δ+η`, coset collapse of `A(0,v)`, `A=B∗B` | derived + checked |
| Newton from `π_k=S(kv)`; Plancherel `ΣS=−1`, `ΣS²=p−N` | derived + checked |
| `G(λs₁,λ²s₂)=G(s₁,s₂)` ⇒ max = one μ_n-orbit | derived; unifies ★ and SOFT_B |
| Finite-census strategy for fixed prize `(n,m)` | dens band is finite, not Weil-asymptotic |
| Dense-band max certificate `Exc_B={★}` | max OK at ★; L4 path fails |

### Three weaknesses

1. **poisMax ignores the symmetry it discovered.** Every fibre value is
   `n`-fold degenerate (μ_n orbits), so the field has only `N_z/n`
   independent sites. Honest baseline:

       poisMax_orb := λ + √(2 λ log(N_z / n)).

   This is *smaller* than the current `poisMax`. At ★: ≈1230 vs 1261, while
   `N̄=1246` — so ★ would *exceed* the corrected baseline. The dense-band
   certificate is right as stated, but the baseline is generous. Settle
   bookkeeping before the paper.

2. **Census is enumeration-bound for no good reason.** `G` is computable by
   DP over the `n` elements: `dp[j][(s₁,s₂)]`, cost `O(n·m·p²)`, no subset
   enumeration. For `(32,8,353)` that is ~60M ops (seconds). Unlocks the
   entire `C>1.2e7` caveat including `(32,16,p)`. The `C≤1.2e7` restriction
   was never necessary.

3. **Two diseases, one toolkit.** The ★ ladder (axis, η, cosets) is a
   `v`-axis theory; `(24,7,73)` is M-heavy and off-axis. Axis machinery
   says nothing about it. The right generalization is the full-plane
   scaling collapse — see (D1).

---

## 2. Directions

### Number theory / algebra

**(D1) One framework for both diseases: full-plane scaling + Newton majorant.**

The step banked for `A(0,v)` works on the whole dual plane. Substituting
`a ↦ λa`:

    A(λu, λ²v) = A(u,v),

so `A` takes only ~`(p²−1)/n` distinct values. On each dual orbit,
Newton–Girard applies with power sums

    π_k(u,v) = Σ_{a∈μ_n} ψ(k(ua + va²)),

a character sum with quadratic argument on the torus. Completing over
characters trivial on μ_n gives twisted quadratic Gauss sums
`Σ_x χ̄(x)ψ(ux+vx²)`, each `≤ 2√p` by Weil. So

    P(u,v) := max_k |π_k| ≲ 2√p

unconditionally, everywhere in the plane — not just the axis.

**(P1 — specific lemma to prove.)** From Newton, by induction, `|e_j|` is
dominated by the coefficients of `(1−t)^{−P}`:

    |B(u,v,j)| ≤ [t^j] (1−t)^{−P} = C(P+j−1, j),
    |A(u,v)|  ≤ Σ_j Ê_j Ê_{m−j} = C(2P+m−1, m)     (Vandermonde).

Refined form: `|A| ≤ [t^m] exp(2 Σ_k |π_k| t^k / k)` using individual
`|π_k|` along the walk. Sanity at ★: `P=6.93` ⇒ `|A| ≤ ~1.9·10⁵` vs actual
`6.2·10⁴` (factor ~3 loose), but beats trivial `C(N,j)` by ~4× and is
*pointwise over the whole plane* — feeds both κ₄ (via axis) and **M**
(via `Σ|A|²` over dual orbits). So (A2) gets the same treatment as (A1).

**Test:** run the refined majorant over the dens≥6 census; ★ and
`(24,7,73)` should be the residue.

**(D2) Lee–Yang / unit-circle zeros.**

`∏_a (1 + t ψ(va²+ua))` has **all zeros on the unit circle** (unimodular
factors). So `B(·,j)` are coefficients of a unimodular-root polynomial —
coefficient growth `K(j)` is controlled by the *angular discrepancy* of
the root multiset `{(va²+ua)/p}` via potential theory (Erdős–Turán both
ways). ★'s alternating lock is literally roots clustering near `−1`.

**Test:** compute root discrepancy on the worst coset across the census;
correlate with `K_eff`. If tight, the proof target becomes equidistribution
of `{v a² mod p : a∈μ_n}` — classical.

### Information theory

**(D3) Rényi-entropy ladder instead of one fixed moment.**

`F` controls collision entropy `H₂`, `κ₄` controls `H₄`, C1 max is `H_∞`.
Taylor-(B) is “certify `H_∞` from `H₄`.” No reason to stop at 4:

    N̄ − λ ≤ inf_k (N_z · m_{2k})^{1/(2k)}.

Optimize `k` per cell. At ★, `m₄` is inflated by the one orbit; higher
moments may still certify `N̄≤poisMax` where `k=2` fails.

**Test (cheap):** compute `(N_z m₆)^{1/6}`, `(N_z m₈)^{1/8}` at ★ and
`(24,7,73)`. If some `k` works, the certificate becomes a
moment-interpolated L-ladder with no Exc_B.

**(D4) Method of types / two-entropy liquid predicate.**

`G/C` is an empirical distribution on `F_p²`; `F<1` = sub-Poisson =
negative excess `H₂`. Observed dichotomy (F<1 ⇒ max OK, except one
M-heavy cell) suggests a *two-entropy* condition: Fano on the fibre
**and** Fano on the *orbit-quotient* field `g_O` (orbit heights).
`(24,7,73)` should fail the quotient condition (whole excess on one
off-axis orbit).

**Test:** compute Fano of `{g_O}` across dens≥6; conjecture: quotient-Fano
separates all condensates including `(24,7,73)` with no exceptions.

### Physics

**(D5) Free-fermion gas.**

`∏(1+t ω_a)` is the grand-canonical partition function of `N` fermionic
modes with U(1) phases; `B(v,j)` is the canonical `j`-particle partition
function; Newton–Girard is the boson–fermion correspondence.

| regime | physics | math |
|---|---|---|
| liquid | phases equidistributed (Fermi sea) | coefficients cancel |
| ★ | staggered condensate (bias toward `−1`) | alternating `e_j` lock |
| FALSE | coherent buildup | monotone ↑ `K(j)` |

“When does a fermion gas with algebraic single-particle phases develop a
condensate?” has a sharp finite answer via the discrepancy/potential
theory in (D2) — the two lenses converge on the same lemma.

**(D6) Orbit gas model.**

Since max is always one μ_n-orbit, model the `ν ≈ N_z/n` orbit heights as
the fundamental degrees of freedom (iid Poisson(`nλ`) scaled). Exc
prediction = orbit-height z-score. Also *fixes* weakness (1): state C1 max
on the quotient with `log(N_z/n)`, re-run both certificates under the
corrected baseline — ★'s status may honestly change from “max OK” to
“marginal.”

---

## 3. Ranked next actions

| # | action | type | cost | status |
|---|---|---|---|---|
| 2 | (P1) Newton majorant lemma + census, full plane | proof + test | done | **[EMP]** formulas; **[REFUTE]** as max cert — see `c1_newton_majorant.md` |
| 4→ | (D6) orbit baseline | bookkeeping | done | **[EMP]** ★ flips |
| 5→ | (D4) quotient-Fano | test | done | **[REFUTE]** F_bulk; use `z_max` |
| 1 | DP point-count (kill `C≤1.2e7`) | infra | done | **[EMP]** 285 cells |
| → | prove `F<1∧z≤4.5⇒max OK` or (D2) discrepancy→effective P | proof | done | **both [REFUTE] as stated** — `c1_spike_discrepancy.md` |
| 3 | (D3) moment-interpolation at soft Exc | test | done | **[REFUTE]** vs poisMax on Exc |
| 6 | (D2) discrepancy ↔ `K_eff` | test → proof | done | D* weak; ET≡`|π_k|` already known |

Spike/`z≤4.5` is tautological on most of the band; D* does not separate;
var_frac↔Exc is also tautological (`c1_rethink_concentration.md`).

**P0 now:** prove HC₂ / M-Wick via **phases of B_ξ** (angular 4-linear form)
or U-stat Hoeffding kernels — dual `|B|` mass/Gowers **refuted** as separators
(`c1_gowers_wick.md`). Target still `κ₄≤3(Fλ)²` / `E₄≤3S₂²` off `(24,7,73)`.

---

## 4. Status map (unchanged facts)

| claim | status |
|---|---|
| Dense-band **max** (old poisMax) | certificate-done (`Exc_B={★}`) |
| Dense-band **uniform L4** through ★ | optional / empirically blocked |
| Prize-range **C1 max** (dens≥6) | open — mid-band `Exc_max` |
| Quotient-corrected poisMax | **[OPEN]** — may reclassify ★ |
| Full C1 (all bands + period Lemma-X) | open; separate spine |

C1 [OPEN].
