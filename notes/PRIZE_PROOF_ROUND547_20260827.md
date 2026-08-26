# PRIZE ROUND 547 — **good reduction away from 2**: the chain's discriminant support is the `(1+ζ^c)` family with 2-power norms; hence the dichotomy holds for **every split prime**, with base injectivity as the *entire* prime-dependence

**2026-08-27. Horizon route, symbolic.** Answering the question *"is requiring the prime to split
enough for the dichotomy?"* — **yes, with one precision**, and the reason is a theorem this round
derives: every discriminant the fold resolution ever consults lies in one family of cyclotomic
elements whose norms are **powers of 2**, so an odd prime can never degenerate the descent. The
prime-dependence of the whole chain collapses onto one finite injectivity statement at the base —
the TIV — and splitting (which smoothness forces anyway) is the theorem's only arithmetic
hypothesis. Symbolic verification: scratchpad `r547_res_identity.py` (exact, `ℤ[t_1..t_u]`,
`u = 2..6`).

---

## 1. The norm lemma — one family, three uses `[P]`

For `n = 2^k` and `d ≢ 0 (mod n)` with `s = v₂(d)`: `ζ^d` has order `2^{k−s}`, so

> `N_{ℚ(ζ_n)/ℚ}(1 − ζ^d) = N(1 − ζ_{2^{k−s}})^{2^s} = 2^{2^s}` — **a power of 2, always.**

Since `−1 = ζ^h`, every pairwise sum of distinct domain points is in this family:
`t_i + t_j = t_i(1 + ζ^c) = t_i(1 − ζ^{c+h})`, `c ≠ 0` ⟹

> ### `N(t_i + t_j) = ±2^{2^{v₂(c+h)}}` — **the pair divisor's values are invertible modulo every prime above every odd `p`.**

The same family already runs two banked mechanisms: the **lowbit law** (`v_𝔮(x^c − 1) = 2^{v₂(c)}`
— this norm computation read at `𝔮`) and **R523's tower twists** `u_i(1 + ω^e)`, `e ≠ n/2` (the
one-line mod-`p` faithfulness of the tower). This round adds the third and decisive use.

## 2. The resultant identity — the descent's discriminant is exactly the pair divisor `[P]`

For a pair-free carry `A(z) = ∏_{i≤u}(1 − t_iz) = A_e(z²) + zA_o(z²)`:

> ### `Res(A_e, A_o) = ±∏_{i<j}(t_i + t_j)`.

*Proof.* Setting `t_j = −t_i` makes `(1 − t_i²z²)` split off evenly, so `A_e, A_o` acquire the
common factor `(1 − t_i²y)` and the resultant vanishes: each `(t_i + t_j)` divides `Res` in
`ℤ[t_1,…,t_u]` (the hyperplane ideal is prime). Both sides are isobaric of the same weight
`\binom u2` (weight of `e_j` = `j`), so the quotient is a constant, fixed to `±1` by the all-ones
specialization. Confirmed symbolically, exact, `u = 2..6` (sign `−,−,−,−,+`). ∎

This upgrades R546 §3: the `u = 3` closed form `e_1e_2 − e_3 = (α+β)(β+γ)(γ+α)` is the general
law. Corollary, via §1: **`N(\mathrm{Res}(A_e, A_o))` is a power of 2.**

## 3. Good reduction of the descent away from 2 `[P]`

Over any commutative ring the Sylvester–Cramer identity provides `pA_e + qA_o = \mathrm{Res}`
with `\deg p < \deg A_o`, `\deg q < \deg A_e`. Applied to the two half-windows of the interior
descent (R546 §2): on the Bezout-shrunk overlap, `\mathrm{Res}·B_κ` is a combination of window
conditions, hence zero. By §1–§2 `Res` is **invertible mod every `𝔭 ∤ 2`**, so `B_κ ≡ 0 (mod 𝔭)`:

> ### The copy law and the pinch hold **verbatim over `𝔽_p` for every odd `p`** — the fold resolution has **good reduction at every odd prime**. Degeneration of the descent is possible only at 2, where it is not degeneration but the chart itself (`v(2) = h`; the different; the sign channel).

*Fence.* Mod `p` the guaranteed gap is the Bezout range (length `≈ ⌊(a−1)/2⌋ − u + 1`), slightly
shorter than char-0's full over-pinch; strata with `u` near `a`, and all row-rank corners of the
free branch (whose minors carry `σ_{−1}(e_1(U))`-type factors), belong to the **value layer**
below — this is a bookkeeping split, not a leak.

## 4. The dichotomy for every split prime — derived, and sharp `[P as assembled]`

Assemble what is now known:

1. **Splitting is forced.** Smoothness needs `μ_n ⊂ 𝔽_p^×`, i.e. `p ≡ 1 (mod n)` — total
   splitting; every `𝔭` has residue degree 1 and reduction is evaluation at an element `g` of
   order `n`.
2. **The configuration side never degenerates** (§3): clean char-0 witnesses persist and no new
   descent-level degeneracy appears mod `p`.
3. **Every mod-`p`-only vanishing cascades to the base.** A dirty witness is a window dead
   modulo `𝔭` only; the descent (good reduction) pushes it level by level, the tower is faithful
   for free (R523 — same §1 family), and B138's decomposition lands it at the collapsed base,
   conductor `2A/H = 256`, rank 128: a **ternary difference vector vanishing at the order-256
   point** — the TIV, and nothing else.
4. **Both halves are the one injectivity.** Safety's excess witnesses *and* the attack's numeral
   distinctness (★) are the same statement — injectivity of evaluation at `g` on the base census
   set — R499's "one ball count", now mod `p`.
5. **Sharpness.** C17: `p ≡ 1 (mod n)` ⟺ zero Galois rigidity — there is no prime-uniform
   argument left to run, so the dichotomy cannot be improved to an unconditional theorem by any
   structural hypothesis short of the per-prime check.

> ### **Theorem (the dichotomy, exact form).** For the smooth domain and *any* split prime — no further hypothesis: either the base evaluation is injective on the census difference set, and then MCA holds at `δ^*` with the staircase census (and the attack's `2^A` challenges are distinct); or it is not, and the failing difference is a ternary ideal vector at conductor 256 — a finite, per-prime certificate. **Splitting is enough as the only arithmetic input; it cannot (C17) and need not eliminate the TIV branch; what it buys — via good reduction — is that the TIV branch is the *entire* prime-dependence of the chain.**

## 5. What this changes

- R537–R538 **located** the residue (modular-only meetings, blocked general theorem); this round
  **derives** its uniqueness: the residue is the only prime-sensitive layer *because* every other
  layer's discriminant has 2-power norm. R534's "accidents = norm divisibility of a fixed list"
  splits: the descent's sublist consists of 2-powers (never accidents); the value sublist is the
  TIV list.
- The clean/dirty = proper/excess intersection picture (B149(vi)) sharpens: **excess intersection
  is supported on the value layer only**, and the value layer is one conductor-256 object.
- The `ρ = ½` field-size condition, the menu bookkeeping, and the BKZ decidability caveat (B140)
  are untouched.

## 6. Fences

§1–§2 are proved outright (§2's symbolic check is confirmation, not the proof). §3's mod-`p` gap
is the Bezout range — the char-0/mod-`p` gap difference and the `u ≈ a` boundary are assigned to
the value layer explicitly; §4.3's cascade cites R523/B138 as banked (this round adds the descent
layer, not a re-derivation of the collapse). The census difference set's exact description
inherits B135/B138 scope. **The prize is not proved** — the char-0 items (rank lemma, boundary
form, assembly) and the per-prime TIV check stand as before, now with clean borders.

## 7. Next

**(a)** The value-layer cascade written once, cleanly — the only remaining prime-sensitive
bookkeeping (it is R535/B138 + §3's borders); **(b)** the rank lemma (unchanged, char 0);
**(c)** the assembly/staircase on the derived skeleton; **(d)** the TIV check at the named prime —
outside this route, unchanged.
