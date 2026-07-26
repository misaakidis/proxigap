# H_dist via obstruction content — window necessity, finite check, open uniform bound

*2026-07-26. Continues `thmH_implies_conj_SA.md`. Establishes that H / H_dist need the
prize window, packages the remaining gate as an explicit integer `M_n`, and records the
computer-assisted closure of Conj:SA for all `n = 2^v ≤ 128`.*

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
M_n  :=  lcm{ odd_part(G_△) : G_△ > 1 }.
```

**Theorem (obstruction).** If three distinct-element 3-subsets of `μ_n ⊂ 𝔽_p` share an
`(e₁,e₂)`, then `p | M_n`.

*Proof.* Lift the three exponent triples to `ℤ/nℤ`. The embedding `ζ ↦ ω ∈ μ_n ⊂ 𝔽_p`
is a prime ideal `𝔭₀ | p` of residue degree 1. Equal power sums in `𝔽_p` mean
`𝔭₀ | Δ₁` and `𝔭₀ | Δ₂` for each of the three pairs, hence `p` divides each `G(pair)`,
hence `p | G_△ | M_n`. ∎

**Corollary.** H_dist in the window holds as soon as every odd prime divisor of `M_n` is
`< n²` (equivalently: `M_n` has no prime factor in `[n², ∞)` that is `≡ 1 (mod n)`).

---

## 3. Structure of `M_n` `[MEASURED]`

| `n` | odd primes dividing some `G_△` | `< n²`? | h≥3 primes found |
|---|---|---|---|
| 16 | `{17}` | yes | `{17}` |
| 32 | `{97}` (from all h≥3 buckets; random 20k partner-gcds only `{17,97}`) | yes | `{97}` |
| 64 | h≥3 primes `{193,257,449,577,1217,2689}` all `< 4096` | yes | same list |

For `n = 16`, a complete edge-triangle census gives: every `G_△` has odd part a power of
`17`, and `17 = n+1 < n²`. So H_dist holds for all `p ≥ 256` at `n = 16` (in fact for all
`p ≠ 17`).

Three-way gcd is essential: pairwise `G(A,B)` *does* admit large prime factors (the h=2
window primes). The third leg kills them.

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

**Lemma M (open).** For every `n = 2^v`, every odd prime divisor of `M_n` is `< n²`.

Given Lemma M, obstruction §2 yields H_dist for all `p ≥ n²`, hence Conj:SA with `C = 7`
for every `n` via `thmH_implies_conj_SA.md` §1.

Attack on Lemma M (not yet closed):

1. `G_△ | gcd(N(α),N(β),N(α+β))` with `α = Δ₁(A,B)`, `β = Δ₁(A,C)`.
2. `disc(ℚ(ζ_{2^v}))` is a power of `2`, so the odd part of a pairwise norm-gcd divides
   `N(𝔞)` for `𝔞 = gcd((α),(β))`.
3. Need: such `𝔞` cannot have an odd prime factor `≥ n²` when a third leg `G(B,C)` joins.

The measured pattern is that `G_△` is always a power of a single prime `kn+1` with
`k < n`. A classification of triangles with `G_△ > 1` (via G1 / Lam–Leung vanishing sums
on the linear dependence `α+β=α+β`) is the natural route.

---

## 6. Status

| item | tag |
|---|---|
| H_dist false without window (explicit counterexamples) | **[THM]** |
| product identity `P(φ) \| X^n−1` for `h`-collisions | **[THM]** |
| obstruction: h≥3 ⇒ `p \| M_n` | **[THM]** |
| `M_16` odd primes = `{17}` | **[THM]** complete census |
| H_dist + Conj:SA (`C=7`) for all window primes, `n ≤ 128` | **[THM]** computer-assisted |
| Lemma M (`P⁺(M_n) < n²` for all `n`) | **[OPEN]`** — single remaining gate for general `n` |
| H° ⇒ Conj:SA with `C=7` (any `n`) | **[THM]`** already banked |

**Scripts.**

```text
python3 experiments/verify_thmH_gcd.py
python3 experiments/verify_thmH_window.py          # all window primes, n≤128
python3 experiments/obstruction_M_n.py 16          # build M_n for small n
```
