# PRIZE ROUND 504 — the capacity equation measured: **exact from rung 4 up**, a boundary only at rung 3's deep pencil — the quantization threshold

**2026-08-25. Two exhaustive runs + analysis.** The queued test (B105) and its decisive follow-up.
Result: the capacity equation is **false as stated at rung 3** (deep pencil only) and **true on
the nose at rung 4** — at every alive pencil, including the deep one. The unconditional chain's
shape is now measured: *exact telescoping above a flatness threshold; a two-rung boundary layer at
the horizon; the marginal analysis lives only there.*

Experiments: `experiments/prize_round504_capacity_eq.c` (rung 3, `C(32,13) = 347{,}373{,}600`
leaves; rung 4 variant, `C(32,12) = 225{,}792{,}840`), exact in `ℤ[ζ_{32}]`.

---

## 1. Rung 3 at `n = 32` (conditions `e_j = e_{j+1} = 0`, cert `e_{j+2}`; alive `j ∈ \{2,6,10\}`)

| pencil | `|ℱ(3)|` | strata | distinct certs | copy `= \text{Bad}(2,16;\ j/2)` | match ±embed |
|---|---|---|---|---|---|
| `j = 2` | 1,120 | `u=1` only — **`u ≥ 3` empty** | **40** | 40 | **40/40, 0 new** ✓ exact |
| `j = 6` | 173,088 | `u = 1{:}\,7840`, `u = 3{:}\,63360`, `u = 5{:}\,101888` | **100** | 36 | 36 matched, **64 new** ✗ |
| `j = 10` | 1,120 | `u=1` only — **`u ≥ 3` empty** | **8** | 8 | **8/8, 0 new** ✓ exact |

The equation holds exactly at the shallow pencils (their deep strata are *empty* — the Lucas
kills), and fails at the deep pencil with a **boundary term**: 64 new values, growth `×2.8` —
while the family grew `×441`: the fibre collapse (`≈2500` on the new strata) shows order-2
flatness working hard, but not totally.

## 2. Rung 4 at `n = 32` (three conditions; alive `j ∈ \{1,5,9\}`; copy pencil `(j+1)/2`)

| pencil | `|ℱ(4)|` | distinct certs | copy `= \text{Bad}(2,16)` | match ±embed |
|---|---|---|---|---|
| `j = 1` | 56 | **40** | 40 | **40/40, 0 new** ✓ |
| `j = 5` | **42,632** | **36** | 36 | **36/36, 0 new** ✓ |
| `j = 9` | 56 | **8** | 8 | **8/8, 0 new** ✓ |

> ### **The capacity equation holds on the nose at rung 4 — every pencil, zero exceptions.** The deep pencil's family exceeds its copy by `×109`, and its image is *exactly* the copy's, value for value, up to sign and embedding.

## 3. The law, as measured — the quantization threshold

> ### `\text{Bad}(n, a) = (\text{units})·\text{Bad}(n/2, ⌈a/2⌉)` **exactly for `a ≥ 4`**; at `a = 3` exactly at the shallow pencils, with a `×2.8` boundary at the deep pencil; `a = 2` is the marginal base.

Mechanism reading (B105's flatness): the certificate at rung `a` is flat to order `a−1` along
moves. **Order-2 flatness quantizes but leaks** (rung 3's deep pencil); **order-3 flatness
quantizes totally** (rung 4, measured). The threshold is a concrete target: *prove that order-3
flatness forces the value into the copy lattice* — the quantization theorem, now with its exact
statement, its mechanism, and its data.

## 4. The intuition confirmed, and the antichain's role

The requested architecture — *unique decoding from the horizon, telescoping to the root by the
fold* — is exactly what the data draws:

- **the horizon/base = the boundary layer, rungs 2–3**: the marginal analysis (brackets, staged
  engine, the `×2.8` boundary) lives only there;
- **the telescope, `a ≥ 4`, is exact**: each fold above the threshold is a bijection of censuses
  (up to units) — the properties of one fold, applied per rung, with nothing accumulating;
- `δ^* = 1 − ρ − a^*/n` with `a^*` read off the **exact** ladder whose base is the rung-2/3
  evaluation — no per-level factors above the boundary, no (G)-band from telescoping, and the
  deployed-scale hole of R502/R503 §1 is repaired *by the measured law* (to be proved as the
  quantization theorem).

**Does the antichain give flatness?** Sharply: the *algebra* gives flatness (each condition kills
one move-derivative — B105, char-free); the **antichain converts flatness into quantization**
(killed derivatives ⟹ per-move variation is a product of proximities ⟹ depth; on an ultrametric,
deep variation cannot create shallow new values, and balls partition). What the antichain does
*not* give by itself is the threshold's exact position — that is the interplay with the copy
lattice's own spacing, i.e. the quantization theorem.

## 5. What remains — the final shape

1. **The quantization theorem**: order-`(a−1)` flatness with `a ≥ 4` forces the certificate into
   the copy's value lattice. Mechanism proved; statement exact; data exact at one size. *(This
   replaces B105's equation-as-conjecture with a threshold version.)*
2. **The boundary layer**: the rung-2 base evaluation (the bracket/staged analysis, as before) and
   the rung-3 deep-pencil boundary term (finite, `×2.8` at this size; its scaling one spot-check
   away — `n = 64` rung 3, queued).
3. (R) appendix; write-outs; scale spot-check of §2 at `n = 64`.

## Fences

§§1–2 are exhaustive and exact at `n = 32` (with `n = 16` side computations in-run). §3's law is
**measured at one size**; its `a ≥ 4` universality is the quantization theorem, not yet proved.
§4's repair of the deployed-scale hole is conditional on that theorem. **The prize is not
proved** — but its remaining mathematics is now one threshold theorem with mechanism and data, one
base evaluation, and one boundary term.
