# Worst-Case List Decoding of Reed–Solomon Codes over Smooth (Structured) Domains
## Working Notes — additive combinatorics, entropy machinery, constraint towers, and the divisor-floor theory

**Status:** consolidated research notes from an extended session (July 2026).
**Purpose:** self-contained record of all definitions, derivations, theorems, verified computations, heuristics, and open problems, so a future session can resume without re-derivation.

---

## 0. Setup and notation

- `RS[F,L,k]` = evaluations of polynomials of degree `< k` on `L ⊆ F`, `|L| = n`, `q = |F|`, rate `ρ = k/n`, MDS distance `δ_min = 1 − ρ + 1/n`, `d = n − k + 1`.
- `Λ(δ, f)` = number of codewords agreeing with received word `f` on ≥ `(1−δ)n` coordinates.
- `δ*` = largest δ with worst-case list polynomial in `n`. Known: `1 − √ρ = Johnson ≤ δ* ≤ 1 − ρ = capacity`; pinning it for **structured** L (multiplicative subgroups, smooth NTT domains) is open. For *generic/random* L, capacity is achieved (Brakensiek–Gopi–Makam 2023 generic RS over exponentially large fields; Guo–Zhang and Alrabiah–Guruswami–Tamo 2023 random puncturings over fields of size `O_ε(n)`).
- Entropies in **nats**: `h(x) = −x ln x − (1−x) ln(1−x)`; q-ary `H_q(x) = (x ln(q−1) + h(x)) / ln q`.
- `G = μ_s ⊂ F*` multiplicative subgroup of order `s`. When `s` is even, `−1 ∈ G` (unique involution of a cyclic group of even order) and `G` is a union of `s/2` antipodal pairs `{α, −α}`.
- `N_r(t)` = number of r-subsets `S ⊆ G` with `Σ S = t`.
- `T_d(r)` = number of r-subsets `S ⊆ G` with `e_1(S) = … = e_d(S) = 0` (elementary symmetric functions). Equivalently `p_1 = … = p_d = 0` (power sums, Newton, valid for `char > d`).
- Additive characters `ψ_c(x) = e^{2πi Tr(cx)/p}`; `Ĝ(c) = Σ_{α∈G} ψ_c(α)`.
- `E⁺(G) = #{(a,b,c,d) ∈ G⁴ : a+b = c+d}` (additive energy). `Q(G) = Σ_ℓ n_ℓ⁴` over affine lines, `n_ℓ = |ℓ ∩ (G×G)|` (collinear quadruples).
- `M_r = #{(S,S') : |S|=|S'|=r, ΣS = ΣS'}`.

---

## 1. Capacity radius and the Θ(1/log q) gap — CLOSED FORM

`δ_LDC = H_q^{-1}(1−ρ)`, the root of `φ(δ) = δ ln(q−1) + h(δ) = (1−ρ) ln q` (φ strictly increasing on `[0, 1−1/q]`).

**Exact rearrangement** with `ε = (1−ρ) − δ_LDC`, `R = 1−ρ`:

    ε · ln(q−1) = h(R − ε) + R·ln(1 − 1/q)

The `1/q` term is below every power of `1/ln q`. Bootstrapping the Taylor expansion of `h` at `R` (`h'(R) = ln(ρ/(1−ρ))`, `h''(R) = −1/(ρ(1−ρ))`):

    (1−ρ) − H_q^{-1}(1−ρ)
      = h(1−ρ)/ln q  −  h(1−ρ)·ln(ρ/(1−ρ))/ln²q  +  (h·h'² + ½h²h'')/ln³q  +  O(ln⁻⁴ q)

- Gap is `Θ(1/log q)` in both directions (since `h(1−ρ) > 0`).
- **At ρ = 1/2:** second-order term vanishes; `ε = ln2/ln q − 2ln²2/ln³q + O(ln⁻⁴q)`. So `gap × ln q → ln 2` (user's conjecture confirmed) with third-order coefficient `−2 ln²2 = −0.960906…`.

**Numerics (50-digit Newton):** ρ=1/2: `ε·ln q` = 0.6737 (q=2¹⁰), 0.69190 (2⁴⁰), 0.69307 (2¹⁶⁰) → ln2 = 0.693147; `(ε − ln2/L)L³` → −0.9607 (2¹⁶⁰) vs −0.960906. ρ=0.3: limit `h(0.7) = 0.610864`; second coefficient `−h(0.7)ln(3/7) = +0.517584` (measured 0.5134 at 2¹⁶⁰, converging at rate 1/L).

---

## 2. Subset sums of antipodal subgroups

### 2.1 Character filter (exact)

    N_r(t) = (1/q) Σ_{c∈F} ψ_c(−t) · [z^r] Π_{α∈G} (1 + z ψ_c(α))

**Antipodal factorization:** ψ_c(−α) = conj(ψ_c(α)), so the product pairs into
`Π_{j=1}^{s/2} (1 + 2cos θ_j z + z²)`, θ_j = 2π Tr(c α_j)/p — a polynomial with **real** coefficients `c_r(ψ)`. Consequences: every character contributes a real number; `N_r(t) = N_r(−t)`; `t = 0` is a symmetry fixed point.

### 2.2 Distinct subset sums: 3^{s/2} is a criterion, not an identity

Pair j contributes `{−α_j, 0, +α_j}` (0 twice: empty or full pair — total multiplicity `4^{s/2} = 2^s` checks out). Sum set = image of `ε ↦ Σ ε_j α_j`, `ε ∈ {−1,0,1}^{s/2}`.

- `#Σ(G) ≤ 3^{s/2}`, with **equality iff** the half-set `{α_1,…,α_{s/2}}` admits no relation `Σ c_j α_j = 0` with `c ∈ {−2,…,2}^{s/2} \ {0}` (**{−2..2}-dissociativity** — the same condition needed for the E⁺ closed form).
- Necessary: `3^{s/2} ≤ q`. Fails for small fields (F₅: G = {1,2,3,4}, nine formal sums collapse to five).

### 2.3 N_r(t) in the two regimes

**Dissociated regime** (closed form): each `t` has a unique ε-representation with `m(t)` nonzeros;
`N_r(t) = C(s/2 − m, (r−m)/2)` for `r ≡ m (mod 2)`, else 0. In particular `N_r(0) = C(s/2, r/2)` (even r), 0 (odd r).

**Equidistributed regime** (`2^s ≫ q`): main term `C(s,r)/q`; Parseval (rigorous):
`Σ_t (N_r(t) − C(s,r)/q)² = M_r − C(s,r)²/q`. Pointwise asymptotics are bounds-only (Li–Wan-type equidistribution inputs). Bias at 0: because `c_r(ψ)` are real, `N_r(0) − C(s,r)/q` is `O(C(s/2, ⌊r/2⌋))` in magnitude; sign/constant is **instance-dependent** (correction issued mid-session: the naive parity-alternation of the sign does NOT hold universally — F₂₅₇/μ₆₄ gave +200 at r=4 and −421 at r=5, but F₉₇/μ₃₂ gave +72 at r=8 and −123 at r=16).

**Verified data.** F₂₅₇, μ₈ = {1,4,16,64,193,241,253,256}: exactly 81 = 3⁴ distinct sums; `N_r(0)` = (1,0,4,0,6,0,4,0,1) = C(4, r/2). F₂₅₇, μ₆₄: sums cover all 257 residues; `N_4(0) = 2672` vs typical mean 2471.5 (sd 17.4; +11.5σ; C(32,2) = 496 is the order); `N_5(0) = 29248` vs mean 29669 (−9σ deficit).

### 2.4 Deep-hole connection (Li–Wan / Cheng–Murray mechanism)

Center `u = eval_G(x^{k+d})`: codeword `p` (deg < k) agrees on an S with |S| = k+d iff
`x^{k+d} − p(x) = Π_{α∈S}(x−α)`, and matching the absent coefficients of `x^{k+d−1..k}` forces
`e_1(S) = … = e_d(S) = 0`. **So the critical-distance list at these centers is exactly `T_d(k+d)`.** For d=1 with shift family `u_t = eval(x^{k+1} − t x^k)`: `Λ_crit(t) = N_{k+1}(t)`. Covering-radius fact: `eval(x^k)` is a deep hole at distance `n−k` with exactly `C(n,k)` codewords at that distance.

---

## 3. Additive energy, collinear quadruples, second-moment control

### 3.1 E⁺(G)

Identity: `E⁺ = (1/q) Σ_c Ĝ(c)⁴ = s⁴/q + (1/q)Σ_{c≠0} Ĝ(c)⁴`, all terms ≥ 0 for antipodal G (Ĝ real).

- **Dissociated antipodal closed form:** `E⁺(G) = 3s² − 3s` exactly (multiset coincidences `2s²−s` + both-sides-zero `s²−2s`; dissociativity excludes everything else). Verified: E⁺(μ₈ ⊂ F₂₅₇) = 168 = 3·64−24.
- **Large subgroups:** Gauss-sum bound `max_{c≠0}|Ĝ(c)| ≤ √q` + Parseval ⇒ `E⁺ ≤ s⁴/q + qs`, so `E⁺ = (s⁴/q)(1 + O(q²/s³))` for `s ≫ q^{2/3}`. Verified: μ₆₄ ⊂ F₂₅₇ (s = q^0.75): E⁺ = 69696 vs s⁴/q = 65281; max|Ĝ| = 10.1 < 16.03 = √q.
- **s ≤ q^{2/3} (bounds only):** Heath-Brown–Konyagin (Stepanov method): `|G ± G| ≫ s^{3/2}` for s = O(p^{2/3}), i.e. `E⁺ ≪ s^{5/2}`; Vyugin–Shkredov: `|G ± G| ≫ s^{5/3}/log^{1/2}s` for s ≪ p^{1/2}; Schoen–Shkredov + Shkredov medium-size papers push the energy exponent to ≈ 2.44–2.46 up to logs (exact current best exponent NOT pinned down this session — verify against Shkredov "On exponential sums over multiplicative subgroups of medium size", FFA 30 (2014), and Schoen–Shkredov QJM 63 (2012) before citing). Lower bound: `E⁺ ≥ 3s² − 3s` always (antipodal). Conjecture: `E⁺ = s^{2+o(1)} + s⁴/q`.
- Pseudorandomness ratio: `κ₊(G) := q·E⁺(G)/s⁴ ≥ 1`. Measured: 1.068 (s=64, q=257), 10.54 (s=8, q=257). Dissociated regime: `κ₊ ≈ 3q/s²`.

### 3.2 Q(G) (collinear quadruples)

- **Forced rich lines:** verticals, horizontals, and through-origin lines with slope in G (since G/G = G): 3s lines with n_ℓ = s ⇒ `Q ≥ 3s⁵`. Cauchy–Schwarz over ≤ q²+q lines with `Σ n_ℓ(n_ℓ−1) = s²(s²−1)` ⇒ `Q ≫ s⁸/q²`.
- **Upper bound** (s ≲ p^{3/4}): all other lines have `n_ℓ = |G ∩ λ^{-1}(G−μ)| ≤ 4s^{2/3}` (Garcia–Voloch / HB–K, Stepanov tolerates the dilate) ⇒ `Q ≤ 3s⁵ + 16 s^{16/3}(1+o(1))`. Sandwich pinches at `s = q^{3/4}` where `s⁸/q² = s^{16/3}`.
- Conjecture: `Q(G) = Θ(s⁵ + s⁸/q²)`. Ratio `κ_Q := q²Q/s⁸ ≫ 1 + q²/s³`.

### 3.3 Second-moment control at structured centers

Over the shift family `u_t` (d=1): `E_t[Λ] = C(s,k+1)/q`, `E_t[Λ²] = M_{k+1}/q`, Paley–Zygmund ratio `= C(s,k+1)²/(q M_{k+1})`. At the pair level (`r=2`): `M_2 = E⁺/4 + O(s²)` so **PZ ratio = s⁴/(qE⁺)·(1+O(1/s)) = 1/κ₊ exactly** — E⁺ IS the second-moment inflation. General r: `M_r ≥ max(C(s,r)²/q, C(s,r), N_r(0)²)`; with `C(s,r) ≤ (r+1)C(s/2,r/2)²` (Vandermonde + log-concavity), divergence when `q ≳ C(s/2, r/2)` — the dissociativity frontier again. Projective/Möbius-type centers → κ_Q instead. (r=2 statement exact; general r is an upper-control template with center-dependent constants.)

---

## 4. Moments of Λ for uniformly random centers

- **First moment (exact):** `E[Λ(δ)] = q^{k−n}·Vol_q(δ,n)`, `Vol_q = Σ_{i≤δn} C(n,i)(q−1)^i`; exponent `ρ − 1 + H_q(δ)`; crosses 1 at **δ_LDC** (the Part-1 radius). Verified n=256, k=128, q=257 (L = F*): crossing at m* = 98 errors (δ = 0.3828) vs δ_LDC = 0.3805 (nδ = 97.4; offset = polynomial volume factor); series prediction 0.11929 vs true gap 0.11945; q-ary Johnson 0.2959; capacity 0.5.
- **Second moment (exact finite sum):** `E[Λ²] = E[Λ] + q^{k−n} Σ_{w≥d} A_w Σ_{u,a,b} C(n−w,u)(q−1)^u C(w,a)C(w−a,b)(q−2)^{w−a−b} [u+w−a ≤ δn][u+w−b ≤ δn]` with MDS weight enumerator `A_w = C(n,w) Σ_{j=0}^{w−d} (−1)^j C(w,j)(q^{w−d+1−j} − 1)` (random-like spectrum truncated below d).
- **Variational scan** (ρ=1/2, q=257, δ ∈ {0.30, 0.35, δ_LDC, 0.42}): max pair exponent = 2× single exponent to within 7×10⁻⁵, attained at the independent-pair distance `ω* = 2δ − δ²q/(q−1)` (0.509/0.576/0.615/0.661 measured vs 0.510/0.577/0.616/0.663 predicted), always above δ_min. Large-q analytic degeneracy: pair exponent = `2(ρ+δ−1)` independent of ω on [δ_min, 2δ].
- **Conclusion:** `E[Λ²] = E[Λ]²(1+o(1)) + E[Λ]` ⇒ for uniform centers **annealed = quenched = δ_LDC**; no PZ collapse anywhere (MDS truncation only deletes clustered mass, never the optimizer). **All annealed/quenched divergence is center-driven (worst-case)** — quantified by κ₊, κ_Q, and (later) the tower/divisor floors.

---

## 5. Dissociativity over real NTT domains: exact algebraic criterion

### 5.1 Cyclotomic Z-basis criterion (s = 2^m)

Half-set reps `α_j = z^j`, j < s/2 (z generates μ_s; z^{s/2} = −1). These map to `1, ω, …, ω^{s/2−1}` — a **Z-basis of Z[ζ_s]** (Φ_s = x^{s/2}+1). Hence no relations over C at all; a relation mod p (`c ∈ {−2..2}^{s/2}`) forces `p | N(ξ)`, `ξ = Σ c_j ω^j ≠ 0`, `0 < |N(ξ)| ≤ s^{s/2}`. Conversely `p | N(ξ)` ⇒ relation for some (hence, by Galois, for the set G itself) labeling. **For each fixed s the failing-prime set is finite and exactly computable.**

### 5.2 Computed results (all cross-validated by direct DP + norm enumeration)

| prime | s | verdict |
|---|---|---|
| 3329 (Kyber) | 8 | dissociated (81 sums) |
| 7681 | 16 | **FAILS** (relation within first 7 pairs; 2041 sums) |
| 12289 (Falcon) | 16 | **FAILS** (6305/6561 sums — passes counting bound, killed by algebra) |
| 40961, 65537 | 16 | dissociated (smallest "good" NTT primes at s=16) |
| 998244353 | 32 | **FAILS** (relation within first 13 pairs) |
| 2⁶⁴−2³²+1 (Goldilocks) | 16 | automatically good (above the finite bad set) |
| 2⁶⁴−2³²+1 | 32 | heuristically good (p ≫ 5¹⁶); direct check infeasible — UNVERIFIED |

**Complete s=16 bad set:** enumerated all 5⁸−1 = 390,624 coefficient vectors, exact norms (max 614,656 ≪ 16⁸ — float rounding certified), ~500 bad primes, **largest = 463,249**. Theorem-grade: every p ≡ 1 (mod 16) with p > 463,249 is dissociated at s=16, so the closed forms `N_r(t)`, `|Σ| = 3⁸`, `E⁺ = 720` hold verbatim.

**Threshold law:** bad set terminates at ≈ 1.2·5⁸ — the true dissociativity threshold is `p ≳ 5^{s/2}` (relation-counting), NOT `3^{s/2}` (image-counting). The window `(3^{s/2}, 5^{s/2}]` is dense with failures. At s=32 essentially all p ≲ 5¹⁶ ≈ 1.5·10¹¹ are expected bad (998244353 confirmed).

**Explicit certificate** (p = 998244353, z = 3^{(p−1)/32}):
`−z⁰ + 2z¹ + z² − z³ − z⁴ + z⁵ + 2z⁶ − 2z⁸ + 2z⁹ − 2z¹⁰ + 2z¹¹ − 2z¹² ≡ 0 (mod p)`.

---

## 6. The constraint tower, orbit quantization, and exact deep counts

### 6.1 2-adic tower theorem (rigorous)

For S a union of antipodal pairs with squares `B ⊆ G² = μ_{s/2}`: `Π(x−α) = Π(x²−β_i)`, so all odd `e_j(S) ≡ 0` and `e_{2i}(S) = (−1)^i e_i(B)`. Pair-union stratum of `T_d(r)` **equals** `P_d(r) := T^{G²}_{⌊d/2⌋}(r/2)`. Unrolled:

    T_d(r) ≥ C(s/2^L, r/2^L),   L = ⌈log₂(d+1)⌉,   2^L | r.

Geometric decay (annealed, factor q per constraint) vs doubly-logarithmic decay (structured).

### 6.2 Orbit-quantization theorem (rigorous)

Constraints `p_i = 0` are invariant under `S ↦ cS` (`p_i(cS) = c^i p_i(S)`). For `s = 2^m`, μ_s is a cyclic 2-group ⇒ every nontrivial subgroup contains −1 ⇒ any solution with nontrivial stabilizer is a pair-union. Hence:

    T_d(r) = P_d(r) + s · #(free orbits),    and    s | T_d(r) for odd r.

**Verified with zero exceptions:** all 20 (r,d) cells over F₉₇/μ₃₂ have (T−P)/32 ∈ Z exactly; T₁(7)=34752, T₂(9)=2912 ≡ 0 mod 32; every F₁₉₃/μ₆₄ cell divisible by 64.

### 6.3 The annealed count is an ORBIT count (verified-heuristic law)

Free orbits ≈ Poisson with mean `C(s,r)q^{−d}/s`. Data (F₉₇/μ₃₂): 3334 vs 3388.6; 38 vs 34.9; 2009 vs 1996.4; 21 vs 20.6; 771 vs 749.9; 4 vs 2.2; and **0 whenever the mean ≲ 0.4** (exhaustion at (8,3), (6,3), (4,2), (4,3)). The codeword count moves in quanta of s on a deterministic structured floor — the PZ fluctuation unit at these centers is one orbit (s codewords), an inflation invisible to the uniform-center analysis, complementary to κ₊.

### 6.4 Exact deep-tower data (F₉₇, μ₃₂, full enumeration of C(32,8))

    d:        1       2     3   4  5  6  7
    T_d(8):   108508  1260  44  4  4  4  4
    P_d(8):   1820    44    44  4  4  4  4
    annealed: 1.1e5   1118  11.5 0.119 …

- Exhaustion at d=3 (T = P = 44: 100% pair-unions despite annealed 11.5 — explained by orbit quantization: 11.5 < 32 = one orbit).
- Deep solutions locked at **4 = exactly the four cosets c·μ₈**, verified by set equality. Witness: `Π_{α∈cμ_r}(x−α) = x^r − c^r` (all e₁..e_{r−1} vanish); codeword = the **constant** c^r. Power maps are r-to-1 constant on cosets over smooth domains: maximal level sets = extremal agreement patterns.
- Superposition where both survive: T₃(16) = 870 ≈ 659 (annealed) + 198 (P) + 21·32-consistency.
- **Certified annealed/quenched divergences:** (r,d) = (8,4): T ≥ 4 vs annealed 0.119; (16,5): T ≥ 6 vs 0.070 — structured centers provably retain codewords where average centers have empty lists.
- Also computed: T₃(6) = 0 vs annealed ≈ 1 (constraints annihilate odd-pair strata — divergence is two-sided).

### 6.5 Capacity-scale synthesis

Divergence onset at `d* ln q ≈ (1 − 2^{−L}) n h(ρ)` — the same Θ(1/log q) scale as the capacity gap. At that scale `s/2^L ≈ ln q/h(ρ)` so the tower floor is `q^{Θ(1)}` — **polynomial**. The tower family (i) invalidates the annealed proxy pointwise strictly inside the covering radius, (ii) saturates to polynomial size exactly at the capacity radius — consistent with δ* = 1−ρ−ε even for structured L, (iii) is the family any proof must survive.

---

## 7. The divisor-floor theory (general s) — final form

### 7.1 General stratum identity (rigorous)

For any `t | gcd(s,r)`: μ_t-coset-unions in μ_s ↔ (r/t)-subsets γ of μ_{s/t} bijectively (via c ↦ c^t), and `Π_{α∈cμ_t}(x−α) = x^t − c^t` kills every `e_j` with `t ∤ j` for free, reducing `e_{tm}(S) = ±e_m(γ)`. Hence the stratum `{Stab(S) ⊇ μ_t}` **equals** `T^{μ_{s/t}}_{⌊d/t⌋}(r/t)` — unconstrained whenever `t > d`. (Prime-ℓ strata are free through depth d = ℓ−1; μ₃-cosets have geometric sum 0 AND e₂ = 0 automatically.)

### 7.2 Divisor-floor theorem (rigorous)

    T_d(r) ≥ C(s/D, r/D),   D = D(d) := min{ t : t | gcd(s,r), t > d }

with the trivial ceiling `T_d(r) = 0` for `d ≥ r` (e_r = Πα ≠ 0). Möbius inversion over the divisor lattice gives exact strata with orbit sizes s/t; free part divisible by s. **The invariant is the divisor lattice of s; antipodality was the special case t = 2.**

### 7.3 Verified data (F₁₀₃₆₉, 10368 = 2⁷·3⁴; all exact enumeration)

μ₂₄, r=12 vs μ₁₆, r=8:

    d :        1     2    3    4-5   6-7   8
    T(μ24,12): 1420  88   24   6     2     2      floors: 924, 70, 20, 6, 2, 2   (D = 2,3,4,6,12,12)
    T(μ16,8):  70    6    6    2(4-7)      0      floors: 70, 6, 6, 2, 2, 2, 2, — (exact at EVERY d)

- Floor dominant everywhere; exact once annealed and constrained sub-strata die. μ₁₆ exact at all depths incl. d=1 (annealed 1.24 → 0 free orbits, mean 0.08).
- Deep solutions = the two cosets of μ₁₂ in μ₂₄ / of μ₈ in μ₁₆ — verified set equality (constant codewords).
- Möbius audit at (24,12,d=1): exact strata 64 (μ₃) + 18 (μ₄) + 4 (μ₆) + 2 (μ₁₂) + free 432 = 18·24. At (24,12,d=2): free = 0, T = 88 **fully structured** (64 pure-μ₃ = 8 orbits of 8, 18 pure-μ₄ = 3 orbits of 6, 4 pure-μ₆, 2 pure-μ₁₂).
- **μ₉ ⊂ F₁₀₃₆₉ (no −1 at all):** T_d(3) = (3,3,0,0,…), T_d(6) = (3,3,0,0,…) — the three μ₃-cosets (verified) carry the divergence with zero antipodal structure.

### 7.4 Smoothness verdict

Same field, same depth: **d=2: 88 (μ₂₄) vs 6 (μ₁₆); d=3: 24 vs 6** — a 15× worst-case floor from a 1.5× domain, driven by the constraint-free μ₃ stratum. Divisor density of s directly controls worst-case list floors: **mixed-radix domains (2^a3^b, worse with more primes) are strictly worse than pure 2^a domains of comparable size at every depth where a smoother divisor beats the binary one. Pure power-of-two evaluation sets are the least bad smooth domains.**

Capacity-scale (heuristic arithmetic): for maximally smooth s, `D(d*) = d*(1+o(1))` at `d* ≈ s·h(ρ)/ln q`, giving floor `exp((s/D)h(ρ)) ≈ q^{1+o(1)}` — a **linear-in-q, n-independent worst-case list floor pinned exactly at the capacity radius**; binary domains oscillate through `q^{Θ(1)}` with exponent breathing between divisor gaps `2^{⌈log₂⌉}`.

---

## 8. Rigor ledger

**Proven (this session, self-contained):**
- Part-1 gap series with explicit coefficients; Θ(1/log q); ρ=1/2 limits.
- Character filter, antipodal real factorization, 3^{s/2} iff-criterion, dissociated closed forms for N_r(t).
- E⁺ identities; E⁺ = 3s²−3s (dissociated); E⁺ ~ s⁴/q (s ≫ q^{2/3}); κ₊ = PZ⁻¹ at r=2.
- Q(G) sandwich c(s⁵ + s⁸/q²) ≤ Q ≤ 3s⁵ + 16s^{16/3} (s ≲ p^{3/4}).
- Exact moment formulas + MDS enumerator; annealed crossing = δ_LDC; large-q pair-exponent degeneracy.
- Cyclotomic norm criterion; finiteness of bad-prime sets; Z-basis non-relation over C.
- 2-adic tower; general divisor stratum identity; divisor floor; d ≥ r ceiling; orbit quantization (modulus s; stratified moduli s/t); constant-codeword/coset witnesses.

**Verified-exact computationally, unproven in general:**
- Free-orbit vanishing ("exhaustion"): T_d(r) = structured total whenever annealed/s ≪ 1 (observed in every tested cell; Poisson-orbit heuristic). **This is the single missing lemma.**
- Floor = dominant/exact deep counts across fields; complete s=16 bad-prime list (rounding certified, but norms computed in float — re-derivable exactly if ever contested).

**Heuristic:**
- Poisson law for free orbits with mean annealed/s; 5^{s/2} dissociativity threshold; N_r(0) bias magnitude Θ(C(s/2,⌊r/2⌋)) with instance-dependent sign; q^{1+o(1)} capacity-scale floor for maximally smooth s; Goldilocks-at-s=32 goodness; conjectures E⁺ = s^{2+o(1)} + s⁴/q and Q = Θ(s⁵ + s⁸/q²).

**Literature to re-verify before citing precisely:** best current E⁺(G) exponent below 5/2 (Shkredov FFA 2014 / Schoen–Shkredov QJM 2012 — ~2.44–2.46 up to logs, exact value not pinned); exact field-size statements in BGM / Guo–Zhang / AGT.

---

## 9. Open problems & next directions (priority order)

1. **Free-orbit vanishing lemma.** Prove: no free-μ_s-orbit solutions to `e_1=…=e_d=0` when `q ≫ C(s,r)^{1/d}`-scale. Well-posed for a Stepanov-style argument **after quotienting by the μ_s-action** (the orbit structure was built for exactly this). Would upgrade the entire quenched list at monomial centers to closed form: `T_d(r) = Σ_t Möbius strata` exactly.
2. **Extremality of monomial centers.** Is the divisor floor the true worst case over smooth domains? Equivalent to: can any center beat `C(s/D(d), r/D(d))` at depth d? A proof of δ* = 1−ρ−ε for structured L must dominate this quantity; a counterexample would inflate it. Candidate generalization: centers = evaluations of sparse binomials/trinomials x^{k+d} + c x^{k+d'} (constraints become inhomogeneous subset-sum systems — the strata analysis extends).
3. **Mixed-radix with larger primes.** μ₅-cosets are free through d=4 (`Σ = e₂ = e₃ = e₄ = 0` automatic). Test s = 2^a·5^b and 30-smooth domains; predict floors `C(s/5, r/5)` at d ≤ 4. One script away with the existing enum/DP tooling.
4. **Second moment at tower centers with energies.** Combine §3.3 (κ₊, M_r) with §6–7 strata: compute `M_r` restricted to the constrained fibers; does E⁺ of the *quotient tower levels* control the free-orbit fluctuations?
5. **s=32 bad-prime structure.** 5¹⁶ enumeration infeasible; but LLL on the lattice of relations mod p (dimension 16, target vectors in {−2..2}) can *search* for relations for specific primes (e.g., certify or break Goldilocks at s=32).
6. **Constrained-bias refinement of Part 2.** N_r under joint (e₁,…,e_d) as a d-dimensional equidistribution problem: the tower says the singular series localizes on the divisor strata — formalize as a circle-method-over-F_q statement.
7. **Pin the Shkredov exponent; settle Q(G) conjecture** (the s = q^{3/4} pinch suggests interpolating incidence bounds).
8. **Tie to the BGM/AGT random-puncturing framework:** their genericity arguments fail exactly on the divisor-stratum loci; can one quantify how much random puncturing of a smooth domain is needed to destroy the floors? (Puncturing one point per μ_D-coset kills the D-stratum — a concrete derandomization question.)

---

## 10. Reproducibility notes (methods used; all runnable in a plain Python/numpy sandbox)

- **H_q inversion / series:** 50-digit Newton on `φ(δ) = δln(q−1)+h(δ)`; series checked via `(gap − c₁/L)·L^k` convergence tables.
- **Subset-sum / constrained counts, exact:** DP over residue tuples. `T[r][p₁,…,p_d] → T[r+1]` by `np.roll` with shift `(a, a² mod p, …, a^d mod p)`, descending r. Feasible: d=1,2 any p ≤ ~10⁴; d=3 for p ≤ ~200 (memory (r+1)·p³·8B). Counts fit int64 (≤ C(64,32)).
- **Exact deep counts:** chunked `itertools.combinations` + vectorized power sums mod p (verified against DP where both apply). C(32,8) = 10.5M ≈ 1 min; C(24,12) = 2.7M trivial.
- **Dissociativity certification:** iterative set-growth `S ← S ∪ (S+α) ∪ (S−α)` with early-exit when |S| < 3^k (int32 for p < 2³⁰); certifies or locates the failing pair index.
- **Bad-prime enumeration (s=16):** evaluate ξ at the 8 primitive 16th roots (complex), |Π| rounded to exact integer norms (max 614,656 — rounding certified), trial-divide by primes ≤ 7·10⁴, cofactor ≤ one prime since 65537² > 16⁸; keep p ≡ 1 mod 16.
- **Energy / Ĝ:** direct O(s²) convolution for E⁺; direct character sums for max|Ĝ|.
- **Pair-exponent scan (Part 4):** grid over (ω, μ, α=β) of `2ρ−2+H_q(ω)+(1−ω)B(μ/(1−ω))+ωT(α/ω,β/ω)` with B = (q−1)-ary block entropy, T = trinomial-(q−2) block entropy; constraints ω ≥ δ_min+1/n, agreement inequalities; compare to 2(ρ−1+H_q(δ)).
- **Stratum/Möbius audit:** A_t computed by enumeration on μ_{s/t} with ⌊d/t⌋ constraints; exact strata via Möbius on the divisor lattice; free part = T − Σ, checked ≡ 0 mod s.
- **Fields used:** 97 (μ₃₂ tower), 193 (μ₆₄ cross-check), 257 (Parts 2–4), 10369 = 2⁷·3⁴+1-adjacent (supports μ₉, μ₁₂, μ₁₆, μ₂₄, μ₄₈ simultaneously — the workhorse for mixed radix).

---

## 11. One-paragraph summary (for fast reload)

For RS codes on smooth multiplicative domains, the average-case story is closed: annealed = quenched = `H_q^{-1}(1−ρ)`, sitting `h(1−ρ)/ln q` below capacity (→ ln2/ln q at rate ½). All worst-case divergence is center-driven and is governed by the **divisor lattice of s**: for each divisor `t > d` of `gcd(s,r)`, μ_t-coset unions satisfy the first d symmetric-function constraints for free, giving a rigorous list floor `C(s/D, r/D)` with `D = min divisor > d` at the monomial centers `eval(x^{k+d})`, whose critical lists are exactly `T_d(k+d)`; solutions are quantized into μ_s-orbits on top of this floor (free orbits ≈ Poisson(annealed/s), rigorously divisible by s), the deepest survivors are subgroup cosets = constant codewords, dense divisors (mixed radix) strictly enlarge the floors (88 vs 6 measured at matched size/depth), and the floors saturate to `q^{Θ(1)}` exactly at the capacity radius — so smooth domains stress but do not (yet) refute δ* = capacity. The single missing lemma is free-orbit vanishing (Stepanov after quotienting by μ_s); the single missing structural question is extremality of monomial centers. Dissociativity (needed for all small-s closed forms) has an exact cyclotomic-norm criterion with finite bad sets: threshold `p ≳ 5^{s/2}`, complete s=16 bad list ending at 463,249; note Falcon's 12289 and 998244353 genuinely fail.
