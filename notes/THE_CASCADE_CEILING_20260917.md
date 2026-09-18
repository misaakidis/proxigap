# Can the even ties cascade all the way down? No — and the ceiling is two lines

*2026-09-17. Harness `experiments/ns1003fh_cascade.py` (`PASS C1 … C6`, ~2 min, stdlib).
**The cascade is provably finite. It is capped at `⌊\log_2\binom nj⌋` octaves, so "all the way down"
is not a third possibility. What is not proved is that it stops early enough — and that is
`(DEPTH2)`, which the corpus already records as implying `(K1)` outright.** The prize is not proved.*

> `[X]` **(DEPTH2) was REFUTED on 2026-09-17**, after this note was written. A pair-free `T` at
> `h = 128` — the antipodal wall fold's section named at `PRIZE_PROOF_NS1003_20260907.md:2576`
> §106(d) — has `e_63(T) ≠ 0` and `v = 3h` **exactly**. See `notes/DEPTH2_IS_FALSE_20260917.md`.
> The *implication* "(DEPTH2) ⟹ (K1)" stands; its premise does not. Everywhere below that treats
> `(DEPTH2)` as the live target should be read as the record of what was believed. §1's cascade
> ceiling is **unaffected** — it is proved, and it holds on the witness (`384 < 15\,744 = 123h`).

---

## 1. The answer

> **Theorem (cascade ceiling) `[P]`.** For any `T ⊂ ℤ/H` and any `j`, if `e_j(T) ≠ 0` then
> $$v\bigl(e_j(T)\bigr)\;<\;h\cdot\Bigl(\bigl\lfloor \log_2\tbinom nj\bigr\rfloor + 1\Bigr).$$
> Equivalently: **the even-tie cancellation can survive at most `⌊\log_2\binom nj⌋` whole octaves.**

*Proof.* Two steps, both elementary.

**(C1) The octave equivalence.** `\{ζ^c\}_{c<h}` is a `ℤ`-basis of `𝒪_K = ℤ[ζ_H]`, and `2 = 𝔭^h·u`.
So for every `m ≥ 0`,
$$v(e_j(T)) \ge h\,m \iff 2^m \text{ divides every coefficient of } e_j(T) \text{ in that basis}.$$
Verified for `m = 0…5` on `5\,748` cells. The corpus states the `m = 3` case — *"(DEPTH2) …
equivalently the coefficient vector of `e_j(T)` is not `0 \bmod 8`"* — this is that, for every `m`.

**(C2) The coefficient bound.** The coefficient of `ζ^c` is `D_c = N_c − N_{c+h}`, where `N_c` counts
the `j`-subsets of `T` whose sum is `c \bmod H`. Since `Σ_{c<h}(N_c + N_{c+h}) = \binom nj`,
$$\sum_{c<h}|D_c| \;\le\; \tbinom nj .$$
Verified on `446` cells, together with the identity `[e_j(T)]_c = D_c`.

**(C3) Combine.** If `e_j(T) ≠ 0` then some `D_c ≠ 0`. If `v ≥ h\,m` then `2^m` divides that `D_c`,
so `2^m ≤ |D_c| ≤ Σ|D_c| ≤ \binom nj`. Hence `⌊v/h⌋ ≤ \log_2\binom nj`. ∎

Verified on `1\,461` cells at `h = 4 … 32`, no violation.

> **So there are exactly two outcomes, never a third.** Either the cancellation dies within
> `⌊\log_2\binom nj⌋` octaves — and then `e_j(T) ≠ 0` with a finite, computed valuation — or it
> does not, and `e_j(T)` is **exactly zero**. There is no "cascades forever while staying nonzero".

**Fence.** C1–C3 proved; verification ranges stated. **The prize is not proved.**

---

## 2. Why this does not close `(K1)`

Because the ceiling is far above where the cancellation actually stops. Octave counts:

`[X]` **Corrected 2026-09-18 — the table below had three wrong entries, mine.** I read across two
rows of `THE_ONE_OPEN_PROBLEM §3`'s table: its `9, 16, …` row is the **slack `3h − max v`**, not the
maxima. Its maxima are `3, 8, 24, 64, 160`; `72` at `h = 32` appears nowhere. Corrected here, with
the `h = 16` row now carrying the **global** exhaustive maximum `30` (a non-wall set) alongside the
wall family's `24`:

| `h` | proved ceiling | ~~`(DEPTH2)` says~~ | observed max `v` (cited) | observed octaves |
|---|---|---|---|---|
| 4 | **2** | ~~3~~ | 3 | 0.75 |
| 8 | 6 | ~~3~~ | 8 | 1.00 |
| 16 | 13 | ~~3~~ | 24 wall / **30 global** | 1.50 / 1.88 |
| 32 | 29 | ~~3~~ | 64 | 2.00 |
| 64 | 60 | ~~3~~ | 160 | 2.50 |
| 128 | — | ~~3~~ | **384** | **3.00** |

The `(DEPTH2)` column is struck through because `(DEPTH2)` is refuted
(`notes/DEPTH2_IS_FALSE_20260917.md`); the `h = 128` row is the witness that refutes it, and the
whole wall-family column is now known in closed form —
`v = min(h(k−1)/2, 13h/4 − 12)`, `notes/THE_TOWER_AND_THE_SATURATING_DESCENT_20260918.md`.

Observed maxima are **cited** from `THE_ONE_OPEN_PROBLEM §3` — exhaustive at `h = 4, 8, 16`, greedy
wall climbs (lower bounds) at `h ≥ 32`.

Two things to read off:

- **At `h = 4` the bound is attained.** Proved ceiling 2 octaves, observed maximum 2 octaves. So the
  argument is **not improvable in general** without extra input; the gap opens only as `h` grows.
- `[X]` **REFUTED 2026-09-17** — `(DEPTH2)` is false (`notes/DEPTH2_IS_FALSE_20260917.md`).
  The bullet below is kept as written; only its premise is dead.
- **The gap is the keystone.** `(DEPTH2)` conjectures the true answer is `3` octaves at every
  conductor, and the corpus records that **`(DEPTH2)` implies `(K1)` outright** (finite depth ⟹
  nonzero; `THE_ONE_OPEN_PROBLEM §4`, point 2). Closing `\log_2\binom nj` octaves down to `3` *is*
  the keystone. `(DEPTH2)` is exhaustive only at `h = 4, 8, 16`.

---

## 3. How far it actually cascades `[T]`

| `h` | 0 octaves | 1 octave | ≥ 2 |
|---|---|---|---|
| 8 | 1059 | 6 | 0 |
| 16 | 2404 | 8 | 0 |
| 32 | 5064 | 0 | 0 |

**Scope, and it matters.** Random pair-free sets essentially never survive even one octave. That is
**not** evidence about the maximum: `THE_ONE_OPEN_PROBLEM §3b` records that *"random sampling simply
does not find the extremes"* — at `h = 64` sampling reaches `106` against the wall climb's `160`. The
2-octave maxima in §2 come from greedy climbs on the wall family, not from sampling. Nothing here
narrows the gap.

---

## 4. Can the ceiling be sharpened?

The bound uses `\binom nj`, but the quantity that actually appears is `\max_c|D_c|`, which is much
smaller because the subset sums equidistribute:

| `h` | median `\binom nj` | median `\max_c|D_c|` | ceiling from `\binom nj` | from `\max|D_c|` |
|---|---|---|---|---|
| 8 | 7 | 1 | 2 | 0 |
| 16 | 84 | 4 | 6 | 2 |

**`[X]` This is a per-cell sharpening, not a theorem.** `\max_c|D_c|` depends on `T` and `j`; the
medians are descriptive. A uniform improvement needs an a priori bound on `\max_c|D_c|` over all
fold-injective `T`, which is not available — and note §1's `Σ|D_c| ≤ \binom nj` is itself **tight**
(ratio `1.0000` attained, whenever no two `j`-subsets have antipodal sums).

---

## 5. What this changes, honestly

It converts the question from a qualitative worry into a quantitative one:

- **Before:** "could the even ties cascade forever?" — an open-ended fear.
- **After:** no. The cascade has a hard, elementary, unconditional cap. The open problem is a
  **factor**, not a phenomenon: prove the cap is `3` rather than `\log_2\binom nj`.
  `[X]` *2026-09-17: the cap is **not** `3` — the refutation exhibits `v = 3h`. What survives is the
  shape of this sentence, not the constant: the open problem is still a factor, with the true one
  unknown and `> 3`.*

And it says where the remaining work is. `THE_ONE_OPEN_PROBLEM §4` already reduces `(DEPTH2)` to two
bits of `𝔽_2` linear algebra per stratum (`γ ∉ W`) — `[X]` *and note that criterion is **vacuous** on
the family the refutation lives in:* `LITERATURE_AND_GEXPANSION_20260916:184-193` measures `γ = (0,0)`
on the antipodal fold `d = h/2` at `h = 64, 128, 256, 512`, and `(0,0)` lies in every `W` — and names
what is missing: *"the quantitative
Lam–Leung at threshold `3h`"* and *"the ground term `c_∅`"*. The ceiling proved here does not supply
either. What it does supply is the guarantee that such a threshold **exists** — the cascade is a
finite process with a known finite length, so a quantitative Lam–Leung at *some* threshold is not
chasing an infinite regress.

**Fence.** §5 is orientation. **`(K1)` and the prize are not proved; `(DEPTH2)` is not merely unproved but `[X]` REFUTED
(2026-09-17).**
