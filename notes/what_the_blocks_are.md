# What the blocks are, and what the block-free stratum is

*2026-07-21. Concrete description of the objects in `seed_size_at_the_maximum.md`. Everything
below is verified computationally (`n=32, p=193, d₀=4, B=8`). The picture closes a loop: the
block-free stratum turns out to be, by definition, the part of the domain with no algebraic
structure — which is precisely why it is the residue.*

---

## 1. The blocks are the binomial factors of `X^n − 1`

With `d₀` = least power of two exceeding `w`, and `B = n/d₀`:

```
    X^n − 1  =  ∏_{j=0}^{B−1} ( X^{d₀} − c_j ) ,        c_j  ranging over the B-th roots of 1.
```

**[VERIFIED, exact polynomial identity]** at `n=32, d₀=4, B=8`.

Each block is the **root set of one binomial**. So the domain `μ_n` does not merely *admit* a
partition into blocks — the partition is the factorisation of `X^n − 1` into binomials of degree
`d₀`, and there are exactly `B` of them.

**In exponent coordinates** (`μ_n ≅ ℤ/n` via `g^i ↦ i`), block `j` is the **residue class
`j mod B`** — an arithmetic progression of step `B` and length `d₀`. **[VERIFIED]** e.g. at
`n=32, B=8`, block `0 = {0, 8, 16, 24}`, and `{a^{d₀} : a ∈ block_0} = {1}` — a single value,
confirming the block is a binomial root set.

## 2. What this looks like at challenge parameters

`B = 1/(2γ)` and `d₀ = 2γn`, so at constant gap:

| `γ` | `d₀` | `B` = number of blocks | block size |
|---|---|---|---|
| `1/8` | `n/4` | **4** | `n/4` |
| `1/16` | `n/8` | **8** | `n/8` |
| `1/32` | `n/16` | **16** | `n/16` |

> **The domain splits into `O(1)` blocks, each a constant fraction of `μ_n`.** At `γ = 1/8` there
> are literally **four** blocks — the four residue classes mod 4 in the exponent — each holding a
> quarter of the domain.

This is the same `B` as the "effective system size" of `ENTROPY_ROUND2_CORRECTIONS.md`: the
condensate is a `B`-site system because there are `B` blocks to fill or not fill.

## 3. Block-free, algebraically

**[VERIFIED, 48/48]** the equivalence

```
    M contains a full block   ⟺   σ_M = ∏_{a∈M}(X − a)  is divisible by some  X^{d₀} − c .
```

So:

> **Block-free means the locator polynomial `σ_M` has no binomial factor.**

And the seed decomposition is exactly the factorisation of `σ_M` into its binomial part and its
block-free part: if `M` fills blocks `j_1,…,j_t` and has seed `S`, then

```
    σ_M  =  ∏_{k=1}^{t} ( X^{d₀} − c_{j_k} )  ·  σ_S .
```

The seed formula `G(z) = Σ_S C(B − t(S), (m−|S|)/d₀)` reads off directly: *choose the block-free
part `σ_S`, then choose which of the remaining `B − t` blocks to fill.* Core-invisibility is the
statement that the binomial factors contribute nothing to the syndrome — each binomial's root set
has `p_j = 0` for all `j ≤ w`.

So the stratification by seed size **is** the stratification by how much binomial structure `σ_M`
carries:

| stratum | `σ_M` | name |
|---|---|---|
| `s = 0` | a pure product of binomials | **condensate** |
| `0 < s < m` | (binomials) × (block-free part) | intermediate — now discharged |
| `s = m` | **no binomial factor at all** | **the residue** |

## 4. What is actually in the domain — and why this is the hard part

At challenge parameters `M` has `m = μn` elements spread over `B = O(1)` blocks of size `2γn`.
Filling a block requires capturing *all* `2γn` of its elements, which for a typical `M` happens
with probability exponentially small in `n`. Hence, measured, **block-free configurations are
`99.7%` of the total** — essentially everything.

That is the deflating half of the answer: the block-free stratum is not some thin exceptional
set. It is the bulk.

But it is also the *clarifying* half, and it closes the session's loop:

> **Full blocks are exactly the algebraically distinguished configurations** — a full block is a
> coset, a binomial factor, a subgroup translate, a torsion object, the Donoho–Stark extremiser,
> the thing Lam–Leung classifies, the thing core-invisibility exempts. Every piece of structure we
> have found in this problem lives on full blocks.
>
> **Block-free means: none of that.** `σ_M` has no binomial factor, `M` has no coset symmetry, no
> torsion component, nothing for an algebraic argument to grab.

So the residue is not "the hard case for our current methods" in some accidental sense. It is,
by construction, **the part of the domain from which all algebraic structure has been removed** —
and the counting-generic diagnosis (`SESSION_CLOSURES.md` §4) is then not a surprising empirical
finding but close to a tautology: we isolated the structureless stratum and then observed it has
no structure.

## 5. Consequence for how to read the campaign

This reframes every closed route. Methods that exploit coset structure, torsion, subgroup
symmetry, Galois action, or binomial factorisation **cannot** touch the residue, because the
residue is defined by the absence of exactly those features. That is why the exclusions were
structural rather than technical, and why they arrived from six independent fields.

It also sharpens what a proof must do: not "find the structure in the gas" — there is provably
none of the kind we know how to use — but **bound a structureless count directly**, which is the
polynomial method's job description and the reason it is the only survivor
(`PROOF_STRATEGY.md` §3).
