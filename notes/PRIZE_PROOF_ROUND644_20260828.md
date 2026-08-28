# THE PRIZE — ROUND 644 (2026-08-28, symbolic): THE TOWER KILL THEOREM — one W₂ certificate kills the δ-odd sporadic family at EVERY conductor; the kill is the non-lifting of the eigen-identity, transported exactly

**Script:** `experiments/r644_towerkill.py` (all transport laws asserted; theorem's conclusion
confirmed at h = 64 (16/16) and h = 128 (32/32)). Discharges R643 §6 item 3 for the
norm-born family. Two in-round slips caught by the machine before banking (§6).

---

## 1. THE REDUCTION [P]

For a pair-sibling member `S = 2A ∪ (2B+1)`, `B = {0,δ}`, the exact char-0 component split
reads, over `ℤ/4`:

> ### `E = C₀(x²) + x·C₁(x²)`, `C₀ = e₃(A) + z^{δ+1}e₁(A)`, `C₁ = (1+z^δ)·e₂(A)`

— the two components are precisely the **W₂-defects of (P1) and (P2)**. Both vanish mod 2
(that IS the eigenset condition), so `E/2 = V(x²) + xW(x²)` with intrinsic halves, and
`digit₀(E/2) = ε(V) + ε(W)`. Since every member has `|S| ≡ 2 (mod 4)` with even classes,
`im Φ ⊆ (w²)` (R638 §4), so:

> ### **KILL ⟺ `ε(V) + ε(W) = 1`** — the mod-2 identities hold but their mod-4 defects are jointly nontrivial at the unit digit. R643 §5's non-lifting principle, as one equation.

## 2. `ε(W) = 0` [P, one line]

`e₂(Y) ≡ 0 (mod 2)` makes `e₂(A) = z²ι(e₂(Y)) = 2·(unit)·ι(G)`, so
`W = (1+z^δ)z²ι(G)` and `ε(W) = ε(1+z^δ)·ε(G) = 0·ε(G) = 0`, whatever `G` is.

## 3. `ε(V)` IS A TOWER INVARIANT [P]

`e_j(2Y+1) = z^j·ι(e_j(Y))` exactly (representatives don't wrap), so

> ### `C₀ = z³·ι(Δ_Y)`, `Δ_Y := e₃(Y) + ŷ^c e₁(Y)` — the eigenset's own W₂-defect: `ε(V) = ε(Δ_Y/2)`,

and the defect transports exactly along the tower: **odd lift `Δ ↦ ŷ³ι(Δ)`, even lift
`Δ ↦ ι(Δ)`** (both exact — asserted). Translation wraps: set-translation over `ℤ/4` is
z-multiplication on the SIGNED configuration plus a sign flip at the wrapped element
(mod 2 hides this — §6); covariance is exact on signed configurations, and the flip changes
`ε(Δ/2)` by `C(|Y|−1,2)+1`, which is `0` for `|Y| ≡ 0 (mod 4)` [P: `C(4k−1,2) = (4k−1)(2k−1)`
odd] — true on the whole tower (`|Y| = 12`). Witnessed on all 16 translates.

## 4. THE BASE CONSTANT AND THE THEOREM

`ε(Δ/2) = 1` at the conductor-16 base [machine constant, one evaluation]. Hence:

> ### **THEOREM.** *Every member of the norm-born δ-odd tower — every pure parity lift, every translation, at every conductor `2^κ` — has `digit₀(E/2) = 1` and is therefore killed mod 4. The sporadic family born of the conductor-8 involution is safe, uniformly, by one transported certificate.*

Confirmed against the constructed members at h = 64 (16/16, `(ε(V),ε(W)) = (1,0)`) and
h = 128 (32/32). The kill is no longer a per-conductor verification anywhere on this family.

## 5. What the theorem means mechanically

The eigen-identity `e₃(Y) = ŷ^c e₁(Y)` is a mod-2 truth whose `W₂`-defect `Δ/2` carries a
**unit augmentation that no lift, translation, or assembly can shed** — the arithmetic form
of "invariance mod 2 cannot lift" (R643 §5), with the transport laws showing exactly *why*
the obstruction is conserved: pure lifts are wrap-free ring maps, and the one wrap that
exists (translation) is neutralized by the family's own cardinality law `|Y| ≡ 0 (4)`.

## 6. In-round corrections (caught by the machine before banking)

1. Naive translation covariance `Δ_{Y+1} = ŷ³Δ_Y` over `ℤ/4` is **false** — set-translation
   wraps one element past `z^μ = −1` (invisible mod 2; the same lesson as R638's kill-test
   sign bug, one level up). Corrected via signed configurations + the flip lemma (§3).
2. A base-representative twist mislabel (`c = 10` for the `c = 0` solution) — caught by the
   evenness assertion on `Δ`.

## 7. Open, in order

1. The same certificate scheme for the cube/cherry-web strata (their thin side is not a
   `{0,δ}` pair; the components change but the method is identical).
2. The fixed-origin theorem (R643 §6.1) — with it, §4's theorem covers ALL both-proper
   collisions with a 2-element class at every conductor.
3. The mod-3 face: B172's incompatibility should be this same defect-transport argument run
   at the record's prime.
