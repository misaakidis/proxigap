# THE PROOF CHAIN — from five elementary mechanisms to the prize, with every open link named

*Standalone. Sources: `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` ("the note", §N), `notes/PRIZE_PROOF_O026_20260902.md`
("O026"), `notes/PRIZE_PROOF_NS1001_20260906.md` ("NS1001"), `PRIZE_GRAPH.md`. Symbolic; nothing was computed or
enumerated for this document. Tags: `[P]` proved, `[T]` computed exactly elsewhere (harness named at the source),
`[C]` conjecture, `[D]` derived reading, `[X]` retracted. Every link also carries a **field tag**: `⟨any⟩` (any field
containing `μ_n`), `⟨0⟩` (characteristic `0`: uses the `ℤ`-basis of `ℤ[ζ]`, Galois, Kronecker or Lucas mod `π`),
`⟨r⟩` (a statement about the prize field `𝔽_r`). Figure: `notes/fig_proof_chain.svg`.*

**The prize is not proved.** The chain is a **Y**: an attack branch and a safety branch that meet at the staircase.
Its proved part is §1–§2 and the two theorems of §4; its open part is four statements, listed in §5 in their
sharpest form: **(★)/(F)**, **Step B**, **(K)**, **(★′)**.

![the chain](fig_proof_chain.svg)

---

## 0. Parameters and conventions (stated once)

| symbol | meaning | prize |
|---|---|---|
| `n = 2^m`, `N = 2^L ∣ n` | polygon `μ_n`, code `=` polynomials of degree `< N` | `2^{20}`, `2^{19}` |
| `a ≥ 1`, `t = N − a` | rung, size of the error set (agreement `N + a`) | `8193`, `516095` |
| `M_i = 2^{⌈\log_2a⌉}`, `d = M_i − a` | **island period** and head (slack islands) | `16384`, `8191` |
| `M_h = M_i/2`, `s = a − M_h` | **hole period** and number of holes; `d = M_h − s` | `8192`, `1` |
| `n' = n/M_h`, `k' = N/M_h` | folded polygon and its code dimension | `128`, `64` |
| `C_1 = \binom{n'−1}{k'−2}` | **census unit**: one carrier, one hole | `\binom{127}{62} = 2^{123.13}` |
| `B = ε·|F|` | budget | `2^{126.857} = 13.28\,C_1` |

*Two periods.* The note used one letter `M` for both; they differ by a factor `2` exactly when it matters: parity,
windows and islands see `M_i`; carriers, holes and the folded pencil see `M_h`. At the prize rung `M_i = 16384`,
`M_h = 8192`. *Boundary rungs.* `a = 2^j`: `d = 0` and `s = M_h` is forbidden (T2) — the rich family there is the
ternary one of period `a/2` (T2b). `a = 2^j + 1`: `s = 1`, `d = 2^j − 1 ≥ a/2` — **the window theorem (T1) never
applies at a rung of the form `2^j + 1`**, in particular not at the prize rung; Theorem A of §4 does.

*Certificates* `⟨any⟩` `[P]` (NS1001 §6, E0; note §64, §164). With `φ_u, φ_w` the syndrome functionals of the two
words (`σ_i = φ(X^i)`, `i < N`; `σ_i = u_{n−1−i}`, the top coefficients of the word read downwards) and `V_T` the
locator: **`γ` is bad at rung `a` iff some `t`-set `T` has `(φ_u + γφ_w)(X^jV_T) = 0` for `j < a` with
`(φ_u(X^jV_T))_j, (φ_w(X^jV_T))_j` not both zero** (non-correlation; in T3 this discards the index-`0` Kronecker
block). Equivalently, in position space, `u + γw` agrees with a codeword on `T^c`. Series form: the coefficients of
`S_γ(z)Λ_T(z)` vanish in degrees `[t, N)`.
*Monotonicity* `⟨any⟩` `[P]`. For `a ≥ 2`, bad at `a` implies bad at `a − 1`: delete a point from the agreement set
`S`; if `u, w` were jointly codewords on `S∖x` and on `S∖y` (`x ≠ y`), the two pairs of codewords agree on
`≥ N` points, hence are equal, and `u, w` are jointly codewords on `S` — excluded. So at most one deletion is
correlated. Hence `a^* = \min\{a : \text{every line is safe at } a\}` is well defined.

---

## 1. Five mechanisms

**M1 — the diameter** `⟨0⟩` `[P]` (§168 Lemma 1; §186). For a multiset `m` on `ℤ/n`: `Σ_bm_bζ^b = 0 ⟺ m_b = m_{b+n/2}`.
A polynomial vanishes at a polygon point iff its support has a signed perfect matching by diameters (§186.3).
*Picture: an antipodal pair; it is the only additive cancellation there is.*

**M2 — the comb** `⟨any⟩` (characteristic `∤ n`, `f` read in the field; exact for sets) `[P]` *(tag corrected from `⟨0⟩` — Lane C, C2: it is Fourier inversion on `ℤ/n`; the `⟨0⟩` inputs of T1 and Theorem A are M3 and M4 only)* (§168 ruler; §195.3; §191). For a (signed) multiset `f` on `μ_n` and `M = 2^j`:
`p_k(f) = 0` for all `M ∤ k` `⟺ f` is constant on the cosets of `μ_M` `⟺ f ∈ (ν_M)`,
`ν_M = ∏_{i<j}(1 + R^{n/2^{i+1}})` — Poisson summation on `ℤ/n`; the geometric series is the sampling comb. The
*defect* of a set is the shortest representative of `1_T` mod `(ν_M)` (islands `+1`, holes `−1`); its charge is
`≡ t ≡ −a \pmod M`. *Picture: an inscribed `M`-gon; its spectrum is a comb with teeth at `Mℤ`.*

**M3 — the twist, and rigidity** `⟨0⟩` `[P]` (§193; §196.1). `p_{gk}(T) = ς_gp_k(T)` for odd `g`;
`(ℤ/2^m)^× = ⟨−1⟩ × ⟨3⟩`, so the mirror (free: the real structure) and **the `3`-twist alone** generate all of them.
(E) more polygon members than `3 ×` degree on an algebraic family force `T(x)^3 = T^{ς_3}(x^3)`; (Rig) an
equivariant family has only monomial branches with torsion coefficients; for a finite object equivariance `+`
integrality give roots of unity (Kronecker). *Picture: the cubing map of the circle.*

**M4 — parity** `⟨0⟩`, needs `N = 2^L` `[P]` (§198.3). `e_j(T) ≡ \binom tj \pmod π`, and **`t` is the bitwise
complement of `a − 1`**. So `e_j(T)` is a `π`-adic unit — in particular non-zero — whenever `\mathrm{bits}(j) ∩ \mathrm{bits}(a−1) = ∅`, and *a run of
`a − 1` consecutive vanishing records can only be `\{M_iq + d < j < M_i(q+1)\}`*, with `π`-adic units at both ends;
`d = t \bmod M_i`. *Picture: a block of `M_i` cells of which exactly the last `a − 1` may be empty.*

**M5 — rung one is free** `⟨any⟩` `[P]` (§199.1). At `a = 1` every `(N+1)`-set `J` with `(u[J], w[J]) ≠ (0,0)` is an
agreement set for exactly one parameter, **`γ_J = −u[J]/w[J]`** (`g[J] = Σ_{y∈J}g(y)/V_J'(y)`, the `N`-th divided
difference). Since `1/V_J'(y) = y\,V_{J^c}(y)/n`, the functionals `δ_J` are the split locators of the complements
under a linear isomorphism — a quadric-dense set (§190.2). *Picture: a pencil of hyperplanes slicing the points
`δ_J`; no line is special.*

---

## 2. Three theorems

**T1 — the window theorem** `⟨0⟩` `[P]` (§192). *If `e_d(T) ≠ 0`, `e_i(T) = 0` for `d < i < d + a'` and `a' > 2d`,
then `T = D ⊔ P`, `P` a union of cosets of `μ_M` (`M` the power of two `≥ d + a'`), `|D| = d = t \bmod M`, the
cosets of `D` otherwise empty.* Proof: M-steps in order — low harmonics of `T` equal those of the head `Ξ`;
M3 (`Ξ^3 = ς_3Ξ`, Kronecker) makes `Ξ` torsion; M4 makes it `2`-power torsion and fixes `d`; M2 spreads the
agreement to every `k ∉ Mℤ`. *Dual:* a run of zeros of `1/Λ_T` (the `h_i`) gives cosets with exactly `d` holes.
With M4 the position of the run is forced, so for the two-term line: **every certificate at a rung
`2M_i/3 < a ≤ M_i` is `(M_i − a)` islands `+` cosets of `μ_{M_i}`**, no hypothesis on `T`.
*Picture: through a low-pass filter of width `d + a'` the set looks like `d` points; the rest is wound.*

**T2 — transport** `⟨any⟩` `[P]` (§198.2; construction in row space: O026 §123). Let `\deg c < M`, `U, W` functions on
`μ_{n/M}`, `u = c(X)U(X^M)`, `w = c(X)W(X^M)`. For `\deg A < N/M`, `P = c(X)A(X^M)` is a codeword and
`u + γw − P = c(X)(U + γW − A)(X^M)`. Hence `γ_{J'} = −U[J']/W[J']` is bad at the rung
`a = M + \#\big(Z(c) ∖ π^{-1}(J')\big)` for every `(N/M + 1)`-set `J'` of labels: **holes are the polygon roots of the
carrier**; `\deg c < M` gives **`a ≤ 2M − 1`**; islands are slack (the error never vanishes on "a clique minus
points", so extra points of `T` carry no error: §168 Thm 4, §74). The dihedral quotient `X^{M/2} + ωX^{−M/2}` with
carrier `X^e` gives the mirror lines (§66). *Census of one carrier at rung `M + s'`:*
`\#\{J' : |Z(c) ∖ π^{-1}(J')| ≥ s'\}` — for one root it is `C_1`; for roots spread over `≥ n' − k' + 2` labels it is
`\binom{n'}{k'+1}` (`= 2.03\,C_1` at the prize), and it stays there as long as
`s' ≤ ⌊(M−1)/n'⌋(k'−1)`. *Picture: pull back along `X^M`; the roots of the carrier are punctures.*
**T2b — rung two on the quotient** `⟨any⟩` construction `[P]`, distinctness `⟨0⟩` `[P]`, `⟨r⟩` open (O026 §115–§116,
§123(c), §157). At `a = 2M` no carrier exists; the two-term line `(e_0, e_M)` has the unions of `N/2M − 1`
*diameters of the `(n/M)`-gon* as certificates, `γ = e_1(Y)`: the ternary family, `L2(M) ≈ 3^{n/2M}/(n/M)` values.

**T3 — the folded problem** (§199.3–4, corrected).
 (a) *Interleaving* `⟨any⟩` `[P]`: `f = Σ_{k<M}X^k\hat f_k(X^M)` uniquely; `f` is a codeword iff every `\hat f_k`
 has degree `< k'`; `f` agrees with a codeword on a whole clique iff all `M` rows agree at its label.
 (b) *Bridge lemma* `⟨any⟩` `[P]` — **new; it replaces the dimension count of §198.2.** Let `c = V_Zc_1` with `Z`
 the polygon roots of `c`, `s = |Z|`, `H(Y) = ∏_{y∈π(Z)}(Y − y)`, and let `V = \frac{H(X^M)}{V_Z(X)}G_1(X^M)` be the
 locator of `π^{-1}(J'^c) ∖ Z`. Then `c\,V = c_1(X)\,(HG_1)(X^M)`, and since `Σ_{x}x^eF(x^M) = 0` unless `M ∣ e`,
 > **`φ_u(X^kV) = (c_1)_{M−1−k}·U[J']` for `s ≤ k ≤ M − 1`, and `= 0` for the other `k < M + s`.**
 So the row-space direction of §190 is the *reversed reduced carrier* `c_1 = c/V_Z`, supported exactly in the window
 `[a − M, M − 1]`, and `λ_1(V) = U[J']`: the two descriptions are one. Likewise `(\hat Uδ_{J'})_k = \hat u_k[J']`
 identifies the pencil acting on the `δ_{J'}` with the pencil acting on folded locators.
 (c) *Kernel scroll* `⟨any⟩` `[P]`: a union of `k'+1` cliques is an agreement set for `γ` iff
 `(\hat U + γ\hat W)δ_{J'} = 0` in `F^M`; more than `n' − k'` such `γ` force a singular pencil with column indices
 `ε_i`, `Σ(ε_i+1) ≤ n'−k'`; the index-`0` block is the correlated part and is discarded. **Holes** are the polygon
 roots of the error polynomial `E_y^γ(X)` of each disagreeing clique (degree `< M`); they depend on `γ` except in
 rank one, where they are the roots of `c`. Certificates with `|J'| = k'` and `≥ a` holes are the null-set
 structure of NS1001 §12 at the folded level. `[X]` *§199.4 omitted the holes: "Step B `=` the maximum of (L)" is
 correct only with the hole condition included.*
 (d) *Rank-one lemma* `⟨any⟩` `[P]` (§190.2; for classes O026 §124): where certificates are quadric-dense in a flat
 and `γ` varies, `\hat U = c⊗λ_1`, `\hat W = c⊗λ_2` — carrier `×` envelope is forced.
 (e) *Rich pencils, families, flats* `⟨0⟩` `[P]` (§183, §184, §193): a degree-`M` rational function with `k` full
 polygon fibres has `k ≤ 14(1 − |Γ|/M)`; with non-constant horizon, **four** fibres force `B_0(X)(X^M − cλ)`; a
 rational family of degree `g` has `< 14g^2` split members or is a family of cliques; every covering of a flat with
 `≥ 14` fibres in play is a fold or dihedral; all but `13·P(Σ)` split members of a flat carry a movable clique.
 *Corollary (rung–period and packing)* `⟨any⟩` `[P]` (§190.4, §194.2): on a free-row flat, a clique pencil of period
 `M` with varying `γ` forces `\mathrm{supp}\,c ⊂ [a−M, M−1]`. (O026 l. 5808 counts `2M + 1 − a` free directions
 against `2M − a` here: an off-by-one to reconcile at the source, immaterial below.)
 *Picture: the Segre scroll `ℙ^1_γ × ℙ^{a−1}_c` and its two rulings.*

---

## 3. The Y

**Attack branch** (rung `a^* − 1 = 2M_h^-`, with `M_h^- = M_h/2`): **M5 → T2 → T2b → (★′)**. At the prize: the
two-term line with `M = 4096` at `a = 8192`, restricted to `3^{82} = 2^{129.96}` ternary vectors (O026 §157);
distinct over `\barℚ` (`e_1` is injective on pair-free sets, M1), and distinct mod `r` iff
> **(★′)** `⟨r⟩` — *the rank-`84` lattice `\{(d,δ') ∈ ℤ^{82}×ℤ^2 : Σd_ag^a + δ_1'g^{127} + δ_2'g^{126} ≡ 0 \ (r)\}` has no
> non-zero vector in the box `\{−2,…,2\}^{82} × \{−1,0,1\}^2`* (O026 l. 7571; expected count `2^{−61}`; one exact
> enumeration of `≈ 2^{55}` nodes, not run).

**Safety branch** (rung `a^* = M_h + 1`): **C0 → T3 → (★)/(F) → Step B → (K)**.
> **(★)/(F)** `⟨0⟩` `[C]` — *the fold loses nothing.* For every line, the bad `γ` at rung `a` that have **no**
> certificate of the form (cliques of the hole period `μ_{M_h}`, or of a dihedral quotient of that order) `∖` (polygon
> roots of the error polynomials), with a pair-free twist of bounded size at the level `n/(M_h/2)`, number at most
> `E_F`, and **`K_L·C_1 + E_F ≤ B`** where `K_L` is the constant of Step B.

`[X]` §199.5 stated (F) with "the period that parity dictates" (that is `M_i`; the hole certificates have period
`M_h = M_i/2`) and with "all but a bounded number, cliques of `μ_M`": **too strong** — the five-set pencil
(O026 §162(b)) has about a quarter of its census on *twisted* sets, unions of `μ_{M_h/2}`-cliques with a pair-free
part of size `4` (in T3(c)'s language, half-clique holes). Islands being slack (T2) is what lets the island family
of period `M_i = 2M_h` count as satisfying (F).
> **Step B** `⟨0⟩` `[C]` — *the exact maximum of the folded problem with the hole condition,* in units of `C_1`:
> layer 1 (pure clique unions, rung one on the `n'`-gon: `≤ 2.03\,C_1` for one carrier, T2) plus layer 2 (twists,
> rung two on the `2n'`-gon). Known: five-set pencil `2.62\,C_1 = 1.35\binom{128}{62} = 2^{124.51}` *(`[X]` Lane A, A5.3, verified: O026's counts never reserve the label of the hole's clique, so `1.35\binom{128}{62} = 2.62\,C_1` is the census of no line; with the hole placed the five-set pencil has `1.348\,C_1` (one carrier root), `1.643\,C_1` (root on the lifted five-set) and **`2.740\,C_1 = \binom{128}{63} + 5\binom{124}{61} + \binom{123}{60} = 2^{124.58}`** (a carrier root in every clique) — given distinctness. Known lower bound: `2.74\,C_1`; room `10.54\,C_1`, a factor `4.85`.)* *(`[X]` again — orthocentre §225.10, Lane A's audit, confirmed: a pencil's census is `C_0(1 + Σ_jλ_j)` with the leading `1` the **free base layer**, and O026 §164(a)'s "layer 0 negligible" for the `π`-pencil concerns only that pencil's own base-layer capture. The `π`-pencil, not the five-set pencil, is the known extremal line: `C_0(1+λ_2(π))`. Instantiation: `3.97\,C_1 = 2^{125.09}`, margin `3.35× = 2^{1.74}`, room `9.31\,C_1`.)*, `π`-pencil
> `1.82\,C_1` (O026 §162–§164). Needed: `K_L ≤ 13.28` minus `E_F/C_1`. `PRIZE_GRAPH.md` O2 carries the same
> statement as "(S1): every pencil's pierced family lies in `≤ 14` classes".
> **(K)** `⟨r⟩` open — *reduction mod `r` adds nothing at the worst line.* Proved: no alias below the gates
> `‖c‖_2^2 < r^{2/h_v}` (`249.7` on the `128`-gon, §187), elementary defects are units (§191); for all `p > P_0`
> (ineffective, NS1001 §9(b)). Sub-goal **(K-a)**: any bound `≤ 2^{100}` on certificates of an `𝔽_r`-line that do
> not lift together (first moment: `≈ 257`, §187.4). Nothing in §1–§2 tagged `⟨0⟩` transfers: the Frobenius of `r`
> is the identity on the polygon.

**Junction — the staircase** `⟨0⟩` `[P]` given (★)/(F) and Step B. Per octave `M = 2^j` there are **three** levels:
`L1(M) = K_L·C_1(M)` on the rungs `[M+1, 2M−1]` (one carrier: constant `\binom{n/M}{N/M+1}` while
`s ≤ ⌊(M−1)M/n⌋(N/M − 1)`, then decreasing), and `L2(M)` at the single rung `2M`; `L1(M) > L2(M) > L1(2M)`. By
monotonicity,
> **`a^*(B) = M + 1` iff `L1(M) ≤ B < L2(M/2)`, and `a^*(B) = 2M` iff `L2(M) ≤ B < L1(M)`; `δ^* = 1 − N/n − a^*/n`.**
> At the prize: `L2(4096) ≥ 2^{129.96} > B = 2^{126.857} ≥ 2^{124.51} = ` known `L1(8192)`, so `a^* = 8193` **iff**
> Step B holds with `K_L·C_1 + E_F ≤ B`.

`[X]` §65(iii) and §197 give only the first case. **The prize** `=` junction `+` (K) `+` (★′), the last two over `𝔽_r`.

---

## 4. What is proved of (F): two theorems, and why the obvious generalisation fails

**Banked** `⟨0⟩` `[P]`: the two-term line at rungs `2M_i/3 < a ≤ M_i` (M4 + T1); lacunary lines in the unique regime
and nearly invariant certificates (§168 Thm 3–4); lines pierced by a quadric-dense part of a class (T3(d)).
None of these reaches a rung `2^j + 1`.

**Theorem A — contracted two-term lines** `⟨0⟩` `[P]` (new). *Let `M = 2^j ∣ N`, `D ⊂ μ_n` with `s = |D| ≤ M − 1`, and let
`ℓ_D` be the line with syndrome series `S_γ(z) = (1 + γz^M)Λ_D(z)`. At the rung `a = M + s` its certificates are
exactly*
> **`T' = π^{-1}(Y) ∖ D`, `Y ⊇ π(D)`, `|Y| = N/M − 1`, with `γ = −L_t/L_{t−M}` read on `Λ_{π^{-1}(Y)} = G(z^M)`** —
> (F) with equality, no hypothesis on `T'`, **at every rung `M < a ≤ 2M − 1`, including `a = 8193`**
> (`M = 8192`, `D = \{x_0\}`: sixty-three cliques with one hole, `|T'| = t^*`).

*Proof.* `S_γΛ_{T'} = (1 + γz^M)Λ_T` for the multiset `T = T' + D`, of degree `t = N − M`, with coefficients `L_j`.
The certificate conditions are `L_j + γL_{j−M} = 0` for `t − s ≤ j < N`. For `t < j < N`: `L_j = 0`, so
`L_i = 0` for `t − M < i < t`; at `j = t`: `γ = −L_t/L_{t−M}` (`L_t ≠ 0`, non-correlation holds); for
`t − s ≤ j < t`: `L_j = 0` already (as `s < M`), so `L_{j−M} = 0`. The first block says
`e_k(T^{-1}) = 0` for `0 < k < M`; by Newton `p_k = 0` for `0 < k < M`, by M3 for every `M ∤ k`, and by M2 *for
multisets* `1_{T'} + 1_D` is constant on the cosets of `μ_M`. A coset meeting `D` has a point outside `D`
(`s < M`), where the constant is `1_{T'} ∈ \{0,1\}`, and a point of `D`, where it is `≥ 1`: the constant is `1` and
`T' ∩ C = C ∖ D`. On the other cosets `T'` is empty or full. Then `T = π^{-1}(Y)` is a set, `Λ_T = G(z^M)`, and the
remaining conditions (`M ∤ i`) hold automatically; the converse is the same computation. ∎
*Hand check* `(n, N, M, s) = (16, 8, 2, 1)`: `|Y| = 3 ∋ π(x_0)` among `8` labels, `\binom72 = 21` certificates per
hole, as found for the toy hole family in §190/§198. *Scope:* `γ = ∓1/e_1(Y^{-1})` — ternary-bounded (`≤ 3^{n'/2}`);
this is the first proved case of (F) at a rung `2^j + 1`, not the census-bearing class (whose envelopes are general,
T2).

**Theorem B — what a Padé window would need** `⟨0⟩` `[D]` (attempted, not proved). Statement aimed at: `Λ_T ≡ P/Q
\pmod{z^L}` with `3(\deg P + \deg Q) < L` `⟹` `T =` (roots of `P` as islands) `⊔` (cosets `∖` roots of `Q`). The
last step (M2) goes through verbatim. Two steps do not: the Padé pair of an integral series need not be integral,
so Kronecker (M3) has nothing to bite on; and the twist gives only `Ξ_+^3 ⊔ ς_3Ξ_- = ς_3Ξ_+ ⊔ Ξ_-^3`, which allows
cross-cancellations `ξ_+ = ωξ_-` (`ω^3 = 1`; with `g = 5` as well, ratios in `μ_{15}` survive). The two pure cases
(T1 and its dual) stand; the mixed case is open.

**Why the general moment-window fails** `[D]` (recorded so that it is not retried). T1's first step needs a run
of zeros of `Λ_T` itself. A general line gives only the key equation `S_γΛ_T ≡ Ω \pmod{z^N}` with a head `Ω` of
length `t`; the twist step would need `3t < N`, which is unique decoding (§168 Thm 3). For carrier `×` envelope
with a genuine envelope `E_γ(z^M)` the window gives one linear relation per residue class mod `M`, mixing all slow
coefficients — nothing vanishes termwise (already for a monomial carrier and a three-term envelope); and M3 has
nothing to act on, because `S_γ` is not Galois-stable and `γ` is not a polygon point (in Theorem R⁺ the parameter
`λ = e_d` was). The two-term line and Theorem A escape because their conditions are termwise, `L_j + γL_{j−M} = 0`
with one of the two terms already zero.

---

## 5. The open list, in sharpest form

1. **(★)/(F)** `⟨0⟩` — §3, with the constants `K_L·C_1 + E_F ≤ B = 13.28\,C_1`. Proved for: two-term lines at
   `2M_i/3 < a ≤ M_i` (T1); contracted two-term lines at `M < a ≤ 2M − 1` (Theorem A); pencils, rational families,
   coverings and small-span flats (T3(e)); full classes (T3(d)). On comb lines with monomial carrier at full window (note §204):
   **Theorem C** `⟨any⟩` — a certificate with at most one missing clique carries no new parameter (valid over `𝔽_r`);
   **Theorem D** `⟨0⟩` — with two missing cliques it is periodic unless `|μ_0| = |μ_1|` (mirror law), and on that
   circle it is a clique-by-clique fibre of one polynomial, first instance the twisted set. Note §205 (the certificate as an `n' × M` matrix; periodic `⟺` rank one): **spread inequality** `⟨any⟩` — any `k` cliques carry at most `(k−1)M` points of a rank-`k` base, so a base with `e` missing cliques meets `≥ ke/(k−1) ≥ e+2` cliques (valid over `𝔽_r`); **Theorem E** `⟨0⟩` — a rank-two base meeting exactly `2e` cliques is a half-coset union (equality `⟹` pencils with four polygon fibres `⟹` R⁺); rank two reduces to a primitive case, open as **(Rank₂)**; (Rank) for general `k` is O026 §138(f)'s (A1′). Note §206: every base is the pull-back of a primitive one `⟨any⟩`; the real form in every rank (a trigonometric curve and a moving slab) `⟨0⟩`; **Theorem E_k** `⟨any⟩` — equality `p = ke/(k−1)` forces every part to be a clique minus one coset of `μ_{M/k}` (so Theorem E holds over `𝔽_r`: a rotation count replaces R⁺); primitive rank-two bases have `e ≤ 8` at `n' = 128` `⟨any⟩`; `[X]` a base of rank `≥ 3` can contain `M/2` arbitrary points (**padding**: a half-coset core one half-octave higher), so (Rank) must be stated for *cores* — (Rank-core) — and `\mathrm{Bad}(a) = ⋃_{a'≥a}\mathrm{Bad}^{\rm core}(a')`. Missing: a mechanism for lines whose certificate
   conditions are not termwise — equivalently, O026's (S1-rec) for a non-empty pair-free twist (§126), whose last
   residue over `𝔽_p` is (IB) of O026 §145.
2. **Step B** `⟨0⟩` — T3(c) with holes, layers 1 and 2, `K_L ≤ 13.28 − E_F/C_1`; known `2.74` (`[X]` was `2.62`; see §3).
3. **(K)** `⟨r⟩` — with sub-goal (K-a).
4. **(★′)** `⟨r⟩` — finite.

**Figures that disagree, and which to use** `[X]`/`[D]`. (i) Note §75 gives conditional thresholds
`258.0, 258.0, 252.5, 192.0` bits at `a = 4097, 8192, 8193, 16385`; O026 §123(c) (l. 5818–5822) has free-row
pencils of period `4096` with census `\binom{256}{126} = 2^{251.6}` (O026 rounds it to `2^{254}`) on the rungs `4097…8191`, i.e. a threshold `≈ 380` there: **the
first entry is superseded**; the entries at `8193` and `16385` agree. (ii) At `8192` the note's `3^{82} = 2^{129.97}`
and O026's `3^{128}/256 = 2^{194.9}` are not in conflict: the second is the whole ternary family, the first the
sub-family whose distinctness (★′) certifies. (iii) §198.2 cites §5 for the contraction
`(N, t, a) ↦ (N, t−1, a+1)`; §5's contraction is `N ↦ N − 1` at fixed `a`. The map of §198.2 is multiplication of
the syndrome series by `(1 − x_0z)` at fixed `N` — the one used in Theorem A.

**Dependencies.** M1 → M2; M1, M3, M4, M2 → T1; M5 → T2 → T2b → (★′); C0, T2, M5 → T3; T3, T1 → (★)/(F) → Step B →
junction ← T2b; junction, (K), (★′) → prize. Acyclic; the conclusion uses nothing outside this list.

**The prize is not proved.**
