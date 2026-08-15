# THE PRIZE, RIGOROUSLY — ROUND 16: the threshold table is wrong at three rates
**2026-08-15.** Instruction: take inspiration from coding-theory bounds; capture technique,
intuition and equations from the literature and reason about the transfer. The transfer that
mattered was not a bound — it was a **construction**, and it refutes this thread's own threshold.

> **The prize is not proved, and the threshold this thread has been defending is too high.**
> Instantiating the Krachun–Kazanin–Haböck near-capacity construction (ePrint 2026/782, Appendix
> A — already in `refs/`, never instantiated at the prize's own parameters) gives, for **every**
> prize field, an explicit pair `(u₀,u₁)` on the smooth domain with
>
> | rate | `t*` claimed | attack radius | `ε_mca` there | verdict |
> |---|---|---|---|---|
> | 1/2 | 520175 | 516096 | `2^{−131.9}` | survives, by **3.9 bits** |
> | 1/4 | 783074 | **782336** | **`2^{−50.9}`** | **REFUTED** by 738 coordinates |
> | 1/8 | 915243 | **913408** | **`2^{−117.8}`** | **REFUTED** by 1835 |
> | 1/16 | 981631 | **980992** | **`2^{−83.2}`** | **REFUTED** by 639 |
>
> By monotonicity of `ε_mca` in `δ` (Lemma A1, Round 1), `ε_mca(t*) > 2^{−128}` at rates 1/4,
> 1/8, 1/16: **the safe half is false there, and (★₂) with it.** The corrected threshold table
> is §3. The construction is verified **exactly** at four small cells (§4): the measured bad-slope
> count equals `C(s,r)` on the nose, at cells where the entropy floor is as low as `6.5×10^{−18}`.

`HANDOFF.md` untouched per instruction. Web search was used this round at the user's explicit
instruction, lifting the standing no-search constraint.

---

## 1. What the literature scan was looking for, and what it found

The registered Round-16 aim was upper-bound technique. The scan (`§6`) says plainly that no such
technique exists for a *fixed* domain: every list-size upper bound in the literature is either
(a) vacuous at our radius (Johnson), (b) conditional on the evaluation points being **random or
generic** (GM-MDS / higher-order MDS / randomly-punctured RS), or (c) obtained by passing to a
**subcode** (subspace designs) or a **different code** (folded RS, multiplicity codes). What the
scan *did* return is the other side: the near-capacity failure constructions, which live exactly
on our domain — multiplicative subgroups of prime fields — and which this thread had never
instantiated.

## 2. Theorem P-O1 — the KKH family at fixed parameters

> **Theorem P-O1.** Let `p ≡ 1 (mod n)`, `𝒟 = μ_n ⊂ 𝔽_p^×` with `n = 2^ν`, and `𝒞 = RS[𝔽_p,𝒟,k]`
> (polynomials of degree `< k`). Let `m` be a power of two with `m | k`, and put
>
> > `s := n/m`,  `r := k/m + 1`,  `t := n − rm = n − k − m`  (surplus exactly `m`).
>
> Then there exist `u₀, u₁ ∈ 𝔽_p^𝒟` and a set `Λ ⊆ 𝔽_p` with
> `|Λ| ≥ ½·min( C(s,r), p/((r−1)m) )` such that
>
> 1. `Δ(u₀+λu₁, 𝒞) ≤ t/n` for every `λ ∈ Λ`;
> 2. `Δ(u₁, 𝒞) > t/n`  — so **no** witness set jointly explains the pair;
>
> hence every `λ ∈ Λ` is MCA-bad and **`ε_mca(𝒞, t/n) ≥ |Λ|/p`**.

*Proof.* Let `G := {x^m : x ∈ 𝒟} = μ_s`. For `S ⊆ G` with `|S| = r` put
`v_S(Y) := ∏_{y∈S}(Y−y)` and `w_S(Y) := Y^r − v_S(Y)`, of degree `≤ r−1`; `S ↦ w_S` is injective.
Viewed in `x` through `Y = x^m`, the `w_S(x^m)` are polynomials of degree `≤ (r−1)m`, so any two
of them agree in at most `(r−1)m` points of `𝔽_p`. By the evaluation-spreading lemma
(KKH Lemma 3, proved in [BCH⁺25 §6]) there is `ζ ∈ 𝔽_p ∖ G` with
`|{w_S(ζ) : |S| = r}| ≥ ½ min(C(s,r), p/((r−1)m))`. Set

> `u₀(x) := x^{rm}/(x^m − ζ)`,  `u₁(x) := 1/(x^m − ζ)`,  `λ_S := −w_S(ζ)`,
> `q_S(x) := (w_S(x^m) − w_S(ζ))/(x^m − ζ)`.

`q_S` is a polynomial of degree `≤ (r−2)m = k − m < k`, so `q_S ∈ 𝒞`. Then

> `u₀ + λ_S u₁ − q_S = (x^{rm} − w_S(x^m))/(x^m − ζ) = v_S(x^m)/(x^m − ζ)`,

which vanishes at every `x ∈ 𝒟` with `x^m ∈ S` — that is, on `r` cosets of `μ_m`, i.e. `rm`
points. So the agreement is `≥ rm = n − t`, giving (1). For (2): if `u₁` agreed with `P ∈ 𝒞` on
`A ⊆ 𝒟`, then `P(x)(x^m−ζ) − 1` vanishes on `A` and is a nonzero polynomial of degree
`≤ (k−1)+m = rm−1`, so `|A| ≤ n−t−1`. Hence `u₁` is not `(S,t/n)`-close for any `|S| ≥ n−t`, so
for each `λ_S` the witness set fails to explain the pair jointly, and `λ_S` is bad in the sense of
[ABF26] Def 4.3. ∎

**The feasibility constraint is what fixes the surplus.** `q_S ∈ 𝒞` forces `(r−2)m ≤ k−1`, i.e.
`r ≤ ⌊(k−1)/m⌋ + 2`; the largest admissible `r` gives surplus `rm − k`, which equals **exactly
`m`** when `m | k`. So the family reaches surplus `m` — no better and no worse — for every power
of two `m | k`, with `≈ C(n/m, k/m+1)` slopes. That single line is the whole quantitative content:

> **`KKH(m) := ½ min( C(n/m, k/m+1), q/(k) )` bad slopes at surplus `m`.**

## 3. The corrected threshold table

`ε_mca` is non-decreasing in `δ` (Lemma A1), so an unsafe radius makes every larger radius unsafe.
A radius of surplus `σ` is therefore unsafe as soon as **some** power of two `m ≥ σ` has
`KKH(m) > ε*q = 2^{127}`. With `m_max` the largest such `m`, the threshold surplus obeys
`s* ≥ m_max + 1`, and the true `s*` is the max of that and the entropy-floor requirement:

| rate | `s*` (entropy floor) | `m_max` (KKH) | **`s*` corrected** | **`t*` corrected** | was | binding mechanism |
|---|---|---|---|---|---|---|
| 1/2 | 4113 | 4096 | **4113** | **520175** | 520175 | entropy floor (KKH 16 short) |
| 1/4 | 3358 | 4096 | **4097** | **782335** | 783074 | **KKH family** |
| 1/8 | 2261 | 4096 | **4097** | **913407** | 915243 | **KKH family** |
| 1/16 | 1409 | 2048 | **2049** | **980991** | 981631 | **KKH family** |

These are **upper bounds on `δ*`** (necessary conditions), exactly like the entropy floor was.
Whether they are attained needs the safe half at the corrected radius — now against *two*
mechanisms rather than one.

**Four structural consequences.**

1. **The binding mechanism changes at three rates.** The entropy floor is no longer what decides
   `δ*` at rates 1/4 and 1/8 — a *structured* family is, and by a wide margin (at rate 1/8 the
   floor at the corrected radius is astronomically below `2^{127}` while `KKH(4096) = 2^{137.2}`).
   The season's "`max B = max(entropy floor, structured ceiling)`" is right in *shape*; the
   structured ceiling was measured at `≤ 2^{25}` and is in fact `≥ 2^{137}`.
2. **The half-coordinate law survives, but only at rate 1/2.** There, `t*` is entropy-set and sits
   just **16 coordinates** below the KKH ceiling — the two mechanisms nearly coincide.
3. **(★₂) is false at rates 1/4, 1/8, 1/16.** Round 15's corrected target is not merely open
   there; it has an explicit counterexample. What remains open is (★₂) at the *corrected* radii.
4. **The character of the open problem changes.** At the corrected radii the entropy floor is
   `log₂(qμ) = −40.9 / −187371 / −463124 / −160619` at rates 1/2 / 1/4 / 1/8 / 1/16: outside rate
   1/2 it is not merely below the allowance, it is **irrelevant by five orders of magnitude in the
   exponent**. So the safe half is no longer a *concentration* statement (max vs a large mean) but
   a *completeness* statement — "no mechanism beats `KKH(m)`" — at three of the four rates. Round
   15's `2^{20.4}`-sharpness barrier applied to the entropy-set threshold and **evaporates** with
   it; only rate 1/2 keeps the entropy character, and there the slack is 167.9 bits.

## 4. Verification (exact — `experiments/prize_round16_kkh_20260815.py`)

The construction is built explicitly over `𝔽_p` and its bad-slope count is measured by the
**independent** Round-15 shortening-lattice engine (which computes MCA-badness from
`dim W(T) = 1`, with the joint-explanation exclusion, and knows nothing about the construction).
Data: `notes/data_prize_round16_kkh.txt`.

| cell | `C(s,r)` | distinct `λ_S` | **measured `B`** | entropy floor | `B`/floor |
|---|---|---|---|---|---|
| `p=65537, n=16, k=6, m=2, s=8, r=4, t=8, σ=2` | 70 | 70 | **70** | 0.196 | 357 |
| `p=65537, n=16, k=10, m=2, s=8, r=6, t=4, σ=2` | 28 | 28 | **28** | 0.0278 | 1008 |
| `p=12289, n=16, k=6, m=4, s=4, r=3, t=4, σ=6` | 4 | 4 | **4** | `6.5×10^{−18}` | `6.2×10^{17}` |
| `p=40961, n=32, k=26, m=2, s=16, r=14, t=4, σ=2` | 120 | 120 | **120** | 0.878 | 137 |

Every predicted slope is measured bad, and the counts match `C(s,r)` exactly — the evaluation
`ζ = 2` already separates all the `w_S(ζ)` at these cells, so the Lemma-3 factor `½` is not even
needed there. **The third row is the one that matters for the season's model**: at surplus 6 the
entropy floor is `6.5×10^{−18}` and the adversary still gets `B = 4`. The bad-slope count of this
family does not track the floor at all — it tracks `C(n/m, k/m+1)`.

## 5. What this does to the earlier rounds

- **P-A (Round 1, the unsafe half) stands.** It proves unsafety *above* `t*`; unsafety at lower
  radii does not contradict it. Its threshold `t*` was, however, presented as *the* answer, and
  that presentation is now wrong at three rates.
- **The "two mechanisms and nothing else" measurement stands as a measurement and fails as an
  extrapolation.** The `n = 16, q = 97` sweeps could not see this family: at `n = 16` the only
  powers of two `m | k` are tiny and `C(n/m, k/m+1)` never exceeds the trivial `q+1`. The
  mechanism is **not separable at `n = 16, q = 97`** — there `C(n/m, k/m+1) ≤ 70` against a
  trivial ceiling of `q+1 = 98`, so the family cannot be told apart from the ceiling or from the
  floor, while at `n = 2^{20}` it is `2^{137}`. This is exactly the failure mode the `k=2`
  rigidity lesson warned about: the small cells could not see the mechanism that decides the
  prize.
- **P-G2's coset charge (`≤ 2^{25}` for all subgroup-structured badness) is contradicted** by
  `KKH(m) ≥ 2^{137}` at rate 1/8, since this family *is* subgroup-structured (the agreement set is
  a union of `r` cosets of `μ_m`). Its hypotheses must exclude this family; **flagged for audit**,
  not silently retracted — the audit is Round 17's first task.
- **Round 15's no-go results are unaffected** (they are statements about method classes).

## 6. The transfer ledger — what was mined, and where each technique lands

| technique (source) | what it gives | transfer to the prize |
|---|---|---|
| **Higher-order MDS `MDS(ℓ)`** (Brakensiek–Gopi–Makam): generic intersection `dim(W_{A₁}∩…∩W_{A_ℓ}) = max_{partitions} Σ_i|∩_{j∈P_i}A_j| − (s−1)k` | exact intersection dimensions for *generic* generator matrices | **the language of our shortening lattice**: `dim W(T) ≥ 1` is a rank deficiency of `k+s` columns; `B > 0` measures how far `W` is from MDS |
| **`MDS(ℓ+1) ⟺ C^⊥` is LD-MDS(`≤ℓ`)** + generalized Singleton `Σ_{i=0}^{L} wt(c_i−y) > L(n−k)` | a code meeting it has list `≤ L` | at `t*` it would give `B ≤ ⌈t/(s−2)⌉ = 127/234/406/**698**` — **false by `2^{97}`** against the floor `2^{106.6}` |
| **GM-MDS / generic RS achieves capacity** | generic evaluation points are `MDS(ℓ)` for all `ℓ` | needs `q ≥ exp(Õ(n/ε))`; the prize has `1/ε = n/s* = 255…744`, so even the *linear-field* results need `q ≥ 2^{Ω(1/ε)} = 2^{Ω(744)}` — the prize field `2^{255}` is **too small by orders of magnitude** |
| **Johnson / Fisher double count** | `r ≤ (m−a)/(m²/n − a)` for witness sets of size `m` with pairwise overlap `≤ a` | needs `a < m²/n = 4274` (rate 1/16) but the covering radius of an MDS code forces `a ≥ k = 65536`: **vacuous by `kn/m² = 1.97/3.90/7.73/15.33`**, and at the entropy-typical overlap it degenerates to the tautology `r ≤ r·n/(n−m)` |
| **BKR subspace polynomials** (`P_V(X) = X^{2^d} + Σb_iX^{2^i}`: many roots, sparse) | super-polynomial RS lists over `𝔽_{2^m}`, additive domains | the **multiplicative analogue is exactly `∏_{x∈H}(X−cx) = X^{|H|} − c^{|H|}`** — binomials; sparsity ⟺ coset structure. This is the KKH family, and it is what §2 instantiates |
| **Subspace designs / periodic subspaces** (Guruswami–Kopparty) | list confined to a `(k,s,r)`-periodic subspace, killed by an evasive **subcode** | needs to *change the code*; the prize fixes `𝒞` |
| **Folded RS / multiplicity codes** | capacity with `O(1/ε)` lists | folding by `h` needs `t < n/h`, i.e. `h < n/t = 1.068`: **only `h = 1`** at `δ ≈ 0.936` |
| **Syndrome-space + witness reduction** (arXiv 2605.07595, random linear codes) | CA up to `1−R−ε` without list decoding | same framing as our sparse cone; needs `q ≥ n·2^{O(ε^{−3})} = 2^{O(4×10^8)}` |

**Two numbers worth carrying.** (i) The **sharpness barrier**, in its correct scope: at the
*entropy-set* threshold (rate 1/2, and the now-refuted rate-1/16 `t*`) the allowance sits
`167.9` / `20.4` bits above the floor, so any method binding there must be sharp to within that
much — which excludes every clean combinatorial bound in the table, all of which are either
vacuous or false by `2^{97}`. At the corrected rate-1/4, 1/8, 1/16 radii the floor is gone and the
binding object is structural instead. (ii) The **two grand challenges are decoupled**: at `t*` the
single-word list size is `≈ 2^{20.6}` (first moment) while the MCA count's floor is `2^{106.6}` —
a ratio of `2^{86}`. Solving the list-decoding challenge would not resolve MCA.

## 7. Round 17 registration

1. **Audit P-G2 and the master charge P-H2** against the KKH family — find the hypothesis that
   excludes it and restate the charge with that hypothesis explicit. *Kill criterion:* if no such
   hypothesis exists, retract P-G2's `2^{25}`.
2. **Is `KKH(m)` the true structured ceiling?** Sweep constructions of the same shape (unions of
   cosets of `μ_m` as agreement sets, all `m | n`, all `r`) and ask whether anything beats
   `C(n/m, k/m+1)`. The corrected `δ*` is `max(entropy, KKH)` only if nothing does.
3. **Re-aim the safe half at the corrected radii** — (★₂) at surplus `4113/4097/4097/2049`.
4. **Reconcile with the other thread.** `notes/PROOF_CHAIN_20260814.md` §1 Link 9 already recorded
   "rate 1/16 remains KKH-limited" and a Cho26 universal cap `δ* ≤ 1−ρ−2^{−9}` — which is exactly
   the corrected rate-1/16 bound found here (`m = 2048 = 2^{−9}n`). **The two threads of this
   repository were inconsistent for the whole season and neither checked the other.** Any future
   threshold claim must be checked against both.

## 8. Fences

Theorem P-O1 is a complete proof except for the evaluation-spreading step (KKH Lemma 3, whose
proof is in [BCH⁺25 §6], read at second hand through `refs/DIGEST_kkh_eprint_2026-782.md`, not at
source); at the four verification cells the spreading is not needed because the `w_S(ζ)` are
already distinct for `ζ = 2`, checked exhaustively. The prize-scale counts use `lgamma`-exact
binomials and the banked `(k,s*,t*)`; the field is taken as `b = 255` and the conclusion is stable
for any `b ≤ 256` (`ε` moves by at most one bit, the verdicts by none). The refutation is a
**lower** bound on `ε_mca` at the stated radii — it caps `δ*` from above and says nothing about
whether the corrected radii are safe. The small-cell verification is an identity check on four
cells, not a sweep. The corrected table's `t*` values are upper bounds, not determinations.
**The prize is not proved.** `HANDOFF.md` untouched per instruction.
