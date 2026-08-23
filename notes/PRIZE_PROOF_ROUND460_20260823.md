# PRIZE ROUND 460 — the moment form, and the tree as a cellular automaton on addresses

**2026-08-23. Analytical + confirming checks.** Two results. §1 reduces the census to a
**two-row moment pairing** — the same shape as the chain's opening dictionary, one scale down.
§2 makes the tree's computation explicit as a shift-doubling cellular automaton on address bits,
which turns the census into the output count of a transducer.

---

## 1. The moment form `[P + M]`

For a configuration `T` in the family at index `j`, put `w_c := e_{j−1}(T∖c)` for `c ∈ T`. Then

> ### `Σ_{c∈T} x^c·w_c = j·e_j(T) = 0` (the family condition)  ·  `(j+1)·\mathrm{cert} = −Σ_{c∈T} x^{2c}·w_c`

— **the certificate is the second moment of a weight vector whose first moment vanishes.**
`[M]` balance identity confirmed on 300 random cases; the moment form 525/525 on genuine family
members.

Two things follow immediately.

- **Self-similarity of the whole problem.** This is exactly the shape of item 9: a weight vector
  on a support, orthogonal to one Vandermonde row, with the *next* row's pairing as the output.
  The census at scale `n` is therefore an instance of the same two-row question at every scale —
  and the second row is the **fold** (`x^c ↦ x^{2c}`), not an arbitrary next row. *The moment
  ladder is the tower.*
- **The classical name.** First moment vanishing, second moment read off, weights supported on the
  error locations: this is the **syndrome/key-equation** structure of BCH–RS decoding, but with the
  rows separated by squaring rather than by a shift. So the census is a *folded* key-equation
  problem — item 47's horizon reversal seen from the other end.

## 2. The tree as a cellular automaton on addresses `[P + M]`

By R459 the level update is `A_{b+1} = A_b ∧ σ A_b` (carry), `U_b = A_b ⊕ σ A_b` (sum), with the
shift halving each level. In polynomial form the **XOR layer is multiplication by `(1 + x^{s})`**,
so the chain over all levels multiplies by

> `∏_{i=0}^{k−1}(1 + x^{2^i}) = 1 + x + ⋯ + x^{n−1}` — the all-ones polynomial `[M` confirmed`]`,

the Sierpinski/Lucas identity: **the linear part of the tree computes total parity**, and the
nonlinearity is entirely in the AND (carry) layer. Consequences worth keeping:

- **Addresses are binary words and the fold is a shift** (item 19), so the tree is a scan of the
  address bits, LSB-first: a **shift-doubling CA** whose neighborhood doubles each step — a
  carry-lookahead network, not a nearest-neighbour rule.
- **The census is a transducer image.** The certificate is the output of this scan; the family
  condition is a vanishing check on an intermediate output. So
  > `#Bad = #\{\text{distinct outputs of a ripple-carry adder on } 1_T + σ_h1_T, \text{ subject to one intermediate output vanishing}\}`,

  and the count factorizes over levels — the transfer-matrix form of item 58, now with the
  transfer being *the adder's state transition*. Per-level state: the pair (sum bits, carry bits).
- **Why this is the right computational model** (and not a zkVM-style one): the update uses only
  XOR, AND and a shift, so every step is one gate deep per address bit; the "arithmetic" is
  positional throughout, exactly as the earlier circuit analysis found.

## 3. What the two results give the open term

The wide strata (R457's only open term) are those of large XOR weight. In the moment form, that
means the weight vector `w` has large support, with one vanishing moment and the next being read
off. So the open quantity is now:

> **how many second moments can a weight vector have, given that its first moment vanishes and its
> entries are the deletion invariants of one configuration?**

The admissibility of `w` — that its entries are `e_{j−1}(T∖c)` for a single `T` — is the entire
content: for free `w` the second moment is unconstrained. Two handles this suggests, both untried:
(i) the entries satisfy their own moment relations one index down (a ladder — so the question is
self-referential and may close by induction on `j`, not on `n`); (ii) the CA reading bounds the
output by the reachable state count, which is a *per-level* quantity.

## 4. Owed

(i) The wide-stratum bound via §3(i) — induction on the moment index `j` rather than the level;
(ii) the parity law from Lucas; (iii) fold §1 into the chain as the statement of the census (it is
more elementary than the polyphase form and identical in content).

## Fences

§1 and the XOR-chain identity of §2 are proved and machine-confirmed. §2's transducer reading is a
reformulation, not a bound. §3 restates the open item with two named handles. **The prize is not
proved.**
