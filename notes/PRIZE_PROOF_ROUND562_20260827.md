# PRIZE ROUND 562 — bounding the circular moments: the **mod-3 collapse** closes the classification's own loophole, the cascade forces sheets toward the Prouhet family, and the archimedean face is **signed additive energy with pinned geometric mean**

**2026-08-27. Horizon route, symbolic; L2 + flatness on B164's circularity criterion.** Three
verified identities and one cascade. The full mass bound is not yet reached; what is proved
narrows the residue to an explicit finite auxiliary set plus the Prouhet endgame, and identifies
exactly what the archimedean instrument can and cannot do. Checks: scratchpad `r562_moments.py`
(all pass).

---

## 1. The mod-3 collapse — the tower's own prime is cleaned by the machine's own cofactor `[P]`

Because the moment's coefficients carry the 3:

> `C_A ≡ −x²` and `C_B ≡ −ζ_h y² \pmod 3` (verified). On the residue `C_A = 2u_A` is a unit
> times 2 — never in a prime above 3 — hence `x ∉ 𝔭_3` and `y ∉ 𝔭_3` for every `𝔭_3 ∣ 3`:

> ### **both sheet encodings are 3-clean (`3 ∤ N(x)`, `3 ∤ N(y)`).** B156(c) had left ambiguity at `p = 3` cheap (Frobenius-free — the classification's worst loophole); the machine's own cofactor closes it.

Also verified unconditional: `C_A ≡ C_B ≡ 0 \pmod 2` for *every* configuration (the freshman
collapse `p_2(A) ≡ x² \bmod 2`) — R551's integrality explained, and the circularity content
therefore lives **entirely at the odd places**.

## 2. The cascade `[P]`

Chaining B156's classification with §1: on the residue, each sheet's ambiguity ideal `𝔟` is
supported on

> `\{` odd `p ≤ \mathrm{mass}`, `p ≠ 3`, and `p` either 3-covered or `⟨3⟩`-Moore-defective `\}`

— an explicit finite set per conductor, each membership a finite exact check. And:

> ### **If the per-prime checks empty the set, the sheets are forced circular — ternary sine-products, the Prouhet family** — maximal structure, and the residue's endgame becomes a computation on one explicitly parametrized family.

## 3. The archimedean face: pinned geometric mean, flat-kill, and additive energy `[P as marked]`

- **Pinned GM**: `|N(C_A)| = 2^{φ(h)}` says the geometric mean of `|τ(C_A)|²` over embeddings is
  **exactly 4**.
- **Flat moments die** `[P]`: if `|τ(C_A)| = 2` for all `τ`, then `C_A/2` is unimodular and
  integral ⟹ a root of unity (Kronecker) ⟹ the monomial branch ⟹ mass ≤ 3 (B153(iii)). *The
  residue needs strictly unflat moments with GM pinned at 4.*
- **The AM is additive energy** `[P; verified]`: Parseval gives the arithmetic mean exactly, and
  the fourth-moment terms are **signed additive energies** of the sheets:
  `Σ_τ|τ(x)|⁴ = φ·E^{±}(A)` with `E^{±}` the signed count of `a+b = c+d` (verified:
  `‖x²‖² = E^{±}(A)`). So the residue's archimedean face is a system of *additive-energy
  identities* — additive combinatorics entering as exact identities, not estimates — with the
  constraint `\mathrm{AM} ≥ 4 = \mathrm{GM}` and equality dead.
- **Honest vacuity note**: AM-GM alone cannot *force* odd primes into a norm (it bounds in the
  wrong direction); the archimedean instrument's role here is exactly the flat-kill plus the
  energy bookkeeping — a standalone mass bound does not come from it.

## 4. Status

The residue now reads: sheets 3-clean (§1) **and** ambiguity support inside §2's finite auxiliary
set **and** moments strictly unflat with GM = 4 (§3) **and** the floor/sign data of B164. The
remaining mass bound = (a) empty the auxiliary set (finite per-prime computations at the terminal
conductor), then (b) the Prouhet-family final check (structured, parametrized). **The prize is
not proved.**

## 5. Next

**(a)** The auxiliary-set computation at conductor 256: list odd `p ≤ 128`, `p ≠ 3`, test
3-coverage (`3 ∈ ⟨p⟩ \bmod 256`) and Moore rank — the step most likely to force circular sheets;
**(b)** the Prouhet endgame: plug sine-product sheets into `E_3 = O_3 = 0` (their `p_2, e_2, e_3`
are explicit products/sums of sines — L2 telescopes them); **(c)** expand §3's AM formula fully
(masses + energies + cross-correlations) for the unflatness window.
