# SESSION SYNTHESIS — the digital session: one theorem, one confirmed error, and the problem contracted to a point

**2026-08-20.** Continues `SYNTHESIS_SESSION_AUDIT_20260820.md`. Rounds 418–425 plus the audit
that opened the session. Artifacts: `9081877f` (audit), `bbac1f04` (intuitions handoff),
`5f6725f8` (first synthesis), `c3d7995a` (LANDING_DIGITAL + the n = 32 run), `bfc20210` (418),
`d56ea833` (419), `e7b8671d` (420), `bb31175e` (421), `a14df528` (422), `a1a8503c` (423),
`36d27bc7` (424), `d98f1006` (425). The parallel agent's `5d11286d` (417) merged
LANDING_DIGITAL into the ledger.

---

## 0. The session in three sentences

An audit found the chain's census constant to be the **antipodal ladder** quoted as if it were the
general census — 24 bits — and an exhaustive `n = 32` run confirmed it. The same audit's ultrametric
follow-up produced the program's first genuinely **digital theorem**: `e_j(T) ≡ C(m,j) (mod 𝔮)`,
which empties **half the pencils** at every 2-power domain. Reducing everything to parameters then
contracted the whole open problem — Keystone and dirt alike — to the **single point (n, ρ) = (256, 1/2)**,
with a margin under three bits and a dirt tolerance of **six**.

---

## 1. The audit, and its experimental confirmation

**F1.** `2^100.44` is R365's count for the **antipodal pencil**; R365-C/F say so explicitly, and
R386/R388 list the general pencils as open. Rounds 390–413 nonetheless carried it as *the* census.
The measured extremal tracks the **crystal** `C(n/2, n/4−1) = 2^124.15`.

**Confirmed.** Exhaustive at `n = 32` (all 471,435,600 configurations, correct ring
`ℤ[x]/(x^16+1)`): `max_j |Φ(ℱ_j)| = 15900` at the middle pencil `j = 7`, against crystal `11440`
(**+0.475 bits**) and ladder `3280` (**+2.28 bits**). Deviation from the crystal is flat across six
orders (`−0.21, −0.49, −0.18, +0.61, +0.13, +0.475`); deviation from the ladder climbs as `log₂D`.

**Cost to the chain.** R400's `2^109.47` and R412's `2^111.1` are ~15 bits low; the write-up's
"margin 17.5 bits" is really **2.85**; and **409-D's licence for a lossy Keystone is void**.
R331's original 2.85 was right all along. **F2:** R412's headline census also silently re-imports
`525 = 1+N₀` from the retracted R399.

---

## 2. The digital turn

**The central fact.** `2` is totally ramified in `ℚ(ζ_n)` **iff** `n = 2^k`, so `R/𝔮 = 𝔽₂` and
**modulo 𝔮 every point of the domain is 1** — the domain collapses to a single point of
multiplicity `n`. Everything it knows is in the digits. This is the arithmetic cause of which
409-B (counting vacuous) and 411 (second moment blind) are the coding-theoretic symptoms, and it
restates smoothness better: **smoothness is total ramification at 2**.

**The fold is the Frobenius.** In characteristic 2, `(1+xz)² = 1+x²z²` while a doubled cell gives
`(1+xz)(1−xz) = 1−x²z²`: **doubling a cell is squaring**. Hence signs vanish in the first `n/2`
digits, and the `𝔮`-adic expansion of a certificate is the **Merkle path of its configuration**,
read root-first.

**The theorem (416-A).** Since every root of unity is `1` mod `𝔮`,

> ### e_j(T) ≡ C(m, j) (mod 𝔮) for every T, so C(m,j) odd ⟹ ℱ_j = ∅.

At rate 1/2 on a 2-power domain, `m = 2^(k−1) − 2` has bits `1…k−2`, so by Lucas **every even j is
a submask: half the pencils are identically empty.** Seven lines, prime-free, unconditional;
verified exhaustively at `n = 16` and `n = 32`. It also gives `δ*` a fourth and purely arithmetic
reading — `m = 2^t − 2` are exactly the integers whose even submasks are all the even numbers below
them, so **the answer point is where the binomial coefficients turn odd**.

**The closed form (418-A).** With `θ = z/(1+z)` and `φ_c = x^c − 1`, `1 + x^c z = (1+z)(1+θφ_c)`
and a doubled cell is `(1+θφ_c)²`, so

> ### Ē_j = Σ_r C(m−r, j−r)·h_r,  h_r = e_r({φ_c}^{μ_c})

— the configuration enters only as a multiset, the pencil only as a row of binomial coefficients
(verified 15000/15000). By Kummer the weights are one condition with a **fixed mask**
`bits(j−r) ∩ bits(m−j) = ∅`. From this: 416-A in one line; torsion-is-free for odd `j`; and the
**address calculus** `ord_u(x^c − 1) = lowbit(c)` (verified), whence digit 1 is
`N₀·C(m−1,j−1)` and digit 2 is `N₁·C(m−1,j−1)`.

**The trichotomy.** Half the pencils dead (even `j`); a quarter **pinned** (`j ≡ 1 mod 4`, where
`ℱ_j` is exactly the torsion locus — verified at `n = 16, 32`); a quarter **free**
(`j ≡ 3 mod 4`), where the capacity is decided and where the prize's middle pencil `j = 63` lives.

---

## 3. The converse programme (419, 421)

* **Reciprocity.** `e_{m−j}(T) = e_m(T)·conj(e_j(T))` with `e_m(T) ≠ 0`, so **ℱ_j = ℱ_{m−j} as sets** —
  one line from R377-A, apparently never used this way, and confirmed exactly by the `n = 32` data.
* **Rigidity from pair-freeness.** `gcd(U,V) = 1` (a common root would force `z` and `−z` both in `Z`).
* **The termination lemma.** In `R/2R`, `a₁ = Σ_{c∈A} x^c`, a sum of **distinct monomials**, so
  `a₁ = 0 ⟺ A = ∅`. This is what converts "a digit vanishes" into "the configuration is empty" —
  the step the digit ladder provably could not supply.
* **Cases closed.** `a = 0, 2, 4` for **every** even `i`. `a = 2` collapses to one line via the
  closed form; `a = 4` works because `α = a/2 = 2` makes the palindrome force all of `V`'s
  coefficients to share a valuation, and `b = 2^(k−2) − 3` has bit 1 clear so exactly one of
  `C(b,i), C(b,i−1)` is odd — the ultrametric then finishes.
* **What remains.** `a ≥ 6`, reduced to the single comparison **v_𝔮(e₁(Z)) ≤ v_𝔮(e₃(Z))**.

---

## 4. The classical bounds, placed (420)

Johnson and Elias–Bassalygo are **complete theorems of the archimedean place** — they extract
everything `∞` contains and are tight at the flat configuration. The Johnson radius is a **crossing
between places**: the code's degree bound `ρn` against the archimedean baseline `s²/n`. In the
program's own coordinate, **Johnson is a rung-Θ(n) theorem and capacity is rung 2**.

Geometrically, **Johnson prices angles and an ultrametric has none** — packing is free, only
branching costs; the Flip Lemma replaces the overlap bound with *rigidity*. EB is single-scale
because Johnson is; **one fold halves the entropy exponent** (`251.6 → 124.15`), the move it cannot
make. And the parallel in the arithmetic half: **the weight floor is Johnson for the ideal lattice**
— same convexity, sharp at the same flat configuration, blind past it.

Punchline: `log₂ C(n/2, n/4) = n/2 − ½log₂(πn/4)`, so **the prize's entire margin is the Stirling
correction of a central binomial coefficient**, less one bit — and the cliff `n ≈ 262` is the same
equation solved for `n`.

---

## 5. The parametric reduction (422–425)

**The budget.** Everything commensurable in bits, with `A = Q − E`:

> ### Q ≥ E + (n/2)·H(δ) − ½·log₂(π n δ(1−δ)) + log₂(1 + N₀(p))

**Two exponents.** Crystal `X(n,δ) = (n/2)H(δ) − ½log₂(πnδ(1−δ))`; ladder `Y(n) = (n/4)log₂3 − 1`,
**rate-free**; gap `log₂D(n) ≈ 0.1038n − ½log₂(πn/4) + 1`.

**Four ceilings.** collapse `Q/H`; census `2A/H`; **attack `4(A+1)/log₂3` (proved, rate-free)`;
cleanness `x·log₂x = Q`. Census-vs-attack crosses at `ρ ≈ 0.24`, so rates 1/2, 1/4 are
census-limited and 1/8, 1/16 are **attack-limited — their ceilings are theorems**.

**Cleanness is a single-level problem.** The weight floor `w ≥ p^(4/n_t)` *strengthens* down the
tower, and `p > (n_t/4)^(n_t/4)` holds for `n_t ≤ 180`. So levels 128, 64, 32 … are provably clean
for **every** admissible prime: **fold once and the prime stops mattering.** The entire arithmetic
residue sits at the starting domain.

**Why not domain-only for all primes.** `𝔮` lies above 2 and every admissible `p` is odd, so
**p ≡ 1 (mod 𝔮)**: modulo the place where the digital machinery lives, all admissible primes are
the same element. `N₀(p) = |𝔭 ∩ T|` is a *varying lattice* met against a *fixed set*, and only the
lattice moves. The correct all-primes theorem is the **dichotomy**.

**The octave theorem.** With `n_clean = 4x` (`x log₂x = Q`) and `n_max = 2A/H`, the hard band's
width is a ratio, `n_max/n_clean ≈ A·log₂Q/(2·H·Q) ≈ 1.99` — **one octave**, so it contains exactly
one power of two. Setting the ratio to 2 gives `A/Q = 4H/log₂Q`, i.e. **E ≈ Q/2** — precisely
`ε* = 2^−128` over a field below `2^256`. **The parameter choice is explained without reference to
any prime.** And the inversion: the band closes once `E ≥ Q(1 − 2H/log₂Q) ≈ 191`, so **demanding
more soundness makes the question decidable**; weakening `ε*` is what creates the open problem.

**Rungs cannot buy back a dirty prime.** Because `H′(1/2) = 0`, `X(a) ≈ n/2 − a²/(n ln2)` and a
rung is worth ≈0.02 bits at the answer point; buying `B` bits costs `a ≈ √(4 + B·n·ln2)`. One bit
needs rung 13.5; sixteen bits lands exactly on Johnson. **The whole pre-Johnson gap is worth ≈16
bits.**

**The dirt demand, corrected.** `2^26.5` was computed against the ladder. With the crystal:

> ### (1 + N₀)·2^124.15 ≤ 2^127 ⟹ **N₀(p) ≤ 6**

A 24-bit tightening; against the heuristic `max_p N₀ ≈ 3` the margin is a **factor of two**. It also
tightens the field requirement to `log₂ p ≥ 254.63`, i.e. **p must be a 255-bit prime** — and gives
a checkable statement about the deployed target: **BLS12-381 is safe at (256, 1/2) iff N₀(r) ≤ 3**
(0.23 bits at 3, failing at 4).

**One point.** `n = 256` is the answer-point ceiling at **every** menu rate (512 is provably unsafe
at all four), and the margin at `n = 256` runs 2.85 / 25.2 / 58 / 82.9 bits at ρ = 1/2, 1/4, 1/8,
1/16. So rate 1/2 is the only hard rate, **cleanness only matters there**, and

> ### the entire open problem is the single point (n, ρ) = (256, 1/2).

---

## 6. Six corrections, owned — and they cluster

1. The handoff's §3 claim (cell-closed injection dissolves F1) — **withdrawn**; the lemma stands.
2. The measurement used to withdraw it — **void**: even `j` at non-2-power orders, families that do
   not exist at 2-powers.
3. The `n = 16` reading suggesting F1 might reopen — **refuted by `n = 32`**; at `n = 16` the
   ladder–crystal gap `D = 1.40` is too small to separate them.
4. Clobbering the parallel agent's `ROUND417` — **restored byte-identical**, mine renumbered to 418.
5. A **ring bug**: `x^(n/2)+1 = Φ_n` only for 2-power `n`; the `n = 20` pruning table is withdrawn
   (the `n = 16` rows stand).
6. The `n = 24` "mismatch" of 416-A — **my over-extension past its hypothesis**: at `n = 24` the
   residue field is `𝔽₄`, not `𝔽₂`, so the theorem does not apply. The theorem is untouched.

> **Four of the six (2, 3, 5, 6) are the same mistake: treating a non-2-power order as a small
> version of the problem.** R1 was written down this session and then broken three times by its
> author. It should be the first line of any working note here.

---

## 7. What is open

1. **Keystone.** The `j ≡ 1 mod 4` converse for `a ≥ 6` — one inequality, `v_𝔮(e₁(Z)) ≤ v_𝔮(e₃(Z))`;
   and the general de-cohering census in the free quarter `j ≡ 3 mod 4`.
2. **Dirt.** `N₀(p) ≤ 6` at the named prime — decidable, and pointed at BLS12-381.
3. Both live at `(n, ρ) = (256, 1/2)` and nowhere else on the menu.

## 8. Next, in order

1. **Run the certificate at BLS12-381's scalar field** — the question is `N₀(r) ≤ 3`.
2. **`n = 64`, odd `j` only** — takes the intermediate evidence for the converse from one data point
   to four. (416-A halves the cost: even `j` are empty.)
3. **Propagate `N₀ ≤ 6`** into R386, R400, R412, which still carry `2^26.5`.
4. **Bring the paper documents into line** — `WRITEUP_MCA` §10, `PAPER_SKELETON` item 60 and
   `PAPER_PART3` still say 17.5 bits.

## Fences

416-A, 418-A, 419-A/B, 421-A–D and the reciprocity are proved and, where stated, verified. The
crystal census is **measured** (six-order extremal), so everything downstream of it — the 2.85-bit
margin, `N₀ ≤ 6`, the BLS12-381 threshold — inherits that status; what is certain is that `2^26.5`
is a ladder-era number that cannot stand alongside a crystal census. The attack ceiling
`4(A+1)/log₂3` is proved and rate-free; the census ceilings are measured. `max_p N₀ ≈ 3` is a
Poisson heuristic, not a bound. 424-D is load-bearing: `X` is the **rung-2** census only, and
nothing here predicts capacity at rung ≫ 2 — which is why Johnson is untouched. Everything is at
rate 1/2 on a 2-power domain unless stated.

**The prize is not proved.** But it has moved from a chain with an unexamined constant to a system
of equations with one open point in it: one domain size, one rate, one classification with three
cases closed, and one prime property bounded by six.
