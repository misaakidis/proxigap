# The sharper target in `ℤ[y]`: what the polynomial keeps that the ring throws away

*2026-09-17. Harness `experiments/ns1003fl_target.py` (`PASS T1 … T7`, 40 s, stdlib). Working the
target `ns1003fk` left: for pair-free `T ⊂ ℤ/H`, `H = 2h = 2^{k+1}`, `n = 2J`,

$$A_J^T(y) \;=\; \sum_{|S|=J} y^{σ(S)} \ \in\ ℕ[y] \quad\text{(integer exponents)}$$

**is not divisible by `y^h+1`.** Passing to `ℤ[ζ_H]` discards three things the polynomial keeps —
**degrees**, **non-negativity**, and the two **extreme coefficients**. Each buys a gate. **None is a
proof. `(K1)` and the prize are not proved.**

---

## T1 — the extremes are `1` `[P]`

The maximal subset sum `D` is attained by the **unique** `J`-subset of the `J` largest elements, the
minimal `d` by the `J` smallest. So `A_D = A_d = 1` (verified on 600 sets). This is the banked `NP1`
for the leading coefficient, with the trailing one added.

## T2 — the spread gate `[P]` (new)

If `A = (y^h+1)g` then `\deg g = D-h` and `\operatorname{ord} g = d`; a polynomial has
`\deg ≥ \operatorname{ord}`, so

$$\boxed{\;e_J(T)=0 \;\Longrightarrow\; D-d \;\ge\; h,\qquad D-d=\sum_{i=1}^{J}\bigl(t_{J+i}-t_i\bigr).\;}$$

And `e_J(T)=0` is invariant under rotation of `T` while `D-d` is **not** — so the gate may be
optimised:

$$e_J(T)=0 \;\Longrightarrow\; \min_{a\in ℤ/H}\bigl[D(T{+}a)-d(T{+}a)\bigr] \ \ge\ h .$$

Sound on all `9\,926` sets tested. It fires on `144` unrotated and `208` rotated — **rotation
strictly helps**; e.g. `h=8`, `T=[0,1,2,12]`, `J=2` has unrotated spread `13 ≥ h` but rotated `7 < h`,
so its record is proved nonzero.

**Honest weight:** weak. It needs nothing but the degree of a product, and it decides `18.6 %` of
pair-free sets at `(h,J)=(8,2)` and `0 %` at `(4,2)` and `(8,3)`.

## T3 — the class-alternation criterion `[P]`

`(y^h+1) \mid A` **iff** for every residue `c` mod `h` the alternating sum `\sum_u(-1)^uA_{c+uh}`
vanishes. Matches exact division on 400 sets. This is `N_c = N_{c+h}` with the integer degrees kept
rather than collapsed mod `H`.

## T4 — the mod-2 order gate **is** the banked corner `[P]`

In `𝔽_2[y]`, `y^h+1 = (y+1)^h`, so `e_J(T)=0 \Rightarrow (y+1)^h \mid A_J^T \bmod 2`. And

$$\operatorname{ord}_{y+1}\bigl(A_J^T \bmod 2\bigr) \;=\; i_0,$$

the banked index of the first **odd** binomial moment — because `A_J^T(1+w) = \sum_i N_iw^i` with
`N_i = \sum_S\binom{σ(S)}{i}`. Verified on 250 sets. So the gate is exactly `i_0 ≥ h`: **the corner,
recovered as a polynomial order rather than a moment census.** Not new; the identification is.

## T5 — the split-prime gate `[P]`, sound but not provably complete

For any prime `p ≡ 1 \pmod H`, `y^h+1` splits into `h` distinct linear factors over `𝔽_p`, so

$$e_J(T)=0 \;\Longrightarrow\; A_J^T(ω) \equiv 0 \pmod p \ \text{ for every } ω \text{ of order } H.$$

One nonzero value certifies `e_J(T) ≠ 0`, and `A_J^T(ω) = [x^J]\prod_t(1+xω^t)` costs `O(n^2)` field
operations — **no subsets**. At the deployed Goldilocks prime `p = 2^{64}-2^{32}+1`
(`v_2(p-1) = 32`, so every `H ≤ 2^{32}` splits) one scalar certified `9\,460` of `9\,926` sets, the
`466` undecided being exactly the genuinely vanishing records.

> **`[X]` I first wrote "complete per instance". That is wrong and is withdrawn.** `A_J^T(ω)` can
> vanish mod `p` while `e_J(T) ≠ 0` — precisely when `p` divides the relevant norm. The gate is
> **sound**; its `100 %` hit rate on pair-free sets here is a *measurement at one prime and one
> root*, not a completeness theorem. And a per-instance certificate is not a proof of `(K1)` in any
> case.

## T6 — one family falls outright `[P]`

For `T` an **interval**, `A_J^T` is the Gaussian binomial `\binom nJ_q`, whose cyclotomic
factorisation contains `Φ_H` exactly when adding `J` and `n-J` in base `H` carries. With `n < H`
there is no carry, so **`(K1)` holds for every interval** — verified at `h = 4, 8, 16` for every even
`n ≤ h`.

## T7 — what each gate actually decides

| `h` | `J` | pair-free sets | SPREAD (T2) | CORNER (T4) | SPLIT PRIME (T5) |
|---|---|---|---|---|---|
| 4 | 2 | 16 | 0 (0 %) | 16 (100 %) | 16 (100 %) |
| 8 | 2 | 1120 | 208 (18.6 %) | 1120 (100 %) | 1120 (100 %) |
| 8 | 3 | 1792 | 0 (0 %) | 1536 (85.7 %) | 1792 (100 %) |

---

## Reading

The `ℤ[y]` view is the right place to stand — it is where the hypothesis, the degrees and the
positivity all live at once — but the three things it buys are of very different weight:

- **degrees** give a genuinely new universal gate that is too weak to matter (T2);
- **the mod-2 reduction** gives back exactly what the campaign already had (T4), now in one line;
- **splitting** gives a cheap one-sided certificate that is excellent in practice and proves nothing
  universal (T5);
- and the only family that falls outright is the one where `A_J^T` is a *known* polynomial with a
  *known* factorisation (T6).

That last point is the useful diagnosis: **every success here comes from knowing the cyclotomic
factorisation of `A_J^T`, and the open case is exactly where that factorisation is unknown.** The
target is therefore not "prove a non-divisibility" in the abstract but "control the cyclotomic
factorisation of the subset-sum polynomial of an arbitrary pair-free set" — and the interval case
shows what a solution looks like when the factorisation is available.

**Fence.** T1–T6 verified at the stated ranges; T2's soundness is proved, its firing rates are
measurements; T5 is sound, its hit rate measured, its completeness **not** claimed; T6's reason is
cited (`q`-Lucas) and its consequence verified. **`(K1)`, `(KS)` and the prize are not proved.**
