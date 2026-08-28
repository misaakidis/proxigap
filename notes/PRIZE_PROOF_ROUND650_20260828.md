# THE PRIZE — ROUND 650 (2026-08-28): THE FLAT CORNER — the Boolean/ANF degeneration; RIGIDITY FAILS on the hypercube (exact zeros at size 2j); the pure mod-5 face completes the frontier table; the prize is a one-point (local) phenomenon

**Scripts:** `experiments/r650_flatcorner.py` (exhaustive at κ = 4). The j = 5 face
completes `experiments/r649_frontier.rs`'s run. The Boolean-ring exploration requested this
session; the rigidity-phase-boundary experiment (intermediate groups of order 16) runs in
the background and will be banked when complete.

---

## 1. THE TWO CORNERS

Same order `2^κ`, opposite shapes: the cyclic group (our tower — LOCAL group algebra
`𝔽₂[w]/w^{2^κ}`, one-point spectrum, carries) vs the elementary abelian group (the
Boolean/ANF world — `𝔽₂[y_i]/(y_i²)` with XOR-convolution, and over ℚ a SPLIT algebra:
Stone duality, `2^κ` points = characters = ultrafilters). The two share the monomial basis
and differ exactly by **carries** (`w^aw^b = w^{a+b}` with carries vs `y^Ay^B = [A∩B=∅]`).
In the flat corner every element squares to 1, so `σ_j = id` for EVERY record: **the
entire ×j arithmetic of the campaign lives in the carries**. Girard collapses to
`e₃ = f·(1+|S|+e₂)`; the kill operator to `Φ(P) = (1+e₂)P + ε(P)f`.

## 2. RIGIDITY FAILS FLAT [exhaustive, κ = 4]

> ### On `(ℤ/2)⁴` there exist pair-free sign-configurations with **`e₃(U) = 0` exactly, over ℤ**, at the minimal size `2j = 6` — e.g. `S = {1,2,4,6,8,9}` (the basis `{1,2,4,8}` plus two XOR-points), one minus sign. Census: 2,696 collisions (vs the cyclic order-16 group's 40), 1,288 mod-4 kill failures, exact zeros in abundance (152 verified among the first 200 failures; every failure sampled had one).

Mechanism: over ℚ the flat algebra splits by Walsh characters; the per-character kill
value is a **Krawtchouk polynomial** evaluation, and configurations Walsh-supported on
Krawtchouk zeros (balanced spectra kill ALL odd `e_j` at once: `(1+t)^m(1−t)^m` is even)
realize exact zeros — **Lloyd's-theorem territory: the flat analogs of our sporadic
families are perfect-code-like objects, and there they genuinely kill the record.**

**The structural conclusion:** the prize is TRUE (where proved) *because* the group is
totally deep. Cyclic order 16 is rigid (B166, theorem); elementary abelian order 16 is
NOT. The carries are not bookkeeping — they are the content. Safety is a **one-point
phenomenon**: the local ring has a single maximal ideal and the digit filtration replaces
the many weak Stone points by one deep look; the flat corner has `2^κ` shallow points and
each is too weak (Krawtchouk zeros exist).

## 3. THE ANF DICTIONARY (the bottom layer named)

The Zhegalkin/algebraic-normal-form circle is the campaign's bottom layer, keyword by
keyword: ANF transform = Möbius/zeta on the subset lattice = our Lucas digit map
(`digit_k = #{s ⊇ k} mod 2`); Pascal mod 2 / Sierpiński = B334's radial layer and dyadic
skeleton; elementary CA rule 102 (`s_i ⊕ s_{i+1}`) = multiplication by `w`; shift
registers/LFSR = B149's Berlekamp–Massey descent; Stone duality / ultrafilters / maximal
ideals = the flat corner's split spectrum (and their DISAPPEARANCE — no idempotents, one
maximal ideal — is the deep corner); Dedekind ideal theory = the `𝔮`-side. The Zhegalkin
monomial basis is the shared basis of the two corners; the carry structure is what the ANF
world forgets.

## 4. THE FRONTIER TABLE COMPLETED (R649 amendment)

The background run finished: **the pure mod-5 face kills the entire j = 5 census** (all
members with `|S| ≤ 20`; larger skipped). Updated vertices: `K₃ ∋ (1;0), (0;1)`;
`K₅ ∋ (1;0), (0; a₅=1)`; `K₇ ∋ (2;0)`; `K₉ ∋ (3;0), (1;1)`. Every probed record dies at a
single odd prime (its own, or 3): the odd-prime faces are not auxiliary — at h = 32 they
are individually sufficient.

## 5. THE (G, τ) REFINEMENT — correction and sharpening [owned, same day]

The background phase-boundary sweep returned "exact zeros" even for the row labelled
`ℤ/16` — apparently contradicting B166. It does not: **the formal-sign model is
`ℤ[G × ℤ/2]` with a SPLIT antipode `τ`**, not the prize's ring. In the prize,
`−x^s = x^{s+h/2}`; the sweep's `ℤ/16` example uses `−x²` and `+x^{10}`, which are the
SAME point of `μ₃₂` — an aliased configuration, illegal under pair-freeness. Measured
honestly, the sweep says: for `(H × ℤ/2, τ = split)` with `H` any of
`ℤ/16, ℤ/8×2, ℤ/4×4, ℤ/4×2², 2⁴` — **all five fail** (8/40/24/112/448 exact zeros).

> ### **Rigidity is a property of the pair (group, antipode).** A split `τ` factors the ring as `ℤ[H] × ℤ[H]` and rigidity dies for every `H` measured; the prize lives at `(ℤ/2^{κ+1}, τ = 2^κ)` — the maximally DEEP antipode, where the faithful component `ℤ[ζ_{2h}]` exists. The flat corner has only split antipodes (every involution looks alike), which is the structural reason §2's counterexamples exist there.

The right phase experiment (next): order-32 pairs `(G', τ)` with `τ` deep but `G'` not
cyclic — `ℤ/8×ℤ/4` with `τ = (4,0)` or `(0,2)` or `(4,2)`, `ℤ/16×ℤ/2` with `τ = (8,0)`,
etc. — locating rigidity on the (partition, antipode-depth) lattice.

## 6. Open, in order

1. **The rigidity phase boundary** (running): on the partition lattice of abelian
   2-groups of order 16 — `ℤ/16 → ℤ/8×ℤ/2 → ℤ/4×ℤ/4 → ℤ/4×(ℤ/2)² → (ℤ/2)⁴` — where do
   exact zeros first appear? The answer measures how much depth rigidity needs.
2. The Krawtchouk/Lloyd formalization of the flat counterexamples (which perfect-code
   structures they are; their sizes vs the Krawtchouk zero lattice).
3. The deep-corner rework of Delsarte's LP method (native in the flat corner) — the
   convex-geometry program of R649 §4.4 now has its classical home.
4. The mixed faces of `K₅, K₇` and the pure-3 axis of `K₉`.
