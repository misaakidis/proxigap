# THE PRIZE — ROUND 659 (2026-08-28): **THE IMAGINARY HYPERPLANE** — the Gaussian stratum is the imaginary (hyper)plane of the boolean/duadic ring, mod 2 a *dual number* rather than a field; its sporadics **contribute exactly zero when seen from the origin** — which is why the origin certificate misses them — and one `(1+i)` fold coarser they are explained

**Script:** `experiments/r659_imaginary.py` (assert-driven, all sections pass). Reframes R656–R658
in the origin / imaginary-plane language of the session's instruction, and **corrects the level
convention** an earlier draft of this round took from the corpus.

---

## 0. THE LEVEL CONVENTION — **corrected; "horizon" is NOT safely banked** `[owned]`

An earlier draft of this round asserted "horizon = Merkle root, origin = leaf side" on the strength
of R447 §2b / CHAIN_PAPER item 55. **That is not a safe premise: the corpus uses "horizon" in at
least four mutually incompatible senses.**

| passage | what "horizon" means there | direction of the fold |
|---|---|---|
| R447 §2b, item 55 (marked *"(user, mid-round)"*) | the high-**rung** end `e_m`, called the Merkle root; `e₁` = "the leaf side" | rung axis, not the tree axis |
| item 57 (the rates) | the **coarse** end: *"the fold `x ↦ x^{2^τ}` merges `μ_{2^τ}`-cosets **onto** the interpolation horizon (`n/2^τ = κ`)"* | folding runs **toward** the horizon |
| item 43/280 | *"**Root tree** = the cyclotomic tower; **horizon tree** = its real subfield"* — two **different** trees | — |
| R586 | *"the horizon = the **all-leaves-occupied** tree"* | horizon ↔ **leaves** |
| CHAIN_PAPER 615–618 (pairing-stratum axis) | the fully pair-free stratum, *"at **level 0**"*; *"one fold carries the horizon end to the origin end"* | horizon → origin |

Item 57 and R586 point in opposite directions; item 280 makes "horizon = the Merkle root"
impossible to read literally; and R447's line is a mid-round metaphor on the **rung** axis, imported
without derivation. So the word cannot carry a convention. **Stated without it:**

> ### **Level 0 = the full domain `μ_h`** — `h` cells, the finest resolution, and where the configuration/words are given. Each `(1+i)` fold **merges antipodal cells**, `μ_h → μ_{h/2}`: one level **coarser**. The ladder therefore runs **fine → coarse** (all leaves occupied → the root), which is R586's and item 57's direction, not R447's.

The **origin view** is unaffected and is the one piece of that vocabulary that is unambiguous:
CHAIN_PAPER 22, *"sums of roots of unity vanish about the origin"* — the origin is `0 ∈ ℂ`, so
*seen from the origin* = **the sum** = the augmentation `ε`. Everything below uses only that.

**Nothing mathematical in this round changes** — only the naming. Where the text says "one rung
below", read "one `(1+i)` fold coarser".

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

## 3. ONE FOLD COARSER EXPLAINS THEM `[P + exhaustive]`

`I ≅ R_{h/2}` via `g ↦ g/w^{h/2}`, so the same origin view, applied one fold coarser, sees what the
level 0 could not: `ε(g/w^{h/2}) = digit_{h/2}(g)`. Operationally the real projection `π` — R658's
`(1+i)` descent, which carries the kill equation to *itself* one conductor down — resolves every one
of them. The three views, and what each certifies:

| view | test | `h=8` | `h=16` | `h=32` |
|---|---|---|---|---|
| **(i) origin, at level 0** | `ε(F) = 1` | 4 | 32 | 512 |
| **(ii) depth, at level 0** | `v(F) < ν` | 0 | 0 | 64 |
| **(iii) origin, one fold coarser** | `π(F) ∉ span{π(row)}` | 0 | 8 | **80** |
| | **certified** | **4/4** | **40/40** | **656/656** |

View (i) is R656's theorem (proved, all conductors). View (iii) is the `(1+i)` descent, and on the
Gaussian stratum its content is R658's normal form `Ψ'(x^s) = x^s·e₁(S̄∖s)²` — the leave-one-out
sums, with the `Q`-half decoupling because `b = c²` is a perfect square.

## 4. THE PICTURE, IN ONE PARAGRAPH

The boolean/duadic ring carries a nilpotent complex structure whose imaginary hyperplane `I` is
invisible to the origin. A rung-3 collision candidate is certified by looking from the origin at level 0 — and that look sees *nothing at all* for the members whose obstruction lies in `I`, because
their whole orbit sums to zero there. Those are the Gaussian sporadics. Folding by `(1+i)` moves one level coarser, where `I` becomes the whole ring and the same look now separates them.
**Two looks from the same point, one fold apart, certify the entire census at every conductor
tested.**

## 5. STATUS

**Proved, all conductors:** the dual-number structure and the three descriptions of `I`; `ε(I) = 0`;
the orbit identity `Σ_k x^{3k}F = ε(F)w^{h−1}` and hence the exact cancellation of the Gaussian
sporadics from the origin; view (i) (R656); the descent identity and Gaussian normal form (R658).

**Not proved:** that view (iii) always fires. It is a rank statement one rung below — in half the
dimension, with closed forms, and decoupled on the Gaussian stratum. **The prize is not proved, and
safety(3) is not proved**; what this round supplies is the reason the residue exists at all and the
exact place from which it is visible.
