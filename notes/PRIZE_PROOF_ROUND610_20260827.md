# PRIZE ROUND 610 — THE ACCOUNTING LADDER: summing the tiling's per-pair conditions over ALL triples eliminates the pairing and leaves `k` configuration-level parity identities — `Σ_T c_d(T) ≡ C(m−1,2)·B_d + [d = k−1]·C(m,3)/2 (mod 2)` for every bit level `d` — the total scale-`d` WRAP COUNT against the bit-column weight; at the residue masses the word coefficient vanishes and the ladder becomes a NEW SUPPORT-ONLY SIEVE (`Σ_T c_d(T)` even below the top, `≡ C(m,3)/2` at the top); verified on explicit toy deaths

**2026-08-27. Symbolic round, executing R609 §6(b): the tiling's global conservation law.** The
derivation is three lines; the result is the first constraint in the campaign extracted from the
**global** structure of a death pairing (not per-column, not per-pair), and it was checked on
two explicit dying configurations (non-pair-free, so genuine deaths exist to test against) —
both satisfy it exactly.

---

## 1. The derivation `[P]`

Let `U` die at record 3 and fix a death pairing (it exists: classes balance). Per matched pair,
the output bits are equal at every level `d ≤ k−2` and opposite at `d = k−1`; equality (resp.
oppositeness) of two bits says their **sum** is `0` (resp. `1`) mod 2. Summing over the
`C(m,3)/2` pairs — which sums over **all** triples, orientation-free —

> ### `Σ_{T} \big(b_d(T) + c_d(T)\big) ≡ [d = k−1]·C(m,3)/2 \pmod 2` for every `d`, and since each address lies in `C(m−1,2)` triples, `Σ_T b_d(T) = C(m−1,2)·B_d` (`B_d` = the number of addresses with bit `d` set):
> ### **`Σ_T c_d(T) ≡ C(m−1,2)·B_d + [d{=}k{-}1]·C(m,3)/2 \pmod 2`** — the ACCOUNTING LADDER: `k` parity identities, one per bit level, with the pairing entirely eliminated.

Here `c_d(T) = ⌊(Σ_{y∈T} (y \bmod 2^d))/2^d⌋` is the **wrap count of the triple at scale `d`**
(at the top, `c_{k−1} = ⌊\text{cellsum}/h⌋` — R596's carry, in full); `B_{k−1}` is the **word
weight**. The ladder is a family of statements about the configuration alone.

## 2. The mass split `[P]`

- **`C(m−1,2)` odd** (e.g. `m ≡ 0, 3 (mod 4)`): the ladder **pins every bit-column weight**
  `B_d` — including the word weight — to support wrap-counts. (These masses are banked-dead by
  B153/B154; the pins are a cross-check, not new closures.)
- **`C(m−1,2)` even — which includes all residue masses `m ≡ 2 (mod 4)`**: the word coefficient
  vanishes and the ladder is **support-only**:
> ### at the residue masses, death forces `Σ_T c_d(T) ≡ 0 (mod 2)` for every `d ≤ k−2`, and `Σ_T c_{k−1}(T) ≡ C(m,3)/2 (mod 2)` — **a new sieve of `k` parity conditions on the support's wrap-count profile**, one per scale, independent of the word.

## 3. Toy verifications `[P; displayed]`

Genuine deaths exist only off the pair-free locus; the identity must hold there. `n = 8`
(`h = 4, k = 3`), `U = \{0, 4, 1, 5\}` (two antipodal pairs; `e₃ = 0`): wrap counts `K = 0`,
word weight `2`, `C(3,2)·2 + 0 ≡ 0 ≡ C(4,3)/2` ✓. `U = \{0, 4, 3, 7\}`: `K = 2 ≡ 0`, word
weight `2` ✓. Both levels `d < 2` also check (all sub-top wraps even). The derivation and the
sanity tests agree.

## 4. Status of the sieve `[honest]`

Whether the residue-mass sieve is **independent** of the Boolean phase (all cell-columns even)
is not settled here: the wrap-count functional is not a column functional, and no implication
in either direction is currently proved. The decisive next computation is the sieve evaluated
on the Boolean family — `Σ_T c_d(T)` for `S = P ⊔ \{u,v\}` is staircase arithmetic in closed
form; **if any family member violates one ladder line, that member cannot die, at every
conductor** — the first tool with a chance to bite the family through its support alone. The
evaluation is deliberately deferred to its own round (it is lengthy hand arithmetic and, per
standing instruction, unverifiable by experiment at the moment).

## 5. Fences

§1–§2 are proved (three-line derivation; the orientation-freeness mod 2 is what eliminates the
pairing); §3's checks are exact small computations displayed in full. §4 is honest: novelty
relative to the Boolean phase is unresolved, and the family evaluation is pending. The ladder
is necessary-only. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** Evaluate the ladder on the Boolean family (staircase arithmetic; the three strata of
R590 §1 each have closed-form wrap profiles); **(b)** settle the independence question: does
Boolean-phase membership imply the ladder, or is the ladder genuinely deeper? (attack: express
`Σ_T c_d(T)` in terms of column data plus a staircase remainder); **(c)** the same accounting
at second order: per-pair equality of output bits is stronger than its mod-2 shadow — sum the
exact integer conditions for the mod-4 ladder.
