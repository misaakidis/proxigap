# THE PRIZE — ROUND 379 (analytic; the entropy ledger): **the fold itself is Landauer-free — it is a reversible (invertible) computation, which is *why* the tree is exact; the erasure happens at the read-out: the certificate/shadow map erases exactly `\log_2(4/3)` Hartley bits per quotient pair (the indistinguishable states are `\{both, neither\}` — the kissing pair *is* the erased distinction), totalling `\log_2 D ≈ 23.7` bits at the prize — which is precisely the list/MCA level separation: the gap between the two grand challenges is the Landauer cost of reading the challenge; the `p`-place may erase more (a dirty prime = extra erasure), and the safety margin is the statement that at most `2.2`–`2.85` bits of extra erasure credit exist; availability is the budget ledger — the reachable exponent halves per fold, so only the first two levels can pay the allowance** — **(379-A)** the butterfly `(a,b) \mapsto (a+ωb, a-ωb)` is an isomorphism (`2, ω` invertible): the fold is a **reversible computation**, no many-to-one anywhere, zero Landauer cost — this is the thermodynamic reading of "unique lift, no Merkle collisions" (375-A), and reversibility *is* the tree's exactness (a reversible map cannot create the collisions whose absence 335-B recorded as zero kissing); **(379-B)** the irreversibility is concentrated in the **shadow**: per antipodal pair of the quotient, the four configuration states `\{∅, +, -, \text{both}\}` map to three values `\{0, +t, -t\}` — the erased distinction is `\{both\} \leftrightarrow \{∅\}`, the crystal's own involution — an erasure of `\log_2 4 - \log_2 3 = \log_2(4/3) ≈ 0.415` Hartley bits per pair (`0.5` Shannon bits at uniform occupancy), and over the `n/4 = 64` quotient pairs the total is `\;\log_2 D = 23.7\;` bits at the prize: **exactly the height of the step between the list level and the MCA level (365-D)** — the two grand challenges differ by the entropy the read-out must erase; **(379-C)** at the `p`-place, ternary-genericity says the evaluation erases **nothing further** (the char-`0` image injects); a char-`p` defect is literally an **extra erasure** — two configurations merged by the prime that no place upstream merged — and the safety side is an erasure budget: across all lines, at most `2.2`–`2.85` bits of extra erasure credit separate the measured census from the allowance, with the `w ≈ 64` shell the only un-priced erasure channel; **(379-D)** availability (R336 §4) is the free-energy ledger of the recursion: each fold halves the exponent the level can spend against the fixed allowance `2^{127}`, so only depths `0` and `1` can pay — the answer sits at rung `2` for **two independent reasons that now agree**: the filtration's rank-`2` birth (the first radius where generic windows certify nothing) and the entropy budget's death after two levels

> **REFINED IN ROUND 380 (2026-08-19).** 379-A/B correctly price the erasure but mislocate it.
> There are two folds: the *split* (butterfly, both outputs — reversible; the prover's fold)
> and the *merge* (the Merkle-style 2-to-1 — the domain descent, and the verifier's
> `γ`-combination). **Landauer is paid at the merge**, per the user's reading: the per-pair
> `4 \to 3` collapse is the merge's own erasure (push-forward of the indicator under squaring),
> not a separate read-out phenomenon; the certificate map is a linear hash factoring through
> the merges, and its entire loss is ONE merge — the first one the family has not pre-paid.
> See R380.

**2026-08-19.** Analytic; no computation. Answers "is that the entropy/Landauer of the fold?"
— no for the fold, yes for the shadow, and the number was already on the ledger under another
name. Sources: R365-B/D, R375-A, R336 §4, R378; Landauer's principle used as an accounting
convention, not as physics.

---

## 1. 379-A — the fold is reversible; exactness is reversibility

Landauer's principle prices *erasure*: a computation costs only where it is many-to-one. The
fold stage is one-to-one — `(a, b) \mapsto (a + ωb,\ a - ωb)` inverts by
`a = \tfrac12(u+v)`, `b = \tfrac{ω^{-1}}2(u-v)` — at every admissible prime. So the entire
tower, run to any depth, erases nothing: **the fold's Landauer cost is zero**, which is the
thermodynamic restatement of unique lift (375-A) and the reason the tree contributes exactness
(zero kissing, exact strata) rather than bounds. A reversible circuit cannot lose the
information whose loss would be a collision.

## 2. 379-B — the erasure is the shadow, and its size is the level separation

The read-out is not reversible. Reading the challenge value from a configuration collapses,
per antipodal pair of the quotient domain:

```
configuration states (4):   { }    {+t}    {-t}    {+t,-t}
value contributed     (3):    0     +t      -t        0
erased distinction       :   "both" vs "neither"  --  the crystal's involution
```

* **Hartley (counting) erasure**: `\log_2 4 - \log_2 3 = \log_2(4/3) ≈ 0.415` bits per pair —
  this is the exponent of the family/image ratio, `D ≈ (4/3)^{P}/\sqrt{\pi P}` (365-B), and at
  the prize `\log_2 D = 23.7` bits.
* **Shannon erasure** at uniform occupancy: `2 - H(\tfrac12,\tfrac14,\tfrac14) = 0.5` bits per
  pair — the set-biased ledger; large fibres hold most sets, so the typical multiplicity
  exceeds the value-uniform mean, consistently.

> ### **The list/MCA level separation *is* this erasure** (365-D: `\log_2 D` is the height of the step): the list challenge counts configurations, the MCA challenge counts read-out values, and the two grand challenges differ by exactly the Landauer cost of the reading. The "kissing pair is the kernel of the shadow" (365-B) is the same sentence: the erased bit per pair is the crystal's defining involution.

## 3. 379-C — the `p`-place as an erasure budget

Upstream of `p`, the accounting is exact: the tree erases nothing (379-A), the shadow erases
`\log_2 D` (379-B), and the char-`0` image is what remains. The evaluation at the named prime
is one more map; ternary-genericity (paper §12) is precisely the statement that it is
**erasure-free** on the relevant vectors. A char-`p` defect — two char-`0` values merged mod
`𝔭` — is an *extra erasure*, performed by the prime and by nothing upstream; 374-C bounds where
such erasures can occur (one coordinate, one level, inside the `ℓ^2`-window); and the safety
margin is an erasure *budget*: the measured census sits `2.2`–`2.85` bits under the allowance,
so the prize's universal half is the assertion that all lines together hold at most that much
un-priced erasure — with the `w ≈ 64` shell (375-D) the only channel not yet priced.

## 4. 379-D — availability is the free-energy ledger

Each fold halves the quotient dimension, hence halves the exponent a level can spend: the
ladder's image sizes `\tfrac{3^{n/2^{h+1}}\pm1}{2}` fall from `2^{201.9}` (rung 1) through
`2^{100.4}` (rung 2) to `2^{49.7}` (rung 4), against a *fixed* allowance `2^{127}` — R336 §4's
"only depths 0 and 1 can reach the allowance", now read as a budget: the recursion's spendable
entropy halves per level while the price stays constant. The answer point sits at rung `2` for
two independent reasons that now agree: **the rank-`2` birth** (Part 1's filtration: the first
radius where a generic window certifies nothing) and **the budget's death** (the first level
whose ladder value undercuts the allowance). One is linear algebra, the other is entropy
accounting; the designed instance placed them at the same integer.

## 5. Status

```
379-A  the fold: reversible, Landauer cost 0 -- exactness = reversibility (375-A restated).
379-B  the shadow: log2(4/3) Hartley bits erased per quotient pair ({both} vs {neither},
       the crystal's involution); total log2 D = 23.7 bits at the prize = the list/MCA
       level separation (365-D). Shannon ledger 0.5 bits/pair, set-biased, noted.
379-C  the p-place: ternary-generic = erasure-free evaluation; char-p defects = extra
       erasures, window-localized (374-C); safety = a 2.2-2.85-bit erasure budget with one
       un-priced channel (w ~ 64).
379-D  availability = the budget halving per fold; rung 2 = rank-2 birth AND budget death.
OPEN   unchanged; the entropy language renames, it does not bound.
```

## Fences

Landauer's principle is used here as an accounting convention for many-to-one maps (Hartley/
Shannon bit-counts); no thermodynamic claim is made or needed. 379-B's identity is R365's
theorem re-read; the per-pair independence behind the Shannon figure is exact for the
unconditioned cube and approximate under the size constraint. 379-C's "erasure-free" is the
ternary-generic hypothesis, not a theorem at the named prime — that is K5, unchanged. 379-D's
convergence of the two reasons at rung `2` is a feature of the designed parameters (`ρ = 1/2`,
`ε^\ast = 2^{-128}`, `\|𝔽\| ≈ 2^{255}`), not a general law. No experiments run.

**The prize is not proved.** The ledger in one line: the fold is free, the shadow costs
`23.7` bits and is exactly the distance between the two challenges, the prime is allowed
`2.2`–`2.85` bits of erasure across every line at once — and proving it stays within budget is
the universal half.
