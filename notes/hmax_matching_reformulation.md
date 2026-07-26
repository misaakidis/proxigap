# The collision graph is a **matching**: `h_max = 2` measured over full windows, `h_max = n/3` exactly when `3 | n`, and what that does to the target

*2026-07-26. Fell out of `VM_homogeneity_and_coset_cap.md` §4, where the observed max ordered-fibre
count came out `6, 12, 12` at `n = 64, 128, 256` — flat. That is `h_max ≤ 2` in multiset units, which
`BRAINSTORM_2026-07-26_postmerge.md` §0.2 had already measured at `n = 64`, and which contradicts a
claim banked in `crypto_sweep_verdict.md` §3. This note settles the contradiction, exhibits the exact
witness on the other side, and states the reformulation that survives. Script:
`experiments/hmax_window_and_omega.py`.*

---

## 1. The contradiction

| source | claim |
|---|---|
| `crypto_sweep_verdict.md` §3 | "Closing Conj:SA this way needs `θ = 0` — a pointwise `O(1)` bound on the fibre. **That is false: the fibre genuinely can be large for some `(e₁,e₂)`.**" |
| `BRAINSTORM_2026-07-26_postmerge.md` §0.2 | "every colliding fibre has **exactly 2** multisets — **49/49**" at `n = 64`, giving `Exc ⩽ 6n(n+1)(n+2)`, i.e. **Conj:SA with `C = 6`** |

Both cannot be right about `n = 2^v`. Measured, over **entire windows** (every prime `p ≡ 1 mod n`
with `n² < p < 4n²`), `h_max` = max number of *multisets* sharing a syndrome `(e₁, p₂)`:

| `n` | window size | **`h_max` over the whole window** | first attained | primes with any collision |
|---|---|---|---|---|
| 32 | 23 primes | **2** | `p = 1217` | 9 |
| 64 | 49 primes | **2** | `p = 4481` | 17 |
| 128 | 68 primes | **2** | `p = 17921` | 30 |
| 256 | 133 primes | **2** | `p = 65537` | 80 |

`[CONSISTENCY ✓]` reproduces `BRAINSTORM` §0.2 at `n = 64` and extends it an octave down and two
octaves up — **273 primes across four octaves, no fibre anywhere with three multisets**, while the
collision *rate* rises (39 %, 35 %, 44 %, 60 % of window primes carry at least one
collision). **Collisions become common; triples never appear.** That contrast is the content.

> ### `[CORRECTION 2026-07-26, same day — see exotic_triple_exhibited_n88.md]`
> **"Triples never appear" overstates what this census shows.** An exotic mod-`p` triple has since
> been exhibited at `n = 88`, `p ∈ {19273, 29921}` — verifiably *not* a `ℤ`-relation. Base rate over
> everything measured: `≈ 0.35 %` of primes. At that rate the expected number of triples in these 273
> `n = 2^v` primes is `≈ 0.96`, so observing zero looked consistent with an ordinary rate.
>
> **`[THIS CORRECTION IS ITSELF CORRECTED — see THE_OBJECT_AND_THE_GAP.md §5.]`** The base-rate
> transfer assumed the triple rate is `n`-independent; it is not. Orbit-corrected, the `n = 88`
> triples run at `≈1600×` the birthday rate (structural), and that enhancement at `n = 512` would
> predict a triple at essentially every one of the 221 window primes. **Measured: zero.** So the
> census does not merely fail to see rare events — it **excludes the `n = 88` mechanism**. `h_max = 2`
> now rests on 494 primes across five octaves with a quantified alternative ruled out.

> ### `[CORRECTION to crypto_sweep_verdict.md §3]`
> **"The fibre genuinely can be large" is unsupported for `n = 2^v`, and is measurably false in every
> window tested.** The sentence should not have been asserted. What follows in §2 is the reason it
> *felt* true — it is true, but only for other `n`.

---

## 2. The witness on the other side: `h_max = n/3` exactly when `3 | n` `[DERIV + MEASURED]`

Let `ω ∈ μ_n` be a primitive cube root of unity — which exists **iff `3 | n`**. For every `x ∈ μ_n`:

```text
     e₁({x, xω, xω²})  =  x(1 + ω + ω²)   =  0 ,
     p₂({x, xω, xω²})  =  x²(1 + ω² + ω⁴) =  x²(1 + ω² + ω)  =  0 .
```

So **all `n/3` distinct multisets `{x, xω, xω²}` land in the single fibre `(e₁, p₂) = (0,0)`.** They
are separated only by `e₃ = x³` — which the *truncated* symmetric map throws away. That is the whole
mechanism.

| `n` | `p` | `#{x, xω, xω²}` at `(0,0)` | **measured `h_max`** |
|---|---|---|---|
| 12 | 157 | 4 | **4** |
| 24 | 577 | 8 | **8** |
| 48 | 2593 | 16 | **16** |
| 96 | 9601 | 32 | **32** |

`h_max = n/3` **exactly** — the `ω`-orbit is not merely a lower bound, it is the maximum.

> ### The reconciliation `[DERIV — clean]`
> **`h_max` is a function of the *divisors* of `n`, not of `p`.** Any bound valid uniformly in `n`
> must accommodate `h_max = n/3`, so **no `n`-uniform theorem can give `θ = 0`** — which is exactly
> what `crypto_sweep_verdict.md` §3 was really observing about CZ/KSV. But Conj:SA lives at
> `n = 2^v`, where the construction does not exist. **The pointwise route is closed to `n`-uniform
> methods and open in our regime.**

This is `why_powers_of_two.md` §2 seen from the fibre side: Lam–Leung says a vanishing sum of
`N`-th roots of unity has length in `ℕp₁ + ⋯ + ℕp_k`; for `N = 2^v` the only prime is `2`, so every
minimal relation is an antipodal pair `{ζ, −ζ}`, and the length-3 relation `1 + ω + ω² = 0` — the
one that builds the large fibre — **is unavailable**. The `[3|s]·(4s² − 12s)` correction term in
`route1a_char0_theorem.md` is this same `μ_3` sum, in char 0.

---


> ### `[CORRECTED 2026-07-26 — see RECONCILIATION_with_the_validation_audit.md]`
> **The `h_max` programme targets the wrong object.** At `3│n` the ladder run gives `h_max = n/3` (`4,8,16,32,64`) **and Conj:SA still holds** — the whole anomaly is one class, `Exc(0,0) = 4n²−12n` exactly. `h_max ⩽ K ⟹ Exc ⩽ 6(K−1)n³` is correct but vacuous once `K` grows. Conj:SA needs only the `ℓ¹` statement `Σ_z\binom{h}{2} = O(n³)`, which has a factor-`n` cushion.

## 3. The reformulation that survives

Let `h(z)` be the number of multisets in fibre `z`, `M = \binom{n+2}{3}` the number of multisets, and
`o(A) ∈ {1,3,6}` the ordered weight. The exact identity (`BRAINSTORM` §0.2, 49/49):

```text
     Exc  =  2 Σ_{ {A,B} in a common fibre }  o(A) o(B)   ⩽  72 Σ_z \binom{h(z)}{2} .
```

Hence, with no other input:

```text
     h_max ⩽ K   ⟹   Σ_z \binom{h}{2} ⩽ (K−1)M/2   ⟹   Exc ⩽ 36(K−1)M ≈ 6(K−1) n³ .
```

> ### `[DERIV — the target restated]`
> **`h_max = O(1)` suffices for Conj:SA**, with `C = 6(K−1)`; the measured `K = 2` gives `C = 6`,
> beating the banked `C = 7`. And the honest converse: **Conj:SA ⟺ `Σ_z \binom{h(z)}{2} = O(n³)`**,
> an `ℓ¹` statement about the collision *pairs*, of which `h_max = O(1)` is the pointwise
> strengthening.

In conic language (`VM_homogeneity_and_coset_cap.md` §2), `h(z) ⩾ 3` says the plane conic

```text
     P_{s,q}(x₁,x₂)  =  x₁² + x₁x₂ + x₂² − s(x₁+x₂) + (s²−q)/2  =  0
```

meets the grid `μ_n × μ_n` in `≥ 18` points. So the target is:

> **A degree-2 curve in the Eisenstein family meets `μ_{2^v} × μ_{2^v} ⊂ 𝔸²(F_p)` in at most 12
> points.** Corvaja–Zannier/KSV give `≪ |G|^{2/3} = n^{2/3}` here; `3 | n` shows `O(1)` is false
> uniformly; **`n = 2^v` is exactly the hypothesis under which it is measurably true.**

### What must be invented, restated `[the sharpening]`

`g3_mod_p_defect_census.md` attempted a **mod-`p` Lam–Leung classification** and got to `n ⩽ 8` with
`0/2464` overlap between the mod-`p` and the ℤ relations. **But a classification is more than is
needed.** The requirement is only:

> **no three multisets share `(e₁, p₂)`** — equivalently, the collision graph on the `M ≈ n³/6`
> multisets is a **matching**, not merely sparse.

That is strictly weaker than classifying the mod-`p` vanishing sums, and it is of the *type*
(`what_math_must_be_invented.md` §1) that can produce a constant: a degree/order count, not an
estimate. **Conj:SA reduces to a mod-`p` shadow of `route1a_char0_theorem.md`, weakened from an exact
count to a bounded-multiplicity statement.**

---

## 4. Honest caveats

1. **This is a reformulation, not a proof.** `h_max ⩽ 2` is itself an `ℓ^∞` statement over `≈ p²`
   fibres — precisely the `max_z` step that `GAP_LEDGER.md` I1 and `C1_convergence_and_bounds_map.md`
   identify as the whole difficulty. Nothing here removes that; it *relocates* the target from an
   `ℓ²` sum to a bounded-multiplicity statement, which is a better-typed target, not an easier fact.
2. **`h_max ⩽ 2` may be stronger than Conj:SA needs and stronger than true at larger `n`.** Only
   `Σ_z \binom{h}{2} = O(n³)` is required. A single fibre with `h = n^{1/2}` would break `h_max = O(1)`
   without touching Conj:SA. The measured flatness (`2, 2, 2, 2` across 273 primes and four octaves) is
   evidence, not proof, and this corpus has retracted several patterns of that shape.
3. **The `3 | n` witness is char-`p` but not `p`-dependent** — it is the char-0 relation reduced. It
   does **not** show that mod-`p`-only relations (the ones `g3_mod_p_defect_census.md` found, with
   `0/2464` ℤ-overlap) cannot build a triple; it only shows where the *known* large fibres come from.
   **The gap is exactly there: exotic mod-`p` relations are unclassified, and they are the only route
   to `h ⩾ 3` when `n = 2^v`.** `[OPEN — the successor question]`

---

## 5. Status

| item | tag |
|---|---|
| `h_max = 2` over **full windows** at `n = 32, 64, 128, 256` (273 primes) | **[MEASURED]** — extends `BRAINSTORM` §0.2 by three octaves |
| `crypto_sweep_verdict.md` §3 "the fibre genuinely can be large" | **[CORRECTED]** — false for `n = 2^v` in every window tested |
| `{x, xω, xω²}` gives `n/3` multisets at `(0,0)` when `3 \| n` | **[DERIV]** |
| `h_max = n/3` **exactly**, measured at `n = 12, 24, 48, 96` | **[MEASURED]** |
| ⟹ `h_max` depends on **divisors of `n`**; no `n`-uniform method can give `O(1)` | **[DERIV — reconciles both sources]** |
| `h_max ⩽ K ⟹ Exc ⩽ 36(K−1)M ≈ 6(K−1)n³`; `K=2` gives `C = 6` | **[DERIV]** — beats banked `C = 7` |
| **Conj:SA ⟺ `Σ_z \binom{h(z)}{2} = O(n³)`; `h_max = O(1)` is the pointwise sufficient form** | **[DERIV]** |
| geometric form: a conic meets `μ_{2^v}²` in `⩽ 12` points | **[DERIV]** |
| the need is **bounded multiplicity**, not the mod-`p` Lam–Leung *classification* | **[DERIV — sharpens `g3_mod_p_defect_census.md`]** |
| exotic mod-`p` relations remain the only route to `h ⩾ 3` at `n = 2^v` | **[OPEN]** |
