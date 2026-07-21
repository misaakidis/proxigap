# Sieber–Richter pair search, defected condensates, same-sector Poisson/gas, and the accident irreducibility profile

*2026-07-21, measurement-and-verification agent. Four experiments (three planned + Experiment 4
added mid-flight by the orchestrator from `ess_shadow_framing.md` §4.1, with the 2-adic-depth
addendum). Scripts: `experiments/sr_pair_search.py` (Exps 1, 4; subcommands n16 / n32 / z0 / irr /
n64 / depth), `experiments/defected_condensate.py` (Exp 2), `experiments/poisson_gas_same_sector.py`
(Exp 3; small / n32 / m16 / zero). Raw JSON in the session scratchpad (`sr_pairs_*.json`,
`sr_irr_*.json`, `sr_depth.json`, `pg_*.json`, `defected_condensate.json`).*

**Conventions** (as `what_the_blocks_are.md`): exponent coordinates `μ_n ≅ ℤ/n` via a cached
generator; `d₀` = least power of 2 exceeding `w`; `B = n/d₀` blocks = residue classes mod `B`;
block-free = no full block; `E_w = (p_1,…,p_w)` mod `p`. **Units**: fibre sizes and pair counts
are SUBSET counts / unordered subset pairs unless marked `or` = orbit units (`/n`; caveat: a few
short-orbit configurations make `/n` fractional — those rows say so). **Sectors** under the
`μ_n`-dilation `z_j → c^j z_j`: `zero` (z=0), `short` (all nonzero coordinates at even index j ⇒
stabiliser > 1), `bulk`.

**Prime bands** (p_min discipline; exact lists): n=16: [17, 97, 113, 193, 241, 257, 337, 353,
401, 433, 449, 577, 3041, 12049] (14). n=32: [97, 193, 257, 353, 449, 577, 641, 673, 769, 929,
3041, 12097] (12; w=5 rows use the first 8). n=64: the 25 smallest p ≡ 1 mod 64 (193 … 6337)
plus 7937 (26 total). w=2 appears only as flagged continuity rows (degenerate corner).

**Validations run before trusting anything**: (i) exact DP/enumeration totals asserted =
`C(n,m)` throughout; (ii) the z=0 MITM validated against brute force (n=16, 3 primes) and an
independent non-block-aligned split (n=32, 2 primes), and against the corpus's own `g00_mitm`
(n=64, 3 primes) — all exact matches; (iii) separation lemma `|M∖M′| ≥ w+1` asserted on every
pair processed (0 violations after the coordinate-cache fix below); (iv) the m=6/m=8 all-pair
census at n=16, w=3 reproduces the p-independent char-0 pair counts (168 / 423 at p = 97, 193,
257) with every pair char-0-structural.

> ⚠ **Bug caught mid-session, worth recording**: `Nsp_prime_dependence.mu_list` draws a *random*
> subgroup generator per call. Any script calling it twice for one prime (e.g. once for member
> enumeration, once for pair decomposition) silently mixes two exponent coordinate systems; the
> first z=0 run produced garbage that announced itself via impossible decompositions (the full
> pair not vanishing) and a separation-lemma "violation". Fixed by a per-(p,n) cache
> (`sr_pair_search.mu_cached`). Anything downstream that composes two `mu_list` calls should be
> audited for the same defect.

---

## 1. Experiment 1 — Sieber–Richter pair search: CLEAN NEGATIVE, with the correlated families exactly the sector-locked dilation orbits

Protocol: enumerate all fibres of `E_w`, extract same-fibre pairs with BOTH members block-free,
measure `D = M Δ M′` (size, block profile), test explicit moves (rotation `M′ = cM` in exponent
coords `B = A + t`; antipodal `t = n/2`; reflection; Galois `B = uA`, u odd; char-0 structural
equality in `ℤ[ζ_n]`; single-block transport), compare against the null model (random block-free
pairs with the same `|M∖M′|`, no fibre condition; 4000 samples per k).

**[DERIV, verified in data] Move–sector lock.** A dilation pair `(M, cM)` shares a fibre iff
`p_j(M)(c^j − 1) ≡ 0` for all `j ≤ w`. Hence rotation moves exist only where the corresponding
`p_j` vanish: full rotations only at `z = 0`, antipodal moves only on the `p_odd = 0` (short)
sector, and **no algebraic move is available in the bulk**. Measured: every rotation/antipodal
pair found lives in the zero/short sectors; bulk move fractions are at or below the null rate.

**[MEASURED] n=16, w=3 (d₀=4, B=4), m ∈ {4,…,8}, 14 primes:** block-free same-fibre pairs exist
**only at p = 17 = p_min** (= n+1, μ_16 = F_17^×). For every p ≥ 97 the block-free pair count is
**exactly 0** at every m; all same-fibre pairs are char-0 condensate pairs (168 at m=6, 423 at
m=8, p-independent, 100% char-0-structural — verified by an independent brute-force census).

**[MEASURED] n=32, w=3 (B=8), m ∈ {4,6,8}; w=5 (B=4), m=8; full bands.** Block-free pairs exist
at all small primes (e.g. m=8, w=3: 58.2M pairs at p=97 down to 256 at p=3041, 0 at p=12097;
w=5 m=8: 4824 at p=97, ≤ 48 for p ≥ 193, 0 at 3 of 8 primes). Findings, uniform across cells:

- **|D| distribution = null.** E.g. m=8, w=3, p=97 (20000 sampled pairs):
  measured k=|M∖M′| fractions 6.5 / 23.2 / 36.4 / 27.0 / 7.0 % at k=4..8 vs null
  7.2 / 22.9 / 36.3 / 26.6 / 7.1 %. No concentration at the minimal move k = w+1.
- **Moves ≈ 0%**: rotation ≤ 0.14% of sampled pairs, and *only* in zero/short sectors;
  reflection = 0; char-0 = 0 (impossible among block-free pairs, by Claim A of
  `ess_shadow_framing.md` — a char-0 collision is block-constant, and a full block inside M
  contradicts block-freeness; the data confirms 0 across ~200k sampled pairs); Galois `u·A = B`
  at ≤ 0.6% (116/20000 at p=641, m=8 — the only cell above 0.03%; Galois does not preserve
  fibres in general, these are coincidences at null-compatible order).
- **Block profile of D = null**: blocks-touched histograms match the random model
  (D spreads over 5–8 of the 8 blocks; single-block transport ≈ 0).
- **Connectivity**: within the 3 largest block-free fibres per cell, the graph under
  minimal-|D| edges is usually connected at p=97 but frequently disconnected at mid-band primes
  (0/3 at p=193, 257, 449 for m=8) — no single move type generates fibres.

**[MEASURED] z=0 fibre at m = n/2 = 16, n=32, w=3, full band (12 primes):** the block-free
members number 480 (p=97), 128 (p=193), and **0 for every p ≥ 257**. Their pairs: |D| matches
the null shape with two exceptions — a rotation/antipodal family at 0.7% (sector-locked, as
predicted: z=0 admits all rotations) and a k=16 (disjoint) excess ≈ 1000× null mass but only
0.2–0.8% absolute. Defect scores (Σ_blocks min(fill, missing)) of the z=0 block-free members:
8–16 at p=97, i.e. **maximally far from full-block unions** (near-condensate would be ≤ 4).

> **Verdict (Exp 1): clean negative.** There is no small explicit move generating sporadic
> families. The only correlated pair families are the μ_n-dilation orbits, which are
> sector-locked to zero/short and were already known (they are the symmetry, not a new
> mechanism). Symmetric differences of gas pairs are statistically indistinguishable from
> random same-size block-free pairs — in |D|, in block profile, and in move content.

---

## 2. Experiment 2 — defected condensates do NOT feed the gas

Constructions at `m = t·d₀` (each used block defected, so block-free by construction):
`swap1` (1 element out of each used block into unused blocks), `swap2` (2+1…), `antipode`
(an antipodal pair — always inside one block since `B | n/2` — moved to an unused block).
Fibre sizes at the resulting z vs the same measurement through random block-free M
(size-biased identically, so directly comparable), full bands.

**[MEASURED] n=16 w=3 m∈{4,8}; n=32 w=3 m=8; n=32 w=5 m=8; n=32 w=3/w=5 m=16 (6 primes each):**

- `swap1` / `swap2`: `G_bf(z_defected)` ≈ `G_bf(z_random-bf)` to within a few percent at every
  (n, w, m, p). Example (n=32, w=3, m=16, p=97): swap1 416.6, swap2 415.7, random-bf 415.3.
  At m=8 cells the numbers are 1.00–1.02 vs 1.00–1.01. **No enhancement.**
- `antipode`: deviates from baseline in BOTH directions (m=8: ×1.15–1.75 up; m=16: 483 vs 415
  at p=97 but 45 vs 54 at p=193, 14 vs 23 at p=257, 10 vs 5 at p=449) — a **sector effect**,
  not enhancement: the antipode pattern keeps M a union of antipodal pairs, so `p_odd(M) = 0`
  and z lands in the short sector, whose occupancy has larger relative fluctuations (Exp 3:
  short-sector Fano 2.07 at m=16, p=97, sub-Poisson elsewhere). Not a near-condensate effect.
- Cross-check from the other side: members of the **largest** block-free fibres have defect
  scores at the maximum possible value (8 at n=32, m=8 — i.e. no element in any near-full
  block), identical to random block-free subsets.

> **Verdict (Exp 2): the gas is not defected condensate.** Large block-free fibres are not fed
> by near-block configurations, and defected condensates sit in fibres of ordinary size.
> The only systematic elevation is the known short-sector (antipodal) enrichment.

---

## 3. Experiment 3 — Poisson vs gas, same sector: TENSION RESOLVED (sector mismatch + w=2 degeneracy), with one sharp new fact

Both statistics on the same objects: full fibre table split into `G(z)` (all) and `G_bf(z)`
(block-free members only), per sector, per prime, exact. n=16 all m (14 primes); n=32
m ∈ {4,6,8} × w ∈ {2,3,5} (12/8 primes); n=32 m=16 w=3 dense tables at p = 97, 193 plus
z=0-only across the full band and m ∈ {8,12,16,20,24}.

**What the old measurements actually were:** the corpus's Poisson claims (`gas_large_s.md`,
`fibre_distribution_exact.py` Fano_off ≈ 1) were **w=2, off the z=0 cell, all strata**; the
growing-gas claims (`N_sp`) were **w=2, at the z=0 cell**. Different sectors, degenerate w. The
suspicion in `PHYSICS_REALITIES.md` §3(a) was correct.

**[MEASURED] Same-sector results at w=3 (blocks identical to w=2, so the comparison isolates
the extra constraint):**

- **Bulk sector is Poisson or sub-Poisson everywhere**: Fano(G_bf, bulk) = 0.89–1.00 across all
  (n=32, m ≤ 8) cells and every prime; max(G_bf, bulk) ≤ Poisson-EV in every row. At the dense
  m=16 tables: Fano 0.65 (p=97), 0.86 (p=193) — *sub*-Poisson (crystallised, high occupancy),
  bulk max 488 ≤ EV 515.
- **The gas is confined to the zero/short sectors and to the smallest primes.** z=0 block-free
  counts (subset units), n=32, w=3, band order [97,…,12097]:
  - m=8: 16, then 0 × 11 primes (P[Pois ≥ 16] = 0.11 at p=97 — not significant);
  - m=12: 272, 48, 0, 16, 0, 16, 0 × 6;
  - m=16: 480, 128, then 0 × 10;
  - m=20: 96, 32, 0 × 10; m=24: 0 × 12.
- **The one sharp positive**: at m=16, p=193, `G_bf(0) = 128` against bulk-bf mean 52.6 and
  bulk max 87 — a z=0 excess (subset-level Poisson tail 1.2e-18), **entirely gone by p=257**. At
  p=97 the excess is marginal (480 vs bulk mean 414, bulk max 488). So the z=0 gas is real but
  it is a **small-p, distinguished-sector phenomenon**, not a property of the block-free bulk.
  > ⚠ **CORRECTED in §8.3**: the z=0 cell receives whole dilation orbits as quanta, so
  > subset-level tails overstate significance by the orbit factor; at event level this row is
  > 4 events vs mean 1.64 (P = 0.085) and the w=2 tails below dissolve similarly. §8.3 is the
  > authoritative version of every z=0 tail in this section.
- **w=5 (B=4): the z=0 gas is identically zero** for m ∈ {8,12,16,20,24} at all 12 primes
  (`G(0) = Λ₀` exactly, every row).
- Free cross-check: **complement duality verified exactly on G(0)** — the m=12 and m=20 rows
  (and m=8 vs m=24) have identical `G(0)` at every prime (e.g. 392/392, 104/104, 72/72), while
  the block-free split is not dual-invariant (272 vs 96 at p=97), as it must be: the complement
  of "no full block" is "no empty block".
- **Short sector**: sub-Poisson at low density (Fano 0.16–0.8), over-dispersed at m=16, p=97
  (Fano 2.07) — the antipodal enrichment; it carries the Exp-2 antipode elevation.
- **w=2 continuity rows** (⚠ degenerate corner, `Λ₀` exponential at m≈n/2 — never
  challenge-regime evidence): the same-sector comparison shows the tension is *real* at w=2:
  G_bf(0) = 1232 (p=97), 320 (p=193), 64 (p=929) at n=32, m=8, all extreme outliers of the
  bulk law (P down to 7e-26). N_sp growth with m is reproduced (0 / 5 / 38.5 orbit units at
  m=4/6/8, p=97). **This entire structure is deleted by one extra constraint**: at w=3 the same
  cells give 0 / 0 / 0.5 orbit units.

> **Verdict (Exp 3): tension resolved — it was a sector mismatch compounded by w=2.**
> Earlier Poisson statistics were measured off z=0 (bulk), the gas at z=0; on the common
> sector: the bulk is Poisson/sub-Poisson with max ≤ Poisson-EV at every w (no gas in the
> bulk — the integrable/diagonal picture is *correct there*), while the z=0/short sectors carry
> a genuine non-Poisson excess that (i) decays rapidly in p (at n=32, w=3: large only at
> p ∈ {97, 193}; ≤ 16 subsets at scattered primes to 577; zero at every p ≥ 641),
> (ii) shrinks with w (large at w=2, marginal at w=3, identically zero at w=5), and
> (iii) is invisible to any off-zero statistic. Poisson-level statistics and the gas coexist
> because they live on different sectors; neither retracts the other. The quantum-chaos lens
> keeps predictive content for the bulk only; the Sieber–Richter mechanism is empty there
> (consistent with Exp 1's clean negative), and the z=0 excess is condensate-adjacent
> arithmetic, not orbit-pair physics.

---

## 4. Experiment 4 — irreducibility profile of mod-p accidents (orchestrator addition, `ess_shadow_framing.md` §4.1)

For each same-fibre block-free pair, all `2^{|A|}·2^{|B|}` sub-pairs `(S ⊆ A, S′ ⊆ B)` tested
for mod-p system vanishing (`p_j(S) ≡ p_j(S′)`, j ≤ w); minimal (irreducible) accidents
extracted; greedy max disjoint packing t; 2-adic depth `Q = n / gcd(n, exponent differences of
the accident support)` per accident (orchestrator addendum).

**[MEASURED] n=32 all-z (w=3 m∈{6,8}, w=5 m=8, full bands, 1500 pairs/cell):**

- **Collisions are whole-irreducible: 99.4–100% in every cell.** t=1 almost always
  (t=2 in ≤ 0.6%); "covered" is trivially 100% because the single accident is the whole pair.
- **Accident size grows with m**: max-accident-size mass sits at 10–12 (m=6), 12–16 (m=8),
  14–20 (m=16, z=0) — i.e. ≈ |D| ≈ 2·(typical |M∖M′|), tracking m, not O(1).
- At z=0 (m=16): 89% (p=97) and 99.5% (p=193) whole-irreducible; the accident-size mode is
  8+8, extending to 10+10.

**[MEASURED] n=64, m=6, z=0 (the recorded sporadic population), w=2 ⚠ and w=3, 26 primes:**

- At w=2 the profile *looks* different — only 32–46% whole-irreducible, t=2 majority — but the
  decomposition is the **structural z=0 split**: disjoint pairs decompose as (M,∅) + (∅,M′)
  ('0+6'/'6+0' accidents), each member being itself a vanishing configuration. The overlapping
  cores (5+5, 4+4) are again irreducible. Genuinely small accidents (2+3, 2+4, 3+3) exist but
  are a few percent. At w=3 (3 smallest primes only — gas empty elsewhere): accidents 2+4/4+2
  and 4+4, plus the 0+6/6+0 splits; nothing below total size 6.

> **Verdict (Exp 4): sporadics are irreducible accidents of size Θ(m), not combinations of a
> bounded dictionary.** By `ess_shadow_framing.md` §4.1's own criterion this kills consequence
> (b): m-uniformity does NOT factor as (bounded accident size) × (O(log n) disjointness) — the
> accidents themselves grow with m. The disjoint-accident count t stayed ≤ 2 everywhere
> (comfortably within the O(log n) necessary condition of (a); no tension with (R★) from this
> side). The "explicit move" of Exp 1, had it existed, would have been a bounded irreducible
> accident; its absence and the Θ(m) accident size are the same negative seen twice.

### 4a. 2-adic depth of accidents (addendum)

`Q` = lcm of orders of ratios across the accident support; prediction from
`sweep32_consequences.md` §1: every minimal accident satisfies `p ≤ k^{φ(Q)}`
(k = |S|+|S′|), i.e. bounded-size accidents must be 2-adically deep. Frontier statistic
`r = ln p / (φ(Q) ln k)` (prediction r ≤ 1; r ≈ 1 = near-extremal/structured).

**[MEASURED]** (40 cells: n=32 all-z w=3 m∈{6,8} and w=5 m=8 full bands; n=32 z=0 m=16 at
p=97,193; n=64 m=6 z=0 at 13 primes incl. 7937; 500 pairs/cell; `sr_depth.json`):

- **Every accident sits at (near-)maximal depth**: Q = n in ~all cases (n=32: Q=32 for 100% of
  ~15,000 accidents measured; n=64: Q=64 for 93–100%, the remainder Q=32 — support inside one
  parity class, i.e. the μ_{n/2} subgrid — appearing only at w=2 and small k).
- **The frontier is never approached**: global r_max = 0.270 (n=64, p=7937 — its unusually
  small k=4 accidents at full depth Q=64), typical r ≈ 0.10–0.19; **0 of ~25,000 accidents
  exceed r = 0.8, none violate r ≤ 1**. The prediction `p ≤ k^{φ(Q)}` holds with 4–10× slack
  in the exponent everywhere.
- Contrapositive check: shallow accidents that WOULD violate the bound (e.g. k=4 with Q ≤ 8 at
  p = 7937, needing `p ≤ 4^{φ(8)} = 256`) are indeed absent — the small accidents that exist
  are exactly the maximally deep ones.
- **Depth correlates with block spread**: at n=64, w=2 the Q=64 accidents touch 5–6 blocks
  (mode) while the rare Q=32 accidents touch 3 — shallower = more block-concentrated,
  consistent with "structure lives at low depth", but even those sit far inside the bound.

> **Verdict (4a): accidents are 2-adically deep and norm-generic.** The accident-depth
> inequality is respected with large slack; nothing sits near the extremal frontier, so the
> measured gas gives no sign of the norm-extremal structured accidents that a depth-based
> classification would need to rule out separately. Together with the Θ(m) size profile:
> the gas is deep, big, and structureless — in the 2-adic direction too.

---

## 5. Bonus: the p = 7937 outlier (HANDOFF §7 lead 5) independently verified

n=64, m=6, z=0, w=2, 26 primes, MITM validated against `g00_mitm`. In orbit units
(`Λ₀ = 0` here; all z=0 members are block-free — the m=6 intermediate stratum is arithmetically
impossible since `x + y ≡ x² + y² ≡ 0 (mod p)` has no solution on μ_n for odd p):

- Band profile: N_sp = 33.5, 21.5, 7.5, 4.0, 2.0, 2.0, 1.0, 0, 2.0, 0 at the 10 smallest primes
  (193…1601), then 0 for 10 of the next 11 primes up to 6337, **except** p=4993 (N_sp=1) and
  **p=7937 (N_sp=3, G(0)=192 subsets)**.
- So the outlier is REAL — it interrupts an otherwise-dead stretch of the band — but small
  (3 orbits; the units conflation the HANDOFF warned about is avoided here: 192 subsets = 3
  orbits of size 64). It is **w=2 only**: at w=3 the z=0 gas at n=64, m=6 is 0 at p=7937 (and
  0 everywhere except N_sp=0.5-with-short-orbit-caveat at p=193, 257, 449).
- Its pair decomposition is the most "composite" of the whole corpus: 32% whole-irreducible,
  with unusually many small accidents (1+3, 3+1, 2+4, 4+2, 3+3) — consistent with a few small
  arithmetic coincidences at this prime combining, rather than one large one.

---

## 6. Compact summary for the orchestrator

1. **Exp 1 (SR pairs): clean negative.** No explicit move; |D| and block profiles = null model;
   the only correlated families are the sector-locked dilation orbits (zero/short sectors,
   ≤ 0.7% of pair mass at z=0, 0 in the bulk). n=16 w=3: the gas pair phenomenon exists only at
   p_min = 17.
2. **Exp 2 (defected condensate): negative.** Defected-condensate fibres = random block-free
   fibres (ratios 0.99–1.02); the antipode pattern's ×1.2–1.7 is the short-sector effect;
   max-fibre members are maximally far from block structure.
3. **Exp 3 (Poisson vs gas): resolved — sector mismatch + w=2.** Bulk block-free statistics are
   Poisson/sub-Poisson with max ≤ Poisson-EV at every w measured (2, 3, 5), every prime, both n.
   The gas is a zero/short-sector, small-p, small-w phenomenon: at w=3, n=32 it survives only at
   p ∈ {97, 193} (sharp instance: m=16, p=193: G_bf(0)=128 vs bulk max 87, P ≈ 1e-18, gone at
   p ≥ 257); at w=5 it is identically zero. Berry–Tabor/diagonal reasoning applies to the bulk
   and is consistent there; it never described the z=0 sector.
4. **Exp 4 (irreducibility): accidents are whole-irreducible with size Θ(m)** (99.4–100% in
   every all-z cell; z=0: 89–99.5%); t ≤ 2 always. The ess §4.1(b) factoring (bounded accidents
   × log-disjointness) is dead on arrival; §4.1(a)'s necessary condition is comfortably
   satisfied. Depth addendum: all accidents at (near-)maximal 2-adic depth Q ≈ n; frontier
   statistic r = ln p / (φ(Q) ln k) ≤ 0.27 across ~25,000 accidents, 40 cells (prediction
   r ≤ 1) — the sweep32 accident-depth inequality holds with 4–10× exponent slack; no
   norm-extremal accidents exist in the measured range.
5. **p=7937 verified** (w=2 only, N_sp = 3 orbit units, 26-prime band recorded).

---

## 7. Kill-tests for the large-p rigidity theorem candidate (`heights_and_the_window.md` §8.4)

*Added on orchestrator instruction, after Exps 1–4. Script:
`experiments/rigidity_killtests.py`; raw JSON `rigidity_killtests.json` (scratchpad). Corrected
thresholds per §7(c1); the tested structure is antipodal SYMMETRY `f_D(e+n/2) = +f_D(e)` per
§7(c2). A parallel re-audit agent owns `experiments/rung_descent_check.py`; no file overlap.*

**Verdicts: TEST 1 SURVIVES, TEST 2 SURVIVES, TEST 3 SURVIVES — with an explicit power
caveat (below).** No counterexample exists; the `counterexamples` list in the JSON is empty
above threshold.

**TEST 1 (flat threshold, n=16, w=4, γ=1/4).** [MEASURED, exhaustive] m ∈ {4,6,8} (m=6,8 added
for power; thresholds 20.0 / 22.3 / 24.0 bits at k ≤ 2m), 15 primes ≡ 1 mod 16: continuity band
[17, 97, 113, 193, 241, 257, 337, 353] plus flat band [65537, 131249, 262193, 2097169, 4194353,
16777441, 67108913] (2^16–2^26). Every same-fibre pair of every fibre checked for symmetry.
Above threshold: 8 rows, **2 pairs total, both symmetric AND coset-structured** — they are the
deterministic m=8 block exchange {even exponents} ↔ {odd exponents} (the Λ₀ = C(2,1) = 2
class), present at every prime from 97 to 2^50. **0 violations above threshold.**

**TEST 2 (recursive threshold, same cell).** [MEASURED, exhaustive] Primes 2199023255617
(2^41), 35184372088961 (2^45), 1125899906842769 (2^50); recursive thresholds 40.0 / 44.7 / 48.0
bits at m = 4/6/8. Above threshold (6 rows): m=4, m=6 fibres are **all singletons** (0 pairs —
as §8 predicts, since coset-constant nonzero `f_D` is impossible at m < d₀ = 8); at m=8, p=2^50
exactly ONE collision pair exists and it is the block exchange, coset-constant as required.
**0 non-coset pairs above threshold.**

**TEST 3 (n=32, w=8, γ=1/4, m=6).** [MEASURED, exhaustive over all C(32,6) = 906192 subsets]
p = 131297 (17.0 bits, below thr 22.3) and p = 16777441 (24.0 bits, above): **0 collision pairs
at either prime** (syndromes are 8-tuples; annealed expectation 5e-30 / 7e-47).

**Continuity table (§8.4 test 3) — violation rate vs p, n=16, w=4** (the only rows in any cell
where accidental collisions exist at all):

| p | bits | m=6 pairs (asym) | m=8 pairs (asym) |
|---|---|---|---|
| 17 (=p_min=n+1 ⚠) | 4.1 | 40 (40 = 100%) | 241 (240; the 1 symmetric = block exchange) |
| 97 … 2^50 | 6.6–50 | 0 | 1 (block exchange only, 0 asym) |

So below threshold the permitted violations are real and in fact **dominant** at p=17 — and the
entire accidental-collision phenomenon at this cell dies by p = 97, i.e. **the truth outruns
the flat threshold (2^20) by a factor ≈ 2^13 in p** at this cell, matching §8.2's "truth far
stronger than the theorem" reading. Also note m=4, p=17: annealed expectation 19.8 pairs,
measured 0 — a strong sub-annealed suppression at the degenerate corner (recorded, not
interpreted).

**Power caveat (must travel with "SURVIVES").** [DERIV] In the flat phase,
`w·log₂p > 2n(1+½log₂k) ≥ log₂ C(n,m)² ≥ log₂(#pairs)`, so the annealed expected number of
accidental collisions is < 1 for the entire ensemble — above threshold the only collisions that
can exist at all are arithmetic conspiracies (which is exactly what the theorem excludes) or
the deterministic coset exchanges (which it permits). The tests therefore have one-sided power:
a REFUTED verdict would have been decisive; SURVIVES confirms the two deterministic predictions
(singleton fibres at m < d₀, exactly the block-exchange class at m = 8, persisting to 2^50) and
finds no conspiracy, but cannot distinguish the theorem from the (measured) stronger truth. The
E_ann column is recorded per row in the JSON for exactly this reason.

---

## 8. Block-free syndrome repulsion: mostly a units artifact, a real few-sigma residue (`exponent_race.md` §4 caveat resolved)

*Orchestrator follow-up. Script `experiments/bf_repulsion_null.py` (n16 / dense / zero); JSON
`bf_repulsion_null.json` (scratchpad). This section also CORRECTS the z=0 tail bounds of §3
(see 8.3) — same units-hygiene class as the corpus's 54× orbit-floor conflation.*

### 8.1 The null: what conditioning can and cannot do [DERIV]

- **(F1)** Among iid-marginal nulls, the uniform marginal MINIMISES
  `E[pairs] = C(N_bf,2)·Σ_z q_z²` (Cauchy–Schwarz). Conditioning on any non-uniform syndrome
  marginal only RAISES the expectation — **non-uniformity cannot explain a collision deficit.**
  The requested empirical-marginal null is also unusable in practice:
  `E[Σ q̂_z²] = Σq² + (1−Σq²)/N` [DERIV], and with `N ≈ 10⁴` samples in `p³ ≈ 10⁶–10⁸` cells the
  shot-noise term dominates the signal by 1–4 orders (the computed `E_F ≈ 3900–4900`,
  p-independent, is exactly the condensate self-pair noise — recorded in the JSON as
  `E_F_shotnoise` to document the failure). **Recorded null choice: the uniform floor `E_U`,
  legitimate by (F1), quantised per (F2).**
- **(F2) Dilation quantisation.** Block-freeness and fibres are μ_n-equivariant, so accidental
  collisions arrive in multiplets of ~n subset pairs (one orbit-collision event = one pair per
  cell of the shared syndrome orbit). The Poissonizable unit is the ORBIT EVENT:
  `E_ev = E_pairs / mean-orbit-size` (orbit counts measured exactly at n=16: 486 orbits of 7744
  bf subsets at m=6, 682 of 10896 at m=8, i.e. mean sizes 15.93 / 15.98). At m = n/2, complement
  duality can pair up to half the events (conservative /2 reported).

### 8.2 Verdict (c): the naive anomaly was 16× units-inflated; a genuine few-sigma repulsion remains

**[MEASURED] n=16, w=3, m∈{6,8}, p∈{97,113,193,241,257}, exhaustive.** Observed accidental
(block-free) pairs: 0 in all 10 cells. Floor-null orbit events `E_ev = E_U/16`:

| m | E_ev at p=97,113,193,241,257 | band total | P(0 everywhere) |
|---|---|---|---|
| 6 | 2.06, 1.30, 0.26, 0.13, 0.11 | 3.87 | 2.1e-2 |
| 8 | 4.07, 2.58, 0.52, 0.27, 0.22 | 7.65 (3.82 compl.-conserv.) | 4.8e-4 (2.2e-2) |

So "expected ≈ 92, saw 0" (exponent_race §4) is really "expected ≈ 4 orbit events at p=97, saw
0"; across the band and both m, P(0) ≈ 5e-4..2e-2 conservative. **Repulsion is real but at the
2.5–3.5σ scale, not the e⁻⁹² scale — the naive heuristic overstated the significance by ~10²⁵.**
By (F1) no marginal-conditioning can undo the residue; by (F2) no further exact symmetry we
know of can quantise it away (Galois does not preserve the window; reflection/inversion do not
preserve fibres).

### 8.3 CORRECTION to §3's z=0 tail bounds, and the z=0 record re-read at event level

The z=0 cell is the dilation fixed point: a whole subset-orbit lands there or none of it, so
z=0 occupancy arrives in quanta of ~n subsets and the subset-level Poisson tails previously
quoted in §3 are wrong by the orbit factor. Corrected [MEASURED, orbit decomposition of the
actual z=0 members — see table below]:

| cell | G_bf(0) subsets | orbit events (sizes) | E_ev = N_orb/p^w | P[Pois ≥ obs] | previously quoted (subset-level) |
|---|---|---|---|---|---|
| n=32 w=3 m=16 p=97 | 480 | 15 (32×15) | 12.94 | 0.32 | 8.5e-4 |
| … p=193 | 128 | 4 (32×4) | 1.64 | 0.085 | **1.2e-18** |
| … p=257 | 0 | 0 | 0.70 | (P(0)=0.50) | — ("expected 18/22, saw 0") |
| … p=449 | 0 | 0 | 0.13 | (P(0)=0.88) | — |
| n=32 w=2 m=8 p=97 ⚠w2 | 1232 | 39 (32×38, 16×1) | 34.39 | 0.24 | 5.3e-5 |
| … p=193 ⚠w2 | 320 | 10 (32×10) | 8.69 | 0.37 | 7.3e-3 |
| … p=929 ⚠w2 | 64 | 2 (32×2) | 0.375 | 0.055 | **6.8e-26** |

**The headline z=0 "outliers" dissolve**: every previously extreme subset-level tail becomes an
event-level tail between 0.055 and 0.5 — the z=0 gas is **consistent with the uniform floor
null once orbit-quantised**, at both w=2 and w=3, at every prime measured. The qualitative §3
verdict (gas confined to zero/short sectors, dying in p and w; bulk Poisson) is UNCHANGED — it
rests on means and exact zeros, not tails — but there is **no super-null concentration at z=0**:
`N_sp` growth with m at w=2 tracks the annealed mean `C(n,m)/p^w`, and the "gas death" at
p ≥ 257 (w=3) happens exactly where the floor expectation drops below 1 event (0.70 at p=257).
The second exponent_race §4 datum ("expected ≈ 18 at z=0, p=257, saw 0") is at 0.70 expected
events: **no anomaly whatsoever**.

### 8.4 Scale of the dense-cell repulsion, and (d) its p-trend

**[MEASURED] n=32, w=3, m=16, dense bulk-sector tables** (block-free counts; bulk = generic
dilation sector; cell-level Fano = orbit-level Fano since orbit cells carry equal counts):

| p | bulk mean_bf | Fano_bf | 1−F (repulsion scale) | obs/E_U pairs |
|---|---|---|---|---|
| 97 | 414.19 | 0.6511 | 0.349 | 0.99916 |
| 193 | 52.58 | 0.8576 | 0.142 | 0.99729 |
| 257 | 22.27 | 0.9038 | 0.096 | 0.99568 |
| 449 | 4.18 | 0.9339 | 0.066 | 0.98417 |

Two opposite trends, both real and both recorded ((d) has a two-sided answer):

- the **variance deficit `1−F` decays with p** (0.35 → 0.14 → 0.10 → 0.066): as an absolute
  Fano statement the bf cloud approaches Poisson from below as it sparsifies;
- the **relative pair-count deficit `≈ (1−F)/mean` GROWS with p** (0.08% → 0.27% → 0.43% →
  1.58%): the fraction of floor-expected collisions that fail to occur increases toward the
  death threshold, continuing smoothly into the sparse regime where it reaches ~100% of the
  ~4 expected events at n=16 (8.2). Sub-uniform pair counts are impossible under any iid null
  (F1), and at these pair volumes the deficits are far outside counting noise — the bf cloud is
  genuinely (mildly) hyperuniform, increasingly so in relative terms as cells sparsify.

### 8.5 Answer for `exponent_race.md` §5

**(c) verdict: the anomaly as stated was a units artifact; a genuine but mild repulsion
remains.** The "0 vs 92" heuristic was inflated 16× by orbit quantisation and read as if each
pair were an independent event; correctly quantised, the n=16 zero-collision band is a
2.5–3.5σ residue (P ≈ 5e-4 raw, ≈ 2e-2 complement-conservative), and every z=0 "outlier" in the
corpus is null-consistent at event level. What is available for a collective argument is the
measured hyperuniformity: relative pair deficit growing from 0.08% (dense) to 1.6% approaching
the death threshold, plus total suppression of the O(4)-event floor at n=16. This is real
structure — sub-uniform is impossible for any iid model — but it is a **percent-scale, not
log-n-scale, effect at the feasible cells**, and its absolute variance signature fades with p.
Leaning a factor-`log n` collective argument on it requires believing the relative-deficit
growth continues for many more octaves of p; the present data neither establishes nor rules
that out. The honest summary: **the truth sits just below the uniform floor, and the floor
itself (with orbit quantisation) already explains gas death and every z=0 record.**
