# SYNTHESIS — SESSION 357–363
### An FRI exploration that ended by overturning the campaign's central number
**2026-08-19.** Successor to `SYNTHESIS_SESSION_331_356_20260819.md`. Seven rounds, one arc, and
an outcome nobody was looking for.

> **CORRECTED IN ROUND 364 (2026-08-19).** §2 and §3 of this synthesis report the middle-`e`
> discovery at the shape `m = n/2` (rate `1/2 - 2/n`). At the prize's own shape (rate exactly
> `1/2`, `m = n/2-2`) the `γ`-image's grain collapses from `n` to `4` and the gain cancels; see
> `notes/PRIZE_PROOF_ROUND364_20260819.md`. The claim "T4's margin is `≈0.4` bits or negative"
> is withdrawn.
> ### **The one paragraph.** The arc began as a re-reading of FRI in the session's new language and ended somewhere else entirely: **the `2.85`-bit safety margin the campaign has quoted since round 111 was measured against the wrong object.** T4's extremal pencil is not the antipodal one; it is a pencil reading the **middle** elementary symmetric function, whose family is built on the **`n` reflection involutions** that R177-B classified in round 177 and that no round since has used. Measured like-for-like, the true extremal beats the antipodal pencil by `0.00, 2.46, 2.43, 4.16` bits at `n = 12,16,20,24` — **already more than the entire margin at `n = 24`** — and the structural count predicts `\log_2(n/4) = 6` bits at `n = 256`, which would make **T4 false** and `δ^*_{\rm mca} = 125/256`. Four new theorems were proved along the way, three of my own claims were retracted, and the deciding computation (`n = 32`) is still running.

---

## 1. What is now proved

| # | statement | round |
|---|---|---|
| 1 | **Rung-`a` realization**: for `ℒ = μ_n`, `w = x^{s_0}`, `k = s_0-a`, `\;|Λ(w)| = \#\{S : e_1(S) = \cdots = e_a(S) = 0\}` **exactly**, with agreement never exceeding `s_0` and all codewords distinct | 359-A, 360-A |
| 2 | **The availability ladder is derived, not posited**: a union of `μ_d`-cosets has `V_S = Q(X^d)`, hence `e_1 = \cdots = e_{d-1} = 0` automatically — **the rung a family reaches is the sparsity depth of its vanishing polynomial**, size `\binom{n/d}{s_0/d}`; and only `d ≤ 2` can ever reach the allowance | 360-B |
| 3 | **Pencil realization**: for `(x^{s_0}, x^{s_0-j})`, `j ≤ a`, `S` witnesses badness at `γ` iff `e_i(S) = 0` for `i ≤ a, i ≠ j` **and** `γ = (-1)^je_j(S)`; the mutual clause is automatic. Verified `10/10` against brute force over every `γ ∈ 𝔽_p` | 361-A |
| 4 | **General rung-2 pencils** reduce to one `2×2` Wronskian determinant vanishing, `γ` then determined — so **T4 reduces to S2's rung-1 maximum-fibre object; T3 and T4 share their core** | 361-D |
| 5 | **Reflection ⟹ middle vanishing**: `T` closed under `t \mapsto c/t` with both fixed points has `e_{m/2}(T) = 0`, because the reciprocal identity `e_i = c^ie_{m-i}/e_m` is **self-referential only at `i = m/2`** | 363-A |

## 2. The discovery, and its explanation

**R362 (long computational run).** Over *every* monomial pencil plus 1500 sparse and 200 random
ones, at `n = 14,16,18,20`, exact, `p > 10^6`:

- the antipodal pencil gives `1, 41, 55, 121` bad `γ`; the best pencil gives `44, 225, 173, 651` —
  **beaten at 4 of 4 orders**;
- **random pencils give at most `1`** — the determinant is one equation, so all of T4's content
  lives in sparse pencils, the campaign's oldest empirical law now measured on the pencil side;
- the winners decode uniformly as `(x^{s_0+j-1}, x^{k})` with `j = m/2` — reading the **middle**
  elementary symmetric function of the *complement* (`h_j(S) = \pm e_j(S^c)`, R320) — and
  `\arg\max_j = m/2` was confirmed at **5 of 5** smooth orders.

**R363 (why).** The middle index is where the reciprocal identity closes on itself (§1.5), and the
sets it kills are the **reflection-symmetric** ones. Such a `T` is a subset of the
Chebyshev/Joukowski quotient — the degree-2 cover *one rung below* — plus its two poles, so

> ### `\;\text{family} = \underbrace{(n/2)}_{\text{reflection axes = a kissing number}} \times \underbrace{\binom{(n-2)/2}{(m-2)/2}}_{\text{crystal one rung below}} = \tfrac n4\binom{n/2}{m/2}.`

**The multiplier is R177-B's own count.** The Möbius stabiliser of `μ_n` is dihedral with `1+n`
involutions: one rotation (the fold) and `n` reflections (R174's Joukowski/Chebyshev covers).
**The crystal is built on the rotation, and 250 rounds have spent that one involution. The other
`n` are this family.** At `n = 16` — a two-power, the prize's own type — reflection symmetry
explains **`266` of `266`** family members, gap `1.93` against the predicted `\log_2(n/4) = 2.00`.

## 3. Where T4 now stands

T4 bounds **distinct `γ`**, not families, and the collapse is severe and erratic (`11 %`, `85 %`,
`25 %`, `28 %`). Like-for-like, both pencils computed identically:

| `n` | antipodal distinct `γ` | middle-`e` distinct `γ` | **gap** | `\log_2(n/4)` |
|---|---|---|---|---|
| 12 | 13 | 13 | **0.00** | 1.58 |
| **16** | **41** | **225** | **2.46** | 2.00 |
| 20 | 121 | 651 | **2.43** | 2.32 |
| 24 | 289 | 5161 | **4.16** | 2.58 |

> ### **The margin the campaign has quoted since round 111 is `2.85` bits.** At `n = 24` the true
> extremal already exceeds it. At `n = 16`, the only comparable two-power order, the gap is `2.46`
> — leaving T4 alive by `≈0.4` bits. The structural law predicts `6` bits at `n = 256`, which
> makes T4 **false by ≈3 bits**. **The deciding computation is `n = 32`, still running.**

Consequently: **R331's nomination of the antipodal pencil as T4's extremal candidate is
retracted**, and R361's obligation **T4-b** — originally "bound `\#\{|S| = 130, e_2(S) = 0\}`" — is
generalized to *all* `j` **and** to the distinct-`γ` image, since §3 shows the two can differ by
three orders of magnitude.

## 4. FRI, in the current language

- **An FRI round *is* the MCA pencil** (`\mathrm{fold}_β(f) = f_e + βf_o`), so 331-A1 applies per
  round: **each agreement set certifies at most one bad `β`**, generalizing R148's law 1 (357-A).
- **FRI's rounds split at the certificate horizon** `h\log_2 h < 2\log_2 p` (358-A). At the prize
  `h_{\rm crit} = 80.5` against `k = 128`, so **exactly one risky round**; at deployed parameters
  (`\log_2 q = 31`) the horizon is `15.6` and there are **13–16**. *(This corrected 357-B, which
  had read the prize-specific case as general.)*
- **Folding destroys the torsion discount** with probability `1 - n/2p = 1 - 2^{-248}` — R148's
  law 2, priced (357-C).
- **T4 is the line-decoding object** of [ABF26] Thm 4.22 in counting coordinates (357-D).
- **Trap flagged**: [ABF26] Table 5's `δ^* = 0.492` belongs to the §6.4 *deployed* instance, not
  ours; the near-coincidence with `126/256` is an artefact of both sitting under `1-ρ = 1/2`
  (357-E).

## 5. Corrections ledger — four, three of them mine from one or two rounds earlier

| # | correction |
|---|---|
| 1 | **357-B's scope**: "all conditionality is in round 1" is prize-specific; the general statement is the certificate horizon (358-A) |
| 2 | **358-C withdrawn**: "mixed radix would break the prize" conflated a **rung-1** family gap (`13.74` bits) with the prize's **rung-2** margin (`2.85`) (359-C) |
| 3 | **358-C deflated further**: radix is **irrelevant to the list challenge's answer** — rung 1 is attacked on every domain by R125, rung 2 is safe on every domain by the ladder (360-D) |
| 4 | **R331's antipodal nomination retracted** — not extremal at any order tested (362) |

Plus one implementation bug caught by disagreement with brute force (an `e_0` index slip), and the
standing small-`p` warning (R142) reproduced exactly at `n = 16`: a family reading `118` at
`p ≈ 250` reads `70` at `p ≥ 10^6`.

## 6. Also settled

- **Mixtures buy one rung only.** At rung 1 the family is the full crystal; at rung `≥ 2` it
  collapses *exactly* onto the `μ_d`-coset ladder, inclusion–exclusion included (`70+20-2 = 88`
  and `20+6-2 = 24` at `n = 24`), measured 8/8 (360-C).
- **R360-C's conjecture holds 17/17**: `e_1 = e_2 = 0` iff `S` is a union of `μ_d`-cosets, `d ≥ 3`.
  Unproved; a Conway–Jones-flavoured statement and the natural next theorem.
- The `\{e_2 = 0\}` family is erratic by factorization — a single scaling orbit when `n = 2q` with
  `q` prime, substantial when `n` is smooth (361-B, 362).

## 7. Status

```
PROVED       rung-a realization; the availability ladder DERIVED; pencil realization (10/10 vs
             brute force); the Wronskian reduction (T3 and T4 share a core); reflection =>
             middle-e vanishing, and only at the middle.
DISCOVERED   the antipodal pencil is NOT T4's extremal; the true family is R177-B's other n
             involutions x the crystal one rung below; gap grows, already past 2.85 bits at
             n = 24; T4's margin is ~0.4 bits at n = 16 or negative at n = 256.
OPEN         T4's SIGN -- now the campaign's sharpest open question, decidable in principle by
             computation.  Deciding point: n = 32 (running).
             Plus the standing: (H)/287-B, T3, T5, PrizeFieldInhabited, and T4-b generalized.
UNCHANGED    both attack sides remain unconditional (T1 R125; T2 R341-C at ~124.6 bits).
```

## Fences

Every entry cites its round and inherits that round's fences. §3's extrapolation is **not a
bound**: four orders, one of them (`n = 12`) giving gap `0.00`, collapse ratios with no model, and
the `\log_2(n/4)` law proved for the *family* but only conjectured for the *`γ`-image* — which is
the quantity T4 bounds, and on which the whole verdict turns. §2's search covered all monomial
pencils and 1500 sparse ones per order; it is **not** exhaustive over pencils, so the measured gaps
are lower bounds. `n = 32` is unfinished. Nothing in this arc proves or disproves T4; what it
establishes is the mechanism, the count, and that the number the campaign has defended since round
111 was computed against one involution out of `1+n`.

**The prize is not proved.** And for the first time in the campaign, the safety side has a
concrete, computable route to being *disproved*.
