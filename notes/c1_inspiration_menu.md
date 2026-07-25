# Inspiration menu — math toward Conj:SA / the prize

*2026-07-24. Research menu for arithmetic self-averaging. Parents:
`c1_rethink_self_averaging.md`, `c1_map_inspires_math.md`, tex Part I §§10–13,
`variance_of_excess.md`, `our_hamiltonian.md`, `self_averaging_gate_after_two_tracks.md`.
C1 / Conj:SA [OPEN].*

---

## 0. Context (read first)

**Prize-facing object (Part I):** quenched excess of the parabola count on `μ_n`

```text
P(t,u) = Σ_{a∈μ_n} e^{2πi(ta+ua²)/p}
Rk3 = (1/p²) Σ |P|⁶ = Dk3 + Exc ,   Dk3 = 6n³−9n²+4n
Conj:SA:  Exc(2^v;p) ≤ C·8^v   (p≡1 mod 2^v, p≍4^v)
       ⟺ Rk3 ≤ C'n³ at n≍√p
```

**Best-looking paths** (from rethink): (A) pointwise `max|P|≪√(n log n)` with
1-log tax; (B) `Var_p[Exc]` almost-all; (C) sixth moment past the extremal
barrier `{m₂,m₄,max}`. Soft dens≥6 / Wick / `c111d` is a **cousin Exc
rehearsal only** — not Conj:SA.

**How to use this note:** each item names math to import + a concrete first
step, grounded in our objects (`P`, `Rk3`, `Exc`, tower `n=2^v`, `H(δ)`).
Analogy tags are inspiration; load-bearing claims must become `[DERIV]` /
`[THM]` on arithmetic objects. Do not re-open Soft π₁ microscopy as P0.

**Related scripts / notes:** `excess_variance.py`, `c1_part1_sa_snapshot.py`,
`r1_weingarten_exact.py`, `variance_of_excess.md`, Part I `11-boundary.tex`
(extremal barrier + emp `max|P|≈√(n log n)`).

---

## Menu (≈ ordered by directness to prize targets)

### 1. Cyclotomic / Chebotarev — sparse-Exc mechanism (most theorem-shaped)

Every non-diagonal solution is a relation in `ℤ[ζ_n]` that vanishes mod `p` but
not in char 0 — i.e. `p` divides the norm of a **nonzero** cyclotomic integer
`α_{(a,b)}` (difference of power sums). So `Exc(p)>0` is a
divisibility/Frobenius condition, and each pair `(a,b)` contributes to only
`O(log N(α)/log p) = O(n log n / log p)` primes. That automatically gives the
annealed scale and a sparse-family shape.

- **Import:** effective Chebotarev with growing conductor (Lagarias–Odlyzko),
  Kowalski large sieve for Frobenius, pair correlation of splitting conditions.
- **Concrete:** write `Var_p[Exc]` as a double sum over pairs
  `((a,b),(a',b'))` of joint-splitting densities; the diagonal reproduces `Ē`;
  the question becomes whether joint densities factorize. Under GRH-type inputs
  this is a computable program — and it is exactly the “family grows with
  conductor” wall stated in Part I, but now in Galois language where sieve tools
  exist.
- **Attacks:** path (B) variance / almost-all; sparse Exc family for Conj:SA.
- **Progress (2026-07-24):** `notes/c1_chebotarev_exc.md` §§1–9 +
  `notes/c1_fold_sieve.md` + `notes/c1_wboth_n32.md` +
  `c1_chebotarev_{probe,char0_census,oddpart}.py`, `c1_fold_sieve.py`,
  `c1_wboth_census.py`.
  Hot packages = monoprime Norm Aut-orbits; carrying-ready types are rare
  (~1–4%) and **~95–99% have odd_part below `n²`**; n=16 fold-correct
  predictor is exact (TP/TN). **Fold sieve:** among window-monoprime reps,
  only **~0.5%** pass (`q|Nβ` on `both`; `auto2`/`fold_char0` automatic);
  at `n=16`, **0/5408** window-`both` have `q|Nβ`; at **n=32 full census**
  (`1.15M` reps): **`W(32)=608`** (`W_auto=224` from **7 fold_char0** closed
  forms `c1_automatic_norms.md` §3; sparse `v₂∈{9,10}` recovers them
  exactly §3.3; **`W_both=384`** from 4
  square-linked types at `q∈{1217,1249,1409,2113}` with **closed forms**
  `c1_wboth_n32.md` §1.1); `P(q|Nβ|both)=0.33%`.
  **n=64 carrying GT:** 3 window primes host all packages;
  `W_auto≥192` (`V_auto2={32}`, fold `{24}=3n/8`), `W_both≥832` (all
  equality), `W≥1024` (`W/n≥16`) — `c1_automatic_norms.md` §3.5.
  Sparse ≤5 alone missed auto2; `V` revised to shallow/deep fold regimes.
  **Square-link:** Thm H `|Nβ|=M_{n/2}²`; fold OK ⟺
  `|Norm(N_rel)|=|Norm(α_η)|` (Ker of half-field Norm) —
  `c1_square_link.md` §§6–7. Equality is common (5–16%); rarity is the
  window cut. **Equality Norms at n=16:** only 14 values, 5 odds, all
  `<n²` with **closed forms** (`c1_equality_norms.md` §1.1) — `W_both(16)=0`
  by list geometry. Conj:SA ← Lemma F + Lemma I + `K≪n²`.

### 2. Theta sums / quantum chaos — sup-norm technology for `max|P|`

`P(t,u)` is a restricted theta/metaplectic sum; `max|P| ≪ √(n log n)` is a
**sup-norm problem for an arithmetic eigenfunction** (quantum cat maps,
Kurlberg–Rudnick; Bourgain toral eigenfunction bounds).

- **Import:** the **Iwaniec–Sarnak amplifier**. Symmetry to amplify over: the
  `μ_n`-dilation orbit on `(t,u)` (orbits of size `n`, on which `|P|` is
  constant). An amplified second moment over the orbit could beat the
  Weil-completion balance at `n≍√p`.
- **Concrete:** try a short amplifier `Σ_λ c_λ P(λt, λ²u)` for `λ∈F_p^*`
  (not merely `μ_n` — that action leaves `P` invariant) and compute the
  amplified moment via DP / FFT; even a `n^{1/4}` saving beats the current
  stalemate.
- **Progress (2026-07-24):** `notes/c1_amplifier_maxP.md` +
  `c1_amplifier_{probe,is}.py`. **μ_n-dilation vacuous** (`P(ζt,ζ²u)=P`).
  **`F_p^*`-dilation works** (L2 ratio `=1`, peak cancels). **IS/structured
  weights tested [EMP]:** Fejér worse, char twist ≤8% proxy win, no log
  removal — flat best/tied. Dual or §3 AFE needed [OPEN].

### 3. Landsberg–Schaar / approximate functional equation — critical-line reading

Gauss-sum reciprocity makes the quadratic phase self-dual; `n≍√p` is the
**self-dual point** of the completion↔restriction trade-off — structurally the
critical line of `ζ`, where Hardy–Littlewood’s approximate functional equation
(two short sums of length `√p`) replaces one long sum.

- **Import:** AFEs for theta sums; van der Corput iteration at the fixed point.
- **Concrete:** derive an AFE for `P(t,u)` splitting into two length-`√p` pieces
  plus an error; Kusmin–Landau-type treatment of the dual piece is a **new
  input** the extremal barrier does not forbid (beyond `{m₂,m₄,max}`).
- **Attacks:** path (A)/(C) — possible log-removal or sixth-moment input.

### 4. Harper / Aubry–André criticality — *why* the log is there

Empirical `max|P| ≈ √(n log n)` is what a **critical (multifractal) state**
gives — Harper model at self-dual coupling. Our critical density is a
commensurability point between the multiplicative lattice `μ_n` and the additive
torus.

- **Import:** multifractal analysis of `|P|²` (moment scaling exponents `τ(q)`).
- **Concrete (cheap, decisive):** compute `Σ|P|^{2q}` scaling for `q=1..5`
  across the tower; if `τ(q)` is genuinely nonlinear, the log in the max is
  *intrinsic* and the pointwise route’s tax cannot be removed — decide whether
  to hunt route 3 or accept the log.
- **Attacks:** strategy fork for path (A).

### 5. Half-wormholes / factorization — quenched-vs-annealed template

`Rk3 = Σ_z G(z)²` is a two-replica partition function; diagonal `Dk3` is the
disconnected saddle, `Exc` the wormhole. Conj:SA is *literally* the
factorization problem: does one instance (fixed `p`) behave like the ensemble?

- **Import:** Saad–Shenker–Stanford–Yao **half-wormholes** — for a single SYK
  instance, the ensemble wormhole is replaced by an instance-specific term whose
  fluctuation self-averages. Shape:
  `(single)² = (ensemble avg) + (oscillating remainder with extra cancellation)`.
- **Concrete:** seek `Exc(p) = Ē + R(p)` where `R(p)` is a character sum over
  the conspiracy locus (Chebotarev fluctuating term of §1). Half-wormhole
  literature suggests the structure of “remainder cancels for a fixed instance.”
- **Attacks:** path (B); structural template for Conj:SA. Tag: `[ANALOGY]` until
  arithmetic identity is written.

### 6. Tower martingale — self-average along `v`, not along `p`

The no-transfer obstruction (`self_averaging_gate_after_two_tracks.md`) killed
concentration over the **prime** axis (no i.i.d. blocks). Untouched extensive
axis: the **tower** `n=2^v`. New relations at level `v` are governed by fresh
characters of order `2^v`; char-0 rigidity forces new-level relations to be sparse.

- **Import:** Azuma/martingale along a filtration; Guerra-style interpolation in
  `v`.
- **Concrete:** define `F_v(p) = log(1+Exc(2^v;p))` and measure increments
  `F_v − F_{v−1}` at fixed `p`-column. If increments are uniformly bounded
  (“new relations are sparse”), Azuma along the tower concentrates for
  individual primes — a proof shape that dodges the banked obstruction.
- **Attacks:** quenched Conj:SA without prime-axis concentration.

### 7. Chen–Stein Poissonization — upgrade the gas picture to a theorem

Two-fluid: condensate (forced antipodal, Lam–Leung, exact) + gas (accidents).
Measured `Exc = n·K(p)` with `K` = accident-orbit count; `relvar(K)` not
obviously →0. Independent orbits would give `relvar ~ 1/E[K]`.

- **Import:** **Chen–Stein** for locally dependent indicators — TV distance to
  Poisson with explicit error from the dependence graph (orbits sharing
  cyclotomic factors).
- **Concrete:** build the dependence graph of accidents empirically (which
  orbit pairs co-occur across `p`), then apply Chen–Stein: either almost-all
  Poisson law for `K(p)` with error, or *locate* the dependence that blocks it
  (conspiracy structure Conj:SA must tame).
- **Attacks:** path (B); two-fluid → theorem candidate. See
  `variance_of_excess.md`.

### 8. Holographic screen / RT transition — rigidity curve as min-cut

Syndrome map `E_w` is a holographic screen: bulk = subsets `M`, boundary = `w`
syndromes. Fibre entropy `S(w) = log(max fibre)` vs window `w` should show an
RT-like transition at `w=κ` (Part I diag-below-`w`: `κ≤w` ⇒ singleton fibres).

- **Import:** QEC in holography (HaPPY, complementary recovery) — list-decodability
  *is* bulk reconstruction. Tag: `[ANALOGY]` for physics; the transition statement
  can be pure math.
- **Concrete:** map `S(w)` exactly across cells; sharp convexity/transition would
  be an unconditional theorem (“entanglement wedge” of the syndrome code); failure
  modes mark the melting curve.
- **Attacks:** rigidity / melting bookkeeping; list interface (Part II).

### 9. Entropy language — AEP over the tower

`Λ_max = H_∞`, `Rk3` = Rényi-2 of the `m=3` fibre law; the one-log residue is
precisely `H_2 → H_∞` conversion (smoothing). Self-averaging ≈ AEP for the fibre
distribution along the tower.

- **Import:** smooth Rényi entropy (Renner); Fekete subadditivity for entropy rate
  along `v`.
- **Concrete:** check `H_2(v+1) ≤ 2 H_2(v) + c` empirically; if it holds, an
  entropy-rate limit exists and the question becomes its value — reformulation
  that can absorb §§6–7.
- **Attacks:** unify mean→max residual with tower SA.

### 10. RMT sixth moment — quantify the Weingarten defect

`r1_weingarten_exact.py`: RMT predicts the Gaussian sixth moment; `Exc` is the
deviation. Arithmetic quantum chaos (Kurlberg–Rudnick cat-map value distributions)
proves related moments.

- **Concrete:** state exact “RMT + defect” decomposition of `Rk3` and see which
  defect terms are killed by the **admissible selection rule** from Part I’s
  spectral formulation — sixth-moment analogue of which Wick contractions survive.
- **Attacks:** path (C) bookkeeping; extremal-barrier honesty.

---

## Suggested priority

| Priority | Item | Why |
|---|---|---|
| **P0a** | §2 amplified sup-norm | existing machinery → path (A) |
| **P0b** | §1 Chebotarev variance | existing machinery → path (B) |
| **cheap fork** | §4 multifractality | decides if log is removable |
| **original shape** | §6 tower martingale | dodges banked prime-axis obstruction |
| structure | §§5, 8, 9 | templates / guardrails (`[ANALOGY]` until arithmetized) |
| gas→thm | §7 Chen–Stein | two-fluid quantifiable |
| deep bet | §3 AFE | new analytic input past extremal barrier |
| bookkeeping | §10 Weingarten | keep sixth-moment honest |

**Do not:** spend P0 on Soft dens≥6 Wick / `c111d` / `P²R` (cousin only).

C1 / Conj:SA [OPEN].
