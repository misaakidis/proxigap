# PRIZE ROUND 427 — the carry law

**One line.** The fold is a **half-adder**: multiplicities split as `m_r = 2m′_r + δ_r`, the odd part
`δ` is the carry word, and the level vector transforms by **upsample-then-convolve** — from which the
pair-free hypothesis, the pencil recursion, and a square 32×32 Toeplitz system over `𝔽₂` all follow.

Continues R426. Analytic/symbolic only — no experiments were run for this round.

> **Precision note.** The rung-`a` condition is *literally* `e_j ≡ 0 (mod 2)` in `ℤ[ζ_{2^a}]` (426-J),
> since `v(2) = 2^{a−1}` is exactly the demanded valuation. So everything below is an **identity at
> the precision of the condition**, not a leading-order approximation.

---

## 427-A — the fold is a half-adder

Group `T` by address class mod `2^a`, multiplicities `m_r`. Split:

    m_r  =  2·m′_r  +  δ_r ,        δ_r ∈ {0,1}

`δ` is the sum bit, `m′` the carry into the next stage. In the generating function, mod 2 squares
become Frobenius:

    ∏_r (1 − θw_r)^{m_r}  ≡  ∏_r (1 − θ²w_r²)^{m′_r} · ∏_{r ∈ supp δ} (1 − θw_r)     (mod 2)

and `w_r² = 1 − 2η^r + η^{2r} ≡ 1 + η^{2r} ≡ w_{2r} (mod 2)`, so the squared factor **is** the folded
configuration. With `T̄` = the fold with halved multiplicities and `d_s := e_s({w_r : r ∈ supp δ})`:

> **Convolution law.**
>
>     h_ν(T)  ≡  Σ_{2μ + s = ν}  h_μ(T̄) · d_s        (mod 2)
>
> i.e.  `h(T) = upsample₂( h(T̄) ) ⊛ d`.

**The odd multiplicities are the carry bits.** The level vector of a configuration is the level
vector of its fold, upsampled by two and filtered by the carry word.

## 427-B — the carry formula for a pencil

From 426-P, `e_j ≡ Σ_{d ∈ L(j)} h_{j−d}` with `L(j) = { d ≤ j : bits(d) ∩ bits(m−j) = ∅ }`. For `j`
odd, `m − j` is odd (m even), so bit 0 of the mask is set and **every `d ∈ L(j)` is even** — hence
only **odd `s`** survive the convolution. With `ρ := (m − j − 1)/2` and

    ẽ^{(ρ)}_J  :=  Σ_{ D ≤ J ,  bits(D) ∩ bits(ρ) = ∅ }  h_{J−D}(T̄)

> **Carry formula.**
>
>     e_j(T)  ≡  Σ_{s odd}  d_s · ẽ^{(ρ)}_{(j−s)/2}(T̄)        (mod 2)

### Verification 1 — crystal pencil `j = 63`, `m = 126`

`ρ = 31 = 0b11111`, so `D` would need bits ≥ 5 while `J ≤ 31`; only `D = 0` survives:
`ẽ^{(31)}_J = h_J(T̄)` — a **single tap**. The formula gives

    e₆₃ ≡ Σ_{s odd} d_s · h_{(63−s)/2}(T̄)

and the direct route (426-Q: `e₆₃ ≡ h₆₃(T)`) with the convolution law gives
`h₆₃(T) ≡ Σ_{2μ+s=63} h_μ(T̄) d_s` — the same sum. ✓

### Verification 2 — pencil `j = 61`

`ρ = 32`, `bits(ρ) = {5}`, and `J ≤ 30 < 32`, so **every** `D ≤ J` is allowed:
`ẽ^{(32)}_J = Σ_{μ ≤ J} h_μ(T̄)` — a **prefix sum**. Direct route: `L(61) = {even d ≤ 60}` gives
`e₆₁ ≡ Σ_{ν odd ≤ 61} h_ν(T)`; substituting the convolution law and reindexing yields exactly the
prefix sums. ✓

## 427-C — paired configurations are free (why pair-freeness is the hypothesis)

If `δ = 0` then `d_s = 0` for all `s ≥ 1`, and no odd `s` survives. Hence

> `e_j(T) ≡ 0` for **every odd `j`, at every rung**, whenever `T` is cell-paired.

Cell-paired configurations satisfy the entire odd family automatically — they are the **trivial**
de-cohering solutions. R402's "pair-free support" is exactly the condition that excludes them. Pair
freeness is therefore not a convenience of that proof; it is the removal of the kernel of this map.

## 427-D — the pure recursion

With `δ = 0` and `j = 2J` even, the same substitution collapses (`m − 2J = 2(m/2 − J)`, and shifting
both arguments preserves the disjointness test):

> **Pencil recursion.**
>
>     e_{2J}(T)  ≡  e_J(T̄)      (mod 2),      with  m ↦ m/2

The pencil index **halves** as the domain folds. The FRI tower and the pencil address are the same
shift register — which is the structural reason 426-R's "first rung that sees pencil `j`" formula is
`⌊log₂ j⌋ + 2`.

## 427-E — the system is square

Every odd pencil `j ≤ 63` pairs against `h_μ(T̄)` for `μ = (j−s)/2 ≤ 31`: a **32-dimensional** space.
And `#{ j odd, j ≤ 63 } = 32`.

> The full odd family is a **32 × 32 system over `𝔽₂`**, with `V(T)` selecting which rows are
> asserted. The rows are `A · T(d)`: a fixed mask-transform `A` (delta at `j = 63`, prefix at
> `j = 61`, intermediate patterns between) times a **Toeplitz matrix in the carry word `d`**.

Toeplitz over `𝔽₂` is polynomial multiplication, so if `A` is invertible then `M(d)h = 0` becomes

    d(x) · h(x)  ≡  0     in an  𝔽₂[x]  quotient

— **divisibility again**, reaching 426-I's `Φ_n | mask` from the opposite direction, and landing on
the structured-matrix form that *is* Ring-SIS/SWIFFT. The campaign's TIV identification falls out of
the carry law rather than being imported. (Invertibility of `A` is not checked here.)

---

## Part 2 — the rest of the circuit

Continues the decoder/one-hot dictionary of R426.

* **Two-channel filter bank.** `h(T) = upsample₂(h(T̄)) ⊛ d` is the *synthesis* half of a polyphase
  bank; the fold is the analysis half. The FRI tower is a multirate cascade, `d` the per-stage
  filter, the configuration the signal. **Perfect reconstruction ⟺ nothing lost in folding ⟺ the
  cell-closed injection question** the campaign has circled — a condition on the polyphase matrix,
  with standard criteria available.

* **Multiplexer, pencil index as select.** `j` selects which FIR tap pattern reads `h(T̄)`:
  `j = 63` a delta, `j = 61` an integrator, the rest interpolating. The pencils are **one signal read
  through 32 filters**, not 32 unrelated conditions, and `m − j` is the select word. The right
  question becomes: do the 32 filters *span*? That is 426-T's broken independence, in a form with
  tools.

* **MAC.** Each condition is one multiply–accumulate `⟨d, h⟩ = 0`. The Keystone asserts a MAC over a
  structured operand never hits zero — the standard shape of a collision-resistance claim, and the
  reason SWIFFT is the right neighbour rather than a loose analogy.

* **CAM.** `m − j` is a ternary match pattern; the crystal pencil is the **fully specified tag** —
  one match, no cancellation across lines. Its condition cannot be met by multiplicity, only by the
  single word, and 427-B is what opens that word.

* **Priority encoder + shift register.** `v_λ(w_c) = c & −c` is a priority encoder on the address;
  the fold is `c << 1`; a cell dies when its low bits shift out. This reconciles 426-L (the resource
  really is `n/2 − 1` bits of shift-register state) with 426-T (one pencil taps one wire).

* **Carry-lookahead — the actionable one.** Ripple carry is slow because each stage waits for the
  last. A lookahead form would express `δ^{(t)}` for **all** `t` directly from `T`'s address
  multiplicities, giving every rung's carry word simultaneously instead of one fold at a time. That
  is what would let the 32 conditions be imposed **jointly** rather than sequentially — precisely the
  gap 426-T named.

---

## What is proved here

* **427-A** convolution law — proved (Frobenius mod 2, exact at the condition's precision).
* **427-B** carry formula — proved; verified symbolically at `j = 63` and `j = 61` against the
  independent 426-P route.
* **427-C** paired ⟹ all odd pencils vacuous — proved; identifies R402's hypothesis as a kernel.
* **427-D** pencil recursion `e_{2J}(T) ≡ e_J(T̄)` — proved (for `δ = 0`).
* **427-E** dimensions `32 = 32` and the `A·T(d)` form — proved as stated; invertibility of `A` **not**
  checked, and the `𝔽₂[x]` divisibility conclusion is conditional on it.

## What is not

* Everything here is **mod 2**, exact for a *single* rung's condition but it does not by itself chain
  rungs. Chaining is the carry-lookahead question, not attempted.
* The filter-bank "perfect reconstruction ⟺ cell-closed injection" identification is an analogy with
  a precise-looking statement, not yet a proof in either direction.
