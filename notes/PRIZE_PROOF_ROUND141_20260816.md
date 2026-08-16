# THE PRIZE — ROUND 141: the Jo26 audit, and Theorem 141-A — the rung-4 closure made rigorous and Jo26-free

**2026-08-16.** Prompted by the observation that [Jo26] (ePrint 2026/891) is not peer-reviewed and
might be wrong in parts. Two deliverables: the exact dependence audit, and the completion of
R140's chain into a theorem that uses nothing from [Jo26].

## 1. The Jo26 audit

Grep of the corpus:

| document | uses [Jo26]? | exposure |
|---|---|---|
| `THE_REDUCTION.md`, `SYNTHESIS_111_131` | **no** (0 hits) | none — Theorems A/B, 132-A, RSD chain, R140 are pure counting |
| R76 (Theorem R-A, "alphabet no-go") | **yes, load-bearing** | already flagged there: *"quoted, not read at source"* |
| R83 (fold bijection) | yes, in the proof | same flag applies |
| R113 | remark only | cosmetic |
| R139 (fold-induction scheme) | yes — the "lossless interleaved step" | **removed this round**: for the class-count surrogate the two-level Theorem A does the same job by direct counting; the all-words scheme's step is now stated as *"interleaved step, losslessness conjectural pending [Jo26] verification or an independent proof"* |
| ORCH-era notes | yes (routes) | historical |

**Conclusion: the critical path — everything feeding the residual, the RSD reduction, and the
rung-4 closure — is Jo26-free.** If [Jo26] fell entirely, the losses would be R76's alphabet no-go
and one route in R83; no number in the reduction would move.

## 2. Theorem 141-A (rigorous, Jo26-free)

> **Theorem 141-A.** For the prize parameters (`n = 256`, `k = 128`, `s = 131`, any prime
> `p ≡ 1 (mod 256)`), and any `(λ₁, λ₂) ∈ 𝔽_p²`:
> ### `N₄(λ₁,λ₂) ≤ 2^{3.84}·√2·C(63,32)·(1 + 2^{−57})·ρ_{2^{−1/2}}(ι(𝔭)) ≤ 2^{64.0}·ρ_{2^{−1/2}}(ι(𝔭))`.
> Consequently, **under the RSD stable-lattice conjecture** (applicable by Theorem 132-A;
> `ρ_{2^{−1/2}}(ι(𝔭)) ≤ 2^{1.53}` at `s₄ = 0.757`):
> ### `N₄ ≤ 2^{65.5}` — the `δ = 124/256` rung carries no attack, with **61.5 bits of margin**.

**Proof structure** (every step now either proved here, verified exactly, or a named citation):

1. **Two-level decomposition** [R140 §A; verified `==` brute force at three primes]:
   `N₄(λ₁,λ₂) = Σ_{u: syn_α(u)=λ₁} Inner(u, κ(u,λ₂))`, the inner count a fixed-weight binary class
   over the `β = α²` domain.
2. **Slot disjointness** [proved this round]: each level-2 slot `j ∈ [0,64)` (pair `{i, i+64}`,
   `β^{i+64} = −β^i`) is *intact* (both indices in `Z(u)`: deviation alphabet `{−1,0,1}` at cost
   `2^{−1}` per unit norm), *widowed* (one index: alphabet `{−1,0,1}` at cost `2^{−1/2}`), or
   *dead*. **No slot is shared** — the earlier collision worry is structurally impossible.
3. **Certificate separation**: two fiber solutions differ by a nonzero vector of `ι(𝔭₂)`, which
   has `‖·‖² ≥ p^{2/64} = 250.5` (Theorem 132-A rank-1 for `ℚ(ζ_128)`, i.e. AM–GM + norm — citable
   as classical). With exact `ℤ^{64}` shell counts [R140 §B]: the fiber's heavy tail is
   `≤ 2^{0.5k − 57.9}`, and multiplied by the outer weight `q₄^k` it is `≤ 2^{−57.9}` **for every
   `k`** — the widow discount `2^{0.5k}` is exactly cancelled by the outer nome. This is the
   step R140 asserted; it is now proved.
4. **The binomial majorant** [FACT 1, exact scan over the full prize range
   `k ≤ 127, δ₂ ≤ k/2, k₂ ≤ 40, d ≤ 40`]:
   `C(P−k₂, (W−k₂−d)/2) ≤ 2^{3.832}·C(63,32)·q₄^{k−1}·q₂^{k₂}·q₄^{d}`, the maximum attained at
   `(k,δ₂,k₂,d) = (45,21,40,3)` — the fudge is a bounded constant, not a growing loss.
5. **Banaszczyk twice** [standard]: once over the inner fiber (level-2 lattice), once over the
   outer ternary sum (`Σ_{u: syn λ₁} q₄^{k(u)} ≤ ρ_{q₄}(ι(𝔭)+t) ≤ ρ_{q₄}(ι(𝔭))`).
6. **End-to-end validity check** [FACT 2]: the same assembly at `n = 16` with its own constants
   (level-2 certificate `p^{1/2}`, exact `ℤ⁴` shells, exact `ρ` by enumeration) is **valid at all
   three primes** (bounds 108290 / 1424 / 664 against exact maxima 17 / 4 / 3) — loose at tiny
   `p` exactly because the small-`p` certificate is weak, as expected; validity is what was being
   tested, and the prize-scale kill is `2^{−57.9}`, not `2^{+4}`.

**Corrected numbers** (the fudge costs 3.8 bits against R140's estimates): conditional margin
`65.3 → 61.5` bits; the unconditional requirement is now
### `ρ_{2^{−1/2}}(ι(𝔭)) ≤ 2^{63.0}` (Open 140-A′), proved `2^{133.8}`, gap `70.8` bits.
Rung 4 remains the programme's sweet spot (`70.8` against rung 3's `99.6`).

## 3. What this changes strategically

- The **conditional ladder is now theorem-grade at two rungs**: `t=3` (margin 2.85, R111/R132) and
  `t=4` (margin 61.5, this round) — both `≤` RSD, no other conjecture, no unreviewed source.
- The **backtracking answer** to "prove to the 2nd-last rung": within the class-count surrogate,
  done modulo RSD; unconditionally, one explicitly stated inequality (140-A′) short.
- The all-words safety quantifier (LANDING's full `ε_mca`) remains open at every rung, as before;
  its fold-induction scheme now carries the honest Jo26 flag.

## 4. Fences

§1's audit is a grep plus reading of the flagged passages, not a re-verification of [Jo26]'s
proof; R76/R83's conclusions should be treated as conditional on [Jo26] until it is read at source
or re-proved. §2's step 4 was first scanned at `k₂, d ≤ 40` (max on the boundary), then **re-run over the full
range `k₂, d ≤ 64`: the fudge is `2^{3.8314}` exactly, unchanged** — the maximum is attained at
degenerate ties (`(45,21,40,3)` and `(3,0,61,3)`) and does not grow; caveat settled. Step 3's cancellation is exact
arithmetic. FACT 2's `ρ` used an enumeration box `B = 3`; contributions outside are dominated.
The theorem bounds `max_{λ₁,λ₂} N₄` — the programme's `ε_mca` surrogate (LANDING C.5–C.7 families
are these classes); it is not the all-words statement. **The prize is not proved.**
