# The Jo degree-count route to C1: does μ_n arithmetic control the h-scaling of the bad-parameter locus?

*2026-07-23, Track-A depth agent (FRI). Charge: pursue the fresh lead from the Jo-1432 read-through
— the degree-count route to C1's fold sector. Context: the 2026-07-23 self-averaging synthesis
proved the internal moment/MGF route DEAD (the sufficient lemma = Ω(n)-moment control = the full
worst case). Jo 2026/1432 bounds the per-line bad-MCA-parameter count by `O_{r,h}(K⁶)` — an
algebraic count — for ARBITRARY evaluation sets `L`, at FIXED `h` steps past Johnson (gain `O(1/n)`).
The C1 fold sector needs `h = Θ(n)` (constant-width). CRUX: **does the smooth-`μ_n` arithmetic
control the `h`-scaling of the bad-parameter count where a general-`L` method cannot?** Tools:
norm-rigidity T1, the `f=ord_n(p)` delineation T3, the covered-cell cluster machinery, and the
`experiments/open_family_gamma.py` core (machine-cross-validated there). New: `experiments/
jo_h_scaling.py`. Companions: `concurrent_jo_1432_readthrough.md`, `descent_e2_dial_attempt.md`,
`cluster_count_covered_cells_degree_stratified.md`, `fold_descent_contraction.md`. Per
`RESEARCH_METHODOLOGY.md` §7 — honest outcome taxonomy; n≤64 licenses nothing asymptotic. No file
modified; no commit.*

---

## 0. Verdict, front-loaded

> **OUTCOME: INCONCLUSIVE-AT-SCALE, structurally leaning OBSTRUCTION.** The degree-count route is
> neither shown live nor shown dead. The decisive quantity — whether the `O_{r,h}(K⁶)` constant's
> `h`-dependence is polynomial (⇒ constant-width reachable, C1's fold sector advances) or blows up
> (⇒ same wall) — is **not resolved**: Jo's actual engine is unread (PDF Cloudflare-blocked, still),
> the crude moment argument that killed the internal route provably does NOT settle it (it would kill
> Jo's *proven* fixed-`h` result too, §3.3), and the numeric window at `n≤64` is too compressed to
> trace the intermediate `h`-curve (§4).
>
> **The two things I DID establish (sharp):**
> 1. **[DERIV] The bad-parameter count for the high-degree fold line IS the moving cluster `N̄` that
>    norm-rigidity T1 does not reach.** Via the peel `r_o = c_o + e_o` (my descent note §2.1), each
>    bad parameter `γ` gives a codeword in the augmented code `D = C + ⟨r_o⟩`; since `deg r_o ≈ n−1`,
>    `D` has no in-phase RS superset and T1's fixed-word rigidity applies only to the *persistent*
>    (`L̄`) slice, not the *moving* (`N̄`) count. **Numerically confirmed:** the T1-controlled part
>    `Λ₀` is a negligible `O(1)` (`≤ 6`) slice of `|Γ|` (which reaches `~2.7·10⁴`) at the transition.
>    So the arithmetic tool we *currently wield* (T1) gives **no purchase** on the bad-count's
>    `h`-scaling.
> 2. **[DERIV, consistency] For general `L`, the `O_{r,h}(K⁶)` constant MUST blow up as `h → Θ(n)`.**
>    Else constant-width MCA past Johnson would be proved for *arbitrary* evaluation sets — but that
>    is the open Grand MCA Challenge, with up-to-capacity refuted (KKH / Crites–Stewart). So Jo's
>    fixed-`h` bound cannot extend to constant width for general `L`. **The only live hope is that
>    `μ_n`'s specific arithmetic beats this general-`L` blow-up** — which is exactly the unresolved
>    crux.
>
> **Sharpest single sentence:** the route's fate turns entirely on the `h`-dependence of Jo's
> algebraic bad-parameter-locus degree on `μ_n` — an object T1 does not control and the crude moment
> bound cannot capture — so it is **genuinely open**, gated on (a) reading Jo's engine and (b) a
> `μ_n`-specific (smoothness-exploiting) refinement of it; the numeric shows **no smoothness
> advantage over generic `L`** at accessible scale but cannot resolve the intermediate regime.
>
> **Consequence for C1's cornering:** the moment route is dead; descent/`e₂` is dead (same wall);
> this degree-count route is **not** a third dead route — it is the one place still *open*, but only
> conditionally (unread engine + a needed `μ_n` refinement). C1 is not *more* cornered; it has one
> **precisely-located** live thread, and I state exactly what would decide it (§5).

---

## 1. Jo 2026/1432 PDF status (STEP 1)

Retried this session: eprint PDF **still Cloudflare-403**; **no** Wayback snapshot; **not** on arXiv
(title/keyword search empty); DBLP 0 hits. **Ceiling remains the verbatim abstract** (from
`concurrent_jo_1432_readthrough.md`). The `O_{r,h}(K⁶)` bad-parameter-count engine is **not named in
the abstract** (only the MDS-endpoint engine — "sharp lower bound on rejected local membership
tests" — is). So the `h`-dependence of the `O_{r,h}` constant, which is the entire crux, is
**unread**. All structural reasoning below is `[DERIV]` on the abstract + our tools, flagged.

---

## 2. The reframe and the crux, precisely

Jo's object: for the affine line `{f₁ + γ f₂}`, a parameter `γ` is **bad** at error budget `E` if
`f₁ + γ f₂` agrees with some codeword on `≥ n−E` coordinates without a common codeword explanation.
`ε_mca(C,E) = |Γ(E)|/q`, `Γ(E) =` the bad-`γ` set. Jo: `|Γ| ≤ O_{r,h}(K⁶)` at `E = ⌊n−√(n(K−1))⌋+h`
(Johnson `+h` integer steps), for arbitrary `L`, **fixed `h`**; relative-radius gain `O(1/n)`.

- **C1's fold sector** is exactly `|Γ|` for the high-degree fold line `f₂ = r_o` (`deg ≈ n−1`), and it
  needs `h = Θ(n)` (agreement `a = n−E = √(n(K−1)) − h` dropping by `Θ(n)` = a constant fraction
  below Johnson = the covered-strip radius `δ*`).
- **CRUX:** the `O_{r,h}(K⁶)` exponent is *fixed* (6); the `h`-scaling lives entirely in the constant
  `O_{r,h}`. Does `μ_n`'s arithmetic keep that constant `poly` as `h → Θ(n)` where general `L`
  cannot? Equivalently: is the **degree of the bad-parameter locus in `γ`** controlled by the smooth
  domain uniformly in `h`?

---

## 3. The structural model (STEP 2a) `[DERIV]`

### 3.1 The bad-parameter count is the moving cluster `N̄`, via the peel

For a bad `γ` there is `c_γ ∈ C` with `f₁ + γ r_o = c_γ` on an agreement set `S_γ`, `|S_γ| ≥ a`. The
peel (`descent_e2_dial_attempt.md` §2.1): `d_γ := c_γ − γ r_o ∈ D := C + ⟨r_o⟩`, and `d_γ = f₁` on
`S_γ`. So `Γ` injects into the fixed-word list `Λ(D, agreement ≥ a, f₁)` of the **augmented code**
`D`. Because `deg r_o ≈ n−1`, `D` has degree `≈ n−1` — **no in-phase RS superset**, so the norm-
rigidity/degree-stratified bound on `D` is **vacuous** (my descent §2.5, high-degree obstruction).
Equivalently, `|Γ|` is the **moving cluster** object `N̄`, not the fixed-word list `L̄`:

> **[DERIV] `|Γ|(a)` for the fold line = the moving cluster count `N̄(a)`. Norm-rigidity T1 bounds
> only the persistent/fixed-word slice `L̄ = Λ₀`, which the cluster bridge shows is an
> `ε_mca`-summand SEPARATE from `N̄` (`cluster… §1`). T1 gives no bound on `N̄`, hence none on `|Γ|`.**

This is the *same* structural wall as the descent negative — now seen as "the degree-count object is
the moving half, which our arithmetic does not reach." The `f=ord_n(p)` delineation T3 (which sharpens
the *fixed-word* height bound via the Frobenius closure) likewise acts on the persistent slice, not
the moving cluster — checked: T3's forced-zero count `|Ū|` is a statement about a *single* collision
difference `f_δ`, i.e. the fixed-word list, not the `γ`-family. So **neither T1 nor T3 controls `|Γ|`'s
`h`-scaling.** `[DERIV]`

### 3.2 The consistency bound: general-`L` degree MUST blow up in `h`

If `|Γ| = O_{r,h}(K⁶)` held with a `poly(h)` constant, then at `h = Θ(n)` it would give
`ε_mca = poly(n)/q` across a **constant-width** band for **arbitrary** `L` — i.e. the Grand MCA
Challenge solved in full generality. But up-to-capacity MCA is **refuted** (KKH 2026/782,
Crites–Stewart 2025/2046) and the constant-width case is open. Therefore **for general `L` the
`O_{r,h}` constant is super-polynomial in `h`** (the bad-parameter-locus degree blows up as you widen).
The route's only escape is a *domain-specific* (`μ_n`) improvement over the general bound. `[DERIV]`

### 3.3 Why the crude "moment wall" argument does NOT close the route (the load-bearing caveat)

A tempting shortcut: `|Γ| ≤ Σ_{c∈C} #{γ : mult_γ(x ↦ (c−f₁)/r_o) ≥ a}`, an `a`-th-moment/coincidence
control; and at fixed rate `a = √(nK) = Θ(n)`, so this is an `Ω(n)`-moment problem = the dead internal
route. **This argument is WRONG-as-stated and must be rejected:** the excess `a − K = √(nK) − K =
Θ(n)` is `Θ(n)` *already at Johnson* (`h=0`), yet Jo *proves* `|Γ| = O(K⁶)` there. So the crude
`a`-th-moment bound is far too lossy — it would contradict Jo's proven fixed-`h` result. Jo's engine
is a genuinely sharper **algebraic-degree** count (an incidence/resultant bound on the bad-parameter
variety) that beats moments. **Consequence:** we cannot declare the degree-count route dead by the
moment argument; the algebraic route is *strictly stronger* than the moment route at fixed `h`, and
whether a `μ_n`-refined version stays poly to `h=Θ(n)` is exactly what is unread/open. **This is why
the outcome is INCONCLUSIVE, not OBSTRUCTION.** `[DERIV — the key correction; do not conflate the
algebraic degree with the moment order]`

---

## 4. Numeric `h`-scaling (STEP 2b) — `experiments/jo_h_scaling.py` `[MEASURED, scale-caveated]`

Probe: fix `(n,k,p)`; sweep the agreement `a` from Johnson `a_J = ⌊√(n(k−1))⌋` down (`h = a_J − a`
steps past Johnson); measure, for the OPEN high-degree fold family, `|Γ|`, `N̄`, and `Λ₀` (the
T1-controlled fixed-word slice), on **smooth `μ_n` vs a generic random domain `L`** at the *same*
`(n,k,p)`. The `μ_n`-vs-`L` ratio is the direct test of "does smoothness control the `h`-scaling."

**What the data shows (4 cells: `n=16 k=2,4`; `n=32 k=3`; `n=64 k=2`):**

| observation | reading |
|---|---|
| `\|Γ\| ≈ 0` for `a` from `a_J` down to `~k+2`, then jumps to `~C(n,k+1)` at `a=k+1` | the resolvable window `[k+2, a_J]` is essentially empty; the only large value is the **trivial interpolation floor** `a=k+1` (domain-independent combinatorics) |
| at the `a=k+1` floor, **`μ_n` vs `L`: `|Γ|` = 40899 vs 40909, `N̄` = 37820 vs 37820 — `mu/L = 1.00`** (`n=64 k=2`; identical across cells) — *[from an exploratory uncapped run; the committed script caps at `a≥k+2` since this floor is domain-independent and uninformative]* | **no smoothness advantage** for the bad-count at the floor (as expected: `a=k+1` is combinatorial, not arithmetic) |
| `Λ₀` (T1 slice) stays `O(1)` (`≤ 6`) on **both** `μ_n` and `L`, throughout | confirms §3.1: T1 controls only a **negligible slice** of `|Γ|` (`6` vs `~2.7·10⁴`); the bad-count lives in the moving cluster T1 does not reach |
| intermediate `a∈[k+2, a_J)`: `|Γ|` is `0` or single-digit noise (`mu/L` ∈ {0.5, 0.83, 1.33} on 1–6 counts) | **the intermediate `h`-curve is UNRESOLVED at `n≤64`** — no signal separating poly from blow-up, no robust `μ_n`-vs-`L` difference |

**Honest numeric verdict: INCONCLUSIVE for the arithmetic `h`-scaling.** The window between Johnson
(`|Γ|≈0`) and the trivial floor (`|Γ|≈C(n,k+1)`) is too narrow at `n≤64` to resolve the intermediate
degree growth or a `μ_n`-vs-`L` gap. The *only* robust readouts — (i) `Λ₀` (T1) is a negligible slice,
(ii) `μ_n ≈ L` at the (combinatorial) transition — both *corroborate* the structural picture (§3.1:
the bad-count is the moving cluster, arithmetic-uncontrolled by T1) but do **not** decide whether a
sharper `μ_n`-specific argument could control it. **Do not read `mu/L = 1.00` as proof of "no
arithmetic advantage" — it is measured at the trivial floor where no method uses arithmetic.**

---

## 5. Honest outcome taxonomy (STEP 3) and what would decide it

**Taxonomy verdict: INCONCLUSIVE-AT-SCALE, structurally leaning OBSTRUCTION.**

- Not **ROUTE-LIVE**: no arithmetic control demonstrated; T1/T3 provably reach only the persistent
  slice (§3.1), which is a negligible part of `|Γ|` (§4).
- Not **OBSTRUCTION** (proven dead): the crude moment argument that would prove it dead is invalid
  (§3.3, it kills Jo's own fixed-`h` theorem); Jo's algebraic-degree engine is strictly stronger and
  unread, so a `μ_n`-refined version is not excluded.
- **INCONCLUSIVE-AT-SCALE** is the honest label: the deciding object (the `h`-dependence of the
  bad-parameter-locus algebraic degree on `μ_n`) is neither computed structurally nor resolved
  numerically.

**What would decide it (concrete):**
1. **Read Jo's `O_{r,h}(K⁶)` engine** (the gating step). If it is an incidence/resultant degree
   count, extract its explicit `h`-dependence; then ask whether the smooth-`μ_n` structure (the
   `μ_{d₀}`-coset / norm map) lowers that degree uniformly in `h`. This is a *math* task once the PDF
   is in hand (retry Wayback in ~1–2 weeks, or email `sjo65@gatech.edu`).
2. **Numeric scale that would resolve the intermediate window:** need `a_J − k = √(nk) − k ≫ 1` with
   the **condensate block structure `d₀` resolvable** — i.e. moderate `k` (`~8–12`) and `n ≫ k²`, so
   `n ≳ 2^{10}–2^{12}`, `k ~ 8`, in-phase prime. That requires the **vectorized/large-`n` machinery**
   (numpy, not the pure-python `open_family_gamma` core), which is out of reach in this probe. At that
   scale one could trace `|Γ|(h)` on `μ_n` vs `L` across a genuine constant-fraction band and see
   whether `μ_n` slows the growth. **This is the deciding experiment.**

---

## 6. Ledger

| claim | tag |
|---|---|
| Jo PDF still Cloudflare-403; no Wayback/arXiv; engine unread | **[VERIFIED-negative]** (fetch attempts) |
| bad-parameter count `\|Γ\|`(fold line) = moving cluster `N̄` via the peel; T1 reaches only `L̄` | **[DERIV]** (descent §2.1/2.5 + cluster bridge) |
| T3 (`f=ord_n(p)`) also acts on the fixed-word slice, not the `γ`-family | **[DERIV]** |
| `Λ₀` (T1 slice) is a negligible `O(1)` (`≤6`) part of `\|Γ\|` (`~2.7·10⁴`) at the transition | **[MEASURED]** 4 cells |
| general-`L` `O_{r,h}` constant must blow up as `h→Θ(n)` (else Grand MCA solved) | **[DERIV, consistency]** |
| crude `a`-th-moment bound is invalid (excess `Θ(n)` already at Johnson, yet Jo proves `O(K⁶)`) — route NOT dead by the moment argument | **[DERIV — key caveat]** |
| numeric: intermediate `h`-window unresolved at `n≤64`; `μ_n≈L` only at the trivial floor `a=k+1` | **[MEASURED, INCONCLUSIVE]** |
| outcome: INCONCLUSIVE-AT-SCALE, leaning OBSTRUCTION; one live thread (unread engine + `μ_n` refinement) | **[assessment]** |
| deciding steps: read Jo's engine; large-`n` (`n≳2^{10}`, `k~8`) vectorized `μ_n`-vs-`L` `h`-sweep | **[plan]** |

## 7. Caveats and followups

- **The moment-route death does NOT transfer to the degree-count route** (§3.3). This is the single
  most important correction: the coordinator's framing ("moment route dead") does not by itself
  corner the degree-count route, because Jo's algebraic degree beats moments at fixed `h`. The route
  stays open pending the engine.
- **`n≤64` licenses nothing asymptotic** — the numeric is corroborative of the structural picture
  (T1-slice negligible; no smoothness gap at the combinatorial floor), not a separation.
- **`jo_h_scaling.py` is pure-python** (reuses the cross-validated `open_family_gamma` core); it caps
  the sweep at `a≥k+2` to drop the trivial `a=k+1` floor and finishes in ~40s. The deciding
  large-`n` experiment needs the vectorized core (separate build).
- **Not touched:** SOS/SDP degree-6, big-monodromy Layer-2; the direct worst-case computation of the
  open family `{wt(e_o)/n > γ}` (the campaign's standing target).
