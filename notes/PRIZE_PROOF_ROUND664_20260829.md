# THE PRIZE — ROUND 664 (2026-08-29): **THE PRECISION WINDOW** — the anchor law derived to the end: anchors are the orbits whose carry is a unit, unanimity is what the window can see, freedom is what falls below it

**Script:** `experiments/r664_window.py` (every ingredient and both structural lemmas asserted;
exhaustive at h=32 over all orbit unions, 600 random unions each at h=64,128 — on top of R663's
exhaustive law check at κ = 5,6,7,8). This round upgrades the anchor law from measured to derived.

---

## 0. THE FRAME

For ⟨3⟩-invariant `T` (R663): `e₃(T) = f·(1+f²+e₂)`, so since `Ann(f) = (w^{h−v(f)})`,

> ### `(★)  e₂(T) + 1 + f² ≡ 0 (mod w^{h−v(f)})`.

Every player is a monomial `x^c w^d` with computable depth `d`. The anchor law is nothing but
**reading a depth ledger against the window `h−v(f)`**.

## 1. THE LEDGER `[P + verified]`

| object | closed form | depth |
|---|---|---|
| `e₁(z), e₁(g)` | `1`, `x^{h/2}` | 0 |
| `e₁(s)` | `x^{h/4}w^{h/2}` | `h/2` |
| `e₁(A_j)` | `x^{2^j}w^{h−6·2^j}` | `h−6·2^j` (deepest level `J=κ−3`: `h/4`) |
| `e₂(A_j)`, `j ≤ κ−5` | `x^{2^{j+1}}w^{h−12·2^j}` | `h−12·2^j` |
| `e₂(A_{κ−4})` | `x^{h/2+2^{κ−3}}w^{h/4}` (the twist) | `h/4` |
| **`e₂(A_J)`, `e₂(B_J)`** | **`x^{h/2}` — a UNIT** | **0** |
| **`e₂(s)`** | **`1` — a UNIT** | **0** |
| `e₁(z)e₁(g)` (both fixed pts) | `x^{h/2}` — a UNIT | 0 |

> ### **The anchors are exactly the orbit-objects whose Frobenius carry is a unit.** That is what an anchor *is*.

**The Frobenius collapse `[P + verified for every union]`:** squaring kills everything except the
fixed points and the deepest-level parity —

> ### `f² = λ + Σ_J·x^{h/4}w^{h/2}` (λ = z+g, Σ_J = A_J+B_J),

because `(x^c w^d)² = x^{2c}w^{2d}` dies for `d ≥ h/2`, and `A_J², B_J²` give the *same* monomial.

**The assembly identity `[verified]`:** `e₂(⊔O) = Σe₂(O) + Σ e₁e₁`, with the only surviving cross
products: unit×anything, `J×J` (`h/2`), `J×s` (`3h/4`), `J×(κ−4)` (`7h/8`), `z×g`. Verifying the
assembly against the true `e₂` on every union certifies the catalogue is **complete**.

## 2. DIGIT 0 — THE ANCHOR PARITY

Unit parts of `(★)`: `e₂` contributes `s + Σ_J + μ` (the three unit carries), `1+f²` contributes
`1+λ`. So digit 0 reads **`Θ + λ = 0`**, `Θ = 1+s+Σ_J+μ` — R663's recurring factor, derived.
With `λ = 0`: an **odd number of anchors**; also (its λ-twin) this is exactly the proved mass law.

## 3. THE WINDOWS AND THE CASES (λ = 0)

`v(f)`: `Σ_J=1 ⟹ v = h/4` (window `3h/4`); exactly one of `s, μ ⟹ v = h/2` (window `h/2`) —
`s` and `z+g` both sit at depth `h/2` and, if both present, cancel to `w^{3h/4}`.

**Anchor `s` or `m` (window `h/2`).** The *only* term visible beyond digit 0 is `e₂(level κ−4)`
at depth `h/4` ⟹ **`Σ_{κ−4} = 0`**. Level `J`'s unanimity *is* the anchor parity. Levels `≤ κ−5`
sit at `≥ 5h/8 > h/2` ⟹ **free**. Pair-sums `x^c + x^{c+h/2} = x^c w^{h/2}` are why full shells
vanish from view.

**Anchor `S` (window `3h/4`).** Three readings:
- *The self-consistency miracle*: `e₂(A_J) + e₁(A_J)² = 1 + w^{h/2}(1+x^{h/4}) = 1 + w^{3h/4}` —
  since `h/4` is a 2-power, `1+x^{h/4} = w^{h/4}` **exactly** (Lucas), so the anchor's own carry
  matches its own Frobenius square to *precisely the window edge*. This is why a lone half-shell
  can anchor at all.
- *Digit `h/2`*: `w^{h/2}(Σ_J(1+x^{h/4}) + μ) ≡ 0` ⟹ `μ w^{h/2} ≡ 0 mod w^{3h/4}` ⟹ **`μ = 0`** —
  the triple anchor dies here.
- *Depths `h/4` and `5h/8`*: `e₂(κ−4)` and `e₂(κ−5)` are visible ⟹ **`Σ_{κ−4} = Σ_{κ−5} = 0`**;
  the `κ−4` twist's tail lands exactly ON the boundary (`w^{3h/4} ≡ 0`); levels `≤ κ−6` sit at
  `≥ 13h/16` ⟹ **free**.

## 4. λ = 1 — THE DESCENT WITHOUT A FLOOR

Here `f` is a unit, the window is everything, and `(★)` is exact:
`e₂(rest) = u₀·r + r²`, `r = e₁(rest)`, `u₀ ∈ {1, x^{h/2}}`. The augmentation forces `s = Σ_J`;
matching the leading depth then forces `Σ_{κ−4} = Σ_J`, and each level's matching demands the
next — a regress that runs off the bottom of the tower. The terminal small sets die by direct
evaluation (`e₃({0, h/4, 3h/4}) = x^h = 1 ≠ 0`, etc.). No odd-mass invariant collision exists.
*(Presented as a descent argument; the exhaustive κ ≤ 8 check is the machine backstop.)*

## 5. THE COUNT, NOW EXPLAINED

Anchors `s`/`m`: levels `J, κ−4` unanimous (2 states each), `κ−4` lower levels free (4 states):
`4^{κ−3}` each. Anchor `S`: 2 chiralities × `κ−4, κ−5` unanimous × `κ−5` free levels: `2·4^{κ−4}`.
Total **`10·4^{κ−4}`**, minus 4 trivial. And the mechanism's reading is now literal:

> ### anchor = sets the window · unanimous = lands inside it · free = falls below it.
> ### One new free level per doubling of `h` — that *is* the ×4 growth.

## 6. STATUS

- The anchor law is now **derived**: reduction `[P]`, ledger `[P+verified]`, Frobenius collapse
  `[P+verified]`, assembly completeness `[verified]`, window criterion `[verified]`, case reading
  written out above; plus R663's independent exhaustive confirmation at four conductors.
- Two honest flags: the λ=1 regress is a descent sketch with a machine backstop, not a polished
  induction; and the case reading trusts the depth catalogue, whose completeness is certified by
  the assembly check rather than a written enumeration argument.
- **Next**: the same window calculus on the cherry strata — there `c(f) ≠ 0` and the ledger needs
  one new line, `v(c(run))`; the matching of coboundary depth against carry defect should derive
  the three cherry families and their rigidity. Then completeness (the quadratic-form route).

**Safety(3) is not proved; the prize is not proved.** What changed: the invariant-stratum
classification went from *measured law* to *mechanism* — the precision window — and the mechanism
now predicts rather than describes.
