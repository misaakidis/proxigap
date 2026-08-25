# PRIZE ROUND 493 — unique decodability, fundamentally: unique factorization, the separation lemma, and the bad set as a 2-adic Cantor set

**2026-08-25. Analytical only.** Following the intuition that unique decodability has a more
elementary reading. It does — three layers deep — and the middle layer is a **new five-line
theorem** (the separation lemma): the 2-adic replacement for "a degree-`m` polynomial has at most
`m` roots", with the strong antichain doing all the work.

---

## 0. The intuition, first

A Merkle commitment is decodable because *each layer's hash pins its children*. Ask what pins them
in our tree, with no cryptographic assumption, and the answer is three nested classical facts:

1. **Unique factorization** — a monic polynomial *is* its multiset of roots. The configuration ↔
   locator correspondence is lossless before any digit is read. (The source is the code.)
2. **Separation** — two *different* root sets cannot have all their coefficients agree too deep,
   because depth of a product = **sum of proximities**, and a discrete domain caps how close a
   point can be to a set. (The code has finite decoding depth.)
3. **Partial reading** — the certificate keeps one coefficient; what survives of decodability is
   exactly the staged ranks: one parity per trie node, count digits `h`-deep. (The code, truncated.)

Mod `𝔮` every root is `1` — the factors are maximally non-coprime, Hensel fails at the residue —
and the whole tower is the *repair* of unique factorization digit by digit as the roots separate
along the tree. **The trie is the ramification tree of the factorization; "one honest digit per
trie node" is unique factorization becoming visible one separation at a time.**

## 1. The separation lemma `[P — new, five lines]`

> ### **Lemma.** Let `T ≠ T′` be `m`-subsets of `μ_n`. Then some coefficient of `V_T − V_{T′}` has `v_𝔮 ≤ M(n,m) := h·(⌈\log_2(m+1)⌉ + 1)`.

*Proof.* Pick `x ∈ T∖T′`. If every coefficient of `V_T − V_{T′}` had `v > M`, then
`v(V_T(x) − V_{T′}(x)) > M` (evaluation at a unit preserves depth). But `V_T(x) = 0`, and
`v(V_{T′}(x)) = Σ_{x′∈T′} v(x − x′) = Σ 2^{v_2(Δ)}`, a sum of `m` proximities in a **discrete**
domain: the shells at 2-adic distance `2^{ν−1−t}` from `x` hold only `2^t` points, each worth
`n/2^{t+1}`, so a greedy packing of `m` points collects at most `⌈\log_2(m+1)⌉ + 1` shells of
total `≤ h` each. Hence `v(V_{T′}(x)) ≤ M` — contradiction. ∎

Readings:

- **The 2-adic degree bound.** Archimedean: a nonzero degree-`m` polynomial cannot vanish at
  `m+1` points. Digital: a nonzero locator *difference* cannot be deep everywhere, because at a
  separating root its depth is a sum of only `m` capped proximities. Same theorem, other place.
- **Finite decoding depth**: the full-window code `{V_T}` is **uniquely decodable within
  `h(\log_2 m + 2)` digits** — codewords of logarithmic-in-`m` length in `h`-units, far below the
  product-formula cap `h·\log_2\binom mk`.
- **Tightness and its meaning**: an antipodal swap gives separation exactly `h`; the log factor is
  realized only by configurations that *pack a subtree* — the deep-coincidence families. **The
  extremal configurations of the separation lemma are the ties** — the same objects that bound the
  engine's deficits (`D`), now characterized as the decodability-extremal inputs.
- The proof evaluates **at a root** — the difference of two commitments is read where one of them
  vanishes. That is the horizon move ("residuals are clear from the horizon"): building supplies
  the zero, verifying reads the other code there. The two directions meet in one line.

## 2. The bad set is a 2-adic Cantor set `[reformulation]`

The staged engine says the image is built branch by branch: at each trie node the value's band
either branches (parity visible, `Δ_ν ≠ 0`) or does not. So, as a subset of the complete local
ring:

> ### the bad set is a **self-similar Cantor-type set**, whose branching numbers are the trie statistics; the census is its **box count at the working resolution**, and the census exponent is its **2-adic Minkowski dimension** — the trie-node density (the cascade's partition function).

- Safety = the dimension is small enough that the box count at resolution `A` fits;
- the attack = the dimension is realized (branches genuinely separate — the engine's ranks);
- fibres = branch collisions = exactly the `D`-coincidences (unique decodability failing only at
  the separation lemma's extremal inputs — one mechanism, both roles);
- the horizon intuition is literal: at coarse resolution the set is one point (`≡ \binom m{k}`
  mod `𝔮`); structure emerges telescopically, level by level, as the resolution passes each band.

## 3. What this reorganizes

- The **attack** floor, the **fibre** bound, and the **deficit** count are now one statement about
  one set: the Cantor set's branching is the trie density except at tie-configurations, whose
  packing cost the separation lemma quantifies. Bounding `D` (the standing residue) *is* counting
  subtree-packings — a first-moment count over the cascade's large deviations, with the lemma
  supplying the per-packing depth price.
- The **safety** cap acquires its honest scope: values are pinned by their digits only up to the
  product-formula depth, so "capacity `≈ m`" stays a calibration; what is *proved* is the
  branching upper bound per node (parity + count digits) — Kraft bookkeeping on the Cantor set.
- The paper's Part-B introduction can now open with §0's three layers: unique factorization,
  separation, partial reading — everything else in the chain is the machinery of layer 3.

## 4. Owed

1. The `D`-count as subtree-packing enumeration (first moment over the cascade, price from §1) —
   this now looks like a short calculation rather than an open mechanism.
2. The conditioned/parity-check assembly (R492 §5.3) unchanged.
3. The count-digit ranks (`h`-ladder) unchanged.
4. Fold §§0–2 into `THE_DIGITAL_PROOF.md` v2 when 1–3 settle.

## Fences

§1 is proved (five lines, constants as stated; tightness up to the log factor exhibited, not
sharp). §2 is a reformulation — no new bound — though it identifies fibres, deficits and
separation extremals as one mechanism. §3.1's "short calculation" is a judgment, not a result.
**The prize is not proved.**
