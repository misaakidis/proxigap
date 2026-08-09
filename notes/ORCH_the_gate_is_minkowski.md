# THE GATE IS MINKOWSKI: the Parseval Gate is EXACTLY `λ₁ ≥ det^{1/n}`, the Hadamard floor — it
# carries zero information beyond the determinant, so no geometry-of-numbers argument can bound
# `X_max` at all. The packing programme is retired, with a reason. And the prize sits at a **3.6%**
# geometric margin: the ternary cube's corner pokes exactly `3.6%` past the Gaussian-heuristic sphere.

*My own round on the scanner's Tointon / Frankl–Rödl / Lam–Leung report. It found the correct lever
(Tointon's successive-minima bound, which is exactly the tool I asked for and does apply to a cube);
I worked it out, and it returns the trivial bound. Chasing *why* produced the deflation below, which
is worth more than the bound would have been. Numbers marked **[verify]** are hand-derived.*

---

## 1. The lever, applied — and it returns nothing

**Tointon (arXiv:2303.07384, Discrete Analysis 2024):** for successive minima `λ₁ ≤ … ≤ λ_d` of an
origin-symmetric convex body `K` relative to `Λ`, with `k = max{j : λ_j ≤ 1}`,

  `#(K ∩ Λ) ≤ 2^k (1 + λ_k/2)^k / (λ₁⋯λ_k)`.

The scanner was right that this is the shape I wanted — it uses *all* the minima up to the body's
scale, and `K` may be a cube. Instantiate: `K = [−1,1]^{128}`, `Λ = L_𝔭`. Relative minima are
`ℓ^∞`-minima, and lattice vectors are integral, so **every `λ_i ≥ 1`**; hence every `λ_i ≤ 1` is
`= 1`, and

  `#(K ∩ L_𝔭) ≤ 2^k (3/2)^k / 1 = 3^k`, `k =` #{independent ternary vectors in `L_𝔭`}.

**That is the trivial bound** — `k` independent ternary vectors span a rank-`k` space whose cube
section has `3^k` points, by inspection. Tointon's content lives in the regime `λ_k → 0`; our
integrality pins every minimum at or above `1`, so there is no room for it to say anything.

Nor does Minkowski bound `k`. Minkowski's second gives `λ₁⋯λ_{128} ≤ 2^{255.5}` with every
`λ_i ≥ 1` — satisfied by `k = 128`. **No contradiction, no bound.** **[verify]**

## 2. WHY: the gate is the Hadamard floor and nothing more

The Parseval Gate says every nonzero `d ∈ L_𝔭` has `Σd_i² ≥ p^{1/64}`, i.e.

  `‖d‖ ≥ p^{1/128} = det(L_𝔭)^{1/n}`.

But that *is* AM–GM applied to `|N(σ_d)| = Π_u |σ_u(d)| ≥ p` — and `det^{1/n}` is precisely the
Minkowski/Hadamard scale of the lattice. Numerically at the prize: `p^{1/128} = 3.9892`, and the gate
reads `‖d‖ ≥ 3.9892`. **The same number, arrived at twice.**

> **THE DEFLATION. The Parseval Gate is the statement `λ₁(L_𝔭) ≥ det^{1/n}`. It is exactly
> Minkowski-scale: it says the lattice has no *unusually* short vector, and it says nothing else. A
> geometry-of-numbers argument takes `det` and `λ₁` as its only inputs — and our `λ₁` bound is a
> function of `det`. There is no independent information for such an argument to consume, so
> **no packing bound can beat the determinant**, and the trivial answer above is the honest one.**

Last round I predicted the packing route would not close the tail. It is better to know why. The
programme is retired, not merely unpromising, and `X_max ≤ 2^{134.9}` should be read as an artifact
of a method that had nothing to work with rather than as a first step toward anything.

**Two further reasons the geometry was always going to fail, both worth banking:**

- **The cube is a degenerate body for lattice-point counting.** `[−1,1]^{128}` has volume `2^{128}`
  but contains `3^{128}` integer points — a **`74.9`-bit boundary excess**. Every tool that prices
  lattice points by volume is wrong by `2^{74.9}` before it starts. **[verify]**
- **The gate is `2.74×` weaker than the truth.** A random lattice has
  `λ₁ ≈ √(n/2πe)·det^{1/n} = 2.7379 · det^{1/n}`. Our unconditional floor is `1 ·det^{1/n}`. That
  factor — `1.45` bits per dimension — is the same "equidistribution" gap that §4 of the symmetry
  dividend priced at `18.4` bits, seen from the geometric side.

## 3. THE 3.6% MARGIN: where the prize's difficulty actually lives

Put the two scales side by side at the prize:

| quantity | value |
|---|---|
| Hadamard floor `det^{1/n}` = the Parseval Gate | `3.9892` |
| Gaussian-heuristic first minimum `√(n/2πe)·det^{1/n}` | **`10.9207`** |
| ternary cube's corner `√128` | **`11.3137`** |

> **The cube's farthest corner sits `3.60%` outside the heuristic first-minimum sphere.** **[verify]**

That single number is, I think, the cleanest statement of why this problem is delicate. Almost the
entire ternary cube lies *inside* the sphere where a random lattice of this determinant has no points
at all — a relation of typical weight (`Σd² ≈ 28`, so `‖d‖ ≈ 5.3`) is less than half the heuristic
minimum, which is exactly why relations are rare (`2^{−52.6}`) rather than merely uncommon. Only the
extreme corner — ternary vectors of weight `≥ 120` — is in the region where the heuristic permits
lattice points at all.

And it says where the answer comes from: **not from the geometry, which is critical to within `3.6%`
and therefore decides nothing, but from the arithmetic of which residues `σ_d` actually hits.** The
At-Most-One-Prime Lemma is an arithmetic (height) argument, and it is the one that produced a real
unconditional statement. The map is now clean:

| layer | tool | what it buys |
|---|---|---|
| geometry of numbers | Minkowski, Tointon, packing | **nothing** — gate ≡ determinant |
| heights / norms | At-Most-One-Prime + symmetry | the **bulk**: `1 − 2^{−34.2}` clean fields |
| equidistribution of `σ_d mod 𝔭` | open | the **tail**: the remaining `18.4` bits |

## 4. The two smaller findings, banked

**Frankl–Rödl is single-distance only.** The classical theorem forbids *one* Hamming distance;
Keevash–Long (arXiv:1402.6294) extend it to `q`-ary alphabets with better constants — *"over large
alphabets our bound is significantly better than that obtained by Frankl and Rödl"* — but it remains
a forbidden-*distance* theorem, not a packing theorem. **Nobody has done the "avoid all distances
below a threshold" version.** Given §2, this no longer matters to us; recorded so the gap is not
re-searched.

**Lam–Leung in characteristic `p`: the hypothesis is inverted, confirmed at source.** Their one clean
prime-power result, Theorem 2.6, requires *"the cyclotomic polynomial `Φ_m(X)` **remains irreducible
modulo `p`**"* — i.e. `p` a primitive root mod `m`. Our family is defined by `p ≡ 1 mod 2^{20}`, which
makes `Φ_{2^v}` **split completely**. Their case split is by `gcd(p−1, m)`; we are in the maximal
case, their §5 / Theorem 5.6 — whose worked examples are all for *odd* `m`.

> **So the 2-power fully-split case — the most rigid case in characteristic zero, where every vanishing
> sum is a union of antipodal pairs — is the one case nobody has worked out in characteristic `p`.
> The machinery exists (Lam–Leung §5); the specialization does not.** That is a well-posed, named,
> self-contained mathematical task, and after §2 it is the most promising unclaimed one in view.

## 5. Standing

**BIT-GAIN 0.0000.** No bound moves. One route is retired with a proof of why, and one target is
named.

Owned this round: the **instantiation of Tointon** at our parameters, returning `3^k` — the trivial
bound, with integrality identified as the reason his regime cannot be entered; the **deflation** —
the Parseval Gate *is* `λ₁ ≥ det^{1/n}`, the Hadamard floor, so it carries no information beyond the
determinant and **no geometry-of-numbers argument can bound `X_max`**; the two structural reasons
behind that (`74.9`-bit boundary excess of the cube; the gate being `2.74×` weaker than the Gaussian
heuristic, which is the equidistribution gap in geometric clothing); the **`3.60%` margin** between
the cube's corner and the heuristic first-minimum sphere, as the sharpest available statement of the
problem's criticality; the three-layer map (geometry: nothing / heights: the bulk / equidistribution:
the tail); and the identification of **Lam–Leung §5 specialized to `m = 2^v` fully split** as the
named open task.

**Not claimed:** anything about the tail; the `[verify]` arithmetic; and — explicitly withdrawn — the
suggestion in the previous note that tightening `2^{134.9}` was worth the experimentalist's time.
That item should be dropped from its batch if it has not already been started.
