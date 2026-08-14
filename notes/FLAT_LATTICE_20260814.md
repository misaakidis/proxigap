# THE FLAT LATTICE: an exact dimension formula, capacity on a class, and the saturation barrier
**2026-08-14.** Instruction: brainstorm the proof to capacity in geometry, pick the most promising
fields, derive an elegant proof. The brainstorm converged fast, because one closed-form dimension
count explains the entire program and settles what geometry can and cannot do here.

> **Theorem IX.** For an MDS code, `dim(V_A ∩ V_B) = k + |A∩B| + max(0, k + |A∪B| − n)`.
>
> **Theorem X.** If a line's witness sets satisfy `|⋃_γ T_γ| ≤ n−k`, then `B ≤ ⌊δn⌋+1` — **at
> every radius up to capacity.**
>
> **Saturation barrier.** `V_S = 𝔽^n` as soon as `|S| > n−k`. So `W ⊆ V_{T∪T'}` — the engine of
> every pair argument this program has used — is **literally vacuous** once `2δ > 1−ρ`.

Measured: the formula is an **equality** on 300/300 random pairs; family minimality holds 60/60;
Theorem X's hypothesis implies its conclusion on every line, and the extremizers satisfy it at
every radius. `experiments/flat_lattice_20260814.py`. **The prize is not proved.** HANDOFF untouched.

---

## 1. Brainstorm: which geometry could reach capacity

Five candidates, judged by whether they can survive past `2δ = 1−ρ`, which §4 shows is where the
current framework dies:

| field | object | verdict |
|---|---|---|
| **lattice of flats / matroid** | `S ↦ V_S`, joins and meets | **exact, and exactly capped** — §2–4 |
| higher-order MDS (BGM) | minimal intersections | blocked: defect is `q`-flat for smooth `ℒ` (previous note) |
| degree-bounded Bézout / syzygies | `V_T^⊥ = Z_T·P_{<s}` | *dual of the same thing* — saturates to `0` at the same point |
| Johnson / metric geometry | agreement inner products | reaches `1−√ρ`, i.e. past the barrier — but is the known state of the art |
| **multiplicity geometry** | osculating flats of the rational normal curve | the only route that has *historically* broken this exact barrier |

The first is what I develop below because it is the one that yields a clean theorem. The last is the
recommendation for what comes next, and §5 says why.

## 2. The elegant core: one dimension count

`S ↦ V_S = 𝒞 + Coord_S` maps the Boolean lattice into the subspace lattice. It preserves **join**
exactly — `V_A + V_B = V_{A∪B}` is an identity. It does **not** preserve meet. For an MDS code the
failure is computable in closed form, because MDS says `dim(𝒞 ∩ Coord_S) = max(0, |S|−(n−k))`, i.e.

> **`dim V_S = min(k + |S|, n)`.**

> **Theorem IX.** `dim(V_A ∩ V_B) = dim V_A + dim V_B − dim(V_A + V_B)
> = (k+|A|) + (k+|B|) − min(k+|A∪B|, n) = k + |A∩B| + max(0, k + |A∪B| − n)`
> (for `|A|,|B| ≤ n−k`). ∎

Three lines, and it is an **equality, not a bound**. Everything else follows.

> **Corollary.** `⋂_m V_{A_m} = V_{⋂_m A_m}` whenever `|⋃_m A_m| ≤ n−k`.
> *Proof.* Induction: if `⋂_{m<ℓ}V_{A_m} = V_C` with `C = ⋂_{m<ℓ}A_m`, then `C ∪ A_ℓ ⊆ ⋃_m A_m`, so
> Theorem IX applies and gives `V_C ∩ V_{A_ℓ} = V_{C ∩ A_ℓ}`. ∎

> **Theorem X.** If `|⋃_{γ∈Γ} T_γ| ≤ n−k` then `B ≤ ⌊δn⌋+1`, for every `δ ≤ 1−ρ`.
> *Proof.* For each pair of bad slopes, `f₁+γf₂` and `f₁+γ'f₂` are independent and span `W`, so
> `W ⊆ V_{T_γ} + V_{T_{γ'}} = V_{T_γ∪T_{γ'}}` (join identity). The family `{T_γ∪T_{γ'}}` has union
> `⋃_γ T_γ`, so by the Corollary `W ⊆ ⋂ V_{T_γ∪T_{γ'}} = V_{T*}`, `T* = {x` in `≥ B−1` of the
> `T_γ}`. Then Theorem VII's localization (disjoint slices `T*_γ = S_γ ∩ T*`) closes to
> `B ≤ |T*| ≤ Bt/(B−1)`, i.e. `B ≤ t+1`. ∎

**This is a capacity result on a class.** For every line whose witnesses fit inside `n−k`
coordinates, the prize's safe side holds at *every* radius below capacity — no Johnson bound, no
cube-root criterion, no criterion at all. And the class is not empty or exotic: **every extremizer
the program has constructed lies in it**, since their witnesses are `T*\{x} ⊆ T*` with
`|T*| = t+1 ≤ n−k`. Measured (`X3`): hypothesis holds on all eight extremal lines and `B = t+1`
exactly — the bound attained, at radii from `t=6` to `t=22`.

## 3. What it unifies

Theorem IX retro-explains three things the program derived separately and expensively:

- **The covering dichotomy** (`AFFINE_COLLAPSE` Lemma 6: a non-collapsing triple has
  `|T∪T∪T| ≥ n−k+1`) is just "the meet stops being minimal", i.e. `max(0,k+|A∪B|−n) > 0`.
- **`3t ≤ n−k`** (Theorem III's collapse hypothesis) is the Corollary's union condition for a
  triple. It was never about triples.
- **The secant identity** and the whole divided-difference/clique apparatus of `AFFINE_SELECTOR`
  were a hand-rolled instance of the join identity `V_A + V_B = V_{A∪B}`.

Three rounds of machinery collapse into one modular-law computation. That is the elegance the
instruction asked for, and it arrived by looking at the lattice instead of the line.

## 4. The saturation barrier — why this geometry stops at half capacity

> **Barrier.** `V_S = 𝔽^n` for `|S| > n−k`. Hence for two witnesses with `|T ∪ T'| > n−k` the
> containment `W ⊆ V_{T∪T'}` says **nothing at all** — it is the statement `W ⊆ 𝔽^n`. Since
> `|T∪T'|` reaches `2t`, every argument that combines two witnesses by joining their flats is
> vacuous once **`2δ > 1−ρ`**, i.e. past **half capacity**.

Measured (`X4`) at `n=32,k=2`: the crossover is `2t > 30`, i.e. `t ≥ 16`, exactly as predicted; and
on the far-regime lines 61–64% of witness pairs are already saturated.

This is the program's radius-doubling, finally proved rather than observed. It was reported earlier
as "the pair mechanism sees radius `2δ`" and treated as a heuristic about secants; it is in fact a
theorem about the flat lattice, and it explains at a stroke why the list-containment barrier, the
`(1−ρ)/2` clique cap, and the unique-decoding wall all sit at the same place. **The join operation
destroys information at `2δ = 1−ρ`, and no amount of cleverness downstream recovers it.**

So the honest capacity verdict for this geometry: **it cannot reach capacity for all lines.** Any
proof that does must avoid forming `V_T + V_{T'}` — and the dual picture does not help, since
`V_T^⊥ = Z_T·P_{<n−k−|T|}` collapses to `0` at the same threshold.

## 5. Where to go: multiplicity geometry

Of the five candidates, exactly one has a track record of breaking this specific barrier. Erasure
flats `V_T` encode "agree off `T`" with multiplicity one; the classical way past the resulting wall
— Guruswami–Sudan and its descendants — replaces them by **higher-multiplicity conditions**, whose
projective incarnation is the arrangement of **osculating spaces of the rational normal curve**
rather than of coordinate flats. Those do not saturate at `|S| > n−k`, because the multiplicity
parameter buys extra codimension independently of `|T|`. Concretely, the object to build is the
multiplicity analogue of Theorem IX: a closed-form `dim` for the meet of two osculating flats, which
would tell us immediately whether the barrier moves.

Two cheaper follow-ups from this note: measure how far `|⋃_γ T_γ|` exceeds `n−k` on adversarial
lines (Theorem X's hypothesis is a single integer, so its failure is quantifiable), and test whether
restricting to any `n−k` coordinates recovers the bound on a sub-family — that would turn
Theorem X into a covering argument, `B ≤ (t+1)·χ` with `χ` the fewest parts needed to keep each
part's witness union inside `n−k`.

## 6. Fences

Theorems IX and X are complete proofs from [ABF26] Def 4.3, the MDS shortening identity, and the
modular law; Theorem X reuses Theorem VII's localization, which is proved. Theorem IX is stated for
`|A|,|B| ≤ n−k` (outside that the flats are already saturated and the formula reads via
`min(k+|·|,n)`). The saturation barrier is a statement about arguments routed through `V_T + V_{T'}`,
like the earlier method barriers — not a proof that capacity is unreachable. Theorem X gives
capacity **only on the class** of lines with witness union `≤ n−k`; adversarial lines fall outside
it (measured `|⋃T_γ| = 32 > 30`), and for those nothing here applies. Measurements are at one small
instance. §5's multiplicity route is a recommendation, not a result. **WEAK-BC and the prize remain
open.** HANDOFF untouched per instruction.
