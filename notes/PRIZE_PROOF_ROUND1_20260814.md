# THE PRIZE, RIGOROUSLY — ROUND 1: the unsafe half PROVED unconditionally; the safe half reduced to one radius
**2026-08-14.** Instruction: a rigorous geometrical proof that proves, not demonstrates; multiple
rounds allowed. This is round 1, and it delivers **one of the prize's two sides in full**:

> **Theorem P-A (unsafe half, unconditional).** For the prize instance (`𝒞 = RS[𝔽,ℒ,k]`, `n = 2²⁰`,
> `|𝔽| < 2²⁵⁶`, `ε* = 2^{−128}`, `ρ ∈ {½,¼,⅛,1/16}`): for every `δ ≥ (t*+1)/n`, where
> `t* = n−k−s*` is the banked grid threshold, **`ε_mca(𝒞,δ) > 2^{−128}`**, with margins of
> 97 / 59 / 109 / 128+ bits at the four rates.

The proof is elementary, complete below, and uses **no external results** — not Cho26 (whose
referee-pending instantiation it **supersedes** for this half), not the literature: only [ABF26]
Def 4.3 as transcribed in LANDING, MDS dimensions, the modular law, and Paley–Zygmund. Its engine
is geometrical: the flat lattice's saturation, which killed every pair *argument*, is exactly what
makes pair *events* independent — the wall becomes the tool. All five verifiable steps measured in
`experiments/prize_part_a_20260814.py`, all pass. Consequently the **entire remaining prize is one
statement at one radius** (§5). HANDOFF untouched per instruction.

---

## 0. Setting and the statement being proved

`𝒞 = RS[𝔽,ℒ,k]`, `|ℒ| = n`, `q = |𝔽|`, MDS. For `|T| ≤ n−k` write `V_T = 𝒞 ⊕ Coord_T`,
`dim V_T = k+|T|`, surplus `s = n−k−t` at radius `t = ⌊δn⌋`. [ABF26] Def 4.3:
`ε_mca(δ) = max_{f₁,f₂} Pr_{γ∈𝔽}[∃S, |S| ≥ (1−δ)n: Δ_S(f₁+γf₂,𝒞) = 0 ∧ Δ_S((f₁,f₂),𝒞^{≡2}) > 0]`.
Since `V_{T'} ⊆ V_T` for `T' ⊆ T`, the first condition is `∃T, |T| = t: f₁+γf₂ ∈ V_T`, and the
second (for that same `S = T^c`) is `¬(f₁ ∈ V_T ∧ f₂ ∈ V_T)`.

**The prize demands two sides.** This round proves: `ε_mca(δ) > ε*` for all `δ` above the
threshold grid point. What remains open is `ε_mca(δ*) ≤ ε*` at the grid point itself.

## 1. Lemma A1 (monotonicity): `ε_mca` is non-decreasing in `δ`

If `γ` is bad at radius `δ` with witness `S`, then `|S| ≥ (1−δ)n ≥ (1−δ')n` for `δ' ≥ δ` and both
conditions on that same `S` are unchanged — the witness transfers. So each pair's bad set grows
with `δ`, hence `ε_mca(δ) ≤ ε_mca(δ')`. ∎
*(Verified: bad set at `t` ⊆ bad set at `t+1` on 25 lines × 4 radii, no exception.)*

**Consequence.** It suffices to prove unsafety at the single radius `t*+1`; all larger `δ` follow.
Symmetrically, the open safe half needs only the single radius `t*` — see §5.

## 2. Lemma A2 (change of variables) and Lemma A3 (exact measures)

**A2.** Fix `γ ≠ 0`. The map `(f₁,f₂) ↦ (g,f₂)`, `g = f₁+γf₂`, is a bijection of `𝔽^n × 𝔽^n`;
under it a uniform pair becomes a uniform *independent* pair `(g,f₂)`. ∎

**A3.** For uniform `g` and `|T| = |T'| = t ≤ n−k−1`:

- `Pr[g ∈ V_T] = q^{dim−n} = q^{−s}`;
- if `|T∪T'| ≤ n−k`: `Pr[g ∈ V_T∩V_{T'}] = q^{−(n−k−|T∩T'|)}` — positively correlated through the
  overlap;
- **if `|T∪T'| > n−k`: `dim(V_T∩V_{T'}) = dim V_T + dim V_{T'} − dim(V_T+V_{T'}) = 2(k+t) − n`,
  so `Pr[g ∈ both] = q^{−2s} = Pr[g∈V_T]·Pr[g∈V_{T'}]` — the events are *exactly independent*.** ∎

The third bullet is the geometrical heart. At the threshold radius `2t > n−k`, so *almost every*
pair of flats is saturated — and saturation, which made the join `V_T + V_{T'} = 𝔽^n` useless for
pair arguments (the saturation barrier), is by the modular law precisely the statement that the two
membership events carry zero mutual information. **The barrier and the independence are the same
equation read in two directions.** *(Verified exactly: `dim = 2(k+t)−n` on every saturated pair
tested, 40/40.)*

## 3. Lemma A4 (second moment) and Lemma A5 (Paley–Zygmund)

Let `X = Σ_{|T|=t} 1[g ∈ V_T]`, `μ := E[X] = C(n,t)q^{−s}`. Splitting pairs `T ≠ T'` by
`j = |T∩T'|` (the pair is non-saturated iff `j ≥ 2t−(n−k)`):

> `E[X²] ≤ μ + μ² + μ·ν`,  `ν := Σ_{j=2t−n+k}^{t−1} C(t,j)C(n−t,t−j)·q^{−(t−j)}`,

the `μ²` charging all saturated pairs at their exact independent value, and `μν` the correlated
ledger. Writing `i = t−j`: each term is `≤ (tn/q)^i`, so **`ν ≤ 2tn/q` whenever `q ≥ 2tn`**. At the
prize instance `tn ≤ 2⁴⁰` against `q ≈ 2²⁵⁵`: `ν ≤ 2^{−214}`. ∎

**A5.** By Paley–Zygmund, `Pr[X ≥ 1] ≥ (E X)²/E[X²] ≥ μ/(1+μ+ν)`. ∎

*(Verified: `ν` computed exactly and under the bound at every `t`; Monte-Carlo bad-density sits
above the resulting lower bound at all four measured radii.)*

## 4. Lemma A6 (joint explanation is negligible) and Theorem P-A

**A6.** For that same `T`: both `f₁,f₂ ∈ V_T` ⟺ `g ∈ V_T ∧ f₂ ∈ V_T` (subspace containing `𝒞`),
and `g ⊥ f₂` (A2), so `Pr[∃T: g,f₂ ∈ V_T] ≤ C(n,t)·q^{−2s} = μ·q^{−s} ≤ μ·2^{−255}`. ∎

**Theorem P-A.** For `t ≤ n−k−1`:

> `ε_mca(t/n) ≥ (1 − 1/q)·[ μ/(1+μ+ν) − μq^{−s} ]`.

*Proof.* `ε_mca ≥ E_{f₁,f₂}Pr_γ[bad] ≥ (1−1/q)·Pr_{g⊥f₂}[bad | γ≠0]` (max ≥ mean; A2). If
`X ≥ 1` and no `T` jointly explains, then any `T` with `g ∈ V_T` has `f₂ ∉ V_T` and witnesses
badness. So `Pr[bad] ≥ Pr[X ≥ 1] − Pr[∃T: g,f₂ ∈ V_T]`, and A5, A6 finish. ∎

**Instantiation.** At `t = t*+1` (one grid step above the banked threshold), `μ` is the banked
cliff value at `s = s*−1`:

| `ρ` | `μ` at `t*+1` | `ε_mca` lower bound | margin over `2^{−128}` |
|---|---|---|---|
| 1/2  | `2^{−30.5}` | `≥ 2^{−30.6}` | **97 bits** |
| 1/4  | `2^{−68.7}` | `≥ 2^{−68.8}` | **59 bits** |
| 1/8  | `2^{−18.7}` | `≥ 2^{−18.8}` | **109 bits** |
| 1/16 | `2^{+112}` (so `Pr[X≥1] ≥ 1−2^{−112}`) | `≥ 1 − 2^{−111}` | **≈128 bits** |

(the corrections `ν ≤ 2^{−214}`, `μq^{−s} ≤ μ2^{−255}`, `1/q` shave `< 10^{−60}` off each). With
Lemma A1, `ε_mca(δ) > 2^{−128}` **for every `δ ≥ (t*+1)/n`**, i.e. `δ*_𝒞 < (t*+1)/n`. ∎

**Three remarks.** (i) The proof never uses smoothness, the GRS weights, or primality — MDS only.
**The unsafe half of the prize is domain-independent**; all domain structure lives in the safe
half. (ii) It supersedes this program's Theorem 1, whose unsafe certificates rested on Cho26's
Prop 10.8/Thm 2.6 (registered referee pass still pending); nothing external remains in Part A.
(iii) Geometrically it is one sentence: *the foam's measure at radius `t*+1` is at least `μ ≈
2^{−30}` because the urchins overlap either not at all (independence, by saturation) or through a
ledger worth `2^{−214}`; a random ray is wet in that proportion, and the wettest ray is at least as
wet as the average.*

## 5. What remains: the safe half, at a single radius

By Lemma A1 the safe half also collapses to one grid point:

> **Remaining Statement (the whole rest of the prize).** At the single radius `t* = n−k−s*` per
> rate: `ε_mca(t*/n) ≤ 2^{−128}`, i.e. **no line has more than `q·2^{−128} = 2^{127}` bad slopes
> at that one radius** (WEAK-BC at the threshold).

Everything this program has proved now brackets that statement: `B ≤ t*+1 ≈ 2²⁰` on the class with
witness-union `≤ n−k` (Theorem X — within the class, the safe half is *done*, with 107 bits to
spare); measured adversarial maxima `≈ 2n = 2²¹`, headroom `2^{106}`; and the barrier map (union-
bound, moment, saturation, incidence-vacuity) proving that the remaining statement cannot be reached by
averaging, by union statistics, by pair-joins, or by point-line incidences — only by classifying
the resonant lines, whose engine is sums of roots of unity ([Kam26]'s mechanism, our torsion
extremizers).

**Round 2 plan** (in order): (1) make the class of Theorem X *exhaustive-or-structured* — prove
every line either has witness-union `≤ n−k` (done case) or contains a canonical **resonant core**
(a pair of saturated witnesses forcing a codeword pair explaining `(f₁,f₂)` on `≥ n−2t*`
coordinates — the secant identity survives one saturated step); (2) bound resonant cores on the
smooth domain via the vanishing-sums-of-roots-of-unity structure in char `p` — the one door every
barrier leaves open; (3) if (2) resists, prove the safe half for the sub-family of prize instances
with `v₂(p−1)` small, where the torsion supply is thinnest — a partial two-sided determination
would still be new.

## 6. Fences

Lemmas A1–A6 and Theorem P-A are complete self-contained proofs; every probabilistic step is an
equality or an explicit inequality with computed error, and the five checkable claims are verified
at `q=97, n=32, k=2` (`data_prize_part_a.txt`): exact saturated-pair independence 40/40, `ν` ledger
exact and under bound, Monte-Carlo density above the bound at four radii, monotonicity 100/100.
The margins table uses the banked cliff values of `μ` (`data_delta_star_sandwich`), which are pure
arithmetic (`log₂C(n,t) − s·255`). Theorem P-A bounds `ε_mca` from below only; it determines
`δ*` from above (`δ*_𝒞 < (t*+1)/n`) and says nothing about the safe side, which remains **open**
and is stated in §5 at its sharpest. `t*` differs per rate (banked: `s* = 4113/3358/2261/1409`).
**The prize is half-proved: the unsafe side unconditionally; the safe side open at exactly one
radius per rate.** HANDOFF untouched per instruction.
