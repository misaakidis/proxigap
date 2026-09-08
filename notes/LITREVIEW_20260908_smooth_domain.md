# LITERATURE REVIEW — THE SMOOTH DOMAIN — 2026-09-08

**What this is.** The report answering `notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`: which
properties of the `2`-power smooth domain the `(K1)` programme (NS1003 §§51–58) has not used, and
what the literature actually contains. Six scanners ran the brief's six ranked items; a seventh
sweep, outside the brief, was run in-session and is written up separately in
`notes/LITREVIEW_20260908_smooth_domain_broad.md`.

**Where the detail is.** This file is the synthesis. The full transcriptions, hypotheses, read-status
tags and could-not-retrieve registers are in `notes/litreview_20260908/`:

| file | item |
|---|---|
| `item1_prime_power_uncertainty.md` | is the keystone already a theorem? Delvaux–Van Barel, Chebotarev, Meshulam |
| `item2_two_adic_valuations.md` | Stickelberger/Gross–Koblitz at `p=2`, Ax–Katz/McEliece, `q`-supercongruences, Mahler |
| `item3_cyclotomic_z2_tower.md` | Coleman's norm operator, Iwasawa at `2`, cyclotomic units, `q`-de Rham |
| `item45_group_algebra_zero_sums.md` | `𝔽_2[ℤ/2^a]`, `ℤ_4`-negacyclic codes, Reed–Muller, zero-sum counting |
| `item67_combinatorics_sequences_physics.md` | cyclic sieving, necklaces, sequences, physics, Witt/Hasse |
| `item7a_crypto_starks_quantum.md` | lattice crypto, STARKs/FRI, quantum exact synthesis (property map) |
| `refs/lit/delvaux_vanbarel_2006_rank_deficient_fourier.txt` | digest of the newly obtained primary |

**Honesty tags.** Read status is carried per result in the detail files: primary read in full,
abstract/review only, or second-hand. Anything derived here rather than cited is marked **[ours]**.

---

## Executive summary (ranked by what changes for us)

1. **`(K1)`/`(K1_p)` are not in the literature, and the reason is structural.** Every paper in the
   prime-power uncertainty family studies **minors** `\det F(I,J)` — a two-index-set object — never
   the elementary symmetric function `e_j(T)` of one index set. Do not expect a citation to close
   `(T1)`.
2. **Identity (iv) matches Coleman's norm operator in form, confirmed letter-for-letter** at `p = 2`.
   `[X]` §60(e): the variable is the *evaluation* variable, not the tower parameter, so the theory
   attached to the operator does not transfer; the norm-coherence lead is withdrawn (see §2).
3. **The valuation literature is the wrong direction, provably.** Stickelberger is exact but for
   Gauss sums; Ax–Katz, McEliece, Moreno–Moreno, Adolphson–Sperber are all **floors** on valuations.
   `(T4)` needs a ceiling, and no theorem found supplies one for our object.
4. **Four ready-made tools were found**, ranked in §4: a two-sided floor-function valuation bound
   from quantum gate synthesis, an exact minimum-weight formula for radical powers of `𝔽_2[ℤ/2^a]`,
   an iff criterion for equidistribution of subset sums, and the Hasse–Schmidt Leibniz rule.
5. **Eleven corrections** to the brief and to repository citations are listed in §5; the most
   consequential is that the general Kronecker uncertainty principle is Matolcsi–Szűcs 1973, not Tao.

---

## 1. The keystone is not published — and the object mismatch is the reason

The brief's highest-value question was whether `(K1)` or `(K1_p)` is already a theorem. It is not,
in any of: Delvaux–Van Barel, Loukaki 2024, Caragea–Lee 2024/2025, Caragea–Lee–Malikiosis–Pfander
2025, Zhou 2025, Malavolta–Rosen 2026. **The gap is structural, not a search failure:** that
literature studies minors `\det F(I,J)` of the Fourier matrix, indexed by a row set *and* a column
set; `e_j(T)` is the elementary symmetric function of a *single* set. Both descend from the
generalized-Vandermonde/Schur toolbox; neither implies the other.

**Delvaux–Van Barel was obtained in full** — the paywalled LAA 2008 paper was retrieved as the
authors' KU Leuven report TW470 (2006) and read. §51's `[S]` citation can now be replaced. What it
proves (their numbering; digest in `refs/lit/`):

- **Thm 5** is Chebotarev at full strength: *no* square submatrix of `F_p` is singular — not merely
  the principal ones. Our reading of Chebotarev was weaker than the truth.
- **Lemma 9** is exactly the campaign's mod-`p` shadow (§29(e), §51(f)): a vanishing integer
  polynomial in `ζ_{p^m}` has its number of terms divisible by `p`. **They use it at every `m`,** not
  only `m ≤ 2` — but only to bound the *size* of a rank-deficient submatrix.
- **Lemma 8 + Thm 10** give the exact extremal size `H_{F_{p^m}}(d) = (p−c+1)p^{m−k−1}`, with the
  extremal configurations built from **cosets** of the order-`p^{m−k}` subgroup. That is the
  "unless = cosets" shape `(K1_p)` conjectures, proved for the neighbouring object.

**The benchmark to beat** is Meshulam 2003/2006: for consecutive divisors `d_1 < d_2` of `n` with
`d_1 ≤ |\mathrm{supp} f| ≤ d_2`, `|\mathrm{supp}\hat f| ≥ (n/d_1d_2)(d_1 + d_2 − |\mathrm{supp} f|)`.
It is sharp — Delvaux–Van Barel's Theorem 10 attains it at every prime power — and it holds on every
finite abelian group, `ℤ/2^m` included. But it constrains *support sizes* under a hypothesis about
the divisor lattice, not individual `e_j` under "no antipodal pair". Any future statement of `(K1)`
should say explicitly what it adds to Meshulam.

## 2. The Frobenius tower is Coleman's norm operator — and what that does and does not buy

**Confirmed, letter-for-letter.** The operator `𝒩` of identity (iv), `(𝒩g)((1+U)^2 − 1) = g(U)g(−2−U)`,
is the `p = 2` case of **Coleman's norm operator**, as printed in Coates–Sujatha, *Cyclotomic Fields
and Zeta Values* (2006), Definition 2.2.1 / Proposition 2.2.3 (their exposition of Coleman 1979,
*Division values in local fields*). Verified twice: by direct substitution at `p = 2`, and by
specialising Anderson's general Lubin–Tate formula. The brief's "`𝒩f = f` or `f^φ`?" ambiguity
resolves to **`𝒩f = f`, no twist**, because our tower has `k = H = ℚ_2` with no unramified part.

**`[X]` Correction (NS1003 §60(e), same day).** The formula matches, but the gloss "identity (iv) is the relative
norm `N_{ℚ(ζ_{2n})/ℚ(ζ_n)}`" is wrong: `E_{T̃}(−Y)` is the Galois conjugate of `E_{T̃}(Y)` only when every element of
`T̃` is odd (checked exactly in `ℤ[ζ_{16}][Y]`; `3` of `4` test sets differ). The norm in (iv) is taken in the
**evaluation variable** `Y` (the involution `Y ↦ −Y`), and Coleman's operator appears with `Y − 1` as its variable —
in his theory the variable is the tower parameter `ζ − 1`. So the operator coincides in form, the setting of his
theorem does not, and the "norm-coherent family" lead below is withdrawn as posed: every integer set gives a
`(Y ↦ −Y)`-coherent sequence trivially. The paragraphs that follow are kept as written.

**What it does not buy, stated precisely.** Coleman's *interpolation theorem* — norm-coherent unit
sequences correspond to fixed points of `𝒩` — is about genuine local **units** forming one
norm-compatible sequence up the whole tower. Our `e_j(T)` are generically not units; their positive
valuation is exactly what §58 measures, and a single finite-level `T` is not a compatible family.
Whether a self-similar family such as `T_h` can be arranged into a norm-coherent sequence is a
question the literature does not answer and that we did not previously know how to ask. **That is
the most promising structural lead in this review.**

**A clean negative on the growth law.** Weierstrass preparation over `ℤ_2[[T]]` was transcribed from
two independent primaries, and our law `v = 5h/2 − 6` with `h = 2^a` **does not** have the Iwasawa
shape `μp^a + λa + ν`: the coefficient `5/2` is not an integer (so it cannot be a `μ`) and there is
no linear-in-`a` term at all. Ferrero–Washington forces `μ = 0` for the classical objects of this
tower in any case. So §58's law is not an Iwasawa invariant in disguise, and looking for it there is
ruled out.

**The `p = 2` pathology is real and sourced.** Coates–Sujatha's structure theory for the local units
`U^1_∞/C^1_∞` assumes `p` odd at exactly the point where the idempotent decomposition is built, and
the `p = 2` case was still being worked out in the recent literature. Kummer's lemma likewise has no
clean `p = 2` analogue that we found. Our domain sits in the tower's awkward case.

**Weber, exactly.** Miller 2014's unconditional range is `m ≤ 8` — the brief did not overstate it.
A 2026 single-author unrefereed preprint claims `m ≤ 12`; recorded as **claimed, unverified**, per
the house fence. Within the verified range the units in our factorisations are provably cyclotomic,
which is a citable answer to the brief's own question.

## 3. Exact laws versus floors — why item 2 does not reach `(T4)`

- **`q`-Lucas is vacuous on our case.** Sagan 1992's theorem reduces indices modulo the order of the
  root; our `\binom hl_ζ` already has both indices below the root's order `2h`, so the congruence
  degenerates to a tautology. Higher-power `q`-supercongruences (Clark, Straub, Guo–Zudilin) require
  the modulus index to be **prime**. This is a genuine negative, not an oversight.
- **The `Φ_n(q)^r` dictionary resolves, unhelpfully.** `Φ_n(q) \mid F − G` is *exactly* `F(ζ_n) = G(ζ_n)`;
  powers `r ≥ 2` carry derivative information at `ζ_n`, but the school's actual payload is cashed at
  the *different* specialisation `q → 1`, which Guo–Zudilin themselves flag as not transferable back.
  No upper bounds on `v(e_j(T))` come from here.
- **Stickelberger resonates but does not specialise.** Its digit-sum form is the closest published
  structural analogue of our ground-state law `v(e_l(H)) = h − 2^{v_2 l}` — both are minimum-digit-sum
  laws — but the objects differ (finite-field character sums versus symmetric functions of roots of
  unity) and no source identifies ours as a specialisation. Open, not resolved.
- **Every divisibility theorem is a floor.** Ax–Katz, McEliece, Moreno–Moreno, Adolphson–Sperber, and
  the Aubry–Langevin chain through Gross–Koblitz at `p = 2`: all lower bounds on valuations. `(T4)`
  needs a ceiling. This is now a documented dead end rather than an untried direction.

## 4. The tools worth importing, ranked

1. **Kliuchnikov–Maslov–Mosca 2013, Lemma 5** — a two-sided floor-function bound on the valuation of
   a *sum* in terms of its summands' valuations plus an explicit cross-term correction, in
   `ℤ[ζ_8][1/\sqrt2]`. It is the only *upper*-bound-shaped valuation technique found anywhere in the
   review, proved by a real quadratic-form route in a different ring. Attach to `(T4)`.
2. **Massey–Costello–Justesen 1973** (read in full) — with Lucas, an exact minimum weight for the
   radical power `(z^i) ⊂ 𝔽_2[z]/(z^{2^a})`: `\min_{i≤j<2^a}2^{\mathrm{popcount}(j)}`. Our half-arc
   identity asks whether a specific word lies in a specific radical power; this is the ready-made
   tool for that question.
3. **Wagon–Wilf 1994, "When are subset sums equidistributed modulo `m`?"** (Electron. J. Combin. 1
   #R3) — an **iff** criterion via Gaussian-binomial/cyclotomic divisibility, of which antipodal
   balance is the `d = 2` case. Not named in the brief; the best match for the counting form of
   `(K1)` found anywhere.
4. **Hasse–Schmidt generalized Leibniz rule** — our `D_m` are literally Hasse derivatives at `1`, and
   the rule holds at every prime with no exceptions. Candidate for systematising the `D_m`-of-a-product
   expansions behind identities (vi)–(viii).
5. **Forest–Gosset–Kliuchnikov–McKinnon 2015, Thm 4.1** — an exact `𝔭`-adic denominator-exponent
   pattern at the prime above `2` in `ℤ[ζ_{2n}]`, proved by per-generator unit-coprimality plus
   additive bookkeeping. The closest external analogue of our `v`-ladder, for a different object.
6. **Dougherty-Bliss–Elizalde 2026** (arXiv:2603.15830, new) — an exact Ramanujan-sum closed form for
   `N_j(u)` on full intervals and a `ν_2`-graded recursion. Covers intervals, not our `H∖W` family,
   but it is the same shape of result `(T2)` needs. Note their bijection requires `\gcd(q,n) = 1`,
   which **excludes** `q = 2, n = 2^m` — independent confirmation that our case is genuinely open.

## 5. Corrections (report first, per the brief's own rule)

| # | correction | source |
|---|---|---|
| 1 | The general Kronecker-product uncertainty principle `H(Fv)H(v) ≥ n` is **Matolcsi–Szűcs 1973**, not Tao; Tao 2005 is the *sharp prime-order* refinement only | item 1 |
| 2 | Chebotarev (via Delvaux–Van Barel Thm 5) covers **every** square submatrix of `F_p`, not only principal minors — stronger than we assumed | item 1 |
| 3 | Tao's paper misspells Evans–Isaacs as "Evans–Stark" and misdates it 1977; correct is **Evans–Isaacs 1976**. Do not propagate the typo | item 1 |
| 4 | "Newman's integral matrices" (brief item 1.4) does not exist; the only Newman reference in range is his 1975/76 Chebotarev proof | item 1 |
| 5 | Sagan's `q`-analog paper is *Congruence Properties of q-Analogs*, Adv. Math. **95** (1992) 127–143; *Congruences via Abelian Groups* is Sagan, JNT **20** (1985) 210–237 — two different papers | item 2 |
| 6 | Hammons–Kumar–Calderbank–Sloane–Solé 1994 is about **cyclic** `ℤ_4` codes of **odd** length `2^m−1`, not negacyclic length-`2^s` codes; the right references are Blackford 2003, Dinh–López-Permouth 2004, Dinh 2005 | item 4 |
| 7 | Kasami–Lin–Peterson treat **punctured, odd-length** cyclic Reed–Muller codes, not the even-length `2^a` regime; Berman 1967 and Massey–Costello–Justesen 1973 are the right sources | item 4 |
| 8 | Z.-W. Sun's "unified theory" papers do **not** contain a theorem of the shape we attributed to them (fixed-size subset-sum counts `≡ 0 \bmod p`) | item 5 |
| 9 | Gao's zero-sum paper is **1997** (Discrete Math. 163:267–273), not 1996 | item 5 |
| 10 | Bauch–Bernstein–de Valence–Lange–van Vredendaal is about **multiquadratic** fields, not `2`-power cyclotomics | item 7 |
| 11 | Schönhage–Strassen's ring is the integer ring `ℤ/(2^K+1)`, not the polynomial ring `ℤ[z]/(z^h+1)` (that is Nussbaumer); and Kliuchnikov–Maslov–Mosca's "denominator exponent" is measured against `\sqrt2`, not `(1−ζ_8)` — a factor of `2` in the normalisation | item 7 |
| 12 | The Poonen–Rubinstein reference is their 1998 paper on diagonals of a regular polygon, not a "rational points on the unit circle" paper | item 6 |

## 6. Negative results (each with what was searched — detail in the item files)

- No prime-power Chebotarev in vanishing-coefficient or BCH-bound language exists anywhere found.
- Malavolta–Rosen's hyperinvertibility is prime order only, with **no** prime-power predecessor or
  follow-up; their own text flags that the finite-field analogue is false in general.
- No cyclic sieving phenomenon produces `\binom hl_{ζ_{2h}}`: the standard CSP evaluation order divides
  the ground-set size, ours is twice the top index. The one structurally matching candidate, dihedral
  sieving (Rao–Suk), is proved for **odd** `n` and explicitly open at even `n` — always our case.
- No count of vanishing sums of `k` distinct `2^m`-th roots exists; only existence (Sivek 2010), which
  at `n = 2^m` reduces to Lam–Leung's antipodal pairs, which we already have.
- No literature treats sets with no antipodal pair under any of four names tried; the nearest notion,
  `S ∩ (−S) = ∅`, is a different pairing and a different question.
- No explicit carry law for iterated finite differences of `q`-binomials (the `Q`-law's shape) exists.
- The Dyson-hierarchical-model and `p`-adic-physics resemblance to our self-similarity (viii) is
  **formal only** — no cited theorem asserts the same recursion. Reported as such, not inflated.
- The `2`-adic span / FCSR analogy to our carry law is real only at the level of a shared base ring
  `ℤ_2`; **no specific theorem transfers**.
- STARK-side: BCIKS20's correlated-agreement bounds are domain-**agnostic** (their own stated
  limitation), and the circle-STARK transfers for free precisely *because* no smoothness is used. A
  smoothness-exploiting result is exactly what does not transfer — which is our programme's premise,
  now confirmed from outside.

## 7. The in-session broad sweep (outside the brief)

Written up in full in `notes/LITREVIEW_20260908_smooth_domain_broad.md`. Two headline items:

- **Our vanishing condition is cyclotomic divisibility of a subset-sum mask**, the exact object of the
  integer-tiling literature (Coven–Meyerowitz, read as a primary). Their `(T1)` "evaluate at `1`" step
  *is* our §28(b), and their Lemma 1.1(7) is the downward fold transfer mirroring our §54 tower. **A
  new rung [ours] falls out:** vanishing at `r` levels of the fold tower forces `2^r \mid \binom{|T|}{j}`
  — validated by `experiments/ns1003aa_tiling_corollary.py` (PASS; up to `r = 4` observed).
- **Design of experiments** has graded vanishing character sums on `2`-groups since 1999
  (`J`-characteristics, generalized wordlength pattern `A_k(D) = N^{−2}Σ_{|s|=k}J_k^2(s)`, minimum
  aberration). Its **complementary-design identities** (Chen–Hedayat 1996, Tang–Wu 1996; unverified)
  are the same manoeuvre as our §57(b) twisted product, for the same shape of object.

Also there: a fence — `ℤ[ζ_{2^m}]` is wildly ramified and therefore **not** `ℤ[G]`-free, so Galois
averaging cannot stay `2`-integral; Leopoldt's associated order is the correct ring.

## 8. What to do with this, ranked

1. **Ask the Coleman question properly.** Is there a norm-coherent family of record polynomials up the
   tower — does `T_h` (or any family) lie in the fixed-point set of `𝒩`? The operator is confirmed
   ours; the theory attached to it is developed; the obstruction (non-units) is now precisely named.
2. **Try Kliuchnikov–Maslov–Mosca's Lemma 5 shape on `(T4)`.** It is the only upper-bound technique
   found. Its route (a real quadratic form) is not one we have tried.
3. **Read Wagon–Wilf and re-derive the antipodal-balance case.** An iff criterion for equidistribution
   of subset sums is close enough to `(K1)`'s counting form that its proof method matters.
4. **Port the complementary-design identities to `H∖W`** (after obtaining Chen–Hedayat and Tang–Wu).
5. **Bank the new rung** from §7 into the next numbered section, with the harness already written.
6. **Stop looking** for: a citation that proves `(K1)`; an Iwasawa `μ,λ,ν` reading of §58's law; a
   `q`-Lucas route to the `Q`-law; a CSP reading of the ground state; an upper bound from the
   Ax–Katz/McEliece family. Each is now a documented dead end with a reason.

## 9. Could not retrieve

Consolidated from the six registers: Newman's 1977 paper; Chen–Hedayat 1996 and Tang–Wu 1996;
Evans–Isaacs and Murty–Whang full texts; the LAA offprint of Delvaux–Van Barel (the 2006 report was
used instead); Olive 1965, Fray 1967, Désarménien 1982, Andrews 1999, Clark 1995; Sinnott's and
Ennola's originals; Amice; de Shalit's book; Washington's and Lang's primary text; Bhatt–Scholze full
text; Dinh–López-Permouth and Dinh (IEEE paywall) — leaving the explicit generator and nilpotency
index of the negacyclic chain ring unpinned, the largest single retrieval gap; Rao–Suk full text;
Sagan's CSP survey; Billey–Swanson full text; the Szabó–Sands monograph; Rédei, Hajós and Sands
originals.

## Status

Nothing in this review proves `(K1)`, the `Q`-law, or the depth-`3` question. One new elementary rung
was derived and validated in the broad sweep; one structural identification (Coleman's norm operator)
was confirmed; five dead ends were documented with reasons; twelve citations were corrected.
**The prize is not proved.**
