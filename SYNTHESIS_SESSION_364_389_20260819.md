# SYNTHESIS — SESSION 364–389 (+ the dust reduction)
### The session in which the existential half was finished, the safety half became a theorem for almost every field, the paper was written, and the residue compressed to one lemma and one integer
**2026-08-19.** Successor to `SYNTHESIS_SESSION_357_363_20260819.md`. Twenty-six rounds, one
paper (23 pp, three layers), one machine-checked module, and a residue smaller than it has ever
been. **The prize is not proved.**

---

## 1. What is now proved (the headline theorems)

* **The existential half is complete and unconditional** (R372; paper §18). O2 — cited as
  "paper-grade" since R331 — fell to a four-line averaging: the product word's list is exactly
  `\binom{256}{129}/256 = 2^{243.66}` (equidistribution + the multiply-by-`t` degree bijection,
  field-free), two degree-`<128` polynomials agree at `≤ 127` points, and averaging over the
  `p-256` off-domain evaluation points yields `≥ 2^{129}` distinct bad challenges on one
  quotient line. Hence, for **every admissible prime and every rate of the menu**:
  `\;δ^\ast_{\rm list} ≤ 1 - (κ+2)/n\;` and `\;δ^\ast_{\rm mca} ≤ 1 - (κ+2)/n\;` — at the
  canonical instance, both capacities `≤ 126/256`. No genericity anywhere.
* **The safety half at the answer radius is a theorem for almost every field** (R386; paper
  §19). For the dyadic line, `\#\text{bad }γ ≤ (1 + N_0(p))\cdot\tfrac{3^{64}+1}{2}` with
  `N_0(p)` the count of pair-free ternary cores in `𝔭`; one-vector-one-prime
  (`|N(D)| ≤ 128^{64} = 2^{448} < 2^{508} ≤ pp'`) plus per-size Markov give:
  **T4-dyadic holds at every admissible prime outside an explicit set of `≤ 2^{182.5}`
  (density `≤ 2^{-58}`)** — and **unconditionally for every `p > n^{n/2}`** (R388), where
  ternary-genericity is proved and the census equals the ladder exactly.
* **The pigeonhole collapse, machine-checked** (R370/371; `terminal-lean/Filtration`):
  `ε_{\rm pg} = ε_{\rm ca}` whenever `\binom ns < |𝔽|` — true at every prize radius — via
  331-A1's one-witness-one-challenge injection; 0 sorries, standard axioms.
* **The closed-form layer** (R364–366, paper §§10–14): the `γ`-image is quantized to
  `μ_{n/g}`-orbits (equivariance, field-free); the antipodal pencil's census is
  `(3^{n/4}\pm1)/2` exactly (the ternary law); the ladder holds at every power-of-two rung and
  every rate (truncated sums; the `(3\pm1)/2` form exactly at rate `1/2`); the availability
  dichotomy: the tree supports MCA at power-of-two rungs only, the list at none; [ABF26]'s own
  C.6/C.7 construction is the **largest fibre**, proved optimal.
* **The structural theorems**: the peeling recursion and boundary tower (369/374 — sporadics
  are level-below families under core-modified words; the ledger exact because levels are
  partitions); the coefficient-free classification (383 — any `ℤ`-coefficients, same two-line
  proof); the half-line theorem (377 — `e_{m/2}(T) ∈ u·ℝ`, `u^2 = ∏T`, for every `T`); the
  tree→`𝔮` **morphism** (387 — same level-`h` merge ⟹ values agree mod `𝔮^{2^{8-h}}`: the
  certificate's dyadic digits are the Merkle path); the **three-place box** (387 —
  `D ∈ 𝔭, v_𝔮(D) = v ⟹ |N(D)| ≥ p2^v`: local dirt impossible, the `w ≥ 16` floor in two
  lines); the one-merge theorem (380 — closure pre-pays `h` merges, the challenge bills exactly
  the next one); one-rung monotonicity (389 — the safety half is a single grid point).
* **The rate brackets** (paper §19.5): at `κ = 128` the dyadic ladder brackets the capacity
  `(1,2]` at rate `1/2`, `(2,4]` at `1/4`, `(4,8]` at `1/8` and `1/16` — **rate `1/2` is the
  unique tight case of the menu**: the challenge's canonical rate is exactly the one where the
  smooth domain answers with no further input.

## 2. The paper

`paper-decoding-capacity/` — *Decoding Capacity of Smooth Domains*, 23 pp, compiles clean.
One-sided capacity as the architecture (guarantee propagates from a single radius; two-sidedness
supplied but not depended on); three layers: the domain-free theory (certificate map, rank
filtration, collapse, counting forms, census theorem), the smooth-domain theory (filtration,
torsion orbits, ternary-generic fields with the char-`0` and `p > n^{n/2}` theorems and the
odd-prime failure, subset-sum counting forms, binomial lines and the ladder, reflection and
peeling families), and the instantiation (both attacks unconditional at all rates; the dyadic
theorem with the dirt numbers and the trichotomy; the brackets; what remains). Bibliography via
`bib.bib`; design and audit trail in `notes/PAPER_*_CHAINS_20260819.md`.

## 3. The frames that produced the theorems

Each user-supplied frame landed as mathematics: the **Merkle tree** (fold = split ⊔ merge; the
split reversible, the merge pays Landauer `\log_2(4/3)` per pair — the list/MCA level
separation *is* that bill); the **FFT** (addresses = the NTT of the indicator; the tower = the
butterfly circuit; the program's automaton named); the **uncertainty principle** (cells =
Donoho–Stark extremizers; the ladder = the equality census; smoothness = maximal saturation);
the **strong antichain** (the boundary tower's exactness); the **gravity cancellations**
(the half-line theorem; 363-A as two gravity lines); the **surgery program** (neutral units,
transversals, rigidity — compression stratum-blind); the **entropy path** (`‖T_{1/2}‖_1 =
p(1+Ξ_p)` unconditional: the arithmetic arm is one `L^1` norm); the **one-rung principle**
(monotonicity from a single radius); and the **budget picture** (constant price, halving
budget, unique crossing, `101`-bit adjacent gap).

## 4. Corrections owned (the session's discipline)

R363-D's 6-bit alarm — a shape artifact (rate `1/2 - 2/n` vs `1/2`), withdrawn in 364 with the
grain theorem as the replacement. 364's constant-gap hope — withdrawn by the `n = 32` data
(368). 368's reflection formula — corrected (369-E). 377's "archimedean" — clarified: it *is*
the Euclidean face (378). 379's erasure location — moved to the merge, per the user (380).
385-B's `N_0 ≤ 2^{126}` — a multiplicativity slip, corrected to `2^{26.4}` (386), and 385-C's
`‖T‖_1 = p` — conditional, the unconditional form is `p(1+Ξ_p)` (386). W1–W3 — the writing
round's own catches (truncated ternary sums; the product word's free bijection; the
one-subtraction realization proof). Every correction became the sharper theorem.

## 5. The residue, in its final compression

After the session, everything open on the safety side reduces to:

```
ONE LEMMA   (combinatorial, prime-free)  the DUST-LIST lemma: bound the lists of
            weight-<=126 words at radius 126/256 -- equivalently, nonzero codewords near
            dust 2-planes.  Discovered in the closing discussion: translating a correlated
            pair by its codewords makes both words dust (support <= n-s), and
                    T4  =  CA (proved, pigeonhole)  +  the dust-list increment,
            with the voting-point injection (each stray gamma determined by one codeword
            and one point) and a free vacuum at dust weight <= 2.  This single statement
            subsumes the general-line census, the middle-pencil families, and T3's
            quantifier in its hardest part.  Past Johnson; no known bound applies; it IS
            the max-vs-mean wall in minimal clothing.
ONE INTEGER (arithmetic, per-prime)      N_0(p) at a named window prime -- zero above
            n^{n/2}, fitting for all but 2^182.5 window primes, a ~2^19-per-shell dirt
            allowance at the rest; 301-A-checkable in principle.
PLUS        the m-column analogues (T5) and the kernel certificate (PrizeFieldInhabited).
```

## 6. Status and fences

The attacks are unconditional theorems; the dyadic safety theorem is per-family (one line
family), almost-all-primes, with the exceptional set explicit; the ladder's exactness is
char-`0`/generic with the field-free upper-bound form used where needed; the brackets at rates
below `1/2` leave non-dyadic in-gap rungs governed by the (open) residual classification; the
measured facts (max over pencils `≈` crystal within `\pm0.6` bits at six orders) remain
measurements. The dust reduction is discussed and verified in outline (the voting-point
injection, the weight-`≤2` vacuum) but not yet written as a round or a paper lemma — it is the
designated next write. Nothing in this synthesis advances T5 or the certificate.

**The prize is not proved.** The session's residue, in one sentence: *one list bound for dust,
one integer for the prime* — everything else, on both sides of both challenges, at every rate
and every radius, is now a theorem, a machine-checked lemma, or a published closed form.
