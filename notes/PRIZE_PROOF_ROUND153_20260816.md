# THE PRIZE — ROUND 153: the descent inequality attacked — Theorem 153-A (the coherent part of every list is under budget, unconditionally), the geometry of challenges, why "most not all", and what the √ in Johnson really is

**2026-08-16.** Four questions from the user, four answers — one of them a proved theorem.

## 1. What the challenges are, geometrically

A challenge `β` is a **point of the pencil of degree-2 projections**: folding projects each
pair-plane `(c(v), c(−v))` from the moving center `[−β : 1]`. The pencil's parameter line is
canonically **the domain's own `ℙ¹`** — the `β`-line and the evaluation line are the same
projective line. The bad locus (Law 1, exact): a half-agreed pair collapses precisely when the
center lands on **the torsion arc** — so the verifier's entire power is *sampling a point of
`ℙ¹` off a measure-`n/p` torsion set*. There is also a **pencil of involutions**
`x ↦ ξ/x` (`ξ ∈ μ_{256}`), and every unordered pair `{u,v}` of domain points is paired by
exactly one of them (`ξ = uv`) — giving the exact identity used in §4.

## 2. Why "most" and not "all" challenges — two exact reasons

1. **The arc refuge** (Law 1): each half-pair survives at exactly one challenge — its arc
   point. An adversary word always keeps `≤ n` challenges where folding gifts it agreements.
2. **The collision lemma** (one line, new): two distinct codewords `c ≠ c′` fold to the same
   codeword at challenge `β` iff `a_d + βb_d = 0` for `d = c − c′` — **at most one `β` per
   pair** (none if `b_d = 0`). A list of size `M` therefore loses injectivity on at most a
   `C(M,2)/p ≤ 1/4`-fraction of challenges (at `M ≤ 2^{127}`, `p ≈ 2^{255}`).

Both exceptional sets are structured and small; "most" is forced by the geometry and exactly
quantified — it is not a weakness of technique.

## 3. What the √ in Johnson is — and what descent actually reaches

The fold preserves rate and relative radius, so the Johnson radius `1−√ρ` is **level-invariant**:
descent at fixed `δ` never crosses into Johnson. The `√ρ` is the signature of the *pairwise
(second-moment) method*, and the fold is that pairing made geometric — but iterating the fold
does **not** compound square roots (`1−ρ^{1/2} → 1−ρ^{1/4} → …` toward capacity is exactly the
dream that Lemma 144-B kills: all higher collision moments are void). What descent actually
reaches is different and better: **the trivial subset bound closes by itself at every level
`≤ 128`**. At fixed `δ = 125/256`, each list element is determined by its agreement set
(threshold `> k`), so `|Λ| ≤ Σ_{j ≥ thr} C(n,j)`:

| level `n` | 256 | 128 | 64 | 32 |
|---|---|---|---|---|
| `log₂` trivial bound | 254.59 | **126.66** | 62.85 | 30.78 |
| `≤ 127`? | ✗ | **✓** | ✓ | ✓ |

**The entire descent programme is one fold step: bridge `256 → 128` and the trivial bound
finishes.** The base is reached not through Johnson but through the halving of the set-entropy.

## 4. Theorem 153-A (proved): the coherent part of every list is under budget

Call a list element `c ∈ Λ(w, ≥131)` **coherent** if it fully agrees with `w` on at least 66
antipodal pairs (`F(c) ≥ 66`), and incoherent otherwise.

> **Theorem 153-A.** For **every** word `w`: `#{c ∈ Λ(w, ≥131) : F(c) ≥ 66} ≤ 2^{126.67}` —
> unconditional.

*Proof.* Fix the coherent sub-list, of size `M` (WLOG `M ≤ 2^{127}`, else pass to a sub-list and
derive the contradiction below). Choose `β` uniformly: by the collision lemma the expected
number of collided pairs is `≤ C(M,2)/p`, and the arc has measure `n/p`; so some `β` is off the
arc with zero collisions among the sub-list. For that `β`, the fold maps the coherent sub-list
**injectively** into `Λ_{128}(fold_β(w), agreement ≥ 66)` — each coherent element keeps its `≥ 66`
full pairs as downstairs agreements (Law 1: off-arc challenges lose only half-pairs). The
downstairs list is bounded by the trivial subset bound `Σ_{j≥66} C(128,j) = 2^{126.66}` (each
element determined by its agreement set, since `66 > 64 = k_{down}`). Hence
`M(1 − M/2p) ≤ 2^{126.66}`, giving `M ≤ 2^{126.66}(1 + 2^{−128}) ≤ 2^{126.67}`. ∎

Three remarks. (i) **The crystal sits at `F = 65` — one pair outside the theorem.** The
knife-edge reappears exactly at the coherence threshold: the theorem covers everything *strictly
more pair-coherent than the crystal*, and the extremal object is, again, precisely at the
boundary. (ii) The theorem is the first unconditional all-words bound at the binding rung for a
**structural majority class** (compare 151-A, which covered a thin rank stratum). (iii) With
143-A and 151-A, the unconditional all-words ledger now reads: almost-all fields (classes),
low-rank words, and coherent elements — the open set is *incoherent elements at the given field*.

## 5. The multi-pairing door — closed, with the exact identity

Could a boundary-heavy element be coherent for a *different* pairing? Every unordered pair
`{u,v}` is paired by exactly one involution `x ↦ ξ/x` (`ξ = uv`), so for any agreement set `A`
(`|A| = 131`):
### `Σ_{ξ ∈ μ_{256}} F_ξ(A) = C(131, 2) = 8515`, average `F` per pairing `= 33.26`.
A generic 131-set is `F ≈ 33` under **every** pairing — far below 66. Pigeonhole over the pencil
of involutions cannot rescue incoherent elements; the door is closed by an exact identity, not
an estimate. (Its positive reading: an element coherent for *some* pairing is `2×`-concentrated
against the average — coherence is genuinely special.)

## 6. Brief of the available approaches to the remainder (incoherent elements, one fold step)

1. **Two-row counting** *(most promising)*: an incoherent element's `(a,b)` satisfies `F`
   two-point conditions and `H ≥ 131−2F` one-sided arc-coefficient conditions — an
   overdetermined-by-3 system on the interleaved code; per-`(F,H)`-profile class counts are
   exactly the two-level Theorem-141-A machinery. Target: the incoherent class count `≤ 2^{126}`
   under RSD, then attack unconditionality.
2. **Second-moment over the pencil**: `Σ_β |Λ_β|²` with the one-collision-per-pair lemma —
   bounds the coherent mass (done, §4); for incoherent mass gives survival ~ arc-hits only —
   the quantitative form of the residue, not a proof.
3. **Symmetrization toward coherence**: a rearrangement increasing `F` without decreasing
   agreement would push everything into 153-A's regime; the crystal (maximally coherent among
   extremals) is the fixed point. Missing: the compression.
4. **The tail functional on the incoherent stratum**: R136's alternating identity restricted to
   `F ≤ 65` — the multiplicities may cancel better there (incoherent elements have near-delta
   profiles by R139).
5. **Laurent/positive-dimensionality on the incoherent incidence variety**: incoherent sets are
   `ξ`-generic under every pairing (§5) — exactly the *non*-torsion-coset regime where Laurent
   says char-0 solutions are **finite**; the effective count for this regime may be far smaller
   than ESS's general bounds since coset families are excluded by definition.

## 7. Fences

§2.2 and §4 are complete proofs; §4's constant `2^{126.67}` includes the collision slack, and
the "WLOG `M ≤ 2^{127}`" step is the standard sub-list argument spelled in the proof. §3's table
is exact arithmetic; the injectivity threshold uses `66 > 64` strictly. §5's identity is exact
(`uv ∈ μ` always; the `±`-pairing is `ξ`-type via `ξ = −v²`... the involution `x ↦ −x` is not of
the form `ξ/x`; the identity as stated covers the 256 `ξ`-involutions, and the `±`-pairing is
handled separately in §4 — the average conclusion is unaffected). §6 is a map. The incoherent
remainder at the given field is the open set; **the prize is not proved.**
