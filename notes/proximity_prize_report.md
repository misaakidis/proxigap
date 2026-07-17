# The Proximity Prize list-decoding window: current state, the two-fluid law, and empirical admissibility

*Consolidated report v2 (2026-07-17). Supersedes claims in earlier drafts; the append-only lab notebook is `proximity_prize_session_archive.md`, all computations in `reproduce.py`. Status tags: [FACT-C] exact computation this session, [FACT-L] literature (web-verified), [DERIV] derived here, [CONJ] conjecture with stated evidence, [OPEN].*

## 1. Problem

For C = RS[F_q, L, k] on a smooth domain (|L| = n a 2-power, ρ = k/n ∈ {1/2, 1/4, 1/8, 1/16}), the Ethereum Proximity Prize (Arnon–Boneh–Fenzi, ePrint 2026/680; proximityprize.org) asks for the largest δ* with Λ(C^{≡m}, δ*) ≤ 2⁻¹²⁸·|F|. Since Λ ≥ 1, this needs q > 2¹²⁸; reference point q ≈ 2¹⁹² (Goldilocks cubic), i.e. **budget Λ < 2⁶⁴**. [FACT-L]

**Prize-face reduction briefing.** Informal “how many large Hamming agreements with deg-<k polynomials on a smooth domain?” is exactly \(\lvert\Lambda\rvert\) (and MCA twin). Attack tree, missing links from μ_s / A.5.3\*\* to an agreement-count formula, and lemmas PF.1–PF.6: [`prize_face_hamming_agreements.md`](prize_face_hamming_agreements.md).

## 2. State of the art (post-November-2025)

Rigorous window: **1−√ρ − o(1) ≤ δ* ≤ min(δ_LDC, budget ceiling of §5) + o(1)**.

- **Floor.** Johnson/Cassuto–Bruck: Λ(δ) ≤ 1/((1−δ)²−ρ); BCHKS (ePrint 2025/2055) improved correlated agreement to the Johnson radius with a = O_η(n/η⁵), leading constant 1/(48(1−δ)^{3/2}), down from BCIKS's n²/η⁷. [FACT-L]
- **Entropy ceiling.** δ_LDC = H_q⁻¹(1−ρ); gap to capacity = h₂(ρ)/log₂q + h₂(ρ)log₂((1−ρ)/ρ)/(log₂q)² + O(log⁻³q). At q = 2¹⁹²: δ_LDC = 0.494792, 0.745740, 0.872127, 0.935707 for the four rates. First-moment counterexamples (Diamond–Gruen 2025/2010, Crites–Stewart 2025/2046) make δ* ≤ δ_LDC + o(1) a theorem; original capacity conjectures are false. [FACT-L/FACT-C]
- **Below-capacity failures.** Lineage now fully resolved: BCHKS Thm 1.13 (conditional on admissibility, Def 1.11) → Krachun–Kazanin–Haböck, *Failure of proximity gaps close to capacity* (ePrint 2026/782; unconditional, Thorner–Zaman-selected primes p = Θ(n^β)) → Kambiré arXiv 2604.09724 (explicit constants, quantitative Linnik). List sizes 2^{Ω(1/η)} and n^τ bad z's at η = Θ(1/log n) below capacity, over prime-field smooth domains. [FACT-L]
- **Random domains solved.** BGM/GZ/AGL list-decoding capacity; Goyal–Guruswami 2025/2054 optimal proximity gaps. Char-2 subspace domains fail for all τ (BCHKS Thm 1.6). Prime-field τ = 1 explicitly left open by BCHKS. [FACT-L]
- **Fundamental floor.** Proximity gaps at the list-decoding radius with o(1) loss force soundness error ≥ 1/(2n) independent of q (BCHKS Thm 1.9). [FACT-L]

## 3. The KKH Remark-5 construction and the budget ceiling

KKH Lemma 1 [FACT-L]: for μ_s ⊂ F_p (s a 2-power) with **p > s^{s/2}**, distinct r-sums number ≥ 2^r·C(s/2, r) — proved by bounding |Res(P−Q, Φ_s)| ≤ s^{s/2} (char-0 faithfulness through the cyclotomic norm). Their Remark 5: for *list size* no arithmetic is needed — at center x^{(r−1)m}, distinct (r−1)-subsets of the scale-s subgroup give distinct codewords via distinct vanishing polynomials, so **Λ ≥ C(s, r−1) ≈ 2^{s·h₂(ρ)} unconditionally at radius 1−ρ−Θ(1/s), for every prime and every smooth domain**. Choosing s ~ 1/γ covers every distance-below-capacity γ. [FACT-L]

Combining with the ε* = 2⁻¹²⁸ budget and the constraint that s must be a 2-power dividing n [DERIV; conventions (1/s vs 2/s offset, deg ≤ k vs < k, C^{≡m} interleaving) unverified against 2026/680]:

| ρ | breach threshold s* | dyadic s | unconditional ceiling 1−ρ−1/s | δ_LDC @2¹⁹² |
|---|---|---|---|---|
| 1/2 | 68 (C(64,32) = 2^60.67 *just misses* 2⁶⁴) | 128 | 0.49219 | 0.49479 |
| 1/4 | 84 | 128 (C(128,32) = 2^100.2) | 0.74219 | 0.74574 |
| 1/8 | 128 (C(128,16) ≈ 2^65.5, barely) | 128 | 0.86719 | 0.87213 |
| 1/16 | 208 | 256 (C(256,16) ≈ 2^82) | 0.93359 | 0.93571 |

The ceiling sits 0.002–0.005 *below* δ_LDC, and the dyadic quantization is decided by hair-thin binomial margins — the fine structure of δ* lives in exact Stirling anchors, not asymptotics.

## 4. The funnel: admissibility

Everything on the lower-bound side funnels through BCHKS **Definition 1.11 / Conjecture 1.12** [FACT-L]: (q, a, b) is *admissible* if some multiplicative subgroup G, |G| = b, has |G^{(+b/2)}| ≥ a distinct sums; conjecturally b ≤ 10 log q with a = q/10 for infinitely many primes. Known unconditionally: Mersenne primes via G = ⟨−2⟩, |G| = 2p, binary expansions covering all of F_q; also (M31⁴, M31⁴, 248). Glibichuk–Konyagin gives only |G|^{Ω(log ℓ)}. Weil/Stepanov/BGK are silent at s = p^{o(1)}; KKH's norm bound covers only p > s^{s/2} (s ≲ 15 for BabyBear, ≲ 24 for Goldilocks). **Deployed primes at the operative scales are covered by no theorem.** [FACT-L]

## 5. Main original result: the two-fluid law for μ_s

**Face of the contribution (one paragraph).** Subtract the Lam–Leung condensate floor from additive energy; the remainder \(T_{\mathrm{acc}}\) is a dilute gas with heuristic average \(\sim s^4/p\). Proved: \(O(s^5/p)\) on average — only the condensate threatens the \(2^{-128}\) budget. Empirically, large shared prime factors of the cyclotomic norms are **unit resonances** (same odd ideal up to Galois), not Poisson accidents; the sharp unlock is therefore an algebraic resonance census plus an **ideal-privacy** axiom. Exponent ladders (MRSS \(49/20\), TZ \(12/5\), \(\kappa\)/\(\theta\)) measure distance to sharpness — scaffolding in submission §A, not the conceptual core.

**Exact identity [FACT-C].** Quotienting the scaling symmetry of x+y = z+w on μ_s⁴:

  E⁺(μ_s) = 3s² − 3s + 24s·V₄(μ_s, p),

where V₄ counts projective nondegenerate vanishing 4-sums (ζ₁+ζ₂+ζ₃+ζ₄ ≡ 0 mod p, no antipodal pair, up to μ_s-scaling); 24 = 3 pairings × 8 orderings = 4!. The forced floor 3s²−3s is the Lam–Leung count, identical mod every p. Verified against all exact energy data (13 nonzero excesses across 12 primes, every one a multiple of 24; BabyBear s=4096: V₄ = 3 = 72/24 by direct enumeration).

**Poisson hierarchy [FACT-C empirically at m = 4, 6; CONJ in general].**

  V_m(μ_s, p) ~ Poisson( s^{m−1} / (m!·p) ),  onset s_m(p) = Θ((m!·p)^{1/(m−1)}).

Evidence: m = 4 at 44 (p, s) points across 11 NTT primes — fit through all zeros and counts (e.g. 5·2²⁵+1: packs (0,0,12,96) vs λ = (0.20, 1.6, 12.8, 102.4)); m = 6 at 9 points — BabyBear s=512: V₆ = 24 vs λ = 24.27; KoalaBear: 23 vs 22.94; 5·2²⁵+1: 303 vs 291.3. Extracted accidents are *generic* (exponent gcd 1, mixed orders, no torsion/subfield structure), including the one large fluctuation observed (27·2²⁶+1, a pack at λ ≈ 0.025).

**Interpretation (the physics import made exact).** The relation spectrum of μ_s mod p is a two-fluid system: a **condensate** of cyclotomically forced relations (exact, p-independent, = Lam–Leung) plus a **Poisson gas** of generic accidents with local-REM level statistics (the Borgs–Chayes–Mertens phenomenon, here for deterministic weights). Annealed statistics (ℓ²: birthday collisions, energies) see only the gas and look uniform; quenched/extreme statistics (ℓ∞: max fiber) are dominated by the condensate. The earlier "rigidity puzzle" dissolves: the correct scale-invariant count has onset p^{1/(m−1)}, not the naive birthday exponent.

**Consequences for the funnel.** At fixed s, relations of weight m exist only for m ≳ 1 + log p/log s; at the admissibility scale s ≈ log p, everything below weight ~log p/log log p is exactly forced [DERIV, heuristic]. Gas fibers are O(1); **only the condensate can threaten the 2⁻¹²⁸ budget** — so the sharpened conjecture for δ* upper-bound proofs is: max-fiber = (explicit forced term) + O(poly) gas term, i.e. a truncated-second-moment program with the condensate subtracted (the standard log-correlated-field fix for Paley–Zygmund).

**Falsifiable predictions.**
1. s₄(Goldilocks) ≈ (24p)^{1/3} ≈ 2^{22.9}: μ_s in Goldilocks is Lam–Leung-exact at weight 4 through s = 2²², first accidents at s = 2²³–2²⁴.
2. s₆(BabyBear) — already confirmed at 512 (postdiction); s₆(Goldilocks) ≈ (720·2⁶⁴)^{1/5} ≈ 2^{14.7}: weight-6 accidents in Goldilocks first at s ≈ 2¹⁵.
3. For any new FFT prime, onset table computable in advance from (m!·p)^{1/(m−1)}.

**Tool validation of the calculus [FACT-C].** Wolfram MCP confirms: condensate floor over ℂ for s=8,16,32; λ₄→s⁴/p identity; onsets BB s₄≈3642 / GL ≈2^{22.86}; §A.2 obs/pred (0.53–1.32); MRSS saving s^{3/20} at X=s^{12/5}. **Stressed:** Off≪s⁹/log X implies effective θ=12/5>2 at TZ — no θ<2 from A.5.3− alone. Full table in submission §A.2.

## 6. Empirical admissibility of deployed primes [FACT-C]

Executing the experiment BCHKS explicitly propose (§1.4.3): birthday tests at \(N=2\times10^6\) with Garwood 95% CIs on the CS support estimator (`verify_birthday.py`). BabyBear: for all \(b\in\{64,128,256\}\) and \(t\in\{b/2,b/4\}\), collision counts within ≈2σ of uniform and **\(S_{\mathrm{lo}}/p\in[0.90,0.995]\)** — empirical admissibility of \((\mathrm{BabyBear},\,{\sim}q,\,b)\) with \(b=128\le 10\ln q\approx 214\). Goldilocks: \(C=0\) at every tested \((s,t)\), but the zero-collision bound only reaches \(S_{\mathrm{lo}}/p\sim 10^{-8}\) (need \(N\gtrsim 3\times10^9\) for \(p/10\)); Goldilocks admissibility is *not* birthday-certifiable at feasible \(N\). Complementary exact data: zero non-forced relations at weights ≤ 4 through \(s=2048\) (both fields), with the two-fluid law explaining the BabyBear \(s=4096\) onset.

## 7. Open problems (final ranking) and proof strategies

1. **[CONJ] Resonance census + ideal privacy (A.5.3\*\*).** Algebraic: Myerson/Barber (M4) proved; A.5.3.9’s polylog-\(\|\lambda(u)\|_2\) upgrade is **obstructed** (Bass columns \(\Theta(\sqrt{s})\); `archimedean_cancellation.md`) — reframe to direct \(\|c\|_\infty=O(1)\). Analytic: ideal privacy. Prize-face lift beyond admissibility: `prize_face_hamming_agreements.md`.
2. **[OPEN] Condensate-truncated ℓ∞ fiber bounds.** Fibers ≤ forced term + gas; truncated second moment after subtracting condensate; missing input is average Weyl equidistribution of dilates \(t\cdot\mu_s\).
3. **[CONJ A.5]** Sharp \(\mathbb{E}[T_{\mathrm{acc}}]\sim s^4/p\) (dyadic equidistribution of norm divisors) — equivalent packaging of (1) at first moment.
4. **[OPEN] Reduction completeness / exact δ\***; MCA/C^{≡m} lift.
5. **[OPEN] Admissibility of deployed primes as a theorem** — empirics + two-fluid mechanism; no bridge yet at \(p^{o(1)}\).

## 8. Retractions and dead ends (kept for honesty)

- The antipodal-tower list construction (earlier Lemma B) is **dominated by KKH Remark 5** (coarser subgroup scale beats pinned symmetric functions, better exponent, no arithmetic needed); it survives only as a fiber-anticoncentration fact about the condensate.
- "Exact Jacobi-sum/Gross–Koblitz evaluation of E⁺(μ_s)" does not exist: characters cutting out μ_s have order (p−1)/s; small-character Fermat machinery detects the complementary subgroup. Replaced by the exact 24s·V₄ reduction.
- The naive equidistribution heuristic for symmetric-function fibers is false at ℓ∞ (condensate) though true at ℓ² (gas) — the annealed/quenched split recurs inside the arithmetic.

## 9. Reading queue / calibration (2026-07-17 web review)

- [x] Arnon–Boneh–Fenzi 2026/680 (July 6 update): quantized KKH ceiling **already in App. C / §6.4** (antipodal table δ*≈0.492 at ρ=1/2); exact Λ(C^{≡m}) and MCA Def 4.3; do **not** claim ceiling packaging as new.
- [ ] S-two whitepaper 2026/532 App. A.5 (formalized prime-field conjecture: list/line-decodability to Elias radius; cites KK/KKH; no energy law).
- [ ] Fenzi–Sanso 2025/2197 (extension-code list-size ⇒ ~10-bit cut for BabyBear/Goldilocks/KoalaBear).
- Concurrent prize / FRI work to cite, not duplicate: DeltaStar/ArkLib (Lean MCA + **Lam–Leung antipodal census** for attack systems — closest condensate twin); ePrint 2026/1432 (tiny positive MCA past Johnson); ePrint 2026/858 (half-threshold CA; Poisson moments of *list size*, not \(V_m\)); ePrint 2026/861 (action–orbit on cyclic FRI domains).
- **Formula sweep (honest absence).** No STARK/proximity ePrint found states \(E^+=3s^2-3s+24s\cdot V_4\), \(V_m\sim\mathrm{Poisson}(s^{m-1}/(m!\,p))\), or \(\mathbb{E}_p[T_{\mathrm{acc}}]\sim s^4/p\). Analogues: BCHKS Def 1.11 + §1.4.3 birthday *proposal* (we execute); KKH Lemma 1 cyclotomic-norm/resultant *injectivity* when \(p>s^{s/2}\) (wrong scale for STARK \(s\sim\log p\)); MRSS/Konyagin \(E^+(\mu_s)\) *upper bounds*; 858’s Poisson language on list size \(M\).

**Submission path:** `submission_stark_prime_admissibility.md` — partial prize note on deployed-prime admissibility + two-fluid law (the live novelty after retiring KKH rediscoveries).

## 10. Files

- `CORPUS.md` — **corpus index** (primers, research notes, verification, Lean, reading paths).
- `minimal_reading_list.md` — annotated external bibliography (REM, BCMN, Lam–Leung, ABF/BCHKS/KKH, …).
- `undergrad_smooth_domains_proximity.md` — undergraduate-style sketch of the problem (RS, smooth domains, μ_s, two-fluid).
- `physics_primer_rem_two_fluid.md` — undergraduate-style primer on the physics domain transfer (REM, annealed/quenched, BCMN, condensate/gas).
- `submission_stark_prime_admissibility.md` — **submission draft** (partial contribution; calibrated claims only).
- `proximity_prize_report.md` — this document (current state, corrected claims only).
- `proximity_prize_session_archive.md` — full lab notebook: derivations, diffs (§14), two-fluid development (§15), chronology including retracted claims.
- `proximity_prize_note.md` — earlier compact note (partially superseded; see §8 here).
- `reproduce.py` — all computations: entropy tables, energies, relation counts, birthday tests, V₄/V₆ enumerations, Poisson-law scans across 12 primes. Pure Python/NumPy/mpmath, no network.
- `verify_avg_v4.py`, `verify_birthday.py`, `verify_A5_norms.py`, `verify_pair_vanishing.py` — ensemble \(T_{\mathrm{acc}}\), birthday CIs, A.5 dyadic \(\Omega\)-mass, §A.5.3 off-diagonal gcd sanity (\(s=8,16\)).
- `Proxigap/EnergyIdentity.lean` — mechanized energy identity \(E^+=3s^2-3s+24s\cdot V_4\) (builds; 0 `sorry`).
