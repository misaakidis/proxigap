# THE PRIZE — ROUND 668 (2026-08-29): **THE MOD-3 KILL, FAMILY-WISE** — the merge of B172 and the classification begins: branch A dies at the record's own prime in four lines, at every conductor, every gap, every sign word

**Script:** `experiments/r668_mod3kill.py` (model-reduction lemma verified; all four proof steps
asserted; ~400K (pair, word) cases at h = 8, 16, 32 with zero survivors).

---

## THE THEOREM `[P]`

> ### Let `U` be any ternary configuration whose support is (a full parity class of `ℤ/h`) ⊔ (two points of the other parity) — any gap, any signs. Then **`e₃(U) ≢ 0 (mod 3)`**.

**Proof.** (1) *Parity split:* in `𝔽₃[x]/(x^h+1)` the even part of `e₃(U)` is `e₂(A)·e₁(P)`.
(2) *Unit lemma:* `3 ∤ 2h` makes the ring **étale**; `e₁(P) = x^p(σ₁+σ₂x^d)` vanishes in a
component only if `ζ^d = ±1` — impossible for a primitive `2h`-th root with `0 < d < h`. So
`e₂(A) = 0`. (3) *The wrap kills `p₂`:* `p₂(A) = Σδ²x^{2t} = Σx^{2t} = 0` (`t` cancels `t+h/2`
through `x^h = −1`); Newton at 3 gives `e₂ = 2e₁(A)²`. (4) *No nilpotents:* étale ⟹
`e₁(A)² = 0 ⟺ e₁(A) = 0 ⟺` every sign `≡ 0 (mod 3)` — impossible. ∎

Covers at every conductor: R661's family, **all of branch A** (the `(16,2)`, `(16,1,1)`,
half-run, deep-point classes — the proof needs *no* gap condition), for every sign word.

## THE MECHANISM — the two temperaments, now a theorem on a family block

At `p = 2` the ring is maximally **non-étale** — one nilpotent chain, which is where the
collisions live. At `p = 3` the *same* ring is **étale**: squaring detects vanishing exactly,
Newton is non-degenerate through `e₂`, and a ternary vector's mass — a 2-power, hence a **unit
mod 3** — cannot hide. B172's slogan *"the tower is protected by its own prime"* is now a
four-line proof on the first family block. Note also what is Witt data at each prime: at 2,
`e₂` is free and `e₃` follows; at 3, `e₂` is determined and `e₃` is free — the executioners
grip different digits, which is why two of them exist.

## THE MODEL-REDUCTION LEMMA `[P + verified]`

If `supp(U) ⊆ (h/M)ℤ/h` for fixed `M`, then `e₃(U)` lies in the injective étale image of
`𝔽₃[y]/(y^M+1)` (`y = x^{h/M}`): the kill at the fixed model ring is the kill at **every**
conductor — the p=3 instance of the smallest-dimension principle (R666), available for the
deep-indexed families.

## CORRECTIONS OWNED

An interim derivation asserted `p₂ = 2/(z²−1)` — the wrap signs were dropped; the correct value
is `0`, which *strengthens* the result (caught on re-derivation; an interim square-root hunt ran
against the wrong constant, conclusions discarded). The q=4 quadratic-character computation is
moot for the theorem but recorded the étale insight.

## SCOPE AND WHAT REMAINS

- This is the **chain-sufficient restriction of B172**: the kill on classified supports. B172
  as stated (all circular sheets) is broader; the bridge is completeness (unchanged).
- Remaining families for the mod-3 face: the **invariant stratum** (orbit unions have `p₂ ≠ 0`
  — the next calculus) and **branch C** (twin). Both are measured killed at h = 32 up to mass 22
  (R649's banked sweep); the cap-26 extension is running.
- Division of labor emerging: branch A now has proofs at *both* executioners (mod 4 via R661
  et al., mod 3 here); the invariant stratum has the mod-4 route proved on large families and
  the mod-3 route open — either suffices per family.

**Safety(3) is not proved; the prize is not proved.** New: the first *proved, parametric,
conductor-uniform* family kill at the record's own prime — the odd-tower and classification
programs are now one program.
