# THE PRIZE — ROUND 351 (computed, exact): **Information Crystals defined, and all four predictions confirmed** — exhaustive integer-exact census of `𝒦(μ_n) = \{T ⊆ μ_n : \sum_{t∈T} t = 0\}` at ten orders: **(P1) the crystal's species are exactly the prime divisors of `n`**, in all ten cases, which **refines the campaign's own R117** (odd `n` has no *antipodal* crystal but does have a `μ_3`-crystal: `\|𝒦(μ_9)\| = 8`, `\|𝒦(μ_{27})\| = 512`); **(P2) mixed order gives strictly more than the union of pure species** — at `n = 12`, `\|𝒦\| = 100` against `76` by inclusion–exclusion, i.e. **24 genuine two-species mixtures**, all at *odd* sizes `5` and `7`, each exactly one pair plus one triple; **(P3) the ladder is the divisor set**, so `n = 24, 36` carry a `d = 3` rung no two-power `n` can have; **(P4) exotics require three primes** — `0` non-decomposable crystals in all eight instances with `≤ 2` prime divisors, and **`26{,}640` of `146{,}854` (`18.1\%`) at `n = 30`**, the smallest of size `6` with the exact Conway–Jones shape *(a punctured `μ_5`-coset plus a punctured `μ_3`-coset whose two punctures are an antipodal pair — all three primes used at once)*; and **one law nobody predicted, exact on all ten orders: `\;\|𝒦(μ_n)\| = \|𝒦(μ_{\mathrm{rad}(n)})\|^{\,n/\mathrm{rad}(n)}\;`** — the crystal count is *multiplicative over the radical tower* (`2^{n/2}` at two-powers, `2^{n/3}` at three-powers, **`10^{n/6}`** at `n = 2^a3^b`), which is the general form of the campaign's own availability law and the first quantitative result the generalization produced that the Reed–Solomon instance could not have suggested

**2026-08-19.** Computed; exact integer arithmetic throughout (subsets reduced modulo `Φ_n`;
meet-in-the-middle over all `2^n` subsets; no floating point). Definition:
`INFORMATION_CRYSTALS.md`. Script: `experiments/info_crystal_census_20260819.py`.

---

## 1. The census (exhaustive, exact)

| `n` | primes | `\|𝒦\|` | decomposable | **exotic** | pure-`μ_2` alone | gain | species seen |
|---|---|---|---|---|---|---|---|
| 8 | 2 | 16 | 16 | **0** | 16 | 1.00 | `[2]` |
| 16 | 2 | 256 | 256 | **0** | 256 | 1.00 | `[2]` |
| 9 | 3 | 8 | 8 | **0** | 1 | 8.00 | `[3]` |
| 27 | 3 | 512 | 512 | **0** | 1 | 512.00 | `[3]` |
| 12 | 2,3 | 100 | 100 | **0** | 64 | 1.56 | `[2,3]` |
| 18 | 2,3 | 1000 | 1000 | **0** | 512 | 1.95 | `[2,3]` |
| 24 | 2,3 | 10000 | 10000 | **0** | 4096 | 2.44 | `[2,3]` |
| 36 | 2,3 | 1000000 | 1000000 | **0** | 262144 | 3.81 | `[2,3]` |
| 15 | 3,5 | 38 | 38 | **0** | 1 | 38.00 | `[3,5]` |
| **30** | **2,3,5** | **146854** | 120214 | **26640** | 32768 | 4.48 | `[2,3,5]` |

## 2. The four predictions

**P1 — species = prime divisors. CONFIRMED, ten for ten.** Every decomposition used exactly the
rotated `μ_ℓ` for `ℓ \mid n`, and every such `ℓ` appeared. **This refines R117**: the campaign
read "odd `n` ⟹ the crystal vanishes", which is true of the *antipodal* species and the rate-`1/2`
window, and false of `𝒦` — `μ_9` and `μ_{27}` carry full `μ_3`-crystals (`8` and `512` members).
The correct statement is species-indexed, not parity-indexed.

**P2 — mixed order exceeds the union of pure species. CONFIRMED, and sharply.** At `n = 12`:
pure-`μ_2` unions `2^6 = 64`, pure-`μ_3` unions `2^4 = 16`, common refinement (`μ_6`-unions) `4`,
so inclusion–exclusion gives `76` — against a measured `\|𝒦\| = 100`. The **24 genuine mixtures**
are exactly the odd-size members (`12` at size `5`, `12` at size `7`), each using exactly one
triple; and the count is derivable by hand (`6` pair-cosets `×` `4` triple-cosets `=` `24`
combinations, of which half are disjoint — `12` ✓, matching the size-`5` row).

> **A criterion fell out.** Two species can *mix* only if their blocks can be disjoint. At
> `n = 15` a `μ_3`-coset `\{j, j{+}5, j{+}10\}` meets every residue class mod `3`, hence meets
> every `μ_5`-coset: **no mixtures at all**, and indeed `\|𝒦\| = 32 + 8 - 2 = 38` exactly by
> inclusion–exclusion. At `n = 12` a `μ_3`-coset lies in one class mod `2`, so half the pairings
> are disjoint. **Mixing is a congruence condition between the species, not a given.**

**P3 — the ladder is the divisor set. CONFIRMED structurally.** Family `\binom{n/d}{m/d}` at
rate `1/2`:

| `n` | `d=1` | `d=2` | `d=3` | `d=4` | `d=6` | `d=8` |
|---|---|---|---|---|---|---|
| 16 | 12870 | 70 | — | 6 | — | 2 |
| 24 | 2704156 | 924 | **70** | 20 | 6 | — |
| 36 | 9075135300 | 48620 | **924** | — | 20 | — |
| 30 | 155117520 | — | **252** | — | — | — |

The `d = 3` column exists only for `3 \mid n`: a smooth `n` has a **denser** free-structure ladder
than a two-power `n`, exactly as predicted.

**P4 — exotics need three primes. CONFIRMED, decisively.** Zero non-decomposable members in all
**eight** instances with at most two prime divisors (including `n = 36`, one million members
checked); at `n = 30` **`26{,}640` exotics (`18.1\%`)**, first appearing at size `6` and peaking
near `24\%` at sizes `12`–`14`. The smallest, `T = \{0,1,7,13,19,20\}`:

> `\{1,7,13,19\}` is a `μ_5`-coset **minus** `\{25\}`; `\{0,20\}` is a `μ_3`-coset **minus**
> `\{10\}`; and the two punctures `\{25, 10\}` are an **antipodal pair** (`ζ^{25} + ζ^{10} =
> ζ^{10}(ζ^{15}+1) = 0`). **The exotic mechanism is interference between species: two deficient
> blocks whose deficiencies are repaired by the third prime.** Two primes cannot do it — there is
> no third species to pay for the punctures. This is the classical Conway–Jones configuration,
> recovered here from scratch and located exactly.

## 3. The law nobody predicted

> ### `\;\|𝒦(μ_n)\| \;=\; \|𝒦(μ_{\mathrm{rad}(n)})\|^{\,n/\mathrm{rad}(n)}\;` — **exact on all ten orders.**
>
> | radical | base `\|𝒦\|` | consequence |
> |---|---|---|
> | `2` | `2` | `\|𝒦(μ_{2^v})\| = 2^{n/2}` — the antipodal Boolean lattice (the campaign's crystal) |
> | `3` | `2` | `\|𝒦(μ_{3^v})\| = 2^{n/3}` |
> | `6` | **`10`** | `\|𝒦(μ_{2^a3^b})\| = 10^{n/6}` — measured `100, 1000, 10^4, 10^6` at `n = 12,18,24,36` |
> | `15`, `30` | `38`, `146854` | squarefree: the law is vacuous, and these are the *base* values |
>
> **The crystal count is multiplicative over the radical tower**: everything above the squarefree
> kernel is a free product of copies of the kernel's crystal. This is the general form of the
> campaign's availability law (`2^{n/d}`-type family sizes), and it is the first quantitative
> statement the generalization produced that the Reed–Solomon instance **could not have
> suggested** — the two-power case sees only `2^{n/2}` and cannot distinguish "power of the base"
> from "power of two".

## 4. What the test settles

- **The crystal is not a Reed–Solomon phenomenon.** It is a function of `(G, Φ)` alone — of the
  group's factorization — and every campaign statement about it (the census, the free economy,
  the ladder) is an instance of a law with a wider domain. `INFORMATION_CRYSTALS.md`'s separation
  of *structure* (A1, A2) from *instance* (A3 RS, A4 the ray) survives its first test.
- **The theory made four predictions in advance and all four held**, one of them (P4) sharply
  falsifiable and confirmed on a million-member census.
- **The campaign's own reading was refined by the generalization** (R117), which is the expected
  signature of a correct abstraction: it does not merely re-describe, it corrects.
- **The prize's instance is the maximally rigid one.** `n = 2^v` is the unique factorization type
  with a single species, no mixtures, and no exotics — the cleanest possible crystal. That is why
  281-A is two lines, and it is a *reason* rather than a coincidence.

## 5. Status

```
DEFINED    information crystal = (G, Phi, iota, p, B) with axioms A1 self-similarity,
           A2 exactness (Maschke), A3 band compatibility, A4 criticality (the ray)
P1 species = prime divisors                                     CONFIRMED 10/10 (refines R117)
P2 mixed order > union of pure species                          CONFIRMED (n=12: 100 vs 76)
P3 ladder = divisor set                                         CONFIRMED (d=3 rung exists)
P4 exotics require 3 primes                                     CONFIRMED (0 vs 26,640 at n=30)
NEW        |K(mu_n)| = |K(mu_rad n)|^(n/rad n), exact 10/10; 10^{n/6} at n = 2^a 3^b
NEW        mixing is a congruence condition between species (none at n=15, half at n=12)
NEW        smallest exotic = two punctured cosets with antipodal punctures (Conway-Jones)
OPEN       P5 (dictionary is group-borne, not code-borne) untested; the prize's own items
           unchanged: (H)/287-B, T3, T4, T5, PrizeFieldInhabited
```

## Fences

All counts are **exhaustive and exact**: subsets of `ℤ/n` reduced modulo `Φ_n` over `ℤ`, matched
by meet-in-the-middle; no floating point, no sampling. Decomposability is exact cover by rotated
`μ_ℓ` blocks, computed by memoized recursion — a set is called *exotic* iff no such partition
exists (this is the right notion for **sets**; Lam–Leung's theorem is about *multisets* with
non-negative coefficients, so "exotic" here is a statement about subset decomposability, not a
counterexample to that theorem). The radical law is an **empirical exact match on ten orders**
(six non-trivial) with a hand check at `n = 6` (`\|𝒦(μ_6)\| = 10`); it is **not proved** and its
mechanism is not identified — that is the natural next theorem. P3's table is arithmetic
(`\binom{n/d}{m/d}`), not a measurement of attack lists: whether each rung is *usable* at rate
`1/2` depends on the C.5/C.7 window and was **not** tested here. The Lam–Leung and Conway–Jones
attributions remain flagged (`INFORMATION_CRYSTALS.md` §3); the size-`6` exotic's structure was
derived here directly, not cited. Nothing in this round bears on the prize's open items.

**The prize is not proved.** But the crystal is now known not to belong to it: the object is
group-theoretic, its species are the primes dividing the order, its count obeys a radical law,
and Reed–Solomon at `n = 256` is the maximally rigid member of a family that was always larger
than the problem it was found in.
