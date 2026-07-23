# The self-averaging gate after two adversarial tracks: no-transfer + a refuted growth law

*2026-07-23, consolidation agent. Charge: bank the honest net status of the self-averaging gate (C1)
after two independently-run, adversarially-verified tracks — (T2) does any rigorous spin-glass
self-averaging toolkit transfer to C1, and (T3) direct computation of the precisely-characterized
worst-case ("folding-vulnerable") family. Read at source and reconciled against:
`STATUS_convolution_residual_inequality.md`, `cluster_count_covered_cells_degree_stratified.md`,
`descent_e2_dial_attempt.md` (judge-reviewed), `deployment_reachability_amortization.md`,
`exponent_race.md`, `NAME_v2_assessment.md`. Independent re-run: `scratchpad/track3_audit3.py`
(exact brute force, confirms the Θ(p) raw count and the m≤n/2 carve-out failure). Every line tagged.
Retractions first-class. No existing note modified; no Lean touched; no commit.*

Notation: `C = RS[𝔽_p, μ_n, k]`; `a = t+1`; `G(z) = #{M⊆μ_n, |M|=m : (Σx,Σx²)=z}`; `Λ_max = max_z G(z)`;
`Λ₀ = G(0,0) = C(n/4, m/4)`; `N̄` = the Lean-bridge cluster count `#{c∈C : ∃γ, spor_γ(c) ≥ a}`. C1 =
"arithmetic self-averaging" = for a fixed adversarial disorder (one prime `p`, one generator `f₂`) the
worst-case `Λ_max` / `N̄` equals the annealed value up to a classified sparse bounded exceptional family.

---

## 0. VERDICT BOX — read first

> **NET: the gate did not move. C1 stays `[OPEN]`. No self-averaging proof was produced or faked, and
> the annealed `𝔼[N̄] ≤ A(a) ≪ 1` (B8, Lean) was never allowed to masquerade as a worst-case bound.**
> Two tracks: one is a clean **no-transfer** (survives, one grade correction), one is a **refuted growth
> law** (the headline number is a counting-convention artifact of the object it measured). Both leave C1
> exactly where `STATUS_convolution_residual_inequality.md` §0 and `cluster_count …§3` left it: the
> reduced max-over-`z` seed-count bound, the one factor `log n` (`exponent_race.md`).

> **TRACK 2 (spin-glass toolkit → C1): NO TRANSFER, and the no-transfer is a clean statement.**
> No rigorous self-averaging tool (Guerra–Toninelli interpolation, Pastur–Shcherbina / Efron–Stein /
> Azuma–McDiarmid concentration, Ghirlanda–Guerra, Aizenman–Lebowitz–Ruelle / Kotecký–Preiss cluster
> expansion) yields a worst-case or sparse-exceptional bound on `Λ_max`. The obstruction is **named and
> two-layered** `[DERIV]`:
> - **Layer 1 (no i.i.d. block).** The arithmetic disorder is a *single object* (one `p`, one `f₂`) with
>   no extensive family of independent components. The only extensive axis — the `n` error coordinates —
>   is (i) **not a product measure** under the mandatory fixed-weight `≈2δ*n` constraint
>   (sampling-without-replacement, negatively associated; syndrome/block-free globally coupled), and
>   (ii) carries a **`Θ(p)` bounded-differences constant** at the measured near-codeword blowup
>   (`cluster_count …§4`), so McDiarmid gives `Var(N̄) ≤ O(n·p²) ≫ 𝔼[N̄]²` — vacuous. GT additionally
>   needs a Gaussian/tunable-variance (Stein-pair + `√t`) path that a discrete modulus categorically
>   lacks. `[DERIV, tool-by-tool ledger]`
> - **Layer 2 (wrong observable).** `Λ_max = max_z G(z)` is an *extremal / order-parameter* functional,
>   not a *free-energy* functional. Concentration acts over disorder fluctuations and collapses `Λ_max`
>   around `𝔼[Λ_max] ≈ Λ₀` — which is fine but is *not the C1 gap*. The C1 gap is `max_z G` (≈6) vs
>   `mean_z G` (≈0.01) **for a single fixed disorder** (`E_z[G] = C(n,m)/p²`); concentration-of-measure
>   is categorically orthogonal to this profile question. Recovering `max_z` from a per-fibre mean costs
>   a union bound over `~p²` syndrome fibres = a factor `≥ log p` — *exactly* the one factor `log n`
>   `exponent_race.md` §2–3 proves is the entire residual. `[DERIV] + [HEURISTIC]` for the P(q)-analogy.
>
> **Is the no-transfer clean?** Yes, as a **survey of the two natural concentration routes**
> (concentrate-`Λ_max`-directly = O2; concentrate-per-fibre-then-max = O3), both blocked by
> corpus-measured facts. It is **not** a closed impossibility theorem over an open-ended tool family —
> so the grade is `[DERIV]` (obstruction ledger) + `[HEURISTIC]` (spin-glass diagnosis), **not** the
> `[THM]` the track originally tagged. **Scope:** this bars the *spin-glass/concentration* toolkit only;
> it does **not** bar the arithmetic/character-sum route (T1 frozen-strip + Pascal) the rest of the
> corpus actually uses to bound `max_z G` directly.

> **TRACK 3 (direct worst-case computation): the advertised growth law is REFUTED as evidence for C1.**
> The clean closed form `N̄(n,m) = n+2` (`m ≤ n/2`), `= n−m+1` (`m > n/2`), exact across five doublings
> `n ∈ {16..256}`, is **real but only for `probe_line`'s persistent/leader counting convention** — not
> for the cluster count the track's own reduction defines. Independent exhaustive brute force over all
> `RS[k]` codewords (verified here, `scratchpad/track3_audit3.py`) gives the defined object
> `N̄ = #{c : ∃γ, agree(c, f₁+γf₂) ≥ a} = p+1` for `m ≤ n/2` and `= p` for `m > n/2`: **`Θ(p)`, maximally
> `p`-dependent** (measured `73→74`, `521→522`). The clustering set is `{0} ∪ {γ−x : γ∈𝔽}`; the
> convention discards the `~p`-many `γ`-family and re-adds only the `n` "active" gammas. So the
> headline claims — "`N̄ = Θ(n)` harmless `O(n)` floor," "`p`-INVARIANT," "no super-poly uptick,"
> "strong evidence FOR C1" — describe a **sub-count**, not the object. `[MEASURED, exact]`

---

## 1. Retractions and grade corrections (first-class)

- **[RETRACTION — Track 3 headline].** "`N̄ = n+2 = Θ(n)`, harmless `O(n)` floor, `p`-INVARIANT, no
  super-poly uptick, strong evidence FOR C1 on the sole open family" is **withdrawn as a statement about
  the defined cluster count.** The defined object is `Θ(p)`. What survives is narrow and honest: (i) the
  closed form `n+2 / (n−m+1)` and the exact five-point ladder are correct *for `probe_line`'s
  persistent/leader convention*; (ii) the growth *fit* itself is not over-read (an exact integer identity
  across five doublings, not a noisy regression). `[MEASURED, exact — scope corrected]`

- **[GRADE CORRECTION — Track 2].** The `[THM] structural no-transfer dichotomy` is downgraded to
  `[DERIV]` (two-route obstruction ledger) + `[HEURISTIC]` (the `Λ_max ↔ P(q)` order-parameter analogy,
  which imports a Gaussian-SK literature fact — Pastur–Shcherbina, Aharony–Harris — into an arithmetic
  setting to decorate the deepest block). The import is ironic but **non-load-bearing**: a *negative*
  conclusion does not need `P(q)` to be rigorous. The load-bearing core (O2 vacuous McDiarmid, O3 the
  `log p` union bound = the certified residual) does **not** smuggle i.i.d., does **not** treat annealed
  as worst-case, and does **not** fake C1. `[DERIV]`

- **[RETRACTION — inherited, restated].** From `STATUS_convolution_residual_inequality.md`: the
  convolution inequality (i) as literally written is FALSE (activity over-count `C(n/4,·)` →
  `C(n/4−τ(S),·)`); and "`t` is load-bearing beyond the size-floor" is FALSE (artifact of the impossible
  floor `s/4`). These stand and are not disturbed by either track. `[THM, exact — negatives]`

- **[NO RETRACTION of the judge-reviewed descent negative].** `descent_e2_dial_attempt.md`
  (SOUND-WITH-CORRECTIONS after independent judge review) is untouched and un-contradicted by either
  track — see §3 for why Track 3's object is strictly weaker than the descent note's open object.

---

## 2. Track 2 in full — the tool-by-tool ledger `[DERIV]`

The rigorous self-averaging toolkit concentrates a **free-energy-family** observable (an intensive,
additive-Lipschitz log-partition functional of an **extensively-many-independent-component** disorder)
around its **disorder-mean**. C1 asks for an **extremal** functional (`max_z`) of a **single** arithmetic
disorder. The mismatch is exact:

| tool | what it needs | why it does not transfer to C1 |
|---|---|---|
| Guerra–Toninelli interpolation | Gaussian (exp-family) disorder, Stein pair, `√t` variance knob | discrete modulus has **no Stein pair, no variance path** — the interpolation does not exist even in principle |
| Pastur–Shcherbina / Efron–Stein / Azuma–McDiarmid | product measure over extensively many coords, per-coord sensitivity `c_i = o(1)` | fixed-weight `≈2δ*n` axis is **not a product measure** (negatively associated, globally coupled); `c_i = Θ(p)` at the measured near-codeword blowup ⟹ `Var ≤ O(n·p²) ≫ 𝔼²` **vacuous** (O2) |
| Ghirlanda–Guerra | tunable independent perturbation | structures `P(q)`, does not force it trivial — no worst-case bound |
| Aizenman–Lebowitz–Ruelle / Kotecký–Preiss | high-temperature / convergent-polymer phase | structured-seed polymer activities exceed the KP radius by **7–21 orders**, and are `p`-independent (phase-blind); the residual sits **below the AT line**, the RSB region where every self-averaging tool is known to fail (`STATUS_… §1`, KP angle, confirms this independently) |

**The three obstructions, ranked:**
- **O1 (no product measure / global coupling)** — Layer-1 disqualifier for Efron-Stein/GT.
- **O2 (`Θ(p)` bounded-differences constant)** — the near-codeword blowup (`cluster_count …§4`, MEASURED
  exact: a single-coordinate move sends `N̄` from `O(1)` to `|𝔽|`) makes the Lipschitz constant of `Λ_max`
  itself `Θ(p)`; McDiarmid is vacuous. The tool breaks *exactly on the inputs C1 is about*.
- **O3 (the max-of-mean vs mean gap — deepest)** — even granting perfect per-fibre concentration,
  recovering `max_z` costs a `~p²`-fibre union bound = `≥ log p`. This **is** the residual
  (`exponent_race.md`): the toolkit relabels the wall, it does not remove it.

**Numeric anchor (independent enumeration, `μ_16`).** `(Λ_max, Λ₀, max_{z≠0}G, 𝔼_z[G])`:
`(m=8,p=193): 6,6,5,0.346`; `(m=8,p=769): 6,6,2,0.0218`; `(m=8,p=1153): 6,6,2,0.00968`;
`(m=12,p=193): 4,4,2,0.0489`. `Λ_max` pinned at `Λ₀` (symmetry-driven fixed count), `𝔼_z[G] = C(n,m)/p²`
falls as B8 predicts — the `~600×` and widening `max/mean` gap is exactly the observable concentration
cannot see. `[MEASURED, exact]` **Caveat:** "pinned/invariant as `p` grows" rests on `n=16` and three
primes; it is structural (`Λ₀` is a symmetry count, not an asymptotic poly-vs-superpoly claim), so it
does not over-reach — but do not read it as an asymptotic separation.

---

## 3. Track 3 in full — the growth law, and why it is not evidence for C1

**What is real `[MEASURED, exact]`:**
- The closed form `N̄_conv(n,m) = n+2` for `m ≤ n/2`, `= n−m+1` for `m > n/2`, under `probe_line`'s
  persistent/leader convention; exact at `n = 16,32,64,128,256` (values `18,34,66,130,258`), ratios
  `→ 2.00`, linear `R² = 1.000000`. `k`-independent in the stable window `w = m−k ≥ 3`; genuine
  algebraic in-phase (threshold `≈ 1 + log₂n` bits, below the used `log₂p`).
- A `[DERIV]` mechanism at `k=2`: all clusters are near-codewords; the count tracks the off-`D` agreement
  budget `n−m` capped at `n`, which is why the law is exactly linear.

**What breaks it as C1 evidence `[MEASURED, exact — verified here]`:**
The track's own reduction defines `N̄ = #{c : ∃γ, agree(c, f₁+γf₂) ≥ a}`. Exhaustive brute force over
**all** `RS[k]` codewords (this session, `scratchpad/track3_audit3.py`, `n=8`) gives that object:

```
  n=8 m=3 p=73:  gen dist(f₂,code)=3;  TRUE N̄ = 74 = p+1;  leader-translated N̄ = 74   [m ≤ n/2]
  n=8 m=4 p=73:  gen dist(f₂,code)=4;  TRUE N̄ = 74 = p+1;  leader-translated N̄ = 74   [m ≤ n/2]
  n=8 m=5 p=73:  gen dist(f₂,code)=3;  TRUE N̄ = 73 = p;    leader-translated N̄ = 1    [m > n/2]
```

So the defined object is `Θ(p)`, maximally `p`-dependent (the disorder here **is** the prime), and the
`n+2` value discards the `~p`-member family `{γ−x : γ∈𝔽}`, re-adding only the `n` active gammas. The
"`p`-invariant, no blowup" reading is an **accounting artifact of the convention**, not a property of
the object. `[MEASURED, exact]`

**The rescue ("entire cluster set = discharged near-codeword carve-out, count 0") is empirically false
at the reported peak.** The half-weight indicator `f₂ = 1_D` has degree `n−1` and distance `~n/2` to the
code, so the *generator*-near-codeword carve-out does not apply; the applicable *leader-translation*
carve-out repairs the family only for `m > n/2` (measured `73→1`) and **fails at `m ≤ n/2`** (measured
`74→74`), i.e. it fails precisely at the `m = n/2` peak the track plants its worst case. `[MEASURED, exact]`

---

## 4. Reconciliation with what is already known (do not contradict; flag where needed)

**(a) `deployment_reachability_amortization.md` and `cluster_count …§4–5` report "`N̄ = 18 = O(n)`,
MCA error at the harmless `n/|𝔽|` floor" for the 680 adversarial template. Track 3's brute force says the
raw object is `Θ(p)`. `[FLAG — reconcile at source, does not move the gate].**
These are the **same numbers in two conventions.** The clustering set `{0} ∪ {γ−x : γ∈𝔽}` is a single
**code-line** (`c = γ·1 − x`, generator = the constant codeword `1`): `c=0` agrees off `D` for *all* `γ`
(a **persistent** object, counted in `L̄`, not `N̄`), and the `{γ−x}` family is `{c₀+γv}` with `v=1` a
codeword — the exact **near-codeword blowup** family of `cluster_count …§4` point 1, whose `|𝔽|` count
the corpus says is discharged by `mcaBadFrac_translate` / `mcaBadFrac_le_of_scalar`. Two readings:
- **Corpus reading (defensible):** the Lean bridge's `N̄` is the *sporadic-class* count after the
  persistent/`⌊n/(t+1)⌋` split, which groups the code-line into `O(n)` sporadic-challenge classes plus
  one persistent line — legitimately `O(n)`. `probe_line`'s convention mirrors this split.
- **Track 3 reading (also correct):** the *raw codeword* count of the defined predicate is `Θ(p)`, and
  presenting `n+2` as "the object" without stating the convention is misleading.
- **The open reconciliation question `[FLAG]`:** does `mcaErrorLE_of_lineKernel_main` take, as its `N̄`
  input, the raw codeword count or the post-split sporadic count — and is the `{γ−x}` code-line formally
  a *persistent* (`L̄`, discharged) contribution or a *sporadic* one? The Track-3 audit shows one
  specific leader-translation (interpolating `c₀,v` on `D[:k]`) does **not** collapse it at `m ≤ n/2`,
  which is prima-facie tension with `cluster_count …§4`'s "the family evaporates." This must be settled
  against `Proxigap/LineDecoding.lean` (`mcaBadFrac_translate` / `heavy_fiber_false`), not asserted from
  either agent note. **Crucially, either way the gate does not move** — see (b).

**(b) The reconciliation does not reopen or resolve C1, because adv680 is not the open object.**
`[DERIV, aligns with the judge-reviewed descent note].** The 680 half-weight indicator (`deg = n−1`,
distance `~n/2`, a `{c₀+γv}` near-codeword configuration) is on the **carve-out side** of the ledger —
it is a near-codeword blowup, the very thing the Lean carve-outs are built to discharge, *not* the C1
residual. The **actual open object** (`descent_e2_dial_attempt.md`, judge-reviewed; `cluster_count …§3`)
is the folding-vulnerable fold generator `e_o`, engineered to be **high in BOTH dual coordinates** —
`deg e_o ≈ n/2` AND `wt(e_o)/n ≈ 2δ*` — *precisely so that the near-codeword carve-out is VACUOUS* (its
cost-0 radius `δ*+wt(e_o)/n ≈ 3δ* > 1−ρ`, no such word exists). Track 3 measured the *degenerate*
neighbor (an indicator whose blowup IS a carve-out), not the open family. So Track 3 neither confirms nor
refutes C1 on the open family; it refutes only its own "evidence FOR C1" framing. This is consistent
with — not contradictory to — the descent negative.

**(c) The running high-degree-sector workflow (narrow Lemma-A2 second moment + broad counterexample
hunt).** `[aligns].** `experiments/a2_second_moment.py` attacks the *second moment* of the correct
object (`N̄ ≤ |Λ(D,≥a,f₁)|`, `D = C+⟨f₂⟩`), asking whether the heavy tail over small-`e₂` `f₂` is
Poisson-thin and whether large `N̄` is confined to large `e₂`. That is the live, correctly-posed route.
Track 2 explains *why* a concentration/second-moment argument, if it succeeds, can only bound fluctuation
around the *mean* and must still pay the `log p` union bound to reach `max_z` — i.e. the A2 second moment
is necessary spadework but, per O3, cannot by itself remove the residual factor. Track 3 is a **distinct**
computation (a fixed-`f₂` exact enumeration, not a second-moment sweep), so it does not duplicate the
workflow; its lesson is the counting-convention discipline, now banked.

**(d) `deployment_reachability_amortization.md` (protocol level).** `[aligns].** That note already
establishes, judge-consistent, that (Q1) FRI's multi-round union does not rescue an un-provable round and
(Q2) the conditionality is a proof-gap with no known attack. Neither track changes this: Track 2 says the
spin-glass toolkit will not supply the missing per-round bound; Track 3 supplies no worst-case bound on
the open family. The gate remains sole and unmoved at both per-round and protocol levels.

**(e) `exponent_race.md`.** `[aligns, sharpened].** Both tracks terminate at its wall. Track 2 derives
the wall from the concentration side (the `≥ log p` union bound over `~p²` fibres = the one factor
`log n`); `exponent_race.md` §2–3 derives it from the height side (per-pair caps at `(1/γ)log n`,
joint counting barred by moment impossibilities). Two independent routes, same residual — mild
corroboration that `log n` is genuinely the whole gap.

---

## 5. The single sharpest statement of what would close self-averaging

> **[OPEN = C1].** The gate is one collective (stratum-level) statement: for `n = 2^v`, `4|m`,
> `m ≤ n/2`, and `p` in-phase, prove for every `z ≠ 0`
> ```
>     Σ_{j≥1} N_{4j}(z) · C(n/4 − j − 1, m/4 − j)  ≤  Λ₀ = C(n/4, m/4),
>     N_{4j}(z) = #{block-free S ⊆ μ_n : |S|=4j, (Σx, Σx²) = z}   ("the residue recursed"),
> ```
> equivalently (log-concavity, `m ≤ n/2`) the total constrained seed count
> `Σ_{j≥1} N_{4j}(z) ≤ (n/4 − m/4 + 1)/(m/4)`. This is a **max-over-`z`** bound on a lower-order fibre
> count; combinatorics controls only the mean-over-`z` (`≈ C(n,m)/p² ≪ Λ₀`, trivially), and the
> mean→max gap **is** the one factor `log n`.

**Which tool / computation / ingredient — ranked, informed by both tracks:**
1. **Not concentration-of-measure.** Track 2 forecloses it: it collapses the mean (which B8 already
   owns) and pays `log p` to reach the max. Any second-moment/Efron-Stein attempt (including the running
   A2 workflow) is spadework that still needs a *collective* closing step. `[DERIV]`
2. **The named collective candidates remain the only live routes:** the degree-6 character-SDP
   (positivity — the last unexcluded mechanism, `NAME_v2_assessment.md` §3) and big-monodromy Layer-2.
   Both are "collective, union-bound-shaped over the whole stratum," exactly the shape
   `exponent_race.md` §3 says is required. `[OPEN]`
3. **The decisive computation** (falsification/strengthening, not proof): a *correctly-defined* cluster
   count (post persistent/sporadic split, the `N̄` the Lean bridge actually consumes — **not** the raw
   codeword count, and **not** `probe_line`'s convention taken uncritically) for a **genuinely high-in-
   both-coordinates** generator (`deg ≈ n/2`, `wt ≈ 2δ*n`, the descent-note `e_o`, NOT the adv680
   indicator), at a **native large field** (`~2^128`, `n = 2^12–2^16`), watching for super-poly. `n ≤ 256`
   at `p ≈ n²` **cannot** separate poly from super-poly and — per `STATUS_… §4` — is not even algebraic
   in-phase at prize scale. `[OPEN, scale caveat binding]`

**Does the evidence lean toward C1 TRUE, or leave genuine doubt?**

> **Mild lean toward TRUE, with genuine and honestly-stated doubt — and one track's "evidence for" now
> withdrawn.** For C1: (i) B8 gives annealed death `[THM, Lean]`; (ii) the fixed-word half is a THEOREM
> at the prize box (T1 frozen-strip + Pascal, `log₂p ≈ 200` above threshold); (iii) `Λ_max = Λ₀` holds
> exactly in every in-phase gas-dead cell tested; (iv) adversarial parameter mining found no attack;
> (v) no attack survives at the protocol level. **Against over-confidence:** Track 3's `n+2` ladder must
> be **removed** from the "for" column — it measured the wrong (convention) object on a degenerate
> (carve-out) generator, so it is not independent evidence for C1 on the open family. The remaining "for"
> evidence is all either annealed (the mean), fixed-word (a different, already-proved half), or
> small-`n`/out-of-phase. The **open family itself — high in both degree and weight — has no direct
> worst-case measurement at separating scale**, and Track 2 proves the whole spin-glass toolkit cannot
> supply one. So: no counterexample, clean structure, plausible truth — but the affirmative evidence is
> thinner than the corpus's headline count suggested, and the doubt is real and located precisely at the
> `max_z` step over `~p²` fibres.

---

## 6. Ledger

| # | claim | tag |
|---|---|---|
| 1 | Track 2: no rigorous spin-glass self-averaging tool transfers to a worst-case/sparse bound on `Λ_max` | **[DERIV]** (two-route obstruction ledger; downgraded from `[THM]`) |
| 2 | Layer 1 — arithmetic disorder is a single object; fixed-weight axis not a product measure; `c_i = Θ(p)` ⟹ McDiarmid vacuous; GT lacks a Stein/variance path | **[DERIV]** + **[MEASURED, exact]** (O2 blowup) |
| 3 | Layer 2 — `Λ_max` is extremal (`P(q)`-type), not free-energy; concentration collapses the mean (B8), recovering `max_z` costs `≥ log p` union = the residual | **[DERIV]** (O3) + **[HEURISTIC]** (P(q) analogy) |
| 4 | mean-vs-max numeric gap `Λ_max ≈ 6` vs `𝔼_z[G] = C(n,m)/p² → 0`; `~600×` and widening | **[MEASURED, exact]** (`μ_16`, scale caveat) |
| 5 | Track 3: `N̄_conv(n,m) = n+2 (m≤n/2), n−m+1 (m>n/2)`, exact 5-point ladder — **for `probe_line`'s convention only** | **[MEASURED, exact — scope corrected]** |
| 6 | Track 3 headline "`N̄=Θ(n)` harmless floor, `p`-invariant, evidence FOR C1" | **[RETRACTION]** (defined object is `Θ(p)`) |
| 7 | Defined cluster count of adv680 = `p+1 (m≤n/2)`, `p (m>n/2)`; `Θ(p)`, `p`-dependent (`73→74`, `521→522`); verified here | **[MEASURED, exact]** `scratchpad/track3_audit3.py` |
| 8 | Leader-translation carve-out repairs adv680 only for `m>n/2` (`73→1`), fails at `m≤n/2` (`74→74`) | **[MEASURED, exact]** — **[FLAG]** vs `cluster_count …§4` "family evaporates" |
| 9 | adv680 (indicator, deg `n−1`, half weight) is a near-codeword *carve-out* configuration, NOT the descent-note open object (high in BOTH deg and weight, carve-out vacuous) | **[DERIV]** — reconciles 6–8 with judge-reviewed descent negative |
| 10 | Both tracks terminate at the one factor `log n` (Track 2 via `log p` union bound; = `exponent_race` §2–3 height wall) | **[DERIV]** |
| 11 | C1 itself; the reduced max-over-`z` seed-count bound | **[OPEN / CONJECTURE]** unchanged |
| 12 | B8 annealed `𝔼[N̄] ≤ A(a) ≪ 1`; fixed-word `Λ_max=Λ₀` at prize box (T1+Pascal) | **[THM, Lean / THM]** unchanged, not disturbed |

**Net.** The gate is exactly where the corpus left it, with the honesty ledger improved: a clean
`[DERIV]` no-transfer for the entire spin-glass/concentration toolkit (it relabels the `log p` wall, it
cannot remove it), and one retracted growth-law-as-evidence (it measured a convention sub-count on a
carve-out generator). C1 stays `[OPEN]`; the one live shape is a collective `max_z` argument
(SDP-positivity or big-monodromy) worth a factor `log n`, tested by a correctly-defined `N̄` on a
genuinely-two-coordinate generator at separating scale.
