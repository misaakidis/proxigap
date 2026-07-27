# Decoding the non-block PTE solutions — the 14-prime verdict: **neither chance nor a universal construction**

> ## `[READ THIS FIRST — the settled state, 2026-07-27]`
> The decisive test named in §3 has run: fourteen window primes at `n=32, w=4, a=10`, with the null
> derived and written down **before** the numbers were looked at (`METHOD.NULL.FIRST`). §7 has the
> table. The one-line verdict:
>
> | hypothesis | prediction (14 primes) | observed |
> |---|---|---|
> | **chance** (random syndromes) | `1.34` primes with an orbit; `P(X≥8) = 1.4×10⁻⁶` | **refuted** |
> | **universal construction** | `14/14` | **refuted** |
> | **conditional family** | some `p` yes, some no, density bounded away from `0` and `1` | `8/14` |
>
> Two earlier verdicts in this note — *"sporadic"* (§4) and *"construction"* (the old retraction
> header) — were **both** stated before their nulls and are **both withdrawn**. What replaces them is
> not a third theory but a **measurement plus a derived next test** (§8): the family is real and
> conditional, and what the condition on `p` is remains **to be derived, not guessed**.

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

Running `n = 32, w = 4, a = 10` across the first fourteen window primes; `C(32,10) = 6.45×10⁷`
combinations per prime. **`[RESOLVED]` — see §7.**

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


## 5. `[THE STATE — (a) resolved in §7, (b) and (c) unchanged]`

**(a) A second family exists and it is conditional on `p`.** Resolved by the sweep; §7.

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
| the non-block family recurs at 8/14 primes, one orbit each | **[MEASURED]** §7 |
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

### And what the object itself says, when computed rather than theorised (at `p=1153`)

For the `p = 1153` solution, `σ_A − σ_B` has degree **exactly 5** — the maximum the PTE bound
`a − w − 1` permits — with a single root in `F_p` (`208`) which is **not** in `μ_n`. `e₁…e₄` agree
by construction; `e₅…e₁₀` all differ. That is what a *generic* element of the constraint set looks
like: saturating the degree bound, no rational structure. It is evidence *against* a construction,
and it points the opposite way from the `4/4` recurrence. **The two readings are in tension and the
prime sweep is what resolves them.**

---

## 7. `[RESOLVED]` The fourteen-prime sweep — null first, then the numbers

*Script: the driver over `experiments/decode_nonblock_pte.py`; the exact null is Part 0 of
`experiments/nonblock_pte_cross_prime.py`.*

### 7.1 The null, written before the data

Under the chance model the `w` syndrome coordinates of a random `a`-subset are uniform on `F_p^w`,
so the expected number of disjoint matching **pairs** is `G = C(n,a)·C(n−a,a)/(2p^w)` and, since
dilation acts freely on generic solutions, the expected number of **orbits** is `λ_p = G/n`. With
`n=32, w=4, a=10`:

```text
   Σ_p λ_p over the 14 primes            =  1.499
   E[# primes with ≥1 orbit]  = Σ (1−e^{−λ_p})  =  1.342
```

The count is Poisson-binomial with those `14` success probabilities, so **before looking**:
`P(X≥4) = 2.9×10⁻²`, `P(X≥6) = 4.2×10⁻⁴`, `P(X≥8) = 1.4×10⁻⁶`.

### 7.2 The data

| `p` | `λ_p = E[orbits]` | non-block pairs | orbits | orbit sizes |
|---|---|---|---|---|
| 1153 | 0.369 | 32 | 1 | `[32]` |
| 1217 | 0.297 | 32 | 1 | `[32]` |
| 1249 | 0.268 | 32 | 1 | `[32]` |
| 1409 | 0.165 | 16 | 1 | `[16]` |
| 1601 | 0.099 | 0 | 0 | — |
| 1697 | 0.079 | 0 | 0 | — |
| 1889 | 0.051 | 16 | 1 | `[16]` |
| 2017 | 0.039 | 0 | 0 | — |
| 2081 | 0.035 | 0 | 0 | — |
| 2113 | 0.033 | 0 | 0 | — |
| 2273 | 0.024 | 32 | 1 | `[32]` |
| 2593 | 0.014 | 32 | 1 | `[32]` |
| 2657 | 0.013 | 0 | 0 | — |
| 2689 | 0.012 | 32 | 1 | `[32]` |

**`8 / 14`**, against an expectation of `1.34`.

### 7.3 What each hypothesis predicted, and what survives

| hypothesis | prediction | verdict |
|---|---|---|
| **chance** | `1.34` primes; `P(X≥8) = 1.4×10⁻⁶`; likelihood of the exact observed pattern `4.5×10⁻¹⁰` | **`[REFUTED]`** |
| **universal construction** | `14/14`, count a formula in `n` | **`[REFUTED]`** — six primes have none |
| **conditional family** | present iff some arithmetic condition on `p`; density in `(0,1)` | **`[SURVIVES]`** |

Two features of the data do more work than the raw `8/14`:

1. **The excess does not decay.** Chance predicts `λ_p ∝ p^{−4}`, so at `p = 2593, 2689` an orbit
   should appear with probability `0.014, 0.012`. Orbits appear at both. The last four primes alone
   carry `P(≥2) = 1.5×10⁻³`. A chance excess would have to fade as `p^{−4}`; this one does not fade
   at all.
2. **The count is always exactly one orbit**, of size `n` or `n/2` — never two orbits, never zero-
   after-nonzero-at-a-larger-prime. A Poisson process with `λ ≈ 0.3` conditioned on `≥1` would
   already show a second orbit about `15 %` of the time at the small primes; a rigid "exactly one"
   is what a *single* arithmetic object looks like.

> ### `[FINDING]` `NONBLOCK.CONDITIONAL`
> The non-block PTE family at `(n,w,a) = (32,4,10)` is **real and conditional**: it is not a chance
> coincidence (`P ≤ 1.4×10⁻⁶`) and it is not present at every prime (`6/14` absent). It contributes
> **exactly one dilation orbit** when present.

This is the same shape as the other lane's phenomena — their `k₁` vanishes at some primes, and their
swap family is empty at `p = 5441`. Two independent lanes finding *conditional* families rather than
universal ones is itself a datum about the object.

### 7.4 What the condition is **not** — because I checked before proposing one

The obvious guesses die immediately. Every `p` in the window is `≡ 1 mod 32` by construction, and:

```text
   present : 1153 1217 1249 1409 1889 2273 2593 2689
   absent  : 1601 1697 2017 2081 2113 2657
   p mod 64 :  present {1,1,33,1,33,33,33,1}   absent {1,33,33,33,1,33}
```

`p mod 64` does **not** separate them; neither does `p mod 3, 5, 7` (both classes hit both residues).

**And here is why I am not going to fit a congruence at all.** Sweep every modulus `m ≤ 2000` and ask
which ones separate the present set from the absent set:

```text
   moduli 2..1999 separating the 8 from the 6 :  1875 of 1998,  smallest m = 23
```

Of course they do — `14` points in `m` residue classes are separated by almost any `m ≥ 23` for
purely combinatorial reasons. **A congruence hypothesis is unfalsifiable at this sample size**, so
any modulus I "found" would be a fit to noise, and reporting one would be exactly the error §6
records. The way out is not more primes (each costs `C(32,10)` combinations and would raise the
bar only logarithmically); it is to identify the **object** whose splitting behaviour the condition
describes. That is §8.

## 8. `[DERIVED]` The next test, and why it is the right one

### 8.1 The dichotomy for a *fixed* exponent pair

Fix `A, B ⊂ Z/n` disjoint, `|A|=|B|=a`, and put over `Z[X]`

```text
   f_r(X)  =  Σ_{i∈A} X^{ri}  −  Σ_{i∈B} X^{ri} ,       r = 1..w.
```

A non-block pair at `p`, with `h` a primitive `n`-th root of unity mod `p`, is exactly
`f_r(h) ≡ 0 (mod p)` for all `r`. For a **fixed** `(A,B)` there are only two regimes:

* **(i) identity** — `Φ_n | gcd(f_1,…,f_w)` over `Q`. Then `(A,B)` is a PTE pair in `Z[ζ_n]`, hence
  a solution at **every** `p ≡ 1 mod n`. Predicts `14/14`.
* **(ii) accident** — the gcd is `1`, so `R(A,B) := Res(Φ_n, gcd)` is a fixed **nonzero** integer and
  `(A,B)` solves mod `p` only for the finitely many `p | R(A,B)`. Predicts the Poisson null.

`8/14` is neither, so **the pair cannot be both fixed and in one regime**. Either the pair varies
with `p` (a different accident each time, drawn from a set `6×` denser than random syndromes), or it
is fixed and the labelling that made it look different at different primes is not canonical.

### 8.2 The symmetry group this corpus had been under-quotienting

The intrinsic object is a pair of **subsets of `μ_n`**. Exponents exist only after choosing a
primitive `n`-th root `h`; a different choice `h^u` (`u ∈ (Z/n)^×`) relabels every exponent by
`i ↦ u·i`. So the exponent description is well defined only modulo the **affine group**

```text
   i  ↦  u·i + t ,      u ∈ (Z/n)^×,  t ∈ Z/n ,       order  φ(n)·n  =  512  at n = 32.
```

Every orbit count in this note (and in `pte_on_mu_n.py`) quotiented by **translations only**, order
`32`. That is harmless *within* one prime, but it makes cross-prime comparison of representatives
meaningless, because `primitive_root()` hands each prime a different `h`. **This is a derivation, not
a hypothesis: the `u`-action is forced by the definition of the exponent coordinates.**

### 8.3 The test and its null

Compute the **affine-canonical** representative at each of the eight positive primes and compare.
Under regime (ii) the representatives are independent draws from
`C(32,10)·C(22,10)/512 ≈ 8×10¹⁰` affine classes, so the birthday probability over `28` pairs is
`≈ 3×10⁻¹⁰`. Hence, stated before running:

* **any coincidence at all** ⇒ the eight primes carry **one** arithmetic object, and the six absent
  primes are a splitting/Frobenius condition on that object — which is then a *derivable* thing, not
  a pattern to fit;
* **no coincidence** ⇒ eight genuinely distinct solutions, and the open question becomes why the
  *density* of the solution set exceeds the random-syndrome null by `≈6×` without decaying in `p`.

Both outcomes are informative — which is the whole point of fixing the null in advance.
Script: `experiments/nonblock_pte_cross_prime.py`.
