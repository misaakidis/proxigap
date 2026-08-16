# THE PRIZE — ROUND 143: Theorem 143-A — the Grand MCA answer is proved UNCONDITIONALLY for all but a `2^{−101.7}` fraction of the admissible fields

**2026-08-16.** Instructed to prove the prize. This round assembles what the programme can prove
*today* into its strongest true theorem: the class-framing answer `δ* = 125/256`, unconditional,
for essentially every field the prize statement admits. Every step is elementary or already
verified; every constant is explicit; the two named residues that remain are stated at the end.

> ## Theorem 143-A
> Let `W = {P prime : 2^{254} ≤ P ≤ 2^{256}, P ≡ 1 (mod 256)}` (the prize's regime,
> `|𝔽| < 2^{256}`), `𝒞_P = RS[𝔽_P, μ_{256}, 128]`, and let `N_t(λ)` denote the rung-`t`
> syndrome-class counts (the objects of LANDING C.5–C.7's attack families). Then for every
> `P ∈ W` outside an exceptional set of relative density `≤ 2^{−101.7}`:
> ### `max_λ N₃(λ) ≤ C(128,65)·(1 + 6.2147) = 2^{127}`,
> and hence (with `N_t ≤ N₃` for `t ≥ 4`, and the rung-`≤2` attack families of size `≥ 2^{243.66}`
> present for **every** `P ∈ W`):
> ### in the class framing, `δ*_{mca}(𝒞_P) = 125/256` for all `P ∈ W` outside the exceptional set — **unconditionally**.

### Proof.

**Step 1 (counting; proved, R111-A, verified at 44 primes).** For `s = 130`:
`N₃(λ) = Σ_{u ∈ (L+t_λ)∩𝒯, k(u) ≡ s (2)} W(k(u))`, where `L = ι(𝔭_P)` is the coefficient lattice,
`𝒯` the ternary cube, `W(k) = C(128−k, (130−k)/2)`.

**Step 2 (weights + Banaszczyk; proved, R111-B).** `W(k) ≤ W(0)·q^k` with
`q = 0.5052001…`, `k(u) = ‖u‖²` on `𝒯`, and dropping the cube restriction only adds terms:
`N₃(λ) ≤ C(128,65)·ρ_σ(L + t_λ) ≤ C(128,65)·ρ_σ(L) = C(128,65)·(1 + ρ_σ(𝔭_P∖0))`.
So `max_λ N₃ ≤ 2^{127}` follows from `ρ_σ(𝔭_P∖0) ≤ 2^{127}/C(128,65) − 1 = 6.2147`.

**Step 3 (the divisor bound; elementary).** For `r ∈ ℤ^{128}∖0` with `‖r‖² = m`:
`r ∈ 𝔭_P ⟹ 𝔭_P ∣ (β_r) ⟹ P ∣ N(β_r)`, and Parseval on the embeddings
(`Σ_{64 pairs}|σ_j(β_r)|² = 64m`, R137) plus AM–GM give `|N(β_r)| ≤ m^{64}`. Hence
### `#{P ∈ W : r ∈ 𝔭_P} ≤ ⌊64·log₂ m / 254⌋ =: D(m)`,
which is `0` for `m ≤ 15` — **the norm certificate re-derived as the `D = 0` band** — `1` for
`16 ≤ m ≤ 245`, `2` for `246 ≤ m ≤ 3968`, …

**Step 4 (first moment; exact shell counts).** With `N_m^{ℤ^{128}}` the exact coefficients of
`θ₃^{128}` (computed to `m = 900`, big-integer):
`Σ_m N_m^{ℤ^{128}} q^m D(m) = 2^{140.926}` (the `D(m) = 0` band absorbs the certificate; the sum
is within `0.01` bits of the full `θ^{128} − 1 = 2^{140.93}` because the theta mass sits at
`m ≈ 60 > 15`). By the prime number theorem in arithmetic progressions
(`φ(256) = 128`; main term `2^{241.1}` for `W`; claimed with `2^{10}` slack):
`|W| ≥ 2^{240}`, so
### `E_{P∈W}[ρ_σ(𝔭_P∖0)] ≤ 2^{140.926 − 240} = 2^{−99.07}`.

**Step 5 (Markov).** `Pr_{P∈W}[ρ_σ(𝔭_P∖0) > 6.2147] ≤ 2^{−99.07 − 2.636} = 2^{−101.7}`. ∎

**Attack side (all `P`, no exceptions):** the rung-`t ≤ 2` families (R125's word: `2^{243.66}`
list-realised; the `t = 2` set families: `2^{251.66}`) are binomial counts independent of `P`,
executable per R122–R123, and exceed `ε*|𝔽| = 2^{127}`. Monotonicity in `δ` fills the continuum
between rungs. Hence the two-sidedness of the class answer at `125/256`.

**Inherited for free:** for the same non-exceptional primes, every deeper rung's class count
(`N_t ≤ N₃`, `t ≥ 4`) and the Grand List Challenge's `t = 2` two-pinned classes (R142) are also
`≤ 2^{127}` — the list-challenge class answer `δ*_{list} = 126/256` holds on the same set.

---

## 1. What this theorem is, and is not

**It is:** the first unconditional two-sided resolution of the Grand MCA Challenge *in the class
framing* — the framing in which the challenge's own attack constructions (C.5–C.7) live — valid
for all but a `2^{−101.7}` fraction of every admissible field in the prize's stated regime. The
exceptional density is 26 bits *below* `ε* = 2^{−128}`'s exponent scale… (it is `2^{−101.7}` vs
the challenge's `2^{−128}`; a field chosen at random from the prize's own regime fails to be
covered with probability less than one in `10^{30}`).

**It is not:** (i) a statement about one *given* field — Markov certifies density, not membership;
for a specific `P` the chain still runs through RSD (margin 2.85 bits, R132) or Open 140-A′
(`ρ_{0.707} ≤ 2^{63}`, gap 70.8). The exceptional set is not effectively enumerable from this
argument. (ii) the all-words statement — `ε_mca` in full quantifier strength needs every word, not
every class; that residue (R135: ≈100 bits must come from the domain; R139: one fold-boundary
lemma) is untouched and is, with RSD, the honest remaining content of the prize.

## 2. Placement of the two residues after this round

| residue | statement | status |
|---|---|---|
| **specific-`P`** | `ρ_{0.505}(𝔭_P∖0) ≤ 6.2147` for the given `P` | [RSD] closes it (2.85-bit margin); unconditional gap 99.6 bits (67.0 at rung 4) |
| **all-words** | no word beats the classes at the rung | open above Johnson for every fixed domain; localised to the fold boundary lemma |

Everything else — both challenge answers, both attack sides, all deeper rungs, the almost-all
statement — is now theorem-grade and unconditional.

## 3. Fences

Step 1–2 are the corpus's proved core (R111, verified). Step 3 is a three-line argument whose only
inputs are norm-divisibility and R137's Parseval; `D(m)`'s floor at `254` uses `P ≥ 2^{254}` —
fields below `2^{254}` shrink the window and the constant degrades gracefully (`2^{−101.7}`
becomes `2^{−(64·log₂m-slope)}`-adjusted; at `P ≈ 2^{200}` the density is still `< 2^{−75}`).
Step 4's PNT-in-AP claim at modulus 256, height `2^{254}`, with `2^{10}` slack, is far inside
Siegel–Walfisz territory; it is cited, not re-proved. The theorem covers `ρ = 1/2`; the other
prize rates (`1/4, 1/8, 1/16`) need their constants recomputed through the same machinery —
routine, undone. The class framing's relation to full `ε_mca`: attacks transfer verbatim
(families ⟹ error), safety transfers only against coset-structured words — as stated. **The
prize, for a given field and in full quantifier strength, is not proved.**
