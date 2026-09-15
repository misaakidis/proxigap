# The uncertainty principle is not restored on the fold-injective locus — and three corrections I owe

*2026-09-15, on `main`. Harness `experiments/ns1003ef_uplocus.py` (`PASS U1–U4`, 0.3 s, exhaustive).
Asked to prove crystalline safety and prize safety. This is what the first hour produced: a
refutation that closes the best remaining route to `(K1)`, and three corrections, two of them to my
own statements this week.*

## 1. The route, and why it was worth checking first

`(K1)` needs an **upper** bound on a 2-adic valuation, a direction where the classical literature is
silent. Exactly one route in the repo would have given `(K1)` **outright** rather than family by
family. NS1003 §50(b) (`notes/PRIZE_PROOF_NS1003_20260907.md:1307`), carried by the ledger row
`K.combinatorics.safety_is_chebotarev_at_prime_power_order` at status **PROVED**:

> `(K1)` is Chebotarev at prime-power order; Chebotarev's minor theorem **is** Tao's additive
> uncertainty principle `|supp f| + |supp f̂| ≥ p+1`; at 2-power order that is false — the combs
> violate it — **while it is restored on the fold-injective locus**. … **fold-injectivity is exactly
> the hypothesis that replaces primality.**

Had that held, Tao's argument closes `(K1)` in three lines: a vanishing square DFT minor gives
`f ≠ 0` with `supp f ⊆ C` and `f̂` vanishing on the fold-injective row set `R`, so
`|C| + (n − |R|) ≥ n+1`, forcing `|C| ≥ |R|+1` and contradicting squareness.

The row's own evidence field reads: *"Exhaustive at n = 8 and 16 for the failure on combs and the
restoration on the fold-injective locus."*

## 2. `[X]` The restoration is false, at both conductors it was verified at

Tested exhaustively over **every** fold-injective subset of `ℤ/8` (80 sets) and `ℤ/16` (6560 sets),
with the transform's support computed in exact integer arithmetic — `Σ_{s∈S}ζ_n^{as} = 0` iff the
multiset `\{as \bmod n\}` is antipodally balanced, which is Lam–Leung at `p = 2`, no floating point:

| `n` | `n+1` | min over all fold-injective `S` | smallest witness |
|---|---|---|---|
| 8 | 9 | **8** | `S = \{0,2\}`: `2 + 6 = 8` |
| 16 | 17 | **14** | `S = \{0,2\}`: `2 + 14 = 16`; worst `\{0,2,4,6\}`: `4+10 = 14` |

**What is true, and it is sharper than the claim.** Restricted to fold-injective **half-systems**
(`|S| = h`, one element from each antipodal pair) the additive form holds at both conductors — and
holds with **equality**, minimum exactly `n+1`. The uncertainty principle is **saturated** there,
not merely satisfied.

**Why fold-injectivity is not enough.** It excludes full combs — every subgroup of `ℤ/2^m` of order
`≥ 2` contains `2^{m−1}`, hence the antipodal pair `(0, 2^{m−1})` — but it does **not** exclude
**half-combs**, one element from each antipodal pair of a comb. `\{0,2,4,6\}` in `ℤ/16` is exactly
the half-comb of `2ℤ/16`; it is fold-injective; it violates the bound by 3. The comb structure
survives the hypothesis that was supposed to kill it.

**And there is no threshold in `k`.** At `n = 16` the bound fails at `k = 2` and `k = 4` and holds at
`k = 1,3,5,6,7,8` — violating sizes interleaved with safe ones. At `n = 32` a sampled scan fails at
`k = 12`. No size cutoff makes the locus safe.

**Consequence.** The route is closed, and the ledger row needs correction: its two identification
clauses (safety **is** Chebotarev; Frenkel's `p`-adic proof **is** this campaign's ladder, failing
because the residue field is `𝔽_2`) stand and are the valuable part; the **restoration clause is
refuted** and the row's `PROVED` status does not cover it. `(K1)` is *not* "the additive uncertainty
principle on the locus that excludes the combs", because that locus does not exclude the combs.

## 3. Three corrections I owe

**(a) `[GAP]` "Crystalline is bound today" overstates one step — mine, repeated all week.** O026
§81(c) proves the *arithmetic* corollary outright, but hooking it to Crystalline's forgery compiler
is explicitly unclosed: *"what is owed is the assert that S074's compile goes through verbatim at
depth `k` (it uses only unit division in a local ring)"* — `notes/PRIZE_PROOF_O026_20260902.md:3796-3799`,
echoed at `CRYSTALLINE.md:20-21` and in the §81 Fence `:3833-3836`. The theorems are complete; the
protocol claim owes that assert.

**(b) `[X]` The digit count is superseded — also mine.** §83(c) (`:3937-3947`) proves the sharper
coefficient bound `M_u ≤ n(n−1)/6` and states that **§81(c)'s `3log₂h` is superseded**: `2log₂h − 2`
digits suffice. Every statement of mine this week used `3log₂h`.

**(c) `[X]` "Exactly two open inputs" overstates the reduction — mine, and the repo already knew.**
`THE_OCTAVE_CHAIN.md` Finding 1 (`:1566`, from `notes/AUDIT_COMPLETE_CHAIN_SCOPE_20260911.md`) says
`THE_COMPLETE_CHAIN.md`'s "two hypotheses" headline overstates it: the gap form is derived only for
**cyclotomic** lines, and the safety half additionally needs S1c, S1e, **S2 (general lines —
unowned)**, S3, S4 (`:2329-2336`). My `notes/HOW_TO_PROVE_SAFETY_20260914.md:47-58` repeats the two-
inputs framing without re-litigating that. **So proving `(K1)` and `(K2)` would not, by itself,
prove prize safety.** That bounds what any success on `(K1)` could mean, and it should be stated
wherever `(K1)` is discussed.

## 4. Where the two targets stand

**Crystalline safety.** Both theorems are **complete proofs**, uniform in `h`, not censuses —
`ℤ`-safety(3) (O026 §79: mass bound `|T| ≤ 12` by a Newton inequality summed over embeddings; mass
narrowed to `\{6,10\}`; the six splits killed, `(5,5)` by a closed-form Diophantine impossibility in
`ℚ(√2)`) and the digit corollary (§81(c), two lines). **Not done here:** assembling them into one
self-contained document, and closing the owed assert of §3(a). Those remain.

**Prize safety.** `(K1)` is open; this refutation closes the last route that would have settled it
outright. What remains live is the family-by-family route — `(D)` on the wall-pair stratum
`b = k−1, a ≥ 4`, now reduced by `ns1003ed_digitlaw.py` to a bounded parity statement about `π`-adic
digit counts. And per §3(c), even that would not finish prize safety.

## Fence

U1–U4 are **exhaustive** at `n = 8` and `n = 16` over every fold-injective subset, with exact
integer arithmetic; the `n = 32` failure at `k = 12` is sampled, not exhaustive. The refutation is
of §50(b)'s restoration clause only — §50(a), (c), (d), (e) are untouched, and the identification of
Chebotarev with the uncertainty principle, and of Frenkel's proof with this campaign's ladder, both
stand. §3(a)–(c) are quoted from the repository at the cited lines, not re-derived. Nothing here
proves `(K1)`, `(K2)`, `(D)` or `(2D)`; nothing touches `δ*`; nothing is banked in `corpus/` — the
ledger row correction is **flagged, not made**, since the hold is on.

**The prize is not proved.**
