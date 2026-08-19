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
| G0 | **the hinge from the domain-free layer**: RS is MDS, so the syndrome length is uniform — `a(S) = \|S\| - κ` for every `\|S\| ≥ κ`; the per-set stratification of the domain-free layer becomes a function of the radius alone (the *rung*) | Vandermonde | new (interface) |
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
| H2 | for binomial lines the certificate map is **equivariant of weight `w`**: `\cert(ζS) = ζ^w\cert(S)`; hence image `∖\{0\}` is an exact union of `μ_{n/g}`-cosets, `g = \gcd(w, n)` — **field-free** | part-1 functoriality + eigenwords (monomials scale under rotation) | R364-B; mechanism now inherited |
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
| I5 | **large primes are generic (proved partial bridge for K5)**: a nonzero ternary relation `D` has `0 ≠ \|N(D)\| ≤ n^{n/2}`, so `𝔭 \mid D` forces `p ≤ n^{n/2}`; hence `(𝔽_p, μ_n)` is ternary-generic for every `p > n^{n/2}` | norm of an algebraic integer | new (INSIGHT 20 as a theorem) |

*Carries*: INSIGHT 4 (the domain is the unique one whose relations are all antipodal); O1 in
char `0`; the failure mode at odd primes as a *theorem*, not an anomaly.
*Non-vacuity*: I4 is the witness that the hypothesis does work; the `n = 12, 20, 24` species of
the experiments are its instances.

## 4. Chain J — the ternary counting forms (subset sums of a two-power domain)

| # | statement | mechanism | source |
|---|---|---|---|
| J1 | unique pair-free-core decomposition `A = F ⊔ (\text{pairs})`, `Σ A = Σ F` | pairing | R365-A |
| J2 | **image**: over ternary-generic `K`, **distinct cores give distinct sums** (no parity clause: the difference indicator is ternary and pair-free on each side); hence `\#\{Σ_A : A ⊂ μ_m, \|A\| = r\} = \sum_{s ≡ r (2)} \binom{m/2}{s} 2^s = \dfrac{3^{m/2} + (-1)^r}{2}` | I1 applied to the difference | R365-A |
| J3 | **fibres**: `\#\{A : \|A\| = r,\ Σ A = Σ F\} = \binom{m/2 - \|F\|}{(r-\|F\|)/2}`, decreasing in `\|F\|`; the maximum sits at `\|F\| ∈ \{0,1\}` — **[ABF26] Cor. C.6/C.7's construction is exactly the largest fibre** | count pairs around a core | R367-F |
| J4 | *(remark)* total `= \binom{m}{r}`; average fibre `≈ (4/3)^{m/2}\!/\sqrt{\pi m/2}` — four states per pair in the family, three in the image | `\{∅,+,-,\text{both}\} \mapsto \{0,+,-,0\}` | R365-B |
| J5 | **equidistribution of equivariant fibres**: any `μ_n`-equivariant map of weight `w` with `\gcd(w,n) = 1` on the `r`-subsets has all fibres over `μ_n` of equal size; in particular the product map `S \mapsto \prod S` (weight `r`, `\gcd(r,n)=1`) has every fibre exactly `\binom nr / n` — **field-free** | rotation permutes fibres transitively | new (closes O1's count in two lines) |

*Carries*: the ternary cube; the kissing pair as the kernel of the image; the literature's
construction proven optimal among fibres.
*Non-vacuity*: J2/J3 verified exhaustively at eleven orders in the corpus (7 exact, 4 failures
exactly at I4's criterion) — cite as computations, prove as theorems.

## 5. Chain K — the ladder on the code

| # | statement | mechanism | source |
|---|---|---|---|
| K1 | **realization**: for the binomial line `(x^{s_0}, x^{s_0-j})`, `1 ≤ j ≤ a`: `S` is a witness at `γ` **iff** `e_i(S) = 0` for `i ≤ a, i ≠ j` and `γ = (-1)^j e_j(S)`; `R_S(x^{s_0-j}) ≠ 0` for *every* `S`, so the rank-`0` stratum is empty and (Part-1 collapse) `pg = ca = mca` censuses coincide on these lines | interpolant coefficients (G3) | R361-A |
| K2 | **availability dichotomy, all rates**: `κ` a two-power, `a < κ` ⟹ `v_2(s_0) = v_2(a)`; cell-closed witnesses at rung `a` exist iff `a` is a power of two, and the list-side condition (one more vanishing) is met at no rung | `2`-adic valuation | R366-C |
| K3 | **the ladder, two tiers**: *(i, rung `1`, exact)* the family of the line `(x^{s_0}, x^{s_0-1})` is *all* `s_0`-sets and `γ = -e_1(S)`, so over ternary-generic `K` its bad-challenge set has size **exactly** `\dfrac{3^{n/2} + (-1)^{s_0}}{2}` — a full `ε_{\rm mca}`-census of one explicit line, not a stratum bound; *(ii, rung `a = 2^h ≥ 2`)* the cell-closed stratum maps by `γ = ±e_1(\bar S)` onto subset sums of `μ_{n/2^h}`, `\|\bar S\| = s_0/2^h`, giving `\;\#\text{bad }γ ≥ \dfrac{3^{\,n/2^{h+1}} + (-1)^{s_0/2^h}}{2}` (exact on the stratum) — **closed forms at every power-of-two rung, every rate** | G4 + H2 + J2 | R366-D, tier (i) sharpened here |
| K3′ | **list side in closed form**: for the word `x^{s_0}`, `\deg(x^{s_0} - c) = s_0` for every codeword `c`, so agreement is on *at most* `s_0` positions and `S \mapsto` (interpolant) is a **bijection** between the vanishing family and the list at threshold `s_0` — no injection detour; the zero-fibre has the parity form `\binom{n/2}{s_0/2}` (`s_0` even) or `∅` (`s_0` odd), the maximal fibre is J3's, and the **product-fibre word** (top-coefficient condition, `\prod T = 1`) has family exactly `\binom{n}{s_0}\big/n` by J5 — the complement size `n - s_0` is odd at rung `1` for every two-power rate, so `\gcd = 1` and `\binom{n}{n-s_0} = \binom{n}{s_0}` exactly — the [ABF26]-regime list attack in two lines (set-to-codeword distinctness there by the union-of-complements lemma) | degree count + J3/J5 | R361-A, R125/O1 |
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
| M2 | **stratification**: `\{e_j = 0\}` fibres over pair-free cores; the `\|F\| = 0` stratum is the index-`j/2` problem one level down for even `j` and is *automatic* for odd `j`; the `\|F\| = 2` stratum is the index-`(j-1)/2` problem one level down for odd `j` (over ternary-generic `K` a pair-free `2`-core has `e_1(F) ≠ 0`) and a two-term modified condition for even `j`; the general stratum is the level-down family of a core-modified word | M1 + I2 | R369-B, corrected here |
| M3 | parity corollary: `j` odd ⟹ the entire antipodal family lies in `\{e_j = 0\}` (the `\|F\| = 0` stratum is automatic) | `e_{\text{odd}}` of pairs `= 0` | R369-C |

*Carries*: INSIGHTS 15/16 as theorems — the degeneracy of each level is the next level; why no
finite symmetry census exhausts the families (the necessity argument for the recursion
viewpoint, witnessed by the corpus's 51 %-dihedral computation, cited as a computation).

## 8. Chain N — assembly

**N1 (the smooth-domain census theorem).** The theorem *computes the domain-free layer's
partial function* on the binomial stratum: for `RS_κ` over `μ_{2^k}`, any two-power `κ`, any
rung `a = 2^h < κ`, over a ternary-generic field — its **domain** is located by availability
(G4/K2), its **image** is the ladder (K3), its **fibres** are J3's binomials, its **symmetry**
is the orbit quantization (H2, field-free), and its **residual strata** are organized by the
peeling recursion (M2). Consequently the capacity profile of the binomial-line stratum is
computable in closed form at every power-of-two rung and every rate. **N1′ (capacity upper bounds — the attack side in closed
form).** Over a ternary-generic field, whenever `\;\tfrac{3^{n/2} + (-1)^{s_0}}{2} > ε^\ast|𝔽|\;`
at `s_0 = κ+1`, K3(i) is an MCA attack at radius `1 - (κ+1)/n`, hence
`\;δ^\ast_{\rm mca} ≤ 1 - (κ+2)/n\;` — the T2-shaped conclusion by the ladder alone, no
averaging; likewise K3′'s product-fibre count gives the list-side attack and
`δ^\ast_{\rm list} ≤ 1 - (κ+2)/n` when it exceeds `ε^\ast|𝔽|`. (At the length-`256`, rate-`1/2`
instance: `2^{201.87} > 2^{127}` and `2^{243.66} > 2^{127}`.) **N2 (handoff)**: locating the
crossing of the ladder against the reliability target is the instantiation.

## 9. The audit

* **Sufficient** — against the abstract's promises (checked in Chain K) and against the
  instantiation's needs: the rung-`1` and rung-`2` ladder values (K3), the dichotomy (K2), the
  list fibres (J3), the ternary-generic hypothesis to *state* the char-`p` condition (I1), and
  the two extra witness families (L, M) for the honesty section. One named gap, deliberately
  open and stated as such: **K5** (mod-`p` image bounds) — now *narrowed* by I5: primes above
  `n^{n/2}` are proved generic, so the hypothesis is genuinely open only in the cryptographic
  window `|𝔽| < 2^{256} < n^{n/2}`; H2's orbit quantization and J5's equidistribution are the
  field-free floor. With N1′, the design also supplies the attack-side capacity upper bounds
  (`δ^\ast ≤ 1 - (κ+2)/n`, both challenges) in closed form under the hypothesis — the
  T1/T2-shaped halves of the instantiation.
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

---

## 11. Improvement round (requested): one fix, two sharpenings, three additions

* **R1 (fix, applied to M2).** The stratification's low-core collapse was stated imprecisely:
  the `\|F\| = 0` stratum is the index-`j/2` problem one level down *for even `j`* and
  automatic for odd `j`; the `\|F\| = 2` stratum is the index-`(j-1)/2` problem *for odd `j`*
  (and a two-term modified condition for even `j`). The corrected parities are exactly R369's
  table; the note's earlier compression lost them.
* **R2 (sharpening, applied to J2).** Core distinctness needs no parity clause — the difference
  of two core indicators is ternary and pair-free on each side, so ternary-genericity kills it
  outright. Parity only selects which cores occur at a given size.
* **R3 (sharpening, applied to K3).** The rung-`1` ladder value is **exact for the whole
  line**, not a stratum bound: at `a = 1` there are no vanishing conditions, the family is all
  `s_0`-sets, and the census is the full subset-sum image. Consequence (N1′): the attack halves
  of *both* challenges follow from the ladder in closed form over ternary-generic fields —
  `δ^\ast ≤ 1 - (κ+2)/n` — replacing the averaging route on the MCA side.
* **R4 (addition, J5 + K3′).** *Equidistribution of equivariant fibres*: a weight-`w` map with
  `\gcd(w,n) = 1` has all fibres equal, so the product map's fibres are exactly
  `\binom nr/n` — field-free, one mechanism — and the corpus's O1 count (`2^{243.66}` at the
  instance) becomes a two-line theorem. K3′ also records that monomial words have agreement
  `≤ s_0` by a degree count, making set `\leftrightarrow` codeword a bijection at rung `1` (no
  Part-1 injection detour), and the zero-fibre parity form.
* **R5 (addition, I5).** A proved partial bridge for K5: `p > n^{n/2}` forces ternary-genericity
  (a nonzero ternary relation has nonzero norm at most `n^{n/2}`) — INSIGHT 20 as a theorem.
  The hypothesis is now open only inside the cryptographic window, and the design says so.
* **R6 (worked example, for the paper).** `n = 8`, `κ = 4`, `s_0 = 5`, rung `1`: family
  `\binom 85 = 56` sets, image `(3^4 - 1)/2 = 40` bad challenges, orbit size `8`
  (`g = \gcd(1,8) = 1`), fibres `\binom{4-\|F\|}{(5-\|F\|)/2}` with maximum `\binom 42 = 6`
  at `\|F\| = 1` — every number checkable by hand; designate as the running example.

Re-verified and standing: K1's realization (with the empty rank-`0` stratum hook to Part 1),
K2's all-rates valuation argument (`a < κ`, `κ` a two-power ⟹ `v_2(s_0) = v_2(a)`), H2's
field-free equivariance, L2's pole computation, M1's identity, and the parity sign in K3
(consistent with R371-G).

## Fences (§11)

R3's exactness claim is for the stated line and threshold-`s_0` census over ternary-generic
fields; radii below (larger sets) add witnesses monotonically, as in Part 1. R4's product-fibre
*list* statement still cites R125's union-of-complements lemma for set-to-codeword
distinctness at the product word (degree `> s_0` there); only the additive families get the
bijection for free. I5's bound `n^{n/2}` is crude and deliberately so — its role is to
localize the open hypothesis to the window, not to cover it. The general-`m` exactness
criterion for J2 (beyond two-power) is deliberately not claimed: two-power is proved (I2),
odd-prime failure is proved (I4), and the boundary in between is a computation, not a theorem.
**The prize is not proved.**

---

## 12. Joint round (parts 1 + 2 considered together)

Applied to the LaTeX and to these notes in one pass:

* **J1 (interface, new G0).** The hinge was implicit: Part 1's syndrome length is per-set,
  `a(S)`; the smooth-domain layer silently used a uniform rung. Now stated where it belongs —
  **RS is MDS, so `a(S) = \|S\| - κ` uniformly** — one Vandermonde line, added as G0 here and
  as a sentence in the paper's closing paragraph.
* **J2 (mechanism inheritance).** H2's equivariance is no longer proved from scratch: the paper
  gains two domain-free lemmas — the extended reparametrization lemma (now including
  `\cert_{uf_1,f_2} = u\,\cert`) and a **functoriality lemma** (code automorphisms transport
  witnesses and certificates) — plus an **eigenwords remark**: an automorphism scaling the two
  words by `λ_1, λ_2` makes the certificate map equivariant with weight `λ_1/λ_2`. The
  smooth-domain layer then obtains H2 by observing that domain rotations are RS automorphisms
  and monomials are eigenwords. One mechanism moved to its natural level of generality.
* **J3 (exactness fix in K3′).** The product-fibre family count is exactly
  `\binom{n}{s_0}/n` (not "`\binom{n}{s_0-1}/n`-scale"): the complement size `n - s_0` is odd
  at rung `1` for every two-power rate, so J5 applies with `\gcd = 1`, and
  `\binom{n}{n-s_0} = \binom{n}{s_0}` by symmetry.
* **J4 (honesty hedge, abstract + closing paragraph).** "Closed form" over finite fields is
  conditional: both places now read "exactly in characteristic zero, and over finite fields
  outside an explicit set of primes" (I2 + I5), so the abstract no longer overpromises for bad
  primes.
* **J5 (unification, N1 rephrased).** The smooth-domain census theorem is now stated as the
  *computation of the domain-free layer's partial function* on the binomial stratum — domain,
  image, fibres, symmetry, residual strata — so the two layers end on the same object.
* **J6 (wording).** The census theorem's item (3) had an ambiguous "which in turn bounds";
  now explicit about direction (the rank-`0` census bounds the joint list from above).

Checked and left alone: threshold/radius notation is coherent across layers (`s_δ` vs the
uniform rung); the census theorem's `δ < δ_{\min}` hypothesis covers every rung (`a ≥ 1` ⟹
`δ ≤ δ_{\min} - 2/n`); Part 1's families remark scopes the spaces/curves extensions and the
smooth-domain layer deliberately does not treat them; the regime remark's long-code honesty
(from the all-rates round) is consistent with K2's `a < κ` scope.

## Fences (§12)

The eigenwords remark in the paper states the mechanism without the smooth-domain constants
(weights, gcds) — those remain here in H2/H3 and enter the paper with the smooth-domain
sections. J3's exactness uses `\gcd(n - s_0, n) = 1`, which at rung `1` follows from `n, κ`
even; at other rungs the product-map weight need not be coprime to `n` and no such claim is
made. **The prize is not proved.**

---

## 13. Writing round (the sections are drafted): three corrections found by writing

Drafted as `paper-decoding-capacity/part2/part2.tex` (sections 10--16, compiles into the paper,
19 pp total). Writing forced three corrections to this note's claims:

* **W1 (the ternary count needs its feasibility caps).** A core of size `ℓ` occurs in an
  `r`-set only when `ℓ ≤ r` **and** `ℓ ≤ n − r` (the completing pairs must avoid the core), so
  the image count is the *truncated* sum `Σ_{ℓ ≡ r (2), ℓ ≤ min(r, n−r)} C(n/2, ℓ) 2^ℓ`; it
  simplifies to `(3^{n/2} + (−1)^r)/2` exactly when `|r − n/2| ≤ 1` — which holds at **rate
  `1/2` at every rung** (`r = M/2 + 1` in the quotient) but at no other challenge rate. K3/J2's
  tidy form was rate-`1/2`-specific; the paper states the truncated form with the rate-`1/2`
  simplification as a corollary.
* **W2 (the product word gets the bijection for free).** On the domain, `t^n = 1`, so for
  `w = x^{n−1} + x^{κ}`: `t(w − c)(t) = 1 + t^s − t c(t)` has degree `s` — agreement is on at
  most `s` positions and sets biject with codewords by the same degree count as the monomial
  case. R125's union-of-complements lemma is not needed, and the list count `C(n,s)/n` is
  **exact and field-free** — so the list-side capacity upper bound (T1-shaped,
  `δ*_list ≤ 1 − (κ+2)/n`) is **unconditional**, while the MCA-side one carries
  ternary-genericity. The asymmetry matches the campaign ledger (T1 unconditional, T2
  conditional).
* **W3 (the realization proof is one subtraction).** `x^s mod V_S = x^s − V_S(x)`, so K1's
  system is read off a single line — no hook/Schur coefficients needed anywhere; the
  `h`-coefficient lemma (Lagrange/partial fractions) is used only for the product word's
  family condition via the complement identity.

Also placed in the tex: the carry remark (G2) as a formal remark; the one-level-apart remark
(K4) as the smooth-domain form of the census theorem's fibre/image relation; L and M merged
into one section ("two further families") with the honest closing sentence that their images
have no ternary closed form and are the instantiation's objects to price. **The prize is not
proved.**

---

## 14. Simplification round (per the user): one-sided capacity, all rates, the tight bracket

Applied to the paper in one pass:

* **One-sided capacity (new Corollary `onerung`, §3).** Safety propagates from a single radius
  by the machine-checked monotonicity, so the capacity's *verification* never involves larger
  radii; [ABF26]'s two-sided "resolution" is demoted to a remark — our attack theorems supply
  the failure that pins the exact value, but no result depends on the two-sided reading. The
  paper's spine is now: definitions → certificate map → one rung → the ladder → the census
  composition → the capacity theorems.
* **All rates, unconditionally (new Corollary `allratesattack`, §18).** The product word and
  its quotient line give `δ^*_{list}, δ^*_{mca} ≤ 1 - (κ+2)/n` at every two-power rate of the
  menu, for every prime in the regime — no genericity anywhere on the attack side.
* **The bracket section (new §19.5 "All rates: the dyadic brackets").** The truncated ladder at
  `κ = 128`:

  | rate (n) | a=1 | 2 | 4 | 8 | 16 | 32 | bracket |
  |---|---|---|---|---|---|---|---|
  | 1/2 (256) | 201.9 | 100.4 | 49.7 | 24.4 | 11.7 | 5.3 | **(1, 2] — tight** |
  | 1/4 (512) | 381.1 | 189.5 | 94.0 | 46.4 | 22.8 | 11.1 | (2, 4] |
  | 1/8 (1024) | 541.4 | 270.2 | 134.8 | 67.3 | 33.8 | 17.1 | (4, 8] |
  | 1/16 (2048) | 683.7 | 341.9 | 171.2 | 86.1 | 43.7 | 22.6 | (4, 8] |

  **The rate-`1/2` instance is the unique one of the menu whose dyadic bracket is tight** —
  its crossing falls between adjacent integers, so the scheduled ladder alone pins the
  dyadic-stratum capacity exactly; lower rates leave non-dyadic in-gap rungs (rung 3, rungs
  5–7) governed by the residual strata — empty-or-small in char 0 where the classification
  resolves them, otherwise the named combinatorial question.
* **Abstract updated** accordingly (one-sided propagation; brackets at every rate; rate 1/2
  tight).

The user's reading of the rate menu — "1/2, 1/4, … show how many cells a fold is merging" —
enters as the band fraction `2^{-t}` with the availability arithmetic unchanged; the
per-rate structural difference is *where the crossing falls relative to the dyadic rungs*,
and the challenge's canonical rate is exactly the one where the domain answers with no
further input. **The prize is not proved.**
