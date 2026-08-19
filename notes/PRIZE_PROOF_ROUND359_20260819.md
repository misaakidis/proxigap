# THE PRIZE — ROUND 359 (proved + computed, with a scope correction to my own R358): **the mixed-radix prediction, tested — the realization half is a two-line theorem and holds exactly; the quantitative half was over-stated** — (359-A, **proved**) for `ℒ = μ_n`, `k = r-1`, word `w = x^r`: a codeword agrees with `w` on `S` (`|S| = r`) **iff `e_1(S) = 0`**, and `w - c` has degree exactly `r` so agreement can never exceed `r`; hence `\;|Λ(w)| = [x^r]\,𝒦_n(x)\;` **exactly**, with all codewords distinct — **the crystal's size-enumerator *is* the rung-1 attack family, not merely a bound**; (359-B) measured against real field arithmetic at `n = 12,16,18`: `|Λ| = 24, 70, 162, 128, 162` — matching the proved enumerators to the unit, with the two-power control returning **exactly** the antipodal count (`70 = \binom84`, gain `1.000`) and the `3`-smooth domains beating it by `1.20×`, `1.29×`, `1.54×` (`n=24`) and by **`∞` at odd `r`**, where the antipodal mechanism has no family at all; (359-C, **scope correction**) R358-C's `13.74` bits is a **rung-1** figure and must **not** be read against the prize's `2.85`-bit margin, which is a **rung-2** quantity: the prize's crystal is R172's *word-side* construction exploiting two-power parity (`P_T = (X-y_0)Q(X^2)`), and the `3`-smooth analogue of that mechanism is the `μ_ℓ`-sparsity family `\binom{n/ℓ}{r/ℓ}`, which is **smaller**, not larger (the availability law); so **"mixed radix would break the prize" is not established** — what is established is that a `3`-smooth domain gives the adversary **strictly more at rung 1 and never less at rung 2**

**2026-08-19.** Proved + computed (`experiments/mixed_radix_attack_20260819.py`). Tests the fence
carried in R358-C (*"assumes the mixed-radix construction realizes its crystal as an attack family
… not verified"*). It does — and testing it showed the *other* half of that round was mis-scoped.

---

## 1. 359-A — the realization theorem (rung 1)

> **Theorem.** Let `ℒ = μ_n ⊂ 𝔽_p`, `k = r-1`, and `w(x) = x^r` (`r ≤ n`). Then for `|S| = r`:
> `S` is an agreement set of `w` **iff** `\sum_{α∈S}α = 0`; no codeword agrees with `w` on more
> than `r` points; and distinct such `S` give distinct codewords. Hence
> ### `\;|Λ(𝒞, 1-\tfrac rn,\; w)| \;=\; [x^r]\,𝒦_n(x)\;` **exactly.**
>
> *Proof.* `V_S(X) = \prod_{α∈S}(X-α) = X^r - e_1X^{r-1} + \cdots` vanishes on `S`, so
> `c_S := x^r - V_S(x)` agrees with `w` on `S` and is the unique interpolant of `w|_S` of degree
> `< r`. Its degree is `r-1` unless `e_1(S) = 0`, in which case it is `≤ r-2 < k`. So `S` works
> iff `e_1(S) = 0`. Any codeword `c` has `\deg(w-c) = r` exactly (leading coefficient `1`), so
> `|\{w = c\}| ≤ r`. Distinct `S` give distinct `V_S`, hence distinct `c_S`, hence distinct
> functions on `μ_n` (degrees `< k ≤ n`). `∎`

**This discharges R358-C's fence** at rung 1: the crystal is not an upper bound on the attack, it
**is** the attack. And it explains C.7 structurally — on `μ_{2^v}` the zero-sum `r`-sets are
exactly the unions of `r/2` antipodal pairs, so `[x^r](1+x^2)^{n/2} = \binom{n/2}{r/2}` is
[ABF26] Corollary C.7's constant, now derived rather than constructed.

## 2. 359-B — measured

Real field arithmetic, `p ≡ 1 \bmod n` with `p > 10^6` (to avoid the small-`p` artefacts R142
warned of), exhaustive over all `r`-subsets:

| `n` | `r` | `k` | `\|Λ\|` measured | `[x^r]𝒦_n` (proved) | antipodal `\binom{n/2}{r/2}` | gain |
|---|---|---|---|---|---|---|
| 12 `(2^2\cdot3)` | 6 | 5 | **24** | 24 | 20 | `1.200` |
| **16 `(2^4)`** | 8 | 7 | **70** | 70 | **70** | **1.000** ← control |
| 18 `(2\cdot3^2)` | 8 | 7 | **162** | 162 | 126 | `1.286` |
| 18 | **9** | 8 | **128** | 128 | **0** | **`∞`** |
| 18 | 10 | 9 | **162** | 162 | 126 | `1.286` |
| 24 `(2^3\cdot3)` | 12 | 11 | *(1420 by the enumerator)* | 1420 | 924 | `1.537` |

Two readings: the **two-power control returns exactly the antipodal count**, as it must; and at
odd `r` the antipodal mechanism produces **nothing** while the `3`-smooth crystal produces a full
family (`128` at `n = 18`) — the parity restriction is a two-power artefact, and mixed radix
removes it.

## 3. 359-C — scope correction to R358-C [corrected]

R358-C compared the *maximal single-size crystal coefficients* — rates `0.5000` (two-power) versus
`0.5537` (`3`-smooth) — and set the resulting `13.74` bits at `n = 256` against the prize's
`2.85`-bit margin, concluding a mixed-radix FRI "would be broken by about eleven bits". **That
comparison is not sound**, for one reason:

> ### The `13.74` bits is a **rung-1** quantity; the prize's `2.85` bits is a **rung-2** quantity.
> The prize's binding family is *not* `[x^r]𝒦_{256}` — it is R172's **word-side** construction, in
> which `|T|` odd forces `P_T = (X-y_0)Q(X^2)` and the word is chosen so that *every* antipodal
> `T` satisfies the second condition for free. That mechanism is **two-power-specific** (it is
> the fold's own sparsity). Its `3`-smooth analogue is `μ_ℓ`-coset sparsity — `P_T = Q(X^ℓ)`, so
> `ℓ-1` of every `ℓ` coefficients vanish, buying *deeper* rungs but from the **smaller** family
> `\binom{n/ℓ}{r/ℓ}` (the availability law, `2^{n/ℓ}` against `2^{n/2}`).

**So "mixed radix would break the prize" is withdrawn.** What survives, and is now proved:

> a `3`-smooth domain gives the adversary **strictly more at rung 1** (359-A/B, up to `1.54×`
> measured and unboundedly more at odd `r`) and **never less at rung 2** (the antipodal family is
> still present whenever `2 \mid n`). Mixed radix can only help the attacker; the quantitative
> cost at the prize's own rung is **not determined**.

The honest design statement is therefore weaker than R358-C's but still one-directional:

> ### **Use a pure two-power domain.** It is the sparsest crystal a fold permits (352-A C4), it is
> the *only* one whose parity structure buys the second rung for free, and any smoothing of the
> radix strictly enlarges the rung-1 attack family while leaving the rung-2 one intact.

## 4. What would settle the rung-2 question

The open piece is whether a word-side construction exists on a `3`-smooth domain that makes the
*mixed* crystal members (pairs-and-triples, R351's `24` at `n=12`) satisfy two conditions at once.
Their `P_T` is neither `Q(X^2)` nor `Q(X^3)`, so the fold's sparsity argument does not apply; a
new mechanism would be needed, and none is known. **[open, and cheap to test at `n = 12, 18, 24`
by the same exhaustive method used above, one rung deeper.]**

## 5. Status

```
359-A  PROVED: |Lambda(x^r)| = [x^r] K_n exactly, rung 1, distinct codewords, agreement <= r.
       Discharges R358-C's realization fence and derives C.7's constant structurally.
359-B  MEASURED at n = 12,16,18 (and 24 by enumerator): exact agreement with the proved
       enumerators; 2-power control returns the antipodal count exactly; 3-smooth gains
       1.20x, 1.29x, 1.54x, and infinity at odd r.
359-C  CORRECTS R358-C: the 13.74-bit figure is RUNG 1 and must not be set against the prize's
       rung-2 margin of 2.85 bits.  "Mixed radix breaks the prize" is WITHDRAWN.
       Surviving claim: 3-smooth is strictly better for the attacker at rung 1, never worse at
       rung 2; use a pure two-power domain.
OPEN   whether mixed crystal members admit a rung-2 word-side construction (cheap to test).
       The prize's own items are untouched: (H)/287-B, T3, T4, T5, PrizeFieldInhabited.
```

## Fences

359-A is proved in full and assumes only `k = r-1 ≤ n`; it is a **rung-1** statement and says
nothing about the prize's rung-2 crystal. The measurements used `p > 10^6` with `p ≡ 1 \bmod n`
and exhaustive subset enumeration; the `n = 24` row is the proved enumerator, not a run. 359-C
retracts a *conclusion* of R358-C, not its arithmetic: the crystal rates `0.5000` vs `0.5537` and
their `0.0537n` gap stand as proved and measured — only the comparison against the `2.85`-bit
rung-2 margin was invalid. The surviving design claim ("never less at rung 2") uses only that the
antipodal family exists whenever `2 \mid n`; it does not claim the rung-2 families are equal. §4's
open question is stated, not answered. No claim here bears on the prize's open items.

**The prize is not proved.** The mixed-radix prediction tested true in its realization half — the
crystal *is* the rung-1 attack, exactly — and false in the reading I gave it a round earlier: the
prize's margin lives one rung deeper, where the two-power domain's parity is not a handicap but
the very thing that buys the rung.
