# LITERATURE RESEARCH PROMPT — THE SMOOTH DOMAIN — 2026-09-08

**What this file is.** A self-contained brief to hand to a literature-research agent or session.
It carries all the context that agent needs; it does **not** assume it has read this repo. It has
two halves: a **ranked list of what we think is missing** (items 1–6, the properties of the smooth
domain `μ_{2^m}` and of `ℤ[ζ_{2^m}]` that our proof programme has *not* used), and a **broad scan**
(item 7) of how smooth domains are used across cryptography, coding theory, quantum computation,
signal processing, physics and combinatorics — so that the agent finds the properties *we have not
thought of*, not only the ones we name. Copy from the `---` line down. Companion to
`notes/LIT_RESEARCH_PROMPT_20260813.md` (the Stepanov/novelty brief; its report is
`notes/LITREVIEW_20260813_stepanov_novelty.md`); this brief is about the *arithmetic of the
domain*, that one was about the *finite-field counting*.

**Why now.** Between §51 and §58 of `notes/PRIZE_PROOF_NS1003_20260907.md` the keystone `(K1)` of
the characteristic-zero half of our chain was reduced, through exact identities, to elementary
statements about integers and about the group algebra `𝔽_2[ℤ/2^a]` — and the proof was still not
found. The reductions used a definite list of properties of the smooth domain (§"What we have
used" below). The refutation of our own conjecture `(K1⁺)` at conductor `64` (§57) and the exact
growth law of the worst family (§58) say precisely what shape a proof cannot have (no fixed number
of `2`-adic layers; no coarse projection) and what shape it must have (an *upper* bound on a
`2`-adic valuation, uniform in the conductor). That is a well-defined literature question: **which
theories give exact or upper-bounded `𝔭`-adic valuations of sums of `2`-power roots of unity, and
which structures of the cyclotomic `ℤ_2`-tower have we left on the table?**

---

## THE BRIEF

You are doing **literature research only**: find, read, and report exact statements. Do not attempt
to prove anything new, and do not extend or "improve" a source's theorem — we need its hypotheses
and constants as printed. Where the true statement is weaker than what this brief says we remember,
**say so plainly**; a correction is a more valuable result than a confirmation. Where a source
already contains one of *our* statements (the "What we have proved" list below), **say so first**:
a rediscovery is the single most important thing for us to learn.

### Dictionary (our words ↔ standard words), so that you can search

| ours | standard |
|---|---|
| **smooth domain** | the multiplicative subgroup `μ_n ⊂ 𝔽_p^×` (or `⊂ ℂ^×`) of order `n = 2^m`; the FFT-friendly / NTT / "smooth-order" evaluation domain of STARKs and FRI |
| `ζ`, `h` | `ζ = ζ_n = e^{2πi/n}`, `h = n/2`; `ζ^h = −1` (the **antipode**) |
| **the fold** | the squaring map `μ_n → μ_{n/2}`, `x ↦ x²`; radix-`2` FFT butterfly; `T ↦ T mod h` on exponents |
| **fold-injective** | `T ⊂ ℤ/n` contains no antipodal pair `\{t, t+h\}` (at most one element of each coset of the order-`2` subgroup) |
| **record polynomial**, **records** | `E_T(X) = ∏_{t∈T}(1 + ζ^tX) = Σ_j e_j(T)X^j`; `e_j(T)` = elementary symmetric functions of the points `\{ζ^t\}_{t∈T}` |
| **strong antichain** | `\{ζ^u\}_{0≤u<h}` is a `ℤ`-basis of `ℤ[ζ_n]`; the only minimal vanishing sums of `2^m`-th roots of unity are antipodal pairs `ω + (−ω)` (Lam–Leung 2000) |
| **the shadow** | reduction modulo `2` (or modulo `𝔭 = (1−ζ)`), residue field `𝔽_2` |
| `v` | the `𝔭`-adic valuation on `ℤ[ζ_n]` normalised by `v(1−ζ) = 1`, so `v(2) = h` and `v(1−ζ^s) = 2^{v_2(s)}` for `0 < s < n`; `v_2 = v/h` is the usual `2`-adic valuation |
| **deep**, **depth** | `e_j(T)` is *deep* if `2 \mid e_j(T)` (`v ≥ h`); its *depth* is `⌊v_2(e_j(T))⌋` |
| **the ground state** | the half-arc `H = [0,h) ⊂ ℤ/n` (one representative of every antipodal pair) |
| **the carry law**, **half-arc identity** | our mod-`4` criterion, §"What we have proved" (v) |
| **the section ladder**, **Frobenius tower** | our mod-`2^r` filtrations, (iv)–(v) below |
| **`(K1)`** | the keystone: *fold-injective `T`, `0 < j < \|T\|` ⟹ `e_j(T) ≠ 0`* |

### Background you need (and nothing more)

Let `n = 2^m`, `ζ = ζ_n`, `h = n/2`, `𝔭 = (1−ζ)` the unique prime of `ℤ[ζ_n]` above `2`
(totally ramified, `2 = ε(1−ζ)^h`, `ε` a unit), `v` as in the dictionary. For `T ⊂ ℤ/n` (a subset,
no multiplicities) the records `e_j(T) = Σ_{S⊂T, |S|=j}ζ^{ΣS}` are sums of `\binom{|T|}{j}` roots of
unity of order `n`. Writing `N_j(u) = \#\{S ⊂ T : |S| = j, ΣS ≡ u \pmod n\}` for the **subset-sum
counts**, the strong antichain gives, exactly,

> `e_j(T) = Σ_{u<h}\big(N_j(u) − N_j(u+h)\big)ζ^u`, hence
> **`e_j(T) = 0 ⟺ N_j(u) = N_j(u+h)` for all `u`, and `2^r \mid e_j(T) ⟺ 2^r \mid N_j(u) − N_j(u+h)` for all `u`.**

So `(K1)` says: *if `T` has no antipodal pair, its `j`-subset-sum counts are never exactly
antipodally balanced.* Antipodally closed sets `T = P ∪ (P+h)` have `E_T(X) = ∏_{p∈P}(1 − ζ^{2p}X²)`,
so all their odd records vanish; `(K1)` says the pair-free sets are the opposite extreme.

**Why this matters to us (one paragraph).** Our programme is a proof of the Ethereum Foundation
Proximity Prize (Reed–Solomon proximity gaps / mutual correlated agreement over the smooth domain
`μ_{2^{20}} ⊂ 𝔽_p^×`, `p < 2^{256}`). Its characteristic-zero half reduces to the statement that
vanishing records occur only for sets built from cosets of subgroups of `μ_n`; `(K1)` is that
statement for the smallest subgroup `\{1, −1\}`, and it is the only link of that half still open
in characteristic zero. Everything in this brief is about `(K1)` and its arithmetic; the descent
from `ℚ̄` to the named `256`-bit prime is a separate open step and **not** this brief's concern.

**What is known to us, exactly.**

- `(K1)` is proved for `n ≤ 32` (exhaustively, by two `2`-adic layers) and holds on every set ever
  tested at `n = 64, 128` (samples and structured families). It is **false with real weights**:
  `1·ζ_8^0 + 1·ζ_8^2 + \sqrt2·ζ_8^5 = 0`, so any proof must use integrality of the multiplicities —
  `(K1)` is a `2`-adic/Galois statement, not an archimedean one.
- **Prime-power analogue `(K1_p)`.** For `n = p^m`, if `T ⊂ ℤ/n` contains at most one element of
  each coset of the order-`p` subgroup, then `e_j(T) ≠ 0` for `0 < j < |T|`. Proved for `m ≤ 2`
  (every `p`, via the mod-`p` shadow below); verified exhaustively at `n = 27, 25, 49`;
  **conjectural for `m ≥ 3`**. (At prime order `n = p` the statement "every coefficient of
  `∏_{t∈T}(x − ζ_p^t)` is nonzero" follows from Tao's uncertainty principle
  `|\mathrm{supp} f| + |\mathrm{supp} \hat f| ≥ p + 1`; at prime-power order that principle fails and
  cosets are the obstruction.)
- **The mod-`p` shadow fails above the base.** The necessary condition "*for the fold
  `V ⊂ ℤ/p^{m−1}` of `T`, some `j`-subset-sum count `N_j^V(u)` is `\not\equiv 0 \pmod p`*" is a
  theorem at `m = 2` and is **false** at `(p, p^{m−1}) = (2,8), (2,16), (3,27)`, with explicit
  counterexamples seeded by complements of partial cosets of the order-`p` subgroup (none found at
  `(5,25), (5,125), (7,49)` in samples); so the proof must be `2`-adic, not mod-`2`.

**What we have proved (exact identities; each machine-checked; all in `ℤ[ζ_n]` or `ℤ[ζ_{2n}]`).**
Numbered so you can refer to them; if any is in the literature, tell us.

- **(i) Ground state.** `e_l(H) = ζ^{l(l−1)/2}\binom hl_ζ` (`q`-binomial theorem), and
  **`v(e_l(H)) = h − 2^{v_2(l)}` for `0 < l < h`**, from `v(1−ζ^s) = 2^{v_2 s}` and the identity
  `g(l) + g(h−l) = g(h) − h + 2^{v_2 l}`, `g(N) = Σ_{s≤N}2^{v_2 s}`. Also `E_H(X)E_H(−X) = 1 − X^n`.
  In `v_2`-units: `v_2(e_l(H)) = 1 − 2^{v_2 l}/h < 1`.
- **(ii) Twisted product.** Every fold-injective `T` is `T = (V∖s) ∪ (s+h)` with `V = H∖W`,
  `s ⊂ V`, and `E_T(X) = E_H(X)·E_s(−X)/\big(E_W(X)E_s(X)\big)`; so `e_j(T) = Σ_i e_{j−i}(H)c_i(W,s)`
  with every `v(e_{j−i}(H))` explicit by (i). "Deep" is a tie among ground-state terms.
- **(iii) Displacement / valuation ladder.** With `c_s = ζ^s − 1` and `Y = X/(1+X)`:
  `E_T(X) = (1+X)^{|T|}∏_{s∈T}(1 + c_sY)` (translate so `0 ∈ T`), so
  `e_j(T) = Σ_{i≤j}\binom{|T|−i}{j−i}ẽ_i` with `ẽ_i = e_i(\{c_s\})`, `v(ẽ_i) ≥` the sum of the `i`
  smallest weights `2^{v_2 s}`, equality iff the number of minimal-weight `i`-subsets is odd. In
  particular `\binom{|T|}{j}` odd ⟹ `e_j(T) ≠ 0`.
- **(iv) Frobenius tower (a relative norm).** Let `T̃ ⊂ [0,n)` be the integer lift of `T`, read at
  conductor `2n` (`ω = ζ_{2n}`, `ω² = ζ`), with records `ẽ_i = e_i^{(2n)}(T̃)`. Since the nontrivial
  automorphism of `ℚ(ζ_{2n})/ℚ(ζ_n)` sends `ω ↦ −ω`,
  **`E_T(−Y²) = E_{T̃}(Y)·E_{T̃}(−Y) = N_{ℚ(ζ_{2n})/ℚ(ζ_n)}E_{T̃}(Y)`**, i.e.
  `e_j(T) = ẽ_j² + 2(−1)^jΣ_{i<j}(−1)^iẽ_iẽ_{2j−i}`. Iterating climbs the tower `ℚ(ζ_{2^k})`.
  (In the variable `Y = 1 + U` this reads `E_T(−1−U') = (𝒩g)(U')` with `g(U) = E_{T̃}(1+U)`,
  `U' = (1+U)² − 1`, and `𝒩` the norm operator `(𝒩g)((1+U)²−1) = g(U)g(−2−U)` — **we believe this is
  Coleman's norm operator for the cyclotomic `ℤ_2`-tower; item 3 asks you to confirm.**)
- **(v) Digit formula, shallow law, carry law.** In `ℤ[ζ_{2n}]/2 = 𝔽_2[z]/(z^{2h})`, `z = ω − 1`,
  Lucas gives `ē_j(T̃) = Σ_m d_mz^m` with **`d_m = \#\{S ⊂ T̃ : |S| = j,\ m ⊆_{\rm bits} ΣS\} \bmod 2`**
  (`ΣS` the integer sum; `⊆_{\rm bits}` = binary-digit containment). **Shallow law:**
  `v(e_j(T)) = \min\{m : d_m = 1\}` whenever that minimum is `< h`. **Deep** iff `d_m = 0` for all
  `m < h`, i.e. `ē_j(T̃) = z^hw`; then, with `R = Σ_{i<j}ē_iē_{2j−i}` and `u = 1 + z` (so
  `𝔽_2[z]/(z^{2h}) = 𝔽_2[ℤ/2h]`, `u ↦` generator), **`4 \mid e_j(T) ⟺ (1 + z^h)w² = R`**, and after
  dividing by `z^h` this is an identity in `𝔽_2[ℤ/h]` between two explicit *shadows* of `T̃`:
  `Σ_{S : ΣS \bmod n < h}u^{ΣS} ≡ u^{h/2}Σ_{(S_1,S_2)\ \rm split,\ ΣS_1+ΣS_2\ \rm even}u^{(ΣS_1+ΣS_2)/2}`
  (the **half-arc identity**; split pairs are `|S_1| < |S_2|`, `|S_1| + |S_2| = 2j`). By Lucas the
  right side collapses to `R = Σ_{2^a≤j}Σ_{|I|=j−2^a}u^{2ΣI}ē_{2^{a+1}}(T̃∖I)` (a splitting of a
  `2e`-block is counted an odd number of times iff `e` is a power of `2`). Antipodally closed sets
  satisfy the half-arc identity (their odd records vanish); no fold-injective set at `n ≤ 32` does.
- **(vi) Eisenstein relation and integer Hasse form.** In `ℤ[ζ_n]`, `z = ζ − 1`, `h ≥ 4`:
  **`z^h ≡ 2(1 + z^{h/2}) \pmod 4`**, and with the integer Hasse counts
  `D_m = Σ_{|S|=j}\binom{ΣS}{m}` (`S ⊂ T̃`), `e_j(T) ≡ Σ_{m<h}C_mz^m \pmod 4`,
  `C_m = D_m + 2D_{h+m} + 2[m ≥ h/2]D_{m+h/2}`. So `4 \mid e_j(T)` is a statement about the parities and
  second binary digits of the Hasse-derivative counts of integer subset sums; the antipode enters only
  through the offsets `h` and `h/2`.
- **(vii) Section ladder mod `4`.** For `T = (V∖s) ∪ (s+h)`:
  `e_j(T) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R)`; the mod-`4` layer is `𝔽_2`-linear in `s` and is
  never reached at `n ≤ 32` (which is how `(K1)` at `n ≤ 32` is proved).
- **(viii) Refutation of `(K1⁺)` and the exact growth law.** Our conjecture `(K1⁺)`: "`4 ∤ e_j(T)` for
  fold-injective `T`" is **false**: `T = [0,32)∖\{0,16\} ⊂ ℤ/64`, `j = 15`, has `e_{15}(T) ≠ 0` with
  every coefficient `≡ 0 \bmod 4`. The family `T_h = [0,h)∖\{0,h/2\}` (the ground state minus one
  coset of the order-`2` subgroup of `ℤ/h`) at the middle layer `j = h/2 − 1` is self-similar,
  `T_h = 2T_{h/2} ⊔ (2[0,h/2)+1)`, whence
  `e_j(T_h) = Σ_lζ^{l²}\binom{h/2}{l}_ξ e_{j−l}(T_{h/2})`, `ξ = ζ² = ζ_h`, and
  **`M(h) := v(e_{h/2−1}(T_h)) = \min\big(h/2 + 2M(h/2),\ 5h/2 − 6\big)`, `M(4) = 2`**:
  `M = 2, 8, 24, 64, 154, 314, 634, 1274` at `h = 4, …, 512`, and `M(h) = 5h/2 − 6` for `h ≥ 64`.
  In `v_2`-units: **`v_2(e_{h/2−1}(T_h)) = 5/2 − 6/h`** — equivalently
  `e_{h/2−1}(T_h)·(1−ζ_n)^6/\big(4(1−i)\big)` is a `𝔭`-adic unit for all `h ≥ 64`. So the depth of the worst
  known family **saturates at `2`**; and no fixed number of `2`-adic layers proves `(K1)`.
  The two component laws behind (viii) are *measured*, not proved: splitting `e_j = P + ζQ` along
  `ℤ[ζ] = ℤ[ξ] ⊕ ζℤ[ξ]`, `v(P_{\rm mid}) = h/2 + 2M(h/2)` and, for every odd `j` with
  `b = v_2(j+1)`, **`v(ζQ_j) = h + 2^{b+1} − 6 + (h/2)[j = h/2−1]`** — a cancellation of exactly
  `2^{b+1} − 4` digits among `(j+1)/2` odd-`l` terms `ζ^{l²}\binom{h/2}{l}_ξ e_{j−l}(T_{h/2})` each of
  valuation `h − 2`. **We call this the `Q`-law; it is a finite-difference / Mahler-type identity among
  Gaussian binomials at a root of unity, and it is the open symbolic step.**

**The three open targets, exactly.**

- **(T1)** `(K1)` for all `m` (proved `m ≤ 5`).
- **(T2)** The `Q`-law above, as a theorem (which makes `M(h) = 5h/2 − 6` a theorem).
- **(T3)** Is there any fold-injective `T ⊂ ℤ/2^m`, `0 < j < |T|`, with `8 \mid e_j(T)` (depth `3`)?
  None is known; the worst known valuation is `v_2 = 5/2 − 6/h`.
- **(T4, the shape a proof must have)** a **uniform upper bound `v_2(e_j(T)) ≤ C`** for fold-injective
  `T` and `0 < j < |T|` proves `(K1)` outright (`e_j = 0` has `v = ∞`). This is the *opposite*
  direction from divisibility theorems (Ax–Katz, McEliece), which bound valuations from *below*.
  Literature that gives **exact** valuations (Stickelberger for Gauss sums, Kummer for binomials, our
  (i) for the ground state) is the model.

### What we have used (so that you look elsewhere)

1. The Galois group `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩` (dilations; complex conjugation; duality
   `e_{k−j}(T) = e_k(T)\overline{e_j(T)}`); `ℚ(√2)`, Pell units — found to be inessential (no
   `p`-analogue).
2. Total ramification at `2`: the `𝔭`-adic filtration, `v(1−ζ^s) = 2^{v_2 s}`, residue field `𝔽_2`
   ("every leading coefficient is `1`"), `v(2) = h` ("signs cost `h` digits").
3. The fold / radix-`2` split / self-similarity of intervals; the butterfly form of `(K1)`.
4. The strong antichain (Lam–Leung minimal vanishing sums for `2`-powers); the `ℤ`-basis `\{ζ^u\}_{u<h}`.
5. Lucas (mod-`2` binomials by digit containment) and Kummer (carries), including in block *sizes*.
6. The relative norm `ℚ(ζ_{2n})/ℚ(ζ_n)` (iv) and the Eisenstein relation (vi).
7. `q`-binomial theorem and Gaussian binomials at `ζ_n`; their valuations; the units
   `U_s = (1−ζ^s)/(1−ζ^{2^{v_2 s}})` (cyclotomic units) for exact evaluation.
8. Parseval / archimedean averaging over the Galois orbit (`\mathrm{mean}|e_1|² = |T|`), and the
   uncertainty principle at prime order (Tao 2005; Chebotarev) — which does **not** transfer to
   `2`-power order.
9. The Walsh reading: the minimal-form record is a Walsh coefficient of a "layer wave" `ζ^{ΣS}` on
   the Boolean cube `\{0,1\}^{|T|}`.

**Already on our shelf (do not re-digest; cite by name if needed):** Lucas 1878; Kummer 1852;
Lam–Leung 2000 and Conway–Jones 1976 (vanishing sums); Lenstra 1979 / Lam–Leung 1996 / Dvornicich–
Zannier 2002 (vanishing sums mod `p`); Bass 1966 / Ennola 1972 (cyclotomic units); Miller 2014 (Weber's
class-number problem for `ℚ(ζ_{2^m})^+`); Apostol 1975 (resultants of cyclotomic polynomials);
Gauss periods; Turyn 1965 / Schmidt 1999 (field descent; **and the house fence: the circulant-Hadamard
nonexistence genre contains retracted "proofs" — cite Jungnickel–Schmidt's survey or Schmidt 1999,
never a paper from that genre**); Li–Wan 2008 / Zhu–Wan 2011 (subset sums, distinct-coordinate
sieve); Gottig–Perez–Privitelli (moment subset sums); Tao 2005; Delvaux–Van Barel 2008 (**abstract
only — we could not obtain the paper; obtaining and transcribing it is part of item 1**); Loukaki
2024 (arXiv 2412.08600); Malavolta–Rosen 2026 (arXiv 2606.08662, NTT uncertainty at prime order).

---

## ITEM 1 (highest value) — is the keystone already in the literature? Uncertainty and vanishing coefficients at prime-power order

**Goal.** Find every published statement of the form *"a polynomial whose roots are a subset of the
`p^k`-th roots of unity has no vanishing coefficient unless …"*, or *"a square submatrix of the
Fourier matrix `F_{p^k}` is singular only if …"*, or *"`|\mathrm{supp} f| + |\mathrm{supp}\hat f| ≥ …`
on `ℤ/p^k`"*, with hypotheses as printed. `(K1)` and `(K1_p)` are statements of exactly this form
(with the coset condition as the "unless"); if either is a theorem somewhere, that is the most
valuable single finding this brief can produce.

Specific targets (names from memory — **verify or correct each**):

1. **Delvaux–Van Barel, "Rank-deficient submatrices of Fourier matrices" (LAA 2008)** — obtain the
   paper. We need: the exact characterisation of singular minors of `F_{p^k}` (is it "contains a
   coset structure"?), and whether it covers *elementary symmetric functions* of a subset (our `e_j`)
   or only minors.
2. **Tao 2005** (on shelf) and the **composite-order** literature: Meshulam 2006 (*An uncertainty
   inequality for finite abelian groups*), Murty–Whang (*The uncertainty principle and a
   generalization of a theorem of Tao*, 2012), **Frenkel** (*Simple proof of Chebotarev's theorem on
   roots of unity*, 2004), Evans–Isaacs 1976, Dieudonné 1970, Stevenhagen–Lenstra 1996 (history).
   What is the best-known support inequality on `ℤ/2^m`, and does any of these treat the
   *coset-free* case (sets with no antipodal pair / no full `μ_p`-coset)?
3. **Polynomials with prescribed roots of unity and vanishing coefficients**: search for
   "lacunary polynomials with roots of unity", "coefficients of `∏(x − ζ^{t})`", "gaps in the
   coefficients of cyclotomic-type products", Newman's *integral matrices*, and the *Turán/Bombieri*
   literature on the number of nonzero coefficients of a polynomial with roots on the unit circle.
4. **Kós, Sun, Bakos-type "Chebotarev for prime powers"** claims: anything asserting a prime-power
   analogue of Chebotarev's theorem on roots of unity. Report each with the exact "unless" clause.
5. **Reed–Solomon / BCH language.** `e_j(T) = 0` says the vector `(N_j(u) − N_j(u+h))_{u<h}` is …
   zero; more usefully, `E_T(X)` restricted to `T` is a codeword-like object of a cyclic code of
   length `2^m` over `ℚ(ζ)`. Search the coding literature for "Vandermonde/Fourier minors at
   `2^m`-th roots of unity", "BCH bound at length `2^m`", "the only singular Vandermonde minors over
   `μ_{2^m}` come from cosets".

**Deliverable for item 1.** For each result: citation; statement with hypotheses; whether the
"unless" clause is exactly *unions of cosets of a subgroup* (our crystal), *at most one per coset*
(our fold-injective), or something else; whether it is about minors, about single coefficients, or
about supports; and one sentence on whether `(K1)`/`(K1_p)` follows, is a special case, or is
strictly stronger. If nothing at prime-power order exists beyond Delvaux–Van Barel, say so and say
what you searched.

---

## ITEM 2 — exact `2`-adic valuations of sums of roots of unity and of counts: Stickelberger, Gauss/Jacobi sums at `2`-power conductor, Ax–Katz/McEliece, and the `q`-binomial congruences behind the `Q`-law

**Goal.** `(T4)` needs *upper* bounds (or exact values) for `v_2` of sums of `2^m`-th roots of unity
indexed by subset sums. Three literatures compute such valuations exactly; we have used none of them
beyond Lucas/Kummer.

1. **Stickelberger / Gross–Koblitz at `p = 2`.** The exact `𝔭`-adic valuation of Gauss and Jacobi
   sums of characters of `2`-power order (digit-sum formulas; the `2`-adic Gamma function of Morita;
   the Gross–Koblitz formula and its `p = 2` caveats). Our (i) says `v(e_l(H)) = h − 2^{v_2 l}`, a
   "digit" law; is it a specialisation of a Stickelberger-type valuation for a Jacobi-sum-like
   product? Get: Stickelberger's theorem as printed (Washington ch. 6 / Lang *Cyclotomic Fields*),
   the Stickelberger *ideal* of `ℤ[(ℤ/2^m)^×]` and Sinnott's index formula at `2`-power conductor
   (Sinnott 1978/1980, including the notorious `2`-adic factor), and any statement giving **both
   directions** of a valuation for a sum of `2`-power roots of unity.
2. **Ax–Katz, McEliece, Moreno–Moreno, Adolphson–Sperber.** The `p`-divisibility of the number of
   solutions of polynomial systems over `𝔽_q` and of weights in cyclic codes; the *sharpness* cases
   (when the bound is attained). Our counts `N_j(u)` and differences `N_j(u) − N_j(u+h)` are counts of
   solutions of subset-sum equations over `ℤ/2^m`; a divisibility theorem in this family would be an
   *obstruction* (it lowers the floor of the depth), a sharpness theorem would be a *tool*. We need
   both, tagged. In particular: **McEliece's theorem** on the `2`-divisibility of weights of binary
   cyclic codes (and its Stickelberger proof), and the **Reed–Muller version** (weights in `RM(r,m)`
   divisible by `2^{⌈m/r⌉−1}`), since our (v) is a Walsh-coefficient / RM-coset statement.
3. **`q`-binomial congruences modulo powers of cyclotomic polynomials** — the `Q`-law's habitat.
   `q`-Lucas (Olive 1965; Désarménien 1982; Sagan 1992 *Congruences via abelian groups*; Fray 1967);
   `q`-Wolstenholme / `q`-Babbage / `q`-Glaisher (Andrews 1999; Clark 1995; Straub 2011 *A q-analog of
   Ljunggren's binomial congruence*; Pan; **Guo–Zudilin 2019 *A q-microscope for supercongruences***
   and the Guo–Schlosser school): congruences `\binom{an}{bn}_q ≡ \binom ab_{q^n} \pmod{Φ_n(q)^r}`,
   `r = 2, 3`. We need the exact statements, and the **dictionary** between "modulo `Φ_n(q)^r` as
   polynomials" and "`𝔭`-adic valuation at `q = ζ_n`" (they are not the same; say precisely what
   each buys). Also anything on Gaussian binomials `\binom{h}{l}_q` evaluated at a primitive root of
   unity of order **`2h`** (twice the top index) — that is our `\binom{h}{l}_ζ` — and their valuations
   or closed forms.
4. **Mahler / Amice expansions and `2`-adic finite differences.** Our digit formula (v) is the Mahler
   expansion of `x ↦ (1+z)^x` restricted to subset sums; the `Q`-law is a cancellation of
   `2^{b+1} − 4` digits in an alternating sum over `l` of `2`-adically smooth functions of `l`. Get:
   Mahler's theorem, Amice's characterisation of locally analytic functions by decay of Mahler
   coefficients, and any *explicit* valuation law for iterated finite differences
   `Δ^k f(l)` of `q`-binomials / of products `∏(1−ζ^s)` in `l` (Kummer-type "carry" laws for
   finite differences).

**Deliverable for item 2.** Per result as in item 1, plus a **direction tag**: *lower bound on `v`*
(divisibility, an obstruction for us), *upper bound on `v`* (a tool), or *exact*. For item 2.3, an
explicit statement of what a congruence mod `Φ_n(q)^r` implies for `v(\text{polynomial}(ζ_n))`.

---

## ITEM 3 — the cyclotomic `ℤ_2`-tower as a tower: Iwasawa, Coleman, norm-coherent systems, cyclotomic units at `2`-power conductor

**Goal.** Identity (iv) is a relative norm and the growth law (viii) is linear in `h = 2^a` with a
constant term (`5h/2 − 6`). Both are the *shape* of Iwasawa/Coleman theory for the cyclotomic
`ℤ_2`-extension of `ℚ` (or of `ℚ_2`), which we have not used at all.

1. **Coleman's norm operator and Coleman power series** (Coleman 1979 *Division values in local
   fields*; de Shalit's book; Washington ch. 13). Confirm or refute: the operator `𝒩` of (iv) *is*
   Coleman's norm operator for the formal group `\hat{𝔾}_m` at `p = 2`, `[2](U) = (1+U)² − 1`. Then:
   what does Coleman's theorem (norm-coherent units `↔` power series `f` with `𝒩f = f^φ`) say about
   a sequence of record polynomials `E_{T^{(k)}}` that are norm-compatible up the tower? Which
   self-similar families (like `T_h`) are norm-coherent, and is `v_2(e_j)` along such a family
   governed by an Iwasawa-type formula `μ·2^a + λa + ν`?
2. **Iwasawa's theory for `p = 2`** specifically: the known pathologies at `2`; the structure of the
   local units `U^1_∞` of `ℚ_2(ζ_{2^∞})` as a `Λ = ℤ_2[[Γ]]`-module; **Kummer's lemma at `2`** and
   Hilbert's "units `≡ 1 \bmod 4`". Also the **Weierstrass preparation theorem over `Λ`**: our
   growth law is a statement that a certain element has a fixed "`μ`-part" `5/2` (i.e.
   `4·(1−i)·(1−ζ)^{−6}·\text{unit}`); is that the distinguished-polynomial/unit factorisation of a
   power series in `ℤ_2[[U]]` evaluated at `U = ζ_{2^a} − 1`?
3. **Cyclotomic units at `2`-power conductor**: Sinnott's index `[E : C]` for `ℚ(ζ_{2^m})`, the
   `2`-part; **Weber's class-number problem** (`h^+(ℚ(ζ_{2^m})^+) = 1`, Miller 2014 on shelf) —
   consequence: are *all* units of `ℤ[ζ_{2^m}]^+` cyclotomic, so that the unit factors in (viii) are
   products of our `U_s`? Also the **`2`-adic behaviour of cyclotomic units mod `2`/mod `4`**
   (Ennola on shelf; anything on the `𝔽_2`-rank of `C/C²` and its Galois structure).
4. **The Frobenius on `ℤ_2[[q−1]]` and `q`-de Rham / prismatic language** (Scholze 2017 *Canonical
   `q`-deformations in arithmetic geometry*; Bhatt–Scholze *Prisms and prismatic cohomology*, the
   "`q`-crystalline prism" `(ℤ_p[[q−1]], [p]_q)`; Aomoto's `q`-de Rham). Our objects are `q`-binomials
   at `q = ζ_{2^a}`, our filtration is by `(q−1)`, and our Frobenius identity (iv) is `φ(x) = x² + 2δ(x)`
   in shape (a `δ`-ring identity). Is there a `q`-de Rham / `δ`-ring statement that packages
   (iv)–(vi) uniformly in the tower? We want *statements*, not the general theory: e.g. the `q`-Lucas
   theorem as a statement about `φ`, or `q`-binomials as `q`-divided powers.

**Deliverable for item 3.** For 3.1 a yes/no on the identification of `𝒩` with the exact reference and
formula; for 3.2 the `p = 2` statements as printed (with their exceptional hypotheses); for 3.3 the
index/unit statements at `2`-power conductor; for 3.4 at most three concrete identities, with
citations, that specialise to our (iv)–(vi).

---

## ITEM 4 — the modular group algebra `𝔽_2[ℤ/2^a]`, `ℤ_4`-negacyclic codes of `2`-power length, Galois rings, Reed–Muller

**Goal.** Our mod-`2` and mod-`4` objects live in `𝔽_2[ℤ/h] = 𝔽_2[z]/(z^h)` and in
`ℤ[ζ_n]/4 = (ℤ/4)[z]/((1+z)^h + 1)` — the binary cyclic codes of length `2^a` and the negacyclic
codes of length `2^{a−1}` over `ℤ_4`. Both are classical, and we have used neither literature.

1. **Modular representation theory of cyclic `2`-groups.** Jennings' theorem (the radical/Loewy
   series of `𝔽_p[G]` for a `p`-group and its dimension subgroups), the augmentation-ideal
   filtration of `𝔽_2[ℤ/2^a]` — its Loewy length `2^a` is our "signs cost `h` digits"; the
   associated graded; Lucas as the structure of `(u−1)^i`. Get the statements; we want especially
   anything about **which elements of `𝔽_2[ℤ/2^a]` are squares** (our `w²`) and the
   **Frobenius `𝔽_2[ℤ/2^a] → 𝔽_2[ℤ/2^{a−1}]`**.
2. **Binary cyclic codes of length `2^a`** (Berman 1967; Massey–Costello–Justesen 1973 *Polynomial
   weights and code constructions*; Kasami–Lin–Peterson on RM as cyclic/extended-cyclic): the ideals
   are the powers `(z^i)` and are Reed–Muller-like; weight divisibility (McEliece, item 2.2);
   **minimum-weight codewords** of `(z^i)` — our half-arc identity asks whether a specific word
   lies in a specific power of the radical.
3. **`ℤ_4`-linear and negacyclic codes** (Hammons–Kumar–Calderbank–Sloane–Solé 1994 *The
   `ℤ_4`-linearity of Kerdock, Preparata, …*; Blackford 2003 *Negacyclic codes over `ℤ_4` of even
   length*; Dinh 2005 *Negacyclic codes of length `2^s` over Galois rings*; Dinh–López-Permouth 2004
   on cyclic and negacyclic codes over chain rings; Wolfmann): the ideal structure of
   `ℤ_4[Y]/(Y^{2^s} + 1)`, Hensel lifts of binary cyclic codes, the Gray map, and the **`2`-adic
   lifting** of `𝔽_2[ℤ/2^a]` to Galois rings `GR(4, ·)`/`GR(2^r, ·)`. Our (vi) is literally an
   element of `ℤ_4[z]/((1+z)^h+1)` written in the `z`-basis; we want the known ideal lattice and
   any *divisibility* results for symmetric functions in that ring.
4. **Reed–Muller and Walsh spectra.** Our (v) is a Walsh coefficient of a function on the cube;
   `2`-adic divisibility of Walsh coefficients of Boolean functions of bounded degree (Carlet;
   Canteaut–Charpin–Dobbertin; Kasami–Tokura on low-weight RM words; the "`2^{⌈m/r⌉}`" divisibility);
   bent/plateaued spectra; **Golay complementary pairs of length `2^m`** (Davis–Jedwab 1999 — cosets
   of `RM(1,m)` in `RM(2,m)`, and the *interference* reading of complementary sequences, which is
   our §50 "comb").

**Deliverable for item 4.** Exact statements, with the *ring* each lives in named precisely, and the
dictionary to our `𝔽_2[z]/(z^h)` and `(ℤ/4)[z]/((1+z)^h+1)`. For 4.3 the ideal lattice of
`ℤ_4[Y]/(Y^{2^s}+1)` transcribed.

---

## ITEM 5 — zero-sum and subset-sum counting over `ℤ/2^m`

**Goal.** `(K1)` in counts: the `j`-subset sums of a pair-free set are never exactly antipodally
balanced. The zero-sum literature counts subset sums with prescribed size and value in cyclic
`p`-groups, often with `p`-adic divisibility proved by Lucas/Ax–Katz — exactly our `d_m`, `D_m`.

1. **Z.-W. Sun's "unified theory"** (*Unification of zero-sum problems, subset sums and covers of ℤ*,
   ERA-AMS 2003; *Zero-sum problems for abelian `p`-groups and covers of the integers by residue
   classes*, Israel J. Math 2009; Sun–Wang): theorems of the shape
   `\#\{I ⊆ [1,n] : |I| = k,\ Σ_{i∈I}a_i ≡ r \pmod{p^a}\} ≡ 0 \pmod p` under size hypotheses. We need
   the exact hypotheses (on `n`, `k`, `a`) and the *equality/sharpness* cases.
2. **Kisin 1994** (*The number of zero sums modulo `m` in a sequence of length `n`*), **Gao 1996**
   (*On the number of zero sum subsequences*), Bialostocki–Dierker, **Gao–Geroldinger 2006** survey
   (*Zero-sum problems in finite abelian groups*), Erdős–Ginzburg–Ziv and its `p`-adic refinements
   (Kemnitz/Reiher for `ℤ_p²`), Olson 1968/1969 (`p`-groups; the Davenport constant of `ℤ/p^a ⊕ …`).
3. **Polynomial-method subset-sum theorems in `ℤ/p^k`**: Alon–Nathanson–Ruzsa, Dias da Silva–
   Hamidoune (restricted sumsets `h^\wedge A`), Hamidoune–Lladó–Serra, and anything on the
   **number of `k`-subsets with a given sum** (`N_j(u)`) — distribution, equidistribution failures,
   *balancedness* results ("the subset sums are equidistributed modulo `2^m` iff …").
4. **Sets with no antipodal pair** under any name: "pair-free", "`(x, x+h)`-free", "no two elements
   differ by `n/2`", "half-plane sets", "antisymmetric sets modulo `n`" — and any theorem about
   their subset sums.

**Deliverable for item 5.** Per result as above, with the direction tag of item 2 (divisibility
results are obstructions, exact/sharpness results are tools), and for 5.1 the precise theorem that
comes closest to "the parity of `\#\{S ⊂ T : |S| = j, ΣS ≡ u\}`".

---

## ITEM 6 — the domain's own combinatorics: cyclic sieving, necklaces, `q`-binomials at roots of unity

1. **Cyclic sieving phenomenon** (Reiner–Stanton–White 2004; Sagan's survey): `\binom nk_q` at
   `q = ζ_d` counts `k`-subsets of `ℤ/n` fixed by rotation `n/d`. Our ground state evaluates
   `\binom hl_q` at a primitive root of order `2h` — *not* a CSP evaluation (that is the antipode
   again). Is there a "signed" or "`−1`-twisted" CSP, or a CSP for the dihedral/`ℤ/2h`-action on
   subsets of `[0,h)` that produces `\binom hl_{ζ_{2h}}`? Also `q`-Lucas as the algebraic shadow of CSP.
2. **Necklaces, Lyndon words, `2`-adic trees**: the orbit structure of `ℤ/2^m` on subsets, and
   Burnside/Pólya counts of subsets by sum — any closed form for `N_j(u)` for intervals or for
   `H∖W` with `|W|` small.
3. **Vanishing sums of roots of unity, the `2`-power case, beyond Lam–Leung**: the cone of vanishing
   sums with multiplicities, "minimal vanishing sums with distinct roots", and *counts* of vanishing
   sums of `k` distinct `2^m`-th roots (Poonen–Rubinstein-style for `2`-powers).

**Deliverable for item 6.** Statements; for 6.1 a definite yes/no with reference on whether
`\binom hl_{ζ_{2h}}` has a CSP-type combinatorial interpretation.

---

## ITEM 7 — the broad scan: how smooth domains are used elsewhere, and which of their properties those uses rely on

**Goal.** This is deliberately open. For each field below, find the two or three *canonical* uses of
`μ_{2^m}` / `ℤ[ζ_{2^m}]` / `ℤ/2^m` / `𝔽_2[ℤ/2^m]`, and for each use write down **the property of the
domain the result actually depends on**, in one line, and whether we use it (against the "What we
have used" list). The output is a **property map**: property → where it is used → the theorem → used
by us? → what it might buy for (T1)–(T4). Properties we have never thought of are the point.

1. **Lattice and post-quantum cryptography.** Kyber/Dilithium's NTT in `ℤ_q[X]/(X^{256}+1)`
   (incomplete/twisted NTT, the splitting of `X^{256}+1` over `𝔽_q`, Hensel lifting of roots);
   Ring-LWE over `2`-power cyclotomics and *why* `2`-power (no "canonical embedding" distortion,
   the Frobenius on the tower); **Cramer–Ducas–Wesolowski 2017** (short Stickelberger generators
   of principal ideals in `2`-power cyclotomics — the Stickelberger ideal *used*), Biasse–Song,
   Campbell–Groves–Shepherd 2014 (Soliloquy) and **Cramer–Ducas–Peikert–Regev 2016** (*Recovering
   short generators of principal ideals in cyclotomic rings*: the cyclotomic units and their
   log-embedding **for exactly prime-power `ℚ(ζ_{2^m})`**, with the geometry of the units as the
   theorem);
   **SWIFFT** (`ℤ_{257}[X]/(X^{64}+1)`); Schönhage–Strassen's ring `ℤ/(2^k+1)` (the negacyclic
   convolution — literally our `ℤ[z]/(z^h+1)`); **NTT-friendly primes and the choice of the
   Goldilocks / BabyBear / BLS12-381 scalar fields**; **Malavolta–Rosen 2026** (on shelf) and any
   follow-up at prime-*power* order.
2. **STARKs / FRI / proximity gaps.** Which properties of the smooth domain each protocol uses:
   the fold (`x ↦ x²`, FRI), the coset structure (`ℒ = ω·μ_n` shifts, DEEP), the *low-degree
   extension* and its agreement with the fold, the `2`-adic *ordering* of the domain (bit-reversal),
   the "smoothness" needed for the FFT/NTT; and every theorem in the proximity-gaps line whose proof
   *uses* `2`-power order beyond the FFT (e.g. BCIKS20's Claim 8.1 on folding; Hab22's fold; the
   circle-STARK domain of HLP24 — a *different* smooth domain, the `2`-power torsion of a circle
   group over `𝔽_{p}`, `p = 2^{31}−1`). Report which properties are used *only* for efficiency and
   which enter the *soundness* arguments.
3. **Quantum computation.** Exact synthesis of single-qubit unitaries over `ℤ[ζ_8][1/2]` and the
   "denominator exponent" (Kliuchnikov–Maslov–Mosca 2013; Giles–Selinger 2013; Ross–Selinger 2016)
   — this *is* the `(1−ζ_8)`-adic valuation; the generalisation to `ℤ[ζ_{2^n}]`-cyclotomic gate sets
   (**Forest–Gosset–Kliuchnikov–McKinnon 2015**, *Exact synthesis of single-qubit unitaries over
   Clifford-cyclotomic gate sets*; Kliuchnikov–Yard) — which uses the prime above `2` in
   `ℤ[ζ_{2^n}]` and Frobenius-type descent in the tower; the quantum Fourier transform over
   `ℤ/2^m` and its exact-arithmetic analyses; the Clifford hierarchy at level `2^m` (`ζ_{2^m}`-phase
   gates). We want: the valuation-theoretic lemmas those papers prove about `ℤ[ζ_{2^n}]` (norms,
   `𝔭`-adic denominators, units), as printed.
4. **Sequences and stream ciphers.** `2`-adic span / `2`-adic complexity of binary sequences and
   feedback-with-carry shift registers (**Klapper–Goresky 1997**, *Feedback shift registers, 2-adic
   span, and combiners with memory*; Goresky–Klapper's book *Algebraic Shift Register Sequences*) —
   `ℤ_2` arithmetic on sequences, carries as the central object (our carry law); Golay pairs and
   the interference reading (item 4.4); Legendre-type sequences over `ℤ/2^m`.
5. **Signal processing / numerics.** The radix-`2` FFT twiddle algebra; "arithmetic Fourier
   transforms" over `ℤ[ζ_{2^m}]`; exact/`2`-adic FFTs; Nussbaumer's polynomial transforms
   (negacyclic convolution again). Only what concerns the *arithmetic* of `ζ_{2^m}`, not
   floating-point error.
6. **Physics.** Ultrametric / `2`-adic models: Dyson's hierarchical model (1969) and its
   renormalisation on the `2`-adic tree (Bleher–Sinai; Collet–Eckmann); Parisi ultrametricity in
   spin glasses; **`p`-adic mathematical physics** (Vladimirov–Volovich–Zelenov): the `2`-adic
   Fourier transform on `ℚ_2`, `2`-adic wavelets (Kozyrev), and the spectral theory of the Vladimirov
   operator — our valuation ladder is a hierarchical/ultrametric structure and our records are
   Fourier coefficients on a `2`-adic tree; the question is whether any *exact solvability* results
   in the hierarchical literature (fixed points of the hierarchical RG, self-similar solutions) are
   the same identities as our self-similarity (viii).
7. **Combinatorics / algebra broadly.** `q`-series at roots of unity (Andrews; the "`q`-Lucas" and
   "`q`-Kummer" of item 2.3 in their combinatorial form); `2`-adic valuations of Catalan/central
   binomials and of Stirling numbers (Kummer's theorem descendants — the literature on
   `v_2\binom{2n}{n}`, `v_2(S(n,k))`, Lengyel, Amdeberhan–Manna–Moll); **Witt vectors** of `𝔽_2` and
   the ghost map (carries as Witt-vector addition — our "carry+`⟨s,1_{S̄}⟩` equidistribution" is a
   Witt-vector statement in disguise?); **Hasse derivatives** and the Hasse–Schmidt higher
   derivations of `x^N` (our `D_m` are Hasse derivatives at `1`).

**Deliverable for item 7.** The property map as a single table (one row per property; ≤ 40 rows),
followed by the underlying citations. Then a **ranked shortlist of at most five properties we have
not used** with, for each, one paragraph on how it would attach to (T1)–(T4). Breadth over depth
here: a correct one-line statement with a citation beats a page.

---

## Rules of engagement

1. **Exact statements or nothing.** Transcribe hypotheses. If you cannot access a paper, say which
   one and what you tried; do not reconstruct its theorem from a citation elsewhere without labelling
   it as second-hand. Tag every result with its read status: **primary read in full**, **abstract /
   MathSciNet only**, or **second-hand**.
2. **Correct us.** Every name, date and formula outside the "What we have proved" list is from
   memory. If Coleman's operator is not what we wrote, if Delvaux–Van Barel proves less (or more)
   than we think, if the `q`-Lucas attribution is wrong, that is the finding. Report it first.
3. **Rediscovery first.** If any of (i)–(viii) is a published theorem or a corollary of one, lead
   with that, with the exact reference and statement. We would rather cite than reprove.
4. **Tag the direction and the ring.** For every valuation statement: *lower bound* (divisibility),
   *upper bound*, or *exact*; and the ring it lives in (`ℤ[ζ_{2^m}]`, `ℤ_2[[U]]`, `𝔽_2[ℤ/2^a]`,
   `ℤ_4[Y]/(Y^{2^s}+1)`, `ℚ_2`, …). This is the axis we are actually shopping along.
5. **Negative results count.** "No prime-power uncertainty principle beyond Delvaux–Van Barel
   exists" or "no CSP interpretation of `\binom hl_{ζ_{2h}}` is known" is a deliverable, not a
   failure — provided you say what you searched (databases, queries, years).
6. **House fence.** Do not cite any paper claiming to *prove* a famous open problem in this area
   (circulant Hadamard nonexistence, the Barker-sequence conjecture, etc.) except as "claimed, status
   X"; for that genre cite Jungnickel–Schmidt's survey or Schmidt 1999 only.
7. **No proving.** Do not attempt (T1)–(T4). If a source's theorem *appears* to imply one of them,
   say "appears to imply, not checked" and give the exact statement so that we can check.
8. **Format.** One markdown file. Sections: an executive summary (**five lines**, ranked: what
   changes for us), then one section per item, each result as: citation → statement → hypotheses →
   ring and direction tag → regime → read status → relevance to (T1)–(T4) in one sentence; then the
   item-7 property map; then the register of what could not be retrieved. If you are working inside
   this repository, additionally: one digest per primary source read in full, in `refs/lit/`
   following `refs/lit/README.md` (`<key>_<slug>.txt`, sections 1–8), and one entry per source in
   `corpus/graph/literature.json` (schema: copy an existing `L.*` entry; provenance pinned to a
   commit where this file exists; mark sources not read in full with `[S]` in the summary), then
   `python3 corpus/build.py` and `python3 linter/stark_lint.py --selftest`. Do not edit anything
   under `corpus/views/`.
