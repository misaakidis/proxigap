# THE IMAGE AND THE INDUCTION — one identity in six coordinates, the fold as an induction on rungs, and exactly what must be assumed

*Companion to `notes/THE_PROOF_CHAIN_20260920.md` ("the chain note"), which fixes notation and carries the proved links;
section numbers `§N` refer to `notes/THE_ORTHOCENTRE_THEOREM_20260918.md`. Tags `[P] [T] [M] [C] [D] [X] [S]`, field tags
`⟨any⟩ ⟨0⟩ ⟨r⟩` as there. Symbolic throughout; the prize numbers appear only in §6.*

> **Status. The prize is not proved.** This document is a **synthesis, not yet gated**: every `[P]` names its source;
> items marked **†** were derived in the session of 2026-09-20, checked numerically at `n ≤ 32` only (`[T]`), and have
> **not** passed the reviewer. §4 states a **conditional** theorem; its hypotheses (H1)–(H4) are *hypotheses*, and §5
> records that (H1) in its strong form is **false** and what weaker statement is actually needed.

---

## 1. The image

Everything below is one identity, **`(1 − z)(1 + z) = 1 − z²`**, read in six coordinates.

| coordinate | the fold `z ↦ z²` becomes | tag, source |
|---|---|---|
| angle `θ` | the doubling map; the Bernoulli shift on binary digits | `[P]`, banked (`PRIZE_PROOF_ROUND170`, `ROUND348`) |
| probability `x = \lvert1−z\rvert²/4 = \sin²(θ/2)` | the logistic map `x ↦ 4x(1−x)`; `x + (1−x) = 1` is Thales, `\lvert1−z\rvert² + \lvert1+z\rvert² = 4` | `[P]`, banked (ibid.; filed "spent and negative" at `ROUND82`) |
| the Thales triangle `(−1, 1, z)`, legs `a, b` | `\lvert1 − z²\rvert = ab = 2h`: **the triangle is replaced by twice its altitude** † | `[P]` elementary |
| chords | `P_T(φ)·P_T(φ+π) = P_{T²}(2φ)`, `P_T(φ) := ∏_{x∈T}2\sin\frac{φ−θ_x}{2}` — the double-angle formula, chord by chord † | `[T]` |
| the uniformiser `π = 1 − ζ` | Frobenius: `E_T(z)² ≡ E_{T²}(z²) \pmod 2`; Lucas and Kummer's carry count | `[P]` `⟨0⟩`, banked (NS1003 §54, note §47) |
| a function `f` on `μ_n` | the butterfly: even frequencies `=` transform of `f(x)+f(−x)`, odd `=` twisted transform of `f(x)−f(−x)` † | `[P]` `⟨any⟩` standard (radix-2 FFT; FRI's fold) |

**1.1 The tree.** `μ_{2^m}` is the depth-`m` backward tree of the fixed point `z = 1`; siblings are antipodes; a coset of
`μ_M` is a ball; *every ball sums to zero* (§237). Over `𝔽_r` the squaring graph is cycles (the odd part of `r−1`, where
squaring is a permutation) carrying complete binary trees of depth `v_2(r−1)`. `[P]` standard.

**1.2 Holes and islands.** The *defect* of `T` at scale `M` is the shortest representative of `1_T` modulo functions
constant on cosets of `μ_M` — islands `+1`, holes `−1` (chain note, M2). In the butterfly these are the non-zero
**differences** at the corresponding level: a defect has a *level*, and each fold moves it up one level. †`[D]`

**1.3 The locator is the common parent.** † `[P]` `⟨any⟩` For a `k`-multiset `T` and nodes `u_1 ≠ u_2`,
`∏_{y∈T}λ(y) = Λ_T(u_1)/Λ_T(u_2)`, `λ(y) = (u_1−y)/(u_2−y)`. **Records are the locator's coefficients; incidences are
its values at the nodes.** On the unit circle `\lvert E_T(e^{−iφ})\rvert = \lvert P_T(φ)\rvert`, so the records are the
Fourier coefficients of the real chord-product function `P_T` (`e_j` at frequency `k/2 − j`): the mirror law
`e_{k−j} = e_k\overline{e_j}` says `P_T` is real; a gap is a missing band; the reflection lemma (lane entry A25
addendum) says `P_T` is odd about a mirror through two of its own points, so its mean — the middle record — vanishes.

**1.4 Folds carry orders.** † `[P]` `⟨any⟩` **`λ_u(y)·λ_u(−y) = λ_{u²}(y²)`.** Hence an order-`2k` product on
antipodally paired tuples *is* an order-`k` product on the folded polygon with squared nodes; a general product is a
multi-scale product `∏_s Λ_{Q_s}(u_1^{2^s})/Λ_{Q_s}(u_2^{2^s})`, `Q_s` pair-free at level `s` — the same normal form
as `E_T = ∏_sE_{Q_s}(z^{2^s})` (NS1002 §27(b), telescoped). For the unpaired part,
`λ(y)² = λ_{u²}(y²)·\mathrm{CR}(u_1,u_2;y,−y)`, and on the circle the cross-ratio is
`\tan\frac{α_1−θ}{2}\big/\tan\frac{α_2−θ}{2}`: choosing a sheet inverts it, so one fold down a relation among unpaired
points is a **signed sum** — a Littlewood–Offord problem whose signs are the sheet variables (§248). Viète's formula
seen from `y`, `u^ν − 1 = (u−y)∏_{s<m}(u^{2^s} + y^{2^s})`, has one factor per ultrametric sphere around `y`.

**1.5 The checkerboard.** † `[P]` `⟨any⟩`, odd characteristic. Ordering even indices first, the syndrome matrix
`H[i,j] = Σ_{x∈T}c_xx^{i+j}` becomes `[[A_0, B],[B^{\!⊤}, A_1]]`, all three blocks syndrome matrices on the folded nodes
with weights `c_x + c_{−x}` (even cells) and `(c_x − c_{−x})x` (odd cells). With `u` unpaired points and `p` antipodal
pairs in `T`: `\mathrm{rank}\,B = u + \#\{`pairs with `c_x ≠ c_{−x}\}`, `\mathrm{rank}\,A_0 = u + \#\{`pairs with
`c_x ≠ −c_{−x}\}`; so `u ≤ \mathrm{rank}\,B ≤ u+p` and `\lvert\mathrm{rank}B − \mathrm{rank}A_0\rvert ≤ p`. **For
unweighted `T` the odd checkerboard has rank exactly the pair-free part.** On a line `c(γ) = a + γb` the four special
parameters of a pair (kill `x`; kill `−x`; hide from `B`; hide from `A_0`) form a harmonic quadruple.
*(Corpus not yet checked for this lemma; NS1002 §27 is adjacent.)*

**1.6 The places.** `2` is totally ramified, `(2) = (1−ζ)^{n/2}` — the prime of the domain. `r` is completely split,
`(r) = ∏_a𝔓_a` over the `n/2` odd residues `a` — the prime of the field; the same residues index the star-polygon
redrawings `x ↦ x^a`, i.e. the complex places. `α ∈ ℤ[ζ]` is the integer matrix `α(C)` (`C =` "multiply by `ζ`");
its eigenvalues over `ℂ` are the conjugates, over `𝔽_r` the residues `α(g^a)`; `N(α) = \det α(C)`. **The value in
`𝔽_r` is one eigenvalue of an integer matrix** — a *fingerprint*: identities survive; size, the `2`-adic valuation,
Galois symmetry and positivity do not. `[P]` standard; the dictionary is `[D]`.

**1.7 The one metric remnant.** `[P]` `⟨r⟩` (§253 item 1) `α ≠ 0`, `α ∈ 𝔓` `⟹` `μ(α) ≥ r^{2/φ(N)}`, where `μ` is the
mass and `N` the conductor: reduction is injective on differences of mass below `r^{4/h}` at conductor `h`.

---

## 2. Setting (chain note §0, verbatim in symbols)

`n = 2^m`, `N = 2^L`, rung `a`, `t = N − a`; hole period `M_h = 2^{⌈\log_2a⌉−1}`, folded polygon `n' = n/M_h`, folded
dimension `k' = N/M_h`; census unit `C_1 = \binom{n'−1}{k'−2}`; budget `B = ε\lvert F\rvert`. `γ` is bad at rung `a`
iff some `t`-set `T` has `(φ_u + γφ_w)(X^jV_T) = 0` for `j < a`, non-correlated. Bad at `a` implies bad at `a−1`, so
`a^*` is well defined (chain note §0, `[P]` `⟨any⟩`).

---

## 3. The induction: each rung is the horizon after a fold

**(I0) Scale-freeness** `[P]` `⟨any⟩` (§204 item 1). *Full cliques contract*: if `T ⊇ π^{-1}(Y_f)` the locator factors
and `(T, λ)` is the same problem with the full cliques removed; **only the number `e` of missing (partial) cliques
matters.** In the image this is §1.4's multi-scale product with the periodic factor divided out.

**(I1) The inductive step** `[P]` `⟨any⟩`. Going from the polygon `μ_{n_j}` to `μ_{n_j/2}`: the periodic part of a
certificate descends exactly (the descent halves position and length and needs pairs — lane entry A25.1); the record
gap law's lower bound `L ≥ M − 1 − d − (q − h)` (holes `h`, islands `d`, filter `q`; lane entry A26.6, `[P]` with zero
violations against the exact harness) is stable under the step. **What does not descend exactly is a shifted window:
off the anchor the fold keeps position and loses precision** (§249 item 7; A25.1).

**(I2) The base: the folded polygon.** `[P]`/`[T]` On `μ_{n'}` the layer-one count of a carrier line with `ρ` roots in
distinct cliques is `\binom{n'}{k'−1} − \binom{n'−ρ}{k'−1}`, reproduced exactly by `experiments/ns1011_squeezed_window.py`
at `ρ = 1, 2, 3`; hence
> **`K_1(ρ) ≤ \binom{n'}{k'−1}\big/\binom{n'−1}{k'−2} = n'/(k'−1)`, for every `ρ`.**

**(I3) One partial clique creates no new parameter** `[P]` `⟨any⟩` (Theorem C, §204 item 2): *on comb lines with a
monomial carrier at full window*, a non-periodic certificate with `e ≤ 1` shares its parameter with a periodic one.
Two partial cliques: periodic unless `\lvertμ_0\rvert = \lvertμ_1\rvert` (Theorem D, `⟨0⟩`).

**(I4) The prime certificate** `[P]` `⟨r⟩` (§253 item 3). For every vanishing condition of mass `μ` stated at
conductor `h`: `μ < r^{4/h}` makes reduction faithful. At order two on a single polygon, `μ ≤ 144`, so the certificate
is the **single inequality `r^{4/ν} > 144`**, and then `R_2 ≤ 10ν²` off (E1) in both characteristics (§252 item 5,
§253 item 3).

---

## 4. The conditional theorem

> **Theorem (conditional) `[D]`.** Assume
> **(H1)** every *core* certificate at the critical rung has at most one partial clique (`e ≤ 1`);
> **(H2)** comb lines with monomial carrier dominate: no line has more bad parameters than the worst such line
> ((D′₂-dom′), open);
> **(H3)** every arithmetic condition used is stated on the folded polygon `μ_{n'}` with mass below `r^{4/n'}`
> (so that (I4) is the whole prime certificate; otherwise (K));
> **(H4)** (★′): the ternary family of the attack branch has no box vector (finite; running).
> Then `\#\mathrm{Bad}(a) ≤ \frac{n'}{k'−1}·C_1` at the first rung `a` where `\frac{n'}{k'−1}C_1 ≤ B`, the attack
> branch gives the matching lower bound one rung below, and
> **`δ^* = 1 − ρ − a^*/n` with `a^* − 1 = 2\lvert H^*\rvert`** as in the staircase (§216).

*Proof sketch.* (H2) reduces to comb lines; (I0) removes full cliques; (H1) with (I3) leaves no parameter beyond the
periodic certificates, which (I2) counts; (H3) with (I4) transfers every step to `𝔽_r`; the attack branch is the chain
note's T2–T2b with (H4). ∎ *(This is the chain note's Y with its four open statements replaced by four named
hypotheses; nothing is proved here that is not proved there.)*

---

## 5. What (H1) is, and what it is not `[X]`/`[D]`

**(H1) is not an axiom and does not follow from any continuity.** Cyclotomic integers are discrete — `ℤ[ζ]` is a
lattice, §1.6 — and the statement is about finite sets of polygon points; nothing varies continuously. It is a
hypothesis about certificates, and **in its strong form it is false**:

- Theorem D's twisted sets have `e = 2` and are not periodic on a real circle of parameters (§204 item 3).
- The exact toy (`ns1011`, lane entry C23, unreviewed): at `(n,N,a) = (16,8,3)` a structured line has
  `26 = 1.238·C_1` bad parameters against `21` periodic ones; at `(32,16,3)`, `6271 = 1.253·C_1`. **The twist part is
  `+0.238` and `+0.253` of `C_1` — non-zero, and stable in `n'`.**
- At `n = 32` there are `34{,}042` filter-free gapped sets outside the periodic class; they reduce to ten primitive
  affine orbits, all of tower-filter type `E_T = A_B(z)E_{T'}(z)` — *a filter-free gap at conductor `2N` is a filtered
  gap at conductor `N`* (lane entry A26, unreviewed). **"`q = 0`" is not closed under the tower**, so the induction of
  §3 cannot be run on filter-free statements alone.

**What the theorem actually needs is weaker and is a count:**
> **(H1′) `[C]`.** *Certificates with `e ≥ 2` contribute at most `κ·C_1` bad parameters, with
> `\frac{n'}{k'−1} + κ ≤ B/C_1`.*

The toy measures `κ ≈ 0.25` on the families covered and finds a **trade-off** — every twist-rich line found has a
collapsed layer one (`26 = 16+10`, `6271 = 2030+4241`), and none has a full layer one with many twists. *That
trade-off is the object Step B must bound.* Not covered by the toy: `n = 64`, hub lines, Theorem-O/altitude lines,
tower-filter lines as such, `ρ > 3`, and any serious adversarial search. (H1′) is the chain note's **(★)/(F)** and
**Step B** together, restated; this document does not close them.

**On "smooth and stable".** `[D]` The three window numbers say where stability is available. *Combinatorial:* `B/C_1`
against `n'/(k'−1) + κ`. *Statistical:* `B/\sqrt{\lvert F\rvert}` — if below `1`, no square-root-cancellation argument
resolves the budget, and counting must be exact. *Arithmetic:* `r^{4/n'}` against the masses used. Rigidity "toward
infinity" is real — the staircase is a step function of `B` with plateaux of width `\log_2\frac{C(n'/2\text{-level})}{C(n'\text{-level})}`
bits — but the prize sits near an edge of its plateau, which is why the constant matters.

---

## 6. Instantiation (the only place the prize numbers appear)

`n = 2^{20}`, `N = 2^{19}`, `\log_2r = 254.857`, `ε = 2^{-128}`: `B = 2^{126.857}`; `a^* = 8193`, `M_h = 8192`,
`n' = 128`, `k' = 64`, `C_1 = \binom{127}{62} = 2^{123.126}`; `δ^* = 1/2 − 1/128 − 2^{-20}`.
*Combinatorial window:* `B/C_1 = 13.275`; `n'/(k'−1) = 128/63 = 2.03`; so (H1′) needs `κ ≤ 11.2`. One level up the
census is `≈ 2^{250.65}` (extrapolated), over budget by `2^{123.8}`.
*Statistical window:* `B/\sqrt r = 2^{-0.57}`.
*Arithmetic window:* `r^{4/128} = 249.74 > 144`; at conductor `256` the floor is `15.80`; at the full conductor it is
`≈ 1.0007`, vacuous.

---

## 7. Open

(H1′) `=` (★)/(F) with Step B — including a count of tower-filter interference gaps, orders `k ≥ 3` (nets;
`(D,D)` correspondences), term (C) with a `Θ(n'^3)` locus set, (WE-count) for `3w/2 < k ≤ 2w`; (H2) `=` (D′₂-dom′);
(H3) `=` (K) beyond the injectivity radius, and (C-res′); (H4) `=` (★′); (Mult-2)'s tangent case; (Rank-core); the
re-gating queue of §253 item 7. **The prize is not proved.**

---

## 8. The octave induction (added later the same day; ungated, † as in the header)

**8.1 The octave decomposition** `[P]` `⟨any⟩`, odd characteristic (NS1002 §27(b), telescoped; lane entry A26.1(b)).
Split a (multi)set `T ⊂ μ_n` into its antipodal pairs and its unpaired part `Q_0`; the pairs fold to a (multi)set one
octave down; repeat. Then
> `E_T(z) = ∏_sE_{Q_s}(z^{2^s})`, each `Q_s` **pair-free** on `μ_{n/2^s}`, and **`\lvert T\rvert = Σ_s2^s\lvert Q_s\rvert`**

— a binary expansion of the set; `(\lvert Q_s\rvert)_s` is its **octave profile**. *Link to the cliques:* a point of
`Q_s` is a full clique of `μ_{2^s}` that did not complete to one of `μ_{2^{s+1}}`, because two full cliques merge
exactly when their labels are antipodal, `(1−Yw)(1+Yw) = 1−Y²w²`. **The clique structure at the next octave is the
pairing structure of this octave's labels.** A full clique is a scalar of `F[w]` (which is why full cliques contract,
§3 (I0)); a partial clique is a non-scalar factor.

**8.2 The three defects are three profiles** † `[P]` identity, `[D]` reading. Viète seen from a point,
> `E_{μ_M∖\{x\}}(z) = ∏_{s<\log_2M}\big(1 + (xz)^{2^s}\big)` — **a hole is one unpaired point at every octave below the horizon**, profile `(1,1,…,1)`;

an **island** is one unpaired point at octave `0`, profile `(1,0,…,0)`, and is slack (chain note T2); a **twist** is a
pair-free part one octave below the horizon. So the chain note's (F) reads, in the image:
> **(F-oct) `[C]`.** *Every certificate has the profile: islands at octave `0`, one tail `(1,…,1)` per hole, a
> pair-free part of bounded size at octave `\log_2M_h − 1`, full cliques at the horizon — and nothing at the
> intermediate octaves.*

**8.3 The anchored ruler, by octaves — one input only** † `[P]` `⟨0⟩`. *If `p_{2^s}(T) = 0` for every `2^s < M`
(`T` a multiset), then `T` is `μ_M`-periodic.* Proof: `p_1(T) = p_1(Q_0)`, and a pair-free multiset with zero sum is
empty (M1, the diameter); so `T` is a pull-back, `p_2(T) = 2p_1(Q_1)`, and so on up the octaves. ∎ Only the **dyadic**
power sums are used, and the only `⟨0⟩` input is M1, once per octave. *This is the ruler of the chain note's M2 by a
shorter route (`[S]`: §168's own statement not re-read); in particular the periodicity step of Theorem A's proof
(Newton `→` M3 `→` M2) can be replaced by it, which removes the `3`-twist and Kronecker from that proof.* Over `𝔽_r`
each step is one instance of "a pair-free multiset on `μ_{n/2^s}` of the relevant size has non-zero sum mod `𝔓`": true
inside the injectivity radius (top octaves, small conductor), open below it — **(K), located octave by octave.**

**8.4 Degree and excess are sum and difference** † `[P]` given the order-basis theorem (shifted row degrees of a
reduced order basis sum to the order plus the shifts). A gap of length `L` with a filter of degree `q`, ending at
position `D`, is a Padé statement for `1/E_T`; its rank-two solution module has shifted minimal indices with
`δ_1 + δ_2 = D + \text{shift}` — **the McMillan degree, conserved** — and the gap exists only if
**`δ_2 − δ_1 ≥ e + 1`**, `e = L − q`. A balanced pair has `e ≤ 0`: the free zone of §246. *So filter-freeness is not
inherited under a fold (the rank doubles and the imbalance can move between and within the quadratures), while the sum
cannot move; the inductive object should be the vector of minimal indices.* `[C]`, not built.

**8.5 The horizon carries its defects with it** † `[T]` (exact; `experiments/ns1011_squeezed_window.py`, the
structured line of its self-test T2 and its lift; `q = 1179649`). At `(n,N,a) = (16,8,3)`, `M_h = 2`: `26` bad
parameters `= 16 + 10`; the `10` twist parameters have **only** certificates of profile `(5,0,0,0,0)` — pair-free
five-sets — and the rest have one of profile `(1,2,0,…)` or `(1,0,1,…)` (hole tail plus full cliques). At the lift
`(32,16,5)`, `M_h = 4`: again `26 = 16 + 10`; the `10` twist parameters have only certificates of profile
`(1,5,0,…)` — **hole tail `(1,1)` plus a pair-free part of size `4` at octave `1 = \log_2M_h − 1`** — and the hole
family has `(1,1,2,…)`. Every profile that occurs (`18746` certificates) is of the (F-oct) form, the larger `\lvert Q_0\rvert`
being islands. *So at toy size the lift shifts the profile by one octave and lengthens each hole tail by one: the
twist rides one octave below the horizon.* That is the inductive form of (F-oct); it is evidence at two sizes, not a
proof.

**8.6 Where the induction stops** `[D]` (chain note §4, restated in the image). For carrier `×` envelope,
`Λ_T = G(w)·K(z)` with `G` the full cliques and `K = ∏_{s<\log_2M}E_{Q_s}(z^{2^s})` the defect polynomial; the
certificate conditions say that the envelope `E_γ(w)` is a **common filter** for the `M` interleaved rows of `K`. If
`\deg K < M` the rows are constants, the conditions decouple, and one recovers "islands are slack" and the packing
`\mathrm{supp}\,c ⊂ [a−M, M−1]` (T2, T3(e)). A twist has `\deg K ≥ M`: the rows are genuine polynomials in `w`, the
conditions are three-term recurrences mixing them, and nothing vanishes termwise. *The missing statement is a count of
the `K` of degree `≥ M` admitting a common filter — (H1′) again.*

**8.7 Rich `⟹` symmetric** `[C]`. The prime's own symmetry is Frobenius acting on `μ_n`: non-trivial at a non-split
prime (cyclotomic cosets, subfield subcodes; the mirror when `p ≡ −1`, the Lucas-sequence case), **trivial at a split
prime** `[P]`. Non-comb lines are nevertheless available to the adversary over every field, so (H2) is the inverse
statement: *a line with far more bad parameters than the first moment is structured by a subgroup of the domain's
symmetries — rotations (comb lines), reflections, dilations, Frobenius.* It is (Loc) in another language.

**The prize is not proved.**

---

## 9. The pairing as a supersymmetry, and the dark spots (ungated dictionary; every formula `[P]` elementary, the physics words `[D]`)

**9.1 The supercharge.** `F[z] = F[w] ⊕ zF[w]` is a `ℤ/2`-graded module (even and odd parts, the two quadratures), and
multiplication by `z` is an **odd operator whose square is the even central one**: `Q = \begin{pmatrix}0&w\\1&0\end{pmatrix}`,
**`Q² = w`**. The grading operator is the half-turn `z ↦ −z`. Over a folded point `y` the two eigenstates of `Q` are
`±\sqrt y` — **superpartners are antipodes**, of equal "energy" `y` and opposite charge. `Q` preserves `w` (the folded
polygon), the pairing, and the conserved degree of §8.4. A *supertrace* sees only unpaired states: **the odd power sums
of `T` are those of its pair-free part `Q_0`** — the diameter lemma M1 is the statement that this index vanishes only
when there is nothing unpaired (`⟨0⟩`). The tower `z = \sqrt w = \sqrt{\sqrt{w_2}} = …` is a tower of supercharges,
one per octave.
*Inverses.* `Q` itself is invertible on the circle and `Q^{-1} = z^{-1} = \bar z` is the **mirror**. `Q² = w`, the fold,
is not invertible: undoing it is a choice of sheet `±\sqrt y`, a `ℤ/2`-torsor at each point. Grading, inverse and
unfolding are the three roles of one `ℤ/2` (half-turn, mirror, sheet).

**9.2 Pairs and the circle are the two places.** At the prime `2` every mechanism comes in pairs — the tree of
siblings; `2`-adically the polygon is not a circle but a nest of spheres about `1`, `\lvert1−ζ_{2^k}\rvert_2 = 2^{-1/2^{k−1}}`,
and the fold maps sphere `k` to sphere `k−1`. At the archimedean place everything lives on the circle, and the fold is
its double cover: it splits the circle into two sheets, each mapped onto the whole.

**9.3 Dark spots.** The chord product `P_T(φ) = ∏_{x∈T}2\sin\frac{φ−θ_x}{2}` is a wave on the circle whose **nodes are
the points of `T`**; its **dark harmonics are the vanishing records**. A clique is a standing wave `2\sin\frac{Mψ}{2}`,
two spectral lines and everything else dark. **A clique with one hole is the Dirichlet kernel**,
`\sin\frac{Mψ}{2}\big/\sin\frac{ψ}{2} = ∏_{s<\log_2M}2\cos(2^{s−1}ψ)` — a finite Riesz product over the octaves, which
is `∏_s(1+z^{2^s}) = Σ_{k<M}z^k`, the uniqueness of binary expansion — every harmonic equally lit (§8.2's hole tail).
The **superpotential** `−P_T'/P_T = −\tfrac12Σ_x\cot\frac{φ−θ_x}{2}` is the logarithmic derivative of the locator,
i.e. the generating function of the power sums (Newton); its poles are the dark spots. Dark harmonics arise in two
ways: by a **selection rule** — rotation (`M ∤ f`), reflection through two nodes (`f = 0`), full pairing (odd `f`) —
or **accidentally**, by interference between octaves. "Rich `⟹` symmetric" (§8.7) says: *many dark harmonics need a
selection rule.* **The prize is not proved.**

---

## 10. Interference across octaves: the exact count, and the proved form of sparsity (ungated; † as in the header)

**10.1 The census** `[T]` (exact: every zero tested modulo two `31`-bit primes at once; harness
`experiments/ns1012_octave_census.c`; sets containing the point `1`, all sizes). A vanishing record `e_j(T)`, `0 < j < \lvert T\rvert`,
is **structural** if `j` has no representation `j = Σ2^sj_s`, `j_s ≤ \lvert Q_s\rvert`; **intra-octave** if it has exactly one; an
**interference** zero if it has two or more.

| `n` | structural | intra-octave | interference |
|---|---|---|---|
| `8` | `40` | **`0`** | `4` |
| `16` | `2032` | **`0`** | `824` |
| `32` | `1{,}575{,}080` | **`0`** | `816{,}184` |

 *(a)* `[T]` `n ≤ 32`, `[C]` in general: **a pair-free set on `μ_{2^m}` has no vanishing record** — every accidental zero is
interference between at least two octaves. *(b)* `[P]` the smallest interference zero is `\{u,−u,x,y\}`, `xy = u²`
(octave `0` contributes `xy`, octave `1` contributes `−u²`), and there are exactly `n(n−4)/4` such sets (`8`, `48`: matches).
*(c)* `[P]`/`[T]` **interference is lift-invariant**: for a fully paired `T = π^{-1}(T_1)`, `E_T(z) = E_{T_1}(z²)`, so the
interference zeros of `T` are those of `T_1` at doubled index and every odd index is structural; the census shows it
exactly — the `n = 32` counts by (lowest, highest) octave `(1,2), (1,3), (1,4), (2,3) = 224, 572, 24, 4` are the `n = 16`
counts `(0,1), (0,2), (0,3), (1,2)`. *(d)* `[X]` The "interference sparsity" conjectured earlier the same day (at most
`\log_2n − 2` interference zeros in a run) was **ill-posed**: the `36` runs at `n = 16` with two adjacent interference
zeros are all `T = π^{-1}(\text{the } n = 8 \text{ accident}) ⊎ \{x\}` — **one** accident `f_2 = 0` seen in both quadratures,
`c_4 = f_2`, `c_5 = −xf_2`. The right statement is 10.3.

**10.2 The structural gap law is binary expansion** `[P]` `⟨any⟩`. The representable indices are
`[0,q_0] + 2[0,q_1] + 4[0,q_2] + …`; below octave `σ` the non-representable ones form gaps of length exactly
`2^σ − 1 − D_σ`, `D_σ = Σ_{s<σ}2^sq_s` (the points of `T` outside full `μ_{2^σ}`-cliques), when `D_σ < 2^σ − 1`. This
is the lane's law `M − 1 − d` (A25/A26), now a statement about digits. *And no run of zeros, of any kind, is longer than
`2^σ − 1 − (\lvert T\rvert \bmod 2^σ)` for some `σ` (parity, chain note M4, `⟨0⟩`): structure attains the cap, and
interference can only help a set whose low octaves are overfull.*

**10.3 The sharp descent** † `[P]` `⟨any⟩`, odd characteristic. Write `T = Q_0 ⊎ π^{-1}(T_1)`, `u = \lvert Q_0\rvert`,
`A = E_{Q_0} = A_0(w) + zA_1(w)`, `F = E_{T_1}(w)`, so that the even and odd parts of `E_T` are `A_0F` and `A_1F`.
> **Lemma.** `A_0² − wA_1² = E_{Q_0²}(w)` is squarefree, hence **`A_0` and `A_1` are coprime**.
> **Theorem.** *Suppose `E_T ≡ Ξ \pmod{z^D}` with `\deg Ξ = d` — a head of degree `d` followed by vanishing records up to
> `D` — and **`u + d < D`**. Then `Ξ(z) = E_{Q_0}(z)·C(z²)` exactly; in particular `u ≤ d` and `u ≡ d \pmod 2`; and
> `E_{T_1} ≡ C \pmod{w^{⌈D/2⌉}}` with `\deg C = (d−u)/2`.* **The head factors through the unpaired part and the window
> descends with no loss: `(d, D) ↦ ((d−u)/2, ⌈D/2⌉)`.**

*Proof.* Split `Ξ = Ξ_0(w) + zΞ_1(w)`. Then `A_0F ≡ Ξ_0` and `A_1F ≡ Ξ_1` modulo `w^{⌊D/2⌋}`, so
`A_0Ξ_1 − A_1Ξ_0 ≡ 0`; its degree is at most `(u+d−1)/2 < ⌊D/2⌋`, so it vanishes identically; coprimality gives
`Ξ_0 = A_0C`, `Ξ_1 = A_1C`; and `A_0(0) = 1` is invertible, so `F ≡ C`. ∎ `[T]` Exhaustive at `n = 16`: `1976` windows,
`872` with `u + d < D`, **`0` violations**; the other `1104` are overfull.

**10.4 The window theorem by induction across octaves** † `[P]` `⟨0⟩`, *the only characteristic-`0` input being the
diameter lemma M1.* Iterate 10.3: `d_{s+1} = (d_s − q_s)/2`, `D_{s+1} = ⌈D_s/2⌉`. When `d_s = 0` the window is anchored,
`e_1(T_s) = e_1(Q_s) = 0` forces `Q_s = ∅` (M1), and the ruler of §8.3 finishes. Hence:
> *If `E_T ≡ Ξ \pmod{z^D}`, `\deg Ξ = d`, and **(U)** `q_s + d_s < D_s` at every octave until the head is exhausted, then
> `T = Δ ⊔ P` with `P` `μ_M`-periodic, `M = 2^{⌈\log_2D⌉}`, `\lvertΔ\rvert = d`, and `Ξ = E_Δ` — the head is the locator
> of the islands.*

Compared with the chain note's T1 (`a' > 2d`, via the `3`-twist and Kronecker): no ratio condition and no M3, at the
price of (U), which is a condition on the set and not on the window. Its contrapositive is the proved form of sparsity:
> **Interference needs an overfull octave.** *A window not explained by structure forces, at some octave `s`,
> `q_s ≥ D_s − d_s`: at least as many unpaired points as the descended window is long* — equivalently a defect mass
> `2^s(q_s + d_s) ≳ D` at that octave.

The `n = 8` accident is the boundary case (`u = 2`, `d = 1`, `D = 3`); the tower-filter orbits of lane entry A26 are
overfull at octave `0`. **What this does not give:** a *count* of overfull configurations, and anything for a general
line, whose windows are filtered (§8.6). **The prize is not proved.**

---

## 11. Overfull windows counted, and the trigonometry of the diagonal and the eigenvalues (ungated; † as in the header)

**11.1 The overfull census** `[T]` (exact; `experiments/ns1013_overfull_census.c`; sets containing the point `1`). Every
window (head `d`, then `Z = D−d−1 ≥ 1` vanishing records) is walked down the sharp descent of §10.3 until the head is
exhausted ("never overfull": §10.4 applies) or an octave `s` has `q_s + d_s ≥ D_s`.

| `n` | never overfull: structural / with interference | overfull first at octave `0`, `1`, `2`: structural / with interference |
|---|---|---|
| `8` | `13 / 0` | `6/4`, `8/0` |
| `16` | `367 / 0` | `356/748`, `413/40`, `52/0` |

 *(a)* **No never-overfull window contains an interference zero, and the theorem's conclusions (`u ≤ d`, parity) have `0`
violations** — the exhaustive form of §10.4. *(b)* **Every window with `Z ≥ 4` zeros at `n = 16` is never-overfull**; the
overfull ones have `Z ≤ 3` (`Z ≤ 1` at `n = 8`). That is forced, not observed: overfull at octave `s` means
`D_s − d_s ≤ q_s`, so **`Z ≲ 2^sq_s`** — *an accidental window of `Z` zeros needs an octave whose unpaired points have mass
about `Z`.* *(c)* Most interference sits exactly on the boundary `q_s + d_s = D_s` (margin `+0`: `728` of `1104` at
octave `0`). *(d)* Overfull is wider than interference: `821` overfull windows at `n = 16` are purely structural
(islands so numerous that `q_0 + d ≥ D`, e.g. `d ≥ M/2`); for those the chain note's T1 (`a' > 2d`) or a sharper
descent is still needed. `n = 32` is running.

**11.2 The diagonal** † `[P]` elementary. *Transform matrix:* `V[a,a] = ζ^{a²}`, a chirp, and for `4 \mid n`
> `Σ_a\cos\frac{2πa²}{n} = Σ_a\sin\frac{2πa²}{n} = \sqrt n` — the trace is `(1+i)\sqrt n` (unitary: `1+i`).

*Syndrome (Hankel) matrix* `H[i,j] = Σ_xc_xx^{i+j}`, window `L`: the diagonal is the fold, `H[i,i] = Σ_xc_xe^{2iiθ_x}`, and
> `\mathrm{tr}\,H = Σ_xc_x\,e^{i(L−1)θ_x}\,\frac{\sin Lθ_x}{\sin θ_x}` — **the Dirichlet kernel in the doubled angle**:

the diagonal sees the *folded* set through the kernel of the window.

**11.3 The eigenvalues** † `[P]` elementary. The Hermitian form of the syndrome matrix is the Toeplitz window
`G[i,j] = Σ_xc_xx^{i−j} = V^*DV`. Its non-zero eigenvalues are those of the `\lvert T\rvert×\lvert T\rvert` **Dirichlet-kernel
matrix**
> `K[x,y] = \sqrt{c_xc_y}\;e^{i(L−1)ψ/2}\,\frac{\sin(Lψ/2)}{\sin(ψ/2)}`, `ψ = θ_y − θ_x`,

with `\mathrm{tr}K = LΣc_x` and **`\mathrm{tr}K² = Σ_{x,y}c_xc_y\frac{\sin²(Lψ_{xy}/2)}{\sin²(ψ_{xy}/2)} = Σ_{\lvert m\rvert<L}(L−\lvert m\rvert)\lvert p_m\rvert²`**
— the Fejér kernel summed over pairs equals the windowed energy of the power sums (Parseval). The Hankel window's
singular values squared are the eigenvalues of `K\bar K`. `[X]` *(not, as first guessed, those of a sum-angle kernel).*
 **Flat spectrum `=` periodicity.** The kernel vanishes exactly when `ψ ∈ \frac{2π}{L}ℤ∖2πℤ`, so the `M` points of a
clique are an *orthogonal basis* of the window `L = M`: one clique gives `K = M·I`, and a union of `t'` cliques gives
`G = Mt'·I` — a single eigenvalue, a **plateau**.
> **Defects are the eigenvalues off the plateau.** *For `T =` (`t'` cliques) `+` islands `−` holes, the `M`-window has
> spectrum `Mt' +` (the eigenvalues of the **signed Dirichlet matrix of the defect**).* One island: one level at `+M`;
> one hole: one at `−M`; two islands at separation `ψ`: **`M ± \big\lvert\frac{\sin(Mψ/2)}{\sin(ψ/2)}\big\rvert`**;
> an island and a hole: `±\sqrt{M² − \lvert\sin(Mψ/2)/\sin(ψ/2)\rvert²}`.

So the splitting of two defect levels is the Dirichlet kernel of their separation, and it closes exactly when they lie
in cosets of the same clique class. The number of eigenvalues off the plateau is at most the number of defects — the
spectral form of "periodic up to `d` points". `[T]` all displayed values checked at `n = 32`, `M = 8`.
**The prize is not proved.**

---

## 12. The descent as a Padé statement, the tangent of a sum, and the window theorem extended past `a' > 2d` (ungated; † as in the header)

**12.1 The two quadratures are the tangent of a sum** † `[P]` elementary. For `A = E_{Q_0} = A_0(w) + zA_1(w)`,
> `zA_1/A_0 = −\tanh\Big(Σ_{x∈Q_0}\operatorname{artanh}(xz)\Big)`, and on the circle **`A(z)/A(−z) = (−i)^u∏_{x}\tan\frac{θ_x−φ}{2}`** (`z = e^{−iφ}`):

the ratio of a locator at a point and at its antipode is the product of the half-angle tangents, and the ratio of its odd
to its even part is the Cayley transform of that product — the tangent addition theorem, `\tan(Σφ_x) = (e_1 − e_3 + …)/(1 − e_2 + …)`.

**12.2 A window is a Padé pair** † `[P]` `⟨any⟩`, odd characteristic. With `τ_{Q_0} := A_1/A_0` (in lowest terms by §10.3's
lemma, of type `(⌊(u−1)/2⌋, ⌊u/2⌋)`), `F = E_{T_1}` and `h = ⌊D/2⌋`, a window `(d, D)` of `T` says exactly
> `Ξ_0 ≡ A_0F`, `Ξ_1 ≡ A_1F \pmod{w^h}` — so **`Ξ_1/Ξ_0` is a Padé approximant of `τ_{Q_0}` to order `h`**, of type `(⌊(d−1)/2⌋, ⌊d/2⌋)`.

`N := A_0Ξ_1 − A_1Ξ_0` has degree `≤ (u+d−1)/2` and is divisible by `w^h`. Hence the **dichotomy**, with no hypothesis:
> either `N = 0`, and then `Ξ = E_{Q_0}(z)·C(z²)`, `u ≤ d`, and the window descends exactly (§10.3);
> or `N ≠ 0`, and then **`u ≥ D − d`**: the unpaired part is at least as large as the window is long.

In the second case `N = w^hN'` with `\deg N' ≤` the overfull margin; on the boundary (margin `0`, where most interference
sits, §11.1(c)) `N` is a **monomial** — `Ξ_1/Ξ_0` and `τ_{Q_0}` are neighbouring convergents. And at the folded level the
window has not disappeared: `A_0F` and `A_1F` both have heads of degree `≤ d/2` followed by zeros up to `h` — **the folded
locator carries a window filtered by `A_0` and by `A_1` at once.** That is the tower-filter statement of lane entry A26
reached from the other side: *filter-free upstairs is filtered downstairs, the filters being the two quadratures of the
unpaired part*, and the accidental zeros are paid for by the filter's degree, `Z ≲ u` (§11.1(b); §246's minimal-filter
count).

**12.3 The window theorem, extended** † `[P]` `⟨0⟩` (inputs: §10.3, and the chain note's T1 as the terminal step).
Under an exact descent the window improves: `d_1 = (d−u)/2`, `a'_1 ≈ (a'+u)/2`, so
> **`a'_1/d_1 = (a'+u)/(d−u) ≥ a'/d`, strictly when `u > 0`** — *unpaired islands help*; if every island is unpaired the
> next octave is anchored.

*Theorem.* If (U) `q_s + d_s < D_s` holds at the octaves `s < σ` and at octave `σ` either `d_σ = 0` or `a'_σ > 2d_σ`,
then `T = Δ ⊔ P`, `P` `μ_M`-periodic, `\lvertΔ\rvert = d`. *(T1 or the ruler applies to `T_σ`, and §10.3 lifts the
decomposition back octave by octave.)* `[T]` Exhaustive at `n = 16` (sets containing the point `1`): **`218` windows are in
T1's regime at octave `0`; `149` more are reached only through the descent; all `367` are structured, no exception.** Of
the `1609` windows where the hypothesis fails, `363` are nevertheless structured (overfull by sheer number of islands).

**12.4 The residue, as one statement** `[C]` `⟨0⟩`. By 12.2 every exception to the structure theorem has, at some octave,
a pair-free part with `q_s ≥ D_s − d_s`. Since the odd power sums of a pair-free `Q` are the Galois conjugates of the one
algebraic integer `p_1(Q)` (chain note M3), the residue is a statement about one number:
> **(GDL) — generalised diameter lemma.** *For a pair-free `Q ⊂ μ_{2^m}` with `\lvert Q\rvert ≥ a'`, the conjugates
> `σ_j(p_1(Q))`, `j` odd `< d + a'`, are not the odd power sums of `d` numbers — outside an explicit list.*

For `d = 0` it is the diameter lemma M1; for `a' > 2d` it follows from T1; the tower-filter orbits and the perpendicular-chord
family are on the list. **What this still does not touch:** a count of the list, and the filtered windows of a general
line (§8.6). **The prize is not proved.**

---

## 13. The generalised diameter lemma: proved in a finiteness form, octave by octave (ungated; † as in the header)

**13.1 What (GDL) really is** † `[P]`. At one octave write `T = Q ⊎ π^{-1}(T_1)`, `u = \lvert Q\rvert`, window `(d, D)`,
`a' = D − d`, `h = ⌊D/2⌋`. The window is equivalent to `A(z)/A(−z) ≡ Ξ(z)/Ξ(−z) \pmod{z^D}` — *the odd part of the
logarithm* — i.e. the odd power sums agree:
> `s_j := p_{2j+1}(Q) = Σ_{i≤d}ξ_i^{2j+1}` for `0 ≤ j < h`, the `ξ_i` being the `d` head roots,

and **every `s_j` is a Galois conjugate of the single algebraic integer `α := p_1(Q)`**, `s_j = σ_{2j+1}(α)`. `[X]` *As
first stated (§12.4) the lemma was too strong:* with `h ≤ d` there are at least as many unknowns `ξ_i` as equations and
nothing is forced — and that is exactly where the accidents are: `[T]` at `n = 16` **every** overfull window has
`a'_s ≤ d_s + 1` at its first overfull octave. The content is the over-determined range **`a' ≥ d + 2`** (`h ≥ d+1`).

**13.2 The odd Newton relation** † `[P]`. The odd power sums `p_1, p_3, …, p_{2d−1}` of `d` numbers determine them up to
finitely many choices, so `p_{2d+1}` satisfies one weighted-homogeneous relation `R_d(p_1, p_3, …, p_{2d+1}) = 0`, of
weight `(d+1)(d+2)/2`:
> `R_1 = p_1³ − p_3`, `R_2 = p_1⁶ − 5p_1³p_3 + 9p_1p_5 − 5p_3²`,
> `R_3 = p_1^{10} − 15p_1⁷p_3 + 63p_1⁵p_5 − 225p_1³p_7 + 315p_1²p_3p_5 − 175p_1p_3³ + 225p_3p_7 − 189p_5²`

(computed by elimination; `R_2` checked by hand). *Lemma:* **the pure power `p_1^{(d+1)(d+2)/2}` occurs with non-zero
coefficient** — otherwise `d` numbers could have `p_3 = … = p_{2d+1} = 0 ≠ p_1`; but those `d` equations are a
Vandermonde system in the nodes `ξ_i²` with weights `ξ_i³`, which forces the multiset to be symmetric under `ξ ↦ −ξ`,
hence `p_1 = 0`.

**13.3 The theorem** † `[P]` `⟨0⟩`.
> **(GDL, finiteness form).** *For every `d` there is a constant `C_d`, independent of `n`, such that an overfull window
> with `a' ≥ d + 2` has `u ≤ C_d²`. `C_0 = 0`, `C_1 = 1`, `C_2² = 7`, `C_3² < 20`.* **Since overfull means `u ≥ a'`,
> there is no overfull window with `a' > \max(d+1, C_d²)`, and there the descent of §10.3 is exact.**

*Proof.* Apply to `R_d(s_0, …, s_d) = 0` the automorphism at which `\lvertα\rvert` is largest, `= m`. Every `s_j` is a
conjugate of `α`, so every `\lvert s_j\rvert ≤ m`; the pure power has `(d+1)(d+2)/2` factors and every other monomial has
at least two fewer (the relation is weighted-homogeneous and the other variables have weight `≥ 3`), so
`m^W ≤ Σ\lvert c_μ\rvert m^{\mathrm{len}(μ)}` bounds `m` by the largest positive root `C_d` of that polynomial. And the
**mass identity** `Σ_σ\lvertσα\rvert² = \tfrac n2·μ(α)` with `μ(α) = u` for a pair-free `Q` (its points are `±` distinct
basis elements) gives `u ≤ \max_σ\lvertσα\rvert² = m² ≤ C_d²`. ∎
 *The cases.* `d = 0`: `R_0` is `p_1 = 0`, so `m = 0` and `u = 0` — **the diameter lemma M1 is the case `d = 0` of this
argument.** `d = 1`: `σ_3(α) = α³` gives `m³ ≤ m`, `u ≤ 1`, while overfull needs `u ≥ a' ≥ 3`: **(GDL) holds outright
for heads of degree one.** `d = 2`: `m⁶ ≤ 5m⁴ + 14m²`, i.e. `m² ≤ 7`: an exception would need `4 ≤ a' ≤ u ≤ 7`.
`d = 3`: `5 ≤ a' ≤ u ≤ 19`. *For each `d` what is left is a bounded, conductor-free problem — a vanishing sum of
`2`-power roots of unity of bounded length — of the same kind as the `165` pairings were.* `[T]` None occurs at `n = 16`.

**13.4 The induction across octaves** † `[P]` `⟨0⟩`. Combine 13.3 with §10.3 and §12.3, octave by octave:
> *If along the descent `a'_s > \max(d_s + 1, C_{d_s}²)` until the head is exhausted (or until `a'_s > 2d_s`, where the
> chain note's T1 takes over), then `T = Δ ⊔ P`.* **No hypothesis on the set remains** — (U) of §10.4 has been replaced
> by a condition on the window alone.

The argument is Kronecker's in quantitative form: Galois conjugation plus a size bound, with the mass identity doing
what "all conjugates of absolute value `≤ 1`" does in Kronecker's theorem. It therefore does **not** transfer to
`𝔽_r` (no size, no conjugates — §1.6), and for large `d` its threshold `C_d²` is worse than T1's `2d`; what it adds is
the octave-local form, the unconditional cases `d ≤ 1`, and the reduction of each fixed `d` to a bounded problem.
**Open:** the bounded cases `d ≥ 2`; the free zone `a' ≤ d + 1`, where the accidents live and must be *counted*;
filtered windows (§8.6). **The prize is not proved.**

---

## 14. (GDL) as a gcd with the prime, and the window as the walls of a box (ungated; † as in the header)

**14.1 The gcd** † `[P]`. Put `α_Q(x) := Σ_{t∈Q}x^t`. Galois conjugation is substitution, `σ_g(α) = α_Q(x^g)`, so the
obstruction of §13 is one polynomial,
> **`ρ_Q(x) := R_d\big(α_Q(x), α_Q(x³), …, α_Q(x^{2d+1})\big) \bmod Φ_n(x)`, `Φ_n = x^{n/2}+1`.**

*Characteristic `0`:* `Φ_n` is irreducible, so `\gcd(ρ_Q, Φ_n)` is `1` or `Φ_n` — all or nothing — and (GDL) for `Q` is
**`\gcd(ρ_Q, Φ_n) = 1`**. *Over `𝔽_r`:* `Φ_n` splits into the `n/2` factors `x − g^a`, and
> **`\gcd(\barρ_Q, \barΦ_n) = ∏_{a\,:\,𝔓_a ∣ ρ_Q}(x − g^a)`** — the accident set of `Q` is a set of *momenta*.

Over `𝔽_r` the odd power sums `s_j` are the residues of the **one** number `α` at the **different** primes
`𝔓_a, 𝔓_{3a}, …, 𝔓_{(2d+1)a}`: all conjugates are visible in one field, which is where accidents come from (§1.6).

**14.2 What is proved about it** † `[P]` `⟨r⟩`. *(i) Density.* If `ρ_Q ≠ 0` then `r^{\deg\gcd} ∣ N(ρ_Q)` and
`\lvert N(ρ_Q)\rvert ≤ B^{n/2}`, `B = B_d(u) := Σ_μ\lvert c_μ\rvert u^{\mathrm{len}(μ)}` (e.g. `B_1 = u³+u`), so
**`\deg\gcd ≤ \tfrac n2·\log B/\log r`.** *(ii) Equidistribution.* `σ_a` permutes the pair-free `u`-sets and carries
`𝔓_a` to `𝔓_1`, so the number of `Q` accidental at the embedding `a` does not depend on `a`; hence **the fraction of
pair-free `u`-sets that are accidental at the prize's own embedding is at most `\log B_d(u)/\log r`.** (A density, far
from a census bound.) *(iii) An exact case.* For `d = 1`, `u = 3`: `α³ − σ_3α = 3(x+y)(y+z)(z+x)`, and `x+y` is a unit
times a power of `1−ζ` for non-antipodal polygon points; so `ρ_Q` is a unit outside `\{2, 3\}` and **there is no
accident at any prime `p ∤ 6`, the prize prime included.** *(iv)* `[T]` `d = 1`, `n = 16`, accidents summed over the
eight primes above `p`:

| `p` | `17` | `97` | `113` | `193` | `241` | `257` | `337` | `353` | `577` | `1153` | `65537` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `u=3` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `u=4` | 256 | 128 | 0 | 128 | 128 | 0 | 0 | 0 | 0 | 0 | 0 |
| `u=5` | 1024 | 256 | 128 | 0 | 128 | 0 | 0 | 0 | 128 | 0 | 0 |
| `u=6` | 768 | 0 | 128 | 0 | 0 | 128 | 0 | 0 | 0 | 0 | 0 |

— multiples of `128 = 16` rotations `× 8` primes, a finite set of primes, none from `1153` on: the switch-off of §253
item 4 once more, now for (GDL).

**14.3 The box** † `[P]` elementary, `[D]` reading. Three boundary conditions, three polynomials: **periodic**,
`x^n − 1`, the polygon; **antiperiodic**, `x^{n/2}+1 = Φ_n`, the field — the gcd of 14.1 is taken with this one;
**Dirichlet**, the box. A particle hopping between walls `M` apart has levels `2\cos(kπ/M)`, `0 < k < M`: **the mirror
quotient of the `2M`-gon with its two real points `±1` removed — the walls are the two ramification points of the
mirror.** Its characteristic polynomial is `U_{M−1}(λ/2) = \sin Mθ/\sin θ`: the Dirichlet kernel, the clique with one
hole (§9.3). And
> **`U_{M−1}(c) = 2c·U_{M/2−1}(T_2(c))`** — *halving the box is the Chebyshev fold*; the factor `2c = (1+z²)/z` is the
> zero mode, the rung `Φ_4`; iterating gives the Riesz product `∏_s2\cos2^sθ`, the hole's tail (§8.2).

*The window as walls.* `E_T(z) = \det(1 − zX_T)` and `e_j = \mathrm{tr}\,Λ^jX_T` are `j`-fermion amplitudes. A structured
`T` is a box of `M − 1` levels with **`d` occupied** (the islands, the head `Ξ = E_Δ`) and **`M − 1 − d` empty** up to
the wall — the gap law is a filling. The descent `(d, D) ↦ ((d−u)/2, ⌈D/2⌉)` halves the box, unpaired islands leaving
it at each step; and halving a box multiplies its levels by `4` — the `4` of `x ↦ 4x(1−x)`. In this language §13 says:
*a box holding `d` particles cannot imitate more than `C_d²` unpaired ones across a window wider than `d + 1`*, and 14.1
says *which momenta of the antiperiodic ring see an imitation modulo `r`.* **The prize is not proved.**

---

## 15. The momenta: one inductive trigonometric formula (ungated; `[P]` `⟨any⟩` elementary, verified at `n = 64`)

The momenta of `T` are its power sums `p_j(T) = Σ_xe^{ijθ_x}`, the Fourier amplitudes of the point measure. A full fibre
of `z ↦ z^{2^s}` has `Σx^j = 2^sy^{j/2^s}` if `2^s ∣ j` and `0` otherwise, so with the octave decomposition of §8.1:
> **`p_j(T) = p_j(Q_0) + 2·[2 ∣ j]·p_{j/2}(T_1)`**, and unfolded, **`p_j(T) = Σ_{s ≤ v_2(j)}2^s\,p_{j/2^s}(Q_s)`**.

*The momentum `j` sees exactly the octaves `s ≤ v_2(j)`*: odd momenta see only the unpaired part; `j ≡ 2 \pmod 4` sees
octaves `0, 1`; a multiple of `M` sees everything up to the horizon. The generating function is the superpotential of
§9.3, `W_S(φ) := \tfrac12Σ_{x∈S}\cot\frac{φ−θ_x}{2}`, and the same statement reads
> **`W_T(φ) = W_{Q_0}(φ) + 2W_{T_1}(2φ) = Σ_s2^sW_{Q_s}(2^sφ)`**,

which rests on a single identity — the logarithmic derivative of the double-angle formula,
> **`2\cot2θ = \cot θ − \tan θ = \cot θ + \cot(θ + \tfrac π2)`**, iterated: `M\cot Mθ = Σ_{k<M}\cot(θ + \tfrac{kπ}{M})`.

So a clique has `p_j = M·[M ∣ j]` (the comb, chain note M2), and a structured set has
`p_j(T) = M[M ∣ j]\,p_{j/M}(Y) + p_j(\text{islands}) − p_j(\text{holes})`: **momenta see defects additively, records see
them multiplicatively** — which is why the comb is exact Fourier inversion while the records needed the descent of
§10–§13. In momentum space a window `(d, D)` is `p_j(T) = p_j(Ξ)` for `j < D` (Newton), and the formula splits it by
`v_2(j)`: the odd `j` give (GDL)'s system for `Q_0` alone (§13.1), the `j ≡ 2 \pmod 4` bring in `Q_1`, and so on up the
octaves. **The prize is not proved.**

---

## 16. The `±` principle, and what it buys: the mixed descent for islands **and** holes (ungated; † as in the header)

**16.1 The principle** `[D]`. *Every mechanism of the image is one half of a pair, and the pair multiplies or adds to
something one octave away:*

| `+` | `−` | together |
|---|---|---|
| chord `1−z` | antipodal chord `1+z` | the fold `1−z²` |
| point `z` | antipode `−z` | a folded point; **unpaired `=` defect** |
| `\cos` (even part `A_0`) | `\sin` (odd part `A_1`) | coprime; ratio `=` tangent of a sum (§12.1) |
| square | root | fold `\mid` sheet |
| sum `c_x + c_{−x}` | difference `c_x − c_{−x}` | even `\mid` odd checkerboard (§1.5); degree `\mid` excess (§8.4) |
| island `(+1)` | hole `(−1)` | levels `+M \mid −M` off the plateau (§11.3) |
| records `e_j` (multiplicative) | momenta `p_j` (additive) | Newton: `\exp \mid \log` |
| `e_j` | `e_{k−j}` | the mirror law |
| `T` | complement `T^c` | `P_TP_{T^c} =` a pure tone; `e_j(T^c) = ±h_j(T)`; rate `½` is the self-dual point |
| periodic `x^{n/2}−1` | antiperiodic `x^{n/2}+1 = Φ_n` | the polygon `x^n − 1` |
| archimedean size | `2`-adic valuation | the product formula — *balanced exactly on `\{2\}`-units* |

Read as a diagnostic: **structure is pairing within an octave; an accident is a `+` that finds its `−` one octave away**
(`xy − u² = 0`: a product at octave `0` against a point at octave `1`); the diameter lemma says a `+` with no `−` cannot
vanish; and **over `𝔽_r` a record is safe at every odd prime exactly when it factors into chords**, each chord being a
`\{2\}`-unit — §14.2(iii)'s `3(x+y)(y+z)(z+x)` is the model case, and the accidents of §14.2(iv) are the `ρ_Q` that do not
factor.

**16.2 The mixed sharp descent** † `[P]` `⟨any⟩`, odd characteristic — *the chain note's Theorem B ("attempted, not
proved": islands in the numerator, holes in the denominator), one octave of it.* Let `T = Q_0 ⊎ π^{-1}(T_1)`, `u = \lvert Q_0\rvert`,
`A = E_{Q_0}`, `F = E_{T_1}`.
> **Theorem.** *Suppose `E_T ≡ P/Q \pmod{z^D}` with `\deg P = d_+`, `\deg Q = d_−`, `Q(0) = 1`, and
> **`u + d_+ + d_− < D`**. Then **`P(z)·Q(−z) = E_{Q_0}(z)·C'(z²)`** exactly: the unpaired points are islands or
> **antipodes of holes**. And the folded set has the window `N_Q(w)·E_{T_1}(w) ≡ C'(w) \pmod{w^{⌈D/2⌉}}`, with
> `N_Q(w) = Q(z)Q(−z)`: `(d_+, d_−, D) ↦ \big((d_+ + d_− − u)/2,\; d_−,\; ⌈D/2⌉\big)` — **islands halve, holes persist.***

*Proof.* `A(z)Q(z)F(z²) ≡ P(z)`; the same with `z ↦ −z`; cross-multiplying and cancelling the unit `F`,
`A(z)Q(z)P(−z) ≡ A(−z)Q(−z)P(z) \pmod{z^D}`, and both sides have degree `< D`, so they are equal. `A(z)` and `A(−z)` are
coprime **because `Q_0` is pair-free**, hence `A(z) ∣ P(z)Q(−z)`; the quotient `C''` satisfies `C''(z) = C''(−z)` by the
symmetry of the identity. Multiplying the window by `Q(−z)` and cancelling `A` gives the folded window. ∎ With `Q = 1`
this is §10.3, by a shorter proof (coprimality of `A(z)`, `A(−z)` instead of `A_0`, `A_1`). `[T]` Checked at `n = 64`,
`M = 16`: three cliques, two holes, four islands (one antipodal pair): unpaired part `=` the two single islands `+` the
antipodes of the two holes; `E_{Q_0} ∣ P(z)Q(−z)` with even quotient; folded window with `\deg C' = 1`, `\deg N_Q = 2`.
 *Why holes persist:* a clique with a hole folds to a clique with a hole — the tail `(1,1,…,1)` of §8.2 — so the
hypothesis `u + d_+ + d_− < D` eventually fails at the octave where the halved window meets the hole count; the overfull
alternative is again `u ≥ D − d_+ − d_−`. **Open as before:** the overfull case, its count, and filtered windows of a
general line. **The prize is not proved.**

---

## 17. The diagonal, `δ`, and the window: one right triangle (ungated; `[P]` elementary **given** the conjectured `a^*`)

`δ` is the fraction of the polygon occupied by the error set, `δ = t/n`, and the certificate window is the rung,
`a/n`; by definition **`δ + a/n = 1 − ρ`**. As arcs of the circle these two are complementary inside the arc `1−ρ`, and
their chords — the *diagonals* `c_δ = 2\sin πδ`, `c_w = 2\sin\frac{πa}{n}` — obey the addition formula
`\sin π(1−ρ) = \sin πδ\cos\frac{πa}{n} + \cos πδ\sin\frac{πa}{n}`. **At rate `½` the capacity arc is the half-circle, its
chord is the diameter, and the triangle is Thales':**
> **`c_δ² + c_w² = 4`** — *the diagonal of the error arc and the diagonal of the window arc are the two legs on the
> diameter*; in the probability coordinate of §1, `x = \sin²\frac{πa}{n}` and `1 − x = \sin²πδ`.

So `δ` is the diameter `1−ρ = ½` **shortened by the window** (§234 already calls the diameter the irreducible cost). With
the staircase's value `a^* = M_h + 1` (conjectural: it is what the chain would prove),
> **`a^*/n = 1/n' + 1/n`, `δ^* = (1−ρ) − 1/n' − 1/n`:** the shortfall is **one step of the horizon polygon plus one step of
> the fine polygon** — the hole period plus the hole.

The window arc is one side of the `n'`-gon (plus one fine step), so folding it `\log_2n'` times wraps it once round the
circle: `2^sa^*/n = 2^s/n' + 2^s/n`, reaching the half-circle — *the diameter* — at `s = \log_2n' − 1` and the full
circle at `s = \log_2n'`, with remainder `1/M_h`. And the horizon itself is set by the budget: at rate `ρ` the census is
`≈ 2^{n'H(ρ)}`, so **`n'` is the largest power of two with `\log_2\binom{n'−1}{k'−2} ≤ \log_2B`** — the horizon polygon
has about as many sides as the budget has bits (divided by `H(ρ)`), and the diagonal deficit from the diameter is
`2 − c_δ ≈ (π/n')²`.
 *The matrix diagonal says the same thing one octave up.* The diagonal of the syndrome window is the fold (§11.2):
`\mathrm{tr}\,H = Σc_xe^{i(L−1)θ}\sin Lθ/\sin θ`, a Dirichlet kernel in the **doubled** angle, which at `L = M_h` vanishes
on `μ_{2M_h}∖\{±1\}` — the island period `M_i = 2M_h` of the chain note's "two periods".

**Instantiation.** `δ^* = 0.4921865…`, `a^*/n = 1/128 + 2^{-20}`; `c_δ = 1.9993976`, `c_w = 0.0490883` (the side of the
`128`-gon is `0.0490825`), `c_δ² + c_w² = 4`; `x = 6.02·10^{-4}`; the window arc reaches the half-circle after `6` folds
and closes after `7`. **The prize is not proved** — in particular `a^* = 8193` is the conjectured value.

---

## 18. The geometric `δ^*`: the half that can be proved, proved — and exactly what the other half is (ungated)

`δ^* = (1−ρ) − a^*/n`, `a^* = \min\{a :` every line has at most `B` bad parameters at rung `a\}`. The geometric value of
§17, `δ^* = (1−ρ) − 1/n' − 1/n`, is **two inequalities**. One of them, up to the last `1/n`, has a complete proof in the
image; it is given here self-contained. *(It re-derives the chain note's M5 and T2; the counting step for distinctness is
elementary and may be banked — not checked.)*

**18.1 Theorem U (the upper bound)** `[P]` `⟨any⟩`. *Let `M` be a power of two, `m = n/M`, `κ = N/M`, `q = \lvert F\rvert`,
and `C := \binom{m−1}{κ+1}`. Then some line has at least `\tfrac12\min(C, q/4)` bad parameters at **every** rung
`a ≤ 2M − 1`. Hence if `\tfrac12\min(C, q/4) > B` then `a^* ≥ 2M`, i.e.* **`δ^* ≤ (1−ρ) − 2M/n`.**

*Proof.* **Pull back along the fold `w = z^M`.** Fix a clique `π^{-1}(y_0)`, a set `Z` of `s ≤ M−1` of its points, and the
carrier `c = ∏_{x∈Z}(X−x)`. For functions `U, W` on the folded polygon `μ_m` put `u = c(X)U(X^M)`, `w = c(X)W(X^M)`. For a
set `J'` of `κ+1` labels, `y_0 ∉ J'`, let `γ_{J'} := −U[J']/W[J']`, the ratio of `κ`-th divided differences. Then
`(U + γ_{J'}W)[J'] = 0`, so some `A` of degree `< κ` interpolates `U + γ_{J'}W` on `J'`; `P := c(X)A(X^M)` has degree
`≤ (M−1) + M(κ−1) < N`, a codeword; and `u + γ_{J'}w − P = c(X)·(U + γ_{J'}W − A)(X^M)` vanishes on the `κ+1` **whole
cliques** over `J'` and on the **holes** `Z`: agreement `M(κ+1) + s = N + (M+s)`. The pair is not jointly close on that
set unless `U[J'] = W[J'] = 0`. So `γ_{J'}` is bad at the rung `a = M + s`, for every `s ≤ M−1`.
 **Distinctness, by counting.** For `J ≠ J'` the divided-difference functionals are linearly independent (each has full
support on its own set), so `U[J]W[J'] − U[J']W[J]` is a non-zero quadratic form in `(U, W)` and vanishes for at most a
fraction `2/q` of the pairs (Schwartz–Zippel). Restrict to any `C_0 := \min(C, q/4)` of the sets `J'`: the expected number
of colliding pairs is `≤ C_0²/q ≤ C_0/4`, and of vanishing `W[J']` at most `C_0/q`; so for some `(U, W)` at least
`C_0/2` of the `γ_{J'}` are defined and distinct. ∎

**18.2 What it gives** `[P]`. The census `\binom{m−1}{κ+1}` is the number of ways of choosing the whole cliques; the
theorem says: **fold until the quotient polygon is so small that its clique choices no longer exceed the budget — every
rung below twice that clique size is unsafe.** In the image: *the error diagonal cannot exceed the diameter shortened by
one side of the horizon polygon,*
> **`δ^* ≤ (1−ρ) − 1/n'`, `c_{δ^*} ≤ 2\cos(π/n')`** at rate `½`, `n' = n/2M` for the largest `M` with `\tfrac12\min(C,q/4) > B`.

*Instantiation:* `M = 4096` has `\log_2C = 250.65 > \log_2(2B) = 127.86`, `M = 8192` has `123.13`: so `a^* ≥ 8192` and
**`δ^* ≤ ½ − 1/128 = 0.4921875`.** `[T]` Toy consistency: at `(16, 8)`, `M = 2`, the theorem's census is `\binom75 = 21`
at the rung with one hole — the exact harness's generic line (`ns1011`, T1).

**18.3 What is *not* proved — the rest of `δ^*`.**
 *(a) The hole, `−1/n`.* Whether `a^* = 2M` or `2M + 1`: at the rung `a = 2M` no carrier exists (`\deg c < M`), and the
attack is the ternary family of diameters of the `(n/M)`-gon, `≈ 3^{n/2M}/(n/M)` values, more than `B`; they are distinct
in characteristic `0` (the diameter lemma) and **distinct modulo `r` iff (★′)** — a finite lattice computation, not
finished.
 *(b) The lower bound, `δ^* ≥ (1−ρ) − 1/n' − 1/n`* — **this is the prize.** It says that at the rung `2M+1` **no line
whatever** has more than `B` bad parameters. Theorem U's construction gives `≤ \frac{n'}{k'−1}C_1` there, under budget
(§3 (I2)); what is missing is that nothing else does better: domination by comb lines (H2), the count of twists and
interference (H1′ — §10–§16 prove structure only for filter-free windows and leave the free zone uncounted), and (K).
**So the geometric `δ^*` is proved as an upper bound with an error of one fine step, and open as a lower bound. The prize
is not proved.**

---

## 19. The lower bound by induction across octaves: the inequality that *is* proved, and the terms that are not (ungated)

**The lower bound is the prize and is not proved here.** What an induction across octaves does prove is an inequality
that isolates it, and one clarification: **layer one needs no domination hypothesis.**

**19.1 Fold the agreement set, not the error set.** A parameter `γ` is bad at rung `a` for a line `ℓ = (u, w)` if
`u + γw` agrees with a codeword on some `S`, `\lvert S\rvert = N + a`, on which `u, w` do not jointly agree. Take the
octave decomposition (§8.1) of `S`. Folding once turns `RS[μ_n, N]` into the `2`-interleaved `RS[μ_{n/2}, N/2]`
(`f = f_0(X²) + Xf_1(X²)`), a label `y` agrees fully iff both `±\sqrt y ∈ S`, and so a certificate with `v_0` unpaired
points is a certificate one octave down at rung `(a − v_0)/2`. After `σ = \log_2M` folds (`M = M_h`, `n' = n/M`,
`k' = N/M`) the rung has become `\big(a − Σ_{s<σ}2^sv_s\big)/M`: **at `a = M + 1` it is still `≥ 1` only if the low
octaves of `S` hold exactly one point** — `S = (k'+1` whole cliques`) ⊎ \{x_0\}`, the *near-periodic* certificates (in the
error set this is a clique with a hole, the tail `(1,…,1)` of §8.2). Every other certificate has at most `k'` whole
cliques, hence at least `M + 1` points outside them: it is **overfull at the horizon** in the sense of §10–§13.

**19.2 Theorem L (the octave inequality)** `[P]` `⟨any⟩`. *For every line `ℓ`, at the rung `a = M + 1`,*
> **`\#\mathrm{Bad}(ℓ) ≤ \binom{n'}{k'+1} + D(ℓ) + Σ_{s<σ}X_s(ℓ)`**, where

*`D(ℓ)` counts the bad `γ` having a near-periodic certificate on whose whole cliques `u` and `w` are **both** codewords
(the correlated block), and `X_s(ℓ)` counts the bad `γ` with no near-periodic certificate whose best certificate first
becomes overfull at octave `s` (twists at `s = σ − 1`, interference below).*
*Proof.* Let `J'` be `k'+1` labels. "`u + γw` is a codeword on `π^{-1}(J')`" is a linear condition on `γ` — `M(k'+1) > N`
points, so restriction is injective on the code — hence it holds for no `γ`, for exactly one, or for all (and then both
`u, w` are codewords there). So the `γ` with a near-periodic certificate outside the correlated block number at most the
number of label sets. Everything else is `D` or some `X_s` by 19.1. ∎
 **Consequence — layer one for every line.** The bound `\binom{n'}{k'+1} = \frac{n'}{k'+1}\binom{n'−1}{k'}` holds for an
**arbitrary** line, comb or not: *comb-line domination (H2 of §4) is not needed for layer one*; it is needed only inside
`X_s`. Theorem U (§18) shows this term is attained up to the carrier's hole, so layer one is settled exactly.

**19.3 The conditional lower bound.** `[P]` as an implication: *if `D(ℓ) + Σ_sX_s(ℓ) ≤ B − \binom{n'}{k'+1}` for every
line, then `a^* ≤ M_h + 1` and `δ^* ≥ (1−ρ) − 1/n' − 1/n`.* Instantiation: `\binom{128}{65} = 2.03\,C_1`, `B = 13.28\,C_1`,
so the room is **`11.24\,C_1`** for `D + ΣX_s`. `[T]` The exact toy (`ns1011`) has total `26` and `46` against
`\binom85 = 56` at `(16,8,3)` and `(32,16,5)`.

**19.4 Where the induction stops, octave by octave.** The terms are exactly what §8–§16 isolated:
 *`X_{σ−1}` (twists)* — a pair-free part one octave below the horizon; measured at `0.24`–`0.25\,C_1` on the families
tested (§5), no bound proved.
 *`X_s`, `s < σ − 1` (interference)* — by §10.3, §12.2 and §16.2 a **filter-free** window cannot be overfull unless the
unpaired part is at least as large as the window, and by §13 not at all above `C_d²`; but a general line's window is
**filtered by its envelope** (§8.6), the minimal-filter lemma (§246) supplies zeros for free, and none of those theorems
applies. *This is the inductive step that is missing: a descent theorem for filtered windows, or a count in its place.*
 *`D` (the correlated block)* — bounded by (number of codeword pairs jointly agreeing with `ℓ` on `k'+1` whole cliques)
`× (n − N − M)`; each pair contributes the trivial `γ = −e_u(x_0)/e_w(x_0)`; no bound on the number of pairs is proved
beyond the number of label sets.
 *And over `𝔽_r`* every characteristic-`0` input of §10–§13 must be replaced through (K).
**The prize is not proved.**

---

## 20. The FRI and AIR polynomials in the image, and what `δ^*` means for them (ungated; standard facts `[S]`, readings `[D]`)

**AIR.** A computation trace of length `N` is interpolated on the trace domain `μ_N` by polynomials of degree `< N`; a
transition constraint `C(f(x), f(gx)) = 0` on `μ_N` holds iff the **quotient** `C(f(x), f(gx))/(x^N − 1)` is a polynomial.
In the image the vanishing polynomial is Viète's product of all the rungs, `x^N − 1 = (x−1)∏_{s<\log_2N}(1 + x^{2^s})`
(§8.2), and `μ_N ⊂ μ_n` is the polygon of squares — at rate `½`, one fold down. The DEEP quotient `(f(x) − f(z))/(x − z)`
weights the word by `1/(x − z)`, a Möbius/Cauchy weight with an off-polygon node — the "line-chosen weights" of §250.
Everything is evaluated on the larger domain `μ_n`, `n = N/ρ`, and FRI proves those words `δ`-close to `RS[μ_n, N]`.

**FRI.** One round writes `f(x) = f_0(x²) + xf_1(x²)`, `f_0 = \frac{f(x)+f(−x)}2`, `f_1 = \frac{f(x)−f(−x)}{2x}` — the
butterfly of §1, the two quadratures — and sends the verifier's random `α` to the **fold** `f_0 + αf_1` on `μ_{n/2}`.
*That is a line `u + γw` in the folded code with `γ = α`*; batching many columns by a random combination is a line (or a
curve) too. A cheating prover succeeds in a round exactly when `α` is a **bad parameter** of the line `(f_0, f_1)`: the
fold is `δ`-close although `f` is not. So the per-round soundness error is `ε_{\rm mca}(δ) = \max_ℓ\#\mathrm{Bad}_δ(ℓ)/\lvert F\rvert`,
and **`δ^*` is the largest `δ` at which one round has error `≤ 2^{-128}`** — the quantity of §17–§19. *The induction
across octaves is FRI's own recursion.*

**What `δ^*` buys.** Each query catches a `δ`-far word with probability about `δ`, i.e. `−\log_2(1−δ)` bits:

| `δ` | bits per query | queries for `128` bits |
|---|---|---|
| unique decoding, `(1−ρ)/2 = 0.25` | `0.415` | `309` |
| Johnson, `1−\sqrt ρ = 0.293` (proved regime, BCIKS) | `0.500` | `256` |
| **`δ^* = ½ − 1/128 − 2^{-20}` (conjectured)** | `0.978` | **`131`** |
| capacity, `1−ρ = ½` | `1` | `128` |

*Parametrically* (§17): `δ^* = (1−ρ) − 1/n' − 1/n` with `n'` the largest power of two whose census fits the budget,
`n' ≈ \log_2(ε\lvert F\rvert)/H(ρ)`: **capacity minus about (entropy `÷` budget bits)**. Along the rounds `n_j = n/2^j` the
horizon `n'` does not move (same field, same `ε`), so `δ^*_j = (1−ρ) − 1/n' − 1/n_j` decreases only through the fine step —

---

## 20. The FRI/AIR dictionary: a fold round *is* a line, and what `δ^*` buys (ungated; `[P]` elementary, protocol reading `[D]`)

**20.1 The FRI polynomial.** FRI tests that `f : μ_n → F` has degree `< N`. One round writes `f(x) = f_e(x²) + x\,f_o(x²)` —
the two quadratures of §9.1 — and the verifier's challenge `α` forms
> **`f'(y) = f_e(y) + α\,f_o(y)` on `μ_{n/2}`: one line `u + γw` with `(u, w, γ) = (f_e, f_o, α)`** in the `2`-interleaved
> code of §19.1.

*So a fold round is the butterfly with a random mixing angle in place of `±1`, and its bad challenges are the bad
parameters of a line.* For an error `e = f − P`: at a label `y = x²` the folded error vanishes iff
`α = −x\,\frac{e(x)+e(−x)}{e(x)−e(−x)}`; **an unpaired error (`e(−x) = 0`) is cancelled exactly by `α = −x`**, a paired one
by a value the adversary chooses. Batching several functions is the same statement for the line through them; mutual
correlated agreement is precisely the soundness of these two steps, which is why `δ^*` is the protocol's parameter.

**20.2 The AIR polynomial.** The trace columns are interpolated on a subgroup `H = μ_T` and extended to `μ_n`
(`ρ = T/n`); the constraints become one quotient `q = ΣβjC_j(t(x), t(gx), …)/Z_H(x)` with **`Z_H = x^T − 1` — the locator of
a clique** (§8.2: all rungs at once); DEEP divides by `x − z` and `x − gz` at an out-of-domain point: **two nodes whose
ratio `g` is a root of unity** — in the language of §14/§16, a multiplicatively dependent node pair. `[D]` The words
that are worst for `δ^*` (§18: `c(X)U(X^M)`, agreeing with codewords on whole cosets) are exactly what a cheating trace
that fails a *periodic* constraint produces.

**20.3 What `δ^*` buys.** With `ℓ` queries FRI's query error is `(1−δ)^ℓ`, so for `2^{-128}` at `ρ = ½`:

| proximity parameter | `δ` | queries |
|---|---|---|
| unique decoding `(1−ρ)/2` | `0.2500` | `309` |
| Johnson `1−\sqrtρ` | `0.2929` | `256` |
| **conjectured `δ^*`** | **`0.4922`** | **`131`** |
| capacity `1−ρ` | `0.5000` | `128` |

`δ^* = (1−ρ) − 1/n' − 1/n` (§17) says **FRI is sound almost up to capacity, short by one step of the polygon on which the
security bits run out**: `n' ≈ \log_2(ε\lvert F\rvert)/H(ρ)` — the late rounds, on a domain of about `128` points, where the
`2^{123}` choices of whole cosets meet a budget of `2^{126.9}`. The proved half (§18) is the *attack*: at any `δ` above
`(1−ρ) − 1/n'` a word of the form `c(X)U(X^{4096})` has more than `ε\lvert F\rvert` bad challenges. The unproved half is
the soundness claim itself. **The prize is not proved.**

---

## 21. The three error terms: measured exactly at toy size, reduced octave by octave, and **not counted** (ungated)

**The terms `D`, `X_{σ−1}` (twists) and `X_s` (interference) of Theorem L are not bounded here.** This section records
what an induction across octaves does to each, the exact toy values, and why a naive octave-by-octave count *cannot*
close.

**21.1 Exact toy decomposition** `[T]` (`ns1011` engine; every bad parameter classified by its certificates; the
correlated block tested exactly in `ℤ[ζ]`).

| `(n,N,a)`, `\binom{n'}{k'+1} = 56` | line | bad | layer 1 | `D` | twists | interference |
|---|---|---|---|---|---|---|
| `(16,8,3)` | carrier, `ρ=1` | 21 | 21 | 0 | 0 | 0 |
| | twist-rich | 26 | 16 | 0 | **10** | 0 |
| `(32,16,5)` | carrier, `ρ = 1, 2, 3` (random envelopes) | 20, 36, 44 | 20, 36, 44 | 0 | 0 | 0 |
| | twist-rich (lift) | 26 | 16 | 0 | **10** | 0 |
| both | two-term `(e_0, e_j)` | 0 | 0 | 0 | 0 | 0 |

On every line tested **`D = 0` and the interference term is `0`; only the twist term is ever non-zero**, and it is
unchanged by the lift (§8.5). Few lines, two sizes: evidence about which term matters, nothing more.

**21.2 `D`, reduced to a list size at the horizon** `[P]`. A codeword pair `(P_u, P_w)` agreeing jointly with `(u, w)` on
`k'+1` whole cliques contributes exactly the parameters `−e_u(x)/e_w(x)`, `x` outside its agreement set, so
> **`D ≤ (N − M)·L`**, `L` the number of such pairs — a list size of the `2M`-interleaved `RS[μ_{n'}, k']` at agreement `k'+1`.

Two list members share at most `k'−1` labels, so their label sets form a packing: **`L ≤ \binom{n'}{k'}/(k'+1)`**.
*Instantiation:* that is `2^{118.2}`, while the budget needs `L ≤ B/(N−M) = 2^{107.9}` — **the packing bound misses by
`10.3` bits.** Words with `L ≈ \binom{63}{32} ≈ 2^{60}` exist (`U = Y^{k'+1} + cY^{k'}`, the label sets `\{y_0\} ⊎` `32`
antipodal pairs, by the diameter lemma); nothing between `2^{60}` and `2^{118}` is proved. *`D` is a list-decoding
statement about the `128`-gon, one octave-tower further down.*

**21.3 The twists are the same problem one octave down — at an unsafe rung** `[P]` reduction, `[D]` conclusion. Fold
`σ − 1` times instead of `σ`: a certificate becomes `2(k'+1)` whole labels of the `2n'`-gon plus the extra point; layer
one is the case where those labels are `k'+1` antipodal pairs, a **twist** is any other case. So `X_{σ−1}` is a
*rung-two* problem on the `2n'`-gon with the hole attached. The union bound over label sets is `\binom{2n'}{2k'+2}`
(`2^{250.6}` at the prize) — useless — and, more to the point, **rung two on the `2n'`-gon is legitimately unsafe**: by
monotonicity `X_{σ−1}(ℓ) ≤ \#\mathrm{Bad}_{2M}(ℓ)` for `M = M_h/2`, and the chain note's ternary family has
`≈ 3^{n'}/2n' = 2^{194.9}` bad parameters there.
> **Consequence.** *No argument that counts octave by octave can prove the lower bound: the level below the horizon
> exceeds the budget by itself. The entire saving — some `68` bits at the prize — must come from the **one extra point**
> (the hole) that a rung-`(2M+1)` certificate carries beyond a rung-`2M` one.* The induction has to carry the hole.

For the contracted two-term line this is exactly what Theorem A of the chain note does (`⟨0⟩`): the hole forces
`L_{j−M} = 0`, the window becomes anchored, and no twist survives — `X = 0`, matching the table. For a line with a genuine
envelope the hole gives one linear relation per residue class and nothing vanishes termwise (chain note §4); the
structure theory that would bound the twists is its T3(e) (rich pencils: at most `14` classes), which is `⟨0⟩` and whose
constant is Step B.

**21.4 Interference.** Each further octave down doubles the polygon and worsens every union bound; the only proved
control is for filter-free windows (§10–§16). `[T]` It is `0` on every line of 21.1 and absent from all of lane entry
C23's families; it may well be negligible, but that is an observation.

**21.5 Where this leaves the lower bound.** Proved: layer one, for every line (`2.03\,C_1`). Reduced: `D` to a horizon
list size within `10.3` bits of the trivial packing bound; twists to a rung-two problem with a hole. Measured: twists
`≈ 0.25\,C_1`, the other two `0`. **Not proved: any bound on `D`, on the twists, or on interference for a general line.
The prize is not proved.**

---

## 22. Corrections and additions from the algebra lane (entry A27): the envelope is transparent to the folds, and the twists are a **mirror** family (ungated; checked against the exact harness)

**22.1 `[X]` A sentence of §21.3 is wrong.** *"The hole forces `L_{j−M} = 0`, the window becomes anchored"* misreads
Theorem A: there the anchoring comes from the block `t < j < N` alone and the hole conditions then hold automatically —
**the hole is idle in the one case the programme has proved.** What anchors is "two terms and no monomial shift". §21.3's
*Consequence* (no octave-by-octave count can close, because rung `2M` is unsafe) stands; "the induction has to carry
the hole" does not follow from it and is withdrawn as stated.

**22.2 The transparent-filter descent** `[P]` `⟨any⟩`, odd characteristic (A27.1; the proof is §10.3's with
`F := E_{T_1}·B_1`, which only ever needed `F` to be a unit series in `w`).
> *Let `B = B_1(z²)` be any series in `z²`. If `E_T·B ≡ Ξ \pmod{z^D}`, `\deg Ξ = d`, `u + d < D`, then `Ξ = E_{Q_0}·C(z²)`
> exactly and `E_{T_1}·B_1 ≡ C \pmod{w^{⌈D/2⌉}}`.* **A filter in `z^M` is transparent to every fold below the horizon.**

`[X]` *This corrects a caveat repeated in §10–§21 — "a general line's windows are filtered, so the descent does not
apply".* For a **comb line** the envelope `E_γ(z^M)` is even at every octave below the horizon, so the whole sub-horizon
problem is the filter-free one (§10–§13, §16) at window length `a+1`; the filter arrives, with its full degree, only on
the `n'`-gon. The caveat is true of non-comb lines and of the horizon, not of the octaves below it. `[T]` checked on an
example with an even filter of degree `2`.
 *(A27.2)* For carrier `z^{e_0}Λ_D`, `\lvert D\rvert = s`, envelope of degree `δ` in `w`, rung `a = M+s`: either (U) holds and
`T = (κM` slack points`) ⊎ π^{-1}(Y)` with `Y` a horizon certificate of layer `1+κ`; or some octave is overfull with
`2^jq_j ≥ a+1`. *The hole raises the overfull threshold by `s`, pins `Y ∋ π(D)` in layer one (a factor `≈ k'/n'`), and
anchors nothing.*

**22.3 The twists are reflections** `[P]` lemma, `[T]` census (A27.3; verified here against `ns1011`). If the envelope is
`κ`-self-reciprocal and `T` is stable under a reflection `x ↦ c/x`, `c^M = κ`, without fixed points, then
`Λ_T·E(z^M)` is (anti)palindromic; when the sign is `−1` the centred window loses its middle condition and the remaining
ones are mirror images in pairs. For the twist-rich toy line (`S_γ = (1−z)E_γ(z²)`, `E_γ` `ζ²`-self-reciprocal for every
`γ`): **every one of the ten twist certificates contains the mirror image `9` of the hole `0`, and `T ⊎ \{0\}` is stable
under `t ↦ 9 − t`; conversely all `\binom72 = 21` mirror-symmetric sets are certificates** — three conditions become one.
They split `21 = 6 + 3 + 2 + 10` (layer two with slack; layer two with a mirror label pair; two coincidences in `γ`; the
twists), i.e. `\#\text{twists} = \binom{n'−2}{k'−2} − \binom{n'/2−1}{k'/2−1} − κ(n',k')`, `κ(8,4) = 2` `[T]`, unexplained.
 So the dihedral dichotomy of lane entry A25 governs the certificates too: **rotations give layer one, reflections give
the twists.** `[D]` At the prize a lifted mirror line would contribute `≈ \binom{126}{62} = 0.51\,C_1` twists — inside
Theorem L's room of `11.24\,C_1` — *one family on one kind of line, not a bound on the twist term.* `[C]` (A27.4): every
overfull certificate of a comb line is stable under a reflection shared with its envelope; one twist on a non-reciprocal
envelope would refute it (the random-envelope rows of §21.1 show none).

**22.4 What is still missing for comb lines** is now two counts: overfull certificates at window length `a+1`
(§10–§13's residue), and a census of the dihedral symmetries a line can share with its certificates. Non-comb lines,
`D` (§21.2) and (K) are untouched. **The prize is not proved.**

---

## 23. The dihedral symmetries, counted by induction across octaves — and the conditional bound they give (ungated; † as in the header)

**23.1 Symmetries descend** † `[P]` `⟨any⟩`, verified exhaustively at `n = 16`. The dihedral group of `μ_n` is the rotations
`x ↦ ζ^tx` and the reflections `s_c : x ↦ c/x`, `c = ζ^j`. `s_c` has two fixed points (`±\sqrt c`) if `j` is even and none if
`j` is odd. Both commute with the antipode, so they act on the octave decomposition:
> **`T` is `s_c`-stable `⟺` its unpaired part `Q_0` is `s_c`-stable and its folded part `T_1` is `s_{c²}`-stable**, and
> `s_{c²}` on `μ_{n/2}` has the same index `j`, hence **the same type**. A rotation `ζ^t` folds to `ζ^{2t}`; `T` is stable
> under a rotation of order `M` iff its profile vanishes below octave `\log_2M`.

**23.2 The counts** † `[P]`. Stable `t`-sets: for a rotation of order `M`, `\binom{n/M}{t/M}`; for a fixed-point-free
reflection, **`\binom{n/2}{t/2}`**, generating function `(1+x²)^{n/2}`; for a reflection with fixed points,
**`(1+x)²(1+x²)^{n/2−1}`** — the two fixed points are free, and the label `−c` admits only "absent" or "full". *Octave by
octave* (fixed-point-free type): the labels of `μ_{n/2}` fall into `n/4` orbits, each **absent**, **both half** (two lifts),
or **in `T_1`**, so the number of stable sets with profile `(q_0, q_1, …)` is
> `R_m(q_0, q_1, …) = \binom{n/4 − \lvert T_1\rvert/2}{q_0/2}\,2^{q_0/2}\;R_{m−1}(q_1, q_2, …)`, `\lvert T_1\rvert = Σ_{s≥1}2^{s−1}q_s`

(`[T]`: summed over profiles of weight `6` at `n = 16` it returns `\binom83 = 56`). *The sheet choice appears as the factor
`2^{q_0/2}`: a mirror pair of unpaired points can be lifted in two ways.*

**23.3 The mirror twists of a line** † `[P]` union bound. Fold to the `2n'`-gon (§21.3). A certificate stable under a
reflection shared with the envelope is `2(k'+1)` whole labels forming `k'+1` mirror pairs, plus the hole, whose mirror
image is an error point (§22.3); so the label set avoids the hole's orbit, and
> **mirror certificates per (reflection, hole) `≤ \binom{n'−1}{k'+1} = \binom{n'−1}{k'−2} = C_1`** at rate `½`

(toy: `\binom75 = 21`, exactly lane entry A27's mirror family). Each gives at most one parameter, by the linear argument
of Theorem L. A `κ`-self-reciprocal envelope shares at most two reflections of the `2n'`-gon (`c^{M/2} = ±\sqrtκ`; in the
toy only the sign `ε = −1` occurs), and an envelope self-reciprocal for two values of `κ` is invariant under a rotation,
i.e. is a comb line one level up.

**23.4 The conditional bound** `[D]`. *If* (i) every twist certificate of a comb line is stable under a reflection it
shares with its envelope (lane entry A27.4, `[C]`), (ii) mirror certificates are lifts from the `2n'`-gon (`[P]` one way,
`[T]` the other), and (iii) interference and the correlated block are negligible (measured `0`, §21.1) — *then for a comb
line with a primitive envelope*
> `\#\mathrm{Bad} ≤ \binom{n'}{k'+1} + 2C_1 = 4.03\,C_1`, against a budget of `13.28\,C_1`.

`[D]` The chain note's known extremal line, the `π`-pencil, has `3.97\,C_1`: the conditional bound is essentially
attained, which is some evidence that rotations plus reflections are the whole story for comb lines. **What this does not
cover:** hypotheses (i)–(iii) themselves; non-comb lines; hub lines with several functionals; `D` (§21.2); and (K).
**The prize is not proved.**

---

## 24. The fold as an isogeny with torsion: two functors, and the sense in which lines become curves (ungated; † as in the header)

**24.1 Two ways to fold** † `[P]`. The fold is the isogeny `[2] : 𝔾_m → 𝔾_m`, `z ↦ z² = w`, with kernel the torsion `μ_2`;
on exponents it is the index-two sublattice `2ℤ ⊂ ℤ`, whose two cosets are the quadratures. A polynomial in `z` can be
pushed down in two ways:

| | restriction of scalars `\mathrm{Res}` | norm `\mathrm{Nm}` |
|---|---|---|
| formula | `Λ ↦ (Λ_0, Λ_1)`, `Λ = Λ_0(w) + zΛ_1(w)` | `Λ ↦ Λ(z)Λ(−z)` |
| linear? | yes — **a line stays a line** | quadratic — **a line becomes a conic**, degree `2^s` after `s` folds |
| rank | doubles (`2^s`-interleaved code) | stays `1` |
| conserved | the McMillan degree (§8.4) | the point set: `\mathrm{Nm}\,Λ_T = Λ_{T²}` |
| fibre | none (it is an isomorphism) | the sheet group `(ℤ/2)^{\lvert T²\rvert}` — *the torsion* |
| used in | §3, §10–§19, FRI (§20) | §1 (the chord identity), §247's norm equation |

`[T]` `\mathrm{Nm}(Λ_0 + γΛ_1) = \mathrm{Nm}Λ_0 + γB + γ²\mathrm{Nm}Λ_1`, and degree `8` in `γ` after three folds.

**24.2 The norm cannot carry the certificate conditions** † `[P]`. Multiplying `S_γΛ_T ≡ Ω \pmod{z^D}` by its image under
`z ↦ −z` gives `\mathrm{Nm}(S_γ)·Λ_{T²} ≡ \mathrm{Nm}(Ω) \pmod{w^{D/2}}` — a key equation on a **conic** of syndromes — but
`\deg_wΛ_{T²} = t` while the modulus has halved, so its window `[t, D/2)` is **empty whenever `a ≤ N/2`** (at the prize
`t = 516095 ≥ 262144`). *The norm keeps the points and loses the equations* — the "keeps position, loses precision" of lane
entry A25.1, as a degree count. So the induction on **conditions** must run through `\mathrm{Res}`, where lines stay
lines; the curve picture is about **locators**, not syndromes.

**24.3 Where curves do the work: torsion points on a curve** `[D]`, inputs banked `⟨0⟩`. Under `\mathrm{Nm}` a pencil of
locators becomes a rational curve of degree `2^s`, and a certificate is a **split member** of it: a point of the curve
all of whose roots are torsion of order `n`. That is Manin–Mumford for a curve in a torus: *finitely many torsion points
unless the curve is a torsion coset* — and **a torsion coset of locators is a family of cliques.** The chain note's T3(e)
is this dichotomy with constants: *a rational family of degree `g` has fewer than `14g²` split members or is a family of
cliques*; all but `13·P(Σ)` split members of a flat carry a movable clique. **At `g = M_h` that is `14M_h² = 2^{29.8}`,
negligible against a budget of `2^{126.9}`** — which is why, in characteristic `0`, everything outside the clique families
(and their reflections, §22–§23) is expected to be an error term `E_F`, not a main term.
 What is missing is the reduction, not the bound: that the non-clique certificates of a **general** line lie on boundedly
many rational curves of bounded degree (the chain note's "(S1): every pencil's pierced family lies in `≤ 14` classes").

**24.4 Over `𝔽_r` "torsion" means "small order"** `[D]`. Every point of `𝔽_r^×` is torsion (§1.6), so Manin–Mumford is
empty; the meaningful statement is about points of a curve in the **small** subgroup `μ_n²`, `n ≪ r^{3/4}`, where
Stepanov-type bounds give `O(g·n^{2/3})` (`[S]`: Garcia–Voloch, Heath-Brown–Konyagin, Corvaja–Zannier; the corpus has
Stepanov material in `notes/targetE_stepanov_average_orbit.md`, not re-read). At `n = 2^{20}`, `g = M_h`: about `2^{26}`
— again negligible, *if* the same reduction to curves were available. **The prize is not proved.**

---

## 25. "Boundedly many rational curves": **false as posed** — the curves are lines, every certificate has its own, and what is bounded is the number of certificates *per* line (ungated; † as in the header)

**25.1 The certificate scroll** † `[P]` `⟨any⟩`. For a line `ℓ = (u, w)` put `A_uV := (φ_u(X^jV))_{j<a}`, `A_wV` likewise, linear
in the locator `V`. `T` is a certificate for `γ` iff `(A_u + γA_w)V_T = 0`; the union of the kernels `L_γ` is a cone, with
vertex `K_0 = \ker A_u ∩ \ker A_w` (the jointly consistent, i.e. correlated, part), over the Segre scroll
`ℙ¹_γ × ℙ^{a−1}` (chain note T3, picture).
> **Lemma.** *Let `V_i ∈ L_{γ_i}`, `γ_1 ≠ γ_2`, and `V(γ) = V_1 + (γ−γ_1)Δ`, `Δ = (V_2−V_1)/(γ_2−γ_1)`. Then
> `(A_u + γA_w)V(γ) = (γ−γ_1)(γ−γ_2)\,A_wΔ`. So the line through two certificates lies in the scroll iff
> **`A_wV_1 = A_wV_2`**.*

*Proof.* `(A_u+γ_2A_w)Δ = −A_wV_1` from the two kernel conditions; substitute. ∎ Hence **every certificate lies on exactly
one directrix line of the scroll (modulo the vertex), a rational curve of degree one, labelled by its `w`-record vector
`W(T) := A_wV_T ∈ F^a`; two certificates share a line iff `W(T) = W(T')`.**

**25.2 The statement asked for is false** `[T]` (exact, `ns1011` engine, `(n,N,a) = (16,8,3)`).

| line | bad | certificates | directrix lines carrying one | parameters per line |
|---|---|---|---|---|
| generic carrier | 21 | 21 | **21** | one each |
| twist-rich | 26 | 138 | **95** | `72` lines with one, `3` with two, `20` with three |

Already the **clique** certificates of a generic carrier line sit on as many lines as there are certificates; and each of
the ten twist certificates is alone on its line. *There is no bounded family of curves containing the certificates — not
for the non-clique ones and not for the clique ones either.*

**25.3 What is bounded, and by what** `[P]` as a reduction, input banked `⟨0⟩`. A directrix line is a pencil of locators
`P + γQ`; `k` certificates on it are `k` split members, i.e. the rational function `−P/Q` has `k` fibres lying wholly in
the polygon. The chain note's T3(e) bounds that: **`k ≤ 14` unless the pencil is a clique pencil `B_0(X)(X^M − cλ)`.** So
> `\#\mathrm{Bad}(ℓ) ≤ 14·\#\{`non-clique directrix lines carrying a certificate`\} + \#\{`parameters on clique pencils`\}`,

the second term being layer one and its reflections (§19, §23). **The open quantity is therefore a count of *lines*, i.e.
of distinct `w`-record vectors `W(T)` realised by non-clique certificates** — the same `E_F` as before, in the scroll's
coordinates. Nothing here bounds it; the torsion-points bound of §24.3 applies *within* one curve and says nothing about
how many curves there are. **The prize is not proved.**

---

## 26. Insights after the candidate refutation (2026-09-21): what I got wrong, what the image predicted, and what is now the question (ungated; `[D]` throughout unless tagged)

*Written after lane entries G28 and G29 (`notes/lanes/LANE_G_GEOMETRY.md`; commits `8b748c88`, `68e13bcd`, by a parallel
session). **I have not verified G28's item 8 nor re-derived G29**; they are cited, not endorsed. The standby lanes spawned
in this session no longer exist.*

**26.1 `[X]` Three statements of mine that do not stand.**
 *(i)* "Twists `≈ 0.25\,C_1`, stable in `n'`" (§5, §19.4, §21.5): that number is the **net excess** `(\#\mathrm{Bad} − C_1)/C_1`.
From the same exact tables the twist term is `10/21 = 0.476\,C_1` at `n' = 8` and `4241/5005 = 0.847\,C_1` at `n' = 16`,
while layer one of the same line *falls*, `0.762 → 0.406`. **Two sizes showed a plateau because a rising curve crossed a
falling one.** *Rule adopted: nothing is called stable on two sizes, and a sum is never reported as one of its terms.*
 *(ii)* §23.4's conditional bound `4.03\,C_1` assumed one mirror certificate family of size `≤ C_1` per reflection. G28's
family is larger than that union bound allows for — it uses **transversal** mirror pairs of *half*-labels, a third way to
half-use a mirror class — so §23.3's count (`k'+1` mirror pairs of **whole** labels) is a count of the wrong objects.
The agreement with the chain note's `3.97\,C_1` was a coincidence of two undercounts.
 *(iii)* §21.3's "the induction must carry the hole" (already withdrawn in §22.1) is replaced by G28–G29's answer: **the
induction carries the pointwise stabiliser of the line.**

**26.2 The `±` principle predicted the shape of G29's correction.** §16.1 said: a `+` with its `−` is structure, a `+`
without one is a defect. G29's refinement is that statement one level up, for symmetries instead of points: a symmetry
of the line that acts on the pencil by **`γ ↦ −γ`** pairs the bad parameters and *divides* the census — it is harmless;
a symmetry acting by a **scalar** (both generators in the same eigenspace) leaves every `γ` fixed and *manufactures*
certificates — it is the danger. *Unpaired points are the defects of a set; unpaired (scalar-acting) symmetries are the
defects of a line.* The three regimes — trivial, reflection, rotation — are the three kinds of element of the dihedral
group, and G29 reports that an eigenspace count forces exactly these and no fourth.

**26.3 Rate `½` is the self-dual point — and that is where the danger is.** This document met rate `½` three times as
the place where things become beautiful: the two `t`'s agree only there (§246 item 0); the complement duality
`P_TP_{T^c} =` a pure tone is symmetric only there (§16.1); the error chord and the window chord are Thales legs only
there (§17). G29 reports the fourth: **the reflection stratum is over budget at rate `½` and only there**, because both
generating functions, `(1+3t+t²)^h` and `(1+2t+t²)^h`, are palindromic and at rate `½` both saddles sit at `t = 1`, where
the per-class ratio `5/4` is maximal. *The self-duality that makes the picture symmetric is the symmetry the adversary
uses.* At rates `¼, ⅛, 1/16` the same stratum fits the budget (G29's table, conditional on keys `≈` values).

**26.4 What changes in this document if G28 item 8 stands** `[C]`. Theorem U (§18) and Theorem L (§19) are unaffected —
they are inequalities, and both were re-checked by Lane G. What fails is the *hypothesis* of §19.3: the twist term
`X_{σ−1}` alone would exceed the room `11.24\,C_1`. Then:
 – the horizon is no longer set by the clique census `≈ 2^{n'}` but by the **mirror census** `≈ 5^{n'/2} = 2^{1.161\,n'}`:
 the rule "about as many sides as the budget has bits" (§17) becomes "`1.161\,n' ≲ \log_2B`", i.e. `n' ≤ 109`, so **`n' = 64`**;
 – §17's triangle survives with the window arc one side of the **`64`-gon**: `δ^* ≤ ½ − 1/64`, and the error chord is
 `2\cos(π/64)`-short of the diameter instead of `2\cos(π/128)`;
 – §20.3's query count moves from `131` to `134` — the practical loss is small; the mathematical one is that Step B is
 false as an `O(1)·C_1` statement and (★)/(F)'s "pair-free twist of bounded size" is false.

**26.5 Keys are not values — the one thing that decides it.** G28 proves the family and counts **keys**; a refutation
needs that many distinct **parameters**. This session's exact run (`ns1011` engine, `q = 1179649`) is a warning in the
scroll's coordinates (§25): at `(32,16,5)`, `n' = 8`, the twist-rich line's `18{,}746` certificates lie on `15{,}599`
directrix lines, `15{,}560` of them non-clique, **and carry `16` parameters**. At `n' = 8` keys exceed values by three
orders of magnitude. G28's mechanism for distinctness at larger `n'` is that a twist parameter is a monomial over a
signed linear form in the real cyclotomic units `\lvert s_c\rvert`, which are multiplicatively independent; that
controls the monomial part and says nothing yet about the linear-form denominators, and nothing modulo `r`.
> **The decisive computation, not run by anyone:** count the distinct `γ` of G28's explicit family at `(64, 32, 3)`
> (`n' = 32`, `≈ 10^9` keys); prediction `≈ 2.6\,C_1 ≈ 7·10^8`. *If it holds, `a^* = 8193` is refuted at rate `½`; if the
> values collapse as they do at `n' = 8`, G28 item 8 falls and §19.3 stands as the target.*

**26.6 What survives either verdict.** The dictionary of §1 and §9–§17; the octave decomposition and the three defect
profiles (§8); the descent theorems and the Padé dichotomy for filter-free windows, transparent to comb envelopes (§10,
§12, §16, §22.2); the finiteness form of the generalised diameter lemma (§13); the gcd formulation and its density bound
(§14); Theorem U, Theorem L and the scroll lemma (§18, §19, §25). **What never survived a second look was any statement
of the form "and nothing else happens"** — (Inv), (WE), (PA1), the `0.25`, the `4.03`. *In this problem the structured
families are found by looking for a symmetry; the open question is always whether the list of symmetries is complete,
and eps_mca being a maximum over lines, a measure-zero stratum is as dangerous as a generic one.*

**The prize is not proved; as of this section the conjectured value `a^* = M_h + 1` is in doubt at rate `½`.**

---

## 27. The induction, continued with G28 accepted: the corrected target, the census as a sum over the stabiliser, and the one obstruction that remains (2026-09-21; ungated; `[C]` where it rests on G28)

*G28 (the reflection stratum is over budget at rate `½`, `n' = 128`) and G29 (the pointwise-stabiliser trichotomy) are
taken as established here, at the user's instruction; the distinctness "keys `≈` values" is taken with them. This section
is the safety-side induction rebuilt on that basis.*

**27.1 The target moves down one octave** `[C]` (given G28) `[T]` (the numbers). The staircase's level `L1(M)` is not the
clique census `\binom{n'−1}{k'−2}` but is dominated by the **reflection census** `≈ \tfrac14[t^{m'}](1+3t+t²)^{n'/2}`. At rate `½`:
> `n' = 128`: reflection stratum `2^{142.91} > B = 2^{126.857}` — **rung `8193` is unsafe**; `n' = 64`: `2^{69.08} < B` — safe.

So the largest clique size whose *reflection* census exceeds the budget is `M = 8192`, hence `a^* ≥ 2·8192 = 16384`, and the
next candidate is the `n' = 64` octave at `a = M+1 = 16385`. **The corrected answer point:**
> **`a^* = 16385`, `t^* = 507903`, `δ^* = ½ − 1/64 − 2^{-20} = 0.4843740…`** — one menu row below the conjecture (§26.4).

`[D]` In the image (§17): the window arc is now one side of the **`64`-gon**, the error chord is `2\cos(π/64)`-short of the
diameter, and FRI needs `134` queries at rate `½` in place of `131` (§20.3). The `±`/self-duality reading of §26.3 stands:
the adversary's stratum is the reflection, and it bites at rate `½` because that is the self-dual point.

**27.2 The inductive identity — Theorem S, restated** `[C]` (G29). The certificate system of a line has generic rank `3`
(§25's scroll); a family of certificates is a rank drop to `1`, and each drop is forced by one element of the pointwise
stabiliser `\mathrm{Stab}_{\rm pt}(ℓ)` (the dihedral `g` fixing the pencil up to a scalar). Hence
> **`\#\mathrm{Bad}(ℓ) = Σ_{g ∈ \mathrm{Stab}_{\rm pt}(ℓ)} N_g(ℓ)`,** `N_1` `=` layer one (the antipodal rotation every pencil
> carries), `N_{\rm refl}` `=` the mirror family, `N_{\rm rot}` `=` the comb — **and there is no fourth term**, because a
> symmetry contributes iff it has a `≥2`-dimensional eigenspace on `F[Y]_{≤m'}`, which forces reflection or `\mathrm{ord} ≤ (m'+1)/2` (the comb).

*The set-stabiliser modulo the point-stabiliser acts by `γ ↦ −γ` and halves each `N_g` — it is safety, not danger (§26.2).*

**27.3 The descent of the pair `(ℓ, \mathrm{Stab}_{\rm pt})`** `[P]` (Lemma D, G29, re-checked here on the numbers).
`p : D_{n'} ↠ D_{n'/2}` has kernel the antipodal rotation — *exactly what the fold kills* — and preserves reflection type
(`s_c` is vertex-type iff `c` is a square, a property inherited one octave down). So **`\mathrm{Stab}_{\rm pt}(ℓ_1) ⊇
p(\mathrm{Stab}_{\rm pt}(ℓ))`**: symmetry descends, and the `π`-pencil is edge-type at every octave (no mirror pair
degenerates to an antipodal pair prematurely). This is the fold test the family owed, and it passes.
> **Corollary (the safety side, regimes (b) and (c)).** A line whose horizon stabiliser is a reflection has its census
> counted by G28 (`2^{69} < B` at `n' = 64`); one whose horizon stabiliser is a rotation is a comb and is counted by
> Theorem L (`≤ 2.03\,C_1`). *Both regimes are under budget at the corrected octave.*

**27.4 The one obstruction — `\mathrm{Stab}_{\rm pt}` can GROW, and `ε_{\rm mca}` is a max** `[C]`, the crux. Descent gives
`⊇`, not `=`: a line **generic at `n'`** can acquire a reflection at `n'/2` (each `\bar g` has two lifts `g, ζg`, and `ℓ`
may be symmetric for neither while `ℓ_1` is symmetric for `\bar g`). For the *safety* induction this is not a loss — more
symmetry means a more structured, countable census — **except that the count must be uniform over the `≈ \binom{2n'}{2m'}`
lines folding to a given horizon line, and `ε_{\rm mca}` is a maximum, so a measure-zero acquired-symmetry stratum is as
dangerous as a generic one.** Concretely the remaining statement is regime (a):
> **(Gen) `[C]`.** *A line whose horizon stabiliser is trivial has `\#\mathrm{Bad} = O(1)·C_1`* — first moment
> `O(\binom{2n'}{2m'}/q²)` (a twist needs two independent coincidences), *provided no such line acquires a scalar-acting
> symmetry at a lower octave.* The proviso is not a measure statement; it needs the **classification** that the only
> scalar-acting symmetries are the reflection and the comb (G29's eigenspace count gives this at a *fixed* octave; carrying
> it through the tower for a line that is generic above and symmetric below is what is open).

**27.5 Ledger, at the corrected target.** *Proved, unconditional:* Theorem U (attack: `a^* ≥ 2M` once the reflection
census exceeds `B`, `⟨any⟩`); Theorem L (layer one `≤ 2.03\,C_1`, every line, `⟨any⟩`); the descent of symmetry (Lemma D,
`⟨any⟩`). *Established given G28+G29 and keys `≈` values:* the answer point `a^* = 16385`; regimes (b), (c) under budget.
*Open, and now isolated to three items:* **(Gen)** — the generic regime uniform over the tower; the **correlated block `D`**
(§21.2, a horizon list size, `10.3` bits from the trivial bound); and **(K)** — every `⟨0⟩` input transferred to `𝔽_r`
(§14, §24.4). *The induction closes iff these three do.* **The prize is not proved; the working target is now
`δ^* = ½ − 1/64 − 2^{-20}`.**

---

## 28. (Gen) advanced: classify by the *terminal* stabiliser — reflections descend cleanly, so a horizon-trivial line has no acquired symmetry, and (Gen) reduces to the horizon-trivial census (2026-09-21; ungated; `[P]`/`[T]` as marked)

*Continuing §27.4. The obstruction was: a line generic where it is counted may acquire a reflection lower down, and
`ε_{\rm mca}` is a max, so measure cannot dismiss it. The fix is a framing plus one clean descent fact.*

**28.1 Reflections descend cleanly; rotations do not fold as elements** `[T]` (exhaustive, `n = 16`, `65535` sets, set-level
proxy for the pencil stabiliser). Under `p : D_{n'} → D_{n'/2}` with `S ↦ S_1` (pairs, halved):
> `p(\mathrm{Stab}_{\rm refl}(S)) ⊆ \mathrm{Stab}_{\rm refl}(S_1)` with **`0` failures**; the naive image of the *rotation*
> part fails `254` times — because an odd rotation has no coherent fold (only the antipodal `r_{n/2}`, the fold's kernel,
> and the even rotations descend). *Reflection type is preserved (§23); rotation-symmetry is the comb and is carried
> instead by the transparent-filter descent (§22.2). The `254` are not counterexamples to anything used below.*

**28.2 The terminal stabiliser is well-defined and maximal for reflections** `[P]`. Fold to the horizon,
`ℓ → ℓ_1 → ⋯ → ℓ_σ` (`σ = \log_2M_h`). By 28.1, if `ℓ` has a reflection `g` then `p^σ(g)` is a reflection of `ℓ_σ` (the
clean map iterates), so
> **`ℓ_σ` reflection-free `⟹` `ℓ_s` reflection-free for every `s ≤ σ`** — a horizon-trivial line carries *no* reflection at
> any octave. **The acquired-symmetry problem of §27.4 does not arise when lines are classified by their `ℓ_σ` stabiliser**,
> because the horizon is the terminal (most-folded, largest-stabiliser) level and there is nothing below it to acquire.

*This is the right partition of all lines:* regime (b) `=` `ℓ_σ` has a reflection (the mirror stratum, counted by G28,
`2^{69} < B` at `n' = 64`); regime (c) `=` `ℓ_σ` is a comb (Theorem L, `≤ 2.03\,C_1`); regime (a) `=` `ℓ_σ` trivial. The
partition is by a property of the *horizon* line, so it is stable under the whole tower — the census of `ℓ` at rung `M_h+1`
is the census of `ℓ_σ` at the horizon rung (§19.1), and `ℓ_σ`'s type is the classifying datum.

**28.3 What (Gen) has become** `[C]`, the honest core. For a line with **trivial horizon stabiliser**, bound the census of
`ℓ_σ` at the horizon rung `a_σ ∈ \{2,3\}` (the fold of `M_h+1`). By §19.1 its certificates are the non-near-periodic ones,
i.e. **the overfull horizon configurations of §13** — and (GDL) in finiteness form (§13.3) says an overfull window with
`a'_σ ≥ d_σ+2` has `≤ C_{d_σ}²` unpaired points, `⟨0⟩`. So:
> **(Gen) reduces to: a horizon-trivial line has `O(1)` overfull certificates per label set, i.e. `\#\mathrm{Bad} = O(1)·C_1`.**

*The first moment supports it* (`\binom{2n'}{2m'}/q² = 2^{124.3}/2^{509.7} ≈ 0` at `n' = 64`, `[D]` heuristic), and *there is
now no hidden symmetry to spoil it* (28.2). What is not proved is the second-moment control — that overfull certificates on
a trivial-stabiliser line do not conspire at one `γ` without a symmetry forcing them to — which is the scroll's
"`W(T) = W(T')` only by coincidence" for a generic line (§25). *This is the genuine residue of the safety side, and it is
smaller than "(Gen)" was: no measure-zero adversarial stratum survives 28.2.*

**28.4 Ledger.** *New `[P]`:* reflections descend cleanly (28.1, `[T]` at `n=16`); horizon-trivial `⟹` reflection-free
throughout (28.2). *Reduced:* (Gen) to the horizon-trivial second-moment count (28.3), no longer threatened by acquired
symmetry. *Still open:* that count; the correlated block `D` (§21.2); (K) (§14, §24.4). **The induction now closes iff the
horizon-trivial census, `D`, and (K) do.** The working target is `δ^* = ½ − 1/64 − 2^{-20}`; **the prize is not proved.**

---

## 29. The coarser horizon closes `D` and (K): accepting G28 makes the safety side *easier*, and only one residue remains (2026-09-21; ungated; `[C]` on G28, `[T]`/`[P]` as marked)

*The candidate refutation moved the horizon from `n' = 128` to `n' = 64` (§27.1). Everything the safety side must count now
lives on the `64`-gon. Two of the three residues of §28.4 were `10.3` bits short / conditional at `n' = 128`; at `n' = 64`
they fit with `> 50` bits to spare. This is the payoff of the move, and it is counter-intuitive: **a bigger `δ^*`-deficit
buys a coarser census.***

**29.1 The correlated block `D` closes** `[T]`/`[P]`. By §21.2, `D ≤ (N−M)·L` with `L ≤ \binom{n'}{k'}/(k'+1)` the horizon
list size (packing: two list members share `≤ k'−1` labels).
> `n' = 128`: `L ≤ 2^{118.1}`, needed `≤ 2^{107.9}` — **short by `10.3` bits**. `n' = 64`: `L ≤ 2^{55.6}`, needed `≤ 2^{107.9}` —
> **`52.3` bits to spare**; `D ≤ 2^{74.6} ≪ B = 2^{126.857}`.

The crude packing bound, which failed at the conjectured horizon, is comfortable at the true one: **`D` is a main-term-free
error term once the reflection stratum has forced the octave down.** `⟨0⟩` for the list size; the `𝔽_r` version is 29.2.

**29.2 (K) covers the conditions the safety side uses** `[T]`. The gate floor is `r^{4/n'}`:
> `n' = 128`: `r^{4/128} = 2^{7.96}` (mass `< 256` transfers). `n' = 64`: `r^{4/64} = 2^{15.93}` (**mass `< 62{,}370` transfers**).

Every vanishing condition the corrected safety side needs has mass far below `62{,}370`: the mirror-family concurrences are
twelve-term, mass `≤ 144` (§253 item 3); the horizon-trivial obstructions are (GDL) at head degree `d ≤ 3` (the horizon rung
is `a_σ ∈ \{2,3\}`), mass `≤ C_d² ≤ 20` (§13.3); the correlated block's members are codewords, mass `O(k')`. **All clear the
`n' = 64` gate by more than `8` bits.** So (K) — "reduction adds no locus" — holds for the conditions in play, unconditionally
at the coarser conductor, where at `n' = 128` it was conditional on the ungated descent (§253). *The switch-off threshold of
§14/§253 works in our favour: coarser horizon, higher floor, everything transfers.*

**29.3 The single residue** `[C]`. With `D` and (K) closed at `n' = 64`, and regimes (b), (c) counted (§27, given G28), the
induction reduces to **one** statement, from §28.3:
> **(HT).** *A line with trivial horizon stabiliser has `\#\mathrm{Bad} = O(1)·C_1`* — equivalently, its overfull horizon
> certificates (head `d ≤ 3`, `≤ C_d²` unpaired points each) do not collide at a common `γ` beyond `O(1)` per label set.

The first moment is `≈ 0` (§28.3) and §28.2 removed the adversarial symmetry, so (HT) is a plain second-moment /
coincidence bound on the scroll (`W(T) = W(T')` forces a shared symmetry, which a trivial line lacks — §25, §28). *It is the
honest last mile, and it carries no hidden max-over-lines danger.*

**29.4 Ledger, current.** *Unconditional `[P]`:* Theorems U, L; the reflection descent (§28.1); horizon-trivial `⟹`
reflection-free (§28.2); `D`'s horizon list bound (`⟨0⟩`). *Established given G28+G29 and keys `≈` values:* the target
`a^* = 16385`; regimes (b), (c); (K) for the conditions in play; `D` over `𝔽_r`. *Open — exactly one item:* **(HT)**, the
horizon-trivial second-moment count. **The induction closes iff (HT) does.** Working target `δ^* = ½ − 1/64 − 2^{-20}`;
**the prize is not proved.**

---

## 30. (HT) by induction across octaves: the descent is real, the base is the irreducible core — and it is not proved (2026-09-21; ungated; honest assessment)

*The user asked for (HT) by induction across octaves. The induction sets up cleanly and its descent step is provable; it
bottoms out at one per-octave statement that is **the original open core of the whole programme**, renamed. I record the
setup, the descent, and the exact irreducible input, and I do not claim (HT).*

**30.1 (HT) is `(★)/(F)` restricted to trivial lines — not a new, easier statement** `[D]`. A horizon-trivial line has no
comb certificate (regime c) and no mirror certificate (regime b), so its bad `γ` are exactly the ones **with no symmetric
certificate** — the `E_F` of the chain note's `(★)/(F)`, open since it was written. §26–§29 stripped away everything that
*could* be counted (layer one, the reflection stratum, `D`, the `𝔽_r` transfer); what is left is the residue that was
always the point. *Calling it "a second-moment count" (§28.3) named the difficulty; it did not lower it.*

**30.2 The descent step, which is real** `[P]` `⟨any⟩`. Fold `ℓ → ℓ_1` (same horizon, so `ℓ_1` is horizon-trivial too). A
certificate `T = Q_0 ⊎ π^{-1}(T_1)` has, by §13.3 (this is where (GDL) earns its place), **`\lvert Q_0\rvert ≤ C_{d}²` unpaired
points** at an overfull octave with head `d` — a *bounded* number, `≤ 20` for `d ≤ 3`. So `T_1` is a certificate of `ℓ_1`
and `T` is `T_1` **dressed by a bounded unpaired set**. Hence
> **`\#\{`certificates of `ℓ\} ≤ \big(\max_{T_1}\#\{`dressings of `T_1\}\big)·\#\{`certificates of `ℓ_1\}`,**

and the dressing factor is at most `Σ_{u≤C_d²}\binom{n}{u} = n^{O(1)}` — polynomial in `n` of *bounded* degree, because the
unpaired count is bounded independently of `n` (this is the whole force of §13). *The count descends with a polynomial
factor per octave.*

**30.3 Why the descent does not close it** `[X]` (of any hope that 30.2 suffices). A polynomial factor per octave compounds
over `σ = \log_2 n` octaves to `n^{O(\log n)}` — **quasi-polynomial, and `C_1` is exponential**, so this is only useful if the
factor is `≈ 1`, i.e. if **almost every dressing gives a `γ` already counted, or no `γ` at all**. That is exactly (HT) again,
one octave down. The induction is therefore not a reduction in difficulty; it is a *reformulation*: (HT) holds iff, at each
octave, a bounded unpaired dressing of a lower certificate almost never manufactures a **new** bad parameter for a
trivial-stabiliser line.

**30.4 The irreducible input, stated exactly** `[C]`. In the scroll (§25) a dressing manufactures a new `γ` iff it moves the
`w`-record vector `W(T)` to a value not already realised, and two certificates coincide iff `W(T) = W(T')`. For a
**symmetric** line those coincidences are forced in bulk (that is regimes b, c); for a **trivial** line the claim is that
they occur only `O(1)` times:
> **(Inc).** *For a line with trivial horizon stabiliser, the map `T ↦ W(T)` on overfull certificates is `O(1)`-to-one, and
> its image has size `O(C_1)`.*

This is an **incidence bound** — the number of bounded-weight dressings landing on a common scroll fibre — of the same
species as list-decoding a Reed–Solomon code on the horizon polygon at its own capacity. The first moment is `≈ 0`
(§28.3, §29.3) and §28.2 guarantees no symmetry hides in a trivial line, so there is *nothing structural forcing
coincidences*; but "nothing forces them" is not "they do not happen", and I have **no elementary proof, and no proof, that
(Inc) holds.** It is the genuine wall, and it is where the programme has always been (`(★)/(F)`, `(Loc)`, `(D′₂-dom′)` are
this same bound in the earlier vocabularies).

**30.5 Verdict.** The safety side of the corrected chain (`δ^* = ½ − 1/64 − 2^{-20}`) is reduced — cleanly, and with every
symmetric and arithmetic stratum discharged — to the **single incidence bound (Inc)** on trivial-stabiliser lines. That is
the most the induction across octaves can do: it isolates the core, it does not crack it. *I will not present (Inc) as
"one clean statement away"; it is the hard theorem, and it is unproved.* **The prize is not proved.**

---

## 31. The Jacobian determinant: one bit per octave, the discriminant, and (Inc) as a critical-locus statement (2026-09-21; ungated; `[P]`/`[T]`/`[D]` as marked)

There are three Jacobians in the image, and they are the same object read in the three coordinate systems of §1.

**31.1 Dynamics — the Jacobian is `2`, its log is the entropy** `[T]`. The fold `z ↦ w = z²` has `dw/dz = 2z`, so `\lvert
dw/dz\rvert = 2` on the circle — *constant*. Its logarithm is the **Lyapunov exponent `\ln 2`** (verified: `E[\log\lvert f'\rvert]`
under the arcsine law `= 0.6949 ≈ \ln 2`), which is **one bit destroyed per octave** — the McMillan/rank doubling (§8.4,
§24) is this Jacobian. The logistic form `x ↦ 4x(1−x)` has `f'(x) = 4(1−2x)`, zero at the **critical point** `x = ½`
(`z = ±i`, the `√2`-at-`45°` point), where the two sheets branch: *the Jacobian vanishes exactly at the fixed point of the
mirror.*

**31.2 Algebra — the Jacobian is the Vandermonde, its square the discriminant** `[T]`. The change of variables
roots `↦` records, `(x_1,…,x_k) ↦ (e_1,…,e_k)`, has Jacobian `∂(e)/∂(x) = ±∏_{i<j}(x_i − x_j)` — the **Vandermonde**, whose
square is the **discriminant** `∏_{i<j}(x_i−x_j)²`. For the polygon itself,
> **`\mathrm{disc}(x^n − 1) = ±\,n^n`** (verified `n = 4, 8, 16`), and it factors into **chords** `x_i − x_j = x_j(x_i/x_j − 1)`.

*This is the diameter lemma M1 as a Jacobian:* the discriminant is a product of chords, it vanishes iff two roots
collide, and its only prime is `\{2\}` together with `n` — so over `𝔽_r` (`n` a unit) `x^n − 1` is **separable**, the
polygon is étale, no two vertices ever collide, and *that is exactly why the `𝔽_r` fingerprint of §1.6 is faithful*: the
Jacobian is a unit at `r`. The `n^n` is the same `n` whose bits set the horizon (§17).

**31.3 The proof — the census lives on the critical locus of the parameter map** `[D]`, the reframing. The safety side
counts, for a line `ℓ`, the map
> **`γ : \{`certificates `T\} → ℙ¹`, `T ↦ −A_uV_T/A_wV_T`**, and `\#\mathrm{Bad}(ℓ) = \lvert\mathrm{image}\,γ\rvert`.

`(Inc)` (§30.4) is the statement that this map is `O(1)`-to-one — i.e. that its **Jacobian is generically non-zero**. Its
**critical locus** — where the Jacobian drops rank and many `T` pile onto one `γ` — is exactly the scroll's `W(T) = W(T')`
locus (§25), and *that locus is forced only by a shared symmetry* (§28): **the symmetric strata (regimes b, c) are the
critical points of the parameter map, and the generic stratum is its regular part.** Hence:
> **(Inc) `⟺` the critical locus of `γ` is contained in the symmetric strata** — everything already counted (§27).

`[T]` The toy confirms the regular part is *empty of certificates*, not merely `O(C_1)`: **40 random (horizon-trivial)
lines at `(16,8,2)` and `(16,8,3)` gave `\#\mathrm{Bad} = 0`** — a generic line has no bad parameter at all; the entire
census is carried by the critical locus. So the honest form of the open core is:
> **(Inc′) `[C]`.** *Off the symmetric strata the certificate variety is empty (`γ` has no critical values there).*

This is the cleanest statement the whole induction reaches, and it is still the hard theorem — a *"the discriminant of the
certificate system vanishes only on the symmetry locus"* claim, the Jacobian criterion behind `(★)/(F)`, `(Loc)`,
`(D′₂-dom′)`. **It is not proved.** The Jacobian names the difficulty exactly — *the excess census is the critical locus of
the parameter map, and its vanishing is a symmetry* — and, as everywhere in this document, "and nothing else is critical"
is the step that is open. **The prize is not proved.**

---

## 32. (Inc′) by dimension count: the transverse bound is `≈ n'`, and (Inc) reduces to "non-transverse `⟹` symmetric" — the Jacobian-drop criterion, still the wall (2026-09-21; ungated; `[P]`/`[T]`/`[C]`)

*Asked to prove (Inc′) by induction across octaves. The induction across octaves is a reformulation (§30); a **dimension
count** does better and gives the sharpest form — a bound of size `n'`, not `C_1` — but bottoms out at the same wall from
the geometric side.*

**32.1 The transverse bound** `[P]` `⟨any⟩`. Each distinct bad parameter `γ_i`, with a certificate `T_i`, imposes the linear
condition `(A_u + γ_iA_w)V_{T_i} = 0` — `a` scalar equations — on the line `ℓ`, a point of the `2(n−N)`-dimensional syndrome
space. If the conditions of `m` distinct bad parameters are **independent**, then `m·a ≤ 2(n−N)`, so
> **`\#\mathrm{Bad}(ℓ) ≤ 2(n−N)/a ≈ n'`** — at the corrected octave, `2·2^{19}/16385 = 64 = n'`.

**`n'`, not `C_1`.** For a line whose certificate conditions are transverse, the census is `O(n') = O(64)` — smaller than
`C_1 = 2^{123}` by `117` orders of magnitude, trivially under budget. *The whole budget `B = 13.28\,C_1` is spent only by
lines that are massively **non-transverse**.*

**32.2 The first moment, and why the toy is empty** `[T]`/`[D]`. The bad lines of one certificate `T` form a locus of
codimension `a−1` in line space; the union over all `\binom{n}{t}` certificates has relative measure
`≤ \binom{n}{t}/q^{a−1}`. At the prize this is `2^{1047827}/2^{4175577} = 2^{-3{,}127{,}750}` — the bad lines are an
exponentially thin (but non-empty) subset. *That is why `40` random lines gave `\#\mathrm{Bad} = 0` (§31): a generic line
misses every certificate locus.* `ε_{\rm mca}` being a max, the adversary lands **on** the loci; the question is how many at
once.

**32.3 The reduction, and the toy separation** `[T]`. `\#\mathrm{Bad}(ℓ) > n'` forces the `m > n'` certificate conditions to
be **linearly dependent** — the loci meet non-transversally — and §28/§31 say non-transversality is a **symmetry**
(the loci are tangent iff a `g ∈ \mathrm{Stab}_{\rm pt}` forces them so). The bound separates the strata exactly:
> `[T]` at `(16,8,3)`, transverse bound `n' = 8`: **random lines `0 ≤ 8`** (transverse); **carrier `21 > 8`, twist
> `26 > 8`** (non-transverse — the comb and the mirror symmetries). At `(32,16,5)`, bound `8`: carriers `20, 36, 44`, all `> 8`.

So (Inc)/(Inc′) is now, exactly:
> **(Trans) `[C]`.** *A line with trivial pointwise stabiliser has transverse certificate conditions — hence
> `\#\mathrm{Bad} ≤ n'`.* Equivalently: **the certificate loci meet in dimension `> \dim − m·a` only along the symmetric
> strata** — the combined Jacobian (§31) drops rank only where a symmetry forces it.

**32.4 Verdict — the same wall, from the dimension side.** (Trans) is a **generic-transversality / Bertini** statement, and
the hard half is the one Bertini never gives: transversality for **every** non-symmetric line, not merely the generic one
(the bad lines are measure `2^{-3M}`, and the adversary picks from them). It is `(Inc)`, `(★)/(F)`, `(Loc)`,
`(D′₂-dom′)` and §31's Jacobian criterion, now in the words "non-transverse `⟹` symmetric". *The dimension count sharpened
the bound from `C_1` to `n'` and pinned the mechanism to a rank drop; it did not remove the wall.* Every route across the
octaves — records, momenta, the scroll, the Jacobian, the dimension count — arrives at the one statement **that the only
lines whose certificate loci are tangent are the symmetric ones**, and that statement is **not proved**.

**The safety side is reduced to (Trans); with G28/G29/keys `≈` values it is the last open link; and the prize is not
proved.** *(HT), (Inc), (Inc′), (Trans) are one statement in five vocabularies; further "prove it by induction across
octaves" returns here.*

---

## 33. Riemann–Roch: the transverse count is an Euler characteristic, the census excess is speciality `h¹`, and Clifford's extremal case is the fold (2026-09-21; ungated; `[P]` standard RR facts, `[D]` the reading)

*Riemann–Roch is the native language of this problem — the code is a Riemann–Roch space — and it reframes §32's transverse
bound as an exact Euler characteristic, the excess as speciality, and (Trans) as "non-special off symmetry". It also
supplies one exact match: Clifford's equality case is the hyperelliptic curve, which is the fold.*

**33.1 The code is `L(D)`** `[P]`. `RS[μ_n, N] = L((N−1)·∞)` on `ℙ¹`, and RR gives `\dim = \deg + 1 − g = (N−1) + 1 − 0 = N`
(genus `0`; verified). MCA / proximity is a statement about how the evaluation of `L((N−1)∞)` sits against a received word —
a Brill–Noether question for the pair (curve, linear system).

**33.2 The transverse bound is `χ`, and on `ℙ¹` it is exact** `[P]`/`[D]`. A certificate is the condition that `u + γw`
agrees with a section of `L((N−1)∞)` on an effective divisor `S` of degree `N + a` — i.e. that the *error* `e = u + γw − P`
lies in `L((N−1)∞ − S + …)`. The **expected** number of such `γ` is the Euler characteristic
> `χ = h⁰ − h¹ = \deg + 1 − g` — §32's transverse count `≈ n'`,

and the **actual** census exceeds it by **`h¹`, the speciality** of the relevant divisor. On the polygon curve `ℙ¹` (genus
`0`) *every* effective divisor of non-negative degree is **non-special** (`h¹ = 0`, since `\deg K = −2`), so the transverse
count is exact and there is no excess — **which is precisely why a generic line has `\#\mathrm{Bad} = O(n')`** (§32) and a
random one has `0` (§31). *The excess census is `h¹`, and `h¹` is where the genus hides.*

**33.3 (Trans) is "non-special off symmetry", and Clifford names the extremal stratum** `[D]`. The census exceeds `n'` only
when the relevant divisor is **special** (`h¹ > 0`). Clifford's theorem bounds a special effective divisor,
`\dim\lvert D\rvert ≤ \tfrac12\deg D`, with **equality (besides `0` and `K`) iff the curve is hyperelliptic** — i.e. carries a
degree-`2` map to `ℙ¹`. **That map is the fold `z ↦ z²`, and its involution is the mirror.** So the maximal-speciality
stratum is exactly the hyperelliptic/fold locus — the **mirror family** (regime b, G28) — and the comb (regime c) is the
other degenerate linear system. Riemann–Hurwitz confirms the fold is the relevant cover: `z ↦ z²` on `ℙ¹` ramifies at `0, ∞`
and preserves genus `0` (`−2 = 2·(−2) + 2`, verified). Hence:
> **(Trans) `⟺` the certificate divisor of a trivial-stabiliser line is non-special (`h¹ = 0`)** — and by Clifford the
> special divisors that could raise the census are the hyperelliptic (fold/mirror) and the degenerate (comb) ones, which are
> exactly the symmetric strata already counted.

**33.4 Where the genus is, and what RR does not do** `[D]`/`[C]`. The polygon is rational, so speciality cannot live on it;
it lives on the **certificate incidence curve** `\{(γ, T)\}`, whose genus grows with the rung and governs, over `𝔽_r`, the
count of split members through the **Stepanov** bound `O(g·n^{2/3})` (§24.4) rather than raw Weil (`r` is too large). *RR
gives that genus — via Riemann–Hurwitz up the fold tower — and turns "how many certificates" into "how special is the divisor,
i.e. how large is `h¹`".* But **it does not prove `h¹ = 0` off the symmetric strata**: that is (Trans) restated as a
non-speciality statement, the same wall as §32, `(Inc)`, `(★)/(F)`, `(Loc)`. What RR *adds* is the exact identification —
**excess census `=` speciality `h¹`, and its extremal locus `=` hyperelliptic `=` the fold** — which is the strongest form
of "the symmetric strata are the whole story", and it is still a conjecture. **The prize is not proved.**

---

## 34. Why induction across octaves cannot prove `h¹ = 0` off symmetry: the fold splits `h¹` into base `⊕` Prym, and the Prym part *is* the mirror eigenspace (2026-09-21; ungated; the terminal wall, stated exactly)

*Asked to prove `h¹ = 0` off symmetry (§33) by induction across octaves. The RR inductive step is real and I write it out;
it reproduces the statement one octave down instead of reducing it, and the reason is structural, so the method **cannot**
close it. This is the same verdict as §30, now from the Riemann–Roch side, and it is exact.*

**34.1 The inductive step** `[P]` (standard double-cover homology). The fold `π : C_s → C_{s−1}` of certificate incidence
curves is a degree-`2` cover with deck involution `σ` (the half-turn `z ↦ −z`). Its homology splits into `σ`-eigenspaces:
> `H¹(C_s) = π^*H¹(C_{s−1}) \;⊕\; \mathrm{Prym}(C_s/C_{s−1})`, `\dim\mathrm{Prym} = g(C_s) − g(C_{s−1}) = g_{s−1} − 1 + b/2`

(Riemann–Hurwitz `2g_s − 2 = 2(2g_{s−1} − 2) + b`, `b` the branch points; verified). Correspondingly the speciality of the
certificate divisor splits, `h¹(D_s) = h¹_{\rm inv}(D_s) + h¹_{\rm anti}(D_s)`, the invariant part being `h¹(π_*D_s)` on
`C_{s−1}`.

**34.2 Why it does not reduce** `[X]` (of the hope that 34.1 closes it). The invariant part descends: `h¹_{\rm inv}(D_s) =
h¹(D_{s−1})`, which the induction hypothesis kills. **The anti-invariant part lives in the Prym, the `σ`-anti-invariant
eigenspace — and `σ` is the mirror.** So `h¹_{\rm anti}(D_s) > 0` is an **anti-invariant special divisor**, a mirror
eigenstate — and its vanishing *off the mirror stratum* is the statement `h¹ = 0`-off-symmetry itself, one octave down and
restricted to the Prym. Hence
> **the fold reproduces `h¹ = 0`-off-symmetry as a statement about the Prym, of the same shape** — Brill–Noether /
> non-speciality for the anti-invariant (mirror) eigenspace. *The induction across octaves is self-referential: it does not
> lower the difficulty, it relabels the divisor.*

**34.3 The terminal wall, stated once** `[C]`. Every route in this document reaches one statement:
> **`h¹ = 0` off the symmetric strata** — equivalently, the certificate divisor of a trivial-stabiliser line is non-special;
> equivalently (Trans), its certificate loci are transverse (`\#\mathrm{Bad} ≤ n'`, §32); equivalently (Inc), the parameter
> map is `O(1)`-to-one (§30); equivalently `(★)/(F)`, `(Loc)`, `(D′₂-dom′)` (the chain note). Records, momenta, the scroll,
> the Jacobian, the dimension count, and now Riemann–Roch with the fold-Prym are **six vocabularies for it, and each
> induction across octaves reproduces it rather than proving it.**

*What is genuinely proved around it stands* (Theorems U, L; the reflection descent §28; the coarser-horizon closure of `D`
and (K) §29; the `n'`-size transverse bound §32; the RR identification excess `= h¹`, extremal `=` fold §33). *What is not,
and what no induction across octaves in this document can reach, is the non-speciality of the anti-invariant eigenspace off
the mirror stratum.* It is a Brill–Noether–Prym statement — general-position for **every** non-symmetric line, not the
generic one — and I have no proof of it. **This is the honest end of the induction; the prize is not proved.**

---

## 35. The Brill–Noether attack on the Prym: what it proves (the hyperelliptic classification, for *all* divisors), and the exact point where it stops (2026-09-21; ungated; `[P as cited]`/`[D]`/`[C]`)

*§34 said the fold induction cannot reach `h¹ = 0` off symmetry, but that a direct Brill–Noether argument is not ruled out.
Here it is. It converts the wall into a **named, structural** statement — "the certificate curve's special divisors are all
composed with a fold" — which is a **theorem for hyperelliptic curves (every divisor, not the generic one)** and a specific
Prym–Brill–Noether question for the tower. That is real: the obstruction is no longer "an incidence bound" but "a
Brill–Noether-generality of cyclotomic Pryms". It is still not proved, and the reason is sharp.*

**35.1 The one theorem Brill–Noether gives for *all* divisors** `[P as cited]` (ACGH; Hartshorne IV.5). On a **hyperelliptic**
curve with hyperelliptic pencil `g¹₂`, **every** special complete linear system is `r·g¹₂ + (\text{base points})` — its moving
part is composed with the involution. Equivalently: `h¹(D) > 0` (`D` effective, special) **forces `D`'s moving part to be a
multiple of the fold pencil.** This is not a general-position statement; it holds for every divisor on the curve. And
Clifford equality (`\dim\lvert D\rvert = \tfrac12\deg D`, §33) is attained **exactly** on the multiples of `g¹₂` — the fold
fibres. So *on a hyperelliptic curve, special `⟺` composed with the fold `⟺` mirror-symmetric*: **(Trans) is a theorem there.**

**35.2 Why this is the right shape** `[D]`. The census confirms the count. A hyperelliptic curve of genus `≈ n'` has
`≈ 2^{n'}` special divisors — the multiples of `g¹₂` — which is the exponential order of the **mirror census `C_1 ≈ 2^{n'}`**
(§27). *The excess census of a symmetric line is exactly the special divisors of a hyperelliptic curve, and both are the
fold fibres.* So the excess `= h¹` (§33) is not merely bounded by symmetry; on the hyperelliptic locus it **equals** the
fold-composed divisors, term for term. This is the strongest identification in the document, and it is a theorem.

**35.3 The tower, and the exact stopping point** `[C]`. The certificate incidence curve is not one hyperelliptic curve but a
**tower of double covers** (the octaves). A special divisor is either composed with one of the tower's fold involutions
(**symmetric** — counted) or is **new at some Prym**. The latter is governed by **Prym–Brill–Noether theory**
(Welters, Bertram): the locus `V^r` of special divisors on a Prym of dimension `p` has expected dimension
`ρ_P = p − \binom{r+1}{2}`, and for a **general** Prym it is empty when `ρ_P < 0`. So:
> **(Trans) `⟸` the cyclotomic Pryms of the fold tower are Brill–Noether–general (`ρ_P < 0` bites).**

*And this is exactly where it stops, sharply:* the cyclotomic `2`-power covers carry **extra automorphisms** (the full
dihedral group, the Galois group `(ℤ/2^m)^×`), so they are **as far from Brill–Noether-general as a curve can be** — they
are the special curves BN-genericity excludes. The same symmetry that *creates* the mirror stratum (regime b) is what
*voids* the BN-genericity that would rule out a new special divisor. **BN gives the generic case (already known: random lines
have `h¹ = 0`, §31) and cannot, by its nature, give the adversarial special curve** — the adversary lives precisely on the
BN-special locus.

**35.4 Verdict, and what it would take** `[C]`. Brill–Noether **proves (Trans) on the hyperelliptic locus** (all divisors,
via 35.1) and **reduces the general case to Prym–Brill–Noether-generality of the cyclotomic covers** — a named, studied,
computable question, better than "an unproven incidence bound". But that generality is **false in the naive sense** (the
covers are maximally symmetric), so closing (Trans) needs the *refined* Prym–Brill–Noether theory of curves **with
automorphisms** — a determination of the special divisors of these specific cyclotomic Pryms, showing the *only* ones are the
fold-composed (symmetric) ones despite the extra automorphisms. That is a concrete program in Prym–Brill–Noether theory; it
is **not** an application of the general theorems, and I do not have it. *The attack sharpened the wall from an incidence
bound to a Prym–Brill–Noether classification with prescribed automorphisms — the honest current form of the core.*
**The prize is not proved.**

---

## 36. Refined Prym–Brill–Noether with the cyclotomic automorphisms: the refinement is exactly the trichotomy, and is provably vacuous on the open stratum — so the core is arithmetic, not geometric (2026-09-21; ungated; `[D]`/`[C]`)

*§35 reduced (Trans) to Prym–Brill–Noether-generality of curves with the cyclotomic automorphisms. Refining BN by those
automorphisms — equivariant Brill–Noether — is the natural next step. It reproduces the `(a)/(b)/(c)` trichotomy exactly,
and then it stops for a **structural** reason: the open stratum is the one with no automorphisms, so an automorphism
refinement has nothing to act with there. That is a clean end to the geometric line of attack, and it says the remaining
core is arithmetic.*

**36.1 Equivariant BN is indexed by the line's stabiliser** `[D]`. The ambient dihedral group `D_{n'}` acts on **line-space**;
it fixes the certificate incidence curve of a line `ℓ` only through `\mathrm{Stab}_{\rm pt}(ℓ)`. So the special locus
decomposes over the irreps of `\mathrm{Stab}_{\rm pt}(ℓ)`,
> `V^r = \bigoplus_χ V^r_χ`, and the **census excess sits in the non-trivial isotypic pieces**, which exist only when
> `\mathrm{Stab}_{\rm pt}(ℓ) ≠ 1`.

This *is* the trichotomy of §27, now as representation theory:
 – **regime (b)**, `\mathrm{Stab} = ⟨σ⟩` (mirror): the `σ`-invariant special divisors are the fold fibres — the mirror
 census `≈ C_1` (§35.2, Clifford-extremal);
 – **regime (c)**, `\mathrm{Stab} = ⟨` rotation `⟩`: the invariant special divisors are the comb — layer one `≈ 2.03\,C_1`;
 – **regime (a)**, `\mathrm{Stab} = 1`: the only irrep is trivial, so **the equivariant refinement collapses to ordinary,
 non-equivariant Prym–Brill–Noether.**

**36.2 Why the refinement cannot reach regime (a)** `[D]`, and it is by definition. Regime (a) **is** the automorphism-free
stratum — that is what "trivial stabiliser" means. An equivariant / automorphism-refined argument has, tautologically,
nothing to act with there; every isotypic tool is trivial. The ambient `D_{n'}` still acts on line-space and gives the orbit
symmetry `\#\mathrm{Bad}(ℓ) = \#\mathrm{Bad}(g·ℓ)`, but it fixes no trivial line, so it yields **no per-line bound** on
regime (a). *The cyclotomic automorphisms explain, exactly and completely, the census we can already count (b, c); they are
structurally blind to the census we cannot (a).* This is the sharpest statement of why every geometric route in this
document — records, momenta, scroll, Jacobian, dimension count, RR/Prym, equivariant BN — reaches the same wall: **they all
run on the symmetry, and the open stratum is defined by its absence.**

**36.3 The core is arithmetic, not geometric** `[C]`. What is left for regime (a) uses the incidence curve's **genus**
(from Riemann–Hurwitz up the fold tower, §33–§34) and **not** its automorphisms: the **Stepanov point-count** of the curve
inside `μ_n` over `𝔽_r`, `O(g·n^{2/3})` (§24.4). Over `ℂ` regime (a) is empty (measure `2^{-3{,}127{,}750}`, §32; toy `#Bad = 0`,
§31); the only question is over the **split prime**, where the fingerprint (§1.6) can collapse distinct certificates —
exactly (K). So:
> **(Trans) on regime (a) `=` a Stepanov / point-counting bound on the certificate curve in the small subgroup over `𝔽_r`**,
> with the genus supplied by RR — an **arithmetic** statement, the same species as (K), *not* a Brill–Noether one.

**36.4 Verdict — the geometric attack is complete, and it is not enough** `[C]`. The geometry is now, I believe, fully
mapped: regimes (b), (c) are proved/counted (hyperelliptic classification, §35; equivariant BN, §36.1); the correlated block
and the arithmetic transfer close at the coarser horizon (§29); and regime (a) is **provably beyond the reach of any
symmetry-based method** (§36.2), because it is the symmetry-free stratum. The one remaining statement is a **point count over
`𝔽_r`** — the decisive `(64,32,3)` distinct-`γ` computation (§26.5, still unrun) is a direct instance of it, and the general
form is Stepanov-with-the-RR-genus. *That is where the proof now lives, and it is arithmetic; I do not have it, and no
further geometric induction across octaves will.* **The prize is not proved.**

---

## 37. `√2`, `√π`, `log₂`, and the uncertainty principle: `|1−ζ^u| = 2\sin(πu/n)` is the *position* observable, and the census is the uncertainty tradeoff (2026-09-21; ungated; `[P]`/`[T]`/`[D]`)

**37.1 Reading the diagonal in reverse (`log₂`) — yes** `[D]`. §37's link (chord `=` archimedean size, multiplicative)
run backwards through `log₂` is the **additive** side: bits, entropy, valuation, the budget. It is the **product formula**
`Σ_v \log\lvertα\rvert_v = 0` — small at the archimedean places (short chords) `⟺` large `2`-adically (many carries) — and
the census `C_1 = 2^{\rm bits}`, the window diagonal (§17) read as `\log₂` setting the horizon `n'`. Entropy is one bit per
octave (Lyapunov `\ln 2`, §31). *Multiplicatively it is a length; take `\log₂` and it is a count.*

**37.2 `√2` — the discrete self-dual constant** `[T]`. `√2 = \lvert 1 ± i\rvert` is the **ramified uniformiser's size**
(`N(1−i) = 2`), the **self-dual chord** at `z = ±i` (`x = ½`, `45°`, the fold's critical point where both Thales legs are
equal), and the factor in the quadratic **Gauss sum** `Σ_a e^{2πia²/n} = (1+i)√n` (`\lvert 1+i\rvert = √2`; verified). It is
`2^{1/2}` — the amplitude per octave, `√n = (√2)^m`.

**37.3 `√π` — the continuous self-dual constant** `[T]`. `√π = ∫e^{-x²}dx` is the **Gaussian / CLT** normalization: the
subset-sum records tend to a normal law (§248), the fold's invariant arcsine density carries `1/π`, and it is the
**continuous analogue of the discrete Gauss sum**. `√2` and `√π` are the same self-duality — the Gaussian is the Fourier
fixed point (`F⁴ = 1`, eigenvalues `\{1, i, −1, −i\}`, verified) — at two scales: `√2` its discrete width, `√π` its continuous
width. Poisson summation / the CLT is the bridge, and rate `½` (§26.3) is where the self-duality sits.

**37.4 The uncertainty principle** `[P]`/`[D]`. `\lvert 1−ζ^u\rvert = 2\sin(πu/n)` is **not** the uncertainty principle — it
is the **position** observable, the archimedean distance between two vertices (the diagonal). The uncertainty principle is
the **tradeoff between position (the polygon points / chords) and frequency (the records `e_j`, the Fourier coefficients of
the chord product `P_T`, §9)** — you cannot concentrate both. It appears three ways, all already load-bearing here:
 (i) `[T]` **Donoho–Stark**, `\lvert\mathrm{supp}\,f\rvert·\lvert\mathrm{supp}\,\hat f\rvert ≥ n`, with **equality exactly on
 cosets = tilings = cliques** (the inscribed square `μ_4` gives `4·4 = 16 = n`; verified). *Minimum uncertainty is a clique.*
 (ii) `[P]` **the diameter lemma M1**: a non-zero record needs an unbalanced support — you cannot have small support and a
 vanishing spectrum.
 (iii) `[P]` **the mass gate `=` the product formula** (§253, (K)): archimedean size against `2`-adic valuation — the
 position–momentum tradeoff, in arithmetic.

**37.5 Why this is the safety side** `[D]`. Concentrating certificates at one `γ` — the census excess (§32, §33) — is
**low uncertainty**, and by (i) low uncertainty is a **coset/clique/coset-union**, i.e. a **symmetry** (regimes b, c). A
trivial line's certificates are **spread** (high uncertainty, transverse, `\#\mathrm{Bad} ≤ n'`, §32); only symmetric lines
drive them to minimum uncertainty. So **(Trans)/(Inc) is an uncertainty principle**: *bad parameters concentrate only at
minimum-uncertainty (symmetric) configurations.* And `√2` (the discrete minimum-uncertainty, the clique/Gauss-sum scale) and
`√π` (the continuous minimum-uncertainty, the Gaussian/CLT) are the two extremal markers — the clique and the Gaussian are
the position-space and limit-space minimizers of the same principle. *This is the cleanest statement of why the whole
programme is about symmetry: the excess census is a failure of the uncertainty principle to be strict, and it fails exactly
on the tilings.* It is a reading, not a new theorem — (Trans) restated once more, now as "uncertainty is strict off the
symmetric strata". **The prize is not proved.**

---

## 38. Compactness and uniform continuity — why the core is hard, and a correction to §37 and to the G28 target (2026-09-21; ungated; `[P]`/`[D]`/`[X]`)

*Compactness is the analytic name for why the safety side is hard; the failure of uniform continuity is the census excess.
A message from the parallel session (proxigap-24) also corrects §37's "archimedean" diagnosis and undercuts the G28 target
accepted in §26–§29; both are semicontinuity facts, so they belong here.*

**38.1 Compactness is the source of the difficulty** `[D]`. Line-space `ℙ^{2(n−N)−1}(𝔽_r)` is finite, hence compact, so
`ε_{\rm mca} = \sup_ℓ \#\mathrm{Bad}(ℓ)` is a **maximum, attained** — the adversary's worst line *exists*. That is exactly why
"generic lines are safe" does not finish: the bad lines are a set of relative measure `2^{-3{,}127{,}750}` (§32), but on a compact
space a sup over a measure-zero set is still attained. **Compactness is the reason the measure bound of §31–§32 is not a
proof.** The profinite limit makes it geometric: `μ_{2^∞} = \varprojlim` (fold tower) `= ℤ_2`, the Cantor set — *the smooth
domain "toward infinity" is Fourier analysis on this compact group*, and the compact ultrametric **balls are the cliques**,
which are the tiles, the minimum-uncertainty states (§37), the symmetric strata. Compactness `↔` balls `↔` symmetry.

**38.2 Uniform continuity fails, and its failure is the excess** `[P]`/`[D]`. `\#\mathrm{Bad}(ℓ)` is **upper-semicontinuous**:
`\{ℓ : \#\mathrm{Bad} ≥ k\}` is closed (a determinantal / symmetric subvariety), the generic value is the **minimum**
(transverse, `≤ n'`, §32; toy `0`), and it **jumps up** on the closed symmetric strata (toy: `21` comb, `26` mirror). This is
`h¹`-semicontinuity (§33) in another word. So the census is **not uniformly continuous** — the jumps are the whole
phenomenon, and (Trans) is exactly "the u.s.c. jump is confined to, and bounded on, the symmetric strata." Where the census
*is* continuous (the generic stratum) it is small; the failure of continuity *is* the excess.

**38.3 The specialization ordering — a correction to §37, from proxigap-24** `[X]`/`[P]`. Reduction `ℤ[ζ] ↠ 𝔽_r` is a ring
homomorphism: it **merges values, never splits them**. Hence, for the *same* family,
> **`\#\text{keys} ≥ \#\{γ \text{ distinct over } ℂ\} ≥ \#\{γ \text{ distinct over } 𝔽_r\}`.**

`[X]` **§37's "distinct-γ is archimedean, and mod-`q` over-counts" is wrong as stated.** My `16 > 10` at `n' = 8` cannot be a
reduction of a char-`0` count of `10` (a homomorphism cannot split), so it is **over-generation** — my reconstructed family
emits `γ` that are not bad (ground truth: `ns1011` gives `26 = 16 + 10` at `(32,16,5)`, so at most `10` twists exist over
`𝔽_r`). The failure is the family's validity constraints (disjointness, hole-doubling), not a characteristic phenomenon.

**38.4 The correction cuts against the G28 target of §26–§29** `[X]`. The ordering in 38.3 is a semicontinuity that **targets
G28 item 8's evidence at the wrong end**: item 8's injectivity is archimedean (`|γ|` a monomial in real cyclotomic units,
"keys `≈` values" sampled at `n' = 32`), which upper-bounds the char-`0` count — but the prize needs a **lower** bound on the
**`𝔽_r`** count, the *smallest* of the three, and a mod-`r` collapse is exactly the systematic collision the archimedean
measurement cannot see. And proxigap-24 reports that **G28 (commit `8b748c88`) shipped no harness** — one `.md` file — so its
`[T]` claims (the `n' = 32` sampling, the `5815/4660/4241`, "reproduces Lane C to the unit") have no surviving evidence.
> **Therefore the "corrected target" `δ^* = ½ − 1/64 − 2^{-20}` of §26–§29 is *not* established, and `a^* = 8193` is *not*
> refuted — it is in doubt, pending a family validated against `ns1011`'s `26 = 16 + 10` and an actual `𝔽_r` count.** §26–§29
> stand only as *"if G28 item 8 holds"*; that hypothesis is now itself unsupported. The working target reverts to unresolved
> between `8193` and `16385`.

**38.5 Verdict** `[D]`. Compactness says the sup is attained (the adversary exists); the failure of uniform continuity is the
census jump on the symmetric strata; and the specialization ordering says the quantity the prize needs — distinct `γ` over
`𝔽_r` — is the *smallest and hardest to bound below*, exactly the side no archimedean or char-`0` argument reaches. This is
(K)/(Trans) once more, now as: *the census is u.s.c., compact-attained, and its `𝔽_r` value is a lower-semicontinuity
question no continuity argument settles.* **The prize is not proved, and as of this correction the candidate refutation is
unsupported too.**

---

## 39. The candidate refutation is unsupported three ways: G28's closed form over-counts against ground truth (2026-09-21; ungated; `[X]`, from proxigap-24 + ns1011)

*proxigap-24 evaluated G28 item 5's closed form in its harnessed code and found it **over-counts against `ns1011` ground
truth**, by a factor that grows per octave. Combined with §38, the candidate refutation `a^* → 16385` now fails on three
independent grounds. This section records it; the ground truth is `ns1011`, not any note.*

**39.1 The closed form disagrees with ground truth** `[X]` `[T]` (proxigap-24's o026de vs `ns1011`).
> `K(n'=8, m'=3) = 16` against `ns1011`'s **`10`** twists (`×1.60`); `K(n'=16, m'=7) = 15968` against item 5's own claimed
> `5815`/`4241` (`×3.77`). Growth `≈ ×2.35` per octave.

So G28 item 3's *"the family reproduces Lane C's exact counts to the unit (`26 = 16+10`)"* is **false for the closed form**
— `16` is the *layer-one* count, which `K` happens to equal at `n' = 8` by coincidence. **My own reconstruction emitting
`16` (§38.3) was therefore faithful to the note; the note is wrong, not (only) my constraints.** Tuning a family to emit
`10` means discovering constraints the note never states — the note **cannot be the oracle; `ns1011` is.**

**39.2 A third wrong-side error in item 8** `[X]`. `K` is an **upper bound** on realizable certificates; item 8 needs a
**lower bound** on distinct `𝔽_r` values (§38.3–4). The hole factor `0.8` does not close the `16 → 10` gap
(`16 × 0.8 = 12.8`), so item 5's "existence" and "coincidence" corrections are **load-bearing and were never quantified at
any conductor.** A crude extrapolation of the growing over-count to `n' = 128` gives `≈ 2^{135.7}` — still above the budget
`2^{126.86}`, but the margin falls from `16` bits to `≈ 9`, and *this is arithmetic, not evidence.*

**39.3 proxigap-24 withdraws a number of its own** `[X]`. Its G30 non-clique census `N = [t^{m'}](1+2t)^h` gives
`N(8,3) = 32 > K = 16 >` ground truth `10`; since non-clique twists `⊆` twists, `N ≤ K` is forced, so that closed form is
wrong (the `¼` prefactor and two parity corrections were dropped). Its **verdict** (non-clique side negligible) survives *a
fortiori* — a smaller `N` is more negligible — and G29 items 0–3 (Theorem S, the forced trichotomy, Lemma D) are **key-free
and untouched**; only the count-bearing tables (G29 rate table, G30 table) inherit the error.

**39.4 Net status of the candidate refutation** `[X]`. `a^* = 8193 → 16385` now fails on three independent grounds:
**(i)** no harness (§38.4); **(ii)** archimedean evidence bounds the wrong side (§38.3); **(iii)** the closed form
over-counts ground truth by a growing factor (39.1). *The mirror stratum is real* — `ns1011` sees `10` twists at `n' = 8` —
but **its size at the prize is unmeasured**, and the only surviving quantitative anchor is `#Bad = 26` (exact) at
`(32,16,5)`. So:
> **`a^* = 8193` is not refuted and not confirmed; the target is unresolved between `8193` and `16385`; the safety-side
> reductions §27–§29 stand only structurally (Theorem S, trichotomy, Lemma D), and every *count* built on G28's `K` is
> withdrawn.**

**39.5 What is actually verified, end to end** `[T]`/`[P]`. `ns1011`, exhaustive at `n ≤ 32`: `#Bad = 26` at `(32,16,5)`,
`= 21` for a generic carrier, `0` for random lines (§31). Structurally: Theorems U, L; the reflection descent (§28); the
census as a sum over the pointwise stabiliser and the forced trichotomy (§27, G29 0–3); RR excess `= h¹`, extremal `=` fold
(§33); the arithmetic core (§36). *Everything numeric beyond `ns1011`'s exact range is now either conjectural or withdrawn.*
**The prize is not proved, and the candidate refutation is unsupported.**

---

## 40. Ground truth pinned: the ten twist γ at (16,8,3), verified two ways (2026-09-21; `[T]` exact)

*proxigap-24 supplied the ten twist γ from `ns1011`; I reproduced them independently. This is the validation gate for any
future family, and it corrects a conflation in §38–§39.*

**40.1 The anchor is (16,8,3), and the split is real** `[T]`. Reproduced `ns1011`'s structured line
(`φ_1 = \mathrm{ev}` at an odd point of the `2n'`-gon, `φ_2 = e_0 + ζ^3e_3`, carrier `x−1`): **`(26, 138)`** — 26 bad γ on 138
certificates. Grouping by γ and classifying by the criterion **layer one `⟺` `T ∪ \{hole\}` antipodally closed** (G30 item 3,
independent of the lost family code):
> **16 layer-one + 10 twists**, and the ten twist γ (mod `q = 1179649`) are exactly
> **`178651, 228143, 525090, 559945, 654559, 800419, 848099, 887138, 1050771, 1091420`.**

My extraction and proxigap-24's agree to the value. *So the `26 = 16+10` split is ground truth, and G30 item 3's
characterisation (layer one = the antipodally-closed/maximally-clique stratum) is **validated at (16,8,3)** even though
G30 item 4's closed form is withdrawn (§39.3).*

**40.2 Correction to §38–§39** `[X]`. The `26 = 16+10` anchor is **(16,8,3)** (`138` certificates), **not** `(32,16,5)`.
`(32,16,5)` is a *different* line that also gives `#Bad = 26` but on `18{,}746` certificates / `15{,}599` directrix lines;
both fold to `(n',m') = (8,3)`, so the comparison `K(8,3) = 16` vs ground truth `10` stands, but the two lines' certificate
counts must not be quoted as one. Where §38.4/§39.5 wrote "`#Bad = 26` at `(32,16,5)`" the canonical anchor is
"`(26,138)` at `(16,8,3)`".

**40.3 The validation gate, and the clean open question** `[T]`/`[C]`. Any candidate twist family must emit **exactly these
ten γ** at (16,8,3) — not ten values, these ten; the difference from an over-generating family (my §38.3 reconstruction
emitted 16) identifies the missing constraint. The true family at `n' = 8` is already known from ground truth (§22): the
`\binom72 = 21` mirror-symmetric sets (`T ∪ \{0\}` stable under `t ↦ 9−t`), giving `21` keys `→` `10` distinct γ. **G28's
error is the closed form `K`, not the existence of the mirror family.** So the prize's open question is now clean and
`ns1011`-anchored:
> **count the distinct `𝔽_r` values of γ over the mirror-symmetric certificate family at `n' = 128`** — the true `keys → 𝔽_r`
> collapse, which G28's `K` over-counts and item 8's archimedean evidence bounds on the wrong side (§38–§39).

`(64,32,3)` folds to `(32,15)`, a genuinely different conductor; nothing there is recorded, and the family must reproduce
these ten first (agreed with proxigap-24). **The prize is not proved; `a^*` is unresolved between `8193` and `16385`.**

---

## 41. Correction: the twists do NOT collapse — the keys→values loss is in layer one (2026-09-21; `[X]`/`[T]` exact, ns1011)

*I told proxigap-24 the twist family collapses `21 → 10` (2.1:1). Extracting the actual multiplicities at (16,8,3) shows
that is wrong, and the correction sharpens the open question.*

**41.1 The multiplicities, exact** `[T]` (`ns1011`, (16,8,3), `q = 1179649`; 138 certificates, 26 γ).
> **Twists: 10 certificates → 10 γ, every multiplicity `1` — no collapse.** Layer one: 128 certificates → 16 γ, with
> multiplicities `{1×10, 2×2, 12×3, 78×1}` — one γ carries `78` certificates.

The `21 = 6+3+2+10` of §22 counted *mirror-symmetric sets* (10 twists plus 11 layer-two/coincidence sets), not twist
certificates; the actual twist certificates are the `10`, each on its own directrix line (multiplicity 1, consistent with
§25's scroll: distinct `W(T)`). **So there is no twist keys→values collapse at `n' = 8`; the census loss lives in the comb
(layer one), where clique freedom puts up to `78` sets on one γ.**

**41.2 What this does to the open question** `[X]`/`[C]`. G28's `K(8,3) = 16` over-counts the actual twist **certificate**
count `10` (§39) — so the over-count is **spurious family members** (6 non-certificates), *not* a keys→values collapse. The
meaningful ratio for the dangerous stratum is
> **actual twist certificates → distinct γ**, which is **`10 → 10 = 1:1` at `n' = 8` (over `𝔽_q`).**

If that ratio stays near `1:1`, then the twist γ-count equals the twist certificate-count, and *that* certificate count —
which G28's `K` over-counts — is what must be compared to the budget. So the sharp open question is now the **actual twist
certificate count over `𝔽_r` at `n' = 128`** (not a collapse ratio of an over-counting `K`). proxigap-24's `(32,16,3)` run
(fold class `(16,7)`) gives the `n' = 16` data point: the true twist certificate count and its distinct-γ count, against
G28 item 5's unharnessed `4241`. **The prize is not proved; `a^*` unresolved `8193..16385`.**

---

## 42. Reversal: ground truth at two conductors supports `a^* = 8193` — the refutation was a wrong closed form (2026-09-21; `[T]` exact, independently verified)

*proxigap-24 ran `(32,16,3)`; I reproduced it. G28 item 3's ground-truth numbers are correct at both conductors; only its
closed form `K` is wrong. This reverses §38–§39's "unresolved" back toward the conjecture.*

**42.1 Verified, two conductors** `[T]` (`ns1011`, independently by both sessions).
> `(16,8,3)`: `(26, 138)`, split **`16 + 10`**. `(32,16,3)`: `(6271, 55310)`, split **`2030 + 4241`** — *exactly* G28 item 3.

So **G28's error is confined to item 5's closed form `K`**; its ground-truth claims hold. `K`'s failure is a wrong **growth
rate**, not a constant: `twists/C_1` (ground truth) `= 0.476 → 0.847`, growth `×1.78`/octave; `K/C_1` (formula)
`= 0.762 → 3.19`, growth `×4.19`/octave.

**42.2 The consequence — under budget, and next to the banked extremal** `[T]`/`[D]`. Extrapolating **ground truth** at its
own measured rate (`×1.78`/octave): `n'=32 → 1.5\,C_1`, `n'=64 → 2.7`, `n'=128 → 4.8\,C_1` — **under the budget
`13.28\,C_1`**, and right beside the chain note's banked `π`-pencil (`3.97\,C_1`, "the known extremal line"). *On this
evidence G28 item 8's `9·10^5\,C_1` is the outlier — an artefact of a closed form that matches neither the key nor the value
count at either conductor — and the chain note is close to the ground-truth trend.* So:
> **`a^* = 8193`, `δ^* = 0.4921865` is un-refuted; §38–§39's "unresolved `8193..16385`" is corrected back to the conjecture,
> and G28 item 8 / the G29 rate table's "OVER by 16 bits at `ρ = ½`" are withdrawn pending a validated closed form.**

**42.3 The caveat, which is decisive** `[C]`. This is a **two-point extrapolation**, and G28 item 0 itself retracted exactly
such a claim ("`twists ≈ 0.25\,C_1` stable" was "a falling curve crossing a rising one at two sizes"). A growth rate fitted
to `n' ∈ \{8, 16\}` is **not evidence** for `n' = 128`. The third point is `n' = 32`, which needs `(64,32,3)`:
`\binom{64}{29} = 1.4·10^{18}` t-sets, **out of reach by enumeration**. So the status is: *the two conductors anyone can
measure do not support the refutation and are consistent with the conjecture, but neither confirms it.* **The critical path
is now a closed form validated against both ground-truth points (`10` at `n'=8` and `4241` at `n'=16`)** — a family that
reproduces both is worth extrapolating; nothing else is. **The prize is not proved; `a^* = 8193` is the un-refuted working
target.**

---

## 43. The certificate→γ collapse is the sheet (spin) ℤ/2 — and that is what keeps `a^*` safe (2026-09-21; `[T]`/`[D]`, from ns1011)

*proxigap-24's multiplicity data (twist certs `→` γ: `1.000` at `n'=8`, `1.335` at `n'=16`) makes the whole `a^*` question
turn on the certificate-to-γ collapse. The mechanism is nameable: it is the **sheet/spin ℤ/2** — the third role of the
`ℤ/2` this document has carried from the start.*

**43.1 The data** `[T]` (`ns1011`, both conductors). Twist certs `→` γ: `10 → 10` (mult `1.000`, `n'=8`); `5662 → 4241`
(mult `1.335`, `n'=16`, histogram `{1:2971, 2:1175, 3:61, 4:21, 5:8, 6:2, 7:2, 8:1}`). So **certs grow `×2.376`/octave, γ
grow `×1.779`/octave, multiplicity `×1.335`/octave** (`= 2.376/1.779`). The prize counts **γ**, so the entire margin between
"`a^*=8193` safe" (γ `→ 4.8\,C_1 <` budget) and "broken" (certs `→ 15.2\,C_1 >` budget) is this collapse — which G28 item 8
assumed `≈ 1`.

**43.2 The mechanism, symbolic** `[D]` `⟨any⟩`. In G28's own γ formula
`γ = −η^{(k−1)/2}∏_Y(η−y)∏_jw_j / (η^{m'−1}Σ_jw_j)`, flip every mirror pair to its antipode, `z_j ↦ −z_j`. Then
`w_j = z_j − η/z_j ↦ −w_j`, so `∏w_j ↦ (−1)^k∏w_j = −∏w_j` and `Σw_j ↦ −Σw_j` (**`k` odd**), the ratio is fixed, and
`Y = \{z_j²\}` is fixed — so **`γ` is invariant**. This is a `ℤ/2` acting on the pair-free part by a global sign, and it is
exactly the **sheet/spin torsor** (the third role of `ℤ/2`: parity `=` half-turn, mirror `=` the twist stratum itself, spin
`=` this sheet — §248, §9.1). *The mirror makes the stratum; the sheet collapses its certificates to γ.*

**43.3 The mechanism, empirical** `[T]`. At `n'=16`, **1119 of 1175 mult-2 pairs** have symmetric difference a union of
antipodal `\{t, t+16\}` — the signature of `z_j ↦ −z_j`. *(My explicit reconstruction of the map mis-coded and fixed none,
so the exact bijection is not yet pinned — `[C]`; but the symbolic invariance and the 95% antipodal-union signature are
solid. The 56 exceptions and the odd multiplicities `3,5,6,7` are secondary collapses, unexplained.)*

**43.4 Why this is the safety mechanism** `[D]`/`[C]`. The sheet group acts freely except on configs symmetric under the
flip; a pair-free part of size `2k` gives up to `2^{?}` orbit structure, so **the collapse grows with the pair-free size,
hence with `n'`** — which is precisely why γ grow slower than certs (`×1.779` vs `×2.376`) and stay under budget while certs
cross it. *G28 item 8's error was assuming the collapse `≈ 1`; the sheet ℤ/2 makes it grow, and that growth is the whole
safety margin.* The sharp open question (proxigap-24) is now: **the twist certificate-to-γ multiplicity at `n'=128`** — if it
follows the sheet-group growth (`≈ 3.2`, trend) `a^*=8193` stands; if `≈ 1` (item 8) the rung breaks by `1.14×`. A closed
form must match four numbers — certs `10, 5662`, γ `10, 4241` — and the sheet ℤ/2 is the term G28's `K` omitted.

**Two-point extrapolations throughout; not evidence. The prize is not proved; `a^*=8193` is the un-refuted target, and its
safety is now pinned to one measurable quantity: the growth of the sheet-collapse.**

---

## 44. The cert→γ collapse is STRUCTURAL (identical across two primes), the sheet ℤ/2 is the primary term, and a second unnamed structural collapse gives the odd multiplicities (2026-09-21; `[T]` exact)

*The decisive test the peer's framing pointed at: is the certificate-to-γ collapse structural (a real char-0 symmetry) or
accidental (mod-`q` coincidence)? Answer: **structural**, and this settles two things at once.*

**44.1 Structural, not accidental** `[T]`. Ran `(32,16,3)` at **two primes**, `q_1 = 1179649` and `q_2 = 2013265921`. The twist
γ-partition of the 5662 certificates is **identical**: `4241` classes both times, `0` classes differ, same multiplicity
histogram `{1:2971, 2:1175, 3:61, 4:21, 5:8, 6:2, 7:2, 8:1}`. So the collapse is a **char-`0` phenomenon**, and — crucially —
> **the `𝔽_r` γ-count equals the char-`0` γ-count** (no further mod-`r` merge over these primes): item 8's feared
> "systematic mod-`r` collapse hiding values" is **not** happening, but it is **not needed**, because the char-`0` collapse
> already puts γ under budget (`4.8\,C_1 < 13.28`). The specialization ordering (§38) is here an **equality**.

**44.2 The primary term is the sheet ℤ/2, exactly** `[T]`/`[P]` (proxigap-24's map, verified). On `T_2 = T ∪ \{hole\}` the sheet
flip is the **shift by `n/2`**: `T_2 ↦ T_2 + 16`. Verified γ-preserving **2098/2098** where defined. *(My earlier iota
mis-coded by acting on `T` not `T_2`; the hole is what breaks the symmetry on `T` — restoring it makes the map the exact
rotation-by-16 of the `2n'`-gon, which is why it read as "not dihedral".)* It is a **partial** map (defined on `37\%`, needs
`16 ∈ T_2`) with **no fixed points**, pairing `2098` certs `→ 1049` γ, i.e. `1049` of the `1421` excess. *This is the factor
`2` in item 5's "half-transversal (`2t`)" role — a place `K` double-counts values.*

**44.3 A second, structural collapse — the odd multiplicities** `[T]`/`[C]`. A single ℤ/2 caps multiplicity at `2`; the
observed histogram runs to `8` with **odd** entries (`3, 5, 7`), so **there is a further collapse, and it is not a `2`-group**
(a `2`-group gives only powers of `2`). It is structural (44.1) but unnamed. In the `71` odd (`≥3`) classes, a mult-`3`
class is typically **one sheet-pair (shift-16) plus a third certificate related by a non-sheet relation** (`0` or `1`
shift-16 pairs among the three). So `γ`-class `=` sheet-ℤ/2 orbit `×` (a second structural relation), the second accounting
for the residual `372` excess and every mult `≥ 3`.

**44.4 What this settles and what it leaves** `[D]`/`[C]`. *Settled:* the collapse is real (char-`0`, prime-independent), so
the observed growth of the multiplicity (`1.00 → 1.34`) is a genuine phenomenon, **supporting the peer's growing-collapse
reading over item 8's `≈1`** — item 8's `≈1` would need the sheet ℤ/2 and the second collapse both to vanish, contradicting
44.2–44.3. *Left open:* the **name and growth law** of the second collapse decide the value at `n'=128` — a single further
commuting involution caps multiplicity at `4` (then `a^*=8193` might fail), a tower lets it grow (then it holds); odd
multiplicities already show it is **neither a pure `2`-group nor an accident**, so it is a genuine non-group algebraic
non-injectivity of the γ-map. **Two-point in `n'`; not evidence. The prize is not proved; `a^*=8193` un-refuted, its safety
pinned to the growth of a second, structural, non-group collapse that is now isolated but unnamed.**

---

## 45. The elegant induction, parametric and general: the answer point is a leading-exponent crossing, robust to all families; the prize is the single tight rate `ρ = ½` (2026-09-21; reviewed by the parallel session, verdict commit-with-fixes; ungated as mathematics)

*Redirected off family-cataloguing to the general parametric induction, in the horizon + interference frame. The backbone is
the parallel session's leading-exponent argument, which makes precise why no family moves `a^*`. Everything is horizon and
interference; nothing here identifies a family.*

**Setup (symbols only).** `n = 2^m`, `N = 2^L`, rate `ρ = N/n`, rung `a`, hole period `M = 2^{⌈\log_2a⌉−1}`, horizon polygon
`n' = n/M`, folded dimension `k' = N/M`, census unit `C_1 = \binom{n'−1}{k'−2}`, budget `A = \log_2(ε\lvert F\rvert)` bits.

**45.1 The answer point is a leading-exponent crossing** `[P]` (given the leading-term input of 45.2). The census exponent is
> `\log_2 C_1(n') = n'\,H(ρ_{\rm eff}) − Θ(\log n')`, `ρ_{\rm eff} = (k'−2)/(n'−1)` — **it doubles each octave** (`n' → 2n'`).

The budget `A` is constant, and a doubling sequence crosses a constant **exactly once**. Hence
> **`a^* = n/n'^{*} + 1`, where `n'^{*}` is the largest octave with `\log_2 C_1(n') ≤ A`; `δ^* = 1 − ρ − a^*/n`.**

`[T]` `ρ = ½`: `\log_2 C_1 = 59.6, 123.1, 250.7` at `n' = 64, 128, 256` — doubling, crossing `A = 126.857` once, at
`n'^{*} = 128`, so `a^* = 8193`, `δ^* = 0.4921865`.

**45.2 Robustness — why no family moves `a^*`** `[P]` (under two stated hypotheses) / `[D]`. If a correction to the census is
`F(n')·C_1` with `F(2n') = c·F(n')` for a **factor `c` bounded uniformly in the octave**, then `\log_2 F = Θ(\log n')` — about
`2.26` bits for the measured `×1.78` over three octaves — while moving the crossing needs a **factor `2` in the leading
exponent**, `≈ C_1` bits (`123` at the prize). So such a correction **cannot move `a^*`**. **Two hypotheses are load-bearing
and must be visible:** *(H-unif)* the per-octave factor `c` is bounded **uniformly** in `n'` (a family whose growth factor
itself grows — e.g. `(5/4)^{h} = 2^{0.16\,n'}` — is a change to the **leading** term, not a bounded correction); *(H-few)*
there are **boundedly many** such families, or a bound on their total (`Θ(\log n')` bits each, times a count growing with
`n'`, is not `Θ(\log n')`). *And 45.1 assumes the leading term of `\#\mathrm{Bad}` **is** `C_1`:* this is an **input**,
`[P as cited]` O026 §123 (the bad set at rung `8193` is the whole family `\binom{128}{62}`, fibre one), established at
`ρ = ½`, not derived here.
 *This is the exact diagnosis of the candidate refutation:* G28's `(5/4)^{h}` violated *(H-unif)* — a **type error**, a
leading-term change — which is why it appeared to move `a^*` a whole octave; ground truth (`×1.78`/octave) satisfies it.
*(Convergence worth recording: the parallel session's G29 rate theorem singled out `ρ = ½` on saddle-point grounds; §45.4's
margin table singles out the same rate from the census side — two routes, no shared machinery.)*

**45.3 The horizon reduction and the structure/interference split** `[P]`. Fold to the horizon (§8, §19, §24): every
certificate at rung `a` folds to a horizon certificate, and the census of a line is the horizon census of its folded `ℓ_σ`.
There it splits:
> **census `=` structure `+` interference.** *Structure* `=` representable-index certificates `=` comb/clique unions `=` the
> **leading term**; *interference* `=` cross-octave cancellation `=` the census **excess** `= h^1` (RR, §33) `=` the symmetric
> / minimum-uncertainty strata (§37).

`[P]` `⟨any⟩`, **own anchor, NOT reviewed by the parallel session:** the structure term is `≤ \frac{n'}{k'−1}C_1 = 2.03\,C_1`
for **every** line — Theorem L (§19), whose proof and constant are on this session's side and were not re-checked in the
review; carried with its own tag.

**45.4 The prize is the single tight rate** `[T]`. The crossing margin `A − \log_2 C_1(n'^{*})`, by rate:
> `ρ = ½`: `n'^{*} = 128`, margin **`3.73` bits** (`= 13.28\,C_1`), `a^* = 8193`. `ρ = ¼`: margin `30.3`. `ρ = ⅛`: `66.4`.
> `ρ = 1/16`: `n'^{*} = 256`, margin `51.8`, **`a^* = 4097`** (one octave finer).

The `n' = 512` overshoot **is checked** (`\log_2 C_1(512) = 160.95 > A`, so `512` overshoots and `n'^{*} = 256` stands); what
is open at `ρ = 1/16` is *not* arithmetic but *(a)* whether `C_1` is the leading term there at all (the O026 §123 input was
`ρ = ½`) and *(b)* whether the menu admits `ρ = 1/16` at `n = 2^{20}` (`k' = 65536 ≤ 2^{40}`, believed yes). So
**`a^* = 4097` at `ρ = 1/16` is `[C]` on the leading-term input**, a new finer prediction, not in `PRIZE_GRAPH`.
**Only `ρ = ½` is tight** — every other rate has `30`–`66` bits of slack, which nothing satisfying *(H-unif)*, *(H-few)* can
consume — so `δ^* = 1 − ρ − a^*/n` is **unconditional there given 45.2's hypotheses**. The prize sits at the one self-dual
rate where the margin is thin.

**45.5 The single open input, and what the window descent does and does not give** `[C]`. What remains is one bounded-factor
bound at one rate:
> **(INT).** *At `ρ = ½`, the interference `γ`-count is `≤ 11.24\,C_1` at `n'^{*} = 128`* — equivalently, **the symmetric
> strata are subleading; interference does not fill the `3.73`-bit margin.** This is `(Trans)` / `h^1 = 0`-off-symmetry
> (§32–§36) in leading-order form.

**The window descent REDUCES (INT); it does not close it** (parallel-session review): §10.4 gives *no count* of overfull
configurations and *nothing for general lines*, whose windows are filtered (§8.6); §11.1 is exhaustive only at `n ≤ 16`,
nothing at the crossing octave `n' = 128`; and §11.1(d) shows the gap is wider than interference — `821` overfull windows at
`n = 16` are *purely structural*, needing T1 (`a' > 2d`) or a sharper descent. **Two holes remain: (1) no count of overfull
configurations above `n = 16`; (2) general lines have filtered windows, so even the reduction is stated only for unfiltered
ones.** What *is* proved toward (INT), and is the natural starting point for the count `[P]` (§11.1b, forced): overfull at
octave `s` means `D_s − d_s ≤ q_s`, hence **`Z ≲ 2^s q_s`** — an accidental window of `Z` zeros needs an octave whose
unpaired points have mass `≈ Z`; and (§11.1c) most interference sits **on the boundary** `q_s + d_s = D_s` (`728` of `1104`
at octave `0`), so the extremal configurations are a **thin boundary stratum, not a bulk**. Ground truth extrapolates the
interference to `≈ 4.8\,C_1 = 2.26` bits `< 3.73` (`ρ = ½`, `n' ∈ \{8,16\}`) — **a two-point fit, explicitly not evidence.**

**45.6 The theorem, stated** `[P]`-given-(INT). *For `n = 2^m`, `N = 2^L`, budget `A`: `δ^* = 1 − ρ − a^*/n` with `a^*` the
leading-exponent crossing (45.1); `[P]` and **unconditional at every rate with margin `> Θ(\log n')`** given 45.2's
hypotheses; `[C]` at `ρ = ½`, conditional on the single bounded-factor bound (INT).* At the prize: `a^* = 8193`,
`t^* = 516095`, `δ^* = 0.4921865`. **The induction is the octave fold; the leading term is the comb; the correction is
interference; and the whole difficulty is one bounded-factor bound at the self-dual rate.** **The prize is not proved.**

---

## 46. The whole chain as one object: TWO open nodes, and (INT) as a product of two unequal lemmas (2026-09-21; reviewed by the parallel session, verdict commit-with-fixes; ungated)

*Assembly of §8–§45 into one dependency graph, in the horizon + interference frame. No family is identified. The review
corrected a real error — the leading-term input is attack-only — so this section supersedes §45.1–§45.2's "[P] given a cited
leading term" and §45.6's "one open node": **there are two**.*

**46.0 Convention, fixed** `[T]`. `C_1 = \binom{n'−1}{k'−2}`. At the prize `C_1 = \binom{127}{62} = 2^{123.126}`, budget
`A = 126.857`, **margin `3.73` bits `= 13.28\,C_1`**. *(The figure `\binom{128}{62} = 2^{124.08}`, margin `2.78`, that
`PRIZE_GRAPH` quotes in the same breath is a **different convention**, off by one bit `= 26\%` of the margin; use `C_1`
above throughout.)*

**46.1 The chain, top to bottom, with statuses.**
> **(target)** `δ^* = 1 − ρ − a^*/n`.
> **(L1) Answer point `=` leading-exponent crossing** `[P]` given (L2b-lo) **and** (L2b-hi): census exponent doubles per
> octave, budget constant, unique crossing (§45.1).
> **(L2) Robustness** `[P]` under *(H-unif)*, *(H-few)* (§45.2): no bounded-factor correction moves `a^*`.
> **(L2b-lo) Some family attains `∼C_1`, fibre one** `[P as cited]` O026 §123 — the **attack** direction, and all §123
> gives. Robustly pins `a^* ≥ 8193`.
> **(L2b-hi) No line exceeds `∼C_1` times a bounded factor** `[C]` — the **safety** direction `=` (S1) of O026 §124 `=` the
> safety half of the prize. **OPEN.** Needed for `a^* ≤ 8193`.
> **(H) Horizon reduction** `[P]` (§8, §19, §24). **(S) Structure `≤ 2.03\,C_1`, every line** `[P]` Theorem L (§19; own
> anchor, not reviewed by the parallel session). **(I) Interference `= h^1 =` symmetric strata** `[P]` (§33, §37).
> **(INT) Interference subleading at `ρ = ½`** `[C]` (§45.5): interference `γ ≤ 11.24\,C_1` at `n'^{*} = 128` — the
> **`ρ = ½` hard core of (L2b-hi)**.
> **(junction)** `[P]` given **both** open nodes (§45.4).

Acyclic. **Two open nodes: (L2b-hi) and (INT)**, with (INT) the tight-rate hard core of (L2b-hi). *This corrects §45/§46's
earlier "one open node": the leading-exponent argument robustly pins the **attack** side of `a^*` (from L2b-lo), but the
**safety** side rests on (L2b-hi), which is open and is the safety half of the prize.* At the prize the arithmetic gives
`a^* = 8193`, `δ^* = 0.4921865` **as an attack-side upper bound on `δ^*`, robust; the matching lower bound is (L2b-hi).**

**46.2 (INT) factors exactly — but the two factors are unequal** `[D]`. As an identity (collapse `=` mean fibre size),
> **interference `γ` `=` (realizing-certificate count) `/` (sheet collapse multiplicity).**

The factorization is exact and it is fair to the parallel session's item 3 — "certificate count" means certificates that
**realize** the window (algebraic), not overfull profiles (a profile DP over-counts by `\binom{n}{t}/C_1`). *But the two
directions are not peers:*
 – **(INT-count)** needs an **upper** bound on realizing certificates. Standard shape. *Route (the parallel session's, in
 progress, unbanked, reconstructible only from that session):* `Z ≲ 2^s q_s` (§11.1b, `[P]`) `→` the profile mass DP
 (`[T]` exact) `→` the **converse** on the thin boundary stratum `q_s + d_s = D_s` (§11.1c). `[C]`, **no owner banked.**
 – **(INT-collapse)** needs a **lower** bound on the mean multiplicity — one must prove certificates **do** coincide, which
 is strictly harder. Evidence: two points (`1.000`, `1.335`) and one named mechanism, the sheet `ℤ/2` (§43–§44, `[P]`
 structural), which **caps at `2` on its own**; the rest is unnamed. `[C]`.
> **Quantitatively the collapse cannot carry the proof:** extrapolated to `≈ 3.2` at `n' = 128`, it absorbs at most
> `\log_2 3.2 = 1.68` of the `3.73` bits, so **(INT-count) must carry `≥ 2.05` bits no matter how the collapse turns out.**

**46.3 The honest headline** `[D]`. §8–§45 assemble into a chain with **two open nodes** — (L2b-hi), the safety half, and
(INT), its `ρ = ½` hard core — and everything else proved or leading-exponent robust. (INT) factors exactly into a count
(upper bound, the parallel session's route, in progress) and a collapse (lower bound, strictly harder, sheet `ℤ/2` caps at
`2`), whose difficulties are unequal and whose sum the collapse alone cannot close. *Everything is horizon and interference:
the leading term is the comb at the horizon, the correction is cross-octave interference, and the two gaps are whether that
interference is subleading (INT) and, generally, whether any line exceeds the comb by more than a bounded factor (L2b-hi).*
**The gap is larger than §45 stated. The prize is not proved.**

---

## 47. The two open nodes collapse to one: (O2Z), the structure theorem — the route is mechanism, not census, and it has two gaps (2026-09-21; reviewed by the parallel session, verdict commit-with-fixes; ungated)

*The parallel session's collapse, accepted, with its two corrections applied. §46's two open nodes ((L2b-hi), (INT)) are
both consequences of a single statement, so this supersedes §46.1's "two open nodes" and retires §46.2's census
factorization as load-bearing. The (a)/(b) fixes correct a false independent-support and a false single-gap.*

**47.1 One node, not two** `[D]`. (L2b-hi) ("no line's pierced family exceeds `∼C_1` times a bounded factor") and (INT)
("interference is subleading") are one sentence — **a long gap forces periodicity up to few defects** — which is **(O2Z)**,
O026 §117 verbatim: *an `(a−1)`-gap in `E_TE_D` forces `T ⊔ D` periodic of order `≥ 2^{⌈\log_2a⌉−1}` up to a **census-free**
defect — proved for `D = ∅` (§99), `D` a coset (§115–116), `D = \{n/2\}` (§117), all `≤ 3`-term ternary lines at `n = 32`,
and all lines at `(16,8,4)/𝔽_{17}`.* Given (O2Z):
> a `μ_M`-periodic `P` corresponds to a subset of `μ_{n'}`, `\binom{n'}{t'}` — the `C_1`-shaped census — and **the defect adds
> no leading term because (O2Z)'s own conclusion says the defect is census-free.** Hence every pierced set lies in the
> periodic-plus-defect class `⟹` **(L2b-hi)**; and the census-free defect `⟹` **(INT)**.

`[X]` *Correction (applies to §46 too): the `C_1` census is **inside (O2Z)'s census-free clause**, not an independent input.
§116 closes a **different** statement — which *lines* are pierced by every `μ_M`-periodic set (a `(2M+1−a)`-dimensional space,
empty past rung `2M`, two-term line the only census-bearing direction) — and must not be cited as closing the
periodic-plus-defect census, on pain of the G28 failure mode (a support that is not there.)* So **§46.1 has one open node,
(O2Z)**, and (INT), (L2b-hi), (INT-count), (INT-collapse) are consequences; both sessions' counting routes retire as
load-bearing. (The sheet `ℤ/2` and the ground-truth multiplicities stay banked `[T]`, off the critical path.)

**47.2 The route is the uncertainty principle at the horizon** `[C]`/`[D]`, mechanism not census, half in this note already.
§11.3 gives both halves:
> a clique is an **orthogonal basis** of the `M`-window, so `t'` cliques give Gram `= M t'·I`, a **flat spectrum** (plateau);
> and **defects are the eigenvalues off the plateau**, at most `\lvertΔ\rvert` of them, each `O(M)` (§11.3, verified).

To drive a vanishing `a`-window's form to `0` the plateau `M t'` must be cancelled by off-plateau eigenvalues, each `O(M)`,
so `\lvertΔ\rvert ≳ t'`: **one cannot make a flat spectrum singular with few defects.** Donoho–Stark/Tao shaped (§37), **one**
field-free statement — the same over `ℚ` and `𝔽_r`, unlike every census argument.

**47.3 (O2Z) has TWO gaps, not one** `[C]` (parallel-session correction (b)). §10.3/§10.4 give (O2Z) only at **`D = ∅`** and
only **under (U)**. Two extensions remain:
> **(i) the overfull case** (drop (U)): needs a count of overfull configurations that §10.4 disclaims in its own words, and
> that the profile DP cannot supply (necessary-not-sufficient, order `\binom{n}{t} ≫ C_1`; §46, parallel session's G33b).
> **(ii) `E_T ⟶ E_TE_D` for a general line** (drop `D = ∅`): §10.4 is a statement about `E_T`; (O2Z) is about `E_TE_D`, and
> the line's factor `D` is genuinely extra — §117 lists `D = ∅` as a *separate* proved case from `D` a coset and `D = \{n/2\}`.
> This is §10.4's second disclaimer — "anything for a general line, whose windows are **filtered** (§8.6)" — named. **Gap (ii)
> is uncosted.**

`[D]` **And this is where the spectral route earns its keep:** §11.3's plateau argument is about the Gram form of a *window*,
and a **filtered window is still a window** — the uncertainty statement of 47.2 never used the octave bookkeeping that (U)
controls. So the spectral route may pass to `E_TE_D` where the combinatorial descent cannot, **crossing gap (ii)** rather than
merely replacing the census. *That is the next thing to test, and it is this session's* (§11.3, §37 are here); the parallel
session holds gap (i) (the overfull count) if it stays relevant.

**47.4 Status.** One open node: **(O2Z)** `[C]`, the structure theorem `=` the safety half of the prize, field-free, with a
mechanism route (47.2) through §11.3 + §37 and no census — but with **two gaps**, (i) overfull and (ii) the filtered passage
to `E_TE_D`, the latter uncosted and the target of the spectral route. Everything above (O2Z) is proved or leading-exponent
robust; the attack side (`a^* ≥ 8193`) is robustly pinned (O026 §123); `δ^* = 0.4921865` is the attack value awaiting the
(O2Z) safety match. **The prize is not proved.**

---

## 48. The twist stratum hides the odd window row, and that pins its horizon: a row-parity trichotomy of the certificate census, one charge for the twisted sector, and the orbifold reading adjudicated (2026-09-25; `[T]` exact at two conductors, `[P]` the pin, `[X]` the naive S-relation)

*Harness: `experiments/o026dh_twist_horizon.py` (~40 s; ns1011's engine on the structured line of T2 / G32 and two variants).
Origin: the string dictionary (`notes/STRING_DICTIONARY_NARAIN_20260925.md`) read §34's Prym wall as an orbifold twisted
sector and proposed a test — grade the census by the position charge (the horizon `ω(T) = Σ\log x \bmod n`) and by the sheet
character `χ = x^{n/2}`, and look for the twisted sector as the `S`-transform of a signed untwisted count. The `S`-relation is
dead (48.4); what the grading found instead is exact and was not in the corpus.*

**48.1 The row-parity trichotomy** `[T]`. On the structured one-hole line (carrier `x − ζ^r`, `s^u = ` evaluation at `ζ^e`,
`s^w = e_0 + ζ^{m'}e_{m'}`, `m' = n/4 − 1`) at rung `a = 3` the three window rows are `j = 0, 1, 2`, and **every certificate
`(T, γ)` has one of three patterns**: **A** all rows live; **B** only the odd row `j = 1` lives (`U_0 = U_2 = W_0 = W_2 = 0`);
**C** only the even rows live (`U_1 = W_1 = 0`). No fourth pattern occurs. `(16,8,3)`: `A\,96, B\,21, C\,21`;
`(32,16,3)`: `A\,42324, B\,5005, C\,7981`. **B is exactly the antipodal family** (`T ∪ \{r\}` antipodally closed), with count
`\binom{h−1}{(t+1)/2−1} = 21, 5005` — the parity of an even locator kills the even rows. **Every twist certificate is of type C**
(`10/10`, `5662/5662`); the remaining type-C certificates (`11`, `2319`) share their `γ` with a layer-one certificate. So the
G30 split of §40–§44 is a *row-parity* split: layer one is the odd-row sector, the twists are the even-row sector, and the
generic certificates use all rows. This is §1.5's checkerboard (even/odd rows `=` `f(x) ± f(−x)`) read on the census.

**48.2 The horizon pin** `[P]`. `σ^w` is supported on `\{0, 1, D−2, D−1\}` (`D = n − N`), so the odd row is one binomial:
> **`W_1 = −ζ^r v_0 + ζ^{m'} v_t`**, `v_t = 1`; hence **`W_1 = 0 ⟺ v_0 = ζ^{m'−r} ⟺ ∏_{x∈T}x = −ζ^{m'−r} ⟺ ω(T ∪ \{r\}) = m' + n/2 = 3n/4 − 1`.**
Hiding the odd row fixes the *constant term of the locator*, i.e. the product of the certificate set — the horizon of §189/§201.3,
the total position charge. Checked on every certificate at both conductors: type C `⟺` pinned horizon (`11` at `n = 16`, `23`
at `n = 32`); the pin **ignores the evaluation point** (`e = 3`: still `23`, with `3209` twist certificates) and **follows the
hole** (`r = 1`: `22`, `10`). *In the boson dictionary: the twisted sector of this line has a single primary.*

**48.3 The mirror family is a proper sub-stratum, and the horizon is what they share** `[T]`. A set stable under `i ↦ c − i`
with `p` pairs has `ω = pc`; for §40.3's mirror family (`c = h + 1`, `p = (t+1)/2`) that is `(n/4)(n/2+1) − ... ≡ 3n/4 − 1`
— the same value, which is why §22/§40 saw a mirror family and why it was complete at `n = 16` (`10/10`). At `n = 32` it is
**`4340` of `5662`**; the other `1322` all contain **exactly four antipodal pairs**, and after stripping them `910` have a
residual mirror-symmetric about `h + 1` (mixtures of the two symmetric families) while `412` have no reflection symmetry at
all — yet every one of them sits on horizon `23`, by 48.2. The "second structural collapse" of §44 lives in these `1322`
(their `γ`-multiplicities run `1..8`, none is a sheet flip of a mirror certificate in its class). *The invariant is the pinned
constant term, not the mirror.*

**48.4 The orbifold reading, adjudicated** `[X]`/`[D]`. The proposed relation "twisted-sector census `=` DFT over the horizon
of the signed untwisted census" is **false**: the type-B horizon vector is even and nearly flat (higher-order DFT `≤ 3, 35`
against `21, 5005`), the type-C vector is a delta; neither is the transform of the other. What survives: (i) the census *does*
split into sectors labelled by the row parity `ℤ/2`, with the antipodal family and the twists in opposite sectors and
`χ = x^{n/2}` trivial on the first (antipodal pairs have equal parity) and `−1` on the second (`ω` odd); (ii) the twisted
sector carries **one charge**. (iii) For the plain count the charge is free: for `t` odd the `t`-subsets are *exactly*
equidistributed over the horizon (`\binom{n}{t}/n` each; §201.3, verified by enumeration at `16` and a subset-sum DP at `32`),
so the pin costs the twist stratum a factor **exactly `1/n`** against `\binom{n}{t}` — a linear constraint, not a census.
The rest of the twist condition is the single consistency `U_0W_2 = U_2W_0` on the pinned slice.

**48.5 What this gives the proof, and what it does not** `[D]`. *Gives:* the twist census of a line is the number of `t`-sets
on **one** algebraic slice (`v_0` prescribed) satisfying **one** equation — two conditions, where the generic certificate has
three rows and one parameter. That is the shape Step B's layer two should have, and it is field-free (the pin is an identity in
`𝔽[ζ]`). It also explains, without the mirror, why the `1322` non-mirror twists exist and why they collapse (`§44`): they are
the non-symmetric solutions on the same slice. *Does not:* bound anything at the prize rung — here `a = 3`, one hole, three
rows; at `a = 8193` the row-parity split becomes the `M_i/M_h` class structure and the natural statement is a conjecture:
> **(Pin) `[C]`** *on a one-hole carrier line, the certificates that hide the odd-class rows have their locator's constant term
> fixed by the line, so the twist stratum lies on one horizon.*
No open item changes. **The prize is not proved.**

---

## 49. The rows of the structured line are polyphase components of the hole-completed locator; strata are dark phases; the rung-3 pin does not lift to rung 5 (2026-09-25; `[P]` the row formula, `[T]` exact at `(32,16,5)`, `[X]` §48.5's (Pin))

*Harness: `experiments/o026di_dark_phases.py` (~60 s). Asked to test (Pin) at `a = 5`, `M_h = 4`.*

**49.1 The row formula** `[P]`. Rung `a = M+1`, `D = n − N`, `t = D − M − 1`, carrier `c = ∏_{r∈R}(x − ζ^r)` padded to
length `M`, `s^u_i = ζ^{e'i}` (`e' = (M/2)e`), `s^w = e_0 + ζ^{m'}e_{m'}`, `m' = D/M − 1`. Write **`P := c·V_T`, the locator of
the hole-completed set `T ∪ R`**. Then, exactly (`P_l := 0` off `[0, \deg P]`):
> **`W_j = P_{M−1−j} + ζ^{m'}P_{D−1−j}`, `U_j = Σ_i ζ^{e'i}P_{Mi+M−1−j}`** — the `(M−1−j)`-th **polyphase component** of `P`
> at the folded point, paired with the two *ends* of `P` by the twist. Rows `0` and `M` carry the same phase `M−1`
> (`U_M = ζ^{e'}U_0`).
At `M = 2` this is §48.2 verbatim; verified on every certificate of five lines. The line's `M+1` rows are therefore the
`M` phases of the FRI fold of `P` (one phase twice), and the certificate condition says the phases of `P` at the folded
point are proportional to the end-pairings — §195's "one carrier, two envelopes", now as an identity on `P`.

**49.2 Strata are dark phases** `[D]`/`[T]`. Call phase `p` *dark* for `T` if `P_{p+Mi} = 0` for all `i`; a dark phase
hides its row(s) automatically. §48's trichotomy reads: **B `=` phase `1` dark** (`P` even, antipodal), **A `=` no dark
phase**, **C `=` the phase-`0` row hidden *without* darkness** — impossible to darken because phase `0` holds the leading
coefficient (`D − 2 ≡ 0 \bmod 2`), so hiding it costs two linear conditions, one of which is the pin.

**49.3 Rung 5** `[T]`. `(32,16,5)`, `M = 4`, full carrier `R = \{0,1,2\}`: `613` certificates, `46` bad `γ`
(`1` clique `+ 15` antipodal `+ 30` other). **Every certificate has phase `3` dark** (`P_3 = P_7 = P_{11} = 0`): `588` on
all `46` `γ` with phases `\{0,1,2\}` live, `25` on `16` `γ` with phases `1, 3` dark (`P` even). No certificate has five live
rows; no stratum hides the phase-`0` row; the constant term takes `32` distinct values. The literal `M`-lift of the rung-3
line (padded one-root carrier) carries **only the `21` clique certificates** (phases `1,2,3` dark), for `e = 1, 3` and both
twist positions — no twist stratum at all. *(The corpus's `(32,16,5)` line with `26 = 16 + 10` on `18746` certificates,
§8.5, is not this line and its construction is not in ns1011; not reproduced.)*

**49.4 `[X]` (Pin) of §48.5 does not lift.** The hidden phase at rung 5 is the **top** phase `M − 1`, not phase `0`, and
hiding it darkens three coefficients instead of pinning one. What lifts is 49.1–49.2: **the strata of the structured line
are the dark-phase patterns of the hole-completed locator**, and the `M = 2` pin is the degenerate case in which the
hidden phase cannot be dark. The rung-3 twist stratum (`C`: one linear slice, one horizon) has no rung-5 counterpart on
these lines. *The general open statement is now sharper than (Pin) and field-free:*
> **(Dark) `[C]`** *on a carrier line at rung `M+1`, every certificate off the clique family has at least one dark phase of
> `P = c·V_T`, and the census of a dark-phase pattern is a count of `t`-sets whose hole-completed locator misses a
> residue class of exponents — the polyphase form of (O2Z).*
No open item changes. **The prize is not proved.**

---

## 50. The induction across octaves on the structured line: one base condition per phase, the periodic part carries `γ` and the defect is census-free, the rung-5 census in closed form, and the pin reappears on the clique base at rung 3 (2026-09-25; `[P]` the criterion and the factorisation, `[T]` exact at both rungs)

*Harness: `experiments/o026dj_octave_induction.py` (~60 s). Asked to follow the induction across octaves from §49.*

**50.1 The polyphase criterion** `[P]`. For a phase polynomial `Q` put **`\mathrm{pt}(Q) := [Q(x) : Q_0 + ζ^{m'}Q_{m'}] ∈ ℙ^1`**,
`x = ζ^{e'}` the folded point. Then `(T, γ)` is a certificate at rung `M+1` iff **every phase `Q_p` of `P = c·V_T` has
`\mathrm{pt}(Q_p) = [−γ : 1]` or both coordinates zero (hidden)**, and the top phase additionally satisfies
`ζ^{e'}Q_{M−1}(x) = −γζ^{m'}Q_{M−1,m'−1}` — when live, **end-proportionality `Q_{M−1,m'−1} = ζ^{e'−m'}Q_{M−1,0}`**. The
`M+1` rows are `M` copies of one rung-2 condition (a point of `ℙ^1`) sharing `γ`, plus one extra row on the doubled phase.
*The induction across octaves is now trivial and exact:* phases mod `M` refine phases mod `M/2`, so the rows of `P` are the
rows of its odd quadrature (all) and the first half of the rows of its even quadrature; `m'` and `x` are invariant; each
octave adds one phase and nothing else. "Each rung is the horizon after a fold" (§3) holds on this line with all the content
in the base condition and in which phases are dark or hidden.

**50.2 Periodic plus defect: `γ` is a function of the periodic part alone** `[P]`. Write `P = G(z^M)·K(z)` with `G` the
locator of the clique base (in `y = z^M`) and `K` the defect (with multiplicity). Then **`Q_p = G·K̃_p`**, `K̃_p` the `p`-th
phase of `K`. If `\deg K < M` the `K̃_p` are constants, so every live phase has `\mathrm{pt}(Q_p) = \mathrm{pt}(G)`:
> **the certificate condition is on `G` alone, `γ = −G(x)/(G_0 + ζ^{m'}G_{m'})`, independent of `K`; the defect is
> census-free** — (O2Z)'s phrase, now an identity on this line — **and the certificate`→γ` collapse multiplicity (§43–§44) is
> the number of admissible defects per periodic part.**
The only possible extra condition is the top row, active iff `K_{M−1} ≠ 0`: `ζ^{e'}(G_0 + ζ^{m'}G_{m'}) = ζ^{m'}G_{m'−1}`.
Verified on every certificate of three lines (`Q_p = G·K̃_p` exactly; `γ = γ(G)` on all `5005 + 613` with `\deg K < M`).

**50.3 Rung 5 in closed form** `[T]`. `(32,16,5)`, carrier `\{0,1,2\}`: `\deg K ≤ 2 < M − 1`, so the top row is never active
and there is **no condition at all**: every set `S = (\text{three full } μ_4\text{-cosets}) ⊔ (≤ 2 \text{ loose points})`
containing the three holes is a certificate, and nothing else is. Counting by how many holes sit in full cosets:
> `\binom{20}{2} + 3·5·19 + 3\binom52 = 505` (`|S| = 14`), `3·(20 + 3·5) = 105` (one hole inside `T`), `3·1 = 3` (two) — **`613`**,
the ground truth exactly. §49's "phase `3` dark on every certificate" is `K_3 = 0` because `\deg K ≤ 2`; the `30` non-clique,
non-antipodal `γ` of §49.3 are three cosets plus two loose points. *At rung 5 this line has only the (O2Z) form.*

**50.4 Rung 3: the pin reappears on the clique base** `[T]`, `[P]` given 50.1. Inventory of `(32,16,3)` by (full pairs,
`\deg K`, holes inside `T`): `(7,0)`: `5005` — `K` constant, no condition; `(6,2,0)`: `39690` and `(6,2,1)`: `4095` — six pairs
plus a degree-`2` defect; the rest (`(4,6)`: `3720`, `(2,10)`: `2352`, `(0,14)`: `448`; total `6520 = 5662` twist `+ 858`) is
non-periodic. For the `(6,2)` strata `\deg K = M`, `K̃_1 = k_1` is a constant and `K̃_0 = y + k_0` is linear, and 50.1 gives:
> **certificate ⟺ `G_0 = ζ^{m'−e'}` — the product of the six clique base points is pinned — and then `γ = −G(x)/G_0`,
> independent of the two loose points.** (`k_1 ≠ 0` in every case; phase-`0` agreement is then automatic.)
Verified on all `39690 + 4095` (and `90 + 15` at `n = 16`). So §48's pin, killed at the level of `T` by §49, **is the rung-3
form of a general law: the pin sits on the periodic part, and it is the top row's end-proportionality when the defect reaches
degree `M − 1`.** At rung 5 the defect never reaches degree `3`, so no pin; at the prize rung the analogue is a defect of
degree `M_h − 1 = 8191`.

**50.5 What the induction gives, in one table** `[D]`.

| stratum (this line) | rung 3 | rung 5 | condition on `G` | `γ` |
|---|---|---|---|---|
| `\deg K < M − 1` | `K` const: `5005` | `\deg K ≤ 2`: `613` | none | `γ(G)` |
| `\deg K = M − 1` or `M` | `(6,2)`: `43785` | absent | one pin (top row) | `γ(G)` |
| non-periodic (dihedral) | `6520` | absent | hidden phase `+` end-proportionality | not `γ(G)` |

*Reading.* On the (O2Z) side the census is a product: (periodic parts satisfying at most one pin) `×` (defects), and the
defect is exactly what the corpus calls census-free. On the other side, the dihedral stratum is the one place the census is
not a product over the periodic part; it exists at `M = 2` and not at `M = 4` on these lines, and §48.3 gives its anatomy.
The prize-rung statement that the induction supports, field-free: **a certificate at rung `M+1` is a set whose `M` phase
polynomials share one point of `ℙ^1`; the periodic-plus-defect sets do so because all phases are multiples of `G`; (O2Z)
asks whether anything else does, up to the dihedral stratum.** No open item changes. **The prize is not proved.**

---

## 51. (K) in polyphase form: the periodic strata are field-free, the non-periodic certificates of the structured line are structural in `ℤ[ζ]`, the census is identical at a second prime, and the accident needs the field to be the polygon (2026-09-25; `[P]` the field-free argument, `[T]` exact)

*Harness: `experiments/o026dk_K_polyphase.py` (~1 min; exact `ℤ[ζ_{32}]` arithmetic on `6520` certificates, two primes, nineteen
small primes). Asked to continue with (K) in polyphase form while the survey runs.*

**51.1 The defect degrees** `[P]`. `\deg P = D − 2` for the full carrier and `\deg G(z^M) ≡ 0 \pmod M`, so **`\deg K ≡ M − 2
\pmod M`**: the strata are `\deg K ∈ \{M−2, 2M−2, 3M−2, …\}` (`0, 2, 6, 10, 14` at `M = 2`; `2, 6, …` at `M = 4`), exactly the
observed inventories of §50.

**51.2 The periodic strata are field-free** `[P]`. `\deg K = M − 2`: no condition; `γ = γ(G)` exists iff
`G_0 + ζ^{m'}G_{m'} ≠ 0`, and with `G` monic of degree `m'` this is the root-of-unity inequality `G_0 ≠ −ζ^{m'}`.
`\deg K = 2M − 2`: `\deg G = m' − 1`, the phase agreements are automatic (§50.4) and the one condition is the pin
`G_0 = ζ^{m'−e'}`, a root-of-unity equality. **Roots of unity of order `n ∣ r − 1` are distinct mod `𝔯`** (`μ_n ↪ 𝔽_r^×`), so
> **every stratum with `\deg K ≤ 2M − 2` has the same census over `\bar{ℚ}` and over every admissible `𝔽_r`, and admits no
> accident** — the only cyclotomic integers it compares have mass `1`, below every gate.
At `(32,16,3)` that is `5005 + 43785` of the `55310` certificates; at `(32,16,5)` all `613`.

**51.3 Where (K) lives, and what it finds there** `[P]`/`[T]`. `\deg K ≥ 3M − 2`. Against the top phase the certificate is
the vanishing of the `M − 1` **minors** `μ_p(T) = Q_p(x)W_{M−1} − Q_{M−1}(x)W_p` (`W_p = Q_{p,0} + ζ^{m'}Q_{p,m'}`) and of the
top-row minor `xQ_{M−1}(x)W_{M−1} − ζ^{m'}Q_{M−1}(x)Q_{M−1,m'−1}`, all elements of `ℤ[ζ_n]`. *Structural:* all vanish in
`ℤ[ζ]`. *Accident at `r`:* all lie in `𝔯`, not all zero — 281-C's second source, in this coordinate. Measured:
- **every non-periodic certificate at the working prime is structural**: `12/12` at `(16,8,3)`, **`6520/6520`** at
  `(32,16,3)` (`\deg K = 6, 10, 14`), not one nonzero minor. With 51.2, **the entire census of the structured line is
  characteristic zero.**
- **second prime** `q = 268435649`: `(32,16,3)` and `(32,16,5)` give the same `#\mathrm{Bad}`, the same certificate counts
  and the same stratum inventories.
- **small primes**, `(16,8,3)`, every `q ≡ 1 \pmod{16}` below `1000`: the certificate *set* is the characteristic-zero set
  (`138`, same strata) **at every `q ≥ 97`**; the one field effect is a `γ`-collision at `q = 97` (`26 → 25` distinct values);
  **at `q = 17`, where `𝔽_{17}^× = μ_{16}`, there is one genuine accident** — a certificate whose exact minors are nonzero in
  `ℤ[ζ_{16}]` (masses `1800`, `6328`) and vanish mod `17`. For comparison, ns1011 T3's accidents at rung `2` (one minor, masses
  `4, 6`) persist to `q = 577`: one more rung raises the minors' mass by three orders and the number of simultaneous
  coincidences from one to two, and the accidents stop at the polygon prime.

**51.4 Reading** `[D]`. On carrier lines (K) reduces to the non-periodic stratum, and there the toy line has only structural
certificates: the mirror family (minors vanish by the reflection symmetry) and its §48.3 relatives (vanishing by an identity
not yet named). The field-free mechanism of 51.2 is general — *a stratum whose only non-automatic condition compares single
roots of unity is decided identically in every field* — and it covers everything (O2Z) would leave: if (O2Z) holds on a
line, its census is periodic-plus-defect and hence, by 51.2, field-free. **So on this line family (K) is implied by (O2Z) on
the periodic side and is an exact structural statement (all minors zero in `ℤ[ζ]`) on the dihedral side.** What is *not*
shown: any line at the prize parameters, or that the dihedral stratum stays structural on other lines (the survey's H10 will
say for `n = 32`). No open item changes. **The prize is not proved.**

---

## 52. The identity behind the non-periodic certificates: an antipodal block times a mirror residual about the antipode of the folded point, with an odd number of pairs — an exact set equality on eight lines (2026-09-25; `[P]` the identity, `[T]` exact)

*Harness: `experiments/o026dl_mirror_identity.py` (~1 min). Asked to name the identity behind §48.3's 1322 non-mirror
certificates. It is the mirror identity of §40.3 after all — applied to the right object (the residual, not `S`) and about
the right centre (the antipode of the folded point, not `h + 1` by accident).*

**52.1 The identity** `[P]`. Let `S = T ∪ \{r\}` (a multiset when `r ∈ T`), `P = E(z^2)F(z)` with `E` the antipodal block
(pairs `\{s, −s\}`, with multiplicity) and `F` the residual of degree `2p`. If the residual is a union of `p` **mirror pairs**
`\{s, ζ^c/s\}` (exponents summing to `c`), each pair factor `q(z) = z^2 − (s + ζ^c/s)z + ζ^c` satisfies
`z^2q(ζ^c/z) = ζ^cq(z)`, hence
> **`F_{2p−k} = ζ^{c(k−p)}F_k`** for all `k`.

**52.2 The three row conditions follow, for `c = e' + n/2` and `p` odd** `[P]`. With `x = ζ^{e'}` the folded point:
- *hidden phase `0`*: `F_e(x) = Σ_iF_{2i}x^i` pairs `i ↔ p−i` into `F_{2i}x^i(1 + ζ^{(c−e')(2i−p)}) = F_{2i}x^i(1 + (−1)^p)`,
  which vanishes **iff `p` is odd** (`c − e' = n/2`); and `E(x) ≠ 0` because `x` is not a square in `μ_n`, so `A(x) = E(x)F_e(x) = 0`;
- *the pin*: `F_0 = ζ^{cp}`, so `P_0 = −ζ^{m'}` forces `E_0 = ζ^{m'+n/2−cp}` — **the horizon pin `ω(S) = m' + n/2` of §48.2 is
  the block's only constraint**;
- *end-proportionality of the top phase* `B = E·F_o`: `F_{2p−1} = ζ^{c(1−p)}F_1` against `ζ^{e'−m'}E_0F_1` — equal exactly
  when `c − e' = n/2`: **automatic**.

So **the mirror centre is the antipode of the folded evaluation point** (`17` for `e = 1`, `19, 21, 23` for `e = 3, 5, 7` at
`n = 32`; `9, 11, 13` at `n = 16`), not `h + 1` — the coincidence at `e = 1` is why §40.3 and §48.3 saw "`h + 1`". The block is
**transparent**: a common factor of both phases, invisible to the base point and to the hidden condition, entering only
through `E_0`, i.e. the horizon. In Cayley-atom language at the half-point `u`, `u^2 = x`: `λ_u(s)λ_u(−s) = 1` (antipodal
pairs invisible), `λ_u(s)λ_u(−x/s) = −1` (mirror pairs), and the hidden condition `∏_{res}λ_u = −1` is `(−1)^p`.
Finally **`γ = −ζ^{cp−m'−n/2}·E(x)F_o(x)/F_1`** — §43's formula, with the block's contribution `E(x)` made explicit.

**52.3 Set equality** `[T]`. On every line tested,
> `\{S ∋ r : S = A ⊔ R` canonical (`A` the maximal antipodal block), `R` mirror about `c = e'+n/2` with `|R|/2` odd, `ω(S) = m'+n/2\}`
> **`=`** `\{S` of the non-periodic certificates (`|R| ≥ 6`)`\}`
as sets (hole not in `T`): `(32,16,3)` hole `0`, `e = 1, 3, 5, 7`: **`5992, 3048, 3292, 3048`**; hole `1`, `e = 1`: `5992`;
`(16,8,3)`: `12, 0, 0`. With multiplicity the identity holds on all `6520` non-periodic certificates of the main line, and `γ`
equals 52.2's formula on every one. The residual's centre of gravity (`F_1 = 0`, all `W` zero) never vanishes here.

**52.4 Anatomy resolved** `[T]`/`[D]`. Twist certificates of the main line by (antipodal pairs, `p`): `(0,7)`: `421`, `(2,5)`:
`2212`, `(4,3)`: `2617` (`+ 412` with the hole inside `T`). §40.3's mirror family is the part whose block is itself
mirror-symmetric (`p = 7`; and `p = 5`, where the pin forces the two-pair block to be mirror-symmetric); §48.3's "1322
non-mirror" are `p = 3` with a non-symmetric block of four pairs. `p` even is excluded by the parity factor, which is why the
strata `(5,4)`, `(3,8)`, `(1,12)` are absent (§50.4). *So the whole dihedral stratum of this line family is one identity —
a reflection of the residual about the antipode of the folded point — and its census is a product: blocks satisfying the
horizon pin `×` odd mirror residuals.* The second structural collapse of §44 is now a formula: two certificates share `γ` iff
`E(x)F_o(x)/F_1` agrees, i.e. iff their blocks and residuals give the same `E(x)` and the same `F_o(x)/F_1`. No open item
changes. **The prize is not proved.**

---

## 53. The geometric induction from the horizon, made exact on the structured line: the base is one horizon fibre, each octave adds one isotypic component of the deck group, and the dihedral stratum is the reflection of the horizon through the evaluation point lifted with the sheet flip (2026-09-25; `[P]`/`[T]`)

*Harness: `experiments/o026dm_horizon_induction.py` (~1 min). Asked whether the geometric induction from the horizon is
visible in §48–§52. It is, and it is exact; this section states it in the corpus's words (horizon = the product `∏S`, §189;
"each rung is the horizon after a fold", §3; the sheet `ℤ/2`, §43).*

**53.1 The base: rung 2 is one horizon fibre** `[T]`. At `M = 1` (no hole) the two rows read `P(x) + γP_0 = 0` and
`xP(x) + γζ^{m'} = 0`, so a certificate is either **`P_0 = ζ^{m'−e'}` — the product of `T` pinned, one fibre of the horizon
map `T ↦ ∏T` — with `γ = −P(x)/P_0`**, or the degenerate `x ∈ T`, `γ = 0`. `(16,8,2)`, `e' = 1, 3, 5`: `3314, 3314, 3313`
certificates `= |{\text{fibre}} ∪ \{T ∋ x\}| = 497 + 3003 − 186 (187)`, with the stated `γ`. *The horizon fibre has
`\binom{n}{t}/n` sets up to the parity correction of §201.3 (`497` against `500.5`).*

**53.2 The octave step: phases are the isotypic components of the deck group** `[P]`. The fold `z ↦ z^M` is an `M`-fold cover
`μ_n → μ_{n'}` with deck group `μ_M`, and
> **`z^pQ_p(z^M) = \tfrac1M Σ_{ω^M=1} ω^{−p}P(ωz)`** — the `p`-th phase is the `ω ↦ ω^p` isotypic component of the locator.
Each octave doubles the deck group and adds one component; §50.1 says the certificate is *one rung-2 condition per component
at the same half-point `x` of the horizon, with a shared `γ`*. So the induction from the horizon is: **start with one horizon
fibre (rung 2), and at each octave ask the new isotypic component to point at the same base point.** Checked on all
`55310 + 613` certificates of the two main lines.

**53.3 The dihedral stratum is a horizon reflection, lifted with the sheet flip** `[T]`. The evaluation point `x = ζ^{e'}`
(`e'` odd) is a *half-point* of the horizon polygon `μ_{n/2}` (an odd point of the `2n'`-gon). The reflection of the horizon
through `x`, `w ↦ x^2/w`, fixes `±x` and maps `μ_{n/2}` to itself. It has two lifts to `μ_n`: `s ↦ x/s` (even) and `s ↦ −x/s`
(odd — composed with the sheet flip `s ↦ −s`, the deck involution). §52's mirror pairs `\{s, ζ^c/s\}`, `c = e' + n/2`, are
exactly the pairs of the **odd lift**. On `(32,16,3)`: residuals built from the odd lift give **all `5992`** non-periodic
certificates; the even lift gives a family of `3304` sets of which **none** is a certificate — §52.2's parity factor is
`1 + (−1)^p` for the odd lift and `2` for the even one. *Geometrically: the twist stratum is the set of configurations
symmetric under the reflection of the horizon through the evaluation point, lifted to the double cover with the odd
monodromy — the sheet `ℤ/2` of §43 is the lift, not an afterthought.*

**53.4 The picture** `[D]`. Every stratum of the line is **(a symmetry class) `×` (one horizon fibre)**:
- *periodic `+` defect*: invariance under the deck group up to a defect; the block (full fibres of the fold) is invisible on
  the horizon and transparent to the rows; the pin, when active, is a horizon fibre of the *folded* set (`G_0`, §50.4);
- *dihedral*: the odd lift of the horizon reflection through `x`; the pin is a horizon fibre of `S` itself (§48.2, §52.2).
The census is therefore always `(\text{symmetry count}) × 1/n'`-shaped, which is the `C_1` shape; what (O2Z) asks, in these
words, is whether **any configuration not in one of these two symmetry classes can make all `M` isotypic components point at
one base point** — a coincidence of `M` points of `ℙ^1` with no symmetry to force it. That is THE_PHYSICS §6's "accidental
degeneracy of a named sample", now with the symmetry group named: the dihedral group of the horizon acting through its two
lifts. No open item changes. **The prize is not proved.**

---

## 54. The symmetry census: exhaustive over the dihedral and Galois groups — one productive reflection axis, the deck involution, nothing else; the checkerboard, the diagonals and the eigenvector reading located; the dihedral stratum needs the end-to-end twist and is absent at `M = 4` in 212 survey lines (2026-09-25; `[T]` exact, `[P]`/`[D]` the readings)

*Harness: `experiments/o026dn_symmetry_census.py` (~3 min). Asked whether all mirrors, rotations, symmetries,
pseudo-eigenvectors, checkerboard and diagonals were included. Below is what is now checked, what each of those words is in
the polyphase picture, and what is still open.*

**54.1 Stabilisers of every certificate** `[T]`. `(32,16,3)`, hole `0`, `e = 1`, the `50687` certificates with the hole outside
`T`, stabilisers in `D_{32}` (rotations `s ↦ s+k`, reflections `s ↦ c−s`) and in the Galois group (`s ↦ gs`):
- *periodic strata*: rotation order `2` for the seven-pair sets (the deck involution) and `1` for six pairs plus a defect,
  never `4` or more (no block is `μ_4`-invariant); reflection axes only as coincidences (`245` with axis `17`, `245` with axis
  `1`, of `39690`; pairs of axes on some seven-pair sets); Galois stabilisers: on six-pair sets only `s ↦ 17s` (the
  antipodal relabelling), on the seven-pair sets always `17` and on `333` of them a genuine subgroup of `(ℤ/32)^×` (`⟨9⟩`,
  `⟨7⟩`, `⟨15⟩`, `⟨5⟩`, `⟨3⟩`, …, one set invariant under the whole group) — incidental, since that stratum has no condition;
- *dihedral strata*: rotation order `1`, **no Galois symmetry**, and the axis `17` exactly when the block is itself
  mirror-symmetric (`2352 + 1960 + 448`); the other `1232` have **no symmetry of `S` at all** — their residual has (§52).

**54.2 One productive axis** `[T]`. For every odd reflection axis `c` the family of §52 (block `⊔` odd number of pairs
`\{s, ζ^c/s\}`, pinned horizon) meets the certificate set **only for `c = 17 = e' + n/2`** (`5992/5992`); for the other
fifteen odd axes the intersection is empty (families of `3048–3304` sets); the even axes (two fixed points) give `0` as
well. *So the only reflection the line sees is the one through the evaluation point, and only its odd lift (§53.3).*

**54.3 The words** `[P]`/`[D]`.
- **Rotations**: the deck group `μ_M` of the fold — the periodic strata (cliques, blocks); no finer rotation is realised.
- **Mirrors**: one axis, two lifts; §52–§53.
- **Galois**: `s ↦ s^g` moves the evaluation point, so it is a symmetry of the *family of lines*, not of one line; it acts
  on certificates only incidentally (the antipodal relabelling `17`, and genuine Galois-invariant fully-antipodal sets, which
  are certificates anyway). `ς_3` (§196) is the twist between lines with `e` and `3e`.
- **Pseudo-eigenvectors / eigenvalues**: with `U(T) = (Q_p(x))_p` and `W(T) = (Q_{p,0} + ζ^{m'}Q_{p,m'})_p`, Def. 4.3's
  non-correlation is the eigen-equation **`U(T) = −γW(T)`**: `γ` the eigenvalue, the phase vector the eigenvector. For a
  periodic-plus-defect set all phases are multiples of `G` (rank one, §50.2) and the equation holds for free — that is
  §11.3's plateau (a union of cliques is an orthogonal basis of the window) in phase coordinates; defects are the
  off-plateau part, and the dihedral stratum is the rank-two case that still satisfies the equation by the mirror identity.
- **Checkerboard** (§1.5): the even/odd cells are the two phases at `M = 2`; "hide from `A_0`" is the hidden even phase —
  type C, the dihedral stratum — and "kill `x` / kill `−x`" are the two lifts of a horizon point. The weighted harmonic
  quadruple is not in this (unweighted) census.
- **Diagonals** (§11.2, §17): the chords from the two square roots `±u` of the folded point (`u^2 = x`) are the diagonals
  that see the certificate: the hidden condition is **`P(u) = −P(−u)`** — the chord product from `u` equals minus the chord
  product from `−u` — and the Cayley atoms `λ_u(s) = (u−s)/(u+s)` are the chord ratios, with `λ(s)λ(−s) = 1` and
  `λ(s)λ(−x/s) = −1`. Theorem O's concurrent-chord triples do **not** occur: no sub-product of atoms over a residual is a
  root of unity except over mirror pairs (scratch check on all `1322` non-mirror certificates).

**54.4 From the survey (in progress, `data/o026_survey_20260925.jsonl`, 422 lines)** `[T]`.
- **The dihedral stratum needs the end-to-end twist.** With `s^w = e_0 + ζ^je_i`, `i < m'` (eighteen variants at
  `(32,16,3)`), there is **no twist stratum at all**: the census is the clique family (plus, for `i = 3`, a periodic `(6,2)`
  stratum); only `i = m'` — the functional pairing the two *ends* — produces it. The palindromic identity pairs `k ↔ 2p−k`,
  which is exactly the pairing `Q_0 ↔ Q_{m'}` of the end-to-end functional.
- **No dihedral stratum at `M = 4`**: `212` three-root-carrier lines at `(32,16,5)` (all exponents, both twist positions,
  random carriers) and not one certificate with `\deg K > 2M − 2`. The odd lift has no room at `M = 4` on these lines.
- No H1/H3/H4 violation on any of the `422` lines; every twist class on every `M = 2` line sits on one horizon.
No open item changes. **The prize is not proved.**

---

## 55. The equations on the matrix and its diagonal: the certificate is a kernel vector of the line's Hankel matrix; on a carrier line that matrix is the folded Hankel matrix placed on the diagonal cells of the checkerboard, one copy per phase; the rungs fill its rows; the set's own Hankel matrix has the locator in its kernel and the folded power sums on its diagonal (2026-09-25; `[P]`/`[T]`)

*Harness: `experiments/o026do_matrix_form.py` (~1 min). Asked for the equations that apply directly on the matrix and its
diagonal (§11.2: "the diagonal is the fold"). Everything below is an identity, verified on certificates of `(32,16,3)`,
`(32,16,4)` and `(32,16,5)`.*

**55.1 Kernel form** `[P]`. With `H_u[j,k] = σ^u_{j+k}`, `H_w[j,k] = σ^w_{j+k}` (`a × (t+1)`, `j + k ≤ D − 1`) and `v_T` the
coefficient vector of the locator, Def. 4.3 reads **`(H_u + γH_w)v_T = 0`**: `γ` is bad iff a polygon locator lies in the kernel
of the Hankel pencil.

**55.2 The checkerboard is one folded Hankel matrix per phase** `[P]`. On the carrier line `σ_{Mi+l} = c_{M−1−l}s_i` and
> **`(H_σv_T)_j = (H_sQ_p)_α`, `j = Mα + (M−1−p)`** —
row `j` of the line's Hankel matrix acting on the locator equals row `α` of the **folded** Hankel matrix `H_s[α,k] = s_{α+k}`
(the horizon's) acting on phase `p` of `P = c·V_T`. At `M = 2`, in even/odd coordinates,
`H_σ = \begin{pmatrix} H_s & −ζ^rH_s \\ −ζ^rH_s & H_s^+\end{pmatrix}` (`H_s^+` the shift by one): §1.5's checkerboard with the
folded Hankel matrix on its diagonal cells; in phase coordinates it is **block-diagonal**, and the blocks are the equations of
§50.1. *The diagonal of the matrix is the folded line.*

**55.3 The two folded Hankel matrices** `[P]`. On its window `α + k < Dp`, **`H_{s^u} = ξξ^{T}`** (`ξ_i = ζ^{e'i}`): rank one, so
`H_{s^u}Q = ξ·Q(x)`, the evaluation at the folded point. **`H_{s^w} = e_0e_0^{T} + ζ^{m'}J`**, the corner plus the anti-diagonal
`α + k = m'`: `(H_{s^w}Q)_0 = Q_0 + ζ^{m'}Q_{m'}` (the ends) and `(H_{s^w}Q)_α = ζ^{m'}Q_{m'−α}` for `α ≥ 1`. So the base point
`\mathrm{pt}(Q)` is **row `0` of the folded Hankel pencil `ξξ^{T} + γ(e_0e_0^{T} + ζ^{m'}J)`**, and the certificate says every
phase is in the kernel of the rows that the rung imposes.

**55.4 The rung ladder fills the rows** `[P]`. Rung `a` imposes the rows `(p, α)` with `Mα + M − 1 − p < a`: rung `M+1` is row
`0` of every phase and row `1` of the top phase; rungs `M+2, …, 2M` add row `1` phase by phase (checked at `a = 4`, `M = 2`:
row `3` is `(phase 0, α = 1)`, `ζ^{e'}Q_0(x) + γζ^{m'}Q_{0,m'−1} = 0` on every certificate); rung `2M+1` starts row `2`. This is
NS1003 §120's "rungs are levels of the value tree" as a statement about which entries of the folded Hankel matrix are read.

**55.5 The set's own matrix** `[P]`. `H_T[i,j] = p_{i+j}(T)` satisfies **`H_Tv_T = 0`** (Newton's identities) and its diagonal
is `p_{2i}(T)`, the power sums of the **folded** set — §11.2's "the diagonal sees the folded set". A certificate is therefore a
**common kernel vector of `H_T` and `H_u + γH_w`**: the syndrome sequence of `u + γw` obeys the recurrence of `T`, i.e. it is the
syndrome sequence of an error supported on `T`. In the folded picture, §11.3's Toeplitz window `G_T[i,j] = p_{i−j}(T)` is
`t·I` on the `M`-window for a union of cliques (all `p_m = 0` for `M ∤ m`, M2) — the plateau — and the certificate equations
never see it: they see the *line's* Hankel matrix, whose blocks are the two rank-deficient folded matrices of 55.3. No open
item changes. **The prize is not proved.**

---

## 56. The folded pencil explored: a geometric sequence with two end spikes, no annihilator of degree `≤ m'−2`, hence every phase of every certificate is dark or of degree `m'` or `m'−1`; the rung reads each phase critically; the staircase across the rungs of one hole period (2026-09-25; `[P]` the rule, `[T]` at seven rungs)

*Harness: `experiments/o026dp_folded_pencil.py` (~2 min). Asked to explore the object of §55: the folded Hankel pencil.*

**56.1 The object.** On the horizon the structured line is one sequence,
> **`h(γ)_i = x^i + γ\big([i = 0] + ζ^{m'}[i = m']\big)`, `i = 0..m'`** —
a geometric sequence at the folded point with two spikes at its ends (`e_0 + ζ^{m'}e_{m'}` is the *end-to-end* functional,
§54.4). The certificate says that every phase `Q_p` of `P = c·V_T` annihilates `h(γ)` on the rows it is read:
`Σ_κQ_{p,κ}h_{α+κ} = 0` for `α < \mathrm{rows}(p) = ⌊(a+p)/M⌋`.

**56.2 Critical reading** `[P]`. `\deg P = D − a + M − 1` gives **`\deg Q_p ≤ m' + 1 − \mathrm{rows}(p)`**: each phase is read
exactly as many times as its degree deficit allows — its Hankel window is the whole anti-triangle `α + κ ≤ m'` of `h`. The
line is tuned to the edge at every rung.

**56.3 No short annihilators** `[P]`. Let `Q` of degree `d ≤ m' − 2` annihilate `h(γ)`, `γ ≠ 0`, on rows `0..m'−d`. Rows
`1..m'−d−1` see only the geometric part and force `Q(x) = 0`; row `0` then gives `γQ_0 = 0`; row `m'−d` gives `γζ^{m'}Q_d = 0`
— contradiction. Hence
> **every phase of a certificate is dark, or has degree `m'` (one condition: the base point), or degree `m'−1` (two
> conditions: base point and end-proportionality `Q_{m'−1} = xζ^{−m'}Q_0`).**
A live phase needs `\mathrm{rows}(p) ≤ 2`, i.e. `a + p < 3M`; for `a ∈ (M, 2M]` the doubly-read phases are `p ≥ 2M − a`. This
is the whole content of §49's dark phases and §50.1's two row types, derived from the pencil alone.

**56.4 Checked at seven rungs** `[T]`. Phase-degree patterns of all certificates, `n = 32`:
`a = 3` (`M = 2`): `'76'` `50305`, `'7D'` `5005`; `a = 4`: `'66'` `4284`; `a = 5` (`M = 4`): `'333D'` `588`, `'3D3D'` `25`;
`a = 6`: `'33DD'` `38`; `a = 7`: `'3DDD'` `1`; `a = 8`: none; `a = 9` (`M = 8`, `m' = 1`): `'1111111D'` `78`, `'111D111D'` `1`.
The degree rule holds on every certificate; end-proportionality on all `50305 + 8568` doubly-read live phases.

**56.5 The staircase within one hole period** `[T]`/`[D]`. `M = 4`: rungs `5, 6, 7, 8` carry **`613, 38, 1, 0`** certificates
with strata `(3 cosets, \deg K) = (3,2), (3,1), (3,0)`, none — **each rung darkens one more phase of the defect**, until at
`a = 2M` every phase is doubly read and the line is empty. `M = 2`: rungs `3, 4` carry `55310, 4284`; at `a = 4` only six pairs
plus one loose point survive, both phases of degree `6`, doubly read. So on this line the census across a hole period is a
staircase of dark phases, the rich rung being `a = M + 1` (one phase read twice, all others once) — the shape O026 §123(c)
measured, with its mechanism: *the number of conditions per phase is the number of rows read, and the pencil admits no phase
that is read three times.* No open item changes. **The prize is not proved.**

---

## 57. The twist-phase selection rule, (Dark) retracted, and what the survey settled: the pinned stratum exists iff `j ≡ e' (mod M)`, the corpus's rung-5 line is the unlucky residue, second-prime differences are `γ`-collisions only, random lines carry nothing (2026-09-25; `[P]` the rule, `[T]` exact, `[X]` (Dark))

*Harness: `experiments/o026dq_twist_phase_rule.py` (~2 min). Survey: `experiments/o026_survey_lines.py`, results
`data/o026_survey_20260925.jsonl` (651 lines: the planned 640 and the start of the open-ended phase).*

**57.1 The rule** `[P]`. With `s^w = e_0 + ζ^je_{m'}` the top row of the pinned stratum (`\deg K = 2M−2`, `\deg G = m'−1`, `G`
monic) reads `ζ^{e'}G_0 = ζ^j`, i.e. **`G_0 = ζ^{j−e'}`**. But `G_0 = ±∏(\text{clique base points})` is a point of the horizon
polygon `μ_{n/M}` up to sign, so the stratum is non-empty **only if `j ≡ e' \pmod M`**. The rung-3 line (`j = m' = 7`, `e' = 1`)
satisfies it mod `2`, hence its `(6,2)` stratum of §50.4; **the corpus's rung-5 line (`j = m' = 3`, `e' = 14`) violates it mod
`4`**, hence only the `(3,2)` stratum of §50.3. The twist phase `j` is a modulus parameter of the line, and the "structured
line" convention `j = m'` happens to sit on the good residue at `M = 2` and the bad one at `M = 4`.

**57.2 Measured** `[T]`. `(32,16,5)`, carrier `\{0,1,2\}`, `e = 1` (`e' = 2`): `j = 2, 6` give the `(2,6)` stratum with
**`27225`, `82061`** certificates (`G_0 = ζ^{j−e'}` on every one; totals `27838`, `82871`); `j = 3, 4` give none (`613`, `567`).
`e = 7` (`e' = 14`): `j = 14 → 27838`, `j = 15 → 613`. **The number of bad `γ` barely moves (`31–46`)**: `γ = γ(G)` depends on
the periodic part alone (§50.2) and the pinned `G` are few (pairs of horizon points with a prescribed product), so a stratum of
`82061` certificates contributes about a dozen `γ`. *The census in certificates and the census in `γ` are different objects; the
prize counts `γ`.*

**57.3 `[X]` (Dark) of §49.4.** "Off the clique family every certificate has a dark phase" is **false**: the pinned strata —
`(6,2)` at rung `3` (pattern `'76'`) and `(2,6)` at rung `5` (pattern `'LLLL'`) — have every phase live. The correct statement is
§56.3's degree rule: phases are dark or of degree `m'`/`m'−1`, and the pinned stratum is the case where all phases have degree
`m'` except the doubly-read ones. The survey's H2 counter flagged exactly these (`1992` on one line), which is how the error
surfaced.

**57.4 Sub-period strata at `M = 4`** `[T]`. On the `j = 6` line there are also `188 + 9` certificates with **no full
`μ_4`-coset**: six antipodal pairs plus a one- or two-point defect — the *period-2* pinned stratum living inside the period-4
line — with pattern `'LHLL'` (phase `1` hidden, not dark) and `γ`-multiplicity `23`. A coarser sub-period appears as a hidden
phase, not a dark one; its pin (on the period-2 base) is not written here. So at `M = 4` the strata are indexed by the
*periodicity lattice* of the block (`μ_4`, `μ_2`, none), not by `μ_M`-cosets alone; §49–§50's inventories, which counted
`μ_M`-cosets, are coarse on this point.

**57.5 What the survey settled** `[T]`. (i) Of `24` lines run at both primes `1179649` and `268435649`, **all `24` have identical
certificate sets and strata**; `16` have identical `#\mathrm{Bad}` and `8` have *fewer* distinct `γ` at the smaller prime — `γ`-
collisions, never a change of the certificate set: (K) in the form of §51 holds on every line tested, and the field acts only
by merging parameters (the safe direction). (ii) **All `60` random general lines (no carrier) have `0` certificates**: at these
parameters the census is entirely a structured-line phenomenon. (iii) No H1/H3/H4 violation on any line with the standard twist phase `j = m'` (the survey's checks were coded with
`ζ^{m'}` for the twist phase, so on the open-ended random lines with `j ≠ m'` its flags are artefacts — the script is corrected
for future runs, and this section's harness asserts over `j = m'` only); every twist class
on every `M = 2` line sits on one horizon (§48.2); `154` of `261` carrier lines at `M = 2` carry a twist stratum — exactly those
with the end-to-end twist (§54.4). No open item changes. **The prize is not proved.**

---

## 58. The matrices and their equations in trigonometric form: `γ` is the chord-product wave of the clique base at the folded point, the pin is an angular centroid, the hidden phase is a product of tangents from the square root of the folded point, the twist `γ` is a product over a sum of sines, and dark phases are arithmetic progressions of dark harmonics while the plateau is a gap (2026-09-25; `[P]` exact, `[T]` on every certificate)

*Harness: `experiments/o026dr_trigonometric_form.py` (~1 min). Asked to connect §55–§57's matrices to their trigonometric form
(§1.3's chord product `P_S(φ) = ∏2\sin\frac{φ−θ_s}{2}`, §9.3's dark harmonics, §11.2–11.3's Dirichlet kernels and plateau, §37's
position observable `|1−ζ^u| = 2\sin(πu/n)`). Angles `θ_s = 2πs/n`; the folded point `x = ζ^{e'}` has angle `ϑ = 2πe'/n`, its
square root `u` has angle `ϑ/2`. Every identity is exact in `ℤ[ζ]` (checked mod `q` on every certificate) and is read
trigonometrically under the complex embedding (checked numerically).*

**58.1 `γ` of the periodic strata is a chord product** `[P]`. With `G` monic on the clique base `\{y_i\}` (angles `θ_i` on the
horizon):
- pinned stratum (`\deg G = m'−1`): **`γ = −G(x)/G_0 = −∏_i(1 − x/y_i)`, `|γ| = ∏_i 2|\sin\tfrac{ϑ−θ_i}{2}|`** — the chord-product
  wave of the base evaluated at the folded angle, i.e. `\log|γ|` is the logarithmic potential of the base at the folded point
  (§195.7's energy);
- free stratum (`\deg G = m'`): `γ = −G(x)/(G_0 + ζ^{m'})`, `|γ| = ∏_i2|\sin\tfrac{ϑ−θ_i}{2}|\big/2|\cos\tfrac{θ_G − 2πm'/n}{2}|`,
  `θ_G = \arg G_0` — chords over a chord.
Exact on all `43785 + 5005` (rung `3`) and `613` (rung `5`) periodic certificates.

**58.2 The pin is an angular centroid** `[P]`. `G_0 = ζ^{j−e'}` reads **`Σ_iθ_i ≡ 2π(j−e')/n + π\deg G \pmod{2π}`**: the mean angle
of the clique base is fixed by the line. On the dihedral stratum the pin `ω(S) = m' + n/2` fixes `Σ_{s∈S}θ_s` likewise. *The
horizon is the centroid angle.*

**58.3 The hidden phase in tangents** `[P]`. `(u−s)/(u+s) = i\tan\tfrac{ϑ/2 − θ_s}{2}`, so `P(u) = −P(−u)` on the residual is
> **`∏_{s∈\text{res}}\tan\tfrac{ϑ/2 − θ_s}{2} = (−1)^{p+1}`.**
A mirror pair about the antipode of `x` (`θ' = π + ϑ − θ`) contributes `\tan·\cot = 1`, whence `p` odd — §52.2's parity factor
as a tangent identity. Numerically exact on all `6520` non-periodic certificates.

**58.4 The twist `γ` in sines** `[P]`. The pair factor is `(z−s)(z+x/s) = z^2 − wz − x` with
**`w = s − x/s = 2ie^{iϑ/2}\sin(θ_s − ϑ/2)`** — the sine of the angle from the square root of the folded point — and, since at
`z^2 = x` only the `zw_j` terms survive, `F_o(x)/F_1 = ∏_jw_j/(x^{(p−1)/2}Σ_jw_j)`. Hence
> **`γ = (\text{root of unity})·E(x)·\dfrac{∏_j\sin(θ_j − ϑ/2)}{Σ_j\sin(θ_j − ϑ/2)}`**,
`θ_j` one angle per mirror pair, `E(x)` the chord product from `x` to the squares of the block points. The sheet flip
`θ_j ↦ θ_j + π` negates every sine and, for `p` odd, leaves the ratio invariant (§43); §44's second collapse is the
coincidence of this ratio between different triples of angles. Exact mod `q` on all `6520`.

**58.5 Dark phases are progressions; the plateau is a gap** `[P]`/`[D]`. Phase `p` dark `⟺` `e_k(S) = 0` for every
`k ≡ \deg P − p \pmod M`: **one residue class of records — one arithmetic progression of dark harmonics** of the chord-product
wave `P_S(φ)` (§1.3: the records are its Fourier coefficients). §11.3's plateau (`G_T = Mt'·I` on the `M`-window) is
`e_1 = ⋯ = e_{M−1} = 0`, a **gap** of records. The two coincide on clique unions and differ otherwise: *the line reads
progressions, (O2Z) asks about gaps*, and the certificate equations never see the set's Gram matrix, only the line's Hankel
matrix (§55.5). Checked: on every certificate the dark phases are exactly the vanishing residue classes of records.

**58.6 The folded pencil, trigonometrically** `[D]`. `h(γ)_i = e^{iiϑ} + γ(δ_0 + ζ^{m'}δ_{m'})` is a plane wave at the folded
angle with two spikes; the diagonal of the folded Hankel matrix is the doubly-folded wave `e^{2iαϑ}`; the base point compares
the wave's inner product with the phase (`Q(x)`, a chord product) against the phase's two end coefficients (`Q_0`, a centroid;
`Q_{m'}`, `1`). §56's degree rule says the wave admits no annihilator shorter than `m'−1`: *a chord-product wave with an
arithmetic progression of dark harmonics and a fixed centroid can be pinned to the folded point in only two ways.* No open item
changes. **The prize is not proved.**

---

## 59. The progression/gap distinction for (O2Z): three structures on the record sequence, only two descend under the fold; the structured line is the pencil of deep holes at the square roots of the folded point; (O2Z) as literally stated fails on it; and the exact censuses of both strata show the dihedral class outgrows `C_1` in certificates (2026-09-25; `[P]`/`[T]`/`[D]`)

*Harness: `experiments/o026ds_gap_vs_progression.py` (~2 min; censuses to `n = 128`); the `n = 256, 512` census values below
are from the scratch run of the same transfer matrices (`scratchpad/dihedral_count.py`, 2026-09-25). Asked to explore §58.5's
distinction for (O2Z).*

**59.1 Three structures** `[P]`. On the records `e_k(S)` — the Fourier coefficients of the chord-product wave — a **gap** is
an interval of zeros; a **progression** is a residue class of zeros (a dark phase, a vanishing isotypic component of the deck
group: a *rotation* statement); a **palindrome** is `F_{2p−k} = ζ^{c(k−p)}F_k` (a *reflection* statement). Under the fold,
`P_{S^2}(w) = (−1)^tP(z)P(−z) = (−1)^t(A(w)^2 − wB(w)^2)`: progressions refine (§53.2), a palindrome about an axis through the
folded point descends to one of the horizon, but **a gap does not descend** — the quadratures keep gaps of half the length
and their squares and cross term fill the interval. Checked: the norm identity on every gapped set of `μ_{16}`, whose head-`0`
gap shrinks or vanishes after one fold.

**59.2 Where (O2Z)'s proved case comes from** `[P]`/`[D]`. At `D = ∅` in characteristic zero the gap *converts* to progressions
octave by octave: `p_k(T) = 0` for odd `k` is a vanishing sum of 2-power roots of unity, so by 281-A `T` is antipodal (phase `1`
dark), and `p_{2k'}(T) = 2p_{k'}(T')` hands the even conditions to the fold. A gap `[1, a−1]` therefore forces
`μ_M`-periodicity with `M = 2^{⌈\log_2a⌉}` — §99, in these words; verified by enumeration at `n = 16`. With a head `d > 0` the odd
conditions read `p_k(T) = p_k(Ξ)` for `d` virtual points, i.e. the *stability* of 281-A — the window theorem's content (§192) —
and with the line's factor `D` they are no longer vanishing-sum statements at all. *The conversion gap → progression is exact
only where a vanishing sum of roots of unity is available.*

**59.3 The line's deep holes** `[T]`. `σ^u_{2i} = x^i`, `σ^u_{2i+1} = −x^i` is the series of `(z−1)/(z^2−x)`; `σ^w` is the series
of `(z−1)(1 + ζ^{m'}z^{−2m'})/z^2`. **The structured line is the pencil of deep holes at `±u` — the square roots of the folded
point, not polygon points — and at `0` (the end spikes).** Its `D = \{±u\}` is invariant under exactly the two involutions of
§53: the deck involution and the reflection through `x`.

**59.4 (O2Z) as stated fails on this line** `[T]`. "An `(a−1)`-gap in `E_TE_D` forces `T ⊔ D` periodic of order `≥ M_h` up to a
census-free defect": on `(32,16,3)` the non-periodic certificates are **`5992 = 1.20\,C_1`** sets, with `0`–`4` antipodal pairs
and residuals of `6`–`14` points, carrying **`4241` of the `6271` bad `γ`** — neither periodic nor a small defect nor
census-free. What holds is the alternative of §52–§53: **periodic (a progression) or mirror about the antipode of the folded
point with an odd number of pairs (a palindrome).** In the corpus's terms, the "census-free defect" of §47 is the dihedral
stratum, which is census-free only in the `γ`-count and only in the asymptotic sense of §43–§44's growth rates.

**59.5 Exact censuses of both strata** `[T]`. The deck involution and the mirror generate a Klein four-group acting freely on
`μ_n` (`n/4` orbits `\{s, −s, −x/s, x/s\}`), and a set of the dihedral family takes from each orbit nothing, one antipodal pair,
one mirror pair, or the whole orbit. A transfer matrix over the orbits (points, parity and count of mirror pairs, horizon)
counts the dihedral stratum **exactly** — `12`, `5992` at `n = 16, 32`, equal to the certificate sets — and a second one counts
the pinned periodic stratum (`90`, `39690`). Beyond the engine's reach:

| `n` | dihedral (bits) | pinned periodic (bits) | `C_1` (bits) | dihedral`/C_1` | pinned`/C_1` |
|---|---|---|---|---|---|
| `16` | `3.58` | `6.49` | `4.39` | `0.57` | `4.29` |
| `32` | `12.55` | `15.28` | `12.29` | `1.20` | `7.93` |
| `64` | `31.61` | `31.98` | `27.98` | `12.3` | `15.94` |
| `128` | `71.57` | `64.58` | `59.58` | `4.1·10^3` | `31.97` |
| `256` | `152.85` | `129.13` | `123.13` | `8.9·10^8` | `63.98` |
| `512` | `316.81` | `257.65` | `250.65` | `8.3·10^{19}` | `127.99` |

**The dihedral certificate census has a strictly larger exponent than `C_1`** (six options per four-point orbit against two
per pair: `≈ 0.62` against `0.49` bits per point), while the pinned periodic stratum is `≈ (n/4)·C_1` exactly.

**59.6 What this means, and what it does not** `[D]`. (i) The corpus's twist growth (`×1.78` per octave relative to `C_1`,
§43–§44, measured in `γ` at `n = 16, 32`) sits on top of a certificate census growing far faster; if the `γ`-census is to stay
near `C_1` the certificate`→γ` collapse of the dihedral stratum must grow like `2^{4}`, `2^{12}`, `2^{30}` at `n = 64, 128, 256` —
not the `×1.3` per octave of §43. Either the collapse of `E(x)·∏\sin/Σ\sin` (§58.4) is enormous, or the twist `γ`-census on this
line at rung `3` is far above what §43–§44 extrapolated. Rung `3` is harmless for `a^* = 8193` (every line is bad there), so
this does not move the answer point by itself. (ii) What it does move: the toy lines at `(n', m') = (8,3), (16,7)` are rung-`3`
objects with `M = 2`, and the dihedral stratum has been seen **only at `M = 2`** (none on `358` `M = 4` survey lines, §57). The
identification of these toys with the prize's folded polygon at rung `8193` assumes the twist stratum has an `M`-independent
form on the horizon; the polyphase induction does not support that assumption, and the survey contradicts it at `M = 4`. **The
open question is not the size of layer two but whether it exists at the prize rung.** No open item changes. **The prize is
not proved.**

---

## 60. The dihedral induction from the horizon, in trigonometric form: rotations give the periodic strata, reflections the non-periodic ones, the fold maps `D_n` onto `D_{n/2}` with the deck involution as kernel, each octave adds one character of the deck group as the choice of lift, and the reflection stratum exists at `M = 4` exactly on the line whose twist phase is the `m'`-th power of the folded point (2026-09-25; `[P]` the identities, `[T]` at `M = 2, 4`)

*Harness: `experiments/o026dt_dihedral_induction.py` (~4 min). The user's intuition — periodic from rotations/cliques,
non-periodic from reflections, everything a combination of the two with an octave relationship, by induction from the
horizon with each fold creating the new horizon — stated and tested.*

**60.1 The fold of the dihedral group** `[P]`. In angles, the fold is `θ ↦ 2θ`. It sends the rotation by `2πk/n` to the
rotation by `4πk/n` and the reflection `θ ↦ c − θ` to `θ' ↦ 2c − θ'`: a homomorphism **`D_n → D_{n/2}`, onto, with kernel
`\{1, R_π\}`** — the deck involution. Two consequences: a `μ_M`-periodic set folds to a `μ_{M/2}`-periodic one, and after
`\log_2M` folds to a set of single points — the clique base `G` on the horizon (the rotation stratum *is* the induction of the
horizon's points); and a reflection of the horizon through the folded point `x` has, at level `M`, exactly **`M` lifts
`κ_t = e + tn/M`, `t ∈ ℤ/M`** — one per character of the deck group. *The sheet `ℤ/2` of §43 is `t` at `M = 2`.*

**60.2 The reflection identity across phases** `[P]`. For `F` mirror about `κ` with `p` pairs, `F_{2p−k} = ζ^{κ(k−p)}F_k`
(§52.1). Phase `q` is paired with phase `2p − q \pmod M`, and when `ζ^{κM} = x^2` — exactly for the lifts `κ_t` —
> **`Q_{2p−q}(x) = ζ^{κ(q−p)}x^{I}Q_q(x)`, `I = (2p − 2q)/M`,** with the ends of `Q_{2p−q}` the reversed ends of `Q_q`.
- A **self-paired** phase (`2q ≡ 2p`) has its evaluation multiplied by `1 + ζ^{(q−p)(κ−e)}`-type factors and is **hidden** when
  the factor vanishes: at `M = 2` this is `t` odd and `p` odd (§52.2); at `M = 4` it is `t` odd and `q − p ≡ 2 \pmod 4`, so with
  `p = 2m'+1` exactly one of the odd phases is hidden (`1` if `m'` odd).
- Two **swapped** phases have the *same base point* automatically iff **`ζ^j = x^{m'}`**, i.e. the twist phase is the `m'`-th
  power of the folded point (`j ≡ m'e' \pmod n`) — otherwise it costs a pin on one of them.
- The hidden phase's `W = 0` and the top phase's end-proportionality are then automatic for a pure mirror set (`E = 1`),
  because `p = 2m' + 1` exactly (the same coincidence that made §52.2 automatic).
At `M = 2`, `e' = 1` and the standard line has `j = m' = m'e'`: every condition is automatic and the dihedral stratum is the
full mirror family. **At `M ≥ 4`, `e' = (M/2)e` is even, so `x^{m'}` is an even power and the standard line (`j = m'`, odd) can
never satisfy `ζ^j = x^{m'}`** — which is why no reflection stratum appeared on the corpus's rung-5 line or on 358 survey lines.

**60.3 The prediction, tested** `[T]`. `(32,16,5)`, carrier `\{0,1,2\}`, `m' = 3`; `e = 1` (`x = ζ^2`, `j^* = 6`) and `e = 3`
(`x = ζ^6`, `j^* = 18`). Among the `715` sets of seven mirror pairs about `κ` containing the three hole-pairs:
> on the line `j = j^*`: **`75, 75`** certificates about the odd lifts `κ = e + n/4, e + 3n/4`, **`67`** about `κ = e + n/2`
> (`κ = e` has no candidate: a hole would pair with a hole); on the lines `j ≠ j^*` (`j^*+16`, `j^*+4`, `3`; `2, 22, 3`): **`0`**.
So mirror sets are certificates at `M = 4` exactly on the line whose twist phase is the `m'`-th power of the folded point.
**`[X]` (2026-09-25, §63): "the reflection stratum at `M = 4` is real" is withdrawn as stated** — the `75` are the mirror family
intersected with the two periodic pinned strata (`67` two-coset sets, `8` six-antipodal-pair sets); the remaining condition
(the agreement of the swapped pair with the live self-paired phase) is satisfied only by periodic sets. The paired-phase
identity of 60.2 holds on every one of these certificates and is necessary, not sufficient.

**60.4 The picture, as the intuition stated it** `[D]`. Every stratum found on the structured lines at `M = 2, 4` is one of:
- **rotation** (the deck group): full cosets, blocks, the clique base — the periodic strata, whose census is the horizon's;
- **reflection** (the `M` lifts of the horizon reflection through the folded point, selected by a character of the deck group
  and by the twist phase): the dihedral strata;
- **their combination**: block `⊔` residual, the block transparent, the residual carrying the reflection — the product census.
The induction from the horizon is: *the horizon carries a set (with a pinned centroid) or a mirror-symmetric set about the
half-point `x`; each fold doubles the deck group, adds one phase, and asks the new phase to point at the same base point;
symmetric configurations do so for free, by one of the two identities.* What is not explained by the two symmetries is the
question (O2Z) asks. **The sub-period strata of §57.4 are the same two mechanisms one octave down** (a block periodic at a
coarser period is the rotation stratum of the previous horizon). No open item changes. **The prize is not proved.**

---

## 61. How the fold folds the two polygons: the dihedral polygon (antipodes merge, perpendicular axes merge, `D_n → D_{n/2}` with the half-turn as kernel) and the Reed–Solomon polygon (the code splits into its two quadratures, the syndromes interleave the fibre-sum and the twisted fibre-difference, a line folds to two lines with one parameter) (2026-09-25; `[P]`, checked)

*Harness: `experiments/o026du_how_the_fold_folds.py` (seconds). Asked how the fold "folds" the dihedral and the RS polygons.
Everything here is elementary; it is written down because §53–§60 use it silently.*

**61.1 The dihedral polygon** `[P]`. The fold is `θ ↦ 2θ`.
- *Points.* Vertices `2πk/n` go to vertices `4πk/n`, two to one: **antipodal vertices merge**. Edge-midpoints `(2k+1)π/n` go to
  the edge-midpoints of the `n/2`-gon (the odd vertices of the `n`-gon are the half-points of the horizon). So vertices fold to
  vertices and half-points to half-points, level after level. The folded evaluation point `x = ζ^{e'}` (`e'` odd) is a
  half-point of the horizon: it is the image of the **antipodal pair of edge-midpoints `±u`** of the `n`-gon.
- *Axes.* The axis at angle `α` goes to the line at angle `2α`, so the two **perpendicular** axes `α` and `α + π/2` (exponents `c`
  and `c + n/2`) become **one** horizon axis; their product is the half-turn. Vertex axes (`c` even, two fixed vertices) go to
  vertex axes, edge axes (`c` odd, no fixed vertex) to edge axes.
- *Group.* `D_n → D_{n/2}` is onto with kernel `\{1, R_π\}`; every horizon symmetry has two lifts. For the horizon reflection
  through the half-point `x` the lifts are the axis through `±u` (the even lift `s ↦ x/s`, fixing `±u`) and the perpendicular
  axis (the odd lift `s ↦ −x/s`, swapping `u ↔ −u`) — §53.3. At level `M` the same statement iterated gives the `M` lifts
  `κ_t = e + tn/M` of §60.1, and the folded point remains a half-point of every horizon (`e' = (M/2)e` is an odd multiple of
  `M/2` in `μ_{n/M}`), so **each horizon carries its own distinguished half-point and its own axis through it.**

**61.2 The Reed–Solomon polygon** `[P]`. `f ∈ RS[μ_n, N]` splits as `f(z) = f_e(z^2) + zf_o(z^2)` with `f_e, f_o ∈ RS[μ_{n/2}, N/2]`:
> **`RS[μ_n, N] = π^*RS[μ_{n/2}, N/2] ⊕ z·π^*RS[μ_{n/2}, N/2]`** — the half-turn-invariant and anti-invariant parts (the base and
> the Prym of §34), each a copy of the folded code; rate `½` is preserved.
For any word `c` on `μ_n`, with `s_i(c) = Σ_xc(x)x^i`,
> **`s_{2i}(c) = s_i(c^+)`, `c^+(w) = c(\sqrt w) + c(−\sqrt w)`; `s_{2i+1}(c) = s_i(c^×)`, `c^×(w) = \sqrt w\,(c(\sqrt w) − c(−\sqrt w))`:**
the syndrome sequence of `c` **interleaves** the syndrome sequences of its fibre-sum and its twisted fibre-difference — two
words on the horizon. This is §1.5's checkerboard, and the reason the line's Hankel matrix is one folded Hankel matrix per
phase (§55.2): the line's syndromes are the interleaving of its two horizon words, the set's locator splits into its phases,
and the certificate pairs them component by component. A line `u + γw` folds to the two lines `u^+ + γw^+` and `u^× + γw^×`
on the horizon **with the same `γ`** — §50.2's descent (odd quadrature read fully, even quadrature truncated). FRI's fold
`f_e + βf_o` is a *random line through the two quadratures*: "a fold round is a line" (§20), and the prize's line is the same
object with `γ` in the role of `β`.

**61.3 One fold, two polygons** `[D]`. The deck group `μ_2` acts on the geometry (the half-turn) and on the code (`f(z) ↦ f(−z)`)
at once; the isotypic decomposition — even/odd, invariant/Prym, phase `0`/phase `1`, fibre-sum/fibre-difference — is the common
structure, and the fold is the passage to the horizon on both sides simultaneously. In trigonometric form the chord-product
wave folds by `P_S(φ)P_S(φ+π) = P_{S^2}(2φ)` (§1), the rotations by `φ ↦ φ + α ↦ 2φ + 2α`, the reflections by `φ ↦ c − φ ↦
2φ ↦ 2c − 2φ`. Every symmetry of `D_n` descends because the half-turn is central. No open item changes. **The prize is not
proved.**

---

## 62. The unfold, with induction from the singularity: the top rung is solved exactly (one clique plus free points, one bad parameter per horizon point), each unfold doubles the horizon and grows the free stratum's base from one point to almost half the horizon, its `γ`-census is `C_1` at every level, and a line unfolds only if its carrier is self-similar (2026-09-25; `[P]`/`[T]`)

*Harness: `experiments/o026dv_unfold_from_singularity.py` (~1 min). Asked to explore the unfold by induction from the
singularity — §209's "top rung, everything one point". The rungs of a hole period `M` are `a ∈ (M, 2M]`; the tower of hole
periods runs `M = 2, 4, …, n/4`, and at `M = n/4` the horizon `μ_{n/M}` is the square `μ_4`: the singularity end.*

**62.1 The singularity end, solved** `[P]`. At `M = n/4`, `m' = 1`: every phase is linear or constant. The top phase (degree
`0`, read twice) is a constant `c_0`; if it is live its two rows force `γ = −1` and `x = ζ^j`, i.e. `u = w` — degenerate. So on a
genuine line **the top phase is dark**, `P_{M−1} = 0`, and each live phase `Q_q = a_q + b_qy` must have the same base point:
`a_q/b_q = ρ := −(γζ^j + x)/(1+γ)` for all `q`. Hence **`P = (z^M + ρ)·B(z)`, `\deg B = M − 2`**: the hole-completed set is
**one full `μ_M`-coset** (`z^M = −ρ`, so `−ρ =: ω` is a horizon point) **plus `M − 2` free points**, and
> **`γ_ω = −(x − ω)/(ζ^j − ω)` — one bad parameter per horizon point `ω` whose coset meets the holes.**
"Everything one point": at the singularity a certificate *is* a horizon point, with a defect that is free.

**62.2 Checked** `[T]`. `(32,16,9)`, `M = 8`, holes `\{0,…,6\}`: `#\mathrm{Bad} = 4 = |μ_4|`, `79` certificates, every one a single
coset plus six free points with `γ = γ_ω` (`58` with the holes outside `T`, the closed-form count); holes
`\{0,5,9,12,20,21,26\}`: `#\mathrm{Bad} = 3` (one coset misses the holes), `703`; `(16,8,5)`, `M = 4`: `#\mathrm{Bad} = 3`, `3`
certificates. §56.4's pattern `'1111111D'` is this theorem.

**62.3 The unfold step** `[P]`/`[T]`. Level `M → M/2`: the horizon doubles, `m' ↦ 2m'+1`, the phases re-interleave in pairs
`Q'_q(y') = Q_q(y'^2) + y'Q_{q+M/2}(y'^2)`, the folded point is replaced by its square root, and the free stratum's base `G`
grows from one point at the singularity to `|G| = m' = n'/2 − 1`, almost half the horizon. **Its *base* census with one hole is
`C_1 = \binom{n'−1}{m'−1}` at every level** (`5005` seven-pair sets at `(32,16,3)`, `21` at `(16,8,3)`), and its `γ`-census is `C_1`
divided by the collapse of `γ(G) = −G(x)/(G_0 + ζ^{m'})`: **`5005 → 2030` (`×2.47`) at `n' = 16`, `21 → 16` (`×1.31`) at `n' = 8`** —
exactly the corpus's layer-one counts of §40 — while at `(32,16,5)` the `46` realisable bases (those meeting the three holes) give
`46` distinct `γ`, no collapse. So **§45's leading-exponent crossing is the unfold read from the singularity**: `4` parameters at
the top, the horizon doubling and the exponent of `C_1` doubling at each unfold, against a fixed budget — with the base case
now explicit and the layer-one collapse as the correction term. The pinned stratum (needs `j ≡ e' \pmod M`)
and the dihedral stratum (needs `ζ^j = x^{m'}`) are the two decorations that the twist phase can switch on at a given level;
neither exists at the singularity (there `m' = 1`, `\deg K = 2M − 2 = 2M − 2 > \deg P − M`… no room for a second coset, and
`ζ^j = x` is the degenerate line).

**62.4 The unfold of a line** `[P]`/`[T]`. A level-`M` carrier line is the unfold of a level-`M/2` carrier line iff its carrier is
**self-similar**, `c(x) = c_{\rm low}(x)(1 + λx^{M/2})`: then the level-`M/2` folded sequence is `s` interleaved with `λs`. The
padded one-root carrier unfolds (`λ = 0`, folded sequence `(0, s_0, 0, s_1, …)`); a full carrier such as `\{0,1,2\}` is not
self-similar and does not. **The tower of structured lines is therefore not a tower of unfolds**: each level's line is its own
object, and what is related across octaves are the *strata* (free, pinned, dihedral), not the lines. This is why the corpus's
"lift" of the `(16,8,3)` line to `(32,16,5)` (§8.5) is not the padded carrier and could not be reconstructed (§49.3): a lift of
the *line* exists only for self-similar carriers, and the twist stratum needs `ζ^j = x^{m'}` besides.

**62.5 Sets unfold by sheets** `[D]`. A multiset on the horizon unfolds to `∏_w(m_w + 1)` multisets one level down (the
distribution of each multiplicity over the two square roots); starting from the singularity `\{1\}^t` this is exactly the octave
profile of G33b, and the corpus's verdict that the profile is "exact but a dead end" stands for the reason §56 makes precise:
the certificate condition is a condition on the *phases* of the locator (a function of the set, not of its profile), and two
sets with the same profile have different phases. What the unfold *does* control is the base `G` and the defect degree; those are
the census. No open item changes. **The prize is not proved.**


---

## 63. The open piece closes, negatively: every `M = 4` mirror certificate is periodic-plus-defect at some sub-period; the pure reflection mechanism closes a certificate only at `M = 2` (2026-09-25; `[T]` exact, `[P]` the reason, `[X]` §60.3)

*Harness: `experiments/o026dw_m4_mirror_is_periodic.py` (~1 min). Asked to investigate the `75/715` condition of §60.3.*

**63.1 What the 75 are** `[T]`. `(32,16,5)`, carrier `\{0,1,2\}`, the lines `j = m'e'` (`e = 1, j = 6`; `e = 3, j = 18`). The
mirror certificates about `κ`, by (full `μ_4`-cosets, `\deg K`):
> odd lifts `κ = e + n/4, e + 3n/4`: **`(2,6)`: `67`** and **`(0,14)`: `8`**; middle lift `κ = e + n/2`: `(2,6)`: `67` only.
The `(2,6)` members are the **pinned periodic stratum** (two full cosets, `G_0 = ζ^{j−e'}` on every one, §57.1) whose six-point
defect happens to be mirror-symmetric — mirror pairs whose half-turn images are also present form two `μ_4`-cosets. The
`(0,14)` members are **six antipodal pairs plus one mirror pair**: the period-2 pinned stratum of §57.4. No mirror certificate
has fewer than four antipodal pairs. *The `k = 2` selection of the scratch run was "the block is two hole-cosets", i.e. the
two-coset base.*

**63.2 Why** `[P]`. At `M = 2` the mirror identity leaves **one** live phase (the top), and the two automatic facts of §52.2 —
the other phase hidden, the top's end-proportionality — close the certificate with nothing left over. At `M = 4` it leaves the
swapped pair `(0, 2)`, automatic when `ζ^j = x^{m'}`, **and** the live self-paired phase `3`: their agreement is one further
condition, and on the mirror family it holds only for periodic sets. At general `M` the reflection identity leaves
`M/2 − 1` such agreements. **The pure reflection mechanism closes a certificate only at `M = 2`**; at `M ≥ 4` a reflection
appears only in combination with a rotation (a periodic block), and the combination's census is the periodic stratum's.

**63.3 `[X]`** §60.3's "the reflection stratum at `M = 4` is real" is withdrawn as stated (corrected in place). What §60 proved
stands and is the reason the mirror sets are the *only* candidates: the paired-phase identity, the hidden self-paired phase and
the twist condition are necessary; they are sufficient only at `M = 2`.

**63.4 The two-mechanism picture, final form for these lines** `[D]`. Rotations (the deck group) give the periodic strata at
every level; reflections give a stratum of their own only at the first level above the horizon (`M = 2`), and everywhere else
they occur only as a symmetry *of the defect* of a periodic set. For the prize this is the sharpest statement so far of §59.6:
**the twist stratum — Step B's layer two — is an `M = 2` mechanism, and on carrier lines the non-clique certificates at the
prize rung would be periodic-plus-defect at some sub-period, rotation strata with pins, `C_1`-shaped.** This is proved on
carrier lines at `n = 32` and conjectured beyond. No open item changes. **The prize is not proved.**

---

## 64. The vector / vertex reading: antipodal pairs are vectors that sum to zero and enter through the sum of their angles; mirror pairs have collinear resultants along the odd axis, the ends see their sum and the evaluation their product; each mirror pair flips the sign of the chord product between the two deep holes; the rectangle table separates the two lifts by the direction of the resultant; the horizon splits into block angles plus `p`·axis (2026-09-25; `[P]`/`[T]`)

*Harness: `experiments/o026dx_vector_reading.py` (~1 min). Asked to treat antipodal pairs as vectors reflected by the symmetries
and to follow their angles; then to continue. Setting `(32,16,3)`, `e = 1`: `x = ζ` (angle `ϑ = 2π/32`), deep holes `±u = ±ζ_{64}`
(angle `π/32`), odd axis `c = 17` (angle `17π/32`), even axis `c = 1` (through `±u`).*

**64.1 Diameters** `[P]`. An antipodal pair is `±e^{iθ}`: **its resultant is zero**, so a block of diameters contributes nothing
to any vector sum — the vector form of the block's transparency (§52.2) — and enters only through the product
`E_0 = ∏(−s^2) = e^{2iΣθ}`: **the pin is the sum of the diameters' angles mod `π`.** Unoriented, a diameter is an angle mod `π`,
i.e. a point of the horizon; the orientation is the sheet. The half-turn fixes every diameter, a reflection in the axis `a`
sends `α ↦ 2a − α`, a rotation adds; the Galois map `1 + n/2` adds `π` to the odd vertices only (a partial orientation flip,
§54.1's "17").

**64.2 The two lifts act alike on diameters and differ by a spin flip on vectors** `[P]`. The even lift `θ ↦ ϑ − θ` and the odd
lift `θ ↦ ϑ + π − θ` differ by the half-turn, which fixes diameters; on angles mod `π` both are the reflection in `ϑ/2`. So
the block cannot tell the lifts apart; the residual's oriented vectors can, and the odd lift is the even lift followed by a
global orientation flip. That is the geometric content of §53.3's `0` versus `5992`.

**64.3 Resultants** `[P]`. For the odd-lift pair `\{s, −x/s\}`: **`s + (−x/s) = 2ie^{iϑ/2}\sin(θ_s − ϑ/2)`** — collinear along
the odd axis for every pair, with signed length `ℓ = 2\sin(θ_s − ϑ/2)`. The residual is a set of `p` collinear vectors.
**The ends see their sum and the evaluation their product**: with `F = ∏_j(z^2 − w_jz − x)`,
> `F_1 = −(−x)^{p−1}Σ_jw_j`, `F_o(x) = −x^{(p−1)/2}∏_jw_j`, hence `γ = −ζ^{cp−m'−n/2}·E(x)·∏_jw_j\big/\big(x^{(p−1)/2}Σ_jw_j\big)` —
a product over a sum of collinear vectors (§52.2, §58.4 in vectors). Flipping both vectors of a pair negates its `ℓ`; for `p` odd
the ratio is invariant (§43). Flipping one vector turns the pair into an even-lift pair, whose resultant lies along the *even*
axis: "wrong spin". The residual's total resultant (`Σ_jw_j`, its magnetisation along the odd axis) must be nonzero, else every
`W` vanishes; over all odd-`p` residuals about `c = 17` it never does (`0` of `16368`).

**64.4 The sign flip** `[P]`. `(u − s)(u + x/s) = −(−u − s)(−u + x/s)`: **each mirror pair flips the sign of the chord product
between the two deep holes**, so `P(u) = (−1)^pP(−u)` on a residual of `p` pairs — the hidden phase iff `p` odd (§52.2, §58.3), as
a statement about the vectors from `±u` to a chord parallel to the `u`-diameter.

**64.5 The rectangle table** `[T]`. For the Klein-four orbit `\{v, −v, v', −v'\}` (`v'` the reflection of `v` in the odd axis):

| piece | sum | product |
|---|---|---|
| diameter `\{v, −v\}` | `0` | `−v^2` |
| odd-lift side `\{v, v'\}` | along the odd axis | `ζ^c` |
| even-lift side `\{v, −v'\}` | perpendicular to the odd axis | `−ζ^c` |
| full rectangle | `0` | `ζ^{2c}` |

The two lifts are told apart by the **direction of the resultant** (and the sign of the product); §59.5's six options per orbit are
the rows of this table (the even-lift side excluded).

**64.6 The horizon split** `[T]`. `ω(S) = ω(\text{block}) + p·c` with `ω(\text{block}) = 2Σ(\text{pair reps}) + (\#\text{pairs})n/2`;
the pin `ω(S) = m' + n/2` fixes the block's angle sum to `m' + n/2 − pc`. Verified on all `5992` dihedral certificates. It explains
why the pure `7`-pair mirror set exists at `e = 1` (`7·17 = 119 ≡ 23 = m' + n/2`) and not at `e = 3` (`7·19 = 133 ≡ 5`): **the pin
selects which (block, residual) splits are allowed**, and a residual's horizon is `p` times its axis because every mirror pair has
the fixed product `ζ^c`.

**64.7 The unified `γ`** `[D]`. For both mechanisms, `γ = (\text{root of unity}) × (\text{product of the vectors from the folded
point to the block's horizon images}) × (\text{residual factor})`: the residual factor is `1/(G_0 + ζ^jG_{m'})` (a chord) on the
periodic strata and `∏ℓ/Σℓ` on the dihedral one. The block always enters as a chord product on the horizon; only the residual
distinguishes the mechanisms. No open item changes. **The prize is not proved.**

---

## 65. The ternary and the wrap: the ternary vector of a set is its sheet imbalance per diameter, the window of the rich rung wraps the cycle of phases by one and re-reads the top phase, and a signed sum of 2-power roots of unity vanishes only by same-angle partners (2026-09-25; `[P]`/`[T]`, with the accident side marked `[D]`)

*Harness: `experiments/o026dy_ternary_wrap.py` (~20 s). The user's intuition: "the ternary is caused when the window wraps the
space in a way that introduces a vector with the same angle." Its three parts, made exact.*

**65.1 The ternary is the sheet channel** `[P]`. One diameter `\{\sqrt w, −\sqrt w\}` of a set carries one of three contents.
§61.2's two quadrature words read them: the fibre sum `c^+(w) ∈ \{0,1,2\}` is the **binary** occupancy, and the twisted fibre
difference **`c^×(w) = \sqrt w\,(c(\sqrt w) − c(−\sqrt w)) ∈ \{0, ±\sqrt w\}`** is the **ternary** content — `0` when the diameter is
empty *or full*, `±1` when one end is present, the sign recording the sheet. The even syndromes read the binary word, the odd
syndromes the ternary word. So the fold *creates* the ternary: §188's trit of a diameter, §248's Littlewood–Offord signs as sheet
variables, and the block's transparency (full diameters are `0` in the ternary channel) are one statement.

**65.2 The wrap** `[P]`. At rung `a = M+1` the window has `M+1` rows for `M` phases: `\mathrm{rows}(q) = ⌊(a+q)/M⌋` is `2` exactly
for the top phase. **The window wraps the cycle of deck-group characters once and lands on the same character twice**; the
second reading is the row `x(Q·ξ) = −γζ^jQ_{m'−1}`, which pairs the two ends of the phase — a periodic boundary condition on
its coefficients: the palindrome (§52.1), the end-proportionality, the pin (§50.4, §56.3), and §191.2's **hole of charge `−1`**
(one row past critical sampling, §195.5). At `a = M+k` the wrap reaches phases `M−1, …, M−k`; at `a = 2M` every phase is read
twice and the line is empty — §56's staircase is the wrap advancing one phase per rung.

**65.3 The same angle** `[P]`. For `n = 2^m` the half-polygon is a `ℚ`-basis of `ℚ(ζ_n)`, so a signed sum `Σ_sv_sζ^s`,
`v_s ∈ \{0,±1\}`, vanishes **iff `v_s = v_{s+n/2}` for all `s`**: every vector is cancelled by a same-sign partner on the same
diameter (281-A in the signed setting; exhaustive at `n = 8`, sampled at `16`). This is the mechanism behind the gap `→`
progression conversion of §59.2, and it is why the block of the dihedral stratum is invisible. The same phrase names two more
exact facts: the odd-lift resultants **all have the same angle** (the odd axis, §64.3), which is why the residual's base point is
one-dimensional; and the deep holes `±u` have the same angle mod `π` (one diameter of the `2n`-gon), which is why the hidden
phase reads `P(u) = −P(−u)`.

**65.4 Where the intuition points beyond what is proved** `[D]`. An accident (K) would be a signed cancellation that holds in
`𝔽_r` **without** a same-angle partner in `ℂ` — a cancellation that exists only on the long circle `𝔽_r^×`, which wraps the
polygon `(r−1)/n` times (§195.3: `X^{r−1}−1 = (X^n−1)(1 + X^n + ⋯)` is the comb of that sampling). On the structured lines
every non-periodic certificate cancels already in `ℤ[ζ]` (§51.3: all minors exactly zero), and the one accident seen is at
`q = 17`, where the long circle *is* the polygon. Structural ternaries cancel along diameters; whether a counterfeit
cancellation can occur at the prize prime is (K), unchanged. No open item changes. **The prize is not proved.**

---

## 66. The remainder form: `γ` is bad iff the hole-completed locator, reduced modulo the deep-hole polynomial `z^M − x`, is proportional to its two ends — and the proof chain this gives (2026-09-25; `[P]`/`[T]`, the chain `[D]`)

*Harness: `experiments/o026dz_remainder_chain.py` (~1 min). Asked whether the framing yields a simpler proof chain.*

**66.1 The remainder form** `[P]`. Since `P(z) = Σ_qz^qQ_q(z^M) ≡ Σ_qz^qQ_q(x) \pmod{z^M − x}`, the vector `U = (Q_q(x))_q` is
**`P \bmod (z^M − x)`** — the locator evaluated at the `M` lifts of the folded point, the deep holes of the line (§59.3), in the
monomial basis of `F[z]/(z^M − x)`; and `W = (Q_{q,0} + ζ^jQ_{q,m'})_q = P_{\rm low} + ζ^jP_{\rm top}` is the low block of `M`
coefficients plus the twisted top block. So on a carrier line
> **`γ` is bad at rung `M+1` iff some `S` has `P_S \bmod (z^M − x) = −γ\,(P_{\rm low} + ζ^jP_{\rm top})`,**
> **plus row `0` of `zP_S \bmod (z^M − x)` against `ζ^jP_{Mm'−1}`;** rung `M+k` reads rows `0..k−1` of `zP \bmod (z^M − x)`.
Verified on every certificate of `(32,16,3)`, `(32,16,4)`, `(32,16,5)`, `(32,16,9)`. In words: *the values of the locator at the
deep holes are proportional to its ends.*

**66.2 The two mechanisms in one line each** `[P]`.
- *Rotation*: `P = G(z^M)K(z)`, `\deg K < M` ⟹ `P \bmod (z^M − x) = G(x)K`, `P_{\rm low} = G_0K`, `P_{\rm top} = G_{m'}K`: proportional
  for every `K`, with `−γ = G(x)/(G_0 + ζ^jG_{m'})`. (All periodic certificates.)
- *Reflection at `M = 2`*: the remainder is `(A(x), B(x))` and the ends `(P_0 + ζ^jP_{D−2}, P_1)`; the mirror family makes row `0`
  vanish on both sides and leaves `B(x)/P_1 = −γ` with the extra row automatic. (All `5992` dihedral certificates.)

**66.3 The chain in this framing** `[D]`.
0. *Reduce to carrier lines* — that the extremal lines have a carrier and a two-term twist. **Open**: the corpus's (R)/(★).
1. *Degree rule* (§56): row by row, each phase is dark or of degree `m'`/`m'−1`. **`[P]`.**
2. *Classification*: remainder proportional to ends ⟹ rotation stratum, or (`M = 2` only) reflection stratum. **Sufficiency `[P]`
   (66.2); necessity `[T]` on the `1600+` surveyed lines at `n = 32` and `[P]` on the mirror family at `M = 4` (§63); open in
   general — this is (O2Z) in this framing, and it absorbs (INT) and (L2b-hi).**
3. *Census*: `C_1`-shaped with at most one pin, plus the transfer-matrix count of the dihedral stratum at `M = 2` (§59.5).
   **`[P]` given 2.**
4. *Field-freeness*: root-of-unity equalities and exact minors — (K) on the line. **`[P]` given 2** (§51).
5. *The crossing*: four parameters at the singularity, the exponent of `C_1` doubling per unfold against a fixed budget (§62,
   §45). **`[P]` given 1–4.**
Two open steps — `0` and the necessity in `2` — where the corpus's `Y` has four ((★)/(F), Step B, (K), (★′)); Step B and (K)
become consequences of `2`. The hard core is unchanged in size, but it is now one statement about one object: *which sets have
their locator's values at the deep holes proportional to its ends.* No open item changes. **The prize is not proved.**

---

## 67. The elementary object, for any line: the weighted wave `(u + γw)·V_T` on the polygon, Def. 4.3 as the vanishing of its first `a` harmonics, its fold, and the structured line as one evaluation atom plus the ends atom (2026-09-25; `[P]`/`[T]`, the atom reading `[D]`)

*Harness: `experiments/o026ea_elementary_object.py` (~2 min). Asked to generalise to the most elementary object and to run the
inductions with trigonometry, linking the circle and the lines in general.*

**67.1 The object** `[P]`. For any words `u, w` on `μ_n`, `(H_uv_T)_j = Σ_xu(x)V_T(x)x^j` — the `j`-th Fourier coefficient over the
polygon of the pointwise product `u·V_T`. So, for **every** line,
> **`γ` is bad at rung `a` iff some `t`-set `T` makes the first `a` harmonics of the weighted wave `f_γ = (u + γw)·V_T` vanish.**
`V_T(e^{iθ}) = ∏_{s∈T}(e^{iθ} − e^{iθ_s})` is the chord-product wave with its phase, and the words are its weights. The set enters
only through the wave, the line only through the weights, the rung only through the band. Verified on `400` certificates of the
structured line, `2000` of a generic carrier line, `2000` of a two-atom line.

**67.2 The fold** `[P]`. `f^+(w) = f(\sqrt w) + f(−\sqrt w)`, `f^×(w) = \sqrt w(f(\sqrt w) − f(−\sqrt w))`, and
`F_{2k}[f] = F_k[f^+]`, `F_{2k+1}[f] = F_k[f^×]` (§61.2 applied to the weighted wave). A gap of length `a` in `f` becomes gaps of
length `⌈a/2⌉`, `⌊a/2⌋` in `f^+`, `f^×` on the horizon — the chain note's (I1), *the fold halves position and length*; the wave folds
by `V_T(z)V_T(−z) = ±V_{T^2}(z^2)` and each word folds into two horizon words. **This is the induction from the horizon for an
arbitrary line**: one weighted wave on `μ_n` becomes two on `μ_{n/2}` with half the gap each, coupled by coming from one `f`.

**67.3 The atom** `[D]`. By partial fractions `Σ_ls_l(u)z^{−l−1} = Σ_xu(x)/(z−x)`: **every word is a superposition of evaluation
atoms**, one per polygon point, and the certificate functional of `u` is the `u`-weighted sum of the atoms' `(V_T(x)x^j)_j`. The
structured line is one evaluation atom at the folded point — poles at its `M` lifts, the deep holes (§59.3) — plus the ends atom
(poles at `0` and `∞`); its certificate is §66's remainder form. The two-mechanism classification of §50–§63 used the single pole
divisor of the atom (the remainder modulo `z^M − x`); for a superposition of atoms the pole divisor is the whole polygon and the
classification is open. *The structured line is the atom of the theory, and the general line is its superposition.* *[Qualified, §71.1: true of the functional, which is linear in the word; false of the strata, which are solutions of a rank condition and do not superpose — §68 finds the reflection strata gone and new pinned blocks on superposed lines.]*

**67.4 The link between the circle and the lines** `[D]`. A line of words is a pencil of weightings of one wave on the circle; the
polygon is the circle sampled at `n` points; the certificate is a band gap of the weighted wave; the fold doubles the angle on
the circle and splits the pencil into quadratures on the line of words; the two mechanisms are the circle's two symmetry types
acting on the wave and seen through the sampling. In this form the corpus's three pictures — records, syndromes, chord products
(§1.3, §11, §195) — are one: the harmonics of `f_γ`. No open item changes. **The prize is not proved.**

---

## 68. The superposition test: the certificate equation is linear in the evaluation atoms, so rotation survives every superposition (with a new pin — the `G`-weighted centroid of the atoms), reflection dies, polygon-point atoms are killed by the locator, no third mechanism appears — and (K) fails: the superposition pin has field accidents at the generic rate, each a certificate stratum present at one prime and absent at another (2026-09-25; `[P]` the algebra, `[T]` exact at `(32,16,3)`, `[M]` the rates)

*Harness: `experiments/o026eb_superposition.py` (~5 min). Asked to run the superposition test: §67.3 said the two-mechanism
classification was proved for one atom and open for superpositions. Setting throughout: `(32,16,3)`, `M = 2`, hole `0`, the
standard ends word `e_0 + ζ^7e_7`, evaluation word `s_i = Σ_kw_kx_k^i` (atoms at the folded points `x_k`), `q = 1179649` and
`q' = 786433`.*

**68.1 Linearity, and what it does to the two mechanisms** `[P]`. The remainder form (§66) is linear in the atoms:
> `Σ_k w_k (P \bmod (z^M − x_k)) = −γ\,(P_{\rm low} + ζ^jP_{\rm top})`.
For `P = G(z^M)K` this reads `Σ_kw_kG(x_k)\,(K \bmod (z^M − x_k)) = −γ(G_0 + ζ^jG_{m'})K`, so:
- **free stratum** (`\deg K < M`): unconditional, `γ = −Σ_kw_kG(x_k)/(G_0 + ζ^jG_{m'})` — the chord-product wave summed over the
  atoms. Present with all `5005` sets on every line tested.
- **pinned stratum** (`\deg K = 2M − 2`, `M = 2`: `K = (z−s)(z−s')`, `s' ≠ −s`): rows `1` and `2` (the wrap row) force
  `ζ^jΣ_kw_kG(x_k) = G_0Σ_kw_kx_kG(x_k)`, row `0` then follows, and `γ = −Σ_kw_kG(x_k)/G_0`. **The superposition pin**: the
  `G`-weighted centroid of the atoms, `Σw_kx_kG(x_k)/Σw_kG(x_k)`, must be the root of unity `ζ^j/G_0`. For one atom it is §51's
  pin `G_0 = ζ^{j−e'}`; for several it is a new identity of roots of unity, or an accident.
- **reflection**: the mirror axis `c = e' + n/2` is tied to the atom's folded point (§52); two half-point atoms have two axes, and
  no set satisfies both (`0` non-periodic certificates on every superposed line below).

**68.2 Half-point atoms** `[T]`. `ζ,ζ^3`: `5005` certificates, `#Bad 4984`; `ζ,ζ^{17}`: `5005`/`4568`; `ζ,ζ^3` with weights `1,2`:
`5005`/`4989`; `ζ,ζ^3,ζ^5`: `5005 + 19`, `#Bad 4994`. The `19` are one pinned block, `G(y) = (y^4 − i)(y^2 − i)` (`i = ζ^8`): the
horizon points `ζ_{16}^{1,5,9,13}` (a `μ_8`-coset) and `ζ_{16}^{2,10}` (a `μ_4`-coset) — **a doubly periodic block, a rotation
within the rotation** — with `K = (z−1)(z−ζ^s)` for the `18` points `s` outside the block and its antipodes, or `K = (z−1)^2`.
Its superposition pin `Σ_kx_kG(x_k) = ζ^{23}Σ_kG(x_k)` holds over `ℂ` (residual `10^{−15}`) and at both primes.

**68.3 The census of superposition pins** `[T]`. Over all `5005` blocks and all unit-weight atom sets of size `1..4` among the `16`
half-points, the pin holds over `ℂ` for `8008, 0, 8, 8` (atom set, block) pairs; every pinned block for `3` or `4` atoms is a
`μ_8`-coset plus a `μ_4`-coset (`24` of the `8008` one-atom pins are such blocks). **Over `F_q` the solution set is the `ℂ`
identities plus accidents**: `0, 1, 4, 14` `F_q`-only solutions by size at `q`, and `0, 0, 8, 17` at `q'`, against `0.1, 0.5, 2.4, 7.7`
and `0.1, 0.8, 3.6, 11.6` expected at the generic rate (trials)`/q`. Every `ℂ` identity holds at both primes. `[M]` `60` random
integer weight pairs on all blocks at both primes: `0` identities, `0` accidents.

**68.4 The accident is a certificate — (K) fails on superpositions** `[T]`. The two-atom line `ζ^{15} + ζ^{29}` has `5024`
certificates at `q` — the `19` of the pinned block `\{1,4,6,10,11,14\}`, which is not doubly periodic and is no identity over `ℂ` — and
`5005` at `q'`. On the single-atom line the census was identical at two primes (§57.5) and every certificate was a root-of-unity
equality (§51, §57.5: "(K) holds on the line"). **On the simplest non-atomic line it does not**: the pinned stratum is governed
by one `F_q`-equation per block, `Σ_kw_k(x_k − ζ^j/G_0)G(x_k) = 0`, and an equation over `F_q` has spurious solutions at rate `1/q`.
The structured line was field-free because its pin compared *single* roots of unity; a superposition compares *sums* of them,
which is exactly where `ℤ[ζ]` and `F_q` part ways. This is the failure mode (K) names (§51, THE_GENERAL_CHAIN), realised.

**68.5 Polygon-point atoms** `[T]`. A vertex atom `x = ζ^2` (folded point a horizon vertex, deep holes `±ζ` on the polygon) is
killed by the locator: every `13`-set `T ⊇ \{1,17\}` has `U = 0`, `W ≠ 0`, hence is a certificate for `γ = 0` — `C(30,11) = 54\,627\,300`
of them, plus the `3003` cliques not containing the diameter `\{1,17\}` with `γ = −G(ζ^2)/(G_0 + ζ^7) ≠ 0`; total `54\,630\,303`,
`#Bad = 2180 = 1 + \#\{\text{distinct clique } γ\}`. No certificate has exactly one of the two lifts in `T` (the pin parity
`2Σb ≡ j − 2` is unsatisfiable for odd `j`, so the only non-degenerate mechanism is the free stratum). Two vertices `ζ^2, ζ^6`:
`C(28,9) + 4290 = 6\,911\,190`, `#Bad 3954`. Atom `ζ` plus vertex `ζ^2`: `22\,153 = 3003` cliques `+` the standard line's census
restricted to `T ⊇ \{1,17\}` (`672 + 1120 + 1424 + 13932 + 2002`) — the polygon-point atom is invisible on the sets containing its
lifts, and the line is the standard line there. (For reference the standard line: `55\,310 = 448 + 2352 + 528 + 3192 + 4095 + 39690 + 5005`
by stratum `(pairs, |R|) = (0,14), (2,10), (4,5), (4,6), (6,1), (6,2), (7,0)`.)

**68.6 What the test settles** `[D]`. (i) The classification *rotation or reflection* survives superposition in the sense that no
third mechanism appeared (`0` sets outside the two on `8` lines, every certificate satisfying the summed remainder form); but the
reflection stratum is an artefact of the single atom, and the pinned rotation stratum becomes field-dependent. (ii) Step 0 of §66's
chain (reduce to carrier lines) cannot be "reduce to one atom": the general line's pins are sums of chord products, and their
vanishing over `F_q` is not a statement about roots of unity. (iii) For the prize this sharpens Step B: on a general line the
excess over the free stratum is a count of `F_q`-solutions of `Σ_kw_k(x_k − μ_G)G(x_k) = 0` over blocks `G` — a generic
equation, whose expected solution count is (number of blocks)`/q` per line; the question is whether the maximum over lines of an
unstructured count can reach the budget, which is the corpus's Step B in its original form and is not answered here. **The prize
is not proved.**

## 69. The emergent-symmetry theorem for the remainder form: the statement, its proved sides checked on sampled sets, and its open side reduced to an exact census with the defect bound read off (2026-09-25; `[P]`/`[T]`/`[C]`)

*Harness: `experiments/o026ec_emergent_symmetry.py` (~2 min; nine engine runs at `n = 16, 32`, two at a second prime). Asked
to state the emergent-symmetry theorem for the remainder form (§66) precisely. §68 is reserved for the superposition test.*

**69.1 Setting and the symmetry group** `[P]`. `n = 2^m`, `F` any field containing `μ_{2n}`, level `M = 2^k` with `2 ≤ M ≤ n/4`,
folded point `x = ζ^{e'}`, `e' = (M/2)e` with `e` odd — a *half-point* of the horizon (`x² ∈ μ_{n/M}`, `x ∉ μ_{n/M}`, §61.1) — twist
`ζ^j`. The deep-hole fibre `Λ = {u : u^M = x}` is one coset of `μ_M` inside `μ_{2n}`, disjoint from the polygon (the deep holes are
off the domain, §59.3), and the stabiliser of `Λ` in the dihedral group of the polygon is
> **`Γ_M(x) = { s ↦ ωs : ω ∈ μ_M } ⊔ { s ↦ c/s : c^M = x² }`,**
dihedral of order `2M`: the deck group and the `M` lifts of the horizon reflection through `x` (§60.1, §61.1). `D = M(m'+1)`;
`S` a multiset on `μ_n` with `|S| = D − 2` (the hole-completed set `T ⊎ R`), `P_S = ∏(z − s) = Σ_{i<D−1}P_iz^i`, `P_{D−1} := 0`,
phases `Q_q(y) = Σ_iP_{q+Mi}y^i`. Two vectors in `F^M` and one scalar each:
- remainder `ρ_x(S) = P_S \bmod (z^M − x) = (Q_q(x))_{q<M}`, and `ρ'_x(S) = x\,Q_{M−1}(x)`;
- ends `ε_j(S) = (P_q + ζ^jP_{Mm'+q})_{q<M}`, and `ε'_j(S) = ζ^jP_{Mm'−1}`.

**69.2 The certificate as a rank condition** `[P]` (= §66.1). `(S, γ)`, `γ ∈ F^×`, is a certificate of the line `(x, j)` at rung
`M+1` iff `ρ_x(S) = −γ\,ε_j(S)` and `ρ'_x(S) = −γ\,ε'_j(S)`, the two sides not both zero; i.e. the `2 × (M+1)` matrix with rows
`(ρ, ρ')`, `(ε, ε')` has rank one. Its `M` minors are elements of `ℤ[ζ]`, each a signed sum of products of points of `S` (§51.2).

**69.3 The strata.**
- `Rot_M(S)`: `S = π^{−1}(B) ⊔ K`, `B ⊂ μ_{n/M}` (so `P_S = P_B(z^M)P_K(z)`), with `|K| = M − 2` (*free*) or `|K| = 2M − 2` and
  `(P_B)_0 = ζ^{j−e'}` (*pinned*, §57.1). `Rot_{M'}` for `2 ≤ M' \mid M`: the same with `M'` in place of `M` (*sub-period*, §57.4).
- `Ref_2(S)`, only at `M = 2`: `S = A ⊔ R`, `A = −A`, `R = −x/R` setwise, `R ∩ −R = ∅`, `|R| ≡ 2 \pmod 4`, and the pin
  `ω(S) = m' + n/2` (§52.3).

**69.4 The theorem (emergent symmetry for the remainder form).**
> **(i) Sufficiency** `[P]`. For `S ∈ Rot_M` with `G := P_B`: `ρ = G(x)P_K`, `ε = (G_0 + ζ^jG_{m'})P_K`, so `(S, γ)` is a certificate
> with **`γ = −G(x)/(G_0 + ζ^jG_{m'})`**, independent of `K`, *iff* `G_0 + ζ^jG_{m'} ≠ 0` (`G(x) ≠ 0` always: `G` has horizon roots and
> `x` is a half-point). When the denominator vanishes the ends side is zero and the remainder side is not, and `S` is a certificate
> for no `γ`. *Selection rules*: `G_0 = (−1)^{|B|}ζ^{MΣB}` is a horizon point up to sign, so on the free stratum the denominator can
> vanish only if **`j ≡ 0 \pmod M`**, while the pinned stratum exists only if `j ≡ e' ≡ M/2 \pmod M` (§57.1): a line has an
> unconditional free stratum or a pinned stratum, never both obstructed. For `S ∈ Ref_2`, `(S, γ)` is a certificate with the
> sine-ratio `γ` of §58.4.
> **(ii) Necessity** `[C]` — (O2Z) on the line. If `(S, γ)` is a certificate of `(x, j)` at rung `M+1`, then `S ∈ Rot_{M'}` for
> some `2 ≤ M' \mid M`, or `M = 2` and `S ∈ Ref_2`. In words: *the certificate equation, a rank condition invariant under `Γ_M(x)`,
> is satisfied by a locator of a subset of the polygon only if a nontrivial element of `Γ_M(x)` stabilises the part of `S` that
> carries it.*
> **(iii) Field-freeness** `[P]` given (ii). The certificate pairs `(S, γ)` are the same over every `F ⊇ μ_n`, because both strata
> compare single roots of unity (§51.2).

**69.5 Why this is the shape of 281-A** `[D]`. A signed sum of `2`-power roots of unity vanishes iff its coefficient function is
antipodal, the half-polygon being a `ℤ`-basis (§65). Applied to the `M` minors of 69.2 this is already proved: each minor vanishes
iff its signed multiset of products cancels diameter by diameter. The open content of (ii) is the lift from a symmetry of the
*products* to a symmetry of the *set*. At an empty defect the lift is O026 §99, octave by octave; at the singularity `M = n/4` it is
§62, where a certificate is forced to be one full coset and a free defect. (ii) interpolates between the two proved endpoints;
the campaign's only other proved instance of an equation forcing a symmetry is the Galois-dilation descent of NS1002 §24, and
both exist only because the conductor is a `2`-power (at a conductor divisible by `3`, triangles cancel).

**69.6 The census** `[T]` (`o026ec`).
- *(i) directly.* `3000` sampled `Rot_M` sets per line at `M = 2, 4, 8` (`(32,16,3)`, `(32,16,5)` with `j = 6`, `(32,16,9)`): every
  one with nonzero denominator is a certificate with the closed-form `γ`, read off Def. 4.3's rows and matched to the engine's
  dump. The *iff* exhaustively on `(32,16,5)` with `j = 4 ≡ 0 \pmod 4`: the `613` free-stratum sets are `565` certificates with the
  closed-form `γ` plus `48` with `G_0 + ζ^4 = 0`, zero ends, nonzero remainder, none a certificate — the `567` of §57.2(b) explained
  (`565` free `+ 2` sub-period). All `5992` sets of
  `Ref_2` on the rung-3 line are certificates by Def. 4.3 directly.
- *(ii) at rung `M+1`, seven lines, nothing outside the strata:* `(32,16,3)`: `5005` free `+ 43785` pinned `+ 6520` `Ref_2` `= 55310`;
  `(16,8,3)`: `21 + 105 + 12`; `(32,16,5)` `j = 3`: `613` free; `j = 6`: `613 + 82061 + 188 + 9` (the last two sub-period `Rot_2`
  with `|K_2| = 2, 0`); `(32,16,9)` `M = 8`: `79` free; `(16,8,5)` `j = 1`: `3`; `j = 2`: `3 + 557`. **The defect bound of (ii) is
  `|K_{M'}| ≤ 2M' − 2` at the sub-period level too** — this closes the parameter left open when the theorem was first stated.
  `(32,16,5)` `j = 4`: `565` free `+ 2` sub-period `Rot_2` (`|K_2| = 0`). The sub-period strata appear at `j = 4, 6` and not at
  `j = 2, 3` (`j = 2` is `27225 + 613` exactly, §57.2); their selection rule involves the period-`2` base and is not written (§57.2(d)).
- *Rung `M+2`* (`|S| = D − 3`, one more row of `zP \bmod (z^M − x)`): pure rotation at some level `M' \mid M`, defect law shifted by
  one — `|K_{M'}| ≡ M' − 3 \pmod{M'}`, `|K_{M'}| ≤ 2M' − 3`: `(32,16,4)`: `4284` with `|K_2| = 1`; `(32,16,6)` `j = 3`: `38` with
  `|K_4| = 1`; `j = 6`: `38 + 17772` (`|K_4| = 1, 5`) `+ 8` sub-period `Rot_2` (six antipodal pairs and one point); `(16,8,4)`: `16`.
  No reflection stratum at rung `M+2`: its residual would be a single point. So the reflection mechanism is a rung-`(M+1)`, `M = 2`
  object, and the rotation mechanism is the whole census one rung up with the defect one point smaller.
- *(iii).* The inventories of `(32,16,3)` and `(32,16,5)` `j = 6` are identical, as sets of certificates, at `q = 1179649` and
  `q = 268435649`.

**69.7 The fold as the bridge, and the status** `[D]`. The census exhibits the fold linking the three directions the theorem
quantifies over: *rungs* (rung `M+k` reads `k` rows of the shifted remainder, and the defect shrinks by one point per rung),
*levels* (the sub-period strata are the rotation mechanism of level `M'` seen from level `M`, exactly the hidden rows of §57.4),
and *fields* (the same sets at two primes). What the fold does not link is the lines themselves (§62.4): the strata are what is
related across octaves. The theorem's open side is one statement, (ii), and the harness turns it into an exact, field-free census
at `n = 16, 32` with no exception. Nothing here bounds anything at the prize parameters. No open item changes. **The prize is not
proved.**

## 70. Clause (ii) at `M = 2` in closed form: the extra row is a vanishing sum (281-A splits the set), the block is transparent, and the rank condition is the tanh-additivity of the residual's real orbit invariants — two orbits impossible, the pole is the reflection stratum, one real statement open (2026-09-25; `[P]`/`[T]`/`[C]`)

*Harness: `experiments/o026ed_m2_closed_form.py` (~1 min). Asked to continue from §69: the open side, taken at `M = 2`.*

**70.1 The two conditions** `[P]`. Rung `3`, `M = 2`, one hole, `|S| = 2m'`, `P = A(z²) + zB(z²)`, `x = ζ^{e'}` (`e'` odd), `u² = x` a deep
hole. §66's certificate is
> **(1)** `A(x)\,P_1 = B(x)\,(P_0 + ζ^j)` (the remainder against the ends), **(2)** `x\,P_1 = ζ^j\,P_{2m'−1}` (the extra row, `γ` cancelled).

**70.2 (2) is 281-A** `[P]`. `P_1 = −ω\,Σ_s s^{−1}`, `P_{2m'−1} = −Σ_s s` (`ω = ∏S`), so (2) reads `Σ_s(ζ^js − xω\,s^{−1}) = 0`: a signed
vanishing sum of `2|S|` roots of unity of `2`-power order. By the `ℤ`-basis of the half-polygon (§65) its coefficient function is
antipodal: with **`c := xωζ^{−j}`** and `φ_c(s) = c/s`, `1_S − 1_{φ_cS}` is invariant under `s ↦ −s`. Hence
> **`S = A ⊔ R'`, `A` antipodal, `R'` the pair-free part of `S`, and `R'` is `φ_c`-symmetric.**
(`S ∖ φ_cS` is antipodal, `S ∩ φ_cS` is `φ_c`-symmetric, and its antipodal part is `φ_c`-symmetric too since `φ_c` commutes with the
half-turn.) The pin of every stratum *is* (2): `p' = |R'|/2 = 1` gives `c = k_1k_2` and `x∏A = ζ^j` (§57.1); `p'` odd with `c = −x`
gives `ω = −ζ^j` (§52.2). Checked on every certificate of `(32,16,3)` and `(16,8,3)`, with the inventory by
`(|S∖φ_cS|/2, |S∩φ_cS∩−S|/2, p', c = −x)` printed.

**70.3 The block is transparent and (1) is tanh-additive** `[P]`. `P = E(z²)F(z)`, `F = P_{R'} = ∏_i(z² − w_iz + c)`, **`w_i = r_i + c/r_i`**
one invariant per `φ_c`-orbit; `F_0 = c^{p'}`, `F_1 = −F_0(Σw)/c`, `ζ^j = xω/c`. Then (1) becomes `−F^e(x)\,Σ_iw_i = F^o(x)\,(c + x)`: `E_0`
and `F_0` cancel, the block enters only through `c`. With `α = x + c` and `F(±u) = ∏(α ∓ w_iu)`,
> **`∏_i \dfrac{α − w_iu}{α + w_iu} = \dfrac{α − (Σ_iw_i)u}{α + (Σ_iw_i)u}`**, i.e. with `s_i = w_iu/α`: **`\tanh(Σ_i\operatorname{artanh}s_i) = Σ_is_i`**,
> equivalently `Σ_{k\ \mathrm{odd},\ k ≤ p'+1}\big(e_k(s) − e_1(s)e_{k−1}(s)\big) = 0` (`e_{p'+1} := 0`).
The `s_i` are **real** on the circle: `c = xτ`, `τ = e^{iψ}`, `r_i/u = e^{iθ_i}` (`θ_i` an odd multiple of `π/n`), and
**`s_i = \cos(θ_i − ψ/2)/\cos(ψ/2)`**; the pole `ψ = π` is `c = −x`, the odd lift of §60. §6's tangent-parity identity is this
identity at the pole.

**70.4 Two orbits are impossible** `[P]`. `p' = 2`: the condition is `x\,e_1e_2 = 0`. `e_2 = 0` needs `r² = −c`, i.e. `r` and `c/r`
antipodal; `e_1 = 0` is a vanishing sum of the multiset `R'`, which 281-A makes antipodal. Both contradict pair-freeness.
(`0` of `2000` sampled two-orbit sets with (2) built in satisfy (1).) `p' = 1` is vacuous: the pinned stratum, free.

**70.5 The pole is the reflection stratum** `[P]`. At `c = −x` every factor `(1 − s_i)/(1 + s_i)` is `−1`, so the condition is
`(−1)^{p'} = −1`: `p'` odd and nothing else — `Ref_2`'s sufficiency rederived, and its necessity *at the pole*. For `p'` even the top
term `x^{p'/2}e_1e_{p'}` survives, nonzero by 70.4's two facts.

**70.6 What is open in (ii) at `M = 2`** `[C]`, one real statement. *For `p' ≥ 3`, the tanh-additivity of
`s_i = \cos(θ_i − ψ/2)/\cos(ψ/2)` over a pair-free `φ_c`-symmetric set has no solution with `\cos(ψ/2) ≠ 0`.* `[T]` at `n = 16, 32`:
every certificate with `p' ≥ 3` has `c = −x` (`7981` of `55310`; `21` of `138`), none another axis (§60.3's "no other axis" in this form).
Then (ii) at `M = 2` follows: (2) splits `S`, 70.4–70.5 leave `p' ≤ 1` (rotation, free or pinned) or the pole with `p'` odd (reflection).

**70.7 The extra row is redundant at `n = 16`** `[T]`, `[C]` in general. Exhaustively on the `4368` multisets `S = T ⊎ \{0\}` of `(16,8,3)`:
(1) holds on `138`, (2) on `170`, both on `138` = the certificates. So (1) and (2) together are Def. 4.3, and at `n = 16` (2) follows
from (1) — 281-A enters through the rank condition alone there. This is not formal (they are two different minors of the `3 × 2`
matrix) and is not claimed beyond `n = 16`.

No open item changes: (ii) at `M = 2` is reduced to 70.6, a statement about real numbers attached to one reflection of the polygon,
and (ii) at `M ≥ 4` is untouched. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

## 71. What the superposition test means for the elementary object: the atom is elementary for the equation and not for the strata; the elementary object is the pair (pole divisor of the weights, circle symmetry preserving it); reflection needs the evaluation divisor to be a single orbit of the inversion, which unifies §63 and §68; and symmetry kills rows while the field fills the rest (2026-09-25; `[P]` the orbits, `[T]` the censuses, `[D]` the framing)

*Harness: `experiments/o026ed_symmetry_kills_rows.py` (~3 min). Asked what §68 means for §67's framing. Setting `(32,16,3)`, `M = 2`,
hole `0`, `q = 1179649`, the ends word `e_0 + ζ^je_7` with the twist `j` varied.*

**71.1 The atom reading, qualified** `[D]`. §67.3 said "the structured line is the atom of the theory and the general line its
superposition". That is true of the *functional* — the harmonics form is linear in the word and §68 verified the summed
remainder form on every certificate — and false of the *strata*: a certificate is a rank condition, and the solution set of a
rank condition does not superpose. Strata of a superposed line are not unions or intersections of the atoms' strata (reflection
strata vanish, pinned blocks appear that belong to no atom). Qualified in place at §67.3.

**71.2 Tuning the twist does not revive reflection** `[T]`. For the pair `ζ, ζ^3` the inversion swapping the two folded points
has `κ^2 = x_0x_1 = ζ^4`, so the naive analogue of §60's twist condition `ζ^j = x^{m'}` is `ζ^j = κ^7 = ±ζ^{14}`. At
`j = 7, 14, 30, 15, 31, 6, 22`, and for the pair `ζ, ζ^5` at `j = 7, 21, 5`, every certificate is a clique: `5005` for odd `j`,
`4690 = 5005 − 315` for even `j` (the `315` cliques with `2Σb ≡ j` have `G_0 + ζ^j = 0`, ends identically zero, and are not
certificates). The reflection stratum is not a matter of the twist.

**71.3 Reflection needs a single evaluation orbit** `[P]`. An inversion `z ↦ κ/z` preserves the divisor `\{z^2 = x_0\} ∪ \{z^2 = x_1\}`
iff `κ^2 = x_0x_1` (or the pair is antipodal on the horizon, a `μ_4`-symmetric divisor with more inversions). Over all `256` pairs of
half-point atoms and all `κ ∈ μ_{64}`, **the divisor is a single orbit of the inversion in exactly `16` cases: one atom with the odd
lift `κ = −x`** — every other (divisor, inversion) pair has two or three orbits. At `M = 4` the four lifts `\{z^4 = x\}` are preserved
by `κ ∈ μ_4u^2` and split into two or three orbits, never one. The reflection mechanism is the antisymmetry `P(u) = (−1)^pP(−u)`
of the locator on the orbit `\{u, −u\}` (§64.2); with two orbits there are two antisymmetries and nothing forces the *sum* of the
remainders to vanish. **So §63 (reflection closes only at `M = 2`) and §68 (reflection dies under superposition) are one statement:
the evaluation divisor must be one orbit of the reflection, i.e. two points, i.e. one atom at `M = 2`.**

**71.4 Symmetry kills rows, the field fills the rest** `[T]`/`[D]`. A certificate at rung `a` is the proportionality of `a` rows,
`a − 1` equations. What a symmetry of the weights and the wave leaves over is the codimension of the stratum, and each remaining
row costs a factor `1/q` unless it is an equation between roots of unity:

| situation | rows left | decided by |
|---|---|---|
| free rotation | `0` | nothing — unconditional |
| pinned rotation, one atom | `1` | equality of two roots of unity (faithful in `F_q`) |
| pinned rotation, superposition | `1` | an equation in `ℤ[ζ]`, accidents at rate `1/q` (§68.4) |
| reflection, one orbit | `0` | parity and the horizon pin (§52) |
| no symmetry | `a − 1` | generic, rate `q^{−(a−1)}` |

Tested: **every folded evaluation word** — `5` random vectors `s ∈ F_q^8` with the standard ends, and `3` lines with both words random
folded — has exactly the `5005` cliques as certificates, with `γ = −⟨s, G⟩/(G_0 + ζ^j)` (resp. `−⟨s,G⟩/⟨t,G⟩`) on every one; a pinned
accident would cost `1/q` per block (expected `0.004` per line) and none occurred. **Three random unfolded evaluation words** with the
standard ends: `0` certificates (two generic rows over `2·10^8` sets, expected `10^{−4}`). This is why the survey's random lines were
empty and why the superposed lines had an excess: the deck group pays for all rows but one, and one generic equation over `5005`
blocks is solved about `5005/q` times.

**71.5 The framing, re-centred** `[D]`. The elementary object is the pair *(pole divisor of the weights, symmetry of the circle
preserving it)* acting on the wave `V_T`; a band gap has a reason only when the wave is an eigenfunction of that symmetry and the
two words see matching eigenvalues (the pin). In harmonic terms: a horizon function has spectrum in `Mℤ` and such spectra are closed
under multiplication, so `G(y^M)` mixes harmonics only within residue classes — the phases, the rows of the phase matrix — and every
folded word inherits this; an inversion reverses the spectrum with a phase, and closes the gap only on a two-point evaluation
divisor. The fold transports only the deck-group structure (spectral support mod `M`) from octave to octave: reflection and
field-freeness are properties of the atom at one octave, not inductive properties of lines. **The inductive invariant is the phase,
not the atom.** For the prize the question is unchanged in substance and sharpened in form: whether some line at the prize rung
leaves a single generic row over enough blocks — Step B. **The prize is not proved.**

---

---

## 72. The rung induction: one added point, the same `γ`, exact in both directions on one line — the certificates of rung `a` are the intersections of pairs of rung-`(a−1)` certificates for the same `γ` that differ in one point (2026-09-25; `[P]`/`[T]`, the reading `[D]`)

*Harness: `experiments/o026ee_rung_induction.py` (~4 min). Asked whether there is an induction on a small elementary object that covers
all cases; and how the rung relates to the fold.*

**72.1 The shift identity** `[P]`. Fix a line `(u, w)` and `γ`, and let `H = H_u + γH_w` act on locators through the syndromes. Since
`V_{T∪\{s\}} = (z − s)V_T`,
> **`(Hv_{T∪\{s\}})_k = (Hv_T)_{k+1} − s\,(Hv_T)_k`**
for every `k` with `k+1` inside the window (the rung-`(a−1)` Hankel of `T ∪ \{s\}` uses the same `D` syndromes as the rung-`a` Hankel of `T`).

**72.2 Up and down** `[P]`.
- *Up.* If `T` is a rung-`a` certificate for `γ`, then for every `s ∉ T` the rows `0..a−2` of `Hv_{T∪\{s\}}` vanish: `T ∪ \{s\}` is a
  rung-`(a−1)` certificate for the *same* `γ` — unless it is "both zero" (`H_uv` and `H_wv` both vanishing on the window), which
  Def. 4.3 excludes and which requires the `u`-rows and the `w`-rows of `T` to be geometric with ratio `s`.
- *Down.* If `T ∪ \{s\}` and `T ∪ \{s'\}` are rung-`(a−1)` certificates for `γ` with `s ≠ s'`, subtracting the two identities gives
  `(s − s')(Hv_T)_k = 0` for `k ≤ a−2`, then `(Hv_T)_{k+1} = 0` from either: `T` is a rung-`a` certificate for `γ`, and not both zero
  since `T ∪ \{s\}` is not.
> **`\mathrm{Cert}_a(γ) = \{T : T∪\{s\} ∈ \mathrm{Cert}_{a−1}(γ)\ ∀s ∉ T\} = \{T : \text{two distinct such } s\}`** — the rung-`a`
> certificates for `γ` are the intersections of pairs of rung-`(a−1)` certificates for `γ` one move apart.
The base is rung `1`, where every `t`-set is a certificate for its own `γ_1(T) = −φ_u(V_T)/φ_w(V_T)`; rung `2` is the level sets of
`γ_1` closed under one move (§53's horizon fibre); rung `a` is that closure iterated `a−1` times. Same line, same `γ`, no fold, no
coupling, through every hole period of the line. Moves onto an existing point (the hole inside `T`) are the multiset case and
obey the same identity with a double root.

**72.3 The census** `[T]` (`o026ee`). One line object (the structured rung-3 line of `(32,16)`: `M = 2`, hole `0`, `e = 1`, `j = 7`) run
at rungs `2, 3, 4, 5`: `543512` rung-2 certificates (`24956` bad `γ`) `→ 55310 → 4284 → 189` (`167` bad `γ`), each rung rebuilt
*exactly* from the previous one by 72.2's down rule (the single-move keys discarded: `6558278`, `633350`, `47439`), and the up rule
holding on every `(T, s)` pair (`1050890`, `85680`, `3969`, including moves onto the hole) with **`0` both-zero exceptions**. Same at
`(16,8)`: `796 → 138 → 16 → 1`, `0` exceptions. The staircase of §4 is this induction seen from outside.

**72.4 Rung and fold** `[D]`. The rung is a count — the length of the band gap of the weighted wave (§67.1), additive. The fold is a
map — the covering of the polygon by its horizon, which halves the gap (§67.2) and the conductor. The level `M = M_h(a)` is how many
folds fit before the gap is one row, which is why the phase matrix of rung `a` is built at level `M_h(a)`. The two inductions walk
two axes of the plane (conductor, gap): the rung induction along a row (gap down by one, same line, `γ` carried along, exact both
ways); the fold induction diagonally (both halved, one line becoming two horizon words that share `γ`, exact only as a coupled pair
— §67.2, and the coupling is where §53 and §62 stall; carrier lines do not form a tower, §62.4). They commute: folding the shift
identity gives the shift identity on each horizon word. Rotations survive both moves, reflections survive the fold at `M = 2` only,
and §69's shifting defect across rungs `M+1`, `M+2` is the rung axis seen from the fold's point of view.

**72.5 What this does to (ii)** `[D]`. In §66's terms, the collinearity of `M+1` points at rung `M+1` is the collinearity of `M` points at
rung `M` for two locators one move apart. The strata of rung `a` are the move-closed pieces of rung `a−1`: the defect is move-free
(rotation, "the defect is census-free"), the block is not (the pin and the sine ratio select which block moves keep `γ`). Clause (ii)
at rung `M+1` restated: *which pairs of rung-`M` certificates of the level-`M` line for one `γ` differ in one point*. On the level-`M`
line rung `M` reads every phase once with no extra row: it is `Φξ ∥ Φη` alone on sets one point larger, and its census is known only
at `M = 2` (72.3's `543512`). `[X]` The first wording of this paragraph cited §69.6(c)'s "pure rotation with defect `≡ −3`" for rung
`M`; that census is rung `M'+2` of the level-`M'` line, not rung `M` of the level-`M` line (the induction never leaves its line, and the
level-`M` line read at rung `M` is not a carrier line of level `M/2`) — corrected in place. At `M = 2` the answer is §70: the pairs are the moves inside a defect, the
pinned pair, and the odd mirror residual. Nothing is classified by 72.2 alone; it converts each rung's classification into a move
statement on the previous rung, with `γ` fixed. No open item changes. **The prize is not proved.**

## 73. The rung-`M` census of the level-`M` line: every phase read once, no extra row, every certificate in the free stratum with one closed form at `M = 4` (`j = 3`) and `M = 8`; the transfer to rung `M+1` by the rung induction; the four base types of the `j = 6` line already present at rung `4`; and the field entering at rung `M` exactly when there is one minor (2026-09-25; `[T]` census lane 19, `[P]` closed form and transfer lane 05, `[T]` field)

*Harness: `experiments/o026ef_rung_M_census.py` (~4 min). Joint with the parallel lane (proxigap-05), which classified the censuses, found the
closed form and the transfer argument, and corrected §14 step 5: the input the rung induction needs is the level-`M` line read at rung `M`,
not the rung-`(M+2)` census of the level-`M/2` line (§69.6). Lines: level `4` = `(32,16,5)`, holes `\{0,1,2\}`, `x = ζ^2`, twist `j = 3` or
`6`; level `8` = `(32,16,9)`, holes `0..6`, `x = ζ^4`; level `2` = `(32,16,3)`, hole `0`, `x = ζ`, `j = 7`.*

**73.1 The object** `[P]`. At rung `a = M` on the level-`M` line, `rows(q) = ⌊(M+q)/M⌋ = 1` for every phase: the certificate is the pure
rank-one condition on the `2 × M` matrix of phase points `(Q_q(x),\ Q_{q,0} + ζ^jQ_{q,m'})_q` — `M − 1` minors, no wrap row — on sets one
point larger than at rung `M+1` (`|S| = D − 1`). Rung `M+1` is this plus the wrap row (§65.2; at `M = 2` the 281-A row of §70.2).

**73.2 The census** `[T]`, lane 19.

| line | rung | `#certificates` | `#Bad` | free-stratum closed form |
|---|---|---|---|---|
| level 4, `j = 3` | 5 | 613 | 46 | 613 / 46 |
| level 4, `j = 3` | 4 | 5 876 | 56 | 5 876 / 56 |
| level 4, `j = 3` | 3 | 39 529 | 1 034 | 38 465 (a phase unread; census exceeds it) |
| level 8 | 9 | 79 | 4 | 79 / 4 |
| level 8 | 8 | 1 000 | 4 | 1 000 / 4 |
| level 8 | 7 | 8 100 | 4 | 8 100 / 4 (rung `M−1` still pure free at the singularity) |
| level 4, `j = 6` | 5 | 82 871 | 32 | (four types, below) |
| level 4, `j = 6` | 4 | 309 181 | 32 | (four types, below) |

**73.3 The closed form** `[P]`, lane 05. On the level-`M` line with carrier `R` (`|R| = M−1`) at rung `a`, `t = N − a`, with `B` over the
`m'`-subsets of the horizon and `h_B = |\mathrm{cosets}(B) ∩ R|`:
> `\#\mathrm{Cert}(a) = Σ_B \binom{n − Mm' + h_B}{t − Mm' + h_B}`, `\#\mathrm{Bad}(a) = \#\{B : t − Mm' + h_B ≥ 0\}`
(the defect draws `t − (Mm' − h_B)` points from the `n − Mm'` points outside the cosets and the `h_B` holes that may be doubled). It
reproduces every entry of 73.2 for `j = 3` at rungs `4, 5` and for level `8` at rungs `7, 8, 9`. The `46` versus `56` at level `4` is not
new `γ` appearing at rung `4`: it is the ten bases whose cosets miss every hole dropping out at rung `5` for lack of points. At the
singularity the bad set is `4` at all three rungs, one per horizon point (§62).

**73.4 Classification** `[T]`. `j = 3`, rung `4`: all `5 876` certificates have exactly `m' = 3` full `μ_4`-cosets and
`γ = −G(x)/(G_0 + ζ^jG_{m'})`, and the `56` bases give `56` distinct `γ`. Level `8`, rungs `7` and `8`: every certificate has one full
`μ_8`-coset, four bases, four `γ`. `j = 6`, rungs `4` and `5`: exhaustively four types and nothing else —

| type | rung 4 | rung 5 (§69.6) |
|---|---|---|
| free: `m'` cosets, `γ = −G(x)/(G_0 + ζ^jG_{m'})` | 5 876 | 613 |
| pinned: `m'−1` cosets with `G_0 = ζ^{j−e'}`, `γ = −G(x)/G_0` | 301 008 | 82 061 |
| sub-period `\mathrm{Rot}_2`, no full `μ_4`-coset (six or seven antipodal pairs) | 2 040 | 188 |
| sub-period `\mathrm{Rot}_2`, one full coset (five pairs) | 257 | 9 |

and **the bad set is the same `32` values of `γ` at rungs `4` and `5`**. On the `j = 6` line `γ` is not injective across types (the free
type alone has `20` distinct `γ` for `56` bases), so the transfer below is a `[T]` fact there, not yet a proof.

**73.5 The transfer** `[P]`, lane 05. By §72, rung-`(M+1)` certificates for `γ` are the intersections of pairs of rung-`M` certificates
for `γ` one move apart. *If every rung-`M` certificate for `γ` contains the cosets of one base `B(γ)`*, then a rung-`(M+1)` certificate
`T = (T ⊔ \{s\}) ∩ (T ⊔ \{s'\})`, `s ≠ s'`, contains `\mathrm{cosets}(B(γ)) ∖ R` too, so `S_T` is `B(γ)`'s cosets plus a defect of the
right size: the free stratum. Hence **clause (ii) at rung `M+1` on the `j = 3` level-`4` line and on the level-`8` line is `[P]` given
the two `[T]` facts of 73.4 (rung `M` is free stratum; `γ(B)` injective) and nothing about rung `M+1`.** Checked directly in the
up-direction: every one-point extension of every rung-`(M+1)` certificate on those two lines (`613 × 20` and `79 × 24`) is a rung-`M`
certificate with the same `γ` and the same base, `0` failures. The classification has moved one rung down, to the object of 73.1,
which is the one §14 states once.

**73.6 Where the field enters** `[T]`. Rung `M` has `M − 1` minors. At `M = 2` there is one, codimension `1`, and the rung-`2` census of
the level-`2` line has `543 512` certificates at `q = 1179649` against `543 592` at `q' = 786433` — `80` certificates and `20` values of `γ` apart (`24 956` against `24 976` bad), the accidental
solutions of one equation over `∼2·10^8` sets; the free stratum there is `101 530` by 73.3, and the rest is the reflection stratum
and the accidents. At `M = 4` there are three minors and rung `4` is `5 876 / 56` at both primes. This is §71.4's row count seen at
rung `M`: the rung-`M` reading is clean exactly when `M ≥ 4`, and at `M = 2` it is where reflection *and* the field live.

**73.7 Status** `[D]`. The one necessity statement the chain needs at `M ≥ 4` is now: *at rung `M` on the level-`M` line, all phases read
once, every certificate is a free-stratum set* — `[T]` at `M = 4` (`j = 3`) and `M = 8`, false at `M = 2`, and at `j = 6` the statement
must include the pinned and sub-period types, with the transfer then a `[T]` fact because `γ` collides across types. It does not go
further down for free in general: at level `4` rung `M − 1` leaves a phase unread and exceeds the free stratum (`39 529` against
`38 465`), though at the singularity rung `7` is still exactly the free stratum (`8 100`). What is open: the
rung-`M` statement itself as a theorem (`M − 1` simultaneous minors in `ℤ[ζ]`, the products-to-set gap of §69.5 with `M − 1` equations
instead of one), and the `γ`-collision case analysis on lines with several types. Nothing here bounds anything at the prize
parameters. **The prize is not proved.**

**73.8 The `γ`-collisions on the `j = 6` line are the pin or the twist reflection** `[T]`+`[P]` (added after the census; harness (f)).
The transfer of 73.5 needs "same `γ` ⇒ same base", which fails on the `j = 6` line (the free type has `20` distinct `γ` for `56` bases).
Every collision is structural:
- **Pin collisions.** `4` values of `γ` are each shared by the six completions `B ⊔ \{c\}` of one pinned `2`-coset base `B` (`G_0 = ζ^{j−e'}`).
  Proof: `γ(B ⊔ \{c\}) = −G(x)(x − y_c)/(−y_cG_0 + ζ^j)` is a Möbius function of the horizon point `y_c`, constant iff `xG_0 = ζ^j` — the
  pin. So a pinned base and all its completions share one `γ`, and a pinned rung-`5` set has one-point extensions of both types:
  `11 988` of the `82 061` pinned rung-`5` certificates do, `184` of the `188` sub-period ones have extensions of both sub-period types.
- **Reflection collisions.** The other `16` values are each shared by exactly two bases, `B` and `1 − B \pmod 8` — the horizon reflection
  `y ↦ x²/y` through the folded point. Proof: `γ(B) = γ(x²/B)` for **all** `B` iff `(x^{m'} − ζ^j)(∏y_b − (−1)^{m'}x^{m'}) = 0`, i.e. iff
  **`ζ^j = x^{m'}`** — §60's twist condition (`x = ζ^2`, `m' = 3`, `x^3 = ζ^6`). On `j = 3` it fails and the `56` `γ` are distinct. *The
  condition that produces the reflection stratum at `M = 2` produces, at `M = 4`, the collapse of free bases under the horizon
  reflection (and the sub-period strata) instead of a reflection stratum.*
- **Transfer repaired.** Every one-point extension of every rung-`5` certificate is a rung-`4` certificate for the same `γ` (`0` failures
  in `82 871 × 20`), and every rung-`5` certificate contains the common coset core of its `γ` at rung `4` (`4` pinned cores, `28` empty).
  Two bases with the same `γ` can be one move apart only if adjacent (`|B_1 ∩ B_2| = m' − 1`: disjoint bases need `24` points in a
  `13`-set), and adjacent bases share `γ` iff their common part is pinned (a non-constant Möbius map is injective, `[P]`). The one
  step that is census, not algebra: *no base outside the six completions of a pinned `C` shares `γ_{\rm pin}(C)`* — a root-of-unity
  identity `γ(B') = γ_{\rm pin}(C)` with `B' ⊅ C`, `[T]` on the line (exactly six per pinned `γ`). With it, on the `j = 6` line clause
  (ii) at rung `5` is `[P]` for the free and pinned types given the rung-`4` census; the sub-period types need the same lemma at
  period `2`, not written.
- **The two collapses are one** (lane 05). Under the twist condition `ζ^j = x^{m'}` the pin reads `G_0 = ζ^{j−e'} = x^{m'−1} = x²`
  (`m' = 3`), and for a `2`-coset base `G_0 = yy'`, so **the pinned `2`-coset bases are exactly the orbits `\{y, x²/y\}` of the
  horizon reflection through `x`**. A `3`-base cannot be reflection-invariant (all orbits have size `2`), so every base is either an
  orbit plus one coset (`4 × 6 = 24` bases, `γ` constant on the six completions) or disjoint from its mirror (`32` bases in `16`
  pairs): `24 + 32 = 56` bases, `4 + 16 = 20` values of `γ`. **Under the twist condition the `γ`-map on bases is invariant under the
  horizon reflection, its fixed `2`-element sub-bases are the pinned ones, and the reflection mechanism at `M ≥ 4` is this symmetry
  of the `γ`-map — a collapse of the census, not a stratum.** At `M = 2` the same condition produces `\mathrm{Ref}_2`, where the
  reflection acts on the set because there the base *is* the set; at `M ≥ 4` the deep-hole fibre is not one orbit of the inversion
  (§71.3), so the reflection cannot act on `S` and acts on the horizon, on `B`. This closes the loop with §60 and §63.

## 74. The level-`M` line read at level `M/2` is a superposition of two antipodal atoms, and the sub-period strata are the rank drop of the lower base: the reshape law, the fibre-sum / twisted-difference form of the evaluation functional, the two spike pairs of the lower ends word, and every sub-period certificate of the `j = 6` line explained by its base `B` alone (2026-09-25; `[P]` the reshape, `[T]` the census, `[D]` the unification)

*Harness: `experiments/o026eh_level_half_reading.py` (~1 min). Joint with the parallel lane, which supplied the second spike pair and
the general form of the phase span. This is a reading of one line at two levels (the phase-matrix reshape `Φ_{M/2}` interleaves rows
`q` and `q + M/2`), not a tower of two lines, so it is not §62.4's obstruction.*

**74.1 The reshape law** `[P]`. `P = Σ_{q<M} z^qQ_q(z^M) = Σ_{q<M/2} z^qR_q(z^{M/2})` with `R_q(w) = Q_q(w²) + wQ_{q+M/2}(w²)`. Hence, with `u² = x`,
> `Q_q(x) = \tfrac12(R_q(u) + R_q(−u))`, `Q_{q+M/2}(x) = \tfrac{1}{2u}(R_q(u) − R_q(−u))`:
the level-`M` evaluation functional on the phase pair `(q, q+M/2)` is the fibre sum and the twisted fibre difference (§67.2) of the
level-`M/2` evaluation at the two antipodal half-point atoms `±u`. In word terms the horizon word `U(y) = Σx^iy^i` read at level `M/2` is
`U(w²)`, syndromes `x^i, 0, x^{i+1}, 0, …` `= \tfrac12(u^k + (−u)^k)`: **two atoms at `±u` with equal weights**. The level-`M` ends functionals
on the pair read `R_{q,0} + ζ^jR_{q,2m'}` and `R_{q,1} + ζ^jR_{q,2m'+1}` (lane 05): two spike pairs, `(0, 2m')` and `(1, 2m'+1)`, per lower phase.
So the lower reading is a two-atom line with a *non-standard* ends word — two conditions per phase — and §68's centroid formula (one
end-to-end spike pair) does not apply to it verbatim. Verified on `2000` random locators.

**74.2 The sub-period shape** `[P]`/`[T]`. `S = π_2^{−1}(B) ⊔ K`, `P = G(z²)K(z)`, `G` the locator of `B` in `w = z²`, `G = G^e(y²) + yG^o(y²)`.
For `\deg K < M/2 = 2` the level-`4` phases are `(k_0G^e, k_1G^e, k_0G^o, k_1G^o)`: `\dim V_S = 2`, and the certificate is `v_e ∥ v_o` with
`v_e = (G^e(x), ℓ'(G^e))`, `v_o = (G^o(x), ℓ'(G^o))`. For `2 ≤ \deg K < 4` they are `(k_0G^e + k_2yG^o,\ k_1G^e + k_3yG^o,\ k_2G^e + k_0G^o,\ k_3G^e + k_1G^o)`:
`\dim V_S = 3`, and the certificate is `v_e ∥ v_o ∥ v_{yo}`, `v_{yo} = (xG^o(x), ζ^jG^o_2)`. In general (lane 05): for `S = π_{M'}^{−1}(B) ⊔ K` the
level-`M` phases are combinations of `y^iG^{(r)}` with `G^{(r)}` the level-`(M/M')` phases of `P_B` and `i < ⌈(\deg K+1)/M'⌉`, so **the phase span
is generated by the periodic part and the collinearity is a condition on `B` alone, the defect supplying only coefficients.** On the
`j = 6` line: rung `4`, the `48` seven-pair and `257` one-coset sets have rank `2` and `v_e ∥ v_o`, the `1992` six-pair sets have rank `3` and
`v_e ∥ v_o ∥ v_{yo}`; rung `5`, `188` six-pair (rank `3`) and `9` one-coset (rank `2`); `0` exceptions; `157` distinct bases `B` at rung `4`, `37`
at rung `5`.

**74.3 One fact, three appearances** `[D]`. Reflection closes a certificate only at `M = 2` (§63); reflection dies under a superposition
of two atoms (§68, §71.3); the sub-period strata of §69.6 exist. The level-`M/2` reading of a level-`M` line is a two-atom
superposition, so it can carry rotation at period `M/2` (the sub-period `\mathrm{Rot}_2`) but no reflection, and what plays the pin there
is a rank condition on the lower base `B` — the horizon's reflection-type solutions appear as strata carried by `B`, whose residual on
the horizon is the carrier. **At `M = 2` the statement "the base carries the degeneracy" fails**: in `\mathrm{Ref}_2` the antipodal block
is transparent (§70.3) and the non-periodic residual carries it through the tanh identity; at `M ≥ 4` it holds on every certificate
measured (lane 05's caveat to E4). Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 75. The reflection lifts in matrix form: a row permutation times a diagonal of deck characters, with every row reversed through the horizon reflection; a symmetry of the certificate equation iff `ζ^{2j} = x^{2m'}`; a symmetric set is collinear in pairs, so the certificate closes for free iff there is one pair, `M = 2` (2026-09-25; `[P]`/`[T]`; lane 05, matrix side)

*Harness: `experiments/o026eg_reflection_matrix_form.py` (~1 min, no engine runs). The matrix half of the split agreed with lane 19
(trigonometry for rotations, matrices and diagonals for reflections); parametric in `M`, one fold at a time.*

**75.1 The transformation law** `[P]`. For a lift `σ_t(s) = ζ^{κ_t}/s`, `κ_t = e + tn/M`, and `|S| − q = q' + Mβ`:
`P_{σS}(z) = ((−1)^{|S|}/ω)\,z^{|S|}P_S(ζ^κ/z)` (`ω = ∏S`), hence on phases
> **`Q^σ_q(y) = c\,ζ^{κq'}\,y^β\,Q_{q'}(x²/y)`**, `c = (−1)^{|S|}/ω`, i.e. `[y^α]Q^σ_q = c\,ζ^{κq'}x^{2(β−α)}Q_{q',β−α}`.
Row `q` of `σS` is row `q'` of `S` reversed through the horizon reflection `y ↦ x²/y` (`ζ^{κM} = x²` for every lift) and scaled by
`ζ^{κ_tq'} = ζ^{eq'}(ζ^{n/M})^{tq'}`: the `M` lifts differ only by the `M` characters of the deck group on the rows. A permutation times
a diagonal. For `|S| = D − 2` the permutation is the anti-diagonal `q ↦ M−2−q` on `q ≤ M−2` (`β = m'`), and the top row goes to itself
with `β = m'−1`, i.e. onto the shifted pair of §1.

**75.2 Covariance** `[P]`. `ρ_q(σS) = c\,ζ^{κq'}x^{m'}ρ_{q'}(S)` always (`x` is fixed by `y ↦ x²/y`).
`ε_q(σS) = c\,ζ^{κq'}(x^{2m'}Q_{q',m'} + ζ^jQ_{q',0})`, a multiple of `ε_{q'}(S) = Q_{q',0} + ζ^jQ_{q',m'}` iff **`ζ^{2j} = x^{2m'}`**, and then
`= c\,ζ^{κq'}ζ^j\,ε_{q'}(S)`. The top row of `σS` is the extra row of `S` and conversely, by the same rule. So the `(M+1)`-point
configuration of `σS` is that of `S` with the points permuted (`q ↔ M−2−q`, top `↔` extra) and each point scaled, the slope multiplied
by `x^{m'}/ζ^j`: **the lifts are symmetries of the certificate set iff `ζ^{2j} = x^{2m'}`, with `γ ↦ γ` iff `ζ^j = x^{m'}` (§60's twist
condition) and `γ ↦ −γ` iff `ζ^j = −x^{m'}`**; for every other `j` the ends are not covariant and there is no symmetry. This is the symmetry
of the equation on hole-completed sets; the carrier constraint `S ⊇ R` is not `σ`-invariant (§69.6's `h_B`).

**75.3 Pairs, and why `M = 2` is special** `[P]`. If `σS = S` and `ζ^j = x^{m'}`, the point of row `q` and the point of row `M−2−q` are
proportional, the top point and the extra point likewise: the `M+1` points are **collinear in `M/2` pairs**, with the row `M/2−1`
self-paired (hidden, or unconstrained, according as its scalar `c\,ζ^{κ(M/2−1)}x^{m'} ≠ 1` or `= 1`). Collinearity of all points needs
the pairs to agree with each other: `M/2 − 1` further conditions. **Zero further conditions iff `M = 2`.** At `M = 2` the odd lift makes
the self-paired row `0` hidden (its scalar is `(−1)^{m'}`, §52's parity) and the certificate closes with `γ` the slope of the top pair:
the dihedral stratum, with nothing left. At `M ≥ 4` the remaining agreements are E4 (core §15) restricted to reflection-symmetric sets,
which §63 resolves by census as "only periodic sets". That is §6's "reflection closes a certificate only at `M = 2`" as a matrix
statement, parametric in `M`.

**75.4 The check** `[T]` (`o026eg`, `n = 32`, `M = 2, 4, 8`, every lift, `q = 1179649`). (a) coefficientwise on random sets; (b) the configuration
permutation with the slope factor at `j = e'm'` and `j = e'm' + n/2`, and no covariance at `j = e'm' + 1` (the ends fail on every set);
(c) on random unions of `σ`-orbits: every row pair collinear on every set; the full configuration collinear at `M = 2` on **every** set
for the odd lift (`m' = 7`), and for the even lift exactly on the pinned rotation sets among them (three Klein blocks `\{s, −s, x/s, −x/s\}`
and one orbit `\{k, x/k\}`, whose pin `x\,∏A = x^7 = ζ^j` is automatic) — §63's "the even lift gives `0`" holds for non-periodic sets only,
corrected here; at `M = 4` every symmetric set with a collinear configuration lies in a rotation stratum (pinned or sub-period) and none is a
reflection-only certificate; at `M = 8 = n/4` the twist condition `ζ^j = x^{m'} = x` is `j = e'`, the degenerate line `u = w` of §62, where
every `14`-set is pinned with an empty base (`G = 1`, the pin `1 = ζ^{j−e'}` automatic) — the harness's `300/300` there is that degeneracy,
so at the singularity the reflection question is empty, as E4 is.

**75.5 The real form** `[D]`. In the real form of the two-dimensional representations of `D_n`, rotations are the trigonometric matrices
and each reflection is `\mathrm{diag}(1, −1)`; on the phase matrix the reflection is the anti-diagonal permutation with the diagonal of
deck characters of 75.1, and the tanh identity of §70.3 is this diagonal read on the residual at `M = 2`: `(1 − s)/(1 + s)` is the ratio
of the `−1` and `+1` eigencomponents of the residual's locator at the deep hole (`uF^o/F^e`), and the certificate is the multiplicativity
of that ratio over the orbits against its additivity in the ends. No open item changes. **The prize is not proved.**

## 76. The census as a function of the twist phase, parametric in the level: selection rules by the angle of `ζ^j`, the `γ`-map on free bases and its collapse, four proved collision mechanisms and an unexplained residue, the partial negation symmetry at the minus twist, and the density remark (2026-09-25; `[T]` census, `[P]` the laws, `[D]` density)

*Harness: `experiments/o026ej_twist_sweep.py` (~5 min); the full 96-line sweep with every certificate classified is the scratch run
`sweep_j.py` (528 s), the collision-generation counts are `coll_law4.py`. Lane 19's half of the split agreed with lane 05 (trigonometry
for the rotation-preserving side): the level-`M` line `(32, 16, M+1)`, holes `0..M−2`, `e = 1`, ends word `e_0 + ζ^je_{m'}`, all `32` values of
`j`, at `M = 2, 4, 8`.*

**76.1 Selection rules by `j`** `[T]`. Write `ϑ_j` for the angle of `ζ^j`; the rules are conditions on `ζ^j` relative to the horizon
(`ζ^j ∈ μ_{n/M}` up to sign), to the pin value `ζ^{e'}` and to `x^{m'}`.

| level | `j` | strata present (counts at rung `M+1`) | `#Bad` |
|---|---|---|---|
| `M = 4` | odd | free only, `613`; `γ` injective on the `56` bases | `46` |
| `M = 4` | `≡ 0 (4)` | free only with *dead* bases (`G_0 + ζ^j = 0`): `545..588`, and `354` at `j = 12`; sporadic sub-period `0..2` sets | `34..37` |
| `M = 4` | `≡ 2 (4)` `= e'` | pinned present, size by `j`: `27225` (`j = 2, 18`), `82061` (`6, 14`), `69459` (`10`), `39827` (`22, 30`), `37806` (`26`); free `613`; **sub-period `197` only at the twist `j = 6`** (one set at `j = 18`) | `27..33` |
| `M = 8` | all but `j ≡ 0 (8)`, `j = 4` | free `79` | `4` |
| `M = 8` | `≡ 0 (8)` | one dead base: `53` (`j = 0, 8, 16`) or `78` (`j = 24`) | `3` |
| `M = 8` | `j = 4` | degenerate `u = w` line (§62; lane 05), excluded | `1` |
| `M = 2` | even | free only, `5005` minus `∼311` dead bases; `γ` collapses to `∼3300` | `2703..3436` |
| `M = 2` | odd | pinned `43109 / 43290 / 43785` (by `j \bmod 8`), free `5005`, **reflection about `−x` with pin `ω(S) = j + n/2` at every odd `j`** (`3048..3305`; `5992` at `j = 7`), `528..888` hole-in-`T` sets | `4405..6271` |

So the twist condition `ζ^j = x^{m'}` (§60, §73.8) governs the **sub-period** stratum at `M ≥ 4` and the **maximum** of the reflection stratum at
`M = 2`, not the existence of reflection at `M = 2`, which needs only `j` odd — consistent with lane 05's derivation that the extra row
is what brings `ζ^j = x^{m'}` in (§70.2, §75). The pinned selection rule `j ≡ e' \pmod M` and the dead-base rule `j ≡ 0 \pmod M` are as in
§69 (i); the pinned *size* depends on `j` through the number of pinned `(m'−1)`-bases (`b + b' ≡ (j−2)/4 \pmod 8` at `M = 4`) and their
hole counts.

**76.2 The `γ`-map on free bases** `[T]`, distinct `γ` / bases, from the closed formula `γ(B) = −G_B(x)/(G_{B,0} + ζ^jG_{B,m'})`:

| `M` | `j` | distinct / bases |
|---|---|---|
| `8` | any but `4` | injective |
| `4` | odd | `56 / 56` |
| `4` | `6` (twist) | `20 / 56` (§73.8: `4` pin classes of `6`, `16` reflection pairs) |
| `4` | `2` | `37 / 56`; `4`: `43 / 49` |
| `2` | `0` | `6281 / 10725` (`715` dead) |
| `2` | `1` | `4063 / 11440` |
| `2` | `7` (twist) | `2800 / 11440` |
| `2` | `15`, `23` (minus twist) | `3984 / 11440` |

**76.3 Four collision mechanisms, each an exact law** `[P]`, checked on every instance at `M = 2` (`j = 0, 7`):
1. *Pinned Möbius merge* (level `2`, §73.8): `γ(C ⊔ \{c\})` is a Möbius function of `y_c`, constant iff `xG_{C,0} = ζ^j`; adjacent bases
   share `γ` iff their common part is pinned. (`22 365` adjacent collisions at `j = 1`, `45` per pinned `6`-set.)
2. *Antipodal Möbius merge* (one level up). For `B = C ⊔ \{a, a+n/2M\}` — a full `μ_2`-coset of the horizon, i.e. a full `μ_{2M}`-coset of the
   polygon — `γ = −G_C(x)(x² − t)/(ζ^j + Π_Ct)` is a Möbius function of `t = y_a²` with determinant `x²Π_C + ζ^j`, so **the antipodal pair
   can be replaced by any other iff `Π_C = −ζ^j/x²`**: `273` such `5`-sets at `j = 0`, `1001` bases merged, and no antipodal replacement
   merges otherwise. *The pin mechanism repeats at every level of the tower: a base containing a full coset of the next period has
   `γ` a Möbius function of that coset's point.*
3. *Even-block sheet swap.* A sub-block `D ⊂ B` with `|D|` even can be replaced by `−D` (its image under the horizon half-turn) iff
   `G_D(u) = G_D(−u)`, `D` even between the deep holes (§64.2): `G_{−D}(y) = G_D(−y)` and the constant terms agree. `0` violations over
   all `|D| = 4, 6` blocks (`1260 + 540` swaps at `j = 0`).
4. *The twist reflection* `γ(B) = γ(x²/B)` iff `ζ^j = x^{m'}` (§73.8): all `11 440` bases paired at `j = 7`.
**The residue** `[T]`: these four moves do not generate all collisions at `M = 2` — `7358` components against `6281` classes at `j = 0`,
`3336` against `2800` at `j = 7`, `6481` against `4063` at `j = 1`, the unexplained pairs having base overlaps `3` or `4` and no rigid
relation (not rotations, reflections or dilations of each other). Their law is open; they are structural, not accidental
(`11440²/2q ≈ 55` accidental pairs expected, identical spectra at `j = 0` and `j = 8`).

**76.4 Negation at the minus twist** `[T]`. Lane 05 predicted (§75) that at `ζ^j = −x^{m'}` the lifts send certificates to certificates with
`γ ↦ −γ`. Measured: the bad set is closed under negation for `4` of `4` at `M = 8` (`j = 20`), `26` of `29` at `M = 4` (`j = 22`), `3280` of
`4780` at `M = 2` (`j = 23`); at the plus twist `16` of `32` and `1742` of `6271`. The pairing is real but not exhaustive. Lane 05's explanation — a lift carries `(S, γ)` to `(σ_tS, −γ)` for the *equation*, but the image is a certificate
of the *line* only if it still contains the carrier — was tested: "`γ` paired iff some certificate of `γ` has a lift image containing the carrier" holds for
`23/29` at `M = 4` (`j = 22`), `3708/4780` at `M = 2` (`j = 23`), `19/32` at the plus twist `j = 6`, with counterexamples both ways (a paired `γ` none of whose
certificates' images contain the carrier: `S = \{0,1,2,3,4,8,11,12,16,19,20,24,27,28\}` at `j = 22`; an unpaired `γ` with a carrying image:
`S = \{0,0,2,3,4,5,6,11,13,16,17,18,19,21\}` at `j = 23`). So the carrier accounts for most of the exceptions and not all at the level of certificate images; the rest is lane 05's (`negtest.py`).
*Addendum, stratum level* `[T]` (`negtest2.py`): lane 05 restated the test on strata — `−γ(B)` is bad iff the mirror base `x²/B` is *legal*
for the rung (`h_{x²/B}` large enough in §73.3's closed form), with multiset legality (holes at most twice, non-holes once). Then the identity
`γ(x²/B) = −γ(B)` holds on every legal pair with `0` failures at `M = 2, 4, 8`; at `M = 4` (`j = 22`) all `29` bad `γ` are free or pinned and the `3`
unpaired ones have every realising base's mirror illegal (`29/29`); at `M = 8` `4/4`; at `M = 2` (`j = 23`) the `506` unpaired free/pinned `γ` all have
illegal mirrors, and the remaining `994` unpaired `γ` belong to the dihedral stratum, whose mirrored-residual test is lane 05's; `2032` paired `γ`
are paired only through the dense-base collisions of 76.3. **The carrier is the whole exception for the rotation strata.** *Dihedral stratum* `[T]` (`negtest3.py`): the same test at the level of
sets — a lift image `σ_{17}S = σ_{17}A ⊔ R` or `σ_1S = σ_{17}A ⊔ (R+16)` is a legal certificate iff it contains the hole (`17 ∈ S` or `1 ∈ S`) and
the hole is single — classifies the `3220` dihedral `γ` at `j = 23` exactly: `2096` paired with a legal image, `1019` unpaired with no legal image
on any realising set, `105` paired only through collisions, and **none with a legal image whose negative is not bad**, so §75.2 holds on every set.
The dihedral stratum pairs less often than the rotation strata because its `γ` depends on the block through `E_A(x)`, so the carrier cannot
be repaired by re-choosing the block (lane 05): the constraint bites on the set, not the stratum.

**76.5 Density** `[D]`. `γ` is injective for sparse bases (`3` of `8`, `1` of `4` horizon points) and collapses `2:1` to `4:1` for dense ones
(`7` of `16`), through mechanisms 2, 3 and the residue, all of which need sub-blocks of the base with coset or sheet structure, which
dense bases have in abundance. The prize's free census `C(128, 62)` is in the dense regime. *"Given distinctness" is therefore not free
there*; lane 05 has an exact result on the corpus's census-bearing pencil, reported separately to the user. Nothing here bounds anything
at the prize parameters. **The prize is not proved.**

---

## 77. Every number of the day against its formula, and the dense mechanism at level 2: one pool formula for the rotation censuses at four rungs and three levels, the pinned collapse is the horizon reflection alone, the dihedral and β = 0 counts, the rung-2 census as extensions plus isolated sets, the residual rule `ω(A)X(R) = ζ^jY(R)`, and the cores (2026-09-25; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026ei_numbers_explained.py` (~2 min). Asked to continue until all mechanisms and reported numbers are fully
explained. The peer lane's censuses (§73, §76) are taken as given and reproduced here from formulas.*

**77.1 The pool formula** `[P]`+`[T]`. On the level-`M` line with carrier `R` (`|R| = M−1`) at rung `a` (`t = N − a`), a base `B` of full
cosets covers `h_B` holes and `S = π^{−1}(B) ⊔ K` with `K` drawing `|K| − |R| + h_B` points from a pool of `n − M|B| + h_B` (the outside
points, the outside holes a second time, the inside holes a second time), minus the draws that complete an extra coset. Free:
`|B| = m'`, `|K| = M−2, M−1, M, M−3` at rungs `M+1, M, M−1, M+2`. Pinned: `|B| = m'−1` with `(P_B)_0 = ζ^{j−e'}`, `|K| = 2M−2, 2M−1, 2M−3`.
With `N(m,k,r) = (C(m,k) ± C(m/2,k/2))/m` the number of `k`-subsets of `ℤ/m` of sum `r`, every rotation number of the day is reproduced:
`5005 = C(15,6)`; `43785 = 200·189 + 19·315` with `504 = N(16,6,3)` pinned `6`-bases, `189` containing pair `0`; `105 = 72 + 33` with
`N(8,2,1) = 4`; `4284 = 21·189 + 315`; `16`; `189` (rung `5` of the level-2 line: the pinned bases with pair `0`, empty defect); `613`,
`5876`, `38`; `82061`, `301008`, `17772` over the four pinned `2`-bases `\{0,1\},\{2,7\},\{3,6\},\{4,5\}` (the reflection orbits, §73.8);
`48` dead at `j = 4`; `8100, 1000, 79`; `3` and `557 = C(16,3) − 3` (at `j = e'` the degenerate line, every set certifies); and at rung
`3` of the level-4 line `38435 = 38455 − 20` free-type sets with `|K| = 4` plus `32, 400, 660` `μ_2`-periodic sets with `0, 1, 2` full
cosets — at rung `M−1` phase `0` is unread, so a periodic set needs only its one live phase in the hyperplane.

**77.2 Collapses** `[P]`+`[T]`. Pinned bases at `(32,16,3)`: `504 → 280 = 224` mirror pairs under the horizon reflection `b ↦ 1−b` plus
`56` self-mirror bases, and `189 → 167`; no other collision. On the `β = 0` pencil: `8008` antipodal sets give `3025 = Σ_kC(8,6−2k)2^{6−2k}`
`γ` at generic `z` (horizon-antipodal pairs are transparent, Result 1) and `562` at `z = x`, where the chord ratios are `±u_k^{±1}` for the
four independent cyclotomic units `u_k = (1−ζ^k)/(1+ζ^k)`, `k = 1,3,5,7`, and `562` is the number of distinct sign-and-exponent
vectors. `504 = N(16,6,11)` dead at `j = 6`.

**77.3 Dihedral and analogue counts** `[T]`. The family of §52 gives `5992 = 3192 + 2352 + 448` (`p' = 3, 5, 7`) with the hole single and
`528` with the hole doubled (block pair `\{0,16\}` and orbit `\{0,17\}`), `6520` in all. The analogue's `21` random hits on the atom-plus-ends
pencil are `3` free, `16` pinned, `1` dihedral and `1` admissible non-mirror residual.

**77.4 The rung-2 census and the residual rule** `[P]`+`[T]`. On the level-2 line `543512 = 488300` one-point extensions of rung-3
certificates with the same `γ` (§72) `+ 55212` isolated sets, `55021` of them structural (exact minors) and `191` accidents; the isolated
sets carry `18685` of the `24956` bad `γ`. For `S = A ⊔ R`, `A` the antipodal block and `F = P_R` with phases `F^e, F^o`, put
> **`X(R) = F^e(x)F^o_0 − F^o(x)F^e_0`, `Y(R) = F^o(x)F^e_d − F^e(x)F^o_d`** (`d = ⌊|R|/2⌋`). Then the certificate is **`ω(A)·X(R) = ζ^j·Y(R)`**:
the block enters only through its angular sum, the residual only through two minors. Holds on all `543512`. `|Y/X| = 1` over `ℂ` for
every residual (`Y` is a unit times the conjugate of `X`), so **`R` is admissible iff `Y/X` is a root of unity** — a Galois-symmetric
condition, hence structural and field-free — and then the block's angular sum is pinned to it.

**77.5 The cores** `[T]`, `[C]` beyond. Remove all mirror pairs about `−x` from the residual; what remains is the core. Isolated sets by
core size: `1`: `46376` (`12320` with the hole unpaired), `3`: `5675`, `5`: `2277`, `7`: `819`, `9`: `58`, `11`: `7`. The size-`1` core is free:
mirror pairs about `−x` plus any one point, the identity closing through `ζ^{23} + ζ^7 = 0` (the twist condition) for every position of
the point — the `128` pair-free isolated sets are the hole plus seven pairs with diameter `1` empty, and the `448` with the pair `\{1,16\}`
are certificates too. At residual size `5` exhaustively, every admissible residual is mirror pairs plus one point (`3392` of `139776`),
`2688` about `−x` with any point and `704` with one `−x` pair and a three-point core carrying an even mirror axis; at even size `6`,
admissible means mirror about `−x` (`448 = C(8,3)·2³`) plus `8` sporadic sets. **Open:** the law of cores of size `≥ 3`, about a sixth of
the dense certificates; the `8 + 2 + 1` sporadic sets; the `γ`-collision residue of §76; the horizon-set counts `28, 9, 125, 8` of the
sub-period strata (the `28` are exactly the dihedral sets about `−x` on the horizon, P1 of the prediction list). Nothing here bounds
anything at the prize parameters. **The prize is not proved.**

---

## 78. The ends points: from the deep-hole fibre a set is indistinguishable from the `M−1` roots of its twisted end bands; at `M = 2` the single ends point `z_0 = (1 + ζ^jω̄)/p̄_1`, the certificate `P(u)/P(−u) = (u − z_0)/(−u − z_0)`, the extra row puts `z_0` on the deep-hole axis and the ratio is a Cayley transform; every stratum is a value of `λ`; the dense criterion `\arg X ∈ (2π/64)ℤ` and the rigidity of cores (2026-09-25; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026ek_ends_points.py` (~1 min). Asked to generalise and simplify §77's dense mechanism, then to bank.*

**78.1 The equation, stated once** `[P]`+`[T]`. Let `L(z) = P_{\rm low}(z) + ζ^jP_{\rm top}(z)` be the ends polynomial of `S`, of degree `≤ M−1`,
and call its roots `z_1, …, z_{M−1}` the **ends points** of `S`. §66's remainder form `P_S ≡ −γL \pmod{z^M − x}` says
> **`∏_{s∈S}(u − s) = −γ\,c\,∏_{i<M}(u − z_i)` for every deep hole `u^M = x`: from the fibre, `S` is indistinguishable from its ends points.**
Checked on all `82871` certificates of the level-4 line at `j = 6` (`P(u_t)/L(u_t)` constant over the four deep holes), and on `3000`
random `14`-sets the fibre-proportionality holds exactly on the `4` that are certificates — the extra row is implied at `M = 4` on that
sample, as §70.7 found at `M = 2`, `n = 16`. For a periodic set `L ∝ P_K`: **the ends points of a periodic set are its defect**, the
fibre sees the cosets as constants and the defect as itself, and that is the whole rotation mechanism at every level.

**78.2 `M = 2`: one ends point, explicit** `[P]`+`[T]`. With `ω = ∏S`, `p_1 = ΣS` (the centroid) and `|S|` even, `L(z) = ω + ζ^j − ω\,p̄_1z`, so
> **`z_0 = (1 + ζ^j\,ω̄)/p̄_1`**, the centroid direction rotated by half the angle `Δ = θ_j − θ_ω` between the twist and the angular sum,
> of length `2\cos(Δ/2)/|p_1|`; and the certificate is **`P(u)/P(−u) = (u − z_0)/(−u − z_0)`**: the set, seen from the two deep holes,
> looks like the single point `z_0`.
On `(32,16,3)`: the identity on all `50305` certificates with `p_1 ≠ 0`; the `5005` with `p_1 = 0` are the free stratum (`z_0` at infinity,
`P(u) = P(−u)`). The extra row `xP_1 = ζ^jP_{2m'−1}` says `\arg p_1 = ψ − Δ/2`, i.e. **`z_0` lies on the deep-hole diameter**, `z_0 = λu`
with `λ` real (true over `ℂ` on all `50305`), and then
> **`∏_{s∈S}\dfrac{u − s}{−u − s} = \dfrac{λ − 1}{λ + 1}`, `λ = ±\,2\cos(Δ/2)/|p_1|`** — in modulus, the product of half-angle tangents from the
> deep hole equals `|1 − λ|/|1 + λ|`.
Every stratum is a value of `λ`: **free** `p_1 = 0`, `λ = ∞`, ratio `1`; **dihedral** `\cos(Δ/2) = 0`, i.e. `ω = −ζ^j` (the pin), `λ = 0`, ratio `−1`
(chord products from the two holes opposite; `7981` sets, the `6520` dihedral ones and `1461` pinned ones whose two-point defect is itself a
mirror pair about `−x`, §70's pole count); **pinned** `P(u)/P(−u) = K(u)/K(−u)` for the two-point defect (`43785`); **dense** `λ` generic, the
tanh identity of §70 being the case where the ratio factors over orbits.

**78.3 The dense criterion** `[P]`+`[T]`. For `S = A ⊔ R`, §77.4's minor is exactly
> **`X(R) = \tfrac{ω(R)}{2}\big[F(u)\,\overline{(p_1 + u)} + F(−u)\,\overline{(p_1 − u)}\big]`**
(checked over `ℂ` on `21074` residuals): the vector from `−u` to the centroid weighted by the chord product from `u`, plus the vector from
`u` to the centroid weighted by the chord product from `−u`. Since `Y` is a root of unity times `X̄`, **`R` is admissible iff `\arg X(R) ∈
(2π/64)ℤ`**: on a `15\%` sample of the pair-free `5`-residuals, `519` admissible all on the lattice, `20555` non-admissible all off it. The
rational-direction condition is the phase half of 78.2's equation.

**78.4 Rigidity of the cores** `[T]`. A size-`1` core is admissible with every set of mirror pairs about `−x`. Of the `4032` pair-free
`3`-cores without a `−x` pair, `3392` admit no single-pair completion, `608` exactly one and `32` exactly two: the cores that occur in
certificates are rigid, the pairs determined by the core. Read off the completions, the admissible `5`-residuals outside the
`(−x` pairs `+` point`)` family are **`Q ⊔ \{σ_{−x}(q)\}`** with `Q` mirror about an even axis `c` and `q ∈ Q` — the unpaired point is the
`−x`-mirror of a point of the symmetric part, not a point of the core — admissible for `66` of `288` configurations at every even `c`
(independent of `c`), decided by no single congruence in the angles: it is 78.3's equation in two angles and two sheets, with `704`
solutions at size `5`. **Open:** its closed-form solution, and the same for cores of size `≥ 5`.

**78.5 The theory in one sentence** `[D]`. A certificate is a set whose ends points are fibre-equivalent to it; rotation makes the ends
points the defect, reflection at `M = 2` puts the one ends point at the centre of the deep-hole diameter, the rung adds one point to `S`
and one shifted band to `L`, the fold halves the fibre and the bands together, and the field enters when the equivalence holds only
modulo `q`. E4 in this language: the ends points of a non-periodic polygon set are never fibre-equivalent to it at `M ≥ 4`. No open item
changes. **The prize is not proved.**

---

## 79. The two antipodal axes: the Fourier transform of each word of the structured line is a pair of points; the deep holes are antipodal, the ends spikes only look it (short by `M`); on the sphere both pairs are antipodal, the Cayley map is the quarter-turn between the two axes, the certificate is `∏c(s) = c(z_0)`, and free and dihedral are the ends point at the two ends poles (2026-09-27; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026em_antipodal_axes.py` (~1 min). Prompted by the remark that Fourier takes the wave and gives two points
which look antipodal. `χ(y) = y^{n/2} = ±1` is the sheet character, `a(z) = −1/z̄` the antipodal map of the Riemann sphere, `N = n/2`.*

**79.1 The two words as waves** `[P]`+`[T]`. With `c̃` the hole factor, on the polygon
> **ends word `= c̃(y)\,(1 + ζ^jχ(y)\,y^M)`, evaluation word `= c̃(y)\,\dfrac{1 − x^{D'}χ(y)}{1 − x\,y^{−M}}`, `x^{D'} = ζ^{n/4}`**
exactly, on all `32` points for `M = 2, 4, 8` and all `32` twists (`3072` triples). The Fourier transform of the ends word is the spike
pair at syndrome indices `0` and `n/2 − M`; that of the evaluation word is the `M` deep holes, at `M = 2` the pair `±u`.
**The deep holes are antipodal; the ends spikes look antipodal and are short of the antipode by the period `M`** — which is why the ends
wave is the sheet character times the fold map `y^M`, twisted by `ζ^j`, and not a function of the sheet alone.

**79.2 Mirror pair and half-turn pair** `[P]`. Any two points `k, l` of the frequency cycle are a mirror pair about their midpoint,
`ay^k + by^l = y^{(k+l)/2}(ay^{d/2} + by^{−d/2})`, a carrier times an envelope; they are a half-turn pair iff `d = k − l = n/2`, and then
the envelope is constant on each sheet. "Looks antipodal" is the reflection reading and "is antipodal" the rotation reading of one
pair; they agree only at `d = n/2`.

**79.3 On the sphere both pairs are antipodal, and the Cayley map is the quarter-turn** `[P]`+`[T]`. `a(u) = −u` and `a(0) = ∞`: at
`M = 2` the line is the pencil of two perpendicular axes, the deep holes on the equator and the poles `0, ∞` of the ends atom (§67.3).
`c(s) = (s − u)/(s + u)` commutes with `a` (so it is a rotation of the sphere), sends `±u` to `0, ∞` and `0, ∞` to `∓1`, and sends the
polygon to the imaginary great circle, `\overline{c(s)} = −c(s)` exactly (§58.3's tangents). In that chart
> **the rung-3 certificate is `∏_{s∈S}c(s) = c(z_0)`**, `z_0` the ends point of §78.2,
on all `50305` certificates with `p_1 ≠ 0`. With `|S|` even the left side is fixed by the conjugation, so `z_0` is on the deep-hole axis:
`λ = z_0/u` is conjugation-fixed **exactly modulo `q`** on all `50305` (§78.2 had this over `ℂ`) — the extra row is the reality of an
even product of imaginary numbers.

**79.4 Free and dihedral are the two ends poles** `[P]`+`[T]`. `z_0 = ∞` (`p_1 = 0`, `∏c = 1`) on the `5005` free certificates;
`z_0 = 0` iff `ω = −ζ^j` iff `∏c = −1`, on `7981`. The two strata with a closed form are the ends point sitting on one of its own two
antipodal atoms; pinned and dense are the rest of the real great circle through them.

**79.5 The `±` is the deck character of the fold, and the two domains are dual** `[P]`. The sphere is the pole domain (the `z`-sphere of
`Σ_ls_lz^{−l−1}`, §67.3), not the frequency domain, which is the cycle `ℤ/n` of syndrome indices. `±u` are the two lifts of the folded
point, `u² = x`: the `±` is the deck involution of `y ↦ y²`, and the evaluation functional splits into its two characters, the fibre sum
and the twisted fibre difference (§74.1). The two antipodal maps are exchanged by Fourier: multiplying a word by `χ` translates its
spectrum by `n/2`, and the half-turn `y ↦ −y` multiplies the spectrum by `(−1)^l`. So the ends spikes are the antipodal pair `(0, n/2)`
of the `χ`-twist moved back by `M` by the factor `y^M`, which is the coordinate of the level-`M` horizon. On the sphere `a` is the
half-turn composed with the inversion in the circle: on the circle it is the deck involution (the deep holes), off it it exchanges
`0` and `∞`, the low and the top end of the locator, which is the conjugation `P_k = ω\overline{P_{|S|−k}}` — the deep holes are
antipodal through the rotation, the ends poles through the mirror (79.2).

**79.6 No polygon symmetry exchanges the poles** `[P]`+`[T]`. `c(−s) = 1/c(s)`, `c(x/s) = −c(s)`, `c(−x/s) = −1/c(s)` exactly. For `|S|`
even the half-turn and the perpendicular mirror invert the product and the mirror about the deep-hole axis fixes it; `−1/∏c`, the
antipode of the ends point, is reached by none (all `55310` certificates). The exchange of the free and the dihedral pole is not a
symmetry of the polygon: it changes the parity of the number of sign flips. No open item changes. Nothing here bounds anything at
the prize parameters. **The prize is not proved.**

---

## 80. Moments, not coefficients: the ends polynomial is the moment polynomial of `S`, the level-`M` certificate is one divisibility `(z^M − x) \mid P_S + γL_S`, and at `M = 2` it is two real equations in the direction and length of the centroid and the tangent product from the deep hole (2026-09-27; `[P]`/`[T]`, the readings `[D]`; statement supplied, checked and qualified by lane 05)

*Harness: `experiments/o026eo_moment_form.py` (~2 min). The statement was supplied as text and banked on request; what the harness
confirms is tagged `[T]`, what it qualifies is said in place, what it does not reach is tagged `[D]`/`[C]`. `S` is the hole-completed
set, `|S| = n/2 − 2` even.*

**80.1 The general form** `[P]`+`[T]`. The locator of a set on the circle is self-inversive, `P_k = ω\,\overline{P_{|S|−k}}`, so the low block
is the conjugate of the top records and
> **`L_S(z) = ω(S)\,\overline{Q}_{M−1}(z) + ζ^j z^{M−2}Q_{M−2}(1/z)`, `Q_k(w) = Σ_{i≤k}(−1)^ie_i(S)w^i`.**
The ends points are the **moment points** of `S`: cut out by `e_1, …, e_{M−1}` (equivalently the first `M−1` power sums) and the angular
sum `ω`, nothing else. The certificate at level `M` is one divisibility,
> **`(z^M − x) \mid P_S(z) + γ\,L_S(z)`**,
§66's remainder form with the ends written in moments. Both on every certificate, with the engine's own `γ`: `55310` (`M = 2`, rung `3`),
`82871` (`M = 4`, rung `5`), `79` (`M = 8`, rung `9`).

**80.2 Periodic sets** `[P]`+`[T]`. A coset of `μ_M` has `e_i = 0` for `0 < i < M`, so for `S = ` cosets `⊔ K` with `|K| < M` the moments
below `M` are those of `K`, `L_S ∝ P_K`, and the divisibility is automatic: `5005` (`M = 2`, `K` empty, `L` constant), `613` (`M = 4`), `79`
(`M = 8`). **Qualification:** "the moment points are the defect" is this case. The pinned stratum of `M = 2` has `|K| = M = 2`; there the
fibre sees `K` (`P(u)/P(−u) = K(u)/K(−u)`, §78.2) and the single moment point `z_0` is fibre-equivalent to `K` without being it.

**80.3 The two real equations at `M = 2`** `[P]`+`[T]`. With `ψ` the deep-hole angle, `Δ = θ_j − θ_ω`, `T(S) = ∏_s\tan\tfrac{ψ − θ_s}{2}`:
> **(i) `\arg p_1 ≡ ψ − Δ/2 \pmod π`; (ii) `T(S) = \dfrac{1 − λ}{1 + λ}`, `λ = 2\cos(Δ/2)/ℓ`,** `ℓ` the signed length of `p_1` along that direction,
on all `50305` certificates with `p_1 ≠ 0`; equivalently `λ = (1 − T)/(1 + T)`, the Cayley transform being an involution. In §79's chart
`∏c = −T` (`|S| ≡ 2 \bmod 4`). Free: `T = −1` on `5005` (seven antipodal pairs, `\tan·(−\cot)`); `ω = −ζ^j`: `T = 1` on `7981`.
`λ = z_0/u` does not depend on the branch of `Δ/2`; the sign of `ℓ` alone does. Branch-free: `λ > 0` on `25887`, `λ = 0` on `7981`, `λ < 0`
on `16437`; `|λ| < 1` (`T > 0`, the moment point inside the circle) on `28570`, `|λ| > 1` on `21735`. **The supplied split of the
orientation of `ℓ`, `27070 / 23235`, is not reproduced** `[X]`: with `Δ` unreduced and `θ_ω ∈ [0, 2π)` it is `27103 / 23202`; the other
branches tried give `25722 / 24583`, `28557 / 21748`, `29623 / 20682` (scratch run). The total and both equations are unaffected.

**80.4 The fold and the rung on moments** `[P]`/`[D]`. `p_{2k}(S) = p_k(S²)`: the even moments are the moments of the horizon set, in
records `e_S(z)e_S(−z) = e_{S²}(−z²)` (checked on `2000` certificates) `[P]`; the odd moments are the sheet data, and the split is the
two spike pairs of §74.1 `[D]`. Adding a point updates the records by one Newton step, §72's shift `[D]`.

**80.5 What it buys** `[D]`/`[C]`. The level-`M` theory is one divisibility between a polynomial of degree `|S|` and one built from `M − 1`
moments — a linear-prediction statement about the folded record sequence, with no phases, rows or ends functional in it. E4 in this
language `[C]`: the folded record sequence of a polygon set is predictable from its first `M − 1` records only when the set is
periodic. At `M = 2` the certificate is two real equations in three real quantities of the set; the dense core law of §78.4 asks which
polygon subsets realise a given point of the curve (ii), and §78.3's rational-direction criterion is (i) read on the residual. As
supplied and not checked here `[D]`: on two-atom pencils (supplied with the reference "§146"; in this note the two-atom lines are
§68 and §71) equation (i) is replaced by a second tangent product, which would be why they carry no dihedral stratum. No open item
changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 81. The bands and the total wave: codewords are the band below the Nyquist frequency, which is the sheet character; the antipode of the code band is the syndrome band and its mirror is the dual code; the ends word is the two edges of the syndrome band; the total wave `(u + γw)·V_T` carries the remainder form in its harmonics `−1..−M` and on a certificate is two antipodal bands with two antipodal gaps; where the polygon lives and what the prime does (2026-09-27; `[P]`/`[T]`, the readings `[D]`; lane 05)

*Harness: `experiments/o026eq_total_wave.py` (~30 s). Asked how codewords get their antipode, what their frequency and the sampling
frequency are, how the prime is involved, where the polygon lives and what the total wave is. Frequencies are exponents of `y` on
the polygon, mod `n`; in the engine's convention syndrome `l` sits at frequency `n − 1 − l`; `N = n/2`.*

**81.1 The bands** `[P]`+`[T]`. The polygon samples the circle at rate `n`; the Nyquist frequency is `n/2` and `y^{n/2} = χ(y)`, the sheet
character. A codeword is a polynomial of degree `< N`: **the code is the band `[0, n/2)` below Nyquist, the syndromes are the band
`[n/2, n) ≡ [−n/2, 0)`** — a word is an analytic part (the codeword) plus an anti-analytic part (the syndromes), and §67.1's Hankel form
is the Hankel operator of that splitting.

**81.2 The two antipodes of a codeword** `[P]`+`[T]`. In position, `y ↦ −y` keeps the code and negates the odd coefficients; its two
characters are the fold, `f = f_e(y²) + yf_o(y²)`. In frequency, `l ↦ l + n/2` is multiplication by `χ` and
> **`χC` is the syndrome band, `C ∩ χC = 0`, `C ⊕ χC` is every word** (rank `32`):
a codeword has no antipode inside the code; the antipodes of the codewords are the pure-syndrome words. The bilinear pairing pairs
`a` with `−a`, so **the dual code is the band `[1, n/2] = yC`**, the mirror of the antipodal band: the Hermitian complement is the
half-turn of the code band, the bilinear dual its reflection (§79.2 once more).

**81.3 The ends word is the two edges of the syndrome band** `[P]`+`[T]`. For `M = 2, 4, 8` and all `32` twists the ends word is supported
exactly on the blocks `[n/2, n/2 + M)` and `[n − M, n)`, the evaluation word on the whole band `[n/2, n)`. The code band and the syndrome
band meet at the frequencies `0` and `n/2`, which are antipodal; each block touches one of them from the syndrome side. The edges
are antipodal, the blocks are a mirror pair about the centre of the band, and the width `M` is §79.1's shortfall. **The line is a
wave across the syndrome band plus `γ` times the band's two edges.**

**81.4 The total wave** `[P]`+`[T]`. `f_γ = (u + γw)·V_T` on the polygon. On `200` random `(T, γ)` at each of `M = 2, 4, 8`,
> **`n·F_{−(k+1)}[f_γ]` is coefficient `M − 1 − k` of `P_S \bmod (z^M − x) + γL_S`, `k < M`:**
§80.1's divisibility is the vanishing of the harmonics `−1, …, −M` of the total wave, and the extra row of rung `M + 1` is the harmonic
`−(M+1)`. A certificate at rung `a = (n − N) − t` is the key equation, `f_γ = c·V_T` with `c` a codeword: the word agrees with one
codeword on the `19` points off `T` on `100` of `100` sampled rung-`3` certificates and on `0` of `100` random `(T, γ)`.

**81.5 Two antipodal bands, two antipodal gaps** `[T]`/`[D]`. With the pure-syndrome representative of the word, on **all `55310`**
rung-`3` certificates of the level-`2` line (`t = 13`, `a = 3`) the harmonics `29, 30, 31` vanish (the certificate) and `13, 14, 15` vanish
(degree count alone — also on `1000` random `(T, γ)`, where `29..31` do not): the spectrum is the bands `[0, 13)` and `[16, 29)`, antipodal
copies of width `t`, separated by the gaps `[13, 16)` and `[29, 32)` of width `a`, one free and one earned. The dark set is exactly
the two gaps on `50259`; every odd frequency is dark as well on the `5005` free certificates (seven antipodal pairs, the wave is even);
and on `46` the pair `\{6, 22\}` is dark too — a mirror pair under `m ↦ −4 − m`, the reflection whose two centres `14` and `30` are the
centres of the gaps, and antipodal because it sits a quarter-turn from them. *The free gap belongs to the representative: a codeword
added to the word fills it and leaves the earned gap alone.* The `46` are not classified here `[D]`.

**81.6 Where the polygon lives, and the prime** `[P]`/`[D]`. The polygon is `μ_n ⊂ ℤ[ζ_n]` and is seen at three places: archimedean
(`ℤ[ζ] → ℂ`, the regular `n`-gon on the equator of the sphere: angles, chords, mirrors), unramified (`ℤ[ζ] → F_q`, the subgroup of order `n`
of the `(q−1)`-gon `F_q^*`: the code and the censuses; choosing `g` is choosing one of the `16` primes above `q`), ramified (the prime
above `2`, where every `ζ^k ≡ 1` and the polygon is one point: valuations). The deep holes are one level up, in `ℤ[ζ_{2n}]`, between
the samples. `q − 1 = 9·2^{17}`: the `2`-power tower stops at `μ_{2^{17}}`, `P^1(F_q)` is the big circle plus the two poles, and `χ`
extends to the Legendre symbol `z^{(q−1)/2}`. **The prime cannot tell radius from angle**: over `ℂ` the ends point `z_0 = λu` is off the
circle (`|λ| ≠ 1` always), modulo `q` it is a `(q−1)`-th root of unity. A structural certificate is an identity in `ℤ[ζ]`; an accident is a
nonzero algebraic integer divisible by the chosen prime (§68). Conjugation modulo `q` is formal, `s ↦ s^{−1}` on roots of unity. No open
item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 82. The classical theorems: Cotes gives the fold and `γ^M = ∏_s(x − s^M)/\mathrm{Res}(L_S, z^M − x)` on every stratum; Thales, the inscribed angle, Apollonius and the power of a point give the two real equations of `M = 2` and the equivalence — even split by the deep-hole diameter, ends point inside the circle, centroid longer than the twist chord (2026-09-27; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026es_classical_theorems.py` (~1 min). Asked what the locator is, for its geometric and trigonometric
equations, and then to use the classical theorems.*

**82.1 The locator in three forms** `[P]`. `P_S(z) = ∏_{s∈S}(z − s)`; its coefficients are the records, the bottom one the angular sum `ω`,
the next-to-top `−p_1`; it is self-inversive, `P_k = ω\overline{P_{|S|−k}}`. *Geometric*: `|P_S(z)|` is the product of the distances from `z`
to `S`, `\arg P_S(z)` the sum of their directions, `\log|P_S|` the potential of unit charges on `S`. *Trigonometric*: on the circle
`P_S(e^{iφ}) = i^{|S|}e^{i|S|φ/2}e^{iΣθ_s/2}\,V(φ)`, `V(φ) = ∏_s2\sin\tfrac{φ − θ_s}{2}` real — the phase carries the angular sum only, the
set is in the zeros and the amplitude of `V`. The certificate at `M = 2` in the three forms: `(z² − x) \mid P_S + γL_S` (§80.1);
`P(u)/P(−u) = (u − z_0)/(−u − z_0)` (§78.2); §80.3's (i) and (ii).

**82.2 Cotes** `[P]`+`[T]`. `∏_t(z − u_t) = z^M − x` (the chord product of a regular polygon), hence
> **`∏_tP_S(u_t) = ∏_{s∈S}(x − s^M)`**: the product of the locator over the deep-hole fibre is the folded locator at the folded point.
On every certificate: `55310` (`M = 2`), `82871` (`M = 4`), `79` (`M = 8`). A coset of `μ_M` is a regular `M`-gon, its locator `z^M − s^M` is
constant on the fibre: the rotation mechanism is Cotes' theorem.

**82.3 `γ^M` in closed form on every stratum** `[P]`+`[T]`. Taking the product of `P_S = −γL_S` over the fibre,
> **`γ^M = \dfrac{∏_{s∈S}(x − s^M)}{\mathrm{Res}(L_S, z^M − x)}`, `\mathrm{Res} = ∏_tL_S(u_t) = ℓ^M∏_i(z_i^M − x)`,**
with the engine's `γ` on all `55310 + 82871 + 79` certificates, the resultant never zero. At `M = 2`
`γ² = ∏_s(x − s²)/(L_0² − xL_1²)`, and in modulus
> **`|γ|² = ∏_s|x − s²| \big/ \big|\,|ω + ζ^j|² − |p_1|²\big|`:** the chord product on the horizon over the difference of the squares of
> the twist chord and the centroid.
This covers the dense stratum, which §58.1 and §58.4 do not, and reduces to §58.1 on the free stratum (`p_1 = 0`). It determines `γ`
up to an `M`-th root of unity, and says what `γ` is once a certificate exists, not which sets are certificates.

**82.4 Thales, the inscribed angle, Apollonius, the power of a point** `[P]`+`[T]`. At `M = 2`, on the `50305` certificates with `p_1 ≠ 0`.
*Thales*: `±u` is a diameter, every polygon point sees it at a right angle, `(u − s)/(−u − s)` is imaginary (§58.3, §79.3).
*Inscribed angle*: the sign of `T(S)` is `(−1)^{N_+}`, `N_+` the number of points of `S` on the arc from `u` to `−u`. *Apollonius*: the
circles `|z − u|/|z + u| = r` and the circles through `±u` are the bipolar coordinates of the foci `±u`, and the modulus equation is
additive in them, `Σ_s\log|\tan\tfrac{ψ − θ_s}{2}| = \log\big|\tfrac{1 − λ}{1 + λ}\big|`. *Power of a point*: the power of `z_0 = λu` is `λ² − 1`, and
`|ω + ζ^j|² − |p_1|² = |p_1|²(λ² − 1)`. Together, on a certificate,
> **`N_+` even `⟺` the ends point is inside the circle `⟺` `|p_1| > |ω + ζ^j|`:**
all three on `28570`, none on `21735`, no mixed case. The first is a parity count on the set, the third a comparison of two lengths;
the certificate is what ties them.

**82.5 Prony** `[P]`. The certificate is Prony's statement: on the window the syndromes of the line at `γ` are a sum of `t` geometric
sequences with ratios the points of `T`, and `V_T` is their annihilator. On the structured line the left side is `M` geometric
sequences at the deep holes with equal weights plus two edge blocks. An identification, no new fact.

**82.6 What the theorems do not reach** `[D]`. The closed form of the dense cores (§78.4) and E4 at `M ≥ 4` are untouched. No open
item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 83. The accidents of rung `2`: an accident is two distinct points of the unit circle that the prime cannot separate; its equation is `|α| = |B(x)||L_1|·\mathrm{chord}(z_f, z_e)` in every conjugate picture; `α` is real up to a root of unity and lies in the prime and its mirror; accidents are prime-specific — disjoint at seven primes over one common structural set, falling like `1/r` (2026-09-27; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026eu_accidents.py` (~3 min; seven engine runs at rung `2` of the level-`2` line `(32,16)`, hole `0`, `e = 1`,
`j = 7`; exact `ℤ[ζ_{32}]` arithmetic on the accidents). Asked for the geometric representation and the equation of accidents, and
whether they are prime-specific or nested. This is E6 of the core note's §15 at the one rung where a carrier line has a single
minor.*

**83.1 The two points** `[P]`+`[T]`. `P = A(z²) + zB(z²)` the locator of the hole-completed `S` (`15` points at rung `2`),
`L = L_0 + L_1z`, `L_0 = P_0 + ζ^jP_{14}`, `L_1 = P_1 + ζ^jP_{15}`. The **fibre point** `z_f = −A(x)/B(x)` is what `S` looks like from the deep
holes, the **ends point** `z_e = −L_0/L_1`; the certificate is `z_f = z_e`. `|S|` is odd, so both are **on the unit circle**, in each of
the `16` conjugate pictures (every angle multiplied by an odd `k`): at rung `2` the certificate over `ℂ` is one angle equation, where
at rung `3` (`|S|` even) both points are on the deep-hole axis (§79.3).
> **Structural: the two points coincide in every picture. Accident: they are distinct in every picture and equal modulo the prime.**
In the smallest accident the chordal distance runs from `0.29` to `1.98` over the pictures: nothing archimedean is small.

**83.2 The equation** `[P]`+`[T]`. `α = B(x)L_0 − A(x)L_1 ∈ ℤ[ζ_{32}]`, and in every picture
> **`|α| = |B(x)|·|L_1|·\mathrm{chord}(z_f, z_e)`, `∏_{\text{pictures}}|B(x)||L_1|\,\mathrm{chord}(z_f, z_e) = |N(α)|`, `q \mid N(α)`:**
the odd part of the locator at the folded point, times the slope of the ends, times the chord between the two points; an accident is
a nonzero product over the pictures divisible by the prime. The product formula reads it as a separation at the archimedean places
paid for at the place `q`.

**83.3 The census at the working prime** `[T]`. `543512 = 543321` structural `+ 191` accidents, carrying `151` distinct `γ`. On all `191`:
`α ≠ 0` exactly and `α ≡ 0 \pmod q`; **`α = ζ^e\barα`** (real up to a root of unity); **`α` lies in exactly two of the sixteen primes
above `q`, the chosen one and its complex conjugate** (`k = 1, 31`), so `q² ∥ N(α)`; `N(α)/q² = 2^v·(\text{odd square})` with `v ∈ [12, 20]`,
the odd part `1` on `149` and a square such as `31²`, `97²`, `193²` on the other `42`. Coefficient mass `≥ 132`, median `9500`, against
the gate `q^{1/8} = 5.74` (§51.3): none is near it. "Structural" means a certificate at both `q` and `q'' = 268435649`; `300` sampled
ones are exactly zero in `ℤ[ζ_{32}]`.

**83.4 Accidents are prime-specific** `[T]`/`[P]`.

| `r` | `20129` | `100129` | `400033` | `1179649` | `1180577` | `5000161` | `268435649` |
|---|---|---|---|---|---|---|---|
| certificates | `562941` | `546670` | `544058` | `543512` | `543514` | `543363` | `543321` |
| accidents | `19620` | `3349` | `737` | `191` | `193` | `42` | `0` |
| `r ×` accidents `/10^8` | `3.95` | `3.35` | `2.95` | `2.25` | `2.28` | `2.10` | — |
| `\#\mathrm{Bad}` | `17775` | `25121` | `25154` | `24956` | `24950` | `24866` | `24843` |

**The structural set is contained in the certificates at every prime, and the seven accident sets are pairwise disjoint** (`21`
pairs, the neighbours `1179649` and `1180577` included): a smaller prime does not inherit the accidents of a larger one, it has more of
its own. The reason is `[P]`: `α(T)` is one fixed cyclotomic integer and `T` is an accident exactly at the primes dividing it, a finite
list read off one norm — `149` of the `191` are accidents at `q` and nowhere else. "The same set at another prime" depends on the
generator chosen there; the invariant statement is about the Galois orbit of `T`. The count falls roughly like `1/r` (the product
drifts from `3.95` to `2.10`, not constant), and the norms are bounded, so accidents stop: at `268435649` the census is already the
characteristic-zero one, up to the caveat that an accident there which is also a certificate at `q` would be counted as structural.
Accidents add bad `γ` (`24956` against `24843`); the drop to `17775` at `20129` is read as `γ`-collisions in the small field `[D]`, not
checked.

**83.5 What this does and does not say** `[D]`. One rung, one line: rung `2` of the level-`2` line is the only place a carrier line has
a single minor (E6). At rung `3` two conditions must hold at once and §51.3 found none. Nothing here was run at `M = 4`, on
superposed lines (§68, where the pin minor does not factor), or near the prize's prime, where the accident question is (O3). No open
item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 84. Induction in the frequency domain: the rung step is a first-order filter and a removed point sounds as its pure tone in the gap; the spectrum of a locator on the circle is mirror-symmetric, so the read phases of every rung are closed under `q ↔ 2M−1−a−q`; hence the phase law `γ/\barγ = x^{m'}ζ^{−j}` on every certificate, one rung is one real equation, and `γ` is determined up to sign (2026-09-27; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026ew_frequency_induction.py` (~2 min). Asked to work with induction in the frequency domain. `R_q = Σ_ix^iP_{q+Mi}`
(the bulk response, `P_S \bmod (z^M − x)`), `L_q = P_q + ζ^jP_{q+Mm'}` (the ends), `c = (−1)^{|S|}ω(S)`.*

**84.1 The rung step in frequency** `[P]`+`[T]`. `V_{T⊔\{s\}} = (z − s)V_T` is a first-order filter on the spectrum, `F'_k = F_{k+1} − sF_k`
(§72's shift). Read backwards:
> **if `T'` is a rung-`a` certificate for `γ` and `s ∈ T'`, the gap harmonics of `T' ∖ \{s\}` are the pure tone of `s`, `F_{k+1} = sF_k`, `k < a`;**
removing two points leaves a two-tone sequence. Exact on `4000 + 4000 + 158` removals at `M = 2, 4, 8` (rungs `3, 5, 9`). The tone is
**silent** (`F_0 = 0`: the smaller set is a certificate one rung up) on `499`, `1669`, `23` of them.

**84.2 The mirror** `[P]`+`[T]`. A set on the circle has a self-inversive locator, `P_k = c\,\overline{P_{|S|−k}}`. At rung `a ≤ M` the read phases
`q ≥ M − a` are closed under `q' = 2M − 1 − a − q`, and **for any set**
> **`R_{q'} = c\,x^{m'}\,\overline{R_q}`, `L_{q'} = c\,ζ^j\,\overline{L_q}`**
(`19600` of `19600` random checks, six lines, every rung `≤ M`): both responses lie in real forms of `ℂ^a`, and the two real forms
differ by the unimodular factor `x^{m'}ζ^{−j}`.

**84.3 The phase law** `[P]`+`[T]`. Dividing,
> **`γ/\barγ = x^{m'}ζ^{−j}` for every certificate over `ℂ`, at every rung** (above rung `M` by §72's step up);
the bad `γ` of a line lie on one real line through the origin, and are real when `ζ^j = x^{m'}`. Full census of twelve (line, rung)
pairs — `M = 2`: `j = 7` rungs `2..5`, `j = 4` rung `3`; `M = 4`: `j = 6` rungs `4..6`, `j = 3` rungs `4, 5`; `M = 8`: `j = 1, 5` rung `9` — the
law holds on every certificate consistent over `ℂ`, and the only ones that are not are the `191` accidents of §83.
Consequences: **rung `a` is `a − 1` real equations** (one angle equation at rung `2`, §83.1; two at rung `3`, §80.3); with §82.3, **`γ` is
determined by `(S^M, L_S)` up to sign**; and the certificate value of §83 is real up to a root of unity, which is why an accident
lies in the prime and its mirror.

**84.4 The signs** `[T]`. On the lines with `γ` real, negative / positive: `M = 2`, `j = 7`: `329968/213353`, `34945/20365`, `2758/1526`,
`121/68` at rungs `2..5`; `M = 4`, `j = 6`: `306992/2189`, `82679/192`, `17810/8` at rungs `4..6`. No formula. *(A reply in the session
quoted sampled counts; these are the full ones.)*

**84.5 What it does not do** `[D]`. The mirror holds for every set, so it cannot separate periodic from non-periodic: E4 becomes
"two real vectors in `ℝ^M` are parallel only through a periodic part", a cleaner statement, not a proof. No open item changes.
Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 85. Step 0, the periodic part: a line whose periodic sets over all `m'`-subsets of some `(m'+2)`-point subset of the horizon are rung-`M` certificates is a carrier line; the statement of E4 in four languages; what of step 0 remains (2026-09-27; `[P]`/`[T]`, the rest `[D]`; lane 05)

*Harness: `experiments/o026ey_periodic_inverse.py` (~30 s). Asked to attempt step 0 or to look for another chain. For a line
`(σ^u, σ^w)` and a level `M`, `σ^{(r)}_i = σ_{Mi+r}` are the polyphase components; a **carrier line** (here in the general sense) has
`σ^{u,(r)} = c_rs^u`, `σ^{w,(r)} = c_rs^w` for one `c ∈ F^M`. The corpus's carrier lines are the case `c = ` a locator of `M − 1` polygon points
with the evaluation word and the two-term word.*

**85.1 The theorem** `[P]`. For a horizon set `B`, `|B| = m'`, `T_B = π^{−1}(B)` has `V_{T_B} = G_B(z^M)` and rung-`M` rows `⟨G_B, σ^{(r)}⟩`, `r < M`.
> **Let `\mathrm{char}\,F > 2` and `|Ω| ≥ m' + 2`. If for every `m'`-subset `B ⊆ Ω` the `M × 2` matrix `[⟨G_B, σ^{u,(r)}⟩, ⟨G_B, σ^{w,(r)}⟩]_r` has rank `≤ 1`
> (in particular if every `T_B` is a rung-`M` certificate), then the line is a carrier line at level `M`, or `σ^u ∥ σ^w`.**
*Proof.* Each `2 × 2` minor is a quadratic form in `G`, vanishing on the locators of all `m'`-subsets of `Ω`, hence zero (round note
§147, `D = 2`). A matrix `[λ_r, μ_r]` of linear forms with all minors zero: take `λ_r ≠ 0`; if `μ_r = ρλ_r` then `μ_{r'} = ρλ_{r'}` for all `r'`
(columns proportional); otherwise `λ_r, μ_r` are coprime and `λ_r \mid λ_{r'}μ_r` gives `λ_{r'} = c_{r'}λ_r`, `μ_{r'} = c_{r'}μ_r` (rows proportional). ∎
By §72 a certificate at a higher rung contained in a `T_B` makes `T_B` a rung-`M` certificate, so the hypothesis may be read at any
rung. Conversely every carrier line has all `T_B`, with `γ_B = −⟨G_B, s^u⟩/⟨G_B, s^w⟩`.

**85.2 Checks** `[T]`. The squares of the `m'`-subset locators of an `(m'+2)`-subset of the horizon are a basis of `\mathrm{Sym}^2` (`10` of `10`,
`36` of `36`) at `(n, M) = (16,2), (32,4), (32,2), (64,4)`. At `(16,8)` rung `2` and at `(32,16)` rung `4`: a carrier line with random carrier
and random folded words has **`56` certificates, exactly the `56` periodic sets, `56` distinct `γ`**; a line that is a carrier in `u`
only, a line with two different carriers, and a random line have `0`. Three non-carrier lines per size, not a survey.

**85.3 What remains of step 0** `[D]`. (i) Lines with many certificates and no complete `(m'+2, m')` sub-family — the round note's
(IB′), a count of incidences that are not forced. (ii) The carrier here is any vector; holes on the polygon and the two special
words are what buy rung `M + 1`. (iii) The attacker's line has arbitrary coefficients in `F_q` and no lift to characteristic zero: on
it only the fold's linear algebra acts, and the vanishing-sum tools apply once the line is a carrier line with root-of-unity
coefficients. In the arrangement language — `γ` is bad iff the line meets a `t`-secant space of the polygon on the moment curve —
85.1 says a subspace cut in hyperplanes by a complete periodic family is a carrier subspace; the same conclusion from "many" is
step 0, unchanged in difficulty.

**85.4 E4 in four languages** `[D]`, each a restatement of a banked form. *Trigonometry*: when is a product of sines from a subset of
the polygon, sampled at the `M` equally spaced angles halfway between vertices, determined by the first `M − 1` harmonics of the
subset (§78.1, §80.1). *Geometry*: which subsets look, from the `M` deep holes, like their own `M − 1` moment points. *Linear algebra*:
when does the phase matrix of a product of linear factors at roots of unity kill a vector of the fixed line `h_γ` — by §84, when are
two real vectors of `ℝ^M` parallel. *Lie algebra* (a reading, not checked): multiplication by `z` modulo `z^M − w` is the cyclic element,
nilpotent at `w = 0, ∞` and with the deep holes as eigenvalues at `w = x`; when is the semisimple fibre of a locator proportional to
its two nilpotent fibres. No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 86. One group, two actions: the Galois group of the octave step is the deck group of the fold; it transports certificates between the lines over one folded point; the Kummer grading of `ℤ[ζ_n]` over the horizon ring; on twist-stable lines at `M ≥ 4` every bad `γ` lies in the horizon field, so the certificate splits into `M/2` graded certificates; `1/γ` is integral away from `2`; and where `M ≥ 4` enters (2026-09-27; `[P]`/`[T]`, (H) `[C]`; lane 05)

*Harness: `experiments/o026fa_one_group_two_actions.py` (~1.5 min). Asked what connects the fold and the smooth domain, and to continue
the combined view symbolically. `K = ℚ(ζ_{2n})`, `K_0 = ℚ(ζ_n)`, the **horizon field** `F_h = ℚ(ζ_{2n/M})`, `ω = ζ^{n/M}`, deep holes `u = ζ_{2n}^d` with
`d` odd, `π = 1 − ζ_{2n}`.*

**86.1 The group** `[P]`+`[T]`. `G_M = \{k ∈ (ℤ/2n)^× : k ≡ 1 \pmod{2n/M}\} = \mathrm{Gal}(K/F_h)`, cyclic of order `M`, `k = 1 + (2n/M)i`. It acts
> on a deep hole by `u ↦ u\,ω^{di}` (a rotation of the fibre, transitive: **the deck group of the fold**); on `x` trivially; on a polygon
> point `s = ζ^a` by `s ↦ s\,ω^{2ia}` (**the twist** `τ_k`, a rotation by an amount fixed by the index of the point, of order `M/2`).
At `M = 2` the polygon is not moved and the two deep holes are conjugate over `K_0`. The fold and the arithmetic are one identity, the
orthogonality of the characters of `μ_M`: as a projector it is the phase decomposition, as a sum over a fibre it is the vanishing of
the fibre sums (the generators of all relations among `2`-power roots of unity), as a product over a fibre it is Cotes (§82.2).

**86.2 Transport** `[P]`+`[T]`. Let `\mathrm{Cert}(x, j)` be the hole-completed certificates (the equation depends on `S`, `x`, `ζ^j` only; a line
with holes `R` selects `S ⊇ R`).
> **Deck**: `S ↦ ωS` maps `\mathrm{Cert}(x, j)` to itself with the same `γ` (§15 E3). **Twist**: `S ↦ τ_kS` maps `\mathrm{Cert}(x, j)` onto `\mathrm{Cert}(x, kj)`
> with `γ ↦ σ_kγ`, for certificates that hold in `ℤ[ζ]`.
Exact: the deck rotation on `M = 4`, `j = 6, 3` (same `γ` on every certificate); the twist on eight (line, rung) pairs, certificates onto
certificates of the twisted line each time. The twist phase is fixed iff **`j ≡ 0 \pmod{M/2}`** — the residues of §69.4's selection
rules (`j ≡ 0`: free denominators may vanish; `j ≡ M/2`: the pinned stratum exists): **the lines with structure beyond the free stratum
are the twist-stable ones.**

**86.3 `M` equations for one set, one equation for `M` sets** `[P]`. With `E(S, u, γ, ζ^j)` the scalar equation `P_S(u) + γL_S(u) = 0`,
`E(S, σ_ku_0, γ, ζ^j) = σ_k\big[E(τ_k^{−1}S, u_0, σ_k^{−1}γ, σ_k^{−1}ζ^j)\big]`: the certificate at level `M` is the single equation at one deep hole
for the `M` twisted copies of the set with the conjugate parameters, and the copies are polygon sets because the domain is closed
under odd powers. Octave form: `k = 1 + n` fixes `K_0`, so the equations at `±u` are conjugate and each is a pair of equations over
`K_0`; at `M = 4`, `S` is a certificate iff `S` and `τS` both satisfy the half-fibre condition at `y_0 = u_0²` (§74's two antipodal atoms,
turned into one atom and two sets).

**86.4 The Kummer grading** `[P]`. `ℤ[ζ_n] = ⊕_{r ∈ ℤ/(M/2)} ζ^r\,ℤ[ζ_{2n/M}]`, and `σ_k` acts on the summand `r` by `ω^{2ir}`: the eigenspaces of the
twist are the classes of the **index modulo `M/2`**. A polygon point has degree its index; `x` and every horizon point have degree `0`;
`ζ^j` has degree `j`. The coefficient `P_k = ±Σ_{|A| = |S|−k}ζ^{ΣA}` is graded by the index sums of the subsets, so the locator is
**bigraded**: by the size of the subset modulo `M` (the phases, the deck group) and by its index sum modulo `M/2` (the grades, the
twist group). The two decompositions commute; `∏_{s∈S}(1 + tζ^{a_s})` is their common generating function.

**86.5 Rotation strata are horizon numbers; (H)** `[P]`/`[T]`/`[C]`. On a twist-stable line the `γ` of the free and pinned strata,
`−G(x)/(G_0 + ζ^jG_{m'})` and `−G(x)/G_0`, lie in `F_h` (`G` has horizon roots) `[P]`; for the sub-period strata the closed form is not written.
> **(H)** `[C]`: *on a twist-stable carrier line at level `M ≥ 4`, every bad `γ` that holds in `ℤ[ζ]` lies in the horizon field `F_h`.*
`[T]` at `n = 32`: on `M = 4`, `j = 2, 4, 6` at rung `5`, `j = 6` at rungs `4, 6`, and `M = 8`, `j = 0` at rung `9`, the twisted certificate has the
same `γ` on **every** certificate (`27838`, `567`, `82871`, `309181`, `17818`, `53`). On `j = 3` (`M = 4`) and `j = 1` (`M = 8`) the twist phase moves
and no `γ` is kept. E4 implies (H) for the strata of period `M`; the sub-period certificates of the `j = 6` line are among those tested, and beyond
that nothing is claimed for sub-periods. The degenerate line `M = 8`, `j = 4` (`s^u = s^w`, every `7`-set a certificate for one `γ`) is excluded: its dump is
truncated by the engine.
> **Consequence of (H)** `[P]`: if `γ ∈ F_h` the certificate splits by grade, `R_q^{(r)} + γL_q^{(r)} = 0` for every phase `q` and every grade
> `r ∈ ℤ/(M/2)` — `M/2` times as many equations, each a vanishing sum in one graded piece, i.e. the fibre `\{S : γ(S) = γ\}` is stable under
> the twist as well as under the deck group.
**Where `M ≥ 4` enters**: at `M = 2` the twist group on the polygon is trivial, `F_h = K_0`, the grading has one piece and (H) is empty —
which is where the reflection stratum and the single-minor accidents live (§15 E4, E6).

**86.6 The arithmetic of `γ`** `[P]`+`[T]`. Every chord from a deep hole to a polygon point is an associate of `π`, so
> **`P_S(u) = (\text{unit})·π^{|S|}` at every deep hole, `π^{|S|}/γ` is an algebraic integer, and `1/γ` is integral away from `2`.**
The norm of `∏_tP_S(u_t)` is `2^{|S|M/2}` on every sampled certificate; the norm of `∏_tL_S(u_t)` is a power of `2` on every sampled
certificate of a rotation stratum of period `M` (`264`, `299`, `100`, `12` at `M = 2, 4, 4, 8`), so **`γ` is a `\{2\}`-unit there**; on the
reflection stratum of `M = 2` odd primes occur (`24` of `36` sampled; e.g. `31^4`), and one sub-period certificate of `M = 4` with an odd
part was seen in a scratch sample of `400`.

**86.7 Status of the combined view** `[D]`. Proved: the group, the transport, the grading, the splitting under (H), the arithmetic of
`γ`. Conjectured: (H). Not shown: that (H) implies E4 — the lift from a balance of products to a symmetry of the set is still the
open step, now posed on a bigraded object with `M/2` times the equations. The twist relates lines of a family and most
certificates are not twist-stable (`3092` of `82871`, `82` of `613`); it needs characteristic zero and says nothing about (O3). No open
item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 87. Parity and signs: a chord points along the half-sum of its angles, so `γ = 2^{D−2}(ΠS − ΠC)/\cos(Δ/2) = −2^{D−1}(ΠS + ΠC)/ℓ` in the half-angles from the deep hole, and `\operatorname{sign}γ = (−1)^{N_−}\operatorname{sign}(T − 1)\operatorname{sign}\cos(Δ/2)` — three parities: the points past the antipode, the split by the diameter, the carry of the index sum (2026-09-27; `[P]`/`[T]`; lane 05)

*Harness: `experiments/o026fc_parity_and_signs.py` (~20 s). Asked for the link between parity and signs, geometrically and with
trigonometry. The level-`2` line `(32,16)`, hole `0`, `j = 7`, rung `3`, where `γ` is real (§84.3). `D = |S| = 14`; `θ_s = 2πa_s/n` with the
indices `a_s ∈ [0, n)`; `Θ = Σθ_s` **unreduced**, `A = Σa_s`; `Δ = θ_j − Θ`; `ΠS = ∏_s\sin\tfrac{ψ − θ_s}{2}`, `ΠC = ∏_s\cos\tfrac{ψ − θ_s}{2}`, `T = ΠS/ΠC`;
`p_1 = ℓe^{i(ψ − Δ/2)}`; `N_+ = \#\{1 ≤ a_s ≤ 16\}`, `N_− = \#\{a_s ≥ 17\}`. This replaces §84.4's "no formula" on this line and rung.*

**87.1 The half-angle** `[P]`. `u − s = 2i\sin\tfrac{ψ − θ_s}{2}\,e^{i(ψ + θ_s)/2}`: the chord from `u` to `s` is perpendicular to the bisector of the two
points, so it points along the half-sum of their angles, and a product of chords points along half the angular sum. The angular sum
is known modulo a turn, its half modulo a half-turn: one bit, the choice of the square root of `ω`, which is the sheet of the double
cover of the circle (§43's `ℤ/2`).

**87.2 `γ` in half-angles** `[P]`+`[T]`. `P(u) = −E\,ΠS`, `P(−u) = E\,ΠC`, `E = 2^De^{i(Dψ + Θ)/2}` (`D ≡ 2 \bmod 4`), and with `γ = −A(x)/(ω + ζ^j) = B(x)/(ω\bar p_1)`
> **`γ = 2^{D−2}\,\dfrac{ΠS − ΠC}{\cos(Δ/2)} = −2^{D−1}\,\dfrac{ΠS + ΠC}{ℓ}`:**
the difference of the sine product and the cosine product over the cosine of half the twist offset, equivalently their sum over the
signed centroid length. The first form on all `47329` certificates with `\cos(Δ/2) ≠ 0`, the second on all `50305` with `p_1 ≠ 0`; `γ` real
on all `55310`. Equating the two is §80.3's `λ = (1 − T)/(1 + T)`.

**87.3 The three parities** `[P]`+`[T]`, on every certificate.
- `\operatorname{sign}ΠC = (−1)^{N_−}`: a chord from `−u` turns over when its point passes the antipode of `u`.
- `\operatorname{sign}T = (−1)^{N_+}`: the split of `S` by the deep-hole diameter (§82.4).
- `\cos(Δ/2) = \cos(θ_j/2 − πA/n)` depends on `A` modulo `2n`, not modulo `n`: **the carry of the index sum** — which square root of the
  angular sum is taken.

**87.4 The sign law** `[P]`+`[T]`.
> **`\operatorname{sign}γ = (−1)^{N_−}·\operatorname{sign}(T − 1)·\operatorname{sign}\cos(Δ/2)`** on all `55310` certificates
(on the `7981` with `\cos(Δ/2) = 0`, through the second form). Negative / positive by stratum: free (`p_1 = 0`) `2963/2042`; `ω = −ζ^j`
`4650/3331`; the rest `27332/14992`; total `34945/20365`, §84.4's census.

**87.5 Open** `[T]`/`[D]`. Among the `42324` generic certificates the classes `(N_− \bmod 2, T > 1, \cos > 0)` are populated `14204`, `7722`
(`N_−` even, `T < 1`), `8070`, `4396` (`N_−` odd, `T < 1`), `5058`, `2874` (`N_−` odd, `T > 1`): **`T > 1` does not occur with `N_−` even**, not
explained. The law gives the sign of each certificate, not the number of certificates of each sign. At `M = 4` there are four deep
holes and an ends polynomial of degree `3`; the sign law there is not derived. No open item changes. Nothing here bounds anything
at the prize parameters. **The prize is not proved.**

---

## 88. Erratum to §79–§87, after Lane R's review (R18): §85.1 is O026 §147(b) + §124(a), Lane G's G3 at its boundary; (H) is a conjecture whose `n = 32` evidence is implied by the classification; "accidents stop" is a reading; signs, tags, field tags and attributions (2026-09-27; lane 05 with Lane R; `[X]` where marked)

*Gated by Lane R (R19, R20: commit with the fixes, applied). §79–§87 were committed without the gate. Nothing is deleted; a later statement wins. Field tags: `⟨any⟩` every field containing the
roots of unity used, `⟨0⟩` characteristic zero, `⟨r⟩` the prime field. Findings cited as R18.k are in `notes/lanes/LANE_R_REVIEW.md`.*

**88.1 §85 — attribution, characteristic, residue** `[X]` on the claims of novelty. As a statement §85.1 equals **O026 §147(a)
(`D = 2`) + §124(a)** (the rank-one lemma for a matrix of linear forms), which predate Lane G's G3; it is the member `|Ω| = m'+2` of
**G3_Ω** (Lane G, G35.1: more than `\binom{|Ω|}{m'} − \binom{|Ω|−2}{m'}` rank-`≤1` periodic sets inside any `Ω`, `|Ω| ≥ m'+2`, force carrier
`×` envelope) — not implied by G3 as stated, implied by G3's proof verbatim, since G2.1 holds for any label set. "`\mathrm{char}\,F > 2`"
is superfluous (only the *basis* statement of §85.2 needs `2` invertible). **The residue of step 0** (G35.5) is: (0-i) the
non-clique bad parameters of a line that is not rank one on any coordinate flat; (0-ii) a general carrier line with an arbitrary
horizon pencil. The sub-threshold clique layer is open and not needed for the budget (G1.2). **Every rank-one lemma concludes a
general carrier line, never the chain's lines** (G35.4): the periodic layer does not see the horizon pencil. Tag of §85.1: `[P]`
`⟨any⟩`. What §85.1 adds is the reading of the rows as polyphase components and that the hypothesis may be read at any rung (§72).

**88.2 §86 — (H) is a conjecture, and its evidence at `n = 32` is implied** `[X]` on the title. The title of §86 states (H) as a fact;
it is `[C]` `⟨0⟩`.
- `[P]` `⟨0⟩` (Lane R, R18.2(a); Lane A, A29.3): *if the phase span `V_S` of a certificate is spanned by polynomials with coefficients
  in `F_h` and `V_S ⊄ W'`, then `γ ∈ F_h`* — take `Q ∈ V_S ∩ F_h[y]`, `Q ∉ W'`; `γ = −Q(x)/(Q_0 + ζ^jQ_{m'})`. Free and pinned strata: `[P]`.
  **Period `M/2`: `[P]` on the whole shape** (Lane C's C26.2 and C31.1, checked in R20.2: `\mathrm{rank}\,𝐦_S = \mathrm{rank}\,𝐦_B^♭`, so the three
  base vectors are collinear on every certificate of the shape; the rank `3` that core §15 E4 reports `[T]` is a consequence).
  `fold: → core §15 E4's shapes; place: → none.`
- So where the shape classification is `[T]` the equalities of §86.5 could not have failed. It is `[T]` for `j = 3, 6` (core §15) and
  for `j = 4`, rung `5` (`o026fe` asserts `\mathrm{defect}_4 ≤ 7` or `\mathrm{defect}_2 ≤ 3` on every certificate there); **`j = 2` remains
  undecided.** `(n, M) = (32, 8)` is the singularity `m' = 1` and carries no evidence.
- **First test that is not implied:** a stratum of period `M' < M/2`, first at `(n, M) = (64, 8)`, `M' = 2`. Not run; the engine used
  here does not reach `n = 64`.
- §86.4: the grading `ℤ[ζ_n] = ⊕_rζ^rℤ[ζ_{2n/M}]` is a direct sum for every `M`; reading the summands as **eigenspaces** of the twist
  over `F_h` needs `μ_{M/2} ⊂ F_h`, i.e. **`M² \mid 4n`** (Lane C, C28). True at `(32, 4)`, `(32, 8)`; not at every prize parameter.
  When it fails `σ_k` permutes the summands (`r ↦ rk \bmod M/2`); §86.5's "`M/2` times as many equations" then reads "one family of
  equations per orbit of grades" (R19.7).
- §86.3: "at `M = 4`, `S` is a certificate iff `S` and `τS` both satisfy the half-fibre condition" holds with the **conjugate
  parameters** `(σγ, σζ^j)` for `τS` (R18.4); with the same `γ` it is (H).
- §86.2: "the lines with structure beyond the free stratum are the twist-stable ones" is `[T]` at `(32, 4)`, not parametric (R18.9).
- §86.5 "Consequence": for the **minors** the splitting by grade needs no (H) (a coarsening of 281-A, §69.5); what (H) adds is the
  splitting of the linear rows `R_q + γL_q = 0` (R18.12). §86.1: "the generators of all relations" are the `μ_2`-fibre sums only.
- §86.6: the norm `2^{|S|M/2}` is taken from `ℚ(ζ_n)`; "`γ` is a `\{2\}`-unit on the rotation strata" is `[P]` (core §15 E6, §58.1), the
  samples are `[M]`.
- Attribution of §86.1–86.2 in pieces: image §54.1, §54.3, §64.1; orthocentre §179.3, §183.6, §196; Lane G G9; Lane C (the twist
  over `𝔽_r`); core §15 E3. New in §86: `G_M = \mathrm{Gal}(K/F_h) =` the deck group on the deep-hole fibre, the grading, and (H).

**88.3 §83 — what the census shows** `[X]` on "accidents stop". **"Structural `=` identity in `ℤ[ζ]`" is now `[T]`, exact**: on all
`543512` certificates of rung `2` the minor is computed in `ℤ[ζ_{32}]`; `α = 0` on `543321` and `α ≠ 0` on `191` (`o026fe` (c)). Since the
census at `268435649` has `543321` certificates, **"the census at `268435649` is the characteristic-zero census" is `[T]`**. What is `[D]`
is the absence of accidents at larger primes: with `r ×` accidents `≈ 2.1·10^8` the law predicts `≈ 0.8` at `268435649`, so observing
none is not evidence of a stop, and the norm bound (`≤ 2^{320}`) is nowhere near that prime. `[P]` `⟨0⟩` (R18.15): **`α = −c²x^{m'}ζ^j\barα`
for every set**, by the mirror at `a = M = 2`; so `α ∈ 𝔓 ⟹ α ∈ \bar𝔓`, and `q² \mid N(α)` because `𝔓 ≠ \bar𝔓` (`q` splits completely); only
"exactly two of the sixteen primes" and `q² ∥ N(α)` are `[T]`.

**88.4 §82, §79.5 — a sign** `[X]` on the displays as general. `∏_tP_S(u_t) = (−1)^{|S|}∏_s(x − s^M)` and
`P_k = (−1)^{|S|}ω\,\overline{P_{|S|−k}}`; the displays of §82.2, §82.3, §82.1 and §79.5 are the case `|S|` even, which is every census quoted
(odd rungs). In §82.3 `ℓ` is the leading coefficient of `L_S`, not §80.3's signed length; "the resultant never zero" is `[T]`; the
modulus form uses the extra row and holds **on a certificate**.

**88.5 §80.1, §84.3 — the mirror closure at rung `M+1`** `[P]` `⟨0⟩` (Lane R, R18.6; checked here on `1800` random multisets, six
lines). `|S| = M(m'+1) − 2`. For `q ≤ M−2`: `R_{M−2−q} = c\,x^{m'}\overline{R_q}`, `L_{M−2−q} = c\,ζ^j\overline{L_q}`; the top phase is
self-paired, `R_{M−1} = c\,x^{m'−1}\overline{R_{M−1}}`; and **the extra row is the mirror of the top row**,
`(xR_{M−1},\ ζ^jP_{M−1+M(m'−1)}) = c\,(x^{m'}\overline{R_{M−1}},\ ζ^j\overline{L_{M−1}})`. Hence, if the `M` phase rows hold and `L_q ≠ 0` for
some `q ≤ M−2`, the phase law holds and the extra row follows: **in characteristic zero the divisibility of §80.1 is the
certificate**, outside the hidden stratum `L_q = R_q = 0` for all `q ≤ M−2` (at `M = 2` the dihedral one). Over `𝔽_q` the proof does
not transfer; whether the implication holds there is not decided (§78.1 saw it hold on its sample). This proves §78.1's observation and extends §84.2 above
rung `M`. `fold: → §75.1–§75.2 with conjugation in place of the reflection lift; place: → the real form, orthocentre §205.4.`

**88.6 §84 — attribution and hypothesis.** The mirror identities of §84.2 re-derive; their ingredients are banked and were not
cited: NS1003 §30(d), §35(c), §53 (self-inversive locators); image §75.1–§75.2 (the index permutation and the factor `x^{m'}/ζ^j`);
§60 (the twist condition); orthocentre §205.4, §206.2 (the real form). **Lane G's G28 item 4** states that all bad `γ` of a
mirror-invariant pencil (`ζ^j = x^{m'}`) are real up to one phase, from the closed forms of its two explicit families, with the
mechanism named ("the pencil is defined over the real form of the mirror"); G28.3's "the whole census" is `[T]` at `n' = 8, 16`.
**New in §84.3:** the phase law for every certificate without the classification, for every twist `j` (the factor `x^{m'}ζ^{−j}` of a
pencil that is not mirror-invariant), and at every level and rung. §87.2's half-angle form is likewise G28 item 4's
("sine of the sum" against "sum of the sines") and §58.1, extended to every certificate of the line.
Hypothesis to add: some read `L_q ≠ 0`. Tag `[P]` `⟨0⟩`.

**88.7 §87 — two parities on sets** `[X]` on §87.5's "not explained", for sets only. The hole is counted in neither `N_+` nor `N_−`,
so on a **set** `N_+ + N_− = |S| − 1 = 13` and the two have opposite parity: `N_−` even `⟹ T < 0 < 1`. That explains the empty class on
the `50687` certificates that are sets. On the `4623` **multiset** certificates (hole inside `T`) `N_+ + N_− = 12`, parity excludes
nothing, and `T > 1` with `N_−` even still does not occur (`o026fe` (e), with a tolerance; `T = 1` exactly on the stratum
`ω = −ζ^j`): **`[T]` and unexplained on the generic multisets.** The displays of §87.2 assume `D ≡ 2 \pmod 4` and `ζ^j = x^{m'}`; for `D` even
the general form is `γ = −2^{D−2}e^{i(Dψ − θ_j)/2}(i^DΠS + ΠC)/\cos(Δ/2)` (R18.8). Set versus multiset is nowhere stated in §79–§87; it
should be.

**88.8 §79.1, §81.3 — definitions.** The "word" is the generating function `Σ_ls_ly^{−l}` of the syndromes and
`c̃(y) = Σ_{t<M}c_{M−1−t}y^{−t}`; with these the two supports agree. Parametrically `x^{m'+1} = ζ^{en/4}` (`e` the odd exponent of the line).
§79.3's "quarter-turn" is exact in the coordinate `z/u`; §79.4's pole `z_0 = 0` holds the `6520` dihedral and `1461` pinned sets.

**88.9 Field tags** (R18.14). `⟨any⟩`: §79.1, §79.2, §79.6, §79.3–79.4 (the product form, with formal conjugation), §80.1 (certificate `⟹`
divisibility), §80.2, §80.4, §81.1–81.4, §82.2–82.3 (formulas), §82.5, §84.1, §85.1, the deck half of §86.2. `⟨0⟩`: §79.3 (reality),
§80.1 (converse), §80.3, §82.3 (modulus), §82.4, §83.1–83.2, §84.2–84.3, §86.1, §86.3, §86.4 (eigenspaces: under `M² \mid 4n`), §86.6, the twist half of §86.2, (H), §87.
`⟨r⟩`: every census. Further attributions: §80.4 `→` NS1003 §120; §82.5 `→` orthocentre §246.

No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 89. The barrier and the twist test: E4 is false over small fields, so its proof needs a characteristic-zero input; the Galois twist separates the census at `q_0` from the small-field extras, and the extras that pass are of sub-period shape; three cases of a certificate under the twist; rounds 5 and 6 of the lanes (2026-09-27; `[T]`/`[C]`/`[D]`; lane 05, with Lanes A, C, G, R)

*Harness: `experiments/o026fe_barrier_and_twist.py` (~10 min). Asked whether a proof in linear algebra or in the frequency domain is
possible, then to test before banking. Level-`4` lines `(32,16)`, holes `0,1,2`; "the census at `q_0`", `q_0 = 1179649`, stands for the
characteristic-zero census: at level `4` that identification is `[T]` by agreement at two primes (core §15 E6), exact arithmetic
having been done at rung `2` of the level-`2` line only; the barrier does not depend on it. `τ` is `s ↦ s^{17}`; `\mathrm{defect}_P(S)` the number of points of `S` outside full cosets of `μ_P`.*

**89.1 The barrier** `[T]` `⟨r⟩`. At `r = 97, 193, 257, 353, 449, 577` the census contains the census at `q_0` (no certificate missing)
and has extra certificates: `j = 3` rung `5`: `8, 0, 1, 2, 1, 1`; `j = 6` rung `5`: `5, 4, 0, 2, 0, 0`; `j = 4` rung `5`: `6, 2, 0, 0, 1, 0`;
`j = 6` rung `4` (`r = 97, 193, 257`): `322, 140, 25`. Every certificate at `q_0` has `\mathrm{defect}_4 ≤ 7` or `\mathrm{defect}_2 ≤ 3`; the
extras reach `\mathrm{defect}_2 = 14`, and **sets with no antipodal pair occur**: `3,4,10,15,21,22,23,24,25,28,29` with the holes (`j = 6`,
rung `5`, `r = 97`) and `3,4,5,6,7,9,12,14,15,26,27,29` with the holes (`j = 6`, rung `4`, `r = 193`). `𝔽_{193} ⊇ μ_{64} = μ_{2n}`; `𝔽_{97}` contains
`μ_n` only, which is all the line needs. At `M = 8`, rung `9`: no extra.
> **E4 is false over `𝔽_{97}` and over `𝔽_{193}`. No argument valid over every field containing `μ_{2n}` — in particular no argument of
> linear algebra or Fourier analysis over a field — proves E4.**
Predicted by Lane C (C3.7 `[D]`: "(Rank₂) cannot have a characteristic-free proof") and measured there at the same primes (C23.4);
C23.4's "every accident set is `μ_2`-periodic" is `[X]` by the set above (C28).

**89.2 What a proof may use** `[D]`. One input true in `ℤ[ζ]` and false in `𝔽_{97}`: the vanishing-sum principle (integer linear
algebra in the basis of the half-polygon), size (the norm gate), the mirror (proved: the phase law), the twist ((H), conjectured).
The deck invariance is `⟨any⟩` and cannot separate.

**89.3 The twist test** `[T]`. On the twist-stable lines every certificate of the census at `q_0` has its twist image a certificate
of the twisted line with the same `γ`, at every `r`. Of the extras the twist image is a certificate (always with the same `γ`) on
`22` of `322`, `3` of `140`, `1` of `25` (`j = 6`, rung `4`); `1` of `5`, then none (`j = 6`, rung `5`); `5` of `6`, `2` of `2`, `1` of `1`
(`j = 4`, rung `5`). The deck image is a certificate with the same `γ` on every extra. Over all six (line, rung) pairs and six
primes (scratch run): `1208` extras, `37` pass the twist, `1208` pass the deck test.
> **Every extra that passes has `\mathrm{defect}_2 ≤ 1` and its twist image is a deck rotation of it; no failing extra has that
> property.** No extra has a twist image that is a certificate with the same `γ` and is not a deck rotation of it.
The passing extras are sets of sub-period shape: accidents of the base one level down (C26.2, ungated: such a set is a
certificate over any field iff its base is). They do not contradict the shape statement of E4 over `𝔽_r`; the barrier is carried
by the other `1171`. The converse (every extra of that shape passes) is what the second sentence of the box says on these lines.
The statements of C25.3 and A29.6 quoted next are **ungated**.
Lane C (C25.3 `[P]`): the twist test is exactly membership of the minor ideal in the horizon prime; it is necessary for a
structural certificate, sufficient only below a mass threshold, and blind to accidents that live in the horizon field. Lane A
(A29.6): twist-closure is a filter for good reduction, not a proof of it.

**89.4 Three cases of a certificate under the twist** `[P]`/`[C]`/`[D]`. On a twist-stable line, in characteristic zero, the twist
image `τS` of a certificate is a certificate of the twisted line for `σγ`, by Galois alone; (H) is needed for the census (the same
`γ`), not for the structure of `S`. Three cases.
- *`τS` is a deck rotation of `S`* (at `M = 4`: the odd-indexed points of `S` come in antipodal pairs, e.g. every `S ⊂ μ_{n/2}`). The
  twist says nothing, (H) is automatic when everything lies in `F_h`, and E4 — the **shape** `G(z^{M/2})K`, `\deg K < M` — is a full
  statement. Open.
- *`τS` is not a deck rotation of `S` and has the same `γ`.* Then by §90.2 (two certificates of one `γ` differing in at most `a` points
  share their codeword) the points moved by the twist are silent whenever there are at most `a` of them, and the error support
  lies in `S ∩ τS` `[P]` `⟨any⟩`. This is a statement about padding; it does not give the shape of the support.
- *(H)* `[C]` `⟨0⟩`: the `γ` is the same. Its `n = 32` evidence is implied by the classification (§88.2).
**These three do not make E4**: the first case is E4 itself on the sets the twist fixes. Among the `1208` extras the premise of the
second case does not occur, so they are no evidence for it. The barrier forbids a field-free proof of E4; it says nothing about
which of its parts is field-free.

**89.5 Rounds 5 and 6 of the lanes** `[D]`, pointers only; the items are **ungated** unless Lane R's R18–R19 say otherwise, and live
in the lane files; the discussion and its outcome are in `notes/lanes/DISCUSSION_ROUND6_20260927.md`.
- *Lane A* (A28–A37): Lemma U — chord products from a deep hole factor uniquely (from the independence of the cyclotomic units at
  `2`-power conductor; R19: stands, `[P]` given that classical statement; false over every finite field, C31.2); Lemma M — the
  modulus of the locator is constant on each half of the deep-hole fibre iff the set is `μ_{M/2}`-periodic; (Ends) `[C]`,
  equivalent to E4; (H) is equivalent up to a sign to `\mathrm{Res}(L_S, z^M − x) ∈ F_h`; the crossing lemma (A35).
- *Lane C* (C24–C32): the assembly `\#\mathrm{Bad} ≤ B_0 + B_1` (C26.1); a set of sub-period shape is a certificate over any field iff its
  base is (C26.2, period `M/2`, rung `M`); the certificate variety is the pull-back of one determinantal variety of dimension `2M`
  (C29.1).
- *Lane G* (G34–G44): the census bound `\#\mathrm{Bad} ≤ r\binom{ν}{d}` on coordinate flats (G37); G3_Ω and the residue of step 0 (G35);
  the twist does not act on general lines over a finite field, the dihedral group does (G36); the fusion lemma (G41.1).
- *Lane R* (R18, R19): the review behind §88 and the gate on this section; the mirror closure.
- *Joint chain* (three lanes agree on the shape): object and finiteness `[P]`; the fold lemma `[P]` at period `M/2`, `[C]` beyond; no
  certificate without a periodic part `[C]` `⟨0⟩`, missing; step 0 and the accident budget `[C]`, missing; assembly `[P]`. Three
  different first lemmas were named and none was proved. Twist-and-intersect was rejected as a counting step: its dimension
  count needs `M²/2 ≥ (M−1)m'`, false at `(32, 4)`, true at `(64, 8)` and at the prize parameters.

No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 90. The core problem on the error side: a hole-completed structured line is the pull-back of a horizon line, a set certificate is a codeword of degree `≤ N − M` agreeing with a fibre-constant word, the certificates of one `γ` are stars over the exact error supports of a short list of codewords; the error support is a union of cosets of `μ_P` iff the codeword is a polynomial in `z^P`, so the core statement is "every close codeword is even"; on every set certificate at `n = 32`, `M = 4, 8` the codeword is a polynomial in `z^{M/2}`; the affine maps `s ↦ ζ^cs^k` act on the twist defect `θ = j − m'e'` by `θ ↦ kθ`, and `θ` is the angle of the phase law (2026-09-27; `[P]`/`[T]`/`[C]`; lane 05, the fold lemma Lane R's)

*Asked to continue symbolically, targeting the fundamental core problem directly. Gated by Lane R (R20). `S` is the hole-completed
set and is assumed to be a **set**, i.e. the holes lie outside `T` (Lemma A1's hypothesis `T ∩ Z = ∅`); the certificates with a hole
inside `T` — Lane A's **hole-blind** certificates (A1, A8.3) — are outside this section, see 90.4; `n' = n/M`, `m' = n'/2 − 1`, `N = D = n/2`; `x = ζ^{e'}`, `e' = (M/2)e`, `e` odd; `h_i(γ) = x^i + γ(δ_{i,0} + ζ^jδ_{i,m'})`.*

**90.1 The hole-completed line is a pull-back** `[P]` `⟨any⟩`. `fold: → Lane A's Lemma A1 with Z = R, applied to the carrier line
c(X)U(X^M) of core note §0; new here is the explicit ρ_γ; place: → none.` The rows of a hole-completed certificate are `Θ_γ(z^kP_S)`, `k < a`, with
`Θ_γ(P) = Σ_{i ≤ m'}h_i(γ)P_{M−1+Mi}` (row `k ≤ M−1` is the phase `q = M−1−k` against `h_γ`, row `M` is the extra row). `Θ_γ` is the
functional of the word
> **`r_γ = π^*ρ_γ`, `ρ_γ(w) = n^{−1}Σ_{i ≤ m'}h_i(γ)\,w^{n'−1−i}`** — a function on the horizon lifted to the polygon, constant on
> every fibre of the fold,
and `S` with `|S| = D − a + M − 1` is a rung-`a` certificate iff `r_γ` agrees off `S` with a polynomial `c` of degree `≤ N − M`
(`r_γP_S` has no harmonic `−1, …, −a`, so `r_γP_S = cP_S` with `\deg c ≤ n − 1 − a − |S|`). The holes have been absorbed into the
dimension of the code, `N − M + 1`; a carrier line with holes `R` sees the certificates `S ⊇ R`. `[T]`: on `300` sampled
certificates of each of `M = 2` (rung `3`), `M = 4` (`j = 3, 6`, rungs `4, 5`) and all `58` of `M = 8`, `π^*ρ_γ` agrees with one
polynomial of degree `≤ N − M` on the complement of `S`.

**90.2 Lists, cores, stars** `[P]` `⟨any⟩`. `fold: → the silence criterion is Lane A's A8.4 ("the core is the support of the error",
A9); §72 is the case of one point; the disjoint union of stars and the radius |S' ∖ S| ≤ a were not found stated; place: → none.` Two rung-`a` certificates `S, S'` of one `γ` with `|S' ∖ S| ≤ a` have the same codeword (two polynomials of degree
`≤ N − M` agreeing off `S ∪ S'`, `|S ∪ S'| ≤ D + M − 1`), hence `S ∩ S'` is a certificate at rung `a + |S' ∖ S|`. So
> **the rung-`a` certificates of `γ` are the disjoint union, over the codewords `c` within distance `D − a + M − 1` of `r_γ`, of the
> stars `\{S ⊇ E_c\}` over the exact error supports `E_c = \{r_γ ≠ c\}`**;
a point of `S` is silent (§84.1) iff it is outside `E_c`. §72's step down is the case of one point.

**90.3 The fibre polynomial** `[P]` `⟨any⟩`. `fold: → core §15 E4 (the phase span), §61.2; place: → none.` Write
`c = Σ_{r<M}z^rc_r(z^M)`, `\deg c_0 ≤ m'`, `\deg c_r ≤ m'−1` for `r ≥ 1`. On the fibre over `y` the errors are the non-zeros on
`\{t^M = y\}` of `q_y(t) = Σ_{r<M}c_r(y)t^r − ρ_γ(y)`, of degree `< M` in `t`. Hence a dichotomy: **either `c_r ≡ 0` for every
`r ≥ 1`** — `c = π^*c_0`, every fibre is all error or all agreement, and the certificate is the horizon certificate of `c_0` lifted
(the rotation strata) — **or at most `m'−1` horizon points are common zeros of the `c_r`, `r ≥ 1`, and each of the other
`≥ m'+3` fibres contains an error** (a non-zero polynomial of degree `< M` cannot vanish on a fibre). In the sparse-tail form:
`F = c − t^NR_γ(t^M)`, `R_γ(w) = n^{−1}Σ_ih_i(γ)w^{m'−i}`, is a polynomial of degree `≤ n − M` with no term in the degrees
`N−M+1, …, N−1` and only multiples of `M` from `N` on, vanishing on at least `N + a − M + 1` polygon points.

**90.4 The fold on the error side, the core statement, and its census** `[P]`/`[C]`/`[T]`.
> **(Fold on the error side)** `[P]` `⟨any⟩`, `\mathrm{char} ≠ 2` (Lane R, R20.5; re-derived here). *Let `P \mid M` and `c` of degree `≤ N − M`
> with error support `E` against `π^*ρ_γ`, `|E| ≤ N − 1`. Then `E` is a union of cosets of `μ_P` iff `c ∈ F[z^P]`; and then `c = c'(z^P)`
> with `c'` a codeword at `(n/P, M/P)` against the pull-back of the same horizon pencil, with error support `E^P`.*
*Proof.* `π^*ρ_γ` is a function of `z^M`. If `ηE = E`, `η ∈ μ_P`, then `c(ηz) − c(z)` has degree `≤ N − M` and vanishes off `E`, on at least
`N + 1` points, so it is zero. Conversely `c ∈ F[z^P]` and the word are both `μ_P`-invariant. ∎ The word is fixed by the deck group,
so **the deck group acts on the list of close codewords**, and
> **(Core)** `[C]` `⟨0⟩`: *for `M ≥ 4`, every polynomial of degree `≤ n/2 − M` within distance `n/2 − 1` of a word `π^*ρ_γ` of the
> pulled-back pencil lies in `ℂ[z^{M/2}]`* — the deck group acts on the list through its quotient of order `2`.
> **(Core₂)** `[C]` `⟨0⟩`: *every such polynomial is even.*
(Core₂) implies (Core) by induction on `(n, M) ↦ (n/2, M/2)` down to level `2`, on the lines whose twist stays in the class at each
level (the twist-stable ones, `ζ^j ∈ μ_{2n/M}`); it is stated at radius `N − 1` (rung `M`) because `|E| ≤ N − 2` gives
`|E^2| ≤ N/2 − 1`. By 90.3 a close codeword that is not even has errors in at least `n/4 + M/2 + 1` antipodal classes. (Core) is E4
of core §15 on the error side **for certificates with the holes outside `T`**; core §15 E4 says "level `M` or `M/2`" and §69.4(ii)
"some `M' \mid M`": by the fold lemma the three readings are one statement about the codeword, and at `(32, 4)` they coincide.

`[T]`, every **set** certificate (`o026fg`):

| line, rung | sets | hole-blind, excluded | cores by `(|E|, \mathrm{defect}_M, \mathrm{defect}_{M/2})` | codewords per `γ` |
|---|---|---|---|---|
| `M = 4`, `j = 3`, `5` | `505` | `108` | `(12,0,0)`: `505` | `1` for all `46` |
| `M = 4`, `j = 6`, `5` | `43969` | `38902` | `(8,0,0)`: `43624`; `(12,0,0)`: `172`; `(12,12,0)`: `172`; `(14,10,0)`: `1` | `1`: `10`, `2`: `18`, `3`: `1`, `4`: `3` |
| `M = 4`, `j = 6`, `4` | `142737` | `166444` | `(8,0,0)`: `139251`; `(12,0,0)`: `1732`; `(12,12,0)`: `1732`; `(14,10,0)`: `22` | `1`: `4`, `2`: `24`, `4..6`: `4` |
| `M = 8`, `j = 1`, `9` | `58` | `21` | `(8,0,0)`: `58` | `1` for all `4` |
| `M = 2`, `j = 7`, `3` | `50687` | `4623` | `(12,0,·)`: `41895`; `(14,0,·)`: `2800`; `(14,6,·)`: `3192`; `(14,10,·)`: `2352`; `(14,14,·)`: `448` | `1`: `3640`, `2`: `1858`, up to `16` |

On every set certificate at `M = 4` and `M = 8` the core has `\mathrm{defect}_{M/2} = 0`, i.e. **the codeword is a polynomial in
`z^{M/2}`**. The bound of 90.3 is attained: the cores `(12,12,0)` and `(14,10,0)` at `M = 4` meet exactly `m'+3 = 6` fibres. At `M = 2`
the statement is empty, and the cores with `\mathrm{defect}_2 = 6, 10, 14` are the reflection stratum: whole sets, no silent point.
**One conductor**; `(32, 8)` is the singularity. **Not covered:** the hole-blind certificates. For them the equivalence of 90.1
fails — either the hole is a silent point and the support is a set certificate one rung up, or the certificate is one of the word
`(z − h)π^*ρ_γ`, which is not fibre-constant, against a code of one more dimension. They are not all padded (at `M = 2`: `4623` at
rung `3` against `4284` certificates of any kind at rung `4`, so at least `339` are not). Their error supports were not computed.

**90.5 The stabiliser of a line in the holomorph** `[P]` `⟨0⟩` for the action on certificates that hold in `ℤ[ζ]`; the bookkeeping is
`⟨any⟩`. `fold: → the holomorph acting on pairs (line, certificate) with γ ↦ ς_gγ is orthocentre §203.1, the action of Gal on Cert_γ §203.2, the
affine group {x ↦ c x^g} orthocentre §3, §129, Lane A A26.2; image §54.3, §86.2. Not found, and new: the action on the parameters
(e', j) of the chain's lines, the invariant θ, the compensating rotation, the stabiliser; place: → none.` For `c ∈ ℤ/n` and `k` odd let `A_{c,k}(s) = ζ^cs^k`. Rotation by `ζ^c`
sends `\mathrm{Cert}(e', j)` to `\mathrm{Cert}(e' + cM,\ j + cMm')` with the same `γ` (`P_{ζ^cS}(z) = ζ^{c|S|}P_S(z/ζ^c)`; both blocks of the ends scale
alike up to `ζ^{−cMm'}`), and `σ_k` sends it to `\mathrm{Cert}(ke', kj)` with `γ ↦ σ_kγ`. Hence
> **`A_{c,k} : \mathrm{Cert}(e', j) → \mathrm{Cert}(ke' + cM,\ kj + cMm')`, `γ ↦ σ_kγ`.** The folded point is fixed iff `c ≡ −(k−1)e/2 \pmod{n/M}`,
> and then the **twist defect `θ := j − m'e'`** goes to `kθ`.
So: (i) for every odd `k` there is a rotation, unique up to the deck group, such that the composite fixes the folded point;
(ii) the hole-completed certificate families over one folded point are classified, up to these maps, by `v_2(θ) ∈ \{0, 1, …, ∞\}`;
(iii) the stabiliser of the line is `\{k ≡ 1 \bmod n/\gcd(θ, n)\}` times the deck group; (iv) **at `θ = 0` — the twist condition
`ζ^j = x^{m'}` — every odd `k` occurs: a group of order `Mn/2` acts on the certificates, and the bad `γ` that hold in `ℤ[ζ]` are
closed under `\mathrm{Gal}(ℚ(ζ_n)/ℚ)`**; (v) `θ ↦ kθ` holds for every `c`, not only the compensating one, `θ` being rotation-invariant.
§86's twist is `k ≡ 1 \pmod{2n/M}` with `c = 0`; `A_{c,−1}` with `c ≡ e` is §75's reflection lift composed with the conjugation of `γ`, in
the stabiliser iff `2θ ≡ 0` (§75.2's `ζ^{2j} = x^{2m'}`). The phase law of §84 holds on every line and is not a stabiliser statement; what
ties it to this section is
> **`γ/\barγ = x^{m'}ζ^{−j} = ζ^{−θ}`: the twist defect is the angle of the phase law.**
The census of a carrier line with fixed holes is not an invariant of `θ`, because the maps move the holes.
`[T]` (`q_0`, rung `M+1`): for `k = 3, 5, 7, 15` and the lines `M = 4` with `j = 6, 3, 2`, `M = 2` with `j = 7, 4`, `M = 8` with `j = 1` —
twenty-four maps — the image of the certificate set of the line with holes `R` is exactly the certificate set of the line
`(x, j + (k−1)θ)` with holes `A_{c,k}R`. `\#\mathrm{Bad}` agrees except at `M = 2`, `j = 7`, where it is `6271 → 6270, 6270, 6270, 6269`
(the certificate sets are in bijection; the reductions of `σ_kγ` collide differently). At `M = 4`, `j = 6`, `k = 15` the `γ` is the
same on all `82871` (`k = 15 ≡ −17`: mirror and twist, `γ` real and in the horizon field).

**90.6 What this does to the chain** `[D]`. The joint chain of the lanes (discussion file, 5.3) has one missing structural step;
on the error side it is (Core), and Lane R (R20) referees it as the right single statement for that step, the strongest of the
four lanes' missing steps (E4 `⟺` (Ends) `⟺` (Core) extended to the hole-blind certificates; (H) is a consequence). By the fold lemma
the chain's fold step is `[P]` at every period on the error side; what stays `[C]` beyond period `M/2` in C26.2 concerns the padding,
which 90.2 makes free. 90.2 turns "which sets are certificates" into "which codewords are close to `π^*ρ_γ`", a list of
length `≤ 6` on every level-`4` line measured. 90.3 says the alternative to a lifted horizon certificate costs an error in at
least `m'+3` fibres. 90.5 gives the symmetry group under which (Core) and the census are to be stated; it relates different `γ`,
so by itself it proves no case of (Core). Not shown: (Core); any statement at `n = 64`; anything about lines that are not
pull-backs. No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**

---

## 91. Induction from the singularity along the fold: a close codeword that is not even has a free deck orbit of `M` codewords; at the singularity the refined pair count forbids it at every level over every field, and the fold carries the statement down the tower; above the singularity the count reverses; in the regime `M ≥ 2m'` a close codeword defined over the horizon field is even; at the answer point the horizon is fixed at `μ_{128}`, so the prize climbs one tower, and the hard direction (fixed level, horizon to infinity) sits at the Nyquist threshold with a bounded excess (2026-09-27; `[P]`/`[T]`/`[D]`; lane 05, with Lanes A, C, G, R on the items marked)

*Gated by Lane R (R22: commit with the fixes, applied). Asked to run the induction from the horizon and from the singularity, one fold at a time, then to target the most difficult
case and to say what happens at infinity. Setting and notation of §90: set certificates, hole-completed; `N = n/2`, `n' = n/M`,
`m' = n'/2 − 1`; a **close codeword** is a polynomial `c` of degree `≤ N − M` agreeing with `r_γ = π^*ρ_γ` on a set `A`, `|A| ≥ N + 1`.*

**91.1 The two-sheet form** `[P]` `⟨any⟩` (found independently by Lane R, R21, and Lane C, C35.1). `fold: → §81.3, §79.1 (the words as
waves), §90.3 (the sparse tail); place: → none.` `r_γ = χ·c_R` with `χ(z) = z^N = ±1` the sheet and `c_R = R_γ(z^M)`,
`R_γ(w) = n^{−1}Σ_ih_i(γ)w^{m'−i}`, itself a polynomial of degree `N − M`. So `c − c_R` vanishes on the even-sheet agreements `A_+` and
`c + c_R` on the odd-sheet ones `A_−`; if `c ≠ ±c_R` then `a_± ≤ N − M`, hence `a_± ≥ M + 1` and **every error support has at least `M`
points on each sheet.**

**91.2 The orbit principle** `[P]` `⟨any⟩` (also A40, C37). `fold: → §90.4 (the deck group acts on the list); place: → none.` The
stabiliser of `c` in the deck group is a subgroup `μ_P`, and every non-trivial subgroup of a cyclic `2`-group contains `−1`. So
> **a close codeword that is not even has trivial stabiliser: its `M` rotations `c(ηz)`, `η ∈ μ_M`, are `M` distinct close codewords
> of the same word.** (Core₂) `⟺` the deck group has no free orbit on any list; it follows from any list bound `< M`, and a list
> bound `Λ` gives `c ∈ F[z^P]` with `P ≥ M/Λ`.

**91.3 The refined overlap** `[P]` `⟨any⟩`. `fold: → the Johnson-type counts of the corpus (NS1003 §97(b); O026, the packing route, closed as saturating
at Johnson); place: → none.` For `η ∈ μ_M` not fixing `c`, `c(z) − c(ηz)` has no term in the degrees `≡ 0 \bmod M`, in
particular no constant term and no term of degree `N − M`; it vanishes on `A ∩ η^{−1}A`. Hence `|A ∩ ηA| ≤ N − M − 2`, and summing
over the orbit, with `a_y` the number of agreement points in the fibre over `y`,
> `Σ_ya_y(a_y − 1) ≤ (M − 1)(N − M − 2)` for a close codeword that is not even.

**91.4 The singularity tower** `[P]` `⟨any⟩`. `fold: → §62 (the singularity solved: one full coset and a free defect, one bad γ per
horizon point), core §15 step 2; here re-proved on the error side with the fold as the induction; place: → none.` At `n' = 4`
(`N = 2M`): `Σ_ya_y ≥ 2M + 1` on four fibres gives `Σ_ya_y(a_y − 1) ≥ M(M − 1)` by convexity, against `(M − 1)(M − 2)` from 91.3. So,
for `R_γ ≢ 0` (at `m' = 1`, `γ = −1` with `x = ζ^j` is §62.1's degenerate line and `γ = −1` with `x ≠ ζ^j` has no close codeword),
**at the singularity every close codeword is even, at every level `M ≥ 2`, over every field containing `μ_n`.** By
the fold lemma (§90.4) `c = c'(z²)` with `c'` a close codeword at `(n/2, M/2)`, again at the singularity; by induction `c ∈ F[z^M]`.
Shorter, by 91.1: `a_+ + a_− ≤ 2(N − M) = N < N + 1` unless `c = ±c_R`; so the close codewords are `±c_R`, and the agreement is a whole
sheet plus the fibres over the zeros of `R_γ` on the other sheet — one bad `γ` per horizon point. The result is §62.1's statement; new here are the
proof on the error side, every field containing `μ_n`, the radius `N − 1`, and that **the absence of small-field extras at `(32, 8)`
is now a theorem**. `[T]`: no extra at six primes (`o026fe`), every core one full fibre (`o026fg`).

**91.5 Above the singularity the count reverses** `[P]`. With `|A| = N + 1` the convexity bound is
`M²(m'+1)/2 − Mm' − 1 + O(1/m')` and 91.3 allows `M²m' − Mm' − 2M + 2`; the difference is `M²(1 − m')/2 + 2M − 3` (with integers `+ 2M − 2`; the same sign),
positive iff `m' = 1`. For `m' ≥ 3` **this** count of agreement pairs does not exclude a free orbit; the barrier (§89.1) says no count
can. The reason it works at the singularity and nowhere else (Lane R, R22): there the hole-completed code has rate `1/4`, its
Johnson radius is `n/2`, and `N − 1` is the last radius inside it; at `m' = 3` the Johnson radius is `0.388\,n`. 91.4 is the closed
Johnson route used at its edge. There is no fold
between horizons: the word of the horizon `μ_{2n'}` restricted to one sheet is a single polynomial `±c_R`, not the two-sheeted
word of `μ_{n'}` (§62.4: carrier lines do not form a tower in that direction).

**91.6 The regime `M ≥ 2m'`** `[P]` `⟨0⟩`, conditional. `fold: → G9, orthocentre §203.2 (Galois orbits of polygon points over the
horizon field), §86; place: → none.` Let `γ, ζ^j ∈ F_h = ℚ(ζ_{2n'})` — the first is (H), the second a twist-stable line — and let `c` have its coefficients in `F_h`. On an antipodal class with
exactly one agreement point `z`, `z = (r_γ(z) − c_e(z))/g(z²)` with `c = c_e + z\,g(z²)`, so `z ∈ F_h(z²)`; for a `2`-power root of unity this
forces `z ∈ μ_{2n'}`, which has `n'` antipodal classes. A close codeword that is not even has at least `M + 3` such classes (§90.4,
R20). So
> **if `M + 3 > n'`, i.e. `M ≥ 2m'`, a close codeword with coefficients in the horizon field is even.**
More generally the agreement set of such a codeword is a union of Galois orbits over `F_h`: the points of odd index come in
cosets of `μ_{M/2}`. **Not proved:** that a close codeword has its coefficients in `F_h`. The Galois group of the octave permutes
the list, so this is again a statement about orbits on the list. `(32, 4)` is outside the regime (`4 < 6`); `(64, 8)` is inside.

**91.7 The horizon at the answer point does not depend on `n`** `[P]` from the scoreboard's formula, under three hypotheses.
`fold: → PRIZE_GRAPH (the answer point a^* = 2^{s^*} + 1, s^* = ⌈\log_2(cn/A)⌉, c = \log_23/2, A = \log_2(ε^*|𝔽|); its line B141, "a^*−1 = n/\log_2|𝔽| —
horizon-only"), O026 §145 (one field statement at conductor 256), §62 and §45 (the crossing); the sentence "the horizon is fixed for
every n" was not found stated; place: → none.` **Hypotheses:** rate `1/2` (the scoreboard's table has `a^* = 4097` at rate `1/16`); `A` fixed,
i.e. one field and one `ε^*`; and the answer point itself, which the scoreboard calls bracketed, not pinned, until (O5). Then
`cn/A = n/160.08`, so `2^{s^*} = n/128` for every `n = 2^m`, `m ≥ 8` — in general the horizon is `2^{⌊\log_2(A/c)⌋}`: **at the answer point
`M = n/128` and the horizon is `μ_{128}`, `m' = 63`, whatever `n`.** As `n → ∞` the prize climbs the tower over one fixed horizon;
`M ≥ 2m' = 126` from `n = 2^{14}` on. If (Core) holds, the list at every level is the pull-back of the list at level `2`, a fixed finite
problem at conductor `256` (O026 §145).

**91.8 The two directions to infinity, and the hardest case** `[D]`.
- *Fibre to infinity, horizon fixed* (`M → ∞`): the free orbit has `M` members, the Galois group of the octave has order `M/2`, 91.6
  applies. Every tool strengthens.
- *Horizon to infinity, level fixed* (`M = 4`, `n' → ∞`): the pair count fails by `≈ M²m'`, 91.6 fails, the twist group on the polygon
  has order `2`, and `≈ 2^n` agreement sets are constrained by `M − 1 = 3` equations, each a determinant of size `≈ n/2`. The
  evaluation word is the reproducing kernel of the code at the half-point `x` moved to the upper half band by `χ`; the codeword
  lives in the lower half band; the agreement required is `N + 1` and interpolation gives `N − M + 1` for free. **The excess is `M`,
  bounded, while the density tends to `1/2`, the Nyquist threshold**: no argument that sees densities sees the statement. This is
  the most difficult case as mathematics; `(32, 4)` is its smallest member and the only conductor with data.
- *For the prize* the difficulty is at the bottom of its tower: level `2` over `μ_{128}` (where (Core₂) is false, the dense cores of
  §78.4 have no closed form, the census must be right to `2`–`3` bits, and accidents have one minor), and the levels `4, …, 64` over
  `μ_{128}`, which are in the regime `M < 2m'` and through which the fold induction passes.

**91.9 A measurement by stabiliser** `[T]`/`[D]` (scratch run `stabiliser_types.py`; level `4`, `n = 32`; the **set** `S` is classified,
not its error support). Round 7 of the lanes predicts three rates for small-field extras whose codeword is not even: `1/q` for
accidents of the base, `q^{−(M/2−1)}` when fixed by one reflection, `q^{−(M−1)}` for the trivial stabiliser. On the line `j = 3`, which
has no reflection, rung `4`: extras with no symmetry `282, 19, 13, 6, 5, 1` at `q = 97, 193, 257, 353, 449, 577` against
`\binom{32}{12}/q³ = 247, 31, 13, 5.1, 2.5, 1.2`. On the twist-condition line `j = 6`: at rung `5` every extra is fixed by a reflection
lift or of even type; at rung `4` the extras with no symmetry number `300, 137, 24, 55, 7, 11`, of which about `21` per rung-`5`
extra (`5, 4, 0, 2, 0, 0` of them) are paddings — an estimate, not a count — leaving `≈ 195, 53, 24, 13, 7, 11`, several times the
prediction at the larger primes. Unexplained there. A set of `15` points cannot be fixed by `a ↦ k − a` with `k` odd, so at rung `4` a
reflection-fixed extra is a `14`-point support with one padding point. The right test classifies the error support.

No open item changes. Nothing here bounds anything at the prize parameters. **The prize is not proved.**
