# Decoding the non-block PTE solutions: one orbit, trivial stabiliser — the signature of a sporadic, not a second family

*2026-07-27. Unfinished business: the census found 32 non-block disjoint PTE pairs at
`n=32, p=1153, w=4, a=10`, and the first attempt to decode them was OOM-killed. The milestone rests
on "the blocks are the only structured family", and the Kurlberg–Rudnick cat-map precedent says a
second symmetry is exactly how random-wave statistics fail. So this matters. Script:
`experiments/decode_nonblock_pte.py`.*

---

## 1. The discriminator: stabiliser size, not orbit count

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

## 4. What this does and does not settle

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
| whether the family recurs across primes | **[PENDING]** — the decisive test |
| that a second family would raise `Λ_max` | **[FALSE]** — it must *accumulate*, per `MILE.PTE` |
