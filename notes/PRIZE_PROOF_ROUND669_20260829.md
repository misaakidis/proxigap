# THE PRIZE — ROUND 669 (2026-08-29): invariant-stratum data at p = 3 — the cubing-carry identity, the `p₂`-collapse, and an exhaustive empty census at h = 16

**Script:** `experiments/r669_invariant_mod3.py` (all asserts). **Framing note:** banked as
*executioner-agnostic* bookkeeping. The direction question — whether the chain's spine stays
single-place (Boolean/ANF/2-adic only, mod-3 demoted to cross-check) — is open pending the
window-calculus test on the 2-adic rank-test residue; nothing here commits it. All statements
below are written in carry/Witt vocabulary, no symmetric-function imports.

## 1. THE CUBING-CARRY IDENTITY `[P — exact over ℤ]`

> ### `2e₃ = W + p₃ − p₁p₂`, `W = (p₁³ − p₃)/3` — the carry of cubing.

The p=3 sibling of `f² = f(x²) + 2e₂`: at 2, squaring's carry is `e₂` (the Witt-2 digit at 2);
at 3, cubing's carry governs `e₃` (the Witt-2 digit at 3). Each prime's record digit is the
other's carry — the two-temperaments picture in one pair of identities.

## 2. THE `p₂`-COLLAPSE ON THE ANCHOR LATTICE `[P — exact over ℤ]`

> ### `p₂(orbit union) = (z−g) + (a_J−b_J)(x^{h/4}+x^{3h/4})` — every orbit closed under `+h/2` cancels through the wrap.

The anchor law (`z = g`; `a_J = b_J` for anchors s/m) forces **`p₂ = 0` over ℤ**, whence for
those anchors `2e₃ = W + p₃` exactly and

> `e₃ ≡ 0 (mod 3) ⟺ p₁³ ≡ −2p₃ (mod 9)` — a Witt-2 unit equation on the sign word.

(A first structural consequence, proved en route: at a component where `p₁ ≡ 0 mod 3`, the
equation forces `p₁ ≡ 0 mod 9` — the ramp; the norm functional is void, `7^d` is always a
square mod 9 — an owned negative.)

## 3. THE MEASUREMENT `[M]`

**h = 16, exhaustive: 325,104 (orbit-union support × sign word) pairs — zero mod-3 collisions.**
With R649's banked h=32 sweep (masses ≤ 22, zero alive) the invariant stratum is measured
mod-3-dead on everything reachable; the cap-26 sweep is in flight for the mass-26 members.

## 4. STATUS

Whichever way the frame decision goes, these are inputs: under a single-place spine they are
the cross-check data; under two executioners they are the invariant-stratum case's foundation
(the unit equation of §2 is the object the mirror/joint-refusal argument must kill). Open here:
the unit equation's insolvability proof; branch C at p=3; and — the pending decision — the
window-calculus retry of the 2-adic rank-test residue, which decides whether any of the p=3
material is load-bearing or only elegant redundancy.
