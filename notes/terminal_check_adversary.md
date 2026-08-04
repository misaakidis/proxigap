# The terminal-check adversary — the registered question, answered SOLVABLE

Instrument note. Commission item 2. `notes/syndrome_probe_audit.md` §6(c) named exactly
one thing as undelivered:

> "The adaptive adversary is the simplest one. It zeroes the probes and does nothing else,
> and is still rejected by the terminal-constancy check. The question *can the probes be
> zeroed while also passing the terminal check* is **not answered** here — that is the next
> thing to build, and it is the one that would decide whether the filter has any
> adversarial value at all."

It is now built, run against the **real** prover and the **real** verifier, and answered.

**Measurement, not adjudication.** No `corpus/`, `ROUTES` or `DEEP` edits; nothing here is
a claim, and nothing here is a soundness statement — the adversaries are constructed, and a
rate against a construction is not a bound. Files:

- `rust/crystalline/src/bin/terminal_adversary.rs` — the measuring half: constraint ranks
  over both real fields, the exhaustive frequency census, 19 adversaries × 32 seeds × 2
  fields = 1216 proofs through `prove` and `verify`
- `experiments/terminal_check_adversary.py` — the analysis half: independent re-derivation
  of the probe set, aggregation, forward tables, manifest
- `experiments/terminal_adversary_{ranks,trajectory,instances}.csv`
- `experiments/terminal_check_adversary_out.txt`, `..._manifest.json`

```bash
cd rust && cargo run --release -p crystalline --bin terminal_adversary -- ../experiments 16 32
cd experiments && python3 terminal_check_adversary.py > terminal_check_adversary_out.txt
```

---

## 0. Pre-registration and feasibility, both before any result

**The commission's dichotomy, fixed before any number:**

> **SOLVABLE** → the filter has no adversarial value even with the terminal check.
> **INFEASIBLE** → the filter + terminal check together have real adversarial content,
> and the adversary's remaining options must be quantified honestly.

**Exact**: the probe enumeration; every constraint-matrix rank, by Gaussian elimination
over the real BabyBear and Goldilocks fields; the spectral trajectory census, **exhaustive
over all 65536 frequencies**; the cost arithmetic. **Sampled**: every detection rate — 32
seeds per (field, adversary), so 1.000 means 32/32 with an exact one-sided 95 % lower bound
of 0.909. **Not attempted**: one parameter point (log n = 16, rate 1/8, s = 32, 8 syndrome
entries), two fields.

---

## 1. Validation — printed first, all pass

| # | check | result |
|---|---|---|
| V1 | probe total regenerated from (log n, log_blowup, syndrome len) alone | **111 — AGREE** with the banked figure |
| V2 | Rust and Python probe enumerations, layer for layer | 28 rows, 0 disagreements |
| V3 | honest control | verify accepts **64/64**, audit fires **0/64**, terminal constant **64/64** |
| V4 | every instance carries the full probe set | `total_forced` ∈ {111} over 1216 instances |

---

## 2. The joint constraint system — solved before it is attacked

The adversary must satisfy, on the vector it is about to commit at each layer:

- **(P)** the layer's forced probe conditions — `syndrome[s−1] = 0`, one linear functional
  per forced `s`, reading DFT frequency `(−s) mod m`;
- **(T)** at the **final** layer only, terminal constancy — `v_i = v_0`, `i = 1..7`.

If `rank(P ∪ T) = rank(P) + rank(T)` the adversary pays for both. Measured, over both
fields, by Gaussian elimination:

| layer | m | probe rows | rank(P) | terminal rows | rank(T) | **rank(P ∪ T)** | solution dim |
|---|---|---|---|---|---|---|---|
| 0 | 65536 | 8 | 8 | 0 | 0 | 8 | 65528 |
| 1–11 | 32768…32 | 8 | 8 | 0 | 0 | 8 | m − 8 |
| 12 | 16 | 8 | 8 | 0 | 0 | 8 | 8 |
| **13** | **8** | **7** | **7** | **7** | **7** | **7** | **1** |
| **TOTAL** | | | **111** | | **7** | **111** | |

> **The joint system has rank 111, not 118. The terminal check imposes nothing the probe
> set does not already impose.**

And the reason is a one-line identity, statable before the measurement: at the final layer
`m = 8` the forced set is `s = 1..7`, reading frequencies `7, 6, …, 1` — **every frequency
except 0**. A vector whose DFT is supported on frequency 0 alone **is** a constant. So (P)
and (T) are the same codimension-7 subspace, and the final layer's solution space is
1-dimensional: exactly the constants.

---

## 3. The γ-independent attack surface — exhaustive frequency census

The rank analysis covers an adversary that commits one vector and folds another. The other
adversary — one that **folds faithfully**, so every fold relation and every Merkle path is
exact — controls only the committed codeword. Its layers are then determined, and the fold
acts on DFT indices by `j ↦ j >> 1`. A single out-of-band frequency `j` evades the audit iff
`j >> r` is never one of layer `r`'s probed frequencies. Enumerated over all 65536:

| | |
|---|---|
| band (in-code frequencies) | 8192 |
| frequencies evading **every** probe | 8192 |
| **of those, out of band (i.e. real corruptions)** | **0** |
| frequencies evading every **non-final** probe | 32768 |
| of those, out of band | **24576 of 57344 = 42.9 %** |

**Two facts, pointing opposite ways.**

**(a)** *Zero* out-of-band frequencies evade the full probe set — and that is a theorem, not
a coincidence: surviving the final layer's probes requires `j >> 13 = 0`, i.e. `j < 8192`,
i.e. **in the code**. For a faithfully folding prover the 111 probes are **equivalent to
code membership**. That is the strongest statement in this run.

**(b)** But 42.9 % of the out-of-band single-frequency surface evades every **non-final**
probe. So the 104 probes `fri::verify` does *not* already perform have a blind spot covering
almost half that surface, and the audit's entire spectral detection power against this
adversary sits in the **7 final-layer probes — which are the terminal check the verifier
already runs**.

---

## 4. Detection — the constrained adversary against the real pipeline

| adversary | verify accepts | **audit fires** | **terminal constant** | probes violated | of which final | fold fails / 416 | merkle | patched |
|---|---|---|---|---|---|---|---|---|
| honest | **1.000** | 0.000 | 1.000 | 0 | 0 | 0.0 | 0 | 0 |
| corrupt k=4096 | 0.000 | 1.000 | **0.000** | 111 | 7 | 0.0 | 0 | 0 |
| **patchall k=4096** | 0.000 | **0.000** | **1.000** | **0** | **0** | **82.9 / 83.6** | 0 | 111 |
| patchfinalonly k=4096 | 0.000 | 1.000 | **1.000** | 104 | 0 | 28.0 | 0 | 7 |
| spectral j=8192 | 0.000 | 1.000 | 0.000 | **1** | **1** | **0.0** | 0 | 0 |

(Two numbers = BabyBear / Goldilocks where they differ.)

> ### The answer to the registered question is **YES**.
> The 111 probes can be zeroed while **also** passing the terminal constancy check — at
> rate 1.000 in both fields — and it costs the adversary **nothing extra**, because §2
> shows the terminal check *is* the final layer's probe set. `patchfinalonly` makes the
> point in isolation: patching only the final layer's 7 probes leaves 104 probe violations
> elsewhere and still makes the final layer constant, at rate 1.000.

**The audit note's own guess was wrong, and this is the correction.** §6(c) wrote that the
probe-zeroing adversary "is still rejected by the terminal-constancy check". It is not. It
is rejected by a **third** channel the question did not name.

### 4b. Which channel actually rejects

`verify` is a conjunction; reporting "verify rejects" without saying which conjunct did it
is the reading error this section exists to prevent. Rates over instances, both fields:

| adversary | terminal fails | fold fails | merkle fails | audit fires | verify accepts |
|---|---|---|---|---|---|
| honest | 0.000 | 0.000 | 0.000 | 0.000 | **1.000** |
| corrupt | **1.000** | 0.000 | 0.000 | 1.000 | 0.000 |
| **patchall** | **0.000** | **1.000** | 0.000 | **0.000** | 0.000 |
| patchfinalonly | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| **spectral** | **1.000** | **0.000** | 0.000 | 1.000 | 0.000 |

- **`corrupt` alone is caught by terminal constancy** — a corrupted codeword folds to a
  non-constant final layer.
- **`spectral`** — honest codeword plus one out-of-band frequency, folded faithfully —
  passes Merkle and *every* fold check and violates **exactly one probe, at the final
  layer**. It is caught by terminal constancy and by nothing else. That single number is
  the whole of the audit's marginal spectral value against it, and the verifier already
  had it.
- **`patchall` is caught only by fold consistency.**

### 4c. Cheap in positions, expensive in fold checks — and predicted before measured

The patch costs 111 modified positions of 131 064 committed values = **0.0847 %**, the audit
note's number unchanged. But the same 8 positions are 0.01 % of a 65536-element layer and
**50 % of a 16-element one**, and fold consistency samples *positions*.

| layer | m | patched | patch frac | fold fails / 32 `[O]` | predicted `[G]` |
|---|---|---|---|---|---|
| 0–5 | 65536…2048 | 8 | ≤ 0.004 | ≤ 0.3 | ≤ 0.5 |
| 8 | 256 | 8 | 0.031 | 3.9 | 3.8 |
| 10 | 64 | 8 | 0.125 | 13.5 | 13.6 |
| 11 | 32 | 8 | 0.250 | 23.1 | 23.0 |
| 12 | 16 | 8 | 0.500 | 31.1 | 31.0 |
| 13 | 8 | 7 | 0.875 | — | n/a |
| **TOTAL** | | **111** | | **82.9** | **82.8** |

---

## 5. The adversary's remaining options, quantified

The `patchdown` frontier — patch layers 0..L, leave the rest:

| cutoff L | patched | probes violated | audit fires | terminal ok | fold fails | **verify accepts** |
|---|---|---|---|---|---|---|
| 0 | 8 | 103 | 1.000 | 0.000 | 0.0 | **0.000** |
| 6 | 56 | 55 | 1.000 | 0.000 | 1.3 | **0.000** |
| 11 | 96 | 15 | 1.000 | 0.000 | 44.1 | **0.000** |
| 12 | 104 | 7 | 1.000 | 0.000 | 76.7 | **0.000** |
| **13** | **111** | **0** | **0.000** | **1.000** | 82.9 | **0.000** |

**No cutoff accepts.** Below L = 13 the terminal check rejects (the final layer is left
non-constant); at L = 13 fold consistency rejects. **The trade is not a trade** — the
adversary swaps one certain rejection for another.

**The four routes, and what each costs:**

- **(R1) Fold faithfully, corrupt the spectrum.** §3: **zero** out-of-band frequencies
  survive the full probe set. This route is **empty** — not improbable, empty.
- **(R2) Patch the final layer.** A non-constant 8-vector agrees with its best constant in
  generically 1 position, so 7 must change; the last fold round then fails unless all 32
  queries land on the 1 surviving residue: `(1/8)^32 = 2^−96 = 1.3e−29`. Measured 0/32 in
  both fields.
- **(R3) Grind.** Choose the corruption so the honestly folded final layer *happens* to be
  constant: 7 field equations in a value the adversary cannot see before committing (every
  challenge is drawn after its layer's root and syndrome are absorbed). ~**217 bits** at
  BabyBear, ~**448** at Goldilocks. Not attempted, and named as not attempted.
- **(R4) Patch the large layers only.** The frontier above; the audit fires at every cutoff
  below 13.

---

## 6. The verdict on the pre-registered dichotomy

> ## SOLVABLE.

The probes can be zeroed while also passing the terminal constancy check — audit fires
0/32, terminal constancy holds 32/32, in both fields. The reason is structural rather than
fortunate: the joint constraint system has rank **111, not 118**. **The terminal check is
the final layer's probe set, restated** — killing DFT frequencies 1..7 of an 8-point vector
*is* making it constant.

**By the commission's own dichotomy: the filter has no adversarial value even with the
terminal check.** "The filter + the terminal check" is not a stronger object than the
filter; it is the same object, because one is contained in the other.

The honest account has a second half, and it cuts against the *terminal check's novelty*
rather than for the filter:

- The audit's marginal content over `fri::verify` is the **104 non-final probes, not 111**.
  The other 7 duplicate a check the verifier already performs.
- Against the only adversary that survives Fiat–Shamir without patching — the faithfully
  folding spectral one — those 104 probes are **blind to 42.9 %** of the single-frequency
  attack surface, while the terminal check catches 100 % of it.
- What defeats the probe-zeroing adversary is `verify`'s **query phase** — the very thing
  the audit was proposed as a cheap alternative to.

**One line:** the terminal check already contains the part of the syndrome filter that has
adversarial content, and the part that is genuinely free — the 104 non-final probes — is
the part an adaptive adversary zeroes for 0.0847 % of the committed values. Nothing here
upgrades the filter, and nothing here is a soundness claim.

---

## 7. Forward-validation tables — the inversion wall and what replaces it

**The wall, named.** Given an observed violation pattern there is no route back to the
corruption: the probes are 8 linear functionals of an m-dimensional layer, so the map from
corruptions to patterns has a kernel of dimension m − 8. Every law is generated forward from
the parameters and the adversary's definition alone. **11 of 11 hold.**

| law | generated from | `[G]` | `[O]` |
|---|---|---|---|
| T1 | probe total from (log n, blowup, syn len) | 111 | 111 |
| **T2 / T2b** | **rank(P ∪ T) = rank(P)**, both fields | 111 | 111 |
| T3 | final-layer solution dim = 1 (the constants) | 1 | 1 |
| **T4** | **faithful fold + all probes ⟺ in the code** | **0** | **0** |
| T5 | `spectral` violates exactly 1 probe, at the final layer | [1, 1] | [1, 1] |
| T6 | `patchall`: 0 violations, terminal constant | [0, 32] | [0, 32] |
| T7 | `patchfinalonly`: 7 patched, 104 still violated | [7, 104] | [7, 104] |
| T8 | `patchfinalonly` round-12 fold fails = 32·7/8 | 28.0 | 28.0 |
| T9 | `patchall` fold failures from the patch fractions | 83 | 83 |
| T10 | honest: accepts, audit silent, terminal ok | [64, 0, 64] | [64, 0, 64] |

---

## 8. Feasibility limits — not delivered, named rather than approximated

**(a) No soundness statement.** The adversaries are constructed. "SOLVABLE" is a statement
about the constraint system's *rank*, which **is** exact; the detection rates around it are
rates against constructions.

**(b) The frequency census is over SINGLE frequencies.** A general out-of-band corruption is
a combination, and a combination could in principle cancel at a probed frequency for the
*specific* challenge vector. §5 (R3) prices that as grinding; the census proves the
**γ-independent** statement only.

**(c) One parameter point** — log n = 16, rate 1/8, 32 queries, 8 syndrome entries (probe
total 111; 95 at log n = 14). **A larger final layer would separate the terminal check from
the final probe set**: with `final_len = 16` the probes `s = 1..8` kill only 8 of the 15
nonzero frequencies, so `rank(P ∪ T)` would exceed `rank(P)` and the dichotomy could land
differently. **That is the first thing a follow-up should measure**, and it is not measured
here.

**(d) Two fields only** (BabyBear, Goldilocks), both with the same 2-adic structure.

**(e) The commit-one-fold-another adversary** is modelled through the library's layer hook,
which patches the committed layer while folding continues from the untouched one. A prover
that patched and then folded the patched vector would move the fold failures one layer up
but not remove them — the patched layer still disagrees with the fold of its *parent*. That
variant is not run.

**(f) No route, corpus or DEEP consequence is drawn.** This is an instrument note.
