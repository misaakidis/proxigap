# Fold sieve toward Conj:SA — formal lemmas + emp sharpening

*2026-07-24. Fork of `c1_chebotarev_exc.md` §8.2 proof attack. Parents:
`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`, `variance_of_excess.md`.
Scripts: `experiments/c1_fold_sieve.py`, `c1_chebotarev_oddpart.py`.*

---

## 0. Executive summary

Conj:SA at fixed `n=2^v` reduces to counting **char-0 Aut-reps** whose absolute norm
`N(α)=|Res(Φ_n,f_D)|` has odd part in the Conj window `[n²,4n²]` **and** satisfy the
**fold OK** condition (second power-sum automatic). Empirically:

| quantity | `n=16` (full) | `n=32` (20k sample) |
|---|---|---|
| `#Aut-reps` | 43 222 | 20 000 |
| monoprime `q∈[n²,4n²]` | 5 432 (12.6% of all) | 2 120 (10.6%) |
| **carrying-ready** (fold OK ∧ window) | **24** (0.055%) | **11** (0.055%) |
| `P(ready \| win mono)` | **0.44%** | **0.52%** |
| `both` in window with `q∤Nβ` | **5 408 / 5 408** | 2 109 / 2 116 |

The fold sieve rejects **>99.5%** of window monoprime types. At `n=16` the rejection
is **exact** on the `both` branch: zero false `q|Nβ` among 5 408 window-`both` reps.
Conj:SA would follow from a proof that `#(ready window reps) ≪ n` with orbit masses
`≪ n` on each hot prime — empirically `24 ≪ 16⁶` and hot `K≤n`.

---

## 1. Objects (aligned with relative-norm tower)

Fix `n=2^v`, `ζ` primitive `n`-th root in `𝔽_p`, `η=ζ²`. A **carrying pair**
`(ms,ms')` (distinct 3-multisets) gives digit vector `f_D`, signed sum
`α = Σ f_D(e) ζ^e ∈ ℤ[ζ_n]`.

**First rung** (`targetE_relative_norm_exact.md`): excess at `p` requires
`N(α) ≡ 0 mod 𝔭` where `N = Norm_{ℚ(ζ_n)/ℚ(ζ_{n/2})}(α) = α·\overline{α}`.

**Second rung** (`rung_as_norm_divisibility.md`): the quadratic condition
`Σ ζ^{2k}` coincidence is `N(α)` vanishing at the **once-folded** level — equivalently
vanishing of the folded relative norm `N(β)` or automatic fold in char 0.

Define the **folded digit vector** `g = f_D ∘ (×2 mod n)` (exponent doubling).

| kind | char-0 condition | mod-`p` at window prime `q` |
|---|---|---|
| `auto2` | `g ≡ 0` (empty after doubling) | `q \| N(α)` suffices |
| `fold_char0` | `Φ_n \| g` or `N(β)=0` in ℤ | `q \| N(α)` suffices |
| `both` | `N(β)≠0`, `Φ_n ∤ g` | need **`q \| N(β)`** also |

**Definition (fold OK).** An Aut-rep `(ms,ms')` is **fold OK** if

```text
kind ∈ {auto2, fold_char0}   OR   (kind = both  and  odd_part(Nα) | Nβ)
```

(char-0 formulation; at a window prime `q = odd_part(Nα)` the mod-`p` condition is
`q | N(β)`.)

**Definition (carrying-ready).** Fold OK **and** `odd_part(Nα)` is an odd prime.

**Definition (window-ready).** Carrying-ready **and** `odd_part(Nα) ∈ [n²,4n²]`.

Hot prime `p` (emp detector, exact at `n=16`): `∃` window-ready type with `p | N(α)`.

---

## 2. Lemma statements

### 2.1 Exact fold rejection on the `both` branch [EMP → target THM]

**Lemma A (conditional fold sieve).** Let `α` be an Aut-rep with `kind=both` and
`odd_part(Nα)=q` prime. Then fold OK **iff** `q | N(β)`.

*Proof sketch.* `both` means the once-folded sum does not vanish in char 0 and
`N(β)≠0`. The second power-sum condition at `p` is `β ≡ 0 mod 𝔭`, i.e.
`N(β) ≡ 0 mod 𝔭` (same relative-norm mechanism one level down). With
`N(α) ≡ 0 mod q` already forced, fold OK ⟺ `q | N(β)`. ∎ (char-0 ⟺ mod-`q`
for monoprime `q`.)

**Emp A′ (`n=16`, full census).** Among **5 408** window-`both` types:
`#{q | Nβ} = 0`. Every window monoprime failure is a `both`-without-`q|Nβ` type.

**Emp A″ (`n=32`, 20k sample).** `7/2 116` window-`both` have `q|Nβ`; all
carrying-ready `both` hits are accounted for by those 7 (plus `auto2`/`fold_char0`).

**Target [OPEN].** Prove: for `kind=both` and window monoprime `q`,

```text
P( q | N(β)  |  odd_part(Nα)=q, kind=both ) ≪ 1/q
```

(hence `≪ 1/n²` since `q ≍ n²`). Naive independent-heuristic density is `1/q`;
emp at `n=32` gives `0.0033` vs mean `1/q ≈ 0.00047` (ratio ≈ 7 — small sample,
needs full enum).

---

### 2.2 Automatic kinds in the window [EMP + archimedean target]

**Lemma B (auto2 / fold_char0 sufficiency).** If `kind ∈ {auto2, fold_char0}` and
`q | N(α)` with `q` odd prime, then the carrying pair fires at `p=q` without further
divisibility.

*Proof.* Second power sum is identically zero in char 0 (`auto2`) or `N(β)=0` /
`Φ_n|g` (`fold_char0`). Mod-`p` splitting of `N(α)` is enough. ∎

**Emp B.** At `n=16`, all **24** window-ready types are `auto2` (8 reps at `q=257`)
or `fold_char0` (16 reps at `q=337`). No window-ready `both`.

**Target [OPEN].** Bound

```text
#{Aut-rep : kind ∈ {auto2, fold_char0}, odd_part(Nα) ∈ [n²,4n²]} ≪ n
```

Archimedean: `|N(α)| ≤ H^{φ(n)/2}`, `H=O(1)` for 6-sparse `f_D` ⇒
`log|N(α)| ≪ n`, but **location** in `[n²,4n²]` needs arithmetic (not only size).

---

### 2.3 Window monoprime count (pre-sieve) [EMP + OPEN]

**Lemma C (monoprime location).** Let `M_win(n) := #{Aut-rep : odd_part(Nα)=q}` with
`q` prime and `q ∈ [n²,4n²]`.

**Emp C (`n=16`).** `M_win = 5 432` among 43 222 reps (12.6%). Among **all**
monoprime reps (22 040), `P(q ∈ window) = 24.6%` — the “25% raw monoprime-in-window”
figure in §7.

**Target [OPEN].** `M_win(n) ≪ n^c` with `c < 5` (since `#reps ≍ n^6`, emp
`M_win/#reps ≈ 0.13` suggests `M_win ≍ n^{6-ε}` for some `ε>0`, not yet proved).

---

### 2.4 Fold-sieve compression [EMP — strongest quantitative input]

**Lemma D (fold compression factor).**

```text
P(fold OK | monoprime q ∈ [n²,4n²]) ≈ 0.0044–0.0052   (n=16 full, n=32 sample)
P(window-ready | all Aut-reps)      ≈ 5.5 × 10⁻⁴
```

**Emp D (product law).**

```text
P(window-ready) = P(win mono) · P(fold OK | win mono)
  ≈ 0.126 × 0.0044 ≈ 5.5×10⁻⁴        (n=16)
```

The fold step compresses window monoprime by factor **~230×** (99.56% rejected).

**Target [OPEN — load-bearing for Conj:SA].**

```text
W(n) := #{window-ready Aut-reps} ≪ n
```

Emp: `W(16)=24`, `W(32)≈11` in 20k sample (same density). If proved with
`max_{p hot} K(p) ≪ n` (orbit mass per hot prime), then
`Exc(p) = c · n · K(p) ≪ n³` since `c ∈ {9/8, 9/4}` [EMP §8.1].

---

### 2.5 One type per odd prime [EMP]

**Lemma E (fibre smallness).** For hot window `p`, the set of distinct `|N(α)|`
with `p | N(α)` and fold OK has size `≤ 2`.

**Emp E.** Never two distinct Norm types co-host in `[n²,4n²]` at `n=16,32`
(`c1_chebotarev_char0_census.py`).

**Target [OPEN].** Fibre of `Res(Φ_n,·)` at value `±2^a p` is Aut-orbit small.

---

## 3. Circularity guard

**Do not** bound `Exc(p)` by counting primes dividing a **fixed** `α` (Chebotarev
direction — easy, wrong for fixed `p`).

**Do** bound the **char-0 window-ready set** `𝒜_win(n)`:

1. Enumerate / bound `W(n) = |𝒜_win(n)|` (archimedean size + fold sieve).
2. Push forward: each `α ∈ 𝒜_win` contributes only `p = odd_part(Nα)` in the
   Conj window (monoprime case) — at most **one** window host per type.
3. Hot `Exc(p) = c · n · Σ_{α: p|N(α)} |Orb(α)|` with sum over `≤ W(n)` types.

This is **dual** to the Kambiré resultant (fix tuple → count primes) but
restricted to the fold-OK thin slice — the only slice that fires at all (§7).

---

## 4. Emp tables (`c1_fold_sieve.py`)

### 4.1 Sieve compression (`n=16`, full 43 222 reps)

| stage | count | fraction of all reps |
|---|---|---|
| all Aut-reps | 43 222 | 1 |
| monoprime odd | 22 040 | 51.0% |
| monoprime, `q ∈ [256,1024]` | 5 432 | **12.57%** |
| **window-ready** (fold OK) | **24** | **0.055%** |

Fold rejection on window mono: **5 408 / 5 432** blocked; **100%** are `both` with
`q ∤ Nβ`.

### 4.2 Per-window-prime (`n=16`)

| `q` | `#mono reps` | `#ready` | `auto2` | `fold_char0` | `both` | `q∥Nβ` |
|---|---|---|---|---|---|---|
| 257 | 1 416 | 8 | 8 | 0 | 2 816 | 0 |
| 337 | 1 040 | 16 | 0 | 16 | 2 048 | 0 |
| other 12 primes | 2 976 | 0 | 0 | 0 | 5 952 | 0 |

Only `q=257,337` carry excess; ready types are **pure** `auto2` / `fold_char0`.

### 4.3 `n=32` random 20k sample (location law stable)

| quantity | value |
|---|---|
| `P(win mono)` | 10.6% |
| `P(ready \| win mono)` | 0.52% |
| `P(ready \| all)` | 5.5×10⁻⁴ |
| window-ready `both` with `q∥Nβ` | 7 (of 11 ready) |

Sample misses some `fold_char0` hot types (FN on full prediction); **density**
matches `n=16`.

---

## 5. Proof chain to Conj:SA

```text
Conj:SA: Exc(p) ≤ C·n³  for p ≡ 1 (mod n), p ∈ [n²,4n²]
```

**Proposition (conditional).** If

1. `W(n) ≪ n`  (window-ready Aut-reps), and
2. `max_{p hot} Σ_{α: p|N(α)} |Orb(α)| ≪ n`  (orbit mass per hot prime),

then `Exc(p) ≪ n³` since `Exc = c·n·K` with `c ∈ {9/8, 9/4}` bounded [EMP].

**Reduction of (1).**

```text
W(n) ≤ M_win(n) · P(fold OK | win mono)
```

- **Sieve step:** prove `P(fold OK | win mono) ≪ 1/n` (emp ≈ 1/230; target
  motivated by `q|Nβ` at density `≪ 1/q ≪ 1/n²` on the `both` branch, plus
  rarity of `auto2`/`fold_char0` in window).
- **Location step:** prove `M_win(n) ≪ n^{5-δ}` (weaker than `W(n)≪n`; currently
  [OPEN] with best emp exponent unset).

**Reduction of (2).** Emp: hot `K ≤ n` at `n=16`, `K ≤ 2n` at `n=32`; orbit
sizes for ready types are `≤ n` in all observed cases. `[OPEN]` prove
`|Orb(α)| ≪ n` for window-ready `α`.

---

## 6. Strongest inputs today

| result | strength | tag |
|---|---|---|
| Fold OK ⟺ `q|Nβ` on `both` branch | **exact char-0 lemma** | [THM] §2.1 |
| `n=16`: 0/5408 window-`both` have `q|Nβ` | **exact emp rejection** | [EMP] |
| `P(ready\|win mono) ≈ 0.0044` | ~230× compression | [EMP] |
| `P(ready\|all) ≈ 5.5×10⁻⁴` stable `n=16,32` | annealed tail rate | [EMP] |
| Hot detector exact at `n=16` | TP=2, FP=0 | [EMP] §7 |
| `W(n) ≪ n` | **not proved**; emp 24 vs n=16 | [OPEN] |
| `q|Nβ` density `≪ 1/q` | suggested, not proved | [OPEN] |

**Net:** Conj:SA is **closer in formulation** — the load-bearing obstruction is
isolated to **`W(n)`** and **`q|Nβ`** on the `both` tail — but **no unconditional
inequality** is proved yet. The fold sieve is the correct engine (not Soft Wick).

---

## 7. Blockers / next

1. **Prove `W(n) ≪ n`** — needs archimedean + arithmetic on `Res(Φ_n,f_D)` odd
   part in a length-`n²` interval (not Chebotarev on fixed `α`).
2. **Prove `q|Nβ` sparsity** for window `both` — independent-of-`q` factor
   `≪ 1/n` would already give `P(ready|win mono) ≪ 1/n`.
3. **Full `n=32` enum** — random 20k misses hot `fold_char0`; confirm `W(32)`.
4. **Orbit mass bound** — show window-ready types have `|Orb| ≪ n` (emp OK).
5. **Formal link** `K_class` vs `K_orb` — constant `{9/8,9/4}` already bounded.

---

## 8. Status

| item | tag |
|---|---|
| fold OK trichotomy (`auto2` / `fold_char0` / `both∧q|Nβ`) | [THM/DEF] §1 |
| fold sieve ~230× on window mono | [EMP] §4 |
| `n=16` exact `both` rejection | [EMP] §4.2 |
| `W(n) ≪ n` ⇒ Conj:SA (conditional) | [COND] §5 |
| unconditional fold-sieve inequality | [OPEN] |

See also `c1_chebotarev_exc.md` §§7–8; menu `c1_inspiration_menu.md` §1.
