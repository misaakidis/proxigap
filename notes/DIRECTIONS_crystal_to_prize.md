# DIRECTIONS — what the code-crystal framing gives for proving the prize
**2026-08-12.** Two brainstorm rounds, consolidated. Verification script
`experiments/entropy_radius_unification.py`, data `notes/data_entropy_radius_unification.txt`.
Envelope reference: `notes/prize_claim_envelopes_in_phase.md`; refs landscape:
`refs/REFS_THE_LANDSCAPE.md` (primary chain now fully digested).

---

## 0. THE UNIFICATION — the headline of this round **[M]**

Round 1 flagged an apparent kill: the crystal's comb-period conjecture
`δ* = 1/2 − 1/256 − 1/n ≈ 0.4961` sits *above* the banked C–S proved-fail `0.4950`.
**Measured today: there is no contradiction — there is an identity.**

Define the **entropy radius** `δ_E(ρ, q, n)` by `H_q(δ_E) = 1 − ρ − 128/(n·log₂q)` — the radius
where the annealed count of near words on a line crosses `2^{−128}·q` (CS25 Lemma 1's upper
bound `q^{(H_q(δ)−1+ρ)n}`). Then:

| | ρ=1/2 | ρ=1/4 | ρ=1/8 | ρ=1/16 |
|---|---|---|---|---|
| banked C–S proved-fail (witness `log₂p=199.9, n=2^41`) | 0.4950 | 0.7459 | 0.8722 | 0.9358 |
| `δ_E` at that witness cell | **0.4950** | **0.7459** | **0.8722** | **0.9358** |
| `δ_E` at the **prize cell** (`n=2^20, log₂q=255`) | **0.49608** | **0.74680** | **0.87284** | **0.93616** |

**4/4 exact.** The banked attack envelope *is* the entropy radius evaluated at the witness cell.
And at the boundary `log₂q = u* = 256`, `ρ = 1/2`:

> `δ_E = 0.4960934` vs comb conjecture `1/2 − 1/256 − 1/n = 0.4960928` — **agreement to 6.5e−7.**

Three consequences:

1. **The comb-period conjecture is the gas entropy radius evaluated at the phase boundary.**
   `1/2 − 1/u*` with `u* = 256` is not a separate crystal prediction — it is `H_q^{-1}(1−ρ)` at
   `log₂q = 256`, to leading order. Gas and crystal predict the *same* `δ*` at the prize. The
   corpus's two frameworks were one framework observed at two cells.
2. **The witness-reconciliation task (landscape §0) partially resolves**: the recent attack-side
   rounds and the banked envelope differ only by which cell the entropy radius is evaluated at.
   Everything must be restated at the prize cell; the table above is that restatement.
3. **The candidate closed-form answer to the prize is now on the table:**
   > **`δ*(ρ) = H_q^{-1}(1 − ρ − 128/(n log₂ q)) − Θ(1/n)`**, i.e. `≈ {0.4961, 0.7468, 0.8728, 0.9362}`
   > at the four rates, with the `Θ(1/n)` slack constant to be extracted from CS25 Thm 1's
   > `g(·)`/polynomial factors at the exact cell.
   The attack half of this claim is CS25 Thm 1/Cor 1 — **exact, single-field, domain-agnostic
   combinatorics, checkable at the prize cell today.** The entire remaining content of the prize
   is the bound half: climb from the banked proved-safe **0.4180** to **0.4961**.

**Division of labor, stated once:** *the gas owns the attack side; the crystal owns the bound
side.* The crystal doesn't need to find attacks (its own Bragg peaks lose to the gas — KKH at
`s=256` needs gap 8192 vs gas 4157). Its job is to prove that on smooth domains **nothing beats
the gas below `δ_E`**: worst-case `≤` annealed·poly. That is the missing lemma, named:

> **LEMMA NSA (No Super-Annealed lines).** For `𝒞 = RS[𝔽_q, H, k]`, `H` smooth multiplicative,
> and every `δ < δ_E − Θ(1/n)`: for all `u₀,u₁` with `Δ(u₁,𝒞) > δ`,
> `|{z : Δ(u₀+zu₁,𝒞) ≤ δ}| ≤ poly(n)·q^{(H_q(δ)−1+ρ)n}·q`.
> *(Plus the MCA upgrade — see D3.)* Everything below is a route to NSA or a falsifier of it.

**Fence.** BCH⁺25 Thm 1.9: past Johnson, any proximity-gap bound *requires* list-decoding
progress. `δ_E ≈ 0.496 ≫ J = 0.2929`, so proving NSA **is** proving a new list-decodability
theorem for RS on smooth prime-field domains near capacity. That is why it is hard — and why
even partial progress is prize-independent publishable value. CS25 Thm 2 is the converse
(CA ⟹ list-decoding); the prize's two sides are one equivalence.

---

## 1. The directions (D1–D12), merged from both rounds

Each: claim → tool → first step → kill condition.

### D1. The Bragg census over the dyadic ladder **[attack-side sterility; computable now]**
`n = 2^20` makes the subgroup lattice of `H` a **21-chain** — the divisor-lattice thinness (`μ`
supported on `{1,2}`) means the crystal has almost no substructure to attack with. Every
KKH-type family is `(level s = 2^j, r-subset)` with *exact* count (`2^r·C(s/2,r)` §2 or
`C(s,r−1)` §3) and gap quantized in units `m = n/s`. **Enumerate all 21 levels × all r; find the
best structured attack in the window `(0.418, 0.496)`.** Include mixed-level families (products
of vanishing polynomials at two levels), fold-tree mid-levels, character×comb configurations.
*First step:* a census script — pure `comb()` arithmetic, an afternoon.
*Kill:* a peak in the window beating the gas ⟹ NSA false, `δ*` moves *below* `δ_E`, and the
crystal switches sides. Either outcome is a theorem-shaped fact.

### D2. Sporadic emptiness — the bound-side core
NSA modulo the census = "every family with count `≥ 2^{−128}q` at `δ ∈ (0.418, 0.496)` is
Bragg." Three crystal tools:
- **Donoho–Stark rigidity on `ℤ/2^20`** (banked equality cases = combs, `Uncertainty.lean`).
  Needed: *stability* — near-extremal support products ⟹ near-comb. Note Tao's uncertainty
  needs prime order; `2^20` is the opposite extreme, which is exactly why a *classification*
  (not just a bound) is plausible.
- **Lam–Leung parity**: sporadic configurations are vanishing sums of `2^20`-th roots of unity;
  `⟨2⟩` = even-weights-only is an `n`-scale constraint. Quantify the suppression it forces on
  the coset weight enumerator.
- **Coset quantization** (D6) as the structural engine.

### D3. MCA = CA at zero loss on crystals **[new this round]**
The prize demands `ε_mca`; Fact 4.5 gives `ε_ca ⟹ ε_mca` with loss; Hab25 proves MCA only to
Johnson. **Conjecture: on smooth domains the loss is zero** — because agreement sets of all
near codewords on a line are coset-quantized (D6), the "collinearity of proximates" [Hab24]
becomes exact: all proximates share one coset-union agreement set, so mutual = plain.
*First step:* measure the MCA−CA gap at small dyadic `n` on smooth vs random domains.
*Payoff:* the bound side then only needs `ε_ca` — NSA as stated suffices.

### D4. Route Λ through the diffraction factor **[the Thm-1.9 toll, paid in crystal coin]**
NSA is a `Λ_max` statement. The crystal's contribution: the coset weight enumerator of
`RS[𝔽_q,H,k]` carries a **character-sum (diffraction) correction** to the annealed count, exactly
computable on 2-groups. Engine already built: W1's exact `E[Λ²]`
(`experiments/w1_coset_mcmc.py`) — extend from random cosets to **structured centers** (KKH
type, deep holes). Calibration: reconcile with **CS25 Lemma 2** (the published second moment,
same object by interpolation-independence — five parts, incl. the forcing statement (iii)).
*First step:* the reconciliation, then quenched/annealed ratio at structured centers vs random.

### D5. Band-limited / restriction-theory restatement **[new this round; technique injection]**
`RS[𝔽_q, H, k]` under the DFT of the cyclic group `H ≅ ℤ/2^20` is exactly the **spectral
interval** — band-limited functions. List decoding = recovering band-limited signals from
corrupted samples; `Λ` bounds = **finite-field restriction / large-sieve / Turán-extremal
inequalities** on `ℤ/2^20`. Bragg peaks = the arithmetic-progression escapes every sieve
inequality names as its extremal cases. This is the one direction that imports an *external*
mature technology (Mockenhaupt–Tao restriction, large sieve) aimed exactly at NSA's shape.
*First step:* write `Λ(u, δ)` as a large-sieve dual quantity; check what the classical large
sieve already gives at the prize cell (even a weak bound is a new floor above 0.418 if it
beats Johnson).

### D6. The coset-quantization theorem **[the structural engine under D1–D3]**
**Conjecture:** any family of near codewords on a line with count `≥ poly(n)` has agreement
sets that are unions of `H`-subgroup cosets up to `o(n)` error. Then the achievable gaps `b`
are quantized in units of coset sizes (finest quantum `m = 4096` at `s = 256`), the attackable
`δ`'s form a **discrete ladder**, and `δ*` = last rung before `nH₂(δ) − b·log₂p = 128` breaks.
This one theorem implies the census is exhaustive (D1), powers sporadic emptiness (D2), and
gives D3's zero-loss. It is the season's theorem target.

### D7. Deep-hole classification **[new this round]**
KKH's `u₁ = 1/(x^m − z^m)` is a **deep hole**. On smooth domains the covering radius and the
deep-hole orbits should be quantized/classifiable (the corpus's antipode/odd-sector machinery
is exactly this object). A deep-hole classification feeds both the worst-case centers of NSA
and the quotienting attack's inventory.

### D8. 2-adic stratification of the weight enumerator **[new this round]**
Gauss/character sums over 2-groups are **2-adically exact**. Grade the coset weight enumerator
by `v₂` (the corpus's Newton-polygon/valuation machinery, `ORCH_the_newton_polygon.md`) and
bound NSA stratum-by-stratum — each stratum is exact combinatorics, and the strata are the
fold-tree levels. This is the crystal's native proof style for D4.

### D9. Fold descent
The fold is the 2-isogeny; BCI⁺20 Claim 8.1/App. E + the §7 weighted machinery are the
published per-fold bookkeeping. If per-fold MCA loss is controllable *in the window* (known
analyses lose exactly at Johnson — the obstruction), the prize telescopes through 20 exact
levels to an LP-checkable base. High risk; unique in converting `n = 2^20` into 20 layers of
structure rather than an obstacle.

### D10. W4, re-aimed, with quantized A
The quotienting attack's one probabilistic step is the lemma
`E_α[|𝓛(α)|] ≥ ½min(|𝓛|, |S|/A)` — **KKH's own Lemma 3, proof in BCH⁺25 §6** (settled
2026-08-12: not in BCI⁺20; see `refs/DIGEST_bci20_2020-654.md` §9). On the crystal the pairwise
agreement `A` is quantized to multiples of `m`, so the `min` tradeoff has discrete levels; a
matching *upper* bound on the same expectation, evaluated exactly on the crystal, caps all
quotienting attacks at once. **Prerequisite: read BCH⁺25 §6.**

### D11. The phase boundary as a theorem
Banked: `log₂p = u* = 256` from the free energy `S − βE = 128`. §0 upgrades its meaning: the
boundary is where the comb period and the entropy radius coincide. Theorem target: for
`log₂p < u*` the crystal's quantization bites below `δ_E` (bound side extends past the gas
prediction); for `log₂p > u*` the gas wins outright. The prize sits at the boundary
(`255.955` banked), which is *why* both frameworks give the same number there.

### D12. The endgame skeleton
The two-sided claim, assembled: **attack** = CS25 Thm 1/Cor 1 at the prize cell (exact,
verify the `g(·)` constants — this fixes the `Θ(1/n)` slack in §0's candidate `δ*`);
**bound** = NSA (D2/D4/D5/D6) + zero-loss MCA (D3). Write the claim file now with the two
halves as named holes; every direction above is a lemma slot.

---

## 2. Priority queue

| P | item | cost | decides |
|---|---|---|---|
| **P0** | ✅ done this round: unification check (§0) | script | comb conj. = entropy radius at `u*`; envelope = entropy radius at witness |
| **P1** | D1 Bragg census, 21 rungs + mixed levels | afternoon | attack-side sterility of the crystal, or NSA dead |
| **P2** | BCH⁺25 **§6** read (then §7) | session | D10; the only probabilistic step of the KKH attack |
| **P3** | CS25 Thm 1 constants at the prize cell | script | the exact `Θ(1/n)` slack in candidate `δ*` |
| **P4** | D4 second-moment reconciliation (W1 ↔ CS25 Lemma 2) + structured centers | 1–2 days | quenched vs annealed in the window |
| **P5** | D3 MCA−CA gap measurement, small dyadic `n` | script | whether `ε_ca` suffices |
| **P6** | D5 large-sieve floor at the prize cell | exploratory | any new bound above 0.418 |
| — | D6 (theorem target), D7, D8, D9, D11 | season | the bound half |

## 3. What the crystal does NOT give (failure ledger, kept visible)

The squeeze has width zero (Thm 192); Poisson/heat-kernel is self-referential (W2); packing is
banked dead-end #2; the LP is inert; the crystal's own Bragg attacks lose to the gas at the
prize cell; and **no crystal argument evades Thm 1.9's list-decoding toll** — NSA *is* a
list-decoding theorem, or it is nothing. The framing's unique value is **classification and
quantization**: turning "bound `δ*`" into "count the rungs of a 21-level ladder and prove
nothing lives between them."

## 4. Standing

**[M] this round:** the 4/4 envelope-as-entropy-radius identity; the comb-conjecture-as-boundary
identity (6.5e−7); the prize-cell candidate table `{0.4961, 0.7468, 0.8729, 0.9362}`.
**[C] named:** LEMMA NSA; the coset-quantization conjecture (D6); zero-loss MCA (D3); the
boundary theorem (D11). **Hazards:** all §0 numbers are leading-order entropy solves — the
`Θ(1/n)` slack is unextracted (P3); the census (P1) can kill the bound program in one afternoon
and should therefore run *first*.
