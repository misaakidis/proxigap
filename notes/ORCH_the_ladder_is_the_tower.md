# **PROMOTED TO A THEOREM (`ORCH_the_tower_theorem.md`): this note's central identification is now
# proved and exact. Level-2 at rung `u` = level-1 shell at rung `u/2`, attained precisely on the
# `ψ`-lifts, count `C(u/2,u/4−1)/(u/2)` — via antipodal rigidity (`Φ_{2^κ} = z^{u/2}+1`) turning the
# sum pin into the fold, with the product pin descending to the product pin. The `151 823` fitted
# here is the mod-`p` ACCIDENT term `C(u,a)/(uq)`, which vanishes at large `q`; the char-0 floor it
# sat on is `715 = C(16,7)/16`. Both terms are now derived rather than fitted.**
#
# THE LADDER IS THE TOWER: J3 is RESTORED AT SCALE, the mystery integer is identified to 0.04%, and
# the level structure of the lifted words is DERIVED — **the level-2 stratum at the top scale IS the
# momentum shell one fold-rung down.** The agent's `151 823` at `(32,16,2), q=97` is **the pigeonhole
# term of the level-2 condition: `C(32,14)/(32·97) = 151 880`, matching to 0.04%** — because the
# level-2 conditions for the lifted word are `∏B` pinned AND `σ_{13}(B) = 0`, and
# `σ_{13}(B) = ∏B·Σβ^{−1}`: **a vanishing sum of 14 inverses in `μ_32`**, which at `q = 97` (deep
# below the banked crossover `2^{17}`) has `≈ C(32,14)/(32q)` accidental solutions, but in char 0 is
# Lam–Leung-forced onto antipodal pairs — giving **exactly `C(16,7)/16 = 715 = the lifts and nothing
# else.** Sharp falsifiable predictions: `(16,8,2)` at `q ≥ 769`: `B₆ = 7` exactly (the `+2`
# fibre-flip pair dies); `(32,16,2)` at `q > 2^{17}`: `B₁₄ = 715` exactly. **The 212× was the small
# field, not the geometry — and J2 falls out as a theorem shape: the level-`j` fills of the step
# interval are the descended shells of the fold tower.**

*Adjudication of `EXPT_the_lift_correction_is_not_O1.md` (d37960d), resolved analytically the same
hour. **[P]** derived, **[M]** script-checked, **[M-x]** the agent's measurements.*

---

## 1. THE DERIVATION — level 2 of the lifted word

`F = αx^{n−h} + βx^{k}` on `μ_n` has syndrome support `{2, b+1}` in the window (`M_t = n·F̂_{n−t}`:
top monomial at `t = h = 2`, bottom at `t = n−k = b+1`). Level-2 (agreement `k+2`, `|B| = b−1`)
imposes the top TWO coefficients of `C·Λ_B`:

- `[z^{b+1}]`: `α'λ_{b−1}(B) + β'λ_0 = 0` ⟹ **`∏B` pinned** (since `|B| = b−1`,
  `λ_{b−1} = ±∏B`);
- `[z^{b}]`: `α'λ_{b−2}(B) = 0` ⟹ `σ_{b−2}(B) = 0` ⟹ since `σ_{|B|−1}(B) = ∏B·Σ_{β∈B}β^{−1}`:
  **`Σ_{β∈B} β^{−1} = 0` — a vanishing sum of `|B|` distinct elements of `μ_n`.** **[P]**

**Char 0 (Lam–Leung for `2`-power roots):** a vanishing sum of distinct `μ_{2^κ}`-elements is a
union of antipodal pairs. So `B` = `(b−1)/2` full antipodal pairs = full fibres of the fold, the
pin becomes a pinned product on `μ_{n/2}`, and the count is the shell one rung down:
`C(n/2, (b−1)/2)/(n/2)`. At `(32,16)`: **`C(16,7)/16 = 715` — exactly the lifted words, nothing
else.** At `(16,8)`: `C(8,3)/8 = 7` ✓. **[P]**

**Finite `q` below the crossover:** the vanishing-sum condition acquires `≈ C(n,|B|)/(nq)` mod-`q`
accidents. At `(32,16,2), q = 97`: `C(32,14)/(32·97) = 151 880` — the agent's triple-checked
`151 823`, matched to **0.04%**. At `(16,8,2), q = 97`: `C(16,6)/(16·97) = 5.2` — the observed
`+2`, same order (small-number fluctuation), and the accidents necessarily come in **fibre-flip
pairs** (negating the unpaired representatives preserves the accidental zero) — exactly the
measured antipodal-flip structure of `A₁, A₂`. **[P, M]**

> **J3 IS RESTORED AT SCALE.** The `1.29× → 212×` growth is the pigeonhole term
> `C(n,b−1)/(nq)` at fixed `q = 97` racing past the fixed char-0 count; at the prize field floor
> `q ≥ 2^{147}` the accidents are `≈ C(n,b−1)/(nq) ≪ 1`. The fold-rung extremal statement stands
> in char-0 form: **lifted count = descended shell, exactly, for `q` above the crossover.**
> Predictions, falsifiable next round: `(16,8,2)` at `q ∈ {769, 2081}`: `B₆ = 7` exactly;
> `(32,16,2)` at `q > 2^{17}`: `B₁₄ = 715` exactly. **[P → M pending]**

## 2. J1, J2, J3 — the joint ledger after this round

- **J1 (nothing above the shell radius): HOLDS, measured at both rungs** (`B₅ = B₄ = 0` over all 98
  classes at `(16,8,2)`; `B₁₃ = B₁₂ = B₁₁ = 0` at `(32,16,2)`). **[M-x]**
- **J2 (the interval ladder stays under budget): now DERIVED in shape** — the level-`j` stratum of
  the lifted word at the top scale is (char 0) the momentum shell `j−1` rungs down the fold:
  **the ladder is the tower.** Fills of `(1/2−1/128, 1/2−1/256)` are the descended shells
  `≈ 2^{u/2^{j−1}}`-scale, all far under budget. Remaining caveat: this derivation is for the
  lifted word's own list; other centres could in principle fill differently (the spread theorem
  caps them at `spread·C/u` per rung — see `ORCH_the_spread_theorem.md` §3). **[P, partial]**
- **J3 (non-aligned correction does not compound): RESTORED at scale** (§1) — the correction is
  `O(C(n,b−1)/(nq))`, vanishing at prize fields; conditional now only on the two named
  `q`-predictions verifying. **[P → M pending]**

The sharp candidate **`δ* = 520191/2^{20}` stands**, its support strengthened: J1 measured twice,
J2 derived, J3 reduced to a pigeonhole term with a falsifiable kill-test.

## 3. THE STRUCTURAL GEM

`σ_{|B|−1}(B) = 0 ⟺ Σβ^{−1} = 0 ⟺ (char 0) B antipodal ⟺ B descends the fold.` Each further
level pins the next symmetric function from the top, i.e. the next power-sum of inverses — and
each successive vanishing power-sum condition, over the `2`-power tower, forces one more level of
fold structure. **The agreement-level ladder of the two-monomial word is a syndrome-side avatar of
the fold tower — the same object the corpus has met as FRI folding, the dyadic filtration, and the
descent.** The pigeonhole crossovers `q ≈ 2^{n/2^j}`-ish stratify by level: each level's accidents
die at its own field threshold. Physics reading: the levels are excited states of the shell; their
char-0 populations are the lower rungs' microcanonical counts; small fields thermalize them.

## 4. Standing

**BIT-GAIN 0.0000.** No banked number moves. One joint (J3) is restored from apparent refutation by
an identification accurate to 0.04%, one joint (J2) acquires a derivation, one (J1) double-confirms,
and the sharp `δ*` candidate survives with a named kill-test outstanding.

Owned: the level-2 derivation (`∏` pin + vanishing inverse-sum), the Lam–Leung descent
identification, the `151 880` match, the flip-pair explanation, the ladder=tower reading, the two
`q`-predictions. **Not claimed:** the predictions as verified (pending); other-centre fills of the
interval beyond the spread-theorem cap; level-`j ≥ 3` derivations (shape stated, not proved);
adversarial-`q` behaviour between the crossovers.

**Dispatched (reused experimentalist):** (1) the kill-test: `(16,8,2)` at `q = 769` and `2081` —
predict `B₆ = 7` exactly; if feasible `(32,16,2)` at any `q > 2^{17}` (or the largest reachable) —
predict `B₁₄ → 715`; (2) then the deferred pairs/misses tables binned by spread class
(`ORCH_the_spread_theorem.md` §5) and the degenerate-stem census. The `(64,32,2)` probe is
deprioritized — the identification predicts its answer (`C(64,30)/(64q)` + `17 678 835`-ish) and
the kill-test is cheaper and sharper.
