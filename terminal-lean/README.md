# TerminalLean — the Proximity Prize's terminal proof chain

Self-contained Lean 4 + mathlib formalization of the **prize definitions**
([ABF26], *Open Problems in List Decoding and Correlated Agreement*, ePrint
2026/680) in the grid-native form of the campaign's terminal architecture
(rounds R331/R332 of the parent repo), together with the five terminal
obligations **T1–T5** whose resolution decides both grand challenges for the
campaign's instance.

`STATUS.md` maps every item of the repo root's `CHAIN.md` to its Lean, and is
the place to look for what is and is not machine-checked.

This directory is deliberately independent of the parent repo's historical
`Proxigap` library (60+ modules): it has its own lakefile, toolchain and
manifest, and can be built (or copied out) on its own.  The `Proxigap`
library's definitions were audited faithful against the PDF
(`lean_definitions_audit.md`); this library's definitions were written
directly from the PDF loci re-verified in round R332 and are intentionally
minimal.

## Design

* **Grid-native.** Distances are multiples of `1/n` ([ABF26] Remark 4.2), so
  `ε_mca` and `|Λ|` are step functions of `δ` and the literal "largest `δ*`"
  is unsatisfiable (R332 §4).  All primitives therefore take an integer
  agreement threshold `s`; the paper's `δ` enters only through
  `gridThreshold δ = ⌈(1-δ)·n⌉₊`.
* **Counting, not probability.** `ε_mca(C,δ) ≤ ε*` is stated as
  `2^128 · (#bad γ) ≤ p` — exact integer arithmetic, no rationals on the
  critical path.
* **Linear-algebraic base.** Codes are submodules; the terminal chain's base
  lemma is proved here: `badGamma_unique` (331-A1) — *each witness set names
  at most one bad `γ`*, because two members of a line agreeing on the same
  set force the pair into the correlated (rank-0) stratum, which
  Definition 4.3's mutual clause deletes.

## Modules

| module | content | status |
|---|---|---|
| `Basic` | Δ-distances, agreement predicates, window-matrix strata, **331-A1 proved**, the grid dictionary proved (`relDist_le_iff`, `gridThreshold_le_iff`) | no sorries |
| `List` | `Λ` at threshold `s`, interleaving, antitonicity, diagonal embedding (proved) | no sorries |
| `MCA` | Definition 4.3 (both the literal fractional form and the grid form, equal by theorem), bad-γ counts, **count form of 331-A1 proved** (`mcaBadCount_le_ncard_witness`), antitonicity, mutual-deletes-rank-0 | no sorries |
| `Filtration` | **the pg/ca/mca hierarchy** ([ABF26] §1) as questions about the window-matrix strata: the close set of a line (`certifiedSet`), the proximity-gap **dichotomy** proved (`certifiedSet_dichotomy`: all of `F` or exactly the Definition-4.3 bad set), and the **pigeonhole collapse** proved (`certifiedSet_eq_univ_iff`: `C(n,s) < \|F\|` ⟹ "all close" ⟺ "common correlated witness", i.e. `ε_pg = ε_ca` with no loss, via 331-A1) | no sorries |
| `RS` | `RS v k` as a submodule, membership iff (proved), smooth domains | no sorries |
| `Instance` | `PrizeField` (255-bit `p ≡ 1 mod 256`), `μ₂₅₆`, the prize code, the integer allowance; **`MuCard` and `MuSmooth` proved** (`muCard`, `muSmooth`, via a primitive 256th root from cyclicity of `(F_p)ˣ`), `card_domain : |ι| = 256` | no sorries |
| `Obligations` | **T1–T5**, resolutions on the grid, branch rule, grid-covering corollaries, `gridThreshold_attack`/`_answer` (the thresholds *are* the paper's radii — proved); **the collapse at the prize** (`certified_collapse`, every threshold — `C(256,128) < 2^254 < p` kernel-checked by `decide` on the descending factorial) | no sorries |
| `Pencil` | **T2's engine, proved**: the deep hole (`not_agreesOn_inv_sub`), the quotient transfer (`quotient_transfer`: every list element hands the pencil the bad challenge `-q(z)`), and the count corollary | no sorries |
| `R125` | **O1 proved** (`r125FamilyCount`): the word `X^{255}+X^{128}` has `≥ 2^{136}` list elements at agreement 129 (product fibre of 127-sets with product 1); **T1 proved** (`t1`) | no sorries |
| `Chain/PartA` | CHAIN Part A's remaining items: **A2** capacity is an integer (`exists_capacity_threshold`), **A4** existence (`mcaBadCount_full_le_one`), **A15** the pigeonhole is vacuous, **A16** overlap counting is vacuous *at every rate* (parametric) | no sorries |
| `Chain/Esymm` | **the digit calculus**, in any commutative ring: `coeff_gen`, Pascal, **B25** the balance identity (as the derivative of a product), **B33** the move expansion, its blocks **B34**, and **B35**'s universal kernel element | no sorries |
| `Chain/Locator` | **A9**, the locator dictionary — `R_S(f)` = the top `a` coefficients of `V_T·f̂ mod Z_𝒟`, for RS on any domain in any field | no sorries |
| `Chain/Digital` | **B10** the digital theorem (via a ring hom to `𝔽₂`, no valuations), **B15** the antipodal stratum (odd `e_j` vanish, by symmetry), **B16** the enumerator's two hats | no sorries |
| `Chain/BinomialLine` | **B6**, the binomial-line formula in error-support form, with the rung-1 and rung-2 readings and **C14** (MCA at rung `a` = the list problem at rung `a−1`) | no sorries |
| `Chain/Census` | **the compositions**: A9 → B6 → B15 — every cell-closed configuration is a witness at every odd `j`, certifying `(−1)^j e_{j+1}(T)`; and **B6 ∘ B62** (`binomial_line_graded`) — for a *graded* support `P ⊎ U`, `S` is a witness iff `⟨ν(U), w(P)⟩ = 0`, and then the bad challenge is `−(w_{i+1}(P) + ⟨η(U)_{≥2}, w(P)⟩)`: the paper's frontier statement over the code's own field | no sorries |
| `Chain/Ceilings` | **C9**'s four ceilings and **C10**'s octave at the prize calibration, as exact integer inequalities — three hold, the cleanness row **fails** by 129 bits | no sorries |
| `Chain/Polyphase` | **the carry word's two halves**: the polyphase split, the **Pell identity** `A(y)² − y·B(y)² = ∏_u(1 − α_u²y)` (`CHAIN_PAPER` 49a/49c), the transfer matrix and its determinant **B61** (`det M_U = V_{Ū}`), parity separation **B62**, and **48b″** — pair-freeness makes the halves relatively prime, hence never proportional at `\|U\| ≥ 2`, sharply (a full cell is the counterexample); and **B81 root-by-root** — `2α_u·B(α_u²) = ±∏_{u'}(α_u+α_{u'})`, so pair-freeness makes *both* halves nonzero at every folded point | no sorries |
| `Chain/Gate` | **THE_PROOF §8**: the **row law** (alive readouts at mass `m` come in runs of length exactly `2^{v₂(m)}`) and the **window law** (a rung-`a` window is fully alive iff `2^{⌈log₂a⌉} ∣ m`) — the gate of the staircase, from the Lucas criterion plus the two bits of `m−1`; also the **sign law** (even mass ⟹ live eliminations have odd index) and the **corner-carry law** (a corner is carry-free iff the rung is a power of two) | no sorries |
| `Chain/Slack` | **THE_PROOF §6–§7's bookkeeping**: the slack law `σ′ = σ/2 − u` (division-free), the pinned branch (`u ≤ a` ⟹ the rung does not grow; halves at `u = 0`), the free branch's rate-two payment shown equal to the carry term, and **termination** — the slack is non-positive after `⌈log₂σ₀⌉` folds, which is what makes §7 a dichotomy | no sorries |
| `Chain/Bridge` | **THE_PROOF §2¾ — "the census *is* the error", for every line**: the trichotomy at a set (pair agrees / exactly one challenge / none), and the **equality** `Bad(L) = cert '' {witness sets}` with its counting form.  No smoothness, no domain, no prime — `C` is any submodule | no sorries |
| `Chain/Scope` | **THE_PROOF §1's scope claim, checked against `Real.sqrt` itself**: at the menu's length the answer radius `1 − ρ − a^*/n` **exceeds the Johnson bound** `1 − √ρ` at `ρ = ½, ¼, ⅛` — so the safety half strengthens the classical guarantee, and the attack band is a sliver of relative width `a^*/n < 4·10^{−3}` | no sorries |
| `Chain/Corner` | **THE_PROOF §7**: at the corner `m = a` the gap flattens the locator to `X^a + c`, so `T` is a `μ_a`-**coset**; and a gap longer than the mass is **impossible** (overshoot ⟹ empty) | no sorries |
| `Chain/Transfer` | **THE_PROOF §5**, in its own two lines: a coprime pair admits no bounded row dependency, so every truncation of the band stack has full row rank and **the fold preserves the gap** | no sorries |
| `Chain/Moments` | **the certificate is a second moment** (`CHAIN_PAPER` 47b–47d): on the family the weights `w_c = e_{j−1}(T∖c)` have vanishing first moment (B25) and `(j+1)e_{j+1}(T) = −Σ_c α_c²w_c` — the second row is the **fold** of the first; plus the ladder at **every** `r` (`deletionSum_eq`: peeling `r` weighted points multiplies `e_{i+r}` by the falling factorial — CHAIN's `C(j,r)e_j = Σ_{|S|=r}α^S e_{j−r}(T∖S)`, division-free), and **47d's antipodal annihilation** — the certificate's `r = 2` weight is the pairwise sum `α_c + α_{c'}`, which vanishes exactly on antipodal pairs, so *the cells contribute zero* | no sorries |
| `Chain/ClosedForm` | **B9**, the signless closed form `e_j(T) = Σ_ν C(m−ν, j−ν)h_ν` in the displacements `φ_c = α_c − 1` (`CHAIN_PAPER` 22), with the `ν = 0` term isolated — so B10's congruence `e_j ≡ C(m,j)` is its **leading term**, with the corrections named; the digital congruence is re-derived from it as a cross-check | no sorries |
| `Chain/Lucas` | **which pencils die**: `C(m,j)` odd ⟺ bits(`j`) ⊆ bits(`m`) (Lucas at `p = 2`), hence at the answer point `m = 2^r − 2` odd ⟺ `j` **even** — so composed with B10, **every even pencil is empty** (`even_family_empty`).  Closes the gap `Chain/Digital`'s docstring names, and derives the odd-index restriction the rest of Part B assumes | no sorries |
| `Chain/Stratum` | **the carry convolution** `e_j(T) = Σ_r w_r(P)·e_{j−2r}(U)` (`CHAIN_PAPER` 49, **B62**) for *any* carry word, in any commutative ring; the **band**; and item **68**'s two forms literally — the family condition `⟨ν(U), w(P)⟩` and `cert = w_{(j+1)/2}(P) + ⟨η(U)_{≥2}, w(P)⟩` — with the crystal (`t = 0`) as the degenerate case.  Cross-checked: it reproduces `Chain/WidthOne` independently | no sorries |
| `Chain/SquareStratum` | the **pairwise-sum determinant** `e₁e₂ − e₃ = ∏(u+u')` (**48b″**, B81) and, at the first odd rung's **square stratum**, item **48b‴**'s total collapse: on the condition, `cert = −w_i(P)·∏(u+u')` — one level-down coefficient times a sibling constant, so for a pair-free sibling `cert = 0 ⟺ w_i(P) = 0` | no sorries |
| `Chain/WidthOne` | **B63** the width-1 renormalization, the certificate half: `e_{2i+2}(T) = (−1)^{i+1}e_{i+1}(P̄) + α_{u₁}α_{u₂}(−1)^i e_i(P̄)` exactly, so **on the family the unpaired pair drops out** and `cert` is the level-down certificate — with the fibre statement (`cert_eq_of_family`: same paired part ⟹ same certificate), the chain's abundance mechanism *proved* rather than measured | no sorries |
| `Chain/Symmetry` | **grain** **B7** (`e_j(ζT) = ζ^j e_j(T)`, and the certificate's coset structure), **reciprocity** **B8** (`e_m(T)e_j(T^{−1}) = e_{m−j}(T)`, whence `\|ℱ_j\| = \|ℱ_{m−j}\|`), and **rigidity of solutions** (`CHAIN_PAPER` 53): `e_{i+1}` is affine in one point's value, so a movable point forces two consecutive lower vanishings | no sorries |

Open statements are stated as named `Prop`s (never `sorry`), so the library
builds clean and the proof frontier is explicit:

```
LEAVES (the complete ledger — discharging these resolves the instance,
by the machine-checked `resolved_of_obligations`):
O1  R125FamilyCount: ≥ 2^136 codewords @ 129     PROVED (`r125FamilyCount`) — closes T1
O2  Separation: ≥ 2^136 distinct bad values      paper: O1 + Claim B.1 — the T2 workpackage
T3  list safety  @ agreement 130 (δ = 126/256)   OPEN — the S2 program
T4  MCA  safety  @ agreement 130                 OPEN — per-pencil rank-1 bound
T5  m-interleaved safety @ 130, constant m       OPEN — m-row rank-0 bound
PROVED COMPOSITIONS: O1 (`r125FamilyCount`), O1 → T1 (`t1` / `T1_of_R125FamilyCount`), O2 → T2
(`T2_of_Separation`, through `Pencil`), T1 → m-attacks, and
`resolved_of_obligations` / `exists_resolved_of_obligations`: the five
leaves resolve both grand challenges and every interleaved instance at
δ* = 126/256; the branch arm keeps its own constructor.
MuCard : |μ₂₅₆| = 256                            PROVED (muCard)
MuSmooth : μ₂₅₆ is smooth (Def 2.12)             PROVED (muSmooth)
PrizeFieldInhabited : an admissible prime exists  open (mathlib has lucas_primality; needs a
                                                  ~255-step modular-square ladder for a 255-bit p)
```

If T3–T5 land, both grand challenges resolve at `δ* = 126/256` for this
instance; the branch rule (`McaResolvedAt125`) keeps the other arm honest.

See `REVIEW.md` for the definition-by-definition faithfulness review.

## How to read the Lean (for readers new to Lean)

Every module's header comment explains its mathematics in prose, every
definition and theorem carries a mathematical docstring (`/-- … -/`), and
every proof is narrated line by line with `--` comments — the files are
meant to read like a paper with the formal text inlined.  The recurring
syntax:

| Lean | read as |
|---|---|
| `def X … : Prop := …` | "let X be the *statement* that …" — named, **not asserted** |
| `theorem X … : G := by …` | "Proposition G.  Proof. …" — checked by the kernel |
| `variable {ι : Type*} [Fintype ι]` | "throughout, ι is a finite index set (the positions)" |
| `f : ι → F` | a word: one field element per position |
| `Finset ι`, `S.card` | a finite set of positions; its size |
| `Set X`, `s.ncard` | a collection; its size as a natural number |
| `∃ c ∈ C, ∀ i ∈ S, f i = c i` | "some codeword agrees with `f` at every position of `S`" |
| `Submodule F (ι → F)` | a linear code: a subspace of the word space |
| `f₁ + γ • f₂` | the line through `f₁` with direction `f₂` (`•` = scalar action) |
| `⌈x⌉₊`, `(x : ℚ)` | ceiling as a natural number; a number viewed as a rational |
| `⟨a, b, c⟩` | packaging facts/objects ("take …, note …, check …") |
| `omit […] in` | bookkeeping: the next theorem skips some standing assumptions |
| `noncomputable` | defined by counting, not by an algorithm — no bearing on truth |
| `sorry` | an admitted gap — **this library contains none** |

Tactic glossary (the vocabulary of the proof scripts): `intro` = assume;
`obtain`/`rintro` = unpack; `refine`/`exact` = supply the proof;
`constructor` = split the goal; `ext` = compare collections element by
element; `rw`/`simp only` = rewrite by known equations; `by_contra` =
argue by contradiction; `omega`/`linarith` = integer/linear arithmetic;
`linear_combination e` = "the goal is exactly the stated combination of
the given equations"; `classical` = permit choice.


## Building

```
cd terminal-lean
lake build          # toolchain: leanprover/lean4:v4.32.0, mathlib v4.32.0
```

The manifest pins the same mathlib revision as the parent repo, so a
pre-populated `~/.cache/mathlib` (or a hardlink of the parent's
`.lake/packages`) makes the first build cheap.  Imports are targeted, not
`import Mathlib` — the monolith OOMs 16 GB machines.

**The prize is not proved.**
