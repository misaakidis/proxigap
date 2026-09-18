# The one open problem underneath both halves, and the conjecture I would bet on

*2026-09-16. Harness `experiments/ns1003ei_depthladder.py` (2 s, `PASS L1 … L5`). Scratch runs
`climb.py → climb.log`, `law.py → law.log`.*

---

## 1. The problem, in the most elementary terms I can state it

Let `h = 2^k`, `ζ = ζ_{2h}`, `π = 1 − ζ`, `v(2) = h`. The object every section of this campaign is
really about is a **sum of `2h`-th roots of unity with multiplicities** — a vector
`N : ℤ/2h → ℤ_{≥0}` and the element `x = Σ_c N_c ζ^c ∈ ℤ[ζ_{2h}]`.

> **The problem: compute, or bound above, `v(x)`.**

The state of that problem is lopsided, and the lopsidedness is the whole difficulty:

- **`v(x) = ∞` is completely solved.** Lam–Leung at `p = 2`: `Σ_c N_c ζ^c = 0` **iff**
  `N_c = N_{c+h}` for every `c`. The relation module of the `2^{k+1}`-th roots of unity is spanned
  by `ζ^c + ζ^{c+h}`, so the only relations are the antipodal ones. Vanishing is a clean
  combinatorial condition on `N`.
- **Every finite threshold is open.** There is no known combinatorial criterion for
  `v(Σ_c N_c ζ^c) ≥ m`, for any `m`. Not for `m = h` (is `x` even?), not for `m = 3h` (is `x`
  divisible by 8?).

That missing statement — call it a **quantitative Lam–Leung** — is the one open problem, and it is
the same one on both sides of the campaign.

---

## 2. Why it is the same problem on both sides

Write `e_j(T) = Σ_{y<h} D_y ζ^y` in the ℤ-basis `1, ζ, …, ζ^{h−1}`. Since `(2) = π^h`:

> `v(e_j(T)) < r·h`  ⟺  `D ≢ 0 (mod 2^r)`.

So the two halves are two rungs of one ladder (harness L1):

| | what it needs | rung |
|---|---|---|
| **(K1) / the prize** | `e_j(T) ≠ 0` for fold-injective `T` | `D ≢ 0` — the `r = ∞` rung |
| **Crystalline** | `8 ∤ e_j(T)` for every section (§85(b), `:1988`) | `D ≢ 0 (mod 8)` — the `r = 3` rung |

Same object, same inequality, **same direction** — an *upper* bound on a 2-adic valuation. That
direction is exactly where the classical machinery does not go: Stickelberger, Ax–Katz, McEliece,
Adolphson–Sperber, Newton polygons, the Coleman/Iwasawa tower all bound valuations **from below**.
This is why route after route in this campaign has had the wrong shape, and it is the single
sentence I would give someone picking the problem up.

Two structural facts from this session say why no *place* of `K` can supply the bound either:

- at the hardest configuration — the central pair of an odd-size set — the two adjacent records are
  conjugate up to a unit, so they have **equal valuation at the ramified prime, equal absolute
  value at every archimedean place, and equal energy** (`INDUCTION_REFLECTION_20260915.md` §3,
  `GALERKIN_ENERGY_GATE_20260915.md` §5);
- the residue field is `𝔽_2`, so whenever two terms tie in valuation their leading digits *always*
  cancel. Depth is a **carry-propagation** problem, not a leading-term problem.

---

## 3. What the depth actually does — measured

The maximum of `v(e_j(T))` over fold-injective `T` and all layers (L3; exhaustive at `h = 4, 8`,
then greedy single-flip climb on `V = ℤ/h ∖ {0, h/2}`, `j = h/2 − 1`, the family where every
maximum found so far lives — at `h = 8` the exhaustive argmax **is** a wall set):

| `h` | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| `max v` | 3 | 8 | 24 | 64 | 160 | ≥ 324 |
| `max v / h` | 0.750 | 1.000 | 1.500 | 2.000 | 2.500 | ≥ 2.531 |
| depth `⌊v/h⌋` | 0 | 1 | 1 | 2 | 2 | 2 |
| **`3h − max v`** | **9** | **16** | **24** | **32** | **32** | **60** |

- the low rungs are genuinely **false**: `mod 2` fails at `h = 8`, `mod 4` fails at `h = 32`;
- depth **3 has never been seen**, at any conductor, on any family;
- the slack to `3h` **grows**.

> ~~`[X]` The first four points fit `v_max = h(k−1)/2 = (h/2)(log₂h − 1)` **exactly** — 8, 24, 64,
> 160. That law predicts `384` at `h = 128`, i.e. depth 3, and would have made the depth grow like
> `log h`. The measured value is `324`. **Refuted**, and recorded rather than deleted. Four points
> and a perfect fit are not evidence.~~
>
> **`[X]` THE RETRACTION ABOVE IS ITSELF WRONG — withdrawn 2026-09-18.** The law's prediction of
> `384` at `h = 128` is **correct**: `notes/THE_TOWER_AND_THE_SATURATING_DESCENT_20260918.md`
> exhibits a pair-free `T` on this very family with `v(e_{63}(T)) = 384` exactly (it is §106(d)'s
> witness, `PRIZE_PROOF_NS1003_20260907.md:2576`, which also refuted `(DEPTH2)`). The `324` that
> "refuted" the law was a **one-start greedy climb**, i.e. a lower bound — as §3a concedes at `:93`
> — and it missed the maximum by `60`. **The trunk law `h(k−1)/2` stands for `k = 3 … 7`.**
>
> What §3a got right is untouched: the law does **not** resume at `k = 8`. There it would give
> `896`, and the measured value on the family is `820`. What takes over is a second, **residual**
> branch `13h/4 − 12`, exact at `h = 256, 512, 1024` and predicted-then-confirmed at `h = 2048`
> (`6644`). So the family's law is `v = min(h(k−1)/2,\ 13h/4 − 12)`, and §3's worry that the depth
> would *"grow like `log h`"* is answered: the trunk would, the residual caps it at `13/4`.
>
> The same run also shows §84's `5h/2 − 6` is the **ground state** for `h ≥ 64` (154 at `h = 64`,
> 314 at `h = 128`, both exactly `5h/2 − 6`), while the maximum over sections reaches `5h/2` at
> `h = 64` and **exceeds** it at `h = 128` (`324 > 320`). So `(K1++)` is refuted a second time, at
> a second conductor.

---

## 3a. Settled the next day: the `log h` law does not resume `[T]`

*Harness `experiments/ns1003ek_depth256.py` (7 s, `PASS K1 … K5`); scratch `big.py → big.log`,
`ground.py → ground.log`.*

§3's `[X]` left one thing genuinely open: four of five points lay on `h(k−1)/2`, and the single
`k = 7` point that broke it was a one-start greedy lower bound. If the law resumed at `k = 8` it
would give `896 = 3.5h` and **kill (DEPTH2) and (ZOS) outright**. That was the real risk, and it is
now tested.

**The tool that made it possible.** Exact arithmetic put `k ≥ 8` out of reach — one evaluation of
the middle record on 254 points cost minutes. Packing `ℤ[ζ_{2h}]/2^5` into a single Python integer,
**one 8-bit lane per coefficient**, makes multiplication by `ζ^e` a shift, a mask and a lane-wise
negation: `O(1)` big-integer operations instead of `O(h)`. A lane holds a value `< 32`, so a
lane-wise add (`≤ 62`) never carries into the next lane once masked, and the valuation is exact
whenever `v < 5h` — which covers both `3h` and the `3.5h` alternative. Verified coefficient-wise and
valuation-wise against the reference implementation at `h = 4, 8, 16, 32` before use (K1). The
speed-up is about `300×`: the `h = 256` ground state went from minutes to `0.1 s`.

**The ground state is `5h/2 − 6`, three conductors further than it was known.**

| `h` | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|
| `v` | 154 | 314 | **634** | **1274** | **2554** |
| `v/h` | 2.40625 | 2.45312 | 2.47656 | 2.48828 | 2.49414 |

Exactly `5h/2 − 6` in every row — so `v/h = 5/2 − 6/h`, rising monotonically toward `5/2` and never
reaching it. (At `h = 32` the formula does not yet apply: 64 against 74.)

**And the maximum over sections does not grow.** Multi-start climb, 4 starts (ground + 3 random),
2 full flip rounds:

| `k` | 6 | 7 | **8** |
|---|---|---|---|
| `v_max` | 160 | 324 | **644** |
| `v_max/h` | 2.5000 | 2.5312 | **2.5156** |
| `v_max − 5h/2` | 0 | +4 | **+4** |
| **`3h − v_max`** | 32 | 60 | **124** |
| the `log h` law predicted | 160 | 384 | **896** |

> `[X]` **`v_max = h(k−1)/2` is dead.** 644 against 896 is not a near miss. With it dies the reading
> that record depth grows like `log h`. The excess over `5h/2` is a **constant** (0, +4, +4) and the
> slack to `3h` grows linearly.

`k = 6` and `k = 7` reproduce the earlier exact-arithmetic values 160 and 324 exactly — an
independent check on the packed ring.

`k = 10` completes the row: ground `2554 = 5h/2 − 6`, best `2564 = 2.5039h`, excess `+4`,
`3h − v_max = 508`. The excess over `5h/2` across `k = 6…10` is `0, +4, +4, +4, +4` — constant.

**What this does and does not settle.** It removes the one concrete alternative that would have
killed the conjecture, and it is the strongest evidence for (DEPTH2) there is. It does **not** make
it a theorem, and one of the caveats has since bitten — see §3b.

### 3b `[X]` The wall family is *not* the global argmax, and that weakens §3a

§3a's numbers are all climbs on the **wall** family `V = ℤ/h ∖ \{0, h/2\}`, justified by `h = 8`,
where the exhaustive argmax is a wall set. An exhaustive scan at `h = 16` — **all 14 348 906**
fold-injective `T` containing 0 (translation is WLOG), every layer, 2 673 s, scratch
`a2.py → a2.log` — says that justification does not survive:

| `h` | global max `v` | `v/h` | the **wall** family reaches | argmax |
|---|---|---|---|---|
| 8 | 8 | 1.000 | 8 | a wall set, `\|T\| = 6` |
| **16** | **30** | **1.875** | **24** (`= 1.500h`) | **not a wall**: `\|T\| = 10`, fold `= ℤ/16 ∖ \{4,9,11,12,13,15\}` |

So at `h = 16` the wall family sits **25 % below** the true maximum. Every `v_max` in §3a is
therefore a lower bound for a family that is **provably not optimal**, and §3a's slack column
(32, 60, 124, 252, 508) is **optimistic**. The honest reading of §3a is weaker than it was written,
and that is this note's correction to itself.

Two things soften it, and neither rescues the framing:

1. **(DEPTH2) is now verified exhaustively at `h = 16`** — `30 < 48 = 3h`, over 14.3 million sets
   and every layer. That is far stronger evidence than any climb, and it is new.
2. The `h = 16` argmax has visible structure — an **antipodal pair at distance `h/2`** plus an
   **arithmetic progression of odd terms, step 2**. Scanning that generalised family at `h = 32`
   reaches 64, **exactly the wall value**, not above it (scratch `fam.py → fam.log`). So the `h = 16`
   excess does not obviously persist.

A joint greedy climb over fold, section and layer does *worse* than the wall climbs (24, 50, 63 at
`h = 16, 32, 64` against 24, 64, 160) — greedy gets stuck, so it is not a substitute. **The true
global maximum at `h ≥ 32` is unknown.**

### 3c The direct (DEPTH2) sweep, complete `[T]` + `[M]`

Scratch `q1sweep.py` hunts the statement itself: a fold-injective `T` and a layer `j` with
`e_j(T) ≠ 0` and `8 \mid e_j(T)`.

| `h` | scan | sets | layers | max `v` | `3h` | kills |
|---|---|---|---|---|---|---|
| 8 | exhaustive | 2 186 | 10 206 | 8 | 24 | **none** |
| 16 | **exhaustive** | 14 348 906 | 143 489 070 | 30 | 48 | **none** |
| 32 | random | 40 000 | 639 026 | 64 | 96 | **none** |
| 64 | random | 6 000 | 190 788 | 106 | 192 | **none** |

No counterexample anywhere — 143 million layers exhaustively at `h = 16`.

> `[X]` **One reading of the `h = 32` row was wrong and is withdrawn.** Random sampling at `h = 32`
> happens to reach 64, exactly the wall-family value, and I reported that as support that the wall
> climbs are not under-estimating at `h ≥ 32`. The `h = 64` row refutes it: random sampling reaches
> only 106 there against the wall climb's 160. Random sampling simply does not find the extremes,
> so the `h = 32` agreement was a coincidence, not evidence. §3b's conclusion is unchanged — the
> true global maximum at `h ≥ 32` is unknown.

---

## 4. The conjecture — `[X]` REFUTED

> `[X]` **REFUTED 2026-09-17.** (DEPTH2) is FALSE: at `h = 128`, the antipodal wall fold
> `V = [0,128) ∖ \{0,64\}` and the section flipping `\{16,48\}` and every odd point of
> `[64,128)` — the witness named at `PRIZE_PROOF_NS1003_20260907.md:2576` §106(d) — is
> pair-free with `e_63(T) ≠ 0` and `v(e_63(T)) = 384 = 3h` **exactly**, so `8 \mid e_63(T)`.
> Verified two independent ways in `notes/DEPTH2_IS_FALSE_20260917.md` (harness
> `experiments/ns1003ft_depth2.py`). `(K1)` is untouched — the record is nonzero.

*The section is kept verbatim below, as the record of what was believed and why.*


> ### (DEPTH2)
> For every `k ≥ 3`, every fold-injective `T ⊂ ℤ/2^{k+1}` and every `0 < j < |T|`,
> ### `v(e_j(T)) < 3h`  —  equivalently  `8 ∤ e_j(T)`  —  equivalently the coefficient vector of `e_j(T)` is not `0 mod 8`.
> **The depth of a record is bounded by an absolute constant, independent of the conductor.**

**Why this one.**

1. **It is exactly crystalline's requirement, with no slack** — §85(b) needs precisely `8 ∤ e_j(T)`.
2. **It implies (K1) outright** — finite depth ⟹ nonzero — so one statement carries both halves.
3. **It is the weakest rung that survives the refutations.** `mod 2` and `mod 4` are false (§3);
   §84's `(K1++)` ceiling `5h/2 − 6` is refuted twice; my own `h(k−1)/2` is refuted. `mod 8` is the
   first rung nothing has knocked over.
4. **The evidence is monotone in the right direction** — the slack `3h − v_max` grows
   (9, 16, 24, 32, 32, ≥60) rather than closing.
5. **It is not idle: §93 already reduces it to one `𝔽_2` condition.** For a fold `V ⊆ ℤ/h` and a
   layer `j`, the band record obeys
   `b(ε) ≡ c_∅ − 2Σ_v ε_v c_v + 4Σ_{v<v'} ε_v ε_{v'} c_{vv'} (mod 8)` — **order-three flips carry
   8, so depth 3 is unreachable by flips** (§93(b), `[P]`) — and with
   `β_v = (r_0(c_v)/2, r_1(c_v)/2) mod 2`, `W = span\{β_v\}`, `γ = (r_0(c_∅)/4, r_1(c_∅)/4) mod 2`:
   **`γ ∉ W` ⟹ depth ≤ 2 for all `2^{|V|}` sections** (§93(c), `[P]`). §85 is the case `W = 0`; at
   conductor 1024, where §85's hypothesis fails, `W = \{0,(1,1)\} ∌ γ = (0,1)` and it still holds.
   So **(DEPTH2) is the conjecture that `γ ∉ W`** — or that the residual `γ ∈ W` fibre is still
   saved by `(r_2, r_3)` — **for every fold and every layer.** That is a statement in two-bit
   linear algebra over `𝔽_2`, per stratum, not an unreachable valuation estimate.

**What would falsify it.** One fold-injective `T` and one layer `j` with `8 | e_j(T)`. The place to
look is `V = ℤ/h ∖ {0, h/2}` at `k ≥ 8` — every maximum so far sits there, and `h = 128`'s 324 is a
greedy lower bound, not a global maximum. A `γ ∈ W` stratum with the quadratic part also vanishing
would do it.

**What a proof needs.** The quantitative Lam–Leung at threshold `3h`: a combinatorial criterion on
`N` for `8 | Σ_c N_c ζ^c`. §89's generalised cancellation rule
(`v(Σ a_t) = min_k (k + h·v₂(c_k))`, `c_k = #\{t : d_k(a_t) = 1\}`) is the closest thing in the
repo, and §93(b) is the closest thing to a proof — it already kills depth 3 *among the flips of a
fixed fold*. What is missing is the ground term `c_∅`.

---

## 5. Honest bounds on all of this

- `[X]` **(DEPTH2) is REFUTED** (2026-09-17), see the banner at §4. The line below stated its
  status before that, and reads correctly as the reason the refutation was missed: the sweep
  never went past `h = 64`, and the witness lives at `h = 128`.
- (DEPTH2) is `[C]`. It is exhaustive only at `h = 4, 8`; `h = 16 … 1024` are greedy climbs on one
  family, i.e. **lower bounds on the maximum**, not maxima. §3a extends the table to `k = 10` and
  refutes the one alternative that would have killed it, but changes nothing about that status.
- §3's table would be strengthened most cheaply by an exhaustive scan at `h = 16` over all sizes,
  and by climbs from several starts at `h = 256, 512`.
- **`[X]` The generalisation of (DEPTH2) to all DFT minors, banked later the same day as (ZOS)
  (`notes/ONE_CONJECTURE_ZERO_OR_SHALLOW_20260916.md`), is REFUTED** — a pair-free `S` at `h = 16`
  has a nonzero `5 × 5` minor divisible by 8. **(DEPTH2) itself, the `Q = 1` case stated here, is
  untouched**: every kill is at `Q ≥ 2`.
- **(DEPTH2) would not by itself prove prize safety.** `THE_OCTAVE_CHAIN.md` Finding 1 (`:1566`):
  the safety half also needs S1c, S1e, **S2 (general lines — unowned)**, S3, S4. It would prove
  (K1) and crystalline's depth statement, which is two of the inputs, not the theorem.
- The protocol claim still owes the assert that S074's compile goes through verbatim at depth `k`
  (`notes/PRIZE_PROOF_O026_20260902.md:3796-3799`).

## Fence

§2's equivalence `v(x) < r·h ⟺ D ≢ 0 (mod 2^r)` is proved and uses only `(2) = π^h`. Lam–Leung at
`p = 2` is proved. §3 is `[T]` at `h = 4, 8` and `[M]` above that. §4 is `[C]`; its §93 reduction is
`[P]` and is quoted from `notes/PRIZE_PROOF_NS1003_20260907.md` §93(b)(c).

**The prize is not proved.**
