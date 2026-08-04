# The syndrome-probe audit — what the free spectral data in the transcript is worth

Instrument note. Step 3 of the builder queue, and the item ranked **#1** in
`notes/tomographer_ideas.md` §1.1 — *"the item I most want built and the one nobody has
asked for"*. It is now built and run.

**The question, as posed there.** Crystalline binds a Diamantane syndrome per layer into
the Fiat–Shamir transcript. `fri::verify` absorbs all of them and tests only the **final**
layer's. Those numbers are exact spectral coefficients —
`syndrome[s−1] = Σᵢ vᵢ ω^{is} = m·c_{(−s) mod m}` — and a band-limited layer forces the top
ones to vanish. **111 forced zeros sit in the transcript, held by the verifier and never
tested.** How much does a verifier that *tests* them gain, and at what cost?

**What is and is not claimed.** This is a measurement against **constructed** adversaries.
The detection rates are rates against those constructions and are **not** a soundness
statement. §4 exists precisely to keep that reading honest. The original note said *"I
deliberately did not claim anything about soundness"*; that discipline is kept.

Files:
- `rust/crystalline/src/bin/syndrome_audit.rs` — the measuring half; runs the **real**
  prover and verifier, 12 adversaries × 32 seeds × 2 fields = 768 proofs
- `experiments/syndrome_probe_audit.py` — the analysis half; independently re-derives the
  probe set, aggregates, builds the forward tables, writes the manifest
- `experiments/syndrome_audit_{enumeration,layers,instances}.csv` — 10 752 layer rows
- `experiments/syndrome_probe_audit_out.txt`, `..._manifest.json`

Reproduce: `cd rust && cargo run --release -p crystalline --bin syndrome_audit -- ../experiments 16 32`
then `python3 experiments/syndrome_probe_audit.py`.

---

## 1. Validation — printed first, all checks pass

| # | check | result |
|---|---|---|
| V1 | the banked probe count, regenerated from (log n, log_blowup, syndrome length) alone | **111 — AGREE** |
| V2 | the Rust and Python enumerations agree layer for layer | 14 layers, **0 disagreements** |
| V3 | honest towers satisfy every forced probe (the band-limit theorem, observed) | 896 honest layer-rows, **3552 forced probes, 0 violations**; `verify` accepts 64/64 |
| V4 | every instance carries the full probe set | 768 instances, each with 111; **0 deviations** |

---

## 2. The forced-zero probe set

`syndrome[s−1]` reads the coefficient at frequency (−s) mod m; a layer supported below m/8
forces it to vanish whenever that frequency is ≥ m/8. Every layer down to m = 16
contributes all 8 of its entries; the last two contribute fewer, because there the band
edge falls below the probe frequencies. **Tower total 111** (and 95 at log n = 14).

---

## 3. Detection — 32 seeds per (field, adversary), both fields

| adversary | verify accepts | **audit fires** | probes violated | first bad layer |
|---|---|---|---|---|
| honest | 1.000 | **0.000** | 0/3552 | — |
| corrupt k = 1, 2, 8, 256, 4096 | 0.000 | **1.000** | 3552/3552 = 1.0000 | 0 |
| splice L=0, k=1 | **1.000** | **1.000** | 256/3552 = 0.0721 | 0 |
| splice L=3, k=1 | **1.000** | **1.000** | 0.0721 | 3 |
| splice L=6, k=1 | **1.000** / 0.969 | **1.000** | 0.0721 | 6 |
| splice L=6, k=16 | 0.438 / 0.312 | **1.000** | 0.0721 | 6 |
| splice L=9, k=1 | 0.562 / 0.688 | **1.000** | 0.0721 | 9 |
| **evade** k = 4096 | 0.000 | **0.000** | 0/3552 | — |

(Two numbers = BabyBear / Goldilocks where they differ.)

**Ten of twelve (field, adversary) cells are caught at rate 1.000. Ten cells have `verify`
accepting at a positive rate while the audit fires at 1.000** — including a **single
flipped position** spliced at layer 0, 3 or 6, which the query phase accepts essentially
always and the audit catches every time, at the exact layer.

The audit also **localises**: the first violated layer is exactly the spliced layer, every
time, in every seed. The query phase returns one bit for the whole tower.

---

## 4. Forward-validation tables — the inversion wall and what replaces it

**The wall, named.** Given an observed violation pattern there is no route back to the
corruption: the probes are 8 linear functionals of an m-dimensional layer, so the map from
corruptions to patterns has a kernel of dimension m − 8 and cannot be inverted. Five laws
are instead **generated forward from the parameters and the adversary's definition alone**,
never from the measurement.

| law | generated [G] | observed [O] |
|---|---|---|
| **F1** probe total = Σ_layers #{s ∈ 1..8 : (−s) mod m ≥ m/8} | 111 | 111 |
| **F2** honest ⟹ violation rate 0 (band-limit theorem) | 0.0 | 0.0 (both fields) |
| **F3** corrupt(k) ⟹ *all* 111 violated, first bad layer 0, for every k ≥ 1 | 1.0 | 1.0 (10 cells) |
| **F4** splice(L,k) ⟹ exactly layer L's 8 probes violated = 8/111 = 0.0721, first bad layer = L | 0.0721, L | 0.0721, L (16 cells) |
| **F5** evade ⟹ violation rate 0 (8 conditions in m unknowns are solvable) | 0.0 | 0.0 (both fields) |

**31 of 31 laws hold as generated.**

F4 is the sharpest: the hook rewrites only what layer L *commits* while the fold continues
from the untouched layer, so the damage is confined to layer L — and the audit sees exactly
that, 8 probes and no others, at layer L and no other, in all 32 seeds of both fields.

---

## 5. The cost side, and the adversary that knows

**What the test costs the verifier: nothing in proof size.** The syndromes are *already*
bound into the transcript and *already* absorbed by `fri::verify`. The audit adds **111
field-equality comparisons and zero bytes** — no openings, no hashes. For comparison the
query phase at s = 32 opens 2s = 64 leaves per layer with a Merkle path each: **~5 632
path digests** across the tower.

**What the test is worth against an adversary who knows about it: nothing — and that is
measured, not conceded in prose.** The `evade` adversary is `corrupt` plus a patch: at
*every* layer it solves the 8 forced conditions on 8 freely chosen positions (an 8×8
Vandermonde system over F) and adds the solution to the committed vector. Result: **audit
fires 0/32 in both fields, 0 of 3552 probes violated**, at a cost of **111 patched
positions out of 131 064 committed values across the tower = 0.0847 %**.

### The audit verdict

> The forced-zero probes are a **zero-cost filter that catches every non-adaptive adversary
> in this run at rate 1.000 and localises it to the exact layer**, including cases the
> protocol as written accepts at rate 1.000 — and they are **defeated completely by an
> adaptive adversary at a cost of 8 linear conditions per layer**.
>
> They are worth having as a cheap sanity filter. They are **not** a soundness
> improvement, and this run does not argue that they are.

That is the honest answer to the question §1.1 asked, and both halves of it were needed:
the detection table alone would have read as a protocol improvement, and it is not one.

---

## 6. Feasibility limits

**Exact**: the probe enumeration, the per-layer forced/satisfied/violated counts, the field
arithmetic, the cost arithmetic. The proofs are produced by the **real** Crystalline prover
and checked by the **real** verifier — nothing is mocked, and the honest control passes
`verify` 64/64.

**Sampled**: the detection *rates*. 32 seeds per (field, adversary), so 1.000 means 32/32
with an exact one-sided 95 % lower bound of 0.909, and 0.000 means 0/32 with upper bound
0.091.

**Not delivered, stated explicitly rather than approximated:**

(a) **No soundness statement.** The adversaries are constructed, and §5 constructs one that
defeats the test entirely. A rate of 1.000 here is a rate against these constructions and
nothing more.

(b) **One parameter point**: log n = 16, rate 1/8, s = 32, 8 syndrome entries. The probe
total is 111 there and 95 at log n = 14; the audit was not swept over rate or syndrome
length, and no parameter-independence is claimed.

(c) **The adaptive adversary is the simplest one.** It zeroes the probes and does nothing
else, and is still rejected by the terminal-constancy check. The question *"can the probes
be zeroed while also passing the terminal check"* is **not answered** here — that is the
next thing to build, and it is the one that would decide whether the filter has any
adversarial value at all.

(d) **Two fields only** (BabyBear, Goldilocks), both with the same 2-adic structure. No
claim about fields with different 2-adicity.
