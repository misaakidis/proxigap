# HANDOFF — 2026-09-20, second half (orthocentre note §183–§204 and the proof chain)

**→ Superseded for everything after §204 by `notes/HANDOFF_20260920_LANES.md` (start there): §205–§215, the lanes, the running (★′) count.**

*Supersedes §9 of `notes/HANDOFF_20260920.md` (whose §0–§8 still index §154–§182). Everything is committed locally
(last commit `f557d06f` + this file); **nothing is pushed**. Tags as in `AGENTS.md`: `[P]` proved, `[T]` computed exactly
(harness named), `[M]` measured, `[C]` conjecture, `[D]` derived reading, `[X]` retracted — nothing is deleted, a later
statement wins. All of §183–§204 is symbolic: no experiments were run (the one new script only draws a figure).*

**The prize is not proved.** Open: **(★)/(F)**, **Step B**, **(K)**, **(★′)**.

## 0. Read these first, in this order

1. **`notes/THE_PROOF_CHAIN_20260920.md`** with `notes/fig_proof_chain.svg` — the whole argument on three pages:
   parameters, five mechanisms, three theorems, the **Y** (attack branch / safety branch / staircase), what is proved
   of (F), the open list in sharpest form, the figures that disagree and which to use.
2. `notes/THE_ORTHOCENTRE_THEOREM_20260918.md` **§200** (six `[X]` corrections), **§204** (latest theorems), then
   §199 (the fundamental idea), §198 (elementary mechanisms), §193 (general mechanism), §192 (window theorem),
   §190 (inverse half of the free-row construction), §183–§184 (rich pencils and flats).
3. Corpus anchors (check them before claiming novelty — four re-derivations this session were already banked):
   O026 §123–§124 (free-row pencils, rank-one lemma for classes), §126 (pencil descent, (S1-rec)), §136/§143/§150
   (block theorem), §145 ((IB), twisted sets), §157 ((★′)), §162–§164 (five-set pencil `1.35\binom{128}{62}`,
   `π`-pencil), §169–§170; NS1001 §6 (E0), §9 (E2, (B)), §12–§14; `PRIZE_GRAPH.md` O2/O3/O4; note §18 (2-power
   Beukers–Smyth); `notes/ORCH_the_parseval_gate.md`, `notes/ORCH_the_gate_is_minkowski.md`.

## 1. Working rules (the user's, unchanged)

Symbolic only, **no experiments unless asked**; work with geometric intuition; **do not enumerate families or
matchings**; aim at one general, elegant, parametric proof chain — "symmetries and the fold"; check the corpus
(`proxigap-corpus` MCP, `PRIZE_GRAPH.md`, O026, NS1001) before claiming novelty; one note section + one local commit
per round; handoff and memory only at checkpoints; **never push**; every answer says the prize is not proved; no model
identifier inside notes, figures or harnesses (`AGENTS.md:71`).

## 2. Conventions fixed this session (use them)

- **Two periods.** `M_i = 2^{⌈\log_2a⌉}` (parity, windows, islands; `d = M_i − a`) and `M_h = M_i/2` (carriers, holes,
  folded pencil; `s = a − M_h`). Prize rung `a = 8193`: `M_i = 16384`, `M_h = 8192`, `s = 1`, `n' = 128`, `k' = 64`.
- **Census unit** `C_1 = \binom{n'−1}{k'−2} = \binom{127}{62} = 2^{123.13}`; budget `B = 2^{126.857} = 13.28\,C_1`;
  one carrier `≤ 2.03\,C_1`; five-set pencil `2.62\,C_1` *(`[X]`: `2.74\,C_1` with the hole placed and a carrier root in every clique — Lane A, A5.3; chain note §3)*.
- **Field tags** on every statement: `⟨any⟩`, `⟨0⟩` (uses the `ℤ`-basis, Galois, Kronecker or Lucas), `⟨r⟩`.
- Certificates: `(φ_u + γφ_w)(X^jV_T) = 0`, `j < a`, not both words zero there; series form: `S_γΛ_T` silent on
  `[t, N)`; position form: `u + γw` agrees with a codeword on `T^c`.

## 3. What is proved (new this half-session; `[P]` unless marked)

| where | statement |
|---|---|
| §183 | **Theorem R**: a degree-`M` rational function with `k` full polygon fibres has `k ≤ 14(1 − \lvertΓ\rvert/M)`; `k ≥ 14 ⟹ X^M` or dihedral. Closes NS1001 §15(d)/§19(e). **R′**: a rational family of degree `g` has `< 14g^2` split members or is cliques moving monomially. Audit of §18's proposition; level principle |
| §184 | flats: the curve of a flat; **every covering is a fold** (Thm G); all but `13·P(Σ)` split members carry a movable clique (Thm F); gluing lemma; (R′) reduced to primitive flats |
| §190 | directions `c_T`, transversal flats `Σ_c = (Z_ℓ : c^⊥)` of the scroll; rank-one lemma for quadric-dense flats; **rung–period law as a necessity**: `\mathrm{supp}\,c ⊂ [a−M, M−1]`, `a ≤ 2M−1` (construction side is O026 §123) |
| §192 | **window theorem**: `e_i(T) = 0` on `(d, d+a')`, `a' > 2d` `⟹` `d` islands `+` cosets of `μ_M`; dual for holes; two-term line at rungs `2M_i/3 < a ≤ M_i`, no hypothesis on `T` |
| §193 | **general mechanism** (Lang / Ihara–Serre–Tate with `g = 3` alone): enough polygon members ⟹ `ψ_3`-equivariance ⟹ monomial torsion branches ⟹ cosets. **Theorem R⁺**: non-constant horizon `+` **four** polygon fibres ⟹ `B_0(X)(X^M − cλ)`, every degree, every `m` |
| §194 | packing law; an interval tiles only with a sublattice; (R) for monomial free-row flats |
| §198 | word `=` carrier `×` envelope, **holes `=` polygon roots of the carrier**, islands are slack; **parity theorem**: `t` is the bitwise complement of `a−1`, a run of `a−1` vanishing records sits only at the end of a block of `M_i` |
| §199 | rung one is free; an arbitrary line folds to an `M`-interleaved rung-one problem, a singular `M × (n'−k')` pencil; (R) `=` (F) `+` (L) — **read with the corrections of §200** |
| chain note §2–§4 | **bridge lemma** (row-space direction `=` reversed reduced carrier `c/V_Z`; `λ_1(V) = U[J']`); monotonicity of badness in the rung; three-level staircase; **Theorem A**: contracted two-term lines `S_γ = (1+γz^M)Λ_D`, `\lvert D\rvert = s ≤ M−1`: certificates at rung `M+s` are exactly `π^{-1}(Y)∖D` — (F) with equality at every `M < a ≤ 2M−1`, **including `8193`** |
| §201 | a fundamental lemma for the polygon: `Σ_{\lvert S\rvert = k}κ(∏S) = (−1)^{(o+1)k/o}\binom{N'/o}{k/o}`; dictionary with the Fundamental Lemma `[D]` |
| §202 | one fold of an even line in position space: the twist enters only through `q_m(Q,s) = Σ_Q s_yy^{m+1/2}/V_Q'(y)`; a twisted certificate with `\lvert Q\rvert = 2j` is a rung-`(j+1)` bad point of a `j`-dimensional affine space of words; the constraint is a **Walsh form of degree `j−1`** on the sheet group |
| §203 | every structured family is a fixed locus; two orbit lemmas (rotation; Galois ⟹ octave-clique sets); **(Sym)** `[C]`; pure-tensor form of (F): certificates of a carrier line are the split points of `ℂ[X]_{<M}⊗H_γ` |
| §204 | blocks `V_T = ΣX^{Mi}C_i`, `R_y = V_T \bmod (X^M−y)`; full cliques contract. **Theorem C `⟨any⟩`**: at most one missing clique ⟹ no new parameter (valid over `𝔽_r`). **Theorem D `⟨0⟩`**: mirror law gives a second relation; two missing cliques ⟹ periodic unless `\lvertμ_0\rvert = \lvertμ_1\rvert`; on that circle `V_T = G(X^M) + F(X)c(X^M)`, first instance the twisted set |

Dictionaries with `[P]` cores, no new theorems: §185 (lattice ideals, certificate module with three fibres), §186
(**one lattice** `ℤ[E]`), §187 (Frobenius `= ψ_p`; tower of gates `r^{2/h_v} = 249.7, 15.8, 3.98, …`), §188 (the trit;
`t^* = Σ_{i≠13}2^i`), §189 (horizon; record differences along a pencil are horizon differences), §191 (defect `=`
shortest vector mod `(ν_M)`, charge `≡ −a`, elementary defects are units), §195–§196 (sampling, Nyquist, harmonics,
octave energies `ΣE_s/2^{s+1} = t(n−t)/n`), §197 (plan).

## 4. Corrections `[X]` made this half-session (all marked at their sources)

§200: (1) two periods were both called `M`; (2) (F) of §199.5 too strong — the five-set pencil has ≈ ¼ of its census on
twisted sets; (3) (L) of §199.4 omitted the holes; (4) §198.2 miscites §5; (5) "unit" in §198.3 means `π`-adic unit;
(6) the staircase has a second case `a^* = 2M`, and the `258.0` threshold at `a = 4097` (§75) is superseded by O026
§123(c). Also: §185.1 "two lattices" → one lattice (§186); §188 `±1` as prime classes are not `±∞`; §194.3 de Bruijn
digit tilings do not give lines; §201.5 "each layer a plain count on a smaller polygon" is wrong (§202); attribution:
rank-one lemma for classes is O026 §124, the spectrum of the cycle is §152.

## 5. Tried and recorded as failing — do not retry blindly

- A general *moment-window* theorem: for a general line the head of `S_γΛ_T` has length `t`; only termwise conditions
  (two-term lines, Theorem A) escape (chain note §4).
- A Padé window theorem (islands and holes together): the Padé pair need not be integral; cross-cancellation
  `ξ_+ = ωξ_-` under the `3`-twist (chain note §4, Theorem B `[D]`).
- Naive symmetrisation: the even part keeps only `S = −S`; isotypic projections of locators are not split (§203.4).
- Counting by Bezout / Aliev–Smyth in dimension `62(a−1)−1`; first-moment arguments for (K) (dependence of conditions
  *is* the problem, §187.4); earlier lists in `HANDOFF_20260920.md` §5 and `HANDOFF_20260919_EVENING.md` §3 stand.

## 6. Open statements, sharpest forms

1. **(★)/(F)** `⟨0⟩`: bad `γ` with no certificate of the form (cliques of `μ_{M_h}` or of a dihedral quotient) `∖`
   (roots of the error polynomials), bounded twist allowed, number `≤ E_F`, with `K_L·C_1 + E_F ≤ B`. Equivalent
   faces: (D′) rich line `=` one carrier `×` two envelopes (§195.6); (Sym) (§203.4); pure tensors in
   `ℂ[X]_{<M}⊗H_γ` (§203.4); O026 (S1-rec) for a non-empty pair-free twist.
2. **Step B** `⟨0⟩`: the folded problem **with holes**, layer 1 `+` layer 2; inside it: *for how many twists `(Q,s)` can
   `q(Q,s) ∈ \mathrm{span}(U_R, W_R)` hold for all `R ⊃ Q`* (§202; five-set pencil: five).
3. **(K)** `⟨r⟩`: no route at the named prime; sub-goal (K-a): any bound `≤ 2^{100}` on certificates of an `𝔽_r`-line
   that do not lift together. Theorem C is the first `⟨any⟩` statement of type (F).
4. **(★′)** `⟨r⟩`: the 84-dimensional lattice statement of O026 §157 — a `≈2^{55}`-node enumeration, **only on request**.

## 7. Suggested next moves (ranked)

1. **Theorem D for general `e`** (§204): two relations on `e` fast parts are known; look for the remaining ones —
   candidates: the ruler applied to the top window of `G(X^M) + F(X)c(X^M)` octave by octave; the fibre structure
   "`F` constant on `T ∩ C_y`" with Theorem R⁺ on the pencil `⟨F, 1⟩` restricted to cliques; count of `γ` on the
   exceptional circles `\lvertμ_0\rvert = \lvertμ_1\rvert`.
2. **Carriers with roots**: redo §204 items 1–3 for multisets `T' + Z` as in Theorem A (mirror law and degree count
   hold for multisets on the circle) — this is what reaches the census-bearing class at `a = 8193`.
3. **From comb lines to general lines**: (D′)/(Sym). The only handle found is the pure-tensor form; any argument must
   produce a *second equation* the way the mirror did in Theorem D.
4. **Step B via §202**: bound the number of free twists; relate to O026 §162–§164 and (β′) of §163.
5. (K-a) — open-ended; start from Theorem C's method (degree counts that ignore the characteristic).

## 8. Files of this half-session

`notes/THE_PROOF_CHAIN_20260920.md`, `notes/fig_proof_chain.svg`, `experiments/ns1006ej_draw_chain.py` (draws the
figure; not an experiment), orthocentre note §183–§204, pointers added in `notes/PRIZE_PROOF_NS1001_20260906.md`
§15(d) and in note §65, §75, §168, §169, §172, §185, §190, §198, §199. Commits `acc20e94` (§183) … `f557d06f` (§204).
Untracked on purpose: `notes/simplex_flag.txt` (the user's paste).
