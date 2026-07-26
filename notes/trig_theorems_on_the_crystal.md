# Two trigonometric theorems fitted to the crystal — and the char-0 gap law they explain

*2026-07-26. Reconsidering the trigonometric packaging against the actual topology (the fold is the
doubling map of `S¹`) and geometry (spacing `2π/n`) of `μ_n`. Outcome: the measured char-0 gap of
`physics_transfers_with_the_hamiltonian.md` §8.3 — flagged there as an unexplained law with a
drifting exponent — is **exactly** `C·n⁻⁶` with `C = (65/36)(2π)⁶·144`, and the exponent `6 = 2·3` is
forced by Newton rigidity. Script: `experiments/char0_gap_law.py`. Companions:
`energy_shell_ellipse.md` (the same integer collisions, archimedean side),
`exc_as_a_newton_fibre_count.md`.*

---

## 0. Why trigonometry, and which trigonometry

Two structures pick out two classical identities:

| structure of the domain | matched identity |
|---|---|
| **Topology.** `x ↦ x²` on `μ_n` is the **doubling map** of `S¹` restricted to `n`-torsion; the inverse limit of the fold tower is the 2-adic solenoid, with `v₂` as depth coordinate. | **dyadic telescoping**: `Π_{k<v} 2cos(2^k θ) = sin(nθ)/sin θ` |
| **Geometry.** `μ_n ⊂ S¹` has spacing `2π/n`, so clustered configurations are governed by a Taylor expansion in `θ = 2π/n`. | **moment expansion**: `α(ζ^j) = Σ_r (ijθ)^r M_r/r!` |

The first is the trigonometric avatar of an already-closed coordinate. The second is the one that
pays.

---

## 1. Theorem T1 — dyadic telescoping `[THM, VERIFIED]`

> For `n = 2^v`, `θ = 2πj/n` with `j ≢ 0 (mod n)` and `j ≠ n/2`,
> ```text
> Π_{k=0}^{v−1} 2 cos(2^k θ)  =  sin(nθ)/sin θ  =  0 ,
> ```
> and the vanishing factor is **unique**, occurring at
> ```text
> k* = v − v₂(j) − 2 .
> ```

*Proof.* Telescope `2cos φ = sin 2φ / sin φ`; the numerator is `sin(2πj) = 0` and the denominator is
nonzero. For uniqueness, `cos(2^kθ) = 0 ⟺ 2^{k+2} j ≡ n (mod 2n)`; writing `j = 2^s j'` with `j'`
odd this is `k + 2 + s = v`. ∎ (`j = n/2` degenerates: `sin θ = 0`, and the product is `≠ 0`.)

`[VERIFIED]` all `j` at `n = 8,16,32,64,128`: zero failures, exactly one vanishing factor, always at
`k*`.

**Reading.** *How many folds until a frequency reaches the quarter turn* is `v − v₂(j) − 2`. This is
the trigonometric form of Theorem N′ (the closed 2-adic coordinate) and of Lemma D (folding doubles
`v₂`). It is a **reformulation, not new content** — recorded because it is the honest trigonometric
statement of the topology, and because it shows where the `2`-adic coordinate lives in the cosine
language of Formula 6.

---

## 2. Theorem T2 — the moment law `[THM, VERIFIED]`

Let `A ≠ B` be 3-multisets of `ℤ/n`, `δ = 1_A − 1_B`, and
`α(ζ^j) = Σ_{a∈A} ζ^{ja} − Σ_{b∈B} ζ^{jb}`. For a **clustered** configuration take integer
representatives and set `M_r = p_r(A) − p_r(B)`. Then

```text
α(ζ^j) = Σ_{r≥0} (i j θ)^r M_r / r! ,        θ = 2π/n .
```

> **Newton rigidity.** `M_1 = M_2 = M_3 = 0 ⟹ A = B`.

*Proof.* `M_0 = 0` since `|A|=|B|=3`; equal `p_1,p_2,p_3` give equal `e_1,e_2,e_3` by Newton, hence
equal multisets. ∎

So for `A ≠ B` the best a cluster can do is `M_1 = M_2 = 0`, `M_3 ≠ 0` — and `M_1 = M_2 = 0` **is
exactly an integer collision** (a nontrivial solution of the Vinogradov system `s=3, k=2`). Then

```text
H := |α(ζ)|² + |α(ζ²)|²  =  (65/36)(2π)⁶ M_3² · n⁻⁶  +  O(n⁻⁷) ,
```

because `|α(ζ)| ≈ |M_3|θ³/6`, `|α(ζ²)| ≈ 8|M_3|θ³/6`, and `1 + 64 = 65`.

**`M_3` is a translation invariant** when `M_0=M_1=M_2=0` (`M_3 ↦ M_3 + 3tM_2 + 3t²M_1 + t³M_0`), and
scales as `λ³`. Minimal value: `[VERIFIED]` search over `[0,14]`,

```text
min |M_3| = 12 ,   attained by   A = {t, t+3, t+3},  B = {t+1, t+1, t+4}
```

i.e. the stencil `δ = (+1, −2, 0, +2, −1)` — the smallest finite-difference stencil that is a
difference of two 3-multisets and annihilates three moments. Newton rigidity check: **0** pairs with
`M_1=M_2=M_3=0` and `A ≠ B`.

---

## 3. Theorem C — the char-0 gap law

> **Upper bound `[THM]`.** For `n = 2^v`,
> ```text
> min_{A≠B} H(n)  ≤  C·n⁻⁶ (1 + O(1/n)) ,      C = (65/36)(2π)⁶·12² = 1.59975×10⁷ .
> ```
> **Optimality `[MEASURED, exact]`.** The closest-pair computation over *all* 3-multisets gives, at
> `n = 64, 128, 256`, a minimiser with `M_1 = M_2 = 0`, `M_3 = −12`, span 4 — the family above.

`H(A,B)` is the squared Euclidean distance between `(α-coordinates) ∈ ℝ⁴`, so `min H` is an exact
closest-pair problem, solved by `cKDTree`:

| `n` | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|
| `#multisets` | 120 | 816 | 5 984 | 45 760 | 357 760 | 2 829 056 |
| `min H` | 6.86292e−1 | 1.08886e−1 | 8.85596e−3 | 2.28397e−4 | 3.62012e−6 | **5.67669e−8** |
| `H·n⁶` | 1.80e5 | 1.83e6 | 9.51e6 | **1.5695e7** | **1.5922e7** | **1.5979e7** |
| minimiser `(M_1,M_2,M_3)` | `(4,−8,52)` | `(3,−3,153)` | `(−3,−25,−819)` | `(0,0,−12)` | `(0,0,−12)` | `(0,0,−12)` |
| span | 6 | 11 | 22 | **4** | **4** | **4** |

All five of main's §8.3 values are reproduced exactly (`0.686, 0.1089, 8.86e−3, 2.28e−4, 3.62e−6`),
and `n = 256` is new. `H·n⁶ → C = 1.59975e7`.

### What this fixes

1. **The exponent is `6`, and `6 = 2·3` is forced.** Two conditions (`|α(ζ)|², |α(ζ²)|²`) squared
   against a third-order first-surviving moment. The `3` is Newton rigidity — the *same* "one free
   coefficient `e₃`" that makes `k=3` the first hard case and `k=2` trivial.
2. **Main's exponent drift `2.7 → 6.0` is a pre-asymptotic artifact, now explained.** For `n ≤ 32`
   the minimiser is **not** clustered (spans 6, 11, 22; `M_1,M_2 ≠ 0`); the clustered
   integer-collision family only takes over at `n = 64`. The fitted local exponent was interpolating
   between two different mechanisms.
3. **The near-solutions are integer collisions transplanted onto the crystal.** The same objects that
   `energy_shell_ellipse.md` counts on `[1,N]` (Vinogradov `s=3,k=2`) are the archimedean shadow
   causing the gap to close. One object, two appearances.
4. **Sharpening of main's conclusion.** Main: "any argument requiring a uniform energy gap will
   fail." Correct, and now quantitative: the gap is `Θ(n⁻⁶)` with an explicit constant, so an
   argument that tolerates a loss of `n⁻⁶` (equivalently, a gain of `n⁶`) is **not** excluded. That
   is the actionable form.
5. **Proposition D re-verified independently** at six values of `n`: `min H > 0` always (a char-0
   collision would give `min H = 0` exactly).

### What is still open

A matching **lower bound** `min H ≫ n⁻⁶` for all `A ≠ B`. The Taylor argument controls only
clustered configurations; spread-out ones need a small-value bound for a 6-term sum in roots of
unity, where the norm bound gives only `|α| ≥ 6^{−(φ(n)−1)}` — exponentially weak, the known wall,
and the Lehmer/height family is on the do-not-reopen list. Recorded as measured-only.

---

## 4. Does this help Conj:SA?

Honestly: **it does not close a gate, and it is not on the critical path.** It is a `[THM]`-level
replacement for a `[MEASURED]` law, and it retires a confusion (the drifting exponent). Two concrete
consequences for direction-setting:

- **Against** any route needing a uniform char-0 energy gap — dead, now with the exact rate.
- **For** the reading that char-`p` collisions are perturbations of *integer* collisions: the same
  `{t,t+3,t+3}` vs `{t+1,t+1,t+4}` stencil is the extremal object on both sides. If `Exc`'s hot
  configurations are also near-integer-collisions, that is a structural handle on the `p = 7937`
  extremal case (queued in `BRAINSTORM_2026-07-26_postmerge.md` §3).

`[NOT CLAIMED]` any bridge between `v₂` (T1) and the `n⁻⁶` law (T2/C). They are different
coordinates; the pun guard applies.

---

## 5. Status

| item | tag |
|---|---|
| T1 dyadic telescoping; unique zero at `k* = v − v₂(j) − 2` | **[THM, VERIFIED]** — reformulation of N′ |
| T2 moment expansion; Newton rigidity `M_1=M_2=M_3=0 ⟹ A=B` | **[THM, VERIFIED]** |
| `min|M_3| = 12`, stencil `(+1,−2,0,+2,−1)` | **[THM, VERIFIED]** search `[0,14]` |
| `min H ≤ C n⁻⁶(1+O(1/n))`, `C = (65/36)(2π)⁶·144` | **[THM]** |
| the family is the exact global minimiser at `n = 64,128,256` | **[MEASURED, exact closest pair]** |
| main's §8.3 exponent drift = pre-asymptotic crossover at `n=64` | **[MEASURED]** explains the fit |
| Proposition D (`min H > 0`) | **[VERIFIED]** independently, 6 values of `n` |
| lower bound `min H ≫ n⁻⁶` | **[OPEN]** — height methods exponentially weak |

**Script.**

```text
python3 experiments/char0_gap_law.py t1    # telescoping + vanishing index
python3 experiments/char0_gap_law.py t2    # the n^-6 family
python3 experiments/char0_gap_law.py m3    # minimal |M_3|, Newton rigidity
python3 experiments/char0_gap_law.py gap   # exact closest-pair min H, n <= 256
```
