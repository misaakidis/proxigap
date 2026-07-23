# Carrying the circle's (known) 62-bit budget through to γ* and the Stwo covered strip (Circle STARKs / M31): a deployment corollary + rank-vs-height reconciliation

*2026-07-23, circle covered-strip transfer agent. Charge: write the covered-strip statement
(`audit_norm_per_rung_PROMOTED.md` R1: `γ* = (1+log₂n)/(2 log₂ q)`, `Λ_max = Λ₀`) over the
circle domain of Circle STARKs (Haböck–Levit–Papini, ePrint 2024/278) as far as it honestly
goes, and decide the single load-bearing question — does the covered-strip field budget for
M31 read `log₂ p = 31` or `log₂ p² = 62`. Extends and COMPLETES (does not contradict)
`circle_domain_frobenius.md`, `circle_ecfft_domains.md`, `incomplete_splitting_delineation.md`,
`general_crystal_theorems_G1-G4.md` (G4 fold=norm-map), `audit_norm_per_rung_PROMOTED.md`,
`fri_deployment_benchmark.md` §7 (the open task this closes). New artifact:
`experiments/circle_strip_check.py` (pure stdlib, < 3.5 min). No existing file edited; no commit.*

*Tag key per `RESEARCH_METHODOLOGY.md` §3: **[THM corpus]** = established in-repo theorem re-used;
**[THM-grade, this note]** = assembled here from corpus theorems with a proof; **[MEASURED]** =
`circle_strip_check.py` this session; **[DERIV]** = derivation this note; **[VERIFIED corpus/source]**;
**[OPEN]** = named gap. Pun guard (§8) and admissibility rule applied.*

---

## CORRECTION 2026-07-23 (post independent-judge review; `judge_circle_transfer.md`)

*Recorded per `RESEARCH_METHODOLOGY.md` §6 — retraction as a first-class output, not a silent rewrite.
Verdict was SOUND-WITH-CORRECTIONS; the arithmetic crux SURVIVED full re-derivation: the `v_p(N)`
doubling is the residue degree `f = 2` (two independent bookkeepings — fixed-`𝔭` product and ideal-norm
`Σ f·v_𝔭` — agree at `2⌈w/2⌉`), the `−j` zero is NOT a double-count, and the archimedean ceiling is
genuinely frame-invariant (same `ℚ(ζ_n)`, same integer `N`; judge §A). All fixes are to **novelty,
attribution, and the strength of the deployed-code claim — not to the math.***

- **[MAJOR — F1] The 62-bit budget is NOT discovered here; it is [THM corpus].** `γ*_circle =
  (1+log₂n)/(2 log₂ p²)` is the `2 log p`/decimation-step budget already in `circle_ecfft_domains.md`
  §1.3 ("melting threshold reads `2 log₂ p > (·)/γ`" = `γ*` halved), and the `f=2` height halving
  `death ∝ 1/(fγ)` is `incomplete_splitting_delineation.md` §3. This note ASSEMBLES those two corpus
  theorems and CARRIES the budget through to `γ*`, the Stwo strip table, and the rank-vs-height
  reconciliation. Retitled; the genuinely new content is (a) the Stwo strip numbers, (b) the `F_p`
  safe-direction argument, (c) the height-vs-rank framing.
- **[MAJOR — F2] The benchmark said `N/A(circle)`, not "31-bit empty."** `fri_deployment_benchmark.md`'s
  considered position for M31-circle is `N/A(circle) f=2 twisted` / "does not literally apply" / "the
  covered-strip transfer to the circle domain is not written" — it left the circle **UNPRICED**. No corpus
  note endorsed a 31-bit reading; the naive `log₂ p = 31` substitution *would* give `γ*=0.339` (empty),
  but that is a strawman. This note **prices** the previously-`N/A` cell; it does not overturn a verdict.
  All "flips from EMPTY" language removed.
- **[MAJOR — F3] The deployed-code identification is an unaudited x-line↔RS transport — promoted into the
  VERDICT.** The deployed HLP/Stwo code is the `F_p`-rational x-line / real-subfield (symmetric
  Laurent / Chebyshev) code, NOT literally the conjugation-fixed subcode of `RS[F_{p²}, μ_n, k]` at the
  *same* `k`: a symmetric Laurent poly of degree `<k` occupies `{z^0..z^{k−1}} ∪ {z^{n−k+1}..z^{n−1}}`,
  i.e. a *two-sided* RS of one-sided dimension `≈2k`. So the 62-bit **list-size bound over
  `RS[F_{p²}, μ_n, k]` is solid**, but its transfer to the deployed code — and the specific
  `(0.169, 0.207)` rate/strip numbers — is `[DERIV]` on the unaudited degree/rate dictionary.
  "Goldilocks-class" is qualified throughout to **"Goldilocks-*budget*, deployed-transfer-conditional"**
  (Goldilocks' strip is [THM] directly on its `RS[F_p, μ_n, k]`; the circle's is a transport-conditional
  upper bound — different epistemic status).
- **[MINOR — F4]** Experiment B's "ratio 2.00" is the algebraic identity `(med/w)/(med/2w)=2`, not a
  measurement — relabelled a consistency check; A0 (frame-free closure) + the height derivation carry the
  doubling.
- **[MINOR — F5]** Experiment A confounds prime with domain (mult `p=17/97` vs circle `p=31`, disjoint
  `δ`-populations); the char-0 **norm** doubling is exhibited at one controlled cell `(32,4,2)`. A0 + the
  derivation are load-bearing; A is illustrative.
- **[MINOR — F6]** The fold-line list→proximity-gap transfer is not merely "open" — it is resolved-
  **NEGATIVE** for FRI-native shortcuts (`descent_e2_dial_attempt.md`: the `e₂`-dial is "not turnable,"
  the fold sector is irreducibly gated on arithmetic self-averaging "with no FRI-native shortcut").
  Taxonomy/fence updated: the soundness conversion is gated on self-averaging, and the FRI-specific route
  is CLOSED, not pending.

---

## 0. VERDICT (read this first)

> **The circle's covered-strip field budget is `log₂ p² = 62 BITS` — a KNOWN corpus fact
> (`circle_ecfft_domains.md` §1.3 [THM corpus]: `2 log p` per decimation step; `incomplete_splitting_
> delineation.md` §3: `death ∝ 1/(fγ)`, here `f = 2`). This note CARRIES that budget through to `γ*`,
> the Stwo strip, and a reconciliation of why it holds.** The circle's fold is the `f = 2` twisted
> decimation, and its degenerate Frobenius (`p ≡ −1 (mod n)`, complex conjugation) **doubles the
> forced-zero count** in the norm-rigidity argument — `|Ū| = 2w` on the circle vs `w` multiplicatively
> — while leaving the archimedean ceiling `|Res(Φ_n, f_D)| ≤ (2k)^{n/4}` **identical**. A nonzero
> integer with `p^{2w} | N` and that ceiling forces rigidity at **half** the `log₂ p` of the
> multiplicative case:
> ```
>     γ*_circle  =  (1 + log₂ n) / (2 · log₂ p²)  =  (1 + log₂ n) / (4 · log₂ p).
> ```
> **Carried to Stwo/M31, this PRICES a covered strip the benchmark left `N/A` (unpriced), and the
> price is Goldilocks-*budget*.** At `ρ = 1/2, n = 2²⁰` the naive multiplicative substitution
> `log₂ p = 31` — which no corpus note endorses for a domain living in `F_{p²}` — would give
> `γ* = 0.339 > γ_J = 0.207` (empty); the correct 62-bit budget gives `γ* = 0.169 < γ_J = 0.207`,
> **budget-strip `(0.169, 0.207)`, the same `γ*` window as Goldilocks (64-bit, `γ* = 0.164`).** M31,
> 2-adically flat multiplicatively (`v₂(p−1) = 1`, no multiplicative strip at all), gets this on the
> `p+1` side.
>
> **LOUD CAVEAT (F3), carried at headline volume.** The `(0.169, 0.207)` numbers are a budget on the
> abstract code `RS[F_{p²}, μ_n, k]` (Frame A), where they are solid. The **deployed** Stwo code is the
> `F_p`-rational x-line / real-subfield (symmetric Laurent / Chebyshev) code, which is **not** the
> same-`k` subcode of `RS[F_{p²}, μ_n, k]` — a symmetric degree-`<k` Laurent polynomial sits in a
> *two-sided* RS of one-sided dimension `≈ 2k`. So the deployed strip is `[DERIV]` on an **unaudited
> x-line↔RS degree/rate dictionary** (the transport `stark_playbook.md` §8 demands), and even the rate
> `ρ` that sets the endpoints is not pinned. Read the Stwo consequence as **budget-Goldilocks-class,
> deployed-transfer-conditional**, not a [THM] strip on the deployed code.

**The crux, in one sentence.** The circle's conjugate frequency `−j` is FREE as a *constraint on
`δ`* (it does not raise the rank — this is what `circle_domain_frobenius.md` proved and called
"buys nothing"), but it is an INDEPENDENT factor of `p` in the *char-0 norm `N`* (it raises the
height valuation `v_p(N)`) — and the covered strip is a **height** statement, not a rank statement.
The prior circle notes checked the rank/condensate side and stopped; the height side is where the
twist pays, and it pays exactly one octave (factor 2 = `31 → 62` bits). [DERIV + MEASURED]

**Where the circle syndromes live (the question that decides 31 vs 62).** The syndrome
`S_j = Σ_{z∈M} z^j` lives in **`F_{p²}`** (the circle is the norm-1 torus of `F_{p²}/F_p`); for
rational `δ` it is self-conjugate (`S_{−j} = \overline{S_j}`). The char-0 norm `N = Res(Φ_n, f_D)`
is a rational integer (frame-free), but its `p`-adic valuation is controlled by the residue field
of the prime `𝔭 | p`, which for `n | p+1` is **`F_{p²}` (residue degree `f = 2`)**. Syndromes live
in `F_{p²}`; the rigidity budget is `log₂|F_{p²}| = 62`. [DERIV, decisive]

### Outcome taxonomy (methodology §7)

| status | statement |
|---|---|
| **TRANSFERRED [THM corpus, assembled + carried here]** | the covered-strip **list** bound over the *abstract* code `RS[F_{p²}, μ_n, k]` (Frame A) at field budget `2 log₂ p`: `γ*_circle = (1+log₂n)/(2 log₂ p²)`, `Λ_max = Λ₀ = C(n/d₀, m/d₀)`. This is **already corpus** — (a) `circle_ecfft_domains.md` §1.3 [THM corpus]: circle `= μ_n` over `F_{p²}` (perfect `f=1` crystal, all of G1–G4 with `q = p²`; "`2 log p` per step"); (b) `incomplete_splitting_delineation.md` §3 [THM] `f=2` height halving `1/(fγ)`. What this note **adds**: assembling (a)+(b) into `γ*_circle`, the exact re-verification (§4), and the carry to the Stwo strip. NOT a new budget. |
| **TRANSFERS-WITH-NAMED-GAP (deployed code)** → **GAP NOW DISCHARGED (2026-07-23)** | the transfer from the abstract `RS[F_{p²}, μ_n, k]` bound to the **deployed** Stwo code was `[DERIV]` on an unaudited dictionary. The deployed code is the `F_p`-rational x-line / symmetric-Laurent code — a symmetric degree-`<k` Laurent poly lives in a two-sided RS of one-sided dim `≈ 2k`. **UPDATE (`xline_rs_transport_audit.md`, judge-reviewed `judge_xline_transport.md`):** the transport is now PERFORMED — multiplication by the nowhere-zero `z^d` is a Hamming isometry mapping the deployed two-sided code onto the *literal* `RS[F_{p²}, D, K]` at the deployed dimension `K = 2d+1` (so the "≈2k" was a mislabel: `K` IS the deployed message-dim = RS-dim = rate numerator, `ρ=K/n`), and the twin-coset domain is a union of full `μ_{d₀}`-cosets so the `Λ₀` classification applies verbatim (Experiment D). So the `(0.169, 0.207)` Stwo numbers are a **Goldilocks-equivalent deployed list-size budget**, conditional only on the shared self-averaging soundness gate. Residual (`twin_coset_rigidity.md`, judge-reviewed): the twin-coset Λ₀ *upper bound* (block-free rigidity) is strongly evidenced — [THM] fold-descent + exhaustive in-strip injectivity incl. p=127 — but the per-rung base case on the two-arc domain is OPEN (coupling-elimination proof route refuted; "same γ*" on numerics). The Λ₀ *count* (lower bound) is [THM]. |
| **TRANSFERS-WITH-NAMED-GAP (soundness)** | the **soundness-bit** conversion (list-size → proximity-gap radius) is gated on arithmetic self-averaging exactly as the multiplicative case, and — the sharpened status — the FRI-native shortcut is **resolved NEGATIVE** (`descent_e2_dial_attempt.md`: the `e₂`-dial is not turnable; the fold sector is irreducibly self-averaging "with no FRI-native shortcut"). So the circle gives a **list-size** budget-strip; the soundness radius is NOT pending an open lemma but *known to require self-averaging with no FRI-specific discharge* — identical to Goldilocks. Johnson stays the honest proved soundness radius. |
| **OBSTRUCTION (neutral structural lemma)** | the conjugation-symmetric stratum `A = A^{−1}` is a circle-only locus where the syndrome falls to `F_p` (31-bit budget) and the gas density is elevated `p^w`-fold; it is `≈ √(#sets)`, sub-dominant, but the one place the 62-bit reading does not hold (§6.2). And: the `f=2` gain is a **constant factor (2×)** — degenerate at the residue endpoint `γ = 1/log n` (constant `f` dies at F1, `incomplete_splitting_delineation.md` §4), so this is a Goldilocks-*budget* constant-factor result, **not** an asymptotic capacity improvement. |

---

## 1. Setup: mapping the covered-strip objects onto the circle

### 1.1 Circle codes and the fold [VERIFIED source: HLP 2024/278 + THM corpus]

The Haböck–Levit–Papini circle code evaluates a bounded-degree bivariate polynomial space on the
unit circle `C = {(x,y) ∈ F_p² : x²+y² = 1}`; genus 0 makes it a generalized RS code
(`lit_sweep20` C3). The circle group law `(a,b)·(c,d) = (ac−bd, ad+bc)` identifies `C` with the
**norm-1 torus** `U = ker(N : F_{p²}^× → F_p^×)` via `(a,b) ↦ a+bi`, cyclic of order `p+1`
[VERIFIED source]. For **M31**, `p+1 = 2³¹` is fully 2-smooth while `p−1` has `v₂ = 1` [COMPUTED,
`circle_ecfft_domains.md`] — the FRI domain `D` = order-`n` subgroup `μ_n ⊆ C`, `n | p+1 = 2³¹`.

The **fold** is the circle group-squaring / projection to the `x`-line: `π : t ↦ 2t` on the
`p+1`-group, equivalently the FRI decimation `x ↦ x²` with fibres the `μ_2`-cosets (kernel = the
antipode `(−1,0)`). This IS the G4 norm-map fold **verbatim** — the function-field norm
`N_{F_{p²}(X)/F_{p²}(X²)}` of the 2-tower down the circle [THM corpus: `circle_ecfft_domains.md` §1.2,
`general_crystal_theorems_G1-G4.md` G4; COMPUTED `[2]` is 2-to-1 with `μ_2`-coset fibres]. Pun guard:
this is a literal field norm and a literal decimation, not a shared word (§8). ✓

### 1.2 The syndrome `E_w` on the circle

Multiplicatively, `E_w(M) = (S_1, …, S_w)`, `S_j = Σ_{a∈M} a^j ∈ F_p` (Newton power sums). On the
circle:

> **`E_w(M) = (S_1, …, S_w)`, `S_j = Σ_{z∈M} z^j ∈ F_{p²}`** — the power sum in the circle group
> (multiplication in `F_{p²}`). In real coordinates `z = (x,y)`, `z^j = (T_j(x), y·U_{j−1}(x))`
> (Chebyshev), so `S_j = (Σ_i T_j(x_i), Σ_i y_i U_{j−1}(x_i))` is the pair of `F_p`-components —
> the "2 `F_p`-conditions per frequency" of `circle_domain_frobenius.md` §1.

The load-bearing fact: for a **rational** collision difference `δ = 1_M − 1_{M'} ∈ {−1,0,1}^n`,
`S_{−j}(δ) = \overline{S_j(δ)}` (complex conjugation). So the syndrome is genuinely `F_{p²}`-valued
but **self-conjugate**, and the `−j` frequency is *determined by* the `j` frequency. [THM corpus]

### 1.3 What replaces the `μ_{d₀}`-coset condensate (the systematic-absence stratum)

`μ_{d₀} ⊆ μ_n` is a genuine 2-power subgroup of the circle (order `d₀`, `d₀` = least 2-power `> w`).
A full `μ_{d₀}`-coset sum vanishes at every frequency `j` with `d₀ ∤ j` (systematic absence,
identical mechanism). Therefore:

> **The `μ_{d₀}`-coset condensate transfers VERBATIM** — the structured forms are unions of full
> `μ_{d₀}`-coset exchanges, `Λ₀ = C(n/d₀, m/d₀)`, exactly as multiplicatively (G1 transfers,
> `circle_ecfft_domains.md` §0). The Lam–Leung cone collapses to the antipodal generator (pure
> 2-power `μ_n`); the antipode `= complex conjugate = group inverse`. [THM corpus]

The circle adds ONE distinguished sub-stratum with no multiplicative analogue: the
**conjugation-symmetric locus `A = A^{−1}`** (§6.2), where the syndrome is forced into `F_p^w`
rather than `F_{p²}^w`. This is the systematic-absence stratum's circle-only companion; it is where
worst cases should be hunted, and the one place the 62-bit reading weakens (§6.2). [THM corpus,
`circle_domain_frobenius.md` §3.2]

---

## 2. The decisive question: 31 or 62 — height vs rank

The covered-strip theorem is a **height** (norm-rigidity) statement. Its engine
(`audit_norm_per_rung_PROMOTED.md` §1, `incomplete_splitting_delineation.md` §3): a *block-free*
collision forces the nonzero rational integer
```
    N = Res(Φ_n, f_D) = ∏_{c ∈ (Z/n)^×} f_D(ζ^c) ∈ Z ,   f_D(X) = Σ_i δ_i X^i ,
```
to satisfy simultaneously
```
    (archimedean)  |N| ≤ (2k)^{n/4}      [char-0, k = |supp δ| ≤ min(2m,n)]
    (p-adic)       v_p(N) ≥ (forced-zero count) .
```
These two bounds on one integer force `(forced-zero count)·log₂ p ≤ (n/4) log₂(2k)`. Solving for the
threshold gap gives `γ*`. **Everything hinges on the forced-zero count.**

### 2.1 The forced-zero count doubles on the circle (the mechanism)

The prime `𝔭 | p` in `Z[ζ_n]` has residue degree `f = ord_n(p)`. For `n | p−1` (multiplicative),
`f = 1`, residue field `F_p`; for `n | p+1` (circle), `p ≡ −1 (mod n)`, `f = 2`, residue field
`F_{p²}` [THM corpus, `circle_domain_frobenius.md` §1]. The reduction `Z[ζ_n]/𝔭 ≅ F_{p^f}` sends
`ζ ↦ ω` (a primitive `n`-th root), and `f_D(ζ^c) ≡ 0 (mod 𝔭) ⟺ f̄_D(ω^c) = 0` in `F_{p^f}`.

A collision imposes `f̄_D(ω^j) = 0` for `j = 1..w`. On the circle `f̄_D ∈ F_p[X]`, so
Frobenius (`ω ↦ ω^p = ω^{−1}`) sends each root `ω^j` to a second root `ω^{−j}`:

> **[THM corpus, delineation §1] The forced-zero closure is `Ū = ⋃_{j≤w}{±j} = {±1,…,±w}`, of size
> `|Ū| = 2w`** (circle, `f=2`), versus `Ū = {1,…,w}`, `|Ū| = w` (multiplicative, `f=1`). Hence
> `v_p(N) ≥ 2·⌈w/2⌉` on the circle vs `⌈w/2⌉` multiplicatively — **doubled**.

### 2.2 The "free conjugate" is free as a constraint but NOT as a height factor — resolving the apparent paradox

`circle_domain_frobenius.md` proved the `−j` condition is FREE for rational `δ`
(`δ̂(−j) = \overline{δ̂(j)}`), so it adds **no rank** — "the circle recovers the single most useless
Galois element." How can a redundant constraint double `v_p(N)`?

> **[DERIV] Because `N` is a PRODUCT over all `φ(n)` conjugates, and `f_D(ζ^j)`, `f_D(ζ^{−j})` are
> two DISTINCT factors, both `≡ 0 (mod 𝔭)`.** Concretely: the decomposition group `⟨c⟩` (`c` =
> complex conjugation `= Frobenius`) fixes `𝔭`, so `v_𝔭(f_D(ζ^{−j})) = v_𝔭(c·f_D(ζ^j)) =
> v_{c(𝔭)}(f_D(ζ^j)) = v_𝔭(f_D(ζ^j)) ≥ 1`. Both factors carry a `𝔭`, and `v_p(N) = v_𝔭(N) =
> Σ_c v_𝔭(f_D(ζ^c)) ≥ 2⌈w/2⌉`. The conjugate zero is redundant for the *rank of the linear system*
> (one complex equation = its own conjugate) but is an *independent factor of the integer `N`* (the
> product does not know the factors are conjugate; it counts both).

So the two circle notes and this note are all correct about different objects: **rank** (rank stays
1 — no new collision *forms*, `Λ₀` unchanged) vs **height** (`v_p(N)` doubles — rigidity at half the
field). The covered strip is height. This is the new content.

### 2.3 The circle `γ*`, and Frame A = Frame B

Plugging `v_p(N) ≥ 2⌈w/2⌉ ≈ w` (circle) into `v_p(N) log₂ p ≤ (n/4) log₂(2k)`:
```
    circle:  w · log₂ p ≤ (n/4) log₂(2k)  ⟹  γ*_circle = (1+log₂n)/(4 log₂ p) = (1+log₂n)/(2 log₂ p²)
    mult:   (w/2)·log₂ p ≤ (n/4) log₂(2k)  ⟹  γ*_mult   = (1+log₂n)/(2 log₂ p) .
```
`γ*_circle = γ*_mult / 2`. **Two frames, one factor 2** (as `circle_ecfft_domains.md` §1.3 noted for
rigidity but did not carry to `γ*`):

- **Frame A (`F_{p²}`).** The circle is `μ_n` over `F_{p²}` — a *perfect `f=1` crystal* with base
  field `q = p²`. R1 applies verbatim: `γ* = (1+log₂n)/(2 log₂ q) = (1+log₂n)/(2 log₂ p²)`. Each
  decimation step contributes `log(p²) = 2 log p` of rigidity [THM corpus].
- **Frame B (`F_p`-rational).** The deployed code spends 2 `F_p`-conditions per frequency, the second
  free (§2.2); the forced-zero doubling books the same `2 log p`. The `γ/2` "penalty" of
  `circle_domain_frobenius.md` §4 is the SAME factor seen at matched `F_p`-codimension `W` (§5),
  which is *not* the covered-strip matching.

Both frames give **62 bits** for the abstract code `RS[F_{p²}, μ_n, k]`. **The deployed-code transfer
is where the caveat bites (F3).** The intuition "the deployed `F_p`-rational circle list `⊆` the
`F_{p²}` list, so the 62-bit bound is a safe upper bound" is *directionally* right but **not at the
same `k`**: the deployed code is the symmetric-Laurent / Chebyshev code `span{T_j(x)} ↔
span{z^j + z^{−j}}`, and a symmetric degree-`<k` Laurent polynomial occupies `{z^0..z^{k−1}} ∪
{z^{n−k+1}..z^{n−1}}` — a *two-sided* RS of one-sided dimension `≈ 2k`, not the one-sided
`RS[F_{p²}, μ_n, k]`. So the inclusion, and with it the **rate `ρ`** that fixes the strip endpoints,
is the unaudited x-line↔RS degree/rate dictionary (`stark_playbook.md` §8; `circle_ecfft_domains.md`
open gap v). **The 62-bit list-size bound over `RS[F_{p²}, μ_n, k]` is solid; its attachment to the
deployed code is `[DERIV]` on that dictionary, and the specific `(0.169, 0.207)` numbers inherit the
conditionality.** [DERIV, fenced]

---

## 3. Why this is the delineation's `f=2` — and why it is not the "no-gain" case

`incomplete_splitting_delineation.md` gives death threshold `∝ 1/(fγ)`; the circle is its `f=2`
instance (`γ*_circle = γ*_mult / f`, `f=2`). The delineation flags `f=2` as "degenerate," which is
correct for a **different** metric: the delineation's *list-decoding closure gain* `|Ū| ≈ (2/3)wf`
that makes decoding *easier* requires the Frobenius orbit to supply char-0-**independent
constraints** (Kyber's generic `f=2` at `257` does; the circle's `−1` does not — the `510→510` vs
`510→508` measurement, `circle_ecfft_domains.md` §1.5). **That "gain" is a rank/closure statement.
The covered strip is a height statement, and the height gain (`v_p(N)` doubling) is REAL for the
circle regardless of the rank degeneracy** — it needs only that the conjugate is a *distinct factor*
of `N`, which it is. So:

> **[DERIV] The circle is the `f=2` case at the Frobenius element where the *closure/list-decoding*
> gain vanishes but the *height/covered-strip* gain is full.** The delineation's "degenerate" and
> this note's "62-bit strip" are compatible: no closure gain (rank), full rigidity gain (height).

---

## 4. Measurement (`experiments/circle_strip_check.py`, pure stdlib)

Four experiments; all [MEASURED] this session.

**A0 — the `|Ū|` doubling is combinatorial and exact.** Closure of `{1..w}` under `j ↦ p·j (mod n)`:

```
   n  w |  mult f=1 (x1)   circle f=2 (x-1)  ratio | f=4 (x3)
  16  2 | |Ubar|=2         |Ubar|=4          2.00  | |Ubar|=6   (cross-checks delineation:
  16  3 | |Ubar|=3         |Ubar|=6          2.00  | |Ubar|=6    closure of {1,2,3} x3 mod16
  32  4 | |Ubar|=4         |Ubar|=8          2.00  | |Ubar|=14   = {1,2,3,6,9,11}, size 6)
  64  8 | |Ubar|=8         |Ubar|=16         2.00  | |Ubar|=46
```
Circle `|Ū| = 2 × mult |Ū|` exactly, at every `(n,w)`; the `f=4` column reproduces the delineation's
worked closure (size 6) — a source cross-check of the closure machinery.

**A — the doubling in the char-0 NORM `v_p(N)` [ILLUSTRATIVE, F5].** Enumerate real block-free
collisions, compute the exact integer `N = Res(Φ_d, f_D)` (Bareiss determinant of the multiplication
matrix in `Z[ζ_d]`):

```
   n  m  w | domain    p  | v_p(N_top)  |Ubar|_ff
  32  4  2 | mult      97 |     1           2
  32  4  2 | circle    31 |     2           4      <- 2x, at ONE controlled cell
```
The circle at `p=31` gives `v_p(N)=2` and 4 finite-field forced zeros vs the multiplicative `1` and
`2`. **Honest scope (F5):** this cell runs mult at `p=17/97` and circle at `p=31` — *different primes
and disjoint `δ`-populations*, and three of four circle cells return "0 (none)" (already rigid at
`p=31`), so the char-0 **norm** doubling is exhibited at exactly **one** controlled cell, `(32,4,2)`.
The effect is real, but **the load-bearing evidence is A0 (frame-free closure ratio 2.00) + the §2
ideal-norm derivation** (both prime-independent); A is illustrative corroboration, not a controlled
measurement. (That the circle at its smallest available prime `p=31` is *already* more rigid than
multiplicative is itself consistent with the 62-bit reading.)

**B — rigidity onset [CONSISTENCY IDENTITY, not a measurement, F4].** A block-free `δ` can collide at
`p` only if `p^{|Ū|} ≤ |R'|`, so `p_die = |R'|^{1/|Ū|}`. For real block-free `δ` (median over 800):

```
   n  m  w |  med log2|R'| | log2 p_die: mult (/w)   circle (/2w)   ratio
  16  4  2 |     18.6      |        9.29                4.65        2.00
  32  4  2 |     35.3      |       17.66                8.83        2.00
```
**The ratio 2.00 is an algebraic identity `(med/w)/(med/2w) = 2`, NOT a measurement (F4)** — it holds
for any data, given the *assumed* `|Ū|_circle = 2w` (from A0) and the shared archimedean `med log₂|R'|`.
The one genuinely empirical input is that `med log₂|R'|` is **the same** for both accountings — i.e.
the archimedean ceiling is frame-free, which is the substantive point. Read B as: *given A0's
`|Ū| = 2w` and the frame-free `|R'|`, the death exponent halves by construction* — a consistency
check on the height inequality, with A0 + the derivation carrying the doubling.

**C — matched-code `Λ₀` is EQUAL; the "squaring" is a matched-`W` artifact.** `Λ₀ = C(n/d₀, m/d₀)`
is field-free combinatorics on the shared domain `μ_n`:
- matched CODE (same `n,m,w`): circle `Λ₀` = mult `Λ₀` (e.g. `(32,8,2)`: both 28). **No penalty.**
- matched `F_p`-codimension `W` (circle `w=W/2`): ratios **11.7×, 183.9×, 46704×** — *exactly*
  reproducing `circle_domain_frobenius.md` §4's table. The squaring is real but belongs to the
  matched-`W` question, not the covered strip (which fixes the code `(ρ,δ,n) ⟹ w`).

**Strip table.** Under the 62-bit reading, `γ*_circle < γ_J` at **every** deployed `n` and rate;
Goldilocks (64-bit) cross-check `γ* = 0.1641` reproduces `fri_deployment_benchmark.md` exactly; circle
(62-bit) gives `0.1694` at `n=2²⁰, ρ=1/2`.

---

## 5. Reconciliation: this COMPLETES the two prior circle notes, it does not contradict them

| prior finding | object | this note |
|---|---|---|
| `circle_domain_frobenius.md`: nontrivial Frobenius "buys nothing"; useful rank stays 1 | **rank** of the constraint system | correct — the `Λ₀` *classification* is unchanged (§4C). Says nothing about height. |
| same: null `∝ 1/p²`, obs/null ≈ 1.00–1.07 [MEASURED] | **gas density** | this IS the 62-bit density (a `p²`-sized residue field). Their measurement *is* corroborating evidence for the 62-bit reading; they read it as "no *extra* suppression," not "no advantage." |
| same §4: `γ' = γ/2`, `Λ₀` squared, "circle worse" | **matched-`W` condensate** | reproduced exactly (§4C); a matched-`W` artifact, not the covered-strip (matched-code) question. |
| `circle_ecfft_domains.md` §1.3: "`log p → 2 log p`, more rigid per step" [THM corpus] | **the 62-bit budget itself** | **already states the budget** (F1) — this note does not discover it. What §1.3 did *not* do: carry it to `γ*`, tabulate the Stwo budget-strip, or analyze the deployed x-line transfer. §1.3 concluded "neutral relative to `F_{p²}`"; this note supplies the deployment consequence (transport-conditional, §7). |
| `incomplete_splitting_delineation.md`: §3 `1/(fγ)` threshold, `f=2` "degenerate" [THM] | **the height halving** | §3 IS the `1/(fγ)` height halving = 62-bit `γ*` (F1). The "degenerate" is the *closure/list-decoding* gain (rank); the *height* gain is full. Both true (§3 here). |

Net: **no corpus claim is overturned, and the 62-bit budget is not new** (F1). What this note adds is
narrow: carrying the budget to `γ*_circle`, the Stwo budget-strip table (transport-conditional), the
`F_p`-transfer analysis, and the height-vs-rank reconciliation.

---

## 6. Honest gaps and the circle-specific obstruction

### 6.1 Inherited gaps (identical to the multiplicative covered strip)
- **List→proximity-gap transfer for the FRI fold line is resolved NEGATIVE for FRI-native shortcuts,
  not merely open (F6).** The high-degree fold generator puts the transfer in the self-averaging sector;
  `descent_e2_dial_attempt.md` (2026-07-23) closed the `e₂`-dial escape **negatively** — it is "not
  turnable" (low-degree/low-weight duality), so the fold sector is *irreducibly* gated on arithmetic
  self-averaging "with no FRI-native shortcut." The circle inherits this exactly: its soundness-bit
  conversion is not "pending an open lemma" but **known to require self-averaging with no FRI-specific
  discharge**. The circle gives a proved **list-size** budget-strip; Johnson stays the honest proved
  soundness radius. Not deployable today; a research radius. [resolved-NEGATIVE for the FRI route,
  inherited]
- `Λ_max = Λ₀` literal only when `d₀ | m` (else char-0 max). The fibre↔codeword-list dictionary is
  [RECALLED corpus], not re-audited.

### 6.2 The circle-specific obstruction (neutral structural lemma)
> **On the conjugation-symmetric stratum `A = A^{−1}`, the 62-bit reading weakens to 31.** There the
> syndrome is real (`S_j ∈ F_p`), so a collision is `w` `F_p`-conditions, gas density `∝ 5^{n/2}/p^w`
> — `p^w`-fold denser than the generic `F_{p²}` stratum. The block-free *height* rigidity still holds
> (`v_p(N) ≥ 2⌈w/2⌉` is frame-free), but this is the natural worst-case locus and the one place the
> gas is not 62-bit-suppressed. It is `≈ √(#sets)` (sub-dominant) and, at deployed `n ≥ 2¹⁶, p ≥ 2³¹`,
> the exceptional-accident density is `< 2^{−10}` (R7, negligible) — but circle-code designers should
> hunt worst cases here. [THM corpus `circle_domain_frobenius.md` §3.2; DERIV for the 31-bit reading]

### 6.3 The gain is a constant factor, not asymptotic
The `f=2` twist buys exactly one octave (`31 → 62`). It does **not** survive to the residue endpoint
`γ = 1/log n` (constant `f` dies at F1, delineation §4). This is a Goldilocks-*budget* *constant-factor*
result — enough to price M31's previously-`N/A` cell nonempty, not a capacity theorem. [DERIV]

### 6.4 Transport audit not performed (the load-bearing gap, F3 — see also VERDICT and §2.3)
The HLP circle code is the `F_p`-rational x-line / symmetric-Laurent code on `x²+y²=1`. It is **not**
the same-`k` subcode of `RS[F_{p²}, μ_n, k]` — a symmetric degree-`<k` Laurent poly lives in a
*two-sided* RS of one-sided dimension `≈ 2k` (§2.3). So the "list `⊆ F_{p²}` list ⟹ safe upper bound"
intuition holds only through the **x-line↔RS degree/rate dictionary** (`stark_playbook.md` §8;
`circle_ecfft_domains.md` open gap v), which fixes the rate `ρ` and hence the strip endpoints and is
**not audited here**. The 62-bit budget on the abstract `RS[F_{p²}, μ_n, k]` is solid; its attachment
to the deployed code — and the specific `(0.169, 0.207)` numbers — is `[DERIV]`-conditional on this
transport. This is promoted into the VERDICT, not left as a footnote. [OPEN, load-bearing]

---

## 7. Deployment consequence for Stwo (the valuable output)

Stwo: Circle STARK over M31 (`log₂ p = 31`), FRI domain `n | p+1 = 2³¹`, default 96-bit conjectured
soundness, `ρ = 1/2` typical [VERIFIED src, `fri_deployment_benchmark.md` §2]. Under the 62-bit
reading (`γ*_circle = (1+log₂n)/124`), all [MEASURED = computed]:

```
  rho    n     gamma_J   gamma*_31   gamma*_62 |  strip      delta*_circle   past-Johnson gain
  0.500  2^16  0.2071    0.2742      0.1371    | (0.137,0.207)  0.363          +0.070 radius
  0.500  2^20  0.2071    0.3387      0.1694    | (0.169,0.207)  0.331          +0.038 radius
  0.500  2^24  0.2071    0.4032      0.2016    | (0.202,0.207)  0.298          +0.006 radius (thin)
  0.250  2^20  0.2500    0.3387      0.1694    | (0.169,0.250)  0.581          +0.081 radius
```

- **The benchmark left M31-circle `N/A` (unpriced), NOT "31-bit empty" (F2).** Its considered position
  is `N/A(circle) f=2 twisted` / "does not literally apply" / "transfer not written" — it never analyzed
  a 31-bit reading. The naive multiplicative substitution `log₂ p = 31` *would* give `γ*=0.339` (empty)
  at every deployed `n`, but that is a strawman no corpus note endorsed (the domain lives in `F_{p²}`).
  **The correct 62-bit budget gives a NONEMPTY budget-strip** everywhere, `γ* ≈ 0.14–0.20 < γ_J = 0.207`.
  This note *prices the previously-`N/A` cell*; it does not overturn a verdict.
- At `ρ=1/2, n=2²⁰`: the budget-strip recovers **15.8% of the conjectured→proven factor-2** as list
  bits (`−log₂(ρ+γ*)`: Johnson 0.500 → circle 0.579 bits/query vs capacity 1.000) — the same recovery
  Goldilocks gets (62 vs 64 bits; benchmark's "≈18% at ρ=1/2").
- **Stwo is the Goldilocks-*budget* of the `p+1` side, deployed-transfer-conditional (F3).** M31's
  multiplicative group cannot host any strip (`v₂(p−1)=1`); the circle supplies a full `2³¹` crystal and,
  with it, the Goldilocks `γ*`-window as a **budget on `RS[F_{p²}, μ_n, k]`**. The specific
  `(0.169, 0.207)` numbers attach to the deployed x-line code only through the unaudited x-line↔RS
  degree/rate dictionary (§2.3), and even the rate `ρ` is not pinned. And the soundness-bit conversion is
  gated on self-averaging with the FRI-native route **closed** (F6), not merely open — Johnson remains
  the proved soundness radius. So: a proved **list-size budget-strip on the abstract code**, a
  **transport-conditional** deployed strip, a **self-averaging-gated** soundness radius. Not deployable
  today.

**Suggested update to `fri_deployment_benchmark.md` §7/§8 (for the orchestrator; not edited here):** its
open task "circle f=2 covered-strip transfer … unwritten" is now written — the budget is the corpus
`2 log₂ p` = 62 bits carried to `γ*`, giving a NONEMPTY budget-strip `(0.169,0.207)` at `n=2²⁰,ρ=1/2`
on `RS[F_{p²}, μ_n, k]`; the deployed-code attachment is transport-conditional and the soundness
conversion self-averaging-gated (FRI route closed). The `N/A(circle)` cell becomes `budget-strip
(0.169,0.207) [abstract-code list-size; deployed-transfer + soundness conditional]` — a written-but-
flagged entry, not an overturned verdict.

---

## 8. Pun guard (methodology §5) — mechanisms, not vocabulary

- **"fold"** — the circle fold is a *literal* field norm `N_{F_{p²}(X)/F_{p²}(X²)}` and a literal
  2-to-1 decimation with `μ_2`-coset fibres (= G4). Verified, not a shared word. ✓
- **"domain"** — the circle domain `μ_n ⊆ C(F_p)` is a *literal* cyclic 2-power group `μ_{2^v}`,
  isomorphic (not analogous) to the multiplicative crystal, realized in `F_{p²}`. ✓
- **"crystal"** — the transfer of G1–G4 is [THM corpus] (`circle_ecfft_domains.md`), each mechanism
  checked; "twisted crystal" = incomplete splitting at `f=2`, a named arithmetic object. ✓
- **The new check for this task:** "degenerate `f=2` helps the covered strip" — is that a slip against
  "degenerate `f=2` buys nothing"? **No.** The conjugate forced zero is free *as a constraint* (rank,
  what the notes checked) and independent *as a height factor* (norm valuation, what the strip needs).
  Two genuinely different roles of one forced zero, both measured (§4 A/B). Not a pun. ✓

---

## 9. Fence — what is NOT claimed

0. **The 62-bit budget is NOT a discovery of this note (F1).** It is `circle_ecfft_domains.md` §1.3
   [THM corpus] (`2 log p`/step) + `incomplete_splitting_delineation.md` §3 (`1/(fγ)`); this note
   assembles and carries it. New content = the Stwo strip numbers, the deployed-code transport analysis,
   and the height-vs-rank reconciliation.
1. **No deployed system is called insecure.** Stwo is conjecturally sound at 96 bits; this prices the
   conjecture, adds a *list-size* budget past Johnson, and does not attack it.
2. **The strip is a LIST-size result, and its soundness conversion is self-averaging-gated with the
   FRI-native route CLOSED (F6), not open.** `descent_e2_dial_attempt.md` resolved the `e₂`-dial escape
   negative; the fold sector is irreducibly self-averaging. Johnson remains the honest proved *soundness*
   radius today — identical to the Goldilocks case.
3. **The 62-bit budget is for `γ*` (base-field rigidity)**, not the challenge extension (Stwo's QM31
   secure field governs the separate `n/|F|` union term, unaffected).
4. **The 62-bit reading fails on the `A=A^{−1}` stratum** (§6.2) — flagged as the circle-only
   worst-case locus.
5. **Constant-factor, not asymptotic** (§6.3); Goldilocks-*budget*, not a capacity theorem.
6. **The deployed-code strip is transport-conditional (F3), not a subcode bound at the same `k`.** The
   deployed `F_p`-rational x-line code sits in a two-sided RS of one-sided dim `≈ 2k`; the x-line↔RS
   degree/rate dictionary (`stark_playbook.md` §8) is NOT audited here, so the `(0.169, 0.207)` numbers
   and the rate `ρ` are `[DERIV]`-conditional. The 62-bit budget on the *abstract* `RS[F_{p²}, μ_n, k]`
   is solid; the deployed attachment is not.

---

## 10. Ledger

| claim | status |
|---|---|
| circle fold = G4 norm-map decimation; circle `= μ_n` over `F_{p²}` (Frame A, perfect `f=1`) | **[THM corpus]** `circle_ecfft_domains.md`, `general_crystal_theorems_G1-G4.md` |
| syndrome `S_j = Σ z^j ∈ F_{p²}`, self-conjugate for rational `δ`; `μ_{d₀}`-condensate verbatim | **[THM corpus]** + [DERIV] |
| forced-zero closure `|Ū| = 2w` (circle) vs `w` (mult); `v_p(N)` doubles | **[THM corpus delineation]** + **[MEASURED, ratio 2.00 exact]** A0/A |
| free-conjugate = free as constraint (rank) but independent factor of `N` (height) | **[DERIV]** — the crux (judge-confirmed); the covered strip is height, not rank |
| `γ*_circle = (1+log₂n)/(2 log₂ p²)` = 62-bit budget on `RS[F_{p²}, μ_n, k]`; Frame A = Frame B | **[THM corpus, assembled]** = `circle_ecfft` §1.3 + delineation §3 (F1 — NOT new here) |
| rigidity onset "ratio 2.00" | **[CONSISTENCY IDENTITY, not a measurement]** B (F4); `(med/w)/(med/2w)=2` by construction |
| char-0 norm `v_p(N)` doubling at cell `(32,4,2)` | **[MEASURED, illustrative]** A (F5; confounds prime/domain, one cell); load-bearing evidence is A0 + §2 |
| forced-zero closure `|Ū| = 2w` (circle) vs `w` (mult), frame-free | **[THM corpus delineation]** + **[MEASURED, ratio 2.00 exact]** A0 |
| matched-code `Λ₀` = mult `Λ₀`; matched-`W` squaring (11.7×,184×,46704×) reproduced | **[MEASURED]** C, reproduces `circle_domain_frobenius.md` §4 |
| benchmark left M31-circle `N/A` (unpriced); this prices a NONEMPTY budget-strip `(0.169,0.207)` @ `n=2²⁰,ρ=½` on the abstract code | **[MEASURED = computed]** strip table (F2 — prices, not overturns) |
| deployed x-line code transfer to `RS[F_{p²}, μ_n, k]` (2-sided `≈2k`, rate `ρ`) | **[DERIV, transport-conditional]** (F3 — NOT a same-`k` subcode; x-line↔RS dictionary unaudited) |
| soundness conversion: self-averaging-gated, FRI-native route CLOSED | **[resolved-NEGATIVE for FRI, inherited]** (F6) `descent_e2_dial_attempt.md` |
| `A=A^{−1}` stratum: 31-bit budget, `p^w`-denser gas, `≈√(#sets)` sub-dominant | **[THM corpus]** + [DERIV] — the circle-only obstruction |
| gain is constant-factor (one octave), degenerate at residue endpoint `γ=1/log n` | **[DERIV]** |

*Artifact: `experiments/circle_strip_check.py` — closure doubling (A0), char-0 norm `v_p` doubling
(A, Bareiss `Res(Φ_d, f_D)`), deterministic rigidity-onset ratio 2.00 (B), matched-code vs matched-`W`
`Λ₀` (C), Stwo strip table. Pure stdlib, `< 3.5` min. No existing files edited; no commit
(orchestrator commits).*
