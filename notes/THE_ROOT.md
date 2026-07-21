# The root, and the residue seen from ten fields

*2026-07-21. Companion to `THE_RESIDUE.md` (the formulations) and `NAME.md` (the
narrative). This note explains the single arithmetic fact underneath every barrier we
proved, then records what each mathematical and physical toolkit sees when it looks at the
residue. Analogies are marked as such; the one with an actionable consequence is §4.9.*

---

## 1. The root

In characteristic zero the collision condition

```
    Σ_{i∈A} ζ^{ij}  =  Σ_{i∈B} ζ^{ij}          (j = 1..w,  ζ = primitive n-th root)
```

is an equation in `ℤ[ζ_n]`, a free `ℤ`-module of rank `φ(n)`. Comparing coefficients, each
`j` gives **`φ(n)` integer conditions**. Equivalently: a vanishing sum must vanish in every
Galois conjugate, and `Gal(ℚ(ζ_n)/ℚ) ≅ (ℤ/n)^×` has order `φ(n)`. That redundancy is the
rigidity — it is what makes Lam–Leung / Conway–Jones classify the solutions completely, and
it is why the char-0 answer is exactly the `μ_{d₀}`-coset exchanges.

Now reduce. Since `μ_n ≤ 𝔽_p^×` forces `n | p−1`, the root of unity becomes a **scalar**
`g ∈ 𝔽_p`, and the same condition collapses to **one** `𝔽_p`-equation per `j`.

```
    rank φ(n)   ⟶   rank 1        per constraint.
```

**That collapse is the entire problem.** The sporadics are exactly the solutions of the
rank-1 system that are not solutions of the rank-`φ(n)` system.

### 1.1 Why it is forced, not incidental

`μ_n ⊆ 𝔽_p^×` requires `n | p−1`, i.e. `Φ_n` splits completely mod `p`, i.e. `p` splits
completely in `ℚ(ζ_n)`, i.e. the decomposition group is trivial, i.e. **Frobenius acts
trivially on `μ_n`**. These are the same statement. So:

> **The FFT-friendliness of the evaluation domain is exactly the arithmetic degeneracy that
> destroys the rigidity solving the problem in characteristic zero.**

One cannot have a smooth domain without complete splitting. The hypothesis that makes the
object useful is the hypothesis that makes it hard.

### 1.2 The root unifies four separate barriers

| barrier | same fact |
|---|---|
| norms lose exactly `φ(n)` (`avg_over_p_gcd`) | they symmetrise over the embeddings the collapse discarded |
| self-conjugacy impossible (`difference_set_nonexistence`) | `p^f ≡ 1`, never `−1`: trivial Frobenius |
| multiplier / Turyn / field descent vacuous | all draw power from nontrivial Galois action |
| Chebotarev has nothing to reduce (`N_sp` is char-`p`) | no char-0 configurations exist to specialise |

## 2. What a solution must therefore do

Recover information beyond the rank-one shadow. Any method that sees only the single
`𝔽_p`-condition per constraint is working with strictly less than the char-0 argument had,
and the char-0 argument is *exactly* what proves the theorem there. This is the criterion
against which every candidate technique should be tested first.

---

## 3. Lenses already recorded (compact)

| field | what it sees | verdict |
|---|---|---|
| **Algebraic** | divisors of `X^n−1` in a linear flat | complete in char 0 (Lean); rank collapse mod `p` |
| **Analytic** | oscillatory sum, main term + character-sum error | vacuous: phase degree `Θ(n)` |
| **Geometric** | curve ∩ subgroup grid; lattice ∩ box | blind to forbidden directions; box provably fat |
| **Entropy** | `Λ_max = 2^{−H_∞}` | min-entropy needs all Rényi orders = all moments = the problem |
| **Prime-theoretic** | one fixed prime dividing `w` syndromes | Chebotarev/averaging/norms all blocked by §1 |
| **Stochastic** | short-range random field, Poisson extremes | concentration statement; no probability space (deterministic) |

## 4. Lenses added here

### 4.1 Coding theory, properly stated

The residue is a **coset weight-distribution problem**. `E_w(M) = z` is a syndrome; the
fibre is the set of weight-`m` words in a coset of the split `p`-ary BCH code with defining
set `{g⁰,…,g^w}`. So:

> `Λ_max` = the maximum number of weight-`m` words in any coset of `C_w`.

This is a recognised hard problem class (Charpin, Assmus–Mattson lineage) and it explains
why the classical enumerator technology missed: weight enumerators of BCH codes are
computed for **extension-field**, small-designed-distance families, whereas ours is split,
rate `→ 1`, designed distance `Θ(n)`, and we need a *coset* distribution, not the code's.

Two coding facts already used and worth keeping in this frame: the MacWilliams/MDS
enumerator depends only on `(n,k,q)` and is therefore **blind to the evaluation set** — a
genuine impossibility, since the answer demonstrably depends on it; and Guruswami–Sudan
caps at Johnson because the interpolation-vs-divisibility parameter count balances exactly
at `1−√ρ`.

### 4.2 Quantum chaos — the one with an actionable consequence

Our Wick/connected decomposition is precisely the **diagonal approximation** and its
corrections in the spectral form factor. In quantum chaos one writes the form factor as a
double sum over periodic orbits; Berry's diagonal approximation pairs each orbit with
itself and is computable; everything beyond required identifying *specific correlated
families* of distinct orbits — Sieber–Richter pairs (orbits differing by a small-angle
self-crossing), later completed by the Müller–Heusler–Braun–Haake–Altland expansion.

The map is exact in structure:

| quantum chaos | here |
|---|---|
| diagonal approximation (orbit paired with itself) | Wick terms / `Λ₀` (char-0 coset exchanges) |
| off-diagonal corrections | the gas / connected cumulant `κ₆` |
| Sieber–Richter: find the correlated orbit families | **not yet done** |

**The suggestion this yields:** we have hunted individual sporadic configurations and found
no structure. The quantum-chaos resolution came from looking not at individual orbits but
at *correlated pairs* with an explicit geometric relationship. The analogue — pairs of
sporadic configurations related by a small, explicitly describable modification — has not
been searched for. `N_sp` grows with `m`, which is consistent with sporadics arriving in
related families rather than independently.

Two further readings, analogy only: our measured **Poisson** (not GUE, not log-correlated)
level statistics put the landscape on the *integrable* side of Berry–Tabor, which is
consistent with the diagonal approximation being unusually accurate here; and the
condensate/gas split with a delocalised maximum (attained by many fibres, not one) is the
**extended** phase in Anderson's sense, with the KKH strip as the localisation transition.

### 4.3 Complexity theory — our barriers are barriers in their sense

The nine impossibility results are structurally the same kind of object as
relativisation, natural proofs, and algebrisation: *any technique seeing only `X` cannot
work*. That field's response was to seek techniques that are provably **not** of the barred
type. The criterion of §2 is our version: a candidate must consume more than the rank-one
reduction, i.e. must use `μ_n` specifically rather than "some structured set".

The residue is also, in their language, a **pseudorandomness** statement — a deterministic,
explicitly-constructed object behaving like a random one — which is the standard hard
direction, and it is why "the truth is obvious numerically" carries no proof weight.

### 4.4 Fields checked and not applicable

**Ergodic / rigidity** (Furstenberg `×2×3`, invariant-measure rigidity): our tower carries a
natural `×2` action, but sporadics are precisely the *non-invariant* solutions, so
rigidity theorems have no purchase. **Model theory** (Hrushovski's char-`p` Manin–Mumford):
a theorem, but about Zariski closure of torsion, not a counting bound. **Random matrix
theory** (Fyodorov–Hiary–Keating): applies to log-correlated fields; ours measured
short-range, so the machinery does not transfer.

---

## 5. The impossibility proofs, for the record

**Moment extremality.** Maximise `Σ X³` subject to `Σ X = A`, `Σ X² = B`, `0 ≤ X ≤ M²`.
Substituting `Y = X²` makes the objective `Σ Y^{3/2}`, convex, so the maximum over
`{0 ≤ Y ≤ M⁴, Σ Y = B}` is at an extreme point — `k = B/M⁴` coordinates at `M⁴` — giving
`k M⁶ = M²B`, which is crude interpolation. Hence no bound depending only on
`(A, B, M)` can beat it.

**GV = Johnson.** `R_GV = H(μ) − max_{ξ≤γ}[μH(ξ/μ) + (1−μ)H(ξ/(1−μ))]`. At `ξ = μ(1−μ)`:
`ξ/μ = 1−μ`, `ξ/(1−μ) = μ`, so the bracket is `μH(1−μ) + (1−μ)H(μ) = H(μ)` and `R_GV = 0`
exactly. Past Johnson, abstract codes with our parameters exist in exponential number — so
a distance-only bound is *false*, not merely unproven.

**Lattice fatness.** The `w+1` syndrome conditions leave the lattice unimodular on
`(1−γ)n` coordinates, which may take any value in `{−1,0,1}`; the box therefore genuinely
contains `3^{(1−γ)n}` points. Every convex-body bound is at least this, and it is attained.

**Direction mismatch.** Erdős–Heilbronn bounds `|supp|` from below; we need `max` from
above; the only link `|supp|·max ≥ C(n,m)` converts an upper bound on support into a lower
bound on max. A type error, not a shortfall.

**Entropy direction.** `Λ_max = 2^{−H_∞}`; lower-bounding min-entropy needs all Rényi
orders, i.e. all moments, i.e. the problem.

**Degree/capacity dichotomy.** Completed Weil over `μ_n` costs `(w+1)√p` against a trivial
`n`, vacuous for every `w ≥ 1` at critical density and killed by degree at `w = Θ(n)`;
meanwhile `w = O(1)`, where analysis works, is within `O(1/n)` of capacity — inside the
KKH-refuted strip. The method's domain and the truth's domain are disjoint.
