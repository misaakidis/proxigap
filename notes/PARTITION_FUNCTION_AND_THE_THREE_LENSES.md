# The PTE count is a **partition function**; and what topology, geometry and dynamics actually contribute

*2026-07-27. Prompted by a suggestion to look at Bianconi,* Gravity from Entropy *(arXiv:2408.14391v7)
and to view the problem through topology, geometry and dynamics. **On the paper: there is no
technical bridge.** It derives modified Einstein equations from a quantum relative entropy
`L = −Tr ln(G̃ g̃⁻¹)` on Dirac–Kähler fields; nothing in it touches Reed–Solomon list decoding, `μ_n`,
or cyclotomic counting, and manufacturing an analogy would be exactly the error this corpus has spent
the session correcting. **What does transfer is the functional**: a log-determinant of an operator.
Our count has an exact determinant form, derived and verified below — and each of the three lenses
turns out to name something that was already load-bearing.*

---

## 1. `[THM]` The count is a partition function over `μ_n`

Let `ε_ξ(x) = e_p(Q_ξ(x))` for `x ∈ μ_n`, `Q_ξ(x) = Σ_{r≤w} ξ_r x^r`, and `U_ξ = diag(ε_ξ(x))`.
The generating function for **disjoint ordered pairs** `(A,B)` weighted by their syndromes is
`∏_x (1 + zε_ξ(x) + w\overline{ε_ξ(x)})`; at `z = w = 1`, orthogonality over `ξ` gives

> ### `(P)`  `#{(A,B) disjoint : p_r(A) = p_r(B), r ≤ w}  =  p^{−w} Σ_{ξ∈F_p^w} Z(ξ)`,
> `Z(ξ) = ∏_{x∈μ_n} ( 1 + 2cos(2π Q_ξ(x)/p) )`

and dropping disjointness, with `det(I + U_ξ) = ∏_x(1 + ε_ξ(x))`,

> ### `(D)`  `#{(A,B) any subsets : p_r(A) = p_r(B)}  =  p^{−w} Σ_ξ |det(I + U_ξ)|²`

**Verified exactly**, brute force against the `ξ`-sum:

```text
   n=6 w=2 p=37 :  disjoint  9 vs 9.000000 (diff 5e-14)    any-size  100 vs 100.000000 (diff 1e-14)
   n=8 w=2 p=73 :  disjoint  9 vs 9.000000 (diff 1e-13)    any-size  324 vs 324.000000 (diff 9e-13)
   n=8 w=3 p=73 :  disjoint  9 vs 9.000000 (diff 5e-13)    any-size  324 vs 324.000000 (diff 2e-11)
```

`(D)` is a **second moment of a characteristic polynomial** — the object of Keating–Snaith moment
theory — for the diagonal unitary `U_ξ` built from the Weyl polynomial. `(P)` is its ternary
analogue: a classical partition function whose "sites" are the points of `μ_n` and whose local weight
is `1 + 2cos`.

### 1.1 `Z(0) = 3^n` — and the corpus's `3^n` identity is stated wrongly

At `ξ = 0` every `cos = 1`, so `Z(0) = 3^n`: the counting-threshold numerator is exactly the
**zero-mode of the partition function**. But `THE_COUNTING_THRESHOLD_AND_WHAT_IS_LEFT.md:45` writes

```text
        Sum_a C(n,a) C(n-a,a)  =  3^n            <-- FALSE
```

The correct identity is `Σ_{a,b} C(n,a)C(n−a,b) = 3^n` (sizes **unequal** allowed). The equal-size sum
is the **central trinomial coefficient** `T_n`:

```text
   n = 6 :  Sum_a C(6,a)C(6-a,a) = 141      3^6  = 729
   n = 8 :  Sum_a C(8,a)C(8-a,a) = 1107     3^8  = 6561
```

`T_n ≈ 3^n·√(3/(4πn))`. **The threshold value is unaffected** — taking logs and dividing by `n`
turns the discrepancy into `−(log n)/(2n)`, a relative correction of order `1/(n log 3)` — but the
line is tagged `[THM]` and the identity as written is false. Fixed here, not silently.

## 2. `[THM]` A closed form for the threshold comparison — `G_s` is the central trinomial

`THRESH.STRATIFIED.TIGHT` reduced everything to whether `P_s = G_s/3^s > 1/3`, with `G_s` the number
of `{0,A,B}`-labellings of `s` points (half of weight `+1`, half `−1`) having equal signed sums. That
`G_s` has a closed form:

> **Lemma.** `G_s = T_s`, the central trinomial coefficient `Σ_a C(s,a)C(s−a,a)`.
>
> *Proof.* Write `A = A⁺ ⊔ A⁻`, `B = B⁺ ⊔ B⁻` by weight. The condition
> `|A⁺| − |A⁻| = |B⁺| − |B⁻|` is `|A⁺| + |B⁻| = |B⁺| + |A⁻|`, and swapping the labels `A ↔ B` on the
> negative-weight points is an involution turning it into `|A| = |B|`. `∎`

Checked: `G_2 = 3 = T_2`, `G_4 = 19 = T_4`, `G_8 = 1107 = T_8`, `G_16 = 5196627 = T_16`.

> ### `[COROLLARY]` `P_s = T_s/3^s ≈ √(3/(4πs))`, so `P_s > 1/3` iff `s < 27/(4π) = 2.15`.
> Only `s = 2` qualifies, and there `P_2 = 1/3` **exactly**. So no single level ever beats the
> generic stratum — the numerical table of `THRESH.STRATIFIED.TIGHT` now has an asymptotic proof
> behind it, not just eight computed rows. **§6.2 upgrades this to an exact statement for every `s`.**

## 3. The three lenses, and what each one is actually doing

Each names something already load-bearing. None of them is decoration, and none of them supplies the
missing saving.

### `[TOPOLOGY]` The strata are the layers of the pro-2 covering tower

`Φ_{n/2^e} | F` is not an ad-hoc condition. Under `Q[μ_n] ≅ ⊕_{d|n} Q(ζ_d)` the vector `δ` decomposes
into isotypic components, and the level-`e` condition says the component at `Q(ζ_{n/2^e})` vanishes.
The levels are the layers of the tower of covering maps

```text
   μ_n --x²--> μ_{n/2} --x²--> μ_{n/4} --> ⋯ --> μ_1
```

and "condition `r` becomes free" means the class of `δ` dies at the layer `n/2^{v₂(r)}`. `PTE.VANISHING.
STRATUM` is thus a statement about where in the tower the ternary mass sits, and `THRESH.STRATIFIED.
TIGHT` says: **no layer of the tower carries more ternary mass, per unit of codimension bought, than
the whole space does.** That is the topological content, and it is the theorem.

### `[GEOMETRY]` Codimension versus entropy, and the extremal stratum is *linear*

The threshold is a trade: stratum `S` sits at codimension `w(1−frac_S)` in the syndrome map and
carries entropy `≤ n(1−frac_S)·log 3`. The factor `(1−frac_S)` cancels **exactly**, which is why the
threshold does not move. The saturating case is `Φ_S = (X^n−1)/(X^m−1)`, i.e. `δ` constant on residue
classes mod `m` — a **linear** subvariety, and it is precisely the coset/block family. So among all
cyclotomic strata the extremal one is the flat one. That is a genuine geometric statement and it
identifies the block construction as the unique extremizer of the counting bound.

### `[DYNAMICS]` The `μ_n`-action sets the resolution; the count is a transfer-operator average

Two distinct dynamical facts, both of which bit this session:

1. **The dilation action.** `μ_n` acts freely on generic solutions, so every count is quantised in
   units of `n`. This is not a remark — it is what resolved the odd-`a` anomaly (`GAS.INDEX.
   RESOLUTION`): the gas index is exact whenever `E[orbits] = G/n ≥ 1` and blind below it, and every
   "miss" the corpus had logged was a sub-resolution cell.
2. **The partition function.** `(P)` writes the count as a `ξ`-average of `Z(ξ) = ∏_x(1+2cos(θ_x))`
   over the orbit `μ_n` — the shape of a transfer-operator / dynamical zeta evaluation, with
   `Z(0) = 3^n` the high-temperature term. The corpus's Kurlberg–Rudnick arithmetic-quantum-chaos
   link is where this connects to the literature.

## 4. `[HONEST]` What the reformulation does *not* buy

`(P)` is exact and free, and it makes the `3^n` numerator conceptual rather than combinatorial. It
does **not** by itself improve the threshold, because `|Z(ξ)| ≤ 3^n` pointwise is all one gets for
free, and that is the union bound already in hand. Any gain must come from **cancellation** in
`Σ_{ξ≠0} Z(ξ)` — i.e. from equidistribution of `Q_ξ` on `μ_n`, which is `Conj:SA`-type input.

Worth recording, because it is visible in the data above: at `n=6, w=2, p=37` the total is `9` while
`p^{−w}Z(0) = 729/1369 = 0.53`. **The `ξ ≠ 0` part carries `94 %` of the count.** Past the threshold
the answer is not the entropy term at all — it is the structured solutions, consistent with
`PTE.BLOCK.FLOOR`, where the collision count bottoms out at the coset floor `720` and stays there.

| claim | tag |
|---|---|
| `(P)`: disjoint count `= p^{−w} Σ_ξ ∏_x(1 + 2cos(2πQ_ξ(x)/p))` | **[THM]** verified `5e-14` |
| `(D)`: any-size count `= p^{−w} Σ_ξ \|det(I + U_ξ)\|²` | **[THM]** verified `1e-14` |
| `Σ_a C(n,a)C(n−a,a) = 3^n` as stated in the threshold note | **[FALSE]** — it is `T_n ≈ 3^n√(3/4πn)`; threshold value unaffected |
| `G_s = T_s` (central trinomial), so `P_s ≈ √(3/4πs)` | **[THM]** — gives `THRESH.STRATIFIED.TIGHT` an asymptotic proof |
| the strata are the layers of the pro-2 covering tower of `μ_n` | **[DERIV]** |
| the extremal stratum is linear, and is the block family | **[THM]** — `THRESH.STRATIFIED.TIGHT` |
| the partition-function form improves the threshold | **[FALSE]** — pointwise `\|Z\| ≤ 3^n` is the union bound |
| any connection to Bianconi's entropic gravity beyond the shared `log det` functional | **[NONE FOUND]** |

---

## 6. `[THM]` The trinomial reference closes §2 exactly — no asymptotics needed

*Sources: MathWorld* Central Trinomial Coefficient*, OEIS A002426, the trinomial triangle.*

The generating function is `Σ T_n x^n = 1/√((1+x)(1−3x))`, with recurrence
`n·T_n = (2n−1)T_{n−1} + 3(n−1)T_{n−2}`, `T_0 = T_1 = 1`. The dominant singularity at `x = 1/3`
gives `T_n ~ (√3/2)·3^n/√(πn) = 3^n√(3/4πn)` — confirming the constant §2 used, from the generating
function rather than by fit.

### 6.1 The probabilistic reading, and why it is the *same* object as `Z`

```text
   P_n := T_n / 3^n  =  P( S_n = 0 ),     S_n = sum of n iid uniform on {−1, 0, +1},
   characteristic function   φ(t) = (1 + 2cos t)/3 .
```

That `φ` is **exactly the local weight of the partition function** `Z(ξ) = ∏_x(1 + 2cos(2πQ_ξ(x)/p))`
of §1, normalised. So `Z(0) = 3^n` and `T_n = (1/2π)∫(1+2cos t)^n dt` are the same function evaluated
at the constant configuration and averaged over the diagonal. The central trinomial coefficient is
the diagonal of `Z`.

### 6.2 `P_n` is non-increasing — proof, so §2's comparison is exact

`P_n − P_{n+1} = E[φ^n(1−φ)]`, and

```text
   1 − φ(t)  =  (2 − 2cos t)/3  =  (4/3)·sin²(t/2)  ≥  0     always.
```

* **`n` even:** `φ^n ≥ 0`, so `P_n ≥ P_{n+1}` immediately.
* **`n` odd:** `φ < 0` only on `|t| ∈ (2π/3, π]`, where `|φ| ≤ 1/3`, so the negative part is at most
  `(1/2π)(2π/3)(1/3)^n(4/3) = (4/9)3^{−n}`. The positive part is at least the contribution of
  `t ∈ [0.5, 1]`, where `φ ≥ (1+2cos 1)/3 = 0.694` and `sin²(t/2) ≥ 0.061`, giving
  `≥ 0.0065·(0.694)^n`. The ratio is `0.0065·(2.08)^n / 0.444 > 1` once `n ≥ 6`, so `P_n > P_{n+1}`
  for odd `n ≥ 7`; `n = 3, 5` are checked directly (`0.2593 > 0.2346`, `0.2099 > 0.1929`). `∎`

Verified with no exception for `n ≤ 4000` via the recurrence.

> ### `[COROLLARY]` `P_s ≤ 1/3` for every `s`, with equality exactly at `s ∈ {1,2}` — and `P_1 = P_2 = 1/3`
> **exactly**, `1` and `3/9`.
>
> So the comparison `THRESH.STRATIFIED.TIGHT` reduces to — *does some level satisfy `P_s > 1/3`?* —
> is now answered **exactly and for all `s`**, not asymptotically and not from eight computed rows.
> The single level `e = 0` (`s = 2`) is exactly neutral and every deeper level is strictly worse.
> The counting threshold `γ > 0.7925/log₂ n` is unconditional.

## 7. `[NONE FOUND]` Tensor spectral theory — checked, and the corpus is already past it

*Re: Qi & Luo,* Tensor Analysis: Spectral Theory and Special Tensors *(2017).*

There **is** a natural tensor here, and it is worth writing down before saying no. The moment ladder
is a genuine `k`-form contraction: with `N̂(ξ) = E_a(ξ)`,

```text
   Σ_z N(z)^k  =  p^{−w(k−1)} · Σ_{ξ_1 + ⋯ + ξ_k = 0}  ∏_j E_a(ξ_j)   =   T(E_a, …, E_a) ,
```

`T` being the adjacency tensor of the sum-zero `k`-uniform hypergraph on `F_p^w` — symmetric,
nonnegative, order `k`. And `Λ_max = lim_k (Σ_z N(z)^k)^{1/k}` is the `ℓ^∞` limit of that ladder.
So the shape matches the book's subject: a nonnegative symmetric tensor, an `ℓ^p → ℓ^∞` question.

**Two reasons it does not move anything here**, both already in the ledger:

1. **In the `z`-domain the tensor is diagonal.** `N(z) ≥ 0` and `Σ_z N(z)^k = ‖N‖_k^k`, so
   Perron–Frobenius has no content — the eigenvalue *is* the max. The step that matters is
   `‖N‖_2, ‖N‖_3 → ‖N‖_∞`, and that is exactly `GAP.SA.TO.C1`, which records that the only route out
   (Cauchy) gives `Λ_max ≪ n^{3/2}`, **worse** than the free unconditional `⌊n/3⌋`. Interpolation
   loses here, and tensor language does not change which norms are known.
2. **The relaxation lane it points to is already open and already measured.** Copositive/completely
   positive tensors are the language of SOS relaxations, i.e. the Lasserre hierarchy above the
   Delsarte LP. The corpus has that lane: `sos6_sdp_levels12_vacuous.md` (levels 1 and 2 **vacuous**),
   `sdp3_interpretation_and_controls.md` (level 3 run), and `GAP_LEDGER.md` §G5 already lists
   "Delsarte LP/SOS" among the four families that output constants.

> ### `[NONE FOUND]` `NEG.TENSOR.SPECTRAL`
> No lever found. The tensor framing names the gap correctly — nonnegative object, `ℓ^p` data,
> `ℓ^∞` target — but the corpus has both (i) the reason interpolation cannot close it and (ii) the
> SDP hierarchy that would be the alternative, with its first two levels already measured vacuous.
> Recorded so the direction is not re-proposed.


---

## 8. `[THM]` The zero mode has four specialisations — and two of them are on the binomial list

Prompted by a list of binomial-coefficient topics. Of ~35 items, two have real contact:
**central binomial coefficient** and **Chu–Vandermonde**. They fill in a table the corpus had only
one corner of. The local weight per site is `1 + z·ε + w·ε̄`; setting `ξ = 0` (so `ε = 1`) and
specialising gives the zero mode `Z(0)` under four different restrictions:

| | **any sizes** | **equal sizes `\|A\|=\|B\|`** |
|---|---|---|
| **`A, B` disjoint** | `3^n` | `T_n` — central **trinomial** |
| **`A, B` arbitrary** | `4^n` = `\|det(I+U_0)\|²` | `C(2n,n)` — central **binomial**, by Chu–Vandermonde |

Verified by brute force for `n = 1..8`, all four corners. The bottom-right is `Σ_a C(n,a)² = C(2n,n)`,
which is Chu–Vandermonde; the top-right is `Σ_a C(n,a)C(n−a,a) = T_n`.

This is the cleanest statement of §1.1's correction: the corpus wrote the **top-right** quantity and
set it equal to the **top-left** value. The two differ by `√(4πn/3)`.

> ### `[NOTE]` The rest of the binomial list has no contact.
> Apéry numbers, ballot problem, Bernoulli triangle, Christmas-stocking, star-of-David, Klee,
> Stanley, Strehl, Székely, Lah, fibonomial, `q`-binomial, Roman coefficients, Wolstenholme,
> Sárkőzy, Erdős squarefree, kings problem: none touches a live object here. `q`-binomials count
> subspaces, not subsets; Wolstenholme and Sárkőzy are congruence/divisibility statements about
> `C(2n,n)`, and our counts are real-valued densities, not residues.

### 8.1 `[CORRECTION]` And the transport-in-`m` idea this suggests is already retracted

Chu–Vandermonde is a convolution identity, and the natural thought is that the size decomposition
`M = Σ_{a′} D(a′)·C(n−2a′, a−a′)` is a **transport theorem in `m`** — the thing `GAP.MUNIFORM`
names as *the* binding difficulty. **It is not, and the corpus already knows why.**
`C1_convergence_and_bounds_map.md` §B.5 records:

```text
   [RETRACTION]  Naive convolution inequality  Sum C(n/4,·) <= Lambda_0  is FALSE
                 -- the condensate reoccupies touched cosets.
                 Witness n=16, m=12, p=1153:  LHS = 15  >  Lambda_0 = 4,  true G = 1.
                 Reduced-domain repair also false.  Found by 3 independent angles.
```

So the coset construction transports **lower** bounds in `m` for free, and the convolution route to
an **upper** bound is dead. `(*)` is an exact identity for the collision count `M`, not for
`max_z N_m(z)`, and the two are what `GAP.SA.TO.C1` separates.

### 8.2 `[CORRECTION]` `N8.CONDENSATE.TIGHT` partly reproduces a known result

`ENTROPY_AND_CRITICAL_TEMPERATURE.md:65` already records *"`m = 8` (`4 | m`, so `Λ₀ = 28 = Λ_max`, a
real condensate)"*. So the equality at `n=32, m=8` was known. **New here** are the `p`-dependence
(the `60 → 28` transition near `p^w ≈ C(n,m)/4`) and the block-free column; **not new** is the
equality itself. Downgraded in the ledger accordingly.

---

## 9. `[NEG]` The "pure cancellation" direction, taken and closed

*I ranked this the most promising direction and then took it. It closes negative, on three counts.
The constants it produced are real and are kept; the route is not.*

### 9.1 The constants, derived before any measurement

Model the phases `θ_x = 2πQ_ξ(x)/p` as iid uniform — the "no arithmetic" null — so `Z` is a product
of iid copies of `V = 1 + 2cos θ`:

| | derivation | value |
|---|---|---|
| `E[V]` | `1 + 2E[cos] ` | **`1` exactly** ⟹ `E[Z] = 1`, so `T ≈ 1 + 3^n/p^w`, the `1` being the trivial pair `(∅,∅)` |
| `E[log\|V\|]` | Jensen + `M(1+x+x²) = 1` (both roots on the unit circle) | **`0` exactly** |
| `E\|V\|` | `1+2cos` vanishes at `2π/3`, so split the integral | **`1/3 + 2√3/π = 1.435991…`** |

The third gives `Σ_{ξ≠0}\|Z\| ≈ p^w c^n` with `c = 1.436`, and predicts a cancellation factor
`\|ΣZ\|/Σ\|Z\| ≈ c^{−n}`. Jensen forces `c > 1` strictly, since `E log\|V\| = 0`.

### 9.2 Measured — the absolute prediction holds, the cancellation prediction does not

```text
    n    p     T (true)  1+3^n/p^w   p^-w S_nz   S|Z|/(p^w c^n)   |S|/S|.|      c^-n
    8   73       9.000     2.231       7.769         1.05          0.409      5.5e-2
   12  157     189.000    22.560     167.440         2.91          0.748      1.3e-2
   16  257     817.000   652.739     165.261         1.59          0.319      3.1e-3
   20  401   23841.000 21684.848    2157.152         2.13          0.729      7.2e-4
   24  577  917025.000 848318.619   68707.381        15.59         0.746      1.7e-4
```

`Σ\|Z\| ≈ p^w c^n` holds within a factor `≤ 16` — the `E\|V\|` constant is right. But the measured
cancellation is `0.3–0.75`, i.e. **`O(1)`, not `c^{−n}`**. There is essentially no cancellation.

### 9.3 Three reasons the direction is closed

1. **It is circular.** `Σ_{ξ≠0}Z(ξ) = p^w·T − 3^n` is an *identity*. Asking how much cancellation
   there is *is* asking for `T`. The same failure mode as `NEG.LARGESIEVE.TJ` earlier in this
   session — an exact rewriting mistaken for a handle.
2. **The regime where cancellation is forced is unreachable.** Past the counting threshold `T` is
   `O(1)` (the coset floor) while `Σ\|Z\|/p^w ≈ c^n → ∞`, so the cancellation factor is *forced* to
   be `≈ T/c^n` — derived, not discovered. But being past the threshold needs
   `w > 0.79n/log₂ n`, and then the grid `p^w` is astronomical: at `n = 24` it needs `w ≥ 5`, i.e.
   `577⁵ = 6.4×10¹³` points. **Every measurement above is in the gas regime**, where `T` is huge and
   positive and no cancellation is expected or required. I tested the null where it was never going
   to apply.
3. **`max_{ξ≠0}\|Z(ξ)\|` is a sampling maximum, not an arithmetic invariant.** At fixed `n`, growing
   `p`:

```text
    n=12 :  p = 157, 181, 193, 229, 241  ->  max|Z| = 2.68, 2.94, 3.05, 3.33, 3.41  (x10^5)
    n=16 :  p = 257, 337, 353, 401, 433  ->  max|Z| = 0.45, 0.58, 1.50, 1.66, 2.48  (x10^6)
```

It rises steadily with the number of samples and shows no `p`-stable value, so a union bound on it
has no content uniform in `p` — which is the only kind the milestone accepts.

> ### `[NEG]` `NEG.PARTITION.CANCELLATION`
> The cancellation in `Σ_{ξ≠0}Z(ξ)` is an identity restated, is forced rather than discoverable in
> the regime that matters, and is unmeasurable there by direct summation; and `max_{ξ≠0}\|Z\|` is a
> sampling maximum. **Kept from the attempt:** `E[Z] = 1`, `E[log\|Z\|] = 0` (Mahler measure of
> `1+x+x²` is `1`), and `E\|V\| = 1/3 + 2√3/π`, with `Σ\|Z\| ≈ p^w c^n` verified to within `16×`
> over `n = 8…24`.
