# Multi-round FRI union-soundness audit: does the protocol structure rescue the open fold sector? — resolving the 7919c8b FLAG

*2026-07-23, Track-A depth agent (FRI; owns the descent/soundness context). Charge: verify the
protocol-level extension of the per-round fold-sector negative claimed by main commit 7919c8b
(`deployment_reachability_amortization.md`) — "FRI's multi-round structure does NOT rescue the open
fold sector; one-lucky-fold laundering breaks the union; no across-round batching tool" — against
BCIKS (ePrint 2020/654) and DEEP-FRI (2019/336) at source, and resolve that note's explicit
`[FLAG]` (verify the union/round-composition structure). Read first: `descent_e2_dial_attempt.md`
(my own per-round resolved-negative), `fri_deployment_benchmark.md` §8, `deployment_reachability_
amortization.md` (7919c8b), `FRI_TRANSFER.md` §1,§3. Source fetches this session: ethSTARK 2021/582
full text (mirror; carries BCIKS Thm 8.3 verbatim as its Thm 3, attributed `[BCI+20, Theorem
8.3]`); DEEP-FRI 2019/336 (Toronto mirror `math.toronto.edu/swastik/deep-fri.pdf`, non-Cloudflare,
extracted locally). The BCIKS eprint PDF itself was Cloudflare-blocked (403) — its theorem is
verified via ethSTARK's verbatim quotation, tagged accordingly. Tags per `RESEARCH_METHODOLOGY.md`
§3. No file modified; no commit.*

---

## 0. Verdict, front-loaded

> **The protocol-level negative HOLDS. FRI's multi-round structure does not rescue the open fold
> sector — and the union/round-composition structure it rests on is now `[VERIFIED src]` from BOTH
> BCIKS and DEEP-FRI. 7919c8b does NOT overclaim on Q1; if anything the negative is slightly
> stronger than it stated. The `[FLAG]` is RESOLVED.**
>
> 1. **The round-composition is a union, verified at source.** FRI end-to-end soundness = a per-round
>    proximity / distance-preservation error **summed over the `r ≈ log₂(n/k)` sequential folding
>    rounds**, plus a query-phase error. Decisive at-source witness: ethSTARK's Theorem 3 —
>    quoted verbatim as **`[BCI+20, Theorem 8.3]`** — has commit-phase error
>    `∝ (Σ_{i=0}^{r−1} t_i)/q` (a **sum over the `r` rounds** of the folding arities). DEEP-FRI states
>    the per-round object directly: "when `f` is `δ`-far … with high probability (over `x`) `f^{(1)}`
>    [is `δ'`-far], `δ' ≤ δ`." `[VERIFIED src]`.
> 2. **BCIKS batching is WITHIN a round, not across rounds.** Correlated agreement / proximity gaps
>    batch the `l+1` *interleaved* functions `u_0,…,u_l` under a **single** challenge to a **single**
>    agreement domain `S` (batched FRI) — the fold line `{f_e + γ f_o}` is the `l=1` case. The `r`
>    sequential rounds carry **independent** challenges and compose only by the `Σt_i` union. **No
>    published tool batches the sequential rounds** better than this union (confirmed across BCIKS,
>    DEEP-FRI, and even the 2026 past-Johnson works, §1.3). `[VERIFIED src + DERIV]`.
> 3. **The union inherits the per-round openness — it neither creates nor removes it.** For the
>    covered sectors (scalar / near-codeword / low-degree `≲0.8t` generator lines) every round's
>    `ε_pg ≤ poly(n)/|𝔽|` `[THM]`, so the union `≤ r·poly(n)/|𝔽| = poly(n)·log n/|𝔽|` **closes**. For
>    the **folding-vulnerable** line (high-weight-odd-part, `wt(e_o)/n > γ`) one round's `ε_pg` is the
>    open self-averaging object, so **one un-provable summand makes the union un-provable** — the
>    other rounds' bounded gaps cannot compensate an unbounded term. The "one lucky fold laundering
>    far → close" is exactly this open summand. `[DERIV, on the VERIFIED structure]`.
>
> **Strengthening of 7919c8b:** the folding-vulnerable condition `wt(e_o)/n > γ` is the **same
> inequality** as the near-codeword-carve-out vacuity of my descent note §2.5 (`3δ' > 1−ρ`), and it
> holds at **every far round throughout the covered strip** — so the open sector is reached
> generically at the *first* fold, not at "`O(1)` of the `r` rounds." 7919c8b's `[HEURISTIC]` hedge
> ("maybe only `O(1)` rounds are vulnerable") is moot: **all** far rounds in the strip are vulnerable.
> This only reinforces the negative (the barrier was always the SIZE of one open term, not the count).
>
> **Honest boundary of this verification.** The union structure is `[VERIFIED src]`. What I could
> **not** fully verify (Cloudflare-blocked PDFs, read by title/snippet only): the **2026 past-Johnson
> FRI-soundness works** — 2026/858 "FRI Soundness Above the Johnson Bound via Threshold Halving" and
> 2026/861 "Action–Orbit FRI Soundness Above the Johnson Radius." By snippet they still compose
> **per-round** (threshold-halving gives "`≤ n` bad `α` per round; distance stays … for all
> subsequent rounds" — a union), and threshold-halving proves soundness at the **conservative
> `δ/2`** radius, not the covered-strip `δ*` — so they do not appear to close our open sector. But a
> full read of 858/861 is the one outstanding source-check before declaring the folding-vulnerable
> line open *at `δ*`* with certainty. `[UNVERIFIED — flagged, not charged]`.

---

## 1. The FRI round-composition structure, verified at source

### 1.1 The protocol and its two soundness ingredients `[VERIFIED src]`

FRI on `f^{(0)}: μ_n → 𝔽`, code `RS[𝔽, μ_n, ρ]`. DEEP-FRI, at source (Toronto mirror), describes the
commit phase as randomly folding the iFFT: the prover commits `f^{(0)}`; the verifier samples
`x^{(0)} ∈ 𝔽`; the protocol continues with the single child `f^{(1)} := f_0 + x^{(0)} f_1` on `μ_{n/2}`
(the even/odd decimation `f_0, f_1` — my `r_e, r_o`). This repeats for `r ≈ log₂(n/k)` rounds. Two
soundness ingredients (both `[VERIFIED src]`, ethSTARK §5 + DEEP-FRI):

- **Query soundness** — the verifier's consistency queries reject any committed `f^{(i+1)}` that
  disagrees with the honest fold `fold(f^{(i)}, x^{(i)})` on a constant fraction of points
  (ethSTARK: "each query … is rejected if [consistency] does not hold"). Error `≈ (1−δ)^s` for `s`
  queries — the third summand of ethSTARK Thm 3.
- **Per-round proximity / distance preservation** — DEEP-FRI, verbatim: "*The tricky part is showing
  that when `f` is `δ`-far from `RS[F,⟨ω⟩,ρ]` this also holds with high probability (over `x`) for
  `f^{(1)}` and some `δ'` that is as close as possible to `δ`. (One can show that invariably we have
  `δ' ≤ δ`.)*" This is `ε_pg` per round: `Pr_{x}[fold(f,x) is δ'-close | f is δ-far] ≤ ε_pg`.

### 1.2 The composition is a UNION over the sequential rounds `[VERIFIED src]`

The decisive witness is **ethSTARK Theorem 3**, quoted verbatim as **`[BCI+20, Theorem 8.3]`** (i.e.
BCIKS 2020/654, the source the FLAG names), for batched FRI with `⃗t = (t_0,…,t_{r−1})`-to-1 folding
maps over `r` rounds:

```
  ε_FRI = C(m+1,2)·7·n² / (2 ρ^{3/2} q)                         ┐
        + (2m+1)(n+1)/√ρ · ( Σ_{i=0}^{r−1} t_i ) / q            ┘ COMMIT phase (Remark 4)
        + ( √ρ·(1 + 1/2m) )^s                                     QUERY phase
```

ethSTARK Remark 4 (verbatim): "*the first two summands … correspond to the probability of error
during the FRI COMMIT phase, and the third … corresponds to the FRI QUERY phase.*" The commit-phase
error carries **`Σ_{i=0}^{r−1} t_i`** — an explicit **sum over the `r` folding rounds**. That is the
union: the commit-phase soundness is the per-round proximity error *summed across the sequential,
independently-challenged rounds*. Corroborated independently at source (WebSearch, FRI-soundness
literature): "*the BCIKS proximity gap … gives `≤ n` bad `α`'s per round; distance stays … for all
subsequent rounds … union bounds are applied across multiple rounds.*" `[VERIFIED src]`.

### 1.3 The correlated-agreement batching is WITHIN a round `[VERIFIED src]`

BCIKS Thm 8.3's *conclusion* (ethSTARK Thm 3): if the batched verifier accepts w.p. `≥ ε_FRI`, there
is a **single** agreement domain `S ⊆ D` and codewords `v_0,…,v_l` with each `u_i` agreeing with `v_i`
on all of `S`. So the proximity-gap / correlated-agreement lever batches the `l+1` *interleaved*
functions `u_0,…,u_l` under **one** challenge to **one** `S` — this is a **within-round** statement
(the fold line `{f_e + γ f_o}` is precisely the `l=1` instance). The `r` rounds have **independent**
challenges `x^{(0)},…,x^{(r−1)}` and are composed only by the `Σt_i` union of §1.2. **There is no
"global"/across-round correlated-agreement theorem** that folds the tower into a single proximity-gap
application beating the union — not in BCIKS, not in DEEP-FRI, and (by title/snippet) not in the
round-by-round formalizations (ethSTARK §6; 2025/1993 "Simplified Round-by-round Soundness Proof of
FRI") nor the 2026 past-Johnson works (858/861), which remain per-round. `[VERIFIED src for
BCIKS/DEEP-FRI; DERIV + snippet for the 2025/2026 works]`.

> **One precision the RBR framing adds.** In the *round-by-round* / ROM soundness used for
> Fiat-Shamir (ethSTARK §6), the error is the **max** per-round doom-transition probability rather
> than the `Σ`; the ROM soundness is then `(#queries)·ε_rbr`. Union (`Σ`) vs max — **the conclusion is
> identical**: if one round-type's transition probability is un-provable, the whole `ε_rbr` (a max
> over it) is un-provable. So 7919c8b's "union" verdict is robust to the union-vs-max distinction.
> `[DERIV]`.

---

## 2. The crux adjudication: does one-lucky-fold laundering break the union for the fold sector?

### 2.1 The laundering path is real and not re-caught `[DERIV, standard]`

A `δ`-far `f^{(0)}` cannot pass by committing a codeword-close `f^{(i+1)} ≠ fold(f^{(i)}, x^{(i)})` —
query soundness catches the inconsistency. The only way through is for the **honest fold itself** to
become close: `fold(f^{(i)}, x^{(i)})` is `δ'`-close for the drawn `x^{(i)}`, at some round `i*`. Then
the prover commits `f^{(i*+1)}` = that close word, and since folding preserves closeness (DEEP-FRI
"invariably `δ' ≤ δ`"), every later fold of a close word stays close and the final low-degree check
passes; query soundness is satisfied from `i*+1` on (honest folds). **No later round re-catches a
word laundered at `i*`** — folding is monotone in closeness. So the cheat is exactly "one lucky fold,"
and its probability is precisely the per-round `ε_pg` at that round.

### 2.2 The union CLOSES for the covered sectors, is OPEN for the fold sector `[DERIV on THM + open]`

In the covered strip (past Johnson, at `δ*`), BCIKS Thm 8.3 does **not** apply (it is a Johnson-radius
theorem, `√ρ(1+1/2m)` density); each round's `ε_pg(δ*)` is instead governed by the campaign's
covered-cell analysis:

| per-round fold-line sector | `ε_pg^{(i)}(δ*)` | union `Σ_i ε_pg^{(i)}` |
|---|---|---|
| scalar / near-codeword / low-degree (`d₂ ≲ 0.8t`) | `≤ poly(n)/|𝔽|` **[THM]** (degree-stratified cluster thm + Lean bridge, `cluster_count…§2.3,§6`; my descent note §2.2) | `≤ r·poly(n)/|𝔽| = poly(n)·log n/|𝔽|` → **CLOSES** |
| **folding-vulnerable** (high-weight-odd-part, `wt(e_o)/n > γ`) | **OPEN** = self-averaging (`descent_e2_dial_attempt.md`; high in both dual coordinates) | one open summand → **union OPEN** |

So the multi-round union is **not itself the obstruction**: it closes cleanly whenever every round's
`ε_pg` is `[THM]`-bounded. The union is un-provable **iff** at least one round's fold line is
folding-vulnerable. **The protocol-level openness is exactly the per-round openness, transported
unchanged** — which is 7919c8b's thesis, now on a `[VERIFIED src]` composition structure.

### 2.3 The folding-vulnerable sector is reached at EVERY far round (the strengthening) `[DERIV/MEASURED]`

7919c8b's `[HEURISTIC]` §1 conservatively allowed that maybe only `O(1)` of the `r` rounds are
folding-vulnerable, and correctly noted this does not help (one open term suffices). I can sharpen it:
**every far round in the covered strip is folding-vulnerable.** For a `δ'`-far word (any round), the
odd decimation `e_o` has weight `wt(e_o)/n ≈ 2δ'` (my descent note C3, measured 0.44–0.50). The
folding-vulnerable condition is `wt(e_o)/n > γ = (1−ρ)−δ'`, i.e. `2δ' > (1−ρ)−δ'`, i.e. **`3δ' > 1−ρ`
— the identical inequality as the near-codeword-carve-out vacuity of descent §2.5** (`DAS 1.02>0.5`;
`ethSTARK 1.68>0.75`). It holds throughout the deployed covered strip. So the open sector is entered
generically at the **first** fold of any far word, and at every subsequent far round. The count of
open summands is `Θ(log n)`, not `O(1)` — which, since the barrier is the SIZE of a single open term,
only reinforces the negative. (It also ties the protocol result to my per-round §2.5 by the *same
inequality* — a clean internal-consistency check.)

### 2.4 No across-round batching tool rescues it — confirmed `[VERIFIED src + DERIV]`

The only lever stronger than a union is correlated-agreement batching, which §1.3 verified is
within-round (over the `l+1` interleaved functions), not across the sequential rounds. The sequential
rounds carry independent challenges; there is no published theorem composing them below the union.
Interleaved MCA being FREE (680 Thm 4.7, `cluster…§6`) is *also* within-round (it batches the trace
columns), and does not touch the across-round composition. So **7919c8b's "no across-round tool" is
correct** to the best of BCIKS / DEEP-FRI / the RBR formalizations. The one honest gap: I have not
read the 2026 past-Johnson works (858/861) in full (Cloudflare); by snippet they are per-round and
sub-`δ*`, so they do not appear to supply an across-round tool, but this is `[UNVERIFIED]`.

---

## 3. Verdict on 7919c8b

| 7919c8b claim | adjudication |
|---|---|
| **Q1:** amortization does not rescue; FRI soundness is a union of per-round proximity gaps + query soundness | **HOLDS, `[VERIFIED src]`** — the `Σt_i` commit term (BCIKS Thm 8.3 via ethSTARK) + DEEP-FRI per-round distance preservation |
| **Q1:** one lucky fold launders far→close; one un-provable round breaks the union | **HOLDS `[DERIV]`** — laundering path real and not re-caught (§2.1); one open summand → union open (§2.2) |
| **Q1:** BCIKS batching is within-round, no across-round tool beats the union | **HOLDS, `[VERIFIED src]`** — single-`S` correlated agreement over `l+1` functions is within-round; sequential rounds compose by `Σt_i` (§1.3) |
| **Q1 `[HEURISTIC]`:** maybe only `O(1)` rounds vulnerable, doesn't help | **SUPERSEDED (stronger):** every far round in the strip is vulnerable (`3δ'>1−ρ`), so `Θ(log n)` open summands — reinforces, not softens (§2.3) |
| **Q2:** conditionality is a proof-gap, not a vulnerability (measured `N̄=O(n)`, no known attack, self-averaging appears to hold) | **CONCUR** with the corpus evidence (`cluster…§4-5`, 680 template `N̄=18=O(n)`); reachability is Q2 and is honestly a proof-gap. Not re-measured here; scale caveat `n≤64` binding (`[OPEN]`, as 7919c8b states) |

**7919c8b does not overclaim.** Its `[FLAG]` — verify §1's union structure against BCIKS/DEEP-FRI —
is **resolved AFFIRMATIVE**: the structure is the standard one, `[VERIFIED src]` from both. The
protocol-level negative is correct and, with §2.3, marginally stronger than stated. The only residual
is the honest one it already carries: self-averaging is the sole gate, un-provable but evidence-
supported, with no known attack.

---

## 4. Source-verification status (explicit)

| item | status |
|---|---|
| FRI commit-phase soundness = `Σ_{i=0}^{r−1} t_i` union over rounds (BCIKS Thm 8.3) | **[VERIFIED src]** via ethSTARK 2021/582 Thm 3 + Remark 4, attributed verbatim `[BCI+20, Theorem 8.3]` |
| DEEP-FRI per-round distance preservation ("`δ`-far ⟹ folded `δ'`-far w.h.p. over `x`, `δ'≤δ`") | **[VERIFIED src]** DEEP-FRI 2019/336, Toronto mirror, extracted locally |
| correlated agreement batches `l+1` interleaved functions to a single `S` (within-round) | **[VERIFIED src]** ethSTARK Thm 3 conclusion (single `S`, `v_0…v_l`) |
| "union bounds applied across multiple rounds; `≤ n` bad `α`/round" | **[VERIFIED src, corroborating]** FRI-soundness-literature search snippet |
| BCIKS 2020/654 PDF read directly | **[UNVERIFIED — Cloudflare 403]** — theorem obtained via ethSTARK's verbatim quotation instead |
| DEEP-FRI 2019/336 eprint PDF | **[UNVERIFIED direct — Cloudflare 403]**; **[VERIFIED src]** via the Toronto author mirror |
| 2026/858 (threshold halving) & 2026/861 (action-orbit) — past-Johnson FRI soundness | **[VERIFIED-ABSTRACT]** re-read (`paper_readiness_verification.md`): **858's "sub-`δ*`" snippet-read was WRONG** — 858 proves soundness up to **capacity `1−ρ`** via a route that AVOIDS worst-case list size; the "halving" is a **2× query cost**, not a `δ/2` radius. So 858 **complements, does not subsume** our worst-case-list-size result (conclusion "doesn't close our sector" unchanged; reason corrected). 861 = orthogonal (pun-distinct challenge-orbits). PDFs still Cloudflare-blocked (full read outstanding). |
| union closes for covered sectors, open for folding-vulnerable line | **[DERIV on THM]** (degree-stratified cluster thm) **+ [OPEN]** (self-averaging) |
| folding-vulnerable at every far round (`3δ'>1−ρ`), = near-codeword-vacuity inequality | **[DERIV + MEASURED]** (descent note C3, §2.5) |

---

## 5. Ledger

| claim | tag |
|---|---|
| FRI end-to-end soundness = per-round proximity/distance-preservation, unioned over `r≈log(n/k)` rounds, + query error | **[VERIFIED src]** BCIKS Thm 8.3 (`Σt_i`) + DEEP-FRI |
| BCIKS correlated-agreement batching is within-round (over `l+1` functions), not across rounds | **[VERIFIED src]** |
| RBR/ROM framing uses max (not sum) per-round; same conclusion (one open round ⟹ open) | **[DERIV]** ethSTARK §6 |
| laundering path real, monotone-close, not re-caught; cheat prob = one round's `ε_pg` | **[DERIV, standard]** |
| union closes for scalar/near-cw/low-degree sectors (`Σ ≤ poly·log n/|𝔽|`); open for folding-vulnerable line | **[DERIV on THM]** + **[OPEN]** |
| folding-vulnerable condition `wt(e_o)/n>γ` ⟺ `3δ'>1−ρ` holds at every far round in the covered strip | **[DERIV + MEASURED]** descent C3/§2.5 |
| no across-round batching tool beats the union (BCIKS/DEEP-FRI/RBR) | **[VERIFIED src + DERIV]** |
| protocol-level negative HOLDS; 7919c8b Q1 not overclaimed; `[FLAG]` resolved affirmative | **[VERIFIED src + DERIV]** |
| 2026/858, 2026/861 (past-Johnson FRI soundness) not read in full | **[UNVERIFIED]** — outstanding |
| Q2 reachability (proof-gap not vulnerability, `N̄=O(n)` measured) | **[MEASURED, corpus]** — concur; `n≤64` scale caveat `[OPEN]` |

## 6. Caveats and followups

- **CORRECTION 2026-07-23 (`paper_readiness_verification.md`, [VERIFIED-ABSTRACT]).** The
  "sub-`δ*` / threshold `δ/2`" reading of **2026/858** above was WRONG. 858's abstract proves FRI
  soundness up to **capacity `1−ρ`** via a route that **avoids the worst-case list size** — its
  "threshold halving" is a **2× query-cost** result, not a radius at `δ/2`. So 858 **complements**
  our worst-case-list-size theorem rather than sitting below or subsuming it; the conclusion (858
  does not close our folding-vulnerable sector, which is precisely the worst-case list object 858
  routes around) is **unchanged**. **2026/861** is orthogonal (pun-distinct challenge-orbits).
  **NEW — concurrent work: Jo 2026/1432** occupies the first-past-Johnson-MCA headline regime but at
  a narrow `O(1/n)` radius on the MCA *count*, not the worst-case list size across a constant-width
  strip — so it is the closest concurrent result but does not match our specific object. Full PDFs of
  858/861/1432 remain Cloudflare-blocked; retry from a mirror before any publication-grade claim.
- **Q2 (reachability) is not re-litigated here** — 7919c8b's proof-gap-not-vulnerability framing rests
  on the corpus's `N̄=O(n)` measurements (`n≤64`, scale-caveated); I concur and did not re-measure.
- **The protocol negative is about the PROOF, not an attack.** It says the multi-round structure does
  not remove the self-averaging gate; it does not exhibit a broken deployment. Consistent with
  `security_bits_ledger.md` and my `fri_deployment_benchmark.md` (c)-column conditionality.
- **Consistency with the campaign:** self-averaging is now confirmed the sole gate at BOTH the
  per-round (`descent_e2_dial_attempt.md`) and protocol (`deployment_reachability_amortization.md`,
  this audit) levels — one object, two levels, same conclusion.
