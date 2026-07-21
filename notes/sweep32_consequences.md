# Sweep #32 consequences: the accident-depth inequality, a DZ misreading caught, and an SOS warning

*2026-07-21. Follow-up to `lit_sweep32_toric_MM_vanishing_modp_bridge.md`. Three items: one new
[DERIV] inequality, one source-verification catch with a hand counterexample, one negative signal
for the SOS route. PDFs banked this round: `refs/9605216.pdf` (Lam–Leung finite fields),
`refs/mfcs2022_vanishing_sos.pdf` (Bonacina–Galesi–Lauria). Dvornicich–Zannier 2002 is paywalled —
**fetch request outstanding**.*

---

## 1. The accident-depth inequality [DERIV]

Setting: a **minimal accident** is a signed sum `α = Σ_{i=1}^k a_i ζ^{e_i}` (`ζ` primitive n-th
root, `n = 2^v`, `Σ|a_i| = k`) with `α ≢ 0` in char 0, `α ≡ 0 mod 𝔭` for `𝔭 | p` completely split,
and no proper subsum `≡ 0 mod 𝔭`. Let `Q` = lcm of the orders of the ratios `ζ^{e_i−e_1}` (the
**2-adic depth** of the accident; `Q | n`).

Since `α ∈ ℤ[ζ_Q]`, `α ≠ 0`, and `p` splits completely in `ℚ(ζ_Q)` (residue degree `f = 1`):
`p | N_{ℚ(ζ_Q)/ℚ}(α)` and `|N(α)| ≤ k^{φ(Q)}`, hence

> **`p ≤ k^{φ(Q)}`, i.e. `φ(Q) ≥ log p / log k`. For 2-power `Q`: `Q ≥ 2·log p / log k`.**

Consequences:

- **Bounded-size accidents must be 2-adically deep.** `k = O(1)` forces `Q = Ω(log p)`: a small
  accident cannot live in a shallow subgroup `μ_Q`. (Sanity vs the only measured `m > 4` arithmetic
  signal: `n = 64, m = 6, p = 7937` gives `k ≤ 12`, needs `φ(Q) ≥ 3.6`, i.e. `Q ≥ 8` — consistent,
  `n = 64` has depth to spare. That outlier remains UNVERIFIED per handoff §7.5.)
- This is the per-accident, structural form of the norm bound already derived at configuration
  level (each config accidental for `≤ O(n log m / log p)` primes). It coheres with
  **non-localisation**: accidents, like the constraints, refuse to localise — now in the 2-adic
  direction too.
- Model input: in the two-factor accident model (bounded size × `O(log n)` disjointness,
  `ess_shadow_framing.md` §4.1), size and depth trade off against `p`. Measurable now:
  **Experiment 4 should record `Q` (ratio-order lcm) per irreducible accident** alongside size.

## 2. Dvornicich–Zannier: the sweep's rendition is provably lossy — get the paper

Sweep #32 relayed (from a zbMATH summary, flagged as such there): *"if `Σ a_i ζ_i ≡ 0 (mod ℓ)`
with no proper vanishing subsum, the same Conway–Jones constraints hold as for exact vanishing:
`Q` squarefree and `Σ_{q|Q}(q−2) ≤ k−2`."*

**That reading is false as stated. Counterexample [VERIFIED by hand]:** in `μ_4 ⊂ 𝔽_13`
(`i ↦ 5`): `5+5+1+1+1 = 13 ≡ 0 (mod 13)`, i.e. `3·1 + 2·i` vanishes mod the prime above 13 in
`ℚ(i)`. Minimal: proper subset sums hit only `{1,…,12} mod 13`. Char-0 value `3+2i ≠ 0`
(`N(3+2i) = 13` — it vanishes mod exactly the primes above 13). Depth `Q = 4`: **not squarefree**,
and `(2−2) = 0 ≤ k−2` says nothing. Also consistent with §1: `13 ≤ 5^{φ(4)} = 25`. ✓

So the actual DZ theorem (Arch. Math. **79** (2002); pages cited inconsistently — sweep says
366–370, the journal listing says 104–108 — resolve on fetch) must carry a hypothesis or
dichotomy the summary dropped — most plausibly a largeness threshold `ℓ > B(k)` branch, or the
modulus prime entering the constraint set, or coefficient restrictions. **Do not cite DZ in any
form until the PDF is read.** What survives regardless is §1, which is self-contained.

Why it matters: whatever DZ's true statement is, it is the closest published object to our
accident zoo — it may bound the size/depth profile of minimal accidents at large `p`, which is
exactly the open half of the two-factor model.

## 3. SOS/PC warning (Bonacina–Galesi–Lauria, MFCS 2022 — paper in hand)

For `SRU` (sum of `n` variables ranging over `κ`-th roots of unity equal to `r`): SoS_ℂ
refutations need degree `Ω(n/κ)` (Thm 1) and size `2^{o(n)}`-hardness for `n ≫ κ` prime (Thm 2).
Their slogan: **PC and SoS cannot capture divisibility arguments** over Fourier-encoded
variables.

Bearing on us: the Lasserre/SOS candidate (the one route partially passing non-localisation)
would, in the natural Fourier encoding over `μ_n`-valued variables, have to reason about exactly
such divisibility structure (binomial factors, block cosets). This does not kill the route — our
question is counting/feasibility at a *satisfiable* system, theirs is refutation of an
*unsatisfiable* one, and their `κ` is an odd prime while ours is 2-power (deferred to their
journal version!) — but it is a second independent signal (after the certified-dual LP-degree
caveat) that **SOS degree requirements grow linearly at challenge shape**. Treat the SOS lead as
double-flagged. Their 2-power case "left to the journal version" is worth one external check.

## 4. Remaining sweep #32 net

- **Toric MM**: isolated-torsion counts are `O_{r,deg}(1)` independent of torsion order — but
  constants are `2^{Θ(r²)}`-ish (Martínez) and our `r = Θ(n)`; also char-0 count on the block-free
  stratum is literally zero (scout item (d)), so nothing to transfer. Closed.
- **DM/automata**: decidability, not counting. Closed as a counting source.
- **Kalev–Ta-Shma**: engine is iterated derivatives + differential equations (Ritt separants),
  not a PV power relation; squaring on `μ_{2^v}` induces neither. The "third encoding via
  multiplicity codes through the fold" shortcut is closed. **Do-not-cite trap recorded**: FRI's
  fold ≠ PV relation ≠ Kalev derivatives — three different engines.
- **The bridge is ours**: no published connection RS-fibres ↔ unit equations / Manin–Mumford.
  Packaging (R★) as "quantitative split-prime toric MM, uniform in ambient dimension" is novel
  framing — relevant for the eventual paper regardless of proof progress.
