# Circle and ECFFT domains: how far the crystal theory transfers off the multiplicative group

*2026-07-22, off-group-transfer agent. Charge: decide whether CIRCLE domains (Circle STARKs over
Mersenne31; Haböck–Levit–Papini, ePrint 2024/278) and ECFFT domains (elliptic-curve FFT;
Ben-Sasson–Carmon–Kopparty–Levit, ECFFT I arXiv:2107.08473 / ePrint 2021/1220, ECFFT II ePrint
2022/1542) are information crystals in an extended sense, and to catalogue exactly which of
G1–G4, the delineation theorem (residue degree `f = ord_n(p)`), the norm rigidity theorem, and the
G3 symmetry classification transfer, transfer-with-modification, or fail.*

*Read for our side: `general_crystal_theorems_G1-G4.md`, `paper_terminology_policy.md` (Amendments
1–6; canon: decimation step, layer, round, melting curve, defect, exceptional prime,
quenched/annealed), `incomplete_splitting_delineation.md` (provability governed by `f = ord_n(p)`),
`audit_norm_per_rung_PROMOTED.md` (norm rigidity), `pq_crystals_connections.md` (the Kyber `f=2`
identity — the template for "X is our crystal in disguise"), and the prior circle note
`circle_domain_frobenius.md` (which this supersedes-and-extends: it settled the arithmetic
mechanism; this note settles the crystal-class status).*

*Tag key: **[VERIFIED source]** = fetched/confirmed against the primary paper this session;
**[COMPUTED]** = sympy/numpy this session (`experiments/circle_ecfft_domains.py`); **[THM corpus]** =
established in-repo theorem re-used; **[ANALOGY]** = structural correspondence, not a theorem on both
sides; **[OPEN]** = flagged gap. Canon terms per Amendments 5–6; never "rung".*

---

## 0. VERDICT (read this first)

**CIRCLE = a TWISTED CRYSTAL. ECFFT = a crystal in an extended sense only (a "curve crystal"); most
of the quantitative theory breaks and it belongs to a sequel.**

### The crystal status of each domain

- **Circle domain (Mersenne31): a genuine multiplicative 2-power crystal, twisted onto the `p+1`
  side.** The unit circle `x²+y²=1` over `F_p` is the norm-1 torus of `F_{p²}/F_p`, cyclic of order
  `p+1`; for M31, `p+1 = 2³¹` is fully 2-smooth [COMPUTED]. The circle domain `μ_n`, `n | p+1`, is
  **our crystal `μ_{2^v}` verbatim, realized in `F_{p²}` instead of `F_p`.** Read over `F_{p²}` it is a
  **perfect crystal** (`f = 1`: `n | p+1 | p²−1`, complete splitting); read over the deployed
  `F_p`-rational code it is a **twisted crystal at residue degree `f = 2`**, `p ≡ −1 (mod n)` — the
  mirror, on the `p+1` side, of the multiplicative `n | p−1`. **This is the same phenomenon class as
  Kyber's incomplete NTT (`f = 2`)** — the `pq_crystals_connections.md` template — but at a *different*
  order-2 Frobenius element (§1.5), which is the single most surprising finding.

- **ECFFT domain: a crystal only in the extended G4 sense.** The FFT domain is a 2-power-order
  coset/subgroup of an elliptic curve group `E(F_p)`, and folding is a chain of **degree-2 isogenies**
  between *different* curves `E_0 → E_1 → …` [VERIFIED source]. G4 (the renormalization flow) transfers
  **structurally** — each 2-isogeny is exactly one decimation step, fibres are `μ_2`-cosets of a
  2-torsion point (§2.1) — but there is **no global group isomorphism to `μ_n`**, and with it G1 (the
  classification) and most of G3 (the symmetry group) fall away. It is a crystal the way a
  quasicrystal is a crystal: the renormalization tower survives, the point-group and the clean form
  classification do not.

### The single most surprising finding

**Circle and Kyber are BOTH `f = 2` twisted crystals, but they sit at genuinely different order-2
Frobenius elements, and this is measurable in char 0.** The circle's Frobenius is `x ↦ x^p = x^{−1}`
= **inversion = complex conjugation** (`p ≡ −1 mod n`); Kyber's is `x ↦ x^{257}` on `μ_512`
(`3329 ≡ 257 mod 512`, and `257 ≠ −1 = 511`) [COMPUTED]. Adding the circle's conjugate frequency to
a char-0 collision system adds **zero** new constraints (solution dim `510 → 510`), because
`δ̂(−j) = conj(δ̂(j))` is a char-0 identity for rational `δ`; adding Kyber's `257`-image adds a
**genuine** constraint (`510 → 508`) [COMPUTED, n=512]. So **the circle sits at the *degenerate*
order-2 element — the one char-0 symmetry that is free — while Kyber sits at a generic one.** This
is why the circle "buys nothing" arithmetically (`circle_domain_frobenius.md`) whereas a generic
`f = 2` (Kyber-like, or the `f > 1` gain of `incomplete_splitting_delineation.md`) makes list-decoding
*easier*: the delineation's `|Ū| ≈ (2/3)wf` closure gain is real only when the Frobenius orbit
supplies char-0-independent constraints, which for the circle it does not.

### What transfers and what breaks

| | Circle (`n\|p+1`) | ECFFT (`E(F_p)`, isogeny chain) |
|---|---|---|
| **G1** classification (allowed forms) | **transfers verbatim** — pure 2-power `μ_n`, Lam–Leung cone collapses to the antipodal generator; forms = `μ_{d₀}`-coset exchanges. Antipode = complex conjugate = group inverse | **breaks** — no roots-of-unity lattice; char-0 rigidity would be about torsion/division-polynomial relations, with no Lam–Leung/RdBS analogue [OPEN] |
| **G2** additive/mult dichotomy | **transfers** — circle is on the **multiplicative** side (`O(1)` structured forms), not additive | **new third column** — geometric/AG, distinct from both additive and multiplicative |
| **G3** symmetry group | **transfers, enlarged** — dilations (rotations, order `n`) × complement duality, **plus** the field automorphism `Aut(F_{p²}/F_p) = Z/2` acting as inversion (§1.4). Centrosymmetric (`−1 ∈ μ_n`, the antipode) | **weakens** — translations by the 2-power subgroup + `[−1]` inversion (dihedral), **no dilations**; the clean `z_j ↦ λ^j z_j` character diagonalization is lost (§2.2) |
| **G4** RG flow | **transfers verbatim** — the circle squaring/doubling map IS the norm-map fold of the function-field 2-tower over `F_{p²}`; fibres are `μ_2`-cosets | **transfers structurally** — the 2-isogeny chain IS the flow; each isogeny = one decimation step, `φ̂∘φ = [2]`, fibre = 2-torsion coset (§2.1) |
| **delineation** `f = ord_n(p)` | **transfers, at `f = 2`** — the mirror of `f=1` on the `p+1` side; but the **degenerate** `f=2` (Frobenius = free conjugation), so no rigidity gain (§1.3) | **reframed** — no `ord_n(p)`; delineation becomes ordinary/supersingular + 2-Sylow depth over the *curve* (§2.4) |
| **norm rigidity** (log p / decimation step) | **transfers, with `log p → 2 log p`** over `F_{p²}` — equivalently effective gap `γ/2` over the `F_p`-rational code (§1.3, two views of one factor 2) | **[OPEN]** — an isogeny "norm" (degree, dual isogeny) exists, but the height/resultant bound needs a char-0 lift (the curve over a number field) and a Néron–Tate-height analogue; not assembled |
| **defect theory** | exceptional primes **mirror** onto the `p+1` side; the conjugation-symmetric stratum `A=A^{−1}` is a circle-only worst-case locus | **supersingular primes, CM primes, 2-Sylow-deficient curves** are the defect axes (§2.4) |
| **existence / ensemble** (C1) | needs `n \| p+1` — still fixed by `p`; self-average over **primes** as before | **Hasse bound ⟹ crystal exists for ARBITRARY `p`** (choose the curve); C1 mutates to self-averaging over **curves at fixed `p`** (§2.5) — a genuinely different disorder ensemble |

### Paper vs sequel

- **Circle: one paragraph in the comparative-crystallography section (§11), beside the G2 dichotomy
  and the Kyber `f=2` identity.** It is the cleanest possible companion to the Kyber remark: same
  `f=2` twisted-crystal class, opposite arithmetic verdict, and it earns Mersenne31 a full `2³¹`
  crystal that the multiplicative group (`v₂(p−1)=1`) cannot supply [COMPUTED]. Draft sentence in §3.
- **ECFFT: a sequel.** The G4-flow ≅ isogeny-chain correspondence is striking and worth **one
  forward-pointing sentence** ("the renormalization flow G4 extends to any 2-power isogeny tower, at
  the cost of the point-group and the form classification — pursued in sequel"), but G1 and most of G3
  break, the norm rigidity bound is unproved off the roots of unity, and the disorder ensemble changes
  from primes to curves. Too much is open for the body; the correspondence is real enough to flag.

---

## 1. CIRCLE: the twisted crystal on the `p+1` side

### 1.1 The circle is `μ_{p+1}` inside `F_{p²}`, in two equivalent frames

The unit circle `C = {(a,b) ∈ F_p² : a²+b² = 1}` under the "rotation" group law
`(a,b)·(c,d) = (ac−bd, ad+bc)` is exactly the **norm-1 torus** `U = ker(N : F_{p²}^× → F_p^×)` via
`(a,b) ↦ a+bi`, a **cyclic group of order `p+1`** [VERIFIED source: HLP 2024/278; COMPUTED: order
`= p+1`, antipode `(−1,0) ∈ C`, for `p = 7,31,127`]. For Mersenne31, `p+1 = 2³¹` is fully 2-smooth
[COMPUTED], while `p−1 = 2·3²·7·11·31·151·331` has `v₂ = 1` — **M31 has no multiplicative 2-power
crystal at all, and the entire circle crystal `μ_{2³¹}` lives on the `p+1` side.** This is precisely
why Circle STARKs exist: they move the crystal from the (unsmooth) `p−1` group to the (2³¹-smooth)
`p+1` torus.

The circle domain `D` = the order-`n` subgroup of `C`, `n | p+1`, is therefore **our crystal
`μ_n` verbatim**, and there are two equivalent frames:

- **Frame A — over `F_{p²}`: a PERFECT crystal (`f = 1`).** `μ_n ⊆ F_{p²}^×`, `n | p+1 | p²−1`, so
  `n | (p²)−1` and `μ_n` splits completely over `F_{p²}`: residue degree `f = ord_n(p²) = 1`. In this
  frame the circle is literally `(RS[F_{p²}, μ_n, k], μ_n)`, a pure 2-power multiplicative crystal
  with **every** theorem G1–G4 applying with base field `q = p²`. Fully 2-smooth for M31.

- **Frame B — over `F_p` (the deployed, `F_p`-rational code): a TWISTED crystal at `f = 2`.** The
  Circle STARK code is `F_p`-rational (evaluations pushed to the `x`-line / real subfield). Over `F_p`,
  `p ≡ −1 (mod n)` so `f = ord_n(p) = 2`: `Φ_n` splits into **quadratics**, each prime `𝔭` above `p`
  has residue field `F_{p²}` [THM corpus: `circle_domain_frobenius.md` §1]. This is **incomplete
  splitting at `f = 2` — the exact object of `incomplete_splitting_delineation.md`, and the same class
  as Kyber's incomplete NTT** (`pq_crystals_connections.md` §1.2).

The two frames are the same crystal seen from the two fields; Frame A is why "it is a crystal," Frame
B is why "it is *twisted*."

### 1.2 The squaring/doubling fold IS the G4 norm-map fold

**[VERIFIED source + ANALOGY→exact]** The Circle FFT/FRI fold is the **group squaring map**
`π` (HLP: "the group squaring map `π` … reduces the set size by half") — group doubling `t ↦ 2t` on
`C`, preceded by the projection to the `x`-line, which is the inversion involution `(a,b) ↦ (a,−b)`
(quotient by `{±1}`). On a cyclic group of 2-power order, `[2]` has kernel the unique order-2 element
(the antipode `(−1,0)`), so it is **exactly 2-to-1 with fibres = `μ_2`-cosets** [COMPUTED]. This is
G4's decimation step verbatim: the fold is the field norm `N_{F_{p²}(X)/F_{p²}(X²)}` of the
function-field 2-tower down the circle, `x ↦ x²` with `μ_2`-coset fibres (`general_crystal_theorems`
§G4). **So "is the circle squaring map the norm-map fold of G4 in the extension?" — YES, literally**,
in Frame A; the `F_p`-rational Chebyshev form (`t ↦ 2t²−1` on the `x`-line) is its real-subfield
shadow. G4's "fixed structure = G1" telescopes identically: `∏_r Φ_{n/2^r}` forces `μ_{d₀}`-coset
constancy, i.e. the same char-0 classification.

### 1.3 Norm rigidity: `log p → 2 log p`, and the `γ/2` reconciliation

**The charge's question "log p or 2 log p — which?" resolves as: both, and they are the same factor 2
seen from the two frames.**

- **Frame A (`F_{p²}`).** The norm rigidity theorem (`audit_norm_per_rung_PROMOTED.md`: "each
  decimation step contributes a full factor log p") is a statement about the residue field of `𝔭`.
  Over `F_{p²}` each split prime `𝔭` has residue field of size `p²`, so **each decimation step
  contributes `log(p²) = 2 log p`** — the field is quadratically larger, so the crystal is *more*
  rigid per step in absolute terms. The melting curve threshold `log₂ q > (·)/γ` reads
  `2 log₂ p > (·)/γ`.

- **Frame B (`F_p`-rational).** The deployed code lives over `F_p`. Here the circle "spends" two
  `F_p`-conditions per frequency (real + imaginary parts), but §1.5 shows **the second is char-0-free**
  — so at matched `F_p`-codimension `W` only `W/2` frequency magnitudes are constrained, giving
  **effective gap `γ' = γ/2`** and `d₀` halved; `Λ_0(circle) ≈ Λ_0(mult)²`
  [THM corpus: `circle_domain_frobenius.md` §4, MEASURED 100× at `n=16`].

These are one statement: the quadratic field (`2 log p` per step, Frame A) is exactly the doubled
per-frequency cost that the `F_p`-rational reading books as `γ/2` (Frame B). **Neither is a free lunch
and neither is a penalty relative to `F_{p²}`:** the circle is a perfect `F_{p²}` crystal that, when
forced to be `F_p`-rational, pays the standard `f=2` twist. Because the twist is at the *degenerate*
Frobenius (§1.5), it yields none of the `f>1` list-decoding *gain* the delineation gives for a generic
`f=2`; on the condensate it is strictly worse than the `p−1` crystal at matched `F_p` parameters.

### 1.4 What replaces `n | p−1`; the symmetry group; the defect mirror

- **"THE ROOT `n | p−1`" is replaced by `n | p+1`** — the Aurifeuillian twin. `p−1` and `p+1` are the
  two cyclotomic pieces of `p²−1 = (p−1)(p+1)`; the multiplicative crystal lives on the first, the
  circle crystal on the second. For a Mersenne prime the split is maximal: `p−1` carries the odd part,
  `p+1 = 2^k` carries all the 2-smoothness. (Aurifeuillian is apt: `p²−1` factoring into the two
  "halves" `p∓1` is the degree-2 analogue of the Aurifeuillian factorization of `Φ_n`.)

- **G3 symmetry, enlarged.** The circle keeps the dilation group (rotations `M ↦ λM`, `λ ∈ μ_n`, order
  `n`, acting `z_j ↦ λ^j z_j`) and the complement duality (`Z/2`), exactly as G3. The **new** element is
  the field automorphism: `Aut(F_{p²}/F_p) = {1, Frob}` is now **nontrivial** (contrast the prime-field
  crystal where `Aut(F_p)=1`, G3 item 3), and `Frob` acts on the circle as **inversion** `x ↦ x^{−1}`
  (= complex conjugation, `(a,b) ↦ (a,−b)`) [COMPUTED, `p=7,31,127`]. So the circle's symmetry group is
  `(dilations μ_n) ⋊ ⟨conjugation⟩ × (complement Z/2)` — centrosymmetric (`−1 ∈ μ_n`, the antipode) and
  carrying one extra `Z/2`. **Neumann/selection-rule consequence:** the conjugation-symmetric stratum
  `A = A^{−1}` (syndromes forced into `F_p^w` rather than `F_{p²}^w`) is a distinguished worst-case
  locus with **no multiplicative analogue** [THM corpus: `circle_domain_frobenius.md` §3.2, MEASURED;
  it is `≈ √(#sets)`, real but non-dominant]. Circle-code designers should hunt worst cases there.

- **Defect mirror.** The exceptional-prime / resultant-discriminator machinery mirrors onto the `p+1`
  side: exceptional primes for the circle are primes `p ≡ −1 (mod n)` admitting a monoprime-saturated
  collision on `μ_n ⊆ F_{p²}`. The census machinery is `f=2` there, not re-run at circle scale
  [OPEN — same status as the Kyber-scale census in `pq_crystals_connections.md` §2.3].

### 1.5 The Kyber distinction: two `f=2` crystals, two different Frobenius elements

**This is the sharp new content.** Both the circle and Kyber are `f = 2` twisted crystals on a pure
2-power `μ_n`, but the order-2 Frobenius element differs, and the difference is char-0-visible:

| | circle (`n \| p+1`) | Kyber (`μ_512`, `q=3329`) |
|---|---|---|
| Frobenius `x ↦ x^q`, as element of `(Z/n)^×` | `−1` (`= 511 mod 512`) | `257` (`= 3329 mod 512`) [COMPUTED] |
| is it a char-0 symmetry of rational `δ`? | **yes** — `δ̂(−j) = conj(δ̂(j))`, always free | **no** — no char-0 identity |
| char-0 solution dim of `{j=1} ∪ Frobenius image` (`n=512`) | `510 → 510` (**+0**, free) [COMPUTED] | `510 → 508` (**+2**, genuine) [COMPUTED] |
| delineation `|Ū|` closure gain | **none** (degenerate) | **real** (the `f>1` gain) |
| list-decoding verdict vs `f=1` | neutral-to-worse (condensate squared) | easier (extra forced zeros) |

So the circle is the **degenerate** `f=2`: its Frobenius is the *unique* order-2 element of
`Gal(Q(ζ_n)/Q)` (complex conjugation) that is automatically satisfied by every integral `δ`
[THM corpus: `circle_domain_frobenius.md` §1.1, "it recovers the single most useless one"]. Kyber's
`257` is a *generic* order-2 element, so its closure supplies genuine constraints — the mechanism by
which `incomplete_splitting_delineation.md`'s `|Ū| ≈ (2/3)wf` improves list-decoding at `f>1`. **The
delineation theorem therefore has something exact to say about the circle: it is the `f=2` case at the
one Frobenius element where the closure gain vanishes**, which is exactly why the prior circle note
found "the nontrivial Frobenius buys nothing." The Kyber identity and the circle sit at opposite ends
of the same `f=2` fiber — the ideal companion pair for the paper.

---

## 2. ECFFT: a crystal in the extended G4 sense only

### 2.1 The isogeny chain IS the G4 renormalization flow

**[VERIFIED source + ANALOGY→structural]** ECFFT replaces `μ_n` with a 2-power-order subset of an
elliptic curve group `E(F_p)` and folds down a **chain of degree-2 isogenies**
`E_0 →^{φ_0} E_1 →^{φ_1} E_2 → ⋯`, each `φ_r` a 2-to-1 map to a *different* curve (BCKL, ECFFT I;
the reference implementation "precomputes the coset and isogenies used in the ECFFT", and targets
BN254's base field which "is not FFT friendly (two-adicity of 1)" [VERIFIED source]). A degree-2
isogeny `φ : E → E'` has kernel `= {O, T}` for a 2-torsion point `T`, and a dual `φ̂` with
`φ̂ ∘ φ = [2]`. Therefore:

> **G4 transfers structurally.** Each 2-isogeny `φ_r` is exactly **one decimation step**; its fibres
> are `μ_2`-cosets (cosets of the order-2 kernel), identical in structure to the `x ↦ x²` /
> `μ_2`-coset fold of G4. The isogeny chain is the norm-tower-style renormalization flow, and the
> "layer" committed at each step is the pushed-forward evaluation on `E_r`. The RG-flow reading of G4
> is thus **not special to the multiplicative group** — it is the general 2-power-isogeny-tower
> phenomenon, of which `x ↦ x²` on `μ_n` and `t ↦ 2t` on the circle are the genus-0 instances and the
> ECFFT chain is the genus-1 instance.

This is the one part of the theory that transfers cleanly to ECFFT, and it is the reason ECFFT
deserves a forward-pointing sentence.

### 2.2 G3 weakens: translations, not dilations — the point-group is lost

The multiplicative crystal's power comes from **dilations** `M ↦ λM` acting as `z_j ↦ λ^j z_j`
(multiplicative characters), which diagonalize the syndrome map and make orbit-events the correct
statistical unit (G3). The elliptic curve has **no dilation structure**: you cannot scale a subgroup by
an arbitrary element and stay a subgroup. What survives is:

- **translations** by the 2-power subgroup `E(F_p)[2^k]` (`P ↦ P + Q`), and
- the **`[−1]` inversion** `(x,y) ↦ (x,−y)` (still centrosymmetric).

Together these form a dihedral-type group of order `≈ 2·2^k` — comparable in *size* to
`dilations × duality` on `μ_n`, but **representation-theoretically much weaker**: translations act by
the elliptic addition formulas, which do **not** diagonalize the AG-code "syndrome" (Riemann–Roch data,
not power sums). There is no clean `z_j ↦ λ^j z_j` character action, so the Neumann/selection-rule
apparatus (whole adversarial channels annihilated by centrosymmetry, `crystal_lessons_security.md`
lesson 4) is reduced to the single `[−1]` parity rule and **loses the graded dilation selection rules
entirely**. **Cost, by selection-rule reasoning:** the crystal is genuinely *less symmetric*, so fewer
collision channels are forced to vanish by symmetry — the structured part is no longer pinned by a rich
character theory, and the "orbit-events" statistical unit that underwrites C1's self-averaging model
has no direct analogue. [ANALOGY; the precise cost is not quantified — OPEN.]

### 2.3 G1 breaks: no roots-of-unity lattice, no Lam–Leung

G1 rests entirely on the char-0 arithmetic of **vanishing sums of roots of unity**
(Rédei–de Bruijn–Schoenberg lattice, Lam–Leung cone; `general_crystal_theorems` §G1). On an elliptic
curve there is no `Z[ζ_n]`; the analogue of a char-0 collision would be a relation among torsion points
/ a divisor relation expressed through **division polynomials**, for which there is **no
Lam–Leung/RdBS classification**. So the crystallographic-restriction theorem — the enumeration of
allowed structured forms, and the pure-2-power hygiene rule G1(c) — **does not transfer**; whether the
ECFFT structured list is `O(1)` at constant gap is genuinely open and would need new arithmetic
(division-polynomial resultants, Néron–Tate heights). [OPEN.]

### 2.4 Defect theory: supersingular, CM, and 2-Sylow-deficient curves

The delineation axis `f = ord_n(p)` has no meaning without a fixed `μ_n`; on the curve side the
defect axes are properties of `E`:

- **2-Sylow-deficient curves** — the direct analogue of low 2-adic valuation. ECFFT needs
  `#E(F_p)` divisible by a large power of 2; a curve whose 2-Sylow is small admits too few decimation
  steps (a "shallow" crystal). This is the curve-side mirror of `v₂(p−1)` being small (which is exactly
  M31's and BN254's problem).
- **Supersingular primes.** `E/F_p` supersingular ⟺ `a_p = 0` ⟺ `#E(F_p) = p+1` [COMPUTED: `p=31`,
  `y²=x³+x` has `#E = 32 = p+1`, supersingular since `31 ≡ 3 mod 4`]. Supersingularity *pins* the order
  to `p+1` — so a supersingular curve over M31 gives `#E = 2³¹` exactly, **the elliptic incarnation of
  the circle crystal.** (Indeed the circle/norm-torus is the degenerate genus-0 shadow of the
  supersingular `#E = p+1` locus.) For a fixed curve over a number field, supersingular primes are
  sparse (density 0; Elkies: infinitely many; Lang–Trotter `≍ √x/log x` conjecturally) — a sparse,
  classified defect family, structurally like the exceptional primes.
- **CM primes.** Primes splitting/inert in the CM field of a CM curve govern the group structure and
  the available isogenies — a second classified axis with no multiplicative analogue.

### 2.5 Hasse ⟹ the crystal exists for ARBITRARY `p`; C1 self-averages over CURVES

**This is the deepest structural difference, and it inverts the disorder ensemble.** The multiplicative
crystal needs `n | p−1` and the circle needs `n | p+1` — both fixed by `p`, un-chooseable. The elliptic
curve group order ranges, by the **Hasse bound**, over the interval
`[p+1−2√p, p+1+2√p]` (width `≈ 4√p`) as `E` varies, and one can **choose** `E` to make `#E(F_p)`
divisible by a large 2-power [VERIFIED source: the ECFFT raison d'être — "elliptic curve groups can be
of any size in the Hasse–Weil interval and thus can have subgroups of large, smooth order"]. Measured
[COMPUTED, sampling `(a,b)`]:

| `p` | Hasse width `≈4√p` | best `v₂(#E)` found | fully-2-smooth curve |
|---|---|---|---|
| 31 (`=2⁵−1`) | 22 | 5 | `y²=x³+x`, `#E=32=2⁵` (supersingular) |
| 101 | 40 | 5 | `#E=96=2⁵·3` |
| 257 (`=2⁸+1`) | 64 | 8 | `y²=x³+x`, `#E=256=2⁸` |
| 1021 | 126 | 10 | `#E=1024=2¹⁰` |

A healthy fraction of curves have substantial 2-Sylow (e.g. at `p=1021`, 36/1597 sampled curves reach
`v₂=10`; the histogram decays smoothly) [COMPUTED]. Consequences:

> **The ECFFT crystal exists for every prime `p`** (and every large field), because the curve is a free
> parameter. So **the prime ensemble is no longer the disorder** — at fixed `p` there are many curves,
> and C1's self-averaging statement mutates from *"quenched worst-case list max is constant over
> primes at fixed domain type"* to *"over curves at fixed `p`."* This is a **genuinely different and
> arguably richer disorder ensemble** (a moduli-of-curves average, not a Chebotarev-of-primes average),
> and every corpus statement about the prime ensemble (C1, the exceptional-prime census, the
> quenched/annealed capacity law) would have to be **re-posed over curves** to transfer. None of that
> is done. [OPEN — this is the sharpest reason ECFFT is a sequel, not a paragraph.]

---

## 3. Verdict per domain, and paper placement

### Circle — TWISTED CRYSTAL. Transfers: G1, G2, G3(enlarged), G4, delineation(`f=2` degenerate), norm rigidity(`log p → 2 log p`).

Nothing of the class theory *fails*; the only modifications are (i) base field `F_{p²}` (Frame A) or
`f=2` twist (Frame B), (ii) an extra `Z/2` field-automorphism symmetry (inversion), (iii) the `f=2` is
the degenerate one, so the delineation gives neutral-to-worse rather than easier. **Paper placement:
one paragraph in §11 comparative crystallography, beside G2 and the Kyber remark.** Draft:

> *The circle domain of Circle STARKs (Haböck–Levit–Papini) over Mersenne31 is the same crystal on the
> other cyclotomic factor of `p²−1`: the unit circle is the norm-1 torus of `F_{p²}/F_p`, cyclic of
> order `p+1 = 2³¹`, so the circle domain `μ_{2^v}` is our pure 2-power multiplicative crystal realized
> in `F_{p²}` — a perfect crystal over `F_{p²}` (`f=1`), and a twisted crystal at residue degree `f=2`
> over the deployed `F_p`-rational code (`p ≡ −1 mod n`). This is the same incomplete-splitting class as
> Kyber's incomplete NTT, but at the opposite Frobenius element: the circle's Frobenius is complex
> conjugation `x ↦ x^{−1}`, the unique order-2 Galois element that acts freely on rational
> configurations, so — unlike Kyber's generic `f=2` — the twist yields no list-decoding gain, only the
> factor-two condensate cost. The squaring fold is the G4 norm-tower fold verbatim, and Mersenne31,
> whose multiplicative group is 2-adically flat (`v₂(p−1)=1`), obtains its entire `2³¹` crystal on the
> `p+1` side.*

### ECFFT — CRYSTAL IN THE EXTENDED SENSE ONLY. Transfers: G4(structural). Breaks: G1, most of G3, the prime ensemble. Open: norm rigidity, defect census.

The isogeny chain is a bona fide G4 renormalization flow (each 2-isogeny = one decimation step), but
the point-group collapses to translations + `[−1]`, the roots-of-unity classification has no analogue,
the norm rigidity bound is unproven off `μ_n`, and — via Hasse — the crystal exists for arbitrary `p`
with the disorder ensemble shifting from primes to curves. **Paper placement: one forward-pointing
sentence** (e.g. in §11 or the conclusion): *"The G4 renormalization flow is not special to roots of
unity: any 2-power isogeny tower (the elliptic-curve FFT of Ben-Sasson–Carmon–Kopparty–Levit) is a
decimation flow, but off the multiplicative group the crystallographic classification (G1) and the
dilation point-group (G3) are lost, and the disorder ensemble becomes the moduli of curves at fixed `p`
rather than the primes — a sequel."*

---

## 4. Source ledger

| # | claim | tag |
|---|---|---|
| 1 | M31: `v₂(p−1)=1`, `p+1=2³¹`; no mult crystal, full circle crystal | [COMPUTED] |
| 2 | circle = norm-1 torus of `F_{p²}/F_p`, cyclic order `p+1`; squaring fold halves the set | [VERIFIED source: HLP 2024/278] + [COMPUTED order/antipode] |
| 3 | Frame A (`F_{p²}`) perfect `f=1`; Frame B (`F_p`) twisted `f=2`, `p≡−1 mod n` | [THM corpus: `circle_domain_frobenius.md`] + [COMPUTED] |
| 4 | circle squaring/doubling = G4 norm-map fold; `[2]` on 2-power group is 2-to-1, `μ_2`-coset fibres | [ANALOGY→exact] + [COMPUTED] |
| 5 | norm rigidity `log p → 2 log p` (Frame A) = `γ/2` (Frame B), one factor 2 | [DERIV, this note] + [THM corpus `circle_domain_frobenius.md` §4] |
| 6 | circle Frobenius = `−1` (inversion), char-0 free (`510→510`); Kyber = `257`, genuine (`510→508`) | [COMPUTED, n=512] |
| 7 | circle is the *degenerate* `f=2`; delineation closure gain vanishes here, real for Kyber | [DERIV] + [THM corpus: delineation, `circle_domain_frobenius.md` §1.1] |
| 8 | G3 circle: dilations × duality × field-conjugation (`Z/2`, inversion); conj-symmetric stratum worst-case locus | [DERIV] + [THM corpus `circle_domain_frobenius.md` §3.2] |
| 9 | ECFFT folds via degree-2 isogeny chain between different curves; BN254 two-adicity 1 | [VERIFIED source: BCKL ECFFT I; impl README] |
| 10 | 2-isogeny `φ̂∘φ=[2]`, kernel a 2-torsion point → G4 decimation step, `μ_2`-coset fibre | [ANALOGY→structural] + [COMPUTED fold] |
| 11 | G3 on `E`: translations + `[−1]`, no dilations; character diagonalization lost | [ANALOGY/DERIV] |
| 12 | G1 breaks: no roots-of-unity lattice / Lam–Leung analogue on `E` | [OPEN] |
| 13 | defects: supersingular (`#E=p+1`), CM, 2-Sylow-deficient curves | [COMPUTED supersingular `p=31`] + [ANALOGY] |
| 14 | Hasse (width `≈4√p`) ⟹ crystal for arbitrary `p` via curve choice; C1 self-averages over curves | [VERIFIED source: ECFFT rationale] + [COMPUTED ensemble] |

**Honest gaps.** (i) The ECFFT norm-rigidity analogue (an isogeny-height/division-polynomial resultant
bound) is not assembled — the deepest open item. (ii) The G1 classification off `μ_n` is fully open (no
Lam–Leung analogue). (iii) The curve-ensemble form of C1 is posed, not proved. (iv) Circle-scale and
curve-scale exceptional-prime censuses are not run (same status as the Kyber-scale census). (v) The
`γ/2 = 2 log p` reconciliation is [DERIV] at the level of matched `F_p`-codimension, inheriting the
circle note's transport caveat (the HLP AG-code ↔ power-sum-fibre dictionary is not re-audited here).

*Artifact (new): `experiments/circle_ecfft_domains.py` — M31 smoothness, circle order/antipode/Frobenius,
char-0 freeness of the circle vs Kyber Frobenius elements, EC 2-Sylow curve-ensemble at `p=31..1021`,
the `[2]` fold. Runtime `< 1` min. No existing files edited.*
