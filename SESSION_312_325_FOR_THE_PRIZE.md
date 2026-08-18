# WHAT THIS SESSION GAVE THE PRIZE
### Rounds 312–325 plus PR #4, ledgered against the program

**2026-08-18.** Fourteen rounds and one merged parallel session. Graded, with the negatives kept —
five results were **retracted or refuted this session, four of them mine**, and those did as much
work as the positives.

> ### The one-line state change. **Before:** the given-field certificate was a `2^{66}`-and-nine-terabytes computation, the residual was "3.83 bits with no route", and the all-words quantifier was an undifferentiated wall. **After:** the certificate is `2^{28.63}` enumeration nodes on a routine BKZ-40 basis, the `3.83` bits are proved to be a **hard ceiling equal to the allowance itself**, and the all-words quantifier has an exact condition, a measured mechanism, and **one named open stratum**.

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

**The prize is not proved.**
