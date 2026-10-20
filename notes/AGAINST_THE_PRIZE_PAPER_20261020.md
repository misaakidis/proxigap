# Where the campaign stands against the prize paper (ePrint 2026/680, July 6 2026 version)

**2026-10-20.** A position note, read against `2026-680.pdf` in full (55 pp.) and the repository's digest of it
(`notes/DIGEST_the_prize_paper.md`, every statement of the paper by number). Three questions: contradictions, transfers, novelty.
Tags as in `AGENTS.md`; numbers marked `[T]` were recomputed today. **The prize is not proved.**

The paper is a survey plus a toy protocol plus one concrete parametrisation (a sextic extension of the KoalaBear prime,
`k = 2^{20}`, `n = 2^{21}`, `t = 128`). It states two grand challenges (MCA and interleaved list decoding) for RS codes on smooth
domains at rates `{½, ¼, ⅛, 1/16}`, `ε* = 2^{−128}`, `|F| < 2^{256}`, `k ≤ 2^{40}`, and gives no answer point of its own: Table 1's
last row is "`δ ≈ δ_min − 1/Ω(log n)`: `ε_mca ≥ n^{Ω(1)}/|F|` for a large enough `F`" (KKH26, CGHLL26, Kam26).

## 1. Contradictions — none found

| paper | repository | verdict |
|---|---|---|
| Thm 4.7 (Jo26): `ε_mca(C^{≡t}, δ) = ε_mca(C, δ)` | spine item 5 `M.mca_is_interleaving_invariant` | same theorem `[THM]` |
| Lemma 4.16: `ε_mca ≥ min(⌊δn⌋/|F|, 1)` below `δ_min` | E0: `ε_mca = max_ℓ |Cert_a(ℓ)|/|F|` exactly (`M.E0_mca_is_the_certificate_census`, Lean) | consistent; E0 is an equality, 4.16 its weakest lower bound |
| Table 1, Thms 4.12/4.17: upper bounds to Johnson, lower bounds at `δ_min − Θ(1/log n)` with `|F| = poly(n)` | Johnson field-free (item 26); answer point `δ_min − 2^{−7} − 1/n` at `n = 2^{20}`, `|F| = 2^{254.86}` | consistent; see §3.3 for the parametric form |
| Table 5: antipodal-KKH list attack at `δ* = 0.492` for their field (`2^{186}`) | our `δ* = ½ − 8193/n = 0.49219` at BLS12-381 | **numerical coincidence, different mechanism** (§1.1) |
| Thm 4.18 (CS25) base-field CA lower bound; Table 6 `δ* = 0.468` for their instance | framework §393 (o026ts): CS25 extension-field attack banked | consistent; the campaign's instance is a prime field where CS25 does not apply |
| Remark 6.14: no attack reaching `ε_mca` (as opposed to `ε_ca`) is known | the attack half is an MCA census (Def. 4.3 certificates), not a CA bound | not a contradiction; whether it gives a *protocol* attack with the triple `(v, μ₁, μ₂)` is not examined `[D]` |

**1.1 The Table 5 coincidence `[T]`.** The paper's Corollary C.7 family (unions of antipodal pairs plus one fixed point of a
subgroup `G` of size `s`, common subset sum) gives a list of size `C(s/2 − 1, (r−1)/2)` at `δ = 1 − r/s`, `r = ρs + 1`, i.e. at rung
`n/s` in the repository's convention. Their table uses `s = 128` throughout (`n = 2^{14}·2^{7}`): `r = 65`, `δ = 1 − 65/128 = 0.4921875`,
list `C(63, 32) = 2^{59.67}` against `ε*|F| = 2^{58}` — an attack at rung `n/128` *for a 186-bit field*. At the prize field
(`2^{254.86}`, budget `2^{126.857}`) the same family gives `2^{59.67}` at rung `n/128` (no attack), `C(127, 64) = 2^{123.17}` at rung
`n/256` (3.7 bits short), and crosses the budget only at rung `n/512` (`C(255,128) = 2^{250.67}`, `δ = 0.498`). The repository's attack
at rung `n/128 = 8192` is the MCA attack with `3^{82} = 2^{129.97}` distinct certificates (`M.monomial_attack`, `(★′)`), and its list
attack reaches rung `8191` by product words (`K.coding.product_words_attack_the_list_through_a_star_minus_two`). So `0.492` appears in
both documents for unrelated reasons: there, the size of their field; here, the horizon polygon of 256 points at a 255-bit prime.

## 2. What transfers from the paper to the repository

1. **KKH26 Lemma C.1 / Definition C.3 is the carrier transport at `c = 1`.** Their `ψ: x ↦ x^m` onto the subgroup `G` of size `s`,
   `f₀ = x^{rm}`, `f₁ = x^{(r−1)m}`, certificates `γ = Σ_{α∈S} α = e₁(S)`, is `M.carrier_transport_of_bad_parameters` (T2, O026 §123)
   with trivial carrier: level `m`, horizon polygon `G`, rung `m`. A `(G, r, q)`-useful family (`r`-subsets of `G` whose locator has
   prescribed top `q` coefficients `λ_i`) is the repository's rung-`q` window with prescribed values. **Priority is KKH26's**
   (ePrint 2026/782 precedes commit `7523d387` of 2026-09-20); the corpus node should carry the citation. *Action: bookkeeping.*
2. **Lemma C.2's condition `q > s^{s/2}`** (distinct subset sums) is the crude form of `(★′)`: at `s = 256` it asks for a 1024-bit
   prime. The repository has distinctness at 255 bits (`(★′)` `[T]`) and, from today's lane work (§3.2), for all admissible primes
   outside an explicit set of density `≤ 2^{−35.8}` `[D, pending review]`.
3. **Lemma 4.20 (DG25)** — CA error `≥ (q−1)/q · Pr[random word δ-close]` — is the size-only lower bound of fold-clock §72
   ("size-only proofs refuted below `n/log₂ q_min(n)`"). Same tool, already in use.
4. **Theorem 5.3 (CS25)** is what the map's §8 uses for the list's safety one rung after MCA. Already in use.
5. **§7, "the effect of interleaving"** asks whether Lemma 2.10's blow-up is tight. The repository's
   `K.coding.interleaving_is_free_for_the_list_in_the_prize_range` (O026 §174(a)) answers it in the prize regime: a random
   projection `r ∈ F^m` identifies two distinct interleaved codewords only on one hyperplane, so a list of size `⌊ε*|F|⌋ + 1`
   projects injectively whenever `ε*²|F| + ε* < 2`, i.e. `|F| < 2^{256}` at `ε* = 2^{−128}`, **for every `m` and every `F`-linear
   code** — at BLS12-381 with 1.14 bits of room, at the paper's 186-bit field with 70. *(An earlier version of this line carried a
   spurious factor `(m − 1)`; corrected on review, 2026-10-20.)*

## 3. Novelty — what the repository has that the paper does not

1. **The census equality `[P, Lean]`.** On the smooth domain `ε_mca(C, δ) = max_ℓ |Cert_a(ℓ)|/|F|` with no square-root loss and no
   union bound (`M.bridge_census_is_error`, `M.E0_mca_is_the_certificate_census`). The paper's lower bounds go through lists and CA
   (Lemmas 6.12–6.13, Remark 6.14); its MCA lower bound is the linear Lemma 4.16.
2. **A prime-field instance with the attack half proved, in general-first form.** Rung `8192` (`δ = ½ − 2^{−7}`) is attacked at
   BLS12-381 (`3^{82}` distinct certificates, `M.star_prime_distinctness_at_bls12_381`); and — lane C's derivation today, from the
   height of the certificate box `{−2..2}^{82}×{−1,0,1}^2` in `Z[ζ_{256}]` (norm `≤ 2^{535.4}`) — for every `p ≡ 1 (mod 2^{20})` with
   `p < 2^{257.97}` outside `E_all := {p : some degree-one prime above p contains a nonzero element of the box}` — of density
   `≤ 2^{−35.9}` among the `2^{229.43}` admissible primes in `[2^{252}, 2^{256})` (per octave `b`: `≤ 2^{−(b − 215.8)}`, nontrivial
   from `b ≈ 221`) — the attack holds for every identification `g`; at `r` it holds for the certified `g₀` of `(★′)`
   (`M.star_prime_distinctness_at_bls12_381` certifies `r ∉ E(g₀)`, not `r ∉ E_all`). Steps (trace orthogonality of the power basis,
   AM–GM `|N(α)| ≤ 330^{64} = 2^{535.44}`, at most two prime ideals of norm `≥ 2^{252}` per box element, `2^{192.57}` boxes up to sign)
   reviewed `[P]`; the prime count is PNT in progressions `[D]`; harness owed (`o026ui`), so the claim is `[D]` until it is banked. The paper has no MCA or CA lower bound near
   capacity at a 255-bit prime field (its own §6.4 says it cannot apply KKH26 to its setting; Lemma C.2 needs `q > s^{s/2}`).
3. **The parametric answer point.** With `ε* = |F|^{−1/2}` the attack gadget crosses the budget at `a_att(n, b) ≈ 1.585·n/(b − 55)`,
   `b = log₂|F|` (lane C `[D]`), i.e. `δ* ≈ 1 − ρ − 2/b` at rate `½` (fold-clock §72: `L* ≈ b`, `δ* = ½ − 2/b − 1/n`): **the field size,
   not `n`, governs the distance from capacity**, and `δ*` is `n`-independent at fixed `|F|` (rung `n/128` at every `n`). Table 1's
   `1/Ω(log n)` is this with `|F| = poly(n)`.
4. **A structure theory of certificates on 2-power smooth domains `[P]`**, absent from the paper: the fold calculus (digital theorem,
   Lucas gate, carry tree, slack law — Lean), top gap ⟹ union of `μ_{2^L}`-cosets (Lam–Leung), the window theorem, Theorem R (rich
   pencils are folds), the clique layer `≤ 2.03·C₁` for every line over every field, the linear-type layer DP. In the paper's
   language these classify the `(G, r, q)`-useful families with `λ = 0` (only coset unions) and bound the layers of any pencil.
5. **Safety-half upper bounds beyond Johnson at the named prime** (partial): the coordinate line from rung `39 088` for every
   256-bit prime with no exceptional set (`M.conjugacy_lever_coordinate_line`); carrier lines of linear type `≤ 2^{126.64}` at rung
   `8193` for `p ≥ 2^{254.64}` outside `E_lin` of density `≤ 2^{−139}` — `E_lin` the union of the finite characteristic-zero-nonzero
   lists the DP of §401–§402 takes as upper bounds (collinear triples, pair-plane lines, `τ`-fibres and their reflection
   identification, `e₁(c) ≠ 0`, `B_c(y) ≠ 0`, distinct `E`-points, charge cosets; each of height `≤ 72^{128}`, at most `2^{88}` primes
   per octave), reviewed `[P]` modulo the same harness; the DP never evaluates a configuration mod `r`. Scope unchanged: linear-type
   layer 2 of carrier lines only. The paper's upper bounds stop at Johnson.
6. **The reduction and its no-gos.** Safety ⟸ (RB) ⟸ L1 ∧ L2 ∧ L3 with 0.37 bits of room; the proof that every proof between
   `0.456` and `0.492` must use primality (`M.three_regimes_of_the_radius_at_r`); the averaged theorem (all but `2^{−103.8}` of
   admissible primes, per fixed pencil, `2^{−63}` over monomial pencils) — the dual of the paper's §7 "derandomise random-domain RS
   results" (Thm 4.15: random domain, fixed field; here: fixed domain, random prime).
7. **List ↔ MCA at the instance**: the list follows MCA one rung later (product words through `8191`; CS25 Thm 2 for safety at
   `a* − 1`) — a concrete case of the paper's §5 question.
8. **Machine-checked spine**: items 1–12 of `notes/THE_PROVED_SPINE_20261020.md` in Lean (`terminal-lean/`, `Proxigap/`).

## 4. What the paper has that the repository should adopt

- The **toy protocol's soundness** `ε_mca + |Λ(C^{≡2}, δ)|/|F| + (1−δ)^t` is the quantity a deployment cares about; the repository's
  `δ*` is the MCA challenge alone, and its list statement is instance-level. Both challenges are stated for four rates and
  `k ≤ 2^{40}`; the repository has rate `½` at `n = 2^{20}` (the parametric law of §3.3 is what extends it).
- The paper's concrete instance is an **extension field with the domain in the base field**, where CS25's attack sets the answer
  (`0.468`) and none of the prime-field arithmetic of this repository applies. The two regimes should be named separately in any
  statement of results.

## 5. Status

The repository's novelty against the paper is (i) the exact census framing, (ii) a proved attack half at a 255-bit prime field with an
explicit exceptional set of primes, (iii) the parametric law for the answer point, (iv) the structure theory of certificates on
smooth domains, (v) the reduction of the safety half to one line-free arithmetic statement at one prime. The safety half is not
proved; the mixed-stratum draft (`Q.mixed_stratum_reopens_the_answer_point`) **survived its direct check at `n = 256` today** (`[M]`,
spine §6.4): pin rule exact on 68 000 samples, zero collisions; only the level transfer `M = 2 → 8192` stands between it and
"rung 8193 unsafe", in which case the answer point moves (to a rung in `(8193, 16385)`, the parametric law becoming `½ − c/b`, `c ∈ (2, 4)`)
and §3.2–3.3 are restated at the new rung. **The prize is not proved.**
