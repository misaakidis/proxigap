# Attempt A: exact p-adic decision of S_NP via Gross–Koblitz / Stickelberger

*2026-07-23, Opus NEW-MATH agent. Charge: express the decisive k=3 object
`S_NP = Σ_{non-paired sum-resonant} F_3(J;K)` exactly in Gauss sums, compute its p-adic
valuation by Stickelberger digit combinatorics, and adjudicate whether leading-coefficient
cancellation can decide the `d^4`-vs-`d^5` threshold. Scripts:
`experiments/newmath_gk_snp.py` (measurement, 28 cells, output
`newmath_gk_snp_out.{txt,json}`), `experiments/newmath_gk_expansion.py` (theory checks
E1–E4, all PASS). Conventions = `scratchpad/clm_stripe_dense.py` /
`verify_monodromy_w2_twist.py` (dense t-line, `t ∈ F_p^×`, ordered triples
`J ∈ (Z/d)^3`). Every claim tagged per RESEARCH_METHODOLOGY.md §3. NO COMMIT.*

---

## 0. FRONT-LOADED VERDICT

> **REDUCES-to-known-wall — with two small NEW-LEMMAS and one exact measured law banked
> on the way.** The p-adic side of `S_NP` is now COMPLETELY understood, and it is
> completely uninformative about the threshold:
>
> - **[NEW-LEMMA GK1]** `S_NP` (and `AGG`, `PAIRED`) is a **RATIONAL INTEGER**, and every
>   sum-resonant `F_3(J;K)` individually lies in `Z[ζ_d]`. (Galois; proof §2; verified
>   exactly in 28 cells, residuals ≤ 1e−36.) The prompt's worry that "`S_NP` lives in
>   `Z[ζ]`" dissolves: the ambient object is already in `Z` — the BEST case for
>   integrality arguments — and still nothing flows (§6).
> - **[NEW-LEMMA GK2]** in the exact 12-Gauss-sum expansion (§3) every term has
>   π-valuation `≡ 0 mod (p−1)` (integer p-valuation), and for a NON-PAIRED class every
>   term has `v_p ≥ 1`; hence **`p | F_3(J;K)` for every non-paired class and `p | S_NP`**,
>   for every `p ≡ 1 (mod d)`. (Proof §4; verified.)
> - **[MEASURED LAW GK3]** `v_p(S_NP) = 1` **exactly, in all 28 cells** (`p ≤ 241`,
>   `d ∈ {2,3,4,6}`, including critical density `d ≈ √p` at `(31,6)`). The
>   leading Gross–Koblitz `Γ_p`-coefficient NEVER vanishes in aggregate; per-class
>   valuations match the Stickelberger DP floors EXACTLY on the minimal stratum
>   (`{1:238, 2:62}` at `d=3`, every `p`). Leading-coefficient cancellation — the prompt's
>   mechanism (3) — is **REFUTED at the leading level** and occurs only sporadically at
>   SUB-leading floors (§5).
> - **[DECOUPLING, GK4]** the exact step where the route re-encodes the wall: `S_NP = ±p·U`
>   with `U` a p-adic **unit**, and the entire `d^4`-vs-`d^5` content is the ARCHIMEDEAN
>   size `|U|_∞` — the Gauss-angle/`Γ_p`-phase content that valuations are blind to by
>   definition. The only channel from valuations to an archimedean UPPER bound is the
>   vanishing window (`p^{v_p} >` triangle bound ⟹ `S_NP = 0`), and it is closed by
>   measurement (`S_NP ≠ 0`, `v_p = 1`, `p^1/|S_NP| ≈ 1e−6…1e−9`). This is
>   `targetE_stickelberger_route.md`'s wall ("the excess is a p-adic unit") hit one level
>   up, now with the complete digit ledger. **Same wall, no new door.**

---

## 1. Objects and conventions `[GROUNDED]`

`T_j(t) = Σ_{a∈F_p^×} ρ^j(a) ψ(a + t a²)`, `ρ` of order `d | p−1`, `ψ = e_p`;
`G_J(t) = T_{j1}T_{j2}T_{j3}(t)`; `F_3(J;K) = Σ_{t∈F_p^×} G_J(t) \overline{G_K(t)}`;
sum-resonant: `Σj ≡ Σk (mod d)` (Q4); paired: `K ∈ perms(J)`;
`S_NP = Σ_{sum-resonant, non-paired ordered pairs} F_3(J;K) = AGG − PAIRED`
(`monodromy_layer2_attack.md §8`). Threshold: `|S_NP| ~ d^4 p^{7/2}` (measured, KEY=O(1))
vs triangle `d^5 p^{7/2}`.

## 2. LEMMA GK1 (Galois rationality/integrality) `[THM — proof below; verified 28 cells]`

**Claim.** (i) For every sum-resonant pair, `F_3(J;K) ∈ Z[ζ_d]`, and
`τ_u: ζ_d ↦ ζ_d^u` maps `F_3(J;K) ↦ F_3(uJ;uK)`. (ii) `S_NP, AGG, PAIRED ∈ Z`.

**Proof.** `F_3(J;K)` is an algebraic integer in `Z[ζ_d, ζ_p]`. For `c ∈ (Z/p)^×` let
`σ_c ∈ Gal(Q(ζ_dζ_p)/Q(ζ_d))`, `σ_c(ζ_p) = ζ_p^c`. Substituting `a ↦ a/c` in each factor:
`σ_c(T_j(t)) = ρ^{−j}(c)\,T_j(t/c)` and `σ_c(\overline{T_k(t)}) = ρ^{k}(c)\,\overline{T_k(t/c)}`
(the bar denoting the algebraic conjugate `ζ ↦ ζ^{−1}` in both roots of unity). Hence
`σ_c(G_J\overline{G_K})(t) = ρ^{Σk−Σj}(c)\,(G_J\overline{G_K})(t/c)`. Summing over
`t ∈ F_p^×` (stable under `t ↦ t/c`) and using sum-resonance `ρ^{Σk−Σj}(c) = 1`:
`σ_c(F_3(J;K)) = F_3(J;K)`, so `F_3(J;K)` is fixed by `Gal(/Q(ζ_d))`, i.e. lies in
`Z[ζ_d]`. For `u ∈ (Z/d)^×`, `τ_u(ρ^j(a)) = ρ^{uj}(a)` gives `τ_u(F_3(J;K)) = F_3(uJ;uK)`;
since `(J;K) ↦ (uJ;uK)` permutes the sum-resonant non-paired ordered pairs (and the paired
ones, and the sectors of `AGG`), `S_NP`, `PAIRED`, `AGG` are fixed by the full Galois group
and are algebraic integers, hence in `Z`. ∎

**Verified `[MEASURED]`:** in all 28 cells the mpmath (dps 45) values round to integers
with residual ≤ 1e−36; per-class recovery `F_3 = a + bζ_d` (`d ∈ {2,3,4,6}`) exact;
`AGG − PAIRED = S_NP` holds.

## 3. The exact 12-Gauss expansion `[THM — Plancherel; verified E1/E2 exact]`

Mellin pair on `F_p^×` (`n := p−1`, convention `g(χ_0) = −1`):
```
  Σ_{t≠0} χ̄(t) T_j(t) = g(χ̄)·g(ρ^j χ²)   for ALL χ;    T_j(t) = (1/n) Σ_χ χ(t) g(χ̄) g(ρ^j χ²).
```
Plancherel on the product of six inversions (constraint from the `t`-sum):
```
  F_3(J;K) = n^{−5} Σ_{χ_1⋯χ_3 = χ_4⋯χ_6}  Π_{i=1}^{3} g(χ̄_i) g(ρ^{j_i}χ_i²)
                                            Π_{i=4}^{6} \overline{ g(χ̄_i) g(ρ^{k_{i−3}}χ_i²) }.
```
Each term is a product of **12** Gauss sums (6 Gauss PAIRS — the prompt's "6" undercounts
by the pair structure). Verified EXACTLY: E1 (inversion, p=13/31, dev ≤ 4e−45), E2 (full
`12^5`-tuple sum vs direct `F_3`, p=13, three classes, reldev ≤ 8e−16).

## 4. Stickelberger ledger and LEMMA GK2 `[THM — proof below; verified E3 brute-force]`

Index characters by the Teichmüller character: `χ = ω^{−c}`, `v_π(g(ω^{−c})) = c` for
`c ∈ {0,…,n−1}` (Stickelberger; Gross–Koblitz `g(ω^{−c}) = −π^c Γ_p(c/n)`, `π^{n} = −p`,
`v_π(p) = n`; for `w=1` the "digit sum" is the index itself). Writing `ρ = ω^{−ur}`
(`r = n/d`, some `u ∈ (Z/d)^×` fixed by the embedding), a term of the expansion with
`χ_i = ω^{−c_i}` has π-valuation
```
  V = Σ_{i≤3} [(−c_i mod n) + (urj_i + 2c_i mod n)] + Σ_{i≥4} [(c_i mod n) + (−urk_i − 2c_i mod n)].
```
**Claim (GK2).** (a) On the constraint `Σ_{i≤3}c_i ≡ Σ_{i≥4}c_i (mod n)` plus sum-resonance,
`V ≡ 0 (mod n)` — every term has INTEGER p-valuation `V/n`. (b) `V = 0` forces all twelve
indices to vanish, i.e. `c_i = 0` ∀i and `j_i ≡ k_i ≡ 0 (mod d)` ∀i — possible only for the
(paired) all-zero class. Hence every term of a NON-paired class has `V ≥ n`, so
`v_p(F_3(J;K)) ≥ 1` at every prime above `p` (apply to `(uJ;uK)`, GK1(i)), i.e.
**`p | F_3(J;K)` in `Z[ζ_d]` and `p | S_NP` in `Z`.**

**Proof.** (a) mod n: `V ≡ Σ_{i≤3}(c_i + urj_i) − Σ_{i≥4}(c_i + urk_i)
= (Σ_Jc − Σ_Kc) + ur(Σj − Σk) ≡ 0`, the first bracket by the constraint, the second since
`d | (Σj − Σk)` and `rd = n`. (b) `V = 0` needs each of the 12 residues to be 0: the
`(−c_i)`/`(c_i)` factors force `c_i = 0`, then `urj_i ≡ 0 (mod n)` forces `j_i ≡ 0 (mod d)`
(u, r/n bookkeeping: `gcd(u,d)=1`), same for `k_i`. ∎
**Verified `[MEASURED]`:** E3 brute-forces ALL `12^5` constrained tuples at `p=13`:
`V mod n = 0` for every term, `V_min ≥ n` on NP classes; min-plus DP == brute force.

**Digit-combinatorial floors (DP).** `V_min(J;K)/n` by min-plus convolution over `Z/n`
of the six per-factor cost arrays (script 2). The floors are essentially p-INDEPENDENT:
`d=3`: `{1:238, 2:62}` over 150 NP classes × 2 embeddings at every tested `p`; `d=2`:
`{1:12}`; `d=4` (p=61): `{1:198, 2:1296, 3:42}`; `d=6` (p=31): `{1:996, 2:11652, 3:912}`.

## 5. Measurements (28 cells; `newmath_gk_snp_out.txt`) `[MEASURED]`

- **`v_p(S_NP) = 1` in EVERY cell** — `p ∈ {13,31,41,61,73,97,109,157,181,193,229,241}`,
  `d ∈ {2,3,4,6}`, incl. critical `d ≈ √p` (31,6). The GK2 floor is SHARP; the leading
  `Γ_p`-coefficient (the mod-`p²` class of `S_NP/p`) never vanishes.
- **Per-class valuations = DP floors on the minimal stratum, exactly.** `d=2,3`: the full
  histograms coincide with the DP for every `p` (zero cancellation anywhere). `d=4,6`: the
  floor-1 count matches exactly (996=996 at (31,6); 198/1008 at d=4); sporadic SUB-leading
  classes rise one level (e.g. `d=6`: 74 classes at v=3 for p=61/73/97 vs 2 at p=157) —
  p-dependent, `O(10)` classes, never the minimal stratum, never the aggregate.
- **A closed-form curiosity:** at `d=4`, 48 classes (96 embedding-values) VANISH exactly —
  `F_3(J;K) = 0` — iff `p ≡ 13 (mod 24)` (i.e. 2 a non-residue): confirmed out-of-sample at
  `p = 181, 229` (predict-then-check), absent at `p ≡ 1 (mod 24)` (73, 97, 193, 241). At
  `(31,6)`: 528 zero-embeds. Total vanishing is the ONLY "infinite cancellation" seen — and
  it is a p-adic-AND-archimedean statement, echoing `archimedean_smart_sharpening`'s
  "exceptionality = p-adic divisibility, archimedean-generic". `[MEASURED, pattern n=7+2]`
- **Vacuousness gauge:** `p^{v_p(S_NP)}/|S_NP| ≈ 1e−6 … 1e−9` and shrinking with `p` —
  the integrality floor sits 6–9 orders below the archimedean object.

## 6. The decision mechanism, adjudicated `[DERIV]`

The prompt's (3) asked: does the minimal-valuation stratum cancel, raising `v_p` until
integrality constrains the archimedean size? Answer, in the prompt's own trichotomy:

- **(a) provable by a digit/character identity — NO.** The leading stratum provably CANNOT
  cancel for the trivial reason that it doesn't: measured `v_p(S_NP) = 1` across all cells;
  the `μ_d`-symmetry (τ_u) permutes classes within the SAME stratum (GK1) and so cannot
  force cancellation, only regroup it into `Z`.
- **(b) refutable — YES, refuted.** 28 cells, `v_p(S_NP) = 1`, per-class minimal stratum
  = DP floor exactly.
- **(c) equivalent/re-encoding — YES, and here is the exact step.** Write `S_NP = ±p·U`,
  `U ∈ Z`, `p ∤ U` (GK2 + GK3). Gross–Koblitz computes `U mod p^N` for every `N` — the
  COMPLETE p-adic expansion, as an explicit finite `Γ_p`-sum
  `L = Σ_{V-stratum} (−1)^{Σ(c_i + urk_i)} Π_{12} (−Γ_p(A/n))` per level. But the
  threshold question is `|U|_∞ ≶ d^4 p^{5/2}` — an UPPER bound on the archimedean absolute
  value of a p-adic UNIT. For a single rational integer `N ≠ 0`, the only valuation-to-
  archimedean bridge is `|N| ≥ p^{v_p(N)}` (a LOWER bound); an upper bound can flow only
  through the vanishing window `p^{v_p} > C d^5 p^{7/2} ⟹ S_NP = 0`, which needs
  `v_p ≥ 6` at `d ≈ √p` — and `v_p = 1`. The window is closed; `|.|_p` and `|.|_∞`
  decouple exactly at `U`: its p-adic digits are the `Γ_p`-values, its archimedean size is
  the PHASES of the same Gauss data under the complex embedding — the Gauss-angle
  equidistribution = Layer-2 = the fixed-κ=3 face of Missing Lemma X
  (`lemma_x_strategy_audit.md` §C.3). **The norm/trace-to-Q question dissolves:** `S_NP`
  IS in `Z` (GK1) — the strongest possible integrality — and it buys exactly the factor
  `p^1` of GK2, i.e. nothing at threshold scale.

**Neutral structural lemma (methodology §7).** The p-adic and archimedean completions see
`S_NP` through disjoint apertures: Stickelberger/Gross–Koblitz determines the valuation
ledger completely (GK2 + DP floors, sharp), and that ledger is bounded (`v_p = 1`) while
the object is `~ p^{11/2}`; every route from valuations to the `d^4`-vs-`d^5` decision
factors through the vanishing window, which is empirically empty. The `d^4` cancellation
lives in `arg` space, not `v` space — the same verdict as `targetE_stickelberger_route.md`
(`E_3^+` excess is a p-adic unit), now proved-and-measured one level up on the decisive
object itself.

## 7. What IS banked (durable, positive)

1. `S_NP ∈ Z` and `p | S_NP` — an exact two-sided integrity certificate for any future
   `S_NP` computation (any numerical `S_NP` not an integer divisible by exactly `p^1` is
   wrong or exceptional). `[THM + MEASURED]`
2. The complete leading-order digit combinatorics: per-class floors `= V_min/n` via a
   min-plus DP, p-independent histograms at `d ≤ 3`, minimal stratum never cancels.
   `[THM floors + MEASURED sharpness]`
3. The `d=4`, `p ≡ 13 (24)` exact-vanishing family (out-of-sample confirmed) — a candidate
   for a closed-form Jacobi-sum identity; NOT pursued (orthogonal to the threshold).
   `[MEASURED, OPEN micro-question]`
4. The wall, localized once more and from a new side: everything p-adic about `S_NP` is
   now a theorem or an exact measurement, and the open content of the `d^4` threshold is
   purely the archimedean phase mixing of a p-adic unit. `[DERIV]`

## 8. Ledger

| # | claim | tag |
|---|---|---|
| 1 | GK1: sum-resonant `F_3 ∈ Z[ζ_d]`; `S_NP, AGG, PAIRED ∈ Z`; τ_u permutes classes | `[THM]` (proof §2) + `[MEASURED ×28]` |
| 2 | 12-Gauss expansion of `F_3` (Mellin/Plancherel), exact | `[THM]` + `[MEASURED E1/E2]` |
| 3 | GK2: every term `V ≡ 0 (mod n)`; NP ⟹ `V ≥ n`; `p | F_3^{NP}`, `p | S_NP` | `[THM]` (proof §4) + `[MEASURED E3]` |
| 4 | GK3: `v_p(S_NP) = 1` exactly, all 28 cells incl. `d ≈ √p`; DP floors sharp on minimal stratum | `[MEASURED]` |
| 5 | leading-coefficient cancellation (prompt mechanism 3a) | `[REFUTED — measured]` |
| 6 | sub-leading sporadic per-class cancellations + exact-vanishing family (`d=4`, `p≡13(24)`) | `[MEASURED, curiosity]` |
| 7 | GK4 decoupling: only channel = vanishing window; closed (`v_p=1`, `S_NP≠0`); threshold info = `|U|_∞` of a p-adic unit = Gauss-angle/Layer-2 content | `[DERIV]` |
| 8 | net: REDUCES-to-known-wall (same wall as targetE, one level up); C1/threshold `[OPEN]` unchanged | `[VERDICT]` |

**No owned file modified. New files only (`newmath_*`). NO COMMIT.**
