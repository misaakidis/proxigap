# The curve film — 2-isogeny graphs on the elliptic lift

**Status: instrument report.** Runs `notes/curve_snapshots.md` §2. Everything below is
measured on the **elliptic lift** — j-invariants over `F_p` and the 2-isogeny graph on them.
**Nothing here is a statement about the crystal.** The volcano / rim / crater / floor
vocabulary is used descriptively and is **own-knowledge** (no scan round has run on it). No
`corpus/`, `ROUTES` or `DEEP` edits; the table is what R178 needs to price the volcano
resemblance.

## Reproduce

```bash
cd experiments
python3 curve_film.py > curve_film_out.txt
```

Pure standard library, exact `F_p` arithmetic, ~1 second for the whole sweep.

## Method, and the checks that come before any measurement

* **Φ₂**, the classical modular polynomial of level 2, as explicit integer coefficients.
  Verified two independent ways before use: (a) the diagonal identity
  `Φ₂(X,X) = −(X−1728)(X−8000)(X+3375)²` **holds** over `ℤ`; (b) a **Vélu cross-check** —
  take random curves with a rational 2-torsion point, push through Vélu's 2-isogeny, and test
  `Φ₂(j, j') = 0`: **138/138 at p = 97 and 138/138 at p = 193, zero failures**.
* **Models.** `j → E_j` uses `a = 3j(1728−j)`, `b = 2j(1728−j)²`, and the instrument asserts
  the round trip `j(E_j) = j` for **every** `j` at p = 97, 193, 769. (My first version had
  the wrong model — `a = 3j` — and the supersingular counts caught it immediately. The
  round-trip assertion is now permanent.)
* **Graph.** Nodes `j ∈ F_p`; for each `j` the cubic `Φ₂(j, Y)` is solved in `F_p` with root
  multiplicities recorded. Symmetry of the edge relation is checked at every prime
  (**0 asymmetric pairs** everywhere) and `j = 0`, `j = 1728` multiplicities are printed.
* **Supersingular detection: `a_p = 0` by exact point count** on one model per `j` (the twist
  only flips the sign of `a_p`, so the model choice is immaterial). Cross-checked against the
  closure count `⌊p/12⌋ + [p mod 12]` as an upper bound — the `F_p`-rational supersingular
  count must not exceed it, and never does.
* **Rim/crater by height, not by 2-core.** My first implementation took the rim to be the
  multigraph 2-core. That is wrong for the commonest case in this sweep: a volcano whose
  crater is a single vertex with no self-loop is a **tree**, and 2-core pruning reports no rim
  at all for it. The instrument now uses the standard characterisation — floor = rational
  degree ≤ 1, height = distance to the floor, crater = the vertices of maximal height, depth
  = that maximum — and reports the 2-core separately as the genuine **rim cycle length**
  (0 when the component is a tree).

## The film

Descending walks from the crater to the floor, one frame per step, frame = the current `j`,
rendered waterfall-style: `experiments/curve_film_waterfall.png` / `.svg` (one panel per
prime, one row per walk, colour = `j/p`). Termination-depth distributions are in the output
and in `curve_film_metrics.csv`. Two volcano maps are drawn in full —
`experiments/curve_film_volcano_257.png` / `.svg` (a depth-4 volcano with a 2-vertex crater
branching binary to the floor) and `experiments/curve_film_volcano_263.png` / `.svg` — using
a radial tree layout so descending edges do not cross.

## The pre-registered question, answered

I wrote the prediction into the script before running the sweep: *depth is governed by
`v₂(f)` in `t² − 4p = f² d_K`, `|t| ≤ 2√p` bounds `f`, so I expect max depth to track
`log₂(p)/2` and **not** `v₂(p−1)`, and rim lengths to be class-group data that does not track
`v₂(p−1)` either.*

**That prediction is wrong on the headline.** The commissioned sweep:

| p | type | v₂(p−1) | log₂p | max depth | max crater | max rim cycle | #comp | #ss |
|---|---|---|---|---|---|---|---|---|
| 97 | admissible | 5 | 6.60 | 3 | 2 | 1 | 49 | 2 |
| 103 | control | 1 | 6.69 | **1** | 6 | **6** | 54 | 5 |
| 193 | admissible | 6 | 7.59 | 4 | 2 | 1 | 98 | 2 |
| 199 | control | 1 | 7.64 | **1** | 8 | **8** | 104 | 9 |
| 257 | admissible | 8 | 8.01 | 4 | 2 | 1 | 126 | 8 |
| 263 | control | 1 | 8.04 | **1** | 9 | **9** | 137 | 13 |
| 577 | admissible | 6 | 9.17 | 3 | 3 | 3 | 289 | 4 |
| 769 | admissible | 8 | 9.59 | 5 | 2 | 2 | 382 | 10 |

Over the commissioned eight: `corr(max depth, v₂) = +0.971`, `corr(max rim, v₂) = −0.910`.
The three matched pairs (near-equal `p`, opposite 2-adicity) are unambiguous on their own:
97/103, 193/199 and 257/263 give depth 3/1, 4/1, 4/1 and rim cycle 1/6, 1/8, 1/9.

**But the commissioned sweep confounds `v₂(p−1)` with `p mod 4`** — every control has
`v₂ = 1`, i.e. `p ≡ 3 mod 4`, so the two move together and the correlations above cannot
separate them. I added five primes with intermediate valuations, all `p ≡ 1 mod 4`
(101, 233, 241, 281, 337, giving `v₂ ∈ {2,3,4}`), which breaks the confound. Full sweep of
thirteen: `corr(max depth, v₂) = +0.818`, `corr(max rim cycle, v₂) = −0.664`. **Stratified to
`p ≡ 1 mod 4` (10 primes, `v₂ ∈ {2,3,4,5,6,8}`):**

| statistic | corr with v₂(p−1) | corr with log₂p |
|---|---|---|
| max depth | +0.608 | **+0.643** |
| mean depth | −0.326 | −0.807 |
| max crater | −0.228 | −0.043 |
| max rim cycle | **−0.089** | +0.168 |

By valuation, max depth / max rim cycle: `v₂=1`: 1/6, 1/8, 1/9 — `v₂=2`: 2/3 — `v₂=3`: 3/1,
4/1 — `v₂=4`: 4/2, 4/1 — `v₂=5`: 3/1 — `v₂=6`: 4/1, 3/3 — `v₂=8`: 4/1, 5/2.

**The neutral statement of the result: what the sweep sees is a STEP at `v₂ = 1` versus
`v₂ ≥ 2` — equivalently `p mod 4` — and not a gradient in `v₂(p−1)`.** Every `p ≡ 3 mod 4`
prime in the sweep has max depth exactly 1 and long rim cycles (6, 8, 9); every `p ≡ 1 mod 4`
prime has max depth 2–5 and short rim cycles (1–3). Inside the `p ≡ 1 mod 4` family the rim
statistics show no residual trend in `v₂` at all (−0.089), and the apparent depth trend
(+0.608) is matched or exceeded by plain size (+0.643) on the same ten primes. So my
prediction was right that deeper 2-adicity does not keep buying depth, and wrong that there
would be no correlation at all: there is a large one, and it is a two-valued step rather than
a response to the depth of the 2-power roots of unity.

**Elliptic shell occupancy** (optional item 5) is in the output per prime: the count of `j`
admitting a descending chain of length ≥ k, e.g. at p = 257: `{0: 23, 1: 11, 2: 5, 3: 2,
4: 1}` — roughly halving per step, as a binary descent gives.

## Fences

Elliptic lift only. Volcano / rim / crater / floor are descriptive own-knowledge names.
The correlation table is reported neutrally and is not interpreted here; the confound and
the stratified test are stated because without them the headline number (+0.971) would
overstate what the sweep can separate. Sanity: Φ₂ verified twice, models round-tripped,
edge symmetry 0 failures, supersingular counts within the closure bound. Scope: thirteen
primes between 97 and 769, degree-2 isogenies only.
