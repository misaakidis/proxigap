# PRIZE ROUND 565 — **THE 3-ONLY LAW PROVED**: a two-line coefficient argument closes the classification at every conductor; residue sheets are circular unconditionally; the auxiliary family identified exactly as the `π_3`-orbits

**2026-08-27. The law conjectured at R563, confirmed at two scales at R564, is now a theorem** —
by an argument in the program's own height/positional-arithmetic genre (B126's "distinct integers
`< p`"), with no Moore ranks, no per-prime checks, and no heavy-sheet exceptions. Verifications:
scratchpad `r565_3only.py` (+ the R563/R564 censuses as exhaustive corroboration).

---

## 1. THEOREM (the 3-only law) `[P]`

> ### Let `x` be a ternary encoding (coefficients in `\{−1,0,1\}` on the power basis of `ℤ[ζ_n]`, `n = 2^k ≥ 8`) with `(x)` σ₃-ambiguous. Then **every odd prime dividing `N(x)` is 3.**

*Proof.* **(i)** Ambiguity extends the odd part from `ℤ[\sqrt{−2}]`:
`⟨σ_3⟩ = \mathrm{Gal}(ℚ(ζ_n)/ℚ(\sqrt{−2}))` acts transitively on the primes above each
`ℤ[\sqrt{−2}]`-prime `𝔓`, and σ₃-stability makes multiplicities orbit-constant, so the odd part
of `(x)` is a product of `𝔓ℤ[ζ_n]`'s; `h(ℚ(\sqrt{−2})) = 1` makes each `𝔓 = (π)` principal.
**(ii) Inert `p` (`p ≡ 5, 7 \bmod 8`)**: `𝔓 = (p)`, so `x ∈ pℤ[ζ_n]` — every ternary
coefficient `≡ 0 \bmod p`: impossible. **(iii) Split `p` (`p ≡ 1, 3 \bmod 8`)**:
`p = A² + 2B²`, `π = A + B\sqrt{−2}`, and `\sqrt{−2} = ζ_8 + ζ_8^3` has **two monomials**, so
`x·\barπ = A·x − B·(\mathrm{shift} + \mathrm{shift})` has every coefficient bounded by
`|A| + 2|B| ≤ (1+\sqrt2)\sqrt p`. But `x ∈ πℤ[ζ_n]` forces `x·\barπ = p·z` with `z` integral:
every coefficient is a multiple of `p`. The split primes are `3` and `p ≥ 11`, and for `p ≥ 11`:
`(1+\sqrt2)\sqrt p < p` — so `x\barπ = 0`, hence `x = 0`: contradiction. **(iv)** `p = 3 = 1² +
2·1²` is the unique split prime where the bound *equals* `p`, and it is realized:
`π_3 = 1 + ζ_8 + ζ_8^3` is itself ternary of weight 3. ∎

*The proof bypasses the Moore machinery entirely*: the four "Moore-free" primes at conductor 128
(`\{11, 19, 43, 59\}`, all `≡ 3 \bmod 8`, all `≥ 11`) die by (iii) like every other prime.

## 2. Corollaries

- **Residue sheets are circular at every conductor** `[P]`: the eigenline residue's sheets are
  ambiguous (B154) and 3-clean (B165's mod-3 collapse); by §1 their odd support is `⊆ \{3\}∖\{3\}
  = ∅`: pure `𝔮`-power — **the cascade closes unconditionally.** The terminal classification is
  complete: no per-prime computations remain on the classification side.
- **The auxiliary family identified exactly** `[verified]`: at conductor 16 the 32 weight-3
  auxiliaries are precisely the orbits `±ζ^j\{π_3, \barπ_3\}` (sets equal, 32 = 32); the norms
  `N(π_3) = 3^{φ(n)/2}` verified at conductors 16 and 32 (`81`, `6561`) — every measured
  auxiliary norm (`3⁴`, `2·3⁴`, the `3⁸`-family) explained. The weight-6 auxiliaries are the
  `π_3·(\text{sine})`-products that stay ternary.
- **The R563/R564 censuses become corollaries**: 43M + 6.5K encodings confirmed what §1 now
  proves; the "unused Moore-free prime 11" was never a loophole — the coefficient bound had
  already closed it.

## 3. What remains for terminal `j = 3` (and the odd program)

With the classification closed, the terminal `j = 3` cell (conductor 256) needs only:
**(a)** the **circular family parametrized** — pure-`𝔮`-power ternary encodings; the data
(62,336 at conductor 32) awaits its generating description (conjecturally the ternary
sine-products/Prouhet family, L2-telescoped); **(b)** the **join on that family** (the `E_3`
lookup, now over a structured parametrization instead of a census). The same cascade serves every
odd `j` wherever the machines (B154/B155) produce ambiguity.

## 4. Fences

§1 is a complete proof; its inputs are B153(iv)'s invariant-ideal structure (standard Galois
transitivity + `h = 1`), the two-monomial form of `\sqrt{−2}`, and integer size comparison — all
exact. §2's first corollary inherits the residue machinery's `[P]` status (B154, B165). The
parametrization conjecture in §3(a) is open. **The prize is not proved.**

## 5. Next

**(a)** Parametrize the circular family (test: are all 62,336 conductor-32 circular vectors
ternary sine-products? extract the generation law); **(b)** the terminal join on the
parametrization; **(c)** the assembly write-up.
