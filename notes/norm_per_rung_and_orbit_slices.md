# Combining the theorems: the 1/γ seen four ways, a norm-per-rung sharpening of the flip recursion, and the gas as a compound-Poisson of symmetry orbits

*2026-07-21, synthesis session (second orchestrator; the frontier agent holds
`heights_and_the_window.md`). Everything here is [DERIV — UNVERIFIED, needs adversarial audit]
unless marked. Companions: `heights_and_the_window.md` (§§1–8 there are the substrate),
`ess_shadow_framing.md` (Claim A, valuation classes), `nonlocalisation_theorem.md`,
`sieber_richter_measurements.md` (Exps 1–4), `THE_FORMULA.md`. Script for §2's checks:
`experiments/norm_rung_check.py` [MEASURED rows below are its output, run this day].*

*Purpose: not a tenth reformulation — three combinations of already-held results, one of which
(§2) changes a threshold exponent by ≈4× and moves the phase theorem from empty-at-deployed to
non-empty deployed strips, pending audit.*

---

## 1. One number, four appearances: every closure of the window costs 1/γ

The corpus holds four results whose "waste factor" is `1/γ`, derived independently:

1. **Non-localisation** (`nonlocalisation_theorem.md`): block-local arguments spend the whole
   constraint budget to pin one block — waste `1/γ`, forced.
2. **Composition bound** (`ess_shadow_framing.md` §4.2.4): `Λ_fibre ≤ (1+D_M)^{1/γ}` — the
   exponent is the max number of disjoint pieces, `n/(w+1) ≈ 1/γ`.
3. **Height threshold, flat form** (`heights_and_the_window.md` §2): `log₂p > (2/γ)(…)` — the
   resultant pays archimedean size at all `n` frequencies, harvests divisibility at `w`.
4. **SOS localisation degree** (`nonlocalisation_theorem.md` §3): `k ≈ 2(B−1) ≈ 1/γ`.

**These are one number.** The mechanism, in three lines:

> **[DERIV] The window `{1..w}` is an exact `γ`-slice of each low 2-adic valuation class.**
> The orbits of the Galois action `j ↦ cj` (`c` odd) on `ℤ/n` are exactly the valuation
> classes `V_s = {j : v₂(j) = s}`, `|V_s| = n/2^{s+1}`. The window meets `V_s` in
> `⌊w/2^s⌋ − ⌊w/2^{s+1}⌋ ≈ w/2^{s+1}` indices — **fraction `γ` of every class it meets**
> (classes `s ≤ log₂w`), and it meets none deeper. (Refines `ess_shadow_framing.md` §1.1
> corollary 3, which counted the rigidity-carrying constraints; this is the per-orbit density.)

So any Galois-stable completion of the window (needed to pair heights with divisibility —
`heights` §4) inflates it by `1/γ`; and dually, any domain-localisation must invert a
degree-`w` frequency object (non-localisation). Sharper, and useful as a mini-impossibility:

> **[DERIV — slice-invariance] No Galois-stable re-slicing of the resultant improves the
> exponent.** For any Galois-stable `T ⊆ ℤ/n∖{0}` (a union of classes), harvest/size is
> `|T ∩ W|/|T| ≤ γ`, with equality iff `T` is a union of window-meeting classes. Parseval +
> AM–GM gives `|N_T| = ∏_{j∈T}|f(ζ^j)| ≤ (nk/|T|)^{|T|/2}`, so the threshold from any stable
> `T` is `log₂p > (1/(2γ))·log₂(nk/|T|) ≥ (1/(2γ))·log₂k`. The `1/(2γ)` floor is
> slice-independent. **An improvement below `≈1/(2γ)` must either find divisibility at
> off-window frequencies or use non-Galois structure — and the only window-compatible
> non-Galois map is the fold** (`heights` §4: multiplier 2). This closes the "cleverer
> Galois-stable slicing" direction of `heights` §8.3(ii) and narrows that door to its
> off-window half.

**Fourier-dual reading** (record in THE_ROOT if it survives): the window is an *interval*.
An interval is maximally far from subgroup structure in both directions at once —
multiplicatively (its odd-orbit closure is everything: `heights` §4) and additively (its
Fourier dual has support `≥ n−w`, far beyond the Donoho–Stark floor `n/w`, because interval ⟹
degree bound ⟹ Vandermonde: `nonlocalisation` §1). The blocks are exactly the DS-uncertainty
extremisers. One line: **the condensate is the uncertainty-extremal matter the window cannot
see; the 1/γ everywhere is the uncertainty defect of an interval.**

---

## 2. The norm-per-rung sharpening of the flip recursion [DERIV — UNVERIFIED; the main claim]

### 2.1 The observation

The §8 recursion (`heights_and_the_window.md`) visits **exactly one valuation class per rung**:
rung `r` forces `Φ_{n_r} | f^{(r)}`, whose upstairs meaning is class `V_r`. But its per-rung
dichotomy applies the §1 *full-resultant* bound at scale `n_r` — paying archimedean size on all
`n_r` frequencies of the rung object while harvesting only the `⌈w_r/2⌉` odd window zeros. By
§1 above, the odd class `(ℤ/n_r)^×` is itself Galois-stable, so the rung decision can be made
with the **norm alone**:

> **Odd-class dichotomy [DERIV].** Let `f ∈ ℤ[X]`, `deg < n_r`, coefficients in `{−1,0,1}`
> with `k_r` nonzero, and `f(g_r^{j}) ≡ 0 (mod 𝔭)` for `j = 1..w_r` (`g_r` the order-`n_r`
> image of `ζ_{n_r}`). Then either `Φ_{n_r} | f` (exact antipodal symmetry — the fold
> descends), or `N := N_{ℚ(ζ_{n_r})/ℚ}(f(ζ_{n_r})) = ∏_{c odd} f(ζ_{n_r}^c)` is a nonzero
> rational integer with
> ```
>     p^{⌈w_r/2⌉}  ≤  |N|  ≤  (2k_r)^{n_r/4} .
> ```
> *Left:* every odd window `j` gives `v_𝔭(f(ζ^j)) ≥ 1`; valuations add over the product;
> `p` split ⟹ `v_p = v_𝔭` on `ℤ`. *Right:* Parseval `Σ_{j∈ℤ/n_r}|f(ζ^j)|² = n_r k_r`,
> AM–GM over the `n_r/2` odd-class factors. *Nonzero:* an odd-class zero in char 0 means
> `Φ_{n_r} | f` (minimal polynomial) — that is the other branch.

So rung `r` fires whenever `log₂p > (n_r/(4⌈w_r/2⌉))·(1+log₂k_r)` — versus the §8 rung
condition `log₂p > (n_r/⌈w_r/2⌉)(1+½log₂k_r)`. **Factor `4(2+log₂k)/(2(1+log₂k)) ≈ 2` per
rung, and the `(4/γ)` uniformization slack halves too.**

### 2.2 The theorem candidate

Same recursion as §8 verbatim (forced symmetry ⟹ descend the difference; `k` halves, `n`
halves, `w` halves, `γ` preserved; accumulate `Φ_{n/2^r}` over rungs; Claim A ⟹
block-constant; block-freeness one-sided ⟹ `f_D = 0`), with the rung dichotomy replaced:

> **Theorem candidate (large-p rigidity, norm-per-rung form).** `n = 2^v`, `w = γn`,
> `p ≡ 1 (mod n)`. If
> ```
>     log₂ p  >  max_r  (n_r / (4⌈w_r/2⌉)) · (1 + log₂ k_r)      (k_r = k/2^r, k ≤ min(2m, n))
> ```
> then every `E_w`-collision difference is constant on `μ_{d₀}`-cosets, `Λ_max = Λ₀ = O(1)`,
> and the block-free stratum is `E_w`-injective. Uniform in `m` and `z`.
>
> **Headline form:** the max is rung 0 up to floor slack, giving `log₂p > (1/(2γ))(1+log₂k)`
> — **exact when `w = 2^a` or `3·2^a`**; in general the deep-rung floor slack (≤ 2×) is
> absorbed whenever `k ≤ w²/8` (true throughout: at constant `γ`, `w = γn ≫ √n ≥ √k`; at the
> endpoint likewise for `n ≥ 2^{10}`), because the slack rungs have `log₂k_r` reduced by
> `≈ log₂w`. In `log_n p` units: **exponent `c* ≈ 1/(2γ)`, versus §8's `2/γ` — factor ≈ 4.**

Echo worth recording: the residual sensitivity to the 2-adic position of `w` is the same
phenomenon as `subdomain_johnson.md` §2's `k_max` dependence — the third appearance of "the
2-adic position of `w` sets the constant".

### 2.3 Convention checks [MEASURED, `experiments/norm_rung_check.py`]

On every block-free same-fibre pair found (~1,400 pairs): `n=16, p=17` (`w=3`: `m=4,5,6`;
`w=4`: `m=6`), `n=16, p=97` (empty, as the measured death predicts), `n=32, p∈{97,193},
w=3, m=6`:

- window vanishing mod `p`: **0 violations**; exact-antipodal pairs correctly route to the
  `Φ_n | f_D` branch (8/120 at the smallest cell, 0–2% elsewhere);
- `p^{⌈w/2⌉} | N`: **holds for every non-exact pair** (0 failures);
- `|N| ≤ (2k)^{n/4}`: **holds for every pair**, max `log|N|/log bound = 0.94` at `p_min=17`,
  `0.85` at `n=32, p=97`, `0.82` at `p=193`.

The last row is a finding, not just a check: **the p_min gas runs at 82–94% of its
archimedean budget.** The gas is norm-budget-limited — direct mechanistic confirmation that
the height budget is what kills it as `p` grows (the same picture as Exp 4a's `r ≤ 0.27`
depth-slack, in the sharper norm normalization).

### 2.4 The phase table — deployed strips are no longer empty [MEASURED = computed exactly]

`γ*` = phase boundary (theorem covers `γ > γ*`, useful below Johnson 0.207), `k = n` (fully
`m`-uniform):

| field | `n` | new `γ*` | §8 `γ*` | covered strip |
|---|---|---|---|---|
| Goldilocks (2^64) | `2^16` | **0.133** | 0.563 | (0.133, 0.207) |
| Goldilocks | `2^20` | **0.164** | 0.688 | (0.164, 0.207) |
| Goldilocks | `2^24` | **0.195** | 0.813 | (0.195, 0.207) |
| BabyBear / KoalaBear (2^31) | `2^10` | **0.178** | ~0.78 | (0.178, 0.207) |
| BabyBear / KoalaBear | `2^12` | 0.210 | ~0.91 | empty |

Under §8's threshold every deployed row is empty (`γ* > 0.207` throughout) — resolving
`heights` §7(f) *negatively for §8 as stated*. Under the norm-per-rung threshold,
**Goldilocks at deployed domain sizes covers a real sub-strip of the open window
(0.125, 0.207), Johnson-free territory** — `Λ_max = Λ₀` there, uniform in `m`, if the
derivation survives. Restricting to small rate improves it further (`k ≤ 2m`). Per
`milestone_calibrated.md` ("no unconditional improvement past Johnson is known for ANY
specific RS evaluation set"), this would be the first deployed-parameter instance. Which is
exactly why it must not be believed before audit.

### 2.5 What to audit, and kill-tests

Audit points, in the order I would attack them: (i) the AM–GM step silently uses the *full*
Parseval mass `n_r k_r` to bound the odd-class sum — correct as an upper bound, but check no
factor hides in `Σ_{odd}|f|² = (n_r/4)Σ_e(c_e − c_{e+n_r/2})²`; (ii) `v_p(N) ≥ ⌈w_r/2⌉`
needs the odd window indices to be *distinct elements of* `(ℤ/n_r)^×` — yes, they are odd
residues `< n_r` — and needs no double-counting against ramification (`p` split, `e=f=1`);
(iii) the floor-slack absorption in 2.2 (`k ≤ w²/8` condition) is my own bookkeeping,
re-derive; (iv) the inherited §8 rung step (descent equivalence, nonzero preservation) is
audit-pending in `heights` §6 — this note stands on it.

Kill-tests (measurement agent): the random model predicts zero gas above *its own* death
threshold `p ≈ C(n,m)^{2/w}`, which sits **below** the theorem's threshold in every cell
(`(1/(2γ))(1+log₂k) ≥ 2H/γ`-ish always) — so no existing measurement can contradict the
theorem, and a straddling run only checks conventions. The decisive test is the derivation
itself plus one cheap consistency cell: `n=16, w=4, k≤12` gives threshold `p > ~578`; MITM at
`p = 1153` must show zero block-free collisions (it will, already by randomness; a *nonzero*
finding would kill the theorem and much else).

### 2.6 Filter verdict (HANDOFF §3b)

1. `γ → 1/log p` endpoint: threshold recedes to `p > n^{Θ(log n)}` — same verdict as §8.5:
   a `(γ,p)`-phase theorem, not an endpoint attack. The endpoint still requires the
   off-window half of door (ii), now isolated by §1's slice-invariance.
2. No equidistribution anywhere: passes.
3. Beats Johnson at `B = 4`: in phase, radically — and the phase now reaches deployed
   Goldilocks cells (2.4). Passes, `p`-conditionally.

---

## 3. The gas is a compound Poisson of symmetry orbits — one generative model for every measured statistic

*Combines: THE FORMULA (capacity term), move–sector lock (`sieber_richter_measurements.md`
Exp 1 [DERIV+MEASURED]), Exps 2–4, orbit quantisation (`THE_FORMULA.md` §4; z=0 orbit-Poisson
was flagged in commit `2c1f281`).*

**Model (three components).**

1. **Condensate:** deterministic, exact — the seed formula. Lives at `z = 0` and its
   arithmetic translates.
2. **Gas:** a Poisson point process on configurations with the capacity intensity
   `λ = (#admissible block-free)/p^w` per fibre, *clumped into atoms = orbits of the
   stabiliser of the sector of `z`* (move–sector lock: the stabiliser acts on each fibre, so
   gas arrives in whole orbits). Bulk: trivial stabiliser, atoms of size 1. Short sector:
   antipodal stabiliser, atoms of size 2. `z = 0`: full rotation group, atoms of size `n`
   (mod short-orbit corrections).
3. **Residual:** a `z=0`-sector intensity excess `λ₀(p)/λ_bulk`, not predicted by 1–2.

**What it explains, quantitatively, from the measured tables:**

| measured (Exp 3 / THE_FORMULA) | model prediction | verdict |
|---|---|---|
| bulk Fano 0.89–1.00, max ≤ Poisson-EV, every cell | atoms size 1 ⟹ Fano 1 (minus occupancy correction) | ✓ |
| short-sector Fano **2.07** (`n=32, m=16, p=97`) | atoms size 2 ⟹ Fano ≈ 2 | ✓ — the "antipodal enrichment" is a *compound-Poisson atom-size signature*, not an anomaly |
| z=0 gas counts 480, 128, 96, 32 (multiples of 32); the `n=32` excess `= n` exactly | atoms size `n` ⟹ counts quantised in orbits | ✓ (16 = short-orbit exception, as recorded) |
| all-z pair death `n=32, m=8, w=3` between 3041 and 12097 | total pairs `≈ C(n,m)²/p^w = 1` at `p ≈ 4700` | ✓ quantitative |
| `w=5` z=0 gas identically zero at all `p ≥ 97` | `λ ≪ 1` already at `p_min` | ✓ |
| z=0 excess over bulk at `p = 97,193` (`P ≈ 10⁻¹⁸`), dead by 257 | **not predicted** — this is component 3 | the isolated anomaly |
| sub-Poisson Fano 0.65 at high occupancy | needs the fixed-total (multinomial) correction — refinement, not contradiction | open detail |

**Why this is a better model of the problem, not just of the data:**

- **(R★)/formula-completeness gets an empirical referent.** "Is there a third term?"
  becomes: *is component 3 bounded?* Everything else in the phenomenology is now components
  1–2, which are theorems-plus-Poisson. The entire unexplained content of the problem, as
  measured, is one function `λ₀(p)` at one sector, dead by `p ≈ 257` at `n = 32`.
- **It explains *why the max lives in deep sectors* mechanistically:** symmetry does two
  jobs — it builds the condensate (component 1) *and* it clumps the gas (component 2), and
  clumping raises maxima at fixed mean. The worst case of (R★) is the deepest sector because
  that is where the atoms are largest. This upgrades "gas confined to zero/short sectors
  [MEASURED]" from an observation to a consequence.
- **Testable next:** fit `log₂ p*_gas` (gas-death prime) against `H(μ)/γ` across the
  measured cells (`p_min` discipline; not `w=2`). Model predicts the capacity law
  `log₂ p* ≈ c·H(μ)/γ` with `c ∈ [1,2]`, sector-corrected. If the fit holds, the *true*
  phase boundary of the problem is the capacity boundary — i.e. the conjectural target
  exponent for any proof is `c* = O(H)` in `log_n p` units, against §2's proved `1/(2γ)`:
  the remaining distance, as one number.

**Conjecture worth stating (checkable in existing fibre tables):** `Λ_max(z)` is attained on
the zero/short sectors at every measured cell. If proved, (R★) reduces to the zero sector,
where the recursion is *one-sided* — members are their own accidents, `f_M ∈ {0,1}`,
`‖f_M‖² = m` — and the §2 threshold improves to `(1/(2γ))(1+log₂ 2m)` with no pair argument
at all, plus free `n`-quantisation from rotation.

---

## 4. Sector depth interpolates between bulk and z=0 [DERIV, small but unifying]

The short sector satisfies `z_j = 0` for all odd `j ≤ w`. So a short-sector *member* `M`
(not a difference) already satisfies the odd-class hypothesis of §2's dichotomy with
coefficients in `{0,1}`: above the flat threshold, `Φ_n | f_M` — **`M` is forced to be a
union of antipodal pairs** — and `M` descends one rung, carrying `z` to its even part on
`μ_{n/2}`. If the descended `z` is again short, repeat. Define the **sector depth** of `z` as
the number of consecutive descents; then:

> Above the §2 rung thresholds, members of a depth-`r` sector are forced antipodally
> symmetric to depth `r`; bulk = depth 0 (no forcing); `z = 0` = full depth (forced union of
> `μ_{d₀}`-cosets = pure condensate, gas zero).

One statement now contains: the bulk having no gas structure (Exps 1–3), the gas's
confinement to deep sectors, the antipode construction of Exp 2 landing in the short sector,
and the z=0 case of §2. The sector stratification *is* the partial-recursion stratification.

---

## 5. Minor recordings (dead ends and language, so nobody re-walks them)

- **Fold = norm map of the function-field 2-tower.** On locators,
  `σ_M(X)·σ_M(−X)·(−1)^m = σ_{M²}(X²)`: folding a configuration is the field norm
  `𝔽_p(X)/𝔽_p(X²)`. The recursion in locator language: collision differences trivialise down
  the norm tower. Language only — recorded because door (ii)'s off-window half, if it exists,
  plausibly lives on this side (the window congruence sits at the place `∞`, and locators are
  `S`-units for `S = μ_n ∪ {∞}`; Λ_z = # squarefree `μ_n`-supported `S`-units in a congruence
  class mod `∞^{w+1}`). Per HANDOFF §3: no inequality attached — do not develop without one.
- **Mason–Stothers on the locator pair: dead, direction error.** With `h = gcd`,
  `u = σ_M/h, v = σ_{M'}/h`: `uv | X^n−1` squarefree, `deg(u−v) ≤ t−w−1` re-derives the
  separation lemma and nothing more; Mason's inequality points the wrong way (it needs small
  radicals, `u−v` is generic), and its char-`p` exception clause is Frobenius = THE_ROOT
  again. Two lines, closed.
- **All-classes-at-once dichotomy is weaker than the fold recursion.** Taking `T` = all
  window-meeting classes in §1's slice bound gives threshold `(1/(2γ))log₂k` (marginally
  better than rung 0) but the dichotomy branch only says *some* class is exact — it cannot
  name the top one, so it does not fold; case-splitting re-runs on shrinking `T` and loses to
  the recursion's `k_r`-decay. The fold's `k`-halving is what makes class-by-class optimal.

---

## 6. Net, and tasks

1. **[DERIV]** The window is an exact `γ`-slice of every low valuation class; slice-invariance
   pins the Galois-stable floor at `1/(2γ)` and narrows `heights` §8.3(ii) to its off-window
   half. Candidate for merging into THE_ROOT after audit.
2. **[DERIV — UNVERIFIED]** Norm-per-rung recursion: threshold `(1/(2γ))(1+log₂k)`, ≈4×
   below §8; convention-checked on ~1,400 real pairs (0 failures; gas runs at 82–94% of its
   norm budget at `p_min`); **phase now covers deployed Goldilocks strips (0.133–0.195,
   0.207)**. → *Theory agent: adversarial audit against §2.5's list, jointly with the §8
   re-audit it depends on.*
3. **[MODEL]** Compound Poisson with stabiliser-orbit atoms explains bulk Fano ≈ 1, short
   Fano ≈ 2.07, z=0 orbit quantisation, and the pair-death threshold quantitatively; the
   entire unexplained residue of the measured phenomenology is one sector-intensity `λ₀(p)`.
   → *Measurement agent: fit `log₂p*_gas` vs `H(μ)/γ`; check the max-in-deep-sector
   conjecture in existing fibre tables; both cheap.*
4. **[DERIV]** Sector depth = partial-recursion depth; z=0 gets the one-sided `{0,1}`
   recursion with threshold `(1/(2γ))(1+log₂2m)` and free orbit quantisation.
5. Dead ends recorded: Mason–Stothers on locators; all-classes dichotomy; Galois-stable
   re-slicing (provably ≥ `1/(2γ)`).
