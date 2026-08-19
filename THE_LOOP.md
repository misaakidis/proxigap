# THE_LOOP
### `√(πn/4) = 2^{3.83}`: the one number the whole prize is made of — what it is, why it is called a loop, why the designers put the target exactly there, and why three separate accountings of it never closed
**2026-08-19, round 345.** Companion to `THE_TORSION.md`, `THE_OBJECTS.md`, `THE_ADDRESS_ROWS.md`
(the vocabulary), `GEOMETRIC_PRIZE.md` §§5, 19 (the frame). Synthesis with citations; no new
claims. Conventions: `n = 256`, `k = 128`, `ε^* = 2^{-128}`, `|𝔽| = p ≈ 2^{255}`, allowance
`ε^*|𝔽| = 2^{127}`.

---

## 1. The number

> ### `\;\text{loop} \;:=\; \sqrt{πn/4} \;=\; \sqrt{π\cdot 64} \;=\; 14.1797 \;=\; 2^{3.8257}.`

Three ways it is written in the corpus, all the same quantity **[cited: R111, HANDOFF §8]**:

| form | value | what it says |
|---|---|---|
| `\sqrt{πn/4}` | `2^{3.8257}` | the Gaussian normalisation of the central binomial |
| `2^{127}/\binom{127}{63}` | `2^{3.8286}` | the allowance against the rung-1 antipodal count *(agrees to `0.003` bits — the anchor the campaign checks first)* |
| `2^{128}/\binom{128}{64}` | `2^{3.826}` | the hypercube on `128` antipodal pairs against its middle layer |

**It is the price of the middle layer.** `\binom{2m}{m} = 4^m/\sqrt{πm}\,(1+O(1/m))`: the
Sperner extremal is not the whole Boolean lattice on the pairs, it is a `1/\sqrt{πm}` fraction
of it, with `m = n/4 = 64`. The adversary is *forced* onto that layer (parity fixes the pair
count), so the loop is exactly what the adversary pays for being concentrated.

**Why 2.85 and not 3.83.** The allowance is `2^{127}`, one bit under the hypercube `2^{128}`,
and the prize's rung sits one slot off centre (`\binom{128}{65}`, not `\binom{128}{64}`):

> `\;2^{127}/\binom{128}{65} \;=\; \underbrace{2^{3.826}}_{\text{loop}} \cdot \underbrace{2^{-1}}_{ε^*\text{'s bit}} \cdot \underbrace{2^{+0.022}}_{65/64\ \text{slot}} \;=\; 2^{2.851}.`

**The margin is the loop minus one bit.** Every "2.85" in the corpus is this line.

## 2. Why "loop"

Statistical mechanics and the saddle-point method: a sum over configurations, evaluated at its
entropy maximum, equals `(\text{total})\times(\text{one-loop fluctuation determinant})`, and
for a binomial the determinant is the Gaussian `\sqrt{πm}`. Higher loops are the
`1 - 1/(8m) + \cdots` corrections — at `m = 64` worth `0.003` bits, which is precisely the
observed agreement between rows 1 and 2 of §1's table. So:

> the crystal is a **Bose condensate** on one mid-dimensional flat; the antipodal family is the
> **saddle**; and `ε^*` sits at *one-loop above the saddle* **[cited: GEOMETRIC_PRIZE §2, §5;
> INSIGHTS #1]**. The prize's physics-form question: **is the semiclassical expansion of the
> fold instanton one-loop exact?** — i.e. does anything beyond the Gaussian fluctuation of the
> known saddle ever appear? **[cited: GEOMETRIC_PRIZE §5]**

## 3. The design identity: why the target sits exactly there

Not a coincidence, and provably not an approximation **[cited: HANDOFF §8, R318-B/C]**:

> `\;\sum_{j}\binom{127}{j} \;=\; 2^{127} \;=\; ε^*|𝔽| \;=\; 2^{\#\text{free antipodal pairs}}.`

The error target **equals the total mass of the antipodal construction**, exactly — the
allowance is denominated in 2-torsion units. The best attack is one *layer* of that lattice;
the target is the *whole* lattice, one bit trimmed. Hence:

- the adversary's shortfall is exactly the layer-to-lattice ratio: **the loop**;
- there is *nothing on the other side of the identity* — no slack to be found by better
  bookkeeping of the same construction, which is why every attempt to close the gap by
  re-accounting failed (§4);
- and the availability law makes it critical: the rung-2 family is
  `2^{n/2}/\sqrt{πn/4} = 2^{124.17}` against `2^{127}`, so **`n = 256` is the last power of
  two at which the answer sits where it does** (the threshold is `n ≥ 2(\log_2|𝔽| - λ) +
  \log_2(πn/4) = 261.65`) **[cited: R111, THE_REDUCTION §2]**.

## 4. Three accountings, one number, none closed

| value | whose accounting | fate |
|---|---|---|
| **3.83** | the loop itself (`\sqrt{πn/4}`) — the raw layer-to-cube ratio | the constant; not a margin by itself |
| **2.85** | the crystal margin at the prize's rung (`2^{127}/\binom{128}{65}`) | **the live number** — RSD closes with it (`2.8435`), and it is T4's margin today |
| **3.32** | the *vacuum residual* of the R216–272 packing route — R269 identified it as the central-binomial fluctuation determinant, "the campaign's one-loop ghost" | **route-specific; superseded** (R303 §3): the R287–302 route never packs completions, so it never incurs this term |

> ### Three separate accountings of the same fluctuation, differing by which construction they
> price, and **none of them closed** — because the design identity of §3 says there is nothing
> on the other side. The loop is not an error term to be beaten down; it *is* the margin, and
> the only way past it is to prove that nothing else reaches the layer. **[cited: HANDOFF §8]**

## 5. Where it recurs — the same constant, six independent derivations

| appearance | the loop's role | round |
|---|---|---|
| **availability law** | the `d = 2` rung misses the allowance by exactly `\sqrt{πn/4}`; `n = 256` is the critical scale | R111 |
| **RSD closure** | `\max_λ N(λ) ≤ 2^{124.1565}` against `2^{127}` — margin `2.8435` bits, robust for all `\log_2 p ≥ 181` | R132 |
| **T4's antipodal pencil** (post-R331) | the bad-`γ` count `\binom{128}{65} = 2^{124.15}`: `1.85`–`3.85` bits under the allowance across admissible `p`, `2.85` at the design point — **the loop survived the R331 correction intact, relocating from class counts to challenge values** | R331, R333 |
| **the knife-edge triad** | crystal margin (one loop), rigidity threshold (`d = 2(s/2)-1`), unit-shell budget (`1.93` vs `1.97`) — the prize sits one loop above every structure found, **three independent ways** | R211 |
| **angular vs radial** | `\log_2 n = 8` bits of angular freedom (which leaf is unmatched) weighed against a Gaussian `\sqrt{πn/4}` of radial freedom (which pairs) | R281 §18 |
| **ternary mass at `w ≈ 64`** | the same local-CLT `\sqrt{}` concentrating the ternary theta on the middle shell — the weight where 287-B's mass sits | R326, R329 |

## 6. What it means for the open problem

The loop is the *entire* safety margin. Both open safety bounds say, in their own coordinates,
that nothing eats it:

- **T4**: no pencil's realized-address count exceeds the antipodal `2^{124.15}` by more than the
  loop — the knife edge, `1.85`–`3.85` bits;
- **T3**: no word's list exceeds the structured ceiling — here the margin is *wide* (`≈ 66`
  bits), because the crystal word dies by parity at rung 2 **[cited: R142, R172, THE_OBJECTS
  §III]**;
- **the seam** (`(H)`/287-B): the named prime supplies no counterfeit torsion that would add a
  new layer at all.

> ### The prize in one sentence: **the target was set one Gaussian fluctuation above the best
> structure, at the last scale where that placement is sharp, and the open question is whether
> the expansion stops at one loop.** Everything else in 345 rounds is bookkeeping around that
> sentence.

## Fences

Synthesis; every row cites its round and inherits its fences. The arithmetic of §1 is hand
arithmetic on the handoff's anchors (`\binom{127}{63} = 2^{123.1714}`, `\binom{128}{65} =
2^{124.1491}`); the `0.003`-bit agreement between the two forms is the campaign's standing
reproduction check. §2's saddle-point reading is the physics gloss of GEOMETRIC_PRIZE, not a
theorem. §3's identity is exact; the availability-law threshold `261.65` uses `\log_2|𝔽| =
255`, `λ = 128`. §4's `3.32` row states the R269 identification and R303's supersession as
routes, not as truths — the `+3.32` remains the correct residual *of the old accounting*.
§5's T4 row uses R331's corrected (bad-`γ`) semantics; the `1.85`–`3.85` spread is the
allowance's variation across `p ∈ (2^{254}, 2^{256})`. No computation was run.

**The prize is not proved.** The loop is `14.1797` — the square root of `π` times sixty-four —
and it is the whole distance between what the adversary can build and what the designers
declared safe.
