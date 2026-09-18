# Briefing for a new agent: the open problem, and where the live approaches are

*2026-09-17. An orientation document, not a result. Everything here is transcribed from banked
sections with its citation; nothing is re-proved and nothing new is claimed. Status tags are the
campaign's: `[P]` proved · `[T]` computed exactly · `[M]` measured · `[C]` conjecture · `[X]`
retracted. **The prize is not proved.***

---

## 0. Read this first: ten things that will otherwise cost you a round

1. **`notes/HOW_TO_PROVE_SAFETY_20260914.md` §3.6 ranks three routes. Its ranking is superseded.**
   It calls Route C (Coleman norm-coherence) *"the only route that would prove `(K1)` outright"* and
   *"the only one nobody has tried"*. It **was** tried the next day —
   `notes/ROUTE_C_COLEMAN_TRIED_20260915.md`: *"it is not a new engine. Re-posed correctly it is
   `M.parity_dichotomy` in Iwasawa coordinates, it reproves the sub-octave case and stops exactly at
   the corner."* That note retracts the ranking in its §6. Read the route notes, not just the plan.
2. **The corpus `ask` tool misses banked results.** `notes/CORPUS_ASK_RECALL_20260916.md` documents
   nine in one session. Use `grep -rn` over `*.md` as the primary recall instrument; `ask` is a
   supplement, never a negative result. **An absence in `ask` is not an absence in the corpus.**
   The structured corpus tools (`negative_ledger`, `frontier`, `coverage`) are reliable; the
   semantic one is not.
3. **Nine of one recent session's "findings" were rediscoveries.** Before naming anything new,
   grep for it, and read `THE_BOOLEAN_CHART.md` §16 and `corpus/views/ATLAS.md`. `STATE.md`'s
   do-not-repeat list says this explicitly and names three separate re-derivations.
4. **`t ↦ t+h` is the CENTRAL TWIST `g ↦ −g`, not the Galois involution of `K/ℚ(ζ_h)`.** The Galois
   involution is `ζ ↦ ζ^{h+1}`, which shifts only the **odd** elements of `T` by `h`. So
   `e_j(T+h) = (−1)^je_j(T)` is true, but `e_j(T)^2` does **not** descend to `ℤ[ζ_h]` — the relative
   norm `e_j(T)·τ(e_j(T))` does. `corpus/graph/formulas/safety_chain.json:823` already flags this
   misreading; `notes/THE_REPRESENTATION_DICTIONARY_20260917.md` §1 has `412` witnesses.
5. **Before importing any structure theory, apply the acceptance test.** `(K1)` is **FALSE** at
   every conductor with an odd prime factor — for odd `p ∣ H`, `T = \{i·H/p\}` is fold-injective with
   `e_1(T) = 0` — and **TRUE** on the full pair-free census at `H = 8, 16`. So the two-power
   hypothesis is the entire content of `(K1)`. **Ask of any proposed tool: does it know the
   conductor is a power of two?** If not it cannot close `(K1)`, because it cannot tell `H = 6` from
   `H = 8`. Seven imports have now been tried (slopes, consimilarity, spinors, real structures,
   Jordan type, antilinear maps, `SU(n)`/spin/representation theory) and all seven failed this test.
   See `notes/THE_REPRESENTATION_DICTIONARY_20260917.md` §3 and `notes/WHY_IMPORTS_FAIL_20260917.md`.
6. **`(K1)` + `(K2)` do NOT by themselves prove prize safety — state this wherever `(K1)` is
   discussed.** `notes/UP_LOCUS_REFUTED_20260915.md` §3(c), quoting `THE_OCTAVE_CHAIN` Finding 1 and
   the scope audit: the gap form is derived only for **cyclotomic** lines, and the safety half
   additionally needs S1c, S1e, **S2 (general lines — unowned)**, S3, S4. *"So proving `(K1)` and
   `(K2)` would not, by itself, prove prize safety. That bounds what any success on `(K1)` could
   mean."* The widely repeated "exactly two open inputs" headline overstates the reduction.
7. **The parametric form of `(K1)` is already banked, and it is not cyclotomic.**
   `notes/PRIZE_PROOF_O026_20260902.md:3916-3921` §83(a): *`G` a finite abelian `p`-group, `T ⊆ G`
   with `x ↦ px` injective, `|T| ≥ 3` ⟹ the level-`j` subset-sum count `M_j` has no nontrivial
   period.* `(K1)` is `G = ℤ/2^m`. It is **false** off `p`-groups — `T = \{2,5,7,8,9,16\} ⊂ ℤ/20` is
   pair-free with `e_3 = 0` and contains no coset at all (§83(b)). Do not re-invent this statement;
   `notes/THE_PARAMETRIC_CONDITION_20260917.md` is the writeup, including a guess of mine it refutes.
8. **`(DEPTH2)` is REFUTED — and so is `(K1++)`/`(Θ1)` in its `8 ∤ e_j(T)` form.** The witness is at
   `h = 128` on the antipodal wall fold (`notes/DEPTH2_IS_FALSE_20260917.md`). Several documents still
   present `(DEPTH2)` as the live keystone; they carry `[X]` banners now, but **do not take a
   depth-`3h` bound from any document without checking that banner**. `(K1)` is untouched. The
   replacement brief is **ladder termination** — §106's three-rung ladder closes every case at
   conductors `64` and `128`, and **§106(b)**'s rung-exhaustion is the shape; the missing input is
   **`(T)` transversality** (§106(c) `:2598`), not rank, and not a depth constant.
9. **The wall family's depth is known in closed form, and the trunk law's `[X]` was withdrawn.**
   `notes/THE_TOWER_AND_THE_SATURATING_DESCENT_20260918.md`: on `V_h = [0,h) ∖ \{0,h/2\}` with
   `F_h = \{h/8, 3h/8\} ∪ \{v` odd `: h/2 ≤ v < h\}` and `j = h/2 − 1`,
   **`v = min(h(k−1)/2,\ 13h/4 − 12)`** — exact at `h = 8 … 2048`. The trunk half was already in
   `THE_ONE_OPEN_PROBLEM:78-81` and marked `[X]` refuted on a **greedy lower bound**; that
   retraction is now withdrawn. Consequences: the tower beats every banked climb by `≈ 29 %`, `(D)`
   and the descent loss saturates at `12`. **But the tower is not the global maximum** — `30`
   at `h = 16` (exhaustive) and §106(d)'s `406` at `h = 128` both exceed it.
10. **`[X]` `(D)`, the descent inequality (ledger #33), is REFUTED** —
   `notes/DERIVING_THE_TOWER_LAW_20260918.md`. On the tower above it holds with equality at
   `h = 32, 64` and is violated by `12` at `h = 128` and by exactly `h/4` at `h = 256, 512, 1024`.
   `D4` verified it on `33 668` sections including *"200 sections at `h = 128` … across
   `a = 2,…,6`"* — our witness is `h = 128, a = 6`, and `200` out of `2^{126}` missed it. The
   record is set by **cancellation among the deepest terms** (the ultrametric minimum has even
   multiplicity and cancels), not by domination of any single term, which is why `(D)`'s named
   term does not bound it. The same note **derives** the tower's residual law:
   `v = 2(5h/4 − 6) + h/2 + h/4 = 13h/4 − 12` — twice §84's ground state one conductor down, plus
   `D3`'s unique shallow index, plus an excess of `h/4` that is the one remaining measured input.



---

## 1. The prize

**[ABF26]** = ePrint 2026/680, *Open Problems in List Decoding and Correlated Agreement* (local
`2026-680.pdf`). The **Grand MCA Challenge**: for `𝒞 = RS[𝔽,ℒ,k]` on a **smooth** domain,
`ρ ∈ {1/2,1/4,1/8,1/16}`, `ε* = 2^{−128}`, `k ≤ 2^40`, `|𝔽| < 2^256` —

> determine the largest `δ*` with `ε_mca(𝒞,δ*) ≤ ε*`, **and prove `ε_mca(𝒞,δ) > ε*` for every
> `δ > δ*`.

**Two-sided is the whole difficulty.** An upper bound alone, or an attack alone, does not resolve
it. "Safety" in this repo means the first half (no attack exists below the answer point); "attack"
means the second. The challenge sits exactly in the gap between the Johnson radius and capacity.

`LANDING.md` is the field's picture with every definition and citation; it contains **none** of this
repo's own research and is the right first read.

---

## 2. The chain, and what is actually open

`THE_COMPLETE_CHAIN.md` reduces the whole prize to **two hypotheses**. Everything else is proved.

> **`(E0)` `[P]`** (NS1001 §6): `ε_mca(𝒞, 1−ρ−a/n) = max_ℓ |Cert_a(ℓ)| / |𝔽|`.
> The prize is *one linear functional on one pierced family* — count the image. `δ* = 1 − ρ − a*/n`.

> **`(K1)` — the `\barℚ` keystone. OPEN.** `T ⊂ ℤ/2^m` fold-injective (no two elements antipodal)
> `⟹ e_j(T) ≠ 0` for every `j`.

> **`(K2)` — the modular keystone. OPEN.** For the `h = n/2M` antipodal-pair representatives of
> `μ_{n/M} ⊂ 𝔽_p`, the relation lattice satisfies `#(L ∩ [−2,2]^h) ≤ ε^{−1}`.

> **THEOREM (conditional) `[P]`.** Assume `(K1)` and `(K2)`. Then `δ*` is determined exactly, two-sided,
> for all four rates: `a* = 8193` at `ρ = 1/2, 1/4, 1/8` and `4097` at `1/16`, giving
> `δ* = 0.4921865 / 0.7421865 / 0.8671865 / 0.9335928` — every one far above Johnson and within
> `2^{−7}` of capacity.

**The attack half is unconditional over `\barℚ`** and needs only `(K2)`. **The safety half needs
`(K1)`.** They are different kinds of problem: `(K2)` is a lattice-point count with ~26 bits of
headroom and a partial certificate already proved (`λ₁(L_{[0,83)}) > 14`, dimension 83, 18 899 s,
giving `≥ 2^{126.967} > 2^{126.857}`); `(K1)` is a non-vanishing theorem and is where the
conceptual difficulty lives. **`(K2)` is ordinary work. `(K1)` is not.**

Scoreboard (`PRIZE_GRAPH.md` §4): **O1 closed** (ℤ-safety(3), O026 §§79/86). **O2** (the counting /
safety half) open — this is `(K1)`'s home. **O3** reduced to one named computation of cost `≈ 2^{84}`
nodes — *do not launch it*. **O4** finite per prime. **O5, O6** bookkeeping.

⚠ **Margin discipline.** The margin at `a* = 8193` is **3.8 bits** (O026 §123) — later families cut
it to ~2.35. Earlier "17.5 bits" and "33 bits" figures are `[X]` refuted (priced against the
antipodal ladder, not the census). *No polynomial loss is affordable; the safety proof must be
exact and fibre-free.* See `K.coding.keystone_must_be_exact`.

---

## 3. The one open problem, stated elementarily

> **Start at `notes/THE_STATEMENT_20260918.md`** — one page: the statement in its most fundamental
> form (a `p`-group statement, no cyclotomy), why it is publishable on its own, what it does and does
> not buy for the prize, and the eight shapes a proof **cannot** have. This section remains the
> longer elementary account.
>
> `[X]` One line below is now false. It reads *"Crystalline's `8 ∤ e_j(T)` is the `r = 3` rung"* —
> that rung is **refuted** (`notes/DEPTH2_IS_FALSE_20260917.md`): a pair-free `T` at `h = 128` has
> `e_{63}(T) ≠ 0` and `v = 3h` exactly. The ladder framing `v < r·h ⟺ D ≢ 0 (mod 2^r)` survives; the
> constant `3` does not.


`notes/THE_ONE_OPEN_PROBLEM_20260916.md` is the crispest statement and should be read in full.
Let `h = 2^k`, `ζ = ζ_{2h}`, `π = 1−ζ`, `v(2) = h`. The object is a sum of `2h`-th roots of unity
with multiplicities, `x = Σ_c N_c ζ^c ∈ ℤ[ζ_{2h}]`.

> **The problem: bound `v(x)` from ABOVE.**

The state of it is lopsided, and the lopsidedness *is* the difficulty:

- **`v(x) = ∞` is completely solved.** Lam–Leung at `p=2`: `Σ N_c ζ^c = 0` **iff** `N_c = N_{c+h}`
  for all `c`. The only relations are antipodal.
- **Every finite threshold is open.** There is no combinatorial criterion for `v ≥ m`, for *any* `m`
  — not `m = h` ("is `x` even?"), not `m = 3h` ("is `x` divisible by 8?").

That missing statement — a **quantitative Lam–Leung** — is the one open problem, and via
`v(e_j(T)) < r·h ⟺ D ≢ 0 (mod 2^r)` it is the same problem on **both** sides of the campaign:
`(K1)`/the prize is the `r = ∞` rung; Crystalline's `8 ∤ e_j(T)` is the `r = 3` rung.

### `(K1)` in five equivalent forms
1. `e_j(T) ≠ 0`.
2. **`v(e_j(T)) < ∞`** — a *ceiling* on a 2-adic valuation. *This form says what kind of theorem is needed.*
3. `N_0 > N_h` — diagonal dominance of the subset-sum autocorrelation.
4. `Φ_{2^m} ∤ A_j(x)` — cyclotomic non-divisibility (Coven–Meyerowitz).
5. Every DFT minor of `ℤ/2^m` with fold-injective rows and interval-with-one-gap columns is nonzero
   — **Chebotarev's theorem moved to prime-power order.**

---

## 4. Why it is hard — three precise obstructions, not vagueness

**(a) The direction asymmetry.** Every theorem in the Stickelberger family — Stickelberger,
Gross–Koblitz at `p=2`, Ax–Katz, McEliece, Moreno–Moreno, Adolphson–Sperber, Newton polygons,
Coleman/Iwasawa — is a **lower** bound on the valuation. `(K1)` needs an **upper** bound. This
family provably cannot supply it. `STATE.md` marks it a **documented dead end: do not re-search it.**

**(b) No place of `K` can separate the hard configurations.** At the hardest configuration (the
central pair of an odd-size set) the two adjacent records are conjugate up to a unit: **equal
valuation at the ramified prime, equal absolute value at every archimedean place, equal energy**
(`INDUCTION_REFLECTION_20260915.md` §3, `GALERKIN_ENERGY_GATE_20260915.md` §5). And the residue
field is `𝔽_2`, so tied terms *always* cancel at the leading digit. **Depth is carry-propagation,
not a leading-term phenomenon.**

**(c) The one general upper-bound engine is structurally disabled exactly where it is needed.**
The repo's whole inventory of upper-bound engines is:

| | engine | reach |
|---|---|---|
| **(U1)** | `M.parity_dichotomy` — `v = min_i(h·v₂(N_i)+i)` **iff the minimiser count is odd** | general, proved, the master one |
| **(U2)** | archimedean `\|e_j\|_∞ ≤ \binom{t}{j}` | gives digit count *after* non-vanishing; cannot prove it |
| **(U3)** | exact laws on one family at a time | family by family |

(U1) fires instantly outside the corner. **Inside the corner it is disabled by a forced involution**:
at the self-dual layer, complementation pairs the convolution terms with the descent index as unique
fixed point, so the minimiser count is **even** — and `ROUTE_A_BIPARTITION_OBSTRUCTION_20260915.md`
proves this holds for **every** bipartition, not just the natural one. That is the honest reason
`(K1)` is hard, and it should be stated that way rather than as "no mechanism".

> ### The structural condition, in one mechanism (`notes/CM_BLINDNESS_20260917.md`, harness `ns1003es`). Obstructions (a) and (b) are not two facts — they are one. **Two involutions act on the object: `σ: ζ ↦ −ζ` (antipodal) and `κ: ζ ↦ ζ^{−1}` (complex conjugation). Lam–Leung says the fixed locus of `σ` is exactly the zero set, and fold-injectivity bans it. But the obstruction lives on the fixed locus of `κ`, which the hypothesis does not touch.** And because `K = ℚ(ζ_{2h})` is a **CM field**, `κ` lies in the decomposition group of *every* place — at archimedean places it *is* the local conjugation, and at the ramified prime `\overline{π} = −ζ^{−1}π` is an associate of `π`. So **every instrument factoring through `|·|_w` is constant on conjugation-symmetric data**: blind before it is tried. Measured over the full census at `(h,t) = (8;3,5,7)` and `(16;3,5)`, 147 520 central pairs: `v(e_J) = v(e_{J−1})` in **147 520/147 520**, and `|N(e_J)| = |N(e_{J−1})|` in **147 520/147 520**. This retro-predicts most of §6's graveyard — Stickelberger and descendants, Lee–Yang, Mahler–Lehmer, Cassels/CMS, the Galerkin energy gate, the norm/Liouville argument, and Coleman–Iwasawa (which returned as *"the parity dichotomy in Iwasawa coordinates"*). **Only two faces are sighted: odd split primes (`𝔮 ≠ \overline{𝔮}` when `p ≡ 1 mod 2h` — field-dependent, hence O3/TIV and "the arithmetic of the given instance"), and the combinatorial/ideal face (`N_0` vs `N_h`, `(x)` vs `(x̄)`) which is prime-free.** Consequence: a domain-only proof of `(K1)` **cannot be place-based**, which is why `(RSC)` — an *ideal* condition — is the correct target rather than a convenient one.

**The sharpest diagnosis in the repo** (`THE_COMPLETE_CHAIN.md` §5): the elementary rigidity is
saturated by the subgroups *by exactly one* — Prony needs `L ≥ k−2g`, mirror symmetry forces
`L ≤ k−2g−1`, and **the equality case is precisely the coset**. Frenkel's short proof of Chebotarev
at prime order finishes because the residue field is `𝔽_p` with `p` large; **at `p = 2` that leading
term is a parity count**. So the missing input is a **second-order Frenkel: the next `𝔭`-adic layer
when the parity count is even — a Kummer-carry-corrected Vandermonde.** §29(c)'s
`μ_i = (n/2)v₂\binom{k−i}{j−i} + v(ẽ_i)` already carries the Kummer term; **what is missing is the
layer-2 leading coefficient.** If you want one sentence describing the hole, that is it.

---

## 5. Assets — proved results worth building on

- **ℤ-safety(3) `[P]`** (O026 §79 at 2-powers, §86 at every `p^a`): no fold-injective `T` has
  `e_3(T) = 0`. Five-step geometric proof: `THE_GEOMETRIC_PROOF.md`, `THE_BAND_THEOREM.md`.
- **Binding in `3log₂h` digits `[P]`** (O026 §81(c)) — two lines, via `|e_3|_∞ ≤ \binom{m}{3}`.
- **`(T4)` at `j = 1` `[P]`** — `ORCH_the_submask_inversion.md` Cor 35.1: `v(e₁) ≤ h−1` or `e₁ = 0`,
  with Thm 34 identifying the zero locus. **This is an upper bound, and it exists.** Its own §0(b)
  names why it stops: **only `j = 1` is wraparound-free.** `STATE.md` flags that NS1003/NS1004/O026
  never cite it. Read it, plus `ORCH_the_valuation_ladder.md` (Thm 41) and
  `HANDOFF_ONE_VALUATION_20260828.md`, before any work on `(T4)`.
- **The `mod 4` law `[P]`** (NS1003 §126, engine = ORCH Thm 41): for every wall `V_d`, every section,
  every layer, with `a = v₂d` — `v(e_j) = 0` for `j` even, `= 2^a` for `j ≡ 1 (4)`, `> 2^a` for
  `j ≡ 3 (4)`. Three quarters of every wall's layers get an explicit finite valuation with ceiling
  `2^a ≤ h/2`, with no census over the `2^{h−2}` sections.
- **Four free lemmas `[P]`, arbitrary `T`, no fold-injectivity** (`HOW_TO_PROVE_SAFETY` §3.4):
  **(DUAL)** `\overline{e_j} = E ζ^{−σ(T)} e_{t−j}`; **(PAL)** the valuation profile is a
  **palindrome**; **(CPG)** `v(e_{t/2}) ≡ σ(T) (mod 2)`; **(TIE)** the crystalline merge's bracket
  fires **iff `σ(T)` is odd** — the merge ambiguity is decided in advance by one combinatorial bit.
- **The free gate `[P]`**: `\binom{t}{j}` **odd ⟹ `e_j(T) ≠ 0`**, no hypothesis at all. Coverage is
  `2^{popcount(t)}/(t+1)` — at the prize instance `t = 516095`, popcount 18, it decides **50.8 %** of
  layers. Coverage is *not* the obstruction; *which* layers it misses is.
- **§93's reduction `[P]`**: order-three flips carry 8, so **depth 3 is unreachable by flips**; and
  with `W = span{β_v}`, `γ` as defined there, **`γ ∉ W` ⟹ depth ≤ 2 for all `2^{|V|}` sections.**
  This turns the depth question into **two-bit linear algebra over `𝔽_2`, per stratum.**
- **The packed-ring tool**: `ℤ[ζ_{2h}]/2^5` in one Python integer, one 8-bit lane per coefficient —
  multiplication by `ζ^e` is a shift+mask+negate. **~300× speed-up**, exact whenever `v < 5h`, and it
  is what made `h = 256…1024` reachable. Verified against the reference at `h = 4…32`.

---

## 6. The graveyard — do not re-run these

Full list: `mcp__proxigap-corpus__negative_ledger` (REFUTED = false, never cite; TERMINAL = true but
leads nowhere, cite freely, never build on). The ones most likely to be re-invented:

| killed | why |
|---|---|
| **Stickelberger family for `(K1)`** | lower bounds only; provably cannot supply `(K1)` |
| **`(TOE)`** (all Toeplitz minors nonzero) | **REFUTED** — the parity-imbalance rectangle, 13 explicit witnesses. `(K1)` is untouched (`Q=1` forces a contradiction) |
| **`(K1++)`** ceiling `[2h, 5h/2−6]` | **REFUTED at `k=6`**, twice. `5h/2−6` is the *ground* of a family, misread as a ceiling over sections |
| **`v_max = h(k−1)/2`** (the `log h` law) | **REFUTED**: 644 vs predicted 896 at `k=8`. Depth does **not** grow like `log h` |
| **`(ZOS)` / zero-or-shallow** | **REFUTED** — a pair-free `S` at `h=16` has a nonzero `5×5` minor divisible by 8. ~~*(DEPTH2)'s `Q=1` case survives; every kill is at `Q ≥ 2`*~~ `[X]` *2026-09-17: the `Q=1` case — (DEPTH2) itself — is now refuted too, at `h=128`* |
| **`M.krawtchouk_forces_nonvanishing`** | **REFUTED** — `p^h` is an associate of 2, so the representation is not unique. Retracted one commit after assertion |
| **`M.v_le_i0`** (`v ≤` first odd moment) | **REFUTED**, 17 counterexamples |
| **`M.tie_free_coordinates`** | the min-formula is right; *"with no ties"* is false — the tie sits exactly where the argument does not reach |
| **sphere packing / Delsarte LP / SDP** | **TERMINAL** — 108.6 bits short; level-1 SDP *is* Delsarte |
| **crystallographic transfer** | **TERMINAL** — exact, and terminates *at* Johnson |
| **uncertainty principle on the fold-injective locus** | **REFUTED** (`UP_LOCUS_REFUTED_20260915.md`) |
| **Northcott / `C_0`** | `C_0 = 2^{222.6}`; useless — but the evaluation is what *named* the selection problem |
| **norm/product-formula (Liouville) at any tower level** | cleans a level only when `\|U_k\|^{φ(n_k)} < p`; otherwise the floor 16 |
| **prime-counting / Markov density arguments** | the prize intends a **GIVEN** field; density says nothing about a **named** prime |
| **effective Manin–Mumford, generic form** | verified vacuous at scale — see §7 |

---

## 7. The live frontier, ranked with current status

**(A) Extend the exact law (U3) — the route with a live frontier.** The wall-pair theorem closes
`(K1)` on that family at every conductor except `b = k−1, a ≥ 4`, and that stratum reduces to one
inequality **(D)** (ledger task #33), now the two-sided alternative `v_h(α) < v_h(T')` **or**
`v_h(β) ≤ v_h(T')`, each branch failing on its own. *Cost:* every family is separate work, and there
is no evidence of one formula covering all fold-injective sets. Companion: **(RSC)** (task #35) —
does self-conjugacy of the central record force reflectivity of `T'`?

**(B) Make (U1) fire inside the corner — structurally obstructed.** Would need a level whose
involution has a fixed point that **is** minimal; proved impossible for *every* bipartition at the
self-dual layer. **Knowing this is worth more than trying it again.**

**(C) Coleman norm-coherence — TRIED, negative (09-15).** Not a new engine; it is
`M.parity_dichotomy` in Iwasawa coordinates, and the family is not norm-coherent. One theorem
survives (its §4).

**(D) `[X]` `(DEPTH2)` — REFUTED 2026-09-17. Do not bet on it.**
The whole entry below is kept as the record of what was believed until `notes/DEPTH2_IS_FALSE_20260917.md`.
**The counterexample:** `h = 128`, the antipodal wall fold `V = [0,128) ∖ \{0,64\}`, the section
flipping `\{16,48\}` and every odd point of `[64,128)` — the witness named at
`PRIZE_PROOF_NS1003_20260907.md:2576` §106(d), **nine days before the conjecture was stated**. It is
pair-free, `j = 63` is interior, `e_63(T) ≠ 0`, and `v = 3h = 384` **exactly**. Two independent
verifications agree. **`(K1)` is untouched** — the record is nonzero. Note the claims struck through
below: *"depth 3 has never been seen at any conductor"* was false when written, and the exhaustive
range (`h ≤ 16`, random to `64`) simply stopped one conductor short of the witness.

*As written, superseded:* (`THE_ONE_OPEN_PROBLEM` §4):
for every `k ≥ 3`, every fold-injective `T`, every `0 < j < |T|`, **`v(e_j(T)) < 3h`** (i.e.
`8 ∤ e_j(T)`). It **implies `(K1)` outright** (finite depth ⟹ nonzero) and is *exactly* Crystalline's
requirement with no slack. It is the weakest rung nothing has knocked over — `mod 2` false at `h=8`,
`mod 4` false at `h=32`, `mod 8` standing. Evidence is monotone the right way (slack `3h − v_max`
**grows**), depth 3 has never been seen at any conductor on any family, and it is **verified
exhaustively at `h=16`** over 14 348 906 sets and 143 489 070 layers.
*Honest caveats, from its own §5:* exhaustive only at `h = 4, 8, 16`; `h = 32…1024` are greedy climbs
on the **wall family, which is provably not optimal** (at `h=16` the wall sits 25 % below the true
max), so those are lower bounds and the slack column is optimistic. **The true global max at
`h ≥ 32` is unknown.** *Route in:* §93 already reduces it to `γ ∉ W`, two-bit `𝔽_2` linear algebra
per stratum — **what is missing is the ground term `c_∅`.**

**(E) Effective Manin–Mumford on `Sym^m(𝔾_m)` — one form dead, one form alive.**
(`MANIN_MUMFORD_STEP7_REVIVAL_20260916.md`, R278 step 7, *"the standing wall"*.) The generic route
is now **definitively closed**: Martínez (arXiv:1509.05898) Thm 1.3 gives
`c_n = ((2n−1)(n−1)(2^{2n}+2^{n+1}−2))^{nd}`, so `log₂ c_n ≈ 2n³`; at `n = t = 2^19` the bound is
`≈ 2^(2^58)` against a configuration space of `3^{2^19} ≈ 2^(2^19.66)` — **it exceeds the number of
objects it counts by a tower.** What survives is only the **explicit-list** form, because R300 names
the campaign's one wall as **the selection problem**: *"the law budgets the family… the problem asks
about one designated member… no fourth conservation law will close one."* An explicit finite coset
list *is* a selection input; an effective bound is not. Two of its three inputs are proved
(Lemma 278-C; R177-B's `1+n`, re-derived at R279 and proved in six lines at R280 §2). **The
load-bearing gap: that character fibres ∪ isogeny pullbacks *exhaust* the torsion cosets is asserted,
not proved — and is itself a qualitative Manin–Mumford statement.**

**(E½) `(RSC)` — the target the blindness argument selects, now in palindrome form.**
`SELFCONJUGATE_IS_REAL_20260917.md`: three domain facts — 2 totally ramified, **Weber
`h⁺(256) = 1` (a theorem at the prize's conductor)**, and unit index `Q = 1` — collapse the ideal
condition to **`x = ζ^b · π^e · β` with `β` real**, i.e. the coefficient vector is (anti-)palindromic
after a rotation (3552/3552 on the full self-conjugate locus). So `(RSC)` restates as **(RSC-pal)**:
*palindromic record ⇒ reflective set* — `h` linear equations against a set symmetry, prime-free,
which is the sighted face. Unconditional only up to conductor 256; parametrically it carries Weber.

**`[X]` `(RSC)` IS REFUTED** (`RSC_REFUTED_20260917.md`): two fold-injective witnesses at
`|T'| = 9`, `n = 64` are self-conjugate with **no reflection axis** — `(1,9,18,24,29,34,36,48,57)`
(`m = 9`, odd) and `(2,12,14,18,40,48,58,60,62)`. GALERKIN §6 step 4 had been measured only to
`|T'| ≤ 5`. Found by **adversarial search**; a 150 000-set random sample at that size found 15
self-conjugate sets, all reflective. **`(DAP)` survives on both, and `(K1)` holds on both.**

**(E₀) THE CORNER — the general elementary form, covering every layer** (`THE_CORNER_20260917.md`).
Fold-injectivity makes `U → V` a bijection, so `M_c + M_{c+h} = P_c`, the `j`-subset-sum count of the
**fold**. Lam–Leung then forces **`A_j^V ≡ 0` in `𝔽_2[x]/(x^h−1)`** as a *necessary* condition for
`e_j(U) = 0`. Off that "corner" the problem is **free** — 28 176 cases verified, 0 vanishing — for
every layer, every `U`, every section, with no cyclotomic field and no valuation, at conductor `h`.
**The domain property:** `h` a 2-power makes `𝔽_2[x]/(x^h−1) = 𝔽_2[w]/(w^h)` a **chain ring**, so the
corner is the single extreme value of ONE integer, not a subvariety. Measured density **0.52 %**
(`h=8`) and **0.064 %** (`h=16`, `|V| ≤ 9`), confined to `j ∈ {3,4}` and `|V|` even. Everything else
in this chain acts *inside* the corner.

`[X]` **SCOPE (`BOUNDARY_IS_2D_SCOPE_20260917.md`): the two results below are BELOW THE FRONTIER.**
`(K1)` at `j = 3` is **already a theorem** (Safety(3), O026 §§77–79); the open layers are `j ≥ 4`
(`Q.safety_j`). Their boundary is the corpus's **`(2D)`**, whose parametric route is refuted by the
corpus's own criterion (the orbit count of `L_h` grows `1, 4, 16`), and the `e₃ = w^g(C + Ψ(d))`
collapse is a **seventh** re-derivation of a canonical identity (`SAFETY.md:564`, six prior).
**`THE_CORNER` itself is unaffected — it is proved for every `j` — and points at `j = 4`.**

**(E₀⁺) THE PERIODIC CORNER, PROVED** (`THE_PERIODIC_CORNER_PROVED_20260917.md`). On
`V = W ⊕ {0,h/2}` the lifts pair: `E_T(Y) = ∏_w [1 + c_w ζ^w Y + u_w ζ^{2w} Y²]` with
`c_w = (1−𝔦)ρ_w`, `v(1±𝔦) = h/2` exactly, and `ρ_w, u_w` **roots of unity**. Since every root of unity
is `≡ 1 mod π`, **the section moves only units and the leading term is a section-free binomial**.
Hence for every section: `j` even ⇒ `v = 0` when `C(m,j/2)` odd; `j` odd ⇒ `v = h/2` when
`m·C(m−1,(j−1)/2)` odd — so `e_j ≠ 0`. **16 layers proved, 4 residual** (exactly where the binomial
is even, which is the corner layer). Measured bonus: the valuation spectrum over all `2^{|V|}`
sections is a **singleton** at every layer. Scope: the corner is *not* all periodic (8 of 200 at
`h=16`), so this is a sub-family.

**(E₀⁺⁺) THE CORNER LAYER `j=3`** (`THE_CORNER_LAYER_20260917.md`). The residual of `(E₀⁺)` had to
be `j=3`, since its leading binomial `m(m−1)` is always even. One order deeper: with `λ = 1−𝔦`,
`λ² = −2𝔦`, **`e_3 = λ[UR − Q − 2𝔦E_3]`** exactly; `v(2𝔦E_3) ≥ h` so mod 2 the bracket is
`S_1 = UR − Q`. Then `ρ_w ∈ μ_4` and `u_w = ±𝔦` make **every shift `0` or `h/2`**, so the section is
just `m` bits and `S_1 = C + w^{h/2}D` with **`C = Σ_{w≠w'} x^{w+2w'}` section-free**. Hence
**`ord_w(C) < h/2` ⇒ `e_3 ≠ 0` for every section** — 7 of 10 families closed outright, the rest at
the single boundary order `ord_w(C) = h/2` (measured: `S_1` never vanishes, 0/2176).

**(E¼) THE KLEIN GATE — the one unconditional link** (`THE_KLEIN_GATE_20260917.md`). With
`U = T' ∪ {s}`, `|U| = 2J`: Lam–Leung gives `M_c = M_{c+h}` and complementation `S ↦ U∖S` gives
`M_c = M_{σ(U)−c}`, so `M` is invariant under a **Klein four-group**. If `σ(U)` is odd neither
reflection has a fixed point, so every orbit has size 4 and `4 ∣ C(2J,J)`; Kummer gives
`v₂C(2J,J) = s₂(J)`. Hence **`s₂(J) = 1` ⇒ `σ(U)` even**, i.e. `m` even — half the configurations
excluded **at every conductor**, with no Weber and no CM. Plus the identity `σ(U) = m − h`. It also
**predicts where `(RSC)` broke**: `W1` has `m = 9` odd with `s₂(5) = 2`, the stratum the gate permits,
and reflective sets always have `m = aJ` even — so the odd-`m` stratum is disjoint from the
reflective locus.

**(E⅓) `(DAP)` — the surviving target; the quantifier collapses**
(`THE_UNIQUE_DANGEROUS_POINT_20260917.md`). At the one surviving layer, duality gives
`y = ζ^σ x̄` (147 520/147 520), so `e_J(T) = 0 ⟺ x = ζ^m x̄` with `m = s + σ + h`. That is **linear
in `s`**, so for each self-conjugate `T'` there is **exactly one dangerous extension point**
`s* = m − σ − h` (3552/3552). **On the reflective locus it is provably inadmissible**: the axis `a`
is even, `m = aJ`, the reflection has exactly two fixed points `a/2`, `a/2+h` which are
**antipodal**, `T'` (odd size) contains exactly one, and `s*` is the other — so `T' ∪ {s*}` carries
an antipodal pair. Fold-injectivity is used **once, exactly where the danger is**. What remains is
**(DAP)**: `s*` is inadmissible for every self-conjugate `T'` — weaker than `(RSC)`, since it asks
about one point rather than classifying a locus. Measured 0 admissible in 3552.

**(E½′) `(RSC)` — the ideal-theoretic target the blindness argument selects.** `GALERKIN_ENERGY_GATE`
§6 reduces `(K1)` to: *self-conjugacy of the central record forces `T'` reflective.* `ns1003es` finds
it is an exact **biconditional** (unit ratio ⟺ reflective, zero in both off-diagonal cells) over the
full census at `(h,t) = (8;3,5,7)` and `(16;3,5)`, plus 4 000-sample sweeps at `(16,7)` and `(32,5)`.
**But that is `h ≤ 16`, and §6's graveyard holds three laws exhaustively true at `h ≤ 16` and false
later.** So the next move is to *break* it at `|T'| = 7, 9`, `n = 64` — not to prove it. That is
cheap because `v(e_j(mT)) = v(e_j(T))` for odd `m` (`τ_m` is an automorphism; 2 is totally ramified
so there is one prime above it), making the depth landscape a function on **affine** orbits
`c ↦ mc+s`, not just translations: a further factor of up to `h` on every census (measured 4.7–6.6×
at `h = 8`). `n = 64, |T'| = 7` is `≈4.3×10^8` sets but `≈2×10^5` affine orbits. *Unchecked whether
the banked scans already quotient by dilation — "dilation" appears 167 times in the corpus.*

**(E¾) `[X]` The fold ladder — CLOSED NEGATIVELY (`LADDER_RUNGS_ANSWERED_20260917.md`).** The
frontier's `Q.ladder_rungs` ("rungs 3..k−1 — the range was never touched", downstream 0) is
**stale and answerable**: `426-O` already did rung 3, and rungs 1, 2, 3 and all higher ones are a
single law — `v(h_ν)` is a greedy knapsack on the **lowbit census** `N_i = #{c : v₂(c) = i}`, exact
iff one binomial `C(N_i, r)` is odd (Lucas). Rung ν reads `N_{i}`; there is no new phenomenon at or
after rung 3. **And the whole ladder is a depth-0 instrument**: `426-P`'s deletion of even
`C(t−ν, j−ν)` requires `v < v(2) = h`, and on sets that actually carry depth the criterion fails
54%. One positive residue: **fold-injectivity in ladder coordinates is exactly `N_{≥k} ≤ 1`.**

**(F) The second-order Frenkel — the sharpest unclaimed target.** §4's diagnosis names it exactly:
the layer-2 leading coefficient of a Kummer-carry-corrected Vandermonde, for use when the parity
count is even. Nobody has a construction. This is the thing that would prove `(K1)` outright.

---

## 8. Where the literature stands (so you do not re-search it)

`notes/LITERATURE_AND_GEXPANSION_20260916.md`, `notes/litreview_20260908/` (six items),
`notes/LIT_RESEARCH_PROMPT_SMOOTH_DOMAIN_20260908.md`.

- **Vanishing sums of roots of unity**: Lam–Leung is the *complete* answer — but only at `v = ∞`.
- **Fourier-matrix principal minors** (an active 2024–25 line: arXiv 2409.09793, 2505.24326,
  2505.01189, 2412.08600, 2506.02947): all `2×2` and `3×3` minors nonzero **iff `N` square-free**;
  the conjecture that square-free ⟹ *all* principal minors nonzero is verified only to `N ≤ 30`.
  **Cyclic 2-power order is explicitly an open gap.** NS1004 §(b)'s verdict: ***"`(K1)` is not a
  theorem waiting to be cited; it is a new conjecture at the frontier."***
  *One sharpening worth keeping:* at non-square-free `N = p²m` the known singular `2×2` principal
  minor sits at indices `(0, pm)` — at `N = 2h` that is `(0, h)`, **the antipodal pair exactly**. The
  only obstruction the general literature exhibits at our order is the one pair-freeness bans.
- **Closed by the 2026-09-08 review**: `5h/2−6` is *not* an Iwasawa `μp^a+λa+ν`; `q`-Lucas is
  **vacuous** on `\binom{h}{l}_ζ`. The two tools most obviously suggested by the shape are both dead.

---

## 8½. What is actually missing

`notes/WHAT_MATH_IS_MISSING_20260917.md` ranks the genuinely absent mathematics after a session that
tried a dozen imports: **(i)** a cyclotomic-divisibility theory for subset-sum polynomials — the
interval case falls to the `q`-binomial carry criterion and nothing else is known; **(ii)** a
tie-breaker that survives an `𝔽_2` residue field, which is the single shared failure mode; **(iii)**
an upper bound on `v` for an object given by a *set* rather than a word in generators, i.e.
`(DEPTH2)`. It also records the negative finding: **do not import — apply the acceptance test first.**

---

## 9. How to work here

**Reading order.** `LANDING.md` → `PRIZE_GRAPH.md` → `THE_COMPLETE_CHAIN.md` →
`notes/THE_ONE_OPEN_PROBLEM_20260916.md` → `notes/HOW_TO_PROVE_SAFETY_20260914.md` (with §0's
correction above) → `THE_GENERAL_CHAIN.md` (ledger) → `THE_BOOLEAN_CHART.md` §16. **A later
statement always wins.**

**Method** (`AGENTS.md`): symbolically first, measure only what has no closed form. Run every census
**from the horizon** — the smallest conductor where the phenomenon is visible — and state a closed
form only after the exact numbers agree. **Fence every result by the place it uses** (archimedean /
ramified / unramified) so a failure points at one step.

**Banking, in order**: numbered section before `## AUDIT` in the round note, ending with a status
line saying whether the prize is proved (it is not) · audit-table row at top · bullet in
`THE_BOOLEAN_CHART.md` §16 · scoreboard/ledger rows if a status changed · a harness
`experiments/o026XX_<name>.py` whose asserts encode the numbers — **commits are gated on the harness
passing**. Retractions stay in the text with `[X]` and their reason; **nothing is deleted**.

**Git**: no force pushes, no ref deletions, no history rewriting — the remote is shared with
concurrent agents. Pull immediately before committing and again before pushing.

**Never** put a model identifier in a commit, note, comment, or harness.

**Two standing cost fences**: do not launch the `2^{68}`–`2^{84}` O3 enumeration; a BKZ run is a
search, not a certificate.

---

## Fence

Every statement above is transcribed from a banked section and carries its citation; where a source
is superseded, §0 says so and names the superseding note. The literature status in §8 was verified
2026-09-16 for Martínez and the Fourier-minor line; the rest is cited from the 2026-09-08 reviews.
§4's "sharpest diagnosis" and §7's ranking are judgements, not results. **Nothing here proves
`(K1)`, `(K2)`, `(D)` or `(RSC)`; `(DEPTH2)` is `[X]` **refuted** (2026-09-17), not merely
unproved. The prize is not proved.**
