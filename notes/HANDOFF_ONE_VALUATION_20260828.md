# HANDOFF — ONE VALUATION, TWO BLOCKS (state and direction as of R637, 2026-08-28)

**The operative handoff for the safety side.** Supersedes the working list of
`HANDOFF_THE_UNIVERSAL_EQUATION_20260827.md` (R586–R626); that document and
`SYNTHESIS_THE_ONE_MERGE / THE_FOUR_LAYERS / THE_PROTOCOL_DICTIONARY` remain the arc records,
together with `notes/PRIZE_PROOF_ROUND586..637` and `experiments/r586..r637_*`. `CHAIN.md` is banked
through B187; **R586–R637 are not yet banked as B-items** — pending, to be done only on instruction.
Scope constraint, unchanged and still met: **digital/ultrametric only — no masses, no counting
against an archimedean place, no residues at other primes.**

---

## I. The state in one paragraph

The safety theorem for `j = 3` is **one congruence**: `e₃(U) ≢ 0 (mod 4)` for every pair-free
`U ⊆ μ_{2h}`. `ℤ[ζ_{2h}]` localised at `𝔮` is a **DVR** — uniformizer `w = 1−ζ`, residue field
`𝔽₂`, `v(2) = h` — so what the campaign called "digits" and "depths" are one expansion, and the
"four layers" are two blocks of one valuation: `v < h` (layer 3) and `v ∈ [h,2h)` (layer 4). The
identity `(−1)^ε = 1−2ε` splits the congruence in two lines into a **word-free first digit** and a
**word-linear second**, with no Newton identities, no carry vector and no mass sieve; the second
digit's operator is the **differential of the record**, `Φ = de₃|_S`, whose Euler relation
`Φ(f) = 3e₃ = e₃` is exactly the vanishing. **Layer 4 is now proved on the known habitat** (R636):
in the depth basis — where `v(g) = \min\{k : \#\{s ∈ S : s ⊇ k\}` odd`\}` by Lucas — the `σ₃`-coboundary
depths `k+\mathrm{lowbit}(k)` are always **even**, so the pivots of `Φ` below 6 are `\{2,4\}` and the
kill is **three digits of `e₃/2`: depths 0, 4 and 5**. Layer 3 has been reduced (R637) to a single
sentence about the fold. Separately, at a **different prime**, the per-prime residue (TIV) was made
quantitative, its arena settled at rank 128, and a verifier built.

## II. THE TARGET — one sentence

> ### **THE PARITY DICHOTOMY.** *Every collision has a parity class of `ℤ/h` that is empty or complete in `S`.*

Verified on the **complete censuses** at `h = 8` (4/4) and `h = 16` (40/40) — all supports with
`|S| ≥ 3`, not just the habitat — and on the whole `h = 32` habitat (192/192). Equivalently: one of
`v(f_e), v(f_o)` is `h` (empty) or `h−2` (complete). It is a statement about the **fold**, not about
balls: *one fibre of the fold is either untouched or fully occupied.*

**Why it is the target.** R637 §1 proves the collision equation splits exactly,
`σ₃f_e = f_e(E+f_e²)` and `σ₃f_o = f_o(E+f_o²)` with the same `E = e₂(S_e)+e₂(S_o)`; and R637 §3
proves that *granting the dichotomy* the classification descends exactly, `S_o` complete giving
`ε(E) = 1` (so `|S_e| ≡ 2,3 mod 4`) and `e₃(A) = |A_e|Z_{od} + |A_o|Z_{ev}` at half conductor with
`A = S_e/2`. So the dichotomy is the only thing between two proved halves. It subsumes what R627's
realization theorem was carrying on the layer-3 side; the value-unification half of that target was
discharged in R629.

**The attack.** R637 §1's corollary: if both `f_e, f_o ≠ 0` then `E+f_e²` and `E+f_o²` are both
units differing by `f²`, and `|S_e| ≡ |S_o| (mod 2)`. Add the measured `f_e·f_o = 0` (item 3 below).

## III. The proved inventory (pointers)

**Frame.** DVR / one valuation, layers = blocks, `\mathrm{safety} = e₃ ≢ 0 (4)` (R634 §§1–2).
The split `e₃(U) ≡ E − 2Σ_s ε_s D_s (mod 4)` from `(−1)^ε = 1−2ε` (R634 §3) — this **retires**
carries, Newton-as-entry-point and the mass sieve as a theory.
**Coordinates.** Lucas: `x^s = Σ_{k⊆s}w^k`, so depth = binary containment and
`v(g) = \min\{k : N_k` odd`\}` (R635 §1); socle `Z = w^{h−1}`, `v(𝟙_B) = h−2^a`,
`v(x^p+x^{p'}) = 2^t`, hence **`v(f) = 2^t`** (R635 §2).
**Layer 4, on the habitat — PROVED.** `Φ(P) = σ₃P + e₂P + fP²` is `𝔽₂`-linear and *is* the node
equation's operator (R633 §3); `Φ(π_8 f) = 0` by Euler (R633 §4, R634 §4); coboundary depths
`k+\mathrm{lowbit}(k)` are even (R635 §3); parity split ⟹ `f_ef_o = 0` ⟹ **`e₂` is a square** ⟹
`η = e₂+1` has no odd `w`-digits (R636 §§1–2); explicit digit formulas and
**`v(Φ(P)) ∈ \{2,4\}` or `≥ 6`** (R636 §§3–4). Kill = three digits.
**Protocol dictionary.** Carry = the DEEP-ALI quotient `Ẽ₃ \mathrm{div}(y^h−1)` (R628 §3); the DEEP
query is a node of the dual ball tree and the `⟨3⟩` sampler has **zero entropy** = R599's filter
(R628 §4); **batching is provably unavailable** (R628 §6) — the structural reason the kill was ever a
case analysis; the Merkle layer is arithmetic, not cryptographic.
**Certifier law.** Clauses 2–3 proved by the four-piece split; `W = [t=a+1]`; the complement class in
six lines (R629). Handoff items 2 and 3 of the previous handoff: **closed**.

## IV. Open items, in order

1. **The parity dichotomy** (§II). The campaign's single remaining structural statement for terminal
   `j = 3`.
2. **Close the descent.** R637 §4's honest negative: the shifted targets
   `c_eZ_{ev}+c_oZ_{od}` do **not** inherit the dichotomy (at `h = 16`: 65/65/33 solutions with
   48/48/32 violations, against 40 and **0** for the zero target). Find what they satisfy instead, or
   an invariant the descent preserves and they violate. *Do not extrapolate from `h = 8`, where all
   four targets satisfy it — a small-conductor coincidence of the kind B137 warns about.*
3. **`f_e·f_o = 0`** on every collision — measured everywhere, wants its own proof; may be a corollary
   of 1 or independent of it.
4. **Odd records `j = 5, 7`** — now reduced to their **layer-3 half only**: the columns
   `D_s = Σ_{i≤j}x^{is}e_{j−i}`, the operator `Φ_j(P) = Σ_i e_{j−i}σ_i(P)`, the kernel vector
   `π(f)` and the truncation are all `j`-uniform (R633 §8).
5. **Per-prime (a different prime — see §V).** Point `fpylll`/`g6k` at the three bases emitted by
   `experiments/r632_tiv_verifier.py --emit-basis` for Stark252 / BN254 / BLS12-381: `δ₀ ≤ 1.0083` at
   rank 128, hours of compute, not mathematics. R630 §7's `2^{−37.6}` density puts the prior strongly
   on "free".
6. Outside the tower, unchanged: the assembly document and the per-prime finite check; **bank
   R586–R637 as B-items when instructed**.

## V. The two places — keep them apart

The safety story lives at **two different primes and they share nothing but the ring**.
At `𝔮` (ramified, above 2): the digital tower — one valuation, no prime `p` ever appears.
At `𝔭` (split, above `p`): TIV — a lattice question (shortest vector, subset-sum density, BKZ).
Carrying both under the word "safety" was a large part of what made the campaign hard to hold.
**Settled on the second side (R630–R632):** the arena is conductor 256 / **rank 128**, set by the
budget (`N^* = n/(a^*−1) = 2A/H`), so `L = ½\log_2|F|` at the menu row and the question is
**scale-invariant** — the norm certificate can never bite above 32-bit fields, the pigeonhole never
bites, the heuristic margin is always `0.2075\log_2|F|` bits. BabyBear, KoalaBear and Goldilocks
**provably admit TIVs** at rank 128, with explicit witnesses; Mersenne31 has no conductor-256 domain
at all. What moves the residue is the **rate**: at `ρ = 1/16`, `a^* = 2049` gives rank 256 and the
heuristic predicts TIVs. A TIV existing does **not** break safety (B150(iv): the *failing difference*
must be a TIV, not conversely) — it kills the blanket certificate.

## VI. Method notes for the successor

- **Coordinates over force**, four more times this arc: cosets → the `w`-adic filtration; four value
  laws → one split by `|T ∩ P|`; an `m×h` system → an 8-dimensional operator; Newton+carries+masses →
  one congruence mod 4. *When a proof grows regimes, suspect the coordinates.*
- **Work in `ℤ[ζ_{2h}]` with points `±ζ^s`, not in the group ring with integer representatives.**
  `ζ^{ΣT}` has no representative to choose, so there is no carry to track.
- **Work in the `w`-basis (depths), not the `x`-basis (positions).** Lucas is the bridge; four
  valuations become one-liners.
- **Measure → pattern → prove still works, and the measuring is load-bearing.** Five corrections were
  owned this arc (float Gram–Schmidt silently failing at 31-bit entries; `K` used for two elements;
  the per-prime target stated backwards; the `L = 64` branch from a mislabelled rung; the rank-2 fact
  attributed to `Φ ≡ σ₃+1`) — **four of the five were caught by measurement, not by reasoning.**
- **Beware small conductors.** `h = 8` satisfies the dichotomy for all four targets and `h = 16` does
  not; B137's calibration warning is live.
- Older filters still apply unchanged: Galois-equivariance (R599), identities pin but never refute
  (R600), parity shadows collapse (R606/R613).

**The prize is not proved.** Distance at handoff: the parity dichotomy, then the descent's closure,
then the odd-`j` layer-3 half — after which layer 4 (proved) and the assembly follow, with the
per-prime side a separate compute task at a separate prime.
