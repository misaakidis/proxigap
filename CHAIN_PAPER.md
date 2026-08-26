# CHAIN_PAPER — the proof chain, final form

**2026-08-23.** The chain as it should be written: every statement in its correct form, in
logical order, each with its mechanism named. This document carries **no history** — no
supersessions, no retractions, no dead ends, no revision log. It is the spine the paper is
written from.

`CHAIN.md` remains the ledger of record (per-item provenance, the corrections that produced
these forms, the measurement log); `THE_BEAUTIFUL_CHAIN.md` is the ten-line distillation. A
concordance to both is at the end.

**Status.** `[P]` proved · `[P₀]` proved in characteristic zero · `[M]` machine-verified
exhaustively · `[O]` open · `[D]` definition. Parts I–V are **instance-free**: no field, no
prime, no length, no census constant. Every number appears in Part VI, once.

**Method — two rules, both load-bearing.**

- **Mechanism first.** Every identity below is an instance of a **move** (the subtraction lemma
  in configuration space), a **symmetry**, or a **valuation**. A manipulation that names no
  mechanism is not a finished proof.
- **Two places.** Route sums, averages, residues and products to the **complex place**, where
  sums of roots of unity vanish about the origin and only structure survives at the horizon;
  route rigidity, ties and classification to the **`𝔮`-adic place**, where the tree is a strong
  antichain and vanishing forces co-branch ties. *Never sum where the metric is an antichain;
  never classify where the metric cancels.*

---

## Part 0 — Parameters and objects

```
n = 2^k                   the domain μ_n ⊂ 𝔽^×, smooth
κ = ρn = n/2^τ            the code dimension; ρ the rate, τ its exponent
a                         the RUNG;   s = κ + a   the agreement threshold
m = n − s                 the error-support size          δ = m/n   the radius
h = n/2                   the number of cells (antipodal pairs)
Q = log₂|𝔽|, E = −log₂ε*, A = Q − E                      the allowance, in bits
t                         the carry grade |U|/2 (Part IV)
R = ℤ[ζ_n];  𝔮 | 2;  𝔭 | p;  u = x + 1;  ε = u^{h/2};  H(·) binary entropy
```

A **line** is a pair `(f₁, f₂)`, read as `{f₁ + γf₂ : γ ∈ 𝔽}`. A **witness** is a set `S`,
`|S| = s`, on which some member agrees with a codeword while the pair does not. `T = μ_n ∖ S` is
the **error support**, `|T| = m`; `V_X(x) = ∏_{t∈X}(x − t)`; `e_j`, `h_j` are the elementary and
complete symmetric functions; `E_T(z) = ∏_{c∈T}(1 + x^c z)`. Parity hypothesis where used: `m`
even.

---

## Part I — The reduction

*Any `𝔽`-linear code; items 8–9 specialize to Reed–Solomon. No domain structure, no arithmetic.
This part turns both grand challenges into one counting problem and already fixes the answer
point.*

**1 · The grid** `[P]` Distances are multiples of `1/n`, and every clause depends on `δ` only
through `s = ⌈(1−δ)n⌉`; so `ε_pg, ε_ca, ε_mca, |Λ|` are right-continuous step functions of `δ`.
— *Mechanism: integrality of Hamming distance.*

**2 · Capacity is an integer** `[D,P]` `δ*_x(𝒞, ε*) := max{δ ∈ {0, 1/n, …, 1} : ε_x(𝒞, δ) ≤ ε*}`.
The challenge asks for an integer `s`, equivalently a rung `a`.

**3 · One-sidedness** `[P]` `ε_mca` and `|Λ|` are nondecreasing in `δ`: the safety half is a
statement about **one** grid point and propagates downward; the attack half about one grid point
and propagates upward. A resolution is two adjacent entries of one monotone vector.

**4 · Existence** `[P]` `ε_mca(𝒞, 0) = 1/|𝔽|` exactly; the capacities exist iff `A ≥ 0`. This
discharges the literature's proviso "`|𝔽|` sufficiently large".

**5 · Span** `[P]` For `|S| ≥ s`: the whole line agrees with `𝒞` on `S` ⟺ the *pair* does.
Correlated agreement is a property of the pair, not of the parametrization.

**6 · Subtraction — the only lemma** `[P]` If two distinct members of a line agree with `𝒞` on
one set `S`, the pair agrees on `S`. — *Every later reduction is an instance: one witness
certifies one challenge; one window determines one codeword; two configurations a move apart
force a lower-degree vanishing.*

**7 · The certificate map** `[P]` Hence `cert : Wit_s(f₁,f₂) → 𝔽` is a partial **function** and
`Bad_s = im(cert)`. **MCA is an image count.**

**8 · Syndrome and rung** `[D,P]` `R_S : 𝔽^n → 𝔽^S/𝒞|_S`; `f` agrees on `S` ⟺ `R_S(f) = 0`; the
member at `γ` agrees ⟺ `R_S(f₁) + γR_S(f₂) = 0`. For Reed–Solomon the syndrome length is uniform,
`= |S| − κ = a`: **the rung is the codimension.**

**9 · The locator dictionary** `[P]` For `𝒞 = RS[𝔽, 𝒟, κ]` with `Z_𝒟 = V_S·V_T`:
> `R_S(f)` = the top `a` coefficients (degrees `n−1, …, n−a`) of `V_T(x)·f̂(x) mod Z_𝒟(x)`.

*Proof.* `f` agrees on `S` with `c`, `deg c < κ` ⟺ `V_S | (f̂ − c)` ⟺ `V_T f̂ ≡ V_T c (mod Z_𝒟)`
with `deg(V_T c) < n − a`; conversely `V_T f̂ ≡ P`, `deg P < n − a`, gives `V_T | P` and
`c = P/V_T` of degree `< κ`. ∎ — *Certification is one convolution of the word with its error
locator; on a smooth domain the convolution is cyclic (`Z_𝒟 = x^n − 1`).*

**10 · Rank stratification** `[P]` At each `S` the syndrome matrix `W_S = (R_Sf₁, R_Sf₂)` has
rank 0 (the pair agrees — every `γ` certified), rank 1 (exactly one `γ`), or rank 2 (none);
whence `ε_pg ≤ ε_ca ≤ ε_mca`.

**11 · The geometry of the rung** `[P]` The certified set at `S` solves one affine equation valued
in `𝔽^a`: **a line always meets a hyperplane (`a = 1`) and generically misses a codimension-2
subspace (`a = 2`).**

**12 · The answer point, first derivation** `[P]` Hence at rung 1 every set of size `s` with
`R_S(f₂) ≠ 0` fires, and safety is conceivable only from rung 2:
> `δ* = 1 − ρ − a/n` with `a ≥ 2` — **domain-free.**

*(The witness geometry is domain-free; realizing rung 1 as an attack — turning firing witnesses
into distinct bad challenges — is item 48, which uses the domain.)*

**13 · Collapse** `[P]` If `C(n,s) < |𝔽|` then a `δ`-close line is `(S,δ)`-close for some `S`, so
`ε_pg = ε_ca` with no proximity loss; sharp (a `2×2` example over `𝔽₂` saturates it). —
*Mechanism: item 6 plus pigeonhole.*

**14 · Two counting forms** `[P]` The incidence set `{(γ,S)}` splits as rank-0 (the pair's joint
list) ⊔ rank-1 (the graph of `cert`): the two additive terms of the soundness formula
`ε_mca + |Λ(𝒞^{≡2},δ)|/|𝔽| + (1−δ)^{t_q}` are the two strata of one incidence set.

**15 · Four vacuity theorems — the method is forced** `[P]`
- **Pigeonhole is vacuous.** The only domain-free bound is `|Bad| ≤ |Wit| ≤ C(n,s)`, which
  exceeds the allowance whenever `nH(ρ) > A`.
- **Overlap counting is vacuous at every rate.** Non-correlation bounds the pairwise intersection
  of two witnesses only by `s−1`, while the Fisher/Johnson double count needs `s²/n > s−1`, i.e.
  `ρ²n > ρn − 1` — false for every constant rate. *No design-theoretic argument can finish.*
- **The second moment is blind at capacity.** For random `s`-sets the expected overlap is exactly
  `s²/n`; Johnson bites only because the code forces overlaps *below* that baseline, which
  happens exactly below `1 − √ρ`. The Johnson radius is a **crossing**, not a tool.
- **Digital blindness.** Every error quantity is `≥ 1/|𝔽|`, and `𝔮` carries no `p`: no purely
  digital argument can bound `ε`. The division of labour is forced — the digital half produces
  the numerator `L` in `ε ≤ L/|𝔽|`, the field the denominator.

**15′ · Vacuity V — the certificate is a unit, so no depth bound can work** `[P]` By the digital
theorem (item 23), `cert = ±e_{j+1}(T) ≡ C(m,j+1) (mod 𝔮)`, so `v_𝔮(cert) = 0` whenever
`C(m,j+1)` is odd — and at rate `1/2`, rung 2, that holds on **every** alive pencil: `m = 2^{k−1}−2`
has bits `{1,…,k−2}`, an alive `j` is odd (which is why `C(m,j)` is even and the family survives),
so `j+1` is even with all bits inside `{1,…,k−2}`, making `C(m,j+1)` odd by Lucas. `[M]` depth 0 on
every family member tested at `n = 16`.
> **The certificate carries zero `𝔮`-depth**, so the product formula says nothing about it and the
> lattice-point/volume route is vacuous (the image is a thin algebraic set in a `2^{15000}`-scale
> ball). **The Newton polygon constrains the conditions, never the output.**

This retires depth, norm, volume and theta arguments for the census in one line — the sharpest of
the five method restrictions. *(Archimedean convexity is likewise excluded; tropical convexity —
valuations, Newton polygons — remains, and applies to the conditions.)* ⟨R461⟩

> **Consequence.** The census must be **exact**, **algebraic**, and **structural**: after 15–15′
> the admissible tools are identities and combinatorial structure only. *Below Johnson, distance
> beats counting; at capacity, only identities do.*

---

## Part II — The domain

*`n = 2^k`. Every item is a statement in `R = ℤ[ζ_n]`: characteristic zero (or two), domain only,
no prime. A `[P₀]` item is not automatically true mod `p` — `e_j(T)` may be a `𝔮`-unit and still
lie in `𝔭`; Part V pays exactly that price.*

**16 · The three faces of smoothness** `[P]` Sparsity of `Z_𝒟 = x^n − 1` at `n = 2^k` degenerates
every place maximally, and each face powers one third of the chain:

| place | face | powers |
|---|---|---|
| `𝔮` | **total ramification** — `Φ_n ≡ (x+1)^h (mod 2)`: one prime, `v_𝔮(2) = h`, `R/𝔮 = 𝔽₂` | the digit calculus (Part III) |
| `∞` | **the canonical lattice is cubic** — `⟨ζ^i, ζ^j⟩ = Tr(ζ^{i−j}) = h·δ_{ij}`, so `ℤ[ζ_{2^k}] ≅ √h·ℤ^h` | the floor and every Parseval step (item 50) |
| `𝔭` | **total splitting** — `p ≡ 1 (mod n)`: trivial Frobenius | the rigidity-free place (item 52) |

Cubicity is three lines of trace orthogonality and is **special to 2-powers** (odd prime `n`
gives `Tr(ζ^Δ) = −1`). *"The smooth lattice" is literally `ℤ^h` cut by one index-`p` congruence
sublattice: the ideal-lattice questions have no hidden geometry.*

**17 · Mod `𝔮` the domain is one point** `[P]` `Z_𝒟 ≡ (x−1)^n (mod 2)`: every domain point is `1`,
every monomial is `1`, and any coarse statistic — density, average, equidistribution, second
moment — is measuring a single point. **This is the arithmetic cause of item 15.**

**18 · The lowbit law** `[P]` `v_𝔮(x^c − 1) = 2^{v₂(c)} = c & (−c)`: the address *is* the
valuation; antipodal points are the closest pairs, generic points the farthest.

**19 · The fold is the Frobenius** `[P]` `x ↦ x²` is Frobenius mod `𝔮`; on addresses `c ↦ 2c`, a
left shift merging `c` and `c+h`. In characteristic 2, `(1+xz)² = 1+x²z²` while a doubled cell
gives `(1+xz)(1−xz) = 1−x²z²`: **doubling a cell is squaring**, and signs are invisible in the
first `h` digits.

**20 · Merkle readout** `[P]` Two configurations agreeing to tree level `b` have certificates
agreeing to `𝔮`-depth `n/2^b`: **the `𝔮`-adic expansion of a certificate is the Merkle path of its
configuration, read root-first.**

**21 · The master object** `[D,P]` `𝔈_T(z,y) := ∏_{c∈T}(1 + z y^c) ∈ ℤ[z,y]/(y^n−1)`. At `y = ζ`:
the pencil calculus. At `(2, y−1)`: the digital theorem. Under `y ↦ y²`: the fold. Its
`y`-coefficients: the address counts of item 25. Family condition: `Φ_n(y) | [z^j]𝔈_T`. *The three
places are three reductions of one ring element.*

**22 · Closed form and the Kummer subcube** `[P]` With `θ = z/(1+z)`, `φ_c = x^c − 1`:
`E_T(z) = (1+z)^m∏_c(1+θφ_c)`, and since `θ^ν(1+z)^m = z^ν(1+z)^{m−ν}`,
> `e_j(T) = Σ_ν C(m−ν, j−ν)·h_ν`,  `h_ν = e_ν({φ_c})` — **signless.**

By Kummer, `C(m−ν, j−ν)` is odd ⟺ `bits(j−ν) ∩ bits(m−j) = ∅`: the live index set is a
**subcube** with a mask fixed by `(m, j)` alone.

**23 · The digital theorem** `[P₀]` `e_j(T) ≡ C(m,j) (mod 𝔮)` for **every** `T`; hence
> `C(m,j)` odd ⟹ `ℱ_j := {T : |T| = m, e_j(T) = 0} = ∅`.

By Lucas, `C(m,j)` is odd ⟺ `bits(j) ⊆ bits(m)`: `2^{popcount(m)}` indices are identically empty,
from the binary shape of `m` alone. At `ρ = 1/2, a = 2` — where `m = 2^{k−1} − 2` has bits
`{1,…,k−2}` — this is *every even `j`*: **half the families die.** Seven lines, no computation, no
prime, no estimate. `[M]` exhaustive at `n = 16, 32`.

**24 · The answer point, second derivation** `[P₀]` `m = 2^r − 2` are exactly the integers whose
even submasks are *all* the even numbers below them; one step out (`m = 2^r − 1`) every index
dies, consistent with rung 1 carrying no condition at all. **The answer point is where the
binomial coefficients turn odd** — the arithmetic derivation.

**25 · The exact criterion** `[P₀]` `e_j(T) = 0 ⟺ N_σ(T,j) = N_{σ+h}(T,j)` for every `σ`, where
`N_σ` counts the `j`-subsets of `T` with address-sum `≡ σ` — because
`ker(ℤ[x]/(x^n−1) ↠ R) = (x^h + 1)`. **The condition is a balance of addresses, never a size.**

**26 · The binomial lines in support form** `[P]` *(item 9 at monomials)* For the rung-`a` line
`(x^{s−1+j}, x^κ)`:
> `S` is a witness ⟺ `e_j(T) = e_{j+1}(T) = ⋯ = e_{j+a−2}(T) = 0`, and then
> `cert(S) = (−1)^{j+a}·e_{j+a−1}(T)`.

The direction word `x^κ` — the first word outside the code — has syndrome `(0,…,0,1)` at every
`S`, so the pair never agrees and every certified challenge is bad. At `a = 1` there is **no
condition** (the attack); at `a = 2` exactly one, `e_j(T) = 0`, with `cert = (−1)^je_{j+1}(T)`.
**MCA at rung `a` is the list problem at rung `a−1` with the freed coordinate as the challenge.**
`[M]` verified over all witnesses and all `j` at seven `(p,n,κ,a)` settings.

**27 · Grain** `[P]` `cert(ζT) = ζ^{j+a−1}cert(T)`, so the bad set is a union of `μ_{n/g}`-cosets,
`g = gcd(j+a−1, n)`. Field-free. — *Mechanism: equivariance.*

**28 · Reciprocity** `[P/P₀]` `e_{m−j}(T) = e_m(T)·e_j(T^{−1})` with `e_m(T) ∈ μ_n` a unit, so
`T ↦ T^{−1}` is a bijection `ℱ_j → ℱ_{m−j}`: **`|ℱ_j| = |ℱ_{m−j}|`, field-free** `[P]`. The
per-configuration statement — `V(T) = {j : e_j(T) = 0}` symmetric about `m/2` — holds in
characteristic zero, where complex conjugation is a field automorphism `[P₀]`.

**29 · The banded category** `[P]` For `q ∈ ℤ[ζ][z]` of width `ω = deg q + 1`:
`ℱ_{q,j} := {T : [z^j](q·E_T) = 0}`. Binomial lines are `ω = 1`; by item 9 a general word's
rung-2 witness locus is two consecutive such conditions with `q` a coefficient window of the
word; list and interleaved systems are the same class with more rows. **One category carries
every witness locus in the program.** Item 23 extends verbatim: mod `𝔮`,
`[z^j](qE_T) ≡ [z^j](q(1+z)^m)` for every `T`, so a `𝔮`-unit there empties the family.

**30 · Banded descent and the width law** `[P]` With the carry grading (item 36),
`[z^j](qE_T) = Σ_r g_r(P)·[z^{j−2r}](q·D_U)` — the same class one level down, of width
`ω′ = ⌊(ω−1)/2⌋ + t + 1`. Fixed widths `ω* ∈ {2t, 2t+1}`: **the width is eaten down to the
carry's own contribution**; at `t = 0` the attractor is the binomial.

**31 · The parity dichotomy** `[P]` On the antipodal stratum `E_T` is even, so only the
parity-`(j mod 2)` half of `q` acts: **either** that half vanishes — the witness locus contains
the whole stratum, the line is fold-structured, and item 27 quantizes its certificates —
**or** the stratum is cut by a width-`⌈ω/2⌉` condition one level down. *Family size and image
size trade off through the line's symmetry.*

**32 · Shell rigidity and tie telescoping** `[P₀]` For an **integer** vector `v` on `μ_n`,
`φ_v(y) = Σ v_c y^c`: one null `φ_v(ζ^r) = 0` forces `Φ_{2^{k−v₂(r)}} | φ_v`, hence nulls at every
`r′` with `v₂(r′) = v₂(r)` — **the null set of an integer vector is a union of 2-adic valuation
shells** (the divisor lattice of `x^n−1` over `ℚ` is the chain `Φ_1|Φ_2|⋯|Φ_{2^k}`). Consequently,
by Newton's identities,
> `e_i(T) = e_i(T′)` for all `i ≤ d` ⟹ `1_T − 1_{T′}` is a **pullback along `⌊log₂d⌋+1 folds`**.

**The fold tower is derived, not posited** — it is Galois descent. Null on the odd shell ⟺ `v` is
fold-constant; and this fails for composite `n`, where the divisor lattice is rich: *non-2-power
orders are different problems, not small ones.*

**33 · Half-window rigidity** `[P₀]` Two size-`m` configurations sharing the anchored window
`e_1..e_d` differ by a coset-constant ternary vector (item 32), which — being ternary of bounded
support — forces a **full coset inside `T`**. Hence
> anchored windows determine `T` **up to rate-cell surgery** (swaps of full
> `μ_{2^{⌊log₂d⌋+1}}`-cosets), and once `2^{⌊log₂d⌋+1} > m` — `d ≳ m/2` at rate `1/2` — the
> window determines `T` **uniquely**.

Forward mechanism, any characteristic, two lines: a full `μ_{2^b}`-coset with base `u`
contributes the sparse factor `1 − (uz)^{2^b}`, so cell surgery changes no `e_i` with `i < 2^b`.
By reciprocity the same holds for the top window. — *Every reading's blind spot is a move: the
window reading is blind exactly to cell moves.*

**34 · The two trees are the CM pair** `[P]` The root fold is squaring — the cyclotomic, `𝔮`-adic
tree, in which antipodes are nearest. Seen from the horizon the same circle-doubling is the
**Joukowski/Chebyshev fold** `x ↦ x + c/x`, whose cells are reflection pairs `{x, c/x}` and whose
closed configurations are the reflection strata (item 43), because
> reflection-symmetric `T` ⟺ self-reciprocal locator ⟺ **coefficients in the real subfield
> `ℚ(ζ_n)⁺`** (up to a monomial twist).

**Root tree = the cyclotomic tower; horizon tree = its real subfield — the CM structure of the
domain.** The dihedral group is both trees jointly. Division of labour: *the root tree counts
images; the horizon tree generates the families that evade it.*

---

## Part III — The digit calculus

*One mechanism — the move — with two infinitesimals, `2` and `ε = u^{h/2}`. Everything in this
part is an expansion of item 35.*

**35 · The move expansion** `[P, exact, characteristic-free]` Fix a gauge `T̂` (one representative
per touched cell) and sign bits `δ_c` (a flip moves the point to its antipode). Distributing
`1 + (1−2δ_c)α_cz = (1+α_cz) − 2δ_cα_cz`:
> `e_j(T^δ) = Σ_{W ⊆ supp δ} (−2)^{|W|}·(∏_{c∈W} α_c)·e_{j−|W|}(T̂ ∖ W)`.

**Every `𝔮`-adic block is a truncation of this one identity** — `|W| = 0`: the sign-blind horizon;
`|W| ≤ 1`: mod 4; `|W| ≤ 2`: mod 8 — each flip costing one factor `2 = 𝔮^h`. — *Mechanism: item 6
(subtraction) applied to an antipodal move, iterated. Digits are derivatives: the digit calculus
is calculus at the infinitesimal 2.*

**36 · The carry grading** `[P]` `T = P ⊎ U` with `P` the fully-paired cells and `U` the unpaired
points, `t := |U|/2`; then `E_T(z) = G(z²)·D(z)` with `G(y) = ∏_{c∈P}(1 − x^{2c}y)` and
`D(z) = ∏_{u∈U}(1 + x^uz)`. The single XOR row `T[c] ⊕ T[c+h]` is simultaneously the carry word,
the unpaired set, and the ternary vector of item 51 — one object, three names.

**37 · The generator is the move coefficient** `[P]` Three equal forms, mod 2 (gauge-independent):
> `Φ_C(α) = α·e_{j−1}(T̂∖α) = α·Σ_{l≥0} q_{J−l}·e_{2l}(U∖α) = Σ_{s≥j} Ē_s·α^{j−s}`

(move form; product form by removing the factor `(1+αz)` and one telescoping; tail form because
`(1+αz) | Ē` kills the full Laurent sum at `α`). **Block 2 is the descent, uniformly in `t`**: at
`t = 1`, `Φ_C(α) = q_J·α`, so total sign-degeneracy ⟺ the descent condition of item 40.
`[M]` verified.

**38 · The universal kernel is the antipodal symmetry** `[P]` The balance identity mod 2 (each
double's two terms cancel in gauge pairs) gives `Σ_{c∈U}Φ_C(α_c) ≡ j·e_j(T̂) ≡ Ē_j`, which
vanishes on the horizon: for odd `j` the all-ones sign vector is always in the kernel — it is the
global involution `T ↦ −T` — so **rank ≤ 2t − 1**, always.

**39 · The kernel functional law** `[P]` By the logarithmic derivative
(`Σ_{c∈B}α_c/(1+α_cz) = D_B′/D_B`, `E_{T̂}/D_B = E_{T̂∖B}`, and the char-2 derivative keeping odd
indices), for **every** support `B ⊆ U`:
> `Σ_{c∈B} Φ_C(α_c) ≡ Σ_{i odd} e_i(B)·e_{j−i}(T̂∖B) (mod 2)`.

`|B| = 2` is the pair law `(α+α′)·e_{j−1}(T̂∖{α,α′})`; `B = U` is item 38. **The right side is the
family condition itself with `(U,P)` replaced by `(B, T̂∖B)`: a kernel support is a smaller-grade
family degeneracy — the kernel law is renormalization-closed.** `[M]` verified.

**40 · The certificate kernel is the twisted family kernel** `[P]` The deletion identity on the
horizon gives `e_j(T̂∖α) ≡ α·e_{j−1}(T̂∖α)`, so the certificate's generators are
`Φ′_a ≡ α_a·Φ_a` — the family's, twisted by the diagonal — and item 39 holds verbatim at index
`j+1`. **One kernel machine covers both indices.**

**41 · Jets are Reed–Muller; the quadratic level is Arf** `[P]` Mod 8 the move expansion gives an
affine-quadratic condition over `𝔽₂` whose quadratic part is **alternating**, with Gram
`G_{cc′} = α_cα_{c′}·e_{j−2}(T̂∖{c,c′})` — the pair-law invariants are the Hessian. Solution counts
are then classical: symplectic rank plus the **Arf invariant**. Digit depth `r` is Reed–Muller
order `r−1`: order 1 is the kernel law, order 2 is Arf — exactly the completely classified
orders. **The safety direction may truncate here**: deeper blocks only cut.

**42 · The ultrametric toolkit** `[P]` In `A = 𝔽₂[u]/(u^h)`, `u = x+1`:
- `p₁(B) = Σ_{a∈B}x^a ≠ 0` for `B ≠ ∅` — kernels arise only from **annihilator depth**
  (`xy = 0 ⟺ ord x + ord y ≥ h`), never from cancellation;
- `ord_u p₁(B) = min\{i : \#\{a ∈ B : bits(i) ⊆ bits(a)\}` odd `\}` — units for `|B|` odd,
  `lowbit(a−b)` for a pair: **valuations are tree distances**;
- odd twists `p_r(B) = p₁(rB)` preserve the tree geometry; even power sums are Frobenius squares.

**43 · The antichain principle** `[P]` The graded pieces of `A` are one bit each, so: vanishing is
**parity-per-order**; **distinct leading orders forbid kernels** (branches cannot interfere);
hence a kernel forces **leading-order collisions**, and leading orders are tree data — each digit
of vanishing costs one more 2-adic coincidence of addresses, i.e. one more local fold symmetry.
Against `~h` bits of demanded agreement, `O(t log n)` address bits of freedom: only the family
structure itself (item 39) can supply the dependence.

**44 · The universal product law** `[P]` Since `x^{h/2} = (1+u)^{h/2} = 1 + ε` (Frobenius) with
`ε = u^{h/2}`, `ε² = 0` — **dual numbers** — pairing the full-level product gives
`(1+x^{c+h/2}z) = (1+x^cz) + ε·x^cz`, i.e. a move with `ε` as infinitesimal, and hence
`P(z) := ∏_{c∈ℤ/h}(1+x^cz) = P₁(z²)·(1 + ε·D(z))` recursively, with
> `P(z) = (1 + z^h) + O(u^{h/2})`, `D(z) = Σ_c \frac{x^cz}{1+x^cz} = Σ_r p_r z^r` — **the
> correction is the level's resolvent**, evaluated exactly by item 46.

*The universal object of a level is `1 + z^h` to half precision, and its second half is the
Merkle tree of the full domain.* **The digit calculus is bigraded**: `𝔮`-digit `= r·h + (u`-order`)`;
the 2-move costs a layer, the `ε`-move costs `u^{h/2}` within a layer, and the tower's
uniformizers are `u_b = u^{2^b}`.

**45 · Complement inversion** `[P at half precision]` Deep strata have a **small
address-complement** `B = ℤ/h ∖ A`; with item 44,
> `e_i(A) ≡ h_i(B) (mod 2, u^{h/2})` — the deep stream is the inverse of its small complement's
> stream through the top half of the digits (exact form `e_i(A) = Σ_r e_r(F)h_{i−r}(B)`, `e_r(F)`
> read off item 44's recursion).

`h_i(B)` is **anchored**: every index explicit in `~|B|` parameters. *The deep configuration is
its complement seen from the horizon.*

**46 · The G-calculus and the address readout** `[P]` For step `d`, `v = v₂(d)`, `H_v = h/2^v`, the
AP sum `G_i(d) = Σ_{p≤i}x^{pd}` reduces subgroup-plus-prefix, and a proper prefix never cancels a
full subgroup:
> **`G_i(d) = 0 ⟺ 2H_v | i+1`.**

With `h_i(\{b_1,b_2\}) = x^{ib_2}G_i(d)`: `v₂(d) ≥ k − v₂(j+1)` is the membership condition at
half precision, and on membership `G_{j+1} ≡ 1`, so at the fully pair-free stratum
> `cert ≡ x^{(j+1)b_2} (mod 2, u^{h/2})` — **a single monomial: the certificate's digits read the
> complement's address**, pinning `(j+1)b_2 mod h/2`.

Item 20's Merkle path made literal; the finer digits are item 44's universal tree data, as a
Merkle path should be.

**47 · The horizon reversal** `[P]` Reversal is multiplicative and `V_SV_T = x^n − 1`, so
`V_S^*V_T^* ≡ 1 (mod x^n)`: **the two locators are mutual inverses at the horizon**, with
`V_T^* = Ẽ_T = Σ(−1)^ie_ix^i` the locator stream. Reversing the division `ŵ = V_Sg + ĉ`:
> `g^* ≡ (1 + γx^{j+1})·Ẽ_T (mod x^{j+2})`, `deg g^* ≤ j−1`,

whose two overflow coefficients **are** the witness theory (`[x^j]`: the family condition;
`[x^{j+1}]`: the certificate), whence `g^* = [Ẽ_T]_{<j}` — item 26 re-derived from the horizon in
two lines. *The key equation is equivalent to a collision: no extra linear content, exactly as
item 15 demands.*

---

## Part IV — The tree, the strata, the census

**48 · The attack is the horizon's own census** `[P]` Let `s = κ + 1` (odd, since `κ = n/2^τ`).
1. The **product word** `w = x^{n−1} + x^κ` has `|Λ(𝒞, δ, w)| = C(n,s)/n` **exactly** at threshold
   `s`: on `μ_n`, `t(w−c)(t) = 1 + t^s − tc(t)` has degree `s`, so agreement sets have size
   exactly `s` and the condition on an `s`-set is `∏S = (−1)^s` — one fibre of the product map,
   equidistributed by item 27.
2. Its **quotient line** `f₁ = w/(x−z)`, `f₂ = 1/(x−z)` (`z ∉ μ_n`) has no correlated agreement,
   and each `q ∈ Λ` contributes the bad challenge `−q(z)`; distinct `q` collide for at most `κ−1`
   values of `z`, so averaging over the off-domain points separates them.

*Mechanism: the leading coefficient from infinity is `e_m(T) = ∏T` — the attack is the census's
zeroth term, read at the horizon; equidistribution is grain.*

**47a · The census with no ring: antipodal balance and the pairing lemma** `[P + M]` *(the
elementary foundation of Part IV; items 36, 48a and their algebra are corollaries)* For
`T ⊆ ℤ/n` write `N^{(j)}_σ(T) = #\{B ⊆ T : |B| = j, σ(B) ≡ σ\}`. Since
`ker(ℤ[x]/(x^n−1) ↠ ℤ[ζ_n]) = (x^h+1)`:
> family: `N^{(j)}_σ = N^{(j)}_{σ+h}` (**antipodal balance**); certificate: the imbalance vector
> `M^{(j+1)}_σ = N^{(j+1)}_σ − N^{(j+1)}_{σ+h}`.

**The strong antichain in sharpest form: the only available relation is antipodal** — `x^h+1` is
the antipodal-difference operator, so a vanishing sum of domain monomials is a perfect antipodal
matching and nothing else. **Pairing lemma:** if `B` uses exactly one point of some full cell,
swap that point (in the smallest such cell) for its antipode; this involution preserves `|B|` and
shifts `σ(B)` by exactly `h`, so **all half-used subsets cancel in the imbalance**. Hence only
cell-closed paired parts survive, each full cell contributing
> `σ(\{c,c+h\}) = 2c + h` — *a doubled address plus the carry* (and this `+h` is exactly the sign
> in `(1+x^cz)(1−x^cz) = 1 − x^{2c}z²`: **the carry is a shift, and the sign is the carry**).

From this one involution follow, combinatorially: the carry grading; the parity decoupling (the
imbalance is *(cell-closed part at doubled addresses)* ⊛ *(subsets of the carry word)*, i.e.
`G(z²)·D_U(z)` with no algebra); the antipodal stratum (odd imbalances vanish identically); and
the level-down certificate (the survivors are indexed by folded addresses). `[M]` both statements
confirmed exactly at `n = 32`. In this language the open term of 48b‴ reads: *how many level-`j+1`
convolutions arise from vanishing level-`j` convolutions?* — a **matching count on the tree**,
which is the form items 15–18 demand. ⟨R458⟩

**47b · The boolean layer: half-adder, Möbius sum, up/down certificate** `[P + M]`
- **The tree is a ripple-carry adder.** With `σ_h` the antipodal shift, `U = 1_T ⊕ σ_h1_T` (XOR =
  sum bit = the carry word) and `P = 1_T ∧ σ_h1_T` (AND = carry bit = the paired part); iterating
  gives exactly the tree factorization (item 54). *The configuration's Merkle tree is the
  carry-propagation chain of the binary addition `1_T + σ_h1_T`.* `[M]` 500/500 at `n = 32`.
- **The imbalance is a Möbius sum on a boolean lattice.** Per cell the multiplicity is `{0,1,2}`
  and the pairing lemma (47a) kills every `1`, leaving the boolean sublattice `2^{cells}` with each
  chosen cell contributing the doubled address `2c` *and* the carry `h` (a sign): the level-`j`
  imbalance is `Σ_{S}(−1)^{|S|}x^{2σ(S)}` convolved with the carry-word subsets, and vanishing is
  a **Möbius-zero condition on a graded boolean lattice**, transform `∏_c(1 − x^{2c}y)`.
- **The certificate is the fold of the up-operator.** The graded up-operator identity
  `Σ_{c∈T}x^c e_j(T∖c) = (j+1)e_{j+1}(T)` plus `e_j(T∖c) = −x^ce_{j−1}(T∖c)` on the family give
  > `(j+1)·cert = −Σ_{c∈T} x^{2c}·e_{j−1}(T∖c)`

  — the fold's doubled addresses appear from **boolean up/down alone**, no polyphase algebra.
  `[M]` 484/484 on antipodal and 25/25 on genuine `t=1` family members. *(Structural: `j+1` is even
  by the parity law, so it is not a division formula.)*

In this language the open term of 48b‴ is: *how many level-`(j+1)` alternating sums arise from cell
families whose level-`j` alternating sum vanishes?* — with three identity-grade tools in position
and untried: Möbius/Reed–Muller (the jet hierarchy one level up), compression/shifting
(the two levels are shadow-related), and the boolean lattice's `sl₂` structure (in which the
up-operator above is the raising operator, twisted by the address grading). ⟨R459⟩

**47e · The spectral form: power sums are the indicator's Fourier coefficients** `[P + M]`
> `p_r(T) = Σ_{c∈T}x^{rc} = \widehat{1_T}(r)`,

so by Newton's identities (`r·e_r = Σ_i(−1)^{i−1}e_{r−i}p_i`, `[M]` confirmed in the ring) **the
family condition and the certificate are polynomials in the low spectrum of the indicator**, with
the new coefficient `\hat 1(j+1)` entering *linearly*. Consequences: the **fold is frequency
doubling**, so the tree's levels are the **2-adic frequency shells** — which are the Galois orbits,
whence *shell rigidity (item 32) says an integer vector's spectrum vanishes on whole shells*, its
cleanest form; the `j = 1` case is the ladder in one line (`\hat1(1) = 0`, then `p_2` is
automatically even and `cert = −p_2/2 = −` the folded subset sum, `[M]` 14876/14876); and **Newton
degenerates exactly at the digits** (the factor `r` dies for even `r` in characteristic 2) — *the
QFT and the digit calculus are one statement read at two places.* Two character groups act — the
cyclic QFT (`ℤ/2^k`: rotation, grain, power sums) and Walsh–Hadamard (`(ℤ/2)^k`: the level
structure, the carry butterfly) — and **the fold is the butterfly between them.**

*Named tool, unused:* **Strassmann/Weierstrass** — a nonzero `𝔮`-adic power series has at most
`N` zeros in the unit ball, `N` the Newton-polygon index. Item 53's movability is the
one-parameter case; the `d`-parameter version bounds solution counts along families and is
admissible under 15–15′ (it constrains conditions, not outputs).

*Excluded, provably:* the **uncertainty principle** — on `ℤ/2^k`, `|supp f||supp \hat f| ≥ n` gives
only `|supp \hat 1| ≥ 2` at weight `m ≈ n/2`, and its weakness *is* the subgroup structure
(sparse–sparse pairs are the cells), so no Fourier-sparsity bound can replace the structural
analysis. Spectrally the open term reads: *how many values can `\hat 1(j+1)` take, given a
polynomial relation among `\hat 1(1..j)` and that `1_T` is 0/1 of weight `m`?* — the 0/1 constraint
being the whole content, i.e. the classical flat-spectrum/0-1 tension that also governs the
flatness membrane (item 64): **the chain's two open items meet in one language.** ⟨R465⟩

**47c · The moment form, and the tree as a cellular automaton** `[P + M]`
- **Moment form.** For `T` in the family put `w_c := e_{j−1}(T∖c)`. Then by the balance identity
  and 47b's up-operator identity,
  > `Σ_{c∈T}x^c w_c = j·e_j(T) = 0`  and  `(j+1)·cert = −Σ_{c∈T}x^{2c}w_c`:

  **the certificate is the second moment of a weight vector whose first moment vanishes** — the
  shape of item 9 one scale down, with the second row being the **fold** rather than an arbitrary
  next row (*the moment ladder is the tower*), and classically the syndrome/key-equation structure
  of BCH–RS decoding with rows separated by squaring. `[M]` 525/525 on genuine family members.
- **CA form.** The level update is `A_{b+1} = A_b ∧ σA_b`, `U_b = A_b ⊕ σA_b` with the shift
  halving, so the XOR layer is multiplication by `(1+x^s)` and the whole chain multiplies by
  `∏_i(1+x^{2^i}) = 1 + x + ⋯ + x^{n−1}` `[M]` — the Sierpinski identity: **the linear part of the
  tree computes total parity, and all nonlinearity sits in the carry (AND) layer.** Addresses are
  binary words and the fold is a shift, so the tree is an LSB-first *scan* — a shift-doubling CA
  (a carry-lookahead network), and
  > `#Bad = #\{\text{distinct outputs of the adder } 1_T + σ_h1_T \text{ with one intermediate output forced to vanish}\}`,

  which factorizes over levels: item 58's transfer matrix *is* the adder's state transition, with
  per-level state the pair (sum bits, carry bits).

In this form the open term of 48b‴ reads: *how many second moments can a weight vector have, given
a vanishing first moment and entries that are the deletion invariants of one configuration?* — the
admissibility of `w` being the whole content, with two untried handles: induction on the moment
index `j` (the entries obey the same relations one index down — the question is self-referential)
and the CA bound by reachable state count per level. ⟨R460⟩

**47d · The moment ladder, and antipodal annihilation** `[P + M]`
- **Ladder** (double counting: each `j`-subset contains `C(j,r)` sub-`r`-sets):
  > `C(j,r)·e_j(T) = Σ_{|S|=r} x^{σ(S)}·e_{j−r}(T∖S)` for every `r`,

  so condition and certificate are the `r`-th order moments of one family of deleted invariants at
  two adjacent indices — **an induction axis in the index, independent of the tower.** `[M]`
  confirmed at `r = 1,2,3`.
- **Antipodal annihilation.** At `r = 2`, with `v_{cc'} = e_{j−2}(T∖\{c,c'\})`:
  > condition `Σ_{c<c'}x^{c+c'}v_{cc'} = 0`,  `(j²−1)·cert = −Σ_{c<c'}x^{c+c'}(x^c+x^{c'})v_{cc'}`,

  and `x^c + x^{c'}` vanishes **exactly on antipodal pairs**. Hence **the certificate is a sum over
  cross-cell pairs only — the cells contribute exactly zero.** `[M]` 317/317 on genuine family
  members. *This is the abundance mechanism (item 67) in its most elementary form: whatever a
  configuration does inside its cells is invisible to the certificate, so such configurations
  collide* — and it is why the certificate factors through the fold on the antipodal stratum
  (48b′). The weight `x^c+x^{c'}` is the same pairwise-sum invariant as 48b″'s determinant:
  **pairwise sums, vanishing exactly on cells, are the chain's recurring object.**
- **Split.** The condition's antipodal part is `−Σ_{cells}x^{2c}v_{c,c+h}` — a level-down sum — so
  the condition reads *(level-down sum) = (cross sum)* while the certificate is a *reweighted*
  cross sum: the recursion at the level of **pairs**. The open term of 48b‴ becomes: *how many
  reweighted cross-pair sums arise given the unweighted one equals a prescribed level-down value?*
  — the two-row question of item 9 on the pair index set. ⟨R462⟩

**48a · Parity decoupling, and the census recursion** `[P]` Splitting the carry word into
polyphase components `D_U(z) = D_e(z²) + z·D_o(z²)` (item 56):
> `E_T(z) = G(z²)·[D_e(z²) + z·D_o(z²)]`, so `e_{2s}(T) = [y^s](G·D_e)`, `e_{2s+1}(T) = [y^s](G·D_o)`

— **even- and odd-index conditions decouple into two independent convolutions against the same
level-down `G`** (`deg D_o = t−1`, `deg D_e = t`). Hence the census recursion: the rung-2 family's
stratum `t` is one linear condition on a width-`t` window of the level-down configuration, whose
**nested branch** is `C(h−p_t, 2t)·2^{2t}·F_t(N/2)` with `F_r` the level-down count for `r`
consecutive vanishings (`p_t = M/2 − t`). Exact at both known strata: `t = 0` gives the crystal
(`D_o ≡ 0`, the odd conditions vacuous) and `t = 1` gives `C(10,2)·4·392 = 70560` — the measured
value. Saddle: `Σ_t C(N/4,2t)2^{2t} ≈ 3^{N/4}` against `X(N/2)/X(N) ≈ 2^{−N/4}`, so **the
family/crystal excess grows linearly in `N` in bits** while `g ≤ n` and `μ` grows ~1 bit per
doubling — the census must eventually fail, which is item 58's cliff with a rate.

**48b · Odd rungs are safer by a level-down condition** `[P]` `|U| ≡ m (mod 2)`, so at **odd rung
there is no antipodal stratum**: the minimal stratum has one unpaired point (`D_o = u`,
`D_e = 1`), and its two consecutive conditions read `e_s(P̄) = e_{s+1}(P̄) = 0` — *two* level-down
vanishings. So the rung-2 census starts at the crystal with no level-down condition while the
rung-3 census starts at `2(h−p)·F_2(N/2)`; generally **rung `a`'s census is a level-down count
with `≈⌈a/2⌉` nested conditions** (item 30's width law in counting form). This is the dyadic
bracket from the inside, and it is consistent with monotonicity (item 3), the large drops falling
at even→odd steps. **Consequence: if the rung-2 census fails the answer moves to the next odd
rung, whose census is smaller by an exponential factor — tens of bits of slack, so a lossy
classification suffices.** Near-exactness was a demand of the rung-2 reading alone.

**49a · The horizon end is empty; the Pell identity; squeeze from both ends** `[M strong; P for the
identity]` The strata run `t = 0` (fully paired — the crystal) to `t = m/2` (**fully pair-free**:
one point from each of `m` distinct cells). At the horizon end the classical theory is complete — by
Lam–Leung a vanishing `±1`-sum of 2-power roots of unity decomposes into antipodal pairs, nothing
else — and measurement says that end is **empty**: 0 family members at any pencil among all fully
pair-free configurations, at `(n,m) = (8,2), (8,3), (16,6), (16,7)` and **1,966,080** at `(32,14)`.
This matches the measured profiles stopping before `t = m/2` and the near-horizon strata already
being small (`7168` at `t = 6` vs `299648` at `t = 2`).

**The Pell identity** `[P]`: writing the locator in polyphase form `V_T(x) = A(x²) + xB(x²)`,
> `A(y)² − y·B(y)² = ±W(y)`, `W` the folded locator, and **pair-freeness ⟺ `W` squarefree** ⟹
> `gcd(A,B) = 1`.

The family conditions are coefficient vanishings of `A` or `B` (selected by parity, 47a/48a), so
horizon-end emptiness is: *a Pell solution with squarefree `W` has no vanishing coefficient in the
prescribed window* — with coprimality as the rigidity, the same polyphase pair as 48b″. Mechanism:
**a configuration with no cells has nothing to cancel with** (pairwise sums vanish exactly on cells,
47d/48b″).

> **Consequence — the shape of the remaining work.** `t = 0` (crystal), `t = 1` (descent) and
> `t = a−2` (square stratum) are proved; `t = m/2` is empty and the near-horizon strata are small
> and classically classified. **Both ends are closed; the open region is a finite interval of middle
> strata** — where the mass sits — against R464's bounded budget of `2^{7.0}`. Not an asymptotic:
> a squeeze. ⟨R466⟩

**49b · The horizon end reduced** `[P + M]` Since `2xB(x²) = V_T(x) − V_{−T}(x)` and
`e_j(−T) = (−1)^je_j(T)`, the odd polyphase part's coefficients are `±e_j(T)` for **odd `j`** only,
so
> horizon-end emptiness ⟺ **no odd-index elementary symmetric function of a fully pair-free
> configuration vanishes**,

whose ends are classical (`e_1 ≠ 0` by the pair-free vanishing-sum theorem, item 60;
`e_{m−1} = e_m·e_1(T^{−1}) ≠ 0` by reciprocity, item 28) — **the content is the middle**, at the
equator the single statement `e_{m/2}(T) ≠ 0`.

**A sixth face of the rung** `[P + M]`: with `m = h − a`, a fully pair-free configuration occupies
`h − a` cells, so its folded image **misses exactly `a` points** of `μ_h` (verified at
`(n,a) = (8,2), (16,2), (16,3)`) — hence the Pell equation is explicit in exactly `a` parameters,
`G(y) = (1 − y^h)/∏_{i≤a}(1 − b_iy)`. *At the horizon the fold data is `a` numbers.*

**The cascade proves a sub-case** `[P + M]`: `h` even ⟹ each chosen address ≡ its cell mod 2 ⟹
`σ(T) ≡ −(b_1+⋯+b_a) (mod 2)`; the level-1 digit of `e_j(T)` is `C(m−1,j−1)σ(T)`, odd exactly for
`j ≡ 1 (mod 4)` (68b's gate). So **if the missing cells have odd total, `e_j(T) ≠ 0` for every
`j ≡ 1 (mod 4)`.** Residue: the `j ≡ 3 (mod 4)` / even-`σ` case, via the cascade's level-2 digit on
an `a`-parameter equation — the smallest open statement in the chain, and the same object as the
main open term (the equator, the root certificate). ⟨R467⟩

**49c · The fold swaps the ends; the Pell equation is the rungs' continued fraction** `[P + M]`
Rigidity at every rung came from imposing **building and verifying together** (48b″'s
non-degeneracy is "the carry half and the sum half cannot be proportional"). Applied to the strata's
two ends:
- **The fold swaps them.** A fully pair-free configuration (`m = h − a` points, one per cell) folds
  to an image missing only `a` points of `μ_h`, hence *containing* almost every antipodal pair
  (`n = 256`: 126 of 128 points, 124 full pairs). **Fully pair-free at level 0 ⟹ nearly fully paired
  at level 1: one fold carries the horizon end to the origin end** — which is proved (crystal,
  descent, square stratum). A proof at either end transports to the other.
- **The Pell equation and its continued fraction.** At the horizon end the configuration *is* its
  carry word, and
  > `D_e(y)² − y·D_o(y)² = ∏_{b∈\bar T}(1−by) = (1 − y^h)/∏_{i≤a}(1 − b_iy)`  `[M]` 1792/1792,

  a norm equation with `gcd(D_e,D_o) = 1`. Pell solutions are generated by a **continued-fraction
  expansion**, and each Euclidean step is exactly one build-and-verify pair — **one rung**. So the
  rungs are the continued fraction's steps, which is *why* all rungs are equally rigid (48b′), and
  the horizon-end residue reads: **no partial quotient degenerates in the prescribed window**, on an
  `a`-parameter explicit equation. ⟨R468⟩

**48b′ · The parity law and the level-down certificate** `[P + M]` The pencils left alive by the
digital theorem satisfy **`j + a` odd** (measured at rungs 2, 3, 4), so the certificate index
`j+a−1` is even. When `m` is odd the minimal carry stratum has `|U| = 1`, whence `D_e = 1`,
`D_o = u` and `e_{2s} = ±e_s(P̄)`, `e_{2s+1} = ±u·e_s(P̄)`: **the two consecutive conditions
collapse to one level-down condition and**
> `cert = ±e_{(j+a−1)/2}(P̄)` — *the certificate is a level-down certificate.*

So **rung `a` at level `N` restricts on its minimal stratum to rung `a−1` at level `N/2`**:
`image(a,N) ⊇ image(a−1,N/2)`, with equality there. **Each rung of ascent buys one level of
descent.** This also supplies the abundance the census needs (item 67): on that stratum the
certificate depends only on the *folded* paired part, so all configurations with a common folded
image collide, and the `(h−p)·2` choices of the unpaired point are free. `[M]` exhaustive at
`n = 32`: rung 3's minimal stratum is `392 × 20` configurations with image exactly `36` = the
`n = 16` rung-2 image; the full rung-3 image is `100` against rung 2's `15,900` (factor 159, up
from 9 at `n = 16`), and the fibre jumps `45.5 → 1,731` (excess collapse `5.7 → 216`). Rung 4:
image `36`, with two pencils **empty** exactly as the digital theorem predicts. ⟨R455⟩

**48b″ · Polyphase non-degeneracy: the Merkle step is rank-maximal** `[P + M]` For a fixed carry
word, the rung-`a` conditions are functionals on the level-down window with coefficient vectors
the polyphase components `E_e, E_o` of `D_U`. They degenerate iff `E_o ∝ E_e`, i.e.
`D_U(z) = (1+λz)D_e(z²)`, and since `D_e(z²) = ∏_j(1−√v_jz)(1+√v_jz)`:
> `E_o ∝ E_e` ⟺ `U` = (antipodal pairs) + (at most one extra point) ⟺ (for pair-free `U`)
> `|U| ≤ 1`.

**Pair-freeness forces non-degeneracy at every `|U| ≥ 2`.** The mechanism is elementary — at
`|U| = 3` the determinant is `e_1e_2 − e_3 = (u_1+u_2)(u_1+u_3)(u_2+u_3)`, *a product of pairwise
sums*, and a pairwise sum vanishes iff two points are antipodal: the subtraction lemma again.
`[M]` exact-ring checks at `n = 32`: `0/300` proportional at each pair-free size 2–6, `300/300` at
`|U| = 1`. **Codimension law:** at rung `a` every stratum with `|U| ≥ 2` imposes `a−1`
*independent* conditions on the level-down window, while the minimal stratum collapses to
`⌈(a−1)/2⌉` — **the minimal stratum is the only place where conditions are lost.** In the tree
reading: each level's carry word is the sibling, the level-down window the child hash, and 48b′'s
identity the value passed up, so **every Merkle step constrains fully except at `|U| ≤ 1`**, which
is precisely why the census is a level-down object and where its abundance comes from. Census
decomposition: `I_a(N) = I_{a−1}(N/2) ⊔ \{\text{new values from } |U| ≥ 2\}`, the second term being
the one open quantity — **cross-sibling collapse** (distinct siblings, one root; measured factor
`≈2500` at `n = 32`, where `4480` size-3 carry words add only `≈64` values). ⟨R456⟩

**48b‴ · The product form, and total collapse at the square strata** `[P + M]` With `C = D_e` the
sibling's even polyphase polynomial and `G` the child's locator, the alive pencils give
> condition `[y^s](C·G) = 0`, certificate `[y^{s+1}](C·G)`

— two consecutive coefficients of **one product**: the census is self-similar under multiplication
by the sibling, and since `C(0) = 1` **the sibling acts by a unit.** Expanding, the certificates
reachable from one child lie in `g_{s+1} + M(G)` with `M(G) = ⟨g_s, g_{s−1}, …⟩` the ideal of the
child's **lower window** — so spread is governed by that window's depth (item 21 in counting
role). **Stratum trichotomy** (`a−1` conditions against window width `t+1`):
`t < a−2` overdetermined; `t = a−2` **square**, where the determinant is a product of pairwise
sums of sibling points (48b″), nonzero by pair-freeness, so the window vanishes identically and
> **`cert = g_{s+1}`: a pure level-down certificate, independent of the sibling — total collapse;**

`t > a−2` underdetermined, the child confined to a codimension-`(a−1)` locus — **the only place
spread lives.** `[M]` at `n = 32`, rung 3, square stratum `|U| = 3`: of 250 random children only
**5** admit any sibling — exactly those with `e_2(P̄) = e_3(P̄) = 0`, as forced — and each has all
**1320 siblings returning one certificate**. Census decomposition:
`I_a(N) = I_{a−1}(N/2) + (\text{level-down image, } a−1 \text{ vanishings}) + Σ_{t>a−2}(\text{spread})`,
the last term the only open one (measured factor `≈2.8` at `n = 32`, needing only a `poly(n)`
bound against ~60 bits of head-room). ⟨R457⟩

**48b⁗ · The two telescopes, per rung** `[P + M]` With `J_i(M,p) := #\{e_i(P) : P ⊆ μ_M, |P| = p\}`
the **free level image**:
- **Verifying — the root-side telescope.** On the minimal stratum `e_{j+1}(T) = ±e_{(j+1)/2}(T̄)`, so
  > `I(N,j) ⊇ J_{(j+1)/2}(N/2) ⊇ J_{(j+1)/4}(N/4) ⊇ ⋯ ⊇ J_1 = \text{subset sums}`,

  the **index halving with the level**, for `v₂(j+1)` steps — the full tower exactly at the crystal
  pencil (which is why that pencil is the root certificate, 48b′). `[M]` the chain computes to
  `J_1(4,1) = 4`, `J_2(8,3) = 20`, `J_4(16,7) = 2004`, matching the measured `t = 0` images at
  `n = 16` and `n = 32`, with containment exact (20/20 index-doubled values inside, up to sign).
  The minimal stratum is a *shrinking* share of the crystal (36% → 17.5%), so the census's growth
  lives entirely in the non-minimal strata.
- **Building — the horizon-side telescope.** The family count halves the **level** and pays a
  sibling count per step (48a), exact at `t = 0, 1`.

> **Two telescopes, two directions:** building halves the level and pays siblings (the prover's free
> enumeration); verifying halves the index *and* the level and pays increments (the verifier's
> resolution). They meet at the rung — which is why the rung is the one integer appearing in every
> guise. The two open columns are the same object from opposite ends: the non-minimal strata of the
> first are the sibling-weighted terms of the second, and 48b‴ collapses them totally on the square
> strata. ⟨R463⟩

**48c · The answer point, two constraints** `[P]`
> `a^* = max(2, \text{least rung whose census fits the allowance})`,

and by 48b′ the candidate rungs are separated by a **level of the tower**, not a constant: if
rung 2 is over budget the answer is rung 3, whose census is the rung-2 census one level down —
projected `≈2^{63}` at the instance against an allowance of `2^{127}`, i.e. **~64 bits of
head-room, where a lossy classification suffices.**

The geometry (items 11–12) and its arithmetic and dynamical companions (24, 50) are a *lower*
bound on the answer rung — they establish that safety is **conceivable** from rung 2; the
**census** determines the value. ⟨R454⟩

**49 · The strata** `[P]` Graded by the carry grade `t` (item 36); write `Ξ_t` for the number of
**solutions** of the family condition with `|U| = 2t`.
- **`t = 0` — the antipodal stratum.** `t = 0 ⟺ E_T ∈ 𝔽[z²] ⟺ e_j(T) = 0` for every odd `j`; its
  size `Ξ₀ = C(h, m/2)` is contained in every odd family, so **the family census is exactly
  realized from below**. Cell-closed witnesses number `C(h, s/2) = C(h, m/2)`: the two
  enumerators coincide by complementation.
- **`t = 1` — the descent.** `x^{u_1} + x^{u_2} ≠ 0` (vanishing would force a full cell), so
  `e_j(T) = 0 ⟺ e_{(j−1)/2}(P̄) = 0` on `μ_{n/2}` — **the same problem one level down** — with the
  exact recursion `Ξ₁ = |ℱ^{(n/2)}_{(j−1)/2}|·C(h − m/2 + 1, 2)·4`, whose input is the level-down
  family *including its own deep strata*: the recursion composes. `[M]` exact at `n = 16, 32`.
- **`t ≥ 2` — the banded stratum.** For odd `j`,
  `e_j(T) = Σ_{i<t} ± d_{2i+1}(U)·g_{(j−2i−1)/2}(P)`: exactly `t` terms, since the paired part
  carries only even `z`-degrees — **the unpaired part is the entire support of the condition** —
  one linear relation on `t` consecutive folded coefficients, with normal the odd elementary
  symmetric vector of `U`. This names item 11's codimension-`a` subspace, and by item 30 the
  stratum is a width-`t` banded family one level down.

**50 · The answer point, third derivation** `[P]` The `t = 1` descent acts on the parameters by
`n ↦ n/2`, `ρ ↦ ρ`, `j ↦ (j−1)/2`, `a ↦ a/2 + 1`, i.e.
> `a′ − 2 = (a − 2)/2` — rate-free, field-free, **unique attracting fixed point `a = 2`**.

`δ* = 1 − ρ − 2/n` is the radius at which the problem **reproduces itself under one fold**.
Together with items 12 and 24: three independent derivations — geometry, arithmetic, dynamics.
*(Where the budget admits rung 2 — item 58's band, rate `1/2` on the challenge menu — this fixed
point is the answer; at lower rates the answer sits at higher rungs, item 57.)*

**51 · The class equation** `[P]` `μ_n` acts on every family (`e_j(ζT) = ζ^je_j(T)`), and every
nontrivial subgroup of `μ_{2^k}` contains `−1`, so any solution with a nontrivial rotation
symmetry is antipodal and every non-antipodal solution has a **free orbit of size `n`**:
> `|ℱ_j| ≡ C(h, m/2) (mod n)` — the family equals the antipodal stratum modulo `n`, exactly.

The strata are the isotropy filtration refined by displacement; the certificate is equivariant.
**The census architecture is one group action and two class equations — configurations upstairs,
certificates downstairs — compared through `cert`.** `[M]` verified at every odd pencil,
`n = 16, 32`.

**52 · The reflection stratum** `[P]` A `σ_c`-symmetric `T` containing both poles has
`e_{m/2}(T) = 0`: at the middle pencil each of the `h` pole-reflections contributes
`C(h−1, m/2−1)` solutions, essentially disjoint (two symmetries force rotation-invariance, hence
antipodality by item 51), and these sit at **deep carry grade** — `σ_c` pairs `x` with `c/x`, not
`−x`. `[M]` exactly `16·C(15,6)` present and pairwise disjoint at `n = 32`. By item 34 these are
the horizon tree's closed cells, so a `σ_c`-symmetric configuration is a point of the Joukowski
quotient — **a half-size instance, whose certificate image is a lower-level census.**

**53 · Rigidity of solutions** `[P]` A point `α ∈ T` is movable iff `e_{j−1}(T∖α) = 0`, and then it
moves anywhere; `r` movable points force `e_{j−1} = ⋯ = e_{j−r} = 0`, so there are at most `j−1`.
The balance identity `Σ_{α∈T}α·e_{j−1}(T∖α) = j·e_j(T) = 0` says every solution is a vanishing sum
of the domain's own roots of unity weighted by its lower defects: **solutions are isolated.**

**54 · The tree factorization** `[P]` Peeling carry words level by level,
> `E_T(z) = ∏_b D_{U^b}(A_b)`,  `A_0 = z`,  `A_b = −z^{2^b}`

— **a configuration is its Merkle tree of carry words**, canonically (`T ↔ (U⁰, U¹, …)`, pair-free
per level, nested-disjoint, `m = Σ_b 2^b|U^b|`; reconstruction by full preimages, no gauge). All
symmetries act level-wise; the strata are the carry profiles.

**55 · Commit and verify** `[P]` The stream `e_1 → e_m` runs **leaf to root**: `e_1` is the sum
(the shallowest mix), `e_m` the product — the hash of all leaves. *The horizon is the Merkle
root.*
- **Building = origin → horizon.** The prover's direction: free, enumerative; the attack lives
  here natively (item 48). **Families are the builder's count.**
- **Verifying = horizon → origin.** Rigid, quantized, deterministic up to listed units — greedy
  `𝔮`-adic reconstruction, i.e. **Hensel lifting**, possible because the ultrametric is
  **carry-free** (item 43). **Images are the verifier's resolution.**

Hence the certificate is a **positional numeral** of its configuration in the two-radix system
`(2, ε)`, and faithfulness of that numeral = uniqueness of expansion = **unit diagonals along the
Newton polygon**, with the exceptions being the finite **dual-numeral** list at polygon ties. The
`α`-twist of item 40 removes the universal kernel: the joint derivative rows `(Φ_a, α_aΦ_a)` can
be fully nondegenerate on the sign directions, leaving the rotation orbit as the only unavoidable
branching.

**All rungs are equally rigid** — the per-level structure is one self-similar object. What varies
with the pencil is **path length**: the family depth (trailing ones of `j` — the descent runs
while `j` stays odd) and the certificate's fold depth and orientation. **The pencil ladder is a
Merkle tree with certificates exposed at every internal level**: internal certificates walk short
paths and quantize; the middle pencil is the **root certificate**, the full-depth path.
`[M]` the measured image profile at `n = 32` is exactly this shape, from `3280` (leaf-side
certificate = the ladder) to `16` (root-side certificate = one grain coset).

**56 · Verification has a formula** `[P]` With `V_T(x) = V_{P̄}(x²)·D_U(x)` and the polyphase split
`D_U(x) = A(x²) + x·B(x²)`, the syndrome splits by parity into two level-down syndromes of derived
words: one verification level **is** the matrix
> `M_U = [[A, yB], [B, A]]` acting on `(f_e, f_o)`, with **`det M_U = A² − yB² = V_{Ū}(y)`** —

the folded carry word's own locator (`y = x²`; the modulus folds, `x^n − 1 = y^h − 1`). Full
verification is the telescoping product `∏_b M_{U_b}` down the tower — **one self-similar transfer
matrix**, its entries the carry words' polyphase components; the rung-halving schedule falls out
word-side. **Rigidity is `det ≠ 0`**: each level is invertible exactly away from its carry
support, the inverse divides by the carry locator, and therefore **the exception list is the pole
set of the inverse chain**. As engineering: the fold tower is a **two-channel FIR filter bank**
whose filters are the carry words, and *binding is perfect reconstruction up to the listed poles*.
FRI's own `f₁ = f_e + βf_o` is the `(1,β)`-specialization: protocol soundness and this census are
cokernel statements about one object.

**57 · The rates** `[P]` The rate is how many cells the horizon fold merges: at `ρ = 2^{−τ}` the
fold `x ↦ x^{2^τ}` merges `μ_{2^τ}`-cosets onto the interpolation horizon (`n/2^τ = κ`). A full
rate-cell contributes `1 − (uz)^{2^τ}`, so the general-rate antipodal stratum is `E_T ∈ 𝔽[z^{2^τ}]`
(item 49 is `τ = 1`) and the grading, class equation and census machinery generalize with cell
group `μ_{2^τ}`. Parametrically, `m = 2^k − 2^{k−τ} − 2^b` has binary `(1^{τ−1})·0·(1^{k−τ−b−1})·(0^b)`
— two one-runs split by the **wall** at the rate's bit, with the rung's trailing zeros — so item
23's survivor law reads: `ℱ_j ≠ ∅` requires `j ≢ 0 (mod 2^b)` **or** the wall bit set. The
structural answer point is `a = 1/ρ` (one full rate-cell spared, folding to rung 1 downstairs);
rate `1/2` is canonical because its rate-cell is the antipodal pair, i.e. its cell group is the
centre.

**57a · The Pascal rule per rate, and the gasket** `[P + M]` The zero-bits of `m` are exactly the
**wall** (bit `k−τ`) and the **rung's trailing zeros** (bits `0…b−1`), so
> alive ⟺ `j` has the wall bit set **or** `j ≢ 0 (mod 2^b)`, dead fraction `= 1/(2^{b+1}(1−ρ))`:

`1/2` at rate ½ (a single parity class — the wall lies above `j`'s range), `1/3` at ¼, `2/7` at ⅛,
`4/15` at 1/16, each of the latter a **union** of two conditions — a two-scale pattern, not a parity
class. `[M]` exact at rates ½ and ¼ to `n = 256`. **The digital kill is strongest exactly at rate
½** — a third independent reason that rate is canonical. Pascal mod 2's 3-branch recursion
(`C(2a,2b) ≡ C(2a+1,2b) ≡ C(2a+1,2b+1) ≡ C(a,b)`, `C(2a,2b+1) ≡ 0`) makes **`m` even, `j` odd the
one branch that never dies**: *the answer point sits on the gasket's free branch.* And since the
XOR layer is Rule 60 at scale `2^b` with composite **rank 1** (47c), all census mass comes from the
carry layer — **the census is a count of carry patterns**, with Kummer as the carries↔valuations
dictionary (the polygon's ruler sequence `ℓ − v₂(j−ν)`, item 21). ⟨R464⟩

**57b · The telescope's law, and the drift reduced to a bounded target** `[M]` The root-side
telescope (48b⁗) now has four links, `J = 4,\ 20,\ 2004,\ 66{,}581{,}060` (the last computed
exactly over all `C(32,15) = 565{,}722{,}720` subsets), fitting
> `J(M) ≈ 2^M/(2M)` within 2%, i.e. `J/\text{crystal} ≈ 0.63/\sqrt M`.

**The minimal-stratum image is a `1/\sqrt M` fraction of the crystal** — shrinking (17.5% → 11.8%),
so it is *not* the source of the census drift. At the instance it is `2^{119.98}`, leaving the
**non-minimal strata a budget of exactly `2^{7.0}`**; their measured weight is `2^{0.85}` at
`n = 16` and `2^{2.99}` at `n = 32`. So the answer point turns on one bounded question — *is the
non-minimal weight below `128×`?* — rather than on an asymptotic. ⟨R464⟩

**58 · The census, the budget, and the walls** `[P for the accounting; identity-only]` Safety at a
radius requires `|Bad| ≤ ε*|𝔽| = 2^A` for every line. By item 7 the census is an **image** count,
and by items 54–56 it is a **reconstruction count**:
> `#Bad = #{trees mod the tower's symmetries} + (dual corrections)`,

with the two horns of item 31 supplying its shape — asymmetric strata pay digit-bits (the kernel
law), symmetric strata pay quotient dimension (item 52: their image is a smaller instance's
census) — and both horns renormalization-closed, so the count telescopes down the tower with the
antipodal scale `X := log₂ C(h, m/2) = (n/2)H(ρ) − ½log₂(πnρ(1−ρ)) + o(1)` as its leading term.
The instance question is then four inequalities in `(n, ρ, Q, E)`:
```
collapse      log₂C(n, κ+a) < Q                ε_pg = ε_ca                      (item 13)
census        log₂C(h, m/2) ≤ A                safety at rung a conceivable
attack        log₂[C(n, κ+1)/n] > A + 1        rung 1 killed, unconditionally   (item 48)
cleanness     (n/4)·log₂(n/4) ≤ Q              no accident, unconditionally     (item 61)
```
Three consequences:
- **The octave.** Rung 2 is the answer exactly on `n_min(A) < n ≤ n_max(A)` (the attack and census
  edges), and eliminating `A` gives `n_max < 2n_min`: **the band contains at most one power of
  two** — for given `(Q, E, ρ)` there is essentially one live length.
- **The calibration.** To leading order the collapse and census walls coincide exactly when
  `E = Q/2`: that calibration is where the two walls bind together, below it the census binds
  first and above it the collapse — *the challenge's own parameters, derived*.
- **The cliff.** Safety is **not** robust in `n`: at twice the census wall the antipodal pencil's
  image alone exceeds the allowance, so the statement is outright false there. **A margin of `x`
  bits is a distance `Δn` to a cliff — any argument that proves safety robustly in `n` is wrong.**
  A free correctness test for every candidate proof.

---

## Part V — The field

**59 · The reduction principle** `[P]` Every condition in Parts II–IV is `ℤ[ζ_n]`-polynomial, so
the mod-`𝔭` bad set is the faithful reduction of a characteristic-zero, **domain-only** object,
together with *accidents* — and an accident is exactly a failure of injectivity. **Capacity is a
domain invariant whenever accidents are absent.**

**60 · Characteristic zero is a theorem** `[P]` `ker(ℤ[x]/(x^n−1) ↠ R) = (x^h+1)`, so a pair-free
ternary vector never vanishes and distinct pair-free cores have distinct sums: **accidents are a
purely modular phenomenon.**

**61 · The weight floor** `[P]` By cubicity (item 16), a ternary vector of weight `w` has
`‖·‖² = hw`; AM–GM on `∏_σ|σ(x)|² ≥ N(𝔭)² = p²` gives
> `w ≥ p^{2/h} = p^{4/n}` — **no accident at all once `p > (n/4)^{n/4}`.**

Its equality case is spectral flatness, so the norm route is saturated: the residual deficit is
structural, not a missing trick.

**62 · The accident is one decidable question** `[D]`
> `TIV(n, 𝔭)`: does `𝔭` contain a nonzero `{0, ±1}` vector of weight `≤ n/4` in the power basis?
> Prime-intrinsic form: `p ∤ Res(x^h + 1, ε(x))` for every such `ε`.

`TIV ∈ NP`; cleanness is its negation. It is **Ring-SIS** — one short element of a rank-1 ideal —
**not NTRU**, so neither overstretched-NTRU nor CDPR-style ideal-SVP attacks transfer. (FRI needs
`n | p−1`; SWIFFT needs `q ≡ 1 mod 2n`: the same condition — which is why proximity at capacity
and lattice cryptography meet at all.) **Nothing is assumed hard; something is asked to be
absent** — and in the regime of interest the ternary ball is smaller than `p`, so absence is
generic, and for a fixed instance **decidable**. Compute it; never average over primes.

**63 · The rigidity-free place** `[P]` `p ≡ 1 (mod n)` ⟺ Frobenius acts trivially on `μ_n` ⟺ the
mod-`p` place has **no Galois rigidity**: the mechanism that classifies characteristic zero (item
32) is structurally absent exactly at the admissible primes. **The FRI condition is maximal
rigidity loss, so per-instance certification is forced, not a concession** — a
clean-for-all-admissible-`p` theorem cannot come from Galois structure, only from size (item 61)
or computation.

**64 · The flatness rigidity is classical on this domain** `[P mod cited classical inputs]` At
`n = 2^k` the circulant-Hadamard-type rigidity is a five-step corollary of the chain's own
mechanisms: (i) one Galois-invariant, self-conjugate prime above 2 forces every Fourier
coefficient of a flat `±1` vector to generate the same ideal; (ii) **Galois permutes frequencies**
(`σ_a(v̂(r)) = v̂(ar)`), so spectral flatness *is* place-flatness of the ratios; (iii) **Kronecker**
— an algebraic integer all of whose conjugates have absolute value 1 is a root of unity — makes
the spectrum a torsion phase; (iv) `v̂(0) ∈ ℤ` with `|v̂(0)| = √n` forces `n` square; (v) binary
values force a quadratic phase, a Gauss sum with values in `μ_4`, leaving only `n = 4`. For the
*near*-flat regime the quantitative form is available because `ℚ(ζ_n)` is **abelian**: non-torsion
elements of abelian extensions have absolute height bounded below by an absolute constant
(Amoroso–Dvornicich). And the floor's exact equality case dies by integrality alone
(`p^{2/h} ∉ ℤ`). *(General `n` is hard for the reason item 32 gives: no unique self-conjugate
prime, no clean frequency orbit.)*

**65 · The assumption ledger** `[P as audit]` The chain contains **no computational-hardness
assumption and no conjecture-conditional step**. Every `[P]` is unconditional; the deep inputs are
classical (Kronecker, Lucas, Newton, the class equation, the product formula, MacWilliams,
Amoroso–Dvornicich). Consequently the chain's incompleteness is **open work, not open
assumptions**, and the binding of item 56 would be **information-theoretic**: a hash Merkle
commitment is only computationally binding, whereas collisions beyond the listed units here do
not exist rather than being hard to find.

---

## Part VI — The theorems

**66 · Theorem A (the attack).** *Unconditional; every rate; every field containing `μ_n`; no
genericity, no prime condition.* If `C(n, κ+1)/n > 2^{A+1}` and `E ≥ log₂κ + 2`, then
> `δ*_mca ≤ 1 − (κ+2)/n` and `δ*_list ≤ 1 − (κ+2)/n`

— the capacity is at rung `≥ 2`. *(Items 48, 3.)* At the challenge menu the hypotheses hold with
room; at `(n, ρ, Q, E) = (256, ½, 255, 128)` the list census is `2^{243.7}` against an allowance
below `2^{128}`.

**67 · Theorem B (safety, at the answer point).** *Modulo the census law (item 68) and cleanness
(item 62), in the band of item 58:*
> `δ*_mca = 1 − ρ − a^*/n` — **a domain invariant**, with no arithmetic input beyond cleanness,
> where `a^*` is the least admissible rung whose census fits the allowance.

**Exact safety identity, and the direction of the census law.** For a binomial line the bad set
*is* the certificate's image, so
> `|Bad| = |ℱ_j| / ⟨fibre⟩` **exactly**, with `⟨fibre⟩ = g·μ`, `g = gcd(j+1,n)` from equivariance
> (item 27) and `μ` the excess collapse.

Hence **safety is a lower bound on fibres, not an upper bound**: if fibres were *exactly* the
symmetry orbits ("binding"), then `|Bad| = |ℱ_j|/g` exactly — an evaluation, and an **attack**
whenever it exceeds the allowance. But abundance is *not* the replacement target either: it holds
only where the family is large. The operative statement is the **stratified** one (item 67a), whose
understood mechanism on the antipodal stratum is `cert(T) = ±e_{(j+1)/2}(πT)` — *the certificate
factors through the fold*, so all configurations with a common folded image collide. Identically,
> `log₂(|Bad|/X) = log₂(|ℱ_j|/X) − log₂ g − log₂ μ`, `X = C(h, m/2)` the crystal,

so the answer point is rung 2 **iff** `μ` grows at the family's rate; otherwise the rung-2
binomial line is an explicit unconditional attack and the answer moves to a higher rung, where
cell-closure makes the census a level-`b` object (`C(n/2^b, m/2^b)`-scale, falling by roughly a
square root per level). `[M]` exhaustive at 2-power orders `n = 16, 32`: family `+3.18` bits per
doubling, `g` `+1.00`, `μ` `+1.06`, so the image drifts `+1.11` bits over the crystal — two clean
points, flat-trend readings at non-2-power orders being inadmissible by item 32. **The answer
point is therefore bracketed, not pinned**, and the deciding computation is the middle-pencil
image at the next 2-power. ⟨R453⟩

Numerically at `(256, ½, 255, 128)`: the antipodal scale is `X = 124.15` against `A = 127`, the
collapse wall `251.63 < 255`, the band `(≈139, 261]` containing the single power of two `256`, and
the cliff at `n ≈ 512`, where the antipodal pencil's image alone exceeds the allowance and safety
at this radius is **false**. Under the drift of R453 the rung-2 image extrapolates to `≈ 2^{128}`,
one bit over the allowance; the independent crystal-*image* route of item 67a gives `2^{129.4}`
(ratio `|Bad|/\text{image}(t{=}0) = 2^{0}, 2^{0.85}, 2^{2.99}` at `n = 8,16,32`). **Both readings
put rung 2 over the allowance**, so the rung-2 line is an attack at the instance and `a^* ≥ 3`; the
fallback rungs are safe with room (rung 4: census `2^{60.6}`, ladder `2^{49.7}`). The instance's
answer is therefore the middle of the three adjacent grid points the chain had bracketed,
`(n−κ−3)/n`, pending the rung-3 census — where a *lossy* bound suffices.

**67a · The census is stratified, and the strata are the widths** `[P + M]` *(the operative form of
the census law; supersedes the global "abundance" reading)* Grade the family by the carry index
`t = m/2 − #\{\text{full cells}\}` (item 36). Since
`E_T(z) = \big(Σ_r(−1)^re_r(πP)z^{2r}\big)·D_U(z)` with `|U| = 2t`, matching parities gives
> **parity separation**: for odd `j` the family condition `[z^j]` involves **only the odd**
> `e_i(U)`, the certificate `[z^{j+1}]` **only the even** ones.

Hence *stratum `t` at order `n` is the width-`t` banded problem (items 29–30) at order `n/2`*, with
`q` = the odd half of `D_U`, and the census is the single inequality
> `|Bad| ≤ Σ_t |ℱ^{(t)}|/\text{fibre}(t)`, `\text{fibre}` **decreasing** in `t`, the family peaked in the middle.

Three regimes, each with its own mechanism, `[M]` exact and exhaustive at `n = 8, 16, 32`:
- **`t = 0`** (width 0, no condition): `cert = ±e_{(j+1)/2}(πT)`, so the image is the
  *unconditioned* level-down image — `4, 20, 2004` `[M]`, independently reproduced at level `n/2`.
- **`t = 1`** (width 1, the band is a **unit** and divides out) `[P]`:
  `e_j(T) = 0 ⟺ e_{(j−1)/2}(πP) = 0` and then `cert = e_{(j+1)/2}(πP)` — *verbatim the rung-2
  middle pencil at order `n/2`*. With `f = h − m/2 + 1` free cells,
  > `|ℱ^{(1)}_n| = 4\binom f2|ℱ_{n/2}|`, `\text{image}(t{=}1)_n = \text{Bad}_{n/2}` **as sets**, `\text{fibre}(1)_n = 4\binom f2\text{fibre}_{n/2}`.

  `[M]` exact at both orders (`240`, `70{,}560`; `4`, `36` verified as literal sets under
  `y ↦ x²`; `60.000`, `1960.000`). **This is the abundance mechanism with nothing left over: the
  free placement of the unpaired pair is invisible to the certificate because the only thing either
  functional sees of `U` is a unit.** The recursion *contracts* — the self-similar stratum
  contributes `2` of `15900` per mille.
- **`t ≥ 2`** (width ≥ 2, the band **couples** level-down coefficients): fibre falls to `g`
  **exactly** at the width attractor (`8.68 → 8.18 → 8.000` at `n = 32`), and the top stratum is
  **empty** (item 60). There is no abundance here and there cannot be: those strata need a
  **family** bound, not a fibre bound.

`[M]` the deep strata `t ≥ 4` hold 8.4 % of the family but **44.9 % of the bad set**, the crystal
1.6 % and 12.6 %: **the census is dominated by the strata where the certificate is rigid.** So the
two horns of item 31 are not alternatives — they are the two ends of this grading, and the open
region is the intermediate widths. ⟨R470⟩

**68 · The collision law** `[O]` *The one open mathematical statement.*
> **At every width, either the band divides out (and the level-down family is the whole content) or
> it separates the level-down coefficients (and the fibre is the symmetry orbit alone)** — the fold,
> used as a commitment, is binding modulo its own symmetry groupoid *exactly where its band is
> non-degenerate*, and blind exactly where the band is a unit.

The width-0 and width-1 cases are proved (item 67a); the residue is **width ≥ 2**, i.e. one
level down from where it appears. Equivalently, in the earlier formulation: every kernel vector and
every certificate collision of the tree product's window functionals is generated by the tower's
symmetries and level-down ties.

**Its most economical form** `[P for the reduction]` Let `ν(U) = (e_1,e_3,…,e_{2t−1})(U)` and
`η(U) = (e_0,e_2,…,e_{2t})(U)` be the carry word's two polyphase halves (= its sign and trivial
isotypic components for the deck group of the fold's double cover), and `w(P)` the level-down window
`\big((−1)^{(j−i)/2}e_{(j−i)/2}(πP)\big)_{i\ \mathrm{odd}}`. Then item 67a is exactly
> **family** `⟨ν(U), w(P)⟩ = 0`;  **certificate** `cert = e_{(j+1)/2}(πP) + ⟨η(U)_{≥2}, w(P)⟩`,

so `ℱ^{(t)}` is the classical **incidence variety** in `ℙ^{t−1}×(ℙ^{t−1})^∨` and `Bad^{(t)}` is the
image of one functional on it. At `t = 1` the ambient is `ℙ⁰`, orthogonality forces the base datum to
vanish, and the correction dies with it — item 67a's theorem is the *degenerate case of the
incidence*. For `t ≥ 2` the constrained window is a `(t−1)`-plane, and the whole open census is
> *how far does `⟨η(U), w⟩` move as `w` ranges over `ν(U)^⊥`?* — equivalently, since
> `D_U(z) = η_U(z²) + zν_U(z²)` with `\det[[η,yν],[ν,η]] = V_{\bar U}(y)` (item 56): **how much can
> the even half of a carry word vary with its odd half pinned** — one Pell/continued-fraction step.

This is not a count, so no vacuity theorem (item 15′) touches it. ⟨R471⟩

**And the obstruction has a degree** `[P]` `(R473)` Writing `D_U(X) = A(X²) + XB(X²)` for the
half-used part, the polyphase halves of the full locator are `V_{πP}·A` and `V_{πP}·B`, so the
condition rides `B` and the certificate rides `A`; one level of descent transports the window pair by
`M_{U′} = [[A′, zB′],[B′, A′]]` (item 56's matrix), so the tower is the single product `∏_b M_{U_b}`.
With `|U| = 2t`: `deg A = t`, **`deg B = t − 1`**, `A² − yB² = V_{ar U}`. Hence
> `t = 1`: `B` is a **unit**, the condition *is* the level-down condition, and
> `cert = u₁u₂·(	ext{level-down cert})` — item 67a's theorem in two lines, with the leftover a unit
> that grain absorbs (which is why the image was the level-down bad set *as a set*).
> `t ≥ 2`: `deg B = t−1 ≥ 1`, and the free ratio that stalls the reduction is a **root of `B`**, at
> which `V_{ar U}` takes a **square** value.

**Rigidity is uniform in form at every level; only the number of poles, `t−1`, grows.** The pole
budget `Σ_b(t_b−1)` is linear in `m` while the census is `≈2^m`, so the poles *are* the census: the
open item is **the cost of one pole**, and no bound loose by a constant per pole can survive.

**The cost of one pole, paid** `[P + M 10/10]` `(R474)` Three facts about the half-used part `U`
(`|U| = 2t`, no two elements antipodal): `D_U` is **self-inversive** (`|u| = 1` and `σ_{−1}` is
Galois), so every root of `B` is on the unit circle at every place — the poles are automatically
flat; `ε_1(U) ≠ 0` always, since minimal vanishing sums here are antipodal pairs (item 47a) and `U`
has none; and `v_𝔮` is Galois-invariant, `𝔮` being the unique prime over 2. Hence at `t = 2` the
condition `ε_1W_{ρ−1} = −ε_4σ_{−1}(ε_1)W_ρ` gives, on taking `v_𝔮`, the **cancellation of `ε_1`**:
> ### `v(W_{ρ−1}) = v(W_ρ)`, so by the digital theorem the stratum is **empty** unless `C(p,k) ≡ C(p,k+1) (mod 2)`, `p = (m−4)/2`, `k = (j−3)/2`;
> ### and at `t = 1`, where `B` is a nonzero **constant**, the stratum is **empty** whenever `C(p′,k′)` is odd, `p′ = (m−2)/2`, `k′ = (j−1)/2`.

Both are *descend one level, then apply Lucas*. `[M]` exhaustive: 7/7 pencils at `n = 32`, 3/3 at
`n = 16`, at both widths. Measured beyond: `\max\{t : ℱ_j^{(t)} ≠ ∅\} = 2^{τ(j)} − 2` with `τ(j)` the
trailing ones of `j` (C18's invariant, made sharp). **Since `ε_mca` is a maximum over lines, not a
sum, the census is therefore decided by the single pencil of greatest depth — the all-ones index,
the equator.** The open item is the mixtures at *one* pencil.

**And that pencil is not a special rung — it is a fixed point** `[P + M]` `(R475)` The condition is
an equality of **ideals**, `(ε_1)(W_{ρ−1}) = σ_{−1}((ε_1))(W_ρ)`, giving `v_𝔭` equality at *every
self-conjugate prime* and `N(W_{ρ−1}) = N(W_ρ)` as integers; and with `𝔞,𝔟` the coprime parts,
`𝔟 | (ε_1)`, `𝔞 | σ_{−1}((ε_1))` — the discrepancy divides an ideal generated by a **sum of four
roots of unity** (the Ring-SIS/TIV object, here constraining the adversary). Since `W` is
self-inversive, `N(W_i) = N(W_{p−i})`, so the norm constraint is **automatic exactly at
`2ρ = p+t−1`** — the reciprocity fixed point. There the condition instead reads
`Z = −μσ_{−1}(Z)` for `Z = ε_1W_{ρ−1}` and a root of unity `μ`: membership in the `−1`-eigenspace of
a twisted conjugation, of dimension exactly `φ(n)/2`.
> **Off the fixed point a pencil pays in norm; at the fixed point it pays in dimension — half of it.**

`[M]` exact at `n = 32`: 299,648 at the fixed point, 6,528 at distance 2 (all with `e_1` a unit, 0
exceptions), 0 elsewhere.

**And both are shadows of one telescope** `[P + M]` `(R476)` Iterating the factorization to the
singularity gives `V_T(X) = ∏_b D_{U_b}(X^{2^b})` (hence `m = Σ_b2^b|U_b|`), so
> `[X^d]V_T = Σ_{d=Σ_b2^bd_b,\ 0≤d_b≤|U_b|}∏_b(−1)^{d_b}e_{d_b}(U_b)`,

with the condition at depth `d = m−j` and the certificate at depth `d−1` **for every pencil alike**:
no index is distinguished, and the fixed-point dichotomy above is what that formula looks like when
the descent is truncated at level 1. Mod `𝔮` the product collapses to `(1+X)^m`, so the first digit
kills only even `j` and **all pencil-separation lives from the second digit onward**. One descent
sends the readout index `j ↦ (j−1)/2`, so the readout survives exactly `τ(j)` descents (`τ` = trailing
ones) and dies when `C(p_b, j_b)` is odd — giving item 67a's depth law `max t = 2^{τ(j)} − 2` from a
**single move iterated**. *The equator is not a special rung; it is the index that survives the most
iterations.*

Its differential form is the sign-kernel statement (items 37–41), its integral form the collision
statement (items 47, 55–56); the list challenge's analogue is the same law with more windows.
Elementary form, with no combinatorics: **(E1) separation** — the certificate's Newton polygon
separates tree levels except on the valuation-neutral locus, where the first discrepancy survives
to the root (items 42–43); **(E2) Kronecker** `[P]` — the 2-move, the `ε`-move and cell moves each
cost at their own place, while **only rotations cost nothing anywhere**, since the only units of
`ℤ[ζ]` flat at every archimedean place are roots of unity: *symmetries are exactly the
valuation-neutral moves, and binding is the product formula*; **(E3) recursion** — every tie
mechanism renormalizes (items 30, 49, 52, 33), so the census obeys a closed recursion
`census(n) = orbit-count(n) + f(census(n/2))` and the exception list is **generated, never
enumerated**.

Status of its parts: `[P]` E2, and the base cases — `t = 1` (item 37), the deep-stratum readout
(items 45–46); `[M]` at `n = 32` every certificate class is rotation-closed, the deepest strata
are exactly collision-free modulo rotation, and every excess is a whole orbit unit with small
multiplicity; the remaining content is **the forcing** (item 69).

**68a · The collision cascade** `[P]` For colliding `T ≠ T′` with `ε = 1_T − 1_{T′}`, expanding
`x^c = (1+u)^c` exactly gives `e_j(T) − e_j(T′) = Σ_l Λ_l(j)u^l` with
`Λ_l(j) = Σ_{|B|=j} C(σ(B),l)` differenced (`σ(B)` = address sum). `Λ_0 = 0` by the digital
theorem, and since `v_𝔮(2) = h` the leading digit is the first odd `Λ_l`, so **a collision forces
`Λ_l(j) ≡ Λ_l(j+1) ≡ 0 (mod 2)` for every `l < h`** — `2h` exact parity conditions, with
> `Λ_l(j) ≡ Σ_{t≤\min(l,j)} C(m−t, j−t)·Δν_{l,t} (mod 2)`,

`Δν_{l,t}` the degree-`t` address-invariant differences: the level-`L` digit polynomial is
`Σ_{t≤L} Δν_t z^t(1+z)^{m−t}` and **the binomial rows `C(m−t,j−t)` are the gate.**

**68b · Level 1: the forcing theorem** `[P + M]` Only `t = 1` contributes at `l = 1`, with
`Δν_{1,1} = Σ_c ε_c c =: Δσ`, so `δ₁(z) = Δσ·z(1+z)^{m−1}` and
> **`Δσ·C(m−1, j−1) ≡ Δσ·C(m−1, j) ≡ 0 (mod 2)`** — where the gate is odd, every collision has
> **even address-sum difference**.

At rate `1/2` the gate is odd exactly for `j ≡ 1 (mod 4)`. `[M]` exhaustive at `n = 32`: **0 odd
`Δσ` in 25,952 pairs where the gate is open**; 297,438 of 756,436 (39%) where it is closed — the
gate is the exact boundary. At the crystal pencil the rows are even for every `t < j*` and odd at
`t = j*` (`n = 16…128`): **the cascade is silent until level `j*`**, then reads one condition per
level on the degree-`j*` invariant — the anchor-transport obstruction, quantified.

**68c · The cap, and the residue** `[P; then O]` `𝔮` is the unique Galois-stable prime above 2, so
`v_2(N(α)) = v_𝔮(α)`, while `|σ(ε(x))| ≤ w(ε)` everywhere; hence for `ε(x) ≠ 0`
> **`v_𝔮(ε(x)) ≤ h·log₂ w(ε)`** — the cascade cannot run deeper without `ε(x) = 0` **exactly**,

and exact vanishing is a ternary vanishing sum of roots of unity: `ε` is antipodally symmetric
(kernel `(x^h+1)`), whence the difference descends (item 32) and the argument repeats one level
down. **Forcing = cascade → gate → cap → exact vanishing → classification → descent**, and its
residue is one finite question: *is `ε ↦ (Λ_l(j), Λ_l(j+1))_{l<h}` injective over `𝔽₂` modulo the
tower's symmetries?* — `2h ≈ n` conditions against `≤ 2m ≈ n` unknowns, overdetermined at parity,
with the rotation orbit as the expected kernel. Elementary restatement, no rings: *if two
`m`-subsets of `ℤ/2^k` have antipodally balanced `j`- and `(j+1)`-subset-sum count differences,
they differ by a rotation (or a listed symmetry).*

**69 · What remains.**
```
THE CENSUS    [O]  ONE lossy counting statement, now confined to ONE stratum class: bound the
                   WIDE-STRATUM SPREAD (t > a−2 in item 48b‴) by poly(n) times the level-down
                   image.  Everything else is proved: the level-down certificate and parity law
                   (48b′), rank-maximality and the codimension law (48b″), the product form,
                   the coset structure and TOTAL collapse at the square strata (48b‴), the
                   width law (30), the strata (49).
                   At an odd rung this target carries ~60 bits of head-room, so LOSSY SUFFICES.
                   (The rung-2 reading demanded near-exactness; that demand was its own.)
                   The former "forcing/binding" formulation is superseded: binding is an
                   attack statement (item 67), and the collision cascade of 68a–68c bounds
                   fibres from the wrong side for safety.  It remains the right tool for the
                   ATTACK half and for the list side.
THE CERTIFICATE    cleanness at the named prime (item 62) — a finite computation, forced to be
                   per-instance by item 63; unconditional above the floor (item 61).
THE MENU      [O]  the intermediate-rung attack: at rates below 1/2 every non-dyadic rung in the
                   bracket of item 57 must be attacked so the answer sits at the bracket's top.
THE LIST SIDE [O]  the universal half for every word (not only the monomial family) and every
                   interleaving degree — the same law with more windows (items 29, 33); MCA needs
                   no separate degree, being exactly interleaving-invariant.
```

**Sufficiency, once:** `[the forcing] + [the certificate] ⟹` Theorem B and Theorem C at rate
`1/2` at a named instance; `+ [the menu] ⟹` the full rate menu; `+ [the list side] ⟹` the second
grand challenge.

---

## The audit, in five lines

- **Correct.** Every item is proved in the scope stated, except item 68's forcing and the three
  peripheral items of 69; `[P₀]` items are fenced against the prime by Part II's preamble; the
  four vacuity results are stated as theorems, not apologies.
- **Cohesive.** One lemma (subtraction) drives every reduction — including the digit calculus,
  which is that lemma applied to antipodal moves; one dictionary (the locator) turns certification
  into symmetric functions; one map (the fold) drives every descent, and is derived rather than
  posited; one integer (the rung) is simultaneously codimension, spectral gap, untouched cells,
  and the fold's fixed point. Nothing else is used anywhere.
- **Necessary.** The answer point is forced three independent ways (items 12, 24, 50) and pinned
  from above by item 66; each face of smoothness (item 16) powers a third of the chain and breaks
  a named step if dropped; item 15 is what forces the identity-only method; item 63 makes the
  per-instance treatment of the prime forced rather than chosen; the open items are exactly the
  difference between the proved "at most" and the sought "exactly".
- **Sufficient.** Items 1–65 give Theorem A outright and Theorem B modulo item 68's forcing and
  item 62's certificate, with the cascade of item 69 stated once.
- **Non-vacuous.** The pigeonhole is *provably* vacuous and overlap counting *provably* vacuous at
  every rate, so nothing here is a repackaged triviality; the radius is attained by an explicit
  unconditional attack; the antipodal stratum is nonempty and exactly realized; the band is
  nonempty and holds one length; the cliff is a built-in falsifier.

**The prize is not proved.** Its remaining mathematics is one forcing statement whose rigidity is
classical; its remaining arithmetic is one finite computation.

---

## Concordance

Paper items ↦ `CHAIN.md` ids (ledger of record, with per-item provenance and the measurement log)
↦ round notes (derivations).

| paper | CHAIN | notes |
|---|---|---|
| 1–15 | A1–A18 | `paper-decoding-capacity/part1` |
| 16 | C19 | R434 |
| 17–20 | B1–B5 | R417, LANDING_DIGITAL |
| 21–25 | B29, B9, B10, B11, B12 | R418, R426, R433 |
| 26–28 | B6, B7, B8 | R431 |
| 29–31 | B30, B31, B32 | R433 |
| 32–33 | B27, B28, B57 | R431, R445 |
| 34 | B56 | R444 |
| 35–41 | B33, B13, B34, B35, B38, B51, B40 | R431, R433, R439 |
| 42–44 | B36, B42, B52, B53 | R431, R434, R440, R441 |
| 45–47 | B49, B50, B48 | R438, R439, R440 |
| 48 | C6 | R372, `part2`/`part3` |
| 49–53 | B13–B19, B43, B44, B25 | R429, R430, R435 |
| 54–56 | B45, B55, B59, B61 | R437, R443, R447, R449 |
| 57 | C18 | R433, R435 |
| 58 | C7–C13 | R424, R435, R442 |
| 59–63 | C1–C5, C17 | R405, R404, R413, R431 |
| 64–65 | C21, C20 | R450, R451 |
| 66–69 | C16, B46, B60, O-list | R437, R442, R448 |
| 67a | B62–B64 | R470 |
| 67a, 68 | B65, B66 | R471 |
| 68 | B67 | R473 |
| 68 | B68, B69 | R474 |
| 68 | B70 | R475 |
| 68 | B71 | R476 |
| 68 | B72, B73, B74 | R477 |
| 68 | B75, B76 | R478 |
| 15′ | B77 | R479 |
| 68 | B78 | R480 |
| 68 | B79 | R481 |
| 68, 15′ | B80 | R482 |
| 68 | B81, B82 | R483 |
| 57, 68 | B83, B84 | R484 |
| 57, 66, 67, 68 | B85, B86 | R485 |
| the spine | B87 | R486 |
| the kernel | B88 | R487 |
| rates | B89, B90 | R488 |
| parametric | B91 | R489 |
| the kernel | B92 | R490 |
| the kernel | B93 | R491 |
| the kernel | B94 | R492 |
| foundations | B95 | R493 |
| foundations | B96 | R494 |
| foundations | B97 | R495 |
| the kernel | B98 | R496 |
| the arch | B99 | R497 |
| the arch | B100 | R498 |
| the arch | B101 | R499 |
| the arch | B102 | R500 |
| the system | B103 | R501 |
| the theorem | B104 | R502 |
| the equation | B105 | R503 |
| the equation | B106 | R504 |
| the equation | B107 | R505 |
| the fold lemma | B108 | R506 |
| the fold lemma | B109 | R507 |
| the fold lemma | B110 | R508 |
| the fold lemma | B111 | R509 |
| capstone v2 | B112 | R510 |
| the fold lemma | B113 | R511 |
| the fold lemma | B114 | R512 |
| the law | B115 | R513 |
| the law | B116 | R514 |
| the step | B117 | R515 |
| the ladder | B118 | R516 |
| the gate | B119 | R517 |
| the proof | B120 | R517 |
| the principle | B121 | R518 |
| the base | B122 | R519 |
| the reframe | B123 | R520 |
| the splices | B124 | R521 |
| the audit | B125 | R522 |
| the collapse | B126 | R523 |
| the attack | B127 | R524 |
| the bridge | B128 | R525 |
| the section | B129 | R526 |
| the test | B130 | R527 |
| the residue | B131 | R528 |
| quantum scope | B132 | R529 |
| the FS hypothesis | B133 | R530 |
| the other vectors | B134 | R531 |
| the base, exact | B135 | R532 |
| the fold identity | B136 | R533 |
| prime accidents | B137 | R534 |
| the decomposition | B138 | R535 |
| the list half | B139 | R536 |
| the residue located | B140 | R537 |
| the meeting | B141 | R538 |
| the rigidity route | B142 | R539 |
| the residue's home | B143 | R540 |
| the horizon move | B144 | R541 |
| pinning the axis | B145 | R542 |
| the palindrome | B146 | R543 |
