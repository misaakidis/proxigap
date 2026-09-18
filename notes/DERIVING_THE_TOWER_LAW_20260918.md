# Deriving the tower law — and `[X]` (D) is false

*2026-09-18, branch `claude/prize-proof-continuation-itiwt2`. Harness
`experiments/ns1003fv_derivation.py` (`PASS V1–V10`, 150 s, stdlib, exact integer arithmetic).
Asked whether I can see why the law `v = \min(h(k−1)/2,\ 13h/4 − 12)` holds, or derive it. **Yes for
the residual branch — every constant in it has a source.** The derivation runs through the
crystalline parity split, and on the way it **refutes `(D)`**, the descent inequality the campaign
has treated as its inductive mechanism. It also **corrects a claim I published this morning.***

## 1. The split, and the two factors

`THE_OCTAVE_CHAIN:2907-2915` (`D1`): `V = [0,h) ∖ \{0,d\}` splits by parity, `P_T(X) = A(X)B(X)`, and
the middle layer `j = h/2−1` of `T` sits above the middle layer `j' = h/4−1` of `A` because
`j = j' + h/4`. Verified coefficientwise at `h = 64, 128, 256` (V1) — it is an identity, not an
approximation.

**The even factor `A`.** Its fold is `[0,h/2) ∖ \{0, h/4\}` and — this is the point I got wrong
earlier — it carries **only the two even flips** `\{h/16, 3h/16\}`. All of `T`'s odd flips go into
`B`. For `h ≥ 128`, `A`'s record sits **exactly at §84's ground state**:

| `h` | `v_{low}(A)` | `5h/4 − 6` |
|---|---|---|
| 128 | `154` | **154** |
| 256 | `314` | **314** |
| 512 | `634` | **634** |
| 1024 | `1274` | **1274** |

(V5. Below `h = 128` it is not, and should not be: §84's ground law is stated for parameter `≥ 64`.)

**The odd factor `B` is rigid.** `D3`'s closed form, reproduced here from scratch with `0` mismatches
over every interior index at `h = 256` (V2):

> `v(b_w) = h − 2^{v_2(w)+1}` for `0 < w < h/2`, minimum `h/2` attained **uniquely at `w = h/4`**,
> every other interior index at `≥ 3h/4`.

And `w = h/4` is exactly the index pairing with `j'`. So the `u = j'` term of
`e_j(T) = Σ_u a_u b_{j−u}` has valuation exactly `2v_{low}(a_{j'}) + h/2` (V3) — which is `(D)`'s
right-hand side.

## 2. `[X]` (D) is false

> **`(D)`** `v(e_j(T)) ≤ 2·v_h(e_{j'}(A)) + h/2` — `THE_OCTAVE_CHAIN:2934`,
> `DESCENT_INEQUALITY_CONJUGATION_20260912.md:16`, ledger #33.

| `h` | `v(T)` | `(D)` bound | excess | `h/4` | verdict |
|---|---|---|---|---|---|
| 32 | `64` | `64` | `0` | 8 | equality |
| 64 | `160` | `160` | `0` | 16 | equality |
| 128 | `384` | `372` | **`12`** | 32 | **violated** |
| 256 | `820` | `756` | **`64`** | 64 | **violated, by `h/4`** |
| 512 | `1652` | `1524` | **`128`** | 128 | **violated, by `h/4`** |
| 1024 | `3316` | `3060` | **`256`** | 256 | **violated, by `h/4`** |

**Why it fails.** `(D)`'s single named term does not control the record. At `h = 256` the ultrametric
minimum over all terms is `h − 2 = 254`, attained by `h/4 = 64` terms — an **even** multiplicity, so
by the banked parity dichotomy the minimum **cancels**, and the record lands at `820`, far *above*
both the minimum and `(D)`'s term at `756`. Cancellation, not domination, sets the valuation. That is
the same failure mode `THE_OCTAVE_CHAIN:2941` identified when it retracted *"the obvious derivation
of (D)"* — what is new is that **the inequality itself is false, not just its derivation**.

**`D4`'s sample covered this case and missed it.** `:2938-2940` verified `(D)` on `33 668` sections —
every section at `h = 16`, heavy samples at `h = 32, 64`, plus *"200 sections at `h = 128` … across
`a = 2,…,6`"*. Our witness is `h = 128` with `d = h/2`, i.e. `a = 6`, inside that range. `200`
sections out of `2^{126}` missed it — exactly as the greedy climb missed `384` and as the
`(DEPTH2)` sweep stopped at `h = 64`.

**Ledger #33 changes from "prove (D)" to "(D) is refuted".**

## 3. The derivation

For `h ≥ 256`, combining §1's two ingredients with the measured excess:

> `v \;=\; \underbrace{2\,(5h/4 − 6)}_{\text{twice §84's ground state one conductor down}} \;+\; \underbrace{h/2}_{\text{D3's unique shallow index } w = h/4} \;+\; \underbrace{h/4}_{\text{the excess over (D)}} \;=\; 5h/2 − 12 + h/2 + h/4 \;=\; \mathbf{13h/4 − 12.}`

Exact at `h = 256, 512, 1024, 2048` (V6). So the residual law is **not a fitted coincidence**:

| constant | source |
|---|---|
| `−12` | twice §84's ground constant `−6` |
| `5h/2` | twice §84's `5h/4` |
| `+h/2` | `D3`'s unique shallow index of the rigid odd factor — **proved** |
| `+h/4` | `3h/4 − h/2`: the gap between `D3`'s runner-up and minimum indices — **named below, not measured** |

### The excess has a name — `(D)` used the minimum, the record uses the runner-up

`D3`'s profile `v(b_w) = h − 2^{v_2(w)+1}` has a **unique minimum** `h/2` at `w = h/4`, and a
**runner-up**

> `\min_{w ≠ h/4}\bigl(h − 2^{v_2(w)+1}\bigr) \;=\; h − 2^{k−2} \;=\; 3h/4`, attained at `w = h/8`.

`(D)` bounded the record by the **minimum** index's term — and that term cancels. Replace minimum by
runner-up:

> ### `(D′)`  `v(e_j(T)) \;≤\; 2\,v_{low}(e_{j'}(A)) \;+\; 3h/4`

| `h` | `v(T)` | `(D)` bound | `(D′)` bound | |
|---|---|---|---|---|
| 32 | `64` | `64` | `72` | both hold |
| 64 | `160` | `160` | `176` | both hold |
| 128 | `384` | `372` | `404` | `(D)` **violated**, `(D′)` holds |
| 256 | `820` | `756` | **`820`** | `(D′)` **equality** |
| 512 | `1652` | `1524` | **`1652`** | `(D′)` **equality** |
| 1024 | `3316` | `3060` | **`3316`** | `(D′)` **equality** |
| 2048 | `6644` | `6132` | **`6644`** | `(D′)` **equality** |

`(D′)` holds everywhere on the tower and is **attained with equality exactly where `(D)` fails**. So
the excess is `h/4 = 3h/4 − h/2` **by definition, not by measurement** — the gap between the two
smallest values of a proved closed form. And `0` of `120` random sections of the antipodal wall fold
at `h = 32, 64, 128` violate `(D′)`, so it is offered as a **conjectural replacement** for `(D)`.

`[X]` **The reading above is over-claimed, and §4 corrects it.** "The record uses the runner-up"
suggests the runner-up *term* carries the record. It does not: at `h = 256` that term sits at level
`282` in the lower field with **multiplicity 2**, and it cancels. The identity
`v = 2v_{low}(a_{j'}) + 3h/4` is exact at four conductors, but it pairs `a_{j'}` (the `r = h/4`
index) with `b`'s runner-up **value** — which is not a term of the sum at all. `(D′)` stands as a
measured inequality; its mechanism is §4's cascade.

### The law, closed

> `v \;=\; \underbrace{2\,(5h/4 − 6)}_{\text{§84's ground state, doubled}} \;+\; \underbrace{3h/4}_{\text{D3's runner-up index } w = h/8} \;=\; 5h/2 − 12 + 3h/4 \;=\; \mathbf{13h/4 − 12.}` ∎

Both inputs are proved statements of the corpus: §84's ground law and `D3`'s closed form. Nothing in
the residual law is fitted.

The trunk branch `h(k−1)/2` is what the same decomposition gives while `A` is still **below** §84's
ground range — there `v = 2v_{low}(A) + h/2` exactly, and that recursion solves to `h(k−1)/2`.

**What is still owed** is §4's cascade: why the dyadic levels cancel down to a residue that lands
exactly `h/8` above the top term. Every ingredient is now a closed form — `D3`'s profile, the dyadic
multiplicities, §84's ground law — so the owed statement is about **one residue of one cancelling
ladder**, not about `(K1)` in general.

## 4. Where the record actually lives — and why `(D)` fails

### One half carries everything

`DESCENT_INEQUALITY_CONJUGATION_20260912` §3(ii) proves `(RS)` and proves that `v_h(α)`, `v_h(β)`
have **opposite parities**, so its tie never fires:

> `v(e_j(T)) \;=\; 2\,\min\bigl(v_h(α),\, v_h(β)\bigr)` **exactly**, where `e_j = β + ζα`.

Since `b_r ∈ ζ^r·ℤ[ζ_h]`, the **even-`u`** terms of `Σ_u a_u b_{j−u}` build `α` and the **odd-`u`**
terms build `β`. Both halves turn out to have closed forms:

| `h` | `v_h(α)` | `15h/8 − 5` | `v_h(β)` | `13h/8 − 6` | binding |
|---|---|---|---|---|---|
| 64 | `115` | **115** | `80` | 98 | `β` |
| 128 | `235` | **235** | `192` | 202 | `β` |
| 256 | `475` | **475** | `410` | **410** | `β` |
| 512 | `955` | **955** | `826` | **826** | `β` |
| 1024 | `1915` | **1915** | `1658` | **1658** | `β` |

`v_h(α) = 15h/8 − 5` at **all five** conductors; `v_h(β) = 13h/8 − 6` from `h = 256`. And `β` is
binding everywhere — `13h/8 − 6 < 15h/8 − 5` for every `h`, so `α` **never decides**. The record
reduces to one object one conductor down: `v(T) = 2v_h(β)`, and the residual law *is*
`v_h(β) = 13h/8 − 6`.

### `(D)`'s term is cancelled from below

Group `β`'s terms by `v_2(r)`, `r = j−u`, using `D3`. At `h = 256` the term levels are

> `190^{×32}\quad 252^{×16}\quad 258^{×8}\quad 266^{×4}\quad 282^{×2}\quad 378^{×1}`

— **dyadic multiplicities halving to a unique top**, and the unique top is exactly `(D)`'s index
`r = h/4`, at `3h/2 − 6`. Same shape at `h = 512`: `382^{×64} … 570^{×2}, 762^{×1}`.

Every level below the top has **even** multiplicity, so every one of them cancels. And the measured
`v_h(β) = 410` is **not a term level at all** — it sits exactly `h/8` **above** the top term
(`378 + 32 = 410`; `762 + 64 = 826`).

> **So the residue of the cancelling levels rises and cancels the unique top term as well.**

That is why `(D)` is false, and why **no single-term argument can repair it**: `(D)` assumed the
unique term at `3h/2 − 6` survives, and it does not. `THE_OCTAVE_CHAIN:2941` retracted the dominance
derivation for a weaker reason — that the minimum is not at `j'`. The real obstruction is that the
`j'` term is *itself cancelled*. And `h/8` in the lower field is `h/4` in the upper: the excess of
§2 and §3, now located.

## 5. `[X]` The correction I owe from this morning

`experiments/ns1003fu_tower.py` (U3) and `notes/THE_TOWER_AND_THE_SATURATING_DESCENT_20260918.md` §2
asserted:

> *"`(D)` is attained with equality at four consecutive conductors … `(D)` **cannot be improved**, and
> the campaign has been hunting a mechanism for an inequality that is *tight*."*

**Both halves are wrong.** What U3 tested was the recursion `v_h = 2v_{h/2} + h/2` between consecutive
**tower members**. `(D)`'s right-hand side uses the **even-class factor `A`**, a different set — the
tower member at `h/2` carries the odd flips, `A` does not. They agree numerically at `h = 32, 64` and
diverge at `h = 128` (`A` gives `154`, the tower member `160`), which is precisely where my claim
stopped being about `(D)` at all (V7). And `(D)` is not tight: **it is false.**

Both sites now carry `[X]` banners in place. The recursion itself stands as measured; only its
identification with `(D)` is withdrawn.

## Fence

V1–V7 are **exact integer arithmetic**. V1 is a coefficientwise identity at `h = 64, 128, 256`; V2 is
exhaustive over every interior index at `h = 256`; V4 and V5 are exact at `h = 32 … 1024`; V6 checks
the decomposition at `h = 256, 512, 1024, 2048`; V9's closed forms are exact at five conductors and
V10's ladder is exhaustive over `β`'s terms at `h = 256, 512`. The code independently reproduces three banked
quantities before being used for anything new — `D3`'s closed form, §84's ground law, and `(D)`'s own
term-valuation step — which is why the refutation in §2 should be believed. The `(D)` violation is on
**one family**; nothing here says `(D)` fails for a general section, only that it is not a theorem.
The excess `h/4` in §3 is identified as `3h/4 − h/2`, the gap between the two smallest values of
`D3`'s **proved** closed form; what remains unproved is `(D′)` itself and its equality for
`h ≥ 256` (`0` violations in `120` random sections is evidence, not a proof), so §3 is a derivation
*modulo `(D′)`*, not a proof. Nothing here proves `(K1)`, `(K2)`, `(2D)` or `v < 4h`; nothing
touches `δ*`; nothing is banked in `corpus/` — `(D)`'s ledger row and its `33 868`/`33 668` count
discrepancy are **flagged, not corrected**, since the hold is on. Per the standing caveat, even
`(K1)` would not by itself finish prize safety.

**The prize is not proved.**
