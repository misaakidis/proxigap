# An exotic mod-`p` **triple**, exhibited — and it weakens the `h_max ≤ 2` evidence I banked two hours ago

*2026-07-26. `hmax_matching_reformulation.md` §4 caveat 3 named the open route: "exotic mod-`p`
relations are unclassified, and they are the only route to `h ⩾ 3` when `n = 2^v`." Running
`PENDING_INSIGHTS_2026-07-26.md` P1's ladder test turned one up — not at `n = 2^v`, but at `n = 88`,
and it is verifiably **not** a `ℤ`-relation. Scripts: `experiments/hmax_prime_divisor_ladder.py`,
`experiments/exotic_triple_n88.py`. **Net effect: the sharp dichotomy proposed in P1 is refuted, and
the statistical force of the `h_max = 2` census is much weaker than I stated.**

---

## 0. A tooling correction first `[does not affect any banked result]`

The first run of the ladder reported `h_max = 125, 343, 1331` at `n = 20, 28, 88` — i.e. `q³` for the
smallest odd prime divisor `q`. That was **my bug**: `mu_general` tested primitivity only against
primes `{2,3}`, so for `n` with a larger odd prime factor it silently returned a root of order `n/q`,
and each value of `μ_n` appeared `q` times. `q³` is exactly the multiplicity artifact.

Fixed (test **every** prime divisor). **No previously committed result is affected**: the `n = 2^v`
census used `window_sum_numpy.mu` (correct for powers of two) and the `ω`-census used
`n ∈ {12,24,48,96} = 2^a·3`, whose only prime divisors are `2` and `3` — both tested.

---

## 1. The corrected ladder `[MEASURED]`

`h_max` over window primes (`n² < p < 4n²`, `p ≡ 1 mod n`):

| `n` | smallest odd prime divisor | primes | **`h_max`** | `n/3` |
|---|---|---|---|---|
| 24, 48, 96 | 3 | 27, 47, 40 | **8, 16, 32** | **8, 16, 32** ✓ |
| 20, 40, 80 | 5 | 22, 32, 40 | **2, 2, 2** | — |
| 28, 56, 112 | 7 | 25, 42, 40 | **2, 2, 2** | — |
| 44 | 11 | 35 | **2** | — |
| **88** | **11** | **57** | **3** | — |
| 32, 64, 128, 256 | — (`2^v`) | 23, 49, 68, 133 | **2, 2, 2, 2** | — |

> **`3 | n ⟹ h_max = n/3` is confirmed and exact** (three scales). The `ω`-mechanism is real and it is
> the *only* source of *large* fibres.
>
> **But `3 ∤ n ⟹ h_max = 2` is FALSE.** `n = 88` produces `h = 3`.

`PENDING_INSIGHTS` P1's "sharp dichotomy" — which I proposed as *stronger and more falsifiable* than a
ladder — is **falsified, by the very test proposed to check it.** That is the right outcome for a
framing offered as a conjecture; recording it as such.

---

## 2. The triple, and the proof that it is exotic `[MEASURED + DERIV]`

`n = 88 = 2³·11`, `p = 19273`. Two of the 57 window primes (`19273`, `29921`) carry `h = 3`; each
carries **exactly 88 such fibres — one full `μ_n` dilation orbit** (`PENDING_INSIGHTS` P4's exact
`n`-fold symmetry, independently visible). So there is really **one** triple, up to dilation.

Representative, as exponents of a primitive 88th root, at syndrome `(e₁,p₂) = (3102, 1)`:

```text
     A = ζ^{0} + ζ^{6}  + ζ^{72} ,     B = ζ^{3} + ζ^{35} + ζ^{46} ,     C = ζ^{19} + ζ^{44} + ζ^{85}
     e₁(A) = e₁(B) = e₁(C) ,           p₂(A) = p₂(B) = p₂(C) ,           e₃ = 18760, 9222, 13582  (all distinct)
```

**Why it cannot be a `ℤ`-relation.** `e₁(A) = e₁(B)` means `Σ_{a∈A} ζ^a − Σ_{b∈B} ζ^b = 0`, and since
`−1 = ζ^{44} ∈ μ_{88}` this is a **vanishing sum of six 88th roots of unity**. Lam–Leung: `88 = 2³·11`,
so the length lies in `ℕ·2 + ℕ·11`, and length `6 = 3·2` **forces a decomposition into three
antipodal pairs** — a perfect matching with `aᵢ − b_{σ(i)} ≡ 44 (mod 88)` for all `i`.

`[MEASURED]` All `3! = 6` matchings tested for each of the three pairs `(A,B), (A,C), (B,C)`:
**none is antipodal.** Difference multisets:

```text
 A−B : {3, 26, 37, 42, 48, 53, 59, 69, 85}        A−C : {3, 9, 28, 44, 50, 53, 69, 75, 75}
 B−C : {2, 6, 16, 27, 38, 47, 49, 72, 79}
```
(`A−C` contains a single `44`, but a decomposition needs all three simultaneously.)

> ### `[VERIFIED]` **The relation holds only mod `p`.**
> This is the first *exhibited* exotic relation in this corpus that actually **produces a fibre of
> multiplicity 3**. `g3_mod_p_defect_census.md` established that mod-`p` relations are disjoint from
> the `ℤ` ones (`0/2464` overlap); this shows they are not merely numerous but **consequential**.

`[MECHANISM]` The three multisets are separated only by `e₃` (`18760, 9222, 13582`). The collision
exists because the syndrome is **truncated** at degree 2 — the same mechanism as the `ω`-construction,
with an exotic relation in place of `1 + ω + ω² = 0`.

---

## 3. What this does to the `h_max = 2` evidence `[CORRECTION to my own note]`

`hmax_matching_reformulation.md` presented `h_max = 2` across 273 primes and four octaves as strong
evidence for the matching statement at `n = 2^v`. **The base rate now says otherwise.**

```text
     triples observed :  2 primes                       (both at n = 88)
     primes measured  :  ~570  (273 at n = 2^v ; ~300 at n = 20,24,28,40,44,48,56,80,88,96,112)
     overall rate     :  ≈ 0.35 %
     expected triples in the 273 primes at n = 2^v, at that rate :  ≈ 0.96
     P(observe 0 | same rate)  =  e^{−0.96}  ≈  0.38
```

> ### `[CORRECTION]`
> **Observing zero triples in 273 `n = 2^v` primes is entirely consistent with triples occurring at
> the same rate there as elsewhere** (`P ≈ 0.38`, not remotely significant). The census does **not**
> distinguish "no triples ever at `n = 2^v`" from "triples at the ordinary rate". My phrasing
> ("**Collisions become common; triples never appear.** That contrast is the content") **overstated
> it** — the contrast is real for `h_max ≫ 2` (the `ω` fibres) but **not** established for `h = 3`.
>
> `Exc ⩽ 6n³` therefore rests on a hypothesis with substantially less empirical support than I
> credited it with two hours ago. The *implication* (`h_max ⩽ K ⟹ C = 6(K−1)`) is unaffected; the
> *evidence for `K = 2`* is what shrinks.

**The honest state:** `h_max ⩽ 2` at `n = 2^v` is a plausible but under-tested hypothesis. What would
test it is not more primes at small `n` — it is primes at `n = 512, 1024`, where the number of
multisets grows like `n³` and a fixed per-prime triple probability should grow with it.

---

## 4. What survives, and the successor question

1. **`3 | n ⟹ h_max = n/3` exactly.** Confirmed at three scales. `[MEASURED]`
2. **The `ω`/Eisenstein mechanism is the only source of *large* fibres.** No `n` without `3 | n`
   produced `h_max > 3` anywhere. `[MEASURED]`
3. **Exotic mod-`p` triples exist and are rare** (`≈ 0.35 %` of primes). `[MEASURED — exhibited]`
4. **`P1`'s dichotomy is refuted**; what replaces it is a two-tier picture:
   > **large fibres are char-0 (Lam–Leung, needs `3 | n`); `h = 3` fibres are char-`p` (exotic, rare,
   > and not obviously excluded by `n = 2^v`).**
5. `[OPEN — the successor question]` **Is there anything about `n = 2^v` that forbids an exotic
   triple, or is it only rare?** `n = 88` shows no *soft* argument can forbid it — the obstruction, if
   there is one, must use the 2-power structure directly. This is now the sharpest open question on
   the `h_max` route, and it is directly testable: `h_max` over full windows at `n = 512` and `1024`.

---

## 5. Status

| item | tag |
|---|---|
| `mu_general` primitivity bug (tested only `{2,3}`) → spurious `h_max = q³` | **[TOOLING — fixed; no banked result affected]** |
| `3 \| n ⟹ h_max = n/3` exactly, at `n = 24, 48, 96` | **[MEASURED]** |
| `3 ∤ n ⟹ h_max = 2` — **falsified** at `n = 88` | **[MEASURED]** |
| `h = 3` at `n = 88`, `p ∈ {19273, 29921}`, 88 fibres each = one dilation orbit | **[MEASURED]** |
| the triple is **not** a `ℤ`-relation (no antipodal matching, all 6 permutations, 3 pairs) | **[VERIFIED]** |
| ⟹ first exhibited exotic mod-`p` relation that *produces* multiplicity 3 | **[MEASURED]** |
| triples occur at `≈ 0.35 %` of primes; `P(0 \| same rate)` over 273 `2^v`-primes `≈ 0.38` | **[DERIV]** |
| **`hmax_matching_reformulation.md`'s "triples never appear" — overstated** | **[CORRECTED]** |
| `PENDING_INSIGHTS` P1 sharp dichotomy | **[REFUTED by its own test]** |
| does `n = 2^v` *forbid* exotic triples, or only make them rare? | **[OPEN — now the sharpest question on this route]** |
