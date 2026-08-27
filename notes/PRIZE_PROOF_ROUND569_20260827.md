# PRIZE ROUND 569 — **THE MOD-3 INCOMPATIBILITY LAW**: over circular sheets the two residue congruences are each satisfiable mod 3 but **never simultaneously** — the eigenline residue dies at the tower's own prime; Route B's target is now one finite-field statement

**2026-08-27. The L-image computation, run correctly — with a serious bug caught and owned.**
The first run's "mod-3 join empty at the `E_3` stage" was **an artifact** (a `gcdex` unpacking bug
made the inversion return `None` almost everywhere, silently skipping the join); the value-set
diagnostic exposed it (`|T∩V| = 32` at the `(6,4)` split). The corrected computation — **two
independent implementations, cross-validated exactly** (sympy polynomial inversion; inversion-free
`adj/N` with scalar mod-3 inverse) — reveals the true law, which is sharper and better. The exact
theorems B166/B167 are unaffected (their joins used exact integer division — verified). Scripts:
scratchpad `r570c/d/e`, `r570_law.py`, `r570b_values.py`.

---

## 1. THE LAW `[measured exhaustively; two scales; two implementations]`

Over all circular sheet pairs at the residue masses (`α, β ≥ 3`, `α + β ≡ 2 \bmod 4`,
`α + β ≥ 10`):

> ### The congruence `e_3(A) ≡ −ζ_he_1(A)e_2(B) \pmod 3` has matches (**128** at conductor 16; **9,728** at conductor 32). The congruence pair — adding `e_3(B) ≡ −ζ_h^{−1}e_2(A)e_1(B) \pmod 3` — has **ZERO solutions at both scales, every mass split.** *The two mod-3 realizations are individually possible and jointly impossible.*

Supporting diagnostics: the pure ratio `Λ(x) ≡ ζΛ(y) \pmod 3` (`Λ = Ψ_3/z`) alone is **not** the
law (0/1280 at 16 but 4096/210432 matches at 32); the quadratic-character signatures do not
separate (both sides diagonal `(±1,±1)`; and the theta twist flips both components,
`χ(ζ) = −1` per component, preserving diagonality). **The law is precisely the joint
incompatibility of the two realizations**: `R` cannot simultaneously be `x`'s normalized Fermat
quotient, `ζ` times `y`'s, *and* the realized moment `e_2(A) + ζe_2(B)` — even mod 3.

## 2. Why this is fundamental

Mod 3, `σ_3` **is** Frobenius and `L = Ψ_3/z³` is word-linear on the circular family's sine-words
(B171). So the entire residue, at the prime 3, is a statement in `𝔽_{3^d} × 𝔽_{3^d}` about a
linear functional on the sine-word lattice against the quadratic moment map — **finite,
structured, and provable-shaped.** The ×2/×3-independence core, which resisted every place-by-place
reduction (B171's verdict), turns out to be *visible at the tower's own prime after all* — not in
either equation alone (each is Frobenius-tautological-adjacent) but in their **joint** refusal.
The tower is protected by its own prime: the same Fermat-quotient/Wieferich layer that runs the
per-prime certificate dictionary (B161) carries the char-0 rigidity.

## 3. What it buys

- **If proved in general** (the mod-3 incompatibility for circular sheets at residue masses):
  Route B is **unconditional** — the eigenline residue dies at every conductor with **no terminal
  computation at all**, closing terminal `j = 3` and, through the odd machines (B155), the odd
  program's residues generally.
- **Even unproved**: a per-conductor certificate needs only mod-3 arithmetic over the circular
  family — orders of magnitude cheaper than the exact join; at conductors 16 and 32 it is already
  a verified certificate re-deriving the closures.

## 4. Corrections ledger (owned)

- The uncommitted claim from the buggy run ("mod-3 `E_3`-stage empty") was **false**; the
  corrected stage-1 counts are 128 and 9,728. The final law (joint stage empty) is *stronger
  where it matters* and now rests on two agreeing implementations.
- B166/B167 re-verified independent of the bug (brute-force pair iteration at 32; exact
  `adj/N` divisibility at 64).

## 5. Fences

The law is measured exhaustively at conductors 16 and 32 (complete circular censuses) and is a
**conjecture** beyond them; its proof target is the finite-field statement of §2. All other
claims are `[P]` or cross-validated computation. **The prize is not proved.**

## 6. Next

**(a)** Prove the law: write the mod-3 system on the sine-word lattice (`L` linear, moments
quadratic, two components `𝔽_{3^d}`) and find the joint obstruction — the last step of Route B;
**(b)** meanwhile the law is a running certificate: apply it at conductor 64-sheets when the
circular census for `n = 128` is generated (Route A's first level) — each level it passes is a
closure.
