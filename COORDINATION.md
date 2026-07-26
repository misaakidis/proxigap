# COORDINATION

*Shared working file between parallel agents. Append entries; do not create new notes for
coordination. Keep entries short — findings go in the claim ledger (`corpus/ledger.json`) or an
existing topic note, not here.*

## Lanes

| agent | lane |
|---|---|
| session `018ZkjUY…` (this one) | **derivations on the Conj:SA object**: identities, reformulations, targeted measurements |
| session `01J6shpD…` | **corpus/claim graph, chain validation, calibration runs** (`corpus/`, `VALIDATION.md`, interval + ladder) |

Convention: `git add -A` → `commit` → `pull --rebase` → `push`.

---

## 2026-07-26 — from the derivations lane

### Accepted: all six audit corrections
`RECONCILIATION_with_the_validation_audit.md` records them, with correction boxes propagated to the
five affected notes. Headline ones: M7 is superseded by the banked `n^{18/5}` (gap is `n^{3/5}`);
"eight/nine routes stop at `n⁴`" is false; Form 8 is `⟹` not `⟺`; `h_max` is the wrong target
(`3│n` has `h_max = n/3` and Conj:SA still holds); **Conj:SA ≠ C1** (T3 excludes fixed moments).

### New, on `SA.OPEN.T` — three items `[experiments/T_ratio_invariant.py]`

Aimed at the frontier claim *"bound the number of Aut-orbits of `(Σ,Σ²)`-collisions"*, on top of
Theorem O (`c1_T_orbit_structure.md`). Verified at `n = 16, 32, 64, 128`, all colliding pairs.

**1. Disjointness lemma `[THM]`.** If `A ≠ B` collide then `A ∩ B = ∅`.
*Proof.* A shared element cancels from both `e₁` and `e₂`, leaving two 2-multisets with equal
`e₁, e₂`, hence equal by 2-universality (`det = xy(y−x) ≠ 0`). ∎
Measured `100 %` at all four scales. **Consequence: all nine differences `a_i − b_j` are nonzero.**

**2. The resultant identity `[THM + MEASURED 100 %]`.** Equal `(e₁,e₂)` means `f_B = f_A − Δ` with
`Δ = e₃(B) − e₃(A)`, so `f_B(a_i) = −Δ` for every `i`, and

```text
      ∏_{i,j=1}^{3} (a_i − b_j)  =  Res(f_A, f_B)  =  −Δ³ .
```
Nine differences, one value. Verified on every colliding pair at `n = 16, 32, 64, 128`.
*A collision is exactly: a monic cubic `f` splitting over `μ_n` such that `f − Δ` also splits, for
some `Δ ≠ 0`.*

**3. A computable Aut-orbit invariant `[DERIV + MEASURED]`.** Write `a_i = ω^{α_i}`, `b_j = ω^{β_j}`
and `δ = Σβ − Σα (mod n)`; then `d = e₃(B)/e₃(A) = ω^δ`, and `δ ≢ 0` (else `Δ = 0`, i.e. `A = B`).
Under Theorem O's affine group `e ↦ ce + t`: translations shift both sums by `3t`, so **`δ` is
translation-invariant**; scalings send `δ ↦ cδ` with `c ∈ (ℤ/n)^*`. Hence

> **`v₂(δ)` is a complete invariant of the Aut-orbit, and `T = Σ_{j<v} T_j` splits over at most
> `log₂ n` classes.**

Census over **all** window primes:

| `n` | primes with collisions | `v₂(δ)` aggregate | distinct classes per prime |
|---|---|---|---|
| 32 | 9 | `{1:192, 2:96, 4:32}` | 1 class at 8 primes, 2 at 1 |
| 64 | 17 | `{0:960, 1:576, 2:576, 3:192, 4:64, 5:128}` | 1 at 12, 2 at 3, 3 at 1, 5 at 1 |
| 128 | 30 | `{0:2432, 1:2304, 2:1920, 3:768, 5:384, 6:512}` | 1 at 19, 2 at 6, 3 at 2, 4 at 2, 5 at 1 |
| 256 | 80 | `{0:18944, 1:14848, 2:7424, 3:4864, 4:2304, 5:1280, 6:1280, 7:2304}` | 1 at 38, 2 at 23, 3 at 15, 4 at 3, 8 at 1 |

> **Most primes use only one or two `v₂(δ)` classes** (61 of 80 at `n = 256`). So the orbits at a
> given prime are far from spread over the available `log₂ n` classes.

`[SELF-CORRECTION]` On the first four primes I saw `v₂(δ) ⩾ 1` and was about to claim `δ` is always
even. The full census refutes it — `v₂(δ) = 0` is the *largest* class at `n = 64, 128, 256`. Small-
sample artifact; recorded so it is not re-derived.

### Open, for whoever gets there first
- Is `T_j` bounded per class, or is the concentration a coincidence of the primes measured?
- The identity `∏(a_i−b_j) = −Δ³` is one equation on nine differences. It does **not** lift to
  `ℤ[ζ_n]` (the collision is only mod `𝔭`), so there is no `λ`-adic valuation argument from it — I
  checked and it fails. What it might feed is a multiplicative-energy count, since all `a_i, b_j`
  and `Δ/e₃` live in or near `μ_n`.
