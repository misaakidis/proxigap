# Jo 2026/1432 — full-text audit (PDF obtained) and what it means for our C1 route

*2026-07-23. The blocked PDF was provided by the user and read in full (18 pp; text at
`scratchpad/jo1432.txt`). This supersedes the abstract-level `concurrent_jo_1432_readthrough.md`
on every point where the two differ. Author: Sunghyeon Jo (Georgia Tech), July 2026. Tags per
`RESEARCH_METHODOLOGY.md` §3; now `[VERIFIED source]` for the content below.*

## 0. Front-loaded verdict

**Jo's paper NAMES our exact contribution as its stated main open problem, and confirms the
general-method barrier is exactly the one our arithmetic is built to cross — but its engine
(shortening) CANNOT be borrowed to get there; it must be REPLACED by a structure-preserving
reduction (the fold), which is the refined, still-open C1 lead.** Two corrections to prior notes:
the earlier "borrow Jo's O(K⁶) engine × norm-rigidity" is **wrong in mechanism** (§3); and the
positioning is **stronger than we had** (§2).

## 1. What Jo actually proves `[VERIFIED source]`

- **Thm 1.1.** Fix `r≥2, h≥1`. For `L⊆F` of size `n=rK`, `C=RS_{<K}(F,L)`, at the `h`-th integer
  budget above the exact Johnson boundary `E=⌊n−√(n(K−1))⌋+h`: every affine line has
  `B_C(E)=O_{r,h}(K⁶)` bad parameters, so `ε_mca=O_{r,h}(K⁶/q)`. **Uniform over field and
  evaluation set** (arbitrary `L`), relative-radius gain `O(1/n)`.
- **Two mechanisms.** (a) **Agreement-set shortening** (§3) — the asymptotic engine near Johnson;
  (b) an **MDS circuit-incidence bound** (§4) — explicit/non-asymptotic, exact when few agreements
  are required, but *exponential in K near Johnson at fixed rate*, so (a) is essential there.
- **Application (§5).** A single prime `Q<2²⁵⁶`, `K=2¹⁸`, meets `2⁻¹²⁸` at the first post-Johnson
  budget at rates 1/2,1/4,1/8,1/16 (and the 2nd budget at 1/8); plus four exact length-64
  smooth-domain thresholds (safe budget then unsafe). Smooth domains appear only as *instances of
  arbitrary L* — no smooth-specific theorem.

## 2. THE POSITIONING GIFT — Jo states our problem as his open problem `[VERIFIED source]`

Jo §5.4, verbatim in substance: *"The main unresolved problem is asymptotic: obtain a **positive
constant relative improvement beyond Johnson for Reed–Solomon codes on a prescribed smooth
subgroup** while keeping the bad-parameter count sufficiently small. Shortening `Θ(n)` coordinates
incurs an **exponential transfer factor** in general, whereas fixed shortening moves the relative
radius by only `O(1/n)`. **Progress therefore requires new structural information about agreement
sets on smooth domains.**"**

This is the strongest possible external framing for our contribution:
- Our covered strip is **exactly** "a positive constant (constant-width) relative improvement past
  Johnson on a prescribed smooth subgroup, bad-count `= Λ₀` small" — the object T1/T4 deliver.
- Jo independently confirms the **general-`L` barrier** is the `Θ(n)`-shortening exponential
  transfer — i.e. our "arithmetic surplus above the general-method O(1/n) boundary" is *his*
  boundary, not just our claim.
- Jo says progress needs "**new structural information about agreement sets on smooth domains**" —
  which is precisely what norm-rigidity (T1) and the `f=ord_n(p)` delineation (T3) ARE.

**Paper consequence.** Cite Jo 1432 §5.4 as the statement of the open problem; our theorems are a
(conditional-on-C1) answer to it for the fold sector and an unconditional answer for the low-degree
sector. Do NOT claim "first past-Johnson MCA" (Jo/Hab25/Cho26 own the O(1/n) boundary); claim the
constant-width smooth-subgroup surplus Jo names as open.

## 3. THE C1-ROUTE CORRECTION — replace shortening, don't borrow it `[VERIFIED source + DERIV]`

The engine's `h`-dependence is now explicit and confirms the earlier probe's obstruction *and*
corrects the "borrow" framing:
- **Shortening scaling (derived, matches Jo §5.4).** To move `h` steps above Johnson below the
  shortened code's own Johnson boundary needs `t=Θ(h)` shortening coordinates; the double-counting
  transfer factor `C(n,t)/C(T,t) ≈ r^{t/2} = r^{Θ(h)}`. **Constant for fixed `h` (→ the `O_{r,h}`
  constant); EXPONENTIAL in `n` at `h=Θ(n)`.** So Jo's engine is *provably* useless at constant
  width — for any `L`, including smooth ones. `[DERIV, = Jo's own stated barrier]`
- **Why "× norm-rigidity" was the wrong picture.** Shortening `μ_n` on `t` points yields an
  evaluation set that is **no longer a subgroup** (`μ_n∖{t pts} ≠ μ_{n−t}`) — shortening
  **destroys** exactly the arithmetic norm-rigidity needs. So Jo's engine and our tool are
  *incompatible*, not composable. The borrow candidate is retracted. `[DERIV]`
- **The refined lead — fold-as-structure-preserving-shortening `[HEURISTIC]`.** Our decimation
  `μ_n→μ_{n/2}` (the FRI fold) is a reduction that, unlike shortening, **preserves the subgroup
  structure** and is exactly what norm-rigidity controls (`log p` per fold, T1). The precise open
  question C1's fold sector now becomes: **can the fold substitute for Jo's shortening as the
  "move below Johnson" reduction, with the per-fold transfer controlled by norm-rigidity instead of
  the exponential combinatorial `C(n,t)/C(T,t)`?** This is literally the "new structural information
  about agreement sets on smooth domains" Jo calls for. UNRESOLVED, and it faces the known gap
  (`jo_degree_count_route.md`): norm-rigidity currently reaches only `Λ₀` (fixed-word slice), a
  negligible part of `|Γ|=N̄`; the fold-transfer would have to control the full `|Γ|`.

## 4. Related-work harvest (for the paper) `[VERIFIED source]`

Jo cites: [BCIKS20] proximity gaps; [ACFY25] introduced MCA; [BCHKS25] the below-Johnson
deterministic estimate (his engine's input); [Hab25] reaches the strict boundary from below
(independent); [Cho26] contemporaneous, same fixed-support-ownership fact; [GG25,GGSW26]
near-capacity for **random/subspace-design** codes — *explicitly do NOT apply to a prescribed
smooth multiplicative subgroup*; [CS25,KKH26] up-to-capacity obstructed in general, *including for
smooth prime-field families*; [DMP21] MDS-coset weight distributions. Our lane (worst-case
constant-width on smooth `μ_n`) is disjoint from all of these — [GGSW26] is random-domain, the
obstructions [CS25,KKH26] are the very walls our arithmetic is claimed to thread.

## 5. Ledger
| claim | tag |
|---|---|
| Jo Thm 1.1: `O_{r,h}(K⁶)` bad params at Johnson+`h`, arbitrary `L`, `O(1/n)` radius | [VERIFIED source] |
| engine = agreement-set shortening (§3) + MDS circuit bound (§4); shortening essential near Johnson | [VERIFIED source] |
| shortening `t=Θ(h)`, transfer `r^{Θ(h)}`, exponential at `h=Θ(n)` | [DERIV = Jo §5.4] |
| shortening destroys the subgroup structure → NOT composable with norm-rigidity; "borrow" retracted | [DERIV] |
| Jo §5.4 states our exact target (constant-width, smooth subgroup, small bad-count) as THE open problem, needing structural info on smooth-domain agreement sets | [VERIFIED source] |
| refined C1 lead: fold (structure-preserving) replaces shortening, norm-rigidity controls per-fold transfer; must reach full `|Γ|` not just `Λ₀` | [HEURISTIC] |
| smooth domains carry no Jo-specific theorem (appear only as instances of arbitrary `L`) | [VERIFIED source] |
