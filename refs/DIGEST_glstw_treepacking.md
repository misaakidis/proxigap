# DIGEST — Guo, Li, Shangguan, Tamo, Wootters, *Improved List-Decodability and List-Recoverability of Reed–Solomon Codes via Tree Packings*

44 pp. Local copy `refs/glstw_treepacking.pdf`. Cited here as **`[GLSTW]`**.
MSC 05C05, 05D05, 11T71. (FOCS 2021 / arXiv 2011.04453 lineage; the copy read is the full version
including §6, the hypergraph conjecture.)

**Why this matters to the prize.** It is the state of the art on *beyond-Johnson list-decodability of
RS codes*, and it is the **complementary** case to ours: `[GLSTW]` proves results for *some* choice
of evaluation points (existence), whereas the prize fixes `ℒ` to be **smooth**. Reading the two
together settles what the prize's domain costs — see §6 below and
`notes/SYNTHESIS_three_certificates_20260812.md`.

---

## 1. Results

> ### Theorem 1.1 (near-optimal list-decoding)
> "There is a constant `c ≥ 1` so that the following holds. For any `ε ∈ (0,1]` and any sufficiently
> large `n`, there exist RS codes of rate `R ≥ ε/(c(log(1/ε)+1))` over a large enough finite field
> (as a function of `n` and `ε`), that are `(1−ε, c/ε)`-list-decodable."

> ### Theorem 1.2 (list-recovery beyond Johnson)
> "There is a constant `c ≥ 1` such that … for any `ε ∈ (0,1]`, any positive integer `ℓ`, and any
> sufficiently large `n`, there exist RS codes with rate `R ≥ ε/(c√ℓ(log(1/ε)+1))` over a large
> enough … finite field, that are `(1−ε, ℓ, cℓ/ε)`-list-recoverable."

**This breaks the `1/ℓ` barrier of the list-recovery Johnson bound** (`Cε²/ℓ`) — the first result to
do so at radius `1−ε`.

> ### Theorem 1.3 (strongly perfect hash matrices)
> "Given integers `1 ≤ k < n` and `t ≥ 3`, for a sufficiently large prime power `q`, there exists an
> `n × q^k` matrix, defined on the alphabet `𝔽_q`, such that any set of `t` columns is separated by
> at least `n − k(t−1) + 1` rows."

Recovers Blackburn's optimal `PHF(k(t−1), q^k, q, t)` at `n = k(t−1)` and strengthens it. Proposition
4.1 shows it is optimal among **linear** hash matrices.

**Table 1 (the landscape, verbatim values).** List-decoding at radius `1−ε`:
capacity `R ≤ ε`; Johnson `Cε²` with `q ≥ n`; `[RW14]` `Cε/(log⁵(1/ε)·log q)` — *rate → 0 as `n`
grows*, since RS needs `q ≥ n`; `[ST20a]` exact but only `L = 2,3`; **this work** `Cε/log(1/ε)` at
`q = (1/ε)^{Cn}`. List-recovery: Johnson `Cε²/ℓ`; `[LP20]` `C/(√ℓ·log q)` and only `ρ ≤ 1−1/√2`;
**this work** `Cε/(√ℓ·log(1/ε))` at `q = (ℓ/ε)^{Cn}`.

**Subsequent work (stated in §1.2).** `[FKS20]` (Ferber–Kwan–Sauermann) removes the `log(1/ε)` and
needs only `q = poly(n)`: `(1−ε, O(1/ε))`-list-decodable RS codes of rate `Ω(ε)`. `[GST21]`
(Goldberg–Shangguan–Tamo) pushes the rate to `→ ε/(2−ε)`, and for list-recovery to `→ ε/(1+ℓ−ε)`
— but **does not break the `1/ℓ` barrier**, which remains `[GLSTW]`'s alone.

## 2. The framework — intersection matrices

> ### Definition 2.2 (t-wise intersection matrices)
> "For a positive integer `k` and `t ≥ 3` subsets `I₁,…,I_t ⊆ [n]`, the *`t`-wise intersection
> matrix* `M_{k,(I₁,…,I_t)}` is the `(C(t−1,2)k + Σ_{1≤i<j≤t}|I_i∩I_j|) × C(t,2)k` variable matrix
> with entries in `F[x₁,…,x_n]`, defined as
> `[ B_t ⊗ I_k ; diag(V_k(I_i∩I_j) : {i,j} ∈ C([t],2)) ]`."

Here `V_k(I)` is the Vandermonde restricted to rows `I`, and `B_t` is a basis of the **cycle space**
`C(K_t) ⊆ F^{C(t,2)}`, of dimension `C(t−1,2)`, with basis `B_t = {u^{Δ_{ijt}} : 1 ≤ i < j ≤ t−1}`
(Lemma 2.1). *Nonsingular* means: some `C(t,2)k × C(t,2)k` minor has determinant `≢ 0` as a
polynomial in `𝔽[x₁,…,x_n]`.

**The connection to list-decoding (Figure 1, verbatim shape).** If `f₁,…,f_L+1` all agree with a
received `g` and `I_j := {i : f_j(α_i) = g(α_i)}`, then the vector of differences
`(f⃗_1−f⃗_2, f⃗_1−f⃗_3, …)` is a **kernel vector** of the intersection matrix evaluated at
`(α₁,…,α_n)`. Top block vanishes for any `f_i` (it is the cycle-space relation
`(f_i−f_j)+(f_j−f_l)+(f_l−f_i)=0`); bottom block vanishes because `f_i, f_j` agree on `I_i ∩ I_j`.
**So a list-decoding counterexample ⟹ a singular intersection matrix.**

> ### The weight function (eq. (1))
> `wt(I₁,…,I_t) = Σ_{i=1}^t |I_i| − |∪_{i=1}^t I_i|`, and `wt(I_J) := wt(I_j : j ∈ J)`.

> ### Conjecture 1.5 (= Conjecture 5.7 of `[ST20a]`)
> "Let `t ≥ 3` be an integer and `I₁,…,I_t ⊆ [n]` be subsets satisfying
> **(i)** `wt(I_J) ≤ (|J|−1)k` for all nonempty `J ⊆ [t]`;
> **(ii)** equality holds for `J = [t]`, i.e. `wt(I_[t]) = (t−1)k`.
> Then the `t`-wise intersection matrix `M_{k,(I₁,…,I_t)}` is nonsingular over any finite field."

> ### Conjecture 1.4 (= Conjecture 1.5 of `[ST20a]`) — the optimal-list-decoding target
> "For any `ε > 0` and integers `1 ≤ k < n` with `εn ∈ ℤ`, there exist RS codes with rate `R = k/n`
> over a large enough … finite field, that are list-decodable from radius `1−R−ε` and list size at
> most `⌈(1−R−ε)/ε⌉`."

`[ST20a]` proved Conjecture 1.5 only for `t = 3, 4` (`L = 2, 3`). **`[ST20a]` Theorem 5.8:
Conjecture 1.5 ⟹ Conjecture 1.4.**

## 3. The new mechanism — tree packing

> ### Lemma 3.2 (Nash-Williams `[NW61]`, Tutte `[Tut61]`)
> "A multigraph contains `k` edge-disjoint spanning trees if and only if for every partition `P` of
> its vertex set it has at least `(|P|−1)k` cross-edges."

> ### Theorem 3.1 (the main unconditional nonsingularity result)
> "Let `t ≥ 2` be an integer and `I₁,…,I_t ⊆ [n]` be subsets satisfying **(i)** `I_i∩I_j∩I_l = ∅` for
> all `1 ≤ i < j < l ≤ t`; **(ii)** `wt(I_J) ≤ (|J|−1)k` for all nonempty `J ⊆ [t]`; **(iii)**
> `wt(I_[t]) = (t−1)k`. Then the `t`-wise intersection matrix `M_{k,(I₁,…,I_t)}` is nonsingular over
> any field."

**The proof, in one sentence.** Build a multigraph `G` on `t` vertices with `|I_i∩I_j|` parallel edges
between `v_i, v_j`. Claim 3.3: under (i), `wt(I_J) = Σ_{{i,j}⊆J}|I_i∩I_j|` (inclusion–exclusion kills
all higher terms), so `G` has exactly `(t−1)k` edges and each induced subgraph on `V_i` has at most
`(|V_i|−1)k` — which is **precisely** Nash-Williams–Tutte's cross-edge condition (Claim 3.4). Then

> `∏_{i} M_{i,σ(i)}` is a nonzero monomial in `x₁,…,x_n` **iff** `σ` picks out a **tree packing** of `G`.

Under (i) all such monomials are **distinct**, so no cancellation and `det(M) ≢ 0`. Claim 3.5:
"Removing a set of columns from `B_t` will not reduce its row rank iff the columns are labeled by an
acyclic subgraph of `K_t`" — the bridge from linear algebra to spanning trees.

**Why (i) is needed and what it costs.** With three-wise intersections, distinct tree packings can
produce the *same* monomial and cancel. §5 works around it: choose a random `J ⊆ [t]` (Lemma 5.8,
Corollary 5.9), greedily thin the sets to `I'_j ⊆ I_j` with empty three-wise intersections
(Lemma 5.10 → Lemma 5.3), at the price of `Θ(log t)` slack in (i)/(ii) — **which is exactly the
`log(1/ε)` loss in Theorems 1.1/1.2.**

## 4. §6 — the hypergraph Nash-Williams–Tutte conjecture

> `H` is **`k`-weakly-partition-connected** if for every partition `P` of `V(H)`,
> `Σ_{e∈E(H)}(P(e) − 1) ≥ k(|P|−1)`, where `P(e)` = number of parts `e` meets.
>
> A **tree-assignment** of `H` replaces each edge `e` by a tree `F_e` on `|e|−1` edges spanning `e`,
> each edge labelled `e`. For a tree-decomposition `(T₀,…,T_{k−1})` of an edge-labelled graph, its
> **signature** is `v^{(T₀,…,T_{k−1})} := Σ_{i} i·v^{T_i}` where `v^T_e` counts label-`e` edges in `T`.
> `G` is **`k`-distinguishable** if it has `k(t−1)` edges and some tree-decomposition has a *unique*
> signature.

> ### Conjecture 6.1 (Hypergraph Nash-Williams–Tutte)
> "Let `t` and `k` be positive integers. Every `k`-weakly-partition-connected hypergraph `H` on `t`
> vertices has a `k`-distinguishable tree-assignment."

> ### Theorem 6.2
> "Conjecture 6.1 implies Conjecture 1.5 and thus Conjecture 1.4."

**Evidence given.** (a) The *existence* half is free: every tree-assignment of a
`k`-weakly-partition-connected hypergraph is a `k`-partition-connected graph, so NWT gives the tree
packing. **"The hard part of Conjecture 6.1 is the 'uniqueness' part, finding a spanning tree
partition with a unique signature."** (b) **Theorem 6.4** (from `[CS07]` Steiner tree packings +
`[CCV09]` disjoint bases of polymatroids): "Every `C(log t)k`-weakly-partition-connected hypergraph
`H` on `t` vertices has a tree-assignment with a `k`-distinguishable subgraph." This yields a
**second proof of Theorem 1.1**, with the `O(log t)` reappearing as the `O(log 1/ε)` rate loss.
(c) `[BJT03]` shows the `log` in `[CS07, CCV09]` cannot be removed *for their statement* — but
Example 6.3 shows distinguishability can hold even when `H` has no partition into `k` connected
sub-hypergraphs, so the log may still be removable here.

> ### Lemma 6.5 (sufficient condition)
> If for all `J ⊊ [t]`, `Σ_{e}max(0,|e∩J|−1) ≤ k(|J|−1)` and `Σ_e (|e|−1) ≥ k(t−1)`, then `H` is
> `k`-weakly-partition-connected.

Frank–Király–Kriesell `[FKK03]` is the known hypergraph NWT for the *partition-connected* (not
*weakly*) notion.

## 5. Known negative results, as reported here

- `[BKR10]` (Ben-Sasson–Kopparty–Radhakrishnan): **some** RS codes are *not* list-decodable
  substantially beyond Johnson.
- `[GR06]`: **some** RS codes are not list-*recoverable* beyond Johnson.
- `[CW07]`: even if they were, in some regimes finding an efficient decoder is unlikely — "does not
  apply to our parameter regime when the field size is large."

## 6. Findings — what this pins down for the prize

1. **`[GLSTW]`'s `ε` is our `h/n` exactly, and its optimal list size is our `(n−k)/h`.**
   With radius `δ = 1−R−ε`, agreement `j = n(1−δ) = k + εn`, so `h := j − k = εn`. Conjecture 1.4's
   list bound `⌈(1−R−ε)/ε⌉` is `⌈(n−k−h)/h⌉ = ⌈(n−k)/h⌉ − 1`. **Dictionary established.**
2. **The coset ladder is an `ε_mca` counterexample, NOT a list-decoding one — do not conflate them.**
   At `ρ = 1/2, N = 256` the ladder (`notes/THEOREM_B_norm_descent_20260812.md` §3) produces
   `C(256,129) ≈ 2^{251.7}` codewords, against Conjecture 1.4's optimum `(n−k)/h = 128` at the same
   `ε` — but they sit on `2^{251.7}` **different** received words `f₁+γ_B f₂`, one per `B`. Fixing
   `γ` leaves a single-word list of size 1 (precisely when the `γ_B` are distinct, which is L2).
   Worse, on the smooth domain with `n, k` both powers of two the single-word coset list at a
   monomial is **empty**: `M | j` and `h < M` are incompatible when `M | k`. **So nothing here shows
   smooth RS codes are `[BKR10]`-style bad for list-decoding** — only that they are bad for mca. The
   cofactor case (`deg f₁ > |A|`) is where a genuine list statement would have to come from, and it
   is open. See `notes/SYNTHESIS_three_certificates_20260812.md` §5: the *same* map `Ψ` makes the mca
   attack work (injectivity) and the list blow-up fail (non-injectivity) — they are opposites, which
   is why `[CS25]`'s "mca safety ⟹ list safety" does not reverse.
3. **The two papers are the two halves of one method.** Both prove *a structured determinant is
   nonzero*. `[GLSTW]` treats the `α_i` as **free variables** and certifies non-vanishing by
   **monomial uniqueness** (a signature-unique tree packing). The prize fixes `α_i = w^i`, so the
   determinant is a **specific algebraic number**, and non-vanishing must be certified by **size**
   (a resultant bound) — which is exactly what our Theorem B does. See
   `notes/SYNTHESIS_three_certificates_20260812.md`.
4. **The weight function is a polymatroid rank.** `wt(I_J) ≤ (|J|−1)k` is a base-packing condition,
   which is why NWT (Edmonds' matroid base-packing in the graphic case) is the right tool — and why
   `[CCV09]`'s polymatroid result is the available relaxation. Our `h = j − k` is the same excess in
   the `t = 2` case (`wt(I₁,I₂) = |I₁∩I₂|`).
5. **Field size is the hidden cost.** `[GLSTW]` needs `q = (1/ε)^{Cn}` — *astronomically* larger than
   the prize's `q < 2^{256}` with `n = 2^{20}`. `[FKS20]`'s `q = poly(n)` is the only prior result in
   a field regime the prize could even host, and it does not apply to a *fixed* `ℒ`. **No existing
   beyond-Johnson RS result applies to the prize's instance.** That is the gap our program occupies.
