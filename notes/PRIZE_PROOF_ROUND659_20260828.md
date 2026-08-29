# THE PRIZE — ROUND 659 (2026-08-28): **THE IMAGINARY HYPERPLANE** — the Gaussian stratum is the imaginary (hyper)plane of the boolean/duadic ring, mod 2 a *dual number* rather than a field; its sporadics **contribute exactly zero when seen from the origin** — which is why the origin certificate misses them — and one rung below the horizon they are explained

**Script:** `experiments/r659_imaginary.py` (assert-driven, all sections pass). Reframes R656–R658
in the origin/horizon language, per the session's instruction.

---

## 0. THE LEVEL CONVENTION, SETTLED `[corpus]`

R447: *"the horizon is the Merkle root; the origin is the leaf side."* CHAIN_PAPER 618: *"one fold
carries the horizon end to the origin end."* Item 55: *"Verifying = horizon → origin"* is the rigid,
quantized direction; `e₁` (the sum) is the shallowest mix, at the origin end.

> ### The configuration/words are given at the **HORIZON**, so the starting conductor is **level 0 = the horizon**, and each `(1+i)` fold is **one rung toward the origin**. R658's "fold level `k`" therefore reads "`k` rungs below the horizon". The origin view is the **sum** — the augmentation `ε`.

## 1. THE COMPLEX STRUCTURE IS A DUAL NUMBER `[P + verified]`

Let `τ :=` multiplication by `x^{h/2}` (the `i`-action). Since `h/2` is a 2-power,
`x^{h/2} = 1 + w^{h/2}`, so `τ − 1 = w^{h/2}·` and

> ### `(τ−1)² = w^h = 0`. **Mod 2 the complex structure is a DUAL NUMBER, not a field** — `i` is a *nilpotent* direction, and its kernel and image coincide:
> ### `I := (w^{h/2}) = ker(τ−1) = im(τ−1) = ker(π)` — a **self-annihilating hyperplane** of dimension `h/2`: **the imaginary hyperplane.**

This is why the "Gaussian corner" behaves unlike `ℤ[i]` upstairs: mod 2, `(1+i)² = 2 = 0`, so the
imaginary direction is not a rotation but a *degeneration*. Both `R_h/I` and `I` are `≅ R_{h/2}` —
the ring one rung below, twice over.

## 2. THE ORIGIN CANNOT SEE THE IMAGINARY `[P + exhaustive]`

`ε(I) = 0` — immediate, since `I ⊆ (w)`. Now the census is rotation-closed (`S ↦ S+1` sends
`F ↦ x³F`), and `3` is invertible mod `h`, so `k ↦ 3k` permutes the exponents and the origin-view of
a whole rotation orbit collapses:

> ### `Σ_k x^{3k}F = (Σ_j x^j)·F = w^{h−1}·F = ε(F)·w^{h−1}`.

So **each orbit contributes `ε(F)` times the socle, and nothing else.** Verified exactly at
`h = 8, 16, 32`. Splitting the census by that value:

| `h` | `ε(F) = 1` → contributes the socle | `ε(F) = 0` → contributes **ZERO** | XOR of all `F` |
|---|---|---|---|
| 8 | 4 | 0 | 0 |
| 16 | 32 | 8 | 0 |
| 32 | 512 | **144** | 0 |

> ### **The Gaussian sporadics are exactly the members that cancel from the origin.** That is not a coincidence of the certificate — it is the *reason* R656's origin certificate (`ε(F) = 1`) misses precisely them, and the reason the census as a whole sums to zero there.

## 3. ONE RUNG BELOW EXPLAINS THEM `[P + exhaustive]`

`I ≅ R_{h/2}` via `g ↦ g/w^{h/2}`, so the same origin view, applied one rung below, sees what the
horizon could not: `ε(g/w^{h/2}) = digit_{h/2}(g)`. Operationally the real projection `π` — R658's
`(1+i)` descent, which carries the kill equation to *itself* one conductor down — resolves every one
of them. The three views, and what each certifies:

| view | test | `h=8` | `h=16` | `h=32` |
|---|---|---|---|---|
| **(i) origin, at the horizon** | `ε(F) = 1` | 4 | 32 | 512 |
| **(ii) depth, at the horizon** | `v(F) < ν` | 0 | 0 | 64 |
| **(iii) origin, one rung below** | `π(F) ∉ span{π(row)}` | 0 | 8 | **80** |
| | **certified** | **4/4** | **40/40** | **656/656** |

View (i) is R656's theorem (proved, all conductors). View (iii) is the `(1+i)` descent, and on the
Gaussian stratum its content is R658's normal form `Ψ'(x^s) = x^s·e₁(S̄∖s)²` — the leave-one-out
sums, with the `Q`-half decoupling because `b = c²` is a perfect square.

## 4. THE PICTURE, IN ONE PARAGRAPH

The boolean/duadic ring carries a nilpotent complex structure whose imaginary hyperplane `I` is
invisible to the origin. A rung-3 collision candidate is certified by looking from the origin at the
horizon — and that look sees *nothing at all* for the members whose obstruction lies in `I`, because
their whole orbit sums to zero there. Those are the Gaussian sporadics. Folding by `(1+i)` moves one
rung toward the origin, where `I` becomes the whole ring and the same look now separates them.
**Two looks from the same point, one rung apart, certify the entire census at every conductor
tested.**

## 5. STATUS

**Proved, all conductors:** the dual-number structure and the three descriptions of `I`; `ε(I) = 0`;
the orbit identity `Σ_k x^{3k}F = ε(F)w^{h−1}` and hence the exact cancellation of the Gaussian
sporadics from the origin; view (i) (R656); the descent identity and Gaussian normal form (R658).

**Not proved:** that view (iii) always fires. It is a rank statement one rung below — in half the
dimension, with closed forms, and decoupled on the Gaussian stratum. **The prize is not proved, and
safety(3) is not proved**; what this round supplies is the reason the residue exists at all and the
exact place from which it is visible.
