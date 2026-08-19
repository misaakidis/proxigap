# Part I proof chains — elegant, elementary, fundamental
**2026-08-19.** Design note for "Decoding Capacity of Smooth Domains", Part I (*The Capacity*:
any linear code, no domain structure). Register per the locked dictionary: **line** (not pencil),
challenges/censuses, syndrome length. Goal: every lemma one line of mathematics, every proof one
mechanism, the whole part ≈ 14 lemmas in five chains — nine already machine-checked in
`terminal-lean`. Novelty lives in the *statements* (the framing), not the mechanisms; adjacency
to [ABF26] Remark 4.2 and Lemma C.1 is cited where it exists.

---

## 0. The headline reframing that organizes all of Part I

> ### **Certification is a function, not a relation.** For a line over a linear code, a window `S` on which the pair does not jointly agree certifies **at most one** challenge (331-A1). So the assignment `S ↦ γ(S)` is a **partial function from windows to challenges**, and Part I is its bookkeeping: `ε_{\rm mca}` is the size of its **image**; a word's list lives in one **fibre**; the correlated windows are where it is **undefined** (they certify everything); the capacity is where a census of it crosses the reliability target.

One mechanism (subtract two agreements, divide by `γ - γ'`) turns both grand challenges into
counting questions about one partial function *before any domain structure exists*.

## 1. Chain A — quantization: the capacity is an integer

| # | statement | proof mechanism | status |
|---|---|---|---|
| A1 | distances are multiples of `1/n` | counting | trivial |
| A2 | the fractional clauses `Δ ≤ δ`, `\|S\| ≥ (1-δ)n` **equal** the grid clauses at `s = ⌈(1-δ)n⌉` | ceiling arithmetic | ✓ `relDist_le_iff`, `gridThreshold_le_iff`, `…Frac_eq` |
| A3 | every error `ε_x(𝒞, ·)` is a right-continuous step function with jumps only at grid points; hence `δ^*_x` is attained on the grid | A1 + A2 | to write (2 lines) |
| A4 | **the capacity profile is a finite vector** `(ε_x(s))_{s=0}^{n}`; for the two challenge quantities (`list`, `mca`) it is **monotone** (F1) and "determine `δ^*`" = locate its one threshold crossing; for `pg`/`ca` the capacity is defined as a supremum, with **no** crossing-uniqueness claimed (§11-F2) | A3 + Chain F | to write |

*Why fundamental*: it converts "determine the largest real `δ^*`" — ill-posed at the boundary —
into "name an integer", which is the form every later closed form takes. ([ABF26] Remark 4.2,
elevated from a remark to the organizing definition.)

## 2. Chain B — the certificate function

| # | statement | proof mechanism | status |
|---|---|---|---|
| B1 | two members of a line agreeing on `S` ⟹ the pair agrees on `S` | subtract; divide by `γ-γ'` (linearity of `𝒞`) | ✓ `pairAgreesOn_of_two_combos` |
| B2 | **(331-A1)** a non-correlated window certifies at most one challenge — `S ↦ γ(S)` is a partial function | B1, contrapositive | ✓ `badGamma_unique` |
| B3 | `ε_{\rm mca}·\|𝔽\|` = size of the image ≤ number of witness windows | choice + injectivity from B2 | ✓ `mcaBadCount_le_ncard_witness` |
| B4 | reparametrization: translating the line (`f_1 \mapsto f_1 - σf_2`) translates the certificate function (`γ \mapsto γ + σ`); scaling scales it | one-line algebra | to write |

*Why elementary*: everything is subtraction and one division. *Why fundamental*: B4 is what
later (Part II) makes "the list challenge maximizes over fibres" a theorem — sliding the word
slides the fibre.

## 3. Chain C — the filtration: three errors, two strata

| # | statement | proof mechanism | status |
|---|---|---|---|
| C1 | window matrix: `W_S = [R_S(f_1) \mid R_S(f_2)]` with `R_S` the syndrome on `S`; `S` certifies `γ` ⟺ `W_S\binom{1}{γ}=0` | definition | prose (Lean stays agreement-level by design) |
| C2 | rank `0` ⟺ pair agrees ⟺ **every** `γ` certified | linearity, both directions | ✓ `agreesOn_combo_of_pairAgreesOn` (+B1) |
| C3 | rank classification for lines: certified-count is `\|𝔽\|` / `≤1` / `0` at rank `0/1/2`; **strata born at the window's syndrome length**: rank `≤ \min(a(S),2)`, `a(S) = \|S\| - \dim 𝒞\|_S` | 2-column linear algebra | prose + B2 |
| C4 | **the dichotomy**: a line's close set is *everything* or *exactly* its Definition-4.3 bad set | C2 else vacuous mutual clause | ✓ `certifiedSet_dichotomy` |
| C5 | the hierarchy `ε_{\rm pg} ≤ ε_{\rm ca} ≤ ε_{\rm mca}` re-derived in one line each from the strata reading | C2–C4 | to write (named lemmas) |
| C6 | **general families**: for `ℓ`-spaces the certified set of a window is an **affine flat** of the challenge space (codim = rank); for degree-`ℓ` curves, an algebraic set of size `≤ ℓ` — B2 generalizes to "`≤ ℓ` per window" | linear algebra / polynomial roots | to write (4 lines) |

*Why fundamental*: C3 is the sentence "the strata are born rung by rung", which Part III's
answer-at-rung-2 instantiates; C6 is where every batching loss in the literature comes from.

## 4. Chain D — the collapse: two numbers, not three

| # | statement | proof mechanism | status |
|---|---|---|---|
| D1 | agreement is monotone; every certified challenge has a witness of size exactly `s` | restriction | ✓ `AgreesOn.mono`, `exists_witness_card_eq` |
| D2 | **pigeonhole**: no correlated window ⟹ `\#\{\text{close }γ\} ≤ \binom ns` | inject via B2 into size-`s` windows | ✓ `ncard_certifiedSet_le_choose` |
| D3 | **collapse**: `\binom ns < \|𝔽\|` ⟹ ("all close" ⟺ "common correlated window"), i.e. `ε_{\rm pg} = ε_{\rm ca}` with no loss | D2, counting | ✓ `certifiedSet_eq_univ_iff` |
| D4 | corollary: the crude unconditional CA bound `ε_{\rm ca} ≤ \binom ns/\|𝔽\|`; automatic whenever `\|𝔽\| ≥ 2^n` | D2 | ✓ (same lemma, read off) |

*Why elegant*: the entire proof is "there are fewer windows than challenges". *Why fundamental*:
in the cryptographic regime one of the paper's three notions is redundant — the hierarchy is a
dichotomy, and Part II/III only ever compute two numbers.

## 5. Chain E — the bridges: codewords vs windows, and the two censuses

| # | statement | proof mechanism | status |
|---|---|---|---|
| E1 | below `δ_{\min}`: two codewords agreeing on `\|S\| > n-d` are equal | distance | to write (2 lines) |
| E2 | ⟹ codeword ↦ agreement window is injective: **list size ≤ number of full-agreement windows** | E1 | to write (2 lines) |
| E3 | **the two censuses**: for a line, the close pairs `(γ, S)` split as rank-0 (the pair's joint list) ⊔ rank-1 (the certificate function's graph); *any* soundness-style union bound is the sum of the two censuses | C3 | to write (prose + 3 lines) |

*Why fundamental*: E3 is the abstract form of "the two grand challenges are the two additive
terms of one soundness error" ([ABF26] Lemma 6.8) — stated *before* protocols exist, so Part III
can quote it rather than re-derive it.

## 6. Chain F — resolution shape: two adjacent integers

| # | statement | proof mechanism | status |
|---|---|---|---|
| F1 | attack at `s` propagates to all `s' ≤ s` | a witness stays a witness | ✓ `mcaBadSet_antitone`, `exceeds_…_of_le` |
| F2 | safety at `s` propagates to all `s' ≥ s` | contrapositive of F1 | to write (1 line) |
| F3 | **resolution ⟺ two adjacent grid points**: `δ^*_x = j/n` ⟺ (safety at `s = n-j`) ∧ (attack at `s = n-j-1`)…, i.e. the whole two-sided challenge is exactly two entries of A4's finite vector | A3 + F1 + F2 | to write (3 lines) |

## 7. Presentation order and the closing theorem of Part I

Order: **A → B → C → D → E → F** (quantize; the function; the strata; the collapse; the
bridges; the shape). Each chain ends in a displayed sentence; the part ends in one theorem that
hands off to Part II:

> ### **Theorem (census form of the challenges).** For any linear code, threshold `s` with `\binom ns < \|𝔽\|`, and any line: `\;ε_{\rm pg} = ε_{\rm ca} ≤ ε_{\rm mca}`, and `\;ε_{\rm mca}\|𝔽\|\;` is the image size of the certificate function; every word's list at `δ < δ_{\min}` lies in one fibre plus the correlated stratum. **Both grand challenges ask for the location of one threshold crossing of censuses of one partial function** — and computing those censuses is what a domain's structure is *for* (Part II).

## 8. The Lean delta (to make Part I 100 % machine-checked)

Already checked: A2, B1–B3, C2, C4, D1–D4, F1 (eleven statements). To add — all small:
`A3/A4` (step-function + profile, ~20 lines), `B4` (translation equivariance, ~10),
`C5` (named hierarchy lemmas, ~15), `C6` (affine-flat lemma, ~25), `E1/E2` (list-window bridge,
~20), `E3` (census split, ~20), `F2/F3` (resolution shape, ~15). Estimated total ≈ 125 lines on
the existing base; no new imports.

## Fences

Every mechanism here is elementary and most are folklore-adjacent; the contribution claimed for
Part I is the *organization* (the certificate function; strata-born-by-rung; the collapse;
census form) and the machine-checking, not the difficulty. C1/C3 are presented in prose with the
Lean deliberately staying at agreement level (no quotient construction — `Basic.lean`'s design
note). E3's protocol reading is deferred to Part III. Nothing in Part I touches the open
universal halves. **The prize is not proved.**

---

## 9. Revision (same day): terminology verdicts, radius/orbit/vector, and the intuition audit

### Are "image" and "certificate function" conventional?

**"Image"** — fully conventional (image of a map); keep. **"Certificate"** — conventional in
complexity theory (witness/certificate for NP), and [ABF26] itself speaks of witnessing sets, so
the morphemes are established; the compound is a light coinage. Verdict: call it the
**certificate map** (map > function in math idiom), introduce it with its coordinate alias —
the **syndrome-ratio map**, `\;γ(S) = -R_S(f_1)/R_S(f_2)\;` — so the coding register has it under
a fully conventional name, and note "witness map" as the synonym. Its domain gets the classical
name: the **rank-`≤1` determinantal locus** of the syndrome matrix (determinantal varieties are
textbook algebraic geometry; at `a = 2` the one determinant is the Wronskian condition).

### Other term improvements (sweep)

| draft term | verdict |
|---|---|
| window (the set `S`) | → **agreement set** ([ABF26]'s own concept); "window" only informally |
| window matrix | → **syndrome matrix** `W_S` (fully conventional morphemes) |
| close set / `certifiedSet` | avoid "close set" (collides with *closed set* in print and speech) → **the set of close challenges** (pg's object), **bad-challenge set** (mca's, the paper's own "bad" language) |
| census | keep in prose, sparingly; theorem names say **counting form** |
| grain (Part II) | → **orbit size** / index of the stabilizer — see below |
| dichotomy | keep — [ABF26] literally says "dichotomic gap" |
| capacity profile | keep — sits naturally beside the conventional *distance/weight distribution* (see below) |

### `δ`: vector, radius, orbit

* **Radius — yes, everywhere.** `δ` *is* a relative decoding radius (unique-decoding radius,
  Johnson radius, list-decoding radius are all standard). The grid points are the **admissible
  radii** `j/n`; the capacity is *the largest safe radius*. Use "radius" as `δ`'s standing noun.
* **Vector — yes, with a conventional anchor.** A4's profile `(ε_x(s))_{s=0}^n` is a finite
  vector indexed by admissible radii — the exact analogue of a code's **weight distribution**
  (also a finite vector indexed by a radius-like integer). State the analogy once: *the capacity
  profile is to the challenges what the weight distribution is to the code*; both are censuses
  indexed by radius, and Part II computes one from the other on smooth domains.
* **Orbit — yes, but not for `δ`.** "Orbit" is group-action vocabulary; attaching it to the
  radius would confuse. Its correct home is the **image of the certificate map** (Part II): the
  torsion action makes the image a union of **orbits**, and the counting form is
  `\;\#\text{bad} = ε + (\text{orbit size}) × (\text{number of orbits})\;` — this is where the
  corpus word "grain" retires in favour of the conventional *orbit size*. Part I seeds it with
  B4 (equivariance under translation/scaling); the torsion equivariance arrives with the domain.

### Does the chain carry all intuition? (audit)

Three intuitions were **not yet carried**; each gets an elementary carrier, added now:

| # | added item | intuition carried | mechanism |
|---|---|---|---|
| **C3′** | the certificate map lives on the **rank-`≤1` determinantal locus** of the syndrome matrix (the `2×2` minors — *one fewer* vanishing condition than the rank-`0` (list) stratum); precisely, its domain is that locus **minus** rank `0` (undefined there: everything certified) **and minus** the direction-degenerate stratum `R_S(f_2) = 0 ≠ R_S(f_1)` (empty there: nothing certified — the local form of `mcaBadSet_eq_empty_of_right_mem`); each **fibre** is cut by exactly *one more* linear condition (`γ` fixed) | **"MCA sits one level below list"**, stated generically: family = one condition fewer, fibre = one condition more | determinantal locus; linear algebra |
| **C3″** (remark) | at `a(S) = 0` every agreement set has full restriction (`𝒞\|_S = 𝔽^S`): all strata collapse to rank `0`, the certificate map is nowhere defined, every notion trivializes | **the horizon** (rung 0), generically | dimension count |
| **C6′** (remark) | interleaving `𝒞^{≡m}` = the `m`-column syndrome matrix: the `m`-interleaved list is its rank-`0` counting form; strata born at `\min(a, m)` | **the T5 shape**, and why batching/interleaving losses are column counts | same linear algebra |

With these, the audit closes:

| intuition (domain-free) | carrier |
|---|---|
| one map, three functionals | B + E3 |
| MCA one level below list | **C3′** |
| strata born by rung; horizon | C3 + **C3″** |
| dichotomy; collapse; two numbers | C4; D |
| answers-coincide seed (fibre vs image) | B4 + E |
| batching and interleaving losses | C6 + **C6′** |
| two-sided = two adjacent integers | F3 |
| profile ↔ weight distribution | A4 remark |

**Deliberately not carried** (they *need* the domain, and belong to Part II): torsion orbits of
the image, the tree and cell-closure, the ternary counting form, the `(4/3)^{n/4}` collapse, the
carry, the peeling recursion. Part I carries every domain-free intuition of the corpus; the
boundary is exactly "does the statement mention `μ_n`".

## Fences (§9)

The determinantal-locus description (C3′) is definitional dressing on C1–C3, not new content —
its value is that it names the "one level below" intuition inside classical vocabulary. The
codimension readings ("one condition fewer/more") are exact as statements about defining
equations, and are **not** claims that the conditions are independent (that is precisely what
the domain structure settles in Part II). All added items keep the one-mechanism rule.
**The prize is not proved.**

---

## 10. The audit: sufficient, necessary, non-vacuous?

Verdicts first: **sufficient after four small additions** (found by this audit, added below);
**necessary**, with two items justified by downstream use and the collapse's hypothesis proved
sharp by an explicit `2×2` example; **non-vacuous**, with every census object realized in a
one-line example and every inequality evaluated at the prize numbers (method 24: check bounds
against the known extremal before believing them).

### Sufficiency — four gaps found, four elementary items added

| # | new item | why the chain was insufficient without it |
|---|---|---|
| **A4′** | *existence clause*: the capacity `δ^*_x` exists iff the profile starts under the target, `ε_x(𝒞, 0) ≤ ε^*` — at radius `0` a line has at most one bad challenge (`\|S\| = n` and B2), so `ε_x(𝒞,0) ≤ 1/\|𝔽\|`, and existence ⟺ `\|𝔽\| ≥ 1/ε^*` | [ABF26] says "assuming `\|𝔽\|` is large enough that `δ^*` exists"; the chain must *prove* the proviso, not inherit it |
| **D5** | *the `ε`-level packaging*: define `ε_{\rm pg}(𝒞,δ) = \max\{p(L) : L\text{ not }δ\text{-close}\}`, `ε_{\rm ca} = \max\{p(L) : L\text{ has no common agreement set}\}`; D3 says the two classes of lines coincide, hence the maxima are **equal** | D3 is a statement about configurations; the closing theorem asserts an identity of *error quantities* — two lines given D3, but they must exist |
| **E0** | `δ_{\min}(𝒞^{≡m}) = δ_{\min}(𝒞)` (a position errs if any row errs; the diagonal embedding realizes the minimum) | E1/E2's list–window bridge must apply to the *interleaved* challenge (T5's object), not only `m = 1` |
| **S1** | *sanity row*: Table 1's trivial entries reproduced from the chain — `ε_{\rm mca}(𝒞, 0) ≤ 1/\|𝔽\|` (B2 at `S = [n]`), and monotonicity of the profile (F1) | the definitions must *bite*: recovering the literature's known rows is the cheapest proof the formalization is the right one |

With A4′/D5/E0/S1 the chain proves the closing census theorem in full and covers every Part
II/III quotation (checked item by item: Part II uses A2, B, C, D, E3; Part III uses E0–E3, F,
D3-instantiated).

### Necessity — no dead weight, two external justifications, one sharp hypothesis

* Every item is used downstream except two, whose necessity is external and declared: **B4**
  (equivariance seed — used by Part II's sliding-fibre argument, not by Part I itself) and
  **C5** (the hierarchy one-liners — needed for faithfulness to [ABF26] *outside* the collapse
  regime, i.e. small fields, where the three notions genuinely differ).
* **The collapse's hypothesis is sharp.** Take `n = 2`, `𝔽 = 𝔽_2`, `𝒞 = \{0\}`, `s = 1`,
  `f_1 = (1,0)`, `f_2 = (1,1)`. The two members `(1,0)` and `(0,1)` are each close (on `\{2\}`
  and `\{1\}`), so the pg conclusion holds with `p(L) = 1`; but `f_2 = (1,1)` agrees with `0`
  nowhere, so **no common agreement set exists** — the ca conclusion fails. Here
  `\binom ns = \binom21 = 2 = \|𝔽\|`: the pigeonhole hypothesis fails *by equality*, and so does
  the collapse. Moreover the certificate map is a **bijection** here (`\{2\} \mapsto 0`,
  `\{1\} \mapsto 1`): D2's injection is *saturated*, so the bound `\#\text{close} ≤ \binom ns` is
  tight. One `2×2` example proves the hypothesis necessary and the pigeonhole sharp.

### Non-vacuity — every object realized, every bound priced

| object / bound | realization or price |
|---|---|
| rank-`1` window, nonempty bad set | `𝒞 = \{0\} ⊂ 𝔽^2`, `f_1 = (1,0)`, `f_2 = (0,1)`, `s = 1`: the set `\{2\}` certifies exactly `γ = 0`; `\mathrm{mcaBadSet} = \{0\}` |
| rank-`2` window (certifies nothing) | same data, `S = \{1,2\}`: syndrome matrix `= I_2` |
| horizon `a(S) = 0` (C3″) | `𝒞 = 𝔽^n`: every notion trivializes, as stated |
| dichotomy's first branch | any `f_1, f_2 ∈ 𝒞` |
| E2's boundary `δ < δ_{\min}` | the challenges live at `126/256 < δ_{\min} = 1/2` — the bridge applies **at the answer point**, with two grid points to spare |
| D4's crude CA bound at the prize | `\binom{256}{130}/p = 2^{-3.4}` — nonempty (`< 1`) but `≈ 124` bits above the conjectured truth; **flagged as crude-but-nonvacuous, content = the collapse** (the 338-C lesson: state the price, or the bound is decoration) |
| D3 at the prize | hypothesis holds at *every* radius (`2^{251.67} < p`), so the collapse is a theorem about the instance, not about a corner of it |

### The one-sentence audit result

> The chain **plus A4′/D5/E0/S1** proves exactly the closing census theorem, quotes forward
> without gaps, contains no removable item, has its one counting hypothesis proved sharp by a
> `2×2` example that also saturates the pigeonhole, and realizes every object it counts in
> examples small enough to check by eye — elementary and fundamental, with the vacuity
> discipline of method 24 applied to every inequality.

## Fences (§10)

Sufficiency is audited against the *declared* scope (the census theorem + Part II/III
quotations), not against the prize; the universal halves are untouched. The `2×2` example
separates the *conclusions* of pg and ca on one line at `\binom ns = \|𝔽\|`; it is not a
separation of the error thresholds for RS codes at large fields (there the collapse holds).
D4's 124-bit gap is the price of generality, stated so nobody mistakes the crude bound for the
conjectured value. **The prize is not proved.**

---

## 11. Review round (requested): the design reviewed as the Lean was

Line-by-line re-read of chains A–F, §9, §10, each claim re-derived. Two real findings (fixed in
place above), one relaxation, one free strengthening, four nits; and the items that were
*re-verified and stand*.

### Findings

* **F1 (fixed in C3′).** "The certificate map's domain is the rank-`≤1` locus" overstated: that
  locus also contains rank `0` (map undefined — everything certified) and the
  direction-degenerate stratum `R_S(f_2) = 0 ≠ R_S(f_1)`, where **nothing** is certified — the
  member `f_1 + γf_2` has syndrome `R_S(f_1) ≠ 0` for every `γ`. The domain is the rank-exactly-`1`
  stratum with nonvanishing direction syndrome. The degenerate stratum is not a nuisance: it is
  the *local* form of the machine-checked `mcaBadSet_eq_empty_of_right_mem` (`f_2 ∈ 𝒞` makes it
  global), and the paper should say so.
* **F2 (fixed in A4).** "Locate one crossing of a finite *monotone* sequence" was claimed for
  all four `ε_x`; monotonicity in the radius is *proved* only for the two challenge quantities
  (`list`, `mca`, via F1's antitone censuses). For `pg`/`ca` the violating class *shrinks* as
  `δ` grows while `p(L)` *grows* — max of a growing quantity over a shrinking class, not
  obviously monotone. The paper defines `δ^*_{\rm pg/ca}` as suprema (well-defined regardless)
  and claims the crossing picture only where it is proved. Note the challenges themselves are
  exactly the two monotone cases, so nothing prize-facing is weakened.
* **F3 (relaxation).** The span remark ("the line is `(S,δ)`-close iff both `f_1, f_2` are")
  needs only **two distinct members**, i.e. `|𝔽| ≥ 2` — always true. `THE_FILTRATION.md`'s
  "`|𝔽| ≥ 3`" fence was overcautious; weaken when quoting.
* **F4 (free strengthening of E2).** Below `δ_{\min}` the codeword↦window map stays injective
  after *shrinking to size exactly `s`* — two codewords agreeing on any `s > n-d` positions are
  equal — so `\;\text{list} ≤ \binom ns\;` directly, aligning E with D's counting target. At the
  prize `s = 130 > 128 = n-d`: applies at the answer point.
* **Nits** (to carry into drafting): D5's maxima need the convention `\max ∅ = 0`; A4′'s
  "existence ⟺ `|𝔽| ≥ 1/ε^*`" needs `𝒞` proper (a non-codeword direction realizes
  `ε_{\rm mca}(0) = 1/|𝔽|` exactly); the syndrome-*ratio* alias is a ratio of *proportional*
  vectors — well-defined precisely on the corrected domain; B4's scaling is by `1/c`
  (direction bookkeeping).

### Re-verified and standing

A3's right-continuity (the threshold `⌈(1-δ)n⌉` is constant on `[j/n, (j+1)/n)`); C3's rank-`1`
row correctly says `≤ 1` (the degenerate stratum is the `0` case — consistent with F1); the
`2×2` sharpness example re-checked coordinate-wise (members `(1,0)`, `(0,1)`; certificate map
`\{2\}\mapsto 0`, `\{1\}\mapsto 1`, a bijection; pg holds, ca fails, pigeonhole saturated); the
closing theorem's "fibre + correlated stratum" split (each close codeword's window either
certifies the word's own `σ` or is correlated; injectivity from E1 regardless of stratum); E0's
interleaved distance (union-of-supports ≥ `d`, diagonal attains); the eleven machine-checked
statements of §8, recounted.

### Verdict

The chain survives its own audit with two wording-level corrections, no structural change, and
one free strengthening; the sufficiency/necessity/non-vacuity verdicts of §10 are unaffected
(the census theorem never used C3′'s overstated form, and the challenge capacities were always
the monotone ones).

## Fences (§11)

This review is of the *design note*, not of drafted prose; the fixes are applied to the tables
above so no stale form survives in this document. `THE_FILTRATION.md`'s overcautious fence is
noted here, not edited there (it errs in the safe direction). **The prize is not proved.**

---

## 12. Addendum from the joint round (see PAPER_PART2_CHAINS §12)

Chain B gains **B5 (functoriality)**: a code automorphism `σ` (permutation with `𝒞∘σ = 𝒞`)
transports agreements, witnesses, and the certificate map (`\cert_{f∘σ}(S) = \cert_f(σ(S))`);
with the extended reparametrization lemma (scaling of `f_1` included), the **eigenwords
remark** follows: automorphisms scaling both words make the certificate map equivariant of
weight `λ_1/λ_2`. This is the domain-free ancestor of the smooth-domain equivariance (H2) and
is now in the drafted LaTeX (`lem:functorial`, `rem:eigenwords`). Also applied there: the
census theorem's item-(3) wording, the MDS hinge sentence, and the genericity hedge.
