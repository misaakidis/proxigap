# PRIZE ROUND 431 — the mechanism round: shell rigidity, the banded category, and the digit calculus as the move identity

**2026-08-20. Symbolic only — no experiments run.** Everything below is proved by hand derivation;
the machine spot-checks owed are listed in §11. Distilled items live in `CHAIN.md` B27–B37, C17,
and the rewritten K1; this file carries the full derivations and the intermediate facts that did
not become chain items.

> **Method rule R6 (adopted this round, user directive): pin the elementary mechanism.** A digit
> identity must be exhibited as an instance of a named mechanism — a **move** (subtraction, A6/B25),
> a **symmetry**, or a **valuation**. A proof that is only a binomial manipulation is not finished:
> find the move behind it. (This round's history is the argument: the Block-2 formula was first
> obtained by telescoping sums, and turned out to be the move identity read mod 4.)

---

## 1. Shell rigidity, and tie telescoping

**Theorem (shell rigidity) [P].** Let `v : μ_n → ℤ` be an *integer* vector, `φ_v(y) = Σ_c v_c y^c`,
`v̂(r) = φ_v(ζ^r)`. If `v̂(r) = 0` for one `r ≠ 0` with `v₂(r) = i`, then `v̂(r′) = 0` for **every**
`r′` with `v₂(r′) = i`.

*Mechanism (valuation/Galois).* `ζ^r` is a primitive `2^{k−i}`-th root of unity; its minimal
polynomial over `ℚ` is `Φ_{2^{k−i}}`; `φ_v ∈ ℤ[y]` vanishing at one root of `Φ_{2^{k−i}}` is
divisible by it, hence vanishes at all of them — which are exactly `{ζ^{r′} : v₂(r′) = i}`. ∎

**The null set of an integer vector on `μ_{2^k}` is a union of 2-adic valuation shells**, because
the divisor lattice of `x^n − 1` over `ℚ` is the *chain* `Φ_1 | Φ_2 | Φ_4 | ⋯ | Φ_{2^k}`. Special
case: null on the odd shell ⟺ `Φ_n | φ_v` ⟺ `v_c = v_{c+h}` ⟺ `v` is a **fold pullback**.
Non-2-power `n` have rich divisor lattices — Lam–Leung's sporadic species live in the extra
`Φ_d`'s. This is working rule R1 as a theorem.

**Corollary (tie telescoping) [P].** If `e_i(T) = e_i(T′)` for all `i ≤ d`, then
`v = 1_T − 1_{T′}` is a pullback along `⌊log₂ d⌋ + 1` folds.

*Proof.* Newton's identities are triangular with rational coefficients, so the `e`-ties are
power-sum ties, i.e. `v̂(r) = 0` for `r ∈ [1..d]`. Every shell `i ≤ ⌊log₂ d⌋` has its minimal
element `2^i ≤ d`, hence is entirely null; so
`(y^n−1)/(y^{n/2^{L+1}}−1) = ∏_{i=0}^{L}(y^{n/2^{i+1}}+1)` divides `φ_v`, `L = ⌊log₂d⌋`, which is
exactly constancy on `μ_{2^{L+1}}`-cosets. ∎

Consequences: (i) the fold tower is *derived* (it is Galois descent, not an ansatz); (ii) the
crystal fibre (`d = 1`: `v` cell-constant ⟺ symmetric difference antipodal — part2 `thm:image`)
and the ladder are classified in one line; (iii) R385's "census exponent halves per rung" is the
correct statement **one fold per doubling of tie depth**; (iv) fibres of every *anchored* window
(ties from index 1 up) are completely classified in characteristic zero.

**Scope.** The pencil condition `e_j(T) = 0` is a single *unanchored* vanishing — shells do not
apply directly. The open content of K1 is precisely **anchor transport**: B21 (the middle index is
an iterated fold image of index 1) and B24 (mod-2 descent for every `T`) move the anchor; the
residue is the digit calculus of §3.

---

## 2. The banded category

**Definition.** For `q ∈ ℤ[ζ][z]` of *width* `ω(q) = deg q + 1` and an index `j`:
`ℱ_{q,j} := { T ⊂ μ_n, |T| = m : [z^j](q(z)·E_T(z)) = 0 }`.

- Binomial pencils: `ω = 1`. General words/lines: by A9 the rung-2 witness condition of a word `w`
  is two consecutive such conditions with `q` = a coefficient window of `ŵ` (`ω ≤ m+1`). The list
  systems (K4) and interleaved systems (K5) are the same class with more rows. **One category
  carries every open witness locus.**

**Digital theorem for the class [P].** Mod `𝔮`, `E_T ≡ (1+z)^m` coefficientwise, so
`[z^j](qE_T) ≡ [z^j](q·(1+z)^m) (mod 𝔮)` for every `T`: if that value is a `𝔮`-unit, `ℱ_{q,j} = ∅`.
(B10 is `q = 1`; the kill criterion is a Lucas partial sum of `q`'s reduction.)
*Fence: needs `q` integral (or `ℤ[ζ]`); an `𝔽_p`-coefficient line enters only through the
reduction principle C1.*

**Descent closure and the width law [P].** With the carry grading `E_T = D_U(z)·G(z²)`:
`[z^j](qE_T) = Σ_r g_r(P)·[z^{j−2r}](q·D_U)` — a banded condition one level down, of width
`ω′ = ⌊(ω−1)/2⌋ + t + 1` (`t` the carry grade). Fixed widths: `ω* ∈ {2t, 2t+1}` — **the width is
eaten down to the carry's own contribution**; at `t = 0` the attractor is the binomial (`ω = 1`),
at `t = 1` widths `{2,3}`. The renormalization contracts every line toward near-binomial pencils at
rung 2 — B18 extended from the rung to the whole line.

**Parity dichotomy [P].** On the antipodal stratum `E_T ∈ 𝔽[z²]`, so
`[z^j](qE_T) = Σ_r q_{j−2r}·g_r` — only the parity-`(j mod 2)` half of `q` acts. Hence for every
line: **either** that half vanishes — the witness locus *contains the whole antipodal stratum*, the
line is fold-structured, and equivariance (B7) quantizes its certificates — **or** the stratum is
cut by a width-`⌈ω/2⌉` condition one level down, and the count is bounded by the level-below
maximum. *Family smallness and image collapse trade off through the line's symmetry.* This replaces
the former K1(ii) as the route to general lines, and matches the measured law (the extremal lines
are the symmetric ones, with collapsed images).

---

## 3. The digit calculus is the move identity

Fix cell data: doubles `P`, singles with representatives `α_c = x^{a_c}` and sign bits
`δ_c ∈ {0,1}`; `T̂` = the all-`δ=0` gauge; flipping `δ_c` moves the point to its antipode.

**The move expansion [P, exact, characteristic-free].** Distribute
`1 + (1−2δ_c)α_c z = (1+α_c z) − 2δ_c α_c z` over the product `E_{T^δ}(z)`:

> `e_j(T^δ) = Σ_{W ⊆ supp δ} (−2)^{|W|}·(∏_{c∈W} α_c)·e_{j−|W|}(T̂ ∖ W)`.

*Mechanism (move).* `|W| = 1` is B25's move identity with `b = −a` (so `b − a = −2a`); the general
term is the multi-move. Each flip costs one factor `2 = 𝔮^h`: **the 𝔮-adic block structure of
LANDING_DIGITAL §10.1 is this identity truncated** — `|W| = 0`: the sign-blind horizon (Block 1);
`|W| ≤ 1`: Block 2 (mod 4); `|W| ≤ 2`: Block 3 (mod 8); etc. Subsumes and mechanizes the earlier
generating-function derivation of Block 2 (`e_j(T^δ) ≡ e_j(T̂) − 2Σ_c δ_c Φ_C(α_c) mod 4` with
`Φ_C(X) = Σ_{s<j} Ē_s X^{j−s}`), which stands but is no longer the primitive statement.

**The generator formula [P] — three equal forms mod 2.**

> `Φ_C(α) = α·e_{j−1}(T̂∖α) = α·Σ_{l≥0} q_{J−l}·e_{2l}(U∖α) = Σ_{s≥j} Ē_s·α^{j−s}`

1. *Move form* — immediate from the expansion (`|W| = 1` term).
2. *Product form* — write `Ē = (1+αz)·F` (remove the single's own factor); then
   `Ē_s = F_s + αF_{s−1}` and `Σ_{s<j}Ē_sα^{j−s}` telescopes (char 2) to `α·F_{j−1}`, and
   `F_{j−1} = [z^{2J}](D̄_{U∖α}(z)·Q₂(z²)) = Σ_l q_{J−l}e_{2l}(U∖α)`. Two lines. (Char-0 version:
   `Σ_{s<j}E_s(−α)^{j−s} = −α·F_{j−1}` — the same telescoping with signs.)
3. *Dual/tail form* — `(1+αz) | Ē` makes the full Laurent sum `Σ_{all s}Ē_sα^{j−s} = α^jĒ(α^{−1})`
   vanish mod 2, so head = tail.

Gauge-independence mod 2: changing another representative changes `e_{j−1}(T̂∖α)` by move terms,
all `≡ 0 mod 2`. Verified additionally by direct expansion at `(t,J) = (1,·), (2,1), (2,2)` (the
original route, before the mechanism was found).

**Block 2 is the descent, uniformly in `t` [P].** At `t = 1`: `T̂∖α =` (other single) + doubles, so
`e_{j−1}(T̂∖α) ≡ q_J = e_J(P̄) mod 2` — `Φ_C(α) = q_J·α`. Total sign-degeneracy ⟺ the descent
condition: **B17 is the rank-0 case of one formula**, as an identity (supersedes the earlier
on-locus derivation of `t=1` sign-freeness).

---

## 4. The universal kernel is the antipodal symmetry

**Theorem [P].** For odd `j`, on the horizon (`Ē_j ≡ 0`), the all-ones sign vector is in the kernel
of the Block-2 system; hence **rank ≤ 2t − 1 always**.

*Proof (symmetry + move).* The balance identity `Σ_{a∈T̂} a·e_{j−1}(T̂∖a) = j·e_j(T̂)` splits into
doubles and singles. A double's two terms are `x·e_{j−1}(T̂∖x) + (−x)·e_{j−1}(T̂∖(−x))`: mod 2 the
two deleted multisets are congruent (`x^{a} ≡ x^{a+h}` in `𝔽₂[x]/(x^h+1)`), so the pair cancels.
Hence `Σ_{c∈U} Φ_C(α_c) = Σ_{c∈U} α_c e_{j−1}(T̂∖α_c) ≡ j·e_j(T̂) ≡ Ē_j ≡ 0`. ∎

*Meaning.* The all-flip is the global involution `T ↦ −T`, and `e_j(−T) = (−1)^j e_j(T)`: the
family is `−1`-symmetric, and the universal kernel element is that symmetry's shadow in sign space
(equivalently: the `±T` double count).

> **The kernel principle (what K1 must prove): every kernel vector is a symmetry.** Universal
> element = global `−1`; deeper elements = local fold structures (deep pairings, §6–7). Each
> deficiency re-embeds the configuration one stratum deeper — the telescoping is then bookkeeping.

---

## 5. Weighted PTE, and the classical names

A kernel support `B ⊆ U` means `Σ_{r≥1} Ē_{j−r}(C)·p_r(B) ≡ 0 (mod 2)` — Prouhet–Tarry–Escott in
characteristic 2, weighted by the horizon data. Names worth keeping:

- A depth-`d` tie is a **PTE pair** of degree `d` in `μ_n`; equivalently a ternary codeword of the
  **BCH-type code** with zero set `{ζ,…,ζ^d}`, *in characteristic zero* (the BCH/Vandermonde bound
  holds over `ℤ[ζ]`: weight ≥ d+1). Shell rigidity (§1) is the complete classification of these.
- The known PTE solutions are **Prouhet's**, built on the Thue–Morse parity along the binary tree —
  which *is* the fold tower. The kernel principle is **Prouhet rigidity on 2-power domains**.
- K1 (char 0/2) and K3 (mod `p`) are the same object at two places: a ternary vector with a
  prescribed spectral null — a null *band* (K1) vs a null *in `𝔭`* (K3).

---

## 6. The ultrametric toolkit

Work in `A = 𝔽₂[x]/(x^h+1) = 𝔽₂[u]/(u^h)`, `u = x+1`. Addresses are cell indices mod `h`.

1. **Never-vanishing [P].** `p₁(B) = Σ_{a∈B} x^a ≠ 0` for `∅ ≠ B` (distinct monomials are
   independent). Kernels arise only from **annihilator depth** (`xy = 0 ⟺ ord x + ord y ≥ h`),
   never from cancellation.
2. **Lucas order formula [P].** `ord_u p₁(B) = min{ i : #\{a ∈ B : bits(i) ⊆ bits(a)\}` odd `}`.
   Units for `|B|` odd; `lowbit(a−b)` for a pair — **valuations are tree distances** (the lowbit
   law B3, internalized to `A`).
3. **Odd-twist invariance [P].** For odd `r`, `p_r(B) = p₁(rB)` and multiplication by an odd unit
   preserves every `v₂(a−b)`: all odd power sums live in one ultrametric geometry. Even `r` are
   Frobenius squares: `p_{2r} = p_r²`.

---

## 7. `t = 2`: the first unforced case

Generators `α_i·W_i`, `W_i = q_J + q_{J−1}(σ₂ + α_iσ₁ + α_i²)` (product form with
`e₂(U∖α_i) = σ₂ + α_iσ₁ + α_i²`). Kernel condition for `B ⊆ {1..4}`, after char-2 collection:

`(q_J + q_{J−1}σ₂)·p₁(B) + q_{J−1}σ₁·p₁(B)² + q_{J−1}·p₁(3B) = 0`,  horizon `σ₁q_J + σ₃q_{J−1} = 0`.

**Leading case `q_{J−1} = 0` [P].** Horizon forces `ord q_J ≥ h − ord σ₁`; kernel condition
`q_J·p₁(B) = 0` ⟺ `ord p₁(B) ≥ h − ord q_J` ⟺ (Lucas order formula) `B` even and **pairing to
2-adic depth `≥ h − ord q_J`** — exactly local fold symmetries at the depth the horizon itself
certifies. Includes the universal element (`B` = all four: `p₁(B) = σ₁`, condition = the horizon).
**No exotic kernels.**

**Open subcase `q_{J−1} ≠ 0`.** Same calculus (`p₁(3B)` has the same tree geometry by odd-twist;
`W_i − W_{i′}` carries the factor `(α_i+α_{i′})`, ord = tree distance); the case analysis is longer
but mechanical. Nothing in it suggests a non-symmetry kernel; unfinished.

**General `t` route.** Peel the deepest address pair: the dependency's lowest-order digit must
cancel (Newton polygon over `A`), which by the order formula pairs the two 2-adically closest
addresses; quotient and induct. Base `t = 1` proved.

---

## 8. Summation devices that pass the vacuity gate

With ranks handled, the stratum census needs the **horizon (Block-1) count**: `Ē_j ≡ 0` is `h`
𝔽₂-linear conditions on the cell multiset, so counting horizon-passing cell data is a **weight-
enumerator computation over 𝔽₂**, and MacWilliams identities are *identities* — the licensed
"archimedean summation" instrument the division of labour (Part IX) was missing. Estimates stay
banned (A15–A18); transforms do not.

---

## 9. The rigidity-free place

`p ≡ 1 (mod n)` ⟺ Frobenius `x ↦ x^p` acts trivially on `μ_n` ⟺ the mod-`p` place has **no Galois
rigidity**: the mechanism that classifies characteristic zero (§1) is structurally absent exactly
at the admissible primes. The FRI condition `n | p−1` is maximal rigidity loss. **Per-instance
certification (K3) is forced, not a concession** — a "clean for all admissible `p`" theorem cannot
come from Galois structure, only from size (the floor C4) or computation. Complements A18/SCO.BLIND.

---

## 10. Intermediate facts banked (correct, not chain items)

- **Master object.** `𝔈_T(z,y) = ∏_{c∈T}(1+zy^c) ∈ ℤ[z,y]/(y^n−1)`: `y = ζ` gives the pencil
  calculus; `(2, y−1)` the digital theorem; `y ↦ y²` the fold; `y`-coefficients = B12's count
  vectors; family condition `Φ_n(y) | [z^j]𝔈_T`. (Promoted to CHAIN B29.)
- **Rank ≤ 2t−1 bookkeeping vs K2.** The universal kernel element contributes the factor 2 that is
  the `±T` double count; K2's measured `2^{−2t}` is the kernel law's prediction with generic rank
  `2t−1` per `±`-orbit.
- **Near self-duality at rate ½.** `e_r(T) = ±h_r(S)`, `|T| = h−2`, `|S| = h+2`: the instance is a
  near-fixed-point of complementation as well as of the fold; `E = Q/2` (C11) is its parameter
  shadow. Organizing only.
- **C4's equality case** is the perfect-ternary-sequence regime; Turyn-type self-conjugacy
  arguments apply cleanly at 2-power periods and may sharpen the floor by borrowed nonexistence.
  Not needed by the chain.
- **Zeroth-digit kernel obstruction** (superseded by the move form but true): the constant digit of
  any dependency reads `|B|·Σ_{s<j}C(m,s) ≡ 0`; when the Lucas partial sum is odd, kernel supports
  must be even-sized.
- **Anchored-band lists.** Tie telescoping closes the char-0 fibre side of every anchored window;
  it does not by itself close K4 (a general word's agreement structure is not a coefficient tie).

## 11. Owed to the machine (when experiments resume)

1. Spot-check the generator formula `Φ_C(α) = α·e_{j−1}(T̂∖α)` mod 2 at random `(n, m, j, C, δ)`.
2. `t = 2`, `q_{J−1} ≠ 0`: enumerate kernels at `n = 16, 32` against the symmetry prediction.
3. Banded extremality: measure `max_q |ℱ_{q,j}|` at widths 2, 3 vs width 1 at `n = 16, 32`.
4. Horizon count at `n = 32` vs the MacWilliams computation.

## Fences

Everything tagged [P] above is a hand derivation whose mechanism is named; none of it has machine
verification yet except where inherited (B10's `n ≤ 32` runs, the `(t,J)`-point checks of the
product form done symbolically). The kernel principle beyond `t = 2`-leading is a conjecture with a
proved base, not a theorem. Nothing here touches the archimedean census totals; the budget (C7) is
unchanged. **The prize is not proved.**
