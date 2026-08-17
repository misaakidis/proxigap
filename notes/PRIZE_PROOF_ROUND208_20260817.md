# THE PRIZE — ROUND 208 (analytic): **Theorem 208-A** (the entry valuations are the dyadic tree metric: `v_𝔮(ζ^a − ζ^b) = 2^{v₂(a−b)}`), **Theorem 208-B** (residue field `𝔽₂` ⟹ the determinant is nonzero iff the **optimal-assignment count is odd**) — the last downstairs gate is a **parity of tropical assignments on the fold tree**; and 205-B retro-explains the measured "35, all antipodal" exactly

**2026-08-17.** Attacking the torsion-evaluation determinants with the 2-adic strategy. They
reduce to pure fold-tree combinatorics.

## 1. Theorem 208-A (proved, classical) — the ultrametric entry law

In `ℤ[ζ]`, `ζ = ζ_{2^k}`, with `𝔮 = (1−ζ)` the unique prime above 2 and `v = v_𝔮`
(`v(2) = h`): for distinct exponents,

> ### `v(ζ^a − ζ^b) = 2^{v₂(a−b)}`

— since `ζ^{a−b}` is a primitive `2^{k−t}`-th root (`2^t ∥ a−b`) and
`v(1 − ζ_{2^m}) = h/φ(2^m)`. **The valuation of a torsion difference is the dyadic tree
proximity, exponentiated** — the ultrametric tree of the fold, again. Hence every determinant
entry has

`v(P_{K_i}(y_j)) = Σ_{b∈K_i} 2^{v₂(a_j − b)}` — a **tree-proximity sum**, pure exponent
combinatorics. ∎

## 2. Theorem 208-B (proved as a criterion) — the `𝔽₂`-residue parity

The residue field `ℤ[ζ]/𝔮` is `𝔽₂`, so **every unit is `≡ 1 (mod 𝔮)`**: each entry is
`(unit)·(1−ζ)^{V_{j,i}}` with leading residue `1`. Expanding the determinant and collecting the
valuation-minimal permutations:

> ### `det[P_{K_i}(y_j)] ≠ 0` whenever the assignment problem `min_π Σ_j V_{j,π(j)}` on the tree-proximity matrix has an **odd number of optimal permutations** — in particular whenever the optimum is unique — for **some** choice of 32 rows out of the 63 available. ∎

(The tropical/lowest-term criterion; signs are irrelevant mod 2. Sufficient, not necessary — a
tie of even multiplicity pushes the analysis one valuation level up, along the same tree.)

## 3. The terminal downstairs object, in final form

> **The parity gate.** For every admissible 33-tuple of pairwise-far `±`-free exponent
> configurations on `ℤ/2^k`, some 32-row choice makes the tree-proximity assignment optimum
> odd-counted.

Nothing arithmetic remains in it beyond `v₂` on exponents: it is a statement about **matchings
on the dyadic tree** — the Sierpiński/ruler combinatorics of R186 — sitting exactly where R136's
proved DFT-minor statement sits (same entries, same 2-power mechanism; there the Vandermonde
factorization made the optimum visibly unique). The abundance of freedom (63 choose 32 rows; the
`≥ 65`-separation of the configurations, which forces their tree profiles apart) is the reason to
expect it; a tie-breaking analysis on the tree is the expected proof; neither is done here.

## 4. Retro-confirmation at `n = 16`

Theorem 205-B's toy instance (`d = 7`, `s/2 = 2`, rigidity threshold `ς₁+ς₂ ≤ 4`) predicts: the
crystal's fiber is pure, count exactly `C(7,3) = 35`, all members antipodal; exotic clusters
capped at `C(6,2) = 15 < 35`. The campaign's measurements — R172/R174's exact "**35, and all 35
antipodally symmetric**" across every involution, R176's exotic list maxima `≤ 6` — are precisely
this, recorded seventeen rounds before the theorem existed. The proved chain now *explains* its
own oldest exact data.

## 5. Status

```
DOWNSTAIRS:  sixteen proved links → [the parity gate: odd assignment count on the fold tree]
             → 183 → sharp list bound with one loop
UPSTAIRS:    nine proved links  → [Reg(ℚ(ζ_256)) ≥ 2^{230}, grade]
```

Both remaining gates are now statements *internal to the fold's own arithmetic*: a matching
parity on the dyadic tree, and a covolume of the cyclotomic units. Owed around them, unchanged:
grade passes, boundary strata, tower base.

## Fences

208-A is classical (ramification in `ℚ(ζ_{2^k})`); 208-B is the standard lowest-term argument in
a local field with residue field `𝔽₂` — both complete. §3's parity gate is **open**; the
even-tie fallback ("one level up") is noted, not developed. §4 cites existing measurements only.
The determinant route assumed rows can be chosen with controlled zero-pattern
(`|K₁ ∩ K_i| ≤ 30` per pair guarantees nonzero entries exist but a full-rank zero-pattern
argument belongs to the parity gate's proof). **No bound moved. The prize is not proved — one
parity on the tree, one regulator.**
