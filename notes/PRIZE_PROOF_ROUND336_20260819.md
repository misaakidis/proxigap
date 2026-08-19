# THE PRIZE — ROUND 336 (analytic, framing-synthesis): **two primes, one object each** — **`𝔮 = (1−ζ)` is the tree** (binary merge of cells, the rate, the strong antichain, unique decoding); **`𝔭 ∣ p` is the crystal** (the Euclidean packing of those pairs, the occupation `C(n/2, s/2)`, first shell the torsion orbit); **accidents are defects of the crystal**, not hash collisions and not a third substance; the graph lives at the horizon; Johnson is torsion-invisible and is not a node of the tree

> **CORRECTED IN ROUND 337 (2026-08-19).** §2's "one ramified prime and one split prime above
> the deployed `p`" is misstated: `𝔮` lies above `2`, and `p` splits into **128** conjugate
> primes. The corrected form is sharper: the two relevant fibers of `\mathrm{Spec}` are over
> `2` (the tree) and over `p` (the crystal's Galois orbit), and R337 §1 shows these fibers are
> exactly the even and odd address rows.

**2026-08-19.** Analytic; no computation run. Instruction: synthesize the framing of R334–R335
with the corrections that rate is the merge, that the crystal *is* the (split) prime, and that
accidents are kissing of that crystal. Tags: **[cited]**; **[fresh]** = this assembly.

Parents: `GRAPH_PRIZE.md`, `notes/PRIZE_PROOF_ROUND334_20260819.md` (address/fiber),
`notes/PRIZE_PROOF_ROUND335_20260819.md` (packing, 335-F/G), R117, R281, R287, R289.

---

## 1. Dictionary

| word | what it is |
|---|---|
| **cell** | a node of the dyadic tree: a coset of `μ_{n/2^j}` in `μ_{256}`. Depth 0 is the domain; leaves are points. At each depth the cells **partition** `μ_n`, hence are a [strong antichain](https://en.wikipedia.org/wiki/Strong_antichain) (pairwise disjoint, inclusion order). |
| **fiber** | the preimage of an address. A word at rung `a` writes `(λ_1,…,λ_a)`; the map is `S ↦ (e_1(S),…,e_a(S))`; the fiber over `λ` is the agreement sets with that address. Generic size `C(n,s)/p^a`. R125 is one fiber (`∏T = 1`). Upstairs, fibers are cosets of `𝔭`. |
| **char 0** | `ℚ(ζ_{256})`. Vanishing sums classified: only antipodal pairs (281-A). Perfect crystal, no extras. |
| **char `p`** | `𝔽_p`. The same sum can vanish because `p ∣ N(D)` for a nonzero `D` (281-C). Defects of the crystal. |

Two other uses of “character” are not this pair: multiplicative characters of `Sym^m 𝔾_m` (278-C), and additive `e_p` in R282’s counting formula.

---

## 2. The two primes

The cyclotomic ring has one ramified prime and one split prime above the deployed `p`. They are
not two names for one thing.

> ### **`𝔮 = (1−ζ)` is the tree.** Residue field `𝔽_2`. Fold: `ζ ≡ 1 \pmod 𝔮`, `(1+σ)^{2^j} = 1+σ^{2^j}`. Each fold merges **two** children into one parent. That 2-to-1 *is* the rate: `ρ = 1/2` at every depth because the tree is binary, not because Sperner likes the middle layer. The pairing `{x, −x}` is the two children of a fold; FRI’s 2-power domain forces `−1 ∈ μ_n` (R117). Unique decoding of disjoint cells is MDS on this merge (335-F). Ultrametric equal-radius balls are disjoint or equal: the strong antichain has **no residual kissing**. 136-B / Maschke: the partition survives every odd `p`.

> ### **`𝔭 ∣ p` is the crystal.** Split, residue field `𝔽_p`, covolume `p`. Upstairs it *is* a crystal: a lattice in `ℝ^{128}`, first shell a torsion orbit of size `2h = 256`, deeper shells the theta coefficients. Downstairs the same object is the `H`-coset packing of those pairs (`CodeCrystal`: atoms = cosets of `⟨−1⟩`). Occupation `C(n/2, s/2)` is the number of lattice points read as subsets of `μ_n`. The first shells matching is the identification: `N_1(\tilde𝔭) = N_1(ℤ^h) = 2h` (R287) — the free torsion orbit *is* the pairing. Clean `𝔭`: that count is the crystal and nothing else. Dirty `𝔭`: extra lattice points, extra sets in some fiber.

R117’s control still sits here: drop the involution (odd `n`) and the crystal vanishes even when
`p ≡ 1 \pmod n` — no `𝔮`-pairs, nothing for `𝔭` to be a crystal *of*. Random `A ∪ (−A)` has the
pairs and **overshoots** the crystal; `μ_n` sits exactly on it. The merge supplies the motif;
`𝔭` *is* the packing of that motif.

**Earlier swap, retracted.** Rate does not come from Sperner at `ρ = 1/2`. The crystal is not a
combinatorial family that the prime later occupies. Merge/`𝔮` supplies pairs and rate; `𝔭` is
the crystal of those pairs.

---

## 3. Three packings, one of which kisses

Accidents are kissing numbers and sphere packing, always. Not hash collisions.

| packing | geometry | residual kissing |
|---|---|---|
| **horizon, rung 0** (G1) | MDS unique-decoding balls; max = mean is an identity (H1). G1 is edgeless. The graph configuration lives here and is transferred off by contact order (R289). | none at radius `t` (335-F) |
| **`𝔮`-tree** | nested strong antichains of dyadic cells. | **zero** (ultrametric: equal-radius balls disjoint or equal) |
| **`𝔭`-crystal** | `ι(𝔭) ⊂ ℝ^{128}`. First shell cancelled against `ℤ^h`. | deeper shells: ternary points of `𝔮𝔭`, mass at `w = 64` |

A char-`p` accident is an extra point of the crystal, an extra contact in the third packing. It
is not a second path in the tree and not an extra edge of G1 at the horizon.

---

## 4. Same capacity at every depth — and collisions only deeper

Because every fold merges two cells, every cell is a miniature of the same rate-`1/2` code
(folded RS is RS). Relative radii are identical:

| | formula | on `μ_{256}` | on a cell of size `n_j` |
|---|---|---|---|
| unique decoding | `(1−ρ)/2` | 64 errors | `n_j/4` |
| Johnson | `1−√ρ` | ~75 | `n_j(1−√ρ)` |
| capacity | `1−ρ` | 128 | `n_j/2` |

That is tautological in the merge, not a new packing theorem. What is **not** the same is bits
versus the global allowance `2^{127}`: availability halves the exponent each fold, so only
depths 0 and 1 can reach the allowance; depth 1 is `2^{124.15}`, one loop short.

**Unique decoding never collides**, at any depth: disjoint cells, `2t_j ≤ d_j − 1` (335-F). The
prime is not in that proof. The first *designed* overlap is the crystal, always one involution
past that cell’s own unique decoding — the occupation of `𝔭`. Extra collisions cannot be born at
unique-decoding scale (MDS, and AM–GM `w ≥ p^{2/h} ≈ 16` globally). Surviving mass sits at
weight 64, the middle shell of the crystal, which is list-decoding / rungs 1–2.

Fold recurrence (335-G): `R_h = R_{h/2}^2 + \mathrm{Cross}_h`. The square is the tree (`𝔮`,
pullback of both children). Cross is a parent-only kiss: a defect of `𝔭` that is not a relation
of either child. Open 287-B is the weighted cross term `Ξ_{128}(1/2)`.

---

## 5. Johnson

Agreement `s = \sqrt{nk} ≈ 181`, rung `a = 53`, ~75 errors. Three names for one edge: the
pair-collision quadratic changes sign; Hoffman on G1 loses its sign; Delsarte becomes
infeasible. Toward unique decoding (`a ≥ 53`): packing bounds work, the word is invisible.
Toward capacity (`a = 2`): those pair collisions do not control lists; colours (the address)
are required. The prize is fifty rungs into that side.

**The tree never sees Johnson.** Dyadic rungs are `a = d+1` for `d ∣ n`: `2, 3, 5, 9, 17, 33,
65`. Johnson is 53, between 33 and 65 — not a cell, not a fold. Each cell has a Johnson at the
same *relative* radius `1−√ρ` (the merge factor), a self-similar copy of that edge, not the
global graph-theoretic wall. Spectral threshold and torsion ladder are incommensurable
(GRAPH_PRIZE §4).

---

## 6. The seam, in this language

R334’s open cell: whether the named prime overloads some address-fiber. In the present
dictionary that is exactly: whether the crystal `𝔭` has extra points.

```
𝔮-tree          strong antichain; unique decoding; rate 1/2; PROVED packing (335-F)
𝔭-crystal       occupation C(n/2, s/2) when clean; first shell cancelled (R287)
defects of 𝔭    rank ≥ 2 empty (335-C); w = 16 priced ≤ 2^{-7} (335-A);
                remaining = even-weight ternary in 𝔮𝔭 at w ≈ 64
OPEN            287-B = Ξ_128(1/2) ≤ 0.910  (mixing of the glue / theta bound /
                emptiness of Cross — R335 §6)
```

T1/T2 are off this object (product-fiber word; quotient pencil). T3–T5 still need the
crystal to have no extra points (structured half) and Lemma M (all-words half).

---

## 7. Status

```
𝔮            the tree: binary merge = rate; strong antichain; unique decoding
𝔭            the crystal: Euclidean packing of the 𝔮-pairs; occupation = C(n/2,s/2)
accident     extra point of 𝔭 (kissing, deeper shells); not a hash, not a G1 edge
horizon      G1 lives at rung 0; transferred by contact order
Johnson      a = 53; torsion-invisible; not a node of the tree
PROVED       335-F (UD packing of cells); 335-C (rank ≥ 2 empty); 335-A (w=16)
OPEN         Cross / 287-B; T3 (Lemma M); T4; T5; PrizeFieldInhabited
```

## Fences

The identification “`𝔭` is the crystal” is the matching of first shells (R287) plus
`CodeCrystal`’s downstairs reading (cosets of `⟨−1⟩`); it is not a set-theoretic equality of
`𝔭 ⊂ ℤ^{128}` with a family of subsets of `μ_n`. “Rate is the merge” is the design lock
`k = n/2` with a binary fold, not a theorem that every fold factor determines dimension.
335-F/G and 335-A/C are cited, not re-proved. No computation was run.

**The prize is not proved.** The framing is that there were never three things — tree, crystal,
prime. There are two primes: the tree and the crystal. The open bound is a defect of the second.
