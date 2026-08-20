# The de-cohering certifier as a digital circuit

Companion to R426–R429. Draws the per-configuration test as classical logic, because the **size of
the circuit is itself the mathematical claim**: certifying one configuration is shallow and small;
quantifying over all of them is the Keystone.

Not a zkVM design — see §5 for the cost-model differences.

---

## 1. Datapath

```
        1_T[0..255]  (error support indicator)
             │
   ┌─────────┴──────────────────────────────────────────────┐
   │ S0  PAIR EXTRACTOR                          depth 1    │
   │     pair_c = T[c] ∧ T[c+128]     (128 AND)             │
   │     U_c    = T[c] ⊕ T[c+128]     (128 XOR)             │
   │     sgn_c  = T[c] ∧ ¬T[c+128]    (128 AND)             │
   │     ── this IS Theorem A's ternary vector u(S) ──      │
   └──────┬──────────────────────────┬──────────────────────┘
          │ U[0..127]                │ U
   ┌──────┴───────────┐       ┌──────┴─────────────────────┐
   │ FAST PATH        │       │ S1  WALLACE POPCOUNT       │
   │ OR-tree, depth 7 │       │     k = ‖u‖², depth 10     │
   │ U = 0 ⟹ CRYSTAL │       │     parity k ≢ s ⟹ VOID   │
   └──────────────────┘       └──────┬─────────────────────┘
   ┌─────────────────────────────────┴──────────────────────┐
   │ S2  VALUATION ROUTER                 depth 0, 0 gates  │
   │     bucket i ← { c : v₂(c) = i },  v(φ_c) = c & −c      │
   │     widths 128│64│32│16│8│4│2│1                        │
   └─────────────────────────────────┬──────────────────────┘
   ┌─────────────────────────────────┴──────────────────────┐
   │ S3  Λ-LADDER   saturating prefix, cost 2^i = SHIFT     │
   │     Λ_T(ν) for ν ∈ {63,31,15,7,3,1,0}       depth ~40  │
   └─────────────────────────────────┬──────────────────────┘
   ┌─────────────────────────────────┴──────────────────────┐
   │ S4  NEWTON COMPARATOR                       depth 12   │
   │     f(r) = (r ≪ 7) + Λ_T(2^{6−r}−1),  r = 0..6         │
   │     7-way min-tree with TIE flag  →  r*, strict        │
   └─────────────────────────────────┬──────────────────────┘
   ┌─────────────────────────────────┴──────────────────────┐
   │ S5  LEADING-COEFFICIENT TEST                depth 4    │
   │     Lucas:  C(M₁,ν) odd  ⟺  (ν ∧ ¬M₁) = 0             │
   │     8 submask tests, one per bucket, ANDed             │
   └─────────────────────────────────┬──────────────────────┘
                                     ▼
              CRYSTAL / CERTIFIED-NOT-DECOHERING / UNDECIDED
```

## 2. Why each stage is what it is

* **S0 is the whole reduction.** `T[c] ⊕ T[c+128]` is simultaneously 427-A's carry word, 429-G's
  unpaired set `U`, and `THE_REDUCTION` Theorem A's ternary vector — three names, one XOR row. And
  `U = 0` is the crystal (429-E), so **`2^124.15` of the family is decided in 8 gate delays.**
* **S2 costs nothing.** `v(φ_c) = lowbit(c)` and `c` is the wire index, fixed at layout. The
  valuation profile is a static fan-out pattern. That is the hardware form of "the fold is the
  address shift".
* **S4's multiply is a shift.** `r·v_λ(2) = r·128 = r ≪ 7`; the layer offsets are one bit-position
  each, so the Newton polygon needs no multiplier.
* **S5 is a submask compare.** The deepest arithmetic fact in the certifier — whether layer `r*`'s
  leading coefficient survives — is `(ν ∧ ¬M₁) == 0` by Lucas. Seven 2-input gates.

## 3. Cost

| stage | gates | depth |
|---|---|---|
| S0 pair extractor | 384 | 1 |
| fast path | 127 | 7 |
| S1 Wallace | ~300 FA | 10 |
| S2 router | 0 | 0 |
| S3 Λ-ladder (unrolled ×7) | ~2000 | 40 |
| S4 Newton | ~200 | 12 |
| S5 Lucas | ~100 | 4 |
| **total** | **≈ 3,000** | **≈ 70** (common case **8**) |

Fully pipelinable at one configuration per clock.

## 4. Optional blocks

* **Walsh butterfly** (428-B) — 7 stages of `𝔽₂` butterflies over the 256-bit indicator, 2048 XOR,
  depth 8, yielding every rung's carry word `δ^{(0),a}` at once. Same network as the fold, XOR in
  place of add. Materialises the whole histogram trie in one pass.
* **Toeplitz / carryless-multiply array** (427-E) — the `A·T(d)` system is `𝔽₂[x]` multiplication.
  Build this to *decide* de-cohering rather than certify non-de-cohering; it evaluates `⟨d, h⟩`.

## 5. This is not a zkVM

Recorded because the question comes up. Classical logic and ZK proof systems optimise different
things:

| | classical gates (above) | R1CS / PLONKish | AIR + lookups | binary towers (Binius) |
|---|---|---|---|---|
| cheap | XOR, AND ≈ 1 gate | field add (free in a linear combination) | anything table-shaped | XOR **is** field add — free |
| expensive | — | **bit decomposition**: booleanity per bit, then range checks | wide/unstructured tables | field multiplication |
| minimise | gates **and depth** | constraint count | trace cells × columns | tower level |
| depth | critical path | irrelevant (batch) | irrelevant | irrelevant |

So S1's Wallace tree is cheap in silicon and awkward in a prime-field SNARK; in Jolt/Lasso it would
be a lookup. Binius' binary tower is the one cost model that matches this design's instincts.

**What genuinely is shared with zkVMs:** the domain (`μ_n`, `n = 2^k`, FRI — the same object, which
is why Baby Bear and Goldilocks are chosen for 2-adicity and why Mersenne-31's lack of it forced
Circle STARKs); the fold (`x ↦ x²`, the same butterfly); and the constants — `ε_mca`/`ε_ca`/`ε_pg`
set FRI query counts, so this campaign's `δ*` is directly those provers' proof size.

If the certifier were to be proved rather than merely reasoned about: S0 → one degree-2 constraint
pair (free in a binary field); S1 → a lookup or running-sum column; S2 → free (indexing); S3 → small
table + prefix column; S5 → an 8-bit AND lookup.

## 6. What the design says mathematically

There are **no multipliers and no adders on the structural path** — valuation is wiring, layer
offsets are shifts, the certificate is a submask test, and the only real arithmetic is popcount. The
problem is **positional, not arithmetic**, which is what R426's decoder dictionary claimed and what
building it forces.

And the asymmetry is the Keystone in one line: **certifying one configuration is ~3,000 gates;
quantifying over all of them is open.** The circuit is the NP verifier for TIV, drawn.
