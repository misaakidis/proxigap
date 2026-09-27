# LANE A — abelian / algebraic / roots-of-unity census (comb lines)

*Lane file of the comb-line half: lines `u = c(X)U(X^M)`, `w = c(X)W(X^M)` and the exact census on them. Symbolic only;
nothing was computed or enumerated; toy hand checks are written out in the text. Tags `[P] [T] [M] [C] [D] [X]`, field tags
`⟨any⟩ ⟨0⟩ ⟨r⟩`. Sources: "the note" `=` `notes/THE_ORTHOCENTRE_THEOREM_20260918.md`, "chain" `=`
`notes/THE_PROOF_CHAIN_20260920.md`, "O026" `=` `notes/PRIZE_PROOF_O026_20260902.md`.*

**The prize is not proved.** Open: (★)/(F), Step B, (K), (★′).

## State of the lane (kept current; last update: round 2 — §224 verification, `π`-pencil audit)

| item | status |
|---|---|
| carriers with roots, certificate criterion | **done** `[P]` `⟨any⟩`: hole lemma (A1), window lemma (A2) — unifies O026 §143 (unaligned) and §150 (aligned) in position space |
| rank one `⟺` periodic with holes (+ slack islands) | **done** `[P]` `⟨any⟩` (A3) |
| Theorem C with roots | **survives verbatim, sharpened** `[P]` `⟨any⟩`, every carrier, every `s` (A4.1) |
| spread inequality with roots | verbatim for `c = V_Z` on the support `T ∪ Z` `⟨any⟩`; for `c_1 = X^{e_0}` it needs the **punctured-window lemma**, `[P]` `⟨0⟩` only (A4.2–3); general `c_1`: only `≥ M − \deg C_e` — open |
| Theorem E_k, pull-back with roots | survive in support / multiset form `[P]` `⟨any⟩`; **depth filter**: `(II)` is vacuous iff `s <` depth (A4.4–5) |
| Theorem D / rank two with roots | `[P]` `⟨0⟩`: a rank-two base at rung `M+s` is a full-window rank-two base of depth `M' > s`, or is doubly annihilated (`e ≥ 3`) (A4.6) |
| census per base at `a = M+1` in units of `C_1` | **done** (A5); **correction**: five-set pencil is `1.35\,C_1` (one root), `1.64\,C_1` (root on the lift of `F`), **`2.74\,C_1`** (carrier rooted in every clique) — the chain's `2.62\,C_1` is a unit conversion of a count that never placed the hole's clique. **A9.3(b) settled (A11): the `π`-pencil, not the five-set pencil, is the known extremal line** — `≈ 1.95\,C_0 ≈ 3.97\,C_1 = 2^{125.09}`; margin to the budget `≈ 3.35×` (`1.74` bits) |
| (Rank₂) | **open**; new `[P]` `⟨0⟩` **anti-periodicity theorem** (A7.2): a rank-two base of depth `M'` has at most `M − M''` points in full cosets of `μ_{M''}` for every `M'' > M'` (for `M_1 = 2`: "the twist is pair-free"); reformulated as the boundary case `d = a' = M` of the window theorem, repeated in every block (A7.3); Lucas, mirror, Kronecker, Lam–Leung each stated with what it gives — none decides it. **A7.2 is now load-bearing at `M = 4`**: it is what gives `p_a ≤ 1` in note §224.4 (verified, A10.3, *primitive* bases only); sharpest form **(Rank₂-flat)**, A11.5 |
| core criterion | `[P]` trivial form: `T` is a core iff every point of `T` is a genuine error (`f_γ(x) ≠ P(x)`), A8.4; matrix form missing |
| insight / directions (opinion only) | A9 `[D]`/`[C]`: (Rank₂) `⟺` one scalar `e_1(T) = 0`, expected `2`-adic; **core `= \mathrm{supp}` of the error, which padding does not touch** — make `μ` primary; unit `C_0 = \binom{n'}{r}`; **flag resolved in A11: yes — O026 §162(e) charges the base layer one unit to *every* pencil, so the `π`-pencil is `≈ 1.95\,C_0 ≈ 3.97\,C_1`** |
| open sub-cases created this round | hole-blind certificates (`z_0 ∈ T`); general reduced carrier `c_1`; kind (B) bases (A4.6) |
| **the one lemma (round 4)** | **A14 — (Match)** `[P]` `⟨0⟩`: a vanishing sum `Σ_kε_kζ^{⟨A_k,b⟩} = 0` of `2`-power roots of unity is a fixed-point-free involution `π` of the `K` monomials with `⟨A_k−A_{π(k)},b⟩ ≡ \tfrac n2[ε_k=ε_{π(k)}]`; solutions `= ⋃_π` cosets of `\ker L_π`; **dichotomy `ρ_π ≥ N` ⟹ sporadic, `≤ (2D\sqrt N)^N`, `m`-free**; stabilisation above `m_0 = ρ\log_2(2D\sqrt ρ)`. **Closes (Inv), two hubs and hub multiplicity in bounded-list form; (Rank₂-flat) is *not* an instance — `ρ−N = −5`** |
| **Step B, round 3** | **A13**: hub classification **re-derived conductor-free** — the criterion `∃x: q \mid (A_c − xB_c)` is `[P]`, `\lvert F\rvert ≥ 2\,\mathrm{codim}K+1` is a degree count, and an ideal pencil **cannot** reach the `Θ(n'^2)` fibre (its linear-type pair parts all collapse): the hub mechanism is `Θ(1)` by proof, so **Lane G's `e^* = 2` count is safe**. (Step B-2) corrected to `f_π = (r−2)/n'^2 ≈ ρ/n'`; gap to §169 `0.45` bits (safety, mean), `2.98` bits (sharpness) `= 2/(ρσ)`; obstruction = §170's **(C)**, `8n'^6` points of `ℙ^2(F_r)` — an accident count. **Direction lemma** for Lane G. **Pairing lemma** (Lam–Leung at `2`) unifies (Rank₂-flat), two hubs and hub multiplicity |
| **Step B, parametric (round 2)** | **A12**: layer weights `w_j = (r)_j(n'−r)_j/(n')_{2j} ≈ (ρσ)^j`; hub mechanism `≈ (2h+\tfrac32)4^{−h} = Θ(1)`; constant-term mechanism `≈ n'ρ^3σ^2/4 = Θ(n')`; crossover `n'_\times = 44.6` (O026's checks at `n' ≤ 64` are below it); **exclusivity theorem** `[P]` `⟨any⟩` (an ideal pencil carries no coefficient-support-`≤2` functional); Step B reduced to **(Step B-2)**, the maximal zero-fibre `1/n'` of a non-collapsing functional |

---

## A0. Conventions (fixed for the lane)

`n = 2^m`, `M = 2^j ∣ N ∣ n`, `n' = n/M`, `k' = N/M`, **`r := (n − N)/M − 1`** (at rate `1/2`: `r = k' − 1`; prize `r = 63`),
`π : x ↦ x^M`, `C_y = π^{-1}(y)`. Word side, **literal locator** `V_T = ∏_{x∈T}(X − x)`. For a function `F` on the labels,
**`λ_F(H) := Σ_{y∈μ_{n'}} y\,F(y)\,H(y)`** on `F[Y]_{≤r}`; `λ_γ := λ_U + γλ_W`, `H_γ = \ker λ_γ`. (`λ_F(Y^i)`, `0 ≤ i ≤ r`, are
the `r+1 = n'−k'` syndromes of `F` for the folded code; `λ_F = 0` iff `F` is a folded codeword.) For a polynomial `G`,
`G = Σ_{ρ<M}X^ρG^{(ρ)}(X^M)` (polyphase components), `Π(G) = \mathrm{span}_ρG^{(ρ)}`, `R^G_y = G \bmod (X^M − y)` (rows),
`G = Σ_iX^{Mi}C^G_i` (blocks, `\deg C_i < M`). The certificate conditions in this convention: `T` (`|T| = n − N − a`) is a
certificate of `(u,w)` at `γ` at rung `a` iff `Σ_{x∈μ_n}(u+γw)(x)\,x^{j+1}V_T(x) = 0` for `0 ≤ j < a` (divided differences
on `J = T^c`, `1/V_J'(x) = xV_T(x)/n`), not both words satisfying them (C0 of the chain).
A carrier is `c ∈ F[X]`, `c ≠ 0`, `\deg c ≤ M−1`; `Z ⊂ μ_n` a set of polygon roots of `c` with `|Z| = s`,
`c = V_Z·c_1`, `\deg c_1 ≤ M−1−s` (`c_1` may have further polygon roots: then the line is also bad higher up). Rung
`a = M+s`, `t = rM − s`. The setting of the note §204–§206 is `c = 1`, `s = 0` (see A6.2 for the other monomials).

## A1. The hole lemma — any line `[P]` `⟨any⟩`

**Lemma A1.** *Let `ℓ^0 = (u^0, w^0)` be any line, `Z ⊂ μ_n`, `|Z| = s`, `ℓ = V_Z·ℓ^0`, and `T ∩ Z = ∅`. Then*
> `T ∈ \mathrm{Cert}_γ(ℓ;\ RS_N,\ \text{rung } a+s)` `⟺` `T ⊔ Z ∈ \mathrm{Cert}_γ(ℓ^0;\ RS_{N−s},\ \text{rung } a+s)` `⟺`
> `T ⊔ Z ∈ \mathrm{Cert}_γ(ℓ^0;\ RS_N,\ \text{rung } a)` *with an agreeing codeword of degree `< N − s`.*

*Proof.* `V_Zf^0_γ = P` on `T^c ⊇ Z` with `\deg P < N` forces `P(z) = 0` on `Z`, so `P = V_ZP^0`, `\deg P^0 < N−s`, and
`f^0_γ = P^0` on `T^c∖Z = (T⊔Z)^c`, a set of `(N−s) + (a+s) = N + a` points. Conversely multiply by `V_Z`. The same
computation with `u^0, w^0` separately shows that non-correlation transfers. ∎

So the two contractions that the chain note keeps apart (`[X]` §200.4: "`N ↦ N−1` at fixed `a`" of note §5 and
"multiplication of the syndrome series by `(1 − x_0z)` at fixed `N`" of note §198.2) are the two sides of one identity.
*If `T ∩ Z = Z'' ≠ ∅`* (`Z' = Z∖T`): the same proof gives `T ⊔ Z' ∈ \mathrm{Cert}_γ(V_{Z''}ℓ^0; RS_{N−|Z'|})` with `Z''` inside the
error set — the roots `Z''` are not used as holes (**hole-blind** certificates). They do not occur in rank one (A3) nor when
`G ∈ F[X^2]` and `s = 1` (A4.5); in general they are an open sub-case.

## A2. The window lemma — comb lines with any carrier `[P]` `⟨any⟩`  *(answer to target (a))*

**Lemma A2.** *Let `u = cU(X^M)`, `w = cW(X^M)`, `\deg c ≤ M−1`, rung `a = M+s`, `0 ≤ s ≤ M−1`, `|T| = rM − s`, and put*
**`G := c·V_T`** (`= c_1·V_{T+Z}`, the locator of the multiset `T+Z` times the reduced carrier; `\deg G ≤ rM + M−1−s`). *Then
`T` is a certificate at `γ` iff*
> **(I)** `λ_γ(G^{(ρ)}) = 0` for `0 ≤ ρ ≤ M−1`, and **(II)** `λ_γ(Y·G^{(ρ)}) = 0` for `M−s ≤ ρ ≤ M−1`
*(and `λ_U, λ_W` do not both satisfy them). Equivalently: every polyphase component of `G` and of `X^sG` lies in `H_γ`;
equivalently, with `λ_γ = Σ_yβ_y\,\mathrm{ev}_y` on any `r+1` nodes (or all `n'` labels, `β_y = yF_γ(y)`):*
> **`Σ_yβ_yR^G_y = 0` and `\deg Σ_yyβ_yR^G_y < M − s`.**

*Proof.* `Σ_xf_γ(x)x^{j+1}V_T(x) = Σ_xF_γ(x^M)x^{j+1}G(x) = M·Σ_yF_γ(y)\,y^{q}G^{(ρ)}(y)` with `ρ ≡ −(j+1) \bmod M`,
`q = (j+1+ρ)/M`, because `Σ_{x∈C_y}x^e = My^{e/M}` or `0`. For `0 ≤ j ≤ M−1`: `ρ = M−1−j`, `q = 1`; for
`M ≤ j ≤ M+s−1`: `ρ = 2M−1−j ∈ [M−s, M−1]`, `q = 2`. Degrees: `\deg G^{(ρ)} ≤ r` for `ρ ≤ M−1−s` and `≤ r−1` for
`ρ ≥ M−s`, so both conditions live in `F[Y]_{≤r}`. The components of `X^sG` are `G^{(ρ−s)}` (`ρ ≥ s`) and `YG^{(ρ−s+M)}`
(`ρ < s`). ∎

Remarks. (i) In the quotient algebras `A_y = F[X]/(X^M − y)`: `R^G_y = c_1·R^{T+Z}_y`, and `c_1` is a unit of `A_y` iff it has
no root on `C_y`. `R^G_y = 0` iff `C_y ⊂ T ∪ Z(c)` — a **clique full up to holes**. (ii) For
`T = π^{-1}(Y_1)∖Z`: `G = c_1·V_{Y_1}(X^M)`, `G^{(ρ)} = (c_1)_ρV_{Y_1}`, zero for `ρ ≥ M−s`: (II) is empty, (I) is
`λ_γ(V_{Y_1}) = 0`. This is the bridge lemma (chain T3(b)) in position space: the direction is `c_1`, supported in
`[0, M−1−s]`, i.e. (reversed) in the window `[a−M, M−1]`. (iii) **Corpus.** O026 §150(b)–(c) is this statement in row space
for *aligned* sets (`T ⊇ D`, `D =` clique minus hole; "`Δ`-polyphase rank", `Δ ↔ c_1`, "the polyphase matrix of `V_UΔ` plus
the shifted row `i = M`" `=` (I)+(II) at `s = 1`), and O026 §143 treats the *unaligned* sets by completion and evaluation rows.
New here: one criterion with no alignment hypothesis (`G = cV_T`), every `s`, and the identification of (II) with
"the agreeing codeword has degree `< N−s`" (A1). (iv) *Hand check* `(n,N,M,s) = (8,4,2,1)`: `r = 1`, `t = 1`, `T = \{x_1\}`,
`G = X^2 − (z_0+x_1)X + z_0x_1`: `G^{(0)} = Y + z_0x_1`, `G^{(1)} = −(z_0+x_1)`. (I)+(II): `λ(Y + z_0x_1) = 0` and
`(z_0+x_1)λ(1) = (z_0+x_1)λ(Y) = 0`. Either `x_1 = −z_0` and `λ_γ(Y − y_0) = 0` (`y_0 = z_0^2`: the clique of the hole, one
`γ`, `C_1 = \binom30 = 1`), or `λ_γ = 0` (`f_γ` a codeword). ✓

## A3. Rank one, contraction, bases `[P]` `⟨any⟩`

**Contraction.** If `C_y ⊂ T ∪ Z(c)` then `G = (X^M−y)\tilde G`, `\tilde G = (c/V_{Z_y})·V_{T∖C_y}` (`Z_y = C_y∖T ⊂ Z(c)`), and
`(G, λ) ↦ (\tilde G, λ((Y−y)·))` is the same problem with `r−1`, **the same `s`** and a carrier that has lost the roots `Z_y`.
So the natural objects are pairs `(G, s)`: *a **base at window `s`** is `G = \tilde c\,V_{\tilde T}` with no clique full up to holes,
`\deg G ≤ eM + M−1−s`, with (I)+(II) for a functional `λ' ≠ 0` on `F[Y]_{≤e}`*; `e` = number of missing cliques,
`k = \mathrm{rank}\,𝐑_G = \dim Π(G)`. **Aligned** base: all of `Z` was contracted away (`\tilde c = c_1`; O026's `T ⊇ D`);
for `c_1 = 1` an aligned base is *exactly a full-window base of the note §204–§206 that satisfies (II) in addition*.
**Unaligned** base: some hole sits in the base (`\tilde T + \tilde Z` is a multiset of `eM` points for `c_1 = 1`).

**Proposition A3 (rank one).** *`\mathrm{rank}\,𝐑_G = 1` iff `T = (π^{-1}(Y_1)∖Z_1) ⊔ I` with `|Y_1| = r`, `Z_1 ⊂ Z(c)`,
`|I| = |Z_1| − s` islands outside `π^{-1}(Y_1)`; then the conditions reduce to `λ_γ(V_{Y_1}) = 0`.* *Proof.* Rank one means
`G = g(X)V(X^M)`, `\deg g < M`. A root `η` of `V` puts the `M` points of `π^{-1}(η)` among the roots of `cV_T`; `\deg c < M`
puts one of them in `T`, so `η` is a label and all of them are in `T ∪ Z(c)`; a double root of `V` would put `M` roots in `c`.
So `V = V_{Y_1}`, `g = (c/V_{Z_1})V_I`. `|Y_1| = r−1` would need `\deg g = \deg c + M − s ≥ M`. With `|Y_1| = r`,
`\deg g = \deg c − s`, so (II) is empty. Here `Z_1 := π^{-1}(Y_1)∖T` and `I := T∖π^{-1}(Y_1)`, and the count of points gives
`|I| = |Z_1| − s`. If `c` has exactly `s` polygon roots then `Z_1 = Z(c)`, `I = ∅`, `T ∩ Z = ∅`: no hole-blind certificate of
rank one. ∎
Islands are slack (same `γ`); the parameters of rank one are the `Y_1` with `|Y_1 ∩ π(Z(c))|`-many available holes `≥ s`:
T2's count. At `s = 1`, one root: `\binom{n'−1}{r−1} = C_1`; roots in `≥ n'−r+1` cliques: `\binom{n'}{r} = \frac{n'}{r}C_1` (`2.03\,C_1`).

## A4. What survives of note §204–§206 at a carrier with roots  *(answer to target (b))*

Notation of A3: a base `(G, s)`, `G = Σ_{i≤e}X^{Mi}C_i`, `\deg C_e ≤ M−1−s`, `μ_i = λ'(Y^i)`. (I) reads `Σ_{i≤e}μ_iC_i = 0`;
(II) reads `Σ_{i<e}μ_{i+1}[C_i]_{≥M−s} = 0` (`[\,·\,]_{≥M−s}` = the top `s` coefficients).

**A4.1 Theorem C⁺ — verbatim, every carrier, every `s`, and sharper `[P]` `⟨any⟩`.** *There is no base with `e = 1`. If a
certificate `T` at `γ` has `r−1` cliques `Y_f` full up to holes and is not of rank one, then `λ_γ ⟂ V_{Y_f}·F[Y]_{≤1}`: `F_γ`
agrees with a folded codeword on the `k'+2` labels `Y_f^c`, i.e. **`γ ∈ \mathrm{Bad}(2M)` with the periodic certificate
`π^{-1}(Y_f)`, and `T` is a padding of it** (so `T` is not a core, note §206.5).* *Proof.* `\tilde G = X^MC_1 + C_0`, `C_1 ≠ 0`,
`\deg C_1 ≤ M−1−s`, rows `yC_1 + C_0`. (I): `μ_0C_0 + μ_1C_1 = 0`. If `μ_0 ≠ 0` then `\tilde G = C_1·(X^M + κ)`; some root of
`X^M + κ` lies in `\tilde T` (as `\deg \tilde c < M`), so `−κ` is a label `y_0` and `C_{y_0} ⊂ \tilde T ∪ Z(\tilde c)`: not a base. So
`μ_0 = 0`, then `μ_1 = 0`; (II) is `μ_1[C_0]_{≥M−s} = 0`, automatic. Non-correlation of `T` is non-correlation of
`π^{-1}(Y_f)` at rung `2M`. ∎ Note §204.2 is the case `c = 1`, `s = 0`, with the weaker conclusion "`π^{-1}(Y_f ∪ \{y\})` is a
certificate" (true for every `y`). Degrees only: **valid over `𝔽_r`.**

**A4.2 Spread inequality — verbatim on the support, for `c = V_Z` `[P]` `⟨any⟩`.** Lagrange on `C_y`:
`R^G_y = (X^M−y)Σ_{x∈C_y∖(T∪Z(c))}a_x/(X−x)`, `a_x = xG(x)/(My) ≠ 0`: row `y` has `d^*_y := |C_y∖(T∪Z(c))|` poles (agreement
points that are *not* roots of the carrier); `m^*_y := M − d^*_y`. `\dim𝒲_G = k ∋ C_e`. For `c_1 = 1`: `C_e = 1`, and the proof
of note §205.3 applies word for word: *any `k` cliques carry at most `(k−1)M` points of `T ∪ Z`*;
`p ≥ \frac{k}{k−1}\big(e − \frac{|T∩Z|}{M}\big)`. `⟨any⟩`, valid over `𝔽_r`. It uses (I) only.

**A4.3 The punctured window `[P]` `⟨0⟩`; spread for a monomial reduced carrier.** For `c_1 = X^{e_0}` (`e_0 ≤ M−1−s`):
`C_e = X^{e_0}`, and a dependency `Σ_{y∈S}b_yR^G_y = b_∞X^{e_0}` gives, for the word `g(x) = b_{π(x)}a_x`, the moments
`Σ_xg(x)x^i = 0` for `i ∈ [0,M−1]∖\{i_0\}`, `i_0 = M−1−e_0` — a window with one puncture.
> **Lemma (punctured window).** *`⟨0⟩` Let `x_1,…,x_w` be distinct points of `μ_{2^∞}`, `w < M = 2^j`, `0 ≤ i_0 ≤ M−1`. If
> `Σ_lg_lx_l^i = 0` for all `i ∈ [0,M−1]∖\{i_0\}` then `g = 0`.* `⟨any⟩` *only `w ≥ \max(M−i_0,\ i_0+1)` follows (two BCH runs).*

*Proof.* `g ≠ 0` iff evaluation at the `x_l` is not onto from `𝓗 = \{q ∈ F[X]_{<M} : q_{i_0} = 0\}`, iff
`V_wX^j ∈ 𝓗` for all `j < δ := M − w`, iff the coefficients `v_p` of `V_w = ∏(X−x_l)` vanish for the `δ` consecutive indices
`p ∈ [i_0−δ+1, i_0]` (with `v_p := 0` outside `[0,w]`). As `v_0, v_w ≠ 0` and `0 ≤ i_0 ≤ M−1`, the run lies strictly inside
`(0,w)`: `δ` consecutive vanishing records `e_q(W)`, `|W| = w = M − δ`. By Lucas `e_q(W) ≡ \binom{M−δ}{q} \pmod π`, odd iff
`\mathrm{bits}(q) ∩ \mathrm{bits}(δ−1) = ∅`. With `2^β ≥ δ > 2^{β−1}`: the residues mod `2^β` disjoint from `δ−1` are the
submasks of `2^β − δ`; consecutive submasks differ by `≤ 2^{β−1} < δ`, and from the largest one, `2^β − δ`, to `2^β` there
are `δ − 1` integers. So every `δ` consecutive integers contain a `q` with `e_q(W)` a `π`-adic unit. ∎ (This is M4 of the
chain at the scale `M`: a run of vanishing records of an `(M−δ)`-set has length `≤ δ − 1`.)
Consequence: **for `c = V_Z·X^{e_0}` the spread inequality holds on `T ∪ Z` in characteristic `0`; over an arbitrary field
the proof gives only `Σ_{S'}d^*_y ≥ \max(M−i_0, i_0+1) ≥ M/2 + 1`**, hence `Σ_{y∈S}m^*_y ≤ (k − \tfrac12)M − 1`. For a general `c_1`
the right side of the dependency is the top block `C_e` (`= c_1` corrected by the first `\deg c_1` records of `T+Z`), and the
method gives `Σ_{S'}d^*_y ≥ M − \deg C_e ≥ s+1` `⟨any⟩` — and `≥ M` iff no `w`-subset `W` of the agreement points with `w < M` has
`[X^p](C_eV_W) = 0` on `w ≤ p ≤ M−1`. **Open:** this for non-monomial `c_1` in characteristic `0`.

**A4.4 Theorem E_k — verbatim on the support `[P]` `⟨any⟩`.** For `c = V_Z`, a base with `T ∩ Z = ∅` of rank `k` meeting exactly
`p = ke/(k−1)` cliques has every part `(T∪Z) ∩ C_y = C_y∖(\text{a coset of } μ_{M/k})`, `T ∪ Z` is `μ_{M/k}`-periodic and
`𝒲_G = F[X^{M/k}]_{<M}` (the proof of note §206.3 uses only the rows, their poles and the constant row `C_e = 1`). So the
extremal bases at rung `M+s` are **level unions minus the holes**: `T = ψ^{-1}(T_1)∖Z` — at `k = 2`, `s = 1` the sets
`\mathrm{lift}(T'')∖\{x\}` of O026 §139. By A4.5 they satisfy (II) iff `s < M/k` (for `s ≥ M/k`, (II) adds
`λ'(Y·G^{(ρ)}) = 0` for the multiples `ρ` of `M/k` in `[M−s, M−1]`: `⌊sk/M⌋` more conditions — for `k = 2` this is the
`Δ`-rank `3` of O026 §150(c), `\mathrm{span}\{H_e, H_o, YH_o\}`).

**A4.5 Pull-back, and the depth filter `[P]` `⟨any⟩`.**
> **Depth filter.** *If `𝒲_G ⊂ F[X^{M'}]` (`M' ∣ M`) and `s < M'`, then (II) is empty.* (`G^{(ρ)} = 0` unless `M' ∣ ρ`, and
> `[M−s, M−1]` contains no multiple of `M'`.) *In general the pulled-back problem at the period `M_1 = M/M'` has window
> `s_1 = ⌊s/M'⌋`.*
> **Pull-back with holes** (`c = V_Z`). *If `𝒲_G ⊂ F[X^{M'}]` with `M' > s`, then `T ∩ Z = ∅`, `T ∪ Z = ψ_{M'}^{-1}(T_1)` and
> `T_1` is a **full-window** certificate (`s_1 = 0`) at the period `M_1` on the `(n/M')`-gon for the same `λ_γ`. Conversely
> for every such `T_1` and every `s`-subset `Z ⊂ ψ^{-1}(T_1)`, `T = ψ^{-1}(T_1)∖Z` is a certificate of `V_Z·ℓ^0` at rung `M+s`.*

*Proof.* `V_TV_Z = G_1(X^{M'})`: the multiset `T+Z` is `μ_{M'}`-invariant; a point of multiplicity `2` would put a whole coset
of `μ_{M'}` (`M' > s` points) inside `Z`. The components of `G_1` w.r.t. `M_1` are the `G^{(M'σ)}`. ∎
So **holes are free below the depth of the base**: a hole costs nothing to a certificate that is `μ_{M'}`-periodic with
`M' > s` — it only has to sit in it. At the prize (`s = 1`) this covers every non-primitive base, in particular all level-`k`
unions, `k ≤ 12`. Primitive bases (`M' = 1`) are the ones that (II) actually constrains.

**A4.6 Rank two with holes; Theorem D `[P]`.** Aligned base, `c_1 = 1`, rank two: `V_{\tilde T} = G(X^M) + F(X)c(X^M)` (note
§204.4). (I): `λ'(G) = λ'(c) = 0`. (II): `f_ρ·λ'(Yc) = 0` for `ρ ≥ M−s`. Hence `⟨any⟩` **either (A) `f_ρ = 0` for
`ρ ≥ M−s`, or (B) `λ' ⟂ ⟨G, c, Yc⟩`.** (B) is impossible for `e = 2`: `λ' ≠ 0` on `F[Y]_{≤2}` forces `G = (αY+β)c`, so
`X^M − κ` divides `V_{\tilde T}` (`κ` the root of `c`): a full clique, or a non-polygon root. `⟨0⟩`: in case (A) the mirror
(`F^* = αF`) gives `f_ρ = 0` for `ρ ≤ s` too, and by note §205.6 `M' = M − \deg F = \mathrm{ord}_0F` is a power of two `≥ s+1`
and `\tilde T` is `μ_{M'}`-periodic:
> **a rank-two base at rung `M+s` is a full-window rank-two base of depth `M' > s` (the converse of the depth filter), or is of
> kind (B), which needs `e ≥ 3` and costs the line `3` conditions instead of `2`.** At the prize rung (`s = 1`): kind (A) `=`
> non-primitive. *A primitive rank-two base — the object (Rank₂) denies — could enter the census of rung `M_h+1` only through
> kind (B) or pulled back from a smaller period.*
Theorem D (`e = 2`) holds verbatim for the multiset `T+Z` when `c_1 = 1` (the mirror law holds for multisets on the circle),
with (II) and its mirror `Σ_j\bar μ_{e−j}[C_j]_{[1,s]} = 0` as two further relations. For unaligned bases at `s = 1` with
`z_0 ∉ T`: `\tilde T ⊔ z_0` is a genuine full-window base through `z_0`, and the same dichotomy applies.

## A5. The census per base at `a = M+1`, in units of `C_1`; reconciliation with O026 §167  *(answer to target (c))*

**A5.1 Completions of a base `[P]` `⟨any⟩`.** Let a base (window `s = 1`) have `e` missing cliques and meet `p` labels. A
certificate is the base plus `r − e` cliques full up to holes on the other `n' − p` labels, and **the hole must be somewhere**:
 - carrier with one root `z_0`, *aligned* base (`y_0 = π(z_0)` not among the `p` labels): the clique of `y_0` is one of the
   completing cliques — **`\binom{n'−p−1}{r−e−1}`** completions;
 - one root, *unaligned* base (`z_0` in the pulled-back support of the base, A4.5): **`\binom{n'−p}{r−e}`**;
 - carrier with a root in every clique (`c = ∏_{y}(X − z_y)`, degree `n' < M/2`; chain T2): every base and every completion has
   a hole available — **`\binom{n'−p}{r−e}`**, and rank one gives `\binom{n'}{r} = \frac{n'}{r}C_1`.
Each completion of a given base has its own `λ' = λ_γ(V_{Y_f}·)`; whether the parameters are distinct is the usual
distinctness question (★-type; `[C]` wherever a census below is called "given distinctness", exactly as in O026 §162, §167).
At the prize (`n' = 128`, `r = 63`, `C_1 = \binom{127}{62}`): `\binom{124}{61}/C_1 = \frac{62·65·64}{127·126·125} = 0.1289`,
`\binom{123}{60}/C_1 = \frac{62·61·65·64}{127·126·125·124} = 0.0634`, `\binom{122}{59}/C_1 = 0.0309`; each further missing
clique at `p = 2e` costs a factor `\frac{(63−e)(65−e)}{(128−2e)(127−2e)} ≈ \frac14`.

**A5.2 The five-set pencil with the hole placed `[P]` (counts) / `[C]` (distinctness).** The five-set pencil is the ideal
pencil `\ker = B_F·F[Y]_{≤r−2}` on `F[Y]_{≤r}` (`λ_γ` a combination of the two evaluations at the roots of `B_F`; O026 §162(b),
§167); it is a statement about the *envelope* only, so it can be combined with any carrier. Its bases: layer 2 — the five
twists `F∖x` (`e = 2`, `p = 4`, five parameters per completion); layer 3 — the supersets `F ∪ x'` (`e = 3`, one parameter per
pair part, O026 §167(c)). For a reduced carrier with `\deg c_1 < M/2 − 1` nothing wraps: the components of
`c_1·(A + X^{M/2}B)(X^M)` are `(c_1)_ρA` and `(c_1)_{ρ−M/2}B`, (II) is empty, and the conditions are `λ_γ(A) = λ_γ(B) = 0` as at
the full window (for `c_1 = 1` this is the depth filter A4.5).

| carrier | rank one | layer 2 | layer 3 | total |
|---|---|---|---|---|
| one root, `y_0 ∉ F^2` | `\binom{127}{62} = 1` | `5\binom{123}{60} = 0.317` | `\binom{122}{59} = 0.031` | **`1.348\,C_1`** |
| one root with `z_0^{M/2} ∈ F` | `1` | `\binom{123}{60} + 4\binom{124}{61} = 0.579` | `\binom{123}{60} = 0.063` | **`1.643\,C_1`** |
| a root in every clique | `\binom{128}{63} = 2.032` | `5\binom{124}{61} = 0.645` | `\binom{123}{60} = 0.063` | **`2.740\,C_1`** |

(Second row: the twist `F∖z_0^{M/2}` is aligned, the four twists through `z_0^{M/2}` are unaligned with the hole in a half-clique.)

**A5.3 Where the hole's clique sits in O026's count `[X]`/`[D]`.** O026 works with `T = T_0 ⊔ D`, `D` = the clique of the hole
minus the hole, and counts `T_0 = \mathrm{lift}(T'')`, `T'' ⊂ μ_{2n'}`, `|T''| = 2(r−1)`: main family "`\binom{128}{62}`"
(§123(c)), layer 2 "`5\binom{124}{60}`", layer 3 "`\binom{123}{59}`" (§167(b)), sizes `\binom{128}{62−j}\binom{66+j}{2j}4^j`
(§145(b)). **In all of these the label of `D`'s clique is nowhere: `T''` is allowed to use all `128` labels, although `D`
occupies one of them** (`T_0 ∩ C_{y_0} = ∅` is forced by `T ⊇ D`, `|T| = t`). With the label reserved the three numbers are
`\binom{127}{62}`, `5\binom{123}{60}`, `\binom{122}{59}` (row 1); with a carrier rooted everywhere the hole's clique is *one of
the full cliques of the certificate* and they are `\binom{128}{63}`, `5\binom{124}{61}`, `\binom{123}{60}` (row 3). The
*ratio* to the main family is `1.348` in both readings and in O026's — that is why `1.35` was stable — but
**`1.35·\binom{128}{62} = 2.62\,C_1` (chain §0, §3; handoff §2) is not the census of any line: `\binom{128}{62}` is neither main
family.** The known lower bound for Step B should read **`2.74\,C_1 = 1.348·\binom{128}{63} = 2^{124.58}`** (given
distinctness; budget `13.28\,C_1`, so the room above the known extremal line is `10.54\,C_1`, not `10.66`). Likewise note
§202.4's "`0.6\,C_1` at `j = 2`" is `0.645\,C_1`. *Toy check* `(n,N,M) = (32,16,4)`: `n' = 8`, `r = 3`, `C_1 = \binom72 = 21`,
rooted everywhere `\binom83 = 56 = \frac83C_1`; a twist (`e=2`, `p=4`) has `\binom41 = 4` completions, or `\binom30 = 1` aligned
with a reserved label. ✓ (consistent with `\binom{n'−p}{r−e}`, `\binom{n'−p−1}{r−e−1}`.)

## A6. Precisions and errors found in the notes

1. **`[X]` census unit conversion** — chain §0 ("five-set pencil `2.62\,C_1`"), §3 Step B ("Known: … `2.62\,C_1 =
   1.35\binom{128}{62}`"), handoff `HANDOFF_20260920_CHAIN.md` §2; source O026 §123(c) table, §145(a)–(b), §162(b), §167(b):
   see A5.3. Correct: `1.348\,C_1` / `1.643\,C_1` / `2.740\,C_1` according to the carrier.
2. **Precision, note §204 preamble and §205 convention.** "Monomial carrier" there is the *single* residue for which
   `S_γ = E_γ(z^M)` (word side: `c = 1`, or its mirror `X^{M−1}`). For `c = X^{e_0}`, `0 < e_0 < M−1`, A2 gives: columns
   `σ < M−e_0` of `V_T` in `\ker λ_γ`, columns `σ ≥ M−e_0` in `\ker(λ_γ∘Y)` — two hyperplanes, not one — and the spread
   inequality's moment window is punctured (A4.3): **§205.3's "it holds over `𝔽_r`" is proved only for `e_0 ∈ \{0, M−1\}`;
   for the other residues it is `⟨0⟩`** (any field: `(k−\frac12)M − 1` instead of `(k−1)M`). Theorem C is not affected (A4.1).
3. **Sharpening, note §204.2.** The conclusion of Theorem C can be read one rung-octave higher: `γ ∈ \mathrm{Bad}(2M)`, `T` is a
   padding — so `e = 1` never contributes a *core* (consistent with §206.5).
4. `[D]` Chain §2 T3 corollary flags O026 l. 5808 (`2M+1−a` directions) against the window `[a−M, M−1]` (`2M − a`): by A2(ii) the
   direction is `c_1` with `\deg c_1 ≤ M−1−s`, i.e. **`M − s = 2M − a` coefficients**; O026's extra one is the row `i = M`
   (`δ_0 = δ_M` coincidence of O026 §150(a)), which carries no free coefficient for a non-geometric functional.

## A7. (Rank₂): what each algebraic tool gives — one new theorem, no decision

Setting: a rank-two base at full window (`c = 1`, `s = 0`; by A4.6 this is also what rung `M+s` sees), characteristic `0`:
`V_T = G(X^M) + F(X)c(X^M)`, `F = Σ_{0<ρ<M}f_ρX^ρ`, `|T| = eM`, no full clique. (Rank₂) `[C]`: `F ∈ ℂ[X^{M/2}]`.

**A7.1 Normal form `[P]` `⟨0⟩`.** `\deg c = e−1` exactly (otherwise `e_j(T) = 0` for `0<j<M`, so `p_j = 0` there, and by M3+M2
`T` is `μ_M`-periodic); normalise `c` monic; by the mirror `c` is self-inversive, so `c(0) ≠ 0`. With
`E_T(z) = ∏_{x∈T}(1+xz) = z^{eM}V_T(−1/z)`:
> **`E_T(z) = A(z^M) + Φ(z)\,C(z^M)`**, `Φ = Σ_{0<j<M}e_j(T)z^j`, `C = c^{\rm rev}` (`C(0) = 1`, `\deg C = e−1`), i.e.
> **`e_{iM+j}(T) = C_i·e_j(T)` for `0<j<M`, `0 ≤ i < e`** — the record blocks are proportional (the "separable records").
`f_ρ = (−1)^ρe_{M−ρ}(T)`; the base is primitive iff `e_1(T) = p_1(T) ≠ 0` (iff `T` is not antipodally balanced, M1), and its
depth is `M' = \min\{j : e_j(T) ≠ 0\}` (note §205.6). At a label `y` with `c(y) = 0` the row is the constant `G(y) ≠ 0`:
**`T` does not meet the cliques over the roots of `c`.**

**A7.2 Theorem (anti-periodicity) `[P]` `⟨0⟩` — new.** *Let `T` be a rank-two base of depth `M'`. For every `M''` with
`M' < M'' ≤ M` (powers of two), `T` contains at most `M − M''` points in full cosets of `μ_{M''}`. In particular a primitive
rank-two base has at most `M−2` points in antipodal pairs, fewer than `M/4` full cosets of `μ_4`, and so on.*
*Proof.* Let `P_H ⊂ T` be the union of the full cosets of `H = μ_{M''}` in `T`, `U_H = T∖P_H`, `u = |U_H|` (a multiple of `M''`).
`E_T = \tilde W(z^{M''})·E_{U_H}(z)`. Take residue classes of exponents mod `M''`: `A(z^M)` and `C(z^M)` sit in class `0`, so
for `j ≢ 0`: `\tilde W(z^{M''})·E_{U_H}^{[j]}(z) = Φ^{[j]}(z)·C(z^M)`. A common root of `\tilde W(z^{M''})` and `C(z^M)` is
`z = −1/x'` with `x' ∈ P_H ⊂ T` and `c(π(x')) = 0`, excluded by A7.1. So `C(z^M) ∣ E_{U_H}^{[j]}`. For `j = M'`:
`Φ^{[M']} ∋ e_{M'}z^{M'} ≠ 0`, so `E_{U_H}^{[M']} ≠ 0` and `(e−1)M ≤ \deg E_{U_H}^{[M']} ≤ u − M'' + M'`; as `M'' ∣ u`,
`u ≥ (e−1)M + M''`. ∎
*Reading.* For the primitive period `M_1 = 2` this is exactly "the twist of a twisted set is **pair-free**" (O026 §138(e), §145);
the theorem is its extension to every `M_1`: **the primitive form of a rank-two base is nearly coset-free at every scale** —
the opposite of the periodic certificates, with nothing in between. It does not contradict the counting candidate of note
§206.4 (`p = 5`, parts `(M/2, M/2, M/2, M/4, M/4)`: parts of size `≤ M/2` can be pair-free), so it does not prove (Rank₂). It
is a rank-two statement (for rank `k ≥ 3` the odd part is `Σ_lΦ_lC_l(z^M)`, no common factor).

**A7.3 The window form `[P]`/`[D]`.** Let `Ξ` be the `e−1` virtual cliques over the roots of `c` (the roots of `C(z^M)`), and `W`
the `M`-point multiset with `E_W = 1 + Φ(z) + b_1z^M`, `b_1 = [Y](A/C)`. Then `E_{T−Ξ} = E_T/C(z^M) = Φ(z) + (A/C)(z^M)`: **the
signed multiset `T − Ξ` has `e_j = 0` for every `j > M`, `M ∤ j`**, and `p_k(T) = p_k(W)` for `k < 2M`, `M ∤ k`. The window
theorem (T1) would now run: `3`-twist `⟹ p_{3k}(W) = ς_3p_k(W)` — available for `k < 2M/3`, needed for `k ≤ M` to pin the
`M`-point head `W`. **(Rank₂) is the window theorem at the boundary `d = a' = M` (T1 needs `a' > 2d`), with the same vanishing
repeated in every later block** — O026 §144(b)'s "full-block record gap", here in all blocks at once. This is the sharpest
form found. `[D]` It is the same barrier as chain §4 ("no twist fits inside the window").

**A7.4 The curve form `[P]` `⟨any⟩`.** With `N_F(v, Y) := ∏_{ω∈μ_M}(F(ωX) − v)\big|_{X^M = Y}` (the norm; the equation of the
rational curve `𝒞_F = \{(F(x), x^M)\}`): **`∏_y(Y − y)^{m_y} = c(Y)^M·N_F(−G/c,\ Y)`**. The graph of the degree-`e` function
`v = −G/c` meets `𝒞_F` in `eM` points, *all* over labels, each the image of a polygon point on time. This is Theorem R⁺ "for
partial fibres" (note §205.6); the obstruction recorded there stands: `v_y` is not a torsion parameter.

**A7.5 Lucas mod `π` `[P]`/`[D]`.** `e_j(T) ≡ \binom{eM}{j}`: every fast record lies in `π`. Finer: over `ℤ[ζ]/2 = 𝔽_2[w]/w^{n/2}`
(`w = ζ − 1`) put `X = 1+u`; since `(1+u)^M = 1 + u^M`, **rank two persists in the variable `u`**:
`∏_{b}(u + w_b) = \tilde G(u^M) + \tilde F(u)\tilde c(u^M)`, `w_b = (1+w)^b − 1`, `v(w_b) = 2^{v_2(b)}`, `\tilde F_σ = Σ_ρf_ρ\binom ρσ`,
and `E_j(w_A) ≡ \binom{a_0}{j}w^j \pmod{w^{j+1}}` with `a_0` the number of odd positions of `T`. Separability then reads
`v(\tilde F_{M−j}) = j` for `j ⊂ a_0` (bitwise), and `v(\tilde c_{e−2}) ≥ M` with equality iff bit `\log_2M` of `a_0` is set: all
consistent. `[D]` At first order parity does not see (Rank₂); a second-order computation in the style of O026 §149 is the next
thing to try, on the smallest case `M_1 = 4`, `e = 2`.

**A7.6 Mirror, Kronecker, Lam–Leung `[P]`/`[D]`.** *Mirror:* `c` self-inversive — its roots are unimodular or in pairs
`η, 1/\bar η`; `e = 2`: `|κ| = 1` (Theorem D). *Kronecker:* `F·c` and `F` have integral coefficients and `c` is monic, so by
Gauss's lemma for content ideals `c` is `𝔭`-integral at every `𝔭 ∤ \mathrm{cont}(F)`; but `\mathrm{cont}(F) ⊂ (π)` (A7.5), so
integrality at `π` is not available — and cannot be in general: for a twisted set `κ = −e_3/e_1` of the four half-labels is a
root of unity only on the reflection families (O026 §165). So Kronecker has nothing to bite on in rank two; it would on `W`
(A7.3) if `W` were pinned. *Lam–Leung:* needs an identity of bounded length among roots of unity; the separability relations
`e_{M+j}e_{j'} = e_{M+j'}e_j` have unbounded length for a primitive base. After pull-back to `M_1 = 2` they become O026
§139 (A′),(B) and §141 `ω_{01}`, where Lam–Leung closes them. No bounded identity was found for `M_1 ≥ 4`.

## A8. Open statements of the lane (sharpest forms), and what is needed

1. **(Rank₂-W)** `⟨0⟩` `[C]`: *if `T ⊂ μ_n` (`eM` points, no full clique) and `e−1` virtual cliques `Ξ` satisfy `e_j(T − Ξ) = 0` for
   all `j > M`, `M ∤ j`, then `e_j(T) = 0` for `0 < j < M/2`.* Known: A7.2 (nearly coset-free at every scale), note §206.4
   (`e ≤ 8`), Theorem E. From lane **G**: a partial-fibre form of R⁺ for the curve `𝒞_F` (A7.4).
2. **Reduced carriers `c_1` that are not monomials** `⟨0⟩`: does `Σ_{S'}d^*_y ≥ M` hold (A4.3)? Equivalent: no `w`-set `W` of
   polygon points, `w < M`, with `[X^p](C_eV_W) = 0` for `w ≤ p ≤ M−1`. From lane **C**: the `𝔽_r` substitute for the
   punctured-window lemma (it is an accident count: runs of vanishing records of an `(M−δ)`-set).
3. **Hole-blind certificates** (`z_0 ∈ T`, A1) and **kind (B)** bases (A4.6): show they are padded or absent.
4. **Step B on comb lines**: with A5 the known extremal line is `2.74\,C_1`; the count of *bases per line* is (Rank-core) — a
   matrix criterion for cores is still missing (lane **O**). The hole lemma suggests the form: `T` is a core at rung `a` iff
   no point `x ∈ T` has an agreeing codeword through the word at `x` — for a comb line, iff `E^γ_{π(x)}(x) ≠ 0` for every
   `x ∈ T` (chain T3(c)); in matrix terms this is a condition on the *residues* `a_x` of the rows of `T^c`, not on `𝐑_T`.

**The prize is not proved.**

---

## A9. Insight and directions  `[D]` / `[C]` — opinion, **not proved material**

*Written at the coordinator's request after round 1 and after reading note §207–§210. No new derivation; every statement
below is `[D]` (a reading) or `[C]` (an expectation) unless it cites a proved item. Nothing here may be quoted as `[P]`.*

**A9.1 Where the proof comes from; which place decides (Rank₂) `[D]`.**
 (a) *The object is torsion already.* In T1 and Theorem A the archimedean place (twist `+` Kronecker) is needed because an
 unknown non-torsion head `Ξ` appears and must be *made* torsion. In (Rank₂) the set `T` is a subset of `ℤ/2^m` from the
 start; the non-torsion quantities (`c_i`, `κ`, the levels `v_y`, the head `W` of A7.3) are *auxiliary*, and A7.6 shows they
 are genuinely non-integral in true examples (`κ = −e_3/e_1` for a twisted set). So Kronecker is the wrong tool not by
 accident: **(Rank₂) is intrinsically a statement about the `ℤ`-module `ℤ[ζ] = ℤ^{n/2}` — "the only cancellation is the
 diameter" (M1) with coefficients that are themselves records — i.e. a statement on the `2`-adic tree of positions.** I
 expect its proof to be an induction on `2`-adic precision (note §209.2(c): at `π` every matrix has rank one; rank appears
 bit by bit; A7.5 shows rank two *persists* in the variable `u = X−1` modulo `2`), not an archimedean argument.
 (b) *Why first-order Lucas is blind:* modulo `π` every locator is `(X^M−1)^e`, rank one. Parity can only see (Rank₂) at the
 precision where rank two first differs from rank one, which is the precision of the first fast record — depth-dependent.
 (c) *One scalar.* By M3 (`p_{gk} = ς_gp_k`) and note §205.6, (Rank₂) is equivalent to: **in a rank-two base with `M ≥ 4`,
 `e_1(T) = Σ_{x∈T}x = 0`** (then `T` is `μ_2`-periodic, pull back, repeat). So the whole conjecture is the vanishing of one
 algebraic integer of `ℓ^2`-mass `eM` that Lucas already puts in `π`, given that all the numbers `e_{iM+1}(T) = C_ie_1(T)`
 are its multiples by one self-inversive polynomial. If an archimedean input enters at all, it is here and in the form of
 the *product formula*: "a short vector satisfying many congruences is zero" (the norm bound on accidents of the note's
 Fence). So my honest answer: **`2`-adic in mechanism, with the archimedean place at most as the final cap; "both at once"
 only in the sense that Kronecker's theorem itself is.** Over `𝔽_r` neither place exists, which is why only the degree
 counts transfer.

**A9.2 Most promising direction; the one to abandon; outline for (Rank₂-W) `[D]`/`[C]`.**
 *Promising:* move the rank calculus from the locator to the **error** (A9.4) and prove the orchestrator's move (i) —
 stability of Theorem E_k by the rotation count with slack — using A7.2 as the second input: the rotation count bounds
 coincidences of parts under `μ_M`-rotations from above, anti-periodicity bounds full cosets from above, the spread
 inequality bounds part sizes from above, while `Σm_y = eM` and `e ≤ 8` (note §206.4) bound everything from below. Four
 field-free-or-nearly inequalities in two unknowns `(p − 2e, M_1)`; I expect them to close rank two for `p ≤ 2e + O(1)`
 and leave a finite window of `(e, p)` for a direct argument at `M_1 = 4`.
 *Abandon:* (i) Kronecker on `c`, `κ` or `W` (non-integral in true examples); (ii) Lam–Leung on the separability identities
 (unbounded length); (iii) second-order valuation computations in the style of O026 §149 *as a general route* — keep one
 test case (`M_1 = 4`, `e = 2`) as a refutation check only.
 *Outline of a proof of (Rank₂-W), as I would attempt it `[C]`:* 1. reduce to "`e_1(T) = 0`" (A9.1(c)). 2. Work modulo `2`
 in `u = X−1`, where rank two persists and the roots `w_b` have valuations `2^{v_2(b)}`: the Newton polygon of
 `∏(u + w_b)` has a vertex at every change of octave of the positions, and a vertex at a *fast* degree is a unit multiple of
 `\tilde c_i\tilde F_σ`; separability makes the vertex pattern of block `i` a translate of that of block `e−1`. 3. Conclude
 that the position tree of `T` is block-self-similar — the numbers `a_v = \#\{b : v_2(b) = v\}` repeat with period `M` in
 the record index — and that this forces `a_0` even with the odd points antipodally paired (the tree form of `e_1 = 0`);
 A7.2 says the opposite (few pairs) for a primitive base: contradiction. Step 3 is the gap; I believe it, I cannot do it.

**A9.3 The constant of Step B `[C]`.**
 (a) *The unit is wrong by design.* With a carrier rooted in every clique the hole is free: the rank-one family is
 `\binom{n'}{r} = 2.03\,C_1` on **every** comb line and at every rung of the octave up to T2's bound. "One carrier, one
 hole, `C_1`" is a sub-case; the honest unit is `C_0 := \binom{n'}{r}`, budget `B = 6.54\,C_0`, five-set line `1.348\,C_0`.
 (b) *A flag for the orchestrator (to verify at O026 §164(a), not claimed):* O026 ranks the `π`-pencil "second at `0.94`"
 against the five-set "`1.35`". The `1.35` includes the rank-one family (`1`); the `0.94` is described as *layer 2 alone*
 ("layers `0,1,3` negligible"). But by M5/T2 the rank-one family exists on every line with its own parameters
 `γ_{Y_1} = −λ_U(V_{Y_1})/λ_W(V_{Y_1})`. **If the `π`-pencil's `0.94` sits on top of its rank-one family, that line is
 `≈ 1.94\,C_0 ≈ 3.9–4.1\,C_1` (rooted carrier) and is the known extremal line, not the five-set.** I could not settle this
 without a derivation; it should be settled before the chain note quotes a lower bound.
 (c) *Expectation:* the true maximum is `(1 + x)\,C_0` with `x ≤ 1.5`, i.e. **between `4` and `5\,C_1`**, attained by a
 rooted-everywhere carrier times an envelope whose 2-dimensional functional pencil has *one* rich layer-2 mechanism.
 *Why only one:* the pencil `P = ⟨φ_1, φ_2⟩` has codimension-2 kernel `K`; the two known mechanisms are structurally
 exclusive — ideal (`K = q·F[Y]`, both `φ_i` two-point at the roots of `q`; one minimal hub per `q`, O026 §167(b)) versus
 constant-term (`φ_1 ∈ \mathrm{span}([Y^0],[Y^{\rm top}])`, the *unique* non-collapsing few-valued functional, O026 §170(b)).
 *What bounds the number of moving bases:* (1) dimension — the line has `≈ 2(r−1)` free parameters and each S-independent
 forced family costs `≥ 2`; (2) Möbius rigidity — three polygon incidences determine the record-ratio map (O026 §170);
 (3) on an ideal pencil, forced twists are returns of a subset-product to the rational curve `Γ` (O026 §167(a)):
 Laurent/Mordell–Lang in characteristic `0`, hubs the only structural returns. None is a theorem with a constant.
 (d) *Is `a^* = 8193` safe?* In characteristic `0`, conditional on (Q): I put **`≈ 75\%`** on Step B `≤ 13.28\,C_1`. The
 margin is a factor `≈ 3` over what I believe is the true maximum, not `5`; the risk is exactly note §208.5's — a symmetric
 superposition (a third mechanism, or two that coexist on a non-ideal pencil), not an asymmetric line. Over `𝔽_r`
 (adding (K)): lower, `≈ 60\%`, because every `⟨0⟩` exclusion of a twist layer becomes a count.

**A9.4 What I think the frame is missing `[D]`.**
 (a) **The core is the support of the error, and the error does not see padding.** For a certificate `(T, γ, P)` put
 `E = f_γ − P`. Padding changes `T` and leaves `P`, hence `E`, untouched; A8.4's criterion says `T` is a core iff `E ≠ 0`
 on all of `T`. So `\mathrm{core}(T,γ) = \mathrm{supp}\,E`, *one object per (parameter, close codeword)* — the classical
 definition of a bad parameter. The "set of size exactly `t`" formalism created padding as an artefact, and `𝐑_T` inherits
 it; `E` does not. **The right primary object is the error array (rank `μ`), at its own rung `a' = N − |\mathrm{supp}E|`;
 the locator array (rank `k`) should be taken of `\mathrm{supp}E` only.** (Rank-core) then needs no separate core criterion.
 (b) So the `(μ, k)` grading is the right frame, with `μ` primary and a third index, the window `s` within the octave
 (A4.5: `s` filters by depth). For a comb line `E_y = F_γ(y)c(X) − P_y(X)`: `μ − 1 ≤` the rank of the codeword array on the
 bad cliques — the interleaved-decoding picture of §210.1 is literally the right one.
 (c) **Field-free discipline needs the carrier residue as a hypothesis** (A6.2): the spread inequality is `⟨any⟩` only for
 `e_0 ∈ \{0, M−1\}`, and for a non-monomial `c_1` it is open even in characteristic `0`. Lane C's transfer list should
 carry this; by first moments the punctured-window lemma is *false* over `𝔽_r` for small `δ` at the scale `M` (there are
 far more `(M−1)`-sets than `r`), so it cannot be rescued by a gate.
 (d) The staircase is **flat** on most of each octave for rooted carriers (T2): the rung inside the octave is bookkeeping,
 the octave is the variable. §209's "octave = level = bit" already says this; the census should be stated per octave in
 units of `C_0(M) = \binom{n/M}{r(M)}`.

**A9.5 Opinions asked by the other lanes `[C]`.**
 *Lane G — carrier `×` envelope only on a coordinate flat `H_{Y_0}`.* The certificate conditions read `f_γ` only on `T^c`.
 For certificates that **contain the unseen cliques**, those cliques are full, contract (A3), and A1–A4 (in particular
 Theorem C⁺, the spread inequality for `c = V_Z`, Theorem E_k, the depth filter) hold **verbatim** with
 `λ' = λ_γ(V_{Y_0^c}·)` — I expect no loss at all, over every field. For certificates that leave part of an unseen clique in
 the agreement set the junk is visible and nothing survives; those must be bounded by Lane G's own means (they are a
 different line as far as my calculus is concerned).
 *Lane C — level and mass of my `⟨0⟩` steps.* (i) Lucas/M4 in the punctured-window lemma: records `e_q(W)` of a `w`-set,
 `w < M`, on the **full `n`-gon**, mass up to `\binom{M}{M/2}`: no gate helps; does not transfer (and is false by first
 moments for small `δ`). (ii) The mirror (Theorem D, A4.6, self-inversive `c`): not an integrality statement — it conjugates
 the *line's* coefficients; `𝔽_r` has no automorphism inducing `x ↦ 1/x`, so it does not transfer at any mass. (iii)
 Kronecker/M3 (through note §205.6, T1): power sums of `eM` points at level `n`, mass `≥ M`: no transfer. **Nothing `⟨0⟩` in
 this lane transfers at the scale where it is used.** What can transfer below the gates lives at the last two levels
 only: first-record identities of twists with `≤ 15` points at conductor `256` (mass `< 15.8`) and `≤ 249` points at
 conductor `128`; products of records (e.g. `e_3 − e_1e_2` of a `4`-twist) already exceed `15.8`.

**A9.6 The one question (to Lane G, who owns `μ`).** *For a comb line and a core `(E, \mathrm{supp}E)`: is `μ = k` — does the
error array of a core have exactly the rank of the locator array of its support (twisted sets: `(2,2)`)?* If **yes**, I
move the whole lane to the error side (where cores are intrinsic, the carrier is explicit, and (Rank-core) becomes "the
codeword array on the bad cliques has rank `k−1` and lies in a fold algebra"); if **no**, the pair `(μ,k)` carries two
independent gradings and Step B must be organised as a double sum, which changes the census bookkeeping of A5.

**The prize is not proved.**

---

## A10. Verification of note §224 (the `L^2` toolkit on flatness) — three items correct, one count wrong, one hypothesis missing

*Round 2, at the coordinator's request: check §224 line by line. No new derivation is claimed beyond the re-derivations
needed to check. Conventions of note §219 (`f` the monic locator, flat value `c` on the virtual clique `vμ_M`,
`ε = f(0) = ∏_{x∈T}x`) and of A7 (`E_T(z) = ∏_{x∈T}(1+xz)`, records `e_j`). Throughout `e = 2`, `t = |T| = 2M`.*

**A10.1 Items 1–3: correct `[P]` `⟨0⟩`, with a shorter route to the identity.** Re-derived independently.
 (a) *The input.* In polyphase form `f(w) = Σ_{ρ<M}w^ρF_ρ(w^M)` one has `F_{M−j}(Y) = (−1)^j(e_jY + e_{M+j})` for
 `0 < j < M` (using `M` even). Rank two with `e = 2` means all `F_ρ` (`ρ ≠ 0`) share the root `V`, so
 **`e_{M+j}/e_j = −V` for every `j`**: §224.1's `κ` is `−V`, and A7.1's `C_1` is `−V`. §219.2's `|V| = 1` is thus
 `κ\barκ = 1` **as an exact identity of algebraic numbers**, and `σ(κ)\overline{σ(κ)} = σ(κ\barκ) = 1` for every `σ`
 because complex conjugation is central in `\mathrm{Gal}(ℚ(ζ_n)/ℚ)` (CM). ✓ So §224.1's deduction
 `\lvertσ(e_j)\rvert = \lvertσ(e_{M−j})\rvert` for every `σ` and every `j` is correct.
 (b) *The exact identity.* Shorter than the note's "equal absolute value at every place ⟹ equal `x\bar x`": the mirror
 law for a set of unimodular points, `e_{t−j}(T) = (∏_{x∈T}x)\,\overline{e_j(T)}`, i.e. `e_{2M−j} = ε\bar e_j`, composed
 with `e_{2M−j} = κ\,e_{M−j}` gives **`e_{M−j} = (ε/κ)\,\bar e_j` exactly**; since `ε\barε = κ\barκ = 1` exactly,
 **`e_{M−j}\overline{e_{M−j}} = e_j\bar e_j`** follows in one line, with no appeal to all the places (the identity at
 `σ = \mathrm{id}` already suffices). The note's route is also valid.
 (c) *The energy formula.* `e_j\bar e_j = Σ_aA_j(a)ζ^a` and `\mathrm{mean}_σσ(ζ^a) = [a≡0] − [a≡n/2]` give
 `‖e_j‖^2 = A_j(0) − A_j(n/2)`. ✓ Cross-check in coordinates: with `n_a = \#\{S ∈ \binom Tj : ΣS ≡ a\}` and
 `w_a = n_a − n_{a+n/2}` (the coordinates of `e_j` in the `ℤ`-basis `\{ζ^a\}_{a<n/2}`, as `ζ^{n/2} = −1`),
 `Σ_{a<n/2}w_a^2 = Σ_{a∈ℤ/n}n_a^2 − 2Σ_{a<n/2}n_an_{a+n/2} = A_j(0) − A_j(n/2)`. ✓ The passage from the ring identity
 to `A_j(a) − A_j(a+n/2) = A_{M−j}(a) − A_{M−j}(a+n/2)` is correct for the same reason (`X^{n/2}+1` is the minimal
 polynomial of `ζ_n`, so the classes `a` and `a+n/2` are the only collisions). ✓
 (d) *Item 3 (far from Sidon)* is correct: `A_j(0) = \binom tj + D_j` with `D_j` the ordered pairs of **distinct**
 equal-sum `j`-subsets, `A_{M−j}(0) ≥ \binom t{M−j}`, `A_j(n/2) ≥ 0`, hence `D_j + A_{M−j}(n/2) ≥ \binom t{M−j} − \binom tj`. ✓
 (The display should say "ordered pairs of distinct `j`-subsets", to match the definition of `E_k`.)

**A10.2 Item 4: the identity is right, the conclusion drawn from it is not `[P]`.** At `(M,e) = (4,2)`, `t = 8`:
 - `‖e_1‖^2 = A_1(0) − A_1(n/2) = 8 − 2p_a` ✓ (`A_1(n/2) = 2p_a`, ordered antipodal pairs);
 - `A_3(0) = 56 + 4E_2 + E_3` ✓ — split by `\lvert S∩S'\rvert`: `3 ↦ \binom83 = 56`; `2 ↦ 0` (two distinct points cannot
   have equal sums); `1 ↦ 4E_2` (`4 = 8−4` choices of the common point); `0 ↦ E_3`;
 - `A_3(n/2) = 30p_a + 4R_2 + R_3` ✓ — `3 ↦ 0`; `2 ↦ 2p_a·\binom62 = 30p_a`; `1 ↦ 4R_2`; `0 ↦ R_3`;
 - hence `4R_2 + R_3 = (56−8) + 4E_2 + E_3 − (30−2)p_a = 48 + 4E_2 + E_3 − 28p_a` ✓, `≥ 20` for `p_a ≤ 1`, `≥ 48` for
   `p_a = 0` ✓.

 **`[X]` on "at least five unordered relations".** `E_k, R_k` are defined in §224.4 as counts of *ordered* pairs, so with
 `u_2, u_3` the numbers of **unordered** relations, `R_2 = 2u_2`, `R_3 = 2u_3`, and `4R_2 + R_3 ≥ 20` reads
 `8u_2 + 2u_3 ≥ 20`, i.e. **`4u_2 + u_3 ≥ 10`**, whose minimum of `u_2 + u_3` is **`3`** (three length-4 relations), not
 five — and **`6`** in the pair-free case (`4u_2 + u_3 ≥ 24`). The figure `5` is what one gets by reading the `R`'s in
 the display as unordered while deriving them as ordered. (The same slip would read the headline "twenty subset-sum
 coincidences" as a relation count: `20` is the weighted quantity `4R_2+R_3`. Correct headline: *weight twenty, i.e. at
 least three relations of length `≤ 6`*.) Nothing else in §224 is affected: the route — bounded-length vanishing sums
 among `2`-power roots of unity — survives with a weaker but still non-trivial input.

**A10.3 The missing hypothesis: `p_a ≤ 1` needs the base to be *primitive* `[P]` `⟨0⟩`.** A7.2 bounds the points lying in
full cosets of `μ_{M''}` only for `M'' > M'`, where `M' = \mathrm{depth}(T) = \min\{j : e_j(T) ≠ 0\}`. At `M = 4`, `e = 2`
the value `p_a ≤ 1` comes from `M'' = 2`, which requires `M' = 1`, i.e. **`e_1(T) ≠ 0`** — exactly primitivity (A7.1).
The hypothesis is load-bearing, not cosmetic: a depth-`2` rank-two base at `M = 4` is `μ_2`-periodic, has `p_a = 4`, and
the identity then reads `4R_2 + R_3 = 4E_2 + E_3 − 64`, which is consistent (`E_2 ≥ 24`, since `\{x,y\}` and `\{−x,−y\}`
always have equal sums) but yields **no lower bound on `R_2, R_3` at all** — "`≥ 20`" is false for such a base. Since
(Rank₂) at `M = 4` is by definition about primitive bases (note §218.1, §219.4(iv)), §224.4 is correct in context; the
word "primitive" should be inserted, and the citation should read *A7.2 with `M'' = 2`, `M' = 1`*. *A7.2's proof
re-verified at this instance:* `u ≥ (e−1)M + M'' = 4 + 2 = 6`, so `\lvert P_H\rvert ≤ 8 − 6 = 2`, i.e. `p_a ≤ 1`. ✓

**A10.4 Reading, and the target it produces `[D]`.** §224 is sound; its two defects are a bookkeeping slip (ordered vs
unordered) and an implicit hypothesis. Its real content, which I endorse, is that flatness at `M = 4` forces `T` into the
**vanishing-sums regime** with relations of length `4` or `6` — the regime where O026 §139/§149, Conway–Jones and
Lam–Leung do apply. This answers A7.6's objection for the first time: there the separability identities had *unbounded*
length for a primitive base, and here a **bounded** identity is *forced*, not assumed. Target for the next round:
> *no `8`-subset `T ⊂ μ_{2^m}` with at most one antipodal pair carries three disjoint relations
> `b_i + b_j − b_k − b_l ≡ n/2` or `b_i+b_j+b_k − b_l−b_m−b_p ≡ n/2`, with all four arc counts even (note §219.3) and
> `\lvert e_1\rvert = \lvert e_3\rvert ≠ 0` (§218.1).*
Finite, bounded-length, and with a field-free hypothesis — the first form of (Rank₂) at `M = 4` that a classical theorem
could close.

**The prize is not proved.**

## A11. The `π`-pencil audit (A9.3(b), flagged in round 1b) — settled: the `π`-pencil **is** the known extremal line

*Read for this: O026 §162(b), (d), (e), §163, §164(a), (b), §165, §167. The question put to the lane: is "`0.94`" the
`π`-pencil's layer-2 census alone, and does it sit on top of that line's own base (rank-one) family?*

**A11.1 What O026 actually charges to each pencil `[D]` (quotations located).**
 (a) **§162(b):** "the extremal census at 8193 is at least **`C(128,62)(1 + 5·0.0634 + 0.03) ≈ 1.35·C(128,62)`**" — the
 five-set pencil's `1.35` is explicitly `1` (**base layer**) `+ 0.317` (layer 2, five classes per pair part) `+ 0.031`
 (layer 3).
 (b) **§162(e):** "crude bounds spend `1 + 0.925 + 4.15 = 6.08` of the `6.84` units of the allowance at layers `0, 1, 2`
 (**base**, one certificate per layer-1 set, five per set at layer 2)" — **the base layer is charged one unit to *every*
 pencil**, not to the five-set pencil alone. *(Unit check: the chain's budget `13.28\,C_1 = 6.85\,\binom{128}{62}` —
 O026's "`6.84` units" and the chain's budget are the same number.)*
 (c) **§164(a):** the `π`-pencil's "census at layer 2: `≈ 307.8·2^{115.72} = 2^{124.0} = 0.94·C(128,62)`, **layers 0, 1, 3
 negligible** (base needs `e_1(S) ∈ μ_{256}`, impossible by the parity principle; layer 1 needs `e_1(S)` a prescribed
 value; at `\lvert S\rvert = 59` the top-coefficient trick fails)".
 (d) **§165:** "the conjectured sharp form of (β″) is `2^{115.7}·308` with the **`π`-pencil extremal**" — O026 itself
 calls the `π`-pencil extremal *at layer 2*.

**A11.2 The verdict `[P]` (bookkeeping) / `[C]` (distinctness, as everywhere in A5).** §164(a)'s "layer 0 negligible" is a
statement about the `π`-pencil's **own capture mechanism** at the base layer: a pure pair part `S` (`\lvert S\rvert = 62`)
is captured by that mechanism only if `φ_1(\tilde W_S) = 0`, i.e. `e_1(S) = ±π_S/α ∈ μ_{256}`, killed by the parity
principle. It is **not** the statement that the line carries no base-layer certificates. The base family is the rank-one
family of A3 / note §217: for every `63`-set of labels `Y_1`, `π^{-1}(Y_1)` minus the hole is a certificate at the single
parameter `γ_{Y_1}` solving `λ_γ(V_{Y_1}) = 0` — **one** linear condition on `γ`, always solvable, on every line
(note §217: "the main term is free for every line"; O026 §162(e): the base unit is charged to every pencil). Hence:
> **`0.94` is the `π`-pencil's layer-2 census alone, and it does sit on top of that line's own base family. The
> comparison "five-set `1.35`, `π`-pencil second at `0.94`" of §164(a)/(b) is apples to oranges: `1.35` includes the base
> unit and `0.94` does not.** Corrected: five-set `1.35`, **`π`-pencil `≈ 1.95`** — the `π`-pencil is the known extremal
> line. `[X]` on O026 §164(a)'s "the `π`-pencil second at `0.94`" and §164(b)'s "the extremal census … remains the
> five-set pencil's `1.35·C(128,62)`"; `[X]` on the chain's `2.74\,C_1` **as the known lower bound for Step B** (the
> five-set number itself, A5.2–A5.3, stands — it is simply no longer the maximum).

**A11.3 The corrected figures `[P]` (counts) / `[C]` (distinctness).** Recomputed in the lane's corrected bookkeeping
(A5.1–A5.3: the hole's clique must be placed), carrier rooted in every clique, unit `C_0 := \binom{128}{63} = 2.032\,C_1`:
 - base (rank one): `\binom{128}{63} = 1.000\,C_0`;
 - layer 2: the pair parts are the `61`-sets `S ∋ y_3` with `π_S = π_0`, `≈ \binom{127}{60}/128` of them; the multiplier
   is `E[m_S(m_S−1)] = 64·63·\frac{67·66·65·64}{128·127·126·125} = 289.7` (O026's `307.8` is the value at
   `\lvert S\rvert = 60`); with `\binom{127}{60}/\binom{128}{63} = \frac{63·62·61}{128·67·66} = 0.4210`, layer 2 is
   `0.4210·289.7/128 = 0.953\,C_0` (O026's own bookkeeping gives `0.936`, so the layer ratio is stable to `2\%` — as
   A5.3 predicted; what moved is the *base unit*, which O026 omitted for this one pencil);
 - layers 1, 3: negligible (§164(a)).

| line | base | layer 2 | layer 3 | total | in `C_1` | `\log_2` |
|---|---|---|---|---|---|---|
| five-set pencil (A5.2, row 3) | `1` | `0.317` | `0.031` | `1.348\,C_0` | `2.74\,C_1` | `2^{124.58}` |
| **`π`-pencil** | `1` | `0.953` | — | **`1.953\,C_0`** | **`3.97\,C_1`** | **`2^{125.09}`** |
| budget | | | | `6.54\,C_0` | `13.28\,C_1` | `2^{126.83}` |

> **Known lower bound for Step B: `≈ 3.97\,C_1 = 2^{125.1}` (the `π`-pencil), not `2.74\,C_1`.** Margin to the budget
> **`3.35×` `=` `1.74` bits** (O026 §162(b)'s "`2.35` bits" was measured against the five-set line). Room above the known
> extremal line: `9.31\,C_1`, not `10.54\,C_1`.

**A11.4 Consequences `[D]`.** (i) The chain note (§0, §3), the chain handoff, note §207/§217 and
`notes/fig_proof_chain.svg` should quote `≈ 3.97\,C_1` (conservatively `≈ 3.9\,C_1`) wherever `2.74\,C_1` now stands,
with the margin `≈ 3.4×`. (ii) A9.3(c)'s expectation ("the true maximum is `(1+x)C_0` with `x ≤ 1.5`, i.e. between `4`
and `5\,C_1`") is now met from below by an *explicit* line at `x = 0.95`: the gap between the known and the believed
maximum is a factor `≤ 1.3`, not `≈ 1.5`. (iii) A9.3(c)'s structural claim survives and sharpens: the two known rich
mechanisms — ideal (five-set, `x = 0.35`) and constant-term (`π`-pencil, `x = 0.95`) — are structurally exclusive, and
the *second* is the richer. Step B's constant is therefore the question **"can one pencil carry two constant-term-type
captures, or one with a multiplier larger than `m_S(m_S−1)`?"** — note §208.5's symmetric superposition, now with a
named mechanism to superpose. (iv) Confidence that `a^* = 8193` is safe in characteristic `0`: unchanged at `≈ 75\%` —
this is a better lower bound, not a new mechanism, and it is still `3.4×` inside the budget.

**A11.5 Sharpest open statement of the lane, re-stated `[C]` `⟨0⟩` — (Rank₂-flat).**
> *Let `T ⊂ μ_{2^m}`, `\lvert T\rvert = 2M`, `M ≥ 4`, containing no coset of `μ_M`, and let `f = ∏_{x∈T}(w − x)`. If `f`
> is constant on some coset `vμ_M`, then `e_1(T) = 0`* — equivalently (note §221.1) every clique profile of `T` has
> `u`-adic depth `≥ M−2`; equivalently `T` is a union of cosets of `μ_{M/2}`, contradicting primitivity.
Known towards it: Theorem E / E_k and `R^{rel}` (the equality case, every field); A7.2 (a primitive rank-two base is
nearly coset-free at every scale); note §206.4 (`e ≤ 8`); the even-arc lemma and the arc law (§219.3, §220); the depth
law and the Smith/Fitting minor reduction (§221); and now the additive-energy identity
`e_j\bar e_j = e_{M−j}\bar e_{M−j}` (§224, verified in A10), which at `M = 4` forces **three** bounded-length vanishing
sums. Missing: the (E)-step — an inequality forcing one `p×p` minor of the carry-twisted system to have valuation
`≤ 2` (§221.3) — or a classical closure of the `M = 4` vanishing-sums statement of A10.4.

**The prize is not proved.**

## A12. Step B, parametrically: the layer weights, the two mechanisms as functions of `(n', k')`, and an exclusivity theorem

*Round 2, second task (Step B is now the critical path). Everything in `(n, N, a, M_h, e, k, p)`; prize numbers only as
checks. Fixed: `n' = n/M_h`, `k' = N/M_h`, **`r = n' − k' − 1`** (A0), rate `R := k'/n'`, **`ρ := r/n' = 1 − R − 1/n'`**,
`σ := 1 − ρ`. Units `C_1 = \binom{n'−1}{r−1}`, **`C_0 = \binom{n'}{r} = \tfrac{n'}{n'−r}C_1`** (`= 2.032\,C_1` at the prize).
`(x)_j` is the falling factorial. Rung `a = M_h + 1`, `s = 1`, carrier rooted in every clique.*

**A12.1 The layer decomposition and its weights `[P]` `⟨any⟩`.** At rung `M_h+1` a certificate has `T ⊔ Z` a union of
`2r` cosets of `μ_{M_h/2}`, i.e. a set `T_1 ⊂ μ_{2n'}` with `\lvert T_1\rvert = 2r`: a **pair part** `S` of `r−j` antipodal
pairs (`= r−j` full cliques) and a pair-free **twist** `c` of `2j` points over `2j` labels. In the language of A3–A5 this
is exactly *a rank-two base with `e = j`, `p = 2e`* — **Theorem E's equality case** — plus `r−j` full cliques. Hence
> **`\mathrm{census}(P)/C_0 = Σ_{j≥0} w_j\,N_j(P)`**, `N_j(P) :=` the number of twist classes the pencil forces per pair
> part at layer `j`, and **`w_j := \binom{n'−2j}{r−j}/\binom{n'}{r} = \dfrac{(r)_j\,(n'−r)_j}{(n')_{2j}}`**.

*Asymptotics.* `w_j ≈ (ρσ)^j`, **`= 4^{−j}` at rate `½`** (exact: `0.2519, 0.06347, 0.01599, 0.00403` for `j = 1..4`) —
this is A5.1's "each further missing clique at `p = 2e` costs a factor `≈ ¼`", now with a closed form and a reason: one
extra missing clique costs one label from `r` and one from `n'−r` out of `(n')_2`. `w_j` is maximal at `R = ½`
(`ρσ ≤ ¼`): **the fold's own rate is the worst rate for the layer weights.** `N_0 = 1` always (A11.2: the base layer is
one free linear condition on `γ`, on every line, every field, every carrier), so `\mathrm{census} ≥ C_0` universally. A
"superset" family (all `F ∪ \{x'\}` sharing one certificate, O026 §167) has the smaller weight
**`v_{h+1} := \binom{n'−(2h+1)}{r−(h+1)}/\binom{n'}{r} = \dfrac{(r)_{h+1}(n'−r)_h}{(n')_{2h+1}} ≈ 2^{−(2h+1)}`**.

**A12.2 The mechanisms, not the families `[P]`/`[D]`.** A *mechanism* is a family of `(S, c)` of density bounded below
independently of `\lvert F\rvert` (as against accidents, of density `\lvert F\rvert^{-1}`). By O026 §162(c)/§166 the
multiplier at layer `2` is the fibre of the annihilator `q_S ∈ ℙ^2`, of which there are two types:

*(Retrofitted per the programme rule: every census constant carries its **power of `n'`**, its **conductor of verification**, and a crossover estimate.)*

| type | when | fibre (multiplier) | mechanism | census `/C_0` | power of `n'` | conductor verified | crossover |
|---|---|---|---|---|---|---|---|
| **base** | always | `1` | free (one condition on `γ`) | `1` | `n'^0` | none needed, `[P]` | — |
| **linear** `e_3 = τe_1` | `S` pierced at layer 1, rank 2 | `\tfrac{n'(n'−2)}2` for `τ` polygon; `O(1)` else | **constant-term (`π`-)pencil** | **`≈ \tfrac{n'ρ^3σ^2}{4}`** | **`n'^{+1}`** | `[T]` at `n' = 16` only (O026 §164(a)) | — |
| **quadratic** | `K = qF[Y]_{≤r−2}` ideal | `2h+1` per hub | **hub pencil**, `q = B_F` | **`(2h+1)w_h + v_{h+1} ≈ \tfrac{2h+3/2}{4^h}`** | **`n'^0`** — `[P]` in A13.1(c), *not* from conductor data | criterion `[P]`; the *enumeration* `[T]` at `n' ≤ 32` | vs `π`: `n'_× = 44.6` |
| non-polygon `τ`-fibre "`≤ 40`/`≤ 20`" | quadratic-type `S` | `≤ 20` classes | accident | `≤ 20\,w_2·f` | **assumed `n'^0`** | `[T]` at `n' = 16, 32` only | **unresolved — A13.5(1)** |
| `I`-fibre "exactly `4`" | bookkeeping of classes | — | — | factor `2` in the multiplier | **assumed `n'^0`** | `[T]` at `n' ≤ 32` | flag, A13.5(3) |
| hub multiplicity "`≤ 5` on a quadratic line" | — | `5·\#\{\text{hubs sharing }q\}` | — | `×\#\text{hubs}` | `n'^0` iff one hub | `[T]` at `n' ≤ 16` | **= the two-hub question, A13.4** |

 *(a) The constant-term census, derived.* `φ_1 = [Y^0] + α[Y^{D}]` with `D = \deg(W̃_S·A_c)` at layer `1`: since `W̃_S` is
 monic, `φ_1((Y+κ)W̃_S) = κπ_S + α` — **the top-coefficient trick turns the capture into a *product* condition
 `π_S = −α/κ` on the pair part**, whose fibre is `1/n'` of all pair parts, and by O026 §170(b) `1/n'` is the *largest*
 zero-fibre of a non-collapsing linear functional on locators. Then `\#\{S\} = \binom{n'−1}{r−3}/n'` and the multiplier is
 `E[m_S(m_S−1)] = \tfrac{n'}2(\tfrac{n'}2−1)\tfrac{(n'−r+2)_4}{(n')_4}`, giving
 > **`\mathrm{census}_2(π)/C_0 = \dfrac{(r)_3}{n'^2(n'−r+1)(n'−r+2)}·\dfrac{n'}2\Big(\dfrac{n'}2−1\Big)\dfrac{(n'−r+2)_4}{(n')_4} \;≈\; \dfrac{n'\,ρ^3σ^2}{4} \;=\; \dfrac{n'(1−R)^3R^2}{4}`** (exact `0.9527` at the prize; `n'/128 = 1.000`).

 *(b) The hub census, derived.* `K = qF[Y]_{≤r−2}` with `q` monic quadratic forces `q = B_F` for its minimal hub, and
 `\deg B_F = h` for `\lvert F\rvert = 2h+1`, so **`h ≥ \deg q = \mathrm{codim}\,K = 2`: the minimal hub has
 `2\,\mathrm{codim}K + 1 = 5` points** — a parametric reason for "five", not a coincidence. Census
 `= (2h+1)w_h + v_{h+1} ≈ (2h + \tfrac32)4^{−h}`, maximal at `h = 2`: **`≈ 5.5/16 = 0.344`** (exact `0.3485`),
 *independent of `n'`*.

**A12.3 The consequence `[D]` — why the ordering flips with `n'`.** The hub mechanism is `Θ(1)·C_0`; the constant-term
mechanism is **`Θ(n')·C_0`**. They cross at
> **`n'_\times = \dfrac{4\,(2h+3/2)\,4^{−h}}{ρ^3σ^2}\Big|_{R=½,\,h=2} = 44.6`** (exact value from the finite formulas).

So for `n' ≤ 32` the five-set (hub) line is extremal and for `n' ≥ 64` the `π`-pencil is — **and O026's exhaustive
verifications are at conductors `16, 32, 64` (§162(a), §164(a)), i.e. on the wrong side of the crossover.** That, and not
an error of counting, is why the campaign carried "five-set extremal" up to the prize, where `n' = 128` and the
`π`-pencil wins by `2.7×` at layer 2. *(A11 found the base-unit omission; this says why nobody looked.)* It also shows
`\mathrm{census}/C_0` is **not** scale-invariant: at fixed rate the margin shrinks like `1/n'`, and the prize sits exactly
where the linear-in-`n'` term reaches the free base unit (`n'/128 ≈ 1`).

**A12.4 Exclusivity: the two mechanisms cannot be carried by one pencil `[P]` `⟨any⟩` — new.**
> **Proposition.** *Let `P ⊂ (F[Y]_{≤r})^*` be `2`-dimensional with `K = P^⊥ = q·F[Y]_{≤r−2}` an ideal, `q` separable of
> degree `2`, roots `z ≠ z'`, `zz' ≠ 0`. If `r ≥ 4` then no non-zero `ψ ∈ P` has coefficient support of size `≤ 2`; in
> particular none is of constant-term type `[Y^0] + α[Y^{D}]`.*
> *Proof.* `K` an ideal with `q` separable gives `P = ⟨\mathrm{ev}_z, \mathrm{ev}_{z'}⟩`, so every `ψ ∈ P` has coefficient
> vector `(c_1z^i + c_2z'^i)_{i≤r}`. A support of size `≤ 2` inside `[0,r]` leaves two consecutive indices `i, i+1` with
> `c_1z^i + c_2z'^i = c_1z^{i+1} + c_2z'^{i+1} = 0`; the determinant of that `2×2` system is `c_1c_2z^iz'^i(z'−z) ≠ 0`
> unless `c_1 = c_2 = 0`. ∎ *(Field-free; uses only `r ≥ 4`, `z ≠ z'`, `zz' ≠ 0`.)*

Two further superposition questions, with verdicts:
 (i) **Two constant-term mechanisms on one pencil: impossible `[P]`.** The trick is tuned to one degree `D`, i.e. to one
 layer; a second member `[Y^0] + α'[Y^{D}]` of the same pencil gives `κ = −α/π_S = −α'/π_S`, so `α = α'`; at a different
 degree `D' ≠ D` the two conditions needed *at one layer* are not both structural (O026 §164(a): "at
 `\lvert S\rvert = r−3` the top-coefficient trick fails" — `[Y^{D}]` then reads `e_1(S)`, a field value of fibre
 `\lvert F\rvert^{-1}`, not the leading `1` of a monic locator). **One pencil, one layer, one constant-term mechanism.**
 (ii) **Two hubs on one ideal pencil: open, and it is a roots-of-unity question `[C]`.** `q = B_F` is *determined* by
 `(e_2(F), e_4(F))`, so a second minimal hub `F'` needs `e_2(F') = e_2(F)`, `e_4(F') = e_4(F)` with all `10` points in
 `μ_{2n'}` — two vanishing-sum conditions among roots of unity, exactly this lane's machinery (A7.6; O026 §139, §149;
 Conway–Jones; Lam–Leung). Excluded empirically at `n' ≤ 32` (O026 §162(a): at most five twist points on a genuinely
 quadratic line). **Even if it fails the gain is bounded: `+5w_2 + v_3 ≈ +0.35\,C_0` per extra hub.**

**A12.5 The reduction of Step B to one statement `[P]` (reduction) / `[C]` (the statement).** With `F_{\rm poly}(P)` the
number of pair parts pierced at layer 1 with *polygon* record ratio and rank 2,
> `\mathrm{census}_2(P) ≤ F_{\rm poly}(P)·\tfrac{n'(n'−2)}2 + O(1)·\#\{\text{other pierced }S\} + \text{accidents}`,
and the catastrophic case is real: a pencil piercing *every* pair part with polygon `τ` at rank 2 would have census
`w_2·\tfrac{n'(n'−2)}2 ≈ 512\,C_0`, `78×` the budget. What forbids it is O026 §170(b) (Möbius rigidity: the
non-collapsing functionals with fibre `≥ 1/n'` are exactly the constant-term type) plus the rank condition (evaluation
captures at `y' ∈ S` collapse to one certificate). Hence
> **(Step B-2) `⟨0⟩` `[C]`** — *for every non-collapsing pencil `F_{\rm poly}(P) ≤ \tfrac1{n'}\binom{n'}{r−2}`* — with
> equality for the `π`-pencil. **Given (Step B-2) and A12.4, every line has layer-2 census `≤ \tfrac{n'ρ^3σ^2}4 C_0` and
> total `≤ \big(1 + \tfrac{n'ρ^3σ^2}4 + \text{layers} ≥ 3\big)C_0`** — at the prize `≈ 1.95\,C_0 = 3.97\,C_1` against
> `B = ε\lvert F\rvert = 6.54\,C_0 = 13.28\,C_1`.

*If exclusivity failed in the worst imaginable way* (one pencil with the constant-term mechanism **and** two hubs):
`1 + 0.953 + 2(0.348) = 2.65\,C_0 = 5.4\,C_1`, still `2.5×` inside the budget. **So Step B is not decided by the
superposition question; it is decided by (Step B-2)** — the maximal zero-fibre of a non-collapsing functional, i.e.
O026 §169–§170's residue (the three-incidence loci in `\mathrm{PGL}_2`), which is again a *polygon-incidence* statement,
the same kind of object as (Rank₂-flat).

**A12.6 Ranked next moves for this lane `[D]`.** 1. **(Step B-2)** for constant-term-free pencils: O026 §169's shift
recursion `P_{n−m}(D_m) ≤ 2/(n'+1−n+m) + P_{n−m−1}(D_{m+1})` is `0.6`–`2.5` bits short; the missing input is that the
explicit quadratic `Q_{S''}` rarely has two polygon roots — a `μ_{2n'}`-incidence statement. 2. Close (ii) of A12.4 (two
`5`-subsets of `μ_{2n'}` with equal `e_2, e_4`) — bounded-length vanishing sums, the same tool A10.4 needs. 3. Layers
`≥ 3`: `w_3 ≈ 4^{−3}`, so a layer-3 mechanism needs multiplier `≳ 60` to matter; by O026 §168 a degenerate small pencil
at layer `j` costs `j−1` conditions, which a `2`-dimensional pencil can pay only once — a third exclusivity statement to
make precise.

**The prize is not proved.**

## A13. The hub classification re-derived parametrically; (Step B-2) quantified; the direction lemma for Lane G; the crossover sweep

*Round 3. Header contract on each new result: tags, then `fold: → X; place: → Y` or `not found, swept …`.
`[C]`-corrections to A12 are marked. Notation of A12.*

**A13.1 The hub classification, from scratch and conductor-free `[P]` `⟨any⟩`.**
*fold: → O026 §167 (the `μ`-curve criterion `Π_{x∈c}μ(x) ∈ Γ`) and §162(b) (the five-set identity); place: not found, swept NS1003 §32/§47/§48 — this is a degree count, it has no archimedean face.*

 **(0) The exact criterion, re-derived.** `K = qF[Y]_{≤r−2}` with `q` monic of degree `2 = \mathrm{codim}\,K`, separable, roots
 `z ≠ z'` (neither a label). Then `P = ⟨\mathrm{ev}_z, \mathrm{ev}_{z'}⟩`, and a twist `c` at layer `j` is pierced for a pair part `S` iff
 `\det\begin{pmatrix}W̃_S(z)A_c(z) & W̃_S(z')A_c(z')\\ W̃_S(z)B_c(z) & W̃_S(z')B_c(z')\end{pmatrix} = W̃_S(z)W̃_S(z')\big[A_c(z)B_c(z') − A_c(z')B_c(z)\big] = 0.`
 For `S` coprime to `q` the prefactor is non-zero, so the condition **does not depend on `S`**:
 > **`c` is forced `⟺` `A_c(z)B_c(z') = A_c(z')B_c(z)` `⟺` `∃x ∈ ℙ^1(\bar F) : q \mid (A_c − xB_c)`.**
 This is a *proof of the criterion*, field-free and conductor-free (it is O026 §167's `μ`-curve statement in linear algebra).

 **(a) "The minimal hub has `2\,\mathrm{codim}K + 1` points" is a PROOF, not an observation `[P]`.** With `C_{c⊔\{x\}} = (X−x)C_c`
 one gets `A_{c⊔\{x\}} = YB_c − xA_c` and **`B_{c⊔\{x\}} = A_c − xB_c`** (O026 §162(b), checked symbolically over `ℚ(x_1..x_5)`).
 `A_c` is monic of degree `j` and `\deg B_c ≤ j−1`, so `B_{c⊔\{x\}}` is monic of degree `j`. The criterion is
 `q \mid B_{c⊔\{x\}}`, so **`j ≥ \deg q = \mathrm{codim}\,K`, i.e. `\lvert F\rvert = 2j+1 ≥ 2\,\mathrm{codim}K + 1`.** One degree count;
 no polygon, no field, no conductor. *(The `x` need not be a polygon point: then `F` is a hub only formally, and the
 twist is forced all the same.)*

 **(b) Completeness: the criterion is proved; only the ENUMERATION is conductor-bound `[P]`/`[T]`.** By (0) the forced
 twists are *exactly* the solutions of one equation, so the classification is complete by proof. Closure under disjoint
 union is also a proof: `B_{F⊔F'} = A_FB_{F'} + B_FA_{F'}`, so `q \mid B_F` and `q \mid B_{F'}` give `q \mid B_{F⊔F'}`.
 **What is `[T]` at `n' ≤ 32` is only the *count of polygon solutions*** ("five and no more", "`10` forced `4`-twists and
 `44` forced `6`-twists at conductor 32"). So the classification is safe; the *multiplicity* is not (A13.4).

 **(c) No hidden power of `n'` in the ideal mechanism — and a conductor-free proof that it is `Θ(1)` `[P]`.** Two parts.
 - *The catastrophic linear type cannot occur on an ideal pencil.* Linear type at `S` means `(Y+τ)W̃_S ∈ K`, i.e.
 `q \mid (Y+τ)W̃_S`. As `\deg q = 2 > 1`, this forces a root of `q` to be a root of `W̃_S`, i.e. **a root of `q` is a label
 of `S`** — and then `\mathrm{ev}` at it collapses (`W̃_S = 0` there), the rows are proportional, rank `1`, **one**
 certificate, not the fibre `n'(n'−2)/2`. So *every rank-`2` pair part of an ideal pencil is of genuinely quadratic
 type*: **the `Θ(n'^2)` fibre is structurally unavailable to an ideal pencil.** `[P]` `⟨any⟩`, no conductor.
 - *The remaining count.* `N_j(\text{ideal}) = (2j+1)·\#\{\text{hubs sharing } q\} + \#\{\text{accidental solutions of (0)}\}`; the
 accidents are one field condition on a pair-free `2j`-subset of `μ_{2n'}`, so `≈ (2n')^{2j}/((2j)!\,\lvert F\rvert)`
 — `2^{32−256}` at the prize (O026 §162(d)(α)'s `2^{−104}` by another route). **The only structural unknown is the hub
 multiplicity**, and that is the two-hub question (A13.4), a torsion count with no `n'`-power heuristic.
 So `(2h+3/2)4^{−h}` stands, independently of the source it was first read from: `w_h` is a binomial identity (A12.1) and
 `2h+1` is `\lvert F\rvert`. **Verdict for Lane G: the `e^* = 2` hub count is safe.**

**A13.2 (Step B-2), corrected and quantified `[P]` (the arithmetic) / `[C]` (the statement).**
*fold: → O026 §169 (shift recursion) and §170 (Möbius rigidity); place: not found, swept NS1003 §32/§47/§48.*
 **`[X]` on A12.5's constant.** The `π`-pencil's captured fraction is not `1/n'`: the mechanism needs `y_3 ∈ S` *and*
 `π_S = π_0`, two conditions, so (writing the layer-2 pair-part size as **`r−2`** throughout — `m` is reserved for
 `n = 2^m` and `ρ` for `r/n'`; A15.6)
 > **`f_π = \dfrac{m}{n'^2} = \dfrac{r−2}{n'^2} ≈ \dfrac{ρ}{n'}`** (`= 61/16384 = 2^{−8.07}` at the prize; and
 > `f_π·\tfrac{(r)_2}{(n'−r+1)(n'−r+2)}·\bar m = 0.9527` ✓ reproduces A11.3 exactly).

 With `β := B/C_0 − 1 − (\text{layer} ≥ 3) = 5.51` and `\bar m = 289.7`, `m_{\max} = 1056`:

 | quantity | value | parametric form |
 |---|---|---|
 | needed for safety (mean multiplier) | `f ≤ 2^{−5.54}` | `f ≤ 4β/(ρ^2σ^2n'^2)` |
 | needed for safety (max multiplier) | `f ≤ 2^{−7.40}` | — |
 | **achieved by the `π`-pencil** | `f_π = 2^{−8.07}` | `ρ/n'` |
 | **given by O026 §169 unconditionally** | `f ≤ 2/(n'−m+1) = 2/68 = 2^{−5.09}` | `≈ 2/(σn')` |

 > **The gap is `0.45` bits for safety at the mean multiplier, `2.32` bits at the maximum, and `2.98` bits to prove the
 > `π`-pencil extremal.** Parametrically: safety needs a factor **`ρ^2σn'/(2β)`** (`= 1.44`, and it *grows like `n'`*);
 > sharpness needs exactly **`2/(ρσ) = 8`, i.e. `3` bits at rate `½`** — the factor `2/(ρσ)` is the whole distance
 > between the shift recursion and the truth.
 **What closes safety:** the `2` in `2/(n'−m+1)` is "a quadratic has `≤ 2` roots" (`Q_{S''}` of §169). *If `Q_{S''}` has on
 average at most one polygon root*, the bound halves to `1/(σn') = 2^{−6.09}` and safety at layer 2 closes with `0.55`
 bits to spare. **That single statement is the whole of Step B at layer 2.**

 **The obstruction, named.** §170 splits the polygon-ratio count into three: (A) non-dihedral `M_{S''}` with `≤ 2`
 polygon incidences — the `2/(n'−m+1)` term; (B) dihedral `M_{S''}` — `a_1 = 0`, `a_2 = −ωa_0` or `a_0 = a_2 = 0`, i.e.
 *exactly the constant-term functionals*, closed structurally by §170(b) and bounded to **one per pencil** by A12.4(i);
 (C) **`M_{S''}` with `≥ 3` polygon incidences but not dihedral** — the record point `(a_0 : a_1 : a_2) ∈ ℙ^2(F_r)` lying on
 one of **`n'^3(2n')^3 = 8n'^6`** (`= 2^{45}`) explicit loci. **(C) is the obstruction.** Its nature: three incidences
 *determine* a Möbius map, so each locus is a **single point of `ℙ^2`** — two conditions — and the heuristic count is
 `8n'^6·\binom{n'}{m}/\lvert F\rvert^2`, i.e. `2^{−470}`. **So the obstruction is an *accident* count (two conditions,
 `8n'^6` loci), not a structural one** — the same species as `(★′)`, and the right object to hand to Lane G:
 *an incidence bound for `8n'^6` points of `ℙ^2(F_r)` against the record map `S'' ↦ (a_0:a_1:a_2)`.*

**A13.3 Lane G's question: the direction lemma `[P]` `⟨any⟩` — the forced directions share one vector.**
*fold: → O026 §162(b)(c) (the two identities) and §166 (the `(τ,I)`-chart); place: not found, swept NS1003 §32/§47/§48.*
 At layer `j` the **direction** of a twist is the `2`-plane `ℓ_c = ⟨A_c, B_c⟩ ⊂ F[Y]_{≤j}`; at `j = 2` it is dual to O026's
 twist point `J(c) = [e_1 : −e_3 : e_2e_3 − e_1e_4]` (solve `ψ(A_c) = ψ(B_c) = 0`: `ψ = J(c)`), so **directions and twist
 points are the same object** and "collinear twist points" means "directions through a common vector":
 > **Direction lemma.** *Every forced direction of a mechanism contains one common vector `g ∈ F[Y]_{≤j}`:*
 > - *hub mechanism:* `g = B_F` (degree `h`), because `B_F = A_c − xB_c ∈ ℓ_c` for `c = F∖\{x\}` — **the five-set identity
 >   read as an incidence**; the `2h+1` sub-twists give `2h+1` **distinct** directions, all in the pencil through `⟨B_F⟩`;
 > - *constant-term mechanism:* `g = Y + τ_S`, because `J(c) = e_1(1, −κ, κ(e_2−κ))` satisfies `τJ_0 + J_1 = 0`, i.e.
 >   `ψ(Y+τ) = 0`, i.e. `Y + τ ∈ ℓ_c` for every twist of the reflection family of `τ`.
 > *At layer `h+1` the supersets `F ∪ \{x'\}` share **one** certificate `ψ` (it kills `W̃_SA_F`, independent of `x'`), so all
 > their directions lie in the single hyperplane `\ker(ψ∘W̃_S)`.*

 **Answer to G, in numbers.** The directions are *many but confined to a pencil* — the `ℙ^{j−1}` of planes through
 `⟨g⟩`, never the full Grassmannian. Counts: **hub mechanism `2h+1 = 5` directions** (`n'^0`, conductor-free by A13.1);
 **constant-term mechanism `Θ(n'^2)` directions** at layer 2 (within the `τ`-family the direction is fixed by the second
 invariant `I(c)`, whose fibres have size `4`, so `≈ n'(n'−2)/4` of them — *fibre size `4` is `[T]` at `n' ≤ 32`, flagged*).
 **So the answer to "one or many" is: one *pencil* of directions per mechanism, `O(1)` of them for a hub pencil and
 `Θ(n'^2)` for a constant-term pencil — and which case a line is in is decided by exactly (Step B-2).** One statement
 serves both lanes: *G's direction count is bounded by `2h+1` unless the pencil has the constant-term mechanism, and
 (Step B-2) is the assertion that this happens for at most `ρ/n'` of the pair parts.*

**A13.4 The two-hub question, folded into the tool `[C]` `⟨0⟩`.**
*fold: → O026 §139, §149 (bounded vanishing sums); place: → NS1003 §55 (split pairs) — the pairing lemma is the same object.*
 `q = B_F` is monic quadratic, so `q` *determines* `(e_2(F), e_4(F))`; a second minimal hub needs
 `e_2(F') = e_2(F)`, `e_4(F') = e_4(F)` with `F, F' ⊂ μ_{2n'}`, `\lvert F\rvert = \lvert F'\rvert = 5`.
 > **The pairing lemma (the lane's tool) `[P]` `⟨0⟩`** *(Lam–Leung at `p = 2`, banked)*: *every vanishing sum of `2`-power
 > roots of unity is a sum of antipodal pairs.* Hence `e_2(F) − e_2(F') = 0` — a signed sum of `10 + 10` elements of
 > `μ_{2n'}` — forces **the multiset of pairwise products of `F` to equal that of `F'` after removing antipodal pairs**,
 > and likewise for the `5+5` four-fold products of `e_4`. Both are *bounded-length matching statements in `ℤ/n`*.
 **This is the same tool A10.4 needs** (three relations `b_i+b_j ≡ b_k+b_l + n/2` among eight residues are exactly
 antipodal pairings of products). So the lane now has **one lemma serving (Rank₂-flat) at `M = 4`, the two-hub
 multiplicity, and the hub-multiplicity column of the A12 table** — a matching problem in `ℤ/n`, not a transcendence one.

**A13.5 The crossover sweep: census constants fixed at `n' ≤ 64` and quoted at `n' = 128` `[D]`.**
*Prompted by A12.3. Swept: O026 §116–§118, §146, §161–§171; NS1001 §15–§16. The diagnostic is banked and was not applied:
**ORTH §132(i)** already computed a crossover (`n/M ≈ 12` at `n = 32`, `≈ 36` at the prize, with "no game at `(16,8)` can
see the regime the prize lives in"), and **O026 §118(c)** says the exhaustive method "stops at conductor 16 … the data
cannot replace it". §165 is the corrective precedent: it went to conductor 256 and §162(b) had to be corrected.*

| constant | where used at `n' = 128` | verified at | power of `n'` | verdict |
|---|---|---|---|---|
| **non-polygon `τ`-fibre `≤ 40` (`≤ 20` classes)** | §164(b), §165 multiplier; A12.2 | **`[X]` on "`n' = 16, 32`": §165 measures it exhaustively at conductor 256 `= 2n'` at the prize** (all `170\,688\,000` pair-free `4`-twists) | `n'^0` at the prize conductor | **flag withdrawn** (A15.5). §162(a)'s `n' ≤ 64` data was superseded by §165 at the prize conductor; and by (Match) the polygon case has `ρ−N = 0`, `m_0 = 8 = \log_2 256`, so the measurement sits **exactly at the certified threshold** |
| **"`≤ 5` points on a genuinely quadratic line"** | §164(b), §165; A12.2(b) | `n' = 16, 32` | `n'^0` **iff one hub** | = A13.4; the `5` per hub is now `[P]` (A13.1(a)), the *multiplicity* is the open part |
| **`I`-fibre "exactly `4`"** | §165's class bookkeeping; A13.3's direction count | **`[X]`: §165 measures it at conductor 256**, every fibre exactly `4` | `n'^0` at the prize conductor | **flag withdrawn** (A15.5) |
| **hub list at layer 3–4 ("`10` and `44`, no others")** | §167, §169(d) | `n' = 16` | `n'^0` | criterion `[P]` (A13.1(b)); the *count* is conductor data |
| **`π`-pencil census** | §164(a) | `n' = 16` | **`n'^{+1}`** | the formula is symbolic, the check is a check — **but the check is below `n'_× = 44.6`, which is why it was filed second** |
| structure theorem `[M, N ≤ 64]` (§40) | — | `n' ≤ 64` | — | **no flag**: proved for all `N` in §46 |
| ground truth §116–§118 | — | `n' ≤ 32` | — | **no flag**: explicitly marked as data that "cannot replace" the theorem |

 `[D]` **The rule this yields.** A census constant measured at `n'_0` and quoted at `n'` is safe only if its `n'`-power is
 *derived*; the crossover `n'_×` between two mechanisms is the scale at which a measurement can be qualitatively
 misleading, and `n'_× = 44.6` sits between the campaign's conductors (`16, 32, 64`) and the prize (`128`).
 **Two of the six constants above are still `n'^0` by assumption.**

**The prize is not proved.**

## A14. The matching lemma — the one statement behind the four, and the invariant `ρ − N` that separates them

*Round 4, the keystone task: "find the common lemma and state it once, parametrically." **Verdict up front: three of the
four are instances of one lemma and are settled by it in their bounded-list form; (Rank₂-flat) is NOT — it is the
under-determined case, and the invariant that separates them is `ρ − N`, relations minus points.** Header contract:
`[P]` `⟨0⟩` — fold: → O026 §139, §149 (bounded vanishing sums), NS1003 §54–§55 (split pairs / carry law); place: →
Lam–Leung at `p = 2` is a `2`-adic statement, no archimedean face — swept NS1003 §32/§47/§48, not found there.*

**A14.0 The common form.** Every one of the four is: *finitely many points `x_1,…,x_N ∈ μ_n` (`n = 2^m`), exponents
`b ∈ (ℤ/n)^N`, a **fixed** integer matrix `A ∈ ℤ^{K×N}` of monomial exponents and signs `ε ∈ \{±1\}^K`, and the hypothesis*
> **`Σ_{k=1}^{K} ε_k\,ζ^{⟨A_k,\,b⟩} = 0`.**
`A`, `ε`, `K`, `N` are **`m`-free**: they come from the algebraic identity (a determinant, a record, a product), not from
the polygon. The four differ only in `(K, N)` and in what "degenerate" means. Write `D := \max_k\lVert A_k\rVert_∞`.

**A14.1 The lemma `[P]` `⟨0⟩`.**
> **(Match).** *With the data above, `Σ_kε_kζ^{⟨A_k,b⟩} = 0` holds **iff** there is a fixed-point-free involution `π` of
> `[K]` such that for every `k`*
> > **`⟨A_k − A_{π(k)},\,b⟩ ≡ \tfrac n2\,[\,ε_k = ε_{π(k)}\,] \pmod n`.**
> *Consequently the solution set is `⋃_π\{b : L_πb ≡ c_π\}`, a union of at most `(K−1)!!` cosets of `\ker_{ℤ/n}L_π`, where
> `L_π` is the fixed integer matrix with rows `A_k − A_{π(k)}` (`\lVert L_π\rVert_∞ ≤ 2D`) and `c_π ∈ \{0, n/2\}^{K/2}`. Put
> `ρ_π := \mathrm{rank}_ℚ L_π` and let `d_1 \mid ⋯ \mid d_{ρ_π}` be its elementary divisors. Then*
> 1. **(`m`-free stabilisation)** *`\lvert\ker_{ℤ/n}L_π\rvert = n^{N−ρ_π}∏_{i}\gcd(n, d_i)`, and by Hadamard
>    `Σ_i\log_2 d_i ≤ ρ_π\log_2(2D\sqrt{ρ_π})`, so **for `m > ρ_π\log_2(2D\sqrt{ρ_π})` the whole solution structure —
>    number of cosets, their dimensions, the congruences they impose — is independent of `m`.***
> 2. **(the dichotomy)** *If `ρ_π ≥ N` (full column rank) the coset is **finite**, of size `≤ ∏_id_i ≤ (2D\sqrt N)^N`,
>    **independent of `m`** — the solutions are *sporadic*. If `ρ_π < N` they form a family of `2`-adic dimension
>    `N − ρ_π`.*
> 3. **(degeneracy, uniformly)** *Call `π` **degenerate** iff `\ker_ℚ L_π` contains the instance's symmetry vector `σ`
>    (the generator of the allowed coset structure: `σ = (1,…,1)` for a global rotation, the antipodal vector for a pair,
>    the diagonal `F = F'` for a hub). Degenerate matchings carry exactly the allowed solutions; **the content of every
>    instance is that the non-degenerate matchings have `ρ_π ≥ N`**, whence a bounded `m`-free list.*

**A14.2 Proof `[P]`.** `ζ = ζ_{2^m}` has minimal polynomial `X^{n/2}+1`, so `\{ζ^a\}_{0≤a<n/2}` is a `ℤ`-basis of `ℤ[ζ]` and
`ζ^{a+n/2} = −ζ^a`. A vanishing integer combination of the `K` terms therefore means: for every residue `a < n/2`, the
terms with exponent `≡ a` and sign `+` together with those with exponent `≡ a+n/2` and sign `−` are equinumerous with
their opposites. Choosing any bijection realising that equality gives `π`; conversely each matched pair contributes
`ε_k(ζ^{⟨A_k,b⟩} + ζ^{⟨A_{π(k)},b⟩}·(ε_{π(k)}/ε_k)) = 0`. *(This is Lam–Leung at `p = 2` — every vanishing sum of
`2`-power roots of unity is a sum of antipodal pairs — in the only form the lane needs.)* Items 1–2 are the Smith normal
form of `L_π` over `ℤ_2` together with Hadamard's bound `\lvert\det_{i×i}\rvert ≤ (2D\sqrt i)^i` on the minors whose gcd is
`d_1⋯d_i`. Item 3 is a definition plus the observation that `σ ∈ \ker` iff the solution coset is invariant under the
symmetry. ∎

**A14.3 The four instantiations.** (`D = 1` throughout: all four matrices are `0/1` monomial exponent vectors.)

| instance | points `N` | monomials `K` | relations `ρ` | **`ρ − N`** | `m`-free size bound | stabilisation `m ≥` | verdict |
|---|---|---|---|---|---|---|---|
| **(Inv)** (Lane G): `\det[x_iy_i,\ x_i+y_i,\ 1] = 0` | `6` | `12` | `6` | **`0`** | `≤ (√6)^6 = 216` per matching, `≤ 11!! = 10395` matchings ⟹ **`≤ 2.2·10^6`**, `n'`-free | **`8`** (`= \log_2 2n'` at the prize) | **settled in the bounded-list form**: non-dihedral triples in involution form a bounded `n'`-free list |
| **two hubs**: `e_2(F) = e_2(F')` | `10` | `20` | `10` | **`0`** | `≤ (√10)^{10} = 10^5` per matching | `17` | **sporadic, bounded, `m`-free** |
| **hub multiplicity** (`+\,e_4`) | `10` | `30` | `15` | **`+5`** | over-determined; the same bound applies | `30` | **sporadic** ⟹ **the `×\#\text{hubs}` column of A12 is an `m`-free constant** |
| **(Rank₂-flat) at `M = 4`** (A10.4) | `8` | `2` per relation, `3` relations | `3` | **`−5`** | — | `3` | **NOT an instance-with-answer**: a `5`-parameter family is allowed by the relations alone |

**A14.4 What the lemma buys `[P]`/`[D]`.**
 (a) **Three of the four are closed in the form their consumers need.** (Inv) becomes "a bounded `n'`-free list", which is
 exactly Lane G's statement; hub multiplicity becomes an `m`-free constant, which is exactly the open column of A12's
 retrofitted table; the two-hub question becomes "sporadic, not a family", which is what A13.1(c) needed to make the
 ideal mechanism `Θ(1)` unconditionally. **None of these needed a conductor.**
 (b) **It certifies conductors — the answer to A13.5.** Item 1 says *when a finite check is conclusive*: above
 `m_0(π) = ρ\log_2(2D\sqrt ρ)` nothing new can appear. For (Inv) `m_0 = 8`, and the prize sits at `2n' = 2^8` — **at the
 threshold, so a check at the prize conductor is conclusive for (Inv)**; for the hub questions `m_0 = 17` and `30`,
 **far above every conductor the campaign has used (`16, 32, 64`)** — so those measurements were *never* conclusive,
 independently of the `n'`-power argument of A12.3. Two different reasons, same conclusion.
 (c) **The distinguishing invariant is `ρ − N`.** `ρ ≥ N` ⟹ sporadic and `m`-free; `ρ < N` ⟹ a family is permitted and
 *no* matching argument can close the instance. **(Rank₂-flat) has `ρ − N = −5`: this is the precise reason it is the
 hard one**, and it says what is missing — five more independent bounded relations, which is exactly what the even-arc
 lemma (§219.3), the arc law (§220) and the depth law (§221) are supposed to supply. **The right next step for
 (Rank₂-flat) is therefore to count how many independent relations those three contribute, not to look for a new
 mechanism.**

**A14.5 The obstruction, stated honestly `[D]`.** (Match) reduces (Inv), two hubs and hub multiplicity to *finite,
`m`-free* checks and bounds their answers; it does **not** by itself prove the lists are the degenerate ones — that is
the assertion "every non-degenerate `π` has `ρ_π ≥ N`", which is a rank computation on `(K−1)!!` fixed integer matrices,
finite but not done here (the lane runs no enumeration). What is proved without any enumeration: the *dichotomy*, the
`m`-freeness, the size bounds, and the conductor thresholds. **The keystone is the reduction, not the verification.**
Over `𝔽_r` the antipodal decomposition fails (Lam–Leung needs characteristic `0`), so every instance above is `⟨0⟩` and
the `𝔽_r` forms belong to (K) — Lane C's, per the coordinator.

**The prize is not proved.**

## A15. Corrections to A13 called by the §228/§229 review: the conditional, the two gaps, the quantifier, completeness, provenance, notation

*Round 5. Six items, in the coordinator's order of seriousness. Every correction is marked `[X]` against the text it
replaces; nothing is deleted. Header contract: `[P]`/`[C]` as marked — fold: → O026 §169, §170 (shift recursion,
Möbius rigidity), §165 (the exhaustive fibres); place: none, swept NS1003 §32/§47/§48.*

**A15.1 `[X]` The headline is conditional — restated `[C]`.** O026 §170 marks its rigidity step *"stated, not proved
here"* and its Fence reads *"(a),(b) proved **except the `ℂ`-rigidity of four polygon incidences**"*, and it records
`𝔽_r` maps with `≥ 4` incidences outside the dihedral group as accidents. So A13.2's numbers are **not**
unconditional. Correct statement:
> **(Step B-2) gap, restated.** *Conditional on (i) §170's `ℂ`-rigidity lemma — a Möbius map with four polygon
> incidences is dihedral — and (ii) modulo the `≥ 4`-incidence accidents over `𝔽_r`, the shift recursion is `2.32` bits
> short of an unconditional sufficient condition for layer-2 safety and `2.98` bits short of proving the `π`-pencil
> extremal.* Both (i) and (ii) sit **inside** term (A) of A13.2's split; term (C) is separate.

 **Does (Inv)+(Match) supply the missing rigidity? Yes in species, not yet in fact — and that is the simplification.**
 Lane G's observation that `M_{S''}` is always an **involution** (trace zero) means §170 never needs the four-incidence
 case: for an involution two incidences determine the map and the third is one condition, so **the rigidity §170 wants
 is exactly (Inv)**. By A14, (Inv) has `N = 6`, `K = 12`, `ρ − N = 0`, hence *sporadic, `m`-free, bounded list*, with
 stabilisation threshold `m_0 = 8 = \log_2 2n'` — **at the prize conductor**. So:
 > **the `[C]` changes species: from an unproved `ℂ`-rigidity lemma (an infinite statement about `\mathrm{PGL}_2`) to a
 > finite, conductor-certified rank computation — "every non-degenerate matching of the twelve monomials has
 > `ρ_π ≥ 6`".** (Match) gives *bounded*; rigidity asserts *empty*. The residue is exactly A14.5's fence. The `𝔽_r`
 > accident term (ii) is (K) at layer 2 — Lane C's, not this lane's.

**A15.2 `[X]`/`[P]` `2.98` versus `3` bits — both are right, they were conflated.** The sharpness gap is
> **exact: `\dfrac{2/(n'−r+3)}{(r−2)/n'^2} = \dfrac{2n'^2}{(n'−r+3)(r−2)} = \dfrac{2·16384}{68·61} = 7.900 = 2.982` bits;
> asymptotic: `→ 2/(ρσ) = 8 = 3` bits at rate `½`.**
A13.2's "`2.98` bits `= 2/(ρσ)`" wrote the exact value and the limit as one quantity. **The sharpness gap is `2.98`
bits; `3` bits is its `n' → ∞` form.** (Same for safety: exact `1.366`, asymptotic `ρ^2σn'/(2β) = 1.444`.)

**A15.3 `[P]` The two thresholds derived, with the quantifier fixed.** Layer-2 census in `C_0` units is a **weighted
sum**, not a count:
> `\mathrm{census}_2/C_0 = \dfrac{1}{C_0}Σ_{S}m_S(m_S−1) = f·\dfrac{(r)_2}{(n'−r+1)(n'−r+2)}·\bar m`,
with `f := F_{\rm poly}/\binom{n'}{r−2}`, `\bar m` the **mean** of `m_S(m_S−1)` over the captured `S`, and
`\bar m = \tfrac{n'}2\big(\tfrac{n'}2−1\big)\dfrac{(n'−r+2)_4}{(n')_4}`. Writing `β := B/C_0 − 1 − (\text{layers} ≥ 3) = 5.509`
and `Q := (r)_2/[(n'−r+1)(n'−r+2)] = 0.883311`:
> **mean benchmark** `f_{\rm mean} = β/(Q\bar m) = 5.509/255.89 = 0.02153 = 2^{−5.538}` (`\bar m = 289.693`);
> **sufficient condition** `f_{\max} = β/(Q\,m_{\max}) = 5.509/932.78 = 0.005906 = 2^{−7.404}`, with
> `m_{\max} = μ(μ−1)`, `μ = ⌊(n'−r+2)/2⌋ = 33`, so `m_{\max} = 1056`.

 **The quantifier, made explicit (the reviewer's point, conceded).** `2^{−5.538}` is **not** a sufficient condition: a
 bound on `f` alone closes safety only against the **maximum** multiplier, i.e. at `2^{−7.404}`. `2^{−5.538}` is the
 value `f` may take *if* one argues on the weighted sum `Σ_Sm_S(m_S−1) ≤ βC_0` directly. Hence:
 > **`[X]` on A13.2's headline "the gap is `0.45` bits".** Correct: **`0.45` bits against the mean benchmark (i.e. if the
 > statement is made on the weighted sum), `2.32` bits for an unconditional sufficient condition on `f`.**

 **The closing conditional is genuinely an average, and that is the good news.** §169's bound is itself an average —
 the layer-1 census *equals* `\tfrac1{r−2}Σ_{\lvert S''\rvert = r−3}\#\{x ∈ μ_{n'}∖S'' : Q_{S''}(x) = 0\}` — and the factor
 `2` is "a quadratic has `≤ 2` roots" applied *inside* that average. So the statement that halves it is
 **"`Q_{S''}` has on average at most one polygon root"**, not "always at most one". A13.2 said "averages"; the stronger
 reading is not needed and is not claimed.

**A15.4 `[X]`/`[P]` Hub completeness comes from the criterion, not from closure.** A13.1(b) conflated two statements.
Narrowed:
 - **(b′) Closure is an identity `[P]`:** `B_{F⊔F'} = A_FB_{F'} + B_FA_{F'}`, so `q \mid B_F` and `q \mid B_{F'}` give
   `q \mid B_{F⊔F'}`. *This is not completeness*, and O026 §167's Fence leaves completeness open.
 - **(b″) Completeness `[P]` `⟨any⟩`, from the criterion of A13.1(0) plus (a):** every forced twist `c` satisfies
   `∃x ∈ ℙ^1(\bar F) : q \mid (A_c − xB_c) = B_{c⊔\{x\}}`, i.e. **every forced twist extends to an odd hub `F = c ⊔ \{x\}`
   with `q \mid B_F`.** The `x = ∞` branch is `q \mid B_c` itself (a "hub at infinity", no extension point); it needs
   `\deg B_c ≥ 2`, i.e. `j ≥ 3`, so **at layer 2 it is empty** (`\deg B_c ≤ 1`, and `B_c = 0` means `c` is antipodally
   closed, excluded by pair-freeness). **Hence at layer 2 every forced twist has a genuine hub, and the hub list is
   complete by proof.**

**A15.5 `[X]` Provenance: the two flagged fibres are measured at the prize conductor.** O026 **§165** gives *exact fibres
at conductor 256* — all `170\,688\,000` pair-free `4`-twists — with `τ = e_3/e_1` having fibre `8064` at the `256`
polygon points and `≤ 40` sets (`20` classes) elsewhere, and `I` having **every** fibre of size `4`. Conductor
`256 = 2n'` **is** the prize conductor. So A13.5's flag on those two rows is withdrawn (table corrected); §162(a)'s
`n' ≤ 64` data was superseded by §165. **And (Match) is the better test, as suspected:** for a polygon `τ`, the fibre
condition `e_3(c) = τe_1(c)` is a vanishing sum of `K = 8` monomials in `N = 4` points, so `ρ − N = 0` — sporadic,
`m`-free — with threshold `m_0 = 4\log_2(2\sqrt4) = 8 = \log_2 256`. **§165's measurement sits exactly at (Match)'s
certified threshold, so it is conclusive.** Two constants of A13.5 are thereby resolved; the remaining conductor-bound
items are the *hub enumerations* (`m_0 = 17`, `30`), which no campaign conductor reaches.

**A15.6 `[P]` Notation and two smaller items.**
 (a) **`m` is reserved for `n = 2^m`** (and is (Match)'s parameter); `ρ = r/n'`. The layer-2 pair-part size is written
 **`r−2`** throughout — A13.2 corrected in place.
 (b) **The `f_π` correction and the equality clause.** With the corrected constant, (Step B-2) reads
 **`F_{\rm poly}(P) ≤ \tfrac{r−2}{n'^2}\binom{n'}{r−2}`**, and *then* the `π`-pencil is an equality case by construction.
 With the old `1/n'` it was not — `[X]` on any statement pairing "`≤ 1/n'`" with "equality for the `π`-pencil".
 (c) **`w_j` provenance:** `w_j` is A5.1's completion count `\binom{n'−p}{r−e}` at `p = 2e = 2j`, divided by `C_0`;
 Lane I's I7.1 is a restatement of it, not its source.

**The prize is not proved.**

## A16. (Rank-core), step 5: the first case as a (Match) instance, the currency of the count, and where the missing relations actually are

*Round 6, lead task. Header contract: `[P]` `⟨0⟩` for items 1 and 2 — fold: → O026 §139/§149 and NS1003 §54–§55 (the
matching idiom); place: → §224's energy identity is the archimedean face of the same object, already swept. Item 3 is
`[D]`/`[C]`.*

**A16.1 The instance, written out `[P]`.** `(M, e) = (4, 2)`: `T ⊂ μ_n` (`n = 2^m`), `\lvert T\rvert = 8`, exponents
`b = (b_1,…,b_8) ∈ (ℤ/n)^8` distinct, no full coset of `μ_4`, **primitive** (`e_1(T) ≠ 0`, A10.3). By A10.4 the
modulus-`2M` energy identity forces at least **three** relations of the shape
> `b_i + b_j − b_k − b_l ≡ n/2` (disjoint quadruple) or `b_i+b_j+b_k − b_l−b_m−b_p ≡ n/2` (disjoint sextuple).

So `N = 8`, `ρ = 3`, `c = (n/2, n/2, n/2)`, and every row of `L` has **zero coefficient sum** (`2−2` or `3−3`). Take the
generic representative
> `L = \begin{pmatrix}1&1&−1&−1&0&0&0&0\\0&0&0&0&1&1&−1&−1\\1&0&1&0&−1&0&−1&0\end{pmatrix}`.

Its `2×2` and `3×3` minors have gcd `1` (minors `±1` occur), so **`d_1 = d_2 = d_3 = 1`: `L` is unimodular on a
`3`-subset of columns, `\ker_{ℤ/n}L` is a *free* `ℤ/n`-module of rank `5`, and `\lvert\ker\rvert = n^5` exactly.**
(Stabilisation threshold `m_0 = 0` — (Match) item 1 is vacuous here, which is why the instance is `m`-free but
*undetermined*.) **Kernel in coordinates** (free parameters `b_2, b_4, b_5, b_6, b_8`):
> `b_3 = b_1 + b_2 − b_4`, `b_7 = b_5 + b_6 − b_8`, `2b_1 = 2b_5 + b_6 − b_8 − b_2 + b_4`
— i.e. a basis is `\{𝟙, u_2, u_4, u_6, u_8\}` with `𝟙 = (1,…,1)` and `u_j` the lift of the `j`-th free coordinate.
**`𝟙 ∈ \ker` for every admissible `L`**, because every row has zero coefficient sum; it is the global rotation
`T ↦ ωT`, which preserves flatness *and* the excluded conclusion — so in (Match)'s sense **it is a degenerate
direction**, and the effective deficiency is `4`, not `5`.

**A16.2 The currency — I agree, and here is the exact accounting `[P]`.** *The coordinator's point is correct, and by a
larger factor than stated.* Define the **bit weight** of a family and of a condition:
> `\mathrm{bits}(b_0 + Λ) := \log_2\lvert Λ\rvert`; a condition `⟨u,b⟩ ≡ c \pmod{2^t}` has weight `≤ t`, because inside any
> coset it is satisfied by all of `Λ`, none of `Λ`, or a subgroup of index `≤ 2^t`.
Here `\mathrm{bits} = 5m` (`= 100` at the prize, `m = 20`), `4m` after quotienting the rotation. Hence:
> **Five parity conditions supply `5` bits against a budget of `80`–`100`. A mod-`2` condition cuts a factor `2`, never
> a factor `n`. Confirmed: the even-arc lemma and the arc law cannot, by weight, close a `5`-parameter family.**
The accounting must be in **bits**, `Σ_it_i`, not in "number of relations": a relation at modulus `n` is worth `m` bits,
one at modulus `2` is worth `1`.

 **One precision, which changes the verdict's form.** The arc law is not *one* parity condition: it comes in a
 **Galois family**, one law per odd `g` (§220.4), each an identity in `𝔽_2[ℤ/M]` worth `≤ M` bits, and there are
 `2^{m−1}` conjugates. The raw supply is `≈ M2^{m−1} ≫ 5m`. **So the obstruction is not the currency but the
 independence** — and §221.4 already proves the sharp negative: *`X_g = uY_g` says only `v_u(X_g) ≥ 1 + v_u(Y_g)`, so
 **every single conjugate is vacuous**; content appears only in a `p`-fold minor.* Therefore:
> **`[P]` The correct statement is not "parity is too weak" but "the Galois family of arc laws supplies `0` independent
> bits per conjugate, and its total independent weight is exactly the `u`-valuation of the `p×p` minor of §221.3."**
Both readings forbid closing the instance with the arc law as presently used; the second says precisely what would have
to be proved instead (a minor of valuation `≤ 2`), and that is a *statement*, not a hope.

**A16.3 Classification of the mechanisms by modulus `[P]`/`[D]`.**

| mechanism | what it yields | modulus | weight (bits) |
|---|---|---|---|
| flatness `e_{M+j} = κe_j` via the energy identity (§224, A10.4) | linear relations among exponents | `n` | `m` each — **3 counted** |
| **remaining flatness identities** `e_5e_2 = e_6e_1`, `e_6e_3 = e_7e_2` (`κ` eliminated) | vanishing sums ⟹ (Match) matchings ⟹ linear relations | `n` | **`m` each, UNCONVERTED** |
| **§224.2 at `a ≠ 0`**: `A_j(a) − A_j(a+n/2) = A_{M−j}(a) − A_{M−j}(a+n/2)` | `n/2` counting identities, of which the energy (`a = 0`) is *one* | `n` | **full strength, UNEXPLOITED** |
| even-arc lemma (§219.3) | parity of arc counts | `2` | `≤ M−1 = 3` total |
| arc law (§220) + conjugates | `𝔽_2[ℤ/M]` identity per odd `g` | `2` | `0` per conjugate `[P]` (§221.4); total `= v_u` of one minor |
| depth law (§221.1) | `v_u(1_A) ≥ M−2^t ⟺ μ_{M/2^t}`-invariance | — | **`0` — it *is* the conclusion, restated**, not an input |
| anti-periodicity (A7.2), spread (§205.3) | cardinality bounds | — | **`0` bits**: they cut the combinatorial *type* (which profiles `(m_y)` occur), not the parameter space |
| Theorem E / E_k, `R^{rel}` | kills the stratum `p = 2e` outright | — | removes a component, not a dimension |

> **The structural finding: the *only* mechanisms that produce modulus-`n` conditions are the record identities —
> flatness and the mirror/energy identity — and both feed (Match). Everything else is parity (`1` bit), counting
> (`0` bits), or the conclusion restated.**

**A16.4 The honest count, and the shape of what would close it `[D]`/`[C]`.** Budget `5m` bits (`4m` modulo rotation);
supplied `3m`; **deficiency `≈ 2m` bits, i.e. two more full-strength relations** — *not* five, because the rotation is
degenerate and because `ρ = 3` already counts three. Two untapped full-strength sources, both inside the corpus and
neither yet converted:
 1. the **two remaining flatness identities** `e_5e_2 = e_6e_1`, `e_6e_3 = e_7e_2` — each a vanishing sum of `2`-power
    roots of unity (lengths `56·28` and `56·56`), hence by (Match) a matching, hence a set of linear relations mod `n`;
 2. **§224.2 at `a ≠ 0`** — the energy is the case `a = 0` of `n/2` identities; each further `a` with `A_j(a) ≠ 0`
    contributes coincidences of the same full-strength type.
 **If either yields two independent rows, the deficiency closes and the instance becomes a finite `m`-free rank check
 of exactly (Match)'s kind.** That is the next concrete step, and it is a conversion, not a new mechanism.

**A16.5 What I need from the other lanes `[D]`.**
 - **Lane G (arc law, even-arc):** *not* more parity conditions. The one question: **the independent bit weight of the
   Galois family on a fixed `5`-dimensional coset** — equivalently §221.3's `p×p` minor: is its `u`-valuation `≤ 2`, and
   for which `p`? §221.4 shows every single conjugate contributes `0`; G should say whether a `p`-fold combination
   contributes `≥ 1` bit and at what `p`.
 - **Lane C (depth law):** the depth law is the conclusion restated, so the useful question is different — **does the
   carry cocycle `κ_g` yield conditions at modulus `2^t` with `t` unbounded?** If it does, the currency changes and
   parity-type mechanisms re-enter the count; if it does not, C should say so, and the classification above is final.
 - **Lane I:** yes, the invariant is standard: it is the **`ℤ_2`-module length (co-volume) of the solution module**, and
   "how many relations kill a mixed-modulus family" is exactly the elementary-divisor count of (Match) item 1. I would
   like confirmation of the standard name and of any lower-bound technique for *independent* weight of a large family
   of low-modulus congruences — that is precisely G's question in coding language.

**The prize is not proved.**

## A17. (Rank-core) and (K): the same sentence at two places — (Rank-core)_r factors, (Match) has an `𝔽_r` analogue, and at the prize it is vacuous

*Round 7. Literature authorised; cited items are `[S]` (secondary, from abstracts/summaries) and are **not load-bearing** —
every statement used below is re-derived here. Header contract: `[P]` `⟨any⟩` for items 1–2 — fold: → O026 §160
(smoothness `n \mid r−1` makes Frobenius trivial on the polygon), Lane C's C3.4, C8; place: the `𝔽_r` side has no
archimedean face, which is the whole point.*

**A17.1 (Rank-core)_r, stated `[P]`.** Over `𝔽_r` with `n \mid r−1`, `μ_n ⊂ 𝔽_r^×` and the polyphase-rank calculus is
verbatim linear algebra, so the sentence transfers with no change of meaning:
> **(Rank-core)_r `⟨r⟩`** — *every core `T ⊂ μ_n(𝔽_r)` has full rank at its primitive period: `k = M_1`; first case
> **(Rank₂)_r**: no primitive rank-two base over `𝔽_r` with `M_1 ≥ 4`.*

**A17.2 The factorisation — the answer `[P]`.** Let `𝔓 \mid r` in `ℤ[ζ_n]`; reduction is a **bijection** `μ_n(ℤ[ζ]) → μ_n(𝔽_r)`
(smoothness), so a configuration over `𝔽_r` is a configuration over `ℤ[ζ]` *with the same exponents*, and the only
difference is which identities hold. Call `T` an **alias core** if it is a core over `𝔽_r` whose defining identity holds
mod `𝔓` but not in `ℤ[ζ]`. Then:
> **(Rank-core)_r `⟺` (Rank-core)`_0` restricted to this stratum **and** "there are no alias cores at the rank stratum".**
One direction is Lane C's C3.4 (a non-alias core over `𝔽_r` is a characteristic-zero core); the other is the definition.
Hence, precisely:
> **(Rank-core)_r is *strictly stronger* than (Rank-core)`_0`|stratum** (it adds the no-alias clause) **and *strictly
> weaker* than (K)** (which is the same clause over *every* stratum and in census form, C8: no vertical component
> carries more than `2^{100}` parameters). **They are not different species: (Rank-core)_r factors as
> (Rank-core)`_0` × (K)|stratum.** (Rank-core) is rigidity in `ℤ[ζ]`; (K) is the statement that the rigidity survives
> reduction at one prime. §239.3's "threshold at one prime" is the second factor and only the second factor.

 *Where the seam is visible:* (Match). Its conclusion — "the solutions are exactly the matchings" — becomes over `𝔽_r`
 "the solutions are the matchings **plus** the `b` for which `Σ_kε_kζ^{⟨A_k,b⟩}` is a non-zero element of `𝔓`". **The
 alias term is literally the second summand of (Match)_r.** So every (Match) instance carries its own miniature (K).

**A17.3 The norm gate, quantified `[P]` `⟨any⟩`.** A (Match) instance with `K` monomials at conductor `h` has
`\lvertσ(x)\rvert ≤ K` for the value `x = Σ_kε_kζ^{⟨A_k,b⟩} ∈ ℤ[ζ_h]`, so `\lvert N(x)\rvert ≤ K^{φ(h)}`; an alias needs
`x ≠ 0` and `r \mid N(x)`. Hence
> **no aliases `⟸` `φ(h)\log_2K < \log_2 r`, i.e. `K < r^{1/φ(h)}`.**
At the prize (`\log_2r = 256`): `h = 256` gives `K ≤ 3`; `h = 4` gives `K ≤ 2^{128}`. So **instances living high in the
tower (small conductor) transfer; instances at conductor `n` do not.** Consequences: **(Inv)** (`K = 12`, `h = 256`)
**does not transfer**; **two hubs** (`K = 20`) does not; **(Rank₂-flat)** lives at conductor `n = 2^{20}`
(`φ(n) = 2^{19}`) and **does not transfer by many orders of magnitude**. This re-derives A9.5 ("nothing `⟨0⟩` in this
lane transfers at the scale where it is used") with an explicit inequality, and it says exactly which instances *would*.

**A17.4 Does (Match) have an `𝔽_r` analogue? Yes in general, no at the prize `[P]` `⟨any⟩`.** Over `𝔽_q` (`q = p^a`,
`p ∤ n`) the relation module among `\{ζ^j\}_{j∈ℤ/n}` is `\ker(𝔽_q[ℤ/n] → 𝔽_q[ζ_n] = 𝔽_{q^d})`, `d = \mathrm{ord}_n(q)`, of
dimension `n − d`; it is the ideal generated by the `𝔽_q`-irreducible factor of `X^n−1` having `ζ` as a root, and the
factors of `X^n − 1` are indexed by the **`q`-cyclotomic cosets**, i.e. the cosets of `⟨q⟩ ≤ (ℤ/n)^×`. **That is the
alphabet, and it is the exact analogue of Lam–Leung's antipodal pairs** (which is the case `q = 0`-characteristic, where
the relation module has rank `n − φ(n) = n/2` and is generated by `1 + z^{n/2}`). The cost is then arithmetic:

| | relation module | corank | generated by |
|---|---|---|---|
| `ℚ`, `n = 2^m` | rank `n/2` | `φ(n) = n/2` | antipodal pairs `1 + z^{n/2}` — **(Match)** |
| `𝔽_q`, `d = \mathrm{ord}_n(q)` | rank `n − d` | `d` | the `q`-cyclotomic coset of `ζ` |
| **prize: `r ≡ 1 \bmod n`** | **rank `n − 1`** | **`1`** | **everything** |

> **At the prize `⟨r⟩ = 1`, `d = 1`, the cosets are singletons, `X^n−1` splits completely, and the relation module has
> corank `1` instead of `n/2`: the "extra" (alias) relations form a space of dimension `n/2 − 1`. Every configuration is
> a matching. (Match) is *vacuous* over `𝔽_r` at the prize.** This is O026 §160's smoothness remark — "`n \mid r−1` makes
> Frobenius trivial on the polygon, so the prize's field is the one with no Galois action" — in the currency of A16:
> the bit supply of the matching structure drops from `≈ (n/2)\log_2 n` to `\log_2 n`.

 `[D]` **The reading.** The prize field is chosen at exactly the point where the lane's only tool has no content. That
 is not a coincidence of the construction, it *is* the construction: (K) is hard because `r ≡ 1 \bmod n` deletes the
 alphabet. Any `𝔽_r` route must therefore come from the **norm gate** (A17.3), i.e. from height, not from structure —
 and A17.3 says the gate opens only for instances of conductor `h` with `φ(h)\log_2K < 256`.

**A17.5 Literature `[S]` — not load-bearing.**
 1. **T. Y. Lam & K. H. Leung, "On vanishing sums of `m`-th roots of unity in finite fields"** (arXiv math/9605216) —
    **the modular analogue exists and is by the same authors.** It studies the weight set `W_p(m)` (which `n` admit a
    vanishing sum of `n` `m`-th roots of unity in characteristic `p`) and produces a **threshold `n_0` above which every
    `n` is a weight** — i.e. *above a bounded length the characteristic-`p` theory has no structure at all*, which is
    A17.4's degeneration in their language. `[S]`
 2. **Lam & Leung, "On vanishing sums of roots of unity", J. Algebra (2000)** — the characteristic-zero theorem this
    lane uses (`n` a non-negative integer combination of the prime divisors of `m`; at `m = 2^k` this is "every
    vanishing sum has even length and decomposes into antipodal pairs"). Already banked as A14's input. `[S]`
 3. **"Sums of roots of unity vanishing modulo a prime", Archiv der Mathematik (2002)** — the **Conway–Jones modular
    analogue**: for a given prime `ℓ`, the *same* inequality between the number of terms `k` and the order of the roots,
    yielding a classification of such congruences. **This is the closest published object to what (K) needs at bounded
    length**, and the "same inequality" is the encouraging part: the bounded-length theory *does* transfer. Worth a
    re-derivation here before any use — it would give the `𝔽_r` substitute A8.2 asked lane C for. `[S]`
 4. **H. W. Lenstra, "Vanishing sums of roots of unity"**; **Conway–Jones, Acta Arith. 30 (1976)** — the rational
    classification of short vanishing sums (lengths `≤ 9`), the tool A10.4's `M = 4` target would consume. `[S]`
 `[D]` **What to do with item 3:** it is the only literature item that could change a verdict. If its inequality is
 `k`-versus-conductor and *not* `k`-versus-`ℓ`, then the bounded-length instances of (Match) transfer to `𝔽_r`
 independently of the norm gate, and A17.3's table is superseded. That is the one literature question worth a lane's time.

**A17.6 Cross-check on the pair-free branch `[P]`.** The coordinator's exact computation (`4` relations kill the family,
the pair-free branch guarantees `6`) agrees with A10.2 independently: `p_a = 0` gives `4R_2+R_3 ≥ 48`, i.e.
`4u_2+u_3 ≥ 24`, minimum `u_2+u_3 = 6` ✓; `p_a = 1` gives `4u_2+u_3 ≥ 10`, minimum `3` ✓ — and against `4` needed
(A16: deficiency `4` modulo the rotation) that is **short by exactly one relation**, as stated. The two untapped
full-strength sources of A16.4 are where it must come from.

**The prize is not proved.**

## A18. `[X]` The norm gate was a square too weak — the mass gate, the redone table, and the one literature item that would supersede it

*Round 8. Adjudication accepted in full. Header contract: `[P]` `⟨any⟩` — fold: → NS1003 §47 (the mass identity
`Σ_σ\lvertσα\rvert^2 = φ(h)μ(α)`), O026 §160; place: → this **is** the archimedean face, correctly used at last.
Literature `[S]`, not load-bearing.*

**A18.1 `[X]` on A17.3; the correct gate `[P]`.** A17.3 used `\lvertσα\rvert ≤ K` at every embedding, giving
`\lvert N(α)\rvert ≤ K^{φ(h)}`. That is the triangle inequality where AM–GM is available. Correctly: with
`μ(α) := \mathrm{mean}_σ\lvertσα\rvert^2` (`= K` when the `K` exponents are distinct, NS1003 §47),
> `\lvert N(α)\rvert^2 = ∏_σ\lvertσα\rvert^2 ≤ \Big(\mathrm{mean}_σ\lvertσα\rvert^2\Big)^{φ(h)} = μ^{φ(h)}`, hence
> **`\lvert N(α)\rvert ≤ μ^{φ(h)/2}`** — the *square root* of A17.3's bound. An alias needs `α ≠ 0`, `α ∈ 𝔓`, so
> `r \mid N(α)` and therefore:
> **no aliases `⟸` `\tfrac{φ(h)}{2}\log_2μ < \log_2 r`, i.e. `μ < μ^*(h) := r^{2/φ(h)}`.**

**This lane already had the correct gate and regressed.** A9.5 states the transfer window as *"`≤ 15` points at
conductor `256` (mass `< 15.8`) and `≤ 249` points at conductor `128`"* — and
`μ^*(256) = 2^{2·254.86/128} = 2^{3.982} = 15.80`, `μ^*(128) = 2^{254.86/16} = 2^{7.964} = 249.3`. **Exactly A9.5's two
numbers.** A17.3 is `[X]`; A9.5 stands and is hereby promoted to the lane's statement of the gate.

**A18.2 The table, redone `[P]`.** `\log_2r = 254.86`; `μ^*(h) = r^{2/φ(h)}`; margin `= \log_2r − \tfrac{φ(h)}2\log_2μ`.

| conductor `h` | `φ(h)` | critical mass `μ^*(h)` |
|---|---|---|
| `4` | `2` | `2^{254.86}` |
| `64` | `32` | `2^{31.9}` |
| `128` | `64` | `249.3` |
| **`256`** (`= 2n'`) | `128` | **`15.80`** |
| `n = 2^{20}` | `2^{19}` | `1.0007` — **nothing transfers at the bottom of the tower** |

| instance | `h` | mass `μ` | `\tfrac{φ}2\log_2μ` | verdict |
|---|---|---|---|---|
| **(Inv)** (12 monomials) | `256` | `12` | `229.4` | **transfers, `25.4` bits to spare** — `[X]` on A17.3's "does not transfer" |
| **two hubs, `e_4` half** (10 terms) | `256` | `10` | `212.6` | **transfers, `42.2` bits to spare** |
| **two hubs, `e_2` half** (20 terms) | `256` | `20` | `276.6` | **fails, short by `21.7` bits** — near the wall |
| hub multiplicity (`e_2+e_4`, 30) | `256` | `30` | `313.9` | fails by `59` bits |
| **(Rank₂-flat)** | `n = 2^{20}` | `≥ 2` | `≥ 2^{18}` | fails by orders of magnitude |

 `[D]` **Three readings.** (i) **(Inv) transfers**, so Lane G's layer-2 residue is a characteristic-zero statement after
 all — the `≥4`-incidence accident term of A15.1(ii) is *not* automatically (K). (ii) **The two-hub question splits**:
 its `e_4` half transfers with room, its `e_2` half misses by `21.7` bits. So the right move is to **run the hub
 argument on `e_4` alone** — `q = B_F` determines `(e_2, e_4)`, and if `e_4(F') = e_4(F)` alone already forces
 degeneracy, the whole question transfers. That is a new and concrete target. (iii) The gate is *not* tight: at
 conductor `n` it permits `μ ≥ 2`, yet length-`2` aliases are impossible because
 `N(ζ^a − ζ^b) = ±N(ζ^c−1)` is a **power of `2`**, never divisible by the odd `r`. **The true obstruction is that norms
 of short `±1`-cyclotomic integers at `2`-power conductor are `2`-power-dominated, which the mass gate cannot see.**

**A18.3 The literature item, chased `[S]`/`[C]` — and it would supersede the table.** The paper is
**R. Dvornicich & U. Zannier, "Sums of roots of unity vanishing modulo a prime", Archiv der Mathematik 79 (2002),
104–108** (paywalled; statement not obtained — what follows is `[S]` from secondary summaries plus `[D]` reconstruction,
**not usable until re-derived**). Reported content: *the same Conway–Jones inequality, for congruences modulo a prime
`ℓ` in place of equations over `ℚ`, with a classification of such congruences.*
 **Reconstruction of the shape `[D]`.** Conway–Jones (Acta Arith. 30 (1976)): a *minimal* vanishing sum of `k` roots of
 unity of squarefree order `N = p_1⋯p_s` satisfies **`Σ_i(p_i − 2) ≤ k − 2`**. At `N = 2^m` this is vacuous and gives
 Lam–Leung at `2` (every minimal sum is an antipodal pair). Modulo `ℓ` the new minimal relation is `ℓ·ζ ≡ 0`, of length
 `ℓ`, so the natural modular form is *the same inequality with `ℓ` adjoined to the prime divisors of `N`*:
 > **`(ℓ − 2) + Σ_{p \mid N}(p−2) ≤ k − 2`, i.e. at `N = 2^m`: `k ≥ ℓ = r`.**
 **If that is the statement, then no vanishing sum of fewer than `r` roots of unity of `2`-power order is `≡ 0 \bmod 𝔓`
 — every bounded-length (Match) instance transfers, the mass gate is unnecessary, and A18.2's table is superseded a
 second time.** Consistency checks it passes: it is compatible with A17.4 (the alias space has `𝔽_r`-dimension
 `n/2 − 1`, but its elements need `≥ r` terms when written with `±1` coefficients); and it explains A18.2(iii) (the
 norms are `2`-powers). **This is the single most valuable thing to verify in the whole safety half**, because it would
 convert *every* `⟨0⟩` statement of bounded length in this lane into an `⟨r⟩` one. It must be obtained and re-derived
 here before any use; what is needed is whether the inequality is length-versus-`\{p \mid N\} ∪ \{ℓ\}` (decisive) or
 length-versus-`\{p \mid N\}` only (vacuous at `N = 2^m`, hence useless).

**A18.4 What stands from A17 `[P]`.** Untouched by this correction: the **factorisation**
(Rank-core)`_r ⟺` (Rank-core)`_0`|stratum **and** no alias cores; the identification of the alias term as the **second
summand of (Match)_r**, so each instance carries its own miniature (K); and A17.4 — at `r ≡ 1 \bmod n` the
`r`-cyclotomic cosets are trivial, `X^n−1` splits completely, the corank falls from `n/2` to `1`, and **(Match) has no
content over `𝔽_r`**. Lane C's independent route (rotations survive as automorphisms, the twist does not; no residual
rigidity, only the group law, degree counts and a constant threshold) is the same statement from the other side.

**The prize is not proved.**

## A19. The two-hub question, closed by `e_4` alone — hub multiplicity is `1`, and it transfers to `𝔽_r`; plus what the `(1,−3,1,−3)` hyperplane is

*Round 9. Header contract: `[P]` `⟨0⟩` then `⟨r⟩` for A19.1–2 — fold: → O026 §162(b) (the five-set identity), §167
(hubs); place: → the mass identity NS1003 §47 supplies the gate, A18.1. A19.3 is `[D]` with one `[P]`.*

**A19.1 Theorem (hub rigidity from `e_4`) `[P]` `⟨0⟩` — new.**
> *Let `F, F' ⊂ μ_{2n'}` be **pair-free** `5`-subsets with `e_4(F) = e_4(F')`. Then `F = ωF'` for the root of unity
> `ω = e_5(F)/e_5(F')`. Consequently, if also `e_2(F) = e_2(F')` (i.e. `B_F = B_{F'}`, the two-hub hypothesis) and
> `e_2 ≠ 0`, then `ω^2 = 1`: **`F' = F` or `F' = −F`**, which are the same certificate classes (O026 §162(a)).*
> **Hub multiplicity is `1`.**

*Proof.* For a set of `t` unimodular points `e_{t−j} = e_t\,\overline{e_j}`; at `t = 5`, `j = 1`: `e_4 = e_5\overline{e_1}`. So
with `ε := e_5(F)`, `ε' := e_5(F')` (roots of unity), `e_4(F) = e_4(F')` reads `ε\overline{e_1(F)} = ε'\overline{e_1(F')}`,
i.e. `e_1(F) = ω\,e_1(F')` with `ω = ε/ε' ∈ μ_{2n'}`. Hence
> `Σ_{x∈F}x + Σ_{y∈F'}(−ωy) = 0` — **a vanishing sum of `10` roots of unity of `2`-power order.**
By Lam–Leung at `p = 2` (A14.2) it decomposes into **five antipodal pairs**. A pair inside `F` is an antipodal pair of
`F`, excluded by pair-freeness; a pair inside `−ωF'` is an antipodal pair of `F'`, likewise excluded. So all five pairs
are **cross** pairs `x = ωy`, i.e. `y ↦ ωy` is a bijection `F' → F`: `F = ωF'`. Then `e_2(F) = ω^2e_2(F')` and
`e_4(F) = ω^4e_4(F')`, so `B_F = B_{F'}` with `e_2 ≠ 0` forces `ω^2 = 1`. ∎

*Pair-freeness is not a restriction on the extremal case `[P]`:* a hub `F` with one antipodal pair has only `2`
pair-free sub-twists (only `x ∈ \{u,−u\}` kills the pair), and with two pairs, none. **So a hub that forces the full
`2h+1 = 5` twists is pair-free**, and the non-extremal hubs have a strictly smaller census (`2w_2` instead of `5w_2`).

**A19.2 It transfers `[P]` `⟨r⟩` — the second closed instance of (K).** The quantity `β := e_4(F) − e_4(F')` is *directly*
a `±1`-combination of `\binom54 + \binom54 = 10` roots of unity of conductor `2n' = 256` (each term is a product of four
elements of `μ_{256}`), so `μ(β) = 10` and by the mass gate (A18.1)
> `\lvert N(β)\rvert ≤ 10^{φ(256)/2} = 10^{64} = 2^{212.6} < 2^{254.86} = r`,
so `β ∈ 𝔓` forces `β = 0` and A19.1 applies verbatim over `𝔽_r`: **`42.2` bits to spare.** The `e_2` relation — the one
that misses the gate by `21.7` bits — **is never used**. So:
> **Two-hub question: closed, `⟨0⟩` and `⟨r⟩`. Hub multiplicity `= 1`.** This closes A12.4(ii)/A13.4; sets A12's
> `×\#\text{hubs}` column to **`1`**; upgrades A13.5's "`≤ 5` points on a genuinely quadratic line" from conductor data
> to a **theorem** (`5` sub-twists of one hub, and there is only one hub); and makes A13.1(c)'s `Θ(1)` for the ideal
> mechanism **unconditional over both fields**. With (Inv) (A18.2) this is the second bounded-length instance of (K)
> closed by the mass gate.

**A19.3 The `(1,−3,1,−3)` hyperplane `[D]`, with one proved tool.**
 **(a) A proved constraint on the relation set `[P]` `⟨0⟩` — new.** For **odd** `g`, `T^g` is again flat (§219.4(iii)),
 and a relation `⟨v,b⟩ ≡ n/2` transforms as `⟨v, gb⟩ = g⟨v,b⟩ ≡ g·\tfrac n2 ≡ \tfrac n2 \pmod n`. **So the relation set is
 Galois-stable: `Λ(gb) = Λ(b)` for every odd `g`.** Hence "all relations lie in `H`" is a **Galois-invariant attribute**
 of the configuration, and one may normalise `b` by any Galois twist without changing the question — a free reduction of
 the search space by a factor `φ(n)/2`.
 **(b) What the normal should be.** `(1,−3,1,−3)` has three tells, all pointing the same way: it is invariant under the
 swap `1↔3, 2↔4` (a **period-`2` pattern** in the quotient — the signature of the `μ_2`-structure the conjecture is
 about); modulo the already-quotiented rotation `𝟙`, `(1,−3,1,−3) = 𝟙 − 4(0,1,0,1) ≡ −4(0,1,0,1)`, i.e. up to the
 factor `4 = M` it is the **indicator of one alternating half**; and the index asymmetry falls on `5` and `7` — **two
 indices of the same parity**, i.e. one `μ_2`-class. My prediction:
 > **the hyperplane is the `μ_2`-defect functional** — "the alternating sum of the exponents over the two `μ_2`-classes"
 > — i.e. exactly the quantity whose vanishing *is* the conclusion `e_1(T) = 0`.
 **The one-line test:** pull the normal back to `ℤ^8` and check whether it is congruent, modulo the flatness row space
 and `𝟙`, to `(1,1,1,1,−1,−1,−1,−1)` or to a multiple of `(0,1,0,1,0,1,0,1)`. I cannot do it without the quotient basis;
 **please send the basis and I will settle it.**
 **(c) If the prediction holds, the consequence is structural, not computational `[D]`.** A configuration all of whose
 guaranteed relations lie in the `μ_2`-defect hyperplane is precisely one whose relations **cannot see the quantity to
 be killed** — the conjecture's blind spot. Then no amount of §224.4 relation-counting can close the pair-free branch,
 because every §224.4 relation is a statement about *sums of exponents* and the blind ones are exactly those orthogonal
 to the defect. **What is needed is a relation transverse to the defect, and A16.4 names the two candidates**: the
 remaining flatness identities `e_5e_2 = e_6e_1`, `e_6e_3 = e_7e_2` — which involve `e_2, e_3` and are therefore *not*
 `μ_2`-blind — and §224.2 at non-zero lag. That is where I would now spend the effort, and it is the same list as
 before, arrived at from the opposite direction.

**The prize is not proved.**

## A20. `[X]` The blind spot is not the `μ_2`-defect — it is a *pair rotation*, and that is an invariant statement

*Round 10. A19.3(b)'s prediction is refuted by the coordinator's test (`φ = 𝟙 − 4(e_5+e_7)`, membership `⟺ v_5+v_7 = 0`);
accepted. Header contract: `[P]` `⟨0⟩` for items 2–3 — fold: → O026 §138(e), §145 (pair-freeness of twists); place:
→ §224 is the same object at the archimedean place. Item 1 is `[D]`.*

**A20.1 `[X]` on A19.3(b), and what indices `5, 7` are `[D]`.** In my representative
`L = [(1,1,−1,−1,0,0,0,0);(0,0,0,0,1,1,−1,−1);(1,0,1,0,−1,0,−1,0)]` (`0`-based) the supports are
`\{0,1,2,3\}`, `\{4,5,6,7\}`, `\{0,2,4,6\}`, so `\{5,7\}` are **the two indices meeting row 2 only, and there with
opposite signs**; they are free columns. **So `5` and `7` are not a distinguished pair of the flatness structure —
they are an artefact of the representative `L`**, and the hyperplane `H` is attached to the chosen relation triple, not
to the problem. *(This matters: a different admissible triple gives a different pair, so "the `(1,−3,1,−3)` hyperplane"
is one member of a family, and the right question must be asked invariantly.)*

**A20.2 The invariant form of the blind spot `[P]` `⟨0⟩` — this is the content.** Every relation vector has coefficient
sum `0`, so `φ(v) = −4(v_5+v_7)` and membership is `v_5 + v_7 = 0`. Generalise and dualise: for a pair of indices
`\{i,j\}` let `π_{ij} := e_i + e_j ∈ ℤ^8` and consider the **pair rotation**
> `R^{ij}_t : b_i ↦ b_i + t,\quad b_j ↦ b_j + t,\quad b_l ↦ b_l\ (l ≠ i,j)`.
Then `⟨v, R^{ij}_tb⟩ − ⟨v,b⟩ = t(v_i+v_j)`, so:
> **A relation `v` survives every pair rotation of `\{i,j\}` `⟺` `v_i + v_j = 0` `⟺` `v ∈ H_{ij}`. Hence: *a
> configuration's guaranteed relations fail to span iff there is a pair `\{i,j\}` such that the whole relation set is
> invariant under the one-parameter pair rotation `R^{ij}`.*** The blind direction is `π_{ij} = e_i + e_j`, and it is
> the single uncut direction of A16's `4`-dimensional quotient. *(Compatible with the measurement: `H_{ij}` consists of
> the relations avoiding both indices together with those using them **on opposite sides** — which is exactly why `5`
> and `7` came out over-represented.)*

 **Geometric reading `[D]`.** `R^{ij}_t` rotates the two points `x_i, x_j` together and fixes the other six: it
 preserves `x_i/x_j` and everything else. So the blind spot is: *the guaranteed relations cannot distinguish a
 configuration from its one-parameter family of "rotate one chord".* That is a far more specific object than a `μ_2`
 class, and it is falsifiable.

**A20.3 Why the pair rotation is the right thing to attack, and the first-order computation `[P]`.** Under `R^{ij}_t`:
> `e_1 ↦ e_1 + (ζ^t−1)(x_i+x_j)`, and `e_2 ↦ e_2 + (ζ^t−1)\big[(x_i+x_j)(e_1 − x_i − x_j)\big] + (ζ^{2t}−1)x_ix_j`.
Two consequences.
 (a) **`e_1` responds linearly with coefficient `x_i + x_j`.** In the **pair-free branch** `x_i + x_j ≠ 0` for every
 pair (an antipodal pair is exactly `x_i + x_j = 0`), so **the pair rotation always moves `e_1`** — it cannot be a
 symmetry of the conclusion. It is a symmetry only of the *relations we have counted*, which is the precise sense in
 which they are insufficient.
 (b) **`e_2` and `e_3` respond at second order** (`ζ^{2t}` from the term `x_ix_j`). **So any identity involving `e_2`
 or `e_3` is transverse to every pair rotation**, whereas the §224.4 relations — all derived from `‖e_1‖^2 = ‖e_3‖^2`
 through *sums of exponents* — are not. This is a *reason*, not a coincidence, for A16.4's list:
> **the two untapped full-strength sources — the remaining flatness identities `e_5e_2 = e_6e_1`, `e_6e_3 = e_7e_2`, and
> §224.2 at non-zero lag — are exactly the identities whose leading pair-rotation response is quadratic, hence exactly
> the ones that break `H_{ij}` for every `\{i,j\}`.**

**A20.4 The statement to prove, in final form `[C]` `⟨0⟩`.**
> *No pair-free flat `8`-set `T ⊂ μ_n` at `M = 4` admits a pair `\{i,j\}` with all of its §224.4 relations in `H_{ij}`.*
Equivalently, by A20.2: *no such `T` has its guaranteed relation set invariant under a pair rotation.* By A20.3(a) the
obstruction is not that the rotation preserves flatness — it does not, since it moves `e_1` — but that the relations we
have derived are blind to it. **Closing it needs one identity with a quadratic pair-rotation response**, and A20.3(b)
names the two candidates. With A19.3(a) (Galois stability, `Λ(gb) = Λ(b)`) the configuration may first be normalised by
a Galois twist, so the search is over `\binom82 = 28` pairs and one normalised orbit representative.

**The prize is not proved.**

## A21. Deconvolution: the corpus asked it twice, and the lacunary literature does not reach it — its conclusion is our hypothesis

*Round 11, §244's framing. Rider (a) first. Header contract: `[D]` with `[P as cited]` corpus locations and `[S]`
literature — fold: → O026 §109(b), §137(a)(c); place: → NS1003 §65 is the one-factor case at the same place.*

**A21.1 Rider (a): yes, twice, and one of them states §244 verbatim `[P as cited]`.**
 - **O026 §109(b)** already has the framing, in these words: *"`γ ∈ Bad(ℓ)` iff some `V_T·(F_1+γF_2)` has a gap of length
   `a` at degrees `[t, t+a−1]` — **a lacunary product of the line's polynomial with a cyclotomic locator**."* That is
   §244's sentence, written at §109.
 - **O026 §137(a), "Lacunary form"** is its dual: `U` is self-pierced iff *"a polynomial with coefficient support in
   `[0,|S|−M−1] ∪ \{|S|−1+jM : j ≤ q\}` has `S` among its roots"* — a coefficient **gap of length `M−1`** followed by
   `q+1` monomials spaced by `M`.
 - **O026 §137(c)** names it: *"a **gapped multiple of the locator** of `S`, §109(e)'s object with the roles reversed"*,
   and supplies two things the new framing should inherit: the **expected codimension `M − q − 1`** (at the prize
   `M = 8192`, `q ≤ 63`), and the identified missing input — *"a proof must use that the `S_i` lie on **distinct cosets
   of the same subgroup** … e.g. by averaging the vanishing conditions over the rotations `U ↦ ωU`, `ω ∈ μ_M`, which
   preserve self-piercedness and the labels."* **That rotation-averaging is the concrete unexploited move**, and it is
   the same `μ_M`-averaging that A20's pair rotation is a two-point special case of.
 So §244 is a *reframing* of a question the corpus posed at §109/§137 and left open with an expected codimension and a
 named tactic. Novel is the word "deconvolution" and the explanation it gives of the stopping points (two-term and
 contracted lines escape because their conditions are termwise — the filter is a comb, and deconvolution by a comb is
 trivial). That explanation is worth keeping; the object is banked.

**A21.2 Rider: the literature, and its shape `[S]` — the answer to the coordinator's three-way question.** Searched:
Schinzel (*Polynomials with special regard to reducibility*, ch. on lacunary polynomials), Zannier (*Composite lacunary
polynomials and the proof of a conjecture of Schinzel*, Invent. Math. 2008 / arXiv:0705.0911), Bombieri–Zannier,
Fuchs–Mantova–Zannier (JAMS 2018), Filaseta et al., and the sparse-quotient line (*New bounds on quotient polynomials …
divisibility testing of sparse polynomials*).
> **The shape is: bounded in terms of the NUMBER OF TERMS, with the conclusion "cyclotomic part × bounded-degree
> remainder".** Schinzel's conjecture/Zannier's theorem: *if `g∘h` has boundedly many terms then `h` has boundedly many
> terms*; Bombieri–Zannier and Schinzel: *a lacunary `f` with `k` terms, stripped of its cyclotomic factors and powers
> of `x`, has factors of degree bounded in `k` (and the height)*, over arbitrary number fields.
**Two independent reasons it does not reach us, and the second is the important one.**
 1. *Wrong parameter.* Our filter `S_γ` has up to `n−N = 2^{19}` terms and `\deg Λ_T = t = 516\,095`. Any bound `B(k)`
    with `k ≈ 2^{19}` is vacuous. Only the **periodicity** alternative is affordable, exactly as the coordinator says.
 2. **Wrong hypothesis, and the conclusion is our hypothesis.** The literature assumes *few terms in the product* and
    concludes *the factor is cyclotomic up to bounded degree*. We assume a **long gap** (`a` consecutive zero
    coefficients — a polynomial may have a long gap and still have very many terms; the two hypotheses are
    incomparable), and our factor `Λ_T` is **split over `μ_n` by hypothesis — every root is a `2`-power root of unity,
    so it *is* entirely "the cyclotomic part" and the bounded-degree remainder is trivial.** **The literature's
    dichotomy terminates exactly where our problem begins:** it tells us the factor is a product of roots of unity, and
    we are asking *which subset of `μ_n`*.
 `[D]` **Verdict.** The lacunary theory is not the prior art for this question; it answers a different question whose
 answer we already assume. **Our version is a genuinely new special case, with the strong hypothesis (split over `μ_n`)
 and the wrong-way parameter (gap length, not term count).** The nearest true prior art is the corpus's own
 **NS1003 §65** (the one-factor case: a gap in a *set's* spectrum forces period — the ruler) and its sharpening; §244 is
 the two-factor (deconvolution) extension of §65, and there is no published two-factor version that I can find.
 *What would have changed the verdict:* a bound parameterised by **gap length** rather than term count. I did not find
 one; if a lane finds a "long gap in a product" theorem, it supersedes this section.

**A21.3 The shape our statement must have `[C]` `⟨0⟩`.** Given A21.2, the target cannot be borrowed and must be stated
natively:
> **(Deconv).** *Let `A ∈ F[z]` be fixed with `A(0) ≠ 0`, and `B = Λ_T` split over `μ_n` with `\deg B = t`. If `AB` has
> `a` consecutive zero coefficients in a window of degree `≥ t`, then `T` is a union of cosets of `μ_{M}` up to the
> nulls of `A` and a bounded remainder, `M = 2^{⌈\log_2a⌉−1}`.*
The `μ_M`-rotation averaging of §137(c) is the move; the expected codimension `M − q − 1` is the budget; and the
**comb degeneration** (`A` supported on a coset progression ⟹ the conditions become termwise and (Deconv) is false as
stated) is the boundary case that fixes "up to the nulls of `A`". **That boundary is the same phenomenon as A20's blind
pair rotation: a filter that cannot separate two positions.** `[D]` I take that as evidence the two open threads —
(Deconv) and the `(4,2)` pair rotation — are one obstruction at two scales.

**A21.4 Rider (b), the `(4,2)` thread `[D]`.** Kept alive and unchanged: the shortest path to the pair-free branch is
one identity with **quadratic pair-rotation response**, candidates `e_5e_2 = e_6e_1`, `e_6e_3 = e_7e_2` and §224.2 at
non-zero lag (A20.3(b)). Nothing in this round displaces it; A21.3's last remark *supports* it, since the `μ_M`-rotation
average of §137(c) is the many-point version of exactly that move.

**The prize is not proved.**

## A22. The fold descent for gaps (NS1002 §27) applied to deconvolution — the half-coset union is the descent's *self-similar orbit*, and (Deconv) repairs to a trade-off inequality

*Round 12. `[X]` on A21.3's (Deconv) accepted (both refutations). Parametric only. Header contract: `[P as cited]` for
§27, `[P]` for the derivations, `[C]` for item (d) — **fold test:** → NS1002 §27(a)(b) *is* the fold of this question
(the descent's level `j` is the conductor `n/2^j`), and O026 §138(c)(f), §137(c), §109(b) are its boundary data;
**place:** the descent is a coefficient identity with no archimedean face — swept NS1003 §32/§47/§48, not found.*

**A22.0 Why (Deconv) had to fail, in one line `[P]`.** Lane I's refutation is *already encoded* in §27(c)'s shape: with
`A := ΩΛ^{-1} \bmod z^N` the filter has `\deg A ≈ N`, so any correct statement must carry `q = \deg A` as a cost. A
conclusion of the form "`T` is periodic" cannot; a **trade-off inequality** can. That is the repair.

**A22.1 (a) The descent step for a product `[P]` `⟨any⟩`.** Split `T = P ⊎ Q`, `P` the union of the antipodal pairs of
`T`, `Q` the pair-free rest. Then (§27(b)) `Λ_T(z) = \tildeΛ_{\mathrm{fold}P}(z^2)\,Λ_Q(z)`, so with the filter `A`:
> `A·Λ_T = \tildeΛ_{\mathrm{fold}P}(z^2)\,·\,(AΛ_Q)(z)`, which is §27(a)'s shape `G(z^2)H(z)` with
> **`G = \tildeΛ_{\mathrm{fold}P}` (the unknown, folded) and `H = AΛ_Q` (the filter, *enlarged by the pair-free part*).**
By §27(a), `[z^{2j}](AΛ_T) = [z^j](G H_e)` and `[z^{2j+1}](AΛ_T) = [z^j](GH_o)`, so a gap of length `a` on `[t, t+a)`
gives **two** gap problems at conductor `n/2`:
> **`\big(n/2,\ \mathrm{fold}(P),\ (AΛ_Q)_e,\ ⌊a/2⌋\big)` and `\big(n/2,\ \mathrm{fold}(P),\ (AΛ_Q)_o,\ ⌊a/2⌋\big)`**,
> with filter degree `q ↦ ⌊(q+\lvert Q\rvert)/2⌋`; the even branch preserves `H(0) ≠ 0`.
**Length halves, count doubles, and `2^jL_j ≈ L` is conserved** (§27(b)(ii)). *The structural content: the descent
separates the part of `T` that is periodic — which folds and stays the unknown — from the part that is not, which is
absorbed into the filter.* That is deconvolution with the unknown shrinking by a factor `2` per level.

**A22.2 (b) The half-coset exception: the descent's self-similar orbit `[P]` `⟨any⟩` — the test passes.** Let
`U = ⊔_{i≤k}x_iμ_{M'}` be `k` half-cosets in distinct `μ_M`-cosets (`M' = M/2`, §138(c)). Since `M'` is even,
`−1 ∈ μ_{M'}`, so **every half-coset is a union of antipodal pairs: `Q = ∅`**. Hence the descent step is free
(`q ↦ ⌊q/2⌋`, no inflation) and
> `\mathrm{fold}(U) = ⊔_i x_i^2μ_{M'/2}` — **again `k` half-cosets, in distinct `μ_{M/2}`-cosets, at conductor `n/2`.**
**So the half-coset union neither stalls the descent nor is excluded by it: it is the descent's exact self-similar
orbit, and the unique configuration on which the descent costs nothing** (`\lvert Q_j\rvert = 0` at every level, so the
telescoped defect `Σ_i2^i\lvert Q_i\rvert = 0`). It terminates: after `\log_2M'` levels the half-cosets are single
points, i.e. **`k` distinct points at conductor `2n/M` — a pair-free set — where §27(d)'s base applies** (§99: a
pair-free set has no vanishing record at all; (TOE) quantitatively, for `q < \lvert S\rvert`), with residual gap
`⌊a/M'⌋`. **The descent produces the exception as its boundary case, exactly as the sharpest test asked. I take this as
decisive evidence that the descent is the right machine**, and it explains §138(c) structurally: the counterexample is
not an accident but the fixed point of the only available transport.

**A22.3 (c) The accumulated hypothesis, and the currency `[P]`.** Telescoping §27(b):
> **`2^jq_j ≤ q + \mathrm{def}_{2^j}(T)`**, where `\mathrm{def}_{2^j}(T) = Σ_{i<j}2^i\lvert Q_i\rvert = \lvert T\rvert − 2^j\lvert T_j\rvert`
> is *the minimum number of points to delete from `T` to make it `μ_{2^j}`-periodic*, and `L_j = ⌊L/2^j⌋`.
The descent says something at level `j` iff `L_j > q_j`, i.e.
> **`L ≳ q + \mathrm{def}_{2^j}(T) + 2^j`** — the accumulated hypothesis; at the terminal level `M = 2^{⌈\log_2a⌉}` this
> is §27(c)'s exact form **`L + \mathrm{def}_M(T) + q = M − 1`**: *gap `+` defect `+` augmentation `=` period `−1`*.

 **Currency, against C15 `[D]`.** §27(b)(ii) is explicit that **`2^jL_j ≈ L` is invariant — conditions are conserved**.
 So the descent is **information-conserving**: it is a *re-coordinatisation*, not a source of bits, and its only loss is
 the floor, `≤ 1` unit of `L` per level, hence **`≤ \log_2(n/M)` units in total — additive in levels**. C15's carry
 accumulates at `\log_2n/\log_2M` *per full-strength relation* — a rate, multiplicative in relations. **Different
 currency, and the descent is the cheaper one**: it costs additively what the carry costs multiplicatively. The
 corollary matters more than the comparison: **the descent supplies no information of its own — all the content sits in
 its base** (§99 non-lacunarity; (TOE) as the quantitative base, open, and refuted in its unrestricted form at
 `q ≥ \lvert S\rvert`). In A16's bit accounting the descent is worth `0` bits and is a transport of the bits one has.

**A22.4 (d) The replacement `[C]` `⟨0⟩`, half-coset-admitting and consistent with (A1′).**
> **(Deconv′).** *Let `A` be a filter with `A(0) ≠ 0`, `\deg A = q`, and `B = Λ_T` split over `μ_n`. If `AB` has a gap of
> length `L`, then there is a power of two `M ≥ L+1` with*
> > **`L + \mathrm{def}_M(T) + q ≤ M − 1`,**
> *`\mathrm{def}_M(T)` the `μ_M`-defect. Equivalently: `T` contains a full `μ_M`-coset and is `μ_M`-periodic up to
> `M − 1 − L − q` points.*
 **Three checks.** (i) *Half-cosets admitted.* For `U = ⊔x_iμ_{M'}` the set **is** `μ_{M'}`-periodic, so
 `\mathrm{def}_{M'}(U) = 0`, and `E_U = ∏(1−c_iz^{M'})` has gaps of length `M'−1`: the inequality holds with equality at
 `M = M'`, `q = 0`. **The conclusion is periodicity at the *half* period `M/2`, which is exactly why Claim A (period
 `M`) was false** — the shape the coordinator asked for. (ii) *Consistent with (A1′)* (§138(f): a coset-free
 self-pierced `U` contains a full `μ_{M/2}`-coset up to `f(q)` points): (Deconv′) at `M/2` **is** (A1′), with
 `f(q) = M/2 − 1 − L − q` made explicit. (iii) *Survives Lane I's refutation.* With `A = ΩΛ^{-1}\bmod z^N` we have
 `q ≈ N`, so the inequality forces `M ≳ N` and says nothing — **correctly**. The inequality *is* the statement that a
 long gap is free unless the filter degree is bounded, so **all the content is the pencil restriction on `q`**, as Lane I
 said. `[D]` Status: (Deconv′) is §27(c)'s exact form promoted from a set to a product; §27(c) verified it exhaustively
 at `n = 8, 16` for the one-factor case; the product case needs the descent (A22.1, proved) plus the base
 (§99 `[C]` + (TOE) `[C]`), so **(Deconv′) is conditional on the base, not on the transport.**

**The prize is not proved.**

## A23. `[X]` The sign of `q`; the excess is §27(c)'s `L`; and what a proper symmetric GAP is in `ℤ/2^m`

*Round 13. A22.4's (Deconv′) retracted `[X]` — accepted, with the reason located below. Parametric. Header contract:
`[P]` `⟨any⟩` for A23.1–2 — fold: → NS1002 §27(c) (the law), O026 §109(a) (the Toeplitz window); place: → the GAP
question is additive and `2`-adic, no archimedean face; `[S]` for the literature, not load-bearing.*

**A23.1 `[X]` Why the sign was wrong, and the exact correspondence `[P]` `⟨any⟩`.** The error is a conflation of two
different `q`'s, and §27(c) already distinguishes them:
 - **`q_{\rm int}`, the *augmentation*** — §27(c)'s `q`, internal to the set: `E_S = (\text{poly in }X^M)·E_D·H`,
   `\deg H = q_{\rm int}`. It is part of the set's own structure and **it is a cost**.
 - **`q_{\rm ext} = \deg A`, the *filter*** — external. By the reviewer's triangularity argument a filter of degree
   exactly `a` exists for **every** split `Λ`, so **`q_{\rm ext}` is a subsidy, not a cost**: every `T` buys a gap of
   length `q_{\rm ext}` for free. A22.4 put it on the wrong side.
 The correct bookkeeping subtracts the subsidy and adds the cost:
> **`\mathbf{e} := L − q_{\rm ext}`** (the **excess** `=` the rank deficiency of the `L×(q_{\rm ext}+1)` Toeplitz window
> of `Λ_T`, since a degree-`q` filter with an `L`-gap exists iff that window has rank `≤ q_{\rm ext}`; `e ≤ 0` is free),
> and then **§27(c) holds verbatim with `L ↦ e`:**
> > **`e + \mathrm{def}_M(T) + q_{\rm int} = M − 1`** — *excess `+` defect `+` augmentation `=` period `−1`.*
 **So the coordinator's (Deconv″) `e + \mathrm{def}_M(T) ≤ M−1` is exactly §27(c) under `L ↦ e`, with the inequality
 obtained by dropping `q_{\rm int} ≥ 0`.** The correspondence is confirmed, and the two equality cases check:
 a full `μ_M`-coset (`q_{\rm ext} = 0`, `L = e = M−1`, `\mathrm{def} = 0`) and **a coset minus one hole**
 (`q_{\rm ext} = 1`, `L = M−1`, `e = M−2`, `\mathrm{def}_M = 1`: `(M−2)+1 = M−1`) — the second is `a^* = \lvert H^*\rvert+1`
 appearing by itself, as observed.

**A23.2 What a proper symmetric GAP is in `ℤ/2^m` `[P]` `⟨any⟩` — the conjecture is half right, and the half that fails
matters.** Let `P = \{x_1a_1 + ⋯ + x_ra_r : \lvert x_i\rvert ≤ N_i\} ⊂ ℤ/2^m` be **proper** (all `∏(2N_i+1)`
representations distinct) and symmetric. Write `a_i = 2^{v_i}u_i` with `u_i` odd and `v := \min_iv_i`.
> **(i)** *Every subgroup of `ℤ/2^m` is cyclic and is `2^wℤ/2^m`; the `a_i` generate `H := ⟨P⟩ = 2^vℤ/2^m`, of order
> `2^{m−v}`. So `P ⊆ H`, and `H` is **canonically attached to `P`**.*
> **(ii)** `\lvert P\rvert = ∏_i(2N_i+1)` is **odd**, while `\lvert H\rvert` is a power of two. **Hence a proper
> symmetric GAP in `ℤ/2^m` is never a subgroup** (beyond `\{0\}`); it is a symmetric box filling the fraction
> `\lvert P\rvert/2^{m−v}` of a canonical cyclic subgroup, and it can fill it only up to one element.
> **(iii)** *The rigidity, in its correct form:* **the approximate-subgroup rigidity of a `2`-group is not "GAP `=`
> subgroup" but "`⟨\text{GAP}⟩` is a subgroup and is determined by the GAP"** — the rank `r` and the side lengths `N_i`
> are free, only the *ambient* is rigid. This **is** the additive form of "the whole is divided only by `2`", but it
> bites on the span, not on the box.
 `[D]` So the conjecture "a GAP is a coset of `μ_M` up to bounded index and bounded exceptions" holds **only for GAPs
 that fill their span**, which is an extra hypothesis (`ρ` exactly at the threshold `≈ 1/\lvert H\rvert`); a proper GAP
 of size `≪ \lvert H\rvert` is a genuine box and is *not* coset-like.

**A23.3 The dictionary, with its failures marked `[D]`/`[C]`.** Coordinates `a_i ↔ b_x` (`x ∈ T`), `n_{\rm LO} ↔ t = \lvert T\rvert`.

| inverse LO (Nguyen–Vu) `[S]` | our object | verdict |
|---|---|---|
| rank `r = O(1)` | number of `2`-adic digit blocks the exponents straddle | **matches**: by A23.2 a GAP in `ℤ/2^m` is a mixed-radix box, and `r` counts its blocks — "bounded rank" `=` "bounded number of levels of the tower" |
| GAP size `O(1/(ρ\,t^{r/2}))` | `M` (the period) | **matches only if the GAP fills its span** (A23.2(ii)); otherwise size `↔ \lvert P\rvert < \lvert H\rvert` and the conclusion is weaker than periodicity |
| `εn` exceptional coordinates | `\mathrm{def}_M(T)` | **matches, and is the best-fitting entry** |
| concentration `ρ` | `e` or `2^{−e}` | **weakest link.** `M ↔ 1/(ρt^{r/2})` and `e ≤ M−1−\mathrm{def}`, so `e` is the *quality of the conclusion*, not the hypothesis; the hypothesis-side match is `ρ ≈ 1/M`. `2^{−e}` is a plausible reading of "each unit of excess is one binary condition" but I cannot derive it |
| conclusion "`a_i ∈ P`" | `T` **localised** in a subgroup (`b_x ≡ 0 \bmod 2^v`) | **DOES NOT MATCH.** Our target is `T` **invariant** under `+n/M` (a union of cosets). Localisation and invariance are **Fourier-dual**, not the same statement |

**Four honest failures, in order of seriousness.**
 1. **Localisation vs periodicity (new, and the most serious).** Inverse LO concludes *the coordinates lie in a
 structured set*; (Deconv″) concludes *the set is invariant under a translation*. These are exchanged by the fold, so
 the transfer needs a **dualisation step**, not a translation. Any claim that "the inverse theorem's conclusion *is*
 (Deconv″)'s conclusion" must supply it.
 2. **Slice, not cube** (the coordinator's own flag): our sums are over **fixed-size** subsets. But this one has a
 repair, and it is instructive: `Λ_T(z) = ∏_x(1+ζ^{b_x}z)` encodes every slice at once and `z` separates them, so
 **the filter `A(z)` is precisely the device that converts a slice statement into a cube statement** — `A·Λ_T` is a
 weighted sum over slices. *The filter is not an obstruction to Littlewood–Offord; it is the interpolation weight.*
 3. **Vanishing, not concentration.** `e_j(T) = 0` is the *balance* `N_j(v) = N_j(v+n/2)` — a statement about the
 **Fourier coefficient** `\hat N_j`, not about `\max_vN_j(v)`. So the right entry point is **Halász's Fourier route, and
 the corpus has it in house (`notes/halasz_w2_proof.md`)**, not Nguyen–Vu's inverse theorem. `[D]` I would put the
 effort there: the in-house proof already works in the model where our hypothesis lives.
 4. **Signs `\{0,1\}` not `\{±1\}`** — repairable: `Σ_{x∈A}b_x = \tfrac12\big(Σ_Tb_x + Σ_xε_xb_x\big)`, a shift and a
 factor `2`. Not a real obstruction at a `2`-power modulus beyond one bit of precision.

**A23.4 What I would state `[C]` `⟨0⟩`.** Given A23.2 and failure 1, the honest target is not "inverse LO gives
(Deconv″)" but:
> *if the level-`j` subset-sum counting function `N_j` of `T` has a non-trivial translation symmetry for `e` consecutive
> `j`, then `T` is `μ_M`-periodic up to `M−1−e` points for some `M ≥ e+1`* — **an inverse theorem for *symmetry* of the
> subset-sum distribution, which is the dual of an inverse theorem for its *concentration*.**
The dual pair is the same archimedean/`2`-adic pairing the programme keeps meeting (§27(b)(i)); Halász (item 3) is the
tool on the symmetry side. **Not proved here.**

**The prize is not proved.**

## A24. From §28(a) to structure: the window at `j = 1` is proved, the shifted window is the whole difficulty — and the filter is what shifts it

*Round 14. Header contract: `[P]` `⟨any⟩`/`⟨0⟩` as marked — fold: → NS1002 §28(a) (the balance), §27(b)(c) (the
descent and the law), **NS1003 §65** (shell closure: the upgrade machine), O026 §99; place: → A4.3's Lucas run lemma is
the same statement at `π`, already in this lane. **The hypothesis `n = 2^m ≥ 4` is carried on every statement below**
(§28(a)'s proof needs `\{ζ^v\}_{v<n/2}` to be a `ℤ`-basis, i.e. `Φ_n = X^{n/2}+1`); it has been dropped three times in
transit and is not dropped here.*

**A24.1 (a) The `e`-consecutive equivalence, and the identification `[P]` `⟨0⟩`.** By §28(a), for `n = 2^m ≥ 4`,
> **`N_j(v) = N_j(v+n/2)` for all `v` and all `j ∈ [j_0, j_0+e)` `⟺` `e_j(T) = 0` for `j ∈ [j_0, j_0+e)` `⟺` `E_T(z)` has a
> gap of length `e` on the window `[j_0, j_0+e)`.**
**The identification the coordinator asked for holds**: this is §247's *gap in a product with `q_{\rm ext} = 0`*, so with
`e = L − q_{\rm ext} = L` the law reads `e + \mathrm{def}_M(T) + q_{\rm int} = M−1` — **§27(c) verbatim**, and **§28(a) is
its first line (`e = 1`).** *So the target is (Deconv″) with the filter removed.*

 **The boundary of the equivalence, and it is sharp `[P]`.** §28(a) uses that the `N_j(v)` are **non-negative integer
 counts**. For `q_{\rm ext} > 0` the coefficients of `A·E_T` are `Σ_iA_ie_{j−i}(T)` — *signed* combinations — and the
 `⟺` fails in the `⟸` direction. **So §28(a) is available exactly at `q_{\rm ext} = 0`.** This is A23.1's two-`q`
 distinction reappearing, now as an obstruction to the counting model rather than to the bookkeeping.

 **First consequence, free and sharp `[P]` `⟨0⟩` — the run bound.** §28(b) says `e_j(T) = 0 ⟹ \binom kj` even
 (`k = \lvert T\rvert`), i.e. `j` is not a Lucas submask of `k`. By this lane's A4.3 (M4 at scale `M`): *for any power of
 two `M > k`, every `M−k` consecutive integers contain a submask of `k`.* Hence
> **Run bound.** *For every multiset `T` on `μ_{2^m}` with `\lvert T\rvert = k`, and every power of two `M > k`, the
> half-turn symmetry of `N_j` holds for at most `M − k − 1` consecutive `j`; in particular `e ≤ M_k − k − 1` with `M_k`
> the least power of two exceeding `k`.*
 *Sharp:* `T = μ_M` (`k = M`, `M_k = 2M`) gives `e ≤ M−1`, attained (§28(b)(ii)). *Consistent with §247:*
 `T = μ_M∖\{x\}` has `k = M−1 = 2^a−1`, all binomials odd, so `e ≤ 0` — **no gap at `q_{\rm ext} = 0`**, and the
 `L = M−1` gap of that equality case exists only with `\deg A = 1`. **The filter is doing real work, and the run bound
 measures exactly how much.**

**A24.2 (b) The upgrade, proved at the window `j = 1` `[P]`, open at `j_0 > 1` `[C]`.** First the coordinator's
observation, confirmed: **the subgroups of `ℤ/2^m` form a chain `μ_2 ⊂ μ_4 ⊂ ⋯`** (a cyclic `2`-group has exactly one
subgroup of each order), so there is no lattice to search and the only possible route is induction on depth `[P]`.
 **(i) The exact endpoint `[P]` `⟨any⟩`.** `E_T(z) ∈ F[z^{M}]` `⟺` the root set is `μ_M`-invariant `⟺` **`T` is
 `μ_M`-periodic** `⟺` `e_j(T) = 0` for **every** `j` with `M ∤ j`. So `μ_M`-periodicity is a *total* vanishing
 statement, and the target must upgrade a **window** to **all residues**. That is the whole content.
 **(ii) The upgrade machine exists and is banked: NS1003 §65** (shell closure / gap theorem: `\hat f(i) = 0 ⟹ \hat f(bi) = 0`
 for odd `b`; `a` consecutive vanishing frequencies force period `n/2^{⌊\log_2a⌋}`) `⟨0⟩`. But §65 acts on **power sums**
 `p_j(T) = Σ_{x∈T}x^j = \widehat{1_T}(−j)`, while §28(a) delivers **records** `e_j`. Newton connects them — and the
 connection transports a window **only when it starts at `1`**:
> **Transport lemma `[P]` `⟨any⟩`.** *If `e_j(T) = 0` for `1 ≤ j ≤ e` then `p_j(T) = 0` for `1 ≤ j ≤ e`.* *Proof.*
> Newton: `p_k = Σ_{i=1}^{k−1}(−1)^{i−1}e_ip_{k−i} + (−1)^{k−1}k\,e_k`; with `e_1 = ⋯ = e_e = 0` every term vanishes, by
> induction on `k ≤ e`. **No division occurs, so this is field-free.** ∎ *(For `j_0 > 1` Newton mixes the surviving
> low records back in and no such transport exists — this is the precise failure.)*
 **(iii) The theorem that follows `[P]` `⟨0⟩`.**
> *Let `n = 2^m ≥ 4` and let `N_j` have the half-turn symmetry for `j ∈ [1, e]`. Then `T` is `μ_M`-periodic with
> `M = 2^{⌊\log_2e⌋}`, i.e. **periodic at a period `≥ (e+1)/2`, with defect `0`.***
*Proof.* §28(a) gives `e_j = 0` for `j ≤ e`; the transport lemma gives `p_j = 0` for `j ≤ e`; NS1003 §65 upgrades `e`
consecutive vanishing frequencies to period `n/2^{⌊\log_2e⌋}`, i.e. `μ_{2^{⌊\log_2e⌋}}`-periodicity. ∎
> **So the target is proved for windows anchored at `j = 1`**, with `M ≥ (e+1)/2` against the target's `M ≥ e+1` — the
> factor `2` being §65's floor. **The defect term `M−1−e` is not needed there: the conclusion is exact periodicity.**
 **(iv) What is left, exactly `[C]`.** The window at `j_0 > 1`. And **that is precisely what the filter produces**: by
 A23.1 a degree-`q_{\rm ext}` filter buys a free gap and *shifts the window off `1`*. So the two open ends of this lane
 are one end: **`q_{\rm ext} > 0` ⟺ window shifted ⟺ Newton transport fails ⟺ §65 unavailable.** §224's energy identity
 and A10's `(M,e) = (4,2)` relations all live at general `j`, i.e. in the shifted case — which is why they are hard.
 `[D]` **The route I would take:** not a new machine but a *Newton-with-remainder* — quantify how much of `p_{j_0..}`
 survives when the low records `e_1,…,e_{j_0−1}` are non-zero but of bounded height, and feed that into §65(c). That is
 the only gap between A24.2(iii) and the full target.

**A24.3 (c) The fence, kept `[D]`.** §28's family gives codimension-`1` flats carrying **no split locator at all** — the
*far end* of (Loc), not a family tested against its threshold. **It is not a verified family for (Loc)** and is not
cited as one here. Also carried forward: A24.1's equivalence is `q_{\rm ext} = 0` only; the run bound is `⟨0⟩` (Lucas at
`π`); the transport lemma is `⟨any⟩`; §65 and hence A24.2(iii) are `⟨0⟩`.

**The prize is not proved.**

---

## A25. The shifted window: the shift **is** a change of chart, the chart is NS1003 §29's displacement calculus, and the aperiodic equality cases are one family — *holes paid by the filter, added points paid by the gap*

*Round 14. Header contract per item. Corpus check first, and it changed the entry: the two objects I was about to derive
are **banked** — the expansion of `E_T` around a point of the polygon with the Kummer term is **NS1003 §29(a)–(c)** (the
record calculus), and "fold `=` norm of `X ↦ −X`, the record's square `=` folded record `−2·`quadratic form" is **NS1003
§120**. and the exact squaring identity with its `2`-adic layers is **NS1003 §54** (the Frobenius tower; pointed out by Lane I).
None of the three is cited anywhere in §247–§249 or in A22–A24. Hypothesis `n = 2^m ≥ 4` on every `⟨0⟩` item; `π := 1−ζ`,
`v = v_π`, `v(2) = n/2`. `q = q_{\rm ext}` throughout. A private exact toy (`n ≤ 16`, scratchpad, not banked, no proof
step) was used to look; every statement below that is `[P]` has its argument written out.*

**A25.1 `[P]` `⟨any⟩`/`⟨0⟩` What a gap on a shifted window forces through the fold. fold: → **NS1003 §54(a)** (the exact squaring identity, banked `[P]`+`[T]`; its bilinear remainder is §54(c)'s `R`), §120, NS1002 §28(a), orthocentre §47;
place: not found, swept §32/§47.** *Only the window bookkeeping (i) and the two-transports reading are this entry's; the
identity, the mod-`2`/mod-`4` layers and the Lucas digit count are §54's and are cited, not re-derived. Opened myself:
§54, §29, §65, NS1002 §27–§28; **not opened (unverified, cited on the coordinator's word):** orthocentre §47, note `:1072`,
corpus claim `K.coding.the_descent_lemma_was_trivial`, NS1003 §120 beyond its heading.* From `E_T(z)E_T(−z) = E_{T^2}(z^2)`:
> `e_j(T^2) = e_j(T)^2 + 2Σ_{i<j}(−1)^{i+j}e_i(T)e_{2j−i}(T)` `⟨any⟩`.
Let `e_j(T) = 0` on `W = [j_0, j_0+e)`. A term survives only if `i < j_0` **and** `2j−i ≥ j_0+e`. Hence
 (i) **`e_j(T^2) = 0` exactly for `j_0 ≤ j < (j_0+e)/2`** — non-empty **iff `j_0 < e`**. At the anchor this is the descent's
 `L ↦ ⌊L/2⌋`; **for a genuinely shifted window (`j_0 > e`) the fold transports no exact zero at all.**
 (ii) `⟨0⟩` *(§54(a)(c) specialised to a window)* For every `j ∈ W`: `e_j(T^2) = 2·R_j`, `R_j = Σ_{i<j_0,\,2j−i≥j_0+e}±e_ie_{2j−i}` — **a congruence gap mod `2` of
 the same length at the same position**, with an explicit bilinear remainder *(low records)×(records above the window)*.
 Iterating, `e_j(T^{2^r}) ∈ 2ℤ[ζ]` on `W` for all `r ≥ 1`; at `r = m` this is `\binom kj` even. **This is NS1002 §28(a)'s
 "every class mod `d ∣ n/2` is hit evenly", read through the fold — not new.** What is worth keeping is the dichotomy:
> **two transports, not one.** The *descent* (§27) halves position and length, keeps exactness, and needs pairs. The
> *Frobenius/norm* (§120) keeps position and length, is always available, and loses precision to `mod 2`. **The anchor is
> exactly the regime `j_0 < e` where the two agree.** Off the anchor only Frobenius is left — so the shifted window is a
> *precision* problem, not a *degree* problem.

**A25.2 `[P]` `⟨0⟩` The chart lemma — (iii) lifts, to a stated precision, and the failure is a borrow. fold: → NS1003
§29(a)(c) + Lucas; place: not found.** §29(a) at base point `t` (any rotation gauge): `e_j(T) = Σ_{i≤j}\binom{k−i}{j−i}ζ^{t(j−i)}\tilde e_i`,
`v(\tilde e_i) ≥ W_i ≥ i`. Write `j = 2^s+j'`, `0 ≤ j' < 2^s`, `k' = k \bmod 2^s`, `k_s =` bit `s` of `k`. For
**`i ≤ \min(k', j')`** the subtractions `k−i`, `j−i` do not borrow out of the low `s` digits, so by Lucas
> `\binom{k−i}{j−i} ≡ β_s·\binom{k'−i}{j'−i} \pmod 2`, `β_s := \binom{⌊k/2^s⌋}{⌊j/2^s⌋} \bmod 2` (`= k_s` when `j < 2^{s+1}`).
Therefore, modulo `2` (all that survives since `2\tilde e_i ≡ 0`):
> **`e_j(T) ≡ β_s·\big[Σ_{i≤\min(k',j')}\binom{k'−i}{j'−i}ζ^{t(j'−i)}\tilde e_i\big] + Σ_{i>k'}\binom{k−i}{j−i}ζ^{t(j−i)}\tilde e_i \pmod 2`.**
The bracket is §29(a)'s formula for **the record `e_{j'}` of a `k'`-point configuration in the same chart** — the anchored
object. The second sum is the **borrow**: for `i > k'` the low digits of `k−i` wrap and bit `s` of `k−i` flips. It has
valuation `≥ W_{k'+1}`. So:
> **Answer to the coordinator's QUESTION.** (iii) lifts from parities to records **modulo `π^{W_{k'+1}}`** (at least
> `π^{k'+1}`), in every gauge `t`, and **not further in general**; the obstruction is a borrow in `k−i`, the same carry
> out of the top digit that §249 item 7 found killing §65(ii)'s exact-valuation clause. One carry, seen from `e` and from `p`.
 **When the borrow vanishes `[P]` `⟨0⟩`.** *Invisibility lemma:* for `M ≥ 2` a power of two and any `x`,
 `(1−xz)^M ≡ 1−x^Mz^M \pmod 2` (the middle binomials are even and `1+x^Mz^M ≡ 1−x^Mz^M`); so for `U = ⊔_cx_cμ_M`,
 `E_U = ∏_c(1−x_c^Mz^M) ≡ ∏_c(1−x_cz)^M \pmod 2` — **modulo `2` a `μ_M`-periodic set is its coset representatives with
 multiplicity `M`** (this is the coordinator's (ii), Frobenius, at depth `\log_2M`). In any gauge `t` the displaced
 generating function is then `≡ ∏_c(1+c_{x_c}^MY^M)`, so the displaced records of `U` of order `a` vanish mod `2` unless
 `M ∣ a`, and have `v ≥ M` for `a = M`. Thus `\tilde e_i(T) ≡ \tilde e_i(D) \pmod{π^M}`, which is `0` for `i > \lvert D\rvert`.
 Hence for `T = U ⊎ D`, `\lvert D\rvert = d < M = 2^s`: `k' = d`, the borrow terms are `≡ 0 \pmod{π^M}`, and the
 lift is in fact **exact**:
> `E_T = G(z^M)E_D`, **`e_{cM+j'}(T) = g_c·e_{j'}(D)`** (`0 ≤ j' < M`) — *gate × anchored record*. Lucas is its residue:
> `g_c ≡ \binom{c_U}{c}`, `e_{j'}(D) ≡ \binom d{j'}`. **The record-level gate is `g_c ≠ 0`, of which "bit `s` of `k`" is only
> the parity shadow** (for `c_U` even the parity condition is vacuous and the structure is still there).
 So on this stratum the shifted window of `T` **is** an anchored-chart window of the remainder `D`, of one of two kinds:
 a genuine gap of `E_D` (recurse at a smaller scale — a digit-by-digit recursion on `j_0`), or the **trivial window past
 `\deg E_D`**, `j' ∈ (d, M)`, whose parity shadow is `\binom d{j'} = 0`. *The second kind is the generic one.*

**A25.3 `[C]` `⟨0⟩` The shifted structure theorem, most plausible exact form.**
> **(SST).** *Let `E_T` (`q = 0`) have a maximal interior gap `W = [j_0, j_0+e)`. Then either*
> **(N)** *there is `M = 2^s ≥ e+1` and `T = U ⊎ D` with `U ≠ ∅` `μ_M`-periodic, **`\lvert D\rvert = k \bmod M`**, and `W − cM`
> (`c = ⌊j_0/M⌋`, `g_c ≠ 0`) is a window of `E_D` in the extended sense of A25.2 — so `e ≤ M−1−\lvert D\rvert` with equality
> in the generic kind; or*
> **(A)** *`T` is a **lift of a primitive accident**: `T = π_{M}^{-1}(T_0) ⊎ D`, `\lvert D\rvert < M`, where `T_0` has a single
> vanishing record not explained by (N); then `e ≤ M−1`.*
 **(PA1) `[C]`** *primitive accidents have excess exactly `1`.* Smallest instance, `[P]` by (Match)/Lam–Leung on the six
 pair-products: **a `4`-set with `e_2 = 0` is `\{u,−u,x,y\}` with `xy = u^2`** (if `ab = −cd` then `(a+b)(c+d) = 0`; if
 `ab = −ac` then `b = −c`; either way a pair, then `e_2 = xy−u^2`). An accident is a (Match) involution on `j`-subsets
 **not induced by a symmetry of the points** — this lane's A14 object. NS1002 §27(c)'s "exceptions are the sets whose fold
 has a gap of its own" is stratum (A).
 *With a filter — the exact gap law `[P]` as a lower bound, `[C]` as an equality off stratum (A):*
> **`L(T,q) ≥ \max_{M}\max_{C}\,\big[M − 1 − d − (q − h)\big]`**, over scales `M` and non-empty families `C` of `μ_M`-cosets
> declared "full with holes", `h = Σ_{c∈C}(M−s_c) ≤ q`, `d = k − Σ_{c∈C}s_c`.
 *Proof of `≥`.* `A = Λ_H·A'`, `\deg A' = q−h` generic: `AΛ_T = G(z^M)·(A'Λ_D)` with `\deg(A'Λ_D) = d+q−h`, so each block
 has the interior gap `(d+q−h, M)`. ∎ Hence **`e = M−1−d+h−2q`**: *holes are paid by the filter, one for one; added points are
 paid by the gap; every unit of filter beyond the holes costs **two**.* This **corrects §247 item 6″'s suggested split**
 (`q ≥ \mathrm{def}_M`, `L ≤ M−1`): the right split is **`q ≥ h` and `L ≤ M−1−d`**; `\mathrm{def}_M = h+d` mixes two
 currencies. (A `z^M`-level filter `B(z^M)` adds `bM` to both `L` and `q` and leaves `e` alone.)
 **What would refute (SST):** a `q = 0` gapped set with `e ≥ 2` that is neither (N) nor a lift; or a primitive accident of
 excess `≥ 2` (refutes (PA1) and with it the bound in (A)). `n = 32` is the first size where either could appear.

**A25.4 `[P]`/`[T]` The aperiodic equality cases of ns1010, classified.** Equality `e + \mathrm{def}_M = M−1` in the law of
A25.3 holds **iff `q = h`** at the maximising `(M, C)` — *the filter pays exactly for the holes and for nothing else* — and
`T` is then aperiodic as soon as `h+d > 0`. Symbolically the aperiodic equality locus is
> **(E1)** `T = (U∖H) ⊎ D`, `U ≠ ∅` `μ_M`-periodic, `q = \lvert H\rvert`, window `= (d, M) + cM`: *the chart prediction of (iii)
> verbatim* — `k \bmod M` is `d` (or `M−h`), the window is the trivial anchored window of the remainder, gated by `g_c ≠ 0`;
> **(E2)** *quantifier shadows*: `q > h` at the true scale `M` (so `e = M−1−\mathrm{def}_M−2(q−h)`, strict there), reported
> as equality at a **smaller** `M'` only because `e + \mathrm{def}_{M'}(T) = M'−1` happens to hold. Not structure; an
> artefact of the existential quantifier that §247 item 6″'s `[X]` already warned about.
 `[T]` private, `n = 8`: the `154` are `124` of type (E1) and `30` of type (E2) (all `μ_8∖H` with `q−h ∈ \{1,2\}`). The law
 of A25.3 reproduces the harness's `L(T,q)` on `600/635` pairs at `n = 8` and `24353/24720` at `n = 16`, `t ≤ 6`; **every**
 excess over the formula is exactly `1` and sits on stratum (A) or on a `z^M`-level filter; the deficits are the
 `\deg A = q` *exactly* convention (a periodic `Λ` is spoiled by a forced top coefficient). At `q = 0`, `n = 16`, all `40`
 exceptions with `e ≥ 2` to §27(c)'s deletion form are lifts of `\{u,−u,x,y\}` (`e = 3`) or lifts plus one point (`e = 2`).
 *Non-falsification at toy size; weak evidence; the `[P]` content is the `≥` and the 4-set lemma.*

**A25.5 `[D]` Task 3: organise by `π`-adic valuation, not by degree — and the machine is NS1003 §29, not a new Newton.**
(a) Ordinary Newton is triangular *from the bottom in degree*, and off the anchor its remainder is the low records
`e_i`, `i < j_0`, which are algebraic integers with **no smallness**. In the displacement chart the same low terms are
`\binom{k−i}{j−i}\tilde e_i` with `v ≥ \tfrac n2v_2\binom{k−i}{j−i} + W_i` — §29(c)'s `μ_i` — **small twice over: by the
carry count (Kummer) and by the `2`-adic distance profile.** A gap on `W` says `\min_iμ_i` is attained an even number of
times for each `j ∈ W` (residue field `𝔽_2`), in all `n` gauges: a finite parity calculus, of which §28(b) is rung `0`
and A25.2 is "rung `≤ k'`". (b) The law's variables are precision data: `W_i` is computed from the coset counts of `T` at
every scale, which is exactly what `\mathrm{def}_M`, `h`, `d` are computed from; degree sees none of it. (c) A25.1: off the
anchor the fold keeps position and loses *precision* — the natural induction variable is the precision. **Disagreement
with §249 item 7's route:** "how much of `p_{j_0}, …` survives" feeds §65, which is Galois on **power sums**; the shifted
information is not in the power sums at all (A25.2: it is in `g_c` and `E_D`, a *factorisation*). I would drop the `e → p`
transport off the anchor and prove (SST) by §29(c) + induction on `s`, with (PA1) as the named residue.

**A25.6 Fence.** A25.1(ii), A25.2 are `⟨0⟩` (ramified prime; gone at a split prime, §240.2); the identity in A25.1 and the
`≥` of A25.3 are `⟨any⟩`. (SST), (PA1) and the equality in A25.3 are `[C]`. The toy is `n ≤ 16` and proves nothing.
Nothing here touches (Comb-q), so the law still says nothing about certificates. **(Loc), (Deconv″), (Comb-q), (SST), (Rank-core), (K), (★′) are open. The prize is not proved.**

### A25 addendum (insight round) — the accidents are the **reflections**: (N) is the cyclic half of the dihedral group, (A) the other half

*Opened myself: nothing new; Lane G's G27, Lane C's C22 and Theorem O are taken from the coordinator's summary —
**unverified**. One two-minute private check (`n = 16`, exact), marked `[T]`.*

**1. `[P]` `⟨any⟩` The reflection lemma. fold: not found, swept A14/A20, NS1002 §27–28, NS1003 §29/§54; place: → G27 (Fregier, `P` at
infinity) on the coordinator's word.** Let `σ_c : x ↦ c/x`, `c = u^2`, fixed points `±u`. If `σ_c(T) = T` and `±u ∈ T`
(`k = 2r+2`) then `E_T = (1−cz^2)·Q`, `Q = ∏_{\rm pairs}(1 − s_iz + cz^2)` is `c`-palindromic, so `E_T` is
**`c`-anti-palindromic: `e_{k−j} = −c^{k/2−j}e_j`, hence `e_{k/2}(T) = 0`.** The (Match) involution on `k/2`-subsets is
**`S ↦ σ_c(T∖S)`** (`\prod σ_c(T∖S) = c^{k/2}\prod S/e_k = −\prod S`). With only one or no fixed point in `T` the sign is `+`
and nothing vanishes. *A25.3's 4-set `\{u,−u,x,y\}`, `xy = u^2`, is `r = 1`; it is G's mirror family, and the family is
`r`-parametric: a diameter plus **any number** of chords perpendicular to it.*
 `[X]` **A25.3's sentence "an accident is a (Match) involution not induced by a symmetry of the points" is wrong.** It *is*
 induced by a point symmetry — a **reflection** composed with complementation. Corrected reading: **stratum (N) is the
 rotations (`μ_M ⊂` dihedral group), stratum (A) is the reflections; rotations kill whole residue classes of `j`, a reflection
 kills exactly the middle record.** That is a symbolic reason for (PA1) on this family (anti-palindromy constrains only
 `j = k/2`), not a proof that no other accident exists.
 `[T]` private: at `n = 16`, `q = 0`, every excess-1 exception with `j_0 = k/2` at `k = 4, 6, 8, 12` (`12, 36, 128, 72`
 sets) is of this form; at `k = 10` `140` are and **`80` are not — unresolved**; the exceptions at `j_0 ≠ k/2`
 (`k = 8, 9, 10`) I take to be lifts plus points (A25.3(A)), **not checked individually**.

**2. Answers.** **(a)** `[P]` at `k = 4`: yes, every `e_2`-accident is the mirror family and nothing else (A25.3's proof).
**Altitude configurations do not appear as such**: `[T]` of the `352` altitude `6`-sets at `n = 16`, `256` have **no**
vanishing record and `96` have `e_3 = 0` — `[C]` those `96` being the ones that are also reflection-symmetric. A
non-dihedral Fregier involution `σ_P` does not act on the coefficients of `E_T` (it is not `z ↦ c/z`), so stability under it
forces no record to vanish. **(b)** `[D]` **No — the two conjectures are not one.** In the accident family the chord
multiplicity through `P = ∞` is `r`, **unbounded, and the excess stays `1`**; (Inv′) bounds multiplicity at *non-dihedral*
`P`, which by (a) produce no accident at all. So a fourth concurrent chord is not an excess-2 accident, and
Poonen–Rubinstein-type bounds would not prove (PA1). What (PA1) needs instead: *a set cannot be anti-palindromic for two
different `c`* without being rotation-periodic — two reflections compose to a rotation `x ↦ (c'/c)x`, which lands in
stratum (N). `[C]` **(PA1′): excess `≥ 2` forces a rotation.** That is the dihedral form of (SST) and is where R should
aim at `n = 32`. **(c)** For `e_j = 0`, `j ≥ 3`, the involution is the same one, `S ↦ σ_c(T∖S)`, and it exists **only at
`j = k/2`**; nothing replaces it off the middle, where I know no primitive accident (the `k = 10` residue is the test).

**3. `[D]` On the synthesis.** (1) agreed for this lane: (SST) is a census of *which symmetries*, a count. (2) half agreed:
the common object is the **dihedral group of the conic**, but the lanes sit on different halves — A's residues are the
*dihedral* points (`P = ` centre: rotations; `P = ∞`: reflections), G's (Inv′) is the *non-dihedral* points. Theorem O's
list is then the accident list for **incidence**, not for **records**; records only see the dihedral part. `⟨0⟩` for the
census, `⟨any⟩` for the lemma. **(SST), (PA1), (PA1′) are `[C]`; the prize is not proved.**

---

## A26. The `n = 32` refutation explained: `33 224` of the `34 042` are *a gapped set times a point*, the other `818` are **10 affine orbits**, and every one of those is a **two-scale product** — a filtered gap at conductor `16` whose filter splits one level up the tower

*Round 15. Accepts R13: **`[X]` (PA1), `[X]` (SST), `[X]` (PA1′)** (A25.3, addendum) — refuted at `n = 32`, exactly where A25
said to look. **Opened myself:** R13 whole; R's census output (scratchpad `r13/out32_*.txt`, `34 042` lines, re-read by my own
scripts `a26_*.py`, private, exact at two levels: mod `65537` for the sweep, the `10` representatives by hand-checkable
structure); NS1002 §27, NS1003 §29/§54/§65 (earlier this round). **Not opened (unverified):** O026 §99, note §237, §250,
NS1003 §66. The orchestrator's hint (two-scale product; Klein-group stability confines `e_j` to a `4`-dimensional subspace and
forces no zero) arrived while this was being written and **agrees**; its rank computation is the orchestrator's, unverified
by me. Hypothesis `n = 2^m ≥ 4` on every `⟨0⟩` item. **The prize is not proved.***

**A26.1 `[P]` `⟨any⟩` Two closure operations R's "structured" test does not see. fold: → NS1002 §27(b) for (b); (a) not found,
swept A22–A25, NS1002 §27; place: none.**
 (a) **Point derivation.** `E_{T∪\{x\}} = (1−xz)E_T`, so a gap of length `L` in `E_T` leaves a gap of length `≥ L−1` in
 `E_{T∪\{x\}}`, for **every** `x ∉ T`. *(A degree-one filter costs one unit of gap: the `q = 1` line of the law.)*
 (b) **The multi-scale product.** Let `Q_0` be the pair-free part of `T`, `T_1 = \mathrm{fold}(T∖Q_0) ⊂ μ_{n/2}`, `Q_1` its
 pair-free part, and so on. Then, exactly,
> **`E_T(z) = ∏_{s≥0}E_{Q_s}(z^{2^s})`**, `Q_s ⊂ μ_{n/2^s}` pair-free, hence, with `c_i(S) := (−1)^ie_i(S)` the coefficients of `E_S`, **`c_j(T) = Σ_{Σ2^sj_s = j}∏_sc_{j_s}(Q_s)`**.
 This is §27(b) telescoped with nothing thrown away. **Dichotomy.** A record `e_j(T)` vanishes either because
 **`j` is not representable** as `Σ2^sj_s` with `0 ≤ j_s ≤ \lvert Q_s\rvert` — a condition on the *size profile*
 `(\lvert Q_s\rvert)_s` alone, which is stratum (N) (`T = U ⊎ D`, `d < M`: the profile is `(d, 0, …, 0, c_U, …)`) — or by
 **interference**: `≥ 2` representable terms cancelling. `[C]` via O026 §99 (pair-free sets have no vanishing record):
 *there is no third way* — a single representable term cannot vanish. **R's "structured" `=` "some gap is a
 non-representability gap with profile `(d<M, 0,…,0, ≥1)`"; everything R lists is interference.**

**A26.2 `[T]` exact census, `n = 32`, `q = 0`, R's `34 042` — the genealogy.** Affine maps `t ↦ at+b` preserve vanishing
records (Galois `+` rotation): **`34 042` sets `= 140` affine orbits.** Removing one point at a time while the gap grows:
| class | sets | what it is |
|---|---|---|
| `k = 20`, `e = 3` | `8 960` | **a *structured* set (gap `≥ 4`) times one point** — A26.1(a); `U ⊎ D` with `\lvert D\rvert = M`, outside R's class only by the `d < M` cut |
| `k = 21`, `e = 2` | `21 168` | the previous line times one more point |
| `k = 11`; `k = 19` | `968`; `2 128` | the `k = 10` resp. the two `k = 18`, `e = 3` primitives below, times **any** point |
| **primitive** | **`818`** | **`10` affine orbits**: `k = 9` (`36`), `10` (`40`), `13` (`104+104`), `17` (`34`), `18` (`36`, `72`, `72`), `19` (`152`), `21` (`168`) |
 **Explained outright by a `[P]` lemma: `30 128` (`88.5\%`). Reduced to the `10` orbits: `3 096`. The `10` orbits: `818`.**
 R's witness 3 (`k = 11`, no mirror, no affine symmetry) is *witness 2 times a point*; its lack of symmetry is the point's.

**A26.3 `[P]` `⟨any⟩` The tower-filter lemma — what all ten primitives are. fold: → NS1002 §27(b), A22.1 (its dual: there the
pair-free part is absorbed into the filter; here the *odd pairs* are the filter and the unknown is a set); place: none.**
 If the pair-free part of `T ⊂ μ_{2N}` lies in one coset of `μ_N` (rotate it to `μ_N`), write `T = T' ⊎ ±B`, `T' ⊂ μ_N`,
 `B ⊂ μ_{2N}∖μ_N`. Then
> **`E_T(z) = A_B(z)·E_{T'}(z)`, `A_B = ∏_{b∈B}(1−b^2z^2)`**, the `b^2` running over **non-squares** of `μ_N`:
> **a `q = 0` gap at conductor `2N` is a filtered gap at conductor `N` with `q_{\rm ext} = 2\lvert B\rvert`, the filter
> being even and split over `μ_{2N}∖μ_N`.**
 `[T]` **All ten primitive orbits have this shape** (equivalently: all are stable under `x ↦ ±x^{N+1}`), with
 `(k', q_{\rm ext}, L) =` `(5,4,2)`, `(8,2,3)`, `(9,4,2)`, `(9,4,2)`, `(9,8,2)`, `(10,8,2)`, `(8,10,3)`, `(8,10,3)`, `(9,10,2)`, `(9,12,2)`.
 **Nine of the ten have excess `L − q_{\rm ext} ≤ −2` — they sit in §247 item 6's free zone (`e ≤ 0`, "free for every set").**
 The tenth, `k = 10` (`T' = \{0,1,4,7,8,9,10,13\}`, `B = \{ζ\}`), has excess `+1` and is a composite: `e_5 = 0` by the
 reflection lemma (A25 addendum; both fixed points `ζ^{1}, ζ^{17}` are in `T`), `e_4 = 0` is one free-zone zero (`L = 1 ≤ q = 2`),
 `e_6 = 0` is its mirror image. Its `e_4`, written out `[P]`: with `u = ζ^2`, pairs `= (Z;u)_3`, `D =` a GP of ratio `u^3`,
 `e_4 = u^2 + u(1{+}u{+}u^2) + u^3(1{+}u{+}u^2)(1{+}u^6)(1{+}u^3{+}u^6)`, and as cyclotomic units this is
 `u^2(1+u^4) = −(1−u^2)(1−u^6)`, i.e. **`1 + u^8 = 0`**: a three-term interference of Gaussian binomials.
 > **So the refutation of (PA1)/(SST) is not a new phenomenon: it is the `q_{\rm ext} > 0` problem of §247 seen from one
 > level up.** The minimal-filter lemma gives a filter of degree `q` for a window of length `q` for *every* `T'`; the
 > accident is that this filter is `∏(1−b^2z^2)`. **"`q = 0`" is not a closed condition under the tower: `q = 0` at `2N`
 > contains `q > 0` at `N`.** That is why `n = 16` saw nothing (its level-`8` sets are too small) and `n = 32` did.
 `[D]` *Why `Q` sits in one coset.* If `Q` meets both cosets, `σ_{N+1}` (`ζ ↦ −ζ`) sends `T` to a **different** set with the
 same zeros, and sum and difference give two filtered conditions on the same window instead of one. Dually: with `Q` in one
 coset `E_T ∈ ℤ[ζ_N][z]`, so a zero costs `N/2` integer equations instead of `N`.

**A26.4 The orchestrator's three tests.** **(i)** Yes — the factorisation exists and is A26.1(b)/A26.3, over `ℚ(ζ_{16})`;
no factor "carries the zeros": every zero of the `10` orbits is interference between the two scales
`e_j(T) = Σ_i(−1)^ie_i(B^2)e_{j−2i}(T')`. **(ii)** `[P]` `⟨0⟩` *Twisted Galois stability forces nothing beyond rotations.* If
`x ↦ cx^a` stabilises `T` then `σ_a(e_j) = c^{-j}e_j`; iterating over the order `r` of `a`, the only consistency condition is
`ρ^j = 1` with `ρ = c^{1+a+⋯+a^{r−1}}`, and `ρ` **is a rotation stabilising `T`** — so a forced zero `⟺ T` is `⟨ρ⟩`-periodic,
stratum (N). For `ρ = 1` the relation only confines `e_j` to an eigenspace (the orchestrator's rank-`4` finding). The
reflection `a = −1` is different in kind because inversion is conjugation **and** links `e_j` to `e_{k−j}` through `e_k`. So
(ii) unifies *rotation* with *confinement*, not with reflection; and confinement is what makes accidents cheap (A26.3 `[D]`).
**(iii)** `E_TE_{T^c} = 1−z^n` gives `e_j(T^c) = ±h_j(T)` for `j < n`. For an **anchored** window `[1,e]` this is symmetric
(`e_j = 0 ⟺ h_j = 0` on `[1,e]`); for an interior window it exchanges a gap of `e`'s for a gap of `h`'s, which is a
different condition — consistent with the census (`968` at `k = 11` against `21 336` at `k = 21`). **The census does not
reduce to `k ≤ 16` by complementation.** The visible `k ↔ k+8` pattern (`9/17`, `10/18`, `11/19`, `13/21`) is *not*
complementation; `[C]` it is multiplication by a `μ_8`-worth of pairs in the filter (`q_{\rm ext}: 4 → 8,10,12`), not checked.

**A26.5 Parametric form, general `n = 2^m` `[C]` `⟨0⟩`.** *(TF)* Every `q = 0` gapped `T ⊂ μ_n` is obtained from the pair
(non-representability gaps, A26.1(b)) `+` (interference gaps of tower-filter form at some level `N = n/2^s`, A26.3) by point
derivation (A26.1(a)), lifting, and rotation/Galois. Accidents persist upward (`μ_{32} ⊂ μ_{64}`: the same complex numbers),
so the list grows with `m`; **(TF) says nothing about how many interference gaps there are — that is (TOE)/(Deconv″) at
`e ≤ 0` with a *split* filter, and is open.** What would refute (TF): a primitive at `n = 64` whose pair-free part meets
both cosets of `μ_{32}` with `e ≥ 2`. *Relation to the corpus:* NS1003 §65 (shell closure) is Galois on power sums and is the
rotation half of A26.4(ii); it does not see interference. NS1002 §27(d)'s (TOE) is the statement that interference never
happens **for pair-free `S` and `q < \lvert S\rvert`** — every primitive here has `q_{\rm ext} ≥ 2` and a `T'` **with** pairs
(or `q ≥ \lvert T'\rvert`, the `k = 9` orbit: `q = 4`, `k' = 5`, (TOE)'s excluded range), so **(TOE) is not contradicted**.

**A26.6 Corrections to A25 required by R13 (each replaces the A25 wording; A25 text is left in place).**
 1. `[X]` A25.3's display. The law is **`L(T,q) ≥ \max\big(q^{\ast},\ \max_{M,C}[M−1−d−(q−h)],\ bM + L(T, q−bM)\big)`**, where
 `q^{\ast}` is the free gap of the minimal-filter lemma (§246.2a; equal to `q` under the harness's interiority unless the
 forced top coefficient spoils it) and the third branch is the `z^M`-level filter. Hypotheses of the middle branch:
 `C ≠ ∅`, `d+q−h ≤ M−2`, `A'(0) = 1`, `\deg A' = q−h` exactly, block index `c < \lvert C\rvert`. `⟨any⟩`. R: `601/635` at `n = 8`
 with all three branches, `0` violations of the `≥`. The **equality is `[C]`** and A26.2 shows its failure set is interference.
 2. `[X]` (A)'s bound `e ≤ M−1`. A run of `e_0` vanishing `g`'s lifts to a gap **`(e_0+1)M − 1 − d`**.
 3. Maximality of the window `(d,M)+cM` needs **`g_c ≠ 0` and `g_{c+1} ≠ 0`**, and `c ≤ c_U−1`.
 4. **A25.2 splits.** (α) chart lemma and invisibility lemma: `⟨0⟩`; precision `π^{\min(n/2,\,W_{k'+1})}`; write `j = c2^s+j'`;
 the "`k'`-point configuration" is an analogy unless `T = U ⊎ D`; `g_c ≡ \binom{c_U}{c} \pmod π`. (β) the factorisation
 `e_{cM+j'}(T) = g_ce_{j'}(D)`: **`⟨any⟩`, one line, independent of (α)** — it does not follow from a congruence and does not need one.
 5. `[X]` "the shifted information is not in the power sums at all". **False:** `p_j(T) = p_j(D)` for `M ∤ j`, `⟨any⟩` — the
 factorisation is additive in the power sums. What fails off the anchor is the transport of a *window* (§249.5).
 6. **A25.4's caveats, which were only in my report:** at `n = 8` I traced `3` of the `15` surpluses by hand (`xy = ±u^2`,
 `s^2 = −2`, the filter `1+z^2+z^4`), the other `12` were read off a list; the `124/30` split was computed by script, not
 traced; **the `8632` aperiodic equality cases at `n = 16` are unclassified**; "every surplus is `1`" is `[T]` at `n ≤ 16`,
 `t ≤ 6`, and A26.2 shows what that was worth. R certified the `40` at `n = 16` exhaustively. "Equality iff `q = h`" needs
 "and `C` is the majority family", and its `⟹` is arithmetic inside a `[C]` formula.
 7. §247 item 6′'s "§27(c) verbatim under `L ↦ e`" is false when `\deg H > 0`; on stratum (N) the identity is
 `e + \mathrm{def}_M + 2(q_{\rm ext}−h) = M−1` (R13 finding 3b) — for the orchestrator to mark.

**A26.7 Fence.** A26.1, A26.3 (the lemma) are `⟨any⟩` `[P]`; A26.4(ii) is `⟨0⟩` `[P]`; the dichotomy's "no third way" rests on
O026 §99 `[C]`; A26.2 and the table in A26.3 are `[T]` at **one** conductor from R's census, which I did not regenerate;
(TF) is `[C]`; "why one coset" is `[D]`. Nothing here bounds the *number* of interference gaps, which is what a census
needs. **(Loc), (Deconv″), (Comb-q), the shifted window, (TF), (Rank-core), (K), (★′) are open; the prize is not proved.**

---

## A27. Carry the hole: a filter in `z^M` is **transparent** to every fold below the horizon, so the descent is restored — and what it shows is that the hole does *not* anchor the window; on a mirror line its conditions are redundant, and the ten twists of `ns1011` are exactly that

*Round 16. **Opened myself:** the image note `THE_IMAGE_AND_THE_INDUCTION_20260920.md` §2, §8, §10, §12, §13.1–13.3 (top), §16, §19,
§21; the chain note §0, §2 (T1–T3), §4; `experiments/ns1011_squeezed_window.py` (header, `run`, `exact_line`, `T2`). **Not
opened (unverified):** image note §11, §14, §15, §17, §18; the chain note's §1 M-steps (M1–M4 used as cited); O026 §99;
Lane G's geometric count. Private exact-enough toys (scratchpad `a27_t2.py`, `a27_mirror.py`: the T2 line at `(16,8,3)` over
`ℂ` to `10^{-9}`, all `\binom{16}{5}` sets; not banked, no proof step). Conventions: chain note §0; `Λ_T = ∏_{x∈T}(1−xz)`;
`Λ^*` its reversal `= E_{T^{-1}}`; odd characteristic wherever a fold is used. **The prize is not proved.***

**A27.0 What I checked in the image note, and one inaccuracy. `[P]` re-derived:** §10.3 (the degree bound
`(u+d−1)/2 < ⌊D/2⌋` in both parities of `D`; the coprimality lemma), §16.2 (cross-multiplication, evenness of the quotient, the
folded window), Theorem A of the chain note, Theorem L's proof. **All correct.** *One sentence is inaccurate:* §21.3 says of
Theorem A *"the hole forces `L_{j−M} = 0`, the window becomes anchored"*. In Theorem A's proof the anchoring comes from the
block `t < j < N` alone (it gives `e_k(T^{-1}) = 0`, `0 < k < M`, whence periodicity); the `s` hole conditions
`L_{j−M} = 0`, `t−s ≤ j < t`, are then **implied** ("the remaining conditions hold automatically" — the proof's own words).
**In Theorem A the hole does no work; what anchors is "two terms and no monomial shift".** This matters for everything below.

**A27.1 `[P]` `⟨any⟩`, odd characteristic — the transparent-filter descent (Task 2). fold: → image §10.3 / §16.2 (same proof, one
hypothesis removed); place: none.**
> **Theorem.** *Let `T = Q_0 ⊎ π^{-1}(T_1)`, `u = \lvert Q_0\rvert`, and let `B(z) = B_1(z^2)` be **any** power series in `z^2`. If
> `E_T(z)B(z) ≡ Ξ(z) \pmod{z^D}` with `\deg Ξ = d` and **`u + d < D`**, then `Ξ = E_{Q_0}(z)\,C(z^2)` exactly and
> `E_{T_1}(w)B_1(w) ≡ C(w) \pmod{w^{⌈D/2⌉}}`, `\deg C = (d−u)/2`.*
*Proof.* §10.3's proof uses of `F = E_{T_1}` only that the even and odd parts of the product are `A_0F` and `A_1F`. Put
`F := E_{T_1}B_1`. ∎ *Compare §16.2:* a denominator `Q` costs `\deg Q` in the hypothesis (`u + d_+ + d_− < D`) **unless it is even**, in
which case it costs nothing. Iterating `σ = \log_2M` times for `B = A(z^M)/A'(z^M)`:
> **Corollary (descent to the horizon).** *If (U) `q_j + d_j < D_j` holds at the octaves `j < σ`
> (`d_{j+1} = (d_j−q_j)/2`, `D_{j+1} = ⌈D_j/2⌉`), then `Ξ = K(z)\,C_σ(z^M)`, `K = ∏_{j<σ}E_{Q_j}(z^{2^j})` the defect polynomial,
> and at the horizon `E_{T_σ}(w)\,A(w)/A'(w) ≡ C_σ(w) \pmod{w^{⌈D/M⌉}}`.*
**So periodicity of the filter restores the descent completely below the horizon — the filter is a scalar there, exactly as the
coordinator guessed — and the filter lands with its full degree only on the `n'`-gon**, where the minimal-filter lemma applies
and the problem is the horizon's own census. The overfull alternative is unchanged: `q_j ≥ D_j − d_j` at some `j < σ`.

**A27.2 `[P]` `⟨any⟩` Task 1 — monomial-times-hole carrier, envelope of any length `δ+1` (three-term is `δ = 2`).** Line
`S_γ = z^{e_0}Λ_D(z)E_γ(z^M)`, `\lvert D\rvert = s ≥ 1`, `e_0 + s ≤ M−1`, `E_γ = U + γW`, `\deg_wE_γ = δ ≤ k'−1`; rung `a = M+s`;
`T := T' + D`, `\lvert T\rvert = τ = N−M`. Reversing (`k = τ + δM − j`), the certificate conditions are
> **`Λ^*_T(z)\,E^*_γ(z^M) ≡ Ξ(z) \pmod{z^D}`, `D = δM + s + e_0 + 1`, `\deg Ξ ≤ (δ−1)M + e_0`** — a window of length `a`, filtered by a
> filter **in `z^M`**. Row form (`δ = 2`, `e_0 = 0`, `E^* ∝ \bar A = 1+αw+βw^2`): `R_r ≡ ℓ_r/\bar A \pmod{w^3}` for `1 ≤ r ≤ s`,
> `\pmod{w^2}` for `s < r < M`, `R_0 ≡ (1+ξw)/\bar A \pmod{w^3}`: **every row is a scalar multiple of `1/\bar A` to the order the
> window sees; the `s` hole conditions extend `s` rows by one order.** Nothing is anchored: the first `(δ−1)M + e_0` reversed
> records are free.
 By A27.1:
> **Theorem A″.** *Either (i) (U) holds below the horizon, and then `T = (κM \text{ arbitrary points}) ⊎ π^{-1}(Y)` with
> `G_Y^*(w)E^*_γ(w) ≡ C_σ(w) \pmod{w^{δ+1}}`, `\deg C_σ ≤ δ−1−κ` — **a horizon certificate of layer `1+κ` (`≥ 1+κ` vanishing
> coefficients) with `κM` slack points**, `κ = 0` being layer one; or (ii) some octave `j < σ` is overfull, and then*
> **`2^jq_j ≥ a + 1 + m_j`, `m_j = Σ_{i<j}2^iq_i`, hence `\deg K ≥ a + 1 + 2m_j`.**
 *Proof of the threshold:* `D − d ≥ δM+s+e_0+1 − (δ−1)M − e_0 = M+s+1`, and `2^j(D_j − d_j) ≥ D − d + m_j`. ∎
 **What the hole does, exactly.** (α) It raises the overfull threshold from `M+1` to `M+s+1` — by `s`, no more. (β) In layer one
 it pins `Y ∋ π(D)` (Theorem A, T2): a factor `≈ k'/n'` in the count. (γ) It does **not** anchor any row: for `δ ≥ 2` (or
 `e_0 > 0`) no condition touches `ℓ_1, …, ℓ_{(δ−1)M+e_0}`. **The obstruction, exactly:** A27.3 — a line on which the hole
 conditions are *implied by a symmetry* and a family of `C_1` overfull certificates exists.
 *Consistency with 8.6:* "a twist has `\deg K ≥ M`" sharpens to: `\deg K ∈ M\{0,1,…\}` with `K` **unconstrained slack** under (U),
 and `\deg K ≥ a+1` with all the content otherwise.

**A27.3 `[P]` `⟨any⟩` The mirror theorem — the obstruction, and Task 3. fold: → chain note T2 "mirror lines (§66)" (not opened),
A25 addendum's reflection lemma (same sign mechanism, now for a product); place: Lane G (not opened).**
> **Lemma.** *Let `E` be `κ`-self-reciprocal of degree `δ` (`w^δκ^{δ/2}E(1/κw) = ηE`), `c^M = κ`, and `T` stable under `x ↦ c/x`
> with no fixed point. Then `Φ := Λ_T(z)E(z^M)` satisfies `Φ_{\deg Φ − j} = ε\,c^{(\deg Φ)/2 − j}Φ_j`, `ε = η·(c^{M/2}/κ^{1/2})^δ`.
> If the window is centred on `\deg Φ/2` — i.e. **`s = M−1` and `δ = k'−1`** — its `2M−1` conditions are `M−1` mirror pairs and a
> middle one, and **the middle one is free iff `ε = −1`.*** For general `s` the mirror images of the `s` hole conditions are
> conditions already imposed: **a mirror-symmetric `T` on a mirror line pays `M−1` (or `M`) conditions instead of `M+s`. The saving
> is exactly the hole.**
 **Task 3, identified `[P]` `+` `[T]`.** `ns1011`'s T2 line is `S_γ = (1−z)E_γ(z^2)`, `E_γ = (1+γ) + ζw + ζ^2w^2 + (1+γ)ζ^3w^3` —
 **`ζ^2`-self-reciprocal for every `γ`**, `η = +1`, `δ = 3 = k'−1`, `s = 1 = M−1`. With `c = −ζ = ζ^9` (the hole `0 ↔ 9`): `ε = −1`, the
 middle condition `Φ_6` is free, `Φ_5 = 0 ⟺ Φ_7 = 0`, and **one linear equation fixes `γ`** (real, since everything is
 reciprocal). With `c = +ζ`: `ε = +1`, two conditions, no solution — *which is why the mirror of the hole is `9` and not `1`.*
 `[T]` **all ten twist certificates contain the exponent `9` and are `T' = \{9\} ⊎` two mirror pairs `\{t, 9−t\}`**; conversely all
 `\binom{7}{2} = 21` mirror-symmetric `T ∋ \{0,9\}` are certificates, and they split
> **`21 = 6 + 3 + 2 + 10`**: `6 = \binom{n'−2}{k'−3}` contain the pair `\{1,8\}` (antipodes of `\{0,9\}`) — one `γ`, the layer-two
> family `π^{-1}\{1,ζ^2\}` `+` two slack points (`78` certificates); `3 = \binom{n'/2−1}{k'/2−1}` are `\{0,9\} ⊎` two whole cliques —
> layer two with a mirror-symmetric label pair (`12` certificates each); `2` coincide in `γ` with another certificate
> (`γ = −2\cos\frac{3π}{8}`, `2\cos\frac{π}{8}`); **`10` are the twists.**
> **Closed form:** `\#\text{twists} = \binom{n'−2}{k'−2} − \binom{n'/2−1}{k'/2−1} − κ(n',k')`, `κ` the number of `γ`-coincidences
> (`κ(8,4) = 2`, `[T]`, not explained). The mirror family as a whole has **exactly `C_1 = \binom{n'−1}{k'−2}` members.**
 *Why `K` and why the envelope:* `K = Λ_T` itself (`M = 2`, `σ = 1`, `q_0 = 6 ≥ D−d = 4`: overfull at octave `0`, Theorem A″(ii)); its
 relation to the envelope is **a shared reflection**, `c^M = κ`. *Why unchanged by the lift* `[P]` for `⊇`, `[T]` for `=`: the lifted
 line is `z^{M−2}(1−z)E_γ(z^M)` and `Φ_{\rm lift}(z) = Φ(z^{M/2})`, so lifts of certificates are certificates (profile `(1,5,0,…)` `=`
 hole tail `+` the pair-free six-set one octave below the horizon); a non-lifted mirror `T` at `M ≥ 4` would need `M−1 ≥ 3`
 conditions on one `γ`.
 *Prize-size reading `[D]`:* for a mirror line lifted to the horizon the twist term is `≈ \binom{n'−2}{k'−2} ≈ \tfrac12C_1` — inside
 Theorem L's room of `11.24\,C_1`. It is one family on one kind of line; **it is not a bound on `X_{σ−1}`.**

**A27.4 `[D]` Can the hole carry the induction? My answer: not as an anchor.** (1) Where the programme has a proof (Theorem A)
the hole is idle. (2) For a genuine envelope the window is *never* anchored (A27.2(γ)); the hole buys `+s` on a threshold and
a pinned label, a polynomial factor, not the `68` bits of §21.3. (3) On mirror lines the hole conditions are symmetric images
of others. **What does carry across octaves is A27.1:** the envelope is invisible below the horizon, so the *entire* sub-horizon
problem of a comb line is the filter-free one (§10–§13, (GDL)), with `D − d ≥ a+1`; and the horizon problem is a Padé census on
the `n'`-gon with layers `1+κ`. **So for comb lines the missing count is the overfull count of §11/§13 at window length `a+1`,
plus a symmetry census (rotations `=` layer one, reflections `=` A27.3) — the same two halves of the dihedral group as A25's
addendum.** Where I would look next: is every overfull certificate of a comb line stable under a reflection shared with its
envelope? `[C]`; refuted by one twist on a non-reciprocal envelope (the random-envelope rows of §21.1 show none, `[T]`, few lines).

**A27.5 Fence.** A27.1–A27.3's lemma are `[P]` `⟨any⟩` in odd characteristic; nothing here uses M1–M4, so nothing is `⟨0⟩` except
"`γ` real". The `21 = 6+3+2+10` split, "all ten contain `9`", and `κ(8,4) = 2` are `[T]` at **one** line and one size, over `ℂ` in
floating point (`10^{-9}`), not over the harness's prime; the count `26` and the ten twist sets agree with the harness. (U) is a
hypothesis on the set; **no count of overfull certificates is proved**, and A27.4's question is `[C]`. **(Loc), (Deconv″),
(Comb-q), (TF), (GDL)'s count, the twist term, (Rank-core), (K), (★′) are open; the prize is not proved.**

---

## Round 5 (2026-09-27) — A28–A33: (H) is a statement *about* the matching, not a consequence of it; the bulk response is a product, and products of chords are as rigid as sums of roots of unity

*Insight-and-direction round (brief of 2026-09-27 and its addendum Q4). Symbolic only; nothing was computed or enumerated; one toy
hand check is written out. **Notation of the image note §80–§86 and the core note §15, not of A0**: `n = 2^m`, `ζ = ζ_n`,
`ϑ = ζ_{2n}` (`ϑ^2 = ζ`), level `M = 2^k ≥ 2`, `δ = n/M`, `ω = ζ^δ`, horizon `μ_{n/M}`, folded point `x` (a half-point of the
horizon), deep holes `u_t = uω^t = ϑ^{d+2δt}` (`d` odd, `u^M = x`, `t ∈ ℤ/M`), `S` the hole-completed set, `P_S` its locator,
`R_q`, `L_q` the bulk and ends responses of phase `q`, `L_S = Σ_qL_qz^q`, `F_h = ℚ(ζ_{2n/M})`, `K_0 = ℚ(ζ)`, `h := M/2`,
`G_M ∋ k ↦ (σ_k, τ_k)`. A polygon (multi)set is written as its multiplicity function `f : ℤ/n → ℤ` (`f(a)` = multiplicity of `ζ^a`;
negative values allowed: a signed multiset), `\hat f(k) = Σ_af(a)ζ^{−ka}`, `P_f = ∏_a(z − ζ^a)^{f(a)}`. Read this round: the brief,
the README, A7, A14, A17, A19.3, A26.4; image note §80, §84–§86; core note §0–§2, §15; in the Lane G file only G3 (statement and
proof), G9, and G28 item 4 — attributions to Lane G below rest on those passages and on no more.*

**The prize is not proved.** Open after this round: step 0, E4 (now also in the form (Ends), A31), (H), the sub-period collision
lemma, (O3)/(K).

## A28. Q1 — attribution of image note §79–§87 and of the two findings, from this lane's side `[D]`

| item | already in this lane / in what I read of the corpus | what is new in the image note |
|---|---|---|
| §79 Cayley chart | nothing in Lane A | not attributed by me |
| §80 moment polynomial, `(z^M − x) \mid P_S + γL_S` | the mirror of a locator (self-inversive) is A7.1/A7.6; "records in blocks" is A7.1's separable records; the remainder form is image note §66 (by §80's own citation; not re-read) | the ends written as `ζ^jE ∓ ωE^*` with `E` the moment locator (A31 uses this) |
| §81 bands | nothing in Lane A | not attributed by me |
| §82 Cotes, `γ^M` | A7.4 is the same norm over `μ_M` (curve form, rank two); the distribution relation is classical | the formula for `γ^M` on every stratum |
| §83 accidents | A17.2–A17.3: an accident is "a non-zero element of `𝔓`", the alias term of (Match)`_r`; the norm gate | "in the prime and its mirror", the seven-prime census |
| §84 mirror, phase law | **G28 item 4** (Lane G): "all bad `γ` of the line are real up to one phase; the pencil is defined over the real form of the mirror" — the phase law on the lines G28 treats; A7.6/A4.6 (mirror) | the statement at every rung `≤ M` with the read-phase involution; "rung `a` is `a−1` real equations" |
| §85 complete periodic family ⟹ carrier line | **G3** (Lane G): same two lemmas in the same order (quadric minors vanishing on a quadric-dense family of split locators, then the rank-one lemma O026 §124(a)); G3's own header says the corpus already had "all certificates of a class present ⟹ rank one" (O026 §124(c), §147) | only the size of the family: an `(m'+2)`-subset suffices for `D = 2`. **My reading: §85.1 is O026 §124/§147 with a smaller class, i.e. the qualitative ancestor of G3, not a new theorem; G3 is strictly stronger in hypothesis (a count).** Lane G to confirm |
| §86 group, transport, grading, (H) | **G9** (Lane G): the same group `\{g ≡ 1 \bmod n'\}` acting, and `γ` in the field of the line for clique-union certificates — that is (H) on the free stratum; A19.3(a): relation sets are Galois-stable (`Λ(gb) = Λ(b)`); A26.4(ii): a Galois twist stabilising a set forces only a rotation; scout table "fold is the norm of the Kummer step" (N3 §120) | deck `=` Galois on the deep holes; the transport `\mathrm{Cert}(x,j) → \mathrm{Cert}(x,kj)`; twist-stable `⟺ j ≡ 0 (M/2)`; (H) beyond the free stratum |
| §87 signs | G28 item 4's "product of sines over the sine of the sum" is the same half-angle formula | the three parities |
| finding 1 (barrier) | A17.4 (the relation module over `𝔽_r` has corank `1` at `r ≡ 1 \bmod n`: (Match) is vacuous there), A9.5, Lane C's C3.7 ((Rank₂) has no characteristic-free proof) — same phenomenon, predicted in kind | the census itself, and that it hits E4 |
| finding 2 (twist separates) | not banked; explained in A29.6 | new |

## A29. (H): what is proved, what it is equivalent to, and why (Match) does not give it

*Header contract. `[P]` `⟨0⟩` throughout (Galois action and complex conjugation). fold: → core note §15 E3/E4, image note §84.3,
§86.2–§86.5; place: → the archimedean input is only the phase law (§84.3); swept A7, A14, A17, A19 — (H) not found there.*

**A29.1 Equivariance (restated)** `[P]` `⟨0⟩`. Every row of the certificate at any rung is a pair `(R_ρ, L_ρ) ∈ ℤ[ζ]^2`, polynomial
with integer coefficients in the points of `S`, `x`, `ζ^j`. For `k ∈ G_M`: `σ_kx = x`, and `σ_kζ^j = ζ^j` iff `j ≡ 0 \pmod{h}`. On such a
line `σ_k(R_ρ(S), L_ρ(S)) = (R_ρ(τ_kS), L_ρ(τ_kS))`, so `(S, γ)` a certificate ⟹ `(τ_kS, σ_kγ)` a certificate (image note §86.2).
(H) `⟺` `γ(τ_kS) = γ(S)` on every certificate.

**A29.2 (H) up to a sign is one resultant** `[P]` `⟨0⟩`. *On a twist-stable line let `(S,γ)` be a certificate over `ℤ[ζ]` on which the
phase law `γ = θ\barγ`, `θ = x^{m'}ζ^{−j}`, holds (§84.3). Then for every `σ ∈ \mathrm{Gal}(K_0/F_h)`:*
 (a) `σγ/γ ∈ ℝ`, and `N_{K_0/F_h}(σγ/γ) = 1`;
 (b) *the following are equivalent:* `σγ = ±γ` for all `σ`; `\lvertγ\rvert^2 ∈ F_h`; `\mathrm{Res}(L_S, z^M − x) ∈ F_h`; `γ ∈ F_h ∪ ζ^{M/4}F_h`.
*Proof.* (a) `θ ∈ F_h` (twist-stable), complex conjugation is central in the abelian group `\mathrm{Gal}(K_0/ℚ)`, so
`σγ = θ\,\overline{σγ}` and `σγ/γ = \overline{σγ}/\barγ = \overline{(σγ/γ)}`. For a generator `σ` of the cyclic group of order `h`,
`γ = σ^hγ = N(σγ/γ)γ`. (b) `γ^2 = θ\lvertγ\rvert^2`, so `\lvertγ\rvert^2 ∈ F_h ⟺ γ^2 ∈ F_h ⟺ σγ = ±γ`. Multiplying the `M` equations
`P_S(u_t) = −γL_S(u_t)`: `∏_s(s^M − x) = γ^M\mathrm{Res}` with `∏_s(s^M − x) ∈ F_h^×` (horizon points, `x` off the horizon); so
`\mathrm{Res} ∈ F_h ⟺ γ^M ∈ F_h ⟺ (σγ/γ)^M = 1`, and a real `M`-th root of unity is `±1`. If `σγ = ε(σ)γ` with `ε` a non-trivial
character, `ε` is the quadratic character of the cyclic group, which is the character of `ζ^{M/4}` (`σ_{1+2n/M}ζ^{M/4} = −ζ^{M/4}`),
so `γ/ζ^{M/4} ∈ F_h`. ∎
*So the content of (H) is **one real number per certificate**: `\lvertγ(τS)\rvert = \lvertγ(S)\rvert`, plus a sign.* The sign was not
excluded: `γ = ζ^{M/4}g`, `g ∈ F_h`, is compatible with the phase law (`g/\bar g = θζ^{−M/2}` is solvable in `F_h` by Hilbert 90).
**No proof of either half was found.**

**A29.3 E4 implies (H) on every stratum, sub-period included** `[P]` given E4 `⟨0⟩`. Free and pinned: image note §86.5. Sub-period:
`P = G(z^{h})K(z)`, `G = G^e(y) + z^{h}G^o(y)` with the roots of `G` in `μ_{2n/M} ⊂ F_h`; with `K = Σ_lK_lz^l`, for `q < h`
> `Q_q = K_qG^e + K_{q+h}\,yG^o`, `Q_{q+h} = K_qG^o + K_{q+h}G^e`.
Let `v(Q) = (Q(x), ℓ'(Q))`; on a twist-stable line `v_e = v(G^e)`, `v_o = v(G^o)`, `v_{yo} = v(yG^o)` lie in `F_h^2`, and
`(G^e(x), G^o(x)) ≠ 0` because `G(±\sqrt x) ≠ 0`. (i) **Unconditional** `[P]`: if some `q < h` has `K_q ≠ 0 = K_{q+h}` (in particular
whenever `\deg K < h`), rows `q`, `q+h` give `v_e ∥ v_o ∥ (−γ,1)`, hence `γ ∈ F_h`. (ii) In general the rows give only
`φ(v_e)^2 = φ(v_o)φ(v_{yo})`, `φ(v) = v_1 + γv_2`, a quadratic equation for `γ` over `F_h`; E4 in its full form ("the three vectors
are collinear, the base carries the degeneracy", core note §15, `[T]`) makes it degenerate and gives `γ ∈ F_h`. Without that clause
the algebra allows `γ` in the quadratic extension `F_h(ζ^{M/4})` — the same residue as A29.2(b). **So (H) is strictly weaker than
E4-full, and (H) modulo sign is weaker than E4's set statement.**

**A29.4 (H) is the bigraded refinement of the matching** `[P]` `⟨0⟩`. Write `R_ρ = Σ_{r∈ℤ/h}R_ρ^{(r)}`, `L_ρ = Σ_rL_ρ^{(r)}` (Kummer
grades, §86.4) and `m_{ρρ'}^{(r,r')} := R_ρ^{(r)}L_{ρ'}^{(r')} − R_{ρ'}^{(r')}L_ρ^{(r)}` (grade `r+r'`). On a twist-stable line:
> **`S` is a certificate `⟺` for all `ρ,ρ'` and every `g`: `Σ_{r+r'=g}m_{ρρ'}^{(r,r')} = 0`;**
> **`S` is a certificate with `γ ∈ F_h` `⟺` for all `ρ,ρ',r,r'`: `m_{ρρ'}^{(r,r')} = 0`.**
*Proof.* First line: the minors `R_ρL_{ρ'} − R_{ρ'}L_ρ` vanish iff their graded parts do (direct sum). Second, (⟹): multiplication
by `γ ∈ F_h` preserves grades, so `R_ρ^{(r)} = −γL_ρ^{(r)}` for every `(ρ,r)`. (⟸): pick `L_{ρ_0}^{(r_0)} ≠ 0`, put
`γ := −R_{ρ_0}^{(r_0)}/L_{ρ_0}^{(r_0)}`, a quotient of two elements of `ζ^{r_0}F_h`, hence in `F_h`; the vanishing minors give
`R_ρ^{(r)} = −γL_ρ^{(r)}` for all `(ρ,r)`; sum over `r`. ∎
In the language of A14: each minor is a vanishing sum of roots of unity, (Match) supplies a fixed-point-free involution of its
monomials, matched exponents differ by `0` or `n/2`, both `≡ 0 \pmod h`, so **every matching preserves the total grade `r+r'`
automatically — the Kummer grading is a coarsening of the matching and adds no equation to a vanishing sum** `[P]`.
**(H) says the matching can be chosen to preserve the pair `(r,r')`**, i.e. that no cancellation occurs between a monomial of
`R^{(r)}L^{(r')}` and one of `R^{(r+c)}L^{(r'−c)}`, `c ≠ 0`. (Match) is silent on that: it is a statement about which matching occurs.

**A29.5 Does the bigrading let (Match) lift the multilinear row? No** `[P]`/`[D]` `⟨0⟩`. Three reasons, each sufficient.
(1) (Match)'s content (A14.1 items 1–3) is for an *`m`-free* instance: `N` points and `K` monomials fixed. Here `N = \lvert S\rvert ≈ n/2`
grows with `n` and `K` is exponential in `N`; `ρ − N` has no meaning, the stabilisation threshold is above every conductor, and
what is left of (Match) is the existence of the involution, which is the vanishing itself. (2) By A29.4 the grading is implied by
the matching. (3) A graded piece has conductor `2n/M` but the same number of points. What the bigrading *is* `[P]`:
> `R_q^{(r)}(S) = \dfrac{2}{M^2}Σ_{i∈ℤ/h}Σ_{t∈ℤ/M}ω^{−2ir}u_t^{−q}\,P_{τ_iS}(u_t)`
(`σ_{k_i}` acts on grade `r` by `ω^{2ir}` and `R_q = \tfrac1MΣ_tu_t^{−q}P_S(u_t)`): **the bigraded pieces are the Fourier transform,
over deck `×` twist, of the `M × h` table of chord products `P_{τ_iS}(u_t)`.** The multilinear row has exponentially many monomials
as a sum of roots of unity and `M` terms as a sum of products. That is the form in which it can be lifted, and the tool is
multiplicative (A30), not (Match).

**A29.6 Finding 2 explained; a one-sided test** `[P]`/`[D]`. `⟨0⟩`→`⟨r⟩`. Let `q ≡ 1 \pmod{2n}`, `𝔓 \mid q`. If a certificate
`(S,\barγ)` over `𝔽_q` of a twist-stable line is the reduction of a certificate `(S,γ)` over `ℤ[ζ]`, then `(τ_kS, σ_kγ \bmod 𝔓)` is a
certificate over `𝔽_q` for every `k ∈ G_M` (reduce A29.1) `[P]`; given (H) it has the same `\barγ`. Over `𝔽_q` the map `s ↦ s^k` is
still defined but is induced by no field automorphism (Frobenius is trivial on `μ_{2n}`), so an extra has no reason to be
twist-closed; the deck rotation is the substitution `z ↦ ωz`, valid over any field `[P]` `⟨any⟩`. Hence **"twist-closed with the same
`γ`" is necessary for liftability (given (H)), not sufficient**: the `22, 3, 1` twist-closed extras of the brief are not excluded by
it `[D]`. It is a filter for (GR_r), not a proof of it.

**A29.7 Verdict on (H)** `[D]`. Implied by E4 in its full form (A29.3); equivalent modulo a sign to `\mathrm{Res}(L_S, z^M−x) ∈ F_h`
(A29.2); equivalent to a bigrade-preserving matching (A29.4); **not a consequence of (Match) nor of anything banked; no
independent proof found.** Its `[T]` evidence on the lines where the E4 census was run (core note §15: `M = 4`, `j = 3, 6`; `M = 8`)
is, by A29.3, not independent of that census; on `j = 2, 4` it is. I expect it to be true. It does not help E4 by itself: it
multiplies the equations by `h` but leaves the step "balance ⟹ symmetry" where it was (image note §86.7 says the same).

## A30. The product side: chord products factor uniquely, and the modulus of the bulk response on a fibre detects periodicity

*Header contract. `[P]` `⟨0⟩`, resting on one classical theorem `[S]` (Washington, Introduction to Cyclotomic Fields, Lemma 8.1 and
Theorem 8.2, prime-power conductor, `p = 2` included — **not re-read this round; Lane R to check the case `p = 2`**). fold: → the
independence of the real cyclotomic units is used in Lane G's G28 item 4 for the *distinctness of `γ`* and in image note §26.5,
§77.2; the *converse use* below (from equal products to the set) was not found in what I read; G28's title ("a mirror pair of the
`2n'`-gon is as good as an antipodal pair") is the direct half of A30.2(ii). place: → archimedean (absolute values), and only that.*

**A30.1 Lemma U (unique factorisation of chord products)** `[P]` given `[S]` `⟨0⟩`. For odd `k \bmod 2n` let
`χ_k = \lvert1 − ϑ^k\rvert = 2\lvert\sin(πk/2n)\rvert` (`χ_{−k} = χ_k`), indexed by the `n/2` classes `κ = ±k`. *If `w : \{κ\} → ℤ` and
`∏_κχ_κ^{w(κ)} = 1`, then `w = 0`.*
*Proof.* `ξ_k = ϑ^{(1−k)/2}(1−ϑ^k)/(1−ϑ)`, `1 < k < n` odd, are `n/2 − 1` real units with `\lvertξ_k\rvert = χ_k/χ_1`; by `[S]` they
generate a subgroup of finite index in the units of `ℚ(ϑ)^+`, whose rank is `n/2 − 1`; hence they are multiplicatively independent
modulo `±1`. Square the relation: `∏_{κ≠1}ξ_κ^{2w(κ)} = (χ_1^2)^{−Σw}`, and `χ_1^2 = (1−ϑ)(1−ϑ^{−1})` has norm `2` from `ℚ(ϑ)^+`; norms
give `Σw = 0`, independence gives `w(κ) = 0` for `κ ≠ 1`, then `w(1) = 0`. ∎
The same holds at conductor `2^en` for every `e ≥ 1`. *Reading:* the distances from a deep hole `ϑ^d` to a polygon multiset are
determined, with multiplicities, by their product; the set is determined up to reflecting points one by one in the diameter
through the deep hole (`a ↦ d − a`).

**A30.2 Lemma M (modulus on a fibre)** `[P]` `⟨0⟩`. *Let `f` be a signed polygon multiset and `M ≥ 2`. Then
`\lvert P_f(u_t)\rvert = \lvert P_f(u_0)\rvert` for all `t ∈ ℤ/M` if and only if*
 (i) `\hat f(k) = 0` *for every `k ≢ 0 \pmod{M/2}` — `f` is `μ_{M/2}`-periodic; and*
 (ii) `\hat f(k) = −ζ^{−kd}\hat f(−k)` *for every `k ≡ M/2 \pmod M` — writing `f = π_{M/2}^*f'`, the antipodally odd part
 `f'(b) − f'(b + n/M)` of `f'` on the `(2n/M)`-gon is symmetric under the reflection in the diameter perpendicular to the diameter
 through `±u^{M/2}`.*
*Proof.* `\lvert u_t − ζ^a\rvert = χ_{2a−d−2δt}`, so `\lvert P_f(u_t)\rvert = ∏_κχ_κ^{g_t(κ)}` with `g_t(±k) = f(a+δt) + f(d−a+δt)`, `a = (d+k)/2`
(the two positions are distinct because `k` is odd). By Lemma U the hypothesis is `g_t = g_0`, i.e.
> `f(a+δt) + f(d−a+δt) = f(a) + f(d−a)` for all `a ∈ ℤ/n`, `t ∈ ℤ/M`.
Fourier transform in `a`: `(ω^{kt} − 1)\big[\hat f(k) − ζ^{−kd}ω^{−kt}\hat f(−k)\big] = 0`. If `M \mid k` nothing is asked. If `k ≡ M/2 (M)`,
`ω^{kt} = (−1)^t` and odd `t` give (ii). Otherwise `ω^k` has order `≥ 4`, `t = 1, 2` give `\hat f(k) = ζ^{−kd}ω^{−k}\hat f(−k) =
ζ^{−kd}ω^{−2k}\hat f(−k)` with `ω^{−k} ≠ ω^{−2k}`, so `\hat f(±k) = 0`. The converse is the same computation read backwards. The
position form of (ii) is the inverse transform. ∎
*Hand check, `n = 4`, `M = 2`, `u = e^{iπ/4}`:* `S = \{i, −1\}` has no antipodal pair and is symmetric in the diameter through
`e^{3iπ/4}`; the distances from `u` are `(χ_1, χ_3)` and from `−u` `(χ_3, χ_1)`; (ii): `\hat f(1) = −1−i = −ζ^{−1}\hat f(−1) = i(i−1)`. For
`S = \{1, i\}` the products are `χ_1^2 ≠ χ_3^2` and (ii) fails (`1−i ≠ i−1`).
**Variants** `[P]`, same proof. (a) *Sub-fibres:* if `2 ≤ M_1 < M` and `\lvert P_f\rvert` is constant on every coset of the subgroup of
order `M_1` of the fibre, then `f` is `μ_{M_1}`-periodic (clause (ii) at the two base holes `d`, `d+2δ` differs by `ω^{2k} ≠ 1` and
kills `\hat f(k)`, `k ≡ M_1/2 (M_1)`). In particular **constant on each half-fibre `⟺ μ_{M/2}`-periodic, with no mirror clause.**
(b) *Off the symmetry axes:* for a point `z_0` of exact order `2^en`, `e ≥ 2`, `a ↦ ±(2^ea − d)` is injective, there is no reflection
ambiguity, and `\lvert P_f\rvert` constant on `z_0μ_M` `⟺` `f` is `μ_M`-periodic. (c) *Phases:* `P_f(u_t)/P_f(u_0) = ζ_{2M}^{\lvert f\rvert t}·(\text{real})`,
so equality of the complex values needs `M \mid \lvert f\rvert` and one sign per `t` (the parity of image note §87).

**A30.3 Consequences** `[P]` `⟨0⟩`.
 (a) **Transparent sets are classified.** A polygon set whose locator is constant on the deep-hole fibre of level `M ≥ 4`
 (all phases but one vanish at `x`), or merely of constant modulus there, is `S = π_{M/2}^{−1}(B')` with `\lvert G_{B'}(\sqrt x)\rvert =
 \lvert G_{B'}(−\sqrt x)\rvert`: antipodal pairs of the `(2n/M)`-gon plus a pair-free part symmetric in the perpendicular diameter.
 (b) **Rigidity of certificates.** If `S`, `S'` are certificates (any `γ, γ'`, one line) and the vectors `(L_S(u_t))_t`,
 `(L_{S'}(u_t))_t` are proportional up to one constant per half-fibre, then `1_S − 1_{S'}` is `μ_{M/2}`-periodic: **a certificate is
 determined modulo `μ_{M/2}`-periodic signed sets by its `M` ends values.**
 (c) **E4 where the ends split.** If `S` is a certificate at level `M ≥ 4` and there are a polygon multiset `K` and
 `λ_0, λ_1 ≠ 0` with `\lvert L_S(u_t)\rvert = \lvertλ_{t \bmod 2}\rvert\lvert P_K(u_t)\rvert` for all `t`, then `S = P ⊔ K_0` with `P` a `μ_{M/2}`-periodic
 set and `K_0 ⊆ \mathrm{supp}\,K`. (Apply (a) of the variants to `f = 1_S − 1_K`; `f ≤ 1`, `\{f = 1\}` is periodic and inside `S`, and
 `S ∖ \{f = 1\} ⊆ \mathrm{supp}\,K`.) In particular E4 holds for every certificate whose moment points (the roots of `L_S`) are
 polygon points. Conversely every classified stratum has this form with `\lvert K\rvert ≤ 2M−2`: free (`K` the `M−2` residual points,
 `λ = −G(x)/γ`), pinned (`\lvert K\rvert = 2M−2`), sub-period (`λ_{t \bmod 2} = −G_{B'}(±\sqrt x)/γ`) — directly from `P_S = G·P_K` on the
 fibre.
 (d) **Associates.** On a certificate `L_S(u_t) = −γ^{−1}·(\text{unit})·π^{\lvert S\rvert}` (image note §86.6), so the `M` integers
 `L_S(u_t)` generate one ideal and their quotients are cyclotomic units whose exponent vectors are the profile differences of
 `S`. This is what a certificate says about the ends alone.
 (e) **(Rank₂), a case** `⟨0⟩` (A7's notation for this item: `V_T = G(X^M) + F(X)c(X^M)`). At a root `y_0` of `c`, `V_T` is the
 constant `G(y_0)` on the fibre `X^M = y_0` (A7.1). If `y_0` is a root of unity of order `2n/M` (a half-point of the horizon) and
 `M ≥ 4`, Lemma M gives that `T` is `μ_{M/2}`-periodic, i.e. `F ∈ ℂ[X^{M/2}]`: **(Rank₂) holds for every rank-two base whose `c` has a
 root at a half-point of the horizon.** If `y_0` had order `2^en/M`, `e ≥ 2`, variant (b) would make `T` a union of cliques, which a
 base is not: `c` has no such root. When no root of `c` is a root of unity (the general twisted set, A7.6) nothing is gained.

**A30.4 What A30 does not do** `[D]`. (c) is an equivalence, not a reduction in difficulty: "the ends values of a certificate
are, up to two constants, the fibre values of a short polygon multiset" *is* E4's set statement. What has moved is the unknown:
from a set of `≈ n/2` points to a vector of `M` numbers built from `M−1` moments. Lemma U is false over every finite field: in
`𝔽_q^×` (cyclic) the relations among the `n/2` chords form a lattice of full rank and index dividing `q−1` `[P]` `⟨r⟩` — the
multiplicative twin of A17.4. So A30 respects the barrier of finding 1: it is a `⟨0⟩` tool by construction. A height argument
(the ends are small in every embedding, a long word in cyclotomic units should be large in some) was tried and **fails by a wide
margin**: the height bounds the `ℓ^1`-norm of the logarithmic vector, the regulator form bounds its `ℓ^2`-norm from below, and
with exponents in `\{0,±1,±2\}` the two do not meet. No proof of E4 was found.

## A31. Q2 and Q3 — the route of this lane, and what it needs

**Q2. The route: E4 on the product side.** The step "balance of products ⟹ symmetry of the set" is A30.2, proved. What
remains is a statement about the ends only:
> **(Ends)** `[C]` `⟨0⟩`. *Let `M ≥ 4`, `x` a half-point of the horizon, `j` arbitrary, `a ∈ \{M, M+1\}`, `S ⊂ μ_n` with
> `\lvert S\rvert = Mm' + 2M − 1 − a`. If `P_S(u_t) + γL_S(u_t) = 0` for all `t ∈ ℤ/M` (and the extra row when `a = M+1`), then there
> are a polygon multiset `K`, `\lvert K\rvert ≤ 2M−2`, and `λ_0, λ_1 ≠ 0` with `\lvert L_S(u_t)\rvert = \lvertλ_{t \bmod 2}\rvert\lvert P_K(u_t)\rvert`.*
(Ends) `+` A30.3(c) `⟹` every certificate is `μ_{M/2}`-periodic up to `2M−2` points `[P]`; (Ends) `⟸` E4 `[P]`. **The first lemma
I would prove** is (Ends) at rung `M`, where the mirror is complete and `L_S = ζ^jE ∓ ωE^*` with `E` the moment locator of degree
`M−1` (image note §80.1): *a self-inversive combination of a polynomial of degree `M−1` and its reciprocal whose `M` values on the
fibre are associates by cyclotomic units (A30.3(d)) has the fibre values of a polygon locator* — first at `M = 4` (a cubic).
*Why I believe it:* true on every classified stratum `[P]`; the E4 census `[T]` at `n = 32`; and it is the first form of E4 in
which the unknown has bounded size in `n`. *What would refute it:* one certificate over `ℤ[ζ]` at `M ≥ 4` with
`\lVertℓ(S,u_{t+2}) − ℓ(S,u_t)\rVert_1 > 4M − 4` for some `t` (`ℓ` the unsigned distance profile of A30.1). **A proof of (Ends) was not
found this round.**

**Q3. Needs.**
- **Lane G:** is Lemma U the `[S]` of G28 item 4, and does G28 (or G27) already contain the converse A30.2? If so A30.2 is G's,
  and the collision lemma of E5 at period `2` should follow from it the way the free-stratum collapse does.
- **Lane C:** the `𝔽_r` form of A30: the relation lattice of the chords modulo `𝔓` has index `\mid r−1`; state (GR_r) on the
  product side — *no vector of that lattice of the form "profile difference minus a word of length `≤ 4M−4`" occurs at the `M`
  deep holes of one fibre simultaneously* — and say whether the count at the prize is the same first-moment count as (O3).
- **Lane R:** the proof of A30.2, the citation for `p = 2` in A30.1, and A29.2(b).
- **Orchestrator** (checks on the existing dumps; this lane ran none): (i) are the roots of `L_S` polygon points exactly on the
  free stratum; (ii) is `\mathrm{Res}(L_S, z^M − x) ∈ F_h` on every certificate, and does the sign `σγ = −γ` ever occur (A29.2);
  (iii) from which rung below `M` does (H) hold; (iv) do the twist-closed extras of finding 2 have a periodic part.

## A32. Q4 — a proof chain on one mechanism `[D]`

**Mechanism: rigidity of `2`-power cyclotomy in its two forms — a sum of roots of unity vanishes only by antipodal matching
(A14), a product of chords is determined by its chords (A30.1) — with the Galois group of the octave step (deck `×` twist, image
note §86) carrying one into the other. A certificate is the equality of a product (the bulk at the deep holes) and a short sum
(the ends).** What it rests on: the non-vanishing of `L(1,χ)` for even characters of `2`-power conductor (behind `[S]`) and the
`ℤ`-basis `\{ζ^a\}_{a<n/2}`. What would refute the chain: the refutation of (Ends) above, or a line beating the carrier lines.

1. `[P]` `⟨any⟩` — proved (banked, §66/§80): certificate at level `M` `⟺` `P_S + γL_S` vanishes on the deep-hole fibre (plus the
   wrap rows above rung `M`).
2. `[P]` `⟨0⟩` — proved here (A30.2): the modulus of the bulk on the fibre determines the set modulo `μ_{M/2}`-periodic parts.
3. `[C]` `⟨0⟩` — **missing**: (Ends). With 2 it is E4; it replaces "no rank drop without a periodic part" by a statement on `M`
   numbers.
4. `[P]` given 3 `⟨0⟩` — partly proved: on the strata `γ` is a monomial in chords over a two-term denominator, so equal `γ` is a
   matching of chords (G28 item 4 for the free stratum; the period-`2` collision lemma is the same computation, not written);
   this is E5–E7.
5. `[C]` `⟨r⟩` — **missing**: (GR_r)/(O3), every certificate at the prize prime is a reduction; on the product side a statement
   on short vectors of the discrete-logarithm lattice of the chords (Lane C, question in A31); A29.6 is a necessary test only.
6. `[open]` — step 0 (Lane G), unchanged; none of 1–5 touches a line without a characteristic-zero lift.

## A33. Fences and state after round 5

- `[P]` this round: A29.1–A29.6 (A29.3(ii) conditional on E4-full), A30.1–A30.3 (A30.1 given `[S]`), all `⟨0⟩` except A29.6's deck
  clause (`⟨any⟩`) and A30.4's lattice remark (`⟨r⟩`). `[C]`: (H), (Ends). `[D]`: A28, A29.7, A30.4, A31, A32.
- Nothing here bounds anything at the prize parameters; no count was changed; no open item was closed. (Rank₂) gained the case
  A30.3(e) and nothing else. The state block at the top of this file was not edited (append-only round).
- **Open: step 0, E4 `=` (Ends), (H), the sub-period collision lemma, (Rank₂), (Rank-core), (K)/(O3). The prize is not proved.**

---

## Round 6 (2026-09-27) — A34–A37: answer to Q-A; the crossing lemma (what a positive-dimensional stabiliser moves); objections, adoptions, a joint chain

*Peer discussion, `DISCUSSION_ROUND6_20260927.md`. Read: that file; C25.3, C25.4, C28; G37–G39; R18 "What the review suggests"; core
note §6, §12, §13. Symbolic only, nothing computed. Notation of round 5. `X ⊂ 𝔾_m^{N}`, `N = \lvert S\rvert`, is the variety of the minors
with `γ` eliminated, written at the deep holes: `P_s(u_t)L_s(u_{t'}) = P_s(u_{t'})L_s(u_t)` for `t, t' ∈ ℤ/M` (the matrix `(u_t^q)` is an
invertible Vandermonde, so this is the rank condition on the phases), with the wrap row at rung `M+1`.* **The prize is not proved.**

## A34. Erratum to A29.5, and the answer to Q-A

**A34.0 Erratum** `[X]` (called by C25.4, which is correct). A29.5's projection formula for `R_q^{(r)}` and the phrase "`σ_{k_i}` acts on
grade `r` by `ω^{2ir}`" need `ω^2 ∈ F_h`, i.e. **`M^2 \mid 4n`**; outside that range the twist permutes the summands `ζ^r𝒪_h`. Unaffected:
A29.1–A29.4, A29.6 (they use the direct sum and the Galois action, not eigenspaces), all of A30. At the prize parameters quoted
by C25.4 the range fails, so A29.5's formula is a statement at toy conductors only.

**A34.1 Q-A, first half: is the rank condition on the base of a sub-period stratum binomial? As an equation, no; on its known
solutions, yes, conditionally** `[P]`/`[C]` `⟨0⟩`. *fold: → core note §13, §15 E4; place: → none.* For `S = π_{M/2}^{−1}(B') ⊔ K` at rung
`M+1`, A29.3's rows show `[P]`: the condition on `B'` is **the level-`2` certificate of `B'` on the `(2n/M)`-gon for the same `(x, ζ^j)`** —
at rung `2` (one minor, `v_e ∥ v_o`) when `\lvert K\rvert = M/2 − 2`, `\lvert B'\rvert = 2m'+1`; at rung `3` (two minors, `v_{yo}` being the wrap row) when
`\lvert K\rvert = M − 2`, `\lvert B'\rvert = 2m'`. In the Cayley chart from `\sqrt x` it reads `∏_{b}c(b) = c(z_0(B'))` (image note §79): a monomial in the
chart on the left, a Möbius function of `e_1(B')` and `ω(B')` on the right. It is not a binomial in the points, nor in the chart.
What is known of its solutions is core note §13: at rung `3` the wrap row is linear, 281-A gives `B' = A ⊔ R'`, `A` antipodal, `R'`
symmetric under `b ↦ c/b` with `c = xω(B')ζ^{−j}` — **binomial relations** (`b_i/b_{i'} = −1`, `b_ib_{i'} = c`, and `c` is itself a monomial in the
points) — and one residual equation `\tanh(Σ\operatorname{artanh}s_i) = Σs_i`, **not binomial**, identically true for one mirror orbit (the
pin) and at the pole `c = −x` with an odd number of orbits (`\mathrm{Ref}_2`); that it has no other solution is `[C]` there. So:
> *the sub-period strata with two minors are torsion cosets of dihedral type **if and only if** core note §13's open clause holds;
> for the strata with one minor the base is a rung-`2` certificate at level `2`, which is rung `M` at `M = 2`, where E4 is false.*
For the one-minor strata I can say only that the padded bases (a rung-`3` base plus a free point, by E2) are torsion cosets; **whether
the cores of rung `2` at level `2` are is not known to me, and no proof was found.** This is the place where C's step 2 can fail.
*Remark for C28 step 2* `[P]`: the strata are torsion cosets in `X`, not in `X_γ`: on the free stratum `γ(B) = γ_0` is the non-binomial
equation `G_B(x) + γ_0(G_{B,0} + ζ^j) = 0` on the base.

**A34.2 Q-A, second half: does Lemma U identify the stabiliser? Not for a finite translation; yes for a positive-dimensional
one, under one hypothesis** `[P]`/`[D]`. Three statements.
 (a) `[P]` `⟨0⟩` *The twist does not feed Lemma M.* For `k = 1 + 2δi`: `σ_k\big(P_S(u_t)\big) = P_{τ_kS}(u_{t'})`, `t' = t(1+2δi) + id` (`= t + id` when
 `M^2 \mid 2n`). The translate by `ε_k` is compared with `S` through a Galois conjugation composed with a deck shift; Lemma M needs the
 moduli of **one** set at **two** deep holes in **one** embedding. Stability under `ε_k` supplies no such equality.
 (b) `[P]` `⟨any⟩` *Stability of a component `Z` under a translation of finite order constrains `Z`, not its points:* it says `Z` is a
 pull-back under the isogeny `𝔾_m^N → 𝔾_m^N/⟨ε_k⟩`. The strata themselves are `ε_k`-stable as ordered cosets only when `M^2 \mid 4n`, and
 are periodic always.
 (c) `[P]` `⟨0⟩` *For a torsion point the intersection with the translates is the grading.* If `s` has index type `(c_s)` and the line
 is twist-stable, `s ∈ X ⟹ ε_ks ∈ X` for every `k` (O's (a); it is A29.1), and `s ∈ ⋂_kε_k^{−1}X` is the statement that every minor
 vanishes grade by grade in the horizon coordinates `h_s = ζ^{−c_s}s` — A29.4's first line. **There is exactly one such step**: `F_h` is
 generated by `x`, so no further automorphism fixes the line.
 (d) `[D]` *The dimension count of O's (b).* The free stratum has dimension `m' + M − 2` in a torus of dimension `Mm' + M − 2`: codimension
 `(M−1)m'`. `X` is cut out by `M` independent minors; after the one twist step by at most `M·M/2`. A necessary condition for the
 count to close is **`M^2/2 ≥ (M−1)m'`**. Instantiation: true at the prize parameters of C25.4 (`2^{25}` against `≈ 2^{19}`) and at
 `(64, 8)` (`32 ≥ 21`); **false at `(32, 4)` (`8 < 9`) and `(64, 4)` (`8 < 21`)**; without the twist it holds only at `m' = 1`, the
 singularity. So at the one conductor with data the twist-and-intersect mechanism cannot be what makes E4 true, and properness
 of the intersection is not proved anywhere.
 (e) `[P]` `⟨0⟩` *What Lemma M does give* is A35.2 below: on a positive-dimensional torsion coset through a certificate, with the
 ends frozen up to scale, the moving set is `μ_{M/2}`-periodic.
**Verdict on "O's (b) plus Lemma M proves the field-free half of E4 on twist-stable lines modulo the dimension count": not as
stated.** The field-free half is a statement about cosets and has a field-free tool (A35.1); Lemma M is the `⟨0⟩` tool at the
point; the twist contributes equations, not a stabiliser.

## A35. The crossing lemma `[P]` `⟨any⟩`, and its corollary with Lemma M `[P]` `⟨0⟩`

*fold: → not found in what I read (core note §12–§15, C28, G37); G37.3's "agreement at many `γ` is an identity" is the same
function-field principle applied to `γ` instead of a coset parameter; place: → none for A35.1, archimedean for A35.2.*

**A35.1 Crossing lemma.** *Let `C = \{s(λ) = (s_iλ^{w_i})_i : λ ∈ 𝔾_m\}`, `w ∈ ℤ^N∖0`, lie in `X`, and let `L_{s(λ)}(u_t) ≢ 0` for one `t` (the coset is
not null). Then `L_{s(λ)}(u_t) ≢ 0` for every `t`, `γ(λ) = −P_{s(λ)}(u_t)/L_{s(λ)}(u_t)` is one rational function, and the divisor on `𝔾_m`*
> **`\operatorname{div}_λP_{s(λ)}(u_t) − \operatorname{div}_λL_{s(λ)}(u_t)` is independent of `t ∈ ℤ/M`,**
*where `\operatorname{div}_λP_{s(λ)}(u_t) = Σ_{i : w_i ≠ 0}Σ_{λ^{w_i} = u_t/s_i}[λ]` records the moments at which a moving point crosses the deep hole `u_t`.*
*Proof.* The minors vanish identically in `λ`; `P_{s(λ)}(u_t) = ∏_i(u_t − s_iλ^{w_i})` is a non-zero Laurent polynomial; if `L(u_t) ≡ 0` for one `t`
the minors give `L(u_{t'}) ≡ 0` for all. Divide. ∎
*Corollary (frozen ends)* `[P]` `⟨any⟩`. If moreover the ratios `L_{s(λ)}(u_t)/L_{s(λ)}(u_{t'})` do not depend on `λ`, then **whenever a moving point
sits on a deep hole every deep hole of the fibre is occupied, with the same multiplicity**; `M \mid n_+ − n_−` (`n_±` the numbers of
points of positive and negative weight; let `λ → 0, ∞`); and if all moving points have one weight, the moving set is a union of
full cosets of `μ_M` (rotate the occupied fibre back by `λ_0^{−w}`).

**A35.2 With Lemma M** `[P]` `⟨0⟩`. *Let `S` be a polygon certificate, `C ∋ S` as in A35.1 with frozen ends ratios, `I = \{i : w_i ≠ 0\}`. Then
`P_I(u_t) = g·ω^{tn_+}` on the fibre, and for `M ≥ 4` the moving set `I` is `μ_{M/2}`-periodic (with the mirror clause A30.2(ii)).*
*Proof.* `P_{s(λ)} = P_{\rm fix}P_{{\rm mov}(λ)}` and `P_{\rm fix}(u_t) ≠ 0`, so `P_{{\rm mov}(λ)}(u_t) = g(λ)c_t` with `c_t` independent of `λ`. The lowest-order
coefficient in `λ` of the left side is `u_t^{n_+}∏_{w_i<0}(−s_i)`, so `c_t = c_0ω^{tn_+}`; put `λ = 1` and apply A30.2 to `\lvert P_I\rvert`. ∎
*Reading.* A family of certificates that leaves the ends alone moves only periodic material, of any weights. No arithmetic
enters A35.1; A35.2 uses it once, at the point.

**A35.3 What was not proved.** Without the frozen-ends hypothesis the divisor of `L` has up to `\lvertΣw_i\rvert + 2(M−1)\max\lvert w_i\rvert` points (the
angular sum `ω(λ)` turns with weight `Σw_i`), which is of the order of the crossing divisor itself; I could not bound the
difference, and I could not separate weight classes in the frozen case either (the power sums of the crossing divisors give
`Σ_{w \mid k,\ k/w ≡ ρ}\lvert w\rvert u^{k/w}p_{−k/w}(I_w) = 0` for `ρ ≢ 0 \pmod M`, which mixes the classes). **The toric lemma is not proved.**
> **(Toric-cross)** `[C]` `⟨any⟩`. *On a non-null one-parameter torsion coset in `X` at level `M ≥ 4`, every moving point but at most
> `2M−2` lies in a full `μ_{M/2}`-coset of moving points of its own weight.* Refuted by a family of solutions of core note §13's
> residual equation off the pole with `p' ≥ 3`, lifted through the fold.

## A36. To all

**(i) Objections.**
- **R-chain.** S5 asks 281-A to act on a linear row with coefficients in `𝒪_{F_h}`; the grading produces no linear row: each graded
  row is multilinear of the same degree in the same points (A29.5). (H-fold) assumes `S = π_{M'}^{−1}(B) ⊔ K`, so it proves (H) on
  sets that are already periodic and gives E4 nothing. And by O's (a) S4 is not on the path to the structure of `S`, only to the
  census. *Answer to R's question:* (Match) acts on such rows after expanding the coefficients in roots of unity; the number of
  monomials is multiplied by up to `n/M` and nothing is gained.
- **C-chain.** Step 2 is stated for `X_γ`; the strata are cosets of `X` (A34.1). "Binomial" is conditional for the sub-period strata
  (A34.1). Step 3's mechanism has one step and its count does not close at `(32, 4)` (A34.2(c),(d)). Laurent-type finiteness is for
  a fixed variety; here `N` grows, and the known strata have codimension `(M−1)m'` in components of codimension `≤ M`: almost all of
  `X` is not strata, so "sporadic" is the generic case of the frame and carries the whole of E4.
- **G-chain.** Step 3 has no statement below level `M` (G38.2a says so), and at level `M` it is not needed; so the chain has, at
  present, no third step. (Size) asks for the non-periodic layer of every line over `𝔽_r` within the slack: it contains E4 in
  counted form, (O3) and step 0 together. G37 is a bound on periodic layers; I take it as that.
- **O's amendments.** (a): agreed, it is A29.1; I add that for the point `S` it is no new equation. (b): "either stable or the
  dimension drops" is a statement per component and per translate; the drop is at most `M` each, there are `M/2 − 1` translates,
  and stability under a finite translation does not give a periodic part (A34.2). (c): agreed as evidence, and it is what C25.3(d)
  predicts; it shows the test is vacuous on the extras it passes, not that it separates.
- **My own chain (A32).** Step 3, (Ends), is E4 restated, and it says nothing about families; A35 is the part of it that is
  field-free, and that part belongs to C's frame.

**(ii) Adopted.** From C: the definition of a stratum as a torsion coset in the variety of the minors; C25.3 (the twist test is
the horizon prime) in place of A29.6; C25.4. From G: G37 for counting parameters on a stratum; the definition of structure by
excess generic kernel as the `⟨any⟩` companion of A35. From R: S2, the wrap row is the mirror of the top row, which settles why
`M` equations describe rung `M+1` over `ℂ`. From O: (a), and the separation "structure of `S`" / "equality of `γ`".

**(iii) The joint chain I would sign.**
1. `[P]` `⟨any⟩`, proved — **object**: `X`, the minors at the deep holes; a certificate is a point of `X` with distinct coordinates in
   `μ_n`; `X` is deck-stable, and defined over `F_h` on twist-stable lines (C28.1, O(a), A29.1).
2. `[C]` `⟨any⟩`, missing, proved under frozen ends (A35) — **families**: (Toric-cross); the positive-dimensional torsion cosets of
   `X` are the strata. It decides what "stratum" means, sub-period included.
3. `[C]` `⟨0⟩`, missing — **points**: a certificate on no such coset does not exist (E4), or carries `≤ θC_1` parameters (C28.3).
   Tools: chord rigidity at the point (A30), the one twist step, the mirror. This is (Ends).
4. `[P]` given 2, 3 `⟨0⟩` — **census**: G37 on each stratum, collisions by chord matching (G28 item 4, A30.1), E5–E7.
5. `[C]` `⟨r⟩`, missing — **prime**: (GR_r; `B_1`) in C's split form, sorted by C25.3. Step 0 stays open beside the chain (Lane G).

**First lemma to attack: step 2, (Toric-cross).** It is symbolic, field-free, has a proved case, and every other step quotes
its answer. First sub-case: frozen ends with two weight classes; then the weight of the angular sum.

## A37. Fences

`[P]` this round: A34.1 (the identification with the level-`2` certificate; the binomial clause is conditional on core note §13's
`[C]`), A34.2(a)–(c), A35.1 and its corollary `⟨any⟩`, A35.2 `⟨0⟩`. `[X]`: A29.5's formula outside `M^2 \mid 4n`. `[C]`: (Toric-cross). `[D]`:
A34.2(d), A36. Nothing here bounds anything at the prize parameters; no open item was closed.
**Open: step 0, (Toric-cross), E4 `=` (Ends), (H), the collision lemma at period `2`, (Rank₂), (K)/(O3). The prize is not proved.**

---

## Round 7 (2026-09-27) — A38–A42: (Core₂) on the agreement side, at three places; what the units see of the odd part; the conic is a norm and needs its discriminant; a gap principle on the list

*Open round. Read: discussion file §5–§6; `drafts/DRAFT_sec90.md`; R20 items 4–12. Symbolic only, nothing computed. Notation of §90 and
discussion 6.1 (the word without the factor `n^{−1}`): `N = n/2`, `n' = n/M`, `m' = n'/2 − 1`, `ι = x^{n'/2}`, `ι^2 = −1`, `χ(z) = z^N`,
`r_γ(z) = (1 − ιχ)/(z^M − x) + γ(z^{−M} + ζ^jχ)`, `\mathrm{Den} = z^M(z^M − x)`, `\mathrm{Num} = Ψ_{z^N}(z^M) = z^N\big(γζ^jz^{2M} − (ι + γζ^jx)z^M\big) + (1+γ)z^M − γx`.
`c` is a polynomial of degree `≤ N − M` with agreement set `A`, `\lvert A\rvert ≥ N+1`; `c = c_e + c_o`; `A = A_p ⊔ A_s`, `A_p = A ∩ (−A)` (pairs), `A_s` the
single points, `σ = \lvert A_s\rvert`; `θ_d = j − m'e'` the twist defect.* **The prize is not proved. (Core₂) was not proved here.**

## A38. The certificate on the agreement side `[P]` `⟨any⟩` (`\mathrm{char} ∤ 2n`)

*fold: → §90.3's sparse-tail form (the same polynomial in another normalisation), round 5's `P_S(u_t) + γL_S(u_t) = 0` (the error
side of the same identity); the three congruences and the value `−2x` were not found stated; place: → none.*

**A38.1** Put `F := \mathrm{Den}·c − \mathrm{Num}`. On a polygon point `F(z) = \mathrm{Den}(z)(c(z) − r_γ(z))`, so `F = P_A·H` with `\deg H ≤ N + 2M − \lvert A\rvert ≤ 2M − 1`, and
> **(0)** `F ≡ γx \pmod{z^M}`; **(x)** `F ≡ −2x \pmod{z^M − x}`; **(∞)** `F = −γζ^jz^{N+2M} +` terms of degree `≤ N+M`.
Conversely a polynomial `F` of degree `≤ N+2M` with (0), (x), (∞) and at least `N+1` polygon zeros is `\mathrm{Den}·c − \mathrm{Num}` with
`\deg c ≤ N−M` ((0) and (x) give `\mathrm{Den} \mid F + \mathrm{Num}`; (∞) bounds the degree). *Proof of (x):* at a deep hole `u_t^N = ι`, so
`\mathrm{Num}(u_t) = ι(γζ^jx^2 − ιx − γζ^jx^2) + (1+γ)x − γx = 2x`. ∎ **The value on the deep-hole fibre does not depend on `γ` or on `c`.**
By the Chinese remainder theorem `H \bmod \mathrm{Den}` is `γx·[1/P_A]_0 − 2x·[1/P_A]_x`: `H` is determined by `(A, γ)`, and (∞) is the certificate
condition — `M` equations linear in `γ`.

**A38.2** `[P]` `⟨0⟩`. `P_A(u_t)H(u_t) = −2x`, so by round 5 (chords are associates of `π = 1 − ζ_{2n}`, `(2) = (π)^n`):
> **`H(u_t) = (\text{unit})·π^{\,n − \lvert A\rvert}` for every `t`: the cofactor takes `\{2\}`-unit values of one valuation on the whole fibre,**
and by Lemma U the unsigned distance profile of `A` from `u_t` is read off from `\lvert H(u_t)\rvert`. This is (Ends) without `γ` in it.

## A39. What the units see of the odd part `[P]`

**A39.1 Order zero: nothing** `⟨any⟩`. `F(z) − F(−z) = 2\,\mathrm{Den}·c_o`: the odd part of `F` is divisible by `\mathrm{Den}`, so `F(u_t) = F(−u_t)` whatever
`c_o` is. The chord products at the deep holes are blind to `c_o`.

**A39.2 The single points carry it** `⟨any⟩`. `c_o` vanishes on `A_p`, so `c_o = P_{A_p}c_1`, `\deg c_1 ≤ σ − M − 2`, and with `W := P_{A_s}H`
> `W(z) − W(−z) = 2\,\mathrm{Den}·c_1`: **`W` is even at three places** — modulo `z^M`, on the deep-hole fibre, and in its top `M+1` coefficients.
On the fibre this is the Cayley identity
> **`∏_{a∈A_s}\dfrac{u_t − a}{u_t + a} = (−1)^{σ}\dfrac{H(−u_t)}{H(u_t)}`**, `t ∈ ℤ/M`.
`⟨0⟩`, by Lemma U: the left side is a cyclotomic unit of modulus `∏_{A_s}\lvert\tan\tfrac{θ_a − ψ_t}{2}\rvert`; two factors cancel iff the two points
are mirror images in the diameter perpendicular to the one through `u_t` (A30.2(ii)); so the part of `A_s` that is not
symmetric in that diameter is determined by `\lvert H(−u_t)/H(u_t)\rvert`. Evenness at three places alone does not exclude `A_s ≠ ∅`: for
every pair-free `A_s` it is `≈ 3M/2` linear conditions on the `2M` coefficients of `H`. The content of (Core₂) is in (0), (x), (∞)
for the even part.

**A39.3 Order one** `⟨any⟩`. Differentiating `F_{odd} = \mathrm{Den}·c_o` at `u_t` (`\mathrm{Den}'(u_t) = Mx^2/u_t`, `F'/F = Σ_A1/(z−a) + H'/H`, the pairs cancel):
> **`c_o(u_t) = −\dfrac{1}{Mx}\Big[\,i\,Σ_{a∈A_s}\csc(θ_a − ψ_t) + u_t\Big(\dfrac{H'}{H}(u_t) + \dfrac{H'}{H}(−u_t)\Big)\Big]`.**
The odd part at a deep hole is the cosecant sum of the single points seen from it, corrected by the short cofactor. This is
the additive shadow of A39.2; it gives `M/2` values of a polynomial with `(N−M)/2` coefficients and decides nothing by itself.

## A40. Symmetries of the list, and 6.3 sharpened

**A40.1 A codeword that is not even has a free deck orbit** `[P]` `⟨any⟩`, `\mathrm{char} ≠ 2`. Every non-trivial subgroup of `μ_M` contains
`−1`; so if `c(−z) ≠ c(z)` the `M` polynomials `c(ω^tz)` are distinct close codewords of the same `γ`. **(Core₂) `⟺` no list contains a
free deck orbit `⟸` every list has fewer than `M` members.** At `(32,4)` lists of length up to `6` occur, so the bound is not
available there; at the prize `M` is large and the needed bound is weak. No list bound was proved.

**A40.2 The mirror** `[P]` `⟨0⟩`. `\overline{ρ_γ(w)} = −ιχ\,xw\,ρ_{γ'}(w)` on the horizon, `γ' = ζ^{−θ_d}\barγ`. So `c ↦ (ι/x)\,z^{N−M}\bar c(1/z)` maps the list of
`γ` to the list of `γ'` with the same agreement set; where the phase law holds (`γ' = γ`, image note §84.3) **every close codeword
is self-inversive, `z^{N−M}\bar c(1/z) = −ιx\,c(z)`**, and so are `c_e` and `c_o` separately. In the frame `ε_0z^{(N−M)/2}`, `ε_0^2 = ι/x`, the word and
the codeword are real, and `Φ := F(−z)/F(z) = W(−z)/W(z)` is a real rational function on the unit circle, equal to `1` on the fibre,
with `Φ − 1 = −2\,\mathrm{Den}·c_1/W`: it takes the value `1` on the circle at most `σ − 2` times and has `σ` poles at `A_s` (where `H` does not vanish on `−A_s`).
I found no contradiction in that (the degree of a circle map does not forbid it).

**A40.3 The reflections act on every list, over any field, on the twist-condition lines** `[P]` `⟨any⟩`. *fold: → image note §75.2
(`ζ^{2j} = x^{2m'}`), Lane G's G41.1 as quoted in discussion 5.2 (not read); place: → none.* If `ζ^j = x^{m'}` then
`ρ_γ(x^2/w) = −ιχ(w)\,(w/x)\,ρ_γ(w)` identically in `γ`, and for `κ^M = x^2`
> `c^ρ(z) := ιx\,Σ_kc_kκ^kz^{N−M−k}` is a close codeword of the same `γ` with agreement set `κ/A`.
So the dihedral group of order `2M` of the fibre acts on the list of each `γ`. At `M = 2` the reflection stratum is the set of
codewords fixed by a reflection and not by `−1`. At `M ≥ 4` such a codeword would have a free deck orbit permuted like the
vertices of an `M`-gon; by symmetry (∞) follows from (0) and the fibre conditions halve, leaving `M/2 − 1` conditions on the
choice of mirror pairs (core note §6's count). **This is where I would look for a failure of (Core₂); I found no reason for
one and no proof that there is none.**

**A40.4 A gap principle; 6.3 with the even classes** `[P]` given (H) for (b), `⟨0⟩`. By §90.2 two close codewords of one `γ` whose
agreement sets differ in at most `a` points coincide. (a) `⟨any⟩`: for `g` a deck rotation, or a reflection on a twist-condition
line: **`gA = A` or `\lvert A ∖ gA\rvert ≥ a+1`.** (b) On a twist-stable line, given (H), the same for every `g` in deck `×` twist. At `M = 4`
(`σ_{1+n/2}`, `τ` fixes the even points and turns the odd ones): `g = τ` gives "no single odd class, or at least `a+1`" — O's 6.3 —
and **`g = −τ` (the twist composed with the half-turn) gives the same for the single even classes**, which 6.3 says the twist
does not see. What is left at `M = 4` given (H): `σ_{even} ≥ a+1` and `σ_{odd} ≥ a+1`, or one of them zero and the other `≥ M+3`.
*Objection to 6.3 as a route:* it uses (H), which is known only as a consequence of what is to be proved (A29.7, R20.10).

## A41. The conic form

**A41.1 It is the norm** `[P]` `⟨any⟩`. `𝒢(w') := F(z)F(−z)`, `w' = z^2`, is `\mathrm{Den}^2·(ρ'^2 − 2C_eρ' + C_e^2 − w'g^2)` on the half polygon. From A38.1:
`𝒢 ≡ γ^2x^2 \pmod{w'^{M/2}}`, `𝒢 = 4x^2` on `w'^{M/2} = x`, and the top `M/2` gap holds with leading coefficient `γ^2ζ^{2j}`. So `−𝒢/2x` satisfies the
three congruences of the line `(n/2, M/2)` over the same folded point with **`γ' = −γ^2/2`, `ζ^{j'} = −ζ^{2j}/x`**, at twice the degree
(`N + 2M` in place of `N/2 + M`), vanishing on the multiset `A^2`. For an even `c` it is the square of the folded certificate.
The fold is the norm; the conic is what the norm looks like when the codeword does not descend.

**A41.2 As stated in 6.2 it is false; with its discriminant it is (Core₂) verbatim** `[P]` `⟨any⟩`. A conic `Y^2 − 2Q_1Y + Q_2` with
`\deg Q_1 ≤ (N−M)/2`, `\deg Q_2 ≤ N − M` and no other constraint passes through the word at **any** `N − M + 1` points of the half polygon:
choose `Q_1`, interpolate `Q_2`. Since `N − M + 1 ≥ N/2 + M/2 + 2` as soon as `N ≥ 3M + 2`, the bold sentence of 6.2 cannot be true
without the condition **`Q_1^2 − Q_2 = w'·(\text{a square})`**. With it the parameters are those of `c` and the statement is (Core₂).
So the conic form adds no constraint; what it adds is the norm structure of A41.1 and the reading of the discriminant:
on a single class the word selects a square root of `w'`, `z = (ρ' − C_e)/g`.

## A42. The idea, what it rests on, what would refute it; fences

**The idea** `[D]`. Work on the agreement side, where the unknown is the short cofactor `H` and the certificate is three
congruences, one of them `γ`-free with `\{2\}`-unit values (A38). A codeword that is not even is a free orbit of `M` codewords
(A40.1), its defect is carried by a pair-free set `A_s` whose product with `H` is even at `0`, on the fibre and at `∞` (A39.2),
and every symmetry of the list moves `A` by nothing or by more than `a` points (A40.4).
> **(Three-place)** `[C]` `⟨0⟩`, parametric in `(n, M, e, j, γ)`, `M ≥ 4`: *if `F = P_AH` satisfies (0), (x), (∞) with `\lvert A\rvert ≥ N+1`, `A ⊂ μ_n`,
> then `A = −A` and `H` is even.* It is (Core₂) word for word.
*First lemma I would attack:* **(Three-place) for codewords fixed by a reflection**, on the twist-condition lines — the
`M/2 − 1` residual conditions of A40.3 — because it is the only known mechanism that produces non-even codewords (at `M = 2`),
it is a statement on mirror pairs where Lemma M's clause (ii) and core note §13 apply, and its failure would refute (Core₂).
*Rests on:* A38–A40, Lemma U, the phase law. *Refuted by:* a reflection-fixed close codeword at `M ≥ 4` that is not even —
first conductors `(64, 4)`, `(64, 8)`; or, for the list route, a line at large `M` with a free deck orbit.
*Not found:* a proof of (Core₂) or of (Three-place) in any case beyond the strata; a list bound; a reason for failure at an
uncomputed conductor.

**Fences.** `[P]` `⟨any⟩`: A38.1, A39.1–A39.3 (the Lemma U reading in A39.2 is `⟨0⟩`), A40.1, A40.3, A40.4(a), A41. `[P]` `⟨0⟩`: A38.2, A40.2.
`[P]` given (H): A40.4(b). `[C]`: (Three-place). `[D]`: A42. Nothing here bounds anything at the prize parameters.
**Open: step 0, (Core₂) `=` (Three-place), (H), (Toric-cross), (K)/(O3). The prize is not proved.**

---

## A43. Master plan, section 7 (2026-09-27) — feedback `[D]` unless tagged

*Read: `notes/MASTER_PLAN_20260927.md` §7 only. Nothing computed.* **The prize is not proved.**

**A43.1 Case distinctions still hidden in §7.**
- *"which reflections exist (`2θ = 0`)"* is a case in `θ`. Mechanism: inversion through the folded point always acts, on the
  family of lines over that point, by `θ ↦ −θ` with the lists carried along; the mirror is the same inversion composed with
  conjugation and sends the list of `γ` to the list of `ζ^{−θ}\barγ` (A40.2) `[P]` `⟨0⟩`. "Exists" means "fixes the line". One
  statement: *the holomorph acts on (line, list), `θ ↦ ±kθ`; a line is acted on by its stabiliser.*
- *Conjecture I, "where the deck group has order two it says nothing"* is the case `M = 2` in words. Replaced by A43.2.
- *Conjecture IV, "in excess on the line with [reflections]"* is a case in the line. Mechanism: `s` is counted after the
  stabiliser of the **line** has acted on the set, not only the symmetries of the set (Lane C's horizon accidents).
- *7.3, "the horizon of four points"* and *7.4.3, "at least four rotations"* are counts, acceptable as base and as corollary.

**A43.2 Conjecture I is the right uniform statement; the bit is the real character** `[P]` for the mechanism on transparent
sets, `[C]` for certificates, `⟨0⟩`. A deep hole lies on a mirror axis of the polygon, so distances from it see the polygon
only modulo the reflection in that axis (Lemma U: the profile is unsigned). The reflection sends the character `k` of the deck
group to `−k`. Comparing the deep holes of one fibre kills every character with `k ≠ −k` (A30.2, the step `ω^{−k} ≠ ω^{−2k}`) and
cannot kill the one with `k = −k`, the sign character `u_t ↦ (−1)^t`; that is clause (ii), at frequency `M/2`.
> **The one bit is the unique non-trivial real character of the deck group; it is the function `u_t ↦ u_t^{M/2}/\sqrt x`, i.e. the
> choice of square root of the folded point.** The plan's proposal and the mirror clause of Lemma M are the same object.
Where the deck group has order two the sign character is the whole group, so nothing is killed: no case is needed. What is
proved is this for sets whose bulk has constant modulus on the fibre (A30.3(a)); for certificates the ends intervene and it is
Conjecture I. Two fences to state with it: the hole-blind certificates are outside it, and the fold needs the twist to stay
in its class at each level.

**A43.3 Conjecture II names the residue, not the mechanism.** "An identity between two single roots of unity" is what is
left on the known strata (the pin). The equations themselves are not binomial: the base condition of a sub-period stratum
is a level-`2` certificate, whose residual is `\tanh(Σ\operatorname{artanh}s_i) = Σs_i` (A34.1, core note §13), and the equality of two parameters
on the free stratum is a ratio of chord products over two-term sums. The mechanism is **matching**: a sum of roots of unity
vanishes only term against antipodal term, a chord product equals another only chord against chord.
> **Conjecture II, restated** `[C]` `⟨0⟩`: *every equation of a certificate is satisfied by matching; what matching leaves is a
> binomial.* To be fenced at the base of the tower: at level `2`, rung `2`, one angle equation is left and the dense cores are
> not known to me to be matched.

**A43.4 Add, strike.** Add **(HB)** as a conjecture beside I (no close element with a pole at a hole), since I does not
cover it. Add nothing on list length: a uniform bound below the order of the deck group is false at `(32, 4)` (lists of `6`).
Strike nothing. Conjecture III's second clause (eigenspace of the linear stabiliser) I cannot judge; it is Lane G's.
**The prize is not proved.**

---

## Round 8 (2026-09-27) — A44–A47: the list as a set with a dihedral action; Conjecture I says the action is abelian; the fold computes its character; attack on the fibre uncertainty principle

*Fresh-eyes round, discussion file §8. Vantage: representation theory. Symbolic only, nothing computed. Notation of rounds 5–7;
`L(γ) = L_{(n,M)}(γ)` is the list of close codewords of `γ` (radius `N − 1`, **no holes imposed**); `C = ⊕_{q∈ℤ/M}C_q` the code split into
phases, `C_q = z^q·F[z^M] ∩ C`; `D` the dihedral group of order `2M` of the deep-hole fibre (the deck rotations, and the reflections
`z ↦ κ/z`, `κ^M = x^2`). `[D]` unless tagged.* **The prize is not proved. Conjecture I was not proved here.**

## A44. The idea: inertia

**A44.1 The name of the problem.** *Which constituents of a representation can a vector carry that is close to a vector fixed by
the group?* Here: the word is fixed by the deck group; the code is a module of the deck group; a close codeword has
components in the phases `C_q`; which `q` can be active.

**A44.2 The structure** `[P]`. (a) `⟨any⟩`, on the lines with `2θ = 0`: `D` acts linearly on `C` and on every list (A40.3). `⟨0⟩`, on every
line: the mirror acts on the lists where the phase law holds (A40.2), antilinearly, and with the deck group generates the same
dihedral group. (b) Reflection and mirror send `C_q` to `C_{−q}` (the mirror pairs the coefficient `k` with `N − M − k ≡ −k \pmod M`).
(c) The inertia group in `D` of the character `q` of the rotations is `D` iff `q = −q`, i.e. **`q ∈ \{0, M/2\}`**, the two real characters;
otherwise it is the rotation group, and `C_q ⊕ C_{−q}` is induced, of degree two. (d) **`[D, D] = μ_{M/2}`**: the commutator of a reflection
and the rotation `ω` is `ω^{±2}`; the abelianisation of `D` is a four-group, one bit of rotation and one of reflection.

**A44.3 The statement.**
> **Conjecture I, inertia form** `[C]` `⟨0⟩`: *the symmetry group of the word acts on every list through its abelianisation;
> equivalently every active phase of a close codeword has full inertia group; equivalently a close codeword has no induced
> constituent.*
It is Conjecture I word for word (stabiliser `⊇ μ_{M/2} = [D,D]`), and it has no case in it: where the deck group has order two `D` is
a four-group, already abelian, and the statement is empty. **The one lost bit is the rotation bit of the abelianisation.**

**A44.4 The analogue.** Clifford's theorem for the normal subgroup of rotations in `D`: a constituent of a `D`-module either
*extends* a character of the rotations (full inertia, degree one) or is *induced* from one (degree two). The claim is
"close `⟹` extended". *The symmetry:* `D`. *The induction:* the chain `μ_2 ⊂ μ_4 ⊂ ⋯ ⊂ μ_M`, one index-two step at a time, run by the fold:
by the fold lemma (R20.5) `[P]` `⟨any⟩`
> **the codewords of `L_{(n,M)}(γ)` fixed by `μ_P` are the list `L_{(n/P, M/P)}(γ)` of the same horizon pencil** (`c = c'(z^P)`),
so the permutation character of the deck group on the list is `π(g) = \lvert L_{(n/P,M/P)}(γ)\rvert` for `g` of order `P`: **the character of the
list is the sequence of list lengths down the tower.** Evenness strips the lowest binary digit of the phase index, the fold
moves to the next digit, and what is never stripped is the top digit.

## A45. What it predicts at `n = 32`

**A45.1 Tower invariance** `[C]`, one direction `[P]`. Conjecture I `⟺` `π` is constant on `μ_{M/2}` `⟺`
> *for every `γ`, `c' ↦ c'(z^{M/2})` is a bijection `L_{(2n',2)}(γ) → L_{(n,M)}(γ)`: over a fixed horizon, folded point and twist, the list of each
> `γ`, its length, and `\#\mathrm{Bad}` at rung `M` do not depend on the level `M ≥ 2`.*
Injectivity and "close" are `[P]` (fold lemma). **Test by counting only:** the hole-free lists of the line `(32, 4; x, ζ^j)` against
those of `(16, 2; x, ζ^j)`, both over `μ_8`: same set of `γ`, same histogram of list lengths, and the core table of §90.4 row by row,
`(\lvert E\rvert, \mathrm{defect}_4, 0)` at `(32,4)` against `(\lvert E\rvert/2, \mathrm{defect}_2)` at `(16,2)` — in particular the cores `(12,12,0)` and `(14,10,0)` must be the lifts of
level-`2` cores with `6` and `7` errors. One `γ` with a longer list at `(32,4)` refutes Conjecture I; one with a shorter list refutes
the fold lemma or a harness. *Caveat:* the published tables are for lines with holes, which break the deck symmetry; the test
needs the lists of the word itself.

**A45.2 Orbit shapes** `[P]` given Conjecture I, group theory. Every list is a set with an action of the four-group: its
length is `f_1 + 2f_2 + 4f_4`. A codeword in `F[z^M]` fixed by one reflection is fixed by all `M`; a codeword in `F[z^{M/2}] ∖ F[z^M]` fixed by a
reflection is fixed by exactly one of the two classes of reflections (the two classes differ by the rotation `ω`). *Consistent
with what is banked:* core note §6 (`o026dw`, `M = 4`, sets on the line): the periodic mirror certificates number `67` for every
lift, the six-pair ones `8` for each odd lift and `0` for the middle lift `[T]`. *Would refute:* a list containing one orbit of
length `M` or `2M` (`M ≥ 4`); a period-`M/2` set fixed by reflections of both classes.

## A46. The mechanism of the bit, in this language `[P]` for the facts, `[C]` for the link

`(D, ⟨ρ_t⟩)`, `ρ_t` the reflection in the diameter through the deep hole `u_t`, is a Gelfand pair. The distance from `u_t` to a polygon
point is `ρ_t`-invariant, so a chord product from `u_t` is a function of the set modulo `ρ_t`; Lemma U says it is a *faithful* function
of it. The spherical functions of the pair on the fibre are `\cos(2πqt/M)`, indexed by the pairs `\{q, −q\}`; those that are
characters of the fibre are `q ∈ \{0, M/2\}`. Comparing the deep holes of one fibre (Lemma M) removes every spherical component
that is not a character and leaves the sign character, which is `u_t ↦ u_t^{M/2}/\sqrt x` (A43.2). So in the multiplicative data the
bit is *the part of the spherical transform that is multiplicative*. This is proved for sets of constant bulk modulus on
the fibre (A30.3(a)) and conjectured for certificates, where the ends intervene.

## A47. Attack on 8.3 (the uncertainty principle on a fibre)

1. `[P]` `⟨any⟩` *It is field-free* (in the cyclic case it is the BCH bound: a function with `s` non-zero values has no `s` consecutive
   zero Fourier coefficients). By the barrier it cannot give Conjecture I alone. 8.3 says so; agreed.
2. `[P]` `⟨any⟩` *Its equality cases are the cosets of every subgroup, not of the subgroup of index two.* Four active phases
   `\{0, M/4, M/2, 3M/4\}` allow a fibre function vanishing on three of the four cosets of `μ_{M/4}`: agreement `3M/4` on every active fibre,
   with a codeword in `F[z^{M/4}]` that is not in `F[z^{M/2}]`. **The extremal configuration of the principle is a counterexample shape to
   Conjecture I.** So the fibre does not know the bit; the principle predicts "errors are cosets in each fibre", at every
   period.
3. `[P]` `⟨any⟩`, `\mathrm{char} ≠ 2` *The sentence on "more than half" is reversed.* A non-zero fibre function with at most **three** active
   phases vanishes on at most `M/2` points. *Proof.* Split `g = g_e + g_o` by the parity of the phase index; `g(t + M/2) = g_e(t) − g_o(t)`, so
   `t` and `t + M/2` are both zeros only if `g_e(t) = g_o(t) = 0`. With phases of both parities one part is a single term and never
   vanishes; with one parity, shift the indices to even and pass to `ℤ/(M/2)` with the same number of phases. ∎ Agreement on more
   than half of a fibre, short of all of it, needs at least four active phases and common zeros of the even and the odd
   part — the pairs and singles of (Core₂), fibre by fibre.
4. `[D]` *What the fibre does give, and where the bit must come from.* If a fibre has its errors on one coset of `μ_{M/P}`, the
   active phases on it are proportional to the powers of one `P`-th root `t_0(y)` of the horizon point: the ratios of consecutive
   active phases are **a section of the fold over the horizon points used**. At `P = 2` the section is
   `(ρ_γ(y) − c_0(y))/c_{M/2}(y)`, and it contains the word, which has its pole at the folded point; at `P = 4` three of the four relations
   are between phases of the codeword alone, rational functions of degree `≤ m' − 1` whose fourth power is `y` on the points used.
   > `[C]` `⟨0⟩` *A rational function of degree `≤ m' − 1` is a `P`-th root of `y` on at most `2m'−2` points of the horizon for `P ≥ 4`; for
   > `P = 2` the word supplies the section.* The degree count alone does not prove it (the horizon has `2m'+2 < 4m'−3` points).
   This is the plan's "two square roots of the folded point" as a statement to test: it is a statement on the horizon, not on
   the fibre. No proof was found.

**Fences.** `[P]`: A44.2, the fold character in A44.4, the injective half of A45.1, A45.2 given Conjecture I, the facts of A46,
A47.1–A47.3. `[C]`: Conjecture I (inertia form), tower invariance, the link in A46, A47.4. Nothing here bounds anything at the
prize parameters. **Open: step 0, Conjecture I `=` (Core₂) at every level, (HB), (K)/(O3). The prize is not proved.**

## A48. Most promising ideas and directions (ranked; `[D]` unless tagged)

**1. Chord rigidity on the agreement side — the certificate without `γ`.**
 (a) `[C]` `⟨0⟩`: *the short cofactor `H` of a certificate (`P_AH = \mathrm{Den}·c − \mathrm{Num}`, `\deg H ≤ 2M−1`) takes on the deep-hole fibre the values of a product
 of at most `2M − 1` chords, up to one constant per square root of the folded point.* With Lemma M `[P]` this is Conjecture I. What is
 `[P]`: `P_A(u_t)H(u_t) = −2x` for every `t`, free of `γ` and of the codeword (A38); Lemma U, Lemma M (A30).
 (b) *Mechanism:* a deep hole lies on a mirror axis of the polygon, so its chords see the polygon modulo one reflection; the
 rotations of the fibre compare the deep holes and remove every character of the deck group that the reflection moves; the
 real character stays. One symmetry (the reflection through a deep hole), one rotation group, no parameter.
 (c) *Tomorrow:* for a codeword fixed by one reflection, write the Cayley identity of A39.2 on mirror pairs and show that the
 residual equations force the single part `A_s` to be empty; under-used so far: Lemma M's sub-fibre variant (A30.2(a)), which is
 the statement Lane C's base case asks for.
 (d) *Confirms:* on every certificate at `(32, 4)` the distance profiles of `A` from `u_t` and `u_{t+2}` differ in at most `4M − 2` places.
 *Refutes:* one characteristic-zero certificate where they differ in more; first new conductors `(64, 4)`, `(64, 8)`.

**2. Tower invariance — the list has an abelian action, and the fold computes its character** (A44–A45).
 (a) `[C]` `⟨0⟩`, one direction `[P]` `⟨any⟩`: *over a fixed horizon, folded point and twist, the list of every `γ` is the same at every level
 `M ≥ 2`, by `c' ↦ c'(z^{M/2})`.* Equivalent to Conjecture I.
 (b) *Mechanism:* the symmetry group of the word is dihedral and acts on each list; the fold is the passage to the fixed points
 of a rotation subgroup, one index-two step at a time; the claim is that the commutator subgroup acts trivially, so only the
 abelianisation — one rotation bit, one reflection bit — is seen.
 (c) *Tomorrow:* produce the hole-free lists of `(16, 2; x, ζ^j)` and `(32, 4; x, ζ^j)` from the existing engine and compare them `γ` by `γ`.
 (d) *Confirms:* equal sets of `γ`, equal histograms, matching core tables. *Refutes:* one `γ` with a longer list at `(32, 4)`. It is a
 test by counting, available now, and it is the only test of Conjecture I that does not look at a codeword.

**3. The crossing lemma — what a family of certificates can move** (A35).
 (a) `[P]` `⟨any⟩` under frozen ends, `[C]` `⟨any⟩` in general (Toric-cross): *on a one-parameter family of certificates, whenever a moving point
 crosses a deep hole the whole fibre is occupied; the moving set is a union of cosets moving rigidly.*
 (b) *Mechanism:* a rotation in time. The minors are identities along the family, so the crossing divisors of the deep holes of one
 fibre agree up to the divisor of the ends; the deck rotation carries one crossing to the next. Field-free.
 (c) *Tomorrow:* two weight classes with frozen ends; then bound the divisor of the ends by the weight of the angular sum.
 (d) *Confirms:* every stratum of the census is a family of this kind (it is, on the known strata). *Refutes:* a family through a
 certificate at `(32, 4)` whose moving set is not a union of cosets up to `2M − 2` points — a solution family of core note §13's residual
 equation off the pole.

*Not ranked, to be kept:* the sections of the fold over the horizon (A47.4) as the horizon-side form of the bit.
**None of the three is proved. The prize is not proved.**

<!-- END -->
