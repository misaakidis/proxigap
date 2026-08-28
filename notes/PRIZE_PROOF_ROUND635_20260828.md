# PRIZE ROUND 635 — **THE ULTRAMETRIC COORDINATES**: change basis from positions `x^s` to depths `w^k`; by Lucas the two are the **binary-containment transform**, so `v(g) = \min\{k : \#\{s ∈ \mathrm{supp}\,g : s ⊇ k\}\ \text{odd}\}` — from which the socle identity, the ball's depth, the pair's depth and **`v(f) = 2^t`** (R634 §5, measured) all become one-liners; and since the `σ₃`-coboundary depths `k + \mathrm{lowbit}(k)` are **always even**, the only ones below 6 are `\{2,4\}`, so **depth 5 is never a pivot** and the entire kill layer is decided by **three digits of `E/2` — depths 0, 4 and 5**

**2026-08-28. Symbolic round, continuing R634.** The reframing there ended with the record's second
digit avoiding a rank-≤2 subspace of `𝔽₂[w]/w^6`, with the rank explained but the rest measured.
Working in the `w`-basis rather than the `x`-basis closes most of that gap: four valuations become
one-line computations, one previously-measured statement becomes a theorem, and the kill's escape is
localised to three digits. Verification: `experiments/r635_wcoords.py` at `h = 16, 32, 64`.

---

## 1. The coordinate change is the binary-containment transform `[P]`

`x^s = (1+w)^s = Σ_k C(s,k)w^k` and by **Lucas** `C(s,k) ≡ 1 (2)` iff `k ⊆ s` in binary. So for a
support `A` with indicator `g = Σ_{s∈A}x^s`,

> ### `g = Σ_k N_k(A)·w^k` with `N_k(A) = \#\{s ∈ A : s ⊇ k\} \bmod 2` — the `w`-coordinates are the **binary-containment (zeta-transform) counts**, and
> ### `(V)`  `v(g) = \min\{k : N_k(A)\ \text{is odd}\}`.

*(Verified: 900 random supports across three conductors, zero violations.)*

**The position coordinate `s` and the depth coordinate `k` are Möbius-dual on the Boolean lattice
`2^{[κ]}`.** That is the whole content of "2-adic ultrametric coordinates" here, and everything
below is a two-line consequence.

## 2. Four valuations, each one line `[P]`

- **The socle.** `N_k(ℤ/h) = \#\{s : s ⊇ k\} = 2^{κ−|k|}`, odd only for `|k| = κ`, i.e. `k = h−1`.
  Hence **`Z = w^{h−1}`** — R628's socle identity, now a statement about the Boolean lattice: *the
  full circle is the top of the containment order*.
- **A ball.** `B = β + 2^aℤ` fixes the low `a` bits. `s ⊇ k` needs `k_{\text{low}} ⊆ β` and leaves
  `κ−a−|k_{\text{high}}|` bits free, so `N_k(B)` is odd iff `k_{\text{high}}` is all ones. Minimal
  such `k`: **`v(𝟙_B) = h − 2^a`**.
- **A pair.** `N_k(\{p,p'\})` is odd iff exactly one of `p,p'` contains `k`. For `k` supported below
  bit `t := v₂(p'−p)` the two agree (that is what `v₂` *means*), and `k = 2^t` separates them:
  **`v(x^p + x^{p'}) = 2^t`**.
- **The co-ball.** `f = Z + 𝟙_B + x^p + x^{p'}` with depths `h−1`, `h−2^a`, `2^t`. Since `t ≤ κ−1`
  gives `2^t ≤ h/2` and `a ≤ κ−2` gives `h−2^a ≥ 3h/4`, the minimum is **strict**, so by the
  ultrametric equality

> ### **`v(f) = 2^t`** — R634 §5's measured statement, **proved**. *The defect's 2-adic gap is literally the configuration's depth.*

*(Zero violations, 1040 members, three conductors.)*

## 3. Coboundary depths are even `[P]`

`σ₃(w) = wτ`, `τ = 1+x+x² = 1+w+w²`, so `σ₃(w^k)+w^k = w^k(τ^k+1)` and, by R627 §2's digit law
`v(τ^k−1) = 2^{v₂(k)}`,

> ### `v\big((σ₃+1)w^k\big) = k + \mathrm{lowbit}(k)`, **which is always even**: `k` odd ⟹ `lowbit = 1`; `k` even ⟹ `lowbit` even.

So the set of achievable `σ₃`-coboundary depths is a set of even numbers, and

> ### **below depth 6 the only coboundary depths are `\{2, 4\}`.**

*(Checked to `h = 128`: zero odd values.)*

## 4. Consequence: the kill is three digits `[P for §3; measured for the rest]`

`Φ(P) = σ₃P + e₂P + fP²`, and `Φ = (σ₃+1) + (e₂+1)· + f·(\ )²`. Its image in `𝔽₂[w]/w^6`, in
echelon form by leading depth, has **pivot set `\{2\}` or `\{2,4\}`** — never anything else, at any
conductor. In particular:

> ### **depth 5 is never a pivot** — because pivots sit at coboundary depths, and those are even.

Reducing `E/2 \bmod w^6` by that image leaves a residue whose leading depth is, across all 1040
habitat members at `h = 16, 32, 64`, always one of

| escape depth | 0 | 4 | 5 |
|---|---|---|---|
| `h = 16` | 24 | — | 8 |
| `h = 32` | 112 | 16 | 48 |
| `h = 64` | 480 | 96 | 256 |

> ### **THE KILL, FINAL FORM: three digits of `E/2` — depths 0, 4 and 5 — decide the whole layer.** Depth 0 because the pivots start at 2; depth 5 because it is odd and coboundary depths are even; depth 4 when it is not a pivot.

This supersedes R633's "one vector in `𝔽₂^6` avoiding one of five planes": the five planes all have
pivots in `\{2,4\}`, so only the three complementary digits ever carry information.

## 5. Where the parity comes from, and what it costs

The parity is not incidental. `k + \mathrm{lowbit}(k)` is even because `\mathrm{lowbit}(k)` shares
`k`'s parity — a statement about the **binary carry structure**, i.e. about the ball tree, not about
the record. So:

> ### The kill exists because the `σ₃`-coboundary can only reach **even** depths, while the record's second digit is free to sit at an **odd** one. Safety at digit 1 is a **parity mismatch between the Galois direction and the record.**

That is the ultrametric statement the arc has been circling since R627, and it is why `5` — the first
odd depth the coboundary cannot reach below 6 — is the universal escape hatch.

## 6. Status and fences

- `[P]`: §1 `(V)`; §2's four valuations, including **`v(f) = 2^t`** (upgraded from R634's
  `[measured]`); §3's evenness and the `\{2,4\}` list.
- `[measured, 1040 members, `h = 16,32,64`, zero exceptions]`: the pivot set of `Φ(V_S) \bmod w^6`
  being `\{2\}` or `\{2,4\}`; the escape depths `\{0,4,5\}`.
- **The remaining gap is now sharp and small**: prove that the pivots of `Φ(V_S)` below 6 are exactly
  the coboundary depths, i.e. that the `(e₂+1)P + fP²` part of `Φ` contributes no new pivot below
  depth 6. `v(e₂+1)` is even (R634 §6) and `v(f) = 2^t ≥ 4` (§2), which is the right shape — but it
  is not yet an argument.
- Unchanged and untouched: layer 3 (which supports have an even record — R627's realization
  theorem), and the per-prime side.

**The prize is not proved.**
