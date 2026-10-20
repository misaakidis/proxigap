# Peeling to the pencil-free level: the census as rich lines of the polygon's small configurations

*2026-10-18. Joint working note of the two sessions on the closing proof (`notes/CLOSING_PROOF_ASSEMBLY_20261018.md`, lemma
(L2)/(L3) on the census-bearing layer). Builds on framework §§397–399 (support form, twisted weights, conic peeling, tangency).
Tags as in `AGENTS.md`. Scratch computations are named; nothing here is banked in the framework note until both sessions sign off.
**The prize is not proved.***

## 0. The idea in one paragraph

A pencil `Π` of functionals on `F[Y]_{≤m+1}` is a line `ℓ` in the dual projective space, and the polygon sits on the rational normal
curve `ν(x) = ev_x`. A pair part `S` is pierced iff `ℓ` meets the secant plane `⟨ν(S)⟩` (framework §397). **Remove points from `S`
until the linear system the pencil induces on what is left is spanned by its own fully split members.** From then on, every additional
split member is a linear dependence among locators of small subsets of the polygon, and that dependence does not mention the pencil.
After removing `m − 2` points, the induced system is a pencil of cubics, i.e. a map `P^1 → P^1` of degree three, and the pierced sets
through the base are the pairs of points lying in one fibre. Degree-two maps are always quotients by an involution. So the whole census
becomes a question about **rich lines in the configuration spaces of pairs and triples of the polygon**:
- In the pair plane the rich lines are the involutions of `P^1` that preserve many polygon points. The candidates are the torus
  involutions: the reflections `s ↦ c/s`, whose orbit `{0, ∞}` is the conserved charge `Π_S`, and the half-turn `s ↦ −s`.
- In the triple space no line carries more than three points.

The prime enters only through accidental rich lines, which is a finite, pencil-free statement about `μ_L ⊂ F_r`. It is the same kind
of statement as the attack half's (★′).

## 1. The picture

- **Objects.** Labels `μ_L` (`L = 128` at the prize), pair parts `S ⊂ μ_L` with `|S| = m` (`m = 60`), and ambient `K = F[Y]_{≤m+1}`
  (`dim 62`). The pencil is `Π = span(φ_1, φ_2) ⊂ K^*` and its annihilator is `V = Π^⊥ ⊂ K`, of codimension 2.
- **Piercing** `[P]` (§397). `S` is pierced iff `Π ∩ span{ev_s : s ∈ S} ≠ 0`, iff `V ∩ L_S·F[Y]_{≤1} ≠ 0`.
  - The generator of that intersection is `L_S·(Y − x_S)`. Its extra root `x_S ∈ P^1` is the **record point**: the second
    intersection of §398's conic, and the third point of the fibre in §2.
  - The census-bearing sets are those whose record point is odd in `μ_{2L}` (a non-label). Those with a label record point are
    **full**: `U = S + x_S` has `L_U ∈ V`. (Parallel session; framework §399 and its messages of 2026-10-18.)
- **The two rulings** `[P]`. Write `M(S) = [φ_i(L_S), φ_i(YL_S)]`. Then `S` is pierced iff `det M(S) = 0`, and the pierced
  locators lie on a rank-4 quadric in `P^m`.
  - The left kernel of `M(S)` is the bad parameter `γ`.
  - The right kernel is the record point `x_S`.
  - So every pierced `S` is a point `(γ_S, x_S)` of `P^1 × P^1`. Mass on few `γ` is harmless (one certificate each); mass on few
    `x` is the extremal mechanism.

## 2. Peeling, level by level `[P]`

For a base `C ⊂ μ_L` with `|C| = m − j`, put `V_C = {g ∈ F[Y]_{≤j+1} : L_C·g ∈ V}`. Then
`dim V_C = j + 2 − 2 + dim(Π ∩ span ev_C)`.

| removed `j` | `V_C` | geometry | pierced completions |
|---|---|---|---|
| 1 | one quadratic | §398's line meeting the conic | the ≤ 2 roots `{s, x}`: the added point and the record point of `C + s` |
| 2 | pencil of cubics = degree-3 map `f_C` | projection of `ν` from `⟨C⟩` to a twisted cubic | `C + {s, s'}` is pierced iff `f_C(s) = f_C(s')`; the third point of the fibre is the record point |

- **Check.** The fibre description agrees with the direct determinant on `11 400 / 11 400` triples `(C, s, s')` at `L = 32`,
  `m = 14`, a 61-bit prime, for random, bare-evaluation and π-type pencils `[T]` (scratch `fibres.py`).
- **Captures are empty for the census** `[P]` (parallel session). Suppose a proper sub-base `C ⊊ S` meets `Π`. Then the functional
  that pierces `S` is supported on `C`. It kills `L_S·F[Y]_{≤2}`, so `rank M(S) ≤ 1`. So every rank-two pierced `S` has
  `dim V_C = 2` on all its sub-bases, and no subcase is needed.
- **The two shapes of a cubic pencil `V_C`.**
  - *Fibration* (no base point). The fibres are pairwise disjoint triples.
  - *Pointed* at a base point `b`, with `V_C = (Y − b)·Q_C`. Every pierced `S` through `C` then has record point `b`.
    - If `b` is a label, the sets are full and carry no census.
    - If `b = y` is odd, all census pairs through `C` share the single record point `y`.

## 3. Self-certification: the pencil eliminates itself

- **Fibration bases** `[P]`. Two full fibres `T_1, T_2` span `V_C`. A third full fibre `T_3` makes `L_{T_1}, L_{T_2}, L_{T_3}`
  linearly dependent. Since these are monic cubics, that says the points `E(T) = (e_1, e_2, e_3)(T)` are **collinear in `A^3`**. Hence
  the number of fibres of `f_C` lying in the polygon is at most

  > `R_3 :=` the largest number of pairwise disjoint 3-subsets of the polygon whose `E`-points are collinear,

  for every pencil. This is a property of `μ_{2L} ⊂ F` alone.
- **Pointed bases** `[P]`. `Q_C` is a pencil of quadratics, i.e. a degree-2 map, which is the quotient by a Möbius involution `ι_C`.
  The census pairs through `C` are the `ι_C`-orbits inside the free labels. Their pair points `(s + s', ss')` lie on one line of
  `A^2`. Rich lines of the pair plane are involutions preserving many polygon points:
  - the reflections `s ↦ c/s` (the lines `e_2 = c`);
  - the half-turn `s ↦ −s` (the line `e_1 = 0`);
  - whatever else the prime adds, as accidents.
- **Why `{0, ∞}` is the conserved charge** `[P]`. "Pointed at `y` with `ι_C = (s ↦ c/s)`" holds iff the two extended full sets
  `C ∪ {y, 0, ∞}` and `C ∪ {y, ±√−c}` lie in `V`. The fixed points `0, ∞` of the rotation torus form one orbit of *every* reflection.
  A functional supported on `{0, ∞}` therefore reads the product on every base. This is the bare-evaluation pencil
  `span(ev_0 + α·ev_∞, ev_y)`, which points every base at `y`.

## 4. What this gives for the census-bearing layer

- **Field-free identity** `[P]` (parallel session).
  - `m·|𝒮| = #{P : c(P) ≥ 1} + C(m + 1, 2)·|𝒵|` and `(m + 1)·|𝒵| = |𝒮_lab|`, where `𝒵` is the set of full sets.
  - Hence `|𝒮_nonlab| + ½|𝒮_lab| ≤ C(L, m − 1)/m`, for every pencil over every field.
  - The chord lemma therefore holds for every pierced set with a non-label record point, which includes every census-bearing set.
- **Per base** `[P]`, given the rich-line facts.
  - The census pairs through a 58-base number at most `R_3` on a fibration base.
  - On a pointed base they are the free orbits of one involution: up to `35` for a torus involution, at most `R_2` otherwise.
  - The census is therefore the sum over pointed bases of the twist-weighted free orbits of a torus involution, plus at most
    `R_3 / 35` of the chord level from fibration bases.
- **Weighted**, with a fixed reflection `κ` `[P]` arithmetic.
  - The packing part is `(1/60)·Σ_P m_P(m_P − 1) = 64·63·C(124, 59)/60 = 7.6236·C_1`.
  - The full-set excess is at most `R_3·61·Σ_C m_C(m_C + 1)/C(61, 3)`. That is `2.31·C_1` at `R_3 = 3`, for a twisted layer of at most
    `9.93·C_1` and a census of at most `11.96·C_1`, against the budget `13.28·C_1` (BLS12-381).
  - **Caveat** (parallel session). The reflection follows the record point, `κ = −x_S`, so a pencil could in principle steer each
    base to a reflection rich in label pairs; the steered maximum is about `16·C_1`. The no-steering statement is open, and is the
    parallel session's part (§6).
- **Known extremal** `[T]` (framework §397; parallel session's independent run). The bare-evaluation pencil gives
  `C_0 + 3.8713·C_1 = 5.903·C_1 = 2^{125.69}`.
  - BLS12-381: margin 1.17 bits.
  - BN254: it exceeds `B = 5.542·C_1` by 0.09 bits. If a line realises this pencil together with the full clique layer, rung `8193`
    is attacked at BN254. Not to be entered in the assembly until the realising line is written down.

## 5. The computations (pencil-free)

**Triples.** Scratch `collinear.py` (Python) and `colmod.c` (256-bit Montgomery arithmetic, OpenMP; validated against Python at
`L = 32`). `T_1` runs over the 3-sets containing index 0, which meets every rotation orbit. The run reports collinear triples with
pairwise disjoint `T_i`, and the maximum number of disjoint points on a line.

| `L` | prime(s) | collinear disjoint triples (`T_1 ∋ 0`) | max points on a line | same set at both primes |
|---|---|---|---|---|
| 16 | two 61-bit | 36 | 3 | yes |
| 32 | two 61-bit | 540 | 3 | yes |
| 64 | `r` (BLS12-381 scalar) and a 255-bit control | 3 276 | 3 | yes |
| 128 | `r` and a 255-bit control | 15 660 | 3 | yes |
| 64 extended (labels `μ_{32}`, triples with ≥ 2 labels, the third point anywhere in `μ_{64}`) | `r` and a 255-bit control | 540, all three-label | 3 | yes |
| 256 extended (labels `μ_{128}`) | `r` and control | queued | | |

At every `L ≤ 128` every collinear configuration found is char-0 structure (identical at two unrelated primes). No line holds four points:
`R_3 = 3` `[T]`. The three-point lines are not the obvious coset unions; their equations read `e_2` and `e_3` with generic coefficients.
They grow with `L`, so they come in families, i.e. torsion cosets of subtori in the sense of framework §388.

**Triples with an odd point.** In the extended run at `L = 64`, no collinear configuration contains an odd point. So on a fibration
base the census-bearing fibres (two labels and an odd record point) are never three on a line: **at most two census pairs per
fibration base** `[T]` at that size. The same check at the prize size (`L = 256`, about `1.4·10^6` points) is queued.

**Pairs** (scratch `pairlines.py`, `L = 128`, mod `r`). Every line of the pair plane through a pair containing index 0 that holds
three or more disjoint label pairs is one of three kinds:
- a reflection line `e_2 = c`, with 63 or 64 pairs (127 lines);
- the antipodal line `e_1 = 0`, with 64 pairs;
- one of 26 412 "other" lines, each with exactly 3 pairs.

So **the only involutions of `P^1` that preserve four or more label pairs at the named prime are the torus ones**, and every other
involution preserves at most three `[T]`. The structure is the torus; the prime adds nothing at this size.

## 6. Open, in the order the census needs them (updated after framework §§400–401)

1. **Done.**
   - `R_3(r, 128) = 3`.
   - The pair plane at `r`: torus involutions only.
   - The steering question: made unnecessary by the steered cap (§10, framework §§400–401).
2. **Done at `r` (framework §402).**
   - The extended fibration run at `L = 256`: 15 660 collinear configurations, all three-point and all-label; none contains an odd
     point.
   - The charge-type count: `N_w ≤ 8`, so the charge pencil's quadratic census is at most `0.0074·C_1`.
   - The non-polygon `τ`-fibres: at most 7 classes.
   - All three are identical at a 61-bit prime.
3. **Not yet computed.** The seven-lines-in-a-plane check for the quadratic type, and the control-prime classification of the
   `L = 256` run.
4. **Layers `≥ 3`.** These need a global argument, since a layer-`j` pair part passes through fewer 58-bases (parallel session).
   - Peeling gives the same shape: a twist's multiplier pencil `⟨A_c, B_c⟩` replaces `⟨1, Y⟩`.
   - Per pair part, a field-free worst case of six incidences (a plane in `P^4` meeting six lines) would cost about `7·C_1` at
     layer 4.
   - So the statement needed is that only torus twists give a positive density of incidences: the same rigidity, one level up.
5. **Outside this layer, unchanged.**
   - (L1), the structure lemma: beyond the Johnson radius at full scale.
   - The pair-poor bulk of one-class lines (framework §394's (SR)): a single accident is two equations on `2^{251}` sets, and
     peeling gives only constant factors.

## 7. The angles this idea sits on `[D]`

- **Elekes–Szabó.** An algebraic relation with unusually many solutions on a product set comes from a one-dimensional algebraic group.
  Here the relation is piercing, the product set is `μ_L^m`, and the group is the rotation torus `G_m`. Its two fixed points give the
  conserved charge, and its half-turn gives the pairing lemma.
- **Galois theory of maps `P^1 → P^1`.** Degree 2 is always Galois (an involution), and degree 3 generically is not. That is why the
  pair level carries the structure and the triple level is rigid (`R_3 = 3`).
- **Apolarity (Sylvester).** Pierced sets are Waring decompositions, supported on the polygon, of members of the pencil. The peeling
  is the catalecticant read on a base.
- **Lefschetz principle by elimination.** The pencil is an infinite family over `F_r` and cannot be enumerated. Once it is
  eliminated, what remains is finitely many relations among roots of unity, and those can be checked at the named prime.

## 8. Pointing members: where the census sits, and why steering is limited `[P]` route, `[C]` quantitative step

- **One base, one record point.** A census-relevant pointed base `C` has a unique pointing member
  `ψ_C ∈ Π ∩ span ev_{C+y}` and a unique odd base point `y`.
  - If `ψ_C` were supported on `C`, that would be a capture, which (A) excludes.
  - If `C` were pointed at two odd points `y, y'`, then `Π ⊂ span ev_{C+y+y'}`, and every census set through `C` would be captured.
- **Groups.** Group the pointed bases by their pointing member, `𝒞_ψ = {C ⊇ Z_ψ ∖ y_ψ}`, with `Z_ψ` the support of `ψ`. Within a
  group the record point `y_ψ`, and with it the twist reflection `κ² = y_ψ²`, is fixed: no steering inside a group.
- **Torus-pointed bases.** `C` is pointed with the reflection `s ↦ c/s` iff the second direction `φ` of `Π` has a representation on
  `C ∪ {y, 0, ∞}`.
  - Two such bases of one group sharing at least 57 points force `φ` onto `(C ∩ C') ∪ {y, 0, ∞}`.
  - So a large torus family lives on `{C ⊇ core}`, with `c_C = c / Π_C`: the conserved charge chooses the reflection, not the pencil.
  - Inside a group the census is a product coset with a forced core: at most `3.8713·C_1` at fixed `κ`.
- **Check** `[T]` (scratch `pointed.py`, `L = 32`).
  - The bare-evaluation pencil points every base at `y`, and `c_C·Π_C` is the same constant on 40 of 40 random bases.
  - Random pencils point none of 40 bases.
- **Across groups.** Steering can only happen here, and every group needs its own pointing member.
  - Two pointing members whose supports share at least 57 points span `Π` inside `span ev_W` with `|W| ≤ 61`, which is an extended
    full set. This is the same self-certification, one level up.
  - So groups with private record points form a packing.
  - The remaining quantitative statement: the sum over groups of (steering gain × group size) stays within the room. That is the
    parallel session's no-steering lemma.
- **The resulting shape of the census-bearing layer** `[C]`, using the rich-line facts of §5 at `r`. The twisted layer is at most:
  - (one product coset per group, at fixed `κ`) — `3.87·C_1` for the single-group pencil;
  - plus non-torus pointed bases, at most 3 orbits each: about `0.7·C_1` at fixed `κ`;
  - plus fibration bases, at most 2 census pairs each: at most `1.6·C_1` even at the steered maximum weight;
  - plus the packing of private groups.

  If the last term is small, the census is at most about `2.03 + 3.87 + 0.7 + 1.6 = 8.2·C_1 = 2^{126.2}` against `2^{126.86}`
  (BLS12-381). The bare-evaluation pencil (`5.90·C_1`) is the extremal line, with every base in one group.

## 9. One principle behind (L1), (L2) and (L3): only the torus is rich `[D]`

The three open lemmas of the closing-proof assembly are three regimes of a single rigidity statement: **an algebraic incidence with
unusually many solutions on the polygon is explained by the rotation torus `G_m` acting on `P^1`.**

| lemma | rich object | torus explanation | regime |
|---|---|---|---|
| (L1) structure | lines with many bad parameters on `μ_{2^{20}}` | pull-backs along `X ↦ X^{8192}`, i.e. subgroup cosets | beyond Johnson, any field |
| (L2) census | bases with many completions | the torus involutions `s ↦ c/s` (orbit `{0, ∞}` = conserved charge) and `s ↦ −s` | finite, two variables |
| (L3) field | accidental rich flats mod `r` | none: the computations of §5 find only char-0 structure | finite here; equidistribution for the pair-poor bulk |

This is an Elekes–Szabó-type principle: a relation with many solutions on a product set comes from an algebraic group.
- In (L2) the relation lives in two or three variables after peeling, and the principle is checkable: the pair plane and the triple
  space at `r`.
- In the pair-poor bulk of one-class lines (framework §394's (SR)), peeling to bases leaves rational plane quartics. There a pierced
  set is a polygon node of the quartic, and two nodes force a full set. But the count needed there is a square root of `2^{251}`, and
  constant-factor peeling cannot supply it.
- In (L1) the incidence is at full scale, beyond the Johnson radius, where the pairwise-intersection constraint between agreement sets
  is too weak to give any bound and only algebra can.

## 10. Steering allowed: a per-base cap that bounds the linear-type twisted layer at `r` `[P]` reduction, `[M]` constant, two finite checks open

*This session's part. It replaces the no-steering lemma of §8 with a bound that lets the pencil steer freely on every base.*

**10.1 The pointed-base structure `[P]`.** Let `C` be a 58-base of a rank-2 pierced `S`. Then `C` is capture-free by (A), so
`dim V_C = 2`.
- `S = C + {s, s'}` is pierced with record point `x` iff `(Y − s)(Y − s')(Y − x) ∈ V_C`.
- If `V_C = (Y − b)·Q_C` has a base point `b`, then `b ∈ {s, s', x}`. If `b = s ∈ S`, the pointing member
  `Π ∩ (ev_b + span ev_C)` is supported on `C + s ⊊ S`. That is a capture, so `rank ≤ 1`. Hence **`b = x`: the record point
  of every census set through a pointed base is the base point.**
- Then `(Y − s)(Y − s') ∈ Q_C`, i.e. `{s, s'}` is an orbit of the involution `ι_C` defined by the degree-2 map `Q_C`. If `Q_C` has
  its own base point, the same capture argument kills `S`.
- So the census sets through a pointed base are among the free `ι_C`-orbits, all with one record point. The census sets through a
  fibration base are fibres of `f_C`.

**10.2 Every record class, not only odd ones `[P]`.**
- **Label records.** For a label record `b`, the reflection is `κ = −b`. O026 §162(a) gives `τ`-fibres of `C(N/2, 2) − N/4` at every
  polygon point, of both parities. The label reflection `s ↦ b²/s` has two fixed labels (unusable: they give a fixed point and an
  antipodal couple at level 256) and 63 pairs, so the twist count is `m(m − 1)` on those pairs, exactly as for odd `κ` (§164(a)).
- A base pointed at a label can carry a torus involution. Example: `span(ev_0 + α·ev_∞, ev_{s_0})`, whose genuine sets
  `S ∌ s_0` with `π_S = α/s_0` all have record `s_0`. So label records enter the cap with all 128 reflection classes.
- **Non-polygon records** (`y ∉ μ_256`): `τ`-fibres of at most 40 sets, i.e. 20 classes (O026 §165, at a 61-bit prime).

**10.3 The cap.** For a free 70-set `F = μ_128 ∖ C`, let `m_k(X)` be the number of `σ_k`-pairs `{i, k − i}` inside `X`, for
`k ∈ Z/128`. Let `P_ι` be the number of free orbits of a torus involution `ι` (the 128 reflections and the antipode). Then for every
pencil, the twist-weighted census through `C` satisfies

> `cap(C) = max( max_{ι torus, k} Σ_{free ι-orbits {a,c}} m_k(F − a − c)(m_k(F − a − c) − 1),  9·max_k m_k(F)(m_k(F) − 1) ) + 35·20`.

Here is where each term comes from:
- *Pointed, torus.* One involution and one record class per base.
- *Pointed, non-torus.* At most 3 orbits, by the pair-plane computation of §5 at `r`. This is dominated by `9·max`.
- *Fibration.* At most 3 polygon fibres on a line (`R_3 = 3`). Three full fibres give 9 label-record sets. A census fibre allows at
  most one other polygon fibre (extended run at `L = 64`; `L = 256` at `r` running).
- *Non-polygon records.* At most 35 fibres or orbits with two free labels, each of weight at most 20.

Every rank-2 pierced set is counted at all `C(60, 2) = 1770` of its sub-bases, so

> **`TW ≤ C(128, 58)·E_C[cap(C)] / 1770`, uniformly in the pencil, with record point and involution steered adversarially on every base.**

**10.4 The number `[M]`** (scratch `emax3.py`, 3000 uniform bases; the parallel session's exact DP with union bounds is running).
- `E[cap − 700] = 12206 ± 25`, so the polygon records give `TW ≤ 8.137·C_1`, and the non-polygon records add `0.467·C_1`.
- The linear-type twisted layer is therefore at most `8.60·C_1`, against the allowance `B − C_0 = 11.24·C_1`.
- With the clique layer: **`2.03 + 8.60 = 10.64·C_1 = 2^{126.54} < 2^{126.857}` at BLS12-381, a margin of 0.32 bits.**
- The cruder odd-only cap `max(2, P)·max_k W` gives `8.593 ± 0.002·C_1` (2·10^5 bases, scratch `emax2.py`), matching the parallel
  session's 8.62.
- At BN254 the bound fails, and so does the extremal line: the bare-evaluation pencil alone gives `5.903·C_1 > 5.542·C_1` (§4). The
  answer point at BN254 is open in both directions.

**10.4′ The rigorous number `[P]` arithmetic, `[T]` laws** (this session, scratch `steer_np2.py`).
- **Exact laws.** For each relative position of a torus involution `ι` and a record reflection `σ_k`, the joint law of
  `(p_ι(C), m_k(C))` over the 58-subsets `C` is computed exactly. There are 258 classes up to rotation, each of multiplicity 64.
  The method is a DP that walks the paths and cycles of the graph whose edges are the `ι`-orbits and the `σ_k`-orbits.
- **Union bounds.** `E[max(9, P)·W_all]` is bounded by `Σ_{x, m'} 2(m' − 1)·min(1, joint union, marginal unions)`, where `W_all` is
  the maximum over all 128 classes of `m_k(F)(m_k(F) − 1)`.
- **The bound.** `W_all` dominates every per-orbit weight `m_k(F − a − c)`, so this caps the cap of 10.3.
- **Validation at `L = 16`, `K = 5`.** The DP equals brute force on every `(ι, k)` tested. The union bound is `168.9` against the exact
  `154.2`.
- **Result at `L = 128`.** `E[B] ≤ 13 833.7`, so `TW(polygon records) ≤ 9.222·C_1`; adding the non-polygon `0.467` gives
  **`9.689·C_1 ≤ 11.244·C_1`**.
- **Census.** **`≤ 2.03 + 9.69 = 11.72·C_1 = 2^{126.68} < 2^{126.857}`, a margin of 0.18 bits, rigorous for
  the linear-type layer modulo the two finite checks of 10.7.**

**10.5 Counterexample search `[T]`** (scratch `wsearch2.py`, labels `μ_16`, `m = 6`, rank-2 filter, 12 000 pencils from structured
families: two- and three-point supports on `{0, ∞} ∪ μ_32` with polygon or random coefficients, and perturbations of the bare pencil).
- The maximum twist-weighted census is the bare pencil's, 3424. Two-point π-type pencils reach 1236.
- No pencil steers its record point to a heavier reflection.

**10.6 Rigidity facts, for §8 `[P]`.** These are not needed for 10.3, but they explain the extremal line.
- Two torus-pointed components at different record points have cores with `|W ∪ W'| ≥ 59`. Otherwise `Π` would be represented on
  `(W ∩ W') ∪ {0, ∞}` and could point nothing at an odd point.
- Two torus components at one record point with `|W ∪ W'| ≤ 58` merge.
- So at most one torus component has a core of size ≤ 29, and it is one product coset `{S ⊇ W : π_S = c}` at a fixed `κ`. That is
  the bare pencil when `W = ∅`.

**10.8 The charge-type quadratic incidences are negligible `[T]`** (scratch `iota.c`, a 61-bit prime `p ≡ 1 (mod 512)`, one odd
`y = ζ_256`, all `170 688 000` pair-free 4-twists of `μ_256`).
- The layer-2 charge pencil `(ev_0 + α[Y^{62}], ev_y)` has no layer-1 piercing. Its certificates are `(S, c)` with
  `Π_S = −α/(y·ι_c(y))`, where `ι_c(y) = (B_c(y)e_4 + A_c(y)e_3)/(y·B_c(y))` is the twist involution's image of `y`. So its census
  is `N_w·C(124, 60)/128 = N_w·9.3·10^{−4}·C_1`, with `N_w` the number of twists whose `ι_c(y)` lies in the `μ_128`-coset `w`.
- The run gives:
  - `8064` twists with `B_c(y) = 0`: the `κ = −y` reflection family, i.e. the linear type;
  - every other twist's image falls in a coset holding exactly 2, 4 or 8 twists (`85 307 712`, `16 000`, `64` cosets);
  - `c` and `−c` always share a coset.
- So **`N_w ≤ 8`, four classes, and the charge-type quadratic census is at most `0.0074·C_1`.** It still needs re-running at `r`.

**10.7 Scope.**
- This closes the **linear-type** part of O026's layer 2 for carrier lines at `r`: pair parts pierced at layer 1, with reflection or
  small-fibre twists. It does so modulo two pencil-free finite checks at `r`:
  1. the extended fibration run at `L = 256`;
  2. the non-polygon `τ`-fibre bound of O026 §165.
- It does **not** cover:
  - the quadratic-type layer-2 incidences (O026 §162(d)(α)), where a pair part is not pierced at layer 1 and its plane `R_S` passes
    through a twist point;
  - layers ≥ 3;
  - (L1);
  - the pair-poor bulk (SR).

  For (α), the same peeling applies to the pair `(S, c)`. Through a 58-base, the pencil induces a net of quartics `V_C^{(4)}`, and a
  certificate is an 8-point set (two pairs and a 4-twist) whose even/odd plane meets it. The per-base cap there is the next
  computation.

## 11. The quadratic type: conic pairs on the twist-line arrangement `[P]` reduction, `[M]` per-base estimate, `[C]` classification

*Both sessions; reformulation by the parallel session, 2026-10-18 evening.*

**11.1 The reduction `[P]`.** Take a 60-set `S` that is not pierced at layer 1. The pencil induces on `L_S·F[Y]_{≤2}` one quadratic
`q_S`, the cross product of `(φ_i(L_S Y^j))_{j = 0, 1, 2}`. Its roots `{u, v}` are the conic pair of §398 for `S`.
- A 4-twist `c` is pierced with `S` iff `{u, v}` is an orbit of the twist involution `ι_c`.
- With `σ = u + v` and `π = uv`, that condition is `π = −τ(c)σ + I(c)`, where `τ = e_3/e_1` and `I = (e_1e_4 − e_2e_3)/e_1`. Each twist
  is a line, and the twists form an arrangement of about `8.5·10^7` lines (classes).
- Hence
  > `census_quad = Σ_S N(q_S)`, where `N(q)` is the number of twist lines through `q`. `N` is pencil-free.
- Layer 1 is the special case in which one conic point is `∞`, i.e. `q_S` is linear.

**11.2 Torus-structured conic-pair maps, and their finite counts.** Two types of map `S ↦ q_S` send large families onto twist lines.
1. **Constant `q_S = q_0`** (ideal nets, `K ⊇ q_0·F[Y]_{≤60}`). The census is at most `N(q_0)·C(124, 60)`. The five-set gives
   `N(q_0) = 5`, i.e. `≈ 0.59·C_1`. Pending at `r`: the largest number of twist lines through one finite point. In the dual
   `(τ, I)`-plane this is a rich-line count, and rotations act by `(τ, I) ↦ (ω²τ, ω⁴I)`.
2. **One fixed polygon root `u`, with the other root a function of the charge `Π_S`.** The census is at most
   (largest fibre of `c ↦ ι_c(u)` over a `μ_128`-coset) `× C(124, 60)/128`.
   - `u = ∞` is the `τ`-fibre: the linear type at polygon `τ`, and at most 7 classes off the polygon (§402).
   - `u` odd: at most 8 per coset at `r` (§402).
   - `u` a label, and `u = 0` (where `ι_c(0) = −I/τ`): pending at `r` (parallel session).

**11.3 Inside the per-base cap `[M]`** (scratch `capmix.py`, 1500 bases).
- Let every 58-base choose an ideal net instead, worth at most `5·C(66, 2) = 10 725`, plus 6 generic quadratic incidences of
  weight ≤ 5. Then `E[max(cap_lin + 30, 10 725)] = 12 303` against `E[cap_lin] = 12 238`.
- That adds `0.043·C_1`. A base hosts one net, and the linear cap exceeds `10 725` on 74% of bases.
- So layer 2 as a whole is `≈ 9.44·C_1` in Monte Carlo terms, given 11.4.

**11.4 Open: the classification `[C]`.** A pencil whose conic-pair map is of neither type sends only a negligible set of `S` onto
twist lines. A generic `q` lies on a twist line with probability about `8.5·10^7/r`.
- This is the "only the torus is rich" statement once more, for the quadratic map `S ↦ q_S`.
- In characteristic zero it is Laurent's theorem applied to the incidence variety. At `r` it has no proof.
- The "seven lines in a plane" form of §10.7 is the same statement read per base. It cannot be checked by enumeration (one continuous
  parameter per incidence), so it needs this structure argument.
- Layers `≥ 3` are a separate open item. Per-base caps fail there: a pair part has only 59 sub-bases, and `γ`'s must be counted, not
  pierced pairs.

**The prize is not proved.**

## 12. Frontier after the polynomial method (draft for joint review, 2026-10-18 evening) `[P]` arithmetic, `[D]` reading

This section records where the push of 2026-10-18 ends: what closes, what is reduced to one statement, and what is provably out of
reach of the present methods.

**12.1 Closed at BLS12-381: the census-bearing layer, linear type** (framework §§400–402).
- **The method.** Peeling to 58-bases makes the pencil a degree-3 map:
  - pointed bases carry census on the orbits of one involution;
  - only the torus involutions are rich;
  - fibration bases are rigid (`R_3 = 3`).
- **The bound.** Allowing the pencil to steer freely on every base, the twisted layer is `≤ 9.222 + 0.163 = 9.39·C_1` with the
  exact `τ`-fibre bound of §402. The census is `≤ 11.42·C_1 = 2^{126.64} < 2^{126.857}`.
- **The finite checks at `r`** are all done, and each is identical at a 61-bit prime:
  - the rich lines (triples and the extended set at `L = 256`, the pair plane);
  - the `τ`-fibres;
  - the charge-type count.

**12.2 Quadratic type: reduced, with the open parts named.**
- **The frame.** For each 60-set `S` the conic pair `q_S` is defined, and the quadratic census is `Σ_S N(q_S)`. Here `N(q)` counts
  the twist lines `π = −τσ + I` through `q`, a pencil-free weight.
- **Type 2** (a fixed polygon or fixed-point root): bounded at `r` by the fibre counts.
  - `u = ∞`: at most 7 classes off the polygon.
  - `u` odd: at most 8 per coset.
  - `u = 0` and `u` a label: at most 1 per point.
  - Total `≤ 0.13·C_1`.
- **Type 1** (constant `q`, the ideal nets).
  - Every five-set `F` makes its five 4-subsets concurrent at `q_F = B_F`, the odd part of `L_F(X) = A_F(X²) + X·B_F(X²)`.
  - At `μ_{64}` the only finite concurrencies are five-sets (`N = 5`) and 6-set triples (`N = 3`). The complete concurrency
    census is identical at two 61-bit primes: 626 942 families, sizes 3 (122 408), 4 (448), 5 (503 784), 7 (240), 210 (30) and
    240 (32); sizes 4, 7, 210 and 240 are parallel classes (`τ`-fibres, at infinity). So this is characteristic-zero structure.
  - So the type-1 census is `≈ 0.59·C_1`.
- **Open.**
  - The classification statement: a conic-pair map not of types 1–2 sends a negligible set onto twist lines. This is the Laurent
    statement for `S ↦ q_S` at `r`.
  - "No accidental concurrency at `r`". The heuristic expected count is about `10^{−53}`.
  - Layers `≥ 3`.

- **Control-prime confirmation** (2026-10-19). The extended `L = 256` fibration run of framework §402 gives the identical set of 15 660 configurations at the 255-bit control prime, so all of them are characteristic-zero structure.

**12.3 One-class levels 256–1024: a field-uniform bound modulo one base-locus statement** (the polynomial method).
- **The lemma.** A form of degree `D` vanishing on all the secant flats exists once `C(D + h, h) > #T·C(D + h − c, h − c)`. Every
  line outside its base locus `Bs` then meets the flats in at most `D` points, over every field.
- **The degrees** (exact falling factorials; multiplicities included at level 256 only):

  | level | `log₂ D` |
  |---|---|
  | 256 (`c = 3`) | 89.99 |
  | 512 | 109.4 |
  | 1024 | 122.2 |

- **What remains.** The monomial line is not in `Bs_r`. That is a single rank statement for one fixed integer matrix (or the content
  of one restriction ideal in `Z[ζ][γ]`): the accident moved from `2^{250}` integers to one scheme, but its minors have
  astronomical heights.
- **Consistency.** At the horizon (`c = 2`), §390.5's random-model maximum of distinct bad ratios over all primes is `2^{125.75}`, below `D = 2^{131.2}`. At level 256 (`c = 3`) the same model with two conditions has maximum about `|S|^{1/3} = 2^{83.9}`, below `D = 2^{90.0}`. That last figure is our arithmetic, not §390.5's.

**12.4 Provably out of reach of the present methods.**
- **Flat-counting at the top and at levels `≥ 2048`.** For codim-`c` flats with `#T ≈ 2^N`, the root `#T^{1/c}` tends to
  `2^{N/c} = 2^{128}` at relative rung `1/128`. Multiplicities remove only the factor `≈ c/e` from the dimension factor, leaving
  about 7.4 bits. So every "line meets flats" count bottoms out at `2^{135.4}` and above, against `2^{126.857}` (parallel session's
  `polytop.py`).
- **The long-arc certificate of framework §390.4.** A pair-poor witness at level `N` lifts to a period-`N` set. It is certified only
  if it has at most 32 long arcs, so random-like patterns are never certified. The high-level pair-poor strata cannot be avoided.
- **Peeling and amplification for the pair-poor bulk.**
  - Excess families are `2^{−124}`-sparse.
  - Self-certification needs `> j` completions per core, and the relations it then gives have heights of about `2^{j²}`.
  - The packing side only bites from `j ≈ 38`, so the two ends never meet.
- **Fold-step lemmas at `r`.** The polygon is `r`-adically discrete (Teichmüller lifts at mutual distance 1), so no analytic fold
  calculus exists there, unlike at the prime above 2.

**12.4′ The no-go behind the floor: (L1) cannot be field-free** `[P]` arithmetic, `[D]` reading.
- **Random lines are almost all bad over small fields.** A random line over `F_q` at rung `a = 8193` makes a given `(k + a)`-set a
  witness with probability about `q^{−(a−1)}` (a rank-one `a × 2` syndrome matrix, with `γ` free). There are
  `#S = C(2^{20}, 2^{19} + 8193) = 2^{2^{20} − 184.6} = 2^{1 048 391}` such sets.
  - So the expected number of bad `γ` is `min(q, 2^{1 048 391}/q^{8192})`.
  - That is `≈ q` for `log₂ q < 1 048 391/8192 = 127.98`: below `|F| ≈ 2^{128}` a random line, which is no carrier line, has
    essentially every `γ` bad.
- **Consequence.** "Rich ⇒ carrier" is false over small fields, and every field-uniform bound at the top level is `≥ 2^{128}`. This,
  not the dimension factor, is the deep reason for the flat-counting floor of 12.4.
- **At `r`.** Random lines have `2^{1 048 391 − 8192·254.86} ≈ 2^{−1 039 434}` expected accidents, and are safe from rung
  `≈ n/log₂|F| ≈ 4114`. But beyond 128 bad parameters the conditions on `(s_u, s_w)` are overdetermined (`t·8192` rows against
  `2^{20}` columns). So richness forces a rank drop of a structured matrix whose minors are polynomials in `(γ_1, …, γ_t)` over
  `Z[ζ]`, and at `r` that is an elimination-constant question.
- **The same scale on both sides.** The structured census and the generic-accident threshold are both `2^{n/a}`.
  - At the horizon the structured census is about `C(L/2, L/4) ≈ 2^{L/2} = 2^{n/a}`, with `L = 2n/a`.
  - Random lines turn bad below `|F| ≈ 2^{n/a}`.
  - The answer rung `a* ≈ n/log₂(ε*|F|)` is where both meet the budget. That is why no method that ignores `|F|` can separate
    safety at 8193 from failure at 8192.
- **Moments over lines don't supply the principle** (parallel session). The `t`-th moment `Σ_ℓ C(census(ℓ), t)` is dominated by the
  carrier family (about `r^{120}` lines with census `~2^{125}`), so it never certifies the maximum.
- **Reading.** Every open piece of §12.5 is arithmetic transversality at one large split prime at the `2^{128}` scale. A closing proof
  needs an effective "large field ⇒ transversality" principle for systems of this size. The present tools (norm bounds, Galois,
  sum-product, Stepanov, the polynomial method, moments, peeling) do not supply it.

**12.5 What closing the prize at BLS12-381 still needs.**
1. (L1): a field-free structure theorem beyond the Johnson radius, "rich lines are carrier lines". It has no arithmetic in it, so a
   combinatorial-algebraic proof is conceivable.
2. The one-class pair-poor strata at levels `≥ 2048` (SR): an arithmetic input at a single split prime that no known technique supplies
   (norm bounds, Galois, sum-product and Stepanov all fail, as recorded).
3. The base-locus statement for levels 256–1024.
4. Layers `≥ 3` and the quadratic classification.

BN254 stays an open attack candidate (assembly §5.5). **The prize is not proved.**

## 13. The base-locus statement of §12.3 is a characteristic-zero content statement (harness o026ug, 2026-10-20) `[P]` reduction, `[T]` toys, `[C]` support

**13.1 The reduction `[P]`.** Write `I_D` for the degree-`D` forms vanishing on every secant flat `span\{c_x : x ∈ T\}` (§12.3) and
`L` for the monomial line. A monomial's syndrome is a coordinate vector, so `L` is a coordinate line `L(j_1, j_2)`.
- `I_D` is defined over `Q`: Galois permutes the flats. The torus `z_j ↦ ω^j z_j` (`ω ∈ μ_N`) preserves the union of the flats, and its
  weight spaces are coordinate subspaces. So `I_D` has a basis of weight-homogeneous **integer** forms, and each restricts to `L` as
  `γ^{i_0}P(γ^m)`, `m = N/\gcd(j_2 − j_1, N)`.
- An integer form vanishing on every flat in characteristic zero vanishes on every flat over `F_p` for every `p` with `μ_N ⊂ F_p`: reduce
  the identity `F(Σλ_xc_x) = 0` in `Z[ζ][λ]` modulo a prime above `p`.
- Put `c_L(D) = \gcd` of the coefficients of `F|_L` over the integer forms `F ∈ I_D`. Then **`p ∤ c_L(D)` ⟹ `L ∉ Bs_{F_p}`**, and
  `c_L(D') | c_L(D)` for `D' ≥ D` (multiply by `z_{j_1}^{D'−D}`).

So "the monomial line is not in `Bs_r`" does not need a minor of astronomical height to be a unit at `r`. It needs `r` not to divide one
characteristic-zero integer, the restriction content, which can be certified by a single integer form with a small coefficient on `L`.
Item 3 of §12.5 thereby moves from the field half to characteristic zero (with the char-0 statement `L ∉ Bs_Q` as recorded in §12.3).

**13.2 Toys `[T]`** (o026ug, exact: CRT over 12 primes, rational reconstruction, then exact vanishing on every flat modulo the
BLS12-381 scalar `r` by grid evaluation).

| `N` | `c` | `D` | `dim I_D` | lines outside `Bs` | contents |
|---|---|---|---|---|---|
| 8 | 2 | 7 | 2 (weights 6, 7) | 6 / 6 | all 1; e.g. `F|_{L(0,2)} = γ^7 − γ^3` |
| 16 | 6 | 3 | 20 | 25 / 28 | all 1 |
| 16 | 6 | 4 | 130 | 28 / 28 | 1, and `\| 2` on `L(6,7)` |
| 16 | 5 | 5, 6 | — | 18, 25 / 28 | in `\{1, 3\}` |

The whole forms (in the reconstructed basis) are larger, up to `69 = 3·23` at `c = 5`, `D = 6`, a prime above `D`; their restrictions
to the coordinate lines use only the primes 2 and 3, both `≤ D`. The restrictions vanish at the line's bad
parameters, which are torus orbits, and look like products of `γ^m − κ` with `κ` a root of unity.

**13.3 Conjecture `[C]`.** `c_L(D)` is supported on the primes `≤ D` and on 2. Under it, §12.3's base-locus statement holds at every
prime above `2^{122.2}`, BLS12-381 and BN254 included, from characteristic zero alone.

**13.4 Limits `[D]`.**
- The toys with `c = 5, 6` are far from the prize regime (`c = 3` with `h + 1 = 128`).
- The closest computable analogue, `N = 16, c = 2`, has `I_D = 0` up to `D = 8` (scratch), out of reach here.
- The reported contents are gcds over a `Q`-basis; the lattice content divides them.
- A proof of 13.3 at the prize needs an explicit or structural integer certificate in degree `≈ 2^{90}`–`2^{122}`. This section supplies
  the reduction and the evidence, not the certificate.

**The prize is not proved.**

**13.5 Correction, same day `[X]` / `[D]`.** Two readings above are withdrawn; the reduction of 13.1 (first three bullets) and the
numbers of 13.2 stand.
- **[X] "Item 3 thereby moves from the field half to characteristic zero" (13.1, last paragraph).** `r ∤ c_L(D)` is still the statement
  that one prime does not divide one integer, the same kind as §12.3's "a minor is nonzero mod `r`". The content divides every such
  minor-type quantity, so the requirement is weaker (the best integer of its kind), but it is not a characteristic-zero statement.
  Item 3 stays in the field half.
- **[X] the toys as evidence for 13.3.** A weight-homogeneous form restricts to `L(j_1, j_2)` as `γ^{i_0}P(γ^m)`, `m = N/\gcd(j_2 − j_1, N)`,
  with at most `⌊D/m⌋ + 1` terms. In every row of 13.2 that is at most two terms, so each restriction is a monomial or a binomial whose
  ratio is a bad `γ^m`, rationality forces it to be `±1`, and the observed contents are gcds of very few small integers. The small
  coefficients and the "products of `γ^m − κ`" shape are forced by the torus, and would look the same if 13.3 were false. The
  non-forced regime needs `D ≥ 2m`; at the prize `D/m ≈ 2^{82}`, and the monomial line's characteristic-zero bad ratios include
  record ratios that are not roots of unity (§389), so nothing in 13.2 extrapolates.
- **What 13.3 rests on now `[D]`.** Only the random-integer heuristic that also underlies (A2). A proof would need the union of the
  secant flats to be flat over `Z[ζ][1/(2·D!)]` in degree `D` (no extra forms modulo any prime above `D`), and that fails exactly at the
  higher-order flat intersections, which are not spanned by common points and depend on the records: the field half again.

The prize is not proved.
