# JUDGE VERDICT — the x-line↔RS transport audit (does the Stwo circle strip flip to CLAIMABLE?)

*2026-07-23, adversarial judge agent (NOT the author of the audit). Charge: REFUTE the status-reversal
claim of `notes/xline_rs_transport_audit.md` + `experiments/xline_rs_transport_check.py` — that the
covered-strip list budget for the deployed Stwo (Circle-STARK / M31) code flips from
"transport-conditional" (the standing F3 caveat of `judge_circle_transfer.md` /
`circle_covered_strip_transfer.md`) to CLAIMABLE, via a monomial-isometry lemma. Method per
`RESEARCH_METHODOLOGY.md` §2–§6 (adversarial refutation, pun guard §5, retraction discipline §6). Re-ran
the script (reproduced 18/18 + B/C verbatim); re-derived the isometry and the dimension from scratch;
read the PROMOTED covered-strip theorem, F3, both circle notes; **verified the HLP dimension convention
and the twin-coset domain at secondary source** (HLP 2024/278 itself still Cloudflare-blocked). Write-only,
no commit, no edit.*

---

## VERDICT: **SOUND-WITH-CORRECTIONS**

> **The transport lemma is CORRECT. F3's "~2k inflation" is genuinely dead — it was a
> window-width-vs-dimension mislabel, not a real list doubling, and the audit did NOT fix it by a
> compensating silent halving. So the *list-size* budget does transfer to the deployed Stwo code, and
> the F3 transport caveat is discharged.**
>
> **But "CLAIMABLE" is one notch too strong.** The deployed number `(0.169, 0.207)` still rests on
> three dependencies, one of which the audit discharges by a **non-sequitur** (§5.4, the twin-coset
> step): the isometry proves `Λ(deployed) = Λ(RS[twin-coset, K])`, but it does **not** prove
> `Λ_max(RS[twin-coset, K]) = Λ₀` — that is a property of the covered-strip theorem, which
> `audit_norm_per_rung_PROMOTED.md` proves only for a **subgroup** `μ_n` (`M,M' ⊆ μ_n`, `p ≡ 1 mod n`),
> not for a two-arc twin coset. The other two (HLP code identification; the list→soundness gate) are
> honestly fenced. **Net: the Stwo strip is claimable as a LIST-SIZE budget on the deployed code
> *up to the covered-strip theorem's own domain scope* (subgroup / single standard-position coset), with
> soundness still self-averaging-gated.** The reversal survives; the word "claimable" should read
> "claimable list-size budget, modulo the twin-coset covered-strip count and the source identification."

The crux, adjudicated in one line each:
- **Isometry onto a *standard* RS code:** SOUND and airtight — `z^d` is nowhere-zero on the norm-1 torus,
  the diagonal rescaling preserves Hamming weight/list, and over `F_{p²}` the bivariate circle code *is*
  the univariate Laurent code in `z`, so the shifted target `span{z^0..z^{2d}}` is the literal
  `RS[F_{p²}, D, K]`, not a bivariate look-alike.
- **Dimension:** SOUND and now **source-verified** — the deployed message dimension is
  `K = 2d+1 = N+1 = the Laurent-window width`; there is no `2×`, and `ρ = K/n = 1/2` is the true deployed
  rate. F3's "≈2k" *was* the window width, which equals the dimension.

No finding is FATAL to the lemma. The corrections are to the twin-coset justification, to two overstated
words in the headline, and to the evidentiary weight of the numerics.

---

## Route-by-route disposition

| route | target | verdict |
|---|---|---|
| **1 isometry onto standard RS** | is `z^d ⊙ ·` a Hamming isometry landing on a *genuine* RS[K]? | **SOUND** (F-A). Nowhere-zero on units incl. twin-coset; target is the literal univariate `RS[F_{p²},D,K]`. |
| **2 dimension** | is `K=2d+1` the deployed dim, no doubling and no compensating halving? | **SOUND, source-verified** (F-B). `dim{p(x)+yq(x)} = 2d+1 = N+1` = window width; `ρ=K/n=1/2`. F3 was a mislabel. |
| **3 F_p-rational subcode** | is the deployed code a subcode (`⊆`), giving list `≤`? | **SOUND** (F-C). `F_p`-coeffs ⊆ `F_{p²}`-coeffs; subset-of-codewords ⟹ list `≤` at every radius. |
| **4 numerics** | do the tests prove the claim, or tautologically pass? | **REPRODUCE, but test (A) is a tautology** (F-D); B/C confirm the isometry (guaranteed) + the genuine `F_p` sub-multiset; never reach `ρ=1/2`. |
| **5 source / robustness** | does `K=2d+1` depend on an unverified HLP convention? | **ROBUST — convention confirmed at secondary source** (F-E). HLP `L_N` space dim `N+1 = 2d+1`, domain = standard-position/twin coset closed under `(x,y)↦(x,−y)`. |
| **— twin-coset covered strip** | does `Λ_max=Λ₀` hold on the DEPLOYED (twin-coset) domain? | **UNDER-JUSTIFIED (non-sequitur, §5.4)** (F-1). The lemma's one real gap under "claimable". |

---

## Findings

### F-1 — the twin-coset covered strip is discharged by a NON-SEQUITUR. **MEDIUM (the one real correction)**
The audit's headline is about the *deployed* Stwo code, whose domain is confirmed (secondary source; and
the audit's own §3A/§5.4) to be a **standard-position / twin coset**, not the bare subgroup `μ_n`. The
covered-strip theorem it invokes (`audit_norm_per_rung_PROMOTED.md` §1) is proved **only for a subgroup**:
`M, M' ⊆ μ_n`, `p ≡ 1 (mod n)`, structured worst cases = `μ_{d₀}`-coset exchanges, `Λ₀ = C(B,⌊B/2⌋)`,
`B = n/d₀`. The audit's §5.4 justification for the twin coset is:

> "the covered-strip `Λ₀` count, established for a single coset, transfers to the twin-coset because the
> isometry lands it on the one-sided RS on the *same* domain."

This is a **non-sequitur**. The isometry `Φ = z^d ⊙ ·` gives only
`Λ(deployed on T) = Λ(RS[F_{p²}, T, K])` — it says nothing about whether `RS[F_{p²}, T, K]` itself
achieves `Λ_max = Λ₀`. That last equality is a *theorem about RS covered strips on the domain `T`*, and it
is **not** established for a two-arc twin coset: `T = qμ_n ⊔ q^{-1}μ_n` has `2n` points and `2n/d₀` many
`μ_{d₀}`-cosets, so even the count `Λ₀` and the norm-rigidity engine (`N = Res(Φ_n, f_D)`, derived for
`M ⊆ μ_n`) would need re-derivation on the coset. The isometry cannot supply this — that is precisely the
step the isometry is silent about.

*What actually rescues it (and what the audit should have said):* a **single standard-position coset**
`qμ_n` (the "equally-spaced" case, `q^2 ∈ μ_n`) reduces to the subgroup by the domain-scaling bijection
`x ↦ q^{-1}x`, which is itself a Hamming isometry preserving degree — so the covered strip transfers *for
a single coset*. But a **genuine two-arc twin coset** (two cosets of the order-`n/2` subgroup, HLP's actual
FRI object) is **not** a single coset and does **not** reduce this way. The audit conflates the two under
"coset," tests both numerically for the isometry (which holds trivially, `z^d ≠ 0`), and then imports the
`Λ₀` *count* to both — which is only licensed for the single-coset case.
**Impact:** the deployed `(0.169, 0.207)` is claimable *iff* Stwo's commitment domain is a single
standard-position coset (reducible to `μ_n`) OR the covered-strip theorem is independently extended to the
two-arc twin coset. The audit establishes neither; it asserts it via the isometry. **Fix:** replace §5.4's
"the isometry transfers `Λ₀`" with the domain-scaling reduction, and state explicitly that it covers only
the single-coset case; flag the genuine-twin-coset `Λ₀` as an inherited open item (a *covered-strip*
question, not a transport one).

### F-A — the isometry onto a STANDARD RS code is SOUND. [confirming]
(i) `z = x+iy` is a norm-1 element of `F_{p²}` (`N(z) = x²+y² = 1 ≠ 0`), a unit; on any coset/twin-coset
the points are `q·ζ^i` with `q` a unit, still units; so `z^d` is nowhere-zero and `Φ = z^d ⊙ ·` is a
bijective diagonal map with `Φ(v)_i = 0 ⟺ v_i = 0` — support-preserving, hence a Hamming isometry
(all weights, all distances, all list sizes at all radii). Airtight.
(ii) The bivariate-vs-univariate worry (route 1b crux) is genuinely answered: over `F_{p²}`, via
`x=(z+z^{-1})/2, y=(z−z^{-1})/2i`, the circle code `{p(x)+y q(x)}` *is* the Laurent code
`span{z^j : −d ≤ j ≤ d}` — a univariate object; the `x²+y²=1` relation is exactly what makes `(x,y)↦z`
an isomorphism onto `μ_n`, leaving **no** bivariate residue. `Φ(z^j) = z^{j+d}`, `j ∈ {−d..d}`, so
`Φ(C) = span{z^0,…,z^{2d}} = ` degree-`≤2d` polynomials in `z` on `D` = the **literal**
`RS[F_{p²}, D, K]`, `K = 2d+1`. Not a look-alike; it is the standard RS code the `Λ₀` theorem is stated
for. Verified numerically 18/18 (ranks `=K`), though the equality itself is exponent arithmetic (see F-D).

### F-B — the dimension is SOUND, no doubling and no compensating halving; F3 was a mislabel. [confirming — the strongest part of the audit]
The Riemann–Roch space `{p(x)+y q(x) : deg p ≤ d, deg q ≤ d−1}` on the genus-0 circle has dimension
`(d+1) + d = 2d+1 = K` — and this is the deployed message dimension. In the Laurent picture it is the
window `{−d..d}`, of **width `2d+1 = K`**. F3 wrote "a symmetric Laurent poly of degree `<k` … lives in a
two-sided RS of one-sided dimension `≈2k`." Reconciled: F3's `k` is the half-window (the "degree" `d`),
and its "`≈2k`" is the window **width** `2d+1` — which **equals** the message dimension. There is no
inflation: the message dimension was `2d+1` all along; F3 compared the RS dimension `2d+1` against the
wrong baseline (the scalar "degree" `d`) and read the ratio as a doubling. The audit does **not** halve
elsewhere to compensate — it uses `K = 2d+1` consistently as *both* the message dimension and the RS
dimension the isometry lands on, and reads the strip at `ρ = K/n`.
**Source check (route 5, decisive):** the HLP `L_N(F)` space is `p_0(X) + Y·p_1(X)` with
`deg p_0 ≤ N/2`, `deg p_1 ≤ N/2−1`, **dimension `N+1`** (zksecurity Circle-STARKs II; RareSkills;
matching HLP). With `N = 2d` this is exactly `2d+1 = K`. So the deployed dimension convention the audit
uses is **verified**, not merely corpus-reconstructed. `ρ = K/n = 1/2` is the honest deployed rate, and
`(0.169, 0.207)` is the abstract-code strip at that same rate — the right rate, not a `2×`-off rate.

### F-C — the F_p-rational subcode step is SOUND (containment direction correct). [confirming]
A circle point has `x, y ∈ F_p`; the deployed code evaluates `p, q ∈ F_p[x]`, so its codewords are
`F_p`-valued and it is the `F_p`-subspace (F_p-dim `2d+1`) of the full `F_{p²}` circle code (F_{p²}-dim
`2d+1`) — a genuine **subcode** (`p^K` codewords inside `(p²)^K`; measured §3B). For any subset `S ⊆ C`
and radius `r`, `|B(y,r) ∩ S| ≤ |B(y,r) ∩ C|`, so `Λ_max(deployed) ≤ Λ_max(RS[K]) = Λ₀(K)` — the
soundness-safe `≤` direction, at the same `K`. It is a subcode, not a quotient/projection; the direction
is right. Measured `F_p`-rational list strictly `<` (§3C), consistent.

### F-D — test (A) is a TAUTOLOGY; B/C confirm the lemma's own mechanism, not an independent consequence. **MINOR**
`monomial_twist` multiplies row `z^j` pointwise by `z^d`, yielding `z^{j+d}`; for `j ∈ {−d..d}` these are
`z^0..z^{2d}`, which are **literally** the rows `onesided_gen` builds. So "`rowspace(z^d⊙C2)==rowspace(RS[K])`"
is true by exponent arithmetic, independent of any data — it verifies only linear independence
(`rank=K`, a mild check that `D` carries the window) and the identity `z^{-d}·z^j = z^{j-d}`. It does
**not** independently test the load-bearing identification "deployed Stwo code = two-sided window `{−d..d}`"
— that is asserted (built by fiat in `twosided_gen` / `fp_rational_codewords`), not measured.
Test (B)'s "`weight-dist(C2)==weight-dist(RS[K])`" is **guaranteed** by the isometry (a diagonal
weight-preserving bijection), so it confirms the lemma's mechanism rather than an independent fact; its
genuinely informative content is the `F_p`-sub-multiset check. (C) likewise. Also: every measured cell is
at `ρ = K/n ∈ {3/4, 3/8, …}`, **never at the deployed `ρ = 1/2`** — acceptable because the lemma is
rate-independent, but the numerics corroborate the *algebra*, not the deployment. **Not a defect in the
math**; a correction to the presented evidentiary weight ("MEASURED, 18/18" oversells a tautological rank
identity).

### F-E — HLP unfetched, but the identification and convention are CORROBORATED at secondary source. [confirming / upgrade]
`eprint.iacr.org/2024/278` is Cloudflare-blocked (confirmed again this session), but secondary sources
(zksecurity Circle-STARKs I/II, RareSkills, ChainSafe) pin exactly the structure the audit assumes:
`L_N = span{1,X,…,X^{N/2}} ⊕ Y·span{1,…,X^{N/2−1}}`, dim `N+1 = 2d+1`; the trace domain is a
standard-position / twin coset closed under the group inverse `(x,y)↦(x,−y)`. So the audit's `[UNVERIFIED
source]` label is appropriately cautious but the reconstruction is **correct** — the reversal does not
secretly depend on an unverified `d+1`-vs-`2d+1` slip; the real convention is the `2d+1` the audit uses.
The convention-independence claim (§0 "robustness") is real: any contiguous window on a unit domain is
monomially a one-sided RS of its own width. Residual: the *twin-coset* structure (F-1) is confirmed to be
the deployed domain, which is what makes F-1 load-bearing rather than moot.

### F-6 — soundness gate unchanged; "claimable" means list-size only. [inherited, honestly fenced]
The audit is explicit (§0, §4, §5.1) that this is a **list-size** transport; the list-size→proximity-gap
soundness conversion stays self-averaging-gated with the FRI-native route closed
(`descent_e2_dial_attempt.md`), exactly as for Goldilocks/ethSTARK. So "the Stwo strip is claimable"
must be read as "claimable list-size budget past Johnson," not a deployable soundness radius. This is
correctly fenced and I do not disturb it — but it is the second reason the bare word "claimable" reads
stronger than the result.

---

## Re-derivation (the two cruxes, from scratch)

**Isometry + landing on standard RS.** Domain `D ⊆ F_{p²}^×` (subgroup, coset, or twin coset — all units).
Circle code degree `d`: `C = {Σ_{j=−d}^{d} c_j z^j}` on `D`, dim `K = 2d+1` over `F_{p²}` (the full code;
the deployed one is its `F_p`-rational subcode). Let `Φ(v)_i = z_i^{d}·v_i`. Since `z_i ≠ 0`, `Φ` is a
bijective diagonal linear map with `supp(Φv) = supp(v)`; hence `wt(Φv)=wt(v)` and `d_H(Φu,Φv)=d_H(u,v)`
for all `u,v` — a Hamming isometry, so it carries every ball bijectively and preserves
`Λ(·,r) = max_y |B(y,r) ∩ ·|` at every `r`. `Φ(z^j) = z^{j+d}`, `j+d ∈ {0,…,2d}`, so
`Φ(C) = span{z^0,…,z^{2d}} = RS[F_{p²}, D, K]` (degree-`<K` polynomials in `z` on `D`). Therefore
`Λ_max(C) = Λ_max(RS[F_{p²}, D, K])`, and for the `F_p`-rational subcode `C_0 ⊆ C`,
`Λ_max(C_0) = Λ_max(Φ C_0) ≤ Λ_max(RS[F_{p²}, D, K])` since `Φ C_0 ⊆ RS` as a set of codewords. ∎
The covered-strip theorem then supplies `Λ_max(RS[F_{p²}, D, K]) = Λ₀(K)` — **but only for `D` a subgroup
`μ_n`** (`audit_norm_per_rung_PROMOTED.md` §1) or a single coset (domain-scaling reduction); the two-arc
twin coset is out of the theorem's proved scope (F-1).

**Dimension / rate.** `dim{p(x)+yq(x)} = (d+1)+d = 2d+1 = K = N+1` (HLP `L_N`, `N=2d`; source-verified).
Deployed rate `ρ = K/n`. For Stwo `ρ = 1/2 ⟹ K = n/2 ⟹ d ≈ n/4`, window `{−n/4..n/4}` of width `n/2 = K`.
The strip `(γ*, γ_J)` with `γ* = (1+log₂n)/(2 log₂ p²)` is read at this `ρ`; at `n=2²⁰, ρ=1/2`,
`γ* = 21/124 = 0.1694`, giving `(0.169, 0.207)`. No `2×` enters; `K` is the message dimension AND the RS
dimension AND the rate numerator, consistently.

---

## Ledger

| claim under audit | judge status |
|---|---|
| `z^d ⊙ ·` is a Hamming isometry (nowhere-zero on units, incl. twin coset) | **SOUND** (F-A) |
| target is the *literal* standard `RS[F_{p²}, D, K]`, not a bivariate look-alike | **SOUND** (F-A) — over `F_{p²}` the circle code is univariate Laurent in `z` |
| deployed message dim `= K = 2d+1`, no doubling, no compensating halving; F3 was a mislabel | **SOUND, SOURCE-VERIFIED** (F-B) — HLP `L_N` dim `N+1=2d+1` |
| deployed `F_p`-rational code is a subcode ⟹ `Λ_max ≤ Λ₀(K)` | **SOUND** (F-C) — containment direction correct |
| `(0.169,0.207)` read at the deployed rate `ρ=K/n=1/2` | **SOUND** (F-B) — correct rate |
| `Λ_max(RS[twin-coset, K]) = Λ₀` transferred "because the isometry lands on the same domain" | **NON-SEQUITUR** (F-1) — isometry ⇏ covered-strip count on a two-arc twin coset |
| test (A) `rowspace(z^d⊙C2)==RS[K]` "MEASURED 18/18" | **TAUTOLOGY** (F-D) — exponent arithmetic; informative only as `rank=K` |
| tests (B)/(C) weight/list equality "confirm the isometry" | **GUARANTEED by the lemma** (F-D); genuine content = `F_p` sub-multiset; never at `ρ=1/2` |
| HLP 2024/278 `[UNVERIFIED]`, lemma convention-independent | **corroborated at secondary source** (F-E) — the `2d+1` convention is the real one |
| soundness conversion self-averaging-gated (list-size only) | **inherited, honestly fenced** (F-6) |
| **the deployed Stwo strip is CLAIMABLE** | **CLAIMABLE AS A LIST-SIZE BUDGET, modulo the twin-coset covered-strip count (F-1) + soundness gate (F-6)** |

**Bottom line.** The status reversal **survives**: the transport lemma is correct, F3's alleged `~2k`
list inflation is a genuine mislabel (window width = message dimension = `K`, verified at source), and the
isometry lands the deployed code, as a subcode, inside the *standard* `RS[F_{p²}, D, K]` at the deployed
rate — so the **list-size transport caveat is discharged**. What "CLAIMABLE" should not paper over: the
deployed domain is a twin coset, and the audit imports the `Λ₀` *count* to it by a non-sequitur (§5.4)
rather than by the valid single-coset domain-scaling reduction or a genuine twin-coset covered-strip
proof; plus the inherited soundness gate. Downgrade the headline from "claimable" to "**claimable
list-size budget, up to the covered-strip theorem's domain scope and the standing soundness gate**," fix
§5.4's justification, and relabel test (A) as a rank/consistency check rather than a measurement of the
claim.
