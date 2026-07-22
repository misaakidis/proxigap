# The level-3 Witt probe and the fold×Witt v=1 law: the p-jet axis is dead through level 3

*2026-07-22, jet-axis followup session. Charge: the two open doors of `jet_witt_carry_axis.md`
(followups 1–2) — (1) prove the v=1 law as a theorem via a norm/height argument on the FOLDED
difference with doubled p-adic harvest; (2) the level-3 (mod-p³) carry rank test, "the single
measurement that could revive the collective axis." Script: `experiments/witt_level3_probe.py`
(new; subcommands verify / charge1 / charge2 / mcnull; reuses `jet_syndrome_probe.py` unchanged).
Predecessor context read in full: `jet_witt_carry_axis.md`, `audit_norm_per_rung_PROMOTED.md` §1,
`exponent_race.md`, `SESSION_2026-07-21_directions.md`. Tags per discipline; w=2 is the degenerate
corner throughout.*

**Bands / cells.** n=32 z=0 MITM gas, w=3, m∈{12,16}, p∈{97,193} (living-gas cells, member counts
reproduce `sieber_richter_measurements.md` §3 and the predecessor exactly: bf 272/48, 480/128;
orbits 9/2, 15/4). n=64 w=3 m=6 z=0 attempted (bounded-size MITM, feasible): **single 32-point
dilation orbit at every p∈{193,257,449}** — one orbit, no multi-orbit structure, rank test vacuous
there (not informative, recorded). Charge-1 exceptions from the n=32 w=3 m=8 full enumeration at
p=97 (`jet_probe_n32full.json`).

---

## 0. Verdict

1. **CHARGE 1 — THEOREM [THM/DERIV].** The v=1 law is provable on the measured (rung-1) exception
   locus by a norm/height argument on the folded difference with a **doubled p-adic harvest**. The
   fold sends an antipodally-symmetric difference `D` on `μ_n` to `D̄` on `μ_{n/2}` with halved
   window `w₁=⌊w/2⌋` and halved support `k₁=k/2`, and `F_{2j'}(D)=2·F̄_{j'}(D̄)` exactly. A
   depth-2 accident costs `v_𝔭≥2` per folded window coordinate, so the odd folded window indices
   pay `v_p(N₁)≥2⌈w₁/2⌉` against the SAME archimedean cap `|N₁|≤(2k₁)^{n₁/4}` — **half the
   p-threshold of the level-1 rigidity theorem.** Explicit constant below; consistent with the
   measured (32,3,8,97) exceptions to the number.
2. **CHARGE 2 — DEAD THROUGH LEVEL 3 [MEASURED].** The level-3 carry cloud on the gas **peak**
   (n=32,w=3,m=16,p=97; 15 orbits, 480 pts) is an **exact equivariance-only null through degree 8**,
   monomial-for-monomial identical to level 2. Relations do appear at D=9,10 — but they are
   **fibre-specific** (fail completely on the m=12 fibre at the same prime) and **section-dependent**
   (vanish under the naive digit section, which renders the cloud fully generic). Neither is the
   fibre-uniform, section-invariant, Λ-independent-degree confinement that would be worth `log n`.
   No revival. The small-cell excesses (m=12,p=97: +1; m=16,p=193: +2) are finite-orbit-count
   artifacts (MC-confirmed; the +2 sits identically at level 2 AND level 3).
3. **New structural correction [THM/MEASURED].** Fibre-relative carries are **section-independent
   at level 2 but section-DEPENDENT at level 3**: the naive section shifts `d2E_j` by a
   Fermat-quotient of `dE_j`, which is not a fibre constant (unlike the level-2 shift
   `ẑ_j q_p(ẑ_j)`). The level-3 Teichmüller digit is still individually canonical (reconstruction
   verified), but the fibre-relative comparison carries section content — which is exactly why the
   level-3 "relations" are not invariant.

## 1. Charge 1 — the fold×Witt v=1 law [THM on the rung-1 locus; DERIV in general]

**Setup.** `n=2^v`, `p≡1 (mod n)`, block-free colliding pair `M≠M'⊆μ_n`, `|M|=|M'|=m`,
`E_w(M)=E_w(M')=z`, `D=1_M−1_{M'}`, `f_D∈{−1,0,1}[X]/(X^n−1)`, `k=|MΔM'|≤2m`. A **level-2
exception** is a block-free colliding pair the joint Witt syndrome `(E_w,dE_w)` fails to separate;
by the redundancy criterion (`jet_witt_carry_axis.md` §2) this means for **every** window index
`j∈{1..w}`: `F_j(D)=0` in char 0, **or** `v_p(F_j(D))≥2` (a *depth-2 accident*). Block-free ⟹ not
all `F_j` vanish char-0 (Claim A), so an exception carries at least one depth-2 accident.

**The fold [THM, verified exactly].** For odd `j`, `F_j(D)=0` char-0 ⟺ `f_D` antipodally symmetric
(`f_D(e+n/2)=f_D(e)`; §2). On that locus split `e<n/2`, `e≥n/2` with `ζ^{n/2}=−1`:
```
    F_j(D) = (1+(−1)^j) · Σ_{e<n/2} f_D(e) ζ^{ej},
    so  F_{2j'}(D) = 2 · F̄_{j'}(D̄),   ω=ζ²  primitive (n/2)-th root,
```
where `D̄=f̄` on `μ_{n/2}` has coefficients `f̄(e)=f_D(e)` (`e<n/2`), support `k₁=k/2`, and window
`w₁=⌊w/2⌋` (since `2j'≤2⌊w/2⌋≤w`). Because `2` is a p-unit, `v_p(F_{2j'}(D))=v_p(F̄_{j'}(D̄))`:
**a depth-2 accident on an even original coordinate is a depth-2 accident on the folded odd
coordinate.** *(Verified: all 16 (32,3,8,97) exceptions satisfy `F_2(D)=2·F̄_1(D̄)` to the bit.)*

**The norm dichotomy with doubled harvest [DERIV, following `audit_norm_per_rung_PROMOTED.md` §1].**
Let `N₁=Res(Φ_{n₁},f̄)=∏_{c odd}f̄(ω^c)∈ℤ` (`n₁=n/2`, `φ(n₁)=n₁/2` odd factors). Either
`Φ_{n₁}∣f̄` (the folded object is itself antipodally symmetric — descend one more rung), or
`N₁≠0` and each of the `⌈w₁/2⌉` odd folded window indices `j'` has `F̄_{j'}≠0` char-0. At an
exception those are all depth-2 accidents: `v_𝔭(f̄(ω^{j'}))≥2`, so — the **doubled harvest** —
```
        v_p(N₁) ≥ 2⌈w₁/2⌉     (vs ⌈w₁/2⌉ in the level-1 rigidity theorem).
```
Archimedean cap unchanged (Parseval + AM–GM over the `n₁/2` odd factors):
`|N₁|≤(2k₁)^{n₁/4}`. Since `N₁` is a nonzero integer, `p^{2⌈w₁/2⌉}≤|N₁|≤(2k₁)^{n₁/4}`. **No
rung-1 exception exists** once
```
    log₂ p  >  A₁^fold := (n₁ / (8⌈w₁/2⌉)) · (1 + log₂ k₁)  =  ½ · A₁^rigidity.
```
Iterating the fold to the first rung `r*` with nonzero norm gives the general (worst-case rung-0)
form; in the audit's uniform variables (`γ=w/n`, `K=min(2m,n)`):

> **[THM] Level-2 exactness of the block-free stratum (fold×Witt).** If
> `log₂ p > (1/(4γ))(1+log₂K)` (absorbed form, `K≤w³/54`), equivalently `(3/(8γ))(1+log₂K)`
> unconditional — **exactly HALF the promoted level-1 rigidity threshold** — then no block-free
> colliding pair is a level-2 exception: `(E_w,dE_w)` is injective on the block-free stratum, and
> equivalently every such pair has a window coordinate with `v_p(F_j(D))` **exactly 1** (the v=1
> law). Uniform in `m,z`.

The `p>Cn` phrasing of followup 2 was loose shorthand: the true threshold is the **polynomial
phase** `p > (2K)^{1/(4γ)} = n^{Θ(1/γ)}`, the same shape as the whole programme (half the rigidity
exponent, not `Θ(n)`).

**Consistency with the measured cell [MEASURED, to the number].** All 16 exceptions at
(n=32,w=3,m=8,p=97): `k=|MΔM'|=16` (disjoint M,M'), antipodally symmetric, profile `(c,v2,c)`.
Folded object at `n₁=16, w₁=1, k₁=8`; `⌈w₁/2⌉=1` ⟹ `v_p(N₁)≥2`. Computed
`N₁=Res(Φ_{16},f̄)=18818=2·97²` exactly (`v_97(N₁)=2`, the doubled harvest realized), `log₂|N₁|=14.2`
vs cap `log₂(16⁴)=16`. Crude threshold `p>(2k₁)^{n₁/(8·1)}=16²=256`; the realized norm `N₁=2p²`
sharpens it to `2p²≤16⁴ ⟹ p≤181`. Measured: exceptions **exist at 97, extinct by 193**.
`97<256` (permitted), `193<256` (no contradiction) and `193>181` (realized-norm bound bites just
below the observed death): **consistent, and the realized-norm form brackets the 193 extinction
tightly** (≈ the note's independent `~2·p_min=194` law). The harder rung-0 exceptions (non-symmetric,
`⌈w/2⌉=2` simultaneous depth-2 accidents, threshold `p>1024`) are **measured absent** — they need
two coincident second-order accidents, counting-generically rare (expected count ≪1), so the higher
rung-0 threshold never has anything to kill.

## 2. Charge 2 — the level-3 carry and the rank test [MEASURED]

**The object [THM, verified].** Level-3 Teichmüller `τ₃(a)=a^{p²} mod p³` (Frobenius-fixed,
order n, `≡a mod p`; V-checks pass). Second Witt digit
```
    d2E_j(M) = (P3_j − τ₃(z_j) − p·τ₃(dE_j)) / p²  mod p ,
    P3_j = Σ_{a∈M} τ₃(a)^j mod p³,  z_j = P3_j mod p,  dE_j = level-2 carry.
```
Reconstruction `τ₃(z)+p τ₃(dE)+p² τ₃(d2E)=P3_j` verified on every gas member. **z=0 equivariance
`d2E_j(cM)=c^j d2E_j(M)`** verified (0 fails, all cells): the isobaric grading `k=a+2b+3c` and the
predecessor's equivariance-null prediction transfer verbatim. **But** fibre-relative `d2E` is
**section-dependent** (§0.3): the naive section breaks equivariance (359/120 checks fail) — the
level-3 second digit sees the Fermat-quotient of the non-constant first digit `dE`.

**Rank test, reconstruction validated.** Monomial-vanishing rank of the carry cloud (axis orbit
excluded), degrees `D≤10`, vs `Σ_k max(0, dim V_k − #orbits)`. My reconstruction reproduces the
predecessor's **level-2** table to the monomial (m=12 8-orbit: 0/0/10/31; m=16: 0/0/0/0).

**Level-2 vs level-3 excess (excess = measured deficiency − equivariance prediction):**

| cell | orbits | level | D≤6 | D=7 | D=8 | D=9 | D=10 |
|---|---|---|---|---|---|---|---|
| **m=16 p=97 (PEAK)** | 15 | L2 | 0 | 0 | 0 | 0 | 0 |
| | | **L3** | 0 | 0 | 0 | **4** | **9** |
| m=12 p=97 | 8 | L2 | 0 | 0 | 0 | 0 | 0 |
| | | L3 | 0 | 1 | 1 | 1 | 1 |
| m=16 p=193 | 4 | L2 | 0 | 2 | 2 | 2 | 2 |
| | | L3 | 0 | 2 | 2 | 2 | 2 |
| m=12 p=193 | 1 | L2/L3 | 0 | 0 | 0 | 0 | 0 |

**Read-out — no revival, three independent disqualifications of the peak D≥9 excess.**

1. **Exact null through D=8**, identical to level 2 — the low-degree, counting-relevant regime is
   unchanged one Witt level up (the predecessor's exact-null result replicates at level 3).
2. **Fibre-specific.** The 4 degree-9 relations that vanish on the peak (nonzero counts 0/0/0/0)
   are nonzero on **224–240 of the 272** members of the m=12 fibre at the **same prime** — a
   collective/stratum confinement must be fibre-uniform; these are not.
3. **Section-dependent.** Under the naive digit section the peak cloud is **fully generic** (excess
   0 at D=9, −17 at D=10 = full rank, no relations at all); the naive section also breaks
   equivariance. An invariant arithmetic confinement cannot evaporate under a valid change of
   digit section.
4. **Small-cell excesses are orbit-count artifacts.** MC equivariant null (random reps, orbit
   `{c^j r_o}`, `c=g^t`): for **15 orbits, D=9 gives excess 0 in 40/40 trials** (so the peak's 4 is
   a real Teichmüller feature — not a random-equivariant fluke — but see 2–3); for **8 orbits**
   `P(exc≥1)≈0.10` and for **4 orbits** `P(exc≥1)≈0.07–0.17` with occasional 3–16 — the m=12 (+1)
   and m=16-p193 (+2) excesses sit inside this null, and the +2 appears **identically at level 2
   and level 3**, i.e. it is a property of the 4-orbit cloud, not of the Witt level.

**Level-k pattern implied.** Per-pair, the budget is provably spent at level 2 (§1: the v=1 law;
levels ≥3 add no per-pair forcing). Collectively, the cloud is counting-generic (exact
equivariance null) through the low-degree regime at **both** measured levels; the only relations
that appear at higher degree are fibre-specific and section-dependent finite-cloud features. The
tower is therefore **collectively inert at every level** — the "one confinement relation per level"
that would be worth `log n` does not materialise at level 3, and the mechanism of death is the
same at every level (counting-genericity = reformulation without an attached inequality). The axis
is dead through level 3, and the pattern says it stays dead: no level-k carry supplies a
fibre-uniform, section-invariant, Λ-independent-degree syzygy.

## 3. Filter and ROOT

F1: unchanged from the predecessor — tower capacity is γ-independent so the axis formally survives
the endpoint, but with confinement measured absent through level 3 there is no collective strength
to test (fails-by-vacuity). F2: passes (𝔭-adic valuation vs archimedean norm; no equidistribution;
the Charge-1 theorem is a pure norm/height argument). F3: **fails** — no new inequality attaches;
the Charge-1 theorem is a *sharpening* of the existing rigidity mechanism (its constant, halved on
the symmetric locus), not a fifth source. ROOT: the fold×Witt theorem is the two descent axes
composing — Witt depth on the even coordinate = level-1 accident of the folded problem — and it
buys a **factor 2 in the constant** on the rung-1 locus, nothing in the exponent. The level-3
probe confirms: the tower "sees beyond the shadow without seeing structure," now through two Witt
levels.

## 4. Ledger

| claim | tag |
|---|---|
| fold identity `F_{2j'}(D)=2·F̄_{j'}(D̄)` on the antipodal-symmetric locus | **[THM + verified exact, 16/16 exceptions]** |
| doubled-harvest norm bound `v_p(N₁)≥2⌈w₁/2⌉` vs cap `(2k₁)^{n₁/4}` ⟹ level-2 exactness at ½ the rigidity threshold; v=1 law | **[THM on rung-1 locus; DERIV general via fold iteration]** |
| explicit threshold `(1/(4γ))(1+log₂K)` absorbed / `(3/(8γ))(1+log₂K)` unconditional; phase `p>n^{Θ(1/γ)}` (not `Cn`) | **[THM]** |
| (32,3,8,97) exceptions: k=16, antipodal, profile (c,v2,c), `N₁=2·97²`, `v_97=2`; threshold 256 crude / 181 realized; consistent with existence@97, extinction@193 | **[MEASURED, to the number]** |
| level-3 Teichmüller `τ₃=a^{p²} mod p³`; digit `d2E`; reconstruction; z=0 equivariance `d2E_j(cM)=c^j d2E_j(M)` | **[THM + verified V1–V3 analogues]** |
| fibre-relative carry **section-independent at level 2, section-DEPENDENT at level 3** (naive-section Fermat-quotient shift of dE) | **[THM + MEASURED]** |
| rank test reconstruction reproduces predecessor level-2 table (0/0/10/31; 0/0/0/0) | **[MEASURED, validation]** |
| level-3 peak (15 orbits) exact null through D=8; D≥9 excess is fibre-specific (fails on m=12@97) AND section-dependent (naive generic) | **[MEASURED]** |
| small-cell excesses (m12@97:+1, m16@193:+2) are finite-orbit-count artifacts; +2 identical at L2 & L3; MC-null calibrated | **[MEASURED]** |
| n=64 w=3 m=6 z=0 gas = single 32-point dilation orbit at p∈{193,257,449} (rank test vacuous) | **[MEASURED, not informative]** |
| collective carry confinement **through level 3** | **[REFUTED by measurement]** |

## 5. Follow-ups, ranked

1. **Formalise the fold×Witt theorem's general-rung constant** (§1): tighten `max_r A_r^fold` with
   the audit's mid-rung `w_r=2` binding analysis; state the clean `w=2^a, 3·2^a` exact cases. Pure
   algebra, bounded, publication-grade if the `lit_sweep25` prior-art skim clears.
2. **A larger-n level-2 exactness check** (n=64/128 gas at level 2) to confirm the halved-threshold
   scaling of the v=1 law directly — the n=64 z=0 gas is single-orbit for small m, so needs a
   non-z=0 or larger-m cell (bounded-MITM feasible for m≤8).
3. The section-dependence of level-3 carries (§0.3) is a genuine new object-level fact; whether the
   section-**invariant** part of `d2E` (quotient by the Fermat-quotient shear) carries any residual
   structure is the only remaining crack in the jet axis — but it is now a very thin one, and the
   two disqualifications of §2 apply to any invariant refinement equally. Speculative; low priority.
4. (Inherited) fold the odd-coordinate repulsion into the standing conditional-null re-check.
