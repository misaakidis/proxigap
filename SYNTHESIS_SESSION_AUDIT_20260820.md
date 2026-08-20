# SESSION SYNTHESIS — the audit session: one theorem, two commits, two self-corrections

**2026-08-20.** Session opened with the agent prompt written verbatim in `PRIZE_PROOF_ROUND413`
§5 (catalogue every domain and ideal property the chain uses). It ended somewhere else: with a
proved theorem that empties **half the pencils** at every 2-power domain, and with the audit's own
headline finding re-scoped down to a single unverified data point.

Artifacts: `notes/AUDIT_DOMAIN_AND_IDEAL_PROPERTIES_20260820.md` (`9081877f`),
`notes/HANDOFF_INTUITIONS_KEYSTONE_20260820.md` (`bbac1f04`), and this file.

---

## 0. The one-line result

> ### `e_j(T) ≡ \binom{m}{j} \pmod{𝔮}` — and at rate `1/2` on a `2`-power domain `m = 2^{k−1}−2`, so by Lucas `\binom mj` is **odd for every even `j`**, hence `ℱ_j = ∅`: **every even pencil is empty.**

Seven lines, prime-free, domain-only, unconditional. It halves the Keystone's domain and it
halves the cost of the one experiment the campaign's biggest open question depends on.

---

## 1. The audit — ten findings, two critical

Committed in full at `9081877f`. The two that matter:

* **F1.** `2^{100.44}` is the **antipodal** ladder (R365-A; R365-C/F say so explicitly), quoted since
  R390 as the census for every line. R364-E measured the maximum over rung-2 monomial pencils at
  the **crystal** `2^{124.15}` across six orders. So R400's `2^{109.47}`, R412's `2^{111.1}`, the
  write-up's "margin `17.5` bits", skeleton item 60 and — above all — 409-D's *"`26.6` bits of
  slack, a lossy Keystone suffices"* looked `15`–`24` bits optimistic. **Re-scoped in §5 below.**
* **F2.** R412-B's headline census `2^{111.1} = 525·2^{100.44}·2^{1.6}` silently re-imports
  `N_0 ≤ 524` from **retracted** R399-C. R400 carries the notice; R412 never mentions `N_0`.

Plus F3 (coset-vs-line currency mismatch in the descent), F4 (the Keystone has three inequivalent
live statements; 405-E's classification form is measured false by R369-D), F5 (the Keystone's
inputs are dust-scoped while 412-B's assembly needs weight-`≤252` directions — exactly where
407-B's rung margin dies), F6–F7 (level-uniformity and branch double-counting, flagged four times,
discharged zero times, with a concrete `B_1 = 21·127` slip), F8 (the dirt heuristic is inconsistent
by `~88` bits), F9 (R413 §6.3 nominates the Turyn/circulant route that
`difference_set_nonexistence.md` already proved vacuous at completely split `p`), F10 (413-C is
over-quantified relative to 412-C's rate-`1/2` scope).

---

## 2. New mathematics — the ultrametric attack

Attacked the Keystone in the `𝔮`-adic space starting from the horizon. `n = 2^k`,
`R = ℤ[ζ_n]`, `d = φ(n) = n/2`, `v_𝔮(2) = d`, `R/𝔮 = 𝔽_2`, `R/2R = 𝔽_2[x]/(x^d−1)`.
`ℱ_j = \{T : |T| = m,\ e_j(T) = 0\}`, `m = n − κ − 2`.

### 2.1 Rigidity (415-A/B/C) [proved; verified `n = 16`, 0 violations]

* **Move dictionary.** `a ∈ T` is movable `\iff e_{j−1}(T∖a) = 0` — and then it moves *anywhere*.
  Movability is a property of the point alone.
* **Frozen tower.** `r` movable points force `e_{j−1} = ⋯ = e_{j−r} = 0` on `T` minus those points;
  at `r = j` this reads `e_0 = 1 = 0`. Hence **every `T ∈ ℱ_j` has at most `j−1` movable points.**
  Measured max at `n = 16`: `0, 2, 0` against bounds `0, 2, 4` — **tight at `j = 1, 3`.**
* **Balance identity.** `\sum_{a∈T} a·e_{j−1}(T∖a) = j·e_j(T) = 0`: every solution is a vanishing
  sum of the domain's own roots of unity, weighted by its lower-degree defects. *The certificate has
  its own centre of gravity.*

### 2.2 The horizon (415-D/E, 416-B/C) [proved; sign-blindness verified]

* **The fold is the Frobenius.** In char 2, `(1+x_cz)^2 = 1 + x_c^2z^2` while a doubled cell gives
  `(1+x_cz)(1−x_cz) = 1 − x_c^2z^2`. So `E_T(z) ≡ \prod_c (1+x_cz)^{μ_c} \pmod 2`:
  **doubling a cell *is* squaring.** This is R387-A's filtration morphism in one identity.
* Consequently signs vanish mod `2`, so the first `d` digits are **sign-blind** — a condition on the
  cell-set alone. Explicitly: `Ē_j(C) = \sum_i P_{j−2i}Q_i^2 = \sum_r N_r x^r = 0`, i.e.
  **`N_r` even for every `r ∈ ℤ/d`**, `N_r` = the number of `j`-sub-multisets with cell-sum `≡ r`.
* Applied to the balance identity: the doubles contribute `≥ 𝔮^{d}` and drop out, so
  `\sum_{a∈\mathrm{singles}} a\,e_{j−1}(T∖a) ≡ 0 \pmod{𝔮^{d}}`. For **odd `j`** this *is* the
  horizon digit of the real condition and is nearly tight (measured `215` vs truth `210` at
  `n = 20`); for **even `j`** it is **vacuous**, because `j·e_j(T)` is divisible by 2 and
  `v_𝔮(2) = d`.

### 2.3 The theorem (416-A) [proved]

> **Theorem.** For `n = 2^k` at rate `1/2`, `ℱ_j = ∅` for every even `j`.
>
> *Proof.* `Φ_n(x) = x^{n/2}+1 ≡ (x+1)^{n/2} \bmod 2`, so `2` is totally ramified and
> `R/𝔮 = 𝔽_2`; hence `ζ^a ≡ 1 \pmod 𝔮` for every `a`, and `e_j(T) ≡ \binom mj \pmod 𝔮` for every
> `T`. Now `m = 2^{k−1}−2 = 2(2^{k−2}−1)` has `\mathrm{bits}(m) = \{1,…,k−2\}`; an even
> `j ≤ m` is `2j'` with `j' < 2^{k−2}`, so `\mathrm{bits}(j) ⊆ \{1,…,k−2\} = \mathrm{bits}(m)`, and
> by Lucas `\binom mj` is odd. So `e_j(T) ≡ 1 \pmod 𝔮 ≠ 0`. ∎

Verified: `n = 16` (`m = 6 = 110_2`) kills `j = 2, 4` — measured `|ℱ_2| = |ℱ_4| = 0`; `n = 20`
(`m = 8 = 1000_2`, not a `2`-power domain) kills nothing in range — measured all `ℱ_j ≠ ∅`.

**Why the radius is exactly here.** `m = 2^t − 2` are precisely the integers whose even submasks
are *all* the even numbers below them. One step up (the attack radius) `m = 2^{k−1}−1 = 11…1`
would kill every `j` — consistent, since at rung 1 there is no residual condition and every witness
fires. **A fourth reading of `δ^\ast`, and the first arithmetic one: the answer point is where the
binomial coefficients turn odd.** The kill is special to rate `1/2`; at rate `1/4`
(`m = 190 = 10111110_2`) only some even `j` die.

### 2.4 The reduction for odd `j` (416-D/E/F/G) [proved]

* **Second digit is affine in the signs.** With `ε_c = 1 − 2δ_c`,
  `e_j(T) ≡ Ē_j(C) − 2\sum_{c} δ_c\,Φ_C(x^c) \pmod 4`, where
  `Φ_C(X) = \sum_{s<j} Ē_s(C)X^{\,j−s}` — **one universal degree-`j` polynomial per cell-set.**
  Hence `\#ℱ_j ≤ \sum_{C\ \mathrm{horizon}} 2^{|A(C)| − ρ(C)}`,
  `ρ(C) = \mathrm{rank}_{𝔽_2}\{Φ_C(x^c)\}`.
* **Rank deficiency is char-2 PTE.** `\sum_{c∈L}Φ_C(x^c) = \sum_{t=1}^{j} Ē_{j−t}(C)\,p_t(L)` —
  cut by the first `j` power sums of `L` in `𝔽_2[ℤ/d]`. For `j = 1` the columns are distinct
  monomials, `ρ` is full — which is why `ℱ_1` is rigid and Lam–Leung pins it exactly.
* **Tree decomposition.** The Frobenius image of `𝔽_2[x]/(x^d−1)` is the even-exponent part
  `𝔽_2[w]/(w^{d/2}−1)` — the level-below residue ring. So `Ē_j = 0` at level `k` splits into **two
  conditions of the same shape at level `k−1`**, and again below. Conditions double, ring halves:
  the Merkle readout of the condition. *(A reorganisation of `d` bits, not an amplification.)*
* **Termination.** `v_𝔮(z) ≤ \log_2|N(z)|`, so with the archimedean box the condition is
  equivalent to `≈ 122` finite digit-blocks. `𝔮` supplies the digits, `∞` supplies the stopping
  rule, `p` asks the question — the three places, doing their three jobs.

### 2.5 The cell-closed injection [proved]

On a cell-closed witness the annihilator of `𝒞|_S` is spanned by two divided differences, so a bad
`γ` is unique unless `λ_0(v) = λ_1(v) = λ_0(u) = λ_1(u) = 0`, which is **correlated agreement on
`S`** — the theorem's other horn. Hence, for a line with no correlated agreement,
`\#\{γ` bad via a cell-closed witness`\} ≤ \binom{n/2}{κ/2+1}` (`= 2^{124.15}` at the prize).
Verified: 0 injectivity violations over 480 random lines at `n = 8, 12, 16`.

---

## 3. Two self-corrections, owned

**(i) The handoff's §3 claim is withdrawn; its lemma stands.** §3 of `bbac1f04` claimed the
cell-closed injection would dissolve F1 by leaving only a ladder-sized de-cohering branch. Measured
at `n = 20, j = 4` and `n = 24, j = 6`, the de-cohering branch carried `176/177` and `864/865` of
the bad challenges. **Claim withdrawn.**

**(ii) — and then that measurement turned out to be void.** Both were **even `j` at non-2-power
orders**. By §2.3 those families **do not exist** at `n = 16, 32, 256`. At `n = 16`, the only clean
order in that run, the maximum over `j` is `40` — the ladder exactly, entirely torsion, with the
de-cohering branch nonempty only at `j = 3` (`16` of `36`).

So the honest state of §3 is: **the lemma is proved and worth keeping; its claim is neither
established nor refuted, and the evidence I used to withdraw it was contaminated.** Both levels of
error came from the same cause, which is §6's rule.

---

## 4. Where F1 stands now

Of R364-E's five exhaustive orders (`n = 12,16,20,24,28`) with `\arg\max_j = 1,1,4,5,6`:

| order | 2-power? | `\arg\max_j` | bits over crystal | status |
|---|---|---|---|---|
| 12 | no | 1 | `−0.21` | |
| **16** | **yes** | **1 (odd)** | **`−0.49`** | max `= 40 =` **the ladder exactly** |
| 20 | no | 4 (**even**) | `−0.18` | family dead at 2-powers |
| 24 | no | 5 | `+0.61` | `3 \mid 24` — extra Lam–Leung species |
| 28 | no | 6 (**even**) | `+0.13` | family dead at 2-powers |
| 32 | yes | ? | `+0.46` | **from the retraction log, not the table** |

> **F1 is neither confirmed nor refuted. It now rests on `n = 32` alone** — and §2.3 halves the cost
> of checking it, since only the 7 odd `j` exist there.

At the only clean order with published detail, the maximum **is** the ladder. That is the opposite
of what F1 asserts. It is one data point and I claim nothing from it beyond: *run `n = 32`.*

---

## 5. The lattice side

* **`TIV` is Ring-SIS / SWIFFT-shaped, not NTRU-shaped.** Ours is one short element of a rank-1
  **ideal** (det `p`); NTRU is a short vector in a rank-2 **module** (det `q^N`). Consequence both
  ways: overstretched-NTRU attacks (ABD16, Kirchner–Fouque) do not transfer in, and CDPR-style
  subexponential ideal-SVP does not either (it needs a principal ideal and a subexponential factor;
  ours is a constant `≈ 1.35`). The parameter match is exact and not a coincidence: **FRI needs
  `n \mid p−1`; SWIFFT needs `q ≡ 1 \bmod 2n`. Same condition, and it is why the two subjects meet.**
* **Cleanness is a genericity assumption, not a hardness assumption.** `3^{128} = 2^{202.9} < p`, so
  the map is expanding and absence is generic. Genericity assumptions are *decidable for a named
  instance* — so **compute it**, do not assume it.
* **Prime-intrinsic restatement** (discharges the ledger's unverified Galois-naturality): `TIV` is
  false at *every* prime above `p` `\iff p \nmid \mathrm{Res}(x^{n/2}+1, ε(x))` for every nonzero
  ternary `ε` of weight `≤ n/4`.
* **The weight floor is the textbook ideal-lattice minimum** `λ_1(I) ≥ \sqrt d\,N(I)^{1/d}`; its
  equality case is exactly flatness (`ORCH` Thm 109), which Thm 110 kills at `w = 2^k` and Thm 112
  no-goes for reweighting. Ladder at the prize: floor `44.8`, ternary target `90.5`, Gaussian
  `122.5`. **The norm route is saturated at a factor 2 — the 128-bit deficit is structural.**
* **Prime families.** The arithmetic families (registration index, NAF weight, Proth cofactor) are
  refuted *and run backwards* — structured primes are the rigid ones. The working invariant is
  geometric: **defect depth**, short chord-polygons on the circle, enumerable by weight.
  **BLS12-381's scalar field is a genuine admissible prize prime** (`254.86` bits, 2-adicity 32) —
  the natural certificate target. BN254's just misses (`253.60` bits). The small FRI fields
  (Goldilocks, BabyBear, KoalaBear) are not merely inadmissible but **provably dirty**.
* **The cliff in `n`.** Safety at `δ^\ast` needs `3^{n/4}/2 < ε^\ast|𝔽|`, failing at `n ≈ 323`;
  the crystal wall is `n ≈ 262`; cleanness fails at `n ≈ 345`. **"26.6 bits of slack" is really
  `Δn ≈ 67` to a cliff.** At `n = 512` the antipodal pencil alone gives `≈ 2^{202}` against an
  allowance `< 2^{128}`: **MCA at `(n−κ−2)/n` is outright false there** — stronger than 412-C's
  "the collapse does not apply", and a free falsification test for any candidate Keystone.

---

## 6. The two rules this session produced

**(R1) Non-2-power test orders are not small versions of the problem — they are different
problems.** Both governing mechanisms depend on the prime factorisation of `n`: Lam–Leung admits
extra vanishing relations when an odd prime divides `n`, and Lucas kills different `j` depending on
the binary shape of `m`. The ledger is full of scar tissue from this (R363-D retracted, R364-D's
correction, R365-A's criterion, R369-D's *"fails at `n = 12, 20, 24` precisely where an odd prime
fits"*), and it burned me twice today. **Extrapolate only through `2`-powers.**

**(R2) A claim about a digit must be proved digitally.** All three of the session's earlier
retractions (R399's per-cell valuation, R403-B's 2-power norm, R410-C's dropped term) were **digit
claims justified by shape**. In a digital problem there is no "approximately right", so a
size-or-analogy argument is unconstrained by the arithmetic and will fail the moment someone
computes the digit. *If it was argued by shape, it is probably wrong.*

Both rules follow from one fact: **`R/𝔮 = 𝔽_2` and every domain point is `≡ 1`, so modulo the
tree's own prime the domain collapses to a point.** All its content is in the digits. That is why
identities live and estimates die — 409-B and 411 are the coding-theoretic symptoms; this is the
arithmetic cause. It also restates axiom A1 better: `Z_D = X^n−1 ≡ (X−1)^n \bmod 2` says the domain
is **one point of multiplicity `n` at 2** — maximally ramified, maximally digital.

---

## 7. What is next, in order

1. **Run `n = 32` exhaustively over odd `j` only** (`s_0 = 18, k = 16, m = 14`; 7 pencils).
   Compare `\max_j|Φ(ℱ_j)|` against ladder `3280` and crystal `11440`. **This one number decides
   F1**, and §2.3 halves its cost.
2. **Close the two missing inequalities** for odd `j`: (K1) the number of horizon-passing cell-sets;
   (K2) a lower bound on `ρ(C)` (a char-2 PTE non-coincidence). Neither can be a counting argument
   — 409-B and 411 shut that door, and §6 says why. **Both must be identities.**
3. **Halve the degree, not just the domain.** Frobenius acts on `j` as well as on `n`; the descent
   should run `(n, j) → (n/2, ⌊j/2⌋)`, bottoming out at `j = 1` where Lam–Leung is a theorem. At the
   prize the middle is `j = 63`, so six folds reach `(n,j) = (4,1)` — which is exactly the campaign's
   own "`n = 8` base", now with a reason.
4. **Run the certificate** at BLS12-381's scalar field.
5. **Propagate the R399 retraction into R412/R413** so the headline census stops carrying `525`.

---

## Fences

§2.3 is proved outright and does not depend on any measurement. §2.1/2.2/2.5 are proved and
independently verified at `n ≤ 20`. §4's table is a re-reading of R364-E plus one number from
`RETRACTIONS.log` whose provenance I could not open; the conclusion drawn is only *"F1 rests on
`n = 32`"*. §5's lattice statements are identifications and citations, not new theorems. §6 is
methodology, argued from §2 but not proved. `ℱ_j` is the **monomial-pencil** family (R364-A), which
is where F1's evidence lives — it is **not** the general de-cohering stratum, so §2.3 is a
Keystone-grade theorem about the test family, not the Keystone. Two verification jobs (the `n = 24`
emptiness prediction `ℱ_2 = ℱ_8 = ∅`, and the direct horizon-digit filter) were still running at
write-up; neither is load-bearing.

**The prize is not proved.** But the session closed with the ledger's first genuinely *digital*
theorem, half the pencils gone, the biggest open question reduced to one afternoon's computation,
and two rules that would have prevented most of the mistakes this campaign has had to retract —
including the two I made today.
