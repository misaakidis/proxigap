# The compressor / universal-hash reading, sharpened by the fold identity: **`Σ` is `e₁` at two consecutive tower levels**, and dropping `e₃` costs `log₂ n` bits of address but `0.005` bits of information

*2026-07-26. Returns to the lossless-compressor and universal-hash threads with what today's
fold-descent identity adds. Two things are new: an exact restatement of the hash itself, and an
information-theoretic accounting of the truncation that puts a number on the slack. Companion to
`entropy_clt_reading.md` (Rényi-2) and `crypto_sweep_verdict.md` (AdHASH / Carter–Wegman).*

---

## 1. What the hash actually is `[DERIV — from the fold identity]`

`Σ(A) = (e₁(A), p₂(A))` with `p₂ = Σx²`. But `Σx²` is the **first** power sum of the folded multiset
`A² = {x₁²,x₂²,x₃²} ⊂ μ_{n/2}`. So:

```text
     Σ_n(A)  =  ( e₁(A) ,  e₁(A²) )        —  the SAME hash at two consecutive levels of the tower.
```

This is exactly `fold_descent_identity_and_the_math_to_invent.md` §1 read backwards, and it explains
the universality ceiling in one line:

| | statement | status |
|---|---|---|
| the keyed family `φ_{u,v}(x) = ux + vx²` is **2-universal** | `det \binom{x\ x²}{y\ y²} = xy(y−x) ≠ 0` on `μ_n` | **theorem** (corpus) |
| it is **not 3-wise independent** | a degree-2 map has only 2 moment rows; no `3×3` minor exists | **structural** |
| ⟹ `R₂ = 2n² − n` is **exact** | 2-universality is exactly a second-moment statement | **theorem** (corpus) |
| ⟹ `R₃` would need 3-wise independence | which is impossible for this map | **Conj:SA** |

> **Conj:SA sits exactly one step past what universality can reach**, and the step is not a gap in the
> argument — it is a dimension count. `R₂` is free because the hash has two moment rows; `R₃` needs a
> third row that a degree-2 map cannot have. That is the cleanest one-line statement of why the
> problem is hard, and it is why `crypto_sweep_verdict.md`'s verdict ("key it or assume it") was
> forced.

---

## 2. The truncation accounting `[DERIV + MEASURED — the new number]`

The **full** symmetric map `A ↦ (e₁,e₂,e₃)` is injective: elementary symmetric functions determine a
multiset. Conj:SA is entirely about the **truncation** that drops `e₃`. Two budgets:

```text
     ADDRESS discarded :   e₃ = x₁x₂x₃ ∈ μ_n   ⟹   up to  log₂ n  bits, and the fibre bound
                           h(z) ⩽ n  is exactly this  (littlewood_offord_sweep_closed.md §4a)

     INFORMATION discarded :   H(e₃ | e₁, e₂)  over uniform multisets
                           =  Σ_z (h(z)/M) log₂ h(z)   =  2·#pairs / M   bits   (when h_max = 2)
```

Measured at `n = 256`, `p = 65537` (the corpus's hot prime, `Exc = 472 320`):

```text
     M = \binom{258}{3} = 2 829 056 multisets ,   distinct syndromes = 2 821 376 ,   #pairs = 7 680
     H(e₃ | e₁,e₂)  =  2·7 680 / 2 829 056  =  0.0054 bits          against  log₂ 256 = 8 bits
```

> ### `[NEW]` **Dropping `e₃` discards 8 bits of address and 0.005 bits of information — a ratio of
> about 1 500.**
> In general `H(e₃ | e₁,e₂) = 2·\#pairs/M ≈ Exc/(6n³)`, so
> ```text
>     Conj:SA   ⟺   H(e₃ | e₁, e₂)  =  O(1) bits ,   with C = 6·H .
> ```
> The measured worst case `Exc/n³ ⩽ 0.28` gives `H ⩽ 0.047` bits. **Conj:SA asks for `O(1)` bits and
> the truth is under a twentieth of a bit** — the factor-`n` slack seen everywhere today, now in
> information units.

**As a compression statement.** `Σ` is a *lossless* code for multisets once one extra bit is
appended (`h_max = 2` ⟹ a one-bit tiebreak suffices), at length `2log₂p + 1 ≈ 4log₂n + 1` bits
against an entropy of `3log₂n − 2.6` — so it **expands** by about `log₂ n` bits. That is the
injectivity-limit framing (`GAP_LEDGER` terminology note), and it is why the target is *stronger*
than a birthday bound, not weaker.

**As a decoder.** Given `(e₁,e₂)`, recover `A` by trying each `e₃ ∈ μ_n` and testing whether
`T³ − e₁T² + e₂T − e₃` splits over `μ_n`: an `O(n)` decoder, matching `h(z) ⩽ n` exactly. **The
fibre bound and the decoding cost are the same statement.** Conj:SA says the decoder's *output list*
is `O(1)` even though its *search space* is `n`.

---

## 3. Why the universal-hash framing, though valid, cannot close it `[DERIV — confirming G1]`

The framing is valid and it is sharp — but the direction of the ceiling matters:

1. **Validity.** `Σ` is genuinely AdHASH with `h(x) = (x,x²)`, and the keyed family is genuinely
   2-universal. Neither is loose.
2. **The ceiling is a dimension count, not a technique gap.** 3-wise independence would give `R₃`
   exactly; it is impossible for a degree-2 map on any set. No sharper hashing theorem exists to
   find.
3. **And the whole ε-AU framework needs a key.** `crypto_sweep_verdict.md` §1: Carter–Wegman does
   not typecheck for a one-element key space, and every AdHASH-family theorem programs a random
   oracle. Measured confirmation: keying the fold makes things **worse** by 20–116×
   (`keyed_window_measured.md`).

> So the universal-hash reading earns its keep as an **exact accounting of what is and is not
> available** — 2 moment rows, hence `R₂` free and `R₃` open — rather than as a route. Its real value
> today is §2: it converts Conj:SA into "the truncation is information-free up to `O(1)` bits", which
> is the most *modest-sounding* equivalent form the corpus has, and the one with the largest measured
> margin.

---


> ### `[CORRECTED 2026-07-26 — see RECONCILIATION_with_the_validation_audit.md]`
> **Form 8 is `⟹`, not `⟺`.** The converse fails: put a fraction `ε = 1/log h` of multisets in fibres of size `h`; then `H = ε log h = O(1)` while `Exc ≈ ε n³ h = n³h/log h → ∞`. Only `Conj:SA ⟹ H(e₃|e₁,e₂) = O(1)` holds (Jensen).

## 4. Status

| item | tag |
|---|---|
| `Σ_n(A) = (e₁(A), e₁(A²))` — the hash is `e₁` at two consecutive tower levels | **[DERIV]** |
| 2-universal ⟹ `R₂` exact; 3-wise impossible for degree 2 ⟹ `R₃` open — a **dimension count** | **[DERIV]** |
| `H(e₃ \| e₁,e₂) = 2·#pairs/M ≈ Exc/(6n³)` | **[DERIV]** |
| measured `0.0054` bits at `n=256, p=65537`, against `log₂ n = 8` bits of address | **[MEASURED]** |
| **Conj:SA ⟺ `H(e₃ \| e₁,e₂) = O(1)` bits; measured worst case `⩽ 0.047` bits** | **[DERIV + MEASURED]** |
| `Σ` + 1 bit is lossless at `4log₂n + 1` bits vs entropy `3log₂n` — it **expands** | **[DERIV]** — injectivity limit, not birthday |
| the `O(n)` decoder and the fibre bound `h ⩽ n` are the same statement | **[DERIV]** |
| the hash framing is valid and sharp, but its ceiling is a dimension count | **[DERIV — confirms G1]** |
