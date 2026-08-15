# THE PRIZE — ROUND 84: the completed gap map, its one hole, and the crystal's dominance
**2026-08-16.** The parallel sweep finished (`notes/data_gapmap_par_20260816.jsonl`, **252/252
cells**). Reading it end to end turned up a hole in the *design*, not the data — and closing that
hole gives R58's orbit first moment its first real test and hands R83 §4 its missing input.
Scripts `experiments/prize_round84_gapmap_holes_20260816.py`,
`experiments/prize_round84_crystal_dominance_20260816.py`; data
`notes/data_gapmap_holes_20260816.jsonl`.

> **A. THE SWEEP IS FINAL AND R81 STANDS.** 252/252 cells, **2 populated**, both at `p = 257`.
> The outstanding `(512,4,6)` family landed: 30 cells, max first moment `1.4×10⁻⁵`, all empty.
>
> **B. THE HOLE.** `(n,w,s) = (256,4,7)` at `p = 257` has orbit first moment **12.8** — 36× the
> largest cell ever swept, and the *only* reachable cell where R58's law predicts a **family**
> rather than a lone orbit. It was never in the grid: the 3+4 meet-in-the-middle needs
> `C(256,4) = 174.8M` rows. Quotienting by rotation first (**every solution can be rotated to
> contain index 0**, so split the remaining `s−1`) drops both sides to `C(255,3) = 2.73M` — a
> factor `~n/s`. The cell then runs in **8.6 seconds**:
>
> > **105 sets containing 0 = exactly 15 rotation orbits, against a predicted 12.8 — `obs/pred =
> > 1.17`.** All 105 have **trivial stabiliser**, all **non-coset**.
>
> Every previous test of the law was `1` observed against `0.20`–`0.35` predicted. **This is the
> first test at a value where the law can be wrong by more than a rounding, and it is right to
> 17%.**
>
> **C. THE TRANSITION IS SHARPER THAN R81 COULD SEE.** Largest first moment with **no** solution
> is now `0.1597` (`(256,4,7)` at `p=769`); smallest **with** a solution is `0.20`. **A window of
> a factor 1.25**, down from R81's 18.
>
> **D. THE CRYSTAL IS THE MAXIMUM CLASS — measured, exactly.** R83 §4 reduced the next rung of
> the attack ladder to `max_λ #{S ⊆ μ_n, |S|=r : Σ_{a∈S} a = λ} ≥ ε*|𝔽|`. Exact DP over `𝔽_p`:
> **the argmax is `λ = 0` in every one of 136 cases**, and once `p` clears the counting
> background the count at `λ=0` is **exactly** the antipodal (crystal) count `C(n/2,r/2)` —
> on **57 of 60** primes at `n=16`. The three exceptions (`p = 193, 353, 577`) add a **constant**
> number of whole orbits, capping `max/crystal` at **1.46**. **R83 §4's 2.85-bit gap survives the
> largest measured excess with 2.3 bits to spare.**

---

## 1. What the completed sweep says

| | |
|---|---|
| cells | **252 / 252** (11 families, dense in `p` from `p_min` upward) |
| populated | **2** — `(256,257,4,6)` and `(128,257,4,7)`, one rotation orbit each |
| the last family | `(512,4,6)`: 30 cells, first moments `≤ 1.4×10⁻⁵`, **all empty** |

R81's map is unchanged by the completion, exactly as its §6 fence predicted. What the finished
data *added* was §4's ceiling in usable form: the driver is `c := p_min/n`, since
`fm = n^{s−1}/(s!\,p^w) = n^{s−1−w}/(s!\,c^w)`. Measured `c`: `3.03` (n=32), `3.02` (64), `2.01`
(128), **`1.004` (256)**, `15.0` (512). **`n = 256` is populated because `257 = n+1` is prime** —
the domain and the field are commensurate there.

**But that reading is refuted by the new cells.** `n = 16` has `p_min = 17 = n+1` too (`c = 1.06`,
the Fermat prime `F₂`), and `(16,4,6)`, `(16,4,7)`, `(16,5,7)` are **all empty** at every prime
swept. Their first moments are `0.017`, `0.040`, `0.002` — below the transition. **So `c` matters
only through the first moment; there is no separate Fermat-prime effect.** Recorded because I
was one step from banking the wrong law.

## 2. The hole, and the rotation quotient that closes it

The grid in `prize_overnight_gapmap_par_20260816.py` lists `(256,4,7)` nowhere and drops
`(256,5,7)` on its combination cap. Their first moments at `p = 257` are **12.8** and `0.0498` —
the first is the largest in the entire design.

**The fix is worth more than the cell.** The whole problem is rotation-equivariant, so every
solution can be rotated to contain index `0`; enumerating only those and splitting the remaining
`s−1` evenly gives

| cell | naive split | rotation-quotiented | saving |
|---|---|---|---|
| `(256,4,7)` | `C(256,4) = 174,792,640` | `C(255,3) = 2,731,135` | **64×** |
| `(512,4,7)` | `C(512,4) = 2.83×10⁹` | `C(511,3) = 22,175,395` | **128×** |

i.e. a factor `~n/s`. Each orbit is found `s` times (once per element rotated to `0`), so
`#orbits = N₀/s` when stabilisers are trivial — and the stabiliser is **measured**, not assumed.
Every hit is re-verified directly against `Σ_{i∈S} ζ^{ri} = 0`, `r = 1..w`, with an assertion
that the count matches; the meet-in-the-middle is never trusted.

**Results** (`p ≡ 1 mod n`, densely upward):

| `n` | `p` | `w` | `s` | sets containing 0 | orbits | predicted | **obs/pred** | stabilisers | cosets |
|---|---|---|---|---|---|---|---|---|---|
| **256** | **257** | **4** | **7** | **105** | **15.00** | **12.80** | **1.17** | all trivial | **0** |
| 256 | 769 | 4 | 7 | 0 | 0 | 0.1597 | — | | |
| 256 | 3329 … 9473 | 4 | 7 | 0 | 0 | `≤4.5×10⁻⁴` | — | | |
| 256 | 257 … 3329 | 5 | 7 | 0 | 0 | `≤0.0498` | — | | |
| 16 | 17 … 241 | 4,5 | 6,7 | 0 | 0 | `≤0.0399` | — | | |

`105 = 7 × 15` exactly, and `raw_matches = 2130 = 105 × C(6,3) + 30` rejected overlaps — the
bookkeeping closes.

> **R58's orbit first moment `n^{s−1}/(s!p^w)` now has a test with real dynamic range: 15 orbits
> observed against 12.8 predicted.** R81 could only report `1` against `0.35` and `1` against
> `0.20` (obs/pred 2.86 and 5.00, dominated by the integrality of "one orbit"). At 15 orbits the
> law is accurate to 17%, and it correctly calls the neighbouring cell (`p=769`, predicted `0.16`)
> **empty**.

**And every solution is still non-coset with trivial point group** — now on 15 independent orbits
rather than R81's 1, which retires that round's "sample size is 2, not 384" caveat for this cell.

## 3. The crystal's dominance — R83 §4's missing input, measured

R83 §4 reduced the next rung of the coset-structured attack ladder (`0.4921875 → 0.48828125` at
`ρ=1/2`) to one question:

> **is `max_λ #{S ⊆ μ_{256} ⊂ 𝔽_p : |S| = 130, Σ_{a∈S} a = λ}` at least `2^{127}`?**

with the antipodal class at `λ = 0` supplying `C(128,65) = 2^{124.15}` — short by 2.85 bits. Over
`ℚ`, Lam–Leung for `μ_{2^a}` says antipodal pairs are the only vanishing `0/1` sums; but that is
characteristic zero, and KKH's resultant certificate needs `p > n^{n/2} = 2^{1024}`, which
`p ≈ 2^{255}` does not meet. So it was measured, by exact DP over `𝔽_p` (counts by `(size,sum)`;
mass conservation asserted against `C(n,r)`).

| `n` | `r` | primes tested | **argmax** | count at `λ=0` |
|---|---|---|---|---|
| 16 | 8 | 60 | **`0`, all 60** | `= C(8,4) = 70` **exactly on 57**; `102` on `p ∈ {193,353,577}` |
| 16 | 10 | 60 | **`0`, all 60** | `= C(8,5) = 56` **exactly on 57**; `72` on the same three |
| 32 | 16, 18 | 8 | **`0`, all 8** | crystal + counting background (`p` too small to separate) |

Three readings:

1. **The maximum is the crystal residue, always.** 136/136 cases, `argmax = 0`.
2. **Off a sparse exceptional set, the count is *exactly* the crystal count** — not crystal plus a
   Poisson background, but exactly `C(n/2,r/2)`. Lam–Leung's characteristic-zero rigidity survives
   mod `p` verbatim, at `p` five orders of magnitude below the resultant certificate's demand.
3. **At the exceptional primes the excess is a constant number of whole rotation orbits**
   (`+32 = 2` orbits at `r=8`; `+16 = 1` orbit at `r=10`), *the same three primes for both `r`*,
   and `max/crystal ≤ 1.46 = 2^{0.55}`. It is a bounded defect, not a proliferation.

> **Consequence.** If the shape "max class `=` crystal `+` `O(1)` orbits" persists to `n = 256`,
> then `max_λ ≈ 2^{124.15}` against a required `2^{127}` — **the next rung is blocked by 2.85
> bits, and by 2.30 bits even granting the largest excess ever measured.** That pins R83's
> `δ* ≤ 0.4921875` exactly against every coset-structured attack at `ρ = 1/2`, at `|𝔽| ≈ 2^{255}`.

This also unifies two of the programme's measurements: **R81's "the rounding gap is populated only
at `p = p_min`" and §3's "non-crystal vanishing sums exist only at exceptional primes" are the same
phenomenon** — sporadic non-crystal solutions appear in bounded number at small/exceptional `p`
and disappear as `p` grows.

## 4. Fences

§1's completion is data, not inference. §2's `obs/pred = 1.17` is **one** cell; the law remains a
heuristic whose two predecessors were refuted (R50, R51), and 15 orbits is dynamic range, not
asymptotics. The rotation quotient is exact (every set has a rotation containing index 0) and the
stabiliser was measured trivial on all 105, so `N₀/s` is the orbit count and not an estimate here;
at a cell with nontrivial stabilisers the division would need care. §3 is the round's load-bearing
claim and its weakest: **`n = 16` is four doublings from `n = 256`, and `n = 32` could not be
pushed into the crystal-only regime** (it needs `p ≫ C(32,16) = 6×10⁸`, beyond the DP's array).
Whether the exceptional excess stays `O(1)` orbits as `n` grows is **untested** — and it is exactly
the quantity that would have to blow up by `2^{130}` for the attack to gain a rung, so the
extrapolation is not a small one. **§3 is evidence for a conjecture, not a proof, and the prize's
safety side is untouched. The prize is not proved.**
