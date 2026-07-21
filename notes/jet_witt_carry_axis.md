# Witt-carry syndromes: the p-jet axis, its redundancy theorem, and the level-2 death of the collective hope

*2026-07-21, jet-syndrome session. Charge: candidate COLLECTIVE mechanism for the one-factor-log-n
programme question (`exponent_race.md` §5) via arithmetic p-jets. Script:
`experiments/jet_syndrome_probe.py` (new; subcommands verify / n16 / n32full / n32z0); raw JSON
`jet_probe_{verify,n16,n32full,n32z0}.json` in the session scratchpad. Grep-verified new to the
corpus (no Buium / Witt / jet / p-derivation anywhere before this note). Tags per discipline;
w=2 rows carry the degenerate-corner caveat throughout.*

**Prime bands (p_min discipline, exact lists).** n=16: [17, 97, 113, 193, 241, 257] (6 primes;
the p <= n^2/4 = 64 gas band is {17} alone — the corpus's measured n=16 w=3 gas cell). n=32 full
enumeration (m=6, 8): [97, 193, 257, 353(, 449)] (4–5 primes; p_min = 97). n=32 z=0 MITM
(m=12, 16): [97, 193, 257, 353, 449, 577] (6 primes). MITM z=0 counts reproduce
`sieber_richter_measurements.md` §3 exactly (m=12: 272/48/0/16/0/16 block-free; m=16: 480/128/0;
w=5: G(0)=6=Λ₀ at every prime).

---

## 0. Verdict

1. **The object is canonical and its algebra is now theorem-level** (§1–§3): explicit carry
   polynomial, section-independence, a coordinate-wise redundancy criterion (the circle-domain
   lesson has an exact analogue here, settled), and the height cap making the Witt tower exact at
   depth k* ≈ φ(n)·log(2m)/log p.
2. **Two new measured laws** (§4): the level-2 gas has its own extinction curve, far below the
   level-1 gas (dead by ~2·p_min at w >= 3, vs ~n²/4); the depth profile is {1, 2} with **no
   v >= 3 anywhere at w >= 3** (~50k slots). Pairs spend all their p-adic information by level 2.
3. **The collective hope is refuted at level 2** (§5–§6): the carry cloud on gas fibres is
   injective and **algebraically counting-generic** — its rank deficiencies match an *exact*
   equivariance-only null monomial-for-monomial. The difficulty reappears as carry-spread,
   the precise mirror of the fold's lift-multiplicity failure. No fifth-source inequality here.

## 1. The object [THM]

`n = 2^v`, `p ≡ 1 (mod n)`, `μ_n ⊂ F_p^×` with fixed generator coordinates (one cached generator
per (n,p) — the `mu_list` bug lesson respected). Teichmüller lift `τ(a) = a^p mod p²` (verified:
fixed by `x → x^p`, `τ(a)^n = 1`, `τ ≡ a mod p`; V1). Level-2 syndrome
`P2_j(M) = Σ_{a∈M} τ(a)^j mod p²` — **choice-free** — and the **Witt carry**

```
    dE_j(M) = (P2_j(M) − τ(z_j))/p  mod p ,      z_j = P2_j mod p .
```

**Carry formula [THM, verified V2].**
`dE_j(M) = −C_p(â^j : a ∈ M) mod p`, where `C_p(x_1..x_m) = [(Σx_i)^p − Σx_i^p]/p ∈ Z[x]`
(integral, symmetric, homogeneous of degree p), independent of the integer lifts â. Equivalently
`dE_j = δ(P_j) mod p` for the p-derivation `δ(x) = (x − x^p)/p` attached to the **identity**
Frobenius lift on Z_p: members are δ-constants (`δτ = 0`), and the carry is exactly the
**Witt addition 2-cocycle** of `0 → F_p → Z/p² → F_p → 0` evaluated on the member sum. The level-2
syndrome is E_w valued in W_1(F_p); the carry is the failure of additivity of the Teichmüller
section. Note the collectivity is built in: E_w is additive over members, `dE` is not — `C_p`
couples all members.

**Canonicity [THM, verified V3].** Fibre-relative carries are section-independent: replacing the
Teichmüller section by the naive one shifts `dE_j` by the fibre-constant `ẑ_j·q_p(ẑ_j)` (Fermat
quotient). All spread/separation statistics below are canonical. Newton (p > w) identifies (E,dE)
fibres with mod-p² locator-top-coefficient fibres; the Z/p^k tower interpolates to char-0 classes.

**Dilation equivariance [THM, verified V5 everywhere].** On z = 0: `dE_j(cM) = c^j dE_j(M)`
(exact in Z_p since P_j(cM) = τ(c)^j P_j(M)). General z picks up a Fermat-quotient twist
`+ j c^j q_p(c) z_j` [DERIV, untested]. So a z=0 carry cloud is a union of Λ_bf/n
**twisted-orbit curves** `{(c d_1, c² d_2, …)}` — symmetry structure to be quotiented before any
uniformity claim (the orbit-quantisation lesson).

## 2. The redundancy theorem — the circle-domain lesson settled [THM]

For a same-fibre pair with difference D, `dE_j(M) − dE_j(M') = F_j(D)/p mod p` in Z_p (the τ(z_j)
cancels). Hence the **coordinate-wise criterion** (asserted on 513 exhaustive pairs, V4):

> `dE_j(M) = dE_j(M')` ⟺ `F_j(D) = 0` in char 0, **or** `v_p(F_j(D)) ≥ 2`.

And the structured freeness: on `n = 2^v`, `F_1(D) = 0` char-0 ⟺ `f_D(e + n/2) = f_D(e)`
(antipodal **symmetry**; basis {ζ^e}_{e<n/2} with ζ^{e+n/2} = −ζ^e) ⟹ `F_j(D) = 0` char-0 for
**every odd j** (factor `1 + (−1)^j`). So **on the antipodally-symmetric difference locus the
entire odd half of the carry is determined by z** — exactly the circle-domain phenomenon
(conjugate frequencies free on integral vectors), here on the jet axis. Full-vector freeness
⟺ char-0 collision ⟺ block-constant difference (Claim A) — impossible block-free. Summary:
no wholesale freeness; exactly half free on one structured locus; injective elsewhere (measured, §4).

## 3. Height cap and tower exactness [DERIV, verified]

Every conjugate of `F_j(D)` has absolute value ≤ 2m, so `0 ≠ F_j` ⟹
`v_p(F_j) ≤ v_p(N F_j) ≤ φ(n)·log(2m)/log p = k*`. At depth k*+1 the tower is exact: fibres are
char-0 classes. In the band k* = 8–13; measured max v = 3 (w=2 corner only), = 2 at w ≥ 3 —
**pairs spend everything by level 2**, with 4–10× the slack the upstream depth inequality showed.
The tower is a genuine new descent axis — Z/p^{k*} → Z/p, distinct from the fold tower — and,
unlike the fold, it *sees* the gas (every separation below; the fold is provably blind).

## 4. Measurements

**(a) Separation (joint (E,dE) vs char-0 classes).** At w ≥ 3, the carry separates **every**
block-free accident in **every** cell — n=16 all (w,m) at 6 primes including p_min = 17; n=32
full enumeration m ∈ {6,8}, w ∈ {3,4}; n=32 z=0 m ∈ {12,16} — with **one exception cell**:
`n=32, w=3, m=8, p=97 = p_min`: 16 exception pairs, **all** with depth profile `(char0, v=2,
char0)` — an antipodally symmetric difference (odd coordinates free, §2) plus a single depth-2
accident at j=2, short sector — **extinct by p = 193**. At the z=0 gas peak the carry map is
injective on block-free members everywhere: 480/480 (m=16, p=97), 272/272, 128/128, 48/48, 32/32.
Largest joint fibre = largest char-0 class in every w ≥ 3 cell (the condensate; e.g. 28 = C(8,2)
block-unions at m=8).

**(w=2 ⚠ continuity, degenerate corner).** Massive level-2 gas: n=32, m=12, z=0, p=97: 21520
block-free members → 7857 distinct carries (×2.7 crush only), 5681 inseparable groups; decays
817 → 273 → 96 → 0 by p=449. n=16, p=17: 48–160 exceptions per cell. All 13 `v ≥ 3` events in
the whole dataset are w=2 at the band floor. Never challenge-regime evidence.

**(b) Carry-spread.** Deviations from uniform are **exhaustively symmetry-explained**: (i)
odd-coordinate pair collisions = symmetric-difference pairs (§2) — e.g. the three identical
short-sector fibres at (32,3,8,97) (dilation images, z = (0,·,0)): 91/378 pairs share dE_1
against birthday 3.9; (ii) dilation orbits at z=0 — the p=353/577 surviving z=0 gas is exactly
the antipodal-invariant single-orbit family with `dE_odd ≡ 0` (affine dim 1, self-redundant);
a w=4 orbit with `dE_2 = dE_4 = 0` mirrors it; (iii) depth-2 accident clustering at p=97 only.
Bulk-sector control fibres (all z_j ≠ 0): 26/26 distinct, full affine dimension, near-uniform
per-coordinate stats. Flagged only: sub-birthday repulsion in the free odd coordinates at the
m=16 peak (992 vs 1185 expected) — same family as the standing repulsion anomaly, conditional
null pending, do not lean.

**(c) Depth profile.** 53,711 sampled colliding pairs, ~130k coordinate slots: at w ≥ 3,
`v ∈ {1,2}` only; v=2 rate 1–3% of slots at p=97 (68/6000 at n32w3m8; 52–55/6000 at z=0 gas
cells), 0 by p = 257–353; **no v ≥ 3 in ~50k w≥3 slots** — consistent with counting-generic
second carries (expected v=3 count < 1). The upstream flat-1 law (1046/1046, measured at
p ≥ 257) is the p ≳ 350 law; below it, jumps exist and track ~1/p. **Level-2 extinction
(~2·p_min) is far below level-1 extinction (~n²/4): each tower level has its own, much faster,
extinction curve.**

## 5. The syzygy test — the decisive negative [MEASURED, exact null]

The only stratum-level bound the carry could yield needs **carry confinement**: a polynomial
relation of Λ-independent degree satisfied by all attained carries of a fibre. Direct test at the
gas peak (n=32, w=3, z=0, p=97): monomial-vanishing rank of the carry cloud, degrees D ≤ 8,
against the **exact** equivariance null (each twisted orbit imposes ≤ 1 condition per isobaric
class k = a + 2b + 3c; predicted deficiency `Σ_k max(0, dim V_k − #orbits)`):

| cloud | orbits | D=5 | D=6 | D=7 | D=8 |
|---|---|---|---|---|---|
| m=12, axis-excluded, measured | 8 | 0 | 0 | **10** | **31** |
| equivariance-only prediction | 8 | 0 | 0 | **10** | **31** |
| m=16, measured | 15 | 0 | 0 | 0 | 0 |
| prediction | 15 | 0 | 0 | 0 | 0 |

**Monomial-for-monomial agreement. There is no algebraic relation beyond the symmetry through
degree 8.** (The full m=12 cloud's small excess over the 9-orbit prediction is the degenerate
16-point axis orbit; the clean 8-orbit test is exact.) The carry cloud is counting-generic —
the counting-generic diagnosis makes another successful out-of-sample prediction, now one Witt
level up.

## 6. The collective question, confronted

**What would be worth log n.** A fibre-uniform syndrome syzygy — one confinement relation per
tower level, i.e. one honest log p of *stratum-level* capacity per level, with ~log n levels
norm-affordable (k* = Θ(n/log p) ≫ log n) — would move the heights threshold from
`(4/γ)(1+½log₂n)` toward the entropy line `H/γ`. That is the exact shape of the missing factor.

**Why it is measured absent.** Injectivity makes #attained carries = Λ_bf identically, so
bounding the cloud IS bounding the fibre — circular unless confinement exists; §5 measures it
absent at level 2. Per-pair, the tower cannot help either: the only provable forcing is v ≥ 1
(v ≥ 2 is measured false for p ≳ 350 and ~2% below), so level 2 adds no per-pair strength to the
heights [THM] — the per-pair budget is *spent at level 2*, and levels ≥ 3 are inert for pairs.

**The fold failure mode, conceded.** The fold died because lift multiplicity matched the counting
heuristic; the tower's difficulty reappears as carry-spread — the same disease in mirror image
(refinement without rigidity), even though the tower, unlike the fold, sees the gas. One genuine
structural interlock found: the only w ≥ 3 level-2 exceptions are **flip-recursion rung-1
objects** — antipodally symmetric differences whose folded difference has a depth-2 accident —
i.e. Witt depth on the even coordinate = level-1 accident of the folded problem: the two descent
axes compose, and level-2 exceptions live on their intersection.

**Not a moment method.** Fixed z, valuation-graded, no `Σ_z G(z)^k`, no averaging over z or p;
the counting it would need is the dimension of the cloud's ideal — linear algebra, not moments.
The impossibility it actually hits is the older ban: **reformulation without an attached
inequality** — and at level 2 that is, measurably, what it is.

**Kill/revive conditions.** Killed at level 2 by: deficiency = prediction (found), no v ≥ 3
(found), exceptions extinct by ~2·p_min (found). Would revive: excess deficiency at level 3
(mod-p³ carries on the same cells), any v ≥ 3 at w ≥ 3, or exceptions surviving deep into the
band at larger n (n=64 gas cells untested at level 2).

## 7. Filter and ROOT

F1: tower capacity is γ-independent, so the axis formally survives the endpoint — but its
provable strength is a constant, not log n, and with confinement absent there is no collective
strength to test (fails-by-vacuity). F2: **passes** (carry degree jp; no equidistribution route).
F3: **fails** (no new inequality attaches). ROOT: passes formally — the carry is strictly
beyond-rank-1 information (separates what level 1 conflates), and the k* tower levels are the
𝔭-adic-graded replacement of the lost φ(n) Galois conjugates: complete splitting makes
δ(x) = (x−x^p)/p untwisted (recovery by depth, not by twist). But what it recovers at stratum
level is counting-generic: **it sees beyond the shadow without seeing structure.**

## 8. Literature

**[VERIFIED at source]** Dogra–Pandit, *A Buium–Coleman bound for the Mordell–Lang conjecture*
(arXiv 2504.10155v2; fetched, text-extracted, §2 read): `δ(x) = (σ(x)−x^p)/p` on Z_p^nr; first
p-jet space `Y¹(B) = Y(W₁(B))` (Bertapelle–Previato–Saha functor-of-points); Buium [Bui96,
Prop 1.10]: X¹₀ **affine** for smooth proper curves of genus > 1; `#(B ∩ X¹₀) ≤
p^{2g}3^g[p(2g−2)+6g]g!` [Bui96, p.357]; torsion bound `p^{3g+r}3^g[p(2g−2)+6g]g!`. **Buium's
collective inequality is affine-jet ∩ proper-abelian-part = finite.** Our situation is its split
degeneration: σ = id (complete splitting — THE ROOT), members are δ-constants, and the variety is
a linear flat in a torus — already affine, jet an extension by G_a via the Witt cocycle, **no
proper part**. The jet *object* transfers; the jet *inequality source* is structurally
unavailable. Consistent [search-level, not fetched-and-read]: Miller–Morrow (arXiv 2510.00336)
need ample cotangent bundle for the higher-dimensional version; δ-rings/prisms (Joyal;
Bhatt–Scholze) confirm the p-derivation formalism is standard.

## 9. Ledger

| claim | tag |
|---|---|
| τ(a) = a^p mod p²; carry formula dE_j = −C_p mod p, lift-independent; dE = δ(P_j); Witt-cocycle reading | **[THM + verified V1–V2]** |
| section-independence of fibre-relative carries (shift = ẑ q_p(ẑ)) | **[THM + verified V3]** |
| pair criterion: equal carry ⟺ char-0 zero or v ≥ 2 | **[THM + 513 pairs asserted V4]** |
| antipodal symmetry ⟺ F_1 = 0 char-0 ⟹ all odd F_j = 0 char-0 (odd half of carry free on that locus) | **[THM]** |
| z=0 equivariance dE_j(cM) = c^j dE_j(M) | **[THM + verified V5 all cells]**; general-z Fermat-quotient twist **[DERIV, untested]** |
| height cap v_p(F_j) ≤ k* = φ(n)log(2m)/log p; tower exact at k*+1 | **[DERIV + verified: max v = 3 ≪ k* = 8–13]** |
| level-2 separation at w ≥ 3 everywhere except 16 pairs at (32,3,8,97), profile (c,2,c), extinct by p=193; z=0 injective incl. 480/480 | **[MEASURED, bands recorded]** |
| w=2 level-2 gas massive, decaying, extinct by p=449; all v≥3 events are w=2 band-floor | **[MEASURED, ⚠ degenerate corner]** |
| depth profile w ≥ 3: v ∈ {1,2}; v=2 → 0 by p≈257–353; no v ≥ 3 in ~50k slots; flat-1 is the p ≳ 350 law | **[MEASURED]** |
| carry-spread deficiency = equivariance-only prediction, monomial-for-monomial (10/10, 31/31; 0/0); cloud counting-generic | **[MEASURED, exact null]** |
| level-2 exceptions are flip-recursion rung-1 objects (fold × Witt interlock) | **[MEASURED + DERIV]** |
| odd-coordinate sub-birthday repulsion at m=16 peak | **[MEASURED, flagged; conditional null pending]** |
| Buium mechanism & bound; affine ∩ proper unavailable for flats in tori | **[VERIFIED at source: Dogra–Pandit 2504.10155v2]**; Miller–Morrow, δ-rings **[search-level]** |
| collective carry confinement at level 2 | **[REFUTED by measurement]** |

## 10. Follow-ups, ranked

1. **Level-3 rank test** (mod-p³ carries) on the same gas cells + the n=64 z=0 gas (m=6,
   p ∈ {193, 257, 449}) — the only measurement that could revive the axis.
2. **Prove the v=1 law for p > Cn** (equivalently: level-2 exactness of the block-free stratum
   above ~2·p_min). Candidate route: the (c,2,c) exceptions are rung-1 objects, so a norm
   argument on the *folded* difference at modulus p² may close them — the fold × Witt interlock
   as a theorem, and a hardening of §2 into a clean exactness statement.
3. Formalise the interlock generally: does spending carry levels on folded rungs commute with the
   flip recursion, and does it buy anything in the norm-per-rung constant? (Speculative; bounded.)
4. Fold the odd-coordinate repulsion into the standing conditional-null re-check.
