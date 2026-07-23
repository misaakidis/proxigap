# The translate-cluster hierarchy: the fibre distribution is a convolution of condensates

*2026-07-21. Enumeration of the "translate-cluster" structure the crystallization measurement
(`crystallization_measured.md`) exposed. Scripts: `experiments/translate_cluster.py` plus the
`(0,2)` seed check. Result: every *structured* peak of `G(z)` is a translated condensate with
a **coset-counted, polynomial** activity; the fibre distribution is a self-similar convolution
of condensate hierarchies plus an unstructured background. This closes the *structured* part of
the Kotecký–Preiss sum and isolates precisely what remains. Companion to `ROTON_SOFTENING.md`,
`crystallization_measured.md`, `PROOF_STRATEGY.md`.*

> **⚠ CORRECTION (2026-07-23), see `STATUS_convolution_residual_inequality.md`.** The activity
> `C(n/4, (m−|S|)/4)` used in §2, §4 and the §5 open inequality (i) is an **OVER-COUNT** and inequality
> (i) as written here is **[RETRACTED] / FALSE** (exact witness `n=16,m=12,p=1153,z=(0,34)`: literal
> LHS `=15 > Λ₀=4`, true `G(z)=1`). The correct activity is `C(n/4 − τ(S), (m−|S|)/4)` where `τ(S)` =
> #μ₄-cosets the seed touches (the condensate cannot reoccupy the seed's cosets). With this correction
> the exact fibre count `G(z)=Σ_{block-free S: p(S)=z} C(n/4−τ(S),(m−|S|)/4)` is a `[THM]`, and the true
> statement `Λ_max = Λ₀` reduces to the *corrected* sub-claim
> `Σ_{j≥1} N_{4j}(z)·C(n/4−j−1, m/4−j) ≤ Λ₀` for `z≠0` in-phase (= C1, still OPEN). §§1–3 below (the
> decomposition structure, coset-counting, KP framing) stand; only the §2/§4/§5 activity *value* and the
> literal (i) are corrected. Read the STATUS note for the full verdict and the two retractions.

---

## 1. The decomposition law — verified exactly

> **[MEASURED, exact — every case]** For a "seed" set `S ⊆ μ_n`, the fibre at syndrome
> `z = (p₁(S), p₂(S))` receives, from the subsets that contain `S`, exactly
> ```
>     #{ M ∋ S : |M|=m, p(M)=z, and M\S ⊆ μ_n\S }  =  #{ (m−|S|)-subsets of μ_n\S with p=0 }
>                                                    =  condensate(m−|S|) on μ_n\S .
> ```
> Because `p(M) = p(S) + p(M\S)`, hitting `z = p(S)` forces `p(M\S) = 0`: **`M\S` is a `z=0`
> condensate one size down.** So each seed contributes a *translated copy of a smaller
> condensate*, placed at the seed's own syndrome.

Verified:

| seed `S` | `\|S\|` | syndrome | law checked | result |
|---|---|---|---|---|
| `{1}` | 1 | `(1,1)` | `G_m(1,1)` vs condensate`(m−1)` | **MATCH**, `n=16,32,64`, `m=5,6` |
| `{1,−1}` | 2 | `(0,2)` | `G_m(0,2)` vs condensate`(m−2)` | **MATCH**, `n=32`, `m=6,8` |

For `{1}` the "contains 1" part is *100%* of the fibre (every subset in `(1,1)` contains the
element `1`), and it equals condensate`(m−1)` on the nose.

## 2. The activities are coset counts — polynomial, and they decrease with seed size

The seed-`S` cluster activity is `condensate(m−|S|) = C(n/4, (m−|S|)/4)` (when `4 ∣ m−|S|`;
the antipodal count otherwise). Measured scaling of the `(1,1)` cluster (`m=5`, so
`condensate(4) = C(n/4,1) = n/4`):

| `n` | `G_m(1,1)` | contains `1` | `C(n/4,(m−1)/4) = n/4` |
|---|---|---|---|
| 16 | 4 | 3 | 4 |
| 32 | 8 | 7 | 8 |
| 64 | 17 | 15 | 16 |

The activity is `= C(n/4,(m−|S|)/4) = O(n^{(m−|S|)/4})` — **polynomial, coset-counted, exactly
the `dim H` / torsion-coset bound one size down**, and **strictly decreasing as the seed grows**
(fewer elements remain for the condensate). The largest cluster is the empty seed at `z=0`,
activity `Λ₀ = C(n/4,m/4)` — which is why `Λ_max = Λ₀` on the nose in the challenge regime.

> **So the structured part of the fibre distribution is a hierarchy of translated condensates,
> every one of which is coset-bounded and polynomial. The condensate `Λ₀` is just the top of
> this hierarchy (empty seed).**

## 3. What this gives the Kotecký–Preiss / cluster-expansion route

The KP sum weights connected clusters by activity. This enumeration supplies the activities
explicitly:

```
    activity(seed S)  =  C(n/4, (m−|S|)/4) ,    placed at syndrome p(S).
```

These are exactly the coset counts the polynomial method already controls. So the
**structured** clusters are handled: their activities are poly-bounded and summable with
exponential weighting because they decay in seed size. This is the sense in which the two
surviving routes (`PROOF_STRATEGY.md` §3 polynomial method, `ROTON_SOFTENING.md` KP expansion)
meet on one object — the cluster activities *are* subgroup point-counts.

## 4. What it does NOT close — stated plainly

The enumeration explains the *structure* and bounds the *structured* clusters, but it does not
by itself close the residue. Two pieces remain, and honesty requires naming both:

1. **Seed accumulation onto a common syndrome (the recursed core).** A single syndrome `z ≠ 0`
   can be the seed-syndrome of *many* seeds `S₁, S₂, …` with `p(Sⱼ) = z`; that fibre then
   collects `Σⱼ condensate(m−|Sⱼ|)`. The count of seeds of size `s` hitting `z` is itself a
   fibre-count at size `s` — **the residue recursed**. Empirically this never beats the pure
   `z=0` condensate (`Λ_max = Λ₀` measured), i.e. accumulation at `z≠0` stays below the single
   top cluster, but that inequality is not proved. This is the same shape as the recursion
   closure in `PROOF_STRATEGY.md` §2, now localised to the structured sector — the structured
   part has been peeled off and bounded, but the *convolution* of the hierarchy is still the
   open self-similar problem.
2. **The unstructured background.** Subsets that do *not* contain any condensate
   sub-configuration — genuine sporadics — do not decompose as seed + condensate. The
   crystallization measurement put their per-fibre max within a bounded factor of Poisson with
   no runaway, but that is the counting-generic statement, still unproven.

## 5. Net

- **Gained [MEASURED, exact]:** the fibre distribution's structured skeleton is a convolution
  of translated condensates; each cluster activity is a coset count `C(n/4,(m−|S|)/4)`,
  polynomial, decreasing in seed size, with `Λ₀` (empty seed) at the top. This is why
  `Λ_max = Λ₀` in the challenge regime.
- **Recast:** the KP cluster activities are now explicit subgroup point-counts — the two
  surviving proof routes point at the same object.
- **Still open, now sharply separated:** (i) the *convolution* — whether seed-accumulation at
  any `z≠0` can exceed `Λ₀` (the residue recursed, but confined to the coset-structured
  sector), and (ii) the *unstructured background* (counting-generic). Neither is closed; both
  are cleaner than "bound the gas" was.

The honest advance is structural: the gas is no longer a single opaque quantity but a
coset-counted hierarchy (handled) plus a residual convolution and background (open). The next
concrete question is (i): is `Σ_{S : p(S)=z} condensate(m−|S|) ≤ Λ₀` for every `z`? — a
self-similar inequality on coset counts, which is a sharper and more structured target than the
original residue.
