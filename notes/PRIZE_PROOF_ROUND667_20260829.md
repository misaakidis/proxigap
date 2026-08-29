# THE PRIZE — ROUND 667 (2026-08-29): **THE RULER IDENTITY AND THE SHELL COLLAPSE** — one j-parametric phase law for every record, and the invariant stratum of all records compressed into one `2^{κ+1}`-point space

**Script:** `experiments/r667_ruler.py` (all asserts; ruler identity exact for j = 3,5,7,9;
twist collapse κ = 3..8; transport k ≤ 9; shell laws with exact counts at h = 32, 64, 128).

---

## 1. THE RULER IDENTITY `[P + verified]`

For `T` invariant under the twists `σ_d` (`d` odd `≤ j`) and `j` odd, Newton mod 2 collapses —
all power sums become `p_i = f^{2^{v₂(i)}}` — to **one law with ruler-sequence exponents**:

> ### `e_j(T) ≡ Σ_{i=1}^{j} e_{j−i}(T) · f^{2^{v₂(i)}}  (mod 2)`.

`j = 3` recovers `e₃ = f(1 + f² + e₂)` — the entire R663–R666 theory is the first instance of a
single j-parametric equation. The rung index enters *only* through how many Witt components
`e_{j−i}` the convolution reaches: the digit-block schedule, now visible in one formula.

## 2. THE TWIST COLLAPSE `[P]`

**`⟨3,5⟩` is the full unit group mod `2^κ`.** So while rung 3's invariant stratum is the
⟨3⟩-orbit lattice (2κ−1 objects), **every record `j ≥ 5` has its invariant stratum on the SHELL
LATTICE**: `z`, `g`, and the full shells `S_t = {v₂ = t}` — κ+1 objects. Two consequences:

- **higher records are more rigid, not less** — the invariant habitat shrinks as j grows;
- **a shell selection is the binary numeral of its mass** (`|S_t| = h/2^{t+1}`, one bit each):
  the invariant stratum of every record is literally the space of mass numerals, and the phase
  conditions are digit conditions on the numeral — the gate (Lucas staircase) reappearing as the
  exact invariant-stratum law. Digit 0 verified: `C(mass, j)` even for 100 % of solutions.

## 3. TRANSPORT EXTENDS TO EVERY RUNG `[P]`

`e_k(2S) = φ(e_k(S))` for all `k` (asserted `k ≤ 9`) — R666's smallest-dimension induction
applies verbatim at every record: prove each shell law once at its smallest stable κ, transport.

## 4. THE SHELL LAWS `[M — exact at h = 32, 64, 128]`

| record | invariant collisions | count (exact, 3 conductors) | structure |
|---|---|---|---|
| j=3 | every nonempty selection | `2(2^{κ−2}−1)` | anchor dichotomy: deepest shell XOR both fixed points `[asserted]` |
| j=5 | two deepest shells never both present | `4(2^{κ−3}−1)` | trichotomy of fixed-point options |
| j=7 | **first record with λ=1 solutions** (odd mass) | `8(2^{κ−3}−1)` | four fixed-point classes |
| j=9 | | `8(2^{κ−4}−1)` | |

## 5. WHAT THIS SIMPLIFIES

The record ladder no longer needs per-j theories. One identity (§1), one lattice (§2), one
transport (§3); each record's invariant law is a finite digit-computation on mass numerals,
provable at the smallest stable dimension. The j-parametric derivation of §4 from §1 plus the
shell Witt ledger (`e_i` of shell unions are binomial monomials) is the queued closing step —
it would be the **anchor law for every record at once**, and the natural bridge to the
bracket-entry rungs `2^{s−1}+1` the staircase consumes.

**Open:** the §4 derivation; the cherry strata per record (non-invariant part — for `j ≥ 5` the
defect vocabulary is unit-orbit-relative); the kill layer per record rides the known digit-block
schedule. **The prize is not proved.**
