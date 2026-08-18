# WHAT THIS SESSION GAVE THE PRIZE
### Rounds 303–325 plus PR #4, ledgered against the program

*(The last synthesis closed at round 302. This one opens at 303.)*

**2026-08-18.** Twenty-three rounds and one merged parallel session. Graded, with the negatives kept —
five results were **retracted or refuted this session, four of them mine**, and those did as much
work as the positives.

> ### The one-line state change. **Before:** the given-field certificate was a `2^{66}`-and-nine-terabytes computation, the residual was "3.83 bits with no route", and the all-words quantifier was an undifferentiated wall. **After:** the certificate is `2^{28.63}` enumeration nodes on a routine BKZ-40 basis, the `3.83` bits are proved to be a **hard ceiling equal to the allowance itself**, and the all-words quantifier has an exact condition, a measured mechanism, and **one named open stratum**.

---

## 0. Rounds 303–311 — the half of the session that set up the other half

The synthesis at 302 left one wall (the selection problem) and one route (the seam's low band).
Nine rounds turned that route into an algorithm, and every subsequent result in §2 stands on them.

| round | what it settled |
|---|---|
| **303** | The verification pass owed since R287, **done against the R111 note**: `W(k) = \binom{h-k}{(s-k)/2}`, the coset structure and `q` all check, and **Theorem 287-A is promoted from memory-file form to verified**. **303-A, the parity refinement**: only *even* weights enter the gate (`k ≡ s ≡ 0 \bmod 2`), so Open 287-B needs only the `𝔮`-divisible half, `\sum 2^{-w(ε)} ≤ 0.918`. And the **S4 audit**: the `+3.32`-bit vacuum residual is **route-specific and superseded** — it was the toll of the R216–272 route, which the R287–302 route never pays. The session traded a `3.32`-bit deficit for a seam question with `127` bits of average room |
| **304** | **304-A, the generator lemma**: a weight-`16` relation has `|N| ≤ 16^{64} = 2^{256} ≤ 4p`, so its ideal is `𝔭𝔮^{≤2}` — **every low-weight relation generates `𝔭`**, hence low-weight dirt can never move the answer, **uniformly in `p`**. Plus the three-band certificate split, tower-monotonicity of dirtiness, and four routes priced dead |
| **305** | `C_0` evaluated — and **R304's supporting route dies twice**: the height count is `≈2^{222.6}` (Northcott finite and astronomically useless — a `63`-dimensional unit lattice with regulator `2^{190}`), and the heuristic is refuted in two lines (cyclotomic units *do* preserve ternarity). But the evaluation exposed the real constraint: **Theorem 305-A** — a weight-`w` relation at an admissible prime is forced flat, `\sum_{t≠0}c_t^2 ≲ \ln2\,w^2Δ_w/64`, which is **`11.1` at `w=16` against a typical `256`**, with an exact crossover at `w = 26`. **The low band leaves arithmetic entirely** and becomes a `p`-free question about sparse ternary autocorrelation |
| **306** | The qubit factorisation: **the code is a one-qubit projector** (`ρ = 2^{-r}` ⟺ the top `r` frequency qubits are `|0\rangle`; the prize's four rates are the ladder `r = 1,2,3,4`, and `ρ = 1/2` is the **unique** rate at which code *and* dual are single-qubit projectors). The tensor structure is the **FFT's, not the group's** — the entangling gates are the twiddle factors — giving the sharpest statement of FRI: *the QFT circuit with every controlled-phase replaced by a random product phase, then a projective measurement of that qubit.* And the one-loop margin is a **symmetry-sector density of states**: `\binom{128}{64}/2^{128} = 1/\sqrt{64π} = 2^{-3.826}` exactly |
| **307** | **307-A**: bond dimension across a cut `= p^{\mathrm{rank}(Λ)}`, collapsing to `n^{\mathrm{rank}}` on the free structures — **the campaign's `8`-versus-`255` bits *is* the log of a bond dimension**, and bond dimension `=` **Prony rank**. Also 307-B (the rectangle decomposition is R264's two-pool Vandermonde — communication complexity, unnamed until now), 307-C (slice rank / Croot–Lev–Pach put on a live target), 307-D (**MDS codes attain the *maximum* trellis state complexity** while the free families attain the minimum) |
| **308** | **307-F was wrong and is withdrawn**: the seam's low band is a **Short-PIP** instance, which is quantum polynomial time (Biasse–Song + CDPR). The chain closes on the campaign's *own* results — R304's cofactor makes the instance principal, and **R305-A's flatness bound is literally CDPR's hypothesis** (`\|\mathrm{Log}(d)\|_2 ≈ 1.17`). **308-A**: three PIP calls decide weight `≤ 16` for a concrete `(p,α)`; and the quantum-feasible band coincides with the flatness band **because they are the same inequality** |
| **309** | The connective round: **the relation count *is* the Littlewood–Offord concentration function**, `N_{\mathrm{tern}} = 3^h\Pr[\sum ε_iα^i ≡ 0]`, with R282's formula its Fourier inversion — so **Esseen's inequality is the campaign's magnitude bound, and it is an *identity* exactly at fugacity `x ≤ 1/2`**. Pascal supplies the weights (`W(k{+}2)/W(k) → 1/4`), 303-A's parity refinement is Pascal mod 2, and **309-A**: flatness is why a hundred rounds of counting failed and one algorithm succeeds |
| **310** | **Algorithm F, run.** At the floor weight `w = 16` the best-found flatness is `246.17` bits against the `254` an admissible prime demands — **short by `7.8` bits**; the calibration independently re-derives `e^γ` from a search that knew nothing about it (`51.9` measured against `53.3` predicted). **But the band is `w = 16` alone** — at `w = 18,20,24` the required flatness is reachable, so `THE_ALGORITHM`'s "`w ≤ 25`" is **corrected to "`w = 16`"**. Two sub-results: the `𝔽_2` parity bound is **weak** (the pruning that motivated F's design fails), and the **minimum autocorrelation energy of sparse ternary sequences is exactly `w/2`**, measured exhaustively. And 305-A's fence repaired: the budget must carry the cross term |
| **311** | **Algorithm E, run** at model scale: **zero ternary relations** at `h = 8, 16`, exhaustively; the design scaling `\log_2 p = n = 2h` makes the floor `p^{2/h} = 16` at **every** level, so the question is literally the same at every scale; and **Algorithm S** designed — four levers generic SVP lacks. Its cost table was wrong by `2^{21}` and is corrected in 312 |

> **What 303–311 did for the program:** it moved the given-field question out of arithmetic
> (`303-A → 304-A → 305-A`), gave it two algorithms (`308-A` quantum, `310`/`311` classical), named
> the invariant that would recur for the rest of the session (`307-A`, Prony rank), and identified
> the two categories (`306` the QFT, `309` inverse LO) that rounds 312–325 then spent.

---

## 1. The frontier, as it now stands

| item | status after this session |
|---|---|
| attack sides, both challenges | **PROVED** — closed (318 §0; re-verified `2^{243.66}`, `2^{251.67}` vs allowance `2^{127}`) |
| safety, structured, almost all fields | **PROVED** unconditionally (Thm 143-A, `≤2^{-101.7}` exceptional) |
| safety, structured, **given** field | **costed at `2^{28.63}` nodes** (317-B); gap to *proof* is the enumerator's arithmetic |
| safety, **all words** | **[OPEN] — the only wall**, now with an exact condition (321-A) and one named stratum (323-D) |

---

## 2. What was gained

**2.1 The certificate became cheap — and the ladder reordered twice.**

| route | cost | memory | certified |
|---|---|---|---|
| classical fold-MITM (312) | `2^{66.05}` | 9 TB | yes |
| Grover + norm oracle (316) | `2^{37.22}` | poly | bounded-error |
| **BKZ-40 + unpruned enumeration (317-B)** | **`2^{28.63}`** | negligible | **yes** |

312-D said geometry beats alphabet enumeration by `2^{30}`; 316-C said Grover restores parity;
**317-C settles it — with real preprocessing, geometry wins outright and beats the quantum route by
`2^{8.6}`, on a laptop.** Algorithm S keeps one job: it is the **arithmetic-only** route (no floating
point, no basis-quality assumption), which is what a machine-checked proof wants.

**2.2 The margin has numbers, from two independent methods.**
`λ_1^2` measured **exactly** at `17, 27, 38` (`h = 8,16,32`) by all-integer LLL + full Fincke–Pohst;
ratio to the Gaussian heuristic falls `1.508 → 1.408 → 1.097`, extrapolating to **`≈126` against the
threshold `16`** — `7.9×` headroom. PR #4 reached `124.3` by a different route. **R170's
`λ_1^2 ≈ 28` is corrected** (it is the `h=16` value). And the counting margin is
`(3/4)^{128} = 2^{-53.12}` (312-B).

**2.3 The `3.83` bits are explained, and they are a wall, not a gap.**
`2^{127}/C(127,63) = 2^{3.8286}` against `\sqrt{πn/4} = 2^{3.8257}` — agreement to `0.003` bits, so
the residual **is** the whole-cube/middle-layer ratio, the Gaussian cost of antipodal symmetry
(318-A). And widening off the middle layer does not help: `\sum_j C(127,j) = 2^{127}` **exactly**, so

> **`ε^*|𝔽| = 2^{-128}\cdot2^{255} = 2^{127} = 2^{\#\text{free antipodal pairs}}`** — the prize's error
> target sits **exactly on the ceiling** of the rung-2 construction (318-B/C).

That is why three separate accountings (`3.83`, `3.32`, `2.85` bits) never closed: **there is nothing
on the other side.**

**2.4 The all-words quantifier acquired an exact condition.**
`c` agrees with `w` on `S` iff `\deg(w\bmod Z_S) < k`, iff `\deg(Z_Tw \bmod x^n-1) < k+n-s` for
`T = S^c`, giving (321-A, verified two ways):

> `|Λ(w)| = \#\{T : \sum_d(-1)^de_d(T)\,w_{(m-|T|+d)\bmod n} = 0,\ m = n-1..k+n-s\}`

— **the word enters only as `s-k` cyclic windows paired against the complement's symmetric-function
vector.** Corollaries: R125's `C(n,s)/n` family is the `μ_n`-valued **complement product**, a `ℤ/n`
condition costing `8` bits against `255` (320-B); its one-shot-ness is because only `e_{|T|}(T)` is a
product of roots of unity (320-C).

**2.5 The mechanism of large lists is identified — and most of it is trivial.**
A rank-`r` **Prony** top window makes the conditions a Vandermonde system forcing `μ_i^{-1} ∈ T`,
giving `C(n-r,|T|-r)` agreement sets and **exactly one codeword** — the word is at Hamming distance
`r` from the code. Confirmed at **seven ranks and both rungs, exactly** (323-A). With ratios outside
`μ_n`: **empty** (323-B). So:

> **322-C.** `\#\{\text{sets}\} = \sum_c\binom{|A_c|}{s}` while `|Λ(w)| = \#\{c : |A_c| ≥ s\}`. The
> section count is the **binomial transform** of the agreement-weight profile; the list is its
> **support**. Deep sections reward words *close to* the code — the opposite extreme from the prize.

**2.6 The char-0 / char-`p` split is visible in the data.** The `e_1`-fibre maximum at `n=16` is
`35 = C(7,4)` and `56 = C(8,5)` with the unpaired part `Q` invariant — exactly as the vanishing-sum
classification predicts — and the **only** deviation is `36` at `p = 1153`, precisely where
`3^8/p = 5.7` char-`p` relations are expected (320-D).

**2.7 The object is a public challenge instance.** 312-E read it from ePrint 2013/039; PR #4
**verified** it against downloaded files. The relation lattice *is* a TU Darmstadt Ideal Lattice
Challenge basis with `\det^{1/d}` turned down from `1024` to `3.978`, and the `I1` floor was checked
on **~24 000 foreign vectors, 0 violations**.

---

## 3. What was lost — and it is worth as much

| retracted / refuted | by |
|---|---|
| **R311's Algorithm-S cost table** — `2^{45.2}` was a block-list size; the certificate is `2^{66.5}`, the fold buys `2^{16.4}` not `2^{37}` | 312-C |
| **317-D**, "half the prize is an untouched attack" — both attack sides were already **PROVED**; asserted without checking `THE_ANSWERS.md` | 318 §0 |
| **Square-root cancellation** for the all-words bound — would have landed `1.19` bits under the allowance; refuted by our own rung-1 attack **by 118 bits** | 319 §2 |
| **319-A**, the `(e_1,e_2)` framing — the conditions live on the *complement*; measured gap a factor `20` | 320 §3 |
| **A rung-2 index prediction** — predicted `≈500`, measured `1` | 320 §3 |
| **321-C/D**, "maximal linear section bounds the list" — the deep section was `1001` sets and **one** codeword | 322-A |
| **The Prony-rank conjecture** (mine, proposed at the close of 322) — same section depth (`715`), opposite list size (`1` vs `715`) | 323-C |
| **T4, flatness-as-search-objective** — `\mathrm{corr}(Δ,\log\|v\|)=+0.011`, `6/6` losses, and `Δ` is scale-invariant so it could never order by length. **Algorithm S's four levers become three** | PR #4 |
| **R170's `λ_1^2 ≈ 28`** and the `e^γ` normalised-minimum reading (a `d<26` artefact) | 317-A, PR #4 |

---

## 4. The single open item, stated precisely

> **The all-words quantifier**, and inside it one stratum. The Vandermonde argument of 322-B forces
> degeneracy only when `\mathrm{rank}(u) ≤ s-k`. **Above that threshold the conditions become a
> genuine underdetermined constraint, honest lists appear (`2` sets `= 2` codewords, measured), and
> R125's family lives there.** Nothing is known about it.

Everything else is proved, conditionally proved with a named condition, or reduced to a computation
whose cost is now known.

**Next, in order:** (1) characterise the `r > s-k` stratum at `n = 16` exhaustively — it is small and
decidable; (2) make the enumerator **proof-grade** (exact or interval GSO — affordable outright at
`2^{28.63}` nodes); (3) run BKZ-40 on the real `h = 128`, `p ≈ 2^{255}` lattice (needs fplll, not
installed here); (4) Lean the certificate.

---

## Fences

- `317-B`'s `2^{28.63}` is a **GSA extrapolation**, validated only at `h ≤ 32`; the measured/model
  ratio converged downward (`3.4 → 1.4 → 1.05`), so it is more likely conservative than optimistic,
  but it has **not been measured at `h = 128`**.
- `317-A`'s `≈126` is heuristic; the **proved** floor remains `λ_1^2 ≥ p^{2/h} = 15.83`.
- `312-B`'s `(3/4)^h` is a heuristic count, not a bound.
- `318-B`'s ceiling bounds the **antipodal/cube** construction; other shapes are excluded only by
  281-B, and only in characteristic zero.
- All fibre measurements are `n = 16`; the extrapolation to `n = 256` is structural, not numerical.
- Every ternary-emptiness statement is about **one prime**. The prize fixes the field (`δ^*_𝒞` is
  per-code, 317-D's one surviving observation), so this is the right quantifier — but each run
  certifies one instance.
- The enumerator uses float64 GSO on the reduced basis: fine as a computation, **inadequate as a
  proof**.

---

## Appendix — every commit since the last synthesis

`d8b1e406` (SYNTHESIS 273–302) `..` `HEAD`. **31 commits**, all `2026-08-18`. Listed so the coverage
above is checkable rather than asserted.

| commit | role |
|---|---|
| `4b7a78d1` | **R303** — R287 verification pass; 303-A parity refinement; the S4 audit |
| `15099679` | *`pq halts 2` — user-authored: `INSIGHTS.md` additions and `The Markov correction.txt`* |
| `c4795095` | **`INSIGHTS.md`** — the campaign's understanding distilled: 27 insights in five groups, each with evidence and consequence. Successor to `INTUITIONS.md` |
| `df8f5c20` | **R304** — seven directions at the selection problem; 304-A the generator lemma |
| `39d958ea` | **R305** — `C_0` evaluated; the route dies twice; **Theorem 305-A** (flatness forced) |
| `17484694` | *`pq halts 3` — user-authored: `The Markov correction.txt`* |
| `9eabf80d` | **R306** — the qubit factorisation: the code is a one-qubit projector; FRI as a de-entangled QFT |
| `1dea720f` | **R307** — what it is *for*: **307-A bond dimension = Prony rank**, plus 307-B/C/D |
| `f5c49a59` | **R308** — 307-F withdrawn; Short-PIP; 308-A; Lemma P |
| `212d928d` | **R309** — LO, Pascal and flatness are one object; Esseen as an identity at `x ≤ 1/2` |
| `d84ca347` | **`THE_ALGORITHM.md`** — the given-field certificate **specified**: Algorithms E, F, P, one uniqueness lemma, and why all three stop at `w ≈ 25` (later corrected to `w = 16`, then re-costed in 317) |
| `293c1f74` | **R310** — Algorithm F **run**: `w = 16` short by `7.8` bits; the band is `w = 16` alone; `𝔽_2` parity void; min autocorrelation energy `= w/2`; 305-A's fence repaired |
| `20361aa7` | **R311** — Algorithm E **run**: zero ternary relations at `h = 8,16`; **Algorithm S** designed |
| `03ed7e98` | **R312** — the fold lever runs; `h = 32` settled; the cost table corrected by `2^{21}`; **312-E** the challenge identity. Adds `LATTICE_TRANSFER.md`, `LATTICE_CHALLENGE_ATTEMPT.md` |
| `d7612c03` | **R313** — `CRYPTANALYTIC_REACH.md`: not an alternative to Shor; RSA untouched |
| `679925a2` | **R314** — bond dimension `=` the **odd part** of the period; `N=15` demos are product states |
| `edbe493d`, `e218c3b1`, `671db2b3`, `1b907263` | **PR #4** (parallel session, merged): the **Fiber Lemma proved** and generalised off radix 2; RS states at bond dimension `\deg+1`; the challenge's A1–A3; **T4 refuted**; `λ_1^2 = 124.3` and the `e^γ` correction |
| `0b45ce8b` | **R315** — the findings adjusted for factoring: our lattice **is** NFS's polyselect lattice, and buys `0.00` bits; the sign is wrong |
| `6d779ea4` | **R316** — `QUANTUM_DIRECTIONS.md`: three primitives, six proposals; **316-A** `\ell_2` vs Hamming |
| `62b99f50` | **R317** — 312-D's fence closed: `λ_1^2` exact at three levels; **`2^{28.63}` certified nodes** |
| `29b9c966` | **R318** — **correction**: both attack sides already PROVED; the rung-2 ceiling **is** the allowance |
| `8151750d` | **R319** — all-words as a max-fibre problem; fibres are vanishing sums; square-root cancellation refuted |
| `a83d5cab` | **R320** — R125's family derived (the complement product); 319-A retracted; a rung-2 prediction refuted |
| `cc0bb8e4` | **R321** — the residual condition **derived correctly and verified**; the linear-section reframing |
| `2dc5c566` | **R322** — **correction**: deep sections are degenerate (`1001` sets, one codeword); the Prony mechanism |
| `863731bf` | **R323** — the Prony-rank conjecture **refuted by its own experiment** |
| `fe7d8fc1` | **R324** — PR #4 reviewed and merged; one label corrected; `λ_1^2` corroborated from two methods |
| `e81132c7` | **R325** — `TWO_IDENTIFICATIONS.md`: what the QFT and inverse-LO identifications bought and cost |
| `401c68f0` | this synthesis, in two files |

**Documents produced this session** (beyond round notes): `INSIGHTS.md`, `THE_ALGORITHM.md`,
`LATTICE_TRANSFER.md`, `LATTICE_CHALLENGE_ATTEMPT.md`, `CRYPTANALYTIC_REACH.md`,
`FACTORING_ADJUSTED.md`, `QFT_AND_FACTORING.md`, `QUANTUM_DIRECTIONS.md`, `TWO_IDENTIFICATIONS.md`,
and — from the merged PR — `QUANTUM_ALGOS.md`, `IDEAL_LATTICE_CHALLENGE.md`,
`SYNTHESIS_QUANTUM_ALGOS_20260818.md`.

**Experiments produced**: rounds 310 (three), 311 (two), 312, 314, 315, 317, 319, 323, plus PR #4's
four. All committed under `experiments/`.

**Two commits are the user's own** (`15099679`, `17484694`: `The Markov correction.txt` and
`INSIGHTS.md` additions) and are recorded here for completeness, not claimed.

---

**The prize is not proved.**
