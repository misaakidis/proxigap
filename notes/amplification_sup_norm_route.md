# The amplification / direct sup-norm route: the last-door probe

*2026-07-23, amplification-sup-norm-route agent (last-door probe). Charge: the campaign has proved
the moment/tensor-power route structurally dead (`claimed_uniform_sieve_verification.md`: the honest
moment error has base `C = rank² ≥ 4`, so moments cannot separate max from typical past `k = O(log p)`;
any L² family sieve is `√#family` short of the max by construction). The ONE unprobed route is the
DIRECT sup-norm method — Iwaniec–Sarnak amplification and its trace-function descendants: bound
`N̄ = max_{z≠0} G(z) = max_ξ|P(ξ)|` directly, not via moments. This note probes it at source, sets up
the amplified second moment for our family, re-derives the amplifier-room question, computes the
usefulness thresholds at deployment, and closes with a verdict. Every claim tagged per
`RESEARCH_METHODOLOGY.md §3`; PUN-GUARD applied; negatives banked as neutral structural lemmas (§7).
Read-only wrt all owned files; NEW files only: this note + `experiments/amplification_certificate_test.py`
(run this session, output quoted in §6). Grounded in `monodromy_layer2_attack.md §3/§8`,
`partial_c1_dispersion_route.md`, `arithmetic_self_averaging_siblings.md §5`,
`geometry_of_c1_and_physics_verdict.md §2`, `FLAGSHIP_PROOF_LEDGER.md §6`,
`ethstark_absolute_bits.md`, `fri_deployment_benchmark.md`. No commit.*

**Tag legend.** `[THM]` proved · `[VERIFIED src]` confirmed against primary literature ·
`[VERIFIED-ABSTRACT]` abstract-level source check · `[GROUNDED]` rests on a corpus theorem/measurement ·
`[DERIV]` exact reasoning · `[MEASURED]` machine-checked numeric · `[OBSTRUCTION]` neutral structural
lemma · `[PUN]` blocked vocabulary transfer · `[NOT FOUND]` · `[OPEN]`.

---

## 0. VERDICT — read first

> **(b) The last door CLOSES. The amplified sup-norm estimate does NOT close on pointwise Deligne
> input for our family; the off-diagonal of the amplified second moment IS Missing Lemma X in
> different clothing. Named reason: the DIAGONAL-ENERGY OBSTRUCTION on a flat self-dual family.**
> No δ > 0 is certified; C1 status UNCHANGED `[OPEN]`. The one honest sharpening: the siblings note's
> preliminary kill ("amplifier room vanishes at `#sheaves ≈ conductor`") has the right conclusion but
> an imprecise mechanism — the room, in the counting sense `L² < #family`, does NOT vanish; what fails
> is that the binding term at critical density is **amplifier-invariant**, so every unit of amplifier
> win must be paid by off-diagonal cancellation that pointwise input cannot certify. The toll on this
> door is the same unpayable lemma. (§4.)

The closure, in three stacked mechanisms (each independently fatal; details §2, §4):

1. **FLAT-DUAL DEGENERATION `[DERIV]`.** Iwaniec–Sarnak amplification needs an exact/approximate
   spectral summation formula (pre-trace/Petersson/Kuznetsov) whose geometric side is SPARSE — few
   terms near the diagonal (hyperbolic lattice-point count + archimedean kernel decay) — so that the
   `|F|²` weight dissolves into fixed-complexity complete sums (Kloosterman), each pointwise-Weil-
   boundable. Our syndrome family lives on the flat self-dual group `𝔽_p^w`: the ONLY exact summation
   formula is Poisson/Parseval, whose dual weights are flat (every exact identity is Poisson on an
   `𝔽_p`-subspace — no lacunarity, no distance decay, no negative curvature). The amplified second
   moment with ANY nonneg kernel therefore degenerates into a Fejér-weighted **spectral triangle**
   over the energy spectrum `Ŵ(h) = Σ_z |F(z)|² e_p(−h·z)`, floored by its L¹ mass.
2. **DIAGONAL-ENERGY OBSTRUCTION `[DERIV + MEASURED]`.** The energy spectrum contains the subset
   diagonal verbatim: with `Ĝ(h) = Σ_M e_p(−h·e(M))` (the complete subset sum — an EXACT identity,
   machine-checked §6), `Ŵ(h) = (1−2A)·Ĝ(h) + (nontrivial-pair terms)` for `h ≠ 0`. But `Ĝ` is the
   Fourier-DUAL sup-norm object of the same hardness class as `F` itself (`F = inverse-Fourier of Ĝ`).
   So bounding the amplified off-diagonal = bounding the dual family = the original problem. The
   method converts the sup-norm problem for `G` into the sup-norm problem for `Ĝ` — exact circularity.
   Pointwise Deligne applies only after decomposing into bounded-rank classes, where it returns the
   class-count triangle (mechanism 3).
3. **AMPLIFIER-INVARIANCE OF THE TRIANGLE + SATO–TATE SATURATION `[DERIV, from THM]`.** In the
   `μ_s`/twist model (the corpus's `{𝓖_J}` Gauss-pair family, where per-class pointwise Deligne IS
   banked): inserting an amplifier of length `L` multiplies the off-diagonal class count by `L²` and
   the peak by `L²` — **net zero**; the binding term at critical density `d ≈ √p` is the off-diagonal
   class-count triangle `#classes × p^{κ−1/2}`, which no amplifier weight reduces (amplification
   reduces diagonal-type costs; our diagonal was never binding — at subcritical `d ≪ √p` the plain
   second moment already closes = the owned annealed). And the per-class pointwise input is
   UNIMPROVABLE at the family-max level: for a bounded-rank family with full Sato–Tate support,
   vertical equidistribution (Katz) makes the family max provably APPROACH the Weil ceiling
   (e.g. `max_a |Kl₂(a;p)| ≥ (2−ε)√p` for `p` large — equidistribution is a lower-bound machine for
   the family max). Any route through "bounded-rank pieces + pointwise bounds + max" cannot save.

**Item-1 answer (state of the art, §1):** an amplified estimate for the sup-norm of a
trace-function FAMILY at critical density (`#family ≈ conductor`) does **[NOT FOUND]** exist. What
exists: IS 1995 (archimedean, `λ^{5/24+ε}` vs local `λ^{1/4}`, saving `δ = 1/24`); KMS bilinear forms
(below-Pólya–Vinogradov ranges `M,N ∼ √p`, trivializing at completeness); FKM algebraic twists
(`p^{1/8}`, fixed form × trace function); Sawin's GL₂(𝔽_q(T)) sup-norm (automorphic Hecke
eigensheaf — a fixed object, PUN-fenced). **Item-3 answer (§3):** at deployment the usefulness
threshold is `δ ≈ 0.4–0.7` in per-character units (equivalently: the count-level certificate must
come DOWN by 160–1950+ bits from the amplified floor); every realistic amplification saving
(`1/24 … 1/4`) is a factor 2–15 short, so even a granted IS-grade theorem would be
**structural-citable, not deployment-moving** — and per the closure, not even that δ is available.
**What a full proof would need (§5):** a sparse summation formula over `𝔽_p^w` (nonexistent, flat
dual `[DERIV]`), or pointwise sub-scale bounds on the dual subset sums (circular), or cross-class
√-cancellation (= Lemma X `[NOT FOUND]`), or a designed-weight dual certificate at `L ∼ √#classes` —
which is no longer amplification but the SOS/SDP dual, i.e. the corpus's standing SDP-3 route.

---

## 1. The mechanism at source (item 1)

**Iwaniec–Sarnak 1995** `[VERIFIED src: Annals of Math. 141 (1995), 301–320, bibliographic at
annals.math.princeton.edu; exponent + mechanism confirmed via the secondary literature — the orbit-
method survey arXiv:2503.06224 and hybrid-level papers "recovering the result of Iwaniec and Sarnak",
e.g. sup-norm `≪ (λN)^{5/24+ε}"]`. For Hecke–Maass forms on arithmetic hyperbolic surfaces:
`‖u_j‖_∞ ≪ λ^{5/24+ε}`, beating the general/local (Hörmander) bound `λ^{1/4}` by `δ = 1/24`. The
engine is the **amplified pre-trace formula**: insert the nonneg amplifier
`A(f) = |Σ_{ℓ≤L} x_ℓ λ_f(ℓ)|²` into the spectral side `Σ_j A(u_j) h(t_j) |u_j(z)|²`; the geometric
side is `Σ_{ℓ₁,ℓ₂} x_{ℓ₁}x̄_{ℓ₂} Σ_{γ ∈ Hecke(ℓ₁ℓ₂)} k(z, γz)`. The win rests on FOUR pillars:

- **(α) spectral localization**: the archimedean test function `h` localizes the family to an `O(1)`
  eigenvalue window (effective family `∼ T`, not `T²`) — this GIVES the local bound before any
  amplification;
- **(β) geometric-side sparsity**: `#{γ : d(z,γz) ≤ r}` is controlled by hyperbolic lattice-point
  counting and the kernel `k` decays with distance — the off-diagonal is a SHORT sum;
- **(γ) Hecke multiplicativity**: `λ(ℓ₁)λ(ℓ₂) = Σ_d λ(ℓ₁ℓ₂/d²)` + the `T(ℓ), T(ℓ²)` trick (one of
  `λ(ℓ), λ(ℓ²)` is bounded away from 0) — the amplifier cannot die at the target;
- **(δ) pointwise Weil on fixed-complexity off-diagonal terms** (lattice counts / Kloosterman-type
  sums) — NO family large sieve is needed.

The amplifier length optimizes to a small power (`L = λ^{η}`); the win is a factor `∼ L` against the
localized family; δ is small because the off-diagonal cost grows with `L`.

**Finite-field / trace-function descendants** — what actually exists `[VERIFIED-ABSTRACT this
session + GROUNDED]`:

| result | object | range / saving | why it is not our lemma |
|---|---|---|---|
| Kowalski–Michel–Sawin, *Bilinear forms with Kloosterman sums*, Annals 186 (2017), arXiv:1511.01636 (+ 1802.09849) | `Σ_{m,n} α_m β_n Kl(mn)` — bilinear in the FAMILY parameter | nontrivial below the Pólya–Vinogradov range, `M,N ∼ p^{1/2}`; via complete 3-variable sums + ℓ-adic RH (pointwise Deligne on sum-product sheaves) | INCOMPLETE-range technology; trivializes at the complete/critical range; bounds averages, not the family max |
| Fouvry–Kowalski–Michel, *Algebraic twists of modular forms*, GAFA 25 (2015) | `Σ_n λ_f(n) K(n)`, fixed form × trace function | `p^{1/8}` saving | the spectral/amplification input lives on the FIXED GL₂ side; the trace function has fixed conductor |
| FKMRRS, short sums of trace functions | interval sums | nontrivial only above `∼ √p` lengths | fixed conductor; no family max |
| Sawin, *Geometric approach to the sup-norm problem … GL₂(𝔽_q(T))*, arXiv:1907.08098, Proc. LMS 2021 | sup-norm of a Hecke EIGENSHEAF (automorphic, function field) | stalk-cohomology / characteristic-cycle polar multiplicities; beats the GL₂/ℚ analogs | a FIXED automorphic object on Bun_G — not a critical-density family of trace functions; `[PUN]`-fence as for the GSp(4) Kuznetsov (`partial_c1_dispersion_route.md §5`) |
| Katz vertical Sato–Tate (GKM 1988) `[VERIFIED src via search corpus]` | the family `{Kl(a)}_{a∈𝔽_p^×}` | equidistribution for μ_ST | a LOWER-bound machine for the family max: `μ_ST[2−ε,2] > 0` ⟹ `max_a|Kl(a)| ≥ (2−ε)√p` for large `p` `[DERIV]` — sub-Weil family-max saving is FALSE at bounded rank |

> **State of the art for bounding the max over a FAMILY of trace-function sums directly: nothing
> sub-trivial at critical density; at bounded rank the question is closed NEGATIVELY (the max
> saturates Weil, by equidistribution itself); at growing rank it is open and is exactly our Lemma X.**
> `[DERIV + NOT FOUND; consistent with lit_sweep16 all-strands-NOT-FOUND]`

---

## 2. The amplified second moment for our family (item 2), and the exact closure failure

### 2.1 Setup (both faces)

Object `[GROUNDED: FLAGSHIP §6, geometry_of_c1 §2]`: `G(z) = #{m-subsets M ⊆ μ_n : e⃗(M) = z}`,
`z ∈ 𝔽_p^w` (power-sum syndrome, `w` small); `A = C(n,m)/p^w` (annealed, `O(1)`-ish at deployment);
`F = G − A`; target `N̄ = max_{z≠0} G(z)`. Fourier: `Ĝ(h) = Σ_M e_p(−h·e⃗(M))` — the transform of
the fibre-count function IS the complete subset sum (exact; machine-checked §6).

**Amplified second moment (z-space face).** For any amplifier
`𝒜(z) = |Σ_{h∈H₀} x_h e_p(h·(z−z*))|² ≥ 0` peaked at the extremal syndrome `z*`:
```
   |F(z*)|² ≤ [ Σ_z 𝒜(z) |F(z)|² ] / 𝒜(z*)
            = [ diag  +  Σ_{h₁≠h₂∈H₀} x_{h₁}x̄_{h₂}(phases)·Ŵ(h₁−h₂) ] / 𝒜(z*),
   Ŵ(h) = Σ_z |F(z)|² e_p(−h·z)  =  (1−2A)·Ĝ(h) + Σ_{M≠M', e⃗(M)=e⃗(M')} e_p(−h·e⃗(M))   (h≠0).
```
The `Ŵ(h≠0)` are the **shifted convolutions / autocorrelations** (`Σ_ψ Ŝ(ψ)Ŝ̄(ψ+h)`-equivalents) —
the geometric side. The `z=0` condensate term is excised, licensed by T1 `[THM]`. The general
nonneg-kernel problem is a Fejér/difference-set design: choose `B ⊆ 𝔽_p^w` (`|B| = L` "amplifier
length"), kernel `|Σ_{h∈B}…|²`; certificate `= V/L + (weighted |Ŵ| on B−B)`, `V = Σ_{z≠0}|F|²`.

**Twist-model face (`{𝓖_J}`).** In the `μ_s`/density-`d` model the same insertion multiplies each
Gauss-pair class by amplifier characters: the geometric side becomes `F_{κ+1}(J,ℓ; J',ℓ')` —
bounded-rank per class, per-class Deligne `p^{κ+1/2}` available (Layer-1 extends `[GROUNDED]`) —
ranging over `(#classes at order κ) × L²` classes. This is the dispersion note's Type-II bilinear
form `B(α,β)` with amplifier-shaped weights.

### 2.2 The decisive question — does it close on pointwise Deligne? NO. `[DERIV]`

- **z-space face.** A proof must bound the off-diagonal `Ŵ(h)` terms individually (that is what
  "boundable" means; any Deligne-type input enters per-term). But `Ŵ(h) ⊇ (1−2A)Ĝ(h)` — the
  irremovable `M=M'` diagonal — and `Ĝ` is the dual sup-norm object (same class as `F`; effective
  rank grows with the family — the (GROW) column of `claimed_uniform_sieve_verification §1`).
  Pointwise Deligne on the aggregate is vacuous (Betti ∼ family²); after decomposition into
  bounded-rank classes it returns the triangle. **Certified floor: the L¹ spectral mass
  `E_h|Ŵ(h)| ≈ c·√(C(n,m)) = c·p^{w/2}√A`** (measured, §6) — the geometric mean of trivial and
  truth, i.e. exactly HALF the bits of the trivial bound, the annealed signature — and it cannot be
  pushed lower by any pointwise input. Certified max `∼ p^{w/4}A^{1/4}`: for `w=2` this is the `√p`
  Weil-ceiling scale. **δ below the ceiling: 0.**
- **Twist face.** The amplifier multiplies off-diagonal classes by `L²` and the peak by `L²`: the
  class-count triangle `#classes·p^{κ−1/2}` is **amplifier-invariant**. At critical density
  `#classes ≈ conductor` the triangle IS the binding term (`monodromy_layer2 §3.3/§8.3`), so
  amplification has zero leverage. Beating it needs `√`-cancellation ACROSS classes = **Lemma X**
  (`partial_c1_dispersion_route §6`), verbatim.
- **Optimal amplifier length, computed honestly.** To beat the pointwise ceiling `c√p` the kernel
  must concentrate below the "Weil ball" (`≤ p^{1−2δ}/s` of the `p^w` points): by the uncertainty
  principle on `𝔽_p^w` this costs `L ≥ p^{w−1+2δ}·s`. Then `L²` off-diagonal terms against a
  diagonal budget `L·p^{w+1}s` force EACH off-diagonal correlation to cancel by `∼ p^{w−1}s` —
  family-scale, not the IS-style small power. (Contrast `w=1`, where `L ∼ p^{2δ}` and mild savings
  would suffice — the IS regime; our `w ≥ 2` families are a power of `p` LARGER than any spectrally
  sparse structure.) The escape "design the `x_ℓ` to cancel classes against each other" requires
  `L² ≳ #classes` free parameters — at which point the object is a dual/SOS certificate, not an
  amplifier: **that route exists and is the corpus's SDP-3, a different standing door.** `[DERIV]`

> **Neutral structural lemma (the door-closer).** For a syndrome family on the flat self-dual group
> `𝔽_p^w`, the amplified-second-moment method with any nonneg amplifier degenerates into a spectral
> triangle over the energy spectrum `Ŵ`; its geometric side contains the dual subset-sum family
> verbatim (diagonal-energy obstruction), so with pointwise-Deligne-only input its floor is the L¹
> spectral mass (`≈ half the trivial bits` = the annealed level), and no `δ > 0` below the
> per-character Weil ceiling is certified. The classical IS win is unavailable because its four
> pillars fail jointly: no spectral localization (α), no geometric sparsity/decay on a finite flat
> group (β), and the off-diagonal is not fixed-complexity (δ) — only (γ), amplifier
> non-degeneracy, survives. `[OBSTRUCTION]`

---

## 3. The usefulness threshold at deployment (item 3) — the numbers nobody had nailed

Anchors `[GROUNDED: ethstark_absolute_bits.md; fri_deployment_benchmark.md; FLAGSHIP §6 (prize-box
`p ≈ 2^{199.9}`)]`. Two unit systems, stated separately (PUN-guard on "Weil ceiling"):

**(a) Count units (the real C1 object `N̄`, `ε_mca ≤ (N̄·⌊n/(t+1)⌋ + nL̄ + 1)/|𝔽|`).**
At the prize box (`p ≈ 2^200`, `e=1`, `n = 2^{10}..2^{12}`, `m = n/2`, `w ≈ log₂C(n,m)/200`):

| level | log₂ at `n=2^{10}` (`w≈5`) | log₂ at `n=2^{12}` (`w≈20`) |
|---|---|---|
| trivial / Bessel (`p^{w/2}√A ≈ √C(n,m)·√…`) | ≈ 512 bits | ≈ 2045 bits |
| **amplified floor** (this probe: L¹ spectral mass, `p^{w/4}A^{1/4}`-grade) | ≈ 256 bits | ≈ 1023 bits |
| **needed** for target λ: `log₂N̄ ≤ log₂p − λ − log₂n` | 110 / 90 / 62 bits (λ=80/100/128) | 108 / 88 / 60 bits |
| conjectured truth (C1: poly(n)) | ≈ 10–30 bits | ≈ 12–36 bits |

The amplified method — even GRANTED its floor (which itself needs the owned annealed input) — stops
**≈ 150–170 bits short at `n=2^{10}` and ≈ 950+ bits short at `n=2^{12}`** of the weakest useful
level. There is no realistic-δ column here at all: the floor is a structural level, not a δ-family.

**(b) Per-character units (the `(P1)` surrogate where the `w√p` ceiling is real — the object an
IS-type theorem would actually bound).** Ceiling `(1/2)log₂p + log₂w ≈ 102` bits at `p = 2^200`.
A saving `δ` gives `≈ 102(1−δ)` bits. Thresholds (query-side, ethSTARK-calibrated `+0.412` b/q,
`s = 79/104/140`; and ε-side at `e=1`):

| δ | certified bits | vs beat-Johnson budget `s·Δb ≈ 33/43/58` | vs ε-side need `≤ 110/90/62` |
|---|---|---|---|
| 1/24 (IS-grade) | 97.8 | short by 40–65 | fails λ=100/128 |
| 1/8 (FKM-grade) | 89.3 | short by 31–56 | marginal λ=100, fails 128 |
| 1/4 (Burgess-grade, historical method ceiling) | 76.5 | short by 19–44 | fails λ=128 |
| **needed** | ≤ 33–58 | — | δ ≥ 0.39 (ε-side λ=128) … 0.68 (beat-Johnson @80) |
| C1-grade | `δ = 1 − O(log n / log p)` → 1 | ✓ | ✓ |

**Reading (honest):** every realistic amplification saving is a factor **2–15×** short of the
usefulness threshold; the thresholds themselves (`δ ≈ 0.4–0.7`) sit in Lindelöf-half territory that
no amplification argument has ever reached in any aspect, anywhere. So even in the counterfactual
where §2's closure failed and an IS-grade theorem existed for our family, its value would be purely
**structural** (first nonvacuous worst-case sub-ceiling bound for this family — citable, not
deployment-moving). At ethSTARK (`p = 2^{61}`, `e = 3`): the challenge lives in the extension, so the
amplification target is the `p^e`-family — same analysis with `log₂p → 183`, thresholds unchanged in
substance. Nothing bites. `[DERIV + MEASURED arithmetic; every input at source per the two
deployment notes]`

---

## 4. The amplifier-room question re-derived (item 4) — confirming the kill, correcting the reason

The siblings note (§5) said: *"the amplifier room VANISHES at `#sheaves ≈ conductor`"*. Checked
properly `[DERIV]`:

- **Room-as-counting does NOT vanish.** The amplifier needs `L` functions with `L² <` (something
  like) family size; our family has `p^w` members and `p^w` available characters/trace functions —
  an amplifier of length up to `p^{w−1}` is combinatorially available. The preliminary phrasing
  conflated the LARGE-SIEVE room (diagonal-vs-off-diagonal in an L² inequality — genuinely zero at
  critical density, the dead door) with the AMPLIFIER room (length budget — not zero).
- **What actually vanishes is the amplifier's LEVERAGE.** Amplification's win mechanism reduces
  diagonal-type costs (family average → weighted family average). Our binding cost at critical
  density is the off-diagonal class-count triangle, which the amplifier multiplies and divides by
  the same `L²` (§2.2). In the regime where the diagonal IS binding (`d ≪ √p`), the plain second
  moment already closes — that is the owned annealed. So: **subcritical = no amplifier needed;
  critical = no amplifier leverage.** The door is not locked for lack of room; it is a toll-door
  whose toll is Lemma X — the same `√`-cancellation-across-classes the large sieve needed.
- **The one regime where amplification would genuinely engage** is a `w = 1`-like family
  (`#family ≈ p ≈ conductor scale` — the actual IS regime, where `L ∼ p^{2δ}` and mild off-diagonal
  savings suffice). Our syndrome families have `w ≥ 2` (two power sums at the base of the tower;
  effectively `w ≈ 5–20` at deployment): the family exceeds every sparse-spectrum structure by a
  power of `p`. This is the amplification-side face of the same `#sheaves ≈ conductor` edge — reached
  now with the mechanism stated correctly. `[DERIV, sharpens siblings §5 without contradicting it]`

---

## 5. Verdict (item 5) and what a full proof would need

**Outcome (b): the amplifier room, correctly construed, is alive-but-leverageless, and the
off-diagonal shifted convolutions are NOT pointwise-boundable — they are Lemma X.** No genuine
amplified sup-norm bound with δ > 0 exists for our family; none is derivable from pointwise Deligne
input; the certified floor of the entire method class is the annealed (half-the-bits) level. The
last door of the "import a proven worst-case technique" program closes. C1 `[OPEN]`, unchanged;
no new claim banked as proved.

A full proof via this route would need ONE of `[each NOT FOUND / closed]`:
1. **A sparse summation formula** for the syndrome family (a "Kuznetsov for `𝔽_p^w`-syndrome
   families" with geometric-side sparsity). Closed in principle: on a finite flat self-dual group
   every exact summation formula is Poisson on a subspace with flat dual weights — no analog of
   hyperbolic lattice-point sparsity or archimedean kernel decay exists. `[DERIV]`
2. **Pointwise sub-scale bounds on the dual subset sums `Ĝ(h)`** — the same hardness class as the
   original object (Fourier-dual circularity, §2.2). `[OBSTRUCTION]`
3. **Cross-class `√`-cancellation** for `{𝓖_J}` uniform at `d ≈ √p` — Missing Lemma X verbatim
   (`partial_c1_dispersion_route §6`), `[NOT FOUND]`, QST-obstructed
   (`claimed_uniform_sieve_verification §2`).
4. **A designed-weight dual certificate** at `L ∼ √#classes` — no longer amplification; this is the
   SOS/SDP dual, i.e. the corpus's standing `⟨SDP-3⟩` route (parked, environment-limited). The probe
   thus INDEPENDENTLY re-derives why SDP-3 and monodromy-Layer-2 are the only live direct vehicles.

**Partial/restricted salvage (fairness check):** a `w=1` restriction (single power-sum syndrome)
would be amplification-viable in principle, but `w=1` is the rank-1/abelian degenerate case with no
USp content and no C1 content (`claimed_uniform_sieve_verification §2.3` — `C < 4 ⟺` no Sato–Tate
content); the deployed object has `w ≥ 2`. No restricted family both carries C1 content and admits
amplifier leverage. `[DERIV]`

---

## 6. The banked experiment `[MEASURED, this session]`

`experiments/amplification_certificate_test.py` — exact DP fibre counts on `μ_n ⊂ 𝔽_p^×` (`w=2`
model), exact FFT spectra, exact Fejér-box amplified certificates (proof-form: off-diagonals in
absolute value), 7 cells: `n=16, m=8, p ∈ {97,113,193,257,337,449}` (spanning `A = 1.4 → 0.06`,
including critical `A ≈ 1` at `p=113`) + `n=32, m=8, p=1153`. Key output (verbatim run):

- **[D1 PASS]** `Ĝ(h) =` complete subset sum, exactly (brute-force check, `n=8,m=4,p=17`).
- **Monotone-in-L:** the box-kernel certificate improves monotonically to the δ-kernel floor
  `cert_δ = σ² + E_h|Ŵ(h)|` and NEVER below (`L* = L_max` in all 7 cells): lengthening the amplifier
  converges to the spectral triangle; it cannot certify below the L¹ spectral mass.
- **The floor vs truth:** `cert_min/max² = 4.2 → 7.7` across `p = 113 → 449` (`n=16`) and `22.9` at
  `n=32` — the certified/true gap **grows with `p`** at fixed `n`. At criticality (`A≈1`, `p=113`):
  `√cert = 1.19·√p` — the floor sits at the Weil-ceiling scale, while the true max sits on/near the
  independent-EV band (max/σ = 4.6–11.4; the >Gumbel excess is the known deterministic/sporadic
  strata, consistent with `rem_extreme_value §3`).
- **Scale law:** `E_h|Ŵ(h)| ≈ c·√(C(n,m))`, `c ∈ [0.5, 4.4]` across all cells — the diagonal-energy
  (subset-diagonal) scale, matching §2.2's floor formula `p^{w/2}√A`.
- Caveat (binding): `n ≤ 32`, `p ≤ 1153` license nothing asymptotic; the measurement corroborates
  the exact-identity + floor derivation, it does not prove the asymptotic closure.

---

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | IS 1995: `λ^{5/24+ε}` vs local `λ^{1/4}` via amplified pre-trace formula; four pillars (localization, geometric sparsity, Hecke relations, pointwise Weil on fixed-complexity off-diagonals) | `[VERIFIED src + secondary]` |
| 2 | trace-function descendants: KMS bilinear (below-PV, `M,N∼√p`), FKM twists (`p^{1/8}`), FKMRRS, Sawin GL₂(𝔽_q(T)) sup-norm (automorphic eigensheaf, PUN-fenced) | `[VERIFIED-ABSTRACT + GROUNDED]` |
| 3 | NO amplified sup-norm estimate exists for a trace-function family at critical density; bounded-rank family max provably saturates Weil (vertical ST lower bound, `max_a|Kl(a)| → 2√p`) | `[NOT FOUND] + [DERIV from THM]` |
| 4 | exact identities: `Ĝ(h) = Σ_M e_p(−h·e⃗(M))`; `Ŵ(h) = (1−2A)Ĝ(h) +` pair terms | `[THM, elementary; machine-checked]` |
| 5 | flat-dual degeneration: any nonneg amplifier on `𝔽_p^w` → Fejér spectral triangle; floor = L¹ mass of `Ŵ` | `[DERIV]` |
| 6 | diagonal-energy obstruction: off-diagonal contains the dual sup-norm family verbatim; pointwise input floors at the annealed half-the-bits level; δ_certified = 0 | `[DERIV + MEASURED]` |
| 7 | twist-face: class-count triangle is amplifier-invariant (`L²` classes / `L²` peak); binding at `d≈√p`; beating it = Lemma X | `[DERIV, GROUNDED]` |
| 8 | amplifier-room correction: counting-room does NOT vanish; leverage does (subcritical = no need, critical = no leverage); siblings §5 conclusion confirmed, mechanism corrected | `[DERIV]` |
| 9 | usefulness thresholds: needed `δ ≈ 0.43–0.68` (per-character) / needed count-level ≤ 60–110 bits vs amplified floor 256–1023 bits; realistic δ ≤ 1/4 everywhere; even granted-IS-grade = structural-citable only | `[DERIV + MEASURED arithmetic]` |
| 10 | designed-weight escape at `L ∼ √#classes` = the SOS/SDP dual = SDP-3 (standing route, not amplification) | `[DERIV]` |
| 11 | experiment: monotone-to-floor certificates, floor at Weil-ceiling scale at criticality, gap grows with `p`, `E|Ŵ| ≈ c√C(n,m)` | `[MEASURED, exact, 7 cells]` |
| 12 | net: outcome (b) — last door closes; C1 `[OPEN]` unchanged; live direct vehicles remain SDP-3 + monodromy Layer-2 | `[VERDICT]` |

## 8. Sources & reconciliation

- Iwaniec–Sarnak, *L^∞ norms of eigenfunctions of arithmetic surfaces*, Ann. of Math. 141 (1995)
  301–320 (annals.math.princeton.edu/1995/141-2/p03); exponent/mechanism cross-confirmed via
  arXiv:2503.06224 (orbit-method sup-norm survey) and hybrid-level literature. Kowalski–Michel–Sawin,
  Ann. of Math. 186 (2017), arXiv:1511.01636; arXiv:1802.09849. Fouvry–Kowalski–Michel, GAFA 25
  (2015). Sawin, arXiv:1907.08098 / Proc. LMS 2021. Katz, *Gauss Sums, Kloosterman Sums, and
  Monodromy Groups* (1988) — vertical Sato–Tate (via search corpus this session). Corpus:
  `monodromy_layer2_attack.md`, `partial_c1_dispersion_route.md`, `claimed_uniform_sieve_verification.md`,
  `arithmetic_self_averaging_siblings.md`, `geometry_of_c1_and_physics_verdict.md`,
  `ethstark_absolute_bits.md`, `fri_deployment_benchmark.md`, `FLAGSHIP_PROOF_LEDGER.md`.
- **Reconciliation (no contradiction; two sharpenings).** Consistent with siblings §5
  (PARTIAL-ROUTE → SAME-WALL), with the room-mechanism corrected (§4); consistent with
  `monodromy_layer2 §3.4`'s three-identical-statements lemma — this note adds the FOURTH face:
  (iv) an amplified sup-norm bound below the ceiling for the syndrome family — all four fail at the
  same critical-density point. The moment door (proved dead), the large-sieve/dispersion door
  (Lemma X), and now the amplification door (this note) are one wall seen from three sides; the
  standing live attacks on C1 remain the direct ones: `⟨SDP-3⟩` and monodromy Layer-2. No owned file
  modified; no commit; nothing banked as proved.

---

## Adversarial verification

*2026-07-23, adversarial-verifier agent (separate session). Read in full: this note,
`claimed_uniform_sieve_verification.md`, `arithmetic_self_averaging_siblings.md`,
`monodromy_layer2_attack.md §3`. Re-ran `experiments/amplification_certificate_test.py` (reproduces).
Re-derived the amplified estimate independently; re-computed every §3 bit value from scratch.*

### V.1 The closure claim (outcome (b)) — CONFIRMED, and it does NOT repeat the siblings error

The task's designated failure mode — conflating LARGE-SIEVE room with AMPLIFIER room — is exactly
what §4 corrects, and the correction is right. Independent reconstruction of the amplified estimate:

- **Setup is valid.** `𝒜(z) = |Σ_{h∈B} x_h e_p(h·(z−z*))|² ≥ 0` (squared modulus), weights
  `W = |F|² ≥ 0`, so `|F(z*)|² ≤ Σ𝒜W/𝒜(z*)` is a legitimate nonneg-amplifier inequality; the
  `z=0` excision only lowers the numerator and is licensed by the owned condensate theorem. The
  peak `𝒜(z*) = |Σx_h|²` is maximal only for phase-aligned (effectively positive) `x_h` — so the
  proof-form certificate is `V/L + (Fejér-weighted average of |Ŵ| over B−B)`. **Amplifier
  nonnegativity: VALID.** Counting-room up to `L ∼ p^{w−1}`: real. `[DERIV, re-derived]`
- **The identity `Ŵ(h) = (1−2A)Ĝ(h) + Σ_{M≠M', e⃗(M)=e⃗(M')} e_p(−h·e⃗(M))` (h≠0) is exact** —
  re-derived symbolically (`(G−A)²` expansion; constant kills at `h≠0`; the `M=M'` diagonal of
  `Ĝ²`'s hat is `Ĝ` verbatim) and machine-checked (D1 reproduced). The diagonal-energy obstruction
  stands on a `[THM]`-grade identity. `[VERIFIED]`
- **Where the closure logic actually bites (stated once, sharply):** to beat the L¹-mass floor a
  designed `B` must have `B−B` concentrate on frequencies where `|Ŵ|` is sub-`Ĝ`-scale; CERTIFYING
  that requires per-frequency sub-scale bounds on `Ŵ ⊇ (1−2A)Ĝ` = pointwise bounds on the dual
  subset-sum family = the original problem (circularity), or `∼L²` free parameters = the SOS/SDP
  dual = SDP-3, not amplification. So the floor is proved for **proof-form certificates**
  (absolute-value off-diagonals with pointwise-certifiable input) — which is the correct scope for
  "does it close on pointwise Deligne only". **No δ > 0 is claimable; conversely no
  shifted-convolution family bound sneaks in, because none is claimed — the note correctly
  identifies that any δ > 0 WOULD require exactly such a bound (= Lemma X).** The §0 phrase
  "floored by its L¹ mass" must be read with the §2.2-bullet-3 caveat (designed-kernel escape =
  SDP-3); the note does state this, but the caveat is load-bearing. `[DERIV, confirmed]`
- **Sato–Tate saturation (mechanism 3): CORRECT.** Vertical equidistribution w.r.t. `μ_ST` with
  `μ_ST[2−ε,2] > 0` does force `max_a|Kl₂| ≥ (2−ε)√p` for large `p` — a standard, valid
  lower-bound argument; per-class pointwise input is unimprovable at family-max level. Dovetails
  with `claimed_uniform_sieve_verification §2.3` (`C < 4 ⟺` rank `< 2 ⟺` no ST content): bounded
  rank ⟹ Weil-saturation, growing rank ⟹ Lemma X. No gap. `[VERIFIED logic]`

### V.2 Precision defects found (none verdict-affecting)

1. **§6 "gap grows with p" is overstated.** Actual re-run (verbatim): `cert_min/max² = 4.42, 4.58,
   4.19, 13.54, 7.65` at `p = 113, 193, 257, 337, 449` — NOT monotone (dip at 257, spike at 337
   where the true max happens small). The robust statements: floor ≫ truth in EVERY cell, and the
   `n=32` cell (22.9) exceeds every `n=16` cell. "Grows" should read "grows in trend,
   non-monotonically". The note's quoted `4.2 → 7.7` smooths this.
2. **`c ∈ [0.5, 4.4]` is actually `[0.42, 4.44]`** (`p=337` cell: `L1mass = 48.1`,
   `√C(16,8) = 113.4`, `c = 0.42`). Cosmetic.
3. **D2's "useful frequencies carry no difference-set structure" is asserted in the script
   docstring but never measured or printed.** The circularity argument (V.1) covers the logical
   need, so nothing rests on it — but the docstring overstates what the experiment shows.
4. **§3(a) shortfall ranges slightly off:** at `n=2^{10}` the honest spread is 146–194 bits short
   (λ=80→128), not "150–170"; at `n=2^{12}` it is 915–963, not "950+". Order and conclusion
   unaffected (still 2 orders of magnitude past any realistic δ).

### V.3 Threshold arithmetic — independently recomputed, CONFIRMED

`log₂C(1024,512) = 1018.7` → trivial 509, floor 255 (note's 512/256: rounding, fine);
`log₂C(4096,2048) = 4089.7` → 2045/1022 (note: 2045/1023 ✓); `w ≈ 5.1 / 20.4` ✓; needed bits
`199.9 − λ − log₂n` = 110/90/62 and 108/88/60 ✓; per-character ceiling `0.5·199.9 + log₂5 = 102.3`
✓; δ-rows `102(1−δ)` = 97.8 / 89.2 / 76.5 ✓ (note's 89.3: rounding); needed
`δ ≥ 40/102 = 0.392` (ε-side λ=128) and `δ ≥ 69/102 = 0.676` (beat-Johnson @80) ✓; query budgets
`s·0.412` = 32.5/42.8/57.7 ✓. The "factor 2–15×" gap is honestly 1.6–16×; substance unchanged.
**Deployment verdict CONFIRMED: even a granted IS-grade theorem is structural-citable only.**

### V.4 FINAL RULING for the campaign

**The probe's verdict (b) SURVIVES adversarial review.** With this door charted, the route map to
Missing Lemma X / partial C1 is complete — every known "import a proven worst-case technique"
family has been probed to a named wall:

| route | status | where |
|---|---|---|
| moments / tensor-power / k-uniform sieve | **structurally dead** (`C = rank² ≥ 4`; no `C<4` family with ST content) | `claimed_uniform_sieve_verification` |
| large sieve / BFI dispersion (BV→EH) | wall = Lemma X; well-factorable INADMISSIBLE; fixed-syndrome scoped to Lemma X | `partial_c1_dispersion_route`, siblings §2 |
| log-correlated / FHK branching | mismatch, ruled out by measurement | siblings §4 |
| amplification / direct sup-norm | **CLOSED this note** (leverageless at critical density; off-diagonal = Lemma X; δ_certified = 0; deployment needs δ ≈ 0.4–0.7, method class tops at ≤ 1/4) | this note + this verification |

**Honest research state, for the record:** *one named open lemma* — Lemma X, the `d`/`k`-uniform
large sieve for `{𝓖_J}` at `#sheaves ≈ conductor`, equivalently EH-with-max for the family —
*all known routes charted; direct sup-norm = CLOSED (no δ > 0 certifiable from pointwise Deligne
input, and even a counterfactual IS-grade δ is a factor 2–16 below every usefulness threshold).*
The only live direct vehicles remain **`⟨SDP-3⟩`** (the designed-weight dual this note's own
escape-hatch analysis independently re-derives, parked/environment-limited) and **monodromy
Layer-2** (the frontal attack on Lemma X itself). There is no remaining unprobed door. C1 `[OPEN]`,
unchanged; nothing new banked as proved. *(Not committed, per instruction.)*
