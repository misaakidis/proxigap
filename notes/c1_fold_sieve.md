# Fold sieve toward Conj:SA — formal lemmas + emp sharpening

*2026-07-24. Fork of `c1_chebotarev_exc.md` §8.2 proof attack. Parents:
`targetE_relative_norm_exact.md`, `rung_as_norm_divisibility.md`, `variance_of_excess.md`.
Scripts: `experiments/c1_fold_sieve.py`, `c1_chebotarev_oddpart.py`.*

---

## 0. Executive summary

Conj:SA at fixed `n=2^v` reduces to counting **char-0 Aut-reps** whose absolute norm
`N(α)=|Res(Φ_n,f_D)|` has odd part in the Conj window `[n²,4n²]` **and** satisfy the
**fold OK** condition (second power-sum automatic). Empirically:

| quantity | `n=16` (full) | `n=32` (full census) |
|---|---|---|
| `#Aut-reps` | 43 222 | 1 148 533 |
| monoprime `q∈[n²,4n²]` | 5 432 (12.6% of all) | 117 728 (10.25%) |
| **carrying-ready** (fold OK ∧ window) | **24** (0.055%) | **608** (0.053%) |
| `P(ready \| win mono)` | **0.44%** | **0.52%** |
| `both` in window with `q∤Nβ` | **5 408 / 5 408** | 117 120 / 117 504 |
| **`W_both`** | **0** | **384** (4 Norm types) |
| **`W_auto`** | **24** | **224** |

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

**Emp A″ (`n=32`, full census — `c1_wboth_census.py 5`).** `384/117 504`
window-`both` have `q|Nβ` (0.327%); all window-ready `both` are accounted for
by **4** square-linked Norm types at `q ∈ {1217,1249,1409,2113}` with
`q²|Nβ`. See `notes/c1_wboth_n32.md`.

**Emp A‴ (density vs naive).** Mean `1/q` over 23 window primes:
`0.000465`; aggregate rate `0.00327`; ratio **7.0×**. Per active prime:
`P(q|Nβ|both) ≈ 0.8–1.3%` vs `1/q ≈ 0.05–0.08%` (**10–20×**). Still
**≪ 1** and fold sieve rejects 99.48% of window mono; unconditional
`≪ 1/q` not yet established.

**Target [OPEN].** Prove: for `kind=both` and window monoprime `q`,

```text
P( q | N(β)  |  odd_part(Nα)=q, kind=both ) ≪ C/q
```

(hence `≪ 1/n²` since `q ≍ n²`). Naive independent-heuristic density is `1/q`;
emp at `n=32` gives ratio **~7×** mean `1/q` globally, **~10–20×** on the 4 active primes
— and conditioned on eligibility (`|Res|≥q`) the excess is **~45×**
(`c1_pi_newton_identity.md` §2h). The target needs the constant `C` (empirically `≲50`).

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

**Target [OPEN — load-bearing for Conj:SA on this route].**

```text
W(n) := #{window-ready Aut-reps} ≪ n
```

Emp: `W(16)=24`, `W(32)=608` full census (`W_auto=224`, `W_both=384`). If proved with
`max_{p hot} K(p) ≪ n` (orbit mass per hot prime), then
`Exc(p) = c · n · K(p) ≪ n³` since `c ∈ {9/8, 9/4}` [EMP §8.1].

> **`[CORRECTION 2026-07-26]`** — `W(n)/n ∈ {1.5, 19, ≥16}` at `n=16,32,64` is
> **`Θ(n)` scaling with constant ≈16–19**, not a refutation of `≪ n` (the `n=16` dip is the
> ceiling artifact `W_both(16)=0`; see `c1_pi_newton_identity.md` §2f/§2l). The safer
> load-bearing reduction is the **per-prime** form in §9 / `PROOF_PATH_conj_SA.md`:
> `T = O(n)` Aut-orbits of `(Σ,Σ²)`-collisions (`c1_T_orbit_structure.md`).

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

### 4.3 `n=32` full census (1 148 533 reps)

| quantity | value |
|---|---|
| `P(win mono)` | 10.25% |
| `P(ready \| win mono)` | 0.516% |
| `P(ready \| all)` | 5.29×10⁻⁴ |
| `W_auto` / `W_both` / `W` | 224 / 384 / 608 |
| window-`both` with `q∥Nβ` | 384 / 117 504 = 0.327% |
| active `q` with any `q∥Nβ` | 4 / 23 window primes |

Full tables: `notes/c1_wboth_n32.md`.

---

## 5. Proof chain to Conj:SA

```text
Conj:SA: Exc(p) ≤ C·n³  for p ≡ 1 (mod n), p ∈ [n²,4n²]
```

**Proposition (conditional).** If

1. `W(n) ≪ n`  (window-ready Aut-reps), and
2. `max_{p hot} Σ_{α: p|N(α)} |Orb(α)| ≪ n`  (orbit mass per hot prime),

then `Exc(p) ≪ n³` since `Exc = c·n·K` with `c ∈ {9/8, 9/4}` bounded [EMP].

> **Forward pointer (2026-07-26).** Item (1) is the global route; measured `W=Θ(n)` with
> constant ≈16–19, so the *shape* is fine and only the constant is open. The cleaner
> equivalent obligation is **`T = O(n)`** on Aut-orbits of `(Σ,Σ²)`-collisions — see §9 and
> `notes/c1_T_orbit_structure.md` / `PROOF_PATH_conj_SA.md` §4c.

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
| `n=16`: 0/5408 window-`both` have `q|Nβ` | **size artifact** (one slot under `6^{n/4}`; 1.5% of reps clear `|Res|≥q`) — **not** a strongest input | [EMP, demoted 2026-07-26] |
| `P(ready\|win mono) ≈ 0.0044` | ~230× compression | [EMP] |
| `P(ready\|all) ≈ 5.5×10⁻⁴` stable `n=16,32` | annealed tail rate | [EMP] |
| Hot detector exact at `n=16` | TP=2, FP=0 | [EMP] §7 |
| `W(n) ≪ n` | **Θ(n) with const ≈16–19** (not refuted); prefer per-prime `T=O(n)` (§9, `c1_T_orbit_structure.md`) | [OPEN / re-routed] |
| `q|Nβ` density `≪ 1/q` | measured **7× / 45×** excess; target is `≪ C/q` | [OPEN] |

**Net:** Conj:SA is **closer in formulation** — the load-bearing obstruction is
isolated to **`W(n)`** and **`q|Nβ`** on the `both` tail — but **no unconditional
inequality** is proved yet. The fold sieve is the correct engine (not Soft Wick).

---

## 7. Blockers / next

1. **Prove `W_auto(n) ≪ n`** — Lemma F §4.2; `V_auto2={n/2}` [THM];
   fold depth-`m` selector (`base(m)+R_m`; detector fixed; ★'=NC+L
   **[THM on Aut-rep 3+3]** — L proved for opp2; F4 closed on that locus —
   `c1_automatic_norms.md` §4.2.3). Emp `#P`: 2, 7, **3**. **F5♯-Wb [THM]**
   = Wna+Wa; **F5♯-Wna [THM]** (non-anti `N∈{1}∪[2^{n/4}+1,∞)` via `B=π₀θ`;
   n≥64 ⇒ window empty); **F5♯-Wa [THM]** (antipodal fiber `≤2` via
   κ-descent + S₀ two 3-sparse orbits; n≥128 escape); δ_∞≤4 [THM];
   `#μ=O(n²)` [THM]; `|Q|∈{0,7,1,0}` at 16/32/64/128.
   **Fold-half of F7 [THM]**. Remainder §4.2.7: Fermat auto2 escape [THM];
   reciprocal units + Aut-canon n≥128 [THM]; anti-reciprocal `|N|` square
   [THM]; 337-class `P_𝒫₂ ⊆ Q ∪ {337}` [EMP/local THM ≤64; N(μ) tower].
   Script: `c1_f7_remainder.py`. Full `#P≪n` **[THM with E={337}]**,
   modulo thin n≥128 new-μ residual. **Next cut:** orbit mass / `K≪n²` /
   `W_both` / Lemma I.
2. **Prove `q|Nβ` sparsity** for window `both` — n=16 zero; n=32 four
   packages; n=64 carrying `W_both≥832` on 3 primes (all equality).
3. **Square-linked pattern** — prove Ker(Norm) classification.
4. **n=64** — carrying GT done (`c1_n64_carrying_census.py`); full Aut-rep
   optional (`W≥1024`, `W/n≥16`).
5. **Orbit mass bound** — window-ready types have `|Orb| ≤ n` (emp OK).
6. **Formal link** `K_class` vs `K_orb` — constant `{9/8,9/4}` already bounded.

---

## 8. Automatic kinds = the `n=16` engine of `W(n)` [EMP → structure]

Script: `experiments/c1_automatic_kinds.py`.

At `n=16`, **every** window-ready type is `auto2` or `fold_char0`
(`W_both(16)=0`). These kinds are tiny and algebraically rigid:

| kind | #Aut-reps | #distinct `|N|` | #distinct odd | `odd=1` | `W` (window-ready) |
|---|---|---|---|---|---|
| `auto2` | 432 | **12** | 8 | 380 | **8** (all `q=257`, `|N|=2^8·257`) |
| `fold_char0` | 364 | **10** | 7 | 219 | **16** (all `q=337`, `|N|=2^5·337`) |

So `W(16)=W_auto(16)=24` comes from **exactly two** Norm types, each an
Aut-orbit of size 8 / 16.

**Structural observations [EMP].**

1. **Pure ±1 antipodal** (`f = δ_e − δ_{e+n/2}`): 196 of 432 `auto2`; all have
   `odd_part=1` (`N=2^a`). Never window-ready.
2. **Window `auto2` at 257:** all 8 reps are Aut-images of
   `f = 2(δ_0−δ_8)+(δ_1−δ_9)` i.e. `α = 2(1−ζ^8)+(ζ−ζ^9) = 4+2ζ = 2(2+ζ)`,
   with `|N|=2^8·257` and `257=2^8+1`.
3. **Window `fold_char0` at 337:** all 16 reps share one `|N|=2^5·337`;
   5-sparse digit vectors, one Aut-orbit.
4. **Few Norms total:** `auto2∪fold_char0` realizes ≤22 distinct absolute norms
   at `n=16` — not a continuous family.

**Lemma F (target).** The set
`{ |N(α)| : α Aut-rep, kind ∈ {auto2, fold_char0} }`
has size `≪ n` (or even `≪ v^{O(1)}`), and each value is `2^a · m` with
`m` a product of Fermat / cyclotomic primes of controlled height. Then

```text
W_auto(n) ≤ (#Norm types with odd prime factor in [n²,4n²]) · (max Aut-orbit)
         ≪ n
```

almost formally once the Norm list is classified.

**Classification (2026-07-24).** At `n=16`, all **22** distinct `|N|` are closed-form
matched; see `notes/c1_automatic_norms.md`. Key [THM]: antipodal `auto2` reps satisfy
`|N(α)| = 2^{n/2}·|N(β)|` with 3-sparse `β ∈ ℤ[ζ_{n/2}]`. Window-ready:
`2^8·257 = 2^8·N(2+ζ)` and `2^5·337` only.

**n=32 sample (15k):** `auto2+fold_char0` ≈ 0.25% of reps; window-ready
automatic hits include `1217`, `2273` with `|N|=2^{10}·1217`, `2^9·2273` —
same monoprime package shape. Distinct `|N|` among automatic in-sample: 18.

**Split of the `W(n)` problem.**

```text
W(n) = W_auto(n) + W_both(n)
```

- `W_auto`: classify O(1)–poly many Norms of automatic kinds (§9) — **best
  attack on the n=16 phenomenon**.
- `W_both`: fold sieve `q|Nβ` (§2.1) — vacuous at n=16; **`W_both(32)=384`**
  from 4 square-linked types (`notes/c1_wboth_n32.md`).

---

## 9. W_both branch [EMP — n=32 full]

Script: `experiments/c1_wboth_census.py`.

At `n=32`, **`W_both(32)=384`** = 128+64+64+128 from four Aut-orbits (size 16)
at `q ∈ {1217,1249,1409,2113}`. Each satisfies **`|Nβ| = |Nα|²`**
(`notes/c1_square_link.md`), hence `q²|Nβ` with monoprime `Nα`.

| `q` | `\|Nα\|` | `\|Nβ\| = \|Nα\|²` | `#ready` | hot collision? |
|---|---|---|---|---|
| 1217 | `2²·1217` | `2⁴·1217²` | 128 | yes |
| 1249 | `2²·1249` | `2⁴·1249²` | 64 | no |
| 1409 | `2·1409` | `2²·1409²` | 64 | no |
| 2113 | `2³·2113` | `2⁶·2113²` | 128 | yes |

**Fold compression unchanged:** `P(ready|win mono) ≈ 0.52%` matches n=16;
`W_both` adds carrying-ready mass but does not inflate the sieve factor.

**Conditional chain note:** use per-prime orbit mass `≪ n²` (emp OK:
`Exc≪n³` on all hot `p`), not global `W(n)≪n` (`W(32)/n=19`).

Full census: `notes/c1_wboth_n32.md`. Square identity: `notes/c1_square_link.md`.

---

## 10. Status

| item | tag |
|---|---|
| fold OK trichotomy (`auto2` / `fold_char0` / `both∧q|Nβ`) | [THM/DEF] §1 |
| fold sieve ~230× on window mono | [EMP] §4 |
| `n=16` exact `both` rejection | [EMP] §4.2 |
| `W(n) ≪ n` ⇒ Conj:SA (conditional) | [COND] §5 |
| automatic kinds: ≤12 Norms, `W_auto` from 2 types | [EMP] §8 |
| **`n=16` automatic Norm list (22 values) classified** | **[THM/EMP] `c1_automatic_norms.md`** |
| **n=32 `W_auto` closed forms (7/7)** | **[THM/EMP]** `c1_automatic_norms.md` §3 |
| **n=32 sparse `v₂∈{9,10}` = `W_auto` exactly** | **[EMP]** `c1_automatic_norms.md` §3.3 |
| **n=64 carrying GT: `W_auto≥192`, `W_both≥832`, `V={24,32}`** | **[EMP]** `c1_automatic_norms.md` §3.5 |
| Lemma F general (`W_auto≪n`, `#P≪n`) | [OPEN] §4.2 (`V` revised shallow/deep) |
| `W_both(32)=384`, 4 types with `|Nβ|=|Nα|²` | [EMP] §9, `c1_square_link.md` |
| **Thm H: `|Nβ|=M_{n/2}(α)²` always** | **[THM]** `c1_square_link.md` §6 |
| fold OK ⟺ `|Nα|=M_{n/2}(α)` | [EMP] window; Lemma G′ [OPEN] |
| fold OK ⟺ `|Norm(N_rel)|=|Norm(α_η)|` (Ker Norm) | **[THM]** `c1_square_link.md` §7 |
| equality common (5–16%); window cut rare | [EMP] §7 |
| **n=16 equality closed forms (14/14)** | **[THM/EMP]** `c1_equality_norms.md` |
| **n=32 window-both closed forms (4/4)** | **[THM/EMP]** `c1_wboth_n32.md` §1.1 |
| **sparse low-`v₂` 22→4 exact packages** | **[EMP]** `c1_wboth_n32.md` §6 |
| **equality lift def; 4 W_both yes / lore no** | **[DEF/EMP]** `c1_equality_norms.md` §6 |
| Conj I₂ (`α_η` carries `q` ⟺ lift) | [CONJ] Lemma I attack |
| Lemma I (equality Norm list / window) | [OPEN] general bound; attack §6.4 |
| unconditional fold-sieve inequality | [OPEN] |

See also `c1_chebotarev_exc.md` §§7–8; menu `c1_inspiration_menu.md` §1.
