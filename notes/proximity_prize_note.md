# Coset clusters, cyclotomic towers, and the Proximity Prize list-size window

*Working note, July 2026. Status per claim is marked: [FACT] = verified computation or published result; [SKETCH] = derivation in this note, constants unverified; [OPEN] = open problem.*

## 1. Problem and budget

For `C = RS[F_q, L, k]` on a smooth multiplicative domain `L` (|L| = n a 2-power, rate ρ = k/n ∈ {1/2, 1/4, 1/8, 1/16}), find the largest δ* with worst-case list size Λ(δ*) ≤ ε*·q, ε* = 2⁻¹²⁸ (Ethereum Proximity Prize, grand list-decoding challenge; Arnon–Boneh–Fenzi, ePrint 2026/680). Since Λ ≥ 1 always, the condition requires q > 2¹²⁸; reference point throughout: **q ≈ 2¹⁹², budget Λ < 2⁶⁴**.

State of the art after the Nov–Dec 2025 wave: δ* ≥ 1−√ρ − o(1) (Johnson / BCIKS correlated agreement); δ* ≤ H_q⁻¹(1−ρ) + o(1) by first-moment counterexamples (Diamond–Gruen 2025/2010; Crites–Stewart 2025/2046; BCHKS 2025/2055); and for certain prime-field families, failure already at O(1/log n) *below* capacity (Krachun–Kazanin, Dec 2025; Kambiré, arXiv 2604.09724). [FACT]

## 2. The entropy ceiling (numbers)

Gap asymptotics: (1−ρ) − δ_LDC = h₂(ρ)/log₂q + h₂(ρ)·log₂((1−ρ)/ρ)/(log₂q)² + O(log⁻³q). [FACT, verified numerically to 60 digits]

| ρ | Johnson 1−√ρ | δ_LDC @ q=2⁶⁴ | @ q=2¹²⁸ | @ q=2¹⁹² | 1−ρ | c(ρ)=h₂(ρ) |
|---|---|---|---|---|---|---|
| 1/2 | 0.292893 | 0.484386 | 0.492189 | 0.494792 | 0.5000 | 1.000000 |
| 1/4 | 0.500000 | 0.737012 | 0.743584 | 0.745740 | 0.7500 | 0.811278 |
| 1/8 | 0.646447 | 0.866125 | 0.870659 | 0.872127 | 0.8750 | 0.543564 |
| 1/16 | 0.750000 | 0.931893 | 0.934783 | 0.935707 | 0.9375 | 0.337290 |

The ε* = 2⁻¹²⁸ budget shifts the first-moment threshold by only (log₂q−128)/(n·log₂q) ≈ 2×10⁻⁸ at n = 2²⁴ — negligible against the h₂(ρ)/log₂q gap. [FACT]

## 3. Lemma A (coset clusters → symmetric-function fibers)

Let m | n, s = n/m, G = L^m (a coset of the order-s 2-power subgroup; take L a subgroup for simplicity so G is a group). For t ≤ s and J := t − ρs ≥ 1, pick target values α = (α₁,…,α_J) and the received word

u(x) = x^{tm} + Σ_{j=1..J} (−1)^j α_j x^{(t−j)m}.

For every t-subset T ⊆ G with e_j(T) = α_j (j = 1..J), the polynomial c_T = u − Π_{b∈T}(x^m − b) has degree ≤ k − m < k, hence is a codeword, and d(u, c_T) = n − tm exactly (the product vanishes on exactly t full cosets, tm distinct points of L). Distinct T give distinct codewords. Therefore

**Λ(1 − t/s) ≥ max_α #{ T ∈ C(G, t) : e₁(T)=α₁, …, e_J(T)=α_J }.** [SKETCH — elementary; degree/root bookkeeping verified above]

If the fibers were uniform (each constraint costing a factor q), the RHS ≈ C(s,t)/q^J, and the budget arithmetic lands exactly on δ_LDC: clusters go sub-budget precisely when t/s ≤ ρ + h₂(ρ)/log₂q + o(1/log q). So "equidistribution of subset symmetric functions over μ_s" ⟺ "coset clusters are consistent with the entropy ceiling." [SKETCH]

## 4. Lemma B (the antipodal tower): equidistribution is FALSE at ℓ∞

Since s is even, −1 ∈ G and G = μ_s is closed under negation. Restrict T to pair-unions T = ∪_i {b_i, −b_i}. Then Π(x^m−b)(x^m+b) = Π(x^{2m} − b_i²), so **all odd e_j(T) vanish identically and e_{2i}(T) = (−1)^i e_i(P)** where P = {b_i²} is a (t/2)-subset of μ_{s/2}. Choosing α_odd = 0, the J constraints on T descend to ⌊J/2⌋ constraints on P over the half-size subgroup. Iterating (squaring: μ_s → μ_{s/2}), after ℓ* = ⌊log₂J⌋ + 1 levels no constraints remain, giving the deterministic, q-independent fiber bound

**max_α fiber ≥ C(s/2^{ℓ*}, t/2^{ℓ*}), 2^{ℓ*} ∈ (J, 2J].**

Writing τ = t/s and γ = τ − ρ (so J = γs), the ground set at the bottom has size s/2^{ℓ*} ∈ [1/(2γ), 1/γ), hence

**Λ(1 − ρ − γ) ≥ 2^{h₂(ρ)·(1/2γ)·(1+o(1))}** for every smooth domain and every field. [SKETCH — recursion constant ℓ* and integrality of s/2^{ℓ*}, t/2^{ℓ*} need careful verification]

Budget arithmetic at q = 2¹⁹² (Λ < 2⁶⁴): breach when h₂(ρ)/(2γ) ≥ 64, i.e. γ ≤ h₂(ρ)/128 — which is *larger* than the entropy gap h₂(ρ)/192. If the constants survive scrutiny, this gives δ* ≤ 1 − ρ − h₂(ρ)/(2(log₂q − 128)), strictly below δ_LDC:

| ρ | δ_LDC @ 2¹⁹² | tower ceiling 1−ρ−h₂(ρ)/128 [SKETCH] | Δ below δ_LDC |
|---|---|---|---|
| 1/2 | 0.494792 | 0.492188 | 0.00260 |
| 1/4 | 0.745740 | 0.743662 | 0.00208 |
| 1/8 | 0.872127 | 0.870753 | 0.00137 |
| 1/16 | 0.935707 | 0.934865 | 0.00084 |

**Attribution caveat.** This has exactly the shape of Krachun–Kazanin's published result (failure of proximity gaps O(1/log) below capacity, prime-field families; see Kambiré, arXiv 2604.09724, for a fleshed-out proof). The tower above is very likely a rediscovery or close variant of their construction, obtained here independently through the coset-cluster reduction; before treating any part as new, diff it against their construction. What may still be of value: (i) the reduction in Lemma A cleanly isolates *which* arithmetic statistic governs the whole window, and (ii) the tower shows the obstruction is **cyclotomically forced** — the relations exist over ℂ (Lam–Leung: the only vanishing sums of 2-power roots of unity are antipodal pairings) and hence reduce mod every p. Smoothness itself, not any particular prime, pays the toll.

## 5. Empirical results (exact unless noted)

Subgroups μ_s of BabyBear (p = 2³¹−2²⁷+1, g = 31) and Goldilocks (p = 2⁶⁴−2³²+1, g = 7). [FACT]

**Additive energy.** E⁺(μ_s) = 3s² − 3s exactly — the cyclotomic minimum for a negation-symmetric set — for s = 64…2048 in *both* fields (identical counts, as characteristic-zero forcing predicts), and for s = 4096 in Goldilocks. First deviation: BabyBear s = 4096, excess exactly 294,912 = 72s new solutions (≈ 2.1× the birthday prediction s⁴/p ≈ 139,810). A random symmetric control set of size 1024 shows the same baseline. Notably, at s = 256…2048 the birthday heuristic predicts 2–8,738 accidental quadruples and the true count is **zero** — small 2-power subgroups are *rigid*, strictly better than random, until an onset scale.

**Small-weight relations.** Weight-3 vanishing sums: 0. Weight-4 vanishing subsets: exactly C(s/2, 2) (all antipodal-pair unions), both fields, s = 128, 256. Max fiber of e₁ over 3-subsets: exactly (s−2)/2, realized only by the forced family {ζ, η, −η} ↦ ζ.

**Birthday test at the J = 1 crux** (2×10⁶ samples of t-subset sums, BabyBear; uniform prediction 993 collisions): μ₁₂₈/t=64: 955; μ₁₂₈/t=32: 977; μ₂₅₆/t=64: 986; μ₆₄/t=32: 942. Random 128-set control: 991. AP {1..128} control: 2,684,326,911. **Conclusion:** the ℓ² (average/annealed) fiber statistic of subset sums is uniform to within a few percent, while the ℓ∞ (max/quenched) statistic is exponentially over-concentrated on the forced fiber (Lemma B: fiber over 0 is ≥ C(64,32) = 1,832,624,140,942,590,534 = 2^60.669 for s = 128, t = 64 — sampling can never see it). The annealed/quenched dichotomy of the moment method reappears one level down, inside the arithmetic.

**Stirling anchors.** C(s/2, s/4) ~ 2^{s/2}·2/√(πs) (0.4% high at s = 128); C(64,32) = 2^60.669, C(96,48) = 2^92.378, C(128,64) = 2^124.171. Budget thresholds at q = 2¹⁹²: unconstrained cluster C(s, ρs) crosses 2⁶⁴ at s = 68, 84, 128, 208 for ρ = 1/2, 1/4, 1/8, 1/16 (asymptote 64/h₂(ρ) = 64.0, 78.9, 117.7, 189.7).

## 6. What must now be proven (ranked)

1. **[OPEN] ℓ∞ fiber bounds modulo the cyclotomic tower.** Conjecture: for μ_s ⊂ F_p (p prime, s a 2-power, s ≤ p^{o(1)}), every fiber of (e₁,…,e_J) over t-subsets has size ≤ (tower term) + C(s,t)/q^J · 2^{O(log q)}. Empirics above support it at ℓ² and at weights ≤ 4; no known technique (Weil, BGK, Stepanov, energy) applies at s = p^{o(1)}.
2. **[OPEN] Reduction completeness.** Prove extremal δ-clusters on smooth domains are coset-structured (Lemma A configurations), or bound non-coset t-clusters directly — the quenched moment Σ_f Λ(f)^t at t ~ n/log q.
3. **[OPEN] Exact location of δ*.** Given 1–2: is δ* = 1−ρ−Θ(h₂(ρ)/log q) with the tower constant (i.e., the Krachun–Kazanin ceiling is tight), or does further structure push δ* toward Johnson? Determine the constant in Θ.
4. **[OPEN] Lift to MCA for C^{≡m}** (the actual prize condition); note Crites–Stewart Thm 2 makes this at least as hard as classical list-decoding capacity questions.
5. **[FACT, context] Onset of arithmetic excess.** Characterize the BabyBear s = 4096 phenomenon (72s extra quadruples); relevant to whether specific proof-system primes have early-onset relations inside the FRI folding range.

## Reproducibility

All computations: `reproduce.py` (pure Python/NumPy, no network). Runtime ≈ 3 min.
