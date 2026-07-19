# Self-review: the direction-(b) session, 22 commits

*2026-07-20. Adversarial pass over my own work this session. Written because the
error rate was high enough that a reader needs to know which claims to trust.*

## 1. The error record

Eleven significant self-corrections across 22 commits — roughly a **50% rate on
confident claims**:

| # | claim | fate |
|---|---|---|
| 1 | "boundary+gas unreachable" | `w=4`-specific; crossover is `κ=2w` |
| 2 | round-6 `B2` as written (`ρ ≤ 1.05`) | refuted; mis-stated threshold |
| 3 | rounds 1,3,6,7,8 `slack ≈ 1` | **tautology in both corners** |
| 4 | `R ≈ D + N` | false, off by 4.6× |
| 5 | "favourable region, slack < 1" | envelope-dependent, collapses at `n=32` |
| 6 | "the `√p` wall is CLEARED" | **retracted** — conjecture-contingent |
| 7 | completion "dodges the coset wall" | conflation: additive vs multiplicative |
| 8 | "seed ⟹ all `w = 2^j`" | refuted — products, not moments |
| 9 | round-15 `δ_N^cond` "REFUTED" | **my sampling bias**; sign flipped |
| 10 | "(V)'s content is at high rate" | refuted — used `w = n−k`, truth `w = m−k` |
| 11 | "FKM's hypothesis holds" | retracted — hypothesis is `H²_c`, fails in tier 2 |
| 12 | classes are `ι`-orbits | refuted — classes are individual `j` |

## 2. The process failure, stated plainly

The corrections were caught — but **mostly one round *after* I had committed the
claim as a headline**. Round 12's commit title says "the `√p` wall is CLEARED";
round 15's script printed "REFUTED". Both were wrong. Had the session stopped at
either point, the corpus would carry a false result with a confident commit
message.

> **The failure is not that I was wrong — it is that I committed headlines
> before verifying them, and relied on the next round to catch it.**

What worked: every claim that got a *dedicated adversarial round* (13, 14, 16,
§9) was corrected. What didn't: claims I asserted inline and moved past.

## 3. An unchecked issue this review found

The dictionary (`w = m − k`) implies **`k = κ − w ≥ 1`** for the parameters to
describe an actual code. I noted this for round 1 (`κ=3, w=4 ⟹ k = −1`) but
**never swept back through the other rounds**:

| round | rung | inadmissible rows |
|---|---|---|
| 3 | `w=4` | `κ = 2,3,4` — 3 of 13 per `(n,p)` |
| 6 | `w=4` | `κ = 2,3,4` — 3 of 7 and 3 of 5 |
| 7 | `w=4` | `κ = 2,3,4` — 3 of 23 |
| 11, 15, 16 | `w=2` | **none** — all admissible |

So **20–40% of the early envelope tables sit outside the admissible region.**
The `δ_N` results (11, 15, 16) — the ones (b) now rests on — are clean. The
early envelope numbers should be re-read with the low-`κ` rows struck.

I do not think this changes the *structural* conclusions (the tautology finding
and the convex decomposition are derivations, not fits), but I have not verified
that, and the tables should not be quoted as-is.

## 4. What I would defend

Exact, verified, and independent of any interpretation:

- fold split by **parity of exponent** (48/48)
- `S_max = binom(2κ,κ)` at constant tuples (16/16) ⟹ no pointwise proof
- `ρ = E_Sol[S]/2^κ` (13/13) and the convex decomposition
- `δ_D` **is** the diagonal ratio (exact at large `p`)
- **`h_{u,t} = P(t)`** — the fold is analytically trivial (`8·10⁻¹⁵`)
- free completion at every `m`; only `w=2` objects appear (`1.5·10⁻¹⁵`)
- chain check `Σ_Sol R_k = 576` both ways
- three-tier cross-correlation; `|G(a)| < n` strictly
- **crossover = `unsafe_floor_agreement(0,0)`**, `diff = 0` at 8/8
- `dim(std^{⊗m})^{SL₂}` = Catalan/0; `𝓕_j` not `[−1]`-invariant except `j = d/2`;
  max pairing correlation exactly `2/√p`

These are solid *because* they are elementary and machine-checked. The pattern
is clear: **my computations held; my interpretations of them did not.**

## 5. Net assessment

**No challenge moved.** The grand list-decoding challenge is where it was.

The genuinely valuable outputs are mostly **negative or structural**:

1. **The fold is analytically trivial** — kills every character route, and
   transfers `fold_descent`'s ℓ∞ no-go to the moment object.
2. **`slack = 1` is a tautology in both corners** — invalidates a whole class of
   future measurements, including ones the handoff would have prompted.
3. **The crossover *is* the audited floor** — an exact identity between the
   moment side and the list-budget side, verified against shipping code.
4. **(b) reduced to one one-sided LO bound**, measured favourable.

The two most exciting-sounding moments of the session (round 12, §8) were both
wrong. The most useful finding is #2, which is purely deflationary.

## 6. What the next session should do differently

1. **Verify before committing a headline.** Every claim that got its own
   adversarial round survived in corrected form; every one asserted inline
   needed retraction.
2. **Check `k = κ − w ≥ 1` before running anything** (§3).
3. **Report the regime with every `slack`-like number** — corner values are
   tautologies.
4. **Reach for the average before the max** — 3 for 3 this session.
5. **Read the source before invoking a theorem.** The FKM hypothesis error (§1
   #11) came from working off a paraphrase; the corpus's own lesson (sweeps
   under-report; always read the source) applied to me and I ignored it.
