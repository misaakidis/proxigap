# Papers read in full — 2026-08-14 (the five from the C-A…F review)

Against `notes/LITREVIEW_20260814_claims_CA_to_CF.md`. Primary text only.
PDFs: Jo ePrint 2026/1432 (fetched); KKH `refs/kkh_eprint_2026-782.pdf`; Lam–Leung
`refs/lam-leung_math-9511209.pdf`; Marcus–Siegel and Roth–Siegel–Vardy from the
UCSD CMRR copies. Finite-field Lam–Leung from arXiv:math/9605216. Freiman–Litsyn–
Tsfasman 1999: abstract only (IEEE paywall); not used below.

Prize still not proved. Two corrections to yesterday’s review are load-bearing
(KKH Lemma 1 is the same cyclotomic-norm object as C-B; Jo §5.4 *names* the
smooth-domain constant-width problem). Verdicts C-A…F do not flip.

---

## 1. Jo, *Reed–Solomon Mutual Correlated Agreement Beyond the Johnson Radius*, ePrint 2026/1432

18 pages. Author: Sunghyeon Jo. Formal main theorem is **Theorem 3.4**, not the
informal 1.1.

**Theorem 3.4.** Fix integers `r ≥ 2`, `h ≥ 1`, and put
`t_{r,h} := ⌈ 2h√r / (√r − 1)² ⌉ + 1`. For all large `K`, `n = rK`, *any*
`L ⊆ 𝔽` of size `n`, `C = RS_{<K}(𝔽, L)`, at the `h`th integer budget above
exact Johnson `E_{r,h} = ⌊n − √(n(K−1))⌋ + h`:

> `B_C(E_{r,h}) ≤ A_{r,h} K^6`.

Uniform in the field and the evaluation set. Relative-radius gain `h/n = O(1/n)`.
Remark 3.5: first post-Johnson step needs shortening lengths `t = 17, 5, 2, 1` at
rates `1/2, 1/4, 1/8, 1/16`.

**Engine.** Agreement-set shortening (§3) reduces to BCHKS below-Johnson
(Jo’s Theorem 2.3 = BCHKS Thm 4.6 specialised to a line). MDS circuit-incidence
(Theorem 4.2) is exact when `T ≤ K+1` (Theorem 4.3) and exponential in `K` near
Johnson at fixed rate, so shortening is the near-Johnson engine.

**Theorem 5.1.** One Proth prime `Q < 2^{256}` with `v₂(Q−1) = 128`, `K = 2^{18}`,
smooth `H_n`, first post-Johnson budget has `ε_mca < 2^{-128}` at all four prize
rates (and the second budget at rate `1/8`). Table 1: certified `log₂ B_C(E) < 128`
by exact rational arithmetic, not floats.

**Theorem 5.2.** Exact `2^{-128}` crossings for four length-64 smooth codes
`RS_{<K}(𝔽_{q_K}, H_{64})`. The target holds at `E_safe` and fails at
`E_bad = E_safe+1`. At `n=64` this is many integer steps past Johnson (table:
11 and 13 steps at rates 1/2 and 1/4) — a *finite-n* circuit phenomenon, not a
constant-width asymptotic.

**§5.4, verbatim:**

> The main unresolved problem is asymptotic: obtain a positive constant relative
> improvement beyond Johnson for Reed–Solomon codes on a prescribed smooth
> subgroup while keeping the bad-parameter count sufficiently small. Shortening
> `Θ(n)` coordinates incurs an exponential transfer factor in general, whereas
> fixed shortening moves the relative radius by only `O(1/n)`. Progress therefore
> requires new structural information about agreement sets on smooth domains.

Jo also records (related work) that GG25 / GGSW26 “do not apply to a prescribed
smooth multiplicative subgroup” and that CS25 / KKH26 obstruct up-to-capacity
statements “including for smooth prime-field families.”

**Does not contain:** `char0(M)`, accident primes, `δ_comb`, field-averaging over
`p`. Shortening *destroys* the subgroup (`μ_n` minus `t` points is not
`μ_{n-t}`), so it cannot be composed with the program’s fold / norm-rigidity.

**On C-C.** Confirms: general-`L` methods stall at `O(1/n)` past Johnson; the
constant-width smooth-domain question is open and is *his* stated main open
problem. Does not make `δ_comb` a theorem.

---

## 2. Krachun–Kazanin–Haböck, *Failure of proximity gaps close to capacity*, ePrint 2026/782

16 pages. Local PDF read in full. Theorem numbering as printed.

**Theorem 1.** For `τ ≥ 1`, `δ ∈ (0,1)`, `β > max{τ+1, 12/5}`: infinitely many
`n = 2^b` and primes `p ≡ 1 (mod n)`, `p = Θ(n^β)`, RS on the multiplicative
subgroup of size `n`, `η = c/(τ log n)·(1+o(1))` with `c = c(δ*) ∈ (0,1)`,

1. list size `ℓ(δ* − η) ≥ 2^{c/η} = n^{τ−o(1)}`,
2. proximity-gap count `a(δ* − 2η) ≥ 2^{c/η}` while `Δ(u₁, C) ≥ δ* − η`.

The `12/5` is Thorner–Zaman [TZ24] for smooth moduli; Montgomery’s conjecture
would replace it by `1`.

**Lemma 1 (the additive-combinatorics lemma).** `G ⊂ 𝔽_p^×` multiplicative,
`|G| = s` a 2-power, `p > s^{s/2}`, `1 ≤ r ≤ s/2`:

> `|{x₁+⋯+x_r : distinct x_i ∈ G}| ≥ 2^r · C(s/2, r)`.

Proof, verbatim mechanism: `−g^i = g^{s/2+i}`, so sums with `S ∩ (−S) = ∅`
are values of *sum-polynomials*
`P(X) = Σ_j (−1)^{ε_j} X^{i_j}`, `ε ∈ {0,1}^r`, distinct `i_j ∈ [0, s/2)`.
If `P(g) = Q(g)` then `p` divides `Res(P−Q, Φ_s) = N_{ℚ(ζ_s)/ℚ}((P−Q)(ζ_s))`,
and `|Res| ≤ (2r)^{φ(s)} ≤ s^{s/2} < p`, so `Res = 0`, so `P = Q` by
irreducibility of `Φ_s`. **Remark 2** states the cyclotomic-norm form explicitly.

This is the same pairing as the program’s comb, and the same norms as C-B, run
in the opposite direction: KKH *deletes* primes that divide those resultants so
that the `2^r C(s/2,r)` sums stay distinct; the program’s accident primes are
primes at which extra `{±1}` identifications occur. The objects differ:
KKH counts distinct *r-fold sums of a subgroup*, not `|{η ∈ {±1}^s : Σ η_c ζ^c = 0}|`.
Lemma 1 is **not** `char0(s) = 2^{s/2}`.

**Appendix A proves Theorem 1 without Lemma 1.** Quotienting a bad list-decoding
centre (`u = x^{rm}`, list of vanishing polynomials of subsets `S ⊂ G`) at a
separating point `z`, after CS25 / BCH⁺25. **Proposition 3:** `c = H₂(ρ)`,
`β > max{τ+1, 12/5}`. **Proposition 4** (the sharp form for soundness):
`β > 12/5` only,

> `|{λ : Δ(u₀+λu₁, C) ≤ δ*−2η}| ≥ p/(2n)`, `η = Θ(1/log n)`.

So the load-bearing PG failure on smooth 2-power domains does **not** rest on
vanishing-sum combinatorics. Lemma 1 is a §2 convenience for huge `p`.

**On C-A.** Adjacent mechanism, different count. Completeness of the comb as
*all* char-0 solutions is not proved here.

**On C-B.** Remark 2 is the accident-prime mechanism for a restricted family of
cyclotomic integers (sparse ±1 polynomials of degree `< φ(s)`). It does not
census `M=16`.

**On C-C.** Confirmed from the PDF, not the abstract: the logarithm is of `n`.
Proposition 4 gives soundness error `≥ 1/(2n)` at gap `Θ(1/log n)`, independent
of how large `p` is (once `p = Ω(n^{12/5+})`). At prize `n=2^{20}` this is a
failure at `η ~ 1/20`, strictly below `δ_comb`’s `1/log₂ p`. The two-population
crossover remains a different object. If `δ_comb` is advertised as the largest
*safe PG radius*, Theorem 1 / Prop 4 refute that reading.

---

## 3. Marcus–Siegel, *On codes with spectral nulls at rational submultiples of the symbol frequency*, IEEE-IT 33 (1987) 557–568

UCSD CMRR copy read.

**Theorem 3.** For an irreducible FSTD, the following are equivalent: every
cycle has `RDS_f = 0`; finite range of `RDS_f`; coboundary
`a_{ij} = ω x(u_j) − x(u_i)` at `f = k f_s/n`; spectral null at `f`.

**Corollary (simultaneous nulls).** For rational-valued symbols, nulls at
`f₁,…,f_ℓ` are simultaneously realisable iff the corresponding roots of unity
are a full set of roots of an integer polynomial.

**Proposition 1 / Corollary 2.** Period-`p` *canonical* graphs: states in
`ℤ[x]/lcm(g_i(x))`, every FSTD with those nulls collapses by a labelled-graph
homomorphism. Example 6: nulls at dc and `f_s/2` force 2-way interleaving of
dc-null sequences.

**Proposition 3.** Interleaving `m` sequences each with bounded RDS at `f_s/n`
produces bounded RDS at the predicted frequencies `(pn+ℓ_j) f_s/(mn)`; the
canonical-graph argument shows this is *all* FSTDs with those nulls.

**Capacity.** Their running example (dc-null, states `ℤ`, labels `±1`) has
maximal entropy `C = log₂ λ = 1/2`. That is the Shannon capacity of an
*infinite* constrained system, not `|char0(M)|`.

**On C-A.** The constraint `Σ η_c ζ_M^c = 0` is exactly a first-order null at
`f = f_s/M`. They never enumerate the length-`M` block codebook. The comb is
their 2-way interleaving construction, completeness only in the FSTD (infinite
sequence) category, not for finite blocks with a single DFT bin zero.

No table contains `log₂ T(m)/(2m)`.

---

## 4. Roth–Siegel–Vardy, *High-order spectral-null codes—constructions and bounds*, IEEE-IT 40 (1994) 1826–1840

UCSD CMRR copy read. Object: `𝒮(n,k) = {x ∈ {±1}^n : (z−1)^k divides X(z)}`,
i.e. a *k*th-order null at **dc**, equivalently the first `k` power-sum moments
about the origin vanish. This is **not** a first-order null at frequency `1/M`.

**Theorem 2.4.** `𝒮(n,k)` is empty unless `n` is divisible by `2^m` with
`m = ⌊log₂ k⌋ + 1`. Proof: reduce `X(z) = (z−1)^k Y(z)` mod 2 and Euclid on
`z^n−1`. Tight for `k ≤ 5`; open in general.

**Table I.** Redundancy `n − log₂|𝒮(n,k)|` for `n ≤ 32`, `4 | n`, computed from
a generating function (their [14]), not a closed form. For `k ≤ 5`,
`𝒮(2k, k)` contains **exactly two words** (the Morse sequence of length `2k`
and its complement). That count is 2, not `2^{n/2}`.

**Theorem 2.6.** Sphere-packing: redundancy `≥ (k−1)(log₂ n − log₂(k−1))`.
**Theorem 2.7.** For `2k | n`, a nonconstructive lower bound implying
`cap(𝒮(k)) = 1` as `n→∞` with `k` fixed.

They note the resemblance to Reed–Solomon (any `k` positions determine the
rest; Vandermonde / Cauchy parity-check) and invoke Prouhet–Tarry for the
distance upper bound.

**On C-A.** Wrong frequency. Small-`n` tables exist and are brute/generating-function,
not `T(m)^{2^{a−1}}`. The 2-power divisibility is for DC high-order, not for
`char0(2^a) = 2^{2^{a−1}}`.

---

## 5. Lam–Leung, *On vanishing sums of roots of unity*, J. Algebra 224 (2000) / arXiv:math/9511209

Local PDF read.

**Theorem 2.2** (Rédei–de Bruijn–Schoenberg, recast):
`ker(φ: ℤ[G] → ℤ[ζ_m]) = Σ_i ℤ[G] · σ(P_i)`, and `= ℤ · σ(P_1)` if `m` is a
prime power. In roots of unity: every `ℤ`-linear relation is generated by
`1 + ζ_{p_i} + ⋯ + ζ_{p_i}^{p_i−1} = 0` under addition, subtraction, and
rotation. They immediately warn (p. 5) that **not** every vanishing *sum*
(nonnegative coefficients) is obtained from those by addition and rotation:
Rédei’s product example (2.6) is a minimal sum that is not similar to a prime
polygon. For `p=2` this is (2.8): `−(β+⋯+β^{q−1}) + (γ+⋯+γ^{ℓ−1}) = 0`.

**Main Theorem 5.2.** `W(m) = ℕ p_1 + ⋯ + ℕ p_r` — the set of *weights*
(repetitions allowed, coefficients in `ℕ`). Not a count of `{±1}^M`.

They work throughout in characteristic 0. No corollary enumerates full-support
sign patterns. `T(p) = 2^p+2` is not stated. The Galois/basis step in the
program’s `char0` proof ( `{ζ_{2^a}^u : u < 2^{a−1}}` is a `ℚ(ζ_m)`-basis) is
the same linear disjointness they use in the proof of Theorem 2.2
(`ℚ(ζ_n) ∩ ℚ(ζ_{n'}) = ℚ`), applied to a different counting problem.

**Companion, *Vanishing sums of mth roots of unity in finite fields*,
arXiv:math/9605216.** Theorem 1.1 restates the char-0 weight set. In char `p`,
`W_p(m) ⊇ ℕp + Σ ℕ p_i`, and this need **not** be equality: Example 2.1,
`p=11`, `m=5`, `1+1+9=0` in `𝔽_{11}`, so `3 ∈ W_{11}(5)` even though
`3 ∉ ℕ·11 + ℕ·5`. That is an extra weight at a prime `p ≡ 1 (mod m)` — the
prize congruence. **Theorem 2.6:** if `m = ℓ^a` and `Φ_m` remains irreducible
mod `p`, then `W_p(m) = ℕp + ℕℓ` (no extras). Remark 2.7: under that
hypothesis the only minimal vanishing sums are `p·1=0` and the prime polygon;
irreducibility is essential, and fails when `Φ_m` splits (i.e. `p ≡ 1 mod m`).

**On C-A / C-B.** They know extras appear precisely when `Φ_m` splits, and they
know a weight-set description when it does not. They do not list the primes at
which extras appear for fixed `m`, and they do not count `{±1}` solutions. The
`M=16` eleven-prime census is not here.

---

## Corrections to yesterday’s review

1. **C-A stays NEW-apparent** after full reads. Closest miss: KKH Lemma 1 uses
   the comb pairing and cyclotomic norms, but counts distinct `r`-fold sums,
   and Appendix A shows Theorem 1 does not even need Lemma 1.
2. **C-B stays PARTIAL**, with a tighter neighbour: KKH Remark 2 *is* the
   accident-prime mechanism for sparse ±1 cyclotomic integers of degree
   `< φ(s)`. The finite `M=16` audit is still not in print.
3. **C-C stays PARTIAL**, and Jo §5.4 now sits next to KKH Theorem 1 as the
   two published polarities: KKH fails PG at `η = Θ(1/log n)` on smooth
   domains; Jo proves MCA `O(K^6)` at `O(1/n)` past Johnson for *arbitrary*
   `L` and *names* constant-width on a prescribed smooth subgroup as the open
   problem. `δ_comb` is still not in either paper.
4. Freiman–Litsyn–Tsfasman 1999 was not obtained in full; the abstract is
   enough to keep it off the C-A exact-count path (DC high-order asymptotics).

Nothing in the five papers changes the program’s conclusions. Jo §5.4 is the
citation to use for the open problem the two-population law is aimed at;
KKH Theorem 1 / Prop 4 is the citation that forbids advertising `δ_comb` as
the largest safe *proximity-gap* radius.
