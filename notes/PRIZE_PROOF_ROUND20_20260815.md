# THE PRIZE, RIGOROUSLY — ROUND 20: classify, don't estimate — the locator dynamics
**2026-08-15.** Executing Round 19's registration: every estimate-based method is closed, so the
only route left is exact classification. This round produces the classification's natural
coordinates, and names the obstruction in them.

> **The prize is not proved.** Three exact characterisations, all verified: the key equation is a
> **Padé condition** (T2); the divisor set is the **ν-fold preimage of a single point under an
> explicit quadratic map** (T3, `S(Λ) = Λ_e² − XΛ_o²`, `S^ν(Λ) = ±(X−1)^t`); and the tower-aligned
> sector is exactly **`{Λ_o = 0}`**. In these coordinates the safe half reads:
>
> > *a codimension-`σ` linear subspace meets the `ν`-fold preimage of a point under a quadratic map
> > in at most `2^{127}` fibres* — **an unlikely-intersection statement**, which is where the
> > season's barrier 5 (no Manin–Mumford over `𝔽̄_q`) bites, now derived rather than asserted.
>
> Also this round: the mechanism model is **completed** — the last small-cell anomaly is the
> localized sector `B ≤ t+1` (Theorem X), measured at exactly `7 = t+1`.

`HANDOFF.md` untouched per instruction.

---

## 1. Theorem T1 — the `σ = 2` bad locus is a rank-4 quadric

At surplus `σ` the key-equation map is `Ψ(Λ) = (a(Λ), b(Λ)) ∈ 𝔽^σ ⊕ 𝔽^σ`, linear in `Λ`, and a
slope is bad iff `rank[a;b] = 1`. At `σ = 2` that is the **single** equation

> `D(Λ) := a₁(Λ)b₂(Λ) − a₂(Λ)b₁(Λ) = 0`,

a quadratic form which is the pullback of the `2×2` determinant along `Λ ↦ (a₁,a₂,b₁,b₂)`, hence
of **rank ≤ 4** — the Segre/Klein quadric, whose rank-1 cone is ruled by the `q+1` planes
`{αa + βb = 0}`. So `B(σ=2) = #{γ : K_γ ∩ Div_t ≠ ∅}` with `K_γ` of codimension 2. The general `σ`
is the same picture with `K_γ` of codimension `σ`: **the whole problem is one pencil of subspaces
against one fixed set `Div_t`.**

## 2. Theorem T2 — the key equation is a Padé condition

> **Theorem T2.** With `w_γ := u + γv ∈ 𝔽[X]/X^L` the syndrome series of the slope, `γ` is bad iff
> > `Λ·w_γ ≡ ω (mod X^L)` for some `deg ω < t`, `Λ ∈ Div_t(X^n−1)`,
>
> i.e. iff **`w_γ` admits a `(t−1, t)` Padé approximant whose denominator splits over `μ_n`**.
> Equivalently `w_γ ≡ ω/Λ`: the syndrome is a rational function with a *totally split* denominator.

**Verified**: at `q=97, n=16, k=4, σ=3, t=9, L=12`, both bad slopes of a random pair give
`[X^9,X^{10},X^{11}](Λ·w) = [0,0,0]` exactly.

This is the cleanest statement the programme has reached: the entire safe half is *"for how many
points of a line in the space of power series does the Padé denominator split over `μ_n`?"*.
Genericity says the denominator of a random series is irreducible-ish; the prize says the line
cannot hit the split locus more than `2^{127}` times.

## 3. Theorem T3 — the fold acts on locators by a quadratic map, and `Div_t` is a preimage

> **Theorem T3.** Write `Λ(X) = Λ_e(X²) + X·Λ_o(X²)` and define
> > **`S(Λ) := Λ_e(X)² − X·Λ_o(X)²`.**
>
> Then for `Λ_U = ∏_{x∈U}(X−x)`:
> > **`S(Λ_U) = (−1)^{|U|} ∏_{x∈U}(X − x²) = (−1)^{|U|}Λ_{U²}`**,
>
> because `S(Λ) = Λ(√X)Λ(−√X)`. Hence, with `n = 2^ν`,
> > **`Div_t = { Λ monic of degree t : S^ν(Λ) = ±(X−1)^t }`** —
>
> the divisor set is the **`ν`-fold preimage of a single point under an explicit quadratic map**.
> Moreover **`Λ` is tower-aligned at level 2 ⟺ `Λ_o = 0`**, so the aligned sector of Rounds 17–18 is
> exactly the vanishing of the odd half, and `S` restricted to it is plain squaring.

**Verified** at `q=97, n=16` (`ν=4`): one fold matches `(−1)^t∏(X−x²)` at `t = 3, 5, 8`, the `ν`-th
iterate equals `±(X−1)^t` in every case, and unions of antipodal pairs give `Λ_o = 0` exactly.

> **Corollary (the shape of the obstruction).** In these coordinates the safe half is:
> *a codimension-`σ` linear subspace `K_γ`, moving in a pencil, meets `S^{−ν}(pt)` in at most
> `2^{127}` distinct fibres.* Linear sections of the preimage of a point under an iterated
> quadratic map is an **unlikely-intersection** problem; over `𝔽̄_q` the Manin–Mumford-type input
> that would control it does not exist (season barrier 5). Round 19 showed no estimate can work;
> T3 shows what the classification would have to be *about*.

## 4. The mechanism model, completed

The completed-model sweep (fibre seeds now in the search; `notes/data_prize_round17_P2.txt`):

| `σ` | `t` | floor | model (term) | measured `q=97 / 113 / 193` | meas/model |
|---|---|---|---|---|---|
| 1 | 11 | 4368 | 4368 (entropy) | 98 / 114 / 194 `= q+1` | saturates |
| 2 | 10 | 82.6 | 82.6 (entropy) | 84 / 87 / 87 | 1.02–1.55 |
| 3 | 9 | 1.22 | 16 (fibre, `m=8`) | 24 / 23 / 23 | 1.44–1.50 |
| 4 | 8 | 0.014 | 16 (fibre) | 18 / 17 | 1.06–1.12 |
| 5 | 7 | 1.3e-4 | 16 (fibre) | 16 / 15 | 0.94–1.00 |
| 6 | 6 | 9.3e-7 | 0.041 (partial) | **7 / 7** | **170–198×** |

The `σ = 6` row is not a new mechanism: `t+1 = 7` exactly, and it is the **localized sector** —
the season's Theorem X (`witness-union ≤ n−k ⟹ B ≤ t+1`). Adding it, the model is

> **`MaxB(σ) ≈ max{ entropy, quotient, fibre, partial pullback, t+1 }`**

and at the prize the last term is `≤ 2^{20}` — harmless, like the fibre (`2^{22.8}`) and the
partial (`q`-suppressed) terms. **Only the quotient term ever binds**, which is why the corrected
thresholds are what they are. With all five terms the small-cell model tracks the measurement to
within `1.0–1.55×` at every surplus and all three primes.


### 4b. The binding rate, checked (added after the sweep completed)

The rate-1/2 arm (`n=16, k=8`, `q = 97 / 193`) finished after this note was first written.
`notes/data_prize_round17_P2_rate_half.txt`:

| `σ` | `t` | floor | quotient | **`t+1`** | measured `97 / 193` | model incl. `t+1` | ratio |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 1.14e4 | — | 8 | 98 / 194 `= q+1` | capped at `q+1` | saturates |
| 2 | 6 | 82.6 | 56 | 7 | 81 / 72 | 82.6 / 56 | 0.98 / 1.29 |
| 3 | 5 | 0.46 | 4 | **6** | 10 / 8 | 6 | 1.67 / 1.33 |
| 4 | 4 | 0.002 | 4 | **5** | 5 / 4 | 5 | 1.00 / 0.80 |
| 5 | 3 | 6e-6 | 0.0009 | **4** | 4 / 4 | 4 | **1.00** |
| 6 | 2 | 1e-8 | 0.0009 | **3** | 3 / 3 | 3 | **1.00** |
| 7 | 1 | 2e-11 | — | **2** | 2 / 2 | 2 | **1.00** |

**Instrument correction.** The sweep script's model function omitted the localized term `t+1` and
the trivial cap `B ≤ q+1`, so its printed ratios at `σ = 5,6,7` read `4.7×10³`, `3.5×10³`,
`2×10⁹` — an artifact, not a finding. With the fifth term restored the localized sector accounts
for `σ = 4,5,6,7` **exactly** (`5,4,3,2` predicted and measured at `q=97`), and the model tracks
the binding rate to `0.80–1.67×`, comparable to the `1.0–1.55×` at rate 1/4. The one soft row is
`σ=3` (`6` predicted, `10` measured, a factor `1.67`) — a constant-factor gap, not a new
mechanism, and far below the hundreds of bits separating the terms at prize scale.

## 5. What is proved, and what is not

**Proved this round:** T1 (the `σ=2` determinantal form), T2 (Padé), T3 (the locator fold, the
preimage description of `Div_t`, and `aligned ⟺ Λ_o = 0`), and the completion of the mechanism
model with its fifth term.

**Not proved: the prize.** The generic sector is now stated in its final coordinates and is an
unlikely-intersection problem. No route to it is registered as open with a method attached — Round
19 closed the estimate-based class, and T3 identifies the classification-based class as requiring
input that does not exist over `𝔽̄_q`.

## 6. Round 21 registration

1. **The `Λ_o` filtration.** `S` is quadratic and `aligned = {Λ_o = 0}`; define the defect
   `d(Λ) := deg gcd(Λ_o, Λ_e)` or the number of folds before the odd part dies. Does `B` decompose
   along this filtration — i.e. is there a bound `B ≤ Σ_d (number of bad slopes with defect d)`
   with each level bounded by the tower theorem? *Kill criterion:* if the defect does not drop
   under `S`, no induction exists and the filtration is decoration.
2. **Padé genericity.** T2 makes the target: *how many points of a line in `𝔽[[X]]/X^L` have a
   totally-split Padé denominator?* For a **random** line this is `qμ` by the entropy count; the
   open half is the worst case. Any result on split denominators of Padé approximants transfers
   directly.
3. **Do not re-attempt** (Rounds 15, 18, 19): LP/weight enumerators; moments/union bounds over
   lines; pairwise/Johnson/gcd counting; Fourier/equidistribution over `Div_t`.

## 7. Fences

T1 is a definition plus a rank computation. T2 and T3 are complete proofs; T3's identity
`S(Λ) = Λ(√X)Λ(−√X)` is verified at three degrees and its `ν`-fold iterate at each, and `aligned
⟺ Λ_o = 0` is verified on antipodal-pair unions only (the converse direction is the elementary
statement that a polynomial in `X²` has zero odd part). The §4 table is a bounded adversarial
search at one cell family, three primes: the measured values are **lower** bounds on `max B`, so
"meas/model ≈ 1" is evidence of model adequacy, not proof of it; the `σ=6` identification with
`t+1` is exact but is a single row. The Corollary in §3 is a *statement of shape*, not a theorem
about the prize. **The prize is not proved.** `HANDOFF.md` untouched per instruction.
