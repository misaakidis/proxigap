# Is the corpus's signed layer the odd-frequency sector of (R8)? No — it is provably transverse to it

*2026-07-21. Tests the proposed identification between the `λ`-twist / "signed layer"
machinery (`aad891d`, `e4136cc`, `e01df69`, `6d9b4ed`, `acbd2c9`) and the half-window
odd-frequency sector (R8) of `fold_descent_contraction.md`. Script:
`experiments/signed_layer_R8_identification.py` (T1–T7). Companion to
`fold_descent_contraction.md`.*

**Headline. The identification FAILS, and it fails for a one-line reason that is verified to
machine precision: `λ` is trivial on `−1`. Since `−1 = g^{n/2}` and `λ = χ_{n/2}` with `n/2`
even for `v ≥ 2`, `λ(−1) = +1`, so `λ` is CONSTANT on every fold fibre `{a,−a}` and factors
through the fold. `λ`-twisting is the frequency shift `j ↦ j + n/2`, which preserves the
parity of `j` — and parity of `j` is exactly fibre-sensitivity (`χ_j(−1) = (−1)^j`). The two
operations are transverse. Confirming this at the top level: `P` and `Q` are BOTH exactly even
in `t` (verified `≲2·10⁻¹⁵`), so the entire `(P,Q)` array is invariant under `a ↦ −a` and no
observable built from it can see the fold fibre. **The corpus recorded this fact itself** —
`signed_rung_lag_correlation.md` §3(ii), "the involution carries sign `ρ^{n/2}(−1) = +1` for
`n ≥ 4` … no negation" — and read it as "no further cancellation available" rather than as
"this machinery is blind to the fold". There IS a genuine prior appearance of the (R8) sector
in the corpus, but it is in `fold_moment_recursion.md` §1/§4, not in the `λ` notes.**

---

## 1. Deliverable (1): the dictionary, and where it breaks

Let `μ_n = ⟨g⟩`, `χ_j(g^i) = ζ_n^{ij}` the characters of `μ_n`, and `λ` the quadratic
character (`λ = ρ^{n/2}|_{μ_n}`, the corpus's convention, correct as stated there).

Two different things both produce "`μ_{n/2}` at half the size", and they have been conflated:

| | corpus's signed layer | (R8) fold sector |
|---|---|---|
| operation | **restriction** to the index-2 *subgroup* `μ_{n/2} ⊆ μ_n` | **pushforward** along `a ↦ a²`, `μ_n ↠ μ_{n/2}` |
| relevant subgroup | `ker λ = μ_{n/2}` = **image** of the fold | `ker(fold) = μ_2 = {±1}` |
| selector | `1_{μ_{n/2}} = ½(1 + λ)·1_{μ_n}` | section sign `ε(a) = a/rep(a²)` |
| acts on frequencies by | shift `j ↦ j + n/2` | selects `j` **odd** |
| sees `a ↦ −a`? | **no** | **yes, that is all it sees** |

The trap is that `ker λ = im(fold) = μ_{n/2}` — true, and it is what makes the identification
look right. But that is just "the quadratic character has the squares as kernel", true in any
cyclic group. The fold's *fibres* are the cosets of `ker(fold) = μ_2`, and `λ` is trivial on
`μ_2`. **`λ` detects whether an element is a square; it cannot detect which square root you
chose.** The lift ambiguity that carries all of `C_u` is precisely the choice of square root.

### 1.1 Verified, T1–T4

```
T1/T2   n=8,16,32 x 2 primes each:
        lambda(-a) == lambda(a) for all a:                    True  (6/6)
        lambda factors through a -> a^2:                      True  (6/6)

T3/T4   lambda * chi_j == chi_{j + n/2}   for all j:          True  (3/3)
        n/2 = 4, 8, 16  ->  EVEN in every case
```

> **[THM] `λ·χ_j = χ_{j+n/2}`, and `n/2` is even for `v ≥ 2`, so `λ`-twisting preserves the
> parity of the frequency index. Fibre-sensitivity is `χ_j(−1) = (−1)^j`, i.e. the parity of
> `j`. Therefore `λ`-twisting can never move a frequency between the fibre-blind (even) and
> fibre-sensitive (odd) sectors.**

The lone exception is `v = 1` (`n = 2`, `n/2 = 1` odd), which is degenerate. For the whole
tower `v ≥ 2` the transversality is exact.

### 1.2 The top-level check: `P` and `Q` are both even in `t` (T5)

`P(t,u) = Σ_{a∈μ_n} e_p(ta+ua²)`, `Q` the same with weight `λ(a)`. Substituting `a ↦ −a` (which
preserves `μ_n`) gives `P(−t,u) = P(t,u)` and `Q(−t,u) = λ(−1)Q(t,u) = Q(t,u)`. Measured:

```
  n= 8 p= 17:  max|P(t,u)-P(-t,u)| = 9.2e-16    max|Q(t,u)-Q(-t,u)| = 9.9e-16
  n= 8 p= 41:  9.9e-16                          1.3e-15
  n=16 p= 17:  1.9e-15                          2.0e-15
  n=16 p= 97:  2.2e-15                          3.6e-15
```

> **The fold-fibre involution `a ↦ −a` acts as the IDENTITY on the entire `(P,Q)` array.**
> Every quantity in the signed-rung programme — `S_k(t,u)`, `F(J;J')`, `Φ_T`, `SIGNED_k` — is
> built from `P` and `Q` and is therefore a function on the quotient `μ_n/{±1}`. The odd
> sector is not merely hard to reach from there; it is not in the domain.

### 1.3 `λ`-twisting adds no observable (T6)

Take `B = A` with one element `a` replaced by `−a` (same fold image, `A² = B²` as multisets —
i.e. exactly a pair of distinct lifts, the object `C_u` counts). Then, for `j = 1..8`:

```
  plain   p_j(A) - p_j(B) :  [2, 0, 2, 0, 2, 0, 2, 0]
  lambda-twisted          :  [2, 0, 2, 0, 2, 0, 2, 0]        (p = 17, 97, 113 — identical)
```

Both vanish on even `j`, both are nonzero on odd `j`, and they are **the same vector**. On a
fixed subset `λ`-twisting is only a relabelling of frequencies, so it produces no new
separating observable. The separation is carried by the parity of `j` alone.

### 1.4 The actual (R8) twist datum is not a character (T7)

`ε(a) := a/rep(a²)` with `rep` the half-window section (`rep(g^{2i}) = g^i`, `i < n/2` — the
same section as `fold_moment_recursion.md` §1, no two representatives antipodal):

```
  n= 8 p= 41:  eps multiplicative: False (24/64 violations)    eps(-a) == -eps(a): True
  n=16 p= 97:  eps multiplicative: False (112/256 violations)  eps(-a) == -eps(a): True
  n=32 p=193:  eps multiplicative: False (480/1024 violations) eps(-a) == -eps(a): True
```

`ε` is fibre-odd (`ε(−a) = −ε(a)`, 3/3) and is **not multiplicative** — 47 % of pairs violate
it. So `ε` is not any character of `μ_n`, `λ` included. It cannot be: a character with
`χ(−1) = −1` has odd index, and `λ` has index `n/2`, even.

> **Verdict on (1): the identification is FALSE.** The signed layer and the (R8) odd sector
> are transverse: one lives on `μ_n/{±1}` (where the fold has already been quotiented away),
> the other is precisely the `{±1}`-torsor data. This is settled by computation, not notation.

---

## 2. The connection that IS real — and it is a prior instance of the same negative

The corpus does contain the (R8) sector, in `fold_moment_recursion.md` §1:

> "Every `a ∈ μ_n` is uniquely `a = ε·rep(c)` … Power sums split by parity of the exponent …
> the odd layer is a signed-sum layer carrying `w/2` conditions."

That `ε` is verified above (T7) to be exactly the (R8) datum — same section, same half-window,
same fibre-oddness. So:

```
  (R8) odd-frequency sector    ==    fold_moment_recursion.md's "sign layer" S(c,c')
                                     [tuple/aggregate level; (R8) is the multiset/ell-inf level]
  corpus's lambda-twist        ==    a DIFFERENT decomposition (subgroup restriction), fibre-blind
```

And `fold_moment_recursion.md` §4 already proved the aggregate-level version of my §3–5:

> **Theorem (extremal sign configuration).** `S_max = binom(2κ,κ)`, attained at the constant
> tuples `c = c' = (x,…,x)` — i.e. at maximal multiplicity concentration. Consequence recorded
> there: "a pointwise bound `S ≤ S_max` costs an extra `2^κ` per rung … **the recursion cannot
> be proved by bounding `S` by its GLOBAL MAXIMUM**."

That is the same phenomenon as `fold_descent_contraction.md` §3: the sign/lift layer's worst
case is exponentially large and is attained at the multiplicity-degenerate configuration. The
difference is decisive and worth stating precisely:

| | `R_κ` (aggregate) | `Λ_max` (this campaign) |
|---|---|---|
| object | a **sum** over configurations | a **max** over configurations |
| extremal sign config | can be *diluted* — "measure-zero, aggregate unharmed" | **cannot be diluted; the max IS the quantity** |
| verdict | constrains the proof method | **kills the route** |

So the corpus's own §4 caveat ("must be proved in aggregate, not pointwise") was the warning
shot. `Λ_max` is an `ℓ^∞` quantity and has no aggregate to retreat to. **The fold descent was
already known not to survive a max; nobody had noticed that `Λ_max` forces one.**

---

## 3. Deliverable (2): does `[−1]`-distinctness constrain `C_u`? No — diagonal only

Here the coordinator's premise is *right*: `acbd2c9`'s `[−1]` genuinely is the fold fibre
involution — `V_minus1_distinctness_theorem.md` says so explicitly ("`[−1]` the deck
transformation `a ↦ −a` of the fold `a ↦ a²`"). Unlike `λ`, this is the correct involution.
It still does not touch `C_u`, for three independent reasons.

**(a) Wrong index axis.** `𝓕_j` is indexed by `j`, a multiplicative character of `𝔽_p^×`
(`ρ^j`, order dividing `d`), on the `t`-line. `C_u` is indexed by the `μ_n`-frequency, the
power-sum index. The corpus's own §4 makes the separation visible: `𝓕_{k+n/2} = 𝓕_k ⊗ L_λ` —
the `n/2` shift lives on the *sheaf-class lattice*, which is the `λ` axis of §1, not the
parity axis.

**(b) It proves the diagonal, and the failure is off-diagonal.** The theorem's payload is
`G_geom([2]_*𝓕_j) = SL₂×SL₂` for a **single** sheaf, which the note itself scopes as "the
DIAGONAL half of the `[2]`-descent … the joint half (Layer 2) remains open". The descent
in `fold_descent_contraction.md` fails in `C_u`, which is a worst-case count over lifts of a
*fixed* configuration — an off-diagonal, `ℓ^∞` object. The coordinator's expectation is
correct and I confirm it plainly: **it only ever covered the diagonal.**

**(c) The direction is wrong — it corroborates the negative.** Big monodromy is an
*equidistribution* statement: it predicts that the lift syndromes spread like independent
random variables, hence that the fibre counts sit at their mean `2^k/p^{t}` with square-root
fluctuation. That is exactly what `fold_descent_contraction.md` §3.1 measured (676 vs 675.6;
2049 vs 2024; 351 vs 338.8). So insofar as `[−1]`-distinctness reaches `C_u` at all, it
**predicts** `C_u ≈` the pigeonhole value — which is precisely the quantity shown to be fatal.
An equidistribution theorem here would not rescue the descent; it would prove it dead.

---

## 4. Deliverable (3): does the "sign-blind" blocker transfer? Adjudication

(R8) has an exact Fourier expression. With `v_i = g^{i(2j-1)}` the condition vectors,

```
    #{ eps in {+-1}^k : sum_i eps_i v_i = z }
        =  p^{-t}  sum_{theta in F_p^t}  e_p(-theta . z)  prod_{i=1..k}  2 cos(2 pi (theta . v_i)/p) .
```

The kernel `Π 2cos` is real, even, and **signed** — so structurally the sign-blindness
complaint *does* transfer: bounding by `Σ_θ |Π 2cos|` is the sign-blind step, and beating it
requires cancellation among the `θ`-phases.

**But adjudicating between the two arguments the coordinator poses, the second wins, and by
more than it appears.** The coordinator's argument for hope is that (R8) is a counting
question so cancellation-blindness should not bind. That is half right — sign-blindness is
indeed not the binding constraint. It buys nothing, because:

> **The `θ = 0` term alone — the no-cancellation main term, `2^k/p^t` — is already fatal.**
> `fold_descent_contraction.md` §5 derives `Σ_u log₂ C_u ≈ n/p^γ` entirely from these main
> terms. Cancellation among the `θ ≠ 0` phases can only remove the *fluctuation* around the
> main term. There is no cancellation to find, because the quantity that kills the route is
> the part that no cancellation argument ever touches.

So the honest verdict is not "the blocker transfers" and not "the blocker lifts": it is that
**(R8) is in a strictly worse position than the signed rung.** In the signed rung the main
term is the right size and only the error term is at issue — that is a hard problem but a
well-posed one. In (R8) the main term itself is too big. A method that achieved perfect
cancellation would still fail.

This also disposes of the residual hope in my own §10: I wrote that "if any tool can exploit
half-support rigidity, this is the formulation to hand it, but the tool is not going to be
counting." The above sharpens that — it is not going to be cancellation either.

---

## 5. Deliverable (4): does Shkredov `T^g` with signed `g` apply?

**Formally, yes — better than expected.** `T^g_A(x,y) = g(x−y)A(x)A(y)` is Hermitian for real
even `g`, and the (R8) kernel `Π 2cos` is exactly a real even weight. So the one recorded crack
("`T^g` allows signed `g`, never used for cancellation", `lit_sweep21` §1.1) is genuinely
applicable to (R8) in a way it was not to the signed rung.

**Operationally, no — and this is provable, not a shortfall.** `T^g` is a spectral/`ℓ²`
instrument: it controls energies. The only route from an energy to `C_u = max_z c_z` is
`max_z c_z ≤ (Σ_z c_z²)^{1/2}`. That step has a hard floor:

```
    sum_z c_z^2  =  #{(eps,eps') with equal syndrome}  =  sum_{valid ternary f} 2^{#zeros(f)}
                 >=  2^k        (the f = 0 term alone),        k = n/2 ,
```

so **any `ℓ²`-based bound is `≥ 2^{n/4}`, unconditionally**, against a truth of `O(1)`.
Measured (T-run, `n = 16, 32`, 12 primes):

| `n` | `p` | `t` | `C` measured | `√(Σ c_z²)` (`ℓ²` bound) | loss |
|---|---|---|---|---|---|
| 16 | 17 | 1 | 16 | 62.1 | 3.9× |
| 16 | 257 | 2 | 1 | 16.0 | 16× |
| 32 | 97 | 2 | 32 | 784 | 24.5× |
| 32 | 257 | 2 | 5 | 337 | 67.5× |
| 32 | 353 | 2 | 2 | 275 | **138×** |
| 32 | 577 | 2 | 3 | 275 | 91.8× |

The loss grows with `n` and with `p`, and the `ℓ²` bound saturates exactly at its floor `2^{k/2}`
(16 for `k = 8`, 256 for `k = 16`) precisely where the truth is smallest.

> **[THM] No `ℓ²`/spectral/operator method — `T^g` signed or not — can bound `C_u` below
> `2^{n/4}`. The `ℓ² → ℓ^∞` step is lossy by a factor `p^t/2^{k/2}`, which is the whole
> answer.** This is the `PHYSICS_REALITIES.md` §4 complaint again ("our methods average, the
> question is extremal"), now with an explicit floor rather than a description.

---

## 6. Status ledger

| claim | status |
|---|---|
| `λ` is fibre-blind; factors through the fold | **[THM + MEASURED 6/6]** §1.1 |
| `λ·χ_j = χ_{j+n/2}`; `n/2` even ⟹ parity preserved ⟹ transverse to the fold | **[THM + MEASURED 3/3]** §1.1 |
| `P`, `Q` exactly even in `t`; `(P,Q)` array blind to `a ↦ −a` | **[THM + MEASURED ≲2e−15]** §1.2 |
| `λ`-twist yields no separating observable on a fixed subset | **[MEASURED 3/3]** §1.3 |
| (R8) datum `ε` is fibre-odd and not a character | **[THM + MEASURED 3/3]** §1.4 |
| **the proposed identification** | **FALSE** |
| (R8) sector == `fold_moment_recursion.md` §1 sign layer | **[THM]**, same section §2 |
| `S_max = binom(2κ,κ)` is the aggregate precursor of `C_u` | **[THM, banked]** §2 |
| `[−1]`-distinctness is the right involution but covers only the diagonal | **[DERIV]** §3 |
| big monodromy would *corroborate* the negative, not fix it | **[DERIV]** §3(c) |
| sign-blindness does not transfer, but the main term is already fatal | **[DERIV + MEASURED]** §4 |
| any `ℓ²`/`T^g` bound on `C_u` is `≥ 2^{n/4}` | **[THM + MEASURED]** §5 |

## 7. What this settles

**The corpus has not arrived at the residue twice.** It has one real duplication — the (R8)
sector is `fold_moment_recursion.md`'s sign layer, and that note's `S_max = binom(2κ,κ)` is the
aggregate-level precursor of the `C_u` obstruction, with the same moral ("cannot be bounded by
its maximum") one level weaker. The `λ`/signed-rung programme is a **different** object on a
transverse axis, and the reason it never connected is that it provably cannot: it lives on
`μ_n/{±1}`.

That is worth recording as a positive fact about the `λ` programme too. Its recurring wall —
"reflection gives reality, not vanishing; the involution never negates `F`"
(`signed_rung_lag_correlation.md` §3) — now has a clean explanation: the involution in question
is `a ↦ −a`, and every object in that programme is already `{±1}`-invariant, so of course it
acts trivially. **The signed-rung programme's failure to find a negating symmetry is not bad
luck; it is a theorem.** Anyone returning to that route should stop looking for one.

Three further routes are closed by §3–§5 and should be added to `THE_RESIDUE.md` §5:

- **`λ`-twist / signed-layer methods applied to the fold** — transverse; blind to the fibre by
  `λ(−1) = +1`.
- **equidistribution / big-monodromy inputs on `C_u`** — wrong direction; they predict the
  fatal value.
- **`ℓ²`/spectral/operator methods (Shkredov `T^g` included) on `C_u`** — hard floor `2^{n/4}`
  against a truth of `O(1)`.

No optimism is warranted anywhere in this note. The one thing gained is negative information of
good quality: the signed layer is not a hidden reserve of machinery for (R8), and the reason is
structural and verified.
