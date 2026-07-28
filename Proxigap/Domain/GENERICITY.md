# GENERICITY — geometry vs "behaves like a random code", adjudicated

Written 2026-07-28. Method: two scanning passes (Lean/domain modules; the
[ABF26] survey text and the repo's own literature notes) followed by one
reasoning pass, run as specialized subagents; every headline number below was
re-verified independently by the orchestrating session before being recorded
(`J(δ_cap)`, the `L²n/|F|` arithmetic, `C(127,64)`, the grid point `520192`,
and the `LineKernel` bound shape read from source). Corpus tags at the end of
each section are the ledger entries this note is home to.

The question this note answers, as posed: *is there a geometric approach, or
is it enough to prove the domain behaves like a random code?* The answer
splits by challenge, and then the two framings fuse.

---

## 1. "Behaves like a random code" — enough for the list challenge, exactly

Random-like list-decodability at the budget (`L ≤ ε*|F| = 2^128` permits
`ε ≈ 2^-128` in capacity theorem part (i)) would place the list threshold at
`δ_cap − Θ(2^-128)`, and the grid step is `2^-20 ≫ 2^-128`, so **on the grid it
places `δ*_C` at index `j = 520192`, i.e. `δ*_C = 520192/2^20 = 0.49609375`.**

The decisive check is that the repo's *constructive* ceiling lands on **the
same grid point**:

* `Tower.isDeltaStarGrid_lt_coset_of_eq` (machine-checked): `j < n − k − (c−1)`
  with `c = n/256 = 4096`, i.e. `j ≤ 1048576 − 524288 − 4095 − 1 + 1 = 520192`.
* first moment / q-ary capacity: `j ≤ ⌊n·δ_cap⌋ = ⌊1048576 × 0.4960939⌋ = 520192`.

Identical. The repo previously recorded the coincidence as "`1/256 = 1/log₂|F|`,
same phenomenon, different denominator"; the sharper statement is that the two
ceilings **meet at one grid point with zero slack**. So proving RS on `μ_n` is
random-like at the budget would close the grand list challenge *exactly*, at
`δ*_C = 520192/2^20` — the genericity statement is not merely sufficient, it is
the entire remaining content of the list challenge. (Interleaving is free,
`LIST.INTERLEAVE.FREE`, so the `C^{≡m}` form is covered.)

The genericity statement that is *not already refuted* must be equivariant:
genericity fails within `Θ(1/log n)` of capacity via block-structured families
(KKH), so the honest target is a dichotomy — every near-violating configuration
is either inside the random-code bound or is `G`-structured (agreement sets a
union of `μ_d`-cosets up to `O(1)` defect points), and the structured branch
cannot occur below grid `520192`. See §3 for why the defect slack is mandatory.

→ `LIST.RANDOMLIKE.CLOSES.EXACT`

## 2. — and worth nothing for the MCA challenge, through every known bridge

The only list⇒MCA reduction in the literature ([ABF26] Thm 5.1, from [GCXK25]:
`|Λ(C,δ)| ≤ L ⟹ ε_mca(C, 1−√(1−δ)+η) ≤ O_δ(L²n/(η|F|))`) is **dead twice
over** at prize parameters:

* **Radius.** `J(δ) := 1−√(1−δ)` satisfies `J(1−ρ) = 1−√ρ` *identically in
  `ρ`* — the √-loss maps capacity to Johnson at every rate, structurally. At
  the actual q-ary capacity it lands strictly below Johnson:
  `J(0.4960939) = 0.2901366` vs Johnson `0.2928932`, a deficit of `0.0027566 ≈
  2890 grid steps` — strictly inside the region where MCA is already known
  unconditionally. Even a perfect list theorem at capacity buys zero new MCA
  radius through this bridge.
* **Error.** At the challenge's own budget `L = 2^128`:
  `L²n/|F| = 2^{256+20−256} = 2^20 > 1` — weaker than the trivial bound.
  Meeting `ε* = 2^-128` requires `L ≤ √η·2^54`, the *square root* of what the
  list challenge delivers (`√(ε*|F|/n)` vs `ε*|F|`), short by 74–84 bits.

Shape analysis of any conceivable bridge at `L = 2^128`, `n = 2^20`,
`|F| = 2^256`: `L²n/|F| = 2^20` (148 bits short); `L²/|F| = 1` (128 short);
`L·n/|F| = 2^-108` (20 short); `L/|F| = 2^-128` (exact). **The only admissible
transfer is `ε_mca(C,δ) ≤ |Λ(C,δ)|/|F|` — no radius loss, no `L²`, no factor
of `n`** — precisely the shape in which [ABF26] Lemma 6.8 already *adds* the
two terms. In particular the survey's hedge ("remove the √-loss when
`|F| ≫ n`", the [BGKS20] counterexample being full-domain) is insufficient
alone: the `L²` still costs 128 bits. Note the MCA challenge is nonetheless
wide open, not near-refuted: the strongest known attack gives
`ε_mca ≥ ⌊δn⌋/|F| ≈ 2^-237`, 109 bits of headroom below `2^-128`.

**The budget-compatible MCA route is already in the repo and is 20 bits from
free.** `LineDecoding.lean` formalizes the [GG25] line-decodability mechanism
end-to-end with exactly one unproved hypothesis, `LineKernel`;
`mcaErrorLE_of_lineKernel_sharp` gives
`ε_mca ≤ (N̄·⌊n/(t+1)⌋ + n·L̄)/|F|` at every `δ`. The numeric target is
therefore `N̄·⌊n/(t+1)⌋ + n·L̄ ≤ 2^128`, i.e. roughly `L̄ ≤ 2^108` and
`N̄ ≲ 2^128 (t+1)/n` — 20 bits inside the list budget, against [GCXK25]'s 148
bits (plus 2890 grid steps) short. [GG25] Thm 5.15 proves this route's
hypothesis for *random* evaluation domains; for `μ_n` it is open. G-MCA should
be retargeted at `LineKernel` and the [GCXK25] route retired in writing.

→ `GCXK25.BRIDGE.DEAD.TWICE`, `MCA.LINEKERNEL.ONLY.ROUTE`

## 3. The geometric approach — what actually survives

Pure metric geometry is capped at Johnson (`JOHNSON.THREE.CONSTRAINTS`, five
confirmations); that adjudication stands and is not re-litigated. Three pieces
survive, none of them "geometry instead of arithmetic":

1. **The equivariant / fixed-locus picture — construction side only, and with
   a correction.** `GEOMETRY.NOT.PROVER.SIDE` closed the bound side; witnesses
   are where the symmetry earns its keep. The correction: **the adversary's
   optima are not the fixed loci — they sit at defect 1 from them, and the
   gain is first-order in the defect.** The pure fixed-locus (KKH fibre)
   family gains exactly zero grid steps at prize rates: 2-power divisibility
   forces `m | k`, hence `r = k/m` and gain `mr − k = 0` — divisibility, not
   budget, is binding. All of the proved `c−1` grid steps of
   `isDeltaStarGrid_lt_coset_of_eq` come from a single deleted point
   (`cosetTail c = (block c 0).erase 1`). Defect `≥ 2` is unexplored; if the
   gain stays first-order in the defect the ceiling moves immediately.
2. **The PSD/Terwilliger frame with arithmetic coefficients.** `Embedding.
   gram_psd` exposes every test vector `u` and only `u ≡ 1` has ever been
   used. The one instantiation that routes the arithmetic of `μ_n` through the
   coefficients — the escape clause `JOHNSON.THREE.CONSTRAINTS` leaves open —
   is **character test vectors `u_x = x^j`**: the Gram/moment coefficients
   become *power sums of the agreement sets*, which is exactly what
   `Vanishing.lean` (`p_r(g^j μ_d) = 0`) supplies. This fuses HANDOFF
   directions 3 and 4. Falsifiable cheaply: at `n = 16, k = 8`, check whether
   the character-PSD region cuts anything above Johnson that `u ≡ 1` does not.
3. **Line-decodability is the one place "geometric" is the same operation on
   both sides.** Lines in `F^n` (`{f₁ + γf₂}`) versus lines in `C`
   (`{u₁ + γu₂}`) — same mechanism, not the same symbol. And the persistent
   class of `LineKernel` lives on `Z(f₂)`, a fixed-locus-type object, so piece
   (1) feeds the hypothesis of piece (3).

**Verdict on the posed question: the two framings fuse, asymmetrically.**
"Behaves like a random code" is the *statement* of the answer — it closes the
list challenge exactly (§1) and buys nothing for MCA (§2). Equivariant
geometry is the *toolkit* — construction-side structure (defect families) and
the line-kernel mechanism. Neither is a route on its own.

→ `GEOMETRY.DEFECT.FIRST.ORDER`

## 4. The descent along the divisor lattice (new; elementary; Lean target)

For `d | n` let `ψ_d : μ_n ↠ μ_{n/d}`, `x ↦ x^d` — exactly `d`-to-1
(`Tower.card_fibre_powImage`). Then `φ ↦ φ ∘ ψ_d` maps `RS[F, μ_{n/d}, k']`
into `RS[F, μ_n, k]` for `k' = ⌈k/d⌉` (degree `d(k'−1) < k`), injectively,
**preserving relative agreement exactly** (every fibre has size `d`; grid
points map to grid points with no rounding loss). Hence

```text
   listSize(RS[μ_{n/d}, k'], δ, φ)  ≤  listSize(RS[μ_n, k], δ, φ∘ψ_d) ,
```

and at prize parameters (`d | k` for every `d | n` except `d = n`, so the rate
is preserved on the nose) the grand-challenge threshold `δ*(v)` for
`RS[F, μ_{2^v}, 2^{v−1}]` is **non-increasing in `v` within one field `F`**.
Only lower bounds (families) lift up the lattice; upper bounds descend, which
is the useless direction — the functor is attack-side. It is *not*
`Rescale.pullback`, which is a relabelling along a bijection and yields an
equality; this map is `d`-to-1 and yields an inequality. Name it `powDescend`.

What it reorganizes:

* **KKH is the descent of a trivial family.** `kkhWord = x^{mr} = (X^r)∘X^m`
  and `kkhCodeword = (X^r − σ_S)∘X^m`: the whole [KKH26] construction is the
  elementary family `{X^r − σ_S}` at received word `X^r` on `μ_{n/m}`, pushed
  up the lattice. Its rung rate is `ρ` and rung radius `1 − ρ = δ_min` exactly
  — which is *why* it is vacuous at prize rates (§3, item 1).
* **Packing gives the base case.** No rung below `n' = 256` can carry a
  budget-violating list at `δ = 0.49` (`C(n',k')/C((1−δ)n',k') > 2^128` first
  at `n' ≈ 138`; smallest 2-power `256`; at `δ = 0.30` it is `512`). This is
  *the same* `u ≥ 256` as `Tower.isDeltaStarGrid_lt_coset_of_eq` — the coset
  ceiling is a rung-256 object, and the descent is its conceptual home.
* **The whole upper end is one integer.** With
  `u_min := min{u = 2^a : C(u−1, ρu) > ε*|F|}`:

  ```text
        δ*_C  <  (1 − ρ) − 1/u_min + 1/n .
  ```

* **Sensitivity — the 4.8-bit sliver.** `u_min = 256` only because
  `C(127,64) ≈ 2^123.17` falls 4.83 bits short of `ε*|F| = 2^128`. For
  `|F| < 2^251.17` — well inside the prize's stated `|F| < 2^256` — `u_min`
  drops to `128` and the *already-machine-checked* theorem gives
  `δ*_C < 1/2 − 1/128 + 1/n = 0.4921884 < δ_cap = 0.4960939`: **the window
  closes from above, by ≈4095 grid steps, for every such field.** The prize's
  field regime sits in a 4.8-bit-wide sliver of `|F|` in which it does not.
  The corresponding open target at `|F| ≈ 2^256`: a family `28.4×` larger than
  `C(127,64)` at `(c,t,u) = (8192, 64, 128)` — the natural candidate is a
  two-level descent (product `C(u−1,t)·C(u'−1,t')`, `u' ≈ 8`), which *is*
  HANDOFF direction 1's untried multi-parameter `c = c₀ + Σλᵢ Pᵢ`, now with an
  explicit numeric target.

Lean deliverable (`Proxigap/Domain/Descent.lean`, prerequisites all present):
`powDescend`, membership at `k' = ⌈k/d⌉`, exact relative-distance transport,
`listSize` monotonicity, `δ*(v)` non-increasing; then re-derive
`choose_le_listSize_kkh_smooth` as a corollary.

→ `DESCENT.DIVISOR.MONOTONE`

## 5. Ranked next actions

1. **Formalize the descent** (`Descent.lean`, ~200 lines, low risk): the
   functor, the base case, `δ*_C < (1−ρ) − 1/u_min + 1/n`, KKH-as-corollary.
2. **The `u_min = 128` push**: search for the `28.4×` family at
   `(8192, 64, 128)` via two-level descent; record the `|F| < 2^251.17`
   corollary now (it is free). Success is the first narrowing below capacity;
   failure is cheap and informative (annealed count says the answer is
   structural or nothing).
3. **Retarget G-MCA at `LineKernel`, retire [GCXK25] in writing** (§2's
   arithmetic; the numeric kernel target `N̄·⌊n/(t+1)⌋ + n·L̄ ≤ 2^128`).
4. **Terwilliger × Vanishing at character test vectors** (§3.2): one-afternoon
   measurement at `n = 16, k = 8` decides whether the route lives.
5. **The defect refinement** (§3.1): measure max ceiling gain vs
   `defect(S) = min_{d|n, d>1} |S △ (union of μ_d-cosets)|`; only
   `defect ∈ {0,1}` has ever been examined.

Deprioritized, with reasons: HANDOFF direction 2's small-field measurement
(`q = 101`) does not transfer — the descent makes plain that lifting requires
*the same field*; and HANDOFF direction 1 as literally stated is exhausted for
the existing mechanism — the coset ceiling and capacity are the same grid
point, and `c` is forced to `4096` by 2-power divisibility. Item 2 above is
its successor.
