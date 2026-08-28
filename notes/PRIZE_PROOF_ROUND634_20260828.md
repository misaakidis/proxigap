# PRIZE ROUND 634 — **SAFETY IS A CONGRUENCE MOD 4**: `ℤ[ζ_{2h}]` is a DVR at `𝔮` with `v(2) = h`, so the campaign's "layers" are **blocks of one valuation** and the whole `j = 3` theorem is `e₃(U) ≢ 0 (mod 4)`; the identity `(−1)^ε = 1 − 2ε` splits it in two lines into a **word-free first digit** and a **word-linear second**, with no Newton, no carries and no masses; the second digit's operator is the **differential of the record**, `Φ = d e₃|_S`, whose Euler relation `Φ(f) = 3e₃ = e₃` is the vanishing; so **the kill is transversality — `E/2 ∉ Φ(V_S)`** — and its rank is R627's own digit law `v((σ₃+1)w^k) = k + \mathrm{lowbit}(k)`, giving `rank(σ₃+1) \bmod w^g = \#\{k+\mathrm{lowbit}(k) < g\} = 0,0,1,1,2,2,3,3`

**2026-08-28. A reframing round, prompted by the observation that the Newton/mass/norm vocabulary
was obscuring a much smaller statement.** Nothing here is a new theorem about the prize; everything
is a re-derivation of the existing layers in coordinates where they are two lines each. The point is
that the machinery was carrying three redundancies — a fake second dimension, a fake carry, and a
fake distinction between "the classification" and "the kill". Verification:
`experiments/r634_mod4.py`, at `h = 16, 32, 64`.

---

## 1. There is one valuation, not two directions `[P]`

`e_j(U)` lives in `R = ℤ[ζ_{2h}] = ℤ[x]/(x^h+1)`. Localised at the prime above 2, **`R` is a DVR**:
uniformizer `w = 1−ζ`, residue field `𝔽₂`, and

> ### `v(2) = h`, `R/2R = 𝔽₂[w]/w^h`, `v(ζ^a − ζ^b) = 2^{v₂(a−b)}`.

So the "2-adic digit `d`" of the campaign and the "`w`-depth" are **the same expansion**: digit `d`
is the valuation block `v ∈ [dh, (d+1)h)`. There was never a two-dimensional filtration.

*(Verified: on the habitat crossed with random words, `v(e₃) ∈ [h, 2h)` — 192/192 at `h=16`,
1056/1056 at `h=32`, zero outside; on random configurations `v < h` in 599/600.)*

## 2. The theorem `[P]`

`v(4) = 2h`, and in a DVR `4 \mid y ⟺ v(y) ≥ 2h`. So what the arc has actually been proving is:

> ### **SAFETY (`j = 3`): `e₃(U) ≢ 0 \pmod 4` for every pair-free `U ⊆ μ_{2h}`.**

One congruence. "Layer 3" is *mod 2*, "layer 4" is *mod 4*, and they are not two theories.
*(And pair-freeness is: `u ↦ u²` — the FRI fold — is injective on `U`.)*

## 3. The split, in two lines `[P]`

Write `u_s = (−1)^{ε_s} ζ^s`. Since `(−1)^ε = 1 − 2ε`,

> ### `e₃(U) ≡ E − 2·\sum_{s∈S} ε_s D_s \pmod 4`, `E := \sum_T ζ^{ΣT}`, `D_s := \sum_{T∋s} ζ^{ΣT} = ζ^s e₂(U∖u_s)`.

Two consequences, both of which the arc obtained the long way:

- **the first digit is word-free** (R589's window theorem — here, one line);
- **the word enters only linearly, at the second digit** (the whole `[LIN]` layer).

And the case split is forced: if `E ≢ 0 (mod 2)` we are done immediately; otherwise `E = 2E'` and
the condition becomes `E' ≢ Σ ε_s D_s (mod 2)`. **No Newton identities, no wrap/carry vector, no
mass sieve appears anywhere in this derivation.** The carries of R608–R625 were an artefact of
choosing integer representatives for `ΣT`; here `ζ^{ΣT}` has no representative to choose.

*(Verified against the exact `e₃(U) mod 4` on random words: 32/32, 176/176, 832/832.)*

## 4. The kill is transversality `[P]`

`D_s = ∂e₃/∂(\text{point } s)`, so the map `ε ↦ Σ ε_s D_s` is the **differential of the record**
restricted to the word directions. Writing `P = Σ_s ε_s x^s ∈ V_S := \mathrm{span}\{x^s : s ∈ S\}`
and reducing mod 2:

> ### `Φ(P) = σ₃(P) + e₂·P + f·P²` (using `σ₂(P) = P²`), and `Φ(f) = 3e₃ = e₃` — **Euler's relation**, so `Φ(f) = 0` exactly on a collision.

The word directions are the **fibre directions of the fold** (`ε_s` flips `u_s` to its other square
root). Hence:

> ### **THE KILL: `E/2 ∉ Φ(V_S)` — the record's second digit is transverse to the fold's fibre directions.**

*(Verified 32/32, 176/176, 832/832 — identical to the certifier-law kill.)*

## 5. Two valuations, measured `[measured, 3 conductors, zero exceptions]`

> ### `v(f) = 2^t` **exactly** — the defect gap *is* a valuation — and `v(e₂) = 0`, i.e. `e₂` is a unit.

The first is the cleanest link yet between the defect's depth and the ring: R621's matched-depth web
and R629's `2^t` are both this one number. The second explains why `Φ` is dominated by its `σ₃` part.

## 6. The rank is R627's digit law `[P]`

`σ₃(w) = w·τ` with `τ = 1+x+x²`, and `x = 1+w` gives `τ = 1+w+w²`, so `σ₃(w^k) = w^k τ^k` and

> ### `v\big((σ₃+1)w^k\big) = k + v(τ^k+1) = k + 2^{v₂(k)} = k + \mathrm{lowbit}(k)` — **R627 §2's digit law**, now read as the rank profile of the kill's operator.

Hence `rank(σ₃+1) \bmod w^g = \#\{k + \mathrm{lowbit}(k) : k ≥ 1\} ∩ [0,g)`, i.e.

| `g` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| rank | 0 | 0 | 1 | 1 | **2** | **2** | 3 | 3 |

with image `\mathrm{span}\{w²+w³,\ w⁴\}` at `g = 6`. *(Formula and computation agree at `h = 32, 64`.)*

**This is where R633's unexplained constants come from.** `rank(Φ \bmod w^6) = 2` **universally**
(measured, all three conductors), matching `rank(σ₃+1) \bmod w^6 = 2`; and the escape levels
`\{5,6\}` are exactly where that rank reaches 2. The remaining gap is honest: `Φ = σ₃+1` only up to
`(e₂+1)P + fP²`, and `v(e₂+1)` is often as small as 2, so the agreement of ranks is *not yet proved*
— and indeed the image is **not always** `\mathrm{span}\{w²+w³,w⁴\}`: across the whole habitat at
all three conductors it takes exactly **5 distinct values**, all of dimension 2.

> ### So the kill's final finite form: **`E/2 \bmod w^6` avoids one of five specific planes in `𝔽₂^6`** — conductor-free, scale-free, five cases.

## 7. What this retires

| carried machinery | status after this round |
|---|---|
| the two-dimensional "digit × depth" filtration | **one valuation**; digits are its blocks (§1) |
| carries / wraps / the ALI quotient's augmentation | **gone** — an artefact of integer representatives (§3) |
| Newton's identities as the entry point | **demoted** — `(−1)^ε = 1−2ε` does the split; Newton reappears only as Euler's relation `Φ(f) = e₃` (§4) |
| the mass sieve `m ≡ 1,2 (4)` | one line: `ε(e₂) = C(m,2)`, the depth-0 residue |
| "layer 3" vs "layer 4" as separate theories | **mod 2** and **mod 4** of one congruence (§2) |
| norms | a **different place** (`𝔭`, split) — not part of this story at all |

## 8. What remains, in the new language

1. **Which `S` have `E ≡ 0 (mod 2)`?** — the co-ball law's `⊆` direction and R627's realization
   theorem, unchanged, but now stated as: *characterise the supports whose record is even*.
2. **Why is `rank(Φ \bmod w^6) = 2` and why exactly five planes?** — §6's gap. The `σ₃+1` part is
   proved; the contribution of `(e₂+1)P + fP²` is not. This is a finite question about
   `𝔽₂[w]/w^6`.
3. The per-prime side (R630–R632) is untouched and lives elsewhere.

## 9. Fences

- `[P]`: §1 (standard: `Φ_{2h}(1) = 2`), §2, §3 (the mod-4 identity), §4 (the operator and Euler),
  §6's digit law and the rank formula.
- `[measured, zero exceptions at `h = 16, 32, 64`]`: §1's block statement, §3–§4's agreement with the
  exact record, §5's `v(f) = 2^t` and `v(e₂) = 0`, §6's `rank(Φ \bmod w^6) = 2` and the count of five
  images.
- Not claimed: that this proves anything the arc had not already proved. It re-derives the two layers
  in coordinates where each is two lines, and it explains R633's constants — it does not close §8's
  items.
- Honest correction of emphasis: §6's first draft of this reasoning attributed the rank to
  `Φ ≡ σ₃+1 (\bmod w^6)`; measuring `v(e₂+1)` (often 2) refutes that, so the rank agreement is a
  coincidence-shaped fact still to be explained, not a derivation.

**The prize is not proved.**
