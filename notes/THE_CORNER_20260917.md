# The general elementary form: `(K1)` lives on a thin mod-2 corner, in a chain ring

*2026-09-17. Harness `experiments/ns1003ey_corner.py` (`PASS C1 … C4`). The most general and most
elementary form of the open problem found so far. **`(K1)` is not proved** — this says where it can
fail, which is: nowhere except a set of measured density below `0.01 %`.*

---

## 1. The reduction — two lines, covering every case

`U` fold-injective means the fold map `U → V = U \bmod h` is a **bijection**. So `j`-subsets of `U`
biject with `j`-subsets of `V`, and `σ(S) \bmod h` depends only on the fold. Hence, with `M_c` the
count of `j`-subsets of `U` of sum `≡ c \pmod H`:

> **`M_c + M_{c+h} = P_c :=` #`\{ j`-subsets `W ⊆ V : σ(W) ≡ c \pmod h \}`.**

Lam–Leung says `e_j(U) = 0` ⟺ `M_c = M_{c+h}` for all `c`. Therefore

> ### `e_j(U) = 0` ⟹ `P_c` is **even** for every `c` ⟺ `A_j^V := [y^j]∏_{v∈V}(1 + y x^v) ≡ 0` in `𝔽_2[x]/(x^h−1)`.

**Off that locus the problem is free**: `A_j^V ≢ 0 \pmod 2` already forces `e_j(U) ≠ 0`, for **every
section**. Verified directly against exact arithmetic over `ℤ[ζ_{2h}]` — 28 176 cases, 0 vanishing.

Why this is the general form: it covers **every layer `j`** and **every fold-injective `U`**, not
just the self-dual layer; it is a statement **mod 2** with no cyclotomic field and no valuation; its
hypothesis is **section-free**; and it lives at conductor **`h`**, not `2h`.

## 2. The domain property that handles it: a chain ring

`h` is a 2-power, so with `w = x − 1`,

> **`𝔽_2[x]/(x^h−1) = 𝔽_2[w]/(w^h)`** — a **chain ring**: divisibility is a **total order**, one
> filtration, no lattice of ideals.

So `A_j^V ≡ 0` is not a subvariety condition. It is the **single extreme value of one integer**, the
`w`-order `\mathrm{ord}(V,j) ∈ \{0,…,h\}`. The whole obstruction is one number hitting its maximum.

That is exactly what the smooth domain buys and a non-2-power conductor does not: at composite
non-prime-power order, `𝔽_2[x]/(x^n−1)` splits into a product of local rings and the condition
becomes a conjunction over components, with a lattice of ideals rather than a chain.

## 3. How thin the corner is `[T]`

| `h` | scan | `(V,j)` pairs | corner | density | `j` values | `\|V\|` values |
|---|---|---|---|---|---|---|
| 8 | `\|V\| ≤ 8` (exhaustive) | 769 | **4** | 0.520 % | `\{3\}` | `\{6\}` |
| 16 | `\|V\| ≤ 9` | 314 462 | **200** | **0.064 %** | `\{3, 4\}` | `\{6, 8\}` |

Every corner `\|V\|` observed is **even**. So the surviving problem is: *on a set of density `< 0.1 %`,
confined to low layers, show no section vanishes.*

## 4. `[X]` A guess refuted before banking — the third truncation artifact today

On a scan truncated at `\|V\| ≤ 7` the corner looked like **exactly the half-periodic folds**
(`V + h/2 = V`), all at `j = 3`: **4 of 4** at `h = 8`, **8 of 8** at `h = 16`, with the clean shape
`V = W ⊕ \{0, h/2\}` — `(0,1,2,4,5,6) = \{0,1,2\}⊕\{0,4\}`, `(0,2,4,8,10,12) = \{0,2,4\}⊕\{0,8\}`.

Extending to `\|V\| ≤ 9` at `h = 16` grows the corner to **200, of which only 8 are periodic.** The
pattern was an artifact of the truncation. `C4` asserts the refutation so it cannot be re-guessed.

> **Third time today.** A coverage figure on a sample of maximum valuation zero
> (`LADDER_RUNGS_ANSWERED` §5); two "counterexamples" that were search-code bugs (`RSC_REFUTED` §3);
> and now a structure that held on a truncated range. **On this object, extend the range before
> believing the shape.**

## 5. Where it leaves the chain

| statement | status |
|---|---|
| off-corner nonvanishing | **`[P]`** — two lines, every `j`, every `U`, every section |
| the chain-ring reading of the corner | **`[P]`** — `h` a 2-power |
| corner density, profile | **`[T]`** at the stated ranges |
| **corner nonvanishing** | **`[C]` — the whole residue** |

This subsumes the self-dual-layer work rather than competing with it: the Klein gate
(`THE_KLEIN_GATE`), the unique dangerous point and the fixed-point proof
(`THE_UNIQUE_DANGEROUS_POINT`) all act *inside* the corner, on the layer that survives there.

## Fence

§1 is a proof and `C1` verifies its contrapositive exhaustively at `h = 8`. §2 is standard (`x^h−1 =
(x−1)^h` in characteristic 2). §3 is `[T]` **at the stated `\|V\|` ranges only** — §4 is precisely the
warning that those ranges matter, and the corner's behaviour for `\|V\| > 9` at `h = 16`, and at
`h ≥ 32` at all, is **unmeasured**. Density figures are over the scanned range, not asymptotic.

**The prize is not proved.**
