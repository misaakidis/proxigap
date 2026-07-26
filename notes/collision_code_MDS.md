# The collision code is MDS — and Hamming is the wrong metric

**Date:** 2026-07-26
**Status:** Theorem C (MDS) + measurement — **rules out Hamming/Delsarte as primary tools**; points to Euclidean short vectors in the magnitude box.

---

## Setup

Two 3-multisets `A, B ⊂ μ_n` collide (same elementary symmetric data) iff their
indicator difference `d = 1_A − 1_B ∈ 𝔽_p^n` lies in the code

```
C = { d ∈ 𝔽_p^n :  Σ_a d_a x_a = 0  and  Σ_a d_a x_a² = 0 },
```

where `x_a = ω^a` and `ω ∈ 𝔽_p` has order `n` (exists since `n | (p−1)`).
Equivalently, `C` is the dual of the `[n, 2]` GRS code with multipliers `v_a = x_a`
and message space `span{1, x}` — parity-check columns `(x_a, x_a²)`.

(The form `Σ d_a ω^{±a} = 0` is equivalent after reindexing / column scaling.)

---

## Theorem C (MDS)

> For `n ≥ 3` and `p ≡ 1 (mod n)`, the code `C` is an **`[n, n−2, 3]` MDS code** over `𝔽_p`.
> Equivalently, `C` is a **generalized Reed–Solomon** code, and its dual `C^⊥` is the `[n, 2, n−1]` GRS code
> ```
> C^⊥ = { (α · x_a + β · x_a²)_a : α, β ∈ 𝔽_p }.
> ```

### Proof sketch

- Any two columns `(x_a, x_a²)`, `(x_b, x_b²)` are independent:
  `det = x_a x_b² − x_a² x_b = x_a x_b (x_b − x_a) ≠ 0` for `a ≠ b`.
- Hence the parity-check matrix has rank 2, `dim C = n − 2`, and `d ≥ 3`.
- Singleton gives `d ≤ 3`, hence `d = 3` (MDS).
- Dual of GRS is GRS.

### Verification

`experiments/collision_code.py` (n=16,32,64):

| n | dim | d | MDS? | #wt≤6 codewords | #collisions (sample p) | overcount |
|---|-----|---|---------|-------------------|------------------------|-----------|
| 16 | 14 | 3 | ✓ | `3.4×10¹³` | 8 (p=257) | `~10¹²` |
| 32 | 30 | 3 | ✓ | `2.0×10¹⁸` | 64 (p=1217) | `~10¹⁶` |
| 64 | 62 | 3 | ✓ | `3.0×10²²` | 64 (p=4481) | `~10²⁰` |

MDS weight formulas `A_3 = C(n,3)(p−1)`, `A_4 = C(n,4)(p−1)(p−3)` match direct counts.

The MDS weight enumerator is completely determined:

```
A_w = binom(n,w) · Σ_{j=0}^{w−d} (−1)^j binom(w−1,j) (q^{w−d+1−j} − 1),
```

with `q = p`, `d = 3`. In particular `A_3 = binom(n,3)(p−1)`, etc.

---

## Corollary: Hamming is blind

A true `(A,B)`-collision with `a ≠ b` in the composition box produces a nonzero codeword
`c = a−b` with

- Hamming weight `wt(c) ≤ 6` (at most 6 nonzero coordinates, since each composition has ≤3 nonzeros in the relevant models — actually more carefully: both a and b are supported on few positions in the sparse models, but in general `wt(c) ≤ 2s` if each has support size ≤s),
- **and** `‖c‖_∞ ≤ n` (coordinates in `{−n,…,n}`).

The Hamming ball `{c ∈ C : wt(c) ≤ 6}` has size ~`10¹²`–`10²⁰` at cryptographic n, while the number of true collisions in the window is `O(n³)` (Conj:SA). **Overcount by 10¹²–10²⁰.**

Therefore:

> **Delsarte linear programming, MacWilliams identities, and any Hamming-metric association scheme on `C` cannot see Conj:SA.** The magnitude box `‖c‖_∞ ≤ n` (equivalently Euclidean `‖c‖₂ ≤ n√n`) is the entire constraint.

This also explains why the dual-BCH / character-sum coding attacks in earlier notes never closed: they bound Hamming weight, not box-restricted weight.

---

## The right object: short vectors in the box

**Definition (collision lattice / box section).** Let

```
Box(n) = { c ∈ ℤ^n : |c_j| ≤ n  for all j }.
```

A difference of two compositions lies in `Box(n)`. Under the reduction map `ℤ^n → 𝔽_p^n`, the collision set is

```
Coll(n,p) = { c ∈ Box(n) :  c mod p  ∈ C } \ {0}.
```

Since `p ≥ n²` and `‖c‖_∞ ≤ n`, we have `‖c‖₁ ≤ n² ≤ p`, so the reduction is essentially injective on the ℓ¹-ball of radius `p` — in particular, `c mod p ∈ C` lifts uniquely, and the condition becomes an **integral** relation:

```
Σ_j c_j ω^j ≡ 0 (mod p),    Σ_j c_j ω^{−j} ≡ 0 (mod p).
```

Writing `Σ c_j ζ^j` in the cyclotomic ring (with `ζ = e^{2πi/n}` the complex root, related to `ω` via a fixed embedding `𝔽_p ↪ ℂ_p` or via the Teichmüller lift), this says `p` divides the algebraic integer `N_{ℚ(ζ)/ℚ}(Σ c_j ζ^j)` in an appropriate sense — or more elementarily, the two power-sum / Fourier conditions hold in `𝔽_p`.

**Conj:SA reformulation (box form).**

> `# Coll(n,p) = O(n³)` uniformly for window primes `p ∈ [n², 4n²]`, `p ≡ 1 (mod n)`.

(More precisely Exc is a weighted count of such c arising as a−b with a,b compositions; the O(n³) is the same order.)

---

## Attack routes from Theorem C

### A. Geometry of numbers (preferred)

The lattice

```
Λ = { c ∈ ℤ^n : Σ c_j ω^j = Σ c_j ω^{−j} = 0  in 𝔽_p }
```

has rank `n` (full) as a set of integer points satisfying two modular conditions — actually it's a union of cosets of a rank-`n` lattice of determinant `p²` (two independent linear conditions mod p).

Standard Minkowski: shortest nonzero vector has length `≪ √n · p^{2/n}`. For `p ~ n²`, `p^{2/n} = exp((2/n) log p) → 1`, so shortest vectors are length `O(√n)` — **well inside the box**. Minkowski does **not** forbid short vectors; it predicts they exist.

To bound *the number* of box vectors, use:

- **Blichfeldt / Minkowski successive minima** for the number of lattice points in a convex body,
- or **Schmidt’s theorem** on lattice points in boxes,
- or the fact that `Λ` is essentially `p·ℤ^n + L` where `L` is a rank-`(n−2)` lattice coming from the dual description.

Dual description via `C^⊥`: `c ∈ C` iff `⟨c, v⟩ = 0` for all `v ∈ C^⊥`, i.e.

```
Σ_j c_j = 0,     Σ_j c_j ω^j = 0
```

(after the rescaling that makes `C^⊥ = {(α + β ω^j)}` — need care with the two characters ω^{±j}).

More cleanly in complex form (embedding):

```
Σ c_j = 0,   Σ c_j cos(2πj/n) = 0,   Σ c_j sin(2πj/n) = 0
```

is the char-0 analogue (3 real conditions) — related to the ghost analysis. Mod p we have only 2 conditions over `𝔽_p`.

### B. Support enumeration + Vandermonde

For fixed support `S ⊂ [n]` with `|S| = w ≤ 6` (or more generally `w = O(1)`), the MDS property says the restriction `C|_S` is a `[w, w−2, 3]` MDS code (for `w ≥ 3`) of size `p^{w−2}`.

Integer points in the box on support `S`: at most `(2n+1)^w` candidates, of which a `p^{−2}` fraction lie in `C` (two linear conditions). Heuristic count:

```
# {c ∈ Box(n) ∩ C : supp(c) ⊂ S}  ≈  (2n)^w / p²  ≈  (2n)^w / n⁴.
```

Summing over `binom(n,w)` supports:

```
# Coll_w  ≈  binom(n,w) · (2n)^w / n⁴  ≈  n^w · n^w / n⁴ = n^{2w − 4}.
```

For `w = 3`: `n²` — fine.
For `w = 4`: `n⁴` — already larger than `n³`.
For `w = 6`: `n⁸` — way too big.

So the heuristic **overcounts** for `w ≥ 4` unless the two modular conditions are **correlated** with the box (not independent uniform). The independence assumption fails because `p ~ n²` and the linear forms `Σ c_j ω^{±j}` have size `O(n · n) = O(n²) ~ p`, so they take values in a range comparable to `p` — **not** uniformly distributed in `𝔽_p` after reduction; they're concentrated near 0 in the archimedean sense.

**This concentration is the whole game.** The modular conditions are almost archimedean conditions when `‖c‖_∞ ≤ n` and `p ≥ n²`.

### C. Archimedean approximation (bridge to energy shell)

For `c ∈ Box(n)`:

```
|Σ c_j ζ^j |_ℂ  ≤ Σ |c_j| ≤ n².
```

The condition `Σ c_j ω^j ≡ 0 (mod p)` with `p ≥ n²` means that the Teichmüller lift (or any lift of ω to a p-adic root of unity) makes the sum divisible by p. Passing to the complex embedding via the standard identification of the Teichmüller representative with `ζ`, one expects

```
Σ c_j ζ^j = 0    or    |Σ c_j ζ^j| ≥ c·p / poly(n)
```

for an algebraic-integer gap. If the gap holds, then for `p ≥ n²` and `‖c‖₁ ≤ n²` we get **exact vanishing**:

```
Σ c_j ζ^j = 0  and  Σ c_j ζ^{−j} = 0   in ℂ.
```

Together with `Σ c_j = 0` (from equal total mass of compositions), this is exactly the **char-0 ghost equation** — which Proposition D of `ghost_dichotomy.md` says is impossible for nonzero `c` with the composition constraints!

**Gap:** the identification “ω mod p ↔ ζ in ℂ” is not literal; Teichmüller lifts live in ℂ_p. The archimedean statement requires a comparison theorem (e.g. via cyclotomic integers and house bounds).

**Precise form to prove (House lemma).**

> Let `c ∈ ℤ^n` with `‖c‖_∞ ≤ n`. Let `α = Σ_j c_j ζ^j ∈ ℤ[ζ]`. If a prime ideal above `p` divides `α`, and `p ≥ n²`, then `α = 0`.

If true, then Coll(n,p) ⊂ {c : Σ c_j ζ^{±j} = 0 in ℂ}, and the ghost dichotomy + composition constraints kill all nonzero such c — **or** leave only the S₃-orbit doubles already counted, giving Conj:SA.

This is essentially a **Liouville / house bound** for cyclotomic integers of small height.

---

## House bound — the concrete gate

For `α = Σ_{j=0}^{n−1} c_j ζ^j` with `|c_j| ≤ n`:

- House: `‖α‖ = max_σ |σ(α)| ≤ Σ |c_j| ≤ n²`.
- Norm: `|N(α)| = ∏_σ |σ(α)|`.
- If a rational prime `p` splits (or a prime ideal above p divides α) and `α ≠ 0`, then `|N(α)| ≥ p` (or `p^f`).

Under GRH or unconditionally for cyclotomic fields, there are lower bounds on `|N(α)|` for α ≠ 0 of given house — but the trivial bound `|N(α)| ≥ 1` for α ∈ ℤ[ζ] \ {0} already gives:

> If `p` divides `N(α)` and `α ≠ 0`, then `|N(α)| ≥ p`.

With `φ(n)` embeddings and each `|σ(α)| ≤ n²`:

```
|N(α)| ≤ (n²)^{φ(n)}.
```

This only helps when `p > (n²)^{φ(n)}`, which is absurd (p ~ n²). So the trivial house bound is useless — we need **most embeddings to be small** or a **better lower bound** exploiting that α is a sparse sum.

For sparse `c` (wt ≤ 6): `α = Σ_{j∈S} c_j ζ^j` is a sum of 6 roots. The norm of such elements is studied (cyclotomic resultants, mixed resultants). For weight 3: `α = c₁ζ^{j₁} + c₂ζ^{j₂} + c₃ζ^{j₃}`, and `N(α) = 0` iff α = 0 (after factoring out ζ-powers), related to the vanishing of certain cyclotomic polynomials — which is the char-0 triangle condition.

**Sparse house gate.** Prove: if `wt(c) ≤ 6`, `|c_j| ≤ n`, `α = Σ c_j ζ^j ≠ 0`, then `|N_{ℚ(ζ)/ℚ}(α)| < n²` (or `< p` for window p). Then no window prime can divide N(α), so Coll has no weight-≤6 elements — contradiction unless the only collisions are the known doubles.

Measurement needed: compute `|N(α)|` for random small-weight c and for actual collision differences at n=64.

---

## What this rules out / redirects

| Approach | Verdict |
|---|---|
| Delsarte LP on Hamming scheme of C | Blind (overcount 10¹²+) |
| MacWilliams / weight enumerator of MDS | Determines Hamming weights, not box counts |
| Dual-BCH character sums | Same blindness |
| **House bound for sparse cyclotomic integers** | **Open gate — right complexity** |
| **Geometry of numbers in Box ∩ Λ** | Open; Minkowski existence doesn't forbid, need counting |
| Ghost dichotomy in char 0 | Available as the limit case if house gap holds |

---

## Bottom line

1. `C` is `[n,n−2,3]` MDS / GRS — clean, verified.
2. Hamming metric overcounts collisions by astronomical factors; coding theory in Hamming metric cannot prove Conj:SA.
3. The real constraint is the **magnitude box**. For `p ≥ n²`, modular membership in `C` is almost an archimedean condition.
4. **Next gate:** house / norm lower bounds for sparse cyclotomic integers `Σ_{j∈S} c_j ζ^j` with `|S|≤6`, `|c_j|≤n` — enough to force `α=0` when a window prime divides N(α). Combined with ghost dichotomy, this yields Conj:SA (or H_dist for sparse models).

---

## Files

- `experiments/collision_code.py`
- `notes/ghost_dichotomy.md` (char-0 limit)
- `notes/energy_shell_ellipse.md` (archimedean shell)
- `notes/exc_as_a_newton_fibre_count.md` (fibre side)
