# Literature scan — ITEM 4 and ITEM 5 of LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md

Scope note: this file covers **only** items 4–5 of the brief (items 1–3, 6–7 are out of scope for
this pass). ~40 web calls made (WebSearch + WebFetch), roughly evenly split, with sub-item 4.3 and
sub-item 5.1 prioritised as instructed.

---

## EXECUTIVE SUMMARY (5 lines, ranked)

1. **Correction, high value**: the brief's best lead for item 5.1 (Sun's "unified theory") does **not**
   contain a theorem of the exact shape "#{k-subsets summing to r mod p^a} ≡ 0 mod p"; the paper we
   actually found with that shape, in a classical and citable form with an **iff** (not just one
   direction), is **Wagon & Wilf, "When are subset sums equidistributed modulo m?"**, Electron. J.
   Combin. **1** (1994), #R3 — not named in the brief at all. See §5.1.
2. **Correction**: HKCSS 1994 (Hammons–Kumar–Calderbank–Sloane–Solé) is *not* about negacyclic Z4
   codes or `Z4[x]/(x^{2^s}+1)`; it is about **cyclic** Z4 codes of **odd** length `n=2^m-1` (Kerdock
   via Gray map + a check symbol). The negacyclic/`2^s`-length literature is Blackford 2003 /
   Dinh–López-Permouth 2004 / Dinh 2005 instead. See §4.3.
3. **Best-attested new fact for 4.3**: Dinh–López-Permouth 2004 and Dinh 2005 (citation-level only,
   originals paywalled) say `GR(2^a,m)[x]/(x^{2^s}+1)` (our negacyclic ring) **is a chain ring** for
   every `a,m`; by contrast a directly-read companion paper states the **cyclic** ring
   `GR(2^a,m)[x]/(x^{2^s}-1)`, `a>1`, is local with simple socle but **not** a chain ring. So the
   "ideal lattice" the brief asks to transcribe (4.3 deliverable) is, in the negacyclic case, simply a
   **total chain** `0=(γ^ρ)⊂⋯⊂(γ)⊂R` — but we could not pin down the generator `γ` or `ρ` from a
   primary source; this is the single largest retrieval gap below.
4. **Primary-read find, directly on point for 4.2**: Massey–Costello–Justesen 1973 (full text
   obtained), Theorem 1.1 (the "weight-retaining property") plus Lucas' theorem gives an **exact**
   formula for the minimum weight of the ideal `(z^i) ⊂ F_2[z]/(z^{2^a})`: it is
   `min_{i≤j<2^a} 2^{popcount(j)}`, attained at `i` itself exactly when `i`'s binary form is
   `1^{u-1}0^{m-u}1` (their Theorem 2, giving `d=2^u`). This is a ready-made, exact tool for "does a
   specific word lie in a specific power of the radical" (item 4.2's stated motivation).
5. **Negative result, honestly reported**: no paper under any of the names we tried ("pair-free",
   "no two elements differ by n/2", "antisymmetric sets modulo n", "(x,x+h)-free") treats our exact
   antipodal-pair-free condition on `Z/2^m`. The nearest published notion, Balandraud–Girard–
   Griffiths–Hamidoune's `S∩(−S)=∅` ("subset sums in abelian groups"), is a **different** pairing
   (negation, not shift-by-`h`) and a different question (sumset *size*, not counts `N_j(u)`).

---

## ITEM 4 — `𝔽_2[ℤ/2^a]`, Z4-negacyclic codes, Galois rings, Reed–Muller

### 4.0 Corrections to the brief, up front

- **HKCSS 1994** (`arXiv:math/0207208`, primary read of the arXiv HTML for the relevant passages):
  the paper is about **cyclic** codes over `Z4` of **odd** length `n = 2^m − 1` (`m` odd, `m ≥ 3`),
  *not* about negacyclic codes or `Z4[x]/(x^n+1)`. Verbatim: the paper states "The discussion of
  `Z4[x]/(X^n−1)` focuses on standard cyclic codes" and gives the Gray map `φ(c)=(β(c),γ(c))` via the
  table `0↦(0,0)`, `1↦(0,1)`, `2↦(1,1)`, `3↦(1,0)`, with `c = α(c)+2β(c)`. Kerdock theorem quoted
  verbatim (their Theorem 10): "let `𝒦⁻` be the cyclic code of length `n` over `Z4` with generator
  polynomial `g(X)`, and let `𝒦` be obtained from `𝒦⁻` by adjoining a zero-sum check symbol. Then for
  odd `m≥3` the binary image `K=φ(𝒦)` … is a nonlinear code of length `2^{m+1}` … equivalent to the
  Kerdock code." Ring: `Z4[x]/(x^{2^m-1}-1)`, odd length. **Relevance: none directly** — wrong length
  regime (`2^m−1`, not `2^s`); cite it in the brief's "item 3" (Z4-linearity) sense only, not for 4.3.
- **Gao's paper is 1997, not 1996**: "On the number of zero sum subsequences", *Discrete Math.* **163**
  (1997), 267–273. A *different* Gao paper exists from 1996 ("Two addition theorems on groups of
  prime order", *J. Number Theory* **56** (1996), 211–213). Read status: abstract-level (title/venue
  corroborated by search only).
- **Kasami–Lin–Peterson** date pinned down: "New generalizations of the Reed–Muller codes—I: Primitive
  codes", *IEEE Trans. Inform. Theory* **14** (1968), 189–199 (companion: "Some results on cyclic
  codes which are invariant under the affine group…", *Information and Control* **11** (1967),
  475–496). **Regime clarification**: this paper makes RM codes cyclic by **dropping one digit**, i.e.
  it is about the **punctured, odd length `2^m−1`** cyclic code, not the un-punctured length-`2^m`
  code. Our `𝔽_2[ℤ/2^a] = 𝔽_2[z]/(z^{2^a})` (un-punctured, even length `2^a`) is instead the
  Berman 1967 / Massey–Costello–Justesen 1973 "repeated-root cyclic code" regime — a different paper
  family than Kasami–Lin–Peterson, despite both being routinely cited together as "RM = cyclic code".
- Davis–Jedwab full citation confirmed as printed in the brief: "Peak-to-Mean Power Control in OFDM,
  Golay Complementary Sequences, and Reed–Muller Codes", *IEEE Trans. Inform. Theory* **45**(7)
  (1999), 2397–2417.

### 4.1 Jennings' theorem, augmentation ideal, squares, Frobenius

- **Jennings' theorem** (as reconstructed from several corroborating secondary summaries of the
  standard modular-representation-theory statement; Jennings' 1941 *Duke Math. J.* original not
  obtained — **read status: second-hand**). Statement as found: for a finite `p`-group `P` and
  `k=𝔽_p`, define the dimension subgroups `Δ_i(P)` (the fastest-decreasing central series with
  elementary-abelian `p`-group quotients, `Δ_i(P) = [P,Δ_{i-1}(P)]·Δ_{⌈i/p⌉}(P)^p`) and
  `A_i(P) = {g∈P : g−1 ∈ rad^i(kP)}`. Jennings' theorem: `A_i(P) = Δ_i(P)` for all `i`, and a basis of
  `Δ_i/Δ_{i+1}` lifts (via `x↦x−1`) to a basis of the radical layer `rad^i(kP)/rad^{i+1}(kP)`.
  Ring: `𝔽_p[P]`, general finite `p`-group `P`. Direction: exact/structural (not a valuation bound).
  **Relevance**: this is genuinely the tool used to compute Loewy series of `𝔽_p[(ℤ/p)^m]`-type
  algebras (elementary abelian `P`), which is Berman's RM setting (see 4.2) — **not** obviously needed
  for our cyclic `ℤ/2^a`.
- **Correction/simplification we flag**: for `P` **cyclic** `= ℤ/2^a`, Jennings' apparatus is not the
  operative tool. `𝔽_2[ℤ/2^a] = 𝔽_2[z]/(z^{2^a})` is *already* a local (in fact chain) ring with unique
  maximal ideal `(z)`, so `rad^i = (z^i)` trivially for `i=0,…,2^a`, by elementary commutative algebra
  — no dimension-subgroup machinery is needed because a cyclic `p`-group's only "dimension subgroups"
  in the relevant range collapse to the full group filtered by index. We could not find a source that
  states this reduction explicitly (it seems to be treated as folklore in the repeated-root-cyclic-code
  literature of §4.2); we flag it because citing "Jennings' theorem" for `𝔽_2[ℤ/2^a]` invokes more
  machinery than the cyclic case actually needs.
- **Squares / Frobenius `𝔽_2[ℤ/2^a] → 𝔽_2[ℤ/2^{a−1}]`**: we did **not** find a paper stating "which
  elements of `𝔽_2[ℤ/2^a]` are squares" as a named theorem (searched directly; no hits). This is an
  elementary one-line consequence of Frobenius being an `𝔽_2`-algebra endomorphism of any
  characteristic-2 ring — **not sourced from a citation, included only because item 4.1 explicitly
  asked for it, and flagged as such**: for `x=Σc_iz^i ∈ 𝔽_2[z]/(z^{2^a})`, `x^2 = Σc_iz^{2i}` (since
  `c_i∈𝔽_2`), so the image of squaring is the `𝔽_2`-span of `{z^{2i}: 0≤i<2^{a-1}}`, an `𝔽_2`-subalgebra
  isomorphic (via `z^2↦w`) to `𝔽_2[w]/(w^{2^{a-1}}) ≅ 𝔽_2[ℤ/2^{a-1}]`, matching the brief's claimed
  Frobenius map exactly. **Read status: self-derived, not literature; not a "finding".**

### 4.2 Binary cyclic codes of length `2^a` and minimum weight of radical powers

- **Berman 1967** (second-hand only, via a 2022 paper's summary; original not obtained): established
  binary RM codes `RM(r,m)` as ideals `J^{m-r}` in `𝔽_2[(ℤ/2)^m]` (`J` = radical), i.e. in the
  **elementary abelian** group algebra. **Ring mismatch to flag**: this is a *different ring* from the
  brief's `𝔽_2[ℤ/2^a]` (cyclic, one generator) — both are "the mod-2 group algebra of a 2-group" but
  have very different Loewy structure (`J` is not principal for `(ℤ/2)^m`, `m>1`, unlike the cyclic
  case). Whether Berman's *same* 1967 paper also treats the cyclic length-`2^a` repeated-root case is
  unresolved from what we retrieved; that construction is unambiguously in Massey–Costello–Justesen
  1973 below.
- **Massey, Costello, Justesen, "Polynomial weights and code constructions", *IEEE Trans. Inform.
  Theory* 19(1) (1973), 101–110 — PRIMARY READ IN FULL** (PDF text extracted directly, verified
  page-by-page, not a tool-summarised fabrication).
  - **Theorem 1.1** (verbatim): "Let `I` be any finite nonempty set of nonnegative integers with least
    integer `i_min` and let `P(x) = Σ_{i∈I} b_i(x+c)^i` where `c` and each `b_i` is a nonzero element
    of `GF(2^r)`. Then `W[P(x)] ≥ W[(x+c)^{i_min}]`" (`W[·]` = Hamming weight). Verbatim remark for
    `r=1`: "the binary `2^n × 2^n` matrix whose `(i+1)`th row is the sequence of coefficients in
    `(x+1)^i`, i.e., the `(i+1)`th row of Pascal's triangle reduced modulo 2, has the property that any
    sum of its rows has Hamming weight at least as great as the uppermost row included in the sum."
    Ring: `𝔽_2[x]` (unreduced polynomial ring; used inside `𝔽_2[x]/(x^{2^m}+1)` below). **Direction:
    lower bound on Hamming weight** (a combinatorial, not `𝔭`-adic, tool — but exactly analogous in
    shape to what item 2/T4 wants).
  - **Theorem 2** (verbatim): "For `2 ≤ u ≤ m`, the `(n=2^m, k=2^{m-u+1}-1)` binary repeated-root
    cyclic code generated by `g(x)=(x+1)^{n-k}` [`i = 2^m − 2^{m-u+1} + 1`] is a subcode of the `u`-th
    order binary Reed–Muller code having the same minimum distance `d=2^u` as the parent code." The
    binary form of `i` is `u−1` leading 1's, a run of `m−u` zeros, then a trailing 1 (so
    `popcount(i)=u`). Ring: `𝔽_2[x]/(x^{2^m}+1) = 𝔽_2[z]/(z^{2^m})` under `z=x+1` — **exactly** the
    brief's `𝔽_2[ℤ/2^a]`, `a=m`. **Direction: exact minimum distance** (both a lower bound from
    Theorem 1.1 and an explicit generator codeword attaining it).
  - **Our synthesis** (combining Theorem 1.1 with Lucas' theorem — "already on our shelf" per the
    brief — **not a verbatim quote, flagged as our own combination**): for a *general* `i`, the ideal
    `(z^i) ⊂ 𝔽_2[z]/(z^{2^a})` has minimum weight `= min_{i≤j<2^a} W[(x+1)^j] = min_{i≤j<2^a}
    2^{popcount₂(j)}` (Lucas gives `W[(x+1)^j]=2^{popcount(j)}`); Theorem 2's special `i` is exactly
    the case where `j=i` is already the minimiser. **This directly answers item 4.2's stated
    motivation** ("does a specific word lie in a specific power of the radical" ⟺ is its weight ≥ the
    exact minimum weight of that radical power, now computable in closed form).
- **McEliece's theorem** (secondary, corroborated across several independent web summaries with
  matching content, but exact phrasing not verified against McEliece's own 1972 report — **read
  status: corroborated secondary, unverified verbatim**): "The weight of every codeword in `RM(r,m)`
  is divisible by `2^{⌈m/r⌉−1}`", and this bound is **sharp**: "for each pair `(r,m)` there is a
  codeword of `RM(r,m)` with weight divisible by `2^{⌈m/r⌉−1}` only." Ring: `𝔽_2[(ℤ/2)^m]` /
  Boolean cube (elementary abelian, same mismatch as Berman above). **Direction: lower bound
  (divisibility) + a sharpness clause.** Relevance: `(T4)` wants an *upper* bound on `v_2`, so
  McEliece's theorem is the wrong direction on its own, but its sharpness half is exactly the *shape*
  of exact-valuation statement `(T4)` wants as a model, in a closely parallel (but not identical) ring.
- **Kasami–Tokura**, "On the weight structure of Reed–Muller codes", *IEEE Trans. Inform. Theory*
  **16**(6) (1970), 752–759 — second-hand summary only (not independently verified): characterises
  codewords of `RM(r,m)` of weight `< 2·w_min`; later extended (attribution of the extension not
  pinned down) to weight `< 2.5·w_min`. Same elementary-abelian ring-mismatch caveat as above.

### 4.3 `ℤ4`-linear and negacyclic codes — PRIORITISED SUB-ITEM

- **Dinh & López-Permouth, "Cyclic and negacyclic codes over finite chain rings", *IEEE Trans. Inform.
  Theory* 50(8) (2004), 1728–1744** — citation-level / secondary (original IEEE paywalled, not
  obtained), but the specific claim below was corroborated **identically across two independent
  secondary sources** (a 2026 arXiv survey and an independent search summary): the ambient ring
  `R = ℤ_{2^a}[x]/⟨x^{2^s}+1⟩` (negacyclic, Galois ring `GR(2^a,1)=ℤ_{2^a}`, i.e. `m=1`) **is a chain
  ring**. Ring: `ℤ_{2^a}[x]/(x^{2^s}+1)`. Direction: exact structural fact (not a valuation bound
  per se, but the prerequisite for one).
- **Dinh, "Negacyclic codes of length `2^s` over Galois rings", *IEEE Trans. Inform. Theory* 51(12)
  (2005), 4252–4262** — citation-level / secondary (original not obtained): extends the chain-ring
  result to **general** `GR(2^a,m)` (arbitrary `m`): `R = GR(2^a,m)[x]/⟨x^{2^s}+1⟩` **is a chain
  ring** for every `a,m`; the paper "completely obtains" the structure of all such negacyclic codes and
  their duals, and computes the Hamming and homogeneous distances of *every* ideal (i.e. of the whole
  chain). This is the paper the brief's item 4.3 deliverable is really asking to transcribe.
  - **Consequence we can state on general grounds** (quoting a directly-read general fact, Proposition
    2.1 of a 2026 survey preprint `arXiv:2607.01771`, **primary read of the relevant excerpt**): "The
    ideals [of a finite chain ring `ℛ` with maximal ideal `⟨γ⟩`] form a chain:
    `⟨0⟩=⟨γ^ρ⟩⊂⟨γ^{ρ-1}⟩⊂⋯⊂⟨γ⟩⊂ℛ`", each ideal `⟨γ^i⟩` of size `q^{ρ-i}` (`q` = residue field size).
    So the "ideal lattice" of the brief's ring `ℤ[ζ_n]/4 ≅ (ℤ/4)[z]/((1+z)^h+1)` (`a=2,m=1,2^s=h`) is,
    by Dinh 2005, **exactly this total chain** — not a more complex lattice.
  - **RETRIEVAL GAP (largest one in this scan)**: we could not obtain, from any source we actually
    read, the *explicit* identity of the generator `γ` (is it `Y+1`? `2`? a product?) or the exact
    nilpotency index `ρ` for `R=Z4[Y]/(Y^h+1)` specifically, as printed in Dinh 2005 — the original
    IEEE paper was not accessible to us. **We note, but do not claim as literature**, that the brief's
    own identity (vi) — `z^h ≡ 2(1+z^{h/2}) mod 4` — is exactly the flavour of relation
    ("`(Y+1)^h` is `2×`a unit, so `(Y+1)` and `2` generate the same ideal at that depth") that would
    explain a chain ring of length `2h`; this is **our own observation, unverified against Dinh's
    text**, offered only as a plausibility cross-check.
- **Contrast, directly read**: for the **cyclic** (not negacyclic) case `x^{2^s}−1` over `GR(2^a,m)`,
  `a>1` — Theorem 4.5 of a companion paper, **"On the Hamming weight of Repeated Root Cyclic and
  Negacyclic Codes over Galois Rings", `arXiv:0903.2791` — PRIMARY READ of the relevant excerpt via
  ar5iv** (verbatim): "The ambient ring `GR(2^a,m)[x]/⟨x^{2^s}−1⟩` is a finite local ring with simple
  socle but not a chain ring." Bibliography of that same paper, quoted verbatim: ref. [6] = "H. Q.
  Dinh. Negacyclic codes of length `2^s` over Galois rings. *IEEE Trans. Inform. Theory*, 51(12):
  4252–4262, 2005"; ref. [8] = "H. Q. Dinh and S. R. López-Permouth. Cyclic and negacyclic codes over
  finite chain rings. *IEEE Trans. Inform. Theory*, 50(8):1728–1744, 2004." **So: negacyclic (our
  case) ⇒ chain ring; cyclic, `a>1` ⇒ not a chain ring.** This distinction is worth flagging since the
  brief's phrasing risks conflating the two cases.
- **Blackford, "Negacyclic codes over `Z4` of even length", *IEEE Trans. Inform. Theory* 49(6) (2003),
  1417–1424** — citation-level only. Classifies all negacyclic `Z4` codes of even length via a
  transform approach (predates, and for the `2^s`-length case is subsumed by, Dinh–López-Permouth's
  chain-ring theorem); shows which binary linear cyclic codes are Gray images, gives a concatenated
  structure. Not independently verified beyond citation.
- **Overall read-status caveat for 4.3**: everything above beyond the two `arXiv` excerpts we actually
  fetched is second-hand (search-engine summaries of paywalled IEEE papers). Treat the "chain ring"
  claim as well-corroborated (multiple independent, consistent secondary sources) but not as a primary
  read.

### 4.4 Reed–Muller / Walsh spectra, Golay pairs

- **Davis & Jedwab 1999** (citation confirmed, see 4.0) — secondary/citation-level: constructs Golay
  complementary sequences of length `2^m` as elements of specific second-order cosets of `RM(1,m)`
  inside `RM(2,m)`. A stated count formula ("`m!/2·2^{h(m+1)}` complementary sequences…") appeared in
  only one search summary and **could not be independently corroborated — flag as unverified.**
  Relevance: this is the literature's version of the brief's own §50 "comb"/interference reading, at
  the level of naming only; not independently re-derived here.
- **Carlet et al., arithmetic Walsh transform (AWT) papers** (e.g. "On the Arithmetic Walsh
  Coefficients of Boolean Functions", *Des. Codes Cryptogr.* (2013)) — found via search, **not
  fetched in full**. Summarised claim (second-hand): a Boolean function's ordinary Walsh coefficient
  divisible by `2^k` corresponds to all Hamming distances to affine functions being divisible by
  `2^{k-1}`. **Ring/domain mismatch to flag**: this is 2-adic divisibility of *integer-valued* ordinary
  Walsh–Hadamard coefficients of a fixed Boolean function — a different object from the brief's
  `e_j(T) ∈ ℤ[ζ_n]`. Would need translation, not direct transfer; flagged as a lead only.
- **Kasami–Tokura 1970** — see 4.2; same elementary-abelian ring mismatch applies if reused for (v).

---

## ITEM 5 — zero-sum and subset-sum counting over `ℤ/2^m`

### 5.0 Corrections

- Gao's paper is **1997**, not 1996 (see 4.0) — repeated here since it is item 5.2's own citation.
- The brief's strongest lead for 5.1 (Z.-W. Sun) turns out, on the two papers we could access, **not**
  to contain a theorem of the exact requested shape (see 5.1 below); the paper that does have almost
  exactly that shape is one the brief does not name at all: **Wagon & Wilf 1994** (§5.1, second half).

### 5.1 Sun's "unified theory" — what it actually says

- **Sun, "Unification of zero-sum problems, subset sums and covers of ℤ", *Electron. Res. Announc.
  Amer. Math. Soc.* 9 (2003), 51–60** — **abstract-level only** (full text not accessed). States it
  unifies zero-sum problems and subset sums via covering systems of `ℤ`, generalising EGZ and
  Alon–Tarsi. Ring: general finite abelian groups / integer covering systems.
- **Sun, "Zero-sum problems for abelian `p`-groups and covers of the integers by residue classes",
  *Israel J. Math.* 170 (2009), 235–252 [`arXiv:math/0305369`]** — **PRIMARY READ** of the theorem
  statements (via ar5iv HTML v8, corroborated **identically, word-for-word, across two independent
  fetches with different prompts** — treated as a reliable transcription despite being a rendered-HTML
  reconstruction of old LaTeX):
  - **Theorem 1.2 ("Olson's theorem", as cited inside Sun's paper)**, verbatim: "Let `p` be a prime and
    let `G` be an additive abelian `p`-group. Given `c,c_1,…,c_{d*(G)+1}∈G` we have
    `Σ_{I⊆[1,d*(G)+1]: Σ_{s∈I}c_s=c} (−1)^{|I|} ≡ 0 (mod p)`." Ring: `𝔽_p`. **Direction: exact
    congruence (mod p).** **This is NOT our `N_j(u)`**: it is a *signed, alternating-by-size* sum over
    **all** subset sizes simultaneously at the Davenport-constant threshold `d*(G)+1`, not a fixed-size
    count.
  - **Theorem 2.1 ("Main theorem")**, verbatim: "Let `G` be an additive abelian `p`-group. Suppose
    `A={a_s(n_s)}_{s=1}^k` is a `(d*(G)+p^h)`-cover of `ℤ`… Let `c_1,…,c_k∈G` and `m_1,…,m_k∈ℤ`. Then
    `|{I⊆[1,k]: Σ_{s∈I}c_s=c` and `Σ_{s∈I}m_s/n_s ∈ α+p^hℤ}| ≠ 1` for any `c∈G` and rational `α`."
    An **existence/non-uniqueness** statement (a count `≠1`), phrased via covering-system data with
    denominators `n_s` — a different shape from `N_j(u)` at fixed `|I|=j`.
  - **Corollary 2.2**, verbatim: "Let `{a_s(n_s)}_{s=1}^k` be an `m`-cover of `ℤ` and let
    `m_1,…,m_k∈ℤ`. Assume that `m` is a prime power. Then `Σ_{s∈I}m_s/n_s ∈ mℤ` for some
    `∅≠I⊆[1,k]`." Again existence, not a count/parity statement.
  - **Conclusion for 5.1**: Sun's paper, as retrieved, does **not** contain a direct theorem of the
    shape "`#{I: |I|=k, ΣI≡r mod p^a} ≡ 0 mod p`" with fixed `|I|=k` as its own hypothesis; its
    theorems are indexed by covering-system data (denominators `n_s`) and conclude existence/
    non-uniqueness or an alternating-sign congruence over *all* sizes at once. **This is a correction
    to the brief's expectation of 5.1**, reported as instructed. A specialisation to ordinary fixed-`j`
    subset sums may exist as a corollary we did not locate, or may require re-deriving (out of scope
    here).
  - Read status caveat: the claim "no corollaries are stated exclusively for `p=2` or `ℤ/2^a`" is
    itself only as reliable as the two targeted fetches made (not a cover-to-cover read of the paper).

### 5.1, continued — the actual best match: Wagon & Wilf 1994

- **Wagon, Wilf, "When are subset sums equidistributed modulo `m`?", *Electron. J. Combin.* 1 (1994),
  #R3.** **Read status: corroborated secondary** — the exact phrase below was reproduced **identically
  across three independent search/fetch calls**; the PDF itself could not be parsed by our tools
  (binary/compressed stream), so this is not a primary read, but the triple corroboration gives it
  higher confidence than a single secondary summary.
  - **Exact statement (as transcribed)**: for `T={1,…,n}` and its `t`-element subsets `S`, with
    `f(S)=ΣS`: the `\binom nt` values `f(S)` are equidistributed modulo `m` **if and only if**
    `(q^m-1)/(q-1)` divides the Gaussian binomial `\binom nt_q` (as a polynomial in `q`), **equivalently:
    for every divisor `d>1` of `m`, `t mod d > n mod d`.**
  - Ring/domain: the subset-sum generating function `Σ_S q^{ΣS} = q^{\binom t2}\binom nt_q`, factored
    over cyclotomic polynomials `Φ_d(q)`, `d|m` — evaluated at roots of unity, i.e. living in `ℤ[ζ_m]`
    after specialisation. This is a close relative of the brief's own `q`-binomial machinery
    (identity (i)).
  - **Direction: EXACT — an iff criterion**, not a one-directional bound. This is the single closest
    match in shape to what item 5.1 asked for, even though: (a) its domain is the plain interval
    `{1,…,n}` (our ground state `H`, not a general fold-injective `T`), and (b) its notion of
    "balanced" is **full equidistribution mod any `m`**, of which our antipodal balance
    (`N_j(u)=N_j(u+h)`) is only the `d=2` case (`t mod 2 > n mod 2`, i.e. `t` odd, `n` even).
  - **Relevance to (T1)–(T4), one sentence**: for `T` equal to an interval specifically, Wagon–Wilf's
    `d=2` specialisation gives a classical, independently-discovered, **exact** criterion for
    antipodal balance that looks like it should specialise to (or generalise) the brief's own
    identity (i) (`e_l(H)`'s vanishing via the `q`-binomial theorem) — **we did not check this
    equivalence** (checking it would be a derivation, out of scope for this literature pass), but flag
    it as the strongest concrete lead surfaced in this item.
  - We searched further for any paper connecting Wagon–Wilf to "antipodal pair" language and found
    none; the connection above is our own observation, not the literature's.

### 5.2 Kisin, Gao, Gao–Geroldinger, Olson, EGZ `p`-adic refinements

- **Kisin, "The number of zero sums modulo `m` in a sequence of length `n`", *Mathematika* 41(1)
  (1994), 149–163** — abstract-level only. Statement (as summarised, not independently verified from
  full text): for primes `p,q`, integer `α`, and `m ∈ {p^α, p^α q}`, every sequence has at least a
  certain count of length-`m` subsequences summing to `0 mod m`; the paper argues the result likely
  fails for `m` outside this restricted form. **Shape mismatch to flag**: this fixes the subsequence
  length *equal to the modulus* `m` (an EGZ-type constraint), unlike our `N_j(u)` where `j` and the
  modulus `n=2^m` vary independently. Ring: `ℤ/m`. Direction: lower bound on a count (existence, not
  parity).
- **Gao, "On the number of zero-sum subsequences", *Discrete Math.* 163 (1997), 267–273** [year
  corrected, see 5.0] — abstract-level only, not independently read.
- **Gao & Geroldinger, "Zero-sum problems in finite abelian groups: a survey", *Expositiones Math.*
  24 (2006), 337–369** — abstract-level only; citation matches the brief.
- **Olson, "A combinatorial problem on finite Abelian groups, I", *J. Number Theory* 1 (1969), 8–10**
  (and Part II, 1969) — abstract-level only. Summarised result: Davenport constant of `(ℤ/p)^d` is
  `pd−d+1`. **Ring mismatch**: elementary abelian `(ℤ/p)^d`, not cyclic `ℤ/p^a` (whose Davenport
  constant is the classical, trivial `p^a`). Direction: exact formula, but for a different invariant
  (threshold for existence of *some* zero-sum subsequence, not parity of a count).
- **Erdős–Ginzburg–Ziv / Kemnitz–Reiher**: Kemnitz's conjecture `s(ℤ_p^2)=4p−3`, proved by Reiher
  (2003–04, independently corroborated by Di Fiore); classical EGZ constant `s(ℤ^k)=2k−1`. Ring:
  `ℤ_p^2` / `ℤ^k` — not cyclic `ℤ/2^m`. Direction: exact. **House-fence note**: not applicable here —
  Kemnitz/EGZ are legitimately settled results, not in the circulant-Hadamard/Barker genre. Relevance:
  background only; no `2`-power-specific refinement beyond Olson's general `p`-group Davenport-constant
  work was found.

### 5.3 Polynomial-method / restricted-sumset theorems, equidistribution

- **Alon, Nathanson, Ruzsa, "The polynomial method and restricted sums of congruence classes",
  *J. Number Theory* 56 (1996), 404–417** [full citation now pinned down; brief gave only author
  names] — restricted-sumset results over `ℤ/p` via Combinatorial Nullstellensatz-type polynomial
  methods. **Ring mismatch**: prime `p`, not prime-power `2^m`, in what we found; no `p^k`-specific
  extension located.
- **Dias da Silva & Hamidoune**, proof of the Erdős–Heilbronn conjecture (1994) — exact venue not
  pinned down beyond "a Bull. LMS-type venue" in our search. Summarised theorem: `|h^∧A| ≥
  min{p, h(|A|−h)+1}` for `A ⊆ ℤ/p` (restricted `h`-fold sumset). **Ring mismatch**: prime `p` only.
- **Hamidoune, Lladó, Serra, "On restricted sums", *Combinatorics, Probability and Computing* (2000)**,
  and the related survey "Restricted set addition in Abelian groups: results and conjectures",
  *J. Théor. Nombres Bordeaux* 17 (2005) — citations located but **exact statements not retrieved**
  (search-summary level only; not independently verified).
- **Balandraud, Girard, Griffiths, Hamidoune, "Subset sums in abelian groups", `arXiv:1112.1929`
  (2011)** — **PRIMARY READ** (direct quote extraction via ar5iv) of the statement excerpts:
  - Definition: for `S⊆G`, `Σ(S)` = the **set** of subset sums of `S` (distinct values only — **not**
    counted with multiplicity, unlike our `N_j(u)`, and not restricted to a fixed subset size `j`).
  - **Theorem 1.2**, verbatim: "Let `G` be a finite abelian group, and let `S⊆G` be such that
    `S∩(−S)=∅` and `|S|≥2`. Then one of the following holds: (i) `|Σ(S)|≥|S|(|S|−1)/2+3`; (ii) There
    is a non-empty subset `S'⊆S` for which `|Σ(S')|>|⟨S'⟩|/2`." (For odd `|G|`, (ii) is replaced by an
    explicit lower bound.)
  - **Theorem 1.5** (symmetric sets), verbatim: "Let `G` be a finite abelian group, and `S⊆G∖{0}` a
    symmetric subset `[S=−S]` with `|S|≥4` for which `Σ(S)` is aperiodic. Then
    `|Σ(S)|≥|S|(|S|−2)/4+5`…"
  - **Theorem 1.7** (periodic case): a further refinement using the period `K` of `Σ(S)`.
  - **Critical note on "`S∩(−S)=∅`"**: this is a **genuinely different** "pair-free" condition from
    the brief's "fold-injective" (no `t,t+h` both in `T`, `h=n/2`). In `ℤ/n`, `S∩(−S)=∅` pairs `t`
    with `−t=n−t` (negation), which coincides with our `t↔t+h` pairing only when `−t≡t+h`, i.e.
    `2t≡h (mod n)` — a condition on special `t`, not all `t`. **So this paper's "pair-free" sets are
    not our fold-injective sets in general.** Ring: general finite abelian `G`. **Direction: lower
    bound on sumset size** (a cardinality statement, not a divisibility/valuation statement at all —
    off the item-5 direction axis entirely). **Relevance to (T1)–(T4): weak** — different question
    (distinctness of sums as a set, not exact counts and their parity); flagged only as a possible
    source of Fourier/Kneser-type proof technique, not a citable result for `(K1)`.
- **"When are subset sums equidistributed modulo m?"** — see §5.1 above; logically also an answer to
  part of 5.3's "equidistribution failures" ask (the *iff* directly characterises failures too, via
  the negation of the stated divisor condition).

### 5.4 Sets with no antipodal pair, under any name

- **Searched** (as separate queries): "pair-free" + `ℤ/2^m`; "no two elements differ by n/2"; "half-
  plane sets" + modulus; "antisymmetric sets modulo n"; "(x,x+h)-free"; each combined with "subset
  sum(s)" and/or "antipodal pair". **Negative result**: no paper using any of these names for our
  precise notion (`T⊂ℤ/2^m` with no `t,t+h` both in `T`) was found. The nearest published notion under
  a similar name is Balandraud–Girard–Griffiths–Hamidoune's `S∩(−S)=∅` (§5.3), which we showed above
  is a provably different condition on `ℤ/2^m` in general. **Item 5.4 is unanswered by the literature
  under the names tried**; reported as a negative result with the search terms logged, per the brief's
  own rules of engagement (§5, rule 5).

---

## COULD NOT RETRIEVE (register)

- **Sun, ERA-AMS 2003** — full text (only abstract-level obtained; no arXiv/ar5iv HTML found for the
  ERA-AMS venue specifically — it may only exist as the arXiv preprint that later became the 2009
  Israel J. Math. paper, which we *did* read; the ERA-AMS announcement itself was not separately
  fetched).
- **Dinh & López-Permouth 2004** and **Dinh 2005** (both *IEEE Trans. Inform. Theory*) — original
  papers, paywalled; only citation-level / secondary-summary access obtained. This is the single
  biggest gap: we cannot quote the exact generator `γ` or nilpotency index `ρ` of the chain ring
  `Z4[Y]/(Y^h+1)` from a primary source (§4.3).
- **Blackford 2003** — original paper, paywalled; citation-level only.
- **Massey–Costello–Justesen, Theorem 1** (the general `GF(2^r)`, `r>1` case, as opposed to the `r=1`
  Theorem 1.1 we transcribed) and their later sections III (p-ary Reed–Muller, convolutional-code
  constructions) — we read pages 1–7 of an 11-page PDF in full; sections beyond that were not needed
  for item 4.2 and were not transcribed.
- **Berman 1967** (original) — not obtained at all; only a 2022 paper's one-paragraph summary of it.
- **Kasami–Tokura 1970**, **Carlet et al.'s AWT papers**, **Davis–Jedwab's exact sequence-count
  formula** — search-summary level only; PDFs not fetched (given the observed unreliability of PDF
  text extraction via the web-fetch tool on other documents in this session, we did not attempt these
  without a higher expected payoff).
- **Kisin 1994, Gao 1997, Gao–Geroldinger 2006, Olson 1969 (I & II), Hamidoune–Lladó–Serra "On
  restricted sums" 2000** — all abstract-level only; none of their PDFs were fetched.
- **Wagon–Wilf 1994, full PDF** — attempted (`combinatorics.org` PDF link); the fetch tool could not
  parse the binary PDF stream and returned no text. The theorem statement we report was corroborated
  identically across three independent search-engine summaries instead, which we judged sufficient to
  report as "corroborated secondary" rather than "primary read", per the brief's PDF-fabrication
  warning.
- **Dias da Silva & Hamidoune (1994), Alon–Nathanson–Ruzsa 1996 (full text)** — citation-level only.
