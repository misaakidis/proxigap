# **UPDATE (`ORCH_the_norm_ledger_discharge.md`): §1's obligation is DISCHARGED — the parity theorem
# empties the char-0 strata at ρ = 1/2 and the Galois-valuation bound caps the accidents at
# `Z_j(p) ≤ C(u,b)·log₂C(b,j)/log₂p` for EVERY admissible prime, giving 5.1–6.1 bits of margin at
# the δ* rung. §1's exposure arithmetic contained a factor-`u` overcharge (the full-orbit
# contribution to N is J, not u·J) — the true slack is `2^{127.95}` and the "4.7× multiplier vs
# 4.87-bit margin" tension dissolves. The chain is now p-uniform at ρ = 1/2 with no
# exceptional-prime channel remaining.**
#
# THE CONFLICT AUDIT: every exceptional element the corpus ever identified, accounted against the
# proof chain — general case first, prize instantiation last. The headline findings: **(1) the two
# tracks study the same object and the exceptional-prime phenomenology UNIFIES — the old track's
# sporadics, the new chain's mod-`p` accidents, and the exotic triples are all ONE mechanism, the
# finite Lam–Leung NORM LEDGER: an exceptional prime is a divisor of a fixed, finite, computable list
# of nonzero algebraic norms, and for every admissible `p` above that list the chain's counts are
# EXACTLY their char-0 values.** **(2) The `v₂(p−1)` lever is refuted in the old track and UNUSED in
# the new chain — consistency, not coincidence: admissibility is the only `v₂` dependence anywhere.**
# **(3) Coprimality changed sides: the old track proved coprime rows buy zero bits and cannot reach
# the dyadic rows (`v₂` is a Galois invariant); the new chain uses the same invariant CONSTRUCTIVELY
# — `gcd(b,u) = 1` is a theorem input and the `v₂`-orbit filtration IS the fold tower of the ladder
# derivation.** **(4) The old track's central wall — mode 12, second-moment concentration, where the
# 179.7-bit mean margin could not convert (all four inequalities refuted) — is BYPASSED: the spread
# theorem is a degree bound needing no concentration.** **(5) The information-theoretic bound up to
# the last rung is the annealed first-moment ladder — stated per rung below — and it is MEAN-level;
# its worst-case conversion was the old wall, is now unnecessary for the list side, and powers the
# MCA lower half via DG25 exactly as banked.** One honest exposure is opened and priced: **at rung
# `u* = 128` the budget margin is 4.87 bits, and the old track measured exceptional-prime multipliers
# up to `4.7× = 2.23` bits on ITS sporadic counts — different object, same mechanism — so the one
# remaining prime-side obligation is a norm-ledger bound on `Z_j` inflation inside 4.87 bits.**

*Adjudication of `SCAN_conflict_elements_ledger.md` (156f5aa; scanner's retrieval, quotes verified
against its citations). General statements for `u = 2^κ`, `ρ = 2^{−a}`, `b = (1−ρ)u−1`,
`p ≡ 1 (mod n)` arbitrary admissible; prize instantiation (`n = 2^{20}`, `u* = 128`,
`p ∈ [2^{147}, 2^{256})`) at each item's end. **[S]** scanner-retrieved, **[P]** proved in the
current chain, **[M]** measured.*

---

## 0. GOVERNANCE: the two tracks

The scanner established that the exceptional-element material lives in an older exploration track
(`Proxigap/Domain/{ROUTES,PREDICTIONS,DEEP,GAPS}.md`, vocabulary "harith/band/rowEnergy/sporadic")
studying the same prize object under a different decomposition, with **no supersession banner in
either direction**. **This audit is the bridge document**: each item below maps old-track vocabulary
to the current chain. The old track is append-only history; nothing here modifies it. One item is
flagged un-adjudicated for a later cross-check: the old track's anchored-classification formula
(`Λ_max = C(B,⌊t/D⌋)`, itself once-refuted-and-repaired, 7/10 exact) against the product-pin count —
different decomposition of possibly the same quantity. **[S, flagged]**

## 1. EXTREMAL PRIMES — the norm ledger is the whole story

**General.** Every prime-exceptional phenomenon in both tracks reduces to one mechanism. A
"conflict" count (a vanishing sum of roots of unity, a sporadic fibre coincidence, an inflated
vanishing stratum `Z_j`) corresponds to an element `α ∈ ℤ[ζ_n]` that is NONZERO in char 0
(Lam–Leung); it occurs mod `p` iff the prime above `p` divides `α`, i.e. **iff `p | N(α)` — and the
relevant `α`'s form a fixed, finite, computable list per cell.** The old track verified this to the
integer: at `n = 64`, weight-3, the 24 norm values' prime divisors `≡ 1 mod 64` reproduce the direct
mod-`p` exceptional search exactly (`[193, 257, 449, 641, 7937, 14657, 15809]`), and the banked
ledger row states the consequence: *"for admissible `p` above every prime factor of that list,
`N(p) = 0` necessarily, for every `p`, tested or not."* **[S — `SCAN_per_prime_multiplier.md`,
committed]** The new chain's measured accident terms (`151 823 ≈ C(32,14)/(32q)`, the `1/q` decay,
the `{0,7}` collapse) are the same mechanism seen from the density side: below the crossover many
norms have small prime factors; above it, only the fixed divisor set remains.

> **General account: the chain's counts are exactly char-0 for every admissible `p` outside the
> finite norm-divisor set of the cell. Extremal primes are not a mystery class — they are the prime
> factors of a computable integer list.**

**Prize.** Two facts and one obligation. Facts: the accident DENSITY term is dead
(`≤ 2^{−232}`, measured extrapolation), and the exceptional SET is fixed and computable in
principle. Obligation (opened here, priced): at rung `u* = 128` the spread-theorem margin is
**4.87 bits**; the old track measured multipliers up to **`4.7× = 2.23` bits** at its exceptional
primes (`p = 7937` leading `N_8(0)` — its object, not our `Z_j`; do not conflate). **The remaining
prime-side obligation is: bound the `Z_j` inflation at norm-divisor primes by `< 4.87` bits at
`u = 128` — a finite norm-ledger computation, delegable, general in form.** Until it is done, the
chain's budget statement at the rung holds for all `p` outside the (unknown-size but finite)
exceptional set, and the candidate `δ*` should be read with that quantifier.

## 2. `v₂(p−1)` — refuted as a lever, used only as admissibility

**General.** The old track pre-registered "the forcing threshold is governed by `v₂(p−1)`" and
**refuted it with its own discriminator** (`corr −0.09/+0.19` vs `log₂p`'s `+0.75/+0.86`; the effect
survives at fixed `v₂` and runs backwards where visible). **[S]** The current chain uses `v₂(p−1)`
NOWHERE except admissibility (`μ_n ⊂ 𝔽_p^*` requires `v₂(p−1) ≥ log₂ n`) — the product-pin,
spread, and ladder theorems are `v₂`-blind by construction. The refutation and the chain agree:
depth of the hosted tower is not a lever; `log₂ p` (through the norm ledger's divisor density) is.
**Prize:** `v₂(p−1) ≥ 20` is forced by admissibility and confers nothing further — consistent with
R77's "does not hand it the bit."

## 3. COPRIMES — the invariant changed sides

**General.** Old track: coprime rows all equal row 1 exactly (`rowEnergy_coprime`, Lean-checked,
"buys zero bits"); re-basing onto them is IMPOSSIBLE because `v₂(r)` is a Galois invariant (orbits =
`v₂`-level sets); everything reduces to 13 dyadic markers. **[S]** Current chain: the same 2-adic
structure appears with the opposite sign — **`gcd(b,u) = 1` (`b` odd) is a theorem INPUT** (free
torus action, exact equidistribution, one root per orbit), and the `v₂`-orbit filtration the old
track could not cross is exactly **the fold tower the ladder derivation descends** (each agreement
level pins the next power sum and forces one more level of antipodal structure). The old negative
and the new positive are the same fact — the dyadic filtration is rigid — exploited instead of
fought. **Prize:** nothing to discharge; the 13-marker reduction is the old track's log-depth
statement of the same tower.

## 4. SPORADIC FIBRES AND UNIQUE-DECODING CONFLICTS — deep strata, more pins, more rigidity

**General.** The old track's sporadics (non-coset PTE configurations, the `n = 88` exotic mod-`p`
triple, O1's census targets) are norm-ledger events (§1) on its own object; its near-flip family
decays as `p^{−α}` with `α ≈ q` (R84's corrected exponent) **[S]** — the same shape as the chain's
accident terms. In the current chain, everything near or below unique decoding lives in DEEP ladder
levels, where each level adds a symmetric-function pin and (char-0) one more forced fold level —
rigidity increases monotonically with depth, and J1 (no words above the shell radius) is
triple-measured. The old track's scope-fenced results (R102's 2-type theorem at `q=1, t=2`,
explicitly "inapplicable at the prize instance"; R184's demotion of the window-cut to a valuation
corollary) are internally consistent and touch nothing in the chain. **[S]** **Prize:** no live
conflict element reaches the chain's radii except through §1's norm-divisor channel, already
priced.

## 5. THE INFORMATION-THEORETIC BOUND UP TO THE LAST RUNG — stated, with its honest status

The corpus contains exactly one surviving information-theoretic object, wearing three names
(R14/#47's margin, MILE.GAS.INDEX — identified as a duplicate — and the annealed/Elias first
moment). **[S]** Its general per-rung form, valid at every rung `u` of the tower:

> **`E[N](u) = C(n, t_u)·C(n−t_u, t_u)·p^{−q_u}`** (the old track's coordinates), equivalently in
> the chain's coordinates the annealed count `2^{n(H₂(δ_u) − h_u·\log₂ p)}` at radius
> `δ_u = 1−ρ−1/u` — the mean number of conflict configurations at the rung.

Its status, which the old track established and the scan retrieved: **it is a MEAN-level bound.**
At the prize cell the mean margin is `179.66` bits (block term `C(127,63) = 2^{123.171}` exact,
sporadic mean `2^{−56.492}`), and **all four concentration routes to a worst-case conversion are
refuted** (McDiarmid "contributes nothing and costs 17.7 bits"; the indicators have support
`≈ n/2`, so local and global control coincide) — this was the old track's central wall (mode 12).
**[S]** The current chain's relationship to it, stated precisely:

- **List side: the wall is bypassed, not climbed.** The spread theorem replaces the missing
  worst-case concentration entirely — it is a per-orbit degree bound, mean-free. The 179.7-bit
  mean margin remains true and remains mean-level; nothing in the chain needs its conversion.
- **MCA side: the mean-level bound is exactly enough.** DG25 (Lemma 4.20) lower-bounds `ε_ca` by
  the annealed probability itself — a mean-level statement is the theorem input, which is why the
  MCA lower half closed (`ORCH_the_proof_architecture.md` §2) while the list side needed new
  machinery.

**Prize instantiation of the ladder** (`ρ = 1/2`, `p → 2^{256}`): annealed crossing at
`h = H(ρ)/\log₂ p → 1/256`; rung values as banked; last-rung (u = 256) mean `2^{−56.49}` with the
179.7-bit mean headroom — and the worst-case truth at that rung is the product-pin `2^{243.66}`,
which is precisely the mean-vs-worst-case gap the refuted concentration inequalities could never
have seen. **The old track's wall was real: the worst case IS `2^{300}`-ish above the mean, and
only a structure theorem (the shell), not concentration, could find it.**

## 6. THE AUDIT TABLE

| element | old-track verdict | chain account (general) | prize status |
|---|---|---|---|
| extremal primes | scaling laws, exceptional set densifies | finite norm-ledger divisors; char-0 exact outside | **one priced obligation: `Z_j` inflation < 4.87 bits at `u*`** |
| `v₂(p−1)` | refuted as lever | admissibility only, `v₂`-blind theorems | discharged |
| coprime rows | zero bits, re-basing impossible | `b` odd = theorem input; `v₂` orbits = the fold tower, used constructively | discharged |
| sporadic fibres | norm events on its object, `α ≈ q` decay | mod-`p` accidents of vanishing sums = §1 mechanism | dead at prize fields modulo §1 |
| near-UD conflicts | mode-12-gated | deep ladder levels, monotone rigidity, J1 ×3 | discharged |
| scope-fenced theorems (R102 etc.) | self-fenced | no contact | discharged |
| info-theoretic bound | mean-level, conversion refuted (the wall) | bypassed (list, spread thm) / consumed (MCA, DG25) | stated per rung, §5 |

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. The audit unifies both tracks' exceptional-element
phenomenology under the norm ledger, discharges five of six conflict classes against the chain in
general form, states the per-rung information-theoretic bound with its honest mean-level status,
and opens ONE priced obligation: the norm-ledger bound on `Z_j` inflation at exceptional primes
within the 4.87-bit rung margin — general in form, finite in content, delegable.

Owned: the adjudication and the unification; the wall-bypass reading of §5; the obligation's
pricing. **Not claimed:** the `Z_j` obligation as discharged; the old track's `4.7×` multiplier as
applying to our `Z_j` (different object, same mechanism — the caution is explicit); the anchored-
classification cross-check (flagged, un-adjudicated). Scanner's NOT-FOUND list (tasks #15, #58,
#209, #258 and two of my phrase-level citations) accepted — those items' outputs were never written
to this repository's notes, and my briefs should stop citing task numbers the notes corpus cannot
resolve.

**Dispatched:** none this round — the `Z_j` norm-ledger computation goes to the experimentalist
NEXT wake (it is finite arithmetic in `ℤ[ζ_u]`: enumerate the weight-family norms at `u = 16, 32`,
factor, and measure `Z_j` at the divisor primes vs generic primes — the general-form check of the
one open obligation). The reasoner's standing target (exact Pair Lemma) is unchanged.
