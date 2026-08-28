# SYNTHESIS — THE TWO ARITHMETICS (R638–R645): the sibling system and its four faces; the complete census and the death of the dichotomy; the eigenset tower born at the involution conductor; the transported kill and the universal certificate

**2026-08-28. The operative consolidation of the cross-carry campaign.** Supersedes the open
list of `HANDOFF_ONE_VALUATION_20260828.md` (amended in place when its target fell). Round
notes `PRIZE_PROOF_ROUND638..645`, scripts `experiments/r638..r645_*` (python + two Rust
Gray-code sweepers). `CHAIN.md` untouched — **R586–R645 are not yet banked as B-items**;
banking on instruction only.

---

## I. The state in one paragraph

Safety (`j = 3`) is one equation at the root of the ball tree — the **sibling system**
`e₃(A) = −ζ'e₁(A)e₂(B)`, `ζ'e₃(B) = −e₂(A)e₁(B)` (three lines from the commitment split;
third derivation of the banked terminal system B170/B172) — and the campaign now holds all
four of its faces: **mod 2** is the Boolean phase, censused COMPLETELY at `h ≤ 32` (all
`2^32` supports, 5 s: 656 collisions; the parity dichotomy REFUTED, 384 both-proper in five
affine orbits); **mod 4** is the kill, exhaustive at `h ≤ 32` and now a TRANSPORTED THEOREM
on the sporadic towers at every conductor (verified to `h = 128`); **mod 3** is B172's
incompatibility law (the mirror degeneracy, unexecuted); **char 0** is safety itself. The
mechanism is understood: the problem is the interaction of the ×2 arithmetic (the space:
Frobenius, folding, lifts) with the ×3 arithmetic (the equation: `σ₃` = Galois = `ψ³` = the
record); sporadic solutions are **Γ-fixed objects born at the degenerate bottom of the
tower** (`ord(3 mod 2^k) = 2^{k−2}`: the norm `w·σ₃(w)` at the involution conductor 8, the
affine-invariant cubes), propagated only by wrap-free parity lifts (constant size — one
12-point object generates the whole δ-odd family), and killed because **mod-2 invariance
cannot lift to `W₂`** — every kill certificate is "divide the defect by a sine, read the
unit digit", the Fermat-quotient shape, conserved along the towers by proved transport laws.
The one numerical input anywhere is lifting-the-exponent at (2,3): `v(τ^d−1) = 2^{v₂(d)}`.

## II. The ledger of the arc

| result | round |
|---|---|
| **Cross-carry theorem**: collision ⟺ two sibling equations at half conductor (tree-local); COMPLETE census `h = 32` (656); **parity dichotomy and `f_ef_o = 0` REFUTED** (384 both-proper, 5 affine orbits); safety EXHAUSTIVE at 32 (all killed); `im Φ ⊆ (w²)` law; depth-parity matching lemma; fundamental chain R1/R2/R3 | R638 |
| **The one sibling system**: commitment split = B170/B172 in three lines, `j`-uniform; THE FOUR FACES + the pincer; balance laws (`e₃(A)e₃(B) = e₁e₂(A)·e₁e₂(B)`, `ρ(A)ρ(B) = 1`, `χ(A) = v(e₂(B))`); mixed parity impossible; both-even ⟹ `\|S\| ≡ 2 (4)` (mass sieve, one line); `e₂(subcube)` closed form + sibling pin | R639 |
| **The cousin system** (depth 2, closed form, double-derived); the **level-k digest formula** (depth is a dial: ring ↔ ternary coordinates); branch calculus: degenerate branches restore rung-2 factorizations; the `λZ` decoration DERIVED (= the thin branch's own monomial) | R640 |
| **Pair-sibling theorem**: `\|B\| = 2` ⟺ eigenset conditions (P1),(P2); cocycle rigidity `σ̄₃(u)/u = 1+u₁w̄² (w̄⁴)`; exhaustive δ-sweeps at 16 AND 32 (δ ≡ 2,4 EMPTY; cube `w^{m−3}` conductor-uniform via the cube `e₃`-recursion; δ-odd family MUTATES — all-odd reduction, EIG tower self-similar); six sporadic `h = 64` collisions, all killed | R641 |
| **The λ-frame** (`Λ₃ = (1+TĀ[T])/T⁴`; one product law; canonical `T³`-coordinate = the defect `D(f) = σ̄₃f+f³`; `V₃`-form of the locus); **eigenset classification `m ≤ 32`: ONE translation orbit, constant size 12, pure-lift rigid**; split theorem (`e₂ = 0` ⟺ `e₂P = ȳe₂Q ∧ pq = 0`, exact eigen-descent); 32 sporadic `h = 128` collisions, all killed | R642 |
| **THE MECHANISM**: invariant + even ⟺ eigenvector; the norm origin `q = w·σ₃(w)` at the unique involution conductor 8; birth chain 8→16→32 DERIVED from `ord(3)`; the **fixed-origin theorem** as the count-free target; kill = invariance cannot lift | R643 |
| **THE TOWER KILL THEOREM**: `E/2 = V(x²)+xW(x²)` (the W₂-defects of (P1),(P2)); `ε(W) = 0` in one line; `ε(V) = ε(Δ_Y/2)` a tower invariant (exact transport; translation via signed configs + flip lemma); base = 1 ⟹ **the δ-odd family killed at EVERY conductor** | R644 |
| **THE UNIVERSAL CERTIFICATE**: kill ⟺ `(ε(V),ε(W)) ≠ (0,0)`; complete defect table at 32 (`(1,0)/(0,1)/(1,1)`, never `(0,0)`); cube ladder 16–128 (`ε(Δ/2) = 1`, twist lattice `c ≡ 3 (4)`); sign-twisted doubling exact, `X = e₃−e₁e₂` transport; sine-quotient reduction `ε(Δ'/2) = ε(G)+ε(X)` | R645 |

## III. The mechanism stack

1. **Node injection** (B183): rungs 1–2 free (injectivity; a product in a domain); rung `j`
   has `⌈j/2⌉` bracket terms — the first mortal sum is `j = 3`; the ladder
   `Rigidity₃(n) ⟺ Rigidity₃(n/2) ∧ RES₃(n/2)`.
2. **One system, four faces**: mod 2 census / mod 4 kill / mod 3 law / char-0 safety — the
   odd tower, the merge machine and this arc attack the same two equations at different
   primes and digits.
3. **Births at degeneracies**: `Γ`-invariance + evenness ⟹ eigenvector (invariance kills the
   3-part of the defect, forced depth kills the 2-part); fixed objects are born only where
   `ord(σ₃)` is tiny — the involution conductor 8 — and the census timeline is `ord(3)`-
   numerology, not accident.
4. **Propagation by wrap-free maps**: the eigen-locus is lift-closed (split theorem); the
   sporadic sector has constant size; wraps (translation, mod-4) are the only subtlety and
   are neutralized by the family's own laws.
5. **The kill = `W₂` non-lifting**: the certificates are the defects' unit digits after
   sine-division — Fermat quotients of the birth degeneracies (conjecturally: literally
   `(3^{ord}−1)/2^{v₂}`), conserved by transport, evaluated once at the base.

## IV. Safety scoreboard

Exhaustive at `h ∈ {8, 16, 32}` (complete `2^h` censuses, every collision killed mod 4).
Every sporadic collision the classification machinery can construct at `h = 64` (6) and
`h = 128` (32) is killed; the δ-odd family is killed at EVERY conductor by R644's theorem.
No configuration with `e₃(U) ≡ 0 (mod 4)` has ever been found.

## V. Corrections ledger of the arc (all owned in-round)

The parity dichotomy refuted by the complete census (R638 — the target of the previous
handoff); the kill-test wrap sign (`x^h = −1` mod 4, R638); `f_ef_o = 0` refuted (R638);
"two translation-classes" → ONE orbit (R642); "all invariant elements are eigen" → the
even-size law, caught by the script's own output (R643); naive mod-4 translation covariance
false — set-translation wraps (R644); a base-twist mislabel caught by an evenness assertion
(R644). **Seven corrections; every one caught by measurement or a machine assertion** — the
measure→extract→prove loop is not decoration, it is the arc's error-correction layer.

## VI. Cross-validation

The sibling system re-derived a third time and matched verbatim to B170/B172 and B183(iii);
the mass sieve (B153/154) re-proved in one line on the mod-2 face; B171's `R`-unit pin =
the depth-parity lemma's `ε(E₂) = 1`; the h = 64/128 sporadics generated independently by
R641's lifts and R642's tower agree; R638's kill profile, R644's `(ε V, ε W)` and R645's
complete defect table are mutually consistent; the `λZ` decoration of the R586–R626
universal equation derived from the branch calculus.

## VII. The roadmap, in order

1. **Base constants = Fermat quotients**: derive `ε(Δ/2) = 1` and `ε(G) = 1` from the
   `2/sine` closed forms of complete-class digests — makes the kill layer self-contained.
2. **The fixed-origin theorem** (completeness): mixed-eigenset exclusion, the web strata,
   δ ≡ 2, 4 emptiness as theorems — the classification as a fixed-point statement.
3. **The web-side `ε(W) = 1` law** — with 1–2, the universal certificate becomes a theorem
   on all sporadic strata at every conductor.
4. **The mod-3 face**: execute B172 as the mirror-degeneracy defect-transport — would close
   `RES₃` at every conductor with no classification at all (the pincer's short arm).
5. **Odd records `j = 5, 7`**: the level-`k` formula and the ladder are `j`-uniform;
   the sibling systems have `⌈j/2⌉` terms — same program, longer truncation `Λ_{j+1}`.
6. Per-prime side unchanged (quarantined; three deployed-prime bases await `fpylll`).
7. Housekeeping: **bank R586–R645 as B-items when instructed**.

**The prize is not proved.** Distance at synthesis: two derivations (roadmap 1–3) close the
kill layer on the known habitat at every conductor; completeness (2) or the mod-3 law (4)
closes layer 3; then assembly, odd `j`, and the per-prime computation.
