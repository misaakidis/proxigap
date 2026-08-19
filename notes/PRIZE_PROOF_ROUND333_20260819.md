# THE PRIZE — ROUND 333 (analytic): T2 at theorem grade — **`ε_mca(𝒞, 127/256) ≥ 2^{-12.38}` unconditionally**, for every admissible field: R125's product-fibre word has **empty list at threshold 130** (333-A: the second window is the identity `1 = 0`), so its `C(256,127)/256 = 2^{243.66}` interpolants at agreement 129 are pairwise distinct codewords; the [KKH26] Appendix A pair `(w/(x-z),\,1/(x-z))` names a bad `γ = -g(z)` at each of them (degree count + deep-hole, 333-B); [ABF26] Claim B.1 extracts `≥ L/(1+127L/(p-n))` distinct values, which is `≥ 2^{243.52}` at the worst admissible `p` and `≥ 2^{-12.38}` as a fraction of `|𝔽|` — **`≫ 2^{-128}`**, so **`δ^*_{mca} ≤ 126/256` on the grid**. No seam, no relation lattice, no cleanliness. This is the write-up 331-C owed.

**2026-08-19.** Analytic; no computation run. Instruction: write T2 at theorem grade, reading
`INSIGHTS.md` and the retracted R332 fragment for the intended chain. Notation as in R331.
Instance: `𝒞 = RS[𝔽_p, μ_{256}, 128]`, `n = 256`, `k = 128`, `ℒ = μ_n ⊂ 𝔽_p^\times`,
`p ≡ 1 \pmod{256}`, `p ∈ [2^{254}, 2^{256})`. Allowance `ε^* = 2^{-128}`. Words are functions
`ℒ → 𝔽`; a codeword is the evaluation of a polynomial of degree `< k`.

---

## 0. The statement

> ### **Theorem T2.** For every admissible `p`,
> `\;ε_mca(𝒞,\,127/256) \;\ge\; \dfrac{L}{p\,\bigl(1 + 127L/(p-n)\bigr)} \;\ge\; 2^{-12.38} \;\gg\; 2^{-128},`
> where `L = \binom{256}{127}/256 = 2^{243.6616\ldots}`. Hence on the grid, `δ^*_{mca}(𝒞) ≤ 126/256`.

The MCA quantity is [ABF26] Def 4.3: for a fixed pair `(f_1,f_2)`, a field element `γ` is *bad*
if some `S ⊂ ℒ` with `|S| ≥ 129` has `f_1+γ f_2` agreeing with a codeword on `S`, while
`(f_1,f_2)` do not jointly agree with a pair of codewords on that same `S`. Then
`ε_mca = \max_{f_1,f_2}\Pr_γ[γ\text{ bad}]`. One pair suffices for a lower bound.

The three inputs are R125's list, the KKH quotient, and Claim B.1. Each is written out.

---

## 1. 333-A: R125's interpolants are distinct codewords

Let `w` be the evaluation on `ℒ` of `X^{n-1} + X^k`. Write `w_j` for the coefficient of `X^j`
(so `w_{n-1} = w_k = 1` and all other `w_j = 0`). R125 / 321-B: the size-`129` agreement sets of
`w` at threshold 129 are the complements `A = T^c` of those `T ⊂ ℒ` with `|T| = 127` and
`\prod_{x∈T} x = 1`, a family of size exactly `\binom{n}{127}/n = L`. Each such `A` has
`|A| = k+1`, so interpolates a unique polynomial `g_A` of degree `< k`.

> **Lemma 333-A.** `|Λ(w,\,126/256)| = 0`. Consequently the map `A \mapsto g_A` is injective, and
> `|Λ(w,\,127/256)| = L`.

*Proof.* By 321-A, a codeword agrees with `w` on a set `S` of size `s = 130` iff, writing
`T = S^c` (`|T| = 126`), the two cyclic windows vanish:

```
∑_{d=0}^{|T|} (-1)^d e_d(T)\, w_{(m - |T| + d) \bmod n}  =  0
    for m = n-1 and m = n-2.
```

The `m = n-2` window reads coefficients `w_k, w_{k+1}, \ldots, w_{n-2}` (no wrap: the first index
is `(n-2)-126 = k`). The only nonzero coefficient of `w` in that range is `w_k = 1`, at `d = 0`.
The window is therefore the identity `1 = 0`. No such `T` exists. ∎

A collision `g_A = g_{A'}` for `A ≠ A'` would give a codeword agreeing with `w` on
`A ∪ A'` of size `≥ 130`, contradicting 333-A. This upgrades R125's set-count to a codeword-count
at prize parameters (the `n = 16` table of 321, `|Λ| = 715` at `s = 9` and `0` at `s = 10`, is
the same identity). INSIGHT 5's one-shot law is the reason: the cheap condition is the product
`e_{|T|}(T)`, spent at rung 1; the second window sees only `w_k`.

---

## 2. 333-B: the quotient pair, agreement, and the deep hole

Fix `z ∈ 𝔽 \ ℒ`. Define functions on `ℒ` by

```
f_1(x)  =  w(x)/(x - z),     f_2(x)  =  1/(x - z).
```

(Well-defined: `z ∉ ℒ`.) Let `g` run over `Λ(w, 127/256)`, and write `S_g` for a size-`129`
agreement set of `g` with `w`. Set `γ_g := -g(z)`.

> **Lemma 333-B (agreement).** On `S_g`, `f_1 + γ_g f_2` equals the codeword
> `h_g := \bigl(g(X) - g(z)\bigr)/(X - z)`, which has degree `≤ 126 < k`.

*Proof.* `g` has degree `≤ 127`, so `h_g` is a polynomial of degree `≤ 126`. On `S_g` one has
`w = g` as functions, hence
`(f_1 + γ_g f_2)(x) = \bigl(w(x) - g(z)\bigr)/(x-z) = \bigl(g(x) - g(z)\bigr)/(x-z) = h_g(x)`. ∎

> **Lemma 333-C (deep hole / mutuality).** `f_2` agrees with no codeword on any set of size
> `≥ 129`. In particular, for every `g`, the pair `(f_1,f_2)` does not jointly agree with a pair
> of codewords on `S_g`, so every `γ_g` is bad in Def 4.3.

*Proof.* Suppose `c ∈ 𝒞` agrees with `f_2` on some `S ⊂ ℒ`, `|S| ≥ 129`. Then the polynomial
`c(X)(X-z) - 1`, of degree `≤ 128`, vanishes on `S`. A degree-`≤ 128` polynomial with `129`
roots is identically zero, so `c(X)(X-z) ≡ 1`. Evaluating at `X = z` gives `0 = 1`. ∎

(This is [KKH26] Appendix A's deep-hole step, and the pair-far half of [ABF26] Lemma C.1, run on
R125's list rather than on a combinatorial family of sets.)

Thus `{γ_g : g ∈ Λ(w, 127/256)}` is a set of bad challenges for the pair `(f_1,f_2)`. Its
cardinality is the number of **distinct** values `g(z)`.

---

## 3. 333-D: distinct values (Claim B.1)

Let `Ω := 𝔽 \ ℒ`, `|Ω| = p - n`. For `z ∈ Ω` write `W_z(v) := \#\{g ∈ Λ(w,127/256) : g(z) = v\}`
and `N(z) := \#\{v : W_z(v) > 0\}` (the number of distinct values). Then `∑_v W_z(v) = L` and
`N(z) ≥ L^2 / ∑_v W_z(v)^2` by Cauchy–Schwarz.

> **Lemma 333-D.** There exists `z ∈ Ω` with `N(z) ≥ L / \bigl(1 + 127L/(p-n)\bigr)`.

*Proof.* Average over `Ω`:

```
𝔼_z ∑_v W_z(v)^2
  = 𝔼_z  #\{(g,g') : g(z) = g'(z)\}
  = L  +  ∑_{g ≠ g'}  Pr_{z∈Ω}\bigl(g(z) = g'(z)\bigr).
```

Distinct codewords differ by a nonzero polynomial of degree `≤ 127`, hence agree in at most
`127` points of `𝔽`, a fortiori of `Ω`. So each off-diagonal probability is `≤ 127/(p-n)`, and

```
𝔼 ∑ W^2  ≤  L + L(L-1)·127/(p-n)  ≤  L\bigl(1 + 127L/(p-n)\bigr).
```

Some `z` attains at most the average, and Cauchy–Schwarz gives the claim. ∎

This is [ABF26] Claim B.1 with `ε = 127/(p-n)` and `φ(g) = g(z)`, written without a citation
dependency. Choose such a `z` and the pair of §2.

---

## 4. Arithmetic, uniformly in `p`

`L = \binom{256}{127}/256`, so `\log_2 L = 243.6616\ldots`. For `p ∈ [2^{254}, 2^{256})`,
`p-n ≥ 2^{254} - 256 > 2^{253.999}`, and `127L/(p-n) ≤ 127L/2^{254} = 2^{-3.3497\ldots} < 0.099`.
The worst distinctness (smallest `p`) and the worst fraction (largest `p`) are therefore

| `p` | `127L/(p-n)` | `N(z) ≥` | `N(z)/p ≥` |
|---|---|---|---|
| `2^{254}` | `2^{-3.35}` | `2^{243.53}` | `2^{-10.47}` |
| `2^{255}` | `2^{-4.35}` | `2^{243.59}` | `2^{-11.41}` |
| `2^{256}-` | `2^{-5.35}` | `2^{243.63}` | `2^{-12.38}` |

The bound in Theorem T2 is `N(z)/p` at the large-`p` end. In all three columns `N(z)/p ≥ 2^{-12.38} ≫ 2^{-128}`.
Def 4.3 samples `γ` from `𝔽`, so the denominator is `p`, not `|Ω|`.

---

## 5. What this does not do

- It does not attack `δ = 126/256`. The same pair at threshold 130 would need agreement `130` of
  `h_g` with `f_1+γ f_2`, i.e. a size-`130` agreement of `g` with `w`, which 333-A forbids. The
  one-shot law is why T2 and T1 stop at the same rung (INSIGHT 5).
- The competing line `(X^{129}, X^{128})` still attacks rung 1, but its distinct-`γ` count is a
  height-`≤ 2` question in `𝔭` and rides the seam. The quotient route does not.
- Fact 4.5 (`ε_ca ≤ ε_mca`) is not used: Def 4.3 is verified directly (333-B + 333-C).

---

## Fences

333-A is a coefficient-support identity, displayed; it uses 321-A (derived, verified at `n = 16`
against direct interpolation). The family size `L = \binom{256}{127}/n` is R125's closed form
(product of roots of unity takes `n` values; the fibre of a single value is `L`). 333-B is a
degree count; 333-C is a degree count plus evaluation at `z`. 333-D is Cauchy–Schwarz plus
"two distinct degree-`<128` polynomials agree in `≤ 127` points." The table is Stirling-free:
`\log_2\binom{256}{127}` is the exact sum `∑_{i=0}^{126}(\log_2(256-i)-\log_2(i+1))`. No
property of `p` is used beyond `|Ω| = p-n` and the admissible range. The construction is
[KKH26] Appendix A; the paper [ABF26, p. 36] states it cannot instantiate that lower bound at
concrete parameters — this round does, because R125 supplies the list.

**T2 is proved.** T3, T4, T5 remain open. **The prize is not proved.**
