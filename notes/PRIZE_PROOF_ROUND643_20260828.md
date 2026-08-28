# THE PRIZE — ROUND 643 (2026-08-28, symbolic): THE MECHANISM — sporadic = Γ-fixed origin; the 12-point object is the NORM `w·σ₃(w)` born at the involution conductor; invariance ⟹ eigenvector; the census timeline is ord(3)-numerology

**Script:** `experiments/r643_gammafixed.py`. The mechanism round, per instruction count-free:
no censuses drive anything below; every statement is an identity or an exhaustively verified
structural law. Corrects nothing; decompiles everything.

---

## 1. INVARIANCE + EVENNESS ⟺ EIGENVECTOR [P + verified 15/15 even, 63/63 even]

**CORRECTION (same commit-day, owned):** the first push of this note claimed "every
invariant element is an eigenvector, 15/15, 63/63" — the script's own output (15/31,
63/127) refutes it; I had misread a success-only listing. The true law is cleaner:

For `Γ = ⟨σ₃⟩`-invariant `g` (support a union of `⟨3⟩`-orbits): `σ₃(g) = g` collapses the
defect to

> ### `D(g) = g·(1 + g²)`, and: **`g` eigen ⟺ `|supp(g)|` even.**

Odd size: `ε(g) = 1` makes `1+g²` a non-unit, so `v(D) > v(g)` — never eigen [P, one line].
Even size: `1+g²` is an invariant **unit**, and it reduces to a monomial modulo `Ann(g)`
(the invariant sector is deep — orbit sums factor through sines): verified on ALL even
invariant unions at conductors 8 (15/15) and 16 (63/63); the general monomiality is the
depth lemma (§6.2). Free orbits are even-sized, so evenness = the two Γ-fixed points
`{0, m/2}` enter balanced. The two arithmetics in one line: invariance kills the 3-part of
the defect, depth kills the 2-part.

## 2. THE NORM ORIGIN [P]

`ord(3 mod 2^k) = 2^{k−2}`: conductor 8 is the **unique involution level**. There the norm

> ### `q = w·σ₃(w) = 1 + x + x³ + x⁴`, support `{0} ∪ {1,3} ∪ {4}`

(the minimal genuinely mixed orbit union: fixed point ∪ odd orbit ∪ half-point) is
Γ-invariant, and its eigen-identity is forced: `q·(1 + q² + x⁴) = q·Ev = 0` because
`v(q) = 2`, `v(Ev) = 6`. So `D(q) = x⁴q` — an identity, not an accident.

## 3. THE ASSEMBLY AND THE BIRTH CHAIN [P]

`Y₁₆ = evens ∪ oddlift(q)` satisfies `e₂(Y) = 0` and `D(f_Y) = x^{10}f_Y` (the split
theorem's ties hold because `e₂(full)` and `ŷ·e₂(q\text{-set})` are both the evens class;
`pq = 0` by parity). **The entire sporadic δ-odd tower (R642) is the norm `w·σ₃(w)`,
dressed by one comb level and then parity-lifted.** The census timeline is now derived, not
observed: involution at 8 → first eigenset at 16 → first both-proper collision at 32 —
which is exactly why the h ≤ 16 censuses were clean and h = 32 was not. Higher conductors
add nothing new born (ord(3) doubles; no new degeneracy), only lifts.

## 4. THE MECHANISM, STATED

> ### **One space, two arithmetics.** The 2-arithmetic (fold/Frobenius/tree) is the space's own; the 3-arithmetic (`σ₃` = Galois = `ψ³` = the record) is the equation's. Every collision condition asks a configuration to be simple for both. Generic joint simplicity = the rational sector (balls, combs — the one-sided recursion). The only other way to be jointly simple is to be **Γ-fixed** — and the fixed sector is eigen automatically (§1). Sporadic strata are Γ-fixed data born at the degenerate bottom of the tower (where `ord(σ₃)` is tiny), propagated upward by parity-lifting: the cube/web strata are affine-Γ-invariant at their own level (`3S = S+d`, R638), the 256-family is Γ-invariant one descent down (the norm at 8).

**The corrected target, count-free (supersedes the census formulation):**

> ### **THE FIXED-ORIGIN THEOREM.** *Every solution of the sibling system descends, through the split recursion, to Γ-invariant data at a degenerate conductor; equivalently the eigen-locus is exactly the lift-closure of the Γ-fixed sector.*

Finiteness is then the determinism of the split automaton, not a bound.

## 5. THE KILL MECHANISM (direction)

The lifts pretend the bottom degeneracy persists — but `3² = 1 + 8`, and the deviation's
Fermat-quotient digit is precisely what the second Witt coordinate (mod 4) reads:
**invariance mod 2 cannot lift**, quantified by the banked digit law
`v(τ^d − 1) = 2^{v₂(d)}` (lifting-the-exponent at (2,3)). Deriving the kill on the whole
tower from this single non-lifting principle — one certificate transported by the lift
structure — is the remaining piece, and it is a statement about `W₂`, not about any census.

## 6. Open, in order

1. The fixed-origin theorem (§4) — the classification as a fixed-point statement.
2. The depth lemma for general invariant elements (the `1+g²`-monomiality at every
   conductor; verified at 8, 16).
3. The `W₂` non-lifting kill (§5) — one certificate for the whole tower.
4. The mod-3 face of the same mechanism: `ψ³ ≡ Frobenius (mod 3)` is the mirror
   degeneracy; B172's law should be the 3-side shadow of §5.
