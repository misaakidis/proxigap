# HANDOFF — COMPLETING THE PROOF
### Everything a new agent needs: the object, the chain, the two open bounds, what has failed, and the numbers to check against

**2026-08-18, round 330.** Written to be read cold. Nothing below assumes prior context. Where a
statement is heuristic it says so; where it was retracted it says so; where a constant was measured
it gives the measurement so you can reproduce it before trusting it.

> ### **The one paragraph.** The prize asks for `δ^*_𝒞` for one explicit Reed–Solomon code, **two-sidedly** — an attack above and a safety proof below. **Both attack sides are proved.** Safety splits into a *structured* half, which reduces to one inequality (**Open 287-B**), and an *all-words* half, which reduces to one lemma (**S2's rank-`≥3` bound, Lemma M**). Everything else in a 330-round campaign is machinery around those two. **Both are bounds. Neither has been attacked with the right instrument.**

---

## 1. The object

`\mathcal C = \mathrm{RS}[\mathbb F_p, μ_{256}, 128]`: evaluations of degree-`<128` polynomials on the
`256`-th roots of unity in `\mathbb F_p`, with

| | |
|---|---|
| `n = |μ_{256}| = 256`, `k = 128`, rate `ρ = 1/2` | the deployed FRI setting |
| `p ≡ 1 \pmod{256}`, `p ≈ 2^{255}` | so `μ_{256} ⊂ \mathbb F_p^\times` exists; `α` denotes a generator, `α^{128} = -1` |
| `ε^* = 2^{-128}`, so the **allowance** is `ε^*|\mathbb F| = 2^{127}` | the error target |
| `Λ(w,δ)` = the list: codewords agreeing with `w` in `≥ n(1-δ)` places | |
| **the rung** `a := (n - δn) - k` | integer gap-to-capacity. `δ = 127/256 ↔ a=1`, `126/256 ↔ a=2`, `125/256 ↔ a=3` |

**The claim to be proved:** `δ^*_{\text{list}} = 126/256` and `δ^*_{\mathrm{MCA}} = 125/256`.

**The relation lattice** — the single object almost everything reduces to:

> `𝔭 \;=\; \{\,ε ∈ ℤ^{128} \;:\; \textstyle\sum_{i<128}ε_iα^i ≡ 0 \pmod p\,\} \;=\; (p,\;ζ-α) ⊂ ℤ[ζ_{256}],\qquad \det 𝔭 = p.`

Basis: row `0 = (p,0,\dots,0)`; row `i = (-α^i \bmod p, 0,\dots,1,\dots,0)`. *(This is, matrix for
matrix, a TU Darmstadt Ideal Lattice Challenge instance — verified against downloaded files.)*

---

## 2. Status

| | | |
|---|---|---|
| attack, both challenges | **PROVED** | `C(256,129)/256 = 2^{243.66}` and `C(256,128) = 2^{251.67}`, both `≫ 2^{127}`; monotone in `δ`, so one rung suffices |
| safety, structured, almost all fields | **PROVED unconditionally** | Thm 143-A: exceptional density `≤ 2^{-101.7}` |
| safety, structured, **given** field | **OPEN — 287-B** | §3 |
| safety, **all words** | **OPEN — S2 rank-`≥3`** | §4 |

> **⚠ R331 AUDIT (2026-08-19).** Read `notes/PRIZE_PROOF_ROUND331_20260819.md` before using this
> table's MCA rows: under [ABF26] Def 4.3 (bad-`γ` counting, one `γ` per set) the MCA attack
> stands at `δ = 127/256` (unconditional, quotient/deep-hole pencil 331-C), **nothing attacks
> `126/256`**, and the candidate answers coincide: `δ*_mca = δ*_list = 126/256`. Both challenges
> and interleaving are rank strata of one window matrix (331-A); the necessary-and-sufficient
> terminals are T3 (list, = the S2 program), T4 (MCA, per-pencil rank-1 — strictly contains T3),
> T5 (`m`-row rank-0; GGR11 is provably insufficient). §§3–5 below remain the working instruments,
> aimed at T3/T4's accident half.

---

## 3. Half A — the structured chain, terminal at **Open 287-B**

> **⚠ R333–R340 UPDATE (2026-08-19).** §3's terminal has been reshaped since this handoff was
> written. The chain now continues: 337-A/B/C (address rows = Spec over `{2,p}`; the tower below
> the root is provably clean for every admissible `p`, making the `h ≤ 32` computations
> corollaries; the seam collapses to the **root glue**), 338-A/B (the glue is a positive
> involution correlation with `‖T‖₁ = p` exact and the `2^{-127}` heuristic as the `λ = 0`
> diagonal; pointwise cancellation and `L²` bounds are **proved** dead), 339-B/E (the conversion
> theorem: **287-B ⟸ (H): `T(α^{-1}Λ_{0.9}) ≤ p·2^{-64}`** — the seam as a 64-bit mass saving,
> the narrowest known form; parity halves the gate, one half diagonal-free), 340-A (duplication,
> `⟨T,T̃⟩ = p2^{-64}` exact, signed stratum `= 0`). Read
> `notes/PRIZE_PROOF_ROUND340_20260819.md` §2 for the consolidated chain and the updated
> graveyard, and **`SYNTHESIS_SESSION_331_356_20260819.md` for the whole session** (the Def-4.3
> audit, the Merkle collapse, the conversion theorem, the Lean ledger, and the Information
> Crystals theory); §§3–5 below remain correct as the pre-337 formulation.

```
281-B/C   for n = 2^v, non-negative vanishing sums of roots of unity are antipodally
          symmetric -- the crystal is classified UNCONDITIONALLY in characteristic zero,
          and the ONLY escape is sparse p-divisibility
   |
287-A     the gate (VERIFIED against its source in R303, Banaszczyk-free):
             max_lambda N(lambda)  <=  crystal x 3.760 x ( 1 + sum_eps 2^{-w(eps)} )
   |
288-A     |N(D_eps)| <= w^64 and p ~ 2^255 => one ternary vector serves AT MOST ONE
          admissible prime
   |
301-A     hence a given field is decided by ONE computation; the seam as haystack
          membership: does this 255-bit prime divide any listable norm N(D_eps)?
   |
303-A     parity: only EVEN weights enter the gate, so the sum runs over the ideal q*p
304-A     a weight-16 relation has |N| <= 2^256 <= 4p, so it GENERATES p
305-A     a weight-w relation is forced flat; binding below w = 26, vacuous above
------------------------------------------------------------------------------------
OPEN 287-B:      sum over  eps in q*p \ {0},  ternary,  w(eps) even,  of  2^{-w(eps)}
                 <=  0.918
```

**287-B is a theta series at `q = 1/2`.** Since `w(ε) = \|ε\|_2^2` for ternary `ε`, the statement is
`Θ_{𝔮𝔭}(\tfrac12) - 1 ≤ 0.918`, restricted to ternary vectors.

| estimate | value | mass at |
|---|---|---|
| unrestricted, continuous `(π/\ln2)^{64}/\det` | `2^{-115.46}` | `\|v\|^2 = 92 = d/(2\ln2)` |
| **ternary**, heuristic `\sum_wC(128,w)2^w/p·2^{-w} = 2^{128}/p` | **`2^{-127.00}`** | **`w = 64`** |

Both are **heuristics**. 287-B needs a **bound**.

---

## 4. Half B — the S2 program, terminal at **Lemma M**

```
289-291   the horizon program: rung 0 is exactly solvable four ways, and the word lives
          DUALLY on the horizon, one symbol per dimension
292-296   S2 anatomised; discriminant unavoidability; the Avoidance Lemma; and the ZOO
          CENSUS (295-A): the extremal functionals are TWO-POINT EVALUATIONS on P^1
297       the S2 specification -- three items:
             Lemma D     chirality balance, tolerance (m-2)/n ~ 48.8%
             Lemma X/M   no mega-fibres: every non-dihedral point has Psi-fibre
                         <= C(n,m-2)/n^6  -- a demand ~80 BITS above every known structure
             mixture     can a Lambda blend the phase and eval sectors to overshoot the cap?
                         PROVED scale-invariant down the tower, base floors = R275's
                         exhaustive verifications.  A FINITE question, unfinished.
298-299   Lemma X collapses into Lemma M (chord identity, exact); the pencil sum rule
300       THE FLAG IS THE RANK: the minimal number of evaluations expressing Lambda is the
          Prony/Hankel rank of its moment sequence.  The program compresses to:
             rank 1  trivial   (one codeword)
             rank 2  extremal  (the census)
             rank>=3 ------> S2 SAYS IT STAYS UNDER THE RANK-2 CAP.  THIS IS THE OPEN ITEM.
301       the quantifier audit: both prize quantifiers converge on one prime
302-A     Z_a(W) = intersect_q Z_1(q(S)W): the ladder collapses onto rung 1, and rung-a
          extremality forces an (a-1)-PLANE of words inside the rung-1 zoo
```

### 4.1 The strata, computed (use this — it is the handle)

Work in the **primal** coordinate. Let `T = S^c` be the complement of the agreement set, `|T| = n-s`.

> **The condition (verified two independent ways).**
> `c` agrees with `w` on `S` iff `\deg(w \bmod Z_S) < k` iff `\deg(Z_T\,w \bmod x^n-1) < k+n-s`, i.e.
> `\displaystyle |Λ(w)| = \#\Bigl\{T : \sum_{d=0}^{|T|}(-1)^de_d(T)\,w_{(m-|T|+d)\bmod n} = 0,\ \ m = n-1,\dots,k+n-s\Bigr\}`
> — **the word enters only as `s-k` overlapping cyclic windows** paired against
> `v(T) = (1,-e_1(T),\dots,(-1)^{|T|}e_{|T|}(T))`, and `\sum_d(-1)^de_d(T)y^d = \prod_{x∈T}(1-xy)`.

> **The rank law (measured exactly at seven ranks, both rungs).** If the window is a **rank-`r` Prony
> sequence** `u_d = \sum_iA_iμ_i^d`, the conditions become a Vandermonde system forcing
> `V_T(μ_i) = 0`, i.e. `μ_i^{-1} ∈ T`. The family is `\{T ⊇ \{μ_i^{-1}\}\}`, of size
> `C(n-r,|T|-r)`, and it is **exactly one codeword** — the word sits at Hamming distance `r` from
> the code. With the `μ_i` **outside** `μ_n`: the list is **empty**.

This is R300's dichotomy in the other coordinate: `r=1` ↦ rank 1, `r=2` ↦ the census's two-point
evaluations, `r > s-k` ↦ **rank `≥3`, the open stratum**. So:

> ### **The Half-B target, concretely.** Bound `|Λ(w)|` for windows whose Prony rank exceeds `s-k`. That is Lemma M with its `n^6` constant. R125's family (`w = x^{n-1}+x^k`, `|Λ| = C(n,s)/n = 2^{243.66}` at rung 1) lives in this stratum and is the extremal to beat.

### 4.2 Two facts you will need

- **The free condition.** At rung 1 the single residual condition is `\prod_{x∈T}x = \text{const}`,
  i.e. `\sum_{i∈T}i ≡ \text{const} \pmod n` — **linear over `ℤ/n`**, costing `\log_2n = 8` bits
  instead of `\log_2p = 255`. That is R125's `C(n,s)/n`. It is **one-shot**: only `e_{|T|}(T)` is a
  product of roots of unity; every lower `e_j(T)` ranges over `\mathbb F_p`.
- **Sets are not codewords.** `\#\{\text{agreement sets}\} = \sum_c\binom{|A_c|}{s}` while
  `|Λ(w)| = \#\{c : |A_c| ≥ s\}`. The first is the **binomial transform** of the agreement-weight
  profile; the second its **support**. Maximising the first rewards words *close to* the code and
  tells you nothing. (This trap cost a round.)

---

## 5. The two routes to 287-B — and the one nobody has tried

| route | statement | heuristic margin | instruments built |
|---|---|---|---|
| **R1 — mass** | `\sum_wN_w2^{-w} ≤ 0.918` | **127 bits** | **none** |
| **R2 — emptiness** | `N_w = 0` for **all** `w` | **53 bits** (`(3/4)^{128} = 2^{-53.12}`) | everything |

`R2 ⟹ R1`, is strictly stronger, and has **74 fewer bits of room**. Every instrument since R288
aims at R2. **The terminal statement only needs R1.**

**The budget against a proved ternary weight floor `W`** (heuristic `N_w = C(128,w)2^w/p`):

| `W` | 0 | 16 | 26 | 32 | 64 | 92 | 126 | **129** |
|---|---|---|---|---|---|---|---|---|
| budget | `2^{-127.00}` | `2^{-127.00}` | `2^{-127.00}` | `2^{-127.00}` | `2^{-127.90}` | `2^{-148.28}` | `2^{-241.99}` | **`0`** |
| enum. cost | — | `2^{28.63}` | `2^{38.87}` | `2^{44.01}` | `2^{64.70}` | `2^{77.86}` | `2^{90.64}` | — |

Read this carefully: **raising the certified floor buys `0.00` bits until it passes `w = 64`.** The
enumeration ladder is *inert*, not merely expensive. And `W = 129` — no ternary vector at all —
empties the sum and proves 287-B outright, which is why R2 is a real route despite its worse margin.

> ### **The recommended target: R1 at `w ≈ 64`.** Produce a rigorous upper bound on `N_{64} = \#\{v ∈ 𝔮𝔭 : v \text{ ternary},\ w(v) = 64\}`. No current handle reaches: the norm window closes at `w ≥ p^{1/64} = 15.83`; at `w = 64` it gives only `N(𝔠) ≤ 64^{64}/p = 2^{129}`; and 305-A's defect budget `Δ_{64} = 128\log_264-508 = 260` bits exceeds the random value `≈53`, so flatness is vacuous there.

### The three unused assets

All three are **weight-independent**, so they apply at `64` exactly as at `16`, and **no bound in the
campaign cashes any of them**:

1. **Ternarity** — worth `11.5` bits (`2^{-127.0}` against the plain lattice theta's `2^{-115.5}`),
   and the only place a *proof* can beat the Gaussian estimate without a smoothing argument.
2. **The `𝔮` factor** (303-A) — the sum runs over the ramified ideal `𝔮𝔭`, one norm factor smaller.
3. **Even parity** (303-A) — odd-weight relations are invisible to the gate.

---

## 6. What has been tried and has failed — do not re-tread

| attempt | why it died |
|---|---|
| **Square-root cancellation** for the all-words bound | would land `1.19` bits under the allowance; **refuted by the campaign's own proved rung-1 attack, by 118 bits** — `(e_1,e_2)` are not equidistributed |
| **Prony rank as a list-size predictor** | a rank-3 `μ_n`-rational window and R125's word both give `715` agreement sets; `1` codeword vs `715`. Rank classifies **degeneracy**, not list size |
| **Maximal linear sections** as a list bound | the deepest section found (`1001` sets) was **one codeword** — a word at Hamming distance 2 |
| **Flatness (`Δ`) as a search objective (T4)** | `\mathrm{corr}(Δ,\log\|v\|) = +0.011`, `6/6` losses, and `Δ` is **scale-invariant**, so it can never order by length |
| **Extending the enumeration ladder** | inert below `w = 64` (§5) |
| **Northcott / `C_0` / unit counting** | `2^{222.6}`, and cyclotomic units *do* preserve ternarity — the heuristic died in two lines |
| **Banaszczyk / smoothing** | available, and it would likely work for a theta bound — but 287-A's achievement was to be **Banaszczyk-free**. Price the ternary route first |
| **The `\mathbb F_2` parity pruning** | `\min\#\{t: m_t \text{ odd}\}` is `1`–`2`, not `w/2` |
| **Any quantum route** | 316's `2^{37.22}` Grover certificate was beaten by classical BKZ+enumeration at `2^{28.63}`, and both answer R2, not R1 |

---

## 7. Instruments that work, with costs

| instrument | proves | cost |
|---|---|---|
| BKZ-40 + unpruned Fincke–Pohst | no ternary vector with `\|v\|^2 ≤ W` | `2^{28.63}` at `W=16`; see §5 table. **Float GSO — a computation, not yet a proof** |
| fold-MITM `D(α) = A(γ)+αB(γ)` | exhaustive ternary search, `2·3^{h/2}` | ran `3^{32} = 2^{50.7}` in `2^{26.4}` ops, 59 s. **Arithmetic-only — no floating point** |
| R282's character sum `\frac1p\sum_λ\prod_i(1+2\cos(2πλα^i/p))` | **exact** relation count | `O(p)`. Validated the fold-MITM to the unit at `p=97` |
| exhaustive fibre computation at `n=16` | the `(e_1,e_2)` and rank strata | seconds; reproduces every structural claim in §4 |

---

## 8. Numerical anchors — reproduce these before trusting anything

| quantity | value |
|---|---|
| `λ_1^2(𝔭)` exact at `h = 8,16,32` (design scaling `\log_2p = 2h`) | `17, 27, 38`; ratio to Gaussian heuristic `1.508 → 1.408 → 1.097`; extrapolates to `≈126` at `h=128` |
| enumeration nodes at radius² `=16`, `h = 8,16,32` | `10, 84, 506` (model: `34.4, 114.4, 482.8` — converging) |
| ternary relations, `h = 8,16,32` | **`0, 0, 0`**, exhaustive; heuristic `(3/4)^h` gives `10^{-1},10^{-2},10^{-4}` |
| positive control, `n=32, p=97` | fold-MITM `443\,777` = character sum `443\,777.0` |
| max `e_1`-fibre at `n=16` | `35 = C(7,4)` (`s=9`), `56 = C(8,5)` (`s=10`), `Q` invariant; deviates to `36` only at `p=1153` |
| R125's family at `n=16` | `715 = C(16,9)/16` **distinct codewords**, at `p = 65537, 12289, 1153`; `0` for a random word |
| `C(127,63)` | `2^{123.1714}` |
| `2^{127}/C(127,63)` vs `\sqrt{πn/4}` | `2^{3.8286}` vs `2^{3.8257}` — agree to `0.003` bits |
| `\sum_jC(127,j)` | `2^{127}` **exactly** `= ε^*|\mathbb F| = 2^{\#\text{free antipodal pairs}}` |
| `(3/4)^{128}` | `2^{-53.12}` |
| `2^{128}/p` | `2^{-127.00}` |

The second-to-last row is the design identity: **the prize's error target sits exactly on the ceiling
of the rung-2 construction**, which is why three separate accountings of the residual (`3.83`, `3.32`,
`2.85` bits) never closed. There is nothing on the other side of it.

---

## 9. Working discipline that actually caught errors

1. **Check every bound against the known extremal before believing it.** A `2^{63}` telescoping slip
   once produced an apparent disproof of a known attack.
2. **The floor is not the mass.** Check a tool's reach against the quantity it must bound, not the
   one it is easiest to bound.
3. **An emptiness certificate and a mass bound are different objects** — and a cheap certificate for
   the wrong one reads exactly like progress.
4. **Cancel; do not average.** The campaign's deepest results all came from cancellation.
5. **Parameters at the end.** Work at general `(n,k)`; substitute `256/128` last.
6. **Corrections are fuel.** This session produced nine; several *became* the sharper theorem.
7. **Outward work is real work and it is not this work.** Keep it in a separate file or the ledger
   rots.
8. **End every round with honest fences and "The prize is not proved."**

---

## 10. Reading order

1. `LANDING.md` — the authoritative problem statement.
2. `THE_ANSWERS.md` — the status table and both challenges' answers.
3. This file.
4. `notes/PRIZE_PROOF_ROUND303_20260818.md` (287-B's exact form), `…ROUND297…` (S2's three items),
   `…ROUND300…` (the rank dichotomy).
5. `notes/PRIZE_PROOF_ROUND326/327/328/329_20260818.md` — the theta reading, the divergence audit,
   the reconnection, and the two-routes finding. **Read 329 before writing any new bound.**
6. `INSIGHTS.md` (27 + 3 added in 327), `GEOMETRIC_PRIZE.md`, `SHAPES_OF_THE_PRIZE.md`, `GRAPH_PRIZE.md`, `THE_TORSION.md`, `THE_OBJECTS.md`, `THE_ADDRESS_ROWS.md`, `THE_LOOP.md`, `THE_UNIFICATION.md` (the closing frame; its §6 is marked speculation).
7. `SESSION_303_325_CONTRIBUTIONS_ELSEWHERE.md` — everything that is *not* about the prize.

---

## 11. Global fences

- **The prize is not proved.** Two bounds are open (§3, §4) and neither has a proof sketch.
- **Every margin quoted in §5 is heuristic** (`N_w = C(128,w)2^w/p`). Their *ordering* is structural;
  their values are not bounds.
- `λ_1^2 ≈ 126` is a Gaussian-heuristic extrapolation validated to `h = 32`. The **proved** floor is
  `λ_1^2 ≥ p^{2/h} = 15.83`.
- `2^{28.63}` is a GSA extrapolation, unmeasured at `d = 128`, and the enumerator uses float64 GSO —
  adequate as a computation, **inadequate as a proof**. Making it proof-grade (exact or interval
  arithmetic) is affordable at that node count and has not been done.
- All fibre and rank measurements are at `n = 16`, one prime, exhaustive. Extrapolation to `n = 256`
  is structural, not numerical.
- §4.1's identification of R300's functional rank with the window's Prony rank is argued term by term
  and matches every measurement, but **the bridge has not been written out**. That is a good first
  task: it is small, and everything in Half B leans on it.
- [Jo26]'s interleaving-stability is **unreviewed** and deliberately off the critical path.
- Citations throughout the campaign are flagged and largely unverified against sources.
- The `n^6` constant in Lemma X and the `≈80` bits above known structures are quoted from R297 and
  have not been re-derived since.

---

**If you do one thing:** write the §4.1 bridge, then attack **R1 at `w = 64`** using ternarity, the
`𝔮` factor and even parity — the three assets that no bound in 330 rounds has used, on the route
with 74 more bits of room than the one every instrument was built for.
