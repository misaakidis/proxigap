# LANE G — geometry / topology: general lines, the monodromy of the fold, (D′)/(Sym), (L) with holes

*Lane file; rules in `notes/lanes/README.md`. Symbolic only; nothing was computed or enumerated. Tags `[P] [T] [M] [C] [D] [X]`,
field tags `⟨any⟩ ⟨0⟩ ⟨r⟩`. Sources: "the note" `=` `notes/THE_ORTHOCENTRE_THEOREM_20260918.md`, "chain note" `=`
`notes/THE_PROOF_CHAIN_20260920.md`, O026, NS1001. Conventions of the chain note §0 (two periods; here `M = M_h`;
`n' = n/M`, `k' = N/M`; one-functional locator convention of §205).* **The prize is not proved.**

## State of the lane (keep current)

*Round 1 (2026-09-20).*
- **Proved** `⟨any⟩`: G2 (census of split locators on a hypersurface of degree `D`: `≤ \binom{n'}{m} − \binom{n'−D}{m}`; on a flat of
  codimension `c`: `≤ \binom{n'−c}{m−c}`; both sharp; removes the characteristic hypothesis of O026 §147(a)); G3 (global quantitative
  rank-one lemma: more than `1.512\,C_1` clique-union certificates force carrier `×` envelope modulo the code; the kernel scroll fills
  `ℙ^{ν−1}` iff rank one); G4 (rank-one lemma at a hole: more than `0.740\,C_1` parameters with hole `x_0` force carrier `×` envelope
  off `C_{y_0}∖x_0`, with `c(x_0) = 0`); G5 (two rich holes in distinct cliques `⟹` globally rank one); G6 (directions at the folded
  level: every transversal flat is `K_0 ⊕ (≤ 2)`; envelope rank `e`; one direction carries `≤ \binom{n'−e+2}{m−e+2}` certificates;
  the factorisation `K → F^e → F^M`); G8 (setwise rotation-invariant lines: one mode or empty clique layer).
- **Proved** `⟨0⟩`: G9 (lines over `ℚ(μ_{n'})`: holes come in Galois orbits `x_0μ_{M/2^v}`; certificates with fewer than `2M/n'` holes
  have all holes in the clique over `1`, hence `≤ C_1` parameters).
- **Precision on the chain note** T3(c): the index-`0` block is *not* discardable at rung `M+1` (null clique unions with a non-null
  hole are certificates; G7). Formula `C_1 = \binom{n'−1}{k'−2}` is the rate-½ form of `\binom{n'−1}{k'+1}` (G1).
- **Formulated**: (D′) as a statement about the bundle (G8.4): *constant image line on a coordinate flat*, carry-free gauge.
- **G12** `[D]`/`[C]`: insight and directions (opinion): the danger is the twisted layer (superposition of forced twists), not the clique
  layer; promising route `=` link dichotomy `+` propagation of the direction `+` flat census; three ranks `(ρ_L; μ, k)`, `μ = k` on cores expected.
  `[X]` *on "`μ = k` on cores": **false**, note §212 — counterexamples `(μ,k) = (63,1)` (general line, full-rank burst with periodic locator)
  and `(2,4)` (comb line at depth two). What survives: same depth, `μ ≤ p−e`, `k ≤ e`, `μ+k ≤ p`, `μ = k = 2` exactly at depth one.*
- **Open, sharpest form (round 1)**: (D-fold) of G6.5 / G10 — concentration of directions for the `M × e` carrier pencil; equivalently the census
  of split points on a cone over a scroll with `Σε_i ≥ 2` (first case: rank-4 Segre quadric `=` O026's (IB′)-type incidence; conic `=` rung two
  on the quotient). *(Still open; superseded as the lane's头line target by (D′₂-dom), below.)*

*Round 2 (2026-09-20) — verification only, after note §211–§224. No new derivations; the fold test of §222–§223 was run twice on
everything claimed here, and nothing in G13–G14 is claimed as new.*
- **What §211–§224 change for this lane `[D]`.** (i) **Three ranks** `ρ_L, μ, k` are now the official grading (§211.1) and **(D′) is
  `ρ_L ≡ 1` on a coordinate flat**, not "`μ = 1`" — G12.3(b) integrated, `[X]` on §210.1. (ii) `[X]` *`μ = k` on cores is false* (above):
  (Rank-core) and the twist half of (D′) are **two** theorems, so this lane's route to (D′₂) can no longer borrow the error side.
  (iii) **G2.2 is the list-size theorem of interleaved decoding** (§211.2: `≤ \binom{n'−ρ_L}{m−ρ_L}`, sharp; `C_1` `=` the list size of a
  rank-one burst), and G1.2's `2.03\,C_1` is **step III of the whole proof** (§217.1: the main term is free for every line, no inverse
  theorem needed; what is missing is only an upper bound `≤ 11.2\,C_1` on non-periodic cores). (iv) The lane's census is finite geometry:
  *the points of a line of `ℙ^{63}` on the secant hyperplanes of `128` points of a rational normal curve* (§211.3, §215.1); deep holes are
  the points on **no** secant hyperplane (§213.3), and Segre-type arc rigidity is the finite-geometry cousin of "a rich line is a fold".
  (v) The symmetry is the critical subgroup `H^* = μ_{8192}`, `δ^* = \tfrac12 − \tfrac1{128} − 2^{-20}` (§216): the clique layer is the
  *free, symmetric* term; the **broken** part (twists, hubs, superpositions) is exactly what this lane must bound.
  (vi) New machinery this lane should now use, all `⟨0⟩` and all on the archimedean face: flatness `=` rank two at a virtual clique
  (§219.1), the even-arc lemma (§219.3), the arc law `Σ_sz^{δ(s)}Ψ_s = 0` (§220), the depth law `v_u(1_A) ≥ M−2^t ⟺ μ_{M/2^t}`-invariance
  and the carry cocycle (§221), the `L^2`/Sidon identities (§224). *Discipline (§223): run the fold test twice — through the fold (row
  space, blocks, conductor `h`) and through the place (NS1003 §32/§47/§48).*
- **Verified this round (G13) `[P]`:** **Theorem R^{rel}** (§222.1, proof at §206.3) — statement true; the degree count is correct **only
  with the trivial factor divided out** (`x·(\text{degree} ≤ 2m−2)`, as §206.3 writes it; **§222.1's restatement drops the `x·` and is off
  by one**, and with `2m−1` the threshold `p ≥ 2k` fails for every `k ≥ 2`); the descent is complete but rests on three unnamed steps;
  "any field" is safe exactly under **`\mathrm{char}\,F ∤ M`** (characteristic `2` with `M` a `2`-power is *vacuous*, not false), and
  separability is automatic from the existence of one full fibre.
- **Pending integration, still not marked (G7 → G14.1):** the index-`0` block is **not** discardable at rung `M+1`; the exact sentence for
  chain note T3(c) is in **G14.1**.
- **Open, sharpest form (round 2)**: **(D′₂-dom)** — the domination lemma of **G14.2**: the number of *forced twists* of a line does not
  grow with its envelope rank `e`, so the twisted layer of every line is dominated by a comb line's and Step B stays a comb-line quantity.

---

## G1. Setting: the folded pencil on locators, the hole lemma, and the unit `C_1` `[P]` `⟨any⟩`

*Corpus: note §199.3–4 and chain note T3 (interleaving, kernel scroll), M5 (`δ_J ↔` split locators), NS1001 §11–§13 (divided
differences, quotient criterion). What is added here is only the explicit form of the error polynomial (item 3) on which G4 rests.*

**1. Spaces.** `Q := F^{μ_{n'}}/F[Y]_{<k'}` (envelopes modulo the folded code), `ν := \dim Q = n' − k'`, `m := ν − 1`. For
`V ∈ K := F[Y]_{≤m}` put `φ_V(g) := \frac1{n'}Σ_{y∈μ_{n'}}g(y)\,y\,V(y)`; since `Σ_yy^{j} = 0` for `0 < j < n'`, `φ_V` kills
`F[Y]_{<k'}`, and `V ↦ φ_V` is an isomorphism `K ≅ Q^*`. For a `(k'+1)`-set `J'` with complement `I` (`|I| = m`):
`δ_{J'} = φ_{V_I}` (M5: `1/V_{J'}'(y) = yV_I(y)/n'`). **Certificates of the clique layer are indexed by the `m`-subsets `I` of
labels — the disagreeing cliques — through their split locators `V_I ∈ K`.** The sub-space `K^{(1)} := F[Y]_{≤m−1} ⊂ K` is the
space of functionals that kill `F[Y]_{≤k'}`: `φ_{V_{I∖y}} = δ_{J'∪y}`, the divided difference of order `k'+1`. For a label `y`,
`H_y := \{V ∈ K : V(y) = 0\} = (Y−y)K^{(1)}`, and for a label set `Y_0`, `H_{Y_0} := V_{Y_0}·F[Y]_{≤m−|Y_0|}`: the functionals that do
not see the cliques over `Y_0`. A functional on `H_{Y_0}` is a function on `μ_{n'}∖Y_0` modulo the punctured code.

**2. The pencil.** A line `(u,w)` is two tensors `\hat u, \hat w ∈ F^M⊗Q` (`u = Σ_{k<M}X^k\hat u_k(X^M)`), i.e. two maps
`\hat U, \hat W : K → F^M`, `(\hat UV)_k = φ_V(\hat u_k)`; `P(γ) := \hat U + γ\hat W`; `K_0 := \ker\hat U ∩ \ker\hat W`. `I` is a
*clique-union certificate* of `γ` iff `P(γ)V_I = 0` and `V_I ∉ K_0`; a *null* set iff `V_I ∈ K_0` (both words are codewords on
`π^{-1}(J')`). Every `I` is a certificate of at most one `γ`. **Trivial bound `[P]`:** for *every* line the number of bad `γ` (at any
rung `≥ M`) that have a certificate containing `k'+1` full cliques of `μ_M` and a non-null clique part is
`≤ \binom{n'}{k'+1} = \frac{n'}{m}C_1` (`= 2.03\,C_1` at the prize) — the figure of chain note T2 for one carrier holds for all lines.

**3. Hole lemma `[P]`.** Let `P(γ)V_I = 0` and let `p_k` (degree `< k'`) interpolate row `k` of `f = u + γw` on `J'`. For `y ∈ I`
Newton's remainder gives `\hat f_k(y) − p_k(y) = V_{J'}(y)·\hat f_k[J'∪y]`, hence
> **`E_y^γ(X) = V_{J'}(y)·Σ_{k<M}X^k\big(P(γ)V_{I∖y}\big)_k`** — *the error polynomial of the disagreeing clique over `y` is the
> image under `P(γ)` of the Lagrange element `V_I/(Y−y) ∈ K^{(1)}`; `x_0 ∈ C_y` is a hole iff `\mathrm{ev}_{x_0}·P(γ)V_{I∖y} = 0`,
> `\mathrm{ev}_{x_0} := (x_0^k)_{k<M}`.*

Since `\{V_I/(Y−y)\}_{y∈I}` is a basis of `K^{(1)}`, **the span of the error polynomials of a certificate is `P(γ)K^{(1)}`**: its
dimension is `\mathrm{rank}\,P(γ)|_{K^{(1)}}` (the dual object of §205's certificate matrix `𝐑_T`; §205.7's `E_y^γR_y = 0` in `A_y`).
Note `P(γ)[YG] = yP(γ)[G]` for `G = V_{I∖y}`.

**4. The unit.** In rank one (`\hat U = c⊗λ_1`, `\hat W = c⊗λ_2`) item 3 gives `E_y^γ ∝ c` for every `y, γ`: holes `=` polygon roots
of `c` (chain note T3(b)). One root `x_0` over `y_0`: certificates `= \{I ∋ y_0\}`, the split points of `H_{y_0}`:
**`C_1 = \binom{n'−1}{m−1} = \binom{n'−1}{k'+1}`**. `[D]` The chain note's `\binom{n'−1}{k'−2}` is the same number only at rate ½
(`n' = 2k'`); the parametric form is `\binom{n'−1}{k'+1}`. *`C_1` is the number of split locators on an evaluation hyperplane* — and G2
shows it is the maximum over all hyperplanes.

## G2. Two counting lemmas for split locators: hypersurfaces and flats `[P]` `⟨any⟩`

*Corpus: O026 §147(a) (no non-zero form of degree `D` vanishes on all `m`-subset locators of an `(m+D)`-set; characteristic `> D`;
used there only as a Turán-type statement, "useless at `m = 60`"), O026 §169(a) (shift recursion for one functional). The two
quantitative statements below were not found. `Ω ⊂ F` is any set of `n'` labels (no group structure is used).*

**Lemma G2.1 (hypersurface census).** *Let `Q ≠ 0` be a form of degree `D` on `K = F[Y]_{≤m}`. Then `Q(V_I) ≠ 0` for at least
`\binom{n'−D}{m}` of the `m`-subsets `I ⊂ Ω`; i.e. `Q` contains at most `\binom{n'}{m} − \binom{n'−D}{m}` split locators. Equality holds
for `Q = ∏_{j≤D}\mathrm{ev}_{y_j}` (distinct labels).* *Proof.* `F(y_1,…,y_m) := Q(V_{\{y_i\}})` is a polynomial of degree `≤ D` in each
variable (the coefficients of `V_I` are multi-affine), and `F ≢ 0` (dehomogenise `Q` at the leading coefficient; the `e_j` are
algebraically independent). Claim: *any* non-zero polynomial of degree `≤ D` in each of `m` variables is `≠ 0` on at least `∏_{i<m}(n'−D−i)` ordered `m`-tuples of distinct labels. Induction on `m`:
write `F = Σ_{j≤D}F_j(y_1..y_{m−1})y_m^j`, pick `F_{j^*} ≢ 0`; it is non-zero on `≥ ∏_{i<m−1}(n'−D−i)` distinct `(m−1)`-tuples, and for
each of them `F(y_1..y_{m−1},·)` is a non-zero polynomial of degree `≤ D`, so at least `n'−(m−1)−D` of the `n'−(m−1)` admissible
`y_m` are not roots. Divide by `m!`. ∎ *Consequence:* with `n' = m + D` the count is `≥ 1` — **O026 §147(a)'s vanishing statement holds
in every characteristic** (its basis statement still needs `D!` invertible).

**Lemma G2.2 (flat census).** *A linear subspace `Σ ⊂ K` of codimension `c` contains at most `\binom{n'−c}{m−c}` split locators;
equality for `Σ = H_{Y_0}`, `|Y_0| = c`.* *Proof.* Induction on `m`, all `c` at once (`m = 0`, and `c = m+1`, are trivial). Each split
point `V_I ∈ Σ` is counted `m` times in `Σ_{y∈Ω}Z(Σ_y)`, `Σ_y := \{G ∈ F[Y]_{≤m−1} : (Y−y)G ∈ Σ\}` (labels `Ω∖y`), and `Σ_y` has
codimension `c−1` if `\mathrm{ev}_y ∈ Σ^⊥` and `c` otherwise. At most `c` labels have `\mathrm{ev}_y ∈ Σ^⊥` (distinct evaluations are
independent on `K` up to `m+1` of them). By induction `m·Z(Σ) ≤ c\binom{n'−c}{m−c} + (n'−c)\binom{n'−1−c}{m−1−c} = m\binom{n'−c}{m−c}`. ∎

`[D]` Units at the prize (`n' = 128`, `m = 63`): hyperplane `C_1`; quadric `C_1(1 + \frac{65}{127}) = 1.512\,C_1`; all
`\binom{128}{63} = 2.032\,C_1`; flat of codimension `c`: `≤ ∏_{i<c}\frac{63−i}{128−i}·2.032\,C_1 < 2^{1−c}C_1·1.02`. Inside `H_{y_0}`
(`n'−1`, `m−1`): quadric `\binom{n'−1}{m−1} − \binom{n'−3}{m−1} = \big(1 − \frac{(k'+1)k'}{(n'−1)(n'−2)}\big)C_1 = 0.740\,C_1`.

## G3. The global quantitative rank-one lemma: the kernel scroll fills `ℙ^{ν−1}` iff the line is carrier `×` envelope `[P]` `⟨any⟩`

*Corpus: rank-one lemma O026 §124(a), note §190.2 (quadric-dense flats); quadric-density of full classes O026 §124(c), §147. Those are
"all certificates of a class present `⟹` rank one". What is new is the count: how many certificates suffice.*

**Theorem G3.** *Let `(u,w)` be any line, `𝒞` the set of `m`-subsets `I` with `\hat UV_I ∥ \hat WV_I` (clique-union certificates and
null sets). If `|𝒞| > \binom{n'}{m} − \binom{n'−2}{m}` (`= 1.512\,C_1` at the prize; the maximum possible is `2.032\,C_1`), then one of:*
 (i) *`\hat U = μ\hat W` or `\hat W = 0` (at most one bad `γ` in this layer);*
 (ii) ***`\hat U = c⊗λ_1`, `\hat W = c⊗λ_2`: modulo one codeword each, `u = c(X)U(X^M)`, `w = c(X)W(X^M)`, `\deg c < M`.***
*Proof.* The `2×2` minors of `[\hat UV \mid \hat WV]` are quadrics on `K` vanishing on `𝒞`. By G2.1 (`D = 2`) they vanish identically,
so `\hat UV ∥ \hat WV` for every `V`; O026 §124(a) gives (i) or (ii); a functional `λ_i` on `K = Q^*` is an envelope modulo the folded
code. ∎

**Kronecker reading `[P]`.** Let `ε_1 ≤ … ≤ ε_κ` (`≥ 1`) be the column indices of `P` on `K/K_0`, `K_{\rm gen} := K_0 ⊕ K_ε` the span
of the generic kernels (all certificates outside the `≤ ν` eigenvalues of the regular part lie in it). The scroll
`S = ⋃_γℙ\ker P(γ)` is a cone with vertex `ℙ(K_0)` over a rational normal scroll; `\dim S = \dim K_0 + κ`,
`\dim ℙ(K_{\rm gen}) = \dim K_0 + Σ(ε_i+1) − 1`, so
> **`\mathrm{codim}(S ⊂ ℙK_{\rm gen}) = Σε_i − 1`: the scroll is *linear* iff `Σε_i = 1` iff `P|_{K_{\rm gen}}` is rank one; it is a
> hypersurface iff `(ε) = (2)` (cone over a conic) or `(1,1)` (cone over `ℙ^1×ℙ^1`, a rank-4 quadric); otherwise codimension `≥ 2`.**

So (L) without holes is: *count split locators on a cone over a scroll with `Σε_i ≥ 2`*; G3 is the first bound (`0.744` of all
`m`-subsets, from one quadric), sharp for quadrics but presumably far from sharp for scrolls (G10).

## G4. The rank-one lemma at a hole `[P]` `⟨any⟩`

*The example first, because it fixes the statement.* **Junk on the unseen clique.** Take `u = c(X)U(X^M)`, `w = c(X)W(X^M)` with
`c(x_0) = 0`, and change both words arbitrarily on `C_{y_0}∖x_0`. No agreement set `π^{-1}(J') ∪ \{x_0\}`, `J' ∌ y_0`, meets the changed
points: all `C_1` certificates and parameters survive, but `P` is no longer rank one on `K` — only on `H_{y_0}`. *So rank one can be
forced only on the span of the certificate locators, and (D′) must be stated on coordinate flats `H_{Y_0}`.*

**Theorem G4.** *Fix `x_0 ∈ μ_n` over the label `y_0`. Suppose more than*
> **`\binom{n'−1}{k'+1} − \binom{n'−3}{k'−1} = \Big(1 − \frac{(k'+1)k'}{(n'−1)(n'−2)}\Big)C_1`** *(`= 0.740\,C_1` at the prize; toy `(16,8,2)`: `11` of `21`)*

*parameters `γ` are bad at the rung `M+1` through certificates `π^{-1}(J') ∪ \{x_0\}`, `J' ∌ y_0` (null clique parts allowed). Then
there are `c ∈ F[X]_{<M}` with **`c(x_0) = 0`** and functions `U, W` on `μ_{n'}∖y_0` such that, modulo one codeword each,*
> **`u = c(X)U(X^M)`, `w = c(X)W(X^M)` on `μ_n ∖ (C_{y_0}∖x_0)`, and `u(x_0) = w(x_0) = 0`.**
*Conversely every such line has all `J' ∌ y_0` with `(U[J'],W[J']) ≠ 0` as certificates with hole `x_0`.*

*Proof.* By G1.3 the certificates are the split `G = V_{I∖y_0} ∈ K^{(1)}` (labels `μ_{n'}∖y_0`, size `m−1`) in the kernel of the
augmented pencil `\tilde P(γ) : K^{(1)} → F^M ⊕ F`, `G ↦ \big(P(γ)[(Y−y_0)G],\ \mathrm{ev}_{x_0}·P(γ)[G]\big)`, not in its common
kernel. G2.1 in `K^{(1)}` and O026 §124(a): either at most one bad `γ`, or `\tilde U = \tilde c⊗λ_1`, `\tilde W = \tilde c⊗λ_2` with
`λ_1, λ_2` independent, `\tilde c = (c, c_M)`. If `c = 0` both words are codewords off `C_{y_0}` and `λ_i ∝ \mathrm{ev}_{y_0}`:
excluded. So `c ≠ 0`, and `P|_{H_{y_0}} = c⊗λ_γ` means `\hat u_k = c_kU_1 + p_k` on `μ_{n'}∖y_0` with `p_k` in the folded code (G1.1);
subtract the codeword `ΣX^kp_k(X^M)`. Now `Σ_kx_0^k\hat u_k = c(x_0)U_1` off `y_0` and `= u(x_0)` at `y_0`, so the last row gives,
for all `G ∈ K^{(1)}`, `φ_G(h_1) = 0` with
`h_1 := θ·U_1·1_{y≠y_0} + u(x_0)1_{y_0}`, `θ(Y) := c(x_0) − c_M(Y−y_0)`: **`h_1 ∈ F[Y]_{≤k'}`**, and likewise `h_2` for `w`. If
`θ ≠ 0`, then `(Y−y_0)U_i = (Y−y_0)h_i/θ` is, as a function on `μ_{n'}`, a polynomial of degree `≤ k'+1` (if `c_M = 0`), or a
polynomial of degree `≤ k'` plus a multiple of `1/(Y−y_1)` or of `1_{y_1}` (`y_1` the root of `θ`; for `y_1 = y_0` plus a multiple of
`1_{y_0}`); in each case `λ_i(G) = φ_G((Y−y_0)U_i)` is a multiple of one fixed functional, so `λ_1 ∝ λ_2` — excluded. Hence `θ = 0`:
`c(x_0) = c_M = 0`, and `h_i = u_i(x_0)1_{y_0} ∈ F[Y]_{≤k'}` forces `u(x_0) = w(x_0) = 0`. The converse is T2. ∎

**Label form `[P]`.** The same proof without the last row: *if more than `0.740\,C_1` sets `I ∋ y_0` are certificates or null and at
least two parameters occur, then `P|_{H_{y_0}} = c⊗λ_γ`* — the line is carrier `×` envelope off `C_{y_0}`; its holes in `C_{y_0}` are
then of two kinds: roots `x` of `c` with `u(x) = w(x) = 0` (full family, all `J' ∌ y_0`), and points with `c(x) ≠ 0`, each of which
carries at most `0.740\,C_1` certificates, lying on one non-zero quadric `q_x = \det\begin{pmatrix}λ_1' & λ_2'\\ \tildeλ_1 & \tildeλ_2\end{pmatrix}`
of `K^{(1)}` (`U(y_0) := u(x)/c(x)`; two rung-one conditions, of orders `k'` and `k'+1`).

## G5. Two rich holes in distinct cliques force a global carrier `[P]` `⟨any⟩`

**Corollary G5.** *If two points `x_0, x_1` over distinct labels are each rich in the sense of G4 (`m ≥ 2`), then
`\hat U = c⊗λ_1`, `\hat W = c⊗λ_2` on all of `K`, with `c(x_0) = c(x_1) = 0`.* *Proof.* `P|_{H_{y_0}} = c_0⊗λ^0_γ`,
`P|_{H_{y_1}} = c_1⊗λ^1_γ`. On `H_{y_0y_1}` (a hyperplane of `H_{y_0}`): if `λ^0_γ` vanished there for all `γ`, then
`λ^0_1, λ^0_2 ∝ \mathrm{ev}_{y_1}|_{H_{y_0}}` would be proportional — excluded. So `c_0 ∝ c_1 =: c`, and `P(γ)` maps
`H_{y_0} + H_{y_1} = K` into `⟨c⟩`. ∎

**Summary of (a) `[P]`.** For the certificates "`k'+1` full cliques `+` a hole": every line has `≤ 2.032\,C_1` parameters (trivial,
G1.2), attained by one carrier with roots over `≥ k'+2` labels (T2); above `1.512\,C_1` the line *is* one carrier with two envelopes
(G3); a single hole with more than `0.740\,C_1` parameters forces carrier `×` envelope on everything the certificates see, with the
hole a root of the carrier (G4); two such holes in distinct cliques force it globally (G5). All of it over every field, `𝔽_r` included.
**Not reached:** lines all of whose holes are poor (`≤ 0.740\,C_1` each) and whose total is `≤ 1.512\,C_1` — see G6, G10.

## G6. Directions at the folded level: transversal flats are `K_0 ⊕ (≤ 2)`, the envelope rank, and the carrier pencil `[P]` `⟨any⟩` / `[C]`

*Corpus: directions and transversal flats `Σ_c` of the scroll, note §190.1; (D) "concentration of directions with small span", §190.6
`[C]`; §199.4 ("the object of small degree exists automatically in `ℙ^{63}`"). At the folded level the direction **is** a carrier
(`c_I ∈ ℙ(F^M) = ℙ(F[X]_{<M})`), and the span half of (D) is automatic; what follows makes the rest quantitative.*

**1. Transversal flats `[P]`.** For a certificate `I` let `c_I := [\hat WV_I]` (or `[\hat UV_I]`) and
`Σ_c := \{V : \hat UV, \hat WV ∈ ⟨c⟩\} ⊇ K_0`. The map `Σ_c/K_0 → F^2`, `V ↦ (\hat UV/c, \hat WV/c)`, is injective:
> **`\dim Σ_c/K_0 ≤ 2`.** Every split point of `Σ_c∖K_0` is a certificate; `γ` varies on `Σ_c` iff the dimension is `2`, and then
> `P|_{Σ_c} = c⊗λ_γ`. Distinct directions meet in `K_0`. In Kronecker terms the flats with varying `γ` form a `ℙ^{κ_1−1}`,
> `κ_1 = \#\{i : ε_i = 1\}` (kernel vectors of degree one, modulo `K_0`); a certificate with a component in a block `ε_i ≥ 2` has
> `Σ_c = K_0 ⊕ ⟨V_I⟩`: its direction carries one parameter.

**2. Envelope rank `[P]`.** `e := \mathrm{codim}\,K_0 = \dim\mathrm{span}\{\hat u_k, \hat w_k\} ⊂ Q`. Then
`u = Σ_{i≤e}a_i(X)U_i(X^M)`, `w = Σ_{i≤e}b_i(X)U_i(X^M)` modulo the code (`U_i` independent envelopes, `a_i, b_i ∈ F[X]_{<M}`), and
> **`P(γ) = (A + γB)∘μ`, `μ = (φ_·(U_i))_i : K ↠ F^e`, `A = [a_1…a_e]`, `B = [b_1…b_e]` (`M × e`): the folded problem factors through
> the *carrier pencil* `A + γB`; `I` is a certificate iff the point `[U_1[J'] : … : U_e[J']] ∈ ℙ^{e−1}` lies on its kernel scroll.**

`e = 2`: the scroll is `ℙ^1` iff `A + γB` has the single block `L_1`, i.e. rank one (`U_1 = U`, `U_2 = W`, `a_1 = b_2 = c`); otherwise
`≤ 2` parameters. `e ≥ 3`: the scroll is a proper subvariety of `ℙ^{e−1}`. The junk example of G4 has `e = 3` (`U, W, 1_{y_0}`).

**3. One direction carries little unless `e` is small `[P]`.** By G2.2 (`\mathrm{codim}\,Σ_c ≥ e−2`):
> **a direction carries at most `\binom{n'−e+2}{m−e+2} ≤ (m/n')^{e−2}\binom{n'}{m}` parameters** (at the prize `< 2^{3−e}·1.02\,C_1`).
So a direction with `≥ θ\binom{n'}{m}` parameters forces `e ≤ 2 + \log(1/θ)/\log(n'/m)`: *the two words are combinations of at most
`e` envelopes* — few envelopes, several carriers. (Equality in G2.2 suggests, and G4 proves in codimension one above `0.740\,C_1`,
that the missing envelopes are the `1_y`, `y ∈ Y_0`: junk on unseen cliques.)

**4. `[D]` Carry.** Example `e = 3`, block `L_2`: `U_i = Y^{i}U`, `u = c(X)(YU)(X^M)`, `w = c(X)U(X^M)` with `\deg c < 2M`,
`c = a_1 + X^Ma_2`. `c(X)A(X^M)` is a codeword only for `\deg A < k'−1`: the carrier *wraps once round the fibre* (the carry cocycle
of G8) and pays one more rung-one condition; the certificates are `J'` on which `(Y+γ)U` has two vanishing divided differences —
**rung two on the quotient polygon**, the conic `μ_1μ_3 = μ_2^2`. In general a block `L_ε` of shift type is a rung-`ε` problem on the
`n'`-gon (T2b is `ε = 2` for the two-term line). The other hypersurface case `(1,1)` is a two-mode line with two independent envelope
pairs; its scroll is the Segre quadric `λ^1_1λ^2_2 − λ^1_2λ^2_1`, and counting split locators on it is the incidence problem of
O026 §148/(IB′), now at layer one of a general line.

**5. (D-fold) `[C]` `⟨0⟩` — the folded form of §190.6's (D).** *For every line, all but `E_D` of the parameters of the clique layer lie
on at most `K_D` transversal flats `Σ_c` with `\dim Σ_c/K_0 = 2`, each of which is `H_{Y_0} ∩ Σ_c'` up to `E_D` split points (junk on
`π^{-1}Y_0`, carrier `c`, holes `=` roots of `c`).* Known: G3, G4, G5 (the ranges `> 1.512`, `> 0.740` per hole); false over `𝔽_r`
without an exceptional term (accidental split points on hyperplanes — (K)).

**6. The same lemma for a twist `[P]` `⟨any⟩`.** Fix a twist `c` (`2j` half-cliques in distinct cliques, labels `c^2`). The locators
`V_S(X^M)W_c(X^{M/2})`, `S ⊂ μ_{n'}∖c^2`, `|S| = m−j`, form a linear family, and the rung-`M` window conditions restrict to a pencil
`P_c(γ) : F[Y]_{≤m−j} → F^M`. By G2.1 and O026 §124(a): *if more than `\binom{n'−2j}{m−j} − \binom{n'−2j−2}{m−j}` pair parts are
certificates or null for the twist `c`, then `P_c` has rank one (one direction, two functionals) or carries `≤ 1` parameter* — the
general-line form of O026 §147(b) ("forced on a full sub-polygon `⟹` forced everywhere"), with a count instead of a complete system.

## G7. Null clique unions: the index-`0` block is not discardable once there is a hole `[P]` `⟨any⟩` / `[D]`

Chain note T3(c): "the index-`0` block is the correlated part and is discarded" — correct at the rung `M` (pure clique unions).
At `M+1` it needs a precision. If `V_I ∈ K_0` (both words are codewords `p_u, p_w` on `π^{-1}(J')`), then for every
`x ∉ π^{-1}(J')` with `\big((u−p_u)(x), (w−p_w)(x)\big) ≠ (0,0)` the set `π^{-1}(J') ∪ \{x\}` is a **non-correlated** agreement set:
> **`γ(x) = −\dfrac{(u−p_u)(x)}{(w−p_w)(x)} = −\dfrac{\mathrm{ev}_x·\hat UV_{I∖y}}{\mathrm{ev}_x·\hat WV_{I∖y}}` (`y = π(x)`) is bad at the rung `M+1`** —
NS1001 §12(a)–(b) (stars of a null set; colour `= −Q^1/Q^2`) at the folded level. Per null `J'` at most `n − N − M` parameters; the
number of null `J'` is `≤ \binom{n'−e}{m−e}` (G2.2). For the structured null families (`K_0 ⊇ H_{Y_0}`: words supported, modulo the
code, on the cliques over `Y_0`) `p_u = p_w = 0` and `γ(x) = −u(x)/w(x)` does not depend on `J'`: at most `M|Y_0|` parameters —
negligible. In rank one these parameters are the rung-one parameters of the `(k'+2)`-sets `J'∪y` (agreement on `k'+2` full
cliques). `[D]` *So the null layer is harmless where it is structured; its accidental part is of type (K)/Littlewood–Offord, and (L)
with holes must list it: certificates `=` (non-null clique part) `∪` (null clique part `+` non-null hole).*

## G8. The monodromy: two frames, the carry, the residual gauge group, and (D′) as a statement about the bundle `[P]` `⟨any⟩` / `[C]`

*Corpus: note §205.7 (`[D]`, "nothing is proved here"), §190.3 (tensor factorisation `F[X]_{<N} = F[X]_{<M}⊗F[Y]_{<k'}`), §203.2
(rotation lemma under the strong invariance). Items 1–3 and 5 are proofs; item 4 is the formulation asked for.*

**1. Two frames `[P]`.** `E = ⊔_yA_y`, `A_y = F[X]/(X^M−y)`. The *polyphase frame* `\{X^k\}` is global; in it the code is
`F^M⊗F[Y]_{<k'}` and a line is a `2`-plane in `F^M⊗Q`. The *evaluation frames* `\{\mathrm{ev}_x\}_{x∈C_y}` of `A_y^*` are local:
`\mathrm{ev}_{ζx} = \mathrm{ev}_x∘D(ζ)`, `D(ζ) = \mathrm{diag}(ζ^k)`. Along the `n'`-gon (`y_j = η^j`, `η = ζ_n^M`) the transport is
`D(ζ_n)` per edge, and the holonomy is **`D(ω)`, `ω = ζ_n^{n'}` a generator of `μ_M`**: the evaluation frame comes back cyclically
shifted. The eigen-lines of the holonomy are the modes `Fe_k`; they multiply by `e_ke_l = Y^{κ(k,l)}e_{k+l \bmod M}`,
`κ(k,l) = ⌊(k+l)/M⌋` — **the monodromy of the fold is the carry cocycle** of `0 → ℤ → ℤ → ℤ/M → 0`.

**2. Carrier `×` envelope is a carry-free diagonal gauge `[P]`.** Multiplication `m_c` by `c ∈ F[X]_{<M}` is diagonal in every
evaluation frame (`\mathrm{diag}(c(x))`) and equals `C_0 + YC_1` in the polyphase frame; on mode-`0` sections no carry occurs,
`m_c(1⊗U) = c⊗U`. So a rank-one line is `m_c` of a one-mode line; holes `=` the points where the gauge is singular. A carrier of
degree in `[M, 2M)` carries once and costs one more rung-one condition (G6.4).

**3. The residual gauge group is the monodromy group `[P]`** (`n' ≥ 3`). Constant `g ∈ GL_M` (polyphase frame) preserves the code, the
clique layer at the rung `M` and its parameters; at that rung every rank-one line is gauge-equivalent to a one-mode line. A hole is
the incidence `\mathrm{ev}_x·E = 0`, so holes are preserved only by `g` with `g^T\mathrm{ev}_x ∝ \mathrm{ev}_{σ(x)}`, `σ(C_y) = C_y`.
Such `g` preserves the rational normal curve `x ↦ \mathrm{ev}_x` (it maps `n ≥ M+3` of its points to points of it), so
`g = \mathrm{Sym}^{M−1}(h)`, `h` Möbius with `h(x)^M = x^M` on `μ_n`; `(αx+β)^M − x^M(γx+δ)^M` has degree `≤ 2M < n`, so it vanishes:
`h(x) = ωx`, `ω ∈ μ_M`. **The hole structure reduces `GL_M` to `F^×·D(μ_M)`** — exactly the holonomy group of item 1.

**4. (D′), stated on the bundle `[C]` `⟨0⟩`.** *For every line and every rung `M+s`, `1 ≤ s < M`, all but `E_{D'}` of the parameters that
have a certificate of clique form come from a pair `(Y_0, c)`: a label set `Y_0` and a constant vector `c ∈ F^M` with
`\mathrm{Im}\,P(γ)|_{H_{Y_0}} = ⟨c⟩` for every `γ`* — on the functionals that do not see `π^{-1}(Y_0)` the image bundle of the pencil is
one constant line, i.e. the line is `m_c` of a one-mode line off `π^{-1}(Y_0)`, and the holes are the `≥ s` polygon roots of `c`
outside `π^{-1}(J')`. *Proved* `⟨any⟩`: for the clique layer when the count exceeds `1.512\,C_1` (G3, `Y_0 = ∅`), `0.740\,C_1` at one
hole (G4, `|Y_0| = 1`), and globally for two rich holes (G5). *Open:* below these thresholds (G6.5), and for the twisted layer (G6.6
gives only the per-twist dichotomy).

**5. Setwise rotation-invariant lines `[P]` `⟨any⟩`.** §203.2 assumes each `u+γw` is an eigenvector of the rotations (then `μ_{M'}`
acts on the `2`-plane `L ⊂ 𝒜/\mathrm{code}` by one character: a comb line at period `M'` in one residue class). Weaker: let `L` be
invariant *as a set of words* under `μ_{M'}`. The action is diagonalisable (`μ_{M'} ⊂ F`, odd or zero characteristic):
`L = ⟨u', w'⟩`, `u'` in the class `k_1`, `w'` in the class `k_2` modulo `M'`. If `k_1 ≢ k_2`, then for every `μ_{M'}`-invariant set
`S` and `γ ≠ 0, ∞`: `u'+γw' ≡ p` on `S` implies, by projecting to the two isotypic parts (which preserves the code and commutes with
restriction to `S`), `u' ≡ p_{k_1}` and `γw' ≡ p_{k_2}` on `S` — correlated.
> **A setwise `μ_M`-invariant line is a comb line with monomial carrier, or its whole clique layer is null** (only the certificates
> of G7 remain, `≤ M|I|` parameters per null set). *Weak rotation symmetry adds no family to the strong one.*

## G9. Lines defined over `ℚ(μ_{n'})`: the holes come in Galois orbits `[P]` `⟨0⟩`

*Corpus: Galois orbit lemma, note §203.2 (parity of the number of certificates). Here it is applied to the holes of one certificate.*
Let `u, w` have coefficients in `K' = ℚ(μ_{n'})` (or in a subfield). A clique-union certificate `(I, γ)` has `γ ∈ K'`, so by G1.3
`E_y^γ ∈ K'[X]`, and its root set in `C_y` is stable under `\mathrm{Gal}(ℚ(μ_n)/K') = \{g ≡ 1 \bmod n'\}`: the orbit of `x_0 = ζ_n^b` is
`x_0μ_{M/2^v}`, `v = \min(v_2(b), \log_2M)`, and `E_y^γ` is divisible by `X^{M/2^v} − x_0^{M/2^v}`.
> **A hole of position `b` brings `M/2^{v_2(b)}` holes with it; a hole of odd position would fill its clique. If a certificate has
> fewer than `2M/n'` holes (`M ≥ n'`), every hole lies in `μ_{M}`-clique over `y = 1` (`x_0 ∈ μ_{n'·2^i}`, `2^in' ∣ M`), so `I ∋ 1`:
> such certificates give at most `C_1` parameters (G2.2, `c = 1`)** — at the prize: fewer than `128` holes, all in `μ_{8192}`.
(This bounds the parameters whose clique-form certificates all have between `1` and `2M/n'−1` holes — cores of the rungs
`M+1, …, M+127` at the prize — not `\mathrm{Bad}(M+1)`, which also contains the cores of higher rungs, §206.6.) By G4 this part exceeds
`0.740\,C_1` only if (G4, label form) the line is carrier `×` envelope off the clique over `y = 1`.

## G10. Open statements of the lane after round 1, and what to attack next `[C]` / `[D]`

1. **(L-scroll) `⟨0⟩` — sharpest form of (L) for the clique layer:** *for the carrier pencil `A+γB` (`M×e`, `e ≥ 3`, no index-`0`
   block), the number of `(k'+1)`-sets `J'` with `[U_1[J']:…:U_e[J']]` on its kernel scroll is `≤ K_e·\binom{n'−e+2}{m−e+2} + E`,
   the main term coming from `≤ K_e` transversal flats of the form G6.5.* First cases: `e = 3` (one flat `H_{y_0}`-type, or the conic
   `=` rung two on the `n'`-gon, expected ternary-small by T2b), `e = 4` Segre quadric (`=` O026 §148's incidence count). Because the
   clique layer of *every* line is `≤ 2.03\,C_1` (G1.2), (L-scroll) matters for the budget only through the twisted layer (item 2).
2. **(D′₂) — twisted layer of a general line:** by G6.6 each twist is rank one on its flat or poor (`≤ 0.744` of its pair parts);
   needed: a bound on the number of rich twists of a line that is *not* carrier `×` envelope at the period `M`. Tool to try: G5's
   gluing (two rich flats meeting in a hyperplane share their direction) for the flats `V_SW_c` of two twists with `|c△c'|` small.
3. **Stability for G2.1 `[C]` `⟨0⟩`:** a hyperplane of `K` not proportional to an evaluation contains at most
   `\binom{n'−2}{m−2} + E` split locators (equality `α\mathrm{ev}_{y_1}+β\mathrm{ev}_{y_2}`; O026 §169(a) gives `1/(n'+1−m)` plus the
   collapse for two-point functionals). This is what would push the thresholds of G3/G4 down from `0.74` toward `0.5`.
4. **Requests.** *Lane A:* do Theorems C / E_k (§204, §206) survive junk on unseen cliques, i.e. for lines that are rank one only on
   `H_{Y_0}` (G4's conclusion)? *Lane C:* over `𝔽_r`, an upper bound for split locators on a non-evaluation hyperplane of
   `F[Y]_{≤63}` (first moment `\binom{128}{63}/r ≪ 1`; the adversarial case is the exceptional term `E` of G6.5 and G7). *Lane O:* the
   error matrix `(E_y^γ)_{y∈I}` of G1.3 is the dual of `𝐑_T` (`E_y^γR_y = 0` in `A_y`): is `\mathrm{rank}\,P(γ)|_{K^{(1)}}` the co-rank
   in §205's grading?

## G11. Hand checks at `(n, N, M) = (16, 8, 2)` `[P]`

`n' = 8`, `k' = 4`, `ν = 4`, `m = 3`, `K = F[Y]_{≤3}`, `F^M = F^2`, `C_1 = \binom{7}{5} = \binom72 = 21` (chain note, Theorem A's
check). All `3`-subsets: `56 = \frac83·21`. *G2.1:* `D = 1`, `\mathrm{ev}_{y_0}`: `56 − \binom73 = 21`; the norm hyperplane
`e_3(I) = ω` has `56/8 = 7 ≤ 21` (the shift `I ↦ ηI` moves the exponent sum by `3`, a unit mod `8`); `D = 2`,
`\mathrm{ev}_{y_0}\mathrm{ev}_{y_1}`: `56 − \binom63 = 36`. *G2.2:* `c = 2`, `H_{y_0y_1}`: `\binom61 = 6`. *G3:* more than `36` of the `56`
sets force rank one. *G4:* `u = (X−x_0)U(X^2)`, `w = (X−x_0)W(X^2)` has the `21` sets `I ∋ x_0^2`; more than `21 − \binom52 = 11`
parameters at one hole force this shape off `\{−x_0\}`. *G8:* `D(ω) = \mathrm{diag}(1,−1)` exchanges `\mathrm{ev}_x, \mathrm{ev}_{−x}`; a line
`⟨\text{even}, \text{odd}⟩` is setwise `μ_2`-invariant with two modes, and on a union of antipodal pairs `u+γw ≡ p` splits into
`u ≡ p_{\rm even}`, `γw ≡ p_{\rm odd}`: null clique layer. *G9:* `M = 2 < n' = 8`, so the orbit statement reads: a hole of odd position
brings its antipode (the clique is full); holes lie in `μ_8`.

**The prize is not proved.**

---

## G12. Insight and directions `[D]` / `[C]` — opinion, not proved material

*Written at the orchestrator's request after round 1, having read note §207–§210. Nothing in this section is a theorem; every
sentence is `[D]` unless marked `[C]`. No new derivation was carried out; where an expectation rests on a two-line argument that I
have not audited, it is marked "expected".* **The prize is not proved.**

**1. Where the proof comes from, and where the danger is.** The geometric fact behind G2–G5 is that the split locators of the
`n'`-gon are *in general position to every degree*: no hypersurface holds more of them than a product of evaluation hyperplanes, no
flat more than a coordinate flat `H_{Y_0}`. So at the horizon of the octave (`ℙ^{63}`) a line is rich only if its kernel scroll is
*linear*, and the scroll is linear only in rank one (G3). That is the whole reason a rich line is carrier `×` envelope — but it is a
*density* reason, and it bites only where the structured family is a constant fraction of everything. At the level `M` it is: the
clique layer of **every** line is `≤ 2.03\,C_1` by the trivial count (G1.2), over every field, with no (D′), no (F), no (K).
*So the danger is not at the horizon polygon of the octave at all.* It is one level below, on the `2n'`-gon (`ℙ^{126}`), where the
trivial count is `≈ 2^{251}`, the rung `M+1 = 2(M/2)+1` lies above that level's own octave (so its pure families are dead, §190.4),
and what survives are mixed objects: a pair part on the `n'`-gon plus a bounded pair-free twist. There the structured families
(one forced twist `≈ 0.12\,C_1`) are a fraction `≈ 2^{-130}` of the ambient count, density arguments are vacuous except twist by
twist (G6.6), and the budget is a question of **how many forced twists one line can superpose** (§208.5: about ninety would break
`8193`). For a carrier `×` envelope line that number is controlled by a kernel of codimension `2` (hubs, O026 §167). For a general
line nothing controls it yet. *That is the one place where "rich but not carrier `×` envelope" could hurt: a line with several
carriers `Σ_ic_i(X)U_i(X^M)`, each carrying its own forced twists.* My expectation `[C]` is that it cannot: more envelopes mean a
*smaller* common kernel `K_0` (codimension `e`), and every forced twist flat must sit in `K_0` up to codimension `2` (G6.1 applied on
the flat) — general lines should have less room than comb lines, not more.

**2. Most promising direction; the one to abandon.** *Promising:* **link dichotomy `+` propagation of the direction `+` flat census**,
all field-free. (a) For a core `I_0` of `m−1` labels the star `\{V_{I_0}(Y−y)\}` is a projective line, and the scroll is cut out by
quadrics: the star has `≤ 2` certificates, or the pencil is proportional or rank one on `⟨V_{I_0}, YV_{I_0}⟩` (O026 §148 proved this
for a fixed twist of a rank-one line; *expected* verbatim for any line and any linear family). The stars of degree `≤ 2` contribute
`≤ 2\binom{n'}{m−1}/m = \frac{2}{k'+2}\binom{n'}{m}` (`≈ 0.06\,C_1`) — this is the "`2/66` per unit" of §210.2(5), and it replaces
the `0.744` of G3. (b) Two full stars whose cores share `m−2` labels meet in a certificate; if it is not null they have the same
direction (the two-line argument of G5). So full stars propagate along the Johnson graph into components with **one carrier each**,
each inside one transversal flat `K_0 ⊕ 2` (G6.1), counted by G2.2. (c) What remains is the number of components — a design-type
statement (O026 §148(c)) for which I would use G2.1 with `D = 2` inside coordinate sub-flats, not globally. The same three steps run
on a twist flat `Φ_c`; distinct twist flats meet only in `0` (the ratio `W_c(Z)/W_c(−Z)` determines a pair-free `c`), so gluing
*across* twists must go through the direction, i.e. through G6.1: all forced twists of one carrier lie in one `Σ_c`. That is the
outline of (D′₂). *Abandon:* (i) pushing the hypersurface thresholds of G2.1 (stability toward `0.5`): constant fractions can never
reach the twisted layer; (ii) the holonomy/gauge picture *as a mechanism* — it is the right language (residual gauge group `= μ_M`,
carry `⟹ \deg c < M`), but it yields no inequality; (iii) compression by projecting the rows (`ξ^TP(γ)`): it maps certificates of a
general line to certificates of a rank-one line but loses the hole, hence the rung, and lands at `a = 2(M/2)` where the census is
ternary-huge — *the hole is what makes `2^j+1` safe, and it is exactly what a projection cannot carry.*

**3. What I think the frame is missing.** (a) **Chain note Step B**: "layer 1 `≤ 2.03\,C_1` for one carrier" should read *for every
line, over every field*; then `K_L = 2.03 + (\text{twisted layers})`, and (K) is needed only for certificates that are not of clique form.
(b) **Three ranks, not two.** `μ` (error array) depends on the certificate through its codeword; a carrier `×` envelope line has
certificates with `μ = 2` (twisted sets, §210.3(ii)), so "(D′) `⟺ μ = 1`" (§210.1) is not right as stated. (D′) is about the *line*:
the carrier rank `ρ_L` of the pencil on a flat equals one. For clique-form certificates G1.3 gives `μ = \mathrm{rank}\,P(γ)|_{K^{(1)}} ≤ ρ_L`.
(c) **My question to O** (is that rank the co-rank of `𝐑_T`?): I now expect *no* — not a complementary-dimension identity — but
`μ = k` **on cores** `[C]`, by particle–hole symmetry of `E_yR_y = 0`: both factors are determined by their values on complementary
supports, and the spread inequality of §205.3 is *expected* to hold with the roles exchanged (a dependency among error rows over `S`
forces `Σ_Sm_y ≥ M+1`). If `μ = k` on cores, (Rank-core) transfers to the error side: the error rows of a core span
`c·F[X^{M/k}]_{<M}` — carrier `×` a `k`-mode envelope — and (D′₂) and (Rank-core) are one theorem seen from the two factors.
(d) **A third axis of displacement.** §208.3: exceptions are symmetric one level down or one rung up. The junk example (G4) is a
third, trivial but unavoidable: *symmetric away from a few cliques* (`H_{Y_0}`). (Q_M) must be stated "off `π^{-1}(Y_0)`", and a line
carries a third coordinate besides (depth, rung): its envelope rank `e ≤ 2(n'−k')` (every line is a sum of `≤ 128` carrier `×`
envelope terms at the prize). Otherwise (depth, rung, core) is the right frame from where I stand. (e) The interleaved-decoding
remark of §210.1 can be made a grading: full-rank certificates (`μ = m`) lie on a rational curve (`κ = 1`), `< 14·63^2` parameters by
R′ (§199.4); `μ = 1` is `2.03\,C_1`; G2.2 gives `≤ \binom{n'−μ}{m−μ}` per parameter. (L-scroll) is the interpolation in `μ`.

**4. Opinions asked by the other lanes.** *Lane C — a field-free threshold `K_0 ≤ 2^{100}`?* **No, not by G2–G5.** Those thresholds
are sharp for forms (products of evaluation hyperplanes attain them), so they are constant fractions, `≈ 2^{122.7}`; the link lemma
would lower the unstructured part to `\frac{2}{k'+2}·2.03\,C_1 ≈ 2^{118.5}`, and O026 §148(c) records that the local method saturates
at one label. Reaching `2^{100}` field-free needs a combinatorial inverse theorem I do not see. I would take the conditional final
theorem — but note what is *not* conditional: the clique layer of every line over `𝔽_r` (trivial cap), so (K) for general lines
concerns the twisted and unstructured layers only. *Lane A — R⁺ for partial fibres of `\{(F(x), x^M)\}`?* I expect (Rank₂) **true in
characteristic `0`, but not by R⁺** (no torsion parameter to twist). In the bundle the statement is: the functions `x ↦ F(ζx)` on the
fixed clique `μ_M`, `ζ` running over the monodromy torus, have large level sets for many `ζ` only if `F` lies in a fold algebra.
§206.4's pair count is exactly the *second moment* of that torus orbit (`Σ_ω\#\{G_ω = 0\}`, `G_ω = F(ωX) − F(X)`); "counting cannot
decide" is a statement about the second moment. The mechanism I would try is the **third moment**: triples in a part are common
polygon roots of `G_ω, G_{ω'}`, so `Σ_ym_y^3 ≲ Σ_{ω,ω'}\deg\gcd(G_ω, G_{ω'})`, with a `2`-adic descent on the order of `ω`
(`ω = −1` already gives: a primitive base contains at most `M/2 − 1` antipodal pairs inside its parts, hence
`Σ_y\max(0, m_y − M/2) ≤ M/2 − 1` — *expected*, one line). The count is field-free; large gcd's are exactly large level sets, so the
argument is a bootstrap.

**5. The question whose answer would change what I do** — to Lane A: *on a line `Σ_{i≤e}c_i(X)U_i(X^M)` at the rung `M_h+1`, is the
maximal number of simultaneously forced twists (twists `c` with `P_c` of rank one on its whole flat `Φ_c`) non-increasing in the
envelope rank `e` — is the comb line (`e = 2`, kernel of codimension `2`, hubs of O026 §167) extremal?* If yes, general lines are
dominated by comb lines in the only layer that threatens the budget, (D′₂) becomes a domination lemma, and I would prove that
instead of a structure theorem. If no — if a second carrier can add forced twists without destroying the first carrier's — then
general lines are genuinely more dangerous than comb lines, the constant of Step B is not a comb-line quantity, and (D′₂) with
explicit constants becomes the main open theorem of the safety branch.

**The prize is not proved.**
