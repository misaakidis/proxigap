# ONE CHORD — few quarter-turns are a Padé problem; |D|=1 is D1-tight
**2026-08-13.** Continuation of `MIXED_odd_moments`. Experiment:
`experiments/mixed_one_chord_20260813.py`. The leftover `C` is large. This round
asks how many quarter-turn chords `D` it cancels.

---

## 1. Census: `|D|×|C|` at `n=16`

```
 p    h  mixed  |D|=1   joint
 17   1   320    144    D1C1:16 D1C2:64 D1C3:64 D2C1:32 D2C2:80 D3C1:64
 97   1    64     16    D1C2:16 D2C1:16 D2C2:16 D3C1:16
193   1    32      0    D2C1:16 D2C2:16
 17   2     0      0    —
```

As `p` grows, `|D|=1` dies first (gone at `p=193`). Collision depth of `C`: the 112
`none` at `(17,1)` are exactly the 112 singletons (`D1C1+D2C1+D3C1`); a singleton
does not collide. All `|C|≥2` collide at depth 3 or 4 (order 8 or 16).

---

## 2. One chord is D1-tight  **[ELEM]**

`|D|=1`, `s=|C|+2`. D1: `s≥h+1` ⇒ `|C|≥h−1`. Lemma O (`|C|>h/2`) is weaker here.
Split:

| `|C|` | `s` | excess | status |
|---|---|---|---|
| `h−1` | `h+1` | 1 | D1: `P=x^{h+1}−c`, crystal, not mixed |
| `h` | `h+2` | 2 | D3: `poly(n)`, closed |
| `≥ h+1` | `≥ h+3` | `≥ 3` | **one-chord strip** |

The one-chord mixed cell that is not already closed is: a leftover larger than the
gap, whose first `h` power sums equal a pure 2-term exponential

```text
    p_k(C)  =  −(1 + i^k) d^k,     k = 1, …, h.
```

Dilation sets `d=1`. Linear complexity of this truncated sequence is `≤ 2`; linear
complexity of a genuine `|C|`-set is `|C|≥h+1`. They agree on a window of length
`h < |C|+1`, so Berlekamp–Massey uniqueness (`L_1+L_2−1`) does **not** fire — that
threshold is D1 again (`h≥s`). Few chords do not collapse to D1. They collapse to
**Padé**: `C` is a high-degree 0-1 locator whose jet at `0` matches a rational of
degree 2.

---

## 3. Newton of one chord: `e_{4k+3}=0`  **[ELEM]**

Over `ℚ(i)`, `p_k=−(1+i^k)` Newton-inverts to

```text
    e₁ = −(1+i),   e₂ = i,   e₃ = 0,   e₄ = 1,
    e₅ = e₁,       e₆ = e₂,  e₇ = 0,   e₈ = e₄,   …
```

In particular `e_{4k+3}=0`. No genuine set of size `3,7,11,…` has these power sums
once `h` is large enough to see that `e` (`h≥3` kills `|C|=3`; `h≥7` kills `|C|=7`).
At `h=1` this is invisible: 64 copies of `D1C3` at `p=17`.

The degree-4 candidate `x^4+(1+i)x^3+i x^2+1` does **not** split on `μ_{16}`
(one root at `p=17`, none at `p=97,193`). So `|D|=1`, `|C|=4`, `h≥4` is not a
cyclotomic divisor at `n=16`. The Taylor of `1/((1−t)(1−it))` is not a polynomial;
Newton is matching a rational by a degree-`m` polynomial, and that polynomial
refuses to be a squarefree factor of `x^n−1`.

This is the generating-function form of §2: `ψ(C) ≡ 1/((1−dt)(1−idt))` in `J_h`.
The right side is the inverse of a quadratic, not a locator of degree `≥h+1`.

---

## 4. The leftover must collide  **[ELEM]**

`C` is unpaired at levels 1 and 2. If it stays unpaired through level `r`, then
`|C|≤ n/2^r`. On the one-chord strip `|C|≥h+1≈4113`, so `2^r > n/|C| ≈ 2^8` at
`n=2^{20}`: collision by level `8`. There are `⌊log₂ h⌋≈12` levels of gap. The
leftover of mixed-at-4 is mixed-or-even at 8, 16, … before the gap is consumed.

Singletons (`|C|=1`) never collide; they are the `h=1` dressings, dead for `h≥2`
by U′ on `G_U`. The tower on `C` starts only on the strip.

---

## 5. Few chords versus many  **[the split of mixed]**

Generally `s=2|D|+|C|≥h+1`. If `|D|` is bounded, `|C|≥h+1−2|D|≈h`: the leftover
is a near-gap set cancelling a **low-complexity** exponential (`LC ≤ 2|D|`). That
is one-variable Padé / Stepanov with bounded recurrence order — the auxiliary
polynomial the elementary chain asked for, now with degree `2|D|` rather than
degree `j`.

If `|D|` grows with `h` (many chords and a large leftover), both fragments are
large and the Fourier identity is a two-set cancellation on complementary
frequencies. That is closer to original S-B″, with a character `1+i^k` inserted.

Census: “many” at `n=16` is `|D|≤3`. As `p` grows, even `|D|=1` vanishes. Height
eats few-chord mixed first, which is the Padé cell. The strip, if populated, is
the many-chord cell *or* the one-chord Padé cell at large `|C|`.

---

## 6. What this does not close

Berlekamp–Massey uniqueness does not beat D1. Lemma O does not beat D1 on
one-chord (D1 is tighter). The Newton vanishing `e_{4k+3}=0` kills specific
sizes when `h` sees them, not the whole strip. The tower on `C` forces a deeper
mix but does not bound the count.

The one-chord strip is the cleanest remaining equation:

```text
    ∑_{c∈C} c^k  +  d^k  +  (id)^k  =  0,     k=1,…,h,
    |C| ≥ h+1,   C ∩ {d, id, −d, −id} = ∅,
    C has no antipodes and no order-4 pairs.
```

That is `Φ_h(C ⊔ {d,id})=0` with a forced chord and a large unpaired rest. A
Stepanov auxiliary in one variable `x`, using that the power sums of `C` satisfy
(approximately) the order-2 recurrence of `{d,id}`, is the next attempt that is
not a restatement. Many-chord is the same sentence with order `2|D|`.
