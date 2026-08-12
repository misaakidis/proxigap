# The energy of an accidental prime

*The accident's energy is the log AM/GM gap of its conjugate spectrum; primes and
energy are exactly complementary in one ledger identity; accidental primes occupy the
completely split face and nothing else; the ground state at rungs 16 and 32 is carried
by the dyadic Pell primes 577 and 665857 and the family dies at the next rung; and the
uniform mass gap — the one thing that would have raised the sparsity floor — is
provably at most 0.029 nats, against the 1.288 the theta route needs.*

Scripts: `experiments/prime_energy.py`, `experiments/pell_ground_state.py`.
Data: `notes/data_pell_ground_state.txt`.

---

## 0. The question

An **accidental prime** at rung `u = 2m` is a prime `p` with `N(p,ω) ≥ 1`, i.e. one
admitting a ternary `v ∈ {0,±1}^m ∖ 0` with `Σ_j v_j ω^j ≡ 0 (mod p)`. By the ω-free
form (`ACC.OMEGAFREE`) this is `p | 𝒩(v)`, where

> `𝒩(v) = Norm_{ℚ(ζ_u)/ℚ}(V_v(ζ_u)) = Res(x^m + 1, V_v(x))`, `V_v(x) = Σ_j v_j x^j`.

What is such a prime's *energy*, what *orbit* does it sit in, and on which other faces
of the crystal does it show up?

## 1. Theorem 168 — the energy **[P]**

For ternary `v` with weight `w = w(v)` write `I_a = |V_v(ζ_u^a)|²/(m·w)` for the
normalized conjugate intensity, `a ∈ (ℤ/u)^*`. The Ramanujan-sum identity
`Σ_a |V(ζ^a)|² = m·w` makes `I` a probability distribution on the `m` conjugates.
Define

> **`E(v) := log w − (2/m)·log|𝒩(v)| = (1/m)·log( w^m / 𝒩(v)² )`.**

Then the following are equal, and `E ≥ 0`:

| form | reading |
|---|---|
| `log w − (2/m) log 𝒩` | log of (arithmetic mean / geometric mean) of the intensities |
| `(1/m) log(w^m/𝒩²)` | **exact, integral** — no spectrum needed, `w^m` and `𝒩²` are integers |
| `D_KL(U ‖ I_v)` | divergence of the uniform spectrum from the accident's diffraction pattern |

*Proof.* AM–GM on the `m` intensities: `(∏_a|V(ζ^a)|²)^{1/m} ≤ (1/m)Σ_a|V(ζ^a)|²`,
i.e. `|𝒩|^{2/m} ≤ w`. That inequality **is** the sparsity floor (`ACC.FLOOR.SPARSITY`):
`p | 𝒩` gives `w ≥ |𝒩|^{2/m} ≥ p^{2/m}`. For the KL form, `−log m − (1/m)Σ_a log I_a =
D_KL(U‖I)` by direct substitution. ∎

`E` is **invariant under the full symmetry group**: negacyclic shift multiplies `V(ζ)`
by `ζ` (moduli unchanged), sign flips fix `|V|`, Galois permutes the conjugates, and KL
to uniform is permutation-invariant. **So `E` is a class function on `G`-orbits — a
genuine energy label for an accident orbit, not for a representative.**

> **The sparsity floor, refined: `w(v) ≥ p^{2/m}·e^{E(v)}`.**

## 2. Theorem 169 — the ledger **[P]**

Since `𝒩 = ∏_a V(ζ^a)`, `log|𝒩| = Σ_a log|V(ζ^a)|`, and rearranging Thm 168:

> **`Σ_p v_p(𝒩(v))·log p = (m/2)·( log w(v) − E(v) )`.**

The left side is the total prime mass of `v`; the right is its archimedean content minus
its energy. **Primes and energy are exactly complementary halves of one budget.** A flat
vector (`E = 0`) extracts the maximum prime mass its weight allows; every nat of energy
costs `m/2` nats of prime mass. This is the exact form of "primes distributed on the
energy levels of the crystal" — an identity, not an analogy. It is the Arakelov/height
decomposition of `Res(x^m+1, V_v)` into finite and infinite places.

## 3. Theorem 170 — the ground state carries no large prime **[P]**

> **If `E(v) = 0` then every prime factor of `𝒩(v)` divides `w(v) ≤ m`.**

*Proof.* `E = 0` ⟺ `𝒩² = w^m` ⟺ `|𝒩| = w^{m/2}`, whose prime factors are those of `w`. ∎

At the prize rung `m = 128`: **no accident carrying a prime `p > 128` is flat.** Every
prize-relevant accident has `E > 0` strictly. Confirmed by census: **0 of the 393
accidental primes at `u = 32`, and 0 of 11 at `u = 16`, sit at `E = 0`.**

*(The converse quantitative hope fails. Integrality gives only `w^m ≥ 𝒩² + 1`, hence
`E ≥ (1/m)log(1 + 𝒩^{-2})` — exponentially small, useless. See §6.)*

## 4. Theorem 171 — the face they live on: completely split, and only that **[P + M]**

The selection rule (`ACC.LEVELS`/Thm 132) says `f_q := ord_u(q)` divides `v_q(𝒩)` for
every prime `q ∤ u`. So every prime enters `𝒩` in **Galois-complete blocks of size
`f_q`**, and only `f_q = 1` primes — the completely split ones, `q ≡ 1 (mod u)` — can be
carried alone by an accident. Their crystal level is `k(q) = v₂(q−1) ≥ t`.

Census of residue degrees among all prime factors seen:

| rung | `f=1` | `f=2` | `f=4` | `f=8` |
|---|---|---|---|---|
| `u=16` (2187 vectors, exhaustive) | 1660 | 196 | 54 | — |
| `u=32` (122027 vectors, `w ≤ 6`) | 129784 | 4888 | 332 | 150 |

> **The accidental primes are exactly the split face of the crystal.** Every other prime
> is present but blocked — it cannot be the sole obstruction, because its conjugates come
> along. This is the sharpest answer to "which projection do they appear in": they are
> the degree-one part of the norm form, and the whole wall is a statement about that part.

Measured `E_min` by level `k(q)` at `u=32` shows no monotone trend (`k=5`: 178 primes,
min 0.063; `k=6`: 112, min 0.029; `k=7`: 51, min 0.062; `k=8`: 31, min 0.029; `k=9`: 10,
min 0.061; `k≥10`: 10 primes, min 0.190). **Level does not set energy.** Occupancy falls
as `2^{-k}` as expected, and the high-level tail is thin, but the energy floor is flat
across levels — which is what §5 explains.

## 5. The ground state is a Pell unit **[M, scope-stamped]**

Sorting accidental primes by `E_min` puts the same three primes at the bottom at both
rungs: **17, 577, 665857**. These are `H₄, H₈, H₁₆`, the half-companion Pell numbers
`H_n + P_n√2 = (1+√2)^n`, at **dyadic index** — the 2-power iterates of the fundamental
unit of `ℚ(√2)`, the first real quadratic layer of the cyclotomic tower, obeying the
doubling recursion

> `H_{2n} = 2H_n² − 1`  (verified: `2·17²−1 = 577`, `2·577²−1 = 665857`).

Their levels obey **`v₂(H_{2^k} − 1) = 2k`** exactly for `k = 2,3,4,5` (4, 6, 8, 10).
`577` is the prime the corpus banked as "the numerator" (R173), being the defect-1 Pell
unit `577 + 408√2 = (1+√2)^8`, i.e. `577² − 2·408² = 1`. The √2 face is not an analogy
here; it is where the ground state actually sits.

> **CORRECTION (2026-08-12).** An earlier version of this line called `408` "the banked
> universe-prime depth". **That was a numerical false friend and is withdrawn.** The `408`
> in `(1+√2)^8 = 577 + 408√2` is a **Pell denominator**; the `408` in the cosmological
> instance is a **2-adic valuation**, `v₂(p*−1) = 408` for `p* = 3·2^408 + 1`. Same
> integer, unrelated roles. The corpus had already priced this exact confusion —
> `WHY.408.THE.NULL.MODEL.PRICES.IT.AS.ORDINARY.AND.V.IS.AN.EXPONENT.NOT.A.MAGNITUDE`
> (R134) says in its own title that **`v` is an exponent, not a magnitude** — and I
> imported a cosmological object into the prize track without consulting it. **The prize
> crystal's depth is `8`, not `408`** (rung `u = 256 = 2^8`, so `v₂(p−1) ≥ 8`), its
> universe-prime value is `F(8) = 257`, and its field prime is `p ≈ 2^252.15` with
> `|𝔽| < 2^256` — a different prime, a different depth, and 157 bits smaller than `p*`.
> See `ACC.PRIZE.DEPTH`.

**Theorem 173 (the lift law) [P].** The correct lift up the tower is the **dilation**
`v(x) ↦ v(x²)`, not zero-padding:

> `𝒩_{2m}(v(x²)) = 𝒩_m(v)²`, weight unchanged, hence **`E` exactly preserved**.

*Proof.* As `ζ` runs over roots of `x^{2m}+1`, `ζ²` runs twice over roots of `y^m+1`, so
`∏_ζ V(ζ²) = (∏_y V(y))²`. ∎ Verified on four vectors, exact integer match; zero-padding
fails all four (it is a different polynomial in a different ring). *This corrected my
first guess, which had the lift as zero-padding.*

The `u=32` ground state is the **dilation** of the `u=16` one — support `[0,1,2,3,4,7] →
[0,2,4,6,8,14]`, `𝒩 = 1154 → 1154² = 1331716 = (2·577)²` — sitting at the identical
energy `0.029012`. Beside it, **near-degenerate**, is a genuinely new state carrying the
new prime: `𝒩 = 2·H₁₆ = 1331714`, found in **96** canonical weight-6 vectors, **none**
of them a dilation (no all-even support). The two ground states differ in norm by exactly
`2`, which is just the doubling recursion `2H₁₆ = (2H₈)² − 2`.

> **The tower's ground-state energy is constant; the prime occupying it doubles.** The
> old prime is carried up by dilation, and the fold's action on the unit mints a new
> prime one rung up at a norm exactly 2 away.

**The family terminates. [refuted prediction]** I registered the forward prediction that
`H₃₂ = 2·665857² − 1 = 886731088897` would be the next such prime. It is **composite**:

> `886731088897 = 257 × 1409 × 2448769`.

So the dyadic Pell primes stop at `k = 4`. The level law survives (`v₂(H₃₂−1) = 10 = 2k`)
and `H₃₂ ≡ 1 (mod 64)` still splits at `u=64`, with all three factors ≡ 1 mod 64 — so the
*norm* still lands on the split face, but it is no longer a single prime. **Scope stamp:
"the ground state is a Pell prime" is a two-rung observation with a known terminus, not a
law.** Two data points and a mechanism, recorded as such.

## 6. Theorem 174 — the uniform mass gap is dead **[P]**

This is the load-bearing negative, and it closes the most obvious route out of §3.

The theta bound (`ACC.THETA`) closes iff the effective weight scale reaches `58`
(equivalently `p ≥ 2^375`). Through the refined floor `w ≥ p^{2/m}e^E`, "weight ≥ 58" at
the prize is exactly `E ≥ log(58/16) = 1.288` nats. So one would like a uniform gap
`E ≥ ε₀` with `ε₀ ≈ 1.3`. That is impossible:

> **`E_min` is non-increasing up the tower**, because dilation (Thm 173) embeds every
> rung-`m` vector into rung-`2m` at the same energy. Exhaustive computation at `m = 8`
> (all `3^8` vectors, `w ≤ m` so genuinely exhaustive) gives `E_min(8) = 0.029012`.
> Hence **`E_min(128) ≤ 0.029012`, unconditionally — a factor 44 below what is needed.**

Any improvement to the sparsity floor must therefore come from the **`p`-dependence** of
`E`, never from a uniform bound. "Prove a mass gap" is closed.

And the earlier hope in the same direction is closed for a second, independent reason:
**a weight lower bound does not feed the theta bound at all.** The Gaussian majorant
`1_{box}(x) ≤ e^{π(m−‖x‖²)/s²}` is *decreasing* in `‖x‖`, so restricting to the shell
`w ≥ W` removes nothing from it. The theta machinery is an ℓ₂ sum over the lattice and
cannot see support structure. This is `ACC.MINLAW`'s pathology in a new costume: the
arsenal controls ℓ₂ averages, the floor is an ℓ₀ statement, and the two do not meet.
**NEXT-2 as written in the handoff (combine the theta bound with the weight-≥16 shell) is
therefore a no-go**, and the handoff should be read with this correction.

## 7. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** Thm 168 (the energy in three equivalent forms; orbit-invariance; the
refined floor `w ≥ p^{2/m}e^E`); Thm 169 (the prime/energy ledger); Thm 170 (no flat
accident carries a prime `> m`); Thm 171's mechanism (selection rule ⟹ only split primes
can be carried alone); Thm 173 (dilation squares the norm and preserves energy; zero-pad
does not); Thm 174 (`E_min` non-increasing up the tower, so `E_min(128) ≤ 0.029012`; and
weight floors are invisible to the theta majorant).

**Measured [M]:** `u=16` exhaustive (2187 vectors, 11 accidental primes) and `u=32`
weight-capped (122027 vectors, 393 accidental primes); residue-degree histograms;
0 accidents at `E = 0` at either rung; the ground states and their 96-fold
near-degenerate partner; `E_min` flat across levels `k = 5..9`.

**Refuted:** my own registered prediction that `H₃₂` is prime — it is
`257 × 1409 × 2448769`. My own first statement of the lift law (zero-padding) — the
correct map is dilation.

**Not claimed:** that the Pell ground state is a law rather than a two-rung observation
with a known terminus; that `E` is computable at the prize rung (it is not — we can bound
`E_min`, not evaluate the constrained minimum over vectors carrying a 252-bit prime);
that any of this narrows the 27.8-bit gap. It does not. What it does is kill a route that
looked open, and give the sparsity floor an exact thermodynamic form.

**Method note.** The productive move was refusing to keep the flatness deficit as an L²
autocorrelation quantity and rewriting it as a log AM/GM gap — at which point it became
simultaneously (i) an exact integer ratio, (ii) a KL divergence, and (iii) the finite half
of an Arakelov identity. The two errors are worth as much as the theorems: the lift law
was wrong in the direction that would have made the tower look richer than it is, and the
`H₃₂` prediction was wrong in the direction that would have made a two-point pattern look
like a family. Both were caught by running them rather than admiring them.
