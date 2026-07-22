# The field staircase: switching to smaller primes down the decimation tower

*2026-07-22, field-staircase research agent. Charge: investigate the FIELD STAIRCASE — using
progressively smaller prime fields as the decimation tower descends — and identify the exact
lemma that would make the prime-switch (crossing) step sound. Starting brief:
`SESSION_2026-07-22_dialogue_captures.md` §3 (staircase flagged [OPEN, promising]). Grounded in
`audit_norm_per_rung_PROMOTED.md` (norm rigidity threshold), `field_search_artifacts.md`
(melting minima + admissible-prime ladder), `general_crystal_theorems_G1-G4.md` §G4 (fold = norm
map inside ONE field's tower — the obstruction), `pq_crystals_connections.md` §4.1 (modulus
switching as the imported lattice-crypto tool). Canon terms per `paper_terminology_policy.md`
Amendments 1–6: **decimation step, layer, round, melting curve**. Numerics:
`experiments/field_staircase_profile.py` (new, this note; sympy-certified primes). notes/ +
experiments/ only; no rust/ or tex/ touched.*

*Tag key: **[COMPUTED]** = sympy/arithmetic this session; **[VERIFIED source]** = fetched and read
this session; **[THM audited]** = re-used from an in-repo promoted theorem; **[DERIV]** = assembled
here; **[OPEN]** = flagged gap.*

---

## 0. VERDICT (read first) — **NET-NEGATIVE at current costs; the free/algebraic crossing is BROKEN**

The staircase is **real and unconditionally quantified**, but it does not pay for itself.

1. **The over-provisioning is real and small.** [COMPUTED] Per decimation step the domain halves,
   the surviving window halves, `γ = w/n` is preserved, and `K` halves; so the *operative* (m-lens)
   melting-curve minimum `log₂p` falls by exactly **`1/(2γ_J) ≈ 2.414 bits per layer`**
   (`γ_J = √ρ−ρ = 0.207` at `ρ=1/2`). A single-field tower pins every layer at the layer-0 minimum,
   so deep layers are over-provisioned by ~2.4 bits/element/layer. Idealized savings (FRI-layer
   weighted, assuming a *free* crossing): **0.30 / 4.96 / 5.03 / 80.9 Mbit** at the four deployment
   points. This is the direction-1 upper bound and it ignores the crossing.

2. **The crossing step is the whole problem, and it has no cheap sound form.** [DERIV + VERIFIED
   source] The decimation fold is the function-field norm `N_{F_p(X)/F_p(X²)}` **internal to one
   characteristic** (G4). Crossing `F_p → F_{p'}` with `p ≠ p'` has **no algebraic consistency
   check**: the two fields share no common subfield (different characteristic ⟹ no ring homomorphism
   either way), so the per-query FRI fold-equation `f_r(x)` vs `f_{r+1}(x²)` is not even well-formed
   across the crossing. Of the three candidate constructions: **(a) modulus switching is BROKEN**
   (exact syndromes have no noise budget for rounding error; and roots of unity in `F_p` vs `F_{p'}`
   are unrelated integers — nothing to round); **(c) shared-algebraic-anchor batching is BROKEN**
   (no cross-characteristic anchor exists; every literature batching lemma — FRI batching, Binius
   ring-switching, STIR/WHIR domain shifts — lives inside one characteristic); **(b) CRT /
   base-decomposition re-encoding with a consistency proof is the ONLY sound crossing**, and it is
   exactly the "bit-decomposition + hashing nonarithmetic bridge" that `SESSION §2` already flagged
   as destroying the layer=syndrome linearity.

3. **Best sound crossing (b) is NET-NEGATIVE at realistic cost.** [COMPUTED] A sound
   cross-characteristic re-encode costs **≥ one field element per element crossed** (commit the
   integer digits, prove both reductions, fresh Merkle leaf). Per-element *saving* is `O(bits)`;
   per-element *crossing cost* is `O(field size)`. At the realistic cost `C ≈ 3·log₂p₀` the best
   single switch is **net-negative at all four points**. Break-even needs the accumulated saving
   `2·Δbits` to exceed `C`, i.e. `Δbits > ½C ≈ 1.5·log₂p₀ ≈ 45 bits`, i.e. **~19 layers deep at
   2.4 bits/layer** — below the floor of every deployment tower (which is only `~log₂w = 6–12`
   layers deep). The staircase break-even lies past the bottom of the tower.

4. **Named lemma a follow-up would have to prove first** (to flip this to OPEN-PROMISING): a
   **cross-characteristic fold-consistency lemma** — a proximity-gap / batching argument certifying,
   in `o(n_r)` verifier work, that a layer committed over `F_{p'}` is the norm-descendant of a layer
   committed over `F_p`. **G4 says this cannot be algebraic** (there is no norm map across
   characteristics); so the lemma, if it exists at all, must make the *hash-anchored* bridge (b)
   succinct enough that its amortized cost drops below `2·Δbits`/element. No such lemma is in the
   literature, and the obstruction is structural, not merely unproven.

**One-sentence paper placement (open-problems paragraph, draft):**
> *A single-field decimation tower over-provisions its deep layers — the melting-curve minimum falls
> ≈ 1/(2γ_J) ≈ 2.4 bits per layer — but reclaiming those bits by descending through smaller prime
> fields is obstructed: the decimation fold is the function-field norm N_{F_p(X)/F_p(X²)} internal to
> one characteristic (G4), so a prime switch admits no algebraic fold-consistency check and its only
> sound realization, a digit-decomposition re-encoding bridge, costs one field element per element
> crossed — exceeding the O(bits)-per-element saving at every deployment point we compute; whether a
> succinct cross-characteristic fold-consistency lemma can close this gap is open.*

---

## 1. PROFILE (Direction 1) — the staircase, unconditional [COMPUTED]

### 1.1 The per-step transform `(γ, K) → (γ', K')` (from the norm rigidity theorem)

From `audit_norm_per_rung_PROMOTED.md` §1 (rung step / descent, [THM audited]) one decimation step
(fold `μ_m → μ_{m/2}`, the G4 norm) acts on the melting-threshold parameters as:

| parameter | before (layer `r`) | after (layer `r+1`) |
|---|---|---|
| domain size | `n_r = n/2^r` | `n_r/2` |
| window / surviving degree | `w_r = ⌊w/2^r⌋` | `⌊w_r/2⌋` |
| symmetric difference `K = min(2m,n)` (or `\|MΔM'\|`) | `K_r` | `K_r/2` |
| gap `γ = w/n` | `γ` | `γ` **(preserved exactly for `w` even)** |

Substituting into the norm rigidity threshold `log₂p > (1/(2γ))(1+log₂K)`
(`audit_norm_per_rung_PROMOTED.md` §1, absorbed form, `K ≤ w³/54`):

- **full-form** (task-literal `γ=w/n`, `K=min(2w,n)`): `γ` preserved and `K` halves, so the minimum
  **drops by `1/(2γ)` bits per layer**. But full-form layer-0 is **thousands of bits** (4096–28672,
  matching `field_search_artifacts.md` §2) — *dominated / never deployed*.
- **m-lens** (low-weight resolved, the operative Diamantane optimum, `field_search_artifacts.md`
  §2): `log₂p_min(r) = (1 + log₂(2w_r))/(2γ_J)`. Since `w_r` halves, the minimum **drops by
  `1/(2γ_J) = 2.414 bits per layer`** — the operative staircase.

Both are reported below; **m-lens is primary** (the same reading `field_search_artifacts.md` §2/§6
flags as operative for a fixed-weight source).

### 1.2 The staircase profile (m-lens; smallest admissible prime per layer)

A layer's domain `μ_{n_r}` exists in `F_p` only if `n_r | p−1`, i.e. `p ≡ 1 (mod n_r)`. As `r`
grows the two-adicity requirement **relaxes**, so smaller primes become admissible deeper. The
per-layer optimum is the smallest prime `p ≡ 1 (mod n_r)` exceeding `log₂p_min(r)` (sympy-certified):

**`(n=2²⁴, w=2¹²)`, the demanding point** (full profile for all four points in the script):

| `r` | `n_r` | `w_r` | `melt_min` (b) | smallest admissible prime | `log₂p` |
|---|---|---|---|---|---|
| 0 | 2²⁴ | 4096 | 33.80 | `17314086913` (`129·2²⁷+1`-class) | 34.01 |
| 1 | 2²³ | 2048 | 31.38 | `4395630593` | 32.03 |
| 2 | 2²² | 1024 | 28.97 | `595591169` | 29.15 |
| 4 | 2²⁰ | 256 | 24.14 | `69206017` | 26.04 |
| 6 | 2¹⁸ | 64 | 19.31 | `5767169` | 22.46 |
| 8 | 2¹⁶ | 16 | 14.49 | `65537` (Fermat `F₄`) | 16.00 |
| 10 | 2¹⁴ | 4 | 9.66 | `65537` | 16.00 |
| 12 | 2¹² | 1 | 4.83 | `12289` (**= Falcon's prime**) | 13.59 |

Note the ladder is **sticky at the bottom**: once `n_r` is small the smallest admissible prime
plateaus (`65537`, then `12289`) because the `p ≡ 1 (mod n_r)` floor and the integer granularity
dominate the shrinking `melt_min`. A cute landing: the staircase bottoms out at `12289 = 3·2¹²+1`,
**Falcon's NTT prime** (`pq_crystals_connections.md` §1.1) — the smallest prime carrying `μ_{4096}`.

### 1.3 Idealized savings vs a single field pinned at the layer-0 minimum

Over-provisioned bits, three weightings (per-element excess; ×`w_r` = Diamantane syndromes/layer;
×`n_r` = FRI committed-layer elements/layer). **All assume a free crossing** — this is the
direction-1 upper bound the net accounting (§3) then charges against.

| `(n, w)` | depth (layers) | per-element (b) | syndrome-weighted (b) | FRI-layer-weighted (b) | full-form layer-0 (b, dominated) |
|---|---|---|---|---|---|
| `(2¹⁶, 2⁶)` | 7 | 50.7 | 290 | 296,659 | 4096 |
| `(2²⁰, 2⁸)` | 9 | 86.9 | 1,212 | 4,964,087 | 20480 |
| `(2²⁰, 2¹⁰)` | 11 | 132.8 | 4,915 | 5,033,307 | 6144 |
| `(2²⁴, 2¹²)` | 13 | 188.3 | 19,743 | 80,869,124 | 28672 |

Reading: the FRI-layer savings look large (dominated by the top layers, which carry `n_r ≈ n`
elements and the largest excess), but the **top layers are exactly where a switch is least
justified** (small accumulated depth below them), and the per-element saving is only ~2.4 b/layer.
The available prime ladder at each step is the `field_search_artifacts.md` enumeration restricted to
`p ≡ 1 (mod n_r)`; deep layers admit the entire small-prime tail (down to `12289`, `40961`,
`65537`, …), so *supply of small primes is not the constraint* — the crossing cost is.

---

## 2. THE CROSSING STEP (Direction 2) — soundness first

The fold is the norm map inside **one** field's tower (G4), so a prime switch needs a re-encoding
bridge `F_p → F_{p'}`. Three candidates; for each, the **exact soundness lemma required**, whether
it exists in the literature (checked at source), and the verdict.

### (a) Lattice-style modulus switching — **BROKEN** [DERIV + THM audited]

*Construction.* Round `p`-scaled values to the `p'`-scale: `v ↦ round(v · p'/p) ∈ F_{p'}`, the
`pq_crystals_connections.md` §4.1 imported move.

*Exact lemma required.* For every committed layer value, `round_{p→p'}` preserves **exact** syndrome
consistency with **zero** error: `∀j, S_j` over `F_{p'}` equals the reduction of the intended power
sum with no residual. Quantifier: `∀` layer elements, error term `= 0` (not `≤ noise budget`).

*Why it fails — two independent reasons, either fatal.*
1. **No noise budget.** LWE tolerates the rounding error because it hides in the noise; **our
   syndromes are exact algebraic identities** (`S_j = Σ α_i^j` mod `p`, and the fold identity
   `σ_M(X)σ_M(−X)(−1)^m = σ_{M²}(X²)` is an *exact* polynomial identity, G4). A nonzero rounding
   error has no home; it is not "small," it is *wrong*.
2. **Roots of unity do not survive rounding.** `μ_n ⊂ F_p` and `μ_n ⊂ F_{p'}` are **unrelated
   integer sets**: a primitive `n`-th root `ζ ≡ g (mod p)` and `ζ' ≡ g' (mod p')` are different
   residues with no metric relation, so `round(ζ · p'/p)` is not `ζ'` and need not even be an
   `n`-th root of unity mod `p'`. The data being crossed is *precisely* the object rounding cannot
   touch.

**Verdict: BROKEN.** Fatal, as the brief anticipated. Say so plainly in the paper.

### (b) CRT / base-decomposition re-encoding with a consistency proof — **SOUND, costly** [DERIV]

*Construction.* Lift each value to `ℤ`, commit its mixed-radix digits `(d_0,…,d_{t-1})` in base `b`,
and prove the recomposition reduces correctly on **both** sides: `Σ d_i b^i ≡ v_p (mod p)` and
`Σ d_i b^i ≡ v_{p'} (mod p')`, with digit range proofs `0 ≤ d_i < b`.

*Exact lemma required.* Commitment **binding** + arithmetic **recomposition soundness**: for a
binding commitment to `(d_i)` with each `d_i ∈ [0,b)` (enforced by a range/lookup argument), the
two recomposition equations hold **iff** the committed integer is a common lift of `v_p` and
`v_{p'}`; soundness error = the commitment's binding error + the range argument's error (both
negligible). Quantifier: `∀` crossed elements, `∃` a unique committed integer, standard knowledge
error.

*Does it exist?* **YES** — this is a standard gadget: range/lookup arguments + a linear
recomposition constraint, present in essentially every deployed SNARK (Plonkish lookups, LogUp,
Lasso-style range checks). Nothing new is needed for its *soundness*.

*The catch.* It is exactly the **"bit-decomposition + hashing nonarithmetic bridge"** that
`SESSION §2` flags: it **destroys the linearity that makes layers syndromes** (a re-encoded layer is
no longer a `F_p`-linear image of its parent — it is glued through `ℤ` and a hash). And the *cost* is
the point of the whole exercise (Direction 3): per crossed element, `t = ⌈log₂p / log₂b⌉` digit
commitments + `t` range proofs + two recomposition reductions + a fresh Merkle leaf.

**Verdict: ADMISSIBLE (sound) but the accounting (§3) makes it net-negative.**

### (c) Batch the crossing into the extension-field machinery via a shared anchor — **BROKEN → (b)** [VERIFIED source]

*Construction.* Prove equality of the two committed layers over different primes via a shared
hash/algebraic anchor, reusing the existing FRI batching / extension-field machinery.

*Exact lemma required.* A cross-characteristic batching lemma: `∃` a shared object `A` (a subfield
element, or a hash) such that a single random-linear or algebraic check over `A` certifies
layer-`F_p` and layer-`F_{p'}` encode the same data, with a proximity-gap-style soundness error
`≤ (deg)/|A|`.

*Does it exist?* **NO, for an algebraic anchor** — decisive fact: `F_p` and `F_{p'}` with `p ≠ p'`
**share no common subfield** (different characteristic ⟹ no ring homomorphism, the only common
subring is `{0}`), so there is no `A` over which an algebraic check is well-formed. Every batching
lemma in the literature lives **inside one characteristic**, checked at source:
- **Binius ring-switching** batches across binary extensions of *different sizes* but all of
  **characteristic 2**, a tower `F_2 ⊂ F_{2^k}` exploiting the **common subfield `F_2`** and its
  tensor decomposition [VERIFIED source: irreducible.com/fri-binius, Diamond–Posen "Polylog Proofs
  over Binary Towers" eprint 2024/504 — binary towers, char 2 throughout].
- **STIR** = "**Shift To Improve Rate**": the shift is a **rate** shift within one field
  (lower rate ⟹ easier proximity), not a characteristic shift [VERIFIED source: STIR eprint
  2024/390; WHIR eprint 2024/1586 — single-field Reed–Solomon proximity].
- **FRI batching lemmas** batch multiple functions over **one** evaluation domain in **one** field.

The only "shared anchor" available across characteristics is a **hash of the integer lifts** — which
is candidate (b). **Verdict: BROKEN as an algebraic batch; identical to (b) as a hash bridge.** No
extension-field machinery reaches across characteristics.

### 2.1 The structural obstruction, named (G4)

All three verdicts trace to one fact: **the decimation tower is a tower of function fields over ONE
`F_p`** (`general_crystal_theorems_G1-G4.md` §G4), and the fold is the field norm
`N_{F_p(X)/F_p(X²)}`, a map of `F_p`-algebras. **There is no norm map across characteristics** — the
crossing is not a morphism of the objects the theory is about. Hence the missing tool is a
**cross-characteristic fold-consistency lemma** (§0.4), and G4 says it cannot be algebraic: any sound
crossing is forced onto the hash-anchored bridge (b), whose cost §3 charges.

---

## 3. NET ACCOUNTING (Direction 3) — staircase savings minus crossing cost [COMPUTED]

Best sound candidate = (b). Model: switch **once** at layer `r*` (all layers `r ≥ r*` then use the
smaller prime `p_{r*}`). `savings(r*) = (log₂p₀ − log₂p_{r*})·Σ_{r≥r*} n_r`;
`cost(r*) = C·n_{r*}`, with `C` = per-element re-encode cost (bits). Two cost models:
- **optimistic** `C = 1·log₂p₀` (a single field-element re-commit — *unachievably cheap*, since a
  sound cross-characteristic proof cannot be one element; it needs the digit range proofs);
- **realistic** `C = 3·log₂p₀` (digit decomposition + range proofs + two recompositions + Merkle).

| `(n, w)` | best net, optimistic `C=1×` | best net, realistic `C=3×` |
|---|---|---|
| `(2¹⁶, 2⁶)` | `r*=5`: **−4,226 b** (net-neg) | `r*=6`: **−47,129 b** (net-neg) |
| `(2²⁰, 2⁸)` | `r*=7`: **−5,695 b** (net-neg) | `r*=8`: **−240,925 b** (net-neg) |
| `(2²⁰, 2¹⁰)` | `r*=7`: **+21,162 b** (net-POS) | `r*=10`: **−64,684 b** (net-neg) |
| `(2²⁴, 2¹²)` | `r*=8`: **+223,418 b** (net-POS) | `r*=12`: **−299,266 b** (net-neg) |

**Reading.** Under the *unphysical* optimistic model the deep, large points go net-positive — the
saving accumulates over `Σ_{r≥r*} n_r` elements below a switch placed mid-tower. But the optimistic
model is **not achievable for a sound crossing**: a cross-characteristic consistency proof is
inherently multi-element (you must commit the integer lift and range-check its digits — one field
element cannot bind a value in two characteristics). Under the **realistic** model (still generous —
it omits the fresh Merkle tree's log factor) the staircase is **net-negative at all four deployment
points**.

**Break-even.** Net-positive at a single switch needs `2·Δbits > C`, i.e.
`Δbits > ½C ≈ 1.5·log₂p₀ ≈ 45 bits`. At the operative rate `2.414 b/layer` that is **~19 layers
deep** — below the floor of every tower here (depth `= log₂w = 6–12`). **The break-even sits past
the bottom of the decimation tower**, where the domains are tiny (`n_r ≤ 2¹²`) and the absolute
saving is negligible anyway. The staircase never clears the bar at any current deployment point.

---

## 4. VERDICT (Direction 4)

**[NET-NEGATIVE at current costs]** — with the corollary that the *free / algebraic* crossing is
**[BROKEN]** (candidates (a) modulus switching and (c) shared-anchor batching), the *only* sound
crossing is **(b)** digit-decomposition re-encoding, and (b) loses the net accounting at every
deployment point under any physically achievable cost model.

- **What is unconditional and belongs in the paper as computed fact:** the per-layer
  over-provisioning (`1/(2γ_J) ≈ 2.4 bits/layer`, m-lens; `1/(2γ)` full-form), the four-point
  savings profile (§1.3), and the admissible-prime ladder per layer (§1.2, bottoming at Falcon's
  `12289`).
- **What is the obstruction:** G4 — the fold is `N_{F_p(X)/F_p(X²)}`, internal to one characteristic;
  no norm map crosses characteristics, so no algebraic fold-consistency check exists.
- **What a dedicated follow-up must prove first** to reopen the direction as OPEN-PROMISING: a
  **succinct cross-characteristic fold-consistency lemma** — a proximity-gap/batching argument
  certifying in `o(n_r)` verifier work that an `F_{p'}`-layer is the norm-descendant of an `F_p`-layer,
  with amortized per-element cost below `2·Δbits ≈ 5 bits`. G4 says it cannot be algebraic; it would
  have to make the hash-anchored bridge (b) asymptotically free, which no current lemma
  (FRI batching, Binius ring-switching, STIR/WHIR) does, because all of them stay inside one
  characteristic.

**Paper open-problems sentence:** as drafted in §0 (the `N_{F_p(X)/F_p(X²)}` obstruction sentence).

---

## 5. Ledger of claims

| claim | tag |
|---|---|
| per-step transform `n,w,K` halve, `γ` preserved (from norm rigidity §1) | [THM audited] + [DERIV] |
| m-lens melting min drops `1/(2γ_J)=2.414` b/layer; full-form drops `1/(2γ)` | [COMPUTED] |
| four-point staircase profiles + smallest admissible prime per layer (`p≡1 mod n_r`, sympy-certified) | [COMPUTED] |
| idealized savings 0.30/4.96/5.03/80.9 Mbit (FRI-layer weighted, free crossing) | [COMPUTED] |
| staircase bottoms at `12289` = Falcon's prime (smallest carrying `μ_{4096}`) | [COMPUTED] + [VERIFIED source, corpus `pq_crystals_connections.md`] |
| (a) modulus switching BROKEN: no noise budget for exact syndromes; roots of unity unrelated across `p,p'` | [DERIV] + [THM audited fold identity] |
| (b) CRT re-encode SOUND (standard range/recomposition gadget) but destroys layer=syndrome linearity | [DERIV] + [VERIFIED source, standard SNARK gadget] |
| (c) shared-algebraic-anchor BROKEN: `F_p,F_{p'}` share no common subfield across characteristics | [DERIV] |
| Binius ring-switching = char-2 tower, needs common subfield `F_2`; STIR/WHIR = rate shift, one field | [VERIFIED source: irreducible.com, eprint 2024/504, 2024/390, 2024/1586] |
| G4 obstruction: fold = `N_{F_p(X)/F_p(X²)}`, no cross-characteristic norm map | [THM audited: G1-G4 §G4] |
| net-negative at all four points under realistic crossing cost; break-even ~19 layers deep (below tower floor) | [COMPUTED] |

## 6. Scope / honest gaps

- The savings weightings (per-element / syndrome / FRI-layer) bracket the true figure; which one is
  "the" saving depends on what the tower commits (Diamantane syndromes vs full FRI layers). The
  **verdict is insensitive** to the choice — net-negative holds for all three, since the crossing
  cost scales with the same `n_r` the FRI-layer saving does but with a larger constant.
- The realistic cost `C = 3·log₂p₀` is an idealization (omits the fresh Merkle tree's `O(log n_r)`
  hash-path factor, which only *worsens* the crossing). A benchmarked re-encode circuit would
  sharpen the constant but cannot change the `O(bits)` vs `O(field-element)` asymmetry that drives
  the verdict.
- The m-lens-vs-full-form reading is inherited from `field_search_artifacts.md` §6 (flagged there);
  the staircase drop-per-layer is reported for both and the verdict holds under either.
- Not attempted: a construction of the missing cross-characteristic fold-consistency lemma. G4
  indicates the algebraic route is absent; whether a hash-based succinct argument can be made
  `o(n_r)` amortized is the genuine [OPEN] question a follow-up owns.
