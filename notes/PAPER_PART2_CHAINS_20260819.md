# Part 2 proof chains — the smooth-domain layer: elegant, elementary, sufficient, necessary, non-vacuous
**2026-08-19.** Design note for the paper's smooth-domain sections (working name *part2*; the
paper itself never says "Part"). Continues `notes/PAPER_PART1_CHAINS_20260819.md` (chains A–F);
these are chains **G–N**. Register note: this is a campaign-internal design document — the lively
names are working labels, and every one of them already has its conventional translation fixed
(§5/§7 of `PAPER_TITLES_20260819.md`). Rule inherited: one mechanism per lemma; theorems only —
everything measured-but-unproved is excluded from the paper and listed at the end as the honest
boundary.

**Setting.** `K` a field, `char K ≠ 2`, containing a primitive `n`-th root of unity, `n = 2^k`;
domain `L = μ_n`; code `RS_κ = {p(x) : deg p < κ}` evaluated on `L`, rate `ρ = κ/n` arbitrary
(all challenge rates at once — `κ` any power of two with `a < κ` where used); threshold `s_0`,
syndrome length `a = s_0 − κ`.

---

## 0. The one new definition that carries the char-`p` insight

> **Definition (ternary-generic).** The pair `(K, μ_n)` is *ternary-generic* if every vanishing
> `\{-1,0,1\}`-combination of `μ_n` is antipodally symmetric: `\sum_t c_t t = 0` with
> `c_t ∈ \{-1,0,1\}` forces `c_t = c_{-t}` for all `t`.

This names the campaign's "clean prime" as a *hypothesis*: char-`0` fields are ternary-generic
for two-power `n` (proved, chain I), finite fields are ternary-generic outside an explicit bad
set (stated, not proved — the paper's named bridge, K5), and every exact image count below is
conditional on it while every family count is field-free. INSIGHT 20 ("one vector, one prime")
becomes a remark under this definition.

## 1. Chain G — the domain and its filtration

| # | statement | mechanism | source |
|---|---|---|---|
| G1 | the subgroup tower `μ_1 ⊂ μ_2 ⊂ ⋯ ⊂ μ_n`; cells at height `h` = cosets of `μ_{2^h}`; squaring is `2`-to-`1` with fibres the antipodal pairs | group theory | — |
| G2 | *(remark)* no equivariant orientation of the pairs exists: `1 → \{\pm1\} → μ_{2^k} → μ_{2^{k-1}} → 1` is nonsplit; the obstruction cocycle of any set-section is the carry | element orders | R371-B |
| G3 | syndromes of monomial words are symmetric functions: coefficients of `x^{s_0+r} \bmod V_S` in degrees `≥ κ` are (signed) `h`'s and hooks of `S`; and `h_r(S) = (-1)^r e_r(S^c)` for `0 < r < n` (from `V_S V_{S^c} = x^n - 1`) | generating functions | R364-A, R320 |
| G4 | **availability**: `S` a union of height-`h` cells ⟺ `V_S(x) = Q(x^{2^h})` ⟹ `e_i(S) = 0` for `2^h ∤ i` and `e_{2^h i}(S) = e_i(\bar S)` for the quotient set `\bar S ⊂ μ_{n/2^h}` | substitution | R360-B, R366-A |

*Carries*: rung = height of cell-closure; the antipodes are not an ordered pair.
*Non-vacuity*: G4 realized at `n = 8` by hand.

## 2. Chain H — equivariance and orbits

| # | statement | mechanism | source |
|---|---|---|---|
| H1 | `μ_n` acts on sets by rotation; `e_r(ζS) = ζ^r e_r(S)`; `RS_κ` is invariant under the induced substitution action | homogeneity | — |
| H2 | for binomial lines the certificate map is **equivariant of weight `w`**: `\cert(ζS) = ζ^w\cert(S)`; hence image `∖\{0\}` is an exact union of `μ_{n/g}`-cosets, `g = \gcd(w, n)` — **field-free** | character image | R364-B |
| H3 | counting form: `\#\text{bad} = ε_0 + \tfrac ng \cdot \#\text{orbits}`, `ε_0 ∈ \{0,1\}` — the image is quantized to orbit size | H2 | R364-B/C |

*Carries*: the γ-image lives upstairs in `K^×` and its spheres are torsion cosets; "grain"
retires into *orbit size* (per the locked dictionary).
*Necessity*: H2 is char-free and is the only image statement that survives without
ternary-genericity — it is the floor under K5.

## 3. Chain I — the classification (where two-power enters)

| # | statement | mechanism | source |
|---|---|---|---|
| I1 | the ternary-generic definition (above) | — | new |
| I2 | **char-`0` fields are ternary-generic for `n = 2^k`**: `1, ζ, …, ζ^{n/2-1}` are linearly independent over `ℚ` and `ζ^{n/2} = -1` | `x^{n/2}+1` irreducible | R281-A, R365-A |
| I3 | **the antipodal family**: in any `char ≠ 2` field, `T = -T ⟹ e_1(T) = 0` (pairs cancel — field-free); over ternary-generic fields the converse holds, and `\#\{T : \|T\| = m,\ e_1(T) = 0\} = \binom{n/2}{m/2}` | I2 | R366-G |
| I4 | *(necessity of two-power)* if an odd prime `q` divides `n`, the `μ_q`-cosets are non-antipodal vanishing sums and I3's converse fails | `1+ζ_q+⋯ = 0` | R361-B, R365-A table |

*Carries*: INSIGHT 4 (the domain is the unique one whose relations are all antipodal); O1 in
char `0`; the failure mode at odd primes as a *theorem*, not an anomaly.
*Non-vacuity*: I4 is the witness that the hypothesis does work; the `n = 12, 20, 24` species of
the experiments are its instances.

## 4. Chain J — the ternary counting forms (subset sums of a two-power domain)

| # | statement | mechanism | source |
|---|---|---|---|
| J1 | unique pair-free-core decomposition `A = F ⊔ (\text{pairs})`, `Σ A = Σ F` | pairing | R365-A |
| J2 | **image**: over ternary-generic `K`, distinct same-parity cores give distinct sums; hence `\#\{Σ_A : A ⊂ μ_m, \|A\| = r\} = \sum_{s ≡ r (2)} \binom{m/2}{s} 2^s = \dfrac{3^{m/2} + (-1)^r}{2}` | I1 applied to the difference | R365-A |
| J3 | **fibres**: `\#\{A : \|A\| = r,\ Σ A = Σ F\} = \binom{m/2 - \|F\|}{(r-\|F\|)/2}`, decreasing in `\|F\|`; the maximum sits at `\|F\| ∈ \{0,1\}` — **[ABF26] Cor. C.6/C.7's construction is exactly the largest fibre** | count pairs around a core | R367-F |
| J4 | *(remark)* total `= \binom{m}{r}`; average fibre `≈ (4/3)^{m/2}\!/\sqrt{\pi m/2}` — four states per pair in the family, three in the image | `\{∅,+,-,\text{both}\} \mapsto \{0,+,-,0\}` | R365-B |

*Carries*: the ternary cube; the kissing pair as the kernel of the image; the literature's
construction proven optimal among fibres.
*Non-vacuity*: J2/J3 verified exhaustively at eleven orders in the corpus (7 exact, 4 failures
exactly at I4's criterion) — cite as computations, prove as theorems.

## 5. Chain K — the ladder on the code

| # | statement | mechanism | source |
|---|---|---|---|
| K1 | **realization**: for the binomial line `(x^{s_0}, x^{s_0-j})`, `1 ≤ j ≤ a`: `S` is a witness at `γ` **iff** `e_i(S) = 0` for `i ≤ a, i ≠ j` and `γ = (-1)^j e_j(S)`; `R_S(x^{s_0-j}) ≠ 0` for *every* `S`, so the rank-`0` stratum is empty and (Part-1 collapse) `pg = ca = mca` censuses coincide on these lines | interpolant coefficients (G3) | R361-A |
| K2 | **availability dichotomy, all rates**: `κ` a two-power, `a < κ` ⟹ `v_2(s_0) = v_2(a)`; cell-closed witnesses at rung `a` exist iff `a` is a power of two, and the list-side condition (one more vanishing) is met at no rung | `2`-adic valuation | R366-C |
| K3 | **the ladder**: at rung `a = 2^h`, the cell-closed stratum maps by `γ = ±e_1(\bar S)` onto subset sums of `μ_{n/2^h}` with `\|\bar S\| = s_0/2^h`; over ternary-generic `K`: `\;\#\text{bad }γ \ \ge\ \dfrac{3^{\,n/2^{h+1}} + (-1)^{s_0/2^h}}{2}\;` (exact on the stratum), and the list sizes of the shifted words are bounded below by J3's fibres — **closed-form lower bounds for `ε_{\rm mca}` and for list sizes at every power-of-two rung, every rate** | G4 + H2 + J2/J3 | R366-D |
| K4 | **level separation**: the list-side condition at rung `a` is the MCA-side condition at rung... the binomial line's second word absorbs the deepest vanishing into `γ`; fibre vs image of one map, one level of the tree apart | K1 read twice | R365-D, R366-B |
| K5 | **the named bridge (stated, open)**: mod-`p` image bounds — ternary-genericity of `(𝔽_p, μ_n)` outside an explicit set of primes, or an averaging substitute (the O2-shaped step). Floor without it: H2's orbit quantization (field-free) | — | R143, O2 |

*Carries*: the whole MCA ladder; "the tree supports MCA at two-power rungs only, the list at
none"; the Johnson-invisibility remark (`a = 53` is not a power of two); the answers-coincide
structure.
*Sufficiency check against the abstract*: "witnesses organize along the `2`-adic filtration" =
G4/K2; "certificate map equivariant, image decomposes into orbits" = H2; "counting problems in
closed form" = J2/J3/K3. Every promise of the abstract's middle sentence is covered.

## 6. Chain L — the reflection family (the other `n` involutions)

| # | statement | mechanism | source |
|---|---|---|---|
| L1 | the Möbius stabilizer of `μ_n` is dihedral of order `2n`: one rotation-involution and `n` reflections `σ_c : t \mapsto c/t`, of which `n/2` (vertex: `c` a square) have two poles in `μ_n` and `n/2` (edge) have none | fixed-point count | R177-B |
| L2 | **middle vanishing**: `T` closed under `σ_c` with both poles ⟹ `e_{m/2}(T) = 0`; the reciprocal identity `e_i(T) = c^i e_{m-i}(T)/e_m(T)` is self-referential at `i = m/2` only, and `\prod T = -c^{m/2}` with the poles present | reciprocal polynomial | R363-A |
| L3 | family count `\tfrac n2\binom{(n-2)/2}{(m-2)/2}` before overlaps; overlaps are rotations, so inclusion–exclusion is indexed by the tree's own levels | orbit count | R363-B, R366-F |

*Carries*: R177-B's `1+n` involutions — the campaign spent one; the other `n` are a second
witness family, with only the vertex half forcing.
*Fence*: the γ-image of this family has **no** closed form (its collisions are multiplicative,
one level down) — the family count is the theorem; the image is Part-3/computational territory.

## 7. Chain M — the peeling recursion (self-similarity)

| # | statement | mechanism | source |
|---|---|---|---|
| M1 | **peeling identity**: `T = F ⊔ \bigsqcup\{x_b, -x_b\}`, `X = \{x_b^2\} ⊂ μ_{n/2}` ⟹ `\;e_j(T) = \sum_i (-1)^i e_i(X)\, e_{j-2i}(F)` | `(1+xz)(1-xz) = 1-x^2z^2` | R369-A |
| M2 | **stratification**: `\{e_j = 0\}` fibres over pair-free cores; the `\|F\| ∈ \{0, 2\}` strata are the *same index* problem one level down (over ternary-generic `K`, a pair-free `2`-core has `e_1(F) ≠ 0`), and the general stratum is the level-down family of a core-modified word | M1 + I2 | R369-B |
| M3 | parity corollary: `j` odd ⟹ the entire antipodal family lies in `\{e_j = 0\}` (the `\|F\| = 0` stratum is automatic) | `e_{\text{odd}}` of pairs `= 0` | R369-C |

*Carries*: INSIGHTS 15/16 as theorems — the degeneracy of each level is the next level; why no
finite symmetry census exhausts the families (the necessity argument for the recursion
viewpoint, witnessed by the corpus's 51 %-dihedral computation, cited as a computation).

## 8. Chain N — assembly

**N1 (the smooth-domain census theorem).** For `RS_κ` over `μ_{2^k}`, any two-power `κ`, any
rung `a = 2^h < κ`, over a ternary-generic field: the cell-closed stratum's family, image, and
fibres are the closed forms of K3/J3; the image is quantized to `μ_{n/g}`-orbits (H2,
field-free); every vanishing family stratifies by the peeling recursion (M2); and consequently
the capacity profile of the binomial-line stratum is computable in closed form at every
power-of-two rung and every rate. **N2 (handoff)**: evaluating the ladder against the
reliability target is the instantiation.

## 9. The audit

* **Sufficient** — against the abstract's promises (checked in Chain K) and against the
  instantiation's needs: the rung-`1` and rung-`2` ladder values (K3), the dichotomy (K2), the
  list fibres (J3), the ternary-generic hypothesis to *state* the char-`p` condition (I1), and
  the two extra witness families (L, M) for the honesty section. One named gap, deliberately
  open and stated as such: **K5** (mod-`p` image bounds) — without it the instantiation's
  attack-side numbers carry the ternary-generic hypothesis, with H2's orbit floor as the
  unconditional statement.
* **Necessary** — G is used by everything; I by J by K (the spine); H is the only field-free
  image statement (K5's floor); L and M are not needed by the ladder but are the carriers of
  the involution and self-similarity insights, and the instantiation's honesty section needs
  both (the families the closed forms do *not* cover). No removable item; L/M's necessity is
  declared as insight-carrying plus Part-3 consumption.
* **Non-vacuous** — every closed form has been checked exhaustively at small orders in the
  corpus (to be cited as computations): J2/J3 at eleven orders with the four failures exactly
  at I4's criterion; K3's ladder at `n ≤ 32`; L3's count exact at `n = 16, 32`; M2's strata
  summing to the measured families at `n = 16`. I4 itself is the non-vacuity of the
  hypothesis. The literature anchor: J3 *recovers* [ABF26] Cor.~C.6/C.7 and proves it optimal
  among fibres — the new layer reproduces the known construction as its extremal case.

## 10. What is deliberately excluded from the paper

The measured-only facts stay out (or enter the instantiation as clearly-labelled
computations): the maximum over all binomial lines tracking the antipodal enumerator
(`[-0.49, +0.61]` bits at six orders), the reflection family's γ-image, the sporadic excess
growth, and everything on the safety (universal) side. The `ℤ[ζ_n]` lattice layer ((H)/287-B,
theta bounds) is a different mathematical stratum and is not part of this paper.

## Fences

Chains G–J and L–M are proved in the corpus at the stated generality (two-power `n`,
`char ≠ 2`, ternary-generic where flagged); K1–K4 are proved (K1 verified against brute force
`10/10` in R361); K5 is open and is the design's honest boundary — the paper states it as a
hypothesis-plus-remark, never silently. The parity sign in K3 corrects R366-D's rung-`1` entry
per R371-G. Writing order: G → I → J → H → K → L → M → N (I before H so the hypothesis exists
before the first conditional theorem). **The prize is not proved.**
