# PRIZE ROUND 578 — the COSET route lands ON B170 (no shortcut, but a translation); the sub-`h` world is BOOLEAN, so ternary = Boolean + sign and the residue is the first question `𝔽₂` cannot state; a fresh SUPPLY-vs-DEMAND count with reach `m ≲ n^{1/3}`; and the MIRROR LEVER is SPENT

**2026-08-27. Horizon route, R573–R577 continued.** Four separable findings, two of them negative
and owned. The headline is that the torsion-coset formulation of rigidity — the shape R577 §"what
would give rigidity" pointed at — **is not a way around the terminal system; Newton turns it into
B170 in three lines.** Against that, one genuinely new instrument (a counting bound with a defined
reach that covers the first residue mass at the terminal conductor) and one item struck from the
synthesis's list of unspent levers. Verification: `experiments/r578_cosets.py`,
`r578_supply_demand.py`, `r578_mirror.py`.

---

## 1. Torsion cosets in `{e_j = 0}`, characterised `[P]`

On a coset `ζH` each monomial `z^A` restricts to `ζ^A·χ_A|_H`, and two monomials agree as
characters iff `χ_A − χ_B ∈ L := H^⊥`. By Artin independence of characters:

> ### `e_j ≡ 0` on `ζH` ⟺ for every `L`-class `C` of `j`-subsets, `Σ_{A∈C} ζ^A = 0`.

Cosets are therefore indexed by pairs (lattice `L`, torsion point `ζ`) with class-wise vanishing —
the matching structure again, with classes of arbitrary size rather than size 2.

## 2. The naive coset lemma is FALSE, twice `[REFUTED; verified]`

- **The antipodal divisor is not inside the vanishing locus.** Setting `z_1 = −z_0` gives `F` a
  factor `(1 − t²z_0²)`, which kills nothing: `e_j ≢ 0` on `{z_1 = −z_0}` for every `j`
  (verified, `m = 5`, `j = 1…5`). So "contains an antipodal pair" cannot mean "lies in a pair
  divisor".
- **A genuine counterexample.** For `j = 1, m = 3` the coset through `(1, ω, ω²)` lies in
  `{e_1 = 0}` and has **no** antipodal pair (verified: no ratio is `−1`).

**Corrected form** — the 2-power restriction is the content, not a technicality:

> ### every torsion coset in `{e_j = 0}` either forces two coordinates antipodal, or **contains no point all of whose coordinates are 2-power roots of unity**.

The `(1,ω,ω²)` coset is the second kind: an equilateral-triangle phenomenon, invisible on a
power-of-two circle (R575 §4's "no odd polygon closes", here doing work).

**Where the lemma is true and known:** at `j = 1` the cosets are the classical vanishing-sums
structure (blocks = rotated regular `p`-gons); over 2-power torsion only `p = 2` survives, so
blocks are antipodal pairs — **which is R544 §1 verbatim**. And for odd `j` the coset we can name,
central symmetry `z_{i+m/2} = −z_i`, kills exactly the odd `e_j` (verified `m = 6`) and does force
antipodal pairs.

## 3. THE FINDING: at `j = 3` the coset route IS B170 `[P; verified m = 3…6]`

Newton gives, as a **universal symmetric-function identity** (no roots of unity needed):

> ### `e_1³ − 3·e_1·p_2 + 2·p_3 = 6·e_3`

On roots of unity `p_2 = e_1(πU)` is the **fold** and `p_3 = σ_3(e_1)` is the **Galois twist**, so
with `x = e_1(U)`:

> ### `x³ − 3x·D(x) + 2σ_3(x) = 6e_3` — **B170(I) verbatim, in three lines.** The terminal system is Newton's identity for `e_3` with the two structural maps substituted; the coset route does not bypass it, it *is* it, seen from the geometry side.

*What the translation still buys*: it is **conductor-uniform by construction**, and it restates
B170 as "classify the torsion cosets of one explicit hypersurface" — a question a torsion-points
specialist recognises on sight. *What it does not buy*: mass-uniformity. Laurent is per-variety and
`{e_j = 0}` changes with `m`; the only route across masses is the deletion recursion
`e_j^{(m+1)} = e_j^{(m)} + z_{m+1}e_{j−1}^{(m)}` — **untried**.

## 4. The sub-`h` world is Boolean `[identification]`

R574's ladder lives in `𝔽₂[w]/(w^h)`, where `+1` and `−1` are the same element.

> ### signs are invisible below `h` because the ring there is **Boolean**; `v_𝔮(2) = h` is exactly the depth at which `1` and `−1` separate. B160(iii) is not a limitation of technique — it is `−1 = 1`.

Elementary consequences, all Boolean statements: **pair-free ⟺ `U ∩ (U+h) = ∅`** (disjoint from
its half-turn), **centrally symmetric ⟺ `U = U+h`**, and every set splits as
`(U ∩ (U+h)) ⊔ (U ∖ (U+h))` — the symmetric part plus the pair-free part, which is why the pair-free
hypothesis isolates *all* the odd content.

And the alphabet: `{−1,0,1}` reduces mod 2 to `{1,0,1}` — the support. **Ternary = Boolean + sign.**
So the program's shape is forced: everything Boolean is already closed, by Lucas; the residue is
the first question `𝔽₂` cannot state, and needs the `ℤ/4` lift — which is `Ψ₃ = w₂`, B173(ii).
*(Torsor reading: the fold's fibre is a `μ_2`-torsor (B149(iii)); choosing a sign is choosing a
basepoint; `h` is what a basepoint costs. Heap caveat: over a Boolean group `[x,y,z] = x+y+z` is
totally symmetric, so three-sheet heap combinations carry nothing mod 2 — they can only be
informative at Witt level 2.)*

## 5. A fresh instrument: supply versus demand `[heuristic; numbers exact]`

`e_j = 0` **demands** `C(m,j)/2` relations of a restricted shape, all in **one coset** of the
relation lattice `R = ker(ℤ^m → ⟨z_1..z_m⟩)`, whose index is `d ≤ n`. The configuration can only
**supply** about `V/d` of them, `V` counting candidate difference-vectors with `|A∖B| ≥ 2`
(the `|A∖B| = 1` pairs are instantly dead, B148).

Demand grows like `m³`; supply like `m⁶/n`. **The count bites when `m³ ≲ 3n`.** Ratio
supply/demand at `j = 3` (below 1 = heuristically impossible):

| `m` | `n=32` | `n=64` | `n=128` | `n=256` |
|---|---|---|---|---|
| 6 | 0.62 | 0.31 | 0.16 | **0.08** |
| **10** | 6.12 | 3.06 | 1.53 | **0.77** |
| 14 | 20.6 | 10.3 | 5.2 | 2.58 |
| 128 | — | — | — | 2664 |

> ### it kills mass 6 at every conductor ≥ 32, and — the point — **mass 10 at conductor 256**, the first residue mass at the terminal conductor, which no current instrument closes without a certificate.

Consistent with every closed cell (where the ratio exceeds 1 it simply does not bite; no
contradiction anywhere). It dies honestly past `m ≈ n^{1/3}`.

**Route to rigour**: the heuristic step is "the coset catches one in `d`", whose rigorous form is a
**Littlewood–Offord** concentration bound. Concentration requires the `z_i` to be
arithmetic-progression-like — so the inverse theorem gives a dichotomy:

> ### **either the configuration is spread — too few relations, so `e_j ≠ 0`; or it is concentrated — hence torsion, which pair-freeness bans.** *Too spread to cancel, or too structured to be allowed.*

The concentrated side is exactly B148(iii)'s measured quarter-point survivors. Machinery already in
the repo: `notes/halasz_w2_proof.md`.

## 6. The MIRROR lever is SPENT `[REFUTED; verified 256/256 and 512/512]`

Lucas extends to 2-adic arguments where `−1 = …1111`. Under `x ↦ −x` the generator transforms by a
Möbius involution `g ↦ g/(1+g)` (verified: an involution, and it realises `g_x ↦ g_{−x}`). Testing
whether the ladder plus its mirror is stronger than the ladder alone:

> ### `n=16, m=6`: 256 survivors, **256** survive the mirror. `n=32, m=6`: 512 and **512**. The mirror constrains nothing.

**Why**: inversion is complex conjugation on the unit circle, so
`σ₋₁(e_j(U)) = e_{m−j}(U)/e_m(U)` with `e_m` a unit — `e_j(U) = 0 ⟺ e_{m−j}(U) = 0` identically.
**The mirror was already spent by B147's palindrome.** By hand at the level of statistics:
`e ↦ e`, `T₃ ↦ e+T₃`, `B₁ ↦ B₁+e`, so `κ = T₃ + eB₁ ↦ κ`.

> ### **Synthesis §IV's unspent lever "mirror-parity" is struck** in its global form. And the reason is the familiar one: `−1 = …1111` is an *infinite* expansion, and the ladder truncates at `w^h`. Sign-blindness, half-turn-blindness and mirror-blindness are one blindness — truncation at `h`.

*Caveat*: §IV may mean the **component-level** mirror of B173(iii) (the two `𝔽_q`-components
"swapped by reflection"), which lives at Witt level 2, past `h`, where `1 ≠ −1`. That version is
**untested**, and by the argument above it is the only place the lever could still pay.

## 7. Fences

§1 and §3 are derivations, §3 verified symbolically for `m = 3…6`. §2's refutations are exact.
§4 is an identification, claiming no novelty in the torsor/heap vocabulary. §5 is a **heuristic**
count — the numbers are exact, the equidistribution step is not proved; nothing in it is a closure,
and its reach excludes most of the terminal arena. §6's refutation is verified exhaustively at two
cells and explained structurally; the component-level caveat stands.

**The prize is not proved.**

## 8. Next

**(a)** make §5 rigorous at `m = 10, n = 256` — the LO constant must survive a factor of `1.3`;
**(b)** the deletion recursion of §3 as the only route to mass-uniformity on the coset side;
**(c)** the component-level mirror at Witt level 2 (§6's caveat) — the last form of that lever.
