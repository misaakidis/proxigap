# THE PRIZE — ROUND 660 (2026-08-28): **THE DIRECT ROUTE** — the kernel of the Artin–Schreier operator described (a level set of the multiplicative `ℒ₀`, governed by `Fix(σ₃)` of dimension `2log₂N − 1`); the **valuation dichotomy** that says exactly when a certificate can exist at all; `F = H + σ₃(e₁)` and the resulting **codimension ≥ 2**; and the honest finding that the ladder built from these **does not close safety(3)**

**Script:** `experiments/r660_kernel.py` (assert-driven, all sections pass). Executes the "direct
route" named in R659's status: describe the kernel and push it as far as it goes.

---

## 1. THE KERNEL `[P + verified]`

On the Gaussian stratum the `Q`-half of the kill decouples (R658 §6) into one additive operator on
`R_N`:

> `L(q) = x·σ₃(q) + γ·q`,  and  `L(q) = 0 ⟺ σ₃(q)/q = γ/x`.

So the kernel is a **level set of the logarithmic `σ₃`-derivative** `ℒ₀(q) := σ₃(q)/q`, which is
**multiplicative** (`σ₃` is a ring homomorphism). Any two kernel elements therefore differ by a
factor fixed by `σ₃`, and the controlling invariant is

> ### `Fix(σ₃) = {u : σ₃(u) = u} =` span of the **`⟨3⟩`-orbit sums** on `ℤ/N`, of dimension `= #orbits = 2log₂N − 1` `[verified N = 4…128]` — **logarithmically small**.

## 2. THE VALUATION DICHOTOMY — what the kernel buys `[P + verified]`

`v(x·σ₃q) = v(q)` while `v(γq) = v(γ) + v(q)`, so:

> ### • `v(γ) ≥ 1`: no cancellation, `v(L q) = v(q)` exactly ⟹ **`L` is injective** ⟹ `im L = R_N` ⟹ **no certificate of any kind exists at that node.**
> ### • `γ` a unit: the leading terms cancel, `v(Lq) ≥ v(q)+1`; in particular `L(w^{N−1}) = (x+γ)w^{N−1} = ε(x+γ)·w^{N−1} = 0`, so the **socle lies in the kernel**, and dually `ε(L q) = 0`: **`ε` annihilates the image** — the origin view, one level down.

This is the sharp form of R659's picture: *the origin can certify at a node precisely when the
node's multiplier is a unit*, and when it is not, nothing can.

## 3. `F` IS THE CARRY OF THE BOOLEAN-PHASE IDENTITY `[P + verified]`

With `a = e₁`, `b = e₂`, `c = σ₃(e₁)` as **integer** elements, `3e₃ = 3ab − a³ + c`. The Boolean
phase says `ab + a³ + c = 2H` — define `H` to be that **carry**. Then `3e₃ = 2(H + ab − a³)`, so

> ### `F = H + e₁(e₂+e₁²) = H + σ₃(e₁)`.

Measured on every Boolean survivor at `h = 8, 16` (44/44): **`σ₃(e₁)`, `H` and `F` all lie outside
`Ψ(V_S)`.** Since `[F] = [H] + [σ₃e₁]` in the quotient and all three classes are nonzero, they are
pairwise distinct, so:

> ### **`codim Ψ(V_S) ≥ 2`** — no single functional can ever be the certificate; any proof needs at least a two-dimensional cokernel.

Also measured: `dim ker Ψ|_{V_S} ∈ {3, 5}` — always **odd and ≥ 3** (`e₁ ∈ ker` is the proved part;
the rest is the monomials with `e₂(S∖s) = 0`).

## 4. WHAT THE LADDER REACHES — AND DOES NOT `[M]`

Assembling the certificates into the natural ladder (descend by the `P/Q` parity split, certify at
each node by the origin/depth view — legitimate because `P`, `Q` are `𝔽₂`-linear, so a certificate
downstairs lifts):

| `h` | certified | uncertified |
|---|---|---|
| 8 | 4/4 | 0 |
| 16 | 38/40 | **2** |
| 32 | 634/656 | **22** |

> ### **The direct route does not close safety(3).** It sharpens the obstruction — and it rules out two things: a one-functional certificate (§3, codim ≥ 2) and any certificate at a node whose multiplier is a non-unit (§2, `L` injective there).

## 5. STATUS, PLAINLY

**Proved this round:** the kernel description; `dim Fix(σ₃) = 2log₂N − 1`; the valuation dichotomy;
the carry identity `F = H + σ₃(e₁)`; `Ψ(e₁) = 0`.

**Measured, not proved:** `codim ≥ 2` (rests on the 44/44 membership computation); the ladder's
coverage.

**Not proved: safety(3).** The residue that survives every certificate I have is now 22 members at
`h = 32` and 2 at `h = 16`. For those, the obstruction is a genuine rank fact about `Ψ(V_S)` that
none of {origin, depth, parity projection, `(1+i)` fold, Artin–Schreier kernel} resolves. The next
thing that would move it is §3's direction pushed further — a *structural* reason why the carry `H`
and `σ₃(e₁)` land in distinct nonzero classes, which is what forces `F` out — rather than another
projection.
