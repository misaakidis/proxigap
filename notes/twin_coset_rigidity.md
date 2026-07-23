# Twin-coset block-free rigidity: STRONGLY EVIDENCED (THM fold-descent recursion + exhaustive in-strip numerics) — but the per-rung injective base case is OPEN, and my coupling-elimination route to it is REFUTED

*2026-07-23, circle transport-audit agent (owns `xline_rs_transport_audit.md`, `circle_covered_strip_transfer.md`).
Charge: close the one honest residual of the transport audit — the twin-coset **block-free rigidity**
(`Λ_max(twin) ≤ Λ₀`, i.e. the block-free / "gas" stratum is `E_w`-injective in the strip), which was
MEASURED at four points but not re-derived on the two-arc domain. The subgroup version is the
norm-rigidity theorem (`audit_norm_per_rung_PROMOTED.md`: each decimation step `μ_n→μ_{n/2}` contributes
a full factor `log p` via the char-0 norm/height argument). This note re-runs it on the twin coset.
New artifact: `experiments/xline_rs_transport_check.py` Experiment E (+ the fold-descent check). No
existing file edited; no commit.*

*Tag key per `RESEARCH_METHODOLOGY.md` §3: **[THM-grade]** = proved here; **[THM corpus]** = re-used;
**[MEASURED]**; **[DERIV]** (assembled here); **[DERIV-sketch]** = route identified, bookkeeping not
finished; **[REFUTED]** = retracted; **[OPEN]**. Pun guard §5 applied.*

---

## CORRECTION 2026-07-23 (post independent-judge review; `judge_twin_coset_rigidity.md`)

*Recorded per `RESEARCH_METHODOLOGY.md` §6 — a first-class retraction, not a soft edit. The judge
reproduced and STRENGTHENED legs 1–2 (fold descent to 200 δ × 4 primes with a negative control;
in-strip injectivity broadened to `w=4,5`, `m=4,6`, no `p=127` exception) — those stand. But leg 3 (my
coupling-elimination proof route) is BROKEN, and the "proved-grade" label was one notch too strong.*

- **[MAJOR — verdict downgrade] "PROVED-GRADE" → STRONGLY-EVIDENCED-WITH-A-NAMED-GAP.** The honest status:
  `Λ_max(twin) ≤ Λ₀` in-strip rests on [THM-grade] fold-descent **recursion** + exhaustive `N=16`
  in-strip numerics (no `p=127` exception) — but the fold descent supplies only the *tower recursion*,
  and the **per-rung INJECTIVE BASE CASE on the two-arc domain is OPEN**. It is **not** "proved-grade
  modulo bookkeeping": the missing step is a genuine proof step, not clerical. "same `γ*`" is carried by
  the **numerics only**, not by any argument. Label struck throughout.
- **[MAJOR — §4 RETRACTION] The coupling-elimination proof route is REFUTED.** The *algebra* is exact
  (`b` cancels; `|P(ω^j)|² = |Q(ω^j)|²` at every window `j`, 100% of tested collisions — that observation
  stands). But its **use as a route to injectivity fails**, two ways: **(a) lossy** — cancelling `b`
  discards the phase, so `|P|²=|Q|²` is NECESSARY not SUFFICIENT (the surviving object `R_P, R_Q` are
  autocorrelations, and equal autocorrelation is the phase-retrieval ambiguity — it does not pin the
  sequences); **(b) residual (i) is FALSE** — I claimed the remaining gap was "`R_P − R_Q ≠ 0` for
  block-free δ"; direct computation **refutes** it: block-free collisions with `R_P ≡ R_Q` are common
  (**48/48** at `p=127, w=2`, reproduced here; a large-to-total fraction at every cell). For those the
  x-line object the sketch feeds to the norm argument is the **zero polynomial** — the norm engine is
  **structurally blind** to exactly the stratum injectivity must rule out. So the route as written cannot
  reach [THM]; no "height bookkeeping" repairs a false premise. [REFUTED]
- **[silver lining, kept] The refutation is entirely SUB-γ*.** All the `R_P ≡ R_Q` block-free collisions
  are below the strip (in-strip there are zero block-free collisions, leg 2). So this breaks the **proof
  route**, NOT the in-strip result. The result is **downgraded, not retracted** — the in-strip
  injectivity measurement (now broadened) stands as strong evidence; only the claim that a proof is
  essentially in hand is withdrawn. A corollary: the true reason block-free collisions vanish in-strip is
  **not** the mechanism the sketch identified.
- **[MEDIUM] "same γ*" is unsupported by the sketch.** Even for the `R_P ≢ R_Q` collisions, `R_P − R_Q`
  is an autocorrelation difference with integer height `~g` (central coeff `Σ dP_i²`), **not** `≤ 1` like
  the subgroup norm object (`δ ∈ {−1,0,1}`); a larger archimedean height gives a **larger** `γ*`, not the
  same one. The note's clause "the sketch is why [the constant is unchanged]" was **backwards** — the
  numerics are the only evidence for "same `γ*`," and the sketch, if anything, points to a *changed*
  constant. Corrected in §4 and the ledger.

---

## 0. VERDICT (read this first)

> **STRONGLY EVIDENCED, with a named open gap. NOT proved-grade.** In the covered strip (`γ = w/N > γ*`)
> the genuine two-arc twin coset is block-free `E_w`-injective — `Λ_max = Λ₀`, **zero** surviving
> block-free collisions — at **every** tested prime and every tested `(m,w)` in-strip, including the
> pure-2-power `p=127` (the M31-type case). This rests on **two solid legs** — [THM-grade] fold-descent
> **recursion** + exhaustive `N=16` in-strip numerics — but the **third leg is open**: the per-rung
> **injective base case** on the two-arc domain is not proved (the subgroup norm/height argument does not
> transfer verbatim — the arc-coupling obstructs the Galois-stable resultant), and my proposed route to
> it via coupling-elimination is **REFUTED** (§4, CORRECTION above). So `Λ_max(twin) ≤ Λ₀` in-strip is
> **strongly evidenced, not proved**; "same `γ*`" is carried by the **numerics only**. The upgrade over
> the prior "measured at 4 points" is real (fold-descent recursion proven; in-strip injectivity
> comprehensive across `(m,w)` and primes) — it was just overstated by one notch.

**Three load-bearing findings.**

1. **The fold/RG descent runs cleanly on the twin coset [THM-grade + MEASURED].** The squaring fold
   `x↦x²` maps `aμ_g ∪ a⁻¹μ_g → a²μ_{g/2} ∪ a⁻²μ_{g/2}` — the two-arc form **persists** and the arcs
   **do not mix** (a-arc folds within a-arcs). The collision descends exactly: `S_{2j'}(δ)` on `D` `=`
   `S_{j'}(δ')` on `D'`, with `δ'=(P̃, Q̃)` the coefficient-folded arc polynomials — verified exactly
   (`j'=1,2,3`, `p=127`). So the G4 norm-tower descent (the engine of the subgroup proof) transfers.

2. **In the strip, twin = subgroup, zero block-free collisions [MEASURED, comprehensive].** Sweeping
   circle primes at `N=16`: for `w=3` (`γ=0.1875 > γ*_62 ≈ 0.14–0.18`, genuinely **in-strip**), the
   count of block-free colliding pairs is **0 on both** subgroup and twin at every prime `127…463`,
   `Λ_max = Λ₀ = 6`. Broadened (judge-verified) to `w=4,5` and `m=4,6` in-strip — **no exception
   anywhere**, incl. `p=127`. The twin coset is as rigid as the subgroup here; "same `γ*`" is this
   numerical fact. **This is the load-bearing evidence** (legs 1+2), and it is real and exhaustive at
   `N=16` — but single-scale (a for-all-`N` statement needs leg 3, which is open).

3. **[REFUTED] The coupling-elimination route does NOT prove the per-rung injectivity.** Pairing `j`
   and `−j` (with `S_{−j}=0` free on the circle, `f=2`) does eliminate the arc-shift `a` — exact algebra,
   `|P(ω^j)|² = |Q(ω^j)|²` at every window `j` [verified 100%]. But this is a **lossy** reduction:
   cancelling `b=a^{2^r}` discards the phase, so the surviving modulus condition is NECESSARY not
   sufficient, and its stated residual "`R_P − R_Q ≠ 0` for block-free δ" is **FALSE** — block-free
   collisions with `R_P ≡ R_Q` are common (**48/48** at `p=127, w=2`, reproduced §4). The `R_P − R_Q`
   norm engine is therefore **blind to a whole stratum** of block-free collisions, so it cannot certify
   injectivity. The per-rung base case remains **OPEN**; this route is not it. (Details + refutation §4.)

**The one honest caveat (sub-γ*, outside the strip).** Below `γ*` (`w=1,2` at these small primes) the
twin coset hosts **extra** block-free collisions the subgroup lacks, concentrated at exceptional primes
(`p=127` order `2⁷`; `p=431` order `2⁴·27`) — up to `Λ_max=86>Λ₀` at `p=431,w=1`. This is **sub-threshold
noise**: below `γ*` the covered-strip theorem claims no rigidity for *either* domain, and the excess
**vanishes** once `γ>γ*` (finding 2). It does not shift `γ*`; it is the twin coset's (inversion-closed,
`D=D⁻¹`) amplification of the sub-threshold gas — the `A=A⁻¹` / exceptional-prime axis already flagged
in `circle_covered_strip_transfer.md` §6.2, now localized to `γ<γ*`.

### Outcome taxonomy (methodology §7)

| status | statement |
|---|---|
| **STRONGLY EVIDENCED (in-strip `Λ_max=Λ₀`)** | in-strip (`γ>γ*`) the twin coset is block-free `E_w`-injective, `Λ_max=Λ₀`, zero block-free collisions, every tested prime incl. pure-2-power `p=127`, every tested `(m,w)` (`w=3,4,5`, `m=4,6,8`). Single scale `N=16`. "same `γ*`" = this numerical fact. [MEASURED, exhaustive at N=16] |
| **PROOF STATUS — NAMED GAP** | leg 1 fold-descent **recursion** [THM-grade + verified]; leg 2 in-strip numerics [MEASURED]. **Leg 3, the per-rung injective BASE CASE, is OPEN:** the subgroup norm/height argument does not transfer verbatim (arc-coupling obstructs the Galois-stable resultant over `ℚ(ζ_g)`), and my coupling-elimination route is **REFUTED** (§4). So `Λ_max ≤ Λ₀` in-strip is **strongly evidenced, not proved-grade**; "same `γ*`" is numerics-only. |
| **REFUTED (my proof route)** | the Frobenius-pair `b`-elimination → x-line rigidity of `R_P−R_Q`: algebra exact, but LOSSY (necessary-not-sufficient) and residual (i) FALSE (`R_P≡R_Q` for block-free δ, 48/48 at `p=127,w=2`); the norm engine is blind to that stratum. Does NOT reach [THM]. [REFUTED, §4] |
| **CAVEAT (sub-γ*)** | outside the strip the twin coset hosts extra block-free collisions at exceptional primes (inversion-closed `A=A⁻¹` amplification); localized to `γ<γ*`, vanishes in-strip, does not move `γ*`. [MEASURED] |
| **OPEN (the real residual)** | prove the per-rung injective base case on the two-arc domain. My route is refuted; a repair needs (a) a separate argument for the `R_P≡R_Q` block-free stratum (phase-retrieval non-uniqueness — the modulus reduction cannot supply it) and (b) an honest height/degree accounting for the autocorrelation object that reproduces `γ*` (it plausibly changes it). Neither is in hand. [OPEN] |

---

## 1. The gap, precisely (lower bound done; upper bound was the residual)

`circle_covered_strip_transfer.md` proved the **lower** bound `Λ_max(twin) ≥ Λ₀`: the twin coset
`D = aμ_g ∪ a⁻¹μ_g` is a union of `B = N/d₀` full `μ_{d₀}`-cosets (`μ_{d₀}⊆μ_g`), each syndrome-invisible,
giving the condensate `Λ₀ = C(B, m/d₀)`. [THM corpus]

The **upper** bound `Λ_max(twin) ≤ Λ₀` needs the **block-free stratum to be `E_w`-injective** (no two
distinct block-free configs share a syndrome), so nothing beyond the condensate contributes. On the
subgroup this is the norm-rigidity theorem: block-free `⟹ N=Res(Φ_n,f_D)≠0`, `p^{|Ū|}|N`,
`|N|≤(2k)^{n/4}`, forcing death for `γ>γ*`. This height argument was **not** re-run on the two-arc
domain — the residual. [was MEASURED at 4 points, `xline_rs_transport_audit.md` §3D]

---

## 2. The fold/RG descent transfers cleanly [THM-grade + MEASURED]

**The two-arc form persists and the arcs do not mix.** For `x = aω^i` (arc `+`), `x² = a²ω^{2i} ∈
a²μ_{g/2}`; for `x = a⁻¹ω^i`, `x² = a⁻²ω^{2i} ∈ a⁻²μ_{g/2}`. Antipodes fold together (`(−x)²=x²`), so
`x↦x²` is exactly 2-to-1 with `μ_2`-coset fibres, mapping `D → D' = a²μ_{g/2} ∪ a⁻²μ_{g/2}` — a twin
coset of half the size, **arcs preserved and separate**. [DERIV + MEASURED]

**The collision descends exactly.** Writing `δ=(P,Q)` (arc polynomials, deg `<g`), the syndrome is
`S_j(δ) = a^j P(ω^j) + a^{-j} Q(ω^j)`. Grouping antipodal pairs:
```
    S_{2j'}(δ) = (a²)^{j'} P̃(ω_{g/2}^{j'}) + (a²)^{-j'} Q̃(ω_{g/2}^{j'}) = S_{j'}(δ')  on D',
```
with `P̃, Q̃` the coefficient-folds of `P, Q` (`P̃ = P_low + P_high`). **Verified exactly** (`p=127`,
`j'=1,2,3`: `S_{2j'}(δ)|_D = S_{j'}(δ')|_{D'}`, `True`). So the collision at level `r` is *equivalent*
to a collision at level `r+1` on the half-size twin coset, at half the window — the subgroup descent
verbatim, the arcs never interacting in the descent. The G4 norm-tower engine runs on the twin coset.
[THM-grade for the descent; MEASURED]

---

## 3. In-strip: the twin coset is block-free injective at the same γ* [MEASURED]

`experiments/xline_rs_transport_check.py` Experiment E counts **block-free colliding pairs** (`δ` NOT a
full `μ_{d₀}`-coset exchange) on subgroup vs genuine twin coset, across circle primes, at `N=16`:

```
 w=3  (gamma=0.1875 > gamma*_62 ~0.14-0.18  =>  IN-STRIP):
   p     g*_62   strip?   | maxfib sub  twin | bf-pairs sub  twin
   127   0.179  IN-STRIP  |     6        6   |     0          0
   191   0.165  IN-STRIP  |     6        6   |     0          0
   ...   ...    ...       |    ...      ...  |    ...        ...
   463   0.141  IN-STRIP  |     6        6   |     0          0        (0 at ALL 8 primes)
```

> **In the strip, the twin coset has ZERO block-free collisions at every prime — `Λ_max = Λ₀`,
> identical to the subgroup, including the pure-2-power `p=127` (M31-type).** Numerically the block-free
> rigidity holds at the **same `γ*`** — this is the **measured fact**, not an analytic result (the
> per-rung base case that would prove it is open, §4). [MEASURED]

**Sub-γ* (outside the strip), the honest caveat.** At `w=1,2` (`γ=0.0625, 0.125 < γ*`), both domains
have gas, and the twin hosts **more**, spiking at exceptional primes:
```
 w=1: bf-pairs twin = 11904 (p=127), 1616 (223), 51616 (431), ... ;  subgroup mostly 0
      Lambda_max(twin)=86 > 70=Lambda_0 at p=431   (a genuine sub-gamma* violation)
 w=2: bf-pairs twin = 48 (p=127), 584 (p=431);  subgroup = 0 everywhere;  BUT maxfib=6=Lambda_0 both
```
The `p=431` excess is arithmetic (`16` special zero-sum 8-subsets at `z=0`, `w=1` — far above the
generic `~0.07`; order `432=2⁴·27` carries a `μ_27`). The `p=127` excess persists in pure-2-adic order
(`2⁷`), so it is not only the odd-order axis: the inversion-closed twin coset (`D=D⁻¹`) amplifies the
sub-threshold gas (8 of the 48 `p=127,w=2` block-free pairs sit on the real `A=A⁻¹` stratum). **All of
this is `γ<γ*`, where the theorem claims no rigidity for either domain, and it vanishes for `γ>γ*`**
(§3 top). It marks `γ*`, it does not move it. [MEASURED]

---

## 4. My proposed proof route — and why it is REFUTED (algebra exact, but lossy and its residual (i) false)

*Retained in full as an honest dead-end record (`RESEARCH_METHODOLOGY.md` §6–§7): the exact algebra is a
genuine observation and worth keeping; the claim that it is a *route to [THM]* is retracted.*

**The obstruction to a verbatim norm proof.** The subgroup norm `Res(Φ_g, f)` is Galois-stable over
`ℚ(ζ_g)`. On the twin coset the level-`r` odd-`j` condition `b^j P(ω^j) + b^{-j} Q(ω^j)=0` (`b=a^{2^r}`)
couples the arcs through `b`, a root of unity of order `≫ g`; the naive product over primitive `g`-th
roots lives in `ℚ(ζ_L)` (`L` = circle order) with `φ(L)≫N` conjugates — too many, wrecking the constant.
So the height argument does **not** run verbatim. [DERIV]

**The elimination.** On the circle `f=2`, `S_j=0 ⟹ S_{−j}=0` is **free** (Frobenius = conjugation,
`circle_domain_frobenius.md`). Pairing the two:
```
   (I)  b^{ j} P(ω^{ j}) + b^{-j} Q(ω^{ j}) = 0
   (II) b^{-j} P(ω^{-j}) + b^{ j} Q(ω^{-j}) = 0
   ⟹  b^{2j} = −Q(ω^{ j})/P(ω^{ j}) = −P(ω^{-j})/Q(ω^{-j})
   ⟹  Q(ω^{j}) Q(ω^{-j}) = P(ω^{j}) P(ω^{-j})  ⟹  |P(ω^{j})|² = |Q(ω^{j})|²   (window j).
```
The arc-shift `b` **cancels**. Writing `|P(ω^j)|² = R_P(x_j)`, `|Q(ω^j)|² = R_Q(x_j)` with the real
(x-line) polynomials `R_P, R_Q` (deg `<g`) and `x_j = (ω^j+ω^{-j})/2`:

The block-free collision forces `R_P − R_Q` to vanish at the window's x-line points `{x_j}`. *I claimed*
this reduces the twin-coset injectivity to an x-line (Chebyshev-tower, subgroup-type) rigidity of
`R_P − R_Q`, the arc-coupling removed by the free conjugate — a route to a full [THM]. **This is
REFUTED, two independent ways:**

- **(a) The reduction is LOSSY — necessary, not sufficient. [REFUTED]** Cancelling `b` discards the
  *phase*: the collision `b^j P(ω^j)+b^{−j}Q(ω^j)=0` needs a **single** root-of-unity `b` with
  `b^{2j}=−Q(ω^j)/P(ω^j)` **simultaneously** for all window `j`; the modulus condition `R_P(x_j)=R_Q(x_j)`
  keeps **none** of that cross-window phase consistency. `R_P, R_Q` are the **autocorrelations** of the
  arc coefficient sequences, and equal autocorrelation is the textbook **phase-retrieval ambiguity** — it
  does not pin the sequences. So `|P|²=|Q|²` is strictly weaker than "`δ` is a coset exchange"; it cannot
  by itself certify injectivity.
- **(b) Residual (i) is FALSE. [REFUTED by computation]** I had listed the remaining gap as "`R_P−R_Q ≠ 0`
  for block-free `δ`." Direct enumeration refutes it: block-free collisions with `R_P ≡ R_Q` **identically**
  are common — **48/48** at `p=127, w=2` (reproduced this revision; a large-to-total fraction at every
  cell, per the judge's `p=191:16/16`, `p=223:976/1616`, `p=431:20288/51616`). For those, the object the
  sketch feeds to the norm argument is the **zero polynomial**, which vanishes everywhere and carries
  **no** "vanishes at few points ⟹ `p` small" leverage. **The `R_P−R_Q` norm engine is structurally blind
  to exactly the `R_P≡R_Q` block-free stratum it must rule out.** (This is a *different* degeneracy from
  the `P(ω^j)=0` branch the sketch anticipated — nonzero `P`, equal autocorrelation.)

**And "same `γ*`" was never a consequence of the sketch (corrected).** Even for the `R_P ≢ R_Q`
collisions, `R_P − R_Q` is an **autocorrelation difference** with integer height `~g` (central coefficient
`Σ dP_i²`), **not** `≤ 1` as in the subgroup norm object (`δ∈{−1,0,1}`, `|N|≤(2k)^{n/4}`); a larger
archimedean height gives a **larger** `γ*` (weaker rigidity), and the degree (up to `g`) differs too. My
earlier clause "the comprehensive in-strip numerics are the evidence the constant is unchanged; this
sketch is why" was **backwards**: the numerics (§3) are the *only* evidence for "same `γ*`," and the
sketch, far from being "why," points toward a *changed* constant.

> **[REFUTED] Net: the coupling-elimination is a real algebraic observation (`b` cancels; `|P(ω^j)|²=
> |Q(ω^j)|²`, verified 100%), but NOT a proof route.** A repaired route would need (a) a separate argument
> for the `R_P≡R_Q` block-free stratum — where phase-retrieval non-uniqueness lives, and which the
> modulus reduction cannot supply — and (b) an honest height/degree accounting for the autocorrelation
> object that actually reproduces `γ*` rather than assuming it. Neither is in hand. The per-rung injective
> **base case on the two-arc domain remains OPEN.**

---

## 5. Fence

1. **`Λ_max(twin) ≤ Λ₀` in-strip is STRONGLY EVIDENCED, NOT proved-grade.** It rests on [THM-grade]
   fold-descent **recursion** + exhaustive `N=16` in-strip numerics. The **per-rung injective base case**
   on the two-arc domain is **OPEN**: the subgroup norm bound does not transfer verbatim (a-coupling), and
   my coupling-elimination route to it is **REFUTED** (§4). It is *not* "proved modulo bookkeeping."
2. **"Same constant `γ*`" is carried by the numerics only.** No argument shows the per-rung constant is
   unchanged; §4(b) suggests the autocorrelation object's height could *increase* `γ*`. The measured
   in-strip injectivity (across `w=3,4,5`, `m=4,6,8`, all primes) is the evidence — nothing analytic.
3. **Sub-γ* exceptional-prime / `A=A⁻¹` excess is real but outside the strip** (§3), the already-flagged
   `circle_covered_strip_transfer.md` §6.2 axis. For deployed M31 (`p+1=2³¹` pure 2-power, `n≥2¹⁶`) the
   exceptional-accident density is negligible (`<2⁻¹⁰`, R7) and the deployment sits in the strip — so this
   caveat does not threaten the *deployment*, only the *general proof*.
4. **Numerics are single-scale** (`N=16`, the only enumerable scale; `N=32` in-strip needs
   `C(32,16)≈6×10⁸` subsets). The in-strip `0`-block-free result is exact/exhaustive at `N=16` across many
   primes and several `(m,w)`, but a for-all-`N` statement needs the (open) base case, not more scales.
5. Pun guard: "fold" = literal squaring/decimation; "x-line" = literal real-subfield projection;
   "twin coset" = the literal two-arc Circle-STARK domain. The elimination is exact algebra (kept); its
   use as a proof route is retracted (§4). ✓

---

## 6. Ledger

| claim | status |
|---|---|
| twin-coset lower bound `Λ_max ≥ Λ₀` (union of `B` full `μ_{d₀}`-cosets) | **[THM corpus]** `circle_covered_strip_transfer.md` §5.4 |
| fold `x↦x²`: `aμ_g∪a⁻¹μ_g → a²μ_{g/2}∪a⁻²μ_{g/2}`, arcs preserved & non-mixing, 2-to-1 | **[THM-grade + MEASURED]** §2 |
| collision descends exactly `S_{2j'}(δ)\|_D = S_{j'}(δ')\|_{D'}` (coeff-folded arcs) | **[MEASURED exact]** + [DERIV] §2 |
| **in-strip (`γ>γ*`): twin block-free injective, `Λ_max=Λ₀`, 0 block-free, every prime incl. `p=127`, `(m,w)`=`w3/4/5`,`m4/6/8`** | **[MEASURED, exhaustive N=16]** §3 |
| ⟹ block-free rigidity **STRONGLY EVIDENCED** on twin coset; "same `γ*`" = numerics only | **[MEASURED] (recursion [THM], base case OPEN)** §0,§3 |
| Frobenius-pair eliminates arc-coupling: `\|P(ω^j)\|²=\|Q(ω^j)\|²` at window (exact algebra) | **[verified 100%]** §4 |
| ...as a **proof route** to injectivity (x-line rigidity of `R_P−R_Q`) | **[REFUTED]** — lossy + residual (i) false (`R_P≡R_Q`, 48/48 `p=127,w=2`); norm engine blind to that stratum §4 |
| "same `γ*`" attributed to the sketch | **[REFUTED]** — autocorrelation height `~g` plausibly *increases* `γ*`; numerics carry it §4 |
| verbatim per-rung norm proof obstructed by a-coupling (naive resultant in `ℚ(ζ_L)`, `φ(L)≫N`) | **[DERIV]** §4 |
| sub-`γ*` twin excess at exceptional primes (`p=127` `2⁷`, `p=431` `2⁴·27`); `A=A⁻¹` amplification | **[MEASURED]** §3 |
| **per-rung injective base case on the two-arc domain** | **[OPEN]** — the real residual; my route refuted §4 |

**Bottom line:** the twin-coset block-free rigidity `Λ_max(twin) ≤ Λ₀` in-strip is **STRONGLY EVIDENCED,
not proved-grade**: [THM-grade] fold-descent **recursion** + exhaustive `N=16` in-strip injectivity (zero
block-free collisions, `Λ_max=Λ₀`, every prime incl. the pure-2-power `p=127`, every tested `(m,w)`), but
the **per-rung injective base case on the two-arc domain is OPEN** and my coupling-elimination route to it
is **REFUTED** (lossy reduction; residual (i) `R_P−R_Q≠0` false — block-free collisions with `R_P≡R_Q` are
common, and the norm engine is blind to them). "Same `γ*`" is a numerical finding only. The upgrade over
the prior "measured at 4 points" is real (recursion proven + in-strip injectivity broadened across
`(m,w)`); it was overstated by one notch, now corrected.

*Artifact: `experiments/xline_rs_transport_check.py` — Experiment E (block-free colliding-pair counts,
subgroup vs genuine twin coset, `w=1,2,3` across circle primes, in-strip marker) + Experiment Fold
(exact fold-descent equality). Pure stdlib. No existing files edited; no commit (orchestrator commits).*
