# THE PRIZE PAPER, CONCISE AND SELF-CONTAINED

A complete digest of **"Open Problems in List Decoding and Correlated Agreement"** — Gal Arnon
(Bocconi), Dan Boneh (Stanford), Giacomo Fenzi (EPFL), **July 6, 2026**, 55 pp., local copy
`2026-680.pdf`. The paper is the reference document for the Ethereum Foundation **Proximity Prize**
(`https://proximityprize.org/`, created by Justin Drake).

Every definition, lemma, theorem, corollary, claim, fact, remark and open direction of the paper is
recorded below with its numbering and its citation. Section numbering follows the paper. Statements
are given in their own notation, condensed but not weakened; where a bound is reproduced it is
reproduced exactly. Nothing in §§1–9 is corpus commentary. **§10 is the only editorial section** and
is separated for that reason.

*Provenance: read from `pdftotext -layout` of the source PDF. Statement text is the paper's; the
condensation is mine. Two items are flagged in §10 as bearing directly on banked corpus numbers.*

---

## 1. WHAT THE PAPER IS

A survey-plus-problem-statement. It reviews list decoding, proximity gaps, correlated agreement (CA)
and mutual correlated agreement (MCA) as they arise in hash-based SNARKs, and states **two grand
challenges** which the Proximity Prize is about. It explicitly says it "covers the known results at
the time of this writing" in a fast-moving field.

### 1.1 The three notions

Fix a code `𝒞 ⊆ 𝔽ⁿ` and a family `ℱ ⊆ 2^(𝔽ⁿ)` of sets. The paper uses `ℱ_lines := {{f₁+γf₂}_{γ∈𝔽}}`
throughout, and notes all problems restate for `ℱ_spaces` (affine spaces) and `ℱ_curves` (power
curves `f₀+γf₁+…+γ^ℓ f_ℓ`).

Terminology: `g` is **δ-close** to `𝒞` if some codeword is within relative Hamming distance `δ`; `g`
is **`(S,δ)`-close** if `|S| ≥ (1−δ)n` and some codeword agrees with `g` on all of `S`. `δ`-close
⟺ `(S,δ)`-close for some `S`. If `g₁,…,g_ℓ` are all `(S,δ)`-close then so is their entire span. A
line `L = {f₁+γf₂}` is `(S,δ)`-close iff both `f₁` and `f₂` are.

For `L ∈ ℱ` let `p(L)` be the fraction of `g ∈ L` that are `δ`-close to `𝒞`.

- **Proximity gap** `ε_pg(𝒞,δ)`: for every `L` with `p(L) > ε_pg`, `L` is `δ`-close to `𝒞` (hence
  `p(L)=1`). A dichotomy: either `p(L) ≤ ε_pg` or `p(L) = 1`.
- **Correlated agreement** `ε_ca(𝒞,δ)`: for every `L` with `p(L) > ε_ca`, `L` is `(S,δ)`-close for
  **some single** `S ⊆ [n]`.
- **Mutual correlated agreement** `ε_mca(𝒞,δ)`: call `g ∈ L` *good* if for **every** `S` for which
  `g` is `(S,δ)`-close, the whole line `L` is `(S,δ)`-close. Then at most an `ε_mca` fraction of
  points of `L` are bad. So the agreement set is forced to be the *same* `S` the individual point
  uses.

Each strengthens the previous (Fact 4.5).

### 1.2 Why MCA

§6 gives a toy protocol whose knowledge-soundness error is literally `ε_mca(𝒞,δ) + |Λ(𝒞^{≡2},δ)|/|𝔽|
+ (1−δ)^t`. Prover is committed to `f₁,f₂`; wants to show they are close to codewords whose *messages*
satisfy a public linear constraint. CA proves the words are close to *some* codewords; **it does not
let one prove properties of the encoded messages — that needs MCA.** This is the pattern in BaseFold
[ZCF24; Zei24; Hab24], WHIR [ACFY25] and others. An alternative in some cases is *correlated
agreement with constraints* [Hab24].

### 1.3 THE GRAND MCA CHALLENGE (verbatim in substance)

> Given `𝒞 := RS[𝔽,ℒ,k]` over a **smooth** evaluation domain `ℒ ⊆ 𝔽`, of constant rate
> `ρ(𝒞) := k/|ℒ| ∈ {1/2, 1/4, 1/8, 1/16}`. For a given `ε*`, say `ε* = 2^{−128}`,
> **determine the largest `δ*_𝒞 ∈ [0,1]` such that `ε_mca(𝒞, δ*_𝒞) ≤ ε*`**, assuming `|𝔽|` is
> sufficiently large that such a `δ*_𝒞` exists.

**Resolving is two-sided:** one must specify `δ*_𝒞` *and prove that for all `δ > δ*_𝒞`,
`ε_mca(𝒞,δ) > ε*`.* Regime of interest: **smooth `ℒ`, `k ≤ 2^40`, `|𝔽| < 2^256`.**

### 1.4 THE GRAND LIST-DECODING CHALLENGE (verbatim in substance)

> Same `𝒞`. For a given `ε*` (say `2^{−128}`) and a **constant** `m`,
> **determine the largest `δ*_𝒞` such that `|Λ(𝒞^{≡m}, δ*_𝒞)| ≤ ε*·|𝔽|`.**

Motivation: SNARK soundness carries a term `|Λ(𝒞^{≡m},δ)|/|𝔽|`. **Resolving is two-sided** in the same
sense: prove `|Λ(𝒞^{≡m},δ)| > ε*·|𝔽|` for all `δ > δ*_𝒞`. **No efficient list-decoding algorithm is
required — the question is purely combinatorial.**

### 1.5 Table 1 — the MCA landscape (`𝒞 = RS[𝔽,ℒ,k]`, `n := |ℒ|`)

| distance `δ` | error `ε_mca(𝒞,δ)` | reference |
|---|---|---|
| `δ = 0` | `= 1/|𝔽|` | trivial |
| `δ < δ_min(𝒞)/2` (below unique decoding) | `≤ O(n)/|𝔽|` | [ACFY25; BCIKS20] |
| `δ = J(δ_min(𝒞)) − η` (approaching Johnson) | `≤ n·poly(1/η)/|𝔽|` | [BCHKS25; Hab25; BCGM25; BCIKS20] |
| `δ ≈ δ_min(𝒞) − 1/Ω(log n)` (approaching capacity) | `≥ n^{Ω(1)}/|𝔽|` | [BCHKS25; KKH26; CGHLL26; Kam26], for large enough `𝔽` |

**The challenge is exactly the gap between rows 3 and 4** — is `δ*_𝒞` bigger than the Johnson radius,
and for which RS codes is it close to capacity? The paper names **line-decoding (Thm 4.22)** as one
route in.

`δ_min(𝒞)` is called the **capacity** of the code; `J(δ_min(𝒞)) = 1 − √(1−δ_min(𝒞))` is the Johnson
radius; always `J(δ_min) ≤ δ_min`.

---

## 2. PRELIMINARIES (§2)

Conventions: logarithms base 2; hat = polynomial; vectors `f ∈ Σⁿ` are functions `[n] → Σ`;
`𝔽^{<d}[X₁..X_m]` = individual degree `≤ d−1`.

**Lemma 2.1 (Polynomial identity lemma).** Nonzero `p̂ ∈ 𝔽^{<d}[X₁..X_m]` ⟹
`Pr_{v←𝔽^m}[p̂(v)=0] ≤ m(d−1)/|𝔽|`.

### 2.2 Information theory

**Definition 2.2 (`q`-entropy).**
`H_q(x) = x·log_q(q−1) − x log_q x − (1−x) log_q(1−x)`. For a set `S`, `H_S(x) := H_{|S|}(x)`.

**Definition 2.3 (restricted Hamming distance).** For `f,g : S → Σ`, `T ⊆ S`:
`Δ_T(f,g) = Pr_{i←T}[f(i) ≠ g(i)]`; `Δ(f,g) = Δ_S(f,g)`; `Δ_T(f,𝒞) = min_{g∈𝒞} Δ_T(f,g)`.

**Definition 2.4 (ball volume).** `Vol_q(δ,n) = Σ_{i=0}^{⌊δn⌋} C(n,i)(q−1)^i`.

### 2.3 Error-correcting codes

**Definition 2.5.** `𝒞 ⊆ Σⁿ`; `δ_min(𝒞) := min_{f≠g∈𝒞} Δ(f,g)`; `ρ(𝒞) := log_{|Σ|}|𝒞| / n`. `enc_𝒞`
denotes encoding time.

**Lemma 2.6 (Singleton [Sin64]).** `|𝒞| ≤ |Σ|^{n(1−δ_min(𝒞)+1/n)}`, i.e. `ρ ≤ 1 − δ_min + 1/n`.
Equality ⟺ **MDS**.

**Definition 2.7.** `𝒞 ⊆ Σⁿ` is **`𝔽`-additive** if `Σ = 𝔽^s` and `𝒞` is an `𝔽`-linear subspace; if
`s = 1` it is **`𝔽`-linear**.

**Definition 2.8 (the list).** `Λ(𝒞,δ,f) := {g ∈ 𝒞 : Δ(f,g) ≤ δ}`; `|Λ(𝒞,δ)| := max_f |Λ(𝒞,δ,f)|`.
Monotone: `δ₁<δ₂ ⟹ 0 ≤ |Λ(𝒞,δ₁)| ≤ |Λ(𝒞,δ₂)| ≤ |𝒞|`. `δ_min/2` is the **unique-decoding radius**.

**Definition 2.9 (interleaved code).**
`𝒞^{≡m} := {(u₁,…,u_m) : ∀i, u_i ∈ 𝒞} ⊆ (Σ^m)ⁿ` — an `m × n` matrix whose rows are codewords, read as
a length-`n` word over `Σ^m`. **A position is an error if any row disagrees** (joint, not product).
Trivially `|Λ(𝒞,δ)| ≤ |Λ(𝒞^{≡m},δ)| ≤ |Λ(𝒞,δ)|^m`.

**Lemma 2.10 ([GGR11]).** For `δ ∈ [0, δ_min(𝒞))`, set `η := δ_min(𝒞) − δ`, `b := ⌈δ/η⌉`,
`r := ⌈log(δ_min(𝒞)/η)⌉`. Then for every `m ≥ 1`:

> **`|Λ(𝒞^{≡m}, δ)| ≤ C(b+r, r) · |Λ(𝒞,δ)|^r`.**

The factor is **independent of `m`** but blows up as `δ → δ_min(𝒞)`.

### 2.4 Reed–Solomon and variants

**Definition 2.11 (RS).** `RS[𝔽,ℒ,k] := {f : ℒ → 𝔽 : ∃ f̂ ∈ 𝔽^{<k}[X], f̂|_ℒ = f}`; `n := |ℒ|`,
`ρ := k/n`. **`δ_min = (n−k+1)/n = 1 − ρ + 1/n`; RS meets Singleton, hence is MDS.**

**Definition 2.12 (smooth).** `ℒ ⊆ 𝔽` is **smooth** if it is a multiplicative **coset of a subgroup**
`H ⊆ 𝔽*` whose order is a power of two. *(Strictly more general than "the subgroup itself"; the
distinction is a scaling `y ↦ ay` and is WLOG for `Λ`.)* Motivation: quasi-linear FFT encoding.

**Definition 2.13 (interleaved RS).** `IRS[𝔽,ℒ,k,s] := (RS[𝔽,ℒ,k/s])^{≡s}` — encodes via `s` FFTs of
size `n/s` rather than one of size `n`.

**Definition 2.14 (admissible).** `ω ∈ 𝔽` is `(ℒ,s)`-admissible if for all `α,β ∈ ℒ`, `α·ω^i ≠ β` for
`0 ≤ i < s` (so each evaluation point appears once in a folded codeword).

**Definition 2.15 (folded RS, [GR08]).**
`FRS[𝔽,ℒ,k,s,ω] := {f : ℒ → 𝔽^s : ∃f̂ ∈ 𝔽^{<k}[X], f(x) = (f̂(x), f̂(xω), …, f̂(xω^{s−1}))}`.
`FRS[𝔽,ℒ,k,1,ω] = RS[𝔽,ℒ,k]`; encoding time equals that of an RS code of block length `n·s`.

### 2.5 Subspace-design codes

**Definition 2.16 ([GX13]).** `𝒞 : 𝔽^k → (𝔽^s)ⁿ` is a **`τ`-subspace-design code** if for every
`r ∈ ℕ` and every `𝔽`-linear subspace `A ⊆ 𝒞` with `dim A ≤ r`:
`(Σ_{i∈[n]} dim A_i)/n ≤ dim A · τ(r)`, where `A_i := {a ∈ A : a_i = 0^s}`.

**Lemma 2.17 ([GG25]).** A `τ`-subspace-design code of rate `ρ` has `min_r τ(r) ≥ ρ − 1/n`.

**Theorem 2.18 ([GK16]).** If `|𝔽| > n` and `𝒞` is folded RS `FRS[𝔽,ℒ,k,s,ω]`, or a univariate
multiplicity code `UM[𝔽,ℒ,k,s]` with `char(𝔽) > k`, then `𝒞` is `τ`-subspace-design for
`τ(r) = sρ/(s−r+1)` for `r ∈ [s]`, and `1` otherwise.

> **Consequence (stated by the paper): folded RS and univariate multiplicity codes achieve list
> decoding AND MCA *up to capacity*. The prize is specifically about the UNFOLDED Reed–Solomon
> code.**

### 2.6 Extension fields

**Definition 2.19.** `(𝔹,𝔽,e,ψ,φ)` is an **extension field presentation**: `ψ : 𝔹 ↪ 𝔽` an injective
field hom, `e = dim_𝔹 𝔽`, `φ : 𝔽 → 𝔹^e` a `𝔹`-linear isomorphism. **Systematic** if
`φ(ψ(x)) = (x,0,…,0)`.

**Definition 2.20 (extension code).** For linear `𝒞_𝔹 : 𝔹^k → 𝔹ⁿ`,
`𝒞_𝔽(v) := φ^{−1}(𝒞_𝔹(φ₁(v)), …, 𝒞_𝔹(φ_e(v)))`. Distances agree: `δ_min(𝒞_𝔹) = δ_min(𝒞_𝔽)`
([DP25, Thm 3.2]).

**Lemma 2.21 ([BCFW25], Lemma D.3).** For every `δ`: **`|Λ(𝒞_𝔽,δ)| = |Λ(𝒞_𝔹^{≡e},δ)|`** — the
extension code's list size is that of the `e`-interleaved base code.

---

## 3. LIST DECODING (§3)

The paper studies the **combinatorial** question only (most SNARKs do not need efficient decoding).
It points at [KR26] as a recent full survey.

### 3.1 Positive results

**Definition 3.1 (three Johnson bounds).**
- `J_{q,ℓ}(δ) = 1 − (1/q)·(1 − √(1 − (q/(q−1))·((ℓ−1)/ℓ)·δ))`
- `J_q(δ) = lim_{ℓ→∞} J_{q,ℓ}(δ) = 1 − (1/q)(1 − √(1 − (q/(q−1))δ))`
- `J(δ) = lim_{q→∞} J_q(δ) = 1 − √(1−δ)`

**Theorem 3.2 ([Joh62]).** For any `𝒞 ⊆ Σⁿ` with `|Σ| = q`: `|Λ(𝒞, J_{q,ℓ}(δ_min(𝒞)))| ≤ ℓ`.

**Corollary 3.3.** For every MDS code of rate `ρ` and every `η > 0`:
**`|Λ(𝒞, 1−√ρ−η)| ≤ 1/(2ηρ)`.**

*Algorithmics note:* Guruswami–Sudan [GS99] finds `Λ(𝒞, 1−√ρ−η, f)` in polynomial time whenever the
list is polynomial (deterministically, by [CHK25]). **Up to Johnson, combinatorial and algorithmic
list decoding of RS match.** Beyond Johnson the Johnson bound is tight for general/linear codes
([Gur02; GS03]) — but not for special families.

**Theorem 3.4 ([CZ25], Thm B.5).** For a `τ`-subspace-design code and every `η > 0`:
`|Λ(𝒞, 1 − τ(1/η) − η)| ≤ (1 − τ(1/η))/η`.

**Corollary 3.5 ([CZ25], Cor 2.21).** For `𝒞 = FRS[𝔽,ℒ,k,s,ω]` of rate `ρ`, any `η > 0` with
`1/η < s`:
`|Λ(𝒞, 1 − ρs/(s − 1/η + 1) − η)| ≤ (s(1−ρ) + 1 − 1/η)/(η(s + 1 − 1/η))`.
In particular `η ≥ √(3/s)` ⟹ `|Λ(𝒞, 1−ρ−η)| ≤ 1/η`.

**Random RS.** [BGM23] (exponential alphabet, list `(1−ρ−η)/η`, resolving a [ST20] conjecture), then
[GZ23] (polynomial alphabet), then:

**Theorem 3.6 ([AGL24], Thm 1.1).** For `ℓ ≥ 2`, `η ∈ (0,1)`, and `|𝔽| ≥ n + k·2^{10ℓ/η}`:
`Pr[ |Λ(𝒞, (ℓ/(ℓ+1))(1−ρ−η))| ≤ ℓ ] ≥ 1 − 2^{−ℓn}` where `ℒ` is a uniform `n`-subset of `𝔽` and
`𝒞 := RS[𝔽,ℒ,k]`. Taking `ℓ = 2(1−ρ−η)/η` gives `|Λ(𝒞, 1−ρ−η)| ≤ 2(1−ρ−η)/η` with probability
`1 − 2^{−2n(1−ρ−η)/η}` for `|𝔽| ≥ n + k·2^{20(1−ρ−η)/η²}`. See also [AGGLZ25]. A similar statement
holds for random linear codes.

### 3.2 Limitations

**Lemma 3.7 ([Eli57]).** For any code `𝒞 : Σ^k → Σⁿ`, `q := |Σ|`:
**`|Λ(𝒞,δ)| ≥ Vol_q(δ,n)/q^{n−k}`.** *(Proof: averaging — some `g` beats the mean, and the mean is
`Σ_{u∈𝒞} Vol_q(δ,n)/qⁿ`.)*

**Corollary 3.8.** For a rate-`ρ` code over an alphabet of size `q`:
**`|Λ(𝒞,δ)| ≥ q^{n(ρ−1+H_q(δ))} / √(8nδ(1−δ))`.** *(This is the "annealed"/Elias lower bound.)*
[DG25] refines the analysis. When `𝒞` is an extension code, Lemma 2.21 + Cor 3.8 applied to the base
code show superpolynomial list growth at a **smaller** distance.

**Theorem 3.9 ([ST20], Thm 1.2 — generalized Singleton).** For linear `𝒞 : 𝔽^k → 𝔽ⁿ` of rate `ρ`, if
`|Λ(𝒞,δ)| ≤ ℓ` then `|𝒞| ≤ |𝔽|^{n − ⌊((ℓ+1)/ℓ)·δn⌋}`; consequently
**`δ ≤ (ℓ/(ℓ+1))·(1−ρ)`.**

**Theorem 3.10 ([BDG24; AGL23]).** For constants `ℓ ≥ 2`, `ρ ∈ (0,1)` there is `α_{ℓ,ρ}` such that for
any `η > 0` and `n ≥ Ω_{ℓ,ρ}(1/η)`, any rate-`ρ` code with `|Λ(𝒞, (ℓ/(ℓ+1))(1−ρ−η))| ≤ ℓ` has
`|Σ| ≥ 2^{α_{ℓ,ρ}/η}`. **Hitting the generalized Singleton bound exactly requires exponential
alphabet.**

**Theorem 3.11 ([GLMRSW22], Thm 4.1).** Fix prime power `q`, `δ ∈ (0, 1−1/q)`, `ε ∈ (0,1)`. There is
`γ > 0` s.t. for `1 − h_q(δ) − γ < ρ < 1 − h_q(δ)` and large `n`, a uniformly random linear
`𝒞 ⊆ 𝔽_qⁿ` of rate `ρ` has `|Λ(𝒞,δ)| > ⌊h_q(δ)/(1 − h_q(δ) − ρ) − ε⌋` w.p. `1 − q^{−Ω(n)}`.

**Theorem 3.12 ([BKR06], Cor 2.2).** Fix `0 < α < β < 1`. For infinitely many prime powers `q` there
is `w : 𝔽_q → 𝔽_q` with, for `𝒞 := RS[𝔽_q,𝔽_q,⌊q^α⌋]`,
`|Λ(𝒞, 1−q^{β−1}, w)| ≥ q^{(α−β²)log q} = 2^{(α−β²)(log q)²}` — **superpolynomial in the block
length**, so no efficient list decoder exists for such RS codes. *Relies heavily on extension-field
structure; does not apply to prime fields.*

**Theorem 3.13 ([GHSZ02], Cor 20).** Fix `0 < α,β < 1`. For all large primes `p` there are
`𝒞 := RS[𝔽_p, 𝔽_p, ⌊p^α⌋]` and `w` with `|Λ(𝒞, 1 − ((1−β)/α)·p^{α−1}, w)| > Ω(p^{p^α·β/2})`.
**Prime-field version of the low-rate regime; slightly worse distance, far larger lists.**

**Theorem 3.14 ([JH01], Thm 2).** Fix `j ≥ 2`. For infinitely many prime powers `q ≡ 1 (mod j+1)`
there is `𝒞 := RS[𝔽_q,ℒ,k]` with `|ℒ| = j+1`, rate `ρ ≈ (j−1)/(j+1)`, and a word `w` with
`|Λ(𝒞, 1/(j+1), w)| > j`. **High-rate regime, prime fields included.**

**Theorem 3.15 ([KKH26]).** Let `ρ ∈ (0,1)`, `c ∈ ℕ` be constants. There exist an RS code
`𝒞 = RS[𝔽,ℒ,k]` of rate `ρ` and a word `w` with

> **`|Λ(𝒞, δ_min(𝒞) − O_{ρ,c}(1/log n), w)| ≥ n^c`.**

*(Proved in the paper as an asymptotic consequence of **Corollary C.6**: set `C := 2(c+1)/H₂(ρ)`,
`m := 2^{⌊s/C − log₂ s⌋}`, `n := ms`, `ℒ` the subgroup of size `n`, `k` with `|k−ρn| ≤ 1`,
`r := ⌈k/m⌉`; then Cor C.6 gives list `≥ C(s,r) = 2^{H₂(ρ)s − O_ρ(log s)} ≥ n^c`, with radius loss
`(rm−k+1)/n ≤ 1/s + 1/n = O_{ρ,c}(1/log n)`.)*

**Theorem 3.16 ([CW07]).** Fix `q`, `𝒞 := RS[𝔽_q,ℒ,k]`, `|ℒ| = n`. Let `t` be least with
`C(n,t)/q^{t−k} ≤ 1` and `δ := 1 − t/n`. A polynomial-time algorithm outputting `Λ(𝒞,δ,f)` for every
`f` yields a randomized polynomial-time discrete-log algorithm in `𝔽_{q^{t−k}}`. *The paper stresses
this is not a major obstruction here, since modern SNARKs do not need efficient list decoding.*

---

## 4. CORRELATED AGREEMENT CONJECTURES (§4)

### 4.1 Definitions

**Definition 4.1 (CA error).** For `𝔽`-additive `𝒞 ⊆ (𝔽^s)ⁿ` and `δ_fld ≤ δ_int`:

  `ε_ca(𝒞, δ_fld, δ_int) := max_{f₁,f₂} Pr_{γ←𝔽}[ Δ(f₁+γf₂, 𝒞) ≤ δ_fld ∧ Δ((f₁,f₂), 𝒞^{≡2}) > δ_int ]`.

`ε := δ_int − δ_fld` is the **proximity loss**; `ε = 0` is written `ε_ca(𝒞,δ)`.

**Remark 4.2.** `Δ(f,g) ∈ {0, 1/n, …, 1}`, so for `β,β' ∈ [0,1/n)`,
`ε_ca(𝒞,δ,δ+β) = ε_ca(𝒞,δ,δ+β') = ε_ca(𝒞,δ)`.

**Definition 4.3 (MCA error).**

  `ε_mca(𝒞,δ) := max_{f₁,f₂} Pr_{γ←𝔽}[ ∃S ⊆ [n], |S| ≥ (1−δ)n : Δ_S(f₁+γf₂, 𝒞) = 0 ∧ Δ_S((f₁,f₂), 𝒞^{≡2}) > 0 ]`.

**Remark 4.4.** An MCA-with-proximity-loss variant is conceivable but is **not** defined in this paper.

**Fact 4.5.** `ε_pg(𝒞,δ) ≤ ε_ca(𝒞,δ) ≤ ε_mca(𝒞,δ)`. **The converses (pg ⟹ CA, CA ⟹ MCA) are
unknown.**

**Lemma 4.6 ([ACFY25], Lemma 4.10).** For `δ < δ_min(𝒞)/2`: **`ε_mca(𝒞,δ) = ε_ca(𝒞,δ)`** — CA and MCA
coincide inside the unique-decoding radius. (Stated for linear codes; the same proof gives
`𝔽`-additive.)

**Theorem 4.7 ([Jo26]).** For any `𝔽`-additive `𝒞`, `t ∈ ℕ`, `δ ∈ (0,1)`:

> **`ε_mca(𝒞^{≡t}, δ) = ε_mca(𝒞, δ)`** — *interleaving is exactly free for MCA.* (This resolved a
> previous open question in the document.)

### 4.2 Positive results

**Theorem 4.8 ([AHIV17], App. A).** Any linear code, `δ ≤ δ_min(𝒞)/3`:
`ε_mca(𝒞,δ) = ε_ca(𝒞,δ) ≤ (nδ+1)/|𝔽|`.

**Theorem 4.9 (RS up to unique decoding).** `𝒞 := RS[𝔽,ℒ,k]` of rate `ρ`, `δ_fld ≤ (1−ρ)/2 < δ_min/2`:
1. **[BCIKS20, Thm 1.4]:** `ε_mca(𝒞,δ_fld) = ε_ca(𝒞,δ_fld) ≤ n/|𝔽|`.
2. **[BCHKS25, Thm 1.3]:** for `δ_min(𝒞)/3 ≤ δ_fld < δ_int`,
   `ε_ca(𝒞,δ_fld,δ_int) ≤ max( (1−ρ−δ_fld)/(δ_fld(1−ρ−2δ_fld)|𝔽|), δ_int/((δ_int−δ_fld)|𝔽|) )`.

**Remark 4.10.** Using Remark 4.2 with `δ_int − δ_fld = γ/n` (`γ < 1`) gives
`ε_mca(𝒞,δ_fld) = ε_ca(𝒞,δ_fld) ≤ max( (1−ρ−δ_fld)/(δ_fld(1−ρ−2δ_fld)|𝔽|), (nδ_fld+γ)/(γ|𝔽|) )`; item
2 beats item 1 whenever `(1−ρ−δ_fld)/(δ_fld(1−ρ−2δ_fld)|𝔽|) < n/|𝔽|`.

**General linear codes, list-decoding regime.** MCA holds up to the **"1.5 Johnson bound"**
`δ < 1 − ∛(1−δ_min(𝒞))` — first [BKS18], improved by [BGKS20; Zei24; GKL24; BCGM25]:

**Theorem 4.11.** For linear `𝒞 ⊆ 𝔽ⁿ`, `η > 0`, `δ ≤ 1 − ∛(1−δ_min(𝒞)) + η`:
- **[GKL24, Thm 3]:** `ε_mca(𝒞,δ) ≤ ((n+6)/η + 2/(η(∛(1−δ_min+η) − √(1−δ_min+η))))·(1/|𝔽|) = O(n/(η|𝔽|))`.
- **[BGKS20, Lemma 3.2]:** `ε_ca(𝒞, δ_fld=δ, δ_int=δ+η) ≤ 2/(η²|𝔽|)`.

[BCGM25] extends MCA for all linear codes to the generalized experiment `f₀ + G(γ)·f₁` for a large
class of **polynomial generators** `G` (and to `Σ_i G_i(γ)f_i`).

**Theorem 4.12 ([BCHKS25], Thm 4.6).** `𝒞 := RS[𝔽,ℒ,k]` of rate `ρ`, `ρ⁺ := ρ + 1/n`, `η > 0`,
`δ < 1 − √(ρ⁺) − η`:

  `ε_mca(𝒞,δ) ≤ (1/|𝔽|)·[ ((2(m+½)^5 + 3(m+½)δρ⁺)/(3ρ⁺^{3/2}))·n + (m+½)/√(ρ⁺) ] = O_ρ(n/(η^5|𝔽|))`,
  where `m = max{⌈√(ρ⁺)/(2η)⌉, 3}`.

*(Chain of RS improvements: [BKS18] double-Johnson → [BCIKS20] Johnson `1−√ρ` → error improved in
[BCHKS25; Hab25].)*

**Theorem 4.13 ([GG25], Cor 4.9).** For a `τ`-subspace-design code and `t ∈ ℕ`:
`ε_mca(𝒞, 1 − τ(t+1) − 3/(2t)) ≤ (tn + 4t²)/|𝔽|`.

**Theorem 4.14 ([GG25], Cor 4.10).** For `𝒞 := FRS[𝔽,ℒ,k,s,ω]` with `s > 16η^{−2}`:
`ε_mca(𝒞, 1−ρ−η) ≤ 2n/(η|𝔽|) + 24/(η³|𝔽|) = O(n/(η|𝔽|) + 1/(η³|𝔽|))` — **MCA up to capacity for
folded RS.** A subset of [GG25]'s results was independently obtained by [JLR26].

**Theorem 4.15 ([GG25], Thm 5.15 — random RS to capacity).** There is `c₁` such that for every `n`,
`η ∈ (0,1)`, `ρ ∈ (0,1)` with `η > c₁ n^{−1/9}`, there is `c₂` such that for every prime field
`𝔽 = 𝔽_p` with `p > c₂ n`:
`Pr[ ε_mca(𝒞, 1−ρ−η) ≤ (2n(1−ρ) + O(1/η⁴))/(η|𝔽|) ] ≥ 2/3` over `ℒ ←` uniform `n`-subset of `𝔽`,
`𝒞 := RS[𝔽,ℒ,ρn]`. A similar statement with smaller error holds for random linear codes. *The paper
notes MCA does not appear to be a "local property", so these do not transfer black-box to explicit
RS codes.*

### 4.3 Limitations

**Lemma 4.16 (MCA error is linear in `n`).** For linear `𝒞 : 𝔽^k → 𝔽ⁿ` and `δ ∈ (0, δ_min(𝒞))`:

> **`ε_mca(𝒞,δ) ≥ min( ⌊δn⌋/|𝔽|, 1 )`.**

*Proof sketch (given in full in the paper): let `m := ⌊δn⌋`, `r := min{m,|𝔽|}`; fix an information set
`I`; by Singleton `m ≤ n−k`, so choose `D ⊆ [n]∖I` with `|D| = r` and distinct `(γ_x)_{x∈D}`. Set
`f₂ = 1_D`, `f₁ = −Σγ_x 1_{x}`. For each `x ∈ D`, `S_x := ([n]∖D) ∪ {x}` has `|S_x| ≥ (1−δ)n` and
`f₁+γ_x f₂` vanishes on `S_x`, while no codeword pair agrees with `(f₁,f₂)` on `S_x` (any `u₂` agreeing
with `f₂` on `S_x` vanishes on `I`, hence is `0`, contradicting `u₂(x)=1`). So `r` challenges are bad.*
**Analogous statements for distance preservation / `ε_ca` are known only in the unique-decoding
regime ([BCGM25, App. B]); this MCA limitation holds all the way to capacity.**

**Theorem 4.17 ([KKH26]).** For every `c > 0` and rate `ρ ∈ (0, 1/2)` there is a power of two `n` and
an RS code `𝒞 := RS[𝔽,ℒ,k]` of rate `ρ`, with **`|𝔽| = poly(n)` prime and `ℒ` smooth, `|ℒ| = n`**,
such that

> **`ε_ca(𝒞, 1 − ρ − Θ(1/log n)) ≥ n^c/|𝔽|`.**

**The theorem covers exactly the deployed setting (prime fields, smooth domains): distance from
capacity must be `Ω(1/log n)` for general asymptotic statements.** A variant was shown under a
conjecture in [BCHKS25], later proven and improved by [KKH26]; see also [CGHLL26; Kam26].

**Theorem 4.18 ([CS25], Thm 3).** `𝒞 := RS[𝔽,ℒ,k]` of rate `ρ`, `𝔹 ⊆ 𝔽` fields, `ℒ ⊆ 𝔹`, `n := |ℒ|`,
`δ ∈ (0,1−ρ)`:
`ε_ca(𝒞,δ) ≥ 1 − ( |𝔽|·|𝔹|^{n(1−ρ−δ)}·g(δ(1−δ)n²/|𝔹|) ) / C(n,δn)`, where
`g(x) = exp(x)` for `x ≤ 3/2` and `g(x) = exp(2√x)/√(2π⌊√x⌋)` otherwise.
Interpretation (Stirling): the bound is close to 1 once
`H_{|𝔹|}(δ) ≳ 1 − ρ + (log_{|𝔹|}|𝔽| + log_{|𝔹|} g(δ(1−δ)n²/|𝔹|))/n` — **roughly the same distance
Corollary 3.8 gives on the base code.**

**Theorem 4.19 ([BCHKS25], Cor 1.7 — the jump at Johnson).** Fix `ε > 0`, `δ = 15/16`. For all `𝔽` of
characteristic 2 there is `𝒞 := RS[𝔽,ℒ,k]` with `n = |𝔽|^{(1+ε)/2}` and `δ_min(𝒞) = 15/16` such that
`ε_ca(𝒞, δ_fld = J(δ_min), δ_int = J(δ_min) + 1/8 + 1/n) ≥ n^{2(1−ε)}/|𝔽|`.
**So exactly at Johnson the CA (hence MCA) error is `≥ Ω(n²/|𝔽|)`, against `≤ O_ρ(n/(η^5|𝔽|))` just
below it (Thm 4.12).** *Characteristic 2 only — leaves prime fields over smooth domains open.*

**Lemma 4.20 ([DG25], Thm 2.5).** For linear `𝒞 ⊆ 𝔽ⁿ` with covering radius
`δ' = max_u Δ(u,𝒞)`, and every `δ ∈ (0,δ')`:
**`ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]`** — *the CA error is at least (roughly) the
probability that a random word is `δ`-close.* Used by both [DG25] and [CS25] for lower bounds.

### 4.4 Line-decoding

**Definition 4.21 ([GG25], Def 3.1).** `𝒞 ⊆ (𝔽^s)ⁿ` is **`(δ,α,β)` line-decodable** if for every
`f₁,f₂` and every `U : 𝔽 → 𝒞`, whenever `Pr_{γ←𝔽}[Δ(f₁+γf₂, U(γ)) ≤ δ] ≥ α`, there exist `u₁,u₂ ∈ 𝒞`
with `Pr_{γ←𝔽}[U(γ) = u₁ + γu₂] ≥ β`. (Generalizes to curves: *curve-decoding*. Haböck's
"collinearity of proximates" [Hab24; Hab25] is a similar independent notion.)

**Theorem 4.22 ([GG25], Thm 3.5).** If `𝒞` is `(δ, α, (n+1)/|𝔽|)` line-decodable then
**`ε_mca(𝒞,δ) ≤ α`.** Better MCA bounds follow if the code is also list decodable.

Line decoding is *stronger* than MCA, already yields new MCA bounds, and can substitute for MCA
directly in some IOP constructions [Hab24]. See [CGHLL26, App. A] for further discussion and stated
conjectures. **The paper names this as one concrete route into the grand MCA challenge.**

---

## 5. CONNECTIONS BETWEEN LIST DECODING AND CA (§5)

The motivating question: *do the two grand challenges collapse into one?* **Currently open.** Two
directions matter: list decoding ⟹ CA would let one focus on list bounds; CA ⟹ list decoding would
make list bounds a necessary precondition.

**Theorem 5.1 ([GCXK25], Thm 3 — list decoding ⟹ MCA).** For linear `𝒞 ⊆ 𝔽ⁿ` and `δ,η ∈ (0,1)`, if
`|Λ(𝒞,δ)| ≤ L` then
**`ε_mca(𝒞, 1 − √(1−δ) + η) ≤ (L²δn + 1/η)/|𝔽| = O_δ(L²n/(η|𝔽|))`.**
Implicit in [BKS18]'s techniques; explicit here, and extends to MCA. Via Cor 3.3 it gives MCA up to
"2 Johnson bounds" for all codes; via Thm 3.6 it gives MCA for random RS up to Johnson.
**Removing the square-root proximity loss would reestablish all known results — but cannot hold in
general (Thm 5.4). The open question must be rephrased for special cases.**

**Theorem 5.2 ([BCHKS25], Thm 1.9 — CA ⟹ list decoding).** `𝒞 := RS[𝔽,ℒ,k]` of rate `ρ`,
`δ ∈ (0,1−ρ)`. If `ε_ca(𝒞, δ_fld = δ + 2/n, δ_int = 1 − ρ − 1/n) < 1/(2n)` then **`|Λ(𝒞,δ)| < |𝔽|`.**

**Theorem 5.3 ([CS25], Thm 2).** `𝒞 := RS[𝔽,ℒ,k]`, `𝒞⁺ := RS[𝔽,ℒ,k+1]`, `|ℒ| = n`. For
`δ ∈ (0,δ_min(𝒞))` and `η ∈ [0,1)`, if `ε_ca(𝒞,δ) ≤ η(1/k − n/(k|𝔽|))` then
**`|Λ(𝒞⁺,δ)| ≤ (|𝔽|/(1−η))·ε_ca(𝒞,δ)`.**

> **Together: to show CA with very small error one must first show list-decoding bounds of roughly
> the field size. Once the list size is large compared to `|𝔽|`, the CA error cannot be small.**

**Theorem 5.4 ([BGKS20], Lemma 3.3 — a separation).** For all `𝔽` of characteristic 2, the code
`𝒞 := RS[𝔽,𝔽,|𝔽|/8]` (rate `ρ = 1/8`) has
**`ε_ca(𝒞, 1 − ρ^{1/3}) ≥ 1 − 1/|𝔽|`** (also with proximity loss `δ_fld = 1−ρ^{1/3}`,
`δ_int = 1−ρ^{2/3}`).
Yet at distance `0.55` the Johnson bound gives list size `≈ 40`, a field-independent constant. **So
list decodability does not tightly imply CA.** *Caveat the paper emphasizes:* this code is
**full-domain** (`ℒ = 𝔽`); in the SNARK setting `|𝔽| ≫ n`, so the implication may still hold there.

---

## 6. THE TOY PROBLEM (§6)

A minimal protocol reproducing the analysis difficulties of [ACFY25; NA25; BCFW25]; distinct from the
[Sta21] toy problem analyzed in [BCHKS25]. Preliminaries (IORs) in Appendix A.

### 6.1 Protocol

**Definition 6.1 (toy relation).** For `ℓ ∈ ℕ` and `𝔽`-additive `𝒞 : 𝔽^k → (𝔽^s)ⁿ`:
`R^ℓ_𝒞 := { ((v,μ), F, 𝗙) : F = 𝒞^{≡ℓ}(𝗙) ∧ 𝗙·v = μ }` with `v ∈ 𝔽^k`, `μ ∈ 𝔽^ℓ`,
`F : [n] → 𝔽^{ℓs}`, `𝗙 ∈ 𝔽^{ℓ×k}`. The protocol takes `ℓ = 2`.

**Construction 6.2 (`T[𝒞,t]`).** Verifier has `x = (v,μ₁,μ₂)` and oracle access to `f₁,f₂`; honest
prover also has `(𝗳₁,𝗳₂)` with `⟨𝗳_i,v⟩ = μ_i`, `f_i = 𝒞(𝗳_i)`.
1. `V` samples and sends `γ ← 𝔽`.
2. `P` sends `𝗴 ∈ 𝔽^k` (honestly `𝗳₁ + γ𝗳₂`).
3. `V` samples `x₁,…,x_t ← [n]`.
Decision: `g := 𝒞(𝗴)`; check `⟨𝗴,v⟩ = μ₁ + γμ₂` and `g(x_i) = f₁(x_i) + γ f₂(x_i)` for `i ∈ [t]`.

**Argument size** after [BCS16] compilation, `|H|` the Merkle digest size in bits:

> **`2t·(|H|·log n + s·log|𝔽|)` bits`  (1)`**, with `|H| ≥ 2λ` for `λ` bits of security. (Ignores the
> `k log|𝔽|` cost of `𝗴`; ignores Merkle path pruning, which would give `≈ t(|H|(log n − log t) + s log|𝔽|)`.)

### 6.2 Soundness

**Definition 6.3 (relaxed relation).**
`R̃^ℓ_{𝒞,δ} := { (x, y, (w,y*)) : Δ(y,y*) ≤ δ ∧ (x,y*,w) ∈ R^ℓ_𝒞 }`.

**Definition 6.4 / Lemma 6.5 ([GRS12]).** Erasure correction: a deterministic `E_𝒞` recovering the
unique codeword from `< δ_min(𝒞)n` erasures, else `⊥`. Every additive code supports it with
`ecor_𝒞 = O((sn)³)`.

**Lemma 6.6.** For `δ ∈ (0,δ_min(𝒞))`, `T[𝒞,t]` has knowledge soundness w.r.t. `R̃²_{𝒞,δ}` with
extraction time `O(enc_𝒞 + ecor_𝒞)` and error

> **`ε_mca(𝒞,δ) + |Λ(𝒞^{≡2},δ)|/|𝔽| + (1−δ)^t`.**

`|Λ(𝒞^{≡2},δ)| ≤ |Λ(𝒞,δ)|²` always, and may be tighter via Lemma 2.10. **This is the formula that
makes both grand challenges the right questions.**

**Remark 6.7.** The soundness argument relies heavily on **mutual** correlated agreement — CA alone
does not suffice.

**Lemma 6.8.** Same protocol, **round-by-round** knowledge soundness w.r.t. `R̃²_{𝒞,δ}` with errors
`( ε_mca(𝒞,δ) + |Λ(𝒞^{≡2},δ)|/|𝔽| , (1−δ)^t )`.

**Construction 6.9 (the reduction, no spot checks).** `V` sends `γ ← 𝔽`; outputs new instance
`x* := (v, μ₁+γμ₂)`, `y* := f₁ + γf₂`; honest `w* := 𝗳₁ + γ𝗳₂`.

**Lemma 6.10.** Construction 6.9 has knowledge soundness from `R̃²_{𝒞,δ}` to `R̃¹_{𝒞,δ}` with error
**`ε_mca(𝒞,δ) + |Λ(𝒞^{≡2},δ)|/|𝔽|`.**

**Definition 6.11 (winning set).** `Ω^{v,μ₁,μ₂}_{f₁,f₂} := { γ ∈ 𝔽 : (f₁+γf₂) ∈ R̃¹_{𝒞,δ}[v, μ₁+γμ₂] }`.
The soundness error of Construction 6.9 is exactly `max_{x,y} |Ω^x_y|/|𝔽|` subject to
`Δ(y, R²_𝒞[x]) > δ`.

### 6.3 Attacks

**Lemma 6.12 (list-decoding lower bound on soundness).** If `|Λ(𝒞^{≡2},δ)| < |𝔽|`, the soundness error
of Construction 6.9 from `R̃²_{𝒞,δ}` to `R̃¹_{𝒞,δ}` is at least

> **`|Λ(𝒞^{≡2},δ)| / (|𝔽| + 2|Λ(𝒞^{≡2},δ)|)`.**

*Mechanism: once `γ` is fixed the adversary picks whichever nearby codeword in the list is most
convenient. Proof uses a random `v` and Claim B.1 to separate the list's message-images. A similar
observation for codes over extension fields appeared in [FS25].*

**Claim B.1 (Appendix B).** For finite `S,T` and a distribution `Φ` on functions `S → T` that is
pairwise-separating, some `φ` in the support has a large image — the counting step behind Lemma 6.12.

**Lemma 6.13 (CA lower bound on soundness).** The soundness error of Construction 6.9 from
`R̃²_{𝒞,δ}` to `R̃¹_{𝒞,δ}` is at least **`ε_ca(𝒞,δ)`**.

**Remark 6.14.** Lemma 6.13 lower bounds by `ε_ca`, while Lemma 6.10 upper bounds by `ε_mca ≥ ε_ca`.
**No attack reaching `ε_mca` is currently known** (assuming `ε_mca > ε_ca`), and the attack does not
exploit `x = (v,μ₁,μ₂)` at all — exploiting clever `x` might sharpen it.

### 6.4 Concrete parametrizations

Setting: `𝔽` a **sextic extension of `𝔹 = 𝔽_q`, `q = 2^31 − 2^24 + 1` (KoalaBear)**;
**`k = 2^20`, `s·n = 2^21` so `ρ = 1/2`; `t = 128`.** When input messages live over `𝔹` and share the
Merkle tree, (1) becomes `128·(256·log n + 2·31·s)` bits, minimized at `n = 2^18`, `s = 2^3` →
**79.75 KiB**.

**6.4.1 Interleaved RS.** `𝒞 := IRS[𝔽,ℒ,k,s]`, `𝒞_𝔹 := IRS[𝔹,ℒ,k,s]`; `ℒ ⊆ 𝔹` smooth. Using Thm 4.7
(interleaving is MCA-free) + Thm 4.12, and Thm 3.2 for the list, the round-by-round errors of
Construction 6.2 are bounded by
`min_{η} ( (2m⁵+3mδρ)/(2^165 s) + m/2^{185.5} + 2^{−186.5}/η , (1/√2 + η)^t )`
with `δ = 1−√ρ−η`, `m = max{⌈√ρ/(2η)⌉,3} + ½`.
**Because `(1/√2)^{128} = 2^{−64}`, this analysis provably delivers at most 64 bits of security.**
E.g. `s = 20` gives `≈ (2^{−71.5}, 2^{−64.00})`.

**6.4.2 Folded RS.** The alternative instantiation, where MCA up to capacity is available (Thm 4.14)
but the alphabet grows. **Table 9** gives, for the folded instantiation, the smallest `δ*` at which
the **Elias lower bound (Cor 3.8)** already proves soundness error `≥ 2^{−128}`:

| `s` | `δ*` | bits (`t=128`) | `t` | size |
|---|---|---|---|---|
| `2^0` | 0.468 | `2^{−116.49}` | 141 | 93.6 KiB |
| `2^1` | 0.484 | `2^{−122.14}` | 135 | 86.4 KiB |
| `2^2` | 0.492 | `2^{−125.05}` | 132 | 82.4 KiB |
| `2^3` | 0.496 | `2^{−126.52}` | 130 | 81.0 KiB |
| `2^4` | 0.498 | `2^{−127.26}` | 129 | 84.2 KiB |
| `2^5` | 0.499 | `2^{−127.63}` | 129 | 95.7 KiB |
| `2^6` | 0.499 | `2^{−127.81}` | 129 | 123.0 KiB |
| `2^7` | 0.500 | `2^{−127.91}` | 129 | 181.4 KiB |
| `2^8` | 0.500 | `2^{−127.95}` | 129 | 302.3 KiB |
| `2^9` | 0.500 | `2^{−127.98}` | 129 | 548.2 KiB |
| `2^{10}` | 0.500 | `2^{−127.99}` | 129 | 1.02 MiB |
| `2^{11}` | 0.500 | `2^{−127.99}` | 129 | 1.99 MiB |
| `2^{12}` | 0.500 | `2^{−128.00}` | 129 | 3.94 MiB |

*(Table 9 is the paper's own "how far can `δ` possibly go" ceiling at `ρ = 1/2`, derived purely from
the Elias/annealed count. The argument-size column is why larger `s` does not pay.)*

---

## 7. RELATED PROBLEMS AND PROMISING DIRECTIONS (§7)

Six named open directions, verbatim in substance:

1. **MCA for non-polynomial codes.** Linear-time-encodable families (expander, turbo, sketched;
   [BCGGHJ17; BCG20; BCL22; GLSTW23; BCFRRZ25; BMMS25a; BCFW25; BMMS25b; BFRW25]) currently only
   have the *general linear code* bounds, far weaker than RS. Many are non-explicit, so the
   techniques would likely differ. [GG25] shows random LDPC and AEL codes have MCA up to capacity.
2. **Characterization of degenerate codes.** Some general-linear-code bounds are tight, but the
   witnesses are degenerate. Which codes are "well behaved" is open-ended.
3. **The effect of interleaving.** Lemma 2.10 and Theorem 4.7 tie `𝒞^{≡s}` to `𝒞`, but the
   list-decoding factor **grows exponentially as `δ → δ_min(𝒞)`**. *"We do not know whether this bound
   is tight in general; are there linear codes for which Lemma 2.10 is met with equality for all
   `δ ∈ (0,δ_min(𝒞))`?"* Proposed: settle tightness, and derive better bounds for specific families.
4. **Improved parameters for subspace-design codes.** [CZ25; GG25] give capacity-regime properties
   but need alphabet `s = O(1/η²)` for `δ = δ_min − η`, and §6.4 shows the alphabet growth **eats the
   argument-size gain**. **[BCDZ26, Thm 1.11] shows the quadratic alphabet dependency is inherent
   over algebraically closed fields**, so any improvement must exploit finite-field structure;
   conversely a universal barrier would rule the route out.
5. **MCA for univariate powers.** Beyond `f₀ + γf₁`: curve MCA for `Σ_{i=0}^ℓ γ^i f_i`. [BCGM25]:
   a code with MCA for both affine and univariate combinations has MCA for **every** polynomial
   generator. Which codes have both is open.
6. **Derandomizing the Reed–Solomon results.** Theorem 4.15 gives capacity-regime properties for a
   *random* `ℒ`. Can one impose structure on `ℒ` and keep them?

---

## 8. APPENDICES

### A. Additional preliminaries

**A.1 Interactive oracle reductions.** A relation is a set of triples `(x,y,w)` — explicit instance,
implicit instance, witness. A public-coin **IOR of proximity** from `R` to `R'` [BCGGRS19; BMNW25]
generalizes IOPs [BCS16; RRR16]: `k` rounds of prover strings `π_i` and uniform verifier messages
`ρ_i`, then queries to `y, π₁,…,π_k`, then either reject or output a new instance `(x', y')`.
**Definition A.1** completeness; **Remark A.2** an IOP is an IOR to the trivial relation;
**Definition A.3** knowledge soundness (with extraction time); **Definition A.5** round-by-round
knowledge soundness (state function + transition probabilities).

**A.2 Univariate multiplicity codes.** **Definition A.6** the `s`-th order derivative/Hasse-derivative
vector of `f̂ ∈ 𝔽^{<k}[X]` for `char(𝔽) ≥ k`; **Definition A.7 ([GW13; KSY14])** `UM[𝔽,ℒ,k,s]`, the
code of those vectors on `ℒ`, requires `char(𝔽) ≥ k` and `|𝔽| ≥ n`.

### B. Omitted claim

**Claim B.1.** For finite `S,T` and a distribution `Φ` on functions `S → T` with
`Pr_φ[φ(a)=φ(b)] ≤ 1/|T|` for distinct `a,b`, there exists `φ` in the support with
`|φ(S)| ≥ |T||S|/(|T| + 2|S|)`-ish — the pigeonhole behind Lemma 6.12's `|𝔽|·|Λ|/(|𝔽|+2|Λ|)`.

### C. Concrete restatements of [KKH26] — **the constructive lower-bound machinery**

This appendix is the paper's own explicit list-decoding **construction**, and is the most directly
program-relevant part of the document.

**Setup (C.1).** For `f₀,f₁` and `𝒞`, `Λ_F` collects the `γ ∈ 𝔽` with `Δ(f₀+γf₁,𝒞) ≤ 1 − r/s`.

**Lemma C.2 ([KKH26], Lemma 1).** Let `G ≤ 𝔽_q*` be a multiplicative subgroup of a **prime** field
with `|G| = s` a power of two. If `q > s^{s/2}` then for any `1 ≤ r ≤ s/2`, letting `F = C(s,r)` [the
family of `r`-subsets] and `Λ_F := {Σ_{α∈S} α : S ∈ F}`:

> **`|Λ_F| ≥ 2^r · C(s/2, r)`.**

Stronger versions with weaker requirements on `q` exist in [KKH26] but, per the authors, **do not
apply to the RS codes of §6.4**.

**Definition C.3 ((G,r,q)-useful family).** For `0 ≤ q < r`, a family `F` is **`(G,r,q)`-useful** if
there exist `λ₁,…,λ_q ∈ 𝔽` such that every `S ∈ F` satisfies `S ⊆ G`, `|S| = r`, and for each
`i ∈ [q]`: `Σ_{A⊆S, |A|=i} Π_{α∈A} α = λ_i`. *(I.e. the first `q` elementary symmetric functions of
`S` are pinned.)*

**Claim C.4.** For `F` a `(G,r,q)`-useful family with `λ₀ := 1`, every `S ∈ F` has
`V̂_S(Y) := Π_{α∈S}(Y−α) = Σ_{i=0}^{q} (−1)^i λ_i Y^{r−i} + p_S(Y)` with `deg p_S ≤ r−q−1`.

**Lemma C.5 (the construction).** Let `ℒ ⊆ 𝔽` be smooth with `n := |ℒ|`; `n = m·s`;
`ψ : x ↦ x^m` mapping `ℒ` onto the smooth subgroup `G` of size `s`; `F` a `(G,r,q)`-useful family;
`k` with `(r−q−1)m < k ≤ rm`. Then for `𝒞 := RS[𝔽,ℒ,k]` there is a word `f ∈ 𝔽^ℒ` with

> **`|Λ(𝒞, 1 − r/s, f)| ≥ |F|`.**

*Proof (the paper's, in full): take `f(x) := Σ_{i=0}^{q} (−1)^i λ_i x^{(r−i)m}`. For any `h ∈ 𝒞`,
`f−h` has degree `≤ rm` and is nonzero (since `k ≤ rm`), so `Δ(f,𝒞) ≥ 1 − rm/n = 1 − r/s`. For each
`S ∈ F` set `u_S(x) := V̂_S(x^m) − f(x)`; by Claim C.4 `deg u_S ≤ (r−q−1)m < k`, so `u_S ∈ 𝒞`, and
`u_S − f = V̂_S(x^m)` vanishes exactly on the `|S|·m = rm` points with `ψ(x) ∈ S`. Hence
`Δ(f,u_S) = 1 − r/s` for every `S`, and `S ≠ S' ⟹ u_S ≠ u_{S'}`.*

**Corollary C.6 (all `r`-subsets).** `𝒞 := RS[𝔽,ℒ,k]`, `ℒ` smooth of size `n = ms`, `1 ≤ r < s`,
`(r−1)m < k ≤ rm`. Then

> **`|Λ(𝒞, δ_min(𝒞) − (rm−k+1)/n)| ≥ C(s, r)`.**

*Proof: take `F` = **all** `r`-subsets of `G`; this is **vacuously** a `(G,r,0)`-useful family (no
symmetric-function condition), and `1 − r/s = δ_min(𝒞) − (rm−k+1)/n`.*

**Corollary C.7 (antipodal pairs).** Same, with `s` **even** and the weaker degree window
`(r−2)m < k ≤ rm`. Then

> **`|Λ(𝒞, δ_min(𝒞) − (rm−k+1)/n)| ≥ C(s/2, r/2)` if `r` is even, `C(s/2−1, (r−1)/2)` if `r` is odd.`**

*Proof: `s` even ⟹ `α ∈ G ⟺ −α ∈ G`. Partition `G` into antipodal pairs. For `r = 2t` take all
unions of `t` pairs (common sum `0`); for odd `r`, unions of `(r−1)/2` pairs plus a fixed element.
Both are `(G,r,1)`-useful families, so Lemma C.5 applies with the wider degree window.*

> **The trade in Appendix C, stated plainly:** Corollary C.6 has the **larger count** `C(s,r)` but
> the **narrower degree window** `(r−1)m < k ≤ rm` (a `(G,r,0)` family, only `λ₀` pinned).
> Corollary C.7 has the **smaller count** `≈ C(s/2,r/2)` but a **degree window twice as wide**
> (a `(G,r,1)` family — pinning the sum buys one more degree of freedom in `k`).

---

## 9. CITATION KEY (works cited above)

`[ACFY25]` Arnon–Chiesa–Fenzi–Yogev, *WHIR*, EUROCRYPT'25 · `[AGGLZ25]` Alrabiah–Guo–Guruswami–Li–Zhang, Adv. Combin. 2025 · `[AGL23]` Alrabiah–Guruswami–Li, arXiv 2308.13424 · `[AGL24]` Alrabiah–Guruswami–Li, STOC'24 · `[AHIV17]` Ames–Hazay–Ishai–Venkitasubramaniam, *Ligero*, CCS'17 · `[BCDZ26]` Brakensiek–Chen–Dhar–Zhang, STOC'26 · `[BCFRRZ25]` Brehm–Chen–Fisch–Resch–Rothblum–Zeilberger, *Blaze*, EUROCRYPT'25 · `[BCFW25]` Bünz–Chiesa–Fenzi–Wang, *Linear time accumulation schemes*, ePrint 2025/753 · `[BCG20]` Bootle–Chiesa–Groth, TCC'20 · `[BCGGHJ17]` Bootle et al., ASIACRYPT'17 · `[BCGGRS19]` Ben-Sasson–Chiesa–Goldberg–Gur–Riabzev–Spooner, TCC'19 · `[BCGM25]` Bordage–Chiesa–Guan–Manzur, ePrint 2025/2051 · `[BCHKS25]` Ben-Sasson–Carmon–Haböck–Kopparty–Saraf, *On Proximity Gaps for RS Codes*, ePrint 2025/2055 · `[BCIKS20]` Ben-Sasson–Carmon–Ishai–Kopparty–Saraf, *Proximity Gaps for RS Codes*, FOCS'20 · `[BCL22]` Bootle–Chiesa–Liu, EUROCRYPT'22 · `[BCS16]` Ben-Sasson–Chiesa–Spooner, TCC'16-B · `[BDG24]` Brakensiek–Dhar–Gopi, IEEE-IT 70(10) · `[BFRW25]` Bünz–Fenzi–Rothblum–Wang, *TensorSwitch*, ePrint 2025/2065 · `[BGKS20]` Ben-Sasson–Goldberg–Kopparty–Saraf, *DEEP-FRI*, ITCS'20 · `[BGM23]` Brakensiek–Gopi–Makam, STOC'23 · `[BKR06]` Ben-Sasson–Kopparty–Radhakrishnan, FOCS'06 · `[BKS18]` Ben-Sasson–Kopparty–Saraf, CCS'18 · `[BMMS25a/b]` Baweja–Mishra–Mopuri–Shtepel, ePrint 2025/737, 2025/1588 · `[BMNW25]` Bünz–Mishra–Nguyen–Wang, *Arc*, CRYPTO'25 · `[CFW26]` Chiesa–Fenzi–Weissenberg, ePrint 2026/391 · `[CGHLL26]` Carmon–Goldberg–Haböck–Lerer–Lesokhin, *S-two Whitepaper*, ePrint 2026/532 · `[CHK25]` Chatterjee–Harsha–Kumar, ECCC TR25-170 · `[CS25]` Crites–Stewart, *On RS Proximity Gaps Conjectures*, ePrint 2025/2046 · `[CW07]` Cheng–Wan, SICOMP 37(1) · `[CY24]` Chiesa–Yogev, *Building Cryptographic Proofs from Hash Functions* · `[CZ25]` Chen–Zhang, STOC'25 · `[DG25]` Diamond–Gruen, ePrint 2025/2010 · `[DP25]` Diamond–Posen, EUROCRYPT'25 · `[Eli57]` Elias · `[FS25]` Fenzi–Sanso, ePrint 2025/2197 · `[FS86]` Fiat–Shamir, CRYPTO'86 · `[GCXK25]` Gao–Cai–Xu–Kan, *From List-Decodability to Proximity Gaps*, ePrint 2025/870 · `[GG25]` Goyal–Guruswami, *Optimal Proximity Gaps for Subspace-Design Codes and (Random) RS Codes*, ePrint 2025/2054 · `[GGR11]` Gopalan–Guruswami–Raghavendra, SICOMP 40(5) · `[GHSZ02]` Guruswami–Håstad–Sudan–Zuckerman, IEEE-IT 48(5) · `[GK16]` Guruswami–Kopparty, Combinatorica 36(2) · `[GKL24]` Gao–Kan–Li, ePrint 2024/1810 · `[GLMRSW22]` Guruswami–Li–Mosheiff–Resch–Silas–Wootters, IEEE-IT 68(2) · `[GLSTW23]` Golovnev–Lee–Setty–Thaler–Wahby, *Brakedown*, CRYPTO'23 · `[GR08]` Guruswami–Rudra, IEEE-IT 54(1) · `[GRS12]` Guruswami–Rudra–Sudan, *Essential Coding Theory* · `[GS03]` Guruswami–Shparlinski, SODA'03 · `[GS99]` Guruswami–Sudan, IEEE-IT 45(6) · `[GW13]` Guruswami–Wang, IEEE-IT 59(6) · `[GX13]` Guruswami–Xing, STOC'13 · `[GZ23]` Guo–Zhang, FOCS'23 · `[Gur02]` Guruswami, STOC'02 · `[Hab24]` Haböck, *Basefold in the List Decoding Regime*, ePrint 2024/1571 · `[Hab25]` Haböck, *A note on MCA for RS codes*, ePrint 2025/2110 · `[JH01]` Justesen–Høholdt, IEEE-IT 47(4) · `[JLR26]` Jeronimo–Liu–Rajpal, arXiv 2601.10047 · `[Jo26]` Sunghyeon Jo, *Interleaving Stability for MCA and Curve Decodability*, ePrint 2026/891 · `[Joh62]` Johnson, IRE-IT 8(3) · `[Kam26]` Antonio Kambiré, *Proximity Gaps Conjecture Fails Near Capacity over Prime Fields*, arXiv 2604.09724 · `[KKH26]` Krachun–Kazanin–Haböck, *Failure of proximity gaps close to capacity*, ePrint 2026/782 · `[KR26]` Kumar–Ron-Zewi, *Advances in List Decoding of Polynomial Codes*, ECCC TR26-032 · `[KSY14]` Kopparty–Saraf–Yekhanin, JACM 61(5) · `[MS77]` MacWilliams–Sloane · `[NA25]` Novakovic–Angeris, *Ligerito*, ePrint 2025/1187 · `[RRR16]` Reingold–Rothblum–Rothblum, STOC'16 · `[RVW13]` Rothblum–Vadhan–Wigderson, STOC'13 · `[ST20]` Shangguan–Tamo, STOC'20 · `[Sin64]` Singleton, IEEE-IT 10(2) · `[Sta21]` StarkWare, *ethSTARK*, ePrint 2021/582 · `[Woz58]` Wozencraft · `[ZCF24]` Zeilberger–Chen–Fisch, *BaseFold*, CRYPTO'24 · `[Zei24]` Zeilberger, *Khatam*, ePrint 2024/1843.

Acknowledged in the paper: Justin Drake (created the prize); Yeyuan Chen, Alessandro Chiesa,
Elizabeth Crites, Rohan Goyal, Venkatesan Guruswami, Ulrich Haböck, Alex Hicks, Antonio Kambiré,
Dmitry Krachun, Swastik Kopparty, Abdullah Talayhan, Eylon Yogev.

---

## 10. TWO ITEMS FLAGGED FOR THE PROGRAM — *editorial, not the paper's*

Everything above §10 is the paper. These two are corpus-facing consequences, recorded here because
this digest is where they were surfaced. **Neither is banked.**

### 10.1 Corollary C.6 may be the square of the corpus's construction count

The corpus's banked construction is `Λ^rot_u = C(u/2 − 1, ρu/2) ≈ 2^{(u/2)H(ρ)}` — the coset
construction with a **prescribed subset sum** (via Lam–Leung, forcing antipodal pairs). That is
structurally **Corollary C.7**, the `(G,r,1)`-useful family.

**Corollary C.6 uses no subset-sum condition at all** — all `r`-subsets, vacuously `(G,r,0)`-useful —
and returns **`C(s,r) ≈ 2^{uH(ρ)}`**, at the same distance-from-capacity `≈ 1/u`. Its price is the
narrower degree window `(r−1)m < k ≤ rm` instead of `(r−2)m < k ≤ rm`.

If C.6 is applicable at the prize parameters, then at `ρ = 1/2` the `2^{128}` budget is crossed at
**`u = 128`, not `u = 256`**, and `δ*` moves from `0.49609375` to `0.4921875`. **This must be
adjudicated before any `δ*` is quoted.** The question is precisely whether the narrower degree window
is satisfiable at the prize's `(n,k)` — `n = 2^20`, `k = 2^19`, `s = u`, `m = n/u` — and whether the
corpus's family was ever forced into the antipodal form for a reason C.6 evades.

**RESOLVED (`ORCH_the_proof_architecture.md` §1): it is not satisfiable.** At every prize rate
`m | k` exactly, so C.6's window forces `r = ρs` and radius `1−ρ` — the trivial regime. The
below-capacity family is C.7 (`r = ρs+1`), which matches the corpus construction exactly at all four
rates. No `δ*` moves.

### 10.2 The scanner's refutation of `|H^{(+r)}| = C(s/2,r)` (commit `80869a2`)

Lemma C.2's stated bound `|Λ_F| ≥ 2^r·C(s/2,r)` rests on a count that the scanner computed and found
**false**: it is trivially wrong at `r = 1` (true value `s`, formula gives `s/2`), and at `r = s/2`
exact computation gives `2, 5, 41, 3281, 21523361 = (3^{s/2}+1)/2` (OEIS A059917) against the
formula's `C(s/2,s/2) = 1`.

**Consequence:** the scanner's own earlier claim that the [KKH26]/[Kam26] family "collapses at
`ρ → 1/2`" is **retracted**. `SPEC_the_code_crystal.md` §9a's Consequence A (`ρ=1/2` is safe from that
technique) and Consequence B (`ρ<1/2` is at risk) are **both reduced to OPEN**. Note this affects
Lemma C.2 only — **Lemma C.5, Corollary C.6 and Corollary C.7 are proved in the paper without it**,
so §10.1 stands independently.

*Also note Theorem 4.17's stated rate range is `ρ ∈ (0,1/2)` — open at the endpoint by hypothesis,
not by a collapse argument.*

---

**BIT-GAIN 0.0000.** This is a digest; no bound moves. What it delivers is a single self-contained
statement of the target, and two flags (§10) that bear on numbers the corpus has banked.
