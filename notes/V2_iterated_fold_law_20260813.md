# THE EXACT v₂ LAW — the ramified prime computed in closed form
**2026-08-13.** Derives the iterated-fold law behind the `v₂` quantization observed in
`PFREE_universal_discriminant` §4 (R2). **The law is proved, in three elementary steps, and
verified with zero mismatches** — exhaustively over all `3^8 − 1` vectors at `n = 16` and on
8 992 cells at `n = 32`. Code `experiments/v2_fold_law.py`, data `notes/data_v2_fold_law.txt`.
HANDOFF still untouched per instruction.

---

## 0. The law

Let `n = 2^b`, `ζ = ζ_n`, `π := 1 − ζ` (uniformizer of the **unique, totally ramified** prime
above 2 in `ℚ(ζ_n)`), and `x = Ψ(ε) = Σ_{β<n/2} ε_β ζ^β` with `ε` not identically even. Then

> ### THEOREM V [PROVEN]
> **`v₂(d₁(A)) = v_π(x) = min{ k ≥ 0 : m_k := Σ_β ε_β·C(β,k) is odd }`**
> `= min{ k : #{β ∈ supp(ε) : β ⊇ k} is odd }`   (bitwise containment, by Lucas)
> `= min{ k : (ζ-transform of supp(ε) mod 2)(k) = 1 }`.
>
> In words: **`v₂` of the universal discriminant is the smallest bit-pattern `k` covered by an
> odd number of support elements of the fold vector.** It depends only on `supp(ε) mod 2` —
> signs are invisible — and it is bounded by `n/2 − 1`.

## 1. The derivation — three steps, all classical in method

**Step 1 (total ramification collapses the norm to one valuation).** `2` is totally ramified:
`(2) = 𝔭^{φ(n)}`, `𝔭 = (π)`, residue degree 1. `𝔭` is the unique prime above 2, hence
Galois-stable, so `v_𝔭(σx) = v_𝔭(x)` for every `σ` and
`v₂(N(x)) = v_𝔭(N(x))/v_𝔭(2) = φ(n)·v_𝔭(x)/φ(n) =` **`v_𝔭(x)`**. One valuation, no product.

**Step 2 (the binomial-moment expansion is exact and finite).** Substitute `ζ = 1 − π`:
`ζ^β = Σ_{k≤β} C(β,k)(−π)^k`, so
> **`x = Σ_{k=0}^{n/2−1} (−1)^k m_k π^k`,  `m_k = Σ_β ε_β C(β,k)` — the binomial moments of `ε`.**

The term `k` has valuation `k + φ(n)·v₂(m_k)` (since `v_π(m) = φ(n)v₂(m)` for `m ∈ ℤ`). Every
term with `m_k` odd has valuation `k < n/2 = φ(n)`; every term with `m_k` even has valuation
`≥ φ(n)`. Among odd-`m_k` terms the valuations are distinct integers, so **the minimum is
attained uniquely** and the ultrametric inequality is an equality:
`v_π(x) = min{k : m_k odd}`. Totality: the matrix `C(β,k)` is unitriangular, hence invertible
over `ℤ` — so all `m_k` even ⟺ all `ε_β` even, excluded by hypothesis. ∎

**Step 3 (Lucas turns it combinatorial).** `C(β,k)` is odd iff `k ⊆ β` bitwise (Lucas). So
`m_k mod 2 = Σ_{β ⊇ k} ε_β mod 2` — **the zeta transform of `supp(ε) mod 2` over the subset
lattice of bit positions**. ∎

**Why this is "the iterated fold."** The zeta transform factors coordinate-wise over the
`b−1` bit levels: at each level it is the unsigned fold `(f₀, f₁) ↦ (f₀+f₁, f₁)` mod 2. So the
full tower is: **one signed fold over ℤ** (the program's `ε_β = 1_A(β) − 1_A(β+n/2)`, level
`b`) **followed by `b−1` unsigned folds mod 2** (levels `b−1, …, 1`), and `v₂` reads off the
first level at which the folded parity is odd, ordered by the *integer value* of the bit
pattern. The signed fold computes *whether* `d₁` vanishes (Theorem A); the unsigned folds
compute its *2-part* exactly.

## 2. Corollaries — every observed quantization, derived

- **(k = 0) The parity law** (`PFREE` §4): `m₀ = Σε_β`, so `v₂ = 0 ⟺ Σ|ε_β|` odd. ✓
- **Pair law.** `|supp| = 2`, elements `β₁ ≠ β₂`: `k` is covered by exactly one iff `k ⊆ β_i`
  with a bit outside `β₁∧β₂`; every bit below the lowest differing bit `t` is either common or
  absent from both, so the minimum is the single bit: **`v₂ = 2^t`, `t` = lowest differing
  bit.** Hence `{1, 2, 4}` at `n = 16` — *powers of two only, never 3* — with counts in ratio
  `4:2:1` (the distribution of `t`). ✓ Both exactly as measured (64:32:16 per sign class).
- **The gap at 4 for `|supp| = 4`.** `v₂ = 4` needs `ê(1) = ê(2) = ê(3) = 0` and `ê(4)` odd.
  The first three (with `ê(0)`) say the projection of `S` to the bottom two bits is even in
  every class; since each residue class mod 4 has exactly one representative in each half of
  `{0..7}`, evenness forces `S` to be a union of pairs `{c, c+4}` — and then `#{β ∈ S : bit 2}`
  = #pairs = 2, even, contradicting `ê(4)` odd. **`v₂ = 4` is impossible at `|S| = 4`.** ✓
  (Measured menu `{1,2,3,5,6}`.)
- **Full support.** `ê(k) = 2^{(b−1)−|k|} mod 2 = 1` only at `k = n/2 − 1` (all ones):
  **`v₂ = n/2 − 1` exactly** — the measured `2^7 = 128` at `n = 16` (all 256 cells) and
  `2^{15} = 32768` at `n = 32`. ✓
- **Complement symmetry.** `ê_{S^c} = ê_{full} + ê_S mod 2` and `ê_{full}` is supported at
  `k = n/2−1` only, so `S` and `S^c` have the same minima below `n/2−1` — which is why the
  `|S| = 6` menu `{1,2,4}` equals the `|S| = 2` menu. ✓
- **Uniform bound.** `v₂(d₁(A)) ≤ n/2 − 1` always: **the ramified prime carries at most
  `2^{n/2−1}` of the universal discriminant**, attained exactly at full fold support.

## 3. Verification — zero mismatches

| check | scope | result |
|---|---|---|
| law vs `v₂(norm)` | all `3^8 − 1` vectors, `n = 16` (norms by exact integer determinant) | **0 mismatches** |
| law vs `v₂(norm)` | `n = 32`: all `\|S\| ≤ 3` with all signs + 4000 random | **0 / 8992** |
| sign-independence | all 255 support classes × all signs, `n = 16` | **0 violations** |
| pair law `2^t` | all pairs, `n = 32` | OK |
| full support `= n/2−1` | `n = 16, 32` | `128 = 2^7`, `32768 = 2^{15}` ✓ |

The achievable-`v₂` table by support size (`n = 16`), now fully explained:
`|S|` odd → `{0}`; `|S| = 2, 6` → `{1,2,4}`; `|S| = 4` → `{1,2,3,5,6}`; `|S| = 8` → `{7}`.

## 4. What the law buys the program

1. **Conjecture R's structural half is now a theorem.** The 2-part of the universal
   discriminant is a closed-form, sign-blind, bounded (`≤ 2^{n/2−1}`) function of the fold
   silhouette. On the arithmetic incidence divisor `𝒯` (`PFREE` §5), **the fibre over the
   ramified prime is completely computed.** What remains of Conjecture R — and of the whole
   program — is only its gas half: the split primes are annealed. The structure/gas split is
   now literally *computed at 2, conjectured elsewhere*.
2. **A second exact invariant for free.** The same three steps compute `v_π` of *any*
   `ℤ`-combination of roots of unity — in particular `v₂(d_i(A))` for every window index `i`
   (replace `β` by `iβ mod n` and refold), and the `v₂` of the γ-differences in L2's
   difference-set analysis. Anywhere the program meets a cyclotomic integer, its 2-part is now
   one zeta-transform away.
3. **A sharpened falsifiable prediction.** Since the 2-mass is bounded by `2^{n/2−1}` per
   subset while split masses are `~C(n,j)/P` per prime, the universal discriminant's
   factorization is *asymptotically all gas*: the crystal is measure-zero in `Δ` yet carries
   all the structure — a precise form of "the crystal is the boundary term".
4. **Method note.** Steps 1–3 are Kummer-era tools (total ramification, `π`-expansion, Lucas);
   nothing here is new *as method*. The value is the exact closed form in the program's fold
   vocabulary and the closure of every measured gap — the `PFREE` note's queued exercise is
   discharged with nothing left unexplained.

**Fences.** Theorem V assumes `ε` not identically even (for subset-folds, automatic unless
`A` is crystal, where `d₁ = 0`); for general integer `ε`, `v_π = φ(n)·v₂(content) + law on
`ε/2^{v₂(content)}`. The `n = 32` verification is sampled (all small supports + random), not
exhaustive; the proof is general, the sampling guards the implementation. The gap-at-4
derivation is specific to 3 bit-levels as written; its general-`n` analogue (which minima are
achievable at each support size) is a clean combinatorial question about zeta transforms —
open, and now purely combinatorial.
