# Lane I — information / coding theory (started 2026-09-20 by the orchestrating session; to be taken over)

*Same rules as the other lanes (`notes/lanes/README.md`): symbolic only, no experiments, no enumeration of families, corpus
first, tags `[P] [T] [M] [C] [D] [X]` and field tags `⟨any⟩ ⟨0⟩ ⟨r⟩` on every statement, nothing deleted, no model identifier in
any file, the taking-over agent writes only to this file and never commits. **The prize is not proved.***

## State of the lane (keep current; last update: start of the lane)

- **Purpose.** Re-state the whole problem in the language of classical coding theory, so that (a) every proved link gets a
  standard name, a standard proof and a literature; (b) the open links become questions that coding theorists recognise;
  (c) tools that the corpus has never used are identified and tried. Source: orthocentre note §211–§213 (and §212).
- **Proved so far (in the note, re-stated in I1–I3 below):** the dictionary I1; the two interleaved-decoding theorems and the
  sharp list-size bound by burst rank (§211); three ranks `ρ_L, μ, k`, `μ + k ≤ p` (§212); rung `=` Singleton defect, monomial
  lines `=` twisted RS codes, ideal pencils `=` pencils of deep holes, product code with Fourier-twisted metric (§213);
  new here: I3.1 (bases live on a punctured-and-shortened code), I3.2 (collisions `=` a line meeting codimension-2 secant flats),
  I3.3 (exact character formula for the census of an ideal pencil).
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

1. **A literature pass** (needs the user's go-ahead for network access): verify I6; extract exact statements on (i) list sizes
   of low-rank bursts in interleaved RS codes, (ii) MDS / near-MDS criteria of twisted RS codes on subgroups, (iii) deep holes
   of RS codes on subgroups and MDS extensions, (iv) Segre-type stability for arcs. Report what is *usable*, with theorem numbers.
2. **Step B on short codes** (I3.1): for the interleaved `RS[p, p−e−1]` in the point metric, bound the number of bases per
   pencil — the constant of Step B is the one place where `a^* = 8193` could fail (note §208.5).
3. **The twisted metric** (§213.4): formulate and prove the rank-one property of light words of `F^M ⊗ RS[n',k']` when the
   weight is taken after the clique Fourier transform; identify exactly what the carry lets through (twisted sets).
4. **The information-theoretic law** (§213.5): make the constants explicit for general rate `ρ` and general `(n, ε|F|)`;
   say for which parameter ranges the staircase puts `a^*` at `M+1` and for which at `2M`.
5. Keep I1 current as the other lanes report; every new theorem of the programme should get its row.

## I6. Literature quoted from memory — to be verified before any citation

Metzner–Kapturowski (1990, decoding interleaved codes with full-rank bursts up to `d−2`); Haslach–Vinck; Roth–Vontobel
(2014, `2t ≤ d + μ − 2`); Schmidt–Sidorenko–Bossert (2009, collaborative decoding of interleaved RS, failure probability);
Beelen–Puchinger–Rosenkilde (twisted Reed–Solomon codes, 2017/2022); Roth–Lempel (1989, non-RS MDS codes); Cheng–Murray,
Li–Wan, Wu–Hong, Zhuang–Cheng–Li, Kaipa (deep holes of RS codes; the Li–Wan sieve); Seroussi–Roth (1986, MDS extensions of
GRS codes); Segre (arcs); de Boer, Faldum–Willems, Dodunekov–Landjev (almost-MDS and near-MDS codes); the list-decoding
capacity theorem and the recent results on random-point RS codes (Brakensiek–Gopi–Makam; Guo–Zhang; Alrabiah–Guruswami–Li).
