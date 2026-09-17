# Does every crystalline / Merkle depth split the space disjointly?

*2026-09-17. Harness `experiments/ns1003ff_merkle.py` (`PASS M1 … M7`, ~3 min, stdlib). **Yes for the
address space, yes for the state inside one octave, and NO for the valuation — and the failure is
already present at the bottom-most merge.** `(K1)`, `(KS)` and the prize are not proved.*

---

## 0. The question has two answers because there are two spaces

| space | splits disjointly at every depth? | status |
|---|---|---|
| the **address space** `ℤ/H` | **YES**, one line | `[P]`, banked |
| the **state mod 2**, inside one octave | **YES** — carry-free `h`-bit convolution | `[P]`, banked (`M.node_is_h_bits`) |
| the **valuation profile** | **NO** — fails at `22–61 %` of cells, at *every* depth | `[P]` + `[T]`, measured here |

The first two are why the Merkle intuition feels right. The third is why it does not close.

---

## 1. The address space: yes, and the proof is the ultrametric `[P]`

`ℤ/H` carries the 2-adic ultrametric. Balls are the residue classes mod `2^d`. In an ultrametric
**every point of a ball is its centre**, so two balls of equal radius meet only if they are equal —
balls of a fixed radius therefore **partition** the space, and every ball is the *disjoint* union of
its two half-balls. That ball tree **is** the merge tree (banked: `PRIZE_PROOF_ROUND602 §1`,
*"balls = residue classes mod `2^d`, nested or disjoint, siblings = the two half-balls"*).

Verified at `h = 4, 8, 16, 32` and every depth (M1a, M1b). And the hypothesis lands cleanly in this
language (M1c):

> **fold-injectivity `⟺` no bottom cherry of the ball tree is full.**

One consequence is worth stating because it shortens the tree: the level whose children would be the
two halves of a cherry **never has two children**, so a fold-injective tree has one fewer merge level
than the conductor suggests.

**Fence.** M1a–M1c verified; the proof is classical. **The prize is not proved.**

---

## 2. The record is multiplicative, so the tree is exact `[P]`

`e_j(U ⊔ W) = Σ_i e_i(U)\,e_{j−i}(W)` at every node. The tree therefore reconstructs `e_j(T)` at the
root exactly — verified on `365` fold-injective sets at `h = 8, 16, 32` (M2). There is no
approximation anywhere in the recursion.

---

## 3. The state, mod 2, inside one octave: yes `[P]`

`R/2 = 𝔽_2[t]/(t^h)` **as a ring**, so modulo `2` a node is `h` bits, the merge is a **carry-free
convolution**, and the valuation is the lowest set bit — a genuine bounded-state Merkle step, `h` bits
in, `h` bits out (banked `M.node_is_h_bits`; re-verified here on `2\,508` in-octave cells, M3).

**So a disjoint splitting does exist — provided the node carries the whole `h`-bit word.** The
question is what happens when you try to carry less.

---

## 4. The valuation: no, at every depth `[T]`

The merge rule is the ultrametric minimum **plus a parity**: `v_{U⊔W}(j) = \min_i(v_U(i)+v_W(j−i))`
when the minimum is attained an **odd** number of times, and **strictly deeper** when even (banked,
`M.merge_rule_min_plus_parity`; re-verified with `0` mismatches at every node). An **even** tie is
precisely a depth at which the children's valuation profiles **do not determine the parent**.

Measured per depth — `d = 0` is the root (last merge), larger `d` is deeper:

| `h` | `d` | parent ball | `j`-cells | any tie | **even tie** |
|---|---|---|---|---|---|
| 8 | 0 | mod `2^0` | 1348 | 30.9 % | **24.3 %** |
| 8 | 1 | mod `2^1` | 1339 | 25.5 % | **25.5 %** |
| 8 | 2 | mod `2^2` | 1167 | 33.3 % | **33.3 %** |
| 16 | 0 | mod `2^0` | 1376 | 56.9 % | **49.1 %** |
| 16 | 1 | mod `2^1` | 1454 | 30.9 % | **24.9 %** |
| 16 | 2 | mod `2^2` | 1502 | 26.2 % | **26.2 %** |
| 16 | 3 | mod `2^3` | 1224 | 33.3 % | **33.3 %** |
| 32 | 0 | mod `2^0` | 559 | 65.3 % | **61.4 %** |
| 32 | 1 | mod `2^1` | 584 | 53.1 % | **44.9 %** |
| 32 | 2 | mod `2^2` | 630 | 34.9 % | **27.9 %** |
| 32 | 3 | mod `2^3` | 639 | 22.7 % | **22.7 %** |
| 32 | 4 | mod `2^4` | 528 | 33.3 % | **33.3 %** |

`1\,346` even ties at the root against `2\,653` at all deeper merges combined (M5). **The failure is
not confined to the last merge.** That corrects the natural reading of N3's *"the entire
section-dependence of the problem is concentrated in the last merge"* — *section*-dependence is; tie-
dependence is not.

**Fence.** M4a proved (parity rule, `0` mismatches); the table is `[T]` on the stated samples.
**The prize is not proved.**

---

## 5. Why — and the answer is visible at the **bottom** merge `[P]`

The last row of each block is exactly `1/3`: `110/330`, `213/639`, `415/1245` — not approximately,
exactly. That is a theorem, and it is the banked two-leaf law read as an answer to this question.

> **`M.two_leaf_node_is_one_distance`.** Merging leaves `c_1 ≠ c_2` gives the valuation profile
> `(0,\;2^{v_2(c_1−c_2)},\;0)` — the same for all four sign choices.

Read it against the merge rule. The two children are single leaves, so **both have profile `(0,0)` —
identical for every pair of leaves in the whole tree.** At `j = 1` the ultrametric minimum is `0`,
attained **twice**: an even tie. The parent is not at `0`; it is at `2^{v_2(c_1−c_2)}`.

> **The information the split discards is exactly the information the parent needs.** The profiles
> know the valuations; the parent depends on the **2-adic distance**.

So exactly one of the three `j`-cells of a two-leaf node fails profile-determinacy — hence `1/3`,
at every conductor (M7b). And fold-injectivity pins the distance: the two children are the classes
`c` and `c + h/2` mod `h`, so `v_2(c_1−c_2) = k−1` and **every bottom merge has profile `(0, h/2, 0)`**
— distances observed `4, 8, 16` at `h = 8, 16, 32` (M7a), matching the banked antipodal merge value.

**Fence.** M7a, M7b verified; the two-leaf law is banked, the `1/3` reading is the new part.
**The prize is not proved.**

---

## 6. A cross-check that tempers yesterday's finding `[P]`

`ns1003fe` showed the **binomial form's** tie is representation-dependent, and dissolved NP7's witness
by moving from fold to full-conductor integer coordinates. That does **not** transfer here.

The merge tree's tie is between the **ring elements** `e_i(U)\,e_{j−i}(W)`, whose valuations are
coordinate-free. On NP7's own cell (`h=32, d=16, j=7, |F|=13, v = 49`):

| | tie at `j = 7`? |
|---|---|
| FOLD binomial form | yes, multiplicity 2 |
| FULL binomial form | **no**, multiplicity 1, `v = \min` |
| **merge tree, root merge** | **yes, `\min = 30`, multiplicity 4 — even** |
| merge tree, other merges | ties at depths 2, 2, 2, 1, 1 as well |

So there are **two different obstructions**, and the corpus's *"the same boundary"* is imprecise:

- the binomial-form tie is an artefact of a chosen integer expansion, and is movable;
- the merge-tree tie is intrinsic, and is not.

**`ns1003fe`'s scope correction applies to the first only.** Recorded here so the earlier note is not
read as more than it is.

**Fence.** M6 verified on the one cell. **The prize is not proved.**

---

## 7. What this means for the question as asked

A crystalline/Merkle verification **does** split the space disjointly at every depth — as addresses,
and as `h`-bit states for one octave. What it does **not** do is let a node be summarised by its
children's valuations: from the very first merge the parent needs their distance, and by the root the
under-determination rate is `49–61 %` at `h = 16, 32`.

The honest form of the open problem in this language is therefore **not** "is the tree disjoint" — it
is:

> **how small can a node's state be and still determine the parent?** `h` bits suffice for one
> octave (`M.node_is_h_bits`); past the octave `§88` measured the required fine state growing like
> `4^{\text{level}}`, i.e. unbounded. A proof of `(K1)` along this route needs a bounded-state
> invariant that survives the even ties, and no candidate has survived: slopes, consimilarity,
> Jordan type and the parity zigzag all degenerated earlier in this session.

**Fence.** §7 is orientation. **`(K1)`, `(KS)` and the prize are not proved.**
