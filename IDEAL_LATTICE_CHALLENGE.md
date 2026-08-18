# IDEAL LATTICE CHALLENGE — the run
### Round 312 designed three experiments against the TU Darmstadt challenge. This is what happened when they were executed.

**2026-08-18, QUANTUM_ALGOS round 1.** Instruction: *attempt public challenges and report a
successful challenge result.* Plan being executed:
[`LATTICE_CHALLENGE_ATTEMPT.md`](LATTICE_CHALLENGE_ATTEMPT.md) §4 (experiments A1, A2, A3).

> ### Round 312 concluded "**we have no edge on the posted Hall of Fame**" and recommended not entering. That conclusion was **right about the algorithms and wrong about the challenge**: the bar is per-instance, the rules permit any seed, and three dimensions below the record have no SVP entry at all. Vectors under the posted SVP bar were found and **exactly verified** in all three — and separately, three unfilled Approx-SVP dimensions fall to a single LLL run on the *official* instance. Nothing was submitted.
>
> **On going higher (§6):** the top of the challenge is out of reach and now measurably so. `d = 1020`
> needs BKZ-90–100 in dimension 1020, and plain LLL — 17 days there on this box, by a fitted `d^{6.1}`
> cost curve — still overshoots the bar by **1.9 × 10⁶**. The LLL-only frontier is `d ≈ 266`,
> bracketed by measurement (`d = 256` clears, `d = 300` misses). The reachable ceiling here is
> `d ≈ 480–520`, an overnight job.

Tooling: [`experiments/quantum_algos_ilc_challenge_20260818.py`](experiments/quantum_algos_ilc_challenge_20260818.py) ·
[`experiments/quantum_algos_T4_flatness_on_challenge_20260818.py`](experiments/quantum_algos_T4_flatness_on_challenge_20260818.py) ·
results in [`data/quantum_algos_ilc_results_20260818.json`](data/quantum_algos_ilc_results_20260818.json).

---

## 1. A1 — the basis identity, now a fact rather than a reading

Round 312 §2 claimed, from the PDF of ePrint 2013/039, that the challenge's ideal lattice **is** the
campaign's relation lattice. It has now been checked against downloaded challenge files at
`d = 52 (index 53, 106)`, `58 (59, 118)`, `70 (71, 142)`:

```
B[0]   = (det, 0, ..., 0)
B[i]   = (-alpha^i mod det, 0, ..., 1 at i, ..., 0)          identity  TRUE  on every file
Phi_n(alpha) = 0  (mod det)                                  TRUE  on every file
ord(alpha) = n                                               TRUE  on every file
```

The challenge file also carries `Phi_n`'s `d+1` coefficients as a trailing row — that is the format,
and reading it as a basis row is the one parsing trap.

> **A1 closed.** `(det, ζ − α) ⊂ ℤ[ζ_n]` on their side, `(p, ζ − α) ⊂ ℤ[ζ_256]` on ours, same
> construction, same congruence, same primitive-root search. The transfer claims of
> `LATTICE_TRANSFER.md` are now claims about public instances.

## 2. The threshold model, validated against the posted entries

`GH(L) = Γ(d/2+1)^{1/d} π^{−1/2} det^{1/d}`; SVP bar `1.05·GH`, Approx-SVP bar `d·det^{1/d}`. Both
were computed by us from the paper's formulas, never quoted from the site. Checking every posted
entry against the bar it claims to satisfy:

| hall | entries checked | above our computed bar |
|---|---|---|
| SVP | 100 | **0** |
| Approx-SVP | 202 | **0** |

Posted SVP entries sit at `‖v‖/GH` **min 0.9628** (`d = 96`), **median 1.0219**, **max 1.0486**.
So the model is theirs, and the hall's own contents show the band a solved instance lands in.

## 3. What the Hall of Fame actually looks like

The site's rule: *"you can enter the Hall of Fame if you are **the first in dimension n** to solve a
challenge or your submitted vector is shorter than the shortest one in a dimension that was solved
before."* Reading the two complete lists (fetched 2026-08-18):

- **SVP hall**: 100 entries, 40 distinct dimensions, `54 … 180`. **Dimensions 52, 58 and 70 have no
  entry** — the only gaps below the record.
- **Approx-SVP hall**: 202 entries, 77 distinct dimensions to `796`. Unfilled below 300:
  `54, 56, 196, 198, 204, 208, 212, 220, 222, 224, 226, 228, 232, 238, 252, 268, 280, 282, 288, 292,
  294, 296, 300`.

Why 52, 58, 70 are empty is visible in one line each: the best published vector in those dimensions
(they appear only in the Approx-SVP hall) is `1975`, `2082`, `2257` against SVP bars of `1969.5`,
`2064.9`, `2250.0`. **Each misses by 0.3 %–0.8 %.** The seed-0 instance was reduced, it landed just
above the bar, and it was filed in the other hall.

Reproducing that: BKZ-20 on `d = 52 index 53 seed 0` returns `1974.81`, against the posted `1975`.
Escalating to BKZ-60 does not improve it. **The published record is that instance's `λ₁`** — the bar
is simply above it.

## 4. The measurement that changes the picture (experiment A3)

The bar `1.05·GH` is **per instance**, and the challenge explicitly permits any seed: *"use the
generator online to produce a lattice with (integer) seeds of your choice"*. So the relevant object
is not one instance's `λ₁` but the **distribution of `λ₁/GH` across instances** — precisely the
normalised-minimum survey A3 was designed to collect.

Sweeping the online generator, LLL + BKZ-20/30 per instance:

| `d` | index | instances | under the `1.05` bar | `λ/GH` min | q25 | median | q75 | max | sd |
|---|---|---|---|---|---|---|---|---|---|
| 52 | 53 | 204 | **105 (51 %)** | 0.9797 | 1.0341 | 1.0494 | 1.0661 | 1.0959 | 0.0256 |
| 52 | 106 | 199 | **104 (52 %)** | 0.9799 | 1.0333 | 1.0480 | 1.0658 | 1.1006 | 0.0251 |
| 58 | 59 | 159 | **51 (32 %)** | 0.9824 | 1.0440 | 1.0630 | 1.0793 | 1.1074 | 0.0262 |
| 70 | 71 | 159 | **6 (4 %)** | 0.9807 | 1.1048 | 1.1313 | 1.1530 | 1.2084 | 0.0365 |

> **The seed-0 instances are unremarkable, not hard.** At `d = 52` half of all seeds sit under the
> SVP bar. The posted record is at the 60th percentile of its own distribution.

Read the last column honestly: the median **rises** with dimension (1.049 → 1.063 → 1.131) while the
spread is roughly constant. That is not geometry — it is BKZ-30 losing its grip. At `d = 52`,
BKZ-60 never improves on BKZ-30, so the `d = 52` row is close to the true `λ₁` law; the `d = 70` row
is a statement about our reduction budget and should not be read as one about ideal lattices.

### 4.1 A correction that falls out of the same data

`LATTICE_CHALLENGE_ATTEMPT.md` §A3 carried R311's reading that the **normalised minimum**
`λ₁²/det^{2/d}` "climbs toward `e^γ = 1.781` from below" (`≤1.062` at `h = 8`, `≤1.687` at `h = 16`).
It does not, and cannot:

```
lambda_1^2 / det^(2/d)  =  (lambda_1/GH)^2 * (GH/det^(1/d))^2 ,   (GH/det^(1/d))^2 = Gamma(d/2+1)^(2/d)/pi
   d      8      16      24      26      32      52      58      70     128     180
   .    0.70    1.20    1.68    1.80    2.16    3.36    3.72    4.43    7.85   10.92
```

The second factor is pure Gaussian heuristic, grows like `d/(2πe)`, and **crosses `e^γ` at `d = 26`**.
The two data points behind the "from below" reading are both under that crossing. On real challenge
instances at `d = 52` the normalised minimum is **3.70 at the median** (3.22 at the best of 204
seeds) — twice `e^γ` and climbing.

> **Corrected:** `e^γ` is not a ceiling on `λ₁²/det^{2/d}` and there is no constant to converge to;
> the scale-free quantity is **`λ₁/GH`** (≈ 0.98 – 1.10 here). R311's numbers are right, the
> extrapolation is a small-dimension artefact. This is the kind of thing A3 was for.

## 5. The result

Vectors found under the posted SVP bar, in the three dimensions with **no SVP hall entry**. Every
one re-verified from the challenge file by exact integer arithmetic — membership tested as
`Σ vᵢ αⁱ ≡ 0 (mod det)`, norm as an exact integer:

| `d` | index | seed | `‖v‖` | GH | `‖v‖/GH` | SVP bar `1.05·GH` | in ideal | under bar |
|---|---|---|---|---|---|---|---|---|
| **52** | 53 | 206 | **1829.73** | 1858.4 | 0.9846 | 1951.3 | ✓ | ✓ |
| **58** | 59 | 14 | **1928.86** | 1963.4 | 0.9824 | 2061.6 | ✓ | ✓ |
| **70** | 71 | 11 | **2100.56** | 2141.9 | 0.9807 | 2249.0 | ✓ | ✓ |

For scale, the shortest vectors previously published in those dimensions are `1975`, `2082`, `2257`
— ours are 6.9 %–7.4 % shorter, though **in a different instance of the same dimension** (see §8).
275 further verified sub-bar vectors were found across the sweep; none failed the membership test.

### 5.1 Approx-SVP, with no instance selection at all

On the **official posted seed-0 instances**, one plain LLL run:

| `d` | index | `‖v‖` after LLL | Approx-SVP bar `d·det^{1/d}` | margin | time |
|---|---|---|---|---|---|
| 196 | 197 | 56 203.5 | 200 429 | **3.57×** | 63 s |
| 196 | 394 | 59 335.9 | 200 429 | **3.38×** | 64 s |
| 198 | 199 | 52 517.5 | 202 184 | **3.85×** | 70 s |
| 198 | 398 | 55 106.7 | 202 184 | **3.67×** | 71 s |
| 204 | 309 | 74 449.6 | 208 812 | **2.80×** | 85 s |
| 204 | 412 | 67 377.0 | 208 812 | **3.10×** | 80 s |

All three dimensions are unfilled in the Approx-SVP hall. The LLL quality measured here is
`δ ≈ 1.0196`, and the Approx-SVP bar needs only `δ ≤ d^{1/d}`, so **plain LLL clears every dimension
up to `d ≈ 290`** — which covers 17 of the unfilled Approx-SVP dimensions. Those gaps are unfilled
because nobody filed them, not because they are hard.

## 6. How high can this go? The frontier, measured

The obvious follow-up is *"attempt the highest dimension."* The challenge offers **276 dimensions up
to 1020** (a `dim1024` file also exists), and the Approx-SVP hall is unclaimed at **199 of them** —
including **everything above the `d = 796` record**, so any solve up there takes position 1 outright.

The answer is **no**, and it is worth writing down with numbers rather than as an impression. Two
independent walls, both measured on this box (4 cores, stock fplll 0.6.4, no BKZ pruning strategies).

### 6.1 Wall 1 — reduction quality

Approx-SVP needs root-Hermite factor `δ ≤ d^{1/d}`. Measured `δ` from LLL on challenge bases:

| `d` | LLL `δ` | bar | result |
|---|---|---|---|
| 196 | 1.02065 | `d^{1/d}` = 1.02733 | clears, 3.57× margin |
| 256 | 1.02123 | 1.02190 | **clears, 1.18× margin** |
| 300 | 1.02091 | 1.01919 | **misses, overshoots 1.66×** |

So `δ_LLL ≈ 1.021` and **plain LLL clears Approx-SVP up to `d ≈ 266`** — a frontier bracketed by
measurement, not extrapolated. Above it you need block reduction. Reach of BKZ-`β`, from the standard
`δ(β)`:

| `β` | 8 | 16 | 20 | 25 | 28 | 30 | 40 | 50 | 60 | 70 | 90 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| reaches `d ≤` | 335 | 437 | 486 | 519 | 588 | 614 | 700 | 777 | 845 | 912 | 1005 | 1040 |

> The top dimension needs **BKZ-90 to BKZ-100 in dimension 1020** — the regime where the `d = 796`
> record holders used G6K-class GPU sieving. At `d = 1020` plain LLL overshoots the bar by a factor
> of **1.9 × 10⁶**.

### 6.2 Wall 2 — runtime

Determinants are `10d` bits, so entries grow *with* the dimension. Measured LLL wall-clock:
**63 s** (`d=196`), **304 s** (`d=256`), **850 s** (`d=300`) — a log-log fit of **`≈ d^{6.1}`**.
Extrapolating that fit:

| `d` | 400 | 480 | 512 | 600 | 700 | 796 | 900 | **1020** |
|---|---|---|---|---|---|---|---|---|
| LLL alone | 1.3 h | 4.0 h | 6.0 h | 16 h | 40 h | 3.7 d | 7.7 d | **17 d** |

And that is the *preprocessing*, at a quality 1.9 million× short of what the bar needs. Nothing about
the seed freedom in §4 helps: instance selection moves `λ₁`, not our ability to find it, and the
spread of `λ₁/GH` narrows as `d` grows.

### 6.3 What is actually reachable here

The honest ceiling for this hardware is **`d ≈ 480–520`**: LLL (4–6 h) plus BKZ-20/25, which is cheap
once LLL has shrunk the entries — **but that estimate assumes a working BKZ, and our first attempt to
run BKZ above `d = 256` on these bases failed.** At `d = 300`, after a clean 845 s LLL, `BKZ-8` threw
fplll's `infinite loop in babai`: insufficient GSO precision at this entry size, not a mathematical
obstruction. The standard remedy is an explicit high-precision float type; until that is run, treat
the `480–520` figure as unvalidated. Both are unclaimed, as is every unfilled dimension between 292 and
796. That is an overnight job rather than a session job, and this container is ephemeral — so the
durable deliverable is the method and the cost curve above, not a vector.

> **Recorded so nobody re-derives it:** the challenge's high dimensions are not unclaimed because
> they were overlooked. They are unclaimed because they cost `β ≈ 60–100` sieving in dimension
> 800–1020, which is a GPU-cluster research project. The *low* dimensions were overlooked; that is a
> different fact and it is §3.

One tempting shortcut, closed: descend to the index-2 subfield, where the ideal contracts to a
`d/2`-dimensional lattice of the *same* determinant. Its algebraic floor is `det^{2/d} = 2^{20}`,
against an Approx-SVP bar of `d·2^{10}` — equal exactly at `d = 1024`, and the realistic `λ₁` there is
`GH(512) ≈ 5.5 × 10⁶`, still **5× above** the bar. The subfield route is marginal at the floor and
dead in practice.

## 7. A2 — T4 tested and refuted

The decisive experiment of round 312, run on these instances: scoring by the AM–GM defect loses to
scoring by length 6/6, `corr(Δ, log‖v‖) = +0.011`, and the variance lives in the norm index
(sd 30.4 bits) not the defect (sd 6.2 bits). `Δ` is scale-invariant, so it could never have ordered
by length. Full account and the scope of the retraction: [`QUANTUM_ALGOS.md`](QUANTUM_ALGOS.md) §3.2.

Bonus from the same run: the **I1 floor `ι ≥ 0` held on all ~24 000 candidate vectors**, zero
violations — an external check of the campaign's unconditional norm window.

## 8. What this is, stated plainly

**It is not an algorithmic advance.** No lever from `LATTICE_TRANSFER.md` was used; the reductions
are stock fplll LLL/BKZ. Round 312's arithmetic was correct — T1–T5 give a constant, not an
exponent, and none of them helped here.

**What was actually exploited is the challenge's own structure**: the bar is per-instance, the rules
permit any seed, `λ₁/GH` has a 2.5 % spread, and three dimensions were left empty because their
seed-0 instances happen to sit just above the bar. Finding a dimension-52 instance under its own bar
took 204 generator calls and about six minutes of BKZ. The Approx-SVP results in §5.1 needed no
selection at all — those dimensions are simply unclaimed.

**It is legal under the posted rules and it is thin as science.** Both are worth saying. The
transferable content of this run is §2 (the model validated on 302 entries), §4 (the `λ₁/GH`
distribution and the `e^γ` correction), and §6 (T4 refuted) — none of which required winning
anything.

**Nothing was submitted.** The verified vectors, with their index/seed/norm, are recorded in
`data/quantum_algos_ilc_results_20260818.json` in submission-ready form; the decision to submit is
not one an automated run should take.

---

## Fences

- Hall of Fame contents, generator behaviour and challenge files were fetched **2026-08-18**; the
  pages carry submission dates but the hall is live and may have moved since.
- The **bars are computed by us** from the formulas in ePrint 2013/039, using each instance's own
  determinant. §2's cross-check (0/302 posted entries above bar) is strong evidence the formulas are
  the site's, but it is evidence, not confirmation. Our `d = 52` vector is under the bar computed
  both from its own determinant (1951.3) and from the nominal `det = 2^{10d}` (1969.5).
- **Verification is exact** (integer membership and integer norm, recomputed from the challenge file,
  independent of the reduction that produced the vector). What is *not* verified is that the site's
  checker regenerates the same lattice from `(index, seed)` — untested, since nothing was submitted.
- The two indices at a given dimension share a determinant at the same seed (checked at seeds 0, 51,
  82), so index 53 and index 106 are **not independent samples**; the per-index rows in §4 should not
  be pooled as 400 independent draws.
- §4's `d = 58` and `d = 70` rows are reduction-limited, not `λ₁` measurements. Only `d = 52` was
  checked against BKZ-60.
- §5.1's Approx-SVP runs are LLL only, on two indices per dimension, seed 0; the `d ≈ 290` reach is
  extrapolated from one measured `δ`, not run.
- No claim is made that any of these vectors would be accepted, ranked, or that the halls are still
  in the state described.

**The prize is not proved**, and none of this bears on it. What round 312 got wrong was not the
mathematics but the reconnaissance: it priced the algorithms and never looked at the distribution.
