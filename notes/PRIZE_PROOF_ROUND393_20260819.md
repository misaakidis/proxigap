# THE PRIZE — ROUND 393 (analytic; the CA technique applied to the dust words): **the word-level CA lemma holds and lands the base on a conventional object — T3-dust is the low-weight coset count of the code: list elements are the dust representatives of one coset, pairwise differing by codewords, so their mutual distance `≥ 129` *exceeds the ball radius* `126`: a `d > r` packing in which every element owns a disjoint unique-decoding ball; no two share `128` common zeros (the word form of 331-A1: each `128`-window determines at most one coset-dust element); one fold converts the word problem into a line problem one level down, so **the tower alternates the two CA lemmas — 331-A1 at line levels, its word form at word levels, one per level**; and the classical bounds provably do not bite (Plotkin computed: mean-distance cap `≈ 190L^2` against a demand of `64.5L^2`), so what remains is, at last, a *named conventional quantity*: the maximum low-weight coset multiplicity of Reed–Solomon at radius `n - s`** — **(393-A, the coset formulation, proved)** `e = v - c` maps `Λ(𝒞, 126/256, v)` bijectively onto `(v + 𝒞) ∩ B(0, 126)`: the dust-list is the set of weight-`≤126` representatives of one coset; differences of distinct elements are nonzero codewords, so **pairwise distance `≥ 129 > 126` — minimum distance exceeds the ball radius**, every element sits in its own disjoint radius-`64` unique-decoding ball (the ultrametric-nesting picture, realized in Hamming space at the word level), and the zero sets are `≥130`-sets with pairwise intersections `≤ 127`; **(393-B, the word-level one-per-set, proved)** two distinct coset-dust elements sharing `128` common zeros would differ by a codeword of weight `≤ 128 < 129`: impossible — so `e \mapsto` (any `128`-subset of its zero set) is **injective**: each `128`-window determines at most one element, the exact word form of the one-witness-one-challenge mechanism; **(393-C, the alternating tower, proved)** one merge converts the word problem into a line problem: full agreement-pairs are the rank-`0`/CA stratum of the level-down difference line `(v_e - c_e,\ v_o - c_o)`, singles are its rank-`1` certificates with the square-root rationality constraint (roots of the fold norm form, nonzero by parity, 390-D) — so descending the tower **alternates word-CA (393-B) and line-CA (331-A1/392-A), one lemma per level**: the recursion never needs a third technique; **(393-D, the honest floor)** the classical packing bounds do not close it: Plotkin's average-distance cap is `≈ 190 L^2` against a demanded `64.5 L^2` (large alphabet: no bite), Johnson is below the radius, and the surviving object is the **maximum low-weight coset multiplicity** `\;\max_{\text{cosets}} \#\bigl((w + 𝒞) ∩ B(0, n-s)\bigr)\;` — the code's coset weight distribution at radius `n-s`: conventional, literature-searchable, and the final name of the combinatorial residue

**2026-08-19.** Analytic; no computation beyond the Plotkin arithmetic. Applies the CA
technique at the word level, per instruction. Sources: 331-A1, 390–392, the paper's E-chain,
distance facts of MDS codes.

---

## 1. 393-A — the coset formulation [proved]

For dust `v` (weight `≤ 126`, `v ∉ 𝒞`), the map `c \mapsto e = v - c` is a bijection

> `\;Λ(𝒞,\,126/256,\,v)\ \longleftrightarrow\ (v + 𝒞)\,∩\,B(0,126),`

zero codeword `↦ v` itself. Distinct elements differ by nonzero codewords:
`d(e, e') ≥ d_{\min} = 129 > 126`. Consequences, all immediate:

* **`d > r` packing**: the family lives in the ball of radius `126` with mutual distances
  exceeding the radius — around each element, the radius-`64` balls are pairwise disjoint:
  each list element is *uniquely decodable from itself*; the overlap that the answer radius
  permits globally is forbidden *within* the family;
* **zero-set geometry**: each `|Z_e| ≥ 130`, and `|Z_e ∩ Z_{e'}| ≤ 127` (their difference, a
  codeword, has at most `127` zeros);
* the count is coset-intrinsic: any representative gives the same family — T3-dust is a
  statement about **cosets**, not words.

## 2. 393-B — the word form of one-witness-one-challenge [proved]

> **Lemma.** Distinct `e ≠ e' ∈ (v+𝒞) ∩ B(0,126)` share at most `127` common zeros; in
> particular the assignment `e \mapsto P_e` (any `128`-subset of `Z_e`) is injective, and
> **every `128`-window determines at most one coset-dust element** (equivalently: the
> interpolant of `v` on the window determines the candidate, unique if it qualifies).
>
> *Proof.* `e - e' ∈ 𝒞∖\{0\}` vanishes on `Z_e ∩ Z_{e'}`; a nonzero codeword has at most
> `127` zeros. ∎

This is 331-A1's mechanism verbatim at the word level: subtraction plus the distance floor,
with windows in place of witnesses and coset elements in place of challenges. The pigeonhole
it feeds (`≤ \binom{256}{128}` windows) is vacuous alone — exactly as it was for lines before
the structure entered — but it is the lemma every level of the recursion consumes.

## 3. 393-C — the alternating tower [proved]

Fold once: `c = (c_e, c_o)`, `v = (v_e, v_o)`, difference line `(D_e, D_o)` on `μ_{128}`.
The agreement set of `(v, c)` decomposes:

| upstairs | downstairs |
|---|---|
| full agreement pair `\{x, -x\}` | joint zero of `(D_e, D_o)` — the **rank-`0`/CA stratum** of the difference line |
| singleton agreement at `x` | a **rank-`1` certificate** of the line at challenge `x`, constrained by `x^2 = y` — a root of the fold norm form `D_e^2 - yD_o^2` (nonzero by parity off the support, 390-D) |

So the word problem at level `k` *is* a line problem at level `k-1`, whose own analysis (392-A)
reduces to word problems at level `k-1` — the descent **alternates the two CA lemmas, one per
level**, and no further technique is required anywhere in the tower. The corpus's fold
recursion (`R_h = R_{h/2}^2 + \mathrm{Cross}_h`) is this alternation's census shadow.

## 4. 393-D — the honest floor, and the residue's final name

Classical bounds, checked: **Plotkin** — the per-coordinate zero-frequency (`≥ 130/256`) caps
the average pairwise distance at `≈ 190` per pair-coordinate-budget `L^2`, while the demand is
only `64.5 L^2`: no contradiction at any `L` (large alphabets kill Plotkin here). **Johnson**
sits below the radius. **Singleton/anticode** counting reproduces the vacuous pigeonhole. So
no off-the-shelf bound closes the base, and what remains carries, at last, a conventional
name:

> ### the **maximum low-weight coset multiplicity** of `RS[𝔽_p, μ_{256}, 128]` at radius `n - s = 126`: `\;\max_{w}\ \#\bigl((w + 𝒞) ∩ B(0, 126)\bigr) \;\le\; 2^{121}\text{-ish}\;` closes T3-dust, hence (with 390–392) the universal half's combinatorial arm.

Everything the campaign owns now surrounds this one quantity: the boundary tower grades it,
the surgeries compress it, the gravity pairing halves it and pins its symmetric core, the
scheduled stratum is the ladder, the dirt is one integer, and the recursion that computes it
alternates two two-line lemmas down a tree whose every level is already exact. The outward
step is now also conventional: the coset weight distribution of Reed–Solomon codes at low
weight is an object the literature can be searched for by name.

## Fences

393-A/B/C are proved as stated (MDS distance, subtraction, the fold split); 393-D's classical
checks are computations displayed for honesty, and "no off-the-shelf bound" is a statement
about the standard packing inequalities, not a nonexistence theorem. The `2^{121}`-ish target
composes with 390-B's `42`-per-codeword and 392's injections; the exact constant belongs to
the write-up. Nothing here bounds the coset multiplicity itself. No experiments run.

**The prize is not proved.** But the base has reached bottom and has a classical name: one
coset of one Reed–Solomon code, one ball of radius three less than the distance, and the
question of how many low-weight vectors a single coset can hold — with every element of the
answer's family provably alone in its own unique-decoding ball.
