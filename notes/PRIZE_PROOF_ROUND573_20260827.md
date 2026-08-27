# PRIZE ROUND 573 — the ELEMENTARY LAYER: the fold as a polynomial identity (`F(t)F(−t) = G(t²)`, Pell in one line), vanishing as an EXTERIOR-POWER symmetry, and the BALANCED-COLOURING obstruction — why the middles are the hard cells, read off a Krawtchouk polynomial

**2026-08-27. Horizon route, answering "can we avoid sums/counting — what is the mechanism seen
from the horizon?"** The campaign's counting lives entirely in its *certificates*, never in its
*lemmas* (Lucas, the teleport B152, the 3-only law B168, the arcsine and collapse identities
B173/B174 are each one to five lines). This round works the elementary layer directly: four
polynomial identities that give the fold, Pell and the pair divisor with no sums at all; a
one-line restatement of what vanishing *is*; and a counting-free obstruction that explains, from
outside the campaign's route, why the open cells sit exactly where they sit. Verification:
`experiments/r573_dictionary.py`, `r573_parity_doubling.py`, `r573_krawtchouk_{roots,arena,uform}.py`.

---

## 1. The polynomial dictionary `[P; verified symbolically m ≤ 5]`

Put `F(t) = ∏_i (1 + t z_i)`, so `e_j = [t^j]F`. Four identities, each one line:

> ### `F(t)·F(−t) = G(t²)` with `G(u) = ∏(1 − u z_i²)` — **the fold**; splitting `F(t) = A(t²) + tB(t²)` gives **`A² − uB² = G`** — **Pell, derived in one line**; **pair-free ⟺ `gcd(F(t),F(−t)) = 1` ⟺ `G` squarefree**; and `Res(A,B) = ±∏_{i<k}(z_i + z_k)` — **the pair divisor**.

`e_j` sits in `A` for `j` even and in `B` for `j` odd: the odd/new-part split (B158(i)) is the
parity of a coefficient index, nothing more. `A` is the `ι`-invariant part and `B` the
`ι`-anti-invariant part (`F_{−U}(t) = F(−t)`). B49/B169's Pell structure and B150(ii)'s resultant
both fall out of `F(t)F(−t)` in a single step; the campaign's `Res` valuation law B149(iv) is L1
applied termwise after writing `t_i + t_k = −ζ^{x_k}·s(x_i − x_k + h)` — reproducing B149(iv)'s
formula exactly, and consistent with B150(i)'s norm lemma `N(t_i+t_k) = ±2^{2^{v₂(c+h)}}`.

## 2. What vanishing IS, in one line `[P; definitional]`

Let `D = diag(z_1,…,z_m)`.

> ### **pair-free ⟺ `spec(D) ∩ −spec(D) = ∅`.  `e_j(U) = 0` ⟺ `spec(Λ^j D) = −spec(Λ^j D)`.**

The configuration is maximally negation-*asymmetric*; vanishing asks its `j`-th exterior power to
be maximally negation-*symmetric*. `Λ^j` is largest at `j = m/2`, which is the first structural
reason the middles carry the content.

## 3. Two corollaries with no counting `[P; verified exhaustively 778/778]`

**(i) Square-doubling — "vanishing = descending", exact.** `e_j(U) = 0` ⟹ the multiset `{z^A}` is
negation-invariant (structure theorem for vanishing sums of 2-power roots of unity, R544 §1), so
squaring collapses each antipodal pair:

> ### every `j`-subset product of the **folded** configuration `πU` occurs an **even** number of times; the characteristic polynomial of `Λ^j(πD)` is a perfect square and its discriminant vanishes — the fold is forced into `C(m,j)/2` subset-product collisions.

**(ii) A sign constraint from a product, not a sum.** `∏_{|A|=j} z^A = Z^{C(m−1,j−1)}` on one side
and `(−1)^{C(m,j)/2}W²` on the other; `χ(−1) = 1` for the quadratic character, so

> ### if `C(m−1,j−1)` is **odd**, then `e_j(U) = 0` forces `Σ_i x_i ≡ 0 (mod 2)`.

Translation shifts `Σx_i` by `mc`, so for **even** `m` this is a genuine invariant. Verified over
all 778 vanishing configurations at `n = 8, 16, m ≤ 6`: zero violations; and the hypothesis is not
vacuous — when `C(m−1,j−1)` is even both parities occur (184 odd / 332 even).

## 4. The balanced-colouring obstruction — and why the residue sits where it does `[P as marked]`

B148's K1 asks whether a matching admits an odd-weight syzygy. Sufficient for **survival**:

> ### if some `S ⊆ [m]` has `|A_iΔB_i ∩ S|` odd for every matched pair, then applying `ψ_S` to any syzygy gives `Σc_i ≡ 0` — **`M` survives K1**. Such an `S` needs equal colour classes, i.e. `[t^j](1−t)^{|S|}(1+t)^{m−|S|} = 0` — **an integer root of a Krawtchouk polynomial.**

In the balanced variable `u = m − 2s` (derived symbolically):

| `j` | `j!·K_j` | integer root ⟺ |
|---|---|---|
| 1 | `u` | `m` even |
| 2 | `u² − m` | **`m` a perfect square** |
| 3 | `u(u² − 3m + 2)` | **`m` even, or `3m − 2` a perfect square** |
| 4 | `u⁴ − 6mu² + 8u² + 3m² − 6m` | — |
| 5 | `u(u⁴ − 10mu² + 20u² + 15m² − 50m + 24)` | — |

Three consequences, all counting-free:

- **`s = 1` is a root ⟺ `m = 2j`** (checked `j < 40`, `m < 200`) — the singleton colouring
  balances exactly at **the middles**. That is why B148's hard cells are the middles.
- **`K_j` is odd in `u` for odd `j`** (`u | K_j`), so at even mass the half-split `|S| = m/2` is
  *always* a balanced colouring:
  > ### the eigenline residue lives at `j = 3`, `m ≡ 2 (4)` — **precisely the locus where this obstruction is identically vacuous by parity.** The residue is not where it is by accident of route.
- Across the residue arena `m ≡ 2 (4)`, `10 ≤ m ≤ 128`, the half-split is the **only** balanced
  colouring for **26 of 30** masses; the exceptions are `m ∈ {22, 34, 66, 86}`, exactly where
  `3m − 2 ∈ {64, 100, 196, 256}` is a square — a conic condition, resonant with B169's Pell conics
  (no identification claimed).

**Lucas and K1 are one polynomial**: `K_j(0;m) = C(m,j)`, so rung 0 is "`K_j` odd at `s = 0`" and
rung 1 is "`K_j` nonzero at every integer `s`". Two readings of the same object.

## 5. Fences

§1's identities are verified symbolically for `m ≤ 5`; each has a two-line proof. §2 is a
restatement, exact. §3 is proved as stated and verified exhaustively at one scale. §4's lemma
direction is **sufficient for survival only**; the converse (no root ⟹ K1 kills) is *not* proved
here — a matching may survive through 2-torsion in `coker ∂`. R575 states it as a conjecture and
**R576 refutes it**. The `K_j` formulas and root criteria are exact.

**The prize is not proved.**

## 6. Next

**(a)** the odd sector in the same elementary language (R574); **(b)** the graph-theoretic reading
of K1 (R575); **(c)** whether the `Λ^j`-symmetry statement admits a Laurent/torsion-coset argument
— `HANDOFF.md` already identifies Theorem A with Laurent for `V^gap`, and B148(iii)'s survivors
were torsion.
