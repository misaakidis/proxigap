# H_dist via obstruction content — window necessity, finite check, open uniform bound

*2026-07-26. Continues `thmH_implies_conj_SA.md`. Establishes that H / H_dist need the
prize window, packages the remaining gate as an explicit integer `M_n^◦` over
**pairwise-disjoint** triangles, and records the computer-assisted closure of Conj:SA
for all `n = 2^v ≤ 128`.*

---

## 0. Corrected statements

**Theorem H / H_dist require the window.** Without `p ≥ n²`, H_dist is **false**:

| `n` | `p` | `h_max` (distinct) | in window? |
|---|---|---|---|
| 16 | 17 | **3** | no (`p ≪ n²`) |
| 32 | 97 | **3** | no |
| 64 | 193 | **4** | no |
| 64 | 257, 449, 577, 1217, 2689 | ≥3 | no |

On every window prime `p ∈ [n², 4n²]`, `p ≡ 1 (mod n)`, measured `h_max = 2` for all
`n ≤ 128` (complete censuses; `c1_T_orbit_structure.md` §6, re-verified this session).

**Corrected Theorem H_dist.** For `n = 2^v`, primes `p ≡ 1 (mod n)` with
`p ≥ n²`, every `(e₁,e₂)` is realized by at most two distinct-element 3-subsets of `μ_n`.

(The doubleton half of H remains elementary and window-free: `thmH_implies_conj_SA.md` §2.)

**Fibres are disjoint.** Distinct realizing triples for a fixed `(e₁,e₂)` are pairwise
disjoint: they are distinct fibres of `φ(X) = X³ − e₁ X² + e₂ X`, hence share no root.
So every `h ≥ 3` configuration uses a pairwise-disjoint triangle. (`[THM]`, elementary;
also (G1) of `ghost_dichotomy.md`, via `k=2` rigidity.)

**Free constraint on `h ≥ 3`.** Among any three pairwise-colliding triples, **at most one is
antipodal-type** `{u,−u,s}` — apply (G2) of `ghost_dichotomy.md` to each pair. `[THM]`,
characteristic-free.

---

## 1. Product identity `[THM]`

If `h` distinct-element triples realize `(e₁,e₂)` with products `λ₁,…,λ_h`, write
`φ(X) = X³ − e₁ X² + e₂ X` and `P(Y) = ∏(Y − λ_i)`. Let `U` be the union of the
triples (`|U| = 3h`). Then

```text
P(φ(X))  =  ∏_{u ∈ U} (X − u)  (monic, degree 3h),
```

and since each cubic `T³ − e₁ T² + e₂ T − λ_i` divides `X^n − 1`,

```text
P(φ(X))  |  X^n − 1.
```

Equivalently: a degree-`3h` composition of this shape divides `X^n − 1`. H_dist is the
claim that no such divisor exists with `h ≥ 3` when `p ≥ n²`.

---

## 2. Obstruction content `[THM]`

The set of unordered 3-subsets of `ℤ/nℤ` is finite. For distinct 3-subsets `A,B` put

```text
Δ₁(A,B) = Σ_{a∈A} ζ^a − Σ_{b∈B} ζ^b ∈ ℤ[ζ_n],
Δ₂(A,B) = Σ_{a∈A} ζ^{2a} − Σ_{b∈B} ζ^{2b},
G(A,B)  = gcd( |N(Δ₁)|, |N(Δ₂)| )   (or |N(Δ₁)| if Δ₂ = 0 as an element).
```

Char-0 vacuity (`CharZeroVacuity` / Thm L): for distinct `A,B`, `(Δ₁,Δ₂) ≠ (0,0)`.

For a triangle `{A,B,C}` set `G_△ = gcd(G(A,B), G(A,C), G(B,C))`. Define

```text
M_n     :=  lcm{ odd_part(G_△) : G_△ > 1 }                         (all triangles)
M_n^◦   :=  lcm{ odd_part(G_△) : G_△ > 1, A,B,C pairwise disjoint }.
```

**Theorem (obstruction).** If three distinct-element 3-subsets of `μ_n ⊂ 𝔽_p` share an
`(e₁,e₂)`, then `p | M_n^◦` (hence also `p | M_n`).

*Proof.* Lift the three exponent triples to `ℤ/nℤ`. They are pairwise disjoint (§0).
The embedding `ζ ↦ ω ∈ μ_n ⊂ 𝔽_p` is a prime ideal `𝔭₀ | p` of residue degree 1.
Equal power sums in `𝔽_p` mean `𝔭₀ | Δ₁` and `𝔭₀ | Δ₂` for each of the three pairs,
hence `p` divides each `G(pair)`, hence `p | G_△ | M_n^◦`. ∎

**Corollary.** H_dist for all `p ≥ n²` holds as soon as every odd prime divisor of
`M_n^◦` is `< n²`.

---

## 3. Lemma M is false — Lemma M◦ is the gate `[THM]` / `[OPEN]`

**Lemma M (as previously stated) is FALSE.** At `n = 64`, the overlapping triangle
`{(0,1,2),(0,17,35),(2,16,34)}` has `odd(G_△)` divisible by `65537 ≥ n² = 4096`
(`experiments/verify_lemma_M_circ.py refute`). Pairwise `G` also admits many primes
`≥ n²` (window primes and larger: `7937, 4673, 65537, …`). Overlapping triangles can
carry those primes into `G_△` via mismatched Gal-embeddings (different `σ_k` killing
different edges). So the old sufficient condition “`P⁺(M_n) < n²`” fails as a route.

**Lemma M◦ (open).** For every `n = 2^v`, every odd prime divisor of `M_n^◦` is `< n²`.

This is the correct gate: obstruction §2 + M◦ ⇒ H_dist ⇒ Conj:SA with `C = 7`.

### 3.1 Structure of `M_n^◦` `[MEASURED]`

| `n` | odd primes of `M_n^◦` | `< n²`? | h≥3 primes |
|---|---|---|---|
| 16 | `{17}` (complete disjoint census, 4736 special △) | yes | `{17}` |
| 32 | `{17,97,193,257}` (seed census) | yes | `{97}` |
| 64 | `{193,257,…}` from h≥3; seed census of disjoint △ finds no prime `≥ 4096` | yes (so far) | `{193,257,449,577,1217,2689}` |

Large primes on a disjoint edge **do not survive** the third disjoint leg: exhaustive
checks of partners of `(0,1,2)` at `n=64` carrying `q ∈ {7937,4673,65537,…}` give
**zero** mutually-disjoint triangles with `q | G_△`.

Three-way gcd remains essential: pairwise `G(A,B)` admits large primes; the disjoint
third leg kills them for `M_n^◦`.

---

## 4. Computer-assisted H_dist + Conj:SA for `n ≤ 128` `[THM]`

**Theorem.** For every `n = 2^v` with `16 ≤ n ≤ 128` and every prime
`p ∈ [n², 4n²]` with `p ≡ 1 (mod n)`, one has `h_max ≤ 2`. Combined with the doubleton
half of H and `thmH_implies_conj_SA.md` §1,

```text
Exc(p)  ≤  6n³ + 9n² − 4n  ≤  7 n³.
```

*Proof.* Finite check: `experiments/verify_thmH_gcd.py` and the complete window censuses
banked in `c1_T_orbit_structure.md` / `excess_measure_fit.primes_in`. Number of window
primes: 15, 23, 49, 68 at `n = 16,32,64,128`. Zero exceptions. ∎

(The same check at `n = 256` on all 133 window primes is available from the Exc census
pipeline and gives `h_max = 2` on every tested hot prime; a full distinct-triple pass is
`O(n²)` per prime and is included in `verify_thmH_window.py`.)

---

## 5. What remains for general `n`

**Lemma M◦ (open).** `P⁺(M_n^◦) < n²` for all `n = 2^v`.

Attack (not yet closed):

1. Restrict to pairwise-disjoint triangles (forced by §0 for the obstruction).
2. Large edge-primes (`≥ n²`) never extend to a disjoint third leg carrying the same
   prime in `G_△` (`[MEASURED]` at `n=64`; needs proof).
3. For primes that do appear in `M_n^◦`, the pattern is `kn+1` with `k < n` (hence
   automatically `< n²`), or residue-degree `>1` primes still `< n²` (e.g. `17` at `n=32`).
4. Area minor: for h≥3 triangles, `v_p(N(area)) ≥ 3` and often `odd(N(area)) = p^3`
   (`[MEASURED]`); a house/valuation package that forces `p < n²` would close M◦ for
   the same-embedding part.

Do **not** resurrect unrestricted Lemma M.

---

## 6. Status

| item | tag |
|---|---|
| H_dist false without window (explicit counterexamples) | **[THM]** |
| product identity `P(φ) \| X^n−1` for `h`-collisions | **[THM]** |
| h≥3 fibres are pairwise disjoint | **[THM]** |
| obstruction: h≥3 ⇒ `p \| M_n^◦` | **[THM]** |
| Lemma M (`P⁺(M_n) < n²`) | **[FALSE]** — counterexample `65537 \| G_△` at `n=64` (overlapping) |
| `M_16^◦` odd primes = `{17}` | **[THM]** complete disjoint census |
| H_dist + Conj:SA (`C=7`) for all window primes, `n ≤ 128` | **[THM]** computer-assisted |
| Lemma M◦ (`P⁺(M_n^◦) < n²` for all `n`) | **[OPEN]** — single remaining gate for general `n` |
| H° ⇒ Conj:SA with `C = 7` (any `n`) | **[THM]** already banked |

**Scripts.**

```text
python3 experiments/verify_thmH_gcd.py
python3 experiments/verify_thmH_window.py          # all window primes, n≤128
python3 experiments/obstruction_M_n.py 16          # build M_n for small n
python3 experiments/verify_lemma_M_circ.py refute   # Lemma M counterexample
python3 experiments/verify_lemma_M_circ.py          # M◦ censuses
```
