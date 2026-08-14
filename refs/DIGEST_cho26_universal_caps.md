# DIGEST — P. Chojecki, *Universal Field-Size Caps and a Two-Sided Sandwich for Mutual
# Correlated Agreement on Smooth Reed–Solomon Domains*, ulam.ai, July 2, 2026 ("v12")

Local: `refs/cho26_universal_caps_v12.txt` (raw text extraction, 7558 lines, ≈107 printed pages;
no PDF supplied). This is the manuscript Jo cites as **[Cho26]** (`DIGEST_jo_eprint_2026-1432.md`
§6, flagged there as highest priority: "two-sided sandwich" + "smooth RS domains" is the prize's
own shape). Read section-by-section: full text of the abstract, introduction, preliminaries,
Sections 3–7 (locator fibers, main theorem, deployed corollaries, subfield confinement, map-smooth
and circle domains), the safe-side core of Section 9 (deep regime, Johnson list bound, two-sided
sandwich) and all of Sections 10 and 12 (safe-side pincer, narrowed sandwich, discussion, open
problems, references); Sections 9.1/9.3–9.5/9.6–9.8 and 11.2–11.5 were covered at the level of
their stated results (via the paper's own Tables 4/6/7 and cross-referencing remarks) rather than
full line-by-line proof reads — flagged explicitly below wherever that matters.

**Naming warning, read this first.** The paper's own bibliography cites two *companion*
manuscripts by the same author, **[Cho26a]** *"Capacity-edge obstructions to Reed–Solomon mutual
correlated agreement over smooth multiplicative domains"* and **[Cho26b]** *"Slack, quotient
cores, and the entropy gap for smooth-domain Reed–Solomon codes…"* — these are **not** the
document in hand and are **not yet in `refs/`**. Jo's own [Cho26] tag refers to *this* paper (the
"Universal Field-Size Caps" one); Cho26a/Cho26b are distinct, earlier, and heavily used as black
boxes throughout (the original quotient-locator mechanism, the subfield-confinement theorem, the
"final MCA asymptotic" conjecture). Going forward in our own notes, write **Cho26-Sandwich** for
this paper and **Cho26a/Cho26b** for the unread companions, to avoid conflating three documents.

---

## 1. What it proves — the mechanism in one paragraph

Two ingredients, composed. **(a) Quotient-locator fiber pigeonhole** (Lemma 3.1, sharpening
Cho26a's construction): for `D ⊆ B×` a multiplicative coset of order `n`, `N | n`, `a := n/N`,
the `a`-th power map has fibers of size `a`; the locator `Π_{b∈A}(X^a − b)` over an `ℓ`-subset
`A` of the quotient `Q := D^a` is **lacunary** in `X^a` — its top two coefficients occupy degrees
`k+a` and `k+2a` (slack two moves this onto `C⁺ = RS[F,D,k+1]`), and everything below is a genuine
low-degree remainder. Pigeonholing the `C(N,ℓ)` subsets over their (`B`-valued!) top coefficient
`z_A := −e₁(A)` produces one **`B`-valued** received word `u_z` carrying `≥ C(N,ℓ)/|B|` codewords
within radius `1 − ρ − O(1/N)`. **(b) A direct proof of the deep-point list-to-CA conversion**
(Theorem 2.6, the paper's own replacement for the imported Crites–Stewart theorem): a simple-pole
line `f_α(x) = U(x)/(x−α)`, `g_α(x) = −1/(x−α)` for `α ∉ D` converts *any* large list at `U` into
many CA-bad slopes on that *one* line, via a Cauchy–Schwarz collision-count pigeonhole on the
values `P_i(α)`. Composing (a) with (b), plus support-wise MCA monotonicity (Lemma 2.5), turns
the fiber list into an MCA lower bound near capacity.

**Theorem 4.1 / Corollary 5.1 (universal unsafe cap, the headline).** For *every* finite field `F`
with `|F| < 2²⁵⁶`, every smooth multiplicative `D` of order `n`, `C = RS[F,D,k]`, `k = ρn ≤ 2⁴⁰`,
`ρ ∈ {1/2,1/4,1/8,1/16}` (assuming `2¹⁰ | n` for the first three rates, `2¹¹ | n` at rate `1/16`
— automatic at `n = 2^{20}`):

> `ε_mca(C,δ) > 2⁻⁸⁶ ≫ 2⁻¹²⁸` for every `δ ∈ [1−ρ−2⁻⁹, 1−ρ)` (rates `1/2,1/4,1/8`), and for every
> `δ ∈ [1−ρ−2⁻¹⁰, 1−ρ)` (rate `1/16`); same lower bound for `ε_ca` on the integer-admissible
> subinterval ending at `1−ρ−1/n`. If `|F| ≥ 2n` the bound improves to `2⁻⁴²`. Hence
> `δ*_C(2⁻¹²⁸) ≤ 1−ρ−2⁻⁹` (three rates), `≤ 1−ρ−2⁻¹⁰` (rate `1/16`).

**This is unconditional, elementary (no value-set counting, no exponential-sum estimate, no
equidistribution input), and applies directly to our prize's exact regime**: prime field, no
extension needed (`B = F` is always legal in the fiber lemma). It is a genuinely usable external
result — see §5.

## 2. Why this beats the companion papers (self-reported trade-off)

Cho26a/Cho26b reach **error one** (`1−o(1)`, not just `≫2⁻¹²⁸`) at the tighter gap `1/64`, but
only for **prime** fields up to `≈2¹⁵⁰–2¹⁶²`, via value-set coverage — a Siegel–Walfisz-type
argument that is *ineffective* (proves failing primes exist, cannot exhibit one) — and only
*conditionally* (`|F| ≥ 2n`) for the all-fields-below-`2²⁵⁶` case, at error `2⁻⁴²`, gap `2⁻¹¹`.
This paper trades error strength (`2⁻⁸⁶` vs `1−o(1)`) for **full universality**: every field below
`2²⁵⁶` at once, no field-size/domain-size relation required, extension fields handled directly,
fully effective. Remark 5.3's two-tier table: `δ*(2⁻¹²⁸) ≤ 1−ρ−1/64` for prime `F ≲ 2¹⁵⁰`
(Cho26b), `≤ 1−ρ−2⁻⁹` (three rates) / `1−ρ−2⁻¹⁰` (rate `1/16`) for *every* `F < 2²⁵⁶` (this
paper) — superseding Cho26b's own conditional universal cap (`1−ρ−2⁻¹¹` under `|F|≥2n`).

## 3. Beyond multiplicative cosets (Section 7) — the map-smooth generalization

Lemma 7.2/Theorem 7.4 remove the divisibility hypothesis `a | k` (works for *any* polynomial
folding map `φ` with complete uniform fibers inside `D`, Definition 7.1) at the cost of a slightly
wider window. Instantiated on three families:

- **Mixed-radix multiplicative rows** without integral `ρN` (Corollary 7.6): gap `2⁻¹¹`/`2⁻¹²`,
  no divisibility condition between `N` and `k` at all.
- **Circle-STARK domains** (Mersenne-31/QM31): twin cosets on the norm-one torus carry **exact
  Chebyshev fibers** at every dyadic scale (Lemma 7.7/7.8, elementary semiconjugacy
  `T_a(χ(u)) = χ(u^a)`), and — via torus uniformization (Lemma 7.11) — any bivariate circle code
  over a field containing `i` is diagonally equivalent to an RS code of **odd** dimension `2w+1`
  on a torus twin coset. This is exactly where the divisibility-free Lemma 7.2 is *necessary*: the
  folding scale `a` is always even, the circle dimension always odd, so `a ∤ k` always for circle
  codes. Result: Corollary 7.12 (universal circle cap) and Corollary 7.13 (deployed
  Mersenne-31/QM31: `ε_mca > 2⁻²³` at gap `2⁻⁷` for the circle code itself, matching order to the
  KoalaBear row).
- **The genus-one (ECFFT) lacunarity obstruction** (Remark 7.16): 2-isogeny `x`-coordinate maps
  have rational degree type `(a,e) = (2,1)` with `a−e = 1` at *every* scale (vs. `e=0` for
  polynomial maps), collapsing the slack-two window to gap `2/n` — microscopic, not macroscopic.
  Resolved partially by the rational-scale extension of Proposition 11.1 (§11.1), which restores a
  macroscopic gap for any rational degree type and answers Open Problem 12.4(a) as posed (line
  6775) — I did not read the ECFFT numerics in full detail.

## 4. Deployed-parameter corollaries — what fails, concretely

- **Corollary 5.4 (KoalaBear-sextic, exactly [ABF26 §6.3]'s deployed row):** `B = F_p`,
  `p = 2³¹−2²⁴+1`, `F = F_{p⁶} ≈ 2^{185.93}`, `n = 2²¹`, `k = 2²⁰`, `ρ = 1/2`. `ε_mca > 2⁻²²` for
  every `δ ∈ [1/2−2⁻⁷, 1/2)`; same `ε_ca` bound on the integer-admissible subinterval. This is the
  *extension-field* case: `B ⊊ F` is a proper subfield, and the sharper form of Lemma 3.1
  (pigeonhole over `B`, not `F`) is what makes the construction go through over an extension at
  all.
- **Corollary 5.5:** extends to *every* interleaved row of [ABF26, Tables 2–3] (`s = 2^j`,
  `0 ≤ j ≤ 12`) via an interleaving-transfer lemma (Lemma 3.84) — every deployed row fails
  `2⁻¹²⁸` at gap `2⁻⁷`.
- **Corollary 7.13:** the deployed Mersenne-31/QM31 circle rows (line-round and bivariate circle
  code), same gap `2⁻⁷` order.
- **Corollary 6.2 (subfield confinement, striking).** *All* explicit witnesses currently known
  (from Cho26a/Cho26b and from this paper's own Lemma 3.1 fibers) are `B`-rational, hence have
  bad-slope density at most `|B|/q = p⁻⁵ < 2⁻¹⁵⁴` over the deployed sextic — negligible next to
  the certified `2⁻²²` failure. So the certified deployed MCA failure is **fiber-borne and
  currently non-constructive**: we *know* a bad pair exists (by counting) but cannot *write one
  down*. Open Problem 12.1 asks for exactly this; Theorem 11.8 partially answers it (explicit
  simple-pole certifying pairs, normal form `E = X − α` with `α` outside the base field) but only
  at the first staircase step and gap `2⁻⁸`, not the full deployed gap `2⁻⁷`.

## 5. The safe side (Sections 9–10) — the two-sided sandwich

- **Theorem 9.6 (deep-regime MCA, unconditional, elementary).** For *any* `F`-linear code of
  minimum weight `w`: if `3⌊δn⌋ ≤ w−1` then `ε_mca(C,δ) ≤ (⌊δn⌋+1)/q`. Proof is a three-line
  tangent/generic dichotomy via interpolation and double counting — no algebraic geometry, no
  Weil bound, nothing beyond linear algebra. For RS codes: `3⌊δn⌋ ≤ n−k`, i.e. **safe below one
  third of the distance**, for every row at once.
- **Theorem 9.14 (elementary Johnson list bound, uniform in interleaving arity `m`).**
  `Λ(C^{≡m}, 1−a/n, U) ≤ n(a−k+1)/(a²−(k−1)n)` whenever `a² > (k−1)n` — bounds the *list* side up
  to the Johnson radius, simultaneously for every interleaving arity, via a clean convexity
  argument (no dependence on `m` at all).
- **Theorem 9.26 (base two-sided sandwich).** Combining Theorem 9.6 with any universal cap at gap
  `G` gives `r*/n ≤ δ*_C(2⁻¹²⁸) ≤ 1−ρ−G` with `r* = min(⌊(n−k)/3⌋, ⌊2⁻¹²⁸q⌋−1)` — "determined up
  to a factor of three" for deployed-size `q`. The paper's own first two-sided determination of a
  grand-challenge MCA threshold.
- **Theorem 10.1 (mutual = correlated agreement up to *half* the distance — the pincer).**
  `ε_mca(C,δ) ≤ max(ε_ca(C,δ), ⌊δn⌋/q)` whenever `2⌊δn⌋ ≤ w−1` (`= n−k` for RS). This is the
  paper's real safe-side lever: it decouples the support-mismatch phenomenon (carried entirely by
  at most `⌊δn⌋` explicit *tangent* slopes) from the correlated-agreement question proper, so that
  proving MCA-safety up to half the distance reduces to proving the strictly easier, well-studied
  CA-safety question, at the cost of a negligible tangent term.
- **Theorem 10.4** (self-contained CA bound at half the Johnson radius) improves the
  unconditional frontier further for rows with `ρ < 1/4`.
- **Corollary 10.7 (the one external import in the whole safe side).** Imports the unique-decoding
  proximity gap of Ben-Sasson–Carmon–Ishai–Kopparty–Saraf [BCIKS20, Thm 4.1] (already in
  `refs/DIGEST_bci20_2020-654.md`): `ε_ca(C,δ) ≤ n/q` for `δ ≤ (1−ρ)/2`. Combined with Theorem
  10.1, this moves the certified safe frontier from **one third to one half** of the distance. For
  KoalaBear-sextic: `ε_mca ≤ n/q < 2⁻¹⁶⁴` for every `δ ≤ 1/4`.
- **Proposition 10.8 / Remark 10.11 (graded prefix floors — widening the unsafe band further, and
  its own wall).** Optimizing the quotient-fiber pigeonhole over *every* divisor scale (not only
  the top one) widens the deployed unsafe band from gap `2⁻⁷` to an exactly-verified gap
  `≈ 2⁻⁴·⁹⁶ ≈ 0.0321`. The method has a **closed-form intrinsic ceiling** `g*(ρ,β)`
  (`β = log₂|B|`, defined by `H₂(ρ+g) ≥ βg`), and **the deployed KoalaBear row already saturates
  it to three digits** (`0.03214` measured vs `0.03216` ceiling) — a rare "this exact technique
  has hit its own wall" statement, stated as such by the author.
- **Theorem 10.12 / Table 5 (the narrowed sandwich, = the paper's Theorem 1.2).** For KoalaBear-
  sextic MCA at `2⁻¹²⁸`: self-contained `δ* ∈ [349525/2²¹, 15331/32768] ≈ [0.16666, 0.46787]`;
  with the BCIKS20 import, `δ* ∈ [1/4, 15331/32768]`, an **open band of width < 0.218**. Same
  shape for the circle row at `2⁻¹⁰⁰`. Note the self-contained safe edge (`≈0.167`, from Theorem
  9.6 alone) is *worse* than the already-known Johnson-bound positive results (`0.293` at `ρ=1/2`,
  cited from [ABF26, Table 1] but not re-derived here) — the paper's real contribution is the
  unsafe edge pressing down from capacity, not a new safe-side record.

## 6. Open Problem 9.11 — the aperiodic band conjecture (the central open question)

After the pincer, MCA-safety up to half the distance reduces (Corollary 10.3) purely to a
correlated-agreement question about **aperiodically-witnessed** agreement sets — those that are
*not* unions of quotient-group fibers of any `x ↦ x^a`. Structural exhaustion (Corollary 9.5) is
proved exact: every bad parameter is either quotient-periodic (counted exactly, `q`-free upper
numerator, Section 9.1) or aperiodic. The conjecture:

> **Open Problem 9.11.** For a multiplicative or Chebyshev row, is there a polynomial `P`,
> independent of `q`, such that in the band `k+2n/N < a < n−(k+2n)/3`, the number of MCA-bad
> finite slopes of any received line, all of whose witness supports are aperiodic, is at most
> `P(n)`?

This is stated as "the central residue," "the analytic kernel separating the two-sided interval
of Theorem 9.26 from a one-step threshold determination." **This is worth flagging directly against
our own program's comb/gas dichotomy.** Their split — quotient-periodic bucket (fiber-based,
group-coset-aligned witnesses, counted exactly by a divisor-lattice ledger) vs. aperiodic bucket
(the residual kernel, Open Problem 9.11) — has the same *shape* as our own two-population law:
**comb** (structured, `char0`-counted, coset-aligned) vs. **gas** (unstructured sporadic
accidents). Both programs independently isolated the same dichotomy and both name the
unstructured side as the surviving hard kernel. Whether their aperiodic bucket and our gas/sporadic
accident set are *literally* the same object (not merely analogous) is an open technical question
worth a direct check — see §8.

## 7. Open Problems 12.1–12.4, verbatim-ish

> **12.1** (explicit deployed witnesses at the full gap). Exhibit explicit `(f,g)` with
> MCA-bad-slope density `> 2⁻²²` at the certified gap `2⁻⁷` for KoalaBear-sextic (currently only
> known at gap `2⁻⁸`, one staircase step in); by Corollary 6.2 such pairs are provably not
> `B`-rational.
>
> **12.2** (error one in the band — "the per-fiber collision problem proper"). Does
> `ε_mca(C, 1−ρ−1/64) = 1−o(1)` hold for all primes `2¹⁵⁰ ≤ p ≤ 2²⁵⁶`? Raised to
> `(1−2⁻⁵⁴)/k` at gap `2⁻⁷` (Corollary 11.11) but genuinely open beyond that; Remark 11.12 says
> it "lies strictly beyond both mechanisms of this paper."
>
> **12.3** (improve Theorem 2.6's threshold). Any strengthening of `ε_ca ≤ η/k` toward
> `ε_ca ≤ η·polylog(q)/k` directly tightens the certified error toward `1/poly log`.
>
> **12.4** (aperiodic band on genus-one and `i`-free circle domains). Extend Open Problem 9.11 to
> ECFFT/isogeny-tower rows and to circle models over fields not containing `i`. Part (a) is
> answered by the rational-scale extension; part (b)'s macroscopic unsafe side is handled by
> Corollary 11.5, but the safe-side band problem is unchanged.

## 8. What it does NOT contain, and interfaces to our program

- **No `char0(M)`, no comb/gas terminology, no accident-prime spectrum, no averaging over the
  prime `p` family**, no coset-agreement/CAT machinery, no fold tower. It proves a bound
  **universal in the field choice** (works identically at every field at once) rather than our
  program's "almost-all-fields" (T2/T4) style. This is a genuinely different proof architecture:
  quotient-fiber pigeonhole + a self-contained deep-point conversion, vs. our char0/two-population
  counting + norm-mass Markov argument.
- **Corollary 5.1's universal cap is directly usable in our program, unconditionally, today.**
  At `n = 2^{20}` (satisfying `2¹⁰|n` and `2¹¹|n` automatically), it proves `δ*(2⁻¹²⁸) ≤ 1−ρ−2⁻⁹`
  at rates `1/2,1/4,1/8` and `≤ 1−ρ−2⁻¹⁰` at rate `1/16`, for *every* prime field `|F| < 2²⁵⁶` —
  no averaging, no genericity assumption needed. This is an **external, independent, unconditional
  upper bound on the prize's own `δ*`**, extremely close to capacity. It should be checked for
  consistency against our own `δ_comb = 1−ρ−1/log₂p` (recall `1/log₂p ≥ 1/256 = 2⁻⁸ > 2⁻⁹`
  throughout our regime, so `δ_comb ≤ 1−ρ−2⁻⁸ < 1−ρ−2⁻⁹` — δ_comb sits strictly *inside* Cho26's
  cap, no contradiction, but the two bounds are of comparable order and worth cross-plotting).
- **Theorem 10.1 (CA-implies-MCA up to half distance) is a directly reusable tool.** If our
  program, or any cited paper (KKH, BCHKS, Jo), ever establishes a strong CA bound at some
  `δ < (1−ρ+1/n)/2`, Theorem 10.1 converts it *for free* into an MCA bound at the same radius, up
  to a negligible `⌊δn⌋/q` tangent term — this could shortcut a lot of MCA-specific casework in
  future notes.
- **Open Problem 9.11's quotient-periodic/aperiodic split plausibly IS our comb/gas split** —
  worth a dedicated technical note comparing their divisor-lattice ledger (Theorem 9.2/9.4,
  Section 9.1) against our `char0(M)` closed form and CAT-route coset structure directly, rather
  than treating the resemblance as coincidental.
- **The companion manuscripts Cho26a and Cho26b are heavily load-bearing here** (the original
  Lemma 3.1 mechanism, the subfield-confinement theorem this paper only refines, and — most
  interesting for us — Cho26b's own conjectured MCA asymptotic ceiling
  `n^{1+o(1)} + 2^{(β/H₂)Q_{H₂}(η)}/q`, discussed but not derived in the "pressure on the packing
  conjecture" remark, line 7434) and are **not yet in `refs/`**. Fetching them is now tied with
  fetching Jo's own top pick.

## 9. References worth chasing

- **[Cho26a] and [Cho26b]** (Chojecki, both 2026, titles above) — the two companion manuscripts
  this paper builds on throughout. Not yet local. High priority, alongside [Cho26]'s own top pick
  noted in the Jo digest.
- **[BCHKS25]** ePrint 2025/2055 — already local, `refs/DIGEST_bch25_2025-2055.md`.
- **[BCIKS20]** — already local, `refs/DIGEST_bci20_2020-654.md`; this is the one external import
  used in the safe-side pincer (Corollary 10.7).
- **[CS25]** ePrint 2025/2046 — already local, `refs/DIGEST_cs25_2025-2046.md`; the Crites–Stewart
  conversion perspective this paper's Theorem 2.6 replaces with a direct proof.
- **[HLP24]** "Circle STARKs," ePrint 2024/278 — the source of the twin-coset/standard-position
  domain geometry used throughout Section 7.2; not yet checked whether it's local.
