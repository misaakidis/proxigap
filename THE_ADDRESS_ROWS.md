# THE_ADDRESS_ROWS
### The address-row language: the program's coordinate system for words, classes, and accidents — and the theorem that its rows are the prime spectrum
**2026-08-19, round 344.** Companion to `THE_TORSION.md` and `THE_OBJECTS.md` (the vocabulary),
`GRAPH_PRIZE.md` (the frame it grew out of). Physics transfer of this language:
`THE_PHYSICS.md` (round 345). Origin: R334 (the address mechanism), sharpened in
R337 (rows = `\mathrm{Spec}`), worked in R338–R341. Synthesis with citations; no new claims.

---

## 1. The language in one paragraph

A word at rung `a` does not *search* for its agreement sets — it **writes an address**: one
division of `ŵ` by the vanishing polynomial shows that its window coefficients pin the first
`a` symmetric functions of any agreement set, `e_i(S) = λ_i` **[cited: R334 §1]**. Linearize by
Newton–Girard (characteristic `p ≫ a`) and the pinned quantities become **power sums**
`p_r(T) = \sum_{t∈T} t^r`. The **address matrix** has *rows* indexed by the exponent
`r ∈ ℤ/256` and *entries* the pinned values; a word's rung is *how many rows it pins*; a
**collision** — two supports `T ≠ T'` with the same address — is the seam's object, and its
*row signature* (which rows witness it) is what the language tracks. Everything the campaign
says about classes, fibers, discounts and accidents is a sentence in this language.

## 2. The main theorem: the rows are the prime spectrum [cited: R337-A]

A collision at row `r` is the vanishing of `\sum_i δ_i α^{ri}` for the ternary difference
vector `δ = 1_T - 1_{T'}`. What that vanishing *is* depends only on the 2-adic type of `r`:

| rows | map `ζ ↦ ζ^r` | the collision is… | status |
|---|---|---|---|
| **odd** `r` (128 of them) | a **Galois automorphism** `σ_r` | divisibility of the *same* ternary `D_δ` by the conjugate prime `𝔭_r = σ_r^{-1}𝔭` — the 128 odd rows are the **128 split primes above `p`**, one Galois orbit | two odd rows ⟹ `𝔭_r𝔭_{r'}`, norm `p^2` ⟹ **ternary-empty** (335-C, valid exactly here) |
| **even** `r = 2^j·\mathrm{odd}` | the **fold**, not an automorphism | a condition in the child ring `ℤ[ζ_{256/2^j}]` after exponent collision (height 2, then ≤ 4) — the even rows are the **`𝔮`-tower**, the tree | delegated to the children, which are **provably clean** (337-B), up to the named height-2 stratum |

> ### **The address matrix's row set is `\mathrm{Spec}\,ℤ[ζ_{256}]` over `\{2, p\}`**: the
> split fiber is the odd (Galois) rows, the ramified fiber is the even (tree) rows. R336's
> slogan "two primes, one object each" is this table. A collision has nowhere else to sit.

## 3. The grammar

- **Cost of a row.** Pinning a row costs a full field element (`p ≈ 2^{255}` of fiber) — except
  the two discounts, and only those two (278-C): **parity** (on antipodal supports every odd
  elementary coordinate vanishes structurally — free), and **the torsion coordinate** (the top
  product `e_{|T|} ∈ μ_n` — cost `n = 2^8`). One cheap coordinate ⟹ one free rung ⟹ the
  placement of both answers **[cited: 278-C, R125]**.
- **Row signature of a rung.** Rung `a` pins rows `1,\dots,a`. Rung 2's signature is
  `(odd, even)` — one Galois row plus one tree row — the *mixed* signature that survived
  335-C's correction and is the only dangerous one. Any rung whose address uses two or more odd
  rows has an unconditionally empty ternary collision channel **[cited: R337 §1]**.
- **Where collisions may sit.** At most **one odd row** (corrected 335-C), and even rows only
  through the clean tree — so every ternary collision **glues at the root fold** (the Merkle
  collapse, `θ_{128} = 1 + ξ_{128}`) **[cited: 337-B/C]**.
- **MCA in the language.** A pencil's `γ` sweeps **one row affinely**; its bad challenges are
  the realized addresses on the swept line; parity is the only free second pin, so the
  antipodal pencil is forced as T4's extremal candidate **[cited: R334, R331]**.
- **Population.** The Elias edge (rung 1) is where fully-priced addresses die out
  (generic fiber `< 1`) and only the discounted rows stay inhabited — the torsion fiber as the
  sole survivor, `247` bits above the mean **[cited: R341]**.

## 4. What the language bought — the ledger

| result | its sentence in the language |
|---|---|
| 335-C, corrected scope | "a ternary collision occupies at most one Galois row" |
| 337-B | "the tree rows are clean below the root, unconditionally" |
| 337-C | "hence all collisions glue at the root: the seam is one fold" |
| 338–339 | "the root glue is a positive involution correlation; 287-B = 64 bits of mass on one spike set" |
| 341 | "Elias is the death of the undiscounted rows; the attack at rung 1 is the discount economy alone" |
| the seam, named | "does the deployed prime let a ternary vector occupy one odd row it should not — **counterfeit torsion** on a single Galois coordinate" |

## 5. Limits — what the language is not

- **It is Newton-linearized.** Raw elementary-symmetric collisions of degree `≥ 2` that fail to
  Newton-reduce are not row statements; 335's fence stands, and at rung 1 the distinction is
  idle **[cited: R335 fences]**.
- **Rows are not rungs.** The row index is the exponent `r ∈ ℤ/256` (the spectrum); the rung is
  *how many* rows a word pins. Confusing them was exactly R335/336's mistake (`p_2` read as a
  second prime instead of a tree row), corrected in R337.
- **It locates; it does not decide.** The grammar closed every location but one — one odd row,
  at the root fold, of the named prime. Whether anything *sits* there is the seam (`(H)`,
  287-B), and no amount of address bookkeeping answers it: the language's achievement is that
  the entire open arithmetic of the prize now has a single grid reference.

## Fences

Synthesis; every row cites its round and inherits its fences (335-C's norm window and its
odd-row scope; 337-B's height-2 residual stratum; Newton linearization's characteristic
condition; 341's covering-radius and citation flags). The `\mathrm{Spec}` identification is
337-A's, displayed there; complete splitting of `p` (trivial decomposition groups, hence 128
distinct odd-row primes) is standard for `p ≡ 1 \pmod{256}`. No computation was run.

**The prize is not proved.** The address-row language is the campaign's coordinate system: the
rows are the primes, the discounts are the torsion, the collisions are the accidents — and the
one unanswered sentence in the language is whether one specific row of one specific prime is
occupied.
