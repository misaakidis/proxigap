# Current state and next action (handoff)

*Snapshot of the Proximity Prize campaign at its live frontier, written after O026 §§77–151.
Read `LANDING.md` for the problem as the field states it, `PRIZE_GRAPH.md` for the scoreboard,
`notes/PRIZE_PROOF_O026_20260902.md` for the round's numbered results (every claim tagged
`[P]`/`[T]`/`[M]`/`[C]`/`[X]`, every section ending with a status line), and
`THE_BOOLEAN_CHART.md` §16 for one bullet per result. 2026-09-06.*

## The whole thing in six lines

1. **The prize** (`LANDING.md` §1.1): for `RS[𝔽, μ_n, k]` on a smooth domain, rate `ρ ∈ {½, ¼, ⅛, 1/16}`,
   `ε* = 2^{−128}`, determine the largest `δ*` with `ε_mca ≤ ε*` **and** prove `ε_mca > ε*` above it. Two-sided; exact.
2. **Safety(3) is proved over `ℤ`** for every prime power (O026 §§79, 86; `THE_GEOMETRIC_PROOF.md`,
   `THE_BAND_THEOREM.md`): a fold-injective set never has a silent triple record. Three places, five steps. O1 is closed.
3. **The answer point moved one bracket** (O026 §115): the two-term line `x^{k+M} − x^{n−M}`, `x^k` is pierced by every
   `μ_M`-periodic set with one sign condition, census `3^{n/2M}/(n/M)`; at the menu it attacks rung 8192, so
   **`a* = 2^{s*}+1 = 8193`, `δ* = 0.49219`** at rate ½, not THE_PROOF §9's `4097`. Exact over `ℤ[ζ]` (§116 Galois shells).
4. **The periodic side of O2 is closed** (§116): the lines pierced by every `μ_M`-periodic set form a `(2M+1−a)`-dimensional
   space, empty beyond rung `2M`, with the two-term line the only census-bearing direction. No line of any shape moves the bracket
   on periodic sets. Ground truth for **every** line at conductor 16 over `𝔽_97`, `𝔽_113`, rates ½ and ¼ (§118): the periodic
   family is extremal, the residue `≤ 3`.
5. **What remains of the safety half** is one conjecture over `ℤ[ζ]` plus two residues mod `p`: **(O2ℤ)** the gap theorem for
   augmented multisets (§117(d)), reduced for coordinate lines to (L1) classify sets with one silent record and (L2) count them by
   `N^{O(1)}3^{N/4}` (§119); **(O2𝔭)** the per-line residue; **(O3)** cleanness of `(p, ζ_256 − g)`, one computation of cost
   `≈ 2^{84}` (§108). The attack half at the corrected point is `[P mod ★]`, ★ = distinctness at the same prime ideal.
6. **Pencils (§123).** The prize quantifies over pairs; §§109–122 treated second word `x^k` only. Free-row pencils realize every
   pierced set as a distinct bad `γ` (census = family size `C(N, r)`, fibre one). At the menu: rungs `4097…8191` attacked by `≈ 2^{254}`,
   rung `8192` by `2^{195}`, rung `8193` has census `C(128,62) ≈ 2^{124.2}`. **The answer point `8193` stands with 3.8 bits of margin,
   not 33; the safety proof must be exact and fibre-free** (the corpus's own accounting, `keystone_must_be_exact`).
7. **TIV in hand (§125).** The even/odd descent is exact mod `p`: the coordinate line's pierced sets are chains of pair-free defects
   with prescribed odd power sums over a free base, and the prime enters only as "no ternary vector in the intersection of
   `⌊a/2^{k+1}⌋` conjugate primes at conductor `n/2^k`", one statement per level, all of density `0.79` and weight floor `16`. The
   corpus's O3/K3 is the last level (conductor 256), the least clean and the only computable one; the higher levels are unlisted.
   With ★ at the base the attack at 8192 is closed; (S1) is field-independent and remains the whole of O2.
8. **The pencil descent (§126).** A rung-`a` pencil on a set is two twisted rung-`a/2` pencils on its pair-base sharing the
   certificate, the twist being the pair-free part through `A_U(1/Y), B_U(1/Y)`; after `⌈log₂ a⌉` levels, `2^s` base pencils at rung
   `≤ 2` with one certificate. (S1) is the recursion **(S1-rec): a nonempty pair-free twist costs more than it buys, at every level.**
9. **The four tools on (S1-rec) (§127).** Records are the Fourier coefficients of the chord product; the energy tool decides
   three records from each end of a pair-free set and stops at `j = 4`, where additive energy enters; Kummer holds on every row.
   The twist's price in the descent is the additive energy of the pair-free part. The missing inequality: pair-free sets of a
   given additive-energy profile against the base sets that profile admits.
10. **The overlap (§128).** Every line is a coordinate line on the set augmented by the line's transformed roots: one configuration
    in the multiplicative group, folding by squaring; pairs are symmetry, unpaired points are twist, the origin is the free row.
    Aligned defects complete the line's cyclotomic roots into orbits and are at most `2^{#partial orbits}`; the keystone is symmetry
    from lacunarity for one configuration with a fixed part, up to a bounded exception count.
11. **The places of the descent (§129).** Every determinant of the descent is a 2-unit (`\mathrm{Res}_Y(A_U,B_U) = ε·Π_{i<j}(u_i+u_j)`,
    the Vandermonde on the polygon): the prime enters only through values. The odd frequencies of a set are its twist's alone, the even
    ones its fold's; over `ℤ[ζ]` a nonempty pair-free twist has no vanishing odd frequency, so the twist condition of (S1-rec) has no
    archimedean shadow. The norm transfer (§100) cleans a level iff `|U_k|^{φ(n_k)} < p` — true at no level of the prize's tower.
12. **The twist condition, directly (§130).** TIV at level `k` is a negacyclic Reed–Solomon code of length `N_k/2` over `𝔽_p` with
    `⌊h_k/2⌋` consecutive zeros having no ternary codeword; the BCH floor `⌊h_k/2⌋+1` and the Minkowski floor `16` (§125(d); corrects
    §129(c)) are the only unconditional bounds, and the BCH bound is the only uncertainty principle at the finite place. The odd shell of
    a set is a degree drop of its Wronskian with its mirror: `\mathrm{Wr}(V_U(X),V_U(−X)) = −2V_UV_U(−X)Σ_{m\ \mathrm{odd}}p_m(U)X^{−m−1}`;
    on the shadow, `D_S \mid F^2 − YD_S'^2` with `\deg F ≤ u−1−h`.
13. **The fibre theorem (§131).** On a line through `x^k` with word `F` of degree `d` (§109's conventions), pierced ⟺
    `Ẽ_T ≡ L/F^{rev} \pmod{Z^d}` with `\deg L ≤ d−a`; pierced sets with the same low records `e_1..e_{d−a}` differ by whole cosets of the
    subgroup of order `M_d` (least power of two `≥ d`); the certificate is constant on such a class unless `d = 2^j`. Words of degree
    `≤ a` have census `≤ 1` (or `≤ 2^{n/d}` at `d = 2^j`), with any roots. O2 for the star is the count of classes in a Padé subspace.
14. **Alternatives to counting (§132).** Two sets pierced by one word of degree `d` are `a`-separated or within `d−a`; close pairs share
    a core pierced at rung `a+s`, and every `t`-set through the core is pierced at rung `a` with the same certificate, so the census is an
    `a`-separated system of cores. The pierced sets are the torsion points of the gap variety `X_{F,a} ⊂ 𝔾_m^t`; Laurent's theorem gives
    "finitely many torsion cosets of subtori", the periodic classes being the top ones — the keystone as a classification. Sperner, the
    polynomial method (Johnson radius) and code bounds do not reach.
15. **The free points (§133).** On a line through `x^k` with word of degree `d = a+r`, pierced ⟺ `p_m(T) = p_m(G) + p_m(Y)` for
    `m ≤ d−1`, `Y` a configuration of at most `r` free complex points (the roots of `Ẽ_TF^{rev} \bmod Z^d`): the middle gap is a bottom gap of
    the set augmented by the word's fixed part and diminished by `Y`; the certificate is the first discrepancy `p_d(T)+p_d(R̂)−p_d(Y)`.
    Free points on the polygon force periodicity up to the parts; the fold gives `2y_ey_o = −p_2(G)_o` for one free point.
16. **The free points are Galois-equivariant (§134).** For a cyclotomic word of degree `a+r`, `p_m(σ̃_cY) = p_m(Y^c)` for `cm ≤ d−1`;
    if `r(r+1) ≤ d−1` the free points are polygon points, `1_T + 1_{R̂} − 1_Y` is `μ_{M_d}`-periodic, and census `≤ Σ_{j≤r}C(n+1,j)` — the
    first unconditional O2ℤ theorem off the coordinate strata (`r ≤ 7` under budget, structure to `r ≤ 90` at the prize). General `r`:
    PTE rigidity of `σ̃_cY` vs `Y^c` to order `(d−1)/c`. At odd rungs the coordinate word's certificate is `∓e_a(U)`, the twist alone.
17. **Galois–norm compatibility (§135).** The keystone for the star is the subgroup (GN): `σ_c(L)(Z^c) ≡ N_c(L)` mod `Z^{a+r}`; its
    untruncated polynomial members are polygon-type. The free points' power sums are Galois-generated by the 2-power ones; their pair-free
    part is the class multiset of `p_1(T⊎R̂)` when `d ≥ 2r+2w` (recursive, capped at `r ≤ a`); top-supported cyclotomic words are closed
    (census `≤ 3^{64}` at the prize). **The dangerous regime is long words, `r ≈ t`**, where the statement is (BAL`_j`): antipodal
    balancing of `a−1` consecutive middle subset-sum distributions of `T⊎R̂` — one convolution condition per residue class mod `M`.
18. **The block theorem (§136).** For a word on residue class `0` mod `M` at rung `M+1`, with `P` the full-coset part and `U` the rest:
    pierced ⟺ the block matrix of `E_U` kills `(g(1), g(2), …)`, `g(s) = Σ_qf_q\,e_{(q−s)M}(P)`; the certificate is `g(0) + Σ_{j≥1}e_{jM}(U)g(j)`.
    Twists with `δ < M` are free and invisible; block-independent twists are invisible and cost the base one condition per block; only
    self-pierced twists (blocks dependent ⟺ `U` pierced by a decimated word at the same rung) move the certificate. **Census
    `≤ 2^{n/M} + R_{sp}(F)` over every field; the field enters only through `R_{sp}`.** A self-pierced twist with one dependent block pair
    contains a coset, so self-pierced twists have `≥ 2M` points.
19. **Self-pierced sets (§137).** A coset-free `U` is self-pierced iff a polynomial `g̃(X) + X^{|S|−1}Γ(X^M)` (`\deg g̃ ≤ |S|−M−1`,
    `0 ≠ Γ`, `\deg Γ ≤ q`) vanishes on the set `S` of points `U` lacks from the cosets it meets (via `E_U = D(X^M)/E_S` and the explicit
    Vandermonde kernel). Never self-pierced: cosets minus `≤ M` points in total, and any `U` with `q = 1` — over every field. The general
    case (Claim A) has codimension `M−q−1`; self-pierced twists at the prize need `≥ 2M` points and `> M` missing points.
20. **The self-pierced twists are the finer layer (§138).** `[X]` §137(c): a union of `k ≥ 4` half-cosets in distinct `μ_M`-cosets is
    coset-free and self-pierced. `𝐔 = X·\mathrm{diag}(β')ΨVT`; self-pierced ⟺ a label Reed–Solomon codeword lifted to the missing set lies
    in the dual GRS code with `M` checks. Such twists collapse the window to two conditions and move the certificate; `T` is
    `μ_{M/2}`-periodic, so `R_{sp}` contains the finer layers under `2^r` conditions (layer squares per level). The two conditions are
    §126's twisted base pencil with the half-coset labels `c ⊂ μ_{2N}` as the pair-free twist: **(S1-rec) at the base conductor**, explicit
    identities in `ℤ[ζ_{256}]` at the prize. Open: (A1′) self-pierced ⟹ finer-aligned up to `f(q)` points; and the base-conductor count.
21. **The finer layer closes over the ring (§139).** For the class-`0` two-term line through `x^k` at rung `M+1`, a pierced
    `T = \mathrm{lift}_{M/2}(T'')∖\{x\}` descends to `T'' ⊆ μ_{2N}` with `e_{s''−1}(T'') = −εe_1(T'')`, `c_x^2 − e_1(T'')c_x − επ_{T''} = 0`,
    certificate `e_2(T'') + επ_{T''}`; Lam–Leung forces the pair-free part to be reflection-symmetric and then `≤ 2` points: all certificates
    are functions of the pair part, the `≥ 4` half-coset twists contribute nothing, census `≤ 2^{125}` over `ℤ[ζ]`. §123's actual
    free-row pencils (two decimated words) reduce, for sets containing the defect, to one quadratic identity `a_1b_2 = a_2b_1` (open);
    sets not containing the defect are the unaligned tail.
22. **The census-bearing pencil, reduced (§140).** For §123's free-row pencils and sets containing the defect: small twists pierce iff the
    base does and the attacker's first `δ` top coefficients vanish, and are invisible; half-coset twists pierce iff the 2-plane
    `\mathrm{span}\{W̃A_c, W̃B_c\}` (even/odd parts of the twisted base locator) is Plücker-incident to the attacker's plane
    `\mathrm{span}\{φ^{(1)}, φ^{(2)}\}`, certificate `−⟨W̃A_c,φ^{(1)}⟩/⟨W̃A_c,φ^{(2)}⟩`. **Remaining for safety at 8193:** the incidence bound
    at conductor 256 (field-side, K3-type: no attacker plane meets more than `2^{128} − |𝒫_F|` of the family's planes), the sets `T ⊉ D`,
    the deeper levels, (A1′); and ★ for the attack.
23. **The Plücker coordinates of the descended set (§141).** For monomial free-row pencils `(e_{j_1}, e_{j_2})`, half-coset twists pierce
    iff `ω_{j_1j_2}(T'') = e_{2j_1}e_{2j_2+1} − e_{2j_2}e_{2j_1+1}` vanishes on the descended set `T'' ⊆ μ_{256}`, certificate
    `−\bar e_{2j_1}/\bar e_{2j_2}`. `ω_{0j'}(T'') = e_{2j'+1}(T'' ⊎ \{−e_1(T'')\})`; `ω_{01} = −(p_3 − p_1^3)/3`, so its vanishing forces
    `σ_3(e_1) = e_1^3`, `e_1(T'')` a root of unity, and the even size of the pair-free part forbids it: **the `(e_0,e_1)` pencil has no
    twisted certificates in characteristic 0.** Other minors: open (an equivariant relation among power sums is needed).
24. **One free point, two silent records (§142).** Augmentation lemma: `ω_{jj'}(S) = 0` ⟺ two silent even records of `S` or two silent odd
    records of `S ⊎ \{y\}`. For every free-row pencil (any attacker functionals), a half-coset twist pierces iff `E − yO = O_{T''⊎\{y\}}` lies in
    the codimension-2 kernel `K_φ` for some `y ∈ ℙ^1`: §133's free points with one point and a two-position window. The minor identities are
    relations among the tower generators `x_a = p_{2^a}(T'')` and their dilation conjugates, single-generator only for `(0,1)`. Structured
    attacker strategies are bigger defects or correlated lines; pair-free subconfigurations cannot be forced. **(IB)** (no codimension-2
    kernel meets more than `2^{128} − C(128,62)` twisted planes with distinct certificates) is the field-side residue, at conductor 256,
    self-similar under further descent.
25. **The unaligned sets (§143).** A set `T ⊉ D` missing `m` defect points is pierced iff `T ∪ D_0` is pierced at rung `M+1−m` by the same
    `γ` and the part of `V_PF_γ` above the window vanishes at every missing point (Vandermonde evaluation rows). Small non-gapped twists
    force `ℓ_γ(W) = 0` and restricted-block-independent twists force all `g_γ(κ) = 0`: the certificate is an aligned set's, the twist is
    arbitrary (§132's core). **Unaligned sets add no certificate** except through gapped small twists (records silent on `[m+i_0−M, i_0]`,
    `m > M/2`) and restricted self-pierced twists, both overdetermined coincidences of (IB) type.
26. **The deeper levels and the polyphase form of self-piercing (§144).** A level-`k` twist pierces iff the `2^k`-plane of residue parts of
    its descended locator lies in one hyperplane `\ker φ^γ` (codimension `2^k − 1`); the monomial `(0,1)` pencil at level `k` is
    `V^{rev} ≡ (\text{low})(1 + e_{2^k}Z^{2^k})` mod `Z^{2^{k+1}}`: `2^k − 1` free points plus a `μ_{2^k}`-symmetric part (level 2 open: three
    relations among `p_1, p_2` and conjugates). A twist is self-pierced iff its polyphase matrix has rank `≤ q` iff `V_U\tilde G(X^M)` has a
    full-block record gap; `\deg \tilde G = 1` is impossible; unions of `2^kq` sub-cosets are self-pierced whenever `q ≥ 2^k`. (A1′) = the rank
    statement, open.
27. **The field statement, isolated (§145).** (IB): fewer than `2^{128} − C(128,62) ≈ 2^{127.9}` members `H_γ` of the attacker's pencil of
    hyperplanes through `K_φ ⊂ 𝔽_p^{63}` contain the even/odd plane of a twisted 124-subset of `μ_{256}` — equivalently the decimated word is
    pierced at rung 2 at conductor 256 (the descent stops where the twist equals the modulus). `2^{251.5}` twisted sets, `≈ 122` designable
    incidences, `≈ 2^{−3.5}` expected accidents, margin `2^{131}` in the count; no symbolic tool reaches it (no Galois over `𝔽_p`, the incidence is a
    determinant, the family is sparse, the shape is TIV's). Complete list of non-symbolic obligations: (IB) at every level, the §143
    coincidence families, (A1′)'s accidents, ★.
28. **The quadratic pencils force twists (§146).** `[X]` on §142(d): pair-free twists *can* be forced. `|c| = 2`: the even/odd plane is
    `W̃_S⟨1, Y⟩`, one certificate per pair part, `≤ C(128,61)` unconditionally. For `K_φ = q·𝔽[Y]_{≤60}` (`q` quadratic) the incidence form is
    multiplicative in the pair part, `B_φ(W̃A_c, W̃B_c) = N_q(W̃)B_φ(A_c, B_c)`, so a twist is forced for every pair part iff `q ∣ A_c − yB_c`
    (a line `L_c` for `|c| = 4`, a curve for larger `c`); two twist-classes can be designed together, four at `β = 0`; every family forced for
    all pair parts comes from a quadratic pencil. **Extremal census at 8193 `≥ C(128,62) + 4·C(124,60) ≈ 1.25·C(128,62) ≈ 2^{124.4}`** given
    distinctness; margin `≈ 3.6` bits. (IB) refined to (IB′): accidental incidences beyond the designed ones.
29. **The locator-spanning theorem (§147).** The `D`-th symmetric powers of the `m`-subset locators of an `(m+D)`-point set form a basis of
    `\mathrm{Sym}^D(F[Y]_{≤m})` (`D!` invertible); no nonzero degree-`D` form vanishes on all `m`-subset locators of `≥ m+D` points. Corollary: a
    twist forced on the pair parts of any `(m+2)`-label sub-polygon is forced everywhere, by a quadratic pencil — §146(d) is unconditional.
    `D = 1`: no certificate fibre contains a full 63-label sub-family.
30. **The link dichotomy (§148).** For a twist `c` and a core `S_0` of `m−1` pair labels, the incident one-label extensions are the polygon
    points of the line `ℙ(K ∩ U_g)` on the Segre quadric (`U_g = W̃_{S_0}⟨A_c, YA_c, B_c, YB_c⟩`): at most two, or the whole star (ruling: locally
    forced with constant free point, or correlated on one set; plane section: full star, three conditions on the pencil). Full or locally forced
    stars over an `(m+2)`-label sub-polygon force `c` globally (§147). Undesigned pencils have link degree `≤ 2`: `|ℱ_c| ≤ 2C(124,m−1)/m`
    (`≈ 3\%`), sharp for Steiner-like designs; the local method saturates at one label. (IB′) = the incidence hypergraphs are nowhere near designs.
31. **The valuation method (§149).** `ω_{02}(T'') = 0 ⟺ 6p_5(c^+) = 5p_3(c^+)(p_2(c^+) + 2P)` on the augmented twist `c^+ = c ⊎ \{−e_1(c)\}`;
    at the prime above 2 of `ℤ[ζ_{256}]` the sides have valuations `128 + v(x)` and `≥ 129 + v(x)` (`p_2 + 2P` is twice a sum of `62 + 2j^2` roots of
    unity), so the `(e_0,e_2)` pencil has no twisted certificates in characteristic 0 — a two-generator identity closed by 2-adic size, no
    Galois step. General `(0,j')`: a finite digit-law comparison, open.
32. **The block theorem for every census-bearing word (§150).** For the rank-one pattern words with arbitrary direction `Δ` (§124(b), the only
    lines pierced by a positive fraction of a periodic class at 8193), `\mathrm{row}_i(T) = Σ_λ g(λ)(V_U·Δ)_{i+λM}`: the twist enters through the
    polyphase blocks of `V_UΔ`; `Δ`-block-independent twists are invisible; the residue is the `Δ`-self-pierced twists (rank `≤ 2·`plain rank);
    §§136–149 extend with `V_U ↦ V_UΔ`. The safety map at 8193 covers every line pierced by a full class (or a class over an `(r+2)`-label
    sub-polygon); pencils of pattern rank `≥ 2` pierced by a positive fraction of a class have their periodic census as locators on the
    rank-one variety — an (IB)-type count, added to §145(e)'s list.
33. **Kummer and the first pencil theorem (§151).** A silent window avoids the binary submasks of `t`: at rung `2^s+1`, rate ½, only the
   coordinate lines `x^{k+m}` with `m ≡ 0 \pmod{2^{s+1}}` are pierced (31 lines at the menu). The pencils `⟨V_{D'}, X^M V_{D'}⟩` (`D'` a subset
   of size `a−M` of a `μ_M`-coset, `a ∈ (M, 2M)`) are pierced *exactly* by their class — rank 1 exposes a full shell of the multiset
   `T ⊎ D'` — with ternary census (`5005/2059` at `(32,16,3)`; `21/19` at `(32,16,5/6/7)`): (SPLIT‴) proved for one pencil family at every `M`; the general free-row pencil at rung 3 is its class plus
   one-condition families attached to special members, each with a single certificate (`733` extra sets, `10` certificates at `(32,16,3)`, the certificates being exactly the
   det-zero bases of the base pencil `⟨G_1,G_2⟩` at conductor `n/2`: `10 = 10`) — exactness fails for sets, not for the census. Beyond the bracket edge the rung-`a` window of a class is a rung-3 window of its
   base, so the reciprocal words give a space of pencils with direction `(1,0,−1)` on the mirror bases (reach `[2M+1, 3M]`, one rung on the
   one-point-defect class); the closed form `P_ε = ⟨Φ_M(1−X^{t+2M}), Φ_M X^M(1−εX^t)⟩` is pierced by exactly the Lam–Leung family
   `F_ε = \{e_r = σ, e_1(Y) = σe_1(−Y)\}` with certificate `ε/e_1` (§151(f), proved). The sub-families that carry a varying certificate are cut by
   *linear* conditions on the base pattern; the census is `3^{n_b/4}` when the certificate is linear in the pattern and the family size when it
   is cubic. Exact sizes at the menu: mirror `\binom{127}{62} = 2^{123.13}`, `real12 = \{p_1, p_2 \text{ real}\}` `2^{124.14}` (cubic certificate,
   nearly injective), `real1` `2^{154.25}` (census `≤ 2^{101.4}`): the answer point 8193 stands with `3.9` bits, level with the `μ_{8192}` class;
   no polynomial-multiple (proved) or silent-record family carries one; a complete decision procedure per sub-family.
   The decision procedure over the Lam–Leung and affine families (§151(g)): `P_ε` alone on `real1`/`imag1`, two more reciprocal words per
   reality level, nothing on the affine involutions `y ↦ (n_b/2 ± 1)y + b`; at base rung 5 (the `μ_{2048}` class) a reciprocal pair is rank 1 on
   one quadratic record condition, contains the `2M`-class's rung-3 census, and over a 45-bit prime is that census times `1.0`–`1.6`: the
   `μ_{2048}` class does not lead. The reciprocal words are *forced* (§151(h), proved): on a family whose only record relations are `M_0+1`
   dualities of one sign the `(1,0,−1)`-words are exactly `⟨G_0..G_{M_0}⟩`; the Lam–Leung families are such (codimensions `2/4/(r/2)`,
   conductors 16–64 exactly, 128 and 256 — the menu's base conductor — by sampling: there the proposition applies verbatim; the mirror
   codimension is proved at every conductor and `real1`'s for `n_b ≥ 32`, so on the mirror family the pencils are exactly the reciprocal
   pairs and on `real1` exactly `P_ε`, theorems; `real12`'s codimension 4 is verified to 256, not proved). The (S1) frontier beyond the edge: the codimension statement at every conductor, and *non-linear record equations on a
   Lam–Leung family have few solutions*.
   The complete census of silence at conductor 32 (`1{,}099{,}351` sets): `99.0\%` of windows `≥ 2` are §120(c)'s block structure; the
   full-like terminal family (`|Y| = 16`, `e_8 = 0`) has `196{,}234` sets and `163{,}425` certificates, above `2^{N/2}`.
34. **The prize is not proved.** Every document says so in its last line; a later statement wins.

## The live frontier: O2ℤ, the gap theorem

The mechanism is settled and verified from the horizon (conductors 16–64): a line is a weight on the circle; a set pierces it
when the weighted configuration on the agreement set is silent at frequencies `1..a−1`; silence at a 2-power conductor is a
vanishing sum of roots of unity, hence antipodal pairing (Lam–Leung); for periodic sets the window halves at the base (§111,
§119(b)); the terminal object is a single silent record whose solutions are "periodic part + mirror defects" (§119(c)); the census
of every line is governed by the size of that terminal family — corrected since §119(d): binomial `2^{0.52N}` at `|Y| = N/4` (§120(b)) and above `2^{N/2}` at `|Y| = N/2` (§127(d)), not `3^{N/4}`.

### NEXT ACTION (the sharp checkpoint)
**NEXT (after §150): the safety map at 8193 covers every line pierced by a full class or a sub-polygon class (rank-one words); rank-`≥ 2` words on a positive fraction of a class are locators on the rank-one variety, (IB)-type; what remains is (IB′) (field), ★ (field), and the ring-side closures (§149's digit law for `(0,j')`, level 2, (A1′)). Earlier: NEXT (after §149): ring side — extend the valuation method to `(0,j')` (digit law of the even power sums of `c`) and to level 2 (§144(a)); field side — (IB′) needs a global argument beyond the link dichotomy. Earlier: NEXT (after §148): (IB′) is now "the incidence hypergraphs `ℱ_c` are not design-like": a global argument is needed (the local Segre bounds saturate at one label). Candidates: the joint structure over all twists `c` sharing a core (the planes `Π_{T''}` for fixed `S` and varying `c` — the `c`-side Segre/Plücker geometry), and the second moment over the pencil of hyperplanes. Earlier: NEXT (after §147): §146(d)'s hypothesis is closed by §147; remaining: (i) the attack half's distinctness for the quadratic pencil with designed twists (★′); (ii) (IB′) — the accidental incidences, TIV-shaped; (iii) over the ring: `|c| = 4` designed twists with cyclotomic `q` (Lam–Leung), the multi-generator identities, (A1′). Earlier: NEXT (after §146): (i) the attack half at 8193 is now a quadratic pencil with designed twist curves (§146(e)(iii)) — its distinctness is ★ for products at a field point; (ii) `|c| = 4` over the ring: `q ∣ A_c − yB_c` with cyclotomic `q` is a vanishing-sum condition on 4 points, Lam–Leung; (iii) whether a quadratic form can vanish on all locators `\{W̃_S\}` without vanishing identically (§146(d)'s hypothesis) — the last structural gap before (IB′). Earlier: NEXT (after §145): the ring side is the only symbolic frontier left for the census-bearing pencils — (i) the multi-generator minor identities (§142(c): a two-level tower relation between `p_1(T'')` and `p_1(T''^2)` and their dilation conjugates; the target is a rigidity beyond Kronecker, e.g. via the fold identity `p_2 = p_1(T''^2)` on the difference `σ_3x − x^3`); (ii) level `≥ 2` (§144(a)); (iii) (A1′) as a polyphase-rank statement (§144(c)). The field side is (IB) (§145), TIV-shaped, with no known symbolic route. Earlier: NEXT (after §144): (iii) the field statement (IB) isolated with its equations, heuristics and the coincidence families (§145); then the ring side: the multi-generator identities (§142(c), §144(a)) and (A1′) as a rank statement (§144(c)). Earlier: NEXT (after §143): (ii) deeper levels and (A1′) (§144); (iii) the field statement (IB) isolated with its equations and heuristics, now including the gapped-twist and restricted self-pierced coincidence families of §143 (§145). Earlier: NEXT (after §142): (i) the sets `T ⊉ D` (§143): the missing defect points as free points on the polygon, via the augmentation `T ∪ D` pierced at rung `M+1−m` with `m` extra vanishing coefficients; (ii) deeper levels and (A1′) (§144); (iii) the field statement (IB) isolated with its equations and heuristics (§145). Over the ring, the multi-generator minor identities (§142(c)) need a rigidity beyond Kronecker (a two-level tower statement). Earlier: NEXT (after §140): the incidence bound of §140(d) — over the ring for cyclotomic words by Lam–Leung on the bilinear vanishing sum `⟨Ω(W',c), Φ⟩ = 0`; at the prize (`𝔽_p`-words) it is a hyperplane-section bound for the Plücker image of the 256-gon's subsets, the field-side residue in its final form. Then `T ⊉ D`, deeper levels, (A1′). Earlier: NEXT (after §139): (i) close §123's free-row pencils over the ring: show `a_1b_2 = a_2b_1` (§139(d)) has no solutions with `|c| ≥ 4` by Lam–Leung on the product identity, and that sets not containing the defect `D` carry no census (§128(c) alignment); (ii) push the lift-minus-point descent to deeper levels (`μ_{M/4}`-periodic minus a point, four collapsed rows); (iii) (A1′); (iv) the field: the balancing steps are TIV-type accidents at conductor 256. Earlier text: `[X]` Claim A is false (§138(c)). NEXT: (i) prove (A1′) (§138(f)): a coset-free self-pierced `U` contains a `μ_{M/2}`-coset up to `f(q)` points (isotypic splitting of the two codes of §138(b)); (ii) the smallest object: bound the distinct certificates `g(0) + Σ_je_{2j}(c)g(j)` over `(W' ⊆ μ_{128}, c ⊂ μ_{256}$ pair-free, $|c| ≥ 4)` satisfying the two identities of §138(e) — over `ℤ[ζ_{256}]` by Lam–Leung rigidity of each product of sums, then mod `p`; this is (S1-rec) at the base conductor and the whole residue of the census-bearing lines at 8193. Superseded text:** Prove Claim A (§137(c)): no polynomial `g̃(X) + X^{|S|−1}Γ(X^M)` with `\deg g̃ ≤ |S|−M−1`, `0 ≠ Γ`, `\deg Γ ≤ q < M`, vanishes on a set `S ⊂ μ_n` lying in `k ≥ q+1` cosets of `μ_M` with `1 ≤ |S ∩ \text{coset}| ≤ M−1` each and `|S| > M` — closed for `|S| ≤ M` and `q = 1`; use the rotations `U ↦ ωU` and the coset-by-coset reduction `Ψ(X, z_i)|_{S_i} = 0`. This closes (S1) for words on one residue class mod `M` at rung `M+1` over every field (§136(c)). Then §138 (several residue classes, rungs in `(M, 2M]`) and §139 (general pencils). Then general words: (BAL`_j`) for long words (§135(e)): a middle gap of `a−1` consecutive records of `T ⊎ R̂` forces the power sums off `Mℤ` to vanish below `d` up to bounded defects, `M = 2^{⌊\log_2(a−1)⌋}` — the per-residue-class convolution form for words on one class mod `M`; for short words (`r ≤ a`) the free-point route (§§133–135) is the tool — equivalently the PTE rigidity: a multiset `Y` with `σ̃_cY` and `Y^c` agreeing to order `(d−1)/c` for every odd `c` is `μ_M`-symmetric up to a bounded number of points (proved when `r(r+1) ≤ d−1`, §134(b)) — equivalently (S1-rec) (O026 §126(d)): for every pair-free twist `U ≠ ∅`, the twisted base pair `(ℓ_e^U, ℓ_o^U)` with a shared certificate has census, summed over `U` of a given size, at most a constant times the class size — then (S1) follows by induction on the rung, giving at rung 8193 at most 14 classes (§124(e)).** Everything else on the integral side is now a theorem: pencils pierced by a whole class are
classified (§124(d): census `C(N,r)` below the bracket edge, ternary at it, 1 beyond; the rank-one lemma and the pair-variation
nondegeneracy for `r ≤ (N−3)/2`), so the safety half is exactly the inverse statement that a pencil cannot be pierced by many sets
outside a few classes. Attack it in the recurrence/annihilator form (§121: `V_T ∈ Ann(s)` for a two-generated module; for pencils, the
wedge of the two window maps), with the tools that are proved: the distance bound `|T ∩ T'| ≤ t − a` for distinct certificates (§122(b)),
the energy-defect theorem for rows with a low-index coefficient (§122(c)), the decimation of the recurrence (§121(e)), the shell and
mirror theorems. The margin is 3.8 bits (§123): no polynomial loss is affordable. On the attack side, ★ (distinctness of ternary sums
mod `𝔭` at conductor 256) is unavoidable at 8192 (§124(e)). Symbolic derivations only; no experiments or counts (instruction of
2026-09-06).

Do **not** re-derive: §115(b), §116(a)–(b), §116(e), §117(a), §120(b), §121(a),(e), §122(b),(c), §123(b), §124(a)–(d), Kummer pinning and the rung-3 pencil theorem (§151(a)–(b″)) — all `[P]`.
On the residue: a BKZ run is a search, not a certificate (§120(a)); do not launch the `2^{68}`–`2^{84}` enumeration.
Do not repeat the norm/product-formula (Liouville) argument at any level of the prize's tower: it cleans a level only when
`|U_k|^{φ(n_k)} < p`; with all of a level's primes it is the floor 16 of §125(d) (§130(a)). Do not repeat any norm- or
uncertainty-based bound on TIV beyond the floors `16` and `⌊h_k/2⌋+1` (§130(b)).
Do not repeat Newton–Galois on a word of degree `d > a`: it yields swap classes indexed by the free low records, not a count (§131(e)).

**F001 lane, what §151 adds to (S1) (2026-09-06).** (i) Kummer: at rung `2^s+1`, rate ½, only the `x^k` lines `m ≡ 0 \pmod{2^{s+1}}` are
pierced (31 lines at the menu); §125's exact descent is the window `[1, a−1]`, which is empty there — the live windows are mid-range with a
defect. (ii) The pencils `⟨V_{D'}, X^M V_{D'}⟩` are pierced *exactly* by their class at every `M` and every `a ∈ (M, 2M)`: rank 1 exposes the full
shell `e_1..e_{M−1}` of the multiset `T ⊎ D'` and the shell theorem finishes — the template for (S1) is *make the rank condition expose a
shell*. (iii) The general free-row pencil at rung 3 is its class plus one-condition families (`|D''| = 2`, a `2×2` determinant on the base)
attached to special members, each with **one certificate**: (S1) should be stated for certificates, not sets — *a pencil's bad set is its
class's ratio image plus at most (number of special members) points*. (iv) Beyond the bracket edge the rung-`a` window of a class is a rung-3 window of its base, and the sub-families that carry a varying
certificate are cut by *linear* (Lam–Leung) conditions on the base pattern: the census is `3^{n_b/4}` for a certificate linear in the pattern
(`e_1`) and the family size for a cubic one — at the menu `real12 = \{p_1, p_2 \text{ real}\}` has `2^{124.14}` members, level with the
`μ_{8192}` class, `3.9` bits under the budget; (S1) at the answer point is a statement about the linear families of every class; the decision procedure finds nothing on the other
order-two symmetries, and the rung-5 (`μ_{2048}`) censuses are the `μ_{4096}` ones times a small constant (§151(g)). (v) Sparse-regime
primes for horizon tests: `𝔽_{40961}`, not the Fermat prime `𝔽_{65537}` (`ζ = 2` there). Harness `experiments/o026de_kummer_pencil_horizon.py`; scratch C programs named in its docstring.

## What is proved and harnessed (do not redo)

| result | where | harness |
|---|---|---|
| ℤ-safety(3), every prime power | O026 §§79, 86; `THE_GEOMETRIC_PROOF.md` | `experiments/o026ce_geometric_proof.py` |
| unit criterion, rigidity of 12, alignment `[M]` | §§97–98 | `o026cg_alignment.py`, `o026ch_unit_criterion.py` |
| TIV count in the dense regime; sparse-regime audit; ideal-lattice form | §§101–104 | `o026ck`–`o026cn` |
| one bracket up certified by Minkowski; per-prime residues | §§106–107 | `o026cp`, `o026cq` |
| O2 in closed form; fold → conic; integral/modular dichotomy; trace of a unit; Barker | §§109–114 | `o026cs`–`o026cx` |
| two-term lines, answer point `a* = 8193` | §115 | `o026cy_two_term.py` |
| periodic side of O2 closed; Galois shells; ground truth `(16,8,4)/𝔽_17` | §116 | `o026cz_periodic_lines.py`, `o026cz_ground_truth16.py`, `o026cz_ternary32.py` |
| reciprocal lines; silent middle record; gap theorem stated | §117 | `o026da_reciprocal.py` |
| ground truth, every line, `𝔽_97`/`𝔽_113`, rates ½ and ¼ | §118 | `o026db_ground_truth_pairs.py` |
| the descent; terminal family at `N = 16, 32` | §119 | `o026dc_descent.py` |
| lattice cost reconciled; terminal family at `N = 64`; mirror theorem; decimation | §120 | `o026dd_terminal64.py` |
| the annihilator module; (SPLIT); decimation of the recurrence | §121 | none (symbolic, by instruction) |
| apolarity; distance `⟹` bracket; energy-defect theorem; the unit rows | §122 | none (symbolic, by instruction) |
| the pencils: Bezoutian form, free-row pencils, fibre-free census, 3.8-bit margin | §123 | none (symbolic, by instruction) |
| pencils on a class classified; rank-one lemma; (ND₂) by pair variation; ★ unavoidable at 8192 | §124 | none (symbolic, by instruction) |
| TIV in hand: exact even/odd descent; level-wise TIV; the field content located | §125 | none (symbolic, by instruction) |
| the pencil descent: twisted base pencils with a shared certificate; (S1-rec) | §126 | none (symbolic, by instruction) |
| the four tools on (S1-rec): Kummer law of a line, chord product, energy stops at `j = 4`, additive energy | §127 | none (symbolic, by instruction) |
| the overlap: augmentation for every line; set and line as one configuration; aligned defects bounded | §128 | none (symbolic, by instruction) |
| the places of the descent: transfer determinant a 2-unit; spectral split; twist's odd frequencies nonzero over `ℤ[ζ]`; reach of the norm transfer | §129 | none (symbolic, by instruction) |
| the twist condition directly: RS-code form of TIV, BCH floor, Wronskian theorem, shadow form | §130 | none (symbolic, by instruction; one identity check in-text) |
| the fibre theorem: Padé form of the star, swap classes, class-constant certificate, census `≤ 1` for words of degree `≤ a` | §131 | none (symbolic, by instruction) |
| alternatives to counting: distance dichotomy, cores and fibres, torsion-coset framing | §132 | none (symbolic, by instruction) |
| the free points: middle gap = bottom gap with `d−a` free points, certificate = first discrepancy, fold hyperbola | §133 | none (symbolic, by instruction) |
| Galois-equivariant free points: polygon free points and periodic pierced sets for `r(r+1) ≤ d−1`, census bound; odd-rung certificate | §134 | none (symbolic, by instruction) |
| (GN) subgroup; Galois-generated power sums; odd part of `Y`; top-supported words closed; regime map | §135 | none (symbolic, by instruction) |
| the block theorem: decimated words at rung `M+1`, invisible twists, self-pierced residue, field-independent reduction | §136 | none (symbolic, by instruction) |
| self-pierced sets: three forms, `|S| ≤ M` and `q = 1` closed, Claim A stated with codimension `M−q−1` | §137 | none (symbolic, by instruction) |
| the finer layer: `[X]` Claim A, factorization and two-MDS criterion, half-coset counterexample, self-similarity to (S1-rec) at the base conductor | §138 | none (symbolic, by instruction) |
| the finer layer closes over the ring: lift-minus-point descent, (A′),(B), Lam–Leung `|c| ≤ 2`, census `≤ 2^{125}` for the class-0 two-term line; free-row pencil reduction | §139 | none (one identity check in-text) |
| the census-bearing pencil reduced: attacker's free coefficients, small twists, Plücker incidence for half-coset twists, the map | §140 | none (symbolic, by instruction) |
| Plücker coordinates of `T''`: monomial pencils ⟺ one minor of the even/odd record matrix; `(0,1)` closed by Newton–dilation–Kronecker | §141 | none (symbolic, by instruction) |
| one free point, two silent records: augmentation lemma, `E − yO ∈ K_φ`, tower generators, structured attacks, (IB), self-similarity | §142 | none (symbolic, by instruction; two identity checks) |
| the unaligned sets: completion at rung `M+1−m`, evaluation rows, aligned certificates for small/independent twists, gapped and restricted self-pierced residue | §143 | none (symbolic, by instruction; toy identity check) |
| deeper levels (codim `2^k−1`), `(0,1)` at level `k` as free points, polyphase form of self-piercing, level-`k` unions, (A1′) as rank | §144 | none (symbolic, by instruction; exact identity checks) |
| the field statement (IB) isolated: three forms, sizes, heuristics, why no symbolic tool reaches, obligations | §145 | none (map; binomial formulas) |
| quadratic pencils force twists: `|c| = 2` bound, multiplicativity, `q ∣ A_c − yB_c`, designed twist-classes, extremal census `≥ 1.25·C(128,62)`, (IB′) | §146 | none (symbolic, by instruction; exact identity checks) |
| locator-spanning theorem: symmetric powers of subset locators span; forcing on an `(m+2)`-sub-polygon ⟹ forcing everywhere | §147 | none (symbolic, by instruction; exact identity checks) |
| link dichotomy: Segre-quadric model of one-label extensions, `≤ 2` or full star, propagation, `|ℱ_c| ≤ 2C(124,m−1)/m` | §148 | none (symbolic, by instruction; exact identity check) |
| valuation method: `(0,2)` minor impossible over `ℤ[ζ_{256}]` by 2-adic valuations of `6p_5 = 5p_3(p_2+2P)` | §149 | none (symbolic, by instruction; identity checks) |
| block theorem for arbitrary directions `Δ`: `\mathrm{row}_i = Σ_λ g(λ)(V_UΔ)_{i+λM}`, `Δ`-self-pierced residue | §150 | none (symbolic, by instruction; exact identity check) |
| Kummer pinning; the exact pencil families; the census of silence at conductor 32; the general free-row pencil | §151 | `o026de_kummer_pencil_horizon.py` |

Lean (`Proxigap/`): the reduction MCA ⇒ list kernel, interior/Newton majorization, the `R_2 = 2s²−s` energy — std axioms,
0 sorry. Root `Proxigap.lean` is shared; do not commit it without sync.

## Corrected / do-not-repeat

- THE_PROOF §9 / CHAIN_PAPER Theorem B / PRIZE_GRAPH §1 answer point `a* = 2^{s*−1}+1` — **one bracket too optimistic** (§115).
- "Two-term lines do not beat the coordinate line" (§109/§112) — true only at conductor 16, `[X]` as a statement (§115(c)).
- "The coordinate line is not extremal at ρ = ½" (§110(b)) — a modular accident at `p = 97`, retracted (§112).
- "No pair-free set is flat" (§97) — false at `n = 2, 3, 7` (Barker), retracted; the sporadics are Barker sequences (§114).
- The naive 2-gap lemma "`e_u = e_{u+1} = 0 ⟹ μ_2`-periodic" — false with defects (§119(a)); the gap theorem is about census.
- §119's (L2) bound `N^{O(1)}3^{N/4}` on the terminal family — **false** at `N = 64` (§120(b)); the family is binomial, `2^{0.52N}`.
- "One BKZ run decides the residue" (corpus) — a search guarantee, not a certificate; BKZ-40 does not even reach the Gaussian heuristic in dimension 128 (§120(a)).
- Every margin computed on `x^k` lines (§§119–122: "33 bits", "`2^{67}` vs `2^{128}`") — **`[X]`**: pencils leave 3.8 bits (§123). The ground truths of §116(c), §118 tested `x^k` lines only.
- The certified enumeration for O3 at BLS12-381 `r` costs `≈ 2^{84}` nodes on a BKZ-40 basis — do not launch it (§108 addendum).
- No sup-norm Fourier bound certifies TIV-freeness in the prize's sparse regime (§103); the 3-adic unit laws were retracted
  at larger conductors (§§71–74).

## Scope discipline

The Johnson bound is proved, so deployed FRI/STIR soundness is not at stake; the open core is the above-Johnson-to-capacity
frontier at the exact answer point. Work symbolically first; measure only what has no closed form; run every census from the
horizon (the smallest conductor where the phenomenon is visible) before stating a closed form. Every new result: a numbered
section before `## AUDIT` in the round note, an audit row, a chart bullet, a passing harness in `experiments/`, then commit and
push (`AGENTS.md`). Retractions stay in the text with `[X]`; nothing is deleted.

## Reading order

`LANDING.md` → `PRIZE_GRAPH.md` (§1 answer point, §1½ the safety proof, §2 the graph) → `THE_GEOMETRIC_PROOF.md` →
`THE_BAND_THEOREM.md` → `notes/PRIZE_PROOF_O026_20260902.md` §§109, 115–119 → `THE_GENERAL_CHAIN.md` (the ledger) →
`THE_BOOLEAN_CHART.md` §16. Older tracks (`cover_note.md`, the monodromy execution, `SAFETY_2ADIC.md`) are superseded where
they conflict; a later statement wins.
