# The unit-part measurable — the leading coefficient of the sporadic sector

Instrument note. Commissioned on the prize track from R191's BSD-shaped registration:
R184 banked `v_p(N_0)` — the level-0 norm's p-valuation — as the master quantity and
proved its forced part, but the arc **divided out the forced valuation and stopped exactly
there**. The leading-coefficient analogue, the unit part

>  **u(δ)  =  N_0(δ) / p^{v_p(N_0(δ))}   mod p**

had never been measured. This note reports it.

**Measurement, not adjudication.** No corpus/ROUTES/DEEP edits; nothing here is a claim.
Every number is tagged `EXACT` or `SAMPLED`, and — per the standing instruction on
inversion walls — every number in §5 is additionally tagged `[G] generated` or
`[O] observed`.

Files:
- `experiments/unit_part_distribution.py` — the instrument
- `experiments/unit_part_distribution_out.txt` — the full run (validation, measurement,
  matched nulls, verdict, forward tables, feasibility)
- `experiments/unit_part_distribution_manifest.json` — machine-readable manifest, every
  entry carrying `direction` and `epistemic` tags

---

## 0. The pre-registered dichotomy, stated before any result

Fixed in the instrument's docstring before a number was produced:

> Is the unit-part distribution across sporadic pairs **UNIFORM** in F_p^* (the
> self-averaging pattern's prediction, R186's value/locus column) or **STRUCTURED**
> (concentration on subgroups, quadratic residues, small generated subgroups)?
> **A structured result would be news. Either outcome is the result.**

Statistics S1–S8 (full multiset; χ² vs uniform in the discrete-log basis; a sweep of
dlog mod d over *every* divisor d of p−1; the generated subgroup; the order distribution;
an exact binomial QR test; the integer cofactor; correlations) were all fixed in advance,
as was the matched null.

---

## 1. The sampling unit — why the pair is the wrong one

Two multiplicities inflate any pair-level statistic. Both are removed.

**(1) The common-part confound** (the brief's own flag). A colliding pair is (A, B), but
the collision condition depends only on δ, so *every* choice of the common part A∩B gives
another pair with the same δ. At (16,6,2,97) a support-6 δ is shared by C(10,3) = 120
pairs. → dedupe to **distinct δ**.

**(2) The symmetry confound, which is a theorem, not a guess.** N_0 is invariant under

| map | why |
|---|---|
| translation δ(x) → δ(x−1) | N(ζ) = Φ_n(0) = 1 |
| unit twist δ(x) → δ(c⁻¹x), c ∈ (ℤ/n)^* | the Galois group permutes the conjugates |
| sign δ → −δ | N(−1) = (−1)^{n/2} = 1 |

so u is constant on orbits of a group of order up to n·φ(n)·2 = 512 at n = 16, and a
distinct-δ histogram counts **orbit sizes**, not independent observations. → dedupe to
**orbits**. Verified as well as argued (V5, and re-checked at every cell: u is constant on
every orbit at every cell).

**The orbit level is the only unconfounded sample and carries every headline number.** The
collapse is brutal and is the run's binding limit:

| cell | sporadic pairs | distinct δ | **orbits** |
|---|---|---|---|
| (16,4,2,97) | 216 | 72 | **5** |
| (16,6,2,97) | 4520 | 264 | **18** |
| (16,8,2,97) | 11504 | 288 | **20** |
| (16,4,2,193) | 16 | 16 | **1** |
| (16,4,2,17) | 5000 | 1832 | **115** |

---

## 2. Validation — run first, printed first, all checks pass

| # | check | result |
|---|---|---|
| V1 | R186's published valuation histograms, same convention | (16,4,2,97) → `{1: 216}`, 6 block N_0 = 0; (16,4,2,17) → `{1: 3784, 2: 1152, 3: 64}`, 14 block — **AGREE** |
| V2 | R184.1/pcut's histograms on the *other* protocol (disjoint differences) at n=16, p=17 | q=2 → 8992/33, `{1:5240, 2:3192, 3:544, 4:16}`; q=3 → 488/33, `{2:392, 3:96}`; q=4 → 40/1, `{2:40}`; q=5 → 0 — **AGREE, all four** |
| V3 | the two independent norm implementations (R184.1's `norm_cyclotomic`, R159's `norm_level`) | 270 distinct δ at (16,6,2,97), **0 disagreements** |
| V4 | the classifier gate | (16,6,2,97) → **168 block / 4520 sporadic** |
| V5 | the invariance theorem, the forced factor 2, and positivity | 264 δ: 0 invariance failures, 0 failures of N_0 = 2·N(B), 0 non-positive N_0 |

R184.1's published multiset is reproduced on its own protocol and R186's on the protocol
this instrument uses — the two differ (R184.1's figure is not at t = 4, as R186 already
flagged), and both are reproduced exactly rather than quoted.

---

## 3. The measurement

Full value multisets are published in the run at all three sampling levels for every cell.
At the orbit level:

- **(16,4,2,97)**, 5 orbits: u ∈ {2, 27, 32, 64} — 4 distinct values out of 96.
- **(16,6,2,97)**, 18 orbits: {2:5, 4:1, 27:1, 32:3, 34:2, 54:1, 59:1, 62:1, 64:2, 65:1}.
- **(16,8,2,97)**, 20 orbits: adds 84.
- **(16,4,2,193)**, 1 orbit: u = 64.
- **(16,4,2,17)**, 115 orbits: {1:2, 2:42, 4:24, 5:4, 6:2, 7:3, 8:13, 9:6, 10:2, 13:10,
  15:6, 16:1} — 12 distinct values out of 16.

| cell | orbits | distinct u | QR fraction | exact binomial p | χ² (dlog, p−1 classes) | p | Q a pure power of 2 |
|---|---|---|---|---|---|---|---|
| n=16 t=4 q=2 p=97 | 5 | 4 | 1.0000 | 0.0625 | 129.4 | 0.0109 | 5/5 |
| n=16 t=6 q=2 p=97 | 18 | 10 | 0.8333 | 0.00754 | 238.0 | 2.9e−14 | 14/18 |
| n=16 t=8 q=2 p=97 | 20 | 11 | 0.7500 | 0.0414 | 239.2 | 2.0e−14 | 14/20 |
| n=16 t=4 q=2 p=193 | 1 | 1 | 1.0000 | 1 | 191.0 | 0.486 | 1/1 |
| **n=16 t=4 q=2 p=17** | **115** | **12** | **0.9043** | **3.8e−20** | **263.3** | **2.3e−47** | **95/115** |
| *matched null* n=16 p=97 | 120 | 52 | 0.6000 | 0.0353 | 232.0 | 1.8e−13 | 16/120 |
| *matched null* n=16 p=17 | 460 | 16 | 0.6174 | 5.4e−07 | 140.8 | 1.6e−22 | 168/460 |

**The matched null is itself structured**, and that is the single most important thing to
read off this table before anything else. Small balanced ±1 vectors have biased unit parts
on their own (QR fraction 0.60–0.62, χ² p ≈ 1e−13). **So "not uniform" is by itself no
evidence at all about sporadicity**, and every verdict below is taken against the null,
never against uniform.

### Sporadic against its matched null — exact two-sided Fisher tests, orbit level

| cell | statistic | sporadic | null | Fisher p (exact) |
|---|---|---|---|---|
| (16,4,2,97) | quadratic residue | 5/5 = 1.000 | 72/120 = 0.600 | 0.155 |
| (16,4,2,97) | **Q a pure power of 2** | 5/5 = 1.000 | 16/120 = 0.133 | **8.7e−05** |
| (16,6,2,97) | quadratic residue | 15/18 = 0.833 | 72/120 = 0.600 | 0.068 |
| (16,6,2,97) | **Q a pure power of 2** | 14/18 = 0.778 | 16/120 = 0.133 | **5.0e−08** |
| (16,8,2,97) | quadratic residue | 15/20 = 0.750 | 72/120 = 0.600 | 0.225 |
| (16,8,2,97) | **Q a pure power of 2** | 14/20 = 0.700 | 16/120 = 0.133 | **4.0e−07** |
| (16,4,2,17) | quadratic residue | 104/115 = 0.904 | 284/460 = 0.617 | **3.8e−10** |
| (16,4,2,17) | **Q a pure power of 2** | 95/115 = 0.826 | 168/460 = 0.365 | **1.5e−19** |

### THE VERDICT ON THE PRE-REGISTERED DICHOTOMY

**STRUCTURED, decisively — and the structure is not where the dichotomy expected it.**

The dichotomy was posed mod p ("subgroups, quadratic residues, small generated
subgroups"). Mod p the answer is *yes but weakly*: u concentrates on the quadratic
residues (0.75–0.90 against a null of 0.60–0.62), significant at p = 17 (Fisher
p = 3.8e−10) and only suggestive at p = 97 (0.07–0.22, on 18–20 orbits). The generated
subgroup is the **whole** of F_p^* at every cell with more than one orbit (S4, index 1) —
so there is **no** strict subgroup containment.

The real structure is one level down, at the integer:

> **Q(δ) = N_0(δ)/p^{v_p} is a pure power of 2** in 70–100% of sporadic orbits, against
> 13–37% in the matched null — Fisher p from 8.7e−05 down to **1.5e−19**, significant at
> *every* cell including the 5-orbit one.

The mod-p concentration is downstream of that: 2 is a quadratic residue at every
admissible prime (admissibility forces p ≡ 1 mod 16, hence p ≡ 1 mod 8), so a power-of-2
cofactor lands in ⟨2⟩ ⊆ QR automatically. **The unit part is not a random residue; it is a
small integer, reduced mod p.** Heights: log₂ Q from 1.00 to 12.09, mean 3.68 at p = 17
and 5.24 at (16,8,97).

This is the predecessor's §1.4 height/integrality speculation firing — on the unit part,
which is exactly the quantity nobody had looked at.

---

## 4. Correlations (S8, secondary, reported neutrally)

At the orbit level, cross-tabulating the Legendre symbol of u against covariates already
measured per δ:

- **support size**: at p = 17, all 23 support-6 orbits are QR; the 11 non-residues all sit
  at support 8 (χ² = 3.04, df 1, p = 0.081). At (16,8,97) the non-residues concentrate at
  supports 10, 12, 14 (χ² = 8.61, df 4, p = 0.072). Suggestive, not significant.
- **v_p(N_0)**: at p = 17, every orbit with v_p ≥ 2 is a quadratic residue (34 + 3 = 37 of
  37); all 11 non-residues have v_p = 1 (χ² = 5.77, df 2, p = 0.056). This is the one
  correlation with a clean shape, and it is the cell the commission asked for deliberately.
- **block distance** (R159's descent depth): no signal (χ² = 3.34, df 3, p = 0.343).

None reaches significance at the orbit sample sizes available; all three are reported
because they were pre-registered, and none is claimed.

---

## 5. Forward-validation tables — the inversion wall and what replaces it

**The inversion wall, named.** This instrument cannot invert. Given an observed u ∈ F_p^*
there is no route back to δ — u is a degree-8 norm reduced mod p, massively many-to-one —
and there is no route back from the observed u-distribution to a generating law either.
Per the standing instruction, the generative direction is run instead: each candidate law
is stated, **generated forward from quantities that are not u**, and compared row by row
against the observed u. Numbers are tagged `[G]` / `[O]`; per-row tables are published in
full at every cell with ≤ 24 orbits and truncated with the remainder in the manifest at
p = 17.

| hypothesis | generated from | (16,4,97) | (16,6,97) | (16,8,97) | (16,4,193) | (16,4,17) |
|---|---|---|---|---|---|---|
| **H1** N_0 = 2·N(B), A = (x−1)B | B | 5/5 | 18/18 | 20/20 | 1/1 | 115/115 |
| **H2** Q is a pure power of 2 | v₂(N_0) | 5/5 | 14/18 | 14/20 | 1/1 | 95/115 |
| **H3** u = 2^{v₂(N_0)} mod p | v₂(N_0) | 5/5 | 14/18 | 14/20 | 1/1 | 95/115 |
| **H4** ord_n(ℓ) \| v_ℓ(N_0), ℓ ∉ {2,p} | ℓ | 5/5 | 18/18 | 20/20 | 1/1 | 115/115 |
| **H5a** QR = H3 hits + observed QRs among misses | H3 | 5 vs 5 | 15 vs 15 | 15 vs 15 | 1 vs 1 | 104 vs 104 |
| **H5b** QR = H3 hits + (misses)/2 | H3 | +0.0 | +1.0 | +2.0 | +0.0 | +1.0 |

Reading the table:

- **H1 and H4 are forced facts, generated forward as checks rather than discoveries, and
  they hold at every row of every cell.** H1: Σ_x δ_x = |A| − |B| = 0, so (x−1) divides
  A(x) over ℤ and N_0 = Φ_n(1)·N(B) = 2·N(B) exactly — which is *why* 2 always divides
  N_0. H4 is the classical splitting of Φ_n mod ℓ into factors of degree ord_n(ℓ), and it
  explains the observed exponents directly: 7 appears only as 7² (ord₁₆ 7 = 2), 3 only as
  3⁴ (ord₁₆ 3 = 4), while 17, 97, 113, 241, 593 — all ≡ 1 mod 16, ord 1 — appear to the
  first power.
- **H3 is the candidate law and the sharp one.** It predicts the *entire* unit part from a
  single integer, the 2-adic valuation of the norm, with no access to u at all — and it is
  right in 95 of 115 orbits at p = 17 and 14 of 20 at (16,8,97). Its misses are named row
  by row in the run (they are exactly the rows where Q carries a prime besides 2: 162 =
  2·3⁴ → u = 65, 34 = 2·17 → u = 34, 544 = 2⁵·17 → u = 59, 4352 = 2⁸·17 → u = 84).
- **H5a is a consistency check, not a prediction** — it is exact by construction whenever
  every H3 hit is a quadratic residue, which is forced. It is reported as verifying the
  mechanism and nothing more. **H5b is the predictive form**: if the QR excess is caused
  *entirely* by the power-of-2 rows and the H3 misses sit at chance, the QR count is
  H3 hits + (misses)/2. It lands within 0–2 counts at every cell. So the mod-p headline is
  fully accounted for by the integer law, with no residual mod-p structure to explain.

---

## 6. Feasibility limits

**Exhaustive and exact**: every colliding pair at every commissioned cell is enumerated;
every norm is an exact integer determinant; every valuation, cofactor and unit part is
exact integer arithmetic; the binomial and Fisher tests are exact (Fractions). Nothing
about the sporadic sample is sampled.

**Sampled**: only the matched null (random non-colliding δ with the sporadic support
spectrum). χ² p-values are floats from a regularized incomplete gamma.

**The binding limit, and it is severe.** The **orbit count**, not the pair count, is the
sample size, and it is two to three orders of magnitude smaller: 5, 18, 20, 1 and 115
orbits against 216, 4520, 11504, 16 and 5000 pairs. A χ² over p−1 = 96 classes needs a few
hundred orbits to mean anything, so **at p = 97 and p = 193 the full-distribution test is
underpowered and is labelled as such in the run**; only the binary QR test and the
set-level statements (S4, S7) carry there. p = 17 is the only cell with a powered
full-distribution test.

**Not delivered, stated explicitly rather than approximated:**

(a) **The cells are nested, not independent.** A δ occurs at (n,t,q,p) iff its half-support
is ≤ t, so the sporadic δ set at t = 8 contains t = 6 contains t = 4. Checked in the run,
not assumed: orbits(16,4,97) ⊂ orbits(16,6,97) (5 of 18) ⊂ orbits(16,8,97) (18 of 20). The
three p = 97 cells are **one nested family** and may not be pooled or counted as three
samples.

(b) **(16,4,2,193) has one orbit.** Every statistic there is a single observation; it is
printed for completeness and carries no test.

(c) **n = 32 is not attempted.** The natural cell for a powered test at p = 97 is
(32, t, 2, 97); it is named as undelivered rather than approximated.

(d) **p = 17 carries R184.1's own caveat**: n = 16, p = 17 is the degenerate cell n = p−1
where μ_n is *all* of F_p^*. The run cannot separate a small-p effect from an n = p−1
effect and neither is asserted. It is also the cell that carries most of the statistical
weight, so this caveat is load-bearing.

(e) **⟨2⟩ and the quadratic residues cannot be separated in this family.** Admissibility
forces p ≡ 1 mod 16, hence p ≡ 1 mod 8, hence 2 is a quadratic residue at *every*
admissible prime. "u lies in ⟨2⟩" and "u is a quadratic residue" are therefore not
distinguishable by any choice of p here. The run reports both and separates neither.

(f) **H3's misses are described, not explained.** The run names which extra prime causes
each miss; it does not predict *which* δ will carry an extra prime. That is the next
inversion wall and it is not crossed here.
