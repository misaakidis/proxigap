# THE ENERGY FLOOR: my own Cauchy–Schwarz headline was lossy by **26.3 bits** — the correct form is
# `X_p(X_p+1) ≤ Q_p`, giving `2^{75.12}` not `2^{101.45}`. And the iteration law
# `X_p ≲ 3^m·p^{−2^{1−j}}` proves `j = 2` is optimal, so the method's own floor is `3^m/√p`, exactly
# **56.4 bits above the prize**. Plus: statement C is Myerson 1980 (retracted, now cited); SWIFFT is
# binary-and-COMPRESSING while we are ternary-and-EXPANDING; and crypto assumes `128` independent
# keys where we have **one** — the rank-one duality, third appearance.

*Adjudication of the scanner's three verifications, plus the self-audit they prompted. The
arithmetic error is mine and is corrected in place below and in the source note. **[verify]** marks
hand arithmetic.*

---

## 1. SELF-CORRECTION: the additive-energy bound, done right

`ORCH_the_mean_not_the_max.md` §3 headlined `X_p ≤ 3^{m/2}√(1 + Q_p/3^m)` — from
`|F|² ≤ Σ_{u ∈ G} ∏r(u_i) = 3^m + Q_p`, where `F` is the fibre and `G` the quinary kernel. **The
`u = 0` term is a gross over-count**: the pairs of `F²` with `v = w` number `|F|`, not `3^m`. The
note even stated the sharp form parenthetically ("`X_p² − X_p ≤ Q_p`, the additive-energy form") and
then headlined the weak one. Correctly:

> **`(X_p + 1)·X_p ≤ Q_p`, hence `X_p ≤ √Q_p`** — with `Q_p = Σ_{u ≠ 0 quinary, s_u = 0} ∏_i r(u_i)`,
> `r(0)=3, r(±1)=2, r(±2)=1`.

Since `E[Q_p] = (9^m − 3^m)/p ≈ 2^{405.75}/2^{255.5} = 2^{150.25}`:

> **`X_p ≲ √Q_p = 3^m/√p = 2^{75.12}`** — against the banked `2^{101.45}`. **A 26.33-bit
> improvement, from deleting a term that should never have been there.** **[verify]**

## 2. THE FLOOR: the method cannot reach the prize, and here is its exact exponent law

The same argument applies one alphabet-step up (`{−k..k}` differences land in `{−2k..2k}`), so
`Q_j ≤ √Q_{j+1}` with `E[Q_j] ≈ 3^{2^{j−1}m}/p`. Chaining `j−1` times:

> **`X_p ≲ Q_j^{2^{1−j}} = 3^m · p^{−2^{1−j}}`.**

| `j` | alphabet | bound |
|---|---|---|
| 2 (quinary) | `9^m` weight | **`3^m/√p = 2^{75.12}`** |
| 3 | `81^m` | `3^m/p^{1/4} = 2^{139.0}` |
| `→ ∞` | — | `→ 3^m` (trivial) |

> **`j = 2` is optimal; every further step is strictly worse, and the chain converges to the trivial
> bound.** So the Cauchy–Schwarz/additive-energy method has a **floor of `3^m/√p = 2^{75.12}`**,
> attained at its own best case (`Q_p` at its mean), while the prize needs `2^{18.7}` —
> **56.42 bits short.** **[verify]**

This is the answer to the analysis question I delegated (Item 5), derived here rather than waited
for: **the chain is dead at one step, quantitatively.** The experimentalist's task on it becomes
verification, not derivation. And the honest reading of §1's gain: `26.3` bits recovered inside a
method now known to be `56.4` bits from sufficient. **A better bound in a capped method is worth
having and is not a route.**

*(One thing the floor does buy: `2^{75.12} ≪ 2^{128}`. If `Q_p` can be controlled near its mean for
all primes, the fibre is far under the budget — the obstruction is entirely `Q_p`'s upper tail, which
is the same fibre problem one alphabet up, now with its scale known: `52.7` bits below `3^m`.)*

## 3. Statement C retracted: it is Myerson 1980

The cyclotomic-torus theorem of `ORCH_the_equilibrium_alphabet.md` §C is **in print**, and older than
I would have guessed. **Gerald Myerson, "A combinatorial problem in finite fields. II," Quart. J.
Math. Oxford (2) 31 (1980), Theorem 12**, restated as **Duke–Garcia–Lutz, "The Graphic Nature of
Gaussian Periods" (PAMS 143 (2015)), Lemma 6.2**, verbatim: *"The sets `S_q` for `q ≡ 1 (mod d)` are
uniformly distributed modulo 1,"* with
`S_q = {(1, ω_q, …, ω_q^{φ(d)−1})ℓ/q : ℓ = 0,…,q−1} ⊆ [0,1)^{φ(d)}` — our joint equidistribution on
`T^{φ(2m)}`, in minimal-basis coordinates, with the same Weyl mechanism (their Bézout/resultant step
in place of my direct estimate).

> **Retracted as ours; cited as Myerson 1980 / DGL Lemma 6.2.** I had flagged C as "surely known in
> some form" — correct instinct, and the flag is why this costs a citation rather than a
> retraction of substance. **The ETK discrepancy loop built on top of it stands**: the height-`1`
> Fourier obstructions to Myerson's limit law are exactly the ternary relations.

## 4. SWIFFT: the regime is inverted, and the key has one degree of freedom

**Parameters at source** (Lyubashevsky–Micciancio–Peikert–Rosen, FSE 2008): `n = 64`, `m = 16`,
`p = 257`, inputs **binary**, explicitly *"we require the input values `xᵢ` to be bits."* So my
"SWIFFT-type, operated underloaded" was wrong twice:

| | SWIFFT | ours |
|---|---|---|
| alphabet | binary | ternary |
| modulus | `257` | `≈ 2^{255.5}` |
| regime | `2^{1024} → 2^{512}`, **compressing** | `2^{202.9} → 2^{255.5}`, **expanding** |
| question | collisions hard to *find* | collisions must not *exist* |

> **We are the ideal-lattice hash run in reverse.** The structural identification (ring
> `ℤ[X]/(X^{n}+1)`, small coefficients, prime modulus) holds; the operating regime is the mirror
> image, and with it the question.

**And the sharper point, which survives the correction.** The regularity/smoothing toolkit
(Micciancio–Regev, Lemmas 2.2/2.3 as quoted) proves **inequalities on statistical distance from
uniform**, averaged over a **random key `(a_1,…,a_m)`** — `m` independent ring elements. Our key is
`(1, x, x², …, x^{127})`: **one degree of freedom, `≈ 255` bits of key entropy where crypto assumes
`128 × 255`.** That is a `128`-fold key-entropy deficit — and it is precisely the statement that the
dual lattice `Λ_p` is **rank one**. The crypto reading and the MacWilliams reading are the same
observation.

**No exact formula found.** The literature proves `≤` on statistical distance, never the identity
`#collisions = (main + character term)/p`. Our trace formula is plausibly stronger in kind — one
Cauchy–Schwarz *before* the sign information is discarded — though the scanner reached only part of
the field, so this is "not found", not "does not exist".

## 5. The pattern, now at three sites

| literature | proves | silent on |
|---|---|---|
| list-decoding / higher-order MDS | **generic** RS achieves capacity | structured evaluation domains (`μ_{2^k}`) |
| module theory / Steinitz | invariants of the **generic** module | our embedded lattice with a marked box |
| ideal-lattice crypto / regularity | **random** keys give near-uniformity | the geometric-progression key |

> **Three independent literatures, each with a complete theory for the generic instance and nothing
> for the structured one. That is not bad luck — it is the definition of what the prize asks.** The
> program's whole content is the gap between generic and `(1, x, x², …)`.

## 6. Standing, and Smyth

**BIT-GAIN 0.0000** on `δ*`; **the per-prime handle improves 26.33 bits** (`2^{101.45} → 2^{75.12}`),
inside a method now proved to floor `56.4` bits above target.

Smyth confirmed (Bull. LMS 3 (1971), 169–175; original text unreachable, flagged, but the content
independently verified): a **non-reciprocal** algebraic integer has `M(α) ≥ θ₀ = 1.3247…`, the
plastic number, with equality at `x³ − x − 1` — checked directly by Vieta (one real root `ρ` outside,
a conjugate pair of modulus `ρ^{−1/2}` inside, product `1`).

Owned this round: the **self-correction** of the additive-energy bound and its `26.33`-bit gain; the
**iteration law `3^m p^{−2^{1−j}}`** proving `j = 2` optimal and establishing the method's
**`3^m/√p` floor, `56.4` bits above the prize**; the **retraction of statement C** with the Myerson
1980 / DGL 6.2 citation and the note that the ETK loop above it survives; the **SWIFFT regime
inversion** (binary/compressing vs ternary/expanding) and the **key-entropy deficit = rank-one
duality** identification; the confirmation that no exact kernel-count formula exists in the reachable
crypto literature; and the **three-literatures table** naming generic-vs-structured as the prize's
actual content.

**Not claimed:** `Q_p`'s upper tail (the live obstruction, under measurement); the crypto formula's
novelty beyond "not found"; and all `[verify]` arithmetic.
