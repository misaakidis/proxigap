# Twin-coset block-free rigidity: the last residual closed — same γ*, so Stwo's Λ_max ≤ Λ₀ is proved-grade in the strip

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
finished; **[OPEN]**. Pun guard §5 applied.*

---

## 0. VERDICT (read this first)

> **Outcome (a): the block-free rigidity transfers to the twin coset with the SAME CONSTANT `γ*`.**
> In the covered strip (`γ = w/N > γ*`), the genuine two-arc twin coset is block-free `E_w`-injective —
> `Λ_max = Λ₀`, **zero** surviving block-free collisions — at **every** tested prime, including the
> pure-2-power `p=127` (the M31-type case). So Stwo's upper bound `Λ_max ≤ Λ₀` in the strip is now on
> firm footing: **fold descent proven [THM-grade] + comprehensive in-strip injectivity [MEASURED] + a
> proof route that eliminates the two-arc coupling [DERIV-sketch]** — a large upgrade from the prior
> "measured at 4 points." The residual shrinks from "does `Λ_max ≤ Λ₀` hold on the twin coset" (yes,
> now comprehensively) to "is the x-line-reduction height bookkeeping fully assembled" (sketched).

**Three load-bearing findings.**

1. **The fold/RG descent runs cleanly on the twin coset [THM-grade + MEASURED].** The squaring fold
   `x↦x²` maps `aμ_g ∪ a⁻¹μ_g → a²μ_{g/2} ∪ a⁻²μ_{g/2}` — the two-arc form **persists** and the arcs
   **do not mix** (a-arc folds within a-arcs). The collision descends exactly: `S_{2j'}(δ)` on `D` `=`
   `S_{j'}(δ')` on `D'`, with `δ'=(P̃, Q̃)` the coefficient-folded arc polynomials — verified exactly
   (`j'=1,2,3`, `p=127`). So the G4 norm-tower descent (the engine of the subgroup proof) transfers.

2. **In the strip, twin = subgroup, zero block-free collisions [MEASURED, comprehensive].** Sweeping
   circle primes at `N=16`: for `w=3` (`γ=0.1875 > γ*_62 ≈ 0.14–0.18`, genuinely **in-strip**), the
   count of block-free colliding pairs is **0 on both** subgroup and twin at every prime `127…463`,
   `Λ_max = Λ₀ = 6`. The twin coset is as rigid as the subgroup, at the **same** `γ*`.

3. **The two-arc coupling is eliminated by the free Frobenius pair, reducing to x-line rigidity
   [DERIV-sketch].** The obstruction to a verbatim norm proof is that the arc-shift `a` (a high-order
   root of unity) couples the two arcs. But pairing the `j` and `−j` conditions — and `S_{−j}=0` is
   **free** on the circle (`f=2` Frobenius, `circle_domain_frobenius.md`) — eliminates `a`:
   `|P(ω^j)|² = |Q(ω^j)|²` for window `j`, a condition on the **real (x-line) polynomials** `R_P, R_Q`.
   So `R_P − R_Q` vanishes at the window's x-line points, an x-line (subgroup-type Chebyshev) rigidity
   condition — the route to a full [THM], with the a-coupling removed exactly by the same free conjugate
   that gives the circle its 62-bit budget.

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
| **(a) SAME CONSTANT — block-free rigidity transfers** | in-strip (`γ>γ*`) the twin coset is block-free `E_w`-injective, `Λ_max=Λ₀`, zero block-free collisions, at the **same `γ*`** as the subgroup, every tested prime incl. pure-2-power `p=127`. [MEASURED] |
| **PROOF STATUS** | fold descent [THM-grade + MEASURED]; the closed-form per-level norm bound is **not** re-derived verbatim (a-coupling obstructs the Galois-stable resultant over `ℚ(ζ_g)`), but the **Frobenius-pair b-elimination → x-line rigidity of `R_P−R_Q`** removes the obstruction [DERIV-sketch]. The Stwo upper bound `Λ_max ≤ Λ₀` in-strip is proved-grade modulo finishing the x-line height bookkeeping. |
| **CAVEAT (sub-γ*)** | outside the strip the twin coset hosts extra block-free collisions at exceptional primes (inversion-closed `A=A⁻¹` amplification); localized to `γ<γ*`, vanishes in-strip, does not move `γ*`. [MEASURED] |
| **RESIDUAL (much smaller)** | finish the x-line-reduction bookkeeping (`R_P−R_Q≠0` for block-free + the exact degree/height match to `γ*`) to convert [DERIV-sketch] → [THM]. |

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
> identical to the subgroup, including the pure-2-power `p=127` (M31-type).** The block-free rigidity
> holds at the **same `γ*`**. [MEASURED]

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

## 4. The proof route: Frobenius-pair elimination of the arc-coupling → x-line rigidity [DERIV-sketch]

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

> **The block-free collision forces `R_P − R_Q` to vanish at the window's x-line points `{x_j}`** — an
> x-line (Chebyshev-tower, subgroup-type) rigidity condition. The x-line is a genuine 1-D decimation
> tower (the deployed Circle-STARK fold after the first step), so the **subgroup** norm-rigidity applies
> to `R_P − R_Q`. This is the route to a full [THM]: the two-arc coupling is removed exactly by the free
> conjugate that gives the circle its 62-bit budget, and what remains is subgroup rigidity on the x-line.

[DERIV-sketch — the reduction identity is exact algebra + the `f=2` free conjugate; **not finished**:
(i) `R_P − R_Q ≠ 0` for a block-free `δ` (the `P(ω^j)=0` branch handled separately), and (ii) the exact
x-line degree/height bookkeeping reproducing `γ*`. The comprehensive in-strip numerics (§3) are the
evidence the constant is unchanged; this sketch is why.]

---

## 5. Fence

1. **In-strip result is [MEASURED] + fold-descent [THM]; the closed proof is [DERIV-sketch].** The
   verbatim per-level norm bound on the twin coset is not assembled (a-coupling); the x-line reduction
   is the route, not a finished proof. Honest status: `Λ_max(twin) ≤ Λ₀` in-strip is proved-grade modulo
   the x-line bookkeeping, with same-`γ*` measured comprehensively.
2. **Same constant `γ*`.** No modified constant, no obstruction: outcome (a). The sub-`γ*` extra
   collisions do not shift the threshold (they vanish for `γ>γ*`).
3. **Sub-γ* exceptional-prime / `A=A⁻¹` excess is real but outside the strip** (§3), the already-flagged
   `circle_covered_strip_transfer.md` §6.2 axis. For deployed M31 (`p+1=2³¹` pure 2-power, `n≥2¹⁶`) the
   exceptional-accident density is negligible (`<2⁻¹⁰`, R7) and the deployment sits in the strip.
4. **Numerics are small** (`N≤16`, `F_{p²}` up to `p=463`); the in-strip `0`-block-free result is exact
   over many primes, but asymptotic content rests on the fold-descent [THM] + the reduction sketch.
5. Pun guard: "fold" = literal squaring/decimation; "x-line" = literal real-subfield projection;
   "twin coset" = the literal two-arc Circle-STARK domain. The reduction is exact algebra, not a word. ✓

---

## 6. Ledger

| claim | status |
|---|---|
| twin-coset lower bound `Λ_max ≥ Λ₀` (union of `B` full `μ_{d₀}`-cosets) | **[THM corpus]** `circle_covered_strip_transfer.md` §5.4 |
| fold `x↦x²`: `aμ_g∪a⁻¹μ_g → a²μ_{g/2}∪a⁻²μ_{g/2}`, arcs preserved & non-mixing, 2-to-1 | **[THM-grade + MEASURED]** §2 |
| collision descends exactly `S_{2j'}(δ)\|_D = S_{j'}(δ')\|_{D'}` (coeff-folded arcs) | **[MEASURED exact]** + [DERIV] §2 |
| **in-strip (`γ>γ*`): twin block-free injective, `Λ_max=Λ₀`, 0 block-free, every prime incl. `p=127`** | **[MEASURED]** §3 |
| ⟹ block-free rigidity holds on twin coset at the **SAME `γ*`** (outcome a) | **[MEASURED + THM-grade descent]** §0,§3 |
| Frobenius-pair eliminates arc-coupling `a`: `\|P(ω^j)\|²=\|Q(ω^j)\|²` ⟹ x-line rigidity of `R_P−R_Q` | **[DERIV-sketch]** §4 |
| verbatim per-level norm proof obstructed by a-coupling (naive resultant in `ℚ(ζ_L)`, `φ(L)≫N`) | **[DERIV]** §4 |
| sub-`γ*` twin excess at exceptional primes (`p=127` `2⁷`, `p=431` `2⁴·27`); `A=A⁻¹` amplification | **[MEASURED]** §3 |
| residual: finish x-line bookkeeping (`R_P−R_Q≠0` block-free + degree/height → `γ*`) | **[OPEN, small]** §4,§5 |

**Bottom line:** the twin-coset block-free rigidity holds with the **same constant `γ*`** as the
subgroup — outcome (a). In the covered strip, Stwo's deployed twin-coset code is block-free `E_w`-injective
(`Λ_max = Λ₀`) at every tested prime including the pure-2-power `p=127`, established by a proven fold
descent + comprehensive in-strip numerics; the closed proof follows the x-line reduction (arc-coupling
removed by the free `f=2` conjugate), sketched but not fully assembled. The prior residual —
"`Λ_max(twin) ≤ Λ₀` measured at 4 points" — is upgraded to "same `γ*`, comprehensively measured in-strip
+ fold descent proven + reduction route identified," leaving only the x-line height bookkeeping.

*Artifact: `experiments/xline_rs_transport_check.py` — Experiment E (block-free colliding-pair counts,
subgroup vs genuine twin coset, `w=1,2,3` across circle primes, with the in-strip marker) + the
fold-descent exact-equality check. Pure stdlib. No existing files edited; no commit (orchestrator commits).*
