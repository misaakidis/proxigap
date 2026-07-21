# (R★) as the rank-1 shadow of nondegenerate unit-equation counting

*2026-07-21, inequality-scout session. Develops and stress-tests the framing: **(R★) is the
rank-1 shadow of nondegenerate-unit-equation counting, with block-free = nondegenerate.**
Companion to `THE_ROOT.md` (the rank collapse), `what_the_blocks_are.md` (the blocks),
`RESIDUE_FINAL_FORM.md` (the statement). Lit sweep #31
(`lit_sweep31_unit_eq_subspace_RS_condenser.md`) arrived mid-session and is folded into
§§3.4, 5. Verdict up front: the correspondence is **exact at system level** (proved below),
the char-0 nondegenerate count is **zero** (not merely finite), the recorded impossibilities
**do not bar** block-freeness-consumed-as-algebra, and the framing **names** the missing
inequality without supplying it — it currently fails filter condition 3. Sweep #31 confirms
the naming is correct at theorem level (the char-p counting theorems switch off at exactly the
trivial-Frobenius clause, §3.4) and that the split quantitative question is **unposed, not
refuted**. Output: (i) a scope-level audit finding, (ii) the missing theorem stated precisely
and now externally calibrated, (iii) one new derived necessary condition (§4.1, the
disjoint-accident bound), (iv) four remaining self-contained external questions (three of the
original six were answered by sweep #31).*

---

## 1. The correspondence, made exact (work item 1)

Setting: `n = 2^v`, `ζ` a primitive `n`-th root of unity in char 0; `w = γn`;
`d₀` = least power of 2 exceeding `w`; `B = n/d₀`. Exponent coordinates `μ_n ≅ ℤ/n`;
block `r` = residue class `r mod B` = a `μ_{d₀}`-coset (`what_the_blocks_are.md` §1,
[VERIFIED there]). For `δ : ℤ/n → ℤ` write `f_δ(X) = Σ_i δ(i) X^i ∈ ℤ[X]`, `deg < n`.

### 1.1 [DERIV] The char-0 system forces exactly the block lattice

**Claim A.** For `δ : ℤ/n → ℤ`, the following are equivalent:
(i) `Σ_i δ(i) ζ^{ij} = 0` for all `j = 1, …, w`;
(ii) `(X^n − 1)/(X^B − 1)` divides `f_δ`;
(iii) `δ` is constant on blocks (residue classes mod `B`), i.e. `δ = Σ_r c_r · 1_{block r}`,
`c ∈ ℤ^B`.

*Proof.* (i)⟹(ii): write `j = 2^s · odd`. Then `ζ^j` is a primitive `(n/2^s)`-th root of
unity, with minimal polynomial `Φ_{n/2^s}(X)` over ℚ (all cyclotomic polynomials for 2-power
orders: `Φ_{2^u}(X) = X^{2^{u−1}} + 1`). Since `f_δ ∈ ℤ[X]` and `f_δ(ζ^j) = 0`, we get
`Φ_{n/2^s} | f_δ`. The set of valuations arising is `{s : 2^s ≤ w} = {s : 2^s < d₀}`
(some `j ≤ w` has `v₂(j) = s` iff `2^s ≤ w`). So
`∏_{s : 2^s < d₀} Φ_{n/2^s} | f_δ`. Since `X^n − 1 = ∏_{u=0}^{v} Φ_{2^u}` and
`X^B − 1 = ∏_{2^u ≤ B} Φ_{2^u}`, we have
`∏_{s : 2^s < d₀} Φ_{n/2^s} = ∏_{2^u > B} Φ_{2^u} = (X^n − 1)/(X^B − 1)`, of degree `n − B`.
(ii)⟹(iii): `(X^n−1)/(X^B−1) = 1 + X^B + X^{2B} + ⋯ + X^{n−B}`, so `f_δ = c(X)·(1 + X^B + ⋯)`
with `deg c ≤ B − 1`; the coefficient of `X^i` is then exactly `c_{i mod B}`.
(iii)⟹(i): the sum over a block of `ζ^{ij}` is `ζ^{rj}·(ζ^{Bj·d₀} − 1)/(ζ^{Bj} − 1) = 0`
for every `j` with `d₀ ∤ j`, in particular all `1 ≤ j ≤ w < d₀`. ∎

Three corollaries, each already in the corpus separately, now visibly one fact:

- **[DERIV, = corpus THM]** Char-0 collisions are exactly `μ_{d₀}`-coset exchanges (apply
  Claim A to `δ = 1_M − 1_{M'}`, plus `j = 0` i.e. `|M| = |M'|`, forcing `Σ_r c_r = 0` with
  `c_r ∈ {−1,0,1}`). This re-derives `Proxigap/CharZeroGeneral.lean`.
- **[DERIV, = core-invisibility + converse]** A *subset* `S ⊆ μ_n` has `p_j(S) = 0` for all
  `1 ≤ j ≤ w` **iff** `S` is a union of full blocks (Claim A with `δ = 1_S ∈ {0,1}`:
  `c_r ∈ {0,1}`).
- **[DERIV]** In char 0 the window `{1,…,w}` is **equivalent to its power-of-2 subsystem**
  `{1, 2, 4, …, 2^{⌊log₂ w⌋}}`: constraint `j` forces only `Φ_{n/2^{v₂(j)}}`, already forced
  by `j' = 2^{v₂(j)} ≤ j`. So of the `w` constraints, only `⌊log₂ w⌋ + 1` carry char-0
  rigidity; the other `w − O(log w)` are char-0 redundant and bite **only** mod `p`. The
  rank collapse of `THE_ROOT.md` §1 is thereby quantified per constraint: char 0 extracts
  `n − B` integer conditions from `log₂ d₀` constraints and *nothing* from the rest; mod `p`
  every constraint contributes rank 1.

### 1.2 [DERIV] Level 2 (Lam–Leung) vs level d₀ (blocks): single equation vs system

For a **single** constraint `j` with `v₂(j) = s`, Claim A's argument gives only
`Φ_{n/2^s} | f_δ`, i.e. (by the same coefficient-matching, one cyclotomic at a time):
the multiset `{ij}` decomposes into **antipodal pairs at scale `n/2^{s+1}`** — for `j` odd,
exactly the μ₂-coset (antipodal-pair) decomposition that Lam–Leung gives for 2-power `n`.
(For 2-power `n` this is elementary and derived here directly; the general Lam–Leung
statement — vanishing sums of `n`-th roots are ℕ-combinations of prime-order coset sums —
is [RECALLED-shape] and **not load-bearing anywhere below**.)

So the exact relation asked for in the work item is:

> **The Lam–Leung lattice (level 2) is the degeneracy lattice of ONE odd constraint; the
> block lattice (level `d₀`) is the degeneracy lattice of the SYSTEM `j = 1..w`.** The
> promotion `2 → d₀` is the intersection over the window: an antipodal pair
> `ζ^a − (−ζ^a)` vanishes in constraint `j` iff `j` is odd (the pair contributes
> `ζ^{aj}(1 − (−1)^j)`), so it survives no even constraint; intersecting over
> `j = 1, 2, 4, …` forces depth `log₂ d₀` of the 2-adic filtration, and the simultaneous
> lattice is `μ_{d₀}`-cosets — Claim A.

**Where `d₀` sits / monotonicity.** The system lattice depends on `w` only through `d₀(w)`,
a step function jumping exactly at powers of 2. Within a window `d₀/2 ≤ w < d₀`, adding a
constraint refines fibres (the corpus's monotonicity theorem `Λ_max(m,w+1) ≤ Λ_max(m,w)`)
**without changing the char-0 degeneracy lattice** — pure mod-`p` information; at `w = 2^s`
the lattice itself coarsens and `Λ₀ = C(B, m/d₀)` drops. Monotonicity in `w` is thus the
combinatorial trace of the 2-adic filtration.

### 1.3 [DERIV] Block-free = system-nondegenerate — exact, with one asymmetry

Unit-equation language: a solution of `Σ a_i x_i = 0` is *degenerate* if some proper subsum
vanishes. Transplant to our system: call a sub-configuration of the collision datum
`δ = 1_A − 1_B` (`A = M∖M'`, `B = M'∖M`) *system-vanishing* if its `w` syndromes all vanish.

**Claim B.** A `{−1,0,1}`-valued sub-configuration `δ'` of `δ` is system-vanishing (char 0)
**iff** `δ'` = (union of full blocks in `A`, signed +) − (union of full blocks in `B`,
signed −). *Proof:* Claim A applied to `δ'`: block-constant with values in `{−1,0,1}`, and
`supp(δ'⁺) ⊆ A`, `supp(δ'⁻) ⊆ B`. ∎

Hence, for `M, M'` **both** drawn from the block-free stratum:

> **Every collision pair between block-free configurations is system-nondegenerate: the
> collision sum admits NO vanishing subsum of coset type — in fact no vanishing subsum at
> all** (Claim B leaves nothing below level `d₀`).

The correspondence is exact **at system level**, with two honest caveats:

1. **Asymmetry of hypotheses.** Block-freeness is a property of `M`; nondegeneracy is a
   property of the pair. Block-freeness of the counted configurations ⟹ pairwise
   nondegeneracy, but not conversely: `M ⊇ block C` with `C ∩ M' ≠ ∅, C ⊄ M∖M'` gives a
   nondegenerate pair with non-block-free `M`. So **(R★)'s hypothesis is strictly stronger
   than ESS-nondegeneracy of pairs** — the missing theorem may assume more than its
   char-0 template does. (Direction of comfort, not a break.)
2. **One-sided suffices in char 0.** If only `M` is block-free and `E_w(M) = E_w(M')` in
   char 0, Claim A gives `c_r ∈ {−1,0,1}` with no `+1` allowed (a `+1` block sits inside
   `M`); `Σ c_r = 0` then kills the `−1`s too, so `M = M'`. Char-0 rigidity needs
   block-freeness on one side only.

**Verdict (item 1): the correspondence is EXACT**, provided "nondegenerate" is read at
system level (the `w`-window lattice, level `d₀`), not per-equation (Lam–Leung level 2).
The apparent 2-vs-`d₀` mismatch is resolved: they are the same lattice construction run on
one equation vs. on the window, and `d₀` is precisely the 2-adic depth of the window.

---

## 2. Audit: did any capped route consume block-freeness? (work item 2)

Checked against `RESIDUE_FINAL_FORM.md` §3 and `THE_ROOT.md` §5, statement by statement.

| impossibility | proved for | uses block-freeness? | survives restriction to block-free stratum? |
|---|---|---|---|
| GV = Johnson (distance-only bounds false past Johnson) | abstract `(n, m, 2(w+1))` codes | no | **yes** — see below |
| interpolation cap at Johnson (GS parameter balance) | full fibre, agreement-only encoding | no | yes as stated; silent on block-free-consuming interpolation |
| variety cap at `m = 4` (dim `Θ(n)`, degree `w!`) | full variety `V_{m,w}` | no | **yes** — block-free is a dense open condition (complement of ∪ closed divisibility loci), same dimension |
| lattice fatness (`3^{(1−γ)n}` attained) | full box `{−1,0,1}^n` | no | **yes** — the attaining family is generic; block-constant points are a `3^B`-sized sliver of it |
| moment extremality | fibre-size profiles | no | yes — orthogonal to configuration structure |
| entropy direction / IT chain rules | information profile of `E_w` | no | yes — restriction changes the profile by `exp(−Θ(n))` |
| degree/capacity dichotomy (Weil over `μ_n`) | constraint side | no | yes |

**[DERIV] Why the measure-theoretic ones all survive.** Block-freeness has **zero rate
content**: the probability that a uniform `m`-set (constant `μ = m/n`) contains a full block
is `≤ B·C(n−d₀, m−d₀)/C(n,m) = B·exp(−Θ(d₀)) = exp(−Θ(γn))` — exponentially small even at
`γ ≍ 1/log n` (`d₀ ≈ 2n/log n`). So restricting any ambient space (code space, box, variety)
to the block-free part changes log-cardinalities by `o(1)` per coordinate, and every
extremal/witness family above, being generic in its ambient, intersects the block-free part
at essentially full size. (Consistent with [MEASURED] 99.7% block-free.)

**Scope-level finding (the useful output):**

> **[DERIV] The recorded impossibilities bar block-freeness-as-measure, not
> block-freeness-as-algebra.** Every capped route was proved for the unrestricted statement,
> and each cap survives when block-freeness enters merely as a support restriction (because
> the stratum is the `1 − e^{−Θ(γn)}` bulk). **None of the recorded impossibilities bars an
> argument that consumes the algebraic form of the hypothesis** — coprimality of `σ_M` with
> every binomial `X^{d₀} − c` — **coupled to the syndrome structure.** The witnesses that
> power the impossibilities (abstract codes, generic box points, moment profiles) carry no
> `E_w` algebra at all, so they cannot obstruct an argument in which the missing "third
> encoding" (`RESIDUE_FINAL_FORM.md` §3) uses non-divisibility as an algebraic input.

Nothing partially kills the direction: **no recorded impossibility survives as a bar against
algebra-consuming arguments.** But the converse discipline also holds: since block-freeness
is measure-free, any candidate that uses it only to shrink a count by its probability gains
`exp(−Θ(γn))` — which **fails filter condition 1** (that saving is `Θ(γn)` bits, dying at
`γ → 1/log p`). Block-freeness must be spent as algebra or not at all.

---

## 3. The missing theorem, stated precisely (work item 3)

### 3.1 The statement

> **(R★-ESS) [MISSING — the rank-1 nondegenerate count].** Let `n = 2^v`, `p ≡ 1 (mod n)`,
> `μ_n ≤ 𝔽_p^×`, `w = γn` with `γ ≍ 1/log n`, `d₀` = least 2-power `> w`. For every `m ≤ n`
> and every `z ∈ 𝔽_p^w`:
> ```
>   #{ (x_1, …, x_m) distinct ∈ μ_n, up to order :
>        Σ_i x_i^j = z_j (j = 1..w),
>        {x_1,…,x_m} contains no full μ_{d₀}-coset }   ≤   poly(n),
> ```
> **uniformly in `m` and in `z`.**

Equivalent difference form (coefficients ±1, inhomogeneity eliminated): for every block-free
`M₀` in the fibre, the number of `δ : μ_n → {−1,0,1}` with `Σ_i δ(i) i^j = 0` in `𝔽_p`
(`j = 1..w`), `M₀ + δ` a block-free `m`-set, is `≤ poly(n)`.

Dictionary to ESS/Laurent (each row [DERIV] from §1):

| char-0 unit-equation theory | (R★-ESS) |
|---|---|
| solutions `x_i` in a f.g. group `Γ`, rank `r` | `x_i ∈ μ_n ⊂ 𝔽_p^×` — char-0 rank 0, torsion; mod `p` everything is rank ≤ 1 |
| uniformity in coefficients `a_i` | uniformity in `z` (the inhomogeneous data plays the coefficient role) |
| nondegenerate = no vanishing subsum | block-free = no system-vanishing sub-configuration (§1.3, exact) |
| degenerate solutions: infinite families, excluded by hypothesis | coset exchanges: the `Λ₀` family + seed strata, **already discharged** (seed formula) |
| bound `(k+1)^{3(k+1)²}` (Evertse, Acta Arith. 89 (1999)) — # terms only, any char-0 field [VERIFIED at source: sweep #31] | need **poly(n) uniform in `m`** — a stronger uniformity than ESS ever delivers |

### 3.2 Comparison with Target A

Target A (`RESIDUE_FINAL_FORM.md` §3): bound `#(V ∩ H^r)` for absolutely irreducible `V`,
`dim ≥ 2`, uniform in coefficients — [NOT FOUND], and even if found it closes only fixed
`m` (`target_A_is_not_enough.md`: `dim V = Θ(n)` at challenge parameters).

**[DERIV] Relation:** at fixed `m`, (R★-ESS) is *Target A restricted to the
toric-nondegenerate locus* — a formally **weaker** demand per `m` (the degenerate strata,
where the known counterexample families to naive uniform counting live — torsion cosets
contained in `V` — are excluded by hypothesis instead of having to be detected by
irreducibility bookkeeping). Globally it is **stronger**: it demands uniformity in `m`,
which Target A does not attempt and cannot deliver. The *usable* difference is exactly the
hypothesis: **Target A as recorded consumes irreducibility; (R★-ESS) is allowed to consume
nondegeneracy, which is precisely the hypothesis (R★) grants for free and which no recorded
impossibility bars (§2).** In char-0 torsion-point language, (R★-ESS) at fixed `m` is a
*counting* form of toric Manin–Mumford (torsion points on a subvariety off its torsion
cosets — Laurent's theorem qualitatively; Beukers–Smyth/Aliev–Smyth-type bounds
quantitatively for curves [RECALLED — flagged, external Q2]), transplanted to `𝔽_p` with
`p` split, and made uniform in ambient dimension.

Known frontier of (R★-ESS) itself: `m = 4` is **proved** (`Λ_max = O(n²)` uniformly in `p`,
[THM] in corpus — the conic-on-grid bound *is* the `k = 4` instance); the curve-case
literature (García–Voloch, Corvaja–Zannier, Makarychev–Vyugin, KSV) gives fixed-small-`m`
instances; the route through (R7) is recorded **provably vacuous for `m ≥ 5`**. So the
missing content is entirely in the `m`-uniformity.

### 3.3 What 2-power torsion buys beyond generic ESS — and what survives the collapse

**[DERIV] In char 0 it buys everything: the nondegenerate count is 0, not merely finite.**
Generic ESS at rank 0 still has genuinely existing nondegenerate solutions (for composite
`n` with ≥ 2 odd prime factors, sporadic minimal vanishing sums exist — Conway–Jones
[RECALLED-shape, not load-bearing]); the exponential-in-`k` ESS bound is fed by them. At
`n = 2^v` the degeneracy lattice is a **single totally ordered 2-adic chain**, every minimal
vanishing configuration is a coset (§1.1), and Claim A kills every block-free solution
outright — **uniformly in `m`, with no constant at all**. This is strictly better than any
ESS-shaped bound and is the one place in the corpus where `m`-uniformity is *free*.

**What survives the rank collapse: nothing automatic — and that is a sharp statement, not a
mood.** The char-0 mechanism is `φ(n)`-fold Galois redundancy (Claim A uses `f_δ ∈ ℤ[X]` +
minimal polynomials, i.e. all conjugates at once); mod `p` with `p ≡ 1 (n)` every conjugate
condition collapses to the same rank-1 condition (`THE_ROOT.md` §1). The framing therefore
does **not** transfer a bound; it identifies the mod-`p` statement as counting solutions of
a system that has **no char-0 solutions whatsoever** — pure accidents, with no char-0 shadow
to specialise from (this re-derives the Chebotarev-row exclusion from the ESS side).

### 3.4 External calibration — sweep #31 (lit sweep, all rows [VERIFIED at source: sweep #31] by the web agent; we have not read the PDFs)

The sweep hit exactly this framing's literature. Four findings, with their consequences:

1. **Torsion ESS, char 0.** Evertse (Acta Arith. 89 (1999)): nondegenerate solutions of a
   `k`-term unit equation in roots of unity number `≤ (k+1)^{3(k+1)²}`, depending only on
   `k`, any char-0 field (Schlickewei 1996: `2^{4(k+1)!}`). Nothing poly(`n`)-uniform-in-`k`
   for the `μ_n` restriction exists, 2-power or otherwise [NOT FOUND]. **Consequence:**
   this quantifies §3.3's "what 2-power torsion buys": at `n = 2^v` our Claim A replaces
   `(k+1)^{3(k+1)²}` by **0** — but per §4 the char-0 count is irrelevant to (R★) anyway
   (accidents have no char-0 shadow), so the super-exponential `k`-dependence of ESS is
   **not** an inherited obstacle. The framing's char-0 side is strictly cleaner than
   generic ESS and strictly useless mod `p`; both halves are now externally confirmed.

2. **Char-p 2-term counting is vacuous over finite fields — verified derivation.** Voloch
   (JNT 73 (1998), Thm 2): `ax + by = 1` with `(x,y) ∈ G`, `ℚ-rank r`, has
   `≤ p^r(p^r+p−2)/(p−1)` solutions **unless** `(a,b)^n ∈ G` for some `n ≥ 1` ("G-trivial");
   Koymans–Pagano: `31·19^{r+1}`, rank-only, exception `(a,b)^n ∈ G` with `(n,p) = 1`.
   **[DERIV, checked here]** Over `K = 𝔽_p`, every `(a,b)` satisfies
   `(a,b)^{p−1} = (1,1) ∈ G` (identity lies in every subgroup; `p − 1` is coprime to `p`,
   so both exception clauses fire). **The exception clause holds identically over finite
   fields; both counting theorems say nothing there.** Honest caveat: the 2-term case over
   `𝔽_p` is trivially `≤ n` anyway (`x` determines `y`), so nothing quantitative was lost —
   the value of the observation is that **THE_ROOT is now confirmed at theorem level**: the
   char-p counting engine's off-switch is one specific clause, and that clause is exactly
   trivial Frobenius. The framing's prediction ("the exceptional locus is
   Frobenius-degenerate, and our setting is maximally so") was correct in detail.

3. **No subspace/ESS analogue mod p; structure replaces counting; uniform-in-variety
   counting provably impossible in the function-field setting.** Finiteness fails in char
   `p` (`t^{p^k} + (1−t)^{p^k} = 1`); Derksen–Masser replace ESS by Frobenius-descent
   structure and explicitly prove solution-set size **cannot** be bounded uniformly in the
   variety for fixed `G`. **Critical nuance (sweep's own, endorsed here):** these negatives
   live in function fields, where finiteness is the question. Over `𝔽_p` finiteness is
   trivial and **the poly(n)-counting refinement is UNPOSED in this literature, not
   refuted.** (R★-ESS) is therefore a genuinely open theorem-shape with no recorded
   negative — matching §2's audit from the internal side.

4. **RS-lossless impossibility [NOT FOUND]** (GUV Thm 6.9 is construction-specific:
   their map, `p | q−1`, pth-power source). (R★) remains externally unobstructed — the
   framing is not chasing a provably-false statement.

**Net effect on §3:** the missing theorem (R★-ESS) survives contact with the literature
unchanged, and its status sharpens from "[NOT FOUND]" to: *the char-0 theory is uniform in
coefficients but super-exponential in `k`; the char-p theory excludes our regime by its
exception clause; the finite-field split case is unposed.* The fifth inequality is not
provably absent — nobody has looked where (R★-ESS) lives.

---

## 4. The char-0 block-free answer (work item 4)

> **[DERIV, from Claim A; matches the Lean char-0 theorem]** In characteristic zero,
> block-free collisions are **impossible**: if `M ≠ M'`, `|M| = |M'|`, `E_w(M) = E_w(M')`
> in `ℤ[ζ_n]`, and `M` is block-free (one side suffices, §1.3), then contradiction. The
> char-0 nondegenerate count is **exactly zero, at every `m`, every `n = 2^v`, every
> `w ≥ 1`** (`d₀` adapts). In particular it is poly(n) uniformly in `m` — trivially.

Consequence: **(R★) is purely a statement about mod-`p` accidents**, in the exact sense of
(R6): the fixed degree-1 prime `𝔭 | p` divides all `w` syndromes `S_j(δ) ∈ ℤ[ζ_n]` while
`(S_1,…,S_w) ≠ 0`.

**[DERIV] Quantifying "counting accidents".** Each `|σ(S_j)| ≤ 2m` at every archimedean
embedding, so `|N(S_j)| ≤ (2m)^{n/2}`; a fixed nonzero `S_j` is divisible by degree-1 primes
above at most `(n/2)·log(2m)/log p` rational primes `p`. So **per configuration**, accidents
are confined to `O(n log m / log p) = poly(n)` primes — the total accident mass across
primes is controlled. What is open is the **allocation to one fixed `p`** — and averaging
over `p` is recorded Fubini-circular, norms lose exactly `φ(n)`. So "counting accidents
needs": a **per-prime, non-averaging, non-equidistribution** mechanism turning `w`-fold
divisibility by one `𝔭` into a factorisation/degree constraint. That is *verbatim* the
missing third encoding of `RESIDUE_FINAL_FORM.md` §6 — the framing changes the name, not
the requirement.

**Does the framing change the *shape* of the `m`-dependence? Partially — via decomposition.**

### 4.1 [DERIV] Mod-p degeneracy decomposition and the disjoint-accident bound

Over `𝔽_p` the right degeneracy notion is *mod-`p`-system-vanishing* sub-configurations
(all `w` syndromes `≡ 0 mod 𝔭`, not necessarily `0` in char 0). Every mod-`p` collision
`δ` decomposes (not uniquely) into **mod-p-irreducible** vanishing configurations: if a
proper sub-configuration vanishes, so does its complement, and induct. So the ESS induction
skeleton exists mod `p`: the solution monoid is generated by irreducible accidents plus the
blocks. Two consequences:

- **(a) A new necessary condition for (R★).** ⚠ **CORRECTED by §4.2 (BCH floor), same
  session.** If some block-free `M` admits `t` pairwise support-disjoint irreducible
  accident configurations (each compatible with `M`), the `2^t` sums lie in one fibre, so
  `Λ_max ≥ 2^t` — that derivation stands. But the conclusion drawn from it ("(R★) ⟹
  `t = O(log n)`", framed as a testable constraint) is **vacuous**: §4.2 shows every
  accident has support `≥ w+1`, so `t ≤ n/(w+1) < 1/γ = O(log n)` **unconditionally**, and
  the disjoint-toggling mechanism can never exceed `2^{1/γ} ≈ n` at the endpoint. The
  Sieber–Richter reading survives in the stronger form of the composition bound (§4.2.4).
- **(b) The `m`-uniformity re-shape.** ⚠ **CORRECTED by §4.2 (BCH floor), same session.**
  The "bounded support size `k₀`" branch is **empty**: irreducible full-window accidents
  have support `≥ w+1 = γn+1`, so there is no fixed-size counting territory to fall back
  on. The factoring survives in corrected form (§4.2.4): (i) count **minimal** accidents at
  the BCH floor, (ii) the combination layer is provably harmless at the endpoint.

**Proposed cheap decisive measurement — Experiment 4** (for the measurement agent — not run
here, not on any dead-end list): take the recorded sporadic pairs at `n = 64, m = 6` (both
the density population and the `p = 7937` outlier — after its independent verification,
HANDOFF §7.5), and for each collision `δ` (support ≤ 12) test all `2^{|supp δ|}`
sub-configurations for mod-`p` system-vanishing. Output: the irreducibility profile, the
**size and depth `Q` (ratio-order lcm) of each minimal piece** (`sweep32_consequences.md`
§1), and, per fibre of size `> 2`, whether elements differ by shared/overlapping accidents.
Note (from §4.2 below): pieces have support `≥ w+1` [DERIV], so at `m = 6, w = 5` a
collision splits into at most two pieces — the test is binary there and gains resolution
at larger `m`. Standard cautions: full prime band including `p_min`; `w` convention
recorded explicitly; not `w = 2`.

> **⚠ OUTCOME (same day, `sieber_richter_measurements.md` Exp 4 + 4a) [MEASURED]:** run.
> Collisions are **whole-irreducible in 99.4–100%** of every all-`z` cell; accident size is
> `Θ(m)` (tracks `|MΔM'|`), depth `Q = n` (maximal) nearly always; disjoint packing `t ≤ 2`
> everywhere; frontier statistic `r = ln p/(φ(Q) ln k) ≤ 0.27` over ~25,000 accidents. **The
> bounded-dictionary hope is dead by measurement; the composition layer (§4.2.4) survives
> as a theorem but its dictionary is not small at small `p`.** Additionally [MEASURED]: the
> gas itself is a small-prime phenomenon — block-free collisions vanish identically above a
> modest prime threshold in every measured cell — which is the phenomenon the height
> mechanism (`heights_and_the_window.md`, incl. the audited §§7–8) explains from first
> principles and turns into a `(γ, p)`-phase theorem candidate.

### 4.2 The accident calculus: BCH floor, depth, and the composition bound

*Integrates the depth inequality (`sweep32_consequences.md` §1) and corrects the two-factor
model. Object language: a **piece** = minimal mod-`𝔭` system-vanishing configuration
(`θ : μ_n → ℤ`, all `w` window syndromes `≡ 0 mod 𝔭`, no proper sub-configuration
system-vanishing); a **single-relation accident** = one syndrome only. These are different
objects and the depth inequality treats them very differently.*

**(1) [DERIV] The BCH floor: bounded-size pieces do not exist.** If `θ` has support size
`t ≤ w` and `Σ_i θ(x_i) x_i^j ≡ 0 (mod p)` for `j = 1..t`, the matrix `(x_i^j)` is
`diag(x_i) × Vandermonde`, invertible over `𝔽_p` (the `x_i ∈ μ_n` are distinct, nonzero —
`μ_n` injects into `𝔽_p^×`). So `θ = 0`. **Every piece has support `≥ w + 1 = γn + 1`.**
(Sub-configuration version of the corpus's distance bound in (R4).) Consequences:
- The "(bounded size × depth)" two-factor model **dissolves at the size axis**: there is no
  bounded-size sector for full-window accidents; "size `= O(1)`" is possible only when the
  *window* is short — the `m`-small regime `w = m − 1`, where pieces of size `≥ m` exist
  and are exactly the `N_sp` objects.
- At the floor, `k ≥ w+1 ≈ γn` makes the depth inequality nearly vacuous:
  `φ(Q*) ≥ log p / log k ≈ 2` at `p ≈ n²` — constant depth-forcing only. **Depth-forcing
  has teeth exactly where the window is short** (single relations; `m`-small), not at the
  challenge window.
- `k = 2` accidents never exist at any window (reduction `μ_n → 𝔽_p` is injective, so a
  2-term mod-`𝔭` relation is a char-0 relation). Hence all single-relation accidents have
  `k ≥ 3`.

**(2) [DERIV] Depth vs blocks — the exact relation.** Depth `Q` = lcm of ratio orders =
`n/2^s`, `2^s = gcd(n, {e_i − e_1})`. Blocks are residue classes mod `B` in exponents. So
`Q | d₀ ⟺ the support lies inside a single block` (differences divisible by `B ⟺ n/Q ∈ Bℤ`).
The two parameters are otherwise independent axes: `Q` measures the 2-adic spread of one
accident's support; `d₀` is the completeness scale for char-0 vanishing; block-freeness of
`M` (no *full* coset) does not constrain the depth of small-support sub-configurations.
Three sharp interaction facts:
- A `±`constant-sign full block, viewed as a piece, has depth exactly `d₀`.
- A single-block piece (`Q | d₀`) has support `≥ w+1 > d₀/2`: **it occupies more than half
  of its block** — the "defected condensate" shape. Rescaled by the block map it is a
  full-window accident inside `μ_{d₀}` — a group of size `< 2w` — which makes the
  single-block sector **exhaustively searchable at small `d₀`** (see verdict below).
- **Valuation-class aliveness [DERIV]:** for `θ` with ℤ coefficients, the char-0 syndrome
  `S_j(θ)` vanishes for ONE `j` with `v₂(j) = s` iff `Φ_{n/2^s} | f_θ` iff it vanishes for
  ALL such `j ≤ w` (§1.1 logic). So the char-0-alive window indices form a union of 2-adic
  valuation classes, the depth inequality applies per alive class with
  `Q_s = Q / gcd(Q, 2^s)`, and its binding form uses the deepest alive class. Dead classes
  are cyclotomic divisibilities: as `p` grows past `k^{φ(Q_s)}` class by class, accidents
  are forced to accumulate the divisibilities `Φ_{n/2^s} | f_θ` **bottom-up toward the full
  block product** — increasing `p` freezes accidents toward char-0 structure one valuation
  class at a time, with total kill (`Λ = Λ₀`, no accidents of coefficient mass `≤ k`) at
  `p > k^{φ(n)}`. (Related in spirit to `accident_valuation_profiles.md` — not read here;
  reconcile terminology when merging.)

**(3) [DERIV] What depth-forcing does to the candidate pool: almost nothing at the
challenge window, a lot in the `m`-small regime.** Supports of size `k` and depth `≤ Q`
number `≤ (n/Q)·C(Q, k)` — for `k = O(1)` and `Q_min = Θ(log p)` the excluded shallow
sliver is `≈ n·(log p)^k / k!`, negligible against the `Θ(n^k)` pool: depth-forcing prunes
only the most structured (near-subgroup) candidates. At the challenge window, `k ≥ w+1`
and the forcing is `Q* ≥ 4` — no pruning at all. Its real quantitative content for genuine
pieces is the norm ledger: `𝔭 | S_j` for every alive `j`, with the per-class norm bound —
useful as a *search filter* in the `m`-small regime (at `m = 6, p = 7937, k ≤ 12`:
`Q* ≥ 8`, consistent with the sweep's check).

**(4) [DERIV] The composition bound — the combination layer is provably harmless.** Every
mod-`𝔭` collision decomposes (canonically, e.g. lexicographically) into support-disjoint
pieces; each piece has support `≥ w+1`, so at most `T = n/(w+1) < 1/γ` pieces fit. Let
`D_M` = #{pieces `θ` anchored at `M`: `θ⁻ ⊆ M`, `θ⁺ ∩ M = ∅`}. The map
(fibre element `M'`) `↦` (piece set of `1_{M'} − 1_M`) is injective, so
```
    Λ_fibre(M)  ≤  Σ_{t ≤ 1/γ} C(D_M, t)  ≤  (1 + D_M)^{1/γ} .
```
This supersedes §4.1(a): the disjoint-toggling lower-bound mechanism caps at `2^{1/γ} ≈ n`
at the endpoint unconditionally, and the entire fibre problem compresses onto `D_M`. Two
further reductions make `D_M` clean:
- **`D_M` is `z`-free and coefficient-free.** Pieces are difference objects: no fibre value
  `z` appears. A piece of support `k` and sign pattern `ε ∈ {±1}^k` is a `μ_n`-point of the
  FIXED variety `V_{k,ε,w} = {Σ_i ε_i x_i^j = 0, j = 1..w} ⊆ 𝔾_m^{k−1}` (after rotation
  normalization). So `D_M ≤ D_total = Σ_{k,ε} #minimal(V_{k,ε,w} ∩ μ_n^{k−1})` — **pure
  subgroup-grid point counting on fixed varieties**: the coefficient-uniformity demand that
  blocked Target A is gone. What remains against it: `k` ranges up to `n` (dimension
  `k−1−w` grows again) and `2^k` sign patterns.
- **Anchoring** (`θ⁻ ⊆ M`) is the one constraint distinguishing `D_M` from `D_total`, and
  the only place `m` enters. No current tool consumes it. For large pieces it is a strong
  containment condition; consuming it is the identified missing idea for the large-piece
  sector (see §4.4 verdict).

### 4.3 Scaling-orbit rigidity (DZ) — verified, banked; the partial-orbit lever assessed

*Dvornicich–Zannier, Arch. Math. 79 (2002) 104–108, read at source here
(`refs/dvornicich2002.pdf`). Their (3): `Σ a_i ζ_i ≡ 0 (mod ℓ)` for a RATIONAL prime `ℓ`,
in the ring of algebraic integers; normalized = `ζ_0 = 1` and no proper subsum `≡ 0 (mod
ℓ)`. Theorem: `Q` squarefree and `Σ_{p|Q}(p−2) ≤ k−2` (Conway–Jones budget), where `k` = the
number of TERMS (roots), coefficients arbitrary in `ℤ` (p. 106: `k` may be replaced by the
number of terms with coefficient not divisible by `ℓ`). Intro pp. 104–105: the residue-field
analogue is false (`1 + ξ − ξ^a = 0`, `Q = ℓ^b − 1` unbounded). All [VERIFIED at source].*

**Lemma (scaling-orbit rigidity) [DERIV, banked].** Let `α = Σ_{i<k} a_i ζ^{n_i}`,
`ζ = ζ_Q`, `Q | n = 2^v`, normalized (`n_0 = 0` by rotation; `gcd(Q, n_i) = 1` by choice of
`Q` minimal), `a_i ∈ ℤ∖{0}`, and suppose `α` is `𝔭`-minimal (no proper subsum `≡ 0 mod 𝔭`).
If **every** scaling `σ_c(α) = Σ a_i ζ^{c n_i}`, `c ∈ (ℤ/Q)^×`, is `≡ 0 (mod 𝔭)`, then:
`σ_c(α) ≡ 0 (mod 𝔭) ⟺ α ≡ 0 (mod σ_c^{−1}𝔭)`, and complete splitting gives
`α ≡ 0 (mod ∏_{𝔮|p} 𝔮) = (mod p)`; `𝔭`-minimality forces DZ-normalization (a subsum
`≡ 0 mod p` would be `≡ 0 mod 𝔭`); DZ then gives `Q` squarefree, so `Q ≤ 2` for 2-power
`n`, i.e. `α = a_0 − a_1` up to rotation: **either the relation is exact-antipodal
(char 0), or its coefficient mass is `≥ p`.** For `±1`-coefficient accidents with
`k ≤ n < p`: **exact.** No genuine signed accident is accidental on its full scaling
orbit. (Explains the corpus's measured multiplier group `{1}` for sporadics.)

**Quantitative orbit-count bound [DERIV, new inequality — Parseval-sharpened].** Let
`C = {c ∈ (ℤ/Q)^× : σ_c(α) ≡ 0 mod 𝔭}` (the accidental scalings). The ideal `(α)` is
divisible by `∏_{c∈C} σ_c^{−1}𝔭`, so `p^{|C|} ≤ |N_{ℚ(ζ_Q)/ℚ}(α)|`. Parseval over the full
group `ℤ/Q` (distinct exponents): `Σ_{j∈ℤ/Q} |Σ_i a_i ζ^{j n_i}|² = Q·Σ a_i² = Qk` for
`±1` coefficients; AM–GM over the `φ(Q) = Q/2` unit conjugates gives
`|N(α)| ≤ (Qk/φ(Q))^{φ(Q)/2} = (2k)^{φ(Q)/2}`. Hence
```
    |C|  ≤  (φ(Q)/2) · log(2k) / log p ,       and at |C| = 1:   φ(Q) ≥ 2 log p / log(2k)
```
— the second is the depth inequality **sharpened by a factor ≈ 2** over the ℓ∞ form
(`sweep32_consequences.md` §1), and the first interpolates continuously from rank 1
(`|C| = 1`, depth inequality) to rank `φ(Q)` (`|C| = φ(Q)` forces `p ≤ √(2k)`,
impossible — the quantitative shadow of the DZ endpoint, recovered without DZ; DZ adds the
structural `Q ≤ 2` classification at that endpoint).

**The partial-orbit / fixed-field lever: assessed NEGATIVE [DERIV].** The hoped-for
strengthening (trace/norm to the fixed field `K_H` of a subgroup `H ≤ (ℤ/Q)^×` of
accidental scalings, yielding intermediate-rank inequalities beyond the orbit count) does
not materialise, for a threshold-coincidence reason: (i) the relative-norm route reproduces
exactly `p^{|H|} ≤ |N(α)|` — norms are multiplicative, fixed fields give nothing new;
(ii) the trace route (`Tr_{L/K_H}(α) ≡ 0 mod 𝔭_K`, conjugates bounded by `|H|k`) forces the
**exact char-0 Gaussian-period relation** `Σ_i a_i η_H(n_i) = 0` — a genuine structural
conclusion — but only when `p > (|H|k)^{φ(Q)/|H|}`, i.e. `|H| ≳ φ(Q)·log(k|H|)/log p`,
while the orbit-count bound already forbids `|H| > (φ(Q)/2)·log(2k)/log p`. The trace
threshold sits strictly above the norm ceiling (`2 log(k|H|) > log 2k` for `|H| ≥ 2`):
**whenever the trace argument would fire, the hypothesis is already impossible.** The
interpolation the coordinator asked for exists, and it is exactly the orbit-count
inequality — nothing stronger hides in the fixed fields. Value retained: the orbit bound is
a genuine new unconditional constraint on **scaling-correlated accident families** (the
Sieber–Richter-type object `THE_ROOT.md` §4.2 asked for), and at saturation
(`|C| ≈ (φ(Q)/2) log_p 2k`) the Parseval profile is forced near-flat — a hunting
signature. It bounds family sizes, not the number of distinct orbits, so it does not by
itself touch `m`-uniformity or filter condition 3.

### 4.4 The accident-size ladder, corrected, and the honest assembled model

**⚠ Correction to `sweep32_consequences.md` §2 corollary 2 (ladder conflation).** There are
TWO ladders and the drafted corollary merges them:
- **Single-relation ladder** (one syndrome): size-`k` accident = point on a fixed
  `(k−2)`-dim grid variety. `k = 3`: `1 + x = y` — the García–Voloch/CZ curve, `O(n^{2/3})`
  [rank correct]. **`k = 4` is a 2-dim surface (`1+x₂+x₃ = y` or `1+x₂ = y₁+y₂`) — the
  dim ≥ 2 [NOT FOUND] wall, OPEN.** It is *not* the corpus's closed conic.
- **System ladder** (window `w`): size-`k` piece = `μ_n`-point of `V_{k,ε,w}`, every
  component of dim `≥ k−1−w` [THM, Krull], expected dim `= k−1−w`. The BCH floor `k = w+1`
  sits at expected dim 0; `k = w+2` at curves; `k = w+3` at the dim-2 wall. **The corpus's
  closed `m = 4` conic is the `(m,w) = (4,3)` instance of the SYSTEM ladder** (after the
  corpus's symmetric-function reduction), not the `k = 4` rung of the single-relation one.
The correct headline: **the Target A hierarchy re-enters at the BCH floor, re-indexed by
`k − (w+1)`** — floor pieces are expected-dim-0, floor+1 pieces are curves (in a
high-dimensional grid `μ_n^{w+1}`, so the plane-curve technology of GV/CZ/KSV applies only
через a finite plane projection — checkable, not automatic), floor+2 hits the recorded wall.

**The assembled model (task 2), honest version.** With the BCH floor there is no
`(bounded k) × (depth) × (disjointness)` count; the correct assembly is:
```
    Λ_fibre ≤ (1 + D_M)^{1/γ},   D_M ≤ D_total = Σ_{k ≥ w+1} Σ_ε #minimal(V_{k,ε,w} ∩ μ_n^{k−1})
```
with the `k`-sum's low rungs (floor, floor+1) plausibly boundable by existing or near-
existing grid technology and everything from floor+3 up open (dim ≥ 2), plus `2^k` sign
patterns making the large-`k` tail combinatorially explosive unless minimality or anchoring
is consumed there. **The identified missing constraints, in order of promise: (i) a
piece-size cap or decay (does minimality bound `k` near the floor? — Experiment 4 measures
exactly this); (ii) anchoring (`θ⁻ ⊆ M`) for the large-`k` tail; (iii) a finite plane
projection for the floor+1 curve.**

> **⚠ OUTCOME [MEASURED, same day]:** (i) is answered NO — minimal pieces have size `Θ(m)`
> at the measured (small-`p`) cells; the dictionary route is dead where the gas lives. The
> composition bound stands as an inequality; its role shrinks to bounding the (measured
> `t ≤ 2`) combination layer. The live route for the gas is now the height mechanism
> (`heights_and_the_window.md` §§7–8): above a `p`-threshold polynomial in `n` at constant
> `γ`, the recursion there forces `f_D` block-constant and the block-free stratum is
> `E_w`-injective — `m`-uniformly. The open front is the exponent race (`n^{2/γ}` needed vs
> deployed `p ≈ n^{2..4}`), not the dictionary.

**The quasipoly question (task 2 verdict).** The exponent in the composition bound is
`1/γ`, so:
- **At constant `γ` — the entire deployed/open window `(0.032, 0.207)` — `D ≤ poly(n)`
  gives `Λ ≤ poly(n)^{O(1)}`: POLY.** The prize budget `Λ_max ≤ ε*·q` (`q ≈ n²`,
  `CHALLENGES_IN_IT_TERMS.md` §4) is served iff `D_M ≲ (ε*q)^{γ}` — e.g. at `γ = 1/8`,
  `D_M ≤ (ε*q)^{1/8}`: a small-poly dictionary suffices.
- **At the `γ ≍ 1/log n` endpoint, `D ≤ poly(n)` gives only `n^{O(log n)}` — quasipoly,
  which exceeds `ε*·q` asymptotically and concretely** (`n^{log n} = 2^{400}` at
  `n = 2^{20}` vs a budget of order `2^{60}`). So **no, (R★) should not be reconsidered as
  quasipoly-truth**: quasipoly does not serve the challenge as posed.
- Strategic inversion worth recording: monotonicity collapses the proof burden to the
  endpoint, but the composition bound is `γ`-sensitive and strongest at constant `γ`. **If
  the dictionary route is pursued, attack the deployed window directly and do NOT route
  through the endpoint** — the first candidate mechanism in the corpus whose natural
  domain is the constant-`γ` strip `(0.125, 0.207)` that CORRECTION 18 opened (there
  `1/γ ≤ 8` and Johnson is the only competitor). Its filter-3 test is then concrete:
  beat Johnson at `B = 4` ⟺ `D_M = O(n^{c})` for small `c` on that strip.

### 4.5 Lam–Leung finite fields, read at source (`refs/9605216.pdf`)

All [VERIFIED at source] here; 15 pp. Their `m` = our `n` (root order), their `n` = weight.
- **(a) The split-relevant result, Thm 3.1** (`m₀ := gcd(p−1, m) ≥ 3`, their
  `d₀ := (p−1)/m₀` — a NOTATION CLASH with our `d₀`, do not conflate): every weight
  `≥ (p−1)/m₀ + 1` is realized: `[d₀+1, ∞) ⊆ W_p(m₀) ⊆ W_p(m)`. Proof = Cauchy–Davenport
  on `t∗H`, `H = μ_{m₀} ⊆ 𝔽_p`, upgraded by the multiplicative-stabilizer trick
  (`(t+1)∗H∖{0}` is `H`-invariant, so its size is a multiple of `m₀`). For our fully split
  `μ_n ⊂ 𝔽_p`, `p ≈ n²`: existence of vanishing sums at every weight `≳ n` — i.e. at and
  above the top of the multiplicity-free range. **Existence only, multiplicities allowed,
  single relation (`j = 1`), no census**: nothing that counts configurations, nothing
  about a window. Their guiding frame (§1) is diagonal forms `x_1^d + ⋯ + x_t^d = 0`,
  `d = (p−1)/m`, i.e. the Gauss/Jacobi-sum world our degree/capacity dichotomy already
  closed.
- **(b) Split examples vs the depth inequality: consistent and nearly sharp.** Ex 2.1:
  `1 + 1 + 9 ≡ 0` in `𝔽_11`, i.e. `α = 2 + ζ_5`, `k = 3`, `N(α) = Φ_5(−2) = 11 = p`
  exactly. Ex 2.4: `25 + 6·1 ≡ 0` in `𝔽_31`, i.e. `α = 6 + ζ_3`, `k = 7`,
  `N(α) = 31 = p` exactly. Both are **exact norm-captures** (`N(α) = p`), the boundary
  case of `p ≤ k^{φ(Q)}` — model accidents for the hunt: search primes with many
  small-`ℓ¹` cyclotomic elements of norm exactly `p·unit`.
- **(c) Nothing constrains multiplicity-free / signed accidents.** Their minimal-sum
  classification (Rem 2.7: minimal sums are `p·1 = 0` and `1 + α + ⋯ + α^{ℓ−1} = 0` up to
  rotation) holds ONLY when `Φ_m` is irreducible mod `p` — maximal Frobenius, the opposite
  of our split case — and their split counterexamples (2.1, 2.4) use multiplicities
  essentially. The signed, multiplicity-free, windowed object is untouched. [NOT FOUND]
  stands for our regime, now confirmed at source rather than via the sweep.

---

## 5. Filter test and external questions (work item 5)

Against HANDOFF §3b:

1. **Survives `γ → 1/log p`?** The correspondence itself is `γ`-stable (Claim A holds for
   every `w`, `d₀` adapts; char-0 count is 0 at all `γ`) — the framing has no block-local
   `Θ(γn)`-bit saving to lose, because **it has no saving at all yet**. Pass, vacuously.
2. **Routes through equidistribution?** No. It is per-fibre algebra (divisibility of
   syndromes by one `𝔭`), not character-sum equidistribution; it does not inherit the `√p`
   barrier. Warning recorded in §4: if one tries to *close* it by equidistributing `S_j mod
   𝔭`, condition 2 kills that closure — the closing mechanism must be algebraic.
3. **Beats Johnson `√ρ − ρ` at `B = 4`?** **No — fails.** The framing supplies no
   inequality. It is, exactly as suspected in the task brief, a *name* for the missing
   inequality: "(R★-ESS) = counting form of char-p toric Manin–Mumford on `μ_n`-grids,
   nondegenerate locus, uniform in ambient dimension and coefficients."

**Honest overall verdict.** The framing is the tenth reformulation-with-extras, and HANDOFF
§3 warns against reformulation #10 without an attached inequality. What keeps it above that
bar, narrowly: (i) the §2 scope finding (impossibilities don't bar algebra-consumed
block-freeness) is new and load-bearing for *any* future attempt; (ii) the §4.1
decomposition yields a genuinely new necessary condition and a cheap decisive measurement;
(iii) its external prediction has now been **checked and confirmed** by sweep #31 (§3.4):
the char-p counting literature's exceptional clause does swallow our entire setting
(G-triviality holds identically over `𝔽_p`, [DERIV]), the root barrier is thereby visible
at theorem level in the external literature, **and** the split quantitative question is
unposed rather than refuted. The framing therefore did what a naming can do: it located
(R★-ESS) precisely at the corner the literature has never entered — isotrivial/split,
rank 0, counting rather than structure. Also honestly: the function-field char-p theorems
live on infinite f.g. groups with height functions; `μ_n ⊂ 𝔽_p` is finite, heights are
meaningless, so no such theorem could ever have applied *literally* — the remaining
questions ask for the *mechanism* (the Frobenius-descent engine, the quantitative content
of structure theorems), not the statements.

### 5.1 External questions — status after sweep #31, and the four that remain

Of the six questions drafted this session, sweep #31 answered three before they were even
dispatched: **old Q1** (char-p exceptional class: answered — Voloch/Koymans–Pagano,
G-trivial clause, vacuous over `𝔽_p`, §3.4.2), **old Q4** (torsion ESS constants: answered
— Evertse `(k+1)^{3(k+1)²}`, Schlickewei `2^{4(k+1)!}`, §3.4.1; the 2-power impossibility
citation remains open and is folded into Q3 below), **old Q5** (Derksen–Masser: answered —
structure without counting, uniform-in-variety counting provably impossible in function
fields, finite-field case collapses/unposed, §3.4.3). The remaining questions, refined by
the sweep's "unposed, not refuted" finding, now target the finer gap:

**Q1′ — quantitative content of the isotrivial/split structure theory.** The char-p
structure theorems (Derksen–Masser Proc. LMS 2012; Moosa–Scanlon F-sets; Ghioca;
Abramovich–Voloch isotrivial Mordell–Lang) describe solution sets as finite unions of
Frobenius-twisted cosets / F-sets, and their counting results exclude the isotrivial case.
Wanted: does ANY quantitative refinement of the isotrivial/split end exist — (i) bounds on
the **number of F-sets / Frobenius-twisted cosets** in the union (in terms of deg V, rank,
`[K : 𝔽_p]`), Ghioca's effective or quantitative isotrivial Mordell–Lang in particular;
(ii) any paper that, for a variety over a **finite field** intersected with a finite
multiplicative group, counts points outside torsion cosets with explicit uniform bounds
(beyond the fixed-dimension curve line García–Voloch / Corvaja–Zannier / KSV, which we
hold)? Answered = theorem statements with the explicit count of components or points;
"nobody has quantified the isotrivial case" as a positive finding of absence is acceptable
and must be stated as such. Context for the agent: over `𝔽_p` finiteness is trivial, so the
literature's finiteness questions degenerate; we need whoever has asked the *poly-counting*
refinement — this exact gap was certified unposed by our sweep #31; the ask is a
second-opinion sweep aimed at quantitative/effective work (Ghioca, Ghioca–Tucker,
Bell–Ghioca–Tucker, effective Mordell–Lang mod p) that sweep #31's brief did not cover.

**Q2 — quantitative toric Manin–Mumford, counting form, dependence on ambient dimension.**
For a subvariety `V ⊆ 𝔾_m^r` over a char-0 field, defined by polynomials of degree ≤ `D`:
best known bounds on the number of torsion points on `V` **outside** the torsion cosets
contained in `V`. Wanted: Beukers–Smyth (curves in `𝔾_m²`), Aliev–Smyth, Ruppert,
Bombieri–Zannier lineage — with the **explicit dependence on `r` and `D`**. Two specific
sub-questions: (i) is any such bound polynomial in `r` at fixed `D`, or do all known bounds
blow up at least exponentially in `r`? (ii) is *any* mod-`p` analogue known — counting
`μ_n`-points (`n | p − 1`, i.e. torsion of `𝔽_p^×`) on reductions of `V`, off its torsion
cosets, uniformly in the defining coefficients? Answered = statements with explicit
`(r, D)`-shape; a clean "nothing survives `r → ∞`" is an answer.

**Q3 — vanishing sums of roots of unity modulo p.** Literature on subsets/multisets
`S ⊆ μ_n ⊆ 𝔽_p^×` (`p ≡ 1 mod n`) with `Σ_{s∈S} s = 0` **in `𝔽_p`** that do NOT reduce
from characteristic-0 vanishing sums — structure, minimal size, or counts; also the
several-power-sums variant (`Σ s^j = 0`, `j = 1..w`). Search terms: "vanishing sums of
roots of unity mod p / in finite fields", "Lam–Leung finite field analogue", "relations
between roots of unity modulo p", "multiplicative subgroup zero-sum". Also nearby:
Biró–Konyagin-type results on minimal size of such relations. Secondary ask (residue of
answered old Q4): the standard citation for the fact that at 2-power `n` all char-0
vanishing sums of `n`-th roots decompose into antipodal pairs (we hold a derivation, §1;
Lam–Leung J. Algebra 224 (2000) per sweep #31 gives weight parity only — is the full
2-power structure in Conway–Jones 1976, Mann 1965, or folklore?). Answered = any counting
or structure theorem with parameter ranges, plus the citation; NOT-FOUND on the mod-p part
is informative and expected.

**Q4 — prior art on the exact bridge.** Any work connecting Reed–Solomon list sizes / deep
holes / syndrome fibres **on multiplicative-subgroup evaluation sets** to unit equations,
vanishing sums of roots of unity, or torsion points on subvarieties, with a counting
theorem. Search: "Reed–Solomon" + ("roots of unity" / "unit equation" / "vanishing sum" /
"torsion coset"), also Cheng–Wan-style deep-hole papers restricted to subgroup domains, and
Kopparty–Saraf-adjacent work on "moment curve on a multiplicative subgroup". Answered =
any hit (would be gold); NOT-FOUND expected and fine.

### 5.2 Standing warnings for whoever picks this up

- Do **not** convert the framing into a measure argument (§2: zero rate content; filter 1).
- Do **not** close §4's accident count by equidistribution of syndromes mod `𝔭` (filter 2).
- The formerly `[RECALLED]` external statement shapes are now pinned by sweep #31
  ([VERIFIED at source by the web agent] — Evertse/Schlickewei constants, Voloch Thm 2 and
  its clause, Koymans–Pagano, Derksen–Masser non-uniformity); we have still not read the
  PDFs ourselves, so treat exact constants as sweep-verified, not corpus-verified. The
  remaining [RECALLED-shape] items (general Lam–Leung beyond 2-power, Conway–Jones,
  Beukers–Smyth constants) are quarantined in Q2–Q3; **nothing in §§1–4 depends on them** —
  Claims A, B and all corollaries are self-contained derivations for 2-power `n`.
- Sweep #31's Derksen–Masser negative ("size cannot be bounded uniformly in the variety for
  fixed `G`") is a **function-field** statement; do not quote it as an impossibility for
  (R★-ESS), whose finite-field setting it does not reach (§3.4.3). Symmetrically, do not
  quote (R★-ESS)'s openness as evidence of tractability — the same corner is where every
  engine in that literature switches off.

---

## 6. Summary of verdicts

| item | verdict |
|---|---|
| 1. correspondence | **Exact at system level** [DERIV, Claims A–B]: block-free (level `d₀`) = nondegenerate for the `w`-window system; Lam–Leung level 2 is the single-equation lattice; `d₀` = 2-adic depth of the window; block-freeness of `M` strictly stronger than pairwise nondegeneracy (safe direction) |
| 2. audit | All recorded caps proved **without** block-freeness; all survive it **as measure** (zero rate content); **none bars it as algebra** — scope finding recorded §2 |
| 3. missing theorem | (R★-ESS), §3.1: mod-p count of coset-free solutions of the power-sum system on `μ_n`, uniform in `z` and `m`. = Target A weakened to the nondegenerate locus per fixed `m`, strengthened by `m`-uniformity globally; usable delta = the consumable hypothesis. Externally calibrated by sweep #31 (§3.4): char-0 side = Evertse `(k+1)^{3(k+1)²}` (we replace it by 0); char-p side vacuous over `𝔽_p` via the G-trivial clause [DERIV]; the split poly-counting question is **unposed, not refuted** |
| 4. char-0 answer | **Zero, uniformly in `m`** [DERIV]; (R★) is purely mod-p accidents, so Evertse's exponential-in-`k` bound is not an inherited obstacle; accidents per configuration confined to poly(n) primes, the open part is per-prime allocation; new necessary condition: ≤ `O(log n)` disjoint compatible irreducible accidents per `M` (§4.1a), plus a cheap decisive irreducibility measurement (§4.1) |
| 5. filter | Fails condition 3 today (no inequality supplied); passes 1–2 vacuously/structurally. Value = §2 scope finding + §4.1 decomposition + external prediction confirmed at theorem level by sweep #31 (G-trivial clause ⟺ trivial Frobenius ⟺ THE_ROOT). Three of six draft questions answered by the sweep; four refined questions remain (§5.1, Q1′–Q4), aimed at the certified-unposed gap: quantitative isotrivial/split counting |
| **end-of-day revision** | **The fifth source of inequality is HEIGHT THEORY** (archimedean size vs `𝔭`-adic divisibility), now held in three independent slicings: per-configuration prime count (§4), Galois-orbit count with the negative fixed-field verdict (§4.3), and the frequency-side window dichotomy + audited flip recursion (`heights_and_the_window.md` §§1, 7–8) — the last yielding a theorem candidate: `Λ_max = Λ₀` and block-free `E_w`-injectivity for `p > 16^{1/γ}n^{2/γ}`, uniform in `m`, unconditional, pending one independent re-audit and the §8.4 kill-tests. Measurements (`sieber_richter_measurements.md`) independently show the gas is a small-prime phenomenon — the same phase picture from the empirical side. The naming journey (ESS → nondegeneracy → accidents → heights) ends at a mechanism that consumes NEITHER block-freeness NOR minimality: it consumes char-0 cyclotomic irreducibility + coefficient boundedness, which the rank collapse never touched |
