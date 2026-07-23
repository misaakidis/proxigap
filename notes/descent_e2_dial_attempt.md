# The e₂-dial / degree-descent attempt on the FRI fold sector: outcome, and the named obstruction

*2026-07-23, Track-A depth agent (FRI). Charge: attempt the descent that would land the deployed
FRI fold line in the degree-stratified [THM] sector — converting the `(c)`-column of
`fri_deployment_benchmark.md` from conditional to unconditional — or find and name the precise
obstruction. Re-read at full depth: `cluster_count_covered_cells_degree_stratified.md` §2–§3,§8
(the degree-stratified [THM] and its high-degree obstruction); `fold_descent_contraction.md` (the
list-object fold descent, closed NEGATIVELY); `Nt_attack.md` §B.2 (the `e₂`-dial as a *proximity*
descent, Lemma B2 [OPEN]); `audit_norm_per_rung_PROMOTED.md` §1 (the fixed-word rigidity [THM]);
`FRI_TRANSFER.md` §1,§3 (the soundness chain and the fold bijection). Numerics (new, exact,
stdlib): `experiments/descent_e2_validation.py`. Per `RESEARCH_METHODOLOGY.md` §7 a dead end is
recorded as a NEUTRAL STRUCTURAL LEMMA, not a failure. Did NOT touch root-level `fold_descent.md`
(parallel math-track). No existing file modified; no commit.*

---

## ADDENDUM / CORRECTION 2026-07-23 (post independent-judge review; `judge_open_attack_round.md` deliverable A)

*Per `RESEARCH_METHODOLOGY.md` §6 — recorded, not silently rewritten. Verdict: SOUND-WITH-
CORRECTIONS. The negative STANDS and is **strengthened** and **completed**; no conditionality
weakens; the fold sector does not reopen. Three framing/completeness fixes, applied throughout below:*

- **[A-1, completeness] The near-codeword ([THM]) escape sector is now explicitly dispatched
  (new §2.5) — it APPLIES to the fold line but is VACUOUS.** By the peel identity `r_o = c_o + e_o`,
  the fold generator genuinely agrees with the child codeword `c_o` off `E = supp(e_o)`, so the
  Lean carve-out `mcaBadFracProx_eq_zero_of_near_codeword` (L1036) formally applies. But it is a
  *two-radius* statement: it gives `ε_mca = 0` only at **proximity loss `wt(e_o)/n`**. For the
  soundness-relevant (folding-vulnerable) fold line `wt(e_o)/n ≈ 2δ*` (measured 0.44–0.50, C3), so
  it certifies soundness only for words `≈3δ*`-far, which **exceeds the RS covering radius `1−ρ`**
  (`DAS: 0.84–1.01 > 0.5`; `ethSTARK: 1.06–1.68 > 0.75`) — **no such word exists.** Vacuous. This
  closes the last [THM]-sector escape route.
- **[A-2, framing] The headline "duality" is corrected — and the correction STRENGTHENS it.** The
  degree-stratified theorem has **two** unconditional [THM] escape sectors: **low-degree**
  (`deg f₂ < t`) and **low-weight / near-codeword** (`f₂` = codeword off a small set). The
  worst-case fold generator `e_o` is **high in BOTH** dual coordinates — high degree AND high weight
  — so it evades both. The prior wording "the FRI adversary lives in low weight / sparse errors" was
  **wrong**: the `δ*`-far error is a **constant fraction** `≥ δ*n` (up to `0.56n > n/2` for
  ethSTARK), **not** sparse; and `deg e_o ≈ n/2` holds for *any* nonzero non-antipodal error, not
  because of low weight. The obstruction is a genuine two-coordinate escape, not a degree accident.
- **[A-3, terminology] The open case is the "high-weight-odd-part / folding-vulnerable" fold line**,
  not merely "high-degree." High degree is **necessary but not sufficient**: high-degree *low-weight*
  fold lines (`wt(e_o) = o(γn)`) ARE covered by the near-codeword sector, non-vacuously — and those
  are exactly the lines where the fold provably cannot bring a far word close (the γ-independent even
  part dominates), never the obstruction. The OPEN set is precisely `{wt(e_o)/n > γ}`.

*(Backbone unchanged and machine-checked: the fold-peel identity [THM, C2], `deg r_o = n₂−1`
[MEASURED, both primes], `Fold_γ(c) ∈ C_{i+1}`, `wt(folded) ≤ wt(e)`, C4 vacuity of the
degree-stratified bound. The script's measurements all reproduced; only its sparse-error comments
were reworded.)*

---

## 0. Verdict, front-loaded

> **The fold sector does NOT land in the [THM] sector. The e₂-dial is not turnable, and the
> obstruction is a clean, corpus-native structural fact — a TWO-COORDINATE ESCAPE:**
>
> The degree-stratified cluster [THM] gives unconditional `ε_mca ≤ poly(n)/|𝔽|` for a generator
> line in either of **two low-* [THM] sectors**: (i) **low-degree** generator (`deg f₂ < t`), or
> (ii) **low-weight / near-codeword** generator (`f₂` = codeword off a small set `E`, cost `0` at
> proximity loss `|E|/n`). [The scalar carve-out is the degenerate `E = ∅` case of (ii).] The
> deployed FRI fold line's generator is `r_o` = the **odd decimation of the committed parent word**,
> and by the peel identity `r_o = c_o + e_o` (`c_o ∈ C_{i+1}`, `e_o` = odd part of the error). The
> worst-case (folding-vulnerable) fold generator is **HIGH IN BOTH dual coordinates and so evades
> both sectors**:
> - **high degree** — `deg e_o ≈ n_{i+1} − 1 ≫ t` for *any* nonzero non-antipodal error (a generic
>   word has a full-degree interpolant); the low-degree sector fails.
> - **high weight** — `wt(e_o)/n ≈ 2δ*` (a *constant fraction*, measured 0.44–0.50), so the
>   near-codeword sector's two-radius statement is **VACUOUS**: it certifies soundness only for
>   words `(δ* + wt(e_o)/n) ≈ 2–3·δ*`-far, which exceeds the RS covering radius `1−ρ` across the
>   whole range (`DAS: 0.84–1.01 > 0.5`; `ethSTARK: 1.06–1.68 > 0.75`) — no such word exists.
>
> `[THM, elementary + MEASURED exact]`. Low degree and low weight are the two dual coordinates of the
> whole problem (the m/w duality the corpus is built on); the FRI error is a δ*-far constant fraction
> that is high in **both**, so the fold carries the adversary's freedom outside both [THM] sectors at
> once. The `e₂`-dial's remaining branches also collapse onto already-closed corpus negatives:
> - **proximity, "far" branch** (`r_o` far from the child code ⟹ small agreement excess ⟹ packing
>   bound): the packing bound is **exponential past Johnson** (`cluster... §2.2`) — no good;
> - **proximity, "close"/recursion branch** (recurse to the child rung): the recursion **is** the
>   fold-tower descent of the list object, which loses a factor `log n` per rung and needs
>   `p ≥ n^{1/γ}` — **closed negatively** in `fold_descent_contraction.md`.
>
> All routes are the same wall (the campaign's one factor `log n` = arithmetic self-averaging).
> **`(c)` stays conditional on self-averaging.** Empirically the fold sector *does* self-average
> (bad-γ fraction `O(n)/|𝔽|` in covered cells, `cluster... §5`), so the `(c)`-numbers are very likely
> correct — but no unconditional proof is available, and I can now say *precisely why* the FRI-native
> route (which looked strictly easier) is not.

**One genuinely new positive by-product** (the fold-peel identity, §2.1, elementary [THM], exact in
the validator): `Fold_γ(c+e) = Fold_γ(c) + (e_e + γ·e_o)` — the fold of a near-codeword parent is a
**child codeword plus the folded error**, with generator `e_o` = odd part of the error. This
reduces the fold cluster count to a moving-line list around the folded error, cleanly isolating the
obstruction in the single object `e_o` (high in both degree and weight).

---

## 1. The setup: what "the deployed fold line" is, exactly

Round `i` of FRI: parent domain `L_i = μ_{n_i}`, `n_i = n/2^i`, code `C_i = RS[L_i, k_i]`,
`k_i = ρ·n_i`. The prover has committed a word `f := f^{(i)}: L_i → 𝔽`. The verifier draws a fold
challenge `γ ∈ 𝔽` (extension) and the prover commits the child `f^{(i+1)}: L_{i+1} → 𝔽`. Write the
**even/odd decimation** of the parent (the fold bijection, `FRI_TRANSFER.md` §3,
`fold_descent_contraction.md` §1): for `y ∈ L_i` with `y² = X ∈ L_{i+1}`,

```
    f(y) = r_e(X) + y·r_o(X),        r_e, r_o : L_{i+1} → 𝔽 ,
    Fold_γ(f)(X) = r_e(X) + γ·r_o(X).
```

The **fold line** is `{r_e + γ·r_o : γ ∈ 𝔽}` — a line with **generator `f₂ = r_o`**. Round-by-round
soundness (`security_bits_ledger.md`, the RBR framing): assume the prover is cheating, i.e. `f` is
`δ*`-**far** from `C_i` (the "bad state"). To escape, the prover needs `Fold_γ(f)` to be `δ*`-close
to `C_{i+1}` for the drawn `γ` (then commit that as `f^{(i+1)}`). The per-round proximity-gap /
MCA error is the fraction of `γ` that lets this happen:

```
    ε_mca(C_i, δ*)  =  fraction of γ with  Fold_γ(f) ∈ Ball(C_{i+1}, δ*)   while f is δ*-far.
```

The machine-checked bridge (`Proxigap/LineDecoding.lean`, `cluster... §1`) reduces `ε_mca` of a
line to two class counts: the fixed-word list `L̄` (**discharged** by norm rigidity R1,
`= O(n)` in a covered cell) and the **cluster count `N̄`** — the single open input. The
degree-stratified [THM] (`cluster... §2.3`) bounds `N̄ = poly(n)` **iff `deg f₂ = deg r_o < t`**.

**So the question is: does the deployed fold generator `r_o` fall in either [THM] escape sector —
low-degree (`deg r_o < t`, §2.2) or low-weight/near-codeword (§2.5)?** The answer is no to both.

---

## 2. The derivation

### 2.1 The fold-peel identity [THM, elementary — new, exact in the validator]

Suppose `f = c + e` with `c ∈ C_i` a parent codeword (`deg c < k_i`) and `e` the error. Decimate
each: `c(y) = c_e(X) + y c_o(X)`, `e(y) = e_e(X) + y e_o(X)`. Linearity of decimation gives
`r_e = c_e + e_e`, `r_o = c_o + e_o`, hence

```
    Fold_γ(f) = (c_e + γ c_o) + (e_e + γ e_o) = Fold_γ(c) + (e_e + γ·e_o).
```

Two facts make this useful:

1. **`Fold_γ(c) ∈ C_{i+1}`** is a *child codeword*: `c_e, c_o` have degree `< ⌈k_i/2⌉ = k_{i+1}`,
   so `c_e + γ c_o ∈ RS[L_{i+1}, k_{i+1}]`. `[THM]` (validator: `deg Fold_γ(c) < k_{i+1}` at every
   cell).
2. **`e_e + γ e_o` is the folded error**, of weight `≤ wt(e)` (each parent error position maps into
   one child fibre). `[THM]` (validator: `wt(folded err) ≤ wt(e)` at every cell).

> **[THM] The fold cluster count `N̄` for the parent `c+e` equals the moving-line list count of the
> child code `C_{i+1}` around the folded error, with generator `e_o`.** The clean codeword part
> `Fold_γ(c)` peels off; the *entire* obstruction is carried by the single object `e_o` = the odd
> decimation of the error.

### 2.2 First [THM] sector (low degree): `deg r_o = deg e_o ≈ n/2` for any genuine error [THM + MEASURED]

`c_o` is low-degree (`< k_{i+1}`). So `deg r_o = deg(c_o + e_o) = deg e_o` whenever `deg e_o ≥
k_{i+1}`. And `e_o` is the odd decimation of the error `e`. A word with an arbitrary non-antipodal
support on `μ_{n_i}` has, generically, a **full-degree interpolant** (`deg ≈ n_i − 1`) — this holds
for *any* nonzero non-antipodal error, of **any** weight (it is **not** a low-weight phenomenon: a
`δ*`-far error of weight `≈ 0.5n` has a full-degree odd part just as a weight-1 error does). So `e_o`
on `μ_{n_{i+1}}` has `deg ≈ n_{i+1} − 1 ≈ n_i/2`.

> **[THM/MEASURED] `deg r_o ≈ n_{i+1} − 1 ≫ t` for every non-codeword parent.**
> Measured exactly (`descent_e2_validation.py`, `n ∈ {16,32,64}`, `p ∈ {193,769}`):
> `deg(c_o) = 1,2,7` (`< k₂`, codeword parent) vs `deg(r_o) = deg(e_o) = 7,15,31` (`= n₂−1`,
> maximal) once *any* error is present. The generic far parent also gives `n₂−1`.

The `deg r_o < t` hypothesis of the degree-stratified [THM] therefore **fails structurally**, not by
adversarial bad luck: the odd decimation of any evaluation-basis error is full-degree. This closes
the **low-degree** [THM] sector for the fold line. (The **low-weight / near-codeword** sector is
dispatched separately in §2.5 — it applies, but is vacuous, and that is where the deployment-relevant
subtlety lives.)

### 2.3 The one degree-escape is degenerate: antipodal error ⟹ scalar carve-out [MEASURED]

Could the adversary force *low-degree* `e_o`? The only way is an **antipodally-symmetric** error
`e(y) = e(−y)`, giving `e_o ≡ 0` identically (validator: `e_o = 0`, `deg = −1`). But `e_o ≡ 0` makes
the fold line **scalar/degenerate** (`f₂ = r_o = c_o`, a codeword) — the **scalar carve-out**,
already unconditional [THM] (`cluster... §4`, `mcaBadFrac_le_of_scalar`). So on the *degree*
coordinate:

```
    deg e_o HIGH  (any generic error)     →  low-degree [THM] sector FAILS (see §2.5 for weight)
    deg e_o ~ 0   (antipodal error)       →  scalar carve-out, already [THM]
```

But degree is **not** the whole story: a high-degree `e_o` can still be **low-weight** (a sparse
error has a full-degree *yet* low-weight odd part), and those lines are the second [THM] sector
(§2.5). The true dividing line is **weight**, not degree; the worst-case fold line is high in both.

### 2.4 The `e₂`-dial's proximity route, and why both branches are already-closed negatives

`Nt_attack.md` §B.2 (Lemma B2, [OPEN]) proposes descending on the **proximity** of `r_o` to the
child code instead of its degree: "if the odd part is `δ'`-far one level down, `e₂` small ⟹ packing
bound B1; if close, charge to the child-rung certificate." Both branches close negatively:

- **`r_o` far from `C_{i+1}`** (small agreement excess `e₂ = m₂ − k_{i+1}`): the only field-
  independent bound is the packing bound `N̄ ≤ C(M, m₂+1)/C(a, m₂+1)` (`cluster... §2.2`), which is
  **exponential in the past-Johnson mid-window** (`≈ (n/a)^{m₂+1}`, poly only for `a ≳ 0.91n`). No
  good. `[THM = cluster... §2.2]`
- **`r_o` close to `C_{i+1}`** (`§2.1`: `r_o` is `≤ 2δ*`-close to the child code via `c_o` —
  validator C3: `dist(r_o, C_{i+1}) = wt(e_o)`, rel `≤ 2δ*`): the *non-recursive* dispatch is the
  **near-codeword [THM] carve-out — which applies but is vacuous (§2.5)**. If instead one "charges to
  the child-rung certificate" by *recursion*, that recursion **is** the fold-tower descent of the
  list object — residual generator still `e_o`, `deg ≈ n/2` — which `fold_descent_contraction.md`
  proves **loses a factor `log n` per rung** (`Σ_u log₂ C_u ≈ n/p^γ`; needs `p ≥ n^{1/γ}` where the
  truth needs `p ≥ 2^{1/γ}`), weakest at the self-dual critical point `m = n/2`. **Closed negatively.**

So the proximity descent offers no route the degree descent didn't; it relabels the same wall.

### 2.5 Second [THM] sector (low weight / near-codeword): APPLIES to the fold line, but is VACUOUS [THM + MEASURED]

This is the escape route the low-degree analysis alone does not cover, and it must be dispatched
explicitly (judge finding A-1). The degree-stratified theorem's **near-codeword carve-out**
(`Proxigap/LineDecoding.lean`, `mcaBadFracProx_eq_zero_of_near_codeword` L1036;
`mcaBadFracProx_eq_zero_of_near_codeword` in `cluster... §4`) gives `ε_mca = 0` when the generator
`f₂` equals a codeword `v ∈ C_{i+1}` off a set `E`. By the peel identity `r_o = c_o + e_o` with
`c_o ∈ C_{i+1}` and `E = supp(e_o)`, **the fold generator genuinely satisfies this hypothesis** —
so, unlike the low-degree sector, this carve-out does *formally apply to the fold line*, regardless
of `deg r_o`. (Validator C3: `dist(r_o, C_{i+1}) = wt(e_o)`, exact witness `c_o`.)

**But it is a two-radius statement, and vacuous on the worst case.** The Lean hypothesis
(`hloss`, L1039) grants cost `0` only at **proximity loss `w/n = wt(e_o)/n`**: reading it as a
soundness statement, it proves `ε_mca = 0` only for parent words that are `(δ* + wt(e_o)/n)`-far
from `C_i`. For it to be **non-vacuous** the required far-radius must not exceed the RS covering
radius `1−ρ` (no word is farther), i.e.

```
    non-vacuous  ⟺  wt(e_o)/n  ≤  (1−ρ) − δ*  =  γ    (the proximity GAP, ≈ 0.16–0.21).
```

But the soundness-relevant, **folding-vulnerable** fold line has odd error `wt(e_o)/n ≈ 2δ*` — a
**constant fraction** (measured 0.44–0.50 at `δ*=0.30`, C3; bounded by `wt(e)/n_{i+1} = 2δ*`),
which is `≫ γ`. So the required far-radius exceeds the covering radius and **no such word exists**:

```
    DAS      δ*=0.338, 1−ρ=0.500:  need parent (0.84–1.01)-far  >  0.500   → VACUOUS
    ethSTARK δ*=0.561, 1−ρ=0.750:  need parent (1.06–1.68)-far  >  0.750   → VACUOUS
```

> **[THM + MEASURED] The near-codeword [THM] sector holds for the fold line but its hypothesis is
> unsatisfiable on the worst case (`wt(e_o)/n ≈ 2δ* > γ`), so it certifies soundness for no
> existing word.** It covers **only** fold lines with `wt(e_o)/n ≤ γ` — high-degree but
> **low-weight** odd part — and those are precisely the lines where the γ-independent even part
> `e_e` dominates the folded error, so the fold provably *cannot* bring a far word close (they were
> never the obstruction). The worst case is **high in both dual coordinates** — high degree
> (§2.2) AND high weight (here) — and evades both [THM] sectors.

This completes the dispatch: the two low-* [THM] sectors of the degree-stratified theorem are
low-degree and low-weight, and the deployed folding-vulnerable fold line escapes **both**.

---

## 3. Numeric validation (`experiments/descent_e2_validation.py`, exact, stdlib)

| check | claim | result |
|---|---|---|
| **C1** | `deg(r_o)` low only for a codeword parent; high with **any** error | `deg(c_o)=1/2/7` (`<k₂`) vs `deg(r_o)=7/15/31` (`=n₂−1`) at `n=16/32/64` — **confirmed, both primes** |
| **C1'** | mechanism = full-degree interpolant of any non-antipodal error (weight-independent) | `deg(e_o)=n₂−1` (odd part of the error is maximal-degree, at constant-fraction weight) |
| **C2** | fold-peel identity `Fold_γ(c+e)=Fold_γ(c)+(e_e+γe_o)` | **HOLDS exactly** at every cell; `Fold_γ(c)` is a child codeword (`deg<k₂`); `wt(folded err) ≤ wt(e)` |
| **C3** | near-codeword: `r_o` is `wt(e_o)`-close to `C_{i+1}`, and simultaneously high-degree | `dist(r_o,C_{i+1}) = wt(e_o)`, rel `≈ 2δ*` (0.44–0.50) **and** `deg(r_o)=n₂−1` — high in **both** coordinates |
| **C4** | fold-line low-degree `[THM]` bound is vacuous (`deg r_o ≥ child t`) | `deg(r_o)=7 ≥ t=6` in the covered `n=16` cell — **aug-RS bound VACUOUS**; bad-γ fraction `0` both in-phase and control (cell too small to separate; self-averaging *contrast* is `cluster... §5`) |
| **C5** | degree-coordinate dichotomy: only escape is `e_o≡0` = scalar | antipodal error ⟹ `e_o≡0` (scalar [THM]); generic ⟹ `deg=n₂−1` — **dichotomy confirmed** (weight is the real discriminator, §2.5) |

**Honest scope.** These are consistency cells (`n ≤ 64`); they establish the *degree* and *weight*
facts (C1–C3, C5) exactly and structurally (independent of `n`), and confirm the low-degree
`[THM]`-bound is vacuous for the fold line (C4). The near-codeword vacuity (§2.5) is a covering-radius
computation from `wt(e_o)/n ≈ 2δ*` (C3), not a separate measurement. They do **not** attempt to
measure self-averaging at scale — that contrast is banked at deployment-relevant cells in
`cluster... §5` and is not re-fought here.

---

## 4. Outcome taxonomy (per `RESEARCH_METHODOLOGY.md` §7)

- **NOT a [THM]-grade discharge.** The fold sector does not enter the unconditional [THM] sector.
- **A partial result WITH the missing lemma named precisely:** the fold `N̄` `=` moving-line list of
  the child code around `e_o` (§2.1, [THM]); its poly-bound is the **arithmetic self-averaging
  conjecture** for the RS + odd-decimation-of-error ensemble — the campaign's one factor `log n`.
  The FRI-native route does **not** reduce it.
- **A neutral structural lemma (the dead-end, recorded as a fact about the object):**

  > **[THM/structural] The FRI fold line's generator is the odd decimation `r_o = c_o + e_o` of the
  > committed parent word. The degree-stratified theorem offers two unconditional [THM] escape
  > sectors — low-degree (`deg f₂ < t`) and low-weight/near-codeword (`f₂` = codeword off a small
  > set) — and the deployed folding-vulnerable fold line evades BOTH: `deg e_o ≈ n/2` (any
  > non-antipodal error has a full-degree interpolant, at any weight) blocks the low-degree sector,
  > and `wt(e_o)/n ≈ 2δ* > γ` (a constant fraction, exceeding the proximity gap) makes the
  > near-codeword carve-out vacuous — its cost-0 radius `δ*+wt(e_o)/n` exceeds the RS covering radius
  > `1−ρ`, so no word satisfies its hypothesis. The `e₂`-dial's proximity variant reduces to either
  > the exponential packing bound (`cluster... §2.2`) or the `log n`-lossy fold-tower descent
  > (`fold_descent_contraction.md`), both already closed. All routes are one wall: arithmetic
  > self-averaging. The worst-case fold error is high in BOTH dual coordinates (degree and weight),
  > which is exactly why neither low-* sector catches it.**

  Add to `THE_RESIDUE.md` §5 (excluded tool classes) and to `cluster... §8` as the resolution of the
  "`e₂`-dial worth pursuing" followup: **pursued; the folding-vulnerable fold line is high in both
  degree and weight, escaping both [THM] sectors, so the dial is not turnable and the fold `N̄` is
  self-averaging, full stop.**

---

## 5. Consequence for `fri_deployment_benchmark.md`

The `(c)`-column stays **conditional on self-averaging** for the deployment-relevant (fold) case —
unchanged in *status*, but the note's "highest-value FRI-native open task" (§8) is now **resolved
as not-easier**: the folding-vulnerable fold line is not a strictly-easier target than the general
high-degree/high-weight cluster count; it is the *same* self-averaging object, escaping both [THM]
sectors because its odd error is high in both dual coordinates. The honest line for a deployer is
therefore firmer than before: moving to `δ*` past Johnson rests on self-averaging, and there is no
FRI-specific shortcut around it. (I did not edit the benchmark note; per the orchestrator's
instruction the §8 resolution paragraph is left for reconciliation once this note is final.)

The one *positive* transferable item is the **fold-peel identity** (§2.1): a clean, exact reduction
of the fold proximity-gap object to a fixed child codeword plus a folded-error moving line — useful
if any future tool can bound the moving-line list of a high-degree, high-weight (`wt(e_o)/n > γ`)
generator. That is precisely the object `it_lens_for_fri_starks.md` §3.3 calls the incompressible
stratum; consistent with the counting-generic diagnosis.

## 6. Ledger

| claim | tag |
|---|---|
| deployed fold line = `{r_e + γ r_o}`, generator `r_o` = odd decimation of committed parent | **[THM]** (fold bijection, `FRI_TRANSFER.md` §3) |
| fold-peel identity `Fold_γ(c+e)=Fold_γ(c)+(e_e+γe_o)`; `Fold_γ(c)∈C_{i+1}`; `wt(folded)≤wt(e)` | **[THM, elementary]** + **[MEASURED exact]** C2 |
| `N̄`(fold) = moving-line list of child code around `e_o` | **[THM]** §2.1 |
| **low-degree sector fails:** `deg r_o = deg e_o ≈ n/2 ≫ t` for any non-antipodal error, at any weight (full-degree interpolant, weight-independent) | **[THM/MEASURED]** C1, `n=16..64` |
| low-degree `[THM]` bound is VACUOUS for the fold line (`deg r_o ≥ t`) | **[MEASURED]** C4 |
| **low-weight/near-codeword sector APPLIES** (`r_o=c_o+e_o`, `E=supp(e_o)`) **but is VACUOUS**: cost-0 radius `δ*+wt(e_o)/n ≈ 3δ* > 1−ρ` (DAS 1.01>0.5; ethSTARK 1.68>0.75) | **[THM + MEASURED]** §2.5, C3 |
| worst-case fold error `e_o` is high in BOTH coordinates (deg `≈n/2`, wt `≈2δ*n > γn`) ⟹ evades both [THM] sectors | **[THM/MEASURED]** C3 |
| degree-coordinate escape is only `e_o≡0` (antipodal) = scalar carve-out [THM] | **[MEASURED]** C5 |
| `e₂`-dial far branch = exponential packing past Johnson | **[THM]** `cluster... §2.2` |
| `e₂`-dial close/recursion branch = fold-tower list descent, loses `log n`/rung, needs `p≥n^{1/γ}` | **[THM/DERIV]** `fold_descent_contraction.md` §5 |
| net: folding-vulnerable fold line = arithmetic self-averaging; `e₂`-dial not turnable; no FRI-native shortcut | **[DERIV]** — obstruction, not discharge |

## 7. Caveats and followups

- **Consistency-cell scale.** The degree facts (C1–C3,C5) are structural and `n`-independent; C4's
  vacuity is exact; the self-averaging *contrast* is inherited from `cluster... §5`, not re-measured.
- **The peel identity is the one reusable positive.** It isolates the obstruction in `e_o`; a bound
  on the moving-line list of a high-degree/low-weight generator would close the fold sector, but that
  is self-averaging by every route tried here.
- **Not touched:** SOS/SDP degree-6, big-monodromy Layer-2, the Lean `LineKernel` (formally open for
  the fold line, consistent with this note). Root-level `fold_descent.md` untouched (parallel track).
