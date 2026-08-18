# THE PRIZE — ROUND 317 (brainstorm + computed): **312-D's open fence is closed, and it changes the ranking of every route** — the certified enumeration tree at the floor radius is measured exactly (`10, 84, 506` nodes at `h = 8, 16, 32`), the Gaussian-heuristic node model reproduces it (`34.4, 114.4, 482.8`, conservative by `3.4\times, 1.4\times, 1.05\times`, converging), and extrapolating with the GSA gives **`2^{28.63}` nodes at the prize scale on a BKZ-40 basis** — so the given-field certificate costs *minutes*, beating R312's classical MITM by `2^{37}` **and R316's Grover route by `2^{8.6}`, with no quantum computer**; plus `λ_1^2` **exact** at three levels (`17, 27, 38`), whose ratio to the Gaussian heuristic falls `1.508 → 1.408 → 1.097`, extrapolating to **`λ_1^2 ≈ 126` at `h = 128` against the threshold `16`** — a factor `7.9` of room, and a **correction to R170's `λ_1^2 ≈ 28`, which is the `h = 16` value and not the asymptote**; and, from re-reading `LANDING.md`, the strategic fact the campaign has been under-weighting: **the challenge is stated per-code (`δ^*_𝒞`, "Given `𝒞`…"), so the field is FIXED — and resolving it is two-sided, requiring an *attack* for all `δ > δ^*` as well as safety below, which is half the prize and where almost none of our work has gone**

**2026-08-18.** Instruction: brainstorm and continue in the most promising directions.

---

## 1. The brainstorm, ranked

Ten directions, ordered by (value × tractability). The top one was executed this round.

| # | direction | why | status |
|---|---|---|---|
| **1** | **Measure the certified-enumeration node count** — 312-D's open fence | it is the difference between "the certificate is a weekend" and "it isn't", and it was a *heuristic estimate* being quoted as a cost | **DONE, §3** |
| **2** | **The attack side of the two-sided requirement** | `LANDING.md` §1.1: resolving needs `ε_{mca}(𝒞,δ) > ε^*` for all `δ > δ^*`. **Half the prize.** Our campaign is ~entirely on safety | **the top open item** |
| 3 | proof-grade rigour for the enumerator (exact/interval GSO) | a floating-point certificate is not a proof; this is where Algorithm S's arithmetic-only nature still earns its keep | open |
| 4 | is `λ_1^2 > 16` provable for **all** admissible `p`? | the sharpest form of the selection problem — and §2 says the prize may not need it | open |
| 5 | unify `\ell_2`/Hamming (316-A) with char-0/char-`p` (281-B/C) | they look like the same dichotomy under two names | analytic, cheap |
| 6 | Lean formalisation of the given-field certificate | the campaign's original purpose; now that §3 makes it small, it is reachable | open |
| 7 | the Ideal Lattice Challenge A2 test of T4 | kills or confirms our one untested lever, against an external baseline | open |
| 8 | Q4: Lemma P replacing CDPR's rounding | small, concrete, publishable outside the prize | open |
| 9 | Q6: proximity gaps → magic-state distillation thresholds | genuinely new bridge, but an application not a proof | open |
| 10 | the Graham–Sloane `108.62`-bit realizability wall | the standing combinatorial obstruction; no new idea this round | parked |

---

## 2. The quantifier, read off `LANDING.md` — the field is **fixed**

> *"Given `𝒞 := RS[𝔽,ℒ,k]` … determine the largest `δ^*_𝒞 ∈ [0,1]` such that `ε_{mca}(𝒞,δ^*_𝒞) ≤ ε^*`."*

The subscript is the whole story: **`δ^*` is a function of the code**, so the field is a *given*, not a
universally quantified object. That vindicates 301-A ("given-field = one certified lattice
computation") and it means §3's cost **is** the cost of the safety half.

And the second half, which we have been under-weighting:

> *"Resolving is two-sided: one must specify `δ^*_𝒞` **and prove that for all `δ > δ^*_𝒞`, `ε_{mca}(𝒞,δ) > ε^*`.** An upper bound alone, or an attack alone, does not resolve the challenge."*

> **[CORRECTED IN ROUND 318 — 317-D IS WRONG.]** Both attack sides are already **PROVED**
> (`THE_ANSWERS.md` §3): `2^{243.66}` at rung 1 for the list challenge and `2^{251.67}` `t=2` sets
> for MCA, against an allowance of `2^{127}`, and the attack is monotone in `δ`. The claim below was
> asserted without checking `THE_ANSWERS.md`, which contained the refutation. What survives is only
> the reading of the challenge statement (two-sidedness; `δ^*_𝒞` per-code). See
> `notes/PRIZE_PROOF_ROUND318_20260818.md`.

> ### **317-D.** Half the prize is an **attack**. Every round from 111 to 316 has been on the safety side. The same three algorithms serve both halves — the fold-MITM, Grover with the norm oracle, and certified enumeration are all "search this set"; safety runs them to exhaustion, the attack runs them to first hit. **The instrument is built; it has only ever been pointed one way.**

---

## 3. The measurement — 312-D's fence, closed

`experiments/prize_round317_enum_nodecount_20260818.py`. The relation lattice at the design scaling
`\log_2 p = n = 2h` (floor `p^{2/h} = 16` at every level), reduced by an **exact all-integer LLL**
(de Weger / Cohen 2.6.7 — no floating point), then **full unpruned Fincke–Pohst**.

| `n` | `h` | `\log_2 p` | `λ_1^2` **exact** | `/16` | GH `λ_1^2` | meas/GH | **NODES** `(R^2\!=\!16)` | model |
|---|---|---|---|---|---|---|---|---|
| 16 | 8 | 16.000 | **17** | 1.062 | 11.3 | 1.508 | **10** | 34.4 |
| 32 | 16 | 32.000 | **27** | 1.688 | 19.2 | 1.408 | **84** | 114.4 |
| 64 | 32 | 64.000 | **38** | 2.375 | 34.6 | 1.097 | **506** | 482.8 |

`h = 8, 16` reproduce R311's LLL minima exactly (`17`, `27`); `h = 32` is new and now **exact**, not
an upper bound.

### 3.1 `λ_1^2` — and a correction to R170

The ratio measured/Gaussian-heuristic falls `1.508 → 1.408 → 1.097`. The algebraic floor binds at
small `h` (GH is *below* it at `h = 8`) and releases as `h` grows. Extrapolating:

| `h` | 8 | 16 | 32 | 64 | **128** |
|---|---|---|---|---|---|
| GH `λ_1^2` | 11.3 | 19.2 | 34.6 | 65.1 | **125.7** |
| measured | 17 | 27 | 38 | — | — |

> ### **317-A.** `λ_1^2 ≈ 126` at the prize scale, against the certificate's threshold of `16` — a factor `7.9` of room. And **R170's `λ_1^2 ≈ 28` is corrected**: `28` is the `h = 16` value, not the asymptote. THE_ALGORITHM's "random-lattice scale `≈118.6`" was the right number all along.

### 3.2 The node count — the result that matters

The Gaussian-heuristic node model
`\;\mathrm{nodes} ≈ \sum_i \mathrm{vol}(B_i(R))/\prod_{j>d-i}\|b^*_j\|\;`
reproduces the measurements conservatively and converging (`3.4\times, 1.4\times, 1.05\times`). Fed the
standard GSA `\|b^*_j\| = δ^{\,d-2j+1}\det^{1/d}` at `d = 128`, `\det = 2^{255}`, `R^2 = 16`:

| basis | `δ` | **certified nodes at `h = 128`** | worst level |
|---|---|---|---|
| LLL | 1.0219 | `2^{85.85}` | `i = 42` |
| BKZ-20 | 1.0128 | `2^{42.43}` | `i = 32` |
| **BKZ-40** | **1.0094** | **`2^{28.63}`** | `i = 26` |
| BKZ-60 | 1.0084 | `2^{24.99}` | `i = 24` |
| GH/HKZ | 1.0 | `2^{5.54}` | `i = 5` |

> **[RELABELLED IN ROUND 326.]** The `2^{28.63}` certificate at radius² `= 16` proves the
> **zero-relation** form (301-A / 288-A), which is what a given field needs for the density chain.
> It does **not** feed the terminal statement 287-B, whose theta mass sits at weight `≈64`;
> reaching that by enumeration costs `2^{64.70}`. See `notes/PRIZE_PROOF_ROUND326_20260818.md`.

> ### **317-B.** On a **BKZ-40** basis the certified emptiness proof at the prize scale is **`2^{28.63}` enumeration nodes** — minutes, with negligible memory. BKZ-40 in dimension 128 is routine. **312-D's "the tree is nearly empty" was right, and now it has a number.**

---

## 4. The cost ladder, re-ordered — 317-C

| route | time | memory | certified? |
|---|---|---|---|
| brute force ternary `w ≤ 16` | `2^{82.44}` | `O(1)` | yes |
| classical fold-MITM (R312) | `2^{66.05}` | **9 TB** | yes |
| Grover + norm oracle (R316) | `2^{37.22}` | poly | bounded-error |
| heuristic sieve (R311) | `2^{37.4}` | large | **no** |
| **BKZ-40 + certified enumeration (317)** | **`2^{28.63}`** | negligible | **yes** |

> ### **317-C.** The arc completes. **312-D**: geometry beats alphabet enumeration by `≈2^{30}` classically. **316-C**: Grover gives the alphabet its square root back, reaching parity. **317-C**: with proper BKZ preprocessing **geometry wins outright — and beats the quantum alphabet search by `2^{8.6}`, on a laptop.** The quantum route is no longer the frontier for this problem; the frontier is a BKZ run.

What survives of Algorithm S: it is still the only **arithmetic-only** route (no floating point, no
basis-quality assumption), which is what a machine-checked proof wants. That is now its whole job,
and direction #3 above is where it earns it.

---

## 5. What to do next

1. **Point the instrument at the attack side** (§2, 317-D). It is half the prize and it is untouched.
2. **Make the enumerator proof-grade** — interval or exact GSO — so `2^{28.63}` nodes become a
   certificate rather than a computation. With a tree that small, exact rational arithmetic is
   affordable outright, which removes the objection entirely.
3. **Run the real thing**: BKZ-40 on the actual `h = 128`, `p ≈ 2^{255}` relation lattice, then
   enumerate. This needs fplll/G6K, which is not installed here.

---

## Fences

- **317-B is an extrapolation.** The node model is validated only at `h ≤ 32`, where LLL is
  near-optimal; at `h = 128` the model's input is the *standard GSA*, which is approximate in the
  head and tail. The measured/model ratio was converging *downward* (`3.4 → 1.4 → 1.05`), so the
  extrapolation is more likely conservative than optimistic — but it has **not been measured at
  `h = 128`**, and until it is, `2^{28.63}` is a prediction.
- **317-A is heuristic.** The *proved* floor remains `λ_1^2 ≥ p^{2/h} = 15.83`. The certificate does
  not need `λ_1`; it needs the radius-4 ball to be empty, which is what §3.2 costs.
- The enumerator here uses **float64 GSO on the reduced basis**. For a small tree that is fine as a
  computation and **inadequate as a proof**; see direction #3.
- All of §3 is **one prime per level**. Evidence about the typical prime, a certificate about that
  prime.
- `h = 64` was still running at write-up and is not reported.
- No subagents, no workflows, no ledger claims.

**The prize is not proved.** But the safety half now has a cost with a number on it — `2^{28.63}`
enumeration nodes after a routine BKZ-40 — and the honest reading of the challenge statement says the
other half is an **attack** we have never attempted.
