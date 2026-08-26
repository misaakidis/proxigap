# PRIZE ROUND 546 — the interior descent DERIVED, and the chain through the **regular-local** lens: smooth domain = regular ring, rigidity = ultrametric Hadamard equality, the calculus is complete because there are no higher syzygies

**2026-08-27. Horizon route; M0, then the simplification.** Two halves. First: the
interior-window descent (M0's skeleton) is derived — it is Berlekamp–Massey verbatim, with the one
determinant as its nonsingularity. Second: the syzygy calculus and the descent are two instances of
**one structural fact — the smooth domain's arithmetic is a regular local ring of dimension 1** —
and reading the chain through that lens collapses three of its mechanisms into one and re-homes the
open safety item. Symbolic throughout; the only measurements cited are this round's own
verifications. Artifacts: `experiments/r546_82_structured_probe.py`, `r546_m8_n64_scan.c`,
scratchpad `r546_descent_check.py`, `r546_rank_lemma.py`.

**Frontier datum (completed during the round):** the exhaustive `m = 8` scan at `n = 64` —
`C(32,8) = 10{,}518{,}300` class-sets × 128 sign patterns = **1.35·10⁹ pair-free
8-configurations, exact in `ℤ[ζ_{64}]`** — found **zero** vanishings of `e_2, e_3, e_4` (with
`e_1` by the antichain and `e_5..e_7` by the palindrome, this is all of mass 8): **total rigidity
at mass 8 extends to `n = 64`.** The two-block structured families are likewise empty at
`n = 32, 64`.

---

## Part I — the interior-window descent (M0 skeleton)

### 1. Polyphase split `[P]`

`T = U ⊔ δ^{−1}(T_1)`, `E_T(z) = A(z)B(z²)`, `A = A_e(z²) + zA_o(z²)`. The rung-`a` window at
offset `j` splits by parity of the index into **two half-windows on `A_e·B` and `A_o·B`** — the
same descendant probed by the carry's two polyphase components, lengths `⌈(a−1)/2⌉` and
`⌊(a−1)/2⌋`, overlapping ranges.

### 2. The window is a linear recurrence — Berlekamp–Massey verbatim `[P]`

`(A_e)_0 = 1` makes `[y^κ](A_eB) = 0` on a range say: `B`'s stream **follows the recurrence with
connection polynomial `A_e`** there; likewise `A_o` (leading coefficient `−e_1(U) ≠ 0`, antichain).

> ### An interior window does not say the descendant vanishes — it says the descendant is *locally explained by the carry*: the carry **is** the connection polynomial, the window is the run of zero discrepancies, the rung is the linear complexity. Build and verify are the two evaluation orders of this recurrence; they meet at every rung.

### 3. The pinch `[P at u ≤ 3; generic-verified]`

`A_e, A_o` share a root iff `A` has an antipodal root pair: **pair-freeness ⟺ coprimality**,
`Res(A_e,A_o) = ±∏_{i<j}(u_i+u_j)`. The combined conditions form the **interleaved Sylvester
band** of `(A_e,A_o)`; its minors are subresultant-like. Closed form at `u = 3`:

> `e_1e_2 − e_3 = (α+β)(β+γ)(γ+α)` `[P; 448/448]` — the R513 determinant as the descent's own nonsingularity. Its failure mod `p` (`p ∣ ∏(u_i+u_j)`) is exactly R534's dirty-side norm divisibility: **the residue is the descent's determinant dying mod `p`.**

### 4. The trichotomy, and R512's leak derived `[P skeleton; M exhaustive n = 16]`

Conditions (`a−1`) vs touched descendant coefficients (`≈ ⌈(a−1)/2⌉ + ⌊u/2⌋`):

| carry | consequence |
|---|---|
| `u = 0` | **copy**: descendant gap `⌈(a−1)/2⌉` at `⌊j/2⌋`, cert copies (R504's law) |
| `0 < u < a` | **over-pinch**: all touched vanish — gap `⌈(a−1)/2⌉ + ⌊u/2⌋`, *longer*; the stratum's values are deeper-rung values one level down — **R512's leak, derived** |
| `u ≥ a` | **free**: codim `a−1` on `B`, `F ≈ (u−a)/2` — THE_PROOF §6's `F` on its true domain |

**Carries never shorten the gap; they lengthen it.** Verified exhaustively at `n = 16`, rung 3,
all offsets: `u = 1` copy (both conditions collapse to `B_{⌊j/2⌋} = 0`, cert `= B_{⌊j/2⌋+1}`
exactly — derives R504's "40/40, 0 new") **320/320**; `u = 3` over-pinch **128/128**. Rank lemma
stress-tested (4000 pair-free trials, 0 failures; rank collapses on antipodal carries — the
mechanism is pair-freeness and nothing else).

### 5. M0's residue

(1) the **rank lemma** in general (`u ≤ 3` proved; strategy in Part II §8); (2) **boundary
windows** — near `B`'s top the range truncates and the top coefficient is a *known unit*: the
conditions turn inhomogeneous = value conditions (torsor/corner; R504's deep-pencil new values);
(3) the staircase re-derivation on this skeleton.

---

## Part II — the chain through the regular-local lens

### 6. Smooth domain = regular ring; the antichain **is** regularity `[P]`

At the one relevant prime, `ℤ[ζ_n]_𝔮` is a **regular local ring of dimension 1** (a DVR,
uniformizer `w = ζ−1`), residue field `𝔽₂`, and

> `\mathrm{gr}_𝔮\,ℤ[ζ_n] = 𝔽₂[\bar w]` — one bit per grade. **The strong antichain is the regularity of this ring**: distinct leading orders cannot cancel because the graded ring is a (one-variable, one-bit) domain.

And the domain is "smooth" in the literal geometric sense: the lowbit law
`v(x−1) = 2^{v₂(\mathrm{addr})}` says the `𝔮`-filtration of `μ_n` **is** the fold tower
(`μ_n ∩ (1+𝔮^{>2^s})` = the `2^s`-fold subgroup): *the tree is the metric.* Total ramification at
2 (R417's "smoothness = total ramification") is the arithmetic form of this statement.

### 7. The fold is a monogenic ramified quadratic step; **"signs cost `h`" is its different** `[P]`

`ℤ[ζ_n] = ℤ[ζ_h][z]/(z² − ζ_h)` (free rank 2, monogenic). Hence, in one line each:

- **Étale off `𝔮`**: the derivative `2z` is invertible away from 2 — *every* obstruction of the
  chain lives at the one prime. (The route's "never archimedean, only `𝔮`" as a smoothness
  statement.)
- **The different is `(2)`**: `𝔡 = (f'(ζ_n)) = (2ζ_n) = (2)`, `v_𝔮(2) = h`. The fold's fibre is a
  `μ_2`-torsor whose two sheets agree to depth exactly `h` (`v(x−(−x)) = v(2x) = h`):
  **item 35's "signs cost `h` digits" is the different of the fold** — the two-scale structure,
  the sign channel, and M4's attribution sheet have this single source.
- **Build/verify meet by formal smoothness**: on the locus where Lemma A's diagonals are units
  (alive pencils, item 15′), lifting digit-by-digit is unique — Hensel = the verifier reproducing
  the builder's numeral (B55). Binding on the smooth locus is the infinitesimal lifting criterion;
  the census is entirely a census of the **non-smooth locus**, stratified by corank = rung.

### 8. Rigidity at every rung = **ultrametric Hadamard equality**; the determinant's depth is the transport cost `[P]`

For a matrix over an ultrametric field: `v(\det M) ≥ Σ_i \min_j v(M_{ij})`, with **equality iff
the leading-form matrix is nonsingular over the residue field**. Over the smooth domain the
residue field is `𝔽₂` and leading matrices are **Pascal mod 2** (the digital theorem), so the
equality case is decided by **Lucas** — this is why "the same resultant is nonzero at every rung"
needs no computation, and it is the proof *strategy* for the rank lemma: eliminate grade by grade;
pivot availability at each grade is an `𝔽₂` (Lucas) question; regularity lets elimination commute
with the grading. (The archimedean Hadamard is vacuous here — B145's unimodularity; the
finite-place Hadamard carries everything.)

For the one determinant itself, each factor's valuation is exact (`v(u_i+u_j) = v(x_i+x_j)` since
`v(x_i+x_j) ≤ h/2 < h = v(2)`):

> ### `v_𝔮(\mathrm{Res}) = Σ_{i<j} 2^{v₂(a_i − a_j − h)}` — the determinant's depth is the configuration's **total antipodal proximity**: its `𝔮`-distance to the pair divisor `∏(x_i + x_j) = 0`. Every rigidity constant of the chain is a valuation-distance to that one divisor — and this quantity is R499's transport metric, giving the isometry's metric an intrinsic home: **the transport cost is the valuation of the discriminant of the descent.**

### 9. The syzygy calculus is **complete** because there are no higher syzygies `[P]`

`ℤ` and `ℤ[ζ]_𝔮` have global dimension 1: **kernels of integer matrices are free, first syzygies
are everything** (the dimension-1 shadow of Hilbert's syzygy theorem), and Smith normal form
computes the full solution structure of any linear system over every `ℤ/2h` (elementary divisor
ring). Consequently R545's calculus is not a heuristic with a sound kill list — it is a **decision
procedure**: per matching, the Smith data (elementary divisors + affine values + kernel weights)
*is* the complete theory; kills are its readable consequences, and a survivor's solution lattice
decides realizability exactly. R545's fence "sound, not proven complete" upgrades to: *the
calculus decides every cell; only the enumeration is finite work.*

### 10. What simplifies, and where the open safety item now lives

- **Three mechanisms become one.** THE_PROOF §3 (chart/antichain), §5 (fold rank), §8 (gate) are
  a single principle: *linear algebra over a regular local ring proceeds one grade at a time; on
  the smooth domain the grade-level matrices are Pascal mod 2, so pivots are Lucas and
  nonsingularity is Hadamard equality priced by the pair divisor.* The descent (Part I) is this
  principle applied to the interleaved band.
- **`Bad` is a determinantal stratum.** The bridge (B128) already says it: `Bad(L)` = the rank-1
  locus of the `2×a` syndrome matrix. Its **expected codimension `a−1`** is exactly
  Eagon–Northcott's `(2−1)(a−1)` — the codimension the census uses everywhere.
- **The open safety item, re-homed.** Item 3(B)'s "section-free uniform bound" is the statement
  that the rank-1 determinantal locus meets the domain's configuration variety **properly** (in
  expected codimension) — over the regular base in char 0. And the dirty side is precisely
  **excess intersection mod `p`**: the same determinant (§3, §8) dying on the special fibre. The
  clean/dirty dichotomy = proper/improper intersection — one picture, char-free above, per-prime
  below.

## 11. Fences

Part I §§1–2 proved; §3–§4 proved at `u ≤ 3` and exhaustively verified at `n = 16` (rung 3);
the general rank lemma open, with §8's graded-elimination strategy. Part II: §6, §7, §9 are
standard commutative algebra correctly instantiated (monogenicity, different, gl.dim 1) — their
value is the *identification* with the chain's banked mechanisms, each stated above in one line.
§10's Eagon–Northcott/properness reading is a **reformulation** of open item 3(B), not progress
on it — but it names the right theorem-shape. The mass-8 `n = 64` scan is exhaustive as stated
and sits under B137's calibration fence like every finite measurement. **The prize is not
proved.**

## 12. Next

**(a)** The rank lemma by graded elimination (Lucas pivots — §8's strategy); **(b)** the boundary
form of the descent (where values live); **(c)** the staircase on the derived skeleton;
**(d)** the properness formulation of 3(B): what "expected codimension over the smooth domain"
needs beyond Cohen–Macaulayness of the determinantal ideal — this is the route's form of the
safety residue.
