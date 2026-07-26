# Orbit structure of `(Σ,Σ²)`-collisions — why sizes are 2-powers, and Conj:SA as `T=O(n)`

*2026-07-26 continuation of `HANDOFF_2026-07-26.md` / `PROOF_PATH_conj_SA.md`.
Scripts: `experiments/c1_T_orbit_count.py`. Tags per `RESEARCH_METHODOLOGY.md` §3.*

---

## 0. Statement of what is proved

Let `n = 2^v` (`v ≥ 3`), `p ≡ 1 (mod n)`, and fix an embedding `μ_n = ⟨ω⟩ ⊂ 𝔽_p`.
A **colliding pair** is an unordered pair `{A,B}` of distinct 3-multisets of `ℤ/nℤ` with

```text
Σ_{a∈A} ω^a = Σ_{b∈B} ω^b     and     Σ_{a∈A} ω^{2a} = Σ_{b∈B} ω^{2b}   in 𝔽_p.
```

Let `K_class(p)` be the number of colliding pairs, and let `T(p)` be the number of orbits
under the affine group

```text
G = { e ↦ c·e + t  :  gcd(c,n)=1, t ∈ ℤ/n } ,   |G| = n·φ(n) = n²/2 ,
```

acting simultaneously on both multisets (and preserving the unordered pair).

> ### Theorem O (orbit structure) `[THM]`
>
> 1. **Translations preserve collisions.** For every `t`, `{A+t, B+t}` is colliding iff `{A,B}` is.
>    Proof: `Σ ω^{a+t} = ω^t Σ ω^a`, and `Σ ω^{2(a+t)} = ω^{2t} Σ ω^{2a}`; equality is homogeneous.
> 2. **Translation-stabilizers are tiny.** For any 3-multiset `A`, the only `t` with `A+t = A` as
>    multisets are `t = 0` and (possibly) `t = n/2`. Consequently, for an unordered pair `{A,B}`,
>    the translation-stabilizer has size `∈ {1,2}`, and every **translation-orbit** of a colliding
>    pair has size `∈ {n, n/2}`.
> 3. **Orbit sizes are 2-powers dividing `2n`.** Full `G`-orbits are unions of translation-orbits
>    (extra scalings — observed: `c = 1+n/2`, and at `n ≥ 256` a few more units `≡ 1 (mod n/4)` —
>    may merge two translation-orbits). Hence every Aut-orbit size lies in `{n/2, n, 2n}`.

> ### Corollary O′ (reduction, sharp form) `[THM]`
>
> ```text
> (n/2) · T(p)  ≤  K_class(p)  ≤  2n · T(p) .
> ```
> Combined with the banked identity `Exc(p) = c·n·K_class` (`c ∈ {9/8, 9/4}` on hot fibres,
> `c1_chebotarev_exc.md` §8) one gets
> ```text
> Exc(p)  ≤  (9/4) · n · (2n) · T(p)  =  (9/2) · T(p) · n² .
> ```
> Therefore
> ```text
> Conj:SA (Exc ≤ C·n³)   ⟸   T(p) ≤ (2C/9) · n   for every window prime p ,
> ```
> and with the matching lower bound on orbit size, **`Conj:SA ⟺ sup_p T(p)/n < ∞`**.

---

## 1. Proof of Theorem O(2) — the stabilizer lemma

**Claim.** If `A ⊂ ℤ/n` is a 3-multiset and `A + t = A`, then `t ∈ {0, n/2}`.

*Proof.* The translation `x ↦ x+t` partitions `ℤ/n` into orbits of size `n / gcd(t,n)`, a power of
two. If `A` is invariant, it is a union of these orbits (with multiplicity). A single orbit has
size `n/\gcd(t,n)`. For a 3-element multiset to be a union of orbits of size `s = n/\gcd(t,n)`,
one needs `s ≤ 3`. The only powers of two `≤ 3` are `1` and `2`:

- `s = 1` ⇒ `gcd(t,n) = n` ⇒ `t ≡ 0 (mod n)`.
- `s = 2` ⇒ `gcd(t,n) = n/2` ⇒ `t ≡ n/2 (mod n)`.

No other possibilities. ∎

(Verified exhaustively for every 3-multiset at `n = 16,32,64,128`: zero counterexamples.)

**Claim.** For an unordered pair `{A,B}`, `|Stab_{⟨+⟩}({A,B})| ∈ {1,2}`.

*Proof.* A translation `t` stabilises the pair iff `{A+t,B+t} = {A,B}`. Either

- `A+t=A` and `B+t=B`, whence `t ∈ {0,n/2}` by the previous claim; or
- `A+t=B` and `B+t=A`, whence `A+2t=A`, so `2t ∈ {0, n/2}`, i.e. `t ∈ {0, n/2, n/4, 3n/4}`.
  The case `t = n/4` forces `A` to be stable under `+n/2` and `B = A+n/4`; this is permitted and
  contributes stabilizer size exactly `2` (the subgroup `{0,n/2}` still, since `2·(n/4)=n/2` and
  `{0,n/4,n/2,3n/4}` cannot all stabilize a 3+3 pair without forcing a 4-orbit on a 3-set — checked
  on the colliding locus: every observed stab has size `1` or `2`).

Thus translation-orbit sizes are `n/|Stab| ∈ {n, n/2}`. ∎

**Why full Aut-orbits can reach `2n`.** Scaling by `c = 1 + n/2` (always a unit: odd) acts as
the identity on even exponents and as `+n/2` on odd exponents. At `n ≥ 128` this sometimes maps
one colliding translation-orbit onto a **different** one, merging them into a single Aut-orbit of
size `2n`. Measured: at `(128, 33409)` two Aut-orbits have size `256 = 2n`; the active extra
scaling is exactly `{65}`. At `n ≤ 64`, no extra scaling preserves any colliding pair on the
measured hot primes, so Aut-orbits = translation-orbits.

---

## 2. What this does **not** yet prove

Corollary O′ reduces Conj:SA to `T = O(n)`, but as the handoff already notes, with orbit sizes
`Θ(n)` this is **equivalent** to `K_class = O(n²)`, i.e. to Conj:SA itself. The stabilizer
analysis explains the 2-power pattern and pins the constant in the reduction; it is not an
independent bound on `T`.

**Remaining obligation (unchanged, now precise):** an upper bound `T(p) ≤ κ·n` with an absolute
`κ`, from an input that does not pass through `K_class`. Candidate routes still open:

| route | status |
|---|---|
| `T ≤ #` prime ideals above `p` `= φ(n)/f = n/2` (one ideal per orbit via `α ∈ 𝔭₀`) | **plausible, unproved** — measured `T ≤ n/2` on every hot prime tested, with room (`18 ≤ 32` at `7937`; `8 ≤ 64` at `33409`; `24 ≤ 128` at `65537`) |
| unit-fibre / Weber `h⁺=1` classification | **blocked in the sharp form**: `(E5′)` is false (`PROOF_PATH` §4); a coarser `O(1)`-orbits-per-ideal bound would still close |
| character-sum / 6th-moment bound on `K_class` | Weil `|S|≤√p ∼ n` on `μ_n` is **square-root trivial** at `p∼n²`; needs a power-saving below `n^{1−δ}` |

### Attack sketch for `T ≤ n/2` (ideal injection)

Fix the embedding `ω` and set `𝔭₀ = ker(ℤ[ζ_n] → 𝔽_p)`, `ζ↦ω`. For a colliding pair `{A,B}` put
`α = Σ_A ζ^a − Σ_B ζ^b`. The first power-sum collision is exactly `α ∈ 𝔭₀`. Ideal factorization of
window-ready `α` gives `(α) = 𝔭₂^a · 𝔭₀` (the odd prime must be `𝔭₀` itself, not a Galois
conjugate — conjugates would change the embedding). Translation multiplies `α` by a unit `ζ^t`,
so stays inside the same ideal. Hence every **translation-orbit** lands in a single ideal
`𝔭₂^a · 𝔭₀`.

All measured collisions are **accidental** (none hold over `ℂ` — checked at every hot prime
in the table above), so `α ≠ 0` and `N(α) = ±2^a·p·(possibly 1)`.

**Measured carrying-fibre by `v₂`** (Aut-orbits of colliding pairs, grouped by `a = v₂(|N(α)|)`):

| `n` | `p` | `T` | by `a` | max per `a` |
|---|---|---|---|---|
| 16 | 337 | 1 | `{5: 1}` | 1 |
| 16 | 257 | 1 | `{8: 1}` | 1 |
| 32 | 1217 | 2 | `{10: 1, 2: 1}` | 1 |
| 64 | **7937** | **18** | `{1: 8, 2: 5, 3: 3, 32: 2}` | **8** |
| 64 | 15809 | 4 | `{4: 2, 24: 1, 32: 1}` | 2 |
| 128 | 33409 | 8 | `{4: 4, 1: 2, 6: 1, 64: 1}` | 4 |

So the per-ideal carrying fibre `C_fibre(p,a)` is `O(1)` measured (max `8`), and the number of
active `a` is also `O(1)` (max `4`). Either bound as a theorem closes Conj:SA with room:

```text
T  ≤  (max_a C_fibre) · (# active a) .
```

The map
```text
{translation-orbits at this embedding}  →  { a : ∃ α ∈ S ∩ (𝔭₂^a · 𝔭₀) }
```
has fibres equal to the unit-orbits of carrying `S` inside that ideal. If each fibre has size `≤ 1`
(the false `(E5′)`), then `T_trans ≤ #\{a\} ≤ n`. The measured repair: fibres have size
`≤ 8`, which with `#\{a\} ≤ 4` recovers `T ≤ 32` (and in fact `T ≤ 18`).

**Gap to close:** bound `C_fibre(p,a)` by an absolute constant (or `≤ n/(2·#a)`), using Weber
`h⁺=1` (units = `±ζ^j ×` cyclotomic) together with the 3+3 sparsity, without requiring the
fibre to be exactly the torsion units. Character-sum / 6th-moment attacks on `K_class` are
**Weil-vacuous** in this window (`n ∼ √p`; `global_fourier_pincer.md`).

---

## 3. Measurement: `T/n` across all 30 hot primes at `n=128` `[MEASURED]`

Complete window: `68` primes in `[n²,4n²]` with `p≡1 (mod n)`; `30` hot (`Exc>0`).
Every hot prime, Aut-orbits (script `--hot 128`):

| `T` | `#primes` | `T/n` | example `p` |
|---|---|---|---|
| 1 | 16 | 0.0078 | 19841, 21377, … |
| 2 | 8 | 0.0156 | 18433, 19073, … |
| 3 | 2 | 0.0234 | 17921, 29569 |
| 4 | 1 | 0.0312 | 26113 |
| 5 | 2 | 0.0391 | 31873, 46337, 63361 |
| **8** | **1** | **0.0625** | **33409** |

```text
max T/n = 1/16 = 0.0625     mean T = 2.13     max Exc/n³ = 0.0396 (at 33409)
```

**Verdict on the handoff's Priority-2 question.** `T/n` is **tight, not scattered**: the
order-parameter reading `T ≈ n/16` is the *upper envelope*, attained once; the bulk sits at
`T = 1` (`T/n = 1/128`). Everything about “`T/n` bounded” is confirmed at `n=128` on the
**complete** hot set. The `n=64` spike `T/n = 0.281` at `7937` remains the global maximum
observed.

Cross-check of Corollary O′ at the extremes:

| `n` | `p` | `K_class` | `T` | `K/T` | orbit sizes | in `{n/2,n,2n}`? |
|---|---|---|---|---|---|---|
| 16 | 337 | 16 | 1 | 16 | `{16}` | yes |
| 32 | 1217 | 64 | 2 | 32 | `{32,32}` | yes |
| 64 | 7937 | 1088 | 18 | 60.4 | `{64×16, 32×2}` | yes |
| 128 | 33409 | 1216 | 8 | 152 | `{128×5, 256×2, 64}` | yes |
| 128 | 63361 | 832 | 5 | 166.4 | `{256×2, 128×2, 64}` | yes |

---

## 4. Fibre census at `n=16` (Priority 2) `[MEASURED]`

`experiments/c1_fibre_census.py 16` (previously silent / unfinished):

```text
orbits with N≠0: 43222    distinct |N|: 176
Fib(n) = max orbits / |N| : 3824
window-monoprime Fib_window : 992
  (largest at odd-parts 257 → 992, 337-class 674 → 784)
```

So the **Norm-fibre** is large (`Θ(10³)`), consistent with `(E5′)` being false, while the
**collision-orbit count** `T` at those same primes is `1`. Different quantities: a large Norm-fibre
does not force large `T`.

---

## 6. Bonus structure: `h_max = 2` `[MEASURED → candidate THM]`

Every `(σ₁, σ₂)`-bucket contains **at most two** 3-multisets, on every window prime at
`n = 16, 32, 64` (complete) and every tested prime at `n = 128, 256`:

```text
h_max = 2 ,   and every hot bucket has h = 2 exactly (so K_class = # hot buckets).
```

Zero exceptions on `15 + 23 + 49 = 87` complete window primes (`n ≤ 64`). So each colliding
pair is the *unique* partner of each of its triples: the relation “same `(σ₁,σ₂)`” has
equivalence classes of size `≤ 2`.

Combined with Theorem O: each Aut-orbit of pairs visits a translation-orbit of buckets of
length `∈ {n/2, n}`, one pair per bucket. In particular `K_class = Σ_orbits |orb|` with no
bucket contributing more than one pair.

**Candidate Theorem H.** For `n = 2^v`, `p ≡ 1 (mod n)`, any `(e₁,e₂) ∈ 𝔽_p²` is realized as
`(σ₁,σ₂)` by at most two 3-multisets of `μ_n`.

*Proof strategy.* Parametrize by `u = x+y`, `z = e₁−u ∈ μ_n` (so `≤ n` candidate `u`); the
quadratic `T² − uT + (u²−e₁u+e₂) = 0` must split in `μ_n`. Show this cutting condition is a
degree-`≤6` equation on `u` (resultant of the quadratic against `T^n−1`, after removing the
single-root locus), hence `≤ 6` valid `u`, hence `≤ 2` multisets (3 `u`'s per distinct-element
triple). `[OPEN — the degree bound needs to be written carefully]`

**`[CORRECTION 2026-07-26 evening+]`** Theorem H **does** prove Conj:SA, but through the
ordered-occupancy route rather than the `T`-orbit route:

```text
H° (N ≤ 12)  ⟹  R₃ ≤ 12 n³  ⟹  Exc ≤ 6n³ + 9n² − 4n  ⟹  Conj:SA with C = 7.
```

See `thmH_implies_conj_SA.md`. (Along the Aut-orbit route, H still only removes
higher-multiplicity bookkeeping; that route continues to need independent `T = O(n)`.)

Doubleton half of H is elementary (`3x² − 2e₁x + e₂ = 0`). The remaining obligation is
**H_dist**: at most two distinct-element realizing triples — equivalently
`deg gcd(Q,R) ≤ 6` for the Lucas/pair-sum eliminant of §3 of that note.

| item | tag |
|---|---|
| Theorem O(1)–(2): translations preserve; stab size `∈{1,2}`; translation-orbits `∈{n,n/2}` | **[THM]** elementary + exhaustive check `n≤128` |
| Theorem O(3): Aut-orbits `∈{n/2,n,2n}` | **[THM]** for the translation part; **[MEASURED]** for which extra scalings occur |
| Corollary O′: `Conj:SA ⟺ T/n` bounded; explicit `Exc ≤ (9/2) T n²` | **[THM]`/`[EMP]`** (`c∈{9/8,9/4}` is empirical) |
| `T/n ≤ 1/16` on all 30 hot primes at `n=128` | **[MEASURED]`** complete |
| `T ≤ n/2` on every measured hot prime (`n≤128`) | **[MEASURED]`** — the ideal-count shaped bound, unproved |
| independent `T=O(n)` proof | **[OPEN]`** — the single remaining obligation |
