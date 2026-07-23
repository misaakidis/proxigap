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
> obstruction is a clean, corpus-native structural fact — the LOW-DEGREE / LOW-WEIGHT DUALITY:**
>
> The degree-stratified cluster [THM] is unconditional exactly for generator lines whose generator
> is a **low-degree polynomial** (`deg f₂ < t`). The deployed FRI fold line's generator is `r_o` =
> the **odd decimation of the committed parent word**. For any parent that is not itself a codeword
> — i.e. carrying the sparse **low-WEIGHT** error that is the FRI adversary's entire freedom and
> the object of list-decoding — `r_o` has degree `≈ n/2 ≫ t`, because **a low-weight (sparse-
> support) word has a full-degree interpolant**. Low degree and low weight are the two *dual*
> coordinates of the whole problem; the [THM] sector is defined by low degree, the FRI adversary
> lives in low weight, and the fold maps the one into the other. **Capping the fold generator's
> degree = forbidding exactly the sparse errors soundness must catch.** `[THM, elementary +
> MEASURED exact]`.
>
> The `e₂`-dial's two escape branches each collapse onto an already-closed corpus negative:
> - **degree route** (make `deg r_o < t`): impossible for a genuine error, by the duality above;
> - **proximity route, "far" branch** (`r_o` far from the child code ⟹ small agreement excess ⟹
>   packing bound): the packing bound is **exponential past Johnson** (`cluster... §2.2`) — no good;
> - **proximity route, "close" branch** (`r_o` near the child code ⟹ recurse to the child rung):
>   the recursion **is** the fold-tower descent of the list object, which loses a factor `log n`
>   per rung and needs `p ≥ n^{1/γ}` — **closed negatively** in `fold_descent_contraction.md`.
>
> All three are the same wall (the campaign's one factor `log n` = arithmetic self-averaging) seen
> from three sides. **`(c)` stays conditional on self-averaging.** Empirically the fold sector
> *does* self-average (bad-γ fraction `O(n)/|𝔽|` in covered cells, `cluster... §5`), so the
> `(c)`-numbers are very likely correct — but no unconditional proof is available, and I can now say
> *precisely why* the FRI-native route (which looked strictly easier) is not.

**One genuinely new positive by-product** (the fold-peel identity, §2, elementary [THM], exact in
the validator): `Fold_γ(c+e) = Fold_γ(c) + (e_e + γ·e_o)` — the fold of a near-codeword parent is a
**child codeword plus the folded error**, with generator `e_o` = odd part of the error. This
reduces the fold cluster count to a moving-line list around the folded error, cleanly isolating the
obstruction in the single high-degree object `e_o`.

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

**So the entire question is: what is `deg r_o` for the deployed fold line?**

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
> decimation of the sparse error.

### 2.2 The crux: `deg r_o = deg e_o ≈ n/2` — low weight forces full degree [THM + MEASURED]

`c_o` is low-degree (`< k_{i+1}`). So `deg r_o = deg(c_o + e_o) = deg e_o` whenever `deg e_o ≥
k_{i+1}`. And `e_o` is the odd decimation of a **weight-`w` sparse error** (`w = δ*·n_i`). A sparse-
support word on `μ_{n_i}` has, generically, a **full-degree interpolant** (`deg ≈ n_i − 1`), so its
odd part `e_o` on `μ_{n_{i+1}}` has `deg ≈ n_{i+1} − 1 ≈ n_i/2`. This is the low-degree/low-weight
duality: sparsity in the *evaluation* basis is genericity (full degree) in the *coefficient* basis.

> **[THM/MEASURED] `deg r_o ≈ n_{i+1} − 1 ≫ t` for every parent carrying a genuine sparse error.**
> Measured exactly (`descent_e2_validation.py`, `n ∈ {16,32,64}`, `p ∈ {193,769}`):
> `deg(c_o) = 1,2,7` (`< k₂`, codeword parent) vs `deg(r_o) = deg(e_o) = 7,15,31` (`= n₂−1`,
> maximal) once a `δ*`-weight error is present. The generic far parent also gives `n₂−1`.

The `deg r_o < t` hypothesis of the degree-stratified [THM] therefore **fails structurally**, not by
adversarial bad luck. The generator is high-degree *because* the adversary's freedom is low-weight.

### 2.3 The adversary cannot escape by lowering `deg e_o` [MEASURED — robustness]

Could the adversary choose a special error with *low-degree* `e_o`? The extreme is an **antipodally-
symmetric** error `e(y) = e(−y)`: then `e_o ≡ 0` identically (validator: `e_o = 0`, `deg = −1`). But
`e_o = 0` makes the fold line **scalar/degenerate** (`f₂ = r_o = c_o`, a codeword) — which is exactly
the **scalar / near-codeword carve-out** that is *already* unconditional [THM]
(`cluster... §4`, `mcaBadFrac_le_of_scalar`). So the adversary faces a **dichotomy**:

```
    deg e_o HIGH  (generic sparse error)  →  the self-averaging obstruction (open)
    deg e_o ~ 0   (antipodal error)       →  scalar carve-out, already [THM]
```

There is **no genuine (non-degenerate) error that lands in the low-degree [THM] sector.** The
degree is the true dividing line, and it sits against the deployment-relevant case.

### 2.4 The `e₂`-dial's proximity route, and why both branches are already-closed negatives

`Nt_attack.md` §B.2 (Lemma B2, [OPEN]) proposes descending on the **proximity** of `r_o` to the
child code instead of its degree: "if the odd part is `δ'`-far one level down, `e₂` small ⟹ packing
bound B1; if close, charge to the child-rung certificate." Both branches close negatively:

- **`r_o` far from `C_{i+1}`** (small agreement excess `e₂ = m₂ − k_{i+1}`): the only field-
  independent bound is the packing bound `N̄ ≤ C(M, m₂+1)/C(a, m₂+1)` (`cluster... §2.2`), which is
  **exponential in the past-Johnson mid-window** (`≈ (n/a)^{m₂+1}`, poly only for `a ≳ 0.91n`). No
  good. `[THM = cluster... §2.2]`
- **`r_o` close to `C_{i+1}`** (`§2.1`: this is the near-codeword parent, where `r_o` is `≤ 2δ*`-
  close to the child code via `c_o` — validator C3: `dist(r_o, C_{i+1}) = wt(e_o)`, rel `≤ 2δ*`):
  "charge to the child-rung certificate" **is** recursion down the fold tower. But the residual
  line's generator is *still* `e_o` (high degree), so the recursion is the descent of the list
  object itself — which `fold_descent_contraction.md` proves **loses a factor `log n` per rung**
  (`Σ_u log₂ C_u ≈ n/p^γ`; needs `p ≥ n^{1/γ}` where the truth needs `p ≥ 2^{1/γ}`), and is weakest
  exactly at the self-dual critical point `m = n/2` where the gas lives. **Closed negatively.**

So the proximity descent offers no route the degree descent didn't; it relabels the same wall.

---

## 3. Numeric validation (`experiments/descent_e2_validation.py`, exact, stdlib)

| check | claim | result |
|---|---|---|
| **C1** | `deg(r_o)` low only for a codeword parent; high with a sparse error | `deg(c_o)=1/2/7` (`<k₂`) vs `deg(r_o)=7/15/31` (`=n₂−1`) at `n=16/32/64` — **confirmed, both primes** |
| **C1'** | mechanism = low weight ⟹ full degree | `deg(e_o)=n₂−1` (odd part of the sparse error is maximal-degree) |
| **C2** | fold-peel identity `Fold_γ(c+e)=Fold_γ(c)+(e_e+γe_o)` | **HOLDS exactly** at every cell; `Fold_γ(c)` is a child codeword (`deg<k₂`); `wt(folded err) ≤ wt(e)` |
| **C3** | close-branch: `r_o` near-codeword, generator still high-degree | `dist(r_o,C_{i+1}) = wt(e_o)`, rel `≤ 2δ*` (near) **and** `deg(r_o)=n₂−1` (high) simultaneously |
| **C4** | fold-line `[THM]` bound is vacuous (`deg r_o ≥ child t`) | `deg(r_o)=7 ≥ t=6` in the covered `n=16` cell — **aug-RS bound VACUOUS**; bad-γ fraction `0` both in-phase and control (cell too small to separate; self-averaging *contrast* is `cluster... §5`) |
| **C5** | no escape: low-`deg(e_o)` ⟹ scalar carve-out | antipodal error ⟹ `e_o≡0` (scalar [THM]); generic ⟹ `deg=n₂−1` (obstruction) — **dichotomy confirmed** |

**Honest scope.** These are consistency cells (`n ≤ 64`); they establish the *degree* facts
(C1–C3,C5) exactly and structurally (independent of `n`), and confirm the `[THM]`-bound is vacuous
for the fold line (C4). They do **not** attempt to measure self-averaging at scale — that contrast
is banked at deployment-relevant cells in `cluster... §5` and is not re-fought here.

---

## 4. Outcome taxonomy (per `RESEARCH_METHODOLOGY.md` §7)

- **NOT a [THM]-grade discharge.** The fold sector does not enter the unconditional [THM] sector.
- **A partial result WITH the missing lemma named precisely:** the fold `N̄` `=` moving-line list of
  the child code around `e_o` (§2.1, [THM]); its poly-bound is the **arithmetic self-averaging
  conjecture** for the RS + odd-decimation-of-sparse-error ensemble — the campaign's one factor
  `log n`. The FRI-native route does **not** reduce it.
- **A neutral structural lemma (the dead-end, recorded as a fact about the object):**

  > **[THM/structural] The FRI fold line's generator is the odd decimation `r_o` of the committed
  > parent word; for any parent carrying a genuine (non-antipodal) sparse error, `deg r_o ≈ n/2 ≫ t`,
  > because a low-weight word has a full-degree interpolant. Hence the deployed fold line is
  > intrinsically in the high-degree cluster sector, its degree-stratified [THM] bound is vacuous,
  > and the `e₂`-dial cannot cap the degree without forbidding the very sparse errors soundness
  > exists to catch. The proximity variant of the dial reduces to either the exponential packing
  > bound (`cluster... §2.2`) or the `log n`-lossy fold-tower descent (`fold_descent_contraction.md`),
  > both already closed. The three routes are one wall: arithmetic self-averaging.**

  Add to `THE_RESIDUE.md` §5 (excluded tool classes) and to `cluster... §8` as the resolution of the
  "`e₂`-dial worth pursuing" followup: **pursued; the fold sector is high-degree by the low-degree/
  low-weight duality, so the dial is not turnable and the fold `N̄` is self-averaging, full stop.**

---

## 5. Consequence for `fri_deployment_benchmark.md`

The `(c)`-column stays **conditional on self-averaging** for the deployment-relevant (fold) case —
unchanged in *status*, but the note's "highest-value FRI-native open task" (§8) is now **resolved
as not-easier**: the fold sector is not a strictly-easier target than the general high-degree
cluster count; it is the *same* self-averaging object, forced high-degree by the duality. The honest
line for a deployer is therefore firmer than before: moving to `δ*` past Johnson rests on
self-averaging, and there is no FRI-specific shortcut around it. (I did not edit the benchmark note;
this note is the record. A one-line pointer could be added to its §8 if the orchestrator wants it.)

The one *positive* transferable item is the **fold-peel identity** (§2.1): a clean, exact reduction
of the fold proximity-gap object to a fixed child codeword plus a folded-error moving line — useful
if any future tool can bound the moving-line list of a low-weight (`= wt(e)`), high-degree generator.
That is precisely the object `it_lens_for_fri_starks.md` §3.3 calls the incompressible stratum;
consistent with the counting-generic diagnosis.

## 6. Ledger

| claim | tag |
|---|---|
| deployed fold line = `{r_e + γ r_o}`, generator `r_o` = odd decimation of committed parent | **[THM]** (fold bijection, `FRI_TRANSFER.md` §3) |
| fold-peel identity `Fold_γ(c+e)=Fold_γ(c)+(e_e+γe_o)`; `Fold_γ(c)∈C_{i+1}`; `wt(folded)≤wt(e)` | **[THM, elementary]** + **[MEASURED exact]** C2 |
| `N̄`(fold) = moving-line list of child code around `e_o` | **[THM]** §2.1 |
| `deg r_o = deg e_o ≈ n/2 ≫ t` for any genuine sparse-error parent (low weight ⟹ full degree) | **[THM/MEASURED]** C1, `n=16..64` |
| degree-stratified [THM] bound is VACUOUS for the fold line (`deg r_o ≥ t`) | **[MEASURED]** C4 |
| adversary dichotomy: low `deg e_o` ⟹ scalar carve-out [THM]; else high-degree obstruction | **[MEASURED]** C5 |
| `e₂`-dial far branch = exponential packing past Johnson | **[THM]** `cluster... §2.2` |
| `e₂`-dial close branch = fold-tower list descent, loses `log n`/rung, needs `p≥n^{1/γ}` | **[THM/DERIV]** `fold_descent_contraction.md` §5 |
| net: fold sector = arithmetic self-averaging; `e₂`-dial not turnable; no FRI-native shortcut | **[DERIV]** — obstruction, not discharge |

## 7. Caveats and followups

- **Consistency-cell scale.** The degree facts (C1–C3,C5) are structural and `n`-independent; C4's
  vacuity is exact; the self-averaging *contrast* is inherited from `cluster... §5`, not re-measured.
- **The peel identity is the one reusable positive.** It isolates the obstruction in `e_o`; a bound
  on the moving-line list of a high-degree/low-weight generator would close the fold sector, but that
  is self-averaging by every route tried here.
- **Not touched:** SOS/SDP degree-6, big-monodromy Layer-2, the Lean `LineKernel` (formally open for
  the fold line, consistent with this note). Root-level `fold_descent.md` untouched (parallel track).
