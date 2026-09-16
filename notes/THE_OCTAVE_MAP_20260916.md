# The smooth framing: piercing as unitary evolution, and the octave map

*Harness: `experiments/ns1003eq_unitary.py` — `PASS U1 U2 U3 U4 U5 U6 U7 U8 U9 U10`, 4 s, stdlib only.
Imports one row from `experiments/o026cz_ground_truth16.py` (re-run 2026-09-16, `p = 17`, rung 4, 270 s).*

## 1. The reframing `[P]`

A line `C` supported in `[1, m]` is pierced by `T` (|T| = t) at rung `a` exactly when

```
    sum_{l=1..m} C_l V[j-l] = 0      for j = t+1 .. t+a-1,      V = prod_{tau in T} (X - z_tau)
```

subject to the hard boundary data `V[j] = 0` off `[0,t]`, `V[t] = 1`, `V[0] != 0`.

So piercing is **not** a condition on `T` as a set. It says the locator's *coefficient sequence*
undergoes a free homogeneous linear evolution across a **window of length `a-1`**, and the certificate
is the boundary term just below the window. The **modes** of that evolution are the reciprocal roots
of `C`. Everything below is what that one sentence buys.

Three things follow immediately and are worth naming:

- **The rung is a time, not a size.** `a-1` is how long the evolution runs. Boundedness of the census
  is a *filling-time* condition: the window must be long enough to force the sequence into a single
  mode.
- **`a > t` is empty.** The window then overruns `V[t] = 1` and demands `1 = 0`. Verified: rungs 5, 6, 7
  at `n = 16` have no pierced set at all, for any coordinate line `[T]`.
- **The certificate is a boundary term.** It is the one datum the evolution does not determine, which is
  why the census is a count of admissible boundary conditions rather than a count of sets.

## 2. The octave map `[P] [T]`

Let `sigma T = {tau, tau + n : tau in T}`, the preimage of `T` under `z -> z^2`. Then

```
    V_{sigma T}(X) = V_T(X^2)      exactly.
```

So `sigma` carries the instance `(n, n/2, a, X^m)` to `(2n, n, 2a, X^{2m})`: it doubles the conductor,
the rung and the line's support, pulls `mu_s`-cosets back to `mu_{2s}`-cosets, **fixes the parameter `w`**
of the two-term family, and **fixes the certificate**. This is the dilation isometry of the wavelet
picture, written on subsets.

On the self-dual ray `a = t = n/4` the census is 4 at `n = 4, 8, 16` **exhaustively over every line**:

| `(n,k,a)` | `t` | pierced lines | max census | attaining lines | attaining supports |
|---|---|---|---|---|---|
| `(4,2,1)` | 1 | 17 | **4** | 16 | `{1}` |
| `(8,4,2)` | 2 | 4 497 | **4** | 80 | `{2}`, `{1,3}` |
| `(16,8,4)` | 4 | 114 458 257 | **4** | 80 | `{4}`, `{2,6}` |

The supports double exactly: `{1} -> {2} -> {4}` and `{1,3} -> {2,6} -> {4,12}`. **The smallest object
carrying a nontrivial census is `n = 4, k = 2, a = 1`.**

The `n = 16` row is `o026cz_ground_truth16.py` and was **predicted before it was re-run**: 80 attaining
lines, 2 of them ternary, supports `{4}` and `{2,6}`. All three came out right, which is the evidence
that the structural derivation in §3 is the correct one and not a fit.

## 3. The extremal sector is antiperiodic `[T]`

The two-term line `X^{t+s} - w X^{t-s}` with `s = t/2` has, at `a = t`,

```
    pierced sets = unions of two distinct mu_s-cosets with b_1 b_2 = w      (b_j = y_j^s in mu_{n/s})
    certificate  = w V[s] = -w (b_1 + b_2)
```

and its modes are the `y` with `y^{2s} = 1/w`. Since `2s = t = n/4`, `y^n = w^{-4}`. Therefore

> **census 4  <=>  `w^4 = -1`  <=>  the modes satisfy `y^n = -1`: roots of `X^n + 1`, not of `X^n - 1`.**
> `w in mu_4` — modes **on** the polygon — gives only 3.

Confirmed at `n = 8, 16, 32, 64, 128, 256`. And independently: the four census-4 two-term lines that
`o026cz` printed at `n = 16` are `w in {2, 8, 9, 15}`, which is exactly `mu_8 \ mu_4` in `F_17`.

This is the point of the whole note. **The extremum does not live on the polygon.** It lives one
half-octave above it, in `Z[X]/(X^n + 1)` — the ring this campaign has been calling the fundamental
object since the very beginning, arrived at here from the opposite direction. O026 §133's remark that
*"(S1-rec)'s twist is `Y` off the polygon"* is the same observation: off-polygon is where the difficulty
and the extremum both are.

## 4. Why it is bounded `[P]`

On the ray, `s = n/8`, so the internal group is

```
    mu_{n/s} = mu_8      for EVERY n,
```

and `census(w) = (|mu_8| - #{b in mu_8 : b^2 = w}) / 2 = (8 - 2[w in mu_4]) / 2`, i.e. 4 or 3. Verified
against the pair count at `n = 8 .. 256`.

A group of **fixed order 8**, independent of the conductor — that, and nothing else, is why the octave
leaves the census alone. The census is the number of orbits of the exchange involution `b -> w/b` on a
fixed 8-element shell. It is a reflection count, not a combinatorial explosion.

## 5. The Newton bridge `[D] [T]`

For `m = a` the window is `e_1(T) = ... = e_{a-1}(T) = 0`, which by Newton's identities is
`p_1 = ... = p_{a-1} = 0` — a gap of `a-1` consecutive frequencies in `1_T-hat`, which is §65's shell
closure verbatim — and the certificate is `+- e_a(T)`.

So the coordinate-line census counts **distinct `e_a` on the vanishing locus of the lower `e_j`**: the
same family of quantities (K1) is about. This is a *reading*, not an application: (K1)'s hypothesis is
fold-injectivity, and here `|T| = t` is of order `n/2`, outside that regime.

## 6. The one defect — and it is (K1) `[T] [D]`

Exhaustively over **every** `(a, m)` at `n = 8` against its image at `n = 16`:

| `(8,a,m) -> (16,2a,2m)` | `#T_8` | `cens_8` | `#T_16` | `cens_16` | onto? |
|---|---|---|---|---|---|
| `(8,1,1) -> (16,2,2)` | 56 | 40 | 56 | 40 | yes |
| `(8,1,2) -> (16,2,4)` | 56 | 20 | **392** | **32** | **NO** |
| `(8,1,3) -> (16,2,6)` | 56 | 8 | 56 | 8 | yes |
| `(8,2,2) -> (16,4,4)` | 4 | 4 | 4 | 4 | yes |
| the other five | 0 | 0 | 0 | 0 | yes (vacuously) |

`sigma` is injective and lands inside the pierced family in **all nine** cases, and is onto — with the
census preserved exactly — in **eight of nine**.

The single defect is `(16,2,4)`, where the condition is the vanishing of one odd-index locator
coefficient, `V[3] = 0`, i.e. `e_3(T) = 0` for `|T| = 6` in `mu_16`. Antipodally paired sets satisfy it
for free (`V = f(X^2)` kills every odd coefficient), and those are exactly the 56 `sigma`-images. There
are **336 further solutions carrying no coset symmetry at all**.

> *"`e_j(T) = 0` has solutions beyond the symmetric ones"* is precisely (K1)'s content.
> **The induction's only defect is (K1).**

That is the honest answer to "is there a parametric general induction on the smallest object": yes, and
it closes everywhere except at one entry, and that entry is the open problem the campaign already has.
The induction does not dissolve (K1); it *localises* it to a single cell of the table.

The same table also shows where the Lam–Leung count enters: rung 2 with line `X^2` is pierced by exactly
the **56 = C(8,3)** antipodal triples, census **40** = the number of distinct `b_1 + b_2 + b_3` with
`b_i in mu_8`. §31(b)'s antipodal-balance criterion is visible as a row of this table.

## 7. Corrections to what I said earlier in this session

- `[X]` **The octave invariance does not follow from §31's closed form.** I proposed deriving it from
  `cen(h,s)` depending only on the scale-invariant pair `(n/a, 2t/a)`. Measured: `cen/(2n/a) = 3.125` at
  `(8,4,2)` against a true census of 4. The closed form's sign tax is not an equality at these
  conductors. The invariance in §2 is **measured directly**, not derived from §31. Withdraw the derivation,
  keep the conclusion.
- `[X]` **`p = 17` is not a safe witness at `n = 16`.** My first filling curve used it and reported the
  rung-3 census as 16. Over `p = 97, 193, 257` it is **4**. The rung-2 *solution count* is likewise 136 at
  `p = 17`, 72 at `p = 97`, and settles to the true 56 = `C(8,3)` only once `p` is large: small fields
  manufacture accidental vanishings of `e_j`. Every count in this note that is not a census over all
  lines is taken at `p = 257`. (The `(16,8,4)` max-census row is safe at `p = 17` because it is a maximum
  over all lines and was cross-checked structurally.)
- `[X]` **"`a = n/4` is the unique rung where the coordinate line pierces" is false.** Rung 3 pierces (48
  sets, census 4, no coset structure) and rung 2 pierces (56 sets, census 40). The correct statement is
  only the negative half: `a > t` is empty. The census-4 phenomenon is **not** confined to the ray.
- `[X]` **A "census 1" at `(8,4,3)` in an earlier scratch table was the zero line.** `C = 0` pierces
  everything with `gamma = 0`. The committed harness only ever uses `C = X^m`, so the artefact is not in
  any number here; nothing from that scratch table should be cited.

## 8. What this does not give

The prize is at `n = 2^20`, `k = n/2`, `a* = 8193 = 3 * 2731`, `t* = 516095`.

- `a*` is **odd**, so it is not in the image of `a -> 2a`: `sigma` cannot be iterated down to the prize's
  instance at all.
- `a*` does **not divide** `n` (`2^20 mod 8193 = 8065`), so the prize is off every octave ray, and the
  scale-invariant pair `(n/a, 2t/a)` is not integral there.
- `a*/t* = 1/63`, against the ray's `1` — the window is 63 times shorter than the sequence it has to fill.
- The one defect of §6 sits at a **low** rung, which is exactly the prize's regime.
- Everything here is for **coordinate and two-term lines**, plus exhaustive-over-all-lines at `n <= 16`.
  General lines at `n >= 32` is S2, and S2 is unowned.

So the octave map is a real and exact symmetry, and the antiperiodic reading of the extremum is, I
believe, the right way to see why `Z[X]/(X^n+1)` has been the fundamental object all along. Neither
statement reaches `a*`, and neither removes (K1) — §6 relocates it, which is a clarification, not a proof.

**Fence.** Combinatorial / archimedean only. Every census here is a count over `mu_n` inside a finite
field containing `mu_n` (`p = 17, 97, 257`); no 2-adic valuation and no ramified place is used, so a
failure points at the counting, not at the arithmetic. The claim that the extremal modes are roots of
`X^n + 1` is a statement about the *order* of `w`, checked in `F_p`, not about a complex absolute value.

**The prize is not proved.**
