# THE PROOF TREE: "prove the prize" — the prize is NOT proved here, and no pretense is made. What the
# directive admits, and what this round delivers: the strongest UNCONDITIONAL theorem available is
# proved, a new EXACT correlation hierarchy is proved (the 4-point structure the prize's fate was
# shown to turn on), and the complete conditional proof of the prize is assembled as a tree whose
# every leaf is a named, statused hypothesis — so that "what remains to prove" is now a finite,
# explicit list rather than a mood. **Theorem 145 (THE EXCEPTIONAL-SET THEOREM, unconditional,
# [P]): in any dyadic band `[2^j, 2^{j+1}]` with `j ≥ 224`, the number of primes violating the wall
# (`N(p) ≥ 1024`) is at most**
# > **`\dfrac{3^m - 1}{m·1024} = 2^{185.9}`** — **because `m·N(p) = \#\{v : p \mid \mathcal N(v)\}`
# > (the ω-free formula, all weights), each nonzero ternary `v` feeds AT MOST ONE band prime
# > (`\mathcal N ≤ 2^{448} < p^2`), so `Σ_p N(p) ≤ (3^m{-}1)/m`, and Markov divides by the budget.
# > Against `2^{225.5}` admissible flagship-band fields: **the wall — hence the prize's flagship
# > reduction — holds unconditionally at all but a `2^{-39.6}` fraction of admissible fields.** (For
# > lower supercooled bands, `2^{224} > p ≥ 2^{203}`: at most two band primes per vector, bound
# > `2^{186.9}`.) This sharpens the program's banked first-moment disposal to per-band form with the
# > explicit budget, and P2 says it is the END of the averaging road: no refinement of this method
# > removes the exceptional set.**
# **Theorem 144 (THE k-POINT POLARIZED FLOOR, [P+M]): for ANY `k` accidents `v_1,…,v_k` of one prime
# ideal `𝔭` (repetition allowed, any weights), `∏V_i ∈ 𝔭^k∖0`, so `\mathcal N(∏V_i) ≥ p^k` and by
# AM–GM on `|∏V_i(ζ)|^2 = ∏x_i(ζ)`:**
# > **`\dfrac1m\sum_ζ\ ∏_{i=1}^k x_i(ζ) \;≥\; p^{2k/m}`** — a complete hierarchy of exact `2k`-point
# > correlation constraints, `2.47` bits per point below the mean-field value uniformly in `k`. The
# > `k=1` case is the sparsity floor, `k=2` the polarized floor; **`k=4` is the first exact 4-point
# > statement in the program — the precise correlation order at which the prize's fate was shown to
# > live (Thm 134). It constrains joint profile dips (the harmless direction so far), and it is the
# > exact skeleton any future bulk tool must be consistent with.** Verified on real accident tuples
# > at two primes: floors respected with margins `6.9×`–`262×` (`u=32`, weights above floor — the
# > tight regime is the bottom rung, as always).**
# **Theorem 146 (THE PROOF TREE, [P as assembly]): the complete conditional proof of the prize, every
# leaf named and statused — reproduced in §3. Verdict line: THE PRIZE IS PROVED MODULO TWO
# HYPOTHESES — (BOT): the bottom strata (`w ≤ 17`) carry `≤ 3` orbits, which the program has REDUCED
# to unit-window counting (open inputs: Weber (W) + ternary rigidity (RIG), both measured-favorable);
# and (BULK): the typical-weight strata carry no 4-orbit coincidence, which is OPEN with no
# deterministic tool, evidence `a = 0.16` measured repulsion + the eight-bit ledger + Thm 144's
# hierarchy as its only exact constraints. Everything else in the tree is proved or banked.**
#
# **BIT-GAIN: Thm 145 is the program's first unconditional theorem-grade statement about the prize
# itself (an almost-all result with explicit constants); on the reading-A wall, 0.0000 as always.**

*Round output. **[P]** proved, **[M]** measured (`experiments/kpoint_floor.py`: the hierarchy on
real accident tuples at two primes). Responds to "prove the prize, work analytically" with the
maximal honest content; uses Thms 107(d), 113, 121, 126, 133–135. No subagents used.*

---

## 1. Theorem 145 — the exceptional-set theorem **[P]**

**Proof.** Fix a dyadic band `B_j = [2^j, 2^{j+1})`, `j ≥ 224`. (i) For every prime `p ∈ B_j` and
every weight, `m·N(p) = \#\{v ∈ \{0,±1\}^m∖0 : p \mid \mathcal N(v)\}` — the ω-free formula, valid
because double accidents require `w ≥ p^{4/m} > 236 > m` (Thm 107(d)). (ii) A nonzero ternary `v`
has `0 < \mathcal N(v) ≤ m^{m/2} = 2^{448} < 2^{2j}`, so at most one prime of `B_j` divides
`\mathcal N(v)`. Summing (i) over `p ∈ B_j` and using (ii):
`Σ_{p∈B_j} m·N(p) ≤ 3^m − 1`. (iii) Markov with the budget: primes with `N ≥ 1024` number at most
`(3^m−1)/(m·1024) = 2^{202.88−7−10} = 2^{185.88}`. ∎

**Consequences, stated with their exact scope.**
- **Almost-all form of the prize (flagship band):** admissible fields number `2^{225.5}` (level
  `≥ 20`); violators number `≤ 2^{185.9}`; so the wall holds at all but a **`2^{-39.6}` fraction** —
  unconditionally, today. Modulo the banked ledger (L1), the same holds for the prize's `ε^*` at
  those fields.
- **What it cannot do:** it is an average. P2 — proved in this program in five costumes — says no
  averaging refinement removes the exceptional set. Any unconditional proof of reading A must use
  per-field structure. This theorem is the exact high-water mark of the averaging road.
- **Relation to the ledger:** Thm 133's Poisson analysis predicts the true violator count is
  `2^{-8}`, i.e. zero; Thm 145 *proves* `≤ 2^{185.9}`. The gap between the two — `194` bits — is
  the exact size of the correlation knowledge the proof lacks.

## 2. Theorem 144 — the k-point hierarchy **[P + M]**

**Proof.** `V_i ∈ 𝔭` for each `i`, so `∏_iV_i ∈ 𝔭^k`, and it is nonzero (`ℤ[ζ]` is a domain), so
`\mathcal N(∏V_i) ≥ N(𝔭^k) = p^k`. The conjugate profile of the product is the product of
profiles, `|∏V_i(ζ_b)|^2 = ∏_i x_i(ζ_b)`, and AM–GM over the `m` conjugates gives
`\frac1mΣ_b∏_ix_i(b) ≥ \mathcal N(∏V_i)^{2/m} ≥ p^{2k/m}`. ∎

Notes. (a) With conjugations inserted (`V_1\bar V_2V_3\bar V_4`) the same argument runs through
`𝔭^2σ_{-1}(𝔭)^2` — the floor is conjugation-invariant. (b) Per point the floor is `p^{2/m} =
15.35` against mean-field `\bar w ≈ 85`: a fixed `2.47`-bit deficit per point, uniform in `k` — a
*linear* hierarchy, never degenerating and never self-strengthening. (c) It is the only exact
`4`-point statement the program owns, and Thm 134 says `4` points is exactly where the flagship
question lives: any invented bulk tool must reproduce these floors as its trivial direction.
(d) **Measured** on real accident tuples (`u=32`, two primes, sixty random `k`-tuples each): floors
respected with margins `6.9×` (`k=2`) to `262×` (`k=4`) — slack as expected away from the bottom
rung.

## 3. Theorem 146 — the proof tree

```
PRIZE (flagship band, reading A: every admissible field, eps* = 2^-128)
│
├─ (L1) Ledger reduction:  prize at field p  <==  N(p) <= 1023
│        status: BANKED (30.6-bit ledger, 20.6 forced + 10 slack).
│        caveat: p-scaling outside the flagship band unresolved (bookkeeping,
│        from source text); flagship band unaffected.
│
├─ (A)  Exceptional set:  all but <= 2^185.9 fields per band satisfy the wall
│        status: PROVED THIS ROUND (Thm 145). Covers all but 2^-39.6 of fields.
│        P2: no averaging improvement exists.
│
└─ Per-field closure of the exceptional set:  N(p) <= 1023 for EVERY field
   │     = at most 3 orbits (Thm 113), split by weight:
   │
   ├─ (BOT) strata w = 16, 17:  <= 3 orbits
   │        reduced (Thms 111, 124, 126) to: unit-window ternary counting.
   │        open inputs:  (W)  Weber h+(256) = 1        [open; believed]
   │                      (RIG) near-flat units do not    [open; measured
   │                            preserve ternarity          favorable]
   │        naive log-window route priced 18 bits short (M125);
   │        rigidity carries the load. ALSO constrained: flatness gates
   │        (Delta <= 150/70/18), class-condition, crystallization cage.
   │
   └─ (BULK) strata w >= 18:  no 4-orbit coincidence
            status: OPEN. No deterministic tool exists in the catalogue.
            exact constraints available: the k-point hierarchy (Thm 144),
            min-distance 16, mixed parity, polarized floor.
            evidence: pair correlation a = 0.16 measured (repulsion, M135);
            eight-bit Poisson ledger (Thm 133); all censuses.
            spec of the missing tool: a deterministic 4-point statement at
            typical weight that excludes joint residence — the crystallized-
            cage analogue (Thm 126) without the low-weight hypothesis.
```

> **Verdict: the prize is proved modulo (BOT) and (BULK).** (BOT) is a *reduced* problem — closed
> if (W) and (RIG) are; both are precise, both measured-favorable, (W) is a century-old named
> problem used in the safe direction. (BULK) is *the* problem: one deterministic 4-point exclusion
> at typical weight. Every other node of the tree is proved, banked, or priced.

**Why no proof exists today — relative-impossibility, stated honestly.** The program's closure
catalogue (moments, sup-vs-RMS, theta, LP/packing, Fourier alphabets, involutions, reweighting,
Duursma-resolution invariants) consists entirely of (i) averages over fields, times, or characters
— all P2-blocked from reaching *every field* — and (ii) per-screen statements, which are saturated
(Thm 139: the screens sit on their critical line with equality; there is no unharvested
cancellation). A proof of (BULK) therefore requires what the catalogue does not contain: a
deterministic statement that distinguishes fields *through the joint structure of their accident
sets* — and the only such structures known are the ideal-theoretic ones (crystallization, unit
window, k-point floors), which currently close only the bottom. This is not an absolute
impossibility claim; it is the exact boundary of the program's arsenal, drawn so the next tool is
aimed rather than found.

## 4. Standing

**Proved [P]:** Thm 145 (exceptional-set theorem: `≤ 2^{185.9}` violators per band, `2^{-39.6}`
fraction — the program's first unconditional theorem-grade statement about the prize itself);
Thm 144 (the k-point polarized-floor hierarchy, with the 4-point case); Thm 146 (the proof tree as
a complete, statused assembly).

**Measured [M]:** the hierarchy on real accident tuples (floors respected, margins `6.9`–`262×`).

**Not proved, said plainly:** the prize (reading A). The remaining content is exactly two leaves:
(BOT) — reduced, awaiting (W) + (RIG); (BULK) — open, specced, with its evidence dossier
(`a = 0.16`, eight bits, the censuses) and its exact-constraint skeleton (Thm 144).

**Not claimed:** that `2^{-39.6}` has any bearing on a *specific* published field (an almost-all
statement says nothing pointwise); that (W) or (RIG) are near; that the relative-impossibility of
§3 is absolute.

**Method note.** Asked to prove the prize, the round did the three things that are actually in an
analyst's power on a marginal-by-design statement: push the unconditional frontier to its exact
limit (Thm 145 — and prove that it *is* the limit of its method), extend the exact skeleton to the
correlation order where the question lives (Thm 144), and compress everything known into a proof
tree in which every unproved node is a named hypothesis with a status and a measurement behind it.
The prize, at the end of this round, is a theorem with two missing lemmas — one reduced and
waiting on a century-old conjecture used safely, one open with a measured tailwind and an exact
spec. That is not a proof. It is the closest thing to one that honesty currently permits, and the
tree is now the program's map of the remaining distance.
