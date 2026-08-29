# THE PRIZE — ROUND 695 (2026-08-29): **COMPLETENESS RESTATED** — pullback is a depth condition, defect is an arc count, and the target is isoperimetric

**Symbolic round — no computations run.** Works the completeness statement ("every collision is a
pullback plus bounded defect") into a form where both halves are measured by objects the ledger
already tracks.

---

## 1. PULLBACK IS A DEPTH CONDITION `[P]`

`S` is a union of cosets of `nℤ` ⟺ `S + n = S` ⟺ `(1+x^n)e₁(S) = 0`, and `1+x^n = w^n` for `n` a
2-power, so

> ### `S` is a **pullback at scale `n`** ⟺ `v(e₁(S)) ≥ h − n`.

`α = v(e₁)` therefore *measures pullback-ness directly* — the deeper the configuration, the coarser
the scale at which it is genuinely a pullback, with the finest such scale `n = h − α` (rounded up to
a 2-power).

*Check (`h = 8`, `S = \{1,2,3,5,6,7\}`, `α = 4`):* a union of `4ℤ`-cosets — `\{1,5\}∪\{2,6\}∪\{3,7\}` —
and **not** of `2ℤ`-cosets, since `α < 6`. ✓ Also: `α ≥ h/2` ⟺ pullback at the coarsest nontrivial
scale ⟺ the **Gaussian stratum** (R686).

## 2. DEFECT IS AN ARC COUNT, NOT A POINT COUNT `[P]`

Tripling acts on each ⟨3⟩-orbit as a cyclic shift, so for `S` meeting the orbits in maximal runs,

> ### `|S Δ 3S| = 2r`, `r` = the total number of **arcs** of `S` across all orbits.

**An arc may be long**, so "bounded defect" permits large point-sets — a correction to the loose
reading carried since R672 (the census's cherries were small, which made the two readings look the
same). Equivalently `r` is the **edge-boundary of `S` in the ⟨3⟩-cycle graph**, so:

> ### completeness is an **isoperimetric** statement — every phase member has small edge-boundary in the cycle graph — not a cardinality one.

## 3. WHAT THE PHASE FORCES ON THE ARCS `[P]`

The defect's indicator is a sum of arc-boundary pairs:
`e₁(S Δ 3S) = Σ_{arcs} x^{a}(1 + x^{(3^ℓ−1)a})`, each term of **ruler-quantized** depth
`2^{v₂(a) + v₂(3^ℓ−1)}`, with LTE giving `v₂(3^ℓ−1) = 1` (`ℓ` odd) and `2 + v₂(ℓ)` (`ℓ` even).

The phase says this equals `f·G`, of depth `α + β'` with `β' = min(2^{v₂(α)}, v(c(u₁)))` (R687).
Since every arc term has depth `≤ h/2` (a lowbit never exceeds `h/2`):

> ### **either `α + β' ≤ h/2`, or the arc terms tie and cancel in groups.**

And by the depth–weight bound (R678) applied to the defect set,

> ### `r ≥ h / (2(h − α − β'))` — **deep configurations require many arcs.**

## 4. THE OPEN HALF, PRECISELY `[C]`

§3 bounds `r` from **below**. Completeness needs it from **above**, and the two are not symmetric:
the depth–weight bound has no converse (a large set can be shallow). So the statement to prove is

> ### **the arc count `r` of any phase member is bounded** — equivalently, the phase equation `Σ_{arcs} x^a(1+x^{(3^ℓ−1)a}) = f·G` has no solutions with many arcs.

The instruments pointed at it: the arc terms are 2-power quantized (§3), so many arcs must either
occupy many distinct depths — exhausting the `log₂h` available rungs — or cancel in groups, which
is the cascade the exchange arc analysed (`SYNTHESIS_THE_EXCHANGE`: cascades collapse
multiplicatively into one pair times transparent factors).

## 5. STATUS

`[P]` §§1–3; `[C]` §4. Asserts owed: the pullback/depth equivalence; `|S Δ 3S| = 2r` on the
censuses; the arc-term depth formula; and the lower bound of §3 against the measured `α`, `β`, and
defect sizes.

**Safety(3) is not proved; the prize is not proved.**
