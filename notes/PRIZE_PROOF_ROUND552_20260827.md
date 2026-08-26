# PRIZE ROUND 552 — the odd machine for **all odd `j` at once**: the partition-parity teleport, Galois-orbit recurrences, and the norm ladder

**2026-08-27. Horizon route, symbolic; generalizing B154 to every odd `j`.** The teleport is one
combinatorial fact — *every partition of an odd number has an odd number of odd parts* — which
forces the machine's entire shape uniformly in `j`. The result: for every odd `j`, a vanishing
`e_j(U) = 0` makes the odd Galois orbit of **each sheet encoding** satisfy an explicit linear
recurrence modulo the encoding's ideal, with leading coefficient `(j−1)!`; and the two sheet
recurrences differ by an exact "norm ladder" identity generalizing R551's. All identities
machine-checked exact (250/250 each, scratchpad `r552_checks.py`). All odd-`j` rigidity now
reduces to **one** statement — orbit incompressibility — and the machine has good reduction at
every relevant prime.

---

## 1. The partition-parity lemma — the teleport `[P]`

Three parity facts, one line each:

- **Odd `e`'s live in the odd-`p` ideal.** In the partition expansion `i!\,e_i = Σ_λ ±c_λ∏p_{λ_l}`,
  every partition `λ ⊢ i` of odd `i` has an odd number of odd parts — in particular ≥ 1 — so
  every monomial contains an odd power sum: `i!\,e_i ∈ (p_k : k` odd `≤ i)`.
  (Instance verified: `6e_3 = 2p_3 + s³ − 3sp_2`; `120e_5`'s seven terms each carry a `p_{odd}`.)
- **Odd power sums are single-sheet twists.** `p_k = σ_k(x) + ζ_nζ_h^{(k−1)/2}σ_k(y)` for odd `k`
  (`x, y` the sheet encodings) — components never mix the sheets.
- **Even power sums are pure-even** (`p_{2l} ∈ ℤ[ζ_h]`), and odd powers `s^r` (`r` odd) have even
  component in `(x)` and odd component in `(y)` (binomial parity).

Consequence: in the even component of any odd-`j` Newton identity, **every term carries a
`σ_k(x)` factor**; in the odd component, a `σ_k(y)` — uniformly in `j`. That is the whole
generalization; no per-`j` algebra is needed for the shape.

## 2. The general orbit-recurrence theorem `[P]`

For every odd `j`, splitting the (denominator-cleared) Newton identity for `p_j = σ_j(e_1)` by
sheets and using §1:

> ### `e_j(U) = 0` (mixed sheets) ⟹ `(j−1)!\,σ_j(x) + Σ_{k<j\ \mathrm{odd}} Γ_k·σ_k(x) ∈ (x)` and `(j−1)!\,σ_j(y) + Σ Γ'_k·σ_k(y) ∈ (y)` — **the odd Galois orbit of each sheet encoding satisfies an explicit linear recurrence modulo the encoding's ideal**, with coefficients `Γ` polynomial in the even data and leading coefficient `(j−1)!`.

`j = 3`: length-1 recurrence — `2σ_3(x) ∈ (x)` — which is B154's **ambiguity** (`σ_3(x) = u_Ax`).
`j = 5`, explicit and verified (250/250 each component):

> `24σ_5(x) + 40E_2σ_3(x) − 120E_5 = x·R_A`, `24ζ_h²σ_5(y) + 40ζ_hE_2σ_3(y) − 120O_5 = y·R_B`,

with `R_A = Q_E + 2ζ_hy²G − 40ζ_h²yσ_3(y)`, `R_B = Q_E + 2x²G − 40xσ_3(x)`,
`G = 10p_2 − 2x² − 2ζ_hy²`, and `Q_E` the even part of `30p_4 + 10s²p_2 − 15p_2² − s⁴` (the
global `j = 5` Newton form `24p_5 = −40e_2p_3 + s(30p_4 + 10s²p_2 − 15p_2² − s⁴) + 120e_5` is
itself verified). In Berlekamp–Massey terms: **the vanishing certifies that the encoding's Galois
orbit has small linear complexity over the tower — the configuration is "compressible".**

## 3. The norm ladder `[P at j = 3, 5]`

The difference of the two sheet recurrences' cofactors is exact and structured:

> `R_A − R_B = 40·\mathrm{even}\big(s·σ_3(σ(s))\big) − 2·N_{n/h}(s)·G` — verified 250/250,

generalizing `j = 3`'s `C_A − C_B = 2N(s)` (which is the `k = 1` rung). **The ladder's rungs are
the even parts of the twisted norms `s·σ_k(σ(s))`.** At `j = 3` the rung was the pure norm and its
leading digit killed all odd masses (B154(ii)); each odd `j`'s kill route is the digit analysis of
its own rung — done at `j = 3`, open at `j = 5` (where the `σ_3`-twisted rung interleaves with
the ambiguity data).

## 4. One target for all odds; good reduction for all relevant primes

> ### **Orbit incompressibility (the general char-0 TIV).** For a pair-free encoding `x = e_1(V)` of a non-torsion configuration (mass ≥ 4), the odd Galois orbit `\{σ_k(x)\}` satisfies **no** recurrence of the machine's shape modulo `(x)`. Given §2, this single statement closes **every** odd-`j` cell; its `j = 3` instance is B154's weight floor, its weight-1 shadow is B135's base injectivity (a theorem), and its known small solutions (cyclotomic units, torsion/affine configurations — mass ≤ 3 by B153(iii)) are exactly the allowed ones.

**Good reduction.** The machine's constants are divisors of `j!` and the structural cofactors are
2-supported (B150's family); since every relevant prime satisfies `p > j` (`p ≈ 2^{128}`,
`j ≤ a^* ≈ 4097`), the odd parts of all constants are invertible mod `p`: **the machine reduces
faithfully mod every admissible split prime, for every odd `j`.** A dirty odd-`j` window runs the
machine mod `𝔭` and lands on an orbit-compressibility collision at the prime — a TIV. So B154(iv)
is now general:

> ### a TIV-free prime exhibits no odd-`j` window, for **every** odd `j` — dirty by good reduction, clean by orbit incompressibility, whose violations are themselves char-0 TIVs.

## 5. Fences

§1–§2 are proved for all odd `j` (the shape by partition parity; explicit coefficient identities
computed and verified at `j = 3, 5` — the general `Γ_k` are effective but not tabulated here).
§3's ladder is proved at `j = 3, 5`; the general rung formula (`s·σ_kσ(s)` even parts) is the
observed pattern at two rungs, stated as such. §4's incompressibility is the **open target** — it
subsumes B154's weight floor and is the entire remaining content of odd-`j` rigidity; the
good-reduction claim is proved at the level of the exhibited identities. Even-`j` cells
(`j ≥ 4`) are not addressed this round beyond R549's `O_j` structure. **The prize is not
proved.**

## 6. Next

**(a)** The incompressibility statement: attack via the ideal side — a recurrence of the
machine's shape makes `(x)`-classes of the orbit `{σ_k(x)}` linearly dependent over the residue
tower; combine with the `gw^eμ` classification (B153(iv)) and the σ-orbit of associates;
**(b)** the `j = 5` rung's digit analysis (the twisted-norm ladder) for a `j = 5` mass sieve;
**(c)** even `j` via `O_j`-pairings once odd orbits are rigid; **(d)** state the safety half's
final conditional form: *MCA at `δ^*` for every smooth domain and split prime, modulo orbit
incompressibility (char 0) and TIV-freeness (the named prime) — two faces of one injectivity.*
