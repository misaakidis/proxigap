# Proximity Prize — Session Archive (2026-07-17)

**Purpose.** Complete record of one research session on the Ethereum Proximity Prize (list-decoding of Reed–Solomon codes on smooth multiplicative domains). Contains: problem formalization, literature state, all derivations, two lemmas (one reduction, one construction), exact empirical results on BabyBear/Goldilocks, the central conceptual insight, ranked open problems, and next-session TODOs.

**Epistemic labels used throughout:**
- `[FACT-C]` — verified by exact computation this session (scripts in `reproduce.py`)
- `[FACT-L]` — published literature, web-verified this session
- `[DERIV]` — derived this session, believed correct, standard techniques
- `[SKETCH]` — derived this session, constants/details unverified — CHECK BEFORE USE
- `[OPEN]` — open problem
- `[PENDING]` — attempted but not completed this session

---

## 1. Problem statement

Fix F_q, rate ρ ∈ {1/2, 1/4, 1/8, 1/16}, smooth domain L ⊆ F_q* (multiplicative coset of a 2-power-order subgroup, |L| = n, k = ρn). Λ(δ) = worst-case list size = max over received words f of #{codewords within relative distance δ}.

**Grand list-decoding challenge (verbatim structure):** for ε* = 2⁻¹²⁸ and constant m, determine the largest δ* with |Λ(C^{≡m}, δ*)| ≤ ε*·|F|, for |F| large enough that δ* exists. Source: proximityprize.org; companion paper *Open Problems in List Decoding and Correlated Agreement*, Arnon–Boneh–Fenzi 2026, **ePrint 2026/680**. There is also a "grand MCA challenge" (mutual correlated agreement, ε_mca ≤ ε*). $1M total; judges Boneh, Fenzi, Arnon; peer-review + public eprint required; **Lean formalization encouraged but not required**. `[FACT-L]`

**Budget arithmetic** `[DERIV]`:
- Λ ≥ 1 always (a codeword is its own center) ⇒ condition unsatisfiable unless q > 2¹²⁸.
- Reference instantiations: Goldilocks cubic extension q ≈ 2¹⁹² ⇒ **budget Λ < 2⁶⁴**. BabyBear quartic ≈ 2¹²³·⁸ (does not qualify); BabyBear quintic ≈ 2¹⁵⁴·⁷ ⇒ budget 2²⁶·⁷.
- All session numerics use log₂q = 192 as the reference.

---

## 2. Literature map (state as of July 2026)

Timeline:
1. **BCIKS** (Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, J.ACM 2023): proximity gaps / correlated agreement up to Johnson radius 1−√ρ, error poly(n)/q. Conjecture 8.4: extends to capacity 1−ρ. `[FACT-L]`
2. **DEEP-FRI** (Ben-Sasson–Goldberg–Kopparty–Saraf, ITCS 2020): Conjecture 2.3, list-decodability of smooth-domain RS up to capacity with poly lists. WHIR (2024) strengthened to mutual correlated agreement conjecture. `[FACT-L]`
3. **Random-domain line (solved):** BGM (Brakensiek–Gopi–Makam 2023, generalized Singleton); Guo–Zhang 2023; **AGL** (Alrabiah–Guruswami–Li, STOC 2024): randomly punctured RS achieve list-decoding capacity over linear-size fields; AGLZZ 2025. `[FACT-L]`
4. **Prize announced** (Justin Drake / EF, ~Oct 2025), $1M. `[FACT-L]`
5. **Nov 2025 counterexample wave — original capacity conjecture is FALSE:**
   - Diamond–Gruen, *On the Distribution of the Distances of Random Words*, ePrint **2025/2010** (annealed/first-moment analysis — essentially §5 below).
   - Crites–Stewart, *On RS Proximity Gaps Conjectures*, ePrint **2025/2046** (Web3 Foundation; disproves 3 conjectures; proposes modified conjectures at list-decoding capacity; their "≈3.2% reduction for log₂q ≥ 31" = h₂(1/2)/31 exactly, i.e. the entropy correction; Thm 2: small-error CA ⇒ list-decoding breakthroughs, so modified conjectures inherit 60-year-old difficulty).
   - Goyal–Guruswami, *Optimal Proximity Gaps for Subspace-Design Codes and (Random) RS Codes*, ePrint **2025/2054** / ECCC 166 (positive, optimal for random/subspace-design; STOC 2026).
   - Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, *On Proximity Gaps for RS Codes*, ePrint **2025/2055** (STOC 2026).
   - Bordage et al., ePrint **2025/2051** (all polynomial generators preserve distance with MCA).
   - Gao–Cai–Xu–Kan, ePrint **2025/870** (list-decodability ⇒ proximity gaps reduction). Gao–Kan–Li 2024 (linear proximity gap within 1.5× Johnson).
6. **Krachun–Kazanin** (Dec 2025): failure of proximity gaps at radii **O(1/log n) BELOW capacity** for certain prime-field RS families. Fleshed out by **Kambiré, arXiv 2604.09724** (Apr 2026). ⇒ even δ_LDC may not be attainable. `[FACT-L]`
7. Consensus target now: modified conjectures at δ_LDC = H_q⁻¹(1−ρ), possibly minus O(1/log) corrections. Current rigorous window: **1−√ρ − o(1) ≤ δ* ≤ δ_LDC + o(1)**. `[FACT-L]`

Adjacent classical results referenced:
- Johnson/Cassuto–Bruck: Λ(δ) ≤ 1/((1−δ)²−ρ) for δ < 1−√ρ; e.g. Λ ≤ 71 at 1−√(1/2)−0.01. `[FACT-L]`
- BKR (Ben-Sasson–Kopparty–Radhakrishnan 2010): subspace polynomials ⇒ superpolynomial lists for *additive* (subspace) evaluation domains beyond ~Johnson — the additive twin of everything below; proves structure genuinely hurts, no derandomization shortcut from the random-domain line. `[FACT-L]`
- Covering radius of RS (n < q) is exactly n−k; deep holes include all degree-k evaluations (Cheng–Murray line). `[FACT-L]`
- Cheng–Wan: decoding slightly beyond ~1−ρ̃ connects to discrete log (hardness context only). `[FACT-L]`

---

## 3. Part 1 — Entropy ceiling, exact numbers

H_q(x) = x·log_q(q−1) + h₂(x)/log₂q, with h₂ binary entropy. Solving H_q(δ_LDC) = 1−ρ by expansion `[DERIV, verified numerically to 60 digits]`:

```
(1−ρ) − δ_LDC = h₂(ρ)/log₂q + h₂(ρ)·log₂((1−ρ)/ρ)/(log₂q)² + O(1/log³q)
```

Gap is **Θ(1/log q), leading constant c(ρ) = h₂(ρ)** in units of 1/log₂q (= h₂(ρ)ln2 per 1/ln q). Second-order check: ρ=1/4, log₂q=192: 0.8113·(1+log₂3/192) = 0.81796, matches bisection exactly. `[FACT-C]`

| ρ | Johnson 1−√ρ | δ_LDC @2³¹ | @2⁶⁴ | @2¹²⁸ | @2¹⁹² | @2²⁵⁶ | 1−ρ | h₂(ρ) |
|---|---|---|---|---|---|---|---|---|
| 1/2 | 0.292893 | 0.467838 | 0.484386 | 0.492189 | 0.494792 | 0.496094 | 0.5000 | 1.000000 |
| 1/4 | 0.500000 | 0.722516 | 0.737012 | 0.743584 | 0.745740 | 0.746811 | 0.7500 | 0.811278 |
| 1/8 | 0.646447 | 0.855802 | 0.866125 | 0.870659 | 0.872127 | 0.872853 | 0.8750 | 0.543564 |
| 1/16 | 0.750000 | 0.925116 | 0.931893 | 0.934783 | 0.935707 | 0.936162 | 0.9375 | 0.337290 |

- δ_LDC sits 84–99% across the naive window [1−√ρ, 1−ρ] (92–99% for q ≥ 2⁶⁴).
- The ε*=2⁻¹²⁸ budget shifts the first-moment threshold by (log₂q−128)/(n·log₂q) ≈ 2.0×10⁻⁸ at n=2²⁴, q=2¹⁹² — negligible vs the h₂(ρ)/log₂q gap. The budget does NOT move the entropy ceiling; it bites only through cluster constructions (§7). `[FACT-C]`

---

## 4. Part 2 — Additive combinatorics of μ_s at cryptographic scales

For G = μ_s ≤ F_p*, |G| = s:
- **Energy:** trivial s² ≤ E⁺(G) ≤ s³. Heath-Brown–Konyagin (Stepanov): E⁺ ≪ s^{5/2} for s < p^{2/3}. Shkredov: ≈ s^{49/20}·polylog (exact exponent/log power NOT re-verified this session — check against Shkredov's papers before citing). Conjectured s^{2+o(1)} for s ≤ √p. `[FACT-L / hedge noted]`
- **Sumsets/covering:** Weil needs s ≫ √p. Bourgain–Glibichuk–Konyagin: s ≥ p^ε ⇒ O_ε(1)-fold sumsets cover F_p. **All vacuous at s = p^{o(1)}** — and the relevant scales are s ≈ log q (≈128–192) up to s = n (≈2²⁴), all p^{o(1)}. `[FACT-L]`
- **Pigeonhole sharpness:** subset sums number ≤ 2^s, so constant-fraction coverage of F_q requires s ≥ log₂q − O(1); at s ≈ log₂q it requires near-dissociativity. `[DERIV]`
- **Lam–Leung / Conway–Jones (char 0):** for s = 2^m, the ONLY vanishing sums of s-th roots of unity over ℂ are unions of antipodal pairs ζ + (−ζ). Mod-p reduction can only ADD relations; whether it does at s = polylog(q) is `[OPEN]` — no technique touches it. Birthday heuristic: ≈ 2^{2s}/p accidental coincidences among subset sums ⇒ behaves like a random map ⇒ constant-fraction coverage iff 2^s ≳ p. `[DERIV]`
- **Q(G)** (collinear quadruples in G×G): reduces to Σ_λ E⁺(G, λG); bounds of shape s⁴/p + s^{5/2+o(1)} in the Stepanov regime; silent at polylog scale; enters the moment method as the exact second-moment statistic for the k=2 (lines) toy code. `[FACT-L]/[DERIV]`

---

## 5. Part 3 — Moment method: exact formulas and the annealed/quenched split

**MDS weight enumerator (exact):** d = n−k+1; for w ≥ d:
```
A_w = C(n,w) · Σ_{j=0}^{w−d} (−1)^j C(w,j) (q^{w−d+1−j} − 1)
```

**First moment (uniform f):** E[Λ(δ)] = q^{k−n}·Vol(δn), Vol(r) = Σ_{i≤r} C(n,i)(q−1)^i, i.e. log_q E[Λ] = n(H_q(δ)−(1−ρ))(1+o(1)).
- Magnitudes at n=2²⁴, ρ=1/2: log₂E[Λ] ≈ **−6.5×10⁸** at Johnson (q=2¹⁹²), ≈ **−4.3×10⁸** (q=2¹²⁸); flips to **+2.6×10⁴** at δ_LDC+10⁻⁴. `[FACT-C]`
- Since max_f Λ ≥ E[Λ], the flip IS the counterexample to the capacity conjecture ⇒ **δ* ≤ δ_LDC + o(1) is a theorem** (this is the content of Diamond–Gruen 2025/2010). `[FACT-L]`

**Second moment:** cross-terms only from codeword pairs at distance w ≤ 2δn (balls disjoint beyond); E[Λ²] = E[Λ] + q^{−n}Σ_{w=d}^{2δn} q^k A_w I_w(δn), I_w = explicit hypergeometric ball-intersection. Paley–Zygmund P(Λ>0) ≥ E[Λ]²/E[Λ²] ⇒ **typical covering radius = δ_LDC exactly** (below: Λ=0 whp doubly-exponentially; above: Λ concentrates at E[Λ]). Meanwhile worst-case covering radius = n−k = (1−ρ)n exactly. **The whole problem lives in the Θ(n/log q)-thick shell between typical distance δ_LDC·n and covering radius (1−ρ)n.** `[DERIV]`

**Quenched gap:** union bound over q^n centers needs t-th moments with t ≳ n/log q; E[Σ_f Λ^t] = weighted count of t-clusters (t-tuples of codewords with common δ-close center = t-cliques in the pairwise-agreement-≥(1−2δ)n graph). Random domains: controlled by generalized-Singleton machinery (why BGM/GZ/AGL/GG25 succeed). Smooth domains: extremal agreement sets are (conjecturally — reduction gap, §8 item 2) unions of subgroup cosets, since smooth root sets = solution sets of x^m = b ⇒ cluster counting reduces to arithmetic of μ_s. `[DERIV]/[OPEN]`

---

## 6. Lemma A — coset clusters ⇒ symmetric-function fibers `[SKETCH, bookkeeping verified]`

Setup: m | n, s = n/m, G = L^m (order-s subgroup; L taken to be the subgroup itself — coset case analogous with twisted b's). t ≤ s, J := t − ρs ≥ 1. For targets α = (α₁,…,α_J), define the received word
```
u(x) = x^{tm} + Σ_{j=1}^{J} (−1)^j α_j x^{(t−j)m}.
```
For every t-subset T ⊆ G with e_j(T) = α_j for j = 1..J:
- Π_{b∈T}(x^m − b) = Σ_j (−1)^j e_j(T) x^{(t−j)m}; coefficients at degrees ≥ k (i.e. j ≤ J, since (t−J)m = k) match u by the fiber condition; remaining degree ≤ k−m < k.
- Hence c_T := u − Π_{b∈T}(x^m − b) ∈ RS (deg < k).
- b ∈ G = L^m ⇒ x^m − b splits with m distinct roots in L (roots = y·μ_m for any m-th root y ∈ L, using μ_m ⊆ L); distinct b's ⇒ disjoint root cosets ⇒ u − c_T vanishes on exactly tm points of L ⇒ **d(u, c_T) = n − tm exactly**, i.e. relative distance 1 − t/s.
- Distinct T ⇒ distinct polynomials ⇒ distinct codewords.

**Conclusion:** Λ(1 − t/s) ≥ max_α #{T ∈ C(G,t) : e₁(T)=α₁,…,e_J(T)=α_J}.

**Heuristic calibration** `[DERIV]`: if fibers were uniform (C(s,t)/q^J), the clusters cross the ε*q budget exactly when t/s ≤ ρ + h₂(ρ)/log₂q + o(1/log q) — i.e. equidistribution of subset symmetric functions ⟺ coset clusters consistent with the δ_LDC ceiling. The full question of δ* (restricted to this family) = anticoncentration of (e₁,…,e_J) over C(μ_s, t), for all dyadic s | n. Most dangerous regime: J=1 (single subset-sum constraint) at s ≈ log₂q (pigeonhole-critical).

---

## 7. Lemma B — the antipodal tower: equidistribution is FALSE at ℓ∞ `[SKETCH — constants unverified]`

s even ⇒ −1 ∈ μ_s ⇒ closure under negation. Restrict T to pair-unions T = ∪_i{b_i, −b_i}:
```
Π (x^m−b_i)(x^m+b_i) = Π (x^{2m} − b_i²)
⇒ e_odd(T) ≡ 0,  e_{2i}(T) = (−1)^i e_i(P),  P := {b_i²} ∈ C(μ_{s/2}, t/2).
```
Choosing α_odd = 0, the J constraints on T descend to ⌊J/2⌋ constraints on P over the half-size subgroup (squaring μ_s → μ_{s/2}). Iterating ℓ* = ⌊log₂J⌋ + 1 times exhausts all constraints (constraint count c_{ℓ+1} = ⌊c_ℓ/2⌋; the last surviving e₁ constraint is auto-satisfied at α=0 by one more pairing level). Deterministic, q-independent fiber bound:
```
max_α fiber ≥ C(s/2^{ℓ*}, t/2^{ℓ*}),   2^{ℓ*} ∈ (J, 2J].
```
With τ = t/s, γ = τ−ρ, J = γs: bottom ground-set size s/2^{ℓ*} ∈ [1/(2γ), 1/γ), hence
```
Λ(1 − ρ − γ) ≥ 2^{h₂(ρ)·(1/2γ)·(1+o(1))}   for every smooth domain, every field.
```
**Budget arithmetic at q = 2¹⁹²** (breach when h₂(ρ)/2γ ≥ 64 ⇔ γ ≤ h₂(ρ)/128 > entropy gap h₂(ρ)/192):

| ρ | δ_LDC @2¹⁹² | tower ceiling 1−ρ−h₂(ρ)/128 | Δ below δ_LDC |
|---|---|---|---|
| 1/2 | 0.494792 | 0.492188 | 0.00260 |
| 1/4 | 0.745740 | 0.743662 | 0.00208 |
| 1/8 | 0.872127 | 0.870753 | 0.00137 |
| 1/16 | 0.935707 | 0.934865 | 0.00084 |

General form: δ* ≤ 1 − ρ − h₂(ρ)/(2(log₂q − 128)) — strictly below δ_LDC, same 1/log shape as Krachun–Kazanin.

**⚠ Attribution & verification caveats (critical):**
1. This has exactly the shape of the published Krachun–Kazanin result / Kambiré arXiv 2604.09724 (failure O(1/log) below capacity). **Very likely a rediscovery or close variant. MUST diff against their construction before any claim of novelty.** Their bound is stated as O(1/log n); ours reads in 1/log q via the budget — reconcile the two parameters.
2. Unverified details: exact recursion constant ℓ*; integrality of s/2^ℓ and t/2^ℓ at each level (choose s, t with enough 2-adic valuation — smooth n helps, but write it out); the o(1) in the exponent; whether the descended constraints' α-values are realizable by an admissible center u at every level (we get to CHOOSE u = pick any reference T₀ in the class and set α_j := e_j(T₀) — then the class sits in that fiber; verify no circularity).
3. If constants survive, the residual-value framing stands: Lemma A isolates the governing statistic, and the tower shows the obstruction is **cyclotomically forced** — relations exist over ℂ (Lam–Leung) and reduce mod every p. Smoothness itself pays the toll, independent of the prime.

---

## 8. Empirical findings (all exact, `reproduce.py`) `[FACT-C]`

Fields: BabyBear p = 2³¹−2²⁷+1 (2-adicity 27, generator 31), Goldilocks p = 2⁶⁴−2³²+1 (2-adicity 32, generator 7). Generators verified by checking g^{(p−1)/f} ≠ 1 for all prime factors f.

**A. Additive energy — exact cyclotomic rigidity.**
E⁺(μ_s) = 3s² − 3s **exactly** (= the Lam–Leung minimum for a negation-symmetric set: 2s²−s diagonal + s²−2s... total forced count 3s²−3s) for s = 64, 128, 256, 512, 1024, 2048 in BOTH fields (identical counts — char-0 forcing), and s = 4096 in Goldilocks.
- At s = 256…2048 the birthday heuristic predicts 2 … 8,738 accidental quadruples; the true excess is **ZERO**. Small 2-power subgroups are *rigid* — strictly fewer additive quadruples than a random symmetric set.
- **First deviation: BabyBear s = 4096**: excess exactly **294,912 = 72·s = 2¹⁵·3²** extra solutions (≈2.1× the birthday count s⁴/p ≈ 139,810). The exact factored form strongly suggests a structured family, not noise. UNEXPLAINED — see TODO.
- Random symmetric control (s=1024): E⁺ = 3,143,040 (BB) / 3,142,656 (GL) vs baseline 3,143,680 — consistent with noise.

**B. Small-weight vanishing sums.** Weight-3: **0** (both fields, s = 128, 256). Weight-4: **exactly C(s/2, 2)** = 2016 (s=128) / 8128 (s=256) — all are antipodal-pair unions; zero nontrivial. Matches Lam–Leung mod-p faithfulness at these scales.

**C. 3-subset fiber maxima.** Max fiber of e₁ over C(μ_s, 3): exactly **(s−2)/2** (63 at s=128, 127 at s=256, both fields), realized ONLY by the forced family {ζ, η, −η} ↦ ζ. No arithmetic accidents.

**D. Birthday test at the J=1 crux** (2×10⁶ sampled t-subset sums, BabyBear; uniform prediction 993 collision pairs):
| set | t | collisions | ratio |
|---|---|---|---|
| μ₁₂₈ | 64 | 955 | 0.961 |
| μ₁₂₈ | 32 | 977 | 0.984 |
| μ₂₅₆ | 64 | 986 | 0.993 |
| μ₆₄ | 32 | 942 | 0.948 |
| random 128-set | 64 | 991 | 0.998 |
| AP {1..128} | 64 | 2,684,326,911 | 2.7×10⁶ |
Subset sums of μ_s are ℓ²-indistinguishable from uniform (slightly BELOW uniform, consistent with rigidity); the test discriminates structure by 6+ orders of magnitude.

**E. Stirling anchors.** C(64,32) = 1,832,624,140,942,590,534 = 2^60.669 (asymptotic 2^{s/2}·2/√(πs) is 0.4% high at s=128); C(96,48) = 2^92.378; C(128,64) = 2^124.171; C(128,32) = 2^100.221. Budget thresholds at q=2¹⁹²: C(s, ρs) ≥ 2⁶⁴ first at **s = 68, 84, 128, 208** for ρ = 1/2, 1/4, 1/8, 1/16 (asymptote 64/h₂(ρ) = 64.0, 78.9, 117.7, 189.7). Smooth n has subgroups at every dyadic scale ⇒ critical sizes always exist in-domain.

---

## 9. Central insight of the session

**The annealed/quenched dichotomy recurs one level down, inside the arithmetic.**
- Top level (coding): E[Λ] (annealed) pins the typical radius at δ_LDC; worst-case Λ (quenched) is the open problem.
- Bottom level (arithmetic): subset-sum fibers of μ_s are uniform in ℓ² (birthday test, energy rigidity — empirically *better* than random), but exponentially over-concentrated in ℓ∞ on ONE forced fiber (antipodal tower: fiber over 0 is ≥ C(s/2, t/2) = 2^60.67 at s=128, t=64 — invisible to sampling, decisive for the adversary).
- Consequence: any proof of a lower bound on δ* must be an ℓ∞ (max-fiber) anticoncentration statement that *quotients out the cyclotomic tower* — ℓ² methods (energy, moments, character sums) structurally cannot suffice, and the tower shows the naive equidistribution conjecture is false as stated.
- Conjectured true picture: fibers = (explicit cyclotomically-forced term) + (random-like term C(s,t)/q^J up to poly factors); δ* = 1 − ρ − Θ(h₂(ρ)/log q) with the constant determined by the forced term (tower/KK-type constructions tight from below, matching upper bound `[OPEN]`).

---

## 10. Ranked open problems

1. **[OPEN] ℓ∞ fiber bounds modulo the tower.** For μ_s ⊂ F_p, s a 2-power, s ≤ p^{o(1)}: every fiber of (e₁,…,e_J) over C(μ_s, t) has size ≤ (explicit forced/tower term) + C(s,t)/q^J·2^{O(log q)}. Base case (J=1): subset-sum anticoncentration = mod-p dissociativity of 2-power roots of unity beyond antipodal pairs. Supported empirically at ℓ² and at weights ≤ 4; no known technique at s = p^{o(1)}. This is the crux of the entire problem.
2. **[OPEN] Reduction completeness.** Show extremal δ-clusters on smooth domains are coset-structured (Lemma A form) or bound non-coset t-clusters directly (quenched moments Σ_f Λ^t, t ~ n/log q). Only place Q(G)-type incidence inputs would be consumed.
3. **[OPEN] Exact δ*.** Is the tower/KK ceiling tight, i.e. δ* = 1−ρ−c(ρ,ε*)/log q with matching lower bound? Determine c. (Requires 1+2.)
4. **[OPEN] Lift to MCA / C^{≡m}** (actual prize condition). Partial machinery: Bordage 2025/2051; Gao–Cai–Xu–Kan 2025/870; barrier: Crites–Stewart Thm 2.
5. **[OPEN] Onset of arithmetic excess.** Explain BabyBear s=4096: exactly 72s extra quadruples (Jacobi-sum resonance with p−1 = 2²⁷·3·5?). Practical relevance: whether deployed primes have early-onset relations inside FRI folding ranges. Predict/verify onset scale per prime; Goldilocks clean through 4096.

## 11. Next-session TODO

- [ ] **[PENDING] Wolfram validation** — connector call was not approved this session; batches prepared: (i) 40-digit FindRoot re-solve of the δ_LDC table, (ii) independent μ_s reconstruction + energy/relation recounts via MultiplicativeOrder/PowerMod, (iii) binomial/threshold arithmetic.
- [x] **DONE — Diff Lemma B against Kambiré arXiv 2604.09724 + the Krachun–Kazanin sketch.** See §14 Addendum. Verdict: Lemma A = same template (independent rediscovery, confirms correctness); Lemma B general-J recursion = possible delta, pending check of BCHKS 2025/2055 Thm 7.1; their Linnik/faithfulness lemma is COMPLEMENTARY (spread) to my tower (concentration); real-prime regime not covered by their theorem — my empirics fill that hole.
- [ ] Write out Lemma B rigorously: ℓ* recursion, integrality, center realizability; recompute the ceiling table with exact constants.
- [ ] Fetch Arnon–Boneh–Fenzi ePrint 2026/680 and align notation (Λ(C^{≡m}, δ) definition — interleaving factor m changes constants; this session treated m=1).
- [ ] Extend empirics: energy at s = 8192, 16384 (memory-optimized) to map the excess-onset curve for BabyBear/Goldilocks/KoalaBear/Mersenne31-circle; explain 72s exactly (enumerate the 294,912 solutions, factor into orbits under the symmetry group of order 24·dihedral).
- [ ] Weight-5/6 vanishing sums via meet-in-middle (3+3), s = 128–512.
- [ ] Joint-fiber (e₁,e₂) statistics beyond pair-unions: does anything besides the tower concentrate?
- [ ] Verify Shkredov exponent 49/20 and latest improvements before citing in any write-up.
- [ ] Consider Lean formalization of Lemma A (prize encourages it; clean, finite, mechanizable statement; natural fit given existing TLA+ practice — but Lean, not TLA+, is the prize-relevant system).

## 12. Quick-reference constants

- h₂(ρ): 1.000000, 0.811278, 0.543564, 0.337290 (ρ = 1/2, 1/4, 1/8, 1/16)
- Entropy gap @ q=2¹⁹²: 0.005208, 0.004260, 0.002873, 0.001793
- Tower ceiling gap h₂(ρ)/128: 0.007813, 0.006338, 0.004247, 0.002635 `[SKETCH]`
- Johnson list bound: Λ(1−√ρ−η) ≈ 1/(2η√ρ); = 70.7 at ρ=1/2, η=0.01
- 128-bit budget shift of annealed threshold: ≈ 2.0×10⁻⁸ (n=2²⁴, q=2¹⁹²)
- BabyBear: p = 2,013,265,921 = 2²⁷·3·5 + 1, g = 31. Goldilocks: p = 18,446,744,069,414,584,321, p−1 = 2³²·3·5·17·257·65537, g = 7.
- E⁺(μ_s) trivial floor for symmetric sets: 3s²−3s. BabyBear s=4096 excess: 294,912 = 72s.
- Key eprints: 2026/680 (prize paper), 2025/2010 (DG), 2025/2046 (CS), 2025/2054 (GG), 2025/2055 (BCHKS), 2025/2051 (Bordage), 2025/870 (GCXK), arXiv 2604.09724 (Kambiré). proximityprize.org.

## 13. Files

- `proximity_prize_note.md` — the compact 2-page research note (earlier deliverable).
- `reproduce.py` — all session computations (theory numerics + exact arithmetic experiments; pure Python/NumPy/mpmath, no network; ≈3 min).
- This file — full session archive.

---

## 14. Addendum — Diff: Lemmas A/B vs Krachun–Kazanin / Kambiré (arXiv 2604.09724)

Source read in full: Kambiré, *Proximity Gaps Conjecture Fails Near Capacity over Prime Fields* (Apr 2026), fleshing out the Krachun–Kazanin sketch ("Failure of the proximity gap conjecture for RS code close to the capacity regime", Dec 2025, in communication with the EF; a fuller version "Failure of Proximity Gaps Close to Capacity" is by Krachun–Kazanin–Haböck). Kambiré notes the coding-theoretic part follows the same "multiplicative-subgroup and sumset template as Theorem 7.1 of BCHKS ePrint 2025/2055", and that S-two whitepaper Appendix A.5 builds a conjecture on it. `[FACT-L]`

### 14.1 Their construction (exact)
- Parameters: ρ = u/2^v; K = Θ(C/(ρ log(1/2ρ))) a 2-power; s = 2^α = K·log₂n; m = 2^{2^α/K − α}; n = sm; k = (r−2)m with r = ρs + 2; δ = 1 − r/s; **η = (1−ρ) − δ = 2/s = Θ(1/log n)**.
- H = ⟨ξ⟩ ⊂ D the order-s subgroup; cosets H_j = {a ∈ D : a^m = ξ_j}; identity ∏_j (X^m − ξ_j) = X^{rm} − (ξ_1+⋯+ξ_r)X^{(r−1)m} + R(X), deg R ≤ (r−2)m = k.
- Line L = {X^{rm} + λ·X^{(r−1)m}}: for every λ ∈ H^{(+r)} (set of DISTINCT r-sums of H), the point at −λ is δ-close to the code (agreement on rm = (1−δ)n points), while correlated agreement fails trivially (a common D′ of size rm > k would give a deg-≤k polynomial with rm roots).
- Arithmetic part: need |H^{(+r)}| ≥ n^C **distinct** sums. Achieved by choosing p ≡ 1 (mod n) in [4^s, 8^s] via a quantitative Linnik theorem (so p ≤ n^A, A = A(ρ,C)): p exceeding the norm bound makes mod-p reduction of r-sums **characteristic-zero faithful**, so distinctness follows from the Lam–Leung classification over ℂ. `[FACT-L]`

### 14.2 Point-by-point diff

| aspect | KK / Kambiré | this session (Lemmas A/B) |
|---|---|---|
| coset template ∏(X^m − ξ_j), center X^{rm}+tail | yes (= BCHKS Thm 7.1 template) | **identical** (Lemma A) — independent rediscovery, zero novelty, confirms correctness |
| critical subgroup scale | s = Θ(log n) | same scale identified independently; also swept all dyadic s |
| pinned coefficients above k | effectively J = 1 (leading normalized by the line; λ sweeps e₁) | general J = t − ρs via the squaring recursion (ℓ* = ⌊log₂J⌋+1 levels) |
| governing statistic | **SPREAD**: # distinct r-sums (|H^{(+r)}| large) | **CONCENTRATION**: # subsets with equal (e₁,…,e_J) (fibers large) |
| arithmetic input | char-0 faithfulness, unconditional only for p ≥ 4^s (norm bound), via **Linnik-selected primes** p ≡ 1 mod n, p ≤ n^A | forced antipodal relations (Lam–Leung), reduce mod **every** p — no field condition at all |
| asymptotic knob | p scales with n (p ~ n^A, poly-size field); failure count n^C vs poly soundness | prize regime: q fixed ≥ 2^{128+}, ε* = 2⁻¹²⁸ budget; budget-crossing at γ = h₂(ρ)/(2(log₂q−128)) |
| statement proven | proximity-gap (CA) failure at 1−ρ−Θ(1/log n) + "slightly stronger list-decoding lower bound" | list-size lower bound Λ(1−ρ−γ) ≥ 2^{h₂(ρ)(1/2γ)(1+o(1))} for all γ, every field |

**Both mechanisms are the two faces of the same cyclotomic coin** (Lam–Leung for 2-power roots of unity): only antipodal relations exist over ℂ ⇒ (a) perfect spread outside the forced classes (their lemma), and (b) exponential concentration exactly on the forced classes (the tower). Their Linnik trick buys (a) unconditionally by making p large enough to kill mod-p accidents; (b) needs no such trick because forced relations survive every reduction.

### 14.3 Novelty assessment (revised)
1. Lemma A: **not novel** — the KK/BCHKS-7.1 template. Good: independent convergence validates the reduction.
2. Lemma B at J=1 (single subset-sum fiber): almost certainly **= KK's "slightly stronger list-decoding lower bound"** remark.
3. Lemma B general-J squaring recursion (interpolating the full range γ ∈ [2/s, budget-crossing], i.e. cluster sizes 2^{h₂(ρ)/2γ} at every radius below capacity, uniformly in p): **possible residual delta — verify against BCHKS 2025/2055 Thm 7.1 and the KKH full paper before any claim.** Also check whether they state the list bound only at η = Θ(1/s) or for all η.
4. Prize-budget translation (δ* ≤ 1−ρ−h₂(ρ)/(2(log₂q−128)) with matching per-rate table): **useful packaging** for the ε*-formalized challenge; KK's asymptotics (p ~ n^A) don't directly speak to fixed q ≥ 2¹⁹².
5. Empirical program: **fills the hole their theorem leaves open.** Their faithfulness is provable only for p ≥ 4^s (⇒ s ≤ ~15 for BabyBear, s ≤ ~96 for q=2¹⁹²); deployed primes at s = Θ(log n) are OUTSIDE their window. My exact counts show BabyBear/Goldilocks are faithful (zero non-forced relations) up to s = 2048 — i.e. **faithfulness empirically extends ~130× beyond the norm-bound window**, with first failure (BabyBear s=4096, excess 72s) marking the true boundary. This is the natural conjecture to formalize: "real STARK primes are r-sum-faithful for all s ≤ s₀(p) ≫ log₄p", with the 4096 onset as the first data point.

### 14.4 Consequences for the open-problem ranking
- §10 item 1 sharpens: the ℓ∞ fiber conjecture should be stated as "fibers = forced-class term exactly + faithful remainder", where "faithful" is now KNOWN to be the right notion (it is what KK prove for Linnik primes and what the empirics show for real primes). The unresolved regime is precisely fixed-q, s ∈ [ω(1), n], beyond the norm-bound window.
- §10 item 3 update: the KK/tower ceiling and δ_LDC now differ by a constant factor in the 1/log term; determining which constant is tight is the sharpest form of the remaining question.
- New TODO: fetch BCHKS ePrint 2025/2055 (Thm 7.1 + surroundings), the KKH "Failure of Proximity Gaps Close to Capacity" full text, and S-two whitepaper Appendix A.5; check their exact list-size statements and conventions (they use deg ≤ k; prize uses deg < k — off-by-one, immaterial).

### 14.5 BCHKS ePrint 2025/2055 read in full (§1–4 + statements of §5–8) `[FACT-L]`

Fetched: Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, *On Proximity Gaps for Reed–Solomon Codes* (Nov 11, 2025). Resolves the remaining attribution questions and reframes several items:

**(a) "Admissibility" is now an exact citation.** BCHKS **Definition 1.11**: (q, a, b) is *admissible* if there is a multiplicative subgroup G ⊆ F_q*, |G| = b, such that for ℓ = b/2, |G^{(+ℓ)}| ≥ a (distinct ℓ-sums). **Conjecture 1.12**: for infinitely many primes q there exists b ≤ 10 log q with (q, q/10, b) admissible. This is verbatim the "subset sums of a size-log q subgroup cover a constant fraction of F_q" crux from §2/§4 of this archive. They note the best unconditional result (Glibichuk–Konyagin '07) gives only |G|^{Ω(log ℓ)} — "far short."

**(b) Unconditional admissible instances exist — via a DIFFERENT subgroup.** For Mersenne primes q = 2^p − 1: G = ⟨−2⟩ = {±1, ±2, …, ±2^{p−1}}, |G| = 2p ≈ 2log₂q; **binary expansions show every element of F_q is a sum of exactly p distinct elements of G**, so (q, q, 2log₂(q+1)) is admissible. Also proven: (M31⁴, M31⁴, 8·31) admissible — q ≈ 2¹²⁴, near practice. Key structural point: this is NOT the 2-power roots of unity μ_s but the order-2p subgroup generated by −2; the binary-expansion trick gives total sumset coverage directly. Conjecture 1.12 is thus weaker than infinitude of Mersenne primes.

**(c) Their Theorem 1.13** (conditional counterexample over prime fields): admissible (q,a,b), b even ⇒ for D = any subgroup ⊇ G, k = (1/2 − 2/b)n, δ = 1/2 + 2/b, there are f,g with ≥ a values z at Δ(f+zg, C) ≤ δ − 2/b yet Δ([f,g], C²) ≥ δ − 1/b. Lineage now fully resolved: **BCHKS Thm 1.13 (conditional on admissibility) → KK sketch (unconditional via Linnik-selected primes) → Kambiré (explicit constants).** All three are spread-side, effectively J=1.

**(d) My birthday test is literally their proposed experiment.** BCHKS §1.4.3: "For other specific q that are used in practical applications, it is sometimes possible to experimentally check admissibility of a tuple (q,a,b) either by brute force or **estimating collision probability of sums of random ℓ-tuples from a subgroup G of size b**." This is exactly §8D of this archive, already executed for BabyBear. Quantitatively: observed collision counts (955, 977, 986 vs uniform prediction 993, i.e. within 1.2–1.6σ of exactly-uniform) give Σπ_v² ≈ 1/p for the sum distribution π, hence by Cauchy–Schwarz support |μ₁₂₈^{(+64)}| ≈ p(1 − o(1)) ≫ q/10. **Empirical admissibility of (BabyBear, ~q, 128) with b = 128 ≤ 10 ln q ≈ 214** — direct, quantified evidence for Conjecture 1.12 at a deployed prime, at a b-scale where the norm-bound/Linnik technique says nothing. This is the sharpest deliverable-grade observation of the session.

**(e) Other results absorbed into the map:** Thm 1.6: n^τ-bounded proximity gaps conjecture false for ALL τ over char-2 fields (random F₂-subspace domains + subspace polynomials + second moment — the additive twin, now at full strength); they explicitly leave open τ=1 for prime fields / well-chosen char-2 domains. Thm 1.9: proximity gaps at the list-decoding radius with o(1) loss force a ≥ q/2n ⇒ soundness error ≥ 1/(2n) *independent of q* — a floor relevant to the prize's ε* framing; also the PG→list-decoding reduction (independently CS25). Positive: Johnson-radius correlated agreement now at a = O_η(n/η⁵) (leading constant 1/(48(1−δ)^{3/2})), down from BCIKS's n²/η⁷ — updates §2 item 2 of the ranking. Thm 1.17: DEEP-ALI/ETHSTARK attack at (1+γ_q)/2 with probability Ω(1/n) from bad list-decoding centers.

### 14.6 Final novelty assessment (supersedes 14.3)
1. Lemma A template: BCHKS Thm 1.13 / KK / Kambiré — rediscovery, confirms canonicity. No claim.
2. Spread side incl. J=1: fully theirs (conditional BCHKS → unconditional-for-Linnik-primes KK).
3. **Residual candidate deltas, in order of value:**
   - (i) **Empirical admissibility of deployed primes** (BabyBear b=128 birthday data + the exact rigidity counts + the s=4096 onset): executes BCHKS's own proposed experiment, at scales beyond both the norm-bound window and the Mersenne trick's reach. Concrete, checkable, immediately useful to the Conjecture 1.12 discussion.
   - (ii) Concentration-side general-J squaring tower (list bounds 2^{h₂(ρ)/2γ} at every γ, every p) — still unverified against KKH full text and BCHKS §5–7 proofs; treat as possible-but-modest until both are read.
   - (iii) Prize-budget translation table (fixed q ≥ 2¹⁹², ε* = 2⁻¹²⁸ crossing at γ = h₂(ρ)/(2(log₂q−128))).
4. Note for (i): the ⟨−2⟩ subgroup (order 2p) and μ_s (2-power order) are different objects with different arithmetic; the empirical program should cover both families per prime (⟨−2⟩ has no analogue in BabyBear/Goldilocks since 2 has large order there — check ord₂ mod each prime and identify the natural small-subgroup zoo).

### 14.7 Updated next-session TODO (delta over §11)
- [ ] Fetch KKH "Failure of Proximity Gaps Close to Capacity" full text (ResearchGate copy exists; find eprint) — settle 14.6.3(ii) definitively; check whether their list-decoding remark covers all γ or only η = Θ(1/s).
- [ ] Read BCHKS §5–7 proofs in full (the fetched text truncated at §4) — especially §7's exact Theorem 7.x numbering that Kambiré cites, and whether §6's structural Lemma 6.1 (many values at a random point) overlaps the fiber machinery.
- [ ] Turn 14.5(d) into a rigorous statement: confidence interval on |μ_s^{(+t)}| from collision counts via Cauchy–Schwarz + concentration (the estimator is support ≥ 1/Σπ̂²; quantify the estimator's variance); run at larger N and for b ∈ {64, 128, 256}, both BabyBear and (sampled) Goldilocks-quintic-relevant subgroups.
- [ ] Compute ord(2) and ord(−2) mod BabyBear/Goldilocks/KoalaBear; enumerate small-subgroup candidates analogous to ⟨−2⟩; test their sumset coverage (binary-expansion-style arguments may exist for special forms like 2³¹−2²⁷+1).
- [ ] Check whether BabyBear's s=4096 excess (72s) has a ⟨±2^j⟩-style structural explanation (p = 15·2²⁷+1: relations among 2-power-weighted roots?).

### 14.8 KKH ePrint 2026/782 read in full — final ground truth `[FACT-L]`

Krachun–Kazanin–Haböck, *Failure of proximity gaps close to capacity* (Princeton/Stanford/StarkWare; polished version of the EF draft, uploaded Jun 2026). Main theorem: for any τ ≥ 1, δ ∈ (0,1), β > max{τ+1, 12/5}, infinitely many n = 2^b and primes p ≡ 1 mod n, p = Θ(n^β), with (1) list size ℓ(δ*−η) ≥ 2^{c/η} = n^{τ−o(1)} at η = Θ(1/log n), and (2) the line version with a(δ*−2η) ≥ n^{τ−o(1)}. Constant c = ρ + ½H₂(2ρ) for δ ∈ [1/2, 1).

**Their Lemma 1 (the "new additive-combinatorics lemma") — exact statement:** G ≤ F_p*, |G| = s a 2-power; **if p > s^{s/2}**, then #{distinct r-sums of G} ≥ 2^r·C(s/2, r) for r ≤ s/2. Proof: sum-polynomials with signed support in exponents [0, s/2) (using −g^i = g^{s/2+i}); a mod-p collision forces p | Res(P−Q, Φ_s); the resultant is a product of φ(s) = s/2 values each ≤ 2r, so |Res| ≤ s^{s/2} < p forces Res = 0, and irreducibility of Φ_s with deg < φ(s) forces P = Q. Equivalently the Z[ζ_s] norm argument. **This is precisely the char-0-faithfulness / norm-bound mechanism diagnosed in §14.2 — spread side, provable only in the p > s^{s/2} window.** For poly-size p they use Thorner–Zaman 2024 (refined PNT in APs for smooth moduli, source of the 12/5) plus excluding the ≤ n^{2τ+o(1)} primes dividing pairwise resultants (their Lemma 2 / Remark 3). [Correction to §14.2's table: KKH use Thorner–Zaman, not Linnik; Kambiré's exposition used quantitative Linnik.]

**Their Remark 5 — SUPERSEDES the antipodal tower (§7 / Lemma B):** for the *list-size* lower bound, no additive combinatorics is needed at all. At center u₁ = x^{(r−1)m}, every (r−1)-subset S′ ⊆ G gives codeword x^{(r−1)m} − v_{S′}(x^m) (all sub-leading coefficients absorbed into the code), at distance exactly 1 − (r−1)/s, and **distinct subsets give distinct vanishing polynomials, hence distinct codewords: Λ ≥ C(s, r−1) ≈ 2^{s·H₂(ρ)} unconditionally, every prime, every smooth domain.** Choosing the subgroup scale s ≈ c/γ covers every distance-below-capacity γ = Θ(1/s), with count 2^{Θ(h₂(ρ)/γ)} — strictly dominating my tower's 2^{h₂(ρ)/2γ} (no factor-2 loss, no squaring recursion, no constraints). Post-mortem: pinning J symmetric functions at a fixed fine subgroup scale was the wrong move; descending to a coarser subgroup so that only the leading coefficient sits above the code degree makes the fiber question evaporate for the lower bound. **Lemma B is dead: dominated by KKH Remark 5.** (The tower survives only as a lower bound on the SIZE OF ONE FIBER of subset sums — an anticoncentration fact about μ_s, relevant to upper-bound proofs and to the faithfulness-onset empirics, not as a list-size construction.)

**Corrected prize-budget ceiling `[DERIV — convention caveats: exact 1/s vs 2/s offset, deg ≤ k vs < k, and the prize's C^{≡m} interleaving unchecked]`:** the unconditional count C(s, ρs+1) crosses the budget 2^{−128}q = 2^{64} (q = 2¹⁹²) at thresholds s ≈ 68, 84, 128, 208 (§8E); since smooth domains force s to be a 2-power dividing n, the operative scales are s = 128, 128, 128, 256, giving unconditional ceilings δ* ≤ 1 − ρ − 1/s:

| ρ | ceiling 1−ρ−1/s (s dyadic) | δ_LDC @2¹⁹² | below δ_LDC by |
|---|---|---|---|
| 1/2 | 0.49219 (s=128; note C(64,32)=2^60.67 just misses 2⁶⁴, so s=64 does NOT breach) | 0.49479 | 0.0026 |
| 1/4 | 0.74219 (s=128, C(128,32)=2^100.2) | 0.74574 | 0.0036 |
| 1/8 | 0.86719 (s=128, C(128,16)≈2^65.5, barely) | 0.87213 | 0.0049 |
| 1/16 | 0.93359 (s=256, C(256,16)≈2^82) | 0.93571 | 0.0021 |

The dyadic-scale quantization is itself interesting: at ρ = 1/2 and ρ = 1/8 the breach is decided by hair-thin binomial margins (2^{60.67} vs 2⁶⁴; 2^{65.5} vs 2⁶⁴) — the exact Stirling anchors from §8E are the deciding numbers.

**Other content absorbed:** Appendix A gives the generic list→line conversion via DEEP quotients u/(x−z), 1/(x−z) at a distinguishing point z (CS25/BCHKS technique; BCIKS Lemma via second moments of value distributions W_α — same ℓ² machinery again). They flag that their Theorem 1 affects practical IOP parameters "more significantly than suggested by Fenzi–Sanso" (ePrint 2025/2197, *Small-field hash-based SNARGs are less sound than conjectured*), with the detailed discussion in the **S-two whitepaper, Carmon et al., ePrint 2026/532** (its Appendix A.5 formalizes the up-to-information-theoretic-limit conjecture for prime fields, per Kambiré).

### 14.9 Closed-out novelty ledger (final)
- Lemma A: KKH §2.1 verbatim (π-projection, m-gap polynomials). Rediscovery.
- Lemma B tower: **dominated by KKH Remark 5**; retire as a construction; retain only as fiber-anticoncentration fact.
- Prize-budget ceiling with dyadic quantization (table above): straightforward corollary of KKH Remark 5 + exact binomials; check whether Arnon–Boneh–Fenzi 2026/680 or S-two 2026/532 App A.5 already state it before treating as new.
- **Remaining live item: the empirical program** — (a) admissibility/spread of deployed primes beyond the s^{s/2} window (their Lemma 1 gives NOTHING for BabyBear beyond s ≈ 15, Goldilocks beyond s ≈ 24; the birthday data covers s = 64–256 and the rigidity counts s ≤ 4096); (b) the faithfulness-onset boundary (BabyBear s = 4096, excess 72s) as the first measured failure point of the Lemma-1 conclusion at a real prime. Both remain uncovered by all four papers read.

### 14.10 Reading queue (priority order)
- [ ] Arnon–Boneh–Fenzi, ePrint 2026/680 (prize companion) — do they state the budget-quantized ceiling? what exactly is Λ(C^{≡m}, δ) and how does interleaving m shift the table?
- [ ] S-two whitepaper, ePrint 2026/532, Appendix A.5 — the formalized prime-field conjecture; align with §9's conjectured picture.
- [ ] Fenzi–Sanso, ePrint 2025/2197 — practical-soundness implications; KKH claim their impact is bigger.
- [ ] (ePrint fetches blocked from this environment's IP — use arXiv mirrors/search snippets, or fetch from Marios's side.)

---

## 15. The two-fluid theorem: E⁺(μ_s) = 3s²−3s + 24s·V₄, and the Poisson gas of vanishing 4-sums

*Physics-guided session segment. Outcome: one honest retraction, one exact identity, one empirically-verified universality law with a predictive onset formula.*

### 15.1 Retraction `[FACT — self-correction]`
The proposed "exact Jacobi-sum evaluation via Stickelberger/Gross–Koblitz" does NOT exist for μ_s: duality puts small subgroups on the wrong side. Characters cutting out μ_s have order (p−1)/s (the huge dual), and the Weil/Fermat point-count machinery with small-order (2-power) characters detects the *complementary* index-s subgroup (F_p*)^s, not μ_s. There is no small-character closed form; this is the same wall as Weil-triviality for small subgroups, seen from the dual side.

### 15.2 The exact identity `[FACT-C, derived and verified]`
Normalize x+y = z+w on μ_s⁴ by scaling: E⁺(μ_s) = s² + s·T with T = #{(u,v) ∈ (μ_s∖{−1})² : (1+u)/(1+v) ∈ μ_s}. Trivial families u=v and v=u⁻¹ give T_triv = 2s−3, hence the forced floor E⁺ = 3s²−3s (⟺ Lam–Leung over ℂ). Every accidental solution corresponds to a **projective nondegenerate vanishing 4-sum**: a 4-set {ζ₁,ζ₂,ζ₃,ζ₄} ⊂ μ_s with Σζᵢ = 0 mod p, no two summing to 0, counted up to μ_s-scaling. Each such 4-sum generates exactly 3 pairings × 2 × 2 × 2 orderings = **24** ordered (u,v) pairs:

**E⁺(μ_s) = 3s² − 3s + 24s·V₄(μ_s, p).**

Verified: every one of the 13 nonzero excesses across 11 primes is a multiple of 24, and direct enumeration of the 4-sums matches T_acc/24 exactly (BabyBear s=4096: V₄ = 3 = 72/24).

### 15.3 The Poisson law `[FACT-C empirically; conjecture as a general law]`
Heuristic: ~s⁴/p zero-sum 4-tuples, /24s per projective class ⇒ **V₄ ~ Poisson(λ), λ = s³/(24p)**; onset s₀(p) = Θ((24p)^{1/3}).
Tested at 44 (p, s) points across 11 NTT primes c·2^k+1 ∈ [2²⁷, 2³²] (5·2²⁵+1, 45·2²³+1, 7·2²⁶+1, 45·2²⁴+1, 73·2²⁴+1, 27·2²⁶+1, BabyBear, 63·2²⁵+1, KoalaBear, 3·2³⁰+1, 13·2²⁸+1), s ∈ {512, 1024, 2048, 4096}. Fit is excellent throughout, including all zeros: e.g. 5·2²⁵+1: observed packs (0,0,12,96) vs λ = (0.20, 1.60, 12.8, 102.4); the two largest primes show 0 packs at λ ≈ 4.9–5.3·(1/6 after /24 correction: λ_packs = 0.82–0.89, P(0) ≈ 0.42) — consistent. Monotone inheritance along the dyadic chain observed (27·2²⁶+1 keeps its s=1024 pack at s=2048). Extracted 4-sums are **generic**: exponent gcds = 1, mixed orders, no torsion/subfield structure — including the λ=0.025 early bird (a genuine fluctuation).

**Predictions:** s₀(BabyBear) ≈ 3643 (observed onset between 2048 and 4096 ✓, postdiction); **s₀(Goldilocks) ≈ (24p)^{1/3} ≈ 7.6×10⁶ ≈ 2^{22.9}: μ_s in Goldilocks should be Lam–Leung-exact at weight 4 through s = 2²², with first accidents at s = 2²³–2²⁴** — a falsifiable forecast (direct check needs a smarter-than-O(s²) 4-sum search; meet-in-middle on pair sums at 2²³ is ~10¹⁴ ops, out of session reach).

### 15.4 The weight hierarchy and what it says about admissibility `[DERIV, heuristic]`
The same normalization applies at every even weight m: forced (cyclotomic) count + (symmetry)·V_m, with V_m ~ Poisson(s^{m−1}/(c_m p)) ⇒ weight-m relations first appear at s ≈ p^{1/(m−1)}. Inverting at fixed s: relations of weight m exist only for **m ≳ 1 + log p/log s**. At the admissibility scale s ≈ log p this threshold is m* ≈ log p/log log p: all relations of weight below m* should be exactly the Lam–Leung-forced ones (faithfulness), while weights above m* have birthday-abundant but *generic* coincidences — which is precisely the split needed for admissibility: spread limited only by pigeonhole, concentration limited to the forced classes plus a structureless Poisson gas. This upgrades §9's conjectured picture to a quantitative two-fluid law: **condensate = cyclotomically forced, exactly; gas = Poisson at rate s^{m−1}/(c_m p), empirically universal.** In REM language: local Poisson level statistics (the Borgs–Chayes–Mertens local-REM phenomenon) verified for deterministic μ_s weights at the 4-point level, with the condensate playing the planted-configuration role.

### 15.5 Follow-ups
- [ ] Prove V₄'s expectation exactly: E over "random p ≡ 1 mod s" of V₄ via counting p | Res(Σζ-polynomials, Φ_s) — Chebotarev/density argument could make the Poisson RATE a theorem (fluctuations would remain conjectural). The resultants here are tiny (norm ≤ 4^{s/2}); density of prime divisors is computable.
- [ ] Weight-6 check: V₆ enumeration at s where s⁵/p crosses 1 (s ≈ p^{1/5} ≈ 73 for BabyBear: enumerate 6-sums at s = 64, 128 — feasible O(s³) meet-in-middle) — second data point for the hierarchy exponent.
- [ ] Goldilocks s = 2²³ forecast: design an O(s²)-memory-light birthday sampler for 4-sums specifically (sample pairs, collide pair-sums) to test the prediction statistically rather than exactly.
- [ ] Connect V_m rates to the Λ-budget: the gas contributes fibers of size O(1) each; only the condensate threatens the 2⁻¹²⁸ budget — sharpen §9 conjecture accordingly.

### 15.6 Weight-6 confirmation — the factorial hierarchy `[FACT-C]`
V₆ (projective, antipodal-free, no vanishing 3-subsums — none exist at these scales, asserted) vs λ₆ = s⁵/(720p):
BabyBear: (128, 256, 512) → V₆ = (0, 0, **24**) vs λ = (0.024, 0.76, **24.27**). KoalaBear: (0, 1, **23**) vs (0.022, 0.72, **22.94**). 5·2²⁵+1: (1, 7, **303**) vs (0.28, 9.1, **291.3**). Nine points, agreement within Poisson fluctuations everywhere.
**General law (empirical, two weights × 12 primes): V_m(μ_s, p) ~ Poisson(s^{m−1}/(m!·p)); the §15.2 constant 24 = 4!. Onset s_m(p) = (m!·p)^{1/(m−1)}.** Symmetry factor = m! orderings × s scalings, exactly as the projective-class heuristic predicts.
