# THE COMPLETE CHAIN

*The Proximity Prize (`LANDING.md` §1.1) as one theorem with two hypotheses. Parametric in
`(n, ρ, ε^*, |𝔽|)`; no enumeration anywhere in the argument; every step either proved in this
repository (with its section) or isolated as one of exactly two open inputs. **The prize is
not proved** — the two inputs are open. Written 2026-09-07, after NS1003 §§29–35.*

---

## 0. The object, in one line

Fix `n = 2^m`, `𝔽 ⊇ μ_n`, `𝒞 = RS[𝔽, μ_n, k]`, `ρ = k/n`. For an agreement level `k+a` write
`T ⊆ μ_n` for the complement of the agreement set, `t := |T| = n − k − a`, and

> **`E_T(X) := ∏_{s∈T}(1 + ζ^sX) = Σ_j e_j(T)X^j`**  — the **record polynomial** of `T`.

A line `ℓ = c_1 + γc_2` in the message space is **pierced** by `T` when the top `a−1` rows of the
syndrome window vanish; the last row is then the **certificate** `γ(T)`, a fixed `𝔽`-linear form in
the `e_j(T)`. Write `\mathrm{Cert}_a(ℓ) := \{γ(T) : T \text{ pierces } ℓ\}`.

**Everything below is about one map**, the *syndrome hash*
> **`H_a : \{t\text{-subsets of }μ_n\} → 𝔽^{a}, \qquad T ↦ (\text{records of }T\text{ in the window})`,**
and the prize is a **regularity statement** for it: how far from uniform can one fibre-and-coordinate
of `H_a` be? In cryptographic terms, `ε_{\mathrm{mca}}` *is* the collision advantage of `H_a`, safety
is *structure resistance* (only the expected inputs collide with zero), and the attack is *collision
resistance on the structured family* (the surviving inputs still spread the last coordinate).

---

## 1. `(E0)`: the prize is one functional `[P]` (NS1001 §6)

> **`ε_{\mathrm{mca}}\big(𝒞,\ 1−ρ−a/n\big) \;=\; \max_ℓ \frac{|\mathrm{Cert}_a(ℓ)|}{|𝔽|}`.**

Two-sided by construction: `δ^*` is determined by the rung `a^*` at which `\max_ℓ|\mathrm{Cert}_a(ℓ)|`
crosses `ε^*|𝔽|`, and

> **`δ^* = 1 − ρ − a^*/n`.**

So the whole problem is: *count the image of one linear form on the pierced family.* It splits into

| | **`(S)`** which `T` pierce | **`(C)`** how many distinct certificates they give |
|---|---|---|
| over `\barℚ` | §2 | §3 |
| over `𝔽_p` | `(K2)` | `(K2)` |

and **the attack is `(S)+(C)` for one explicit line, safety is `(S)+(C)` for every line.** `(E1)` and
`(E3)` of the old chain are the same theorem at two quantifiers; `(E2)`/`(E4)` are the bottom row.

---

## 2. `(S)` over `\barℚ`: piercing is a gap

By O026 §§116(e), 117(d), for a cyclotomic line `X^mE_D` at rung `a`,

> **`T` pierces `ℓ` `⟺` `E_{T⊎D}` has `a−1` consecutive vanishing coefficients** — a **gap** of length `L = a−1`.

A gap `e_{g+1} = ⋯ = e_{g+L} = 0` has four equivalent count-free forms (NS1003 §35). With
`A := E_T(−X)`, `B` its degree-`g` truncation, `A = B + X^{g+L+1}C`:

- **Wronskian.** `A'B − AB' = X^{g+L}[(g+L+1)CB + X(C'B−CB')]`, of degree exactly `k+g−1`; equivalently
  `φ = B/A` has a critical point of multiplicity `g+L` at the centre, and Riemann–Hurwitz closes exactly:
  `(g+L) + (k−L−1) + (k−g−1) = 2k−2`.
- **Prony.** `p_r(T) = Σ_{i≤g}α_i^{\,r}` for `1 ≤ r ≤ g+L`: the Fourier data of `T` on a window of length
  `g+L` is `g`-sparse.
- **Hankel.** `\mathrm{rank}\,(p_{a+b+1})_{0≤a,b<h} ≤ g` whenever `2h−1 ≤ g+L`.
- **Squeeze.** `E_T` is self-inversive, so the gap drags its mirror; once they meet (`2(g+L)+1 ≥ k`),
  `E_T = G + ω X^{k−g}G^*` and **`T` is a single full fibre of `ρ = X^{k−g}G^*/G`** — verbatim the
  block-locator pencil of NS1001 §20 / NS1002 §21.

What is **proved** about gaps, all of it parametric and count-free:

| statement | where |
|---|---|
| `L ≤ \mathrm{maxrun}(|T|)`; base-`M` recursion; **defect + gap `≤` period − 1**, sharp | NS1003 §30 |
| `p_j` lie on a rank-`g` recurrence; **no gap at index 1 or 2** for pair-free `T`; `|T| ≲ g^2`; at the prize a run cannot begin before index `544` | NS1003 §34 |
| the same bound on the **antipodal imbalance** `\mathcal E(T) = \tfrac12Σ_v(m_v−m_{v+n/2})^2 ≲ g^2` | NS1003 §34(f) |
| the `𝔭`-adic Newton polygon of a record **is** the `2`-adic distance profile of `T`; a unique minimiser certifies `e_j ≠ 0` | NS1003 §29 |
| Galois energy `\mathrm{mean}_u|e_j|^2 = R_j − R'_j`; **safety(2)** at every conductor | NS1003 §32 |
| the fold descent (`L ↦ ⌊L/2⌋`), and the quadratic one at constant `|T|` | NS1002 §27, NS1003 §32(d) |
| **extremal case:** `L = k−g−1`, `2g < k` `⟹` `T` is a full `μ_k`-coset (`k` a power of two) | NS1003 §35(d) |
| **block rigidity, affine branch**, at the prize parameters | NS1002 §24 |
| block rigidity, first branch, reduced to `s' ≠ 1` | NS1003 §33 |

What is **open** is one statement, `(K1)`, isolated in §4.

---

## 3. `(C)` over `\barℚ`: the census is a distinct-subset-sums count `[P]` (NS1003 §31)

For `T` a union of `μ_M`-cosets, `T = ⨆_{y∈Y}y\,μ_M`,
> `E_T(X) = ∏_{y∈Y}\big(1 − (−1)^My^MX^M\big)`, so `e_M(T) = ∓\,e_1(\widehat Y)`, `\widehat Y = Y^M ⊆ μ_N`, `N = n/M`.

**The certificate is a subset sum of roots of unity.** Lam–Leung (a vanishing `\{0,±1\}`-sum of `2`-power
roots of unity is antipodally balanced) evaluates the count exactly: the sum depends only on the ternary
state of each antipodal pair, so

> **`\#\{\text{distinct subset sums of }μ_N\} = 3^{N/2}`, and under the size constraint `|\widehat Y| = s` the rate imposes,
> `\mathrm{cen}(h,s) = Σ_{u ≥ d,\ u ≡ d\ (2)}\binom hu 2^{\,h−u}`, `h = N/2`, `d = |h−s|`.**

*This is where the `3` in every census of the campaign comes from.* `(C)` over `\barℚ` is **proved**.

---

## 4. The theorem, with its two hypotheses

> **`(K1)` (the `\barℚ` keystone).** *Let `T ⊂ ℤ/2^m` be fold-injective (no two elements antipodal). Then
> `e_j(T) ≠ 0` for every `j`.*
> Equivalently: among ordered pairs `(A,B)` of `j`-subsets of `T`, strictly more satisfy `ΣA = ΣB` than
> `ΣB − ΣA = 2^{m−1}`. Equivalently: every DFT minor of `ℤ/2^m` with fold-injective rows and
> interval-with-one-gap columns is nonzero — **Chebotarev's theorem moved to prime-power order**.

> **`(K2)` (the modular keystone).** *For the `h = n/2M` antipodal-pair representatives `y_1,…,y_h` of
> `μ_{n/M} ⊂ 𝔽_p`, the relation lattice `L = \{v ∈ ℤ^h : Σ v_iy_i ≡ 0 \bmod p\}` satisfies
> `\#\big(L ∩ [−2,2]^h\big) ≤ ε^{-1}`* — i.e. the certificate map is essentially injective mod `p`.
> At the prize: `h = 128`, `\det L = p ≈ 2^{254.857}`, budget `2^{68}`, expected `5^{128}/p ≈ 2^{42.4}`.

> **THEOREM (conditional).** *Assume `(K1)` and `(K2)`. Then for `𝒞 = RS[𝔽,μ_n,k]` on a smooth domain,*
> **`δ^*_𝒞 = 1 − ρ − a^*/n`, `a^* = 1 + \max\{\,2M = 2^{μ+1} : \mathrm{cen}\big(\tfrac n{2M},\ \tfrac{n−k−2M}{M}\big) > \tfrac nM·ε^*|𝔽|\,\}`,**
> *two-sided: the attack at every rung `< a^*` is the two-term line `x^{k+M} + εx^{n−M}` of O026 §115(b), and
> safety at every rung `≥ a^*` follows from `(K1)` through the descent of §2 and the count of §3.*

At `n = 2^{20}`, `ε^* = 2^{−128}`, `|𝔽| = r_{\mathrm{BLS12-381}} ≈ 2^{254.857}`:

| rate `ρ` | `1/2` | `1/4` | `1/8` | `1/16` |
|---|---|---|---|---|
| `a^*` | `8193` | `8193` | `8193` | `4097` |
| **`δ^*`** | **`0.4921865`** | **`0.7421865`** | **`0.8671865`** | **`0.9335928`** |
| Johnson `1−\sqrtρ` | `0.2929` | `0.5000` | `0.6464` | `0.7500` |

Every `δ^*` sits far above Johnson and within `a^*/n ≈ 2^{−7}` of capacity `1−ρ`, which answers [ABF26] §1.3's
headline question. The **attack half is unconditional over `\barℚ`** (§3, closed form, no enumeration) and needs
only `(K2)` over `𝔽_p`; the **safety half** needs `(K1)`.

---

## 5. Why `(K1)` is exactly one bit short

The elementary rigidity is *saturated by the subgroups, by exactly one*:

- Prony/Vandermonde closes the argument as soon as the window `g+L` reaches the number `m` of distinct
  nodes of `p_r(T) − Σα_i^r`; since `m ≥ k−g`, it needs `L ≥ k−2g`.
- The mirror symmetry forces `L ≤ k−2g−1`.

**Off by one — and the case of equality is precisely the coset (§35(d)).** That is the structural reason the
problem is hard: the subgroup families are the extremal configurations for spectral-sparsity uniqueness, and
no argument that does not see the `2`-adic arithmetic can separate them from a hypothetical impostor.

Three faces have been brought to bear and all three fail at the *same* place — the middle coefficient
`j ≈ k/2`, gap position `g ≈ \sqrt k`:

| face | tool | why it stops |
|---|---|---|
| ramified `(1−ζ)` | Newton polygon = `2`-adic distance profile (§29) | the leading coefficient is a **parity** count in `𝔽_2` and can be even |
| archimedean | Galois mean `= R_j − R'_j` (§32) | it is an **average**, not a pointwise bound |
| Turán / power sums | rank-`g` recurrence (§34) | the bound `k ≲ g^2` goes vacuous at `g ≈ \sqrt k` |

The standard short proof of Chebotarev at *prime* order (Frenkel) is the first of these, and it finishes only
because the residue field is `𝔽_p` with `p` large enough that a Vandermonde-type leading term cannot vanish.
**At `p = 2` that leading term is a parity count.** So the missing input is a *second-order Frenkel*: the next
`𝔭`-adic layer when the parity count is even — a Kummer-carry-corrected Vandermonde. §29(c)'s
`μ_i = \tfrac n2v_2\binom{k−i}{j−i} + v(\tilde e_i)` already carries the Kummer term; what is missing is the
layer-`2` leading coefficient.

---

## 5½. The smooth domain's own recursion (NS1003 §37)

The one structural property of a smooth domain the campaign had not used is the **radix-2 split**, as opposed to the
squaring fold. Split `T` by parity and set `S := T_e/2`, `U := (T_o−1)/2 ⊂ ℤ/(n/2)`. Then

> **`E_T(X) = E_S(X)\,E_U(ζX)`**  (the Cooley–Tukey butterfly at the level of record polynomials), and
> **`T` is fold-injective at `n` `⟺` `S` and `U` are fold-injective at `n/2`.**

The second line is the point: the campaign's descent `T ↦ 2T` does **not** preserve fold-injectivity, which is exactly
why the induction for `(K1)` never closed; the parity split does. It gives, one conductor down,

- `ℤ[ζ_n] = ℤ[ξ] ⊕ ζℤ[ξ]`, so `e_j(T) = P + ζQ` and **`e_j(T) = 0 ⟺ P = Q = 0`**, with relative norm the anisotropic
  form `P^2 − ξQ^2` (`ξ` is not a square in `ℚ(ξ)`);
- **additive energy:** `R_j − R'_j = M(P) + M(Q)`, every cross term carrying a Ramanujan sum `c_n(\text{odd}) = 0`.

So `(K1)` is now **one convolution lemma from an induction on the conductor**:

> **(K1′) butterfly non-cancellation.** *`S, U ⊂ ℤ/2^{m−1}` fold-injective with every record nonzero `⟹` for every `j`,
> `P` and `Q` are not both zero.*

Base cases `m ≤ 2` and `S = ∅` or `U = ∅` are immediate. `(K1′) ⟹ (K1)`.

**`(K1′)` in its final form (NS1003 §38).** A fold-injective `T` *is* a ternary vector `ε ∈ \{0,±1\}^{n/2}`, with
`E_T(X) = ∏_c(1+ε_cζ^cX)` — the same object the attack's census counts. Lifting `ζ` to a variable,
`e_j(T) = 0 ⟺ (z^{n/2}+1) \mid \tilde E_j(z)`, `\tilde E_j` the signed subset-sum polynomial; its extreme coefficients
are `±1`, so **span `< n/2` forces `e_j ≠ 0`** and `e_1 ≠ 0` follows in one line. The butterfly reads
`\tilde E^ε_j(z) = Σ_r z^r\tilde E^α_{j−r}(z^2)\tilde E^β_r(z^2)`, and since `ℤ[Y]/(Φ_N) = ℤ[ξ]` is a **domain**,
`(K1′)` says a `⌊j/2⌋+1`-term `ℤ[ξ]`-combination of nonzero products does not vanish. Single-term cases are free, giving
`j ≤ 2` and `\min(a,b) ≤ 1` outright. **`j = 3` is closed**: O026 §60(b)'s pair equations are the butterfly's two
components verbatim, and O026 §79(c) proves safety(`3`) unconditionally (Pell: trace `2m`, norm `1` in `ℤ[\sqrt2]`).
Moreover the engine generalises — the summed Newton inequality gives `|T| ≤ j(2j!)^{j/2}` whenever `e_j(T) = 0`, so
**safety(`j`) is a finite verification for every fixed `j`**; at prize scale that threshold is exactly `j ≤ 3`, which is
why the literature stops there. **`j = 4` is reduced, not closed**: the fourth moment of `p_1` is the antipodally signed additive energy
`Σ_cF^4 = H(E−E') ≥ Hk^2`, and the summed Newton inequality gives `e_4(T) = 0 ⟹ |T| ≤ 57`; with `\binom k4` even that
leaves 26 masses, both butterfly halves have `≥ 3` points, and `Q = e_3(S)e_1(U) + ξe_1(S)e_3(U)` is a two-term relation
of exactly the shape O026 §79 kills. The general constant is `\binom j2^{j/2}`, non-vacuous at the prize up to `j ≤ 7`.
At `j = 4` the §79 template applies only to splits with a `3`-half (there `(P_4)` is two-term); it kills `(3,6)`, and
for `\min(p,q) ≥ 4` it is one equation short — the missing datum is `p_4`, the second-level Fourier datum, so the route
is the double butterfly. `(K1′)` is open from `j = 4`.

**The double butterfly, and what it settles (NS1003 §42).** Split by residue mod `D = 2^d` at once:
`E_T(X) = ∏_{c<D}E_{V_c}(ζ^cX)` with `V_c = \{(t−c)/D : t ≡ c\}`, every part fold-injective at `N = n/D` and
`Σ_c|V_c| = |T|` **exactly**. Then `e_j(T) = Σ_{i<D}ζ^iC_i` with `C_i ∈ ℤ[ξ]`, so `e_j(T) = 0` is `D` equations, and the
**index lemma** says the pure term `e_j(V_c)` lands in `C_{jc \bmod D}`: when `D \mid j` all of them land in `C_0`, so
`C_1,…,C_{D−1}` carry records of index `≤ j−1` only. *That is exactly the blocker §41(d) named, removed.* At `j = D`
those equations are a `ξ^{−1}`-twisted **Hankel** system
> `C = Hx + R + Δ·e_0`,  `x_c = ξ^ce_{j−1}(V_c)`,  `H = (A_{i+c})`,  `A_m = ξ^{−⌊m/D⌋}e_1(V_{m \bmod D})`,
> `Δ = Σ_cξ^c[e_j(V_c) − e_1(V_c)e_{j−1}(V_c)]`,
whose **symbol is the record itself**: `Hv^{(η)} = S(η)u^{(η)}` for `η^D = ξ`, with `S(ζθ) = Σ_{t∈T}θ^{t\bmod D}ζ^t`
and `S(ζ) = e_1(T)`. All `D` symbols are nonzero for fold-injective `T` (`n ≥ D^2`, Lam–Leung), so `H` is **invertible**:
`x = −H^{−1}(R + Δe_0)`. **The vanishing is transported, never destroyed** — safety(`j`) cannot be proved by exhibiting
an inconsistency at one level; it needs a **descent with a monovariant**, and the mass is the only quantity the butterfly
conserves exactly. New unconditional kill: a primitive fold-injective zero of `e_4` of mass `≥ 4` meets **at least three**
of the four classes mod `4` (two classes make `C_1,C_2,C_3` single products, killed by safety(1),(2),(3)). **The
keystone `(KS)`** is that the `σ_3`-semilinear system pins `N_V = e_1(V)\overline{e_1(V)}` for some part, whereupon
`\mathrm{mean}_cσ_c(N_V) = |V|` collapses that part; the weaker "constant modulus" form of the lever is **false**
(`V = \{0,1\} ⊂ ℤ/4`).

**The sparsity criterion, and its ceiling (NS1003 §43).** Because every part is fold-injective one conductor down,
induction gives that **every term of every `C_i` is nonzero** — so `e_j(T) = 0` forces every fibre
`R_i = \{r : Σ_cr_c = j,\ r_c ≤ |V_c|,\ ⟨r⟩ ≡ i\}` to have `|R_i| ≠ 1`, at every depth. *A singleton fibre kills
outright; a two-element fibre is verbatim O026 §79's two-term relation, i.e. exactly the modulus rigidity `(KS)` asks
for.* At depth `1` this is a closed form, `|R| = ν + 1` with `ν = \min(j,|S|,|U|,|T|−j)`, so `ν ≥ 3` — which proves
**safety(`1`), safety(`2`) and their duals with no analysis and no citation**, upgrades §40(d)'s `\min(|S|,|U|) ≥ 3`
from `j = 4` to every `j`, and settles §41(a) (`ν = 3` makes both equations two-term; `ν = 4` exactly one). At maximal
depth `|R_i| = 2N_j(i)`, the mod-`2` shadow, recovering `\binom kj` even. The fibre-size multiset is an exact **affine
invariant**, so the dilation orbit is a closed direction. `[X]` **But sparsity is not the keystone**: its reach decays
with the conductor (`100%`, `96.8%`, `54.8%` at `n = 16, 32, 64`; witness `\{0,…,5\} ⊂ ℤ/16`, `j = 3`, sparse at no
depth and in no affine position). What remains is the fibre-`≥ 3` regime, and the only structure that survives there is
§42(e)'s inversion **read as an identity**: `e_{j−1}(V_c)` expressed through `e_1(T)` and its `D−1` character twists,
which §32(a) and §29 both control.

**The field descent does not apply — and the parity of the Galois energy (NS1003 §45).** Schmidt's theorem consumes
`α\barα = n ∈ ℤ`, which is *intrinsically* "`|σ_c(α)|` is constant over the embeddings". But `σ_{−c}` is the
complex-conjugate embedding of `σ_c`, so `|σ_c(\bar x)| = |σ_c(x)|` always: duality reads `f_V(r) = f_V(|V|−r)` and
§43's two-term relation reads `f_S(3)f_U(1) = f_S(1)f_U(3)`, **both at a fixed embedding**. Every modulus relation the
depth-`1` system yields is **horizontal in `c`**; field descent needs a **vertical** one, and the only vertical
mechanism is Newton's `p_r = σ_r(p_1)` — §41(d)'s missing equation. What works instead is
> **`\mathrm{mean}_c|σ_c(e_j(V))|^2 = R_j − R'_j ≡ \binom{|V|}{j} \pmod 2`,**
of which NS1002 §28(b) is the `e_j = 0` case. With duality it kills the split `(4,q)` for every `q ≡ 1 \bmod 4`, and
with §41(c)'s `(3,6)` the whole mass **`k = 9`**: safety(`4`) now has **25** candidate masses, not 26. A second
by-product is the mod-`2` shadow **per butterfly component**, `Σ_{r∈R_i}∏_c\binom{n_c}{r_c} ≡ 0 \pmod 2` at every
depth, strictly stronger than §28(b).

**The currency, and why the group leaves no third mechanism (NS1003 §46).** `(E0)` is an equality —
`ε_{\mathrm{mca}} = \max_ℓ|\mathrm{Cert}_a(ℓ)|/|𝔽|` — so the prize's quantity is a **count**, information-theoretic,
proved against an unbounded prover. A SWIFFT-style worst-case-to-average-case *hardness* reduction cannot be
substituted, and hardness of search never implies non-existence. **But the requirement is a threshold, not zero:**
`\max_ℓ|\mathrm{Cert}_a(ℓ)|` must clear `ε^*|𝔽| = 2^{126.857}`, and safety(`j`) is an ingredient of `(S)` — it makes
the count *be* the census — never the bound itself. On the algebra side, `(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩`: the modulus profile
`c ↦ |σ_c(x)|` is a function on the cyclic `⟨3⟩ ≅ ℤ/2^{m−2}`, duality (`σ_{−1}`) moves nothing in it, and Newton
(`σ_3`) is the only vertical mechanism there is — so §45's dichotomy is a decomposition of the group and the missing
datum at `j = 4` is exactly `p_4`. Finally `ℚ(\sqrt2)` is the **unique real quadratic subfield** of every
`ℚ(ζ_{2^m})`, so O026 §79's Pell equation is forced by the field, uniformly in the conductor.

**The parity lever, exhausted (NS1003 §47).** The lemma is general: for every `x ∈ ℤ[ζ_{2^m}]`,
`\mathrm{mean}_c|σ_c(x)|^2 = Σ_ix_i^2 ≡ x \bmod (1−ζ)` — **Parseval in the power basis is the ramified residue**, so
the Galois energy is odd exactly when `x` is a `𝔭`-adic unit. That is where the archimedean face (§32) and the ramified
face (§29) meet — *and only there*: it is the mod-`2` shadow, which §29(e) proved strictly weaker than the truth. The
energy splits at every depth (`R_j − R'_j = Σ_{i<D}\mathrm{mean}|C_i|^2`), every energy the chain names is
automatically parity-consistent, and the lemma bites only where two **different** energies are pinned equal. Automated
(union-find on the log-moduli, cross-checked against exact `ℚ` linear algebra), that mechanism rediscovers every hand
kill and yields exactly one mass at `j = 4`: `k = 9`. **So progress now needs a third *value* identity for the energy —
most naturally one pinning `\mathrm{mean}|e_2(V)|^2` the way `\mathrm{mean}|e_1(V)|^2 = |V|` is pinned — and §46(b)
says it cannot come from a new Galois mechanism.**

**The geometric form, and the cross-term problem (NS1003 §48).** A fold-injective `T` is a **half-system** of `μ_n`, and
on `|z| = 1` the record polynomial is `P(e^{iφ}) = c\,e^{ikφ/2}Φ(φ)` with `Φ(φ) = ∏_t\sin\frac{φ−θ_t}2` **real**, of
degree `k/2`, with `k` simple zeros — **extremal**. Since `e_{k−j}(T) = ±c\widehatΦ(j−k/2)`, the core problem reads:
*an extremal sine product with dyadic, antipodal-free zeros has full Fourier support*; fold-injectivity is exactly what
excludes the sparse extremal `\sin(dφ)`, whose zeros form a coset and whose humps are all equal
(`|e_{k/2}| = 2^k|Σ_i(−1)^iA_i|`, zero for a coset). §47's identity makes the `L^2` norm the Euclidean norm of the
coefficient vector, and Newton's `2e_2 = e_1^2−p_2` then gives the **third value identity**
`\mathrm{mean}|e_2(V)|^2 ≥ (|V|−\sqrt{|V|})^2/4` — quadratic where `\mathrm{mean}|e_1|^2 = |V|` is linear, within a
factor `2` of the truth, and killing no new mass. The `L^2` recursion is **Pascal on average**, so everything turns on
`(CT)`: a worst-case lower bound for `⟨e_r(V),ξ^ae_{r−1}(V)⟩`, which implies safety(`r`) by induction on `|V|` and is
the sharpest form of the core problem the campaign has.

**The geometric dictionary (NS1003 §49).** Three centres of gravity, three answers: the log-landscape `\log|P|` is
balanced exactly and always (Jensen) — the wrong quantity; the point cloud never (Lam–Leung); the signed wave iff
`e_{k/2} = 0`, the core problem. The landscape is hilly, the spectrum a bell, and a lacuna would be a hole in its middle.
The fold is the second moment. The total wave energy `W = Σ_j‖e_j‖^2 = 2^k + Σ_{l≥2}2^{k−2l}(D_l−D'_l)` is `2` for the
coset and measured `≥ 2^{k−1}` for every half-system. `ℤ[ζ_{2^m}]` is cubic under the trace form, so over `\barℚ`
there is no culprit lattice — only `(C𝔭)`'s covolume-`p` relation lattice over `𝔽_p`. The Fekete ground state is
forbidden to every half-system, but its excess energy is not the monovariant.

**The uncertainty principle, and why Chebotarev does not transfer (NS1003 §50).** `(K1)` is Chebotarev at
prime-power order, and Chebotarev's minor theorem is Tao's sharp additive uncertainty principle
`|\mathrm{supp}f| + |\mathrm{supp}\hat f| ≥ p+1` on `ℤ/p`. At `2`-power order the additive form is false (a comb has
`d + n/d`) and only Donoho–Stark survives — but on the fold-injective locus the additive form holds for every set:
**fold-injectivity is the hypothesis that replaces primality.** Frenkel's `p`-adic proof is §29's ramified ladder
verbatim; it closes at prime order because the residue field is `𝔽_p` and fails at `2`-power order because it is
`𝔽_2` (§29(e)). The obstruction is the residue field, not the group. Measured: `(CT)`'s interference cosine is nearly
saturated for `r ≥ 4`, and the constant-modulus obstruction of §46 is a finite list of balanced-difference sets.

**The parametric generalisations of `(K1)` (NS1003 §51).** With positive *real* weights `e_j(a_tζ^t)` vanishes
(already at `j = 1` when the rays positively span the plane; at every `j ≥ 2` for a third of the classes at
`N = 16`): `(K1)` is a statement about `ℤ`-coefficients in the basis `\{ζ^u\}`, and no convexity or potential-theory
argument can prove it. With positive *integer* weights or multiplicities it holds everywhere tested — the parametric
object is the monoid `⟨1 + aζ^tX : a ∈ ℤ_{>0}, t ∈ T⟩`. It is a **prime-power** statement: `T ⊂ ℤ/p^m` meeting each
coset of the order-`p` subgroup at most once `⟹ e_j(T) ≠ 0` (exhaustive at `9, 27, 25, 49`), so the essential
structure is the chain of subgroups of a cyclic `p`-group. Its mod-`p` shadow is the group-algebra statement
`Σ(p,M)` — some `j`-subset-sum count of `V ⊂ ℤ/M` is `≢ 0 \pmod p` — **proved at `M = p`** for every `p` (hence
`(K1_p)` at `m = 2`), and failing above at every `p`, seeded by the complement of a partial coset of the order-`p` subgroup
(the full group's record is the nilpotent norm element) and proliferating at `p = 2` (`564` failures at `M = 16`). The carry formulation — `e_j(T_s) = 0` iff carry
`+ ⟨s,1_{S̄}⟩` is equidistributed mod `p` on every residue fibre — is the uniform parametric form of the problem.

**The smooth-domain properties on the minimal core problem (NS1003 §52).** For a fold `V ⊂ [0,h)` and a section
`s`, `e_j(T_s) = Σ_{|S|=j}(−1)^{⟨s,1_S⟩}ζ^{ΣS}` is the Walsh coefficient of the layer wave `ζ^{ΣS}` on the cube, so
`(K1)` is *full Walsh support of every layer wave*. The strong antichain makes it a count statement and kills runs of
holes but not one hole; the fold forgets the section; "signs cost `h` digits" is the exact identity
`e_j(T_s) = e_j(V) − 2e_j^{\mathrm{odd}}(V,s)`, so the shadow is the sign-free part and the core problem is the
integral equation `e_j(V) ≠ 2e_j^{\mathrm{odd}}(V,s)`. Because the statement is a prime-power one (§51), a mechanism
can be essential only if it has a `p`-analogue: `⟨−1⟩×⟨3⟩`, `ℚ(\sqrt2)`, Pell, the orthogonal power basis and the
parity-of-energy lemma have none, and O026 §79(c)'s Pell proof of safety(`3`) is a `2`-specific special case.

**The section ladder (NS1003 §53) — the layer-`2` leading coefficient, identified.** The identity above expands
exactly, `e_j(T_s) = Σ_{R⊂s}(−2)^{|R|}ζ^{ΣR}e_{j−|R|}(V∖R)`, so the `2`-adic blocks of `h` digits are graded by
the order in the section and **rung `1` (mod `4`) is `𝔽_2`-linear in `s`**: given the shadow `e_j(V) = 2E'`, some
section has `4 \mid e_j(T_s)` iff `E' \bmod 2 ∈ W = \mathrm{span}\{ζ^ve_{j−1}(V∖v) \bmod 2\} ⊂ 𝔽_2[ℤ/h]`, where
`w_v = Ψ(u^v)` for the one polynomial `Ψ(Y) = Σ_{i<j}ē_i(V)Y^{j−i}`. Measured: **never** — at `n = 16` and `32`
exhaustively and at `64` in every fold found — so `(K1)` at `n ≤ 32` is proved by two section-free rungs, and
`4 ∤ e_j(T)` for every fold-injective `T` tested there (extremal `v = 2h − 2` at the middle layer `(10,5)`). The
"second-order Frenkel" of §5 is therefore, at `n ≤ 32`, the statement **`(R1)`: `E' ∉ W` whenever `ē_j(V) = 0`** — a
linear-algebra statement in the group algebra, section-free, computable. `[X]` NS1003 §57: **at `n = 64` rung `1` is
reached** (`T = [0,32)∖\{0,16\}`, `j = 15`, `4 \mid e_{15}(T) ≠ 0`), and the depth `⌊v/h⌋` of the family
`[0,h)∖\{0,h/2\}`, `j = h/2−1`, grows with the conductor (`v/h = 0.5, 1, 1.5, 2, 2.4` at `n = 8..128`): **no fixed
number of `2`-adic layers proves `(K1)`**; the layer-`2` term is not the missing input, the whole tower is.

**The Frobenius tower (NS1003 §54).** For the integer lift `T̃ ⊂ [0,n)` of `T`, exactly
`e_j^{(n)}(T) = e_j^{(2n)}(T̃)^2 + 2(−1)^jΣ_{i<j}(−1)^ie_i^{(2n)}(T̃)e_{2j−i}^{(2n)}(T̃)`, so the second `2`-adic layer
at conductor `n` is the first layer at conductor `2n` of the same integer set, and the ramified digit line is the
periodicity filtration of the tower, made exact. **Digit formula:** `ē_j(T̃) = Σ_md_mz^m` with
`d_m = \#\{S ⊂ T̃ : |S| = j, m ⊆_{\rm bits} ΣS\} \bmod 2`; **shallow valuation law:** `v(e_j(T)) = \min\{m : d_m = 1\}`
whenever it is `< h` — the closed form of §5's "first face", subsuming §28(b) and §29. With `ε = u^h`,
**`4 \mid e_j(T) ⟺ ē_j(T̃) = νw` and `(1+ν)w^2 = Σ_{i<j}ē_i(T̃)ē_{2j−i}(T̃)` in `𝔽_2[ℤ/n]`** — the "second-order
Frenkel" is a finite combinatorial statement in Lucas digits (the carry law), with no cyclotomic arithmetic; and the
section enters it only through its power sums `p_l(s)`, i.e. through `p_1(s)` under Frobenius and Galois. The lemma
`D(R) = F_j^{\rm os}F_j^{\rm es}` makes the carry law one equation, and in counts of the integer lift it reads
**`4 \mid e_j(T) ⟺ N_j(m) ≡ N_j(m+h) ≡ R_{2m−h} \pmod 2` for all `m`**. `(R1)` is the statement that a fold-injective
`T` never satisfies it. Open.

**The carry law, decomposed (NS1003 §55).** Lucas collapses the split pairs: `R = Σ_{2^a ≤ j}Σ_{|I|=j−2^a}u^{2ΣI}
ē_{2^{a+1}}(T̃∖I)` — a doubled core and one block of `2^{a+1}` singles. Divided by `ν` the law is a half-arc identity
in `𝔽_2[ℤ/h]`: `4 \mid e_j(T)` iff (deep and) the lower-half-arc shadow `Σ_{ΣS \bmod n<h}u^{ΣS}` equals `u^{h/2}`
times the halved split-pair shadow `Σ_{ΣS_1+ΣS_2\ \rm even}u^{(ΣS_1+ΣS_2)/2}`. **Antipodally closed sets satisfy this
identity (their odd records vanish); fold-injective sets never do in any test.** So `(K1^+)` — and with it `(K1)` — is
the statement that a parity identity established by the antipode fails in its absence, and the `a = 0` block shows
the matching `S ↦ (S∖\{d\}, \{d, d+h\})` that fold-injectivity removes. The separating identity is not proved.

**The integer form (NS1003 §56).** With the Eisenstein relation `z^h ≡ 2(1+z^{h/2}) \pmod 4` in `ℤ[ζ_n]/4` and the
integer Hasse digits `D_m = Σ_{|S|=j}\binom{ΣS}{m}` of the lift, `e_j(T) ≡ Σ_{m<h}(D_m + 2D_{h+m} + 2[m≥h/2]D_{m+h/2})z^m`
modulo `4`. **So `(K1^+)` — and through §53 the whole of `(K1)` at `n ≤ 32` — is the statement that the
Hasse counts of a set of integers with no two at distance `h` are never all even below `h` with
`D_m/2 + D_{m+h} + [m≥h/2]D_{m+h/2}` also all even below `h`.** `[X]` §57: this statement is false at `n = 64`
(`[0,32)∖\{0,16\}`, `j = 15`); the mod-`4` layer is one layer of an unbounded tower. The half-arc identity needs the
full group algebra for some pairs at `n = 32` (no coarse-level argument), and the first record is always shallow.

**The ground state (NS1003 §57).** The full half-system `H = [0,h)` has `e_l(H) = ζ^{l(l−1)/2}\binom hl_ζ` and
`v(e_l(H)) = h − 2^{v_2 l}` — every ground-state record sits just below the shadow, at the `2`-adic weight of its
index — and every fold-injective `T` is `E_H` twisted at its defect: `E_T = E_H·E_s(−X)/(E_WE_s)`. The deep regime
is a tie among ground-state terms. The worst sets are the ground state minus one coset of the order-`2` subgroup at
the middle layer: `T_h = [0,h)∖\{0,h/2\}`, `j = h/2−1`, with `v/h = 0.5, 1, 1.5, 2, 2.4` at `n = 8..128` — `4 \mid e_{15}`
at `n = 64` — `[X]` NS1003 §58: the exact law is `M(h) = \min(h/2 + 2M(h/2), 5h/2 − 6)`, so `M(h) = 5h/2 − 6` for
`h ≥ 64` and **the depth of this family saturates at `2`** (`≡ 0 \bmod 4`, `≢ 0 \bmod 8`); rung `2` is reached, rung `3`
is not, and whether any fold-injective set reaches rung `3` is open. `(K1)` is open beyond `n = 32`.

**The exact growth law (NS1003 §58).** Splitting `e_j = P + ζQ` along `ℤ[ζ] = ℤ[ξ] ⊕ ζℤ[ξ]` and using the family's
self-similarity `T_h = 2T_{h/2} ⊔ (2[0,h/2)+1)`: `v(ζQ_j) = h + 2^{v_2(j+1)+1} − 6` (`+h/2` at the middle) on every
odd layer, `v(P_{\rm mid}) = h/2 + 2M(h/2)`, hence `M(h) = \min(h/2 + 2M(h/2), 5h/2 − 6)` — `2, 8, 24, 64, 154, 314,
634, 1274` at `h = 4..512`, `5h/2 − 6` from `h = 64` on. The remaining symbolic step is the `Q`-law's
`2^{b+1} − 4`-digit cancellation, a `2`-adic finite-difference identity among Gaussian binomials.

**The named prime, structurally (NS1003 §59).** `(C𝔭)` is the only place `|𝔽|` enters, and its relation lattice is not
generic: `\det L = p` forces the certificate coordinates to be a half-system of `μ_{2h}`, whence `v ↦ Σ_iv_iζ^{a_i}`
carries `[−2,2]^h` onto itself and `L` onto the prime ideal `𝔭 = (p, ζ − g)` of `ℤ[ζ_{2h}]`, `N(𝔭) = p`. Because
`2h \mid p − 1`, `p` splits completely; the Galois group permutes the `h` primes simply transitively and acts on the
power basis by signed permutations, so the box is Galois-stable and every prime has the same box-count. Three effective
consequences follow at `r_{\rm BLS12-381}`. The **energy floor** `Σ_iv_i^2 ≥ p^{2/h} = 15.8` (so `≥ 16`), from
`p \mid N(α)` against `|N(α)| ≤ ‖v‖_2^h`, is the first unconditional statement this chain has ever made at the named
prime, and it is sharp at small parameters. **Triple divisibility is impossible** (`p^{6/h} = 3947 > 4h = 512`), so the
norm-form count and the per-prime count differ by exactly two terms. And **two mechanisms are priced out with exact
deficits**: packing bounds need `λ_1 ≥ 103.5` where Minkowski permits at most `44.98`, and bounding the exact character
sum `p^{−1}Σ_k∏_iD(ky_i)` by absolute values gives `2^{91.6}` against a budget of `2^{67}`. `(C𝔭)` is therefore a
statement about phase cancellation in an ideal lattice of a `2`-power cyclotomic ring, and the `25` bits of slack in the
main term are not available to pay for an error term. `(E2)` and `(E4)` remain open.

**The effective routes, mapped (NS1003 §60).** With the certificate coordinates forced, the only finite certificate at the
named prime is an *injective subfamily*: ternary vectors supported on `81` coordinates are mapped injectively mod `p`
iff the rank-`81` sublattice `𝔭 ∩ ℤ^I` has no nonzero point in `[−2,2]^{81}`, which a shortest vector longer than
`18` certifies; the Gaussian heuristic predicts `19.28`. That is an exact shortest-vector computation in dimension
`81`, marginal (ratio `1.07`) and not run, and it fails if §46(c)'s sign tax applies to a subfamily (`|I| = 86`,
`17.50 < 18.55`). The marginality is structural: the budget `2^{126.857}` is `p^{0.498}`, and a family of `\sqrt p`
points has difference radius equal to the lattice's Gaussian shortest vector to three decimals. So the counting form
`(C𝔭)` is the only one with slack, and §59 showed that slack cannot be spent on absolute values. The double-divisibility
term is cheap (`λ_1^{\rm GH} = 43.3` against `22.6`). `[X]` The Coleman reading of the 2026-09-08 review is corrected in
§60(e): §54's norm is in the evaluation variable, and the "norm-coherent family" lead is withdrawn. `(E2)`, `(E4)` open.

**The certificate, sharpened and reduced (NS1003 §61).** The sign condition that §60 could not place is a condition on
the coset set, not on the ternary signature, and its "both" pairs contribute even amounts; so it costs the injective
subfamily a factor `2`, the admissible family on `82` coordinates has `2^{127.97}` members against the `2^{126.857}` budget,
and the finite certificate for the attack half's use of the named prime is `λ_1(L_I) > 18.11` in dimension `82`
(Gaussian `18.89`, ratio `1.043`). Lattice reduction run in-session finds nothing below `22.14` through BKZ-`40` and no
box vector — evidence, not a certificate. On the keystone, every two-point defect at conductor `128` and every layer
stays below depth `3`, with the single depth-`2` record the one §58 computed. `(C𝔭)`, `(E2)`, `(E4)` open.

**The first certificates, and the route (NS1003 §62).** Exact enumeration certifies that the dimension-`82` lattice has no
vector of norm `≤ 12` at the named prime, for three index sets, reproducibly: no two admissible certificates differing in
at most `36` coordinates collide. The full box radius `18.11` costs about a workstation-week on the present bases and is
expected to hold. On the keystone, every three-point defect at conductor `128` stays at depth `≤ 1`, so the only known
depth-`2` configuration is the ground state minus one antipodal coset at the middle layer. That fixes the parametric
target: `(DR)`, that the mod-`4` half-arc identity has no other fold-injective solution, which with the exact law
`5h/2 − 6` gives `8 ∤ e_j(T)` and hence `(K1)` at every conductor — a classification, not a count. Unproved.

**The depth-`2` sections, and the conjecture moved to the fold (NS1003 §63).** §53's ladder makes the mod-`4` condition
linear in the section once the fold has depth `2`, so the depth-`2` sections of the rigid family are a subspace; its
kernel is described `2`-adically (multiples of `4` free, reflection symmetry, a pairing law) and has codimension
`h/8 + 2` at every conductor computed. Sections keep the depth and lower the record. At conductor `64`, every two-point
fold with sections was tested: depth `2` occurs over exactly the sixteen antipodal cosets and nowhere else, and a hundred
thousand random fold-injective sets produced none. §62's conjecture is corrected in place to `(DR′)`: a depth-`2` record
forces the fold to be the ground state minus one antipodal coset, at the middle layer, with the section in the kernel.
The route to `(K1^{++})` and `(K1)` stands on `(DR′)` plus the exact law `5h/2 − 6`. Unproved.

**The kernel laws, derived (NS1003 §64).** The section map of the rigid fold splits exactly into a shallow term with no
ground-state records — sums of geometric progressions in the group algebra over the field with two elements — and a
deep term that vanishes on every even `v`. The shallow term alone carries every law of the kernel. Two of them are
now theorems by counting periods: multiples of `4` are in the kernel, and the class `2 \bmod 4` takes the single value
`z^{h−4}(1+z^2)`. Reflection and the pairing law are half-period identities, verified to conductor `1024` and not yet
written out; with them the rank `h/8 + 2` is derived. `(DR′)` itself is untouched.

**The generalized structural fact (NS1003 §65).** Over the rationals, the Fourier transform of any function on a cyclic
`2`-group has a zero set that is a union of `2`-adic shells, and a spectral gap of `a` consecutive frequencies anywhere
forces periodicity under the subgroup of order `2^{⌊\log_2a⌋}`. The proof is five lines of Galois, or Lam–Leung plus the
fold. It is Theorem A for every window and every rational weight, and it is the whole of the characteristic-zero safety
structure of the moment-map line at every rung and conductor. General lines need the Toeplitz form (TOE), true where
tested and without a straightforward proof. At the named prime the theorem's mechanism moves the zero to a different
prime above `p`, and the accidental solutions are exactly its failures modulo one prime.

**The finite-field form (NS1003 §66).** Over `𝔽_{p^f}` the only symmetry is Frobenius, and for prime-field-valued
data — every vector of the prize's code — it closes the zero set of the transform under multiplication by `p`. A gap of
`a` frequencies then closes every shell with `2^{s+e(p)} ≤ a`, where `e(p)` is the level at which `⟨p⟩` contains the
full principal congruence subgroup; this is sharp, so the finite field loses exactly `e(p) − 1` levels of the fold tower
relative to the rationals, and `e(p) = m` — no level survives at any rung — happens exactly for `p ≡ 1, −1, n/2 − 1
\pmod n`: the NTT-friendly and circle-friendly primes. At the prize's field the symmetry mechanism is identically
trivial; a symmetry proof of even one level at its rung would need the code in `𝔽_{p^{128}}`. This is the T3
delineation of the flagship ledger made exact, and it is why the named prime admits only the norm (ineffective at
conductor `n`) or a certificate.

**The kernel of the rigid family, derived (NS1003 §67).** All four laws of the depth-`2` section map are now
theorems: the ground-state law comes from the translation invariance of `H` (an annihilator condition on the
mod-`2` records), reflection from a consecutive-layer identity whose right side `R_H` is a sum of `h/4` copies of
`z^{h−1}`, pairing from translation by `h/2` and the low part of the shallow term; the rank is at most `h/8 + 2`.
The same consecutive-layer mechanism applied to a whole fold gives the full-section identity: modulo `z^{h/2}`
the records of any fold-injective set are the multiset-sum distributions of the complement of its fold, so the
first half of the depth-`1` condition depends on the fold alone (`v_2(j+1) + v_2(a−b) ≥ \log_2h` for two removed
points). `(DR′)` is the other half — the deep records of the full section against the complement's sums.

**The first theorem of the depth classification (NS1003 §68).** Depth `≥ 1` depends on the fold alone, and for a
fold missing two points the complement expansion is a sum of terms of known `2`-adic order, so a leading-term
argument decides it: `2 \mid e_j(T)` iff `v_2(j+1) + v_2(a−b) ≥ \log_2h + 1`, one more than the shallow criterion,
with the exact order of the shadow otherwise. The antipodal coset is the unique pair with the lowest threshold,
which is the structural reason the rigid family is the worst. The ties that block the general Toeplitz argument
are here only among the odd indices and cancel by parity. `(DR′)` for two points is now a statement about the
second `2`-adic digit on the divisible layers, in the same calculus one layer up.

**The depth-`2` locus, exactly, and a retraction (NS1003 §69).** Whether any section over a fold reaches depth `2` on a
layer is whether one explicit vector (the second digit of the fold's record) lies in one explicit subspace (the image
of the section map) — decidable exactly. For two removed points at `h ≤ 128` the answer is: the middle layer, and
`16 \mid (a − b)` — so `(DR′)` (§63: antipodal cosets only) is false from `h = 64` on, where the fold `\{0, 16\}`
carries depth-`2` sections (`v = 138`; `266`, `282` at `h = 128`), all still below `5h/2 − 6`. Three removed points
never reach depth `2` at `h ≤ 64`. The corrected conjecture `(DR_2)` keeps the route to `(K1^{++})` and `(K1)`, now
with the sectioned maximum over the `16 \mid d` families as its second input.

**The divided-difference structure, and a second correction (NS1003 §70).** A record with `w` removed points is a
divided difference of one-point records, which are units; for two points it is a Taylor series in `π = ζ^{−d} − 1`
whose terms are multiple-removal records, so depth is cancellation between units at `2`-adically close roots and
grows harder as `v_2(d)` falls. The exact test of §69 applied to four-point folds finds depth `2` again — `\{0, c,
2c, c + h/2\}` on the layer `h/2 − 2` — so the depth-`2` locus is not a short list; what stands is `(K1^{++})`,
depth `≤ 2`, with every depth-`2` value seen in `[2h, 5h/2 − 6]` and the rigid family the maximum.

**The attack half closes from a partial certificate (NS1003 §71).** The attack does not need the certificate map to
be injective; it needs more than `2^{126.857}` distinct values, and Plotkin's clique bound turns any certified radius
`R` with `R^2 + 1 > 2|I|` into a bound on every collision class. On `|I| = 84` the radius `13.5` — hours of exact
enumeration, not months — gives at least `2^{127.55}` distinct certificates. With that run the lower half of the
two-sided answer, `ε_{\rm mca}(δ) > 2^{−128}` for every `δ > δ^*` at the named prime, is unconditional. The modular
keystone is also certified outright at the bracket `h = 64` (`λ_1 > 16`, one minute). **The run landed (2026-09-08): `λ_1(L_{[0,83)}) > 14` by exact enumeration (`18\,899` s), `N ≤ 6`, `≥ 2^{126.967} > 2^{126.857}` distinct certificates — the lower half is proved at `r_{\rm BLS12-381}`, with `0.11` bits to spare.**

**The safety half's named-prime residue, bounded by the same certificate (NS1003 §72).** At the base the residue is
the number of ternary vectors in `𝔭` at rank `128` (the free-strata count, by orthogonality — B140), and the sub-box
clique bound turns the certified radius `14` on `82` coordinates into `\#(𝔭 ∩ \{0,±1\}^{128}) ≤ 5·3^{46} = 2^{75.2}`,
`51` bits below the budget. So the two halves are one certificate, the named prime drops out of the safety half,
and what remains open is exactly the characteristic-zero structure theorem of the smooth domain: `(K1)`, `s' ≠ 1`,
propagation.

**The elegant object (NS1003 §77).** The base object of the general line — the records of a pair-free `U ⊂ μ_{256}`
against a polynomial of smaller degree — is the family of rectangular Schur functions `s_{((q+1)^j)}(ζ^U)`, equivalently
the minors of the `256`-point DFT with pair-free rows and two-interval columns; `(K1)` is the one-column case. Its
`2`-adic ladder is Lascoux's binomial expansion, with rung `0` the Weyl dimension mod `2` (empty at `\|U\| = 128`), and
the depth program of §§66–70 is the `2`-adic Taylor expansion of the minor in the top-bit signs of `U` over its fold.
Measured: no vanishing minor and depth `≤ 2` at `n = 16` (exhaustive), `32`, `64` — `(TOE^{++})`. The keystone is
unchanged in content and now has one classical name; the chain's status below is unchanged.

**The row rung (NS1003 §78).** The DFT-minor form is symmetric in rows and columns; on the row side the reduction at
`𝔭` is Chebotarev's own argument: `\det F_n[S,M] = a_δ(ζ^M)s_{λ_S}(ζ^M)` and `s_{λ_S}(ζ^M) ≡ ∏_{s<s'}(s'−s)/∏(k'−k)`.
A set with the `2`-adic difference profile of an interval is therefore full-spark, with `v(\det F_n[S,M]) =
Σ_{μ<μ'}2^{v_2(μ'−μ)}` exactly — and every full section and every odd-step-AP fold has that profile. So the keystone
`(K1)`/`(TOE)` at conductor `256` is **closed at `\|U\| = 128`** and on the AP-fold family for every `\|U\|`, with every
`𝔭`-adic digit in closed form; what remains is the doubly-even pairs (`S` and the window both of even Weyl dimension).

## 6. Status

| link | status |
|---|---|
| `(E0)` exact rung | **proved** (NS1001 §6) |
| `(C)` over `\barℚ` | **proved** (NS1003 §31; Lam–Leung) |
| attack, closed form, all four rates | **proved over `\barℚ`** (NS1003 §31) |
| defect count of `(S1-rec)` | **proved** (NS1003 §30) |
| block rigidity, affine branch | **proved at the prize** (NS1002 §24) |
| block rigidity, first branch | reduced to `s' ≠ 1` (NS1003 §33) |
| gap localisation, imbalance bound, extremal coset case | **proved** (NS1003 §§34–35) |
| **`(K1)`** O026 §99 at the middle coefficients — reduced to **`(K1′)`**, the butterfly non-cancellation lemma (NS1003 §37); closed at `j ≤ 3` (§39), reduced to 26 masses at `j = 4` (§40–41), and by §42 the depth-`d` system is **invertible**, so what is left is the descent's monovariant `(KS)`; §43 closes every fibre of size `1`, hands every fibre of size `2` to §79's two-term shape, and proves safety(`1`),(`2`) outright, but its reach decays with the conductor | **open** |
| **`(K2)`** dissociativity of `μ_{n/M}` in `𝔽_p` | **open** |
| propagation (NS1001 §14(b),(e)) | untouched |

**The prize is not proved.**
