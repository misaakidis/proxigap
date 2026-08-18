# SYNTHESIS — QUANTUM_ALGOS ROUND 1 (2026-08-18): the session that proved one thing and retracted three

**Scope.** One session, two threads, run against the instruction *"explore how our findings can be
used for new and for improving quantum algorithms — cryptography, lattice problems, or more broadly;
attempt public challenges and report once you have a successful challenge result."* Delivered:
[`QUANTUM_ALGOS.md`](QUANTUM_ALGOS.md), [`IDEAL_LATTICE_CHALLENGE.md`](IDEAL_LATTICE_CHALLENGE.md),
[`notes/QUANTUM_ALGOS_ROUND1_20260818.md`](notes/QUANTUM_ALGOS_ROUND1_20260818.md), four experiments
(`experiments/quantum_algos_*`), and two data files. Regime: computational, with live network access
to `latticechallenge.org` for the second half. Naming: this session opens the **QUANTUM_ALGOS**
series, replacing the `PRIZE ROUND n` numbering at the user's instruction. **The prize is not
proved, and this session did not work on it.**

---

## 0. WHERE THE PRIZE STANDS AFTER THIS SESSION

**Unchanged.** The three open kernels — line-decoding numerator above Johnson, lists on a fixed
agreement set `S`, `Λ_max` in the interior of the reserve band — were not touched. No progress on
`ε_mca`. Everything below sits on the **given-field certificate** track or outside the prize
entirely.

The net effect on the prize program is **one lever removed and one constant corrected**:

| | before | after |
|---|---|---|
| Algorithm S levers | four (norm window, fold, log-unit CVP, **flatness climb**) | **three** — the flatness climb is refuted |
| `λ₁²` at `h = 128` (Gaussian heuristic) | contested: `≈124` (§2 of the challenge note) vs `→ e^γ = 1.78` (§A3, from R311) | **`124.3`**; the `e^γ` reading is a `d < 26` artefact |
| normalised minimum `λ₁²/det^{2/d}` at `h = 128` | read as `→ e^γ = 1.78` | **`7.85`** — the same number as the headroom row below, since `det^{2/d} = 15.83 ≈ 16` |
| headroom above the prize target `‖v‖² = 16` | read as `1.8×` | **`7.8×`** |
| I1 floor `‖v‖² ≥ det^{2/d}` | proved, checked internally | proved, **checked on ~24 000 foreign vectors**, 0 violations |
| the relation lattice | believed to be a Darmstadt instance (read from a PDF) | **verified** to be one, on downloaded files |

The corrected constant matters in the encouraging direction: the true minimum sits far above what the
certificate must exclude, so the whole difficulty is in *proving* the gap, not in the gap being thin.

---

## 1. THE ARC THAT WAS BUILT (quantum)

The previous round left a measured rank law for Shor's post-measurement state over `Z_{2^v}` —
radix 2, `v ≤ 12`, `r ≤ 39`, no proof. This session generalised and proved it.

- **QA-1, the Fiber Lemma (proved).** For `|ψ⟩ ∼ Σ_{j<N, j≡j₀ (r)}|j⟩` and a cut at place value `L`,
  the Schmidt rank equals the number of **distinct nonempty fibers** `F_b = {a < H : aL+b ≡ j₀ (r)}`.
  Proof in three lines: with `g = gcd(L,r)` each nonempty fiber is an arithmetic progression of
  difference `r/g`, so two fibers are equal or **disjoint**, and disjoint 0/1 vectors are orthogonal.
  Closed form `rank = min(H, L/(gh), s/h, S)`, `s = r/g`, `h = gcd(L/g, s)`.
  **12036/12036** cuts verified by exact SVD across radices 2, 3, 5, 6 and three mixed.
- **QA-2, the maximum over cuts.** Per cut the free part is exactly `gcd(r, L)`; the exact maximum is
  `max_L min(H, L/(gh), s/h, S)`, **295/295**.
- **QA-3, the keepable sentence.** `r | L ⇒ rank 1`. Hence:
  > **The entanglement of quantum period finding is exactly the Pohlig–Hellman residue of the
  > period.** Where the classical reduction works there is nothing to entangle; where it fails, the
  > entanglement *is* the failure, and the lemma measures it.
- **QA-4, the no-go that points the right way.** `f(ω^j) = Σ_{i≤deg} f_i (ω^i)^j` is an exponential
  sum of `deg+1` frequencies, so a Reed–Solomon codeword state has Schmidt rank `≤ deg+1` at every
  place-value cut (**216/216**; exact at `min(2^k, 2^{v−k}, #freqs mod 2^k)` for spread support,
  64/64). An FRI/STARK codeword state is an MPS of bond dimension `deg+1`, simulable in `O(v·deg²)`.
  > **The prize's own low-degree regime is closed to quantum advantage** — the correct direction for
  > a soundness result: the protocol is classical because its states are.

  Recorded honestly: the classical statement underneath (reshaping an RS evaluation vector gives rank
  `≤ deg+1`) is R307-A's trellis/tensor view. QA-4 proves and sharpens it; it is **not a new route**.

---

## 2. THE ARC THAT WAS RUN (the challenge)

Round 312 designed experiments A1/A2/A3 and recommended **not entering**. All three were run.

- **A1 closed.** The challenge basis *is* the campaign's relation lattice: `B[i][0] = −αⁱ mod det`,
  `B[i][i] = 1`, `Φ_n(α) ≡ 0 (mod det)`, `ord(α) = n` — TRUE on every downloaded file, `d = 52 … 196`.
- **The threshold model is theirs.** 0 of 100 posted SVP entries and 0 of 202 posted Approx-SVP
  entries lie above the bars computed here from the paper's formulas.
- **A3, the measurement that changed the picture.** The bar is **per instance** and the rules permit
  any seed, so the object is the *distribution* of `λ₁/GH`. Swept 721 generated instances:
  51 % / 52 % / 32 % / 4 % clear the SVP bar at `d = 52 (idx 53) / 52 (idx 106) / 58 / 70`.
- **The result.** Verified sub-bar vectors in the three dimensions the SVP hall leaves empty:
  `d=52` **1829.73** (0.9846 GH), `d=58` **1928.86**, `d=70` **2100.56**, each confirmed in-lattice by
  exact integer arithmetic. Plus `d = 196, 198, 204` under the Approx-SVP bar from **one LLL run on
  the official seed-0 file**, no selection at all. **Nothing submitted**, at the user's instruction.
- **A2 killed T4** — see §3.
- **The ceiling, measured.** Asked whether the top dimension was attackable, the answer is no and now
  quantitative: `d = 1020` needs **BKZ-90–100 in dimension 1020**, LLL wall-clock fits `d^{6.1}`
  (**17 days** there), and LLL quality overshoots the bar by **1.9 × 10⁶**. The LLL-only frontier is
  `d ≈ 266`, bracketed by measurement (`d=256` clears 1.18×, `d=300` misses 1.66×). The index-2
  subfield shortcut is marginal at the floor and dead in practice (`GH(512) ≈ 5.5 × 10⁶` against a
  bar of `1.05 × 10⁶`).

---

## 3. THE CORRECTIONS (six; three of them to prior rounds, two to this one)

1. **T4 refuted.** Scoring by the AM–GM defect loses **6/6** to scoring by length (2.8×–6.1× longer);
   `corr(Δ, log‖v‖) = +0.011` against `corr(ι, log‖v‖) = +0.979`; variance sd 6.2 bits in `Δ` against
   30.4 in the norm index. Mechanism: **`Δ` is scale-invariant**, so it never could have ordered by
   length. Retracted as a search objective (`LATTICE_TRANSFER.md` §5 bullet 2; Algorithm S lever 4).
   **Not** retracted: the BDD/LWE *distinguisher* claim, and Algorithm F, which maximises `log|N|` and
   is a filter rather than a length score.
2. **R311's `e^γ` reading corrected.** `λ₁²/det^{2/d} = (λ₁/GH)²·Γ(d/2+1)^{2/d}/π`; the second factor
   grows like `d/2πe` and **crosses `e^γ = 1.781` at `d = 26`**. R311's `h = 8, 16` points are both
   below the crossing. This also resolves a contradiction *inside* `LATTICE_CHALLENGE_ATTEMPT.md`,
   whose §2 already carried the right number (124) while §A3 carried the wrong trend.
3. **Round 312's "do not enter" was wrong, and instructively so.** Its arithmetic on the levers was
   correct; what it never did was read the entry rule (*"first in dimension n"*) or measure the
   instance distribution. **Reconnaissance is a research activity.**
4. **This round's own naive ceiling, refuted in-round.** "Max bond dimension = `r` divided by its
   radix-prime part" is **false off radix 2** — 53 counterexamples in 295. A prime power of `r` is
   free only when it divides an actual **place value**, not merely a radix digit, and the max over
   cuts is a max of mins. Sharpest witness: radix `8·27·5·7`, `r = 56`, naive rule says 1, truth is 8.
5. **This round's own ε-rank anomaly, diagnosed not swept.** QA-4's measured rank fell *below* the
   algebraic bound at 47/216 cuts; the cause is clustered frequencies making the Vandermonde ill
   conditioned, not a degeneracy. The test was restructured to check the bound and to verify equality
   on spread support instead.
6. **Two dangling/incorrect references fixed.** `THE_ALGORITHM.md` §S-4, cited by round 312 as a
   retraction target, does not exist (that file runs §0–§6). And `LATTICE_TRANSFER.md`'s T4 row wrote
   the defect as `… − 2log₂|N(v)|`; the AM–GM form is `− log₂|N(v)|`.

---

## 4. THE MEASUREMENTS (all of them)

| quantity | value |
|---|---|
| place-value cuts vs Fiber Lemma and closed form | **12036 / 12036** |
| max-over-cuts instances | **295 / 295**; per-cut ceiling `r/gcd(r,L)` violations **0** |
| low-degree cuts respecting `rank ≤ deg+1` | **216 / 216**; spread-frequency exact **64 / 64** |
| challenge instances swept | **721** (204 + 199 + 159 + 159) |
| posted hall-of-fame entries checked against our bars | **302**, zero above |
| candidate vectors checked against the I1 floor | **~24 000**, zero violations |
| verified sub-bar vectors produced | **278** (275 in the sweep + 3 best-per-dimension) |
| `λ₁/GH` at `d = 52` | min 0.9797, median 1.0494, sd 0.0256 |
| LLL root-Hermite factor on challenge bases | **1.02065 / 1.02123 / 1.02091** at `d = 196 / 256 / 300` |
| LLL wall-clock | **63 s / 304 s / 850 s** at `d = 196 / 256 / 300` → fit `d^{6.1}` |
| marginal return, BKZ-20 → BKZ-60 at `d = 52` | **0 %** on seed 0; 0.1 % on the best seed |
| marginal return, 204-seed sampling at `d = 52` | **7.4 %** shorter, ~6 minutes |

---

## 5. WHAT REMAINS

- **The prize kernel, entirely.** Nothing here advances it.
- **No algorithmic improvement to lattice reduction.** Every vector came from stock fplll; the hall's
  "Using Ideal Structure" column would read **no** for all of ours. T1–T5 are still vacuous on this
  problem and T4 is now gone.
- **A tooling wall found at the end, and it qualifies §2's ceiling.** The `d = 300` BKZ run
  **crashed**: after a clean 845 s LLL, `BKZ-8` threw fplll's `infinite loop in babai` — the classic
  symptom of insufficient GSO precision at this entry size. So stock `BKZ.reduction` with the default
  float type does **not** survive above `d ≈ 256` on these bases. The standard fix (explicit
  `float_type='mpfr'`/`'dd'` at set precision) was not yet confirmed to work, which means **the
  "reachable ceiling `d ≈ 480–520`" is an estimate that assumes a working BKZ, and our first attempt
  to run BKZ past `d = 256` failed.** Treat that number as unvalidated until the precision fix is run.
- **Unfinished:** the `d = 400` LLL was still executing at session end. `d = 300` is an unfilled
  Approx-SVP dimension and would be the highest banked if a precision-fixed BKZ clears it.
- **Not attempted:** the reachable ceiling `d ≈ 480–520` (an overnight job on an ephemeral container),
  and any submission.
- **Not done:** prior-art search for the Fiber Lemma (elementary enough that it may be known); Lean
  formalisation of QA-1/QA-4; any citation check.

---

## 6. THE CLOSING UNDERSTANDING

Four sentences worth carrying forward.

1. **The entanglement of quantum period finding is the Pohlig–Hellman residue of the period** — the
   quantum resource is exactly what the classical reduction cannot strip, and it is now exactly
   computable rather than measured.
2. **The prize's regime is closed to quantum advantage**, because low-degree states are matrix product
   states of bond dimension `deg+1`. This is the right direction for a soundness result and it is a
   reason to stop looking for a quantum angle on FRI.
3. **A scale-invariant statistic cannot be a length objective.** T4 died of a property visible in one
   line of algebra, after being carried for several rounds as "the one genuinely offensive idea". The
   general lesson is cheaper than the experiment that taught it: *check the invariances of a proposed
   score before pricing it.*
4. **Reconnaissance is a research activity.** The challenge result came from reading an entry rule and
   measuring a distribution, not from an algorithm — and the same session shows where that stops
   working, as the fraction of clearing seeds collapses 51 % → 32 % → **4 %** between `d = 52` and
   `d = 70`. Instance variance beats reduction quality only in the regime where nobody is competing.

---

## Fences

- QA-1 and QA-4's bounds are **proved**; everything else is **computed** (exact SVD, float tolerance
  `1e-9`). Nothing this session is in Lean.
- The Pohlig–Hellman framing is our reading, not a quotation. **No citation was checked this session.**
- The challenge result is legal under the posted rules and **thin as science**: no lever was used, and
  it exploits that the bar is per-instance and seeds are free. It was **not submitted**, and it was
  never verified that the site's checker regenerates the same lattice from `(index, seed)`.
- The `d = 58` and `d = 70` sweep rows are reduction-limited, not `λ₁` measurements; only `d = 52` was
  escalated to BKZ-60. The two cyclotomic indices at one dimension share a determinant and are **not**
  independent samples.
- §2's frontier extrapolations rest on a three-point log-log fit with concurrent jobs on 4 cores; the
  `β`-reach row uses the standard `δ(β)` table, not our own measurement.
- Hall-of-fame state fetched **2026-08-18**; it is live and may have moved.

**The prize is not proved.** This session proved one law, corrected two of its own claims and three
older ones, produced a legal but modest public-challenge result, and spent its best finding on
removing a lever the campaign had been carrying. That is a fair session, and it is not progress on
the prize.

---

## Merge note (round 324, 2026-08-18)

Reviewed and merged into `main`. Two notes recorded at merge time.

**One label corrected.** The summary row above originally read *"normalised minimum `λ₁²/det^{2/d}`
at `h = 128` … `124.3`"*. `124.3` is `λ₁²` itself; the **normalised** minimum is
`124.3/15.83 = 7.85`, which is exactly what the next row already reported as the headroom. The row
has been split so the two quantities carry their own names. The finding is unaffected — the `e^γ`
reading is a `d < 26` artefact either way.

**Independent corroboration of the corrected constant.** Round 317 (main line, same day) measured
`λ_1^2` **exactly** on the relation lattice at the design scaling by all-integer LLL plus full
unpruned Fincke–Pohst: `17, 27, 38` at `h = 8, 16, 32`, with the ratio to the Gaussian heuristic
falling `1.508 → 1.408 → 1.097`. That extrapolates to `≈126` at `h = 128` against this note's
`124.3` — **the same constant from a different method**, and it independently kills the `e^γ`
reading (`λ_1^2/\det^{2/d}` is already `2.375` at `h = 32`, past `1.781` and still climbing).

**What this round removes and what it confirms, as merged:**

- **T4 is refuted** — `\mathrm{corr}(Δ, \log\|v\|) = +0.011`, `6/6` losses, and the structural reason
  (`Δ` is scale-invariant, so it can never order by length). `LATTICE_TRANSFER.md`'s four levers
  become three, and `QUANTUM_DIRECTIONS.md` §Q3 (coherent flatness filtering) loses its premise.
- **312-E is upgraded from a reading to a verification** — the basis identity was read from
  ePrint 2013/039's PDF in round 312 and is now checked against downloaded challenge files. That
  closes experiment A1 as specified in `LATTICE_CHALLENGE_ATTEMPT.md`.
- **The I1 floor is checked on ~24 000 foreign vectors**, 0 violations.
- **Round 312 §3's "no realistic Hall-of-Fame entry" is corrected in the right way**: right about the
  algorithms, wrong about the challenge's bookkeeping. The note is explicit that no lever from
  `LATTICE_TRANSFER.md` was used and that nothing was submitted.
- **QA-1 (the Fiber Lemma) proves round 314-A and generalises it off radix 2.** 314-A measured
  `\mathrm{rank}_k = \min(2^k, 2^{v-k-e}, m, S)` at `351/351`; QA-1 proves the mixed-radix statement
  and verifies it at `12036/12036`. **The measured law is now a theorem.**
