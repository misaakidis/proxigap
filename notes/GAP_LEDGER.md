# Gap ledger — the structural mismatches, one per technique

*2026-07-26. Not a list of open problems (`FLAGSHIP_PROOF_LEDGER.md` has those). This is the
catalogue of **why each family of technique fails on this object**: for each, the precise mismatch
between what the technique needs and what the object supplies. A gap is more useful than an
exclusion, because it names what would have to change.*

**Legend.** `[MINE]` identified this session · `[CORPUS]` prior art, restated here for the ledger ·
`[BOTH]` corpus had the fact, this session named the mechanism.

---

## 1. Structural gaps

### G1 — the **unkeyed** gap `[MINE]`

Cryptography's one constant-producing technique (Carter–Wegman / Poly1305 / GHASH) proves
`ε ≤ d/p` because **the key is the variable and the message difference is fixed**, so a collision
becomes a *root count* on a line. `Σ : A ↦ (Σa, Σa²)` has **no key** — it is a single fixed map
determined by `(n,p)` — and a collision is a **point count on a variety**.

**What would have to change:** a keying under which collisions become roots. The one key that exists
is `p` itself, which gives the wrong quantifier — see G1′.

> `[SWEPT 2026-07-26, `crypto_sweep_verdict.md`]` **Two sharpenings.** (i) Carter–Wegman does not
> merely fail, it **does not typecheck**: `ε`-AU averages over keys, and `Σ` has a one-element key
> space — there is no probability space for the degree bound to live in. (ii) **Cryptography has
> explicitly given up on this question**: Rogaway, *Formalizing Human Ignorance* (ePrint 2006/281),
> "there is always a simple and compact algorithm that outputs a collision… what is meant is that
> there is no efficient algorithm **known to man**", with a *theorem-statement convention* as the
> remedy rather than a technique. **So G1 is a statement about the field's scope, not about our
> difficulty.** And `Σ` is literally **AdHASH** with `h(x)=(x,x²)`: every theorem in that family
> (Bellare–Micciancio, Clarke et al., ECMH, Meta's LtHash) programs a random oracle to manufacture a
> uniform instance, then assumes knapsack/DL/SIS. Wagner (CRYPTO 2002) *breaks* AdHash outright.

**Home:** `entropy_clt_reading.md` §1, `crypto_sweep_verdict.md`.

### G1′ — the **worst-case-over-keys** gap `[MINE]` — **UPGRADED: measured, and inverted**

Reading `p` as the key: we can compute the *average* over keys (the window sum, and the max over `p`
costs only `2.4×` — `pi_primes_circles_cones.md` §3a), but the conjecture quantifies over **every**
`p`. Cryptography essentially never proves worst-case-over-keys for a concrete family; it
randomises the key or assumes.

> `[MEASURED 2026-07-26, `keyed_window_measured.md`]` **Randomising the key is not merely unproven
> here — it is the wrong direction.** Keying the syndrome window (`Σ_{a,b}(A) = (Σx^a, Σx^b)`,
> equivalently `d̂(a)=d̂(b)=0`) and averaging over keys costs a factor **20–116**, with the worst key
> `10³–10⁴×` worse. The deployed pair `{1,2}` already sits in the best decile.
>
> **Reason:** `{1,2}` is the unique **Newton-consecutive** window — `(p₁,p₂) ⟹ (e₁,e₂)` exactly,
> the tightest possible two-constraint window. Every *unit* `b ≠ 1` breaks Newton, gains a fibre
> dimension, and lands on essentially one large value (`≈28 224 / 259 200 / 2 214 144` at
> `n = 16/32/64`) — a flatness that confirms the mechanism.
>
> **Remove "randomise the key" from the list of things to try.** The two available keyings that
> preserve the structure — coset shift, and simultaneous Galois twist — are provably
> *measure-preserving* (which explains the corpus's "trivial multiplier group"), and every keying
> that is not measure-preserving is worse.

### G2 — the **domain-blind** gap `[BOTH]`

`φ_{u,v}(x) = ux+vx²` is exactly 2-universal (`det = xy(y−x) ≠ 0`), which forces `R₁ = n` and
`R₂ = 2n²−n` — with **no arithmetic input at all**. `sidon_is_newton.md:29–38` pre-emptively wrote
this fence for the `B₂[1]` property: such facts are "about moment curves, **not about `μ_{2^v}`**,
and carry no arithmetic information."

**The gap, exactly:** the technique's reach ends at **moment 4**; the object begins at **moment 6**.
Everything 2-universality proves is available for *any* evaluation set, so the conjecture's entire
content is what 2-universality does **not** see.

### G3 — the **3-wise impossibility** gap `[MINE]`

`{φ_{u,v}}` has **two** parameters, so `φ(x₃)` is a linear function of `φ(x₁), φ(x₂)`: 3-wise
independence is *structurally* impossible, not merely absent. The 6th moment can therefore never be
reduced to independence. `Exc` **is** the codimension defect.

### G4 — the **Rényi-order** gap `[MINE]`

`Exc` is an `ℓ²` functional (needs `H₂`); `Λ_max` is an `ℓ^∞` functional (needs the whole Rényi
ladder — `THE_ROOT.md:71` says so itself: "min-entropy needs all Rényi orders = all moments = the
problem"). The corpus conflates them, and `fibre_max_sharpening.md:12,167–169` measures the price:
**`ℓ² → ℓ^∞` costs `n^{3/2}`**, and at `m=3` is dominated by a free elementary lemma.

**Consequence for the paper:** proving Conj:SA does **not** deliver `Λ_max`. Separate them.

### G5 — the **estimate-vs-constant** (type) gap `[MINE]`

Decoupling and efficient congruencing are `N^ε` **by construction**; sum–product gives unspecified
`p^δ`; Stepanov is density-blind; Weil is the wrong scale. **Only four families output constants:**
Delsarte LP/SOS, classification theorems, exact contracting recursions, hypercontractivity.

**The gap is of type, not sharpness.** The corpus's repeated experience that "every analytic route
loses exactly one `log n`" is the signature of asking an *estimate* for a *constant*. Its own proof
of concept is Formulas 7–8, where the diagonal closed with absolute constant 48 — by exact algebra.
**Home:** `what_math_must_be_invented.md` §1.

### G6 — the **union-bound** gap `[MINE]`

The last logarithm is a union bound over the `(u,v)`-plane: `max|S|² ≈ 2n ln p` is a Gaussian maximum
over `p²` samples. FRI beat *its* union bound by finding a structural dichotomy; **we cannot,
because the `|S|` distribution measurably has no gap** (bulk-dominated over ~37 % of `(u,v)`, largest
single value `< 1 %`).

**Sharpest form:** even D2 proved exactly as stated (`#{|S| ≥ λ√n} ≪ p²/λ^{-6}`) leaves `log`-many
*equally contributing* dyadic bands. The constant requires a strictly sub-critical **sub-Gaussian**
tail `p²e^{−cλ²}`. **D2's target as currently written cannot reach the constant.**

### G7 — the **filtration** gap `[MINE, measured]`

The fold tower is the only natural filtration, and it is measured unusable twice over:
- **increments** (`tower_increments_measured.md`): `6 log 2 = 4.159` below the window (pure
  birthday), but `≈ log2 + 2log n` at the **ignition rung** — all the arithmetic content enters in
  one step. Azuma then pins `Exc` only to `n^{O(1)}`.
- **index** (`partial_c1_dispersion_route.md:41–44`): "carry-coupled, not a product", measured to
  "factor the **WRONG** index".

**No filtration is known that splits the ignition.** Retargeting the statistic (e.g. to the `|S|`
law) does not repair it — the defect is in the filtration.

### G8 — the **characteristic** gap `[BOTH]`

Char 0 gives **zero**, so there is nothing to lift:
- Proposition D (`torsion_coset_formulation.md:97–100`): the char-0 condensate is **empty** —
  `A ↦ (Σζ^a, Σζ^{2a})` is injective on 3-multisets.
- Manin–Mumford is **vacuous** in char `p` (every point is torsion).
- The ghost reductio closes in char 0 and dies at exactly one step — **(G3), the Lam–Leung
  antipodal classification** — which is a char-0 theorem failing precisely in the split case.
- Measured: the char-0 classification has **zero** overlap with the gas — `0 / 2464` collisions
  decompose into antipodal pairs (`g3_mod_p_defect_census.md`).

**So a "repair" would need a mod-`p` classification thin enough that `O(n³)` of `≈n⁴` gas members
survive — which *is* Conj:SA.** No shortcut, and now with the sharpest possible evidence.

### G9 — the **archimedean-import** gap `[BOTH]`

Any archimedean model of the fibre count imports the divisor fluctuation: a tall fibre over `ℤ` is
an `m` with many representations by `a²+ab+b²`, `r_Q(m) = 6Σ_{d|m}χ_{−3}(d)`, and
`Σ_{m≤X}r_Q(m)² ≍ X log X`. **The finite-field norm map has exactly uniform fibres — no divisor
function.** Verified: `Exc_ℤ/(N³log N) → 18/π² = 3/ζ(2)` while `Exc/n³` stays flat.

**Consequence:** archimedean/lattice geometry lands at `n³log n`, structurally. This is *why* the
`[THM]` exclusion at `energy_shell_ellipse.md:144–153` holds. **Scope note:** that exclusion is
stated against **Theorem H**, and covers archimedean/lattice geometry only — **not** char-`p`
arithmetic geometry, which remains live vehicle #2.

### G10 — the **step-quantisation** gap `[MINE]`

In fold-time `t` (`e = ρ^{t/2}`), Johnson is `t=1` and `δ_LDC` is `t=2`, and every algebraic
reduction acts by `t ↦ d·t` — integer multiples. **The frontier is the open interval `(1,2)`; the
target is sub-step.** That is one structural reason replacing four separate foreclosure arguments
(shortening, fold, higher-radix decimation, ECFFT).

### G11 — the **scale** gap in T1 `[MINE]`

T1 **is** a mod-`p` Lam–Leung: above its threshold the char-0 classification holds mod `p`. At the
`Exc` corner (`w=2, m=3`, so `γ = 2/n`, `K = 6`):

```text
log₂ p  >  (n/4)(1 + log₂ 6) = 0.896 n        vs the window        log₂ p ≈ 2 log₂ n .
```
**It bites only for `n ≤ 8`.** So the honest statement is not "(G3) cannot be repaired" but
"(G3) *is* repaired, for `p` above an exponential threshold, and we need it at `p ≈ n²`". Gap:
`exp(Θ(n))` vs `poly(n)`. **This is a quantitative target on an existing theorem** — a better-shaped
problem than a new classification.

### G12 — the **averaging-range** gap `[MINE]` — *the one live lead*

Vyugin–Makarychev (arXiv:1504.01354) prove Stepanov **averaged over cosets** with saving `δ = 1/4`.
The dyadic computation shows Conj:SA follows once `α ≤ 3δ`, and with Corvaja–Zannier's `α = 2/3`
the requirement is **`δ ≥ 2/9 = 0.222`** — so `1/4` clears it, landing at `n^{8/3}`, *below* target.

> ### `[CORRECTION 2026-07-26 — my stated gap was wrong by a factor `n`, and Theorem H removes the dyadic step]`
>
> **(a) The fibre family is `≈ n³/6`, not `p² ≈ n⁴`.** I indexed it by all `z ∈ F_p²`. Almost all
> are **empty**. `[VERIFIED]` nonempty fibre counts against `n³/6`:
> `800/682` `(16,337)`, `5 920/5 461` `(32,1217)`, `44 672/43 690` `(64,7937)` — a factor `1.02–1.17`.
>
> **(b) The hypothesis is only ever applied to the *doubled* fibres.** `[VERIFIED]` the weighted
> fibre levels are `F ∈ {1,3,6,9,12}` (the `o(A)` multiplicities: `9 = 3+6`, `12 = 6+6`), so the
> level structure is **two-valued in the multiset sense** — exactly Theorem H's `h_max = 2`. Hence
> `S` = the doubled fibres, with
> ```text
> |S| = h₂ = Exc / (2·o·o') ,   2oo' ∈ {18, 36, 72} .
> ```
> **Theorem H therefore collapses the dyadic decomposition to a *single* application** — no dyadic
> sum, and **no `δ < 1/2` convergence condition**. Apply the hypothesis once to `S`:
> `12h₂ ≪ h₂^{1−δ}n^α ⟹ h₂ ≪ n^{α/δ}`, and `Exc ≪ n³` needs `h₂ ≪ n³/72`. **Requirement unchanged:
> `α ≤ 3δ`, cleared by CZ's `α = 2/3` against VM's `δ = 1/4`.**
>
> **(c) The range gap, corrected.**
> ```text
> VM admissible:   h < (1/81) n^{4/3}      = 3.2, 8.0, 20.1, 50.6      at n = 64,128,256,512
> needed, typical: h₂ ≈ n²/72              = 57,  228,  910,  3641
> needed, worst:   h₂ ≈ n³/72              = 3641, 29127, 233017, 1.9e6
> ```
> **Gap: `n^{2/3}` in the typical regime, `n^{5/3}` in the worst — not `n^{8/3}`.** A full factor
> `n` better than I first stated, and the typical-regime gap is only `18–71×` at `n = 64–512`.

**The residual gap is a hypothesis range, not a missing idea:** VM's theorem needs `P` homogeneous
in one value (ours is indexed by the pair `(s,q)`) and `h < (1/81)|G|^{4/3}`, where we need
`h ≈ n²`–`n³`. Extending an existing Stepanov argument's range is normal mathematics.

### G13 — the **correlated-agreement** gap `[BOTH]`

The strongest proximity-gap tool needs near-solutions to be **aligned** (a common agreement set).
Measured on our object, the answer is the opposite: fibre partners are positioned exactly as two
random `m`-subsets (mean distance `4.90` vs `4.88`, at-minimum `5.7 %` vs `5.73 %`, `0/800` related
by dilation or automorphism). **Pairwise structureless — no alignment to exploit.**

### G14 — the **level** gap (dense vs sparse) `[MINE, corrects my own error]`

The bad set is sparse or dense **depending on the level**, and conflating them is easy:
- over `(u,v)` inside a fixed hot `p`: **dense** (~37 % positive density) → no sparse-spike route;
- over `p`, the quantifier Conj:SA ranges over: **sparse** (61–87 % of window primes give `Exc = 0`
  exactly, values quantised at `72n`).

Both true, different objects. The proximity-gap *intuition* transfers at the `p` level; the
*mechanism* does not transfer to the `(u,v)` integral.

---

### G15 — the **pointwise-vs-second-moment** gap in the Corvaja–Zannier line `[MINE]`

CZ/KSV bound the count **per fibre**: `|C ∩ (g₁G × g₂G)| ≪ |G|^θ`, `θ = 2/3` for CZ. With the exact
`Σ_{(e₁,e₂)}R(e₁,e₂) = n³`:

```text
R₃ = ΣR² ≤ (max R)(ΣR) ≪ n^{3+θ} .
```
**Closing Conj:SA this way needs `θ = 0`** — a pointwise `O(1)` fibre bound, which is false. So
**no improvement of the CZ/KSV exponent can close it**; it only moves `n^{11/3}` to `n^{3+θ}`.

Same `ℓ^∞`-vs-`ℓ²` obstruction as G4 and G6. **And this is why G12 is the right target:
Vyugin–Makarychev's averaged Stepanov is the averaged version of exactly this line.**

---

## 1b. Bridges — the three literatures that prove statements of our form `[VERIFIED src]`

Not gaps. Each proves an **unconditional, keyless, worst-case count for a fixed algebraic map**, and
all three do it by the same move: *exhibit a low-degree auxiliary polynomial vanishing on the
solution set and read off a degree bound.*

| literature | why it matters |
|---|---|
| **Nyberg, differential uniformity / APN** (EUROCRYPT'93) | the only place mainstream crypto routinely proves our kind of statement about our kind of object |
| **Guruswami–Umans–Vadhan lossless condensers** (JACM 56(4)) | unconditional near-injectivity for an explicit algebraic map **in the expanding regime** — which is ours. **Proof of concept that the target is provable at all.** |
| **Corvaja–Zannier → Konyagin–Shparlinski–Vyugin** (arXiv:2005.05315) | closest actual match; but pointwise — see G15 |

**Fourth independent arrival at G5's verdict:** only algebraic degree/order counting produces
constants.

---

## 2. Live inconsistencies in the corpus (not mine — flag for repair)

| # | inconsistency | resolution |
|---|---|---|
| I1 | `NAME.md:22` / `NAME_v2_assessment.md:11` state C1 as quenched = annealed with the max over **primes 𝔭**; `self_averaging_gate_after_two_tracks.md:13,42–47` states it over **syndromes `z`** (`~p²` fibres). | **`z` is correct.** The disorder average over `p` costs `2.4×` (measured); the extremal over `z` is the whole problem. |
| I2 | "list-decodable to **capacity**" is used throughout, but `proximity_prize_report.md:16` records that the **original capacity conjectures are false** (first-moment counterexamples: Diamond–Gruen 2025/2010, Crites–Stewart 2025/2046, BCHKS 2025/2055). | Endpoint is **`δ_LDC = H_q^{-1}(1−ρ)`**, `h₂(ρ)/log₂q` below capacity (`≤ 0.016` at `q = 2^61`). Say `δ_LDC`. |
| I3 | `THE_ROOT.md:71` writes `Λ_max = 2^{−H_∞}` on one line and `2^{H_∞}` on another; `johnson_landauer:41` uses `2^{H_∞}`. | Sign slip. `2^{H_∞}` is right. |
| I4 | `PROOF_PATH_conj_SA.md` §0 asserts `Exc = Θ(n³)`. | **`[M1 RUN, `n ≤ 128` full windows]` Unsupported — and unrefutable at this scale.** See the table below: the max's pairwise log-log exponents swing `3.00, 4.00, 0.17` (dominated by the `n=64` outlier `p=7937`) for an overall `2.39`; the mean's swing `4.31, 1.89, 1.30` for an overall `2.50`. **The data cannot separate `n^{5/2}` from `n³`.** What *is* stable is the **window sum**, `Σ_p Exc/n³ = 0.18, 0.67, 0.66, 0.28` — bounded and non-monotone across four scales. **Track the window sum, not the max.** |
| I5 | `targetE_excess.md` reports 27 % zero-`Exc` at `n=64`; I measure **65 %**. Windows differ (`[0.5n²,2n²]` vs `[n²,4n²]`). | **Unresolved.** Re-run on both windows before either number is quoted. |

---

## 3. Terminology hazards (each one bit me this session)

| write this | not this | why |
|---|---|---|
| `δ_LDC` | "capacity" | capacity is refuted (I2) |
| **residue degree `f`** | "fold depth of the prime" | "fold"/"fold depth" already mean the FRI decimation and depth in *that* tower |
| **injectivity limit / `cp = 1/N`** | "birthday bound" | output space `p² ≈ n⁴` **exceeds** input space `N ≈ n³/6`; we are input-limited, and the true statement is *stronger* |
| **"median zero on the window"** | "sporadic" | `route1_character_attack.md:82–86` retracted "sporadic" as a sampling artifact |
| **quantitative Manin–Mumford mod `p`** | "quantitative Manin–Mumford" | char-0 MM for this `V` is already known and gives **zero** (Prop D) |
| name the log | "the missing `log n`" | **four distinct logs, four mechanisms** — see below |

**The four logs, which must not be unified without evidence:**

| log | mechanism | home |
|---|---|---|
| T1/T3/T4's "one factor `log n`" | a log in the **field-size exponent** (`p` vs `p^{log n}`) | `audit_norm_per_rung_PROMOTED.md:153`, `exponent_race.md:59` |
| the `ℤ`-model log | divisor-function second moment, `Σ r_Q(m)² ≍ X log X` | `rotation_coincidence_picture.md` §3 |
| the pointwise-route log | Gaussian maximum over `p²` samples | `what_math_must_be_invented.md` §2 |
| the ignition log | entropy of the single-rung jump, `≈ 2 log n` | `tower_increments_measured.md` §2b |

---

## 4. Queued measurements, ranked by (decisiveness ÷ cost)

| # | measurement | decides |
|---|---|---|
| **M1** | ~~Refit full-window `max`, median, mean at `n ≤ 512`.~~ **`[RUN at n ≤ 128]`** | **Done, verdict: inconclusive, and the reason is instructive.** `experiments/exc_window_statistics.py`: |

```text
  n   |W|   max/n^3   med/n^3   mean/n^2   zero%        Sum_p Exc / n^3
 16    15    0.1406    0.0000      0.188     87%              0.176
 32    23    0.1406    0.0000      0.929     61%              0.668
 64    49    0.2812    0.0000      0.861     65%              0.659
128    68    0.0396    0.0000      0.529     56%              0.281
256   133    0.0282    0.0000        ---     40%              0.220     <- M1' (numpy)
```
`n = 256` reproduces the corpus's `max/n³ = 0.0282` exactly (`p = 65537`, `Exc = 472 320`).

**The median is `0` at every scale** (56–87 % of window primes have no collisions at all), so both
the max and the mean are carried by a handful of primes and have enormous variance — pairwise
log-log exponents for the max are `3.00, 4.00, 0.17`. **No statistic based on max or mean can
separate `n^{5/2}` from `n³` at `n ≤ 128`.**

> **The window sum is the only stable statistic**: `0.176, 0.668, 0.659, 0.281, 0.220` — bounded by
> `0.67n³` across **five octaves**, non-monotone, and *decreasing* over the last three. Combined
> with the trivial `max ≤ Σ` this is the corpus's cleanest empirical evidence for Conj:SA — and it
> is *better* evidence than the max-based table in `PROOF_PATH` §0, which is built on the biased
> statistic. **Recommend the paper quote the window sum.**
>
> The zero fraction falls monotonically — `87 %, 61 %, 65 %, 56 %, 40 %` — as expected (more
> multisets ⟹ more birthday collisions), so the estimator's variance improves with `n` and the
> statistic should get *cleaner*, not noisier, at `n = 512`.

| # | measurement | decides |
|---|---|---|
| ~~**M1′**~~ | **`[RUN at n = 256]`** `experiments/window_sum_numpy.py` (numpy over ordered triples; the multiset loop was `~376M` ops). | **Done: `Σ_p Exc/n³ = 0.220`.** Bounded across five octaves. `n = 512` (`~5×10⁹` ops) still open. |
| **M8** | ~~Twisted-fold gain at `n = 128, 256`.~~ **`[RUN at n = 128]`** | **Done — gain persists and strengthens: 4 of 8 hot primes reach `Exc = 0` exactly.** But it forced a correction: `{1,2u}` is **not** a Galois relabelling (that moves *both* indices), so it is a **non-consecutive defining set** — MDS survives (`det = xy(y^{2u−1}−x^{2u−1})`, `2u−1` odd), **RS does not**. See `keyed_window_measured.md` §6. |
| **K3** | Does any form of the FRI fold identity survive a **non-consecutive MDS cyclic** defining set? | **Now the gate on any deployment claim from M8.** The fold needs `f'(x²)` low-degree, which uses the *interval* structure. Until this is answered, M8 is a fact about the arithmetic object, not about FRI. |
| **M2** | Re-run the zero-fraction on **both** window conventions. | Resolves I5; unblocks quoting either number. |
| **M3** | Can `torsion_coset_formulation.md`'s Martínez bound be re-run with `δ = 1` plus a dynamical condition, using `V = H ∩ [2]⁻¹H`? | Would deflate its `c₆ = 232210^{24}`; the `[2]`-pullback structure is *lost* in its `δ = 2` treatment. Concrete payoff target. |
| **M4** | Distribution of `N(λ)` over the torus `T` against the `≈4n` transposition background. | Whether `Exc` is carried by a few resonant rotations or a smooth surplus — must agree with the `(u,v)` level-set picture, and a disagreement is a genuine anomaly. |
| **M5** | Does `Λ_P = {λ : M_λP ∈ μ_n³}` have any partial closure (`\|Λ_P ∩ λΛ_P\|` vs chance, `A₃`-coset balance)? | Whether CSL-style *group* counting can transfer at all. |
| **M6** | "2 is a cubic residue" at `n = 256, 512`. | The only predictor that survived the defect-2 sweep (`P = 0.0092` on **4 points**, family-wise `≈ 0.07`). Re-test or discard. |
| ~~**M7**~~ | Bank the `n^{11/3}` subgroup bound. | **DONE 2026-07-26 — `M7_banked_and_the_2adic_closed_form.md`.** `Exc ⩽ 512·n^{11/3} + O(n²)` for `n ⩾ 1024`, via VM Thm 2 on the bidegree-(2,2) conic (constant `16mn²(m+n) = 512`, range `n > 800`); the one excluded stratum `e₂ = 0` carries `48/0/0` triples at `n = 16/32/64`, hence `O(n²)`. **The exponent gap to Conj:SA is `n^{2/3}`, not `n`.** |
| **M8** | Does the **twisted-fold gain** persist at `n = 128, 256`? (`keyed_window_measured.md` §4: `b = 2u` beats `b = 2` by `16×` at `n=64`, and gives `Exc = 0` at `p = 2113`.) | If it persists it is a **free constant-factor improvement to the deployed syndrome**, obtained by composing the fold with an automorphism of `μ_n` — a relabelling, costing nothing. Currently measured, unexplained. |
| **M9** | Test the `u ≡ ±1 (mod 8)` dichotomy among twisted folds at two more `n`. | 4 points at one `n` and one prime; this corpus has retracted four patterns of that shape. Confirm or discard. |

---

## 5. What shape of thing would close it

Collecting G5, G6, G12 and the crypto audit:

> The object needs an argument that (i) **outputs a constant**, so it must be algebraic — degree
> counting, a positivity certificate, a classification, or a contracting recursion, never an
> estimate; (ii) works at the **critical scale** `n ≍ √p` with **no keying and no averaging over
> `p`**; and (iii) controls a **whole tail**, not a maximum, because the union bound is where the
> last logarithm lives and there is measurably no dichotomy to replace it with.
>
> **Exactly one candidate meets all three: an averaged (large-sieve-type) Stepanov bound for the
> two-parameter conic family, with power saving `δ ≥ 2/9` valid to `h ≈ n⁴` (G12).** Its failure
> mode is a hypothesis range rather than a missing idea, and the required saving is *computed*
> rather than hoped for.

Everything else on the board is either a gap with no known bridge (G1, G3, G7, G8), a scope problem
on an existing theorem (G11), or a technique of the wrong type (G5).

`[SWEEP LANDED — `crypto_sweep_verdict.md`]` The cryptographic toolkit contains **nothing** that
closes this, and the reason is that the field has structurally exempted itself from asking (Rogaway).
G1 and G1′ are confirmed and sharpened. But the sweep produced **three bridges** (§1b) and a
**decisive negative on the CZ/KSV line** (G15) — and both point at the same place:

> **G12 is now reached from two independent directions**: the dyadic analysis of the moment, and the
> crypto sweep's convergence on the auxiliary-polynomial move plus the pointwise/second-moment
> obstruction. **Chasing the KSV exponent is off the board; G12 is confirmed as the single
> candidate.**
