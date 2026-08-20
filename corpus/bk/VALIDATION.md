# Chain validation — information crystals → the field → Conj:SA

*2026-07-26. Four adversarial auditors, one per link, each instructed to referee rather than
summarise. Every verdict below is sourced to `file:line`; numbers were re-derived, not read off.*

**Method.** The chain was cut into four links and given to four independent auditors who did not
see each other's work:

| link | owns |
|---|---|
| 1 | the object, the IT fence, the class, G1–G4, the three strata |
| 2 | the splitting chart, T1–T5, the deployment inversion, field gating |
| 3 | the bridge: the claimed-equivalent forms, fold descent, `h_max`, the compressor reading |
| 4 | the endgame: `Exc → K_class → T`, Theorem N/N′, the negative ledger, the newest turn |

---

## Verdict in one paragraph

**The mathematics is in better shape than the narrative, and the chain does not currently
connect.** The individual theorems largely survive audit — T1, T3, Theorem N/N′, Theorem O, the
fold-descent identity and the `(ε,t)` fingerprint all check out, and the deployment inversion's
arithmetic was recomputed digit by digit and is correct. What fails is the *composition*: the
opening fence is false as written, the three strata are a taxonomy rather than a decomposition,
the "eight exactly-equivalent forms" are at most three distinct statements, and — most
seriously — **proving Conj:SA would not deliver C1**, which the corpus itself banked in
`GAP_LEDGER.md:79-84` and then wrote over in at least two later notes.

None of this touches a single computed number. Almost all of it is repairable in prose.

---

## Link 1 — the object and the fence

**The fence is BROKEN as stated.** `notes/INFORMATION_THEORY_LENS.md:40-44` claims no inequality
in `(H(M), |supp Z|, H(Z))` can upper-bound `Λ_max`. False under both readings:

- *Min-entropy*: `Λ_max = C(n,m)·2^{−H_∞(Z)}` **exactly** — the tuple is not insufficient, it is
  the answer.
- *Shannon*: with `D = KL(P_Z‖Unif)`, Pinsker gives
  `Λ_max ≤ A + C(n,m)·√(ln2·D/2)` — a genuine bound from exactly those three quantities.

The tightness witness offered ("a map sending everything to a single syndrome") has `H(Z)=0`,
`|supp Z|=1`, so it does not share `E_w`'s profile; excluding a family of inequalities requires
two maps with the *same* tuple and different `Λ_max`.

**And the corpus contradicts its own headline.** `notes/injectivity_inequality.md:33-38` records
`[THM, new] Λ_max ≤ 2^{n−d₀}` unconditionally at every `z` in the open window — a non-trivial IT
upper bound saving `Θ(n)` bits. Part I never mentions it.

*Repair, and it is cheap*: the defensible statement is a **precision** claim, not an
impossibility — certifying `Λ_max = poly(n)` via near-uniformity needs
`KL(P_Z‖Unif) ≲ (Λ_max/C(n,m))²`, which no entropy inequality delivers without computing the
arithmetic. That is a no-free-lunch `[DERIV]`, and it supports everything the fence is actually
used for.

**The class does zero deductive work** — and honestly so. Amendment 8 bars "information crystal"
from theorem hypotheses, and a term barred from hypotheses cannot carry a deduction. Mechanically
confirmed: **zero occurrences of "crystal" across all 61 files in `Proxigap/`**. Keep it as a
fence against metaphor and a table of contents; never argue from it.

**The three strata are a taxonomy of lenses, not a decomposition.** Type and scale are positive
functions of `p`; residue is the complement — no map, no product, no theorem. The category is
also mismatched: the residue's only handle, `Res(Φ_n, f_D)`, is a function of `(p, f_D)`, of a
*configuration*, not a third coordinate of `p`. And "provably blind" is unearned on the congruence
side and self-refuting in the same section — `NARRATIVE:428` records that nobility
`p ≡ ±1 mod 2^k` is a **necessary** condition for exceptionality, which is a congruence.
`RESIDUE_FINAL_FORM.md:38-45` admits the circularity at source: methods "cannot touch a stratum
defined by their absence."

**G1–G4 mostly survive**, with one leak: G3's fibre-intrinsic residual is `[MEASURED]` `0/800` at
`n=32` — and `no_fibre_structure.md §3` says **all of it sits at `w=2`, the degenerate corner** —
yet `general_crystal_theorems_G1-G4.md:445-447` has G3 "licensing the compound-Poisson-of-orbits
model underlying every measured statistic". That is a measurement doing a theorem's job under the
whole evidential base. *Cheapest fix in the audit: re-run at `w ≥ 3`.*

*Housekeeping*: `GAP_LEDGER.md` numbers **gaps** G1–G15 while `general_crystal_theorems_G1-G4.md`
numbers **theorems** G1–G4. Two incompatible "G1"s. Rename one.

---

## Link 2 — the field and the melting theorems

**The deployment inversion's arithmetic is correct.** Every figure recomputed:
`146.0 = (1/0.3)(1+42.8)` ✓; `174.6 = 128+44+log₂C(4,2)` ✓; witness `≈2^158.9 × 2^41 = 2^199.9`
✓; ordering `199.9 > 174.6 > 146.0` ✓; the Pascal step is hockey-stick and verifies ✓.

**But the framing has three problems.**

1. *The first half is a tautology.* `γ* := (1+log₂K)/(2log₂p)` **is** the T1 threshold solved for
   `γ`, and the strip is *defined* as `γ ∈ (γ*, γ_J)`. "p above the injectivity threshold" ⟺ "in
   the covered strip". The non-tautological content is the second constraint and the fit under
   `2^256`.
2. *"Deployed" equivocates one section apart.* `audit:106` calls `2^199.9` a "concrete witness
   field (constructed, sympy-prime)"; `FLAGSHIP:156` and `NARRATIVE:356` promote it to "**the
   deployed** prize-box prime" — five lines before tabulating Goldilocks-64 and BabyBear-31. At
   Goldilocks `ρ=1/2`, `n=2^24`, the real margin is **0.6 bits**. The "81–84 bits of margin" is
   margin to the `2^256` challenge cap, never deployment headroom.
3. *"T1 + Pascal" is T1.* `STATUS_convolution:190` says so itself.

**"No field size can reach it" is wrong as written** — and it is the most quotable line in Part I
(`NARRATIVE:365-367`). The ledger's own `§9:274-279` records that Jo (ePrint 2026/1432)
quantifies over *every* affine line including the high-degree fold line, concluding "the object is
**not intrinsically un-provable**." Correct form: *no increase in `p` makes T1's frozen-strip
argument apply to it.*

**The residual is not demonstrably one object.** `STATUS_high_degree_line_sector.md:231` row 9
tags the identification `|Γ| ≡ N_{4j}(z)` as **`[DERIV/CONJECTURE]` (identification asserted)**,
and the body at `:142-144` says "not proved". "One problem, not two" rests on that.

**T1–T5, individually:**

| | verdict |
|---|---|
| **T1** | SOUND, three understatements. `NormPerRung.lean` has **eight** `proof_wanted`, not the one the ledger admits — including `rigidity_listSize_le` (L210), *the statement the deployment inversion consumes*. And "each decimation contributes a full `log p`" is a phrasing hazard: `RigidityThreshold` is `∀ r`, i.e. **maxed, not summed**. In a document whose open item is "the one factor `log n`", write "no rung takes a discount." |
| **T2** | SOUND and **decorative** — traced downstream, it feeds nothing. Listing it as flagship inflates the apparent width of the programme. |
| **T3** | SOUND. Exactly verified (0/271,960), self-fenced correctly, survives as the circle `f=2` height octave. |
| **T4** | SOUND-BUT-WEAKER-THAN-USED. The `[THM]` low-degree sector is on the *degree* axis; the carve-out coverage is on the *`e₂`* axis, and they do not touch. At ethSTARK `ρ=3/4`, `γ_c = −0.311 < 0`, so the near-codeword carve-out is **vacuous** and only the scalar line survives. Two corpus notes give incompatible characterisations of the same residual, both cited by the ledger. |
| **T5** | SOUND, but the ledger drops its decisive negative: the tightened union **does not fit `2^200`** — at `ρ=1/2` the *interleaved* phase-edge claim needs **258.9 bits > 256**. The interleaved envelope is what the 680 challenge actually asks for. |

**The numbers are otherwise clean.** `104→74` is consistent across nine notes; the
`25–30% → 15–27%` correction propagated with no survivors. One live inconsistency:
`stark_improvements_measured.md:49-52` heads a column "recovery of the factor-2" with
37.5/30.7/42.0/12.0% (a *query-count* recovery) and says "≈15–18%" (a *bits* recovery) five lines
later. Rename the column.

---

## Link 3 — the bridge, and the break

**"Eight exactly-equivalent forms" is a GAP.** At most five are exact, and they collapse to
**three distinct statements**: `{1,3,6}` moment/energy (2 is notation for 6); `{4,5,7}`
vanishing-sum/divisibility in four notations; `{8}` strictly weaker.

Form 8 — `Conj:SA ⟺ H(e₃|e₁,e₂) = O(1)` — is **disproved**. Forward holds; the converse fails on
`k = M/(H₀log₂H₀)` fibres of size `H₀ = n^{0.3}`, giving `H = 1` bit exactly while
`Exc/n³ ≈ 6H₀/log₂H₀ → ∞`. `core_object.md:166-196` had the honest taxonomy, written explicitly
to stop "earlier phrasing [that] flattened all of these into one statement". The 07-26 synthesis
regressed it.

**"Eight independent routes all stopping at `O(n⁴)`" is BROKEN, and it matters.** Two provably go
below: `Exc = O(n^{11/3})` `[THM, Corvaja–Zannier]` and `O(n^{18/5})` `[THM mod referee]`. So
**"the gap is exactly one factor `n`" is false — the remaining gap is `n^{3/5}`.** The convergence
at `n⁴`, billed as the strongest structural fact in the corpus, does not survive being checked
against the corpus's own banked record.

**The fold-descent identity is SOUND** — `Σκ = R₃` verified exactly at `n=32`, `p=1153` and
`1217`; `κ ≤ 64` is deterministic (`|{±1}³×{±1}³|`), not measured. Two caveats: the two
"independent derivations" are not independent (the spectral one is the Fourier transform of the
combinatorial one), and `fold_descent_identity…:55` writes the diagonal as `(z' = z)` where the
verified statement needs `z'` a **permutation** of `z` — `35840` versus `187520`. A labelling
error in the line quoted as the headline theorem.

**The `h_max` claims are all logically compatible; the confidence is not.** The same day, one note
says the census "excludes the `n=88` mechanism `[MEASURED]`" and a later commit says 494 primes
"is NOT evidence… a finite-`n` accident". `THE_OBJECT_AND_THE_GAP` §5's rate table is
arithmetically wrong — recomputing `Σ_p C(M,3)/p⁴/n` reproduces its `n=256`/`512` entries only by
pinning `p = n²` while `n=88` uses a mid-window `p`; the enhancement is **364×, not 1577×**, and
the projection at `n=512` is **7.6, not 271**. The exclusion survives at ~3.5σ, not absolutely.
Safe statement: **`h_max ≤ 2` is unproven and unrefuted**; both "measurably true" and "probably
false" are overclaims.

**Name collision, and it is dangerous.** "Theorem H" is *both* `|Nβ| = M_{n/2}(α)²` `[THM,
1856/1856]` and `h_max ≤ 2` `[OPEN, probably false]`. Compositing gives a proved theorem where
there is an open conjecture. Rename one.

### The break

> **Conj:SA does not deliver C1.** `Exc` is an `ℓ²` functional; `Λ_max` is `ℓ^∞`. Conj:SA is the
> `(κ,w) = (3,2)` rung-0 case; C1 needs `κ = w = Θ(n)`.

This is not the auditor's inference. It is banked four times and disputed nowhere:

- `GAP_LEDGER.md:79-84` (G4), **verbatim**: *"`Exc` is an `ℓ²` functional; `Λ_max` is `ℓ^∞`… **The
  corpus conflates them**… **proving Conj:SA does not deliver `Λ_max`. Separate them.**"*
- `fibre_max_sharpening.md:12,167-180`: the only route out (Cauchy) gives `Λ_max(3) ≪ n^{3/2}` —
  **worse than the free unconditional `Λ_max(3) ≤ ⌊n/3⌋`**. "Thm 6.2 should be withdrawn."
- `degree_capacity_dichotomy.md:124-130`: the `w=2` object sits inside the KKH-refuted strip; the
  open band is `w = Θ(n/log n)…Θ(n)`. *"Do not re-derive the challenge from it."*

And yet `stark_improvements_measured.md:21,66` and `fri_reading_of_conj_SA.md:88` currently write
`C1 ⟸ Conj:SA` / "Conj:SA / C1". **This is the single most important thing to fix**, and it is a
prose fix, not a mathematical one.

---

## Link 4 — the endgame, and an arithmetic error in the reduction

**The reduction chain is off by exactly one factor of `n`.** `c1_chebotarev_exc.md:255-268` banks
`Exc = c·n·K_class` with `c ∈ {9/8, 9/4}`. That is false. From the exact identity
`R₃ = Σ_z G_ord(z)²` with `Σ_A o(A)² = 36C(n,3)+9n(n−1)+n = D₃`:

> **`Exc = 2 Σ_{colliding pairs} o(A)o(B)`, so `2K_class ≤ Exc ≤ 72K_class`. There is no factor
> `n`; `c = 72/n`.**

Verified to the digit: `Exc/(n·K_class) =` 2.25, 2.25, **1.0588**, 1.125, **0.5329** at
`(16,337), (32,1217), (64,7937), (64,15809), (128,33409)`. `{9/8, 9/4}` is an `n ∈ {16,32}`
coincidence. **The falsifying datum is printed 180 lines earlier in the same file** —
`c1_chebotarev_exc.md:88` gives `K_class=1088, Exc=73728` at `p=7937`, i.e. `1.0588`.

Consequently the obligation is mis-priced everywhere:

> **`Conj:SA ⟺ T_trans = O(n²)`**, not `sup T/n < ∞`.

The underlying gap is unchanged (trivial `T_trans ≤ n³/6` against a needed `n²` — still one factor
`n`), but every stated target overshoots by `n`. Concretely it now suffices to prove
`C_fibre = O(n)`, measured `≤ 8`, where the old target demanded `C_fibre = O(1)`.

**Theorem O's part (3) is a GAP, and load-bearing.** `K_class ≤ 2nT` is asserted with "hence".
Worse, scalings do *not* preserve collisions — `c1_T_orbit_count.py:63-68` guards with
`if Q in pairs`, so the measured "orbit" is `G·P ∩ collisions`, **not a group orbit**, and
`|orb| = |G|/|Stab|` does not apply. *Fix: state everything in `T_trans`, where
`n/2 ≤ |orb| ≤ n` genuinely is a theorem.* Parts (1)–(2) are sound.

**`Exc = n·K_orb` `[THM banked]` is SOUND-BUT-EMPTY** — its source *defines* `K_orb := Exc/n`, so
the content is `n | Exc`.

**Theorem N/N′ is SOUND-BUT-WEAKER-THAN-USED.** Theorem N is a real three-line theorem
(inequality *plus* a uniqueness criterion), and Cor N′ is honestly tagged `[THM, conditional]`.
But the "elegant form" is tagged plain `[THM]` **with the side condition removed**, and *that*
version is what propagates. The ring identity is also wrong: `[ℚ(ζ_n):ℚ] = n/2`, so
`ℤ[ζ]/(2) ≅ 𝔽₂[x]/(x+1)^{n/2}`, not `(x+1)^n` — and the affected regime is populated
(`a = n/2` orbits at `(64, 7937)` and `(128, 33409)`). Independently re-tested on 25 real
colliding pairs at 7937 with exact Bareiss resultants: 25/25 agree. So it looks true — but it is
*measured* there, not proved.

**And the five lenses are four notations plus one theorem.** `Σ_k C(e,k)x^k = (1+x)^e` makes
`𝔽₂`-multiplicity ⟺ Lucas submask a one-liner; the automaton *is* the division algorithm for it;
the Reed–Müller downset *is* the ideal `((x+1)^a)` renamed. **The Newton polygon is the only one
with different content, the only one proved, and the only one carrying the tie hypothesis the
other four drop.** "Closed five ways" = closed one way, written four ways, on a hypothesis the
five-way presentation loses.

**The newest turn does not support its own headline.** The `k`-fold rate model is arithmetically
correct (independently re-derived). But:

- It **kills the previous commit, eight minutes earlier.** `THE_OBJECT_AND_THE_GAP.md:108-116`
  computes the same quantity and gets `0.172` at `n=512`; the correct window-averaged value is
  `0.019` — `0.172` is the `c=1` window-*floor* evaluation. A **9× error**, and the entire "the
  census *excludes* the `n=88` mechanism" claim rests on it. Two consecutive commits reach
  opposite conclusions from one model and neither notices.
- **"`h_max ≤ 2` is probably FALSE" is unsupported.** What *is* supported is "the census is
  uninformative": conditional on the observed pair counts, `E[triples] = 0.263` at the hottest
  prime and `≈0.04` at `n=512`. The note's own §2 evidence cuts the other way — propagating the
  72× pair enhancement gives `≈3` triple-orbits over the `n=64` window, so either the enhancement
  does not propagate (which *supports* `h_max ≤ 2`) or it does (which falsifies the model at
  `k=3`). The note asserts the first and concludes the second. "Calibrated at `k=2` to 6%" is a
  misattribution: 6% is the `κ` lifting rate, a different quantity.
- **`h_max ≤ 3` is the wrong target regardless** — over-strong by a factor `n`. Conj:SA needs only
  `Σ_z C(h,2) = O(n³)` and Poisson gives `≈n²/72`. Swapping one `ℓ^∞` statement for another misses
  that the `ℓ¹` target has a full factor `n` of cushion nobody is aiming at.
- It **silently invalidates a live gate**: Lemma M∘ ⟹ H_dist ⟹ `h_max ≤ 2` for all `n`. If
  `h_max ≤ 2` is probably false, so is Lemma M∘ — half the standing plan, written off without
  mention.

**Delsarte / Cohn–Elkies — BROKEN, and it is currently ranked #1.** For any majorant `F ≥ 1_0`
with `F̂ ≥ 0`, `R₃ ≤ Σ F̂(u,v)|S(u,v)|⁶`. But `R₃ = p^{-2}Σ|S|⁶` **exactly**. **So the LP is tight
at `F̂ ≡ p^{-2}` and strictly lossy for every other admissible `F`.** It could only help by
discarding regions via a sub-trivial pointwise bound on `|S|`, and there is none (Weil `√p ≈ n` is
trivial at `p ≍ n²`). The proposed move is self-refuting: "1.6% of `(u,v)` carry 39%" means 98.4%
carry 61% — bulk domination, which is precisely `GAP_LEDGER` **G6**, the measured *absence* of the
spectral gap a positivity certificate needs. It is also not untried: `delsarte_lp.md` exists and
`collision_code_MDS.md:75` proves Delsarte blind on the collision code. **It recurs because
nothing linked those notes together.**

**Two negative-ledger rows need repair**, both found by re-deriving rather than re-reading:

- **Littlewood–Offord**: "at `k=6` Erdős's bound is weaker than the trivial `2⁶`" is *backwards* —
  `2·C(6,3) = 40 < 64`, so Erdős is **stronger**. (This error had propagated into this ledger too;
  fixed.) The second reason survives and is airtight: the 64 sign patterns *partition* `R₃`, so
  `64·A(n/2)` is exactly the trivial `6n⁴`.
- **Amoroso–Dvornicich/Lehmer** was **closed too fast**. The numbers check, but they use
  `|σα| ≤ 6` at *every* embedding; the corpus's own depletion data gives `∏|σα| ≈ e^{0.3n}`, so
  the ceiling drops by `e^{0.6n}`. The leg that actually closes it is the cyclotomic-unit
  counterexample — cite that one.

---

## The one genuinely new result the audit produced

Nobody had run the obvious control. Evaluating **the identical functional over an interval
`[1,N]`** instead of `μ_n`:

| `N` | `Exc/N³` | `Exc/(N³ ln N)` | `h_max` |
|---|---|---|---|
| 20 | 1.50 | 0.502 | 3 |
| 80 | 3.73 | 0.850 | 6 |
| 320 | **6.17** | **1.070** | **12** |

> **Over an interval, Conj:SA is FALSE by exactly one log — `Exc ~ (18/π²)N³ log N` — and `h_max`
> is unbounded.**

And the mechanism is identifiable. Eliminating `x₃` gives the **Eisenstein form
`x₁² + x₁x₂ + x₂²`** (discriminant `−3`); `G(z)` is a representation number by it, and
`Σ_{m≤X} r(m)² ≍ X log X`. **The log is the second moment of a divisor / class-number sum.**

So Conj:SA acquires a *mechanism* rather than a Poisson heuristic:

> **Conj:SA = "restricting to `μ_{2^v} ⊂ F_p` destroys the divisor structure that produces the
> interval's log."**

That single statement simultaneously explains why `3 ∤ n` matters, why `3 | n ⟹ h_max = n/3` (the
form's automorphism group `⟨−ω⟩` is realised inside `μ_n`), and why the missing ingredient must be
`2^v`-specific — which is exactly the third of the three constraints the corpus says any solution
must satisfy. `PENDING_INSIGHTS` **P1** reaches the same form from three other directions and is
currently filed as "REFUTED in its sharp form"; **the refutation is of the dichotomy, not of the
mechanism.** Its own stated next action — the `n = 3·2^v, 5·2^v, 7·2^v` ladder — has never been
run.

---

## Does the chain connect? No — two independent holes, and Conj:SA closes neither

This is the composite finding, from cross-checking Links 2, 3 and 4 against each other.

Conj:SA and C1 differ on **three axes**, not one. One of the three is already discharged:

| axis | status |
|---|---|
| **`w`** (2 → `Θ(n)`) | **discharged.** The seed decomposition T2 `[THM]` gives `N_{4j}(z)` as a `w=2` object on `μ_n` — literally the same syndrome map `(e₁, p₂)` as Conj:SA |
| **`m`** (3 → `4j`, growing to `Θ(n)`) | **HOLE.** There is no transport theorem in `m` anywhere in the corpus. `THE_RESIDUE.md:116`, verbatim: monotonicity "gives **no** leverage on uniformity in `m`, which remains **the binding difficulty**" |
| **norm** (`ℓ²` → `ℓ^∞`) | **HOLE**, and worse than a hole — see below |

Plus a third, prior to both: the identification `|Γ| ≡ N_{4j}(z)` is `[DERIV/CONJECTURE]`,
"identification asserted", "not proved".

**And the `ℓ^∞` hole is closed against this method class by a theorem the corpus already owns.**
T3 (`STATUS_high_degree_line_sector.md:39`, elementary, unconditional): `max_{f₂} X ≤
(|F|·E[X^r])^{1/r}`, and with `|F| = Θ(q^{n−k})`, `μ = q^{−Θ(n)}`, the loss `q^{(n−a+1)/r}` is
exponential for any bounded `r`. **Poly requires `r = Ω(n)` moments — so no bounded-order moment,
including the second, can control worst-case `|Γ|`, even with exact Poisson concentration.**

Conj:SA is a fixed moment. **It is inside the class its own corpus proves cannot work.**

> **Report the chain as: two independent holes (identification; `ℓ^∞`-at-growing-`m`), plus a
> theorem that the moment class Conj:SA belongs to cannot close the second.** Proving Conj:SA
> tomorrow, with an explicit constant, would discharge zero of the three residuals.

### The correctly-typed target, one rung away

```text
(N)  n = 2^v,  p ≡ 1 (mod n),  n² < p < 4n².  Uniformly in j ≥ 1 and z ∈ F_p²:

     N_{4j}(z) := #{ S ⊆ μ_n : |S| = 4j, S contains no full μ_4-coset,
                                (Σ_{x∈S} x, Σ_{x∈S} x²) = z }  ≤  poly(n)
```

Same field, same domain, **same syndrome map**. Three differences from Conj:SA, all load-bearing:
`max_z` not `Σ_z(·)²`; `|S| = 4j` not `3`; block-free (free, since `3 < d₀ = 4`).

**Its first rung is already proved.** `j=1` is `N_4(z)`, closed as
`N_sp(n,4,p) ≤ (n−3)/12` **uniformly in `p`** `[THM]`, "a genuine quenched bound, and nearly
sharp". The conic method used there is recorded as *provably vacuous for every `m ≥ 5`*. So:

> **The live, correctly-typed, on-chain next target is `max_z N_8(z) ≤ poly(n)`** — the first rung
> past the closed one and past where the conic dies.

---

## The live inconsistencies, as a class

The pattern worth naming is not any individual error. It is that **the corpus catches its own
errors and the catch does not propagate.** Three instances, each found independently:

| the corpus caught it | the uncorrected assertion still stands |
|---|---|
| `GAP_LEDGER.md:262` (I4): `Exc = Θ(n³)` is unsupported — max is *decreasing* after `n=64`, exponents swing 3.00/4.00/0.17, "the data cannot separate `n^{5/2}` from `n³`" | `PROOF_PATH_conj_SA.md:22`, and again at `:253` and `:585` |
| `GAP_LEDGER.md:79-84` (G4): "proving Conj:SA does not deliver `Λ_max`. Separate them." | `stark_improvements_measured.md:21,66`; `fri_reading_of_conj_SA.md:88` |
| `injectivity_inequality.md:33-38`: `Λ_max ≤ 2^{n−d₀}` is an unconditional IT upper bound | the fence headline in `NARRATIVE_part_I` §2 |

`PENDING_INSIGHTS_2026-07-26.md:127` logs the fix for the first one as **"Recommendation,
unactioned"**. That is the failure mode `corpus/ledger.json` exists to remove: a correction
recorded in one file has no mechanism to reach the files that need it.

---

## What is solid, and should be said more loudly

Auditing found a great deal that survives, and some of it is under-claimed:

- **Theorem N/N′** (`v₂` = multiplicity of `x=1` in `f mod 2`) — 6162 cases, 0 false, with a
  one-line reason (over `𝔽₂` the superset transform *is* `x ↦ 1+x`).
- **Theorem O** — orbit sizes in `{n/2, n, 2n}`, giving `Exc ≤ (9/2)T n²`.
- **T3** — exactly verified over `F_81`, 0 violations in 271,960 evaluations, and the one place
  the type stratum pays a deployed dividend.
- **The `(ε,t)` fingerprint** — genuine `[THM]` by lifting-the-exponent, correctly scoped as
  non-injective, and used as if injective *nowhere*.
- **`Λ_max ≤ 2^{n−d₀}`** — an unconditional IT upper bound the narrative currently hides because
  it embarrasses the fence. It should be promoted, not buried.
- **The window sum** `0.176, 0.668, 0.659, 0.281, 0.220` — bounded, non-monotone, five octaves,
  and the only stable statistic in the whole census. The paper should quote this instead of the
  max.
- **The negative ledger** — ~45 closed techniques with stated reasons. This is the corpus's most
  valuable and least visible asset.
- **0 real `sorry`** in `Proxigap/` — independently re-verified. (Eight `proof_wanted`, which is a
  different and honest thing, but the ledger under-reports the count.)

---

## How the work is composed — the assessment

Three things about the method, in order of how much they matter.

### 1. Reformulation is being counted as progress

This is the systematic flaw, and it is visible independently at four places found by four
auditors who did not talk to each other:

| claimed | actual |
|---|---|
| `v₂` closed **five ways** | one theorem written four more times; only the Newton polygon has different content, and it is the only one carrying the tie hypothesis the others drop |
| **eight exactly-equivalent** forms of the object | at most five exact, collapsing to **three** distinct statements; form 8 is provably strictly weaker |
| **eight independent routes** all stopping at `O(n⁴)` | two provably go below — `n^{11/3}` and `n^{18/5}` — so "the gap is exactly one factor `n`" is false; it is `n^{3/5}` |
| the compressor reading is "a **dimension count**, not a technique gap" | a relabel of Newton triviality, already banked with a one-line proof — and the absence of 3-wise independence kills one technique and gives no lower bound, which *is* a technique gap |

Why this matters more than it looks. The corpus reads its own convergence as evidence of a deep
obstruction — "eight independent routes converge at `n⁴`" is billed as the strongest structural
fact in the whole programme, and it is the main strategic signal driving what gets attempted next.
**If the eight are three and two of them go below `n⁴`, the convergence is an artifact of counting
notations as routes**, and the inference drawn from it does not hold.

The fix is a discipline, not a result: before adding a formulation, say whether it is a **lens**
(same content, new vocabulary), a **component** (a piece, related by an identity), a
**specialisation**, or a **dual**. Lenses are free and prove nothing; only components add. This is
now `form_kind` in `corpus/ledger.json`, and `object_forms` in the MCP server refuses to report a
lens count without warning that it is not independent support.

### 2. The narrative's load-bearing order is inverted relative to the mathematics

Part I runs: object → fence (arithmetic is forced) → class → strata → theorems → conjecture. But
the fence is false as written, the class does zero deductive work *by its own Amendment 8*, and
the strata are a lens taxonomy in which "residue" is defined as what the other two cannot see.
**Sections 1–4 are framing presented as foundation.**

The genuinely load-bearing spine is shorter and starts later: T1 → the deployment inversion → the
residual fold line → the identification → `N_{4j}`. Everything before T1 organises; it does not
carry.

That is mostly good news. Because Amendment 8 is real and mechanically enforced — **zero
occurrences of "crystal" in all 61 files of `Proxigap/`** — the framing is *decoupled* from the
results and can be repaired without touching a single number. Three edits: restate §2 as a
precision claim rather than an impossibility; drop "factors into" and "provably blind"; change
"no field size can reach it" to "no increase in `p` makes T1's frozen-strip argument apply to it."

### 3. The corpus catches its own errors and the catch does not propagate

This is the operational problem, and it is the one worth engineering against. The adversarial
self-review is genuinely good — better than most research corpora, with a self-measured retraction
rate and a first-class negative ledger. But corrections are stored as prose in whichever of 790
files happened to be open, so they do not reach the claims that depend on them:

- `GAP_LEDGER.md:262` records that `Exc = Θ(n³)` is unsupported. `PROOF_PATH_conj_SA.md` asserts
  it three times. The fix is logged at `PENDING_INSIGHTS_2026-07-26.md:127` as **"Recommendation,
  unactioned"**.
- `GAP_LEDGER.md:79-84` says "proving Conj:SA does not deliver `Λ_max`. **Separate them.**" Two
  later notes write `C1 ⟸ Conj:SA`.
- `c1_chebotarev_exc.md:88` prints the datum falsifying the constant banked at `:255` of the same
  file, 180 lines later.
- Delsarte was recorded as blind in two notes and returned as the #1 recommendation, because
  nothing linked them.

Measured from git: **a correction lands every 2 commits**, and the rate roughly doubles across the
run. At that cadence, propagation cannot be manual. That is the entire argument for
`corpus/ledger.json`.

---

## Shortcuts, ranked by P(works) × payoff

**1. Adopt the corrected reduction. `P = 1.00`, payoff medium–large, cost zero.**
`c = 72/n`, and the obligation is `T_trans = O(n²)` — equivalently `Σ_z C(h,2) = O(n³)`, "`O(1)`
collision partners per multiset **on average**". Free, certainly right, and it buys a factor `n`
on every downstream target: it now suffices to prove `C_fibre = O(n)` (measured `≤ 8`) where the
old target demanded `C_fibre = O(1)`. Do this before anything else, because every other estimate
in the endgame is currently priced against the wrong obligation.

**2. Retarget from Conj:SA to `max_z N_8(z) ≤ poly(n)`. `P` high that it is the right target.**
Conj:SA is the wrong statistic (`Σ_z(·)²` instead of `max_z`) of the wrong-sized object (`m=3`
instead of `m=4j`) on the right map — and it sits inside the class T3 proves cannot work. `N_4` is
already closed uniformly in `p`; `N_8` is the first rung past it and past where the conic method
dies. This is the single highest-value change of direction available.

**3. The Eisenstein / disc-`−3` second-moment reframe. `P ≈ 0.5` correct framing, `≈0.15` yields a
proof; payoff full.** The interval control gives Conj:SA a mechanism instead of a heuristic, and
the same statement explains `3 ∤ n`, `3 | n ⟹ h_max = n/3`, and why the missing ingredient must be
`2^v`-specific. Step 1 is the unrun `n = q·2^v` ladder plus the matched `μ_n`-vs-interval
comparison. **P1 should be promoted from "refuted in its sharp form" to the main line** — what was
refuted is the dichotomy, not the mechanism.

**4. Subfield confinement of `Γ`. `P` moderate, payoff large, cost one afternoon.** Deployed FRI
draws `γ` from a degree-`e` extension while the committed word and base code are `F_p`-rational —
and the corpus has never applied subfield structure to `Γ`, the one object living in the challenge
field. Expanding in an `F_p`-basis forces `c_i = γ_i f₂` on `T` for `i ≥ 1`, so
`a > m₂ ⟹ Γ ⊆ F_p ⟹ |Γ| ≤ q^{1/e}`. At KoalaBear (`p ≈ 2^31`, `n = 2^21`, `e = 6`) that gives
`ε_mca ≈ 2^{−131}` — **clearing 128 bits with no C1 at all**, bought by parameter choice rather
than proof. Limits, stated: it bites only in band `(δ, 1−ρ]`, the middle gap is untouched, and it
needs base-field `f₁, f₂` (true at the first fold). Falsifiable at `n = 8..16`, `p = 17` or `1153`,
`q = p²`.

**5. Ideal injection under the corrected target. `P ≈ 0.20`, payoff full.** `(α) = 𝔭₂^a𝔭₀`
exactly, so same-ideal generators differ by a unit and `C_fibre` *is* the (E5′) fibre — and
(E5′) being false only says that fibre is `> 1`, not that it is large. Weber `h⁺ = 1` makes the
units explicit. This is the direct beneficiary of correction 1 and ranks above everything in the
current shortlist.

**Not shortcuts, though they look like them:**

- **A weaker constant.** `P = 1`, payoff **zero**. `C = 6(K−1)` is free for any `K` and `C = 7` is
  already banked. The difficulty is the exponent. This is the shortcut most likely to be reached
  for and it is worth nothing.
- **Scoping to the unconditional sector.** Payoff **negative** — the `104 → 74` headline is
  conditional on C1 *for the fold line*, so scoping surrenders precisely the number the paper
  exists for.
- **Per-prime certification.** `P = 0`. `Exc` is `Θ(n³)` as an *output size*; certifying means
  bounding, which is the same mathematics.
- **Delsarte / Cohn–Elkies.** Currently ranked #1 in the corpus; should be demoted to last. The LP
  is tight at the trivial majorant and lossy elsewhere. If run at all, first spend one afternoon
  on the empirical CDF of `|S(u,v)|²/n` looking for a spectral gap — `GAP_LEDGER` G6 already
  measures its absence.

