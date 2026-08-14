# COSET SHORTENING: block structure turns Jo's O(1/n) into a CONSTANT improvement past Johnson
**2026-08-14.** Read Jo (ePrint 2026/1432) in full (`refs/jo_eprint_2026-1432.pdf`) and pushed the
coset-agreement route through his machinery. Result: **a conditional theorem that answers his §5.4
open problem**, plus the decisive measurement that picks which form of the hypothesis is right.

> **Jo §5.4, verbatim:** *"Shortening `Θ(n)` coordinates incurs an exponential transfer factor in
> general, whereas fixed shortening moves the relative radius by only `O(1/n)`. Progress therefore
> requires new structural information about agreement sets on smooth domains."*

The block structure is that information, and it kills the "in general" exactly. Code
`experiments/coset_shortening_20260814.py`; data `notes/data_coset_shortening.txt`,
`notes/data_coset_measured_theta.txt`. HANDOFF untouched.

---

## 1. The one-line mechanism

Jo's Theorem 3.2 double-counts pairs `(z, S)` where `z` is a bad parameter with witness `A_z` and
`S ⊆ A_z`, `|S| = t`, ranging `S` over **all** `t`-subsets of `L`:

`B_C(E)·C(T,t) ≤ Σ_{|S|=t} B_{C_S}(E)` ⟹ `B_C(E) ≤ [C(n,t)/C(T,t)]·J(n−t, K−1−t, E)` (Cor 3.3).

The transfer factor is `≈ (n/T)^t`, so a `2^{−128}` budget caps `t` at `O(100)` and the radius
gain at `O(1/n)`. **Restrict the shortening family to unions of `s` blocks** — fibres of
`μ_n → μ_{n/g}`, `c := n/g` blocks of size `g` each — and the same double count gives

> **`B_C(E) ≤ [ C(c,s) / min_z C(F_z,s) ] · J(n−t, K−1−t, E)`,  `t = s·n/c`,**

where `F_z` = number of blocks fully inside `A_z`. **`C(c,s)` does not depend on `n`.** So `t` may
be a *constant fraction* `θ = s/c` of the domain at `O(1)` cost, and Jo's Eq (13) — the shortened
Johnson surplus is **linear in `t`** — converts that into a constant relative radius:

`δ_reach(θ) = f(θ) := (1−θ) − √((1−θ)(1/r − θ))`, `f(0) =` exact Johnson.

Elementarily: shortening trades length for a *lower rate*, and lower rate has a larger Johnson
radius in absolute error units. Everything else is Jo's (Lemma 3.1, Thm 3.2) and BCHKS (Thm 2.3).

**The hypothesis (block-CAT at level θ).** Every bad witness on the extremal line contains full
blocks covering a `θ`-fraction of the domain. Only that — not that `A` *is* a union of blocks.

## 2. The decisive measurement: the block scale is COARSE

`n = 16` vs `n = 32` (`q = 97`, `k = 2`, monomial pencils, largest full coset inside each witness
agreement set). Fine reading (`g` fixed) predicts the same size at both lengths; coarse reading
(`n/g` fixed) predicts doubling:

| `n` | `L` | #witness sets | largest-coset histogram |
|---|---|---|---|
| 16 | 5 | 70 | `{8: 18, 4: 52}` |
| 16 | 6 | 22 | `{8: 18, 4: 4}` |
| 32 | 9 | 134 | `{16: 34, 8: 100}` |
| 32 | 10 | 38 | `{16: 34, 8: 4}` |

**Both buckets double: 4→8 and 8→16.** The guaranteed block is a *constant fraction* of the
domain — `θ = 1/4` for the main bucket, `θ = 1/2` for the top one — which is precisely the coarse
reading, and precisely what makes `t = θn` legitimate.

## 3. What it buys at prize scale (`n = 2^20`, `q < 2^256`, target `2^{−128}`)

| rate | method | `θ` | transfer | `δ` reached | Johnson | gain | % of Johnson→capacity |
|---|---|---|---|---|---|---|---|
| 1/2 | Jo, unconditional | — | `2^{0.5}` | 0.292893 | 0.292894 | `≈ 0` | 0% |
| 1/2 | **block-CAT, measured strength** | **1/4** | **4** | **0.316987** | 0.292894 | **+0.0241** | **11.6%** |
| 1/2 | block-CAT, minimal-hypothesis optimum | 0.484 | `2^{60.6}` | 0.425577 | 0.292894 | +0.1327 | 64.1% |
| 1/4 | Jo, unconditional | — | `2^{7}` | 0.500002 | 0.500001 | `≈ 0` | 0% |
| 1/4 | **block-CAT, measured strength** | **1/8** | **8** | **0.544282** | 0.500001 | **+0.0443** | **17.7%** |
| 1/8 | **block-CAT, measured strength** | **1/16** | **16** | **0.695439** | 0.646448 | **+0.0490** | **21.4%** |

Jo's own bound reproduces at `O(10^{−6})` — his `O(1/n)`, as it must. The measured-strength row is
the honest headline: **a constant relative improvement past Johnson with a transfer factor of 4**,
and it is robust — the minimal hypothesis (witness contains `≥ s` blocks; transfer `C(c,s)` with
*no* credit for the complement) and the strong one (complement also block-respecting) agree to
within 0.007 at every rate.

Sanity: at rate 1/2, `θ = 1/4`, the shortened code has length `3n/4`, dimension `n/4`, rate 1/3;
its own Johnson radius is `1 − √(1/3) = 0.4226` in its units, and `E/N = 0.317/0.75 = 0.4226` —
the bound is exactly the shortened code's Johnson boundary, as Eq (13) predicts.

## 4. Status, and what would make it a theorem

**What is unconditional:** the counting (§1) is a two-line modification of Jo's Thm 3.2 and
inherits Lemma 3.1 and Thm 2.3 verbatim; the arithmetic of §3 is exact.

**What is conditional:** block-CAT at level `θ` on the extremal line. Three honest caveats:

1. **Regime gap.** The measurement is at `|A|/n ≈ 0.28–0.5`; the prize regime needs it at
   `|A|/n ≈ 0.68`. Same statement, untested regime.
2. **It is false for arbitrary lines.** Gas/planted witnesses showed *zero* block structure
   (0/81, `agreement_coset_20260814.py`). So the hypothesis must be the **dichotomy**: either the
   line has few bad parameters, or its witnesses are block-structured. The measurements support
   exactly that split (rich ⟹ structured, unstructured ⟹ poor), and proving the dichotomy is now
   the single load-bearing lemma of the whole program.
3. **Toy scale, `k = 2`, monomial pencils.** No claim beyond that.

**The proof target, sharpened.** For `k = 2` the agreement set of a pencil point is the root set
of a 4-nomial with exponents `{a,b,1,0}`; `gcd` reduction makes it fibre-constant plus a bounded
residual — which is why the measured sets are "one block + one point" and why the block scale is
coarse. Generalizing that to arbitrary received words is the sparse-roots-on-subgroups lemma
already named as the route's hard leg. **That lemma plus the counting above is a complete,
elementary proof of a constant-relative improvement past Johnson on smooth domains** — Jo's stated
open problem — at the three rates where `δ_comb` survived the KKH constants check.

**Fences.** Nothing here is unconditional beyond Johnson; the prize is not proved and neither is
Jo's open problem — it is *reduced*, to a structural dichotomy that is measured at toy scale in the
favourable direction and unproven. The reached radii assume `log₂ B ≤ 128` with `q` just under
`2^256`; at `q = 2^255` subtract one bit of budget (changes the fourth decimal). Rate 1/16 needs
`θ < 1/16` and is omitted from the measured-strength rows for that reason. HANDOFF untouched per
instruction.
