# The formula the bounds are pointing at, and what its parts are

*2026-07-21. The two boundaries (`γ_sat`, `γ_c`) are not independent facts — they are the two
terms of one expression crossing threshold. Writing that expression out names each part, explains
why there are exactly two known failure modes, and states the residue as a single question:
**is there a third term?***

---

## 1. The formula

```
    log₂ Λ_max   ≈   max (  nH(μ) − γn·log₂p  ,   H(μ)/(2γ)  )
```

with `μ = m/n = γ + ρ` the density and `γ = 1−δ−ρ` the gap. In words:

```
    leaked entropy  ≈  max ( source entropy − constraint capacity ,  invisible entropy )
```

## 2. The parts

| part | expression | meaning |
|---|---|---|
| **source entropy** | `nH(μ)` | how much there is to hide: `log₂C(n,m)`, the number of `m`-subsets |
| **constraint capacity** | `γn·log₂p` | how much the syndrome can record: `w = γn` constraints × `log₂p` bits each |
| **invisible entropy** | `H(μ)/(2γ) = B·H(μ)` | what the syndrome structurally *cannot* see: `B = 1/(2γ)` blocks, each contributing `H(μ)` bits of fill-pattern that core-invisibility makes undetectable |

**Two independent ways to leak**, and `Λ_max` is whichever is larger:

- **Term 1 — capacity failure.** Not enough room: more subsets than syndromes, so collisions are
  forced by pigeonhole. Nothing arithmetic about it.
- **Term 2 — blindness failure.** Ample room, but the map is *blind in identified directions* — a
  full `μ_{d₀}`-coset has `p_j = 0` for all `j ≤ w`, so the block-fill pattern is invisible no
  matter how large `p` is.

Note their different characters: **term 1 is extensive in `n`**, term 2 is **intensive** — it
does not involve `n` at all, only `γ` and `μ`. And `H(μ)` is the common factor, compared in one
case against the *field's* capacity `log₂p`, in the other against the *block count* `1/(2γ)`.

## 3. It reproduces both boundaries exactly

`Λ_max` is polynomial iff **both** terms are, giving the two thresholds we derived separately:

```
    term 1 poly  ⟺  γ ≥ H(μ)/log₂p        =  γ_sat    (field-limited; = Crites–Stewart's
                                                        list-decoding capacity bound, verified
                                                        identical to 6 decimals)
    term 2 poly  ⟺  γ ≥ H(μ)/(2C log₂n)   =  γ_c      (domain-limited; = the KKH boundary)
```

so the window's lower edge is `max(γ_sat, γ_c)` — **Correction 17 falls straight out of the
formula**, including which term binds (`γ_sat` iff `p < n²`, so 32-bit fields are field-limited
and Goldilocks domain-limited).

## 4. Scope: exact for the boundaries, leading-order for the value

**[MEASURED]** at `n=32, m=8, w=2` (`Λ₀ = C(8,2) = 28`):

| `p` | `A` (term 1) | `Λ₀` (term 2) | `max` | measured |
|---|---|---|---|---|
| 2113 | 2.356 | 28 | 28 | **60** |
| 3329 | 0.949 | 28 | 28 | **28** ✓ |
| 6529 | 0.247 | 28 | 28 | **28** ✓ |

At `p = 2113` the excess is `60 − 28 = 32 = n` — **exactly one `μ_n`-orbit of sporadics**. So the
two fluids **add**, they do not max, and the gas is orbit-quantised.

> **The `max` form is right for asking *which term goes super-polynomial* (hence for the
> boundaries, which is what matters). The exact value is `Λ₀ + gas`, and the gas is not simply
> `A` — it has its own orbit structure.** Do not quote the formula as an identity.

## 5. The residue, in one question

The formula has two terms because we have identified two failure modes. Every measurement is
consistent with there being no others. So:

> **(R★) ⟺ the formula is complete — there is no third term.**
>
> Equivalently: the only entropy the syndrome fails to absorb is (i) what exceeds its capacity and
> (ii) what it is structurally blind to. Nothing leaks for any *other* reason.

That is the cleanest statement of the problem the campaign has produced. It also explains the
shape of everything else:

- **Why the counting-generic diagnosis is near-tautological** — a "third term" would *be* a
  structure, and the residue is defined on the block-free stratum, from which all identified
  structure has been removed.
- **Why both `γ_sat` and `γ_c` are provable and the interior is not** — each boundary is one term
  crossing threshold, which is a computation; the interior asks for the *absence* of a term, which
  is not.
- **Why every excluded tool class fails** — each sees one term. Counting methods see term 1;
  coset/torsion/Galois methods see term 2; nothing sees "there is no term 3".

## 6. Net

- `log₂Λ_max ≈ max(nH(μ) − γn log₂p, H(μ)/(2γ))`: source entropy − constraint capacity, versus
  invisible entropy.
- One term **extensive** (field-limited), one **intensive** (domain-limited); `H(μ)` common.
- Reproduces `γ_sat` and `γ_c` exactly, and hence Correction 17 including which binds.
- **Exact for boundaries, leading-order for values** — the fluids add, and the gas is
  orbit-quantised (measured: excess `= n` exactly).
- **(R★) ⟺ there is no third term.**
