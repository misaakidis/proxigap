# LANDING — the Proximity Prize, and everything the field knows around it

**2026-08-12.** A self-contained orientation document. Reading this gives a newcomer the complete
problem statement of the Ethereum Foundation Proximity Prize and the current state of published
knowledge around it — every definition, theorem, lemma, corollary and conjecture that bears on the
problem, with the papers' own numbering. **Nothing here is this repository's own research**; this
is the academic community's picture, compiled from the primary sources (all of which are local, in
`refs/` and at the repo root, each with a full digest — see §12).

---

## 1. The prize

The **Proximity Prize** (https://proximityprize.org/, Ethereum Foundation, created by Justin
Drake; called the *"1 Million Dollar Proximity Prize"* in [KKH26]'s front-page footnote) is
defined by the reference document

> **[ABF26]** Gal Arnon, Dan Boneh, Giacomo Fenzi, *Open Problems in List Decoding and Correlated
> Agreement*, ePrint **2026/680**, July 6 2026, 55 pp. — local `2026-680.pdf`, full digest
> `notes/DIGEST_the_prize_paper.md`.

It states **two grand challenges**. Throughout, `𝒞 := RS[𝔽,ℒ,k]` is a Reed–Solomon code over a
**smooth** evaluation domain `ℒ ⊆ 𝔽` (Definition, §2.3 below), `n := |ℒ|`, rate `ρ := k/n`.

### 1.1 The Grand MCA Challenge ([ABF26] §1)

> Given `𝒞 := RS[𝔽,ℒ,k]` over a **smooth** evaluation domain `ℒ ⊆ 𝔽`, of constant rate
> `ρ(𝒞) := k/|ℒ| ∈ {1/2, 1/4, 1/8, 1/16}`. For a given `ε*`, say `ε* = 2^{−128}`,
> **determine the largest `δ*_𝒞 ∈ [0,1]` such that `ε_mca(𝒞, δ*_𝒞) ≤ ε*`**, assuming `|𝔽|` is
> sufficiently large that such a `δ*_𝒞` exists.

- **Resolving is two-sided**: one must specify `δ*_𝒞` **and prove that for all `δ > δ*_𝒞`,
  `ε_mca(𝒞,δ) > ε*`.** An upper bound alone, or an attack alone, does not resolve the challenge.
- **Regime of interest:** smooth `ℒ`, `k ≤ 2^40`, `|𝔽| < 2^256`.

### 1.2 The Grand List-Decoding Challenge ([ABF26] §1)

> Same `𝒞`. For a given `ε*` (say `2^{−128}`) and a **constant** `m`,
> **determine the largest `δ*_𝒞` such that `|Λ(𝒞^{≡m}, δ*_𝒞)| ≤ ε*·|𝔽|`.**

Again two-sided: prove `|Λ(𝒞^{≡m},δ)| > ε*·|𝔽|` for all `δ > δ*_𝒞`. **No efficient list-decoding
algorithm is required — the question is purely combinatorial.** (Modern SNARKs never run a
decoder; the list size enters soundness bounds directly.)

### 1.3 Why the challenges sit where they do

[ABF26] Table 1 summarises the MCA landscape for `𝒞 = RS[𝔽,ℒ,k]`:

| distance `δ` | error `ε_mca(𝒞,δ)` | reference |
|---|---|---|
| `δ = 0` | `= 1/|𝔽|` | trivial |
| `δ < δ_min(𝒞)/2` (below unique decoding) | `≤ O(n)/|𝔽|` | [ACFY25; BCIKS20] |
| `δ = J(δ_min(𝒞)) − η` (approaching Johnson) | `≤ n·poly(1/η)/|𝔽|` | [BCHKS25; Hab25; BCGM25; BCIKS20] |
| `δ ≈ δ_min(𝒞) − 1/Ω(log n)` (approaching capacity) | `≥ n^{Ω(1)}/|𝔽|` | [BCHKS25; KKH26; CGHLL26; Kam26], for large enough `𝔽` |

**The challenge is exactly the gap between rows 3 and 4**: is `δ*_𝒞` bigger than the Johnson
radius, and for which RS codes is it close to capacity? Here `δ_min(𝒞)` is called the **capacity**
of the code and `J(δ) = 1 − √(1−δ)` the **Johnson function**; always `J(δ_min) ≤ δ_min`.

---

## 2. The objects

Notation follows [ABF26] (logs base 2; a hat marks a polynomial; vectors `f ∈ Σⁿ` are functions).

### 2.1 Codes, distance, lists

- **Restricted Hamming distance** ([ABF26] Def 2.3). For `f,g : S → Σ` and `T ⊆ S`:
  `Δ_T(f,g) = Pr_{i←T}[f(i) ≠ g(i)]`; `Δ(f,g) = Δ_S(f,g)`; `Δ_T(f,𝒞) = min_{g∈𝒞} Δ_T(f,g)`.
- **Ball volume** (Def 2.4). `Vol_q(δ,n) = Σ_{i≤⌊δn⌋} C(n,i)(q−1)^i`.
- **Code parameters** (Def 2.5). `δ_min(𝒞) := min_{f≠g∈𝒞} Δ(f,g)`; rate `ρ(𝒞) := log_{|Σ|}|𝒞|/n`.
- **Singleton** (Lemma 2.6, [Sin64]). `ρ ≤ 1 − δ_min + 1/n`; equality ⟺ **MDS**.
- **The list** (Def 2.8). `Λ(𝒞,δ,f) := {g ∈ 𝒞 : Δ(f,g) ≤ δ}`; `|Λ(𝒞,δ)| := max_f |Λ(𝒞,δ,f)|`.
  `δ_min/2` is the **unique-decoding radius**.
- **`q`-ary entropy** (Def 2.2). `H_q(x) = x·log_q(q−1) − x log_q x − (1−x) log_q(1−x)`.

### 2.2 Interleaving and extension fields — why they reduce away

- **Interleaved code** (Def 2.9). `𝒞^{≡m} := {(u₁,…,u_m) : u_i ∈ 𝒞}` read as a length-`n` word
  over `Σ^m`; **a position is an error if any row disagrees.** Trivially
  `|Λ(𝒞,δ)| ≤ |Λ(𝒞^{≡m},δ)| ≤ |Λ(𝒞,δ)|^m`.
- **Lemma 2.10 ([GGR11]).** For `δ < δ_min(𝒞)`, `η := δ_min−δ`, `b := ⌈δ/η⌉`, `r := ⌈log(δ_min/η)⌉`:
  **`|Λ(𝒞^{≡m},δ)| ≤ C(b+r,r)·|Λ(𝒞,δ)|^r`** — independent of `m`, but the factor blows up as
  `δ → δ_min`. Whether this is tight is an open direction ([ABF26] §7.3).
- **Theorem 4.7 ([Jo26]).** For any `𝔽`-additive `𝒞`, `t ∈ ℕ`, `δ ∈ (0,1)`:
  **`ε_mca(𝒞^{≡t},δ) = ε_mca(𝒞,δ)`** — interleaving is exactly free for MCA.
- **Lemma 2.21 ([BCFW25], Lemma D.3).** For an extension code (Defs 2.19/2.20): for every `δ`,
  **`|Λ(𝒞_𝔽,δ)| = |Λ(𝒞_𝔹^{≡e},δ)|`** — an extension code's list is the interleaved *base* code's
  list. So base-field structure governs, and small-characteristic base fields import the binary
  pathologies (§5.2).

### 2.3 Reed–Solomon codes and smooth domains

- **RS** ([ABF26] Def 2.11). `RS[𝔽,ℒ,k] := {f : ℒ → 𝔽 | ∃f̂ ∈ 𝔽^{<k}[X], f̂|_ℒ = f}`; `n := |ℒ|`,
  `ρ := k/n`; **`δ_min = 1 − ρ + 1/n`** (RS is MDS).
- **Smooth** (Def 2.12). `ℒ ⊆ 𝔽` is **smooth** if it is a multiplicative **coset of a subgroup
  `H ⊆ 𝔽*` whose order is a power of two**. Motivation: quasi-linear FFT encoding. This is the
  deployed setting of FRI/STARK systems and the prize's setting.
- **Folded RS** (Def 2.15, [GR08]) and **univariate multiplicity codes** (Def A.7) achieve list
  decoding *and* MCA **up to capacity** (Thm 2.18 [GK16] + [CZ25] Cor 3.5 + [GG25] Cor 4.10).
  **The prize is specifically about the UNFOLDED Reed–Solomon code**, where this is open.

### 2.4 The three notions: proximity gaps, CA, MCA

Fix `𝒞` and the family of **lines** `L = {f₁ + γf₂ : γ ∈ 𝔽}` (everything restates for affine
spaces and low-degree curves). Say `g` is **δ-close** to `𝒞` if some codeword is within relative
distance `δ`; `g` is **`(S,δ)`-close** if `|S| ≥ (1−δ)n` and some codeword agrees with `g` on all
of `S`. Let `p(L)` = fraction of `g ∈ L` that are δ-close.

- **Proximity gap** `ε_pg(𝒞,δ)`: for every line with `p(L) > ε_pg`, *every* point of `L` is
  δ-close (a dichotomy: `p(L) ≤ ε_pg` or `p(L) = 1`).
- **Correlated agreement** `ε_ca(𝒞,δ)`: for every line with `p(L) > ε_ca`, there is **one common**
  `S` with the whole line `(S,δ)`-close.
- **Mutual correlated agreement** `ε_mca(𝒞,δ)`: at most an `ε_mca` fraction of `γ` are *bad*,
  where `γ` is bad if `f₁+γf₂` is `(S,δ)`-close for some `S` for which the line is **not**
  `(S,δ)`-close. (The agreement set is forced to be the same `S` the individual point uses.)

Formally ([ABF26] Defs 4.1, 4.3):

> `ε_ca(𝒞, δ_fld, δ_int) := max_{f₁,f₂} Pr_{γ←𝔽}[ Δ(f₁+γf₂,𝒞) ≤ δ_fld ∧ Δ((f₁,f₂),𝒞^{≡2}) > δ_int ]`,
> with `δ_int − δ_fld` the **proximity loss** (zero loss written `ε_ca(𝒞,δ)`);
>
> `ε_mca(𝒞,δ) := max_{f₁,f₂} Pr_{γ←𝔽}[ ∃S, |S| ≥ (1−δ)n : Δ_S(f₁+γf₂,𝒞) = 0 ∧ Δ_S((f₁,f₂),𝒞^{≡2}) > 0 ]`.

Basic relations:

- **Fact 4.5.** `ε_pg(𝒞,δ) ≤ ε_ca(𝒞,δ) ≤ ε_mca(𝒞,δ)`. **The converses are unknown.**
- **Remark 4.2.** Distances are multiples of `1/n`, so `ε_ca(𝒞,δ,δ+β) = ε_ca(𝒞,δ)` for `β < 1/n`.
- **Lemma 4.6 ([ACFY25] Lemma 4.10).** For `δ < δ_min(𝒞)/2`: `ε_mca(𝒞,δ) = ε_ca(𝒞,δ)` — the
  notions coincide inside unique decoding.
- ([BCIKS20] §1.3, open problem:) whether correlated agreement is *necessary* for a proximity
  gap is open; if not, proximity gaps beyond `1−√ρ` might be obtainable while bypassing CA.

---

## 3. Why these are the right questions: the soundness formula

[ABF26] §6 gives a minimal ("toy") interactive reduction reproducing the analysis difficulties of
WHIR/Ligerito/accumulation schemes [ACFY25; NA25; BCFW25]. The prover is committed to `f₁,f₂`,
claims their messages satisfy a public linear constraint; the verifier sends `γ ← 𝔽`, receives the
claimed combined message, and spot-checks `t` positions of `f₁ + γf₂`.

- **Lemma 6.6.** For `δ ∈ (0,δ_min(𝒞))` the protocol has knowledge soundness error
  > **`ε_mca(𝒞,δ) + |Λ(𝒞^{≡2},δ)|/|𝔽| + (1−δ)^t`.**
  **This formula is what makes both grand challenges the right questions**: the first term is the
  MCA challenge, the second the list-decoding challenge, the third pushes toward large `δ`.
- **Remark 6.7.** The argument relies on **mutual** CA; plain CA does not suffice — CA proves the
  words are close to *some* codewords but does not let one prove properties of the encoded
  *messages*. (This pattern appears in BaseFold [ZCF24; Zei24; Hab24] and WHIR [ACFY25].)
- **Lemma 6.12 (list-decoding attack).** If `|Λ(𝒞^{≡2},δ)| < |𝔽|`, soundness error is at least
  **`|Λ(𝒞^{≡2},δ)|/(|𝔽| + 2|Λ(𝒞^{≡2},δ)|)`** — once `γ` is fixed the adversary picks whichever
  nearby codeword is most convenient.
- **Lemma 6.13 (CA attack).** Soundness error is at least **`ε_ca(𝒞,δ)`**.
- **Remark 6.14.** Upper bound `ε_mca`, lower bound `ε_ca`: **no attack reaching `ε_mca` is
  currently known** (assuming `ε_mca > ε_ca`).

**The concrete stake** ([ABF26] §6.4): at deployed parameters (`𝔽` a sextic extension of KoalaBear
`q = 2^31 − 2^24 + 1`, `k = 2^20`, `ρ = 1/2`, `t = 128` queries), the best *provable* analysis
today must stop at the Johnson radius, and since `(1/√2)^{128} = 2^{−64}`, **it delivers at most
64 bits of provable security where 128 are wanted.** Proving MCA at larger `δ` (with small error)
is worth a factor ≈ 2 in argument size across the deployed stack; that is what the prize buys.

---

## 4. The radii ladder

For `𝒞 = RS[𝔽,ℒ,k]` of rate `ρ` (so `δ_min ≈ 1−ρ`), the named radii at the prize's four rates:

| radius | formula | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|---|
| unique decoding | `(1−ρ)/2` | 0.2500 | 0.3750 | 0.4375 | 0.4688 |
| **Johnson** `J(δ_min)` | `1−√ρ` | 0.2929 | 0.5000 | 0.6464 | 0.7500 |
| "1.5 Johnson" (general linear codes) | `1−ρ^{1/3}` | 0.2063 | 0.3700 | 0.5000 | 0.6031 |
| **Elias radius** `r_E(ρ)` | `max{θ : ρ + H_q(θ) ≤ 1}` | see note | | | |
| **capacity** `δ_min` | `1−ρ+1/n` | 0.5000 | 0.7500 | 0.8750 | 0.9375 |

The **Elias radius** (the information-theoretic list-decoding limit, [KKH26] §1 notation) sits
`≈ H₂(δ)/log₂q` below capacity: [CS25] Claim 1 proves `0 ≤ H_q(δ) − δ ≤ H₂(δ)/log₂ q ≤ 1/log₂ q`
for `δ ≤ 1−1/(q−1)`, so for `|𝔽| < 2^256` the Elias radius is within `1/255` of capacity.
(Arithmetic evaluation at `log₂|𝔽| = 255`: ≈ 0.4961, 0.7468, 0.8728, 0.9362 at the four rates.)

Key facts anchoring the ladder:

- **Theorem 3.2 ([Joh62]) / Corollary 3.3.** Every MDS code of rate `ρ`:
  **`|Λ(𝒞, 1−√ρ−η)| ≤ 1/(2ηρ)`** — constant lists up to Johnson. Guruswami–Sudan [GS99] matches
  this algorithmically; up to Johnson, combinatorial and algorithmic list decoding of RS coincide.
- **Lemma 3.7 ([Eli57]) / Corollary 3.8 (the Elias lower bound).** For any code:
  `|Λ(𝒞,δ)| ≥ Vol_q(δ,n)/q^{n−k}`, hence for rate `ρ`:
  **`|Λ(𝒞,δ)| ≥ q^{n(ρ−1+H_q(δ))}/√(8nδ(1−δ))`** — beyond the Elias radius, lists grow like
  `q^{Ω(n)}` for *every* code. [DG25] refines the analysis.
- **Theorem 3.9 ([ST20] — generalized Singleton).** Linear `𝒞` of rate `ρ` with `|Λ(𝒞,δ)| ≤ ℓ`
  forces **`δ ≤ (ℓ/(ℓ+1))·(1−ρ)`**; and hitting this exactly needs exponential alphabet
  (Thm 3.10, [BDG24; AGL23]).

---

## 5. State of the art: list decoding of RS codes

### 5.1 Positive

- Up to **Johnson**: constant lists, unconditionally (Cor 3.3 above).
- **Random evaluation domains reach capacity.** Theorem 3.6 ([AGL24] Thm 1.1): for `ℒ` a uniform
  `n`-subset of `𝔽` with `|𝔽| ≥ n + k·2^{10ℓ/η}`, w.h.p. `|Λ(𝒞,(ℓ/(ℓ+1))(1−ρ−η))| ≤ ℓ`; in
  particular `|Λ(𝒞,1−ρ−η)| ≤ 2(1−ρ−η)/η`. (Line of work: [RW14; ST20; FKS22; GLS⁺24; BGM23;
  GZ23; AGL24].) These are existential — **not** for structured (smooth) domains.
- **Folded RS / multiplicity codes reach capacity explicitly** (Thm 2.18 [GK16], Cor 3.5 [CZ25]);
  but [BCDZ26, Thm 1.11] shows the quadratic alphabet dependency `s = O(1/η²)` is inherent over
  algebraically closed fields, and [ABF26] §6.4 shows the alphabet growth eats the argument-size
  gain in applications.

### 5.2 Negative — bad words exist for structured RS codes

- **Theorem 3.12 ([BKR06]).** Over **binary** extension fields there are full-domain RS codes and
  words with superpolynomial lists well below the Elias radius (list `2^{(α−β²)(log q)²}` at
  radius `1−q^{β−1}`). Relies on extension-field (subspace-polynomial) structure; **does not
  apply to prime fields**.
- **Theorem 3.13 ([GHSZ02]).** A prime-field analogue in the low-rate regime.
- **Theorem 3.14 ([JH01]).** High-rate examples, prime fields included.
- **Theorem 3.15 ([KKH26]).** For constants `ρ ∈ (0,1)`, `c ∈ ℕ` there are RS codes of rate `ρ`
  (over prime fields, smooth domains — see §8) and a word `w` with
  > **`|Λ(𝒞, δ_min(𝒞) − O_{ρ,c}(1/log n), w)| ≥ n^c`.**
  Distance `Θ(1/log n)` from capacity with polynomially large lists — in the deployed setting.
- **Theorem 3.16 ([CW07]).** Efficiently list decoding RS at radius `1−t/n` (with `t` minimal s.t.
  `C(n,t)/q^{t−k} ≤ 1`) would give a fast discrete-log algorithm — a warning about *algorithms*,
  not relevant to the combinatorial challenges.

### 5.3 The explicit construction machinery ([ABF26] Appendix C, restating [KKH26])

The engine behind Theorem 3.15, in fully explicit form. Let `ℒ` be smooth, `n = m·s`,
`ψ : x ↦ x^m` mapping `ℒ` onto the subgroup `G` of size `s`.

- **Definition C.3.** A family `F` of `r`-subsets of `G` is **`(G,r,q)`-useful** if its members'
  first `q` elementary symmetric functions are pinned to common values `λ₁,…,λ_q`.
- **Claim C.4.** Every `S ∈ F` has `V̂_S(Y) = Π_{α∈S}(Y−α) = Σ_{i≤q}(−1)^i λ_i Y^{r−i} + p_S(Y)`
  with `deg p_S ≤ r−q−1`.
- **Lemma C.5.** For a `(G,r,q)`-useful `F` and `k` with `(r−q−1)m < k ≤ rm`, the word
  `f(x) := Σ_{i≤q}(−1)^i λ_i x^{(r−i)m}` satisfies **`|Λ(RS[𝔽,ℒ,k], 1−r/s, f)| ≥ |F|`**
  (the codewords are `u_S = V̂_S(x^m) − f`, each agreeing with `f` on the `rm` points with
  `ψ(x) ∈ S`).
- **Corollary C.6** (all `r`-subsets; `(G,r,0)`-useful, window `(r−1)m < k ≤ rm`):
  `|Λ(𝒞, δ_min − (rm−k+1)/n)| ≥ C(s,r)`.
- **Corollary C.7** (antipodal pairs; `s` even; `(G,r,1)`-useful, wider window `(r−2)m < k ≤ rm`):
  `|Λ| ≥ C(s/2, r/2)` (`r` even) or `C(s/2−1,(r−1)/2)` (`r` odd).
- **Lemma C.2 ([KKH26] Lemma 1).** `G ≤ 𝔽_q*` multiplicative in a **prime** field, `|G| = s` a
  power of two, `q > s^{s/2}`: for `1 ≤ r ≤ s/2`, the set of `r`-element distinct sums satisfies
  **`|{Σ_{α∈S} α : S ∈ C(s,r)}| ≥ 2^r·C(s/2,r)`.**

*Arithmetic remark on the windows:* when `ρs ∈ ℕ` and `k = ρn` exactly (as at the prize rates),
`C.6`'s window `(r−1)m < k ≤ rm` forces `r = ρs`, i.e. radius exactly `1−ρ` — the trivial regime;
sub-capacity families at exact prize rates arise from **C.7's** wider window (`r = ρs+1`).

---

## 6. State of the art: correlated agreement and MCA

### 6.1 Positive results (safety side)

- **Theorem 4.8 ([AHIV17] App. A).** Any linear code, `δ ≤ δ_min/3`:
  `ε_mca = ε_ca ≤ (nδ+1)/|𝔽|`.
- **Theorem 4.9 (unique decoding).** `𝒞 = RS`, `δ_fld ≤ (1−ρ)/2`:
  1. [BCIKS20, Thm 1.4]: **`ε_mca(𝒞,δ_fld) = ε_ca(𝒞,δ_fld) ≤ n/|𝔽|`** — and this is **sharp**
     ([BCIKS20] Remark 1.1 exhibits an explicit line showing `q·ε` cannot be sublinear in `n`).
  2. [BCHKS25, Thm 1.3]: for `δ_min/3 ≤ δ_fld < δ_int`,
     `ε_ca(𝒞,δ_fld,δ_int) ≤ max((1−ρ−δ_fld)/(δ_fld(1−ρ−2δ_fld)|𝔽|), δ_int/((δ_int−δ_fld)|𝔽|))` —
     constant-size error where [BCIKS20] needed `n/|𝔽|`.
- **Theorem 4.11 (general linear codes, "1.5 Johnson").** For `δ ≤ 1 − ∛(1−δ_min) + η`:
  [GKL24, Thm 3] `ε_mca = O(n/(η|𝔽|))`; [BGKS20, Lemma 3.2] `ε_ca(δ, δ+η) ≤ 2/(η²|𝔽|)`.
  ([BCGM25] extends MCA to general polynomial generators `f₀ + G(γ)f₁`.)
- **Theorem 4.12 ([BCHKS25] Thm 4.6 — RS up to Johnson).** `ρ⁺ := ρ+1/n`, `δ < 1−√(ρ⁺)−η`:
  > `ε_mca(𝒞,δ) ≤ (1/|𝔽|)·[((2(m+½)^5 + 3(m+½)δρ⁺)/(3ρ⁺^{3/2}))·n + (m+½)/√(ρ⁺)] = O_ρ(n/(η^5|𝔽|))`,
  > `m = max{⌈√(ρ⁺)/(2η)⌉, 3}`.
  The chain of RS improvements: [BKS18] (double Johnson) → [BCIKS20] (Johnson `1−√ρ`) → error
  refined in [BCHKS25; Hab25]. **[Hab25]: RS codes have *mutual* correlated agreement up to the
  Johnson radius** — the strongest current positive result for the prize's code.
- **Theorems 4.13/4.14 ([GG25]).** Subspace-design codes, and **folded RS, have MCA up to
  capacity**: `ε_mca(FRS, 1−ρ−η) ≤ 2n/(η|𝔽|) + 24/(η³|𝔽|)` for `s > 16/η²`. (Independently in
  part [JLR26].)
- **Theorem 4.15 ([GG25] Thm 5.15).** **Random-domain RS reaches capacity for MCA** over prime
  fields: for `ℒ` a uniform `n`-subset, w.p. `≥ 2/3`,
  `ε_mca(𝒞,1−ρ−η) ≤ (2n(1−ρ)+O(1/η⁴))/(η|𝔽|)`. In [KKH26]'s summary: [GG25] gives random-domain
  RS **optimal proximity gaps up to the Elias radius, i.e. `c₁ = c₂ = 1`** in Conjecture 8.4's
  notation. MCA does not appear to be a "local property", so this does not transfer black-box to
  explicit domains; derandomizing it is [ABF26] open direction §7.6.
- **Theorem 4.22 ([GG25] Thm 3.5 — line decoding).** If `𝒞` is `(δ,α,(n+1)/|𝔽|)`-line-decodable
  (Def 4.21: any codeword-valued function `γ ↦ U(γ)` that traces the line's decodings with
  probability `α` must be affine in `γ` with probability `≥ β`) then **`ε_mca(𝒞,δ) ≤ α`**.
  [ABF26] names line decoding as a concrete route into the grand MCA challenge. (Haböck's
  "collinearity of proximates" [Hab24; Hab25] is a similar independent notion.)

### 6.2 Negative results (attack side)

- **Lemma 4.16 ([ABF26] — the linear floor).** For every linear code and every
  `δ ∈ (0,δ_min)`: **`ε_mca(𝒞,δ) ≥ min(⌊δn⌋/|𝔽|, 1)`** — MCA error is at least linear in `n`,
  all the way from 0 to capacity. (For `ε_ca` such floors are known only inside unique decoding.)
- **Theorem 4.17 ([KKH26]).** For every `c > 0` and rate `ρ ∈ (0,1/2)` there are RS codes with
  **`|𝔽| = poly(n)` prime and `ℒ` smooth** such that
  > **`ε_ca(𝒞, 1−ρ−Θ(1/log n)) ≥ n^c/|𝔽|`.**
  **This covers exactly the deployed setting**: for prime fields and smooth domains, distance from
  capacity must be `Ω(1/log n)` for any general asymptotic safety statement.
- **Theorem 4.18 ([CS25] Thm 3).** For `𝔹 ⊆ 𝔽` fields, `ℒ ⊆ 𝔹`, `δ ∈ (0,1−ρ)`:
  `ε_ca(𝒞,δ) ≥ 1 − |𝔽|·|𝔹|^{n(1−ρ−δ)}·g(δ(1−δ)n²/|𝔹|)/C(n,δn)` — close to 1 once
  `H_{|𝔹|}(δ) ≳ 1−ρ + (log_{|𝔹|}|𝔽| + log_{|𝔹|}g)/n`, i.e. **roughly the Elias radius of the
  base code**.
- **Theorem 4.19 ([BCHKS25] Cor 1.7 — the jump at Johnson).** In characteristic 2 there are RS
  codes with `δ_min = 15/16`, `n = |𝔽|^{(1+ε)/2}`, and
  `ε_ca(J(δ_min), J(δ_min)+1/8+1/n) ≥ n^{2(1−ε)}/|𝔽|`. **Exactly at Johnson the error jumps to
  `Ω(n²/|𝔽|)`** against `O(n/(η^5|𝔽|))` just below — so [BCHKS25] Thm 1.5's linear-in-`n` bound
  is tight. *Characteristic 2 only; prime fields over smooth domains open at Johnson.*
- **Lemma 4.20 ([DG25] Thm 2.5).** For any linear code and `δ` below the covering radius:
  **`ε_ca(𝒞,δ) ≥ ((q−1)/q)·Pr_{u←𝔽ⁿ}[Δ(u,𝒞) ≤ δ]`** — CA error is at least (roughly) the
  probability that a *random* word is δ-close. This is the engine of both [DG25]'s and [CS25]'s
  lower bounds, and it links the CA attack radius to the Elias count of §4.

---

## 7. The conjectures and their fates

### 7.1 The original conjectures — all refuted as stated

**Conjecture 8.4 ([BCIKS20]; quoted verbatim by [CS25]; [KKH26] cites it as its "Conjecture 1").**
> *There exist constants `c₁,c₂` such that for all `η > 0`: Theorems 1.2, 1.4 and 1.6 [of
> BCIKS20] hold for proximity parameter `δ ≤ 1−ρ−η` with error `ε ≤ (1/(ηρ)^{c₁})·(n^{c₂}/q)`;
> and Theorem 1.5 holds for degree-`ℓ` curves with `ε ≤ (1/(ηρ)^{c₁})·((ℓ·n)^{c₂}/q)`.*

I.e., proximity gaps / correlated agreement **up to capacity** with polynomial error. [BCIKS20]
remarked nothing contradicted `c₁ = c₂ = 2`. Status: **false as stated.**
- [CS25] (Cor 1): for `q > (2n)^{c₁+c₂}` near the base-field Elias radius the error cannot even
  be `< 1`.
- [BCHKS25] Thm 1.6: false **for every polynomial error `n^τ`** in characteristic 2, with
  `n = O(q^{(1+ε)/τ})` (random 𝔽₂-subspace domains, subspace polynomials + second moment);
  Cor 1.7 the jump at Johnson.
- [KKH26] Thm 1: false for **prime fields, smooth domains, `|𝔽| = poly(n)`** at
  `δ = capacity − Θ(1/log n)` (see §8). [DG25] concurrently gave a near-capacity counterexample.

**Conjecture 2.3 ([BGKS20] — list-decodability up to capacity; [KKH26]'s "Conjecture 2").**
> *For every `ρ > 0` there is `C_ρ` such that every RS code of length `n` and rate `ρ` is
> list-decodable from `δ ≤ 1−ρ−η` fraction errors with list size `(n/η)^{C_ρ}`.*

Status: **false** — it already contradicts the Elias bound (list-decoding capacity is
`1−H_q(δ)`, not `1−δ`; [CS25] §3.1, via [GRS14; Eli57] Thm 7.4.1(ii)), and constructively false
in the deployed setting by [KKH26] Thm 1 Item 1.

**Conjecture 4.12 ([ACFY24b] WHIR — mutual correlated agreement).**
> *`Gen(ℓ;α) := (1,α,…,α^{ℓ−1})` is a proximity generator with MCA for every smooth RS code,
> (1) up to the Johnson bound `B* = √ρ` with `err = (ℓ−1)·2^{2m}/(|𝔽|·(2min{1−√ρ−δ, √ρ/20})^7)`,
> and (2) up to capacity `B* = ρ` with `err* = (ℓ−1)^{c₂}d^{c₂}/(η^{c₁}ρ^{c₁+c₂}|𝔽|)`.*

Status: part (2) (capacity) is **false** (MCA implies CA, so the CA counterexamples apply);
part (1) (Johnson) has since been **proved** — [Hab25], and [BCHKS25] Thm 4.6 as restated in
[ABF26] Thm 4.12.

**Conjecture 1.12 ([BCHKS25] — admissibility).** *For infinitely many primes `q` there is
`b ≤ 10 log q` with `(q, q/10, b)` admissible* (Def 1.11: some multiplicative `G`, `|G| = b`, has
distinct-element sumsets `|G^{(+ℓ)}| ≥ q/10` at `ℓ = ⌊b/2⌋`; Def 1.10: `E^{(+ℓ)}` is the set of
sums of `ℓ` distinct elements). [BCHKS25] Thm 1.13 derives prime-field proximity-gap failures
from admissibility, and proves the conjecture **assuming infinitely many Mersenne primes**
(`q = M₃₁`: binary expansions make `(q,q,2log₂(q+1))` admissible; `q = M₃₁⁴ ≈ 2^{124}` gives a
concrete instance with `δ ≈ 0.508`, `ε* ≈ 0.004`). **[KKH26] then made the approach
unconditional**: its Lemma 1 proves a weaker-but-sufficient variant (`q > s^{s/2}` ⟹
`|G^{(+r)}| ≥ 2^r·C(s/2,r)`), and its Remark 5 / Appendix A remove the additive combinatorics
entirely (§8).

### 7.2 The repaired conjectures — the current best guesses

**[CS25]'s six "minimally modified" conjectures** replace the distance condition by its
`q`-ary-entropy form (the price is at most `1/log₂q` in distance, by [CS25] Claim 1):

| # | modifies | replacement | scope |
|---|---|---|---|
| 1 | [BGKS20] Conj 2.3 (list decoding) | `H_q(δ) ≤ 1−ρ−η` | `q` prime |
| 2 | [BCIKS20] Conj 8.4 (PG/CA) | `H_q(δ) ≤ 1−ρ−1/n−η` (intended form) | `q` prime |
| 3 | [ACFY24b] Conj 4.12 (**MCA**) | `0 < H_q(δ) < 1−1/n−ρ−η` | `q` prime |
| 4 | Conj 2.3 | `H_p(δ) ≤ 1−ρ−η` | `q = p^d`, `d ≥ 1` |
| 5 | Conj 8.4 | `H_p(δ) ≤ 1−ρ−1/n−η` (intended form) | `q = p^d`, `d ≥ 1` |
| 6 | Conj 4.12 (**MCA**) | `0 < H_p(δ) < 1−1/n−ρ−η` | `q = p^d`, `d ≥ 1` |

**"Our Conjecture 3" is the conjecture the prize lives under** — MCA, prime fields, the deployed
setting. All six are open. [CS25] is explicit that in small characteristic (`p = 2`) no
confidently maximal form can be given, citing [BCHKS25] Thm 1.6. Note [KKH26]'s counterexamples
sit at `capacity − Θ(1/log n)`, exactly consistent with the entropy form (whose price is
`≤ 1/log₂q = Θ(1/log n)` for `q = poly(n)`); for the prize's `|𝔽| < 2^256`, `q` is *not*
`poly(n)`, and the constructions' field-size requirements matter (see §8).

**[BBHR18b]'s FRI query conjecture.** `s ≈ λ/log(1/ρ)` FRI QUERY invocations should suffice for
`λ`-bit security; [BCIKS20] proves `s ≈ 2λ/log(1/ρ)` and shows Conjecture 8.4 would imply the
rest. Status: inherits Conjecture 8.4's fate; the repaired form is open.

---

## 8. The near-capacity counterexamples in detail ([KKH26] and companions)

> **[KKH26]** Krachun (Princeton), Kazanin (Stanford), Haböck (StarkWare), *Failure of proximity
> gaps close to capacity*, ePrint **2026/782**. *"A preliminary version of this paper has been
> recently shared with the Ethereum Foundation, in the context of their proximity prize."*

**Theorem 1.** For `τ ≥ 1`, `δ ∈ (0,1)`, `β > max{τ+1, 12/5}`: there are infinitely many
`n = 2^b` and primes `p ≡ 1 mod n`, `p = Θ(n^β)`, with `𝒞 = RS[𝔽_p,H,k]`, `H ⊂ 𝔽_p^×`
multiplicative of size `n`, distance `δ* = δ + o(1/log n)`, such that for
`η = (c/(τ log n))(1+o(1))` (`c = c(δ*) ∈ (0,1)`):
1. **List size:** some `u` has `ℓ(δ*−η) = |{c ∈ 𝒞 : Δ(c,u) ≤ δ*−η}| ≥ 2^{c/η} = n^{τ−o(1)}`.
2. **Proximity gap:** some `u₀,u₁` have
   `a(δ*−2η) = |{λ ∈ 𝔽_p : Δ(u₀+λu₁,𝒞) ≤ δ*−2η}| ≥ 2^{c/η} = n^{τ−o(1)}` and yet
   `Δ(u₁,𝒞) ≥ δ*−η`.

Since the smallest value of `η` is `1/n`, this invalidates Conjectures 8.4 and 2.3 for every
choice of constants. The `12/5` comes from the Thorner–Zaman [TZ24] refinement of the prime
number theorem in arithmetic progressions for smooth moduli (`7/12` exponent); under Montgomery's
conjecture [Mon73], `β > τ+1` suffices.

**The construction (§2).** Project `π : H → G`, `x ↦ x^m`, onto a subgroup of *logarithmic* size
`|G| = s ≈ log n`, `m = n/s`. The vanishing polynomial of an `r`-subset `S ⊂ G` pulls back to an
`m`-gap polynomial `v_S(π(X)) = X^{rm} + c₁X^{(r−1)m} + O(X^{(r−2)m})` with exact leading
coefficient **`c₁ = −Σ_{x∈S} x`**. Taking `u₀ = x^{rm}`, `u₁ = x^{(r−1)m}` and the code generated
by degrees `≤ (r−2)m`: `Δ(u₀+c₁u₁,𝒞) ≤ δ*−2/s` while `Δ(u₁,𝒞) ≥ δ*−1/s`, `δ* = 1−(r−2)/s`. The
number of good `λ` is the number of **distinct subset sums** — bounded below by Lemma 1 (§5.3's
Lemma C.2), whose proof shows distinct sum-polynomials stay distinct mod `p` via resultants
against the cyclotomic `Φ_s` (`|Res| ≤ s^{s/2} < p`; equivalently a cyclotomic-norm argument,
Remark 2). **Proposition 1** gives the result for `δ ∈ [1/2,1)` with `c = ρ + ½H₂(2ρ)`
(`ρ := 1−δ`); **Remark 1** extends to `δ ∈ (0,1/2)` by complementation; **Lemma 2 / Remark 3**
bring the field size down to `p ∈ [n^β, 2n^β]`.

**§3 / Remark 5 — list sizes need no additive combinatorics at all.** Vanishing polynomials of
`(r−1)`-subsets give `C(s,r−1) ~ 2^{s(H₂(ρ)−o(1))}` *distinct codewords* at distance `δ*−1/s`
from `u₁ = x^{(r−1)m}` — *"different subsets have different vanishing polynomials"* — with no
resultant argument and hence relaxed field-size requirements (**Proposition 2**, Remark 4).

**Appendix A — the quotienting route (simpler, and slightly stronger).** Start from the bad
list-decoding centre; the principle (rooted in DEEP algebraic linking [BGKS20]; used for bad
proximity gaps by [CS25] and [BCHKS25]): for a word `u` with a large list `𝓛` and any point `z`,
`(u(x)−v)/(x−z)` is close to the code iff `v` is a proximate's value at `z`; a `z` that separates
the list gives the line `u₀ = u/(x^m−z^m)`, `u₁ = 1/(x^m−z^m)` with many proximate combinations
while `u₁` is a **deep hole**. The separating point exists by:

> **Lemma 3 (KKH's numbering; attributed to [BCIKS20], proof detailed in [BCHKS25] §6).** For
> `𝓛` a set of functions `S → 𝔽_q`, any two agreeing on `≤ A` points, and
> `𝓛(α) := {f(α) : f ∈ 𝓛}`: **`E_{α∈S}[|𝓛(α)|] ≥ ½·min(|𝓛|, |S|/A)`.** *(Proof via second
> moments of the value distributions `W_α`.)*

- **Proposition 3:** the Theorem-1 statement with the better constant `c = H₂(ρ)`, all
  `δ ∈ (0,1)`, `β > max{τ+1, 12/5}`.
- **Proposition 4 (extreme variant):** for any `δ ∈ (0,1)` and `β > 12/5` alone:
  > **`|{λ : Δ(u₀+λu₁,𝒞) ≤ δ*−2η}| ≥ p/(2n)`**, `η = Θ(1/log n)` —
  soundness error at least `1/(2n)`, **independent of how large `p` is**.

**Companion papers.** [Kam26] (Kambiré, arXiv 2604.09724) fleshes out the §2 route with all
constants explicit ("fleshing out a sketch by Krachun and Kazanin"); note its stated family has
`ρ = u/2^v < 1/2` and `log₂n` a power of two — restrictions of the companion, not of [KKH26].
[CGHLL26] (S-two whitepaper, ePrint 2026/532) analyses the practical impact on deployed IOPs,
which [KKH26] states is more significant than [FS25] (Fenzi–Sanso) had suggested.

**Naming note** ([KKH26] Related Work): correlated agreement is called *line decodability* in
[GG25] and *"collinearity of proximates"* in [Hab24]; the stronger **mutual** correlated
agreement is due to [Zei24] and [ACFY25] — the prize paper's framework. [GKL24; Zei24; Hab25]
generalize the [BSKS18; BGKS20] and [BCIKS20] results to MCA.

---

## 9. The two challenges are (almost) one problem

[ABF26] §5 collects the known reductions; whether the challenges **collapse into one is open**.

- **Theorem 5.1 ([GCXK25] Thm 3 — list decoding ⟹ MCA).** Linear `𝒞`, `|Λ(𝒞,δ)| ≤ L` ⟹
  **`ε_mca(𝒞, 1−√(1−δ)+η) ≤ (L²δn + 1/η)/|𝔽|`.** Black-box, but with a square-root proximity
  loss (`δ ↦ 1−√(1−δ)`); removing the loss cannot be done in general (Thm 5.4).
- **Theorem 5.2 ([BCHKS25] Thm 1.9 — CA ⟹ list decoding).** `𝒞 = RS`, `δ ∈ (0,1−ρ)`: if
  `ε_ca(𝒞, δ+2/n, 1−ρ−1/n) < 1/(2n)` then `|Λ(𝒞,δ)| < |𝔽|`. [BCHKS25]'s own gloss: **"improved
  bounds on the list-decoding radius of Reed–Solomon codes is a prerequisite for any new
  proximity gaps results beyond the Johnson radius."**
- **Theorem 5.3 ([CS25] Thm 2).** If `ε_ca(RS[𝔽,ℒ,k],δ) ≤ η(1/k − n/(k|𝔽|))` then
  `|Λ(RS[𝔽,ℒ,k+1],δ)| ≤ (|𝔽|/(1−η))·ε_ca(𝒞,δ)`.
  **Together with 5.2: small CA error requires list bounds of roughly field size; large lists
  force large CA error.**
- **Theorem 5.4 ([BGKS20] Lemma 3.3 — a separation).** In characteristic 2 the full-domain code
  `RS[𝔽,𝔽,|𝔽|/8]` has `ε_ca(𝒞,1−ρ^{1/3}) ≥ 1−1/|𝔽|` although the Johnson bound gives constant
  list size at that distance. **List decodability does not tightly imply CA** — though this
  witness is full-domain (`ℒ = 𝔽`), while the SNARK setting has `|𝔽| ≫ n`, so the implication
  may still hold there.
- Also relevant: `ε_mca` is interleaving-invariant (Thm 4.7 [Jo26]), the interleaved list is
  controlled by Lemma 2.10 [GGR11], and extension codes reduce to interleaved base codes
  (Lemma 2.21 [BCFW25]).

---

## 10. The foundational positive machinery ([BCIKS20], in detail)

> **[BCIKS20]** Ben-Sasson, Carmon, Ishai, Kopparty, Saraf, *Proximity Gaps for Reed–Solomon
> Codes*, FOCS 2020; ePrint **2020/654**; J. ACM 70(5), 2023. The origin of the entire area's
> quantitative toolbox. *(Numbering below is the ePrint's. **Convention warning:** this paper's
> `RS[𝔽_q,𝒟,k]` has degree `≤ k` and rate `ρ = (k+1)/n`; the prize paper's `k` is the dimension,
> `ρ = k/n`.)*

- **Definition 1.1 (proximity gap).** `C ⊆ 2^{Σⁿ}` displays a `(δ,ε)`-proximity gap w.r.t.
  property `P` if every `S ∈ C` satisfies exactly one of `Pr_{s∈S}[Δ(s,P) ≤ δ] = 1` or `≤ ε`.
- **Theorem 1.2 (main).** Affine spaces display a `(δ,ε)`-gap w.r.t. `RS[𝔽_q,𝒟,k]` for every
  `δ ∈ (0, 1−√ρ)`, with
  - `ε = ε_U = n/q` for `δ ≤ (1−ρ)/2` (unique decoding; **sharp**, Remark 1.1);
  - `ε = ε_J = (k+1)²/((2min(η,√ρ/20))⁷q) = O(n²/((ηρ)^{O(1)}q))` for `δ` up to Johnson,
    `η := 1−√ρ−δ` (needs `q` quadratic in `n` to be nontrivial — and for some field/rate
    combinations linear-size fields provably cannot reach Johnson [BKS18]).
- **Corollary 1.3 (concentration).** If the divergence `δ* := max_{u∈U}Δ(u,V)` of an affine
  space is below Johnson, nearly all elements are at distance exactly `δ*`.
- **Theorem 1.4 (correlated agreement over lines)** — the main technical theorem: if
  `Pr_z[Δ(u₀+zu₁,V) ≤ δ] > ε` (`ε` as above) then there are `𝒟' (|𝒟'| ≥ (1−δ)|𝒟|)` and
  codewords agreeing with `u₀,u₁` on all of `𝒟'`. **Theorem 1.5** (degree-`ℓ` curves, error
  `ℓ·ε`); **Theorem 1.6** (affine spaces; unique-decoding case has a unique maximal `𝒟'`).
- **Method** (the reason the area exists): run a Reed–Solomon decoder on the *formal* word
  `u₀ + Z·u₁` over the rational function field `𝕂 = 𝔽_q(Z)` — Berlekamp–Welch below unique
  decoding (with a repaired Polishchuk–Spielman lemma, **Lemma 4.3**; the original [Spi95,
  Lemma 4.2.18] is flawed, fix due to this paper/R. Cramer), Guruswami–Sudan up to Johnson
  (factoring the interpolant via **Hensel lifting** in `𝕂̄[[X]]`, weight-function bookkeeping in
  an algebraic function field). Descends from Arora–Sudan [AS03] with `Z` pushed into the base
  field.
- **Theorem 5.1** (Johnson-regime quantitative core): `|S| > ((1+1/2m)⁷m⁷/(3ρ^{3/2}))·n²`
  suffices for correlated agreement at `δ ≤ 1−√ρ−√ρ/2m`. *(This `a = Θ(n²)` was improved to
  `O_ρ(n/η⁵)` by [BCHKS25] Thm 1.5 — "by more than a factor `n`", via making the decoder's
  linear system more under-determined, "a polynomial analogue of Siegel's Lemma"; and [BCHKS25]
  Cor 1.7 shows the improved bound is tight.)*
- **Theorems 7.1–7.4** (weighted correlated agreement, for FRI's round-by-round accounting) and
  **Theorem 8.3 (batched FRI soundness)**: acceptance probability `> ε_C + α^s` implies
  correlated agreement of density `α`. Worked example at deployed scale: `q ≥ 2^256`,
  `n = 2^20`, `ρ = 2^{−4}`, `m = 2^{11}−1` gives `ε_C < 2^{−133}` and `ε_FRI < 2^{−128}` with
  `s = 65` queries — 128 bits of provable FRI soundness *below Johnson*.
- **Conjecture 8.4** — see §7.1. The paper's applications sections (VSS, distributed proximity
  testing Thm 3.1, adaptive-adversary MPC at 1/3 corruption, 33% fewer FRI queries) explain why
  the whole SNARK/MPC stack cares about the exact error.

---

## 11. The frontier, in one picture

For the prize's code — **unfolded RS, smooth domain, prime-order or `< 2^256` field,
`ρ ∈ {1/2,1/4,1/8,1/16}`, `ε* = 2^{−128}`** — the published record gives:

```
0 ────────────── (1−ρ)/2 ───────── 1−√ρ ────────────────── r_E(ρ) ─── 1−ρ
   ε_mca = ε_ca      │    Johnson    │    THE OPEN WINDOW      │  Elias  │ capacity
   ≤ n/|𝔽| (sharp)   │  ε_mca ≤ O_ρ(n/(η⁵|𝔽|))  [Hab25;BCHKS25]│         │
                     │               │  · no safety theorem     │ random words are
                     │               │    beyond Johnson        │ δ-close; ε_ca → 1
                     │               │  · no attack below       │ [Eli57; DG25; CS25]
                     │               │    ≈ capacity−Θ(1/log n) │
                     │               │    [KKH26]               │
```

- **Below Johnson**: safe, with essentially optimal error (`n/|𝔽|` sharp below unique decoding;
  `O_ρ(n/(η⁵|𝔽|))` MCA up to Johnson; the `n`-linear floor of Lemma 4.16 shows linearity in `n`
  is necessary).
- **At Johnson**: in characteristic 2 the error jumps to `Ω(n²/|𝔽|)` (Thm 4.19); for prime
  fields/smooth domains the behaviour *at* Johnson is open.
- **Beyond Johnson**: any safety theorem must come with new list-decoding bounds (Thm 5.2) —
  none are known for smooth domains; conversely no attack is known below
  `≈ capacity − Θ(1/log n)` (where [KKH26] takes over, for `|𝔽| = poly(n)`; for the prize's
  large-but-bounded `|𝔽| < 2^256`, [CS25] Thm 3 / Lemma 4.20 place the attack near the
  base-field Elias radius, within `1/log₂|𝔹|` of capacity).
- **What "solving" means**: exhibit `δ*` in this window **with matching upper and lower bounds
  at `ε* = 2^{−128}`** — a safety proof for all `δ ≤ δ*` and an attack for all `δ > δ*`.

Named routes the community itself has put forward: **line decoding** (Thm 4.22, [GG25];
conjectures in [CGHLL26] App. A), **derandomizing** the random-domain capacity results
([ABF26] §7.6), the **interleaving tightness question** (§7.3), and the entropy-form conjectures
of [CS25] as the statement to prove or refute.

---

## 12. The sources, locally

| ref | what it is | local PDF | local digest |
|---|---|---|---|
| [ABF26] ePrint 2026/680 | the prize paper (survey + challenges) | `2026-680.pdf` | `notes/DIGEST_the_prize_paper.md` |
| [BCIKS20] ePrint 2020/654 | foundational proximity gaps (FOCS'20/J.ACM'23) | `refs/bci20_eprint_2020-654.pdf` | `refs/DIGEST_bci20_2020-654.md` |
| [BCHKS25] ePrint 2025/2055 | full-version improvements + limits ("BCH⁺25") | `refs/2025-2055.pdf` | `refs/DIGEST_bch25_2025-2055.md` |
| [CS25] ePrint 2025/2046 | conjecture refutations + entropy-form repairs | `refs/cs25_eprint_2025-2046.pdf` | `refs/DIGEST_cs25_2025-2046.md` |
| [KKH26] ePrint 2026/782 | failure of proximity gaps near capacity | `refs/kkh_eprint_2026-782.pdf` | `refs/DIGEST_kkh_eprint_2026-782.md` |
| [Kam26] arXiv 2604.09724 | explicit-constants companion to [KKH26] | `refs/kambire_2604.09724.pdf` | `refs/DIGEST_kambire_2604.09724.md` |

Not local (cited above from the papers that quote them): [GG25] 2025/2054, [Hab25] 2025/2110,
[Hab24] 2024/1571, [DG25] 2025/2010, [GCXK25] 2025/870, [GKL24] 2024/1810, [Zei24] 2024/1843,
[ACFY25] (WHIR) 2024/1586, [BGKS20] (DEEP-FRI) 2019/336, [BKS18], [AHIV17], [CGHLL26] 2026/532,
[FS25] 2025/2197, [Jo26] 2026/891, [BCGM25] 2025/2051, [AGL24], [ST20], [Eli57], [Joh62],
[TZ24] Math. Z. 306(3). Full citation key: `notes/DIGEST_the_prize_paper.md` §9.

### Conventions that differ across the papers (read before quoting anything)

1. **`k` and the rate.** [BCIKS20]: degree `≤ k`, dimension `k+1`, `ρ = (k+1)/n`. [ABF26] and
   [CS25]: dimension `k` (degree `< k`), `ρ = k/n`. [KKH26]: degree `≤ k`. Off-by-ones matter at
   concrete parameters.
2. **Numbering across versions.** [KKH26] cites "[BCI⁺20] Conjecture 1" and "[BCI⁺20] Lemma 3";
   these are *its own local numbers* for items it attributes — the conjecture is [BCIKS20]
   **Conjecture 8.4** (identical in ePrint and J. ACM, as [CS25]'s verbatim quote confirms), and
   the lemma's detailed proof is in **[BCHKS25] §6**.
3. **`m` is overloaded**: interleaving degree in [ABF26]; Guruswami–Sudan multiplicity in
   [BCIKS20]/[BCHKS25]; coset size `n/s` in [KKH26].
4. **`δ` vs `θ`**: [KKH26] tests at `θ = δ−η` with `δ*` the code's distance; [BCIKS20] uses `δ`
   for the tested radius throughout.
5. **"Capacity"** in this literature means the code's distance `δ_min ≈ 1−ρ` (the correlated-
   agreement ceiling), *not* the list-decoding capacity `H_q^{-1}(1−ρ)` (the Elias radius) —
   which is strictly smaller and is where the counting attacks live. Both usages appear; watch
   which is meant.

### Suggested reading order

1. This file, then [ABF26] §§1–2, 4, 6 (the challenges, the definitions, the soundness formula).
2. [BCIKS20] §1 (the positive toolbox and Conjecture 8.4).
3. [CS25] (why the original conjectures are false, and the entropy-form repairs).
4. [BCHKS25] §1 (the sharpest positive results, the char-2 limits, Thm 1.9's prerequisite).
5. [KKH26] in full — it is 16 pages and is the state of the art on the attack side in exactly
   the prize's setting.
6. [ABF26] §§3, 5, 7 and Appendix C (the ladder, the connections, the open directions, the
   explicit constructions).
