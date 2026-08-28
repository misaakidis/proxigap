# PRIZE ROUND 630 — **THE PER-PRIME SIDE, MADE QUANTITATIVE**: how the incumbent literature handles the prime (it doesn't — the positive proofs are prime-free, the capacity results *assume* TIV-freeness by randomising the domain, and only the attack papers meet the object, with a norm certificate for a prime they get to choose); and two unconditional thresholds for TIV — **`log₂p > (L/2)log₂L` ⟹ TIV-free** (essentially tight) and **`2^L > p` ⟹ a TIV exists** — with the deployed-prime table, the weight-15 partial result at `L = 128`, and the `2^{−37.6}` bad-prime density

**2026-08-28. The residue's first quantitative round.** R528 named TIV, translated it for the
lattice audience, and located it. This round asks the two questions that were never asked: *what
does the published safety literature actually do about the prime*, and *is any part of TIV-freeness
provable*. Both have clean answers, and the second is better than expected at low rank and worse
than hoped at high rank. Verification: `experiments/r630_tiv.py` (exhaustive at `N = 16`; identities
and tightness scans to `L = 32`). Nothing here touches the digital tower (R586–R629), which is
characteristic-free by construction.

---

## 1. What the literature does about the prime `[survey]`

Read against `refs/lit/`. Three distinct postures, and none of them is ours.

**(a) The positive proximity results are prime-free by construction.** [BCIKS20]'s engine is: form
the word `u₀ + Z·u₁` over `𝔽_q(Z)`, run Berlekamp–Welch or Guruswami–Sudan on it, push the
divisibility down with their *repaired* Polishchuk–Spielman lemma (Lemma 4.3 + App. D — the
Spielman-thesis version was flawed), Hensel-lift into `K̄[[X]]`, count degrees and multiplicities.
[BCHKS25]'s positive half, [Hab25], [GG25] are the same family. The field enters **only** as `q` in
the error denominator, and the domain `D ⊆ 𝔽_q` is *arbitrary* — smoothness is never used, because
it comes from FRI's need for an FFT domain, not from the coding theory ([BBHR18a] L2). A proof that
never looks at the domain's arithmetic cannot ask whether short relations hold among domain points.
So: **no TIV, no per-prime certificate, and none needed** — and [BCHKS25] Thm 1.9 is the field's own
statement of where that stops (any safety proof past Johnson *contains* a new list-decoding bound
for smooth-domain RS).

**(b) The capacity results assume TIV-freeness rather than prove it.** [BGM23]/[GZ23]/[AGL24] and
[GG25]'s random-domain MCA reach capacity by *randomising the evaluation points*. Genericity **is**
"no algebraic relation among the domain points" — our hypothesis, taken as an assumption. That is
exactly why they do not transfer to explicit domains.

**(c) Only the attack papers meet the object, and they certify a prime they choose.** [KKH26]
Remark 2 is TIV verbatim:

> if `R(g) = 0` in `𝔽_p` for a primitive root `g`, then `Ψ : ℤ[ζ_s] → 𝔽_p`, `ζ_s ↦ g` kills
> `R(ζ_s)`, hence `p | N_{ℚ(ζ_s)/ℚ}(R(ζ_s)) = ∏_{Φ_s(z)=0} R(z)`.

`R` is a difference of sum-polynomials — small integer coefficients, nonzero over `ℤ` — and the
question is whether it lands in `𝔭`. Same object, alphabet widened from `{−1,0,1}` to `[−2r, 2r]`;
and they need **no** TIV (ℤ-independence of roots of unity must survive reduction). Two certificates:
*(i)* the **norm-size** one (§2.1), `|N| ≤ (2r)^{φ(s)} ≤ s^{s/2}`, so any `p > s^{s/2}` works — at
the cost of `p` quasi-polynomial in `n`; *(ii)* the **bad-prime-counting** one (§2.3): count the
primes that could divide some resultant and show primes `≡ 1 (mod n)` in `[n^β, 2n^β]` outnumber
them (Dirichlet + Thorner–Zaman, `β > max\{τ+1, 12/5\}`), giving `p ≈ n^{2.4}`. **In both the prime is
selected, not given.** [BCHKS25] §7 has the same shape over prime fields (finite-field Waring +
Bombieri–Vinogradov), and §5 the char-2 analogue where the certificate is `Λ(W)`, the coefficient of
`X^{2^{b−1}}` in the subspace polynomial — the shelf's own reading being that **`Λ(W)` in char 2
plays exactly the role `e₁(S) = Σ_{α∈S}α` plays over prime fields.** That is the same
elementary-symmetric-function-of-a-subset map whose *injectivity* is TIV-freeness: **they need it
surjective, we need it injective.** R528's regime inversion, now against the actual attack papers.

**(d) The published home of our question says it is open.** [LL96]'s weight set `W_p(m)`: §1 states
in print there is **no viable conjecture** on its structure in characteristic `p`; every positive
result is a *large*-weight result (Thm 1.3 gives `[d+1,∞)` with `d = (p−1)/N ≈ 2^{248}` at prize
parameters, while we live at weight `≈ 29`); and Remark 2.7 says the one hypothesis under which the
weight set and the minimal sums *are* classified is `Φ_m` irreducible mod `p` — which smoothness
(`p ≡ 1 mod n`, total splitting) destroys. Keep the (A)/(B) trap in view: [DZ02] governs
`x ≡ 0 mod (ℓ)`, trivial at 2-power order; TIV is `x ≡ 0 mod 𝔭`.

## 2. The criterion `[P]`

`p ≡ 1 (mod N)` makes the residue degree 1, so with `g ∈ 𝔽_p^×` of order `N` and `L = φ(N) = N/2`:

> ### a TIV for `p` ⟺ `Σ_{i<L} c_i g^i ≡ 0 (mod p)` for some nonzero ternary `c` ⟺ `p \mid N(v)` for some nonzero ternary `v = Σ c_i ζ_N^i`.

*(`p | N(v)` forces some prime above `p` to divide `(v)`; and the ternary cube is Galois-stable —
`σ_j` permutes the power basis up to sign — so the answer does not depend on which prime above `p`.
That discharges the ledger's Galois-naturality item.)* Hence **`max_{v ternary ≠ 0}|N(v)| < p` ⟹
TIV-free**, since `N(v)` is a nonzero integer.

## 3. The bound, and it is essentially tight `[P; verified]`

> ### **Moment identity.** `Σ_{j odd} |v(ζ_N^j)|² = L·w`, `w = \mathrm{weight}(c)`.

*(Parseval at length `N` minus Parseval at length `L`, since `deg v < L`.)* AM–GM on the `L`
conjugates then gives

> ### `|N(v)| ≤ w^{L/2} ≤ L^{L/2}` — and therefore **`log₂ p > (L/2)·log₂L ⟹ TIV-free`, unconditionally.**

**Tightness.** The exact maxima are `3²` at `L = 4` and `7⁴` at `L = 8` (exhaustive, maximisers at
weight `L−1`); at `L = 16` a scan of weights `15, 16` gives `0.90·15⁸` (maximiser at weight `L`).
**The exponent is exact**, so no reformulation of this inequality improves the threshold by more
than a constant factor. Confirmed exhaustively at `N = 16`:
`max|N(v)| = 2401`, and every prime `≡ 1 (mod 16)` above `L^{L/2} = 4096` has TIV count `0`, while
`p = 17, 97, 193, 353, 577` have `2560, 512, 256, 256, 128` (the Fermat primes `257, 449` have none —
a separate accident).

## 4. The ceiling `[P]`

> ### **Pigeonhole.** If `2^L > p`, a TIV **exists**: two of the `2^L` binary vectors collide mod `p`, and their difference is a nonzero ternary kernel vector.

Unconditional, no structure used. So TIV-freeness *requires* `L ≤ log₂p`, and we have a provable
sandwich — forced below `L` bits, free above `(L/2)log₂L` bits — with the counting heuristic
`3^L/p` (crossing at `L·log₂3`) living in the gap.

## 5. The table `[P]`

| prime | `log₂p` | `L=16` | `L=32` | `L=64` | `L=128` |
|---|---|---|---|---|---|
| BabyBear / KoalaBear / M31 | 31 | open | **TIV forced** | forced | forced |
| Goldilocks `2^{64}−2^{32}+1` | 64.0 | **proved free** | open | **TIV forced** | forced |
| Stark252 | 251.0 | proved free | proved free | **proved free** | open |
| BN254 (Fr) | 253.6 | proved free | proved free | **proved free** | open |
| BLS12-381 (Fr) | 254.9 | proved free | proved free | **proved free** | open |

Thresholds: `L = 64` needs 192 bits, `L = 128` needs 448 bits.

Two readings worth stating. **At `L = 64` — a 128-point domain — the three large deployed primes are
unconditionally TIV-free**, by two lines and no conjecture. And **Goldilocks at `L = 64` provably has
a TIV** (`p < 2^{64} = 2^L`, and `v₂(p−1) = 32` so a 128-point domain exists) — we can prove one
exists and cannot exhibit it, which is R528 §2's NP/coNP asymmetry running in reverse, and a second
strike against sparse primes after R528 §6's `2·8^{21} − 4·8^{10} + 1 ≡ 0`.

## 6. `L = 128`: the partial result and two closed doors `[P] + [measured]`

At `p ≈ 2^{256}` the certificate needs 448 bits; the heuristic crossing is 203, so there is a 53-bit
heuristic margin and no proof. What *is* proved:

> ### weight-restricted: `(L/2)log₂w < 256` ⟹ **no TIV of weight `≤ 15`**.

R537's "effective floor `w ≈ 29`" is the same computation with the *typical* rather than worst-case
norm (`e^γ p^{2/L} = 1.78 × 16 = 28.5`) — so the rigorous certificate covers about half the
heuristically-excluded range, and the gap is weights `16…28`.

**Door 1 — beating AM–GM is a merit-factor problem, and it is off by an order of magnitude.** To
improve the bound one needs a lower bound on the flatness defect `Σ(|v(ζ^j)|² − w)²`, i.e. an *upper*
bound on the merit factor of ternary sequences. Moving `15 → 29` at `L = 128` needs `Σδ² ≳ 150`; the
best known merit-factor constructions (`≈ 6.34`) give `Σδ² ≥ L/F ≈ 20`, worth about one unit of
weight. The route lands in the Littlewood/Barker problem and is quantitatively hopeless here.

**Door 2 — lattice tools cannot separate, and the reason is exact.** At `L = 128`, `det = p =
2^{256}`, the Gaussian heuristic for the `ℓ₂` shortest vector is `√(L/2πe)·p^{1/L} = 2.74 × 4 =
10.9`, while a full-weight ternary vector has `ℓ₂` norm `√128 = 11.3`. **They coincide.** So `ℓ₂`
reduction always finds vectors at the ternary cube's own radius that are not ternary; the question is
genuinely `ℓ∞`, and transference is vacuous (`Λ* ⊇ ℤ^L` forces `λ_L(Λ*) ≤ 1`, so Banaszczyk returns
only `λ₁(Λ) ≥ 1`, which we knew).

## 7. The one general theorem available `[P, modulo an effective prime count]`

[KKH26] §2.3's template, run in our direction. `|N(v)| ≤ (L−1)^{L/2} = 2^{447.3}` at `L = 128`, so
each `N(v)` has **at most one** prime factor above `2^{255}`; hence at most `3^{128} = 2^{202.9}` of
the `≈ 2^{240.5}` primes in `(2^{255}, 2^{256}]` with `p ≡ 1 (mod 256)` are TIV-bad:

> ### at most a `2^{−37.6}` fraction of deployed-size primes admits a TIV at rank 128.

The modulus 256 is fixed and tiny, so the prime count is effective. This is the strongest *general*
statement available — and, exactly like [KKH26], it certifies a random prime, not a given one.

## 8. The lever is rank, not bound `[direction]`

The threshold `(L/2)log₂L` divides by `≈ 2.2` when `L` halves, and R528 §5's fold flow already has
eigenvalue `½` on the excess `E(L) = L\log_23 − \log_2p`. So the productive question is **not** "can
we prove a lower bound at rank 128" but **"at what rank must the per-prime side be answered?"**

- If the safety rung is `L = 64` (R528 §2's table calls `N/2 = 64` the safety rung), then for
  Stark252 / BN254 / BLS12-381 the safety-side TIV question is **already closed** by §3, and there is
  nothing open on that side.
- If it is `L = 128`, nothing in sight closes it, and the honest position is §7's density bound plus
  a 53-bit heuristic margin.

**That is a bookkeeping question with a large payoff, and it is checkable against the B-ledger.**

> ### **SETTLED IN R631, and the first bullet is WITHDRAWN.** The arena is conductor 256, **rank 128** — banked in B126(ii), B150(iv), B151(iii) and computed in B137/B140 — and it is set by the budget, `N* = n/(a*−1) = 2A/H`, so at the menu row `L = ½·log₂|F|`. R528 §2's "safety rung `N/2 = 64`" is the rung of the SWIFFT ring comparison, not the arena, and contradicts R528's own §5. With `L = K/2` the certificate of §3 needs `K < 32` and the pigeonhole of §4 never bites: **the norm route is structurally out of reach at every field size, not merely 448-vs-256 short.** See `PRIZE_PROOF_ROUND631_20260828.md`.

## 9. Fences

- `[P]`: §2's criterion and Galois-stability; §3's moment identity, bound and threshold; §4's
  pigeonhole; §5's table; §6's weight-15 statement and both door arguments; §7 modulo the effective
  count of primes `≡ 1 (mod 256)` in a dyadic window.
- `[measured]`: §3's tightness (exact at `L = 4, 8`; weights `L−1, L` at `L = 16`); §5's `N = 16`
  census; §6's `w ≈ 29` typical floor (R537's number, re-derived here as `e^γ p^{2/L}`).
- `[survey]`: §1, read from `refs/lit/`; [BCIKS20] and [BCHKS25] read at depth there, [KKH26] §§2.1–2.3
  read, [LL96]/[DZ02] read, the capacity line quoted through [ABF26] §3.1.
- Not claimed: that the safety rung is `L = 64` (§8's first bullet is a *reading* of R528 §2, not a
  re-derivation); that §7 certifies any particular prime; that anything here bears on the digital
  tower, which is prime-free.

**The prize is not proved.**
