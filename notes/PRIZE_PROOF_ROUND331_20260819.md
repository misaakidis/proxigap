# THE PRIZE — ROUND 331 (analytic audit): the terminal chain checked against LANDING's own definitions — **it is neither sufficient nor minimal as written, and one of its inputs is wrong**: [ABF26] Def 4.3 counts **bad field elements `γ`**, and each agreement set certifies **at most one** of them (Lemma 331-A1, four lines), so the "class framing" MCA attack evaporates — the `2^{251.66}` family attacks `δ = 127/256` for *both* challenges and **nothing in the corpus attacks `126/256` for MCA**; the best threshold-130 pencil known (antipodal) yields `≤ C(128,65) = 2^{124.15}` bad `γ`, under every admissible allowance — so the **candidate answers coincide: `δ*_mca = δ*_list = 126/256`**, and R142-A's one-rung split ("MCA needs no realisation") is retracted; the **rung-1 MCA attack is made unconditional** by the quotient/deep-hole line (331-C: `≥ 2^{243.6}` bad `γ` at `δ = 127/256`, ten elementary lines, [KKH26] App. A's principle run at prize parameters on R125's proved list); **both challenges and the interleaved challenge are the rank strata of one `m×(s{-}k)` window matrix** (331-A: interleaved list = rank `0`, MCA = rank exactly `1`, the soundness formula is the strata sum, and the *mutual* condition deletes precisely the correlated stratum); the necessary-and-sufficient terminals are three rank-stratum bounds **T3/T4/T5**, against which 287-B and Lemma M are one-sided *sufficient instruments* (287-B sits within `2.76` bits of necessary *for its own object*, which itself over-counts every challenge object at rungs `≥ 2`); GGR11 provably cannot close `m ≥ 2` at the prize point (it needs `|Λ| ≤ 2^{17.2}`; the census gives `2^{124.15}`); and the availability-law story relocates intact: **`n = 256` is the last power of two at which the antipodal pencil fails to attack threshold 130 — the prize sits at exactly the scale where the two challenges merge**

**2026-08-19.** Analytic; no computation run. Instruction: read the prize definitions in
`LANDING.md`; check whether the terminal chain (as of R302) is necessary and sufficient; the five
standing documents may be outdated or wrong. They were — in one identified place. Everything below
is elementary: linear algebra over `𝔽_p`, degree counts, one Cauchy–Schwarz.

---

## 0. What the challenges literally count

From `LANDING.md` §1.1/§2.4 ([ABF26] Defs 4.1/4.3, Def 2.8/2.9):

> `ε_mca(𝒞,δ) := \max_{f_1,f_2}\ \Pr_{γ←𝔽}\big[\,∃S,\ |S| ≥ (1{-}δ)n:\ Δ_S(f_1{+}γf_2,𝒞) = 0\ ∧\ Δ_S((f_1,f_2),𝒞^{≡2}) > 0\,\big]`
>
> `|Λ(𝒞^{≡m},δ)| := \max_{\bar u}\#\{(c_1,\dots,c_m)∈𝒞^m : ∃S,\ |S| ≥ (1{-}δ)n,\ f_j = c_j \text{ on } S\ ∀j\}`

Three consequences the audit rests on:

- **The MCA challenge counts bad `γ` — elements of `𝔽`, for one fixed pair.** Not agreement sets,
  not codewords, not syndrome classes. The pair is chosen *before* `γ`.
- **The grid convention.** Distances are multiples of `1/n` ([ABF26] Rem. 4.2), so `ε_mca` and
  `|Λ|` are step functions of `δ`, constant on `[j/n,(j{+}1)/n)`. Read literally over real `δ`,
  "the largest `δ*` such that … and for all `δ > δ*` …" has no solution (the safe set is
  half-open); the well-posed reading — INSIGHTS #2, now checked against the text — is on the grid:
  **the answer is the largest `j/n` that is safe, two-sided iff `(j{+}1)/n` is attacked** (both
  quantities are monotone in `δ`, trivially, so one attacked grid point covers everything above).
- **Scope.** The challenge is *per code* ("Given `𝒞` … determine `δ^*_𝒞`"), over the regime
  {smooth `ℒ`, `ρ ∈ \{1/2,1/4,1/8,1/16\}`, `k ≤ 2^{40}`, `|𝔽| < 2^{256}`}. The campaign's
  instance (`n = 256`, `k = 128`, `p ≈ 2^{255}`) is one point of that regime — the critical one
  (§2.5) — and every answer below is an answer *for that instance*. The allowance is
  `ε^*|𝔽| ∈ (2^{126}, 2^{128})` across admissible `p`; "`2^{127}`" below means the value at
  `p ≈ 2^{255}`.

---

## 1. Theorem 331-A: the window matrix, and the challenges as its rank strata

Fix a size-`s` threshold (`s = (1{-}δ)n`) and words `f_1,\dots,f_m`. For `|S| ≥ s > k` the
restriction `𝒞 → 𝔽^S` is injective with image of dimension `k`; write
`v_j(S) ∈ 𝔽^{|S|-k}` for the syndrome of `f_j|_S` (zero iff `f_j` agrees with a codeword on all
of `S`). Equivalently, in the primal coordinate of 321-A: `v_j(S)` is the vector of `|S|-k`
cyclic windows `⟨c(T),\,S^l W_j⟩`, `T = S^c`. Assemble the **window matrix**
`M_S := (v_1(S);\dots;v_m(S)) ∈ 𝔽^{m×(|S|-k)}`.

> **Lemma 331-A1 (one `γ` per set; the mutual condition deletes rank 0).** Fix a pair
> `(f_1,f_2)` and a set `S`, `|S| ≥ s`. The `γ` for which `S` witnesses badness in Def 4.3 are
> the solutions of `v_1(S) + γ\,v_2(S) = 0` with `(v_1,v_2) ≠ (0,0)`:
> - `\mathrm{rank}\,M_S = 2`: no `γ`;
> - `\mathrm{rank}\,M_S = 1`, `v_2 ≠ 0`: **exactly one** `γ`; (`v_2 = 0 ≠ v_1`: none;)
> - `\mathrm{rank}\,M_S = 0`: every `γ` solves, **but then both rows agree with codewords on
>   `S`, so `Δ_S((f_1,f_2),𝒞^{≡2}) = 0` and no `γ` is bad via `S`.**
>
> *Proof.* `f_1+γf_2` agrees with a codeword on `S` iff its syndrome `v_1+γv_2` vanishes; the
> case split is immediate; in the rank-0 case `v_j = 0` means `f_j|_S ∈ 𝒞|_S`, which is joint
> agreement. ∎

> **Lemma 331-A2 (tuples from rank 0).** Every rank-0 set `S` (all syndromes vanish) determines
> exactly one tuple `(c_1,\dots,c_m)` (interpolation, `|S| > k`); every list tuple arises this
> way from its full agreement set; distinct tuples have distinct full agreement sets. Hence
> `|Λ(𝒞^{≡m},δ,\bar u)| = \#\{\text{full-agreement rank-0 sets}\}` — the exactly-agreement
> layering of 288-B, and at `m = 1` the set-vs-codeword bookkeeping of 302 §2. ∎

> ### **Corollary (the three objects are one matrix's strata).**
> | challenge object | stratum of `M_S` | conversion to the challenge count |
> |---|---|---|
> | `|Λ(𝒞,δ)|` (`m{=}1`) | rank `0` | sets → codewords (288-B) |
> | `|Λ(𝒞^{≡m},δ)|` | rank `0` (`m` rows) | sets → tuples (331-A2) |
> | `ε_mca(𝒞,δ)\cdot|𝔽|` | rank exactly `1` (`m{=}2`) | sets → **distinct** `γ` (331-A1) |
>
> The soundness formula ([ABF26] Lemma 6.6) `ε_mca + |Λ(𝒞^{≡2})|/|𝔽| + (1{-}δ)^t` is literally
> **the sum over the strata** of one pencil, plus the query term. And "mutual" is exactly
> "base-deleted": the correlated stratum (rank 0) is the one MCA does not charge. This is
> GEOMETRIC_PRIZE §6.3's line–tube reading (">` ε^*p` points of the tube") made exact; it is why
> MCA, not CA, is the provable-shaped notion here.

Safety direction, per line: `\#\{\text{bad }γ\} ≤ \#\{S : \mathrm{rank}\,M_S = 1\}` (each such
`S` names one `γ`). Attack direction: the bad-`γ` count is the number of **distinct** named
values — never more than the rank-1 set count, and the distinctness is the attacker's burden.

---

## 2. Sufficiency audit: four missing links, one error

Trace each challenge side of the claimed answers through the R302 chain
(S2 = D + M + mixture; planes-in-zoo; 288-B; the seam/287-B):

**L1 — the error: the MCA attack side.** `THE_ANSWERS.md` §1 tags the MCA attack at
`δ > 125/256` as **[PROVED]**, citing the `t{=}2` family "`2^{251.66}` size-129 sets sharing a
syndrome", on R142-A's premise that *"MCA needs no realisation."* Under Def 4.3 that premise is
false: size-129 sets are invisible at threshold 130, and on any fixed line **a syndrome class of
sets certifies at most one `γ` per class** (331-A1 — all sets of a pinned-`e_1` class solve the
same `γ`). What the family proves is the **rung-1** attack (`δ = 127/256`, threshold 129): for
the list as `2^{243.66}` distinct codewords (R125, unconditional), and for MCA via §331-C below.
At threshold 130 the corpus contains **no** bad-`γ` count above the allowance, and the
free-condition law (278-C) leaves exactly one structured pencil:

> **The antipodal pencil.** `(u_0,u_1) = (x^{130}, x^{128})`. A 65-pair antipodal `S` has
> `V̂_S(Y) = Q(Y^2) = Y^{130} - σ_1Y^{128} + \cdots` — the odd coefficients vanish **for free**
> (parity), so `c_S := V̂_S(x) - x^{130} + σ_1x^{128}` has degree `≤ 126 < k` and
> `-c_S = u_0 + γu_1` on `S` at `γ = -σ_1(S)`. Bad-`γ` count = distinct values of
> `σ_1 = e_1(\text{chosen pair-squares})` over 65-subsets of `μ_{128}`:
> ### `\;\#\{\text{bad }γ\} ≤ \binom{128}{65} = 2^{124.149}\;` — short of `ε^*|𝔽|` by `1.85`–`3.85` bits across admissible `p` (by `2.85` at `p ≈ 2^{255}`).
>
> **And the tower does not stack on one line**: a 66-pair set (size 132) needs the word to carry
> `x^{132}` — a fixed line pins the top degree, so per pencil exactly one size window
> contributes. (The `Σ_{j≥65}\binom{128}{j} = 2^{126.895}` tower, 0.10 bits under the allowance,
> is unavailable to any single pencil for the same reason it did not nest for lists, R139.)

Consequence: **the claimed answer `δ*_mca = 125/256` loses its attack side.** Candidate
correction: `δ*_mca = 126/256 = δ*_list` — decided by T4 below, in either direction, by the same
program.

**L2 — the MCA rung-1 attack, made unconditional (331-C).** [KKH26] Appendix A's
quotient/deep-hole principle, instantiated at the prize's parameters with R125's proved list as
the source. Let `w = x^{n-1}+x^k` with its `L = 2^{243.66}` distinct codewords at agreement 129
(`δ = 127/256`), and pick `z ∈ 𝔽 ∖ (ℒ ∪ \text{roots})`. Take the pair
`f_1 = w/(x-z)`, `f_2 = 1/(x-z)` (functions on `ℒ`). Then:

- for `g` in the list with agreement set `S_g` (`|S_g| = 129`): at `γ = -g(z)`,
  `(x-z) \mid (g+γ)` so `h = (g+γ)/(x-z)` is a codeword (degree `≤ 126`), and
  `f_1 + γf_2 = h` on `S_g`;
- `f_2` is a **deep hole at every size `≥ 129`**: `c(x)(x-z) - 1` has degree `≤ 128` and cannot
  vanish on 129 points, so the pair never jointly agrees — every named `γ` is bad;
- distinct values: `\mathbb E_z[\sum_v W_z(v)^2] ≤ L(1 + 127L/p) = L(1+2^{-4.35})`, so some `z`
  has `≥ L/1.05 = 2^{243.59}` distinct values `g(z)` (Cauchy–Schwarz; two degree-`<128`
  codewords agree at `≤ 127` points of `𝔽`).

> ### **Theorem-shape 331-C.** `ε_mca(𝒞, 127/256) ≥ 2^{243.59}/|𝔽| ≥ 2^{-12.4} ≫ 2^{-128}`, **unconditionally**. Hence `δ^*_{mca} ≤ 126/256` on the grid. *(A direct line `(x^{129},x^{128})` also attacks rung 1 with `2^{134}` sign-pattern sums — but its distinctness is exactly height-`≤2` relation-freeness in `𝔭`: even the attack side rides the seam. The quotient route needs nothing.)*

**L3 — MCA safety is a pencil statement, and its assembly is unwritten.** The Def-4.3 safety
side at threshold 130 is: for **every** pencil, `\#\{S : \mathrm{rank}\,M_S = 1\} ≤ ε^*|𝔽|`
(then a fortiori distinct `γ`). The chain holds every part — 302-A (each member's `Z` collapses
to rung-1 counts), the vertex-link pencil identity (298–300), the corrected pencil Markov with
base subtraction (301 §1), and 331-A1's base deletion — but the assembled per-pencil bound is
nowhere written. It is **T4** below; the extremal candidate is the antipodal pencil at
`2^{124.149}`. This is what "S4 / the class framing" always was; in Def-4.3 semantics it is the
rank-1 stratum, not `\max_λ N(λ)`.

**L4 — `m ≥ 2` is genuinely uncovered.** At `δ = 126/256`: `η = δ_{min} - δ = 3/256`,
`b = ⌈δ/η⌉ = 42`, `r = ⌈\log_2 43⌉ = 6`, so GGR11 (LANDING Lemma 2.10) gives
`|Λ(𝒞^{≡m})| ≤ \binom{48}{6}|Λ(𝒞)|^6 = 2^{23.55}|Λ|^6`: to land under `2^{127}` it needs
`|Λ| ≤ 2^{17.2}`, and the census extremal is `2^{124.15}`. **Provably insufficient at the prize
point** — the `m`-row rank-0 statement (T5) must be proved directly. ([Jo26] Thm 4.7 would make
`ε_mca` interleaving-free; unreviewed, off the critical path. The fold embedding maps
`μ_{128}`-interleaving into `μ_{256}`, the wrong direction.) Attack side at `m ≥ 2`: inherited
by the diagonal (`(c,\dots,c)` tuples), so only safety is open.

**L5 — conversions and scope.** The per-rung 288-B set→codeword conversions (owed since 302,
"mechanical") are part of T3/T5's statements, not extras — 331-A2 is their formal home. And the
resolution's scope must be stated per-instance (§0): at `n ≥ 262`-grade the antipodal pencil
crosses the allowance and the answers split again; the chain's instance is the merge point.

---

## 3. Necessity audit: what the chain's terminals actually are

- **The identities keep.** Theorem A (R111, verified at 44 primes), 281-B, the census (295-A),
  300's rank dichotomy, 302-A, 331-A: exact statements, unconditional, load-bearing in any route.
- **287-B is a one-sided sufficient gate — within `2.76` bits of necessary *for its own
  object*, which over-counts the challenges.** Two-sided sandwich for the `s = 130` class
  object: the gate (287-A, verified R303) closes iff `S_2 := \sum_{𝔮𝔭∖0,\ \text{tern}} 2^{-w} ≤ 0.918`;
  the exact identity gives `N^{(130)}(0) = \binom{128}{65}(1 + S_W)` with
  `2^{-w} ≤ W(w)/W(0) ≤ q^w` per weight (each two-step ratio
  `(65{-}\tfrac k2)(63{-}\tfrac k2)/((128{-}k)(127{-}k)) ∈ [\tfrac14, 0.2520)`), so
  `S_2 ≤ S_W ≤ 3.68\,S_2`, and the object crosses `2^{127}` iff `S_W > 6.216`. Blind window:
  `S_2 ∈ (0.918,\,6.216]` — at most `2.76` bits. **But** crossing the *object* does not break
  the prize: sets are not codewords (the crystal word's rung-2 parity death, R172, blocks the
  realization), and not `γ`'s (331-A1). So 287-B is *necessary for the gate route* and *not
  known necessary for the answer* — its converse is the realization question, first step 304-A.
- **Lemma M is stronger than needed by the loop.** The prize needs the rank-`≥3` stratum under
  `ε^*|𝔽|`; M demands it under the rank-2 cap — `2.85` bits lower — with the `n^6` constant a
  further `≈ 80` bits below every known structure. Sufficient with room; not necessary as stated.
- **T3 is necessary for T4.** The quotient line (331-C's mechanism, run at threshold 130) turns
  any word with `|Λ(w, 126/256)| = L` into a pencil with `≥ L/(1+127L/p)` bad `γ`: **a list
  attack at a radius is an MCA attack at the same radius.** So MCA safety at `126/256` *implies*
  list safety there up to one bit — the audit re-derives, at `ε^*`-precision, [BCHKS25]'s gloss
  (LANDING §9): list bounds are a prerequisite for proximity gaps past Johnson. The converse
  fails (pencils are more than quotient lines), so T4 is strictly stronger than T3.

> ### **Verdict on the R302 chain.** *Sufficient?* **No** — its MCA attack input is false in the challenge's semantics (L1); its safety terminals bound objects one conversion away from the challenge quantities (fixed by 331-A, but T4's assembly and all of T5 are unwritten); `m ≥ 2` is open with the only cited transfer provably inadequate (L4). *Necessary?* **No** — 287-B and M are one-sided sufficient instruments, quantifiably stronger than the answers require. *What is both:* the three rank-stratum bounds T3–T5 below, which are restatements of the challenges themselves after the two four-line conversion lemmas.

---

## 4. The re-aimed chain: five terminals, all elementary in statement

For the instance `𝒞 = RS[𝔽_p, μ_{256}, 128]`, on the grid, at threshold 130 (`δ = 126/256`):

```
T1  (attack, list, 127/256)    PROVED: R125's word, 2^{243.66} distinct codewords.  [unconditional]
T2  (attack, MCA,  127/256)    331-C: quotient/deep-hole pencil, >= 2^{243.59} bad gamma.
                               [unconditional; write-up owed at theorem grade]
T3  (safety, list, 126/256)    all words: rank-0 sets of every 1-row system, converted by 288-B,
                               <= eps*|F|.  = the S2 program exactly as specified (D, M, mixture,
                               planes-in-zoo, cleanliness/287-B for the accidents).
T4  (safety, MCA,  126/256)    all pencils: rank-exactly-1 sets <= eps*|F|.  Extremal candidate:
                               the antipodal pencil, 2^{124.149}, margin 1.85-3.85 bits.
                               Instruments: 302-A, pencil sum rule, base deletion (331-A1),
                               corrected Markov, parity.  STRICTLY CONTAINS T3 (quotient lines).
T5  (safety, list^{=m}, 126/256)  all m-row systems, constant m: rank-0 sets -> tuples <= eps*|F|.
                               Candidate theorem: the diagonal is extremal (|Λ^m| = |Λ| here).
                               GGR11 cannot substitute (needs |Λ| <= 2^{17.2}).
```

Answers, two-sided on the grid, if T3–T5 land: **`δ^*_{list}(m) = 126/256` for every constant
`m` (T1 + T3/T5), and `δ^*_{mca} = 126/256` (T2 + T4)** — the answers coincide at this `n`. If
instead some pencil beats `ε^*|𝔽|` at threshold 130, T4's own extremal analysis exhibits it, the
MCA answer reverts to `125/256`, and the safety burden moves to the threshold-131 strata — the
same program one rung down. **Either way the same three bounds decide the prize**; no branch
needs the class framing.

What survives as instruments, unchanged: both attack constructions; Theorem A and the 287-A/B
gate (now aimed at accidents inside T3/T4, where 281-C routes every mod-`p` novelty through
`𝔭 \mid` a sparse integer); the census and rank dichotomy; 302-A; Lemma D/M as the working form
of T3's stratum bounds; 288-A/301-A's cleanliness reduction — both quantifiers of T3/T4 still
converge on the one prime. The `+3.32`, S4, and the class-framed MCA ledger stay retired (R303),
now for the additional reason that the class category was never the challenge's category.

## 5. Dispositions

- `THE_ANSWERS.md`: **audit notice added** — the MCA attack-side [PROVED] tag does not survive
  Def 4.3; candidate correction `δ^*_{mca} = 126/256 = δ^*_{list}`; the `m ≥ 2` evidence row
  loses GGR11. Body kept for the record.
- `HANDOFF_COMPLETE_THE_PROOF.md`: **notice added** to §2 (status table) pointing here; §5's
  routes and §8's anchors unaffected.
- `THE_REDUCTION.md` needs no patch: its `δ^* ≤ 0.4921875` is the correct ceiling from the
  127/256 attack (its ladder's `δ` column reads as implied ceilings, not attacked radii — noted
  here so nobody re-trips).
- R142's §A degree computation (two pins at `s = 130`) **stands** and is used above; only its
  MCA half ("needs no realisation") is retracted. R122/123's measurements were list counts and
  are untouched.

## Fences

331-A1/A2 are displayed four-line arguments; their only inputs are `|S| > k` injectivity and
Def 4.3/Def 2.9 quoted from LANDING. 331-C's three steps are displayed (degree count, deep-hole
degree count, Cauchy–Schwarz over `z`); it uses R125's list count, which is proved and was
verified as distinct codewords at `n = 16`; the constant `2^{-4.35} = 127L/p` is arithmetic at
`p = 2^{255}` and the claim is stated with the worst admissible `p`. The antipodal-pencil cap is
a count of subsets (`≤ \binom{128}{65}`), an upper bound on that pencil only; "no known pencil
beats it" is an exhaustion over the corpus's structures backed by 278-C's free-condition law —
**not a proof**; the proof is T4 and it is open. The `2.76`-bit sandwich uses the two-step ratio
bounds displayed; endpoints checked at `k = 0` and `k = 124`, monotonicity between them is
claimed from the displayed formula and should be verified once symbolically. GGR11 parameters
(`b = 42, r = 6, \binom{48}{6} = 2^{23.55}`) are arithmetic from LANDING Lemma 2.10's own
formula. The candidate coincidence of the answers is **conditional on T4's extremal question**,
flagged as such in §4; nothing here proves T3, T4 or T5. [Jo26] remains unreviewed and off the
path. No computation was run; every number above is hand arithmetic on stated formulas or a
quoted anchor.

**The prize is not proved.** But the ledger is now aimed at the objects the challenges actually
count: one matrix, three strata, three bounds — with both attacks standing at `127/256`, both
safeties open at `126/256`, and the two Grand Challenges, at exactly this `n`, plausibly one
question asked twice.
