# The mass law's even branch, from one unit condition

**2026-09-16.** `[P — simplification, not a new result]`. Harness
`experiments/mass_law_from_the_unit.py` (PASS).

**What this is.** A four-line derivation of `SAFETY_2ADIC.md` S135's **EVEN-BRANCH MASS
THEOREM** — *no nonempty phase SET has mass `≡ 0 mod 4`; a phase MULTISET of such mass is
exactly a doubled multiset* — together with the `m ≡ 3 mod 4` branch (rung 0). Both results
are banked `[P]`. Both ingredients are banked. What is new is only that the two dead branches,
**and the multiset clause**, fall out of a single unit condition instead of the step symmetry +
packet descent + clash route, which S135 carries at three machine-matched conductors.

**Setting** (`SAFETY.md` §0). Conductor `2h`, `h = 2^κ`. A pair-free ternary configuration
`U ⊂ μ_{2h}` is a support `S ⊆ ℤ/h` plus a sign word; mod 2 the sign word is invisible, so the
object is `f = Σ_{s∈S} x^s ∈ R_h = 𝔽₂[x]/(x^h−1) = 𝔽₂[w]/(w^h)`, `w = 1+x`, a chain ring with
`w`-adic valuation `v`.

**Banked input** (`SAFETY.md:87`, R697–R699). Phase — `e₃(U) ≡ 0` in `ℤ[ζ]/2` — is Hilbert 90:

> `σ₃(f) = f·H`,  `H = e₂ + f²`,  `σ₃ : x ↦ x³`.

(Re-derived in the harness from Newton mod 2: `3e₃ = p₃ − e₁p₂ + e₂p₁` with `3 ≡ 1`, `p₂ = f²`,
`p₃ = σ₃(f)`, giving `e₃ ≡ σ₃(f) + f³ + e₂f`. Verified as an equivalence: 6432/6432 exhaustive
at `h=8`, 199999/199999 at `h=16`, zero disagreements.)

## The argument

1. **`σ₃` preserves depth.** `σ₃(w) = x³+1 = (x+1)(x²+x+1) = w·(1+w+w²)`, and `1+w+w²` has
   constant term `1`, hence is a unit. `gcd(3,h) = 1`, so `σ₃` is a ring automorphism of `R_h`.
   Therefore `v(σ₃(g)) = v(g)` for every `g`.
2. **`H` is a unit or `f` is zero.** Apply `v` to `σ₃(f) = f·H`. If `f·H ≠ 0` then
   `v(f) = v(f) + v(H)`, so `v(H) = 0`. If `f·H = 0` then `σ₃(f) = 0`, so `f = 0`.
3. **Read the unit at the augmentation.** `v(H) = 0 ⟺ H(1) = 1 ⟺ e₂(1) + f(1)² = 1`, i.e.
   > `C(m,2) + m ≡ 1 (mod 2)`.
4. **Cases on `m mod 4`.** `0 → 0+0 = 0` **dead**; `1 → 0+1 = 1` alive; `2 → 1+0 = 1` alive;
   `3 → 1+1 = 0` **dead**.

Hence a phase configuration of mass `≡ 0` or `3 (mod 4)` must have `f = 0` — every multiplicity
even — i.e. **a doubled multiset**. For a set that is the empty configuration, so no phase set
has mass `≡ 0, 3 (mod 4)`; for a multiset it is S135's clause verbatim.

**Why the multiset clause comes free.** The only escape in step 2 is `f = 0`, and over `𝔽₂`
`f = 0` says exactly that every multiplicity is even. The hypothesis the argument needs *is* the
scope caveat S135 records, which is the main reason to believe this is the right derivation.

## Verification `[T]`

| step | scope | result |
|---|---|---|
| `σ₃(w) = w(1+w+w²)`, unit | `h = 8, 16, 32, 64` | identity and unit hold |
| phase `⟺ σ₃(f) = f·H` | `h=8` exhaustive (6432) | 0 disagreements |
| phase `⟺ σ₃(f) = f·H` | `h=16`, 200 000 sampled | 0 disagreements |
| phase `⟹ m ≡ 1,2 mod 4` (sets) | `h=8` exhaustive / `h=16` 200k | 0 violations; all phase masses `≡ 2` |
| phase, `m ≡ 0,3 mod 4` `⟹` doubled | `h=8` exhaustive multisets, mass 3–8, mult ≤ 3 | 8893 multisets, 382 phase, 98 with `m ≡ 0 mod 4`, **all doubled**, 0 violations |

## Scope, and what does not change `[SCOPE]`

- **`m ≡ 1 mod 4` is untouched.** That branch is the point-defect collision and stays exactly
  where it is. This recovers two of the four branches, **not** the mass theorem.
- **Nothing downstream moves.** The MASS THEOREM, the emptiness of the transparency stratum, and
  the octave induction's branch structure are unaffected; only the proof of one branch shortens.
- **Not independent of S135's mechanism.** S135's clash — *"the sampler preserves depth, Frobenius
  doubles it ⟹ `ω̃` must be a unit"* (`SAFETY_2ADIC.md:724`) — is the same observation applied to
  `ω` after the packet descent. The saving is that applying it to `H` directly needs no descent.
- **Deserves a reviewer.** "Four lines for a branch that cost a round" is the shape of an error.
  The claim to check is step 2's degenerate case and the identification `v(H)=0 ⟺ H(1)=1`.
