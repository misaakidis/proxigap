# Hybrid protocols — the lane, and its first result: the lattice-pinned path

*2026-09-18. Branch `hybrid-protocols`, separate worktree; `main` is another agent's. **Standing
assumption of this lane: the rest of the program is proved** — the exit theorem, the mod-4 binding
statement, `(K1)`, TIV at the named prime. Nothing here argues for or against that assumption, and
nothing here bears on the prize. Status tags as in `AGENTS.md`. Harness:
`experiments/ns1007a_lattice_pinned_path.py` (`PASS C1–C5`, ~6 s).*

## 0. What "hybrid" has to mean here

Three fences are already banked and every design below is read against them.

- **(F1)** The fold is `ℤ`-linear, and a linear map cannot authenticate its own inputs: the compensating
  tamper `(a+δ, b−δ)` passes every unit division (`ns1003du` M5; `CRYSTALLINE.md` §2 `[FENCE]`).
- **(F2)** No collisions ⟺ no compression ⟺ no succinctness (`notes/SAFETY_VS_COLLISION_RESISTANCE_20260912.md`).
- **(F3)** `P + C ≥ H`: a deterministic zero-error verifier reads the message (`notes/CRYSTALLINE_IT_LIMIT_20260912.md`).

So a hybrid is a choice, per role, of **what pins the sibling from outside the arithmetic**. `CRYSTALLINE.md`
lists a hash, the codeword structure of the level, and a random projection. This note adds a fourth and
measures it: **a compressing linear hash with short inputs, whose short inputs are the 2-adic digit planes.**

## 1. The butterfly–hash identity `[T]`

`R = ℤ[X]/(X^h+1)`; a value is `D` bit-planes (two's complement); a key `A = (A_0..A_{D−1})`, `A_d ∈ R_q`, hashes
planes, `H_A(v) = Σ_d A_d·\mathrm{bits}_d(v)`. Key × plane is a sum of negacyclic **rotations**; everything else is
AND / XOR / OR on planes. A node with antipodal children `a, b` has the butterfly `p = (a+b)/2` (handed up),
`d = (a−b)/2` (kept), carry word `c` of `a+b`, borrow word `β` of `a−b`.

> **(C1)** For independent keys `A^L, A^R`, with `A^± = (A^L ± A^R)/2`:
> `H_{A^L}(a) + H_{A^R}(b) = H^↑_{A^+}(p) + H^↑_{A^-}(d) + \mathrm{Def}_{A^+}(c) − \mathrm{Def}_{A^-}(β)`,
> `\mathrm{Def}_A(w) = Σ_d A_d·(2w_{d+1} − w_d) = Σ_{d≥1}(2A_{d−1} − A_d)·w_d + 2A_{D−1}w_D`.

`H^↑` is the key shifted one digit — **one digit of precision is spent per level**, the staircase of `ns1003du`, now
sitting on the key. The first carry digit is the meet, `c_1 = a_0 ∧ b_0`, and `β_1 = 0`: `THE_PROTOCOL.md` §3's "digit 1
is the Merkle sum of meets" is the leading term of the defect. Exact at every node, `h = 8, 16, 32` (`109/109`).

Proof: `a_d + b_d + c_d = s_d + 2c_{d+1}` and `a_d − b_d − β_d = t_d − 2β_{d+1}` digitwise, summed against `A^±`; `s = \mathrm{bits}(2p)`,
`t = \mathrm{bits}(2d)` are the shifts of `\mathrm{bits}(p)`, `\mathrm{bits}(d)`. Two lines.

## 2. The two degenerations are two of the fences `[T]`

- **`A^- = 0` (one key for both children) is (F1).** The odd part drops out; digest `− \mathrm{Def}(c) = H^↑(p)`, a function of `p`
  alone; the compensating tamper is an exact collision (`200/200`). **`[X]` of my own first proposal in this
  session:** "hash the fold values and let the hash commute with the fold" pins nothing, with any key —
  `H(p)` is still a function of `p`. Linearity survives hashing.
- **Gadget key `A_d = 2^dA_0` is (F2).** `\mathrm{Def}` collapses to the carry-out `2^DA_0w_D`; `H_A(v) = A_0·v` is value-linear and
  injective. *No defect ⟺ value-linear ⟺ no compression.* The defect key `B_d = 2A_{d−1} − A_d` measures the departure
  from the gadget, and **the carry word is the currency compression is paid in.**

## 3. The Haar–SIS tree `[T completeness · M binding · D reduction]`

(C1) says: do not hash `(a, b)` and pay carries — hash `(p, d)`; and `p` is handed up, so only odd parts are ever hashed.

> `τ_w = L·\mathrm{bits}(τ_{\text{left}}) + R·\mathrm{bits}(τ_{\text{right}}) + A·\mathrm{bits}(d_w)`, commit `= (τ_{\text{root}}, p_{\text{root}})`.

- **Open** a leaf: the odd parts `d_w` along its path and the sibling labels `\mathrm{bits}(τ_{\text{sib}})`. This *is* `CRYSTALLINE.md` §1's
  "the trace = the digits = sibling data along a path" — the sibling value is never sent, it is `p − d`.
- **Verify**: `τ` upward (rotations and additions mod `q`); the leaf **downward** as `p_{\text{root}} ± d_k ± … ± d_1` — additions
  only. The unit divisions happened once, at commit. Completeness at every leaf, `h = 8, 16, 32`.
- **Bind**: the compensating tamper is `d_1 ↦ d_1 + δ` with `p` fixed; it and every single tamper of an odd part or a
  label moved `τ_{\text{root}}` (`0/900` accepted). The hash sees `d` mod `2^D`, so the **range of `d` is part of the opening's
  type** — `d + 2^D` has the same planes and the same `τ`, and is held only by the range check (`0/112`).
- **Reduction** `[D]`: two accepted openings of one position differ first at some node; there
  `[L|R|A]·z = 0`, `z = \mathrm{bits} − \mathrm{bits}' ∈ \{0,±1\}^*` nonzero. At the toy modulus `q = 3`, `h = 4` every collision found by table
  compiles this way (`65 464/65 464`). Same shape as the forgery compiler (`CRYSTALLINE.md` §4½) — by subtraction,
  no rewinding — and as TIV (`LANDING_DIGITAL.md` §10.2), with a rank-`m` module in place of the rank-1 ideal.
  This is the streaming-authenticated-data-structure tree of Papamanthou–Shi–Tamassia–Yi (quoted from memory)
  with the butterfly's odd part as the node payload.

**What the assumption buys, and what it does not.** With the program proved, the *record* binds with no assumption
(`ℤ`-safety, the mod-4 statement). That is (F2)'s non-compressing end. The *path* is a compressing object and
needs find-hardness whatever is proved about the record; the choice is only which: ROM (Merkle) or Ring-SIS
(here). Ring-SIS buys a verifier with no bit-mixing hash in it — rotations, additions, a range check — which is the
recursion-friendly shape `CRYSTALLINE.md` §2.5 asks for, and the prime condition `2h | q−1` is FRI's own.

## 4. Cost `[T, arithmetic]`

Per level: `h·D` bits of odd part `+ h·⌈\log_2q⌉` bits of label, against `256`. In this model (a leaf is itself `h·D` bits)
that is one leaf plus one digest per level: `200 / 400 / 800` bits at `h = 8/16/32`. The opening returns both children
of every node on the path. The carry and borrow words, `h(2D−1)` bits per node, are owed **only** by a party that
checks (C1) on commitments without seeing values (recursion, aggregation); that party also owes a range proof
for the labels, and that is where coins re-enter.

## 5. Fences

No security level is claimed; `q = 257` with `h ≤ 32` is a toy and no deployment parameters are chosen. The Haar–SIS
tree commits to any word that passes the unit divisions — it is a commitment, not a proximity test. At the
deployed prime a leaf is one `𝔽_p` element, not an element of `R`; the digit planes are then the bits of the residue
and the butterfly is the NTT butterfly mod `p` — **(C1) mod `p` is not checked here** (the halving is a unit
multiplication there, not a shift, so the staircase changes form).

## 6. Next, in order

1. **(C1) at the split prime**: planes of `𝔽_p` residues, the `mod p` reduction as a third defect word beside carry and
   borrow; the cost of an opening with one-word leaves (Goldilocks, as in `rust/diamantane`).
2. **The FRI round on the Haar–SIS tree**: a query needs `f(x), f(−x)` per layer — exactly `(p ± d)`; count what a
   hybrid query saves when one tree serves the layer's pair, and what the challenge `β` does to the labels.
3. **The role split** (one root, two verifiers): full-data roles decode deterministically against `(τ_{\text{root}}, p_{\text{root}})`;
   light roles sample. (F3) forces the split; write the two verifiers against one commitment in `rust/crystalline`.
4. **The bit-native lane**: ARX over `ℤ/2^k = W_k(𝔽_2)` — `+` native, `⊕` digit 0, rotation the shift deck map, the carry
   the meet. (C1)'s defect is the same Witt carry; one constraint system for both.
