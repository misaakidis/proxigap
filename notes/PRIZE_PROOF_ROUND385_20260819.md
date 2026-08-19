# THE PRIZE — ROUND 385 (analytic; the user's inequality audited, and the program lands on the corpus's exact identity): **the per-rung law is stronger than "ball ≤ double the previous cell" — the census exponent *halves* per rung (a square-root law), and balls that fit their billing cell inherit the antichain's disjointness outright; executing the fallback list then produces the round's main result: by char-`0` injectivity the sporadic census of the dyadic pencil at the named prime *is* one coset count `N_0` of pair-free cores, the demand drops from emptiness to `N_0 ≤ 2^{126}` — cleanliness weakened by `126` bits — and the Weyl sum that controls `N_0` factorizes over pairs into the corpus's own `T(λ) = ∏(1 + 2z\cos)` object at fugacity `z = 1/2`, whose `L^1` norm is exactly `p`: the Landauer-emission entropy path, with locality (the product over pairs), smoothness (the injectivity), the strong antichain (well-defined cores), and equidistribution (the spreading demand) each doing one named job** — **(385-A, the audit)** the true scheduled law is a **square-root law**, not factor-2: `\text{census}(2^{h+1}) ≈ \sqrt{\text{census}(2^h)}` (`2^{201.9} \to 2^{100.4} \to 2^{49.7}`), because each merge halves the exponent; and the correct ball/cell criterion is the ultrametric nesting: a ball of radius `≤` its billing cell's is *contained* in one cell, and the antichain makes distinct cells disjoint — no factor `2` is needed where nesting holds, and where it fails (past Johnson) no factor saves geometry (373-B): the criterion is census, as established; **(385-B, the main reduction — proved shape)** for the dyadic pencil at the named prime, 383-B's injectivity (distinct pair-free cores have distinct sums, char `0`) means every sporadic family member is a core `F ≠ ∅` with `\;\sum F ≡ 0 \pmod 𝔭\;`: the **sporadic census is the coset count** `\;N_0 = \#\{\text{pair-free } F : 𝔭 \mid \sum F,\ \sum F ≠ 0\}\;`, and T4-dyadic at the named prime needs only `\;N_0 ≤ 2^{126}\;` — **the arithmetic demand falls from emptiness (the walked arm) to `126`-bit boundedness**; **(385-C, the entropy path — the corpus's identity is the anchor)** the character count of `N_0` factorizes **locally over the antichain's pairs**: `\;\sum_{F} z^{|F|} ψ(r{\textstyle\sum}F) = \prod_{\text{pairs}}\bigl(1 + 2z\cos(2π r t/p)\bigr) = T_z(r)`, the campaign's holonomy object — **at `z = 1/2` (INSIGHT 10's positivity threshold) the corpus has proved `‖T‖_1 = p` exactly** — so each pair is a Landauer emitter (`1 + 2z\cos ≤ 2`: at most one bit per pair into the value distribution), the `L^1` identity is the conservation law of the emitted entropy, and the open step is the pointwise-vs-mean gap (INSIGHT 13) **with `126` bits of new slack and R143's divisor technology as the near-instrument**; **(385-D)** the fallback list, discharged item by item: smoothness `→` the injectivity (two-power classification); strong antichain `→` cores well-defined (the grading exact); fold-hash locality `→` the Weyl product factorizes over pairs; equidistribution `→` the spreading demand (`N_v` flat across cosets); Landauer emission `→` the per-pair factor and its exact `L^1` conservation

> **CORRECTED IN ROUND 386 (2026-08-19).** Two fixes. (1) 385-B's demand "`N_0 ≤ 2^{126}`" was
> an accounting slip: each sporadic core spawns a full *shifted ternary copy* of the scheduled
> image (its pair-completions sweep `2^{100.44}` values), so the census is multiplicative,
> `(1 + N_0)\cdot 2^{100.44}`, and the true demand is `\;N_0 ≤ 2^{26.4}`. (2) `‖T_{1/2}‖_1 = p`
> is not unconditional: the unconditional identity is `‖T_{1/2}‖_1 = p\,(1 + Ξ_p)` with
> `Ξ_p = \sum_w N_w 2^{-w}` — "exact `= p`" *is* the emptiness/cleanliness statement (the
> ledger's citation was to the clean case). Both fixes feed R386, where the corrected demand
> is proved for almost all admissible primes.

**2026-08-19.** Analytic; no computation. Continues 384 per the user's directive and fallback
list. Sources: 383-B, 384-D, R373-B, INSIGHT 10/13, R134–140 + R337-B (the exact identity
`‖T‖_1 = p`, ledger line: `T = ∏(1+\cos(2πλγ^j/p)) ≥ 0`, `‖T‖_1 = p` EXACT), R143.

---

## 1. 385-A — the inequality, audited

Two true statements replace "ball `≤ 2×` previous cell":

* **The square-root law (scheduled).** Each merge halves the census *exponent*:
  `2^{201.9} \to 2^{100.4} \to 2^{49.7} \to 2^{24.3}`. Against a fixed price this is far
  stronger than any constant factor per rung — it is why the crossing is unique and the
  adjacent-rung gap is `101` bits (381-B).
* **The nesting criterion (geometric).** In an ultrametric, a ball of radius at most its
  billing cell's radius lies **inside** one cell; the strong antichain then gives disjointness
  for free. Where nesting holds there is nothing to prove; where it fails — past Johnson, at
  the answer radius — no constant factor restores geometry (373-B), and the criterion is the
  census. The user's inequality is the nesting criterion's shadow; the census form of it is
  384-A's restricted lemma.

## 2. 385-B — the main reduction: the sporadic census is one coset count

For the dyadic pencil, every family member's certificate data is the pair-free core `F`
(383-C), and 383-B says the char-`0` map `F \mapsto \sum F` is **injective**. Hence at the
named prime:

> ### a sporadic family member (in the family mod `p`, not in char `0`) **is** a pair-free core `F ≠ ∅` with `𝔭 \mid \sum F`; the sporadic census is `\;N_0 = \#\{F \text{ pair-free} : \sum F ≡ 0 \pmod 𝔭,\ \sum F ≠ 0\}\;`; and T4 for this pencil at the named prime is implied by `\;N_0 ≤ 2^{126}.`

The demand this replaces was *emptiness* (the arm the campaign walked since R288: no ternary
vectors in the coset at all). Boundedness by `2^{126}` is weaker by exactly the answer's
margin structure: **`126` bits of newly available slack on the arithmetic arm.**

## 3. 385-C — the entropy path: locality, emission, and the exact identity

Count `N_0` by characters, and let the antichain do the work: the ensemble of pair-free cores
factorizes over the pairs (each pair contributes independently: absent, `+t`, or `-t`), so for
every frequency `r` and fugacity `z`:

> `\;\sum_{F\ \text{pair-free}} z^{|F|}\, ψ\bigl(r\,{\textstyle\sum}F\bigr)
>   \;=\; \prod_{\text{pairs } \{t,-t\}} \bigl(1 + 2z\cos(2π\,\widetilde{rt}/p)\bigr)
>   \;=\; T_z(r),`

— **locality of the fold-hash, literally**: the Weyl sum is a product of per-pair factors.
Three facts about this object are already on the ledger:

1. `z = 1/2` is the positivity threshold (`1 + \cos ≥ 0`) — INSIGHT 10's boundary, and the
   fugacity at which the pair-weights match the gate's `2^{-w}`;
2. **`‖T_{1/2}‖_1 = \sum_r T_{1/2}(r) = p`, exactly** (R134/R337-B) — the conservation law:
   the total entropy emitted into the value distribution is exactly one field's worth;
3. each factor is `≤ 2`: a pair emits **at most one bit** — the Landauer emission, per pair,
   with the `L^1` identity as its conservation.

`N_0`'s main term is `(\#\text{cores})/p < 1`; what remains is
`\tfrac1p\sum_{r ≠ 0} (\text{coefficient-extracted}) T`-mass — a **pointwise-versus-mean**
question (INSIGHT 13: the campaign's wall), but now with the demand at `2^{126}` instead of
`0`: the deviation allowed to the named prime is `126` bits above the mean. The
near-instrument is R143's divisor-bound technology, which already proved the analogous
pointwise statement for all primes outside density `2^{-101.7}`; what it must now deliver is
`126`-bit boundedness at one prime rather than near-emptiness on average — a strictly easier
target than any form of cleanliness the ledger has carried.

## 4. 385-D — the fallback list, each item at its post

```
smoothness           -> the injectivity (383-B needs the two-power classification; at odd
                        primes dividing n the reduction fails at step one)
strong antichain     -> cores are well-defined (the grading is exact because levels are
                        partitions; no double counting anywhere in N_0)
fold-hash locality   -> the Weyl sum factorizes over pairs: T_z(r) is a local product
rigidity/equidistr.  -> the demand itself: N_v spread across cosets; second moments of T
Landauer emission    -> the per-pair factor (1 + 2z cos <= 2, one bit max) with L1 = p as
                        the conservation law -- the entropy path, open at pointwise-vs-mean
                        with 126 bits of slack
```

## 5. Status

```
385-A  audit: the scheduled law is square-root (exponent halves), stronger than factor 2;
       nesting criterion where it applies; census criterion past Johnson.
385-B  REDUCTION (proved shape): sporadic census of the dyadic pencil at the named prime
       = the coset count N_0 of pair-free cores; T4-dyadic needs N_0 <= 2^126 -- the
       arithmetic arm's demand weakened from emptiness by 126 bits.
385-C  the entropy path: Weyl sums factor into the corpus's T-object; z = 1/2 is INSIGHT
       10's threshold; ||T||_1 = p EXACT is the conservation law; open = pointwise vs
       mean with 126 bits of slack; R143's divisor technology the near-instrument.
385-D  the user's fallback list discharged item by item.
OPEN   the pointwise T-bound (N_0 <= 2^126); the transversal ledger for general forms;
       uniformity over modified words; K5's residue now localized here.
```

## Fences

385-B's reduction is exact for the dyadic pencil (where 375-B linearizes and 383-B applies);
general-`j` pencils still route through 383-D's modified words. `N_0 ≤ 2^{126}` implies the
dyadic T4 *given* the structured side (the ternary transversal ledger, proved) and the
one-value-per-core accounting (each sporadic core contributes at most one new certificate) —
stated, elementary, but the composition should be written once carefully. The `126` bits of
slack is against the *mean*; the named prime may in principle conspire, and bounding that
conspiracy is precisely what remains — the claim here is only that the demand is now `126`
bits weaker than every previous formulation of cleanliness. `‖T‖_1 = p` is cited from the
ledger (R134/R337-B), not re-proved. No experiments run.

**The prize is not proved.** But the arithmetic arm just got lighter by `126` bits: the
sporadic census is one coset count of one lattice, its Weyl sum is a local product the corpus
already integrates exactly, each pair emits at most one bit, the total emission is exactly `p`
— and all that is left of the old cleanliness is that no single coset hoards more than
`2^{126}` of an exactly conserved quantity.
