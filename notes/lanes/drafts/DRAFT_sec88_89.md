# DRAFT for the gate — image note §88 (erratum to §79–§87) and §89 (the barrier, the twist test, round 5 of the lanes)

*Sent whole to Lane R. Header contract: every item opens with its tags; `fold:` / `place:` lines where a `[P]` is new. Harness for
both sections: `experiments/o026fe_barrier_and_twist.py` (~10 min). Nothing below is committed yet.*

---

## 88. Erratum to §79–§87, after Lane R's review (R18): §85.1 is O026 §147(b) + §124(a), Lane G's G3 at its boundary; (H) is a conjecture whose `n = 32` evidence is implied by the classification; "accidents stop" is a reading; signs, tags, field tags and attributions (2026-09-27; lane 05 with Lane R; `[X]` where marked)

*§79–§87 were committed without the gate. Nothing is deleted; a later statement wins. Field tags: `⟨any⟩` every field containing the
roots of unity used, `⟨0⟩` characteristic zero, `⟨r⟩` the prime field. Findings cited as R18.k are in `notes/lanes/LANE_R_REVIEW.md`.*

**88.1 §85 — attribution, characteristic, residue** `[X]` on the claims of novelty. As a statement §85.1 equals **O026 §147(a)
(`D = 2`) + §124(a)** (the rank-one lemma for a matrix of linear forms), which predate Lane G's G3; it is the member `|Ω| = m'+2` of
**G3_Ω** (Lane G, G35.1: more than `\binom{|Ω|}{m'} − \binom{|Ω|−2}{m'}` rank-`≤1` periodic sets inside any `Ω`, `|Ω| ≥ m'+2`, force carrier
`×` envelope) — not implied by G3 as stated, implied by G3's proof verbatim, since G2.1 holds for any label set. "`\mathrm{char}\,F > 2`"
is superfluous (only the *basis* statement of §85.2 needs `2` invertible). **The residue of step 0** (G35.5) is: (0-i) the
non-clique bad parameters of a line that is not rank one on any coordinate flat; (0-ii) a general carrier line with an arbitrary
horizon pencil. The sub-threshold clique layer is open and not needed for the budget (G1.2). **Every rank-one lemma concludes a
general carrier line, never the chain's lines** (G35.4): the periodic layer does not see the horizon pencil. Tag of §85.1: `[P]`
`⟨any⟩`. What §85.1 adds is the reading of the rows as polyphase components and that the hypothesis may be read at any rung (§72).

**88.2 §86 — (H) is a conjecture, and its evidence at `n = 32` is implied** `[X]` on the title. The title of §86 states (H) as a fact;
it is `[C]` `⟨0⟩`.
- `[P]` `⟨0⟩` (Lane R, R18.2(a); Lane A, A29.3): *if the phase span `V_S` of a certificate is spanned by polynomials with coefficients
  in `F_h` and `V_S ⊄ W'`, then `γ ∈ F_h`* — take `Q ∈ V_S ∩ F_h[y]`, `Q ∉ W'`; `γ = −Q(x)/(Q_0 + ζ^jQ_{m'})`. Free and pinned strata: `[P]`.
  **Period `M/2`: `[P]` on the whole shape** (Lane C's C26.2 and C31.1, checked in R20.2: `\mathrm{rank}\,𝐦_S = \mathrm{rank}\,𝐦_B^♭`, so the three
  base vectors are collinear on every certificate of the shape; the rank `3` that core §15 E4 reports `[T]` is a consequence).
  `fold: → core §15 E4's shapes; place: → none.`
- So where the shape classification is `[T]` the equalities of §86.5 could not have failed. It is `[T]` for `j = 3, 6` (core §15) and
  for `j = 4`, rung `5` (`o026fe` asserts `\mathrm{defect}_4 ≤ 7` or `\mathrm{defect}_2 ≤ 3` on every certificate there); **`j = 2` remains
  undecided.** `(n, M) = (32, 8)` is the singularity `m' = 1` and carries no evidence.
- **First test that is not implied:** a stratum of period `M' < M/2`, first at `(n, M) = (64, 8)`, `M' = 2`. Not run; the engine used
  here does not reach `n = 64`.
- §86.4: the grading `ℤ[ζ_n] = ⊕_rζ^rℤ[ζ_{2n/M}]` is a direct sum for every `M`; reading the summands as **eigenspaces** of the twist
  over `F_h` needs `μ_{M/2} ⊂ F_h`, i.e. **`M² \mid 4n`** (Lane C, C28). True at `(32, 4)`, `(32, 8)`; not at every prize parameter.
  When it fails `σ_k` permutes the summands (`r ↦ rk \bmod M/2`); §86.5's "`M/2` times as many equations" then reads "one family of
  equations per orbit of grades" (R19.7).
- §86.3: "at `M = 4`, `S` is a certificate iff `S` and `τS` both satisfy the half-fibre condition" holds with the **conjugate
  parameters** `(σγ, σζ^j)` for `τS` (R18.4); with the same `γ` it is (H).
- §86.2: "the lines with structure beyond the free stratum are the twist-stable ones" is `[T]` at `(32, 4)`, not parametric (R18.9).
- §86.5 "Consequence": for the **minors** the splitting by grade needs no (H) (a coarsening of 281-A, §69.5); what (H) adds is the
  splitting of the linear rows `R_q + γL_q = 0` (R18.12). §86.1: "the generators of all relations" are the `μ_2`-fibre sums only.
- §86.6: the norm `2^{|S|M/2}` is taken from `ℚ(ζ_n)`; "`γ` is a `\{2\}`-unit on the rotation strata" is `[P]` (core §15 E6, §58.1), the
  samples are `[M]`.
- Attribution of §86.1–86.2 in pieces: image §54.1, §54.3, §64.1; orthocentre §179.3, §183.6, §196; Lane G G9; Lane C (the twist
  over `𝔽_r`); core §15 E3. New in §86: `G_M = \mathrm{Gal}(K/F_h) =` the deck group on the deep-hole fibre, the grading, and (H).

**88.3 §83 — what the census shows** `[X]` on "accidents stop". **"Structural `=` identity in `ℤ[ζ]`" is now `[T]`, exact**: on all
`543512` certificates of rung `2` the minor is computed in `ℤ[ζ_{32}]`; `α = 0` on `543321` and `α ≠ 0` on `191` (`o026fe` (c)). Since the
census at `268435649` has `543321` certificates, **"the census at `268435649` is the characteristic-zero census" is `[T]`**. What is `[D]`
is the absence of accidents at larger primes: with `r ×` accidents `≈ 2.1·10^8` the law predicts `≈ 0.8` at `268435649`, so observing
none is not evidence of a stop, and the norm bound (`≤ 2^{320}`) is nowhere near that prime. `[P]` `⟨0⟩` (R18.15): **`α = −c²x^{m'}ζ^j\barα`
for every set**, by the mirror at `a = M = 2`; so `α ∈ 𝔓 ⟹ α ∈ \bar𝔓`, and `q² \mid N(α)` because `𝔓 ≠ \bar𝔓` (`q` splits completely); only
"exactly two of the sixteen primes" and `q² ∥ N(α)` are `[T]`.

**88.4 §82, §79.5 — a sign** `[X]` on the displays as general. `∏_tP_S(u_t) = (−1)^{|S|}∏_s(x − s^M)` and
`P_k = (−1)^{|S|}ω\,\overline{P_{|S|−k}}`; the displays of §82.2, §82.3, §82.1 and §79.5 are the case `|S|` even, which is every census quoted
(odd rungs). In §82.3 `ℓ` is the leading coefficient of `L_S`, not §80.3's signed length; "the resultant never zero" is `[T]`; the
modulus form uses the extra row and holds **on a certificate**.

**88.5 §80.1, §84.3 — the mirror closure at rung `M+1`** `[P]` `⟨0⟩` (Lane R, R18.6; checked here on `1800` random multisets, six
lines). `|S| = M(m'+1) − 2`. For `q ≤ M−2`: `R_{M−2−q} = c\,x^{m'}\overline{R_q}`, `L_{M−2−q} = c\,ζ^j\overline{L_q}`; the top phase is
self-paired, `R_{M−1} = c\,x^{m'−1}\overline{R_{M−1}}`; and **the extra row is the mirror of the top row**,
`(xR_{M−1},\ ζ^jP_{M−1+M(m'−1)}) = c\,(x^{m'}\overline{R_{M−1}},\ ζ^j\overline{L_{M−1}})`. Hence, if the `M` phase rows hold and `L_q ≠ 0` for
some `q ≤ M−2`, the phase law holds and the extra row follows: **in characteristic zero the divisibility of §80.1 is the
certificate**, outside the hidden stratum `L_q = R_q = 0` for all `q ≤ M−2` (at `M = 2` the dihedral one). Over `𝔽_q` the proof does
not transfer; whether the implication holds there is not decided (§78.1 saw it hold on its sample). This proves §78.1's observation and extends §84.2 above
rung `M`. `fold: → §75.1–§75.2 with conjugation in place of the reflection lift; place: → the real form, orthocentre §205.4.`

**88.6 §84 — attribution and hypothesis.** The mirror identities of §84.2 re-derive; their ingredients are banked and were not
cited: NS1003 §30(d), §35(c), §53 (self-inversive locators); image §75.1–§75.2 (the index permutation and the factor `x^{m'}/ζ^j`);
§60 (the twist condition); orthocentre §205.4, §206.2 (the real form). **Lane G's G28 item 4** states that all bad `γ` of a
mirror-invariant pencil (`ζ^j = x^{m'}`) are real up to one phase, from the closed forms of its two explicit families, with the
mechanism named ("the pencil is defined over the real form of the mirror"); G28.3's "the whole census" is `[T]` at `n' = 8, 16`.
**New in §84.3:** the phase law for every certificate without the classification, for every twist `j` (the factor `x^{m'}ζ^{−j}` of a
pencil that is not mirror-invariant), and at every level and rung. §87.2's half-angle form is likewise G28 item 4's
("sine of the sum" against "sum of the sines") and §58.1, extended to every certificate of the line.
Hypothesis to add: some read `L_q ≠ 0`. Tag `[P]` `⟨0⟩`.

**88.7 §87 — two parities on sets** `[X]` on §87.5's "not explained", for sets only. The hole is counted in neither `N_+` nor `N_−`,
so on a **set** `N_+ + N_− = |S| − 1 = 13` and the two have opposite parity: `N_−` even `⟹ T < 0 < 1`. That explains the empty class on
the `50687` certificates that are sets. On the `4623` **multiset** certificates (hole inside `T`) `N_+ + N_− = 12`, parity excludes
nothing, and `T > 1` with `N_−` even still does not occur (`o026fe` (e), with a tolerance; `T = 1` exactly on the stratum
`ω = −ζ^j`): **`[T]` and unexplained on the generic multisets.** The displays of §87.2 assume `D ≡ 2 \pmod 4` and `ζ^j = x^{m'}`; for `D` even
the general form is `γ = −2^{D−2}e^{i(Dψ − θ_j)/2}(i^DΠS + ΠC)/\cos(Δ/2)` (R18.8). Set versus multiset is nowhere stated in §79–§87; it
should be.

**88.8 §79.1, §81.3 — definitions.** The "word" is the generating function `Σ_ls_ly^{−l}` of the syndromes and
`c̃(y) = Σ_{t<M}c_{M−1−t}y^{−t}`; with these the two supports agree. Parametrically `x^{m'+1} = ζ^{en/4}` (`e` the odd exponent of the line).
§79.3's "quarter-turn" is exact in the coordinate `z/u`; §79.4's pole `z_0 = 0` holds the `6520` dihedral and `1461` pinned sets.

**88.9 Field tags** (R18.14). `⟨any⟩`: §79.1, §79.2, §79.6, §79.3–79.4 (the product form, with formal conjugation), §80.1 (certificate `⟹`
divisibility), §80.2, §80.4, §81.1–81.4, §82.2–82.3 (formulas), §82.5, §84.1, §85.1, the deck half of §86.2. `⟨0⟩`: §79.3 (reality),
§80.1 (converse), §80.3, §82.3 (modulus), §82.4, §83.1–83.2, §84.2–84.3, §86.1, §86.3, §86.4 (eigenspaces: under `M² \mid 4n`), §86.6, the twist half of §86.2, (H), §87.
`⟨r⟩`: every census. Further attributions: §80.4 `→` NS1003 §120; §82.5 `→` orthocentre §246.

No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 89. The barrier and the twist test: E4 is false over small fields, so its proof needs a characteristic-zero input; the Galois twist separates the census at `q_0` from the small-field extras, and the extras that pass are of sub-period shape; three cases of a certificate under the twist; rounds 5 and 6 of the lanes (2026-09-27; `[T]`/`[C]`/`[D]`; lane 05, with Lanes A, C, G, R)

*Harness: `experiments/o026fe_barrier_and_twist.py` (~10 min). Asked whether a proof in linear algebra or in the frequency domain is
possible, then to test before banking. Level-`4` lines `(32,16)`, holes `0,1,2`; "the census at `q_0`", `q_0 = 1179649`, stands for the
characteristic-zero census: at level `4` that identification is `[T]` by agreement at two primes (core §15 E6), exact arithmetic
having been done at rung `2` of the level-`2` line only; the barrier does not depend on it. `τ` is `s ↦ s^{17}`; `\mathrm{defect}_P(S)` the number of points of `S` outside full cosets of `μ_P`.*

**89.1 The barrier** `[T]` `⟨r⟩`. At `r = 97, 193, 257, 353, 449, 577` the census contains the census at `q_0` (no certificate missing)
and has extra certificates: `j = 3` rung `5`: `8, 0, 1, 2, 1, 1`; `j = 6` rung `5`: `5, 4, 0, 2, 0, 0`; `j = 4` rung `5`: `6, 2, 0, 0, 1, 0`;
`j = 6` rung `4` (`r = 97, 193, 257`): `322, 140, 25`. Every certificate at `q_0` has `\mathrm{defect}_4 ≤ 7` or `\mathrm{defect}_2 ≤ 3`; the
extras reach `\mathrm{defect}_2 = 14`, and **sets with no antipodal pair occur**: `3,4,10,15,21,22,23,24,25,28,29` with the holes (`j = 6`,
rung `5`, `r = 97`) and `3,4,5,6,7,9,12,14,15,26,27,29` with the holes (`j = 6`, rung `4`, `r = 193`). `𝔽_{193} ⊇ μ_{64} = μ_{2n}`; `𝔽_{97}` contains
`μ_n` only, which is all the line needs. At `M = 8`, rung `9`: no extra.
> **E4 is false over `𝔽_{97}` and over `𝔽_{193}`. No argument valid over every field containing `μ_{2n}` — in particular no argument of
> linear algebra or Fourier analysis over a field — proves E4.**
Predicted by Lane C (C3.7 `[D]`: "(Rank₂) cannot have a characteristic-free proof") and measured there at the same primes (C23.4);
C23.4's "every accident set is `μ_2`-periodic" is `[X]` by the set above (C28).

**89.2 What a proof may use** `[D]`. One input true in `ℤ[ζ]` and false in `𝔽_{97}`: the vanishing-sum principle (integer linear
algebra in the basis of the half-polygon), size (the norm gate), the mirror (proved: the phase law), the twist ((H), conjectured).
The deck invariance is `⟨any⟩` and cannot separate.

**89.3 The twist test** `[T]`. On the twist-stable lines every certificate of the census at `q_0` has its twist image a certificate
of the twisted line with the same `γ`, at every `r`. Of the extras the twist image is a certificate (always with the same `γ`) on
`22` of `322`, `3` of `140`, `1` of `25` (`j = 6`, rung `4`); `1` of `5`, then none (`j = 6`, rung `5`); `5` of `6`, `2` of `2`, `1` of `1`
(`j = 4`, rung `5`). The deck image is a certificate with the same `γ` on every extra. Over all six (line, rung) pairs and six
primes (scratch run): `1208` extras, `37` pass the twist, `1208` pass the deck test.
> **Every extra that passes has `\mathrm{defect}_2 ≤ 1` and its twist image is a deck rotation of it; no failing extra has that
> property.** No extra has a twist image that is a certificate with the same `γ` and is not a deck rotation of it.
The passing extras are sets of sub-period shape: accidents of the base one level down (C26.2, ungated: such a set is a
certificate over any field iff its base is). They do not contradict the shape statement of E4 over `𝔽_r`; the barrier is carried
by the other `1171`. The converse (every extra of that shape passes) is what the second sentence of the box says on these lines.
The statements of C25.3 and A29.6 quoted next are **ungated**.
Lane C (C25.3 `[P]`): the twist test is exactly membership of the minor ideal in the horizon prime; it is necessary for a
structural certificate, sufficient only below a mass threshold, and blind to accidents that live in the horizon field. Lane A
(A29.6): twist-closure is a filter for good reduction, not a proof of it.

**89.4 Three cases of a certificate under the twist** `[P]`/`[C]`/`[D]`. On a twist-stable line, in characteristic zero, the twist
image `τS` of a certificate is a certificate of the twisted line for `σγ`, by Galois alone; (H) is needed for the census (the same
`γ`), not for the structure of `S`. Three cases.
- *`τS` is a deck rotation of `S`* (at `M = 4`: the odd-indexed points of `S` come in antipodal pairs, e.g. every `S ⊂ μ_{n/2}`). The
  twist says nothing, (H) is automatic when everything lies in `F_h`, and E4 — the **shape** `G(z^{M/2})K`, `\deg K < M` — is a full
  statement. Open.
- *`τS` is not a deck rotation of `S` and has the same `γ`.* Then by §90.2 (two certificates of one `γ` differing in at most `a` points
  share their codeword) the points moved by the twist are silent whenever there are at most `a` of them, and the error support
  lies in `S ∩ τS` `[P]` `⟨any⟩`. This is a statement about padding; it does not give the shape of the support.
- *(H)* `[C]` `⟨0⟩`: the `γ` is the same. Its `n = 32` evidence is implied by the classification (§88.2).
**These three do not make E4**: the first case is E4 itself on the sets the twist fixes. Among the `1208` extras the premise of the
second case does not occur, so they are no evidence for it. The barrier forbids a field-free proof of E4; it says nothing about
which of its parts is field-free.

**89.5 Rounds 5 and 6 of the lanes** `[D]`, pointers only; the items are **ungated** unless Lane R's R18–R19 say otherwise, and live
in the lane files; the discussion and its outcome are in `notes/lanes/DISCUSSION_ROUND6_20260927.md`.
- *Lane A* (A28–A37): Lemma U — chord products from a deep hole factor uniquely (from the independence of the cyclotomic units at
  `2`-power conductor; R19: stands, `[P]` given that classical statement; false over every finite field, C31.2); Lemma M — the
  modulus of the locator is constant on each half of the deep-hole fibre iff the set is `μ_{M/2}`-periodic; (Ends) `[C]`,
  equivalent to E4; (H) is equivalent up to a sign to `\mathrm{Res}(L_S, z^M − x) ∈ F_h`; the crossing lemma (A35).
- *Lane C* (C24–C32): the assembly `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1); a set of sub-period shape is a certificate over any field iff its
  base is (C26.2, period `M/2`, rung `M`); the certificate variety is the pull-back of one determinantal variety of dimension `2M`
  (C29.1).
- *Lane G* (G34–G44): the census bound `\#\mathrm{Bad} ≤ r\binom{ν}{d}` on coordinate flats (G37); G3_Ω and the residue of step 0 (G35);
  the twist does not act on general lines over a finite field, the dihedral group does (G36); the fusion lemma (G41.1).
- *Lane R* (R18, R19): the review behind §88 and the gate on this section; the mirror closure.
- *Joint chain* (three lanes agree on the shape): object and finiteness `[P]`; the fold lemma `[P]` at period `M/2`, `[C]` beyond; no
  certificate without a periodic part `[C]` `⟨0⟩`, missing; step 0 and the accident budget `[C]`, missing; assembly `[P]`. Three
  different first lemmas were named and none was proved. Twist-and-intersect was rejected as a counting step: its dimension
  count needs `M²/2 ≥ (M−1)m'`, false at `(32, 4)`, true at `(64, 8)` and at the prize parameters.

No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**
