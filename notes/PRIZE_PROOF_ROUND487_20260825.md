# PRIZE ROUND 487 — Q via the martingale: the sign-linearization theorem, the Hasse/Frobenius rank engine, and Q proved on the β = 1 half

**2026-08-25. Analytical + exact verification.** Executing "prove Q for middle `k`". The martingale
becomes three proved steps and one residue. A first version of the rank step was **falsified by its
own check** (recorded in §2 — the correction became the theorem, again). All checks exact in
`ℤ[ζ_{16}]`.

Setting: `V` uniform over `r`-subsets of `μ_N`, `N = 2h`; condition on the **profile** (full cells,
`l` lone cells with chosen representatives `x_i = ζ^{a_i}`); the remaining randomness is `l`
independent sign bits `δ_i` (which element of each lone cell). Readout: `F(δ) = [X^d]V_V(X)`
(`d = r − k`; everything below holds verbatim for any fixed band `Σ_w q_w[X^{d_w}]`).

---

## 1. The linearization theorem `[P + M: 30 profiles × all sign vectors, exact]`

Writing the sign flip as a perturbation, `X − (±x_i) = (X − x_i) + 2δ_ix_i`, and expanding the
product: every term with ≥ 2 flips carries `2² `, i.e. valuation `≥ 2h`. Hence, with
`P := W(X²)D_L(X)` the **all-plus locator** and `R(Y) := Σ_{e>d} p_e\,Y^{e−d}` its **tail** above
the readout degree:

> ### `F(δ) ≡ [X^d]P + 2·Σ_i δ_i·R(x_i) \pmod{𝔮^{2h}}` — conditioned on the profile, the coefficient map is **affine-linear in the sign bits**, with explicit coefficients: the tail of the locator, evaluated at the lone points.

(`x_i·[X^d](P/(X−x_i)) = R(x_i)` by Horner.) Verified exactly, mod 4, on 30 random profiles ×
**all** sign vectors. Immediately: `#\{F \text{ values}\} \bmod 𝔮^{2h} = 2^{\mathrm{rank}_{𝔽_2}\{R(x_i)\}}`
(also verified), so

> ### `P_δ[F = c \mid \text{profile}] ≤ 2^{−\mathrm{rank}_{𝔽_2}\{R(x_i) \bmod 2\}}` for every `c`.

**The ultrametric did the work**: the sign is 2-adically deep (`v(−1−1) = h`), so all interaction
terms fall below the working precision and the high-degree polynomial `F` becomes *linear* in the
band `[h, 2h)`. This is the digital replacement for every failed Littlewood–Offord attempt.

## 2. A falsified rank criterion, owned

The first rank analysis treated `R \bmod 2` as a **scalar**-coefficient polynomial and derived
"full rank ⟺ odd-support parity odd" via the group algebra of the odd shell. **The check refuted
it: 0 of 7 qualifying profiles had full rank.** The error: the tail's coefficients are *ring*
elements of `𝔽_2[u]/(u^h)`, not scalars, so the dilate/augmentation argument does not apply. The
correction below replaces it and was verified.

## 3. The Hasse/Frobenius rank engine `[P; M 200/200 and 53/53]`

Substitute `Y = 1 + s` (`η_i = ζ^{a_i} \bmod 2 = (1+u)^{a_i}`, `s_i = η_i − 1`,
`v(s_i) = 2^{v_2(a_i)}` — the shells): `R(η_i) = Σ_t T_t\,s_i^t` with **Hasse derivatives**
`T_t = Σ_j \binom jt p̄_{d+j}` at `Y = 1`. In characteristic 2 the `2`-power terms are **additive**
(Frobenius), the rest is a perturbation of triple depth:

- **(i)** if `T_1 = Σ_{j\ \mathrm{odd}} p̄_{d+j}` is a **unit**, the additive part
  `Λ(s) = T_1s + T_2s² + T_4s⁴ + ⋯` is *injective* (the linear term dominates every Frobenius term:
  `v(s) < 2^ev(s)` — three lines), and since `\{s_i\}` are `𝔽_2`-independent (Sierpiński
  unitriangularity of `\binom a j \bmod 2`), `\{Λ(s_i)\}` has **full rank `l`**;
- **(ii)** any rank deficit of the true vectors requires a subset `I` with a **deep cancellation**:
  `v\big(Σ_{i∈I}s_i\big) ≥ 3·2^{σ_{\min}(I)}` (the nonlinear terms sit at triple depth). Rank
  `≥ l − D`, `D` = the deep-coincidence dimension;
- **(iii)** **the unit test is one Lucas bit, independent of the profile**: reducing further mod
  `u`, `p_e ≡ \binom re \pmod{(2,u)}` (the locator collapses to `(1+X)^r`), so
  > ### `T_1 \text{ is a unit} \iff β := Σ_{j\ \mathrm{odd}} \binom{r}{d+j} \equiv 1 \pmod 2` — an explicit bit of `(r, d)`.
  `[M]` **200/200 profiles.** At `r = 2^s`: `β = [k \text{ odd}]` — the engine is unconditional at
  odd middle `k`, and the `k`-parity split mirrors the pencil parities the program has always seen.

**Measured, `β = 1`: the deficit is exactly 1, in all 53 cases** — and the lost dimension is
identified: the **global sign flip is the antipodal map** `σ` on the lone part, and
`e_k(σV) = (−1)^k e_k(V)`, so the flip is (mod the working precision) a symmetry of the readout.
*At the linearized level, "fibres = symmetries" holds on the nose: the kernel is grain, and nothing
else.* (`D = 0` observed throughout at `β = 1`.)

## 4. The theorem, and both kernels

> ### **Theorem (Q, on the `β = 1` half).** For readouts with `β = 1`: for every profile with `l` lone cells and every `c`, `P[F = c \mid \text{profile}] ≤ 2^{−(l−1−D)}`, with `D = 0` in all observations; hence
> ### `Q_k(N) ≤ P[l ≤ \bar l\,] + 2^{−(\bar l−1−D)}`,
> and `P[l ≤ \bar l\,]` is an elementary hypergeometric tail (`≤ 2^{−cN}` for `\bar l` below the
> typical lone fraction, `l_{\mathrm{typ}} ≈ N/4` at `ρ = ½`-type masses).

**Corollaries.** **(K-A)** `J(N) ≥ 1/Q ≥ 2^{\Theta(N)}` — the free-image floor, parametrically, on
the `β = 1` readouts: the attack's last input (B85's copy chain ends here). **(K-S)** the band
version is free: a band is a fixed linear combination of coefficient readouts, the linearization
adds, and the engine runs with `T_1(q) = Σ_w q_w·(\text{odd tail sum at } d_w)` — the unit test is
again finitely many Lucas-type bits, one per nucleus band.

## 5. The residue, exactly

1. **`β = 0`** (even-`k`-type readouts): `T_1 ∈ 𝔪`; the engine's next term is the first unit among
   the deeper Hasse coefficients — the same cascade as every parity split in this program. (Observed
   at `β = 0`: deficits 0–3, *sometimes full rank* — deeper terms can restore what `T_1` loses.)
2. **The deep-coincidence dimension `D`**: bound `P[D ≥ t]` by a first-moment count of
   deeply-cancelling subsets of the lone exponents (`v(Σ_I s_i) ≥ 3·2^{σ_{\min}}`) — a
   vanishing-sums-depth question on the 2-adic tree, the chain's home turf (item 47a machinery).
   Needed only for sharp constants; `D ≤ l/2` a.a.s. suffices for everything above.
3. The exact `±` bookkeeping of the flip kernel (`k` odd vs even), and scaling the verification to
   `N = 32`.

## Fences

§1 is proved and exactly verified (all sign vectors). §2 is a falsification honestly recorded; its
correction is §3, whose (i)–(iii) are proved and whose measured claims are marked. §4's theorem is
proved **modulo** the stated `D`-term (observed 0) and the elementary tail lemma; its `β = 0` half
is open (§5.1). The verification scale is `N = 16`; the structure (linearization, Lucas bit,
flip kernel) is proved for all `N`, the *deficit-1 exactness* is measured. **The prize is not
proved.**
