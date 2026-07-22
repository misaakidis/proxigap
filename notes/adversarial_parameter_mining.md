# Adversarial parameter mining: can a defect be MINED and DISGUISED as a deployment-grade prime?

*2026-07-22, adversarial-parameter agent. Defensive-security study for parameter hygiene.
Charge: invert the resultant discriminator and ask whether an adversary can MINE a prime
that is defective in our exceptional-prime sense yet passes standard STARK parameter checks
(bit size, two-adicity `v₂(p−1)`, fast-reduction shape), quantify what the defect buys, and
specify the defender's detection asymmetry. Deliverable is `nothing-up-my-sleeve` field-selection
guidance, NOT attack tooling. Companions: `pte_bridge_and_pure_products.md` (the discriminator
`N=Res(Φ_n,f_D)=2^a·p^{⌈w/2⌉}`), `pte_discriminator_predictive_tests.md` (family
{1217,1249,2113,2273,2657}, bounded-p), `blockfree_census_B4.md` (Λ_max stays 2),
`gas_death_capacity_law.md`, `crystal_lessons_security.md` §3 (defects = weak keys, inspect at
setup), `field_search_artifacts.md` (BabyBear/Goldilocks provenance). New scripts:
`experiments/adversarial_mining.py`, `experiments/adversarial_value.py`. Canon terms per
`paper_terminology_policy.md` Amendments 5–6 (exceptional prime, defect, defect spectrum,
condensate/gas, decimation step, systematic-absence lemma). Scope: n=32, w=4 (reachable lab);
`rust/` untouched (§3 extends `inspect_field` conceptually only). Tags per line.*

---

## 0. VERDICT (front-loaded)

**Mining a defect is easy; mining a DEPLOYMENT-GRADE defect is not; and a mined defect is
worthless anyway.** Four answers, in charge order:

1. **Minable? YES but tiny.** [MEASURED] Inverting the discriminator (factor cyclotomic
   pair-resultants, keep split odd divisors that vanish on the full window) recovers genuine
   defective primes cheaply. But at n=32, w=4 the *entire* minable set is the census family
   `{1217,1249,2113,2273,2657}`, all `≤ 2657` (≤ 12 bits), `v₂(p−1) ∈ {5,6}`. The archimedean
   ceiling caps genuine defects at `p ≤ (2n)^{n/(2w)} = 2²⁴` for n=32 — deployment primes
   (BabyBear `2³¹`, Goldilocks `2⁶⁴`) are **above the ceiling and provably cannot be defective
   at n=32**.

2. **Disguisable? NO at reachable scale.** [MEASURED/COMPUTED] The disguise needs `v₂(p−1) ≥ 27`
   (two-adicity) AND `≥ 31` bits AND a Solinas shape. Every minable prime at n=32 fails on bit
   size (11–12 vs 31) and on two-adicity (5–6 vs 27). The adversary does **not choose** the
   mined prime — it falls out of a resultant factorization — so hitting `v₂ ≥ 27` is a
   `~2⁻²²` coincidence *on top of* the ceiling. The disguise becomes *ceiling-permitted* only
   for domains `n ≥ 64` (w=4), where it remains gated by an independent, multiplicative
   two-adicity + Solinas rarity (§1).

3. **Valuable to the adversary? NO — bounded and non-compounding.** [MEASURED] At every
   exceptional prime the worst-case list size `Λ_max = 2` (one colliding pair per fibre), and it
   **does not compound with m**: the 50× pair-count explosion at p=1249 (608 → 30432 from m=8 to
   m=10) is padding spread across *distinct* fibres — `Λ_max` stays 2. A doubled worst-case list
   is security-irrelevant. Mining is pointless: a successfully mined defect buys `Λ = 2` and
   cannot be hidden.

4. **Detection asymmetry? YES, favors the defender, decisively.** [DERIV] Crafting a *disguised*
   defect multiplies the (already hard) window-solving cost by the `~2²²` two-adicity coincidence
   and the Solinas-sparsity penalty, for a prime the adversary cannot freely pick. The defender
   pays neither: `nothing-up-my-sleeve` provenance (a minimal-rule Proth/Solinas prime is defective
   only by the same coincidence it is engineered to avoid) plus a one-prime forward discriminator
   settles it at setup.

**Paper placement: a DEPLOYMENT-SECTION REMARK (drafted §4), grounded in `crystal_lessons_security.md`
§3.** Not a new Appendix A evidence entry — it re-reads the existing bounded-effect measurement
(C1) through the adversary's eyes and confirms it. The one-line security statement: *the exceptional
primes are a weak-key class that is sparse, bounded (Λ_max=2), and — this note's addition —
un-minable at deployment scale and un-disguisable, so nothing-up-my-sleeve field selection plus a
setup-time discriminator check is a complete defense.*

---

## 1. Mining feasibility and the disguise ceiling [MEASURED / COMPUTED]

### 1.1 The inversion works — and it is subtle

The forward discriminator (`pte_bridge_and_pure_products.md`): `p` is exceptional ⟺ ∃ block-free
`±1` window-`w` difference `f_D` on `μ_n` with `N = Res(Φ_n, f_D) = ±2^a·p^{⌈w/2⌉}` monoprime.
The adversary inverts it: enumerate `f_D`, factor `N`, read off candidate primes. **Naive inversion
over-counts by a large factor** and this is itself informative:

- `Res(Φ_32, f_D)` sees only the **odd** window frequencies `{1,3}` (the primitive-32nd-root
  factors). Even frequencies `{2,4}` are roots of `Φ_16`, `Φ_8` and are invisible to `Res(Φ_32,·)`.
- Factoring `Res(Φ_32,f_D)` over random `f_D` yields monoprime divisors up to **2³⁹**, mostly with
  `v_p = 1` — a single-frequency coincidence, **NOT** a genuine `w=4` collision. [MEASURED]
  31 523 distinct monoprime divisors appear; **0** are genuine defects.
- The **correct** inversion computes `g = gcd` of the *nonzero* window-frequency resultants
  `Res(Φ_32,f_D), Res(Φ_16,f_D), Res(Φ_8,f_D)` (a zero resultant = char-0 vanishing at a
  systematic-absence / coset frequency — no constraint, satisfied for all p). Split odd divisors of
  `g` are genuine defects. Verified on the stored census collision at p=1249:
  `Res(Φ_32)=2⁵·1249²`, `Res(Φ_16)=2⁵·1249`, `Res(Φ_8)=0` (freq 4 is a systematic absence),
  `gcd` odd part `= 1249`. [MEASURED]

**Lesson-0 (for the defender): a prime dividing the resultant is necessary-not-sufficient.** The
full-window (all-frequency) test is what certifies a defect; single-frequency resultant divisors are
noise. This sharpens the `necessary-not-sufficient` caveat of
`pte_discriminator_predictive_tests.md` §2 into an operational rule.

### 1.2 Density and the ceiling [MEASURED, sampled]

`experiments/adversarial_mining.py genuine 3 10 30000` (240 000 sampled block-free `±1` differences,
support 2k, k=3..10; genuine = split odd divisor of the window-gcd):

| quantity | value |
|---|---|
| genuine split-defect configs per 30 000 samples | 6–22 (rate `~3–7×10⁻⁴`) |
| distinct genuine defects found | 7: `{97,193,257,353,449,1697,2273}` |
| max genuine defect | **2273 (12 bits)** vs derived ceiling `2²⁴` |
| max `v₂(p−1)` among them | **8** (deployment needs `≥27`) |
| deployment-disguise candidates (`v₂≥20` or Solinas ≥24-bit) | **0** |

The sampler re-hits a tiny fixed set because genuine collisions are extremely sparse (19 orbit-events
among 10.5M block-free subsets at p=1249). The **complete** census (`pte_discriminator_predictive_tests.md`
§1, full band `p ≤ 20000`) already fixes the exact minable set at n=32: `{1217,1249,2113,2273,2657}`.
Mining cannot exceed it.

**The disguise ceiling** [COMPUTED]. From `|N| ≤ (2k)^{n/4}` with `k=|MΔM'| ≤ n` and
`N = 2^a·p^{⌈w/2⌉}`:
```
    log₂ p_max(n,w) = (n / (4·⌈w/2⌉)) · log₂(2n).
```
`experiments/adversarial_mining.py ceiling`:

| w | n=32 | n=64 | n=128 | n=1024 | reaches BabyBear 2³¹? | reaches Goldilocks 2⁶⁴? |
|---|---|---|---|---|---|---|
| 4 | **24.0** | 56.0 | 128.0 | 1408 | n≥64 | n≥128 |
| 6 | 16.0 | 37.3 | 85.3 | 938.7 | n≥64 | n≥128 |
| 8 | 12.0 | 28.0 | 64.0 | 704 | n≥128 | n≥128 |

At the reachable lab (n=32) the ceiling `2²⁴` rules out every deployment prime outright. The ceiling
becomes *permissive* for deployment-grade defects only at `n ≥ 64` (w=4). **But permissive ≠
minable.**

### 1.3 The disguise is doubly gated [COMPUTED]

Two independent gates block a *disguised* defect even where the ceiling permits one:

- **Targeted construction is a low-weight-codeword problem.** To make a *chosen* deployment prime
  `p` defective you need a block-free `±1` `f_D` vanishing on the full window mod `p` — `w` linear
  constraints over `F_p` with `±1` (sparse) support. Solutions plausibly exist only when
  `log₂(C(n,2k)·2^{2k}) ≳ w·log₂p`. At n=32, `p=2³¹`: max attainable `log₂(configs) = 47.9` vs
  `p⁴ = 2¹²⁴` — **INFEASIBLE** (the ceiling again). At n=1024 it is feasible in principle, but the
  search *is* the hard direction the whole construction rests on (find a low-weight word in the
  BCH-type code whose defining set is the window). [COMPUTED]
- **Two-adicity + Solinas are an uncontrolled multiplicative penalty.** A mined prime is an
  *uncontrolled factor* of a resultant. Requiring `v₂(p−1) ≥ 27` on top of the forced split
  `v₂ ≥ log₂n` is a `~2⁻²²` coincidence; requiring a Solinas NAF-weight-≤3 shape is a further
  `~n²/2^b` sparsity penalty. The family's own profile [MEASURED]:

| p | bits | `v₂(p−1)` | Solinas | vs BabyBear `15·2²⁷+1` (31 b, `v₂=27`, Solinas) |
|---|---|---|---|---|
| 1217 | 11 | 6 | ✓ | fails bits (11≪31), two-adicity (6≪27) |
| 1249 | 11 | 5 | ✓ | fails bits, two-adicity |
| 2113 | 12 | 6 | ✓ | fails bits, two-adicity |
| 2273 | 12 | 5 | ✓ | fails bits, two-adicity |
| 2657 | 12 | 5 | ✗ | fails bits, two-adicity, shape |

(Small primes trivially have sparse forms, so 4/5 are nominally Solinas; the *binding* gates — bit
size and two-adicity — fail hard for all five.)

---

## 2. Adversarial value: bounded and non-compounding [MEASURED]

`experiments/adversarial_value.py` reuses the census block-free memmaps to measure the worst-case
list size `Λ_max` (the security-relevant quantity — soundness scales with list size, not pair count)
at exceptional vs generic primes, m=8 and m=10:

| p | class | m=8 `Λ_max` | m=8 pairs | m=8 colliding fibres | fibre-size hist | ratio r |
|---|---|---|---|---|---|---|
| **1249** | exceptional | **2** | 608 | 608 | `{2: 608}` | 26.75 |
| **2273** | exceptional | **2** | 32 | 32 | `{2: 32}` | 15.44 |
| **2657** | exceptional (m=10-only) | 1 | 0 | 0 | `{}` | 0 |
| 3169 | generic (past family) | 1 | 0 | 0 | `{}` | 0 |
| 97 | generic gas-alive | **4** | 582504 | 549320 | `{2:533040, 3:16072, 4:208}` | 0.93 |

The single cleanest row: at p=1249 the 608 colliding pairs occupy **608 distinct size-2 fibres**
(`{2: 608}`) — every excess pair is its own fibre, so the 27× ratio inflates the *pair count*, never
a *fibre*. And a generic gas-alive prime (p=97, `r=0.93`, at the random model) actually has a *larger*
`Λ_max = 4` than any exceptional prime: the defect's signature is *many isolated pairs*, not a large
list. (m=10 max fibre `≤2` past p=673 is already MEASURED in `blockfree_census_B4.md` addendum;
recomputing it here OOMs on the 64.5M-row memmap, so it is cited, not rerun.)

**Reading.** [MEASURED] `Λ_max = 2` at every exceptional prime, at both m. The `~50×` pair-count
explosion at p=1249 (608 → 30432) is **padding across distinct fibres** (the `padding law`,
`pte_discriminator_predictive_tests.md` §3): each padded pair lands in its own syndrome fibre, so the
worst-case fibre stays a single colliding pair. **The defect does not compound with m** — this is the
mechanism behind C1's bounded effect, seen directly. Against soundness, `Λ = 2` vs `Λ = 1`
(E_w-injective) is a one-bit worst-case-list difference, orders of magnitude below any security
threshold. **The bound means mining is pointless**, exactly the honest outcome flagged in the charge:
defects are detectable but harmless.

Interleaving width `m` (IRS): a defect that at most doubles one instance's list contributes at most a
bounded factor to the interleaved mutual-correlated-agreement list; with `Λ_max = 2` non-compounding,
there is no amplification to lean on. [DERIV, from Λ_max=2 non-compounding]

---

## 3. Detection asymmetry and the setup-time check [DERIV]

**The asymmetry is structural and favors the defender.**

| | adversary (craft a *disguised* defect) | defender (detect / pre-empt) |
|---|---|---|
| pick the prime? | NO — uncontrolled resultant factor | N/A (defender inspects a given p) |
| window-solving | must solve low-weight window system at deployment n | one prime, bounded support |
| two-adicity `v₂≥27` | `~2⁻²²` coincidence on the uncontrolled prime | free — reads `v₂(p−1)` off `p` |
| Solinas shape | `~n²/2^b` sparsity penalty | free — reads the shape off `p` |
| net | window-cost `×` `2²²` `×` shape-sparsity | `O(1)` provenance + bounded census |

**The setup-time check a deployment should run** (extends `rust/crystalline`'s `inspect_field`
conceptually; `rust/` NOT edited):

1. **Provenance gate (primary — `nothing-up-my-sleeve`).** Accept `p` only if it is the *minimal*
   prime of its target bit-size and two-adicity under a fixed public rule (smallest `k·2^m+1`, k odd
   ascending — BabyBear `15·2²⁷+1`, KoalaBear `127·2²⁴+1`; or the canonical Solinas `2⁶⁴−2³²+1`,
   Goldilocks). A defect-crafted prime cannot also be the minimal-rule prime except by the same
   `~2⁻²²` coincidence it would need to be disguised — so a transparent provenance *is* the defense.
   Record the rule and the enumeration index in the parameter card.
2. **Ceiling gate (cheap, sound, decisive when it fires).** Compute the genuine-defect ceiling
   `log₂p_max = (n/(4⌈w/2⌉))·log₂(2n)` for the *deployed* `(n,w)`. If `log₂p > log₂p_max`, `p`
   **cannot** be defective — certificate by the heights theorem, no census needed. (Fires for small
   census-scale `n`; vacuous at deployment `n`, where gate 1 carries.)
3. **Forward discriminator (bounded, for a prime outside any census band or lacking clean
   provenance).** Run the discriminator forward at bounded support: enumerate block-free `±1`
   differences `f_D` up to support `2k_max`, reduce mod `p`, and reject if any is a genuine
   full-window collision (all window frequencies `{1..w}` vanish mod `p`) — the §1.1 all-frequency
   test, not the single-frequency resultant. A clean pass is a cheap certificate; the cost is the
   `k_max`-bounded census, polynomial for fixed `k_max`.
4. **For a prime outside any census band with no transparent provenance: reject by default.** The
   burden is on the proposer to supply provenance (gate 1) or a passing forward certificate (gate 3);
   an unexplained hand-picked prime is exactly the mining threat model.

**Mining cost vs detection cost.** Mining one *disguised* deployment-grade defect costs (window-solve
at deployment n) `×` `2²²` (two-adicity) `×` (Solinas sparsity) — and at reachable scale is flatly
impossible (ceiling). Detection costs `O(1)` for gates 1–2 and a bounded census for gate 3. The
asymmetry is not marginal; it is the difference between an engineered arithmetic coincidence and a
table lookup.

---

## 4. Paper placement and drafted remark [VERDICT]

**Earned: a remark in the deployment/security section (Part III, Crystalline), anchored to
`crystal_lessons_security.md` §3 (defects = weak keys, inspect at setup). NOT a new Appendix A
evidence entry** — the substance is a re-reading of the existing bounded-effect measurement (C1)
under an adversarial quantifier, and it confirms rather than extends the evidence base. Drafted:

> **Remark (nothing-up-my-sleeve field selection).** The exceptional primes form a weak-key class,
> but an unusually benign one. An adversary who deliberately *mines* for a defective prime — by
> inverting the resultant discriminator and factoring cyclotomic window-resultants — obtains only
> primes below the archimedean ceiling `p ≤ (2n)^{n/(2w)}` (at the reachable lab n=32, w=4, the entire
> minable set is `{1217,1249,2113,2273,2657}`, all under 13 bits with two-adicity `v₂(p−1) ≤ 6`).
> Such a prime cannot be *disguised* as deployment-grade: its bit size and two-adicity are gates the
> adversary does not control, since the mined prime is an uncontrolled factor of a resultant, and its
> worst-case effect is bounded (`Λ_max = 2`, non-compounding in the interleaving width). Consequently
> the defense is a table lookup, not a computation: select primes by transparent minimal-rule
> provenance (BabyBear `15·2²⁷+1`, Goldilocks `2⁶⁴−2³²+1`), for which defectiveness would be a
> `~2⁻²²` arithmetic coincidence, and have Crystalline's `inspect_field` run the forward discriminator
> as a setup-time certificate. This is the μ_n analogue of invalid-curve and weak-key checks: the
> exceptional set is inevitable, sparse, classified — and, we add here, un-minable at scale and
> un-disguisable.

---

## 5. Ledger

| # | claim | tag |
|---|---|---|
| 1 | correct inversion = split divisors of gcd of NONZERO window-freq resultants (Φ_32,Φ_16,Φ_8); single-freq resultant divisor is necessary-not-sufficient (0/31523 genuine) | [MEASURED] |
| 2 | genuine mining recovers only tiny defects `≤2273` (12 b), `v₂≤8`; complete-census set `{1217,1249,2113,2273,2657}` | [MEASURED] |
| 3 | disguise ceiling `log₂p_max=(n/(4⌈w/2⌉))log₂(2n)`; n=32 → `2²⁴`; deployment-grade permitted only n≥64 (w=4) | [COMPUTED] |
| 4 | family disguise profile: 11–12 bits, `v₂(p−1)∈{5,6}` — fails bit-size AND two-adicity vs BabyBear (31 b, v₂=27) | [MEASURED] |
| 5 | targeted construction is a low-weight window-codeword problem; infeasible at n=32 (47.9 vs 124 bits), gated by 2²²·Solinas penalty elsewhere | [COMPUTED] |
| 6 | `Λ_max=2` at exceptional primes, m=8 and m=10; 50× pair explosion is fibre-padding, NON-compounding | [MEASURED] |
| 7 | detection asymmetry: O(1) provenance + bounded census vs window-solve × 2²² × Solinas | [DERIV] |
| 8 | setup check: provenance gate + ceiling gate + bounded forward discriminator + reject-unexplained | [DERIV] |
| 9 | paper: deployment-section remark (drafted), anchored to crystal_lessons_security §3; not a new Appendix A entry | [VERDICT] |
