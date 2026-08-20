# PRIZE ROUND 441 — the ε-move and the bigraded digit calculus; the M4 induction skeleton complete

**2026-08-20. Analytical.** Two results: B52's correction term is identified — the digit calculus
is **bigraded by two moves** — and the fold-until-deep composition (M4's remaining structural
piece) is assembled with named obligations.

---

## 1. The ε-move `[P]` — B52 is B33 at a second infinitesimal

`x^{h/2} = (1+u)^{h/2} = 1 + ε` with `ε = u^{h/2}` (Frobenius), so the antipodal-pairing step of
B52 reads

> `(1 + x^{c+h/2}z) = (1 + x^cz) + ε·x^cz` — the paired point is the original **moved by the
> nilpotent `ε`** — the same shape as the 2-move `(1+σαz) = (1+αz) − 2δαz`.

The move expansion (B33) applies verbatim with `−2δ ↦ ε`; `ε² = 0` truncates it at first order —
*that is why* B52's correction is first-order — and the first-order term is the log-derivative:

> ### `P(z) = P₁(z²)·(1 + ε·D(z))`, `D(z) = Σ_c \frac{x^cz}{1+x^cz} = Σ_{r≥1} p_r(\text{half-level})·z^r`

**The universal correction is the level's resolvent** (its power-sum series), and the G-calculus
evaluates it exactly: `p_r = G_{h/2−1}(r)`-type AP sums — `0` for `v₂(r) ≥ 2`; the half-slab
`Σ_{c<h/2}x^{rc}` for odd `r`; the even-subgroup indicator for `v₂(r) = 1`. The exact complement
inversion (R440 §3) is now fully mechanical: `e_r(F)` explicit at every digit.

**The bigrading.** 𝔮-digit index `= r·h + (u\text{-order})`: the **2-move** (antipodal flip,
`x^c → −x^c`) costs one 2-layer (`𝔮^h`); the **ε-move** (half-rotation, `x^c → x^{c+h/2}`) costs
`u^{h/2}` within a layer; the tower's uniformizers are `u_b = u^{2^b}` (Frobenius), placing
level-`b` data at geometric `u`-scales. One mechanism — the move — two infinitesimals, the whole
digit structure. (R6 satisfied: B52's proof *is* a move computation.)

## 2. The M4 induction skeleton `[structure P; obligations named]`

**(a) Deep readout.** At deep strata, the half-precision readout (B49/B50 as corrected by R440)
pins the carry word up to rotation and listed coincidences — `h/2` digits against `~log h`
address bits, with the exact tail now explicit via §1. *Obligation: the `|B| ∈ {2,3,4}` casework
at half precision (finite, all coefficients in closed form).*

**(b) Shallow descent `[P structurally]`.** For a collision with the same carry word `U`: by the
selection rule (B14), for fixed `U` the family condition and the certificate are a pair of
banded windows in the folded coefficients `g_r(P̄)` — family: width `t`, normal `(d₁, d₃, …)`;
certificate: width `t+1`, weights `(1, d₂, d₄, …)`. **A fixed-`U` collision is precisely a
level-down collision in the banded category** — B14/B31 close the descent step with no new
machinery. Different-`U` collisions at shallow strata are handled by (a)'s readout where it
bites, and priced by B47's dichotomy where it does not.

**(c) Termination.** B31 contracts width toward the attractor and the configuration's depth
grows relative to the shrinking level: every branch of the recursion reaches a deep stratum,
where (a) closes it.

> **M4 = (a)'s finite casework + the multiplicity bookkeeping** (the listed coincidences —
> same-codeword events and degenerate wraps — composing down the tree as whole-orbit units, as
> R437 measured). Both obligations are finite and sit inside closed forms.

## 3. Owed

(i) Execute (a): exact membership and collision lists for `|B| = 2, 3, 4` using §1's explicit
corrections — decides the measured `t = m/2` emptiness as a theorem and the deep readout's
injectivity; (ii) the multiplicity composition (write the fibre product over B45's bijection);
(iii) machine checks queued from R440 (the `P`-recursion at `h = 8, 16`; half-precision
inversion at `n = 32`; the `|B| = 2` membership list vs the empty `t = 7`).

## Fences

§1 is proved (Frobenius + nilpotency + the G-calculus; mechanism named). §2(b) is proved as a
structural statement; §2(a) and the composition are the named finite obligations — M4 is an
architecture with two finite holes, not a theorem. **The prize is not proved.**
