# THE PRIZE, RIGOROUSLY — ROUND 63: the elementary cellular automaton is **Rule 60**
**2026-08-15.** R62 put the object in symbolic-dynamics terms — exponents as `m`-bit strings, the
fold as the doubling map, cosets as cylinder sets, the subgroup lattice as a single chain. That is
the structure of exactly one elementary cellular automaton, and naming it makes four of the season's
objects into one classical picture.

> **The automaton is Rule 60**: `a_i′ = a_i ⊕ a_{i−1}` — multiplication by `(1+x)` in
> `A := 𝔽_2[ℤ/n] = 𝔽_2[x]/(x^n−1) = 𝔽_2[x]/((x−1)^n)`, `n = 2^m`. Its space-time from a single seed
> is **Pascal's triangle mod 2**. Verified:
>
> | fact | check |
> |---|---|
> | Rule 60 **is** multiplication by `(1+x)`; **nilpotent of index exactly `n`** | `n = 4…512`, all ✓ |
> | **Rule 90** (`a_i′ = a_{i−1} ⊕ a_{i+1}`) `= x^{−1}(1+x)²` — Rule 60 **squared**, nilpotency `n/2` | ✓ |
> | **the crystal is a row of Pascal mod 2**: `1_{μ_d} = (1+x)^{n−n/d}` exactly | **27/27** |
> | its weight is `2^{s₂(n−n/d)} = d` by **Kummer/Lucas** | 27/27 |
> | `d_min(((1+x)^w)) =` least power of two `≥ n/(n−w)`, and **the crystal is a minimum-weight codeword of its own ideal** | ✓, 8/8 crystal valuations |
>
> **And Rule 90 is the fold.** Over `𝔽_2`, squaring is Frobenius: `f(x)² = f(x²)`. So one Rule-90
> step is one doubling of exponents — R61's fold — and **R61's `α → α²` is literally the statement
> that the fold is a square.** Rule 90's Sierpinski gasket is the fold tower.

---

## 1. Why Rule 60 and not another rule

The additive (`𝔽_2`-linear) elementary CAs are exactly multiplication by a low-degree Laurent
polynomial: Rule 204 by `1`, Rule 240 by `x`, **Rule 60 by `1+x`**, Rule 90 by `x + x^{−1}`, Rule 150
by `x^{−1}+1+x`. Our object picks one of them, and not by taste:

`A = 𝔽_2[x]/(x^{2^m}−1) = 𝔽_2[x]/((x−1)^{2^m})` is a **local** ring whose maximal ideal is `(1+x)`,
nilpotent of index `2^m`. **Its ideal lattice is the chain `((1+x)^j)`, `j = 0…n`** — which is R62
§5's "maximal hierarchy", now realised rather than described. The generator of that chain — the map
that walks down one rung — is multiplication by `(1+x)`, i.e. **Rule 60**.

Measured nilpotency: Rule 60 dies in exactly `n` steps, Rule 90 in exactly `n/2`, for `n = 4` to
`512`. **That is R62 §1's nilpotency, as a cellular automaton.**

## 2. The crystal is a row of Pascal's triangle mod 2

Over `𝔽_2`, `Σ_{j<d} y^j = (y+1)^{d−1}` for `d` a power of two, so with `y = x^{n/d}`:

> **`1_{μ_d} = (1+x)^{n − n/d}`  — exactly.**

Verified at `n = 16, 32, 64, 256` for every `d | n`: **27/27**, together with the weight law

> **`wt((1+x)^t) = 2^{s₂(t)}`** (Kummer/Lucas), and at `t = n − n/d = 2^{m−j}(2^j−1)` the digit sum is
> `j`, giving weight `2^j = d` — **the coset has `d` elements, on the nose.**

So the season's crystal family is not merely *like* Pascal's triangle mod 2; **the crystals are its
rows**, indexed by `(1+x)`-adic valuation `n − n/d`, and their sizes are Kummer's carry count.

## 3. The crystal is extremal for Rule 60

Exhaustive minimum-distance computation over the ideals `((1+x)^w)` in `A` gives the law

> **`d_min(((1+x)^w))` = least power of two `≥ n/(n−w)`** (verified at every tested `(n,w)`),

and at a crystal valuation `w = n − n/d` this is exactly `d`, which is exactly `wt((1+x)^w)`:

> **the crystal is a minimum-weight codeword of the Rule-60 ideal it generates** — 8/8 crystal
> valuations at `n = 16, 32`.

**A guess refuted by this computation.** I first conjectured `d_min = d₀(w)` = the least power of two
*exceeding* `w`, which would have identified the season's central quantity with a Rule-60 minimum
distance. **It is false** — at `n = 16, w = 8` the true `d_min` is `2`, not `16` — and the correct law
is the one above. `d₀` is a statement about the band `[1,w]` over `𝔽_p`; the valuation `w` here is a
different index, and the two must not be conflated.

## 4. Rule 90 is the fold

`Rule 90 = x^{−1}(1+x)²`, verified against the CA definition at `n = 8, 16, 32, 64`. Over `𝔽_2`
squaring is the Frobenius, `f(x)² = f(x²)`, so **one Rule-90 step is one doubling of exponents** —
R61's fold. Hence:

- R61's law `α → α²` is the statement that **the fold is a square** in the group algebra;
- R61's finding that **cosets are the fixed points** is the statement that `1_{μ_d}` is a power of
  `(1+x)`, hence carried to another such power by Rule 90 rather than destroyed;
- Rule 90's **Sierpinski gasket** is the fold tower.

The Rule-60 space-time from a single seed, printed in the script, is the picture: rows `t` with
`s₂(t) = j` have weight `2^j`, and the rows `t = n − n/d` are exactly the crystals.

## 5. Where this picture stops — and what that tells us

**The Rule-60 picture is exact for the crystal combinatorics and says nothing about the mod-`p`
sporadics**, for a reason worth stating precisely:

| | `𝔽_2[ℤ/2^m]` | `𝔽_p[ℤ/2^m]`, `p ≡ 1 mod n` |
|---|---|---|
| structure | **local**: one maximal ideal `(1+x)`, nilpotent of index `n` | **split semisimple**: a product of `n` copies of `𝔽_p`; the DFT diagonalises it |
| ideals | a **chain** of length `n` | a **Boolean lattice** of `2^n` idempotent-generated ideals |
| nilpotents | everything but the units | **none** |
| our objects | the fold tower, the crystal, Rule 60 | the band `p_r = 0`, the syndrome, the sporadics |

Over `𝔽_2` every element of valuation `t` is `(1+x)^t` times a unit, so **there is nothing exotic to
find there** — no non-coset can hide in the local picture. The sporadics of R50/R51 live entirely in
the semisimple picture, where the band condition is a vanishing of specified coordinates.

> **The prize is the interaction of a local ring at `2` with a semisimple ring at `p`.** The crystal
> is the small set of elements that are structured for both: a power of `(1+x)` in the local picture
> and a character-comb in the semisimple one. That is the same tension the programme has recorded as
> *"Galois (odd, rigid) versus fold (2, rigidity-free) — a proof must make them interact"*, now with
> both sides named as rings and the crystal identified as their intersection.

## 6. What it buys

1. **A closed form for every crystal quantity.** `1_{μ_d} = (1+x)^{n−n/d}`, `wt = 2^{s₂(t)}`,
   `d_min = ` least 2-power `≥ n/(n−w)`. Any count over the coset family is now a statement about
   binary digit sums, i.e. about Pascal mod 2 — where exact asymptotics (Stolarsky–Harborth, the
   `n^{log₂3}` gasket count) are classical. **The "Stirling defect" and the binomials `C(u−1, ρu)`
   the season keeps meeting are Pascal-mod-2 arithmetic.**
2. **A precise statement of what the 2-side cannot do.** §5: the local picture has no exotic
   elements, so no purely 2-adic/CA argument can decide the mod-`p` residue. That closes a direction
   before it is spent — the same service R59 §4 did for the metric world.
3. **The next question, sharpened.** The open residue is: *which elements of the semisimple algebra
   `𝔽_p[ℤ/2^m]` with `w` prescribed vanishing coordinates are NOT supported on a subgroup?* In Rule-60
   language: which band-vanishing sets fail to be `(1+x)`-powers. R-C answers it in characteristic
   zero; R50/R51 show the answer changes mod `p`.

## 7. Fences

§1's identification of Rule 60 with multiplication by `(1+x)` and the nilpotency indices are verified
exhaustively over the stated `n`; the classification of additive ECAs is quoted from general
knowledge and not checked at source. §2's identity and the Kummer weight law are verified at 27/27
cells and both are classical. §3's distance law is **read off the computation** at `n = 16, 32` with
`dim ≤ 14` and is not proved here; it agrees with the published theory of repeated-root cyclic codes
as I recall it, but I did not check a source. The `d₀` conjecture in §3 is **refuted**, and the
refutation is recorded rather than deleted. §4 is verified. §5's ring-structure table is standard
algebra; the sentence identifying the prize with the local/semisimple interaction is a **framing**,
not a theorem, and it does not by itself exclude a 2-adic argument that uses the `𝔽_p` structure as
input. §6.1's classical asymptotics are named from memory. **The prize is not proved.**
