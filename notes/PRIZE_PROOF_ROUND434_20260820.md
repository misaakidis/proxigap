# PRIZE ROUND 434 — the two-place method (R7): sums die at the origin, structure lives at the horizon, and the ultrametric is a strong antichain

**2026-08-20. Symbolic only.** This round formalizes the user's directive as method rule R7 and
applies it. Deliverables: the three faces of smoothness pinned as one theorem (§2 — including the
exact statement behind "smooth lattice": the canonical lattice is **cubic**), the two-anchor
picture of the Laurent expansion (§3), and the **antichain triangularization** (§4) — the skeleton
the depth bookkeeping of B38's induction was missing.

> **Method rule R7 (the two-place method).** Whenever a quantity demands summing, averaging,
> residues, or products — route it to the **complex place**, where sums of roots of unity vanish
> about the origin (trace orthogonality, character sums, the balance identity) and only structure
> survives **at the horizon** (`z ↦ 1/z`: from infinity a balanced configuration dissolves to its
> product; leading terms are structural, accidents are local). Whenever a quantity demands
> rigidity, ties, or classification — route it to the **𝔮-adic place**, where the tree is a
> **strong antichain**: distinct branches are pairwise incompatible, no cross-branch cancellation
> exists, and vanishing forces co-branch ties, which are structure. *Never sum where the metric
> is an antichain; never classify where the metric cancels.*

R7 is the sharpened form of Part IX's division of labour, and it retro-names proofs already in
the chain: B34's dual form (head = tail via a global vanishing) is a horizon argument; C4's
orthogonality is an origin argument; B36's order formula is antichain reading.

---

## 1. The origin toolkit (the complex place's vanishing table) `[P]`

| vanishing | statement | where used |
|---|---|---|
| trace | `Tr(ζ^c) = 0` for `0 < c < h` (sum over odd embeddings) | orthogonality, C4 |
| character | `Σ_{x∈μ_n} x^c = 0` for `n ∤ c` | moments-are-monomials (axiom A1's use) |
| balance | `Σ_{α∈T} α·e_{j−1}(T∖α) = j·e_j(T)` | B25, B35 |
| Parseval | `Σ_a |σ_a(φ_v)|² = (n/2)·Σ v_c²` | the weight floor C4 |

All are "sums disappear with regards to the origin": the group's center of mass is `0`, so full
orbits contribute nothing and only the *unbalanced part* of any configuration survives an
archimedean sum. This is why the mean (Eisenstein) parts of the census are exact and structural,
and accidents are the unbalanced residue (R432 §4: cuspidal).

## 2. The three faces of smoothness `[P]` — one axiom, three places

Sparsity of the vanishing polynomial (`Z_𝒟 = x^n − 1`, `n = 2^k`) manifests at each place as the
strongest possible degeneration of that place's geometry:

| place | face | mechanism it powers |
|---|---|---|
| `𝔮` (above 2) | **total ramification**: one point of multiplicity `n` (`(x−1)^n`) | the digit calculus, B1–B5 |
| `∞` (complex) | **the canonical lattice is CUBIC**: `⟨ζ^i, ζ^j⟩ = Tr(ζ^{i−j}) = (n/2)·δ_{ij}`, so `ℤ[ζ_{2^k}] ≅ √(n/2)·ℤ^{n/2}` | the weight floor and every theta/Parseval step, C4 |
| `𝔭` (admissible) | **total splitting**: trivial Frobenius, `n` rational points | the rigidity-free place, C17 |

The middle face is the exact content of "we are working on a smooth lattice": the ideal-lattice
questions (TIV, floors, theta) are about the *cubic* lattice `ℤ^h` cut by one index-`p`
congruence sublattice — nothing fancier. And the cubicity is *special to 2-powers* (for odd
prime `n`, `Tr(ζ^Δ) = −1 ≠ 0`): smoothness is the unique case where the three degenerations
coincide. Proposed as CHAIN C19.

## 3. The two anchors `[P-observation]` — the Laurent expansion is anchored at both ends

`z ↦ 1/z` swaps the origin and the horizon, and on indices it is reciprocity `j ↦ m−j` (B8).

- **Origin anchor:** small `j` — shells and Lam–Leung (B27/B28) classify everything anchored at
  index 1.
- **Horizon anchor:** `j` near `m` — the leading coefficient from infinity is `e_m(T) = ∏T`, the
  **product word**: the attack C6 *is the horizon's own census* (its equidistribution is the
  grain, B7). From the horizon a configuration dissolves into a single root of unity — exactly
  "seen from far away, structure only".
- **The open items live at the equator** `j* = m/2`, the fixed point of the swap, maximally far
  from both anchors — and under one fold *both* anchor-distances halve (`j ↦ (j−1)/2` and
  `m−j ↦ (m−j−1)/2`): the descent squeezes the equator toward the anchors symmetrically, one bit
  per fold. B34's dual form ("the generator equals its own tail") is the local version: when the
  head resists, compute the global sum by a vanishing and read the head from the horizon.

## 4. The antichain triangularization `[P-route]` — the skeleton of the depth bookkeeping

The target ring `𝔽₂[u]/(u^h)` has **one-bit graded pieces**: at each order `d` the coefficient is
a single element of `𝔽₂`. Hence for any resummation of the kernel condition into terms
`V₁, …, V_r` (e.g. the pair terms `(α+α′)e_{j−1}(T̂∖pair)` of B38):

1. **Vanishing is parity-per-order**: `ΣV_i = 0` ⟺ at every order `d`, evenly many terms
   contribute.
2. **Distinct leading orders forbid kernels**: if the leading orders `ord(V_i)` are pairwise
   distinct, the minimal one survives — no cancellation. (This is the strong-antichain principle:
   cross-branch terms cannot interfere.)
3. **So a kernel forces leading-order collisions**, and leading orders are tree data (B36's Lucas
   order formula + the Newton valley of the `e`-factor): a collision is a 2-adic coincidence of
   addresses — a **local fold symmetry**. Recursing to the next order forces the next collision:
   each digit of vanishing costs one more tree coincidence.
4. **The dimension gap makes the law almost forced**: the kernel condition demands `~h = 2^{k−1}`
   bits of agreement, while the addresses of `B` carry only `O(t·k)` bits of freedom. Kernel
   vectors can exist only where the demanded bits are *not independent* — and by the functional
   law (B38) the only dependence generator available is the family structure itself.

What remains for a full proof of the kernel law: compose steps 1–3 into the `(n,t)`-induction of
B38 (the collisions accumulate exactly along the fold tower; each collision re-embeds the
configuration one stratum deeper), and make step 4's independence quantitative (a rank statement
over the one-bit grading — finite linear algebra). This supersedes "depth bookkeeping" as a vague
obligation: the obligation is now steps 1–4 composed.

## 5. Owed

(i) Compose §4 into B38's induction (the single named obstacle of K1's linear part — now with a
skeleton); (ii) write the origin-toolkit table into the paper's preliminaries when drafting;
(iii) machine checks when experiments resume: leading-order collision statistics of kernel
supports at `n = 16, 32` (prediction: every kernel exhibits its collision chain).

## Fences

§1 and §2 are proved (classical; the cubicity computation is three lines of trace orthogonality
— special to 2-powers). §3 is an organizing observation with proved components (B8, B34, C6).
§4 is a proof *skeleton*: steps 1–2 are theorems of the graded ring, step 3 is the reading of
B36, step 4 is a counting heuristic until the rank statement is proved — do not quote K1 as
closed. **The prize is not proved.**
