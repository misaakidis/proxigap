# Attacking `ε = poly(n)` — and retiring it

*2026-07-21. Commissioned as the corpus's last practical target, on the strength of
`security_bits_ledger.md` §3.3. **Outcome: the target does not exist.** `ε = poly(n)` is not
weaker than the residue — it is logically **equivalent** to it, by a two-line argument.
Separately, the banked measurement `ε = O(1)` is a `p_min` sampling artefact, exactly as
predicted. Experiment: `experiments/eps_pmin_sweep.py`.*

---

## 0. Verdict, up front

1. **The banked `ε = O(1)` is wrong** — same failure mode as the five in
   `audit_G0_orbit_correction.md` §6. At `p_min(16) = 17`, `ε = 28.44` against the banked
   ceiling of `7.71`. **Every row in my sweep exceeding the banked maximum is at `p = p_min`.**
   The corpus's own §2 table already contained the `p = 17` counterexample; §8's headline range
   `0 … 7.71` simply excluded it.
2. **`ε = poly(n)` ⟺ `Λ_max = poly(n)`** [THM, §3]. Not "secretly requires a moment bound" —
   provably and trivially equivalent, one direction from `Σ a_i = L`, the other from the LP
   itself. **The target is the residue, wearing different notation.**
3. **The ledger's 27–50% payoff is unreachable.** `security_bits_ledger.md` §3.3 is **retracted**
   in §5 below. This retires the last practical target in the corpus, and I flag it as **my own
   error** from the previous turn: I repeated `THE_RESIDUE.md:132`'s "weaker" tag without
   checking it.

---

## 1. The definition, pinned down first

Recovered from `delsarte_lp.md` §2 (L104), §4 (L173), §8.1 (L344); commits `d3905da` / `2e836e7`.

> For a fibre `F = {M : E_w(M) = z}` with `|F| = L`, the **inner distribution** is
> ```
>     a_i  =  (1/L) · #{ ordered pairs (M,M') ∈ F² : |M \ M'| = i }
> ```
> so `a_0 = 1` and `Σ_{i≥0} a_i = L`. With `d₀` = least power of two exceeding `w`, the
> **allowed** classes are `i ∈ d₀ℤ` (the characteristic-zero coset exchanges), and
> ```
>     ε(F)  =  Σ_{i ≥ 1,  d₀ ∤ i}  a_i          ("off-multiple" / forbidden mass)
> ```
> Equivalently **`L·ε(F)` = the number of ordered sporadic collision pairs in the fibre.**

The LP result (`delsarte_lp.md` §4) is `Λ_max ≤ (2n−2)(1 + 0.47·ε)`, certified dual, at
`γ ≈ 1/8`, `n ≤ 1024`.

Two facts about the definition worth recording, both verified below:

- `i = |M \ M'|` is the *half* Hamming distance; `d₀ | i` for coset exchanges because they swap
  whole `d₀`-cosets. Consistency check against `delsarte_lp.md` §2: `n=16, p=97, m=8`,
  `a_3=1.5, a_4=2.5, a_5=2.25, a_6=0.75` with `d₀=4` gives `ε = 1.5+2.25+0.75 = 4.5` ✓ matches
  the banked value exactly. My independent reimplementation reproduces `4.500` at that cell.
- **`ε` is invariant under complement duality.** For `|M| = |M'| = m`,
  `|M^c \ M'^c| = |M^c ∩ M'| = m − |M∩M'| = |M \ M'|`, so distances — hence the whole inner
  distribution, hence `ε` — are preserved by `M ↦ M^c`. So `ε(n,m) = ε(n,n−m)`. **Confirmed
  numerically**: `n=16, m=6` and `n=16, m=10` give identical `ε = 21.500`, `Λ_max = 32` at
  `p=17`, and match at every other prime in the sweep.

---

## 2. (1) MANDATORY: re-measurement with `p_min` discipline

### 2.1 What the banked survey sampled

`delsarte_lp.md` §8 surveys `p ∈ {193, 257, 449, 769, 1153, 1217, 1409}`. Against `p_min`:

| `n` | `p_min(n)` | primes used in §8 | `p/p_min` |
|---|---|---|---|
| 32 | 97 | 193, 257, 1153, 1217, 1409 | 2.0 – 14.5 |
| 64 | 193 | 449, 769, 1153 | 2.3 – 6.0 |

**`p_min` was never sampled for either `n`.** And `delsarte_lp.md` §2 *does* contain the
`p = 17 = p_min(16)` row, with `ε = 28.4444` — but §8's honest-reading sentence quotes the range
as "`0 … 7.71`", which excludes it. The largest measured `ε` in the corpus was therefore already
`3.7×` above its own stated ceiling, in its own tables.

### 2.2 Exhaustive re-measurement, `n = 16`

All `C(16,m)` subsets, all `p^w` fibres, every prime `p ≡ 1 mod 16` from `p_min = 17` to 1201;
`m ∈ {6,8,10}`, `w ∈ {2,3}`. 132 rows.

| `m` | `w` | `p` | `p/p_min` | `A` | `Λ_max` | `ε_ext` | `ε_max` | `ε/(Λ_max−1)` |
|---|---|---|---|---|---|---|---|---|
| 6 | 2 | **17** | **1.00** | 27.71 | 32 | **21.500** | **21.500** | 0.694 |
| 6 | 2 | 97 | 5.71 | 0.85 | 5 | 0.800 | 2.500 | 0.200 |
| 6 | 2 | 193 | 11.35 | 0.22 | 3 | 0.000 | 1.333 | 0.000 |
| 6 | 2 | 1153 | 67.82 | 0.006 | 3 | 0.000 | 0.000 | 0.000 |
| 8 | 2 | **17** | **1.00** | 44.53 | 54 | **28.444** | **29.551** | 0.537 |
| 8 | 2 | 97 | 5.71 | 1.37 | 8 | 4.500 | 4.500 | 0.643 |
| 8 | 2 | 193 | 11.35 | 0.35 | 6 | 0.000 | 1.333 | 0.000 |
| 10 | 2 | **17** | **1.00** | 27.71 | 32 | **21.500** | **21.500** | 0.694 |

```
   rows exceeding the banked maximum 7.71:   3 of 132
   ALL THREE are at p = 17 = p_min(16).      (m=8: 29.55; m=6: 21.50; m=10: 21.50)
```

**The banked `ε = O(1)` is a `p_min` artefact.** The coordinator's suspicion (1) is confirmed on
the first domain tested, and the mechanism is identical to the five instances in
`audit_G0_orbit_correction.md` §6.

### 2.3 The shape of the `p`-dependence

`ε` collapses to `O(1)` for `p ≳ 5·p_min` and is essentially 0 beyond `p ≈ 10·p_min` — the same
profile as `N_sp` (`Nsp_prime_dependence.md` §3), and for the same reason: both are counts of
sporadic objects, and sporadic density falls as a power of `p`. The annealed count `A = C(n,m)/p^w`
tracks it: `ε` is large exactly where `A ≫ 1`. This is why the banked survey, taken at `A ≲ 1`,
saw nothing — it sampled only the regime where the quantity it was bounding is trivially small.

---

## 3. (3) THE DECISIVE POINT: `ε = poly(n)` is equivalent to the residue

The coordinator asked whether a proof of `ε = poly(n)` would secretly require a bound that is
already `Λ_max = poly(n)`. **It does, and not secretly.**

> **Theorem.** In the range where the LP certificate holds (`γ ≈ 1/8`, `n ≤ 1024`),
> ```
>       ε = poly(n)      ⟺      Λ_max = poly(n).
> ```
>
> *Proof.*
> **(⇐, unconditional, every `n, m, w, p`.)** For any fibre `F` of size `L`,
> `Σ_{i≥0} a_i(F) = L` and `a_0 = 1`, so
> ```
>       ε(F) = Σ_{i≥1, d₀∤i} a_i  ≤  Σ_{i≥1} a_i  =  L − 1  ≤  Λ_max − 1 .
> ```
> Hence `Λ_max = poly(n)` forces `ε = poly(n)`.
> **(⇒, the LP, in its certified range.)** `Λ_max ≤ (2n−2)(1 + 0.47 ε)`, so `ε = poly(n)`
> forces `Λ_max = poly(n)`. ∎

Both directions hold, so the two statements are **logically equivalent**. Proving `ε = poly(n)`
is *exactly* as hard as proving the residue.

**The asymmetry is what makes this fatal, and it is worth stating sharply:**

```
   Outside the LP's range :  only (⇐) holds  →  ε=poly is weaker-or-equal,
                                                but WORTHLESS (no LP to convert it back).
   Inside  the LP's range :  both hold       →  ε=poly is EXACTLY EQUIVALENT,
                                                i.e. it pays, but costs the full residue.
```

> **`ε = poly(n)` is weaker than the residue exactly where it is worthless, and exactly
> equivalent to the residue everywhere it would pay.**

### 3.1 Why the "cannot self-bootstrap" caveat was the tip of this

`delsarte_lp.md` §8.1 L349–355 records that substituting the trivial `ε ≤ Λ_max − 1` into the LP
gives `Λ_max ≤ (2n−2)(1+0.47(Λ_max−1))`, vacuous, and concludes "the LP cannot bootstrap its own
hypothesis". That is the *same inequality* as direction (⇐). The note treated it as a warning
about one proof strategy; it is in fact half of an equivalence, and the LP supplies the other
half. **The corpus had both halves and did not put them together.**

### 3.2 The measurement corroborates the equivalence

If the two were genuinely independent, `ε` could stay bounded while `Λ_max` grew. It does not:

```
   corr( ε_ext , Λ_max − 1 )  =  0.9589        over 132 exhaustive (n,m,w,p) cells
   ε_ext/(Λ_max−1) at p_min :  0.537 – 0.694   (a constant FRACTION, not a bounded quantity)
   violations of ε ≤ Λ_max − 1 :  0 / 132      (as the theorem requires)
```

At `p_min`, `ε` is a fixed *proportion* of `Λ_max` — precisely the behaviour of an equivalent
quantity, and precisely not the behaviour of a quantity one could hope to bound separately.

### 3.3 On the moment-circularity framing

The coordinator's route to this was via moments: a `k`-th moment bound sharp enough to give
`poly(n)` *is* a bound on `Λ_max` once `k ≈ 8–16`. That is true here and reinforces the result —
`L·ε` is a **pair** count, i.e. a second-moment-type object localised to a single fibre, and
"max over fibres of a second moment" is not controlled by the average second moment. But the
argument above is stronger and does not need the moment machinery: the equivalence is exact and
holds at every `k`.

---

## 4. (2) Do the newer tools bear on it? No — and the corpus already says so

Checked before proposing, per the standing warning. Each of the facts the coordinator flagged as
possibly-new was checked against the corpus, and each is already recorded as non-propagating:

| tool | bearing on `ε` | source |
|---|---|---|
| `R₂ = 2n²−n` exact | **None.** It is the `m = 2` statement and **does not propagate** — that is exactly the content of the `B_2[1] ⇏ B_m[f(m)]` refutation | `random_self_reducibility_fibres.md:148–149` |
| `P_w` perfect Sidon `B_2[1]`, all odd `p`, all `w ≥ 2` | **None.** Gives `Λ_max ≤ 2C(n,m)/((n−m+1)(n−m+2))` — still `2^{Θ(n)}` at `m = Θ(n)`. "Does not reach `poly(n)`, on the generic locus or anywhere" | `random_self_reducibility_fibres.md:145–147` |
| Second moment `Σ_z G(z)² = B₂` | **None.** Measured `17.5–20.7×` too weak at `A ≲ 1`; deleting distinguished cells changes nothing | `rem_extreme_value.md` §4.1–4.2 |
| Monotonicity in `w` | **None**, and possibly not even well-posed: `d₀` *changes* with `w`, so the allowed class `d₀ℤ` changes and `ε(m,w+1)` is not comparable to `ε(m,w)` term-by-term | `sidon_Bm_propagation.md:202–209` |
| Complement duality | A genuine **symmetry** of `ε` (§1), verified numerically — but a symmetry constrains nothing about size | this note |

`random_self_reducibility_fibres.md` already concludes: *"the exact low-moment facts give nothing
on the generic locus that they do not give globally."* Nothing new since the LP work bears on
this.

---

## 5. (4) Recomputing the deployed gain — and retracting my own ledger

`security_bits_ledger.md` §3.3 claimed the Delsarte LP would close **27–50%** of the factor-2
proved/conjectured gap if `ε = poly(n)` were discharged, and called `ε = poly(n)` "strictly
weaker than the residue".

> **⚠ RETRACTED.** The arithmetic (`δ_LP = 1−ρ−1/8`, the 27–50% figures) is correct **conditional
> on the hypothesis being discharged**, and I stand by those numbers. What is wrong is the claim
> that the hypothesis is a *weaker* target. By §3 it is equivalent to the residue. **So the LP
> route offers no reduction in difficulty, and the "last practical target" does not exist.**
>
> The corrected ledger row reads: *Delsarte LP — worth 0 bits today; would be worth 27–50% of the
> gap, but only at the price of proving the residue itself, which the LP does not reduce.*
>
> **Source of the error: I repeated `THE_RESIDUE.md:132`'s "weaker" tag without checking it.**
> That is the ninth error of the session and it is mine. The corpus tag should be corrected too
> (§6).

**Net effect on the ledger's headline: unchanged and now unambiguous.** The proved-vs-conjectured
gap is a factor 2 in queries; the corpus is worth **0 deployed bits**; and there is now **no
known sub-problem strictly weaker than the residue with a demonstrated payoff.** Every remaining
route costs the full residue.

---

## 6. Corrections to the corpus

1. **`THE_RESIDUE.md:132`** — the `ε = poly(n)` row is tagged **"weaker — LP tolerates it
   linearly"**. The tolerance is real (the LP degrades linearly, never vacuously); the
   **"weaker" is wrong**. It is equivalent, by §3. The `§4` table's "strength needed" column
   should read **"equivalent — see `eps_polynomial_attack.md` §3"**.
2. **`delsarte_lp.md` §8** — the honest-reading sentence "`eps` is `O(1)` across everything
   measured (`0 … 7.71`)" must be corrected: the note's own §2 table records `28.4444` at
   `p = 17`. Correct statement: *"`ε` is `O(1)` for `p ≳ 5·p_min`; at `p_min` it is a constant
   fraction of `Λ_max−1` and is unbounded as `Λ_max` grows."*
3. **`delsarte_lp.md` §8.1** — the "circularity warning" should be upgraded from a warning about
   one strategy to the statement of an equivalence, since the note already contains both halves.

---

## 7. What this leaves

The honest position after this session:

- The residue is unchanged and is now the **only** target; nothing weaker with a payoff exists.
- `Nsp_prime_dependence.md` §11.3 remains the sharpest form: bound `K`, the number of sporadic
  `μ_n`-orbits at the single distinguished fibre `z = 0`. That is one deterministic integer, not
  a max over exponentially many fibres.
- The `p_min` discipline has now overturned **six** banked measurements. It should be a standing
  requirement, not a lesson.
- ⚠ Scope of this note: `ε` re-measured exhaustively at `n = 16` (132 cells, all `p ≡ 1 mod 16`
  to 1201, `m ∈ {6,8,10}`, `w ∈ {2,3}`). Larger domains were launched but are not included here;
  the equivalence theorem of §3 is independent of `n` and does not rest on the measurement.
