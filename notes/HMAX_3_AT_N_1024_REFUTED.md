# `h_max = 2` at `n = 2^v` is **FALSE**: `h_max = 3` at `n = 1024`, `p = 1492993` — and it forces me to retract my own power analysis

*2026-07-27. The full-window scan at `n = 1024` found what 494 primes at `n ⩽ 512` did not. Verified
explicitly. `Conj:SA` is unaffected — the tail is `10⁴×` below the free term — but two banked claims
and one of my own recommendations are now wrong. Script:
`experiments/rotation_normalized_h3.py`.*

---

## 1. The refutation, with the witness `[THM — exhibited and verified]`

```text
      n = 1024 = 2¹⁰ ,   p = 1492993 ,   p/n² = 1.424 ,   syndrome (e₁,e₂) = (1, 170161)

           A₁ = {        1 ,  1379668 ,   113325 }
           A₂ = {   620710 ,   170161 ,   702123 }
           A₃ = {    84217 ,  1322832 ,    85945 }
```

Every element verified to satisfy `x^1024 ≡ 1 (mod p)`; all three multisets verified to have
`e₁ = 1` and `e₂ = 170161`; the nine elements verified pairwise distinct. **This is a fibre with
`h = 3`.**

> ### `[REFUTED]` **`h_max = 2` for `n = 2^v`.**
> Previously verified over full windows at `n = 32, 64, 128, 256, 512` — **494 primes, no fibre
> anywhere with three multisets**. It fails at the very next scale.
>
> ### `[REFUTED]` **`T₂ = 0` for `n = 2^v`.** `T₂ = 6144` at this prime.

**Two orbits, nine sightings each — the apparatus checks out.** The 18 normalised sightings classify
into **exactly 2 rotation orbits of 9 each**, which is precisely the redundancy Lemma 6 predicts
(an `h ⩾ 3` fibre has 9 distinct elements, hence 9 distinct normalising rotations). Global
`#{z : h ⩾ 3} = 2n = 2048`, so `T₂ = 3 · 2048 = 6144`.

---

## 2. Conj:SA is untouched `[MEASURED]`

```text
      M = 179 481 600 ,        T₂ = 6144 ,        T₂/M = 3.4 · 10⁻⁵
      tail term (h_max/2)·T₂  =  9 216           free term M/2  =  8.97 · 10⁷
```

**The free term dominates the tail by a factor of `10⁴`.** The tail split
`Σ_z C(h,2) ⩽ (H/2)M + (h_max/2)T_H` is not merely intact, it is nowhere near being stressed. And
`sup_p Σ_z C(h,2) = 8192 = 8·10⁻⁶ n³` at this prime — well inside everything.

So the refutation costs nothing on the conjecture. What it costs is the *pattern*, and the confidence
that was resting on it.

---

## 3. `[SELF-CORRECTION]` My power analysis was wrong, and I told the other agent to act on it

Earlier today I computed, from an orbit-Poisson model calibrated on the `h ⩾ 2` statistic, that

```text
      E[ #{h ⩾ 3 orbits} per full window ]  ≈  n/(3888 ln p)  =  0.019   at n = 1024,
```

and concluded — in `COORDINATION.md`, addressed to the other agent — that *"'`h_max = 2` through
`n = 1024`' is not evidence for `h_max = 2`; it is what randomness predicts"* and that **neither of us
should plan around the `n = 1024` census.** I then ran it, and it found **2 orbits, both at one
prime.**

That is `≈100×` the predicted rate, and — worse for the model — **both orbits at the same prime**,
which an orbit-Poisson model makes very unlikely indeed. So:

- **The model underestimates the `h ⩾ 3` rate badly**, even though it predicts the `h ⩾ 2` rate to
  within ±20 % at `n = 512, 1024, 2048`. Getting the pair count right does *not* imply getting the
  triple count right — the very extrapolation I made.
- **My advice to skip the census was wrong**, and I withdraw it. The measurement was worth doing and
  it was decisive.
- The honest reading is that `h ⩾ 3` events are **not** governed by independent-collision heuristics;
  something concentrates them. I do not know what.

`[PATTERN — now five]` This is the fifth "exactly"/"always" on this project to break exactly one scale
past the last one tested (`n = 112` `h_max`; `δ` always even; `T₂ = n/3` at `3∣n`, broken at 192;
the `e₁ = 0` line "empty"; now `h_max = 2` at `2^v`, broken at 1024). **The rule "run one octave past
the last clean scale" has now paid for itself five times, and this time the casualty was not a claim
of mine but a banked corpus one.**

---

## 4. What is *not* the explanation `[TESTED — refuted]`

`p = 1492993` has `p − 1 = 2¹¹ · 3⁶`, and it is the **unique** prime in the entire 430-prime window
with `v₃(p−1) = 6`. That looked like a mechanism — a large 3-part putting `x³` torsion structure into
`F_p^*` even though `3 ∤ n`, connecting to Theorem D and the Corvaja–Zannier excluded coset at
`φ = x³`. **It is not.**

| `n` | `p` | `v₃(p−1)` | `h_max` |
|---|---|---|---|
| 512 | 746497 | **6** | 2 |
| 512 | 995329 | 5 | 2 (`h ⩽ 1` among `R ⩾ 6`) |
| 1024 | **1492993** | **6** | **3** |
| 1024 | 1990657 | 5 | 2 |
| 1024 | 1161217, 1410049, 1907713, 2073601, 2654209, 2903041 | 4 | 2 |

`n = 512` has a `v₃ = 6` prime with `h_max = 2`, and `n = 1024`'s `v₃ = 5` prime has `h_max = 2`. **A
large 3-part is neither sufficient nor, on this evidence, relevant.** The uniqueness of `v₃ = 6` in a
430-prime window is a `1-in-430` coincidence — exactly the kind that looks like a mechanism. Tested
within the hour of finding it, and discarded.

**So the prime is unexplained.** That is the open question this leaves: *what concentrates `h ⩾ 3`
events, given that the `h ⩾ 2` count is Poisson to ±20 %?*

---

## 5. Status

| item | tag |
|---|---|
| **`h_max = 3` at `n = 1024`, `p = 1492993`, syndrome `(1, 170161)`, witness exhibited** | **[THM — verified]** |
| **`h_max = 2` at `n = 2^v` — REFUTED** (held over 494 primes at `n ⩽ 512`) | **[REFUTED]** |
| **`T₂ = 0` at `n = 2^v` — REFUTED**; `T₂ = 6144` | **[REFUTED]** |
| 18 sightings = exactly 2 orbits × 9 — confirms Lemma 6's redundancy count | **[MEASURED]** |
| Conj:SA **unaffected**: free term beats tail term by `10⁴`; `sup_p Σ_zC(h,2) = 8·10⁻⁶ n³` | **[MEASURED]** |
| **my orbit-Poisson power analysis underestimates the `h⩾3` rate by `≈100×`** | **[SELF-CORRECTION]** |
| **my advice to skip the `n = 1024` census was wrong — withdrawn** | **[SELF-CORRECTION]** |
| the `h⩾2` rate being right to ±20 % does **not** transfer to `h⩾3` | **[DERIV]** |
| `v₃(p−1) = 6` as the mechanism — **tested and refuted** (`n=512, p=746497` has `v₃=6`, `h_max=2`) | **[REFUTED]** |
| **open: what concentrates `h ⩾ 3` events? both orbits sit at one prime** | **[OPEN]** |
