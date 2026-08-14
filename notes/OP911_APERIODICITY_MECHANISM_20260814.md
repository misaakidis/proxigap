# The comb/gas check resolves, exactly: every char0-deviation is provably aperiodic on 2-power domains
**2026-08-14.** Follow-up to `OP911_VS_COMB_GAS_20260814.md`, which named a concrete decisive
check: are the accident-spectrum witnesses periodic (`μ_g`-fibre, Cho26's Theorem 9.2 sense) or
aperiodic? Ran it (`experiments/accident_periodicity_20260814.py`,
`notes/data_accident_periodicity.txt`). The answer turned out to be **provable outright**, not
just measurable — and the measurement (280/280 witnesses at every named `(16,1)` accident prime,
20/20 spot-checked at `(32,1)` including at the exact `P_max`) confirms the proof to the last
digit. HANDOFF untouched.

---

## 1. The mechanism (a one-paragraph proof)

For `M = 2^a` a pure 2-power, `char0(M)` counts exactly the sign patterns `η ∈ {±1}^M` invariant
under the shift `c ↦ c + M/2 (mod M)` — that is the top-level pairing of the `char0` recursion
(`CHAR0_CLOSED_FORM_20260814.md` §1: `S = 0 ⟺ B_u = B_{u+2^{a−1}}` for every `u`, which at the
pure-2-power cell `m=1` reads `η_c = η_{c+M/2}`). The shift `c ↦ c+M/2` generates the subgroup
`{0, M/2} ≤ ℤ/M`. Because `ℤ/M` is cyclic of prime-power order, its subgroup lattice is a **chain**
`{0} ⊂ {0,M/2} ⊂ {0,M/4,M/2,3M/4} ⊂ ⋯ ⊂ ℤ/M`, so `{0,M/2}` is the **unique minimal nontrivial
subgroup** — contained in *every* nontrivial subgroup. In Cho26's Theorem 9.2 language, the
periodicity scale `c(S)` of a support `S = {c : η_c = 1}` satisfies:

> `c(S) ≥ 2  ⟺  S` invariant under `{0,M/2}`  `⟺  η_c = η_{c+M/2}` for all `c`  `⟺  η` is a
> `char0`/comb pattern.

**Contrapositive: every accident** — every `η` with `η_c ≠ η_{c+M/2}` for *some* `c` (the definition
of a nonzero pairing vector `w`, hence of `gas ≥ 1`) — **has `c(S) = 1`, i.e. is aperiodic in
Cho26's exact sense, by pure group theory, with no per-instance check required.** The comb is not
merely *analogous* to the periodic bucket on a 2-power domain — it is *provably* the periodic
bucket's coarsest nontrivial class, and the accidents are provably confined to the complement.

## 2. Verification against the actual witnesses

`experiments/accident_periodicity_20260814.py` reconstructs, for every named accident prime, the
actual nonzero pairing vectors `w` (exact meet-in-the-middle on the `M/2`-dimensional ternary
space, not the earlier full `3^{M/2}` enumeration — cheap enough to run per-prime on demand), turns
each into a witnessing `η` (two independent branch choices for the zero coordinates of `w`, to rule
out a branch-dependence loophole), and computes the exact stabilizer `c(S)` in `ℤ/M`.

- **`M = 16`, all 11 named accident primes** (`17,97,113,193,241,337,353,401,433,577,881`):
  **280/280** witness reconstructions have `c(S) = 1`, both branches, no exceptions.
- **Control**, `p = 1009` (not in the spectrum): 0 nonzero witnesses found, as required.
- **`M = 32` spot check** at `p = 262337` (the smallest named accident) and `p = 1,568,247,649`
  (`P_max`, the largest): **20/20** witnesses, `c(S) = 1` throughout.

No exception anywhere. The mechanism is exact, not merely typical.

## 3. What this buys against Open Problem 9.11 — and what it doesn't (yet)

**If** the `char0`/`W(M,1)` object's `η`-support genuinely translates into Cho26's MCA
witness-agreement-set object — the identification flagged as *open* in
`OP911_VS_COMB_GAS_20260814.md` §3 and **not resolved by this experiment** — then combining §1's
mechanism with the closed accident spectra gives something *stronger* than Open Problem 9.11 asks
for. Their conjecture wants a polynomial bound on aperiodic bad-slope count, per field. Our result
would instead say: **on a pure-2-power domain (exactly the prize's own `n = 2^{20}` convention),
the aperiodic bucket is identically empty for every prime beyond an explicit, finite, already-
computed `P_max`, and populated at only finitely many named primes below it, each with an exactly
computed multiplicity** — not "polynomially many," but "provably zero, all but finitely often."

**What this experiment does *not* establish**, stated plainly:

1. **The `η`-support ↔ MCA-witness identification remains open.** This result sharpens what that
   identification would deliver (a clean, provable, now-verified mechanism rather than a bare
   empirical coincidence) but does not itself prove the two objects coincide. That is still the one
   remaining step between "suggestive parallel" and "partial answer to Open Problem 9.11."
2. **Scope is `D = 1`.** The `char0(M)` machinery built this session is specifically the `D=1` cell
   of `W(M,D)`; Cho26's aperiodic bucket is stated for a general-dimension RS code `RS[F,D,k]`.
   Extending `char0` to `D > 1` — i.e. finding the analogous closed form and periodicity mechanism
   for higher-dimensional codes — has not been attempted and is a real gap, not a formality.
3. **The chain-lattice argument is specific to `M` a pure 2-power.** It does not obviously extend
   to Cho26's general divisor lattice (`a | n` for composite `n`). This costs nothing for the
   prize's own instance (`n = 2^{20}` is a pure 2-power by construction) but means the mechanism
   as stated is narrower than Cho26's own generality.

## 4. Concrete next step

Formalize (or refute) the `η`-support ↔ MCA-witness dictionary directly: construct the explicit
pair of RS codewords (or the received line) whose agreement set on `μ_M` *is* the accident's
`η`-support `S`, verify Cho26's Definitions 2.1/2.2 apply to it as an actual CA/MCA-bad witness (not
just a cyclotomic coincidence), and check whether the periodicity scale computed here is the *same*
`c(S)` that would enter their Theorem 9.2 classification for that witness. That is the one link
needed to promote this from "the same mechanism, independently discovered and now provably
connected" to an actual, citable partial resolution of Open Problem 9.11 on smooth cyclotomic
domains. HANDOFF untouched per instruction.
