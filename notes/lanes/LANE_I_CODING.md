# Lane I — information / coding theory (started 2026-09-20 by the orchestrating session; to be taken over)

*Same rules as the other lanes (`notes/lanes/README.md`): symbolic only, no experiments, no enumeration of families, corpus
first, tags `[P] [T] [M] [C] [D] [X]` and field tags `⟨any⟩ ⟨0⟩ ⟨r⟩` on every statement, nothing deleted, no model identifier in
any file, the taking-over agent writes only to this file and never commits. **The prize is not proved.***

## State of the lane (keep current; last update: round 1 of the taking-over agent, 2026-09-20)

- **Purpose.** Re-state the whole problem in the language of classical coding theory, so that (a) every proved link gets a
  standard name, a standard proof and a literature; (b) the open links become questions that coding theorists recognise;
  (c) tools that the corpus has never used are identified and tried. Source: orthocentre note §211–§213 (and §212).
- **Proved so far (in the note, re-stated in I1–I3 below):** the dictionary I1; the two interleaved-decoding theorems and the
  sharp list-size bound by burst rank (§211); three ranks `ρ_L, μ, k`, `μ + k ≤ p` (§212); rung `=` Singleton defect, monomial
  lines `=` twisted RS codes, ideal pencils `=` pencils of deep holes, product code with Fourier-twisted metric (§213);
  new here: I3.1 (bases live on a punctured-and-shortened code), I3.2 (collisions `=` a line meeting codimension-2 secant flats),
  I3.3 (exact character formula for the census of an ideal pencil).
- **Round 1 of the taking-over agent (2026-09-20).** I1 brought up to date through §224 (with "**no standard name**" written
  where there is none); **I3.4** names §224's `L^2` identity; **I3.5** puts I3.1 in the point metric and shows every classical
  list-size theorem is vacuous on bases; **I3.6** (target I5.1(v)) proves *why* — the classical theory is `GL_M`-equivariant
  and the point metric is not — and replaces the missing theorem by the **coset lemma**, an exact layering of Step B;
  **I3.7** (target I5.2) gives the first unconditional per-pencil inequality on bases (the direction count). **I6′** logs the
  first literature pass (authorised 2026-09-20). **I0′**: everything parametric from here on; the prize numbers live only in **I9**.
- **Round 1, third task (Step B-2).** **I7**: the GGR frame adopted as the standing frame for Step B under two flags
  (column vs twisted weight; binary linear vs RS). **I7.1** — A's layer grading and the coset grading are **one grading**
  (`j_I = j_A − 1`); A's free base unit is the coset lemma at `j_I = −1`; A's `w_j ≈ (ρσ)^j` is the diagonal `p = 2e` of
  `w(p,e) ≈ ρ^eσ^{p−e}`. **I7.2** — new lemma: the subset-product map is *exactly* equidistributed when `\gcd(s,n') = 1`, so
  **(Step B-2)'s right-hand side is exact and its equality case is settled**; what stays open is only the upper bound for the
  other non-collapsing functionals. **I7.3** — the frame **cannot** reach (Step B-2) (transversality; GHW is its input, and
  on MDS codes that input is information-free). **I7.4** — what it does bound: radius invariance, per-parameter multiplicity.
- **Round 1, fourth task — (Match) checked (I8).** The `p = 2` structure statement is **true**, but it is
  **Rédei–de Bruijn–Schoenberg**, not Lam–Leung (whose Main Theorem is about the *weight set*, and whose Remark 5.3
  declines the structural form); `notes/audit_refs_listdecoding.md` §2.2–§2.3 banked this correction in July with a
  four-line proof. (Match) is a **special case of Laurent**, effective because at `p = 2` there are no non-degenerate
  subsums of length `> 2` — *known, with a citation*. `ρ_π = K/2 − \dim(W_π ∩ \ker A^⊤) ≤ \min(K/2, N)`, so `K ≥ 2N` is
  a free necessary condition that reproves §232 item 4 in one line; and §232's table row 3 has `ρ = 15 > N = 10`, which
  is impossible (`[X]`, I8.4). Amoroso–Viada now give torus bounds polynomial in the degree — §193's "Laurent has no
  usable constants" is out of date in dimension `> 1`.
- **Round 1, fifth task — the abstract question behind (Rank-core) step 5 (I10).** The currency is the **invariance
  group**, not the modulus: conditions factoring through `b \bmod 2^t` cut `(ℤ/2^m)^d` by at most `2^{td}`, **however many
  there are** — so bounded-modulus conditions can never close a family of positive `2`-adic dimension. Two caps,
  `\min(Σ j_i,\, d·j_{\max})`; the exact count is the **Smith profile / chain-ring type**, not `Σ j` and not a rank.
  **But the arc and depth laws are not congruence-type** (their "mod `2`" is in the coefficient ring; the exponents carry
  `b` in full), so they are uncapped and their obstruction is transversality, not budget — the framing needs that
  correction, and no budget argument closes *or* kills step 5. Standard names: the **type** of a code over a chain ring
  (not a generalized Hamming weight — same ring as §221, different invariant), and **Construction D′** for mixed moduli.
- **Round 1, sixth task — (Rank-core) vs (K) (I11).** They are one characteristic-zero object reduced at two primes of
  **opposite splitting type**: `2` is totally ramified (`ℤ[ζ_n]/(2) ≅ 𝔽_2[π]/(π^{n/2})`, a chain ring of depth `n/2`,
  whose ramification filtration **is** the fold tower — §221's depth `=` fold), while `r ≡ 1 \bmod n` splits completely
  (`ℤ[ζ_n]/𝔭_r ≅ 𝔽_r`, depth `1`, the uniformiser `ζ−1` becomes a **unit**). So (Rank-core) is a filtration statement with
  an invariant to induct on, and (K) is a finiteness statement with none — *not two instances of one problem, but the two
  extremes of the splitting type of one scheme*. **(K) is a dimension statement, not a counting statement**: the census
  over `𝔽_r` is either `≤` the characteristic-zero degree (Bézout) or `≥ r(1−o(1))` (Lang–Weil, uniform in the degree),
  with nothing in between — so it adds `0` bits or `≥ \log_2\lvert F\rvert` bits and **no counting argument can decide
  it**. Standard name for the structural half: **`ℤ_4`-linearity** / Hensel lifting; list sizes under reduction are
  `[NOT FOUND]` as a coding topic.
- **Round 1, seventh task — effective Tate–Voloch for tori (I12): both answers are no.** Effectivity: the only effective
  bound is the conductor-dependent **Liouville gate** `v_𝔭(x) ≤ φ(h)\log B/\log r` (no alias iff `B^{φ(h)} < r`) — which
  is the corpus's own mass-against-floor gate, re-derived; conductor-*independence* is exactly Tate–Voloch's content and
  exactly the ineffective part. Worse, `r ≡ 1 \bmod n` makes every `ζ ∈ μ_n` Teichmüller, so the Frobenius mechanism
  powering Tate–Voloch's effective step yields **no equations** — the protocol's own FFT condition disarms it. Uniformity
  over families: `[NOT FOUND]` (Voloch's Oct-2025 survey records the conjecture as uniform in the *point*, not the
  *variety*). **And it would not close (K) anyway**: Tate–Voloch bounds how close a point *off* `X` can come; (K) is the
  *dimension of the fibre* (I11.3). **(K) is out of reach of the current literature, structurally.**
- **Round 1, eighth task — Dvornicich–Zannier 2002 (I13): the vacuous form. Stop hoping.** Two independent restatements
  say the paper obtains *"the same inequality"* as Conway–Jones *"in terms of the number `k` of roots and their common
  order"* — **no term in `ℓ`**. And the decisive form is refuted outright: `1 + i + i = 1+2i` is a **minimal** vanishing
  sum of three `4`th roots of unity modulo the prime `(1+2i)` above `ℓ = 5`, so `k ≥ ℓ` is false, in exactly the regime
  the lane would use (`±1` coefficients, repeated exponent). No conductor-free form can exist: `1 + g^u + g^v = 0` is one
  equation in `n^2` pairs, so `3`-term aliases are excluded only *quantitatively*. **The mass gate is the only tool there
  is**, conductor by conductor.
- **Round 1, ninth task — §244's product gap (I14).** It *is* the key equation, and the central object has three
  standard names: **the solution module of the key equation** (Fitzpatrick 1995, with its Gröbner basis) `=` **the kernel
  of the syndrome pencil in Kronecker form**, whose *minimal indices* are the corpus's own `ε_i`, `=` a **rational normal
  scroll**. So §199.4's kernel scroll is that module truncated at degree `t`, and **(Q) is "the split points of the
  scroll are the periodic ones"**. Uniqueness holds iff `\deg σ + \deg ω < N` — the census lives just past it, as §168
  Thm 3 does. Padé's **block structure** names the integrality objection of chain note §4 but does not remove it, and no
  Padé/key-equation invariant can see splitting (all are field-extension invariant). **Decisive negative:** for any `Λ`
  with `Λ(0) ≠ 0` and any `Ω`, `S := ΩΛ^{-1} \bmod z^N` solves the equation — **the gap alone imposes nothing on the
  unknown factor; there is nothing to deconvolve.** All the content is in the pencil restriction on `S` and the split
  hypothesis on `Λ`; the blind-deconvolution literature agrees (unidentifiable without side information). One remark
  transfers: spectral factorisation's all-pass ambiguity `z_0 ↦ 1/\bar z_0` is, for self-inversive locators (§219.2), a
  **symmetry rather than an ambiguity** — which is why the mirror yields a second equation, not a second solution.
- **Round 1, tenth task — the scroll under the fold (I15).** The even/odd split is **restriction of scalars along
  `F[w] ⊂ F[z]`, `w = z^2`**, and that one mechanism answers all four parts. (a) The `2×2` system is multiplication by
  `S` in the regular representation — a **matrix key equation / vector Hermite–Padé** problem of order `N/2`, solved by
  an **order basis** (`σ`-basis, Beckermann–Labahn 1994); it had to be the multisequence equation, because folding *is*
  interleaving. Rank `2 → 4`. (b) **Descent law: the rank doubles and `Σε` is conserved (`= N`, the McMillan/Forney
  degree)** — after `k` levels, `2^{k+1}` indices summing to `N`, in the shifted grading `s ∈ \{0,1\}^{2^k}`; the
  invariant is the Hilbert function, not a bijection of indices. (c) **Splitness becomes a norm**:
  `Λ_0^2 − wΛ_1^2 = Λ_{T^2}`, split over `μ_{n/2}` with multiplicities, and the fibre of the descent is exactly §202's
  **sheet group**. It survives but stops being linear. (d) **The uniqueness boundary is exactly conserved** — the excess
  `2t − N` is unchanged, so the descent moves neither towards nor away from unique decoding.
- **Round 1, eleventh task — the excess, and the three `ℤ/2`s (I16).** (a) `e = L − q` is a **plateau in the linear
  complexity profile of `Λ_T`**, i.e. a **non-normal Padé block**; the law becomes *(Padé block size) `+ \mathrm{def}_M(T)
  ≤ M−1`* — **a split locator cannot be both far from periodic and low in linear complexity** — and both equality cases
  check (full coset: complexity `0`; coset minus a hole: geometric, complexity `1`). Route offered: `q ≥ \mathrm{def}`
  and `L ≤ M−1` separately. **Scope catch:** as stated the law needs `M` primitive (a `μ_{2M}`-periodic `T` gives
  `e = 2M−1`, `\mathrm{def}_M = 0`). (b) The three roles are confirmed and separated by *type*: an **element** of `μ_n`
  (parity), an element of `\mathrm{Aut}(μ_n)` (mirror), a **torsor** of sections of the squaring cover (sign/spin). The
  sheet obstruction is the **extension class** of `1 → μ_2 → μ_n → μ_{n/2} → 1` in `H^2(μ_{n/2};μ_2) ≅ ℤ/2`, non-zero,
  and its cocycle is the **binary carry** `c(b,b') = 2^{m−1}[b+b' ≥ 2^{m−1}]` — *a third carry*, distinct from §221.2's
  `H^1` Galois carry and from NS1003 §54–§55's. "Spin" is the right picture (the two sections are the circle's two spin
  structures) and the wrong attribution. And the two steers are **one steer**: `e_1(T) = Σ_yε_y\sqrt y` makes LO's signs
  literally the sheet variables, so "use the CLT" is "average over the sheet torsor" — inverse-LO-for-locators is banked
  at O026 §165, so the contribution is the *variable*, not the tool.
- **Round 1, twelfth task — vanishing vs concentration (I17).** `e_j(T) = \hat N_j(χ_1)`: the record **is** the Fourier
  coefficient of the subset-sum distribution at the primitive character, and exact vanishing already has an exact
  structure theorem (Rédei–de Bruijn–Schoenberg), so **no anticoncentration statement is missing**. The coding form is
  the **shell identity** `N_j(v) = \frac1nΣ_uζ^{−uv}e_j(T^u)`, graded by `v_2(u)` — *the shells of the coset weight
  distribution are the levels of the fold tower*. Flatness of `N_j` is Delsarte's dual-distance condition; **our
  hypothesis is one shell of it**, so it is strictly weaker and **MacWilliams/Pless/Delsarte are shell-blind** — the
  mechanism behind the corpus's measured lossiness. **(b) The Nguyen–Vu/Nguyen–Wood transfer is not on the critical
  path**: consecutive vanishing `⟹` periodicity is banked exactly (NS1003 §65's gap theorem, char `0`, no prime
  condition); localisation belongs only to the counting branch — *redirect A and G*. **(c)** The gate/Halász partition
  holds (minimum-distance certificate vs weight-distribution bound) and the **third object is the exact-identity layer**,
  here the shell-graded inversion — the only one of the three in which the tower is visible.
- **Round 14 — fold = logistic/Chebyshev, circle codes, tilings, twindragon, Games–Chan (I18).** All five readings are
  already banked or are banked negatives; **no tool transfers**. Circle-code proximity results are the domain-agnostic RS
  results up to Johnson (circle codes are a customer of a `μ_{2^m}` theorem, not a supplier). Citation fixes:
  Coven–Meyerowitz **Lemma 1.3** (not T1/T2); **Fan–Fan–Shi 2016** for tile `⟺` spectral in `ℤ/p^n` (not Łaba);
  Krasner–Ranulac is digit factorisations, not the Hajós property; twindragon base is `−1+i`. Open: de Bruijn 1953 vs 1955;
  `lit_sweep20` :331 is stale against `L.hlp24_circle_starks`.
- **Nothing in this lane proves (Q).** Its value is language, tools and referees.
- **Every attribution to the literature is from memory and unverified** (list in I6). A literature pass needs network access
  and the user's go-ahead; until then cite nothing as fact.
- **Open targets, ranked:** I5. **Questions for the other lanes:** I4 (prepared 2026-09-20, **not dispatched** — the user stopped the round; do not restart agents without the user's say-so).

## I0. Conventions

`n = 2^{20}`, `N = 2^{19}`, `C = RS[μ_n, N]`; fold by `M = M_h` (`= 8192` at the prize): `n' = n/M = 128`, `k' = N/M = 64`,
`𝒞 = RS[n', k']`, `d' = n'−k'+1 = 65`, `m = n'−k'−1 = d'−2 = 63`. Parity-check columns `h_y = (1, y, …, y^m)`, `y ∈ μ_{n'}`: `n'`
points of the rational normal curve `𝒩 ⊂ ℙ^m`. Rung `a`: agreement `N + a`. Census unit `C_1 = \binom{n'−1}{m−1} = \binom{127}{62}`,
budget `B = ε|F| = 2^{126.857} = 13.28\,C_1`, known lower bound `2.74\,C_1` (Lane A, A5.3; **but see the audit flag in the README:
the `π`-pencil may be the known extremal line**). Three ranks: `ρ_L(γ)` (syndrome pencil of the line), `μ` (error array of one
certificate), `k` (locator array). A *core* has `\mathrm{supp}\,E = T`. `Y_f` full error cliques, `J'_f` fully agreeing cliques,
`p` partial cliques, `e = m − |Y_f|`.

## I0′. Parametric conventions (standing constraint: no prize constant inside any statement)

*From here on every statement of this lane is written in these symbols; the prize numbers are substituted once, in **I9**.
`I0` above is that instantiation and is kept for reference — nothing is deleted.*

`n = 2^ν` the domain order, `N = ρn` the dimension (`ρ` the rate), `C = RS[μ_n, N]`. Fold by `M = 2^κ ∣ n`: `n' = n/M`,
`k' = N/M`, `𝒞 = RS[n', k']`, `d' = n'−k'+1`, `m := n'−k'−1 = d'−2`. Parity-check columns `h_y = (1, y, …, y^m)`,
`y ∈ μ_{n'}`: `n'` points of the rational normal curve `𝒩 ⊂ ℙ^m`. Rung `a`: agreement `N+a`; **full window** `a = M`.
Census unit `C_1 = \binom{n'−1}{m−1}`; budget `B = ε\lvert F\rvert`. Three ranks `ρ_L, μ, k`; a **core** has `\mathrm{supp}E = T`;
`Y_f` full error cliques, `J'_f` fully agreeing cliques, `p` partial cliques, `e = m − \lvert Y_f\rvert`; `M_1` the primitive
period (depth) of a core. A **base** `T` has `\lvert T\rvert = eM`, no full clique, and profile `m_y = \lvert T ∩ C_y\rvert`,
`1 ≤ m_y ≤ M−1`, on its `p` partial labels.

## I1. The dictionary `[P]` `⟨any⟩` (proofs: orthocentre note, sections cited)

| prize | coding theory | where |
|---|---|---|
| code on `μ_n` folded by `M` | `M`-interleaved `RS[n',k']`; product code `F^M ⊗ RS[n',k']` | chain T3(a); §190.3; §213.4 |
| clique | column; a periodic certificate is a *burst* (column error) | §211.1 |
| full window `a = M` | burst weight `m = d'−2`, the Metzner–Kapturowski radius — in every octave, at every rate | §211.1 |
| `ρ_L(γ) = \mathrm{rank}\,Σ(γ)` | burst rank of every periodic certificate at `γ` | §211.1 |
| carrier `×` envelope | rank-one burst: interleaving gains nothing (`2t − μ ≤ d'−2`) | §211.2 |
| `C_1` | list size of a rank-one burst with direction on `𝒩`; in general list `≤ \binom{n'−ρ}{m−ρ}`, sharp | §211.2 (Lane G, G2.2) |
| layer-one census | points of a line of `ℙ^m` on the `\binom{n'}{m}` secant hyperplanes of `n'` points of `𝒩` | §211.3 |
| more than `1.512\,C_1` clique certificates | the line is rank one | Lane G, G3 |
| rung `a` | Singleton defect `≥ a` of the one-dimensional extension `C ⊕ ⟨u+γw⟩`; rung one `⟺` not a deep hole | §213.1 |
| monomial line `(X^N, X^{N+t})` | twisted RS code, hook `N`, twist `t`, coefficient `γ`; `t = 1`: non-MDS iff `γ = −1/e_1(J)` (Roth–Lempel) | §213.2 |
| ideal pencil (two-point functionals) | pencil of Cauchy-kernel deep holes `ℓ_γ/q`; census `=` distinct subset-product ratios | §213.3; O026 §167 |
| deep hole | syndrome point on no secant hyperplane; the polygon points stay an arc | §213.3 |
| holes | zeros of the clique Fourier transform of a first-factor word (BCH bound on the clique) | §205.3; §213.4 |
| twisted set | burst of the *finer* interleaving (`M/2` rows, `2n'` columns) at radius `d''−3`, rank-two pattern | §211.4 |
| padding / monotonicity | defect `≥ a ⟹ ≥ a−1`; `\mathrm{Bad}(a) = ⋃_{a'≥a}\mathrm{Bad}^{\rm core}(a')` | §206.5 |
| safety count | second generalized Hamming weight of a locator code | O026 §151(c) |
| the answer | gap to capacity `a^*/n ∈ [H(ρ), 2H(ρ)]/\log_2(ε|F|)` given (Q_M) + Step B | §213.5 |
| **the three ranks `ρ_L, μ, k`** | `ρ_L` = burst rank of the syndrome pencil; `μ` and `k` are **dimensions of two subcodes** (the evaluator subcode, the locator subcode), so every bound on them is a generalized-Hamming-weight statement | §211.1, §212 |
| **`μ ≤ p − e`** | **Wei's generalized Hamming weights**: `d_r(C) = ` least support of an `r`-dimensional subcode, generalized Singleton bound `d_r ≤ n−k+r` with equality for MDS. Here the shortened evaluator code `RS[p, p−e−1]` (`d = e+2`): a rank-`μ` subcode has support `≥ e+μ ≤ p` | §212.4; GHW banked at O026 §151(c), R145 §2; Wei confirmed I6′ |
| **`k ≤ e`** | the same for the punctured locator code `RS[p, e]` (`d = p−e+1`): support `≥ p−e+k ≤ p` | §212.4 |
| **`μ + k ≤ p`** | the two generalized-Singleton bounds added at rate `½` (`2m = n'−2`). The two codes are a GRS dual pair up to one dimension, so this *looks like* Wei's duality theorem — **left unnamed until the literature pass confirms it** (I6′) | §212.4(iv) |
| a core's two arrays have the same depth `M_1` | both subcodes are words of one `M_1`-fold interleaving — **no standard name** | §212.3 |
| `μ = k = 2` at depth one (the twisted sets) | the corner `p = e+2 = 4` of the `(μ,k)` triangle — **no standard name** | §212.3, §219.4 |
| **flatness** (rank two `⟺` the locator is constant on a virtual clique) | one linear relation across all cliques (a rank-two burst); in the deep-hole picture `f − c` has a full fibre over a point **off** the polygon — a deep-hole / MDS-extension incidence at a *virtual* column. **No standard coding name**; the row-space form is banked (O026 §137(a), §144(b)) | §219.1 |
| `\lvert V\rvert = 1`, `c = \lvert c\rvert V\sqrtε` | the locator is **self-reciprocal** (the *reversible-code* condition); the two consequences are ours | §219.2 |
| **the even-arc lemma** | a parity condition on arc-position profiles, extracted from a *sign-change count* at the archimedean place. **No coding name** — it is not an invariant of any code; the object it is extracted from is NS1003 §48(a) | §219.3, §223 |
| **the arc law** `Σ_sz^{δ(s)}Ψ_s = 0` | one parity check over the finite **chain ring** `𝔽_2[ℤ/M] = 𝔽_2[u]/(u^M)`: symbols are clique profiles, coefficients restricted to `\{1, z\}`. Classical frame: *codes over finite chain rings* — the frame is standard, the equation is ours | §220 |
| **depth law** `v_u(1_A) ≥ M−2^t ⟺ μ_{M/2^t}`-invariance | the ideals `(u^j) = ⟨(1+x)^j⟩` are exactly the **binary cyclic codes of length `2^κ`** (all repeated-root); by Lucas `\mathrm{wt}(u^j) = 2^{s(j)}`, so `d((u^j)) = 2^{\min_{i≥j}s(i)}`; depth `≥ M−2^t` `⟺` the profile lies in the **inflation (repetition) subcode** of the index-`2^t` subgroup, of minimum weight `M/2^t`. Classical frame: *repeated-root cyclic codes* (family confirmed, attribution not — I6′) | §221.1 |
| **(Rank₂)** | "every clique profile lies in the cyclic code `⟨(1+x)^{M−2}⟩`", whose minimum weight is `M/2` — one half-coset | §221.1 |
| **the carry cocycle `κ_g`** | the Galois action on profiles is a **monomial automorphism** of the chain-ring code: a valuation-preserving substitution `ψ_g` times a cyclic shift `z^{κ_g(s)}`. The automorphism group is classical; the shift being a `1`-cocycle is ours | §221.2 |
| (Rank₂) `⟸` one `p×p` minor of valuation `≤ 2` | **Smith normal form over a chain ring** (elementary divisors, Fitting ideals) — classical machinery; the relation system across conjugates is ours | §221.3 |
| **Theorem `R^{rel}`** (`2k` full fibres force `ω`-invariance) | the code-side name is **folding**: an `M`-folded RS code is the `M`-interleaved RS code on the quotient. `R^{rel}` says a degree-`m` map whose full fibres sit inside fibres of `X^M` *is* a fold — **Lüroth with cyclic monodromy** (§223); classical as a statement, effective (`2k` fibres, any field) as ours | §222.1, §223 |
| **the critical subgroup `H^*` and `δ^*`** | the largest subgroup of the code's cyclic **automorphism group** whose folded code still hides the budget — the folding parameter at which folding stops paying: `δ^* = (1−ρ) − 1/[G:H^*] − 1/n`, *each bit of soundness buys one label of horizon*. Closest classical shape: the folded-RS gap/folding-parameter tradeoff — **an analogy, not an attribution** | §216, §213.5 |
| **§224's `L^2` identity `‖e_j‖^2 = ‖e_{M−j}‖^2`** | `‖e_j‖^2 = A_j(0) − A_j(n/2)`, the *zero-lag minus half-period-lag periodic autocorrelation* of the `j`-subset-sum mask. **Not a Pless power moment, not a Delsarte dual-distance statement**; an autocorrelation of a *binary* sequence only at `j = 1`. See **I3.4** | §224 |
| "a flat set is far from Sidon" | the exponents fail the **`B_j` (Sidon of order `j`) condition**: `A_j(0) = \binom tj ⟺ B_j`; via the `B_h`-set ↔ code correspondence, the `ℤ/n`-code with the single parity-check row `(b_x)_{x∈T}` has many low-weight **balanced ternary** codewords | §224.3 |
| **the point (Fourier-twisted) metric** | the clique Fourier transform multiplies the product code's minimum distance from `d' = n'−k'+1` to `M(n'−k')+1`: **the twist is the whole gain of the fold**, not a nuisance. See **I3.6(a)** | §213.4; I3.6 |
| **the partial-burst metric** (the profile `(m_y)`) | between the column metric (bursts) and the point metric. **No classical theorem bounds a list by the profile, and none can be `GL_M`-equivariant** — I3.6(b); literature verdict `[NOT FOUND]`, I6′(v) | I3.6 |

## I2. The open statements in coding language `[C]`

- **Final theorem (form).** `\max_{\text{pencils } (u,w)}\#\{γ : s(C ⊕ ⟨u+γw⟩) ≥ a\} ≤ ε|F| ⟺ a ≥ a^*`, with `a^* = 8193` at the prize parameters.
- **(Q) — inverse theorem.** *On a smooth domain, a pencil of one-dimensional extensions with many members of defect `≥ a` is
  induced from the quotient code of the octave of `a`:* its bursts have rank one (`ρ_L ≡ 1`: (D′)) and its cores are bursts of
  the interleavings of bounded depth ((Rank-core)). Equivalently: *the tower of interleavings is the only linear structure on
  the minimum-weight words of `RS[μ_n, t+1]`.*
- **Step B.** The list sizes of bursts of rank `μ` at the radii `d−2−j` of the successive interleavings, summed along a pencil.
- **(K).** Good reduction at `r` of the scheme of light words (Lane C, C8: a stratified hypothesis (GR_r)).

## I3. First results of the lane

**I3.1 A base lives on a punctured-and-shortened code `[P]` `⟨any⟩`** (comb line, monomial carrier, full window; from §212.4).
The fast part of the certificate's codeword is `V_{J'_f}(Y)·q_σ(Y)` with `\deg q_σ < k' − |J'_f| = p − e − 1`: *shortening* at the
fully agreeing labels. The fast part of the locator is `V_{Y_f}(Y)·\tilde V^{(σ)}(Y)` with `\deg \tilde V^{(σ)} ≤ e − 1`: *puncturing* at
the full error labels. Hence **a base with `(p, e)` is a word, all of whose columns are partial, of the `M`-interleaved
`RS[p,\ p−e−1]` on the `p` partial labels** — redundancy `e+1`, Metzner–Kapturowski radius `e`, and the rank bounds of §212 read
`μ ≤ \dim + 1`, `k ≤ \text{redundancy} − 1`, `μ + k ≤ \text{length}`. At rate `½` puncturing and shortening are exchanged by duality
(§212.4(iv)). *Step B is a question about short interleaved RS codes of length `p ≤ n'` in the point metric.*

**I3.2 Collisions `[P]` `⟨any⟩`.** For a rank-one line with syndrome direction `[λ_γ] ∈ ℙ^m` and `H_S := \mathrm{span}\{h_y\}_{y∈S}`:
two certificates `S ≠ S'` carry the same parameter iff the line meets the codimension-2 flat `H_S ∩ H_{S'}` (or the certificate
is null). So **layer-one census `= \binom{n'}{m} − (\text{collisions})`, and distinctness `⟺` the line is skew to every flat
`H_S ∩ H_{S'}`**; for `|S ∩ S'| = m−1` these are the `(m−1)`-secant flats of the `n'` points. (★)-type distinctness statements of
O026 are skewness statements in `ℙ^m`.

**I3.3 The census of an ideal pencil, exactly `[P]` `⟨r⟩` / `⟨0⟩`.** With `λ(y) = (z−y)/(z'−y)`, `k = k'+1`: over `𝔽_q`,
`N(b) := \#\{J' : ∏_{J'}λ = b\} = \frac1{q−1}Σ_χ\barχ(b)\,e_k\big(χ(λ(y))_{y∈μ_{n'}}\big)` — no sieve is needed for subset *products*,
the elementary symmetric function does the inclusion–exclusion — the census is `\#\{b : N(b) ≥ 1\}` and
`Σ_bN(b)^2 = \frac1{q−1}Σ_χ|e_k(χ∘λ)|^2` counts collisions (banked in analytic form: O026 §164(c), §171). In characteristic `0`
the census is `\binom{n'}{k}` iff the `λ(y)` satisfy no relation `∏λ(y)^{m_y} = 1`, `m ∈ \{−1,0,1\}^{n'}∖0`, `Σm_y = 0` — a unit
equation on the rank-`≤ n'` group they generate; the structured relations are O026 §167's hubs. *The Li–Wan sieve proper is
needed only for additive conditions on distinct coordinates (subset sums: the ternary family, (★′)).*

**I3.4 §224's `L^2` identity, named `[P]` `⟨0⟩`** *(corpus first: the object and the expansion are **banked**; only the
symmetry is not).* Write `b_x ∈ ℤ/n` for the exponents of `T`, `t = \lvert T\rvert`, and
`A_j(X) := Σ_{\lvert S\rvert = j}X^{Σ_{x∈S}b_x} ∈ ℤ[X]/(X^n−1)` — the **`j`-subset-sum mask**, so `e_j(T) = A_j(ζ)`. Then
§224.2's `A_j(a)` is the **periodic autocorrelation** `A_j ⋆ \tilde A_j`, and, since the Ramanujan sum at `n = 2^ν` is
`c_n(a) = φ(n)([a≡0] − [a≡n/2])`,
> **`‖e_j‖^2 = A_j(0) − A_j(n/2) = Σ_{a<n/2}\big(N_j(a) − N_j(a+n/2)\big)^2`**, `N_j(a) = \#\{S ∈ \binom Tj : ΣS ≡ a\}`,
the squared `ℓ^2` norm of the **signed** subset-sum counting function — equivalently the trace form `\mathrm{Tr}(x\bar x)/φ(n)`
on `ℤ[ζ_n]`, equivalently the additive energy of the `j`-subsets signed by `ζ^{n/2} = −1`.

*(a) The correct classical names* (all `[S]`, from memory or the pass of I6′). **`A_j(0) = \binom tj ⟺ T`'s exponents form a
`B_j` set (a Sidon set of order `j`)** — that is the name behind §224.3, and under the standard `B_h`-set ↔ code
correspondence it says the `ℤ/n`-code with parity-check row `(b_x)` has no balanced ternary codeword of weight `≤ 2j`;
§224.3 is the *quantitative failure* of that condition. **`‖e_j‖^2` itself** is the *zero-lag minus half-period-lag periodic
autocorrelation* of `A_j`; at `j = 1` it is literally the periodic autocorrelation of the binary indicator sequence of `T`
at lag `n/2` (`‖e_1‖^2 = t − 2p_a`, §224.4) — the **banked idiom** of `notes/signed_rung_lag_correlation.md` §1. The
expansion `A_j(a) = Σ_p\binom{t−2p}{j−p}P_p(a)`, with `P_p(a) = \#\{` balanced ternary `v`, `p` pluses and `p` minuses,
`⟨v,b⟩ ≡ a\}`, is the corpus's **dual-cube second-moment identity** (`dual_cube.md`, `coding_reframe.md`:
`Σ_zX_z^2 = \binom sm + Σ_d\binom{s−2d}{m−d}P_d`) with `(s,m,d) ↔ (t,j,p)` — **credit it**.

*(b) What it is not.* **Not a Pless power moment**: those are identities `Σ_i i^νA_i` tying a *linear code's* weight
distribution to its dual's by Krawtchouk/Stirling, and there is no linear code here whose weight distribution is `A_j(·)`;
moreover the corpus has recorded that MacWilliams/Pless computes the wrong object on exactly this restriction (it counts all
`F`-valued codewords, not the `±1` ones — `coding_reframe.md`, `notes/lens_ag_combinatorial.md`): a **documented dead end**.
**Not a Delsarte dual-distance statement**: the *ingredient* `A_j(0) = \binom tj ⟺` dual distance `> 2j` is Delsarte-shaped,
but §224 is about the **excess** over `\binom tj` and its `j ↔ M−j` symmetry, which is not an inner-distribution statement.
**The `j ↔ M−j` symmetry has no classical name I can recall**: its two factors do — the mirror is the *self-reciprocal /
reversible* condition and gives `j ↔ t−j`, flatness gives the half-shift `j ↔ j+M` and is **not classical** — and their
composite is a symmetry of the *modulus profile of the record block*. The only classical shape of that kind I can name is a
**complementary-pair** identity (Golay / Rudin–Shapiro): an analogy, not an attribution.

*(c) What the naming buys `[D]`.* `B_h` language makes §224.3 quotable — *a flat set is `\binom{t}{M−j} − \binom tj`
coincidences away from `B_{M−1}`* — and points the finish at bounded-length vanishing sums (the corpus's own machinery)
rather than at weight enumerators, which the corpus has already shown cannot bite.

**I3.5 I3.1 in the point metric, and the vacuity of the classical list-size theorems `[P]` `⟨any⟩`** (comb line, monomial
carrier, full window). A base with `(p, e, μ, k)` is a pair of `M × p` arrays over the partial labels:
`E` (evaluator side) with rows in `V_{J'_f}·RS[p, p−e−1]`, MDS, `d = e+2`, row rank `μ`; and `R` (locator side) with rows in
`V_{Y_f}·RS[p, e]`, MDS, `d = p−e+1`, row rank `k`; coupled by the clique key equation `E_yR_y = (X^M−y)S_y`. The ranks obey
`2 ≤ μ ≤ p−e`, `2 ≤ k ≤ e`, `μ+k ≤ p`, `μ, k ≤ M_1` — the two upper bounds being the generalized-Singleton/GHW bounds of the
two MDS codes (I1). With `‖·‖_{\rm pt}` the Fourier-twisted weight of §213.4:
> **every column is partial (`1 ≤ m_y ≤ M−1`), `Σ_y(M−m_y) = (p−e)M`, hence `‖E‖_{\rm pt} = eM`, `‖R‖_{\rm pt} = (p−e)M`, and
> `‖E‖_{\rm pt} + ‖R‖_{\rm pt} = pM`** — particle–hole duality as a metric identity, and **the twisted weight of a base is
> determined by `(p,e)`: Step B on short codes is a *constant-weight count*, not a decoding radius.**

That is why every radius-based theorem is vacuous on bases:

| classical result | on a base | verdict |
|---|---|---|
| Metzner–Kapturowski, unique to `d−2 = e` columns | a base has `p ≥ e+2` error columns (§212(i)) | **vacuous by exactly two columns** |
| Roth–Vontobel, unique when `2t − μ ≤ d−2` | needs `2p − μ ≤ e`, but `μ ≤ p−e ⟹ 2p−μ ≥ p+e > e` | **always vacuous** |
| product-code minimum distance (`F^M ⊗ RS[p,p−e−1]`, `d = e+2` points) | a base has `eM` points | **vacuous** |
| Johnson / below-`d/2` list bounds | relative point error `e/p`, up to `≈ 1` | **vacuous** — bases live in the deep list-decoding regime |
| the flat/support count `\binom{n'−ρ}{m−ρ}` (G2.2) | counts *periodic* certificates (supports, column metric) | blind to holes; it counts **completions** `\binom{n'−p}{m−e}` (§217.IV), not bases |
| collaborative decoding of interleaved RS, and the beyond-`d/2` line | failure *probabilities* for random error arrays | **irrelevant** against an adversary choosing the rank (§211.4(iii)) |

> **Answer to I3.1's question: no classical list-size theorem bounds the number of bases per pencil, and the classical
> theorems are vacuous on bases by construction — the metric is wrong, not the parameters.** I3.6 proves that this is
> structural, not an accident of the search.

**I3.6 The partial-burst metric: a no-go, and the coset lemma that replaces it `[P]` `⟨any⟩`** *(target I5.1(v)).*
For an `M × n'` array `E` in polyphase coordinates: `\mathrm{supp}_{\rm col}(E) = \{y : E_y ≠ 0\}` of size `t` (the **column /
burst metric**); `w_{\rm pt}(E) = Σ_y\lvert\mathrm{supp}\,\mathrm{DFT}_y(E_y)\rvert`, the Hamming weight of the unfolded word on
`μ_n` (the **point / twisted metric**); and the **profile** `(m_y)`, of which the two metrics are the two extremes.

*(a) The twist is the whole gain.* In polyphase coordinates `C = F^M ⊗ 𝒞` is a product code of *untwisted* minimum distance
`1·d' = n'−k'+1`; its twisted distance is `d(RS[μ_n, N]) = M(n'−k')+1`. **The clique Fourier transform multiplies the product
code's minimum distance by `≈ M`.** Hence the point-metric unique-decoding radius is `M(n'−k')/2`, while a certificate at the
full window carries `mM ≈ M(n'−k')` error points: **every certificate of the prize sits at twice the point-metric
unique-decoding radius of its own interleaved code** — the list-decoding regime, at exactly the factor two that rate `½` makes.

*(b) The no-go.* (MK), (RV) and the collaborative-decoding theorems are statements about `(\mathrm{supp}_{\rm col},
\mathrm{rank})` and the syndrome; all three are invariant under the **global** group `GL_M(F)` acting on rows, `E ↦ AE`
(the syndrome transforms covariantly, `Σ ↦ AΣ`). The twisted weight `w_{\rm pt}` is invariant instead under the **local**
group `∏_y\mathrm{Mon}(C_y)`, one monomial map per clique in point coordinates. The two groups meet in the scalars together
with the globally constant clique maps — essentially the rotation group `μ_M` itself. Therefore
> **no `GL_M`-equivariant theorem can bound a list defined by the profile.** The classical interleaved-decoding literature is
> `GL_M`-equivariant by construction, so it cannot contain the bound Step B needs: **the metric and the rank live in different
> symmetry groups, and their intersection is precisely the symmetry the prize is about** (§216).

This explains I3.5's table line by line, and it predicts the literature verdict `[NOT FOUND]` of I6′(v) — a documented
absence *with a reason*, not an unfinished search.

*(c) The coset lemma — what replaces it.* Fix `γ` and a column support `S ⊆ μ_{n'}`. The words with column support `⊆ S` and
congruent to `f_γ` modulo `C` form, if non-empty, a coset of `C` shortened at `π^{-1}(S)`: an **MDS code of length
`M\lvert S\rvert`, dimension `M(\lvert S\rvert − n' + k')`, minimum distance `M(n'−k')+1`**. Writing `\lvert S\rvert = m+1+j`,
the dimension is exactly `Mj`. Hence
> **`j = −1` (`\lvert S\rvert ≤ m`): at most one certificate per support — (MK) in metric-free form**, and this *is* the
> layer-one census (each support serves one `γ`, §211.3);
> **`j = 0`: the coset is a single point** — at most one certificate, and `μ ≤ j+1 = 1`, so this layer is periodic only;
> **`j ≥ 1`: the certificates on `S` are the words of prescribed twisted weight in an affine space of dimension `Mj`.**

For a base, `\lvert S\rvert = \lvert Y_f\rvert + p = m + (p−e)`, so **`j = p−e−1` and §212's `μ ≤ p−e` reads `μ ≤ j+1`: the
error rank is bounded by the shortened dimension.** The `(μ,k)` grading of Step B is therefore a grading by *how far the
burst exceeds the Metzner–Kapturowski radius*, `\lvert S\rvert = (d'−2) + 1 + j`; the first non-trivial layer is `j = 1`
(`p = e+2`, `μ = 2`) — Theorem E's twisted sets — with a coset of dimension `M`.

**I3.7 Bases per pencil: the pair is one object, and the first unconditional inequality `[P]` `⟨any⟩`** *(target I5.2).*

*(a) The key-equation pair is an idempotent.* In the clique algebra `F[X]/(X^M−y) ≅ F^{C_y}` (split étale) the key equation
says only that `\mathrm{supp}E_y` and `\mathrm{supp}R_y` are complementary: **the pair at a partial clique is the splitting
`C_y = T_y ⊎ D_y`.** So "pairs of prescribed twisted weight `(eM, (p−e)M)`" is one point set `T`, with
`‖E‖_{\rm pt} + ‖R‖_{\rm pt} = pM` identically (I3.5); nothing is gained by counting pairs, and everything is in the *joint*
membership — `E`'s rows in the shortened evaluator code **and** `R`'s rows in the punctured locator code.

*(b) The locator columns are one projective family.* `R_y ∈ 𝒲_R` for a single `k`-dimensional `𝒲_R ⊆ F[X]_{<M}` (§212.2), and
`T_y = Z(R_y) ∩ C_y`. Since evaluation `F[X]_{<M} → F^{C_y}` is a bijection, `𝒲_R` read on a clique is an `[M, k]` code and
`m_y = M − \mathrm{wt}`. So **a base is: a `k`-plane `𝒲_R`, one point `[R_y] ∈ ℙ(𝒲_R) ≅ ℙ^{k−1}` per partial label, and the
incidence `Σ_y\lvert Z(R_y) ∩ C_y\rvert = eM`** — the `p` labels reading one `k`-plane through `p` different twists — plus the
condition that `y ↦ R_y` is itself a word of the punctured locator code.

*(c) The direction count — unconditional, field-free, parametric.* Group the partial labels by their projective point
`[R_y]`. A class with labels `y_1,…,y_g` has `⋃_iT_{y_i} ⊆ Z(R)` for one `R` of degree `≤ M−1`, and the cliques are disjoint,
so the class carries at most `M−1` points. With `r` classes, `eM = Σ_ym_y ≤ r(M−1)`:
> **a base with parameters `(p,e)` uses at least `r ≥ ⌈eM/(M−1)⌉ = e+1` distinct locator directions in `ℙ^{k−1}`** (hence
> `p ≥ e+1`), **and no direction may be shared by more than `(M−1)/\min_ym_y` partial cliques.**

As a bound on `p` this is weaker than §212's `p ≥ e+2`; the content is the statement about **directions** — for `k = 2` it
says `e+1` distinct points of a line `ℙ(𝒲_R) ≅ ℙ^1`, which is a constraint Theorem E's extremal configurations meet with
nothing to spare.

*(d) Where lanes A and G meet `[D]`.* Combining (c) with the coset lemma, the census contributed at layer `j = p−e−1` is
> `Σ_S \#\{`bases on `S\} × \binom{n'−p}{m−e}` (the completions, §217.IV),
whose first factor is the number of points of prescribed twisted weight in an affine space of dimension `Mj` carrying at
least `e+1` distinct locator directions. **The two factors are exactly the two lanes:** the completion factor is Lane A's
census bookkeeping; the point-count factor is Lane G's incidence geometry (`p` points of `ℙ^{k−1}`, `p` twisted copies of one
`[M,k]` code). The missing input is *not* a decoding theorem (by (b) above it cannot be) but **a bound on how many
configurations `(𝒲_R, ([R_y])_y)` one pencil can carry** — the moving-base question of §217.IV, now stated with no constant in it.

*(e) A proposed change of direction `[D]`.* Gopalan–Guruswami–Raghavendra (I6′) prove, for *every* code, that the
list-decoding **radius** is unchanged by `m`-wise interleaving, and bound the list **size** by generalized Hamming weights
after reducing to *counting close-by low-rank codewords*. That is this programme's chain verbatim: the radius (the
staircase) is free, the size (Step B) is the residual, and the residual is a low-rank count. I propose Lane I adopt that
reduction as the standing frame for Step B — with the one difference flagged every time it is used: **their weight is the
column weight, ours is the twisted point weight, and by I3.6(b) the passage between them is not free.**

## I4. Questions for the other lanes (prepared 2026-09-20, not dispatched)

- **To A (census):** (1) audit of the `π`-pencil — is O026 §164(a)'s `0.94·\binom{128}{62}` its layer 2 alone, on top of a main
  family `≈ \binom{128}{62}`? what is the known extremal line and its census with the hole placed? (2) by I3.1, Step B is about
  the interleaved `RS[p, p−e−1]`: which `(p, e, μ, k)` actually occur for the known families, and is the census of a base
  maximised at the corner `(μ,k) = (2,2)`, `p = 4`? (3) state Theorem A / the window theorem as "the twist values of defect
  `M+s` of a twisted RS code on a smooth domain".
- **To G (geometry):** (1) the arrangement of secant hyperplanes of `n'` points of `𝒩 ⊂ ℙ^m` cut by a line (I3.2): what do
  link dichotomy and G2–G5 say in this language; is there a Segre-type *stability* statement (a point set that is almost an
  arc / a line meeting too many secant flats) that would be the finite-geometry form of (D′)? (2) the product code with the
  Fourier-twisted metric (§213.4): is the classical "light words of a product code are rank-one tensors" provable in the
  twisted metric with the carry as the only obstruction?
- **To C (arithmetic):** (1) (★′) and the ternary family as the failure set of the MDS criterion of a twisted RS /
  Roth–Lempel code on `μ_{256} ⊂ 𝔽_r`: subset sums of a subgroup; what do character-sum bounds give at `|D| = 256 ≪ \sqrt r`
  (expected: nothing) and is there any structure beyond them? (2) deep holes of `RS[μ_{128}, 64]` over `𝔽_r`: which syndrome
  points lie on no secant hyperplane — does the good-reduction hypothesis (GR_r) have a formulation as "the polygon points
  stay in general position modulo `r` to the order the census needs"?

## I5. Open targets for the agent taking over (ranked)

1. **A literature pass** (authorised 2026-09-20; **pass #1 done, logged in I6′**): verify I6; extract exact statements on
   (i) list sizes of low-rank bursts in interleaved RS codes, (ii) MDS / near-MDS criteria of twisted RS codes on subgroups,
   (iii) deep holes of RS codes on subgroups and MDS extensions, (iv) Segre-type stability for arcs, **(v) worst-case list
   sizes in a partial-burst ("burst with holes") metric — the right metric for Step B**. *(v) came back `[NOT FOUND]`, with a
   proof in I3.6(b) that nothing of the classical kind can exist; (i) produced the one genuinely useful item, GGR09 (I6′).
   (ii) confirmed; (iii), (iv) not yet run.*
2. **Step B on short codes** (I3.1) — *sharpened by I3.5–I3.7*: the target is a **constant-weight count in a coset of
   dimension `M(p−e−1)`**, not a decoding radius; the missing input is a bound on the configurations `(𝒲_R, ([R_y])_y)` one
   pencil can carry. The constant of Step B is the one place where the conjectured answer can fail (note §208.5, §217.2(c)).
3. **The twisted metric** (§213.4): formulate and prove the rank-one property of light words of `F^M ⊗ RS[n',k']` when the
   weight is taken after the clique Fourier transform; identify exactly what the carry lets through (twisted sets).
4. **The information-theoretic law** (§213.5): make the constants explicit for general rate `ρ` and general `(n, ε|F|)`;
   say for which parameter ranges the staircase puts `a^*` at `M+1` and for which at `2M`.
5. Keep I1 current as the other lanes report; every new theorem of the programme should get its row.
6. **Carry the GGR09 frame** (I3.7(e); **adopted, I7**): radius free, size residual, residual `=` a low-rank count — with
   flags **(F1)** column vs twisted weight and **(F2)** binary linear vs RS written out at every use. **It does not reach
   (Step B-2)** (I7.3); do not spend rounds trying to make it.
6b. **(Step B-2), this lane's share.** I7.2 settles the equality case exactly. What is left is the `\mathrm{PGL}_2`
   incidence statement (O026 §169–§170; Lane A's A12.6.1). The coding-side reading to try next: *the zero-fibre density of a
   non-collapsing linear functional on the locators of the `s`-subsets of `μ_{n'}`* — a **second generalized Hamming weight
   of the locator code** (O026 §151(c)), which is where the frame deposits it and where it stops.
7. Keep every statement **parametric** (I0′); numbers only in **I9**.

## I6. Literature quoted from memory — to be verified before any citation

Metzner–Kapturowski (1990, decoding interleaved codes with full-rank bursts up to `d−2`); Haslach–Vinck; Roth–Vontobel
(2014, `2t ≤ d + μ − 2`); Schmidt–Sidorenko–Bossert (2009, collaborative decoding of interleaved RS, failure probability);
Beelen–Puchinger–Rosenkilde (twisted Reed–Solomon codes, 2017/2022); Roth–Lempel (1989, non-RS MDS codes); Cheng–Murray,
Li–Wan, Wu–Hong, Zhuang–Cheng–Li, Kaipa (deep holes of RS codes; the Li–Wan sieve); Seroussi–Roth (1986, MDS extensions of
GRS codes); Segre (arcs); de Boer, Faldum–Willems, Dodunekov–Landjev (almost-MDS and near-MDS codes); the list-decoding
capacity theorem and the recent results on random-point RS codes (Brakensiek–Gopi–Makam; Guo–Zhang; Alrabiah–Guruswami–Li).

*Added 2026-09-20, all still from memory except where I6′ says otherwise:* Wei (generalized Hamming weights, and the
duality theorem); Randriambololona (Harder–Narasimhan theory for codes — already at R145); Norton–Sălăgean, Calderbank–Sloane,
McDonald (codes and matrices over finite chain rings); Castagnoli–Massey–Schoeller–von Seemann (repeated-root cyclic codes);
Krachkovsky, Guruswami–Rudra (folding; folded RS `=` interleaved RS on the quotient, and the folding-parameter/gap tradeoff);
Bose–Chowla and the `B_h`-set ↔ code-distance correspondence; Bleichenbacher–Kiayias–Yung, Coppersmith–Sudan, Parvaresh–Vardy,
Brown–Minder–Shokrollahi (interleaved RS beyond `d/2`); Golay complementary pairs / Rudin–Shapiro (**analogy only**); Pless
power moments and Delsarte's inner distribution (named **only to be excluded**, I3.4(b)).

## I6′. Literature pass #1 (2026-09-20, authorised)

*Tag `[S]` = seen at abstract / secondary-source level in this pass. **Nothing here is load-bearing**: every mathematical
statement this lane uses is re-derived symbolically above. Primaries were not obtained.*

| item | verdict |
|---|---|
| **Metzner–Kapturowski** | `[S]` **confirmed.** *A General Decoding Technique Applicable to Replicated File Disagreement Location and Concatenated Code Decoding*, IEEE Trans. Inform. Theory **36**(4), 911–917, 1990. As quoted in §211: from an `[n,k,d]` code over `F` one gets an `[n,k,d]` code over `F^r` correcting every pattern of `≤ d−2` symbol errors **whose error vectors are linearly independent** ("about twice the bound guaranteed"), with dependence always detectable; complexity `O(n^3)`. |
| **Roth–Vontobel** | `[S]` **partially confirmed.** *Coding for Combined Block–Symbol Error Correction*, IEEE Trans. Inform. Theory **60**(5), 2697–2713, 2014 (arXiv:1302.1931); the phased-burst-plus-symbol setting is confirmed, **the inequality `2t − μ ≤ d−2` is not** at abstract level. §211.2 proves it here in four lines over any field, so nothing rests on the attribution. |
| **Wei, generalized Hamming weights** | `[S]` **confirmed.** `d_r(C) = ` least support of an `r`-dimensional subcode; **generalized Singleton bound `d_r ≤ n−k+r`**, equality for MDS; monotonicity and a **duality theorem**. This is the classical name for §212's `μ ≤ p−e`, `k ≤ e` (erratum §225(a)). *The duality theorem's exact form, and whether `μ+k ≤ p` is an instance, remain unchecked — keep it unnamed.* |
| **Gopalan–Guruswami–Raghavendra**, *List decoding tensor products and interleaved codes* (STOC 2009; arXiv:0811.4395) | `[S]` **the most relevant item found, and new to the corpus.** From the abstract: "for *every* code, its list decoding radius remains unchanged under `m`-wise interleaving"; "Using the notion of generalized Hamming weights, we give better list size bounds for *both* tensoring and interleaving of binary linear codes. By analyzing the weight distribution of these codes, we **reduce the task of bounding the list size to bounding the number of close-by low-rank codewords**." — the programme's own chain, published. **Scope caveats: binary linear codes (RS not treated) and the column metric.** See I3.7(e). |
| **twisted Reed–Solomon codes** | `[S]` **confirmed.** Beelen–Puchinger–Rosenkilde, ISIT 2017, 336–340; journal version IEEE Trans. Inform. Theory **68**(5), 3047–3061, 2022; the "hook"/"twist" terminology of I1 is theirs. **Roth–Lempel**, *A construction of non-Reed–Solomon type MDS codes*, IEEE Trans. Inform. Theory **35**(3), 655–657, 1989 — confirmed. |
| **repeated-root cyclic codes** | `[S]` **family confirmed, attribution not.** The theory exists and is standard (Massey–Schoeller parity checks by Hasse derivatives; cyclic codes of length `2p^s` as ideals `((x−1)^i(x+1)^j)`); **Castagnoli–Massey–Schoeller–von Seemann was not confirmed** in this pass. §221.1 needs no citation: `d((u^j)) = 2^{\min_{i≥j}s(i)}` is one line of Lucas. |
| **burst list decoding of interleaved RS** (R. M. Roth et al.), generalized Reiger bound | `[S]` **exists, wrong metric.** An `(ℓ,τ)`-burst list decoder from `(τ/ℓ)`-level interleaving, attaining a generalized Reiger bound; bursts are **contiguous spans of fully erroneous columns**, no partial columns. (Primary not fetched — TLS certificate error.) |
| **(v) the partial-burst ("burst with holes") metric** | **`[NOT FOUND]`.** Nothing bounds a list by the *profile* `(m_y)`. **I3.6(b) proves that nothing `GL_M`-equivariant can** — record this as a documented absence *with a reason*, not an unfinished search. |
| Pless power moments / Delsarte inner distribution for §224 | not re-searched: the corpus already records the route as exponentially lossy (`coding_reframe.md`, `notes/lens_ag_combinatorial.md`), and I3.4(b) excludes them structurally. |

## I7. The GGR frame put to work on (Step B-2) — one agreement, one exact lemma, one early "no"

*Round 1, third task. **The Gopalan–Guruswami–Raghavendra frame is adopted as this lane's standing frame for Step B**
(I3.7(e)), under two standing flags, written out at every use: **(F1)** their weight is the **column** weight, ours the
**twisted point** weight, and by I3.6(b) the passage between them is not free; **(F2)** their scope is **binary linear
codes**, ours is RS over a large field. Everything taken from them is `[S]` / `[P as cited]` and never load-bearing.
Input from Lane A: A12 (layer weights `w_j`, the two mechanisms, (Step B-2)). Header contract applies to each item.*

**I7.1 The two gradings are one grading `[P]` `⟨any⟩`.**
*fold: → A12.1's layer weights `w_j` and §217.IV's completion count `\binom{n'−p}{m−e}` — the same object, A's being the
diagonal `p = 2e`; place: not found, swept NS1003 §32/§47/§48/§49.*
A's layer `j` at rung `M_h+1` is a pair part of `r−j` antipodal pairs plus a pair-free twist of `2j` points on `2j` labels:
in the `M = 2` fold that is a core with **`e = j`, `p = 2j`** (Theorem E's equality case) and `\lvert Y_f\rvert = r−j`. My
coset index is `j_I = p−e−1`, so
> **`j_I = j_A − 1`**, and: `j_A = 0` (A's free base unit, `N_0 = 1`, `\mathrm{census} ≥ C_0` on every line) **is** the coset
> lemma at `j_I = −1` (coset of dimension `0` ⟹ at most one certificate per support; the supports number
> `\binom{n'}{r} = C_0`) — **one statement, two proofs**, one by Möbius/linear-condition counting, one by shortening;
> `j_A = 1` is `j_I = 0`, still a single-point coset and `μ ≤ 1`, i.e. periodic — consistent with `p = e+1 < e+2` (§212);
> `j_A = 2`, where both of A's mechanisms live, **is my first non-trivial layer `j_I = 1`**, a coset of dimension `M`.

The weights agree too, and generalise: the completion factor of a core with parameters `(p, e)` is
> **`w(p,e) = \binom{n'−p}{m−e}\big/\binom{n'}{m} ≈ ρ^{e}σ^{\,p−e}`**, `ρ = m/n'`, `σ = 1−ρ`,
which is A's `w_j ≈ (ρσ)^j` exactly on the diagonal `p = 2e`. **A's formula is the diagonal of a two-parameter weight.**
Since `p ≥ e+2` for every non-periodic core (§212(i)), **every non-periodic layer carries at least a factor `σ^2`** — a
suppression invisible in the one-parameter form, and the parametric reason the free base unit `N_0 = 1` dominates.

**I7.2 The right-hand side of (Step B-2) is exact, not asymptotic `[P]` `⟨any⟩` — new.**
*fold: → O026 §167's subset-product set and this lane's I3.3 character formula; the mod-`n` shadow
`T(n,k) ≡ \binom nk \pmod n` is banked in `notes/SCAN_palindromic_and_coxeter.md` §3(b) (OEIS A103306, T. D. Noe); the exact
fibre statement was **not found**, swept that scan, O026 §165, §167, §170; place: the character form is I3.3 / NS1003 §64,
and the proof below needs no place.*
> **Lemma.** *Let `s, N ≥ 1` with `\gcd(s, N) = 1`. Then the subset-sum map `\{s`-subsets of `ℤ/N\} → ℤ/N` is **exactly
> equidistributed**: every fibre has `\binom Ns/N` elements. Multiplicatively, on `μ_N`: every fibre of
> `S ↦ ∏_{y∈S}y` has exactly `\binom Ns/N` members.*
> *Proof.* Translation by `t` sends an `s`-subset to an `s`-subset and its sum to `Σ + st`; `\gcd(s,N) = 1` makes
> `t ↦ st` a bijection of `ℤ/N`, so `ℤ/N` permutes the fibres transitively. ∎ *(Field-free, characteristic-free: it is a
> count of subsets of a cyclic group. The `[S]` character proof via I3.3 gives the same answer and the error terms when
> `\gcd(s,N) > 1`: `e_s(y^t) = [X^s](1−(−X)^{N/d})^d`, `d = \gcd(t,N)`, which vanishes unless `(N/d) ∣ s`.)*

**Consequence for (Step B-2).** Its right-hand side `\tfrac1{n'}\binom{n'}{r−2}` is exactly the fibre of the subset-product
map on pair parts of size `r−2`, **whenever `\gcd(r−2, n') = 1`** — which holds at rate `½` on a `2`-power polygon, where
`r = n'/2 − 1` is odd and `n'` is a power of two. So
> **A12.2(a)'s "the fibre is `1/n'` of all pair parts" and A12.5's "with equality for the `π`-pencil" are *exact*, with no
> error term and no asymptotics**; the open content of (Step B-2) is entirely the **upper bound for every other
> non-collapsing functional** (O026 §170's Möbius rigidity), not the equality case.
*Cross-check offered to A and R, not claimed here:* `\binom{n'−1}{r−3} = \tfrac{r−2}{n'}\binom{n'}{r−2}`, so A12.2(a)'s
designated-label count is the full fibre times `≈ ρ`; the two forms of the `π`-pencil count differ by exactly that factor.

**I7.3 The frame does *not* reach (Step B-2) `[D]` — said early, as asked.** Three reasons, in increasing strength.
 *(i) Transversality.* GGR bound the list at **one** received word, and their low-rank codewords are **differences of two
 list elements at that word**. (Step B-2) counts pair parts **across** the pencil, each serving one `γ` (§211.3). The two
 counts are transverse: theirs is the multiplicity of one parameter, ours is the number of parameters. This is §211.4(iii)
 in its sharpest form — *nothing in the decoding literature counts along a pencil*, and GGR is no exception.
 *(ii) GHW is their input, not their output.* Their reduction *consumes* a weight hierarchy to *produce* a list bound. We
 would need the converse.
 *(iii) And on our codes the input is information-free.* For MDS codes Wei's hierarchy is tight, `d_r = n−k+r` (R145 §2:
 "MDS `=` the flattest slope profile"), so it says exactly Singleton and nothing more. **No GHW bound can produce a factor
 `1/n'` where Singleton is tight.** Moreover (Step B-2) is not a support-size statement at all: it bounds the **number of
 structured vectors in a hyperplane** — the zero-fibre density of a linear functional on the locators of pair parts, i.e.
 the **second generalized Hamming weight of the locator code** `C_𝒱` (O026 §151(c)), which the corpus has already filed as
 NP-hard in general (Max-2-Lin, Vardy). The frame therefore maps (Step B-2) onto a known-hard invariant **and stops there**.

**I7.4 What the frame *does* bound `[D]`.** Two things, both real and both already in the chain:
 *(a) Radius invariance.* "For *every* code the list-decoding radius is unchanged under `m`-wise interleaving" is, in our
 language, **the staircase is a property of the quotient code, not of the fold** — the rung at which lists blow up is set
 downstairs. That is §213.5/§216's premise, published for every code, and it is the external analogue of §217.III's "the
 main term needs no inverse theorem": it covers the layer `j_I = −1` (`j_A = 0`), where I7.1 shows both lanes already agree.
 *(b) Per-parameter multiplicity.* Their list-size bound limits how many certificates **one** `γ` can carry, which is the
 collision side (I3.2), not the census side. Useful for the distinctness statements, useless for Step B's constant.
 **Net: the frame is language, an external confirmation of the chain's shape, and a bound on the wrong axis.** With (F1)
 and (F2) flagged, it stays; (Step B-2) needs the `\mathrm{PGL}_2` incidence statement of O026 §169–§170 (Lane A's A12.6.1),
 and this lane's contribution to it is I7.2 — the equality case, made exact.

## I8. (Match) checked against the literature — one citation fix the corpus had already made, one "known", one rank identity, one arithmetic slip

*Round 1, fourth task, on Lane A's draft §232 / A14. Everything from outside is `[S]`; nothing here is load-bearing for
(Match), whose mathematics I find correct. Header contract per item.*

**I8.1 The `p = 2` structure statement is true, and the attribution is wrong — and the corpus had already said so `[P]` `⟨0⟩`.**
*fold: → `notes/audit_refs_listdecoding.md` §2.2–§2.3 — **the same correction, banked 2026-07-21**, with a four-line proof;
place: none, swept NS1003 §32/§47/§48/§49.*
The statement (Match) uses — *every vanishing `±1` sum of `2`-power roots of unity matches into antipodal pairs* — **is
correct**, and its proof is the banked one: `Φ_n(X) = X^{n/2}+1` for `n = 2^v`, so `Φ_n ∣ f` in `ℤ[X]` by Gauss, whence
`c_j = c_{j+n/2}`; the `±1` case reduces to the `ℕ` case because `−1 = ζ^{n/2} ∈ μ_n`. But it is **not Lam–Leung**:
> `[S]` **Lam–Leung's Main Theorem is about the *weight set*** `W(m) = ℕp_1 + ⋯ + ℕp_r`; at `m = 2^v` it gives only
> **"`K` is even"**. Their Remark 5.3 *raises* the structural `ℕ`-combination statement, notes it would imply their
> theorem, and **declines it** — "not possible in general, if `r ≥ 3`", with a counterexample at `\lvert G\rvert = 30`.
> They never state the `r = 1` case. The corpus's audit reached exactly this verdict ("the conclusion is true; the
> attribution is wrong") and supplied the elementary proof.
> `[S]` **The correct classical name is Rédei–de Bruijn–Schoenberg**: every vanishing sum of roots of unity is a
> `ℤ`-combination of *rotated regular `p`-gons*, `p ∣ n`. At `n = 2^v` the only regular polygon is the `2`-gon — the
> antipodal pair. That is (Match)'s involution, exactly.
**Recommendation: replace "Lam–Leung at `p = 2`" by "Rédei–de Bruijn–Schoenberg at `p = 2`, or the four-line proof of
`audit_refs_listdecoding.md` §2.3".** **The correction does not bite the mathematics** — but the draft reproduces the
precise error the audit was written to stop, which is a finding about the concordance, not about (Match).

**I8.2 Is (Match) an effective Laurent? — `[D]` / `[S]`: known, and plainly so.**
A hypersurface `\{x ∈ 𝔾_m^N : Σ_kε_kx^{A_k} = 0\}` meets the torsion points in a finite union of torsion cosets — that is
**Laurent's theorem**, and (Match) is its explicit description for this class. What makes (Match) effective is **not** new
machinery and **not** an import: at `p = 2` there are **no non-degenerate vanishing subsums of length `> 2`**
(I8.1), so the partition-into-subsums combinatorics — the hard part of the general theory — collapses to a matching, and
the cosets are the `\ker L_π` by inspection. **Verdict: a special case, elementary, correctly effective; neither a
sharpening of the quantitative literature nor orthogonal to it.** Say it plainly in §232: *known, with a citation.*
*What is worth carrying beyond this lemma `[S]`:* the corpus's standing complaint that Laurent gives no usable constants
(§193) is **out of date for the general torus**. Evertse–Schlickewei–Schmidt bound the non-degenerate solutions of a unit
equation uniformly by `\exp((6n)^{3n}(nr+1))` — doubly exponential but uniform — and **Amoroso–Viada give bounds
polynomial in the degree** for subvarieties of a torus (effective Bogomolov; no equidistribution, no subspace theorem),
improving the Evertse–Schlickewei doubly exponential bounds. Beukers–Smyth (curves, explicit) is already used at
NS1001 §15(c). **If a future link needs Laurent quantitatively in dimension `> 1`, Amoroso–Viada is the entry point.**

**I8.3 The missing verification, reformulated — and a free necessary condition `[P]` `⟨any⟩`.**
*fold: → A14/§232 item (c) and the `(K−1)!!` enumeration it names; place: none, swept.*
Let `W_π ⊂ ℤ^K` be the span of `\{e_k − e_{π(k)}\}`. A perfect matching is a forest, so `\dim W_π = K/2` exactly, and
`L_π = A^⊤\big|_{W_π}` up to the identification. Hence
> **`ρ_π = K/2 − \dim\big(W_π ∩ \ker A^⊤\big)`, and therefore `ρ_π ≤ \min(K/2, N)`.**
Three consequences. *(i)* "`ρ_π ≥ N`" means "`L_π` has **full column rank**", so **`K ≥ 2N` is necessary** — a free test
that needs no computation. *(ii)* It reproves §232 item 4 in one line: for (Rank₂-flat), `K/2 = 3 < 8 = N`, so no matching
can reach rank `N` — **"not an instance" without computing a single rank**, and the deficiency `N − K/2 = 5` is the same
five the draft measures. *(iii)* For *generic* `A`, `\dim(W_π ∩ \ker A^⊤) = \max(0, K/2 − N)`, so `ρ_π = \min(K/2, N)`
and the verification is automatic. **`[D]` Is there a general theorem for structured `A`? I found none, and I do not
expect one**: genericity is exactly what these `A` (monomial exponents of one fixed identity) fail, and a Sidon-type
statement is the wrong shape — the object is a **matroid** question (how much of the fixed subspace `\ker A^⊤` a matching
can capture), not an additive one. But the work is smaller than the draft says: **not `(K−1)!!` independent rank
computations, but one fixed subspace `\ker A^⊤` of dimension `K − \mathrm{rank}A`, and the matchings that meet it in more
than `K/2 − N` dimensions.**

**I8.4 `[X]` An arithmetic slip in §232's table, row 3.** `L_π` has `K/2` rows and `N` columns, so `ρ_π ≤ \min(K/2, N)`
(I8.3). Row 3 has `N = 10`, `K = 30`, and lists `ρ = 15`, `ρ−N = +5`: **impossible** — `ρ ≤ 10`. The entry `15` is the
**row count `K/2`**, and `+5` is `K/2 − N`, the over-determination, not a rank excess. The column's **verdict is
unaffected** ("over-determined, sporadic" is right, with `ρ = N = 10` and five redundant rows); only the two numbers and
the column heading need correcting — and rows 1, 2, 4 are consistent as printed (`6 = \min(6,6)`, `10 = \min(10,10)`,
`3 = \min(3,8)`). *Offered to A and to the gate, not edited by this lane.*

## I9. Instantiation at the prize parameters (the only place numbers appear)

`ν = 20`, `ρ = ½`; `n = 2^{20}`, `N = 2^{19}`; `M = M_h = 2^{13} = 8192`, `n' = 128`, `k' = 64`, `d' = 65`, `m = 63`;
`C_1 = \binom{127}{62}`; `B = ε\lvert F\rvert = 2^{126.857} = 13.28\,C_1`; known lower bound `2.74\,C_1` (Lane A, A5.3 —
subject to the `π`-pencil audit); `[G:H^*] = 128`, `δ^* = \tfrac12 − \tfrac1{128} − 2^{-20}`. Layer-one census: a line of
`ℙ^{63}` cut by the secant hyperplanes of `128` points of `𝒩`. The first non-trivial Step-B layer (I3.6(c), `j = 1`) is
`p = e+2`, `μ = 2`, a coset of dimension `8192` over `F` — and, by I7.1, A's layer `2`, where both of Step B's mechanisms
live. `r = 63`, `s = r−2 = 61`, `\gcd(61, 128) = 1`, so by I7.2 the constant-term fibre is **exactly** `\binom{128}{61}/128`.
**Everything above this section is parametric; only here is anything substituted.**

## I10. Cutting a family over `ℤ/2^m`: the currency is the invariance group, not the modulus

*Round 1, fifth task — the abstract question behind step 5 of §236, for (Rank-core). **Parametric** (this section adds no
numbers; I9 above remains the only instantiation). Header contract per item.*

**I10.1 The invariance bound `[P]` `⟨any⟩` — the general statement, and it needs no linearity.**
*fold: → the index/volume currency of O026 §157's box count and §232(a)'s Hadamard–Smith step; the chain ring here is
`ℤ/2^m` on **exponents**, where §221's `𝔽_2[u]/(u^M)` was the chain ring on **coefficients** — two different chain rings,
one lane; place: none, swept NS1003 §32/§47/§48/§49.*
> **Lemma.** *Let `M` be a finite abelian group, `𝒞` any family of conditions on `M`, and `H ≤ M` the largest subgroup
> under which every condition is invariant (`c(x+h) = c(x)` for all `h ∈ H`). Then the survivor set is a union of
> `H`-cosets; if it is non-empty it has `≥ \lvert H\rvert` elements, and the cut factor is `≤ [M : H]`.* ∎ *(One line; no
> linearity, no structure on `𝒞`.)*
**Corollary (the currency).** *Classify a condition by its invariance group, not by its modulus.* For `M ≅ (ℤ/2^m)^d`:
a condition that factors through `b \bmod 2^t` has `H ⊇ 2^tM`, so it cuts by at most `2^{td}` — **however many such
conditions are imposed, and however cleverly.**

**I10.2 The answer to the question step 5 turns on `[P]` `⟨any⟩`.** For linear congruences `⟨v_i, b⟩ ≡ c_i \pmod{2^{j_i}}`
on `M ≅ (ℤ/2^m)^d`, two independent caps hold:
> **cut factor `≤ 2^{\min\big(Σ_i j_i,\; d·j_{\max}\big)}`**, `j_{\max} = \max_i j_i`.
So cutting `M` to a bounded set needs **both** *(i)* the **budget** `Σ_i j_i ≥ dm`, and *(ii)* the **ceiling**
`j_{\max} ≥ m − O(1)` — at least one condition at essentially full modulus. **(ii) is the decisive one**, and it answers
the framing put to me:
> **No number of bounded-modulus conditions can close a family of positive `2`-adic dimension.** Not `d` of them, not
> `dm`, not infinitely many: all conditions at modulus `≤ 2^t` are invariant under `2^tM`, so the survivors, if any,
> contain a coset of size `2^{(m−t)d}`. *The framing is right, and stronger than stated: the failure is not that five
> parity conditions are too few, it is that parity conditions of any number are the wrong kind.*

*Does the answer depend only on `Σ j`?* **No — on the multiset, and in fact on more than the multiset.** `d = 1`,
`m = 3`, `M = ℤ/8`: two congruences mod `4` have `Σ j = 4 > 3 = dm` and leave `2` survivors; one congruence mod `8` has
`Σ j = 3 = dm` and leaves `1`. The exact answer is neither a rank nor a sum:
> **stack the conditions as one system over `ℤ/2^m` by scaling row `i` by `2^{m−j_i}`; then the survivor count is
> `2^{Σ_i\min(a_i, m)}`, where `(a_i)` are the elementary divisors of the scaled matrix** — the Smith profile. `Σ j` is a
> budget, `j_{\max}` a ceiling, and the Smith profile the truth. *(Mixed moduli are exactly rows of prescribed `2`-adic
> content; this is the lattice-index computation of §232(a) read the other way round.)*

**I10.3 `[D]` The correction that matters for step 5: two of the mechanisms are *not* congruence-type.**
The lemma classifies by invariance group, and the listed mechanisms fall on both sides:
| mechanism | as a condition on `b` | invariance group | capped by I10.2? |
|---|---|---|---|
| the **mirror**, and (Match)'s own relations | identities in `ℤ[ζ_n]` ⟹ congruences at modulus `n` | `\ker` of a full-modulus form | **no cap** — `j = m`: exactly the kind that *can* close |
| the **arc law** (§220) | parities of **counts over fibres** (`Ψ_s ∈ 𝔽_2[ℤ/M]`: the coefficients are mod `2`, the **exponents carry `b` in full**) | generically trivial | **not capped** — the "mod `2`" is in the coefficient ring, not in `b` |
| the **depth law** (§221) | a `μ_{M/2^t}`-**invariance of the set**, not a congruence on `b` | trivial | not capped |
| **anti-periodicity**, the **spread inequality** | inequalities / counting conditions | — | outside this currency entirely |
So the framing's premise — "the arc law is a congruence mod `2`, hence cuts a factor `2`" — **is not right as stated**, and
this is the useful correction: the arc law supplies `M` parity conditions on counts, a budget of `2^M`, which against
`2^{dm}` is ample. **For the non-congruence mechanisms the obstruction is not the budget but transversality**, and the
corpus already has the first evidence there: §220.3 shows the arc law alone is satisfied by profiles that Theorem E must
kill. **Triage for step 5:** the closing power must come from full-modulus mechanisms (mirror, (Match)); the arc and depth
laws can only contribute if their conditions are *independent of those and of each other*, which is a transversality
statement, not a counting one. **A budget argument alone will not close step 5, and a budget argument alone will not kill
it either** — the negative result the question hoped for is not available at this level of generality.

**I10.4 `[S]` / `[D]` Is the invariant standard? Yes — and it is *not* Wei again.** A linear code over a finite chain ring
has a standard **type** `(k_0, …, k_{s−1})` (rows of a systematic generator matrix divisible by `γ^i` but not `γ^{i+1}`),
with rank `K = Σk_i`, free rank `k_0`, and `\lvert C\rvert = ∏\lvert R/γ\rvert^{(s−i)k_i}` — **exactly the Smith profile of
I10.2**. Generalized Hamming weights over chain rings do exist (GHW "with respect to rank", GHWR, for Galois rings and
chain rings), but they measure **supports of subcodes**, whereas step 5 needs the **cardinality of a solution module**.
> **So: same ring as §221, different invariant.** The right measure is the **type**, not a weight hierarchy — Wei's
> hierarchy is not sighted a second time here, and I would not report it as one. The Lee metric is irrelevant: there is
> no metric in this count at all.

**I10.5 `[S]` Literature (cheap pass): yes, mixed moduli are a standard coding object.** **Construction D′** is precisely
"a set of parity checks defining nested binary codes, converted into congruences `h_i·x ≡ 0 \pmod{2^{i+1}}`" — a lattice
defined by congruences at **mixed powers of two**, one per level of a nested (multilevel) code chain, with an effective
volume formula. That is step 5's object, named: **the survivors of a mixed-moduli system are the quotient by a
Construction D′ lattice, and the count is its volume = the code's type.** Multilevel coding (Imai–Hirakawa; Forney) is
the surrounding frame. *Nothing here is load-bearing: I10.1–I10.2 are proved above in two lines each.*

## I11. (Rank-core) and (K): two reductions of one object, at primes of opposite splitting type

*Round 1, sixth task — open question, taken structurally. Parametric: `n = 2^m`, the prime `r ≡ 1 \bmod n`, budget
`ε\lvert F\rvert`. Header contract per item.*

**I11.0 The answer in one sentence `[D]`.** *(Rank-core) and (K) are the same characteristic-zero object reduced at two
primes of **opposite splitting type**: at `2`, totally ramified in `ℚ(ζ_n)`, the reduction is a **chain ring of depth
`n/2`** and there is a filtration to induct on; at `r ≡ 1 \bmod n`, totally split, the reduction is a **field**, depth
`1`, and there is no filtration at all.* Everything else follows.

**I11.1 The dictionary `[P]` `⟨any⟩`.**
*fold: → §221's chain ring `𝔽_2[u]/(u^M)` — the same ring seen on exponents, `ℤ[ζ_n]/(2) ≅ 𝔽_2[π]/(π^{n/2})`, `π = ζ−1` —
and Lane C's C8 / (GR_r); place: none, swept NS1003 §32/§47/§48/§49.*
`2` is totally ramified in `ℚ(ζ_n)`: `2 = (\text{unit})·π^{n/2}`, so `ℤ[ζ_n]/(2) ≅ 𝔽_2[π]/(π^{n/2})`, a chain ring of
depth `n/2`, and **the subgroup tower `μ_2 ⊂ μ_4 ⊂ ⋯` is its ramification filtration** — exactly §221's *depth `=` fold*,
two filtrations that coincide. By contrast `r ≡ 1 \bmod n` means `r` **splits completely**, `ℤ[ζ_n]/𝔭_r ≅ 𝔽_r`, and
`π = ζ−1 ↦ g−1`, a **unit**.
> **At `2` the fold and the depth are one filtration. At `r` the fold survives — it is a group — and the depth does not
> exist, because the uniformiser has become a unit. (K) is precisely the statement that the fold still controls what the
> depth controlled.** "Frobenius is trivial on the polygon" and "there is no valuation to induct on" are the same fact.

**I11.2 `[S]` Angle 1: coding theory knows this, and it is one of its famous facts.** **`ℤ_4`-linearity**
(Hammons–Kumar–Calderbank–Sloane–Solé, IEEE-IT 1994): Kerdock and Preparata are *nonlinear* binary codes that are
**linear over `ℤ_4`**; their duality exists only upstairs and explains the binary weight distributions — structure
visible over the chain ring, invisible below. **Hensel lifting** is the same phenomenon in reverse: a cyclic code over
`𝔽_p` lifts uniquely to a Galois ring, and the lift carries strictly more data. **The standard measure of the loss is the
type** `(k_0,…,k_{s−1})` of I10.4 collapsing to a single dimension. *Caveat that must travel with the name:* there the
passage downstairs is the Gray map, here it is reduction at a split prime — the **shape** is the same, the map is not.
A name and a referee's handle, never a theorem.

**I11.3 Angle 2, and the one result worth having: (K) is a dimension statement, not a counting statement `[D]` / `[S]`.**
Model the certificates at a parameter as the points of a scheme `X` over `ℤ[ζ_n]` (Lane C's certificate scheme).
 *(i)* If the fibre `X_r` is **finite** of degree `D` then `\#X(𝔽_r) ≤ D`: a zero-dimensional scheme has at most `\deg`
 points over any field. **Reduction cannot enlarge the list beyond the characteristic-zero degree, uniformly in `r`** —
 Bézout, with no arithmetic input whatever.
 *(ii)* If `X_r` has **dimension `d ≥ 1`**, Lang–Weil gives `\lvert N − r^d\rvert ≤ (D−1)(D−2)r^{d−1/2} + A(·)\,r^{d−1}`
 with the constant depending only on `(n, D, d)` `[S]` (explicit forms: Cafure–Matera). So `N ≈ r^d`.
> **Dichotomy.** *The census over `𝔽_r` is either `≤` the characteristic-zero degree, or `≥ r(1−o(1))`.* **There is no
> intermediate regime**, because Lang–Weil's error is uniform in the degree. Hence **(K) is not a bound to be proved by
> counting; it is the finiteness — flatness — of one scheme at one prime.**
*What this does to (GR_r) `[D]`:* Lane C's threshold form ("no vertical component carries more than a fixed number of
parameters") is not the natural statement — the natural one is **"no vertical component of positive dimension"**; the
threshold is unreachable from above and unnecessary from below.

**I11.4 Angle 3: (K) as an information bound — and why that shape forbids a counting proof `[D]`.**
> **At a prime of good (étale) reduction, reduction adds exactly `0` bits of census; at a prime of bad reduction it adds
> `d\log_2 r` bits, `d ≥ 1`. The quantity is binary.**
Against §213.5's law `a^*/n ≈ H(ρ)/\log_2(ε\lvert F\rvert)`: one bad prime with `d = 1` contributes `\log_2 r`, of the
order of the **entire** soundness budget. **(K) is not a correction to the capacity law; it is a switch.** That is the
information statement asked for, and its content is negative and useful: *a quantity whose only values are `0` and
`≥ \log_2\lvert F\rvert` cannot be bounded by counting — it must be decided.* The bad primes are those dividing the
**discriminant of the specialisation**, at most `\log_2(\mathrm{disc})` of them: Lane C's "every `⟨0⟩` link transfers iff
`r` does not divide an integer produced by its proof", now with a name, and with the reason it is not checkable — the
integer's bit length, not its definition.

**I11.5 `[S]` Literature verdict on "list size under reduction mod `p`": `[NOT FOUND]`** as a coding-theory topic —
nothing on Reed–Solomon list sizes growing under reduction, nor on decoding radii of lifted codes in that sense. The
subject exists as **uniform point counting** (Lang–Weil; Cafure–Matera's explicit estimates), which is what I11.3 uses.
Recorded as a documented absence: *the question is arithmetic-geometric, not coding-theoretic, and the literature is
organised accordingly.*

**I11.6 The relationship, for the chain `[D]`.** *(Rank-core)* is a **filtration** statement, provable by induction
because its ring has depth `n/2`; its natural invariant is the chain-ring **type** (I10.4), and the `2`-adic induction of
§218.3/§221 is an induction on that filtration. *(K)* is a **finiteness** statement at a split prime, where the ring has
depth `1`: no invariant, hence no induction. **They are not two instances of one problem — they are the two extremes of
the splitting type of one scheme.** A proof of (Rank-core) cannot transfer to (K), not for a technical reason but because
*its inductive invariant is identically trivial at `r`*; and (K) can never be an input to (Rank-core).
**`[C]` A falsifiable prediction, in §215.3's style.** For an **additive** domain in characteristic `2` there is no
reduction at all — the tower is the Frobenius/subspace filtration, in the same characteristic — so such a protocol should
carry **no (K)-type hypothesis and admit no lift**, and its rigidity must be proved in characteristic `p` directly.
Conversely **every `μ_n`-domain protocol over `𝔽_p` with `p ≡ 1 \bmod n` must carry a (K)-type hypothesis**: it follows
from the splitting type, not from these parameters.

## I12. Effective Tate–Voloch for tori: what exists, what does not, and why it would not close (K) anyway

*Round 1, seventh task, asked by Lane G. Bounded literature pass (authorised); everything from outside is `[S]`. Parametric:
`n = 2^m`, conductor `h ∣ n`, prime `r ≡ 1 \bmod n`. Header contract per item.*

**I12.0 `[S]` What the theorem is.** Tate–Voloch, *Linear forms in `p`-adic roots of unity*, IMRN **1996**(12), 589–601:
*for fixed `a_1,…,a_K ∈ ℂ_p` there is `c > 0` such that for all roots of unity `ζ_i`, either `Σa_iζ_i = 0` or
`\lvertΣa_iζ_i\rvert ≥ c`.* **That is exactly our shape** — our quantity is `Σ_kε_kζ^{⟨A_k,b⟩}` with the `a_i = ε_k = ±1`
**fixed** and the roots of unity varying. Their proof has two steps: *(1)* roots of unity of order **prime to `p`** with
the `a_i` **unramified**; *(2)* a reduction of the general case to (1). Conjecture for semiabelian varieties; proved by
Scanlon (and Corpet) over `\bar ℚ_p` by model theory; **ineffective**. Explicit constants are recorded only in a special
case (a curve embedded in its Jacobian, with a model over a number field) — **not the torus**.

**I12.1 `[D]` We sit in the *easy* step, and the mechanism that powers it is dead at our prime.** Our roots of unity have
order `n = 2^m` and `r` is odd, so the order is **prime to `r`**; the coefficients `±1` lie in `ℚ_r`, unramified. So we are
squarely in step (1). But `r ≡ 1 \bmod n` makes every `ζ ∈ μ_n` a **Teichmüller** element (`ζ^r = ζ`), so
`φ(x) = x`: the quantity is Frobenius-fixed and lands in `ℤ_r` itself. **The Frobenius/Teichmüller mechanism that makes
step (1) work yields no equations here** — it is §216's "Frobenius is the identity on the polygon" and I11.1's "the
uniformiser is a unit", seen a third time. *The protocol's own design condition `r ≡ 1 \bmod n`, chosen for the FFT, is
exactly the condition that disarms the effective half of Tate–Voloch.*

**I12.2 `[P]` `⟨r⟩` The effective Tate–Voloch that does exist, with its exact range — and it is the corpus's own gate.**
*fold: → O026's "mass against floor" gate and its conductor-by-conductor discharge (`\lvert c\rvert ≤ 4`, §139), and
NS1003 §60(i)'s norm/`λ_1` certificate; place: → the house is the archimedean factor of the same product formula,
NS1003 §32/§47.*
> **Lemma (Liouville gate).** *Let `h ∣ n`, let `0 ≠ x ∈ ℤ[ζ_h]` have house `B := \max_σ\lvertσ(x)\rvert`, and let
> `𝔭 ∣ r` with `r ≡ 1 \bmod h` (residue degree `1`). Then* `1 ≤ \lvert N_{ℚ(ζ_h)/ℚ}(x)\rvert = ∏_𝔮 \mathrm{Nm}(𝔮)^{v_𝔮(x)} ≥ r^{v_𝔭(x)}`
> *and* `\lvert N(x)\rvert = ∏_σ\lvertσ(x)\rvert ≤ B^{φ(h)}`, *so*
> **`v_𝔭(x) ≤ φ(h)·\dfrac{\log B}{\log r}`, and `x \not≡ 0 \pmod 𝔭` whenever `B^{φ(h)} < r`.** ∎
For a `±1` sum of `K` terms, `B ≤ K`, so the gate is **`φ(h)\log_2K < \log_2 r`: no alias, unconditionally, effectively.**
> **This *is* an effective Tate–Voloch, and the trade-off is exact: each doubling of the conductor halves the admissible
> `\log_2` house.** It is conductor-*dependent*, and conductor-independence is precisely the content of the Tate–Voloch
> theorem — which is the part that is ineffective. So: **effective where we already had it (small `h`, low mass, the
> corpus's gate), ineffective exactly where the prize needs it (the top of the tower).**

**I12.3 `[S]` Uniformity over families: `[NOT FOUND]`.** No version was found whose constant depends only on the degree
and dimension rather than on the individual subvariety. Voloch's own survey of October 2025 (*The `p`-adic distance of
special points to subvarieties*, arXiv:2510.08786) reviews the progress and records the conjecture as *"a uniform bound
for the `p`-adic distance of torsion points … to that subvariety"* — uniform in the **point**, not in the **variety**.
Nothing in the Amoroso–David / Amoroso–Viada line (archimedean height lower bounds, effective Bogomolov on tori, torsion
cosets polynomial in the degree; I8.2) transfers to a `𝔭`-adic proximity statement. **Verdict: no.**

**I12.4 `[D]` And it would not close (K) even if both existed — the decisive point.** Tate–Voloch bounds how **close** a
torsion point *not on* `X` can come to `X`. (K) asks how **many** torsion points **lie on** `X_r`, which by I11.3 is the
**dimension of the fibre**. An effective, uniform Tate–Voloch would say *no alias is shallow* — it would not say *there
are few aliases*, and it says nothing at all about a vertical component, whose points sit **on** `X` at distance `0`.
> **Tate–Voloch is a statement about points; (K) is a statement about a fibre's dimension. They are not the same kind of
> object, and no strengthening of the first is a proof of the second.**
*What an effective uniform Tate–Voloch would buy:* it would rule out *near*-aliases, hence make the finite-fibre branch
of I11.3's dichotomy **checkable** (a bound on `v_𝔭` turns "finite" into "computably finite"). That is worth having, and
it is not what (K) is.

**I12.5 `[D]` The record, plainly, as asked.** *Both answers are no.* **(K) at these parameters is out of reach of the
current literature** — not because the search was short, but for three independent reasons, each recorded above: the
effective half of Tate–Voloch is disarmed by `r ≡ 1 \bmod n` (I12.1); the only effective bound available is the
conductor-dependent Liouville gate, which the prize's conductor exhausts (I12.2); and the theorem, effective or not,
answers a different question from (K) (I12.4). **Consequence for the write-up: the final theorem must be stated
conditionally on a good-reduction hypothesis, exactly as §217.2(d) has it, and the conditionality is structural rather
than provisional.** The one thing that *would* change this is a decision procedure for the fibre dimension at `r` —
a computation, not a theorem (I11.3).

## I17. Vanishing, not concentration: `e_j` is one shell of the weight distribution, and MacWilliams is shell-blind

*Round 1, twelfth task. `N_j(v) := \#\{S ∈ \binom Tj : ΣS ≡ v \bmod n\}`, `n = 2^m`; `T` multiplicative, `x = ζ^{b_x}`.
Parametric; header contract per item.*

**I17.1 (a) There is no anticoncentration statement to look for, because the exact one is already a tautology `[P]` `⟨0⟩`.**
*fold: → I13.1 / `audit_refs_listdecoding.md` §2.3 (the `Φ_n ∣ f` argument) and §224's `A_j` mask; place: none, swept.*
`e_j(T) = Σ_vN_j(v)ζ^v = \hat N_j(χ_1)` — **the record `e_j` *is* the Fourier coefficient of the subset-sum
distribution at the primitive character**, and since `\{ζ^v\}_{v<n/2}` is a `ℤ`-basis,
> **`e_j(T) = 0 ⟺ N_j(v) = N_j(v+n/2)` for all `v` `⟺` the multiset of `j`-subset sums is a disjoint union of
> antipodal pairs** — Rédei–de Bruijn–Schoenberg at `p = 2`, i.e. one line of Gauss's lemma.
So for **exact** vanishing the structure theorem is already there, exact and lossless. **An inverse theorem for
"`\hat N_j = 0` without structure" is not missing; it is trivial.** *(And "no *small* Fourier coefficient without
structure" is false as a general principle — random sets have all coefficients small and no structure. Only exact
vanishing has content.)* The named theory for *which* Fourier coefficients of a set can vanish at prime-power order is
the **uncertainty principle / Chebotarev circle**, and the corpus has it banked with the extremal configurations already
being unions of cosets: `L.delvaux_vanbarel_fourier_prime_power` (Delvaux–Van Barel: Thm 5 Chebotarev, Lemma 9 the mod-`p`
shadow, Thm 10 the extremal rank-deficient size with coset configurations), plus §16/§28/§122's uncertainty thread.
**Nothing new is needed here; the difficulty was never the single `j`.**

**I17.2 (a, coding form) The shell identity — and why MacWilliams cannot see the tower `[P]` `⟨any⟩`.**
*fold: → NS1003 §65's shell closure / gap theorem (banked in its strongest form, §222.3), and the measured lossiness of
`coding_reframe.md` / `notes/lens_ag_combinatorial.md`, which this explains; place: none, swept.*
`N_j` is the **coset weight distribution** of the binary cube under the single `ℤ/n` check `b`: `N_j(v)` counts the
weight-`j` binary words of syndrome `v`. Its transform is exact and is the whole tower:
> **`\hat N_j(u) = e_j(T^u)` and `N_j(v) = \frac1n Σ_{u∈ℤ/n}ζ^{−uv}\,e_j(T^u)`**, with the sum **graded by `v_2(u)`**:
> `u` odd gives the Galois orbit of `e_j(T)`; `u = 2u'` gives `e_j\big((T^2)^{u'}\big)` — *the fold*. So the shells of
> the weight distribution are exactly the levels of the fold tower.
Consequences, and they settle the suspicion:
 *(i)* `\hat N_j ≡ 0` for all `j ≤ s` (i.e. `N_j` **flat**) is Delsarte's orthogonal-array / **dual-distance** condition.
 *(ii)* **Our hypothesis is one shell, not all shells**: `e_j(T) = 0` kills the `φ(n)` primitive characters at once (the
 Galois orbit — NS1003 §65's shell closure, `\hat f(i) = 0 ⟹ \hat f(bi) = 0` for odd `b`) and says **nothing** about the
 shells below. **So it is strictly weaker than a dual-distance statement and cannot be read off from MacWilliams.**
 *(iii)* Hence **MacWilliams, Pless and Delsarte are shell-blind**: they are identities for the *total* distribution,
 which averages over `u`. That is the *mechanism* behind the corpus's already-measured loss
 (`A_{2d}/P_d ≍ p^{2d−w}/2^{2d}`): the alphabet-uniform machinery sums the shells, and the tower lives in the grading.
**Verdict on the suspicion: half right.** Flatness *is* a dual-distance condition; our condition is one Galois orbit of
it, and the gap between them is precisely the fold tower — which is the whole problem.

**I17.3 (b) The transfer is *not* needed — redirect `[D]`.** Inverse Littlewood–Offord concludes *localisation* from
*concentration*; we have neither hypothesis nor conclusion of that shape. For exact vanishing the implication we want —
consecutive vanishing `⟹` translation-invariance — is **already a banked theorem, exact, in characteristic `0`, with no
condition on any prime**: NS1003 §65's gap theorem (`a` consecutive vanishing frequencies force period
`n/2^{⌊\log_2a⌋}`), which via Newton is the corpus's M2/M3 route. So:
> **Nguyen–Vu / Nguyen–Wood are not on the critical path.** Their `p ≫ n^C` obstruction is real and irrelevant: the
> `𝔽_r` version of the ruler is `(K)` (§65(c): mod `𝔭` the propagation lands on `σ_b^{-1}𝔭`), which is I11's dimension
> question, not an anticoncentration one.
`[D]` **Where anticoncentration genuinely belongs** is the *other* branch: **approximate** statements — "few `γ` have a
small residue", bounded exceptions, the census counts — i.e. the Halász route. **Recommendation: Lanes A and G should
spend on the exact branch (the ruler, the shell grading) and treat localisation as belonging only to the counting
branch.** Three lanes converging on a dual formulation is, as suspected, misdirected effort.

**I17.4 (c) The partition holds, and the third object exists `[D]`.** In coding vocabulary the two are standard and
genuinely disjoint: the **mass gate** is a *minimum-distance certificate for one word* ("this syndrome is non-zero" —
I12.2's `v_𝔭(x) ≤ φ(h)\log B/\log r`), and **Halász** is a *weight-distribution / list-size bound* ("few words have
small syndrome"). Neither is an identity. The classical layer they both omit is the third:
> **exact linear relations among the counts — the MacWilliams / Pless / Delsarte layer.** Here that layer is
> **I17.2's shell-graded Fourier inversion `N_j(v) = \frac1nΣ_uζ^{−uv}e_j(T^u)`** — exact over every field, neither
> pointwise nor a bound, and **the only one of the three in which the fold tower is visible at all.**
`[D]` *The empirical pattern is real.* Every load-bearing step this programme has found is an exact identity: the mirror
law; Theorem `E_k`'s equality case; the Padé/McMillan relation `Σε = N` (I15.2); the norm identity
`Λ_0^2 − wΛ_1^2 = Λ_{T^2}` (I15.3); `‖e_j‖^2 = ‖e_{M−j}‖^2` (§224); the exact subset-product fibre (I7.2); and now the
shell identity. **The gate and Halász bound; the identities *decompose*. This programme advances on the identities.**

## I16. The excess is a Padé block; and the three roles of `ℤ/2`, with the sheet obstruction identified

*Round 1, eleventh task. Parametric: fold `M = 2^κ`, conductor `n = 2^m`, filter degree `q`, gap length `L`,
excess `e := L − q`, periodicity defect `\mathrm{def}_M(T)`. Header contract per item.*

**I16.1 (a) `e` is a jump in the linear complexity profile — i.e. a Padé block `[P]` `⟨any⟩`.**
*fold: → I14.3's Padé block structure and the linear-complexity/Berlekamp–Massey profile; O026's filter windows; place:
none, swept NS1003 §32/§47/§48/§49.*
"A filter `A` of degree `q` annihilates `L` consecutive coefficients of `Λ_T`" is precisely "the coefficient sequence
`(Λ_j)` obeys a linear recurrence of order `q` on a window of length `L`". The classical dictionary is exact:
> **a recurrence of order `q` valid on `L > q` consecutive terms `⟺` the `L×(q+1)` Toeplitz window drops rank `⟺` the
> linear complexity profile of `(Λ_j)` has a **plateau** of length `e = L − q` `⟺` the Padé table of `Λ_T` has a
> **non-normal block** of size `≥ e`.** (Massey's profile; the block theorem of I14.3.)
**So the corrected law reads, with the filter eliminated:**
> **`(\text{Padé block size of }Λ_T) + \mathrm{def}_M(T) ≤ M − 1`** — *a split locator cannot be simultaneously far from
> periodic and low in linear complexity.*
*Both equality cases check `[P]`.* A full coset `T = xμ_M` has `Λ_T = 1 − x^Mz^M`: complexity `0`, `q = 0`, `L = M−1`,
so `e = M−1`, `\mathrm{def} = 0`. A coset minus one hole, `T = xμ_M∖\{x_0\}`, has `Λ_T = (1−x^Mz^M)/(1−x_0z)`, whose
coefficients `Λ_j = x_0^{\,j}` (`j ≤ M−1`) are **geometric**: complexity `1`, `q = 1`, `L = M−1`, `e = M−2`,
`\mathrm{def} = 1`. In both, `e = M−1−(\text{linear complexity})` and `\mathrm{def} = (\text{linear complexity})`.
`[C]` **A decomposition worth trying, since it splits the law into two easier halves:** `q ≥ \mathrm{def}_M(T)` (*the
filter must pay for every hole*) and `L ≤ M−1` (*no gap longer than one coset's worth*); together they give the law, and
both hold with equality on the two extremal cases.
`[D]` **One scope question for Lane A, in the spirit of I8.4.** As literally stated the law needs `M` to be the
**primitive** period: a `μ_{2M}`-periodic `T` has `Λ_T ∈ F[z^{2M}]`, hence `q = 0`, `L = 2M−1`, `e = 2M−1`, while
`\mathrm{def}_M(T) = 0` (a union of `μ_{2M}`-cosets *is* a union of `μ_M`-cosets) — so `e + \mathrm{def} = 2M−1 > M−1`.
Either `\mathrm{def}_M` is defined to exclude this, or the law should read with `M` the largest period. One line to check;
an enumeration at a single `M` would not see it.

**I16.2 (b) The three roles of `ℤ/2` — the reading is correct, and here are their exact homes `[P]` `⟨any⟩`.**
*fold: → §216.1's list of the programme's symmetries, now separated by *type*; place: none, swept.*
| role | what the `ℤ/2` is | where it lives | fixed/associated object |
|---|---|---|---|
| **parity** | an **element**: the half-turn `x ↦ −x = ζ^{n/2}x` | `μ_2 ⊆ μ_n` | quotient `=` the fold; isotypic split `=` even/odd, i.e. I15's `Λ_0, Λ_1` |
| **mirror** | an **automorphism**: `x ↦ x^{-1}` | `⟨−1⟩ ⊆ \mathrm{Aut}(μ_n) = (ℤ/n)^×` | fixed points `=` self-inversive locators (§219.2); with the rotations, the dihedral group |
| **sign / spin** | a **torsor**: the deck group of `x ↦ x^2` | sections of `μ_n \to μ_{n/2}` over a set | the sheet group `(ℤ/2)^{\lvert T^2\rvert}` (§202), a torsor, not a group |
**These are three genuinely different `ℤ/2`s** — an element of the group, an element of the automorphism group, and the
fibre of a covering — and §132's "no period, no mirror and no sign row" is literally "none of the three roles". §133's
"at the singularity `−1 = 1`" is exact: at depth `0` the mirror acts trivially (every `x ∈ μ_2` is its own inverse), the
half-turn is the only nontrivial element and the cover degenerates — **the three coincide at the bottom and separate one
digit per level of depth.** The reading is confirmed.

**I16.3 The sheet obstruction, named — and it is a *third* carry `[P]` `⟨any⟩`.**
*fold: → §202's sheet group and §221.2's carry cocycle (a **different** cocycle — see below); §223 already flagged a
carry name-collision, this makes three; place: none, swept.*
The sheet group is the torsor of **set-theoretic** sections of `1 \to μ_2 \to μ_n \xrightarrow{\;x^2\;} μ_{n/2} \to 1`.
Ask for a **coherent** (multiplicative) global section and the obstruction is the **extension class**; writing additively
`0 \to ℤ/2 \to ℤ/2^m \to ℤ/2^{m−1} \to 0` and taking the section `s(b) = b` on representatives,
> **`c(b,b') = s(b)+s(b')−s(b+b') = 2^{m−1}·[\,b+b' ≥ 2^{m−1}\,]` — the binary carry out of the top bit — a `2`-cocycle
> whose class in `H^2(μ_{n/2};\,μ_2) ≅ ℤ/2` is *non-zero*, because `μ_n` is cyclic and not `μ_2 × μ_{n/2}`.**
So: **yes, the obstruction to a coherent global sheet is a cohomology class, and the carry is its cocycle** — but in
degree `2` and for the *quotient group*, whereas **§221.2's `κ_g` is a `1`-cocycle of the Galois group `(ℤ/n)^×`**.
> **Three carries, to be kept apart from now on:** (1) the **extension carry** `c(b,b')` — `H^2`, the sheet obstruction
> (here); (2) the **Galois-position carry** `κ_g(s) = ⌊gs/n'⌋` — `H^1` (§221.2, G8's holonomy); (3) NS1003 §54–§55's
> **split-pair carry law**. They are the same arithmetic operation in three different cohomological roles.
`[D]` *Is it "spin"?* The **shape** is exactly a spin structure — lifts along a double cover, an `H^2` obstruction, an
`H^1` ambiguity when lifts exist — and the analogy is tighter than usual: `μ_n ⊂ S^1`, the squaring map is the circle's
double cover, and its **two** sections are the periodic and antiperiodic lifts, i.e. the two spin structures on `S^1`
(a torsor under `H^1(S^1;ℤ/2) = ℤ/2`). So "spin" is a **correct picture and an incorrect attribution**: the mathematics
is the group cohomology of a cyclic `2`-group, and the honest name is *the extension class of the fold*. With that,
§217's "broken symmetry is bounded" does become **"a cohomology class is bounded"**, and the descent's per-level choice
of sheet is literally a cochain — one bit per level, which is I15.3's `(ℤ/2)^{\lvert T^2\rvert}` accumulated down the tower.

**I16.4 The two steers are one steer, and the identification is exact rather than analogical `[P]` `⟨0⟩`.**
*fold: → **O026 §165's "inverse Littlewood–Offord for locators"** is banked — credit it; what is new here is only the
identification of LO's sign variable with the sheet torsor; place: → the archimedean face, NS1003 §32/§47.*
Let `T ⊂ μ_n` lift `T^2 ⊂ μ_{n/2}`. Choosing a sheet means choosing `\sqrt y` for each `y ∈ T^2`, so **every symmetric
function of `T` is literally a signed sum over the sheet torsor**:
> **`e_1(T) = Σ_{y ∈ T^2} ε_y\sqrt y`, `ε ∈ \{±1\}^{T^2}`** — a Littlewood–Offord sum whose coefficients are roots of
> unity and whose signs **are** the spin variables.
So *"use the central limit theorem" is exactly "average over the sheet torsor"*, and **structure is exactly the failure
of that average to be Gaussian** — which is the inverse Littlewood–Offord phenomenon, with the arithmetic of `μ_n` as
the structure it detects. **The two steers are one steer.** `[D]` This also says which inverse theorem (Q) wants: not an
inverse theorem for sets, but an **inverse Littlewood–Offord theorem in the sheet variable**, whose structured cases
should be exactly the periodic lifts — and the corpus already has that thread (O026 §165), so the contribution here is
the *variable*, not the tool.

## I15. The scroll under the fold: the descent is restriction of scalars, and one mechanism answers all four questions

*Round 1, tenth task (NS1002 §27's fold descent for gaps, module-theoretic half). Parametric: conductor `n`, modulus
exponent `N`, locator degree `≤ t`, residual degree `< t`; `w = z^2`, `N' = N/2`. Header contract per item.*

**I15.0 The one mechanism `[P]` `⟨any⟩`.**
*fold: → §202's sheet group (the descent's fibre, item 3) and §215.2's "folding `=` interleaving" (item 1); place: none,
swept NS1003 §32/§47/§48/§49.*
> **The even/odd split of the key equation is *restriction of scalars* along the quadratic extension `F[w] ⊂ F[z]`,
> `w = z^2`.** Everything below is a consequence: the rank doubles because restriction of scalars doubles rank; `Σε` is
> conserved because it is a determinant; and splitness becomes a **norm** because the norm is the determinant of the
> regular representation.

**I15.1 (a) The object, and its name `[P]` `⟨any⟩` / `[S]`.** With `S = S_0(w) + zS_1(w)`, `Λ = Λ_0(w) + zΛ_1(w)`,
`Ω = Ω_0(w) + zΩ_1(w)`, the single congruence `SΛ ≡ Ω \pmod{z^N}` splits into
> `S_0Λ_0 + w\,S_1Λ_1 ≡ Ω_0`, `S_1Λ_0 + S_0Λ_1 ≡ Ω_1` `\pmod{w^{N'}}`, i.e.
> **`\begin{pmatrix}S_0 & wS_1\\ S_1 & S_0\end{pmatrix}\begin{pmatrix}Λ_0\\ Λ_1\end{pmatrix} ≡ \begin{pmatrix}Ω_0\\ Ω_1\end{pmatrix}`** — *the matrix of multiplication by `S` in the regular representation of `F[z]` over `F[w]`.*
So it is a **`2×2` matrix key equation**, equivalently a **vector Hermite–Padé / simultaneous Padé** problem of order
`N'`. `[S]` The standard vocabulary: its solution set is computed by an **order basis** (also *`σ`-basis*, *minimal
approximant basis*) — Beckermann–Labahn, *A uniform approach for the fast computation of matrix-type Padé approximants*
(1994); in coding it is **matrix / multisequence Berlekamp–Massey**. *Check, not coincidence:* multisequence key
equations are exactly **interleaved** decoding, and folding **is** interleaving (§215.2, I1) — the descent had to land
here.
**Rank and indices `[P]`.** `M' = \{(Λ_0,Λ_1,Ω_0,Ω_1) ∈ F[w]^4\}` subject to the two congruences is **free of rank `4`**,
generated by `(1,0,S_0,S_1)`, `(0,1,wS_1,S_0)`, `(0,0,w^{N'},0)`, `(0,0,0,w^{N'})`. Upstairs the module was free of
rank `2` (`(1,S)`, `(0,z^N)`).

**I15.2 (b) The transformation law, and the conserved quantity `[P]` `⟨any⟩`.** The basis matrix above is triangular with
determinant `(w^{N'})^2 = w^{N}`, so its **Forney degree** (`= Σ` of the minimal indices `=` McMillan degree) is `N` —
the same as upstairs, where `\deg Λ_1 + \deg Λ_2 = N` is the classical Euclidean relation. Since the descent is a change
of basis it preserves the solution set, and degrees correspond by `\deg_z = 2\deg_w + s`, `s = (0,1,0,1)`:
> **Hilbert-function law.** `Σ_{i≤2}\max(0, D−ε_i+1) = Σ_{j≤4}\max\big(0, ⌊(D−s_j)/2⌋ − ε'_j + 1\big)` for all `D`; both
> sides have leading term `2D − N`.
> **Descent law.** *The rank doubles and `Σε` is conserved.* After `k` levels: **`2^{k+1}` minimal indices summing to
> `N`**, in the shifted grading `s ∈ \{0,1\}^{2^k}` — hence `\min_iε_i^{(k)} ≤ N/2^{k+1}`.
**So the conserved quantity exists and is the McMillan degree of the syndrome pencil** — the natural bookkeeping for an
induction on the tower, exactly as hoped. *(There is no bijection of indices: the ranks differ. The invariant is the
Hilbert function, and its two coefficients are the rank growth and `Σε = N`.)* *(Consistency with Lane G: `\mathrm{codim}\,𝒦_γ ≤ a`
is the same Hilbert function read at one degree; per-parameter extremality is a statement about one `D`, census
extremality about the split points — I14.2's boundary and G2.2's equality case are that one function seen twice.)*

**I15.3 (c) Splitness becomes a norm — it survives, but it stops being linear `[P]` `⟨0⟩`/`⟨any⟩`.** `Λ(−z) = Λ_{−T}(z)`,
so the polyphase components are the `±` eigenparts of the locator under the antipodal involution:
`Λ_0(z^2) = \tfrac12(Λ_T + Λ_{−T})`, `zΛ_1(z^2) = \tfrac12(Λ_T − Λ_{−T})`. **Neither is a locator of anything.** What
descends is their determinant — the norm of the regular representation:
> **`Λ_0(w)^2 − w\,Λ_1(w)^2 = Λ_T(z)Λ_{−T}(z) = Λ_{T^2}(w)`, split over `μ_{n/2}` with multiplicities `m_y = \lvert T ∩ \{±\sqrt y\}\rvert`.**
So the split hypothesis becomes **a norm/Pell condition, quadratic in the module's coordinates**, while the key equation
stays linear. And the information lost is exactly the choice of square roots:
> **the fibre of the descent is the sheet group `(ℤ/2)^{\lvert T^2\rvert}` of §202** — the broken part of the symmetry,
> where the twisted sets live.
`[D]` *Verdict, stated as plainly as I14.4:* **the descent does carry the only hypothesis with content, but not inside
the linear theory.** An induction down the tower cannot stay among modules and minimal indices; at every level it must
solve a norm equation and choose a sheet. That is not a blocking negative — it is a precise statement of where the work
is, and it is the same sentence as §217's "broken symmetry is bounded", reached from the module side.

**I15.4 (d) The uniqueness boundary is exactly conserved — so the descent is not, by itself, an induction `[P]` `⟨any⟩`.**
Upstairs the solution space has dimension `≥ (t+1) − (N−t) = 2t − N + 1`; uniqueness up to a scalar is `2t < N`.
Downstairs the unknowns are the *same* `t+1` coefficients (repackaged as `Λ_0, Λ_1`) and the conditions are the *same*
`N−t` coefficients (repackaged by parity), so
> **the excess `2t − N` is unchanged, and the boundary `2t < N` maps to `2\cdot\tfrac t2 < \tfrac N2`, i.e. to itself.**
**Neither towards nor away.** The descent is a relabelling, so it cannot move the problem towards unique decoding; the
rate-like ratio `t/N` is a descent invariant. *Therefore the good news of the round is (b) and (c), not (d):* the tower
gives a conserved quantity (`Σε = N`, rank `2^{k+1}`) and a precise location for the difficulty (the norm form and the
sheet group), but **no linear gain in the direction of uniqueness** — consistent with I14.4, where the linear data was
already shown to be vacuous on the unknown factor.

`[D]` **Admissibility check (scout, O026 §138(c)).** A union of `k ≥ 4` half-cosets in distinct `μ_M`-cosets is
coset-free and self-pierced. Nothing in I15 asserts rigidity or periodicity, so the example is admitted: I15.2 is a
Hilbert-function identity, I15.3 an algebraic identity, I15.4 a dimension count — all true for that configuration, which
lands in the norm form with its own sheet data and is exactly the kind of object the descent must be able to see.

## I14. §244's product gap is the key equation: the scroll has three standard names, and the gap alone is vacuous

*Round 1, ninth task. `S_γΛ_T ≡ Ω \pmod{z^N}`, `\deg Ω < t`. Parametric; header contract per item.*

**I14.1 The central object, with its three names `[P]` `⟨any⟩` / `[S]`.**
*fold: → §199.4's kernel scroll and §211.3's "cone over a scroll of codimension `Σε_i − 1` in its span" — the corpus's
`ε_i` are already Kronecker's letter; place: none, swept.*
`[S]` **Fitzpatrick**, *On the key equation*, IEEE-IT **41**(5) 1290–1302 (1995): the solutions form the
**solution module** `M = \{(u,v) ∈ F[z]^2 : u ≡ Sv \bmod z^{N}\}`, free of rank `2`, with a **Gröbner basis** of two
elements for the `(1,−1)`-weighted lex order (equivalently the Euclidean remainder sequence on `(z^N, S)`); degrees
`d_1 + d_2 = N`. Companions: Fitzpatrick–Flynn, *A Gröbner basis technique for Padé approximation*; Farr–Gao, *Gröbner
bases, Padé approximation, and decoding of linear codes*.
`[P]` **The identification asked for.** The admissible locators of degree `≤ t` are
`\{a\,Λ_1 + b\,Λ_2 : \deg a ≤ t−d_1,\ \deg b ≤ t−d_2\}` — and *that parametrisation is the definition of a rational
normal scroll* `S(e_1, e_2)`, `e_i = t − d_i`, embedded in its span with codimension `Σe_i − 1`. Hence
> **the kernel scroll `=` the degree-truncated solution module of the key equation `=` the kernel of the syndrome
> pencil in Kronecker canonical form, whose *minimal indices* are the `ε_i`.** Three names, one object; and **(Q) is
> exactly: *the split points of this scroll are the periodic ones, up to bounded corrections.*** *(Consistency: §211.3's
> codimension `Σε_i − 1` is the scroll's codimension in its span, and Kronecker's minimal indices are classically
> written `ε_i` — the corpus was already using the classical notation.)*

**I14.2 The uniqueness boundary `[S]` / `[D]`.** `\deg σ + \deg ω < N` gives uniqueness up to a scalar: the module's
minimal element is the answer, and the scroll degenerates to a point. **That is the unique-decoding regime, and §168
Thm 3 sits exactly on that boundary.** Past it the module has genuine rank `2` and the ambiguity *is* the scroll. So the
census lives precisely where the key equation stops determining its own solution — which is the same sentence as I3.5's
"bases are the words just past the Metzner–Kapturowski radius", now on the algebraic side.

**I14.3 Padé shares the integrality objection; it does not answer it `[S]` / `[D]`.** A gap in a product is a Padé
condition, and the classical description of non-uniqueness is the **block structure** of the Padé table: the table is
partitioned into square blocks, constant on each, and inside a block the approximant of the *requested* degrees does not
exist — the **non-normal** case. That is chain note §4's "the pair need not be integral", in the classical vocabulary:
the theory **names** the failure (a Padé block / a non-normal table) and describes its size, but does not remove it.
*And it cannot see splitting:* the module, the Gröbner basis, the block structure and the scroll type are all invariant
under field extension, while "`Λ` splits over `μ_n`" is not. **No invariant of Padé/key-equation theory can distinguish a
split denominator from any other.**

**I14.4 `[P]` `⟨any⟩` The decisive negative: the gap alone says nothing about the unknown factor.**
*fold: → the vacuity is the converse of §199.4's construction; place: none, swept.*
> **Lemma.** *For every `Λ ∈ F[z]` with `Λ(0) ≠ 0` and every `Ω` with `\deg Ω < t` there is a series `S` with
> `SΛ ≡ Ω \pmod{z^N}`* — namely `S := ΩΛ^{-1} \bmod z^N`, `Λ` being invertible in `F[[z]]`. ∎
Locators have `Λ_T(0) = 1`, so **every** split `Λ_T` occurs for some `S`. Therefore:
> **A long gap in a product imposes *no* condition on the unknown factor by itself. There is nothing to deconvolve.**
The entire content of the certificate condition is carried by the two side constraints: **(a)** `S` is not free — it is
the syndrome of a member of a **two-dimensional pencil**; **(b)** `Λ` is **split** over the polygon. *This confirms the
suspicion in the strongest form: the split hypothesis and the pencil restriction do all the work, and no deconvolution
theorem can supply either.*

**I14.5 `[S]` What the signal-processing literature says, and the one transferable remark.** Blind deconvolution is
**unidentifiable for almost every pair of unconstrained inputs**; identifiability needs side information — subspace or
sparsity models, coprimality of the channels plus a data-length and linear-complexity condition in the multichannel
(cross-relation) setting (Tong–Liu–Soon–Huang on indeterminacy; Li–Lee–Bresler, *Identifiability … under minimal
assumptions*; *Fundamental limits of blind deconvolution I: the ambiguity kernel*). **So the literature's answer matches
I14.4: no theorem of the form "a long spectral gap forces a factor to be sparse or periodic" exists, and none can.**
One remark does transfer: in **spectral factorisation** the classical ambiguity is the reflection `z_0 ↦ 1/\bar z_0`
(all-pass / Blaschke factors), and **our locators are self-inversive (§219.2), i.e. fixed by it** — the mirror law says
the classical ambiguity of this problem is, for us, a *symmetry* rather than an ambiguity. That is why the mirror gives
a second equation instead of a second solution.

## I13. Dvornicich–Zannier 2002: it is the **vacuous** form — settled, with a counterexample that needs no paywall

*Round 1, eighth task, at Lane A's request. Verdict: **stop hoping.** Two independent abstract-level restatements agree,
and an explicit two-line counterexample refutes the decisive form outright, in exactly the regime the lane would use it.*

**I13.1 `[S]` What the paper is and says.** R. Dvornicich, U. Zannier, *Sums of roots of unity vanishing modulo a prime*,
**Archiv der Mathematik 79 (2002), 104–108** (doi 10.1007/s00013-002-8291-4); companion, *On sums of roots of unity*,
Monatshefte für Mathematik **129** (2000), 97–108. The primary is paywalled (Springer IdP redirect; the citing
open-access paper's PDF would not extract). Two independent secondary restatements say the same thing: the paper
classifies congruences `Σ_{i<k}a_iζ_i ≡ 0 \pmod ℓ` and obtains
> ***"the same inequality"** as Conway–Jones (1976), **"in terms of the number `k` of roots and their common order"***.
**No term in `ℓ` is mentioned by either restatement.** That is the **length-versus-`\{p ∣ Q\}`** form — the one that is
**vacuous at `Q = 2^m`**.

**I13.2 `[P]` `⟨r⟩` The decisive form is false — a counterexample, not an inference.** Take `Q = 4`, `ζ_4 = i`, `ℓ = 5`:
> **`1 + i + i = 1 + 2i`**, and `N_{ℚ(i)/ℚ}(1+2i) = 5`, so `(1+2i)` **is** a prime of `ℤ[i]` above `5` (residue degree `1`,
> as `5 ≡ 1 \bmod 4`) and the sum is `≡ 0` modulo it.
Minimal: the proper subsums are `1`, `i` (units), `1+i` (norm `2`) and `2i` (norm `4`) — none divisible by `5`. So this is
a **minimal** vanishing sum modulo `ℓ = 5`, of `k = 3` `2`-power roots of unity with coefficients `+1` (equivalently
`k = 2` distinct roots with coefficients `1, 2`). Testing the two candidate forms:
> hoped-for (adjoin `ℓ`): `(ℓ−2) + Σ_{p∣Q}(p−2) ≤ k−2` reads `3 + 0 ≤ 1` — **false**;
> Conway–Jones shape (`\{p ∣ Q\}` only): `0 ≤ 1` — **true, and vacuous.**
**So `k ≥ ℓ` at `Q = 2^m` is false, and the counterexample lies exactly in the lane's regime** — `±1` coefficients with a
repeated exponent, which is what `Σ_kε_kζ^{⟨A_k,b⟩}` produces whenever two rows of `A` agree on `b`.

**I13.3 `[D]` And no decisive form can exist, for a reason worth recording.** For `k = 3` the condition is
`1 + g^{u} + g^{v} = 0` in `𝔽_r` for `g` of order `n`: **one equation in `n^2` pairs**, so the expected number of
`3`-term aliases is `≈ n^2/r`. It is positive for `n^2 > r` and small for `n^2 ≪ r`, but it is **never zero for
structural reasons** — the obstruction is *quantitative*, never structural. Hence no conductor-free lower bound on `k`
in terms of `ℓ` can hold, and **the mass gate (I12.2) is not one tool among several: it is the only kind of tool there
is.** *Consistency with Lane A's two checks:* length `2` is impossible because `N(ζ^a ± ζ^b)` is a power of `2` — true,
and now placed: **the true threshold is `3`, not `ℓ`.** The `2`-power-dominated norms are a length-`2` phenomenon only.

**I13.4 `[D]` Consequence.** Lane A's table stands; the mass gate remains necessary; the two-hub and hub-multiplicity
questions stay `⟨0⟩`, short by their measured margins, and no bounded-length `⟨0⟩` statement transfers to `𝔽_r` for free.
*This closes the question:* the only route from `⟨0⟩` to `⟨r⟩` for bounded-length instances is `φ(h)\log_2(\text{house}) <
\log_2 r` (I12.2), conductor by conductor — which is what the corpus has been doing all along, and now provably the only
thing available.

**The prize is not proved.**

## I18. The fold as logistic/Chebyshev map, circle codes, tilings, twindragon, Games–Chan: attribution, and what transfers (round 14)

*Literature and corpus check of the orchestrator's readings (a)–(e). **The prize is not proved**, and nothing here moves an
open statement. Literature tags: `[S]` = source opened this round (URL in the round report) or as marked; "memory" = not
opened. Nothing literature-tagged is load-bearing. Header contract per item.*

**I18.0 The seven grep hits are false positives `[S]` (corpus).** In `targetE_stepanov_average_orbit.md`,
`anchored_ladder_field_design.md`, `spectral_lemma_two_constraint.md`, `variance_of_excess.md`, `uline_energy_attempt.md`,
`smooth_prize_composition.md` every "Chebyshev" is the **inequality** (moment `→` tail), used to show that moment
interpolation is too weak (`variance_of_excess.md:250`, `smooth_prize_composition.md:103` are the negative verdicts);
"Ulam" in `descent_certificate_roadmap.md:116` is a Lean tool name. **None bears on (a)–(e).**

**I18.1 (a) The conjugacy — correct, classical, and already banked except for one join `[S]` `⟨0⟩`/`⟨any⟩` for the algebra.**
*fold: → `PRIZE_PROOF_ROUND170` :12,:46–50 (`T_2` on the involution quotient, `μ_{2n} →` Chebyshev–Lobatto nodes, domain
`= f^{-k}(1)`); `PRIZE_PROOF_ROUND348` :17,:20 (Lyapunov `\log 2`, Brolin–Lyubich); orthocentre note :676 (`u ↦ u^2−2`), :882
(§29's tree `=` preimage tree); arcsine: `ORCH_the_equilibrium_alphabet.md` :37–52, `CHAIN.md` B173. place: none.*
The statement is right: `x = \sin^2(θ/2)`, `c = 1−2x = \cos θ`, `z ↦ z^2` becomes `x ↦ 4x(1−x)` and `c ↦ T_2(c)`; `z ↦ −z` is
`x ↦ 1−x`; invariant law arcsine, exponent `\ln 2` (standard; from memory). Attribution Ulam–von Neumann, *Bull. AMS* 53 (1947)
1120 (abstract) — confirmed **only through secondary citations**, original not opened. Two remarks the reading omits:
 *(i)* the corpus filed the *logistic* form as **spent and negative** (`PRIZE_PROOF_ROUND82` :18, `BRAINSTORM_THE_BAND…` :134):
 the conjugacy carries ergodic (almost-every-orbit) information, and `μ_{2^m}` is a **measure-zero, postcritically finite**
 backward orbit — arcsine/Lyapunov describe where the tree equidistributes, not relations inside it.
 *(ii)* `[P]` `⟨any⟩` on the quotient the tree is **not regular**: `z = ±1` are the ramification points of `z ↦ (z+1/z)/2`,
 so `μ_{2^m}` maps to `2^{m−1}+1` nodes, the two ends having one sheet. *This is exactly why Circle STARKs work on
 twin-cosets that avoid the fixed points of the mirror.* The only unbanked item is the **join** of B173/ORCH (arcsine) to
 R170/R348 — bookkeeping, not mathematics.

**I18.2 (b) Circle codes: the claim is verified, and everything there is inherited from RS `[S]` `⟨r⟩`.**
*fold: → corpus `L.hlp24_circle_starks` (2026-08-26), `lit_sweep20` :264–285; also `circle_domain_frobenius.md`,
`judge_twin_coset_rigidity.md`, `circle_covered_strip_transfer.md` (not re-read). place: none.*
Haböck–Levit–Papini, ePrint 2024/278 (PDF opened): eq. (1) `π(x,y) = (2x^2−1, 2xy)`, eq. (2) `J(x,y) = (x,−y)`; §4 "the
squaring endomorphism … is the 2-to-1 map `x ↦ 2x^2−1`". So **after the first `J`-projection the circle-FFT fold *is* `T_2`**;
the paper never says "Chebyshev". **It proves no proximity gap of its own**: Remark 7 (circle code `=` AG code of genus `0`
`=` GRS), Theorem 1 (distance-preserving isomorphism to `RS_{N+1}[F,S]`, `S ⊂ 𝔽_p` the stereographic image), Corollary 1
(Guruswami–Sudan carried over), §6 ("soundness analysis … in large parts verbatim" from BCIKS20, `θ < 1−\sqrtρ`), Appendix A/B.
> **Plainly: there is no proximity-gap, correlated-agreement or list-decoding result for circle or Chebyshev-folded
> domains that is not the domain-agnostic RS result up to Johnson.** None found in BCHKS 2025/2055, Crites–Stewart
> 2025/2046, Gao et al. 2025/870, ECFFT II (memory); no "Chebyshev/Dickson FRI" gap paper found (search-level negative, perishable).
**Nothing pulls back to `μ_{2^m}`**, for a structural reason `[D]`: a domain-agnostic theorem cannot see smoothness, and the
prize lives exactly where the domain matters. The arrow points the other way: via `z = x+iy` (Haböck–Lubarov–Nabaglo 2023/824,
`p ≡ 3 \bmod 4`) the circle domain **is** `μ_{2^m} ⊂ 𝔽_{p^2}` (norm-one torus) and the Chebyshev-domain code is the
mirror-invariant part of the Laurent-window RS code — so a theorem on `μ_{2^m}` over `𝔽_{r^2}` would *export* to circle
codes; they are a customer, not a supplier. (The Laurent-window form is our derivation; neither paper states it.)
**Corpus discrepancy to fix:** `lit_sweep20` :331 says CA reaches circle codes "via the BCIKS transfer"; the later corpus
entry corrects this — *no transfer is performed; the theorems assume nothing on the domain*. This round's reading of App. A/B
agrees with the correction. `lit_sweep20` should carry an `[X]` pointer.

**I18.3 (c) Tilings: exact statement and citations `[P as cited]` `⟨0⟩`.**
*fold: → `L.coven_meyerowitz_tiling` (2026-09-08, primary read); NS1003 :2068 (d) — the standing verdict; NS1002 (TIL);
`PRIZE_PROOF_ROUND426` :95. place: none.*
 *(1)* The divisibility criterion is **Coven–Meyerowitz, J. Algebra 212 (1999), Lemma 1.3** (not their T1/T2 theorems):
 `A ⊕ B = ℤ/n ⟺ A(1)B(1) = n` and `Φ_t ∣ A(x)` or `Φ_t ∣ B(x)` for every `t > 1`, `t ∣ n`. At `n = 2^m`: Theorem B1 (tiles `⟹`
 T1) gives `|A| = \prod_{s∈S_A}Φ_s(1) = 2^{\#S_A}`, and `|A||B| = 2^m` forces **exactly one** — the orchestrator's statement is
 Lemma 1.3 + B1 + their Lemma 1.1(4). Prime-power case earlier: **Newman, J. Number Theory 9 (1977) 107–111**.
 *(2)* "Every factorisation of a cyclic `p`-group has a periodic factor" (hence, recursively, digit tilings with shear) is the
 **Hajós property** of `ℤ/p^n`: Hajós 1950 (Časopis 74, 157–162), de Bruijn "On the factorization of cyclic groups", Sands
 1957 (Acta Math. Hung. 8, 65–86); good cyclic orders listed in Lagarias–Szabó (math/0008132) and Szabó's 2004 book.
 **Unresolved:** who proved `p^n` first (Rédei 1950 / de Bruijn — memory only), and de Bruijn's year — 1953 (Indag. 15) from
 memory vs 1955 (Indag. 17, 370–377) as printed in both Coven–Meyerowitz and Lagarias–Szabó. **Cite as the sources print it
 until MathSciNet is checked.** **Krasner–Ranulac, C. R. 204 (1937) 397–399** is the citation for *digit (mixed-radix)
 factorisations of `\{0..n−1\}`*, **not** for the Hajós property ("240" in one secondary source is a typo).
 *(3)* Tile `⟺` spectral in `ℤ/p^n`: **Fan–Fan–Shi, "Compact open spectral sets in `ℚ_p`", JFA 2016, Thm 1.3**:
 spectral `⟺` tile `⟺` **`p`-homogeneous**. Łaba (J. LMS 2002, Thm 1.5 / Cor 1.6) gives tile `⟹` spectral and only a
 *conditional* converse — do not cite Łaba for the equivalence.
 **Transfer:** `[D]` "`p`-homogeneous tree" is the clean published name for "each rung is claimed wholly or not at all", and is
 worth adopting as vocabulary. It does **not** lift NS1003 (d)'s verdict: that theory is about `0/1` masks that tile; ours are
 `j`-subset-sum masks of pair-free sections, which do not. Still unstudied in the literature as far as swept.

**I18.4 (d) Twindragon `[S]`, low value.** *fold: → `PRIZE_PROOF_ROUND586` :122 (negative: CNS at `n = 4` only; above `ℤ[i]`
digit *trees*, not strings). place: none.* Number verified: Gilbert, Canad. Math. Bull. 29 (1986) 495–500, base `−n+i`,
`\dim = 2\logλ_n/\log(n^2+1)`; `n = 1`: `λ^3 = λ^2+2`, `λ = 1.69562…`, **`\dim = 1.52363`**. Correction: the number system is
base **`−1+i`** (Khmelnik 1964, Penney 1965; Kátai–Szabó 1975 from memory), **not `1+i`**, which is not canonical (`−1` has
no expansion). No bearing on any open statement; R586 already closed the door.

**I18.5 (e) Frobenius `=` fold: banked here, and not in the vanishing-sum literature as a tool `[S]`.**
*fold: → NS1003 §54 `[P]+[T]` (exact squaring identity, Lucas digit count, `p_{2l} = p_l^2`); orthocentre §47 (Frobenius),
:1072 (Kummer–Legendre); corpus `K.coding.the_descent_lemma_was_trivial`; Games–Chan: `INSPIRE_five_fields_20260813.md` :28–37
(**Lemma GC**), with `CENSUS_lc_residual`, `PROOFCHAIN_elementary`; plateau: I16.1. place: none.*
Lam–Leung (J. Algebra 224, 2000; arXiv opened) is multi-prime content — lengths of vanishing sums are `ℕ`-combinations of the
primes dividing `m`; at prime-power order the structure is the trivial `Φ_{p^m}(x) = Φ_p(x^{p^{m−1}})` (I8's
Rédei–de Bruijn–Schoenberg), and **no use of the mod-`p` Frobenius as a tool was found there** (not an exhaustive negative).
The congruence lives in a different literature: **repeated-root cyclic codes** (Castagnoli–Massey–Schoeller–von Seemann, IEEE
IT 37 (1991) 337–342) and the **Günther–Blahut theorem** (linear complexity `=` weight of the Hasse-derivative GDFT;
Massey–Serconek, CRYPTO '96) — that is the correct name for `x^{2^n}−1 = (x−1)^{2^n}`. Games–Chan (IEEE IT 29 (1983)
144–146; pages from memory) is exactly the halving `L=R ? L : (+2^{n−1}, L⊕R)`. Its structure theory — Stamp–Martin 1993,
Kurosawa et al. 2000 (`k_{\min} = 2^{W_H(2^n−L)}`), Lauder–Paterson 2003 (critical points) — is about **Hamming perturbations
in `k`**, *not* shifted windows or gaps of vanishing coefficients. **So it says nothing about I16's plateau off the anchor**
(§249 item 7), and it is `𝔽_2`-only: it sees the mod-`2` shadow of `Λ_T`, which §54 already owns exactly. k-error linear
complexity is absent from the corpus and, on this reading, rightly so.

**I18.6 Verdict `[D]`.** Of (a)–(e): (a), (c), (e) are banked, (b) is banked with one stale sentence, (d) is a banked negative.
New this round: three citation corrections (Lemma 1.3 not T1/T2; Fan–Fan–Shi not Łaba; Krasner–Ranulac is digits not Hajós),
one base correction (`−1+i`), one open bibliographic doubt (de Bruijn 1953/1955), one stale corpus line, and one piece of
vocabulary (`p`-homogeneous). **No tool transfers.** The common reason: each of these literatures is either domain-agnostic
(BCIKS on circle codes), ergodic (logistic), about `0/1` tiles (tiling/Fuglede), or `𝔽_2`-only (Games–Chan) — and the open
inputs ((Inv) over `ℚ`, (WE), the shifted window) are none of those.

## I19. Scout duty on G27 (Theorem O `↔` (Inv)), and Poonen–Rubinstein read at source (round 14b)

*Own reading, no sub-agents. Opened: G27 whole; the note :70–90, :866–867, :1930–1936, :2577, :4108, :4534–4535; NS1001
§20(e); O026 §170–§171 headers; Poonen–Rubinstein arXiv math/9508209 (PDF, text-extracted: introduction, §2, §4 opening,
Theorem 4, Lemma 6, §6, the `a_k` formulas). **Not opened (unverified):** the note §2's no-fourth-chord proof beyond :70–77,
§228–§232, §241, NS1003 §32/§47/§48/§49 beyond their headers, O026 §170's body, the 675 files of the
`PRIZE_PROOF_ROUND*`/`SESSION_SYNTHESIS_*`/`SYSTEMATIZATION_*` class beyond grep hits. **The prize is not proved.***

**I19.0 Insight `[D]`.**
 (i) G27's link is **new as a statement and old as ingredients**: the note already says Theorem O *is* an involution
 statement, in three places, and nobody carried it across to (Inv). The miss was one of vocabulary ("record ratio" vs "chord").
 (ii) **Poonen–Rubinstein does not prove (Inv′).** Their classification is of *interior* points only, by construction. The
 exterior half rests on Theorem O alone — so the note's §2 is load-bearing there with no literature behind it.
 (iii) But their interior count **checks Theorem O's census exactly**: `a_3(n) = ¼·(\text{altitude}) + ½·(\text{mirror})` as
 polynomials in `n`. That is the best available external audit of the census, and it passes.
 (iv) The corpus had already used the *same fact* once: NS1001 §20(e) is "chords through `r`", closed by multiplicity `≤ 3`.
 G27 is the second time the programme needs it; the first time it cited the literature and the second time it forgot.

**I19.1 Novelty inside the corpus — fold test twice `[S]` (corpus).**
*Through the fold:* → the note §3 :86–89, banked `[P]`: "Through any other point: **the involution `x ↦ x'` has at most three
polygon pairs**, and when it has three that are not mirror-forced it is `x_i ↦ −e_3/x_i^2` — *square, invert, half-turn*:
the fold composed with a reflection and the antipode." That **is** (Inv′) over `ℚ`, in the note's own words, with its fold
form. Also :2577 (§162, `[M]`): "**Theorem O (three chords through a point, the involution with centre `P`) is the involutive
slice**" of Möbius rigidity (a non-symmetry Möbius map sends `≤ 6` vertices to vertices) — the same name, "Möbius rigidity",
that O026 §170 carries, with **no cross-reference** either way (grep: no "§170"/"record ratio"/"(Inv)" in §162).
*At the archimedean place:* → the note :866–867 (chords through interior `P` `=` elliptic pencil, involution `=` half-turn
about `P`; exterior `P` `=` ultraparallel pencil, reflection in the polar) — the Frégier involution in hyperbolic dress.
NS1003 §32/§47/§48/§49 (headers only): energies and sine products, nothing on concurrency. "Frégier": zero hits repo-wide
before G27.
*The link itself:* lines joining "involution" to "chord/concur/altitude/orthocentre/Theorem O": `0` in lanes A, C, I, R, S,
NS1001–1005, O026, PRIZE_GRAPH; never-indexed class: 96 of 675 files mention involutions, none joins them to chord
concurrency (ROUND292/296 have `σ_B`, incidences and a "conic-chord", a different object — headers only, unverified).
**The note §236 step 7 (:4108) and §251 (:4534–4535) state (Inv) without reference to §0–§3.**
> **Verdict: G27's claim "nobody had linked Theorem O to (Inv)" stands. The record-plane `=` Euclidean-plane identification
> is not banked. But attribute the *content* of (Inv′)`⟨0⟩` to the note §3 :88, not to G27** — G27's contribution is the
> identification (item 1, circle lemma) and the consequence (the `[X]` on "`K_{\rm inv} = O(1)`"), which I did not audit.
One caution for R `[D]`: O026 §170's record point `(a_0:a_1:a_2)` lives over `𝔽_r`, where there is no real structure; G27's
circle lemma is `⟨0⟩` only, and `⟨r⟩` needs the transfer, as G27 says. I did not check the transfer.

**I19.2 Poonen–Rubinstein at source `[S]`.** SIAM J. Discrete Math. 11 (1998) 135–156, arXiv math/9508209.
 (a) *Cited in the corpus?* Yes, often, and correctly since `LITREVIEW_20260908` fixed the attribution. In Theorem O's own
 sections: :77 ("multiplicity `> 3` needs `6 ∣ n`; **quoted from memory**"), :1934, :4568 ("quoted from memory and not
 used"). NS1001 §20(e) :657–660 quotes the multiplicity statement `[P as cited]`; NS1002 §21/§24 then removed the dependence.
 **Not cited in G18, G26, §241, §251 — where it was needed.**
 (b) *Exact statement* (introduction, verbatim in substance): for `n > 4` the maximum number of diagonals meeting at a point
 other than the centre is `2` (`n` odd), **`3` (`n` even, `6 ∤ n`)**, `5` (`6 ∣ n`, `30 ∤ n`), `7` (`30 ∣ n`); exceptions
 `n = 6` (`2`), `n = 12` (`4`). Proved as `a_k(n) ≡ 0` for `k ≥ 8` and the `δ_m` structure of `a_4 … a_7`, each of which
 carries a factor `δ_6` or `δ_{30}`. The corpus's memory quotations are **correct**. So at `n = 2^m`: multiplicity `≤ 3`.
 (c) **Interior only — confirmed, and it is structural.** Their criterion is `\sin(u/2)\sin(v/2)\sin(w/2) =
 \sin(x/2)\sin(y/2)\sin(z/2)` for six points **in cyclic order** with chords `AD, BE, CF` (interleaved endpoints `=`
 interior crossing), reduced to eq. (2) with `U+…+Z = 1`, and Theorem 4 classifies the **positive** rational solutions —
 "throw away solutions in which some of these are nonpositive". Lemma 6 and every `a_k` say "interior point". The
 *underlying* tool — Theorem 3, minimal vanishing sums of weight `≤ 12` — is sign-free and would serve the exterior case,
 but they do not run it. **So PR covers neither exterior points nor points at infinity; (Inv′) off the disc rests on the
 note's §2 alone.** At `n = 2^m` this costs nothing in principle: only relations of type `6R_2` (antipodal pairs) exist,
 which is the note's ingredient (i), and the exterior case is the same matching with other signs — but it is *our* proof,
 not a citation. Unopened lead: arXiv 2509.25234 ("clique-arrangements", lines through all vertex pairs) may count exterior
 points — **unverified**.
 (d) **The count, and the check `[P]` (arithmetic).** At `4 ∣ n`, `6 ∤ n` only `δ_2, δ_4` survive:
 `a_3(n) = n\big[(5n^2−48n+76)/48 + 3/4\big] = n(5n^2−48n+112)/48 = n(n−4)(5n−28)/48`. Values: **`8, 208, 2464`** at
 `n = 8, 16, 32`. Theorem O's whole-plane census `n(n−4)(n−8)/6 + n(n−4)^2/8`: **`0+16`, `256+288`, `3584+3136`**.
 G27's numbers are the census in another normalisation: **`× 48/n`** (labelled solutions of `D = 0` under `B_3`, order `48`,
 modulo rotation): `256·3 = 768`, `288·3 = 864`; `3584·\tfrac32 = 5376`, `3136·\tfrac32 = 4704`. ✓ all four.
 Interior vs whole plane: the orthocentre is interior iff the triangle is acute. Acute triangles in the `n`-gon:
 `n(n−2)(n−4)/24`; acute isosceles: `n(n/4−1)`; so acute scalene `= n(n−4)(n−8)/24` — **exactly a quarter** of the
 altitude census. Then
 > **`a_3(n) − n(n−4)(n−8)/24 = n(n−4)^2/16` — exactly half the mirror census; i.e. `a_3 = ¼\,\mathrm{Alt} + ½\,\mathrm{Mir}`
 > identically in `n`.**
 `[D]` The half is what one expects (of the two ways to pair `\{p,q,\bar p,\bar q\}` across an axis, one crosses inside and
 one outside); I have not proved it and offer the identity as a **consistency check, not a derivation**. It is nonetheless
 an audit of Theorem O's census against an independent, published, computer-verified count, at every `n = 2^m` at once.

**I19.3 Finite-field analogue `[S]`.** Search-level negative: nothing found on three "chords" of `μ_n ⊂ 𝔽_q` being
concurrent, nor on a Poonen–Rubinstein-type count in positive characteristic. Perishable. The nearest corpus object is the
transfer itself (G19 + the gate), and I12/I13's Dvornicich–Zannier discussion of vanishing sums mod `𝔭`.

**I19.4 Recommendations `[D]`.** (1) Replace the three "quoted from memory" tags on Poonen–Rubinstein in the note (:77,
:1934, :4568) by `[S]`, source opened, with the scope caveat **"interior points only"** — :1934's phrase "here including the
exterior" is accurate and should stay. (2) (Inv′)`⟨0⟩` should cite the note §3 :88 for the statement and G27 item 1 for the
identification. (3) Whoever re-reads the note §2 for Lane C's `⟨r⟩` question should also confirm that it handles exterior
`P` and tangents explicitly, since no literature backs that half. (4) Cross-reference §162 :2577 `↔` O026 §170 — the two
"Möbius rigidity" items are one object at two generalities.
