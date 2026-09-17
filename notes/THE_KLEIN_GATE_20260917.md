# A Klein symmetry, and the first unconditional gate in the chain

*2026-09-17. Harness `experiments/ns1003ex_klein.py` (`PASS K1 … K4`). Elementary throughout:
Lam–Leung, complementation, Kummer. **No Weber, no CM, no conductor bound** — which is what
distinguishes it from everything else banked today. `(K1)` and `(DAP)` are not proved.*

---

## 1. The symmetry

Let `U = T' ⊔ \{s\}` with `|U| = 2J` and `e_J(U) = 0`. Write `M_c` for the number of `J`-subsets of
`U` with sum `≡ c (mod H)`. Two involutions act on `M`:

| | | source |
|---|---|---|
| `M_c = M_{c+h}` | vanishing ⟺ antipodal balance | **Lam–Leung** |
| `M_c = M_{σ(U)−c}` | `S ↦ U∖S` is again a `J`-subset, since `\|U\| = 2J` | **complementation** |

> So `M` is invariant under the **Klein four-group** `⟨t, r⟩`, `t(c) = c+h`, `r(c) = σ(U) − c`.

## 2. The gate `[P]`

Count orbits. If `σ(U)` is **odd**, then `2c ≡ σ(U)` and `2c ≡ σ(U)+h` are both unsolvable, so
neither `r` nor `rt` has a fixed point and **every orbit has size 4**. Hence `4 ∣ C(2J,J)`. By
Kummer, `v₂\binom{2J}{J} = s₂(J)` — adding `J+J` in base 2 carries once per 1-bit. Therefore:

> ### (K1-gate) `s₂(J) = 1` (i.e. `J` a power of two) ⟹ `σ(U)` is **even**.

Half the configurations are excluded outright, **at every conductor**, with no hypothesis beyond
fold-injectivity. Verified: 0 violations over 9 632 self-conjugate sets at `(h,J) = (8,2), (8,4),
(16,2), (16,4)`.

**The identity behind it** `[P]`: `σ(U) = σ(T') + s^*` and `s^* = m − σ(T') − h`, so

> **`σ(U) = m − h`** — verified on all 3552 self-conjugate sets.

So the gate reads equivalently: **the self-conjugacy rotation `m` is even whenever `J` is a power of
two.**

## 3. The refinement `[P]`

When `σ(U)` is even, the `r`-fixed orbit `O_1 = \{σ/2,\ σ/2+h\}` carries **even** `M`: complementation
is a **fixed-point-free involution within each of those classes**, because `S = U∖S` is impossible.
Hence

> `\binom{2J}{J} ≡ 2\,M_{O_2} \pmod 4`, `O_2 = \{(σ+h)/2,\ (σ+h)/2+h\}`

so `s₂(J)` pins the parity of `M` on the `rt`-orbit exactly: **odd** when `s₂(J) = 1`, **even** when
`s₂(J) ≥ 2`. Verified on 73 cases at `h = 16`.

## 4. The gate is non-vacuous — and it predicts where `(RSC)` broke `[T]`

`W1 = (1, 9, 18, 24, 29, 34, 36, 48, 57)`, the witness that refuted `(RSC)` this morning, has
**`m = 9`, odd**. Its `J` is `5`, and `s₂(5) = 2` — **exactly the stratum the gate permits.**

So the gate does not merely hold; it says *where the odd-`m` stratum can live*, and that is precisely
where the reflective description failed. A reflective `T'` has `m = aJ` with `a` even, hence `m`
even; the odd-`m` stratum is therefore **disjoint from the reflective locus**, which is one
structural reason `(RSC)` was false. Verified in the harness.

## 5. Why this one is different from the rest of today

Everything else banked today is either conditional on Weber (the structure theorem, hence
`(RSC-pal)`) or measured at `h ≤ 16`. **This gate is proved outright and applies at every
conductor**, from three ingredients the smooth domain supplies for free:

- **Lam–Leung** — prime-power order, the relation module is spanned by antipodal pairs;
- **complementation** — available exactly because the surviving layer is the self-dual one, `|U| = 2J`;
- **Kummer** — carries in base 2, which is where `v₂\binom{2J}{J} = s₂(J)` comes from.

All three are combinatorial and prime-free. That is the *sighted* face of `ns1003es`'s analysis, and
this is the first result in the chain to be obtained entirely within it.

## Fence

§§1–3 are proofs, for every `h`, `J`, `T'`, `s` — no conductor bound and no appeal to Weber, CM or
the class group. §4's `W1` computation is `[T]`. The gate is a **necessary** condition on vanishing;
it excludes a stratum and does not close `(DAP)` or `(K1)` on what remains. When `s₂(J) ≥ 2` the gate
is silent, and `J = (|T'|+1)/2` is a power of two only for a thin set of sizes, so its reach is
genuinely partial.

**The prize is not proved.**
