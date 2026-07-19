# `E_ℂ` is exact: `15s³ − 45s² + 40s`

*2026-07-19. `condensate_measurement.md` (parallel line) supplies both the test
that retires the `E_ℂ` estimator and the criterion that replaces it. Result: the
`min`-over-6-primes heuristic that every `ENH`/`Cexc`/`K` number in
`tower_induction_lemma.md` divides by is contaminated, its error grows with `s`,
and the true quantity has an exact closed form with exponent exactly `3`.*

## 1. The estimator fails its own validation test

`tower_lifting_enhancement.char0_E(s) = min(E_first(q,s) for q in 6 primes in
[60s², 400s²])`. `condensate_measurement.md` §3 states the test a structural
count must pass — exact `p`-independence, *"a mod-p artefact could not be"*.
`E_first` over those six primes:

| `s` | values | spread |
|---|---|---|
| 16 | all `50560` | **0.00%** |
| 32 | `446720, 469760, 469760, 446720, 481280, 448640` | 7.74% |
| 64 | `4003840, 3888640, 3911680, 3980800, 3865600, 4165120` | 7.75% |
| 128 | `34019840 … 34895360` | 2.57% |

Not `p`-independent. The `min` was selecting the least contaminated sample.

## 2. The exact criterion, and the exact count

For `s = 2^v` a vanishing sum of `s`-th roots of unity is exactly an antipodal
cancellation (Lam–Leung; the `{ζ, −ζ}` specialisation this project proved twice):
`ζ^{k+s/2} = −ζ^k` and `{ζ^k}_{k<s/2}` is a ℤ-basis, so

    Σ_k c[k]·ζ^k = 0   ⟺   c[k] = c[k + s/2]  for all k < s/2.

Map each exponent `x` to `(x mod h, ±1)`, `h = s/2`, sign negative on the upper
half. A triple `A` gets a signed profile `v(A) ∈ ℤ^h`, and `Σa = Σb` in ℂ iff
`v(A) = v(B)`. The count is then `Σ_key n_key²` — a plain collision count with
**no prime in it**. `experiments/char0_E_exact.py`.

| `s` | exact | `min`-over-6 | estimator error | exact ratio | implied exponent |
|---|---|---|---|---|---|
| 4 | 400 | 400 | 0.00% | — | — |
| 8 | 5120 | 5120 | 0.00% | 12.800 | 3.678 |
| 16 | 50560 | 50560 | 0.00% | 9.875 | 3.304 |
| 32 | 446720 | 446720 | 0.00% | 8.835 | 3.143 |
| 64 | **3750400** | 3865600 | +3.07% | 8.395 | 3.070 |
| 128 | **30725120** | 34019840 | +10.72% | 8.192 | 3.034 |

**The estimator overstates, and its error grows with `s`** — `0, 0, 0, 3.1%,
10.7%`. Any quantity *divided* by `E_ℂ` was therefore understated, increasingly
so: a systematic bias in exactly the direction that masks growth.

## 3. The closed form

    E_ℂ(s)  =  15s³ − 45s² + 40s  =  5s(3s² − 9s + 8)

Exact at `s = 4, 8, 16, 32, 64, 128` — six points against three parameters, so
three independent checks — and then **pre-registered and confirmed at `s = 256`**:
predicted `248719360`, computed `248719360`.

So the exponent is exactly `3`, not the `3.1` fitted from contaminated values in
`tower_induction_lemma.md` §14.1. The apparent `3.1` was the estimator's growing
error, not the object.

The shape parallels `D₃closed = 6s³ − 9s² + 4s`, proved unconditionally in
`Proxigap/D3Assembly.lean` today. `D₃` counts multiset equality; `E_ℂ` counts
antipodal-profile equality, a coarser relation on the same triples — hence the
larger leading coefficient (`15` against `6`). **This is the natural next Lean
target**, provable in the same style, and it would replace a heuristic with a
theorem in the one place everything downstream divides by.

## 4. What it changes upstream

`K(p,s) = excess_v·p / (64·E_ℂ(s/2))`, so correcting `E_ℂ` scales `K` up by the
estimator error at `s/2`: unchanged for `s ≤ 64`, `+3.1%` at `s = 128`, `+10.7%`
at `s = 256`. Refitting §13.1's model comparison on the corrected series
(`0.350, 0.820, 1.070, 1.804, 2.447`), weighted by `√#pos`:

| model | §13.1 (contaminated) | corrected |
|---|---|---|
| power `K ≍ s^a` | `a=0.53`, R² 0.9757 | `a=0.587`, **R² 0.9868** |
| log `K ≍ a·log₂ s + b` | `a=0.503`, **R² 0.9862** | `a=0.600`, R² 0.9757 |

**The verdict flips.** §13's headline — *"the growth is LOGARITHMIC, not a
power"* — was an artifact of the contaminated denominator, and reverses under a
10% correction. The honest statement is that **five points cannot distinguish
these models at all**; the ordering is decided by the last digit of a heuristic.
§13.1 is retracted. (§14 had already retired the line for a different and more
basic reason — the recursion it measures carries no information.)

## 4b. The formula is DERIVED, not fitted

Stating it for Lean produced the derivation. A 6-tuple is balanced iff its
multiset is a union of three antipodal pairs `{y, y+h}`. Grouping by the
multiset of the three pair-types (drawn from `h` of them) and counting orderings
of the resulting 6-multiset:

| type of the pair-type multiset | orderings | # multisets |
|---|---|---|
| three distinct | `6! = 720` | `C(h,3)` |
| one doubled | `6!/(2!2!) = 180` | `h(h-1)` |
| one tripled | `6!/(3!3!) = 20` | `h` |

    E_ℂ = 720·C(h,3) + 180·h(h−1) + 20h
        = 120h(h−1)(h−2) + 180h(h−1) + 20h
        = 15s³ − 45s² + 40s        (h = s/2)

matching every computed value at `s = 4 … 256`. So §3's status improves from
"verified + pre-registered" to **derived on paper**; what remains for Lean is
the fibre count `720 / 180 / 20`.

The three types are **the same three-way partition** `Proxigap/D3Assembly.lean`
uses for `D₃` — equivalently

    E_ℂ = 120·|Inj3| + 60·|Two3| + 20·|Const3|     over `Fin h`,

so `card_Inj3`, `card_Const3`, `card_Two3_add` and `descFactorial_three` all
apply unchanged. `Proxigap/Char0Count.lean` carries the assembly
(`E_closed_form_of_split`), proved, with the fibre count as its one explicit
hypothesis — exactly the position `D₃` was in this morning before
`D3Assembly` discharged it.

`Proxigap/FibreCount.lean` now also carries the arity-general fibre lemma
`card_fibreN_injective : Injective a → (fibreN a).card = n!`, which supplies the
`720` at `n = 6`.

**All three fibre values are now proved** (`Proxigap/Char0Fibre.lean`):

| type of `y` | fibre | theorem |
|---|---|---|
| injective (three distinct pair-types) | `720` | `card_fibre_pairMultiset_injective` |
| two-equal (one doubled) | `180` | `card_fibre_pairMultiset_two` |
| constant (one tripled) | `20` | `card_fibre_pairMultiset_const` |

The `180` and `20` are **multinomial**, not factorial (`6!/(2!2!1!1!)` and
`6!/(3!3!)`), and Mathlib has `Nat.multinomial` but no "orderings of a multiset"
theorem to cite. Proving that theorem was avoidable: the fibre size depends only
on the *multiplicity profile*, not on which elements carry it. So
`card_fibreOver_map` establishes invariance under an embedding of the value type
(bijection `x ↦ f ∘ x`; surjective because every entry of a tuple in the fibre
lies in `M.map f`), the two counts are `decide`d once on the smallest type
carrying the profile — `Bool` (`2⁶ = 64` tuples) and `Bool × Bool` (`4⁶ = 4096`)
— and transported to `Elt h` for every `h`.

**The assembly is now done too, so `E_ℂ` is a theorem** — `Char0Assembly.E_closed_form`:

    (Balanced h).card + 45·s²  =  15·s³ + 40·s,    s = 2h,

for every `h`, no `sorry`, no bound. What was a numerical fit at §3 is now
proved.

The assembly differs from `D3Assembly`'s in one way: the natural sum runs over
`y : Fin 3 → Fin h` while `E_ℂ` counts `x : Fin 6 → Elt h`, so the `6 / 3 / 1`
many `y` naming the same multiset must be divided out — which is why the fibre
values `720 / 180 / 20` enter as `120 / 60 / 20`. Two observations carry it:

* `pairMultiset y` depends on `y` only through `triN y` (`pairMultiset_eq_map`,
  with `recover_pairMultiset` as the retraction giving the converse), so the
  `y`-side fibres are exactly `FibreCount`'s and are already `6 / 3 / 1`;
* the double count `∑_{y ∈ T} |F y| = ∑_x |{y ∈ T : x ∈ F y}|` turns each
  overcount into a cancellation (`6·|BalPart Inj3| = 720·|Inj3|`, etc.), so no
  `ℕ`-division ever appears.

Disjointness of the three parts is free once the type of `y` is known to be
invariant along its multiset (`injective_iff_nodup_triN`, `mem_Const3_congr`).

## 5. Not established

- That `15s³ − 45s² + 40s` holds for `s` not a power of two. The antipodal
  criterion is specific to `s = 2^v`; for general `s` Lam–Leung admits longer
  vanishing sums (lengths in `Σℕpᵢ`) and the count will differ.
- The formula is verified, not proved. Six fits plus one pre-registered
  confirmation is strong evidence, not a theorem — hence §3's Lean target.
- Nothing here revives the tower (`tower_induction_lemma.md` §14). It makes the
  quantity everything divides by exact; it does not make the recursion informative.
- `E_first` is the *first-moment* count (`Σa = Σb` only). The two-moment object
  `R₃` is a different and larger computation.
