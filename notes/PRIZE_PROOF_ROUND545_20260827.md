# PRIZE ROUND 545 — the syzygy calculus; the mass-6 middle **CLOSED** for every smooth domain; total rigidity through mass 7; the Newton telescope of the middles

**2026-08-27. Horizon route.** R544 named the horizon corner's mechanism (antipodal matchings of
subset-sum distributions). This round turns it into a **calculus with three one-line kill lemmas**,
closes `(5,2)` by hand and `(6,3)` by a finite certificate — the handoff's *smallest open
instance* — and derives the telescope identities that express every middle vanishing as a unit
equation in the fold tower. No counting anywhere: every step is linear algebra over `ℤ` on the
address simplex, or a Galois/fold identity. Verification:
`experiments/r545_syzygy_calculus.py`, `r545_stage2_survivors.py` (all runs reported below).

---

## 1. The syzygy calculus `[P]`

Let `U = \{x_1,…,x_m\} ⊂ ℤ/n` be pair-free, `n = 2h`. By R544's criterion, `e_j(U) = 0` forces a
perfect matching `M` on the `j`-subsets with matched sums differing by `h`. A matched pair sharing
all but one element forces an antipode (`y ≡ z + h`) — instant kill — so `M` is a perfect matching
of `G_{m,j}` (pairs with `|A∩B| ≤ j−2`), and its equations are

> `⟨χ_A − χ_B,\ x⟩ ≡ h \pmod{2h}` — one row `v_i = χ_{A_i} − χ_{B_i} ∈ ℤ^m` per matched pair.

Because `h ≡ −h \pmod{2h}`, orientation is free, and every integer combination `c` obeys
`⟨Σc_iv_i, x⟩ ≡ (Σc_i)·h`. Three kills, each one line:

- **K1 (parity).** A null syzygy `Σc_iv_i = 0` with `Σc_i` **odd** gives `0 ≡ h` — absurd.
- **K3′ (odd pinning).** `d·(e_b−e_c) = Σc_iv_i` with `d` **odd**: since `d` is invertible mod `2h`
  and `h·\mathrm{odd} ≡ h`, this pins `x_b − x_c ∈ \{0, h\}` — equal or antipodal, both forbidden.
- **K2′ (even pinning).** `d = 2d'` (`d'` odd) and `Σc_i` **even**: `x_b ≡ x_c \pmod h` — forbidden.

(`d = 2d'` with odd weight pins `x_b − x_c ≡ h/2 \pmod h` — a *quarter relation*, a constraint but
not a kill; deeper 2-power denominators likewise only constrain.)

**Correction, owned.** The calculus as first implemented tested only `d = 1` in K3 — incomplete.
The completed criterion is *rational* membership `e_b − e_c ∈ ℚ\,\mathrm{rowspan}` with the
2-adic valuation of the minimal denominator deciding kill vs constraint. The incomplete run left
324 (6,3) "survivors"; the completed catalog kills them all (§3).

> ### If **every** perfect matching of `G_{m,j}` is killed, then `e_j(U) ≠ 0` for every pair-free `m`-set in **every** `μ_{2^k}` — one finite certificate, uniform in `n`.

## 2. `(5,2)` closed `[P]` — and the kill is Pascal's **second** digit

Pair-freeness forces disjoint matched pairs, so `M` is a 1-factor of the **Petersen graph**
(`K(5,2)`). For the spoke factor, outer cycle vs inner pentagram is a balanced split (each point
twice per side), so summing the five oriented equations gives `0 ≡ 5h ≡ h` — absurd; and
`\mathrm{Aut(Petersen)} = S_5` transports the split to every 1-factor. `[M]` all 6 factors
K1-killed. The mechanism, digitally: `\binom 52 = 10 ≡ 2 \pmod 4` — **one Kummer carry** — makes
the number of matched pairs odd; K1 is the *second* 2-adic digit of the Pascal entry, as the Lucas
kill (`\binom mj` odd ⟹ `e_j` a `𝔮`-unit) is the first. Via the palindrome
(`e_3 = e_5σ_{−1}(e_2)`, `e_5` a unit), `(5,3)` closes with it.

## 3. The mass-6 middle **CLOSED** `[P + finite certificate]`

> ### **Theorem.** For every 2-power `n` and every pair-free 6-subset `U ⊂ μ_n`: `e_3(U) ≠ 0`.

Certificate: `G_{6,3}` has **1,411,136** perfect matchings; **all are killed** — K1: 732,126,
K3′: 623,916, K2′: 55,094, survivors **0**. The kill lemmas are proved (§1); the sweep is exact
integer linear algebra (Smith normal form), independent of `n`.

**The discovery path is itself a result.** Under the incomplete catalog, 324 matchings survived =
**2 orbits** under `S_6`, and solving their systems at `n = 32, 64, 128, 256` showed every solution
is a fixed **quarter-point pattern** up to translation — rep 0: `x = s + (h/2)·(0,2,1,2,3,1)`
(forcing `x_1 = x_3`, `x_2 = x_5`), rep 1: five equal addresses — never six distinct pair-free
points. *The only near-realizations of the middle vanishing are torsion configurations* — R405's
"sporadics = torsion", surfacing as the degenerate locus of the matching lattice.

## 4. Total rigidity through mass 7 `[P]`

Assembling: `m ≤ 4` (antichain ends + `(4,2)` R544), `m = 5` (§2 + palindrome + Lucas), `m = 6`
(ends + `\binom 62 = 15` odd + §3 + `e_4 = e_6σ_{−1}(e_2)`), `m = 7` (`\binom 7j` all odd — fully
alive):

> ### **For every pair-free `U` with `|U| ≤ 7` and every `1 ≤ j ≤ |U|`, `e_j(U) ≠ 0`, in every smooth domain `μ_{2^k}`.** The horizon corner is totally rigid through mass 7. The first open cell is now `(8,2)`.

This closes the handoff's item-3 smallest instance (`e_3` at `|U| = 6`, "no literature exists")
and confirms R544's measured total rigidity as far as the certificates reach.

## 5. The Newton telescope of the middles `[P]`

Power sums obey the route's grammar exactly: for `k = 2^v k'` (`k'` odd),

> `p_k(U) = σ_{k'}\big(e_1(π^v U)\big)` — **odd twists are Galois rotations at the same level; even parts are descents.** Every `e_j` is a `ℤ[1/j!]`-polynomial in Galois twists of folded first readouts; every middle vanishing is a relation among the tower's commitments.

Two instances:

- **`e_2(U) = 0 ⟺ e_1(U)² = e_1(πU)`** — *the level-1 readout is the square of the level-0
  readout*: a Merkle collision with algebraic structure, and the exact object for the `(8,2)` cell.
- **`3e_3 = σ_3(e_1) − e_1³ + 3e_1e_2`**, so `e_3(U) = 0` forces `σ_3(e_1) = e_1·(e_1² − 3e_2)`:
  the ideal `(e_1)` is **`σ_3`-stable** and the cofactor `e_1² − 3e_2` is a **global unit**
  (Galois preserves norms — an algebraic identity, no archimedean content). This is the
  `σ_3`-analogue of R542's `σ_{−1}` self-conjugate-ideal criterion: **the middle cells are ideal-
  stability conditions under Galois**, one mechanism family.

## 6. Fences

- The certificates are per-cell and uniform in `n`; §3's sweep rests on the exact SNF
  implementation, cross-validated three ways (hand proofs of `(4,2)`/`(5,2)` reproduced; the
  incomplete-catalog survivors independently analyzed at four values of `n` and found degenerate,
  matching the completed kills; R544's exhaustive `n ≤ 32` data).
- `(8,j)` is **not** swept — `G_{8,2}` has too many 1-factors for naive enumeration; the routes
  are the Newton identity above, or structural kill theorems (matching-class arguments à la
  Petersen), or orbit-pruned enumeration.
- The kill catalog is sound, not proven complete: a future cell may have matchings surviving
  K1/K3′/K2′; then the constraint lattice analysis (as in §3's discovery path) decides — it is
  exact either way.

**The prize is not proved.**

## 7. Next

**(a)** `(8,2)` via `e_1(U)² = e_1(πU)`: the fold-collision equation, attacked with the
`𝔮`-digit stream (both sides `𝔽₂`-graded by the strong antichain — a Berlekamp-style discrepancy
argument); **(b)** structural kill theorems to replace enumeration at mass 8; **(c)** then back to
M0 — the interior-window descent equation — with the corner now rigid through mass 7.
