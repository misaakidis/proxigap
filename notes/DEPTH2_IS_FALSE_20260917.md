# `[X]` (DEPTH2) is false — and the witness has been in the repository since 2026-09-07

*2026-09-17, branch `claude/prize-proof-continuation-itiwt2`. Harness
`experiments/ns1003ft_depth2.py` (`PASS W1–W6`, 80.4 s, stdlib, exact integer arithmetic).
Asked to continue the best direction toward the simple smart proof. The best direction turned out to
be a stop sign: **the statement the campaign currently bets on is false**, and the counterexample was
banked nine days before the conjecture was stated. You cannot build a proof on a false rung.*

## 1. The conjecture

`notes/THE_ONE_OPEN_PROBLEM_20260916.md:199-202`:

> ### (DEPTH2)
> For every `k ≥ 3`, every fold-injective `T ⊂ ℤ/2^{k+1}` and every `0 < j < |T|`,
> ### `v(e_j(T)) < 3h` — equivalently `8 ∤ e_j(T)` — equivalently the coefficient vector of `e_j(T)` is not `0 mod 8`.
> **The depth of a record is bounded by an absolute constant, independent of the conductor.**

It is the campaign's central bet: *"It implies `(K1)` outright"*, *"it is exactly crystalline's
requirement, with no slack"*, *"`mod 8` is the first rung nothing has knocked over."*

## 2. The witness

At `h = 128` (conductor `256`), the **antipodal wall fold** `V = [0,128) ∖ \{0, 64\}` and the section
that flips `\{16, 48\}` together with **every odd point of `[64,128)`**. This is not my construction —
it is the section named at `notes/PRIZE_PROOF_NS1003_20260907.md:2576`, §106(d):

> *"`(64,63)` … has sections with `e_{63}(T) ≡ 0 \pmod 8`: at least `20 000` (enumeration capped),
> their differences of rank `73`, not an affine subspace; sixty sampled have valuations
> `384…406 = 3h…3h+22`, none zero. **The first witness flips `\{16, 48\}` and every odd point of
> `[64,128)`.**"*

Reconstructed and checked (W1):

| property | value |
|---|---|
| `T` pair-free (fold-injective) in `ℤ/256` | **yes** |
| `\|T\|`, layer | `126`, `j = 63` — **interior** |
| `e_63(T)` | **nonzero** |
| `v(e_63(T))`, method 1 — the `π`-adic prefix-sum routine | **`384 = 3h` exactly** |
| method 2 — `2^m` divides every coefficient | `m = 3`; `2^4` does **not** |
| the two methods | **agree**: `⌊v/h⌋ = 3` |

Method 2 is independent of the valuation routine: `\{ζ^c\}_{c<h}` is a `ℤ`-basis and `(2) = 𝔭^h`, so
`v ≥ hm ⟺ 2^m` divides every coefficient — the equivalence proved as `(C1)` in
`THE_CASCADE_CEILING_20260917:15-19` and as §2 of `THE_ONE_OPEN_PROBLEM:33-35`.

> `k = 7`, `T` fold-injective, `j` interior, `v(e_63(T)) = 3h`, `8 \mid e_63(T)`.
> ### `[X]` **(DEPTH2) is FALSE.**

## 3. Why nobody joined the two facts

**The sweep stopped one conductor short.** `THE_ONE_OPEN_PROBLEM` §3c (`:174-193`) hunts exactly this
statement — *"a fold-injective `T` and a layer `j` with `e_j(T) ≠ 0` and `8 \mid e_j(T)`"* — and its
table runs **exhaustive at `h = 8, 16`, random at `h = 32, 64`**, concluding *"No counterexample
anywhere — 143 million layers exhaustively at `h = 16`."* It never reached `h = 128`. W2 reproduces
the shape of that result: no kill at `h = 4, 8` (exhaustive) or `h = 16, 32` (sampled), every maximum
strictly below its own `3h`. **The sweep was not wrong. It was too shallow.**

**And the conjecture said where to look.** Its own *"What would falsify it"* reads: *"One
fold-injective `T` and one layer `j` with `8 \mid e_j(T)`. **The place to look is
`V = ℤ/h ∖ \{0, h/2\}` at `k ≥ 8`.**"* That is precisely the antipodal wall fold where §106(d)
already had `≥ 20 000` of them — at `k = 7`, one rung below where it was told to look.

**A corpus scan this turn** for refutation language reports *"no fold-injective `T` with `v ≥ 3h` has
ever been found"*. That is what the **narrative** says. The **data** said otherwise, nine days
earlier, in a section about something else.

## 4. The shape of the locus `[M]` — and it matches §93

§93 Theorem 1 proves the record mod `8` is a **quadratic** Walsh polynomial in the flips (order-three
flips carry `8`). So the depth-3 locus is the zero set of a quadratic form on the section cube: large,
but not flip-closed. Both halves measured (W3):

| Hamming distance from the witness | samples | depth histogram `⌊v/h⌋` | depth `≥ 3` |
|---|---|---|---|
| `1` (exhaustive) | `126` | `\{1: 96, 2: 30\}` | **`0`** |
| `2` (sampled) | `140` | `\{1: 125, 2: 12, 3: 3\}` | **`3`** |
| `4` (sampled) | `140` | `\{1: 135, 2: 5\}` | `0` |

A single flip moves the **linear** term and nothing cancels it; depth `3` recurs at **even** distance.
That independently confirms §106(d)'s *"at least `20 000` … differences of rank `73`, not an affine
subspace"* without re-running its SAT enumeration. Nothing found here reaches `4h = 512`; no vanishing
record appeared anywhere in `≈ 500` evaluations.

**Why sampling never found it (W4).** Uniform random sections of the wall folds `d = 16, 32, 48, 64`
at `h = 128` all sit at depth `1`, max `v = 202…234` against `3h = 384`. The depth-3 locus is thin —
§106 needed a SAT solver to enumerate it, and random search at any conductor would miss it.

## 5. What the refutation hits, and what survives

**Dead:**

| statement | site |
|---|---|
| `(DEPTH2)` | `THE_ONE_OPEN_PROBLEM_20260916.md` §4 `:196-232`, §5 `:239` |
| `(K1++)` / `(Θ1)` in its `8 ∤ e_j(T)` form | `THE_SYNTHESIS.md:612`, `THE_BOOLEAN_CHART.md:1312, 1334, 1386` — its *ceiling* form `5h/2−6` was already refuted (ledger #10); the divisibility form dies now |
| "`(DEPTH2)` … implies `(K1)` outright" as a live route | `WHAT_MATH_IS_MISSING_20260917.md:87`; `THE_CASCADE_CEILING_20260917.md:6, 61-63` — the *implication* is fine, the *premise* is false |
| crystalline's requirement in its **universal** form | `THE_ONE_OPEN_PROBLEM:42`, citing §85(b) `:1988`: *"`8 ∤ e_j(T)` for every section"* |

**Flagged, not edited** (the `corpus/` hold is on):

- `corpus/views/NEGATIVE.md:35` and `corpus/graph/claims/padic.json:1225-1247` —
  *"**The depth-at-most-2 statement itself stands.**"* No longer true.
- `notes/PRIZE_PROOF_NS1003_20260907.md:2131`, §90's header — *"DEPTH `≤ 2` IS UNAFFECTED
  (`G < 3h`)"*. True of `G`, not of the record.

**Alive:**

- **`(K1)` is untouched.** The witness's record is nonzero, and §106's summary of the entire depth-3
  locus is *"none zero"*.
- **The cascade ceiling holds** (`[P]`): `v < h(⌊\log_2\binom nj⌋+1)`. At the witness that is
  `384` against `15 744 = 123h` — proved, and `41×` too weak to have been the theorem.
- **Crystalline restricted to the families it actually ranges over.** §106 reports the prize-family
  pairs `(16,63)` and `(48,63)` at conductor `256` as **UNSAT**; only the antipodal `(64,63)` is
  deep. **That restriction is owed, not claimed here** — sampling cannot prove UNSAT, and this note
  does not re-derive §106's SAT result.

## 6. The redirect

The target was never a depth **constant**. `(K1)` needs only `v < ∞`.

§106 already supplies the machine: a three-rung ladder — **D0** the ground's parity, **D1** one
`𝔽_2`-membership test settling all `2^{h−2}` sections at once, **D2** an explicit quadratic map whose
quadratic parts span only `h/4` dimensions — which **closes every wall pair, every three-wall set,
every layer and every section at conductors `64` and `128`**. And §106(b) states the shape of the
theorem:

> *"each rung adds a fixed fraction of `h` in independent conditions to the `h − 2` section bits, so
> after a bounded number of rungs the conditions exhaust the bits and no section can survive."*

`[X]` *Corrected 2026-09-18 — two errors in this section, both mine.*

*(a) The citation above read **§103(b)**. It is **§106(b)**, `PRIZE_PROOF_NS1003_20260907.md:2596`.
§103 is a different section (residual cancellation and the prime).*

*(b) This section originally concluded: "So the missing input is **rank accumulation across rungs**
— do the later rungs' conditions stay independent of the earlier ones, or saturate?" **That names
the wrong half.** §106(c) `:2598` splits it explicitly: the rank law is "**the provable half**"; the
gap is `(T)` **transversality** — "at the exhausting rung the accumulated conditions have no common
zero … Rank exhaustion makes this generic (more independent conditions than unknowns) **but not a
theorem**: a system of forms of full rank can still have a common zero … a proof of `(T)` in general
is the missing structural piece, and nothing in the data suggests a shortcut past it — **the
antipodal pair shows that rungs 1–2 alone do not exhaust**." So §106(c) had already flagged the very
family that went on to refute `(DEPTH2)` here.*

So the missing input is `(T)` **transversality** — the *emptiness* of the accumulated conditions'
common zero set on the section cube, which rank alone does not give. That is the well-posed brief,
and it is a better one than the depth constant this note kills. `notes/THE_TOWER_AND_THE_SATURATING_DESCENT_20260918.md`
carries the follow-up: the witness above is rung `k = 7` of a self-similar tower obeying
`v = min(h(k−1)/2, 13h/4 − 12)` exactly at seven conductors, which is why `(DEPTH2)` failed at
`h = 128` and at no smaller conductor.

## Fence

W1 is exact integer arithmetic on one witness, verified by two independent methods that agree; the
witness is transcribed from §106(d), not constructed here. W2 is exhaustive at `h = 4, 8` and
**sampled** at `h = 16, 32` — it reproduces §3c's *shape*, not its 143-million-layer exhaustive run,
and does not re-derive it. W3 is exhaustive at Hamming distance `1` and **sampled** at distances `2`
and `4`; the depths reported are a neighbourhood, and **no claim is made about the global maximum
depth**, nor that `4h` is unreachable. W4 is sampling only and **cannot** prove any fold free of
depth — §106's UNSAT results for `(16,63)` and `(48,63)` are **cited, not reproduced**. §5's dead and
alive lists are quoted from the cited lines. Nothing here proves `(K1)`, `(K2)`, `(D)` or the
restricted crystalline statement; nothing touches `δ*`; nothing is banked in `corpus/` — the two
`corpus/` rows above are **flagged, not corrected**, since the hold is on. Per the standing caveat
(`UP_LOCUS_REFUTED_20260915` §3(c)), even `(K1)` would not by itself finish prize safety.

**The prize is not proved.**
