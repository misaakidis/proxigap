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

## 7. The split prime: one-word leaves `[T]` — `experiments/ns1007b_split_prime_path.py` (`PASS B1–B5`, ~12 s)

Goldilocks, a leaf is one machine word, the key is **rotational** (one ring element `A`, digit-`d` column `X^dA`, the SWIFFT
shape), `b_v(X) = Σ_d \mathrm{bit}_d(v)X^d` so that `v = b_v(2)`.

- **(B1) The carry is the quotient by `(X−2)`.** In `ℤ[X]`: `b_u + b_v − b_{u+v} = (2−X)X^{-1}·c(X)`, `c` the maj-carry word (`2000/2000`). The
  **value** map is reduction mod `(X−2)`; the **hash** is reduction mod `(X^N+1, q)`; the carry word is exactly what
  separates the two ideals. The defect key of §1 is the single element `(2−X)X^{-1}A`, and §2's gadget degeneration reads `X = 2`.
- **(B2) The reduction trit.** `a + b = 2p_e + kp`, `k ∈ \{−1,0,1\}`, `k = 0 ⟺ a_0 = b_0`; `a − b = 2d + k'p`, `k' ∈ \{−2,−1,0\}`; both decided by the parity
  bit and one comparison (`2063/2063`; the four cases occur equally often). In `ℤ[ζ]` the unit division is legal *because*
  `a ≡ b \bmod 2`, so the trits vanish; mod `p` the parity is a coin and the trits are the price — **at most two bits per node.**
- **(B3) The identity mod `p`.** `L·b_a + R·b_b = A^+(Xb_{p_e} + k·b_p) + A^-(Xb_d + k'·b_p) + (2−X)X^{-1}(A^+w + A^-w')`, `w, w'` the exact quotients, coefficients in
  `[−1, 2]`. The third defect is the public constant `b_p` times a trit and one more unit of range in the carry digits
  (`2063/2063`: 63 honest nodes on `μ_{64}`, 100 edge pairs, 1900 random).
- **(B4) The tree with one-word payload**, at `(q, N) = (257, 64)` and at `q = p`, `N = 16`: every leaf opens, `0/210` tampers accepted,
  non-canonical `d + p` refused. **With `q = p` the hash is `𝔽_p`-linear**: inside an `𝔽_p` arithmetization it costs only the bit
  decompositions of its inputs — `64 + 128N` bit constraints per level and no modular reductions, against
  `1216` bit constraints and `64` reductions mod `257` at `(257, 64)`. `[D]` comparison, not measured: a bit-mixing hash costs
  tens of thousands of constraints per level, an arithmetization-native sponge a few hundred; the SIS node sits between
  and carries a different assumption. Whether `(p, N)` with small `N` is an adequate Ring-SIS instance is **not assessed here.**
- **(B5) Cost, shapes only.** `640` bits per level against `256`; `12 288` against `5 184` at `n = 2^{20}` — `2.37×` the bits, for `40`
  authenticated values (both children at every level) against one.

## 8. FRI on the tree `[T]` — `experiments/ns1007c_fri_on_the_tree.py` (`PASS F1–F4`, < 1 s)

- **(F1)** `f_ℓ = Σ_{s∈\{0,1\}^ℓ} β^s·\mathrm{packet}_s`: a FRI layer is a tensor-weighted sum of all `2^ℓ` even/odd packets.
- **(F2) `[X]` of §6 item 2 as first written.** A Haar path holds two packets per depth (`e^ℓ` and `e^{ℓ−1}o`); the query needs `2^ℓ`.
  The tree serves round `0 → 1` (`f_1 = p_e + β_0d/x`, both on the path) and nothing after it; a change confined to packet
  `(o,e)` leaves the Haar data unchanged and moves `f_2`. **Each FRI layer needs its own tree, as with Merkle: the
  hybrid changes the hash of a FRI transcript, not its shape.**
- **(F3)** The depth-`k` packets are the coefficients, unscaled; the last FRI value is the multilinear extension of the
  coefficient table at `β`, and `f(x)` is the same extension at `(x, x^2, x^4, …)`. Known; restated in the lane's butterfly
  because the table is the object whose binding costs `H` bits in (F3 of §0).
- **(F4)** The deterministic fold (`β = 0`) reads only `e^ℓ` — coefficients at indices divisible by `2^ℓ`. The tree
  **authenticates** the odd parts and **tests** nothing about them (`16/16` odd-coefficient changes invisible). A low-degree
  test on this commitment needs coins, or `q = n` reads. The role split of §6 item 3 is forced twice over.

## 9. Where the lane stands

The lattice-pinned path is a vector commitment whose verifier is rotations, additions and range checks, exact over
`ℤ[ζ]` and over `𝔽_p`, with the carry word (and mod `p` a trit) as the only non-linearity — and that non-linearity is the
repo's meet. It does not shorten FRI and does not test proximity. What it offers a hybrid is (i) an algebraic hash in
the recursion circuit, (ii) full-path authenticated butterfly data per opening, which is what a **deterministic
full-data role** (DA reconstruction, unique decoding along paths) consumes, and (iii) one commitment `(τ_{\text{root}}, p_{\text{root}})` that
both roles check. Next: §6 items 3 and 4, in that order; and a Ring-SIS parameter assessment for `q = p` before any
claim leaves this note.

## 10. One root, two verifiers — `rust/crystalline/src/haar_sis.rs` (6 tests)

Item 3, in the reference crate, over `diamantane`'s Goldilocks and NTT order (positions `c`, `c + m/2` antipodal at every level),
`(q, N) = (257, 64)`, public keys derived from a fixed string (the publicness fence of `CRYSTALLINE.md` §4).

- `HaarSisTree::commit` → `Commitment { tau_root, pe_root }`; `open(index)` → the odd parts and sibling digests.
- **Light role** — `verify_opening`: which child the path takes is fixed by the index, never by the prover; returns the leaf
  **and the authenticated antipodal pair of the deterministic tower at every level**.
- **Full-data role** — `reconstruct`: any `κ` authenticated leaves → the unique polynomial → re-encode → **recommit and compare**.
  Deterministic, exact, erasure mode; acceptance means the committed word *is* that codeword.
- The test that states the split: a committed **non-codeword** passes the light verifier at every position, the corrupted one
  included, and is refused by the full-data role (`NotTheCommittedWord`). The tree authenticates; only a full read, or
  coins, tests (§8 F4).

- **Full-data role, error mode** — `decode_unique` + `audit` (open item 3, done). On the smooth domain the coefficients of the
  word at degrees `κ..n` are the syndrome of the error alone, so `diamantane`'s Berlekamp–Massey gives the locator, its roots on
  `μ_n` the support, the rest the codeword. `audit` first requires that the word **is** the committed one (recommit and compare),
  then returns `Codeword`, or `Corrected { codeword, support }` — **the committer's deviation, named exactly: a canonical, checkable
  accusation** — or `BeyondUniqueRadius`. Tested at `e = 1, 2, 7, 16 = ⌊(n−κ)/2⌋` on `μ_{64}`, and refused (never mis-corrected) at `17`.
  The support it returns is the campaign's own object: the error set `T` whose locator the record `e_j(T)` is about.

Unbenchmarked; no security level claimed.

## 11. ARX is linear on digit polynomials `[T]` — `experiments/ns1007d_arx_is_linear.py` (`PASS A1–A5`, ~2 s)

Item 4. With `b_v(X)` the digit polynomial of a machine word (`v = b_v(2)`), `w = 32`:

> **XOR** `b_u + b_v = b_{u⊕v} + 2b_{u∧v}` · **ADD** `X(b_u + b_v − b_s) = (2−X)c(X) + 2X^wc_o` · **ROT** `b_{\mathrm{rotl}(v,r)} = X^rb_v − (X^w−1)b_{hi}`

XOR is addition with the meet left where it falls (digit 0 the value, digit 1 the meet — `THE_PROTOCOL.md` §3, on one word);
ADD re-injects the meet one digit up, and that re-injection is the factor `(2−X)` of §7 (B1); rotation is multiplication by
`X^r`, exact in the cyclic ring, with a wrap word of `r` bits otherwise. **Every row is `ℤ[X]`-linear.**

- **(A2) Sound on binary witnesses**, exhaustive at `w = 4`: each row holds **iff** the result and the carry / meet / wrap word are the
  true ones (`65 536 + 65 536 + 3 584` tuples). A binary witness satisfying the rows *is* the computation; no multiplication gate appears.
- **(A3) One equation for a ChaCha20 block** (RFC 7539 vectors asserted): `336` additions, `320` xors, `320` rotations `= 976` rows `D_tz = 0`;
  with one public key per row, `Mz := Σ_tA_t·(D_tz) = 0` in `R_q` — **one ring element, 576 bits**, `M` public, fixed by the wiring and the
  keys. Honest witness: `Mz = 0`. Single flipped witness bits: `0/400` accepted.
- **(A4) A false accept is a short kernel vector of the row keys**: row defects of binary words have coefficients in `[−3, 3]`, so
  `Mz = 0` with a failing row is a Ring-SIS solution of `∞`-norm `≤ 3`; at a toy modulus every false accept found compiles so (`235/235`).
- **(A5)** `56 512` witness bits, `976` rows, `0` multiplication gates; the only non-linear obligation is booleanity, uniform over the witness.

> **ARX correctness = (`z` binary) ∧ (one linear equation), under Ring-SIS on the row keys.**

**Fence.** The verifier here holds `z`. A succinct verifier needs a commitment to `z` and a proof of "binary and `Mz = 0`" — the native
statement of lattice proof systems; not constructed here, and it is where coins re-enter. That addition is linear given its carries is
classical; what is recorded is the **form** — carry as `(2−X)`-quotient, meet as digit 1, rotation as `X^r` — because in that form the
ARX trace, the path hash of §3 and the split-prime butterfly of §7 are statements about the same objects: binary polynomials, a key
ring, and one defect word.

## 13. Parameters `[T arithmetic · recorded estimator runs]` — `experiments/ns1007e_sis_parameters.py` (`PASS P1–P4`, < 1 s)

Open item (1). Two attack families: **(L)** lattice reduction — numbers *recorded* from the lattice estimator (commit `53da5982`,
Sage 10.9, `∞`-norm SIS, MATZOV and core-SVP classical/quantum; calibrated in-session on its shipped Dilithium3 set) — and **(W)**
generalized birthday (Wagner's `k`-tree), computed in the harness. Ring structure ignored on both sides, as is standard.

- **`[X]` (P1) `(q, N) = (257, 64)` is not a 128-bit instance.** (W) `2^{106.4}` < (L) `2^{114.5}` (quantum core-SVP). It is SWIFFT's level for
  SWIFFT's reason. §3–§4, §7, §10 used it as a shape and said so; the numbers `576`, `640`, `12 288`, `2.37×` are that shape's.
- **(P2) The path is priced by `L = N\log_2q`, and (W) binds before (L)** at every shape with `L ≤ 1100`. 128 bits needs `L ≥ 620`.

  | `(q, N)` | `L` | label bits | (W) | (L) MATZOV / core-SVP-c / core-SVP-q |
  |---|---|---|---|---|
  | `(257, 64)` | 512 | 576 | `2^{106.5}` | `2^{154.6} / 2^{126.1} / 2^{114.5}` |
  | `(769, 64)` | 614 | 640 | `2^{126.7}` | `2^{183.5} / 2^{171.7} / 2^{155.8}` |
  | **`(1153, 64)`** | 651 | **704** | `2^{134.2}` | `2^{189.0} / 2^{186.6} / 2^{169.3}` |
  | `(12289, 64)` | 869 | 896 | `2^{177.9}` | `2^{247.9} / 2^{205.7} / 2^{187.0}` |
  | `(257, 128)` | 1025 | 1152 | `2^{208.9}` | `2^{285.3} / 2^{303.1} / 2^{275.1}` |
  | `(p, 8)` | 512 | 512 | `2^{106.4}` | `2^{151.6} / 2^{139.6} / 2^{126.7}` |
  | `(p, 16)` | 1024 | 1024 | `2^{208.8}` | `2^{288.3} / 2^{279.2} / 2^{253.3}` |

  **The crate now uses `(1153, 64)`** (`rust/crystalline/src/haar_sis.rs`, 6 tests pass): `768` bits per level, `14 720` at `n = 2^{20}`, **`2.84×`** a
  Merkle path. The `𝔽_p`-linear variant (§7 B4) needs `N = 16`: a `1024`-bit label is the price of having no reductions in-circuit.
- **`[X]` (P3) "one ring element, 576 bits" for a ChaCha20 block (§11).** The row-key instance has `B = 3` and a column count that **grows
  with the trace**, and (W) grows with it: at `N = 64` one block is broken at `2^{51.4}`. `N = 256` (2304 bits) holds `2^{213.9}` at one block and
  falls below `2^{128}` past `2^{23}` columns — about 130 blocks; `N = 512` (4608 bits) holds for every `m ≤ 2^{59}`. The floor as `m → ∞` is
  `≈ 2\sqrt L` bits. So **one equation for a whole trace costs `L ≥ 4096` output bits, or the trace is re-keyed in segments.** §11's identities,
  soundness and reduction are untouched; only its size claim is withdrawn.
- **Estimator caveats, kept visible.** It was not stable for `m ≫ n` (infinite or non-monotone values at `m = 8192, 16384`); since extra
  columns never hurt an attacker, the figure taken is the minimum over the `m` scanned. The (W) model is about 4 bits kind to the
  defender exactly at SWIFFT's boundary (`2^{110.6}` against the published `2^{106}`) and is the plain `k`-tree figure elsewhere. Structured
  row keys (`A_t = G^tA`) are a different assumption and are not assessed. None of this is a proof.

## 14. Where the coins belong `[T · M · D]` — `experiments/ns1007f_where_coins_belong.py` (`PASS G1–G3`, < 1 s)

Open item (2) was "a proof of *binary and `Mz = 0`* against a commitment to `z`". Before building it, what is each half worth?

- **(G1) The linear rows alone accept a wrong computation.** Set every meet, carry and carry-out to **zero** and let digits grow
  (`x := b_u + b_v` digitwise for XOR and ADD alike; rotation coefficientwise). All `976` rows of the ChaCha20 block hold over `ℤ[X]`;
  `1296/2304` words are non-binary; the output is a **`ℤ`-linear function of the input** (`f(a) + f(b) = f(a+b)`, digit by digit) and is not
  ChaCha20. So the rows carry no non-linearity whatever: **booleanity of the witness is the entire non-linear content of the cipher.**
  The dictionary once more — digit 0 is linear and the meet is the one non-linearity — with the addendum that the meet is only
  *forced* to be the meet by the digits being bits.
- **(G2) With coins, one field element replaces the row keys.** On a binary witness every row is a family of per-digit integer equations
  with values in `[−3, 3]`, so `ℤ` and `𝔽_p` agree; a random batch is `0` on the honest witness and `0` with probability exactly `1/p` on a violating
  one (`164/40 000` at `p' = 251`, expected `159 ± 13`; `0/2000` at Goldilocks).
- **(G3) The rule `[D]`.**

  | | size | trace length | assumption |
  |---|---|---|---|
  | coin-free row batch (§11, priced in §13) | `2304–4608` bits, security `≈ 2\sqrt L` | limited | Ring-SIS on the row keys |
  | batch with coins | `128` bits of challenge | any | none |
  | verifier without coins | holds `z` (F3) — recomputing the cipher is cheaper than either | | |

  **`[X]` the role of §11's one equation:** it fills no role a random batch does not fill better. **SIS belongs in the commitment** — the
  object must be fixed before any challenge exists, which is why the path (§3, §7, §13) needs find-hardness and why that is the
  place to spend it. **Coins belong in the batching.** Open item (2) is therefore not a new construction: it is an ordinary
  interactive-oracle proof of `{`booleanity, one batched linear row`}` whose hash is the Haar–SIS node (§8 F2: the hybrid changes the
  hash of a transcript, not its shape).

**What survives of §11.** The three identities and (A2): rows + booleanity *is* the computation. That is a **uniform arithmetization of
any ARX program** — two constraint types, `b^2 = b` and one running inner product, the program living only in public coefficients.
No cost claim is made against lookup-based arithmetizations.

## 15. The lane, closed out

**What holds.** (i) The butterfly–hash identity over `ℤ[ζ]` and `𝔽_p`: carry `=` `(X−2)`-quotient, first digit the meet, one trit at the split
prime. (ii) The Haar–SIS tree: a vector commitment at `(1153, 64)` whose verifier is rotations, additions and range checks, `2.84×` a
Merkle path, returning the whole authenticated fold path; in the reference crate with a light verifier and a deterministic full-data
verifier (erasure mode, and error mode to the unique-decoding radius, naming the committer's deviation exactly). (iii) ARX as linear
rows plus booleanity.

**What was tried and withdrawn, with the reason kept.** Hashing the fold values (§2 — linearity survives hashing); one tree serving a FRI
query (§8 — a layer needs `2^ℓ` packets, a path holds two); `(257, 64)` as parameters (§13 — generalized birthday, `2^{106}`); one 576-bit
equation for an ARX trace (§13 — priced by trace length; §14 — dominated by a random batch).

**The shape of every retraction is the same, and it is the lane's one finding:** determinism is free where nothing is compressed and
nowhere else. The fold, the record, unique decoding and the full-data verifier compress nothing and need no assumption and no coins
(given the program). A commitment compresses before any challenge exists and needs find-hardness — ROM or Ring-SIS, a choice. A
succinct test compresses after, and needs coins. A hybrid is the assignment of each role to its column; this note is that assignment.

**Left for whoever continues.** The FRI/IOP run over the Haar–SIS node in `rust/crystalline` (replace `merkle` behind a trait; nothing to
prove, something to benchmark); a constant-time, vectorised `add_rotations`; and — the one mathematical item, **done: §16** — whether the **structured**
keys `A_t = G^tA` (row shift = one ring multiplication) are a sound assumption, since that alone would let an AIR's row-shift act on
commitments.

## 16. Power keys `A_t = G^tA` `[T breaks · C assumption]` — `experiments/ns1007g_power_keys.py` (`PASS S1–S6`, < 1 s)

§15's one mathematical item. Commit a column as `C(z) = Σ_tG^tA·z_t`; then the AIR's row shift acts on the commitment by one ring
multiplication, `C(\text{shift } z) = G^{-1}(C(z) − Az_0) + G^{T−1}Az_{\text{new}}` (S1). A collision is a nonzero short `Z(Y) = Σ_tz_tY^t ∈ R[Y]` with `Z(G) = 0` in `R_q` —
**a short polynomial vanishing at a public point**; the collision lattice is the ideal `(q, Y − G)` of `R[Y]` cut to degree `< T`.

- **Break 1 — periodicity `[T]`.** If `q ≡ 1 \bmod 2N` the ring splits, `R_q ≅ ℤ_q^N`, and **`G^q = G` for every `G`**: the keys repeat with period
  `\mathrm{ord}(G) \mid q−1`, `Y^{t+\mathrm{ord}} − Y^t` is a weight-2 ternary kernel vector, and two distinct binary columns collide (exhibited at `(257, 64)`,
  rows `2` and `258`). So `T ≤ \mathrm{ord}(G) ≤ q − 1`: at the crate's `(1153, 64)` at most `1152` rows — one ChaCha20 block (`976`) and no more. At
  `q = p` (Goldilocks) the bound is `2^{64} − 2^{32}` and is no constraint. **The NTT-friendliness the lane wanted (`2N \mid q−1`, FRI's own condition) is
  exactly what makes the period short.**
- **Break 2 — a point in a subring decomposes the instance `[T]`.** For scalar `G ∈ ℤ_q` the equation splits into `N` independent one-row
  instances, one per coefficient; broken by exhaustive search at `T = 12`, and the break lifts to a collision of binary columns in the full
  ring — `n = 64` bought nothing. The same argument applies to `G` in any proper subring `R'` (`n` drops to the rank of `R'`). `G` must generate.
- **Not a break, a change of assumption — `G` a `T`-th root of `X` `[T]`.** If `2NT \mid q−1` such `G` exists, `Y ↦ G` is a ring homomorphism
  `ℤ[Y]/(Y^{NT}+1) → R_q`, and the collision lattice is an **ideal of the `2NT`-th cyclotomic ring, of norm `q^N`**: a short vector in an ideal lattice.
  That is **TIV's shape** (`LANDING_DIGITAL.md` §10.2 — "one short element of a rank-1 ideal") with `N` primes above `q` in place of one, i.e.
  Ideal-SVP at a constant factor rather than Ring/Module-SIS: strictly more structure, quantum algorithms known at sub-exponential
  factors (CDPR, CDW — quoted from memory), none at constant factors. **The program's own lattice question reappears as the soundness
  of the most natural structured key.**
- **A non-split modulus has no short period `[T]`.** `q ≡ 3 \bmod 8`: two irreducible factors, exponent `q^{N/2} − 1` (`14 640` at `(11, 8)`, `214 358 880` at
  `(11, 16)`; random units have order `> 1000` in `199/200` draws), and `G^q = G` fails. The price is the NTT.
- **Verdict `[C]`.** Beyond the two breaks the structure gives an attacker nothing §13 does not already count: integer `z_t` is the sub-instance
  `SIS(n = N, m = T)` on the columns `\mathrm{vec}(G^t)`, a column choice the generic attacker already has; short binomials `cY^k − c'` need
  `7^{2N} ≥ q^N`, false at `(1153, 64)` and `(p, 16)` by hundreds of bits. **But there is no reduction from SIS.** This is the "vanishing SIS" family
  (Cini–Lai–Malavolta 2023, quoted from memory), whose own degree restriction is Break 1. *Power keys are sound* stands `[C]`, with two
  necessary conditions proved — `\mathrm{ord}(G) > T`, and `G` in no proper subring — and **the `q = p` variant of §7 (B4) is the only lane shape
  that meets the first for a long trace.** So the two properties that variant has — `𝔽_p`-linear in-circuit, and row shift acting on
  commitments — come together, at a `1024`-bit label (§13).

## 17. Can the program design *optimal* protocols? `[D]` — `experiments/ns1007h_optimality_ledger.py` (`PASS O1–O2`)

"Optimal" means: meets a **proved lower bound**. The program is unusual in having both halves — exact counts from above (the ladder, the
censuses, the rung `a^*`) and impossibility results from below (the vacuity theorems, the zero-entropy sampler, (F1)–(F3)). So it can do
more than design: it can **certify**, per role and per resource, that nothing better exists. Where, exactly:

| resource | lower bound | protocol meeting it | gap |
|---|---|---|---|
| full-data role: bits read | `P + C ≥ H` `[P]` | crystalline opening at an odd leaf | **0**, bit for bit |
| full-data role: coins, error | `≥ 0` | `reconstruct` / `audit` (§10) | **0** |
| unique-decoding radius | `(n−κ)/2` `[P]` MDS | `audit` | **0** |
| light role: queries for 128 bits | `128/\log_2(1/ρ)` `[P]` | FRI at `δ^*` (given the program) | `a^*/n`: **≤ 3 queries** |
| light role: coins | `> 0` for any succinct test `[P]` (F3, §8 F4) | FRI challenges | not quantified |
| batching | coin-free needs `L ≥ 4096` bits (§13) | random batch, 128 bits (§14) | coins dominate |
| commitment path | `2λ = 256` bits/level (birthday, generic) | Haar–SIS `768`; Merkle `256` | `2.84×`; Merkle `0` *against an unproved hash* |

**The number.** Queries for 128 bits from the query term alone, `n = 2^{20}`, `a^* = 8193` (the handoff's figure, an input here):

| rate | unique `(1−ρ)/2` | Johnson `1−\sqrtρ` | **`δ^*`** | floor `128/\log_2(1/ρ)` |
|---|---|---|---|---|
| `1/2` | 309 | 256 | **131** | 128 |
| `1/4` | 189 | 128 | **66** | 64 |
| `1/8` | 155 | 86 | **44** | 43 |
| `1/16` | 141 | 64 | **34** | 32 |

The Johnson radius pays `2×` at every rate; `δ^*` is within three queries of a floor no RS proximity test can beat. Deployed systems already
*conjecture* capacity; what the program adds is that **`a^*` is exact** — the slack is a known number, not a proof artefact, so parameters
can sit at the true edge. (`LANDING_DIGITAL.md` §11 is the same fact read as a warning: the margin is a distance to a cliff.)

**The fence, which is the lane's finding again.** Every zero-gap line is a non-compressing object; every compressing one is a comparison
with the best known attack, and no program about proximity can change that. *Optimality is a theorem where nothing compresses.* The
honest form of the belief is therefore: **the program can design and certify optimal protocols for the information-theoretic roles —
decoding, reconstruction, audit, and the query complexity of the proximity test — and for the computational roles it can only choose
an assumption.** Not quantified here, and needed before "optimal" is said of a whole system: the `ε_{mca}` and list terms of the master
formula at `δ^*` (the prize's own subject), and prover time.

## 18. One application, and its optimal protocol: data availability — `experiments/ns1007i_da_protocol.py` (`PASS D1–D4`, < 1 s)

**Why this one.** It is where every zero-gap line of §17 is used at once: RS on a smooth domain, a light role that samples, a full-data
role that reconstructs deterministically, and a sample count that is *exactly* the prize's radius. No trusted setup; no fraud proofs,
hence no honest-full-node-within-a-timeout assumption.

**The protocol — "every sample is a fold path".**
- **Commit**: the word and its FRI layers `f_0 … f_k` (challenges public, derived from the commitment), one authenticated tree per layer
  (Merkle or the Haar–SIS node — §8 F2: one tree per layer either way).
- **Sample** (light): `s` uniform positions; each is answered with the symbol **and its whole fold path** down to the last layer, which is read
  in full. Accept iff every path verifies.
- **Rebuild** (full): any `κ` symbols *whose paths verify*, interpolated. **Erasure mode, `m^* = κ`**, deterministic, no coins, no error decoding —
  `reconstruct` of §10 as it stands.
- **Accuse** (full, optional): `audit` names the producer's deviation exactly. Nobody's safety depends on it.

Let `G` be the set of positions whose paths verify. Clients accept with probability `(|G|/n)^s`, so an accepted block has `|G|/n ≥ 2^{−λ/s}`.
Consistency needs **`G` on one codeword** — correlated agreement at agreement `|G|`. *So the sample count is set by how far down agreement
is proved*, and this is the whole dependence on the program:

| rate | unique `(1+ρ)/2` | Johnson `\sqrtρ` | **the rung `ρ + a^*/n`** | floor |
|---|---|---|---|---|
| `1/2` | 309 | 256 | **131** | 128 |
| `1/4` | 189 | 128 | **66** | 64 |
| `1/8` | 155 | 86 | **44** | 43 |
| `1/16` | 141 | 64 | **34** | 32 |

- **Floor `[P]`.** A producer serving a `(ρ − 1/n)` fraction makes the data unrecoverable and is accepted with probability `(ρ−1/n)^s`: so
  `s ≥ λ/\log_2(1/ρ)` for **any** sampling scheme over **any** commitment. At the rung the protocol is within 3 samples of it at every rate;
  with agreement proved only to Johnson it pays `2×`. **This is the prize's content read as a data-availability parameter.**
- **`[X]` the obvious design is `18–66×` the floor.** "Prove the word `δ`-close, sample bare openings, let the reconstructor decode errors":
  corrupted symbols reach the reconstructor, the threshold becomes `m^* = κ + 2δn`, and per-sample soundness `\log_2(n/m^*)` collapses.
  Optimised over `δ`: `34× / 43× / 53× / 66×` at rates `1/2 … 1/16` (`18–31×` even with unbounded decoding). I expected the optimum to be a
  better radius; it is not a radius at all — it is **to keep errors away from the reconstructor**, so that the full-data role stays in the
  zero-gap column of §17. (And in that design the optimal `δ` sits *below Johnson*: the prize would not have mattered.)
- **Cost per sample `[T]`.** Fold path at `n = 2^{20}`, 256-bit hash: `51 200 / 25 600 / 15 360` bits at folding arity `2, 4, 16`, against `5 184` for a bare
  opening. Rate `1/4`, arity 16: **127 kB per client at the rung, 246 kB at Johnson.** No lower bound is claimed for the per-sample cost of a
  transparent scheme — that is a compressing object (§17).
- **Toy end-to-end `[T]`**, `n = 64`, rate `1/4`. *Corrupter* (`w = c + e` on `E`, deeper layers from `c`): `G = \{x : x, −x ∉ E\}` exactly; every
  verified symbol is a symbol of `c`; two full nodes with **disjoint** verified sets rebuild the same data; clients accept at rate `(|G|/n)^s`.
  *Split-brain* (`c_1` on a union of `μ_{16}`-cosets, `c_2` elsewhere, every layer stitched lineage by lineage): the last layer is read in full and
  has to choose; `G` is the `c_1` region exactly and no verified symbol lies on `c_2`. A region not closed under the path's sibling relations
  verifies **nowhere** (found by accident) — `G` is built from blocks, the handoff's word for the same cosets.

**Fences.** That `G` lies on one codeword for *every* producer down to `|G| = κ + a^*` is the standing assumption; the toy shows the
mechanism. `a^* = 8193` is the handoff's figure. Deriving `β` from the commitment is Fiat–Shamir (ROM) unless a beacon supplies it. The
usual network-level hypothesis of sampling schemes — enough clients, collectively covering `κ` verified positions — is unchanged. The
protocol's shape is FRI-based data availability sampling as in the literature (FRIDA, quoted from memory); what the program
contributes is the **sample count at the exact rung**, the certificate that it is within 3 of optimal, and a full-data role with no
coins and no error decoding.

## 19. Making it non-interactive with the fold — `experiments/ns1007j_noninteractive_da.py` (`PASS N1–N4`, ~55 s)

§18's protocol has one interactive ingredient besides the sampling itself: the fold challenges `β_ℓ`, which the producer must not know
before layer `ℓ` is fixed. (A fixed public `β` is dead on arrival: `u = c − βv`.) Four ways to get them from the fold, in order of how much
of the fold they use:

- **`[X]` No challenge — the deterministic fold, one lineage per sample `[T]`.** Follow a client-chosen even/odd lineage through the packet
  tree and check the last packet constant. For the split-brain word with `c_1 − c_2 = X^{s_0}`, every butterfly relation holds and the last
  packet is constant on `15/16` lineages: detection probability `1/κ`, and verified symbols lie on two codewords. §8 (F1) from the other
  side — `β` is what batches the `2^ℓ` lineages, and §14 says batching needs coins.
- **`[X]` A challenge that is a linear function of the word — broken with probability 1 `[T]`.** Every value the fold itself produces (`p_{\text{root}}`,
  any fold value, any syndrome) is `𝔽_p`-linear in the word. With `β_0 = L(w)`, `g = v` far, `p_e = c_e − βv`, the folded word is the codeword `c_e` and
  `β = L(w)` is **one linear equation in `β`**: `β = \mathrm{mean}(c_e)/(1 + \mathrm{mean}(v))`. Exhibited: all 64 paths verify, the last layer is constant, two disjoint
  sets of verified symbols rebuild **different** data, and `w` agrees with either in only `16/64` places. **(F1) — a linear map cannot
  authenticate its own inputs — at the level of the challenge.**
- **The digest of the fold `[M]`.** Derive `β` from the lattice hash of the layer (§3, §7: keys × **bit planes** — the bit decomposition is its
  only non-linearity; the carry, once more). The same attack family now needs a fixed point of `β ↦ h(τ(w_β))`. Over a toy challenge
  space of 256 and 400 random instances the number of fixed points has mean `1.11` and is zero in a fraction `0.34` (`1/e = 0.37`): **the statistics
  of a random function.** The family succeeds at the grinding rate and no better; 128 bits needs a challenge space `≥ 2^{128}` (an extension of
  the 64-bit field), exactly as under a random oracle.
- **The protocol `[T]`.** Header `=` (layer commitments, last layer); `β_ℓ = h(τ(\text{layer } ℓ), β_{ℓ−1})`, chained. Header and paths are **deterministic
  functions of the data**: two nodes that never talked derive identical headers and serve interchangeable paths (`CRYSTALLINE.md` §2.4,
  canonical transcripts, now doing work); the producer can go offline after posting the header. Against the corrupter and the
  split-brain producer the verified set `G` is as in §18 — on one codeword.

**What it rests on.** Binding: Ring-SIS (§13). Soundness of the derived challenges: that the digest is **correlation-intractable for FRI's
bad-challenge relation — `[C]`, a new assumption, not implied by Ring-SIS.** One attack family was tested. The random-oracle heuristic is
**replaced, not removed**; what is gained is a single assumption family for the whole stack and a verifier with no bit-mixing hash in it.
The known route to *proving* such a statement (correlation-intractable hashes from lattice assumptions) needs the bad challenges
to be efficiently enumerable from the committed word; the program describes them explicitly (`THE_DIGITAL_PROOF.md` §4–§5: a bad challenge is
a scalar times a resultant twist), which is the right kind of description, but the census of them is exponential — so that route is
open, not closed.

**The lane's finding, a fourth time.** No coins: unsound (`1/κ`). Coins that are linear in the word: no coins. The only thing in the fold
that is not linear is the digit decomposition — the carry, the meet — and it is exactly what the non-interactive protocol has to lean on.

## 20. The information-theoretic optimum `[T arithmetic · D]` — `experiments/ns1007k_it_optimum.py` (`PASS`)

Against an unbounded producer the answer depends on one modelling question: **is the word fixed before the client's coins exist?**
(`n = 2^{20}`, rate `1/4`, 64-bit symbols, `λ = 128`.)

| world | client reads | coins | assumption | status |
|---|---|---|---|---|
| **1** nothing assumed | `2 097 152` bytes `= H` | none | none | **optimal, zero gap** |
| **2** the word is a fixed oracle | `21 120` bytes | `k/τ` rounds, public | non-equivocation | samples within 3 of the floor; bits per sample **open** |
| **3** the oracle realised computationally (§18–19) | `126 720` bytes | derived | hash or Ring-SIS | `6.0×` world 2 |

- **World 1.** A header shorter than the data binds nothing against an unbounded producer (pigeonhole, (F3)), so sampling is meaningless and
  the optimum is to read the data: `P + C = H`, attained bit for bit by the crystalline opening, zero coins, zero error. **The only
  information-theoretically optimal protocol that needs no model is the full-data role.**
- **World 2.** Every hash is replaced by "the network cannot equivocate". Then §18 is information-theoretic throughout: samples `≥ λ/\log_2(1/ρ) = 64`
  for any scheme, 66 at the rung. **Only symbols are read**, `(k/τ)·2^τ·64` bits per sample — and the best arity *changes*: `τ = 1` or `2` (`2 560` bits), not
  the `τ = 4` that wins once hashes are paid for. What remains open is the log factor: 40 symbols per sample against a trivial bound of one;
  constant-query proximity proofs exist asymptotically, so this gap belongs to the proximity test, not to this program.
- **World 2′ — non-interactive *and* information-theoretic `[D]`.** Possible only if the producer writes down the answer to every challenge and
  the client picks `β` privately (§19's first bullet is the degenerate `|B| = 2`). Error per round `|\mathrm{Bad}|/|B|`. **But `δ^*` is *defined* by
  `|\mathrm{Bad}| ≤ 2^{−128}|𝔽|` — up to `2^{128}` bad challenges in a 256-bit field — and no enumerable `B` dominates that.** So the rung and
  information-theoretic non-interaction are incompatible: capacity needs a challenge space too large to write down, and writing the
  challenges down forces a retreat to a radius where `|\mathrm{Bad}| = \mathrm{poly}(n)`, toward Johnson and its `2×`. (One enumerated round at `|B| = 2^{10}n` is already `2^{28}`
  words.) The margin-is-a-cliff of `LANDING_DIGITAL.md` §11, seen from the protocol side.
- **World 3** is what §18–§19 built. Reading the three lines together: sampling buys a factor `99` over reading the data; realising the oracle
  costs `6` of it back; non-interaction costs an assumption (ROM, or the `[C]` of §19), never bits.

## 21. Set reconciliation inside the code — `experiments/ns1007l_reconcile_by_decoding.py` (`PASS R1–R4`, ~55 s)

**Setting.** §18's block, encoded **systematically**: the data are the codeword's values on the subgroup `μ_κ` — a block of the fold — and the
other `n/κ − 1` cosets are parity. A node usually knows most of a block already (its mempool, the previous state): a guess `\hat D` differing
from `D` in `d` of `κ` symbols. Reconciliation wants `≈ d` symbols of communication, not `κ`.

**The observation.** *Reconciliation is error correction, and the code is already there.* The node forms (`\hat D` on `μ_κ`) + (`m` parity symbols
fetched from anyone): a word of the punctured code of length `κ + m` with at most `d` errors, all in its own guess. It decodes, **re-commits,
and compares with the header.**
- The parity symbols of the availability code are a **rateless sketch** — any `m`, from any peers, in any order. Nobody computes or sends a
  sketch; it is what the network stores anyway.
- The header makes decoding **self-verifying** — deterministic, zero error: a wrong or malicious symbol can only cause a retry, never a
  wrong block. So reconciliation needs **no fold paths and no authentication paths at all**, unlike sampling. It is a full-data role and sits
  in §17's zero-gap column.

| case | symbols | against the bound | status |
|---|---|---|---|
| differences at **known** positions | `d` | `d` — **zero gap** | `[T]` `200/200`, erasure mode, no coins |
| differences at **unknown** positions | `2d` | `1.74×` (`d + \log_p\binom κd`) | `[T]` `200/200`; `2d−1` exhibits two blocks within `d` of one word |
| `d` unknown, **rateless** | stops at `2d` exactly | — | `[T]` `60/60`, never a wrong block |
| `b` bad symbols served first | stops at `2(d+b)` | — | `[T]` `30/30`, still the right block |

At `n = 2^{20}`, `κ = 2^{18}`, `d = 2^{10}`: **`8 192` or `16 384` bytes against `2 097 152`** — `128×` less than the block, with no new object in the protocol. A generic
difference sketch over a 64-bit universe costs the same `2d` words but has to be computed and sent by one peer that holds the whole block.

**The gap that is left is the prize's other half.** With the header as tie-break the information-theoretic requirement is `m ≥ d + \log_p\binom κd`
— about `1.15d` here — and reaching it means decoding **beyond the unique radius** on a smooth domain: list decoding toward capacity, with the
commitment selecting from the list. Unique decoding pays `2d`. So the two halves of the program price the two roles of one network:
**correlated agreement at the rung sets the light client's sample count (§18), and list decoding toward capacity would set the
reconciling node's download.** The second is not used here; `2d` is what is built.

**Fences.** The node must know the *alignment* of what it has (which entry of the block each known item occupies) — reconciling unordered
sets needs a canonical order first, as in every compact-block scheme. Decoding here is Berlekamp–Welch at toy size; at scale it is
`diamantane`'s syndrome decoder restricted to the fetched positions, not built. The header check costs one re-commit.

## 22. Improve and simplify — `experiments/ns1007m_simplify.py` (`PASS M1–M5`, < 1 s)

**`[X]` The tempting simplification breaks it `[T]`.** "Derive all the challenges from the first commitment" (one hash, one tree with the layer
values as node payloads). If the producer knows `β_1` before it fixes layer 1 it **sacrifices a sibling**: for one `y` of each pair `±y` it sets `f_1(y)`
honestly and *solves the single linear check* for `f_1(−y)` so that the fold lands on a codeword's layer. On a **garbage** word: `|G| = n/2`, last layer
constant, disjoint verified sets rebuild different data. With chained challenges the same producer must fix `f_1(−y)` before `β_1` exists:
`|G| = 0`. The round structure is not an artefact — it is what the check *is*.

**The simplification that works: let the header define validity `[T]`.** §21 found that a full node's decode is self-verifying (re-encode,
re-commit, compare). Apply that to consistency itself:

> **The block is `D` if the committed word is the codeword of `D`, and *void* otherwise.**

From **any** `κ` authenticated symbols a full node interpolates, re-commits and compares: equal → `D`; different → **void, with certainty**, because
the symbols were authenticated against the same header. Measured: for a corrupted word and a garbage word, 200 random `κ`-subsets give
`185` and `200` *different* interpolants and **one verdict**; for a codeword, the data every time. Every full node agrees, with no proximity proof.
The light client then needs **availability only**: `⌈λ/\log_2(1/ρ)⌉` bare openings.

| | v1 — fold paths (§18–19) | **v2 — header-defined validity** |
|---|---|---|
| committed | word + `k/τ` layers, a tree each | the word; **one tree** |
| challenges | chained; Fiat–Shamir or the `[C]` of §19 | **none** — non-interactive with nothing to derive |
| samples | 66 (the rung) | **64 = the floor, exactly** |
| bits per sample | `15 360` | `5 184` |
| light client | `126 720` bytes | **`41 472` bytes** (`3.06×` less) |
| fixed-oracle world (§20) | `21 120` bytes | **`512` bytes = 64 symbols: zero gap on both axes** |
| assumptions | binding + the program + FS / correlation-intractability | **binding** |

Rebuild, reconcile (§21) and accuse (§10 `audit`) are unchanged — they never used fold paths.

**What v2 gives up, which is exactly when v1 is needed `[D]`.** A v2 light client cannot tell `D` from *void*. Harmless when the block is **bytes**
(void = empty, and everyone agrees which). Not harmless when something else speaks about the block **as a polynomial** — a validity proof
whose public input is the blob, an evaluation claim, a state root derived from `D`: then the header must pin *one polynomial* for parties
who never reconstruct, and that is a proximity statement. There v1 is the answer and the rung is its sample count. **The prize prices
exactly the blocks that are inputs to proofs.**

**If v1 is needed, two safe improvements `[T]`.** Stop folding early and read the small last layer once per client, not once per sample, and
pick the arity for that: arity 32, two rounds, last layer `2^{10}` symbols — `10 496` bits per sample, **`94 784` bytes (25% less)**. And v1's rebuilders
and reconcilers use the re-commit check, not fold paths; fold paths are for light clients only.

**On the hash.** For v2 the default is a plain 256-bit Merkle tree: smallest, simplest, and §13 priced the Haar–SIS node at `2.84×`. The
Haar–SIS node earns its place only where the path is verified *inside a circuit* (§7 B4).

**The lane's finding, turned into a design rule.** Wherever some party re-commits, consistency is free and deterministic; a proximity proof
is what you pay for the parties who cannot. So: *first ask who needs the block to be a polynomial.*

## 23. Toward the information-theoretic optimum — `experiments/ns1007n_toward_the_optimum.py` (`PASS T1–T2`, ~20 s)

Where v2 stood against §20's fixed-oracle optimum: light client `41 472` bytes against `512` — **all of it authentication paths**; reconciliation
`d` symbols at known positions (zero gap) and `2d` at unknown ones (`1.74×`).

**The light client: one product, two factors set too high `[T + M]`.** `\text{bytes} ≈ \text{samples} × \text{hash bits} × \text{path length}`.
- **The sample count is statistical.** Sample positions are the client's *private, online* coins; the producer cannot grind against them. So the
  sample count takes a statistical parameter (40 is conventional), not the 128 binding needs; the hash stays at 256 bits. `64 → 20` samples.
  *In v1 this split is not free:* its challenges are derived from the commitment, which **is** grindable, so they keep 128 — another cost of
  wanting the block to be a polynomial. (Fence: a producer facing `N` clients gets `N` tries at fooling *someone*; size `λ_s` for that.)
- **One multiproof, not `s` paths.** Measured over 2000 draws at depth 20: `297` sibling hashes for 20 leaves against `400` (`−26%`); `839` against `1280` for 64.
- **Rate** is the remaining dial: samples fall as `1/\log_2(1/ρ)`, storage grows as `1/ρ`.

> rate `1/4`: `41 472 → 12 960 → ≈ 9 650` bytes · rate `1/16`: `≈ 5 150` bytes.

*Not claimed:* a lower bound for authenticating `s` symbols under a hash assumption. An algebraic commitment with one constant-size aggregated
opening would put the client at `≈ s` symbols + one group element — the fixed-oracle optimum — for a trusted setup and a non-post-quantum
assumption. The linear (Ajtai) commitment does **not** aggregate for free: the remainder `C − Σ_{i∈S}A_i\,\mathrm{bits}(w_i)` is an unproved short preimage — (F1) again.

**Reconciliation at unknown positions: the shadow code `[T]`.** Commit, in the same header, a second systematic RS word over a **small** field whose
data symbols are `b`-bit **tags** of the block's symbols. A reconciling node (i) corrects its own tag word with `2d` tag-parity symbols — `2db` bits,
unique decoding; (ii) reads off *where* its guess is wrong; (iii) is now in the known-positions case — `d` data-parity symbols, erasure mode;
(iv) re-commits and compares. Toy (`κ = 64`, `q = 12 289`, `d ≤ 8`): `300/300`, no wrong block accepted. A tag collision (probability `≈ d/q`) can only *hide*
a difference, which the header check catches — fall back to `2d`.

| symbol size `L` | unique decoding (§21) | **shadow code** `d(L + 2b)` | bound `d(L + \log_2\binom κd/d)` |
|---|---|---|---|
| 64 bits | `1.74×` | **`1.50×`** | `73.4 d` |
| 512 bytes | `2.00×` | **`1.009×`** | `4105 d` |

With chunk-sized symbols — the realistic case — reconciliation is **within 1% of the information-theoretic bound, by unique decoding only**, and
every symbol used is still one the network stores anyway.

**What remains `[D]`.** Light client: the authentication of `s` symbols — a compressing object, so §17's rule applies and no certificate is
available. Reconciliation: `2b − \log_2\binom κd/d ≈ 37` bits per difference, the price of finding positions by *unique* decoding of the tag word; list
decoding of the tag word with the header as tie-break would halve it. Both residues are lower-order in `L`.

## 24. Against Ethereum's data availability sampling — `experiments/ns1007o_vs_ethereum_das.py` (`PASS E1–E3`, ~10 s)

**Ethereum (PeerDAS, EIP-7594).** Read 2026-09-19 from `ethereum/consensus-specs` `specs/fulu/das-core.md`: 64 field elements per cell, blobs extended
`2×` (rate `1/2`), **128 columns**, `SAMPLES_PER_SLOT = 8`, `CUSTODY_REQUIREMENT = 4`, reconstruction from 50% of the columns. From memory: a blob is 4096
32-byte field elements; commitments and cell proofs are 48-byte KZG elements; **a sample is a column** — one cell of every blob.
**Comparison block:** 16 blobs `=` 2 MiB; ours at rate `1/2`, `n = 2^{19}`, 64-bit symbols, 256-bit Merkle.

| | bytes per node per block | per-node soundness |
|---|---|---|
| PeerDAS, 8 columns | `268 288` | `2^{-8.5}` |
| PeerDAS, 32 columns | `1 073 152` | `2^{-40}` |
| ours v2, 9 samples | `≈ 4 400` | `2^{-9}` — blocks that are bytes |
| ours v2, 40 samples | `≈ 16 700` | `2^{-40}` |
| ours v1, 41 fold paths (**the rung**) | `55 264` | `2^{-40}` — the block is a polynomial |
| ours v1, 80 fold paths (Johnson) | `103 936` | `2^{-40}` |

- **The granularity is Ethereum's limit, not KZG.** `\binom{63}{8}/\binom{128}{8} = 2^{-8.5}` per node — by design: PeerDAS's security is *collective* (many nodes, validator
  custody). Per-node `2^{-40}` would take 32 columns, a quarter of the extended data: with 128 units a sample costs `1/128` of the block whatever
  the proof system. At equal per-node soundness fine-grained sampling is `≈ 60×` (v2), `19×` (v1, rung), `10×` (v1, Johnson) fewer bytes.
- **What KZG buys, priced.** Authentication per sample that *also pins the block to one polynomial*: KZG cell proof **384 bits** (2.3% of a cell, and
  no invalid encoding can exist); Merkle path `4 864` bits (authenticates, pins nothing — v2); fold path **`9 984` bits** (authenticates and pins — v1),
  `26×` the KZG proof. Ethereum **needs** the polynomial — rollups open blobs at a point through the point-evaluation precompile — so by §22's
  rule its transparent, post-quantum counterpart is **v1, not v2**; and there the prize *is* the sample count: **41 paths against 80, 55 kB against
  104 kB per node per block.** That is the one place in this lane where the program changes a deployed system's number.

**What the numbers do not say.**
1. **Networking — the real obstacle.** PeerDAS samples by gossip *subnets*: a column is a topic, sampling is a subscription, nothing is requested
   from anyone and nothing reveals what a node samples. Point samples need request/response to peers holding those symbols — the
   peer-sampling design Ethereum deliberately deferred. The byte counts ignore this. A fair reading: **the table prices the
   cryptography, and the cryptography is not what Ethereum is short of.** A middle design — subnets of *cosets* of `μ_n` (blocks of the fold:
   each a smooth subdomain, contiguous in the fold-ordered tree, one multiproof) — keeps the subscription model at finer granularity; not
   built or priced here.
2. **Trust and lifetime.** KZG: one-of-`N` trusted setup and a pairing assumption, not post-quantum. Ours: a collision-resistant hash (v2), plus
   the program (v1).
3. **Producer cost** is not measured. Cell proofs are heavy enough that EIP-7594 moved them to the transaction sender; a Merkle tree over an
   NTT is not.
4. **Reconciliation.** Ethereum is already near-optimal at *its* granularity: a blob arrives whole in a transaction, so fetching the blobs one
   already has from the mempool is §21's known-positions case. Symbol-level reconciliation (§21, §23) matters for block data that is not
   atomic blobs.

## 12. The lane after four items

| piece | what it is | status |
|---|---|---|
| butterfly–hash identity, `ℤ[ζ]` and `𝔽_p` | children-hash = butterfly-hash + carry/borrow (+ trit) | `[T]` §1, §7 |
| Haar–SIS tree | vector commitment; verifier = rotations, additions, range checks | `[T]` complete · `[M]` binding · `[D]` reduction; Rust §10 |
| FRI on the tree | serves the first fold only | `[T]`, `[X]` of the hope, §8 |
| two verifiers | light: openings; full-data: reconstruct and recommit | Rust §10 |
| ARX | one linear equation on a binary witness | `[T]` §11 |

**Open, in order.** (1) ~~A Ring-SIS parameter assessment~~ — done, §13 (placed above; later statement wins). Was: a parameter assessment — `(q, N)` for the path, the `q = p` variant, and the `∞`-norm-3 row-key instance —
before any claim leaves this note. (2) The proof of "binary and `Mz = 0`" against a Haar–SIS-style commitment to `z`: the one
non-linear obligation of the whole lane, shared by §10's labels, §4's carry words and §11's witness. (3) ~~Error-mode reconstruction in the
full-data role~~ — done, §10.

## 6. The original list (all four items done: §7, §8, §10, §11)

1. **(C1) at the split prime**: planes of `𝔽_p` residues, the `mod p` reduction as a third defect word beside carry and
   borrow; the cost of an opening with one-word leaves (Goldilocks, as in `rust/diamantane`).
2. **The FRI round on the Haar–SIS tree**: a query needs `f(x), f(−x)` per layer — exactly `(p ± d)`; count what a
   hybrid query saves when one tree serves the layer's pair, and what the challenge `β` does to the labels.
3. **The role split** (one root, two verifiers): full-data roles decode deterministically against `(τ_{\text{root}}, p_{\text{root}})`;
   light roles sample. (F3) forces the split; write the two verifiers against one commitment in `rust/crystalline`.
4. **The bit-native lane**: ARX over `ℤ/2^k = W_k(𝔽_2)` — `+` native, `⊕` digit 0, rotation the shift deck map, the carry
   the meet. (C1)'s defect is the same Witt carry; one constraint system for both.
