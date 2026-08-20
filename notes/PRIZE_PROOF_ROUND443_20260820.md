# PRIZE ROUND 443 — building the Merkle tree from the root: M4 is equivariant Hensel lifting, the certificate is a carry-free positional numeral

**2026-08-20. Analytical reframe of O1/M4** (user directive: build the tree from the root;
everything elementary). The reframe replaces the two-sided collision analysis with a one-sided,
level-local property of one map — Newton's method in the 𝔮-adics — and it sharpens one algebraic
fact (§3, the twist removes the universal kernel).

---

## 1. Root-first = greedy reconstruction; the ultrametric is carry-free

Leaf-first is hashing; **root-first is decoding**: read the certificate's top digits, identify
the top level's data, subtract, divide by the uniformizer, recurse — **Hensel lifting**. It can
work here (and cannot for a cryptographic hash) because the ultrametric has **no carries** (the
strong antichain, R7): lower-order data never disturbs higher digits. Hence:

> ### The certificate is a **positional numeral** of the configuration in the two-radix system
> `(2, ε = u^{h/2})` (the bigrading B53), and M4 says the numeral is **faithful**.

M4's two halves become the two classical facts about positional systems:
- **uniqueness of expansion** = the digit-window map is triangular with **unit diagonals** along
  its Newton polygon — Hensel nondegeneracy, checked *per level, locally*;
- **the multiplicity list** = the **dual numerals** (`0.111… = 1.000…` phenomena) — finite,
  occurring exactly where a diagonal degenerates = a tie on the polygon (the antichain, again).

Measured shape confirms: fibres exactly `8` at deep strata = no dual numerals, symmetry-branching
only; the whole-orbit multiplicities = the dual list. Native reading: FRI's verifier already
walks the tree root-first — M4 says the algebra does too.

## 2. Elementary inventory

The reframe uses only: no-carry positional systems (ultrametricity), Frobenius (the digit
windows exist because squaring doubles scales — `u_b = u^{2^b}`), the greedy loop (read /
subtract / divide / recurse), and a finite dual-numeral classification. No key equations, no
two-sided comparisons: **one map, its digits, its derivative.** Consequence for the ledger:
**B21 (the Newton valley) returns to load-bearing** — the polygon's strict minimum with unit
leading coefficient *is* the unit-diagonal condition (R442's "auxiliary" classification reversed
for B21).

## 3. Hensel's derivative is the computed gradient — and the twist removes the universal kernel `[P]`

The derivative of the pair `T ↦ (e_j, e_{j+1})` along the sign directions has rows
`(Φ_a, Φ′_a) = (Φ_a, α_aΦ_a)` (B34, B51). The all-ones vector kills `ΣΦ_a` on the horizon (B35)
but kills `Σα_aΦ_a` only if `Ē_{j+1} ≡ 0` — the *certificate's own* horizon, which is not
imposed (the certificate is generically nonzero). So:

> **The joint derivative can be fully nondegenerate on the sign directions**; the rotation orbit
> — which lives outside the sign-cube and contains the all-flip (`−1 ∈ μ_n`) — is the only
> unavoidable branching. Exactly the measured deep-stratum fibres (`= 8` = orbit/cert-stabilizer).

M4-from-the-root, in one sentence: **equivariant Hensel's lemma for the certificate equation —
the lifting's singular locus is exactly the symmetry locus, and the dual-numeral list is
finite.**

## 4. O1 restated (root-first form; supersedes the collision-side phrasing of the same content)

```
O1a′  per-level Hensel nondegeneracy: the digit-window map's diagonal is a unit off the
      symmetry locus — level-local, closed form (gradients B34/B51; coefficients
      B50/B52/B53); the deepest level is the |B| ∈ {2,3,4} casework already staged.
O1b′  the dual-numeral list: classify the polygon ties (diagonal degeneracies) — finite,
      whole-orbit units; = the measured multiplicities; = R438's two-codeword coincidences
      seen one-sidedly.
census (root-first): #Bad = #trees mod the tower's symmetries + dual corrections — the
      census IS the reconstruction count.  R442's quantitative bar unchanged; it is now
      counted constructively.
```

O1c (general `Q`) in this form: the general line's certificate is a ratio of two windows — the
reconstruction reads the *pair* of numerals jointly; same loop, two tapes.

## 5. Owed

(i) Write the reconstruction loop explicitly for the deepest level (`|B|`-casework = O1a′ base)
and one level of the recursion; (ii) the dual-numeral classification at the first degenerate
polygon tie; (iii) machine check (queued): run the greedy reconstruction on the `n = 32`
certificate list — every fibre should replay as (symmetry branching) × (dual list).

## Fences

§1–§2 are a reframe (no new claims beyond restatement); §3 is proved (two lines from B34/B51 +
B35's scope). O1a′/O1b′ are the same open content as O1a/O1b, in a strictly more elementary
form; nothing is closed by the reframe. **The prize is not proved.**
