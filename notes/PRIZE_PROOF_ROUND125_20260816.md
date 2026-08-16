# THE PRIZE — ROUND 125: R124's structure identified in closed form, and it is a one-shot bonus that does not reach the binding rung
**2026-08-16.** R124 found, by search, a word on `μ_16` with a list twenty times the corpus's
construction, and could not explain it. This round derives it, verifies the closed form at four
cells, explains *why* the factor is `1/n`, and shows the mechanism is available exactly once — at
the rung that was already free. **So `δ* ≤ 0.4921875` survives, and now for a reason.**

> **A. THE DERIVATION.** For `A ⊆ ℒ = μ_n` with `|A| = k+j` and `B = ℒ∖A`, `b = |B| = n−k−j`:
> `π_A(x)π_B(x) = x^n−1`, so `π_A'(v) = n v^{−1}/π_B(v)` for `v ∈ A`. The interpolability conditions
> `Σ_{v∈A}w_v q(v)/π_A'(v) = 0` (`deg q < j`) therefore become sums over the **whole** domain,
>
> > **`Σ_{l}(−1)^l e_l(B)·Ĝ(b−l+i) = 0`,  `i = 0,…,j−1`,  where `Ĝ` is the DFT of `g_v = v·w_v`.**
>
> **The family is a hyperplane section of the symmetric-function image of the complements**: for
> `j = 1`, `max_w|Λ|` is the maximum number of the `C(n,b)` points `(e_1(B),…,e_b(B)) ∈ 𝔽_p^b` on an
> affine hyperplane.
>
> **B. THE CLOSED FORM.** Supporting `Ĝ` on frequencies `{0, b}` makes the single `j=1` condition
> pin `e_b(B) = ∏_{u∈B}u`. Undoing the DFT (`g_v = v w_v`, `v^{−1} = v^{n−1}`):
>
> > **`w = x^{n−1} + x^{k}`,  family `{A : ∏_{u∉A}u = const}`,  size exactly `C(n, n−k−1)/n`.**
>
> | cell | `C(n,b)/n` | measured `|Λ(x^{n−1}+x^k)|` | distinct values of `∏_{u∈B}u` |
> |---|---|---|---|
> | `n=16, k=8, p=65537` | 715 | **715** | 16 |
> | `n=16, k=8, p=6529` | 715 | **715** | 16 |
> | `n=12, k=6, p=10009` | 66 | **66** | 12 |
> | `n=20, k=10, p=20021` | 8398 | **8398** | 20 |
>
> **C. WHY `1/n`, AND WHY ONLY ONCE.** `e_b(B) = ∏_{u∈B}u` is a product of elements of `μ_n`, so it
> lies in `μ_n` and takes exactly **`n`** values (measured: 16, 12, 20 above). **Every other
> `e_l(B)` ranges over `𝔽_p`.** So exactly one condition can be made `n`-cheap rather than
> `p`-cheap, and it is the top one.
>
> **D. THE ONE-SHOT LAW, MEASURED.** Best `|Λ|` over all sparse `Ĝ` supports (all pairs and triples
> of frequencies, with ratios over `μ_n` and random values), `n=16, k=8, p=65537`:
>
> | `j = r−k` | 1 | 2 | 3 |
> |---|---|---|---|
> | best `|Λ|` | **715** (support `{0,b}`) | **7** | **1** |
> | `C(n,b)/n` | 715 ✓ | — | — |

---

## 1. This resolves R124's alarm

R124 observed that the C.5 ladder is not tight (715 against 35) and warned that if the same excess
held at the prize's binding rung, the `2.85`-bit deficit would be consumed. §C and §D say it does
not:

- **At `j = 1`** — `δ = 1−ρ−1/n = 0.49609375` at the prize — the construction gives
  `C(256,127)/256 = 2^{244.66}`, hugely above the `2^{127}` an attack needs. **But R83 already had
  that rung breaking** (all `129`-subsets, `2^{251.66}`), so nothing changes.
- **At `j = 2`** — `δ = 0.4921875`, the binding rung — the `1/n` bonus is **unavailable**, because
  the product is the only cheap symmetric function and pinning it consumes the one condition it can
  pay for. The second condition costs `1/p`, and at `n=16` the best sparse word gives `7` against a
  background of `1.9×10^{−6}`.

> **So the extra structure is a one-shot factor of `n`, and it can only be spent at the rung that was
> already free. `δ* ≤ 0.4921875` survives — and for the first time with a mechanism, not merely an
> absence of counterexamples.**

## 2. What was actually gained

Three rounds ago the attack was a citation; two rounds ago it was executable; R124 showed the
citation was not optimal; this round identifies the gap and closes it. The net additions to the
corpus:

- **an exact criterion** — interpolability of `w|_A` is a linear condition on `(e_l(B))` with
  coefficients read off the DFT of `x·w` (§A), which turns "search over words" into "choose a
  hyperplane";
- **a new explicit word** `x^{n−1}+x^k` beating C.5 by a factor `C(n,b)/(n·|C.5|)` at the `j=1` rung
  — `20×` at `n=16`;
- **a reason the ladder is nearly tight after all**: `μ_n` has exactly one cheap symmetric function.

The third is the one that matters, because it is the first *structural* argument in this programme
for why coset-type attacks cannot be improved, rather than a measurement that none has been found.

## 3. Fences

§A is a derivation and is verified only through its consequences (§B's four cells, and §D's
reproduction of `715` at exactly the predicted support `{0,b}`); I have not separately checked the
identity `π_A'(v) = nv^{−1}/π_B(v)` symbolically, though it follows from differentiating
`π_Aπ_B = x^n−1`. §B's table is exact counts, and the optimal second coefficient came out `c_2 = 1`
in all four cells, which I have not explained. §C's "every other `e_l` ranges over `𝔽_p`" is a
statement I checked only for `e_b` (the values *are* exactly `n`); that the others are spread is
inferred from the measured counts, not proved. §D searches **sparse** supports (pairs and triples)
with a limited ratio set — a dense `Ĝ` could in principle do better, and R124's unrestricted hill
climb over `w` found `6` at `j=2`, *below* the sparse search's `7`, which is consistent but not a
proof of optimality. **§1's conclusion is therefore conditional on no denser `Ĝ` doing better at
`j=2`, which is measured at one cell (`n=16`) and not proved.** All of this is at `n ≤ 20`, and
R121 §C's max-to-mean table says the prize's regime is `2^{385}` away. **No bound on the prize is
proved. The prize is not proved.**
