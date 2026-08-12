# DIGEST — D. Krachun, S. Kazanin, U. Haböck, *Failure of proximity gaps close to capacity*,
# Cryptology ePrint **2026/782**

Local: `refs/kkh_eprint_2026-782.pdf` (16 pp.). Footnote on p.1: *"A preliminary version of
this paper has been recently shared with the Ethereum Foundation, in the context of their
proximity prize [Fou25]."* **This is the KKH the corpus has been citing at second hand for
months; it is now local and read in full.** Equation/lemma numbers are the paper's.

---

> **Complete list of numbered items** (checked against the PDF, all 16 pp.): Conjecture 1
> [BCI⁺20], Conjecture 2 [BGKS20], **Theorem 1**; §2: **Proposition 1**, Remark 1, **Lemma 1**,
> Remark 2, the cited **Theorem [TZ24]**, **Lemma 2**, Remark 3; §3: **Proposition 2**, Remark 4,
> **Remark 5**; Appendix A: **Lemma 3 [BCI⁺20]**, **Proposition 3**, **Proposition 4**;
> equations (1)–(6). Every one is covered below.

## What it kills

- **Conjecture 1 [BCI⁺20]**, quoted verbatim: *"There exist universal constants `c₁,c₂ > 0` such
  that for every finite field `𝔽` and every RS code `C = RS[𝔽,𝒟,k]` of length `n = |𝒟|` and
  distance `δ = 1−k/n`, the proximity gaps soundness error at distance `θ = δ−η`, `η > 0`, is at
  most `a(θ) ≤ n^{c₁}/(η(1−δ))^{c₂}`."*
  > **This is BCI⁺20's own Conjecture 8.4 in the ePrint numbering** — see
  > `refs/DIGEST_bci20_2020-654.md` §9. The paper cites the J. ACM 70(5) 2023 version.
- **Conjecture 2 [BGKS20]**: *for every `δ ∈ (0,1)` there is `c_δ > 0` such that every RS code of
  length `n` and relative distance `δ` is list-decodable from `θ = δ−η` with `ℓ(θ) ≤ (n/η)^{c_δ}`.*

**Both, for RS codes over smooth multiplicative subgroups of prime fields**, at
`θ = δ − η` with `η = Θ(1/log n)`. *(Abstract: `2^{Ω_ρ(1/η)}` such points; "the proof uses a new
additive-combinatorics lemma on sums of roots of unity".)*

**The §1 landscape as KKH frames it** — worth banking because it is the field's own map:
positive results up to Johnson `θ < 1−√(1−δ)` [BCI⁺20, BCH⁺25]; random RS codes are optimally
list-decodable up to the **Elias radius** `r_E(ρ) = max{θ : ρ + H_q(θ) ≤ 1}` [RW14, ST20, FKS22,
GLS⁺24, BGM23, GZ23, AGL24]; **[GG25]** gives random-domain RS codes optimal proximity gaps up to
`r_E(ρ)`, i.e. `c₁ = c₂ = 1`; **[CS25]** shows Conjecture 1 cannot hold *above* `r_E(ρ)`; and over
**binary** fields [BSKR06], refined by [BCH⁺25], bad list-decoding starts well before Elias.
*Related Work also records that the corpus's own object has a name upstream:* correlated agreement
[BSBHR18, BSKS18] is called *line decodability* in [GG25] and *"collinearity of proximates"* in
[Hab24]; **Zeilberger [Zei24] and Arnon–Chiesa–Fenzi–Yogev [ACFY25] use the stronger "global"
notion, mutual correlated agreement** — *that is the prize paper's framework, named here.*
[GKL24, Zei24, Hab25] generalize BSKS18/BGKS20 and BCI⁺20 to MCA. **[DG25]** produced a
near-capacity counterexample concurrently with CS25 *"yet they did not connect their techniques
with the information-theoretic limit."*

## Theorem 1 (main)

For `τ ≥ 1`, `δ ∈ (0,1)`, `β > max{τ+1, 12/5}`: infinitely many `n = 2^b` and primes
`p ≡ 1 mod n`, `p = Θ(n^β)`, with `C = RS[𝔽_p, H, k]`, `H ⊂ 𝔽_p^×` a multiplicative
subgroup of size `n`, `δ* = δ + o(1/log n)`, and `η = c/(τ log n)·(1+o(1))`:

1. **LIST SIZE** — `ℓ(δ*−η) = |{c ∈ C : Δ(c,u) ≤ δ*−η}| ≥ 2^{c/η} = n^{τ−o(1)}`.
2. **PROXIMITY GAP** — `a(δ*−2η) = |{λ ∈ 𝔽_p : Δ(u₀+λu₁, C) ≤ δ*−2η}| ≥ 2^{c/η} = n^{τ−o(1)}`,
   and yet `Δ(u₁, C) ≥ δ*−η`.

> **Item 1 is a genuine codeword-count lower bound.** This settles the PROVISIONAL item in
> `notes/kkh_functional_check.md`, which said: *"To upgrade it one would have to read
> 2026/782 Remark 5 directly and confirm it states a genuine list-size (codeword-count)
> lower bound."* **It does** — Theorem 1 Item 1, Proposition 2, and Remark 5.

**Overview (§1, the authors' own three-line map).** §2 proves Theorem 1 Item 2 for a slightly
larger `β`, *"along the same lines as [BCH⁺25, Section 7]"*, replacing their conjecture on
sum-sets of multiplicative subgroups by **a weaker variant that is proved and still sufficient**.
§3 reads the list-decoding centre (Item 1) off the same construction. **Appendix A** gives a
*simpler* proof via the quotienting construction of [CS25] and [BCH⁺25], *"generic and
highlighting the important role of list-decodability"*, and — *"somewhat surprisingly"* —
**slightly better concrete bounds** than §2. Closing note: Theorem 1 hits practical IOP parameters
harder than [FS25] suggested; see the [CGH⁺26] "S-two" whitepaper (ePrint 2026/532).

## §2 — the vanishing-polynomial construction

**Proposition 1 (the §2 result).** For `τ ≥ 1`, **`δ ∈ [1/2, 1)`**, and **`β > 2τ+1`**: infinitely
many `n = 2^b` and primes `p ≡ 1 mod n`, `p = Θ(n^β)`, `H` multiplicative of size `n`, with
`|δ*−δ| ≤ 3/(2τ log n)` and, for `η ∼ c/(τ log n)` with **`c = ρ + ½H₂(2ρ)`**, `ρ := 1−δ`:
`|{λ : Δ(u₀+λu₁,C) ≤ δ*−2η}| ≥ 2^{(c−o(1))/η} = n^{τ−o(1)}` while `Δ(u₁,C) ≥ δ*−η`.
**Remark 1.** Taking complements of subsets gives Proposition 1 for **`δ ∈ (0,1/2)`** too, with
`c = (1−ρ) + ½H(2(1−ρ))`.
> **Together, Prop 1 + Remark 1 cover all `δ ∈ (0,1)`.** This is the exact point on which
> `ACC.KKHSIZE`, built on Kambiré alone, was wrong: Kambiré's `ρ < ½` is *his* restriction.

`π : H → G`, `x ↦ x^m`, onto a subgroup `G` of **logarithmic size `|G| = s ≈ log n`**;
`m = n/s`. For `S ⊂ G`, `v_S(π(X)) = X^{rm} + c₁X^{(r−1)m} + O(X^{(r−2)m})` with `r = |S|`
and the exact leading coefficient **`c₁ = −Σ_{x∈S} x`**. Take `u₀ = x^{rm}`, `u₁ = x^{(r−1)m}`,
`C` generated by degree `≤ (r−2)m`. Then `Δ(u₀+c₁u₁, C) ≤ δ*−2/s` while `Δ(u₁,C) ≥ δ*−1/s`,
`δ* = 1−(r−2)/s`.

**Lemma 1 (the additive-combinatorics lemma).** `G` a multiplicative subgroup of `𝔽_p` of
size `s`, **a power of two**. **If `p > s^{s/2}`**, then for `1 ≤ r ≤ s/2`,
> `|{x₁+…+x_r : distinct x_i ∈ G}| ≥ **2^r · C(s/2, r)**`.

*Proof idea:* `−g^i = g^{s/2+i}`, so sums from `S` with `S ∩ (−S) = ∅` correspond to
sum-polynomials `P(X) = (−1)^{ε₁}X^{i₁} + … + (−1)^{ε_r}X^{i_r}`, `ε ∈ {0,1}^r`, distinct
`i_j ∈ [0, s/2)` — hence the `2^r · C(s/2,r)`. Equal values at `X = g` force
`Res(P−Q, Φ_s) ≡ 0 mod p`; but `|Res| ≤ (2r)^{φ(s)} ≤ s^{s/2} < p`, so `Res = 0`, and
irreducibility of `Φ_s` gives `P = Q`. **Remark 2** recasts this as a cyclotomic norm
`N_{ℚ(ζ_s)/ℚ}(R(ζ_s)) = ∏_{Φ_s(z)=0} R(z)`.

*The clean intermediate step (§2.1, end):* with `p > s^{s/2}` chosen by **Dirichlet** alone,
Lemma 1 already gives `a = 2^r·C(s/2,r) ~ 2^{s(ρ+½H₂(2ρ)−o(1))} = 2^{(c−o(1))/η} = n^{τ+o(1)}`.
So Proposition 1 is *free* for huge `p`; all of §2.3 exists only to push `p` down to `O(n^β)`.

**§2.3 — polynomial field sizes.** Exclude the prime factors of `Res(P−Q,Φ_s)` for each pairwise
difference of sum-polynomials. Density of primes `≡ 1 mod n` in `[x,2x]` is `~1/(φ(n)log x)` **(4)**.

**Theorem [TZ24] (quoted).** For any smooth `n` (in particular a power of two) and any `ε > 0`,
over intervals `[x−h,x]` with `h/φ(n) ≥ x^{7/12+ε}`:
`Σ_{x−h<p≤x, p≡d mod n} log p = (h/φ(n))(1+o(1))`, for each of the `φ(n)` coprime classes.
*(Their Corollary 3.1; **`7/12` is the source of the `12/5`**, via partial summation for
`x > n^{12/5+ε}`.)*

**Lemma 2.** For `β > max{2τ+1, 12/5}` and `s` large, there is a prime `p ∈ [n^β, 2n^β]` with
`Res(P−Q,Φ_s) ≢ 0 mod p` for **every** pair of distinct sum-polynomials.
*Proof:* by (3) each resultant has `≤ s log s/(2β log n) = O(log log n)` prime factors above `n^β`;
with `a ~ n^{τ+o(1)}` sum-polynomials that is `≤ n^{2τ+o(1)}` bad primes, against
`Ω(n^{β−1−o(1)})` available ones.

**Remark 3.** Lemma 2 improves to **`β > max{τ+1, 12/5}`** by allowing a few resultants to vanish:
choose `p ∈ [n^β, 2n^β]` for which at most `ε·a` resultants are divisible by `p`, then delete the
`≤ 2εa` sum-polynomials involved, keeping `|𝒮| ≥ (1−2ε)a`.
> **This is where the `τ+1` in Theorem 1 comes from — Remark 3, not the main line.** Under
> **Montgomery's conjecture [Mon73]** `12/5` → `1`, so `β > τ+1` suffices outright.

## §3 + Remark 5 — the simplification that removes the hypothesis

Vanishing polynomials of `S′ ⊂ G` of size `r−1` give the `m`-gap polynomial
`v_{S′}(π(X)) = X^{(r−1)m} + c₁′X^{(r−2)m} + O(X^{(r−3)m})` with `c₁′ = −Σ_{S′}x`, so
`Δ(u₁, p_{S′}) = δ*−1/s` for each distinct sum. **Proposition 2:** for `τ ≥ 1`, `δ ∈ [1/2,1)`,
`β > max{2τ+1, 12/5}`, `ℓ(δ*−η) ~ 2^{(c−o(1))/η} = n^{τ−o(1)}`. **Remark 4:** Remark 3 improves
this to `β > max{τ+1, 12/5}` too. **Remark 5,
verbatim:** *"We do not need any additive combinatorics to see that different subsets `S′`
yield different polynomials `p_{S′}(X)`. This follows from that different subsets have
different vanishing polynomials! We therefore obtain `C(s,r−1) ~ 2^{s(H₂(ρ)−o(1))}` many
proximate codewords, without additional argument. **Since no resultants are involved**, the
discussion from Section 2.3 can be even relaxed to `β > max{τ+1, 12/5}`."*

> **So the list-size route needs NO distinctness hypothesis and no `p > s^{s/2}`.**

## Appendix A — the simpler proof (quotienting), and Prop 4

Start from a bad list-decoding centre `u = x^{rm}`, `|L| ≥ C(s,r)`. Then

**The principle (verbatim frame):** for `u` with a large list `𝓛` of close codewords and any
`z ∈ 𝔽_p` (not necessarily in `𝒟`), `(u(x)−v)/(x−z)` is again close to a polynomial **iff `v` is
the value at `z` of one of the proximates**. So a `z` that *separates* the list gives a line
`u₀ = u/(x−z)`, `u₁ = 1/(x−z)` with many proximate combinations while `u₁` is a **deep hole**.
*Attribution as KKH gives it: quotienting has its root in DEEP algebraic linking [BGKS20]; its use
for bad proximity gaps is due to [CS25] and [BCH⁺25].*

**Lemma 3 [BCI⁺20].** For `𝓛` a set of functions `S → 𝔽_q` any two of which agree on `≤ A` points,
and `𝓛(α) = {f(α) : f ∈ 𝓛}`:
> `E_{α∈S}[|𝓛(α)|] ≥ ½·min(|𝓛|, |S|/A)`.

*KKH's own note on its proof:* it *"uses the second moments of the probability distributions
`W_α(x) = |{f(α)=x : f ∈ 𝓛}|/|𝓛(α)|`, for estimating `|𝓛(α)| ≥ 1/Σ W_α(x)²`"*, and
> **"We refer to [BCH⁺25, Section 6] for details."**

> ### ⚠ Provenance correction — earned by reading BCI⁺20 at source
> **No lemma of this shape exists anywhere in BCI⁺20 ePrint 2020/654** (all 61 pages read; full
> item list in `refs/DIGEST_bci20_2020-654.md` §9), and that paper contains no second-moment
> argument on distributions `W_α`. The bracket `[BCI⁺20]` here points at the **J. ACM 70(5) 2023**
> version, which we do not have. **The proof KKH actually relies on is in BCH⁺25 §6**, by its own
> pointer. Consequence: `REFS_THE_LANDSCAPE.md` §1.2's description of Lemma 3 as BCI⁺20's
> "pure second-moment argument" is **not sourced**, and the W4 attack ("cap KKH by a matching
> *upper* bound on `E_α[|L(α)|]`") must be aimed at **BCH⁺25 §6**, not at the 2020 ePrint.

Pick `z` attaining it, and quotient. **Concretely (App. A, "The construction"):** `s = 2^b` with
`r < s` so that `δ⁺ = 1−(r−1)/s` has `|δ−δ⁺| < 1/s`, `τ log n/c ≤ s < τ(1+log n)/c` with
**`c = H₂(ρ)`**; `p ∈ [n^β,2n^β]`, `p ≡ 1 mod n`; `u(x) = x^{rm}`;
`C⁺ = RS[𝔽_p,H,k⁺]`, `k⁺ = (r−1)m`; `𝓛 = {c ∈ C⁺ : Δ(c,u) ≤ δ⁺−1/s}` has `|𝓛| ≥ C(s,r) ~
2^{s(H₂(ρ)−o(1))} = n^{τ−o(1)}`. Since `p > n^β > n^{τ+1}`, Lemma 3 yields a `z` with
`|𝓛(z)| ≥ ½n^{τ−o(1)}`. The `p_S(X^m) ∈ 𝓛` are constant on cosets of the `m`-th roots of unity, so
`q_S(X) = (p_S(X^m)−p_S(z^m))/(X^m−z^m)` is a polynomial of degree `≤ (r−2)m`; take
> `u₀ = u(x)/(x^m−z^m)`, `u₁ = 1/(x^m−z^m)` **(5)**, `C = RS[𝔽_p,H,k]`, `k = (r−2)m` **(6)**.

Then `Δ(u₁,C) ≥ 1−(r−1)/s = δ*−1/s` (`u₁` can agree with a degree-`≤(r−2)m` polynomial on at most
`(r−1)m` points) and, **for every `λ ∈ 𝓛(z)`**, `Δ(u₀+λu₁, C) ≤ 1−r/s = δ*−2/s`.

- **Prop 3:** for `τ ≥ 1`, **`δ ∈ (0,1)`** (no half-range restriction), `β > max{τ+1, 12/5}`:
  `|δ*−δ| ≤ 3/(2τ log n)`, `η ∼ c/(τ log n)` with **`c = H₂(ρ)`**, count
  `≳ 2^{(c−o(1))/η} = n^{τ−o(1)}`, and `Δ(u₁,C) ≥ δ*−η`. *(The list-size half is §3's argument;
  this completes the proof of Theorem 1.)*
  > **Note the constant differs from §2's:** `H₂(ρ)` here vs `ρ+½H₂(2ρ)` in Prop 1. That is the
  > *"somewhat surprisingly ... slightly better concrete bounds"* of the Overview.
- **Prop 4 (extreme variant, "in the spirit of [BCH⁺25]"):** for any `δ ∈ (0,1)`, `β > 12/5`
  **only** — no `τ` condition at all:
  > **`|{λ : Δ(u₀+λu₁,C) ≤ δ*−2η}| ≥ p/(2n)`**, with `η = Θ(1/log n)`.
  *Proof:* choose `τ > β−1` so the list size is `≥ p/n`.

**Prop 4 is the sharpest form for our purposes: soundness error `≥ 1/(2n)`, independent of
how large `p` is.**

## Relation to Kambiré `2604.09724`

Kambiré is the explicit companion (`refs/kambire_2604.09724.pdf`) fleshing out the §2 route
with concrete parameters. Differences that matter: Kambiré states `ρ ∈ (0,½)` **open** and
counts `C(s/2,r)`; **KKH proper covers `δ ∈ (0,1)` and counts `2^r·C(s/2,r)` (§2) or
`C(s,r−1)` (§3/App. A)**. Anything derived from Kambiré alone under-counts and over-restricts.

## Bearing on this corpus

See `notes/ORCH_the_kkh_correction.md`. In one line: **instantiated at `s = 256` the
construction lands *exactly* on the flagship parameters (`n = 2^20`, `m = 4096`, `r = 130`,
`k = (r−2)m = 2^19`, `δ* = 1/2`), and Appendix A's chain is exact combinatorics there** —
giving `ε_ca ≥ 2^{−20}` at gap `2n/s = 8192`, twice `ACC.PHASE`'s gas gap of 4157.
