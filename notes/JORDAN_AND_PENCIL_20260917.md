# The Jordan-type monovariant degenerates; a parity zigzag survives; the real-structure pencil

*2026-09-17. Harness `experiments/ns1003fc_jordan_pencil.py` (`PASS J1 … J6`). Two tasks, both
answered, one negatively. **`(KS)`, `(K1)` and the prize are not proved.***

---

## Task A — the Jordan-type candidate for `(KS)`

`(KS)` needs a **monovariant** (`THE_SYNTHESIS` §618). Slopes are unavailable (`ns1003fb` N3) and the
consimilarity spectrum is trivial because **the butterfly is unitriangular**
(`M.anf_is_the_transform`: *"the one surviving butterfly is unitriangular"*). The remaining canonical
invariant of a unipotent operator is its **Jordan type** — a partition, carrying **dominance order**,
which *is* a monovariant.

### J1 — it degenerates `[P]`

The operator is multiplication by `w = x+1` on `𝔽_2[x]/(x^h−1) = 𝔽_2[w]/(w^h)`, a **chain ring**
(`ns1003ey` §2): every submodule is `(w^r)` for a **single** `r`. So the partition has **one part**
and dominance collapses to the integer

`r(T) := \min_j \mathrm{ord}_w(\bar e_j(T))`.

**The chain-ring property that made the corner thin is the same one that kills this monovariant.**

### J2–J3 — but `r` is never mixed, and its direction is `|T| \bmod 2` `[T]`

Under single-point deletion `T → T∖\{s\}`, `r` **never moves in both directions** for a given `T`.
And the direction is determined:

| | `r` falls | `r` flat | `r` rises | mixed |
|---|---|---|---|---|
| `h=16`, `\|T\|` even | 873 | 860 | **0** | **0** |
| `h=16`, `\|T\|` odd | **0** | 415 | 852 | **0** |
| `h=32`, `\|T\|` even | 365 | 334 | **0** | **0** |
| `h=32`, `\|T\|` odd | **0** | 170 | 331 | **0** |

> **`\|T\|` even ⟹ `r` is non-increasing. `\|T\|` odd ⟹ `r` is non-decreasing.** Never the reverse.

And the peel the chain actually uses — `|T|` even, `j = |T|/2`, `T' = T∖\{s\}` — is **exactly the
non-increasing branch**.

### J4 — it is not a monovariant `[T]`

Restore the parity with a second deletion (`even → odd → even`). The composite is **not monotone**:
`r_0 − r_2 < 0` in **8 598 of 20 843** cases (41 %), because the mean rise (**0.821**) exceeds the
mean drop (**0.550**). **The zigzag does not integrate into a descent invariant.**

## Task B — the real-structure reformulation

From *Real structure*, *Complex conjugate of a vector space*, *Linear complex structure*: a real
structure is an antilinear **involution** `σ`, `σ² = \mathrm{id}`, giving `V = V^+ ⊕ V^-` as the `±1`
eigenspaces of `σ` **viewed as a real-linear operator**, with `\dim V^+ = \dim V^-` and `t ↦ it` an
isomorphism `V^+ → V^-`.

### J5 — the self-conjugate locus is a pencil of `2h` lines `[P]`

`J_m(x) = ζ^m\bar x` satisfies **`J_m² = \mathrm{id}` for every `m`** (checked, all `2h` values). So
each `J_m` is a real structure and its fixed set is a **`K⁺`-line** in the `K⁺`-plane
`K = K⁺ ⊕ 𝔦K⁺`, `𝔦 = ζ^{h/2}`. Hence

> *"Is `e_J(T')` self-conjugate?"* = *"does it lie on one of `2h` lines?"*

which is a cleaner statement than searching `2h` rotations, and explains the measured rarity
(2688 of 139 776 = **1.9 %** at `h=16`, `ns1003eu`) structurally: a finite union of lines in a plane.

### J6 — and the decomposition is invisible to `v` `[P]`

`𝔦` is a **unit** (`v(𝔦) = 0`), and `x ↦ 𝔦x` is an isomorphism `V^+ → V^-`. So **the two eigenspaces
have identical valuation profiles** — the CM blindness of `ns1003es`, now in eigenspace language.

## Verdict, and the vocabulary gap

Neither task yields the monovariant. Task A degenerates by the chain ring and leaves a zigzag; Task
B is exact but is a **restatement**, not a new invariant.

Worth recording: the technical vocabulary of those pages is **absent** from the corpus —
`Riesz` **0**, `complexification` **0**, `reality structure` **0**, `pencil of lines` **0**,
`consimilar` **0**, `Budinich`/`Trautman` **0**; the 10 hits for "real structure" are all colloquial
(*"the real structure is a fold TOWER"*, a tag key). The concepts are genuinely new to the corpus
even though, applied here, they reproduce results it already has.

**The descent framing** (*Real structure* §Scheme: *"the real points are the points whose residue
field is fixed (which may be empty)"*) lands back on **unlikely intersections** — the record map's
image meeting a finite union of lines — i.e. the Manin–Mumford thread of
`MANIN_MUMFORD_STEP7_REVIVAL_20260916.md`, whose generic route already has a verified obituary.

## Fence

J1, J5, J6 are proofs. J2–J4 are `[T]` on the stated random samples at `h = 16, 32` **only** — the
parity law is not proved and, given this session's record with sampled patterns, should be treated
as a measurement until it is. J4 is the decisive negative and is the one that does not depend on the
pattern holding.

**The prize is not proved.**
