# The tie is representation-dependent: NP7's witness, reproduced and then dissolved

*2026-09-17. Harness `experiments/ns1003fe_channels.py` (`PASS C1 … C9`, ~5 min, stdlib). Written in
answer to "a structural proof chain based on the smooth domain properties, 2-adic strong anti-chain
ultrametric, the fold, symmetries/cohomologies, split prime" + the generalized Pauli matrices.
**Nothing here closes `(K1)`. Two of the five results are re-derivations of banked material, and the
one genuinely new result is a scope correction, not a proof.**

---

## 0. The Pauli question, answered decisively `[P]`

Sylvester's clock and shift matrices — `Σ₃ = \mathrm{diag}(1,ω,…,ω^{d−1})`, `Σ₁` the cyclic shift,
`ω = e^{2πi/d}` — satisfy, at `d = 6, 8, 12, 16` **alike**, to `< 10^{−9}` (C1):

| relation | `d = 6` | `d = 8` |
|---|---|---|
| `Σ₁^d = Σ₃^d = I` | ✓ | ✓ |
| braiding `Σ₃Σ₁ = ωΣ₁Σ₃` | ✓ | ✓ |
| `Σ₁ = WΣ₃W^*` (Sylvester's Vandermonde `W`) | ✓ | ✓ |
| Pauli anticommutation `Σ₁^{d/2}Σ₃ = −Σ₃Σ₁^{d/2}` | ✓ | ✓ |
| trace-orthogonality of `\{Σ₁^kΣ₃^j\}` (the nice error basis) | ✓ | ✓ |

Our `g = \mathrm{diag}(ζ^t : t∈T)` **is** a principal submatrix of the clock matrix, and the fold
`t ↦ t+h` **is** `Σ₁^{d/2}`, so the dictionary is exact. But `(K1)` is **TRUE at `H = 8` and FALSE at
`H = 6`** (`ns1003fd` D7), while every Weyl–Heisenberg relation above is blind to the difference.

> **No consequence of the Weyl–Heisenberg relations can prove `(K1)`.** This is the acceptance test
> of `THE_REPRESENTATION_DICTIONARY` §3, now applied and failed by a specific import rather than
> asserted.

**Fence.** C1 verified numerically at tolerance `10^{−9}`; the `H = 6` refutation is from `ns1003fd`.
**The prize is not proved.**

---

## 1. What *is* two-power-specific: the subgroup lattice `[P]`

| `d` | subgroups | incomparable pairs | chain? | prime power? |
|---|---|---|---|---|
| `6` | `1,2,3,6` | **1** | no | no |
| `8` | `1,2,4,8` | `0` | **yes** | yes |
| `12` | `1,2,3,4,6,12` | **3** | no | no |
| `16, 32, 64` | `1,2,…,d` | `0` | **yes** | yes |

The subgroup lattice of `ℤ/d` is a **chain** iff `d` is a prime power (C2), and each incomparable
pair is an independent generator of vanishing sums. At `d = 6` the incomparable pair `(2,3)` **is**
the `μ_3`-coset that refutes `(K1)`. Equivalently and more usefully: `2` is totally ramified in
`ℚ(ζ_d)` iff `d` is a power of `2` — which is what makes a uniformiser with `v(2) = h` exist at all,
and therefore what makes the binomial form exist at all.

**So the user's list is right about which ingredient carries the weight**: the 2-adic ultrametric and
the chain, not the symmetry group.

**Fence.** C2 verified. **The prize is not proved.**

---

## 2. Two re-derivations — both already banked `[X]` as new

I derived, and then found banked, both of the following. Recording so a ninth agent does not redo
them:

- **The channel theorem.** `w_i := h\,v_2(N_i) + i`; `w_i = w_{i'} ⟹ i ≡ i' \pmod h`, so the index
  set splits into `h` non-interfering channels and every tie is between indices `h` apart.
  **Banked** — `THE_OCTAVE_CHAIN`'s `(V)` fence states it verbatim.
- **The parity law.** `v(e_j(T)) = \min_i w_i` **iff** the number of minimisers is **odd**.
  **Banked and PROVED** — `THE_OCTAVE_CHAIN` boxes exactly this, *"Proved, not measured — B8 confirms
  it (1069 odd cells all equal, 9 even cells all strictly greater)"*.

Both re-verified here independently: `0` channel violations and `0` parity mismatches across
`39\,680` random cells plus `400` wall-pair checks.

**Fence.** C3, C4 re-derived, not new. **The prize is not proved.**

---

## 3. The finding: the tie is a property of the **coordinates**, not of the problem

The representation `e_j = Σ_i(−1)^iN_i𝔭^i` is **not unique** — `𝔭^h` is an associate of `2`, a point
the corpus makes itself in the Krawtchouk retraction. There are two natural choices:

| | exponents | signs | `N_0` |
|---|---|---|---|
| **FOLD** (what the corpus uses) | `σ_V(S) ∈ [0,h)` | `ε_S = (−1)^{|S∩F|}` | `K_j(|F|;m)`, a Krawtchouk value — **can vanish** |
| **FULL** (this harness) | `σ_T(S) ∈ [0,2h)` | none | `\binom nj` — **never vanishes** |

Both represent the same element (`0` parity mismatches in `400` cross-checks). **They do not have the
same tie structure.**

### C7 — NP7's witness, reproduced and then dissolved `[P]` for this cell

`THE_OCTAVE_CHAIN` refutes `(U)` ("the minimum is attained once") with one explicit witness. I
reproduced it independently, with my own pipeline, from the same seeded search:

> `h = 32`, `d = 16`, `j = 7`, a section with `|F| = 13`, `v(e_j) = 49`.
> **FOLD:** `\min = 42`, multiplicity **2**, minimisers `(10,1)` and `(42,0)` — the edge of slope
> `−1/h`. Even ⟹ `v > \min`. *(Matches the banked witness exactly.)*
> **FULL:** `\min = 49`, multiplicity **1**, minimiser `(49,0)`. Odd ⟹ **`v = \min` exactly.**

### C8 — and it is not one lucky cell `[T]`

On the **same 200 sections** of the same wall pair:

| representation | even-count (tied) cells | rate |
|---|---|---|
| FOLD | **53** / 200 | 26.5 % |
| FULL | **0** / 200 | 0 % |

### Why, structurally

In FULL coordinates `N_0 = \binom nj > 0` **always** — it is section-free and never vanishes — so the
minimum is pinned by `\min ≤ h\,v_2\binom nj`, a small explicit bound. In FOLD coordinates `N_0` is a
Krawtchouk value that vanishes on a positive fraction of sections (that is exactly the banked
Krawtchouk root table), which drives the minimum deep and opens room for a tie. **The fold
coordinates put the section into the signs; the full coordinates put it into the exponents, where it
cannot cancel `N_0`.**

**Fence.** C7 is a reproduction plus a computation on one cell, both exact. C8 is `200` sections at
one `(h,d,j)`; it is `[T]`. **The prize is not proved.**

---

## 4. The residual, and a caution I am pre-registering `[T]`

The FULL representation is **not** tie-free: the random census found **3** even-count cells in
`39\,680` (all multiplicity `2`, all at `h = 16`) — a rate of `0.0076 %` against the fold
representation's `26.5 %` on the hard family.

> **Caution, stated before anyone builds on this.** The corpus already carries one `[X]` for exactly
> this shape of argument: `(U)` was called *"the single open statement of `(K1)`"* on the strength of
> `548 + 598` cells with zero ties, and was then refuted. **Three known witnesses is not zero, and
> zero in a sample was never a theorem.** These numbers **relocate** the open stratum; they do not
> close it.

The honest next step is an **adversarial** search for FULL-representation ties — the same targeted
search that produced NP7 — not another census.

**Fence.** C9 recorded with the caution attached. **The prize is not proved.**

---

## 5. The structural chain you asked about — it exists, and it is four-fifths proved

Written out, domain-native, no imports:

| link | statement | status |
|---|---|---|
| **(L0)** | `H = 2^{k+1}` ⟹ subgroup lattice a chain ⟹ `2` totally ramified in `K`, `𝔭 = 1−ζ`, `v(2) = h`, residue field `𝔽_2` | **PROVED** (classical; C2) |
| **(L1)** | `e_j(T) = Σ_i(−1)^iN_i𝔭^i` with `N_i ∈ ℤ` explicit — the binomial form | **PROVED** (`M.binomial_form`) |
| **(L2)** | `w_i = h\,v_2(N_i)+i`; ties only within `i ≡ i' \pmod h` — `h` independent channels | **PROVED** (`(V)` fence) |
| **(L3)** | `v(e_j) = \min_i w_i` **iff** the minimiser count is **odd** (because the residue field is `𝔽_2`) | **PROVED** (boxed, B8) |
| **(L4)** | minimiser count odd ⟹ `e_j ≠ 0` with `v` known exactly ⟹ `(K1)` on that locus | **PROVED** (L3) |
| **(L5)** | the minimiser count is **never even all the way down** | **OPEN** |

`(L5)` is the corpus's own phrasing of the residue: *"can the minimiser count stay even all the way
down"*. §3 says something new about it: **`(L5)` is asked relative to a choice of coordinates, and
the choice matters** — the only published witnesses against it are fold-coordinate witnesses, and
they are decided in full coordinates.

So the chain the user believes in is real, it is short, and it is domain-native. What it is missing
is not a new symmetry group — it is a proof that some representation always keeps the count odd, or a
counterexample in the full representation.

**Fence.** §5 is a summary of statuses established above and in `THE_OCTAVE_CHAIN`; `(L5)` is open.
**`(K1)`, `(KS)` and the prize are not proved.**
