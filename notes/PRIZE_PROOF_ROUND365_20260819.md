# THE PRIZE — ROUND 365 (derived, then measured): **the fibre degeneracy is the crystal's own kissing pair, and MCA is the list challenge with one condition traded for one coordinate** — **(365-A, proved)** for the antipodal pencil the `γ`-map *is* a subset sum of the **half domain**: `T = \{\pm x_1,…,\pm x_{m/2}\}` gives `e_2(T) = -\sum x_i^2`, so `\;Φ(T) = \sum_{a∈A}a\;` over an `(m/2)`-subset `A ⊂ μ_{n/2}` — and two subsets share a sum **iff** their symmetric difference splits into antipodal pairs on each side (the `2`-power cyclotomic basis, R281-A), so the image is indexed by the **pair-free core**, a ternary word: `\;\#\text{bad }γ = \sum_{s\,≡\,m/2\,(2)}\binom{n/4}{s}2^s = \dfrac{3^{\,n/4}-1}{2}\;` — **a closed form**, exact whenever every odd prime `q \mid n/2` exceeds `m/2` (**always, for `n` a two-power**), verified `11/11` (`7` exact, and all `4` failures predicted by that criterion); **(365-B, what makes `D` big)** each antipodal pair has **four** states in the packing (`neither, +x, -x, both`) but only **three** in the shadow, because **`both` and `neither` have the same sum, `0`** — the crystal's defining involution `x + (-x) = 0` is *invisible to the challenge* — hence `\;D = \binom{2P}{P-1}\big/\tfrac{3^P-1}2 \;≈\; \tfrac{2}{\sqrt{πP}}\bigl(\tfrac43\bigr)^{P},\ P = n/4`: **`D` is exponential in `n`**, `1.40, 1.74, 2.75, 3.49, 7.30, 12.1` at `P = 4,5,7,8,11,13` and `2^{23.71}` at the prize; **(365-C, the prize)** therefore the antipodal pencil's MCA error at the answer point is `\;\varepsilon_{\rm mca} = \tfrac{(3^{64}-1)/2}{p} = 2^{-154.56}\;` against an allowance of `2^{-128}` — **safe by `26.6` bits, not `2.85`**: the campaign has been pricing the MCA side with the *crystal count* `2^{124.15}`, which overstates it by exactly `D = 2^{23.7}`; **(365-D, why MCA sits one level below list — a genuine sphere relationship)** the two challenges are the **fibre** and the **image of one and the same map**: for the word `x^{s_0}` at rung `a` the list needs `e_1 = ⋯ = e_a = 0`, while the pencil's second word `x^{s_0-a}` **absorbs the last condition into `γ`**, so MCA reads the *values* of `e_a` exactly where list counts its *zeros* — `\;\text{list} = |Φ^{-1}(0)|,\quad \text{MCA} = |Φ(ℱ)|,\quad |ℱ| = \sum_{\text{fibres}}\;` — which is why they share an answer point (R331's "coincidence" is not one), and why the MCA level is `\log_2 D = (n/4)\log_2\tfrac43` **below** the list level; **(365-E, measured)** the parity test of that picture passes `5/5`: `0` lies in the image iff `m/2` is even (or an odd prime divides `n`), so **at the prize the rung-2 list fibre is empty while the rung-2 MCA image is `2^{100.4}`**; **(365-F)** the *middle* pencil's degeneracy is a different animal — antipodal swaps explain `1.9\%, 0.9\%, 0.2\%` of its collisions at `n = 12,16,20`; its map factors through the **Chebyshev/Joukowski quotient** (`Φ = 1 + e_2(s)` at `m = 6`, `s_u = u + c/u`), so its collisions are *multiplicative* coincidences one rung down, and its `D` stays small (`2.5`–`4.8`)

**2026-08-19.** Derived first, then measured. Script:
`experiments/gamma_fibre_mechanism_20260819.py`. Answers "what is `D`, what makes it big" and
"why does MCA live a level below list decoding". Continues R364.

---

## 1. 365-A — the antipodal pencil's image, in closed form [proved]

By R364-A the antipodal pencil (`j = 1`) has family `ℱ_1 = \{T : e_1(T) = 0\}` and
`Φ(T) = -e_2(T)`. On an antipodal `T = \{\pm x_1,…,\pm x_{m/2}\}` the cross terms cancel in pairs
and each pair contributes `-x_i^2`, so

> ### `\;Φ(T) = \sum_{i} x_i^2 = \sum_{a ∈ A} a,\qquad A ⊂ μ_{n/2},\ |A| = m/2.`

**The `γ`-image of the crystal is the subset-sum image of the half domain.** Now let
`n/2 = 2^{k}`. In `ℤ[ζ_{2^k}]` the classes `1,ζ,…,ζ^{2^{k-1}-1}` are a `ℤ`-basis and
`ζ^{2^{k-1}+i} = -ζ^i`, so `\sum_u c_u u = 0` with `c_u ∈ ℤ` **iff** `c_u = c_{-u}` for all `u`.
Applied to `c = 1_{A\setminus B} - 1_{B\setminus A}`:

> ### `\;\sum A = \sum B \iff A\setminus B \text{ and } B\setminus A \text{ are each unions of antipodal pairs.}`

Hence the sum depends only on the **pair-free core** `F` (delete every antipodal pair from `A`),
distinct cores give distinct sums, and every core of the right size and parity is realised:

> ### `\;\#\text{bad }γ \;=\; \sum_{s\,≡\,m/2\ (2)}\binom{P}{s}2^{s} \;=\; \frac{3^{P}-1}{2},\qquad P = \frac n4 .`

*(the parity halves `\sum_s\binom Ps2^s = 3^P`.)* The image **is** the ternary cube
`\{-1,0,+1\}^{P}`, one half of it — the object R335/R336 kept calling "the ternary points".

**Measured, `p ≈ 10^9`, exhaustive:**

| `n` | 12 | 16 | 20 | **24** | 28 | 32 | **36** | **40** | 44 | **48** | 52 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| distinct sums | 13 | 40 | 121 | 289 | 1093 | 3280 | 5995 | 28321 | 88573 | 119953 | 797161 |
| `(3^{n/4}-1)/2` | 13 | 40 | 121 | *364* | 1093 | 3280 | *9841* | *29524* | 88573 | *265720* | 797161 |
| exact? | ✓ | ✓ | ✓ | ✗ `3` | ✓ | ✓ | ✗ `3` | ✗ `5` | ✓ | ✗ `3` | ✓ |

Every failure is predicted: the formula is exact iff no odd prime `q \mid n/2` satisfies `q ≤ m/2`
(a `μ_q`-coset is then a *second* species of vanishing sum, small enough to fit inside `A`).
**For `n` a two-power there are no odd primes at all**, so the closed form is exact at the prize.

## 2. 365-B — what makes `D` big: `both` and `neither` have the same sum

Each of the `P = n/4` antipodal pairs of `μ_{n/2}` is in one of **four** states inside `A` —
`neither, +x, -x, both` — and contributes to the sum `0, +x, -x, 0`. **Two of the four states are
indistinguishable to `Φ`.** So

> ### `\;D \;=\; \frac{\binom{2P}{P-1}}{(3^P-1)/2} \;≈\; \frac{2}{\sqrt{πP}}\Bigl(\frac43\Bigr)^{P}\;` — **exponential in `n`, at rate `\tfrac14\log_2\tfrac43 = 0.104` bits per unit of `n`.**

| `P = n/4` | 4 | 5 | 7 | 8 | 11 | 13 | **64 (prize)** |
|---|---|---|---|---|---|---|---|
| `D` | 1.40 | 1.74 | 2.75 | 3.49 | 7.30 | 12.1 | `2^{23.71}` |

(the asymptotic gives `2^{23.74}` against the exact `2^{23.71}`). Note what this says: **the very
kissing pair that defines the crystal — R287's first shell, the free torsion orbit — is the kernel
of the shadow.** Growing the crystal grows `D`; the packing gains a factor `4` per pair and the
challenge only `3`. `D` is not noise and it is not a mod-`p` accident: the collisions are exact
identities in `ℤ[ζ_n]` (confirmed by the `p`-independence of R364-F at `10^6` vs `10^9`).

## 3. 365-C — the prize numbers

```
antipodal pencil, n = 256, |T| = 126, rung a = 2, delta* = 126/256
   family  (the crystal, R125)   C(128,63)            = 2^124.15     <- what the campaign priced
   IMAGE   (bad gamma, Def 4.3)  (3^64 - 1)/2         = 2^100.44     <- what T4 actually bounds
   D       family / image        (4/3)^64 / sqrt(64pi)= 2^ 23.71
   eps_mca image / p                                  = 2^-154.56
   allowance eps*                                     = 2^-128       => SAFE BY 26.6 BITS
```

The `2.85`-bit margin the campaign has quoted since round 111 is the margin of the **wrong
object**. For this pencil the true margin is `26.6` bits, and it is a *closed form*, not an
estimate. What remains of T4 is the maximum over the *other* pencils (365-F, and R361-D's general
Wronskian family) — the antipodal one is settled.

## 4. 365-D — why MCA lives one level below list [the relationship]

Fix the word `x^{s_0}` and rung `a = s_0 - k`.

* **List.** A codeword agrees with `x^{s_0}` on `S` (`|S| = s_0`) iff the interpolant
  `x^{s_0} - V_S(x)` has degree `< k`, i.e. iff `e_1(S) = ⋯ = e_a(S) = 0`. The list size is the
  number of such `S`.
* **MCA.** Take the pencil `(x^{s_0},\,x^{s_0-a})`. Its second word has degree `s_0-a = k`, so it
  is *not* a codeword (the mutual clause is automatic, R361-A) and its coefficient sits exactly on
  the last condition. That condition is no longer a constraint — it is **absorbed into `γ`**:
  `γ = (-1)^ae_a(S)`. The bad set is the number of *values* `e_a` takes on `\{e_1=⋯=e_{a-1}=0\}`.

> ### **One map, two invariants.** With `ℱ = \{e_1=⋯=e_{a-1}=0\}` and `Φ = \pm e_a`:
> ### `\;\text{list} = \bigl|Φ^{-1}(0)\bigr|,\qquad \text{MCA} = \bigl|Φ(ℱ)\bigr|,\qquad |ℱ| = \sum_{\text{fibres}}\bigl|\text{fibre}\bigr| .`
> ### List counts **one fibre**; MCA counts **the fibres**. That is the whole difference, and it is why the two challenges share an answer point — R331's "the answers coincide at `126/256`" is not a coincidence but the fibre and the image of the same map.

**Is it a new sphere relationship? Yes, and it is explicit.** The list spheres are the agreement
sets downstairs — Hamming balls in `μ_n`, packed by the crystal, kissing at antipodal pairs
(R287). The MCA spheres are torsion cosets `μ_{n/g}` upstairs in `𝔽_p^×` (R364-B). The map from
one level to the other is the address map, and **its kernel is precisely the crystal's kissing
pair**. So:

```
        LIST   level      packing of agreement sets in mu_n          4 states / pair
                 |           quotient by the kissing involution  x + (-x) = 0
                 v           (the "both = neither" collapse)
        MCA    level      ternary cube {-1,0,+1}^{n/4} in F_p^*      3 states / pair
        ratio  D = (4/3)^{n/4} / sqrt(pi n/4)  =  2^23.7 at the prize
```

The list level is *above*: it sees the pair. The MCA level is *below*: the pair is invisible to it.
`\log_2 D` is exactly the height of the step, and it is `(n/4)\log_2(4/3)` — the entropy the
crystal spends on a distinction the challenge cannot read.

## 5. 365-E — the parity test of the picture (`5/5`)

If `Φ` is a subset sum indexed by pair-free cores, then `0` is attained **iff** a core of size `0`
is admissible, i.e. iff `m/2` is even (or a `μ_q`-coset supplies a second species):

| `n` | 12 | 16 | 20 | 24 | 28 |
|---|---|---|---|---|---|
| `m/2` | 2 | 3 | 4 | 5 | 6 |
| predicted `0 ∈` image | ✓ | ✗ | ✓ | ✗ *(but `3\mid24`)* | ✓ |
| measured | ✓ | ✗ | ✓ | ✓ (`μ_3`) | ✓ |

**At the prize `m/2 = 63` is odd and `256` has no odd prime divisor**, so `0` is *not* attained:
the rung-2 list fibre is **empty** while the rung-2 MCA image is `2^{100.4}`. This is R361-C's
parity remark ("a zero-sum `65`-subset of `μ_{128}` cannot exist") arriving from the other side,
and it is the sharpest available statement of the level separation: at the prize's own point the
upper level is empty and the lower level is not.

## 6. 365-F — the middle pencil's degeneracy is a different mechanism

Testing every colliding pair in the middle family for "symmetric difference = antipodal pairs":

| `n` | 12 | 16 | 20 |
|---|---|---|---|
| colliding pairs | 159 | 8804 | 415890 |
| explained by antipodal swaps | 1.9 % | 0.9 % | 0.2 % |

So `D_{\rm mid}` is **not** the kissing pair. Its source is one rung down: a reflection-symmetric
`T` has `E(T,x) = (1-cx^2)\prod_{u∈U}(1 - s_ux + cx^2)` with `s_u = u + c/u` the Joukowski
coordinate, and at `m = 6` this gives `Φ = 1 + s_1s_2 = 1 + e_2(s)` — a **product**, not a sum.
Middle collisions are therefore *multiplicative* coincidences among Chebyshev coordinates in the
degree-2 quotient (R170/R174), and empirically `D_{\rm mid}` stays in `2.5`–`4.8` where
`D_{\rm anti}` is exponential. **Different level, different arithmetic** — and it is why the
middle pencil is the one still open.

## 7. Status

```
365-A  PROVED + verified 11/11: antipodal pencil's bad set = subset sums of mu_{n/2}
       = half the ternary cube {-1,0,+1}^{n/4};  #bad gamma = (3^{n/4} - 1)/2 exactly
       whenever no odd prime q | n/2 has q <= m/2 (always for n a two-power).
365-B  D = (4/3)^{n/4}/sqrt(pi n/4) -- EXPONENTIAL, because "both" and "neither" have the
       same sum.  The crystal's kissing involution is the kernel of the shadow.
365-C  PRIZE: antipodal eps_mca = 2^-154.56 vs allowance 2^-128 -- safe by 26.6 bits, in
       closed form.  The campaign's 2.85-bit margin priced the family, not the image.
365-D  list = |Phi^{-1}(0)|, MCA = |Phi(F)| for ONE map: the pencil's second word absorbs
       the last vanishing condition into gamma.  MCA sits log2 D = (n/4)log2(4/3) below
       list; the shared answer point is structural, not a coincidence.
365-E  Parity test 5/5.  At the prize the rung-2 list fibre is EMPTY, the MCA image is not.
365-F  The middle pencil's D is Chebyshev/Joukowski (multiplicative), not antipodal:
       antipodal swaps explain <2% of its collisions.  It stays small (2.5-4.8).
OPEN   the middle pencil's image at n = 256 (T4-b generalised, R364-G); general pencils
       (R361-D); and the standing (H)/287-B, T3, T5, PrizeFieldInhabited, O1, O2.
```

## Fences

365-A's classification of vanishing sums is the standard `2`-power cyclotomic basis argument,
written out in full above; it is exact for `n` a two-power and **fails** for other `n` exactly as
the table records. The identification `Φ = \sum_{a∈A}a` holds on the *antipodal* part of `ℱ_1`;
where `ℱ_1` is strictly larger than the crystal (`n = 24, 36, 48`: `μ_3`-species) the closed form
is an over- or under-count, and at `n = 256` the identification depends on **O1**
(`R125FamilyCount`, `ℱ_1 = ` the crystal), which is *checked* at `n = 12,16,20,28` (R364-F) and
**not proved**. 365-C is therefore conditional on O1 — but note it is conditional in the *safe*
direction only if O1 is an equality; a larger `ℱ_1` would add species whose sums are not covered
by the ternary count. 365-D's "one map, two invariants" is exact for *monomial* words and pencils
at any rung; general pencils reduce to R361-D's Wronskian locus and are **not** covered. 365-F is
three orders and a single symbolic computation at `m = 6`; the Joukowski expansion is proved, the
smallness of `D_{\rm mid}` is measured only.

**The prize is not proved.** But the MCA side of the ledger has moved: the antipodal pencil's
error is now a closed form, `(3^{64}-1)/2` bad challenges out of `p`, safe by `26.6` bits — and
the reason the campaign mis-priced it for two hundred rounds is that it counted the packing where
the challenge only sees the packing's shadow, one level down, with the kissing pair divided out.
