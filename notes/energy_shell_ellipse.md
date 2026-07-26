# The energy shell is a circle — an elegant fundamental route, its theorem, and its exact limit

*2026-07-26. A geometry/physics reading of the collision condition that (a) proves Conj:SA's
**shape** unconditionally in the archimedean model, with the mechanism named, and (b) shows by
measurement that the same mechanism **cannot** prove Theorem H. Script:
`experiments/energy_shell_ellipse.py`. Companions: `targetE_conic_stepanov.md` (same conic, other
coordinates), `exc_as_a_newton_fibre_count.md`, `thmH_dist_obstruction.md`.*

---

## 0. The identity `[THM, VERIFIED]`

For any three ring elements `x₁,x₂,x₃` with `e₁ = Σxᵢ`, `e₂ = Σ_{i<j}xᵢxⱼ`, `p₂ = Σxᵢ²`, put

```text
X_k = 3x_k − e₁ ,        m = 4(e₁² − 3e₂) .
```

Then, for each choice of distinguished index `k` (with `{i,j}` the other two):

```text
X_k²  +  3 (x_i − x_j)²  =  m ,
```

and simultaneously

```text
Σ_k X_k = 0 ,        Σ_k X_k² = 3m/2 ,
m = 2 Σ_{i<j} (x_i − x_j)²  =  2(3p₂ − e₁²)  =  6 I ,
```

where `I = p₂ − e₁²/3` is the **moment of inertia about the centre of mass**.

`[VERIFIED]` 20 000 random integer triples, zero failures; and mod `p` on `μ_n` at
`(n,p) = (16,337), (32,1217), (64,4481)`, zero failures.

### Reading

- `(e₁, p₂)` is `(`total momentum`, `energy`)`. Fixing it fixes `m`, hence fixes `I`.
- The configuration lives on the **shell**
  ```text
  Shell(m) = { X ∈ 𝔸³ : ΣX = 0 } ∩ { ΣX² = 3m/2 } ,
  ```
  the intersection of the plane orthogonal to `(1,1,1)` with a sphere — a **circle**.
- `S₃` acts on the shell as the symmetry group of an inscribed equilateral triangle:
  3-cycles are rotation by `120°`, transpositions are reflections.
- **A collision is two distinct `S₃`-orbits on one shell**, both with all three coordinates in the
  arithmetic set. In physics language: an **accidental degeneracy of the 3-body energy shell**.
- Each triple yields **three** representations of `m` by the binary form `X² + 3Y²`, one per
  distinguished particle. The `3` is the discriminant of the corpus's leading form
  `r² + rr' + r'²` (disc `−3`) — the same conic as `targetE_conic_stepanov.md`, in coordinates
  where **positivity is visible**.

---

## 1. Theorem A — the archimedean model `[THM]`

> **Theorem A.** Let `R₃^{dist}([1,N])` count ordered pairs of distinct-element 3-subsets of
> `{1,…,N}` agreeing in `e₁` and `e₂`. Then for every `ε > 0`,
> ```text
> h(e₁,e₂) := #{ 3-subsets realizing (e₁,e₂) }  ≪_ε  N^ε ,
> R₃^{dist}([1,N])  ≪_ε  N^{3+ε} .
> ```

*Proof.* Over `ℝ`, `e₁² − 3e₂ = ½ Σ_{i<j}(x_i−x_j)² ≥ 0`, so `m ≥ 0` — **Newton's inequality is
the positivity**. Hence `X² + 3Y²` is evaluated in its **positive-definite** range.

Fix `(e₁,e₂)` and let `A⁽¹⁾,…,A⁽ʰ⁾` realize it. Distinct realizing triples are distinct fibres of
`φ(X) = X³ − e₁X² + e₂X`, hence **pairwise disjoint**, so the `3h` elements are distinct; and
`x ↦ 3x − e₁` is injective, so the `3h` values `X` are distinct. By §0 each is the first coordinate
of a representation of `m` by `X² + 3Y²`. Therefore

```text
3h  ≤  #{ X ∈ ℤ : ∃Y, X² + 3Y² = m } .
```

The form has discriminant `−12` and class number 1, so representations of `m` correspond to
factorizations in `ℤ[ζ₃]` and their number is `≪ d(m) ≪_ε m^ε`. Since `m = 4(e₁²−3e₂) ≪ N²`, this
is `≪_ε N^ε`, giving `h ≪_ε N^ε`. Finally, with `N(e₁,e₂)` the ordered count,
`Σ N(e₁,e₂) = O(N³)` and `max N ≪_ε N^ε`, so `R₃^{dist} ≤ (max N)·ΣN ≪_ε N^{3+ε}`. ∎

`[VERIFIED]` the cap `3h ≤ #{X}` holds on **every** bucket at `N = 20,30,40,60,80,100,140`.

### Measured growth law

| `N` | 20 | 30 | 40 | 60 | 80 | 100 | 140 |
|---|---|---|---|---|---|---|---|
| `h_max` | 3 | 4 | 4 | 6 | 6 | 8 | 8 |
| `R₃/N³` | 6.39 | 7.30 | 7.92 | 8.77 | 9.36 | 9.81 | 10.47 |
| `R₃/(N³ ln N)` | **2.133** | **2.147** | **2.148** | **2.143** | **2.136** | **2.130** | **2.119** |

So `R₃^{dist}([1,N]) = (2.13 + o(1))·N³ log N` — the `ε` in Theorem A is exactly one log, the
average order of the divisor function.

> **`[2026-07-26, later]` The log is exactly the fibre tail.** Splitting `Σ h²` by fibre size,
> the `h ≤ 2` part is flat in `log N` (slope `−0.008`) and the `h ≥ 3` part carries the whole log
> (slope `+0.062`). Since Theorem H gives `h_max = 2` on the crystal, **Conj:SA is the statement
> that the harmonic factor is absent, and Theorem H is the mechanism that removes it** — Theorem A
> and Theorem H are the same statement from two sides. See `ultrametric_lattice_harmonic.md` §1.

---

## 2. What this buys, precisely

**Conj:SA's shape is a theorem in the archimedean model, up to one log.** The critical Vinogradov
case `s=3, k=2` is the same statement, and the mechanism is now named in our own coordinates:
*fixing momentum and energy fixes the moment of inertia, and a compact shell carries few lattice
points.*

That is a real structural statement about the conjecture: `Exc = O(n³)` is **not** an isolated
guess. It is the subgroup analogue of a theorem, and the subgroup version is asked in a **sharper**
form (no log).

---

## 3. The exact limit — and a family of attacks ruled out `[THM]` / `[MEASURED]`

### 3.1 What breaks mod `p`

Positivity is the *only* archimedean input, and `𝔽_p` has none. Concretely the shell stops being
compact and becomes a 1-dimensional torus:

```text
#{ (X,Y) ∈ 𝔽_p² : X² + 3Y² = m }  =  p − χ(−3) ,       χ(−3) = +1 ⟺ p ≡ 1 (mod 3),
```

`[VERIFIED]` exactly at `p = 337, 353, 401, 1217, 1249` for several `m`. Split (`p≡1 mod 3`) gives
`𝔾_m`, order `p−1`; non-split gives the norm-one torus of `𝔽_{p²}`, order `p+1` — the genuine
finite "circle group".

So the archimedean count `O(m^ε)` is replaced by `≈ p`: **the whole curve**. Recovering smallness
now requires the *multiplicative* condition `x ∈ μ_n` at density `n²/p ≍ 1` — precisely the
conic-subgroup problem where Weil gives `O(n)`, Corvaja–Zannier `O(n^{2/3})`, and `O(1)` is open
(`targetE_stepanov_ceiling.md`).

Since `3 ∤ n`, `ζ₃ ∉ μ_n`, so the shell is **never multiplicatively adapted** — Proposition 2 of
`targetE_conic_stepanov.md`, now transparent: adaptedness would need the form to be `XY`
(indefinite/split), and `X² + 3Y²` is definite over `ℝ`.

### 3.2 The negative result worth banking

Over `[1,N]` the fibres **grow**: `h_max = 3,4,4,6,6,8,8`. On the prize window `h_max = 2` for
every prime at `n ≤ 128`.

> **Corollary (attack exclusion).** Any argument using only the quadratic form / lattice geometry
> of the shell — i.e. only `(e₁,e₂) ↦ m` and representations of `m` — **cannot** prove Theorem H
> (`h_max ≤ 2`), because that statement is **false** in the archimedean model where the mechanism
> is available.

Theorem H is therefore a genuinely **multiplicative** phenomenon of `μ_n`, not a shell/geometry
phenomenon. This is a direct argument for the cyclotomic route (`thmH_dist_obstruction.md`,
Lemma M◦) over any purely geometric one, and against spending further effort on definite-form or
Gauss-circle style attacks on `h_max`.

### 3.3 A dichotomy tested and **not** confirmed

The split/non-split shell type is a natural candidate explanation for hot primes. Measured on both
full windows:

| `n` | `p ≡ 1 (3)` hot | `p ≡ 2 (3)` hot | max `Exc` (1 mod 3) | max `Exc` (2 mod 3) |
|---|---|---|---|---|
| 16 | 1/6 | 1/9 | 576 | 144 |
| 32 | 5/9 | 4/14 | 2304 | **4608** |

The largest `Exc` in each window falls in a *different* class (`337 ≡ 1`, `1217 ≡ 2`). Hot rates
differ (`5/9` vs `4/14` at `n=32`) but the sample is 15 nonzero points across two `n`.
**`[MEASURED — no signal, underpowered]`**; per `methodology_measure_before_anomaly.md` this is not
claimed as structure and should not be quoted as one.

---

## 4. Status

| item | tag |
|---|---|
| identity `X_k² + 3(x_i−x_j)² = 4(e₁²−3e₂)`, `m = 6I`, shell = plane ∩ sphere = circle | **[THM, VERIFIED]** |
| `3h ≤ #{X : ∃Y, X²+3Y² = m}` | **[THM, VERIFIED]** all buckets, `N ≤ 140` |
| Theorem A: `h ≪ N^ε`, `R₃^{dist}([1,N]) ≪ N^{3+ε}` | **[THM]** |
| measured `R₃^{dist} = (2.13+o(1)) N³ log N` | **[MEASURED]** stable over `N = 20…140` |
| Conj:SA is the subgroup analogue of a theorem, asked one log sharper | **[THM]**-backed reading |
| mod-`p` shell size `= p − χ(−3)`, split iff `p ≡ 1 (3)` | **[THM, VERIFIED]** |
| shell never multiplicatively adapted (since `3 ∤ n`) | **[THM]** (recovers Prop 2) |
| **geometry/lattice attacks cannot prove Theorem H** | **[THM]** — `h_max` grows over `ℤ`, is 2 on windows |
| `p mod 3` explains hot primes | **[MEASURED — not confirmed]** |

**Script.**

```text
python3 experiments/energy_shell_ellipse.py            # all sections
python3 experiments/energy_shell_ellipse.py identity   # the identity, Z and mod p
python3 experiments/energy_shell_ellipse.py interval   # Theorem A census + log fit
python3 experiments/energy_shell_ellipse.py shell      # mod-p shell size
python3 experiments/energy_shell_ellipse.py mod3       # the untested dichotomy
```
