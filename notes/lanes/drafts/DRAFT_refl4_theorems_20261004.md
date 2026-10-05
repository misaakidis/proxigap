# (Refl) at level 4 — the theorem map, the relation lattice, and the structural mechanism (lane Θ)

*2026-10-04, lane proxigap-0b (sections Θ0–Θ9). Written beside the main draft `DRAFT_refl4_20261002.md` (§§1–97), the Lucas note
`DRAFT_refl4_lucas_20261004.md` (L0–L13) and the Galois note `DRAFT_refl4_galois_20261004.md` (Γ0–Γ12); it writes to none of them.
Brief: identify the known theorems that bear on the core problem, work in the most general mechanism, extend every subcase by
induction, and take the limit at the prime as a series. **Symbolic only; nothing here is computed; no census.** Tags `[P] [T] [M] [C] [D] [X]`.
**The prize is not proved.***


> ## Handoff (2026-10-05, end of the theorems lane's session; refreshed after Θ40) — read this first
>
> **Chain.** (Core₂) ⟺ no admissible configuration is a zero of `Φ_{n_1}` at `2`-power torsion ⟺ (Θ2–Θ3) no admissible relation lattice with its character is a vanishing datum.
> **The content law (Θ26).** With `ε = 1 + i`, `v(ε) = n/2`: `v(G''(P_k)) = (n/2)s_ε + m^*`, `s_ε` the `ε`-content of the quarter-fold of `G''` along the `4`-torsion small lattice `(Λ, χ)`,
> `m^* < n/2`; nonvanishing ⟺ `s_ε < ∞`, no sporadic branch; `s_ε` depends on `(Λ, χ)` only (finitely many); Hodge bound by exposed faces (Θ26.3, Θ28); merge additivity `v = 8 + v(rest)`;
> couple chord law (Θ26.5). **The base case `n_1 = 5` is proved** (main draft §4), so the slicing induction Θ5.2 is unconditional at seven: property S (Θ29).
> **The shadow (Θ33–Θ37, proved, every `n_1`).** `G'' ≡ i·S \pmod 2`, `S = Σ_iσ_i∂_{y_i}(A·Q_T)`, `A = e_3e_{n_1−1} − e_2e_{n_1}`, `Q_T = e_1e_{n_1−1} − e_{n_1}` (top Pell blocks); the content is never `1`
> (either `v < n/2` or `v ≥ n`); `−iG'' ≡ S + 2R \pmod{2ε}` with `R` explicit (Θ37); `S = e_{n_1}^2T` with `T` an `𝔽_2`-rational function whose poles are at odd-order roots of unity (Θ35).
> **Rigidity results (uniform in `n_1`).** Rank-one two-point lattices (root relations, couples, deeper collisions) have content `0` (Θ34); the collapse law: `v ≥ n` forces all but at most
> three points into even collision blocks, or a root-blocked collapsed configuration (Θ39); deep families are the blocks' chord contents times a bounded-degree polynomial in `≤ 3` free
> points (Θ40). **The pattern (Θ38):** `Φ = (1+τ)(FQ_1) − (τ−1)F·(τ−1)Q_1`; `τ − 1` acts on weights by `i^w − 1`, so the `ε`-digits are the `(τ−1)`-adic (Galois-derivative) expansion, and
> the digits are rotation derivatives `D_σ^m/m!` of Pell block products; the target law is the Łojasiewicz form `(Ł)`: valuation = chord valuations of the collision blocks + bounded remainder.
> **What remains:** (1) the root-blocked collapsed configurations (≥ 2 root relations or odd-cyclotomic curves, Θ35); (2) the deep families with `n' ≤ 3` not covered by Θ14.7 — the digit
> ladder of Θ37 on the block polynomial of Θ40 (carries between ≤ 3 free representatives and the blocks). Earlier residues (face-blocked lattices, thin branch) are subsumed by these two.
> **Not done, deliberately:** no computation was run in this lane (user's instruction). **The prize is not proved.**

---

## Θ0. The core problem in one sentence, and the intuition `[P]`

Fix the odd number `n_1 ≥ 5` of unpaired reflection pairs. The **universal certificate** `Φ = Φ_{n_1} ∈ ℤ[i][σ_1^{±1}, …, σ_{n_1}^{±1}]` is
`G = Q_2\,τQ_1 + τQ_2\,Q_1 + 2(n_1−1)\,Q_1\,τQ_1` with `y_i = σ_i + σ_i^{−1}`, `τ: σ_i ↦ iσ_i`, `Q_1 = e_1a + b`, `Q_2 = e_3a + e_2b`, `(a, b)` the Pell
vector of `∏_i(Y − y_i) = Y a(Y^2) + b(Y^2)` at `Y^2 = 2` (main draft §3, §5; Lucas L0–L2; normalisation of `lucas_ladder.py`). A **configuration**
at horizon `n = 2^M` is `k ∈ K_n := \{k ∈ (ℤ/2n)^{n_1} : k_i ≡ 1 \pmod 4\}`, **admissible** iff `k_i ≢ k_l \pmod n` for `i ≠ l` (distinct Klein
classes; `k_i + k_l ≡ 2 \pmod 4` makes `k_i ≡ −k_l` impossible). With `P_k := (ζ^{k_i})_i`, `ζ = ζ_{2n}`:

> **(Core₂)**  `Φ_{n_1}(P_k) ≠ 0` for every admissible `k` at every horizon `n ≥ 32`.

*Intuition.* `Φ(P_k) = Σ_{α ∈ 𝒜} Φ_α ζ^{α·k}` is a sum of roots of unity of `2`-power order with **fixed** integer coefficients and **moving**
exponents. At `2`-power order the only vanishing sums are antipodal pairs (Lucas L10.1), so a certificate is an **antipodal matching of the
monomials of `Φ`** by the exponent map `α ↦ α·k`. Two monomials can only be matched if their exponents collide, and a collision is a
**linear relation among the positions `k_i` with small integer coefficients** (the difference `α − α'` of two exponent vectors of `Φ`). So:
a configuration whose positions satisfy no small linear relation cannot be a certificate (Θ3); one that satisfies a few lies on a
**structured family** — a torsion coset of the torus cut out by its own relations — on which `Φ` must vanish identically, and the family is the
same at every horizon (Θ4); one that satisfies a full set of relations is pinned to a **bounded horizon** (Θ4). The whole problem is therefore the
classification of the structured families of one fixed polynomial — and the conjecture is that the only ones are the **merge families**
(antipodal pairs, `Φ_{n_1}(…, y, −y) = −(y^2−2)^2Φ_{n_1−2}`, down to `Φ_3 ≡ 0`), which admissibility forbids (Θ5). The `2`-adic machinery of the
three lanes is the same statement read digit by digit: a relation at the horizon is an exact collision, a relation one fold down is a collision of
the fold, and the content `s(k)` counts how many folds down the configuration is structured (Θ6–Θ7).

---

## Θ1. The theorem map `[P]` (standard results) / `[D]` (their fit)

| known result | what it says here | gives | does not give |
|---|---|---|---|
| **Conway–Jones / Mann / Lenstra** (vanishing sums of roots of unity) | at conductor `2^{M+1}` every vanishing sum is antipodally balanced: Lucas L10.1 is the `p = 2` case (`Σ(p−2) = 0`) | the matching theorem L10.2, the reduced imbalance vector L11 | nothing about *which* matchings a fixed `Φ` admits |
| **Lang–Laurent** (Manin–Mumford for `𝔾_m^N`; Laurent 1984, proofs via Galois descent `P ↦ P^ℓ`) | torsion points of `X = \{Φ = 0\}` lie in finitely many torsion cosets of subtori inside `X`; the `2`-power descent is the fold | finiteness of the structured families per `n_1` (§93, L9.3); the fold law is its Frobenius congruence `Φ(P)^2 ≡ Φ^{(2)}(P^2) \pmod 2` | the list of the cosets, and any bound |
| **Schinzel** (cyclotomic factors of `F(x^{k_1}, …, x^{k_N})`), **Filaseta–Granville–Schinzel 2008**, **Dvornicich–Zannier 2007** | the dual statement: the `k` for which `f_k(t) := Φ(t^{k_1}, …, t^{k_{n_1}})` has a cyclotomic factor lie in finitely many sublattice cosets computable from the support of `Φ`; FGS is an algorithm | the finite "pattern types" of L10.3 are these cosets; the recursion "impose one small relation, restrict, recurse" is their algorithm specialised to `2`-power order (Θ4) | a proof that the list is the merge list |
| **Beukers–Smyth 2002** (curves), **Aliev–Smyth 2012** (hypersurfaces) | isolated torsion points have order bounded in the degree | the shape of Θ4(ii); their bounds are Bézout-type and (corpus `L.effective_manin_mumford_for_the_prize`, Martinez) hopeless at the prize's ambient dimension | — ; Θ4 gives an elementary order bound for `2`-power torsion that needs no Bézout |
| **Minkowski / Hadamard** (geometry of numbers) | the relation lattice `Λ_k` has index `n`; small vectors in it are rare for large `n`, and `n` divides the index of any full-rank sublattice of small vectors | the counting inequalities of Θ3, the order bound of Θ4 | — |
| **Kummer / Lucas / Legendre** (carries) | digits of `\binom{e}{j}`; the fold law `(1+x)^{2m} ≡ 1 + 2x^m + x^{2m} \pmod 4` | the digit ladder (§66–§69), the Boolean order | the second digit at a non-colliding fold |
| **Hensel / Newton polygon / Krasner** | `w_0` zeros in the disc; near roots live in ramified extensions | the zero accounting (L7–L9), §62–§63 | `e_n = 0` |
| **Galois (cyclic `(ℤ/2n)^×`), Hilbert 90, normal basis** | the deck group `D_M`, isotypic components, `G'' = 2\cos(2π/n)·Z`, `Z ∈ ℚ(\cos 4π/n)` | Γ0–Γ2, L12–L13, §89, §97 | an inequality on `Z` (Γ7) |
| **Chebotarev / Stickelberger** | which primes can divide `Z`: the completely split ones `p ≡ ±1 \pmod{n/2}` dominate | L12.3, §70 | characteristic `0` |
| **Jensen / Mahler / Lawton; product formula** | `\log|N(G'')| = Σ_a \log|G''(P^a)| ≈ n·m(f_k) → n·m(Φ)`; `2^{v_π} ∣ N` | L6, §97.5 (= Θ6): `s ≤ \log_2 \max|σ(Z)|` for every non-certificate | nonvanishing |
| **Bilu equidistribution** | Galois orbits of torsion points equidistribute on the subtorus they generate | the orbit `\{P^a\}` is the odd coset `P⟨P^2⟩` of the cyclic group on the monomial curve `T_k` (Θ2.4) | nothing: `T_k` moves with `k`, and `f_k` has degree `≈ 4dn ≫ n` |
| **Weil / Bourgain–Glibichuk–Konyagin** | equidistribution of `Φ` on `μ_{2n}^{n_1} ⊂ 𝔽_q^{×n_1}` | the generic count at the prime (Θ7.2) | uniformity in `n_1` (L12.6) |

The honest summary: every finiteness statement is known, every *identification* is open, and the identification is the algebra of one
polynomial's monomial support (Θ4–Θ5), not a `2`-adic estimate.

---

## Θ2. The relation lattice: the matching theorem in lattice form `[P]`

**Θ2.1 Support, degree, homogeneity.** Let `𝒜 := \{α : Φ_α ≠ 0\} ⊂ ℤ^{n_1}` and `d := \max_{α ∈ 𝒜, i}|α_i|`.
(i) **`d ≤ 4`.** `(a, b)` are multilinear in `y` (each Pell step `(a,b) ↦ (b − ηa, 2a − ηb)` multiplies by one `y_j`), so `Q_1, Q_2` have degree `≤ 2`
in each `y_i`, hence `≤ 2` in each `σ_i`; `τQ_1, τQ_2` likewise (`z_i = i(σ_i − σ_i^{−1})`); `G` is bilinear, so `≤ 4`.
(ii) **`τΦ = −Φ`, hence `Σ_iα_i ≡ 2 \pmod 4` for every `α ∈ 𝒜`.** Under `τ`, `(y, z) ↦ (z, −y)`; `Q_1, Q_2` are odd in `y` (`a ↦ a`, `b ↦ −b` under
`y ↦ −y`), so `Q_j ↦ τQ_j ↦ −Q_j` and `G ↦ −G`. Since `τ` multiplies `σ^α` by `i^{Σα_i}`, every monomial has `i^{Σα} = −1`. (This is "every
exponent of `G''` is `2 \bmod 4`" of §63.1/§96.3 for all `n_1` at once.) Likewise `ι: σ ↦ σ^{−1}` gives `Φ_{−α} = −Φ_α`.
(iii) Every difference `γ = α − α'` (`α, α' ∈ 𝒜`) lies in the **box** `B := [−2d, 2d]^{n_1}` and has `Σ_iγ_i ≡ 0 \pmod 4`.

**Θ2.2 The relation lattice and its sign.** For `k ∈ K_n` put
> `Λ_k := \{γ ∈ ℤ^{n_1} : γ·k ≡ 0 \pmod n\}`, `χ_k : Λ_k → \{±1\}`, `χ_k(γ) := (−1)^{(γ·k)/n}`.
`Λ_k ⊇ nℤ^{n_1}` has index exactly `n` (the `k_i` are odd, so `γ ↦ γ·k \bmod n` is onto), and `χ_k` is a character. Since `(α − α')·k ≡ 0 \pmod n`
means `ζ^{α·k} = χ_k(α−α')ζ^{α'·k}`, the matching theorem reads:
> **`Φ(P_k) = Σ_{[α] ∈ 𝒜/Λ_k} \Big(Σ_{α' ∈ [α]} Φ_{α'}\,χ_k(α' − α)\Big)\,ζ^{α·k}`, with the `ζ^{α·k}` of distinct classes linearly independent over `ℚ`**
(they are, up to sign, distinct elements of the basis `\{ζ^r\}_{0 ≤ r < n}` of `ℚ(ζ_{2n})`). Hence **`Φ(P_k) = 0` iff every twisted class sum vanishes.**
This is L10.2 with the two relations `∼`, `⊥` replaced by one lattice and one character.

**Θ2.3 The small lattice.** Let `Λ_k^{sm} := ⟨Λ_k ∩ B⟩` (the sublattice generated by the relations with coefficients in the box) and
`j(k) := \operatorname{rank} Λ_k^{sm}` — the **depth** of the configuration. Two monomials are in the same class iff `α − α' ∈ Λ_k ∩ B ⊂ Λ_k^{sm}`, and
conversely `Λ_k^{sm} ⊂ Λ_k`; so **the classes of `𝒜` modulo `Λ_k` are the classes modulo `Λ_k^{sm}`, and the twisted class sums depend only on the finite
datum `(Λ_k^{sm}, χ_k|_{Λ_k^{sm}})`.** The set of such data (a lattice generated by vectors of `B`, with a character) is finite and independent of `n`: these
are the "pattern types" of L10.3, and Schinzel's sublattice cosets.

**Θ2.4 The Galois orbit is the odd coset.** For `a` odd, `P_k^a = P_k·(P_k^2)^{(a−1)/2}`, so the Galois orbit of `P_k` is `P_k⟨P_k^2⟩`, the odd half of the
cyclic group `⟨P_k⟩ = T_k[2n]` on the monomial curve `T_k = \{(t^{k_i})_i\}`; `f_k(t) = Φ|_{T_k}` and `(Core₂)` is `t^n + 1 ∤ f_k`. The orbit is where
the norm lives (Θ6); it never leaves the curve, which is why equidistribution gives nothing (Θ1).

---

## Θ3. The base case and its extension: relation-free configurations, and the strata `[P]`

**Θ3.1 Relation-free theorem** `[P]`. *If `Λ_k ∩ (𝒜 − 𝒜) = \{0\}` — no two monomials of `Φ` collide or are antipodal under `k` — then `Φ(P_k) ≠ 0`,
and the reduced imbalance vector of L11 is a signed copy of the coefficient vector of `Φ`: every `D_r` is a single `±Φ_α` or `0`.* Proof: every class is a
singleton with no antipodal partner, and `Φ_α ≠ 0` on `𝒜`. ∎ Consequently the content is `s(k) = 0` (the content of `G''` is `1`: its shadow is nonzero), so
`v(G''(ζ)) < n` — the relation-free configurations are inside the shallow regime of L7.1, with the shallowness now read off `k` and the support of `Φ`
alone. *(Answer to the 2-adic lane's question (i): yes — in the `t`-basis every reduced coefficient is one coefficient of `Φ`; in the Chebyshev basis of
§97 the coefficients of `P_k` are the Dirichlet partial sums of those, and `(Core₂)` is then literally "`Φ ≢ 0`".)*

**Θ3.2 How rare a relation is** `[P]` (Minkowski-type count). Fix `γ ∈ B ∖ \{0\}` with `Σγ_i ≡ 0 \pmod 4`, write `k_i = 1 + 4κ_i`, `κ ∈ (ℤ/\tfrac n2)^{n_1}`,
`Σγ_i = 4s`. Then `γ·k ≡ 0 \pmod n ⟺ γ·κ ≡ −s \pmod{n/4}`, and the map `κ ↦ γ·κ \bmod n/4` has image `g'·ℤ/(n/4)` with `g' = \gcd(γ_1, …, γ_{n_1}, n/4) ≤ 2d`
and fibres of size `|K_n|·4g'/n`. Hence
> **`\#\{k ∈ K_n : γ ∈ Λ_k\} ≤ |K_n|·\dfrac{8d}{n}`,  and  `\#\{k ∈ K_n : Λ_k ∩ (𝒜−𝒜) ≠ \{0\}\} ≤ |K_n|·\dfrac{4d\,|(𝒜−𝒜)∖0|}{n} ≤ |K_n|·\dfrac{4d\,((4d+1)^{n_1}−1)}{n}`.**
So the relation-free configurations are a positive fraction of `K_n` as soon as `n > 4d\,|(𝒜−𝒜)∖0|`; with the crude box in place of the true difference set
this threshold is `≈ 16·17^7 ≈ 2^{32.6}` for `n_1 = 7`, i.e. **the horizon `64` of every census is deep inside the structured regime** (each configuration
there carries on the order of `|𝒜−𝒜|/n` small relations — this is why near-certificates exist at `64` and why no census there sees the generic regime), and
**the prize horizon `n ≈ 2^{31}` sits at the crossover**: how much of `K_n` is trivially safe there is decided by the true size of `𝒜 − 𝒜`, a property of the
support of `Φ_7` (not computed here; see Θ9).

**Θ3.3 The strata and their geometric decay** `[P]` (the induction to all depths). For `j ≥ 1`, `j(k) ≥ j` needs `j` linearly independent vectors
`γ^{(1)}, …, γ^{(j)} ∈ Λ_k ∩ B`. For a fixed independent `j`-tuple, the map `κ ↦ (γ^{(i)}·κ)_i \bmod n/4` has image containing `D·(ℤ/\tfrac n4)^j`, `D` the
gcd of the `j × j` minors, so its fibres have size `≤ |K_n|·(4D/n)^j ≤ |K_n|·(8d\sqrt j/n)^j` (Hadamard). With at most `|B|^j` tuples,
> **`\#\{k : j(k) ≥ j\} ≤ |K_n|·ρ_n^{\,j}`, `ρ_n := 8d\sqrt{n_1}\,|B|/n`:** the depth strata decay geometrically, uniformly in the horizon.
This is the "extend the subcase to infinity" of the brief: the base case (`j = 0`, Θ3.1) is the whole of `K_n` up to a geometric tail, and the tail is where
the problem lives.

**Θ3.4 On a stratum the problem is the same problem in fewer variables** `[P]`. For `k` of depth `j` with datum `(Λ, χ)`, let `𝕋_{Λ,χ} := \{σ : σ^γ = χ(γ)\ ∀γ ∈ Λ\}`,
a torsion coset of a subtorus of dimension `n_1 − j`, and `Φ_{Λ,χ} := Φ|_{𝕋_{Λ,χ}}`, whose monomials are the classes and whose coefficients are the twisted
class sums. Then `P_k ∈ 𝕋_{Λ,χ}`, `Φ(P_k) = Φ_{Λ,χ}(P_k)`, and **`P_k` is relation-free for `Φ_{Λ,χ}`** (its remaining relations are not in the box, by
definition of `Λ^{sm}`; the class structure modulo `Λ_k` and modulo `Λ` coincide by Θ2.3). Hence, by Θ3.1 applied on the coset torus:
> **`Φ(P_k) = 0 ⟺ Φ_{Λ,χ} ≡ 0`, i.e. `𝕋_{Λ,χ} ⊂ X`.**
*(Answer to the 2-adic lane's question (ii): yes, the recursion "impose a small relation, restrict" terminates in one step once all small relations are
imposed at once, and the only two outcomes are a relation-free restriction with `Φ_{Λ,χ} ≢ 0` — no certificate — or a torsion coset inside `X`. The merge
cosets are the known cosets of the second kind; the theorem to prove is that there is no other kind meeting the admissible locus (Θ5). No `2`-adics enter.)*

---

## Θ4. The dichotomy: structured family or bounded horizon `[P]`

**Θ4.1 Admissibility in lattice terms** `[P]`. `k` is admissible iff `e_l − e_i ∉ Λ_k` for all `i ≠ l`; since `e_l − e_i ∈ B`, iff **`e_l − e_i ∉ Λ_k^{sm}`**. (A
relation `e_l − e_i` with `χ = +1` is a coincidence `σ_l = σ_i`, with `χ = −1` an antipodal pair `σ_l = −σ_i`; both are the same Klein class.)

**Θ4.2 The dichotomy** `[P]`. Let `k` be an admissible certificate at horizon `n`. Then one of:
> **(a)** `j(k) < n_1`: `P_k` lies on the **positive-dimensional** torsion coset `𝕋_{Λ_k^{sm}, χ_k} ⊂ X` (Θ3.4), a structured family cut out by relations with
> coefficients in `B`, containing no `e_l − e_i` (Θ4.1); the family is independent of `n` and meets the admissible locus at every horizon from its conductor on.
> **(b)** `j(k) = n_1`: `Λ_k^{sm}` has full rank, so `[ℤ^{n_1} : Λ_k^{sm}]` is finite and, because `Λ_k^{sm} ⊂ Λ_k` and `[ℤ^{n_1} : Λ_k] = n`,
> **`n \mid [ℤ^{n_1} : Λ_k^{sm}] = \gcd(\text{maximal minors of a generating matrix}) ≤ (2d)^{n_1}\,n_1^{n_1/2}`.**
*Proof of (b).* The index of a lattice is multiplicative in a chain, and the index of a full-rank lattice generated by vectors with entries `≤ 2d` is the gcd
of its maximal minors, each bounded by Hadamard. ∎ *This is an elementary effective Lang–Laurent for `2`-power torsion: the isolated torsion zeros of `Φ_{n_1}`
have order at most `2(2d)^{n_1}n_1^{n_1/2}`, with no Bézout, no height, no `2`-adics.* For `n_1 = 7`, `d = 4` the crude value is `8^7·7^{3.5} ≈ 2^{30.8}`; the
true index of a lattice of small relations (entries mostly `0, ±1`) is far smaller, and the merge lattice (disjoint `e_l − e_i`) has index `2^{(n_1−3)/2}`,
conductor `8`. So **at every horizon beyond the index bound, every certificate is on a structured family**, and the families are finitely many (Lang–Laurent,
or directly: finitely many data `(Λ, χ)` with generators in `B`).

**Θ4.3 What a census can and cannot see** `[D]`. A structured family `(Λ, χ)` is visible at horizon `n'` iff the congruences `γ·k' ≡ n'·[χ(γ) = −1] \pmod{2n'}`
(`γ` over generators) have an admissible solution; this fails below a conductor that divides `8·(\text{exponent of the torsion of } ℤ^{n_1}/Λ)`. The merge
families have conductor `8`; a sporadic family with a generator of coefficient `2d` could first appear at `n' ≈ 2d·8`. The exhaustive census at `64` (Γ3) and the
samples at `128` (§84) therefore exclude sporadic families of conductor `≤ 128` and isolated points of order `≤ 128`; they say nothing about families of higher
conductor or isolated points of order up to the index bound. **This is why the prize needs the classification, not a census** — and why the classification is
a finite, horizon-free question about the support of `Φ_{n_1}`.

---

## Θ5. The structural mechanism: merge rigidity, and the induction on `n_1` by slicing `[C]`/`[P]` (rank one)/`[D]`

**Θ5.1 The conjecture.** **(MR_{n_1})** *Every datum `(Λ, χ)` with `Λ` generated by vectors of `B` and `Φ_{Λ,χ} ≡ 0` has `e_l − e_i ∈ Λ` for some pair `i ≠ l`.*
By Θ3–Θ4, **(MR_{n_1}) ⟹ (Core₂) at every horizon**, with the isolated points covered by Θ4.2(b) at full rank. It is the user's thesis "no non-symmetric
coincidence in characteristic zero" as a statement about one polynomial: *the only torsion cosets of `X_{n_1}` that avoid the diagonals `σ_l = ±σ_i` are empty.*
Known: `(MR_3)` (`Φ_3 ≡ 0`, vacuous), `(MR_5)` (the factorisation `Φ_5 = ∏(σ_i + σ_l)·𝒮` with `v(𝒮) = 20` constant: a coset in `X_5` avoiding the diagonals
would lie in `\{𝒮 = 0\}`, whose `2`-power torsion points all have `v(𝒮) = 20 < ∞`; main draft §4), and codimension one for every `n_1` whose folded cores
are irreducible with symmetric Galois group (Γ5): a codimension-one torsion coset is a binomial factor `σ^γ − ε` of `Φ`, which would split every
specialisation `f_k` — so **sporadic cosets have codimension `≥ 2`** `[D]`.

**Θ5.2 The slicing induction** `[P]` (the step), `[D]` (what it yields). Let `(Λ, χ)` be a datum for `Φ_{n_1}` with `Φ_{Λ,χ} ≡ 0` and `e_l − e_i ∉ Λ` for all pairs.
Slice the coset `𝕋 = 𝕋_{Λ,χ}` by the merge hyperplane `H_{il} = \{σ_l = −σ_i\}`: `𝕋 ∩ H_{il}` is the coset of `Λ' := Λ + ℤ(e_l − e_i)` with `χ'(e_l − e_i) = −1`
(nonempty and well defined when `ℚ(e_l − e_i) ∩ Λ = 0`; otherwise the pair is *linked at a lower fold*, see Θ5.4). On it, by the merge rule,
`0 ≡ Φ_{n_1} = −c_i^2\,Φ_{n_1−2}(\text{the other } n_1 − 2 \text{ points})`. Two cases.
- **Deep-hole case:** `c_i ≡ 0` on `𝕋 ∩ H_{il}`, i.e. `σ_i^4 = −1` there: `4e_i ∈ Λ'` with `χ'(4e_i) = −1`, so `Λ ∋ (4 + m)e_i − m\,e_l` for some `m`.
- **Generic case:** `Φ_{n_1−2} ≡ 0` on the projection of `𝕋 ∩ H_{il}` to the other coordinates, a torsion coset with datum `(Λ' ∩ ℤ^{S}, χ')`,
  `S = [n_1] ∖ \{i, l\}`. By `(MR_{n_1−2})` it contains some `e_{l'} − e_{i'}`, `\{i', l'\} ⊂ S`; hence
  > **`Λ ∋ u_{il} := (e_{l'} − e_{i'}) − m\,(e_l − e_i)` for some integer `m ≠ 0`** (`m = 0` would contradict admissibility).
So **`(MR_{n_1−2})` implies: for every pair `(i, l)`, an admissible vanishing lattice `Λ` of `Φ_{n_1}` contains either a deep-hole vector `(4+m)e_i − m e_l` or a
linked vector `u_{il}` joining `(i, l)` to a disjoint pair.** The induction is exact (polynomial identities on cosets), uses no valuation, and is
uniform in the horizon. What remains is a finite **lattice problem per `n_1`**: show that no lattice `Λ ⊂ ℤ^{n_1}` generated by vectors of `B`, free of all
`e_l − e_i`, can carry a deep-hole or linked vector for *every* one of the `\binom{n_1}{2}` pairs.

**Θ5.3 Rank one is settled by this** `[P]`. If `Λ = ℤw`, a linked vector for the pair `(i, l)` forces `w ∝ (e_{l'} − e_{i'}) − m(e_l − e_i)`, support exactly
`\{i, l, i', l'\}`; a deep-hole vector forces support `\{i, l\}` (or `\{i\}`). Since `n_1 ≥ 5`, choose a pair `(a, b)` disjoint from `\operatorname{supp} w`: its
own vector must contain `\{a, b\}` in its support, a contradiction. ∎ (Agrees with Γ5, by a different route.)

**Θ5.4 Rank `≥ 2` and the two things to settle** `[D]`. (i) *The linking graph.* For `Λ` of rank `r`, the `\binom{n_1}{2}` vectors `u_{il}` all lie in the
`r`-dimensional space `V = Λ ⊗ ℚ`, each with support of size `4` containing its own pair; for `r = 2` and `n_1 = 7` three pairwise disjoint pairs give three
vectors with pairwise different `2`-coordinate "heads" in a `2`-dimensional space — a finite linear-algebra statement that I expect to close by hand (the
Galois lane's brief). For `r ≥ 3` the dimension count alone is not enough and the character `χ` must be used (the signs of the merged coefficients). (ii) *The
linked-at-a-lower-fold pairs* `ℚ(e_l − e_i) ∩ Λ ≠ 0`, i.e. `m(e_l − e_i) ∈ Λ`: on `𝕋` the points `i, l` collide `\log_2 m` folds down — these are exactly the
**quarter-turn couples** of the near-certificates (Γ9–Γ11: `σ_l = ±iσ_i^{±1}`, `2(e_l ∓ e_i) ∈ Λ`), and the deep-hole case is their rung-`4` shadow. The
slicing gives nothing for such a pair; the induction must slice by a pair that is *not* a couple, and a configuration all of whose pairs are couples has
at most two Klein classes, hence is inadmissible for `n_1 ≥ 5`. **So the sporadic lattices to exclude are those in which every pair is either a couple
(linked below the horizon) or linked through a disjoint pair — the exact lattice shape of a near-certificate, and the shape the `2`-adic lanes meet as
"the only way to cancel many digits is to be close to a symmetric configuration" (Γ11.3).** The two pictures are the same object: a near-certificate is a
configuration whose small lattice *almost* satisfies `(MR)`'s hypothesis.

**Θ5.2′ Precision on the slicing step** `[P]` (2026-10-04, later; supersedes the forms of the vectors in Θ5.2). Three refinements. (i) The induction
hypothesis to use is **(MR_{n_1})^K**: *if `Φ_{n_1} ≡ 0` on an irreducible torsion coset `𝕋` that contains a point of some `K_{n'}` (`n' ≥ 32`; collisions
allowed), then `𝕋 ⊂ \{σ_l = −σ_i\}` for some pair, i.e. `e_l − e_i` lies in the lattice of `𝕋` with sign `−1`.* **(MR_5)^K holds** `[P]`: `Φ_5 = ∏_{i<l}(σ_i + σ_l)·𝒮·σ^μ`,
an irreducible `𝕋 ⊂ X_5` lies in one factor's zero set, and `\{𝒮 = 0\}` contains no point of any `K_{n'}` because §4's proof of `v(𝒮) = 20` uses only
`k_i ≡ 1 \pmod 4` (`σ_i = t(1 + δ_i)`, `v(δ_i) ≥ 4`) and not distinctness — the coincident configuration is its leading term. (ii) The slice `𝕋 ∩ H_{il}`
may be reducible (`Λ' = Λ + ℤ(e_l − e_i)` need not be saturated); its components are indexed by the extensions of the sign to the saturation, and
**one chooses the component on which every couple of `Λ` is non-antipodal** (a couple `m(e_b − e_a) ∈ Λ`, `m ≥ 2`, leaves `m` choices of `σ_b/σ_a`, at most
one of them `−1`). On that component `(MR_{n_1−2})^K` returns an antipodal pair `(i', l')` that is **not** a couple of `Λ`, hence `m ≠ 0` below. (iii) The
conclusion per pair `(i, l)` is then: `Λ` contains **either** a *deep-hole vector* `(4m'' + m)e_i − m\,e_l` (support `⊂ \{i, l\}`; if `m = 0` a monomial vector
`4m''e_i`, which pins the point to a root of unity of order `≤ 8m''` and is realised only at horizons `n ≤ 4m''`: a bounded-horizon family) **or** a
*linked vector* `m''(e_{l'} − e_{i'}) − m(e_l − e_i)`, `m, m'' ≠ 0`, `\{i', l'\} ∩ \{i, l\} = ∅`, **support exactly `\{i, l, i', l'\}` and balanced on both pairs**.
The step needs the chosen component to meet some `K_{n'}`; this holds when `e_l − e_i` is primitive in the character lattice of the subtorus (then the
`n/2`-torsion of the subtorus maps onto `μ_{n/2}` under `e_l − e_i`, and `P·t` stays in `K_n`); a pair with `e_l − e_i` divisible in the character lattice is
*fractionally linked* (a couple-type relation one or more folds down) and is treated as a couple: the slice at it is not used. Θ5.3 survives verbatim.

**Θ5.5 Rank two for seven pairs** `[P]` (from `(MR_5)^K`, by support counting; the one hypothesis is the realisability in (ii)–(iii)). *Let `Λ ⊂ ℤ^7` be
admissible (`e_l − e_i ∉ Λ`), of rank `2`, with `Φ_7 ≡ 0` on `𝕋_{Λ,χ}` and `𝕋_{Λ,χ}` realisable at unbounded horizons (no monomial vector). Then no such
`Λ` exists.* Proof. Let `V := Λ ⊗ ℚ`, `\dim V = 2`, and `C := \{(a,b) : e_b − e_a ∈ V\}` the couple pairs; since the vectors `e_b − e_a`, `(a,b) ∈ C`, span at most
two dimensions, `C` is empty, one pair, two disjoint pairs, or the three pairs of a triple. By Θ5.2′ every pair `(i,l) ∉ C` gives a vector `v_{il} ∈ V` whose
support contains `\{i,l\}` and has size `2` (deep-hole) or exactly `4` and balanced (linked).
*Case `C = ∅`.* Every coordinate lies in `T := \bigcup_{v ∈ V}\operatorname{supp} v` (a coordinate `c ∉ T` would leave the pairs `(c, ·)` uncovered). Write `V = ℚw_1 ⊕ ℚw_2`;
the line `ℓ_ρ = ℚ(w_1 + ρw_2)` has support `T ∖ Z_ρ`, `Z_ρ := \{c : w_1(c) + ρw_2(c) = 0\}`, and the `Z_ρ` are pairwise disjoint. A deep-hole line needs `|Z_ρ| = 5`,
a linked line `|Z_ρ| = 3`; with `|T| = 7` there are at most two linked lines and then no deep-hole line, or one deep-hole line and nothing else. A balanced
`4`-support vector `(x_i, x_l, x_{i'}, x_{l'})` covers the pairs of each pairing of its support on which it is balanced: the pattern `(a, −a, b, −b)` with `b ≠ ±a`
covers `2` pairs, the pattern `(a, −a, −a, a)` covers `4`, never more. So at most `8` of the `21` pairs are covered. Contradiction.
*Case `C ∋ (1,2)`.* `V = ℚ(e_2 − e_1) ⊕ ℚw`. For a pair `(i,l) ⊂ \{3,…,7\}`, `(i,l) ∉ C`, the vector `v_{il} = α(e_2 − e_1) + βw` has `β ≠ 0` and, since `e_2 − e_1` vanishes
off `\{1,2\}`, `\operatorname{supp}(v_{il}) ∩ \{3,…,7\} = \operatorname{supp}(w) ∩ \{3,…,7\}`; this set contains `\{i,l\}` and is contained in a set of size `≤ 4`. Choose
`(i,l)`, `(a,b)` disjoint in `\{3,…,7\}` and a fifth coordinate `c`, all three pairs `(i,l)`, `(a,b)`, `(i,c)` outside `C` (possible: `C` has at most one pair inside
`\{3,…,7\}`); then `\operatorname{supp}(w) ∩ \{3,…,7\} ⊇ \{i,l,a,b,c\}` has size `5`. Contradiction. ∎
So for `n_1 = 7` **every sporadic family has rank `≥ 3`**, i.e. dimension `≤ 4` — strictly more structured than the merge families (rank `2`, dimension `5`) —
and the near-certificates of Γ3 are of this kind: their small lattice contains `2(e_l − e_i)` for the three quarter-turn couples, `4(e_{17} − e_1)` for the
eighth-turn, and `e_1 + e_{33} + e_{17} + e_{49} − 4e_9` (sum `34 + 66 − 36 = 64 = n`), rank `≥ 5`: nearly isolated, which is why their horizon valuation is deep.

**Θ5.6 Why rank `≥ 3` needs the sign character** `[P]`/`[D]`. The support counting of Θ5.5 cannot go further: the rank-`3` space
`V = \{x ∈ ℚ^7 : x_1 + x_2 = 0,\ x_3 + x_4 = 0,\ x_5 + x_6 + x_7 = 0\}` carries, for every one of the `21` pairs, a balanced `4`-support vector (e.g. `(1,−1,0,0,−1,1,0)`
for `(1,5)` and `(2,6)`, `(1,−1,0,0,0,1,−1)` for `(1,7)` and `(2,6)`, `(0,0,1,−1,1,−1,0)` for `(3,5)` and `(4,6)`), and it is the shape of the couples families:
`σ_2^m = ±σ_1^m`, `σ_4^m = ±σ_3^m`, `σ_5σ_6σ_7 = ±1`. Whether such a datum is a vanishing datum of `Φ_7` depends on the merged coefficients
`Σ_{α' ∈ [α]} Φ_{α'}χ(α' − α)`, i.e. on the signs; the census at `64` says no for conductor `≤ 128`, and Θ4.2(b) says the rank-`6` and rank-`7` data live at horizons
`n \mid [ℤ^7 : Λ]`. **What is left for `(MR_7)` is therefore: lattices of rank `3, 4, 5` (families of dimension `4, 3, 2`) at every conductor, and of rank `6, 7` at horizons
between `128` and the index bound** — a finite problem in the merged coefficients of `Φ_7`, with no `2`-adics in it. The slicing step does contribute there
too: it forces every non-couple pair to carry a deep-hole or linked vector, which is a strong constraint on the generators; the blind spot is exactly the set of
couples, and a configuration all of whose pairs are couples or fractionally linked collapses to at most two Klein classes after `\log_2(2d)` folds, hence is
inadmissible — so the induction always has a pair to slice by.

**Θ5.6′ Correction and calibration** `[X]`/`[P]`/`[T]` (2026-10-04, later). The space of Θ5.6 has dimension `4`, not `3` (three independent linear conditions
on `ℚ^7`): it is the `ℚ`-span of **rank-`4`** lattices, i.e. of three-dimensional families — e.g. `Λ = ⟨2(e_1−e_2), 2(e_3−e_4), 2(e_5−e_6), e_5+e_6−2e_7⟩`, coset
`σ_1^2 = ±σ_2^2`, `σ_3^2 = ±σ_4^2`, `σ_5^2 = ±σ_6^2`, `σ_5σ_6 = ±σ_7^2`: three quarter-turn couples and the seventh point at the geometric mean of the third — which is
the near-certificate family of Γ3 as the 2-adic lane read it off the exponents (couples on the eighth-turn orbit, the `τ`-pair, the lone point). Since the
near-certificates lie on it and are not certificates, that datum with those signs is **not** a vanishing datum, and the exhaustive census at `64` (Γ3) excludes every
datum of any rank realisable at `64` with any sign character. So the statement "rank `≥ 3` passes every support constraint" is retracted for rank `3`: **rank `3` is
open** (neither a proof by support counting nor an example), and the sentence of Θ5.6 holds for rank `4`. What remains for `(MR_7)`: rank `3` at every conductor; ranks
`4`–`5` with sign patterns of conductor `> 128`; ranks `6`–`7` at horizons between `128` and the index bound of Θ4.2(b).
Calibration from the 2-adic lane's explicit `Φ_7` `[T]` (its scratch `universal.py`, reported by message; to be banked by that lane): `|𝒜| = 442{,}514` monomials, the
box `[−4,4]^7` attained (so `d = 4` in Θ2.1 is sharp), every exponent sum `≡ 2 \pmod 4` and `Φ_{−α} = −Φ_α` (Θ2.1(ii) confirmed), `\max|Φ_α| = 30208`, `\|Φ_7\|_1 = 3·2^{26}`,
`53{,}760` odd coefficients. Hence `𝒜 − 𝒜` fills essentially the whole box `[−8,8]^7` (`≈ 4.1·10^8` vectors), the threshold of Θ3.2 stays at `n > 4d|𝒜−𝒜| ≈ 2^{32.6}`, the
Poisson heuristic gives `≈ 0.4` small relations per configuration at `n = 2^{31}` (about two thirds relation-free, one third structured — a calibration, not a bound),
and Θ6.1 gives the a priori content bound `s ≤ \log_2\sup_{\text{torus}}|Φ_7| ≤ \log_2\|Φ_7\|_1 ≈ 27.6` for every non-certificate.

---

## Θ6. The inequality: content is bounded by the size of `Φ`, and the rung series `[P]`/`[D]`

**Θ6.1 Product formula** `[P]` (recorded by the 2-adic lane as §97.5 in the horizon-field form, independently). `N_{K/ℚ}(G''(ζ)) = ∏_{a \text{ odd}} G''(P_k^a)` is a
nonzero integer when `G''(ζ) ≠ 0`; the prime above `2` is totally ramified of degree `n`, so `2^{v_π(G''(ζ))} \mid N`; and `|G''(P^a)| ≤ \|Φ\|_∞ := \sup_{(S^1)^{n_1}}|Φ|`
in every real embedding. Hence **`v_π(G''(ζ)) ≤ n\log_2\|Φ\|_∞`, i.e. `s(k) ≤ \log_2\|Φ_{n_1}\|_∞` for every non-certificate.** The uniform target
"`s(k) ≤ L(n_1)`" of §96.2 / L11.3 is therefore **equivalent** to `(Core₂)`, with `L = \log_2\|Φ\|_∞` (a number of order `n_1\log n_1`, the log of the sum of
the `|Φ_α|`); it is a restatement of nonvanishing, not an extra hypothesis — and Jensen–Lawton (L6) say the norm is `≈ e^{n\,m(Φ)}` with almost all of it at odd
primes: the `2`-part is the small structured piece.

**Θ6.2 The rung series** `[D]`. In the zero accounting (L7–L9) the horizon valuation is
> `v_π(G''(ζ)) = Σ_{m < n} φ(2m)\,e_m + (\text{attached and outside roots}) + \infty·[e_n > 0]`,
a series over the fold tower `m = 1, 2, 4, …, n/2` whose `m`-th term is the number of exact zeros on rung `m` — for `n_1 = 5` exactly `m·\#\{(i,l) : 2^{v_2(k_i−k_l)} = m\}`
plus the fixed bottom `20`. In the lattice language the rung-`m` zeros are the relations of the **fold tower** `Λ_k^{(r)} := \{γ : γ·k ≡ 0 \pmod{n/2^r}\}`,
`Λ_k = Λ_k^{(0)} ⊂ Λ_k^{(1)} ⊂ ⋯`: a pair `e_l ∓ e_i ∈ Λ_k^{(r)} ∖ Λ_k^{(r−1)}` is a collision `r` folds down, worth `n/2^r` zeros. Summing the geometric series,
`Σ_{m<n} m\,e_m ≤ \binom{n_1}{2}·\tfrac n2 + \text{bottom}`, so the pair-collision part of the content is at most `\binom{n_1}{2}/2` — the same order as Θ6.1 —
and the whole difficulty is the top term: **`e_n = 0` is the statement that `Λ_k^{(0)} ∩ B` carries no vanishing datum**, Θ3–Θ5 again. The "block law" of §66.4 (each
rung fires at most one block of its own size, so the carries of all lower rungs sum to `1 + 2 + ⋯ + n/2 < n` and cannot reach the horizon column) is the
`2`-adic form of the same series; it fails as stated (the near-certificates have `v > 3n`) because a rung can fire several blocks — one per collision — and
because couples (Θ5.4) fire half-fold blocks.

---

## Θ7. The limit at the prime `[D]`/`[C]`

**Θ7.1 At the prime `2`** (the only prime with structure, L12.4). The series Θ6.2 is the count of zeros of `f_k` inside the horizon disc, rung by rung; the
induction over rungs is the fold induction `H(m) ⟹ H(2m)` of `REFL4_WHAT_TO_PROVE` §5, and its top term is the lattice statement. Nothing new here beyond the
identification; the two lanes' digit machinery computes exactly this series.

**Θ7.2 At an odd prize prime** `q ≡ 1 \pmod{2n}`, `𝔮 \mid q` of degree one. Write `E_q := \#\{k ∈ K_n \text{ admissible} : Φ(P_k) ≡ 0 \pmod 𝔮\}`, the count the
prize needs for the reflection family (the layer-2 safety residue of the scoreboard). Stratify by depth:
> **`E_q = Σ_{j ≥ 0} Σ_{k ∈ S_j} \big[Φ_{Λ_k^{sm},χ_k}(P_k) ≡ 0 \bmod 𝔮\big]`, `|S_j| ≤ |K_n|ρ_n^{\,j}`.**
On `S_0` the value is a sparse polynomial in `ζ` with all exponents distinct modulo `n` evaluated in `𝔽_q`: no cancellation is structural, and the expected
count is `|S_0|/q` (this is Conjecture IV restricted to the relation-free stratum, where it is most plausible — the monomials are independent characters of
the group `μ_{2n}`); on `S_j` the restricted polynomial has fewer monomials and the same heuristic gives `|S_j|/q` unless `Φ_{Λ,χ} ≡ 0`, which `(MR)` forbids on
admissible data. Hence, under `(MR_{n_1})` and per-stratum equidistribution,
> **`E_q ≈ \dfrac{|K_n|}{q}\,Σ_j \dfrac{|S_j|}{|K_n|} = \dfrac{|K_n|}{q}`**, with the structured strata contributing a geometrically decaying correction
> `≤ |K_n|ρ_n^{\,j}/q` at depth `j` — **a geometric series whose sum is the generic count and whose terms are the only places where a characteristic-zero certificate
> could hide** (and, by Θ4, only at depth `j ≥ 2` and, beyond the index bound, only on a structured family).
This is L12.6's `B_q` with the configuration space cut into the strata of Θ3.3; the accidents of a *given* configuration (L6, L12.3: primes `p ≡ ±1 \pmod{n/2}`
dividing `Z`) are the fibres of the same sum over `q`. What it needs: `(MR_{n_1})` (Θ5) and the per-stratum equidistribution, uniform in `n_1` — the latter is
the sum–product regime of L12.6 and is not addressed here.

---

## Θ8. What this lane proposes to the three lanes `[D]`

- **2-adic lane (§§66–97):** the relation-free stratum is the clean form of the shallow regime (Θ3.1); the content bound is equivalent to `(Core₂)` (Θ6.1, your
  §97.5); the near-certificates are configurations whose small lattice has every pair either a couple or linked (Θ5.4) — a lattice-shape statement that might
  replace the cascade bound of Γ11.5(c).
- **Lucas lane (L0–L13):** Θ2.2 is L10.2 with one lattice and one character; Θ4.2(b) sharpens L10.3's "isolated points of bounded order" to `n \mid [ℤ^{n_1}:Λ_k^{sm}]`
  with the Hadamard bound; the rung series Θ6.2 is your zero accounting in lattice form.
- **Galois lane (Γ0–Γ12):** Θ5.2–Θ5.4 is a finite problem in your brief (abstract algebra, no `2`-adics): classify the lattices `Λ ⊂ ℤ^7` generated by vectors
  of `[−8, 8]^7`, free of all `e_l − e_i`, in which every pair `(i, l)` carries a deep-hole vector `(4+m)e_i − m e_l`, a couple vector `m(e_l ∓ e_i)`, or a linked
  vector `(e_{l'} − e_{i'}) − m(e_l − e_i)`; rank one is Θ5.3, rank two is three vectors in a plane. Any such lattice is a candidate sporadic family and must be
  tested against `Φ_7` symbolically (the merged coefficients); none, and `(MR_7)` follows from `(MR_5)`.

## Θ9. Status

Proved here: Θ2 (lattice form of the matching theorem, `d ≤ 4`, `Σα ≡ 2 \bmod 4` for every `n_1`), Θ3.1–Θ3.4 (relation-free theorem, the counting
inequalities, the one-step reduction on a stratum), Θ4.1–Θ4.2 (the dichotomy and the elementary order bound), Θ5.2–Θ5.2′ (the slicing step, `(MR_5)^K`),
Θ5.3 (rank one), Θ5.5 (rank two for seven pairs, under the realisability of the chosen slice component), Θ6.1 (the content bound, also §97.5). Conjectured: `(MR_{n_1})` (Θ5.1); the per-stratum equidistribution (Θ7.2); the Łojasiewicz bound (Ł) of Θ10. Not done: the support `𝒜` of `Φ_7` and
the true sizes of `𝒜 − 𝒜` and of the lattice indices (all crude bounds above are at the prize scale, `2^{31}`–`2^{33}`, and the true values are expected far
below — this is the one place where a symbolic computation of the support would sharpen a theorem); the rank-`3` case for `n_1 = 7` (Θ5.6′), ranks `4`–`7` beyond conductor `128`, and the realisability lemma of Θ5.2′(iii).
**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## Θ10. The inequality form: a `2`-adic Łojasiewicz bound against the merge divisors `[P]` (identity) / `[C]` (bound) (2026-10-04, later; from the Galois lane's proposal)

**Θ10.1 The pair sum is the valuation of the merge product** `[P]`. With `v(π) = 1`, `v(σ_i + σ_l) = v(1 + ζ^{k_l−k_i}) = 2^{v_2(k_l−k_i)}` (as `v_2(k_l − k_i) < M`), so
> `Σ_{i<l} 2^{v_2(k_i−k_l)} = v\Big(∏_{i<l}(σ_i + σ_l)(P_k)\Big) = Σ_{i<l} n/m_{il}`, `m_{il} := \min\{m = 2^r : m(e_l − e_i) ∈ Λ_k\}` the couple depth of the pair.
For `n_1 = 5` the five-pair law of §4 is `v(G''(ζ)) = v(∏(σ_i+σ_l)) + 20` exactly. The Galois lane's proposal (by message, to be tested by that lane at `64` — not here)
is the **universal upper bound**
> **(Ł)**  `v(G''(ζ)) ≤ v\Big(∏_{i<l}(σ_i + σ_l)(P_k)\Big) + B(n_1)` for every admissible `k` at every horizon,
a `2`-adic Łojasiewicz inequality with exponent one relative to the merge divisors: *the torsion points approach the zero set of `Φ` no faster than they approach the
merge hyperplanes.* It implies `(Core₂)` at every horizon and is the quantitative form of `(MR)` (Θ5.1); it says that only couples carry content, `n/m` each, and that
the non-pair small relations (the linked vectors of Θ5.2′) never add more than `B`. The pair sum is a fold invariant (sheet lifts do not change `v_2(k_l − k_i)`), so (Ł)
is a statement per fold and per Galois orbit (Γ2).

**Θ10.2 Consistency with the strata** `[P]`/`[D]`. For a typical configuration `v_2(k_l − k_i) = 2` on half the pairs, `3` on a quarter, …, so the pair sum is
`≈ 2\binom{n_1}{2}\log_2 n ≪ n` and (Ł) predicts `s = 0`, `v < n` — the shallow regime, which Θ3.1–Θ3.2 derive from the absence of small relations. The maximal admissible
pair sum is attained on transversals of the tower (seven of the eight eighth-turn positions: `≈ 4.5n`), so (Ł) allows `s ≤ 4` only there; the failing lifts of Γ3 have
pair sum `232` against `v = 212` (and `w_0 = 228`), `s = 3`, and the generic configurations at `64` (`v = 108`, pair sum `≥ 84`) need `B ≳ 24` — the bottom of the coincident
configuration. In the tie-free formula `v = ns + ω` (L11), (Ł) is a bound on the content `s(k) ≤ Σ_{i<l} 1/m_{il} + B/n`: **the content of the twisted class sums is at most
the sum of the inverse couple depths.** The two gaps it would close are exactly the two blind spots of the slicing induction (Θ5.4): the couples (bounded by their
depth) and the sign character on the couples (bounded by `B`).

**Θ10.3 What would prove (Ł)** `[D]`. A statement of the form `Φ_{n_1} ∈ (∏_{i<l}(σ_i + σ_l))·𝒪 + \text{(terms of valuation} ≥ v(∏) + B)` at every torsion point is false as an
ideal statement (for `n_1 ≥ 7` the merge divisors are not factors), so (Ł) is a genuinely metric inequality; its natural proof is the induction of Θ5.2 made quantitative —
slice by a pair, write `Φ_{n_1} = −c_i^2Φ_{n_1−2} + (σ_i + σ_l)R_{il}`, and show the two terms cannot cancel beyond `B` levels below the lighter one, which is a tie
inequality of the kind the 2-adic lane tested on the failing fold (§95); the Lucas lane's wall expansion L14 is the same decomposition at a maximal degeneration with
equality off ties. Nothing here proves it. **The prize is not proved.**

## Θ11. The Newton polytope: a face lemma that reduces merge rigidity to the boundary of the certificate `[P]`/`[D]` (2026-10-04, later; symbolic, nothing computed)

*Asked for a smart idea for the proof. The idea: a torsion coset inside `X = \{Φ = 0\}` forces every **face polynomial** of `Φ` (in a direction orthogonal to
the coset's lattice) to vanish on the coset as well, and the face polynomials are the certificate's degenerate limits — far simpler than `Φ`, explicit from the Pell
structure, and uniform in `n_1`. This is Newton's and Ostrowski's initial-form argument (the engine of Schinzel's theorem on cyclotomic factors), applied to
the one polynomial `Φ_{n_1}`. It attacks exactly the structured families of Θ4–Θ5, with no `2`-adics, no horizon, no census.*

**Θ11.1 The face lemma** `[P]`. Let `𝕋 = 𝕋_{Λ,χ}` be a torsion coset (Θ3.4), `M := ℤ^{n_1}/Λ_{sat}` the character lattice of its subtorus, and `ℓ ∈ Λ^⊥ ⊗ ℝ`
a functional on `M`. Let `F_ℓ` be the face of the Newton polytope `𝒩 := \operatorname{conv}(𝒜)` of `Φ` maximising `ℓ`, and `Φ_{F_ℓ} := Σ_{α ∈ F_ℓ}Φ_ασ^α` the face
polynomial. **If `Φ ≡ 0` on `𝕋` then `Φ_{F_ℓ} ≡ 0` on `𝕋`.** *Proof.* `Φ|_𝕋 = Σ_{[α] ∈ M}\big(Σ_{α' ∈ [α]}Φ_{α'}χ(α' − α)\big)χ_{[α]}`; `ℓ` is constant on classes, so
the classes of maximal `ℓ`-value meet `𝒜` only inside `F_ℓ`, and their merged coefficients are those of `Φ_{F_ℓ}|_𝕋`; all merged coefficients vanish by
hypothesis. ∎ **Corollary.** *If `F_ℓ` is a vertex `\{α^*\}`, then `Φ ≢ 0` on `𝕋`* (the class of `α^*` meets `F_ℓ` only in `α^*`, coefficient `Φ_{α^*} ≠ 0`). Hence:
> **`(MR)` holds for every lattice `Λ` unless `Λ^⊥` lies inside a wall of the normal fan of `𝒩`, i.e. unless `Λ ⊗ ℚ` contains an edge direction of `𝒩`.**
(A subspace inside a finite union of hyperplanes lies inside one of them; the walls are `\{ℓ ⊥ w\}` for the edge directions `w`.) When `Λ ⊗ ℚ` does contain an edge
direction `w`, choose `ℓ ∈ Λ^⊥` whose face is that edge `\{α^* + tw : 0 ≤ t ≤ L\}` and write the **edge polynomial** `p(u) := Σ_{t=0}^{L}Φ_{α^*+tw}u^t`. If
`m w ∈ Λ` with `χ(mw) = ε` (and `m` minimal), the edge's monomials collapse modulo `u^m − ε`, so
> **`Φ ≡ 0` on `𝕋` ⟹ `(u^m − ε) \mid p(u)`, in particular `m ≤ L` (the edge length).**
A couple `m(e_l − e_i) ∈ Λ` can therefore kill `Φ` only if `𝒩` has an edge of lattice length `≥ m` in direction `e_l − e_i` whose edge polynomial is divisible by
`u^m ∓ 1`; a linked vector likewise through its own edge. Faces of dimension `≥ 2` (several edge directions in `Λ ⊗ ℚ`) are handled by the same lemma recursively on
the face polynomial, which has a smaller support. **So `(MR_{n_1})` is a finite statement about the faces of `𝒩` and their polynomials.**

**Θ11.2 The vertices of the Pell polytopes** `[P]` (by hand). Write `L_± = ∏_i(±\sqrt2 − y_i) = Σ_S(±\sqrt2)^{|S|}(−1)^{n_1−|S|}∏_{i∉S}y_i`, so
`a = Σ_{|S| \text{ odd}}2^{(|S|−1)/2}(−1)^{n_1−|S|}∏_{i∉S}y_i` and `b = Σ_{|S| \text{ even}}2^{|S|/2}(−1)^{n_1−|S|}∏_{i∉S}y_i`. In `σ` (`y_i = σ_i + σ_i^{−1}`,
`y_i^2 = σ_i^2 + 2 + σ_i^{−2}`), with `|ℓ|_{(1)} ≥ |ℓ|_{(2)} ≥ ⋯` the sorted absolute values of a direction `ℓ` and `ε_i = \operatorname{sign}ℓ_i`:
- `𝒩(Q_1)`, `Q_1 = e_1a + b`: support function `h(ℓ) = Σ_i|ℓ_i| + |ℓ|_{(1)} − |ℓ|_{(n_1)}`; for distinct `|ℓ_i|` the maximising vertex is unique,
  **`v_1(ℓ) = 2ε e_{(1)} + Σ_{2 ≤ r ≤ n_1−1}ε e_{(r)} + 0·e_{(n_1)}`** (one coordinate doubled, the smallest one absent), with coefficient `(−1)^{n_1−1}` (from `e_1·a`, `S = \{(n_1)\}`; `b` never reaches it).
- `𝒩(Q_2)`, `Q_2 = e_3a + e_2b`: two vertex types, **A** `= 2ε e_{(1)} + 2ε e_{(2)} + 2ε e_{(3)} + Σ_{4 ≤ r ≤ n_1−1}ε e_{(r)} + 0·e_{(n_1)}` (coefficient `(−1)^{n_1−1}`, from `e_3a`)
  and **B** `= 2εe_{(1)} + 2εe_{(2)} + Σ_{r ≥ 3}ε e_{(r)}` (coefficient `(−1)^{n_1}(3 − n_1)`: `n_1 − 2` contributions from `e_3a` and one from `e_2b` — it vanishes exactly at
  `n_1 = 3`, where `Φ_3 ≡ 0`); `h(ℓ) = Σ|ℓ_i| + |ℓ|_{(1)} + |ℓ|_{(2)} + \max(0, |ℓ|_{(3)} − |ℓ|_{(n_1)})`, so type A wins for generic `ℓ`. `𝒩(Q_1) ⊂ 𝒩(Q_2)`, hence
  `𝒩(F) = 𝒩(Q_2)` for `F = Q_2 + (n_1−1)Q_1`.
- `Q_1, Q_2` have only monomials of odd total degree `|α|` (odd `y`-degree), so `Π := F·τQ_1` has even `|α|`, and **`Φ = Π − τΠ` kills every monomial of `Π` with
  `|α| ≡ 0 \pmod 4` and doubles those with `|α| ≡ 2`** (Θ2.1(ii) again). `𝒩(Π) = 𝒩(Q_2) + 𝒩(Q_1)`, whose generic vertex is
  **`w(ℓ) = 4εe_{(1)} + 3εe_{(2)} + 3εe_{(3)} + 2Σ_{4 ≤ r ≤ n_1−1}εe_{(r)} + 0·e_{(n_1)}`**, and its coefficient in `Φ` is
  `c_1c_2\,(i^{|v_1|} + i^{|v_2|}) = c_1c_2\,i^{|v_1|}\big(1 + i^{ε_{(2)}+ε_{(3)}}\big)`: **`w(ℓ)` is a vertex of `𝒩(Φ)` iff the second and third largest coordinates of `ℓ` have
  opposite signs**; otherwise it is killed and `𝒩(Φ)` recedes to the next layer in that direction.

**Θ11.3 Consequences for merge rigidity** `[P]`/`[D]`. (i) For every `Λ` whose orthogonal space contains a direction `ℓ` with pairwise distinct `|ℓ_i|` and
`ε_{(2)} = −ε_{(3)}`, `Φ ≢ 0` on `𝕋_{Λ,χ}`: `(MR)` holds. (ii) The edge directions of `𝒩(Π)` are those of its summands: `e_i` (sign flips) and `e_i ± e_l` (transpositions
of adjacent sorted positions; the `0 ↔ 2` swap at the bottom gives `e_i ± e_l` with lattice length `2`), so **a lattice avoiding `e_i`, `e_i ± e_l` rationally — no
pinned point, no couple, no anti-couple — is excluded at the level of `𝒩(Π)`**; the killing of the `|α| ≡ 0 \pmod 4` vertices can add edges of `𝒩(Φ)` joining
neighbours of a killed vertex, i.e. directions `(e_a ∓ e_b) − (e_c ∓ e_d)` — precisely the **linked vectors** of Θ5.2′ with `m = 1` — and `2e_i ± e_l`-type
directions; these are the only new cases, and for each the edge polynomial criterion of Θ11.1 applies. (iii) Couples: `m(e_l − e_i) ∈ Λ` needs an edge of `𝒩(Φ)` of length
`≥ m` in direction `e_l − e_i`; the lengths are bounded by the box (`≤ 8`), and for the Pell polytopes the `e_i − e_l` edges have lattice length `1` or `2`
(Θ11.2), so **couples of depth `m ≥ 4` cannot be vanishing data through a single edge** — they need a `2`-face whose polynomial collapses, a recursion one level down.
This is the Newton-polytope reading of the near-certificates (couples of depth `2, 4` with the sign character on them, Γ3, Θ5.6′). (iv) What is left to do, all symbolic:
list the edges of `𝒩(Φ_{n_1})` with their lengths and edge polynomials (from the vertex structure above, the neighbours of each killed vertex), and the `2`-faces spanned
by two edge directions in a common lattice; check the divisibility `(u^m − ε) \mid p` on each. The vertex coefficients found so far (`(−1)^{n_1−1}`, `(−1)^{n_1}(3−n_1)`,
the `τ`-kill rule) are uniform in `n_1`, which is the sign that the whole list is.

**Θ11.4 Why this is the right place to look** `[D]`. A face polynomial `Φ_F` is the limit of the certificate when the points escape along a direction `ℓ`
(`σ_i ∼ λ^{ℓ_i}`, `λ → ∞`): the configuration degenerates to the ends of the torus, and the surviving terms are the chord products with the escaping points
removed — the degenerations that the merge rule, the slicing induction and the `2`-adic ladders all see from the inside are seen here from the boundary, where
they are linear algebra on a few monomials. The lemma says a sporadic family must survive every such degeneration, and the Pell structure says it cannot survive
the generic one. **The prize is not proved.**

**Θ11.5 The `e_i − e_l` edges carry the merge factor; pure couple families are not vanishing data** `[P]` (by hand, 2026-10-04, later; prompted by the 2-adic
lane's one-point Pell structure, its §100.6). Initial forms multiply and `τ` acts monomial by monomial, so for a direction `ℓ` the face polynomial of `Π = F·τQ_1`
is `Π_{F_ℓ} = (F)_{F_ℓ^{(2)}}·(τQ_1)_{F_ℓ^{(1)}}` and `Φ_{F_ℓ} = Π_{F_ℓ} − τΠ_{F_ℓ}`. Let `ℓ` tie exactly one pair `(i, l)` (`ℓ_i = ℓ_l`, same sign `ε`) and be otherwise generic.
- *Tie at the top* (`|ℓ_i| = |ℓ_l|` largest): `𝒩(Q_2)`'s face is a vertex (both `i, l` doubled), `𝒩(Q_1)`'s face is the edge `\{2e_i + e_l, e_i + 2e_l\}` with equal
  coefficients `(−1)^{n_1−1}` (from `e_1·a`, swapping `σ_i^{ε}` and `σ_l^{ε}`), so the face of `𝒩(Π)` is an edge of lattice length `1` with
  **edge polynomial `∝ 1 + u`, `u := (σ_i/σ_l)^{ε}`.**
- *Tie at the bottom* (smallest): both `𝒩(Q_2)` and `𝒩(Q_1)` have the edge `\{e_i, e_l\}` (zero at `i` or at `l`) with equal coefficients, so the face of `𝒩(Π)` is the
  segment from `2e_i` to `2e_l` (length `2`, midpoint from two decompositions) with **edge polynomial `∝ (1 + u)^2`.**
- *Tie at positions `(2),(3)`*: the vertex has `(3,3)` there and `ε_{(2)} = ε_{(3)}`, so it is killed; *tie at middle positions* (`2, 2`): a vertex, no edge.
All monomials of such a face have the same `|α|`, so `Φ_F = (1 − i^{|w|})Π_F` survives or dies as a whole. Hence **along every `e_i − e_l` edge of `𝒩(Π)` the edge
polynomial is a power of the merge factor `1 + σ_i/σ_l`: it vanishes at `u = −1` (the merge `σ_l = −σ_i`) and nowhere else on the unit circle — no `u^2 ± 1`, no
`u^4 ± 1`.** Therefore a couple `m(e_l − e_i) ∈ Λ`, `m ≥ 2`, never kills `Φ` through an `e_i − e_l` edge. More: let `Λ` be any lattice spanned by couple vectors
`m_s(e_{l_s} − e_{i_s})` on disjoint pairs (any depths, any signs), with the other points free. Choose `ℓ ∈ Λ^⊥` constant on each pair, with distinct weights
across blocks, one pair at the top and a block of opposite sign at position `(3)` (possible since `n_1 ≥ 5` gives at least two blocks); then the face of `𝒩(Π)` is the
Minkowski sum of the top edge, the bottom edge (if a pair is at the bottom) and vertices, its polynomial is `(1 + u_{top})(1 + u_{bot})^2` times a monomial, it survives in
`Φ` by the choice of signs, and on every component of `𝕋_{Λ,χ}` the `u`'s are fixed roots of unity, equal to `−1` only on the **merge components** `σ_l = −σ_i`. So:
> **every component of a pure couple family other than its merge components has `Φ ≢ 0`: couples alone, of any depth and sign, are never a sporadic family.**
What survives for `(MR_7)` are the lattices that force ties *across* blocks — linked vectors and the lone-point relation of the near-certificate, whose `Λ^⊥` is
`\{(a,a,a,a,a,b,b)\}`: there the face is the top-homogeneous part of `Q_2`, `Q_1` in the tied block, i.e. **the certificate of the tied sub-configuration**, and the face
lemma recurses to it. The one-point structure `Q_1 = e_1'S + cS'`, `F = (e_3' + (n_1−3)e_1')S + c(⋯)` of the 2-adic lane is the tool for that recursion. The prize is not proved.

## Θ12. The hypercube of lifts: the certificate on the lifts of a fold is a Walsh transform, and the two-element classes give a linear system over `𝔽_2` `[P]` (2026-10-04, later; symbolic)

*Asked for a smart idea from a new angle. Fix the fold — the configuration modulo `n`, `k_0 ∈ (ℤ/n)^{n_1}` — and look at all its lifts at once.*

**Θ12.1 Lifts are sign patterns, and the value is a Walsh transform** `[P]`. The lifts of `k_0` to the horizon are `k(b) = k_0 + n\,b`, `b ∈ 𝔽_2^{n_1}`, i.e. `P_{k(b)} = (−1)^b·P_{k_0}`
(coordinatewise signs). Hence, with the **parity classes** `Φ^{(p)} := Σ_{α ≡ p \ (2)}Φ_ασ^α` (`p ∈ 𝔽_2^{n_1}`) and `W_p := Φ^{(p)}(P_{k_0})`,
> **`Z(b) := Φ(P_{k(b)}) = Σ_{p}W_p\,(−1)^{p·b}`** — the Walsh–Hadamard transform of the fold's parity-class vector `(W_p)_p`;
`W_p = 0` for odd-weight `p` (`Φ` is even under the global flip), the `W_p` are real (averages of the real values `Z(b)`), and `Σ_bZ(b)^2 = 2^{n_1}Σ_pW_p^2` (Parseval,
no conjugation). Consequences read off at once: `Z(b) = Z(0) − 2S_b` with `S_b := Σ_{p·b = 1}W_p`, so the lift values are **affine modulo `4`** and
`Z(b) + Z(b') − Z(b + b') − Z(0) = −4Σ_{p·b = p·b' = 1}W_p` (quadratic modulo `8`, and so on): the sheet-linearity of Γ8.4 / Γ11.5(b) is the Walsh structure.
A lift is a certificate iff the fold's parity vector is **balanced across the hyperplane `p·b = 0 / 1`**: `Σ_{p·b=0}W_p = Σ_{p·b=1}W_p`.

**Θ12.2 The relation lattice is a fold invariant; the lifts move the sign character** `[P]`. `Λ_{k(b)} = \{γ : γ·k(b) ≡ 0 \ (n)\} = Λ_{k_0}` for every `b`, while
`χ_{k(b)}(γ) = χ_{k_0}(γ)·(−1)^{γ·b}`. So the `2^{n_1}` lifts of a fold are the data `(Λ, χ_0·(−1)^{⟨·,b⟩})`: **(Core₂) for all lifts of a fold ⟺ none of the characters
`χ_0(−1)^{⟨·,b⟩}` makes the fold's small lattice a vanishing datum** — merge rigidity, fold by fold.

**Θ12.3 The class polynomials and the linear system** `[P]`. For a class `[α]` of `𝒜` modulo `Λ` put `w_{[α]}(b) := Σ_{α' ∈ [α]}Φ_{α'}χ_0(α' − α)(−1)^{(α'−α)·b}`. By the
matching theorem (Θ2.2), **`b` is a certificate lift iff `w_{[α]}(b) = 0` for every class.** Hence:
- a **singleton class** (`w ≡ Φ_α ≠ 0`) makes every lift of the fold safe;
- a **two-element class** `\{α, α + γ\}`, `γ ∈ Λ ∩ B`: `w(b) = Φ_α + Φ_{α+γ}χ_0(γ)(−1)^{γ·b}`. If `Φ_{α+γ} ≠ ±Φ_α`, every lift is safe. If `Φ_{α+γ} = ±Φ_α`: for `γ` even
  (all coordinates) the class vanishes on all lifts or on none; for `γ` odd it vanishes exactly on the affine hyperplane `γ·b ≡ c_γ \pmod 2`;
- classes of size `≥ 3` give Walsh polynomials of higher degree in `b`.
> **Therefore the certificate lifts of a fold lie in the affine subspace `A := \{b : γ·b ≡ c_γ\ \text{for every cancelling two-class with odd } γ\}`, which is empty as soon
> as the system is inconsistent or any two-class fails to cancel.** The global flip `b ↦ b + 1` fixes `A` (every `γ ∈ 𝒜 − 𝒜` has `Σγ_i ≡ 0 \pmod 4`, so `γ·1 = 0`), as it must,
since `b` and `b + 1` are the same configuration.
*Reading.* A two-class cancels only if the relation `γ` carries a monomial of `Φ` to one with the **same coefficient up to sign** — in practice a monomial related to it by the
symmetry of `Φ` (a transposition of two points, the merge or couple relations) — because the coefficients of `Φ` (hundreds of distinct values, up to `30208` for seven
pairs by the 2-adic lane's count) make accidental equality rare. So the folds that survive Θ12.3 are those all of whose small relations are **symmetry-shaped**; this is
the user's "no non-symmetric coincidence" at the level of a single fold and a single pair of monomials, and it is a finite linear-algebra test per fold (over `n/8`-fold fewer
objects than configurations, by Γ2). It is also exactly why the near-certificates are lifts of *symmetric* folds (the eighth-turn orbit of Γ3): only there do all the
two-classes cancel on some lifts, and the question is handed to the larger classes.

**Θ12.4 What this does and does not give.** Exact and new as an organising principle; it proves `(Core₂)` for every fold with a singleton or a non-cancelling two-class, which
is the relation-free regime and well beyond it, with no `2`-adics; it reduces the rest to a finite system per fold. It does not bound the larger classes, which is where
`(MR)` lives. **The prize is not proved.**

## Θ13. Second-moment pinning: the needed value is minus half the unpaired cosine sum minus a defect, and `(Refl-4)` is `Ξ(y) + Ξ(z) ≠ 0` `[P]` (2026-10-04, later; symbolic)

**Θ13.1** `[P]`. From §8.3, `𝒞^* = e_2(y) + n_1 − 1 − s_{21}(y)\,a/Q_1 = e_2 + n_1 − 1 − s_{21}/δ`, `δ := e_1 − R = Q_1/a` the velocity defect. Put
> **`Ξ(y) := \dfrac{s_{21}(y)}{e_1(y) − R(y)} − \dfrac{e_1(y)^2}{2} + 1`.**  Then, since `e_2 − e_1^2/2 = −p_2/2` and `p_2(y) = Σ_i y_i^2 = Σ_ic_i + 2n_1`,
> **`𝒞^*(ℍ) = −\tfrac12Σ_{i∈ℍ}c_i − Ξ(y)`.**
So the certificate `𝒞_𝔽 = 𝒞^*(ℍ)` reads `Σ_{𝔽}c_j + \tfrac12Σ_{ℍ}c_i = −Ξ(y)`: **a certificate pins the cosine sum over all reflection pairs of the error set (full orbits
counted twice, unpaired once), i.e. the second power sum of the whole error set, to a function of the unpaired part alone.** For `n_1 = 3`: `Q_1 = s_{21}`, `a = 2 + e_2`,
`Ξ = 3 − p_2/2 = −\tfrac12Σc_i`, `𝒞^* = 0` — the known case.

**Θ13.2** `[P]`. With `z = τy`: `p_2(y) + p_2(z) = 4n_1` and `e_1(y)^2 + e_1(z)^2 = 4|e_1(σ)|^2` (`σ_i = (y_i − iz_i)/2`), so `Ξ(y) + Ξ(z) = −\mathrm{Tr}_τ(𝒞^*)` and
> **`(Refl‑4) ⟺ Ξ(y) + Ξ(z) ≠ 0 ⟺ \dfrac{s_{21}(y)}{δ(y)} + \dfrac{s_{21}(z)}{δ(z)} ≠ 2\big(|e_1(σ)|^2 − 1\big)`,**
the right side being the pair-correlation of the configuration: `2(|Σ_iσ_i|^2 − 1) = 2(n_1^2 − 1) − 2Σ_{i<l}ζ^{−d_{il}}(ζ^{d_{il}} − 1)^2`, `d_{il} = k_i − k_l`, of valuation
`n + 2\min_{i<l}2^{v_2(d_{il})}` when the minimal rung is attained once (§8.7's `2(λ_1μ_1 − 1)` with its valuation made explicit). This is the sharpest "one real equation"
form I know: the two defect ratios of the cosine and sine projections must add up to the pair-correlation of the points. Nothing here bounds either side. **The prize is
not proved.**

**Θ11.6 Calibration against the exact polytope** `[T]` (Galois lane, Γ14, by message; its scratch `newt.py`, `faces7.py`; not run here). The exact support of `Φ_7`:
`442{,}514` monomials, `|α_i| ≤ 4`, every `Σα_i ≡ 2 \pmod 4`, total degree in `[−14, 14]`, `2325` monomials of degree `14`. **Vertices** (sorted types, each with its
negative): `(4,3,2,2,2,1,0)`, `(4,3,2,2,2,0,−3)`, `(4,3,2,2,0,−2,−3)`, `(4,3,2,0,−2,−2,−3)`, `(4,3,0,−2,−2,−2,−3)`, `(4,0,−1,−2,−2,−2,−3)`. Reading against Θ11.2: the
type `(4,3,2,2,2,0,−3)` is my signed vertex `w(ℓ) = (4, 3, −3, 2, 2, 2, 0)` with the two `3`'s of opposite sign (degree `10 ≡ 2`), and the remaining types are its
sign variants — **the quarter-turn kill rule is confirmed**: no vertex of `𝒩(Φ_7)` has degree `16` (the whole top layer of `𝒩(Π)` with `ε_{(2)} = ε_{(3)}` is killed), and
in those directions the polytope recedes to **`(4,3,2,2,2,1,0) = w − e_{(3)} − e_{(6)}`** of degree `14`, a vertex I could not derive by hand. The corners `(4,4,…)` and `(4,−4,…)`
are empty (consistent: `𝒩(Q_2)`'s `(2,2,2)` plus `𝒩(Q_1)`'s `(2)` never gives `(4,4)`), so along every pair direction the polytope recedes from the cube. Faces in directions
`ℓ ∈ \{−1,0,1\}^7`: `e_1`-face `17{,}898` monomials, `e_1 ± e_2` faces `3{,}112` each; the `e_1`-face polynomial (point `1` at infinity) vanishes iff the other six points contain
two antipodal pairs — the threshold of `Φ_7` itself, as the bilinear form `\mathrm{in}_{σ_1^4}Φ = −[a'_z(e_2'a' + e_1'b') + a'(e_2'^{z}a'_z + e_1'^{z}b'_z) + 2(n_1−1)a'a'_z]`
in the other points' Pell data predicts; for `Φ_5` the `e_1`-face (`452` monomials, the cofactor's size) vanishes with one pair.
Census at `64` (same message): **`v(G'') − P ≤ −4` on all `45{,}760` seven-pair orbits**, `P := Σ_{i<l}2^{v_2(k_i−k_l)}`, the maximum attained on the failing lifts (`v = 228`,
`P = 232`), `≤ −36` on every passing orbit, and `= +20` exactly for five pairs at `32` and `64`: the Łojasiewicz bound (Ł) of Θ10 holds at `64` with `B(7) ≤ −4`, `B(5) = 20`
`[T]`. And **the alternating band sum (the trace criterion, Θ8/§97) vanishes on `68` seven-pair orbits at `64`** `[T]`: it is not a universal sufficient condition; the 2-adic
lane's `328` samples missed these orbits.
Status of Θ11 after calibration: Θ11.1 (face lemma) and Θ11.5 (edge factors, pure couple families) stand; Θ11.2's vertex structure is confirmed and completed by the receded
vertex; the next faces to read off the exact support are the two-pair faces (top pair + bottom pair: predicted `(1 + u_{top})(1 + u_{bot})^2`; a pair at positions `(2),(3)`: the
receded face, unpredicted) and the five-fold-tie face of the near-certificate direction `(a,a,a,a,a,b,b)`, whose cyclotomic factors in the point ratios decide that family at
every conductor. **The prize is not proved.**

**Θ11.7 Block faces: the face polynomial of a two-block direction in closed form, and the near-certificate family is never a vanishing datum** `[P]` (by hand, 2026-10-04,
later; Newton's initial forms × Newton's identities × the antipodal theorem).

*Setting.* A direction `ℓ` with two **blocks**: a pair `T_2 = \{p, q\}` of weight `b` and a block `T_5` of the other five points of weight `a`, `|b| > |a|`, signs `ε_b, ε_a`.
This is the only kind of direction orthogonal to the near-certificate lattice of Γ3 (`Λ^⊥ = \{(a,a,a,a,a,b,b)\}`: the eighth-turn orbit plus the lone point tied by
`e_1 + e_{33} + e_{17} + e_{49} − 4e_9`, and the `τ`-pair), and more generally of every lattice `Λ ⊂ \{γ : Σ_{T_5}γ_j = 0,\ γ_p + γ_q = 0\}`. Write `u_j := σ_j^{ε_a}` on `T_5`,
`σ_{T_5} := ∏_{T_5}σ_j`.
*The face of `𝒩(Q_2)`.* The monomials maximising `b(α_p + α_q) + aΣ_{T_5}α_j` are, from `e_3·a` with the triple `(p, q, j)` and the missing coordinate `m`, `j ≠ m ∈ T_5`
(value `4b + 5a`, coefficient `(−1)^{n_1−1} = 1`), the five with `j = m` together with `e_2·b`'s `(p,q)·∏y` (same monomial `σ_p^2σ_q^2σ_{T_5}`, coefficient `5·1 + (−1)^{n_1} = 4`);
every other type has smaller value (`3b + 6a`, `2b + 7a`, …). So, with `ε_a = ε_b = +`,
> `(Q_2)_F = σ_p^2σ_q^2\,σ_{T_5}\Big[Σ_{j ≠ m}\frac{σ_j}{σ_m} + 4\Big] = σ_p^2σ_q^2\,σ_{T_5}\big[e_1(u)\,e_1(u^{−1}) − 1\big]`.
*The face of `𝒩(Q_1)`.* From `e_1·a` with `j ∈ \{p,q\}` and `m ∈ T_5` (value `3b + 4a`):
> `(Q_1)_F = σ_pσ_q(σ_p + σ_q)\,σ_{T_5}\,e_1(u^{−1})`.
*The face of `Φ`.* `(F)_F = (Q_2)_F` (its value `4b + 5a` beats `3b + 4a`), `τ` multiplies each face by a common phase (all its monomials have one total degree), and
`Φ_F = (1 − i^{|w|})Π_F` with `|w| = 7ε_b + 9ε_a`: **the face survives iff `ε_a = −ε_b`** (then `|w| ≡ 2`); with `ε_b = +, ε_a = −` the same formulas hold with `u_j = σ_j^{−1}`. Hence
> **`Φ_F ∝ (σ_p + σ_q)\,\big[e_1(u)e_1(u^{−1}) − 1\big]\,e_1(u^{∓1})·(\text{monomial})`.**
*On a component* of `𝕋_{Λ,χ}` the block points are `σ_j = ω_jσ_0` with `ω_j` roots of unity (of order `≤ 16` for box relations) and `σ_q = ω'σ_p`, so
`e_1(u)e_1(u^{−1}) = |Σ_{T_5}ω_j|^2` and `e_1(u^{−1}) = σ_0^{−1}\overline{e_1(ω)}`; `e_1(ω) ≠ 0` because five roots of unity of `2`-power order never sum to zero (the
antipodal theorem: a vanishing sum has even length). Therefore, by the face lemma Θ11.1:
> **a two-block family is a vanishing datum on a component only if the pair merges (`ω' = −1`) or `|Σ_{j ∈ T_5}ω_j| = 1`.**
*The near-certificate family.* Its components have `ω_{33} = ε_1 i`, `ω_{17} = ζ_8^{a}` (`a` odd), `ω_{49} = ε_2 iζ_8^{a}`, `ω_9 ∈ μ_{16}`, `ω' = ±i`, so
`Σ_{T_5}ω = v + ω_9` with `v = √2(ζ_8^{ε_1} + ζ_8^{a+ε_2})`, `|v|^2 = 4 ± 2√2`, and `|v + ω_9|^2 = 1` would need `\mathrm{Re}(\bar vω_9) = −2 ∓ √2`, i.e.
`\cos φ_1 + \cos φ_2 = −√2 ∓ 1` for two multiples `φ_1, φ_2` of `π/8`; the `+` case is below `−2`, and in the `−` case `1 − √2` is not a sum of two numbers from
`\{0, ±1, ±√2/2\}` while the `\cos(π/8), \sin(π/8)` terms are irrational over `ℚ(√2)` and can only cancel to `0`. **So no component of the near-certificate family, at any
conductor and for any sign character, is a vanishing datum: `(MR_7)` holds on that family** — the family on which the `2`-adic lanes' near-certificates sit and the only
family of Θ5.6′ exhibited so far. (Hypotheses: the hand computation above, to be checked by the Galois lane on the exact support; and that `Λ^⊥` contains a direction with
the pair strictly above the block and opposite signs, true when `Λ` has rank `≤ 5` — the rank of the lattice read off by the 2-adic lane.)

**Θ11.8 The block-factor program** `[D]`. The computation generalises verbatim: for a direction with blocks `T_1 > T_2 > ⋯` of tied weights, the face of `𝒩(Q_1)` and
of `𝒩(Q_2)` is determined by where the doubled coordinates (`1` for `Q_1`, `3` for `Q_2`) and the zero coordinate fall, and **the face polynomial of `Φ` is a product of block
factors**: `e_1(u_T)` or `e_1(u_T^{−1})` for a block carrying one doubled or the zero coordinate, `e_3(u_T)` for a block carrying all three doubled coordinates,
`|e_1(ω_T)|^2 − 1`-type factors when a block carries both a doubled and the zero coordinate, and the merge factor `1 + u` for a pair at the top or bottom (Θ11.5) — times
`(1 − i^{|w|})`, which the choice of block signs makes `2` whenever there are at least two blocks. On a component every factor is an explicit symmetric function of the
block's roots of unity, and its vanishing is a vanishing-sum statement decided by the antipodal theorem: `e_1 = 0` and `e_{t−1} = 0` mean antipodal pairs in the block (merges),
`e_3 = e_t\overline{e_{t−3}}` reduces to `e_1` for `t = 4` and to `e_2 = 0 ⟺ e_1^2 = p_2` for `t = 5`, and `|e_1|^2 = 1` is the modulus-one condition above. **`(MR_{n_1})` is
therefore reduced to a finite list of block-factor equations in roots of unity of order `≤ 16`, one per block type**, with no `2`-adics, no horizon and no census; the
remaining work is to write the factor table for all block types (a symbolic computation on the Pell expansions) and to treat the exceptional root-of-unity patterns that solve
a modulus-one equation by a second direction. **The prize is not proved.**

**Θ11.9 Kronecker closes the modulus-one case, and the Galois lane's verification** `[P]`/`[T]` (2026-10-04, later).
*Kronecker.* On a component the block condition of Θ11.7 is the algebraic identity `e_1(ω)\,e_1(ω^{−1}) = 1` with `ω_j` roots of unity; since every embedding of a
cyclotomic field commutes with complex conjugation and `ω^{−1} = \bar ω`, the algebraic integer `s := e_1(ω) = Σ_{j∈T}ω_j` has `|s^{(σ)}| = 1` in **every** embedding, so by
**Kronecker's theorem `s` is a root of unity**, `s = η ∈ μ_{16}` (it lies in `ℚ(ζ_{16})`). Then `Σ_{j∈T}ω_j − η = 0` is a vanishing sum of `|T| + 1` roots of unity of `2`-power
order, hence antipodally balanced (L10.1): `|T|` is odd and **`T` consists of `(|T|−1)/2` antipodal pairs and one point `ω_{j_0} = η`** — merges. So the exceptional patterns of
Θ11.7 do not exist: **every two-block family (a pair strictly above an odd block) is a vanishing datum only on its merge components, for every root-of-unity pattern.** The
same argument disposes of every block factor of the form `|e_1(ω_T)|^2 − 1`, and of `e_2(ω_T) = 0 ⟺ e_1(ω)^2 = p_2(ω)` (a vanishing sum of `t^2` roots of unity) — each block
factor equation is a vanishing-sum-of-roots-of-unity statement and the antipodal theorem lists its solutions.
*Verification on the exact support* (Galois lane, Γ14.5, harness check `m'`, by message): the face in direction `(6,6,−5,3,2,1,1)` is exactly `2(1 + u_{12})(1 + u_{67})^2` times a
monomial (coefficients `2, 4, 2 ⊗ 1, 1`), as Θ11.5 predicts; with the bottom pair negative the same with sign `−`; `(6,6,−5,3,2,−2,−2)` gives `2(1+u_{12})(1 − σ_5^2(σ_6+σ_7)^2)`,
whose second factor is a modulus-one condition on `σ_6 + σ_7` that `2`-power torsion cannot satisfy (a three-term vanishing sum); the receded faces of killed ties
`(6,4,4,2,1,−1,−3)`, `(6,4,4,2,2,−1,−3)`, `(6,4,4,2,1,−3,−3)`, `(6,4,4,−1,−1,−2,−3)` are `−2(1+u_{23})(1 − σ_5^2σ_6^2)`, `2(1+u_{23})`, `−2(1+u_{23})(1+u_{67})`,
`2(1+u_{23})(1+u_{45})^2` — merge factors throughout, with the mirror relation `σ_6 = ±σ_5^{−1}` (never admissible, `k_6 ≡ 3`) as the only other zero; and on the
three-dimensional family `σ_{17} = ζ_8^{odd}σ_1`, `σ_{33} = ±iσ_1`, `σ_{49} = ±iσ_{17}`, `σ_{37} = ±iσ_5`, with `σ_1, σ_5, σ_9` free (`32` sign cosets), **every face exposed by
the directions `(a,a,a,a,b,b,c)` is nonzero on all `32` cosets** — the face lemma then gives `Φ_7 ≢ 0` on each, i.e. the couples-plus-lone-point family is not a certificate
family at any conductor for any sign pattern `[T]`, which is Θ11.7's conclusion extended to the lone point free.
*Status of `(MR_7)` after this.* Proved: couple-free lattices whose rational span contains no edge direction of `𝒩(Φ_7)` (vertex faces, Θ11.1); pure couple lattices (Θ11.5);
two-block families, the near-certificate family included (Θ11.7 + Θ11.9, verified Γ14.5). Remaining, both finite and symbolic: lattices whose rational span contains a
linked edge direction of `𝒩(Φ_7)` — the edge polynomial along it must be divisible by `u^m − ε`, which the edge list of the exact support decides — and the general block
structures of Θ11.8, each a product of block factors with the antipodal theorem listing their zeros. **The prize is not proved.**

## Θ14. The universal case: the face formula for every direction and every `n_1`, and the one lemma it leaves `[P]`/`[C]` (2026-10-04, later; symbolic)

*Asked to work in the general universal case and stop studying subcases. Everything below is for every odd `n_1 ≥ 5` and every lattice at once.*

**Θ14.1 Setting.** A direction `ℓ ∈ ℝ^{n_1}` with all `ℓ_i ≠ 0` and no anti-ties (`|ℓ_i| = |ℓ_j| ⟹ ℓ_i = ℓ_j`; anti-ties `e_i + e_j ∈ Λ⊗ℚ` need `k_i + k_j ≡ 0 \pmod{n/8}`,
impossible with `k ≡ 1 \pmod 4` for `n ≥ 16`) partitions the points into **blocks** of equal weight; `T_{max}`, `T_{min}` are the top and bottom blocks, `ε_T` the sign of a block,
`u_i := σ_i^{ε_i}`, `σ^ε := ∏σ_i^{ε_i}`, and `e_3^{top}(u) := Σu_J` over the `3`-subsets `J` of maximal weight — a product of block functions: `e_3(u_{T_1})` if `|T_1| ≥ 3`,
`u_{T_1}e_1(u_{T_2})` if `|T_1| = 2`, `u_{T_1}e_2(u_{T_2})` if `|T_1| = 1 ≤ |T_2| − 1`, `u_{T_1}u_{T_2}e_1(u_{T_3})` if `|T_1| = |T_2| = 1`. On a torsion coset component the points of a
block are `σ_j = ω_jσ_T` with `ω_j` roots of unity; since every relation has coefficients `≤ 2d = 8` (Θ2.1), **`ω_j ∈ μ_{16}`, and a block is Klein-free (`ω_j ≠ ±ω_k`) on every
admissible component, hence of size at most `8`.** This bound is uniform in `n_1`.

**Θ14.2 The face formula** `[P]` (the computation of Θ11.7 for an arbitrary direction). *Case A: the third-largest weight exceeds the minimum.* The `ℓ`-maximal monomials of
`Q_1 = e_1a + b` come from `e_1·a` with `S = \{m\}`, `m ∈ T_{min}`, and the doubled point `j ∈ T_{max}`; those of `Q_2 = e_3a + e_2b` from `e_3·a` with `S = \{m\}` and a
maximal-weight triple; `b` and `e_2b` fall short. Hence
> **`(Q_1)_F = (−1)^{n_1−1}σ^ε\,e_1(u_{T_{max}})\,e_1(u_{T_{min}}^{−1})`, `(Q_2)_F = (−1)^{n_1−1}σ^ε\,e_3^{top}(u)\,e_1(u_{T_{min}}^{−1})`,**
> **`Φ_F = (1 − i^{|w|})\,i^{φ}\,σ^{2ε}\;e_3^{top}(u)\;e_1(u_{T_{max}})\;e_1(u_{T_{min}}^{−1})^2`,**
`|w| = 2Σ_iε_i + Σ_{J}ε − 2ε_{T_{min}} + ε_{T_{max}}` (so the face **survives iff `|w| ≡ 2 \pmod 4`**, a condition on the block signs only). *Case B: at most two
coordinates lie above the bottom block.* Then `e_2b` ties with `e_3a` and the bottom-block factor becomes a bracket: `u_{T_1}\big[e_1(u_{T_{min}})e_1(u_{T_{min}}^{−1}) − 1\big]`
for one or two points above (`|T_1| ∈ \{1,2\}` with `T_{min}` the rest; Θ11.7), `u_1\big[e_2(u_T)e_1(u_T^{−1}) − e_1(u_T)\big]` for one point above one block `T`, and
`e_3(u)e_1(u^{−1}) − e_2(u)` for a single block (inadmissible for `n_1 ≥ 3`). All of this is the product rule for initial forms applied to the Pell expansions; nothing else enters.

**Θ14.3 The universal reduction** `[P]`. Let `Λ` be admissible, `𝕋` a component of `𝕋_{Λ,χ}`, and `ℓ ∈ Λ^⊥` a direction with `|w| ≡ 2 \pmod 4`. By the face lemma, `Φ ≡ 0`
on `𝕋` forces the face polynomial to vanish on `𝕋`, i.e. **some block factor vanishes at the component's root-of-unity pattern**: `e_1(ω_{T_{max}}) = 0`, `e_1(ω_{T_{min}}) = 0`,
a factor of `e_3^{top}` (an `e_1`, `e_2` or `e_3` of a block), or a case-B bracket. Now: `e_1(ω_T) = 0` is a vanishing sum of `2`-power roots of unity, antipodally balanced, so `T`
contains an antipodal pair — a merge component, excluded; the brackets `|e_1(ω_T)|^2 = 1` and `e_2(ω_T)\overline{e_1(ω_T)} = e_1(ω_T)` give, by Kronecker (Θ11.9), that `e_1(ω_T)`
resp. `e_2(ω_T)` is a root of unity, i.e. a vanishing sum of `|T| + 1` resp. `\binom{|T|}{2} + 1` roots of unity. Therefore:
> **Merge rigidity `(MR_{n_1})` holds, for every `n_1`, on every lattice admitting a surviving direction, as soon as Lemma E below holds for the blocks that the direction puts in
> the top three positions and in the brackets.** The choice of direction is free when `Λ^⊥ = \operatorname{span}\{1_T\}` (block-balanced lattices: `\dim Λ^⊥ =` number of blocks);
> one then puts the smallest block on top, which makes `e_3^{top}` a product of `e_1`'s, `e_2` of a block of size `≤ 3`, or `e_3` of a block of size `3` or `4` — all nonvanishing — unless
> every block has size `≥ 5` or the partition is `(n_1 − 1) + 1`.

**Θ14.4 Lemma E** (the universal residual). *For a Klein-free set `ω_1, …, ω_t ∈ μ_{16}` (`ω_j ≠ ±ω_k`), `t ≤ 8`: (i) `e_1(ω) ≠ 0`; (ii) `e_2(ω) ≠ 0` for `t ≥ 3`; (iii) `e_3(ω) ≠ 0`
for `t ≥ 4`; (iv) `e_2(ω)` is not a root of unity for `t ≥ 3`.* Proved parts `[P]`: (i) by the antipodal theorem (odd `t`: parity; even `t`: a matching is a merge). (ii)–(iii) for
`t ≤ 4`: `e_2 = e_3\overline{e_1}` at `t = 3`; at `t = 4`, `e_2 = 0` forces the complementary matching `ω_1ω_2 = −ω_3ω_4`, `ω_1ω_3 = −ω_2ω_4`, whose quotient gives `ω_2^2 = ω_3^2`, a Klein
coincidence, and `e_3 = e_4\overline{e_1}`. (ii)–(iii) whenever `\binom tk` is odd: all `ω_j ≡ 1` modulo the prime above `2`, so `e_k(ω) ≡ \binom tk \pmod π` — by Lucas this covers
`t = 7` (`21, 35`) and `e_2` at `t = 6` (`15`). **Open `[C]`: `e_2` at `t ∈ \{5, 8\}`, `e_3` at `t ∈ \{5, 6, 8\}`, and (iv) at `t ∈ \{6, 8\}`** — where the first digit is even
(`10, 28; 10, 20, 56`) and the statement is a second-digit one on the simplest possible object, a single elementary symmetric function of at most eight sixteenth roots of unity:
a finite check (at most `\binom 8t2^t ≤ 1792` sign patterns per size), and the natural target for the lanes' digit methods or for a direct antipodal-matching argument on
`k`-subset sums in `ℤ/16`.

**Θ14.5 What is universal and what remains** `[P]`/`[D]`. *Universal and proved:* the face formula Θ14.2 for every `n_1` and every direction; the reduction Θ14.3; and hence, for
every `n_1`, merge rigidity on every block-balanced lattice whose partition is not `(n_1−1)+1` with `n_1 − 1 ∈ \{6, 8\}` and not all-blocks-`≥ 5` with a smallest block of size
`5`, `6` or `8` — in particular **for `n_1 = 7` every block-balanced lattice except the shape `6 + 1`, and for `n_1 = 9` every one except `8 + 1`**, with no census and no `2`-adics.
*Remaining, both independent of `n_1`:* (a) Lemma E's open cases — one finite table; (b) lattices with `\dim Λ^⊥ <` number of blocks (linked relations that constrain the block
weights), where the direction's order and signs are not free and a killed direction needs the receded face, whose formula is the sub-maximal terms of the same Pell expansions
(not computed here); the one-dimensional case (`\operatorname{rank}Λ = n_1 − 1`) is the only one where no freedom at all is left. **The prize is not proved.**

**Θ14.6 Lemma E proved** `[P]` (by hand; the method is the antipodal theorem in the form `(x^8 + 1) \mid C_k(x)`). Write `ω_j = ε_jζ_{16}^{ā_j}` with `ā_j ∈ \{0,…,7\}`
distinct (Klein-free) and `ε_j = ±1`, and `C_k(x) := Σ_{|J|=k}ε_J x^{Σ_Jā}` (so `e_k(ω) = C_k(ζ_{16})`); `e_k(ω) = 0` iff `(x^8+1) \mid C_k` iff the signed counts `c(s)` of `k`-subsets with
integer sum `s` satisfy `c(s+8) = c(s) − c(s−8)` for all `s` (the quotient has degree `≤ 7k − 8`). Rotations `ω ↦ ζ_{16}ω` and the Galois twists `ω ↦ ω^m` preserve vanishing,
so a set may be moved by translations of `ℤ/8` and multiplication by `(ℤ/8)^×`.
- *`e_2`, `t = 5`* (`\binom52 = 10`, first digit silent). `c(6) = c(7) = 0` and `c(s) = c(s+8)` for `s ≤ 5`. `c(7) = 0` with the four complementary pairs `\{0,7\},\{1,6\},\{2,5\},\{3,4\}`
  forces `Ā` to contain exactly two full complementary pairs and one extra point `e`; in each of the six cases, `c(6) = 0` pins `e`, and then `c(8)` is a single `±1`
  (`\{0,7,1,6,5\}: c(8) = ε_1ε_7`; `\{0,7,2,5,3\}: ε_3ε_5`; `\{0,7,3,4,e\}, e ∈ \{1,5\}`; `\{1,6,2,5,e\}, e ∈ \{0,4\}: ε_2ε_6`; `\{1,6,3,4,7\}: ε_1ε_7`; `\{2,5,3,4,1\}: ε_3ε_5`) against
  `c(0) = 0`. Contradiction. Hence **`e_2(ω) ≠ 0` and, by `e_3 = e_5\overline{e_2}`, `e_3(ω) ≠ 0` for `t = 5`.**
- *`t = 8`* (`Ā = ℤ/8`). `e_2`: `c(6) = ε_0ε_6 + ε_1ε_5 + ε_2ε_4` is a sum of three `±1`'s, never `0`. `e_3`: `c(18) = ε_5ε_6ε_7` (one triple) must equal `c(10) − c(2) = c(10)`, a sum
  of six `±1`'s (`\{037\},\{046\},\{127\},\{136\},\{145\},\{235\}`), which is even. Contradiction.
- *`e_3`, `t = 6`* (`\binom63 = 20`). Up to translation and units the removed Klein pair is `\{0,1\}`, `\{0,2\}` or `\{0,4\}`. For `Ā = \{2,…,7\}` the residue class `s ≡ 4 \pmod 8` holds
  `N(12) = 3` triples, odd; for `\{1,3,4,5,6,7\}` the class `s ≡ 0` holds `N(8) + N(16) = 3`; the first digit kills both. For `Ā = \{1,2,3,5,6,7\}` every residue class is even and
  the signed system must be solved: with `ε_1 = 1` and `a,b,c,d,e := ε_2,ε_3,ε_5,ε_6,ε_7`, the equations `c(9) = c(17) = 0`, `c(11) = c(3) = 0`, `c(8) = c(16)`, `c(12) = c(4) = 0` read
  `ad = −bc`, `e = −ad`, `ac = bde`, `cd = −abe`, whose first three give `d = a`, `c = −b`, `e = −1`, and then the fourth reads `−ab = ab`. Contradiction.
- *`e_2`, `t ∈ \{6, 7\}` and `e_3`, `t = 7`:* `\binom62 = 15`, `\binom72 = 21`, `\binom73 = 35` are odd — first digit. *`t ≤ 4`:* Θ14.4.
> **Lemma E (i)–(iii) holds for every Klein-free subset of `μ_{16}`, i.e. for every block that can occur, for every `n_1`.** ((iv) is needed only in case B3 with the block of size `n_1 − 1`;
> it holds by parity for sizes `3, 4, 5, 8` (`\binom t2 + 1` odd) and is not needed below.)

**Θ14.7 The kill rule in block form, and the universal theorem** `[P]`. With all signs positive, `|w| = 2n_1 + 3 + 1 − 2 ≡ 0 \pmod 4` for odd `n_1`: **every top face is killed in
the all-positive direction** (the Galois lane's "no vertex of degree `16`"). Flipping the sign of a whole block `T` changes `|w|` by `2(\#(J ∩ T) + [j_{max} ∈ T])` modulo `4`, so the
top face can be made to survive iff some block has that count odd: **iff the top block is a pair, or the top two blocks are singletons.** When the lattice is block-balanced the
order is free, so a surviving direction exists iff the partition contains a pair or two singletons; and in a surviving direction the block factors are `e_1` of blocks and the
case-B brackets only (`e_3^{top} = u_{T_1}e_1(u_{T_2})` or `u_1u_2e_1(u_{T_3})`), which never vanish on Klein-free blocks (antipodal theorem; Kronecker for the brackets). Hence
> **Theorem.** *For every odd `n_1 ≥ 5`, every admissible block-balanced lattice whose couple partition contains a pair or two singleton points is not a vanishing datum of
> `Φ_{n_1}` on any component outside its merge components.* No census, no `2`-adics, no `n_1`-dependence: the face formula Θ14.2, the antipodal theorem and Kronecker.
For `n_1 = 7` this covers every block-balanced partition except `4+3`, `3+3+1`, `6+1` (and the inadmissible `7`); for `n_1 = 9` all except `5+4`, `6+3`, `3+3+3`, `4+4+1`, `5+3+1`,
`8+1`, `9`.

**Θ14.8 What the universal case still lacks** `[D]`. Two things, both one symbolic computation on the same Pell expansions: (a) the **receded face** — the second layer of
`𝒩(Π)` in a killed direction (every partition with no pair and at most one singleton; the Galois lane's extracted examples of killed ties all receded to merge factors, and its
point-at-infinity face has the two-antipodal-pair threshold, which settles `6+1` for `n_1 = 7` `[T]`); (b) lattices with `\dim Λ^⊥ <` number of blocks, where the linked relations fix
the block order and signs and the same two formulas (top face or receded face) apply with no choice. With (a) and (b) in hand the face lemma proves `(MR_{n_1})` for every `n_1`
and every lattice; the elementary symmetric functions that can appear in a receded face are `e_k` with `k ≤ 4` of blocks of size `≤ 8`, so Lemma E's method decides them.
**The prize is not proved.**

## Θ18. The uniform symbolic core: the receded face is one Schur character, the block expansion separates, and merge rigidity becomes pole descent on the four holes `[P]`/`[T]`/`[D]` (2026-10-04, evening)

*Worked from the desired last line backwards. The face tables of Θ14–Θ16 are coefficients of two general identities, not separate phenomena. First, the first face surviving the quarter-turn kill in the all-positive direction is one Schur polynomial for every odd `n_1`. Second, the four-character block polynomial of Θ16 factors into two one-character parity polynomials. Combined with the four-hole law Θ17, this turns the remaining classification into a precise pole-descent lemma.*

**Θ18.1 The receded Schur face** `[P]`. Put `n := n_1 = 2m+1`, scale all points by
`σ_i = T x_i`, and write `δ := Σ_i x_i^{-1}∂_{x_i}`. Set
> `A := e_1e_{n-1} − e_n`, `A_- := e_1e_{n-3} − e_{n-2}`,  
> `B := e_3e_{n-1} − e_2e_n`, `C := e_3e_{n-3} − e_2e_{n-2}`

in the alphabet `x = (x_1,…,x_n)`. Directly from the Pell sums
`a = Σ_j2^{m-j}e_{2j}`, `b = −Σ_j2^{m-j}e_{2j+1}`, with
`Q_1 = e_1a+b` and `F = (e_3+(n−1)e_1)a+(e_2+n−1)b`,
> `Q_1(y) = T^nA + T^{n-2}q + O(T^{n-4})`, `q := δA + 2A_-`,  
> `F(y) = T^{n+2}B + T^nf + O(T^{n-2})`, `f := δB + 2C + (n−1)A`.

For `z_i = i(Tx_i−T^{-1}x_i^{-1})`, homogeneity gives
`Q_1(z) = i^n(T^nA−T^{n-2}q+…)` and
`F(z) = i^n(−T^{n+2}B+T^nf+…)`. Therefore the `T^{2n+2}` term of
`Φ = F(y)Q_1(z)+Q_1(y)F(z)` cancels and
> **`[T^{2n}]Φ(Tx) = 2i^nH_n(x)`, `H_n := Af−Bq`.**

The derivation terms cancel by the elementary identities for `δe_k`, and dual Jacobi–Trudi gives
> **`H_n = s_{\lambda_n}(x)`, `λ_n := (4,3,2^{\,n-4},1,0)`,**
> **`s_{\lambda_n} = det\!\begin{pmatrix}
e_{n-1}&e_n&0&0\\
e_{n-3}&e_{n-2}&e_{n-1}&e_n\\
1&e_1&e_2&e_3\\
0&0&1&e_1
\end{pmatrix}`.**

Thus the receded face is a single irreducible `GL_n` character, not an unexplained `442\,514`-term cloud. Its Weyl numerator is the alternant with exponent set
> **`E_n = \{0,2,4,5,…,n−1,n+1,n+3\} = \{0,…,n+3\}\setminus\{1,3,n,n+2\}`.**

Equivalently, away from coincidences,
`H_n(x)=0` iff the `n×n` generalized Vandermonde
`det(x_i^e)_{i,e∈E_n}` vanishes, iff there is a nonzero polynomial supported on `E_n` that vanishes at all `x_i`. This is the completed-configuration statement in one determinant: multiplying `∏(X−x_i)` by one cubic and killing the four missing coefficients `1,3,n,n+2`.

`[T]` Exact support checks: for `n=5`, `H_5 = ∏_{i<j}(x_i+x_j)` (`291` terms), the known five-point factor; for `n=7`, `H_7` has exactly the `2325` monomials of the total-degree-`14` face of `Φ_7`, coefficient for coefficient, with multiplier `2i^7 = −2i`. Exact evaluations at two integer alphabets verify the same identity for `n=9,11`; those evaluations are checks, while the Pell/Jacobi–Trudi derivation is uniform.

**Θ18.2 The unit-circle norm form** `[P]`. If all `x_i` lie on the unit circle and `E := e_n(x)`, then `e_{n-k}=E\,\overline{e_k}`. Factoring `E` from the first two rows of the determinant above yields
> **`H_n/E^2 = |e_3−e_1e_2|^2 − (|e_1|^2−1)^2`.**

So the universal receded face is exactly the difference of the two squared quantities that occur throughout the certificate:
the three-body hook `s_{21}=e_1e_2−e_3` and the pair correlation `|e_1|^2−1`. The face equation is the norm-one equation
`|(e_3−e_1e_2)/(|e_1|^2−1)|=1`; this explains why Kronecker closes the four-point residuals in Θ16.6, and why a purely archimedean inequality cannot close the general case.

**Θ18.3 Block Fourier separation** `[P]`. The character-balanced block polynomial of Θ16 factorises further. For a block `T` and `x_i=u_i^{-1}`, define
> `A_{s,T}:=∏_{i∈T}(x_i^2−s√2x_i+1)`,  
> `B_{s',T}:=∏_{i∈T}(x_i^2−is'√2x_i−1)`,
> `U_T^a:=\frac12Σ_{s=±1}s^aA_{s,T}`, `V_T^b:=\frac12Σ_{s'=±1}s'^bB_{s',T}` (`a,b∈\{0,1\}`).

Since `g_{ss'}(x)=−(x^2−s√2x+1)(x^2−is'√2x−1)`,
> **`G_T^{\,s^a{s'}^b}(x_T) = (−1)^{|T|}U_T^a(x_T)V_T^b(x_T)`.**

Moreover
> `U_T^0 = Σ_{j even}2^{j/2}Σ_{|J|=j}x_J∏_{i∉J}(1+x_i^2)`,  
> `U_T^1 = −Σ_{j odd}2^{j/2}Σ_{|J|=j}x_J∏_{i∉J}(1+x_i^2)`,

and analogously `V_T^b` with `1+x_i^2` replaced by `x_i^2−1` and coefficient `(-i√2)^j`. Thus every face and every receded layer is a product of two parity parts of one chord polynomial; the four-character bookkeeping of Θ16 is two independent two-character bookkeepings. This is the symbolic source of the Schur determinants, the merge binomials and the Kronecker norm-one brackets.

**Θ18.4 The unique-pole lemma** `[P]`. Let `Ω⊂μ_{16}` be Klein-free. Join `ω` to `±iω`; because `Ω` contains no antipodal pair, every connected component of this graph has one or two vertices. If `|Ω|` is odd, one component is a singleton: there is `ω∈Ω` with
`iω,−iω∉Ω`. For the block Cayley products of Θ17,
`ρ_T(h)=∏_{\eta∈Ω}(h\eta^{-1}−σ_T)/(h\eta^{-1}+σ_T)`,
the pole `σ_T=−hω^{-1}` then occurs in the `h`-summand and in no other `h'∈μ_8^{prim}` summand. Since the total number of points is odd, every block partition has an odd block, hence every block-balanced putative vanishing family has such a unique pole.

At that pole one point is `σ_i=−h`, so `(y_i,z_i)=(−√2,\sqrt2)` after deck normalisation. If the remaining `N=n−1` points have first and third moments
`a=e_1(y_r), c=e_3(y_r), A=e_1(z_r), C=e_3(z_r)`, direct substitution into the moment prefactor of Θ17 gives the residue coefficient
> **`W_h|_{\sigma_i=−h} = −\big(Ac+Ca+2(N−2)aA\big)`.**

For `N=2` this is identically zero (`Φ_3≡0`). For `N=4` it factors, up to a monomial and `2i`, as
> **`∏_{i<j}(σ_i+σ_j)\,(\prod_iσ_i−1)`.**

Hence a unique pole either exposes a merge immediately or descends to one explicit lower moment relation; it cannot disappear by an unspecified cancellation among the other three holes.

**Θ18.5 The final proof, reduced to one symbolic lemma** `[D]`. The complete merge-rigidity proof now has the following case-free target.

> **Hole-rigidity lemma.** Let a torsion coset be parameterised by characters `m_i` and `2`-power phases `ω_i`, with no identity `σ_j=−σ_i`. If  
> `Σ_{h∈μ_8^{prim}}W_h∏_i(h−σ_i)/(h+σ_i) ≡ 0`  
> in its Laurent function field, then one block contains an antipodal pair.

The proof should be a pole induction. A generic direction gives a unique Newton vertex and is impossible. Ties group equal characters into root-of-unity blocks. An odd block supplies a unique pole (Θ18.4); its residue is the lower moment relation above. Repeating at the remaining poles either produces a merge factor or reaches the four-row Schur determinant Θ18.1. The only delicate case is a chain of quarter-turn couples, where every non-unique pole is shared by exactly two adjacent holes; there the two residues are the two parity factors `U_T^a,V_T^b` of Θ18.3, and their equality is a Kronecker norm-one equation. Proving that this chain terminates in a merge is exactly the symbolic replacement for the `42`- and `652`-term probes and simultaneously handles linked lattices.

What is proved here is the uniform Schur identity, the unit-circle norm form, the complete block Fourier separation, the unique-pole lemma and the residue formula. What is **not** proved is the last sentence of the pole induction for an arbitrary linked chain of quarter-turn couples. Until that hole-rigidity lemma is proved, `(MR)` and `(Core₂)` remain open; isolated full-rank torsion points also still require the index/census branch of Θ4.2. **The prize is not proved.**

### Θ18.6 Corrections: arbitrary conductor, factor-specific balance, and the realizable killed-flat target `[X]`/`[P]`/`[D]` (2026-10-04, latest)

Three shortcuts used above or in Θ14–Θ16 are false in the required generality.

1. **Bounded relation generators do not bound block torsion by `16`** `[X]`. Put `b_i=e_i-e_t` and
   `Λ_t=\langle 2b_i-b_{i+1}\ (1≤i<t-1),\,2b_{t-1}\rangle`. Every generator has coefficients in
   `\{-2,-1,0,1,2\}`, but `Λ_t^{sat}/Λ_t≅ℤ/2^{t-1}`. The component with ratios
   `r_t=1`, `r_i=\zeta_{2^t}^{\,2^{i-1}}` satisfies `r_i^2=r_{i+1}`, `r_{t-1}^2=-1`, is Klein-free, and has
   conductor `2^t`. Thus the `μ_{16}` reduction in Θ14.1 and every use of it as a general linked-lattice theorem are retracted. The correct invariant is the
   `2`-part of the exponent of `Λ^{sat}/Λ`.

2. **Klein-free does not imply that every receded symmetric factor is nonzero** `[X]`. For
   `X=\{1,\rho,\rho^3\}`, `\rho=\zeta_8`, one has
   `3e_3-e_1e_2=0`; its six monomial values pair antipodally although no two variables do. Also
   `e_1^3-2e_1e_2+4e_3=0` on `\{1,i\}`. Therefore Θ16.4's proposed blanket block-factor argument and the corresponding blanket parity-factor sentence in Θ18.5 are retracted. Later coefficients or a different face direction are genuinely necessary.

3. **Slicing coverage does not force a merge-or-block-balanced matroid dichotomy** `[X]`. In seven variables the exact support differences admit a merge-free linked flat with
   `Λ_\mathbb Q=c^\perp`, `c=(1,1,2,2,4,4,5)`, all available directions killed. It is not `K_n`-realisable: its generators imply
   `4(2e_1+e_3-e_5)∈Λ`, contradicting the following augmentation invariant. Realisable non-block-balanced flats nevertheless exist, so block balance itself is not the missing theorem.

The correct conductor-uniform replacement for (2) is the **cyclotomic-balance criterion** `[P]`. If `q=2^m`, `x_i=\zeta_q^{a_i}`,
`P=\sum_\alpha c_\alpha X^\alpha`, and
`A_r=\sum_{\alpha\cdot a\equiv r\pmod q}c_\alpha`, then
> **`P(x)=0` iff `A_r=A_{r+q/2}` for every `0≤r<q/2`.**

Indeed, after collecting exponents modulo `q`, vanishing at `\zeta_q` is divisibility by
`\Phi_q(T)=T^{q/2}+1`. Thus antipodal matching applies to **monomial values**, not necessarily to the variables. Consequences proved uniformly at every `2`-power conductor:
- a polynomial of odd total mass `P(1,\ldots,1)` cannot vanish;
- `e_1` and odd power sums do not vanish on Klein-free sets;
- the two cubic character components of odd block size have odd mass and do not vanish;
- for four Klein-free points, neither `e_1e_2-e_3` nor `e_2e_3-e_1e_4` vanishes. The last assertion is the Kronecker argument of Θ16.6.2 with each displayed `⇔ |e_2|=1` corrected to the sufficient implication `⇒ |e_2|=1`; it is valid at arbitrary `2`-power conductor.

Consequently the strongest present uniform face theorem is `[P]`: a block-balanced component is not contained in `Φ=0`, outside merges, if its partition contains a block of size `2` or at least two singleton blocks. For `n_1=7`, the exact faces and the four-point lemma also settle block-balanced `4+3` at arbitrary conductor; the displayed face
`-2(\sigma_4+\sigma_5)(\sigma_4+\sigma_6)(\sigma_5+\sigma_6)e_1(\sigma_1,\sigma_2,\sigma_3)`
already settles block-balanced `3+3+1`, so its opposite-sign faces are irrelevant.

The extra arithmetic available for linked flats is the **augmentation lemma** `[P]`:
> If `16|n`, `k_i≡1 (mod 4)`, and `4v∈Λ_k`, then `Σ_iv_i≡0 (mod 4)`.

This follows from `0≡(4v)\cdot k≡4Σ_iv_i (mod 16)`. The revised linked-lattice target is:
> **Realisable killed-flat lemma** `[C]`. Let `Λ⊂Λ_k` be support-generated, merge-free, and satisfy the slicing coverage. Let `\mathcal P` be its rational couple partition and
> `R(\mathcal P)=\bigoplus_{B∈\mathcal P}\{x:\operatorname{supp}x⊂B,\ Σ_{i∈B}x_i=0\}`. Then either  
> (i) `Λ_\mathbb Q=R(\mathcal P)` is block-balanced; or  
> (ii) `Λ^\perp` contains a Θ14.2-surviving face direction; or  
> (iii) `Λ` contains `4v` violating the augmentation lemma.

Equivalently, after coordinates `\sigma_i=\omega_i t^{a_i}`, full merge rigidity is the common-zero statement
`V_{\rm 2\text{-}power}(\{C_\nu(\omega)\}_\nu)⊂V(\text{merge factors})` for all coefficients of
`\Phi(\omega t^A)=\sum_\nu C_\nu(\omega)t^\nu`. Initial forms alone do not prove this: some receded factors have admissible zeros, and zero-dimensional cosets have no face direction. The next proof must therefore combine the realizable killed-flat lemma with **factor-specific** cyclotomic balance and, on each exceptional balance, the next coefficient/residue. **The prize is not proved.**

## Θ24. Complementary residues: the four-hole sum is a Lagrange average of one cubic `[P]` (2026-10-04, evening)

*The four-hole law is one rational differential. Moving its poles from the holes onto the configuration points gives an identity, valid for every n, with no Newton fan and no case division.*

**Θ24.1 The cubic weight** `[P]`. On every deep hole `h^4 = -1` one has `h^{-1} = -h^3` and `h^{-2} = -h^2`, so the Laurent weight of Θ17 agrees with the polynomial
> `W_•(X) = -Ω' X^3 + i Ξ_2 X^2 + Ω X + 2(β + β̃)`.

Write `U(T) := W_•(-T)`, that is
> `U(T) = 2(β+β̃) - Ω T + i Ξ_2 T^2 + Ω' T^3`,
and write `p_m = Σ_i σ_i^m`. The same cubic, evaluated on the odd power sums through degree `3`, is
> `B = 2(β+β̃) - 2Ω p_1 + 2 i Ξ_2 p_1^2 + Ω'(4 p_1^3 + 2 p_3)/3`.

**Θ24.2 The residue identity** `[P]`. Let `P(X) = ∏_i(X-σ_i)`, and assume the `σ_i` are nonzero and distinct, `σ_i+σ_j ≠ 0`, and `σ_i^4 ≠ -1`. Set
> `φ(X) = 4 X^3 W_•(X) P(X) / (P(-X) (X^4+1))`.

At a hole, the derivative of `X^4+1` cancels `4X^3`, so `Res_h φ = W_•(h) P(h)/P(-h)`. Since `P(-h) = (-1)^n ∏(h+σ_i)`,
> `Σ_{h^4=-1} Res_h φ = (-1)^n Σ_h W_h ρ(h)`.

At `X = -σ_k` the factor `P(-X)` has a simple zero. Its derivative there equals `-P'(σ_k)`, and
`P(-σ_k) = (-1)^n (2σ_k) ∏_{j≠k}(σ_k+σ_j)`, so
> `Res_{-σ_k} φ = 8 (-1)^n \dfrac{σ_k^4 U(σ_k)}{σ_k^4+1} \prod_{j≠k}\dfrac{σ_k+σ_j}{σ_k-σ_j}`.

At infinity, `4X^3 W_•(X)/(X^4+1) = 4 W_•(X) X^{-1} + O(X^{-5})` and
> `P(X)/P(-X) = (-1)^n \prod_j (1-σ_j u)/(1+σ_j u)`, `u = X^{-1}`.

Each logarithmic factor is `-2 Σ_{l≥0} σ_j^{2l+1} u^{2l+1}/(2l+1)`, so only odd power sums occur:
> `∏_j (1-σ_j u)/(1+σ_j u) = 1 - 2 p_1 u + 2 p_1^2 u^2 - (4 p_1^3 + 2 p_3)u^3/3 + O(u^4)`.

Reading the coefficient of `X^{-1}` gives `Res_∞ φ = 4(-1)^{n+1} B`. The sum of all residues on the sphere vanishes, and therefore
> **`Σ_h W_h ρ(h) = 4B - 8 Σ_k \dfrac{σ_k^4 U(σ_k)}{σ_k^4+1} \prod_{j≠k}\dfrac{σ_k+σ_j}{σ_k-σ_j}`.**

Combined with Θ17,
> **`Φ_n = i^n Σ_k σ_k^2\Big(\prod_{i≠k} c_i\Big) U(σ_k)\prod_{j≠k}\dfrac{σ_k+σ_j}{σ_k-σ_j} - \dfrac{i^n}{2} B \prod_i c_i`.**

The identity was checked by exact polynomial reduction modulo `X^4+1` at integer alphabets of lengths `2,3,4,5`. The proof itself is the residue calculation above and does not depend on those checks.

**Θ24.3 What the balance gives** `[P]`/`[T]`/`[D]`. This identity is independent of the descent in the later Θ18–Θ23: those sections freeze one point at a hole, while Θ24 moves every hole pole onto the configuration. Off the deep holes `∏ c_i ≠ 0`, vanishing of `Φ_n` is exactly the balance of the global cubic `B` against the Lagrange average of the same cubic `U` along the configuration. Each summand carries only the star `∏_{j≠k}(σ_k+σ_j)` of merge binomials at `σ_k`. The full product `∏_{i<j}(σ_i+σ_j)` appears after the sum, not inside a single summand.

Odd length is essential for that cancellation. At the integer alphabet `(3,-3+ε,5,7,11)` the length-`5` sum extends through `ε = 0` and its constant term is `0`; at length `4`, with `(3,-3+ε,5,7)`, the constant term is `-41016953104/460493425 ≠ 0`. Thus for odd `n` the merge divisor is a genuine zero of the continued identity, as the merge law of Θ17 already requires, while the Lagrange expression must be continued by cancelling `P(X)` against `P(-X)` before taking residues.

The remaining algebraic step is to prove this ideal membership from the residue formula by induction on `n`. Add one point by the Pell update of `(α,β,ê_1)`. The power sums add, `U` and `B` are the same cubic, and the odd logarithm above is exactly the degree-`3` truncation of that addition. The inductive statement to prove is: for odd `n`, the Lagrange average lies in the ideal generated by the merge binomials, and the quotient is the average for `n-2`. The base `n = 3` is `B` equal to the three-point average, hence `Φ_3 ≡ 0`. **The prize is not proved.**

## Θ15. The proof as I believe it `[P]` where marked, `[D]` for the architecture (2026-10-04, last round)

**Statement.** *(Core₂): for every odd `n_1 ≥ 5`, every `2`-power horizon `n ≥ 32` and every admissible configuration `k` (`k_i ≡ 1 \bmod 4`, distinct modulo `n`),
`Φ_{n_1}(ζ_{2n}^{k}) ≠ 0`.* Equivalently (§5) the needed cosine sum is never odd under the quarter turn; equivalently (image note) every reflection-fixed close codeword at level `4`
is even.

**Step 1 — algebraisation (proved).** `Φ_{n_1}(P_k) = Σ_αΦ_αζ^{α·k}` is a sum of `2`-power roots of unity with fixed coefficients; it vanishes iff the twisted class sums over the
relation lattice `Λ_k = \{γ : γ·k ≡ 0 \bmod n\}` all vanish (Θ2.2, from the antipodal theorem), iff `Φ ≡ 0` on the torsion coset cut out by the small lattice
`Λ_k^{sm}` and the sign character (Θ3.4). So a certificate is a **vanishing datum** `(Λ, χ)`, a horizon-free algebraic object; admissibility says `Λ` contains no
`e_l − e_i` (Θ4.1). **Merge rigidity (MR_{n_1})**: *every vanishing datum of `Φ_{n_1}` is a merge/collision component.* `(MR_{n_1}) ⟹` (Core₂) at every horizon.

**Step 2 — the face lemma (proved).** If `Φ ≡ 0` on a coset, every face polynomial of its Newton polytope in a direction orthogonal to the lattice vanishes on the coset
(Θ11.1). The relation coefficients are bounded by `8` (Θ2.1), so on an admissible component every tied block is a Klein-free subset of `μ_{16}`, of size `≤ 8` (Θ14.1).

**Step 3 — the face formula (proved).** Initial forms multiply; the Pell expansions `L_± = Σ_S(±√2)^{|S|}(−1)^{n_1−|S|}∏_{i∉S}y_i` give the `ℓ`-faces of `Q_1 = e_1a + b` and
`Q_2 = e_3a + e_2b` as products of block symmetric functions, and the quarter turn kills every monomial of total degree `≡ 0 \bmod 4` (Θ11.2, Θ14.2). In a surviving direction
`Φ_F ∝ e_3^{top}(u)\,e_1(u_{T_{max}})\,e_1(u_{T_{min}}^{−1})^2` (case A) or a bracket form (case B).

**Step 4 — the block factors never vanish (proved).** `e_1, e_2, e_3` of a Klein-free subset of `μ_{16}` are nonzero (Lemma E, Θ14.6: antipodal theorem, complementary pairs,
sign systems, odd binomials), and the brackets reduce by Kronecker to vanishing sums of roots of unity, hence to merges (Θ11.9). Consequences already in hand: pure couple
families (Θ11.5), two-block families (Θ11.7), every block-balanced lattice whose couple partition has a pair or two singletons (Θ14.7) — for every `n_1`, and verified on the
exact `Φ_7` by the Galois lane.

**Step 5 — the receded face (the one open step; mechanism found, constants not computed).** When every available direction is killed (couple partitions with no pair and at
most one singleton, and lattices whose linked relations fix the order and signs), the face lemma applies to the second layer of `𝒩(Π)`. Its structure, worked by hand on
the direction `(b,b,b,a,a,a,a)`, `|b| ≫ |a|`, for the partition `4+3`: the cheapest parity-flipping drops are the `|S| = 3` terms of the Pell expansion inside the receding
block `T_4` (coefficient `2`, exponents `(1,0,0,0)`) and the internal drops `σ_i^{1} ↦ σ_i^{−1}` there (exponents `(−1,1,1,0)`), each of cost `2a`; every second-layer
monomial carries the same `T_3`-part `σ_{T_3}^3e_1(σ_{T_3})` and a `T_4`-part of degree `4`, so
> **`Φ_F^{(2)} ∝ σ_{T_3}^3\,e_1(σ_{T_3})\;e_3(u_{T_4})\;\big[c\,e_1(u_{T_4}) + c'\,Σ_{i}u_i^{−1}e_2(u_{T_4∖i})\big]`, and `Σ_iu_i^{−1}e_2(u_{T_4∖i}) = e_2(u)\,e_1(u^{−1}) − 3e_1(u)`,**
with `c, c' ∈ ℤ[i]` the explicit sums of the Pell coefficients `2(−1)^{n_1−3}`, `(−1)^{n_1−1}` and the `τ`-phases `i^{\deg}` over the decompositions (the same bookkeeping that
produces the Galois lane's receded vertex `(4,3,2,2,2,1,0)` with coefficient `−4i`: three `|S| = 3` contributions against one). On a component `u_j = ω_jσ_0` this is
`e_3(ω)\,\big[(c − 3c')e_1(ω) + c'e_2(ω)\overline{e_1(ω)}\big]` times a monomial: `e_3(ω) ≠ 0` and `e_1(ω) ≠ 0` by Lemma E, and the bracket vanishes only if `e_2(ω)` has every conjugate
of modulus `|(c − 3c')/c'|` — a root-of-unity statement (Kronecker when the modulus is `1`, where it is a seven-term vanishing sum, impossible; a norm equation otherwise),
decided by the antipodal theorem once `c, c'` are written down. **I believe this is the general shape: the receded face is the top face of the rigid part times a linear
combination of `e_1`, `e_2\bar e_1` (and, for larger receding blocks, `e_k\bar e_{k'}`) of the receding block, so that every killed direction reduces to the same finite
root-of-unity lemma as the surviving ones.** The constants are a half-page of bookkeeping per block type; the Galois lane's array can confirm each formula against the exact
support.

**Step 6 — the horizon (proved).** Once `(MR_{n_1})` holds, an admissible certificate would be an isolated torsion point, whose horizon divides the index of a full-rank lattice of
small relations (Θ4.2(b)); below that bound the Galois lane's exhaustive census at `64` and the structured-family argument cover the rest, and above it there is nothing.

**Why I believe it.** Every piece that has been computed exactly — the vertex structure, the kill rule, the two-block face, the receded faces of killed ties, the
couples-plus-lone-point family on all its sign cosets — came out as the Pell product rule predicts, with merge factors and block symmetric functions and nothing else; the one
object that could have carried a sporadic family, the near-certificate lattice, is excluded by Kronecker on a block of five. The proof is the Newton–Ostrowski initial-form
principle applied to one explicit polynomial, closed by Kronecker's theorem and the antipodal structure of vanishing sums of `2`-power roots of unity; what remains is to write
the second-layer constants. **The prize is not proved.**

## Θ16. Step 5 in general: the Pell product form, the character-balanced expansion, and the receded layers `[P]` (identities) / `[D]` (programme) (2026-10-04, later)

**Θ16.1 The product form** `[P]`. With `L_± = b ± √2a = ∏_i(±√2 − y_i)` and `L̃_± = ∏_i(±√2 − z_i)` (the quarter-turned chord products), `F = αa + βb` and `Q_1 = e_1a + b`
(`α = e_3 + (n_1−1)e_1`, `β = e_2 + n_1 − 1`, Θ13) give
> **`Π = F·τQ_1 = \tfrac18Σ_{s,s' = ±}P_{ss'}\,L_sL̃_{s'}`, `P_{ss'} := (sα + √2β)(√2 + s'ẽ_1) = 2β + s√2α + s'√2βẽ_1 + ss'αẽ_1`,**
and `L_sL̃_{s'} = ∏_i(s√2 − y_i)(s'√2 − z_i)` is a product over the points. In the direction coordinates (`u_i = σ_i^{ε_i}`, all weights positive; here all `ε_i = +`),
`y_i = u_i + u_i^{−1}`, `z_i = i(u_i − u_i^{−1})`, and each point factor is `iu_i^2·g_{ss'}(u_i^{−1})` with the **deep-hole generating polynomial**
> **`g_{ss'}(x) = −(x^2 − s√2x + 1)(x^2 − is'√2x − 1) = 1 + r_1x + r_2x^2 + r_3x^3 + r_4x^4`, `r_1 = √2(is' − s)`, `r_2 = −2iss'`, `r_3 = √2(s + is')`, `r_4 = −1`,**
whose roots are the four primitive eighth roots of unity split into two pairs by `(s, s')`. Decompose `g_{ss'} = A + sB + s'C + ss'D` with `A = 1 − x^4`,
`B = √2x(x^2 − 1)`, `C = i√2x(x^2 + 1)`, `D = −2ix^2`, and likewise `P = P^1 + sP^s + s'P^{s'} + ss'P^{ss'}` with `P^1 = 2β`, `P^s = √2α`, `P^{s'} = √2βẽ_1`, `P^{ss'} = αẽ_1`.
Summing over the signs kills every unbalanced character:
> **`Π = \tfrac12\,i^{n_1}u^{2}\,Σ_{χ_0∏_Tχ_T = 1}P^{χ_0}\,∏_{T}G_T^{χ_T}(u_T^{−1})`,**  `G_T^{χ}` the `χ`-component of `∏_{m∈T}(A + sB + s'C + ss'D)(x_m)`,
the sum over blocks `T` of the direction and characters `χ ∈ \{1, s, s', ss'\}` whose product with `χ_0` is trivial. **Every layer of the Newton polytope is a finite sum of
products of a component of `P` and block polynomials `G_T^χ|_d` (degree `d` in `x = u^{−1}`), each an explicit symmetric function of the block.**

**Θ16.2 The block polynomials** `[P]` (`e_k, p_k` of `x_T`; `[d]` = degree `d` part):
`G^1[0] = 1`; `G^s[1] = −√2e_1`, `G^{s'}[1] = i√2e_1`, `G^1[1] = G^{ss'}[1] = 0`;
`G^{ss'}[2] = −2i e_1^2`, `G^1[2] = G^s[2] = G^{s'}[2] = 0`;
`G^s[3] = √2(e_1^3 − 2e_1e_2 + 4e_3)`, `G^{s'}[3] = i√2(e_1^3 − e_1e_2 + e_3)`, `G^1[3] = G^{ss'}[3] = 0`;
`G^{ss'}[4] = 0` (the pair terms `B_1C_3 + B_3C_1` cancel by antisymmetry and `B_1^3C_1 + B_1C_1^3 = (−4i + 4i)∏x`), `G^1[4] = −p_4 − 4Σ_{m≠m'}x_mx_{m'}^3 − 4e_2(x^2) − 24e_4 − 8Σ_mx_m^2e_2(x_{∖m})`.
*Check.* The top face: `χ_0 = ss'` at its top `i\,e_3^{top}(u)e_1(u_{T_{max}})`, the bottom block at `G^{ss'}[2] = −2ie_1(u_{T_{min}}^{−1})^2`, every other block at `G^1[0] = 1`:
`Π_F = \tfrac12 i^{n_1}u^2·i e_3^{top}e_1^{top}·(−2i)e_1(u_{T_{min}}^{−1})^2 = i^{n_1}u^2e_3^{top}e_1(u_{T_{max}})e_1(u_{T_{min}}^{−1})^2` — Θ14.2 recovered, with the correct
ratio `1 : 2` between `Σu_m^{−2}` and `2Σu_m^{−1}u_{m'}^{−1}`.

**Θ16.3 The receded layer, and why it recedes twice** `[P]`/`[D]`. In a killed direction (total degree `2n_1 + 2 ≡ 0`) the face of `𝒩(Φ)` is the `ℓ`-maximal layer of degree
`2n_1`, i.e. two more units of drop. Because **`G^{ss'}[4] = 0` and `G^1[2] = 0`**, the natural candidates — the top `P^{ss'}` with four drops in the bottom block, or two in
the bottom block and two in another — vanish identically (this is the systematic cancellation seen on the exact support: `(4,3,3,2,2,1,−1)` and `(4,3,3,2,1,1,0)` absent).
The first surviving candidates are:
- `χ_0 = ss'` (top `i e_3^{top}e_1(u_{T_{max}})`), bottom block at degree `3` and the next block `T'` at degree `1`, characters `(s, s')` or `(s', s)`: the block polynomial is
  `G^s_{T_{min}}[3]G^{s'}_{T'}[1] + G^{s'}_{T_{min}}[3]G^s_{T'}[1] =` **`2i\,e_1(x_{T'})\,(3e_3 − e_1e_2)(x_{T_{min}})`**, cost `3w_{min} + w_{min'}`; it vanishes for a singleton
  bottom block (then the roles swap: `2i\,x_{min}(3e_3 − e_1e_2)(x_{T'})` at cost `w_{min} + 3w_{min'}`);
- `χ_0 = s` or `s'` (`√2e_3^{top}`, `i√2e_2^{top}e_1^{top}`) with the bottom block at degree `3`, and `P^{ss'}[2]` (the degree-`2` part `i[e_3^{(1)}e_1 − e_3e_1(u^{−1}) + (n_1−1)e_1^2]`,
  one point inverted) with the bottom block at `G^{ss'}[2]`.
Which is `ℓ`-maximal depends on the weight profile of the direction, which is ours to choose inside `Λ^⊥`. For the shape `(n_1 − 1) + 1` with the lone point lightest, the
three candidates of the second kind tie at value `3w_T − 3w_{lone}` and sum to
`i^{n_1}u^2x_l^3[(e_3 − e_1e_2) + (e_1e_2 − e_3)](u_T) = 0`: **the face recedes a second time**, exactly as the Galois lane's point-at-infinity data show (its face is a certificate-like
object with the two-pair threshold). So the receded faces are deeper than one layer in general, but each layer is a finite combination of the block polynomials above and of the
components of `P`, and the cancellations are identities of the product form, not accidents.

**Θ16.4 What this gives for step 5** `[D]`. The complete second-layer polynomial for a given block partition and weight profile is now a mechanical expansion: list the
`(χ_0, (χ_T, d_T))` assignments with `χ_0∏χ_T = 1`, `Σd_T = \deg P^{χ_0} − 2n_1 + 2n_1 …` (total degree `2n_1`), compute the `ℓ`-value, keep the maximal surviving ones,
and multiply the block polynomials. On a component every block polynomial is a symmetric function (`e_1, e_2, e_3, p_3, p_4, e_4`, and `3e_3 − e_1e_2`) of a Klein-free
subset of `μ_{16}`, so the vanishing of the receded face is a root-of-unity statement decided by the matching method of Θ14.6 — e.g. `(3e_3 − e_1e_2)(ω) = 0` on a Klein-free
set is a six-term antipodal matching for three points, and `(e_3 − e_1e_2)(ω)` likewise. What is not done: the enumeration of the surviving layer for the killed shapes (for
seven pairs: `4+3`, `3+3+1`, `6+1` with its second recession) and the proof that it never vanishes; the Galois lane's exact support can confirm each formula directly, and the
expansion above predicts them. **The prize is not proved.**

**Θ16.5 The block-balanced faces of `𝒩(Φ_7)`, factored exactly** `[T]` (Galois lane, Γ14.6, scripts `faces7c/d/e_adm.py`, by message). Same-sign `3+3+1`: products of merge
binomials and block symmetric functions as Θ16 predicts — `(2,2,2,1,1,1,3) = −2(σ_4+σ_5)(σ_4+σ_6)(σ_5+σ_6)e_1(σ_1,σ_2,σ_3)`, `(3,3,3,1,1,1,2) = −2·(\text{all six merge binomials})`,
`(2,2,2,1,1,1,0) = −2(\text{top merges})e_2(\text{bottom})`, `(2,2,2,1,1,1,−3) = 2(\text{top merges})e_2(\text{bottom})^2`, `(2,2,2,−1,−1,−1,3) = −2(\text{bottom merges})e_1(\text{top})e_1(\text{bottom})`.
Same-sign `4+3`: always the three bottom merges times irreducible factors of `16` terms (degrees `3, 5, 8, 9`; the degree-`3` one on the `4`-block is the `[c\,e_1 + c'\,Σu_i^{−1}e_2(u_{∖i})]`
of Θ15) or a `276`-term irreducible in the `(0,±1)` directions. Opposite signs: `(1,1,1,−1,−1,−1,0)` one irreducible `42`-term factor of degree `8`; `(1,1,1,1,−1,−1,−1)` one irreducible
`652`-term factor of degree `18`; `(2,2,2,−1,−1,−1,1)` = top merges times a `15`-term irreducible. **Probe of every irreducible factor on root-of-unity families** (one free scale
per block, points differing by `16`th roots of unity — `8`th for the `652`-term factor — blocks independent or tied by `ω, ω^3`): each factor vanishes on many patterns
(`97{,}200` of `3·16^5` for the `42`-term one, `161{,}280` of `3·8^6` for the `652`-term one), and **every vanishing pattern contains two coincident points or an antipodal pair**: zero
admissible vanishing patterns for all six factors. Since relation coefficients are `≤ 8` (Θ2.1), block patterns of order `≤ 16` are all that can occur, so **on the block-balanced
faces of seven pairs the only root-of-unity families in the zero set are merge families** — complete for the factors probed at order `16`, and for the `652`-term factor
complete for couples of depth `≤ 4` (depth `8` needs order `16`). Together with Θ14.7 this settles merge rigidity for every block-balanced lattice of seven pairs within the
probed orders `[T]`; what remains there is the symbolic form of the probe — the antipodal theorem applied to the monomial structure of the `42`- and `652`-term factors — and
the non-block-balanced lattices. **The prize is not proved.**

## Θ16.6 Step 5 closed for same-sign `4+3`: the residual factors are `e_1e_2 − e_3` and `e_2e_3 − e_1e_4`, both nonvanishing on Klein-free `μ_{16}` by Kronecker `[P]`/`[T]` (2026-10-04, evening; exact support `phi7_coeffs.npy`)

*Worked from the finished proof backwards: (Core₂) ⟺ (MR); (MR) on block-balanced lattices with a pair or two singletons is Θ14.7; the remaining same-sign shapes for seven pairs are `4+3` and `3+3+1`. The face lemma forces the face polynomial to vanish; what was missing was the identity of the residual factor and a hand nonvanishing. Both for `4+3` are now exact.*

**Θ16.6.1 The two same-sign faces, factored** `[T]`. Regenerating the support (`newt.py 7`, `442\,514` monomials) and factoring:
- **Heavy `4`-block** `ℓ = (2,2,2,2,1,1,1)`: face of `112` monomials =
  `−2\,(σ_5+σ_6)(σ_5+σ_7)(σ_6+σ_7)\;(e_1e_2 − e_3)(σ_1,σ_2,σ_3,σ_4)`.
- **Heavy `3`-block** `ℓ = (3,3,3,1,1,1,1)`: face of `112` monomials =
  `−2\,(σ_1+σ_2)(σ_1+σ_3)(σ_2+σ_3)\;(e_2e_3 − e_1e_4)(σ_4,σ_5,σ_6,σ_7)`.
The second factor is Θ15's cleared bracket with **`c = 2`, `c' = 1`**:
`(c − 3c')e_1e_4 + c'e_2e_3 = −e_1e_4 + e_2e_3`. The first is the homogeneous identity
`e_1e_2 − e_3 = \tfrac13(e_1^3 − p_3)`, not the form guessed in Θ15 for this weight profile. Direction `(1,1,1,1,0,0,0)` carries both the three bottom merges and the same `e_1e_2 − e_3` on the `4`-block (plus a `16`-term factor on the `3`-block). Opposite-sign faces stay the irreducible `42`/`652`/`15`-term factors of Θ16.5.

**Θ16.6.2 Nonvanishing on Klein-free `μ_{16}`** `[P]`. Let `ω_1,…,ω_4 ∈ μ_{16}` be Klein-free (distinct residues mod `8`). On the unit circle `e_3 = e_4\overline{e_1}` and `|e_4| = 1`, so:
- `e_1e_2 − e_3 = 0` ⟺ `e_1e_2 = e_4\overline{e_1}` ⟺ `|e_2| = 1` (since `e_1 ≠ 0` by Lemma E);
- `e_2e_3 − e_1e_4 = 0` ⟺ `e_4(e_2\overline{e_1} − e_1) = 0` ⟺ `|e_2| = 1` again.
Every Galois conjugate `ζ ↦ ζ^k` (`k` odd) sends a Klein-free `4`-set to a Klein-free `4`-set, so `|σ(e_2)| = 1` for every embedding of `ℚ(ζ_{16})`. By Kronecker, `e_2` is a root of unity `η`. Then `e_2 − η = 0` is a vanishing sum of `\binom42 + 1 = 7` roots of unity of `2`-power order. Odd length cannot be antipodally balanced (Lam–Leung / L10.1). Contradiction. Hence **neither residual vanishes on any Klein-free `4`-subset of `μ_{16}`**. `[T]` exhaustive: `0/1120` zeros for both polynomials; `|e_2| = 1` never occurs.

**Θ16.6.3 Merge rigidity for every same-sign `4+3` lattice** `[P]`. A block-balanced lattice of type `4+3` has `Λ^⊥ = \operatorname{span}\{1_{T_4}, 1_{T_3}\}`. Choose the surviving or receded direction with equal signs inside each block (Θ14.7's kill rule forces recession when all signs agree; the face lemma still applies to the second layer, which is exactly the face computed above). On every admissible component the block points are Klein-free in `μ_{16}`, so the residual is nonzero, and the face vanishes only through a merge binomial — a merge component, excluded by admissibility. Therefore **no same-sign `4+3` vanishing datum exists**. Combined with Θ14.7 (partitions with a pair or two singletons) and the point-at-infinity settlement of `6+1` (Θ14.8/`[T]`), the only remaining block-balanced shape for seven pairs is **`3+3+1`** (same-sign faces already merge×symmetric by Θ16.5; opposite-sign faces need the antipodal reading of the `42`-term factor) and the **non-block-balanced / linked lattices**.

**Θ16.6.4 How the final proof looks, and the backtrack** `[D]`.
1. *Finished form.* A certificate is a vanishing datum `(Λ, χ)` (Θ2–Θ3). Face lemma → a face polynomial vanishes (Θ11.1). Pell product rule → that polynomial is merges times block symmetric residuals (Θ14, Θ16). Antipodal theorem + Kronecker + Lemma E → residuals never vanish on admissible components. Hence every vanishing datum is a merge. Admissibility forbids merges. (Core₂).
2. *Backtrack to now.* Steps 1–4 of Θ15 are proved. Step 5 for same-sign `4+3` is proved here (constants `c=2, c'=1`; both residuals = the single condition `|e_2|=1`). Still open for (MR₇): opposite-sign / irreducible faces of `3+3+1` and `4+3` (symbolic antipodal form of the `42`- and `652`-term factors — the probe of Θ16.5 already says zero admissible zeros), and linked lattices (`\dim Λ^⊥ <` #blocks). Then the horizon index bound (Θ4.2) finishes (Core₂) at every `n`. The budget at the prize prime remains Conjecture IV.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## Θ17. The four-hole law: the universal certificate as a sum over the deep holes of moment-weighted Cayley products `[P]` (2026-10-04, last; general, no cases)

**Θ17.1 The chord products at the deep holes** `[P]`. For a point `σ` with `y = σ + σ^{−1}`, `z = i(σ − σ^{−1})` and signs `s, s' = ±`:
`(s√2 − y)(s'√2 − z) = iσ^{−2}(σ − h_0)^2(σ − ih_0)(σ + ih_0)`, where `h_0 = h_0(s,s')` is the primitive eighth root of unity with `s = \operatorname{sgn}\operatorname{Re}h_0`,
`s' = −\operatorname{sgn}\operatorname{Im}h_0`; as `(s,s')` runs over the four sign pairs, `h_0` runs over the four deep holes. (The `y`-factor vanishes at `sζ_8^{±1}`, the `z`-factor at
`−is'ζ_8^{±1}`; one hole is common and appears twice, its two neighbours once, its antipode never.) With `D(h) := ∏_i(h − σ_i)` the chord product from the hole `h` to the
configuration, `L_sL̃_{s'} = ∏_i(s√2 − y_i)(s'√2 − z_i) = i^{n_1}σ^{−2}D(h_0)^2D(ih_0)D(−ih_0)`.

**Θ17.2 The law** `[P]`. From `Π = F·τQ_1 = \tfrac18Σ_{s,s'}(sα + √2β)(√2 + s'ẽ_1)L_sL̃_{s'}` (Θ16.1) and `Φ = Π − τΠ`, with `τ` rotating holes by `−i` (`τD(h) = i^{n_1}D(−ih)`),
> **`Φ_{n_1} = −\dfrac{i^{n_1}}{8}\Big(∏_{i}c_i\Big)\,Σ_{h ∈ μ_8^{prim}} W_h\,ρ(h)`,  `ρ(h) := \dfrac{D(h)}{D(−h)} = ∏_{i=1}^{n_1}\dfrac{h − σ_i}{h + σ_i}`,  `ρ(−h) = ρ(h)^{−1}`,**
where `c_i = σ_i^2 + σ_i^{−2}` (`∏_hD(h) = ∏_i(1 + σ_i^4) = σ^{2}∏c_i`, the deep-hole content, nonzero at every admissible point) and the **moment prefactor** is
> **`W_h = 2(β + β̃) + Ω\,h + Ω'\,h^{−1} + \tfrac i2\,Ξ_2\,(h^2 − h^{−2})`,**
> `α = e_3(y) + (n_1−1)e_1(y)`, `β = e_2(y) + n_1 − 1`, `ê_1 = e_1(y)`; `α̃, β̃, ẽ_1` the same in `z`;
> `Ω = α + β̃ê_1 + i(α̃ + βẽ_1)`, `Ω' = α + β̃ê_1 − i(α̃ + βẽ_1)`, `Ξ_2 = αẽ_1 + α̃ê_1`.
*Derivation.* `W_h = (s_hα + √2β)(√2 + s'_hẽ_1) + (s'_hα̃ + √2β̃)(√2 + s_hê_1)` is the prefactor of `Π` plus that of `−τΠ` at the rotated hole, and on the hole square the sign
characters are the first harmonics: `s_h = (h + h^{−1})/√2`, `s'_h = i(h − h^{−1})/√2`, `s_hs'_h = \tfrac i2(h^2 − h^{−2})`. Then `D(h)^2D(ih)D(−ih) = ∏_{h'}D(h')·D(h)/D(−h)`.
In angles `σ_j = e^{iθ_j}`, `h = e^{iφ}`: **`ρ(h) = (−i)^{n_1}∏_j\tan\tfrac{θ_j − φ}{2}`** — the certificate is a four-term combination, with moment weights, of the products of the
half-angle tangents from the four deep holes `φ ∈ \{π/4, 3π/4, 5π/4, 7π/4\}`, and the antipodal holes give reciprocal products. Checks: `n_1 = 1, 3` give `W_h ≡ 0`
(`F ≡ 0`); the degree-`2n_1` part of `Φ` is `−2i^{n_1}σ^{2}(Σ_{i≠l}σ_i/σ_l + n_1 − 1)` times lower terms, the pair correlation `2(λ_1μ_1 − 1)` of §8.7 and Θ13.

**Θ17.3 The selection law** `[P]`. Expanding every chord product in hole substitutions (`∏_i(h − σ_i) = Σ_S h^{|S|}(−1)^{n_1−|S|}σ^{1_{S^c}}`), a layer of `Φ` with `k` substitutions
carries `h^{k}` (with a phase `i^{b−c}` from the neighbours), and
> `Σ_{h∈μ_8^{prim}}h^{m} = 4ζ_8^{m}·[m ≡ 0 \pmod 4]`,
so **a `k`-substitution layer pairs only with the hole-frequency `−k \bmod 4` of `W_h`: `k ≡ 0` with `2(β + β̃)`, `k ≡ ±1` with `Ω, Ω'`, `k ≡ 2` with `Ξ_2`.** This single rule is
the quarter-turn kill (`Σα ≡ 2 \bmod 4`), the vanishing of the top and first sub-layers in every direction, the survival at two substitutions with `Ξ_2 = αẽ_1 + α̃ê_1` (the
`e_3^{top}e_1` of Θ14.2), and the identities `G^{ss'}[4] = 0`, `G^1[2] = 0` of Θ16 — with no case distinction: the layer at cost `Σ_{i∈S}w_i` (the substituted coordinates) exists
iff `|S| ≡ −(\text{frequency}) \pmod 4` for some nonvanishing frequency component, and its polynomial is that component times the elementary symmetric function
`e_{|S|}`-type sum over the substituted coordinates with the neighbour phases.

**Θ17.4 The merge law and the torsion-coset law** `[P]`. An antipodal pair `σ_l = −σ_i` drops out of every `ρ(h)` (`(h−σ)(h+σ)/((h+σ)(h−σ)) = 1`) and contributes `c_i^2` to the
content: `Φ_{n_1}|_{σ_l = −σ_i} = −c_i^2Φ_{n_1−2}` is the law read off at once. On a torsion coset with blocks `T` and patterns `ω` (`σ_i = ω_iσ_T`), `ρ(h) = ∏_Tρ_T(h)` with
> **`ρ_T(h) = ∏_{i∈T}\dfrac{h\,ω_i^{−1} − σ_T}{h\,ω_i^{−1} + σ_T}`:** each hole is replaced, block by block, by the **rotated hole family `h·ω_T^{−1}`**, and `Φ|_𝕋` is a rational
function of the free block variables `σ_T` whose vanishing means that the four rotated hole families, weighted by the moment prefactors, cancel identically. Merge rigidity is
the statement that this cancellation forces an antipodal pair inside a block — i.e. that a Klein-free rotation of the hole square by a pattern of sixteenth roots of unity is
never balanced against the moments; the face lemma reads the top of this rational function in any direction, and Θ14–Θ16 are its layers.

**Θ17.5 Covariance** `[P]`. The deck group acts on the hole square: `τ` (`σ ↦ iσ`) sends `h ↦ −ih` and `(α, β, ê_1) ↦ (α̃, β̃, ẽ_1) ↦ (−α, β, −ê_1)`; `ι` (`σ ↦ σ^{−1}`) sends
`ρ(h) ↦ ρ(h^{−1})^{(−1)^{n_1}}·…` and `h ↦ \bar h`; the four-term sum is `τ`-odd and `ι`-odd, which is L12.1 (`G'' = 2\cos(2π/n)·Z`, `Z` in the horizon field) seen from the holes.
**The prize is not proved.**

## Θ18. The pole recursion: the deep-hole divisor lemma, monomial ties, and the descent to monomial curves `[P]`/`[D]` (2026-10-04, last; general, no cases)

*Continuation of Θ17 in the direction proposed by another agent's plan (replace face enumeration by poles of the four-hole form). Everything below is for every odd
`n_1` and every lattice; the only objects are the four deep holes, the moment prefactor `W_h`, and the edges of one polytope.*

**Θ18.1 The deep-hole divisor lemma** `[P]`. Let `Φ_{n_1} ≡ 0` on an irreducible torsion coset `𝕋` of dimension `d ≥ 1`, and let the point `i` be non-constant on `𝕋`. For
each deep hole `h_0 ∈ μ_8^{prim}` the locus `Z = Z_{i,h_0} := 𝕋 ∩ \{σ_i = h_0\}` is a nonempty torsion coset of dimension `d − 1`. In the four-hole form
`Φ ∝ Σ_hW_hD(h)^2D(ih)D(−ih)`, the factor `D(h_0)` vanishes on `Z` and occurs in the three terms `h ∈ \{h_0, ih_0, −ih_0\}`; the fourth term survives alone, so on every
component of `Z`:
> **`W_{−h_0}·D(−h_0)^2·D(ih_0)·D(−ih_0) ≡ 0`, i.e. some other point satisfies `σ_j = −σ_i` (a merge) or `σ_j = ±iσ_i` (a quarter-turn couple) on that component, or the antipodal
> moment prefactor `W_{−h_0}` vanishes identically on it.** ∎

**Θ18.2 Monomial ties** `[P]`. A relation `σ_j = cσ_i` (`c ∈ \{−1, ±i\}`) holding on a component of the divisor `Z ⊂ 𝕋` means the binomial `σ_j − cσ_i`, a unit times `1 − c'χ_{ji}(t)`
with `χ_{ji} = (e_j − e_i)|_T`, vanishes on the divisor cut by `χ_i = e_i|_T`. If `χ_{ji}` is trivial on `T` (a couple), the relation holds on all of `𝕋`: a merge, or a quarter-turn
couple `σ_j = ±iσ_i` on `𝕋`. Otherwise two codimension-one sub-cosets of `𝕋` share a component, so their characters have the same kernel and are proportional:
> **`e_j ≡ λ\,e_i \pmod{Λ ⊗ ℚ}` for some `λ ∈ ℚ`** — the point `j` is a *monomial function of the point `i`* on `𝕋` (`λ = 0`: `j` is pinned, a bounded-horizon family).
So the lemma says: **on a merge-free vanishing coset, every moving point `i` is, for each of the four holes, either monomially tied to another point or sits on a divisor where
`W_{−h_0}` vanishes identically.**

**Θ18.3 When can `W_h` vanish on a torsion coset?** `[P]`/`[D]`. `W_h = s_hs'_h\,αẽ_1 + s_h√2α + s'_h√2βẽ_1 + 2β` is a single polynomial, not a sign sum: **it has no kill rule.**
In any direction with positive weights its face is the face of `αẽ_1 = i(e_3(y) + (n_1−1)e_1(y))\,e_1(z)`, i.e. `±i\,e_3^{top}(u)·e_1(u_{T_{max}})` on the moving blocks, with the
pinned points entering only at lower `ℓ`-value. By the face lemma and Lemma E (Θ14.6), `W_h ≢ 0` on every torsion coset whose moving blocks are Klein-free and whose top
three weight positions are moving points. The exceptional branches are the cosets with at most two moving points in the top positions, where the face of `W_h`
is `u_{T_1}u_{T_2}·(Σ_{\text{pinned}}y_p)`-type and the pinned values can cancel — these are the "residue tower" branches of the plan, and they are low-dimensional by construction.

**Θ18.4 The descent** `[P]`/`[D]`. Combining Θ18.1–18.3: on a merge-free vanishing coset with enough moving points, every moving point is monomially tied to another; the
ties generate proportionality classes of the exponent vectors `a_i ∈ ℤ^d` of the parametrisation `σ_i = ω_it^{a_i}`, and iterating the lemma inside each class drives the
dimension down until **every point is a monomial function of one parameter: `𝕋` is a monomial curve `σ_i = ω_it^{a_i}`, `a_i ∈ ℤ ∖ \{0\}`.** This is the exact content of
"cancellation imposes another independent relation, lowering the torus dimension": each application of the lemma either exhibits a merge, or a quarter-turn couple
(handled by Θ11.5–11.9), or a new rational relation `e_j − λe_i ∈ Λ ⊗ ℚ`, or lands on an exceptional low-dimensional branch of Θ18.3.

**Θ18.5 Monomial curves and the edge polynomials** `[P]`. On a curve `σ_i = ω_it^{a_i}`, `Φ|_𝕋 = Σ_αΦ_αω^αt^{α·a}` is a Laurent polynomial in one variable, and it vanishes iff
every exact fibre of the integer functional `α ↦ α·a` has vanishing `ω`-twisted sum. The extreme fibres are the `±a`-faces of `𝒩(Φ)`: by the face lemma they must be
positive-dimensional (a vertex would contribute `Φ_{α^*}ω^{α^*} ≠ 0`), so `a` is orthogonal to an edge direction `w`, and the edge polynomial `p_F(u) = Σ_tΦ_{α^*+tw}u^t` must
vanish at `u = ω^w`, a root of unity of `2`-power order. Since `𝒩(Φ)` is centrally symmetric (`Φ_{−α} = −Φ_α`), the `−a`-face carries the reversed polynomial with the same roots.
Hence:
> **(MR) on one-dimensional cosets ⟸ every edge polynomial of `𝒩(Φ_{n_1})` has no root of `2`-power order other than `u = −1`** (the merge). For the pair directions
> `e_i ± e_l` this is Θ11.5 (`(1+u)` and `(1+u)^2`); the remaining edge directions are those joining neighbours of killed vertices, whose polynomials the selection law of
> Θ17.3 produces (a layer with `k` substitutions carries the frequency `−k \bmod 4` of `W_h` times an elementary symmetric sum over the substituted coordinates).

**Θ18.6 Status of the recursion** `[D]`. Proved: the divisor lemma, the monomial-tie dichotomy, the non-vanishing of `W_h` away from the exceptional branches, the reduction of
one-dimensional cosets to edge polynomials. Not done: (a) the edge polynomials of `𝒩(Φ_{n_1})` in the non-pair directions, from the selection law; (b) the exceptional
branches of Θ18.3 (few moving points), which are the plan's residue tower and need the base case of Φ_5 at cosets with points frozen at deep holes — the five-pair theorem is
proved only at positions `≡ 1 \bmod 4`; (c) the bookkeeping that the proportionality classes close up into a single parameter without passing through an exceptional branch.
With (a)–(c), the four-hole law proves merge rigidity for every `n_1` by descent on `(n_1, \dim 𝕋)`, and (Core₂) follows at every horizon through Θ4.2. **The prize is not proved.**

## Θ19. Closing the descent: when the prefactor alternative is excluded, and the shape of the exceptional branches `[P]`/`[D]` (2026-10-04, last)

**Θ19.1 Weights on a frozen divisor** `[P]`. On `Z = Z_{i,h_0}` the lattice is `Λ + ℤe_i`, so the admissible directions are `ℓ ∈ Λ^⊥` with `ℓ_i = 0`. A point `j` is *pinned on `Z`*
iff `e_j ∈ Λ⊗ℚ + ℚe_i` (a monomial function of `σ_i`, hence constant on `Z`) and then `ℓ_j = 0` for every such `ℓ`; a *moving* point has `ℓ_j ≠ 0` for generic `ℓ`. Two moving
points have equal weight iff `e_k − e_j ∈ Λ⊗ℚ` (a couple of `𝕋`) and opposite weight iff `e_k + e_j ∈ Λ⊗ℚ + ℚe_i`, i.e. `σ_kσ_j = c\,σ_i^{ν}` on `𝕋`; in the direction
coordinates `u = σ^{ε}` the latter is a tie with pattern ratio `u_k/u_j = c\,h_0^{ν}`, a root of unity.

**Θ19.2 Exclusion of the prefactor alternative** `[P]`. In any direction with positive weights the face of `W_{−h_0}` is `±i\,e_3^{top}(u)\,e_1(u_{T_{max}})` over the moving blocks
(Θ18.3); pinned points have weight `0` and never reach the top three positions. Hence, **if at least three points move on `Z`, the top three positions are moving points, and
`W_{−h_0} ≡ 0` on `Z` forces a block factor `e_1`, `e_2` or `e_3` of a moving block to vanish at its pattern.** By Lemma E this cannot happen for a Klein-free block of size `≤ 8`;
the only way a block of `Z` fails to be Klein-free is a pattern ratio `−1` inside it, i.e. a couple of `𝕋` with `σ_k = −σ_j` (a merge, excluded) or a **mirror pair**
`σ_kσ_j = c\,σ_i^{ν}` with `c\,h_0^{ν} = −1`. So:
> **On a merge-free vanishing coset, for every moving point `i` and hole `h_0` such that at least three points move on `Z_{i,h_0}` and no mirror pair closes at `h_0`, point `i` is
> monomially tied to another point: `e_j ≡ λe_i \pmod{Λ⊗ℚ}`.**

**Θ19.3 The mirror condition over the four holes** `[P]`. A relation `e_k + e_j − νe_i ∈ Λ` with sign `c` closes a mirror pair at the hole `h_0` iff `h_0^{ν} = −c^{−1}`. As `h_0` runs over
`μ_8^{prim}`: for `ν` odd at most one hole; for `ν ≡ 2 \pmod 4` at most two; **for `ν ≡ 4 \pmod 8` all four holes when `c = 1`, i.e. the relation `σ_kσ_j = σ_i^{4}` (`4e_i − e_j − e_k ∈ Λ`,
sign `+`)** — the lone-point relation of the near-certificate lattice (`e_1 + e_{33} + e_{17} + e_{49} − 4e_9`) is of this type, which is why that family had to be settled by a block face
(Θ11.7) rather than by freezing the lone point. Since the lemma may be applied at any of the four holes and to any moving point, a merge-free vanishing coset escapes Θ19.2
only if **every** moving point is blocked at **every** hole, i.e. only through relations `4e_i − e_j − e_k ∈ Λ` (with the points `j, k` moving) or through having at most two moving
points on all its frozen divisors.

**Θ19.4 The descent theorem** `[P]` modulo the two named items. Let `𝕋` be a merge-free torsion coset on which `Φ_{n_1} ≡ 0`, realisable by admissible points. Then either
(i) `𝕋` is a **monomial curve** `σ_i = ω_it^{a_i}` with all `a_i ≠ 0`, where Θ18.5 applies: an edge polynomial of `𝒩(Φ_{n_1})` orthogonal to `a` has a root of unity of `2`-power
order other than `−1`; or (ii) `𝕋` contains a relation `4e_i − e_j − e_k ∈ Λ` for every moving `i` (the **quartic-tie branch**), or (iii) `𝕋` has at most two moving points on every
frozen divisor, hence dimension `≤ 3` with all other points monomial in two of them (the **thin branch**). *Proof.* Iterate Θ19.2: each application either exhibits a monomial tie,
which reduces the number of proportionality classes of the exponent vectors `a_i`, or lands in (ii) or (iii); when one class remains, `𝕋` is a curve. ∎
The base case of the other agent's residue tower (`Φ_5` at cosets with points frozen at deep holes) is **not needed**: the recursion never applies merge rigidity to the frozen
divisor, only the face lemma for the fixed polynomial `W_h` and Lemma E.

**Θ19.5 What is left, exactly** `[D]`. (a) The edge polynomials of `𝒩(Φ_{n_1})` in the non-pair directions (for the curve branch), from the selection law Θ17.3. (b) The quartic-tie
branch: cosets where every moving point satisfies `σ_jσ_k = σ_i^4` with others — a lattice containing, for each `i`, a vector `4e_i − e_j − e_k`; the face lemma with the block faces
of Θ14 applies to it directly (the near-certificate family is its first instance, closed by Θ11.7 and 11.9). (c) The thin branch: dimension `≤ 3`, at most two free points; here the
four-hole law is a rational identity in `≤ 3` variables whose denominators are explicit, and the pole argument of Θ18.1 applied to the free points reduces it to curves. Each of
(a)–(c) is a finite symbolic statement independent of the horizon; (b) and (c) are also independent of `n_1` beyond the block sizes `≤ 8`. **The prize is not proved.**

## Θ20. The complete selection law, and the kill in sign form `[P]` (2026-10-04, last)

**Θ20.1 Hole choices and the two congruences** `[P]`. Expand each factor of `D(h)^2D(ih)D(−ih)` as `(h' − σ_i)`: a monomial of `Π` chooses, in each of the `4n_1` slots, either
`−σ_i` (degree `1`) or the hole (`h`, `ih` or `−ih`: one power of `h` and a phase `±i`). With `k` hole choices and a prefactor monomial of hole-frequency `f` and signed degree
`δ`, the `σ`-degree of the product is `δ + 2n_1 − k` (after `σ^{−2}`), the hole sum is `Σ_hh^{k+f} = 4ζ_8^{k+f}[k + f ≡ 0 \ (4)]`, and `Φ = Π − τΠ` keeps degree `≡ 2 \pmod 4`. Hence
> **a monomial of `Φ` arises from `(f, δ, k)` only if `k ≡ −f ≡ δ \pmod 4`:** the number of hole choices, the negative hole-frequency and the signed degree of the prefactor monomial
> agree modulo `4`.
Consequences: of `Ξ_2 = αẽ_1 + α̃ê_1` (`f = ±2`) only the monomials of signed degree `≡ 2 \pmod 4` ever contribute; of `Ω` (`f = +1`) only those of degree `≡ 3`, of `Ω'` (`f = −1`) only
degree `≡ 1`; of `2(β + β̃) = 4(Σ_{i≠j}σ_i/σ_j + n_1 − 1)` (`f = 0`) everything, with `k ≡ 0 \pmod 4` hole choices.

**Θ20.2 The kill in sign form** `[P]`. In a direction with signs `ε`, the top monomials of `Ξ_2` are `u_Ju_j` over maximal-weight triples `J` and top points `j`, with coefficient
`i\,(ε_j − ε_J)`, `ε_J := ∏_{j'∈J}ε_{j'}` (from `e_3(y)^{top}e_1(z)^{top} − e_3(z)^{top}e_1(y)^{top}` with `z^{top} = iεu`). Their signed degree is `Σ_Jε + ε_j`, which is `≡ 2 \pmod 4` exactly when
`ε_j ≠ ε_J`. So **the top face of `Φ` in a direction survives iff some maximal triple `J` and top point `j` have `ε_j ≠ ε_J`** — for a single top block of size `≥ 3`, `J ⊂ T_1 ∋ j`
gives `ε_J = ε_j`, killed; for a top pair `T_1 = \{j, j'\}` and third point `j''`, `ε_J = ε_{j''}` against `ε_j`: survives iff the pair and the third point have opposite signs; for
three singletons, iff the second and third have opposite signs — Θ14.7 in one line, with the all-positive direction always killed.

**Θ20.3 What the law determines** `[D]`. The support of `Φ` is the set of exponents `m_W + 2·1 − \text{mult}(S)` over admissible `(f, δ, k)` with the hole-choice multiset `S`, minus the
exact cancellations between choices sharing an exponent (the pair-swap cancellations of Θ16.3, which are the phases `i^{|S_3| − |S_4|}` and the two copies of `D(h)`); its vertices
and edges in any direction, and the receded layers of killed directions, are read off by ranking the admissible `(f, δ, k)` by `ℓ`-value — the generic all-positive receded
vertex is `Ω`'s top `u_1^2u_2` (degree `3`, `f = 1`) with `k = 3` hole choices at the two lightest coordinates, i.e. `(4,3,2,…,2,1,0)`, as found on the exact support. This is the
general-purpose replacement for every face computation of Θ11–Θ16 and the input for the edge polynomials of Θ18.5. **The prize is not proved.**

## Θ21. The extremal lemma: the quartic-tie branch is empty, and the only blocking relations are root relations `[P]` (2026-10-04, last)

**Θ21.1 Extremal points** `[P]`. Parametrise the coset by `σ_i = ω_it^{a_i}`, `a_i ∈ ℤ^d`, and fix a linear functional `ℓ` on `ℤ^d` with `ℓ(a_i) ≠ 0` for every moving point. Let `i`
be **extremal**: `|ℓ(a_i)| = \max_j|ℓ(a_j)| =: M > 0`. A relation `νe_i − e_j − e_k ∈ Λ⊗ℚ` means `νa_i = a_j + a_k`, so `|ν|M ≤ |ℓ(a_j)| + |ℓ(a_k)| ≤ 2M`, hence **`|ν| ≤ 2`**: no
extremal point carries a relation `νe_i ≡ e_j + e_k` with `|ν| ≥ 3`, in particular no quartic tie (`ν ≡ 4 \pmod 8`). Likewise a two-point relation `qe_j − pe_i ∈ Λ⊗ℚ`
(`σ_j^q = cσ_i^p`) at an extremal `i` has `|p|M = |q||ℓ(a_j)| ≤ |q|M`, so **`|p| ≤ |q|`**.

**Θ21.2 Which relations block the four holes** `[P]`. At the frozen divisor `Z_{i,h_0}` the lemma Θ18.1 gives a relation `σ_j = c'σ_i` with `c' ∈ \{−1, ±i\}` on `Z` for some `j`, or
`W_{−h_0} ≡ 0`. If `j` is already in the proportionality class of `i` through `σ_j^q = cσ_i^p`, the relation on `Z` is the constant identity `(c'h_0)^q = c\,h_0^{p}`, i.e.
`h_0^{\,p−q} = c\,c'^{−q}`: it can hold at **one** hole if `p − q` is odd, at **two** if `p − q ≡ 2 \pmod 4`, and at **all four** iff `p − q ≡ 0 \pmod 4` (with the matching constant).
A quartic tie `νe_i ≡ e_j + e_k` closes at all four holes iff `ν ≡ 4 \pmod 8` (Θ19.3) and is excluded at extremal points by Θ21.1. Therefore:
> **At an extremal point `i`, the descent is blocked at all four holes only by root relations `σ_j^q = c\,σ_i^{p}` with `p ≡ q \pmod 4` and `|p| ≤ |q|` (a point `j` that is a
> `q`-th root of a `p`-th power of `i`, `q ≡ p \pmod 4`), or by several such relations whose closing holes cover the square.** For box-generated lattices (`|p|, |q| ≤ 8`) the
> primitive pairs are `(p, q) ∈ \{(1,5), (1,−3), (−1,3), (1,−7), (−1,7), (3,7), (3,−5), (−3,5), (5,−7), (−5,7)\}` up to sign.

**Θ21.3 The descent theorem, sharpened** `[P]` modulo Θ18.6(a). Let `𝕋` be merge-free, realisable, with `Φ_{n_1} ≡ 0` on it and at least three moving points on every frozen
divisor used. Then either `𝕋` is a monomial curve, or every extremal point of `𝕋` (for every generic functional) is root-blocked in the sense of Θ21.2. *Proof.* The
quartic branch is empty (Θ21.1); at an unblocked hole of an extremal point the lemma gives a tie to a new class (a same-class tie would close the hole), reducing the number of
proportionality classes; iterate. ∎ Root-blocking is a strong constraint: the extremal point `i` must have, in its own class, a companion `j` with `a_j = (p/q)a_i`, `|p/q| < 1`,
`p ≡ q \pmod 4`, for enough `(p, q)` to cover the four holes with the matching constants — and this for every extremal point of every generic functional, i.e. for every
vertex of the convex hull of the exponent vectors. For a coset whose exponent vectors are in general position this fails, and for a curve it is the statement that the curve's
exponents `a_i ∈ ℤ` contain, next to each extremal exponent `a`, the exponents `pa/q`: a lattice-of-exponents condition inside one line, which is where Θ18.5's edge polynomials
take over. **The thin branch (dimension `≤ 3`) and the edge polynomials are now the only places where a sporadic family could live. The prize is not proved.**

## Θ22. The curve branch in general: the shadow law and the coverage law `[P]` (2026-10-04, last)

*The descent (Θ18–Θ21) ends on monomial curves `σ_i = ω_it^{a_i}`, `a_i ∈ ℤ∖\{0\}`, `ω_i` roots of unity of `2`-power order, merge-free (`a_j = a_i ⟹ ω_j ≠ −ω_i`). Two general
laws govern `Φ ≡ 0` on such a curve; neither uses a case distinction.*

**Θ22.1 The shadow law** `[P]`. Every `2`-power root of unity is `≡ 1` modulo the prime `π` above `2`, so `Φ(ω_it^{a_i}) ≡ Φ(t^{a_i}) \pmod π` coefficientwise, and with
`G'' = Φ/2` (integral, with odd coefficients at every surviving vertex, since `Π_w = ±i^{|v_1|}`):
> **`Φ ≡ 0` on the curve ⟹ `G''(t^{a_1}, …, t^{a_{n_1}}) ≡ 0 \pmod 2` in `ℤ[t^{±1}]`: every exact fibre `\{α : α·a = m\}` of the integer functional `a` contains an even number of
> monomials with odd coefficient.** In particular the `±a`-faces of `𝒩(Φ)` carry an even number of odd coefficients, so they are not vertices (the face lemma again), and the
> integer vector `a` must create exact collisions among the odd monomials of `G''` in every fibre. The higher digits follow by expanding in the displacements `ω_i − 1`:
> `G''(ωt^a) = Σ_αG''_α\big(1 + Σ_iα_i(ω_i − 1) + ⋯\big)t^{α·a}`, so the `r`-th digit of the curve condition is the `r`-th-order moment of the fibres in the displacements —
> exactly the collapse expansion of the `2`-adic lanes with the configuration's exponents `k` replaced by the curve's integer exponents `a` and `ζ − 1` by `ω_i − 1`.
The curve condition is therefore the lanes' digit problem for an *integer* exponent vector, with no horizon: a curve with `Φ ≡ 0` would be a configuration whose certificate
vanishes to **every** digit.

**Θ22.2 The coverage law** `[P]`. Fix a point `i` on the curve and let `M := |a_i|`. The set `A_i := \{t : (ω_it^{a_i})^4 = −1\}` — the `4M` parameter values at which `σ_i` sits at a deep
hole — is a coset of `μ_{4M}`. By the divisor lemma in one variable (Θ18.1 at a zero `t_0` of `D(h_0)`: three terms vanish at `t_0`, the fourth must), at every `t_0 ∈ A_i` either
`W_{−h_0(t_0)}(t_0) = 0` or some `j` has `ω_jt_0^{a_j} = c\,ω_it_0^{a_i}` with `c ∈ \{−1, ±i\}`. For fixed `j` and `c` the latter is `t_0^{a_j − a_i} = c\,ω_i/ω_j`, a coset of `μ_{|a_j − a_i|}`
(or a constant identity if `a_j = a_i`: a quarter-turn couple on the whole curve, `c = ±i`), and two cosets of subgroups of the circle meet in at most `\gcd` of their orders points. Hence
> **`4|a_i| ≤ 3Σ_{j : a_j ≠ a_i}\gcd(4|a_i|,\,|a_j − a_i|) + \#\{t ∈ A_i : W_{−h_0(t)}(t) = 0\}` for every point `i` of a curve on which `Φ ≡ 0`.**
When `W` does not vanish on `A_i` this is a pure Diophantine condition on the exponent vector `a`: the hole-visits of one point must be covered, with multiplicity three, by the
exponent differences to the other points — a condition that fails for generic exponents (gcds equal to `1`) and holds only on the arithmetic lattices of exponents in which
`|a_j − a_i|` shares large factors with `4|a_i|`, the one-dimensional shadow of the couples and root relations of Θ21. `W_{−h_0}` vanishing at a point of `A_i` is a condition on the
moments at that point; vanishing on the whole coset `\{t^{a_i} = h_0/ω_i\}` is the divisibility `W_{−h_0}(t) ≡ 0 \pmod{t^{|a_i|} − (h_0/ω_i)^{±1}}`.

**Θ22.3 Status** `[D]`. The curve branch is now two explicit laws on the integer exponent vector and the root-of-unity offsets: the shadow law (a digit problem with no horizon)
and the coverage law (a gcd inequality from the four holes). Together with the extremal lemma (the point of largest `|a_i|` is root-blocked or gives a tie) they are the general
replacement for the edge-polynomial enumeration of Θ18.5; what is not proved is that no exponent vector satisfies all of them off the merge locus. The thin branch (dimension
`≤ 3`) obeys the same two laws applied to each of its free parameters. **The prize is not proved.**

## Θ23. The coefficient formula: every coefficient of the universal certificate in closed form `[P]` (2026-10-04, last)

**Θ23.1 Hole multiplicities** `[P]`. In `D(h)^2D(ih)D(−ih) = ∏_i(h − σ_i)^2(ih − σ_i)(−ih − σ_i)`, a coordinate `i` has four slots; choosing the hole in `μ_i` of them contributes
`σ_i^{4 − μ_i}` with the generating polynomial `(1 + x)^2(1 + ix)(1 − ix) = (1 + x)^2(1 + x^2) = 1 + 2x + 2x^2 + 2x^3 + x^4` in the hole-count variable (the phases `±i` of the
neighbouring holes cancel at odd counts: **a single hole choice at a coordinate can only come from the doubled hole**). So the `D`-part contributes, for a multiplicity vector
`μ ∈ \{0,…,4\}^{n_1}`, the coefficient `c_μ := ∏_ic_{μ_i}`, `c = (1, 2, 2, 2, 1)`, times `(−1)^{|μ|}h^{|μ|}`, on the monomial `σ^{4·1 − μ}`.

**Θ23.2 The formula** `[P]`. With `W_h = Σ_{f=−2}^{2}W^{(f)}h^{f}` (`W^{(0)} = 2(β + β̃)`, `W^{(1)} = Ω`, `W^{(−1)} = Ω'`, `W^{(±2)} = ±\tfrac i2Ξ_2`) and `W^{(f)} = Σ_mW^{(f)}_mσ^m`,
> **`Π_α = \dfrac{i^{n_1}}{2}\,Σ_{f=−2}^{2}\;Σ_{m}\;W^{(f)}_m\;(−1)^{|μ|}\,c_μ\;ζ_8^{|μ|+f}\,\big[\,|μ| + f ≡ 0 \pmod 4\,\big]`,  `μ := m + 2·1 − α`, `0 ≤ μ_i ≤ 4`,**
and `Φ_α = 2Π_α` for `|α| ≡ 2 \pmod 4`, `0` otherwise. (The factor `4ζ_8^{|μ|+f}` is the hole sum `Σ_hh^{|μ|+f}`; `i^{n_1}/8 · 4 = i^{n_1}/2`.) Every coefficient of `Φ_{n_1}` is thus a finite
sum over the monomials of the five moment components whose exponent exceeds `α − 2·1` by a vector with entries in `\{0,…,4\}`, weighted by `c_μ` and a sign — a formula with no
`n_1`-dependence beyond the components themselves. *Check:* at the surviving top vertex `α = (4, 3, −3, 2, …, 2, 0)` the only contributing `m` is `σ_1^2σ_2σ_3^{−1}` with `μ = 2e_{min}`,
`W^{(±2)}_m = ∓1` (the `Ξ_2`-coefficient `i(s_j − s_J) = 2i`), giving `Π_α = \tfrac{i^{n_1}}{2}·2·[(−1)ζ_8^{4} + (1)ζ_8^{0}] = 2i^{n_1}`, a unit times `2` — the vertex coefficient.

**Θ23.3 What the formula settles** `[P]`/`[D]`. (i) The exact cancellations of Θ16.3 and Θ20.3 are the coincidences `m + 2·1 − μ = m' + 2·1 − μ'` between different `(f, m, μ)` with
opposite sign-weights; they are computable monomial by monomial, so **the support, the vertices, the edges and the edge polynomials of `𝒩(Φ_{n_1})` are determined for every `n_1`
by this one formula**, with the moment components `β + β̃`, `Ω`, `Ξ_2` written out as elementary symmetric functions (Θ17.2). (ii) In particular the edge polynomial along any
edge direction `w` is `p_w(u) = Σ_tΠ_{α^*+tw}u^t` with each coefficient given by the formula, and the curve-branch statement of Θ18.5 — no `2`-power root of unity but `−1` — is a
statement about these explicit sums. (iii) The multiplicity weights `c = (1,2,2,2,1)` are the coefficients of `(1+x)^2(1+x^2)`, whose roots are `−1` (double) and `±i`: the
merge factor and the quarter-turn couple appear already at the level of a single coordinate's hole choices, which is the universal reason the pair-direction edges carry powers of
`(1 + u)` (Θ11.5) and the only other root-of-unity behaviour on an edge can come from the moment components. **The prize is not proved.**

## Θ24. Two consequences of the coefficient formula for every `n_1`: the receded vertex, and a non-pair edge whose zero is a root relation `[P]` (2026-10-04, last)

**Θ24.0 Precision on Θ23.** The sum in Θ23.2 is the coefficient of `Φ` itself (the hole sum was applied to `W_h = P_h + τP_{ih}`), so read `Φ_α = \tfrac{i^{n_1}}{2}Σ(…)` and
`Π_α = Φ_α/2`; the vertex check gives `Φ_w = 2i^{n_1}`, `Π_w = i^{n_1}`, a unit, as in Θ11.2.

**Θ24.1 The receded vertex, for every `n_1`** `[P]`. In the all-positive direction (sorted weights `w_1 > ⋯ > w_{n_1}`) the candidate `(4, 3, 2^{n_1−3}, −1)` — `Ω`'s top `σ_1^2σ_2`
(coefficient `−2`) with three hole choices at the lightest coordinate, or `Ξ_2`'s `σ_1^2σ_2σ_{min}^{−1}` (coefficient `2i`) with two — has total coefficient
`(−2)(−c_3)ζ_8^4 + (−1)(c_2)ζ_8^4 + (+1)(c_2)ζ_8^0 = −4 + 2 + 2 = 0`: **it cancels exactly, independently of `n_1`.** The next candidate `(4, 3, 2^{n_1−4}, 1, 0)` collects
`(−2)(−c_1c_2)ζ_8^4 + [(−1)(c_2)ζ_8^4 + (+1)c_2] + [(−1)c_1^2ζ_8^4 + (+1)c_1^2] = −8 + 4 + 8 = 4`, so
> **`Φ_{(4,3,2^{n_1−4},1,0)} = 2i^{n_1}`: the receded vertex of the killed all-positive direction is `(4, 3, 2, …, 2, 1, 0)` for every odd `n_1`,** the Galois lane's seven-pair finding as a theorem.

**Θ24.2 A non-pair edge and its zero** `[P]`. Let `c` be the lightest coordinate and `c'` the next. Crossing the wall `ℓ_c = 0` into `ℓ_c < 0`, the hole choices at `c` become gains
(all four slots), and the `Ξ_2`-monomial `σ_1^2σ_2σ_c^{−1}` with `μ = 4e_c + 2e_{c'}` gives the vertex `(4, 3, 2, …, 2, 0 \text{ at } c', −3 \text{ at } c)` with coefficient
`\tfrac{i^{n_1}}{2}[(−1)c_4c_2ζ_8^{8} + (+1)c_4c_2ζ_8^{4}] = −2i^{n_1}`. It beats the receded vertex exactly when `3|ℓ_c| > w_{c'}`, so the two are **adjacent across the wall
`ℓ_{c'} + 3ℓ_c = 0`**, and the edge joining them has direction `e_{c'} + 3e_c`, lattice length `1`, and polynomial
> **`p(u) = 2i^{n_1}(1 − u)`, `u = σ_{c'}σ_c^{3}`.**
Its only root of unity is `u = 1`: the edge vanishes on the coset `σ_{c'} = σ_c^{−3}` — a **root relation** `(p, q) = (−3, 1)` in the sense of Θ21 (`q − p = 4 ≡ 0 \pmod 4`),
compatible with `k ≡ 1 \pmod 4` (`k_{c'} + 3k_c ≡ 0 \pmod 4`), **not a merge.** So the expectation of Θ18.5 must be stated correctly: *the `2`-power roots of unity of the
edge polynomials of `𝒩(Φ_{n_1})` are `u = −1` on the pair edges (merges) and `u = +1` on the root-relation edges — exactly the blocking relations of the descent (Θ21.2).*
The two pictures agree: what blocks the pole recursion at a point is what makes an edge polynomial vanish.

**Θ24.3 Consequence for merge rigidity** `[P]`/`[D]`. A lattice containing a root relation `w` rationally has `Λ^⊥ ⊂ w^⊥`; the `ℓ`-face for `ℓ ∈ Λ^⊥` is the `w`-edge only when `ℓ` lies
in that edge's normal cone, an open piece of the hyperplane `w^⊥`, and a vertex elsewhere in `w^⊥`. For a rank-one lattice `ℤw` the hyperplane `w^⊥` is not covered by the normal
cones of the edges parallel to `w` (that would make every direction orthogonal to `w` a non-vertex direction), so some `ℓ ∈ Λ^⊥` has a vertex face and `Φ ≢ 0` on the coset —
consistent with the absence of binomial factors (Γ5). For higher rank, `Λ^⊥` may lie inside the union of positive-dimensional face cones; these lattices, generated by root
relations and couples, are the root-blocked cosets of Θ21.3, and the coefficient formula gives their face polynomials explicitly. **The prize is not proved.**

## Θ25. Backtracking to the core: the certificate as the weight-two part of one product, the hole square, and the law of scales `[P]` (2026-10-04, last)

**Θ25.1 The core in one line** `[P]`. `τ` (the quarter turn `σ ↦ iσ`) is translation by the `4`-torsion point `(i, …, i)` of the torus, acting on every box-generated coset
(`Σγ ≡ 0 \bmod 4`). `F` and `Q_1` are odd in `y`, so they carry `τ`-weights `1` and `3` only, and
> **`Φ = 2\,[F·τQ_1]_{\deg ≡ 2 \pmod 4} = 2i\,(F_1Q_{1,1} − F_3Q_{1,3})`,**  `F_w := \tfrac14Σ_ji^{−jw}τ^jF`, i.e. `F_1 = (F − iτF)/2`, `F_3 = (F + iτF)/2`.
(Core₂) and (MR) say: *on no admissible coset is the product `F·τQ_1` invariant under the quarter-turn translation*, equivalently `F/Q_1` is never `τ`-odd, equivalently the
quarter-turn phases `r_F = τF/F`, `r_Q = τQ_1/Q_1` (each with `r·τr = −1`) are never opposite. Everything else in this note is a way of reading that one line.

**Θ25.2 The hole square** `[P]`. Label the deep holes `h_j = ζ_8^{j}`, `j ∈ \{1,3,5,7\}`, and let `D_j = ∏_i(h_j − σ_i)`. The four chord products of the Pell form are the four
**edges** of the hole square: `L_+ ∝ D_1D_7`, `L_− ∝ D_3D_5` (the `y`-side, opposite edges), `L̃_+ ∝ D_5D_7`, `L̃_− ∝ D_1D_3` (the `z`-side). `F` and `Q_1` are sums over the
two `y`-edges with moment coefficients, `τF, τQ_1` over the two `z`-edges; a `y`-edge times a `z`-edge share exactly one corner, doubled; and the Plücker-type relation
`(D_1D_7)(D_3D_5) = (D_1D_3)(D_5D_7) = N` makes `Φ/N = Σ_{\text{corners } h}W_h\,ρ(h)` with `ρ(h_j) = D_j/D_{j+4}` (Θ17.2) — two independent units `ρ_1, ρ_7` and their inverses:
> **`Φ/N = ρ_1^{−1}\big(W_1ρ_1^2 + W_5\big) + ρ_7^{−1}\big(W_7ρ_7^2 + W_3\big)`.**
The deck group permutes `\{ρ_1, ρ_7, ρ_1^{−1}, ρ_7^{−1}\}` (with signs), and `Φ` is the alternating orbit sum of one corner term.

**Θ25.3 The law of scales** `[P]`. Each Cayley factor is `(h − σ_i)/(h + σ_i) = 1 − 2t_i(h)`, `t_i(h) := σ_i/(σ_i + h)`, so
> **`ρ(h) = Σ_{k=0}^{n_1}(−2)^k\,e_k\big(t_1(h), …, t_{n_1}(h)\big)`,  and  `Φ/N = Σ_{k=0}^{n_1}(−2)^k\,T_k`,  `T_k := Σ_hW_h\,e_k(t(h))`.**
At an admissible point `v(t_i(h)) = −1` exactly (`σ_i + h` is a chord of valuation `1`), so the `k`-th layer sits at valuation `≥ kn + v(T_k)` with `v(T_k) ≥ v_{\min}(W) − k`:
**successive layers are one fold apart**, and the certificate's valuation (observed between `n` and `4n`) is decided by ties between the heads of consecutive layers — this is the
`2`-adic lanes' digit ladder in closed form, with the digits indexed by the elementary symmetric functions of the hole coordinates `t_i(h)`. The zeroth layer is `T_0 = Σ_hW_h =
8(β + β̃) = 16(λ_1μ_1 − 1)`, the pair correlation of §8.7/Θ13 (valuation `4n + 2·\min_{i<l}2^{v_2(k_i−k_l)}`). The first layer, by partial fractions over the hole square
(`Σ_h h^f/(σ + h) = 4σ^{3−f}/(σ^4 + 1)` for `f = 0, 1`, and `−4σ^{2}/(σ^4+1)`, `−4σ/(σ^4+1)`, `4σ/(σ^4+1)` for `f = −1, 2, −2`), is
> **`T_1 = 4Σ_{i}\dfrac{Bσ_i^4 + Ωσ_i − Ω'σ_i^3 − iΞ_2σ_i^2}{σ_i^4 + 1}`,**  `B = 2(β + β̃)`,
a sum over the points of a cubic in `σ_i` with the global moment coefficients, resonating at the deep-hole content `σ_i^4 + 1 = σ_i^2c_i` of each point; `T_k` is the same with
`k`-subsets and `e_k`.

**Θ25.4 Where the general core stands after backtracking** `[D]`. The algebraic chain (Θ2–Θ4) is complete and exact. The one remaining mathematical object is the finite list of
**face-blocked lattices**: admissible lattices `Λ`, generated by couples `m(e_l ∓ e_i)` and root relations `qe_j − pe_i` (`p ≡ q \bmod 4`), whose orthogonal space lies entirely in
the union of the normal cones of the positive-dimensional faces of `𝒩(Φ_{n_1})` — for every other lattice the face lemma gives a vertex and `(MR)` holds (Θ11.1, Θ24.3). For the
face-blocked ones the face polynomials are explicit (Θ23) and the question is their vanishing on the components, a finite root-of-unity problem per generator type; the
descent of Θ18–Θ21 is the same problem seen from the poles. The law of scales is the `2`-adic form of the same chain: a vanishing coset would be one on which every layer `T_k`
cancels against its neighbours to all orders, and the zeroth and first layers are now explicit for every `n_1`. **The prize is not proved.**

---

## Θ26. The valuation technique (Stickelberger, McEliece, Ax–Katz, Adolphson–Sperber) applied to the core: the content law, the Hodge bound, merge additivity, and the couple chord law `[P]`/`[D]` (2026-10-04, last; general, no cases)

*The sister theorems of this family compute the exact `p`-adic valuation of a sum over roots of unity by a digit count (Stickelberger, Gross–Koblitz), bound the `p`-divisibility of a
count or a weight by the shortest multiplicative relation among the frequencies (McEliece, Ax–Katz), and bound the Newton polygon of an exponential sum from below by a Hodge polygon
read off the Newton polytope (Adolphson–Sperber). Here all three are transplanted to `G'' = G/2` (content one, main draft §63) at an admissible point `P_k`, horizon `n = 2^M ≥ 32`,
`ζ = ζ_{2n} = t`, `π = t − 1`, `v(π) = 1`, `v(2) = n`, `i = t^{n/2}`, `ε := 1 + i`, `v(ε) = n/2`.*

**Θ26.0 The quarter-fold** `[P]`. `ℤ[t]/(t^n + 1) = ℤ[i][t]/(t^{n/2} − i)` is free over `ℤ[i]` with basis `t^r`, `0 ≤ r < n/2`. Hence every value has a unique expansion
> **`G''(P_k) = Σ_{0 ≤ r < n/2} a'_r(k)\,t^r`,  `a'_r(k) := Σ_{α : α·k ≡ r \pmod{n/2}} G''_α\, i^{(α·k − r)/(n/2)} ∈ ℤ[i]`,**
the **quarter-fold** of the coefficient array along the functional `α ↦ α·k \bmod n/2` with the `μ_4`-twist. It is the image of `G''` in the twisted group ring
`ℤ[i][ℤ^{n_1}/Λ^{(4)}_k]`, `Λ^{(4)}_k := \{γ : γ·k ≡ 0 \pmod{n/2}\}`, `χ^{(4)}_k(γ) := i^{γ·k/(n/2)}` (the `4`-torsion relation lattice: it contains the sign lattice `Λ_k` of Θ2 and the
couples `e_l − e_i` with `χ = ±i`). Two monomials of `G''` in one `Λ^{(4)}_k`-coset differ by a box vector, so the fold is the fold along the **small lattice** `Λ := Λ^{(4),sm}_k`
generated by the box relations, with the restricted character `χ`: **`a'(k)` depends on `(Λ, χ)` only**, and `(Λ, χ)` ranges over a finite set independent of the horizon.

**Θ26.1 The content law** `[P]`. Let `b'_m := Σ_r a'_r\binom rm` (`0 ≤ m < n/2`), the binomial transform of the quarter-fold, so that `G''(P_k) = Σ_m b'_m π^m` by `t^r = (1+π)^r`.
Let `s_ε(k) := \min_m v_ε(b'_m) = \min_r v_ε(a'_r)` (the two contents agree: the Pascal matrix is unitriangular) and `m^*(k) := \min\{m : v_ε(b'_m) = s_ε\}`. Then
> **`v_π\big(G''(P_k)\big) = \tfrac n2\,s_ε(k) + m^*(k)`,  `0 ≤ m^* < n/2`,**
because the terms at content level have the distinct valuations `\tfrac n2 s_ε + m < \tfrac n2(s_ε + 1)` and every other term has valuation `≥ \tfrac n2(s_ε+1)`. Consequences:
- *(i) Nonvanishing is the content.* `G''(P_k) ≠ 0 ⟺ a'(k) ≠ 0 ⟺ s_ε(k) < ∞`: the matching theorem (Lucas L10.1, Θ2) in valuation form, now with the `4`-torsion lattice, and with
  **no sporadic branch**: every configuration lies on the coset cut out by its own small lattice, and `(Core₂)` says exactly that the quarter-fold of `G''` along every realisable
  `(Λ, χ)` is nonzero. In the note's units `s(k) = ⌊s_ε/2⌋` and the tie-free formula `v = ns + ω` of L11 has `ω = (s_ε \bmod 2)\tfrac n2 + m^*`.
- *(ii) The content bound is automatic.* `s_ε` is a function of `(Λ, χ)`, which take finitely many values, so `\max s_ε` over all admissible configurations at all horizons is a
  finite number `C(n_1)` as soon as no `(Λ, χ)` is a vanishing datum; Θ6.1 is the archimedean estimate `C ≤ 2\log_2\|Φ\|_∞` of that number. The two statements are the same.
- *(iii) The relation-free stratum, exactly.* If `Λ = 0` the fold is injective, `a'` is the coefficient vector up to `μ_4`, `s_ε = 0` (the receded vertex `i^{n_1}` of Θ24.1 is an
  `ε`-unit), and, with `S` the set of monomials of `G''` with `ε`-unit coefficient and `r_α := α·k \bmod n/2`,
  > **`v_π(G''(P_k)) = m^*(k) = \min\{m : \#\{α ∈ S : m ⪯ r_α\} \text{ odd}\} < n/2`,**  `⪯` = bitwise containment (Lucas),
  the Stickelberger digit formula of this problem. This sharpens Θ3.1 (`v < n`) to `v < n/2`, and `m^* ≡ 0 \pmod 4` (Θ26.2).
- *(iv) The fine digit is bounded away from the top* `[P]`. For relation-free `k`, `m^* < n/2 − 2^j` whenever `|S|\,2^j < n/2`. Proof: `b'_m \bmod ε` is the zeta transform over the
  Boolean lattice of bits of the indicator of `\{r_α\}`; if it vanishes for all `m < n/2 − 2^j` then, by Möbius inversion mod `2`, the indicator depends on `r \bmod 2^j` only, so
  `\{r_α\}` is a union of residue classes mod `2^j` in `[0, n/2)`, of size a multiple of `n/2^{j+1} > |S|`: impossible unless empty. ∎
- *(v) The shadow law in general* `[P]`. `s_ε(k) ≥ 1 ⟺ a' ≡ 0 \bmod ε ⟺` every `Λ`-coset contains an even number of monomials of `S` (signs and `μ_4`-twists are invisible mod `ε`).
  So `s_ε ≥ 1` forces `Λ ≠ 0` and forces every vertex of `𝒩(G'')` with unit coefficient to be matched to another unit monomial by a box relation in `Λ`: Θ22's law for curves holds for
  every lattice, and it is the Ax–Katz direction (divisibility needs a relation).

**Θ26.2 The quarter turn is a Galois element** `[P]`. For `j ≡ 1 \pmod 4` the automorphism `g_j: t ↦ t^j` fixes `ℤ[i]` and `g_j(G''(P_k)) = G''(P_{jk})`. Since `σ_i^{n/2} = i^{k_i} = i`,
`j = 1 + n/2` sends `P_k` to `τP_k = iP_k`, and `G''` has `τ`-weight `2` (Θ25.1): **`g_{1+n/2}\big(G''(P_k)\big) = −G''(P_k)`**. Hence `G''(P_k) = t^2X` with `X ∈ ℤ[ζ_{n/2}]` (all
`α·k ≡ 2 \bmod 4`), `v_π(G''(P_k)) = v_π(X) ∈ 4ℤ`, and `m^* ≡ 0 \pmod 4` since `n/2 ≡ 0 \pmod 4`; this is the valuation form of `G'' = 2\cos(2π/n)·Z` (Γ0–Γ2, §89). Writing
`k = 1 + 4κ`, `κ ∈ (ℤ/(n/2))^{n_1}`, and `w(α) := (|α| − 2)/4`, **`X = Σ_α G''_α\,ζ_{n/2}^{\,w(α) + κ·α}`**: the admissible problem at horizon `n` is the *unrestricted* torsion problem
at horizon `n/4` for the translated certificate `G''(t·x)`, the class condition `k ≡ 1 \pmod 4` having become the weight phases `ζ_{n/2}^{w(α)}`, and admissibility the condition
`κ_i ≢ κ_l \pmod{n/4}`.

**Θ26.3 The Hodge bound** `[P]`. Let `ℓ ∈ Λ^⊥ ⊂ ℝ^{n_1}` and `F_ℓ` the face of `𝒩(G'')` it exposes. `ℓ` is constant on `Λ`-cosets, and the cosets on which it is maximal meet the support
only inside `F_ℓ`; so on those cosets the fold of `G''` **is** the fold of the face polynomial `G''_{F_ℓ}`, and
> **`s_ε(k) ≤ \operatorname{cont}_ε\big(\text{fold}_{(Λ,χ)}\,G''_{F_ℓ}\big)`  for every `ℓ ∈ Λ^⊥`.**
This is the face lemma (Θ11.1) with a number attached: the Newton polygon of `G''` on the coset lies above the Hodge polygon of its `Λ^⊥`-exposed faces, with equality (the *ordinary*
case, `s_ε = 0`) whenever some exposed face is a vertex with unit coefficient. A lattice is **face-blocked** (Θ25.4) exactly when every exposed face is positive-dimensional, and
then the object to compute is `\text{fold}_{(Λ,χ)}G''_{F_ℓ}`, explicit from Θ23. The law of scales (Θ25.3) is the same bound in Dwork's form: hole coordinates of valuation `−1`,
one factor `2` per layer, the layers one fold apart.

**Θ26.4 Merge additivity** `[P]`. At a configuration containing an antipodal pair (a point of the merge locus, not admissible, but produced by the fold tower from admissible points one rung down), `Φ_{n_1}(…, σ_a, −σ_a, …) = −c_a^2\,Φ_{n_1−2}` with `c_a = σ_a^{−2}(σ_a^4 + 1)`, and `v(σ_a − h) = 1` for each deep hole `h`
(`h/σ_a` has order `2n`), so `v(c_a) = 4` and
> **`v_π\big(G''_{n_1}(P_k)\big) = 8 + v_π\big(G''_{n_1−2}(\text{rest})\big)`  exactly;**
for `p` merged pairs over a relation-free core, `v = 8p + m^*(\text{core})`. Each pair adds `8` to the fine digit and raises the content only by a carry — Stickelberger's additivity
under the merge tower — and this reproves `(MR)` on the pure merge families with the valuation attached.

**Θ26.5 The couple chord law** `[P]`. For a quarter-turn couple `σ_b = iσ_a`: `y_b = z_a`, `z_b = −y_a`. So the `y`-chord product `L_s = ∏_i(s\sqrt2 − y_i)` contains
`(s\sqrt2 − y_a)(s\sqrt2 − z_a)` and the `z`-chord product `L̃_s` contains `(s\sqrt2 − z_a)(s\sqrt2 + y_a)`, and since `z_a^2 − 2 = −(y_a^2 − 2) = −c_a`,
> **`L_sL̃_s = −c_a\,(s\sqrt2 − z_a)^2\,L_s^{∘}L̃_s^{∘}`,  `L_sL̃_{−s} = c_a\,(s\sqrt2 − y_a)^2\,L_s^{∘}L̃_{−s}^{∘}`**  (`∘` = the other `n_1 − 2` points).
Every one of the four products in the Pell form of `Φ` (Θ25.2) is divisible by the deep-hole content `c_a` of the couple, so `Φ|_{σ_b = iσ_a} = c_a·B`, `v = 4 + v(B)`, where `B` is a
bilinear form in the chord products of the remaining points whose coefficients are the couple's moments `(y_a, z_a)` mixed into the global ones. The couple fold of Θ26.3 is
`B` folded along the rest of `Λ`; the quarter-turn kill rule of Θ20 is the statement that `B`'s exposed faces inherit this factor structure.

**Θ26.6 Status** `[D]`. Technique 4 turns the finite list of Θ25.4 into one valuation statement: `(Core₂) ⟺ \max_{(Λ,χ)} s_ε < ∞ ⟺` for every realisable `(Λ, χ)` some exposed face
of `𝒩(G'')` has a fold of finite content along the coset. Relation-free, pure-merge and vertex-exposed lattices are ordinary (`s_ε` computed exactly); the residual object is unchanged —
the face-blocked lattices — but it is now a content computation of explicit face polynomials, with the couple chord law giving the factor `c_a` per couple. **The prize is not proved.**

---

## Θ27. Three identities from the leading-coefficient diagnosis, and the horizon dictionary `[P]`/`[D]` (2026-10-04, last; general, no cases)

**Θ27.0 Three identities** `[P]` (derived by hand while testing the Fox/Tao leading-coefficient technique; banked here).
- *(a) The two numerators agree to e-degree three.* With `a = Σ_j e_{2j}2^{(n_1−1)/2−j}`, `b = −Σ_j e_{2j+1}2^{(n_1−1)/2−j}` (the Pell vector of `∏(Y − y_i)` at `Y^2 = 2`),
  `Q_1 = e_1a + b = Σ_{j≥1}2^{(n_1−1)/2−j}(e_1e_{2j} − e_{2j+1})` and `F = Q_2 + (n_1−1)Q_1 = (n_1 − 3)\,Q_1 + R`, where
  > **`R := (e_3 + 2e_1)a + (e_2 + 2)b = Σ_{j≥2}2^{(n_1−1)/2−j}\big[(e_3 + 2e_1)e_{2j} − (e_2 + 2)e_{2j+1}\big]`**
  is the three-point numerator (`F` at `n_1 = 3`): its `j = 0, 1` terms cancel exactly, so `R ≡ 0` for `n_1 = 3` (this is `Φ_3 ≡ 0` of Θ0) and `R` starts at e-degree five in general. Hence
  > **`Φ = 2(n_1 − 3)\,Q_1·τQ_1 + \big(R·τQ_1 + τR·Q_1\big)`,  `Q_2 = R − 2Q_1`.**
- *(b) The certificate at the total collision.* At `σ = (1, …, 1)`, with `u_i = σ_i − 1`: `z_i = 2iu_i − iu_i^2 + O(u^3)`, `y_i = 2 + O(u^2)`, and with `(\sqrt2 − 1)^{n_1} = p + q\sqrt2`
  (`p^2 − 2q^2 = −1`, `p < 0 < q`), `Q_1(2,…,2) = −2^{(n_1+1)/2}(n_1p + q)`, `F(2,…,2) + (n_1−3)Q_1(2,…,2) = −2^{(n_1+3)/2}\big[n_1(n_1^2−4)p/3 + (n_1^2−2)q\big]`, so
  > **`Φ = c_{n_1}\,(e_1e_2 − e_3)(u) + O(u^4)`,  `c_{n_1} = 2^{n_1+3}\,i\,\big[n_1(n_1^2−4)p/3 + (n_1^2−2)q\big] ≠ 0`,**
  the bracket being negative for every `n_1 ≥ 5` (`|p| > \sqrt2\,q − 1/q` and `3(n_1^2−2) < n_1(n_1^2−4)`). The certificate vanishes to order exactly three at the collision, with a
  `2`-adic content `2^{n_1+3}` in its initial form: the leading-coefficient test at `t = 1` (Fox's branched covers, Tao's Chebotarev) is dead at every low order, and the expansion of Θ25.3/Θ26
  must be centred at the deep holes, where the chords have valuation one.
- *(c)* `z_i^2 − 2 = −(y_i^2 − 2) = −c_i`: the sine and cosine Pell norms are negatives, `b̃^2 − 2ã^2 = −(b^2 − 2a^2)`.

**Θ27.1 The horizon dictionary** `[P]` for the identities, `[D]` for the names. Write `ω_i(h) := h/σ_i`, a root of unity of order `2n`. The hole coordinate of Θ25.3 is a **Fermi factor**,
> `t_i(h) = \dfrac{σ_i}{σ_i + h} = \dfrac1{1 + ω_i(h)}`,  `1 − 2t_i(h) = \dfrac{ω_i − 1}{ω_i + 1}`,
the identity `1 − 2n_F = \tanh(βε/2)` of a fermionic mode with `e^{β(ε−μ)} = ω_i`: the corner holonomy `ρ(h) = ∏_i(1 − 2t_i(h))` is a product of `\tanh`'s over the points seen from the
hole, and the law of scales `ρ = Σ_k(−2)^ke_k(t)` is its grand-canonical expansion with fugacity `−2`. The points `σ_i = t^{k_i}`, `k_i` odd, are the **fermionic Matsubara frequencies** of a
thermal circle of length `2n`, the class `k ≡ 1 \pmod 4` is one chirality, and the quarter-turn Galois element `g_{1+n/2}` (Θ26.2) acts on the certificate by `−1`: **the certificate is
antiperiodic under the quarter shift**. The dictionary then reads: the **hole square** (Θ25.2) is the horizon and its four corner holonomies `ρ(h)` are the horizon data, the certificate being
the corner sum `Σ_hW_hρ(h)` with the moment prefactors as surface charges (Θ17); the **total collision** `σ = (1,…,1)`, where every `2`-power torsion point reduces modulo `π`, is the tip,
and Θ27.0(b) says the tip is degenerate; the **zeroth law** is `v(σ_i − h) = 1` for every point and every hole (constant surface gravity on the horizon); the **first law** is the content law
Θ26.1 with its quanta — `m^* ∈ 4ℤ`, `+8` per merged pair, `+4` per couple (Θ26.4–26.5) — an equally spaced valuation spectrum; the **Penrose inequality** is Θ6.1, the archimedean size
`\|Φ\|_∞` bounding the `2`-adic content; the **attractor mechanism** is Θ26.0, the content depending only on the charges `(Λ, χ)` and not on the horizon `n`; **no hair** is merge rigidity
`(MR)`, every vanishing coset generated by merges; **mode stability** is `(Core₂)` itself.

**Θ27.2 The core problem in that framing** `[D]`. *The horizon functional `Σ_{h^4=−1}W_h∏_i\tanh_i(h)`, a weighted sum over the four corners of products of the fermionic polarisations of the
points seen from each corner, has no zero mode on the admissible fermionic frequency lattice at any temperature `2n`.* The framing suggests three things and proves none: (i) a Whiting-type
transformation — a change of frame in which the weight-two projection `2[F·τQ_1]_{2}` becomes a definite form; blocked in the given frame because `Φ` is real and inversion-odd on the torus
(it changes sign), so any such frame must mix the corners; `[C]`; (ii) a monotone quantity along the fold tower (Geroch's mass under inverse mean curvature flow in the Penrose inequality),
which is the rung series of Θ6.2, the valuation accumulating the zeros rung by rung — monotone, but in the direction that bounds the content from below; (iii) an entropy function extremised
over the near-horizon data, which is the Hodge bound Θ26.3: the content is at most the minimum, over directions orthogonal to the lattice, of the content of the exposed face folded along the
coset. The mathematics that the dictionary adds is Θ27.1's identity: the hole coordinates are Fermi factors and the corner holonomies are products of `\tanh`'s, so every statement of the
law of scales is a statement about a free-fermion partition function at imaginary temperature, with `2` as the fugacity and the folds as the Matsubara halvings. **The prize is not proved.**

---

## Θ28. The chamber lemma: which faces the Hodge bound sees, and the exact rank-one criterion `[P]`/`[D]` (2026-10-04, last; general, no cases)

**Θ28.1 Chamber lemma** `[P]`. Let `Λ` be the small lattice of a configuration (Θ26.0), `V := Λ^⊥ ⊂ ℝ^{n_1}`, and `ℓ ∈ V` generic (outside the finitely many lower-dimensional cones
`V ∩ N(F)` with `\dim(V ∩ N(F)) < \dim V`). Then the face `F_ℓ` of `𝒩(G'')` exposed by `ℓ` has `N(F_ℓ) ⊇` an open subset of `V`, so the linear space `D_{F_ℓ}^⊥ ⊇ N(F_ℓ)` contains `V`:
> **`D_{F_ℓ} ⊂ Λ_ℝ`,  hence `\dim F_ℓ ≤ \operatorname{rank}Λ`,**
and the fold of `G''_{F_ℓ}` along `(Λ, χ)` is the evaluation of the face polynomial on the finitely many `Λ`-cosets of `F_ℓ ∩ ℤ^{n_1}` — a single number `G''_{F}(χ) := Σ_{α∈F}G''_α\,χ(α − α_0)`
when `Λ ∩ D_F` is saturated in `D_F ∩ ℤ^{n_1}`. The Hodge bound Θ26.3 therefore reads: **`s_ε(Λ, χ) ≤ \min_{\text{chambers}} v_ε\big(G''_{F_ℓ}(χ)\big)`**, a minimum over the chambers of `V`
of face values of faces of dimension at most the rank, and `(Λ, χ)` is a vanishing datum only if every chamber face of `𝒩(G'')` vanishes at `χ`. For `\operatorname{rank}Λ = 1` the chamber faces
are vertices and edges parallel to the generator; for rank two, vertices, edges in `Λ`-directions and `2`-faces with direction plane `Λ_ℝ`. These are the explicit objects of Θ23–Θ24.

**Θ28.2 The rank-one criterion** `[P]`. Let `Λ = ℤγ`, `V = γ^⊥`. A vertex `v` is exposed by some `ℓ ∈ V` iff `V` meets the open normal cone `N(v) = \operatorname{int}(T_v^∘)`, `T_v` the
tangent cone of `𝒩(G'')` at `v`; by Farkas this fails iff `γ ∈ T_v` or `−γ ∈ T_v`. Hence
> **`ℤγ` is face-blocked iff `±γ ∈ T_v` for every vertex `v` of `𝒩(G'')`;**
otherwise some vertex is a chamber face and `s_ε(ℤγ, χ) = 0` (the configuration is as shallow as a relation-free one, Θ26.1(iii)). When it is face-blocked, every chamber face is an edge `E ∥ γ`
and `s_ε(ℤγ, χ) ≤ \min_{E ∥ γ}v_ε\big(G''_E(χ)\big)`, `G''_E(u)` the edge polynomial; so a rank-one vanishing datum needs **every** edge parallel to `γ` to vanish at `u = χ(γ)`. By Θ24 the edge
zeros are `u = −1` on pair edges and `u = +1` on root edges: a rank-one vanishing datum is a merge (`χ = −1` on a pair direction, inadmissible) or a root relation `σ_{c'} = σ_c^{−3}` with
`χ = 1` on **all** edges in that direction — the two blocking relations of Θ21, now with the quantifier "all `γ`-edges" attached. The earlier remark "rank-one root lattices still have vertex
directions" (Θ24.3) is the case `±γ ∉ T_v` for some `v`; the criterion says exactly when it applies.

**Θ28.3 What decides the blocked case** `[D]`. On a face-blocked `(ℤγ, χ)` with all `γ`-edges vanishing, the non-generic `ℓ ∈ V` expose `2`-faces `F ⊃ E`; folding `G''_F` along `ℤγ` at `χ` sums
each lattice line of `F` parallel to `γ` with the weights `χ^j`; the two boundary lines are the vanishing edges, and the interior lines are not faces, so their sums are unconstrained by Θ24 —
the fold of a `2`-face can be nonzero even when both of its `γ`-edges vanish. The rank-one residue is therefore: the root-direction `2`-faces of `𝒩(G'')`, their interior line sums at
`u = 1`, explicit from Θ23. The same chamber structure handles higher rank: a rank-`r` lattice is face-blocked iff `Λ^⊥` is covered by normal cones of faces of dimension `≤ r` with direction
space inside `Λ_ℝ`, and the decision is the fold of those faces. **The prize is not proved.**

---

## Θ29. Backtracking from the final proof: the base case is proved, the slicing induction is unconditional at seven, and the deep-hole vectors are the root edges `[P]`/`[D]` (2026-10-04, last)

**Θ29.0 Correction to Θ24.3** `[X]`. The sentence "for a rank-one lattice `ℤw` the hyperplane `w^⊥` is not covered by the normal cones of the edges parallel to `w`" is not justified in
general (a `w`-prism is covered); the exact criterion is Θ28.2 (`±w ∈ T_v` for every vertex). Nothing downstream used the sentence; Θ5.3 and Γ5 stand on their own routes.

**Θ29.1 The base case** `[P]` (main draft §4, `[P]` there for every `n ≥ 32`). For `n_1 = 5` the certificate factors as `G = 2∏_{i<l}(σ_i + σ_l)·𝒮` with `v(𝒮) = 20` at every
admissible point, so **`(Core₂)_5` holds**, equivalently `(MR_5)`: `Φ_5` has no admissible vanishing datum at any horizon. In the language of Θ26, `s_ε` is bounded for five pairs by
an exact formula.

**Θ29.2 The slicing induction is unconditional at seven** `[P]`. Θ5.2 needs `(MR_{n_1−2})` only in its generic case; with Θ29.1 it applies to `n_1 = 7` as stated: *every admissible
vanishing datum `(Λ, χ)` of `Φ_7` contains, for every pair `(i, l)`, a collision `m(e_l − e_i)`, a deep-hole vector `(4+m)e_i − m\,e_l`, or a linked vector `(e_b − e_a) − m(e_l − e_i)`*
(property **S**). In general `(Core₂)_{n_1−2} ⟹` every admissible vanishing datum of `Φ_{n_1}` has property S, and `(Core₂)_{n_1}` follows once property-S lattices carry no admissible
vanishing datum — the finite lattice problem per `n_1` of Θ5.2, now with a proved bottom. The induction to infinity the brief asks for is this ladder, and its only open rung is the
property-S problem, uniformly in `n_1`.

**Θ29.3 Deep-hole vectors are the root edges** `[P]`. The deep-hole case of Θ5.2 is `σ_i^4 = −1` on the merge slice, i.e. `(4+m)e_i − m\,e_l ∈ Λ`: a two-point relation `σ_i^{4+m} = ±σ_l^{m}`
with `(p, q) = (4+m, m)`, `p − q = 4`. Θ24.2's edge direction `e_{c'} + 3e_c` is the case `m = −3`, and Θ21's root relations `p ≡ q \pmod 4` contain all of them. So the three pictures
coincide: what blocks the merge slice at a pair (the slice sits on a deep-hole divisor) is what makes a Newton-polytope edge vanish at `u = 1`, is what blocks the pole recursion.
On such a pair the coset is tangent to the deep-hole divisor `σ_i^4 = −1`, and the chord `σ_i − h` of Θ25.3 is no longer of valuation one: the zeroth law of Θ27.1 fails exactly there.

**Θ29.4 The shape of the final proof** `[D]`. (i) Base `(Core₂)_5` (Θ29.1). (ii) Step: property S at `n_1` (Θ29.2). (iii) A property-S lattice is, by the chamber lemma, decided by faces of
dimension `≤ \operatorname{rank}Λ` with direction space in `Λ_ℝ`; its two-point vectors (collisions and root relations) and four-point vectors (linked) are the edge and block-face
directions of Θ14 and Θ24, and every collision and linked vector is a pair-type direction whose face values are powers of `(1 + u)` at `u ∈ \{±i\}` (couples) or block symmetric functions
(Lemma E), both nonzero; the only vanishing face values come from root directions at `u = 1`. (iv) Hence the final step is: *a property-S lattice all of whose chamber faces are
root-direction faces does not exist for admissible characters*, equivalently the interior line sums of Θ28.3 are nonzero. This is one explicit polytope statement for every `n_1`,
and it is the whole residue. **The prize is not proved.**

---

## Θ30. The unified object: the Cayley cocycle of the configuration, the fold tower as a Kummer tower, and the poles/holes/Fourier/Laplace dictionary `[P]`/`[D]` (2026-10-04, last)

**Θ30.1 The object** `[P]`. Let `B_σ(z) := ∏_i(z − σ_i)` (the configuration polynomial) and
> **`R_σ(z) := ∏_i \dfrac{z − σ_i}{z + σ_i} = (−1)^{n_1}\dfrac{B_σ(z)}{B_σ(−z)}`,**
so that `ρ(h) = R_σ(h)` (Θ17, Θ25). Its identities, all immediate: (i) **cocycle** `R_σ(z)R_σ(−z) = 1` (hence `ρ(−h) = ρ(h)^{−1}`, the two independent units of Θ25.2); (ii) **rotation**
`R_{iσ}(z) = R_σ(−iz)` (the quarter turn of the points is the quarter turn of the hole square); (iii) **merge invisibility** `R_{σ ∪ \{a, −a\}} = R_σ` (an antipodal pair cancels in `R`;
the merge rule `Φ ↦ −c_a^2Φ_{n_1−2}` is this plus the moments); (iv) **norm along the tower** `B_{σ^2}(z^2) = (−1)^{n_1}B_σ(z)B_σ(−z)`: the fold `σ ↦ σ^2` is the norm for the double
cover `z ↦ z^2` with deck transformation the antipode, and `R_σ = ±B_σ/B_σ^{g}` is the Hilbert-90 cocycle of that cover; the quarter turn is the deck group of `z ↦ z^4`, and the deep
holes `h^4 = −1` are the fibre of that cover over the antipode of the bottom. On the unit circle `R_σ ∈ i^{n_1}ℝ` (`(e^{iφ} − e^{iθ})/(e^{iφ} + e^{iθ}) = i\tan\tfrac{φ−θ}{2}`): `R_σ` is a
product of tangents, the real form of the Fermi factors of Θ27.1. The certificate is
> **`Φ_{n_1} = −\tfrac{i^{n_1}}{8}\Big(∏_ic_i\Big)\,Σ_{h^4 = −1}W[p_1, p_2, p_3](h)\,R_σ(h)`,**
`W` a Laurent polynomial of degree two in `h` whose coefficients are quadratic in the first three power sums of the points (the first three Fourier coefficients of the empirical measure
`Σ_iδ_{σ_i}`, via `e_1, e_2, e_3` of `y` and `z`). So the certificate couples the **low Fourier modes** of the configuration (through `W`) with its **full Cayley cocycle** (through `R`),
sampled at the four holes.

**Θ30.2 Poles and holes are Fourier-dual** `[P]`. For any `g` meromorphic on the sphere, `Σ_{h^4=−1}g(h) = Σ_h\operatorname{Res}_{z=h}\dfrac{4z^3g(z)}{z^4+1} = −Σ_{p ∉ μ_8}\operatorname{Res}_{z=p}\dfrac{4z^3g(z)}{z^4+1}`.
With `g = h^fR_σ` the other poles are the antipodes `z = −σ_i` (and `0, ∞`), so **the hole sum equals minus the sum over the points' antipodes of the residues of `4z^{f+3}R_σ(z)/(z^4+1)`**:
this is the first layer `T_1 = 4Σ_i(Bσ_i^4 + Ωσ_i − Ω'σ_i^3 − iΞ_2σ_i^2)/(σ_i^4+1)` of Θ25.3 (the residue at `−σ_i` carries `σ_i^4 + 1 = σ_i^2c_i`), the residue identity of the main draft §9.3,
and the deep-hole divisor lemma of Θ18 (a point at a hole is a zero of `R` at `h` and a pole at `−h`). The four holes and the `n_1` antipodes are the two sides of one residue theorem — the
discrete Fourier (Poisson) duality between a sum over the roots of `z^4 + 1` and a sum over the poles of the summand.

**Θ30.3 Dictionary** `[D]`. *Fourier:* the coefficient array `Φ_α` is the Fourier transform of `Φ` on the torus; evaluation at a torsion point is sampling; the quarter-fold of Θ26.0 is
**aliasing** modulo `n/2`, the relation lattice is the aliasing lattice, and a vanishing datum is an aliased spectrum that cancels — the failure of the uncertainty principle at composite
order (Θ1). *Laplace, archimedean:* the Newton polytope is the tropical limit `\log|Φ(e^{x})| ∼ h_{𝒩}(x)`; the faces are the saddle points, and the face lemma is Laplace's method at the
toric boundary. *Laplace, `2`-adic:* the Newton polygon of Θ26.1 is the Legendre dual of the valuations, Dwork's picture; the Hodge bound Θ26.3 is its lower envelope from the faces.
*Mellin/thermal:* the fugacity expansion of Θ25.3/Θ27.1 is the Laplace transform in the particle number. *Residues:* Θ30.2. *The tower:* `z ↦ z^2` is the Kummer tower of the `z`-line,
`B_σ` is norm-compatible along it, `R_σ` is its Hilbert-90 cocycle, and the folds of the `2`-adic lanes are the norms.

**Θ30.4 The mechanism for the induction, in this object** `[D]`. Induction on `n_1` is merge invisibility (iii): a pair `\{a, −a\}` leaves `R` unchanged and enters only through
`∏c` and the three low modes in `W`; the slicing induction Θ5.2/Θ29.2 is the statement that `W` with two points merged is `W` of the rest up to the `c_a^2` factor. Induction on the horizon is
the norm (iv): a configuration one fold down is the norm of the configuration, and the shadow law Θ22/Θ26.1(v) is `R_{σ^2}(z^2) ≡ R_σ(z)^2 \pmod 2`. The twist is (ii): the quarter turn
rotates the hole square and acts on the certificate's value by `−1` (Θ26.2). Property S (Θ29.2) says that on a vanishing coset every pair is invisible (collision), tangent to a hole
(root relation: the pair's chord passes through a pole of `R`), or linked through another pair; the residue identity Θ30.2 moves the whole statement from the four holes to the `n_1`
antipodes, where it reads: *the sum over the points of the residues of `W·R/(z^4+1)` at their antipodes never vanishes on an admissible torsion configuration.* **The prize is not proved.**

---

## Θ31. Backtracking from the one proved case: the diagonal expansion, where the configuration enters only through its depths `[P]`/`[D]` (2026-10-04, last; general)

**Θ31.0 What the proof of `n_1 = 5` actually does** `[D]` (main draft §4). It strips the Vandermonde, writes every admissible point as `σ_i = t(1 + δ_i)` with `t = ζ_{2n}` and `v(δ_i) ≥ 4`,
computes the symmetric part on the **diagonal** `(x, …, x)` as a one-variable polynomial with exact valuation `20` at `x = t`, and shows every off-diagonal Taylor term is smaller.
The class condition `k ≡ 1 \pmod 4` is exactly what makes the configuration a `2`-adic cluster: `σ_i/t = ζ^{k_i−1} ∈ μ_{n/2}`, so **every admissible configuration is the diagonal point `t`
times a configuration two folds down**, `σ = t·ω`, `ω ∈ μ_{n/2}^{n_1}`, `δ_i = ω_i − 1`, `v(δ_i) = d_i := 2^{v_2(k_i − 1)} ≥ 4` (the point's *depth*).

**Θ31.1 The diagonal expansion** `[P]`. Expanding the translated certificate `Φ(t·x)` at `x = 1`:
> **`Φ(σ) = Σ_{m ∈ ℕ^{n_1}} M_m(t)\,δ^m`,  `M_m(t) := Σ_α Φ_α\,t^{|α|}∏_i\binom{α_i}{m_i} ∈ ℤ[i][t^{±1}]`,**
a finite sum of **twisted moments**: one-variable Laurent polynomials in `t` of degree at most that of `Φ`, depending on `n_1` only, symmetric under permutations of the multi-index.
At `t = ζ_{2n}` with `n/2` larger than the exponent range, the quarter-fold of `M_m` is injective, so by Θ26.1 **`v(M_m(t)) = \tfrac n2 s_m + m^*_m` with `s_m = \operatorname{cont}_ε(M_m)` and
`0 ≤ m^*_m ≤ 8n_1`**, both independent of `n` and of the configuration. Hence
> `v(Φ(σ)) = \min_m\big[\tfrac n2 s_m + m^*_m + Σ_im_id_i\big]` whenever the minimum is unique, and the competition is confined to the multi-indices of **minimal content** `s_{\min}`
> with `Σ_im_id_i < n/2 − 8n_1`: a finite tie problem in the depths `d_i` with coefficients that are fixed one-variable polynomials.
The configuration enters only through its depths and through the ties between terms of equal valuation — the "ties" of L11 and the pair sums `v(σ_i − σ_l) = \min(d_i, d_l)` or more
(`δ_i − δ_l`) of Θ10.1 are the second-order data of this expansion. `(Core₂)` at large horizons is the statement that the reduced sum over the minimal-content multi-indices, a fixed
polynomial in `(t, δ)` modulo `ε`, does not vanish at `(ζ_{2n}, ω − 1)`.

**Θ31.2 The diagonal four-hole form** `[P]`. On the diagonal `y_i = y = x + x^{−1}`, `z_i = z = i(x − x^{−1})`, `e_k = \binom{n_1}{k}y^k`, `L_s = (s\sqrt2 − y)^{n_1} = (−1)^{n_1}x^{−n_1}(x − h_s)^{n_1}(x − \bar h_s)^{n_1}`
(`h_s + \bar h_s = s\sqrt2`, the two holes on the `y`-edge `s`), and the certificate is
> **`M_0(x) = Φ(x, …, x) = x^{−2n_1}(x^4 + 1)^{n_1}\,Σ_{h^4 = −1}K_h(x)\Big(\dfrac{x − h}{x + h}\Big)^{n_1}`,**
`K_h(x)` the moment prefactor `W_h` of Θ17 on the diagonal, a polynomial of degree `≤ 4` in `x^{±1}` with coefficients polynomial in `n_1`. Its zeroth layer is `16(n_1^2 − 1)`, of valuation
`≥ 7n` (`8 \mid n_1^2 − 1`), so the diagonal valuation is decided by the first layer `−2n_1Σ_hK_h(t)\,t/(t + h)`, at valuation `≈ 4n_1 + n − 1 + v(Σ_hK_h(t)t/(t+h))`: the value "between `n`
and `4n`" seen by the lanes is the first layer of the diagonal, and the content `s_0` of `M_0` is the number of folds the diagonal itself is structured.

**Θ31.3 The program this sets** `[D]`. (i) `M_0` in closed form for every `n_1` from Θ31.2 (one variable; `K_h` from Θ17 with `p_k = n_1x^k`), its content `s_0` and fine digit `m^*_0`;
(ii) the first-order moments `M_{e_i}(t) = \tfrac1{n_1}·x\,\tfrac{d}{dx}M_0` by symmetry, and the second-order ones from the Hessian of `Φ(t·x)` at `x = 1`, again one-variable; (iii) the tie
rule: which depth patterns `(d_i)` make two minimal-content terms collide, and the carry they produce — this is where collisions `k_i ≡ k_l \pmod{2^r}` (equal depths and equal `δ`'s to
higher order) and the near-certificates live. The five-pair proof is steps (i)–(iii) with the Vandermonde removed first (`𝒮(x,…,x) = (x^4−1)^3(x^8 − 62x^4 + 1)`, content `0`, fine digit `20`,
orders `1`–`3` even, orders `≥ 6` beyond `24`). Done uniformly in `n_1`, this is a proof of `(Core₂)` at every horizon above an explicit bound, with the diagonal as the attractor (Θ27.1)
and the depths as the charges. **The prize is not proved.**

---

## Θ32. The diagonal is deep: closed forms of the diagonal Pell numerators, the shadow set, and why five pairs obey an exact pair-sum law `[P]`/`[D]` (2026-10-04, last; general)

**Θ32.0 Precision on Θ31.1** `[X]`/`[P]`. The expansion is finite only after multiplying `Φ` by the unit monomial `∏_iσ_i^4` (negative exponents give infinite, `2`-adically convergent,
binomial series otherwise); with that, `0 ≤ m_i ≤ 8` and `|m| ≤ 8n_1`. The fine-digit bound `m^*_m ≤ 8n_1` and the valuation formula of Θ31.1 are unchanged.

**Θ32.1 The diagonal Pell numerators** `[P]`. On the diagonal `y_i = w` for all `i`, `(\sqrt2 − w)^{n_1} = b + \sqrt2a` gives `b = −Σ_j\binom{n_1}{2j}2^jw^{n_1−2j}`,
`a = Σ_j\binom{n_1}{2j+1}2^jw^{n_1−2j−1}`, hence
> **`Q_1^{d}(w) = (n_1 + 1)\,Σ_{j≥0}\,2^j\binom{n_1}{2j}\dfrac{n_1 − 2j − 1}{2j+1}\,w^{n_1−2j}`,**  leading term `(n_1^2 − 1)w^{n_1}`,
and `F^{d} = (n_1 − 3)Q_1^{d} + R^{d}` with `R^{d}(w) = Σ_j2^jw^{n_1−2j}\big[\binom{n_1}{2j+1}(\binom{n_1}{3}w^2 + 2n_1) − \binom{n_1}{2j}(\binom{n_1}{2}w^2 + 2)\big]`, whose `j = 0` term is
`\tfrac{n_1(n_1−1)(n_1−3)(n_1+1)}{6}w^{n_1+2} + 2(n_1^2−1)w^{n_1}`. Every coefficient of `Q_1^{d}` has `v_2 ≥ 3` (`n_1 + 1` and `n_1 − 2j − 1` are even, `n_1^2 − 1 ≡ 0 \bmod 8`), and every
coefficient of `F^{d}` has `v_2 ≥ 1`. Therefore the diagonal certificate `M_0 = F^{d}(y)Q_1^{d}(z) + F^{d}(z)Q_1^{d}(y)` (with `y = x + x^{−1}`, `z = i(x − x^{−1})`, `y^2 + z^2 = 4`) has
**content at least `2^4`, i.e. `v(M_0(t)) ≥ 4n`**: the diagonal term of Θ31.1 sits at or above the deepest valuation the lanes ever observed and never decides a relation-free or
shallow configuration. The diagonal is the deepest structured family, as it should be: the total collision.

**Θ32.2 The shadow set** `[P]`. Let `𝔖 := \{m : M_m ≢ 0 \bmod ε\}` (multi-indices of content `0` for `G''`), a finite set depending on `n_1` only, symmetric under `S_{n_1}`, with `0 ∉ 𝔖`
(Θ32.1). For a configuration whose small lattice is trivial the valuation is `< n/2` (Θ26.1(iii)), so it is attained inside `𝔖`:
> **`v(G''(P_k)) = \min_{m ∈ 𝔖}\big[m^*_m + Σ_im_id_i\big]`** whenever this minimum is attained once,
`d_i = 2^{v_2(k_i−1)}` the depths. This is the Lucas digit formula of Θ26.1(iii) rewritten in the depths: the fine digit of a relation-free configuration is a minimum of fixed offsets
`m^*_m ≤ 8n_1` plus depth sums over the shadow set. Ties (two `m ∈ 𝔖` with equal value) are the carries; the first tie rule is that `𝔖` is permutation-symmetric, so two points of equal
depth produce a tie between `m` and its transposition, resolved by the next digit of `M_m + M_{m'}`.

**Θ32.3 Why five pairs obey an exact pair-sum law, and seven do not** `[P]`/`[D]`. `Φ_3 ≡ 0` (Θ27.0(a)), so for `n_1 = 5` every merge divisor is a factor: `G_5 = 2∏_{i<l}(σ_i + σ_l)·𝒮` (main
draft §4). In the diagonal expansion `σ_i + σ_l = t(2 + δ_i + δ_l)`, and the only content-`0` term of `∏_{i<l}(2 + δ_i + δ_l)` is `∏_{i<l}(δ_i + δ_l)`, of order `\binom52 = 10`; so for five
pairs the shadow set is the single orbit of the pair product and the law is `v = Σ_{i<l}v(δ_i + δ_l) + v(𝒮(t)) = Σ_{i<l}2^{v_2(k_i−k_l)} + 20` exactly, with `20 = m^*(𝒮)` the fine digit of
the stripped diagonal. For `n_1 ≥ 7`, `Φ_{n_1−2} ≢ 0`, the merge product no longer divides, `𝔖` contains multi-indices of order `< \binom{n_1}{2}` with smaller depth cost, and the pair-sum
law degrades to an inequality in the direction the Galois lane measured (`v ≤ P − 4` at seven pairs): **the pair-sum law is the `n_1 = 5` shadow set, and the general shadow set is
the object that replaces it.** Since `|m| ≤ 8n_1 < \binom{n_1}{2}` for `n_1 ≥ 17`, the pair product is not even a term of the expansion for large `n_1`.

**Θ32.4 What decides `(Core₂)` in this frame** `[D]`. For a structured configuration (small lattice `Λ ≠ 0`) the content `s_ε(Λ, χ) ≥ 1` and the competition moves to the multi-indices
of content `s_ε`; the shadow set of level `s` is `𝔖_s := \{m : v_ε(M_m) = s\}`, and the valuation is `\tfrac n2s + \min_{𝔖_s}(m^*_m + Σm_id_i)` with the same tie rules. A vanishing
coset is one on which every level ties out to all orders; the property-S lattices of Θ29.2 are those whose depth patterns (`d_i = d_l` for a collision, `d` tied to a hole for a root
relation) force the ties. The uniform statement to prove is therefore: *on every property-S depth pattern some level `s` has a unique minimum over `𝔖_s`* — the diagonal expansion's
form of merge rigidity. **The prize is not proved.**

---

## Θ33. The shadow of the certificate in closed form: `G''` modulo `1 + i` for every `n_1` `[P]` (2026-10-04, last; general, no cases)

**Θ33.1 Theorem** `[P]`. Let `ε = 1 + i`, `y_i = σ_i + σ_i^{−1}`, `e_k = e_k(y)`, and
> `A := e_3e_{n_1−1} + e_2e_{n_1}`,  `Q_T := e_1e_{n_1−1} + e_{n_1}`  (the top blocks of `F` and `Q_1`, Θ27.0(a)).
Then, in `𝔽_2[σ^{±1}] = ℤ[i][σ^{±1}]/(ε)`,
> **`G'' ≡ Σ_{i=1}^{n_1} σ_i\,\dfrac{∂}{∂y_i}\big(A·Q_T\big) \pmod{1 + i}`.**
*Proof.* `z_i = y_i + ε\,v_i` with `v_i = iσ_i − σ_i^{−1} = y_i + iε(σ_i + εσ_i^{−1})` (from `i − 1 = iε`, `−2 = iε^2`). Taylor-expand `Q_1(z) = Q_1(y + εv)` and `F(z)` to second order;
the coefficients are integral because `F, Q_1` have degree `≤ 2` in each `y_i` (`∂_i^2` is even, mixed terms occur twice). With `D = Σv_i∂_i`, `D_2 = \tfrac12Σv_iv_j∂_i∂_j`:
`G = 2FQ_1 + εD(FQ_1) + ε^2(F\,D_2Q_1 + Q_1\,D_2F) + O(ε^3)`, and `G'' = G/2 = iG/ε^2 = FQ_1 + iD(FQ_1)/ε − Σσ_i∂_i(FQ_1) + i(FD_2Q_1 + Q_1D_2F) + O(ε)`.
Now `F ≡ A \bmod 2` and `Q_1 ≡ Q_T \bmod 2` (every lower block carries a power of `2`, Θ27.0(a)), `A` is homogeneous of `y`-degree `n_1 + 2` and `Q_T` of degree `n_1`; `D ≡ E := Σy_i∂_i`
and `D_2 ≡ E_2 := \tfrac12(E^2 − E)` modulo `ε`; `E(FQ_1) ≡ (2n_1+2)AQ_T + (n_1−1)2n_1Q_T^2 ≡ 0 \bmod 2`, so `iE(FQ_1)/ε ≡ 0 \bmod ε`; and
`F E_2Q_1 + Q_1E_2F ≡ \big[\tbinom{n_1}{2} + \tbinom{n_1+2}{2}\big]AQ_T = (n_1^2 + n_1 + 1)AQ_T ≡ AQ_T`. Collecting modulo `ε` (where `i ≡ 1`): `G'' ≡ AQ_T + Σσ_i∂_i(AQ_T) + AQ_T ≡ Σσ_i∂_i(AQ_T)`. ∎
*Checks.* Inversion: `G''(σ^{−1}) = −G''(σ)` requires `Σ(σ_i − σ_i^{−1})∂_i(AQ_T) ≡ Σy_i∂_i(AQ_T) = (2n_1+2)AQ_T ≡ 0` ✓. The receded vertex `σ_1^4σ_2^3σ_3^2⋯σ_{n_1−2}^2σ_{n_1−1}σ_{n_1}^0`
(unit coefficient, Θ24.1) can only come from the `y`-monomial `y_1^4y_2^3y_3^2⋯y_{n_1−2}^2y_{n_1−1}^3` of `AQ_T` (degree `2n_1 + 2` ✓) under `σ_2∂_2`, consistent with degrees.
`n_1 = 1, 3`: `A = Q_T = 0` identically? no — for `n_1 = 3`, `A = e_3e_2 + e_2e_3 = 0` ✓ (`G_3 ≡ 0`).

**Θ33.2 The deep-hole content splits off** `[P]`. With `e_{n_1−1} = e_{n_1}p`, `p := Σ_i y_i^{−1}`: `AQ_T = e_{n_1}^2(e_3p + e_2)(e_1p + 1)`, `∂_i(e_{n_1}^2) ≡ 0`, hence
> **`G'' ≡ e_{n_1}^2·T`,  `T := Σ_iσ_i\,∂_i\big[(e_3p + e_2)(e_1p + 1)\big]`,**  and, with `P_m := Σ_iσ_i^m` and `σy = σ^2 + 1`, `σy^2 = σ^3 + σ^{−1}`, `σy^{−2} = σ^3/(σ^4 + 1)` over `𝔽_2`,
> `T = (e_3 + e_1e_2)\,p^2P_1 + e_1^2p^2(P_1^2 + 1) + (e_1p^2 + p)(P_3 + P_{−1}) + e_1^2pP_1 + (e_3 + e_1e_2)Σ_i\dfrac{σ_i^3}{σ_i^4 + 1} + e_1P_1 + P_1^2 + 1`.
Over `𝔽_2[t]/(t^n+1)` at an admissible point, `\operatorname{ord}_{t=1}y_i = 2` (`t^k + 1 = (t+1)(1 + ⋯ + t^{k−1})`, `k` odd), so `\operatorname{ord}(e_{n_1}^2) = 4n_1`: **the deep-hole
content `v(∏c_i) = 4n_1` of the four-hole law is the Frobenius square `e_{n_1}^2 = e_{n_1}(σ^2)` in the shadow.** The initial form `e_1e_2 − e_3` of the collision (Θ27.0(b)) reappears as
the coefficient of the hole term `Σσ_i^3/(σ_i^4+1)`.

**Θ33.3 Consequences** `[P]`. (i) For every configuration with trivial small lattice,
> **`v\big(G''(P_k)\big) = 4n_1 + \operatorname{ord}_{t=1}T(t^{k_1}, …, t^{k_{n_1}})`,**
the exact valuation as the `(t+1)`-adic order of one explicit `𝔽_2`-rational function (Θ26.1(iii) in closed form; the shadow set `𝔖` of Θ32.2 is the support of `T` in the diagonal
expansion). (ii) The shadow law of Θ26.1(v) reads: `s_ε(k) ≥ 1 ⟺ T(t^{k}) ≡ 0` in `𝔽_2[t]/(t^n + 1)` — one polynomial identity over `𝔽_2` per configuration, with no `2`-power
content left in it. (iii) On a torsion coset `(Λ, χ)`, the first condition for a vanishing datum is `T ≡ 0 \bmod ε` on the coset: `T` is the `ε`-reduction of the fold, so the Hodge bound
Θ26.3 and the chamber lemma Θ28.1 apply to `T` with the faces of `𝒩(T) ⊂ 𝒩(G'')`. The content-one shadow (the next digit) is obtained by carrying the same expansion to `O(ε^4)`.
**The prize is not proved.**

---

## Θ34. The shadow does not vanish on any two-point coset: rank-one lattices are shallow for every `n_1` `[P]` (2026-10-04, last; general, no cases)

**Θ34.1 Theorem** `[P]`. Let `Λ = ℤγ` with `γ = qe_{c'} − pe_c` a two-point relation whose coset does not force `y_{c'} = y_c` (i.e. `(p, q) ≠ ±(1, ±1)`: every root relation, every couple,
every deeper collision), with any character `χ`. Then the shadow `T` of Θ33.2 (equivalently `G'' \bmod ε`) is **not identically zero on the coset**, for every odd `n_1 ≥ 5`. Consequently every
configuration whose small `4`-torsion lattice is `ℤγ` has content `s_ε = 0` and `v(G''(P_k)) = 4n_1 + \operatorname{ord}_{t=1}T(t^{k}) < n/2`; in particular `(ℤγ, χ)` is not a vanishing datum.
This is Θ5.3 and Θ28.2 made unconditional and uniform in `n_1`, with the valuation attached.

*Proof.* Modulo `ε` the character is invisible (`μ_4 ↦ 1`) and the antipode is the identity, so the fold of `G''` along `(ℤγ, χ)` reduces to `S := e_{n_1}^2T` on the `𝔽_2`-coset
`σ_{c'}^{q} = σ_c^{p}`, with the other `n_1 − 2` points free. *Merge descent:* by the merge rule reduced modulo `ε`, `S_{n_1}(…, σ_a, σ_a, …) = c_a^2\,S_{n_1−2}` as polynomials over `𝔽_2`, and
`c_a^2 ≠ 0` in the (integral) coordinate ring of the coset, so `S_{n_1} ≡ 0` on the coset forces `S_{n_1−2} ≡ 0` on the coset with two fewer free points; descend to five points: `c, c'` and
three free points `3, 4, 5`. *Toric limits:* for five points `A = e_3e_4 + e_2e_5`, `Q_T = e_1e_4 + e_5`. In `y_3` both have degree two with top coefficients `e_2'e_3' + e_1'e_4'` and `e_3'`
(primes: symmetric functions of the other four), and `σ_3∂_3` lowers the degree, so the coefficient of `σ_3^4` in `S_5` is `L := Σ_{i≠3}σ_i∂_i\big[(e_2'e_3' + e_1'e_4')e_3'\big]`. Writing
`e_3' = e_4'p'`, `p' = Σ'1/y_i`, and using `∂_i(e_4'^2) ≡ 0`, `∂_ip' ≡ y_i^{−2}`, `e_k^{(i)} = e_k' − y_ie_{k−1}^{(i)}`, `σy = σ^2 + 1`, `Σσ_iy_i ≡ P_1'^2`:
> `L = e_4'^2\big[e_1'p'^2P_1' + p'^2P_1'^2 + p'P_1' + e_1'H'\big]`,  `H' := Σ'σ_i^3/(σ_i^4 + 1) = Σ'σ_i/y_i^2`.
Letting `σ_4 → ∞`: the `σ_4^2` terms of the bracket cancel (characteristic two), and the coefficient of `σ_4` is `C_1 := p''^2P_{−1}'' + p'' + H''` over the three points `c, c', 5`
(using `e_1'' + P_1'' = P_{−1}''`). Letting `σ_5 → ∞`: `C_1 = \big[p_2^2P_{−1,2} + p_2 + H_2\big] + σ_5^{−1}p_2^2 + O(σ_5^{−2})`, where the subscript `2` means the bound pair `\{c, c'\}`.
So `S_5 ≡ 0` on the coset would force `p_2^2 = (1/y_c + 1/y_{c'})^2 ≡ 0`, i.e. `y_c = y_{c'}` on the coset, which the relation excludes (for the root relation `σ_{c'} = σ_c^{−3}`,
`y_{c'} = y_c^3 + y_c` over `𝔽_2`). ∎

**Θ34.2 The principle, and the general necessary condition** `[P]`/`[D]`. The proof is a template: *a vanishing datum with bound set `B` (the support of `Λ`) and free points must kill
the shadow after the free points are merged in pairs and the remaining ones are sent to the toric boundary one at a time*; each limit replaces `T` on `m + 1` points by an explicit
`𝔽_2`-function on `m` points, and the chain obtained here is
> `m = 4`: `e_1p^2P_1 + p^2P_1^2 + pP_1 + e_1H`;  `m = 3`: `p^2P_{−1} + p + H`;  `m = 2`: `p^2`  (each up to the unit `e_m^2`),
with `p = Σ1/y_i`, `H = Σσ_i/y_i^2`, `P_{±1} = Σσ_i^{±1}` over the bound points. Hence a datum whose lattice has support `B` is a vanishing datum only if the corresponding
functional of the bound points vanishes identically on the coset over `𝔽_2` — the shadow's form of the chamber lemma, with the boundary of the Newton polytope replaced by the toric
boundary of the free coordinates. For `|B| = 2` the functional is `(1/y_c + 1/y_{c'})^2`, which is the content of Θ34.1; for `|B| = 3, 4` the functionals above are the next objects, and
the property-S lattices of Θ29.2 (every pair a collision, a root relation or linked) are exactly those where every one of these functionals must vanish simultaneously. The `𝔽_2`
identities are far smaller than the `ℤ[i]` ones, and `H = Σσ_i/y_i^2` is the only place the deep holes enter. **The prize is not proved.**

---

## Θ35. The poles of the shadow are at odd-order roots of unity: the curve branch over `𝔽_2` `[P]`/`[D]` (2026-10-04, last; general)

**Θ35.1 Where the shadow has poles** `[P]`. In `T` (Θ33.2) the only denominators are `y_i` (through `p = Σ1/y_i`) and `y_i^2` (through `H = Σσ_i/y_i^2`); over `𝔽_2`, `1/y_i = σ_i/(σ_i + 1)^2`
and `σ_i/y_i^2 = σ_i^3/(σ_i + 1)^4`. On a coset whose free part is a monomial curve `σ_i = t^{a_i}` (the torsion part is invisible modulo `ε`), `T(t^{a})` is a rational function of `t`
over `𝔽_2` whose poles lie at the roots of `t^{a_i} + 1`, i.e. **at roots of unity of odd order** `d \mid a_i` (the `2`-power part of every exponent is invisible in characteristic two):
order `≤ 2` from `p`, order `≤ 4` from `p^2` and `H`. At a primitive `d`-th root `ζ`, with `I_ζ := \{i : d \mid a_i\}` and `N_ζ := |I_ζ|`, every `1/y_i^2` and every `σ_i/y_i^2` with `i ∈ I_ζ` has
leading part `ζ^4/(t − ζ)^4` (as `a_i` is odd and `ζ^{a_i} = 1`), so the `(t − ζ)^{−4}` coefficient of `T` is
> **`N_ζ\,ζ^4\,Ψ(ζ)`,  `Ψ := (e_3 + e_1e_2)(P_1 + 1) + e_1^2(P_1^2 + 1) + e_1(P_3 + P_{−1})`,**
the symmetric functions evaluated at `t = ζ` (`y_i(ζ) = ζ^{a_i} + ζ^{−a_i}`, finite). Hence `T ≡ 0` on the curve requires `Ψ(ζ) = 0` at every odd-order root of unity `ζ` whose index
`N_ζ` is odd, besides the lower-order pole conditions and the vanishing of the polynomial part. This is the coverage law of Θ22 in its natural form: a Frobenius-dual, odd-cyclotomic
condition on the exponent vector, with `Ψ` a fixed cubic expression in the first three moments at `ζ` — Lemma E transplanted from `μ_{16}` to the odd roots of unity of `\bar𝔽_2`.

**Θ35.2 The three-point functional in closed form** `[P]`. With `f_a := 1/y_a = x^a/(x^a+1)^2` and `f_a^2y_a = f_a`, the functional of Θ34.2 for three bound points simplifies:
> **`Θ_3 = p^2P_{−1} + p + H = Σ_{a ≠ b} f_a^2\,x^{−b}`,**
and its `(x − ζ)^{−4}` coefficient at a primitive `d`-th root `ζ` (`d` odd, `d \mid` some exponent) is `ζ^4N_d\big(P_{−1}(ζ) + 1\big)`. So three bound points with exponents `(a, b, c)` can
kill `Θ_3` only if for every odd `d` dividing one of them either an even number of the exponents is divisible by `d` or `ζ_d^{−a} + ζ_d^{−b} + ζ_d^{−c} = 1`. Example: the root chain
`(1, −3, 5)` fails at `d = 3` (`ω^2 + 1 + ω = 0 ≠ 1`), so `Θ_3 ≠ 0` there.

**Θ35.3 Status** `[D]`. Two kinds of structured families are now separated by the shadow. *Root-type* lattices (two-point relations with distinct `y`'s) have content zero in rank one
(Θ34) and are governed on curves by the odd-cyclotomic pole conditions of Θ35.1. *Collision-type* lattices (couples and deeper collisions, `y_l ≡ y_i` modulo `ε`) are the ones on which
the shadow can vanish identically — there the merge rule modulo `ε` turns the coset into a coincident configuration and the content climbs; these are the block-balanced lattices of
Θ14, where `(MR)` is proved by block faces for partitions with a pair or two singletons, and where the next `ε`-digit of the fold is the object. The near-certificate families are of the
second kind. A final proof in this frame has two legs: the odd-cyclotomic pole conditions for root-type curves (one identity per odd divisor), and the digit ladder of the fold on
collision-type block lattices, both uniform in `n_1`. **The prize is not proved.**

---

## Θ36. The second digit is the first: `G'' ≡ i·S \pmod 2`, so the content is never one `[P]` (2026-10-04, last; general, no cases)

**Θ36.1 Theorem** `[P]`. With `S := Σ_iσ_i∂_{y_i}(A·Q_T)` the shadow of Θ33.1 (an integer Laurent polynomial),
> **`G'' ≡ i·S \pmod{2ℤ[i][σ^{±1}]}`,**  equivalently `−iG''` has coefficients in `ℤ + 2ℤ[i]` and its reduction modulo `2` is the shadow.
*Proof.* Continue the expansion of Θ33.1 one order further, modulo `ε^2 = 2i`, i.e. modulo `2`. With `v_i = y_i + iεσ_i + iε^2σ_i^{−1}` exactly, `D_k := Σ_{|a|=k}∏_i(v_i^{a_i}/a_i!)∂_i^{a_i}`
(integral, as `F, Q_1` have degree `≤ 2` in each `y_i`), and `E_k := D_k|_{v=y}` acting on homogeneous degree `d` by `\binom dk`:
`G'' = FQ_1 + iD_1(FQ_1)/ε + i(FD_2Q_1 + Q_1D_2F) + iε(FD_3Q_1 + Q_1D_3F) + O(ε^2)`. Now (i) `FQ_1 ≡ AQ_T`; (ii) `iD_1(FQ_1)/ε = εX − Σσ_i∂_i(FQ_1) − εΣσ_i^{−1}∂_i(FQ_1)` with
`E(FQ_1) = 2X`, `X = Σ_d\tfrac d2(FQ_1)_d`, and `X ≡ 0 \bmod 2` because `AQ_T` has degree `2n_1 + 2 ≡ 0 \pmod 4` and all other parts of `FQ_1` are even; (iii) `D_2 = E_2 + iεE_2' + O(ε^2)`
with `E_2' := Σ_{i,j}σ_iy_j∂_i∂_j`, and `E_2'P = (d−1)Σσ_i∂_iP` on degree `d`, so `AE_2'Q_T + Q_TE_2'A ≡ (n_1−1)(…) + (n_1+1)(…) ≡ 0`; `FE_2Q_1 + Q_1E_2F ≡ (n_1^2+n_1+1)AQ_T ≡ AQ_T`, and
`i·AQ_T ≡ (1 + ε)AQ_T`; (iv) `iε(FE_3Q_1 + Q_1E_3F) ≡ ε[\binom{n_1}{3} + \binom{n_1+2}{3}]AQ_T ≡ εAQ_T` (the bracket is `≡ n_1^2 ≡ 1`). Summing modulo `2`:
`G'' ≡ AQ_T + Σσ_i∂_i(AQ_T) + εΣσ_i^{−1}∂_i(AQ_T) + AQ_T + εAQ_T + εAQ_T ≡ Σ_i(σ_i + εσ_i^{−1})∂_i(AQ_T)`. Finally `Σ(σ_i + σ_i^{−1})∂_i(AQ_T) = E(AQ_T) = (2n_1+2)AQ_T ≡ 0 \bmod 2`,
so `Σσ_i^{−1}∂_i(AQ_T) ≡ S` and `G'' ≡ (1 + ε)S = iS \pmod 2`. ∎  (Checks: inversion `G''(σ^{−1}) = −G''(σ)` and the quarter turn `G''(iσ) = −G''(σ)` both reduce to `E(AQ_T) ≡ 0`; the
receded vertex `i^{n_1}` and its root-edge partner `−i^{n_1}` are `i` times integers, as required.)

**Θ36.2 Consequences** `[P]`. (i) **The `ε`-content of the fold is never `1`:** for every configuration, `s_ε(k) ∈ \{0\} ∪ \{2, 3, …\}`; equivalently, in the content law Θ26.1,
either `v(G''(P_k)) < n/2` (the shadow decides, Θ33.3) or `v(G''(P_k)) ≥ n` (one full fold). This is why the lanes see structured valuations starting at `n`, and it is the digit form of
the tie-free formula `v = ns + ω` of L11: the first fold is all or nothing. (ii) The first two `ε`-digits of the fold of `G''` along any `(Λ, χ)` are both the fold of the shadow `S`
(the second multiplied by the unit `i`), so everything proved for the shadow — Θ34 (two-point cosets), Θ35 (odd-cyclotomic poles on curves) — holds verbatim for `G'' \bmod 2`.
(iii) A vanishing datum needs `S ≡ 0` on its coset; on such a coset the next object is `(G'' − iS)/2 \bmod 2`, the third digit, obtained from the same expansion carried to `O(ε^4)`.

**Θ36.3 Reading** `[D]`. The natural object is `−iG''`, whose first two digits are integers: the certificate is, modulo `2`, the unit `i` times an integer polynomial. The
collision-type lattices of Θ35.3 are those on which the shadow folds to zero, and there the content jumps straight to two; the near-certificates (`v > 3n`) sit at content six or more.
**The prize is not proved.**

---

## Θ37. The third digit: `−iG'' ≡ S + 2R \pmod{2ε}` with `R` explicit `[P]` (2026-10-05; general, no cases)

**Θ37.0 Signed blocks.** Keep the integer signs now: `A := e_3e_{n_1−1} − e_2e_{n_1}`, `Q_T := e_1e_{n_1−1} − e_{n_1}` (top blocks), `A' := e_3e_{n_1−3} − e_2e_{n_1−2}`, `Q' := e_1e_{n_1−3} − e_{n_1−2}`
(second blocks), so that `F ≡ A + (n_1−1)Q_T + 2A'` and `Q_1 ≡ Q_T + 2Q' \pmod 4` (Θ27.0(a)); `S := Σ_iσ_i∂_{y_i}(AQ_T) ∈ ℤ[σ^{±1}]` the integer shadow; `D_σ := Σ_iσ_i∂_{y_i}`.

**Θ37.1 Theorem** `[P]`. Modulo `2ε = ε^3`,
> **`−i\,G'' ≡ S + 2R`,  `R := (1 + D_σ)(AQ' + A'Q_T) + W_2 + W_3 + [n_1 ≡ 3 \ (4)]\,Q_T^2 \pmod 2`,**
> `W_2 := A·\tfrac{D_σ^2}{2}Q_T + Q_T·\tfrac{D_σ^2}{2}A`,  `W_3 := [n_1 ≡ 1\ (4)]\,Q_T·D_σA + [n_1 ≡ 3\ (4)]\,A·D_σQ_T`.
*Proof.* The expansion of Θ36.1 to `O(ε^3)`, with `v_i = y_i + iεσ_i + iε^2σ_i^{−1}` exact and `D_k = E_k + iεE_k' + ε^2E_k'' + …`. Integer polynomials are reduced modulo `4`
(`(ε^3) ∩ ℤ = 4ℤ`), and in `ℤ[i]/ε^3`: `2 ≡ ε^2`, `−1 ≡ 1 + ε^2`, `i ≡ 1 + ε + ε^2`. Term by term: `FQ_1 ≡ AQ_T + (n_1−1)Q_T^2 + 2(AQ' + A'Q_T)`;
`iD_1(FQ_1)/ε ≡ −S − 2D_σ(AQ' + A'Q_T) − εS''` (`εX ≡ 0` as in Θ36, `S'' ≡ S \bmod 2`); `i(FD_2Q_1 + Q_1D_2F) ≡ i\,c_1AQ_T + ε^2W_2` with `c_1 = n_1^2 + n_1 + 1 \bmod 4`, the
`E_2'`-term and the `Σσ_i^{−1}y_j∂_i∂_j`-term being even (coefficients `n_1 ∓ 1`) and `E_2'' = iΣσ_i^{−1}y_j∂_i∂_j − D_σ^2/2`; `iε(FD_3Q_1 + Q_1D_3F) ≡ (ε^2 − ε)AQ_T + ε^2W_3`, from
`E_3 = \binom d3` and `E_3' = \binom{d−1}{2}D_σ` (the derivative of `D_3` in `v_j` is `D_2∂_j`), the parities of `\binom{n_1∓1}{2}` giving the two cases of `W_3`; `iε^2(FD_4Q_1 + Q_1D_4F) ≡ ε^2[n_1 ≡ 3]AQ_T`
(`\binom{n_1}{4} + \binom{n_1+2}{4} ≡ \binom{n_1}{2}`). The `AQ_T`-coefficient `1 + ic_1 + ε^2 − ε + ε^2[n_1≡3]` is `≡ 0 \bmod ε^3` in both residue classes of `n_1 \bmod 4`; `−S − εS'' ≡ (ε − 1)S = iS`;
and `(n_1−1)Q_T^2 ≡ ε^2[n_1 ≡ 3]Q_T^2`. Hence `G'' ≡ iS + ε^2R`, and `−iε^2 = 2`. ∎

**Θ37.2 Consequences** `[P]`. (i) The first three `ε`-digits of `−iG''` are `(S, 0, R)` modulo the carries of `S`: on a coset where the integer shadow folds to `2C` (content `≥ 2`),
the content is `≥ 3` iff **`C + \text{fold}(R) ≡ 0 \pmod ε`**, with `C` the vector of half coset sums of `S`. (ii) `R` is built from the same two blocks as `S` plus the second blocks
`A', Q'` (the next `2`-adic layer of the Pell ladder, Θ27.0(a)), and from the second-order operator `D_σ^2/2 = Σ_{i<j}σ_iσ_j∂_i∂_j + Σ_iσ_i^2\tfrac{∂_i^2}{2}` — the collision term
`Σ_{i<j}σ_iσ_j∂_i∂_j` is the first place in the digit expansion where two points interact beyond the symmetric functions. (iii) The dependence on `n_1 \bmod 4` enters only through
`W_3` and the `Q_T^2` term, i.e. through the quarter turn of the hole square (`i^{n_1}`): the two residue classes are the two chiralities of Θ27.1.

**Θ37.3 Where this leaves the collision-type leg** `[D]`. On a collision-type coset (Θ35.3) the shadow folds to zero and `S = 2C` with `C` the carry; the next condition for a vanishing
datum is `C + \text{fold}(R) ≡ 0`, one more identity over `𝔽_2`, with `R` explicit above. The same expansion gives every further digit (`O(ε^{k})` for the `k`-th), each a fixed
`𝔽_2`-polynomial in the blocks `A, Q_T, A', Q', …` and the operators `D_σ^k/k!`; the ladder is therefore a *finite recursion with explicit rungs*, uniform in `n_1`, and the horizon enters
only through how many rungs the content can climb (`≤ 2\log_2\|Φ\|_∞`, Θ6.1). **The prize is not proved.**

---

## Θ38. The pattern: the quarter turn minus one is the uniformiser, and the digits are rotation derivatives of the Pell blocks `[P]`/`[D]` (2026-10-05; general)

**Θ38.1 The certificate is the `τ`-commutator of the Padé pair** `[P]`. With `τ` the quarter turn and `F, Q_1` odd under `τ^2`,
> **`Φ = (1 + τ)(FQ_1) − (τ − 1)F·(τ − 1)Q_1`,**
since `F(z)Q_1(y) + F(y)Q_1(z) = FQ_1(y) + FQ_1(z) − (F(z) − F(y))(Q_1(z) − Q_1(y))`. In `τ`-weights (`F = F_1 + F_3`, `Q_1 = Q_{1,1} + Q_{1,3}`): `(1+τ)(FQ_1) = 2[FQ_1]_0`,
`(τ − 1)F = ε(iF_1 − F_3)`, and the product term is `−Φ + 2[FQ_1]_0` with `Φ = 2i(F_1Q_{1,1} − F_3Q_{1,3})` (Θ25.1).

**Θ38.2 `τ − 1` is `ε`** `[P]`. On a `τ`-weight-`w` component, `τ − 1` acts by `i^w − 1`: `iε` on weight `1`, `−ε` on weight `3`, `iε^2 = −2` on weight `2`, `0` on weight `0`. So the
`ε`-adic expansion of Θ33–Θ37 **is the `(τ − 1)`-adic expansion**: the digits of the certificate are its successive derivatives in the Galois direction `g_{1+n/2} = τ` (Θ26.2), the way the
variable `T = γ − 1` of an Iwasawa algebra records derivatives along the tower. The fold `σ ↦ σ^2` (norm, Θ30), the quarter turn (deck group of `z ↦ z^4`), and the uniformiser
`ε = 1 + i = (τ − 1)|_{\text{weight }1}/i` are one operator seen at three depths; the toric boundary (faces), the hole square (poles) and the `2`-adic digits are its three readings.

**Θ38.3 The digits are rotation derivatives** `[P]`. `D_σ = Σ_iσ_i∂_{y_i}` is the holomorphic half of the rotation generator: `Σ_iz_i∂_{y_i} = i(D_σ − D_{σ^{−1}})` (as `z_i = i(σ_i − σ_i^{−1})`),
and modulo `ε` the two halves agree on the top product (Θ36: `D_σ(AQ_T) ≡ D_{σ^{−1}}(AQ_T)`). The digits found so far:
> digit `0`: `S = D_σ(A·Q_T)`;  digit `1`: `0`;  digit `2`: `R = (1 + D_σ)(AQ' + A'Q_T) + \big[A\tfrac{D_σ^2}{2}Q_T + Q_T\tfrac{D_σ^2}{2}A\big] + W_3 + [n_1 ≡ 3]Q_T^2`,
with `A, Q_T` the top Pell blocks and `A', Q'` the second (weight `2` in the ladder of Θ27.0(a)). Reading: *the `k`-th digit is an `𝔽_2`-polynomial in the rotation derivatives
`D_σ^m/m!` of the products of Pell blocks, the ladder weight of the blocks plus the order of the derivative accounting for the digit* — the Pell ladder supplies the `2`-adic weight and
the rotation supplies the `ε`-adic one. The chirality `n_1 \bmod 4` enters through `i^{n_1}`, the quarter turn of the hole square.

**Θ38.4 The pattern for the proof** `[D]`. Three facts organise everything proved in Θ26–Θ37. *(i) Leibniz over blocks:* on a block-balanced coset the Cayley cocycle factorises over
blocks and the rotation derivative obeys `D_σ(∏_BP_B) = Σ_B(D_σP_B)∏_{B'≠B}P_{B'}`, so the digits on a collision-type coset are sums over blocks of block digits times the other
blocks' values; with merge invisibility (Θ30.1(iii)) this is the inductive mechanism in `n_1`. *(ii) Additivity of the deep-hole content:* every block contributes the valuation of its
chord product (merges `8`, couples `4`, Θ26.4–26.5), which is the pair sum `Σ_{i<l}2^{v_2(k_i−k_l)}` of Θ10.1 block by block. *(iii) The core is shallow:* on the merge-free, collision-free
part the shadow decides, with the two-point obstruction `(1/y_c + 1/y_{c'})^2` (Θ34) and the odd-cyclotomic pole conditions on curves (Θ35). Put together they say that the
valuation is **the sum over collision blocks of their chord valuations plus a bounded remainder from the shadow of the core**, i.e. exactly the Łojasiewicz inequality `(Ł)` of Θ10 —
`v(G''(P_k)) ≤ v(∏_{i<l}(σ_i + σ_l)) + B(n_1)` — with the ties of Θ32 as its equality cases. The elegant statement is therefore: *the certificate's distance from zero is the
configuration's distance from the merge locus, up to a constant depending only on `n_1`*; and the proof pattern is to run the digit ladder of Θ37 block by block, each rung a
rotation derivative, until the first block whose rotation derivative does not fold to zero, which exists because the core's shadow does not vanish. What is not yet done is the
bookkeeping that the block contributions never interfere (the carries between blocks), the content of Θ32.4. **The prize is not proved.**

---

## Θ39. The collapse law: a configuration is deep only if at most three points survive the collapse of its collision blocks `[P]` (2026-10-05; general, no cases)

**Θ39.1 Setting** `[P]`. Let `Λ = Λ^{(4),sm}_k` and write its collision part as blocks `B` (classes of the relations `m(e_l − e_i) ∈ Λ`, `m` a power of two, any depths and characters) and
its remaining generators as root-type relations among block representatives. Modulo `ε` the character and the depth are invisible: the `𝔽_2`-ideal of the coset is
`I_Λ = (σ^γ − 1)_{γ∈Λ} ∋ (σ_l − σ_i)^{m}` for every collision pair, so `I_Λ` is contained in the ideal of the **collapsed locus** where every block is coincident. The fold of `G''` along
`(Λ, χ)` is `≡ 0 \bmod ε` (content `≥ 2`, Θ36.2) iff `S ∈ I_Λ`; by the merge rule reduced modulo `ε`, `S_{n_1}(…, σ, σ, …) = c_σ^2S_{n_1−2}`, so on the collapsed locus
> `S = ∏_B c_{σ_B}^{2⌊|B|/2⌋}·S_{n'}(\text{one representative per odd block, the free points})`,  `n' := \#\{\text{free points}\} + \#\{\text{odd blocks}\}` (odd).

**Θ39.2 Theorem** `[P]`. `S_{n'} ≡ 0` for `n' ∈ \{1, 3\}` (`A_1 = A_3 = 0`) and `S_{n'} ≠ 0` for every odd `n' ≥ 5` (the receded vertex has a unit coefficient, Θ24.1). Hence:
> **If the collapse leaves `n' ≥ 5` representatives and they satisfy no root relation on which `S_{n'}` vanishes, the content is `0` and `v(G''(P_k)) < n/2`. A configuration with
> `v(G''(P_k)) ≥ n` (content `≥ 2`) therefore has `n' ≤ 3` — all but at most three of its points lie in even collision blocks — or its `n' ≥ 5` representatives form a root-blocked
> configuration in the sense of Θ34–Θ35 (at least two root relations, or a curve satisfying the odd-cyclotomic pole conditions).**
In particular a single couple, a single deeper collision, two couples with five free points, or any collision pattern covering at most `n_1 − 5` points, is shallow for every `n_1`.
The near-certificate families (two blocks, `n' = 1`) and the pure-couple families with one free point (`n' = 1`) are exactly the deep ones the lanes see. This is the structural half
of the pair-sum law: depth needs collisions that cover the configuration.

**Θ39.3 What the carries must do** `[D]`. On a deep coset (`n' ≤ 3`) the first two digits of `−iG''` vanish on the coset and the third is `C + \text{fold}(R)` (Θ37.2), where `C` is the
carry of the integer shadow and `R` the explicit second-rung polynomial. For couples the coset is not the merge locus, so the reduction of `R` to the coset goes through the couple
chord law (Θ26.5, the factor `c_a` and the deformed bilinear form `B`), not the merge rule. The bookkeeping between blocks that Θ38.4 asked for is therefore confined to configurations
with `n' ≤ 3`: the carries of at most three free representatives against the chord contents of the blocks. For `n' ≤ 3` the free representatives cannot by themselves make `S_{n'}`
nonzero, so the content is decided by the block structure alone — the regime of Θ14 (block faces as products, Lemma E), now with the digit ladder of Θ37 as the tool for the
partitions Θ14.7 left open. **The prize is not proved.**

---

## Θ40. Deep families in closed form: the certificate on a pure-couple family is the couples' chord content times a bounded-degree polynomial in the free point `[P]` (2026-10-05)

**Θ40.1** `[P]`. Let the configuration consist of `m = (n_1 − 1)/2` couples `(σ_a, iσ_a)` and one free point `σ_0` (the smallest deep family, `n' = 1`). Iterating the couple chord law
Θ26.5 over the couples, every Pell product reduces to the free point's single chords:
> `L_sL̃_{s'} = \Big(∏_ac_a\Big)\Big(∏_a f_a^{(s,s')}\Big)(s\sqrt2 − y_0)(s'\sqrt2 − z_0)`,  `f_a^{(s,s)} = −(s\sqrt2 − z_a)^2`, `f_a^{(s,−s)} = (s\sqrt2 − y_a)^2`,
so with the Pell form `Φ = Σ_{ss'}D_{ss'}L_sL̃_{s'}`, `D_{ss'} = \tfrac18[(sα + \sqrt2β)(\sqrt2 + s'ẽ_1) + (s'α̃ + \sqrt2β̃)(\sqrt2 + sê_1)]`:
> **`Φ\big|_{\text{pure couples}} = \Big(∏_{a}c_a\Big)·𝒬(y_0, z_0)`,  `𝒬 := Σ_{s,s'}D_{ss'}\Big(∏_af_a^{(s,s')}\Big)(s\sqrt2 − y_0)(s'\sqrt2 − z_0)`,**
a polynomial of degree at most four in `(y_0, z_0)` (the moments `α, β` are cubic and quadratic in `y_0`) with coefficients polynomial in the couples' coordinates `(y_a, z_a)` and in
`n_1`, restricted to the circle `y_0^2 + z_0^2 = 4`. Hence `v(Φ) = 4m + v(𝒬(σ_0))`: **the depth of a pure-couple configuration lives entirely in `𝒬`**, a trigonometric polynomial of
degree `≤ 4` in the free angle whose coefficients are functions of the couples. `(MR)` on this family (Θ14.7) is the statement `𝒬 ≢ 0`; the content law applied to `𝒬` at the free point
`σ_0 = t^{k_0}` is a one-variable problem for each fixed set of couples, and the couples enter through finitely many symmetric functions of the `(y_a, z_a)`.

**Θ40.2** `[D]`. The same iteration on any family with `n' ≤ 3` leaves a polynomial in the `n'` free representatives of degree `≤ 4 + 2(n'−1)`-ish with coefficients in the blocks; so
every deep family (Θ39) is *explicitly* the product of its blocks' chord contents and a bounded-degree polynomial in at most three free points — the finite object whose nonvanishing
is the deep half of `(Core₂)`, and whose valuation is the bounded remainder `B(n_1)` of the Łojasiewicz form Θ38.4. **The prize is not proved.**

---

## Θ41. Deep families are displaced merges: the certificate of a collision family as the merge value plus a displacement series `[P]`/`[D]` (2026-10-05; general)

**Θ41.1 Every collision is a merge displaced by its chord** `[P]`. Write a collision pair as `σ_l = −σ_i(1 + η_{il})`. Then `η_{il} = −(σ_i + σ_l)/σ_i` and `v(η_{il}) = v(σ_i + σ_l) = 2^{v_2(k_i − k_l)}`,
the pair's term in the pair sum of Θ10.1: a couple (`σ_l = iσ_i`) is the merge displaced by `η = −ε`, `v = n/2`; a `ζ_8`-collision by `η = −(1 + ζ_8)`, `v = n/4`; a generic admissible pair by a
displacement of valuation `4`. The merge locus is the `η = 0` locus, and `(Ł)` reads: *the valuation of the certificate is at most the sum of the valuations of the displacements, plus a
constant.* The couples' first moments are displacement-divisible: `y_a + z_a = ε(σ_a − iσ_a^{−1})`, `z_a − y_a = −iε(σ_a + iσ_a^{−1})`: a couple is invisible to the odd moments modulo `ε`, which
is why the shadow of a couple family is the shadow of its collapse (Θ39.1).

**Θ41.2 The pure-couple certificate as a twisted one-point hole sum** `[P]`. For a couple, `(h − iσ)/(h + iσ) = 1/ρ_σ(ih) = ρ_σ(−ih)`, so with `R_B := ∏_{a}ρ_{σ_a}` the cocycle of the
couples' base points (Θ30.1),
> **`Φ\big|_{\text{pure couples}} = −\dfrac{i^{n_1}}{8}\Big(∏_ic_i\Big)\,Σ_{h^4=−1}W_h\,ρ_{σ_0}(h)\,\dfrac{R_B(h)}{R_B(ih)}`,**
the one-point hole sum of the free point twisted by the **quarter-turn ratio** of the base cocycle, with `W_h` the full configuration's moment prefactor. Since `ih ≡ h` modulo `ε`,
`R_B(h)/R_B(ih) ≡ 1`, and the leading term `Σ_hW_hρ_{σ_0}(h)` is the hole sum of a one-point certificate with deformed moments; `Φ_1 ≡ 0` makes it vanish when the couples' contributions
to `W` are dropped, so the whole value is a difference of two small quantities — the mechanism of depth on this family, and the reason its polynomial `𝒬` (Θ40) is where the
content sits.

**Θ41.3 The displacement series and the induction** `[D]`. Expanding the certificate in the displacements `η` of a collision pattern, the constant term is the merge value
`−c_i^2Φ_{n_1−2}` (Θ26.4), exact at `η = 0`, and the series in `η` has coefficients that are derivatives of `Φ` across the merge hyperplane — the `(τ−1)`-direction derivatives of
Θ38 again, since `τ` moves a point along its chord. The ultrametric rule gives `v(Φ_{n_1}) = 8 + v(Φ_{n_1−2}(\text{rest}))` whenever this is smaller than every displaced term, which is
the induction on `n_1` for `(Ł)`; the exceptions are the **ties**, where the merge value and a displaced term have equal valuation and cancel to the next digit — the near-certificate
families, and precisely the configurations on which the third digit `R` of Θ37 is the deciding object. So the two remaining residues of the handoff are one: on a deep family the
merge value and the first displaced term tie, and `(Core₂)` is the statement that the tie resolves at a bounded digit. The rotation derivatives of Θ38 are the terms of this series
and the Pell blocks of Θ27.0(a) are its coefficients. **The prize is not proved.**

---

## Θ42. The smart move: the merge-invariant certificate `Ψ = −(n_1 − 3) − (ψ + τψ)/2`, with `ψ = R/Q_1` `[P]`/`[D]` (2026-10-05; general)

**Θ42.1 Exact merge invariance** `[P]`. Put `Ψ := −G/(2Q_1τQ_1)` (the main draft's `G = −2Q_1τQ_1Ψ`, §12–15). Then `Ψ = −(r + τr)/2` with `r := F/Q_1 = (n_1 − 3) + ψ`, `ψ := R/Q_1`,
`R` the three-point numerator of Θ27.0(a); so
> **`Ψ = −(n_1 − 3) − \tfrac12\big(ψ + τψ\big)`,  `ψ = \dfrac{(e_3 + 2e_1)ρ + (e_2 + 2)}{e_1ρ + 1}`,  `ρ := a/b = \dfrac{1 − u}{\sqrt2(1 + u)}`,  `u := L_−/L_+`,**
a Möbius function of the Pell ratio `u` (itself `ρ_3/ρ_1` up to constants, Θ25.2) with coefficients in the first three moments. At an antipodal merge `(y, −y)`: `G ↦ −c^2G_{n_1−2}`,
`(a, b) ↦ −c(a, b)_{\text{rest}}`, `e_1` unchanged, so `Q_1 ↦ −cQ_1^{\text{rest}}`, `τQ_1 ↦ +cτQ_1^{\text{rest}}` (`c̃ = −c`), and
> **`Ψ_{n_1}(…, y, −y, …) = Ψ_{n_1−2}(\text{rest})`  exactly;  equivalently `(ψ + τψ)` drops by `4` per merged pair.**
`(Core₂) ⟺ Ψ ≠ 0 ⟺ ψ(σ) + ψ(iσ) ≠ 6 − 2n_1` at every admissible point (where `Q_1τQ_1 ≠ 0`; `Ψ_3 ≡ 0` since `R_3 = 0`, consistent with `Φ_3 ≡ 0`): *the quarter-turn average of
the excess ratio `R/Q_1` never equals `3 − n_1`.* This is the main draft's `𝒞^*(ℍ) + τ𝒞^*(ℍ) = 0` (§3–4) in the normalisation where the merge rule has no chord factor.

**Θ42.2 Why this is the right coordinate** `[D]`. In `Φ` every merge carries `−c^2` (valuation `8`) and every couple `c_a` (valuation `4`), so the displacement series of Θ41.3 shifts by
chord contents at each step and the ties are between a shifted merge value and a displaced term. In `Ψ` the merge value is `Ψ_{n_1−2}(\text{rest})` with no shift: the displacement
series around a merge is `Ψ_{n_1} = Ψ_{n_1−2}(\text{rest}) + η\,∂_ηΨ + O(η^2)`, the constant term independent of the merged pair and the first derivative depending on it. The induction
on `n_1` is then literally the ultrametric rule for this series: `v(Ψ_{n_1}) = v(Ψ_{n_1−2}(\text{rest}))` unless `v(η\,∂_ηΨ) ≤ v(Ψ_{n_1−2}(\text{rest}))`, and a tie needs the merged pair's
displacement `η` (a chord, valuation `2^{v_2(k_i−k_l)}`) to be exactly as small as the rest's certificate is deep. `Ψ` is the function on the **merge quotient** of configuration space —
the smooth domain of the brief: merges are not singular for `Ψ`, they are the gluing maps between the strata `n_1` and `n_1 − 2`. The elegant proof, if it exists in these terms, is a
**unique-leading-term theorem for `Ψ`**: in the displacement coordinates around the nearest merge configuration, the leading term of `Ψ` is unique for every admissible torsion point,
hence `Ψ ≠ 0` with `v(Ψ_{n_1}) = v(Ψ_{n'})` for the merge-free core `n'`. What the lanes' near-certificates show is that ties do occur in `Φ`; the question this section poses is whether
they survive the removal of the chord factors — Θ26.4 says a merge shifts `v(Φ)` by exactly `8`, so a tie in `Φ` at valuation `8 + v(Φ_{n_1−2})` is a tie in `Ψ` only if the displaced
term is shifted by the same `8`, which is a statement about `∂_ηΨ` that the expansion of Θ37 can decide. **The prize is not proved.**

---

## Θ43. The first displaced term of the merge-invariant certificate, in closed form `[P]` (2026-10-05; general)

**Θ43.1 The displacement rotates** `[P]`. Write a near-merged pair as `σ_i = σ`, `σ_l = −σ(1 + η)`. Then to first order `(y_l, z_l) = −(y, z) + iη\,(z, −y) + O(η^2)`: the displacement of the
merged point is `iη` times the quarter turn `τ(y, z) = (z, −y)` of its coordinates (moving along the circle is the infinitesimal quarter turn).

**Θ43.2 The merge rule for the excess numerator** `[P]`. Removing an antipodal pair `(y, −y)`: `e_1 ↦ e_1`, `e_2 ↦ e_2 − y^2`, `e_3 ↦ e_3 − y^2e_1`, `(a, b) ↦ −c(a, b)` (`c = y^2 − 2`), so
`R ↦ −c\,(R_r − y^2Q_r)`, `Q_1 ↦ −cQ_r`, hence `ψ = R/Q_1 ↦ ψ_r − y^2` and `τψ ↦ τψ_r − z^2`, and `ψ + τψ` drops by `y^2 + z^2 = 4` (Θ42.1 again). Also `∂_{y_l}(a, b) = −(a^{+}, b^{+})`, the
Pell vector of the configuration without `l`, which at the merge is the ladder step `(a^+, b^+) = (b_r − ya_r,\ 2a_r − yb_r)`.

**Θ43.3 The first derivative** `[P]`. With all unsubscripted symbols referring to the rest (`a, b, e_k, Q := e_1a + b, R_r := (e_3 + 2e_1)a + (e_2 + 2)b, K := e_1e_2 − e_3`), at the merge
> `∂_{y_l}Q_1 = yQ − y^2a − e_1b`,  `∂_{y_l}R = yR_r − e_3b − y^2e_2a − 2y(y^2 − 1)Q`,
> `∂_{y_l}ψ = \dfrac{N(y)}{c\,Q^2}`,  **`N(y) = aQ\,y^4 + Q^2\,y^3 + \big[(K − 2e_1)a^2 + (e_1^2 − 2)ab + e_1b^2\big]y^2 − 2Q^2\,y + \big[−(K + 2e_1)b^2 − 2e_1^2ab\big]`,**
and therefore, since `τ` exchanges the `y`- and `z`-data and `c_z = −c`,
> **`∂_ηΨ\big|_{η=0} = −\dfrac{i}{2c}\Big[\dfrac{z\,N_y(y)}{Q_y^2} + \dfrac{y\,N_z(z)}{Q_z^2}\Big]`,**
`N_y` with the rest's cosine Pell data and `N_z` with its sine data (`Q_z = τQ_r`). The displacement series of Θ42.2 is `Ψ_{n_1} = Ψ_{n_1−2}(\text{rest}) + η\,∂_ηΨ + O(η^2)` with
`Ψ_{n_1−2}(\text{rest}) = −Φ_{n_1−2}/(2Q_yQ_z)`, so a tie between the merge value and the first displaced term is the explicit condition
> `v(η) = v(Φ_{n_1−2}) + 4 + v(Q_yQ_z) − v\big(zN_yQ_z^2 + yN_zQ_y^2\big)`,
with `v(η) = 2^{v_2(k_i − k_l)}` the pair's chord. The collision form `K = e_1e_2 − e_3` of Θ27.0(b) and Θ33.2 is the coefficient that distinguishes the `y^2` and constant terms of `N`:
the first displaced term sees the rest through its Pell vector, its first moment, and `K`.

**Θ43.4 Reading** `[D]`. The near-certificates are the configurations satisfying the tie condition with the deepest chord `v(η) = n/2` (a couple); for them the deciding quantity is the
next order, `η^2∂_η^2Ψ/2`, which the same calculus gives. Peeling couples one at a time with this series is the exact form of the induction on `n_1` for the deep families of Θ40–Θ41,
and the one-variable polynomial `𝒬` of Θ40 is the result of summing the series over all couples. **The prize is not proved.**

---

## Θ44. The certificate as a sum of two Möbius transforms of the Pell units, with Jacobian the collision form `[P]` (2026-10-05; general, no cases)

**Θ44.1 Möbius form of the excess ratio** `[P]`. With `u := L_−/L_+ = −∏_i\dfrac{\sqrt2 + y_i}{\sqrt2 − y_i}` (the Pell unit; `u = ρ_3ρ_5` up to a constant, Θ25.2), `ρ = a/b = \dfrac{1 − u}{\sqrt2(1 + u)}`, and
`X := e_3 + 2e_1`, `Y := \sqrt2(e_2 + 2)`, `P := X + Y`, `P' := Y − X`, `q := e_1 + \sqrt2`, `q' := \sqrt2 − e_1`:
> **`ψ = \dfrac{R}{Q_1} = M(u) := \dfrac{P + P'u}{q + q'u}`,  with  `\det\begin{pmatrix}P' & P\\ q' & q\end{pmatrix} = P'q − Pq' = 2\sqrt2\,(e_1e_2 − e_3) = 2\sqrt2\,K`.**
So the excess ratio is a Möbius transformation of the Pell unit whose determinant is the **collision form** `K = e_1e_2 − e_3`: `dψ/du = 2\sqrt2K/(q + q'u)^2`. This is why `K` is the
initial form at the total collision (Θ27.0(b)), the coefficient of the hole term in the shadow (Θ33.2) and the separating coefficient of the first displaced term (Θ43.3): it is the
Jacobian of the certificate's dependence on the unit. `K` is merge-invariant (`K(\text{rest} ∪ \{y, −y\}) = K(\text{rest})`, from `e_2 ↦ e_2 − y^2`, `e_3 ↦ e_3 − y^2e_1`), with `K_1 = 0`
and `K_3 = (y_1 + y_2)(y_2 + y_3)(y_3 + y_1)`.

**Θ44.2 The merge-invariant certificate on the `ℤ/4`-orbit of units** `[P]`. The quarter turn acts on the units by `u ↦ ũ := L̃_−/L̃_+ ↦ 1/u ↦ 1/ũ ↦ u` (since `L_±(−y) = −L_∓(y)`), and on the
moments by `τe_k(z) = (−1)^ke_k(y)`, which sends `M̃` (the Möbius map with sine moments) to `v ↦ (Pv + P')/(qv + q')`, so that `τM̃(1/u) = M(u)`. Hence
> **`Ψ = −(n_1 − 3) − \tfrac12\big(M(u) + M̃(ũ)\big)`**  is `τ`-invariant (weight `0`): a function on the quotient of configuration space by the quarter turn and by merges.
Clearing denominators, `Ψ = 0 ⟺ A_0 + A_1u + A_2ũ + A_3uũ = 0` with `A_0 = 2(n_1−3)qq̃ + Pq̃ + P̃q`, `A_1 = 2(n_1−3)q'q̃ + P'q̃ + P̃q'`, `A_2 = 2(n_1−3)qq̃' + Pq̃' + P̃'q`,
`A_3 = 2(n_1−3)q'q̃' + P'q̃' + P̃'q'`, all in `ℤ[\sqrt2][e_1, e_2, e_3, ẽ_1, ẽ_2, ẽ_3]`, and the bilinear form factors:
> **`(Core₂) ⟺ (A_3u + A_2)(A_3ũ + A_1) ≠ A_1A_2 − A_0A_3 =: Δ`**  at every admissible point,
a product of two shifted units never equal to the discriminant `Δ` of the moment form. The units `u, ũ` are products of `n_1` cotangent factors
`(\sqrt2 + y_i)/(\sqrt2 − y_i) = \cot\tfrac{θ_i + π/4}{2}\cot\tfrac{θ_i − π/4}{2}`, i.e. the full configuration, while `A_j, Δ` see only the first three moments of each projection.

**Θ44.3 What this says about the proof** `[D]`. The certificate is now a statement about a single algebraic relation between two cyclotomic units built from the whole
configuration and six moments built from its first three Fourier modes. The degenerate locus of the Möbius map is `K = 0`, where `ψ` no longer depends on `u` and the certificate
is decided by the moments alone; off it, `u ↦ Ψ` is a nondegenerate Möbius map for fixed moments and `Ψ = 0` pins `u` to one value `u^*(\text{moments}, ũ)` — the unit `u` would have
to equal an explicit rational function of the other unit and the moments. The `2`-adic version is Θ26–Θ37; the archimedean version is the toral zero hypersurface. The proof
pattern of Θ38 and the displacement series of Θ42–Θ43 are the expansion of this one relation around the merge locus, where `u, ũ, K` and `Ψ` are all exactly merge-invariant.
**The prize is not proved.**

---

## Θ45. The hole sum is merge-invariant and quarter-turn invariant: `H = Σ_hW_hρ(h)` is the certificate on the quotient, and `W_h` splits into two edge ratios `[P]` (2026-10-05; general, no cases)

**Θ45.1 The prefactor splits** `[P]`. With `V_h := (\sqrt2 + s_hê_1)(\sqrt2 + s'_hẽ_1)` (the one-point prefactor: `Q_1 = \tfrac1{2\sqrt2}Σ_s(\sqrt2 + se_1)L_s`) and the **edge ratios**
`w_s := \dfrac{sα + \sqrt2β}{\sqrt2 + se_1}` (cosine side), `w̃_{s'} := \dfrac{s'α̃ + \sqrt2β̃}{\sqrt2 + s'ẽ_1}` (sine side) — the coefficient of `L_s` in `F` over its coefficient in `Q_1` —
> **`W_h = V_h\,\big(w_{s_h} + w̃_{s'_h}\big)`,**  and  **`w_+ − w_- = −\dfrac{2\sqrt2\,K}{2 − e_1^2}`,  `K = e_1e_2 − e_3`.**
So `F/Q_1` is the `(\sqrt2 ± e_1)L_±`-weighted average of the two edge ratios `w_±`, which differ by the collision form over `2 − e_1^2` (the determinant of Θ44.1 again), and the
certificate is the `V_hρ(h)`-weighted sum over the corners of `w_{s_h} + w̃_{s'_h}`.

**Θ45.2 `W_h` is exactly merge-stable** `[P]`. At an antipodal merge `(y, −y)`: `ê_1, ẽ_1` are unchanged, `α ↦ α_r − ce_1`, `β ↦ β_r − c`, `α̃ ↦ α̃_r + cẽ_1`, `β̃ ↦ β̃_r + c` (`c̃ = −c`), and the two
corrections `−c(se_1 + \sqrt2)(\sqrt2 + s'ẽ_1) + c(s'ẽ_1 + \sqrt2)(\sqrt2 + se_1)` cancel identically: **`W_h(…, y, −y, …) = W_h(\text{rest})`.** Since `ρ(h)` is merge-stable too (Θ30.1(iii)),
> **`H := Σ_{h^4=−1}W_h\,ρ(h)`  satisfies  `H_{n_1}(…, σ, −σ, …) = H_{n_1−2}(\text{rest})`  exactly,**
consistent with `Φ = −\tfrac{i^{n_1}}8(∏c_i)H` and the merge rule (`i^{n_1}c^2∏c_r·H|_m = c^2\,i^{n_1−2}∏c_r·H_r` gives `H|_m = H_r`). `H` is also `τ`-invariant (`Φ` and `∏c_i` are both
`τ`-anti-invariant, `n_1` odd), and `H_3 ≡ 0` (`W_h ≡ 0` for `n_1 = 3`, Θ17). `Ψ = \tfrac{i^{n_1}}{16}\,\dfrac{∏c_i}{Q_1τQ_1}\,H`, and `(Core₂) ⟺ H ≠ 0` at every admissible point.

**Θ45.3 Why `H` rather than `Ψ`** `[D]`. `H` is a merge-invariant, quarter-turn-invariant function with no denominator beyond the unit chords `h + σ_i`, built from merge-stable
pieces only: the four corner holonomies `ρ(h)` and the prefactors `W_h = V_h(w_s + w̃_{s'})`. Its displacement series around a merge, `H_{n_1} = H_{n_1−2}(\text{rest}) + η\,∂_ηH + O(η^2)`,
has the smaller hole sum as its exact constant term and derivatives of merge-stable objects as its coefficients: the cleanest form of the induction on `n_1`, with the base `H_5`
(Θ29.1, `v(𝒮) = 20`) and `H_3 = 0`. The chord contents of the collision blocks (Θ26.4–26.5, Θ39) are all in the prefactor `∏c_i`, the content law applies to `H` with the
denominators `h + σ_i` of valuation one absorbed, and the shadow of `H` is the shadow of Θ33 divided by the Frobenius square `e_{n_1}^2` of Θ33.2 — i.e. `T` itself: **the
shadow `T` of Θ33.2 is the shadow of the merge-invariant hole sum.** The displaced term `∂_ηH` is Θ43.3 without the `c` and `Q^2` denominators. **The prize is not proved.**

---

## Θ46. The merge-invariant hole sum in one variable: four simple poles at the holes, explicit residues, and the one-point peeling recursion `[P]` (2026-10-05; general, no cases)

**Θ46.1 Poles and residues** `[P]`. Fix all points but `σ := σ_i`, and write `ρ^{(i)}` for the cocycle of the others. Since `\dfrac{h − σ}{h + σ} = −1 + \dfrac{2h}{h + σ}`,
> **`H = −Σ_hW_h\,ρ^{(i)}(h) + Σ_h\dfrac{2h\,W_h\,ρ^{(i)}(h)}{h + σ}`,**
and `W_h` is a Laurent polynomial of degree range `[−2, 2]` in `σ` (through `y_i, z_i`, linearly in `α, β, ê_1, ẽ_1`). Hence, as a function of `σ`, **`H` has exactly four simple poles, at
the deep holes `σ = −h` (`h^4 = −1`), with residues**
> **`r_h = 2h\,W_h\big|_{σ = −h}\,ρ^{(i)}(h)`,**
and a Laurent-polynomial part `P_i(σ) = −Σ_hW_hρ^{(i)}(h) + Σ_h 2hρ^{(i)}(h)\,\dfrac{W_h(σ) − W_h(−h)}{h + σ}` of degree range `[−2, 2]`. Clearing the poles, `(σ^4 + 1)H` is a Laurent
polynomial in `σ` of span at most eight — the nine-coefficient structure of `Φ` in each variable (`Φ_α` has `|α_i| ≤ 4`) seen from the quotient. The residue `r_h` is the moment
prefactor of a configuration with the point `i` sitting at the hole `−h` (`y_i = s_h\sqrt2`-type values), times the `(n_1 − 1)`-point holonomy at the opposite corner: this is the deep-hole
divisor lemma of Θ18 in residue form, and it is the lower-order object the pole recursion descends to.

**Θ46.2 The peeling recursion** `[P]`. Writing `W_h = W_h^{(i)} + δ_hW` with `W_h^{(i)}` the prefactor of the other points and `δ_hW` the point's contribution (linear in `y_i, z_i` through
the first three moments),
> **`H_{n_1}(σ; \text{rest}) = −Σ_h\big(W_h^{(i)} + δ_hW\big)ρ^{(i)}(h) + Σ_h\dfrac{2h\,W_h\,ρ^{(i)}(h)}{h + σ}`:**
the hole sum of `n_1` points is minus the hole sum of the other `n_1 − 1` with the moments deformed by the peeled point, plus the four-pole term. On the merge locus (`σ` antipodal
to another point) the peeled point and its partner cancel in `ρ^{(i)}`-type products and `H` returns to `H_{n_1−2}` (Θ45.2); the recursion is therefore exact in both directions,
`n_1 → n_1 − 1` by peeling and `n_1 → n_1 − 2` by merging, and the two commute.

**Θ46.3 Consequence for the core** `[D]`. For a fixed admissible configuration of the other points, the certificate in the last point is a Laurent polynomial of span `≤ 8` with
coefficients in `ℤ[ζ]`: it has at most eight zeros on the circle, and `(Core₂)` says none of them is an admissible torsion point of the same horizon. Together with the content law
this is a one-variable statement per slice — the quarter-fold of a span-eight polynomial along one coordinate — and the matching theorem on a slice is the statement that the
coefficient vector of `(σ^4 + 1)H` in `σ` cannot be antipodally matched by the single functional `α_i ↦ k_iα_i`, which for `|α_i| ≤ 4` and `k_i` odd is a relation of the form `k_i·m ≡ 0
\bmod n/2` with `|m| ≤ 8`, impossible for `n > 32`. So **on every slice the fold is injective at large horizons and the certificate vanishes in the last point only if all nine
coefficients of `(σ^4 + 1)H` vanish at the fixed `n_1 − 1` points** — i.e. `(Core₂)` is equivalent to the simultaneous nonvanishing, on admissible `(n_1 − 1)`-configurations, of the nine
coefficient functions of Θ46.1, each a merge-stable function of `n_1 − 1` points with explicit hole-residue and polynomial parts. **The prize is not proved.**

---

## Θ47. The nine coefficient functions of the certificate in one point, and its top coefficient as hyperbolic functions of the two units `[P]`/`[X]` (2026-10-05; general, no cases)

**Θ47.0 Correction to Θ46.3** `[X]`. The sentence "the fold along one coordinate is injective … the certificate vanishes in the last point only if all nine coefficients vanish" is
wrong: the coefficient functions take values in `ℤ[ζ]`, not `ℤ[i]`, so `Σ_mG_mσ_i^m = 0` is a relation in `ℤ[ζ]` and not a fold; two monomials of `Φ` differing in several coordinates can
collide without `k_im ≡ 0`. What is true is only that the slice polynomial has at most eight roots and that `(Core₂)` says none of them is admissible. Θ46.1–46.2 stand.

**Θ47.1 The prefactor in one point** `[P]`. With primes for the other points and `α'' := e_3' + (n_1−1)e_1'`, `β'' := e_2' + n_1 − 1` (same `n_1`), `A_s := sα'' + \sqrt2β''`,
`B_s := sβ'' + \sqrt2e_1'`, `C_{s'} := \sqrt2 + s'ẽ_1'`, and the sine twins `Ã_{s'}, B̃_{s'}, C̃_s`:
> **`W_h = W^0_h + y\,W^y_h + z\,W^z_h + yz\,W^{yz}_h`,**  `W^0 = A_sC_{s'} + Ã_{s'}C̃_s`, `W^y = B_sC_{s'} + sÃ_{s'}`, `W^z = s'A_s + B̃_{s'}C̃_s`, `W^{yz} = s'B_s + sB̃_{s'}`,
where `(y, z)` are the peeled point's coordinates and `(s, s') = (s_h, s'_h)`. In `σ`: `W_h = W^0 + (W^y + iW^z)σ + (W^y − iW^z)σ^{−1} + iW^{yz}σ^2 − iW^{yz}σ^{−2}`.

**Θ47.2 The nine coefficients** `[P]`. With `κ_h(σ) := (h − σ)(σ^4 + 1)/(h + σ) = −σ^4 + 2hσ^3 − 2h^2σ^2 + 2h^3σ + 1`,
`(σ^4 + 1)H = Σ_hρ^{(i)}(h)W_h(σ)κ_h(σ) = Σ_{m=−2}^{6}G_mσ^m` with
> `G_6 = G_{−2} = −iΣ_hρ^{(i)}W^{yz}`,  `G_5 = Σ_hρ^{(i)}[2ihW^{yz} − (W^y + iW^z)]`,  `G_{−1} = Σ_hρ^{(i)}[(W^y − iW^z) − 2ih^3W^{yz}]`,
> `G_4 = Σ_hρ^{(i)}[−2ih^2W^{yz} + 2h(W^y + iW^z) − W^0]`,  `G_0 = Σ_hρ^{(i)}[W^0 + 2h^3(W^y − iW^z) + 2ih^2W^{yz}]`,
> `G_3 = Σ_hρ^{(i)}[2ih^3W^{yz} − 2h^2(W^y + iW^z) + 2hW^0 − (W^y − iW^z)]`,  `G_1 = Σ_hρ^{(i)}[(W^y + iW^z) + 2h^3W^0 − 2h^2(W^y − iW^z) − 2ihW^{yz}]`,
> `G_2 = Σ_hρ^{(i)}[2iW^{yz} + 2h^3(W^y + iW^z) − 2h^2W^0 + 2h(W^y − iW^z)]`,
all hole sums of the other `n_1 − 1` points with prefactors in their first three moments.

**Θ47.3 The top coefficient in hyperbolic form** `[P]`. Using `s_h = (h + h^{−1})/\sqrt2`, `s'_h = i(h − h^{−1})/\sqrt2`, `s_hs'_h = ih^2`, and the two independent units `ρ_1 = ρ(ζ_8)`,
`ρ_3 = ρ(ζ_8^3)` of the other points (`ρ_5 = ρ_1^{−1}`, `ρ_7 = ρ_3^{−1}`), with `C_j := ρ_j + ρ_j^{−1}`, `S_j := ρ_j − ρ_j^{−1}`:
> **`G_6 = G_{−2} = i\Big[(β'' + β̃'')(C_1 − C_3) + \sqrt2(e_1' − ẽ_1')S_1 + \sqrt2(e_1' + ẽ_1')S_3\Big]`,**
`β'' + β̃'' = e_2' + ẽ_2' + 2(n_1 − 1) = 2|p_1'|^2 + 2n_1 − 4` (Θ25.3). So the leading and trailing coefficients of the certificate in any one point are the same linear combination of
`\cosh`- and `\sinh`-type functions of the two units of the remaining points, with coefficients the pair correlation and the first moments `e_1' ± ẽ_1'`; they vanish together, and
they vanish identically on a coset of the other points only if that coset forces a linear relation among `C_1 − C_3, S_1, S_3` with those coefficients — the quantitative content of
the receded-vertex and root-edge statements of Θ24 in the one-point frame. **The prize is not proved.**

---

## Θ48. The certificate in one point as a form in the hyperbolic functions of the other points' two units, and its two-adic leading structure `[P]` (2026-10-05; general, no cases)

**Θ48.1 Hyperbolic form** `[P]`. Grouping the four corners by the two independent units `ρ_1, ρ_3` of the other points (`ρ_5 = ρ_1^{−1}`, `ρ_7 = ρ_3^{−1}`; `C_j = ρ_j + ρ_j^{−1}`, `S_j = ρ_j − ρ_j^{−1}`):
> **`(σ^4 + 1)\,H = −\tfrac12\Big[(σ^2 + i)\big(C_1E_1^+ + S_1E_1^−\big) + (σ^2 − i)\big(C_3E_3^+ + S_3E_3^−\big)\Big]`,  `E_j^{±} := W_{h_j}(h_j − σ)^2 ± W_{−h_j}(h_j + σ)^2`,**
`h_1 = ζ_8`, `h_3 = ζ_8^3`, `W_{−h}` the prefactor with `(s_h, s'_h) ↦ (−s_h, −s'_h)`. Each `E_j^±` is a Laurent polynomial in `σ` of degree range `[−2, 4]` (Θ47.1), so this exhibits the nine
coefficients of Θ47.2 as `ℤ[ζ_8]`-linear forms in `(C_1, C_3, S_1, S_3)`. The quarter turn rotates the hole square, `ρ_1 ↦ ρ_3^{−1}`, `ρ_3 ↦ ρ_1`, i.e. `(C_1, C_3, S_1, S_3) ↦ (C_3, C_1, −S_3, S_1)`,
and the `τ`-invariance of `H` is the compatibility of this with the exchange of `y`- and `z`-moments in the `E`'s.

**Θ48.2 The facets of the Newton polytope** `[P]`. The coefficient of `σ_i^4` in `Φ` — the facet `α_i = 4` of `𝒩(Φ)`, which carries the receded vertex `(4, 3, 2, …, 1, 0)` — is
> **`Φ_{[σ_i^4]} = −\dfrac{i^{n_1+1}}{8}\Big(∏_{j≠i}c_j\Big)\Big[(β'' + β̃'')(C_1 − C_3) + \sqrt2(e_1' − ẽ_1')S_1 + \sqrt2(e_1' + ẽ_1')S_3\Big]`** (from Θ47.3),
a Laurent polynomial in the other `n_1 − 1` points (the `∏c_j` clears the denominators of the units); the facet `α_i = −4` is the same. So every facet of the Newton polytope is a
three-term hyperbolic form of one point fewer, with the pair correlation and the first moments as coefficients — the explicit face polynomials that the chamber lemma Θ28 asks for,
at the top dimension.

**Θ48.3 Two-adic size of the hyperbolic functions** `[P]`. For `σ_l` of order `2n` and `h ∈ μ_8`, `ω := σ_l/h` has order `2n`, and `\dfrac{h − σ_l}{h + σ_l} = \dfrac{1 − ω}{1 + ω} = −\Big(1 − \dfrac{2}{1 − ω}\Big)^{−1} ≡ −1 \pmod{π^{n−1}}`.
Hence for the `(n_1 − 1)`-point cocycle (an even number of factors) `ρ^{(i)}(h) = 1 + 2x_h + O(π^{2n−2})` with **`x_h := Σ_{l≠i}\dfrac{h}{h − σ_l}`**, `v(x_h) ≥ −1`, and
> **`C_j = 2 + O(π^{2n−2})`,  `S_j = 4x_{h_j} + O(π^{2n−2})`,  `v(S_j) ≥ 2n − 1`.**
The leading two-adic structure of the one-point certificate is therefore
> **`(σ^4 + 1)H = −Σ_{h^4=−1}(σ^2 + h^2)(h − σ)^2\,W_h\;−\;2Σ_{j=1,3}(σ^2 + h_j^2)\,x_{h_j}E_j^− + O(π^{2n−2})`:**
a **moment-only hole sum** `Λ_0(σ) := Σ_h(σ^2 + h^2)(h − σ)^2W_h`, which sees the other points only through their first three moments, plus one fold deeper the chord sums `x_{h_j}` of the
other points to the holes against the antisymmetric prefactors `E_j^−`. This is the law of scales (Θ25.3) in the one-point frame: the zeroth layer is `Λ_0`, the first layer carries
the chords. Since `W_h` is merge-stable (Θ45.2) so is `Λ_0`, and since `x_h` is merge-stable too (an antipodal pair contributes `h/(h−σ) + h/(h+σ) = 2h^2/(h^2 − σ^2)`, which is `O(2)`, i.e.
invisible at this order), the whole expansion is merge-covariant order by order. **The prize is not proved.**

---

## Θ49. The core as the fold of one corner term: trace form, transfer-matrix form, the corner holonomies as square roots of the Pell units, and the five-point unit theorem as the model `[P]`/`[D]` (2026-10-05; general, no cases)

*Purpose.* To write the object and the open statement in one line each, with the recursive mechanism visible, and to name what the elementary proof has to look like. Everything here is symbolic; no computation was run.

**Θ49.0 Conventions.** `K := ℚ(ζ)`, `ζ = ζ_{2n}`, `τ = g_{1+n/2}` (`ζ ↦ iζ`), `K_0 := K^τ = ℚ(ζ_{n/2})`, `q := ζ^4 = ζ_{n/2}`. Horizon `n ≥ 16`, so that `h_1 = ζ_8 = ζ^{n/4}`, `√2`, `i` lie in `K_0`. Points `σ_j = ζ^{k_j}`, `k_j = 1 + 4κ_j`, so `σ_j = ζ·ω_j` with `ω_j := q^{κ_j} ∈ K_0`: **every point lies in the coset `ζK_0`**, and `v(ω_j − ω_l) = v(1 − q^{κ_l−κ_j}) = 4·2^{v_2(κ_j−κ_l)} = 2^{v_2(k_j−k_l)} = d_{jl}`, the collision depth. `K = ⊕_{r=0}^{3}ζ^rK_0`; for `X ∈ K` write `[X]_0 ∈ K_0` for its `ζ^0`-coordinate (the quarter fold of Θ26 in field language). Since `τ(ζ^r) = i^rζ^r`, **`Tr_{K/K_0}(X) = Σ_{j=0}^{3}τ^jX = 4[X]_0`.**

**Θ49.1 The certificate is the Galois trace of one corner term** `[P]`. From Θ17.2, `Φ = Π − τΠ = (1 − τ)(F·τQ_1)`, so (Core₂) says **the product `F·τQ_1` is never in the fixed field `K_0`**. On the hole sum: `τ(ρ_σ(h)) = ρ_{iσ}(h) = ρ_σ(−ih)`, and with `ê_1 = e_1(y)`, `τ: (α, β, ê_1, α̃, β̃, ẽ_1) ↦ (α̃, β̃, ẽ_1, −α, β, −ê_1)` (odd moments change sign under `τ^2: σ ↦ −σ`) one checks from the explicit prefactor `W_h = (s_hα + √2β)(√2 + s'_hẽ_1) + (s'_hα̃ + √2β̃)(√2 + s_hê_1)` that `τ(W_h) = W_{h'}` exactly for the corner `h'` with `(s_{h'}, s'_{h'}) = (−s'_h, s_h)`, i.e. `h' = −ih`. Hence `τ(W_hρ(h)) = W_{−ih}ρ(−ih)`: **the quarter turn permutes the four corner terms cyclically**, and
> **`H = Tr_{K/K_0}\big(W_{h_1}ρ(h_1)\big) = 4\,[W_{h_1}ρ(h_1)]_0`,  so  (Core₂) ⟺ `[W_{h_1}ρ(h_1)]_0 ≠ 0`:**
the certificate is nonzero iff the quarter fold of the single corner term `W_{h_1}ρ(h_1) = (−i)^{n_1}W_{h_1}∏_j\tan\tfrac{θ_j − π/4}{2}` (moment prefactor times the half-angle tangent product to one hole) is nonzero. This is Θ25.2's "alternating orbit sum of one corner term" made exact and Galois-theoretic, and it is the same statement as Θ26's content law applied to one multiplicative object instead of to `Φ`.

**Θ49.2 Transfer-matrix form** `[P]`. Let `M(X) ∈ M_4(K_0)` be multiplication by `X` in the basis `(1, ζ, ζ^2, ζ^3)` of `K/K_0`; `M(ζ) = C` with `Ce_r = e_{r+1}` (`r < 3`), `Ce_3 = qe_0`: the **twisted cyclic shift**, companion matrix of `x^4 − q`, `C^4 = qI`, eigenvalues `i^jζ`. Then `M(σ_j) = ω_jC` and each Cayley factor is the Cayley transform of the twisted rotation `ω_jC/h`:
> **`H = 4\,e_0^{T}\,M(W_{h_1})\,∏_{j=1}^{n_1}(hI − ω_jC)(hI + ω_jC)^{−1}\,e_0`,  all factors commuting (polynomials in `C`), `h = ζ_8 ∈ K_0`.**
Three identities are now one-line facts: (i) **merge invariance**: `ω_l = −ω_j` gives `M_jM_l = (h − ωC)(h + ωC)^{−1}(h + ωC)(h − ωC)^{−1} = I`, the cocycle `R(z)R(−z) = 1` of Θ30 and the exact merge rule of Θ45; (ii) **collision depth**: `M_j ≡ M_l \pmod{π^{d_{jl}}}` because `ω_j ≡ ω_l` to that depth — a collision is two equal factors to order `d_{jl}`; (iii) **the three pictures are one**: diagonalising `C` turns the matrix product into the four corner terms (the four holes are the four eigenvalues `i^jζ`, i.e. the four conjugates of `ζ` over `K_0`, i.e. the four fold classes), and `e_0^T(\cdot)e_0` is the average over the eigenvalues, i.e. `\tfrac14Tr`. The Newton-polytope/fold language of Θ26–Θ28 is the same statement with `C` written out in the monomial basis.

**Θ49.3 The corner holonomies are the square roots of the Pell units, exactly** `[P]`. With `h_3 + h_5 = −√2`: `(h_3 − σ)(h_5 − σ) = σ(y + √2)`, `(h_3 + σ)(h_5 + σ) = σ(y − √2)`, so `ρ_3ρ_5 = ∏_j(y_j + √2)/(y_j − √2) = L_−/L_+ = u` **with no constant** (Θ44.1's "up to a constant" is exact). Since `ρ_5 = ρ_1^{−1}` and `τρ_1 = ρ_3^{−1}`, `τρ_3 = ρ_1`:
> **`u = ρ_3/ρ_1`,  `ũ = τu = ρ_1ρ_3`,  hence  `ρ_1^2 = ũ/u`,  `ρ_3^2 = uũ`.**
So the "two independent units" of Θ25.2/Θ48 are the square roots of the product and of the ratio of the two Pell units, and the hyperbolic frame of Θ48 is literally `C_1, S_1 = 2\cosh, 2\sinh` of `\tfrac12(ℓ̃ − ℓ)` and `C_3, S_3` of `\tfrac12(ℓ̃ + ℓ)`, `ℓ = \log u`, `ℓ̃ = \log ũ`: **the certificate is a form in the hyperbolic functions of the half-sum and half-difference of the two Pell logarithms**, and the quarter turn is `(ℓ, ℓ̃) ↦ (ℓ̃, −ℓ)` (Θ44: `u ↦ ũ ↦ 1/u`). The Kummer reading (Θ30): `ρ_1 = Π(h_1)/τ^2Π(h_1)` is a Hilbert-90 cocycle for `τ^2`, `ρ_1^2 = Π(h_1)^2/\hat Π(i)` with `\hat Π(x) = ∏(x − σ_j^2)`, and `\hat Π(i)\,τ\hat Π(i) = −∏(σ_j^4 + 1)` is the deep-hole content: the squaring tower `σ ↦ σ^2 ↦ σ^4` carries the hole `h_1 ↦ i ↦ −1`, and the certificate sits at the fourth level — "level 4" is the fourth power map.

**Θ49.4 The five-point theorem as a unit theorem** `[P]` (from main draft §4 / Θ29.1). `G_5 = 2∏_{j<l}(σ_j + σ_l)·𝒮` with `v(𝒮) = 20` at every admissible point of every horizon `n ≥ 32`, and `v(∏c_j) = Σ_jv(σ_j^4 + 1) = Σ_jΣ_hv(σ_j − h) = 4n_1 = 20`. Hence `𝒮/∏c_j` is a `2`-adic unit, and by the four-hole law `H_5 = 16i\,∏_{j<l}(σ_j + σ_l)·𝒮/∏c_j`:
> **`H_5 \big/ \big(16∏_{j<l}(σ_j + σ_l)\big)` is a `2`-adic unit, and `v(G_5) = v(2) + Σ_{j<l}v(σ_j + σ_l) + Σ_{j}Σ_{h^4=−1}v(σ_j − h)`:**
the five-point certificate's valuation is the total `2`-adic distance of the configuration to its own antipode and to the four holes, each distance counted once (`Σ_{j<l}v(σ_j+σ_l) = \tfrac12v\,\mathrm{Res}(Π, τ^2Π) − \tfrac12v∏2σ_j`, `Σ_{j,h}v(σ_j − h) = v\,\mathrm{Res}(Π, x^4 + 1)`). The chord factor is special to five points: `H_5` vanishes on the antipodal loci because `H_3 ≡ 0`, whereas `H_{n_1}|_{\text{merge}} = H_{n_1−2} ≠ 0` for `n_1 ≥ 7`, so for `n_1 ≥ 7` the certificate has no chord factor and its valuation is carried by the displacement series around the merge tree (Θ41, Θ43, Θ45.3) — this is exactly why (Ł) is an inequality with the pair sum and not an equality.

**Θ49.5 What the elementary proof has to be** `[D]`. In the form Θ49.1–49.2 the statement is: *the `ζ^0`-coordinate of a product of `n_1` commuting Cayley matrices over the twisted shift, each `≡ −I \pmod{π^{n−1}}`, pairwise congruent to the collision depths, times the moment matrix `M(W_{h_1})`, is nonzero.* The known chain reads off it: relation-free configurations (no `ω_j ≡ ω_l` aliasing below the horizon) are Lucas' theorem on the fold (Θ26); an exact antipodal pair is `M_jM_l = I` (Θ45); a near-antipodal pair is `M_jM_l = I + O(η)` with the displacement series (Θ41, Θ43); the base is the unit theorem Θ49.4; quarter-turn couples are the pairs `ω_l = iω_j` of Θ40–41, whose product `M_jM_l` is the Cayley transform of `ω_jC` composed with that of `iω_jC`, i.e. the same transform one level down the squaring tower. The step that is open is the same in every formulation: a **unique-leading-term theorem for the fold of the product after the collision factors have been peeled** (Θ38.4, Θ42.2). The form here fixes what "leading term" must mean — the `ζ^0`-coordinate of the product of the peeled Cayley matrices is to be read modulo the ideal generated by the collision congruences, and the claim is that the residue is the unit of Θ49.4 propagated by the merge recursion. **The prize is not proved.**

---

## Θ50. Domain transfers: the antipode form of the hole sum (holes → points), the center-of-gravity expansion (sizes → orders), and the Mahler continuation of the exponents (torsion → 2-adic polydisc) `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ50.1 Holes to antipodes** `[P]`. Extend the corner prefactor to the Laurent polynomial `W(z) := B + Ωz + Ω'z^{−1} + \tfrac i2Ξ_2(z^2 − z^{−2})`, `B = 2(β + β̃)` (Θ17.2), and apply the residue theorem to `g(z) = 4z^3W(z)ρ(z)/(z^4 + 1)`. Its poles: the four holes, residues `W(h)ρ(h)`; the antipodes `z = −σ_j`, simple, with `ρ(z) = \frac{z − σ_j}{z + σ_j}ρ^{(j)}(z)` and `ρ^{(j)}(−σ_j) = 1/ρ^{(j)}(σ_j)` (cocycle), residues `8σ_j^4W(−σ_j)/((σ_j^4 + 1)ρ^{(j)}(σ_j))`; none at `0`; and at `∞`, from `ρ(z) = 1 − 2P_1z^{−1} + 2P_1^2z^{−2} + …`, residue `−4(B − 2ΩP_1 + iΞ_2P_1^2)`. Hence
> **`H = 4\,(B − 2ΩP_1 + iΞ_2P_1^2) − 8\,Σ_j \dfrac{σ_j^4\,W(−σ_j)}{(σ_j^4 + 1)\,ρ^{(j)}(σ_j)}`:**
a moment-only constant minus a sum over the points of the prefactor at the point's antipode, times the deep-hole resonance `σ^4/(σ^4+1)`, over the holonomy of the other points at the point. With `F(z) := −z^3W(−z)Π(−z)/(2(z^4 + 1))`, `Π(z) = ∏_l(z − σ_l)`, the sum is the divided difference `F[σ_1, …, σ_{n_1}] = Σ_jF(σ_j)/Π'(σ_j)`, so **`H = 4(B − 2ΩP_1 + iΞ_2P_1^2) − 8\,F[σ_1, …, σ_{n_1}]`**: the certificate is an interpolation residual, the alternant of five points (main draft §4) in general form. Merge invariance is visible termwise: for an antipodal pair both `F(σ_j)` vanish (the factor `∏_{l≠j}(σ_j + σ_l)`), and in every other term the pair's factors cancel between `F(σ_j)` and `Π'(σ_j)`; the constant is merge-stable because `W_h` is (Θ45.2). This is Θ46's pole structure summed over all points at once.

**Θ50.2 Sizes to orders: the center-of-gravity expansion is exact** `[P]`. Write the reduced representative `Φ = Σ_{m=0}^{n−1}c_m(t − 1)^m`, `c_m ∈ ℤ[i]`-free integers after the `ℤ[t]/(t^n+1)` reduction (the Pascal transform of the coefficient vector, as in `lucas_ladder.py`). The candidate valuations `m + n·v_2(c_m)` are pairwise distinct (distinct residues mod `n`), so
> **`v_π(Φ) = \min_{0 ≤ m < n}\big(m + n\,v_2(c_m)\big)` with no ties:**
the `2`-adic size of the certificate is the Newton polygon, at slope `1/n`, of its Taylor expansion at `t = 1`, the point where the whole configuration collapses to its center of gravity along `σ_j = t^{k_j}`. The shadow of Θ33 is the first nonzero `c_m`; the carries `v_2(c_m)` are Lucas' theorem on the binomials `C(α·k, m)`. (Core₂) is `(c_m) ≠ 0`.

**Θ50.3 Torsion to the 2-adic polydisc** `[D]`. With `k = 1 + 4κ` and `q = ζ^4`, `Φ(ζ^{k}) = Σ_αΦ_αζ^{|α|}(1 + (q−1))^{α·κ} = Σ_m\big(Σ_αΦ_αζ^{|α|}C(α·κ, m)\big)(q − 1)^m`, `v(q − 1) = 4`: a Mahler series in `κ`, polynomial in `κ` degree by degree, so the certificate at a fixed horizon extends to a continuous function of `κ ∈ ℤ_2^{n_1}`. In this domain the geometry of Θ49 is the metric: collision depth `d_{jl} = 4/|κ_j − κ_l|_2`, the collision loci are the diagonals `κ_j = κ_l`, admissibility is "off the diagonals modulo `n/4`", the merge rule is the restriction to a diagonal, and the displacement series of Θ41/Θ43 is the Weierstrass expansion transverse to it with constant term `Φ_{n_1−2}`. The Łojasiewicz form (Ł) of Θ38 is a lower bound on `|Φ|` off the diagonals, and the unique-leading-term theorem asked for in Θ49.5 is Strassmann's theorem for that transverse expansion: the dominant coefficient bounds the zeros. This is the analytic continuation that turns the torsion-point statement into a zero-set statement for a `2`-adic function on a polydisc with the diagonals removed.

**Θ50.4 The map of domains** `[D]`. Torus → frequencies: the fold is aliasing and (Core₂) is an uncertainty principle at `2`-power order, the subgroup cosets (antipodal pairs) being exactly the sequences the principle must exclude. Torsion point → center of gravity: Θ50.2, sizes become Taylor orders at the collapse. Exponents → `ℤ_2`: Θ50.3, collisions become the diagonals. Holes → antipodes: Θ50.1, the four fixed poles become the `n_1` moving ones and the certificate becomes a divided difference. Quarter turn → eigenvalues: Θ49.2, the holes are the eigenvalues of the twisted shift. In every domain the open step is the same: the leading term of the transverse expansion at a collision is nonzero. **The prize is not proved.**

---

## Θ51. The transverse expansion at an antipodal diagonal in Weierstrass form: the distinguished polynomial has degree at most eight, constant term the smaller certificate, and the torsion displacement can be a root only at a slope of its Newton polygon `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ51.0 Setting.** Two points `j, l` with `σ_l = −σ_j(1 + η)`, `v(η) = d = 2^{v_2(k_j − k_l)} ∈ \{4, 8, …, n/2\}` for an admissible near-antipodal pair and `η = 0` for the exact antipode (Θ41). `R := \text{rest}` (the other `n_1 − 2` points), `R^+ := R ∪ \{j\}`. Hole coordinates of `σ_j`: `t_h^{±} := σ_j/(h ± σ_j)`, both of valuation `−1`.

**Θ51.1 The transfer of a displaced pair** `[P]`. The pair's two Cayley factors multiply to
> **`c_j(h)\,c_l(h) = T_h(η) := \dfrac{1 + η\,t_h^{+}}{1 − η\,t_h^{−}}`,  `T_h(0) = 1`,  `T_h(η) − 1 = \dfrac{η\,(t_h^{+} + t_h^{−})}{1 − ηt_h^{−}} = \dfrac{2hσ_j\,η}{(h^2 − σ_j^2)(1 − ηt_h^{−})}`,**
with zero at `σ_l = h` and pole at `σ_l = −h` (the displaced point hitting a hole). In the matrix form of Θ49.2 this is `M_jM_l = I + O(η)` with the displacement diagonal in the hole basis, and `∏_h(1 − ηt_h^{−}) = (σ_l^4 + 1)/(σ_j^4 + 1)`. Hence, exactly,
> **`H(η) = Σ_{h^4=−1} ρ^{(jl)}(h)\,W_h(η)\,T_h(η)`,**
the `(n_1 − 2)`-point holonomies of `R`, the full prefactor with the displaced point, and the transfer. The prefactor is bilinear in `(y_l, z_l)` and `(1 + η)y_l = −σ_j(1 + η)^2 − σ_j^{−1}`, `(1 + η)z_l = i(−σ_j(1 + η)^2 + σ_j^{−1})`, so `𝒲_h(η) := (1 + η)^2W_h(η)` is a polynomial in `η` of degree `≤ 4` with `𝒲_h(0) = W_h(R)` (merge stability, Θ45.2).

**Θ51.2 Weierstrass form** `[P]`. Therefore
> **`H(η) = \dfrac{σ_j^4 + 1}{(1 + η)^2(σ_l^4 + 1)}\;P(η)`,  `P(η) := Σ_h ρ^{(jl)}(h)\,𝒲_h(η)\,(1 + ηt_h^{+})∏_{h' ≠ h}(1 − ηt_{h'}^{−})`,**
a polynomial of degree `≤ 8` in `η` (equivalently `P = σ_l^2(σ_l^4+1)H/(σ_j^2(σ_j^4+1))`, the nine slice coefficients `G_m` of Θ47.2 Pascal-transformed at the antipode: `a_r = Σ_{m=−2}^{6}C(m+2, r)(−σ_j)^{m+2}G_m/(σ_j^2(σ_j^4+1))`). The prefactor is a unit times `1` at every admissible `σ_l` (`v(σ^4 + 1) = 4` for all admissible points), so **`H(η)` and `P(η)` have the same valuation and the same zeros in the admissible range**, and
> **`P(0) = H_{n_1−2}(R)`,  `P` has degree `≤ 8`, leading coefficient `a_8 = σ_j^6G_6/(σ_j^4+1)` with `G_6` the facet form of Θ47.3/Θ48.2 of the `n_1 − 1` points `R^+`.**
This is the Weierstrass preparation of Θ50.3 along the antipodal diagonal, with no series to prepare: the distinguished polynomial is `P` itself up to the unit, and the induction hypothesis `H_{n_1−2}(R) ≠ 0` says its constant term is nonzero.

**Θ51.3 Newton-polygon criterion** `[P]`. Let `v_r := v(a_r)`, `0 ≤ r ≤ 8`. At a displacement of depth `d`, `v(H(η)) = \min_r(v_r + rd)` whenever the minimum is attained once, and `H(η) = 0` forces the minimum to be attained at least twice, i.e. **`d` is a slope of the Newton polygon of `P`**. Since the admissible depths are the powers of two `4, 8, …, n/2`, a near-antipodal pair can kill the certificate only at a slope of `NP(P)` that is a power of two in that range, and Strassmann gives at most eight killing displacements per `(R^+, j)` over all depths together. This is Θ25.3's "ties between the heads of consecutive layers" and Θ43's tie condition in closed form: **the layers are the nine coefficients `a_r`, and a tie is a segment of the Newton polygon.**

**Θ51.4 The first coefficient and the derivation rule** `[P]`. At the merge `∂_η = i z_j∂_{y_l} − i y_j∂_{z_l}` on every moment (the displacement rotates `(y_l, z_l)` by a quarter turn, Θ43), and on elementary symmetric functions `∂_ηe_k(y)|_0 = i z_j\,e_{k−1}(R^+)`, `∂_ηe_k(z)|_0 = −i y_j\,ẽ_{k−1}(R^+)`. With `T_h'(0) = t_h^{+} + t_h^{−} = 2hσ_j/(h^2 − σ_j^2)`:
> **`a_1 = ∂_ηH|_0 = Σ_h ρ^{(jl)}(h)\Big[(i z_j∂_{y_l} − i y_j∂_{z_l})W_h + W_h(R)\,\dfrac{2hσ_j}{h^2 − σ_j^2}\Big]`,**
`∂_{y_l}W_h = (\sqrt2 + s'_hẽ_1)\big(s_h(e_2(R^+) + n_1 − 1) + \sqrt2e_1(R^+)\big) + s_h(s'_hα̃ + \sqrt2β̃)`, `∂_{z_l}W_h = (\sqrt2 + s_hê_1)\big(s'_h(ẽ_2(R^+) + n_1 − 1) + \sqrt2ẽ_1(R^+)\big) + s'_h(s_hα + \sqrt2β)`, all evaluated at the merge (`α = α_R − ce_1(R)`, `β = β_R − c`, `α̃ = α̃_R + cẽ_1(R)`, `β̃ = β̃_R + c`, `ê_1 = e_1(R)`, `ẽ_1 = ẽ_1(R)`, `c = c_j`). The second summand is the chord term of Θ48.3 in the pair frame; the first is the rotation derivative `D_σ` of Θ37 acting through the displaced point.

**Θ51.5 What the induction has to show in this form** `[D]`. The coefficients `a_r` are hole sums over the `n_1 − 2` holonomies of `R` with weights that are explicit polynomials in the hole coordinates of `σ_j` and the moments of `R^+`; their term-by-term valuations undercount, because every hole sum of a Laurent polynomial in `h` carries the hole-square cancellation (`Σ_hh^f = 4·[4 | f]·(−1)^{f/4}`, and `v(H) ≥ 4n − 4n_1` from integrality of `G''`). The statement to prove is that the true Newton polygon of `P` has no segment of slope a power of two in `[4, n/2]` at which the torsion displacement is a root — the two ends are known: `a_0 = H_{n_1−2}(R)` (induction) and `a_8` the facet form (Θ48.2). The next computation is the exact valuation law of the `a_r` after the hole-square cancellation, which is the content law (Θ26) applied to each coefficient. **The prize is not proved.**

---

## Θ52. Deep-pair rigidity: every coefficient of the transverse polynomial is divisible by nearly `2^4`, so a pair can kill the certificate only if its depth is at most the merged certificate's valuation plus a constant depending on `n_1` alone, and deeper pairs obey exact merge additivity `[P]` (2026-10-05; general, no cases)

**Θ52.1 Interpolation at torsion displacements** `[P]`. Fix `R^+ = R ∪ \{j\}` admissible with `n_1 − 1` points and horizon `n ≥ 8n_1 + 72`. The displaced point `σ_l = −σ_jζ^{4o}`, `o` odd, has `k_l = k_j + n + 4o ≡ 1 \pmod 4` and displacement `η = ζ^{4o} − 1`, `v(η) = 4`; it is admissible iff `4o ≢ k_m − k_j \pmod n` for all `m ∈ R^+`, which excludes at most one `o` per residue class mod `n/4`. So among any `n_1 + 8` consecutive odd `o` at least nine are admissible, spanning a window of length `≤ 2(n_1 + 8) < n/4`. For two such nodes `v(η_s − η_{s'}) = v(ζ^{4o_s} − ζ^{4o_{s'}}) = 4·2^{v_2(o_s − o_{s'})} ≤ 8(n_1 + 8)`. Since `P(η) = Σ_{r=0}^{8}a_rη^r` (Θ51.2) has degree `≤ 8`, Lagrange interpolation through nine admissible nodes gives `a_r = Σ_sP(η_s)ℓ_{s,r}` with `v(ℓ_{s,r}) ≥ −Σ_{s'≠s}v(η_s − η_{s'}) ≥ −C_0`, `C_0 := 64(n_1 + 8)`. At each node the configuration is admissible, `P(η_s)` is a unit times `H(η_s)`, and `H = −8i^{−n_1}Φ/∏c_i` with `Φ = 2G''`, `G'' ∈ ℤ[ζ]` (main draft), so `v(H(η_s)) ≥ 4n − 4n_1`. Hence
> **`v(a_r) ≥ 4n − 4n_1 − C_0` for every `0 ≤ r ≤ 8`, `C_0 = 64(n_1 + 8)`, uniformly in the horizon and in the configuration.**
The hole-square cancellation that Θ51.5 could not see term by term is thus present in every coefficient: the Newton polygon of `P` lies in the band above `4n − 4n_1 − C_0`, while its constant term sits at `v(a_0) = v(H_{n_1−2}(R)) = v(G''_{n_1−2}(R)) + 4n − 4n_1 + 8`.

**Θ52.2 Deep-pair rigidity** `[P]`. If the pair `(j, l)` of depth `d` kills `Φ_{n_1}`, then by Θ51.3 some `r ≥ 1` has `v(a_r) + rd ≤ v(a_0)`, so `d ≤ rd ≤ v(a_0) − v(a_r) ≤ v(G''_{n_1−2}(R)) + 8 + C_0`:
> **Theorem.** *For every odd `n_1 ≥ 7`, every horizon `n ≥ 8n_1 + 72`, every admissible configuration and every pair `(j, l)` of depth `d = 2^{v_2(k_j − k_l)}`: if `d > v(G''_{n_1−2}(R)) + C(n_1)`, `C(n_1) := 64n_1 + 520`, then `Φ_{n_1} ≠ 0`, and moreover `v(G''_{n_1}) = v(G''_{n_1−2}(R)) + 8` exactly.*
The second clause is the unique-minimum case of Θ51.3 (`a_0` alone attains the minimum), i.e. Θ26's merge additivity `v = 8 + v(\text{rest})` extended from the exact antipode to every pair deeper than the merged valuation plus `C(n_1)`. No census, no `2`-adic expansion of the coefficients, no case split: the only inputs are the degree bound of Θ51.2, the integrality of `G''`, and the existence of nine admissible nodes.

**Θ52.3 Reading** `[D]`. (i) The theorem is the Łojasiewicz form (Ł) of Θ38 in its inductive shape: a kill needs a collision no deeper than what the smaller certificate already carries, so collision depths can only accumulate, never jump. In particular, if `R` is relation-free (`v(G''_{n_1−2}(R)) = m^*(R) < n/2`, Θ26), every pair of depth `> m^*(R) + C(n_1)` is safe. (ii) The constant is crude; choosing nodes at several depths or using the explicit `a_1` of Θ51.4 will lower it, but the shape "killing depth ≤ merged valuation + constant independent of `n`" is the content, and it is uniform in `n` because the degree bound `8` and the integrality bound `4n − 4n_1` both are. (iii) Quarter-turn couples (`d = n/2`) are not covered when `v(G''_{n_1−2}(R)) ≥ n/2 − C(n_1)`, i.e. when the rest already has content `s_ε ≥ 1` (Θ36: then `v ≥ n`); for those the couple chord law (Θ26.5, Θ40–41) is the tool. (iv) What remains for near-antipodal pairs is therefore the finite window `4 ≤ d ≤ v(G''_{n_1−2}(R)) + C(n_1)`, where the Newton polygon of `P` can have a segment of slope `d`; the exact valuations of `a_1, …, a_8` in that window are the next computation. **The prize is not proved.**

---

## Θ53. The mantissa law: for a relation-free configuration the valuation is, to within a factor two, the largest two-power modulus at which the shadow's residues pair up; hence depth coherence — a pair can kill only if its depth is at most twice the generalized collision depth of the rest plus `C(n_1)` `[P]` (2026-10-05; general, no cases)

**Θ53.1 Setting (Θ26, Θ36).** For a relation-free configuration `v(G'') = m^* = \min\{m : \#\{α ∈ S : m ⪯ r_α\} \text{ odd}\}`, where `S := \{α : G''_α ≢ 0 \bmod (1+i)\}` is the support of the shadow (Θ33/Θ36, `G'' ≡ iS \bmod 2`), `r_α := α·k \bmod n/2 ∈ [0, n/2)` the fold residues (distinct on `S` by relation-freeness), and `m ⪯ r` is Lucas' digit containment (`\binom{r}{m}` odd).

**Θ53.2 Lemma (pairing)** `[P]`. For `B ≥ 0`: `\#\{α ∈ S : m ⪯ r_α\}` is even for every `m < 2^B` **iff** every residue class modulo `2^B` contains an even number of the `r_α`. *Proof.* For `m < 2^B`, `m ⪯ r_α ⟺ m ⪯ (r_α \bmod 2^B)`, so `f(m) := \#\{α : m ⪯ r_α\} \bmod 2 = Σ_{c ∈ \{0,1\}^B}μ_c[m ⪯ c]` with `μ_c` the multiplicity of the class `c`: the zeta transform over the Boolean lattice `\{0,1\}^B` of `μ \bmod 2`, which is unitriangular, hence `f ≡ 0` on `[0, 2^B)` iff `μ ≡ 0 \bmod 2`. ∎

**Θ53.3 The mantissa law** `[P]`. Let `B^*` be the largest `B` for which the residues of `S` pair up modulo `2^B` (`B^* = −∞` iff `|S|` is odd). Then
> **`|S|` odd ⟹ `m^* = 0`;  `|S|` even ⟹ `2^{B^*} ≤ m^* < 2^{B^*+1}`.**
Since pairing modulo `2^B` with distinct residues needs, for each `α ∈ S`, a partner `α' ≠ α` with `(α − α')·k ≡ 0 \bmod 2^B`, the pairing modulus is bounded by the **generalized collision depth of the shadow**
> **`D_S(k) := \max_{γ ∈ (S − S)∖\{0\}} 2^{v_2(γ·k)}`  (capped at `n/2`),  and  `v(G'') = m^* < 2\,D_S(k)`** for every relation-free configuration.
`D_S` is a maximum over the finite difference set of the shadow's support, which depends on `n_1` only: pair relations `γ = ±(e_j − e_l)` (when they occur in `S − S`) give the pair depths `d_{jl}`, and the other `γ` give the linked and root relations of Θ29's property S at the sub-horizon `2^{v_2(γ·k)}`. Large relation-free valuation is thus **exactly** the Galois lane's "Lucas resonance": the shadow residues pairing modulo a large two-power, i.e. a relation of the exponent lattice at a lower horizon. (The parity of `|S_{n_1}|` is a single integer fixed by `n_1`; at `n_1 = 5` it must be even, since `v(G''_5) = P + 20 > 0` always.)

**Θ53.4 Depth coherence** `[P]` (Θ52.2 + Θ53.3). For odd `n_1 ≥ 7`, `n ≥ 8n_1 + 72`, and a pair `(j, l)` of depth `d` whose rest `R` is relation-free:
> **if `d ≥ 2\,D_S(R) + C(n_1)` then `Φ_{n_1} ≠ 0` and `v(G''_{n_1}) = v(G''_{n_1−2}(R)) + 8`.**
If `R` is not relation-free then `v(G''_{n_1−2}(R)) ≥ n` (Θ36, content never one) and `R` carries a relation of the full lattice, i.e. a generalized collision of depth `≥ n/2`. In both cases: **a collision can kill the certificate only when the rest already carries a generalized collision of comparable depth.** Depths cannot jump; the killing configurations, if any, are depth-coherent across all their relations. This is the Łojasiewicz form (Ł) in its sharpest general shape so far, with every constant independent of the horizon.

**Θ53.5 What remains in this frame** `[D]`. (i) The finite window `4 ≤ d < 2D_S(R) + C(n_1)` for near-antipodal pairs with relation-free rest, where the Newton polygon of `P` (Θ51) can have a segment of slope `d`; (ii) pairs whose rest has content, where the couple chord law and the digit ladder (Θ26.5, Θ37, Θ40–41) apply; (iii) the parity of `|S_{n_1}|`, a computable invariant of the shadow of Θ33 which, when odd, makes every relation-free certificate a unit. **The prize is not proved.**

---

## Θ54. The shadow in pair-difference form: `T = D_σ(u·w)` with `u = e_1p + 1` and `w = e_3p + e_2` both sums over pair differences; the shadow vanishes identically on the diagonal, its order is at least `4d_{\min} + 2`, and every relation-free certificate has `v ≥ 4n_1 + 4d_{\min} + 2` `[P]` (2026-10-05; general, no cases)

**Θ54.0 Setting.** Over `𝔽_2`, `s := 1 + t`, `σ_i = t^{k_i}`, `k_i` odd; `\operatorname{ord} := \operatorname{ord}_{t=1}`. Exact orders: `\operatorname{ord}\,y_i = 2`, `\operatorname{ord}(σ_a + σ_b) = d_{ab}`, `\operatorname{ord}(y_a + y_b) = d_{ab} + 2` (`y_a + y_b = t^{−k_a−k_b}(t^{k_a} + t^{k_b})(t^{k_a+k_b} + 1)` and `k_a + k_b ≡ 2 \bmod 4`), `\operatorname{ord}(σ_i^4 + 1) = 4`; `d_{\min} := \min_{a<b}d_{ab} ≥ 4`. By Θ33.2, `T = D_σ\big[(e_3p + e_2)(e_1p + 1)\big]`, `D_σ = Σ_iσ_i∂_{y_i}`, `p = Σ_i1/y_i`, and over `𝔽_2` the derivation kills squares.

**Θ54.1 The two factors are sums over pair differences** `[P]`. With `n_1` odd:
> **`u := e_1p + 1 = Σ_{i≠l}\frac{y_i}{y_l} = Σ_{a<b}\dfrac{(y_a + y_b)^2}{y_ay_b}`,**  **`w := e_3p + e_2 = Σ_ie_3^{(i)}/y_i = Σ_{|Q|=4}e_4(Q)\,p_Q^2`,  `p_Q := Σ_{i∈Q}1/y_i = \dfrac{y_a + y_b}{y_ay_b} + \dfrac{y_c + y_d}{y_cy_d}`** (`Q = \{a,b,c,d\}`, any of its three pairings).
(`e_1p = n_1 + Σ_{i≠l}y_i/y_l` and `n_1 + 1 ≡ 0`; `e_3/y_i = e_3^{(i)}/y_i + e_2^{(i)}` with `Σ_ie_2^{(i)} = (n_1 − 2)e_2 ≡ e_2`; grouping `Σ_ie_3^{(i)}/y_i` by `4`-subsets gives `e_4(Q)Σ_{i∈Q}y_i^{−2} = e_4(Q)p_Q^2` by Frobenius.) Both vanish on the diagonal `y_1 = ⋯ = y_{n_1}`, so **`T_{\text{diag}} ≡ 0`**: the shadow carries no diagonal term, and the relation-free valuation is entirely a function of the pair differences. (Directly: on the diagonal `e_3p + e_2 = (\binom{n_1}{3} + \binom{n_1}{2})y^2 = 0` since both binomials are odd iff `n_1 ≡ 3 \bmod 4`, and `e_1p + 1 = n_1 + 1 = 0`.)

**Θ54.2 The derivatives** `[P]`. `T = w·D_σu + u·D_σw` with
> **`D_σu = Σ_{a<b}\dfrac{(y_a + y_b)^2(σ_a + σ_b)^2}{σ_aσ_b\,y_a^2y_b^2}`**  (from `σ_ay_b + σ_by_a = σ_a/σ_b + σ_b/σ_a = (σ_a + σ_b)^2/σ_aσ_b`),  **`D_σw = Σ_{|Q|=4}p_Q^2\,Σ_{i∈Q}σ_i\,e_3(Q∖i)`**  (Frobenius kills `D_σp_Q^2`).
Orders, term by term: `(y_a+y_b)^2/(y_ay_b)` has order `2d_{ab}`; `e_4(Q)p_Q^2` has order `≥ 2\min(d_{ab}, d_{cd}) + 4`; the `(a,b)`-term of `D_σu` has order `4d_{ab} − 4`; the `Q`-term of `D_σw` has order `≥ 2\min(d_{ab}, d_{cd}) + 2`. Hence `\operatorname{ord}u ≥ 2d_{\min}`, `\operatorname{ord}w ≥ 2d_{\min} + 4`, `\operatorname{ord}D_σu ≥ 4d_{\min} − 4`, `\operatorname{ord}D_σw ≥ 2d_{\min} + 2`, and
> **`\operatorname{ord}_{t=1}T(t^{k}) ≥ \min(6d_{\min},\,4d_{\min} + 2) = 4d_{\min} + 2 ≥ 18`** for every admissible configuration.

**Θ54.3 Consequences** `[P]`. (i) By Θ33.3(i), for every configuration with trivial small lattice **`v(G''_{n_1}) ≥ 4n_1 + 4d_{\min} + 2`**: the relation-free valuation grows with the shallowest pair, four times its depth, uniformly in `n` and `n_1`. (Five points: `v = P + 20 ≥ 10d_{\min} + 20`, consistent.) (ii) `|S_{n_1}|` is even for every `n_1` (the shadow has positive order at `t = 1`, so its coefficient sum vanishes), and by the mantissa law Θ53.3 the shadow's fold residues pair up modulo every `2^B ≤ 4n_1 + 4d_{\min} + 2`: this is the universal part of the Lucas resonance, forced by the pair-difference structure, not by the configuration. (iii) The leading orders are attained with unit leading coefficients (`1` for each pair term), so when the minimal-depth pair `(a,b)` is unique: `\operatorname{ord}u = 2d_{\min}`, `\operatorname{ord}D_σu = 4d_{\min} − 4` exactly, and the leading part of `w` at order `2d_{\min} + 4` has coefficient `\binom{n_1−2}{2} \bmod 2`, which is `1` iff `n_1 ≡ 1 \bmod 4`: the exact order of `T`, hence the exact relation-free valuation, depends on `n_1 \bmod 4` through this parity and on the second-shallowest depths through `D_σw` (whose `Q`-terms have leading coefficient `4 ≡ 0` at order `2d_{\min} + 2`, so `\operatorname{ord}D_σw ≥ 2d_{\min} + 3`, and `\operatorname{ord}(u·D_σw) ≥ 4d_{\min} + 3`).

**Θ54.4 Reading** `[D]`. The shadow is a derivation applied to a product of two pair-difference sums; the derivation `D_σ` is the rotation derivative of Θ37 and the Galois derivative of Θ38 seen mod `2`; and the pair differences are the chords of the configuration, so the relation-free valuation is a chord-energy count — the five-point distance law (Θ49.4) is the case where the product structure makes it exact. The next computation is the exact order of `u·D_σw` when the shallowest pair is unique, which gives the closed-form relation-free valuation to the first two depths. **The prize is not proved.**

---

## Θ55. The shadow as a quadratic form in the pair differences: `w = Σ_P u_P e_2(R_P)`, `T = Σ_P u_P^2 𝒞(R_P) + Σ_{P<P'} u_P u_{P'} B_{PP'}`, the midpoint variable, and the first cancellation `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ55.0 Notation.** Pairs `P = \{a, b\}`; `u_P := (y_a + y_b)^2/(y_ay_b)` (order `2d_P`), `c_P := (σ_a + σ_b)^2/(σ_aσ_b)` (order `2d_P`), `y_P := y_ay_b` (order `4`), `R_P` the complement of `P` (`n_1 − 2` points), `𝒞(S) := Σ_{P ⊂ S}c_P` the **chord energy** of a set, `e_2(S) = s^4E_2(S)` with `E_2(S)(1) = \binom{|S|}{2} \bmod 2`. Everything over `𝔽_2`, orders at `t = 1`.

**Θ55.1 Both factors are pair sums** `[P]`. `u = Σ_Pu_P` (Θ54.1) and
> **`w = e_3p + e_2 = Σ_P u_P\,e_2(R_P)`:**
expanding `Σ_Pu_Pe_2(R_P)` gives each `4`-subset `Q` once per pairing of `Q`, i.e. three times, and `3 ≡ 1`, so it equals `Σ_Qe_4(Q)p_Q^2 = w`. Also `D_σu_P = u_P\,c_P/y_P` and, for any set `S` of odd size, `D_σe_2(S) = P_1(S)P_{−1}(S) + 1 = 𝒞(S)` (the pair correlation `λ_1μ_1 − 1` of §8.7/Θ13/Θ25.3, now as a chord energy).

**Θ55.2 The quadratic form** `[P]`. `T = D_σ(uw)` with `uw = Σ_{P,P'}u_Pu_{P'}e_2(R_{P'})` gives, since `D_σ(u_P^2) = 0`,
> **`T = Σ_P u_P^2\,𝒞(R_P) + Σ_{P<P'} u_Pu_{P'}\,B_{PP'}`,  `B_{PP'} := 𝒞(R_P) + 𝒞(R_{P'}) + \big(e_2(R_P) + e_2(R_{P'})\big)\Big(\dfrac{c_P}{y_P} + \dfrac{c_{P'}}{y_{P'}}\Big)`.**
The shadow is a quadratic form in the pair differences `u_P`; its diagonal coefficients are the chord energies of the complements, and its off-diagonal coefficients are the chord energies plus a moment term whose leading coefficients cancel (`\binom{n_1−2}{2} + \binom{n_1−2}{2} = 0`), so `e_2(R_P) + e_2(R_{P'}) = O(s^5)`.

**Θ55.3 The midpoint variable** `[P]`. `y_a + y_b = (σ_a + σ_b)(σ_aσ_b + 1)/(σ_aσ_b)` and `y_ay_b = (σ_a + 1)^2(σ_b + 1)^2/(σ_aσ_b)` give
> **`u_P = c_P\,θ_P^2`,  `θ_P := \dfrac{σ_aσ_b + 1}{(σ_a + 1)(σ_b + 1)} = \dfrac{1}{1 + ξ_P}`,  `ξ_P := \dfrac{σ_a + σ_b}{σ_aσ_b + 1}`,  `\operatorname{ord}\,ξ_P = d_P − 2`.**
`σ_aσ_b` is the square of the pair's midpoint on the circle, so `θ_P` is a unit (`→ 1`) that records the pair's **midpoint** relative to the base point; the pair differences `u_P` and the chord energies `c_P` differ exactly by the square of this midpoint unit.

**Θ55.4 The first cancellation and the improved bound** `[P]`. Let the shallowest pair `P_0` (depth `d`) be unique and let `d' ≥ 2d` be the next depth. Orders in Θ55.2: the diagonal term of `P_0` is `4d + \operatorname{ord}𝒞(R_{P_0}) ≥ 4d + 2d_R` (`d_R` the shallowest depth inside `R_{P_0}`); the off-diagonal terms `\{P_0, P'\}` with `P' ∩ P_0 = ∅` are `4d + 2d_{P'}` exactly with leading coefficient `1` (`B_{P_0P'} = c_{P_0} + O(s^{2d+1})`); those with `P' ∩ P_0 ≠ ∅` are `≥ 4d + 2d_{P'} + 1`; all other terms are `≥ 4d' + 2d > 4d + 2d'`. At order `4d + 2d'` the only contributions are the diagonal term of `P_0` and the disjoint off-diagonals, each with coefficient `μ_R := \#\{\text{shallowest pairs inside } R_{P_0}\} \bmod 2` (when `d_R = d'`) — **they cancel**: `μ_R + μ_R = 0`. Hence
> **`\operatorname{ord}_{t=1}T ≥ 4d + 2d' + 1`,  and for relation-free configurations with a unique shallowest pair `v(G''_{n_1}) ≥ 4n_1 + 4d + 2d' + 1 ≥ 4n_1 + 8d + 1`.**
Structurally, the diagonal and the disjoint off-diagonal terms combine to `u_{P_0}\big[u_{P_0}𝒞(R_{P_0}) + c_{P_0}u(R_{P_0})\big] = u_{P_0}c_{P_0}Σ_{P' ⊂ R_{P_0}}c_{P'}\,(θ_{P_0} + θ_{P'})^2` by Θ55.3, where `u(S) = Σ_{P'⊂S}u_{P'} = e_1(S)p(S) + 1` is the `u`-invariant of the rest: **after the chord energies cancel, what survives is the squared midpoint difference `(θ_{P_0} + θ_{P'})^2`, of order `2d − 4`**, i.e. the `2`-adic distance between the midpoints of the two shallowest pairs. So the relation-free valuation sees the chords first and the midpoints second.

**Θ55.5 What is next in this frame** `[D]`. The order after the cancellation is a competition between the midpoint term (order `6d + 2d_R − 4`) and the corrections to `B_{P_0P'}` at relative order `s^1` and beyond (the moment term is `O(s^{2d+4})` after the further cancellation of the `s^1`, `s^2`, `s^3` coefficients of `E_2`, since every `Y_i = (1+s)^{−1}(1 + O(s^4))`), which depend on the depths of the points relative to the base and must recombine into base-free pair and midpoint data. Settling it is one more order of the same expansion; the base-free statement expected is `\operatorname{ord}T = 4d + 2d_R + 2\,\operatorname{ord}(ξ_{P_0} + ξ_{P'}) + \text{const}` in the generic case. No subcases are pursued here; the general objects are the quadratic form Θ55.2 and the midpoint units Θ55.3. **The prize is not proved.**

---

## Θ56. The general picture: one object (the quarter-folded configuration polynomial), one mechanism (the Galois derivative of a product, whose shadow is the position-weighted chord derivation), one statement (the ratio of the moment form to the Pell form never lies in the weight-2 line) `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ56.0 Scope correction** `[D]`. Θ55.4–55.5 descended into a regime ("unique shallowest pair", order-by-order corrections). They stand as illustrations, not as the program. The program is below; nothing in it is a case.

**Θ56.1 One statement** `[P]`. `τ` acts on `K = ℚ(ζ)` with weights `w ∈ ℤ/4` (`τ[x]_w = i^w[x]_w`, the quarter fold of Θ26 and the `ζ^w K_0`-decomposition of Θ49). With `ψ_0 := F/Q_1 = (n_1 − 1) + ψ`, `Φ = Q_1τQ_1(ψ_0 + τψ_0)` and
> **`ψ_0 + τψ_0 = 2[ψ_0]_0 + ε[ψ_0]_1 + \bar ε[ψ_0]_3`,  `ε = 1 + i`;  the weight-2 component is invisible.**
> **(Core₂) ⟺ `ψ_0 ∉ ζ^2K_0`:** the ratio of the moment form to the Pell form never lies in the `τ`-anti-invariant line.
This is the whole `2`-adic structure in one line: weight `0` is seen at scale `2` (`v = n`), weights `1, 3` at scale `ε` (`v = n/2`), weight `2` not at all. The content law `(n/2)s_ε + m^*`, the never-one content (Θ36), the invisibility of half-orbits, and the `(τ − 1)`-adic digit expansion (Θ38) are this decomposition read at the three scales. Equivalently, by Θ44, `M(u)` (the Möbius transform of the Pell unit) is never `(1 − n_1) + (\text{weight-2 element})`.

**Θ56.2 One object** `[P]`. Write the positions `σ_j = ζω_j`, `ω_j = q^{κ_j} ∈ K_0` (Θ49.0) and the **configuration polynomial** `P_ω(x) := ∏_j(h − ω_jx)`. In the transfer-matrix form (Θ49.2) the holonomy is `P_ω(C)/P_ω(−C)` with `C^4 = q`, and
> **`P_ω(C) = Σ_{k=0}^{n_1}(−1)^ke_k(ω)\,h^{n_1−k}C^k = Σ_{r=0}^{3}C^r\Big[Σ_{k ≡ r (4)}(−1)^ke_k(ω)h^{n_1−k}q^{(k−r)/4}\Big]`:**
the four weight components of the holonomy are the four **aliasing classes `k \bmod 4` of the elementary symmetric functions of the positions**. The moment prefactor `W_h` is built from `e_1, e_2, e_3` of `y` and `z`, which are the same symmetric functions. So the universal certificate is a fixed expression in the quarter-folded coefficient sequence `(e_k(ω))_{k \bmod 4}` of the configuration polynomial — "fold = aliasing" with nothing left implicit. Chords and midpoints (Θ54–55) are the two symmetric functions of a pair, `ω_a + ω_b` and `ω_aω_b`, as they enter `(h − ω_aC)(h − ω_bC) = h^2 − h(ω_a + ω_b)C + ω_aω_bC^2`; the Kummer tower is the statement that an antipodal pair gives a polynomial in `C^2` and a quarter orbit a polynomial in `C^4 = q`, i.e. a scalar (invisible).

**Θ56.3 One mechanism** `[P]`. `Φ = (1 − τ)(F·τQ_1)` is the Galois derivative of a product; modulo `ε`, `1 − τ` becomes the derivation `D_σ = Σ_iσ_i∂_{y_i}` and the product becomes `A·Q_T = e_{n_1}^2\,u\,w` (Θ33.2, Θ54–55), so the shadow is `D_σ(u w) = w\,D_σu + u\,D_σw`. Every expansion in this note is the Leibniz rule for this derivative in some coordinates: the law of scales (Θ25.3) in the hole coordinates, the Newton polygon of the transverse polynomial (Θ51) in a displacement, the quadratic form (Θ55.2) in the pair differences. The derivation is **position-weighted**: it differentiates along the chords (`∂_{y_i}`) with the positions (`σ_i`) as weights, which is why the certificate sees the chords first (the symmetric functions of differences) and the positions second (the midpoint units `θ_P`, Θ55.3). Its kernel contains the Frobenius squares, which is why every leading term that is a square cancels (Θ55.4) and the valuation is carried by the first non-square term — the same statement, one level up, as "the weight-2 component is invisible".

**Θ56.4 The general theorem to aim for** `[D]`. In this frame (Core₂) is: *the product `F·τQ_1` never lies in the kernel of `1 − τ` (the descended functions, `K_0`), and its shadow `AQ_T` never lies in the kernel of the position-weighted chord derivation to the order that the content law requires.* The proof mechanism matching the object is **the quarter fold of the configuration polynomial computed multiplicatively**: the `4 × 4` transfer product `∏_j(hI − ω_jC)(hI + ω_jC)^{−1}` is a polynomial in `C` over `K_0` whose four coefficients are universal expressions in the folded `e_k(ω)`; (Core₂) is a statement about those four coefficients together with the folded moments, uniform in `n_1`, and the induction on `n_1` is multiplication by one more factor — the peeling of Θ46, the merge rule `M_aM_{\bar a} = I`, and the deep-pair rigidity (Θ52) are its first three consequences. No depths, no orders, no regimes enter the statement; they enter only when one evaluates it at a torsion point, which is the last step, not the first. **The prize is not proved.**

---

## Θ57. The final evaluation at torsion points: `G'' = Q_1·τQ_1·[F/Q_1]_0` exactly, the `2`-adic Pell block expansion with blocks `n − 4` apart, the top blocks as the two forms `ũ = e_1p − 1` and `ŵ = e_3p − e_2`, and (Core₂) at a torsion point as the nonvanishing of a trace from `ℚ(ζ_n)` to `ℚ(ζ_{n/2})` `[P]` (2026-10-05; general, no cases)

**Θ57.0 Refinement of Θ56.1** `[P]`. `F/Q_1` is invariant under `τ^2` (`y ↦ −y` sends `a ↦ a`, `b ↦ −b`, `Q_1 ↦ −Q_1`, `Q_2 ↦ −Q_2`, `F ↦ −F`), so `ψ_0 = F/Q_1 ∈ K_1 := ℚ(ζ_n) = K^{τ^2}` and its odd-weight components vanish identically. Θ56.1 therefore sharpens to
> **`Φ = 2\,Q_1\,τQ_1\,[ψ_0]_0`,  `G'' = Q_1\,τQ_1\,[F/Q_1]_0`,  `[x]_0 = \tfrac12\mathrm{Tr}_{K_1/K_0}(x)` for `x ∈ K_1`,**
and **(Core₂) ⟺ `\mathrm{Tr}_{K_1/K_0}(F/Q_1) ≠ 0`**: the ratio of the moment form to the Pell form, which lives one level down the squaring tower, has nonzero trace to the next level. Consequently `v(G'') = 2v(Q_1) + v([ψ_0]_0)` with `v([ψ_0]_0) ∈ 4ℤ`: the content law's two scales are `v(Q_1)` and the `K_0`-valuation of the trace.

**Θ57.1 The `2`-adic Pell block expansion** `[P]`. From `a = Σ_je_{2j}2^{(n_1−1)/2−j}`, `b = −Σ_je_{2j+1}2^{(n_1−1)/2−j}`:
> **`Q_1 = Σ_{j≥0}2^jQ^{(j)}`, `Q^{(j)} = e_1e_{n_1−1−2j} − e_{n_1−2j}`;  `F = Σ_{j≥0}2^jF^{(j)}`, `F^{(j)} = αe_{n_1−1−2j} − βe_{n_1−2j}`** (`Q^{(0)} = Q_T`, `Q^{(1)} = Q'`, `F^{(0)} = A + (n_1−1)Q_T` of Θ37).
At a torsion point `v(y_i) = 2`, so `v(e_m) ≥ 2m`, `v(2^jQ^{(j)}) ≥ 2n_1 + j(n − 4)`, `v(2^jF^{(j)}) ≥ 2n_1 + 4 + j(n − 4)`: **the blocks are `n − 4` apart**, and `Q_1 = Q_T + O(π^{2n_1+n−4})`, `F = F^{(0)} + O(π^{2n_1+n})`.

**Θ57.2 The top blocks are two explicit forms** `[P]`. `Q_T = e_{n_1}\,ũ`, `A = e_{n_1}\,ŵ`, `F^{(0)} = e_{n_1}(ŵ + (n_1−1)ũ)` with
> **`ũ := e_1p − 1 = (n_1^2 − 1) + Σ_{a<b}\dfrac{(y_a − y_b)^2}{y_ay_b}`,  `ŵ := e_3p − e_2 = Σ_{|Q|=4}e_4(Q)\,p_Q^2 − (n_1 − 3)^2e_2`,  `p_Q = Σ_{i∈Q}y_i^{−1}`,**
(`e_1p = n_1 + Σ_{i≠l}y_i/y_l`; `e_3/y_i = e_3^{(i)}/y_i + e_2^{(i)}`, `Σ_ie_2^{(i)} = (n_1−2)e_2`, `Σ_ie_3^{(i)}/y_i = Σ_Qe_4(Q)Σ_{i∈Q}y_i^{−2}`, `Σ_{i∈Q}y_i^{−2} = p_Q^2 − 2e_2(y_Q^{−1})`, `Σ_Qe_4(Q)e_2(y_Q^{−1}) = \binom{n_1−2}{2}e_2`). These are the integral lifts of `u` and `w` of Θ54–55. Their values on the diagonal `y_i = y` are `n_1^2 − 1` and `y^2[16\binom{n_1}{4} − (n_1−3)^2\binom{n_1}{2}]`, both `≡ 0 \pmod 8` for every odd `n_1`: **modulo `8` both top forms are difference forms**, and `8 = O(π^{3n})` is invisible at every scale that decides the core.

**Θ57.3 The Pell form's valuation at a torsion point** `[P]`. `v(Q_1) = v(Q_T) = 2n_1 + v(ũ)` whenever `v(ũ) < n − 4`, and `v(ũ) = \operatorname{ord}_{t=1}u(t^k)` whenever that order is `< n − 2n_1` (the first-odd-digit rule of Θ50.2 applied to `Q_T ∈ ℤ[ζ]`, whose reduction mod `2` is `e_{n_1}u`). With Θ54.2: **`v(Q_1) ≥ 2n_1 + 2d_{\min}`**, the Pell form carries the deep-hole content `2n_1` plus the chord energy of the shallowest pair.

**Θ57.4 (Core₂) at a torsion point** `[P]`. `F/Q_1 = (n_1 − 1) + ŵ/ũ + E`, `v(E) ≥ n − 4 + \min(v(ŵ), v(ũ)) − 2v(ũ)`. Hence, writing `\mathrm{Tr} = \mathrm{Tr}_{K_1/K_0}`,
> **`\mathrm{Tr}(F/Q_1) = 2(n_1 − 1) + \mathrm{Tr}\Big(\dfrac{e_3p − e_2}{e_1p − 1}\Big) + \mathrm{Tr}(E)`,**
and `2(n_1−1)` has valuation `≥ n`. So whenever `v(\mathrm{Tr}(ŵ/ũ)) < \min(n, v(E))` — the regime of the content law's first branch — **(Core₂) holds with `v(G'') = 4n_1 + 2v(ũ) + v(\mathrm{Tr}(ŵ/ũ)) − n`**, and the statement to prove at a torsion point is the nonvanishing of the trace of the single rational function `(e_3p − e_2)/(e_1p − 1)` of the configuration, with no Pell structure left: the Möbius transform of the Pell unit (Θ44) has collapsed to its top block. Comparing with Θ33.3(i) in the relation-free case gives the bridge to the shadow: **`\operatorname{ord}_{t=1}T = 2\,\operatorname{ord}u + v\big([ŵ/ũ]_0\big)`**, i.e. the shadow derivation `D_σ(uw)` computes the `K_0`-valuation of the weight-0 component of the top-block ratio.

**Θ57.5 Reading** `[D]`. The torsion-point evaluation of the general object (Θ56) is now a three-term formula, `v(G'') = 2v(Q_1) + v([F/Q_1]_0)`, in which `v(Q_1)` is a chord energy (Θ57.3) and `[F/Q_1]_0` is the trace of the top-block ratio one level down the squaring tower. Depths enter exactly where Θ56.4 said: in `v(ũ)` and in the trace. The remaining content of (Core₂) is the single statement `\mathrm{Tr}_{K_1/K_0}\big((e_3p − e_2)/(e_1p − 1)\big) ≠ −2(n_1 − 1) − \mathrm{Tr}(E)`, and in the first branch of the content law simply `\mathrm{Tr}_{K_1/K_0}(ŵ/ũ) ≠ 0` to the stated order. **The prize is not proved.**

---

## Θ58. Brainstorm: a tiling proof — the eight zeros of the one-point certificate tiled on the ultrametric tree, the Graeffe descent of the norm to the hole `i`, and the domino obstruction `[P]`/`[D]`/`[C]` (2026-10-05; general, no cases)

**Θ58.1 The norm is a Graeffe iterate at `i`** `[P]`. Let `F^{(0)}(t) := Φ(t^{k_1}, …, t^{k_{n_1}}) ∈ ℤ[i][t^{±1}]` and `F^{(j+1)}(t^2) := F^{(j)}(t)F^{(j)}(−t)` (Graeffe root-squaring: `F = E(t^2) + tO(t^2) ↦ E^2 − tO^2`). Over `ℚ(i)` the conjugates of `ζ_{2n}` are `ζ^m`, `m ≡ 1 \pmod 4`, closed under `ζ ↦ −ζ`, and pairing them squares the order, so
> **`N_{K/ℚ(i)}(Φ) = F^{(M−1)}(i)`,  `n = 2^M`,  and  `v_{1+i}\big(F^{(M−1)}(i)\big) = v_π(Φ)`.**
(Core₂) ⟺ the `(M−1)`-fold Graeffe iterate of the one-variable restriction of the certificate does not vanish at the hole `i`. Three earlier pictures are one Graeffe step each: the Pell norm `b^2 − 2a^2 = E(2)^2 − 2O(2)^2 = ∏c_i` is the step evaluated at `(\sqrt2)^2`, the Kummer tower `B_{σ^2}(z^2) = ±B_σ(z)B_σ(−z)` (Θ30) is the step on the chord polynomial, and the fold is the step on exponents (mod `2`, Graeffe is Frobenius, `F(t)F(−t) ≡ F(t)^2 = F(t^2)`, which is why the shadow sees only the fold). This is the Beukers–Smyth descent for cyclotomic points, specialised to `2`-power order, where it terminates at the hole instead of at `±1`.

**Θ58.2 Eight zeros per moving point, and the five-point tiling** `[P]`. For fixed `n_1 − 1` points, `σ^2(σ^4 + 1)H(σ)` is a polynomial of degree `≤ 8` (Θ46–47), so the one-point certificate has at most eight zeros in `\bar{ℚ}_2`, and `v(H(σ))` on the admissible torsion points is `Σ_{\text{zeros}}v(σ − z) + \text{const}`. Call a zero **invisible** if `v(σ − z)` is the same for every admissible `σ`: zeros that are non-units, zeros in the residue class of an odd-order root of unity (the odd-cyclotomic curves of Θ35), zeros in the even-exponent or class-`3` subtrees (`v(ζ^k − ζ^{m}) = 1` resp. `2` for all `k ≡ 1 \bmod 4`), and zeros within `v ≥ 2` of a hole or an axis point `μ_8`. A zero is **visible** iff it lies in the class-`1` subtree at depth `≥ 4`, i.e. within an admissible depth of some torsion point of the configuration's own class. A kill is a visible zero sitting exactly on an admissible leaf. At five points, `G_5 = 2∏_{l}(σ + σ_l)·𝒮` with `v(𝒮)` constant on admissible points (Θ49.4): **four zeros exactly at the antipodes of the fixed points (visible, inadmissible) and four invisible zeros** — the five-point theorem is a complete zero tiling. For `n_1 ≥ 7` merge invariance removes the antipodal zeros (`H(−σ_j) = H_{n_1−2} ≠ 0`) and Θ52 bounds the depth of any visible zero near `−σ_j` by `v(G''_{n_1−2}) + C(n_1)`; the number of zeros in each ball around an antipode is read off the Newton polygon of the transverse polynomial (Θ51), and the eight are conserved under merges (the one-point certificate varies continuously with the fixed points and equals the smaller one at a merge).

**Θ58.3 The tiling program** `[D]`. *Induction on zeros rather than on valuations.* Hypothesis at `n_1 − 2` points: the eight zeros of the one-point certificate are tiled into invisible zeros and visible zeros whose depths from the antipodes are explicit linear forms in the configuration's depths (the five-point law `v = P + 20` is the base: the depths of the antipodal zeros are `∞`). Step: adding a near-antipodal pair of depth `d` moves each zero by an amount computed from the displacement series; an invisible zero stays invisible if it moves by less than its margin; a visible zero near `−σ_j` sits at depth `v(Δ_j) = v(H_{n_1}(−σ_j)) − v(∂_σH_{n_1−2}(−σ_j))`, and `H_{n_1}(−σ_j)` is itself a merged certificate (the pair `(σ_j, σ)` is antipodal there), so **the depths of the visible zeros are signed sums of the configuration's depths plus constants**. A kill needs such a sum to be a power of two in `[4, n/2]` — a binary partition identity among the depths — and then, at every further order of the displacement series, another one. The tiling proof would be: the visible zeros' addresses, read from the Newton polygons at all `n_1 − 1` antipodes, must satisfy the ultrametric triangle inequalities of the tree simultaneously with a torsion address, and the binary partition identities this requires are incompatible with admissibility. Depth coherence (Θ53.4) is the first of these incompatibilities; the program is to derive the rest from the same zero bookkeeping.

**Θ58.4 The domino obstruction** `[C]`. Over `ℤ`, the relations among `2n`-th roots of unity are generated by the antipodal relations `ζ^a + ζ^{a+n} = 0`, and for a vanishing sum with nonnegative coefficients the minimal vanishing sums of `2`-power order are exactly antipodal pairs (Lam–Leung). So if some representative of the certificate at a torsion point were a sum of roots of unity with nonnegative coefficients, vanishing would force its exponent multiset to be tiled by antipodal dominoes, which the admissibility of the configuration would contradict. The certificate's natural representations are signed; the conjecture is that a positive representation exists after the Graeffe descent of Θ58.1 (root-squaring makes negative real parts positive), which would turn (Core₂) into a domino-tiling impossibility. Not pursued beyond the statement.

**Θ58.5 Status** `[D]`. The architecture of a tiling proof is visible: zeros instead of valuations, the tree instead of the Newton polygon, the Graeffe descent instead of the content law, and the five-point theorem as a complete tiling. Its execution — the bookkeeping of the eight zeros under adding one pair — is not done. **The prize is not proved.**

---

## Θ59. Two continuations: the certificate at an unramified prime (Frobenius = quarter turn; the finite-field equivalence), and the first-order displacement law for the eight zeros, with its value at the five-point base `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ59.1 Frobenius is the quarter turn** `[P]`. For an odd prime `p ≡ 1 + n/2 \pmod{2n}` (`n ≥ 16`): `p ≡ 1 \pmod{n/2}` so `p` splits completely in `K_0 = ℚ(ζ_{n/2})`, and `p` has order `4` modulo `2n`, so a prime `𝔭` of `K` above `p` has residue field `𝔽_{p^4} = 𝔽_p(ζ̄)`, `ζ̄^4 = q̄`, with Frobenius `x ↦ x^p` acting as `ζ̄ ↦ ζ̄^{1+n/2} = īζ̄`, i.e. **`\mathrm{Frob}_𝔭 = τ`**. Reduction is `τ`-equivariant, so for `X` integral at `𝔭`: `\overline{\mathrm{Tr}_{K/K_0}X} = \mathrm{Tr}_{𝔽_{p^4}/𝔽_p}\bar X`, and
> **`\bar H = \mathrm{Tr}_{𝔽_{p^4}/𝔽_p}\big(\bar W_{h}\,\bar P(ζ̄)/\bar P(−ζ̄)\big)`,  `\bar P(x) = ∏_j(\bar h − \bar ω_jx) ∈ 𝔽_p[x]`,**
the four-hole law as a finite-field trace, with `N_{𝔽_{p^4}/𝔽_p}\bar P(−ζ̄) = −∏_j\bar σ_j^2\bar c_j` (the deep-hole content). Computing the trace by coordinates in `𝔽_p[x]/(x^4 − q̄)` reproduces the fold exactly; **no closed form appears that is not already the characteristic-zero one**, because the reduction is a ring map. This is fenced at the unramified place.

**Θ59.2 The finite-field equivalence** `[P]`. For `p ≡ 1 \pmod{2n}` all of `μ_{2n}` lies in `𝔽_p` and `N_{K/ℚ(i)}(Φ(k)) ≡ ∏_{m ≡ 1 (4)}\bar Φ_p(mk) \pmod{𝔮}` for a Gaussian prime `𝔮` above `p`, the product running over the dilations of the configuration, which are exactly the admissible configurations in its Galois orbit. Since a nonzero Gaussian integer has finitely many prime factors,
> **(Core₂) at horizon `n` ⟺ for one (equivalently every) sufficiently large `p ≡ 1 \pmod{2n}`, the polynomial `\bar Φ_{n_1} ∈ 𝔽_p[σ^{±1}]` has no zero at any admissible configuration of `2n`-th roots of unity in `𝔽_p`.**
So the core is equivalent to a statement about one finite field, where the residue field is large and the Frobenius structure is trivial; the price is that "sufficiently large" is `p > |N(Φ)|`, which is what one does not know. Conversely, a proof of the finite-field statement for a single such `p` would prove the core at that horizon. Fenced at the unramified place; not pursued further.

**Θ59.3 First-order displacement of the eight zeros** `[P]`. Fix `n_1 − 1` points containing a near-antipodal pair `(σ_a, σ_b = −σ_a(1 + η))`, `v(η) = d`, and let `h(σ; η) := H_{n_1}(σ; \text{fixed})` be the one-point certificate in the moving point. By Θ51, `h(σ; η) = h_0(σ) + η\,h_1(σ) + O(η^2)` with `h_0 = H_{n_1−2}(σ; \text{fixed} ∖ \{a, b\})` and `h_1 = ∂_ηH_{n_1}|_0` (Θ51.4 with the moving point among the rest). A simple zero `z_0` of `h_0` moves to
> **`z = z_0 − η\,\dfrac{h_1(z_0)}{h_0'(z_0)} + O(η^2)`,  `v(z − z_0) = d + v(h_1(z_0)) − v(h_0'(z_0))`.**
At a zero `z_0 = −σ_j` (an antipode of a fixed point), `h(−σ_j; η) = H_{n_1−2}(\text{fixed} ∖ \{j\} ∪ \{\text{pair}\})` exactly for every `η` (the pair `(σ_j, σ)` is antipodal there, Θ45.2), so `h_1(−σ_j)` is the first displacement coefficient of the **smaller** certificate with respect to its own pair: the zero bookkeeping of Θ58.3 is recursive, with the same object one level down.

**Θ59.4 The value at the five-point base** `[P]` (the first inductive step, not a case). For `n_1 = 7`: `h_0 = H_5(σ; σ_1, …, σ_4)` has its four visible zeros exactly at `−σ_j` (Θ58.2). With `H_5 = 16i∏_{\text{pairs}}(σ + σ')·U`, `U` a unit on admissible points and, by continuity, at the merge: `v(h_0'(−σ_j)) = 4n + P_4 + Σ_{l ≠ j}d_{jl}` and `v(h_1(−σ_j)) = 4n + P_3^{(j)} + 2Σ_{l ≠ j}d_{la}` (`P_4 = P_3^{(j)} + Σ_{l≠j}d_{jl}` the pair sums of the four, resp. of the four minus `j`; `v(σ_l − σ_a) = v(σ_l + σ_a) = d_{la}`). Hence the visible zero near `−σ_j` sits at depth
> **`δ_j = d + 2\,Σ_{l ≠ j}\big(d_{la} − d_{jl}\big)`:**
the pair's depth plus twice the difference between the chord energies of `σ_a` and of `σ_j` to the three other fixed points. A kill of `Φ_7` near `−σ_j` needs `δ_j` to be a power of two in `[4, n/2]` — a binary partition identity among the depths — and then the exact position. When `σ_a` and `σ_j` have the same chord energies to the others, `δ_j = d`: the zero sits at the same depth as the displaced pair, i.e. the dangerous seven-point shapes are **two near-antipodal pairs of equal depth placed symmetrically with respect to the remaining three points** — the pure-couple and near-certificate families of Θ40–41 and of the rigidity lane, now derived rather than observed. Every other first-order shape has `δ_j` off the admissible depths unless the signed sum of depths lands on a power of two.

**Θ59.5 Status** `[D]`. The zero-displacement law is general and recursive; its base value identifies the dangerous shapes at seven points as symmetric double pairs. The next general item is the second-order term at a symmetric double pair, which decides whether the zero's exact position is a torsion point; it is the displacement series of Θ43 evaluated along the symmetric locus, one object for all `n_1`. **The prize is not proved.**

---

## Θ60. The framing chosen to close end-to-end: torsion-coset rigidity on the smooth domain — (Core₂) is equivalent to "the zero hypersurface of `G''_{n_1}` contains no torsion coset through an admissible point", a horizon-free identity statement on the torus, attacked by antipodal degeneration inside the coset `[P]`/`[D]`/`[C]` (2026-10-05; general, no cases)

**Θ60.1 The equivalence** `[P]` (from Θ26). For an admissible `P = P_k` let `Λ_P := \{γ ∈ ℤ^{n_1} : γ·k ≡ 0 \pmod{n/2}\}` and `χ_P(γ) := i^{γ·k/(n/2)}`, and let
> **`C_P := \{σ ∈ 𝔾_m^{n_1} : σ^γ = χ_P(γ) \ \forall γ ∈ Λ_P\}`,  the lattice coset of `P`** (a torsion coset, `P ∈ C_P`).
The quarter fold of Θ26 groups the monomials of `G''` by their class in `ℤ^{n_1}/Λ_P` with the twist `χ_P`; this is exactly the restriction `G''|_{C_P}` written in the coset's coordinates, so `s_ε < ∞ ⟺ G''|_{C_P} ≢ 0`, and the content law `v(G''(P)) = \tfrac n2s_ε + m^*` gives
> **(Core₂) ⟺ for every admissible `P`, `G''_{n_1}` does not vanish identically on `C_P`  ⟺ `Z(G''_{n_1})` contains no torsion coset through an admissible point.**
The right-hand side is an identity statement about the universal polynomial on the torus (the smooth domain): no horizon, no valuation, no digits. The `2`-adic ultrametric enters once, through Θ26, to convert "not identically zero on the coset" into "finite valuation at the point"; the binary expansion of `k` enters once, as the lattice `Λ_P` (the relations are read off the common low digits of the `k_j`); the cyclotomy enters as the torsion cosets `σ^γ ∈ μ_4` (`|γ| ≡ 0 \bmod 4` automatically, since `k ≡ 1 \bmod 4`).

**Θ60.2 Laurent's theorem (Manin–Mumford for tori)** `[P]`. `Z(G''_{n_1}) ∩ μ_∞^{n_1}` is a finite union of torsion cosets. Hence (Core₂) at `n_1` fails only if one of finitely many maximal torsion cosets inside the zero hypersurface contains an admissible `2`-power point; those of positive dimension are the "structural" kills, the zero-dimensional ones the "sporadic" kills, whose orders are bounded effectively in terms of `\deg G''_{n_1}` (Beukers–Smyth, Aliev–Smyth), so **for each fixed `n_1` the sporadic kills live at finitely many horizons**. The elegant statement one expects on the smooth domain — the "normal behaviour" of a hypersurface defined over `ℚ` with no hidden symmetry — is
> **`[C]` for `n_1 ≥ 7`, `Z(G''_{n_1})` contains no positive-dimensional torsion coset at all** (at `n_1 = 5` it contains exactly the antipodal cosets, because `Φ_3 ≡ 0`),
which with Θ60.1 would reduce (Core₂) at each `n_1` to finitely many sporadic torsion points at effectively bounded horizons.

**Θ60.3 Antipodal degeneration inside a coset** `[P]`. Let `C` be an admissible torsion coset (containing an admissible `P`) with `G''_{n_1}|_C ≡ 0`. The identity holds at every point of `C`, admissible or not. (i) If two coordinates `a, b` are **free** (appear in no relation of `Λ_P`), the slice `σ_b = −σ_a` lies in `C` and by the merge rule `G''_{n_1}|_C = −c_a^2\,G''_{n_1−2}|_{C'}` with `C'` the projection of `C` (same relations, an admissible coset of the smaller torus, containing the projection of `P`); so `G''_{n_1−2}|_{C'} ≡ 0`. (ii) If two **blocks** (connected components of the relation structure) are isomorphic (same relations `γ`, same `χ`), the slice "second block = pointwise antipode of the first" lies in `C` (every `|γ|` is even), every pair is antipodal, and `G''_{n_1}|_C = (∏c^2)\,G''_{n_1−2s}|_{C''}` with `C''` admissible; so `G''_{n_1−2s}|_{C''} ≡ 0`. (iii) More generally, for any pair `a, b` such that the antipodal slice `σ_b = −σ_a` of `C` projects onto an admissible coset of the rest (the relations through `a, b` must be simultaneously solvable for the merged position), the same descent applies. **Theorem.** *If `G''_{n_1−2}` vanishes identically on no admissible coset, then `G''_{n_1}` vanishes identically on no admissible coset that admits a degeneration of type (i), (ii) or (iii).* With the base `n_1 = 5` (Θ49.4: `G''_5 = ∏(σ_j + σ_l)·𝒮` and `𝒮 ≠ 0` on every admissible coset, since `v(𝒮) = 20 < ∞` at every admissible point), this is an induction on `n_1` with no horizon and no valuation in the step.

**Θ60.4 The residue** `[D]`. What the induction does not reach: admissible cosets with at most one free coordinate, pairwise non-isomorphic blocks, and every pair over-constrained for (iii). These are the collapsed and root-blocked lattices of Θ25.4/Θ39 and the deep families with `n' ≤ 3` of the handoff — now characterised intrinsically as the torsion cosets on which no antipodal degeneration stays inside the coset. On each of them `G''|_C` is a universal polynomial in the block variables (one per block, plus the free point), e.g. the pure-couple form `∏c_a·𝒬(y_0, z_0)` of Θ40, and the statement to prove is a polynomial identity `G''|_C ≢ 0`, refutable by exhibiting a single point of `C` — torsion or not, real or complex — where it is nonzero. This is where the smooth domain earns its name: the residue is a finite list of trigonometric identities to refute, per `n_1`, with no `2`-adics. Whether the list is uniform in `n_1` depends on bounding the block sizes of over-constrained lattices, which is open.

**Θ60.5 Why this is the framing to close end-to-end** `[D]`. It has every ingredient the user asked for in one chain: trigonometry (identities on the torus), binary (the lattice from the digits of `k`), cyclotomic and divisibility (torsion cosets, Laurent, the orders of sporadic points), and the `2`-adic ultrametric (Θ26, used exactly once). It is uniform in the horizon by construction. Its proved part is the equivalence (Θ60.1), the induction step on degenerable cosets (Θ60.3) with the five-point base, and the finiteness structure (Θ60.2). Its open part is the residue of non-degenerable cosets (Θ60.4) and the conjecture Θ60.2 `[C]`. **The prize is not proved.**

---

## Θ61. The geometric proof at the archimedean place: Galois dilations equidistribute the configuration unless it has a short relation, the geometric series over the rung is the collision count, and concentration near the diagonal forces the certificate to its diagonal value — a finite procedure per `n_1`, uniform in the horizon `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ61.1 The geometric series over the rung is the relation lattice** `[P]`. For `a ∈ ℤ`, `Σ_{m \text{ odd} \bmod 2n}e(ma/2n) = n·(−1)^{a/n}[n \mid a]`: the geometric series over the full rung of odd residues vanishes unless `a` resonates with the horizon, and then it counts the rung with the parity sign (`t^n = −1`). Hence for any smooth `ψ: 𝕋^{n_1} → ℝ` and configuration `k`,
> **`Σ_{m \text{ odd}}ψ\big(\tfrac{mk}{2n}\big) = n\,Σ_{α ∈ Λ_n(k)}(−1)^{α·k/n}\,\hat ψ(α)`,  `Λ_n(k) := \{α ∈ ℤ^{n_1} : α·k ≡ 0 \pmod n\}`:**
the distribution of the Galois orbit `\{mk\}` of the configuration on the torus is the signed sum of the Fourier coefficients of the test function over the relation lattice — the same lattice that governs the `2`-adic fold (Θ26) and the torsion coset (Θ60). The `α = 0` term is the equidistribution main term `n∫ψ`; the other terms are exactly the collisions. This is the user's "geometric series over rungs, zero when summed to infinity, exact collision count when truncated", as an identity.

**Θ61.2 Concentration theorem** `[P]` (hypothesis stated). Let `Φ_{\text{diag}}(a) := Φ_{n_1}(a, …, a)` and suppose `Φ_{\text{diag}} ≢ 0` (true at `n_1 = 5`: `𝒮_{\text{diag}}` has exact valuation `20`, main draft §4). Fix a point `a_0 = e^{iθ_0}` of the circle and `ε_0 > 0` with `|Φ_{\text{diag}}(a)| ≥ 2Lε_0` for `|a − a_0| ≤ ε_0`, where `L := Σ_α|Φ_α|\,|α|_1` is a Lipschitz constant of `Φ` on the torus (both depend on `n_1` only). If a Galois dilation `mk` has all its angles within `ε_0` of `θ_0`, then `|Φ(mk) − Φ_{\text{diag}}(a)| ≤ Lε_0 < |Φ_{\text{diag}}(a)|`, so `Φ(mk) ≠ 0` and hence `Φ(k) ≠ 0` (Galois conjugate, up to the harmless `i ↦ −i` for `m ≡ 3 \bmod 4`). By Θ61.1 with `ψ` a smooth bump of width `ε_0` at `θ_0` (product of one-variable bumps, `|\hat ψ(α)| ≤ ε_0^{n_1}∏_j(1 + ε_0|α_j|)^{−K}`), the number of such dilations is `≥ n(ε_0/2)^{n_1} − n\,Σ_{α ∈ Λ_n(k)∖0}|\hat ψ(α)|`, and the error is `< n(ε_0/4)^{n_1}` as soon as `Λ_n(k)` has no nonzero vector with `|α|_∞ ≤ A_0 := C_K(n_1)/ε_0`. **Theorem.** *Under `Φ_{\text{diag}} ≢ 0`: for `n ≥ N(n_1) := 2(2/ε_0)^{n_1}` and every admissible `k` whose relation lattice has no nonzero vector of sup-norm `≤ A_0(n_1)`, `Φ_{n_1}(k) ≠ 0`.* No `2`-adics, no valuation: equidistribution plus continuity.

**Θ61.3 The coset recursion and the enumeration** `[D]`. A configuration with a short relation `α` (`|α|_∞ ≤ A_0`) lies on a torsion coset `C_α = \{σ^α = ξ\}` of bounded complexity; there are finitely many such coset types per `n_1`. Inside `C_α` the Galois orbit of `k` is governed by the relation lattice of `k` relative to `C_α` (Θ61.1 on the sub-torus), the restricted certificate `Φ|_{C_α}` is a universal Laurent polynomial on `C_α`, and the concentration argument runs with any point of `C_α` where `Φ|_{C_α} ≠ 0` as the centre — which exists iff `Φ|_{C_α} ≢ 0`, the torsion-coset rigidity of Θ60. The recursion descends through cosets of bounded complexity and stops at dimension `0`: finitely many specific configurations of bounded order, independent of the horizon, to be evaluated. Together with the horizons `n < N(n_1)`:
> **For each fixed `n_1`, (Core₂) at every horizon reduces to (i) finitely many polynomial identities `Φ_{n_1}|_C ≢ 0` for the admissible cosets of complexity `≤ A(n_1)` — Θ60's residue, now with an explicit complexity bound — and (ii) a finite enumeration: horizons below `N(n_1)` and the zero-dimensional cosets.**
Part (ii) is where "the specific enumeration on the given prize parameters" lives: at the prize horizon the admissible configurations are finite and the census of the lanes is that enumeration. Part (i) is the only infinite part, and it is a list of trigonometric identities on the smooth domain.

**Θ61.4 Three pictures are one** `[D]`. The relation lattice `Λ(k)`, read off the binary digits of `k`, is simultaneously: the kernel of the `2`-adic fold (Θ26, ultrametric: `v(Φ(k)) < ∞ ⟺` fold `≢ 0`), the lattice of the torsion coset through `k` (Θ60, cyclotomic: `Φ|_{C_k} ≢ 0`), and the resonance set of the Galois orbit (Θ61, archimedean: the orbit equidistributes off `Λ`). The "normal behaviour at infinity" is Θ61.2: as the horizon grows the orbit fills the torus and the certificate at a well-chosen conjugate tends to its diagonal value, the center of gravity of Θ50.2, which is nonzero. "Mod `2` everywhere" is the sign `(−1)^{α·k/n}` in Θ61.1, the parity twist of the rung. What this framing has proved today: the identity Θ61.1, the concentration theorem Θ61.2 under the diagonal hypothesis, and the reduction Θ61.3 in shape. What it has not: the diagonal lemma `Φ_{\text{diag}} ≢ 0` for `n_1 ≥ 7`, the identities (i) for the bounded list of cosets, and uniformity of the constants in `n_1`. **The prize is not proved.**

---

## Θ62. The proof chain on the stepping stone: the rung sum computes the fold (2-adic branch) and the orbit distribution (archimedean branch); the diagonal certificate at the hole is `−\tfrac43·8^{n_1−1}(n_1−1)^2(n_1+1)(n_1−3) ≠ 0`, so the concentration theorem is unconditional `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ62.0 The stone** `[P]` (Θ61.1). For a rung `R` (the odd residues mod `2n`, or the class `1 + 4ℤ` mod `2n`) and `a ∈ ℤ`: `Σ_{m ∈ R}ζ^{ma}` is a geometric series over the rung, equal to `|R|·(\text{twist})` if `a` resonates with the rung's modulus and `0` otherwise. For the odd residues: `n(−1)^{a/n}[n \mid a]`; for the class `1 \bmod 4`: `\tfrac n2\,i^{a/(n/2)}[n/2 \mid a]`.

**Θ62.1 Link 1: the fold is a rung sum** `[P]`. With `K = ℚ(ζ_{2n})`, `[K : ℚ(i)] = n/2`, basis `1, ζ, …, ζ^{n/2−1}`, and `Φ(k) = Σ_{r<n/2}a'_rζ^r` (the quarter fold of Θ26 is the coordinate vector of `Φ(k)` over `ℚ(i)`):
> **`a'_r = \tfrac2n\,\mathrm{Tr}_{K/ℚ(i)}\big(ζ^{−r}Φ(k)\big) = \tfrac2n Σ_{m ≡ 1 (4)}g_m\big(ζ^{−r}Φ(k)\big)`,**
by the stone applied to each monomial. The content law `v(Φ(k)) = \tfrac n2s_ε + m^*` (Θ26) is therefore a statement about rung sums of the certificate: the `2`-adic branch of the chain is "the traces of `ζ^{−r}Φ(k)` to `ℚ(i)` are not all divisible by high powers of `ε`, and the first one that is not sits at a Lucas position". The relation-free theorem (Θ26, Θ53–54) is the case where each rung sum has a single resonant term.

**Θ62.2 Link 2: the diagonal certificate at the hole** `[P]`. At the diagonal point `σ_j = ζ_8` for all `j`: `y = \sqrt2`, `z = −\sqrt2`, `e_k(y) = \binom{n_1}{k}y^k`, `L_±(y) = (±\sqrt2 − y)^{n_1}` gives `L_+(y) = 0`, `L_−(y) = −(2\sqrt2)^{n_1}`, so with `Λ := (2\sqrt2)^{n_1−1}`: `a = Λ`, `b = −\sqrt2Λ`, `Q_1(y) = \sqrt2Λ(n_1 − 1)`, `Q_2(y) = 2\sqrt2Λ[\binom{n_1}{3} − \binom{n_1}{2}]`, `ψ(y) = Q_2/Q_1 = n_1(n_1 − 5)/3`; on the `z`-side the roles of `L_±` swap and `Q_1(z) = −\sqrt2Λ(n_1−1)`, `ψ(z) = ψ(y)`. Hence `G = Q_1(y)Q_1(z)\big(ψ(y) + ψ(z) + 2(n_1−1)\big)` equals
> **`G_{n_1}(ζ_8, …, ζ_8) = −\tfrac43\,8^{\,n_1−1}\,(n_1−1)^2\,(n_1+1)\,(n_1−3)`,**
an integer, zero exactly for `n_1 ∈ \{1, 3\}` (`Φ_3 ≡ 0`) and nonzero for every odd `n_1 ≥ 5` (`G_5 = −2^{20}`, `G_7 = −3·2^{27}`). **The diagonal `\{(a, …, a)\}` is not in the zero hypersurface of `Φ_{n_1}` for `n_1 ≥ 5`**, and its nonvanishing is witnessed at the hole, where the Pell forms collapse to monomials. This settles the hypothesis of Θ61.2 and is the first instance of the Θ60.2 conjecture.

**Θ62.3 Link 3: the concentration theorem, unconditional** `[P]`. Let `L := Σ_α|Φ_α|\,|α|_1`, `ε_0 := |G_{n_1}(ζ_8, …, ζ_8)|/(2L)`, and `A_0 := C(n_1)ε_0^{−2}`, `N := 2(2π/ε_0)^{n_1}` (constants from the Fourier bound of Θ61.2 with a bump of width `ε_0/2π` centred at angle `π/4`). **Theorem.** *For every odd `n_1 ≥ 5`, every horizon `n ≥ N(n_1)`, and every admissible configuration `k` whose relation lattice `Λ_n(k) = \{α : α·k ≡ 0 \bmod n\}` contains no nonzero vector with `|α|_∞ ≤ A_0(n_1)`: some Galois conjugate `mk` has all its points within angle `ε_0` of the hole `ζ_8`, there `|Φ(mk)| ≥ \tfrac12|G_{n_1}(ζ_8,…,ζ_8)| > 0`, and hence `Φ_{n_1}(k) ≠ 0`.* The stone gives the existence of `m`; continuity on the torus gives the bound; Link 2 gives the centre. This is the archimedean branch of the chain, and it closes the "no short relation" regime at large horizons with no `2`-adic input at all.

**Θ62.4 Link 4: short relations, the stone inside the coset** `[D]`. A configuration with a relation `α·k ≡ 0 \bmod n`, `|α|_∞ ≤ A_0`, lies on a torsion coset `C_α` of bounded complexity (finitely many types per `n_1`). Inside `C_α` the stone applies verbatim to the Galois orbit of `k` relative to the lattice of `C_α`, so the orbit equidistributes in `C_α` unless `k` has a further short relation, and Link 3 runs with any point `c ∈ C_α` at which `Φ|_{C_α}(c) ≠ 0` as the centre. Such a point exists iff `Φ|_{C_α} ≢ 0` (Θ60). The tool of Link 2 — evaluate at hole-type points, where `L_±` collapse — is the natural way to produce it, with one caution: a coset that forces a pair into a hole couple, `(σ_a, σ_b) = (ζ_8, iζ_8)`, has `L_+ = L_− = 0` there and `Φ = 0` (the chord law `Φ|_{\text{couple}} = c_a·B` with `c_a(ζ_8) = 0`), so the centre must be taken elsewhere on the coset. The recursion ends at zero-dimensional cosets and at horizons below `N(n_1)`: the enumeration.

**Θ62.5 Status of the chain** `[D]`. Proved on the stone: Link 1 (the `2`-adic branch is rung sums), Link 2 (the diagonal is not in the zero set, with an explicit value), Link 3 (every configuration without a relation of sup-norm `≤ A_0(n_1)` is safe at horizons `≥ N(n_1)`). Open: Link 4's identities `Φ|_C ≢ 0` on the bounded list of admissible cosets, and the uniformity of `A_0, N` in `n_1`. The two branches meet on the same lattice, and the relation-free theorem of Θ26 already covers Link 3's regime at every horizon; Link 3 is nonetheless the first proof of a positive-measure part of the core that uses no valuation, and its centre — the hole — is where the geometry is simplest. **The prize is not proved.**

---

## Θ63. Normal behaviour at infinity made exact: Parseval on the rung — the mean square of the certificate over its Galois orbit is a nonnegative integer `Q_k`, a finite twisted sum of the universal autocorrelation over the configuration's short relations; `Q_k = ‖Φ‖_2^2` is the normal value, (Core₂) is `Q_k ≥ 1`, and `Q_k` takes finitely many values per `n_1` `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ63.1 Parseval on the rung** `[P]`. With `Φ(k) = Σ_{r<n/2}a'_rζ^r` (fold coordinates over `ℚ(i)`, Θ62.1), `a'_r ∈ ℤ[i]` fixed by `g_m` for `m ≡ 1 \pmod 4`, the stone gives
> **`Σ_{m ≡ 1 (4)}\big|g_mΦ(k)\big|^2 = \tfrac n2\,Q_k`,  `Q_k := Σ_{r}|a'_r|^2 = Σ_{γ ∈ Λ^4(k)}χ_k(γ)\,A(γ)`,  `A(γ) := Σ_αΦ_α\overline{Φ_{α−γ}}`,**
where `A` is the autocorrelation of the coefficient array of the universal certificate `Φ_{n_1}`, supported on `|γ|_∞ ≤ 8`, positive-definite, with `A(0) = ‖Φ_{n_1}‖_2^2`; `Λ^4(k) = \{γ : γ·k ≡ 0 \bmod n/2\}` and `χ_k(γ) = i^{γ·k/(n/2)}` as in Θ26. (Poisson summation: the twisted lattice sum of the positive-definite `A` equals the sum of `|Φ|^2` over the dual coset, which is the Galois orbit over `ℚ(i)`.) **`Q_k` is a nonnegative integer**, and `Q_k ≡ \#\{r : a'_r ≢ 0 \bmod ε\} \pmod 2` (`|x|^2 ≡ [ε ∤ x]` for `x ∈ ℤ[i]`).

**Θ63.2 The core as an integer inequality, finite per `n_1`** `[P]`. `Φ(k) = 0` iff every Galois conjugate vanishes iff `Q_k = 0`. Hence
> **(Core₂) ⟺ `Q_k ≥ 1` for every admissible `k`,  and  `Q_k = A(0) + Σ_{γ ∈ Λ^4(k),\,0 < |γ|_∞ ≤ 8}χ_k(γ)A(γ)`.**
`Q_k` depends on `k` only through its **short-relation type** `T(k) := \{(γ, χ_k(γ)) : γ ∈ Λ^4(k), |γ|_∞ ≤ 8\}`, a subset of the finite set `[−8, 8]^{n_1} × μ_4`. So for fixed `n_1` the integer `Q` takes finitely many values, one per realisable type, **and (Core₂) at every horizon is equivalent to `Q(T) ≠ 0` for the finitely many types realised by admissible configurations** — the horizon has dropped out. The relation-free type `T = \{0\}` has `Q = A(0) = ‖Φ_{n_1}‖_2^2 > 0`: a one-line archimedean proof of the relation-free theorem (Θ26), with no valuation. This is the face-blocked-lattice list of Θ25.4 and the coset list of Θ60–62 in its sharpest form: a finite list of universal integers `Q(T)` to show nonzero, with `T` ranging over the realisable short-relation types.

**Θ63.3 Normal behaviour and the rank of the convergence** `[P]`/`[D]`. (i) `A(0)` is the variance at infinity: for a configuration without short relations the mean square of the orbit is exactly `‖Φ‖_2^2`, and averaging `|Φ(k)|^2` over all `k ≡ 1 \bmod 4` with the stone gives `‖Φ‖_2^2` plus a sum over `α` with `(n/2) \mid α_j` for all `j`, which is `‖Φ‖_2^2` exactly once `n/2 > 8`. The fluctuations of `Q_k` around the normal value come only from the short relations of `k`. (ii) By Cauchy–Schwarz `|A(γ)| ≤ A(0)`, so each relation shifts `Q` by at most `2A(0)` in absolute value; a kill needs the twisted sum over the type to cancel `A(0)` exactly — an integer identity among finitely many universal integers. (iii) The rank `[D]`: on the hole-product part of the certificate, `Φ ∝ Σ_hW_h∏_jκ_h(σ_j)` with the one-point array `κ_h = (−1, −2h^3, 2h^2, −2h, 1)`, the autocorrelation of a pure product `∏_jκ_h(σ_j)` is the tensor product `∏_ja_h(γ_j)` with `a_h = (−1, 4h, −8i, −12\bar h, 14, −12h, 8i, 4\bar h, −1)` on lags `−4..4`, so `|a_h(γ_j)/a_h(0)| ≤ 12/14 < 1` for `γ_j ≠ 0`: **the lattice sum converges geometrically in the weight `|\mathrm{supp}\,γ|` of the relation**, and the corrections are dominated by the relations of lowest weight — pair relations first (weight `2`), then linked and root relations. The moment prefactor `W_h` perturbs this by a bounded factor. This is the user's "the convergence of the series has a rank": the rank is the weight of the relation, the ratio is `12/14` per coordinate, and the bound is the count of low-weight relations of the type.

**Θ63.4 Reading** `[D]`. The archimedean and the `2`-adic branch are now the same integer: `Q_k = Σ_r|a'_r|^2` is at once the mean square over the Galois orbit and the `ℓ^2`-mass of the fold whose `ε`-content and Lucas position the content law reads. "Normal" is `Q_k = ‖Φ‖_2^2`; "mod `2` everywhere" is `Q_k ≡ |S_k| \pmod 2`, even in the relation-free case (Θ54.3); "the specific enumeration" is the finite list of realisable short-relation types and their universal integers `Q(T)`. What remains is exactly that list: for `n_1 = 5` it is the census the lanes already ran (now known to be horizon-free), for general `n_1` it is a finite but unbounded-in-`n_1` family, and the uniform statement would be a structural reason why `Σ_{γ ∈ T∖0}χ(γ)A(γ) ≠ −A(0)` for every admissible type, which the rank expansion (iii) makes plausible but does not prove. **The prize is not proved.**

---

## Θ64. First principles on the smooth domain: the odd spectrum of the configuration, the hole series `Σ_{m \text{ odd}}P_mh^{−m}/m` (chord energy + square-wave parity), the two Pell logarithms as `L`-values at the quadratic characters of conductor `8`, and the one logarithm with two geometric expansions `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ64.0 The objects.** Angles `θ_j`, points `σ_j = e^{iθ_j}`, the four holes `h = e^{iφ}`, `φ ∈ \{π/4, 3π/4, 5π/4, 7π/4\}` (the two diagonals), and the **odd spectrum** `P_m := Σ_jσ_j^m`, `m` odd. Nothing else is needed: the moments `e_1, e_2, e_3` are polynomials in `P_1, P_2, P_3` (Newton), and everything below is a function of the `P_m`.

**Θ64.1 The hole series** `[P]`. For each hole, with `q_j := σ_j/h` on the unit circle,
> **`𝓛_h := Σ_{m \text{ odd}}\dfrac{P_m\,h^{−m}}{m} = Σ_j\operatorname{artanh}(q_j)`,  `\operatorname{Re}\,𝓛_h = −\tfrac12Σ_j\log\Big|\tan\dfrac{φ − θ_j}{2}\Big|`,  `\operatorname{Im}\,𝓛_h = \dfrac π4\,(n_1 − 2N_h)`,**
where `N_h = \#\{j : θ_j ∈ (φ, φ + π)\}` is the number of points on one side of the hole's diameter (series as boundary values/Abel sums of `\log\frac{1+q}{1−q}`; the finite identities `\log|\cot\frac x2| = 2Σ_{m \text{ odd}}\frac{\cos mx}{m}` and `\operatorname{sgn}\sin x = \frac4πΣ_{m \text{ odd}}\frac{\sin mx}{m}`, the square wave). So one odd-harmonic series carries both halves of the geometry: its real part is the **chord energy** of the configuration to the hole, its imaginary part is a **binary count**, the parity of the configuration across the diagonal. The hole holonomy is its exponential: `ρ(h) = ∏_j\frac{h − σ_j}{h + σ_j} = e^{−2𝓛_h} = (−i)^{n_1}(−1)^{N_h}\,T_h`, `T_h := ∏_j|\tan\frac{φ−θ_j}2| > 0`.

**Θ64.2 The Pell logarithms are `L`-values** `[P]`. `L_+ = ∏(\sqrt2 − y_j) = ∏_jσ̄_j(σ_j − h_1)(σ_j − \bar h_1)` and `L_− = ∏(−\sqrt2 − y_j)` likewise with `h_3`, so `\log L_± = \log∏σ̄_j − Σ_{m≥1}\frac{P_m}{m}·2\cos\frac{mπ}{4}` resp. `2\cos\frac{3mπ}{4}`, and since `\cos\frac{mπ}4 − \cos\frac{3mπ}4 = \sqrt2\,(\tfrac2m)` for `m` odd and `0` for `m` even:
> **`ℓ := \log u = \log\dfrac{L_−}{L_+} = 2\sqrt2\,L(P, χ_8)`,  `ℓ̃ := \log ũ = 2\sqrt2\,i\,L(P, χ_{−8})`,  `L(P, χ) := Σ_{m \text{ odd}}χ(m)\dfrac{P_m}{m}`,**
with `χ_8 = (\tfrac2·)` and `χ_{−8} = (\tfrac{−2}·)` the two quadratic characters of conductor `8`. The quarter turn `P_m ↦ i^mP_m = χ_4(m)\,i\,P_m` (m odd) sends `L(P,χ_8) ↦ iL(P,χ_{−8})` and `L(P,χ_{−8}) ↦ iL(P,χ_8)`, i.e. `(ℓ, ℓ̃) ↦ (ℓ̃, −ℓ)`: Θ44/Θ49.3 recovered. The two independent units of Θ48–49 are `ρ_1 = e^{(ℓ̃−ℓ)/2}`, `ρ_3 = e^{(ℓ̃+ℓ)/2}`.

**Θ64.3 The heart** `[P]`. With the moment prefactors `W_h` (polynomials in `P_1, P_2, P_3` and their conjugates, Θ17.2),
> **`H = Σ_{h}W_h\,e^{−2𝓛_h} = W_1e^{(ℓ̃−ℓ)/2} + W_3e^{(ℓ̃+ℓ)/2} + W_5e^{−(ℓ̃−ℓ)/2} + W_7e^{−(ℓ̃+ℓ)/2}`,  (Core₂) ⟺ `H ≠ 0` at every admissible `2`-power configuration.**
In words: *the four balance functionals of the configuration across its two diagonals — two chord energies and two parities, packaged as the `L`-values `L(P, χ_{±8})` — weighted by its first three moments, never cancel.* The quarter turn rotates the diagonals into each other, and `H` is invariant.

**Θ64.4 One logarithm, two geometric series** `[P]`. For a point and a hole, `\log\frac{h − σ}{h + σ} = \log\frac{1 − q}{1 + q}`, `q = σ/h`, has two expansions: the archimedean one, `−2\operatorname{artanh}q = −2Σ_{m \text{ odd}}q^m/m`, around `q = 0` (odd harmonics, the square wave), and the `2`-adic one, `\log\big(−1 + \tfrac{2}{1+q}\big) = iπ − Σ_{l≥1}\tfrac1l\big(\tfrac{2}{1+q}\big)^l`, around `2 = 0`, convergent at a `2`-power torsion point because `v(2) = n ≫ v(1 + q) = 1` — this is the law of scales (Θ25.3) in the hole coordinate `t = σ/(σ + h)`. Same function, same four holes, two series: "mod `2` everywhere" is the second expansion, and the stone (Θ61.1) is the Fourier inversion that passes from the odd spectrum `P_m` back to the points.

**Θ64.5 The framing chosen, and the rebuild** `[D]`. The most elementary and intuitive framing is Θ64.3: *two `L`-values of the configuration's odd spectrum at the two characters of conductor `8`, and a four-term exponential form in them.* It is elementary (artanh, square wave, tangents of half-angles), it is intrinsic (nothing but the odd power sums), it makes the quarter turn a swap of two numbers, and it has the `2`-adic side built in through Θ64.4. The rebuild of the chain from it: (i) the archimedean series gives the behaviour of `H` under Galois dilations and the orbit statistics (Θ61–63: equidistribution, Parseval, the normal value); (ii) the `2`-adic series gives the content law and the digit ladder (Θ25.3, Θ26, Θ38); (iii) the stone joins them on the relation lattice; (iv) the induction on `n_1` is the merge rule, which in this language is the additivity `𝓛_h(…, σ, −σ, …) = 𝓛_h(\text{rest})` (artanh is odd, `\operatorname{artanh}(q) + \operatorname{artanh}(−q) = 0`): a merged pair contributes nothing to any hole series, so `ρ`, `ℓ`, `ℓ̃` and `H` are merge-invariant on the nose. **The prize is not proved.**

---

## Θ65. A structural chain without digits: on any configuration where one chord product per side vanishes the certificate collapses to one corner prefactor, `Φ = \tfrac18 L_sL̃_{s'}\,W_h`; hence torsion-coset rigidity reduces to finding, on each admissible coset, a hole-supported point with `W_h ≠ 0` — a statement about configurations modulo `8`; the hole-angle curve and where cycloids enter `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ65.1 The collapse at hole-supported points** `[P]`. `Q_1 = \tfrac1{2\sqrt2}Σ_s(\sqrt2 + se_1)L_s` and `F = \tfrac1{2\sqrt2}Σ_s(sα + \sqrt2β)L_s` (Θ45.1), with `L_+(y) = 0` iff some point sits at `ζ_8^{±1}`, `L_−(y) = 0` iff some point sits at `ζ_8^{±3}`, `L_+(z) = 0` iff some point sits at `ζ_8^{−1}` or `ζ_8^{−3}`, `L_−(z) = 0` iff some point sits at `ζ_8` or `ζ_8^{3}`. At a configuration where **exactly one** of `L_±(y)` and exactly one of `L_±(z)` vanish — say `L_{−s}(y) = 0 ≠ L_s(y)`, `L̃_{−s'}(z) = 0 ≠ L̃_{s'}(z)` — the Pell forms collapse to single terms, `F/Q_1 = w_s`, `τ(F/Q_1) = w̃_{s'}` (the edge ratios), and
> **`Φ = Q_1·τQ_1·(w_s + w̃_{s'}) = \tfrac18\,L_s(y)\,L̃_{s'}(z)\,W_h`,  `h` the corner with `(s_h, s'_h) = (s, s')`,**
`W_h = (sα + \sqrt2β)(\sqrt2 + s'ẽ_1) + (s'α̃ + \sqrt2β̃)(\sqrt2 + se_1)` the moment prefactor of Θ17.2. The four-hole sum has collapsed to one corner: three holonomies are killed by the vanishing chords, and nonvanishing is the nonvanishing of a single polynomial in the first three moments. Θ62.2 is the case of all points at `ζ_8` (`s = −, s' = +`, `W_h ∝ (n_1−1)^2(n_1+1)(n_1−3)`).

**Θ65.2 The structural chain** `[P]`. By Θ60.1, (Core₂) ⟺ no admissible torsion coset lies in `Z(Φ_{n_1})`. An identity `Φ|_C ≡ 0` would hold at every point of `C`. Hence
> **(Core₂) ⟸ every admissible coset `C` contains a point supported on `μ_8` (holes and axis points) at which exactly one chord product per side vanishes and `W_h ≠ 0`.**
The points of `C` supported on `μ_8` are the solutions `b ∈ (ℤ/8)^{n_1}` of the linear system `γ·b ≡ 2φ_C(γ) \pmod 8`, `γ ∈ Λ_C`, where `χ_C(γ) = i^{φ_C(γ)}`: **the coset enters only through its reduction modulo `8`**, three binary digits, and `W_h` at such a point is a fixed polynomial in the eight occupation numbers of the positions `ζ_8^0, …, ζ_8^7`. The chain is: (i) relation-free: Θ26 or Θ63 (no coset); (ii) coset with two free coordinates or two isomorphic blocks: antipodal degeneration (Θ60.3) descends to `n_1 − 2`; (iii) the remaining cosets: a `μ_8`-supported point with `W_h ≠ 0` (Θ65.1). No valuation, no digit of any `2`-adic expansion is used anywhere in the chain; the only arithmetic is the system modulo `8` and the polynomial `W_h` in occupation numbers.

**Θ65.3 What (iii) asks, concretely** `[D]`. For a coset `C` of an admissible configuration, the system modulo `8` is solvable with class-`1` positions (`b_j ∈ \{1, 5\}`) only when all `χ_C(γ) = ±1`; cosets with some `χ_C(γ) = ±i` need positions in other classes, which the identity principle permits. The occupation numbers must avoid both hole pairs on one side (else both `L_±` vanish and `Φ = 0`, as for the hole couple `(ζ_8, iζ_8)`). The remaining obligation is to show that the polynomial `W_h` of the occupation numbers does not vanish on every admissible solution — a finite combinatorial statement about multisets on eight points, per `n_1`, with no horizon. Θ18.3 ("`W_h` has no kill rule") is the sign that this is the right obstruction to attack.

**Θ65.4 The hole-angle curve, and cycloids** `[P]`/`[D]`. Let the hole move: `f(φ) := W(φ)\,ρ(e^{iφ})`, `W(φ) = B + Ωe^{iφ} + Ω'e^{−iφ} + \tfrac i2Ξ_2(e^{2iφ} − e^{−2iφ})` a two-harmonic epicycle curve in the moment plane and `ρ(e^{iφ}) = e^{−2𝓛(φ)}` the tangent-product curve of the configuration (Θ64.1). The certificate samples `f` at the four corners, so by the stone on `μ_4`:
> **`H = Σ_{h^4=−1}f(h) = 4Σ_{l ∈ ℤ}(−1)^l\,\hat f(4l)`:** the alternating sum of the fourth harmonics of the hole-angle curve — aliasing at frequency `4`, the level of the reflection.
Where rolling circles do enter: the quarter turn is a rotation of the hole square, i.e. of the curve `f` by `π/2`, under which `(−1)^l\hat f(4l)` is invariant; the hole square itself is the four-cusped figure whose two-harmonic parametrisation `(\tfrac34e^{it} + \tfrac14e^{−3it})` is an astroid, and the doubling `σ ↦ σ^2` acts on the real hole chart `x = \tan\frac{φ−θ}2` by `x ↦ 2x/(1 − x^2)`, the tangent doubling, which is the Kummer descent of Θ30 and the Graeffe step of Θ58.1 on the chart. I do not see a cycloidal mechanism beyond these three identifications; the structural content is in Θ65.1–65.2. **The prize is not proved.**

---

## Θ66. The series from infinity toward zero: the two expansions of the hole series are complex conjugates, their half-sum is the chord energy (a real cosine series) and their half-difference is the parity (the square wave, the monodromy of the logarithm from `∞` to `0`); the certificate in its simplest real form `[P]` (2026-10-05; general, no cases)

**Θ66.1 Two expansions, one function** `[P]`. `ρ(h) = ∏_j(h − σ_j)/(h + σ_j)` has `ρ(∞) = 1` and `ρ(0) = (−1)^{n_1} = −1`. Expanding `−\tfrac12\logρ` from infinity (in `h^{−1}`) gives the hole series `𝓛_h^{∞} = Σ_{m \text{ odd}}P_mh^{−m}/m` (Θ64.1); expanding from zero (in `h`) gives `𝓛_h^{0} = Σ_{m \text{ odd}}P_{−m}h^{m}/m` with the negative power sums. On the circle `P_{−m} = \bar P_m` and `h^{m} = \overline{h^{−m}}`, so **the two expansions are complex conjugates**, and their difference is the monodromy of `\logρ` along a path from `∞` to `0`, which crosses the zeros `σ_j` and poles `−σ_j`: `𝓛^{∞} − 𝓛^{0} = 2i\operatorname{Im}𝓛^{∞} = i\tfrac π2(n_1 − 2N_h)`. Hence
> **`𝓛_h = E_h + i\tfrac π4(n_1 − 2N_h)`,  `E_h := \tfrac12(𝓛^{∞} + 𝓛^{0}) = Σ_{m \text{ odd}}\dfrac{\operatorname{Re}(P_mh^{−m})}{m} = \tfrac12Σ_j\log\Big|\cot\dfrac{θ_j − φ}2\Big|`,**
a real cosine series (the chord energy of the configuration to the hole), while the parity `N_h` (points on one side of the diameter) is the integer that the symmetric series cannot see and the path from infinity to zero records. Starting from infinity toward zero therefore **does** simplify the form: it separates the series into a real energy and an integer.

**Θ66.2 The certificate in real form** `[P]`. With `T_h := e^{−2E_h} = ∏_j|\tan\frac{θ_j − φ}2|` and the two relations `T_hT_{−h} = 1`, `N_h + N_{−h} = n_1`:
> **`H = (−i)^{n_1}Σ_{h}(−1)^{N_h}\,T_h\,W_h = (−i)^{n_1}\Big[(−1)^{N_1}\big(T_1W_1 − T_1^{−1}W_5\big) + (−1)^{N_3}\big(T_3W_3 − T_3^{−1}W_7\big)\Big]`:**
two positive magnitudes (the tangent products to the two diagonals), two parities (the counts across the two diagonals, mod `2`), and the four moment prefactors. The Pell logarithms are `\operatorname{Re}\,ℓ = \log(T_3/T_1) = 2(E_1 − E_3)`, `\operatorname{Re}\,ℓ̃ = \log(T_1T_3) = −2(E_1 + E_3)`, their imaginary parts the parities: the two `L`-values of Θ64.2 have real parts the energy difference and the energy sum of the two diagonals, and imaginary parts two bits. (Core₂): *for admissible `2`-power configurations the two energies, the two bits and the three moments never satisfy `(−1)^{N_1}(T_1W_1 − W_5/T_1) = −(−1)^{N_3}(T_3W_3 − W_7/T_3)`.* At torsion points every `T_h` is a `2`-adic unit (a ratio of chords of equal valuation), so the `2`-adic content of `H` sits entirely in the moment prefactors and in the cancellation between the two brackets — which is the content law again, now read as the interference of two real exponentials with signs.

**Θ66.3 From infinity toward zero in the horizon** `[P]`. The same phrase in the tower: at infinite horizon with the exponents `k` fixed the relation lattice is `k^⊥ ∩ ℤ^{n_1}`, the coset is the curve `t ↦ t^k`, the orbit sum is an integral along it, and the certificate is the one-variable polynomial `F(t) = Φ(t^k) = Σ_wc_wt^w`, `c_w = Σ_{α·k = w}Φ_α` (the exact-resonance fold, no modulus), which is nonzero for every configuration whose curve is not in `Z(Φ)`. Descending from infinity to the horizon `n` is the folding kernel `1/(1 + t^n) = Σ_{j≥0}(−1)^jt^{jn}`: `F(ζ_{2n}) = Σ_{r<n}ζ^r\,Σ_{j}(−1)^jc_{r+jn}`, the fold of the exact fold with the parity sign, and each halving of the horizon is one Graeffe step (Θ58.1) down to the hole `i`. From infinity the statement is trivial; the difficulty is entirely in the finitely many folds between the curve and the horizon, i.e. in the resonances `n \mid α·k` of the configuration's own exponents, which is the relation lattice once more. **The prize is not proved.**

---

## Θ67. Dictionary: the smooth domain translated into the relation lattice (Pontryagin duality `𝕋^{n_1} ↔ ℤ^{n_1}`) `[P]`/`[D]` (2026-10-05; general, no cases)

The torus `𝕋^{n_1}` is the character group of `ℤ^{n_1}`; a function on the torus is its coefficient array on `ℤ^{n_1}`; every smooth-domain notion used in this note has a lattice translation. `𝒩 ⊂ ℤ^{n_1}` is the support (Newton polytope) of `Φ_{n_1}`, `|α_j| ≤ 4`.

| smooth domain | relation lattice |
|---|---|
| the torus `𝕋^{n_1}` | `ℤ^{n_1}` (its character group) |
| a torsion coset `C = \{σ^α = χ(α)\}` | a sublattice `Λ` with a character `χ: Λ → μ_4`; `\dim C = n_1 − \operatorname{rank}Λ`, Haar mass of `C` `= 1/[ℤ^{n_1}:Λ]` |
| the Galois orbit of a configuration `k`, its Zariski closure | `Λ(k) = \{α : α·k ≡ 0 \bmod n/2\}`, `χ_k`; orbit size `= [ℤ^{n_1}:Λ(k)] = n/2` |
| the diagonal `\{(t, …, t)\}`; the curve `t ↦ t^k` | `Λ = \{|α| = 0\}`; `Λ = k^⊥` (horizon `∞`) |
| restriction `Φ|_C` | the fold `Φ_α ↦ a'_{[α]} = Σ_{β ∈ α + Λ}χ(β − α)Φ_β` on `ℤ^{n_1}/Λ` |
| `Φ|_C ≡ 0` (coset in the zero set) | `Φ ∈ \ker(\mathrm{fold}_Λ)`: finitely many linear conditions on the coefficient array |
| value `Φ(k)` | `Σ_{[α]}a'_{[α]}ζ^{[α]·k}`; (Core₂) `⟺` `\mathrm{fold}_{Λ(k)}Φ ≠ 0` (Θ26, Θ60) |
| the quarter turn `τ` (translation by `(i,…,i)`); the half turn; conjugation `σ ↦ σ^{−1}` | the character `α ↦ i^{|α|}` (weight); `α ↦ (−1)^{|α|}`; `α ↦ −α` (Hermitian symmetry `Φ_{−α} = \bar Φ_α`, `Φ` real) |
| admissibility (no coincident or antipodal pair) | `e_j − e_l ∈ Λ` only with `χ = ±i` (couples allowed) |
| the merge locus `σ_l = −σ_j` and the merge rule | `⟨e_j − e_l⟩`, `χ = −1`; `\mathrm{fold}_{⟨e_j−e_l⟩,−1}(Φ_{n_1}) = −c^2 ⊗ Φ_{n_1−2}`, a recursion between folds of different dimension |
| derivatives `σ_j∂_{σ_j}`; the Galois derivative `τ − 1`; the shadow derivation | multiplication by `α_j`; by `i^{|α|} − 1`; by a weighted degree |
| Lipschitz constant on the torus | `Σ_α|Φ_α|\,|α|_1` |
| the diagonal value at the hole, `−\tfrac43 8^{n_1−1}(n_1−1)^2(n_1+1)(n_1−3)` | `Σ_wζ_8^{w}\,Σ_{|α|=w}Φ_α` |
| equidistribution of the Galois orbit; its deviations | `Λ(k) ∩ [−A, A]^{n_1} = \{0\}`; the short vectors of `Λ(k)` (the stone, Θ61.1) |
| mean square over the orbit | `Q_k = Σ_{α ∈ Λ(k)}χ(α)A(α)`, `A` the autocorrelation (Θ63) |
| the one-point certificate's `≤ 8` zeros; its Newton polygon at a displacement | the width `[−2, 6]` of `𝒩` in the direction `e_l`; the slices of `𝒩` transverse to the merge lattice (Θ51) |
| the normal fan of `𝒩`; a face exposed by `ℓ` | tropical limits along one-parameter subgroups `t ↦ t^v`; the dominant part of `Φ` on `C_Λ` in direction `ℓ ∈ Λ^⊥` (Θ28) |
| aliasing of the hole-angle curve at frequency `4` | the sublattice `4ℤ` in the hole exponent (Θ65.4) |
| Kummer tower `σ ↦ σ^2`; Graeffe | `ℤ^{n_1} ↦ 2ℤ^{n_1}` (coarsening of the lattice, halving of the horizon) |

**Θ67.1 What the dictionary says about the open part** `[D]`. "The zero hypersurface contains no admissible torsion coset" (Θ60) reads: *for every admissible pair `(Λ, χ)`, the fold of the fixed finite array `Φ_{n_1}` along `Λ` with twist `χ` is not identically zero.* This is a finite linear-algebra statement per lattice — `Φ_{n_1}` not in the kernel of a specified linear map — with no horizon, no valuation, and the smooth domain reduced to its character group. The "no hidden symmetry" expectation of Θ60.2 reads: *the only lattices in whose kernel `Φ_{n_1}` lies are the inadmissible ones* (at `n_1 = 5`, the antipodal lattices, forced by `Φ_3 ≡ 0`). The collapse of Θ65 is the observation that for lattices admitting a `μ_8`-supported point with one vanishing chord per side, the fold's nonvanishing is witnessed by a single evaluation, the corner prefactor `W_h`. **The prize is not proved.**

---

## Θ68. The fractal tree: the `2`-adic tree of the circle's `2`-power torsion, the configuration as leaves, the lattice as branching and midpoints, the certificate as a tree functional, and the Kummer tower as the self-similarity `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ68.1 The tree** `[P]`. Two `2`-power torsion points `ζ^k, ζ^{k'}` are at `2`-adic distance `v(ζ^k − ζ^{k'}) = 2^{v_2(k − k')}` (`v(π) = 1`). The ultrametric tree: the root is the class of `1` (every `2`-power root of unity is `≡ 1 \bmod π`); at depth `1` the even and odd exponents separate; at depth `2` the odd exponents split into the classes `1` and `3 \bmod 4`; from depth `4` on, every node is a residue class `k \bmod 2^a` and splits into exactly two children `k \bmod 2^{a+1}` at depth `2^{a+1}`. Below the class-`1` node it is a **complete binary tree with levels at the powers of two** `4, 8, …, n`, the leaves at horizon `n` being the `n/2` admissible positions, and every subtree is a scaled copy of the whole: self-similar. Its boundary, the limit `n → ∞`, is `ℤ_2` (`κ = (k−1)/4`, Θ50.3), a Cantor set with Haar measure; a leaf at horizon `n` is a ball of `ℤ_2`.

**Θ68.2 Where things sit** `[P]`. The holes `μ_8 ∖ μ_4` and the axis points `μ_4` have even exponents: they branch off at the root, at distance `1` from every admissible point (which is why `v(σ − h) = 1` always and the deep-hole content is a constant `4n_1`). A point's antipode `−σ = ζ^{k+n}` is its **twin**: the two separate only at the last level, depth `n`. A quarter couple `σ, iσ` separates at depth `n/2`. A configuration is a set of `n_1` leaves; its pair depths `d_{jl}` are the levels of the branching nodes; its induced subtree is the merge tree; admissibility says no two leaves coincide and no two are twins.

**Θ68.3 The lattice on the tree** `[P]`. Pair relations `m(e_j − e_l)` are deep branchings. Linked and root relations use the **group structure of the boundary**: `e_a + e_b − 2e_c ∈ Λ` says `k_c` is the `2`-adic midpoint of `k_a, k_b` to the relevant depth, `pe_j − qe_l ∈ Λ` says `pk_j ≡ qk_l`. So the relation lattice is the tree together with the additive structure of `ℤ_2`: branching (ultrametric) plus midpoints (group). The midpoint units `θ_P` of Θ55.3 and the "chords first, midpoints second" of Θ56 are this.

**Θ68.4 The certificate on the tree** `[P]`/`[D]`. At five points, `v(G_5) = n + Σ_{j<l}d_{jl} + 20`: the sum of all pairwise branching levels, a Steiner-type functional of the induced subtree, plus constants (Θ49.4). For `n_1 ≥ 7` a deep twin pair contributes exactly `8` and then disappears (merge additivity, Θ52): the functional is not additive in the branching levels but recursive along the merge tree. In the one-point picture, `v(H(σ))` on the leaves is `Σ_{\text{zeros } z}(\text{depth of the branching between } σ \text{ and } z) + \text{const}`: a sum of tree distances to the eight zeros (Θ58), piecewise linear along every path, with the invisible zeros branching at the root and contributing constants.

**Θ68.5 The self-similarity is the Kummer tower** `[P]`. Squaring `σ ↦ σ^2` sends a leaf at horizon `n` to its parent at horizon `n/2`; the Kummer tower (Θ30), the Graeffe descent (Θ58.1) and the coarsening `ℤ^{n_1} ↦ 2ℤ^{n_1}` (Θ67) are all "go up one level", and the tree is invariant under it. The merge rule is "prune a twin pair" (`\operatorname{artanh}` is odd, Θ64.5). The "normal behaviour at infinity" on the tree: for leaves chosen at random (Haar on `ℤ_2`), the pair depth `d = 2^{v_2(κ − κ')}` has `\Pr(d ≥ 2^a) = 2^{−a}`, a scale-free law `\Pr(d ≥ x) ≍ 1/x` with infinite mean — the statistical signature of the fractal — so a random configuration's deepest pair dominates its pair sum, while for `n_1 ≥ 7` that deepest pair contributes only `8` to the certificate: the certificate is far more stable than the geometry of the configuration suggests, which is the content of deep-pair rigidity. **The prize is not proved.**

---

## Θ69. Why `\min` appears, what the tree can and cannot prove: the ultrametric calculus (unique minimum ⇒ nonzero; tie ⇒ parity), the "first unpaired level" criterion, and the parent recursion `Φ(σ) = Σ_ρσ^ρΦ_ρ(σ^2)` as the self-similarity `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ69.1 Why `\min`** `[P]`. On the tree, `v(x + y) ≥ \min(v(x), v(y))` with equality whenever `v(x) ≠ v(y)`: two terms branching at different depths cannot cancel. Every `\min` in this note is this: `v(σ_j − σ_l) = \min(d_j, d_l)` relative to a base point (the branching of two leaves is at the shallower of their two branchings from a third), `v(Σ_m c_mπ^m) = \min_m(m + n v_2(c_m))` (Θ50.2, no ties because the levels are distinct mod `n`), the Newton polygon `\min_r(v(a_r) + rd)` (Θ51.3), the chord energies `\min(d_{ab}, d_{cd})` (Θ54). **The tree decides nonvanishing exactly when the minimum is attained once.** When it is attained several times — a tie — the leading terms live in the residue field `𝔽_2`, where every unit is `1`, so the only question is whether the number of tied terms is odd. Ties are therefore parities, and the whole difficulty of the core is the list of ties.

**Θ69.2 The first-unpaired-level criterion** `[P]` (Θ53.3 restated on the tree). For a relation-free configuration, place the shadow's fold residues `r_α = α·k \bmod n/2`, `α ∈ S`, as leaves of the residue tree (levels `2^B`). At level `B` the residues fall into the classes mod `2^B`; `v(G'') ≥ 2^B` iff every class has an even number of residues. So
> **`v(G'')` is the first level of the residue tree at which some class is odd**, and a class at level `B+1` is a child of a class at level `B` split by the `(B+1)`-st binary digit of `α·k`.
Pairing at every level up to the horizon would need `α·k ≡ α'·k \bmod n/2` for partners `α ≠ α'`, i.e. a relation — so relation-free configurations are decided by the tree at a finite level. With relations the partners merge in the fold with the twist `χ`, and the merged coefficient `Σχ(·)G''_α` is what must be examined mod `ε`: this is the content `s_ε`, and the tree alone does not decide it.

**Θ69.3 The parent recursion (self-similarity on the certificate)** `[P]`. Writing every exponent as `α = 2β + ρ`, `ρ ∈ \{0,1\}^{n_1}`,
> **`Φ(σ) = Σ_{ρ ∈ \{0,1\}^{n_1}}σ^ρ\,Φ_ρ(σ^2)`,  `Φ_ρ(s) := Σ_βΦ_{2β+ρ}s^β`:**
the certificate at horizon `2n` is a sum over the `2^{n_1}` patterns of last binary digits of `2^{n_1}` universal components evaluated at the parent configuration `σ^2` at horizon `n` (whose points are admissible or merged: a quarter couple at the top has antipodal parents). This is the fractal's self-similarity acting on the certificate, and it is also the four-hole law one level down: `ρ_σ(h) = D(h)^2/\hat P_{σ^2}(i)`, the chords to `ζ_8` over the parents' chords to their own hole `i` (Θ49.3). It changes the object — the components `Φ_ρ` are not `Φ` — so it is a descent of data, not an induction on a single statement, exactly as Graeffe (Θ58.1).

**Θ69.4 Can the fractal prove the prize?** `[D]`. What it proves: everything decided by a unique minimum — the relation-free theorem, the deep-pair rigidity and depth coherence (Θ52–53), the chord-energy bounds (Θ54), merge additivity (prune a twin pair). What it does not: the ties. A tree proof of the core would be a rule computing, at every level and for every admissible lattice, the parity of the merged fold class — a cellular automaton on the residue tree driven by the carries of `α·k` — and showing it is never even at all levels. That rule exists tautologically (it is the fold), and its content is precisely "the twisted fold of `Φ_{n_1}` along an admissible lattice is never zero" (Θ60.1, Θ67.1). The fractal structure reduces the problem to parities and makes the reduction explicit; it does not remove the finite list. The place where the tree could still give a uniform argument is Θ69.3: if the components `Φ_ρ` of the parent recursion satisfied a closed system under the merge rule, the top-level parities would follow from the parents' by a universal rule and the induction would run down the tree from the census horizons. That closed system is not established. **The prize is not proved.**

---

## Θ70. The closed system of the parent recursion: moments and chord squares are parity-homogeneous over the parents, the components obey an explicit merge rule, the holonomy factors through three levels of the tower (secants, cosecants, cotangents of the doubled angles), and the top fold is the union of the shifted parent folds of the components — disjoint exactly when the configuration has no `\{0, ±1\}`-relation `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ70.0 Setting.** Parents `s_j := σ_j^2` (horizon `n/2`... i.e. the configuration one level up the tree), parity patterns `ρ ∈ \{0,1\}^{n_1}`, `Φ(σ) = Σ_ρσ^ρΦ_ρ(s)` (Θ69.3). Since every monomial of `Φ` has `|α| ≡ 2 \bmod 4`, only even `|ρ|` occur.

**Θ70.1 Parity-homogeneity** `[P]`. `y_j = σ_j\,a_j`, `z_j = σ_j\,b_j` with `a_j = (1 + s_j)/s_j`, `b_j = i(s_j − 1)/s_j` parent functions, hence **`e_k(y) = Σ_{|ρ|=k}σ^ρ\,a^ρ`, `e_k(z) = Σ_{|ρ|=k}σ^ρ\,b^ρ`**: the `k`-th moment has parity exactly `k`. The chord square to a hole splits by subsets: with `𝒫_h(s_T) := ∏_{j∈T}(h^2 + s_j)` (the parents' chords to `−h^2 ∈ \{∓i\}`),
> **`D(h)^2 = ∏_j(h − σ_j)^2 = Σ_ρ(−2h)^{|ρ|}\,σ^ρ\,𝒫_h(s_{[n_1]∖ρ})`.**
So in the polynomial four-hole law `Φ∏s_j = \tfrac{i^{n_1}}8Σ_hW_hD(h)^2𝒫_h(s)` every ingredient has an explicit parity decomposition over the parents, and `Φ_ρ(s)` is a finite convolution over `𝔽_2^{n_1}` (with carries `σ^ρσ^{ρ'} = σ^{ρ Δ ρ'}s^{ρ∩ρ'}`) of the moment components (parities `≤ 4`) with the subset chord products. This is the closed system.

**Θ70.2 The merge rule on components** `[P]`. A merge `σ_l = −σ_j` is a coincidence of parents `s_l = s_j = s`. Collecting `(ρ_j, ρ_l) ∈ \{0,1\}^2` in `Φ(…, σ_j, −σ_j, …) = −c_j^2Φ_{n_1−2}` (with `c_j = s + s^{−1}` a parent function):
> **`Φ_{(ρ̄,1,0)} = Φ_{(ρ̄,0,1)}`  and  `Φ_{(ρ̄,0,0)} − s\,Φ_{(ρ̄,1,1)} = −(s + s^{−1})^2\,[Φ_{n_1−2}]_{ρ̄}`  at `s_j = s_l = s`,**
for every pattern `ρ̄` of the remaining coordinates: the components of the `n_1`-certificate at coincident parents combine two at a time into the components of the `(n_1 − 2)`-certificate. The system is closed under merges.

**Θ70.3 The holonomy through the tower** `[P]`. `(h − σ)^2/(h^2 + σ^2) = 1 − \sec(θ − φ)` for `h = e^{iφ}`, so `D(h)^2/𝒫_h(s) = ∏_j(1 − \sec(θ_j − φ)) = −ρ_σ(h)\,\hat ρ_{s}(h^2)`, where `\hat ρ_s(x) = ∏_j(x − s_j)/(x + s_j)` is the **parents' Cayley cocycle at the parents' hole `h^2 = ±i`**. Iterating once more, `\hat ρ_s(i) = −∏_j(1 − \csc 2θ_j)/\hat{\hat ρ}_{s^2}(−1)` and `\hat{\hat ρ}_{s^2}(−1) = i^{n_1}∏_j\cot 2θ_j`, whence
> **`ρ(h_1) = i^{n_1}\,\dfrac{∏_j\big(1 − \sec(θ_j − \tfrac π4)\big)\,∏_j\cot 2θ_j}{∏_j(1 − \csc 2θ_j)}`,**
which indeed equals `i^{n_1}∏_j\tan\frac{π/4 − θ_j}{2}` (one-variable check: `(1 − \sec x)\cot x/(1 − \csc(2x + \tfrac π2)) = −\tan\frac x2`). The level-`4` holonomy is a product of three trigonometric products of the configuration, one per level of the squaring tower: secants to the diagonal, cosecants of the doubled angles, cotangents of the doubled angles. This is the Kummer tower (Θ30), the self-similarity of Θ68.5, written on the smooth domain.

**Θ70.4 The top fold is the union of shifted parent folds** `[P]`. For `α = 2β + ρ`, `α·k = 2β·k + ρ·k`, so the fold class of `α` at the top is the fold class of `β` at the parents, shifted by `ρ·k`. Two patterns `ρ, ρ'` land on the same top classes iff `(ρ − ρ')·k ≡ 0 \bmod n/2`, i.e. iff `ρ − ρ' ∈ \{−1, 0, 1\}^{n_1}` is a relation of the configuration. Hence:
> **if the configuration has no relation with coefficients in `\{−1, 0, 1\}`, then the top fold is the disjoint union over `ρ` of the parent folds of the components `Φ_ρ`, and `Φ(σ) ≠ 0 ⟺ Φ_ρ(s) ≠ 0` for some `ρ`.**
With `\{0,±1\}`-relations the components mix on the shared classes, and the mixing is exactly the fold along those relations.

**Θ70.5 Assessment** `[D]`. The closed system exists and is explicit (Θ70.1–70.2), but it is a descent of data, not an induction on one statement: the components `Φ_ρ` are new universal polynomials, and the top statement reduces to a statement about all of them at the parents (Θ70.4), with the `\{0,±1\}`-relations as the obstruction to disjointness. What it yields: the parity-homogeneity of the moments (one line), the merge rule on components, the three-level trigonometric factorisation of the holonomy, and the clean criterion of Θ70.4. What it does not yield: a reduction of the admissible-lattice list; the `\{0, ±1\}`-relations are the same linked and root relations as before, now seen as the mixing of parity components. **The prize is not proved.**

---

## Θ71. The four holes: why four, their symmetry, how they link rungs and folds, which point they fold into, and the two centers of gravity `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ71.0 Question.** Why are there four holes, what is their symmetry, how do they transfer across rungs and folds, into which point do they fold, what is the center of gravity, and is it the accident that carries over from rung to rung?

**Θ71.1 Why four: three readings of one set** `[P]`. The holes are the roots of `x^4 + 1`, `h ∈ μ_8 ∖ μ_4`. (i) *Galois.* The configuration lies in the coset `ζμ_{n/2}` (`k ≡ 1 \bmod 4`); the automorphisms of `K = ℚ(ζ_{2n})` that preserve the coset and fix `K_0 = ℚ(ζ_{n/2})` form `Gal(K/K_0) = ⟨τ⟩ ≅ ℤ/4`, `τ(σ) = iσ`, which on a term `W_hρ(h)` is the quarter turn of the hole relative to the configuration, `h ↦ −ih`; the holes are the orbit of one hole and the four-hole law is `H = Tr_{K/K_0}(W_{h_1}ρ(h_1))` (Θ49). Four is `[K : K_0]`, the two Kummer steps of "level 4". (ii) *Pell.* With `y = 2\cos θ`, `z = −2\sin θ` the circle is `y^2 + z^2 = 4`, so `y^2 = 2` forces `z^2 = 2`: the holes are the four points `(y, z) = (±\sqrt2, ±\sqrt2)`, the vertices of the hole square (Θ25.2), one per pair of Pell signs `(s, s') ∈ \{±\}^2` (`ζ_8 ↦ (+,−)`, `ζ_8^3 ↦ (−,−)`, `ζ_8^5 ↦ (−,+)`, `ζ_8^7 ↦ (+,+)`), each hole the common zero of one factor of `L_±(y)` and one factor of `L̃_±(z)`. Four is `2 × 2`, the Klein group of Pell signs, which is `Gal(ℚ(ζ_8)/ℚ)`. (iii) *Tower.* `x^4 = −1` is the reflection `t^n = −1` of the ring `ℤ[t]/(t^n + 1)` at the base rung `n = 4`: the holes are the odd points of `μ_8`, the whole configuration space of the base rung, and `ℤ[ζ_8] = ℤ[t]/(t^4 + 1)` is the bottom of the tower of rings. The four-hole law evaluates the configuration of horizon `n` from the four points of horizon `4`; four is `φ(8)`, the fibre of two squarings over `−1`. The three readings are one set because `ℤ/4` (relative rotation), `(ℤ/2)^2` (absolute Pell signs) and `μ_8 ∖ μ_4` (base rung) are three descriptions of the same square.

**Θ71.2 Symmetry** `[P]`. The symmetry of the holes relative to the configuration is the dihedral group of the square, order eight. Its rotations are `Gal(K/K_0) = ⟨τ⟩`, which acts on the moments by `(y, z) ↦ (z, −y)` and cycles the sign pairs `(+,−) → (−,−) → (−,+) → (+,+)`; its reflections come from complex conjugation `(y, z) ↦ (y, −z)`, which exchanges the two level-4 classes `k ≡ 1` and `k ≡ 3 \bmod 4` and is therefore a symmetry of (Core₂), not of one class. The absolute Galois group of the class, `\{ζ ↦ ζ^u : u ≡ 1 \bmod 4\}`, acts on the holes only through `u \bmod 8 ∈ \{1, 5\}`, i.e. through the antipode `h ↦ −h = τ^2`: the full rotation is visible only relatively, which is why the four-hole law is a relative trace. The hole moments are
> **`Σ_{h^4=−1} h^m = 4(−1)^{m/4}[4 \mid m]`:**
the barycenter of the square is `0`, and the four-hole sum keeps exactly the frequencies divisible by four with the sign of the reflection (Θ65, `H = 4Σ_l(−1)^l\hat f(4l)`). This is the stone of Θ61.1, `Σ_{m \text{ odd}} e(ma/2n) = n(−1)^{a/n}[n \mid a]`, at `n = 4`: the four-hole law is the stone of the base rung, the full trace `Tr_{K/ℚ}` is the stone of the horizon rung, and the tower of traces joins them.

**Θ71.3 Transfer across folds and rungs** `[P]`. (a) *Down the tower.* `Tr_{K/K_0} = Tr_{K_1/K_0} ∘ Tr_{K/K_1}` with `K_1 = ℚ(ζ_n) = K^{τ^2}`. The inner trace pairs antipodal holes: since `ρ(−h) = 1/ρ(h)`,
> **`W_hρ(h) + W_{−h}ρ(−h) = W_hρ(h) + W_{−h}/ρ(h)`,**
the Pell shape `b ± \sqrt2 a` and the `TW − W'/T` form of Θ66.2; the outer trace adds the two pair-terms, indexed by the parent holes `h^2 = ±i`. The hole equation descends with the parent map `σ ↦ σ^2` as `x^4 = −1 → x^2 = −1 → x = −1 → x = 1`: four holes, two parent holes (the axis points `±i`, the zeros of the parent chord products `𝒫_h` of Θ70.1), one grandparent hole `−1`, the unit at the fourth step. First answer to "which point": **under two squarings the four holes fold into `−1`**, the reflection point of the base rung, and under a third into `1`. (b) *Across rungs.* The holes are the same four points at every rung (`ℚ(ζ_8) ⊂ K` for all `n ≥ 4`): the configuration moves, the holes do not. What the rung changes is the depth of the holes below the `2`-adic center: `v_π(h − 1) = v_π(ζ^{n/4} − 1) = n/4`, while `v_π(σ_j − 1) = 1` and `v_π(σ_j ∓ h) = 1` for every `j` and every hole (`k_j ∓ n/4` is odd). In the tree of Θ68 the holes sit in the class-`0` subtree at depth `n/4`, the configuration in the class-`1` subtree, and the two subtrees meet at the root: every hole sees every configuration point from the root, uniformly, which is why `ρ(h)` is a unit at every hole and why the holes are the `2`-adic point at infinity of the configuration (the archimedean counterpart is the series from infinity, Θ66.1). Second answer to "which point": **`2`-adically the four holes are one point, the center `1`, down to depth `n/4`**, where they split into four; the configuration leaves `1` already at depth `1`. Doubling the horizon doubles the holes' depth and squares the uniformizer: `(ζ_{2n} − 1)^2 = (ζ_n − 1) − 2(ζ_{2n} − 1)`, so `π_n^2 = π_{n/2}·\text{unit}`.

**Θ71.4 The two centers of gravity and the hole series at the center** `[P]`. The center of gravity of Θ50.2 is the point `1` of the torsion circle, `(y, z) = (2, 0)`, where the curve `t ↦ (t^{k_j})` collapses the whole configuration; it is also the `2`-adic center, `π = t − 1` being the uniformizer and all of `μ_{2^∞}` reducing to `1` in the residue field `𝔽_2`. The archimedean center of gravity of the hole square is `0`. On the holes `h^{−2} = −h^2`, so the corner prefactor is the cubic `W(h) = B + Ωh + iΞ_2h^2 − Ω'h^3` with integral coefficients (Θ17.2). Expand the corner curve `f(h) = W(h)ρ(h)` at the `2`-adic center with the configuration in place, `f(h) = Σ_m a_m(h − 1)^m`: from `(h − σ)/(h + σ) = (1 − σ)/(1 + σ) − 2σΣ_{r ≥ 1}(−1)^r(h − 1)^r/(1 + σ)^{r+1}` the coefficients satisfy `v(a_0) = 0` (`ρ(1) = (−i)^{n_1}∏\tan(θ_j/2)` times `W(1)`) and `v(a_m) ≥ \min(0, n − 1 − m)`, so the series converges at the holes (`v((h − 1)^m) = mn/4`) and
> **`H = Σ_{m ≥ 0} μ_m\,a_m`,  `μ_m := Σ_{h^4=−1}(h − 1)^m ∈ ℤ`,  `Σ_m μ_m x^m = \dfrac{4(1 + x)^3}{(1 + x)^4 + x^4}`**
(`Σ_h 1/(u − hx) = ∂_u\log∏_h(u − hx) = ∂_u\log(u^4 + x^4)` at `u = 1 + x`). The hole moments at the center are universal integers, the same at every rung: `μ_0, …, μ_8 = 4, −4, 4, −4, 0, 16, −56, 136, −272`, and since `(1 + x)^4 + x^4 = 1 + 2x(2 + 3x + 2x^2 + x^3)`,
> **`v_2(μ_m) ≥ 2 + ⌈(m − 3)/4⌉`:**
a `2`-adic geometric series with ratio `2^{−1/4}` per Taylor order, which is exactly `|h − 1|`, times the factor `4` of the four-fold sum. The generating function joins the centers: at `x = 0` it is `μ_0 = 4`, the four holes folded into the `2`-adic center `1`; at `x = −1` it is `Σ_h h^{−1} = 0`, the archimedean center; at `x = 1` it is `Σ_h 1/(2 − h) = 32/17`, `17 = N(2 − ζ_8) = 2^4 + 1`. The rung enters `H = Σμ_ma_m` only through the scale `v_π = n·v_2` of the universal integers `μ_m` and through the configuration's Taylor coefficients `a_m` at the current rung.

**Θ71.5 The certificate at the center** `[P]`. `G'' = G/2 ∈ ℤ[ζ]` gives `v_π(H) = v_π(G) + 3n − 4n_1 ≥ 4n − 4n_1`, and `v_π(μ_ma_m) ≥ n·v_2(μ_m) + \min(0, n − 1 − m) ≥ 4n` for `m ≥ 8` and `n ≥ 16`. Hence the first eight terms of the hole series cancel among themselves:
> **`4(a_0 − a_1 + a_2 − a_3) + 16a_5 − 56a_6 + 136a_7 ≡ 0 \pmod{π^{4n − 4n_1}}`,**
and whenever `v_π(G'') = 4n_1 + \text{ord}_{t=1}T` (Θ33.3, trivial small lattice; and for five points by Θ49.4, `\text{ord}T = Σ_{j<l}d_{jl}`),
> **`\text{ord}_{t=1}T = v_π\big(Σ_m μ_ma_m\big) − 4n`,  the first eight terms cancelling modulo `π^{4n}`.**
The shadow order of Θ33 is the order of the hole series beyond its forced cancellation, and (Core₂) is the statement that `Σ_mμ_ma_m ≠ 0`: a `2`-adic series in the universal hole moments whose coefficients are the center-of-gravity Taylor data of the configuration, truncated at the horizon (terms with `n·v_2(μ_m) > v_π(H)` are invisible, so at a fixed rung the certificate is a finite sum of the first `≈ 4\,\text{ord}T/n + 11` coefficients). This is the four-hole law written as the geometric series over the rung that Θ61 and Θ64 asked for: ratio `2^{−1/4}` per order, universal numerators, the horizon only as the scale.

**Θ71.6 Is this the accident that carries over?** `[D]`. It is not an accident; it is one fact with two faces. `μ_{2^∞}` is a pro-`2` group: on the archimedean face every nontrivial character has zero mean (the stone, the hole moments `Σ_hh^m = 0` for `4 ∤ m`, barycenter `0`); on the `2`-adic face `2` is totally ramified and the whole group reduces to the single point `1` (residue field `𝔽_2`, "mod `2` everywhere"), the holes being the first nontrivial fibre at depth `n/4 = v_π(2)/4`, `(h − 1)^4 ∼ 2`. Both faces hold verbatim at every rung; the rung changes only the scale `n` of the `2`-adic face. What carries over, rung to rung, is therefore: the hole moments `μ_m` unchanged, their `π`-adic size multiplied by the rung, the uniformizer squared, the configuration descended by the parent map (Θ70). What is particular is not the holes but the data they are paired with: the Taylor coefficients `a_m` of `Wρ` at the center, which carry the configuration's chords through `ρ` and its projected moments through `W` (`ê_1, ẽ_1` are the centers of gravity of the two projections, `e_2, e_3` their inertia and skewness, all entering `W` linearly). The diagonal value of Θ62.2 is `Σ_mμ_ma_m` at the collapsed configuration, nonzero for `n_1 ≥ 5`; (Core₂) is the statement that along an admissible coset the data `(a_m)` never lands in the kernel of the pairing with `(μ_m)` modulo the horizon. The finite list of Θ60 and Θ63 is unchanged by this. What Θ71 adds is that the horizon-dependence of the four-hole law is entirely the scale factor `n` on one universal integer sequence, and that the eight-term forced cancellation is the point where the configuration's data first meets the holes. **The prize is not proved.**

---

## Θ72. The center-of-gravity coefficients `a_m` as a general series: cross-ratios to the antipode, three forms of one expansion, the dual moments, and the hole side in closed form `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ72.0 Setting.** Θ71.4 wrote `H = Σ_mμ_ma_m` with `f(h) = W(h)ρ(h) = Σ_ma_m(h − 1)^m`, `W(h) = B + Ωh + iΞ_2h^2 − Ω'h^3` the cubic interpolant of the moment prefactor on the holes (Θ17.2: `B = 2(β + β̃)`, `Ω = A + iÃ`, `Ω' = A − iÃ` with `A := α + β̃ê_1`, `Ã := α̃ + βẽ_1`, `Ξ_2 = αẽ_1 + α̃ê_1`). Here the `a_m` are worked out as one general series, with no condition on the configuration beyond `σ_j ≠ ±1`.

**Θ72.1 The holonomy at the center is a product of cross-ratios** `[P]`. For every point,
> **`\dfrac{(h − σ_j)/(h + σ_j)}{(1 − σ_j)/(1 + σ_j)} = [h, 1; σ_j, −σ_j] = 1 + δ_j(h)`,  `δ_j(h) = \dfrac{2σ_j(h − 1)}{(1 − σ_j)(h + σ_j)}`,**
the cross-ratio of the hole and the center with respect to the point and its antipode; in angles `1 + δ_j = \tan\frac{θ_j − φ}{2}/\tan\frac{θ_j}{2}`. Hence `ρ(h) = ρ(1)∏_j(1 + δ_j(h))` with `ρ(1) = ∏_j\frac{1 − σ_j}{1 + σ_j} = (−i)^{n_1}∏_j\tan\frac{θ_j}2`, a unit, and `v(δ_j(h)) = n − 2 + v(h − 1)`: the `2`-adic smallness of every cross-ratio minus one is the factor `2` and the depth of the hole below the center. Put `u_j := (1 − σ_j)^{−1}`, `w_j := (1 + σ_j)^{−1}` (the reciprocal chords to the center and to the grandparent hole `−1`; `u_j^{−1} + w_j^{−1} = 2`, `u_j − w_j = 2σ_ju_jw_j`). Then `1 + δ_j(1 + ε) = (1 + εu_j)/(1 + εw_j)`, so with
> **`C(ε) := \dfrac{ρ(1 + ε)}{ρ(1)} = ∏_{j=1}^{n_1}\dfrac{1 + εu_j}{1 + εw_j} = Σ_{k ≥ 0}c_kε^k`**
the certificate's center data are `c_k` and the four prefactor numbers.

**Θ72.2 Three forms of `c_k`** `[P]`. (E) *Symmetric functions:* `c_k = Σ_{a+b=k}(−1)^b\,e_a(u)\,h_b(w)`, elementary in the center chords over complete in the antipodal chords. (S) *Subsets and compositions:* expanding `δ_j(1 + ε) = Σ_{r ≥ 1}(−1)^{r−1}2σ_ju_jw_j^{\,r}ε^r`,
> **`c_k = Σ_{T ⊆ [n_1]}\;Σ_{r ∈ ℤ_{≥1}^{T},\,|r| = k}\;∏_{j ∈ T}\dfrac{(−1)^{r_j − 1}\,2σ_j}{(1 − σ_j)(1 + σ_j)^{r_j}}`,  `v\big(\text{term}(T, r)\big) = |T|(n − 1) − k`,**
so `c_0 = 1`, `v(c_k) ≥ n − 1 − k` for `k ≥ 1`, and the `t`-point layer sits at `t(n − 1) − k`: the center expansion is Θ70.1's subset splitting at the center, one factor `2` per point used. (L) *Logarithm:* with the **center sums**
> **`S_r := Σ_j\big[(1 − σ_j)^{−r} − (1 + σ_j)^{−r}\big] = Σ_j(u_j^r − w_j^r)`,  `v(S_r) ≥ n − r − 1`,**
`\log C(ε) = Σ_{r ≥ 1}(−1)^{r−1}S_rε^r/r`, so `c_k = Σ_{λ ⊢ k}∏_r\big((−1)^{r−1}S_r/r\big)^{m_r}/m_r!` (complete Bell polynomials). In angles `S_r = 2^{−r}Σ_je^{−irθ_j/2}\big[i^r\csc^r\tfrac{θ_j}2 − \sec^r\tfrac{θ_j}2\big]`, `S_1 = iΣ_j\csc θ_j` (the cosecant sum of Θ70.3). (E) shows the finite degree, (S) the integrality and the valuations, (L) the exponential structure; they are one series.

**Θ72.3 The coefficients `a_m`** `[P]`. `W(1 + ε) = Σ_{s=0}^3W_sε^s` with
> `W_0 = B + 2iÃ + iΞ_2`, `W_1 = −2A + 4iÃ + 2iΞ_2`, `W_2 = −3A + 3iÃ + iΞ_2`, `W_3 = −A + iÃ`,
and therefore
> **`a_m = ρ(1)\,\big(W_0c_m + W_1c_{m−1} + W_2c_{m−2} + W_3c_{m−3}\big)`,  `m ≥ 0`, `c_{<0} = 0`,**
with `c_k` in any of the three forms of Θ72.2. In particular `a_0 = ρ(1)W_0`, and `v(a_m) ≥ \min_s\big(v(W_s) + \min(0, n − 1 − (m − s))\big)`.

**Θ72.4 The hole side in closed form and the pairing** `[P]`. Let `ν_k := Σ_{h^4=−1}W_h(h − 1)^k = Σ_sW_sμ_{k+s}` (the `W`-weighted hole moments). With `μ^{(r)}_k := Σ_hh^r(h − 1)^k ∈ ℤ` and `Σ_hh^r/(X − h) = −4X^{r−1}/(X^4 + 1)` for `r = 1, 2, 3` (from `Σ_hh^a = 4(−1)^{a/4}[4 \mid a]`),
> **`Σ_kμ^{(0)}_kx^k = \dfrac{4(1 + x)^3}{D(x)}`,  `Σ_kμ^{(r)}_kx^k = \dfrac{−4(1 + x)^{r−1}x^{4−r}}{D(x)}`  (`r = 1, 2, 3`),  `D(x) = (1 + x)^4 + x^4`,**
so `v_2(μ^{(r)}_k) ≥ 2 + ⌈(k − 3)/4⌉` for all four `r`, and
> **`N(x) := Σ_kν_kx^k = \dfrac{4\big[B(1 + x)^3 − Ωx^3 − iΞ_2x^2(1 + x) + Ω'x(1 + x)^2\big]}{(1 + x)^4 + x^4}`,**
a cubic in the four prefactor numbers over the universal denominator (`N(0) = 4B`, `N(−1) = 4Ω`, `N(1) = 4(8B − Ω − 2iΞ_2 + 4Ω')/17`). The four-hole law is the pairing of the two series:
> **`H = Σ_mμ_ma_m = ρ(1)\,Σ_{k ≥ 0}c_k\,ν_k`,  `v(c_kν_k) ≥ (n − 1 − k) + n\big(2 + ⌈(k − 3)/4⌉\big) + v_W`  (`k ≥ 1`),  `v_W := \min(v(B), v(Ω), v(Ω'), v(Ξ_2))`,**
the `k = 0` term being `4Bρ(1)`. Per step in `k` the terms gain `n/4 − 1` in valuation: the geometric series of Θ71 with the configuration's chords on one side (`c_k`, through `u, w`) and its moments on the other (`ν_k`, through `B, Ω, Ω', Ξ_2`), joined only by the index `k`. The forced cancellation of Θ71.5 reads: the terms with `v(c_kν_k) < v(H)` sum to zero modulo `π^{v(H)}`, `v(H) ≥ 4n − 4n_1`.

**Θ72.5 The center sums are the dual moments** `[P]`. Let `M_s := Σ_{a \text{ odd},\,0 < a < 2n}a^s\,P_a`, `P_a = Σ_jσ_j^a` (the stone of Θ61.1 with `ψ(x) = x^s`), and `Λ(y) := Σ_j\big[(1 − σ_je^y)^{−1} − (1 + σ_je^y)^{−1}\big]`, so `Λ(0) = S_1` and, from `U' = U^2 − U` for `U = (1 − σe^y)^{−1}`, `Λ^{(s)}(0) = Σ_{b=1}^{s+1}(−1)^{s+1−b}(b − 1)!\,S(s+1, b)\,S_b` (Stirling numbers of the second kind). From `Σ_{a=0}^{2n−1}e^{ay}σ^a = (1 − e^{2ny})/(1 − σe^y)` and its odd part,
> **`Σ_{a \text{ odd}}e^{ay}P_a = \tfrac12(1 − e^{2ny})\,Λ(y)`,  hence  `M_s = −\tfrac12Σ_{i=1}^{s}\binom si(2n)^i\,Λ^{(s−i)}(0)`,**
`M_1 = −nS_1`, `M_2 = −2n(S_2 − S_1) − 2n^2S_1`, and in general `S_s = −M_s/(n\,s!) + (\text{lower } S, M)`: a triangular change of basis between the center sums and the frequency-weighted odd moments, with the horizon as the scale. So the two expansions of `\log ρ` (Θ64, Θ66) are Fourier duals: from infinity the odd moments carry the weight `1/m` (`Σ_{m \text{ odd}}P_mh^{−m}/m`), at the center they carry the weights `a^s`, the divergent derivative series of the first being regularised by the finite horizon through the factor `(1 − e^{2ny})`, which is the folding kernel of Θ66.3 in this variable `[D]`.

**Θ72.6 What the series says** `[D]`. The certificate is `ρ(1)Σ_kc_kν_k`: a unit times a bilinear pairing of the chord series `C(ε) = ∏_j[1 + ε, 1; σ_j, −σ_j]` (products of cross-ratios to the antipodes, expanded at the center) with the moment series `N(x)` (a cubic in `B, Ω, Ω', Ξ_2` over `(1 + x)^4 + x^4`). The horizon enters `c_k` through the chords, `ν_k` through the scale `n` only, and the pairing through the cut-off `v(H)`. Everything in Θ72 is an identity; (Core₂) is the nonvanishing of the pairing on admissible cosets, and the merge rule is the statement that at `σ_l = −σ_j` the two cross-ratios are reciprocal, `(1 + δ_j)(1 + δ_l) = 1`, so `C` drops to the configuration without the pair. **The prize is not proved.**

---

## Θ73. The quantum-field-theory framing of the open core: a hierarchical fermionic gas with a `ℤ/4` Gauss law, its anomaly is the different, its mass gap is deep-pair rigidity, its index is the Parseval integer, and what the framing does and does not say `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ73.0 Question.** What does the framing of quantum field theory say for the open core, (Core₂): `Φ_{n_1} ≠ 0` at every admissible `2`-power torsion configuration?

**Θ73.1 The dictionary** (identities `[P]`, names `[D]`).
- *Particles and action.* The `n_1` points are charges on the circle; each point with its antipode (`τ^2`-orbit) is a dipole. Archimedean action: `\log|ρ(h)| = Σ_j(\log|h − σ_j| − \log|h + σ_j|)`, the two-dimensional Coulomb (log-gas) potential of the dipoles at the test charge `h` (the chord energy `E_h` of Θ64). `2`-adic action: by Θ49.4, with `d_{jl} = 2^{v_2(k_j − k_l)} = 1/|k_j − k_l|_2`,
> **`|G_5|_2 = 2^{−1 − 20/n}\,\exp\big(−\tfrac{\ln 2}{n}Σ_{j<l}1/|k_j − k_l|_2\big)`:**
the Boltzmann weight of a hierarchical gas with the `1/r` potential in the `2`-adic distance at inverse temperature `\ln 2/n`. Not a power law, so not conformal: a massive theory, consistent with the mass gap below.
- *Boundary conditions and sectors.* `t^n = −1` is the antiperiodic (fermionic) boundary condition on the circle of length `n`; the sign `(−1)^{α·k/n}` of the stone Θ61.1 is the fermion parity of a winding; the relation lattice `Λ_n(k)` is the set of winding sectors; the stone itself is the Poisson resummation momentum ↔ winding; the two expansions of `\log ρ` (from infinity with weights `1/m`, at the center with weights `a^s`, Θ64/Θ72.5) are the two channels of the modular `S`-transformation; "mod `2` everywhere" is `(−1)^F`.
- *Gauge and global symmetry.* The quarter turn `τ` is a `ℤ/4` gauge symmetry; the four-hole law `H = Tr_{K/K_0}` is the Gauss-law projection onto the neutral sector; the selection law Θ17.3 (a `k`-substitution layer pairs only with hole frequency `−k \bmod 4`) is charge conservation mod `4`; `τ^2` (the antipode) is its center; the Klein group of Pell signs is a global symmetry; complex conjugation is charge conjugation, exchanging the sectors `k ≡ 1` and `k ≡ 3 \bmod 4`.
- *Supersymmetry.* `C(ε) = ∏_j(1 + εu_j)/(1 + εw_j)` (Θ72.1) is a graded partition function: the chords to the center `u_j` are fermionic (elementary symmetric functions, antisymmetrised), the chords to `−1`, `w_j`, bosonic (complete symmetric functions, symmetrised); `c_k` are the supersymmetric complete functions `h_k(u/w)`; the merge rule `(1 + δ_j)(1 + δ_l) = 1` at `σ_l = −σ_j` is the cancellation of a boson–fermion pair, and `G_{n_1}(…, y, −y) = −c^2G_{n_1−2}` is the decoupling of a supersymmetric pair leaving the square of its Pell norm.
- *Renormalisation group.* The Kummer tower is Dyson's hierarchical model: the `2`-adic tree of Θ68 is the Bruhat–Tits tree (the `p`-adic AdS bulk), the torsion configuration lives on its boundary `ℤ_2`, pair depths are branching levels, and squaring is exact decimation. The universal polynomial `Φ_{n_1}` is the same at every rung: it sits at the fixed point; the configuration data flow by the parent map; the parent recursion Θ69–70 is the RG map on the `2^{n_1}` block variables, and the `\{0, ±1\}`-relations are the marginal couplings that mix them. Deep-pair rigidity Θ52 is the mass gap: beyond the correlation length `C(n_1) = 64n_1 + 520` (in depth units) a pair decouples exactly, contributing `8`. The geometric series over rungs (Θ71–72, ratio `2^{−1/4}` per order) is the hierarchical free-energy sum.
- *Localisation and index.* The residue form Θ50.1 is localisation of the hole integral onto the fixed loci (holes and antipodes), the divided difference `F[σ_1, …, σ_{n_1}]` its equivariant form. The Parseval integer `Q_k = Σ_r|a_r'|^2 ∈ ℤ_{≥0}` (Θ63) is a deformation invariant: it depends only on the short-relation type and not on the horizon, exactly as an index does.
- *Anomaly* `[P]`. The Gauss law forces a cancellation whose size is the different. `O_K = O_{K_0}[ζ]` with minimal polynomial `x^4 − q`, so `𝔇_{K/K_0} = (4ζ^3) = (4)`, `v_𝔓(𝔇) = 2n`, and (Serre, *Local Fields* III §3) `Tr_{K/K_0}(𝔓^a) = 𝔭_0^{⌊(a + 2n)/4⌋}`. Since `H = Tr_{K/K_0}(W_{h_1}ρ(h_1))` with `ρ` a unit,
> **`v_π(H) ≥ 4⌊(v(W_{h_1}) + 2n)/4⌋ ≥ v(W_{h_1}) + 2n − 3`:**
two of the four powers `n` in `v(H) ≥ 4n − 4n_1` (Θ71.5) are the anomaly of the `ℤ/4` orbifold, with no reference to the configuration; the remainder is dynamics.
- *Infinity.* `n → ∞` is the thermodynamic limit: the concentration theorem Θ61–62 is self-averaging (only the zero-winding sector survives, the certificate at a generic conjugate tends to its diagonal value), the Gaussian fixed point the user calls "normal".

**Θ73.2 What the framing says about the open core** `[D]`. In this language (Core₂) is the nonvanishing of a finite-volume, twisted (fermionic boundary condition, `ℤ/4`-projected) partition function with signs, in the strongly coupled sector where every pair depth is below the correlation length. Field theory knows five mechanisms for nonvanishing, and the banked results are exactly these five:
1. *Cluster decomposition / mass gap* reduces to finite volume: Θ52 reduces (Core₂) to the finite list of short-relation types per `n_1`. Done; it is why the residue is finite.
2. *Thermodynamic limit* handles the infinite-volume sector: Θ61–62. Done.
3. *Ward identities* fix what can couple to what: Θ17.3, the Gauss law. Exhausted: it decides which layers exist, not whether their sum vanishes.
4. *Positivity* (reflection positivity, Lee–Yang): `Q_k = Σ|a_r'|^2 ≥ 0` is Parseval and automatic; nonvanishing by positivity alone is circular. Lee–Yang would say where the zeros of `Z` lie, and its arithmetic form is already the statement Θ60: the zero set contains no admissible torsion coset (Manin–Mumford for tori). Lee–Yang proofs use ferromagnetic positivity, which the fermionic sign structure here does not provide.
5. *Index theorems* (deformation-invariant integers computed at a symmetric point): `Q(T)` is such an integer, and the field-theory instruction is to compute it where the theory is free, which is the Θ65 program (collapse at `μ_8`-supported points, `W_h` a polynomial in occupation numbers). The mod-`2` index is **zero**: `Q_k ≡ |S_k| ≡ 0 \pmod 2` (Θ54.3, Θ63.4), so parity cannot decide the core and the next invariant is `Q(T) \bmod 4` (an Arf-type refinement) or an honest count, `Q(T)` as a number of states in sector `T`. That count does not exist in the notes yet.
So the framing reproduces every banked structure and names it, and it makes two statements that are new in form: the forced cancellation of the Gauss law is exactly the different `(4)`, `2n` of the `4n`; and the only unexhausted mechanism is an index finer than parity. It does not supply that index, and it does not prove nonvanishing in the strongly coupled finite sector, which is the same open residue as before: the finite list of admissible lattice cosets per `n_1`, and uniformity in `n_1`. **The prize is not proved.**

---

## Θ74. Poincaré digits and the index: the Molien series of the quarter turn, the Morse reading of the fold digits, the diagonal value at the hole as a Schur dimension, and an intuition for what `Q(T)` counts `[P]`/`[D]`/`[C]` (2026-10-05; general, no cases)

**Θ74.0 Question.** "Poincaré digits" is read as the coefficients of a Poincaré (Hilbert) series: the Betti numbers `b_i`, whose alternating sum is the index (Euler characteristic). The index is nonzero whenever the digits are lacunary (all in one parity) or whenever one digit is unpaired. Which graded series does the problem carry, what are their digits, and what should the index `Q(T)` of Θ63/Θ73 count?

**Θ74.1 Three graded series** `[P]`. (a) *The Molien series of the quarter turn.* `τ` acts on each `(y_j, z_j)` by the rotation `(y, z) ↦ (z, −y)`, eigenvalues `±i`. For one point
> **`M_1(t) = \tfrac14\Big[\tfrac1{(1−t)^2} + \tfrac1{(1+t)^2} + \tfrac2{1+t^2}\Big] = \dfrac{1 + t^4}{(1 − t^2)(1 − t^4)}`,**
generators `p = y^2 + z^2` (degree `2`), `q = y^2z^2`, `r = yz(y^2 − z^2)` (degree `4`), relation `r^2 = q(p^2 − 4q)`: the circle `p = 4` is the first invariant, the holes are `q = 4`, `r = 0`, the hole square is the invariant theory of `ℤ/4`. For `n_1` points `M_{n_1}(t) = \tfrac14[(1−t)^{−2n_1} + (1+t)^{−2n_1} + 2(1+t^2)^{−n_1}]`; its digits count the independent `τ`-invariants per degree, the four-hole law `H = Tr_{K/K_0}` being the Reynolds operator. (b) *The Poincaré series of the fold.* With `π_*Φ = Σ_ra_r'ζ^r` the fold at `k`, `P_k(x) := Σ_r|a_r'|^2x^r`, digits `|a_r'|^2 ∈ ℤ_{≥0}`, `Q_k = P_k(1)`: positivity is automatic and (Core₂) is "some digit is nonzero", which is the statement itself; the content lies in the deformation invariance of `Q_k` (Θ63.2), not in the digits. (c) *The ultrametric digits.* At the center of gravity, `Φ = Σ_mc_m(t − 1)^m`, `v(Φ) = \min_m(m + n\,v_2(c_m))` with no ties (Θ50.2): the digits are the binary digits of the Pascal transform, the index is the first nonzero one.

**Θ74.2 The Morse reading of (c)** `[P]`/`[D]`. Θ69 and Θ53 say: the fold residues at level `2^B` are the critical points, two residues congruent modulo `2^B` cancel (the Morse differential, over `𝔽_2`), the Betti digit `b_B` is the parity of the number of unpaired classes at level `B`, the valuation is the first `B` with `b_B ≠ 0`, and (Core₂) is "the fold complex is not acyclic". The mantissa law Θ53.3 is the Morse inequality in this reading: pairing at level `B` needs a relation of depth `2^B` in the type, so pairing is confined to the levels `B ≤ \log_2(2D_S(k))`, and the index `m^*` lies below `2D_S(k)`. All the content is therefore at the finitely many levels where the short relations live, which is the finite list again, now as: *a type `T` has at most as many pairing levels as it has distinct relation depths, and the index vanishes only if every occupied level is among them and perfectly paired.*

**Θ74.3 The one exact digit: the diagonal value at the hole is a Schur dimension** `[P]`. Write `n_1 = 2m + 1`. Θ62.2 gives `G_{n_1}(ζ_8, …, ζ_8) = −\tfrac43·8^{n_1−1}(n_1 − 1)^2(n_1 + 1)(n_1 − 3)`, and `(n_1 − 1)^2(n_1 + 1)(n_1 − 3) = 16m^2(m^2 − 1)`, so
> **`G_{n_1}(ζ_8, …, ζ_8) = −2^{3n_1 + 5}\,\dfrac{m^2(m^2 − 1)}{12} = −2^{3n_1+5}\,\dim S_{(2,2)}(ℂ^m)`,  `m = \tfrac{n_1 − 1}2`,**
the dimension of the Schur functor of the `2 × 2` Young diagram on `ℂ^m` (hook-content formula: `m(m+1)(m−1)m/(3·2·2·1)`), equivalently the number of squares with vertices on an `m × m` grid, or the number of independent components of a curvature tensor in dimension `m`. Checks: `m = 2`: `−2^{20}`; `m = 3`: `−6·2^{26} = −3·2^{27}`. The two zeros `n_1 = 1, 3` are `m = 0, 1`, where the `2 × 2` diagram does not fit. So the certificate at its most symmetric admissible-type point is a power of two times a dimension, and the diagram is a `2 × 2` box: two Pell coordinates `(a, b)` on two sides `(y, z)`, the hole square itself `[D]`.

**Θ74.4 Intuition about the index** `[C]`. (i) `Q(T)` is a dimension, not merely an integer: the evidence is Θ74.3 (a Weyl-type dimension polynomial in `n_1`, with the correct zeros) and the shape of the collapse Θ65 (`Φ = \tfrac18L_sL̃_{s'}W_h` at `μ_8`-supported points, `W_h` a polynomial in the eight occupation numbers), which suggests that at every `μ_8`-supported point of every admissible coset `Φ` is `±2^{a}` times the dimension of a Schur-type module determined by the occupation numbers, and that `Q(T)` is the sum of the squares of these over the `ℤ/4`-weights. (ii) If so, the Poincaré digits of the index are Schur dimensions, nonnegative, and the index is nonzero by lacunarity: a sum of squares of dimensions vanishes only if every module is zero, and the `2 × 2` diagram fits as soon as `m ≥ 2`, i.e. `n_1 ≥ 5`, which is exactly the range of the conjecture. (iii) The mechanism that would make (i) true is the one already visible: the certificate is bilinear in Pell data (`a, b`) over two sides (`y, z`), a `2 × 2` block, and the moment prefactor `W_h` is built from `e_1, e_2, e_3` of each side, so the natural graded object is the `GL`-module generated by the Pell block, with the quarter turn as the weight grading. (iv) What is missing is the identification of that module at a general `μ_8`-supported point, i.e. a dimension formula for `W_h` in the occupation numbers; Θ74.3 is its value at one point of the family (all points on one hole), and the family is finite per `n_1`.

**Θ74.5 Honest assessment** `[D]`. The Molien series is the invariant theory of the hole square and says what the certificate is an element of, not whether it vanishes. The Poincaré series of the fold restates the core. The ultrametric digits and their Morse reading are the finite-list reduction once more, with the useful form "pairing levels ≤ number of distinct relation depths". The one genuinely new fact is Θ74.3: the diagonal digit is a Schur dimension, which is the strongest evidence so far that the index counts something and that the expected proof is a dimension formula rather than a cancellation estimate. **The prize is not proved.**

---

## Θ75. Direct attack on the core: the Parseval integer is the squared norm of the certificate on the type's coset, one witness point decides it, and the antipodal merge rule gives an induction on `n_1` that kills every type with a free coordinate or a loose pair; the residue is the rigid types `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ75.0 Setting and target.** `k` admissible at horizon `n`, `σ^0 = ζ^k`. `Λ(k) := \{γ ∈ ℤ^{n_1} : γ·k ≡ 0 \bmod n/2\}`, `χ_k(γ) := i^{2γ·k/n}`, so that `σ^{0\,γ} = χ_k(γ)` for `γ ∈ Λ(k)` (`ζ^{n/2} = i`). The type is `T(k) = \{(γ, χ_k(γ)) : γ ∈ Λ(k), |γ|_∞ ≤ 8\}` (Θ63.2), `Λ_T ⊆ Λ(k)` the lattice spanned by its vectors, `S := \{s ∈ 𝔾_m^{n_1} : s^γ = 1\ ∀γ ∈ Λ_T\}` (a diagonalizable group, dual to `ℤ^{n_1}/Λ_T`), and `C_T := σ^0S` the coset of the type. The target is (Core₂): `Φ_{n_1}(σ^0) ≠ 0`.

**Θ75.1 Admissibility constrains relations** `[P]`. Every `γ ∈ Λ(k)` has `Σ_jγ_j ≡ 0 \bmod 4`, because `k_j ≡ 1 \bmod 4` and `4 \mid n/2`. In particular `e_j − 3e_l`, `e_j + e_l`, `2e_j` are never relations, and a two-term relation of a pair is `m(e_j − e_l)` with `m ∈ \tfrac{n}{2d_{jl}}ℤ`, `d_{jl} = 2^{v_2(k_j − k_l)}`, whose character is `χ_k(m(e_j − e_l)) = i^{m(k_j − k_l)/d_{jl}·2d_{jl}/n}`, equal to `±i` for the generator `m_1 = n/(2d_{jl})` since `(k_j − k_l)/d_{jl}` is odd.

**Θ75.2 The Parseval integer on the coset** `[P]`. With `A(γ) = Σ_αΦ_αΦ_{α+γ}` (support `|γ|_∞ ≤ 8`), Parseval on the compact group `S` with its Haar probability measure gives, for `f(s) := Φ_{n_1}(σ^0s)`,
> **`∫_S|Φ_{n_1}(σ^0s)|^2\,ds = Σ_{γ ∈ Λ_T}A(γ)\,σ^{0\,γ} = Σ_{γ ∈ T}χ_k(γ)A(γ) = Q(T) = Q_k`,**
(characters of `S` are the classes of `ℤ^{n_1}/Λ_T`; `Λ_T ∩ [−8, 8]^{n_1} = Λ(k) ∩ [−8, 8]^{n_1}` because `Λ_T ⊆ Λ(k)` contains the box vectors of `Λ(k)`). Hence, by Θ63.2 (`Φ(σ^0) ≠ 0 ⟺ Q_k > 0`):
> **`Φ_{n_1}(σ^0) ≠ 0 ⟺ Φ_{n_1} ≢ 0 \text{ on } C_T ⟺ ∃\,σ^1 ∈ C_T \text{ with } Φ_{n_1}(σ^1) ≠ 0`.**
The witness `σ^1` need not be admissible, need not be a torsion point, and need not be at the same horizon: it is any point of the coset. This is Θ60.1 in a form that can be used.

**Θ75.3 When the antipodal locus meets the coset** `[P]`. For a pair `(j, l)`, `C_T ∩ \{σ_l = −σ_j\} ≠ ∅` iff the characters `χ_k` on `Λ_T` and `m(e_l − e_j) ↦ (−1)^m` agree on `Λ_T ∩ ℤ(e_l − e_j) = ℤm_0(e_l − e_j)`. Writing `m_0 = c·m_1`, `m_1 = n/(2d_{jl})`, the two values are `i^{c·\text{odd}}` and `(−1)^{cm_1}`, so **the intersection is nonempty iff `m_0 = 0` or `4 \mid c`**: a pair whose direction is spanned by the short relations with the wrong multiplicity cannot be made antipodal inside its coset.

**Θ75.4 Theorem (degeneration)** `[P]`. Let `n_1 ≥ 7` and assume (Core₂) at `n_1 − 2` (point form) for the admissible sub-configurations of `σ^0`. Call a pair `(j, l)` **loose** if there is `s ∈ S` with `s_r = 1` for all `r ∉ \{j, l\}` and `s_l/s_j = −σ^0_j/σ^0_l`, and `σ^0_js_j` is not a hole. Then
> **a loose pair implies `Φ_{n_1}(σ^0) ≠ 0`.**
*Proof.* `σ^1 := σ^0s ∈ C_T`, `σ^1_l = −σ^1_j`, and the other coordinates of `σ^1` are those of `σ^0`, an admissible `(n_1 − 2)`-configuration `R`. By the antipodal merge rule (Θ41; `G_{n_1}(R, y, −y) = −(y^2 − 2)^2G_{n_1−2}(R)`, a polynomial identity), `Φ_{n_1}(σ^1) = −c(σ^1_j)^2\,Φ_{n_1−2}(R)` with `c(σ) = σ^2 + σ^{−2} ≠ 0` off the holes. By hypothesis `Φ_{n_1−2}(R) ≠ 0`, so `Φ_{n_1}(σ^1) ≠ 0`, so `Φ_{n_1} ≢ 0` on `C_T`, so `Q(T) > 0` by Θ75.2, so `Φ_{n_1}(σ^0) ≠ 0`. ∎
**Corollary (free coordinate)** `[P]`. If some coordinate `l` lies in no short relation (`γ_l = 0` for all `γ ∈ T`), then every pair `(j, l)` is loose with `s = (1, …, −σ^0_j/σ^0_l, …, 1)` (`s ∈ S` since `s^γ = 1`), `σ^1_j = σ^0_j` is not a hole, and `Φ_{n_1}(σ^0) ≠ 0`. 
**When is a pair loose** `[P]`. Let `L := π_{jl}(Λ_T) ⊂ ℤ^2` be the projection of the relations to the pair. `S_{jl} := S ∩ \{s_r = 1, r ≠ j, l\}` is the annihilator of `L`, and `s ↦ s_l/s_j` is the character `(−1, 1)` of it. If `(−1, 1) ∉ ℚL` (in particular if `\text{rank}\,L ≤ 1` and `L` is not spanned by a multiple of `(1, −1)`), the character is onto `𝔾_m`, the value `−σ^0_j/σ^0_l` is attained, and the pair is loose up to the hole proviso; if `(−1, 1)` has finite order `m'` in `ℤ^2/L`, the pair is loose iff `(σ^0_j/σ^0_l)^{m'} = (−1)^{m'}`, i.e. `m'(k_j − k_l) ≡ m'n \bmod 2n`, up to the hole proviso.

**Θ75.5 What is killed and what remains** `[P]`/`[D]`. Together with Θ63.2 (relation-free types, `Q = ‖Φ‖^2 > 0`) and Θ49.4 (five points), the induction on `n_1` now proves (Core₂) for every admissible configuration that has a free coordinate or a loose pair, at every horizon and every `n_1`. Call a type **rigid** if every coordinate lies in a short relation and no pair is loose: for every pair `(j, l)`, `(−1, 1) ∈ ℚ·π_{jl}(Λ_T)` with `(σ^0_j/σ^0_l)^{m'_{jl}} ≠ (−1)^{m'_{jl}}` (or the hole accident). Then
> **(Core₂) for all `n_1 ≥ 5` ⟸ (Core₂)₅ and (Core₂) on the rigid types of every `n_1 ≥ 7`.**
Rigid types are highly related: by Θ75.1 no pair relation alone can make a pair tight for `n_1 ≥ 5` (all pairs of depth `≥ n/4` would force `n_1 ≤ 4`), so every one of the `\binom{n_1}2` pair directions must be covered by multi-term relations with antisymmetric projection, or by two relations with independent projections; a relation of support `s` covers at most `s^2/4` pairs, so a rigid type has at least about `n_1`/`2` independent short relations and its coset has dimension at most about `n_1/2`. At the extreme `\text{rank}\,Λ_T = n_1 − 1` the coset is a finite union of curves `ξ·t^{v}` (`ℤv = Λ_T^⊥`), and by Θ75.2 (Core₂) for that type is **`Φ_{n_1}(ξt^{v}) ≢ 0` as a Laurent polynomial in one variable**, a Newton-polytope statement (the face forms of Θ47–48): it holds whenever `v` is not orthogonal to a face of the polytope of `Φ_{n_1}` on which the coefficients cancel, which is Θ25.4's face-blocked list `[D]`.

**Θ75.6 Assessment** `[D]`. Θ75.4 is the first result in this lane that proves (Core₂) for an infinite, horizon-independent, `n_1`-independent class of configurations *with* short relations, by induction on `n_1` with no valuation estimate: it uses only that the Parseval integer is a norm on the coset, that the antipodal merge is exact, and that admissible sub-configurations are admissible. The residue is the rigid types, which are the configurations every pair of which is tied by a multi-term short relation; their cosets are low-dimensional and at rank `n_1 − 1` the question is one-variable. The user's "closing proof" would be: (a) show that rigid types have `\text{rank}\,Λ_T = n_1 − 1` or can be degenerated along a non-antipodal locus (the coincidence `σ_l = σ_j`, or a hole point of a non-free coordinate), and (b) the face lemma for one-variable restrictions `Φ_{n_1}(ξt^v)`. Neither is done here. **The prize is not proved.**

---

## Θ76. Brainstorm for the core on the smooth domain in established framings: the boundary principle (a torsion coset in the zero set must be flat along an edge of the Newton polytope), the mean-field theorem (every certificate value is a value of an explicit four-variable function, by Grace–Walsh–Szegő), the Lorentzian rapidity, equidistribution, and the elementary pairing statement `[P]`/`[D]`/`[C]` (2026-10-05; general, no cases)

**Θ76.0 Aim.** After Θ75 the core is: for the rigid types, exhibit one point of the type's coset `C_T` where `Φ_{n_1} ≠ 0`. The smooth domain is where such a point may be chosen freely. Five framings with established theory behind them; the first yields theorems.

**Θ76.1 The boundary principle (tropical geometry, Bernstein–Kushnirenko, Bombieri–Zannier/Schinzel on torsion points of hypersurfaces)** `[P]`. Let `P := \text{Newt}(Φ_{n_1}) ⊂ ℝ^{n_1}`, `V := Λ_T^⊥ ⊗ ℝ` (the cocharacter space of the coset's subtorus), `w ∈ V ∩ ℤ^{n_1}`. The initial form in direction `w` commutes with restriction to the coset: `\operatorname{in}_w(Φ|_{C_T}) = (\operatorname{in}_wΦ)|_{C_T}`, because `⟨α, w⟩` is constant on each class of `ℤ^{n_1}/Λ_T` (as `w ⊥ Λ_T`), so the classes attaining the maximum are exactly the classes of exponents on the exposed face `F_w`. Since a nonzero Laurent polynomial has a nonzero initial form in every direction,
> **`Φ_{n_1}|_{C_T} ≢ 0 ⟺ (\operatorname{in}_wΦ_{n_1})|_{C_T} ≢ 0` for one, equivalently every, `w ∈ V`.**
If `w` is orthogonal to no edge direction of `P`, `F_w` is a vertex, `\operatorname{in}_wΦ` is one monomial, and its restriction is a nonzero monomial on the coset. A subspace is not a finite union of proper subspaces, so either `V` lies in `e^⊥` for some edge direction `e` of `P`, i.e. `e ∈ Λ_T ⊗ ℚ`, or a generic `w ∈ V` exposes a vertex. Hence the
> **Edge criterion.** *If `Φ_{n_1}` vanishes on `C_T`, some edge direction of `\text{Newt}(Φ_{n_1})` lies in `Λ_T ⊗ ℚ`. (Core₂) holds for every configuration whose short-relation lattice contains, rationally, no edge direction of the Newton polytope.*
> **Face criterion.** *More precisely, let `F` be the face exposed by a generic `w ∈ V` (its direction space lies in `Λ_T ⊗ ℝ`). Then `Φ|_{C_T} ≡ 0` implies `Φ_F|_{C_T} ≡ 0`, and since the `F`-directions are rational relations, the coset meets the `F`-torus in finitely many torsion points `σ^0Ξ`: the face polynomial `Φ_F` vanishes at the finitely many torsion points `σ^0ξ`, `ξ ∈ Ξ` (when the lattice points of `F` fall in one class modulo `Λ_T`, this is `Φ_F(σ^0) = 0`).*
The face polynomials are the facet forms of Θ47–48 (`G_6` is the facet form of `n_1 − 1` points), so the face criterion is an induction on `n_1` through the Newton polytope: a torsion coset in the zero set must already be a zero of the degenerate certificate at the boundary of the polytope. Physics: the boundary of the polytope is where the theory is free (one monomial), and a flat direction of the zero set must be a flat direction of the free theory.
**Arithmetic consequence** `[P]`. `Λ_T` is generated by vectors of the box `[−8, 8]^{n_1}`, so by Hadamard the index of `Λ_T` in its saturation is at most `M(n_1) := (8\sqrt{n_1})^{n_1}`, and a primitive `e ∈ Λ_T ⊗ ℚ` has `me ∈ Λ_T ⊆ Λ(k)` with `m ≤ M(n_1)`, hence `2^{v_2(e·k)} ≥ n/(2M(n_1))`: **every blocking edge direction is a `2`-adically deep relation of the configuration, of depth at least `n/(2M(n_1))`.** With Θ75.1: `e = e_j` and `e = e_j + e_l` and `e = e_j − 3e_l` and `2e_j + 2e_l` are impossible once `n > 4M(n_1)` (`v_2(k_j) = 0`, `v_2(k_j + k_l) = 1`, `v_2(k_j − 3k_l) = 1`); `e = e_j − e_l` needs a pair of depth `≥ n/(2M(n_1))`, `e = e_j + 3e_l` a linked pair of that depth, and four-term edges `e_a + e_b − e_c − e_d` a four-term relation of that depth. So the blocking edges are the deep pairs of Θ51–52, and the face polynomial in the pair direction is the top coefficient `a_8 ∝ G_6` of the transverse polynomial: the tropical boundary and the Weierstrass expansion are the same object seen from the two ends.
**What would close** `[D]`. (i) The edge directions of `\text{Newt}(Φ_{n_1})` for all `n_1` (the Galois lane has the exact polytope of `Φ_7`); if they are all of the forms `±e_j`, `±e_j ± e_l`, then for `n > 4M(n_1)` only deep pairs and four-term relations block; (ii) a statement that the face polynomial at a deep pair does not vanish at the finitely many torsion points `σ^0Ξ`, which is a (Core₂)-type statement for `n_1 − 1` points; (iii) the horizons `n ≤ 4M(n_1)`, finite per `n_1`. The architecture is complete and every piece is established mathematics; (ii) is the open content, in the same place as before.

**Θ76.2 The mean-field theorem (Lee–Yang, Asano, Ruelle; the Grace–Walsh–Szegő coincidence theorem)** `[P]`. `Φ_{n_1}` is not multiaffine in the points, but it is a polynomial in the symmetric functions of `y` and of `z` separately. Polarise: with `a_d(ζ) := [(\sqrt2 − ζ)^{n_1} − (−\sqrt2 − ζ)^{n_1}]/(2\sqrt2)`, `b_d(ζ) := [(\sqrt2 − ζ)^{n_1} + (−\sqrt2 − ζ)^{n_1}]/2` (the diagonal Pell vector), put
> `\hat Q_1(y', y'') := e_1(y')a(y'') + b(y'')`, `\hat Q_2(y', y'') := e_3(y')a(y'') + e_2(y')b(y'')`, `\hat G := \hat Q_2(y', y'')\hat Q_1(z', z'') + \hat Q_2(z', z'')\hat Q_1(y', y'') + 2(n_1 − 1)\hat Q_1(y', y'')\hat Q_1(z', z'')`.
`\hat G` is symmetric and multiaffine in each of the four groups `y', y'', z', z''` separately, and `\hat G(y, y, z, z) = G(y, z) = Φ_{n_1}(σ)`. Grace–Walsh–Szegő applied to one group at a time gives: for any circular regions `D_y ⊇ \{y_j\}`, `D_z ⊇ \{z_j\}` there are `ζ', ζ'' ∈ D_y`, `η', η'' ∈ D_z` with
> **`Φ_{n_1}(σ) = \hat g(ζ', ζ'', η', η'')`,  `\hat g := \hat G` on the four diagonals, explicitly `\hat Q_1 = n_1ζ'a_d(ζ'') + b_d(ζ'')`, `\hat Q_2 = \binom{n_1}3ζ'^3a_d(ζ'') + \binom{n_1}2ζ'^2b_d(ζ'')`.**
Every value of the certificate is a value of one explicit elementary function of four effective fields in the discs containing `[−2, 2]`. The diagonal `ζ' = ζ''`, `η' = η''` is the mean field of Θ31/Θ62 (`\hat g(\sqrt2, \sqrt2, −\sqrt2, −\sqrt2) = −2^{3n_1+5}\dim S_{(2,2)}`); `\hat g` vanishes at `(2, 2, 0, 0)` (the center of gravity: `b_d(0) = 0` for odd `n_1`). (Core₂) in this framing `[D]`: the effective fields of an admissible torsion configuration never lie on the real zero hypersurface of `\hat g`. The theorem transports the problem to four real variables and an explicit function; what it does not give is the effective-field map, which is where the arithmetic sits. This is exactly how the Lee–Yang circle theorem is proved (mean-field reduction by coincidence theorems), so the framing is established.

**Θ76.3 The Lorentzian rapidity** `[P]`. `G = Q^{\mathsf T}SQ̃` with `Q = (Q_1, Q_2)(y)`, `Q̃ = Q(z) = Q(τy)`, `S = \begin{pmatrix}2(n_1−1) & 1\\ 1 & 0\end{pmatrix}`, `\det S = −1`: the certificate is the Lorentzian pairing of the Pell–moment vector with its quarter turn. With the rapidity `ψ_0 := Q_2/Q_1 + (n_1 − 1)`, `G = Q_1Q̃_1(ψ_0 + τψ_0)`, so
> **(Core₂) ⟺ `ψ_0(θ + \tfrac π2) ≠ −ψ_0(θ)`,**
the real-analytic function `ψ_0` on the configuration torus (period `π` along the diagonal) is never exactly reversed by the quarter shift at admissible torsion points; equivalently its `ℤ/4` diagonal average is nonzero there. Physics: a Lorentz-invariant pairing of a vector with its rotation by a quarter turn; the light cone `Q_1 = 0` or `ψ_0 = 0`. This is Θ56–57 in smooth form, and the Fourier modes of `ψ_0` surviving the average are those of total degree `≡ 0 \bmod 4` (Θ56).

**Θ76.4 Equidistribution (Bilu, Szpiro–Ullmo–Zhang)** `[P]`/`[D]`. The Galois orbit of an admissible point of type `T` equidistributes on `C_T` as the horizon grows (torsion points on a torus; the sign-twisted stone of Θ61 is the finite exact form), so `Q(T) = \lim` orbit average of `|Φ|^2 = ∫_{C_T}|Φ|^2` (Θ75.2). The "normal behaviour at infinity" is Bilu's theorem; the finite horizon is exact by Parseval. Nothing to prove here beyond what Θ63/Θ75 have; the framing says that the only invariant of the type is the Haar measure of its coset and the universal polynomial, which is why the horizon dropped out.

**Θ76.5 The elementary statement (vanishing sums of roots of unity, Conway–Jones, Lam–Leung)** `[P]`. For `2`-power orders every vanishing sum of roots of unity with integer coefficients is a sum of antipodal pairs (`Φ_{2n}(x) = x^n + 1`). Hence
> **`Φ_{n_1}(ζ^k) = 0 ⟺ Σ_{α·k ≡ r (2n)}Φ_α = Σ_{α·k ≡ r + n (2n)}Φ_α` for every `r \bmod n`:**
the core is that the fold of the universal coefficient vector along `k` is not antipodally balanced in every class. The `2`-adic digits of Θ50/Θ69 measure how far from balanced it is; the mantissa law Θ53 says balance beyond level `2D_S(k)` is impossible; the relation-free theorem says balance in all classes needs short relations; Θ75 says balance on a whole coset needs a flat edge direction.

**Θ76.6 Ranking** `[D]`. The boundary principle is the one to pursue: it is a theorem now (edge and face criteria), it meets the deep-pair expansion from the other side, it reduces blocking to `2`-adically deep relations with an explicit depth `n/(2M(n_1))`, and its open content is a nonvanishing statement for face polynomials, which are certificates of fewer points. The mean-field theorem is the most elegant and the most "physical" and gives the smooth-domain intuition (four effective fields, an explicit function), but the arithmetic sits in the effective-field map. The rapidity and equidistribution framings are restatements with good intuition and no new leverage. **The prize is not proved.**

---

## Θ77. The core in trigonometry and waves: Cayley coordinates with the holes at `0, ±1, ∞`, the moments as the first three harmonics, the wave rule (a one-parameter motion inside the type turns the certificate into a trigonometric polynomial whose top harmonic is a face polynomial), and the theorem that every type whose short relations are uncharged satisfies (Core₂) because the top harmonic of the uniform rotation is the pair correlation `|P_1|^2 − 1`, never `0` at admissible points `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ77.0 Aim.** Express the core with trigonometry and waves and find a general rule in place of subcases.

**Θ77.1 Cayley coordinates** `[P]`. Put `t_j := \tan\frac{θ_j − π/4}{2}`, the Cayley coordinate of `σ_j` from the hole `ζ_8` (`(h − σ)/(h + σ) = −i\tan\frac{θ − φ}2`). Then the four holes are `t ∈ \{0, −1, ∞, 1\}`, the harmonic quadruple; the quarter turn is the Möbius map `M(t) = (t − 1)/(t + 1)` of order four, `0 → −1 → ∞ → 1 → 0`; the antipode is `t ↦ −1/t`; the axis points are `t = ±(\sqrt2 ∓ 1)`; and the admissible values are `t_j = \tan(πm_j/2n)`, `m_j = k_j − n/4` odd, the full Galois orbit of `\tan(π/2n)` in the real subfield `K^+`, closed under `M` and `t ↦ −1/t`. The Pell factors are chords to the holes:
> **`\sqrt2 − y = \dfrac{2\sqrt2\,t(1 + t)}{1 + t^2}`, `−\sqrt2 − y = \dfrac{−2\sqrt2\,(1 − t)}{1 + t^2}`, `\sqrt2 − z = \dfrac{2\sqrt2\,(1 + t)}{1 + t^2}`, `−\sqrt2 − z = \dfrac{2\sqrt2\,t(1 − t)}{1 + t^2}`,**
each a product of two of the four hole chords `t, 1 + t, 1 − t, 1` (to `0, −1, 1, ∞`), the product of all four being the Pell norm `c = 2\cos 2θ`. With `D_h := ∏_j(\text{chord to } h)`, `Φ_{n_1} ∝ Σ_hW_h\,D_h^2D_{h'}D_{h''}` (`h', h''` the neighbours of `h`), the four-corner law of Θ17.1–17.2 in real coordinates.

**Θ77.2 The moments are the first three harmonics** `[P]`. With `P_m := Σ_jσ_j^m` (the Fourier coefficients of the configuration measure): `e_1(y) = 2\,\mathrm{Re}P_1`, `e_1(z) = −2\,\mathrm{Im}P_1`, `β = 2(\mathrm{Re}P_1)^2 − \mathrm{Re}P_2 − 1`, `β̃ = 2(\mathrm{Im}P_1)^2 + \mathrm{Re}P_2 − 1`, so
> **`B = 2(β + β̃) = 4(|P_1|^2 − 1)`,**
and `α, α̃, Ω, Ω', Ξ_2` are polynomials in `P_1, P_2, P_3` and their conjugates. The Pell rapidities are the `L`-values `2\sqrt2L(P, χ_{±8})` of all the odd harmonics (Θ64). So the certificate is a polynomial in the three lowest harmonics paired with two exponentials of `L`-values of the odd spectrum, Θ66.2's real form: `H = (−i)^{n_1}[(−1)^{N_1}(T_1W_1 − W_5/T_1) + (−1)^{N_3}(T_3W_3 − W_7/T_3)]`, `T_h = ∏_j|\tan\frac{θ_j − φ_h}2|`.

**Θ77.3 The wave rule** `[P]`. Let `σ^0` be admissible of type `T`, `C_T = σ^0S` its coset (Θ75). Every integer `w ∈ Λ_T^⊥` gives a one-parameter motion inside the type, `σ(φ) = σ^0e^{iwφ}` (point `j` rotates at speed `w_j`), and
> **`Φ_{n_1}(σ^0e^{iwφ}) = Σ_ωe^{iωφ}\,Φ_w^{(ω)}(σ^0)`,  `Φ_w^{(ω)} := Σ_{α·w = ω}Φ_ασ^α`,**
a trigonometric polynomial in the time `φ` whose harmonics are the `w`-graded pieces of `Φ` at `σ^0`; its top harmonic is the face polynomial `Φ_{F_w}`. By Θ75.2, **`Φ_{n_1}(σ^0) ≠ 0` as soon as one harmonic of one motion is nonzero at `σ^0`**, in particular as soon as the top harmonic is. Beats (two monomials at the same top speed) are the only way the top harmonic can vanish, and by Θ76.1 beats need an edge direction of the Newton polytope among the relations.

**Θ77.4 Theorem (uncharged types)** `[P]`. Call a relation `γ` *charged* if `Σ_jγ_j ≠ 0` (by Θ75.1 the charge is in `4ℤ`). If every short relation of `σ^0` is uncharged, the uniform rotation `w = (1, …, 1)` lies in `Λ_T^⊥`, so `λσ^0 ∈ C_T` for all `|λ| = 1`, and `Φ(λσ^0) = Σ_dλ^dΦ^{(d)}(σ^0)` with `Φ^{(d)}` the homogeneous part of total degree `d`. The top part is (Θ17.2, the pair correlation of §8.7/Θ13)
> **`Φ^{(2n_1)} = −2i^{n_1}\,e_{n_1}(σ)^2\,(P_1P_{−1} − 1)`,  `P_1P_{−1} = |P_1|^2` on the torus.**
*Lemma.* `P_1P_{−1} ≠ 1` at every admissible configuration. Indeed `P_1P_{−1} − 1 = (n_1 − 1) + Σ_{i≠l}q^{(k_i − k_l)/4}`, `q = ζ^4` a primitive `n/2`-th root of unity; a vanishing integer combination of `2`-power roots of unity pairs antipodally (`Φ_{n/2}(x) = x^{n/4} + 1`), so the coefficient `n_1 − 1 ≥ 1` of `q^0` would need `n_1 − 1` terms `q^{n/4}`, i.e. pairs with `k_i − k_l ≡ n \pmod{2n}`, `σ_i = −σ_l`, excluded by admissibility. Hence `Φ^{(2n_1)}(σ^0) ≠ 0`, the wave `λ ↦ Φ(λσ^0)` is not identically zero, `Φ|_{C_T} ≢ 0`, and by Θ75.2
> **every admissible configuration all of whose short relations are uncharged satisfies (Core₂), at every horizon and every `n_1 ≥ 5`, with no induction and no valuation.**
*Refinement* `[P]`. Within an uncharged type every near-diagonal motion `w = N·1 + u` (`N > 8|u|_1`, `u ∈ Λ_T^⊥` nonconstant) exposes a face of the top face, whose polynomial is `−2i^{n_1}e_{n_1}^2\big(Σ_{i ∈ I_{\max}(u)}σ_i\big)\big(Σ_{l ∈ I_{\min}(u)}σ_l^{−1}\big)`, a product of two partial sums of distinct admissible roots of unity, nonzero by the same antipodal-pairing argument; and conversely a near-diagonal `w ∈ Λ_T^⊥` forces all relations uncharged, so the uniform rotation is the exact reach of this face.

**Θ77.5 The general rule and the residue** `[D]`. The rule: *a configuration can be moved inside its own type, and the certificate along any such motion is a wave whose top harmonic is a face polynomial; the uniform rotation is always available unless a relation is charged, and its top harmonic is the pair correlation, which is nonzero because distinct `2`-power torsion points without antipodes never sum to a unit.* Charged relations, `e_j + 3e_l`, `e_a + e_b + e_c + e_d`, `e_a + e_b + e_c − 3e_d`, …, are exactly the obstruction to rotating the configuration within its type; they are the linked and root relations of Θ53. Combined with Θ75 (free coordinate or loose pair) the residue of the core is now: **rigid types that contain a charged short relation.** For these the available motions are the far-from-diagonal `w ∈ Λ_T^⊥`, whose top harmonics are the deeper face polynomials of `\text{Newt}(Φ_{n_1})`, the facet forms of Θ47–48 (certificates of fewer points), and the question is their nonvanishing at the finitely many torsion points of Θ76.1.

**Θ77.6 Assessment** `[D]`. Θ77.4 is a general theorem with a one-line mechanism: rotate, read the top harmonic, it is the pair correlation. It covers all types made of pair relations and balanced multi-term relations (`e_a + e_b − e_c − e_d`, …), unconditionally. What it cannot do is rotate a configuration tied by a charged relation, and there the smooth domain hands the problem back to the face polynomials. **The prize is not proved.**

---

## Θ78. The function space of the fold and of the smooth domain, and the base `(x − 1)(x + 1)`: the fold is the odd (antiperiodic) functions on the torsion, the smooth domain sampled on the torsion is the direct sum of all rungs, and the energies obey the rung recursion `U^{(2h)} = \tfrac12(U^{(h)} + Q^{(h)})`, a geometric series over rungs with ratio one half whose base terms vanish and whose first nonzero term is the Schur digit `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ78.1 The spaces** `[P]`. The smooth domain is the circle (the torus for configurations) with the trigonometric polynomials `ℤ[x, x^{−1}]` as functions, Fourier basis `x^m`. Sampling on the `2h`-torsion is the quotient `ℤ[x] → ℤ[x]/(x^{2h} − 1)`, functions on `ℤ/2h`. The fold at horizon `h` is the further quotient
> **`ℤ[x]/(x^h + 1) = ℤ[ζ_{2h}]`, the odd functions on `μ_{2h}` (`f(−σ) = −f(σ)`), the antiperiodic signals on `ℤ/2h` (`f(r + h) = −f(r)`), the odd frequencies, the regular representation of `(ℤ/2h)^×` over `ℚ`;**
and `x^{2h} − 1 = (x^h − 1)(x^h + 1)` splits the sampled smooth domain into the even part (the lower rungs) and the fold (the top rung). Iterating, `x^{2n} − 1 = (x − 1)(x + 1)(x^2 + 1)(x^4 + 1)⋯(x^n + 1)`, so over `ℚ`
> **`ℚ[x]/(x^{2n} − 1) = ℚ ⊕ ℚ ⊕ ℚ(ζ_4) ⊕ ℚ(ζ_8) ⊕ ⋯ ⊕ ℚ(ζ_{2n})`,  dimensions `1 + 1 + 2 + 4 + ⋯ + n = 2n`:**
the functions on the `2n`-torsion are the direct sum of the fold spaces of all rungs, graded by the `2`-adic valuation of the frequency (rung `a` is the frequencies of exact order `2^a`). The base `(x − 1)(x + 1)` is the two lowest rungs: `x − 1` the constants, the value at the center of gravity `1`, the mean of the signal; `x + 1` the sign, the value at the grandparent hole `−1`, the alternating sum, the Nyquist mode. The ancestors of a configuration live in the lower rungs: `ζ_{2n}^{2^jk}` is the configuration at horizon `n/2^j`. In Θ72 the center expansion used exactly the reciprocal chords to these two base points, `u = 1/(1 − σ)`, `w = 1/(1 + σ)`, the only rational points of the circle.

**Θ78.2 The rung recursion of energies** `[P]`. For a configuration `k` and horizon `h` let `φ^{(2h)}_k(r) := Σ_{α·k ≡ r (2h)}Φ_α` (the fold signal on `ℤ/2h`), `U^{(h)}(k) := Σ_{γ·k ≡ 0 (h)}A(γ)` (the untwisted autocorrelation mass on the relation lattice mod `h`) and `Q^{(h)}(k) := Σ_{γ·k ≡ 0 (h)}(−1)^{γ·k/h}A(γ)` (the twisted mass, the stone of Θ61.1; `Q^{(n)}(k) = Q_k` of Θ63, since the terms with `γ·k ≡ n/2 \bmod n` cancel in pairs). Then `Σ_rφ_k^{(2h)}(r)^2 = U^{(2h)}(k)` and, by Plancherel on `ℤ/2h` with `\hat φ(m) = Φ(ζ_{2h}^{mk})`,
> **`U^{(2h)}(k) = \dfrac1{2h}Σ_{m \bmod 2h}|Φ(ζ_{2h}^{mk})|^2`,  `Q^{(h)}(k) = \dfrac1h\,Σ_{m \text{ odd}}|Φ(ζ_{2h}^{mk})|^2`,**
so splitting `m` by parity (even frequencies are the sampled domain at horizon `h/2`… i.e. `ζ_{2h}^{2m'k} = ζ_h^{m'k}`),
> **`U^{(2h)} = \tfrac12\big(Q^{(h)} + U^{(h)}\big)`,  equivalently `U^{(h)} + Q^{(h)} = 2U^{(2h)}`, `U^{(h)} − Q^{(h)} = 2Σ_{γ·k ≡ h (2h)}A(γ)`,**
which is the CRT splitting `x^{2h} − 1 = (x^h − 1)(x^h + 1)` on energies. Unrolling from the horizon down to the base,
> **`U^{(2n)}(k) = \tfrac12Q^{(n)}(k) + \tfrac14Q^{(n/2)}(k) + \tfrac18Q^{(n/4)}(k) + ⋯ + 2^{−M}Q^{(2)}(k) + 2^{−M}U^{(1)}(k)`,**
a geometric series over the rungs with ratio one half, whose `j`-th term is the orbit energy of the certificate of the `j`-th ancestor of the configuration. The base terms vanish: `U^{(1)} = Φ(1, …, 1)^2 = 0` (center of gravity) and `Q^{(2)} = |Φ(i, …, i)|^2 = 0` (axis diagonal; `Q_1 = b(0) = 0` for odd `n_1`), and `Q^{(1)} = |Φ(−1, …, −1)|^2 = 0`. The first rung that can be nonzero is horizon `4`:
> **`Q^{(4)}(k) = \big(2^{3n_1+5}\dim S_{(2,2)}(ℂ^{(n_1−1)/2})\big)^2` if all `k_j` lie in one class modulo `8`, and `0` otherwise**
(a mixed class puts an antipodal pair at a hole, where the merge rule gives `Φ = 0`; a single class gives the diagonal value of Θ62.2/Θ74.3, rational, equal at all four conjugates). Multiplying out, `2^MU^{(2n)} = Q^{(2)} + 2Q^{(4)} + 4Q^{(8)} + ⋯ + 2^{M−1}Q^{(n)}` is an identity of integers whose `2`-adic expansion is built from the base up: the Schur digit sits at the place `2^1`.

**Θ78.3 Reading** `[D]`. This is the geometric series over rungs asked for in Θ61–64 in its exact finite form: ratio `1/2` per rung, terms the ancestor energies, zero at the base, and at the top the Parseval integer of the configuration. As the horizon grows with `k` fixed, `U^{(2n)}(k) → Σ_{γ·k = 0}A(γ) = ∫_{S^1}|Φ(t^k)|^2dt`, the energy on the infinite-horizon curve of Θ66; an ancestor below the depth of a pair has that pair collided (coincident or antipodal), and its term is governed by the merge rules, so the low rungs of the series are the collision structure of the configuration, the tree of Θ68, read as energies. (Core₂) is the statement that the top term `Q^{(n)}(k)` is positive; the recursion relates it to the untwisted masses of two consecutive horizons, `Q^{(n)} = 2U^{(2n)} − U^{(n)}`, i.e. **the certificate's orbit energy is the excess of the relation-lattice mass at horizon `2n` over that at horizon `n`**, which is nonzero exactly when the fold signal `φ^{(2n)}_k` is not antiperiodically balanced (Θ76.5). **The prize is not proved.**

---

## Θ79. Ideas for a complete proof: the boundary induction inside a closed family of three Pell forms (the faces of `Φ_{n_1}` are `𝔉_1 = 2|P_1|^2aã + e_1bã + ẽ_1ab̃` after one coordinate and the stable `𝔉_∞ = 2P_{−1}aã + bã + i\,ab̃` after two or more), the Pell-coordinate criterion through the secant sum, and two alternative architectures `[P]`/`[D]`/`[C]` (2026-10-05; general, no cases)

**Θ79.0 What a complete proof must do.** After Θ63, Θ75, Θ77 the residue is the rigid types with a charged relation. Any complete proof must show `Φ_{n_1} ≢ 0` on their cosets. Three architectures follow; the first is carried as far as it goes today.

**Θ79.1 Architecture I: boundary induction in a closed family.** *Steps.* (1) Witness principle, Θ75.2 `[P]`. (2) Edge criterion, Θ76.1 `[P]`: a coset in the zero set forces an edge direction of the Newton polytope into `Λ_T ⊗ ℚ`, `2`-adically deep. (3) Face criterion, Θ76.1 `[P]`: the face polynomial exposed by the coset's generic direction vanishes at finitely many torsion points `σ^0Ξ`. (4) **The faces stay in a closed family** `[P]` *(new)*. Write every bilinear Pell form as `𝔅 = c_{aã}aã + c_{ab̃}ab̃ + c_{bã}bã + c_{bb̃}bb̃` with coefficients polynomial in the `e_k(y), e_k(z)`; `Φ` itself has `c_{aã} = e_3ẽ_1 + ẽ_3e_1 + 2(n_1−1)e_1ẽ_1`, `c_{ab̃} = e_3 + ẽ_2e_1 + 2(n_1−1)e_1`, `c_{bã} = e_2ẽ_1 + ẽ_3 + 2(n_1−1)ẽ_1`, `c_{bb̃} = e_2 + ẽ_2 + 2(n_1−1) = 2|P_1|^2`. Sending one point `σ_l → ∞` (`y_l ∼ σ_l`, `z_l ∼ iσ_l`) scales `(a, b) ↦ −σ_l(a, b)`, `(ã, b̃) ↦ −iσ_l(ã, b̃)` and shifts `e_k ↦ σ_le_{k−1} + e_k`, `ẽ_k ↦ iσ_lẽ_{k−1} + ẽ_k`, so the leading form is again a bilinear Pell form of the remaining points whose coefficients are the top-degree parts of the old ones with every index lowered by one. For `Φ` this gives the facet
> **`𝔉_1(R) = 2|P_1|^2\,aã + e_1\,bã + ẽ_1\,ab̃`  (`n_1 − 1` points, times `−σ_l^4`),**
(`e_2 + ẽ_2 + 2(n_1 − 1) = 2|P_1|^2` on the remaining points); one more point gives, because `e_1 + iẽ_1 = 2P_{−1}` and `2|P_1|^2 ∼ 2σ_rP_{−1}`,
> **`𝔉_∞(R) = 2P_{−1}\,aã + bã + i\,ab̃`  (times `iσ_r^3`), stable under every further coordinate limit (times `iσ^2`),**
and the limits `σ → 0` give the same forms by `Φ(σ^{−1}) = −Φ(σ)` (`z ↦ −z`, under which `𝔉_1` is invariant). So all faces reached by sequential coordinate limits lie in the family `\{Φ_{n_1}, 𝔉_1, 𝔉_∞\}` with phases and monomial factors; the family is the closed system of the boundary. (5) *Base cases and the induction* `[D]`: prove the torsion-coset statement for the three families simultaneously by induction on the number of points, each family's coset vanishing forcing (by (2)–(4)) a face in the family of fewer points to vanish at torsion points. *What is open:* (a) the edge directions of the three polytopes (the Galois lane has `Φ_7`'s; the facet computation above gives the vertices in coordinate directions but not the full edge list); (b) whether the faces exposed by a general `w ∈ Λ_T^⊥` (comparable speeds, ties) are sequential-limit faces, i.e. whether the family is closed under all faces; (c) the torsion points `σ^0Ξ` may have odd order when `Λ_T` is not saturated, so the induction hypothesis must cover a class of torsion points larger than the admissible ones, and that larger statement is false for `Φ` itself at `±1, ±i`; (d) the base: `𝔉_∞` for one and two points.

**Θ79.2 The deepest face and the Pell coordinate** `[P]`/`[D]`. `𝔉_∞ = ã(2P_{−1}a + b) + i\,ab̃`; its vanishing divides by `aã` into `2P_{−1} + b/a + i\,b̃/ã = 0`, i.e. with the Pell rapidities of Θ64, `\sqrt2[\coth(\ell/2) + i\coth(\tilde\ell/2)] = −2P_{−1}`. The sub-statement "`a(R) ≠ 0` at admissible `R`" has a clean `2`-adic form: from the Pell blocks `a = (−1)^{m−1}[e_{m−1} + 2e_{m−3} + 4e_{m−5} + ⋯]` with blocks `n − 4` apart (Θ57) and `e_{m−1}(y) = e_m(y)Σ_j1/y_j`, `v(e_m) = 2m`,
> **`a(R) = 0 ⟹ Σ_j\frac1{y_j} = \tfrac12Σ_j\sec θ_j ≡ 0 \pmod{π^{\,n−6}}`:**
the Pell coordinate vanishes only if the secant sum of the configuration is `2`-adically almost zero, which, clearing denominators, is a near-vanishing sum of `2`-power roots of unity `Σ_jσ_j∏_{l≠j}(1 + σ_l^2)` and so by Θ76.5 forces near-antipodal pairing of the `m2^{m−1}` exponents `k_j + 2k_S` to depth about `n − 6`: deep subset-sum relations. `a(R) = 0` does occur at `y`-antisymmetric configurations (`σ ↔ −σ^{−1}`), which are never admissible (`n − k ≡ 3 \bmod 4`). Whether other admissible zeros exist is open; the same reduction applies to `𝔉_1` and `𝔉_∞`.

**Θ79.3 Architecture II: the index as a count** `[C]`. Θ74: show `Q(T)` is a sum of squares of Schur-type dimensions attached to the occupation numbers at `μ_8`-supported points of the coset (the collapse Θ65, `Φ = \tfrac18L_sL̃_{s'}W_h`), nonzero by lacunarity. Needs the dimension formula for `W_h` in the occupation numbers; one value known (Θ74.3).

**Θ79.4 Architecture III: an exact merge for charged relations** `[C]`. Θ75 kills loose pairs by the antipodal merge; Θ77 kills uncharged types by rotation. A charged type is tied by relations such as `σ_jσ_l^3 = χ`. If there were an exact rule for `Φ_{n_1}` restricted to the curve `σ_j = χσ_l^{−3}` analogous to the antipodal merge (a factorisation through a certificate of fewer points), the loose-pair induction would extend to linked pairs. The structure that makes the antipodal merge exact is the reciprocity `(1 + δ_j)(1 + δ_l) = 1` of cross-ratios (Θ72.6); for `σ_j = χσ_l^{−3}` the cross-ratios compose through the Möbius map of Θ77.1 and no such cancellation is visible. Open.

**Θ79.5 Assessment** `[D]`. Architecture I is the only one with every step either proved or reduced to a finite structural computation; its new content today is that the boundary of the polytope closes on three universal forms, so the induction has a finite alphabet, and that the deepest face is the Pell coordinate, whose vanishing is a `2`-adic statement about the secant sum. The open items (a)–(d) are concrete. **The prize is not proved.**

---

## Θ80. FFT and the core: the fold is the negacyclic ring, the certificate's conjugates are the negacyclic transform of the fold signal, the rung recursion is the energy conservation of the decimation-in-frequency butterfly, the parity recursion is decimation in time; the excess is the energy of the difference branch and counts as the imbalance of even and odd relations; `Q_k ≡ κ(n_1) − 2c_k \pmod 4` with `c_k` the number of colliding odd-monomial pairs of the parent fold; vocabulary `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ80.1 The dictionary** `[P]`. Let `x = φ^{(2n)}_k` be the fold signal on `ℤ/2n`, `x(r) = Σ_{α·k ≡ r (2n)}Φ_α`. Its DFT is `X(m) = Σ_rx(r)ζ_{2n}^{rm} = Φ(ζ_{2n}^{mk})`: the even frequencies are the certificate of the parent configuration (horizon `n/2`), the odd frequencies the Galois conjugates at horizon `n`. The radix-`2` decimation-in-frequency butterfly is
> **`s(r) = x(r) + x(r + n)` (sum branch, length `n`, periodic fold `= φ^{(n)}_k`), `d(r) = x(r) − x(r + n)` (difference branch, antiperiodic fold), `X(2m') = \mathrm{DFT}_n(s)(m')`, `X(2m' + 1) = \mathrm{DFT}_n(d(r)ζ_{2n}^r)(m')`,**
the twiddle `ζ_{2n}^r` being the standard twist that turns the negacyclic ring `ℤ[x]/(x^n + 1)` into a cyclic transform. So: the fold is the negacyclic ring; the certificate's orbit is the negacyclic number-theoretic transform of the fold signal; the CRT split `x^{2n} − 1 = (x^n − 1)(x^n + 1)` of Θ78 is the butterfly; the recursion tree of the FFT is the Kummer tower; Θ78's `U^{(2h)} = \tfrac12(U^{(h)} + Q^{(h)})` is the energy conservation of one butterfly stage, `Σ_{r<h}[(x_r + x_{r+h})^2 + (x_r − x_{r+h})^2] = 2Σ_rx_r^2`, with **`Q^{(h)}(k) = Σ_{r<h}d(r)^2`**, the energy of the difference branch (negacyclic Parseval). The parent recursion `Φ(σ) = Σ_ρσ^ρΦ_ρ(σ^2)` of Θ69–70 is decimation in time (split the exponents by parity, twiddle `σ^ρ`). The two recursions of the lane are the two FFT decompositions of one transform.

**Θ80.2 The excess** `[P]`. `Q^{(n)}(k) = 2U^{(2n)} − U^{(n)} = Σ_{γ·k ≡ 0 (2n)}A(γ) − Σ_{γ·k ≡ n (2n)}A(γ)`: the autocorrelation mass of the *even* relations (value `γ·k/n` even) minus that of the *odd* relations. The certificate vanishes iff the odd relations exactly balance the even ones, iff the difference branch is zero, iff the fold signal is `n`-periodic (Θ76.5). *Counting bound* `[P]`: with the autocorrelation profile `ρ(n_1) := \max_{γ ≠ 0}|A(γ)|/A(0)`, `Q_k ≥ A(0)\big(1 − ρ(n_1)\,|T(k) ∖ 0|\big)`, so **a type with fewer than `1/ρ(n_1)` nonzero short relations cannot kill**; one short relation never kills unless `|A(γ)| = A(0)/2` exactly. Types that could kill are thick (many short relations), hence many `2`-adic coincidences, the regime of the tree, Θ52 and Θ75. `ρ(n_1)` is a universal number per `n_1`, not computed here.

**Θ80.3 The excess modulo four is a collision count** `[P]`. Since `d(r) ∈ ℤ` and odd squares are `1 \bmod 8`, `Q^{(n)}(k) = Σ_{r<n}d(r)^2 ≡ \#\{r : d(r) \text{ odd}\} \pmod 4`, and `d(r) ≡ x(r) + x(r + n) = φ^{(n)}_k(r) \pmod 2`: the odd entries of the difference branch are the odd entries of the parent fold. Let `κ(n_1)` be the number of odd coefficients of `Φ_{n_1}` (even by Θ54.3/Θ63.4), `N_r(k)` the number of odd monomials `α` with `α·k ≡ r \pmod n`, and `c_k := Σ_r⌊N_r(k)/2⌋` the number of colliding pairs of odd monomials in the parent fold. Then `\#\{r : φ^{(n)}_k(r) \text{ odd}\} = Σ_r(N_r − 2⌊N_r/2⌋) = κ(n_1) − 2c_k`, so
> **`Q_k ≡ κ(n_1) − 2c_k \pmod 4`,  and  `c_k ≢ κ(n_1)/2 \pmod 2 ⟹ Q_k ≢ 0 \pmod 4 ⟹ Φ_{n_1}(k) ≠ 0`.**
The parity of the collision count of odd monomials decides the core in half of the cases, uniformly in the horizon. Modulo `8` the same argument needs the fold modulo `4` (`Q ≡ \#\{d \text{ odd}\} + 4\#\{d ≡ 2 (4)\} \pmod 8`), and in general `Q \bmod 2^a` is determined by the fold modulo `2^{a−1}`: the digits of Θ50/Θ69 are the FFT run over `ℤ/2^a` `[D]`. A uniform bound `v_2(Q_k) ≤ B(n_1)` for all admissible `k` would be a complete proof; Θ80.3 is its first digit.

**Θ80.4 Vocabulary** `[D]`. *Aliasing*: two exponents become one class under the fold (`α·k ≡ β·k`), the FFT word. *Collision*: an aliasing of two monomials of `Φ` (what `c_k` counts); *merge* for the antipodal collision of two points. *Resonance*: a relation `γ ∈ Λ(k)`, a structural, horizon-independent aliasing of the whole polynomial along `γ` (the type `T`). *Cancellation*: a class sum that vanishes. *Excess* (or *residual*): the energy of the difference branch, `Q_k`. *Accident*: a cancellation of the excess not forced by a resonance. In these words, (Core₂) is: **there are no accidents**; the relation-free theorem is "no resonance, no cancellation"; Θ75 and Θ77 are "a loose or uncharged resonance never cancels"; Θ80.3 is "an odd number of collisions beyond the universal count leaves a residual". **The prize is not proved.**

---

## Θ81. Testing countercases to a uniform bound on `v_2(Q_k)`: the Parseval integer is bounded above by a universal constant, so the bound is equivalent to (Core₂) and not weaker; the `2`-adic gap theorem `|Φ(k)|_2 ≥ 1/‖Φ_{n_1}‖_1` for nonzero values; normalization correction of Θ80.3 (apply it to `G'' = Φ/2`); the maximal-depth and crystalline families as tests `[P]`/`[X]`/`[D]` (2026-10-05; general, no cases)

**Θ81.1 There is no countercase except a zero** `[P]`. The fold signal has at most `μ(n_1) := \#\text{supp}(Φ_{n_1})` nonzero classes at any horizon, each of absolute value `≤ ‖Φ_{n_1}‖_1`, so for every admissible `k` and every `n`
> **`0 ≤ Q_k = Σ_rd(r)^2 ≤ μ(n_1)\,‖Φ_{n_1}‖_1^2`,**
a universal constant. Hence `v_2(Q_k) ≤ \log_2(μ(n_1)‖Φ_{n_1}‖_1^2) =: B(n_1)` whenever `Q_k ≠ 0`, and `v_2(Q_k) = ∞` iff `Q_k = 0`. A uniform bound on `v_2(Q_k)` is therefore exactly (Core₂), not a weaker intermediate statement; the remark at the end of Θ80.3 is correct but empty as a strategy. What survives of the digit idea is the exact reformulation
> **(Core₂) ⟺ `Q_k ≢ 0 \pmod{2^{B(n_1)+1}}` for every admissible `k`,**
a statement about a universal finite number of binary digits of the excess; since `Q \bmod 2^a` is determined by the fold modulo `2^{a−1}` and `2^{B} ≥ ‖Φ‖_∞`, those digits carry the full fold, so this is a reframing and no reduction.

**Θ81.2 The `2`-adic gap** `[P]`. The same size bound at the level of the value: for `x ∈ ℤ[ζ_{2n}]`, `v_π(x) = v_2(N_{K/ℚ}(x))` (total ramification), and `|N(Φ(k))| ≤ ‖Φ‖_1^{\,n}` since every conjugate is a sum of `‖Φ‖_1` roots of unity. So
> **either `Φ(k) = 0` or `v_π(Φ(k)) ≤ n\log_2‖Φ_{n_1}‖_1`, i.e. `|Φ(k)|_2 ≥ 1/‖Φ_{n_1}‖_1`:**
a nonzero certificate is never `2`-adically smaller than a universal constant (the product formula: the archimedean conjugates are bounded, so the `2`-adic one cannot be tiny). The relative valuation `v_π/n` of a nonzero certificate is bounded by `\log_2‖Φ‖_1` at every horizon; the valuations seen in the lanes (`v(G_5) = n + Σd_{jl} + 20 ≤ 5n/2 + 20`) sit well inside this floor. The gap also says that a torsion point can approach a `2`-adic zero of `Φ` only to the universal depth `n\log_2‖Φ‖_1`, which is the quantitative content Θ51.3's Newton-polygon criterion lacked.

**Θ81.3 Normalization correction of Θ80.3** `[X]`/`[P]`. `Φ(k) = 2G''(k)` with `G'' ∈ ℤ[ζ]` (Θ57), so every coordinate `d(r)` is even and `Q_k ≡ 0 \pmod 4` for every `k`: the congruence `Q_k ≡ κ(n_1) − 2c_k \pmod 4` of Θ80.3 holds with `κ(n_1) = 0` and `c_k = 0` (no odd coefficients) and decides nothing. `[X]` *The sentence "`c_k ≢ κ(n_1)/2 \pmod 2 ⟹ Φ(k) ≠ 0`" is empty as written, because `κ = 0` and `c_k = 0` for `Φ`.* The correct statement is for the primitive certificate: with `Q''_k := Q_k/4 = Σ_r(d(r)/2)^2` the Parseval integer of `G''`, `κ''(n_1) := |S_{n_1}|` the number of odd coefficients of `G''_{n_1}` (even, Θ54.3), and `c''_k` the number of colliding pairs of odd monomials of `G''` in the parent fold,
> **`Q''_k ≡ κ''(n_1) − 2c''_k \pmod 4`, and `c''_k ≢ κ''(n_1)/2 \pmod 2 ⟹ G''(k) ≠ 0`** `[P]`,
with the same proof (odd squares are `1 \bmod 8`, `d/2 \bmod 2` is the parent fold of `G''` modulo `2`). Where `v_π(G''(k)) ≥ n` (all coordinates of `G''(k)` even) the criterion is silent, as it must be.

**Θ81.4 Test families** `[P]`/`[D]`. (a) *Maximal depth, five points.* A quarter-couple square `k, k + n/4, k + n/2, k + 3n/4` plus a fifth point at depth `n/8` from all of them has `Σ_{j<l}d_{jl} = 5n/2`, the maximum the tree allows for five admissible points, so `v(G''_5) = 5n/2 + 20` (Θ49.4), all coordinates of `G''_5(k)` are divisible by `4`, and `v_2(Q''_5) ≥ 4`; by Θ81.1 it is also `≤ B(5)`. No countercase, and the mod-`4` criterion is silent there. (b) *Crystalline configurations.* The `n_1 ≤ 7` points `k + (n/8)\{0, …, 6\}` have total depth `9n/2` and many short relations, but for `n ≥ 128` every short relation is uncharged (a charged one would need `Σγ ≡ 0 \pmod 8` and `8k ≡ 0 \pmod{16}`), so Θ77 proves (Core₂) for them outright: the configurations with the largest total depth are exactly the uncharged ones. (c) *Linked pairs.* A charged relation `k_j + 3k_l ≡ 0 \pmod{n/2}` gives a shallow pair (`d_{jl} = 4`) and a rigid tie; these, the root relations and the four-term charged relations are the only places a countercase to (Core₂) could live, as Θ77.5 said; the size bound adds that any such zero would have to be exact, never a near-miss.

**Θ81.5 Assessment** `[D]`. The test closes a loophole in my own framing: there is no "almost accident"; the excess is either zero or at least `1` with `v_2 ≤ B(n_1)`, and the value is either zero or at least `1/‖Φ‖_1` `2`-adically. Every accident is exact. The digit approach must therefore decide a universal finite number of digits of the fold, which is the finite list of types once more. **The prize is not proved.**

---

## Θ82. The first charged case: a linked pair `k_j + 3k_l ≡ 0 \pmod{n/2}` is loose unless its character is trivial, and in the trivial case the wave in the direction `e_l − 3e_j` has top harmonic the deep face form `𝔉_∞` of the remaining points; `𝔉_∞` vanishes identically at one point, has exact valuation `n + 4 + d_{12}` at two admissible points, and at `m` points its leading digit cancels, leaving a Lucas-type expansion `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ82.1 Linked pairs are loose unless `χ = 1`** `[P]`. Let `γ = e_j + 3e_l ∈ T` with character `χ = χ_k(γ) = i^{2(k_j + 3k_l)/n} ∈ μ_4`, and suppose no other short relation involves `j` or `l`. Then `S ⊇ \{(s_j, s_l) = (t^{−3}, t)\}`, the character `s_l/s_j = t^4` is onto, and `t = w^{1/4}` with `w = −σ^0_j/σ^0_l` gives the point `σ^1 ∈ C_T` with `σ^1_l = −σ^1_j` and the other coordinates unchanged (Θ75.4). The degenerate point is at a hole iff `(σ^1_j)^4 = σ^{0\,4}_jw^{−3} = −σ^0_jσ^{0\,3}_l = −χ` equals `−1`, i.e. **iff `χ = 1`**, i.e. `σ_jσ_l^3 = 1` exactly, `k_j + 3k_l ≡ 0 \pmod{2n}`. So for `χ ∈ \{i, −1, −i\}` the pair is loose and Θ75.4 proves (Core₂) at `σ^0` from (Core₂) at `n_1 − 2`; for `χ = 1` the antipodal degeneration lands on an antipodal hole couple, where `Φ = 0` (Θ65), and Θ75 is silent.

**Θ82.2 The trivial-character case reduces to `𝔉_∞`** `[P]`. For `χ = 1` the vector `w = e_l − 3e_j` lies in `Λ_T^⊥` (it kills `γ`, and the other relations do not touch `j, l`), so `σ^0e^{iwφ}` is a motion inside the coset (Θ77.3): `σ_l` rotates at speed `1`, `σ_j` at speed `−3`. Its top harmonic is the coefficient of `σ_l^{3}σ_j^{−4}`, the exponent maximising `α_l − 3α_j` on the support (the exponents `(4, −4)` do not occur, `(3, −4)` does, uniquely at the value `15`), which by the sequential limits of Θ79.1 (`σ_j → 0` gives `σ_j^{−4}𝔉_1`, then `σ_l → ∞` gives `iσ_l^3𝔉_∞`) is `i\,𝔉_∞(R)` on the remaining `n_1 − 2` points `R`, up to the monomial. Hence
> **`σ^0` admissible with a linked pair of trivial character and no other relation on the pair: `𝔉_∞(R^0) ≠ 0 ⟹ Φ_{n_1}(σ^0) ≠ 0`,**
with `R^0` the admissible `(n_1 − 2)`-configuration of the other points. The first charged case of the core is a nonvanishing statement for the deep face form at an admissible configuration with two points fewer.

**Θ82.3 `𝔉_∞` at one and two points** `[P]`. `𝔉_∞ = 2P_{−1}aã + bã + i\,ab̃`. For one point `a = ã = 1`, `b = −y`, `b̃ = −z`, `P_{−1} = σ^{−1}`, and `𝔉_∞ = 2σ^{−1} − (y + iz) = 0` identically (`y + iz = 2σ^{−1}`): the deep face form of a single point vanishes, consistently with `Φ_3 ≡ 0`. For two points `a = −e_1`, `b = 2 + e_2`, `ã = −ẽ_1`, `b̃ = 2 + ẽ_2`, so
> `𝔉_∞^{(2)} = 2P_{−1}e_1ẽ_1 − (2 + e_2)ẽ_1 − i(2 + ẽ_2)e_1 = −4iP_1 − 2iσ_1^{−2}σ_2^{−2}\big[σ_2(σ_1^4 − 1) + σ_1(σ_2^4 − 1)\big] + 2P_{−1}e_1ẽ_1`
(using `ẽ_1 + ie_1 = 2iP_1`, `e_2ẽ_1 + iẽ_2e_1 = 2(y_1z_1σ_2^{−1} + y_2z_2σ_1^{−1})`, `y_jz_j = i(σ_j^2 − σ_j^{−2})`). At an admissible pair of depth `d = d_{12}`: `v(σ_j^4 − 1) = 4` with `(σ^4 − 1)/π^4 ≡ \binom{4k}{4} ≡ 1 \pmod π` and all corrections of valuation `≥ n`, `v(σ_1 + σ_2) = d`, `v(P_{±1}) = d`, `v(e_1) = v(ẽ_1) = d + 2`, so the three terms have valuations `2n + d`, `n + 4 + d`, `n + 3d + 4`, the middle one strictly smallest for `4 ≤ d < n`:
> **`v\big(𝔉_∞^{(2)}(σ_1, σ_2)\big) = n + 4 + d_{12}` exactly, hence `𝔉_∞^{(2)} ≠ 0` at every admissible pair.**

**Θ82.4 `𝔉_∞` at `m` points: the leading digit cancels** `[P]`/`[D]`. With the Pell blocks (Θ57) `a ≈ (−1)^{m−1}e_{m−1}(y) = (−1)^{m−1}e_m(y)Σ_j1/y_j`, `b ≈ (−1)^me_m(y)` (second blocks `n − 4` deeper), and the identity `Σ_j(1/z_j + i/y_j) = −2iS_4`, `S_4 := Σ_jσ_j/(σ_j^4 − 1)`, the lowest-valuation part of `𝔉_∞^{(m)}` is
> **`𝔉_∞^{(m)} ≈ 2\,e_m(y)e_m(z)\big[iS_4 + P_{−1}\big(Σ_j1/y_j\big)\big(Σ_j1/z_j\big)\big]`,  all three pieces at valuation `n + 4m − 4` for odd `m`**
(`v(Σ1/y_j) = v(Σ1/z_j) = −2`, `v(S_4) = −4`, `v(P_{−1}) = 0` for odd `m`, because each summand is `π^{−a}` times a unit `≡ 1 \pmod π` and `m` is odd). The leading residues are `i·m + m^3 ≡ i + 1 ≡ 0 \pmod π`: the first digit cancels, so `v(𝔉_∞^{(m)}) ≥ n + 4m − 3` and the valuation is decided by the next digits. Those digits are computable in principle because every chord to a base rung is `π^{a}` times an odd integer up to `O(π^n)`: `σ_j^4 − 1 = π^4(\binom{4k_j}4 + O(π^n))`, `σ_j^2 + 1 = −π^2(\binom{2k_j − n}2 + O(π^n))`, `σ_j^2 − 1 = π^2(\binom{2k_j}2 + O(π^n))`, `σ_j = (1 + π)^{k_j}`; so modulo `π^{n − O(1)}` the form `𝔉_∞^{(m)}` is a polynomial in the `(1 + π)^{k_j}` with `2`-adic integer coefficients that are binomials in the `k_j`: the Pascal–Lucas expansion of Θ50.2, now for the deep face form. This is the point where the digit subcases begin, and it is left here. `[D]` The uniform-rotation top harmonic of `𝔉_∞` (degree `2m − 1`, from `bã + i\,ab̃`) cancels, so the rotation theorem Θ77.4 does not transfer to `𝔉_∞` at the top degree; the sub-leading harmonic would be the analogue of the pair correlation.

**Θ82.5 Assessment** `[D]`. A charged relation is no longer untouchable: a linked pair with nontrivial character is loose, and with trivial character its coset is probed by the wave of speeds `(1, −3)`, whose top harmonic is the deep face form of the rest. The deep face form is nonzero at two points with an exact valuation, vanishes at one, and at three or more points is a Lucas expansion past its first digit. The clean next statements are: `𝔉_∞^{(3)} ≠ 0` at admissible triples (which with Θ82.2 settles the trivial-character linked pair at `n_1 = 5`), and the sub-leading rotation harmonic of `𝔉_∞`. **The prize is not proved.**

---

## Θ83. The null space in four faces (the lattice ideal of the coset, the periodic signals of the butterfly, the τ-odd line `ζ^2K_0`, the Lorentzian orthogonal line) and what it points to: an accident forces the rapidity into `ζ^2K_0`, hence `−q·N_{K_1/K_0}(ψ_0)` to be a square in `K_0`, hence `v_π(F) − v_π(Q_1) ≡ 0 \pmod 4` and a quadratic-residue condition at every prime `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ83.1 Four faces of one null space** `[P]`. (i) *Linear.* The evaluation `c ↦ Σ_αc_ασ^{0\,α}` on coefficient vectors has kernel the lattice ideal of the coset, generated by `x^γ − χ_k(γ)`, `γ ∈ Λ(k)`, and `x^n + 1`; for `2`-power order it is spanned by the pair vectors `e_α − e_β` (same class) and `e_α + e_β` (antipodal classes). (Core₂) is `Φ_{n_1} ∉ \ker` for every admissible `k`. (ii) *FFT.* The difference branch `d = x(r) − x(r + n)` has kernel the `n`-periodic signals, i.e. the fold signals pulled back from the parent horizon: an accident means the fold at horizon `n` carries nothing beyond the parent fold, a degenerate Kummer step. (iii) *Galois.* `G'' = Q_1τQ_1·[ψ_0]_0`, `ψ_0 = F/Q_1 ∈ K_1 = K_0(ζ^2)`, and `[ψ_0]_0` is the `K_0`-coordinate of `ψ_0` in the basis `(1, ζ^2)`; the null space is the τ-odd line `ζ^2K_0 = \{x : τx = −x\}`, the functions of total degree `≡ 2 \pmod 4` (Θ56). (iv) *Lorentzian.* `G = Q^{\mathsf T}SQ̃` (Θ76.3); the `S`-orthogonal of `Q = (Q_1, Q_2)` is the line through `(Q_1, −Q_2 − 2(n_1 − 1)Q_1)`, so an accident is `Q̃ ∈ Q^{⊥_S}`, i.e. the Pell slope `p = Q_2/Q_1` of the quarter-turned configuration is the reflection of the slope of the configuration about the point `−(n_1 − 1)`: `p̃ = −p − 2(n_1 − 1)`; the isotropic lines `Q_1 = 0`, `F = 0` are never met (`v(Q_1) = 2n_1 + \operatorname{ord}u` is finite, Θ57). The four are the same statement `ψ̃_0 = −ψ_0`.

**Θ83.2 The square obstruction** `[P]`. If `Φ_{n_1}(σ^0) = 0` then `ψ_0 = ζ^2κ` with `κ ∈ K_0`, so `ψ_0^2 = qκ^2` (`q = ζ^4`) and
> **`N_{K_1/K_0}(ψ_0) = ψ_0\,τψ_0 = −ψ_0^2 = −qκ^2`,  i.e.  `−q·N_{K_1/K_0}(F/Q_1) ∈ (K_0^×)^2`.**
An accident forces minus the quarter-fold `q` times the relative norm of the rapidity to be a square in the quarter-folded field `K_0 = ℚ(ζ_{n/2})`. Being a global square it must be a local square at every prime of `K_0`: at the prime above `2`, even valuation and unit part a square modulo `4𝔭_0` (Hensel); at every odd prime `𝔭`, even valuation and Legendre symbol `+1` of the unit part; in particular at the primes `p ≡ 1 + n/2 \pmod{2n}` of Θ59, whose Frobenius is `τ`, the condition reads `ψ_0 \bmod 𝔭 ∈ ζ^2·𝔽_p(ζ̄)^{τ}`.

**Θ83.3 The valuation corollary** `[P]`/`[D]`. From `ψ_0 = ζ^2κ`, `v_π(ψ_0) = v_π(κ) = 4v_{𝔭_0}(κ)`, so
> **an accident requires `v_π(F) − v_π(Q_1) ≡ 0 \pmod 4`; equivalently `v_π(F) − v_π(Q_1) ≢ 0 \pmod 4 ⟹ Φ_{n_1}(σ^0) ≠ 0`.**
With the Pell blocks (Θ57) `Q_1 ≈ (−1)^{n_1−1}e_{n_1}(e_1p − 1)`, `F ≈ −(−1)^{n_1}e_{n_1}(ŵ + (n_1 − 1)u)` (`p = Σ1/y_j`, `u = e_1p − 1`, `ŵ = e_3p − e_2`), so `v(F) − v(Q_1) = \operatorname{ord}(ŵ + (n_1 − 1)u) − \operatorname{ord}u` up to the second blocks `n − 4` deeper. In the generic relation-free case (unique shallowest pair, Θ54.3) `\operatorname{ord}u = 2d_{\min}` and, for `n_1 ≡ 1 \pmod 4`, `\operatorname{ord}ŵ = 2d_{\min} + 4`, so the difference is `4` and the criterion is silent, as it must be where the relation-free theorem already decides; for `n_1 ≡ 3 \pmod 4` the leading coefficient `\binom{n_1−2}2` is even, `\operatorname{ord}ŵ > 2d_{\min} + 4`, and the residue of the difference modulo `4` is decided by the second-shallowest depths `[D]`. The finer content of Θ83.2 is not the valuation but the unit part: at `2` it is a congruence modulo `4𝔭_0`, which is a digit statement of depth about `n/2` in `π`, and at odd primes it is a Legendre symbol.

**Θ83.4 The Pascal expansion has no null space** `[P]`. At the center of gravity `Φ = Σ_{m<n}c_m(t − 1)^m` with `c_m ∈ ℤ`, `v_π(Φ) = \min_m(m + n\,v_2(c_m))` with no ties (Θ50.2); so the leading-order map never has a kernel to iterate through, and the cancellations met in Θ82.4 are not ties but even `c_m`'s. By Lucas, `c_m \bmod 2 = \#\{α \text{ odd} : m ⊆_2 N_α\} \bmod 2` (`N_α` the fold position of `α`), and the Boolean zeta transform over the digit lattice is unitriangular, so `c_m ≡ 0 \pmod 2` for all `m < n` iff every class of the fold contains an even number of odd monomials iff `v_π(G''(k)) ≥ n`: the first unpaired level of Θ69 in closed form, and the point where the digit hierarchy of Θ80–81 starts its second digit.

**Θ83.5 Does it point to a proof?** `[D]`. Yes in form, not yet in substance. The null space is one-dimensional and explicit (`ζ^2K_0`), so an accident is a single global condition, `ψ_0 ∈ ζ^2K_0`, with an explicit consequence that is checkable prime by prime: `−q·N(ψ_0)` is a square in `K_0`. A proof along this line would exhibit one prime of `K_0` at which the local square condition fails for every admissible configuration. At the prime above `2` that is a congruence of bounded shape but unbounded depth in `π` (the digits again); at the odd primes with Frobenius `τ` it is a Legendre symbol whose equidistribution over primes (Chebotarev) is exactly what fails when the element *is* a square, so the odd primes cannot decide it uniformly without the global input. The valuation corollary is a genuine new sufficient condition, silent in the generic case and alive when `v(F) − v(Q_1) ≢ 0 \pmod 4`, which happens through the second-shallowest depths when `n_1 ≡ 3 \pmod 4`. **The prize is not proved.**

---

## Θ84. The global condition is divisibility by two in a Kummer group, `ψ_0/ζ^2 ∈ K_0^×K_1^{×2}`, equivalently the integer `N_{K_1/ℚ}(F')N_{K_1/ℚ}(Q_1')` is a perfect square; local accidents exist at every odd prime and at the first layer of the prime above `2` (where they are exactly the deep certificates `v(G'') ≥ 2v(Q_1) + n/2`), so the proof form must carry the full `2`-adic condition modulo `4𝔭_0` `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ84.1 The global condition as divisibility by two** `[P]`. Write `F = ζF'`, `Q_1 = ζQ_1'` with `F', Q_1' ∈ K_1` (both are `τ^2`-odd), `ψ_0 = F'/Q_1'`. By Hilbert 90 for `K_1/K_0`, `N(y) ∈ K_0^{×2} ⟺ y ∈ K_0^×K_1^{×2}` (if `N(y) = z^2` then `y/z = τw/w = N(w)/w^2`). Hence Θ83.2's condition is
> **`−q·N_{K_1/K_0}(ψ_0) ∈ K_0^{×2} ⟺ ψ_0 ∈ ζ^2·K_0^×·K_1^{×2} ⟺ [ψ_0/ζ^2] = 0 \text{ in } K_1^×/(K_0^×K_1^{×2})`,**
the vanishing of a class in an `𝔽_2`-vector space: divisibility by two of `ψ_0/ζ^2` relative to `K_0`. The accident itself, `ψ_0 ∈ ζ^2K_0`, is the special case `w ∈ K_0`; the square condition allows `ψ_0 = ζ^2cw^2` with `w ∈ K_1`, so it is strictly weaker, a necessary condition. Normed to `ℚ`, since `N_{K_0/ℚ}(−q) = 1` for `n ≥ 8`,
> **an accident forces the rational integer `𝒩(k) := N_{K_1/ℚ}(F'(k))·N_{K_1/ℚ}(Q_1'(k))` to be a perfect square:** every prime exponent of `𝒩(k)` even, "divisibility mod `2`" of the whole factorisation, and the unit obstruction trivial.
Decomposed by primes of `K_0`: at `𝔭_0` above `2`, `v_π(F) ≡ v_π(Q_1) \pmod 4` and the unit part a square modulo `4𝔭_0`; at an odd prime split in `K_1` (`p ≡ 1 \bmod n`), `−N(ψ_0)` a square in `K_{0,𝔭}` (a Legendre symbol); at an odd prime inert in `K_1` (`p ≡ 1 + n/2 \bmod 2n`, Frobenius `τ`), the unit part of `ψ_0/ζ^2` a square in the residue field of `K_1` (a Legendre symbol in `𝔽_{p^{2f}}`).

**Θ84.2 Constructing local accidents** `[P]`/`[D]`. *Odd primes.* Fix `p` and reduce: the torsion points become the subgroup `μ_{2n}(\bar𝔽_p)`, the configurations an `n_1`-set in it, and the local condition the quadratic character of the reduction of `−qN(ψ_0)` (or of the unit part of `ψ_0/ζ^2` in the inert case), a polynomial function on the finite set of configurations. Unless that polynomial is a constant times a square, which it is not (its zero set is the certificate's), the character is balanced up to Weil-type error, so about half of the admissible configurations at every large horizon are local accidents at `p` `[D]`. No odd prime decides the core uniformly; one cannot even exclude a configuration at one odd prime without the global input (Chebotarev: the symbol equidistributes over primes exactly when the element is not a square). *The prime above `2`, first layer.* Write `ψ_0 = ψ_a + ζ^2ψ_b` with `ψ_a = [ψ_0]_0 = G''/(Q_1τQ_1)`, `ψ_b ∈ K_0`, `q = 1 + π_0`. Modulo `2`, `O_{K_0}/2 = 𝔽_2[π_0]/(π_0^{e})`, `e = n/4`, whose squares are exactly `𝔽_2[π_0^2]`, and
> `−qN(ψ_0) = −qψ_a^2 + q^2ψ_b^2 ≡ ψ_a^2 + π_0ψ_a^2 + ψ_b^2 + π_0^2ψ_b^2 \pmod 2`,
which is a square modulo `2` iff `π_0ψ_a^2 ≡ 0`, i.e. `v_{𝔭_0}(ψ_a) ≥ e/2`, i.e. (for the unit parts, after the even valuation shift)
> **first layer at `2`: an accident requires `v_π(G'') ≥ 2v_π(Q_1) + n/2 = 4n_1 + 2\operatorname{ord}u + n/2`** `[P]`.
Generic relation-free configurations fail it (`v(G'') = 4n_1 + 4d_{\min} + 2 < 4n_1 + 4d_{\min} + n/2`), as they must. The maximal-depth five-point family of Θ81.4(a) passes it (`5n/2 + 20 ≥ n + 20`): local accidents at the first `2`-adic layer exist, and they are exactly the deep certificates. So even at `2` the first layer does not decide; the deciding content is in the layers up to `4𝔭_0`, about `2n` digits of `π`, which carry `F` and `Q_1` separately and not only `G''`.

**Θ84.3 What this says about the proof form** `[D]`. The proof form "one prime at which the local square condition fails for every admissible configuration" cannot be realised at an odd prime (half the configurations pass) nor at the first layer of `2` (the deep certificates pass). It can only be realised by the full condition at `2`, `−qN(ψ_0) ≡ \square \pmod{4𝔭_0}`, which is a condition of depth `2n` in `π`; heuristically it holds for a random unit with probability `2^{−n/4}`, against only `≈ n^{n_1}` configurations, which is why `2` is the prime that decides and why every exact accident would be an exponentially rare `2`-adic coincidence. The rational form, "`𝒩(k)` is a perfect square", is the same statement at all primes at once and is the cleanest Diophantine formulation of the core: **(Core₂) ⟸ `N_{K_1/ℚ}(F')·N_{K_1/ℚ}(Q_1')` is never a perfect square at an admissible configuration** (and the converse direction fails, the square condition being weaker). **The prize is not proved.**

---

## Θ85. Constructing accidents and watching them fold: on a couple coset the certificate has the factor `σ_a^4 + 1`, whose fold is the balanced pair `δ_0 + δ_n`, and balance propagates by negacyclic convolution; `Φ` is `τ`-odd as a polynomial; beyond the universal horizon `2C(n_1)` every admissible accident lies on a positive-dimensional torsion coset of the zero set (Laurent), hence is a resonance of a face, hence needs a short relation of character `±1`, i.e. a parent-level relation `γ·k ≡ 0 \pmod n` between two exponents of one face `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ85.1 The constructible accidents** `[P]`. (a) *Hole couple.* On the couple coset `σ_b = iσ_a` the pair has `(y_b, z_b) = (z_a, −y_a)`, so the couple's Pell factors are `(±\sqrt2 − y_a)(±\sqrt2 − z_a)` on the `y` side and `(±\sqrt2 − z_a)(±\sqrt2 + y_a)` on the `z` side. At `σ_a ∈ \{±ζ_8\}` both `L_±(y)` vanish, at `σ_a ∈ \{±ζ_8^3\}` both `L̃_±(z)` vanish, so `f(σ_a) := Φ(σ_a, iσ_a, R)` vanishes on `μ_8 ∖ μ_4` for every `R`, and since `f` is a Laurent polynomial in `σ_a` over `K`,
> **`Φ(σ_a, iσ_a, R) = (σ_a^4 + 1)·g(σ_a, R)`:** the certificate on a couple coset carries the hole polynomial.
(b) *Antipodal pair.* `Φ(σ, −σ, R) = −c(σ)^2Φ_{n_1−2}(R)` with `c(σ)^2 = (σ^4 + 1)^2/σ^4`: the hole polynomial squared. (c) *Axis diagonal.* `Φ(i, …, i) = Φ(1, …, 1) = 0` (`b(0) = 0` for odd `n_1`). All are inadmissible (class `0 \bmod 4`, or coincidence).

**Θ85.2 How they fold** `[P]`. The negacyclic transform is multiplicative, so the fold signal of a product is the negacyclic convolution of the fold signals. The factor `σ_a^4 + 1` folds along `k_a` to `δ_{4k_a} + δ_0`; for admissible `k_a ≡ 1 \pmod 4` the classes `4k_a` and `0` are never antipodal (`4k_a ≢ n \pmod{2n}`) and the factor is unbalanced, while at the hole `k_a = n/4` they are antipodal with equal coefficients: the balanced pair `δ_0 + δ_n`. Convolving a signal with `δ_0 + δ_n` yields an `n`-periodic signal, i.e. one in the null space of the difference branch (Θ83.1(ii)); so the hole-couple accident folds as *a balanced two-term factor whose balance is inherited by the whole certificate*. The same holds for `c^2` at an antipodal hole pair. That is what "an accident" looks like when one can be built: a resonance of a factor, inherited by convolution.

**Θ85.3 `Φ` is `τ`-odd** `[P]`. `τ(G) = τQ_2·τ^2Q_1 + τ^2Q_2·τQ_1 + 2(n_1 − 1)τQ_1·τ^2Q_1 = −G` since `τ^2` negates `Q_1, Q_2`; hence `Φ(iσ_1, …, iσ_{n_1}) = −Φ(σ)` as polynomials, and at torsion points `G''(k) ∈ ζ^2K_0` (the `τ`-odd line), consistent with `G'' = Q_1τQ_1·[ψ_0]_0`, `Q_1τQ_1 ∈ iζ^2K_0`, `[ψ_0]_0 ∈ K_0`.

**Θ85.4 Every accident beyond a universal horizon folds like a resonance** `[P]`. Let `C(n_1)` be the number of isolated torsion points of `Z(Φ_{n_1}) ⊂ 𝔾_m^{n_1}`, finite by Laurent's theorem (Manin–Mumford for tori; effective by Aliev–Smyth). An admissible accident `σ^0` at horizon `n` has a Galois orbit of `n/2` distinct torsion zeros (`ζ^{mk}`, `m ≡ 1 \bmod 4`), and `Z(Φ)` is Galois-stable, so for `n > 2C(n_1)` some orbit point, hence `σ^0` itself, lies on a positive-dimensional torsion coset `D ⊂ Z(Φ_{n_1})`. By Θ76.1, a generic direction of `D` exposes a face `F` of `\text{Newt}(Φ_{n_1})` of dimension `≥ 1` all of whose edges lie in `Λ_D ⊗ ℝ`, and `Φ_F(σ^0) = Σ_{α ∈ F}Φ_αζ^{α·k} = 0`, a vanishing sum of `2`-power roots of unity with integer coefficients, hence antipodally balanced (Θ76.5): for every class `r \bmod 2n`, `Σ_{α ∈ F,\,α·k ≡ r}Φ_α = Σ_{β ∈ F,\,β·k ≡ r+n}Φ_β`. Since `F` has nonzero coefficients, balance needs two exponents `α, β ∈ F` in the same or in antipodal classes:
> **for `n > 2C(n_1)`, an admissible accident forces a relation `γ = α − β ∈ F − F ⊂ [−8, 8]^{n_1}` with `γ·k ≡ 0 \pmod n`, i.e. a short relation of character `±1` (not `±i`), i.e. a short relation of the parent configuration `k \bmod n`.**
The top face is excluded outright (its fold is never balanced at admissible points, Θ77.4), so the resonant face is a deeper one, of the `𝔉_1`/`𝔉_∞` family of Θ79. Corollary `[P]`: **for `n > 2C(n_1)`, (Core₂) holds at every admissible `k` all of whose short relations have character `±i`**, for instance a configuration containing exact quarter couples `σ_b = iσ_a` and nothing deeper. In the vocabulary of Θ80.4: beyond the horizon `2C(n_1)` there are no accidents, only resonances of faces, and a resonance needs a parent-level relation between two exponents of the resonant face.

**Θ85.5 Assessment** `[D]`. The construction shows what an accident must look like: a balanced factor on a face, inherited by convolution, exactly as at the hole couple, where the factor is `σ_a^4 + 1` and the balance is `ζ^{4k_a} = −1`. Θ85.4 makes this necessary in general beyond a universal horizon: an admissible accident is never isolated, always lies on a positive-dimensional family of zeros, and therefore vanishes together with a face polynomial, which forces a character-`±1` short relation inside that face's difference set. What remains is the finite list of faces with the finite list of character-`±1` relation patterns that balance their folds, which is the face-induction of Θ79 restricted to relations of character `±1`, plus the finitely many horizons `n ≤ 2C(n_1)`. **The prize is not proved.**

---

## Θ86. The open core told to a musician, and the sense in which reality is the smooth domain `[D]` (2026-10-05)

**Θ86.1 The dictionary.** The pitch circle is the unit circle; an octave of refinement is a rung `n ↦ 2n` (equal temperaments with `2n` steps, `n` a power of two); a note is a torsion point; a chord is a configuration of `n_1` notes (odd, at least five) on the quarter grid offset by one step, no two equal and none a tritone apart (admissibility); the four holes are the diminished-seventh square sitting on the other quarter grid, never chord notes; the certificate is an interference number: the chord's first three harmonics (center of gravity, inertia, skewness) weighting the product of half-angle tangents of the notes as heard from each of the four holes, summed over the square with alternating sign, which is the fourth-harmonic aliasing of the hole-angle curve; the fold is octave equivalence; a resonance is an integer relation among note positions (a lock), its character the quarter-turn weight, its charge the coefficient sum; a collision is two notes that agree after many coarsenings of the octave (the `2`-adic tree of octaves); the excess is the energy of the antiperiodic residual; an accident is exact silence not explained by a lock.

**Θ86.2 The question.** Is such a chord ever perfectly silent, at any resolution? Known: never nearly silent (the gap theorem: silence is exact or the loudness is at least `1/‖Φ‖_1`); never silent without a lock (relation-free theorem); never silent with a free note or a loose lock, by induction on the chord size; never silent when all locks are uncharged (the glissando of the whole chord has top harmonic the center-of-gravity energy `|P_1|^2 − 1`, which is `1` only with a tritone); five-note chords never silent; beyond a universal resolution a silent chord is never alone, it belongs to a continuous family of silent chords (a silent glissando), and that family is locked by a parent-level relation between two overtone combinations of one face of the chord's polytope.

**Θ86.3 Reality is the smooth domain.** Every proved mechanism lives on the continuous circle: waves in a glissando angle, their top harmonics, Parseval on a coset, products of cross-ratios to the antipode, the Lorentzian pairing of the Pell vector with its quarter turn. The grid enters only twice: through admissibility (which chords exist) and through the tree of octaves (which notes are close in the `2`-adic sense). The strongest results say that the grid cannot produce silence on its own: an exact silence at high resolution must be a smooth-domain phenomenon, a face resonance visible as a whole family. What is open is the finite list, per chord size, of locked faces with character-`±1` relations, and uniformity in the chord size. **The prize is not proved.**

---

## Θ87. Status: the core is not "proved at infinity with an error to bound"; the finite-horizon statement is exactly the smooth-domain statement by Parseval, the horizon enters only through three thresholds (Minkowski, Hadamard, Laurent), and what remains above the thresholds is structural `[P]`/`[D]` (2026-10-05)

**Θ87.1 There is no asymptotic statement waiting for an error term** `[P]`. `Q_k = ∫_{C_T}|Φ|^2` exactly at every horizon (Θ75.2), so (Core₂) at horizon `n` is literally the smooth-domain statement "`Φ ≢ 0` on the coset of the type", with no limit taken and no error. The horizon decides only which types are realisable. The infinite-horizon curve `t ↦ t^k` (Θ66) is the easiest type, not a limit of the others: there the rest of a locked pair is generic and the exposed face is a vertex (so the trivial-character linked pair of Θ82 is harmless at infinity), whereas at a finite horizon the rest has its own fold. Even at infinity the statement `Φ(t^k) ≢ 0` is proved only for `k` not orthogonal to an edge of the polytope, and needs `Φ_F(1, …, 1) ≠ 0` for the face `F ⊥ k` otherwise `[D]`.

**Θ87.2 The three thresholds** `[P]`/`[D]`. (i) *Minkowski.* A lattice of index `n/2` in `ℤ^{n_1}` has a nonzero vector in `[−8, 8]^{n_1}` whenever `n/2 ≤ 8^{n_1}`, so below `n ≈ 2·8^{n_1}` every configuration has short relations; above it relation-free configurations exist, but configurations with short relations (couples, deep pairs, linked pairs) exist at every horizon, so the relation-free theorem never covers everything. (ii) *Hadamard.* Θ76.1: for `n > 4M(n_1)`, `M(n_1) = (8\sqrt{n_1})^{n_1}`, only the edge directions `e_j − e_l`, `e_j + 3e_l` and four-term `e_a + e_b − e_c − e_d` can block a coset, each as a `2`-adically deep relation. (iii) *Laurent.* Θ85.4: for `n > 2C(n_1)`, `C(n_1)` the number of isolated torsion zeros of `Φ_{n_1}`, every admissible accident is a face resonance with a character-`±1` short relation inside the face.
At the prize parameters (horizons of order `2^{27}` to `2^{32}`, small odd `n_1`): (i) holds for `n_1 ≤ 10` at `2^{32}` and is irrelevant to completeness; (ii) is borderline at `n_1 = 7` (`M(7) ≈ 2^{31}`) and fails for `n_1 ≥ 9` unless the crude Hadamard bound is replaced by the actual indices of the lattices generated by box vectors, which are far smaller in practice `[D]`; (iii) is unknown: the general bounds (Aliev–Smyth) on the number of maximal torsion cosets of a hypersurface are far beyond the prize horizon, but the isolated torsion zeros of `Φ_5` and `Φ_7` are a finite computation in principle, which would make `C(5), C(7)` explicit and, if small, put the prize horizon above the Laurent threshold `[D]`.

**Θ87.3 What is budget and what is structure** `[D]`. A complete proof in the shape the question suggests would be: (a) *structure above the thresholds*: no face of `\text{Newt}(Φ_{n_1})` has an antipodally balanced fold under a character-`±1` short relation at an admissible configuration (the face-induction of Θ79 restricted to character `±1`, with the deep face forms `𝔉_1`, `𝔉_∞`); (b) *budget*: `2C(n_1)` and `4M(n_1)` below the prize horizon, or a census of the finitely many horizons beneath them; (c) uniformity in `n_1` or the prize's finitely many `n_1`. (b) is where "bounding something for the budget" lives, and it is computable; (a) is not a bound but a finite structural list, and it is the open core. So the honest status is: the horizon has been removed from the statement (exact Parseval), the accidents have been confined to face resonances above an explicit threshold, and the remaining work is the structural list (a) plus the budget check (b); nothing has been proved "at infinity" that would transfer to the prize parameters by an error estimate alone. **The prize is not proved.**

---

## Θ88. The core at the infinite prime: both rapidities are real, an accident is the exact reversal `ψ_0(z) = −ψ_0(y)`, so the relative norm `N(ψ_0) = ψ_0(y)ψ_0(z) ∈ K_0^+` must be totally negative; (Core₂) holds as soon as one Galois conjugate has same-sign rapidities, or `Tr_{K_0^+/ℚ}N(ψ_0) ≥ 0`; the Pell norms of the two sides always have opposite signs; the accident in real form is `ψ_0 ∈ \cos(2π/n)·K_0^+` `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ88.1 Reality of the rapidities** `[P]`. `a, b ∈ ℤ[y]` (`b = Σ_{n_1−k \text{ even}}(−1)^ke_k2^{(n_1−k)/2}`, `a = Σ_{n_1−k \text{ odd}}(−1)^ke_k2^{(n_1−k−1)/2}`), so `F = αa + βb` and `Q_1 = e_1a + b` are integer polynomials in the real numbers `y_j = 2\cos θ_j`, and
> **`ψ_0(y) = F(y)/Q_1(y) ∈ ℝ`, `τψ_0 = ψ_0(z) ∈ ℝ` (`z_j = −2\sin θ_j`), `ψ_0 ∈ K_1^+`, `N_{K_1/K_0}(ψ_0) = ψ_0(y)\,ψ_0(z) ∈ K_0^+`.**
The infinite prime of the problem is the real subfield: the square condition of Θ83–84 lives in the totally imaginary `K_0` and has no archimedean component, but the relative norm of the rapidity is real at every embedding and carries a sign.

**Θ88.2 The accident at the infinite prime** `[P]`. `Φ = Q_1Q̃_1(ψ_0(y) + ψ_0(z))` with `Q_1Q̃_1 ≠ 0` at admissible points, so `Φ(σ^0) = 0 ⟺ ψ_0(z) = −ψ_0(y)`, and then `N(ψ_0) = −ψ_0(y)^2 ≤ 0`, with equality only if `F = τF = 0`. Galois conjugation (`m ≡ 1 \bmod 4`) permutes the real embeddings of `K_1^+` and preserves accidents, hence
> **an accident forces `ψ_0^{(m)}(y)·ψ_0^{(m)}(z) ≤ 0` at every conjugate: `N_{K_1/K_0}(ψ_0)` is totally non-positive in `K_0^+`. Consequently (Core₂) holds at `k` if one conjugate has `ψ_0^{(m)}(y)ψ_0^{(m)}(z) > 0`, and in particular if `Tr_{K_0^+/ℚ}\big(ψ_0\,τψ_0\big) ≥ 0`;** an accident has `Tr_{K_0^+/ℚ}(N(ψ_0)) = −\tfrac12Σ_m(ψ_0^{(m)})^2 < 0`.
In the Lorentzian reading (Θ76.3, Θ83.1) the sign of `ψ_0` is the causal type of the Pell–moment vector (`⟨Q, Q⟩_S = 2Q_1^2ψ_0`), so an accident requires the quarter turn to change the causal type at every conjugate: a timelike vector sent to a spacelike one, everywhere in the orbit. In real form the accident is `ψ_0 ∈ ζ^2K_0 ∩ ℝ = (K_1^+)^{τ = −1} = \cos(2π/n)·K_0^+`, the rapidity is the cosine of the first angle times an element of the quarter-folded real field.

**Θ88.3 The two sides always have opposite Pell type** `[P]`. `z_j^2 − 2 = 2 − y_j^2`, so `∏_jc_j(y)·∏_jc_j(z) = −∏_j(y_j^2 − 2)^2 < 0`: the Pell norm `b^2 − 2a^2 = ∏c_j` is positive on one side and negative on the other, i.e. the Pell vector `(b, a)` lies inside the light cone `|a/b| < 1/\sqrt2` on exactly one of the two sides. The sign of `∏c_j(y)` is `(−1)^{N_v}`, `N_v` the number of points in the two vertical quadrants `|\cos θ_j| < 1/\sqrt2`, and `N_h = n_1 − N_v` has the other parity: the occupation parities of Θ64–66 are the Pell light cone.

**Θ88.4 What is straightforward and what is not** `[D]`. At the infinite prime the problem is positivity on the smooth domain: on a type's coset, find one point where the two real rapidities have the same sign (the witness principle with a sign witness), or show the orbit average of their product is non-negative. The sign regions of `ψ_0` are explicit in principle (a Möbius function `(αr + β)/(e_1r + 1)` of the Pell ratio `r = a/b`, with `|r| < 1/\sqrt2` on the timelike side and the moments `α, β, e_1` as parameters), and the equidistribution of Θ61/Θ76.4 says that for large horizons the orbit samples the coset, so the criterion is decided by the sign of `∫_{C_T}ψ_0(θ)ψ_0(θ + π/2)` when that integral converges and is nonzero. This is the archimedean face of (Core₂) and it is where the user's intuition sits: an accident is a configuration whose entire orbit lies in the region where the quarter turn reverses the sign of the rapidity. Whether every rigid charged coset contains a same-sign point is not proved; it is the real-analytic form of the face-resonance residue. **The prize is not proved.**

---

## Θ89. From the infinite prime to the prize prime: the product formula makes archimedean quietness, `2`-adic depth and prize-prime accidents draw on one budget, `Σ_m\log|Φ^{(m)}(k)| = v_π(Φ(k))\log 2 + Σ_{ℓ \text{ odd}}v_ℓ(N)\log ℓ ≤ n\log‖Φ‖_1`; a totally quiet certificate is an exact zero (Kronecker), a prize-prime accident forces a loud orbit, the fraction of prize-prime accidents is bounded by the budget, and heuristically mod-`p` accidents are expected once `n^{n_1} > p`, so the prize statement at `p` must be a fraction bound fed by the characteristic-zero core `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ89.1 The budget identity** `[P]`. For admissible `k` with `Φ(k) ≠ 0`, `N := N_{K/ℚ}(Φ(k)) ∈ ℤ ∖ 0` and, with `Φ^{(m)}(k) = Φ(ζ^{mk})` over the `n` odd `m`,
> **`Σ_{m \text{ odd}}\log|Φ^{(m)}(k)| = \log|N| = v_π(Φ(k))\log 2 + Σ_{ℓ \text{ odd prime}}v_ℓ(N)\log ℓ`,  and `Σ_m\log|Φ^{(m)}| ≤ n\log‖Φ_{n_1}‖_1`,**
using `v_2(N) = v_π(Φ(k))` (total ramification). The archimedean orbit (the infinite prime), the `2`-adic depth (the tree of collisions, `v_π = n + 4n_1 + \operatorname{ord}T`) and the odd primes, among them the prize prime `p`, share one reserve. Consequences: (i) *Kronecker:* if `|Φ^{(m)}(k)| < 1` at every embedding then `N = 0` and the accident is exact; archimedean quietness everywhere is impossible for a nonzero certificate, and quiet conjugates must be paid for by loud ones. (ii) *A prize-prime accident is loud:* if `Φ(k) ≡ 0 \pmod{𝔭}` for a prime `𝔭 | p` of `K` (`p ≡ 1 \bmod 2n`, split), then `p·2^{v_π(Φ(k))} \mid N`, so the geometric mean of the archimedean conjugates is at least `(p\,2^{v_π})^{1/n} ≥ 2p^{1/n}`; **configurations whose orbit is archimedeanly quiet, geometric mean below `2p^{1/n}`, are clean at `p`.** (iii) *Budget bound on prize-prime accidents:* for the fixed prime `𝔭_1` of the chosen embedding, `Σ_k v_p(N(Φ(k))) ≥ \tfrac n2\,\#\{k : Φ(k) ≡ 0 \bmod 𝔭_1\}` (each accident is counted once per orbit element), hence
> **`\#\{k \text{ admissible} : Φ(k) ≡ 0 \bmod 𝔭_1\} ≤ \#\{k\}\cdot\dfrac{2\,(\log_2‖Φ_{n_1}‖_1 − 1) − (4n_1 + \overline{\operatorname{ord}T})/n·2}{\log_2 p}`,**
`\overline{\operatorname{ord}T}` the average shadow order; the deeper the `2`-adic certificates, the smaller the room for prize-prime accidents.

**Θ89.2 What the infinite prime does not transfer** `[P]`. The sign criterion of Θ88 (`N(ψ_0)` totally non-positive at an exact accident) has no analogue modulo `p`: residues have no sign, and `Φ(k) ≡ 0 \pmod 𝔭` is compatible with same-sign rapidities. Likewise the gap theorem bounds `v_𝔭(Φ(k))` only through the budget, `v_p(N) ≤ (n\log_2‖Φ‖_1 − v_π)/\log_2 p`, not pointwise.

**Θ89.3 What the prize prime needs** `[D]`. Heuristically, `N(Φ(k))` behaves like a product of `n` residues modulo `p`, so `p \mid N` with probability about `n/p`, and among the `≈ (n/2)^{n_1}/n_1!` admissible configurations one expects about `n^{n_1}/p` prize-prime accidents: at `p ≈ 2^{64}`, `n ≈ 2^{32}`, `n_1 = 5`, about `2^{96}` of them. So nonvanishing in `𝔽_p` for every admissible configuration is not to be expected, and the characteristic-zero core (Core₂) cannot imply it; what the prize can use is a *fraction* bound, `\#\{\text{accidents at } 𝔭_1\}/\#\{k\} ≲ n^{n_1}/(p·\#\{k\})`, of proximity-gap type. The characteristic-zero core enters that bound through Θ89.1(iii), and a sharper bound would come from counting `𝔽_p`-points of `Z(Φ)` on the torsion subgroup `μ_{2n}(𝔽_p)^{n_1}` (Weil-type character sums), which is a different question from (Core₂). I do not have the prize statement's exact quantifier in front of me; the lane's recorded target is the characteristic-zero (Core₂), and this section records how it feeds the prize prime.

**Θ89.4 Normal at infinity** `[D]`. By equidistribution (Θ76.4) the orbit average `\tfrac1nΣ_m\log|Φ^{(m)}(k)|` tends, as the horizon grows with the type fixed, to the Mahler measure `m_T := ∫_{C_T}\log|Φ|` of the certificate on the type's coset (`−∞` exactly when the type is an accident), so the budget per conjugate is `m_T`: `v_π(Φ(k))\log 2/n + Σ_ℓv_ℓ(N)\log ℓ/n ≈ m_T`. Since `Φ = 2G''`, `m_T = \log 2 + m(G''|_{C_T})` with `m(G''|_{C_T}) ≥ 0` (Kronecker, for a nonzero integer polynomial on a coset): the `2`-adic place always takes `\log 2` of the budget, the certificate's own Mahler measure is what is left for collisions and odd primes, and "normal at infinity" is the statement that the distribution of `\log|Φ^{(m)}|` over the orbit tends to that of `\log|Φ|` under Haar measure on the coset, a sum over the `n_1` points of logarithms of chords with a central-limit shape in `n_1`. **The prize is not proved.**

---

## Θ90. Bolzano–Weierstrass for the core (compactness at the torus and at `ℤ_2`, superseded by the exact all-or-nothing of a type), and the Euler spiral as the archetype: the quadratic Gauss sum is a discrete Cornu spiral of normal size `\sqrt N`, its only accidents are `N ≡ 2 \pmod 4`, produced by the half-period antipodal pairing `j ↦ j + N/2`, its four values `\sqrt N·\{1, 0, i, 1 + i\}` are the hole square, and its eye `ζ_8/\sqrt2` is the hole `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ90.1 Bolzano–Weierstrass at the three places** `[P]`/`[D]`. (i) *Torus.* Accidents are points of the compact torus `T^{n_1}` and `Φ` is continuous, so infinitely many accidents (across horizons, for fixed `n_1`) accumulate at a zero of `Φ` on the smooth domain; Laurent's theorem is the arithmetic refinement: torsion zeros accumulate only along torsion cosets contained in `Z(Φ)`, which is Θ85.4. (ii) *`ℤ_2`.* Through the Mahler continuation (Θ50.3) the exponents `κ_j` live in the compact `ℤ_2`, so accidents along a branch of the tree of Θ68 have a `2`-adic limit configuration `κ^∞ ∈ ℤ_2^{n_1}`, whose exact `ℤ_2`-relations `\{γ : γ·κ^∞ = 0\}` are the limit of the types; along the branch the Pascal expansion (Θ50.2, no ties) is eventually governed by the limit's digits, so accidents along a branch need the limit fold balanced to all orders: `m^* = ∞`, which the mantissa law `m^* < 2D_S` forbids in the relation-free regime. (iii) *Supersession.* Both are weaker than what is already exact: `Q(T) = ∫_{C_T}|Φ|^2` (Θ75.2), so one accident of a type makes every configuration of that type an accident, at every horizon where the type is realised. Accidents never accumulate sporadically; they come as whole types, and the accumulation point of Bolzano–Weierstrass is any point of the coset. Compactness explains why the finite list is finite; it does not shorten it.

**Θ90.2 The Euler spiral** `[P]`. The discrete Cornu (Euler) spiral is the walk of partial sums of `e^{2πij^2/N}`; its endpoint is the quadratic Gauss sum `G(N) = Σ_{j=0}^{N−1}e^{2πij^2/N}`, with
> **`G(N) = \sqrt N·\{1,\ 0,\ i,\ 1 + i\}` for `N ≡ 1, 2, 3, 0 \pmod 4`,**
and its continuous limit, the Fresnel integral `∫_0^∞e^{iπu^2/2}du = (1 + i)/2 = ζ_8/\sqrt2`, is the eye of the spiral. Three facts, each with a counterpart in the core: (a) *Normal size.* Parseval over the shifts gives mean square `N`, the random-walk size of `N` unit steps, and `|G(N)| = \sqrt N` whenever `G ≠ 0`: the generic certificate is "normal". (b) *The accident.* For `N = 2M`, `M` odd, `(j + M)^2 ≡ j^2 + M \pmod{2M}`, so `e^{2πi(j+M)^2/N} = −e^{2πij^2/N}`: the terms pair antipodally under the half-period shift and the spiral closes exactly. This is Θ76.5 verbatim, a vanishing sum of roots of unity of even order produced by a symmetry of the phase function that shifts the exponent by half a period. There is no other zero: the Gauss sum vanishes only at `N ≡ 2 \pmod 4`, and the `2`-adic place decides (`N` even but not divisible by `4`). (c) *The hole square.* The four values of `G(N)` modulo `4` are, up to `\sqrt N`, the vertex `0` and three of the four corners `1, i, 1 + i` of a square, and the Fresnel eye is the hole `ζ_8` scaled by `1/\sqrt2`: the quadratic phase is "level 4".

**Θ90.3 Translation to the core** `[D]`. The certificate's Galois orbit `Φ(ζ^{mk})`, `m` odd, is the endpoint of the walk of the fold signal with step `ζ^m`, as the Gauss sum is the walk of the quadratic phase; its mean square is `Q_k` (Θ63), the normal size; an accident is an exact closing of the walk. The Euler spiral says what an exact closing needs: a half-period symmetry of the phase. In the core, the balanced fold of Θ85.4 is the general form of that symmetry: a weight-preserving matching of the monomials of a face `F` between the classes `r` and `r + n`, which for translation-type symmetries reads `Φ_{α+δ} = Φ_α` on `F` with `δ·k ≡ n \pmod{2n}`, `δ ∈ F − F`. The resonance list of Θ85 is therefore the list of faces of `\text{Newt}(Φ_{n_1})` carrying an antipodal half-period symmetry of their coefficient function compatible with an admissible `k`; the top face carries none (its vertex `2·\mathbf 1` has weight `n_1 − 1`, the others weight `1`), which is Θ77.4 again. The curlicues of the spiral (Berry–Goldberg: for irrational phase, spirals of spirals under the continued-fraction renormalisation) are the Kummer tower: squaring the configuration is one renormalisation step and the self-similarity of Θ68–70 is the curlicue structure of the fold. **The prize is not proved.**

---

## Θ91. The problem at infinity with the prize prime as an observer: the certificate is band-limited on the torus, the Galois orbit is a sub-Nyquist sampling of its curve, the fold is aliasing, a type is the aliasing pattern of the autocorrelation band, relation-free is Nyquist for the energy, an accident is totally destructive aliasing; the observer at `p` has a domain budget `v_2(p − 1)` and a range budget `\log_2p`, the core concerns the first only, the prize adds the second; the rung recursion is a Laplacian pyramid and (Core₂) says the finest detail is never zero `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ91.1 The sampling dictionary** `[P]`. `Φ_{n_1}` is a trigonometric polynomial on `T^{n_1}` with exponents in `[−4, 4]^{n_1}`, so its autocorrelation `A` is band-limited to the box `[−8, 8]^{n_1}`. For a configuration `k` the curve `P_k(t) = Φ(t^k)` is one-dimensional of degree up to `8\max|k_j|`, and the Galois orbit `Φ(ζ^{mk})`, `m` odd, samples it at `n` points of the unit circle: sub-Nyquist by a factor of order `\max|k_j|`. Aliasing: `t^{α·k}` and `t^{β·k}` are indistinguishable at that sampling iff `(α − β)·k ≡ 0 \pmod{2n}`, and antipodal iff `≡ n`; the fold is the aliasing map and the relation lattice is the set of aliased frequency differences. The energy of the sampled signal (Θ63/Θ80)
> **`Q_k = A(0) + Σ_{γ ∈ Λ(k) ∖ 0,\,|γ|_∞ ≤ 8}(−1)^{γ·k/n}A(γ)` = unaliased energy + aliasing cross-terms,**
so *relation-free* means the sampling is Nyquist for the autocorrelation band (no aliased pair within the band, `Q = A(0)`), a *type* is the aliasing pattern restricted to the band, and an *accident* is totally destructive aliasing, the cross-terms cancelling `A(0)` exactly. The counting bound of Θ80.2 is the sampling statement "fewer than `1/ρ(n_1)` aliased pairs cannot destroy the energy", the loose-pair and uncharged theorems (Θ75, Θ77) say which aliasing patterns are harmless, and Θ85 says a destructive pattern must be a half-period symmetry of a face. The resolution `n` enters only through which patterns are realisable (Minkowski: below `n ≈ 2·8^{n_1}` every sampling aliases); the pattern itself, and whether it destroys, is resolution-free.

**Θ91.2 The observer and its two budgets** `[D]`/`[P]`. The prize prime `p` is an observer of the infinite object with a *domain budget*, the available `2`-power torsion `n = 2^{v_2(p−1)−1}` which fixes the finest sampling of the torus, and a *range budget*, the modulus `p` through which values in `ℤ[ζ]` are read. Domain aliasing is the fold, resolution-free as above, and is the subject of (Core₂). Range aliasing is the reduction modulo `𝔭 | p`: a nonzero value whose norm (of size up to `‖Φ‖_1^{\,n} ≫ p`) is read as zero, an overflow, with expected rate about `n/p` per configuration (Θ89.3). The two are coupled by the budget identity of Θ89.1: archimedean loudness `=` `2`-adic depth (the deep domain aliasing of the collision tree) `+` range accidents. So the observer framing separates the problem cleanly: **(Core₂) is the statement that no realisable domain-aliasing pattern is totally destructive, independent of the observer; the prize additionally needs a bound on range aliasing, a fraction of order `n^{n_1}/p` that no characteristic-zero statement removes.**

**Θ91.3 Multi-resolution** `[P]`. The rung recursion `U^{(2h)} = \tfrac12(U^{(h)} + Q^{(h)})` (Θ78) is the Laplacian-pyramid identity of multi-resolution analysis: the energy at resolution `2h` is the mean of the coarse energy (the parent fold) and the detail energy (the antiperiodic residual), the Kummer tower being the pyramid, the butterfly its analysis step (Θ80). The certificate at the finest level is the finest detail coefficient of the configuration, and
> **(Core₂) reads: for every admissible configuration the finest-scale detail of its fold is nonzero,**
the base of the pyramid carrying no energy (`Φ(±1, …) = Φ(i, …) = 0`) and the first detail being the Schur digit (Θ78.2). An observer with domain budget `a = v_2(p − 1)` sees the pyramid down to scale `a`; the core says the detail at any scale the observer can reach is nonzero, the prize asks how often the observer misreads it as zero.

**Θ91.4 What the framing changes** `[D]`. It removes the horizon from the question (it is the observer's resolution and decides only realisability of patterns), it identifies the open residue as the finite list of destructive aliasing patterns per `n_1` (symmetric faces, Θ85/Θ90), and it places the prize's error term where it belongs, in the range budget. It does not supply the proof that no realisable pattern is destructive; that remains the face-resonance list. **The prize is not proved.**

---

## Θ92. Tools from the sampling/observer framing: crystallographic extinction (the systematic absences of the certificate crystal are exactly the loci excluded by admissibility; resonances are pseudo-systematic absences of faces), the uncertainty principle (the core is hard because `2`-power groups have subgroups, and sparse signals with vanishing odd spectrum are exactly the periodic ones), Wilson statistics, knapsack lattices, lifting schemes, and what each can and cannot do `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ92.1 Crystallography: the certificate as a structure factor and its extinction rules** `[P]`. `Φ(ζ^k) = Σ_αΦ_αe^{2πi\,α·k/2n}` is the structure factor of the "monomial crystal" (atoms at the exponents `α ∈ \text{supp}Φ`, form factors `Φ_α`) at the scattering vector `k/2n`; the Galois orbit is a set of reflections, aliasing is umklapp, the box `[−8, 8]^{n_1}` of the autocorrelation is the zone of the crystal, and the observer's domain budget is the Ewald resolution. In crystallography a structure factor vanishes *systematically* when a symmetry of the crystal reverses the sign of the phase on a reflection. The sign-reversing symmetries of `Φ_{n_1}` are generated by the inversion `ι: σ ↦ σ^{−1}` (`Φ∘ι = −Φ`, from `z ↦ −z`), the quarter turn `τ` (`Φ∘τ = −Φ`, Θ85.3), and the permutations (sign `+1`); the antipode `τ^2` and `ιτ` have sign `+1`. A configuration fixed as a multiset by a sign-reversing symmetry is a zero of `Φ`: these are the multisets closed under `σ ↦ σ^{−1}` (conjugation-closed), under `σ ↦ iσ` (quarter-turn-closed, hence containing antipodes), or under `σ ↦ −σ^{−1}` (`θ ↦ π − θ`, the `y`-antisymmetric ones where also `a(y) = 0`, Θ79.2). Each is excluded by admissibility: the first and third send class `1` to class `3`, the second contains antipodal pairs. Hence
> **the systematic absences of the certificate crystal are exactly the loci that admissibility removes; (Core₂) is the statement that the crystal has no further absences on admissible reflections, and Θ85 says that beyond the universal horizon any such absence is pseudo-systematic: a sign-reversing symmetry of a face (a sub-crystal), compatible with `k` through a character-`±1` relation.**
The tool this gives is the classification: list, for each face of `\text{Newt}(Φ_{n_1})`, the half-period symmetries of its coefficient function (finite, universal), and for each the compatibility condition on `k`; that is the resonance list of Θ85/Θ90 as space-group-type extinction rules.

**Θ92.2 Uncertainty principle: why the core is hard** `[P]`. For a cyclic group of prime order `p`, the Chebotarev–Tao uncertainty principle `|\text{supp}f| + |\text{supp}\hat f| ≥ p + 1` says a signal with `μ` nonzero entries has at most `μ − 1` vanishing Fourier coefficients: a certificate sampled on odd-prime torsion could vanish at only `μ(n_1) − 1` of its conjugates, and never on a whole orbit. On `ℤ/2n` the principle fails because of subgroups: Donoho–Stark gives only `|\text{supp}f|·|\text{supp}\hat f| ≥ 2n`, with equality for indicators of subgroup cosets. The fold signal has `≤ μ(n_1)` nonzero classes, and its odd spectrum (the Galois orbit) vanishes iff it is `n`-periodic (Θ83.1); the sparse signals with vanishing odd spectrum are exactly the sparse periodic ones, which exist. So the obstruction to a soft (uncertainty-type) proof is precisely the existence of balanced folds, and (Core₂) is the statement that the specific sparse signal "fold of `Φ_{n_1}` along `k`" is never periodic. The tool is negative but exact: no argument that uses only sparsity and the group can work; the coefficients and the admissibility must enter, as they do in Θ77 and Θ85.

**Θ92.3 Other tools and their reach** `[D]`. *Wilson statistics* (structure factors of random atomic positions are exponentially distributed with mean the sum of squared form factors): the orbit of `|Φ^{(m)}|^2` for relation-free types has mean `A(0) = ‖Φ‖_2^2`, the "normal" size, near-zeros have probability `∝ ε^2`, and the expected number of range accidents is `n^{n_1}/p` (Θ89.3); heuristic only. *Knapsack lattices* (Lagarias–Odlyzko, Gaussian heuristic): `Λ(k)` is the relation lattice of a modular knapsack vector, its shortest vector is typically `(n/2)^{1/n_1}`, and the structured configurations are the exceptional knapsacks with unusually short relations; LLL finds the type computationally; the Gaussian heuristic counts realisable types at the prize horizon (the budget of Θ87). *Lifting schemes / multi-resolution*: the parent recursion `Φ(σ) = Σ_ρσ^ρΦ_ρ(σ^2)` is one lifting step from the parent fold to the child fold, and an accident is the exact cancellation of the lifted parity components (Θ70); the pyramid identity (Θ91.3) is the energy bookkeeping; the tool is the closed system of components under merges, already banked. *Discrepancy (Erdős–Turán–Koksma)* quantifies "normal at infinity" for `\log|Φ|` over the orbit; it cannot prove nonvanishing because the Mahler measure of an accident type is `−∞`. *Baker–Yu `p`-adic bounds* give `v_π(Φ(k)) ≤ \text{poly}(n)` for nonzero values, weaker than the elementary gap `n\log_2‖Φ‖_1` (Θ81.2). *Turán–Nazarov anti-concentration* bounds the measure of quiet regions of `Φ|_{C_T}` and, through the product formula, the share of the budget taken by `2`-adic depth and range accidents; again conditional on `Φ|_{C_T} ≢ 0`.

**Θ92.4 Assessment** `[D]`. Two tools produced statements: extinction theory identifies admissibility as exactly the complement of the systematic absences and turns the residue into a finite list of face extinction rules; the uncertainty principle certifies that no coefficient-free argument can close the core. The remaining tools quantify budgets and heuristics for the prize prime. **The prize is not proved.**

---

## Θ93. The core in Hilbert space: `Q(T) = ‖RΦ‖^2_{L^2(C_T)}` with `R` the restriction (fold) operator, `R^*R = Σ_{γ ∈ Λ_T}χ(γ)S_γ` the coset's Dirac comb, the accident is `Φ ∈ \ker R`, a proof is a test function `v` with `⟨RΦ, Rv⟩ ≠ 0`, the known theorems are the test functions `Φ`, the top homogeneous part, a vertex monomial and the merge witness; in the trace-form Hilbert space of `K_1^+` the accident is `ψ_0 ⊥ K_0^+`, and `Tr_{K_1^+/ℚ}(ψ_0c) ≠ 0` for one `c ∈ K_0^+` proves (Core₂) `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ93.1 The restriction operator** `[P]`. Let `V = ℂ[x^{±1}]` with the monomial basis (the coefficient space, `‖c‖^2 = Σ_α|c_α|^2`) and `H_T = L^2(C_T)` with Haar probability measure on the coset `C_T = σ^0S`. The restriction `R: V → H_T`, `Rc = c|_{C_T}`, has `(Rc)\hat{}(\bar α) = Σ_{α ∈ \bar α}c_ασ^{0\,α}` on the classes `\bar α ∈ ℤ^{n_1}/Λ_T`, so
> **`‖Rc‖^2 = Σ_{\bar α}\Big|Σ_{α ∈ \bar α}c_ασ^{0\,α}\Big|^2 = Σ_{γ ∈ Λ_T}χ(γ)A_c(γ) = ⟨c, R^*Rc⟩`,  `R^*R = Σ_{γ ∈ Λ_T}χ(γ)S_γ`,**
`S_γ` the shift of exponents by `γ`: `R^*R` is the periodisation by the twisted lattice, in the function picture multiplication by the Dirac comb of the coset. It is positive semidefinite with kernel the lattice ideal `I_T = ⟨x^γ − \barχ(γ)⟩` (Θ83.1(i)), and `Q(T) = ‖RΦ‖^2` (Θ75.2). Cauchy–Schwarz gives `‖Rc‖^2 ≤ (\max_{\bar α}|\bar α ∩ \text{supp}c|)·‖c‖^2`: aliasing can at most multiply the energy by the largest class, and it can destroy it entirely only inside `I_T`.

**Θ93.2 The proof principle** `[P]`. For every `v ∈ V` with `Rv ≠ 0`,
> **`Q(T) = ‖RΦ‖^2 ≥ \dfrac{|⟨RΦ, Rv⟩|^2}{‖Rv‖^2}`,  so  `∫_{C_T}Φ\,\bar v ≠ 0` for one test function `v` proves (Core₂) for the whole type,**
and conversely an accident is `RΦ ⊥ RV`. The known theorems are test functions: `v = Φ` for relation-free types (`⟨RΦ, RΦ⟩ = A(0)`); `v = x^β` for `β` the vertex of a face exposed by a direction of the coset, where `⟨RΦ, Rx^β⟩ = Φ_β` (the boundary principle, Θ76.1); `v =` the top-degree homogeneous part `Φ^{(2n_1)}` for uncharged types, where the pairing along the uniform rotation isolates the top harmonic `−2i^{n_1}e_{n_1}^2(|P_1|^2 − 1)` (Θ77.4); `v =` the delta at the antipodal witness point for loose pairs (Θ75.4, a point evaluation, which is a bounded functional on trigonometric polynomials); `v = x^β` for a class `\bar β` whose coefficient sum is an odd integer (Θ80.3, the parity test). The residue, rigid charged types, is the search for a test function whose pairing with `RΦ` is computable and nonzero; the natural candidates are the monomials of the deeper faces (`𝔉_1`, `𝔉_∞`, whose pairings are the face sums of Θ85) and the moments of the rapidity below.

**Θ93.3 The trace-form Hilbert space** `[P]`. `K_1^+ ⊗ ℝ ≅ ℝ^{n/2}` with `⟨x, y⟩ = Tr_{K_1^+/ℚ}(xy)` is a Euclidean space on which the Galois group acts by isometries; the `τ`-even subspace is `K_0^+` and the `τ`-odd subspace is `\cos(2π/n)K_0^+`, orthogonal to it. Since `ψ_0 ∈ K_1^+` (Θ88.1) and `Φ ∝ [ψ_0]_0 = \tfrac12(ψ_0 + τψ_0)`,
> **an accident is `ψ_0 ⊥ K_0^+`; (Core₂) holds at `k` iff `Tr_{K_1^+/ℚ}(ψ_0\,c) ≠ 0` for some `c ∈ K_0^+`, in particular if the orbit sum `Tr_{K_1^+/ℚ}(ψ_0) = Σ_mψ_0^{(m)}` of the real rapidities is nonzero.**
The test functions here are the elements of `K_0^+`: `c = 1` is the orbit mean of the rapidity, `c = 2\cos(4π m'/n)` its harmonics along the quarter-folded circle. By equidistribution (Θ76.4) the normalised orbit mean tends to the coset mean of `ψ_0` where that converges, which turns the criterion into a mean-value statement on the smooth domain `[D]`.

**Θ93.4 What the Hilbert space does and does not give** `[D]`. It gives the exact shape of the problem: a positive semidefinite form `R^*R` depending only on the type, a fixed vector `Φ_•` independent of the horizon, and the statement that the vector never lies in the kernel of an admissible form; it gives the proof principle, one test vector per type; and it classifies the known results as choices of test vector. It does not choose the test vector for the rigid charged types; there the computable pairings are the face sums, and the residue is the face-resonance list of Θ85. **The prize is not proved.**

---

## Θ94. Extending the problem: across octaves (the `2^{n_1}` siblings of a configuration have certificates equal to the Walsh–Hadamard transform of the parent's twisted parity components, with the energy identity `Σ_ε|Φ(εσ)|^2 = 2^{n_1}Σ_ρ|σ^ρΦ_ρ(σ^2)|^2`), across levels `2^a` (the tower of hole sums `H_a = Tr_{K/K_0^{(a)}}ρ(h)` over the `2^a` subharmonic holes `μ_{2^{a+1}} ∖ μ_{2^a}`, merge-invariant, with the fibre recursion `ρ(h) + ρ(−h) = (D(h)^2 + D(−h)^2)/D_{σ^2}(h^2)`), and across classes mod `2^a`; by-product: the Pell coordinates never vanish at an odd number of admissible points, `v(a) = 2m − 2`, `v(b) = 2m` `[P]`/`[D]`/`[C]` (2026-10-05; general, no cases)

**Θ94.1 Across octaves: siblings and the Hadamard transform** `[P]`. The parent recursion (Θ69–70) `Φ(σ) = Σ_{ρ ∈ \{0,1\}^{n_1}}σ^ρΦ_ρ(σ^2)` expresses the certificate at a configuration through universal components evaluated at its parent `s = σ^2`. The `2^{n_1}` configurations with the same parent are the siblings `εσ`, `ε ∈ \{±1\}^{n_1}`, all admissible when `σ` is (`k_j ≢ k_l \bmod 2n`), and
> **`Φ(εσ) = Σ_ρ ε^ρ\,σ^ρΦ_ρ(s)`:  the vector of sibling certificates is the Walsh–Hadamard transform of the twisted component vector `(σ^ρΦ_ρ(s))_ρ`,  hence `Σ_ε|Φ(εσ)|^2 = 2^{n_1}Σ_ρ|σ^ρΦ_ρ(s)|^2`.**
Moving up one octave is a Hadamard transform; (Core₂) for a whole sibling family is "the Hadamard transform of the twisted components has no zero entry", and a sibling family can be entirely silent only if all components vanish at the parent. The energy identity is Parseval for the group `\{±1\}^{n_1}`; combined with the rung recursion (Θ78) it gives the energy bookkeeping in both directions of the tower.

**Θ94.2 Across levels: the tower of hole sums** `[P]`. For `a ≥ 0` let the level-`a` holes be `μ_{2^{a+1}} ∖ μ_{2^a}` (the `2^{a+1}`-th subharmonics of the fundamental), the class-`1 \bmod 2^a` configurations the coset `ζμ_{2n/2^a}`, and `K_0^{(a)} = ℚ(ζ_{2n/2^a})`, so that `Gal(K/K_0^{(a)}) = ⟨τ_a⟩ ≅ ℤ/2^a`, `τ_a(σ) = ζ_{2^a}σ` on the class, trivial on the holes. Then
> **`H_a(σ) := Σ_{h^{2^a} = −1}ρ_σ(h) = Tr_{K/K_0^{(a)}}\big(ρ_σ(ζ_{2^{a+1}})\big)`**
is the level-`a` analogue of the pure hole sum (level `4` is `a = 2`; the prize certificate adds the moment prefactor `W_h`). Properties: (i) *merge invariance:* `ρ_{(σ, −σ, R)}(h) = ρ_R(h)` since the antipodal factors cancel, so `H_a(σ, −σ, R) = H_a(R)` at every level, the antipode being the centre of `ℤ/2^a` for all `a ≥ 1`; (ii) *fibre recursion:* the level-`(a+1)` holes lie in pairs `±h` over the level-`a` hole `h^2`, and `ρ_σ(h) + ρ_σ(−h) = (D_σ(h)^2 + D_σ(−h)^2)/(D_σ(h)D_σ(−h))` with `D_σ(h)D_σ(−h) = ∏_j(h^2 − σ_j^2) = D_{σ^2}(h^2)`, the parent's chord product at the parent's hole, and `D_σ(h)^2 + D_σ(−h)^2 = 2Σ_{|ρ| \text{ even}}(−2h)^{|ρ|}σ^ρ𝒫_h(s_{∖ρ})` by Θ70.1: **`H_{a+1}(σ) = Σ_{h' \text{ level } a}\dfrac{2Σ_{|ρ| \text{ even}}(−2h)^{|ρ|}σ^ρ𝒫_h(s_{∖ρ})}{D_s(h')}`**, the finer level's hole sum is a sum over the coarser level's holes of parity-even chord data of the parent over the parent's chord product; (iii) *base cases:* `H_0 = ρ_σ(−1) = (−1)^{n_1}∏_j(1 + σ_j)/(1 − σ_j)`, a unit, never zero; `H_1 = ρ_σ(i) + ρ_σ(i)^{−1}`, zero iff `ρ_σ(i) = ±i` iff `∏_j\cot(θ_j/2) = ±1`, the cotangent-product condition; `H_2 = Σ_{h^4 = −1}ρ(h)` is the level-`4` sum without prefactor, zero iff `ρ_1 + ρ_1^{−1} = −(ρ_3 + ρ_3^{−1})`, which with `ρ_1^2 = ũ/u`, `ρ_3^2 = uũ` (Θ49) is a relation between the two Pell holonomies. The class condition `k ≡ 1 \bmod 2^a` is again the complement of the extinction loci: the holes are in class `0`, and the sign-reversing symmetries of a level-`a` certificate (inversion, and `τ_a` when the prefactor makes it odd) fix multisets outside the class or containing antipodes `[D]`.

**Θ94.3 By-product: the Pell coordinates never vanish at an odd number of points** `[P]`. For `m` odd admissible points, each `1/y_j = π^{−2}·(\text{unit} ≡ 1 \bmod π)` (Θ82.4), so `v(Σ_j1/y_j) = −2` exactly, and with the Pell blocks (Θ57) `b = (−1)^m[e_m + 2e_{m−2} + ⋯]`, `a = (−1)^{m−1}[e_{m−1} + 2e_{m−3} + ⋯]`, `e_{m−1} = e_mΣ1/y_j`, blocks `n − 4` apart:
> **`v_π(b) = 2m`, `v_π(a) = 2m − 2`, and the same for `b̃, ã`; hence `a, b, ã, b̃ ≠ 0` at every admissible configuration with an odd number of points (`n > 4`), and `u = L_+/L_− ≡ 1 \pmod{π^{n/2 − 2}}`.**
This settles the sub-statement `a(R) ≠ 0` of Θ79.2 for odd `|R|`; for even `|R|` (the facet `𝔉_1`) the secant sum can cancel and the question stays open. In particular `H_2`'s zero condition `ũ = −1` (`b̃ = 0`) never occurs, and the deep face form `𝔉_∞ = ã(2P_{−1}a + b) + i\,ab̃` has all four Pell factors nonzero for odd `|R|`.

**Θ94.4 What the extensions suggest** `[C]`/`[D]`. The natural extended problem is the pair (level `a`, horizon `n`) with the class `1 \bmod 2^a`: (Core_a) asks that the level-`a` certificate (the trace of prefactor times holonomy over the `2^a` subharmonic holes) never vanish at admissible configurations; the level is the order of the hole group, the octave is the horizon, and "mod `2` everywhere" is the tower in both directions. The Hadamard transform across octaves and the fibre recursion across levels are the two exact transport laws; the uncharged-type theorem should generalise with charge in `2^aℤ`, and the merge at the antipode persists at all levels. Whether the pure hole sums `H_a` satisfy (Core_a) for `a ≥ 2` is a cleaner test problem than the prize certificate, with the same Galois, Pell and `2`-adic structure and no moment prefactor. **The prize is not proved.**

---

## Θ95. The general elementary function of all certificates: at every level `a ≥ 2` and for every prefactor, `H_a = 2^aΣ_jw_j\big[M_∞(W) − 2r_a(σ_j)W(−σ_j)\big]` with the cocycle weights `w_j = ∏_{l≠j}(σ_j + σ_l)/(σ_j − σ_l)` (summing to `1` for odd `n_1`), the moment constant `M_∞(W) = [Wρ]_{(0)}` at infinity, and the geometric series `r_a(σ) = σ^{2^a}/(1 + σ^{2^a}) = Σ_{t≥1}(−1)^{t−1}σ^{t2^a}`; the pure hole sum is `2^a⟨−i\tan(2^{a−1}θ)⟩_w` and vanishes identically beyond the horizon; the prize certificate is `4[Φ_∞ − i⟨\tan 2θ·W(−σ)⟩_w]` with `Φ_∞ = −ΩP_1 + Ω'P_{−1} + \tfrac i2Ξ_2(P_1^2 + P_{−1}^2)` `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ95.1 Sampling at level `a` by residues** `[P]`. The level-`a` holes are the poles of `K_a(z) = 2^az^{2^a−1}/(z^{2^a} + 1) = \frac{d}{dz}\log(z^{2^a} + 1)`, each with residue `1`. For a Laurent prefactor `W(z)` of order `≤ 2` at `0` and `a ≥ 2`, the function `W(z)ρ_σ(z)K_a(z)` has poles only at the holes, at the antipodes `−σ_j` and at `∞`, so the residue theorem gives
> **`H_a := Σ_{h^{2^a}=−1}W(h)ρ_σ(h) = 2^aM_∞(W) − 2^{a+1}Σ_j r_a(σ_j)\,W(−σ_j)\,w_j`,**
with `M_∞(W) = [W(z)ρ_σ(z)]_{(0)}` the constant term of the expansion at `∞` (`ρ = 1 − 2P_1z^{−1} + 2P_1^2z^{−2} + ⋯`), `r_a(σ) = σ^{2^a}/(1 + σ^{2^a})`, and `w_j = 1/ρ^{(j)}(σ_j) = ∏_{l≠j}(σ_j + σ_l)/(σ_j − σ_l) = i^{n_1−1}∏_{l≠j}\cot\tfrac{θ_l − θ_j}2` the cocycle weights (the residue at `−σ_j` uses `ρ^{(j)}(−σ_j) = 1/ρ^{(j)}(σ_j)`). Level `4` is `a = 2` and recovers Θ50.1.

**Θ95.2 The cocycle weights** `[P]`. `Σ_jf(σ_j)w_j = −\mathrm{Res}_∞ − \mathrm{Res}_0` of `f(x)P(x)/(2xΠ(x))`, `P = ∏(x + σ_l)`, `Π = ∏(x − σ_l)`, `P/Π = ρ^{−1}`; hence
> **`Σ_jw_j = 1` for odd `n_1` (and `0` for even), `⟨σ⟩_w = P_1`, `⟨σ^{−1}⟩_w = P_{−1}`, `⟨σ^2⟩_w = P_1^2`, `⟨σ^{−2}⟩_w = P_{−1}^2`,** and in general `⟨σ^m⟩_w = \tfrac12[ρ^{−1}]_{(−m)}` (`m ≥ 1`, expansion at `∞`), `⟨σ^{−m}⟩_w = −\tfrac12[ρ^{−1}]_{(m)}` (expansion at `0`).
`Σw_j = 1` is the classical identity `Σ_j∏_{l≠j}\cot(x_j − x_l) = \sin(mπ/2)` (residues of `∏_l\cot(z − x_l)` over a period), valid for `σ_j ≠ ±σ_l`, i.e. on the admissible locus; the weights blow up at coincidences and vanish at antipodes, they are the collision structure of the configuration.

**Θ95.3 The pure hole sum** `[P]`. With `W = 1`, `M_∞ = 1`, so by `Σw_j = 1`
> **`H_a = 2^aΣ_jw_j\big(1 − 2r_a(σ_j)\big) = 2^aΣ_jw_j\frac{1 − σ_j^{2^a}}{1 + σ_j^{2^a}} = 2^a\big⟨−i\tan(2^{a−1}θ)\big⟩_w`:**
the level-`a` pure certificate is the cocycle-weighted average of the tangent of the `2^{a−1}`-fold angle. Beyond the horizon (`2^a ≥ 2n`, so `σ_j^{2^a} = 1`, `r_a = \tfrac12`, `\tan(2^{a−1}θ_j) = 0`) it vanishes identically: `H_a ≡ 0` for every odd configuration. The geometric series `r_a(σ) = Σ_{t≥1}(−1)^{t−1}σ^{t2^a}` is the alternating series of the `2^a`-th subharmonic powers, Grandi's `1 − 1 + 1 − ⋯ = \tfrac12` at a torsion point beyond the horizon; the certificate at finite level is its truncation, `1 − 2r_a = −i\tan(2^{a−1}θ)`, and "zero when summed to infinity" is exact here.

**Θ95.4 The prize certificate in this form** `[P]`. For the level-`4` prefactor `W = B + Ωz + Ω'z^{−1} + \tfrac i2Ξ_2(z^2 − z^{−2})`, `Φ_∞(W) := M_∞(W) − ⟨W(−σ)⟩_w` evaluates termwise by Θ95.2 (`B`: `1 − 1 = 0`; `Ωz`: `−2P_1 + P_1`; `Ω'z^{−1}`: `0 + P_{−1}`; `z^{±2}`: `2P_1^2 − P_1^2` and `0 − P_{−1}^2`) to
> **`Φ_∞ = −ΩP_1 + Ω'P_{−1} + \tfrac i2Ξ_2(P_1^2 + P_{−1}^2) = \tfrac i4\big[Ξ_2(ê_1^2 − ẽ_1^2) + 4(αẽ_1 − α̃ê_1) + 4(β̃ − β)ê_1ẽ_1\big]`,**
a polynomial of degree `≤ 4` in the first three harmonics, the general elementary function at infinity; and since `1 − 2r_2(σ) = −i\tan 2θ = iy z/c` (`c = 2\cos 2θ` the Pell norm),
> **`H = 4\big[Φ_∞ − i\,Σ_jw_j\tan(2θ_j)\,W(−σ_j)\big]`,  `Φ_{n_1} = −\tfrac{i^{n_1}}8\big(∏c_j\big)H`:**
the prize certificate is four times the infinite-level moment polynomial minus the cocycle-weighted average of `\tan 2θ` times the prefactor at the antipode. An accident is the equality `Φ_∞ = i⟨\tan 2θ·W(−σ)⟩_w`.

**Θ95.5 Reading and what remains** `[D]`. This is the thesis in exact form: one elementary function for all certificates, levels and prefactors (a weighted average over the points of `M_∞ − 2r_aW(−σ)`), an infinite-level value that is a moment polynomial (zero for the pure sum, `Φ_∞` for the prize), a geometric series in the subharmonic powers whose Grandi value at infinity is `\tfrac12`, and the finite level as the truncation. "Bounding the prize-prime accidents" now means: the moment polynomial `Φ_∞` and the tangent average `i⟨\tan 2θ·W(−σ)⟩_w` never coincide at admissible configurations (the characteristic-zero core), and coincide modulo `p` only for a bounded fraction (the prize). The `2`-adic sizes are visible: `Φ_∞` is a polynomial in integral moments, while the tangent average carries the Pell norms `c_j` (`v = 4`) in its denominators and the weights `w_j` (units off collisions), so the two sides live at different scales and the equality forces the cancellation inside the tangent average that Θ33's shadow measures. The structure is now entirely explicit; the nonvanishing is not proved. **The prize is not proved.**

---

## Θ96. Nonvanishing at infinity is false in both senses, and that is the content: at infinite level the pure hole sum is identically zero and the prize part `Φ_∞` reduces to a cubic-harmonic bracket with a vanishing diagonal at `n_1 = 5`; at the point at infinity (`σ → ∞`, which is `z = iy`, which is "mod `2`") the chiral expansion `Φ = Σ_{T ⊆ [n_1]}2^{|T|}(\text{units})·D_TG(y, iy)` shows the certificate's `2`-adic digits are the layers below infinity and its layer `0`, the `y`-only certificate pairing the `\sqrt2`- and `\sqrt{−2}`-Pell data, vanishes to order `π^n` at every admissible point `[P]`/`[D]` (2026-10-05; general, no cases)

**Θ96.1 Infinite level** `[P]`/`[D]`. By Θ95.3 the pure hole sum beyond the horizon is `2^a⟨−i\tan(2^{a−1}θ)⟩_w ≡ 0`: there is nothing to prove nonzero. For the prize prefactor the infinite-level part is `Φ_∞ = −ΩP_1 + Ω'P_{−1} + \tfrac i2Ξ_2(P_1^2 + P_{−1}^2)`. Using `ê_1^2 − ẽ_1^2 = 2ê_1^2 + O(π^{2n})` (from `ẽ_1 = i(ê_1 − 2P_{−1})`, Θ96.2) and the valuations `v(ê_1) = v(ẽ_1) = 2`, `v(A), v(Ã) ≥ 6`, one gets `Φ_∞ = \tfrac i2Ξ_2ê_1^2 + i(Aẽ_1 − Ãê_1) + O(π^{2n})` with `v(Aẽ_1 − Ãê_1) ≥ n + 7`, and `Ξ_2 = −2i\,𝔅 + O(π^{2n+4})` with the cubic-harmonic bracket
> **`𝔅 := e_3(y)P_{−1} − e_1(y)Σ_jσ_j^{−1}e_2(y^{(j)}) = P_{−1}(e_3 − e_1e_2) + e_1^2(n_1 + P_{−2}) − e_1(P_1 + 2P_{−1} + P_{−3})`,**
so that **`Φ_∞ = 𝔅\,ê_1^2 + O(π^{n+7})`: `Φ_∞ ≠ 0` whenever `v(𝔅) < n + 3`, with `v(Φ_∞) = v(𝔅) + 4`.** The leading residues of `𝔅` cancel (`C(n_1,3) − n_1C(n_1−1,2) = −2C(n_1,3)`), and at the diagonal `σ_j = σ`: `𝔅 = σ^{−1}y^3n_1^2(n_1 − 1)(5 − n_1)/3`, which vanishes for `n_1 = 5` (the factor `n_1 − 5` of Θ62.2 again) and is `2`-adically deep (`v ≥ 2n + 6`) otherwise, so the valuation of `𝔅` at admissible points is decided by the deviation digits of the `k_j` below level `2n`. The top face of `Φ_∞` is the degree-`4` form `−2(e_3 − e_1e_2)e_1 − (S_1 + (n_1 − 1)e_1)e_1^3 + e_3e_1^2P_{−1}` (`e_k = e_k(σ)`, `S_1 = Σ_{a<b<c}(σ_aσ_bσ_c^{−1} + \text{sym})`), with diagonal value `−σ^4n_1^2(n_1 − 1)(n_1 + 1)(n_1^2 − 2)/3 ≠ 0`. Whether `𝔅`, hence `Φ_∞`, vanishes at some admissible configuration is not decided here; it is a simpler Diophantine statement about the first three harmonics, of the same digit nature as the core, and `Φ_∞ ≠ 0` would not imply (Core₂) anyway (Θ95.4).

**Θ96.2 The chiral expansion: the point at infinity is "mod `2`"** `[P]`. `y_j − iz_j = 2σ_j` and `y_j + iz_j = 2σ_j^{−1}` exactly, so
> **`z_j = iy_j − 2iσ_j^{−1}`:** the `z`-coordinates are `i` times the `y`-coordinates up to a term divisible by `2`, and the locus `z = iy` is `σ^{−1} = 0`, the point at infinity of every coordinate.
Taylor-expanding `G(y, z)` in the `z`-variables around `z = iy` (finite, `G` has degree `≤ 2` in each `z_j`), with `(z_j − iy_j)^{μ_j}/μ_j! = −2iσ_j^{−1}` (`μ_j = 1`) or `−2σ_j^{−2}` (`μ_j = 2`),
> **`Φ(σ) = Σ_{T ⊆ [n_1]}\;2^{|T|}\;Σ_{μ: \text{supp}μ = T,\,μ_j ∈ \{1,2\}}\Big(∏_{j ∈ T}c_{μ_j}σ_j^{−μ_j}\Big)\,∂_z^{μ}G(y, iy)`,  `c_1 = −i`, `c_2 = −1`:**
a subset expansion in powers of `2`, the layer `|T| = t` carrying `2^t` times integral data. Hence the `2`-adic digits of the certificate at a torsion point are the chiral layers: layer `0` is the **`y`-only certificate** `G_0(y) := G(y, iy)`, in which `L̃_±(iy) = (−i)^{n_1}∏_j(y_j ± i\sqrt2)` are the Pell factors at `\sqrt{−2}`, so `G_0` pairs the `\sqrt2`-Pell data of the real configuration `y` with its `\sqrt{−2}`-Pell data; layer `1` is `−2iΣ_jσ_j^{−1}∂_{z_j}G(y, iy)`, the one-point chiral derivatives; and so on, exactly the parity-component structure of Θ70 seen from infinity. Since `v_π(Φ(k)) ≥ n + 4n_1` and the layers `t ≥ 1` have `v ≥ n`,
> **`v_π\big(G_0(y^0)\big) ≥ n` at every admissible configuration: the value at the point at infinity is zero modulo `2`.**
The uncharged-type theorem Θ77.4 is the archimedean face of the same fact: the top face of `Φ`, which is the `σ → ∞` limit, is what survives at layer `0`, and `|P_1|^2 − 1 ≠ 0` is its nonvanishing as a polynomial, while at torsion points the layer itself is `2`-adically negligible and the certificate lives in the layers `t ≥ 1`, i.e. in the finite corrections `2σ^{−1}` of the chiral defect.

**Θ96.3 Reading** `[D]`. Both infinities give zero: the infinite level (Grandi's `\tfrac12`, `H_a ≡ 0`) and the point at infinity (`G_0 ≡ 0 \bmod 2` at torsion). The certificate is entirely a finite object: the truncation `−i\tan(2^{a−1}θ)` of the subharmonic series in the level direction, and the layers `t ≥ 1` of the chiral expansion in the point direction. This is the thesis "zero at infinity, exact count when truncated" in exact form, and it says why "prove it at infinity" cannot be the route: at infinity there is nothing, and the nonvanishing is the statement that the finite layers do not cancel, which is the digit hierarchy of Θ80–83 with a new organisation, by subsets of chirally defective points, matching the faces of the polytope layer by layer. **The prize is not proved.**

---

## Θ97. Horizon versus infinity, and the exact accident ledger: the Galois orbit is exactly equidistributed modulo its relation lattice (the stone has no error term), so `\log|N(Φ(k))| = n·m(Φ) + n·Σ_{γ ∈ Λ_n(k) ∖ 0}(−1)^{γ·k/n}\widehat{\log|Φ|}(γ)` and the total odd-prime accident mass at `k` is this minus `v_π(Φ(k))\log 2`; the finite-field Riemann hypothesis (Deligne) enters only in the count of prize-prime accidents over configurations, as the error term of a point count on the torsion subgroup `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ97.1 Horizon versus infinity** `[D]`. The horizon `n` is the resolution: which torsion points exist, which relation patterns are realisable, how deep the tree goes. Infinity is three different limits, and in each the horizon-`n` statement is exact rather than approximate: (i) horizon `→ ∞` with the exponent structure fixed is the curve `t ↦ t^k` and the Mahler measure `m(Φ|_{C_T})`; the finite-horizon energy is the exact Parseval `Q_k = ∫_{C_T}|Φ|^2` (Θ75), no limit taken; (ii) level `→ ∞` (all subharmonics) is Grandi's `\tfrac12` and the pure certificate vanishes there; the finite level is the exact truncation `−i\tan(2^{a−1}θ)` (Θ95); (iii) the point at infinity `σ → ∞` is `z = iy`, i.e. "mod `2`", where the certificate's layer `0` vanishes; the finite horizon lives in the chiral layers `t ≥ 1` (Θ96). So "the problem at infinity" is always the smooth-domain object (a polynomial on a torus, a Mahler measure, a face), and the horizon is where the arithmetic truncates it exactly.

**Θ97.2 The orbit is exactly equidistributed modulo the relation lattice** `[P]`. For any trigonometric polynomial or `L^1` function `f` on `T^{n_1}` with Fourier coefficients `\hat f(γ)`, the stone Θ61.1 gives, with no error term,
> **`Σ_{m \text{ odd} \bmod 2n}f(ζ^{mk}) = n\,Σ_{γ ∈ Λ_n(k)}(−1)^{γ·k/n}\,\hat f(γ)`,  `Λ_n(k) = \{γ : γ·k ≡ 0 \bmod n\}`,**
because the Weyl sums of the orbit are `Σ_{m \text{ odd}}e(mγ·k/2n) = n(−1)^{γ·k/n}[n \mid γ·k]`: every character off the relation lattice sums to zero exactly, every character on it is constant. There is no Riemann hypothesis to invoke for the orbit; "the primes fall on the line" is here the exact statement that the orbit's only non-cancelling frequencies are the relations, with the sign `(−1)^{γ·k/n}` of the reflection.

**Θ97.3 The exact ledger of accidents at a configuration** `[P]`/`[D]`. Take `f = \log|Φ|`, integrable on the torus (logarithmic singularities on the zero set), with `\hat f(0) = m(Φ)` the Mahler measure, and `k` not an accident. Then, formally by Θ97.2 and exactly by the product formula (Θ89.1),
> **`\log|N(Φ(k))| = Σ_{m \text{ odd}}\log|Φ(ζ^{mk})| = n\,m(Φ) + n\,Σ_{γ ∈ Λ_n(k) ∖ 0}(−1)^{γ·k/n}\widehat{\log|Φ|}(γ)`,**
> **`Σ_{p \text{ odd}}v_p\big(N(Φ(k))\big)\log p = \log|N(Φ(k))| − v_π(Φ(k))\log 2`:**
the total mass of odd-prime accidents of the configuration (all primes, all multiplicities, weighted by `\log p`) equals the Mahler measure times `n`, plus the relation-lattice sum of the Fourier coefficients of `\log|Φ|` (which decay, so the short relations, the type, dominate), minus the `2`-adic depth read off the shadow (Θ33). The divisibility of the integer `N(Φ(k))` is thereby accounted for exactly: its `2`-part is the tree, its odd part is the Mahler measure corrected by the type. (The Fourier-series step is formal where `\log|Φ|` is singular; the product-formula identity and the `γ = 0` term are rigorous, the lattice correction is the exact content of the discrepancy of the orbit `[D]`.) The number of distinct odd primes with an accident at `k` is at most this mass divided by `\log 3`, and up to the prize prime `p` it is at most the mass divided by `\log p` for the primes above `p`'s size.

**Θ97.4 Where the finite-field Riemann hypothesis enters** `[D]`. The other count, prize-prime accidents over configurations, is `\#\{k : Φ(ζ̄^k) = 0 \text{ in } 𝔽_p\}`, a count of `𝔽_p`-points of the hypersurface `Z(Φ)` on the torsion subgroup `H = μ_{2n}(𝔽_p)`, `|H| = 2n`, restricted to the admissible class. Writing the indicator as `\tfrac1pΣ_te(tΦ(x)/p)`,
> **`\#\{k\} = \dfrac{|H|^{n_1}}{p}\cdot(\text{admissible fraction}) + \dfrac1p\,Σ_{t ≠ 0}\,Σ_{x ∈ H^{n_1}}e(tΦ(x)/p)`,**
the main term being the "random" expectation of Θ89.3 and the error an exponential sum over a multiplicative subgroup. Its cancellation is the finite-field Riemann hypothesis (Weil, Deligne) when the sum can be unfolded to the full group (`H` the image of `x ↦ x^{(p−1)/2n}`, giving a Weil sum of degree multiplied by `(p − 1)/2n`), which is nontrivial only when `|H|` is large against `\sqrt p`; in the prize regime `|H| ≈ 2^{33}`, `p ≈ 2^{64}`, this is the borderline `|H| ≈ \sqrt p`, the regime of Bourgain–Konyagin subgroup bounds. This is the genuine place for the `p`-adic Riemann hypothesis in the problem, and it is a statement about the fraction of accidents at one prime, not about any single configuration. The structural zeros, torsion cosets of `Z(Φ)` reduced mod `p`, contribute exactly `|D ∩ H^{n_1}|` each, no randomness: **the exact number of prize-prime accidents is the sum of the face-resonance cosets' point counts (exact, from the finite list) plus the random term `|H|^{n_1}/p` plus the Deligne-type error.**

**Θ97.5 The `2`-adic side has no Riemann hypothesis and needs none** `[P]`. The exact `2`-adic valuation is `\min_m(m + n\,v_2(c_m))` with no ties (Θ50.2): an ultrametric minimum attained once, the first unpaired level of the tree. That is the `2`-adic analogue of "primes on the line": there is no error term because the valuation is a digit, and the only question is which digit, the finite list again. **The prize is not proved.**

---

## Θ98. `\sqrt2` and `\sqrt p` are the same object at two primes: Gauss sums. `G(χ_8) = 2\sqrt2`, `G(χ_{−8}) = 2i\sqrt2` are the Gauss sums of the two quadratic characters of conductor `8`, the Pell holonomies are `u = \exp(G(χ_8)L(P, χ_8))`, `ũ = \exp(G(χ_{−8})L(P, χ_{−8}))`, the hole square is the conductor-`8` structure at the prime `2`; over `𝔽_p` the torsion subgroup is cut out by the characters of `2`-power order whose Gauss sums have exact `p`-adic valuations given by `2`-adic digits (Stickelberger, Gross–Koblitz), and `\sqrt p` is their absolute value; the Weil pair `(α, \barα)` with `α\barα = p` is the `p`-analogue of the Pell pair `(L_+, L_−)` with `L_+L_− = ∏c_j` `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ98.1 `\sqrt2` is a Gauss sum** `[P]`. The two primitive quadratic characters of conductor `8` have Gauss sums
> **`G(χ_8) = Σ_{a \bmod 8}χ_8(a)ζ_8^a = ζ_8 − ζ_8^3 − ζ_8^5 + ζ_8^7 = 2(ζ_8 + ζ_8^{−1}) = 2\sqrt2`,  `G(χ_{−8}) = ζ_8 + ζ_8^3 − ζ_8^5 − ζ_8^7 = 2(ζ_8 + ζ_8^3) = 2i\sqrt2`.**
So the Pell field `ℚ(\sqrt2) = ℚ(ζ_8)^+`, the hole abscissae `±\sqrt2`, the Pell norm `y^2 − 2` and the four holes `μ_8 ∖ μ_4` are the conductor-`8` Gauss-sum structure of the prime `2`. By Θ64 the Pell logarithms are
> **`\log u = G(χ_8)\,L(P, χ_8)`,  `\log ũ = G(χ_{−8})\,L(P, χ_{−8})`,  `L(P, χ) := Σ_{m \text{ odd}}χ(m)P_m/m`,**
Gauss sum times the configuration's `L`-value at the character: the `y`-side is twisted by `χ_8`, the `z`-side by `χ_{−8}`, which is the shape of a functional equation `L(s, χ) ↔ G(χ)L(1 − s, \barχ)`. The pair `(L_+, L_−) = (b + \sqrt2a, b − \sqrt2a)` has product the Pell norm `∏_jc_j` (the hole content) and ratio `u = e^{\log u}`; `|L_+| = |L_−|` iff `L(P, χ_8) = 0`, the configuration's `L`-value at `χ_8` vanishing, which is what "on the line" means for the Pell pair.

**Θ98.2 `\sqrt p` is the same thing at `p`** `[P]`/`[D]`. For every nontrivial character `χ` of `𝔽_p^×`, `|G(χ)| = \sqrt p`: square-root cancellation of a character sum, the content of the Riemann hypothesis over `𝔽_p` for curves, and Deligne's for higher dimension. The torsion subgroup `H = μ_{2n}(𝔽_p)` (`p ≡ 1 \bmod 2n`) is the kernel of the `2n`-th power map and is cut out by the characters of `2`-power order, `1_H = \tfrac{2n}{p−1}Σ_{χ^{2n}=1}χ`: the `p`-adic images of the Galois characters of the horizon. Their Gauss sums are not merely of absolute value `\sqrt p`; they factor exactly: by Stickelberger (and Gross–Koblitz as `p`-adic Gamma values), for the `2n`-th power character `χ_j = ω^{−j(p−1)/2n}` (`ω` Teichmüller) the valuation of `g(χ_j)` at the prime above `p` is `j/2n` in the normalisation `v(p) = 1`,
> **`|g(χ_j)|_p = p^{−j/2n}`:** the `2`-adic index `j` of the torsion character is the `p`-adic valuation of its Gauss sum, exactly. Divisibility at `p` is read off `2`-adic digits.
A Weil number `α` with `α\barα = p` is the `p`-analogue of the Pell pair: product `p` in place of the hole content `∏c_j`, phase in place of `e^{\log u}`, and "on the line" `|α| = \sqrt p` in place of `L(P, χ_8) = 0`.

**Θ98.3 Three square roots** `[D]`. The problem has three groups and three square-root cancellations: the holes `μ_8` at the prime `2` (`\sqrt2`, the Gauss sum of conductor `8`, the level); the orbit `μ_{2n}` at the horizon (`\sqrt n`: Parseval over the orbit is exact, `Σ_m|Φ^{(m)}|^2 = nQ_k`, the fold coefficients being the Gauss sums of the certificate over its orbit, so the "Riemann hypothesis of the horizon" is a theorem with no error term, Θ97.2); and the field `𝔽_p` at the prize prime (`\sqrt p`, Weil–Deligne, needed for the count over configurations, Θ97.4). In the prize regime `2n ≈ \sqrt p`, the second and third coincide in size: the torsion subgroup is as large as the Gauss sum, which is why the plain Weil bound is borderline there and the structure of the `2`-power characters (Stickelberger's exact valuations, Bourgain–Konyagin for subgroups of size `\sqrt p`) is the tool that fits.

**Θ98.4 What this suggests for the prize count** `[D]`. Unfold the count of Θ97.4 through the `2`-power characters: `Σ_{x ∈ H^{n_1}}e(tΦ(x)/p) = (\tfrac{2n}{p−1})^{n_1}Σ_{χ_1, …, χ_{n_1}}Σ_{x ∈ (𝔽_p^×)^{n_1}}χ_1(x_1)⋯χ_{n_1}(x_{n_1})e(tΦ(x)/p)`, mixed multiplicative–additive sums twisted by `2`-power characters, each of Deligne size `≲ p^{n_1/2}` and each carrying, for monomial parts, Gauss-sum factors with Stickelberger valuations. The `2`-adic structure of the certificate (its fold along `k`) and the `p`-adic valuations of the twisting Gauss sums are then two readings of the same digits `j/2n`, which is the precise form of "the divisibility gives the exact number": the exact `p`-adic sizes of the character contributions are `2`-adic digits. Turning this into a bound in the borderline regime is not done here. **The prize is not proved.**

---

## Θ99. What `n/p` is: the inverse of twice the odd cofactor `m = (p − 1)/2n`, the density of the `2`-power torsion in `𝔽_p^×`; at the prize field Koala Bear `q = 2^{31} − 2^{24} + 1` it is `n = 2^{23}`, `m = 127`, `n/q ≈ 1/254`; the finite-field Riemann hypothesis bounds the prize-prime accident count with saving `(\sqrt p/m)^{n_1}`, decisive when `m ≪ \sqrt p` (Koala Bear, Baby Bear), borderline when `m ≈ \sqrt p` (Goldilocks) `[P]`/`[D]` (2026-10-06)

**Θ99.1 The ratio** `[P]`. With `p − 1 = 2^{a}·m`, `m` odd, the `2`-power torsion of `𝔽_p^×` is `μ_{2^a}`, the horizon is `2n = 2^a`, and
> **`\dfrac{2n}{p − 1} = \dfrac1m`,  `\dfrac np = \dfrac{1}{2m}\Big(1 − \dfrac1p\Big)`:** `n/p` is half the density of the torsion subgroup in the multiplicative group, the reciprocal of its index.
Prize fields: **Koala Bear** `q = 2^{31} − 2^{24} + 1`, `q − 1 = 2^{24}·127`, `n = 2^{23}`, `m = 127` (a Mersenne prime), `n/q ≈ 1/254`; Baby Bear `2^{31} − 2^{27} + 1`, `n = 2^{26}`, `m = 15`, `n/p ≈ 1/30`; Goldilocks `2^{64} − 2^{32} + 1`, `n = 2^{31}`, `m = 2^{32} − 1 = 3·5·17·257·65537` (the five Fermat primes), `n/p ≈ 2^{−33}`; M31 `= 2^{31} − 1` has `a = 1`, no room, its quadratic extension QM31 has `2^{32}`.

**Θ99.2 The three roles of `n/p`** `[P]`/`[D]`. (i) *Accident rate.* For one configuration, each of its `n` conjugates vanishes modulo its prime above `p` with heuristic probability `1/p`, so `p \mid N(Φ(k))` with probability about `n/p` (Θ89.3); at the fixed prime `𝔭_1` the rate per configuration is `1/p`. (ii) *Sampling density.* The observer's domain budget relative to its range budget (Θ91): the torsion grid occupies `1/m` of the field. (iii) *The Weil saving.* Unfolding the subgroup through the `m` odd-order characters, `1_H = \tfrac1mΣ_{χ^m=1}χ`, the exponential sums over `H^{n_1}` of Θ97.4 become `m^{n_1}` mixed sums over `(𝔽_p^×)^{n_1}`, each of Deligne size `≤ C\,p^{n_1/2}` (Adolphson–Sperber, `C` from the Newton polytope of `Φ`), so
> **`\Big|Σ_{x ∈ H^{n_1}}e(tΦ(x)/p)\Big| ≤ C\,|H|^{n_1}\Big(\dfrac{m}{\sqrt p}\Big)^{n_1}`,  saving `(\sqrt p/m)^{n_1}`,  and  `\#\{k : Φ ≡ 0 \bmod 𝔭_1\} = \dfrac{|H|^{n_1}}{p}(\text{adm. fraction}) + O\Big(C|H|^{n_1}\big(\tfrac m{\sqrt p}\big)^{n_1}\Big)`.**
The saving is nontrivial iff `m < \sqrt p` iff `2n > \sqrt p` iff `n/p > 1/(2\sqrt p)`: the torsion subgroup must be larger than the Gauss-sum scale (Θ98.3). At Koala Bear `\sqrt q ≈ 2^{15.5}` against `m = 2^7`: saving `2^{8.5n_1}`, and the error is below the main term `|H|^{n_1}2^{−31}` as soon as `8.5n_1 > 31 + \log_2C`, i.e. for `n_1 ≥ 5` with any moderate `C`: **at the prize field the fraction of prize-prime accidents among admissible configurations is `1/q` up to lower order, provably by Deligne once `C` is made explicit** `[D]`. At Baby Bear (`m = 15`) better still; at Goldilocks `m ≈ \sqrt p` and the plain unfolding gives nothing, the Bourgain–Konyagin regime.

**Θ99.3 Assessment** `[D]`. `n/p` is the parameter that decides whether the finite-field Riemann hypothesis reaches the prize count: it does when the odd cofactor `m = (p − 1)/2n` is small against `\sqrt p`, which is the case for the §6.4 base field. The count it gives is the random one, `1/q` per configuration, plus the exact contributions of the structural cosets (Θ97.4); the characteristic-zero core says the structural cosets through admissible points do not exist, and remains the open part. **The prize is not proved.**

---

## Θ100. The trigonometry of `p`, `n`, `2`: `𝔽_p^× ≅ ℤ/2n × ℤ/m` is a torus of a `2`-adic angle and an odd angle, the discrete exponential is its trigonometric table, Gauss sums are its Fourier transform, the Gauss periods over the `2`-adic circle obey `Σ_{j<m}|η_j|^2 = p − 2n` (mean square `≈ 2n = |H|`, the normal size), and the uncertainty is that the torsion subgroup is maximally localised multiplicatively and maximally spread additively, so an accident is a coincidence of conjugate structures at the floor `1/p` blurred by `\sqrt m` `[P]`/`[D]` (2026-10-06)

**Θ100.1 The torus of angles** `[P]`. With `p − 1 = 2n·m`, `\gcd(2n, m) = 1`, the Chinese remainder theorem gives `𝔽_p^× ≅ ℤ/(p − 1) ≅ ℤ/2n × ℤ/m`: every nonzero residue has a **`2`-adic angle** `θ_2 ∈ ℤ/2n` and an **odd angle** `θ_m ∈ ℤ/m`; the torsion subgroup `H = μ_{2n}` is the circle `θ_m = 0`, its cosets `g^jH` the circles `θ_m = j`. The discrete exponential `\exp: (θ_2, θ_m) ↦ x ∈ 𝔽_p` is the trigonometric table: the additive coordinate of an angle, as `\cos, \sin` are the Cartesian coordinates of a real angle. The multiplicative characters `e(s_2θ_2/2n)e(s_mθ_m/m)` are the harmonics of the torus; the additive characters `e(tx/p)` are the harmonics of the line of values; the Gauss sums `G(χ) = Σ_xχ(x)e(x/p)` are the Fourier transform of the table, `|G(χ)| = \sqrt p` (Θ98.2).

**Θ100.2 The Gauss periods over the `2`-adic circle** `[P]`. `η_j := Σ_{x ∈ g^jH}e(x/p)`, `j ∈ ℤ/m`, the classical Gauss periods of index `m` (Gauss's cyclotomic periods; for `m = 2` the quadratic ones `(−1 ± \sqrt{±p})/2`). They are the additive transform of the `2`-adic circles, and
> **`Σ_{j=0}^{m−1}|η_j|^2 = Σ_{h ∈ H}Σ_{x ≠ 0}e(x(1 − h)/p) = (p − 1) − (2n − 1) = p − 2n`,  so the mean square is `(p − 2n)/m ≈ 2n = |H|`:**
the sum of `|H|` additive characters over a `2`-adic circle has the random-walk size `\sqrt{|H|} = \sqrt{2n}`, the normal size of Θ90, and `\sqrt p = \sqrt{2n}·\sqrt m` up to `O(1)`: the three square roots of Θ98.3 in one identity, `p − 2n = Σ_j|η_j|^2`. The prize count's sums `Σ_{x ∈ H^{n_1}}e(tΦ(x)/p)` are polynomial combinations of such periods.

**Θ100.3 The uncertainty** `[P]`/`[D]`. Multiplicatively, `H` is extremal for Donoho–Stark on `ℤ/(p − 1)`: `|H|·|\text{supp}\,\hat 1_H| = 2n·m = p − 1`, a subgroup is as localised as a function can be. Additively, on the prime-order group `𝔽_p` where Tao's principle `|\text{supp}f| + |\text{supp}\hat f| ≥ p + 1` holds in full, the indicator of `H` (support `2n`) has additive spectrum of size `≥ p + 1 − 2n`, essentially everything, with flat modulus `≈ \sqrt{2n}` by Θ100.2. So **the `2`-adic torsion is maximally certain in the angle and maximally uncertain in the value**, and a polynomial `Φ` in the `2`-adic angles has additively equidistributed values up to the Weil error: an accident, `Φ(ω^k) = 0`, is a coincidence of the two conjugate structures, with floor probability `1/p` (the additive uncertainty) and blur `\sqrt m = \sqrt{p/2n}` (the price of sampling only the `2`-adic axis, Θ99.2). At Koala Bear `\sqrt m ≈ 11`, the axis resolves the field nearly sharply; at Goldilocks `\sqrt m ≈ 2^{16}`, it does not. On the `2`-adic axis itself (the group `ℤ/2n`) the uncertainty principle fails because of subgroups (Θ92.2), which is why the characteristic-zero core is hard while the additive side at a prime `p` is rigid, which is why the prize count is a Weil problem. The two sides meet in the Gauss periods, whose exact Parseval is the trigonometric identity between `p`, `n` and `m`.

**Θ100.4 Reading** `[D]`. The triangle is `p − 1 = 2n·m`: a `2`-adic leg of length `\log 2n` (the horizon, the tree, the core), an odd leg `\log m` (the cofactor, the blur, `n/p = 1/2m`), and the field `\log p` as their sum; the Gauss sum `\sqrt p` is the hypotenuse of the squares, `p − 2n = Σ|η_j|^2`. The uncertainty says the core and the prize count are conjugate questions, angle versus value, and that the accident fraction `1/p` is the floor set by the value side while the characteristic-zero statement is the angle side, where no uncertainty principle helps and the finite list of face resonances is the whole content. **The prize is not proved.**

---

## Θ101. A proof plan in the smooth-domain line: the object at infinity, the angle side (no accidents in characteristic zero, reduced to symmetric faces), the value side (the prize-prime count by the finite-field Riemann hypothesis at Koala Bear), the exact ledger joining them, and the division of labour `[D]` (2026-10-06)

**Θ101.0 The shape.** The prize statement at the field `𝔽_q`, `q = 2^{31} − 2^{24} + 1`, decomposes into two conjugate questions (Θ100): the *angle side*, that the certificate has no accidents in characteristic zero on the `2`-adic torsion (Core₂), and the *value side*, that its reductions modulo `q` vanish on a bounded fraction of configurations. The plan proves the first on the smooth domain and bounds the second by equidistribution and the Weil–Deligne estimate, with the product formula as the ledger that makes the two sides one budget.

**Θ101.1 Step A, the object at infinity** `[P]` (done). One elementary function for all certificates: `H = 2^aΣ_jw_j[M_∞ − 2r_a(σ_j)W(−σ_j)]`, cocycle weights `w_j` summing to one, the moment polynomial `M_∞` at infinity, the subharmonic geometric series `r_a` (Θ95). Both infinities vanish (Θ96), so the certificate is the finite truncation: the tangent average in the level direction, the chiral layers `t ≥ 1` in the point direction. "Normal at infinity" is the Mahler measure and the Wilson–Parseval size; "mod `2` everywhere" is the chiral expansion `Φ = Σ_T2^{|T|}(\cdot)` and the rung pyramid.

**Θ101.2 Step B, the angle side** `[P]` in part, `[C]` in the rest. Proved on the smooth domain: no accident without a resonance (relation-free, Nyquist for the energy, Θ63/Θ91); none with a free coordinate or a loose pair (Θ75, by the antipodal merge and the witness principle); none with only uncharged resonances (Θ77, uniform rotation, pair correlation); none for five points (Θ49.4); beyond the horizon `2C(n_1)` every accident is a resonance of a face with a character-`±1` relation (Θ85, Laurent + boundary principle); the systematic extinctions are exactly the inadmissible loci (Θ92); the first charged case, linked pairs, is loose unless trivial-character and then reduces to `𝔉_∞` of the rest (Θ82), whose Pell factors never vanish at odd counts (Θ94.3). What remains, in order of attack:
> **(B1)** *The face list.* For each `n_1` the faces of `\text{Newt}(Φ_{n_1})` carrying a half-period symmetry of their coefficient function (Θ90.3, Θ92.1), with the compatibility condition on `k`; the faces reached by coordinate limits lie in the closed family `\{Φ, 𝔉_1, 𝔉_∞\}` (Θ79), so the list is finite and structured. *Computable by the lanes for `n_1 = 5, 7, 9` from the exact polytope of `Φ_7`.*
> **(B2)** *Nonvanishing on the symmetric faces.* For each listed face, its fold along an admissible `k` with the required character-`±1` relation is not balanced: a vanishing-sum-of-roots-of-unity statement for a bounded set of monomials (Θ76.5), decided by the Lucas digits of `k` (Θ83.4). The expected mechanism is the one of Θ77.4 and Θ94.3: the leading digit is a partial sum of distinct admissible roots of unity or a Pell coordinate at an odd count, which never vanishes; the cancellations met so far (Θ82.4, Θ96.1) are all of the form `i ≡ 1 \pmod π`, i.e. the chiral identity `z = iy − 2iσ^{−1}`, so the right organisation is by chiral layers: *the first chiral layer at which the face's data is nonzero at the diagonal is also the layer that decides at admissible points.* This is the chiral-layer induction; not done.
> **(B3)** *Uniformity in `n_1`,* or the finitely many `n_1` the prize needs; and the horizons below `\max(2C(n_1), 4M(n_1))`, finite per `n_1` (Θ87), census territory.

**Θ101.3 Step C, the value side** `[D]`, within reach at Koala Bear. The count `\#\{k : Φ(ω^k) = 0 \text{ in } 𝔽_q\}` equals the random main term `|H|^{n_1}/q` (admissible fraction) plus the exact contributions of structural cosets plus an error that is an exponential sum over the torsion subgroup (Θ97.4). Unfold through the `m = 127` odd-order characters: `m^{n_1}` mixed sums of Deligne size `C q^{n_1/2}` with saving `(\sqrt q/m)^{n_1} = 2^{8.5n_1}` (Θ99.2), below the main term for `n_1 ≥ 5`. Step B says there are no structural cosets through admissible points. So:
> **(C1)** *The Deligne constant.* Make `C` explicit for `Φ_{n_1}` (Adolphson–Sperber: nondegeneracy of `tΦ` with respect to its Newton polytope, and the polytope's volume); *computable by the lanes from the polytope.*
> **(C2)** *The count.* Conclude: the fraction of prize-prime accidents is `1/q(1 + o(1))` at Koala Bear for `n_1 ≥ 5`; the same at Baby Bear; Goldilocks needs the Bourgain–Konyagin regime and is not covered.

**Θ101.4 Step D, the ledger** `[P]`. The product formula and the exact Weyl sums (Θ89, Θ97): `\log|N(Φ(k))| = n\,m(Φ) + n\,Σ_{γ ∈ Λ_n(k) ∖ 0}(−1)^{γ·k/n}\widehat{\log|Φ|}(γ)`, and the total odd-prime accident mass at `k` is this minus the `2`-adic depth. It bounds the number of bad primes per configuration, ties the tree (`2`-adic) to the Mahler measure (archimedean), and is the "divisibility gives the exact number" of the thesis. It is a consistency check on Steps B and C, not a step of its own.

**Θ101.5 Division of labour** `[D]`. Lanes with computation: (i) the faces of `\text{Newt}(Φ_{n_1})` and their half-period symmetries for `n_1 = 5, 7, 9` (B1); (ii) the isolated torsion zeros `C(n_1)` of `Φ_5, Φ_7` to make Θ85's threshold explicit (B3); (iii) the Adolphson–Sperber data of `Φ_{n_1}` at Koala Bear (C1). This lane, symbolically: the chiral-layer induction (B2), the closure of the face family under non-sequential faces and the odd-order torsion points from unsaturated lattices (Θ79 (b), (c)), and the generalisation of the uncharged-type theorem to the deep face forms. **The prize is not proved.**

---

## Θ102. The chiral-layer induction: the `y`-only certificate is the Wronskian of the `\sqrt2`- and `\sqrt{−2}`-Pell–moment vectors of one real configuration, `G_0 = (−i)^{n_1}[𝒬_1^+𝒬_2^− − 𝒬_2^+𝒬_1^− − 2(n_1 − 1)𝒬_1^+𝒬_1^−]`, divisible by `4`; the first chiral layer is the shadow of Θ33 (`G'' ≡ −iΣ_jσ_j^{−1}∂_{z_j}G(y, iy) \pmod 2`); the second digit of `G''` is the second digit of the shadow plus the two-point layer plus the block Wronskian `Q_1^{(0)}Q_2^{(1)} − Q_2^{(0)}Q_1^{(1)} + \tfrac{n_1−1}2(Q_1^{(0)})^2`; the inductive claim and its tie obstruction `[P]`/`[D]`/`[C]` (2026-10-06; general, no cases)

**Θ102.1 The Pell–moment vectors at `\sqrt2` and `\sqrt{−2}`** `[P]`. For `ω` with `ω^2 = ±2` write `∏_j(y_j + ω) = b_ω + ω\,a_ω`, so `b_ω = Σ_j(ω^2)^je_{n_1−2j}`, `a_ω = Σ_j(ω^2)^je_{n_1−1−2j}` (the Pell blocks of Θ57, with `+2` or `−2`), and set `𝒬_1^ω := b_ω − e_1a_ω`, `𝒬_2^ω := e_2b_ω − e_3a_ω`. Then `Q_1(y) = −𝒬_1^{\sqrt2}`, `Q_2(y) = −𝒬_2^{\sqrt2}`, and at the chiral diagonal `z = iy` (where `L̃_±(iy) = (−i)^{n_1}∏(y_j ± \sqrt{−2})`): `Q̃_1(iy) = (−i)^{n_1}𝒬_1^{\sqrt{−2}}`, `Q̃_2(iy) = −(−i)^{n_1}𝒬_2^{\sqrt{−2}}`. Hence the `y`-only certificate (layer `0` of Θ96.2) is
> **`G_0(y) := G(y, iy) = (−i)^{n_1}\Big[𝒬_1^+𝒬_2^− − 𝒬_2^+𝒬_1^− − 2(n_1 − 1)\,𝒬_1^+𝒬_1^−\Big]`,  `± := \sqrt{±2}`:**
the `2 × 2` Wronskian of the `\sqrt2`- and `\sqrt{−2}`-Pell–moment vectors of the same real configuration, minus `2(n_1 − 1)` times the product of the two first coordinates. Since `b_− − b_+ = −2Σ_{j \text{ odd}}2^je_{n_1−2j} = −4e_{n_1−2} + O(16)` and likewise for `a`, `𝒬_i^− = 𝒬_i^+ − 4D_i + O(16)` with `D_1 = e_{n_1−2} − e_1e_{n_1−3}`, `D_2 = e_2e_{n_1−2} − e_3e_{n_1−3}`, and the Wronskian is `−4(𝒬_1^+D_2 − 𝒬_2^+D_1) + O(16)`. With `n_1 − 1` even,
> **`G_0 ≡ 0 \pmod 4`,  and  `\dfrac{G_0}4 ≡ −(−i)^{n_1}\Big[Q_1^{(0)}Q_2^{(1)} − Q_2^{(0)}Q_1^{(1)} + \dfrac{n_1 − 1}2\big(Q_1^{(0)}\big)^2\Big] \pmod 2`,**
where `Q_i^{(j)}` are the Pell blocks (`Q_1^{(0)} = e_1e_{n_1−1} − e_{n_1}`, `Q_1^{(1)} = e_1e_{n_1−3} − e_{n_1−2} = −D_1`, `Q_2^{(0)} = e_3e_{n_1−1} − e_2e_{n_1}`, `Q_2^{(1)} = −D_2`): the layer `0` vanishes to the order at which `\sqrt2` and `\sqrt{−2}` agree, and its first surviving digit is the Wronskian of consecutive Pell blocks plus a square.

**Θ102.2 The first chiral layer is the shadow** `[P]`. From Θ96.2, `Φ = G_0 + 2Σ_j(−iσ_j^{−1})∂_{z_j}G(y, iy) + 4(\cdots)`, so with `G_0 ≡ 0 \pmod 4`,
> **`G'' = Φ/2 ≡ L_1 := −i\,Σ_jσ_j^{−1}\,∂_{z_j}G(y, z)\big|_{z = iy} \pmod 2`,  `∂_{z_j}G = (Q_2 + 2(n_1 − 1)Q_1)\,∂_{z_j}Q̃_1 + Q_1\,∂_{z_j}Q̃_2`:**
the parity of the primitive certificate is a derivation `D̂ := Σ_jσ_j^{−1}∂_{z_j}` applied at the chiral diagonal to the `z`-side Pell–moment forms, weighted by the `y`-side forms. This identifies the shadow `T = D_σ(u·w)` of Θ33–54 (a derivation applied to a product) as the first chiral layer, with `D_σ = D̂` and the product structure `F_2·Q̃_1 + Q_1·Q̃_2`; Θ33.3's `v(G'') = 4n_1 + \operatorname{ord}T` in the relation-free case is the statement that layer `1` decides there.

**Θ102.3 The expansion and the inductive claim** `[P]`/`[C]`. Writing `G'' = Σ_{t ≥ 0}2^tℓ_t` with `ℓ_0 = L_1`, `ℓ_1 = L_2 + G_0/4`, `ℓ_t = L_{t+1}` for `t ≥ 2` (`L_t` the `t`-point chiral layers of Θ96.2, all in `ℤ[i][y]`, hence of valuation `≥ 0`), the `m`-th binary digit of `G''` is the sum over `t ≤ m` of the `(m − t)`-th digit of `ℓ_t`, a triangular structure, and
> **`v_π(G'') = \min_t\big(tn + v_π(ℓ_t)\big)` whenever the minimum is attained once.**
The inductive claim (B2 of Θ101): *for every admissible configuration there is a layer `t^*` and a digit such that `ℓ_{t^*}` is nonzero at that digit while every other `(t, \text{digit})` of the same total valuation is zero,* i.e. no tie. What is known: at `t = 0` the shadow is nonzero in the relation-free case with `\operatorname{ord}T ≥ 4d_{\min} + 2` (Θ54), balance of its fold needing short relations; the first two layers are explicit above; each `ℓ_t` is a universal polynomial in the `e_k(y)` with `ℤ[i]` coefficients, and at torsion points `y_j = π^2·(\text{odd integer} + O(π^n))·σ_j^{−1}` (Θ82.4), so every digit of every layer is a Lucas-type Boolean function of the `k_j`. The obstruction is the tie: unlike the Pascal expansion (Θ50.2), the chiral expansion can have two `(t, s)` with `tn + s` equal, and the no-tie theorem does not transfer directly; what transfers is that a tie between layers `t < t'` needs `v(ℓ_t) − v(ℓ_{t'}) = (t' − t)n`, i.e. a layer deeper than a full power of `2`, which by the mantissa law (Θ53) requires relations of depth comparable to `n`, the deep-pair regime of Θ52 where the valuation is known exactly. So the chiral induction closes if: (i) in the regime where no layer is deeper than `n`, the first nonzero digit of the first nonzero layer decides (no tie possible, since `tn + s` with `s < n` are distinct), which reduces (Core₂) there to "some layer has a nonzero digit below `n`", a finite Boolean statement per `n_1` in the Lucas digits; (ii) in the deep regime, Θ52's exact valuation applies. The gap is the intermediate regime, layers of depth between `n − 4n_1` and the deep-pair threshold, where ties can occur. `[C]`

**Θ102.4 Assessment** `[D]`. The induction now has an explicit base (layers `0` and `1` in closed form: a derivation of Pell–moment forms, and the Wronskian of Pell blocks), an explicit organisation (triangular digits, Lucas functions of `k`), a precise no-tie criterion (`s < n` within a layer), and a named gap (ties across layers in the intermediate depth regime). The uncharged-type theorem and the odd-count Pell nonvanishing are the two mechanisms that so far decide digits without case analysis; the next step is to prove that layer `0`'s first digit, the shadow's leading residue, is `1` for every configuration whose relations are all of character `±i`, extending Θ85.4's corollary below the Laurent threshold. **The prize is not proved.**

---

## Θ103. Conjecture for the intermediate regime in cover-all form: the valuation of the certificate is a tropical polynomial of the collision depths, each depth being the geometric series over the tree levels, `v_π(G''_{n_1}(k)) = \min_{ℛ}\big[c_ℛ + Σ_{a ≥ 2}2^{a−1}N_a^{ℛ}(k)\big]` over a universal finite set of resolutions, and ties are never exact because the ratio of two tying leading terms is a unit that is never `−1` (no exact opposition), being resolved at the first tree level where the two resolutions' collision patterns differ `[C]`/`[P]`/`[D]` (2026-10-06; general, no cases)

**Θ103.1 Depth is a geometric series over rungs** `[P]`. For a pair `(j, l)` with `k_j ≡ k_l \pmod{2^{b}}` exactly (`b = v_2(k_j − k_l)`), `d_{jl} = v_π(σ_j − σ_l) = v_π(σ_j + σ_l) = 2^{b} = 1 + Σ_{a=1}^{b}2^{a−1}`. With `N_a(k) := \#\{(j, l) : k_j ≡ k_l \bmod 2^a\}` the number of pairs still colliding at tree level `a` (`N_2 = \binom{n_1}2` for class `1`, `N_M = 0` by admissibility),
> **`Σ_{j<l}d_{jl} = \binom{n_1}2 + Σ_{a ≥ 1}2^{a−1}N_a(k)`:** the total depth is the geometric series over the rungs of the collision counts, truncated at the horizon.
The five-point theorem (Θ49.4) reads `v_π(G_5) = n + 20 + Σ_{j<l}d_{jl} = n + 60 + Σ_{a ≥ 3}2^{a−1}N_a(k)`: the user's thesis verbatim, exact.

**Θ103.2 The conjecture** `[C]`. For each `n_1` there is a universal finite set of *resolutions* `ℛ`, each a constant `c_ℛ ∈ ℤ` together with a rule selecting, at every tree level `a`, a subset of the collisions (pairs, and multi-term relations `γ·k ≡ 0 \bmod 2^a` of bounded support) with multiplicities, giving a count `N_a^{ℛ}(k)`, such that for every admissible `k` at every horizon
> **`v_π\big(G''_{n_1}(k)\big) = \min_{ℛ}\Big[c_ℛ + Σ_{a ≥ 2}2^{a−1}N_a^{ℛ}(k)\Big]`,**
a tropical polynomial (minimum of affine functions) in the collision counts, the `2`-adic valuation being the cheapest way to resolve the configuration level by level. Known pieces: `n_1 = 5` has one resolution, all pairs, `c = 60`; relation-free configurations with a unique shallowest pair have the shadow resolution `4n_1 + 4d_{\min} + 2 + ⋯` (Θ54.3), one pair counted four times; a pair deeper than the rest has the merge resolution `v(G''_{n_1−2}(R)) + 8` (Θ52), the pair counted not at all beyond a constant; the Weierstrass form (Θ51.3) gives, for one displaced pair, exactly a minimum of nine affine functions `v(a_r) + r\,d`, which is the conjecture restricted to that pair. The intermediate regime is the tropical hypersurface, where two resolutions tie.

**Θ103.3 The tie-breaking principle (no exact opposition)** `[C]`. At a tie between resolutions `ℛ, ℛ'` the two leading terms `T, T'` have equal valuation and `T + T' = T'(1 + U)` with `U = T/T'` a `2`-adic unit, so `v(T + T') = v(T') + v(U + 1)`, and an accident at the tie is `U = −1` exactly. Since the residue field is `𝔽_2`, every unit is `≡ 1 \pmod π` and `v(U + 1) ≥ 1` always: a tie always cancels at the first digit ("mod `2` everywhere"), and is resolved at the first digit where `U` and `−1 = 1 + π^n·(\ldots)`, i.e. where `U` and `1`, differ beyond the forced agreement. The conjecture is that
> **`U ≠ −1` at every admissible configuration, and `v(U + 1) = (\text{the first tree level at which the collision patterns of } ℛ \text{ and } ℛ' \text{ differ})·(\text{its weight})`,**
so that the tropical formula holds with the tie broken by the next collision digit, and `G'' ≠ 0` follows. `U = −1` is an exact multiplicative relation among chords and moments; by Θ85 and Θ92 such a relation at an admissible point must come from a sign-reversing symmetry of a face, so the principle is the extinction theory applied to ties: *the only exact oppositions are the systematic ones, and admissibility removes them.*

**Θ103.4 Cover-all forms of the ingredients** `[P]`. The constants `c_ℛ` and the leading units are built from the three universal factors already in closed form: the hole content `∏_j(σ_j^4 + 1)`, `v = 4n_1`, the chords to the diminished-seventh square; the Pell blocks `Q_i = Σ_j2^jQ_i^{(j)}` (Θ57), whose `2`-powers are the rungs; and the cocycle weights `w_j = ∏_{l≠j}(σ_j + σ_l)/(σ_j − σ_l)`, units summing to one (Θ95.2), in which each pair appears as the ratio of its antipodal and coincidence chords. In the universal form `H = 4Σ_jw_j[M_∞ − 2r_2(σ_j)W(−σ_j)]` (Θ95) the resolutions are the ways the `w`-weighted sum can be dominated: by the moment polynomial `M_∞`, by one point's tangent term, or by a subset of points, and `r_2(σ) = σ^4/(1 + σ^4) = Σ_t(−1)^{t−1}σ^{4t}` is the subharmonic geometric series whose truncation is the level. The chiral layers (Θ96, Θ102) are the same resolutions seen from the point at infinity: layer `t` is the resolution that spends `t` powers of `2` on `t` chirally defective points, and the inter-layer ties of Θ102.3 are the tropical hypersurface in that coordinate.

**Θ103.5 What would confirm or refute** `[D]`. The conjecture predicts, for `n_1 = 7`, that `v(G''_7(k))` across all admissible configurations at one horizon is the minimum of finitely many affine functions of the collision counts `N_a(k)` and of the depths of the few multi-term relations, with the tie-breaking rule deciding on the tropical hypersurface; the lanes' censuses can fit the resolutions and test whether any configuration lies on a tie with `v(U + 1)` larger than the next collision level (which would refute the tie-breaking rule) or shows an exact opposition (which would refute the core). The conjecture is cover-all in the sense asked: one formula for all configurations, a geometric series over rungs with exact collision counts, truncated at the horizon, minimised over resolutions, with ties broken by the next digit. It is not proved; the principle Θ103.3 is the whole content of the intermediate regime. **The prize is not proved.**

---

## Θ104. What linear algebra and the abelian structure give: the core is linear in `Φ_•` for fixed `k` (a fold is a linear map, per type a rank computation), the Sylvester–Smith form of `\mathrm{Res}(P_k, t^n + 1)` carries the valuation, the Graeffe step `P(t)P(−t) = E(t^2)^2 − t^2O(t^2)^2` is the Pell norm form with `2` replaced by `t^2` (the tower norm is iterated Pell, which is why `\sqrt2` sits at the base rung); the abelian Galois group gives the isotypic decomposition of the orbit (the multiplicative Fourier transform of the fold, diagonalised with the additive one by Gauss sums), sufficient trace criteria inside `K_0` (all traces of the `τ`-odd certificate to subfields of `K_0` vanish identically), Hilbert 90 and Grunwald–Wang for the square obstruction, Stickelberger and Laurent as the abelian inputs `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ104.1 Linear algebra** `[P]`. (i) For fixed `k` the evaluation `Φ_• ↦ Φ(ζ^k)` is the ring homomorphism `ℤ[x^{±1}] → ℤ[ζ]`, `x_j ↦ ζ^{k_j}`, linear in the coefficient vector; its kernel is the lattice ideal of the type (Θ83.1). So (Core₂) is: *a fixed integer vector `Φ_•` lies in none of the finitely many subspaces `\ker F_T`, `T` realisable*; each membership is a rank computation, exact and finite, and `Φ_• ∈ \ker F_T ⟺ Q(T) = 0`. Linear algebra decides every type; it does not supply the uniformity in `n_1`. (ii) `Φ(ζ^k) ≠ 0 ⟺ \mathrm{Res}_t(P_k(t), t^n + 1) ≠ 0`, `P_k(t) = Φ(t^k)`, the determinant of a Sylvester matrix over `ℤ`; `v_2` of that determinant is `v_π(Φ(k))` and its Smith normal form over `ℤ_2` lists the digits of Θ50/Θ69. (iii) **Graeffe is Pell** `[P]`: writing `P(t) = E(t^2) + tO(t^2)`, the Graeffe step is `P(t)P(−t) = E(x)^2 − x\,O(x)^2`, `x = t^2`, the norm form `N_{ℚ(\sqrt x)/ℚ}(E + \sqrt x\,O)`; the Pell norm `b^2 − 2a^2 = ∏c_j` of the certificate's own data is its specialisation `x = 2`. The tower norm `N_{K/ℚ(i)}(Φ(k)) = F^{(M−1)}(i)` (Θ58) is therefore the `(M − 1)`-fold iterated Pell norm along the Kummer tower, each step the norm of one quadratic (Kummer) extension, and `\sqrt2` is the Pell structure of the base rung, `t^2 = 2` being the last substitution before the hole ring `ℤ[ζ_8]`. The butterfly of Θ80 (`E` and `O` are the sum and difference branches) and the Pell pair are one operation.

**Θ104.2 The abelian structure** `[P]`/`[D]`. (i) *Isotypic decomposition.* `G = \mathrm{Gal}(K/ℚ) = (ℤ/2n)^×` is abelian; the orbit `m ↦ Φ(ζ^{mk})` decomposes into characters `χ` of `G`, `Σ_mχ(m)Φ(ζ^{mk}) = Σ_αΦ_αΣ_mχ(m)ζ^{mα·k}`, and `Σ_mχ(m)ζ^{ma} = \barχ(a)G(χ)` for `a` coprime to `2n`: the character-twisted orbit sums are Gauss sums times the **multiplicative Fourier transform of the fold**, `D_χ(k) := Σ_αΦ_α\barχ(α·k)`. The additive transform of the fold (the orbit, the certificate's values) and its multiplicative transform (the Dirichlet coefficients `D_χ`) are simultaneously diagonalised by the Gauss sums, and (Core₂) `⟺ D_χ(k) ≠ 0` for some `χ` (with the non-coprime positions handled by imprimitive characters). The quadratic characters of conductor `8` single out the hole structure (Θ98), and the Pell logarithms are the same construction applied to the configuration's moments instead of the certificate's fold. (ii) *Trace criteria.* `Tr_{K/K_j}Φ(k) ≠ 0` for an intermediate field is sufficient; but `Φ(k) ∈ ζ^2K_0` is `τ`-odd, so `Tr_{K/K_0}Φ(k) = 0` and every trace to a subfield of `K_0` vanishes identically (in coefficients: all fold positions are `≡ 2 \bmod 4`, so no monomial has `α·k ≡ 0 \bmod n/4`). The usable traces are those of `G''(k)/ζ^2 ∈ K_0` inside `K_0`: `Tr_{K_0/ℚ(ζ_8)}(G''/ζ^2) = \tfrac n8Σ_{α: α·k ≡ 2 (n/4)}\tfrac{Φ_α}2ζ_8^{(α·k−2)/(n/4)}`, the base-rung component of the primitive certificate, nonzero `⟹` (Core₂); it is a sum over the relations of the ancestor at horizon `n/8` with character `2`, thin, and silent when that ancestor has no such relation. (iii) *Class field theory.* The square obstruction (Θ84) is a class in `K_1^×/K_0^×K_1^{×2}`, Kummer theory of the abelian extension `K_1/K_0`, with Hilbert 90 turning norms into squares; by Grunwald–Wang, squares (unlike eighth powers in `2`-power cyclotomic fields, the Wang exception) are local-global, so "`−qN(ψ_0)` is not a square" needs only one prime, as Θ83.5 said, and that prime must be `2` (Θ84.3). (iv) *The abelian inputs already in use.* Laurent (Manin–Mumford for the torus, the abelian variety of the problem) in Θ85; Stickelberger and Gross–Koblitz for the `2`-power characters' Gauss sums in Θ98; the stone (character orthogonality of the cyclic orbit) everywhere.

**Θ104.3 Verdict** `[D]`. Linear algebra makes every type decidable and exposes the valuation as a Smith form; the abelian structure organises the orbit into characters and identifies the norm tower with iterated Pell. Neither supplies the missing uniformity: the subspaces `\ker F_T` are finitely many per `n_1` but their number grows with `n_1`, and the character sums `D_χ(k)` are the fold again. The one thing gained today is structural: Pell is the norm of a Kummer step, so the whole problem is the arithmetic of iterated Pell norms down a `2`-power tower, with `\sqrt2` at its base. **The prize is not proved.**

---

## Θ105. Testing the tropical conjecture against the record: consistent with the five-point law, the Weierstrass form (ties broken by the next binary digit of the displacement), deep-pair rigidity (the merge piece is the minimum for a deep pair, and with two deep pairs the shallower one wins), the relation-free bound and the two-point deep face; the pure level-`4` hole sum has `v_π(H_2) = 2n` exactly at every admissible odd configuration (one resolution, no accidents); falsifiable predictions for `n_1 = 7`; one refinement forced by universal cancellations `[P]`/`[C]`/`[D]` (2026-10-06; general, no cases)

**Θ105.1 Consistency with exact results** `[P]`. (a) *Five points* (Θ49.4): `v(G''_5) = 20 + Σ_{j<l}d_{jl}`, one resolution, every pair with weight one: the conjecture's base case. (b) *Weierstrass* (Θ51.3): for a displaced pair `η = ζ^{4o} − 1`, `v(H) = \min_{0≤r≤8}(v(a_r) + r\,d)`, nine affine pieces in the pair's depth, the pair counted with multiplicity `r`; at a slope two pieces tie and the unit `U = (a_r/a_{r'})η^{r−r'}π^{−(r−r')d}` decides. The unit part of `η` is `π^{−d}η = u_η ≡ 1 + π^{d'}·(\text{odd}) \pmod{π^{d'+1}}` where `d' = 2^{b'}` is the next set bit of `4o` after its lowest (Lucas: `\binom{4o}{d + j}` is odd first for `j = d'`), i.e. **the next binary digit of the pair's relative position**; so `v(U + 1) = \min\big(d'·[r − r' \text{ odd}],\, v(a_r/a_{r'} − 1)\big)` unless these cancel, which is the tie-breaking rule of Θ103.3 with "next collision level" made precise: the next digit of the displacement, or the next digit of the coefficient ratio of the rest. (c) *Deep-pair rigidity* (Θ52): for `D ≫ v(G''(R))` the valuation is the merge piece `v(G''_{n_1−2}(R)) + 8`; the shadow piece, which must contain the deep pair's depth with positive weight, exceeds it for large `D`, so the minimum is the merge piece: saturation is the tropical minimum. With two disjoint deep pairs of depths `D > D'`, Θ52 applied to the deeper one gives `v = 28 + D' + (\text{the nine other depths of } R)` (five-point law inside), the *smaller* of the two merge pieces: again the minimum. (d) *Relation-free bound* (Θ54.3): `v ≥ 4n_1 + 4d_{\min} + 2` is a lower envelope, with the shallowest pair weighted four times, consistent with a shadow piece of the form `4n_1 + 2 + 4d_{\min} + ⋯`. (e) *Two-point deep face* (Θ82.3): `v(𝔉_∞^{(2)}) = n + 4 + d_{12}`, one piece.

**Θ105.2 The pure level-`4` hole sum has no accidents** `[P]`. By Θ95.3, `H_2 = 4Σ_jw_j(−i\tan 2θ_j)`. At an admissible point each factor `(σ_j + σ_l)/(σ_j − σ_l) = 2/(1 − ζ^{k_l−k_j}) − 1 ≡ −1 \pmod{π^{n−d_{jl}}}`, so `w_j ≡ (−1)^{n_1−1} = 1 \pmod π`; and `\tan 2θ_j = −y_jz_j/c_j` with `y_j/π^2 ≡ 1`, `z_j/π^2 ≡ i ≡ 1`, `(σ_j^4 + 1)/π^4 ≡ \binom{4k_j − n}{4} ≡ 1 \pmod π`, so `\tan 2θ_j ≡ 1 \pmod π`. Hence `Σ_jw_j\tan 2θ_j ≡ n_1 ≡ 1 \pmod π` and
> **`v_π\big(H_2(k)\big) = 2n` exactly at every admissible configuration with `n_1` odd:** one resolution, constant `2n`, no pair weights, no intermediate regime. The pure family satisfies (Core_2) by the parity of the point count alone, the "collision count mod `2`" at its simplest; the prize prefactor `W(−σ_j)` is what moves the residue to `0 \pmod 2` and starts the digit hierarchy.

**Θ105.3 Falsifiable predictions for `n_1 = 7`** `[C]`. For every admissible `7`-configuration at a large horizon, with `R_{jl}` the five points other than `j, l`:
> **`4·7 + 4d_{\min} + 2 ≤ v_π(G''_7(k)) ≤ 28 + \min_{(j,l)}Σ_{\text{pairs of }R_{jl}}d_{ab}`,**
the right side attained exactly when some pair is deep relative to its rest (Θ52 gives it for `D > v(G''_5(R)) + C(7)`; the conjecture extends it down to the crossover with the shadow piece). At a tie of two merge pieces (two disjoint pairs of equal depth `D`, the intermediate regime proper), the prediction is `v = 28 + D + (\text{nine others}) + δ` with `δ` the weight of the first level at which the two pairs' positions differ, i.e. the next binary digit of their relative displacement (Θ105.1(b)); and never `v = ∞`. A census that finds `v(G''_7)` above every merge piece without a tie, or a tie resolved deeper than the next digit of the displacement, refutes the stated resolution set or the tie rule; an exact zero refutes the core.

**Θ105.4 A refinement the test forces** `[D]`. The naive two-term tie picture fails where the cancellation is universal rather than configurational: in Θ82.4 and Θ96.1 the leading residues cancel through `i ≡ 1 \pmod π` with `v(i − 1) = n/2`, a tie "resolved" at depth `n/2` by an identity independent of `k`, while the true valuation is decided by sub-leading terms at much smaller depth. So the resolutions of Θ103.2 must be defined after the universal congruences are factored out (equivalently, in the chiral coordinates of Θ96, where `i − 1` never appears because `z − iy = −2iσ^{−1}` is exact), and the tie-breaking principle applies to configurational units only. With that refinement every exact result on record is consistent with the conjecture, the pure family satisfies it trivially, and its content for the prize certificate is concentrated in the predictions of Θ105.3. **The prize is not proved.**

---

## Θ106. The spectral certificate: with `ω = h + h^{−1}`, `u = ω^2 = 4\cos^2φ` the level of the holes, the Pell–moment vector is `𝒬_y(ω) = \mathrm{Odd}_ω[A(ω)Π_y(ω)]/ω`, `Π_y(ω) = ∏_j(ω + y_j)`, `A(ω) = (ω − e_1,\ e_2ω − e_3)`, the certificate is the polynomial `𝒢_{n_1}(u) = 𝒬_2^y𝒬_1^z + 𝒬_2^z𝒬_1^y + 2(n_1 − 1)𝒬_1^y𝒬_1^z` of degree `n_1 − 2` evaluated at the prize level `u = 2`, its Taylor expansion at the axis level `u = 0` is the `2`-adic Pell-block expansion, `𝒢_3(u) = 2(2 − u)(e_3 − e_1e_2)^y(e_3 − e_1e_2)^z` explains `Φ_3 ≡ 0`, the tower's levels are the nested radicals `u_a = 2 + 2\cos(π/2^{a−1})`, and (Core₂) says the prize level is never a spectral root of an admissible configuration `[P]`/`[C]` (2026-10-06; general, no cases)

**Θ106.1 The `ω`-Pell–moment vector** `[P]`. For a real configuration `y` and a formal `ω`, let `Π_y(ω) := ∏_j(ω + y_j) = Σ_ke_kω^{n_1−k}` and write `Π_y(ω) = b(ω) + ω\,a(ω)` with `b` even and `a` even in `ω` (`b = Σ_j(ω^2)^je_{n_1−2j}`, `a = Σ_j(ω^2)^je_{n_1−1−2j}`, the Pell blocks with `2` replaced by `ω^2`). With `𝒬_1 := b − e_1a`, `𝒬_2 := e_2b − e_3a` and `A(ω) := (ω − e_1,\ e_2ω − e_3)`,
> **`𝒬_y(ω) = \dfrac{A(ω)Π_y(ω) − A(−ω)Π_y(−ω)}{2ω} = \dfrac{\mathrm{Odd}_ω[A(ω)Π_y(ω)]}{ω}`,**
an even function of `ω`, hence a polynomial in `u := ω^2`; `Q_1(y) = −𝒬_1^y(\sqrt2)`, `Q_2(y) = −𝒬_2^y(\sqrt2)` (Θ102.1). The top blocks: `𝒬_1` has degree `(n_1 − 3)/2` in `u` with leading coefficient `e_3 − e_1e_2` (its block `(n_1 − 1)/2` is `e_1 − e_1 = 0`), `𝒬_2` has degree `(n_1 − 1)/2` with leading coefficient `e_1e_2 − e_3`; the constant terms are the first Pell blocks `𝒬_1(0) = e_{n_1} − e_1e_{n_1−1}`, `𝒬_2(0) = e_2e_{n_1} − e_3e_{n_1−1}`. Geometrically `ω = −2\cos φ` makes `Π_y(ω) = ∏_j(2\cos θ_j − 2\cos φ)` the chord product to the pair `e^{±iφ}`, and `Π_y(−ω)` the chord product to `−e^{∓iφ}`: `𝒬_y` is the odd part of the moment-weighted chord data under `φ ↦ π − φ`, divided by `ω`.

**Θ106.2 The spectral certificate** `[P]`. Define
> **`𝒢_{n_1}(u) := 𝒬_2^y𝒬_1^z + 𝒬_2^z𝒬_1^y + 2(n_1 − 1)\,𝒬_1^y𝒬_1^z ∈ ℤ[y, z][u]`,  so that `G(y, z) = 𝒢_{n_1}(2)`:**
the prize certificate is the spectral certificate at the level `u = 2` of the eighth roots (`φ = π/4`). `𝒢_{n_1}` has degree `n_1 − 2` in `u` with leading coefficient `−2(e_3 − e_1e_2)^y(e_3 − e_1e_2)^z`, and its Taylor coefficients at `u = 0` are the block pairings `c_m = Σ_{j+l=m}(\cdots)`, so that `G = Σ_m2^mc_m` is the `2`-adic Pell-block expansion of Θ57: **the `2`-adic digits of the certificate are the Taylor coefficients of the spectral certificate at the axis level `u = 0`** (holes `±i`, `φ = π/2`), and the certificate at the prize level is their geometric series in `2`. For three points `𝒬_1 = e_3 − e_1e_2` is constant and `𝒬_2 = −u𝒬_1`, so
> **`𝒢_3(u) = 2(2 − u)\,(e_3 − e_1e_2)^y\,(e_3 − e_1e_2)^z`:** the prize level `u = 2` is a root, which is the structural reason for `Φ_3 ≡ 0`.
For five points, with `α_0 = e_5 − e_1e_4`, `α_1 = e_3 − e_1e_2`, `β_0 = e_2e_5 − e_3e_4`: `𝒬_1 = α_0 + α_1u`, `𝒬_2 = β_0 − α_1u^2` (the middle block of `𝒬_2` vanishes), and `𝒢_5` is the explicit cubic with `[u^3] = −2α_1^yα_1^z`, `[u^0] = β_0^yα_0^z + β_0^zα_0^y + 8α_0^yα_0^z`; the five-point law `v(G_5) = n + 20 + Σd_{jl}` is carried by `[u^1]𝒢_5 = β_0^yα_1^z + β_0^zα_1^y + 8(α_0^yα_1^z + α_1^yα_0^z)`, the first block pairing, the constant term being `≡ 0 \pmod 2` by the chiral identity.

**Θ106.3 The levels are nested radicals** `[P]`/`[D]`. The holes of level `2^a` have `φ = π/2^a` and `u_a = 4\cos^2(π/2^a) = 2 + 2\cos(π/2^{a−1})`: `u_1 = 0` (axis), `u_2 = 2` (prize), `u_3 = 2 + \sqrt2`, `u_4 = 2 + \sqrt{2 + \sqrt2}`, …, the nested radicals of the `2`-power tower, `u_a ∈ ℚ(ζ_{2^{a}})^+` of degree `2^{a−2}`, converging to `4` (the point `−1`, the grandparent hole) as `a → ∞`. The pure hole sum of level `a` groups the holes in quadruples `\{±h, ±h^{−1}\}` sharing one value of `u`, and `ρ(h) + ρ(−h) + ρ(h^{−1}) + ρ(−h^{−1})` is a rational function `𝓇(u)` of `u` and the `y_j` (it is symmetric under `σ ↦ σ^{−1}` and `h ↦ −h`), so `H_a = Tr_{ℚ(u_a)/ℚ}\,𝓇(u_a)`: one rational function of the spectral parameter, evaluated at the nested radical of the level and traced down to `ℚ`. The prize level `u = 2` is the only rational level beyond the axis, which is why the prize certificate needs no trace and why the `2`-adic place, `u − 0 = 2`, is its own distance from the axis.

**Θ106.4 The reformulation and a conjecture** `[C]`. (Core₂) reads: **the prize level `u = 2` is never a root of the spectral certificate `𝒢_{n_1}(u; σ)` at an admissible torsion configuration `σ`.** The roots `u_r(σ)`, `r = 1, …, n_1 − 2`, are the configuration's *spectrum*: algebraic functions of `σ` (for `n_1 = 3` the single root is `2` identically; for `n_1 = 5` the three roots of an explicit cubic). The conjecture in cover-all form: *the spectrum of an admissible configuration never contains a level of the tower,* `𝒢_{n_1}(u_a; σ) ≠ 0` for all `a ≥ 2` and all admissible `σ` with `n_1 ≥ 5`; `a = 2` is the core, `a ≥ 3` is (Core_a) for the prize prefactor transported to the other levels through the trace of Θ106.3. The axis level `a = 1` is excluded (`𝒢(0) = c_0 ≡ 0 \pmod 2`, and `Φ(±i, …) = 0`). What makes this more than a restatement: the spectrum is a finite set of algebraic numbers attached to the configuration, the levels are the explicit nested radicals, and "a torsion configuration's spectrum avoids the nested radicals" is a statement about an algebraic curve (the spectral curve `𝒢(u; σ) = 0` over the configuration torus) and the torsion-plus-radical points on it, which is the Manin–Mumford/boundary machinery of Θ76–85 applied to one polynomial in one extra variable rather than to a face list. The leading coefficient `−2(e_3 − e_1e_2)^y(e_3 − e_1e_2)^z` and the constant term being even are the first two facts about that curve. **The prize is not proved.**

---

## Θ107. The certificate factors over the spectrum: `G = −2(e_3 − e_1e_2)^y(e_3 − e_1e_2)^z∏_{r=1}^{n_1−2}(2 − u_r(σ))`, so `v_π(G) = n + v(α_1^y) + v(α_1^z) + Σ_rv_π(2 − u_r)`, the valuation is the total `2`-adic distance of the spectrum from the prize level, read off the Newton polygon of `𝒢(2 + t)` whose coefficients are the spectral derivatives at `u = 2`; the chiral map `y ↦ iy` is the reflection `u ↦ −u` of the spectral line, the `y`-only certificate is the odd pairing of `𝒬(u)` with `𝒬(−u)`, and the Lorentzian constant `2(n_1 − 1)` flips sign under it `[P]`/`[C]` (2026-10-06; general, no cases)

**Θ107.1 The product formula** `[P]`. `𝒢_{n_1}(u; σ) ∈ ℤ[y, z][u]` has degree `n_1 − 2` with leading coefficient `L := −2α_1^yα_1^z`, `α_1 = e_3 − e_1e_2 = (p_3 − p_1^3)/3` (Θ106.2). Where `L ≠ 0`, over the splitting field of `𝒢` in `u`,
> **`G(σ) = 𝒢_{n_1}(2; σ) = L\,∏_{r=1}^{n_1−2}\big(2 − u_r(σ)\big)`,  `v_π(G) = n + v_π(α_1^y) + v_π(α_1^z) + Σ_{r=1}^{n_1−2}v_π\big(2 − u_r(σ)\big)`,**
`v_π` extended to the splitting field. The `2`-adic valuation of the certificate is the sum over the configuration's spectrum of the `2`-adic distances of its roots from the prize level `u = 2`, plus the valuations of the two cubic defects `e_3 − e_1e_2` and the `n` of the factor `2`. (Core₂) at `σ` is: no spectral root equals `2`, i.e. every distance is finite. If `α_1 = 0` on one side the degree drops and the statement holds with the next leading coefficient.

**Θ107.2 The spectral Newton polygon at the prize level** `[P]`. Shifting to `t = u − 2`, `𝒢(2 + t) = Σ_{m=0}^{n_1−2}\dfrac{𝒢^{(m)}(2)}{m!}t^m` with constant term `G` and leading term `L t^{n_1−2}`; the valuations `v_π(2 − u_r)` are the negatives of the slopes of the Newton polygon of this polynomial, and `Σ_rv(2 − u_r) = v(G) − v(L)` is its total rise. The coefficients are the **spectral derivatives at the prize level**, `𝒢^{(m)}(2) = Σ_{j,l}\binom{j+l}{m}2^{j+l−m}(\text{block pairings})`, i.e. the Pell-block expansion re-centred from the axis `u = 0` to the prize `u = 2` by the binomial (Pascal) transform: the no-tie Pascal structure of Θ50.2 is the transfer of the Newton polygon from the axis to the prize level. The axis Newton polygon (Taylor at `u = 0`, coefficients `c_m` of valuation growing with the Pell blocks, `n − 4` per block) gives the `2`-adic sizes `v(u_r)` of the roots themselves; the prize polygon gives their distances from `2`; the two differ exactly by how the spectrum is distributed between the ball `|u|_2 < |2|_2` and its complement.

**Θ107.3 The chiral reflection of the spectral line** `[P]`. For the formal scaling `y ↦ iy`: `Π_{iy}(ω) = i^{n_1}Π_y(−iω)`, `A_{iy}(ω) = (iA_1^y(−iω), −iA_2^y(−iω))`, hence
> **`𝒬_{iy}(u) = i^{n_1}\big(𝒬_1^y(−u),\ −𝒬_2^y(−u)\big)`:** the chiral map is the reflection `u ↦ −u` of the spectral line, fixing the axis `u = 0` and exchanging the prize level `2` with its mirror `−2` (`\sqrt2 ↔ \sqrt{−2}`), with the two components of the Pell–moment vector picking up opposite signs.
Consequently the `y`-only certificate `G_0 = G(y, iy)` is `(−i)^{n_1}` times the pairing of `𝒬^y(u)` with `𝒬^y(−u)` at `u = 2` (Θ102.1), the Wronskian `𝒲(u) = 𝒬_1(u)𝒬_2(−u) − 𝒬_2(u)𝒬_1(−u)` being odd in `u` with `[u^1]𝒲 = 2[𝒬_1^{(1)}𝒬_2^{(0)} − 𝒬_2^{(1)}𝒬_1^{(0)}]` (even coefficient), which is the structural source of `G_0 ≡ 0 \pmod 4`. Under the same scaling the spectral certificate with structure constant `±2(n_1 − 1)` satisfies `𝒢^+(u; iy, iz) = −𝒢^−(−u; y, z)`: the reflection flips the sign of the Lorentzian constant, so the mirror level `−2` carries the "anti-Lorentzian" certificate. The quarter turn of the configuration, `σ ↦ iσ`, is instead `(y, z) ↦ (z, −y)` and gives `𝒢(u; z, −y) = −𝒢(u; y, z)` at every `u`: the spectral certificate is `τ`-odd at every level.

**Θ107.4 Five points and the shape of the conjecture** `[P]`/`[C]`. For `n_1 = 5` the spectrum has three roots and `v(G_5) = n + 20 + Σ_{j<l}d_{jl}` gives
> **`Σ_{r=1}^{3}v_π(2 − u_r) = 20 + Σ_{j<l}d_{jl} − v_π(α_1^y) − v_π(α_1^z)`:** the three spectral distances from the prize level sum to the total pair depth plus `20` minus the cubic-defect valuations (`≥ 6` each).
In this language the tropical conjecture of Θ103 says that each `v_π(2 − u_r(σ))` is a tropical function of the collision depths, i.e. the spectrum's position relative to the prize level is determined level by level by the tree, and the tie-breaking principle says the spectral roots never land exactly on `2`. The cover-all conjecture of Θ106.4, that the spectrum avoids every level `u_a` of the tower, now reads: the roots `u_r(σ)` of an admissible configuration are never nested radicals `2 + 2\cos(π/2^{a−1})`, `a ≥ 2`; the `2`-adic form of this is that the distances `v_π(u_a − u_r)` are all finite. The spectrum is the object to study: `n_1 − 2` algebraic functions of the configuration, moving on the spectral line as the configuration moves on its coset, and (Core₂) is the statement that the rational point `2` of that line is never hit at a torsion configuration. **The prize is not proved.**

---

## Θ108. Where the spectrum sits `2`-adically: every block pairing `c_m = [u^m]𝒢` is even (chiral congruence), the `2`-adic sizes `v(u_r)` of the spectral roots are the slopes of the axis Newton polygon of `(c_m/2)`, `v(G'') = 2v(α_1) + Σ_r\min(n, v(u_r))` when no root sits exactly at the scale `n` of the prize level, and the **spectral scale criterion**: `v(c_0) < nm + v(c_m)` for all `m ≥ 1` implies (Core₂); an accident needs the axis certificate `c_0 = e_{n_1}ẽ_{n_1}(ŵu' + ŵ'u + 2(n_1 − 1)uu')` to be a full power of `2` deeper than some pairing `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ108.1 The block pairings are even** `[P]`. With `𝒬_i(u) = Σ_ju^j𝒬_i^{(j)}` (blocks of Θ106.1), `c_m := [u^m]𝒢 = Σ_{j+l=m}\big(𝒬_2^{(j),y}𝒬_1^{(l),z} + 𝒬_2^{(j),z}𝒬_1^{(l),y} + 2(n_1 − 1)𝒬_1^{(j),y}𝒬_1^{(l),z}\big)`. By the chiral identity `z ≡ iy \pmod 2` and the reflection Θ107.3, `𝒬^{(l),z} ≡ i^{n_1}(−1)^l(𝒬_1^{(l),y}, −𝒬_2^{(l),y}) \pmod 2`, so modulo `2` the first two terms of `c_m` are `i^{n_1}𝒬_2^{(j),y}𝒬_1^{(l),y}[(−1)^l − (−1)^j]`, which vanishes modulo `2` for every parity of `j, l`, and the third is `≡ 0 \pmod 4`. Hence **`c_m ≡ 0 \pmod 2`, `v_π(c_m) ≥ n`, for every `m`**: the whole spectral certificate is even at admissible points, consistent with `G = 2G''`, and the primitive spectral certificate is `𝒢/2 = Σ_m(c_m/2)u^m` with `G'' = Σ_m2^m(c_m/2)`.

**Θ108.2 Root sizes from the axis polygon** `[P]`. The valuations `v_π(u_r)` of the spectral roots are minus the slopes of the Newton polygon of `Σ_m(c_m/2)u^m` (the leading coefficient `c_{n_1−2}/2 = −α_1^yα_1^z` has `v = 2v(α_1)`). Since `v(2) = n`, `v(2 − u_r) = \min(n, v(u_r))` unless `v(u_r) = n` exactly, so when no root has `v(u_r) = n`,
> **`v_π(G'') = 2v_π(α_1) + Σ_{r=1}^{n_1−2}\min\big(n, v_π(u_r)\big)`,**
and the number of roots at or beyond the scale of `2` (`v(u_r) ≥ n`) is the length of the initial segment of the polygon with slope `≤ −n`. The naive bound from the blocks alone, `v(c_m) ≥ 4n_1 + 4 − 4m`, would put every root at valuation about `4`, i.e. far from the prize level (`|u_r|_2 ≫ |2|_2`), giving `v(G'') ≈ 2v(α_1) + 4(n_1 − 2)`, the base of the relation-free regime; the collisions deepen the pairings and push the spectrum toward the axis `u = 0`, raising `v(u_r)`; the prize level is reached only when some `v(u_r)` climbs to `n`.

**Θ108.3 The spectral scale criterion** `[P]`. If `v_π(c_0) < nm + v_π(c_m)` for every `1 ≤ m ≤ n_1 − 2`, then every slope of the axis polygon exceeds `−n`, every root has `v(u_r) < n`, every distance `v(2 − u_r) = v(u_r)` is finite, and
> **`G(σ) = L∏_r(2 − u_r) ≠ 0`.**
Contrapositive: **an accident requires the axis certificate `c_0(σ) = 𝒢(0; σ)` to be at least `nm` deeper than the `m`-th block pairing for some `m ≥ 1`, a full power of `2` per unit of `m`.** With Θ57's variables (`u = e_1p − 1`, `ŵ = e_3p − e_2`, `p = Σ1/y_j`) the first blocks are `𝒬_1^{(0)} = −e_{n_1}u`, `𝒬_2^{(0)} = −e_{n_1}ŵ`, so
> **`c_0 = e_{n_1}(y)\,e_{n_1}(z)\,\big(ŵ^yu^z + ŵ^zu^y + 2(n_1 − 1)u^yu^z\big)`,**
Θ57's first branch: the axis certificate is the pairing of the two sides' first Pell blocks, and Θ57's "(Core₂) ⟺ `\mathrm{Tr}(ŵ/ũ) ≠ 0` to stated order" is the axis-level reading of the criterion. The `m = 1` instance, `v(c_0) < n + v(c_1)`, already excludes accidents whenever the axis certificate is less than one full power of `2` deeper than the first block pairing `c_1 = Σ_{j+l=1}(\cdots)`, both explicit universal polynomials.

**Θ108.4 Reading** `[D]`. The spectrum of a relation-free configuration sits at `2`-adic size about `π^4` per root, far from the prize level at size `2 = π^n`; collisions move it toward the axis, and an accident is a root that reaches the scale of `2` and then coincides with it, which needs the axis certificate to be deeper than the first pairings by whole powers of `2`. This is the intermediate regime of Θ102–103 in spectral form: a root at scale exactly `n` is the tie, and the tie-breaking principle is "the root is not exactly `2`", decided by the next digits of `u_r − 2`, i.e. by the Newton polygon of `𝒢(2 + t)` (Θ107.2). The criterion of Θ108.3 is checkable per configuration from two explicit polynomials and uniform in the horizon; whether it holds for every admissible configuration is the open core in yet another exact form. **The prize is not proved.**

---

## Θ109. Self-augmentation: `𝒬_1^y(u) = a_{R}(ω)` and `𝒬_2^y(u) = e_2(y)\,a_{R'}(ω)` are the Pell `a`-coordinates of the configuration augmented by one virtual point, `R = y ∪ \{−e_1(y)\}` (the negated centroid) and `R' = y ∪ \{−e_3/e_2\}`, so `Q_1 = −a_{y ∪ \{−e_1\}}(\sqrt2)`, `Q_2 = −e_2\,a_{y ∪ \{−e_3/e_2\}}(\sqrt2)` and the certificate is the Lorentzian pairing of the Pell coordinates of four self-augmented sets; `a_X(ω) = 0` iff the augmented holonomy `∏_{x ∈ X}(ω + x)/(ω − x)` is `1`; the quarter turn acts on the spectral line as `u ↦ 4 − u` (the `z`-side at level `u` sees the `σ`-chords at level `4 − u`), the prize level `2` being its unique fixed point, and with the chiral reflection `u ↦ −u` the spectral line carries an infinite dihedral action `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ109.1 The augmented sets** `[P]`. For any finite multiset `X` of numbers put `P_X(ω) := ∏_{x ∈ X}(ω + x) = b_X(ω) + ω\,a_X(ω)` with `b_X, a_X` even in `ω`, so `a_X(ω) = [P_X(ω) − P_X(−ω)]/(2ω)` is the Pell `a`-coordinate of `X` at the level `ω`. Since `A_1(ω)Π_y(ω) = (ω − e_1)∏_j(ω + y_j) = P_{R}(ω)` with `R := \{y_1, …, y_{n_1}, −e_1(y)\}`, and `A_2(ω)Π_y(ω) = (e_2ω − e_3)Π_y(ω) = e_2P_{R'}(ω)` with `R' := \{y_1, …, y_{n_1}, −e_3(y)/e_2(y)\}`, Θ106.1 gives
> **`𝒬_1^y(u) = a_{R}(ω)`,  `𝒬_2^y(u) = e_2(y)\,a_{R'}(ω)`,  hence `Q_1(y) = −a_{y ∪ \{−e_1\}}(\sqrt2)`,  `Q_2(y) = −e_2(y)\,a_{y ∪ \{−e_3/e_2\}}(\sqrt2)`.**
In elementary symmetric functions: `𝒬_1(u) = Σ_{j ≥ 0}u^je_{n_1−2j}(R)`, the odd-index elementary symmetric functions of the `(n_1 + 1)`-set `R` (its top one `e_1(R) = e_1(y) − e_1(y) = 0`, which is the vanishing of the top block). The virtual point `−e_1(y) = −(P_1 + P_{−1})` is the negated centroid of the configuration (`n_1` times the mean of the `y_j`), generally off the circle; `−e_3/e_2` is a higher centroid. The first Pell–moment coordinate of the certificate is therefore the Pell coordinate of the configuration *together with its own negated centroid*: the certificate is self-referential, the configuration measured against its centre of mass, which is the coordinate-free reason the pair correlation `|P_1|^2 − 1` and the centroid appear everywhere (Θ77, Θ71).

**Θ109.2 The augmented holonomy** `[P]`. `a_X(ω) = 0 ⟺ P_X(ω) = P_X(−ω) ⟺ ∏_{x ∈ X}\dfrac{ω + x}{ω − x} = (−1)^{|X|}`; for `|X| = n_1 + 1` even, `⟺ ∏_{x ∈ X}(ω + x)/(ω − x) = 1`. For a circle point `x = σ + σ^{−1}` and `ω = h + h^{−1}`, `(ω + x)/(ω − x) = \big[ρ_σ(h)ρ_{σ^{−1}}(h)\big]^{−1}·(\text{sign})`, so the condition is that the holonomy of the configuration and of its conjugate at the hole `h`, times the virtual point's factor `(ω − e_1)/(ω + e_1)`, is `1`. At the prize level this gives: `Q_1(y) = 0 ⟺ ρ(ζ_8)ρ(ζ_8^{−1})\,\dfrac{\sqrt2 + e_1}{\sqrt2 − e_1} = ±1`, and `v(Q_1) = 2n_1 + \operatorname{ord}u` (Θ57) is the `2`-adic depth of that augmented holonomy's distance from `1`.

**Θ109.3 The quarter turn on the spectral line** `[P]`. `z_j = y(iσ_j)`, so `∏_j(ω' − z_j) = ∏_j(ω' − y(iσ_j)) = −(iσ)^{−1}D_{iσ}(h')D_{iσ}(h'^{−1})`, and `D_{iσ}(h') = ∏_j(h' − iσ_j) = i^{n_1}D_σ(−ih')`: the `z`-side at the level `ω' = h' + h'^{−1}` sees the `σ`-chords to the quarter-rotated pair `(−ih', −ih'^{−1})`, whose own level is `(−ih' + ih'^{−1})^2 = 4 − ω'^2`. Hence
> **the quarter turn acts on the spectral line by `u ↦ 4 − u`,** exchanging the axis level `0` (holes `±i`) with the base level `4` (holes `±1`), and **fixing exactly the prize level `u = 2`.**
Together with the chiral reflection `u ↦ −u` (Θ107.3) the spectral line carries the infinite dihedral group generated by two reflections with centres `2` and `0`, translation by `4`; the prize level is the centre that the quarter turn fixes, which is why the prize certificate `𝒢(2)` is the one value where both sides see the same four holes and no trace is needed, and why the Pell norms of the two sides are negatives there (`z^2 − (4 − u) = −(y^2 − u)` at `u = 2`, Θ88.3). At every level the certificate is the Lorentzian pairing `𝒢(u) = 𝒬^y(u)^{\mathsf T}S\,𝒬^z(u)` (Θ76.3), and the `z`-moments in `A^z` are the only data not expressible as `y`-data at the dual level.

**Θ109.4 Reading** `[D]`. The certificate is built from four self-augmented Pell coordinates: each side of the configuration, augmented by its own centroid or higher centroid, at the prize level, paired by the Lorentzian form across the quarter turn. The core asks whether this self-referential pairing can vanish at admissible torsion configurations; the two involutions of the spectral line, chiral and quarter-turn, meet at the prize level, and the spectrum of Θ106–108 is the set of levels at which the pairing vanishes. A proof along this line would show that the augmented holonomies of Θ109.2 at the prize level never satisfy the Lorentzian reversal `ψ_0(y) + ψ_0(z) = 0`, i.e. that the self-augmented Pell data of the two sides are never `S`-orthogonal; the valuation bookkeeping of Θ57 (`v(Q_1) = 2n_1 + \operatorname{ord}u`) is the first digit of that statement. **The prize is not proved.**

---

## Θ110. Formulary on the spectral line: the configuration's points sit at `u = y_j^2, z_j^2`, symmetric about the prize level, and the full quarter-orbit has chord polynomial `∏_j(t^2 − c_j^2)` in the prize-centred coordinate `t = u − 2`; the augmented Pell line `v ↦ a_{y ∪ \{v\}} = b + v\,a` is affine in the virtual point with zero at the **Pell pole** `v_0 = −b/a = −ω\coth(ℓ/2) = −ω\frac{𝔲 + 1}{𝔲 − 1}`, `ℓ = 2Σ_{m \text{ odd}}p_m(y)/(mω^m)`; the rapidity is `ψ_0 = β\,\dfrac{v_F − v_0}{v_R − v_0}` with `v_R = −e_1`, `v_F = −α/β`; `G = Q_1F̃ + Q̃_1F = β̃\,a_{R^y}a_{F^z} + β\,a_{R^z}a_{F^y}`, an accident is hyperbolic orthogonality of the two sides' `(Q_1, F)` vectors, and the pair-correlation theorem is the slice where both Pell poles are at infinity `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ110.1 The configuration on the spectral line** `[P]`. In `u = ω^2 = 4\cos^2φ`, `Π_y(ω)Π_y(−ω) = ∏_j(u − y_j^2)` and `Π_z(ω)Π_z(−ω) = ∏_j(u − z_j^2)`: the `y`-side's points sit at `u = y_j^2 = 4\cos^2θ_j`, the `z`-side's at `u = z_j^2 = 4\sin^2θ_j`, mirror images about the prize level since `y_j^2 + z_j^2 = 4`. With `t := u − 2` and `c_j = y_j^2 − 2 = 2\cos 2θ_j` the Pell norm,
> **`∏_j(t − c_j)\;∏_j(t + c_j) = ∏_j(t^2 − c_j^2)` is the chord polynomial of the full quarter-orbit `σ ∪ iσ ∪ −σ ∪ −iσ`,** invariant under `t ↦ −t` (the quarter turn, Θ109.3), with value `−∏c_j^2` at the prize level `t = 0` (Θ88.3). The Pell norm of each side at level `ω` is the norm form `b^2 − ua^2 = ∏_j(t ∓ c_j)` (Graeffe–Pell, Θ104.1).

**Θ110.2 The augmented Pell line and the Pell pole** `[P]`. For a virtual point `v`, `P_{y ∪ \{v\}}(ω) = (ω + v)(b + ωa)` gives `a_{y ∪ \{v\}} = b + v\,a`, `b_{y ∪ \{v\}} = vb + ua`: the augmented Pell `a`-coordinate is affine in `v`, vanishing at the **Pell pole**
> **`v_0(ω) := −b/a = −ω\coth(ℓ/2) = −ω\,\dfrac{𝔲 + 1}{𝔲 − 1}`,  `𝔲 := \dfrac{P_y(ω)}{P_y(−ω)} = e^{ℓ}`,  `ℓ(ω) = Σ_j\log\dfrac{ω + y_j}{ω − y_j} = 2Σ_{m \text{ odd}}\dfrac{p_m(y)}{m\,ω^m}`.**
At the prize level `𝔲 = L_+/L_− = ρ_3ρ_5` is the holonomy product (Θ49) and `ℓ = G(χ_8)L(P, χ_8)` (Θ98); the Pell pole carries all the odd power sums of the side through one hyperbolic cotangent, the virtual points carry its first three moments: `v_R := −e_1`, `v_F := −α/β = −(e_3 + (n_1 − 1)e_1)/(e_2 + n_1 − 1)`. Then `Q_1 = −a_{y ∪ \{v_R\}} = −a(v_R − v_0)`, `F = −β\,a_{y ∪ \{v_F\}} = −β\,a(v_F − v_0)` (`F = αa + βb`), so
> **`ψ_0 = \dfrac{F}{Q_1} = β\,\dfrac{v_F − v_0}{v_R − v_0}`:** the rapidity is `β` times the ratio of the distances from the Pell pole to the two virtual points. The Möbius form of Θ64 is this ratio with `v_0` eliminated through `𝔲`.

**Θ110.3 The certificate as a hyperbolic pairing** `[P]`. `G = Q_2Q̃_1 + Q̃_2Q_1 + 2(n_1 − 1)Q_1Q̃_1 = Q_1F̃ + Q̃_1F`, i.e.
> **`G = β̃\,a_{R^y}a_{F^z} + β\,a_{R^z}a_{F^y} = a^ya^z\big[β̃(v_R^y − v_0^y)(v_F^z − v_0^z) + β(v_R^z − v_0^z)(v_F^y − v_0^y)\big]`,**
`R^y = y ∪ \{v_R^y\}`, `F^y = y ∪ \{v_F^y\}`, and the `z`-side likewise. An accident is the vanishing of the hyperbolic form `xỹ + x̃y` on the vectors `(Q_1, F)^y` and `(Q_1, F)^z`, i.e. `ψ_0^y = −ψ_0^z`, i.e.
> **`β^y\dfrac{v_F^y − v_0^y}{v_R^y − v_0^y} = −β^z\dfrac{v_F^z − v_0^z}{v_R^z − v_0^z}`:** a coincidence between the two sides' configurations of four real points on the spectral line, the Pell pole and the two virtual points of each side, with `β` as weights.

**Θ110.4 The pole-at-infinity slice is the pair-correlation theorem** `[P]`. As `v_0 → ∞` (i.e. `𝔲 → 1`, `ℓ → 0`, the side's `L`-value vanishing, `|L_+| = |L_−|`, "on the line" in the sense of Θ98.1), `ψ_0 → β = e_2 + n_1 − 1`. If both sides have their Pell poles at infinity the accident condition becomes `β^y + β^z = 0`, i.e. `e_2(y) + e_2(z) = −2(n_1 − 1)`, i.e. by Θ77.2 `2|P_1|^2 − 2n_1 = −2(n_1 − 1)`, i.e. `|P_1|^2 = 1`, which never holds at admissible points (Θ77.4). So the pair-correlation theorem is the restriction of the accident condition to the slice where the holonomies are trivial, and the general condition deforms it by the Möbius action of the two Pell poles: `ψ_0 = β·(v_F − v_0)/(v_R − v_0)` is a Möbius function of `v_0` taking the value `β` at `∞`, `β v_F/v_R` at `0`, and with pole at `v_0 = v_R` (`Q_1 = 0`, impossible at admissible points by Θ57) and zero at `v_0 = v_F` (`F = 0`).

**Θ110.5 Reading** `[D]`. Everything on one real line: the points of the configuration at `y_j^2`, the prize level at their centre of symmetry `2`, the Pell pole `v_0 = −ω\coth(ℓ/2)` carrying the odd spectrum, the two virtual points carrying the low moments, the quarter turn as `t ↦ −t`. The core is that the two sides' pictures never satisfy the hyperbolic-orthogonality relation of Θ110.3 at admissible torsion configurations; its proved slice is `v_0 = ∞` on both sides, and its general form is a Möbius deformation of that slice by two `L`-values. A general proof would control the position of the Pell pole relative to the virtual points, `v_0 − v_R` and `v_0 − v_F`, which by Θ57 and Θ109.2 are the augmented holonomies' distances from `1`, for both sides at once. **The prize is not proved.**

---

## Θ111. The antisymmetric companion and the Lagrange identity: `𝒲 := Q_1Q̃_2 − Q_2Q̃_1` (the Wronskian of the two sides' Pell–moment vectors, `τ`-invariant, in `K_0`) satisfies `G^2 − 𝒲^2 = 4\,Q_1Q̃_1FF̃ = H(v, v)H(w, w)`; an accident is `𝒲^2 = −4Q_1Q̃_1FF̃` exactly, which fails whenever `2v_π(𝒲) ≠ 2n + v_π(Q_1Q̃_1FF̃)` or whenever `|𝒲| ≠ 2\sqrt{|Q_1F·Q̃_1F̃|}` at one real embedding; the rapidity satisfies `X^2 − sX + g = 0` over `K_0` with `s = G/(Q_1Q̃_1)`, `g = N(ψ_0)`, discriminant `𝒲^2/(Q_1Q̃_1)^2`, so an accident is "the minimal polynomial of `ψ_0` is even", i.e. all odd power traces `Tr(ψ_0^{2j+1})` vanish; and the holonomy form `𝔲̃ = M(𝔲)` `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ111.1 Two certificates** `[P]`. With `v = (Q_1, F)` on the `y`-side, `w = (Q̃_1, F̃)` on the `z`-side (`F = Q_2 + (n_1 − 1)Q_1`), and the hyperbolic form `H(v, w) = Q_1F̃ + Q̃_1F`: `G = H(v, w)` (Θ110.3), and the determinant
> **`𝒲 := \det(v, w) = Q_1F̃ − Q̃_1F = Q_1Q̃_2 − Q_2Q̃_1`** (the `2(n_1 − 1)` term cancels)
is the Wronskian of the two sides' Pell–moment vectors `(Q_1, Q_2)`, `(Q̃_1, Q̃_2)`. Under the quarter turn `(Q, Q̃) ↦ (Q̃, −Q)`, `G ↦ −G` and `𝒲 ↦ 𝒲`: **`G ∈ ζ^2K_0` is `τ`-odd, `𝒲 ∈ K_0` is `τ`-even.** At the point at infinity `z = iy` the certificate degenerates to the Wronskian structure (Θ102.1, `G_0 = (−i)^{n_1}[\text{Wronskian of } 𝒬^{\sqrt2}, 𝒬^{\sqrt{−2}}] − ⋯`).

**Θ111.2 Lagrange's identity** `[P]`. For any two vectors in the hyperbolic plane `H(v, w)^2 − \det(v, w)^2 = H(v, v)H(w, w)`, hence
> **`G^2 − 𝒲^2 = 4\,Q_1Q̃_1\,FF̃ = (2Q_1F)(2Q̃_1F̃) = 4Q_1^2Q̃_1^2\,ψ_0\,τψ_0`,**
all three terms in `K_0`. Consequences. (i) *The accident as an exact square:* `G = 0 ⟺ 𝒲^2 = −4Q_1Q̃_1FF̃ ⟺ −4Q_1Q̃_1FF̃ ∈ (K_0^×)^2` with square root `𝒲`; this is Θ84's square obstruction in closed form, the square root being the Wronskian. (ii) *`2`-adic criterion:* **if `2v_π(𝒲) ≠ 2n + v_π(Q_1) + v_π(Q̃_1) + v_π(F) + v_π(F̃)` then `G ≠ 0`**; with Θ57's `v(Q_1) = 2n_1 + \operatorname{ord}u` and its `z`-analogue, an accident needs `v(𝒲) = n + \tfrac12[v(Q_1Q̃_1) + v(FF̃)]` exactly. (iii) *Archimedean criterion:* all quantities are real at every embedding (Θ88.1), so **if `|𝒲| ≠ 2\sqrt{|Q_1F|\,|Q̃_1F̃|}` at one Galois conjugate, or if `Q_1Q̃_1FF̃ > 0` there (same causal type, Θ88.2), then `G ≠ 0`**; the only dangerous case is opposite causal types with `|𝒲|` exactly twice the geometric mean of the two self-pairings `|2Q_1F|`, `|2Q̃_1F̃|`, at every conjugate at once.

**Θ111.3 The rapidity's quadratic equation** `[P]`. `ψ_0 = F/Q_1 ∈ K_1` and `τψ_0 = F̃/Q̃_1` are the roots of `X^2 − sX + g = 0` over `K_0` with
> `s = Tr_{K_1/K_0}ψ_0 = \dfrac{G}{Q_1Q̃_1}`,  `g = N_{K_1/K_0}ψ_0 = \dfrac{FF̃}{Q_1Q̃_1}`,  discriminant `s^2 − 4g = \dfrac{𝒲^2}{(Q_1Q̃_1)^2}`, `ψ_0 = \dfrac{G ± 𝒲}{2Q_1Q̃_1}`.
An accident is `s = 0`, i.e. `ψ_0 = ±𝒲/(2Q_1Q̃_1)`, i.e. `ψ_0^2 = −g ∈ K_0` with `ψ_0 ∉ K_0`: the rapidity is a pure square root of an element of the quarter-folded field. Over `ℚ`: the conjugates `ψ_0^{(m)}` then come in opposite pairs, so `Tr_{K_1^+/ℚ}(ψ_0^{2j+1}) = 0` for every `j ≥ 0` and **the minimal polynomial of `ψ_0` over `ℚ` is even**. Hence (Core₂) holds at `k` as soon as one odd power trace `Tr_{K_1^+/ℚ}\big(ψ_0(k)^{2j+1}\big)` is nonzero (`j = 0` is Θ93.3), a family of cover-all criteria indexed by `j`, each an orbit sum of a rational function of the configuration.

**Θ111.4 The holonomy form** `[P]`. With `𝔲 = L_+/L_−` and `𝔲̃` the two holonomy products (Θ49, Θ110.2), `ψ_0 = \dfrac{(\sqrt2β − α)𝔲 + (\sqrt2β + α)}{(\sqrt2 − e_1)𝔲 + (\sqrt2 + e_1)}` and likewise for the `z`-side, so `G = 0` is the bilinear relation `A𝔲𝔲̃ + B𝔲 + C𝔲̃ + D = 0` with the four corner weights of Θ17.2 as coefficients, i.e. **`𝔲̃ = M(𝔲)` for the Möbius map `M = \begin{pmatrix}−B & −D\\ A & C\end{pmatrix}` built from the moments of both sides**; in Cayley coordinates (Θ77.1) `𝔲 = −T_0T_+/T_−`, `𝔲̃ = −T_+/(T_0T_−)` with `T_0 = ∏t_j`, `T_± = ∏(1 ± t_j)`, and the relation is the four-corner law `W_0T_0^2T_+T_− + W_−T_−^2T_0 + W_∞T_+T_− + W_+T_+^2T_0 = 0`.

**Θ111.5 Reading** `[D]`. The certificate now comes with its companion: `G` symmetric and `τ`-odd, `𝒲` antisymmetric and `τ`-even, joined by `G^2 − 𝒲^2 = 4Q_1Q̃_1FF̃`. An accident is an exact equality of sizes between the Wronskian and the geometric mean of the two sides' self-pairings, at every conjugate, in every completion; a proof needs one place where the equality fails for every admissible configuration. The `2`-adic version compares `v(𝒲)` with `n + \tfrac12 v(Q_1Q̃_1FF̃)`, two quantities each built from the Pell–moment forms whose valuations Θ57 reads off the chords; the archimedean version is the sign and size of the Wronskian against the self-pairings. Both are general formulas, no families. **The prize is not proved.**

---

## Θ112. The Lagrange identity along the spectral line, `𝒢(u)^2 − 𝒲(u)^2 = 4Q_1^y(u)Q_1^z(u)F^y(u)F^z(u)`; the Wronskian drops a degree because the two Pell–moment vectors are parallel at infinity; the axis rapidity `ψ_{ax} = ŵ/u + (n_1 − 1)` satisfies the reversal `ψ_{ax}^z ≡ −ψ_{ax}^y \pmod 2` for every configuration (the universal first digit of "mod `2` everywhere"), so at the axis `𝒲^2 ≡ −4Q_1Q̃_1FF̃` and the two sides of the Lagrange identity tie at leading order for all configurations; the rapidity as a rational function of the level, `s(u) = ψ_0^y(u) + ψ_0^z(u) = 𝒢(u)/(Q_1^yQ_1^z)(u)`, and the core as `s(2) ≠ 0` `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ112.1 The identity at every level** `[P]`. With the level-`u` vectors `v(u) = (Q_1^y(u), F^y(u))`, `w(u) = (Q_1^z(u), F^z(u))` (all four polynomials in `u` through the blocks of Θ106), Lagrange's identity of the hyperbolic plane gives, as polynomials in `u`,
> **`𝒢(u)^2 − 𝒲(u)^2 = 4\,Q_1^y(u)Q_1^z(u)F^y(u)F^z(u)`,  `𝒲(u) = Q_1^y(u)Q_2^z(u) − Q_2^y(u)Q_1^z(u)`.**
Degrees: `𝒢` has degree `n_1 − 2` with leading coefficient `−2α_1^yα_1^z`; `Q_1` has degree `(n_1 − 3)/2` with leading coefficient `α_1`, `Q_2` and `F` degree `(n_1 − 1)/2` with leading coefficient `−α_1`, so at infinity `(Q_1, Q_2) ∼ α_1u^{(n_1−3)/2}(1, −u)` on both sides: **the two Pell–moment vectors are parallel at infinity, the Wronskian's top coefficient cancels, `\deg𝒲 ≤ n_1 − 3`,** and the top coefficient of the identity is `4(α_1^yα_1^z)^2 = (−2α_1^yα_1^z)^2`, consistent. At infinity the symmetric pairing dominates the Wronskian (the free theory of the top face, Θ77); at the axis they tie (next item); the prize level is in between.

**Θ112.2 The universal reversal modulo `2`** `[P]`. The first Pell blocks give (Θ57, Θ108.3) `Q_1 ≈ e_{n_1}u`, `Q_2 ≈ e_{n_1}ŵ` with `u = e_1p − 1`, `ŵ = e_3p − e_2`, `p = Σ_j1/y_j`, so the **axis rapidity** is `ψ_{ax} := Q_2^{(0)}/Q_1^{(0)} + (n_1 − 1) = ŵ/u + (n_1 − 1)`. By the chiral identity `z ≡ iy \pmod 2`: `e_k(z) ≡ i^ke_k(y)`, `p̃ = Σ1/z_j ≡ −ip`, hence `ũ ≡ u` and `ŵ̃ ≡ −ŵ \pmod 2`, and
> **`ψ_{ax}^z ≡ −ψ_{ax}^y \pmod 2` for every configuration:** the rapidity reversal, which is the accident condition at the prize level, holds identically at the axis level modulo `2`. Equivalently `𝒲(0)^2 ≡ −4Q_1Q̃_1FF̃(0)` and the two terms of the Lagrange identity tie at their leading valuation for all configurations (`R^2 := (ŵ̃/ũ)/(ŵ/u) ≡ −1`, `(R − R^{−1})^2/4 ≡ −1`), which is why `c_0 = 𝒢(0) ≡ 0 \pmod 2` (Θ108.1) and `G ≡ 0 \pmod 2`. This is the exact content of "mod `2` everywhere": **every admissible configuration is an accident to first order; the core is that the reversal, universal modulo `2`, is never exact at the prize level.** In Θ57's generic regime (unique shallowest pair, `n_1 ≡ 1 \bmod 4`) the valuations are `v(Q_1) = 2n_1 + 2d_{\min}`, `v(F) = 2n_1 + 2d_{\min} + 4`, `v(𝒲) = n + 4n_1 + 4d_{\min} + 4`, both sides of the identity at valuation `2n + 8n_1 + 8d_{\min} + 8`, and the certificate's valuation is decided by the digit at which the universal reversal fails, `v(G'') = 4n_1 + \operatorname{ord}T` (Θ33).

**Θ112.3 The rapidity as a function of the level** `[P]`. `ψ_0^y(u) := F^y(u)/Q_1^y(u)` is a rational function of the spectral parameter with `ψ_0^y(0) = ψ_{ax}^y` and `ψ_0^y(2) = ψ_0^y`, the prize rapidity; the `2`-adic Pell-block expansion is its Taylor expansion at the axis evaluated at `u = 2`. The sum
> **`s(u) := ψ_0^y(u) + ψ_0^z(u) = \dfrac{𝒢(u)}{Q_1^y(u)\,Q_1^z(u)}`**
is the spectral certificate normalised by the two first coordinates, with `s(0) ≡ 0 \pmod 2` (universal reversal) and `s(2) = G/(Q_1Q̃_1) = Tr_{K_1/K_0}ψ_0` (Θ111.3). (Core₂) is `s(2) ≠ 0`. Along the level, `s(u)^2 − d(u)^2 = 4g(u)` with `d = 𝒲/(Q_1^yQ_1^z)` the normalised Wronskian and `g = ψ_0^yψ_0^z` the normalised norm: the discriminant form of Θ111.3 at every level. The quarter turn `u ↦ 4 − u` (Θ109.3) exchanges the roles of the two sides' chord data and fixes `u = 2`, the chiral reflection `u ↦ −u` sends the prize level to its mirror where the Lorentzian constant flips (Θ107.3).

**Θ112.4 Reading** `[D]`. The spectral line now carries the whole structure as general formulas: a quadratic relation between the certificate and its Wronskian valid at every level, a free end at infinity where the certificate dominates, a tied end at the axis where the universal mod-`2` reversal makes every configuration look like an accident, and the prize level where the question is asked. The core is the failure of an identity that holds modulo `2`: the first digit is universal, the decision is in the later digits, and the general formulas say exactly which quantity carries them, the normalised sum of rapidities `s(u)` at `u = 2`, with `s(0) ≡ 0`. No family was studied; what remains is to show `s(2) ≠ 0` from the structure of `s(u)` as a rational function of the level, for instance through its zeros `u` on the spectral line (the spectrum of Θ106) and their distance from `2`. **The prize is not proved.**

---

## Θ113. What is left, in one formula: `G = a(y)\,a(z)\,Ψ(v_0^y, v_0^z)` with the **corner form** `Ψ(v, v') = Ξ_2 + Ã\,v + A\,v' + \tfrac B2\,vv'`, whose coefficients are the four corner weights of the four-hole law, evaluated at the two Pell poles `v_0 = −b/a = −\sqrt2\coth(ℓ/2)`; since `a(y), a(z) ≠ 0` at odd admissible configurations, (Core₂) is exactly `Ψ(v_0^y, v_0^z) ≠ 0`: the pair of Pell poles never lies on the corner hyperbola `(v + 2A/B)(v' + 2Ã/B) = κ`, `κ = (4AÃ − 2BΞ_2)/B^2`; the Pell pole flows along the level from the secant point `−1/p` (axis) to the centroid `−e_1` (infinity); the second digit of the certificate is the explicit chiral formula `Ψ/2 ≡ −i𝔅 + Ã_1v_0 + Av_1' + (|P_1|^2 − 1)v_0v_0' \pmod 2` `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ113.1 The corner form** `[P]`. From Θ110.2, `Q_1 = −a(v_R − v_0)`, `F = −β\,a(v_F − v_0)` with `v_R = −e_1`, `βv_F = −α`, and the same with tildes on the `z`-side. Then `G = Q_1F̃ + Q̃_1F = a\,ã\,[β̃(v_R − v_0)(v'_F − v'_0) + β(v'_R − v'_0)(v_F − v_0)]`, and expanding with `βv_F = −α`, `β̃v'_F = −α̃`, `βv'_R = −βẽ_1`, `β̃v_R = −β̃e_1`:
> **`G = a(y)\,a(z)\;Ψ(v_0^y, v_0^z)`,  `Ψ(v, v') := Ξ_2 + Ã\,v + A\,v' + \tfrac B2\,vv'`,**
with `Ξ_2 = αẽ_1 + α̃ê_1`, `A = α + β̃ê_1`, `Ã = α̃ + βẽ_1`, `B/2 = β + β̃ = 2(|P_1|^2 − 1)` (Θ17.2, Θ72, Θ77.2). The four coefficients of `Ψ` are the four corner weights `(B, Ω = A + iÃ, Ω' = A − iÃ, Ξ_2)` of the four-hole law: the hole expansion `Σ_hW_hρ(h)` and the Pell-pole evaluation `Ψ(v_0^y, v_0^z)` are the two faces of one bilinear form. By Θ94.3, `a(y), a(z) ≠ 0` at every admissible configuration with `n_1` odd, hence
> **(Core₂) ⟺ `Ψ(v_0^y, v_0^z) ≠ 0`:** the open core is that one bilinear form with moment coefficients never vanishes at the pair of Pell poles of the two sides.

**Θ113.2 The corner hyperbola** `[P]`. `Ψ = \tfrac B2\big(v + \tfrac{2A}B\big)\big(v' + \tfrac{2Ã}B\big) + Ξ_2 − \tfrac{2AÃ}B`, so the accident locus in the Pell-pole plane is the hyperbola
> **`\big(v_0^y + \tfrac{2A}B\big)\big(v_0^z + \tfrac{2Ã}B\big) = κ := \dfrac{4AÃ − 2BΞ_2}{B^2}`,**
with centre `(−2A/B, −2Ã/B)` (moment ratios) and area `κ`; it degenerates into the two lines `v_0^y = −2A/B`, `v_0^z = −2Ã/B` exactly when the corner discriminant `\tfrac B2Ξ_2 − AÃ` vanishes, in which case an accident is a condition on one side alone. Equivalently the accident is `v_0^z = N(v_0^y)` for the Möbius map `N = \begin{pmatrix}−Ã & −Ξ_2\\ B/2 & A\end{pmatrix}`: **the `z`-side Pell pole is never the moment-Möbius image of the `y`-side Pell pole** (the Pell-pole form of Θ111.4).

**Θ113.3 The Pell pole along the level** `[P]`. `v_0(u) = −b(u)/a(u)` with `b(u) = Σ_ju^je_{n_1−2j}`, `a(u) = Σ_ju^je_{n_1−1−2j}`: `v_0(0) = −e_{n_1}/e_{n_1−1} = −1/p` (`p = Σ1/y_j`, the secant sum), `v_0(∞) = −e_1 = v_R` (the virtual centroid), `v_0(2) = −\sqrt2\coth(ℓ/2)`. So along the level the Pell pole flows from the secant point to the centroid, and `Q_1(u) = −a(u)(v_R − v_0(u))` vanishes exactly where the pole meets the centroid; at the prize level the pole's `2`-adic size is `v_π(v_0) = v(b) − v(a) = 2` (Θ94.3), the same as the `y_j`'s, and its distance from the centroid is `v(v_R − v_0) = v(Q_1) − v(a) = 2 + \operatorname{ord}u` (Θ57), the augmented holonomy's distance from `1` (Θ109.2).

**Θ113.4 The first two digits of `Ψ`** `[P]`. Valuations: `v(Ξ_2) = n + v(𝔅) ≥ n + 7` (Θ96.1), `v(A), v(Ã) ≥ 6`, `v(B/2) = n + 2d_{\min}` (unique shallowest pair), `v(v_0) = v(v_0') = 2`. By the chiral identity `Ã = iA + 2Ã_1` and `v_0^z = −i\,v_0^y + 2v_1'` (the `z`-Pell pole is `−i` times the `y`-Pell pole to first order, since `b̃ ≡ −(−i)^{n_1}b`, `ã ≡ (−i)^{n_1−1}a \pmod 4`), and `Ξ_2 = −2i𝔅 + O(π^{2n+4})`, so the terms `Ãv_0 + Av_0' ≡ iAv_0 − iAv_0 = 0 \pmod 2`: the universal reversal (Θ112.2) once more, `Ψ ≡ 0 \pmod 2`, and
> **`\dfrac Ψ2 ≡ −i\,𝔅 + Ã_1\,v_0 + A\,v_1' + (|P_1|^2 − 1)\,v_0v_0' \pmod 2`,**
a general formula for the second digit, hence for the shadow `G'' ≡ aã\,Ψ/2 \pmod 2` (Θ102.2), in four named quantities: the cubic-harmonic bracket `𝔅` of Θ96.1, the first chiral layers `Ã_1 = (Ã − iA)/2` of the moments and `v_1' = (v_0^z + iv_0^y)/2` of the Pell pole, and the pair correlation `|P_1|^2 − 1` times the product of the two poles.

**Θ113.5 What is left** `[D]`. One statement: `Ψ(v_0^y, v_0^z) ≠ 0` at every admissible configuration, i.e. the pair of Pell poles `(−\sqrt2\coth(ℓ_y/2), −\sqrt2\coth(ℓ_z/2))`, two `L`-values of the configuration, never lies on the corner hyperbola whose centre and area are moment ratios of the two sides. Everything proved so far is a slice of this: the top face is `v_0 → ∞` on both sides (Θ110.4, `Ψ ∼ \tfrac B2v v' ≠ 0`), the relation-free theorem is the digit at which the universal first-order cancellation fails, the deep-pair theorem is the regime where one pole's distance from the centroid dominates. The form is bilinear, the poles are hyperbolic cotangents of Gauss-sum-weighted `L`-values, the coefficients are polynomials in the first three harmonics: the core is a transcendence-flavoured statement, that two `L`-values of one configuration and its quarter turn never satisfy a bilinear relation with coefficients in its low moments, at `2`-power torsion. **The prize is not proved.**

---

## Θ114. The Pell ladder as a transfer matrix, `M(y) = −y + J`, `J^2 = 2`, `\det M(y) = c_y`, `(a, b)^{\mathsf T} = M(y_{n_1})⋯M(y_1)(0, 1)^{\mathsf T}`, acting projectively by multiplication by the chord ratio `w_y` with fixed points on the light cone `r = ±1/\sqrt2`; `Q_1` and `F/β` are one more ladder step with the virtual points, and the first augmented set is **balanced** (`e_1(R) = 0`), so the cubic defect `α_1 = e_3(R) = p_3(R)/3` is the skewness of the re-centred configuration; `G = (a, b)\,E_yS\,E_z^{\mathsf T}(ã, b̃)^{\mathsf T}` and `𝒲 = (a, b)\,E_yJ'E_z^{\mathsf T}(ã, b̃)^{\mathsf T}` with `E_y = \begin{pmatrix}e_1 & e_3\\ 1 & e_2\end{pmatrix}`, `\det E_y = −α_1`, so when both skewnesses are nonzero the accident is a bijective Möbius correspondence between the two sides' Pell ratios; `∂(a, b)/∂y_j = −(a^{(j)}, b^{(j)})` `[P]`/`[D]` (2026-10-06; general, no cases)

**Θ114.1 The ladder** `[P]`. Removing one point, `L_± = (±\sqrt2 − y_j)L_±^{(j)}` gives `b = 2a^{(j)} − y_jb^{(j)}`, `a = b^{(j)} − y_ja^{(j)}`: the Pell vector of `n_1` points is obtained from that of the rest by the matrix
> **`M(y) = \begin{pmatrix}−y & 1\\ 2 & −y\end{pmatrix} = −y\,I + J`,  `J = \begin{pmatrix}0 & 1\\ 2 & 0\end{pmatrix}`, `J^2 = 2I`, `\det M(y) = y^2 − 2 = c_y`,**
acting on `(a, b)^{\mathsf T}`, so `(a, b)^{\mathsf T} = M(y_{n_1})⋯M(y_1)(0, 1)^{\mathsf T}`: the regular representation of `\sqrt2 − y` on the basis `(1, \sqrt2)` of `ℚ(\sqrt2)`, the `a`-ladder of the lanes' harness `lucas_ladder.py`, with the Pell norm `c_y` of each point as the determinant of its step and `∏c_j = \det` of the whole product (the Pell norm `b^2 − 2a^2`). All `M(y)` commute (they lie in `ℚ(\sqrt2)`), their common eigenvectors are the light cone `r = a/b = ±1/\sqrt2`, and in the eigen-coordinate `𝔲 = (1 + \sqrt2r)/(1 − \sqrt2r)` the step is multiplication by the chord ratio `w_y = (\sqrt2 − y)/(−\sqrt2 − y)`: the Pell holonomy `𝔲 = ∏_jw_{y_j}` (Θ64) is the ladder diagonalised. Consequently
> **`∂(a, b)/∂y_j = −(a^{(j)}, b^{(j)})`:** the derivative of the Pell vector with respect to a point is minus the Pell vector of the rest, and `∂_jv_0 = (ab^{(j)} − ba^{(j)})/a^2`, the Wronskian of the full Pell vector with that of the rest.

**Θ114.2 The virtual steps and the balanced set** `[P]`. `Q_1 = e_1a + b = [M(−e_1)(a, b)^{\mathsf T}]_1` and `F = αa + βb = β\,[M(−α/β)(a, b)^{\mathsf T}]_1`: the two coordinates of the certificate are the `a`-component after one more ladder step with the virtual point `y^* = −e_1`, respectively `−α/β` (Θ109 in ladder form). The first augmented set `R = y ∪ \{−e_1\}` is **balanced**: `e_1(R) = e_1 − e_1 = 0`; the configuration is re-centred at its centroid. Its next symmetric functions are `e_2(R) = e_2 − e_1^2`, `e_3(R) = e_3 − e_1e_2 = α_1`, so
> **the cubic defect `α_1 = (p_3 − p_1^3)/3` is `e_3(R) = p_3(R)/3`, the skewness of the re-centred configuration,** and the vanishing of the top Pell block of `Q_1` is `e_1(R) = 0`. The second augmented set `R' = y ∪ \{−α/β\}` has `e_1(R') = −α_1/β`.

**Θ114.3 Moment matrices** `[P]`. `(Q_1, Q_2) = (a, b)\,E_y`, `E_y := \begin{pmatrix}e_1 & e_3\\ 1 & e_2\end{pmatrix}`, `\det E_y = e_1e_2 − e_3 = −α_1`. With `S = \begin{pmatrix}2(n_1 − 1) & 1\\ 1 & 0\end{pmatrix}` and `J' = \begin{pmatrix}0 & 1\\ −1 & 0\end{pmatrix}`,
> **`G = (a, b)\,𝐆\,(ã, b̃)^{\mathsf T}`, `𝐆 = E_ySE_z^{\mathsf T}`, `\det𝐆 = −α_1^yα_1^z`;  `𝒲 = (a, b)\,𝐖\,(ã, b̃)^{\mathsf T}`, `𝐖 = E_yJ'E_z^{\mathsf T}`, `\det𝐖 = α_1^yα_1^z`:**
the certificate and its Wronskian are bilinear forms in the two sides' raw Pell vectors with `2 × 2` moment matrices whose determinants are the products of the two skewnesses. Hence, **when both skewnesses are nonzero, `𝐆` is invertible and the accident `G = 0` is the bijective Möbius correspondence `(ã : b̃) = N_𝐆(a : b)` between the Pell ratios of the two sides** (equivalently between the holonomies, Θ111.4, or the Pell poles, Θ113.2): for each `y`-side exactly one `z`-side ratio would be an accident, and the core says the quarter turn never produces it. The same statement for the Wronskian: `𝒲 = 0` is a second Möbius correspondence `N_𝐖`, and the Lagrange identity (Θ111.2) says `N_𝐆` and `N_𝐖` are the two "square roots" of the relation `G^2 − 𝒲^2 = 4Q_1Q̃_1FF̃`.

**Θ114.4 Reading** `[D]`. The whole certificate is now: two commuting `2 × 2` transfer products (one per side), re-centred by a virtual step, paired by a fixed `2 × 2` moment matrix of determinant the product of the two skewnesses. The projective dynamics of the ladder is multiplication by chord ratios with the light cone as fixed points; the moments enter only through `E_y, E_z`; the accident is one Möbius correspondence between the two projective Pell points. The skewness `α_1 = e_3(R)` of the balanced augmentation is the first quantity whose nonvanishing at admissible points would make the correspondence bijective everywhere; `v(α_1) ≥ 7` with the leading digit cancelling, its exact nonvanishing is of the same digit nature as the core and is not proved here. **The prize is not proved.**

---

## Θ115. The proof chain, backtracked from the target: every link is an exact equivalence or a proved implication except three, and the three are one open statement seen from the coset, from the digits and from the faces `[P]`/`[D]` (2026-10-06)

**L0, target.** `Φ_{n_1}(σ^0) ≠ 0` for every admissible `σ^0`, every odd `n_1 ≥ 5`, every horizon.

**L1** `[P]` (Θ113.1, Θ94.3). `⟺ Ψ(v_0^y, v_0^z) ≠ 0`, the corner form `Ξ_2 + Ãv + Av' + \tfrac B2vv'` at the two Pell poles, since `G = a(y)a(z)Ψ` and the Pell `a`-coordinates never vanish at odd admissible configurations. Equivalently (Θ114.3) the quarter turn never realises the Möbius correspondence `(ã : b̃) = N_𝐆(a : b)`; equivalently (Θ111.3) `Tr_{K_1/K_0}ψ_0 ≠ 0`, the rapidity's minimal polynomial is not even; equivalently (Θ107.1) the prize level `2` is not a spectral root.

**L2** `[P]` (Θ63.2, Θ75.2). `⟺ Q(T(σ^0)) ≥ 1 ⟺ Φ ≢ 0` on the type's coset `C_T ⟺` one point of `C_T`, admissible or not, torsion or not, with `Φ ≠ 0`.

**L3** `[P]` (Θ93.2). `⟸` one test function `v` with `∫_{C_T}Φ\bar v ≠ 0`. The known test functions close the chain for: relation-free types (`v = Φ`, Θ63); types with a free coordinate or a loose pair (the antipodal witness, by induction from `n_1 − 2`, Θ75); uncharged types (the top homogeneous part, the pair correlation, Θ77); five points (Θ49.4); the pure hole sum at every odd count (Θ105.2).

**L4** `[P]` (Θ76.1, Θ85.4). For `n > 2C(n_1)`: an accident lies on a positive-dimensional torsion coset of `Z(Φ)` (Laurent), so `Φ ≢ 0` on `C_T ⟸` the face polynomial `Φ_F` exposed by the coset's generic direction is nonzero at the finitely many torsion points `σ^0Ξ`, and an accident needs a character-`±1` short relation inside `F − F` (a parent-level relation). The faces reached by coordinate limits lie in the closed family `\{Φ, 𝒻_1, 𝒻_∞\}` (Θ79.1), with `𝒻_1 = 2|P_1|^2aã + e_1bã + ẽ_1ab̃`, `𝒻_∞ = 2P_{−1}aã + bã + i\,ab̃`.
> **Open link (α):** `Φ_F ≠ 0` at those torsion points for every symmetric face `F` compatible with an admissible `k`; the list of such faces is finite per `n_1` (B1 of Θ101, computable); the nonvanishing is known for `𝒻_∞` at two points (Θ82.3) and for the top face (Θ77.4), open for `𝒻_1` at even counts and `𝒻_∞` at `≥ 3` points (Θ82.4, Θ96.1: first digit cancels), plus the closure of the family under non-sequential faces and the odd-order torsion points of unsaturated lattices (Θ79 (b), (c)).

**L5** `[P]` (Θ50.2, Θ102, Θ112–113). `2`-adically: `v_π(Φ) = \min_m(m + n\,v_2(c_m))` with no ties; the first digit of the corner form is universally zero (`Ψ ≡ 0 \pmod 2`: the axis reversal `ψ_{ax}^z ≡ −ψ_{ax}^y`, the chiral identity `z = iy − 2iσ^{−1}`); the second digit is the explicit `Ψ/2 ≡ −i𝔅 + Ã_1v_0 + Av_1' + (|P_1|^2 − 1)v_0v_0'`; every digit is a Lucas-type Boolean function of the `k_j`, organised by chiral layers (subsets of chirally defective points) which are the faces seen from infinity (Θ96).
> **Open link (β):** for every admissible `k` some digit is nonzero, uniformly; the tropical conjecture Θ103 packages this as "the valuation is a tropical polynomial of the collision counts and ties are never exact" (tie-breaking principle), consistent with every exact result (Θ105) and not proved.

**L6** `[P]` (Θ84, Θ88, Θ111). Globally and archimedeanly an accident forces: `−qN(ψ_0) ∈ (K_0^×)^2` with the Wronskian as square root, `𝒲^2 = −4Q_1Q̃_1FF̃`; `N(ψ_0)` totally non-positive; `|𝒲| = 2\sqrt{|Q_1F||Q̃_1F̃|}` and opposite causal types at every real embedding; and the local square condition at `2` modulo `4𝔭_0`.
> **Open link (γ):** one place where the condition fails for every admissible configuration; odd primes cannot (half the configurations pass), the first layer at `2` cannot (deep certificates pass), so it is the full `2`-adic condition, which is (β) again.

**L7, below the thresholds** `[D]`. Horizons `n ≤ \max(2C(n_1), 4M(n_1))` are finitely many per `n_1` (census territory, Θ87), and the prize needs finitely many `n_1` or uniformity.

**What the backtracking shows** `[D]`. Links L1–L3 and the structural halves of L4–L6 are exact; the chain is closed on an infinite class (relation-free, loose, uncharged, five points, pure sums) and reduces the rest to one statement with three faces: (α) no symmetric face resonates at an admissible configuration, (β) some digit is nonzero uniformly, (γ) the `2`-adic square condition fails. These are the same statement: a symmetric face is a half-period symmetry of a fold (Θ90.3), a vanishing digit hierarchy is a perfectly paired fold at every level (Θ83.4), and the square condition at `2` modulo `4𝔭_0` is the fold's digits again (Θ84.3). The chain I would run is L0 ← L1 ← L2 ← L4 with the face family, inducting on the number of points through `𝒻_1` and `𝒻_∞`, organised by chiral layers so that the universal first digit is never computed by hand, with bases Θ94.3, Θ82.3, Θ105.2 and five points; the single missing theorem is the nonvanishing of the two deep face forms at the torsion points produced by symmetric faces. **The prize is not proved.**
