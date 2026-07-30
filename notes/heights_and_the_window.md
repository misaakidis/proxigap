# Heights against the window: a resultant dichotomy, a large-p rigidity theorem, and what PV-absence really says

*2026-07-21, orchestrator session. Everything here is [DERIV — UNVERIFIED, needs adversarial
audit] unless marked. Companion to `sweep32_consequences.md` (the depth inequality §1 is the
k-side sibling of §1 below). The candidate thesis of this note: **the fifth source of inequality
is height theory** — archimedean size against p-adic divisibility — the one mechanism that never
consumed Galois rigidity and therefore never lost it to the rank collapse.*

---

## 1. The window-zero dichotomy [DERIV]

Setting: collision pair `M ≠ M'` in one `E_w`-fibre, `f_D = 1_M − 1_{M'}` as `f_D(X) =
Σ ε_i X^{e_i} ∈ ℤ[X]`, `k = |D| ≤ 2m` terms, coefficients `±1`. Collision `⟺ f_D(ζ^j) ≡ 0
(mod 𝔭)` for all `j ∈ W = {1..w}` (`ζ` = char-0 primitive n-th root, `𝔭 | p` split).

`R := Res(f_D, X^n − 1) = ∏_{j<n} f_D(ζ^j) ∈ ℤ`, and `|f_D(ζ^j)| ≤ k`, so `|R| ≤ k^n`. Since
`p` is unramified and `R ∈ ℤ`: `v_p(R) = v_𝔭(R) ≥ #J(D)` where `J(D) = {j : f_D(ζ^j) ≡ 0 mod 𝔭}`.

> **Dichotomy.** Either `R = 0` — i.e. `f_D` has a cyclotomic factor `Φ_{2^s}`, a char-0 exact
> relation — or `#J(D) ≤ n·log k / log p`.

Refinement with the cyclotomic part split off: write `f_D = ∏_{s∈S} Φ_{2^s}^{a_s} · h`, `h` free
of 2-power cyclotomic factors. Cyclotomic polynomials have Mahler measure 1, so `M(h) = M(f_D) ≤
‖f_D‖_2 = √k`, and `|Res(h, X^n−1)| = ∏_{β: h(β)=0} |β^n − 1| ≤ 2^{deg h} M(h)^n ≤ 2^n k^{n/2}`.
Hence the **non-exact** (accidental) window zeros number

```
    #J_acc(D)  ≤  δ_p := n·(1 + ½log₂ k) / log₂ p .
```

⚠ Audit points: the Mahler-to-resultant step (`∏|β^n−1| ≤ 2^{deg h}M(h)^n` — check the constant
for `|β| ≤ 1` vs `> 1` split); `h ∈ ℤ[X]` (yes: cyclotomics are monic); `v_𝔭(exact zeros)` are
infinite — they belong to the `R = 0` branch, handled by factoring out.

## 2. The large-p structure theorem [DERIV — the main claim]

A collision needs all of `W` in `J(D)`. Window population at 2-adic level `t`: `#{j ≤ w :
v₂(j) = t} ≈ w/2^{t+1}`. Any level with population `> δ_p` must contain an **exact** zero, and
one exact zero of order `2^{v−t}` gives `Φ_{2^{v−t}} | f_D` (irreducibility over ℚ), which then
kills *every* `j` at that level, window or not. So:

> For every collision, `f_D` is divisible by `Φ_{2^s}` for **all** `s ≥ s₀' := v − log₂(w/δ_p) + 1`,
> i.e. `f_D` is divisible by `(X^n−1)/(X^{d'}−1)` with `d' ≈ δ_p/γ` — **`f_D` is periodic mod
> `d'`**, i.e. constant on cosets of `μ_{n/d'}`, with coset size `n/d' ≈ w/δ_p`.

Since `f_D` takes values in `{−1, 0, +1}`, a nonzero class means a **full `μ_{n/d'}`-coset inside
`M∖M'` (or `M'∖M`)**. Consequences by regime:

- **`δ_p < 1`** (`p > 2^n k^{n/2}`, astronomical): `f_D` fully periodic at every level — all
  collisions are exact/coset-structured; the fibre collapses to the char-0 condensate `Λ₀`.
- **`δ_p < w/2`** (`log₂ p > (2/γ)(1 + ½log₂ k)`, quasipoly `p` at `γ ≍ 1/log n`): every
  collision difference contains full `μ_{w/δ_p}`-cosets. If `w/δ_p ≥ d₀` this contradicts
  block-freeness outright; otherwise it is sub-block coset structure — see §3.
- **Deployed `p`** (`p ~ n^{2..4}`): `δ_p = Θ(n/log n) ≫ w` — **vacuous**, consistent with the
  pincer: no free lunch at deployed parameters.

**Calibration flag:** `milestone_calibrated.md` records that no unconditional improvement past
Johnson is known for ANY specific RS evaluation set. The `δ_p < w/2` regime, if it survives
audit, IS such an improvement — restricted to large `p`, but unconditional and structural. Check
the corpus for prior art before claiming (candidates: `avg_over_p_gcd` uses the same norm family;
the scout's per-configuration prime-count bound is the transpose. The *window-level dichotomy +
periodicity conclusion* is the part I did not find recorded.)

## 3. The renormalization step this enables [DERIV, sketchier]

A full `μ_c`-coset (`c = n/d'`) is invisible to `p_j` except when `c | j` — sub-block structure
concentrates its syndrome contribution on the sub-window `{j : c | j, j ≤ w}`, which is exactly
the **fold sub-window**: quotienting by `μ_c` maps the collision to a multiset collision on
`μ_{n/c}` with window `w/c` — **the same `γ`**. And `δ_p` improves at each descent
(`δ ∝ domain size`). So above the §2 threshold there is a candidate induction: collision ⟹
coset-periodic component ⟹ descend the fold tower with the same relative gap and a strictly
easier threshold ⟹ recurse to domain size `O(k)`.

⚠ The honest obstruction: after one descent the difference is a **multiset** difference —
coefficients no longer `±1` — and the "nonzero class = full coset" step weakens. Coefficients stay
bounded by `k`, so the height side survives (`M(f) ≤ ‖f‖₂ ≤ k√k`-ish), but the structural
conclusion needs re-derivation with bounded coefficients. This is precisely where "congruencing
transfer along the fold tower" (the recorded missing piece, Wooley template) would live: the
height bound is the per-rung tool; the transfer is the composition. These two gaps — bounded
coefficients, and making the descent quantitative — are the whole distance between §2 and a
theorem at quasipoly `p`.

## 4. What PV-absence really says: the window is not Galois-stable [DERIV, conceptual]

Why can't the height argument be run *inside* the window (using all `w` conditions jointly, to
get `p^w ≤ k^w`-type absurdities)? Because `∏_{j∈W} f_D(ζ^j)` is **not a rational integer**: `W =
{1..w}` is not stable under the Galois action `j ↦ cj` (`c` odd). Heights pair with divisibility
only through Galois-stable products, and multiplicative orbits `jH` escape `[1,w]` immediately.
That is THE_ROOT in its sharpest operational form: **the window is multiplicatively unstable.**

Two readings:

- **Parvaresh–Vardy, reinterpreted.** The PV relation `f_i = f^{h^i}` is exactly a
  window-stabilization device: it adjoins the power-map orbit of the constraints, making the
  syndrome window stable under the relevant (Frobenius/power) action, at the cost of extra
  components. RS's window is the un-stabilized object. "RS definitionally lacks the PV relation" =
  "the RS window is the non-Galois-stable truncation". A third encoding, if it exists, must either
  stabilize the window (pay in components, like PV) or work with partial-orbit products
  (intermediate fields — the lever sent to the theory agent) or avoid Galois-stable pairing
  entirely (as §1 does, paying the full-orbit price `n` in the exponent of the threshold).
- **The one window-compatible multiplier is 2** — doubling half-preserves `{1..w}` — and
  multiplication by 2 is exactly the fold (non-invertible, hence multisets, hence not Galois).
  The available structure splits as: Galois = odd multipliers (window-unstable, rigidity-carrying)
  vs fold = multiplier 2 (window-semistable, rigidity-free). Every recorded barrier and both new
  inequalities sit on one side or the other. A proof, if it comes from this circle of ideas, has
  to make the two interact: heights per fold-rung (§3), or intermediate-field norms along
  partial odd-orbits.

## 5. Testable prediction (for the measurement agent, after Experiments 1–4)

At small fixed `(n, w)`, §2 predicts a computable prime threshold above which every sporadic's
`f_D` must carry `Φ_{2^s}`-factors (equivalently: exact antipodal antisymmetry at the top level,
`f_D(e) = −f_D(e + n/2)`, once `δ_p < w/2`). E.g. `n = 16, w = 4, k ≤ 8`: `log₂ p > 16·(1 +
1.5)/4 = 10`, so `p > ~10³`: sporadics at `p ≫ 1024` should show top-level antisymmetry or die
out. `Nsp_prime_dependence.py` infrastructure exists. **If sporadics persist at `p` far above
threshold with cyclotomic-free `f_D`, §1–2 contain an error — this is the cheapest kill-test.**
(Keep `p_min` discipline in the other direction too: the prediction is about the HIGH end of the
prime band, which our `p_min`-focused discipline never looks at. Both tails matter now.)

## 6. Status

- §1–2: needs adversarial audit + corpus prior-art check (theory agent tasked). **→ DONE, §7
  below: §1 SURVIVES verbatim; §2 survives with factor-2 corrections and is SUPERSEDED by the
  stronger recursive form §8.**
- §3: direction, not result; the multiset-coefficient gap is real. **→ §8: the gap dissolves
  when the DIFFERENCE `f_D` is descended instead of `M` — symmetry keeps coefficients `±1`.**
- §4: conceptual; the "window instability" one-liner should go into THE_ROOT if it survives.
- §5: cheap decisive test; queued behind Experiments 1–4. **⚠ Two corrections before running:
  the forced structure is antipodal SYMMETRY `f_D(e + n/2) = +f_D(e)` (not antisymmetry — sign
  error, see §7(c2)), and the `n=16, w=4` threshold is `log₂ p > 2n(1+½log₂k)/w = 20`, i.e.
  `p > ~10⁶`, not `10³` (a dropped factor 2, see §7(c1)).**
- Filter verdict: superseded by §8.5.

---

## 7. AUDIT (theory agent, 2026-07-21). Verdict: §1 correct as stated; §2 correct up to
## factor-2 bookkeeping; two numeric/sign slips caught; no prior art found in corpus

**(a) The Mahler/resultant constant — VERIFIED.** `Res(X^n−1, h) = ∏_{j<n} h(ζ^j) =
lc(h)^n ∏_{β:h(β)=0}(±)(β^n−1)`, and `|β^n − 1| ≤ 2·max(1,|β|)^n` handles both `|β| ≤ 1` and
`> 1` at once, giving `|∏_j h(ζ^j)| ≤ 2^{deg h}·M(h)^n` exactly as stated (the `lc(h)^n`
absorbs into `M(h)^n`; `deg h < n`). `M(h) ≤ M(f_D) ≤ ‖f_D‖₂ = √k` (Mahler multiplicativity,
`M(Φ)=1`, Landau) [THM]. So `δ_p = n(1+½log₂k)/log₂p` stands. Minor available sharpening,
not needed: Parseval+AM–GM gives `|R| ≤ k^{n/2}` (not `k^n`) in the pre-factoring dichotomy.

**(b) Exact-zero bookkeeping — VERIFIED, with the one missing lemma supplied.** The
decomposition `J(D) = J_exact ⊔ J_acc` with `J_acc = {j : h(ζ^j) ≡ 0 mod 𝔭}` requires that
the cyclotomic factors `Φ_{2^s}(ζ^j)^{a_s}` never vanish mod `𝔭` at non-exact `j`. This
holds: for `ζ^j` not a primitive `2^s`-th root, `Φ_{2^s}(ζ^j)` divides a product of
resultants of distinct 2-power cyclotomics, whose norms are **powers of 2** (e.g.
`∏_{j≠n/2}(1+ζ^j) = ±n = 2^v`), and `p` is odd — so the `Φ`-part is a `𝔭`-unit
[DERIV]. Multiplicities `a_s` are therefore irrelevant, and one exact zero at 2-adic level
`t` gives `Φ_{n/2^t} | f_D` (irreducibility over ℚ), clearing the whole level — both as
claimed.

**(c) Population argument — two corrections, structure intact.**
- **(c1) Exact populations and constants.** Level-`t` window population is
  `P_t = ⌈⌊w/2^t⌋/2⌉` (≈ `w/2^{t+1}`). The correct statement: levels WITHOUT an exact zero
  have **total** accidental population `≤ δ_p`; since `P_t` decreases in `t`, exactness is
  forced for all `t` with `P_t > δ_p`, i.e. `2^{t+1} < w/δ_p`: divisibility by
  `(X^n−1)/(X^{d'}−1)` with **`d' ≈ 2δ_p/γ`** and coset size **`n/d' ≈ w/(2δ_p)`** — the
  note's `d' ≈ δ_p/γ` and `w/δ_p` carry a factor-2 slip each. Consequently the §5 test
  threshold is `log₂ p > 2n(1+½log₂k)/w` (`= 20` at `n=16, w=4, k≤8`: `p > 10⁶`, not `10³`),
  and the top-level-only threshold is `δ_p < ⌈w/2⌉`, not `w/2` (immaterial).
- **(c2) Sign of the forced structure.** `Φ_n = X^{n/2} + 1 | f_D` means
  `f_D = (X^{n/2}+1)g`, i.e. `f_D(e + n/2) = **+**f_D(e)` — antipodal **symmetry** (the
  pair contributes `c·ζ^{je}(1+(−1)^j) = 0` at odd `j`, as required; ANTIsymmetry would kill
  the EVEN window instead). So the forced move is NOT the flip `M' = (M∖A) ∪ (−A)` (which
  is antisymmetric): it is `M∖M'` and `M'∖M` each a union of **full antipodal pairs**
  (μ₂-cosets). §5's testable prediction must test symmetry.
- **(c3) The "block-freeness contradiction" branch is nearly astronomical.** Coset size
  `w/(2δ_p) ≥ d₀ ≈ 2w ⟺ δ_p ≤ 1/4` — essentially the `δ_p < 1` regime, not the
  `δ_p < w/2` regime. In the interesting regime the conclusion is sub-block coset
  structure (correct as the note's third branch), which the flat argument cannot convert
  to a count better than `Λ ≤ 3^{d'}` [DERIV: `f_D` determined by its class function
  `g ∈ {−1,0,1}^{d'}`] — exponential until `p` is nearly `2^{Ω̃(n)}`. **The recursion of §8
  repairs exactly this.**

**(d) Prior art — none found.** `grep -l 'resultant|Res(|Mahler'` over `notes/`: hits are
`avg_over_p_gcd_attempt` (uses `Res` computationally for norms over MANY primes `q ≡ 1` —
the Fubini/averaging direction, recorded as blocked; not the fixed-`p` window dichotomy),
`difference_set_nonexistence`, `semaev_index_calculus`, `idea3_exceptional_endgame`,
lit sweeps 12/25, `CORPUS.md`, `minimal_reading_list` — different mechanisms by content or
title. `global_fourier_pincer`: no hits. **The fixed-p window-zero dichotomy and its
periodicity conclusion are not in the corpus.** Residual risk: `lit_sweep25`
(Sinnott/Weber/Baker–Yu) is height-adjacent; skim before publication-grade claims. The
scout's per-configuration prime-count bound (`ess_shadow_framing.md` §4) and orbit-count
bound (§4.3 there) are the transposes (fixed relation, count primes / count scalings; here:
fixed prime and configuration, count frequencies) — same height-vs-divisibility mechanism,
three independent slicings, none previously recorded. **The failure-mode test the
orchestrator posed is passed: the mechanism does not average (no Fubini), does not use a
convex body (no lattice fatness), and does not route through moments — it is genuinely the
fifth source: archimedean size against `𝔭`-adic divisibility, never touching Galois
rigidity, hence never losing it to the rank collapse.**

**(e) The `{−1,0,1}` periodicity step — VERIFIED.** `f_D = g(X)·(1 + X^{d'} + ⋯ + X^{n−d'})`
with `deg g < d'` forces coefficient `i` of `f_D` to equal `g_{i mod d'}`: `f_D` is
literally the class function of `g`. `M ≠ M' ⟹ f_D ≠ 0 ⟹` some class value `±1 ⟹` a full
`μ_{n/d'}`-coset inside `M∖M'` or `M'∖M`. The degenerate worry (nonzero `f_D`, all classes
zero) is incoherent. ✓

**(f) The challenge `p`-quantifier — UNRESOLVED, escalate.** Neither `CANON.md` nor
`domain_and_prime.md` records whether ePrint 2026/680 fixes `p` (deployed fields) or
quantifies over split `p` (grep clean). This now matters materially (§8 is a theorem in a
`p`-range). Needs the 680 PDF itself. Note both deployed families sit at `p ≈ 2^{31}` and
`2^{64}`: for small `n` (e.g. `n = 2^{10}`, Goldilocks `2^{64}`), `log₂p = 64` vs the §8
uniform threshold `(4/γ)(1+½log₂k)` — at `γ = 1/8`, `k ≤ n`: `32·(1+5) = 192`: not met;
but at `γ` near Johnson and small `n` the threshold `(4/γ)(1+½log₂n)` can drop under 64.
**There may be deployed `(n, γ, p)` cells inside the theorem's phase — compute the exact
phase boundary against the real parameter table before claiming any deployed payoff.**

---

## 8. THE FLIP RECURSION, corrected and closed — **[THM]** as of end of session
## (gates passed: §8.4 kill-tests exhaustive to p=2^50, `sieber_richter_measurements.md` §7;
## independent re-audit §9 verdict PROMOTE, with non-load-bearing corrections §9.1–9.4;
## lit_sweep25 prior-art adjacency checked by orchestrator — family circled there, dichotomy
## and recursion not anticipated. Residual scope caveats: numeric cells n ≤ 32; the two
## conclusion-biting cells are w=2; threshold constant 4 → 3 sharpening available per §9.)

The orchestrator's (3b) sketch descends the antipodal FLIP of `M`; that move is
antisymmetric and is not what §2 forces (§7(c2)), and descending `M` creates the multiset
problem (§3). Both issues vanish simultaneously when the object descended is the
**difference** `f_D` under the forced SYMMETRY:

**Rung step [DERIV].** Let `f` be `{−1,0,1}`-valued on `ℤ/n_r`, `n_r = n/2^r`, `k_r`
nonzero entries, with `f(ω^{j'}) ≡ 0 (mod 𝔭)` for `j' = 1..w_r` (`ω` primitive `n_r`-th
root in char 0, same fixed `𝔭`). Apply the §1 dichotomy at scale `n_r`
(`δ^{(r)} = n_r(1+½log₂k_r)/log₂p`; Mahler bound verbatim, `±1` coefficients). If
`δ^{(r)} < ⌈w_r/2⌉` (top-level population), some odd-`j'` window zero is exact, so
`Φ_{n_r} | f`, so `f(e + n_r/2) = f(e)`: the support is a union of antipodal pairs with
EQUAL values. Then:
- all odd-`j'` syndromes vanish in char 0 (killed by symmetry);
- the even sub-window descends exactly: `S_{2j'}(f) = 2·S_{j'}(f̄)` where `f̄` on
  `ℤ/(n_r/2)` takes the common pair value — still `{−1,0,1}`-valued, `k_{r+1} = k_r/2`
  nonzero entries, window `w_{r+1} = ⌊w_r/2⌋`, same prime (`2` invertible mod `p`); the
  collision condition is EQUIVALENT to the descended one.
The relative gap is preserved (`w_{r+1}/n_{r+1} ≈ w_r/n_r = γ`), and the multiset problem
never arises: **it is the difference that folds, not the configuration.**

**Termination and total conclusion [DERIV].** Iterate for `r = 0, 1, …, r* = ⌊log₂ w⌋`
(the recursion ends when the window empties, `w_{r*+1} = 0`). Each rung `r` contributes
`Φ_{n/2^r} | f_D` (pulled back through the descents). The accumulated divisor is
`∏_{2^s ≤ w} Φ_{n/2^s}` — exactly the char-0 forced product of
`ess_shadow_framing.md` Claim A — hence **`f_D` is constant on `μ_{d₀}`-cosets**: the
collision is a block exchange. Fibres are then single coset-exchange classes
(`Λ = Λ₀`-type `= O(1)` at constant `γ`), and for block-free `M` Claim A forces `f_D = 0`:
**the block-free stratum is `E_w`-injective.**

**Threshold bookkeeping [DERIV].** Rung `r` needs `n_r(1+½log₂k_r)/log₂p < ⌈w_r/2⌉`. With
`w_r = ⌊w/2^r⌋ ≥ w/2^r − 1` and `k_r ≤ min(k/2^r, n_r)`, a uniformly sufficient condition
for every rung `0 ≤ r ≤ r*` (the binding rung is `r = 0`; deep rungs only get easier
because `k_r` shrinks with `n_r` while `w − 2^r ≥ w/2` handles the floor) is:
```
    log₂ p  >  (4/γ)·(1 + ½ log₂ k) ,        k = |M Δ M'| ≤ min(2m, n) ≤ n .
```

> **Theorem candidate (large-p rigidity, recursive form).** `n = 2^v`, `w = γn`,
> `p ≡ 1 (mod n)`, `log₂ p > (4/γ)(1 + ½log₂ n)` — i.e. `p > 16^{1/γ} n^{2/γ}`,
> **polynomial in `n` at constant `γ`**. Then every `E_w`-collision difference is constant
> on `μ_{d₀}`-cosets; every fibre is a single coset-exchange class; `Λ_max = Λ₀ = O(1)`;
> the block-free stratum is `E_w`-injective. Unconditional, every `z`, **uniform in `m`**
> (the pair argument never counts — `m` enters only through `k ≤ n` inside the log).

**(3a) verdict — the orchestrator's recomputation is CONFIRMED and bettered:** the flat §2
threshold `δ_p < w/2 ⟺ log₂p > (2/γ)(1+½log₂k)` is polynomial `p ≳ 4^{1/γ}k^{1/γ}` at
constant `γ` ("quasipoly" was wrong — it is quasipoly only at `γ ≍ 1/log n`, where
`1/γ = log n`). But the flat form only forces the TOP level at that threshold (sub-block
structure, count stuck at `3^{d'}`, §7(c3)); the recursion, at the cost of one factor 2 in
the exponent (`(4/γ)` vs `(2/γ)`), forces ALL levels and collapses the count to `Λ₀`.

### 8.1 Why this evades the recorded impossibilities (checked one by one)

Lattice fatness: no convex body — divisibility of one integer. Moment extremality: no
moments. GV=Johnson: not distance-only — uses the algebraic window, and only mod-`𝔭`
divisibility of *cyclotomic-integer* evaluations, which abstract codes lack. Averaging over
`p`: none (fixed `p` throughout; the resultant is per-configuration). Equidistribution/√p:
none. Non-localisation: respected — the argument is global on the window (all `w`
constraints enter through the level populations). Determinism-family: not of that shape.
The mechanism consumes exactly what §4 said a proof must: char-0 Galois rigidity
(irreducibility of `Φ_{2^s}` — used at every rung) paired with archimedean smallness —
information the rank-1 shadow forgets, accessed WITHOUT needing the window to be
Galois-stable, because the resultant closes over the full frequency group and the
recursion re-enters through the fold (the multiplier-2 side of §4's dichotomy: **heights
per rung + fold descent = exactly the predicted combination**).

### 8.2 Consistency against every measured cell (sieber_richter_measurements.md)

- Threshold vacuity where the gas lives: `n=32, w=3, p=97..193`: `δ_p ≈ 14.5 ≫ ⌈w/2⌉ = 2`
  — theorem silent, gas allowed ✓. `n=64, m=6, w=2` band incl. `p = 7937`: silent ✓.
- Direction of truth: measured death of the block-free gas at `p ≥ 257` (`n=32, w=3`) and
  `p ≥ 97` (`n=16, w=3`) — the theorem's phase is `p > 2^{128}`-ish there: **truth is far
  stronger than the theorem, same shape, no contradiction** (the theorem is a first
  wedge, not the sharp constant).
- The measured maximal 2-adic depth `Q = n` of accidents and the `4–10×` slack in the
  depth inequality are consistent: at deployed-band `p` the height budget is nowhere near
  binding, exactly as `δ_p ≫ w` predicts.

### 8.3 What remains between §8 and the challenge

The theorem covers the phase `p > 16^{1/γ} n^{2/γ}`. The challenge lives at deployed
`p ≈ n^{2..4}` (saturation/condensate window). The gap is a pure exponent race:
`2/γ` vs `2..4`. Three named routes to shrink the exponent: (i) tighten Mahler to Parseval
(`k^{n/2}` pre-factoring — worth ~½ the constant, not the exponent); (ii) the level
populations use only `⌈w_r/2⌉` odd indices — any argument recovering a constant fraction
of ALL `n_r` frequencies as forced-or-accidental would divide the exponent by `Θ(1/γ)`
(this is where partial-orbit norms — `ess_shadow_framing.md` §4.3, threshold-coincident on
single relations — might re-enter with the WINDOW structure that single relations lack);
(iii) amplify `w`: the theorem at `(n, w')` for all `w' ≤ w` plus monotonicity is free —
useless; amplification must come from `z`-freeness of the difference. Record: (ii) is the
sharpest named open door.

### 8.4 Kill-tests before promotion (measurement agent; supersedes §5's design)

1. `n = 16, w = 4` (`γ = 1/4`), primes `p ≡ 1 (mod 16)` just above and below `2^{20}`
   (top-level flat threshold with `k ≤ 8`, §7(c1)): above it, EVERY same-fibre difference
   at `m = 4` must satisfy `f_D(e + 8) = +f_D(e)` (symmetry, not antisymmetry). One
   violating pair kills §1–§2.
2. Same cell, primes above `2^{48}` (uniform recursive threshold `(4/γ)(1+½log₂8) = 40`,
   margin to 48): every fibre must be a pure coset-exchange class (`Λ = Λ₀`, block-free
   stratum injective). MITM at `n=16` is trivial; the only cost is big-`p` arithmetic.
   One block-free collision there kills §8.
3. Continuity: at `p` between the two thresholds, symmetric-but-not-block-constant
   differences are permitted — their observed presence/absence calibrates how far the
   truth outruns the recursion (measured: very far).

### 8.5 Filter verdict for the combined toolkit (per HANDOFF §3b)

1. `γ → 1/log p`: threshold `p > n^{2 log n}` — the theorem exists at the endpoint but its
   phase recedes to quasipoly `p`; at fixed deployed `p` it says nothing there. Fails
   filter 1 *as a deployed-endpoint attack*; passes as a `(γ,p)`-phase theorem (a new kind
   of object in this corpus — the filter was written for fixed-`p` mechanisms).
2. No equidistribution anywhere: passes.
3. Beats Johnson at `B = 4`: **in its phase, radically** — `Λ_max = O(1)` at `γ = 1/8`
   for `p > 2^{32}n^{16}`, where nothing (not Johnson, which needs `γ > √ρ−ρ`) applied.
   `milestone_calibrated.md`'s bar ("no unconditional improvement for any specific RS
   evaluation set") is met in the `p`-conditional sense — the first such statement in the
   corpus, pending re-audit and §8.4.

**Fifth-source verdict: height theory, confirmed as the mechanism family** — three
independent slicings now in hand (frequency-side: this note; prime-side and
Galois-orbit-side: `ess_shadow_framing.md` §4), all bypassing the rank collapse by pairing
archimedean size with divisibility instead of with Galois-stable symmetrization. The open
front is a single number: the exponent `2/γ` against the deployed `2..4`.

---

## 9. INDEPENDENT RE-AUDIT (fresh agent, 2026-07-21). OVERALL VERDICT: **PROMOTE TO THM**
## (threshold statement survives verbatim; four sub-claims corrected, none load-bearing)

Adversarial re-audit of §8, done independently of §7. Every derivation below redone from
scratch; numerics in `experiments/rung_descent_check.py` (new, this audit). Script output
reproduced exactly by `python3 experiments/rung_descent_check.py` (seed 680).

### 9.1 Per-item verdicts

**(1) Rung dichotomy — [VERIFIED].** `J_acc` is counted on the FULL frequency group
`ℤ/n_r` (via `v_𝔭(∏_{j<n_r} h(ω^j))`), the window's `⌈w_r/2⌉` odd indices are a subset,
so "all odd window zeros accidental ⟹ #J_acc ≥ ⌈w_r/2⌉" is sound and the note uses the
count consistently. Re-derived: `p^{#J_acc} ≤ |Res(h, X^{n_r}−1)| ≤ 2^{n_r} k_r^{n_r/2}`
needs (a) `h ≠ 0` (holds: `f ≠ 0`), (b) `Res ≠ 0` (holds: every `n_r`-th root of unity has
2-power order and `h` is 2-power-cyclotomic-free), (c) `e_𝔭 = 1` (holds: `p ≡ 1 mod n_r`,
totally split). **One bookkeeping precision:** the cyclotomic split must remove ALL
`Φ_{2^s}`, **including `s = 0` (`Φ_1 = X−1`, which ALWAYS divides `f_D` since
`f_D(1) = |M|−|M'| = 0`) and `s = 1` (`Φ_2`)** — otherwise `Res = 0` identically. §1's
"`Φ_{2^s}`" must be read `s ≥ 0`; `resultant_dichotomy_check.py` already does exactly this
(its own header records the same finding). Not an error in the §8 logic, which only ever
uses exactness at odd `j'` (order exactly `n_r`).

**(2) Exact odd zero ⟹ `Φ_{n_r} | f` at every rung — [VERIFIED].** `f̄^{(r)}` has values
in `{−1,0,1} ⊂ ℤ`, so `f̄^{(r)} ∈ ℤ[X]` verbatim; for odd `j'` and 2-power `n_r`, `ω_r^{j'}`
has order exactly `n_r`; `Φ_{n_r} = X^{n_r/2}+1` is irreducible over ℚ [THM, standard];
Gauss gives divisibility in `ℤ[X]`; `f = (X^{n_r/2}+1)g`, `deg g < n_r/2` forces
`f(e+n_r/2) = f(e)` coefficientwise. Antipode well-defined needs `n_r ≥ 2`: holds at every
rung since `n_{r*} = n/2^{r*} ≥ n/w = 1/γ ≥ 2`. Also re-derived §7(b)'s 𝔭-unit lemma
independently: `Φ_{2^s}(θ)` for `θ` of 2-power order `≠ 2^s` is either `2` (order `< 2^s`)
or `1+ξ` with `ξ` of order `2^u, u ≥ 2`, and `N(1+ξ) = Φ_{2^u}(−1) = 2` — always
power-of-2 norm, `p` odd ⟹ 𝔭-unit. ✓

**(3) Descent identity — [VERIFIED, derived + 19 200 numeric checks, 0 failures].**
Symmetry ⟹ `S_j(f) = (1+(−1)^j)·Σ_{e<n_r/2} f(e)ω_r^{je}`: odd `j` vanish in char 0
(hence mod 𝔭); `S_{2j'}(f) = 2·S_{j'}(f̄)` with `ω_r²` of order exactly `n_r/2` (2-power
order halves under squaring). Factor 2 invertible mod odd `p`. Given symmetry, the rung-`r`
collision `{S_j(f) ≡ 0, j=1..w_r}` is EQUIVALENT (both directions) to
`{S_{j'}(f̄) ≡ 0, j'=1..⌊w_r/2⌋}`. Numerics: `n=32`, 200 random symmetric `f` × primes
`{1153, 16777441, 281474976712577}` × all `j'=1..16` and all odd `j`:
`S_2j'(f) ≠ 2S_j'(f̄)`: **0/19200**; odd syndrome `≠ 0`: **0**.

**(4) `k_{r+1} = k_r/2` — [VERIFIED].** Symmetry partitions the support into antipodal
pairs `{e, e+n_r/2}` with EQUAL values (`±1` each), so `k_r` is forced EVEN whenever the
rung fires (odd `k_r` + threshold ⟹ contradiction ⟹ no such collision exists — this
strengthens, not weakens, the conclusion), and `k_{r+1} = k_r/2` exactly. `k_0 = |MΔM'|`
is even automatically (`|M| = |M'|`). Corollary worth recording: passing all rungs forces
`d₀ | k` — consistent with the conclusion (support of a coset-constant `±1` difference is
a union of full `d₀`-cosets).

**(5) Termination and pullback — [VERIFIED, the item I most expected to break, and it
does not].** Precise invariance statement: after passing rungs `0..r`, `f_D` is invariant
under translation by `n/2^{r+1}` in exponent coordinates, and
`f_D(X) = f^{(r+1)}(X)·(X^n−1)/(X^{n_{r+1}}−1)` as polynomials (`f^{(r)}` = the descended
polynomial, `deg < n_r`). Hence `Φ_{n_r} | f^{(r)} ⟹ Φ_{n_r} | f_D` — the pullback is an
exact polynomial identity, no aliasing, no multiplicity subtlety. Accumulated over
`r = 0..r*`: `∏_{r≤r*} Φ_{n/2^r} = (X^n−1)/(X^B−1)` (`B = n/d₀`), i.e. `f_D` constant on
residue classes mod `B` = `μ_{d₀}`-cosets — coinciding with `ess_shadow_framing.md`
Claim A(ii)⟺(iii). **No off-by-one at the last rung:** `2^{r*} ≤ w < 2^{r*+1}` gives
`2^{r*+1} = d₀` exactly, and `w_{r*} = ⌊w/2^{r*}⌋ = 1` always — window `{1}`, one odd
index, the dichotomy still fires, at the price that rung `r*` requires `δ^{(r*)} < 1`
(NO accidental zeros at that scale). Item (6) checks that this is covered.

**(6) Threshold bookkeeping — [CORRECTED: threshold statement SURVIVES; the
"binding rung is r = 0" parenthetical is REFUTED].** Full floor-careful re-derivation.
Rung-`r` requirement: `log₂p > n_r(1+½log₂k_r)/⌈w_r/2⌉`. With `w = q·2^{r+1}+s`:
`⌈w_r/2⌉ = ⌊w/2^{r+1}⌋ + [s ≥ 2^r]`. Then for every `0 ≤ r ≤ r*`:
`n_r/⌈w_r/2⌉ < 4n/w`, by three cases — `r ≤ r*−2`: `⌊w/2^{r+1}⌋ > w/2^{r+2}` (strict,
since `w/2^{r+1} ≥ 2`); `r = r*−1`: `⌈w_r/2⌉ ≥ 1` and `n_{r*−1} < 4n/w`; `r = r*`:
requirement is `δ^{(r*)} < 1` with coefficient `n_{r*} < 2n/w`. Since also `k_r ≤ k`, the
uniform condition **`log₂p > (4/γ)(1+½log₂k)` is sufficient for every rung including the
last — the theorem's stated threshold is CORRECT**, and the worry that the deep rungs
(`⌈w_r/2⌉ = 1`, requirement "zero accidents") might exceed it is discharged: they carry
coefficient `< 2/γ`, half the uniform constant.
- **REFUTED sub-claim:** "the binding rung is `r = 0`; deep rungs only get easier".
  Counterexample: `w = 5`, `k = 4`: rung 0 needs `log₂p > n(1+½log₂k)/3 = 0.667n`; rung 1
  (`w_1 = 2`, `⌈w_1/2⌉ = 1`) needs `log₂p > (n/2)(1+½log₂(k/2)) = 0.75n` — **rung 1
  binds**. Generally a mid rung with `w_r = 2` costs up to `(3/γ)(1+½log₂k_r)` vs rung 0's
  `(2/γ)(1+½log₂k)`. Immaterial: all rungs sit under `4/γ`.
- **Available sharpening (record, don't spend):** `sup_r n_r/⌈w_r/2⌉ < 3n/w` (worst case
  `w_r = 2`, i.e. `2·2^r ≤ w < 3·2^r`), so the constant 4 can be replaced by 3; when `w`
  is a power of 2 the exact per-rung max is much lower still (e.g. `n=16, w=2, k=16`:
  uniform formula demands `log₂p > 96`, exact rung conditions only `> 48` — and the data
  at `2^52` below confirms the conclusion already holds there). The theorem as stated is
  sufficient-side conservative, never wrong.

**(7) `z ≠ 0`, both members arbitrary — [VERIFIED].** The entire argument consumes only
`f_D = 1_M − 1_{M'}` and `S_j(f_D) ≡ 0 mod 𝔭`, `j = 1..w`; `z` cancels in the difference
and never reappears; block-freeness is never assumed; neither member is privileged. The
value-0 classes mean POINTWISE agreement `1_M = 1_{M'}` on the coset (constant 0 on the
coset, `{−1,0,1}` values), which is exactly what "coset-exchange class" needs. ✓

**(8) `Λ_max = Λ₀ = O(1)` — [CORRECTED: bound and O(1) verified; the `= Λ₀`
identification needs `d₀ | m`].** Both directions established: (⊆) any collision partner
of `M` differs by removing `i` full cosets `⊆ M` and adding `i` cosets disjoint from `M`
(equal counts forced by `Σ_e f_D(e) = 0`, so `|M'| = m` is automatic); (⊇) every such
exchange IS in the fibre, since a full `μ_{d₀}`-coset has `p_j = 0` for `0 < j < d₀` in
char 0 (geometric sum), so exchanges preserve `E_w` exactly, in char 0 and a fortiori
mod `p`. Hence with `t` = #cosets fully in `M`, `u` = #cosets empty of `M`: fibre size
`= Σ_i C(t,i)C(u,i) = C(t+u,t)` (Vandermonde) — the note's `3^B` is the lazy upper bound,
the truth is `≤ C(B,⌊B/2⌋) ≤ 2^B = O(1)` at constant `γ`, and equals **the char-0 fibre
value exactly** (mod-`p` fibres = char-0 fibres in the phase). "`Λ_max = Λ₀`" is literally
correct when `d₀ | m` (maximum at the condensate, `C(B, m/d₀)`); when `d₀ ∤ m` the
condensate is empty and the correct statement is `Λ_max` = the char-0 maximum
`max C(t+u,t)` over achievable `(t,u)` — same `O(1)`, different constant. Numerics match
the formula EXACTLY (fibre-size spectra below).

**(9) Numeric kill-test — PASSED, zero violations in-phase, controls confirm power.**
`experiments/rung_descent_check.py`; exact counts:
- (i) descent identity: **0/19200** failures (see item 3).
- (ii) `n=16, w=4, m=4`, all `C(16,4) = 1820` subsets, full pair check per fibre.
  `p = 16777441 (≈2^24`, above flat threshold `2^20)`: fibres 1820, multi-fibres **0**,
  pairs 0, violations 0 — vacuous-consistent (truth kills all collisions far below the
  phase). Controls `p ∈ {17, 97, 113, 65537, 1048433}`: also all-singleton at `m=4`.
- (ii-b) `m=8` (k ≤ 16): `p=17`: 241 same-fibre pairs, **240 violate symmetry** (test has
  power; theorem silent, `δ_p ≈ 11.7 ≫ 2`); `p=97` and `p=67108913 (≈2^26)`: exactly 1
  multi-fibre = `{evens, odds}` = `{μ_8, gμ_8}`, symmetric AND block-constant, 0
  violations.
- (iii) full recursive conclusion, `f_D` constant on classes mod `B`:
  `n=16, w=4, m=8, p = 1073741857 (≈2^30`, exact rung thresholds 24/20/8`)` and
  `p = 4503599627370593 (≈2^52)`: **BLK_VIOL = 0**; unique multi-fibre is `z=0` =
  `{μ_8, gμ_8}` exactly, all 12 868 others singleton. `m=4` at `2^52`: **all 1820 fibres
  singleton** (predicted: `m < d₀` ⟹ all block-free ⟹ injective). ✓
  `n=16, w=2, m=8, p ≈ 2^52` (above exact rung thresholds 48/20): 423 in-phase pairs,
  **SYM_VIOL = 0, BLK_VIOL = 0**; sizes `{1: 12048, 2: 408, 6: 1}`; `z=0` fibre = exactly
  the 6 condensates `C(4,2)`. ✓
- (iii-b, robustness at `n=32`, the corner where the corpus's gas lives) `n=32, w=2, m=6`,
  all `C(32,6) = 906 192` subsets. `p = 4951760157141521099596497601 (≈2^92`, above exact
  rung thresholds 89.3/36.7): 496 multi-fibres, **7728 pairs, SYM_VIOL = 0, BLK_VIOL = 0**;
  fibre spectrum `{1: 903168, 6: 448, 7: 48}` — matches `C(t+u,t)` arithmetic exactly
  (`t=1, u=5`: `8·C(7,2)·4² = 2688 = 448×6` subsets; `t=1, u=6`: `8·7·C(4,2) = 336 = 48×7`;
  singletons `= C(32,6) − 3024`); `z=0` fibre EMPTY (`m=6` has no coset-exchange partner
  structure at `z=0`, `d₀ ∤ 6` condensate impossible). Controls `p = 97, 193`:
  **43 455 504 / 10 892 336 symmetry-violating pairs** respectively — the below-phase
  world is maximally unlike the conclusion; the phase transition is real.
  ⚠ both bite cells are `w = 2` (degenerate corner, HANDOFF §6) — legitimate HERE because
  the theorem claims every `w ≥ 1` and we are testing ITS conclusion, not challenge-regime
  physics; at `w = 4` the in-phase test is nearly vacuous because truth outruns the phase
  (fibres collapse from `p = 17` up).

**(10) §8.1 / §8.2 — [VERIFIED / CORRECTED (wording)].** §8.1: checked claim by claim
against HANDOFF §3b; no wishful thinking found — no convex body, no moments, no averaging
over `p`, no equidistribution of degree-`≤w` polynomials (nothing of filter 2's shape),
and §8.5(1) already concedes the filter-1 failure at the deployed endpoint honestly (the
phase recedes; it is a `(γ,p)`-phase theorem, not a deployed-endpoint attack). §8.2 first
bullet recomputed: `δ_p = 32(1+2)/log₂97 ≈ 14.6 ≫ 2` ✓. **Wording correction, second
bullet:** "measured death of the block-free gas at `p ≥ 257` (`n=32, w=3`)" conflates the
`z=0` gas (dead at `p ≥ 257`, `sieber_richter_measurements.md` §3) with block-free
same-fibre pairs over ALL `z`, which persist to `p = 3041` and die only at `p = 12097`
(ibid. §1). Both are `≪ 2^128`, so the no-contradiction conclusion stands either way;
only the sentence is imprecise.

### 9.2 Corrected theorem statement (supersedes §8's box)

> **[THM] (large-p rigidity, recursive form).** Let `n = 2^v`, `1 ≤ w < n`, `γ = w/n`,
> `p ≡ 1 (mod n)`, `d₀` = least 2-power `> w`, `B = n/d₀`. If
> ```
>     log₂ p  >  (4/γ)·(1 + ½ log₂ k),        k = |M Δ M'| ≤ min(2m, n) ≤ n
> ```
> (sufficient for the exact per-rung conditions
> `n_r(1+½log₂ k_r) < ⌈⌊w/2^r⌋/2⌉·log₂p`, `0 ≤ r ≤ ⌊log₂w⌋`, which are what the proof
> uses; constant 4 improvable to 3, and further when `w` is a 2-power), then for every
> `z` and every `m`: every `E_w`-collision difference `f_D = 1_M − 1_{M'}` is constant on
> `μ_{d₀}`-cosets; every fibre is a single coset-exchange class of size exactly
> `C(t+u, t)` (`t` = full cosets in, `u` = cosets empty of, any member); hence
> `Λ_max` = the char-0 value `≤ C(B, ⌊B/2⌋) = O(1)` at constant `γ` (`= Λ₀ = C(B, m/d₀)`
> when `d₀ | m`); and the block-free stratum is `E_w`-injective. Unconditional, uniform
> in `m` and `z`. Taking `k ≤ n`: `log₂p > (4/γ)(1+½log₂n)`, i.e. `p > 16^{1/γ}n^{2/γ}`,
> polynomial in `n` at constant `γ`.

### 9.3 Overall verdict

**PROMOTE TO THM.** Every checklist item closed; the four corrections (Φ₁/Φ₂ in the
cyclotomic split — item 1; binding-rung parenthetical — item 6; `Λ₀` identification for
`d₀ ∤ m` — item 8; §8.2 wording — item 10) change no quantifier, no threshold, and no
conclusion of the theorem box. The proof chain was re-derived end-to-end by an agent with
no stake in it; the numeric record is 8151 in-phase same-fibre pairs across 5 cells and
two values of `n` with **zero** violations, exact fibre-size spectra matching the
Vandermonde count, and >54M below-phase violating pairs certifying the tests' power.
Standard corpus failure modes checked by name: no recall-vs-source exposure (only
standard cyclotomic facts are external), `p_min` discipline respected (controls at the
band bottom), `w=2` numerics used only to test the theorem's own conclusion, subset units
throughout, no stale conditionals. Residual risks, honestly stated: the numeric cells are
small (`n ≤ 32`) — asymptotic content rests on the algebra alone; and `lit_sweep25`
(Sinnott/Weber/Baker–Yu) remains unskimmed for prior art (§7(d)'s residual flag —
publication-grade novelty claims should clear it first). Neither blocks promotion of the
mathematical statement.

---

## 10. R68 (2026-07-30): the note evaluated AT THE PRIZE CELL for the first time —
## the mechanism is DOMINATED, §8.3's exponent race is mis-stated, and the sliver
## turns out to live in §9.2's CONCLUSION

*Filed by the reasoner from task #118 (ROUTES R68). Arithmetic in
`experiments/r68_heights_and_mahler.py`. Nothing above is retracted; the THM stands
exactly as §9.2 states it. What follows is its price at the cell the program cares
about, which no round had computed.*

**(a) The prize cell.** `n = 2^20`, `q = w = 4096`, `t = 520192`, `k = 2t = 1040384`,
`log₂p = 256`, `φ(n) = 524288`, `γ = w/n = 1/256`, `d₀ = 8192`, `B = n/d₀ = 128`.

```text
   this note's recursive THM   log2 p > (4/gamma)(1 + 1/2 log2 k)      = 11258.2
   this note's flat rung 0     log2 p > n(1 + 1/2 log2 k)/ceil(w/2)    =  5629.1
   NormBound / sepRes (R15)    log2 p > phi(n)(1 + 1/2 log2 t)/(q/2)   =  2686.7
   the challenge                                                       =    256
```

**(b) `[DOMINATED]` In the wall's units the mechanism is `11.4944` bits worse than the
estimate the corpus already knows is dead.** Normalising per *primitive conjugate*
(`φ(n) = n/2` of them, which is what the `sepRes` ledger uses): cost `21.9887`, budget
`1.0000`, deficit `20.9887` — against NormBound's `9.4943` at orbit 0 and the binding
`14.9943` at orbit 11 (R37/R38). Two structural losses, both nameable:

1. **the frequency count.** §1 counts accidental zeros over all `n` frequencies while
   only `⌈w/2⌉` are known-vanishing — a divisibility-per-conjugate ratio of `γ/2` where
   `sepRes` gets `γ`, because R15's Galois multiplicity concentrates `q/2` distinct
   primes on *one* element. Factor 2.
2. **the `2^{deg h}`.** `|Res(h, X^n−1)| ≤ 2^{deg h}M(h)^n` costs 1 bit per frequency
   where Parseval/AM–GM costs `½`.

So this note is `NormBound` with a worse constant, not a new instrument. That is not a
retraction — §8.1's evasion checklist is unaffected and the THM is still the corpus's
only unconditional large-`p` rigidity statement — but it settles the ranking.

**(c) `[CORRECTION]` §8.3 and §8.5's "the open front is a single number: the exponent
`2/γ` against the deployed `2..4`" is evaluated at CONSTANT `γ`.** At the prize
`γ = q/n = 1/256`, so the phase needs

```text
   p > 16^{1/gamma} n^{2/gamma} = 2^11264 = n^512      vs      the prize's  p = n^12.8
```

**The race is `512` vs `12.8`, not `2/γ` vs `2..4`** — the framing hid a factor `1/γ`
that equals `256` at the cell that matters. Any future return to §8.3's "three named
routes to shrink the exponent" must budget against `512`, and route (ii) (recovering a
constant fraction of *all* `n_r` frequencies) is exactly the loss priced in (b)(1).

**(d) `[EXACT]` Where the program's one archimedean constant actually lives: §9.2's
conclusion, not §1's hypothesis.** The `16√π` sliver is `√(2πB)` at `B = 128`
(`28.3592616145`; the exact rational is `2^129/C(128,64) = 28.4147043591`, R61). Its
home is this note's own theorem:

```text
   §9.2:  fibre = C(t+u,t) <= C(B, floor(B/2)) = C(128,64) = 2^124.1714
   prize target 2^128  ->  margin 2^128/C(128,64) = 14.2074 = 3.8286 bits = sliver/2
```

**So the note's large-`p` theorem *computes the prize*, and the sliver is its margin** —
a fourth name for R61's rational (after R12's slack and the degenerate-branch equator
sum). And the separation is the useful part: **the archimedean constant the program owns
is the Γ-factor of the COUNT (Stirling, on the conclusion side); the one `harith` needs
is the Γ-factor of the HEIGHT (Jensen, on the hypothesis side).** §1's archimedean input
is Landau + Jensen and is `π`-free by inspection — consistent with §8.1's own "no convex
body". There is no `√(2πB)` in the window mechanism, and there was never going to be.

**(e) `[EXACT]` And the hypothesis side is now known to be attained**, which is the
finding that matters most for anyone extending §1. With `c = 1_M − 1_{M'}`:

```text
   mean_{m odd} |c^(m)|^2  =  4t - ||c_fold||_2^2 ,   c_fold(y) = c(y) + c(y + n/2)
```

exactly. So the Parseval/AM–GM bound is the **equality case** `‖c_fold‖ = 0`, i.e. the
**antipodal-flip pairs** `M' = M + n/2` — measured `QM/(2√t) = 1.000000` at
`n = 16..256`, against `0.63–0.73` for generic pairs. Note the tension with §7(c2): the
*forced* structure is antipodal **symmetry**, while the *estimate's worst case* is
antipodal **antisymmetry** — the two extremes of the same identity, at opposite ends
(`‖c_fold‖² = 4t` gives `sepRes = 0`, the degenerate branch; `= 0` gives the bound).
Adding a Rudin–Shapiro half (`c = (1 − X^{n/2})·D`, `D` flat and Littlewood, which is the
prize's own density `t/h = 0.99219`) puts an admissible family within **`0.2180` bits** of
the bound with no decay over `h = 2^4..2^13`. **Any sharpening of §1's archimedean step is
capped at `0.2180` bits.**
