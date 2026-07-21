# Newton-obstruction self-audit: three theorems survive, one measured "cap" does not

*2026-07-21. Audits today's banked results against the defect that forced the rs-mca
retraction — a hidden `e_1 = 0` (centring) assumption in a power-sum rigidity claim. Requested
after `audit_refs_rsmca.md` §2. Script: `experiments/newton_obstruction_audit.py` (A1–A5),
`experiments/nsp_sampling_extend.py` (item 4).*

**The rs-mca defect.** They retracted an all-bases rigidity theorem because, in a punctured
slab, `p_4(A) − p_4(B) = 4·e_1·Δ`: a dyadic frequency they believed fixed by the slab was only
fixed when `e_1 = 0`. An arbitrary-base assumption was load-bearing and hidden.

**Verdict, plainly.**

| result | status |
|---|---|
| (1) fold bijection `M ↔ (M², d)` and the descent | **SURVIVES — no hidden base.** [MEASURED exhaustively] |
| (2) (R8) char-0 half-window lift uniqueness | **SURVIVES — no hidden base.** [MEASURED + Sivek] |
| (3) circle-domain rank-2 / complex-conjugation | **SURVIVES — no hidden base.** [MEASURED] |
| (4) `N_sp ≤ 2` at `m = 5, 6` | **DOES NOT SURVIVE as a numeric cap.** It is the rs-mca mirage. `N_sp` reaches **3 at `p ≈ 1.94 n²`** and **33 in the density regime** at `n = 64`. No theorem rests on it, but the figure must be retracted. |

The three theorems are mine from today and they are clean. The `N_sp ≤ 2` reading is a corpus
calibration figure (not mine, not a theorem), and it is exactly the "small-sample mirage" the
coordinator flagged. Details below, with the generality under which each theorem may now be
quoted.

---

## 1. The fold bijection and descent — no `e_1 = 0` anywhere [SURVIVES]

**The identity, with nothing normalised.** For a multiset `M` on `μ_n`, every element is
`a = ε·s_y` with `ε = ±1` and `s_y = g^{i_y}` a fibre representative. Then `a^k = ε^k s_y^k`,
so with `c_y = mult(s_y)+mult(−s_y)`, `d_y = mult(s_y)−mult(−s_y)`:

```
   p_k(M) = Σ_y s_y^k [ mult(s_y) + (−1)^k mult(−s_y) ]
          = Σ_y c_y s_y^k     (k even)   = p_{k/2}(M²)
          = Σ_y d_y s_y^k     (k odd)    = signed half-window moment.
```

This is an **identity in `M`**, derived from `ε² = 1` alone. It invokes **no Newton relation,
no slab, no vanishing elementary symmetric function, no centring.** There is no step of the
form "`p_4` is determined by `{p_1,p_2,p_3}`" — the object `p_4(M) = p_2(M²)` is a *different
even datum*, not a higher power sum reconstructed from lower ones. So the rs-mca mechanism has
nothing to attach to.

**Verified with deliberately adverse inputs** (`newton_obstruction_audit.py`):

- **A1** — 3000 arbitrary uncentred multisets (2954 with `p_1 ≠ 0`): even-sum and odd-sum
  identity failures **0 / 0**.
- **A2 (exhaustive)** — every genuine collision `(A,B)` of sets at `n = 16`, over
  `p ∈ {97,193,257}`, `w ∈ {2,3,4}`, `m ∈ {4,…,8}`: **~40,000 collisions, of which the large
  majority are uncentred, descent violations = 0** in every single case. The descent
  `A,B share p_1..p_w ⟹ A², B² share p_1..p_{⌊w/2⌋}` holds identically, uncentred included.
- **A3** — reconstruction of `M` from `(M², d)` under **adversarial section choices** (random
  rep per fibre): **0 / 2000 failures.** The section is a labelling; changing it flips signs of
  `d` consistently and never affects the reconstruction. It is not a base point.
- **A5** — reproduced the rs-mca Newton relation itself in our coordinates
  (`p_4 = e_1p_3 − e_2p_2 + e_3p_1 − 4e_4`, exact) to confirm I understand their hole, then
  showed our fold does not invoke it.

> **May be quoted as:** *the fold bijection `M ↔ (M², d)` and the descent
> `Λ_v(m,w) ≤ C_v·Λ'_{v−1}(m,⌊w/2⌋)` are exact identities on multisets over `μ_n`, valid for
> arbitrary `M` (no centring, no dilation-normalisation, any fibre section). [THM]* The
> pessimistic content of `fold_descent_contraction.md` (that `C` is unbounded) is unaffected —
> if anything it is reinforced, since the identity is unconditional.

## 2. (R8) char-0 lift uniqueness — degree beats the window regardless of base [SURVIVES]

**The argument, checked for smuggled normalisation.** A difference of two lifts is
`f = (d − d')/2`, an integer vector on the half-window `{0,…,n/2−1}` (indexed by fibres — `d` is
a half-window object *by construction*, not by a centring choice). The `j = 1` condition is
`f(ζ) = 0` in `ℤ[ζ_n]`. Since `deg f ≤ n/2 − 1 < n/2 = deg Φ_n`, `f ≡ 0`.

The only ingredient is a **degree inequality**. It does not use `Σ f_i = 0`, does not centre
the collision, does not dilation-normalise, and does not fix a base point. The section choice
only flips signs of individual `f_i` (odd-frequency reps satisfy `(−s)^{2j−1} = −s^{2j−1}`),
which is absorbed into `d ↔ −d` and cannot make a nonzero `f` vanish.

**Verified** (A4): 200,000 nonzero half-window integer vectors, 186,119 of them **uncentred**
(`Σ f_i ≠ 0`), tested for `f(g) ≡ 0` across `p ∈ {97,193,257,353}`: **0 counterexamples.** A
nonzero half-window `f` never vanishes at `ζ`.

**Independent corroboration (Sivek, from the refs audit).** Vanishing sums of `k` distinct
`2^v`-th roots of unity exist iff `k` is even — but *all* are generated by antipodal pairs
`{ζ^a, ζ^{a+n/2}}`, and a half-window contains exactly one member of each pair. So no vanishing
sum survives the half-window restriction, which is precisely why the degree argument is not
merely available but *sharp*. Two independent routes (degree of `Φ_n`; Sivek's classification)
give the same conclusion.

> **May be quoted as:** *in characteristic zero, two lifts of a folded multiset sharing the
> `j = 1` odd-frequency datum are identical — from that single condition, for arbitrary
> (uncentred, unnormalised) lifts and any fibre section. [THM]*

## 3. Circle-domain rank-2 — a property of the condition module, not of a base [SURVIVES]

The finding: each frequency gives rank-2 over `𝔽_p`, but the recovered Galois element is
complex conjugation, useless because `δ̂(−j) = \overline{δ̂(j)}` for **rational** `δ`. The
identity `δ̂(−j) = \overline{δ̂(j)}` is just conjugation of a real-coefficient sum — it holds
for any integral `δ`, with no centring and no base point. `circle_domain_frobenius.py` V2
already verified `sol{j=1..w} = sol{j=±1..±w}` exactly for integral `δ` (6/6).

**Added base-check** (`newton_obstruction_audit` companion run): the `𝔽_p`-rank of the circle
condition matrix is **invariant under domain rotation** `g^i ↦ g^{i+shift}` (dilation) — ranks
`{4}` at `w=2`, `{6}` at `w=3`, constant across shifts `{0,1,3,5}`, `n ∈ {16,32}`. Rank-2 is a
property of the condition module, not of a chosen origin.

> **May be quoted as:** *on the circle the per-frequency `𝔽_p`-rank is 2 (vs 1
> multiplicatively), the extra element is complex conjugation, and it constrains no integral
> collision — dilation-invariantly, no base point. [MEASURED]*

## 4. `N_sp ≤ 2` at `m = 5, 6` — this is the rs-mca mirage, and it fails [RETRACT the figure]

The banked figure (`sporadic_variety_m5_m6.md` §1.3 table; `THE_RESIDUE.md` §110 lineage) reads
`N_sp = 1` at `m = 5, 6`, measured at `n ∈ {8,16,32}`, four primes each. The coordinator asked
whether this is the same shape as rs-mca's `k3` (believed `O(1)` from `ℓ ≤ 31`, grew at
`ℓ = 43`). **It is.** I extended the range — sweeping the prime hard, since the field was
rs-mca's mirage variable — with a meet-in-the-middle counter of
`#{M ⊆ μ_n : |M| = m, p_1(M) = p_2(M) = 0}` (cross-checked against the banked table: `n=32,
m=6, p=353 → N_sp=1` and `p=449 → N_sp=1`, both match; `m=5, p=257 → 1`; `m=4 → 0`).

**Two independent ways the cap is exceeded at `n = 64`:**

*(a) Density regime (`p ≲ n²`), counting-generic.* `N_sp` tracks the null `C(n,m)/(n·p²)`:

| `n` | `m` | `p` | `p/n²` | raw count | null `C(n,m)/p²` | ratio |
|---|---|---|---|---|---|---|
| 64 | 6 | 193 | 0.047 | 2144 | 2013 | 1.07 |
| 64 | 6 | 257 | 0.063 | 1376 | 1135 | 1.21 |
| 64 | 6 | 577 | 0.141 | 256 | 225 | 1.14 |
| 64 | 6 | 769 | 0.188 | 128 | 127 | 1.01 |

At `p = 193`, `N_sp = 2144/64 ≈ 33`. This is not a new arithmetic effect — it is the density,
which is large simply because `p ≈ 3n ≪ n²`. It nonetheless refutes `N_sp ≤ 2` as an *absolute*
statement over all admissible `p`.

*(b) Large-`p` arithmetic outliers (`p ≫ n²`), NOT counting-generic — the sharper finding.*

| `n` | `m` | `p` | `p/n²` | raw count | `N_sp` | null | ratio |
|---|---|---|---|---|---|---|---|
| 64 | 6 | 4993 | 1.22 | 64 | 1 | 3.01 | 21× |
| 64 | 6 | **7937** | **1.94** | **192** | **3** | 1.19 | **161×** |

At `p = 7937 ≈ 1.94 n²` — a prime nearly twice `n²`, well inside the "safe" regime where the
old sample lived — there are `192 = 3 × 64` sets forming **3 clean `μ_n`-orbits**, i.e.
`N_sp = 3`, at **161× the density null**. This is a genuine arithmetic sporadic cluster that
exceeds the cap of 2, and it cannot be dismissed as small-`p` density (the null there is `1.19`;
the count is `192`).

> **Verdict.** `N_sp ≤ 2` at `m = 5, 6` is a **small-sample maximum**, confirmed by the same
> mechanism as rs-mca's `k3`. It is exceeded (i) up to `≈ 33` in the density regime and (ii) by
> a genuine arithmetic outlier `N_sp = 3` at `p ≈ 1.94 n²` once `n` reaches 64. The figure must
> not be quoted as a cap.

**What range would be needed before trusting any cap.** A single `n` and `p ≳ n²` is
insufficient (that is what produced the "≤2"). One would need `n` swept well past 32 *and*
primes swept across the whole band `p ∈ [n, ~2n²]` — and even then the honest object is not a
fixed constant but `N_sp ≈ max( counting-generic C(n,m)/(n p²), arithmetic-outlier term )`. The
counting-generic term at fixed density `p ≈ n²` is `≈ C(n,m)/n^5 ≈ n/(m! )` for `m = 6` — it
**grows linearly in `n`** at fixed `m`, so no constant cap can exist asymptotically. This is
consistent with `THE_RESIDUE.md` §110's honest phrasing ("grows with `m`, peaking near
`m ≈ n/2`") but sharper: it grows in `n` too, and the specific value 2 was an `n ≤ 32` artefact.

**Does this break a theorem?** No. The `sporadic_variety_m5_m6.md` **theorem** is that `V_{m,2}`
is an absolutely irreducible quadric, never torus-adapted, hence carries finitely many *torsion
points* (Lang). That is a characteristic-zero finiteness and it stands — the mod-`p` subgroup
point count that `N_sp` measures is exactly the **open (R7)** question, which the note itself
flags as unsettled for `m ≥ 5`. The `N_sp = 3` outlier is a data point *about* (R7), not a
contradiction of anything banked as `[THM]`. Only the calibration figure "≤2" is wrong.

**Orbit subtlety (minor, recorded).** In the dense small-`p` regime some counts are not
multiples of `n` (`n=64, m=6, p=193`: `2144/64 = 33.5`), because sets invariant under a
nontrivial rotation form short orbits, so `N_sp = #sets/n` is itself imprecise there. At the
large-`p` outliers the counts are clean multiples (`192 = 3·64`, `64 = 1·64`), so `N_sp` is
well-defined where it matters. The orbit-count formula should carry a "full-orbit" caveat.

---

## 5. Actions

1. **Retract `N_sp ≤ 2` at `m = 5, 6` as a numeric cap** wherever quoted for calibration
   (`THE_RESIDUE.md` §110 lineage, `PHYSICS_REALITIES.md` §2's "`N_sp` peaks near `m≈n/2`" is
   fine; the specific "≤2" is not). Replace with: "counting-generic in the density regime, with
   arithmetic outliers `N_sp ≥ 3` at `p ≈ 2n²` once `n ≥ 64`; no fixed cap." *Flagged, not
   edited — `sporadic_variety_m5_m6.md` is owned by another agent; hand them the `p = 7937`
   datum.*
2. **The three theorems (fold bijection, (R8), circle rank-2) may be quoted with the
   generality boxed in §1–§3**: arbitrary/uncentred inputs, any section, dilation-invariant. No
   hypothesis needs adding.
3. Add the `N_sp` meet-in-the-middle sweep to the standard calibration battery, run across the
   full `p`-band, so the mirage cannot recur for this quantity.

**Bottom line.** The load-bearing items (1, 2) are clean and were the priority — no retraction
there. The circle result (3) is clean. The one thing that fails is a measured constant that no
theorem depends on, and it fails in exactly the way the coordinator predicted: a small-sample
maximum that grows once the range is extended. Reporting it as a failure rather than dressing
it up: **`N_sp ≤ 2` is dead; `N_sp` for `m = 5,6` is unbounded in the sense that matters.**

---

## 6. Independent second audit (2026-07-21, fresh session) — all four verdicts CONFIRMED

*Re-run from scratch with a separately-written script `experiments/fold_bijection_audit.py`
(does not import the §1–§5 machinery) plus a `p_min` sweep via `experiments/Nsp_m56_density.py`.
Purpose: adversarial re-check of the two load-bearing items and the `N_sp` figure, independent
of the code that produced §1–§5. Everything above reproduces.*

**(1) Fold bijection — CONFIRMED base-free.** New script, `𝔽_p` power sums up to the full range
`w = n−1`, `n = 8,16,32`, two primes each:
- **T1** identity on the nose, 200 random `m`-subsets per case, `m ∈ {n/4, n/2}`: **OK 12/12**.
- **T2** (the direct rs-mca analogue) identity **invariant under swapping half the half-window
  representatives** `s_y ↔ −s_y`: **OK 6/6, base-free.** This is the acid test — a rep is exactly
  the "frequency" that rs-mca held fixed by an unstated normalisation; here re-choosing it freely
  leaves the identity intact because `d_y g^{i_y(2j−1)}` is invariant under the swap.
- **T3** identity **invariant under dilation** `M ↦ g^t M`: **OK 6/6.**
- **T4** `M ↦ (M², d)` **injective**, exhaustive at `n = 8,16`: **injective, all cases.**

  No `e_1 = 0`, no root set to `1`, no centring appears anywhere in the derivation
  `p_t(M) = Σ_y s_y^t[mult(s_y) + (−1)^t mult(−s_y)]`; the only input is `(−s)^t = (−1)^t s^t`.

**(2) (R8) char-0 uniqueness — CONFIRMED base-free.** The degree bound `deg f < n/2 = deg Φ_n`
uses only the *canonical* half-window `{0,…,n/2−1}` (one rep per antipodal pair, always
available for `n = 2^v` — a fact about `ℤ/n`, not a normalisation of the collision). Equivalently
`{ζ^0,…,ζ^{n/2−1}}` is the standard integral basis of `ℤ[ζ_n]`, so any nonzero integer half-window
combination is `≠ 0` — base-agnostic. Sivek (no antipodal pair in a half-window ⟹ no vanishing
sum) gives the same conclusion base-freely. The only genuine hypothesis is `n = 2^v` (standing).

**(3)/(4) `N_sp ≤ 2` at `m = 5,6` — CONFIRMED to be a sampling artefact, with the mechanism
pinned to `p_min`.** The prior audit found the outlier at `p ≈ 1.94 n²`; the second audit adds the
complementary and arguably more important half — the growth at the *smallest* admissible prime,
which the banked measurement (`lo = 8n` / "primes near `p*`") never reached:

| `m` | `n=16` (`p_min=17`) | `n=32` (`p_min=97`) | `n=64` (`p_min=193`) | banked "≤2" (near `p*`) |
|---|---|---|---|---|
| `N_sp`, `m=5` | 1 | 0 (max 1 @ p=257) | **5** | 2 |
| `N_sp`, `m=6` | 2 | **5** | **33.5** | 2 |
| `G(0,0)`, `m=6` | 32 | 160 | **2144** | — |

`N_sp` grows `2 → 5 → 33.5` over `n = 16,32,64` at `p_min`, tracking `Poisson(C(n,m)/(n p²))`
(O/E `0.7–1.8`). The distinguished-fibre count `G(0,0) = 2144` at `m=6,n=64,p_min` means
`Λ_max(6,2) ≥ 2144`. (The `m=6, n=64` counts `33.5, 21.5, 7.5` are non-integer — the short-orbit
/ stabiliser effect of `THE_RESIDUE.md` §3 — so the clean observable is `G(0,0)`, which grows
identically.) **The required coverage before any `N_sp` cap at fixed `m` can be asserted is a
sweep down to `p_min = min{p : p ≡ 1 (mod n)}` (Fermat family `p = n+1` is extremal) across
growing `n`; testing only `p ≳ p*` is structurally blind to the cap.**

**Net: no defect in the two load-bearing items. `N_sp ≤ 2` at `m = 5,6` retracted as a cap,
now by two independent routes (large-`p` arithmetic outlier + `p_min` density growth).**
