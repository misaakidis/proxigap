# THE STRATIFICATION: sign coherence attacked directly — the cancellation mechanism identified EXACTLY,
# and a NO-GO proved against an entire class of proof strategies. **Theorem 90 (the two constants are one
# binomial, [P+M]): let `α := ∫_{\text{outside}} f = \tfrac23 + \tfrac{\sqrt3}{π} = 1.2179964…` and
# `β := −∫_{\text{middle third}} f = \tfrac{\sqrt3}{π} − \tfrac13 = 0.2179964…` (`f = 1+2\cos2πx`). Then**
# `α − β = 1` **EXACTLY (the Kronecker mean) and** `α + β = C = 1.4359911…` **EXACTLY (Theorem 80's growth
# constant). The program's two banked constants are the two sides of a single binomial — and the ENTIRE
# sign cancellation of the wall is the gap between `(α−β)^m` and `(α+β)^m`.** The `56.8`-bit deficit is
# recovered as `C^m/B = 2^{66.8−10}`, and the strata are the middle-third counts: `Σ_cσ_c` decomposes over
# `ν(c) = \#\{j : cω^j/p ∈ (\tfrac13,\tfrac23)\}` with stratum `ν` carrying sign `(−1)^ν` and expected mass
# `|G|\binom{m}{ν}β^να^{m−ν}` — the alternating binomial whose total is `|G|(α−β)^m = |G|`.
# **Theorem 91 (THE NO-GO — the coherent core, [P+M]): the `ν = 0` stratum consists of cosets whose orbit
# entirely avoids the middle third, so EVERY factor is positive: `σ_c > 0` with NO internal cancellation
# available, ever. Its mass is `|G|·α^m`, and at the critical rung `α^m = 2^{36.4}` per coset — `26.4` BITS
# ABOVE THE BUDGET `B = 2^{10}`. Therefore ANY proof that bounds the strata independently — any triangle
# inequality applied after stratifying, any argument controlling `|σ_c|` on level sets separately — FAILS
# BY 26.4 BITS, unconditionally. The wall's truth requires genuine cancellation BETWEEN strata of opposite
# parity; it cannot be obtained from within them.** Measured at `u = 16`: the even-`ν` (positive) and
# odd-`ν` (negative) totals are `+1895.1 / −2062.1` (`p=3889`), `+5599.4 / −5423.4` (`9377`),
# `+11722.7 / −10872.7` (`20161`) — cancelling by factors `11.3×, 31.8×, 13.8×` to the true totals
# `−167, +176, +850`; the `ν=0` prediction `|G|α^m` matches measurement to `97\%` at `p = 20161`.
# **Theorem 92 (the requirement, priced): the largest stratum sits at `ν ≈ mβ/(α+β) ≈ 19` with mass
# `≈ 2^{63}` per coset; the wall demands the alternating sum collapse it to `≤ 2^{10}` — `53` bits of
# relative cancellation, per prime. In the equidistributed model the collapse is EXACT (`(α−β)^m = 1`).
# The wall is precisely the statement that the binomial cancellation across middle-third strata survives
# per-prime to within 10 bits.**
#
# **BIT-GAIN 0.0000. What moved: the cancellation is no longer a phenomenon but an identity — an
# alternating binomial in two explicit constants — and one whole class of proof strategies (stratify then
# bound) is now provably dead by 26.4 bits.**

*Round output. **[P]** proved, **[M]** measured (`experiments/coherence.py`: the constants to `10`
decimals; stratum decomposition at `p = 3889, 9377, 20161`, `u = 16`). Direct attack on the sign coherence
identified in `ORCH_the_resonance_probe.md` §3 as the address where attack and defence both die. No
subagents used.*

---

## 1. Theorem 90 — the two constants are one binomial **[P + M]**

Split the circle at the middle third — where `f = 1+2\cos2πx` changes sign (Thm 76):

> `α := ∫_{|x−\frac12|>\frac16} f\,dx = \tfrac23 + \tfrac{\sqrt3}{π}`,  `β := −∫_{\frac13}^{\frac23} f\,dx = \tfrac{\sqrt3}{π} − \tfrac13`.

Then, verified to ten decimals:

| identity | value | meaning |
|---|---|---|
| `α − β = 1` | `1.0000000000` | `∫_0^1 f = 1` — the Kronecker mean, the fully-cancelled value |
| `α + β = C` | `1.4359911242` | `∫_0^1\|f\| = C` — Theorem 80's growth constant, the fully-coherent value |

**The program's two banked constants are the two sides of one binomial.** Consequently, stratifying the
coset sum by `ν(c) = \#\{j<m : cω^j/p ∈ (\tfrac13,\tfrac23)\}` — the middle-third count, whose parity is
the sign (Thm 76) — gives in the equidistributed model

> `Σ_cσ_c \;=\; |G|Σ_{ν=0}^{m}\binom{m}{ν}(−β)^{ν}α^{m−ν} \;=\; |G|(α−β)^m \;=\; |G|`,
> while `Σ_c|σ_c| = |G|(α+β)^m = |G|C^m`.

The banked `56.8`-bit deficit is exactly `C^m/B = 2^{66.8}/2^{10}` — the wall's whole difficulty is the
ratio between the two sides of this binomial.

## 2. Theorem 91 — the no-go: the coherent core is 26.4 bits over budget **[P + M]**

**The `ν = 0` stratum is irreducibly positive.** If a coset's orbit never enters the middle third, every
one of its `m` factors is positive, so `σ_c > 0`. There is **no cancellation available within this
stratum, at any prime, ever** — it is a sum of positive reals.

Its mass is `Σ_{c:ν(c)=0}σ_c ≈ |G|·α^m` (expectation `= |G|(∫_{\text{out}}f)^m`; measured `5939.2` vs
predicted `6102.9` at `p = 20161`, `97\%`). At the critical rung:

> **`α^m = 1.218^{128} = 2^{36.4}` per coset, against a per-coset budget `B = 2^{10}`:
> the coherent core overshoots by `26.4` bits.**

> ### **NO-GO. Any proof strategy that bounds the strata independently — stratify by `ν`, then apply the
> triangle inequality; or control `|σ_c|` on level sets separately and sum — cannot prove the wall. Its
> best possible output is `α^m`, which is `26.4` bits too large. The wall's truth REQUIRES cancellation
> between strata of opposite parity, and no argument that discards the alternation can reach it.**

This kills, in one line, the natural continuation of the sweep's new lead: Bourgain–Konyagin–Shparlinski
and Cilleruelo–Garaev bound *positional clinging within level sets*, which is exactly stratum-wise
information. They are real per-prime theorems and remain the best available structural input — but by
Theorem 91 they cannot, alone, deliver the wall. Their use must be as an ingredient inside an alternating
argument, not as a substitute for one.

**Measured cancellation between parities [M]** (`u = 16`):

| `p` | even-`ν` total (`+`) | odd-`ν` total (`−`) | true total | cancellation factor |
|---|---|---|---|---|
| 3889 | `+1895.1` | `−2062.1` | `−167.0` | `11.3×` |
| 9377 | `+5599.4` | `−5423.4` | `+176.0` | `31.8×` |
| 20161 | `+11722.7` | `−10872.7` | `+850.0` | `13.8×` |

The two parities are nearly equal and opposite; the entire answer is their difference.

## 3. Theorem 92 — the requirement, priced **[P]**

The stratum masses `|G|\binom{m}{ν}β^να^{m−ν}` peak at `ν ≈ mβ/(α+β) ≈ 0.152m ≈ 19` (at `m = 128`), with
peak mass `≈ 2^{63}` per coset. The wall demands the alternating sum collapse this to `≤ 2^{10}`:

> **`53` bits of relative cancellation across the middle-third strata, per prime.** In the equidistributed
> model the collapse is exact (`(α−β)^m = 1`, an identity). **The wall is precisely the statement that the
> binomial cancellation across middle-third strata survives per-prime to within `10` bits.**

**The well-posed target this suggests.** Cancellation of an alternating sum is normally proved by an
involution. What would suffice: an (approximate) map `ι : G → G` with `ν(ι(c)) = ν(c) ± 1` and
`|σ_{ι(c)}| ≈ |σ_c|` — pairing each coset against one of opposite parity and comparable magnitude.
Multiplication cannot do it (it moves all `m` orbit points at once, changing `ν` unpredictably), so `ι`
must be non-multiplicative — which is why no character-theoretic tool has reached it (consistent with the
sign being provably not a character). Constructing or obstructing such a near-involution is the sharpest
concrete problem the program now has.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves.

**Proved [P]:** Thm 90 (`α−β = 1`, `α+β = C`; the alternating-binomial decomposition of the coset sum,
and the recovery of the `56.8`-bit deficit as `C^m/B`); Thm 91 (the `ν=0` stratum is positive with no
internal cancellation; mass `α^m = 2^{36.4}`; **the no-go against all stratum-independent proofs, 26.4
bits**); Thm 92 (peak stratum `≈2^{63}`, requirement `53` bits of relative cancellation).

**Measured [M]:** the constants to ten decimals; even/odd parity totals and their `11–32×` cancellation
at three primes; `ν=0` mass matching prediction to `97\%`.

**Not claimed:** that the equidistributed model's stratum masses are exact per-prime (they are
expectations; measured to `97\%` at `u=16`, and the *identities* `α±β` are exact regardless); that the
near-involution exists (it is proposed as the target, with the obstruction to multiplicative constructions
noted); any bound on the alternating sum — the wall stands.

**Method note.** Attacking sign coherence directly gave the round's best result in a form I did not
expect: not a bound but a **no-go**. The coherent core — the cosets whose orbits avoid the middle third
entirely — is provably positive, provably `26.4` bits over budget, and provably beyond the reach of any
argument that treats level sets one at a time. That retires a whole class of strategies, including the
obvious way to use the sweep's newest and best per-prime theorems. Knowing which proofs *cannot* work is
worth more than another failed attempt at one that can't: the program now knows its proof must be
alternating, must pair opposite parities, and cannot be multiplicative — three constraints that did not
exist this morning.
