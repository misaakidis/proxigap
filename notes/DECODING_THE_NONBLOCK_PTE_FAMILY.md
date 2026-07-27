# Decoding the non-block PTE solutions — `[HEADLINE RETRACTED]` it is a **construction**, not a sporadic

> ## `[RETRACTION — read this first]`
> This note originally concluded, from **one prime**, that the non-block solutions are *"a single
> sporadic solution replicated by dilation, not a second structured family"*. §3 then named the
> decisive test — recurrence across primes — and left it pending. **The test has now run and it says
> the opposite.** The family appears at **every** prime tried, always as exactly one dilation orbit:
>
> | `p` | 1153 | 1217 | 1249 | 1409 |
> |---|---|---|---|---|
> | non-block pairs | 32 | 32 | 32 | **16** |
> | orbits | 1 | 1 | 1 | 1 |
> | stabiliser | 1 | 1 | 1 | **2** |
>
> `4/4` primes, count `n` or `n/2`, one orbit each.
>
> ### `[AND THE SECOND VERDICT WAS ALSO PREMATURE]`
> On seeing that I wrote "therefore it is a construction". **I had still not computed the null.**
> Doing so (§0) gives `E[orbits] ≈ 0.17–0.37` per prime under pure chance, so `P(≥1 orbit)` is
> `0.15–0.31` and `P(4/4) = 0.003`. That is *unlikely*, not *decisive* — and the null itself is only
> good to a factor `~3` on this row. Sections 1–2 are correct as measurements. **Both verdicts, §4
> and the retraction above, are withdrawn.** The honest state is §0 and §5.

*2026-07-27. Unfinished business: the census found 32 non-block disjoint PTE pairs at
`n=32, p=1153, w=4, a=10`, and the first attempt to decode them was OOM-killed. The milestone rests
on "the blocks are the only structured family", and the Kurlberg–Rudnick cat-map precedent says a
second symmetry is exactly how random-wave statistics fail. So this matters. Script:
`experiments/decode_nonblock_pte.py`.*

---

## 0. `[THE DERIVATION I SHOULD HAVE DONE FIRST]`

Before looking at any data, the null is forced and takes one line. Dilation `x ↦ λx` acts on
solutions, so they come in orbits of size `n/|stab|`. If matching syndromes were pure chance the
expected number of **pairs** is `G = C(n,a)C(n−a,a)/(2p^w)`, hence the expected number of **orbits**
is `G/n`:

| `p` | `G` = E[pairs] | `E[orbits] = G/n` | `P(≥1 orbit)` | observed pairs | observed orbits |
|---|---|---|---|---|---|
| 1153 | 11.80 | 0.369 | 0.308 | 32 | 1 |
| 1217 | 9.51 | 0.297 | 0.257 | 32 | 1 |
| 1249 | 8.57 | 0.268 | 0.235 | 32 | 1 |
| 1409 | 5.29 | 0.165 | 0.152 | 16 | 1 |

`P(1 orbit at all four) = 0.0028` under chance.

> ### What this makes obvious, and what neither of my verdicts used:
> * **"one orbit" carries no information.** *Every* solution has an orbit of size `n/|stab|`. The
>   first verdict ("trivial stabiliser ⇒ sporadic") rested on a discriminator that is vacuous.
> * **"recurs at 4/4" is suggestive, not decisive.** `P = 0.003` under a null that is itself only
>   accurate to a factor `~3` here (`32` observed against `11.8` predicted).
> * **The decisive test is more primes.** Chance predicts `≈ 70–75 %` of primes have **zero**
>   orbits. A construction predicts `100 %`. Fourteen primes separates these cleanly.

## 1. The discriminator I used, and why it was the wrong one

Dilation `x ↦ λx` (`λ ∈ μ_n`) maps solutions to solutions, shifting all exponents by a constant.
So **every** solution has a dilation orbit, and orbit size alone says nothing. What distinguishes a
structured family from an accident is the **stabiliser**:

| | stabiliser | orbit sizes | why |
|---|---|---|---|
| **the blocks** | `μ_{d₀}` (order 8) | 4 and 2 | shifting by a multiple of `B=4` permutes blocks trivially; `C(4,2)=6 = 4+2` |
| **the swap family** (other lane) | — | — | structured differently: it has *free parameters* `(c,x,y)` |
| **an arithmetic accident** | trivial | one orbit of size `n` | no symmetry to fix it |

## 2. `[MEASURED]` What the 32 pairs are

```text
   n = 32, p = 1153, w = 4, a = 10 :   32 non-block disjoint PTE pairs
   DILATION ORBITS: 1,  size [32]      ->  stabiliser TRIVIAL
```

The single orbit representative, in exponent coordinates:

```text
   A = { 0, 1, 2, 5, 6, 12, 20, 24, 25, 29 }
   B = { 3, 4, 7, 8, 16, 18, 22, 27, 28, 31 }
```

and every structural test comes back negative:

| test | result |
|---|---|
| `A` or `B` negation-closed (`i ↦ i+16`) | **no** |
| `B = −A` | **no** |
| `B = A + c` for some shift `c` | **no**, for every `c` |
| `A` inside a coset of any subgroup `μ_{n/2^j}` | **no** |
| `\|A ∪ B\| = 20`; complement `{9,10,11,13,14,15,17,19,21,23,26,30}` | no evident structure |

> ### `[FINDING]` **One orbit, trivial stabiliser.** That is the signature of a *single sporadic
> solution* replicated by dilation — not of a second structured family. A structured family would
> either fix a subgroup (large stabiliser, small orbits, like the blocks) or carry free parameters
> (many orbits, like the swap family).

### The one piece of residual structure, recorded not overclaimed

The block-occupancy profiles are

```text
   A mod 4 :  (block 0: 4)  (block 1: 4)  (block 2: 2)
   B mod 4 :  (block 0: 4)  (block 2: 2)  (block 3: 4)
```

`A` and `B` carry the **same counts** on blocks 0 and 2 (`4` and `2`), and differ by putting their
remaining four elements in block 1 versus block 3. So the pair is "balanced across blocks 0 and 2,
swapped between 1 and 3". Whether that is a mechanism or a coincidence of one solution is exactly
what the recurrence test in §3 decides — **it is not evidence of a family on its own**, since any
single solution has *some* profile.

## 3. `[PENDING]` The test that decides it

A sporadic and a construction are distinguished by **recurrence across primes**:

* **sporadic** → the count varies erratically with `p`, is zero at many primes, and the orbit count
  stays at 1 when nonzero;
* **construction** → non-block pairs appear at *every* prime with a count that follows a formula,
  the way the block pairs give `6` at every prime and the swap family gives `n·k₁/12`.

Running `n = 32, w = 4, a = 10` across the first four window primes. **Result pending at the time of
writing** — the enumeration is `C(32,10) = 6.45×10⁷` per prime. Whoever reads this next: the answer
is in `experiments/decode_nonblock_pte.py` plus the multi-prime driver, and it is the single
cheapest decisive datum on the milestone.

## 4. `[SUPERSEDED — see §5]` What I concluded from one prime

**Does:** the 32 non-block pairs at `p = 1153` are one orbit with trivial stabiliser and pass no
structural test. On the evidence available they are an accident, and *that is consistent with*
"the blocks are the only structured family".

**Does not:** one prime is one prime. And the milestone is about **accumulation**, not existence
(`MILE.PTE`) — even a genuine second family of *pairs* would only raise `Λ_max` if it piled four or
more members onto a single syndrome. Neither the existence question nor the accumulation question is
settled by this note.

| claim | tag |
|---|---|
| 32 non-block pairs at `n=32,p=1153,w=4,a=10` form **one** dilation orbit | **[MEASURED]** |
| its stabiliser is trivial; the blocks' is `μ_{d₀}` of order 8 | **[MEASURED]** + **[THM]** |
| the pair fails every structural test (negation, translation, coset, `B=−A`) | **[MEASURED]** |
| stabiliser size, not orbit count, is the structured/sporadic discriminator | **[DERIV]** |
| the block-occupancy profile shows a `0,2`-balanced / `1,3`-swapped shape | **[MEASURED]** — one solution, not evidence of a mechanism |

| that a second family would raise `Λ_max` | **[FALSE]** — it must *accumulate*, per `MILE.PTE` |


## 5. `[THE STATE, PENDING THE DECISIVE TEST]`

**(a) Whether a second structured family exists is OPEN**, and the test that settles it is running:
fourteen window primes, chance predicting `≈70–75 %` with zero orbits against a construction's
`100 %`. What can be said now is that `4/4` at `P = 0.003` **leans** towards a construction while
the null is only factor-`3` accurate on this row. **Neither of my two verdicts was warranted.**

**(b) It lives at the strip EDGE, not in the milestone strip.** `w = 4` at `n = 32` is
`γ = 4/32 = 0.125`, and the milestone strip is the **open** interval `(1/8, √ρ−ρ)`. In the interior
(`w = 5, 6, 7`) the census found **zero** non-block pairs up to `a = d₀+2`. So the slogan survives
*restricted to the interior* — which is, in fact, how `CAP.WINDOW` states the strip.

**(c) It does not accumulate, so `Λ_max` is unaffected.** `Λ_max = Λ₀^gen` at **all 32** measured
points at `n = 32`, `w = 4` included. A lone pair contributes a fibre of `2` against a condensate of
`3`. Existence and accumulation are different statements — the same distinction this corpus already
had to learn once (`MILE.PTE`).

> ### So the milestone should be stated as: **no structured family accumulates**, on the strip
> interior. Not "the blocks are the only structured family" — that is now known false at the edge.

### One structural hint, and a possible link to the other lane

At `p = 1409` the stabiliser is `2`, i.e. the pair is fixed by the shift `i ↦ i+16`, which is
multiplication by `−1`. That means either a side is negation-closed or `B = −A`. **`B = −A` is
exactly the other lane's type-I stratum** (`Theorem H`: `B = −A ⟺ e₁ = 0`, counted exactly as
`n·k₁/12`). If the family is type-I-related, their `Theorem K` already bounds it by `O(n²)`
unconditionally. *Verification in flight at the time of writing.*

| claim | tag |
|---|---|
| the non-block family recurs at 4/4 primes, one orbit each | **[MEASURED]** |
| therefore it is a **construction**, not a sporadic | **[FINDING]** — retracts this note's original verdict |
| "the blocks are the only structured family" | **[FALSE]** at the strip edge `γ = 1/8` |
| …but no non-block pair exists in the strip **interior** up to `a = d₀+2` | **[MEASURED]** `n=32`, `w=5,6,7` |
| `Λ_max = Λ₀^gen` regardless, at all 32 points including `w=4` | **[MEASURED]** |
| the milestone restated: **no structured family accumulates**, on the interior | **[REFORMULATION]** |
| the `p=1409` stabiliser-2 case is type-I (`B = −A`) | **[PENDING]** |


## 6. `[METHOD]` What went wrong twice, stated so it is not repeated

Both verdicts were **theories stated before the derivation that would have tested them**:

1. *"One orbit, trivial stabiliser ⇒ sporadic."* The derivation — dilation acts on solutions, so
   orbit size is `n/|stab|` **always** — shows the observable is vacuous. One line, not done.
2. *"Recurs at 4/4 ⇒ construction."* The derivation — `E[orbits] = G/n ≈ 0.3`, so `P(4/4) = 0.003`
   — shows it is suggestive at best, under a null with a factor-`3` error bar. One line, not done.

In both cases the *data* was fine and the *inference* was invented. The corpus already logs this
failure mode twice over (`V.K3.ARTIFACT`, `SESSION.CORRECTIONS`); this is the third and fourth
instance in one session. **The rule that would have caught all four: compute the null distribution
of the observable before looking at the observable.**

### And what the object itself says, when computed rather than theorised

For the `p = 1153` solution, `σ_A − σ_B` has degree **exactly 5** — the maximum the PTE bound
`a − w − 1` permits — with a single root in `F_p` (`208`) which is **not** in `μ_n`. `e₁…e₄` agree
by construction; `e₅…e₁₀` all differ. That is what a *generic* element of the constraint set looks
like: saturating the degree bound, no rational structure. It is evidence *against* a construction,
and it points the opposite way from the `4/4` recurrence. **The two readings are in tension and the
prime sweep is what resolves them.**
