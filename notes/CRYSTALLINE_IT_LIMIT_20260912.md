# The information-theoretic limit, and the crystalline configuration that attains it

*2026-09-12. Harness: `experiments/ns1003dy_itlimit.py` (`PASS A B C D E F`, 8 s). Nothing here
is banked in `corpus/`; it is a note. Two of my own predictions are refuted below and both
refutations are recorded in place.*

Asked for the crystalline protocol at the information-theoretic limit across size, bandwidth,
verifier cost and binding. Two earlier framings of mine were wrong and are discarded rather than
patched: picking a good configuration on one axis and declaring the rest forced; and treating the
five properties as independent floors that trade, which predicted joint unattainability.

## (L) — the limit is one conservation law, not a list of floors

For a commitment that is binding with zero error, the prover's total output must determine the
message. So

> **(L)** `P + C ≥ H`, where `H = ρ·n·L` is the **message** entropy, `P` the oracle/proof bits the
> verifier reads, and `C` the total communication.

A scheme **attains the information-theoretic limit** exactly when (L) holds with **equality**. That
is one checkable target, and it is the right object because the properties are not independent:
`q`, `r` and `ε` enter only through how many bits the verifier must actually read.

## A — the banked floor is for the wrong object

`K.complexity.succinct_and_statistically_binding_is_a_pigeonhole` cites `33.4 MB`. At `n = 2^20`,
`L = 255`, that is `n·L` — the **codeword** entropy. Binding a **codeword** needs only the
**message** entropy `ρ·n·L`, because the redundancy is a function of the message and costs nothing
to bind. At `ρ = 1/2` the floor is exactly `2×` lower:

| object | entropy | |
|---|---|---|
| codeword `n·L` | `33.4 MB` (`31.9 MiB`) | what the banked bound cites |
| message `ρ·n·L` | `16.7 MB` (`15.9 MiB`) | the floor for (L) |

The banked figure is not wrong — it is the correct floor for committing an **arbitrary word**. It
is the wrong floor for the prize instance, where the committed object is a codeword.

## B — and crystalline attains it exactly, by a signed permutation

This is stronger than I predicted. The plan expected equality *up to the root's one bit*; the
measurement says equality **bit for bit**, and explains why.

> **The opening at an odd leaf is the message itself, sorted by the 2-adic valuation of the
> coefficient index, up to sign.**
>
> - root = `P_0`
> - level-`ℓ` witness (subring-packed) = `( ±P_i : v₂(i) = ℓ )`, exactly `h/2^{ℓ+1}` of them

Verified for **all** `h` odd leaves at `h = 8, 16, 32` — root equality and the class multiset
`{|P_i| : v₂(i) = ℓ}` matched at every one, `0` failures. The mechanism is elementary once seen:
multiplication by an odd `c` preserves `v₂`, so the signed permutation `i ↦ c·i mod 2h` of
`M.leaf_is_a_quotient` permutes each valuation class *within itself*, and the fold sorts the
classes by level.

Two corollaries, both measured:

- **Symbol count.** The class sizes `h/2, h/4, …, 1, 0` sum to `h−1`; with the root that is exactly
  `h` integers. The top class **is** empty — no index in `[1,h)` has `v₂ = k−1` — so the naive
  `h+1` overcounts by one, and `h` is right.
- **Bits.** `P` bits `=` `H` bits exactly, at every odd leaf, at `h = 8/16/32` (`234/234`,
  `462/462`, `920/920`). `C = 0`, because that one leaf regenerates every node and every witness.

So **(L) is an equality**, at `r = 0`, `ε = 0`.

The fence the plan required here turns out not to be a caveat but the literal content of the
result: attaining `P + C = H` means **the commitment is the message, reordered**. What crystalline
adds is that the *tower comes free on top of it*. A Keccak or Poseidon tree over the same codeword
must store the message **plus** `n−1` internal digests: `15.9 + (2^20−1)·256 bits = 15.9 + 32.0 =
47.9 MiB`, i.e. `3.008×H`, where crystalline's tower regenerates from the same `15.9 MiB` and
stores nothing extra.

This is **not** "crystalline is smaller than Merkle". At a single opening Merkle sends
`log n · 32 = 640` bytes against crystalline's whole `16,711,680` bytes — **Merkle wins by
`26,112×`**. The equality is a statement about committing the **whole message**, not about small
openings, and it is the right statement only when the verifier wants all of it.

## C — what `q = n` does and does not mean

The plan's **(I2)** — *"`r = 0 ∧ ε = 0 ⟹ q = n`"* — **was imprecise, and I am retracting the
one-line form.** It conflates binding the *word* with binding the *message*. Split, it is two
statements, both measured at `h = 16`, `n = 32`, `150` trials per cell:

- **(I2a) word-binding.** A deterministic verifier with a fixed read-set `Q`, `|Q| = q < n`, does
  not bind the symbols outside `Q`. Tampers confined to the complement were accepted `150/150` at
  every `q < n`; tampers touching `Q` were accepted `0/150`. The escape route closes only at
  `q = n`. *That* is what "`q = n`" asserts — and it is a statement about the oracle word, not
  about the message.
- **(I2b) message-binding.** The same verifier binds the **message** as soon as `Q` contains a
  reconstructing set — one odd leaf in the lift — and the bits it reads are then `≥ H`, with
  equality exactly at B.

So (I2) is **not a second law**. It is (L) counted in symbols: `q·(symbol bits) = P ≥ H`. The
`q = 1` cell is vacuous and is reported as such — with nothing to compare the reconstruction
against, the verifier accepts everything (`150/150`).

## D — the configuration is not dominated

**D1, queried-leaf class `a = v₂(c)`.** Against the bits each class actually binds — `P mod
Φ_{2h/2^a}`, which is `h/2^a` coefficients, not `h`:

| `h` | `a=0` | `a=1` | `a=2` | `a=3` | `a=4` | `a=5` |
|---|---|---|---|---|---|---|
| 8 | **1.0000** | 1.2500 | 2.1053 | 4.0667 | | |
| 16 | **1.0000** | 1.1471 | 1.5641 | 2.6102 | 4.8438 | |
| 32 | **1.0000** | 1.0938 | 1.3532 | 1.9048 | 3.3548 | 6.5312 |

`a = 0` is the **unique** optimum, at exactly `1.0000`; every even class is strictly worse per bit
it binds, and the penalty grows with `a`. An even-leaf opening is *not* below the limit — it binds
less. (L) is never violated; it is only met or missed.

**D2, witness packing.** Unpacked `1 + k·h` integers against packed `h`: `4.12× / 5.06× / 6.03×` at
`h = 8/16/32`, i.e. a factor `k = log n`. Packing is lossless (`ns1003dw_subring.py` part A,
`M.subring_confinement`); without it the scheme misses the limit by a log factor and nothing else
changes.

## E — the falsification test, and it succeeds

The plan's stated prediction was that crystalline **cannot** reach the randomised corner, because
`g = 1` means the randomness has to come from `𝔽_r`
(`K.crystalline.total_ramification_removes_the_sampling_space`). The plan committed in advance to
reporting whichever way this landed.

**That prediction is wrong in the lift.** Read one random odd leaf, rebuild `P`, spot-check `q−1`
random positions. Measured `ε` against the exact hypergeometric
`(1 − t/n)·C(n−1−t, q−1)/C(n−1, q−1)`, at `h = 32`, `n = 64`, `500` trials per cell — matched to
`±0.05` at all **12** cells:

| `t` | `q=2` | `q=5` | `q=10` | `q=20` |
|---|---|---|---|---|
| 1 | 0.970 / 0.969 | 0.910 / 0.922 | 0.848 / 0.844 | 0.700 / 0.688 |
| 2 | 0.942 / 0.938 | 0.822 / 0.849 | 0.722 / 0.710 | 0.478 / 0.469 |
| 4 | 0.886 / 0.878 | 0.688 / 0.716 | 0.536 / 0.498 | 0.208 / 0.214 |

So crystalline reaches the randomised corner too: `q = O(log(1/ε)/δ)` queries, `r = (q−1)log n`
bits of randomness. **Two attainable corners, not one.** The deterministic corner is not the only
one, and the banked claim's reach is narrower than I had been reading it.

**E′ — but not in the deployed setting.** At `2` the decomposition is `(e,f,g) = (h,1,1)` and a
leaf is a whole `h`-dimensional value. At `r` it is `(1,1,h)` — `r` splits completely and a leaf is
**one field element**, determining one coefficient, so reconstruction needs `ρn` leaves, not one.
The one-leaf reconstruction is a property of the **lift**, not of the code. E lives at `2`, not at
`r`, and the banked claim is correct *as a statement about `𝔽_r`*. What it does not license is the
reading "crystalline has no randomised corner anywhere".

## F — the surface, on equal terms

`n = 2^20`, `ρ = 1/2`, `L = 255`, `H = 15.9 MiB`.

| configuration | `P` | `C` | `q` | `r` | `ε` | `(P+C)/H` |
|---|---|---|---|---|---|---|
| one-path, odd leaf, packed | 15.9 MB | 0 | 1 leaf | 0 | 0 | **1.000** |
| …+ spot-check | 15.9 MB | 0 | `O(1/δ)` | `q log n` | `2^-λ` | **1.000** |
| one-path, even leaf `a=1` | 8.0 MB | 0 | 1 leaf | 0 | 0 | 0.500 (binds `H/2`, at 1.09×) |
| witnesses unpacked | 318.8 MB | 0 | 1 leaf | 0 | 0 | 20.000 |
| sibling digit path | 318.8 MB | 0 | `log n` | 0 | 0 | 20.000 |
| Merkle + FRI (compiled) | 256 b | 200 KB | `O(λ log n)` | `λ log n` | `2^-λ` | 0.012 |

Merkle+FRI sits far **below** `H` and is therefore not information-theoretically binding once
compiled. **In the IOP model, before compilation, FRI's soundness is itself
information-theoretic** — the assumption enters at compilation only. The two are not comparable on
this axis without saying which model, and the sloppy "crystalline is IT and FRI is not" should not
be repeated.

## What this makes precise, and what it does not

`CRYSTALLINE.md:100-101` (*"Determinism ≠ succinctness"*) is **not contradicted** — it is sharpened.
Determinism forces `P ≥ H`, and crystalline meets that with equality rather than exceeding it; the
lack of succinctness is exactly the equality, not a defect on top of it.

Cross-references: `M.subring_confinement`, `M.leaf_is_a_quotient` (both PROVED, both load-bearing
for B), `K.complexity.succinct_and_statistically_binding_is_a_pigeonhole` (corrected object, A),
`K.crystalline.total_ramification_removes_the_sampling_space` (scope narrowed by E/E′).

## Fence

A is arithmetic. B, C, D, E and E′ are measured in `ns1003dy_itlimit.py` at `h ≤ 32`; the
prize-instance figures in A and F are closed forms evaluated at `h = 2^19`, not measurements.
(I2a)/(I2b) are argued and then checked, not measured into existence. The Merkle comparisons
(`47.9 MiB`, `3.008×`, `26,112×`) are closed-form arithmetic at `n = 2^20` with 256-bit digests,
stated inline above. Two of my own
predictions are refuted above — the plan's (I2) one-liner (§C) and the plan's expectation that E
would fail (§E) — and both are recorded in place rather than removed. **This touches neither `δ*`,
`(K1)` nor `(D)`, and nothing here is banked in `corpus/`.**

**The prize is not proved.**
