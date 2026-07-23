# Concurrent-work read-through: Jo, ePrint 2026/1432 — "Reed–Solomon Mutual Correlated Agreement Beyond the Johnson Radius"

*2026-07-23, Track-A depth agent (FRI; owns the FRI-soundness comparison context — union audit +
descent negative). Charge: deep-read the closest concurrent work (2026/1432, "Jo"), extract what we
can learn, and produce the paper's positioning paragraph. **Provenance ceiling reached: VERBATIM
ABSTRACT** — the full PDF is Cloudflare-blocked (403) with no Wayback snapshot (paper is 7 days
old, received 2026-07-13), not on arXiv, not on DBLP, Semantic Scholar rate-limited; the abstract
was obtained verbatim twice (eprint HTML + IACR news 29008), consistent. Everything below is tagged
`[VERIFIED-ABSTRACT]` (from the verbatim abstract) or `[INFERENCE]` / `[DERIV]` (my reasoning on top
of it); the PROOF ENGINE is only partially named in the abstract, so all technique-transfer verdicts
are abstract-scoped and flagged. Companions: `descent_e2_dial_attempt.md`, `multiround_union_
soundness_audit.md`, `cluster_count_covered_cells_degree_stratified.md`, `audit_norm_per_rung_
PROMOTED.md` §4, `it_lens_for_fri_starks.md` §4. No file modified; no commit.*

---

## 0. Verdict, front-loaded

> **What it proves (one line):** For RS codes on *arbitrary* evaluation sets `L ⊆ 𝔽_q` (`n = rK`),
> at error budget `E = ⌊n−√(n(K−1))⌋ + h` (Johnson plus a **fixed** integer `h` steps), every
> affine line has `O_{r,h}(K^6)` bad MCA parameters, so `ε_mca(C,E) = O_{r,h}(K^6/q)` —
> **unconditional, deterministic, first past the exact Johnson boundary, but only `O(1/n)` past it in
> relative radius.** `[VERIFIED-ABSTRACT]`
>
> **Relation to us (one line):** Complementary on two orthogonal axes — *object* (Jo bounds the MCA
> bad-parameter COUNT for every line directly; we bound the worst-case LIST SIZE `Λ_max=Λ₀` and get
> unconditional `ε_mca` only for the scalar/near-cw/low-degree sectors) and *radius* (Jo `O(1/n)`;
> we a **constant-width strip** `(γ*, γ_J)` on smooth `μ_n`). **Neither subsumes the other.**
>
> **Technique transfer (one line):** *To our strip* — **no evidence it widens**: the abstract scopes
> the bound to "any FIXED number of integer steps beyond Johnson," with the `O_{r,h}` constant
> carrying the `h`-dependence, so the method is inherently a bounded-steps (`O(1/n)`) result; widening
> `h → Θ(n)` is exactly the barrier, unaddressed. *To self-averaging* — **most relevant, and
> genuinely informative**: Jo's theorem applies to the high-degree fold line too, so it **proves,
> unconditionally at the boundary, exactly the object our self-averaging gate conjectures across the
> strip** — confirming the object is tractable and re-casting our open problem as precisely "widen a
> Johnson-`+O(1/n)` bound to constant width." The bad-parameter-count engine is the top candidate
> tool, **but I cannot judge its extensibility without the proof (PDF blocked)**. `[INFERENCE, abstract-scoped]`
>
> **Sharpest thing we learn:** Jo's `O(1/n)`-past-Johnson bound holds for **arbitrary evaluation
> sets** — i.e. a *non-arithmetic* method reaches exactly `O(1/n)` past Johnson. That is the
> quantitative confirmation of our `it_lens` thesis: general (evaluation-set-agnostic) methods stall
> a hair past Johnson; the **constant-width** strip is precisely what the smooth-`μ_n` **arithmetic**
> (norm rigidity) buys beyond what any general-`L` method can. Jo marks the general-method boundary;
> our strip is the arithmetic surplus above it. `[DERIV, our it_lens §4 + abstract]`

---

## 1. Provenance (STEP 1, honest)

| route | result |
|---|---|
| eprint HTML abstract (2026/1432) | **verbatim abstract obtained** (twice, consistent) `[VERIFIED-ABSTRACT]` |
| IACR news item 29008 (16 Jul 2026) | corroborates title/author/abstract |
| eprint PDF (`.../1432.pdf`) | **Cloudflare 403** ("Just a moment…"), both curl+WebFetch |
| Wayback (`archive.org/wayback`) of PDF and HTML | **no snapshot** (paper 7 days old) |
| arXiv (`export.arxiv.org` title search "Mutual Correlated Agreement") | **not present** |
| DBLP | **0 hits** |
| Semantic Scholar API | **429 rate-limited** (both attempts) |
| author (Sunghyeon Jo, Georgia Tech, `sjo65@gatech.edu`); Google Scholar | homepage/preprint not located; no open PDF |

**Ceiling: verbatim abstract.** The main theorem statement, the exact error-budget definition, the
`O(K^6)` count, the MDS-endpoint claim, and the concrete `𝔽_Q<2^{256}` application are all in the
abstract and are `[VERIFIED-ABSTRACT]`. The **proof engine** (how the `O(K^6)` count is obtained) is
**not** fully in the abstract → every technique-transfer judgment below is `[INFERENCE]`, flagged.

---

## 2. What it proves, precisely (STEP 2) `[VERIFIED-ABSTRACT]`

**Object.** MCA (mutual correlated agreement) *bad-parameter count* for affine lines: for a line of
received words `{u_0 + γ u_1 : γ ∈ 𝔽_q}`, a parameter `γ` is *bad* if `u_0 + γ u_1` agrees with some
codeword on `≥ n−E` coordinates while the line admits **no common codeword explanation** on those
coordinates. `ε_mca(C,E) =` fraction of bad `γ`. **This is the soundness object of MCA-based proof
systems (WHIR/FRI-line), and exactly the `ε_mca` in our `LineDecoding` bridge / `cluster_count…`.**

**Main theorem (verbatim).** Fix `r ≥ 2`, `h ≥ 1`. For every sufficiently large `K`, any `L ⊆ 𝔽_q`
with `n = rK`, `C = RS_{<K}(𝔽_q, L)`: at `E = ⌊n−√(n(K−1))⌋ + h`, **every affine line has at most
`O_{r,h}(K^6)` bad parameters; hence `ε_mca(C,E) = O_{r,h}(K^6/q)`.**

- **Radius:** `⌊n−√(n(K−1))⌋` is the **Johnson** error budget; `+h` is `h` **integer** steps past it.
  "in relative-radius units, the gain is `O(1/n)`." → a **narrow `O(1/n)` band** above Johnson, for
  *fixed* `h`. **NOT a constant-width strip.**
- **Field/domain:** **arbitrary** prescribed evaluation set `L` (general, not necessarily smooth
  `μ_n`), over "sufficiently large fields." The smooth-domain statements are *applications* (below).
- **Conjecture assumed:** **none** — deterministic/unconditional. "existing deterministic bounds apply
  only at integer budgets **strictly below** the exact Johnson boundary"; this is the first *at/past*
  the exact boundary. Framed against the **"Grand MCA Challenge."**

**Second result — MDS/endpoint, sharper.** "a MCA upper bound for MDS codes from **a sharp lower
bound on the number of rejected local membership tests**"; the endpoint bound is **exact whenever at
most `K+1` agreements are required.** Yields **exact `2^{−128}` thresholds for four explicit
smooth-domain codes of length 64** ("largest safe integer budget … next one is unsafe"), and a
single **prime field `𝔽_Q`, `Q < 2^{256}`**, supporting smooth domains at rates `1/2,1/4,1/8,1/16`;
with **`K = 2^{18}`**, the first post-Johnson budget has `ε_mca < 2^{−128}` at all four rates (second
budget too at `1/8`).

**Technique (partial, abstract-level).** The MDS/endpoint engine is named: *a sharp lower bound on
the number of **rejected local membership tests*** (a counting argument on how many local RS-membership
checks a bad line must fail). The `O(K^6)`-bad-parameter engine for general lines is **not named in
the abstract**; the `K^6` shape strongly *suggests* an **algebraic-degree / intersection count** of
the "bad-parameter variety" in `γ` (a resultant/Bézout-type bound), but that is `[INFERENCE]`, not
`[VERIFIED]` — the PDF is needed to confirm.

---

## 3. The high-value comparison (STEP 3)

### 3.1 Relation to our covered-strip result — object × radius `[DERIV on VERIFIED-ABSTRACT]`

| axis | **Jo 2026/1432** | **Ours (norm-per-rung + degree-stratified cluster)** |
|---|---|---|
| **object** | `ε_mca` bad-parameter **count**, directly, for **every** affine line | worst-case **list size** `Λ_max = Λ₀` (rigidity); `ε_mca` unconditional **only** for scalar/near-cw/low-degree (`d₂≲0.8t`) generator lines (`cluster…§6`, Lean bridge) |
| **radius** | Johnson `+ h` steps `= O(1/n)` relative (narrow band) | **constant-width strip** `(γ*, γ_J)`, `γ*=(1+log₂n)/(2log₂p)`, macroscopically past Johnson |
| **domain** | **arbitrary** `L ⊆ 𝔽_q`, large field | **smooth 2-power `μ_n`** over prime `𝔽_p` (uses the multiplicative arithmetic) |
| **conditionality** | **unconditional** for all lines | unconditional for the three covered sectors; **high-degree fold line = OPEN** (self-averaging) across the strip |
| **concrete target** | `𝔽_Q<2^{256}`, `K=2^{18}`, `ε_mca<2^{−128}` at rates ½..1/16 (first budget) | prize-box strip `K=2^{41}`, `p~2^{200}`, list margins **81–84 bits** (`audit…§4`); `ε_mca` covered-sector `<2^{−128}` at `δ*=0.418` (`cluster…§6`) |

**Does Jo subsume any piece of ours? No.**
- Our **constant-width** list-rigidity and covered-sector `ε_mca` are strictly wider in radius than
  Jo's `O(1/n)`; Jo cannot reach a constant band (§3.2). Not subsumed.
- Jo's **universal-line `ε_mca` at the boundary** is something we do **not** have unconditionally at
  our radius for the high-degree fold line — so Jo is not subsumed by us either.
- **The one place they touch:** the **high-degree fold line's `ε_mca`**. We leave it open across the
  strip (self-averaging); Jo **proves it unconditionally at Johnson`+O(1/n)`**. Neither dominates —
  different radius. This is the load-bearing comparison for §3.2.

### 3.2 Does the technique transfer? `[INFERENCE, abstract-scoped — flagged]`

**(a) Widen `O(1/n)` → constant-width band? No evidence; the `h`-dependence is the barrier.** The
abstract is explicit: the bound is `O_{r,h}(K^6)` for **fixed** `h`, "any **fixed** number of integer
steps," gain `O(1/n)`. The constant hides the `h`-dependence; to reach a constant *relative* width
one needs `h = Θ(n)`, and there is **no statement** that the `O_{r,h}` constant stays polynomial as
`h` grows. Under the `[INFERENCE]` that the `K^6` count is an algebraic-degree bound on the
bad-parameter locus, the degree would blow up with `h` (deeper past Johnson ⟹ higher-degree
constraint on `γ`), which is *why* it stops at `O(1/n)`. **So, at abstract level, the method does not
bear on our constant-width strip; widening it is the same barrier we face — now visible as the
`h`-scaling of `O_{r,h}(K^6)`.** (Confirm/refute on a full read.)

**(b) Does it bear on self-averaging (the high-degree fold line)? YES — most informatively.** Jo's
main theorem quantifies over **every** affine line, including the high-degree fold line
`{r_e + γ r_o}` with `deg r_o ≈ n/2` (my `descent_e2_dial_attempt.md` object). At Johnson`+O(1/n)` it
gives that line's `ε_mca = O(K^6/q)` **unconditionally**. That is **precisely the object our
self-averaging conjecture asserts across the strip.** Two consequences:
- **The object is not intrinsically un-provable.** My descent note showed the fold line evades both
  `[THM]` escape sectors (high in degree AND weight); Jo shows that, at the boundary, its `ε_mca` is
  nonetheless deterministically bounded. So self-averaging is **true at the boundary** — our open
  problem is *exactly* "does it persist to constant width," now sharply framed as widening Jo's
  `O_{r,h}(K^6)` in `h`. This **sharpens** (does not close) our gate.
- **The engine is the top borrow candidate.** If (on a full read) the `O(K^6)` count is an
  algebraic-degree bound on the bad-parameter variety, it may combine with our **norm rigidity** (which
  is *also* an algebraic-degree/valuation statement on `μ_n`) to push past `O(1/n)` on the structured
  domain — the natural synthesis is "Jo's per-line bad-parameter degree bound × our `μ_n`-arithmetic
  rigidity." **This is a concrete follow-up, gated on reading the PDF.** `[INFERENCE — do not cite as result]`

### 3.3 Borrow / threat / narrowing `[DERIV]`

- **Borrow:** (i) the bad-parameter-count framing as the *direct* `ε_mca` object (cleaner than routing
  through `N̄` + `L̄` in our bridge); (ii) the **MDS endpoint via rejected-local-membership-test
  counting** — a benchmark technique for our field-design/security-bits pricing (`security_bits_
  ledger.md`), and its **exact `2^{−128}` length-64 thresholds** are a direct check target for our
  covered-strip pricing; (iii) the `𝔽_Q<2^{256}`, `K=2^{18}` Grand-MCA-Challenge instantiation — a
  concurrent point in the **same prize box** to cite and compare (ours: `K=2^{41}`, list object, strip).
- **Threat / narrowing:** Jo **owns the "first unconditional MCA strictly past the exact Johnson
  boundary" headline.** Our abstract must therefore **not** claim first-past-Johnson-MCA; it must claim
  the two things Jo does not: (a) **worst-case list-size rigidity** (`Λ_max=Λ₀`) across a
  **constant-width** strip, and (b) unconditional `ε_mca` for the **structured (scalar/near-cw/low-deg)
  generator sectors** across that strip — both on the smooth `μ_n` arithmetic Jo's general-`L` method
  does not use. This is the differentiation the paper-readiness sweep flagged; **confirmed at abstract
  level**. No new narrowing beyond what we recorded.

---

## 4. Positioning paragraph (STEP 4 — for the paper)

> Concurrent and independent work of Jo ("Reed–Solomon Mutual Correlated Agreement Beyond the Johnson
> Radius," ePrint 2026/1432) gives the first **deterministic, unconditional** MCA bound strictly past
> the exact Johnson boundary: for Reed–Solomon codes on *arbitrary* evaluation sets `L ⊆ 𝔽_q`
> (`n = rK`), at error budget `E = ⌊n−√(n(K−1))⌋ + h` — Johnson plus any fixed integer number `h` of
> steps — every affine line has `O_{r,h}(K^6)` bad parameters, hence `ε_mca = O_{r,h}(K^6/q)`; in
> relative-radius units the gain over Johnson is `O(1/n)`. Our results are complementary and differ on
> two orthogonal axes, which we state precisely. **Object:** Jo bounds the MCA bad-parameter count for
> every affine line directly, whereas our primary object is the worst-case *list size*
> `Λ_max = Λ₀ = C(n/d_0, m/d_0)` (norm-per-rung rigidity), from which — via the machine-checked
> line-decoding bridge — we obtain unconditional `ε_mca` for the scalar, near-codeword, and low-degree
> generator sectors, the high-degree (folding-vulnerable) sector remaining conditional on arithmetic
> self-averaging. **Radius:** Jo's bound holds in an `O(1/n)`-narrow band above Johnson for arbitrary
> evaluation sets, whereas ours holds across a **constant-width** strip `(γ*, γ_J)`,
> `γ* = (1+log₂n)/(2 log₂ p)`, macroscopically past Johnson, but only on smooth 2-power multiplicative
> domains `μ_n ⊆ 𝔽_p^×`, where our proof exploits the domain's cyclotomic arithmetic (norm/height
> rigidity) — structure that a general-evaluation-set method cannot use. The two are thus a clean
> division of labor: Jo reaches *every* line at the Johnson boundary; we reach a *wide band* on the
> *structured* domain. Notably, Jo's `O(1/n)` bound applies to the high-degree fold line as well, so
> it establishes at the boundary exactly the statement our self-averaging conjecture posits across the
> strip — confirming the object is unconditionally tractable at Johnson`+O(1/n)` and locating our open
> problem sharply as its extension to constant width.

---

## 5. Ledger

| claim | tag |
|---|---|
| Title/author (Jo, GA Tech), object = MCA bad-parameter count for affine lines | **[VERIFIED-ABSTRACT]** |
| main thm: `E=⌊n−√(n(K−1))⌋+h`, every line `≤ O_{r,h}(K^6)` bad params, `ε_mca=O_{r,h}(K^6/q)` | **[VERIFIED-ABSTRACT]** (verbatim) |
| radius = Johnson `+h` integer steps `= O(1/n)` relative; **fixed `h`**; arbitrary `L`; unconditional | **[VERIFIED-ABSTRACT]** |
| MDS endpoint via "sharp lower bound on rejected local membership tests"; exact at `≤K+1` agreements | **[VERIFIED-ABSTRACT]** |
| four length-64 smooth codes, exact `2^{−128}` thresholds; `𝔽_Q<2^{256}`, `K=2^{18}`, rates ½..1/16 | **[VERIFIED-ABSTRACT]** |
| `O(K^6)`-count engine is algebraic-degree/resultant on the bad-parameter locus | **[INFERENCE]** — not in abstract; needs PDF |
| complementary: object (count vs list size) × radius (`O(1/n)` vs constant strip); neither subsumes | **[DERIV on VERIFIED-ABSTRACT]** |
| technique does NOT visibly widen to constant strip (`h`-dependence of `O_{r,h}` is the barrier) | **[INFERENCE, abstract-scoped]** |
| Jo proves the high-degree fold line's `ε_mca` unconditionally at the boundary = self-averaging at `O(1/n)` | **[DERIV on VERIFIED-ABSTRACT]** |
| general-`L` method reaching `O(1/n)` = confirmation of `it_lens` (arithmetic buys the constant width) | **[DERIV, our it_lens §4]** |
| positioning: do NOT claim first-past-Johnson-MCA; claim constant-width list-rigidity + sector `ε_mca` on `μ_n` | **[DERIV]** |

## 6. Caveats and followups

- **Provenance ceiling is the abstract.** The proof engine — decisive for the transfer verdict — is
  unread (Cloudflare). The `[INFERENCE]` that `O(K^6)` is an algebraic-degree count, and hence the
  "does-not-widen / borrowable-with-norm-rigidity" reasoning, must be re-checked on the full PDF.
  **Highest-value followup: obtain 2026/1432 in full** (retry Wayback in ~1–2 weeks once indexed, or
  email the author) and re-audit §3.2.
- **Surrounding MCA cluster to cite in related work** (all concurrent, abstract-level only this
  session): 2026/1463 (Chojecki, "Shortening Bounds for RS MCA" — likely sharpens Jo's `K^6`),
  2026/891 ("Interleaving Stability for MCA and Curve Decodability"), 2025/2051 ("All Polynomial
  Generators Preserve Distance with MCA"), 2025/2110 ("A note on MCA for RS"). A full MCA-literature
  sweep is a separate task.
- **Consistency check passed:** Jo's unconditional `O(1/n)` for arbitrary `L` is exactly the boundary
  behavior our `it_lens_for_fri_starks.md` §4 predicts for non-arithmetic methods (floor meets ceiling
  only in the strip; general methods stall at the boundary). Jo is the concurrent empirical
  confirmation of that framing — worth one sentence in the paper's IT-lens discussion.
