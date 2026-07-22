# The PTE bridge: the window resultant is a generalized-PTE constant, family primes saturate it to 2^a·p^{⌈w/2⌉}, and the Erdős–Szekeres floor is the right functional in the wrong regime

*2026-07-22, PTE-bridge agent. Charge: develop the bridge conjecture that conspiratorial primes are reductions of bounded-height char-0 PTE configurations, so classical PTE / pure-product height lower bounds transfer through the heights machinery into bounds on which primes conspire. Companions: `blockfree_census_B4.md` (INCL. addendum — the family {1217,1249,2113,2273,2657}), `audit_norm_per_rung_PROMOTED.md` §1 (heights [THM]), `exponent_race.md` §2–3 (the one-factor-log-n wall), `THE_ROOT.md` §1, `THE_RESIDUE.md` §5, `what_the_blocks_are.md` §3 (condensate = pure product), `locator_correspondence.md`. New computation this session: `Res(Φ₃₂, f_D)` factorizations of the stored census collisions (sympy, independent of the census power-sum path). Scope: n=32, w=4 only; w=2 corner untouched. Tags per line.*

---

## 0. Headline

The census family primes are **exactly the primes whose char-0 window-syndrome resultant saturates to `2^a · p^{⌈w/2⌉}`** — a monoprime-saturated generalized-PTE constant. This gives the census followup a concrete, cheap discriminator [VERIFIED]. It also names the heights [THM] cleanly: a conspiring prime is the reduction of a bounded-height generalized-PTE configuration, capped by that config's resultant. But on the decisive question — the missing factor `log n` — the bridge is **per-pair in disguise**: PTE/pure-product height bounds are minimal-solution statements, the Erdős–Szekeres floor is only `O(1)` in the block-free regime, and the clique/collective version is the barred joint-moment statement. MIXED.

## 1. The correspondence [DERIV]

A block-free collision `(M, M')`, `|M|=|M'|=m`, `E_w(M)=E_w(M')`, is a **generalized Prouhet–Tarry–Escott solution on `μ_n`**. Writing `a = ζ^{α}` for `α ∈ I_M ⊆ ℤ/n`, equality of the first `w` power sums is

```
    Σ_{a∈M} a^j = Σ_{a∈M'} a^j,   j = 1..w        (PTE, degree w, entries in μ_n).
```

Put `f_D(x) = 1_M − 1_{M'} = Σ_i c_i x^i`, `c_i ∈ {−1,0,1}`, with `2m` (block-free ⇒ disjoint-supported to the fold) nonzero coefficients on `ℤ/n`. Then

```
    E_w(M) = E_w(M')   ⟺   f_D(ζ^j) = 0 for j = 1..w   ⟺   DFT(c) vanishes on the window {1..w}.
```

This is the corpus's `f_D` verbatim (`heights_and_the_window.md` §8), and it is a **`{−1,0,1}`-coefficient polynomial supported on exponents mod `n` whose first `w` power-sum moments vanish** — exactly the object the charge names. The distinction from classical (integer) PTE: classical PTE vanishes at `x=1` to order `w` (matching power sums of the *exponents*), whereas ours vanishes at the `w` distinct points `ζ, ζ², …, ζ^w` (matching power sums of the *root-of-unity values*). Both are "vanishing of a sparse ±1 polynomial on a structured set"; ours is the **cyclotomic / roots-of-unity PTE**. No named theory for this exact object exists in the literature (see §6).

The heights functional is the resultant

```
    N(f_D) := Res(Φ_n, f_D) = Π_{c odd, 1≤c<n} f_D(ζ^c) ∈ ℤ,
```

which is the **generalized-PTE "constant"** — the analogue of the Borwein–Ingalls constant `K_n` (`∏(z−u_i) − ∏(z−v_i) = K_n` for ideal solutions), whose forced prime divisors are the classical PTE arithmetic object [Borwein–Ingalls 1994; Filaseta–Markovich (2-adic valuations of `\bar C_n` via Newton polygons)].

## 2. The verified discriminator [MEASURED/VERIFIED, this session]

Computed `N = Res(Φ₃₂, f_D)` on the census's stored collisions (`bf_outlier_probe.json`), sympy resultant, independent of the census power-sum path:

| prime `p` | census status | `N = Res(Φ₃₂, f_D)` | `v_p(N)` | odd part |
|---|---|---|---|---|
| **1249** | family (r≈35) | `2⁵·1249²` | **2** | `1249²` |
| **1217** | family (r≈4.6) | `2¹³·1217²` | **2** | `1217²` |
| **2113** | family (r≈37) | `2⁶·2113²` | **2** | `2113²` |
| **2273** | family (r≈50) | `2⁵·2273²` | **2** | `2273²` |
| 193 | bulk (r≈1.76) | `2⁶·97·193²` | 2 | `97·193²` |
| 353 | bulk (r≈3.67) | `0` | — | `Φ₃₂ ∣ f_D` |

> **Every family prime saturates to `N = 2^a · p^{⌈w/2⌉}` with `p` the UNIQUE odd prime factor and `v_p(N) = 2 = ⌈4/2⌉` exactly.**

The valuation is forced and sharp: the odd window indices in `{1,2,3,4}` are `{1,3}` (`⌈w/2⌉=2`), each contributing a `𝔭`-adic zero at the split prime; complex-conjugate pairing (`f_D` real, `ζ^c ↔ ζ^{−c}`) makes `N>0` and `v_p` even, giving `v_p = 2` = one conjugate-pair resonance. The `2^a` is the tower's free 2-power (antipodal structure), core-invisible.

**The two ordinary excesses are structurally different, and this IS the discriminator.** `p=193`'s resultant carries an *extra* odd split prime `97 (=3·32+1)` — a **shared/composite** resonance (`f_D` resonates at both 97 and 193). `p=353`'s example has `N=0` (`Φ₃₂ ∣ f_D`) — a genuine **char-0 solution** (antipodal / deep sector), i.e. not an arithmetic defect at all, explaining why 353 is bulk-flagged but arithmetically inert. So:

> **[MEASURED] Discriminator: `p` is a family prime ⟺ there is a block-free `±1` window-`w` difference `f_D` with `Res(Φ_n, f_D) = ± 2^a · p^{⌈w/2⌉}` (monoprime-saturated: `p` the sole odd factor).** Ordinary primes' apparent excesses are either char-0-structural (`N=0`) or prime-shared (composite odd part).

This is the concrete arithmetic discriminator the census followup requested (`blockfree_census_B4.md` addendum (iii)) — cheaper and sharper than "hunt the invariant of 1249," and it explains *why* `v₂(p−1)` is not the discriminator (the 2-part is core-invisible). **Caveat:** verified on one stored example per prime; a full test enumerates block-free `f_D` over the band and checks which primes admit a pure `2^a·p²` resultant (2657 not in the probe's targets; predicted to match).

## 3. Heights [THM], re-derived and named [DERIV]

For genuine block-free `f_D` (`Φ_n ∤ f_D`, i.e. not a char-0 solution):

- **Archimedean ceiling (Erdős–Szekeres-type norm bound):** `|N| ≤ (2k)^{n/4}`, `k = |M Δ M'|`, from AM–GM over the `n/2` odd factors of `Σ|f(ζ^c)|² ≤ n·k` (Parseval). [= `norm_per_rung` §2.5 upper bound]
- **Split-prime floor (odd window):** any split `p ∣ N` with `μ_n ⊆ 𝔽_p^×` has `v_p(N) ≥ ⌈w/2⌉` (measured: `=2`).

Combining, a conspiring split prime obeys `p^{⌈w/2⌉} ≤ |N| ≤ (2k)^{n/4}`, i.e.

```
    p  ≤  (2k)^{ n / (2w) }        [ = the norm-per-rung threshold A_0 = (1/2γ)(1+log₂K) ].
```

For `n=32, w=4, k=14`: `p ≤ 28⁴ = 2^{19.2}`; the family primes (`~2^{11}`) sit well inside, saturating `|N| ≈ p²`. **This is the existing heights [THM] threshold, now read as a PTE statement:** *a conspiring prime is the reduction of a bounded-height generalized-PTE configuration, and its size is bounded by that configuration's resultant.* The naming is the contribution; the bound is not new.

## 4. The conditional bridge, and why it stalls [DERIV]

The charge asks for the cleanest conditional theorem `IF (PTE-quantitative) THEN (bound on the gas / Λ_max)`.

> **[CONDITIONAL] Suppose a pure-product / PTE archimedean FLOOR `Ψ(n,w,k) ≤ Π_{c odd}|f_D(ζ^c)|` holds for all genuine block-free `f_D`. Then (a) no split prime below `(Ψ / 2^{n/4})^{1/⌈w/2⌉}` conspires; (b) the clique (fibre) at any `p` is bounded by `#{ char-0 configs with resultant a `p`-multiple `≤ (2k)^{n/4}` }`.**

Both horns fail to deliver `log n`:

**(a) The floor is `O(1)` in the block-free regime.** The strongest known pure-product lower bound [arXiv 2509.14182, 2025; improving Erdős–Szekeres 1959] is
```
    ‖ Π_{j=1}^{L} (1 − z^{s_j}) ‖_{∞}  ≥  exp( (1/2e) · L / (s_1···s_L)^{1/L} ),   1 ≤ L ≤ n,
```
**geometric only when a positive proportion of exponents are `O(1)`-bounded.** In our block-free bulk the exponents are spread over `[0,n)`, so `(s_1···s_L)^{1/L} ~ n` and the floor is `exp(O(L/n)) = exp(O(1)) = O(1)` — **vacuous.** The floor is exponential exactly for *clustered* exponents = the condensate / block-full sector, which is **already char-0-classified** (coset exchanges, `lambda0_growth.md`). The imported theorem bites where the residue is not.

**(b) The clique horn needs a COUNTING statement, which is barred.** PTE height lower bounds (Bastien `m ≥ k+1`; Wright `N(k) ≤ ½(k²+O(1))`; Erdős–Szekeres) are about the **minimal** solution — the *existence* of one bounded-height config — a per-pair fact. Bounding clique size needs `#{bounded-height PTE configs reducing to one syndrome mod p}`, a **solution-count** over the whole stratum. That is precisely the joint-moment statement `THE_RESIDUE.md` §5 ("moment methods … interpolation is extremal"; "any `k`-th moment sharp enough to yield poly(n) IS a bound on `Λ_max`") and `exponent_race.md` §3 ("joint counting is barred by the moment impossibilities") rule out.

## 5. Filter and ROOT [DERIV]

- **F2 (char-0-native):** **PASS.** The entire bridge is char-0 resultants and archimedean norms — `𝔭`-adic valuation vs archimedean size, no equidistribution, no character sums. Clears `THE_ROOT.md` §2 (consumes more than the rank-1 shadow: it uses `Φ_n`-irreducibility at every odd frequency) and the `THE_RESIDUE.md` §5 exclusions.
- **F1 (survives `γ → 1/log p`):** **FAILS to improve.** The bridge re-expresses the heights UPPER bound, which by `exponent_race.md` §2 caps one factor `log n` short. The E-S floor that might have added something is `O(1)` in-regime.
- **The wall, located precisely:** `exponent_race.md` §3 says per-pair heights stop at `(1/γ)log n` and joint counting is barred; the residue lives between. The PTE bridge is a **per-pair (minimal-solution) statement** — it re-derives the per-pair side and imports a lower bound of the wrong *type* (minimal solution, not solution count) and wrong *strength* (`O(1)`, not exponential) for the block-free regime. It does not cross the wall.
- **ROOT:** consumes full char-0 Galois rigidity (all odd frequencies) — passes the §2 criterion, but that is necessary, not sufficient.

## 6. Novelty [checked]

`grep` of `notes/`, root `*.md`, `experiments/` for `PTE|Prouhet|Tarry|Escott|pure product|Erdos|Borwein`:

- **PTE** appears ONLY in today's `blockfree_census_B4.md` and `SESSION_2026-07-21_directions.md`. Nothing older.
- `lit_sweep7` §"PTE constructions … [BREAKS] wrong polarity" dismissed PTE for the *forward* direction (constructions give collisions, not upper bounds) — **correct there, but blind to the reframing** (height *lower* bounds → conspiring-prime *upper* bounds). This note overturns that dismissal for the reframed direction.
- `lit_sweep8` §5 cites Kongsiriwong–Prugsapitak (PTE size-3 deg-2 over *full* `ℤ/p`) — genuinely wrong domain.
- **"pure product"** hits `what_the_blocks_are.md` (`s=0 = pure product of binomials = condensate`): the corpus already *calls* the condensate a pure product but **never connected it to Erdős–Szekeres/Belov–Konyagin.** That identification, the resultant discriminator `N = 2^a·p^{⌈w/2⌉}`, and the height-transfer program are all new.

## 7. Ledger

| # | claim | tag |
|---|---|---|
| 1 | collision `(M,M')` = generalized-PTE on `μ_n`; `f_D` `{−1,0,1}`-poly, DFT vanishes on `{1..w}`; `N=Res(Φ_n,f_D)` = PTE constant | [DERIV] |
| 2 | family primes {1217,1249,2113,2273}: `N = 2^a·p²`, `p` sole odd factor, `v_p=2=⌈w/2⌉` | [MEASURED/VERIFIED, this session, n=32 w=4] |
| 3 | bulk 193 → `2^a·97·p²` (shared prime); bulk 353 → `N=0` (char-0 deep-sector solution) | [MEASURED] |
| 4 | discriminator: family ⟺ ∃ block-free `f_D` with `Res(Φ_n,f_D)=±2^a·p^{⌈w/2⌉}` | [MEASURED, one example/prime; band-wide test specced] |
| 5 | heights [THM] `p ≤ (2k)^{n/(2w)}` re-derived as PTE resultant bound | [DERIV, = norm_per_rung] |
| 6 | conditional: PTE floor `Ψ` ⇒ prime/clique bounds; but E-S floor is `O(1)` for spread exponents, and clique horn = barred counting | [DERIV] |
| 7 | E-S pure-product = z=0 condensate polynomial class; resultant = E-S archimedean functional | [DERIV; identity of *class+functional*, not of the two *problems* — norm-min vs count-max are dual faces] |
| 8 | F2 pass, F1 no improvement, per-pair in disguise for the log n | [DERIV] |

**Bottom line.** The PTE bridge is real and clarifying: it gives the family a verified arithmetic signature (monoprime-saturated resultant) and a name for the heights threshold. But it imports, from a famous open problem, a lower bound of the wrong strength and wrong type for the block-free regime, and the collective version it would need is the joint-moment statement the corpus has proved is barred. It sharpens the census followup; it does not supply the missing factor `log n`.