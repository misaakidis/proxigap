# THE PRIZE, RIGOROUSLY — ROUND 18: the structured sector closed at the corrected thresholds
**2026-08-15.** Instruction: prove the prize.

> **The prize is not proved.** What this round does prove is the **whole structured half** of the
> safe half at the corrected thresholds: the tower's descent is exact and unconditional (R1), the
> surplus splits across the isotypic components and the aligned sector exists only when `m | σ`
> (R2), and every structured stratum at `σ = s*` is under budget — quotient `2^{123.1}`, partial
> alignment `2^{118.7}`, fibre `2^{22.8}`, against `2^{127}` (R3). What remains is exactly the
> **non-aligned sector**, and the round closes by measuring how far the only surviving generic
> method now is: the union bound over lines is short by a factor **2.26** at rate 1/8 (3.26 at
> 1/16, 5.58 at 1/4) — against **4.1×10³–3.7×10⁴** at the old thresholds (R4). The problem did not
> get solved; it got four orders of magnitude smaller.

`HANDOFF.md` untouched per instruction.

---

## 1. Theorem R1 — the descent is exact, and needs no hypothesis

> **Theorem R1.** Let `m | n`, `s = n/m`, and let `A ⊆ μ_n` be a union of cosets of `μ_m` lying
> over `S ⊆ μ_s`. Decompose every word by isotypic component,
> `f = Σ_{c<m} x^c f_c(x^m)`, `P = Σ_{c<m} x^c P_c(x^m)` with `deg P_c < k_c := ⌈(k−c)/m⌉`. Then
>
> > `f` agrees with `P` on `A` **⟺** for every `c`, `f_c` agrees with `P_c` on `S`
> > (as words of length `s` against `RS[μ_s, k_c]`).

*Proof.* Fix `y ∈ S`. Its coset is the `m` distinct roots `x` of `x^m = y`. Agreement at all of
them says `Σ_c x^c u_c = 0` for each such `x`, where `u_c := f_c(y) − P_c(y)`. The matrix `(x^c)`
is Vandermonde in `m` distinct nodes, hence invertible, so `u_c = 0` for every `c`. ∎

Round 17's P-P3 proved this under `a ≥ k/m`; the Vandermonde is on **one** coset, so no hypothesis
is needed. The exclusion descends with it: the pair is jointly explained on `A` iff both `f₁,f₂`
have every component `S`-close.

> **Corollary R1′.** `Σ_c k_c = k`, so with `|A| = am` and `σ_c := a − k_c` the level-`s` surpluses
> satisfy **`Σ_{c<m} σ_c = am − k = σ`**: *the surplus is a conserved quantity, distributed across
> the `m` isotypic components.* A direction is witnessed by `A` only if **every** component has
> rank `≤ 1` on `S` and at least one has rank exactly `1` — so the aligned count is bounded by the
> level-`s` count of **any one** component, and is maximised when the pair is a pure pullback (all
> other components zero, hence vacuously close).

## 2. Theorem R2 — when the aligned sector exists at all

> **Theorem R2.** An `m`-aligned witness has `|A| = am`, so it exists only if `m | |A| = k + σ`.
> Since `k = n/2^i` is a power of two and `m ≥ 2` is a power of two dividing `k`, this forces
> **`m | σ`**. In particular, if `σ` is **odd** there is no `m`-aligned witness of the minimal size
> at any level `m ≥ 2`.

All four corrected thresholds are odd — `s* = 4113, 4097, 4097, 2049` — and this is not luck:
`s* = m_max + 1` with `m_max` a power of two whenever the tower binds. **The threshold sits exactly
one coordinate past the last surplus the tower can use.** (This does *not* by itself prove safety:
an attack at surplus `m > σ` reaches our radius by monotonicity. The parity statement explains the
*shape* of the answer; §3 is what bounds it.)

## 3. Theorem R3 — every structured stratum is under budget at `σ = s*`

The classification is complete: by R1 a structured witness is (level `m`, base surplus `σ_s`,
`e` unaligned extras) — Round 17's P-P3 — or a fibre/class-exchange witness — Round 17's P-P2.
Evaluated at the corrected thresholds (`lgamma`-exact, `b = 255`):

| rate | `s*` | `|A| = k+s*` | quotient `max_{m ≥ s*} C(n/m,k/m+1)` | partial alignment | fibre `(n/m−1)n` | entropy floor | budget |
|---|---|---|---|---|---|---|---|
| 1/2 | 4113 | 528401 (odd) | **`2^{123.1}`** | `2^{118.7}` | 0 | `2^{−40.9}` | `2^{127}` |
| 1/4 | 4097 | 266241 (odd) | `2^{100.8}` | `2^{−48.3}` | `2^{20.0}` | `2^{−187371}` | `2^{127}` |
| 1/8 | 4097 | 135169 (odd) | `2^{68.1}` | `2^{−114.1}` | `2^{21.6}` | `2^{−463124}` | `2^{127}` |
| 1/16 | 2049 | 67585 (odd) | `2^{85.9}` | `2^{−78.4}` | `2^{22.8}` | `2^{−160619}` | `2^{127}` |

> **Theorem R3.** At each corrected threshold every structured stratum is strictly under `2^{127}`.
> The binding one is the quotient sector at rate 1/2, with **3.9 bits** of margin; every other
> stratum has ≥ 26 bits. **The safe half is therefore proved on the structured sector.**

Two readings worth keeping. (i) The corrected thresholds are *defined* as one past the last unsafe
tower level, so the quotient column being under budget is by construction — the content is R1+P-P2+
P-P3, i.e. that the classification is **complete**, not that the numbers are small. (ii) Rate 1/2
is tight twice over: 3.9 bits on the quotient term and 17 coordinates on the entropy term. It is
the rate to attack if one wants to move `δ*`.

## 4. Theorem R4 — the generic sector, and how far the union bound now is

What remains is the **non-aligned sector**: witnesses that are not (partially) coset-aligned at any
level. The only generic method is the union bound over lines. Its exact criterion:

> **Theorem R4.** With `β` the moment order, the union bound over the `q^{2L}` lines certifies
> `max B < β` iff `β·|log₂(qμ)| > 2Lb` and `βs ≤ 2L` (the ambient rank ceiling). The two are
> compatible iff **`σ·b ≤ |log₂(qμ)| = (σ−1)b − log₂C(n,t)`**, i.e. iff `b + log₂C(n,t) ≤ 0` —
> **false at every radius and every rate.** The method is permanently dead; its *shortfall* is the
> factor `σb / |log₂(qμ)|`.

That factor is what moved:

| rate | shortfall at the **old** `t*` | shortfall at the **corrected** `t*` |
|---|---|---|
| 1/2 | `6.7×10³` | `2.6×10⁴` (entropy-bound rate; unchanged in kind) |
| 1/4 | `4.4×10³` | **5.58** |
| 1/8 | `4.1×10³` | **2.26** |
| 1/16 | `3.7×10⁴` | **3.26** |

Concretely at rate 1/16: the union bound needs moment order `β ≈ 2Lb/|log qμ| = 3113`; the rank
ceiling gives `β ≤ 2L/s = 959`. **Short by 2.26–5.6×, not by four orders of magnitude.**

**Where the remaining factor lives, exactly.** For `β > 2L/s` the bound counts every `β`-tuple of
`(T_i, γ_i)` as contributing `q^{2L−R}` planes with `R = 2L` — i.e. it counts the **zero plane**,
which is not a plane. Only tuples whose constraint system is rank-deficient (`R ≤ 2L−2`) contribute
a genuine 2-plane. So the entire remaining gap is the **overcount of infeasible configurations**,
and closing it needs a bound on

> `#{ β-tuples of witness sets whose constraint system has rank ≤ 2L−2 }`,

a rank-deficiency count over the divisor arrangement. The required saving is a factor
`q^{2L(1−1/2.26)}` at rate 1/8 — large, but now a *finite, stated* deficit rather than a
structural impossibility.

## 5. What is proved, and what is not

**Proved this round.** R1 (exact unconditional descent), R1′ (surplus conservation across isotypic
components), R2 (alignment requires `m | σ`; the thresholds are odd), R3 (every structured stratum
under budget at the corrected thresholds — the safe half on the structured sector), R4 (the union
bound's exact criterion, its permanence, and its new shortfall).

**Not proved: the prize.** The non-aligned sector is open. It now requires only
`max B ≤ 2^{127}` against a mean of `2^{−160619}` (rate 1/16) — a max-versus-mean of `2^{160746}`,
against `2^{20.4}` at the old threshold — but no method reaches it. The one that comes closest is
short by `2.26`.

## 6. Round 19 registration

1. **The stratified union bound.** Count `β`-tuples by constraint rank; only `R ≤ 2L−2` contributes.
   *Kill criterion:* if the rank-deficient tuple count is not smaller than the full count by
   `q^{2L(1−1/2.26)}`, the union bound is dead for good and the generic sector needs a
   non-counting method.
2. **Rate 1/2 first.** It is the tight rate (3.9 bits, 17 coordinates) and the only one where the
   entropy floor still binds. A sharper quotient-sector count there moves `δ*` immediately.
3. **The 256-dimensional lattice** (corpus synthesis §5): bound
   `#{v ∈ {−1,0,1}^{256} ∩ L_p ∖ antipodal span}` — the structured sector's list-side twin, now
   finite-dimensional.

## 7. Fences

R1 and R1′ are complete proofs. R2 is a complete proof of the divisibility statement; the parity
remark about the thresholds is an observation about the corrected table, not a safety argument
(monotonicity lets attacks at larger surplus reach the radius, which is why §3 and not §2 is the
bound). R3's rows are `lgamma`-exact arithmetic on the banked `(k, s*)`; the "partial alignment"
column uses the P-P3 envelope with `⌈σ/m⌉` and is an upper bound on that stratum only; the
completeness of the stratification is R1 + P-P2 + P-P3 and is **not** proved to exhaust all
witnesses — the non-aligned sector is precisely what it does not cover. R4 is a statement about a
method. **The prize is not proved.** `HANDOFF.md` untouched per instruction.
