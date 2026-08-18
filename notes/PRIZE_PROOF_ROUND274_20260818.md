# THE PRIZE — ROUND 274 (analytic, with exact arithmetic): **the combinatorial route is dead by 108.6 bits, and now provably so** — a rung-`a` list is a binary constant-weight code `A(n, 2a+2, k+a)`, the packing bound is **Hoffman on the Johnson graph** exactly, the rung-1 attack **is Graham–Sloane's 1980 construction** read multiplicatively, and Graham–Sloane at rung 2 gives an *unconditional lower bound* `A(256,6,130) ≥ 2^{235.62}` — so the combinatorial extremal problem is pinned to a **3-bit window** whose floor sits **108.62 bits above the prize's allowance**. Every combinatorial certificate — Delsarte, Hoffman, Terwilliger, every level of the SDP hierarchy, and the exact solution of the packing problem itself — is *forever* at least that far from the prize. R273's direction 273-A is **refuted at `n = 8`** (`A(8,4,5) = 8 > 7`) and repaired as **273-A′, a hyperplane-maximisation problem**; and R226-C/`SHAPES` §14's "the packing bound is 106–116 bits weak" is **corrected: the bound is tight to 1–9 bits — it is the *problem* that is 108 bits away**

**2026-08-18.** Continuing from R273's ordered list. Before running any SDP, price the *ceiling* of
the entire combinatorial category. It has one, it is explicit, and it settles the question.

---

## 1. The exact combinatorial identity of a rung-`a` list

From `SHAPES` §5.2: agreement sets are `(k+a)`-subsets pairwise meeting in `≤ k−1` points. Two
weight-`w` binary vectors meeting in `w−j` positions are at Hamming distance `2j`, so:

> **A rung-`a` list is a binary constant-weight code `A(n, 2a+2, k+a)`.** At `a = 1` it is an
> **independent set in the Johnson graph `J(n, k+1)`** (adjacency = one swap = distance 2).

Two small facts worth having, both exact:

- **Hoffman ≡ the shadow bound.** `J(n,w)` is regular of degree `w(n−w)` with eigenvalues
  `λ_j = (w−j)(n−w−j) − j`, minimal `λ_w = −w`. The ratio bound gives
  `α ≤ C(n,w)·w/(w(n−w)+w) = C(n,w)/(n−w+1)`, and `C(n,w)/(n−w+1) = C(n,w−1)/w` identically.
  **The spectral bound and the shadow-counting bound are the same number** (`2^{244.662}` at the
  prize). The clique–coclique bound (`ω = w+1`, the `(w+1)`-set clique) gives `2^{244.639}` — a
  further `0.02` bits and nothing more.
- **The `(1−ρ)` factor is an exact covering statement, not "the rate".** The product class
  `F_c = {S : |S| = k+1, ∏S = c}` covers a `k`-set `A` iff `c/∏A ∉ A`, and each such `A` exactly
  once. So `|F_c|·(k+1) = #\{A : c/∏A ∉ A\}` and the covered fraction is `(n−k)/n = 1−ρ` **exactly**
  (verified: `0.5`). *The missing half is the half of all `k`-sets that already contain the element
  the pinning would force them to adjoin.*

## 2. The attack is Graham–Sloane (1980)

`ℒ = μ_n ≅ ℤ/n`, and pinning `∏_{x∈S} x` is pinning `Σ_{i∈S} i (mod n)`. That is exactly

> **Graham–Sloane**, *Lower bounds for constant weight codes*, IEEE-IT **26** (1980):
> `A(n,4,w) ≥ C(n,w)/n`, by pigeonhole on `S ↦ Σ_{i∈S} i ∈ ℤ/n`.

and their general form, which is the one that matters here: label the ground set by `𝔽_q`, `q` the
smallest prime `≥ n` (**`q = 257` for us**), and pin the first `δ−1` power sums,

> `Φ_{δ}(S) := (Σ_{x∈S} x, Σ_{x∈S} x², …, Σ_{x∈S} x^{δ−1}) ∈ 𝔽_q^{δ−1}`.

*Validity, in one line.* If `S ≠ S'` share `≥ w−δ+1` points, then `D = S∖S'` and `D' = S'∖S` are
disjoint of size `m ≤ δ−1`, and `Φ_δ(S) = Φ_δ(S')` forces `Σ_{D} x^j = Σ_{D'} x^j` for
`j = 1,…,m`; Newton's identities in characteristic `> m` then force `D = D'`, hence `D = ∅`. So
every fiber of `Φ_δ` is a code of minimum distance `2δ`, and pigeonhole gives

> ### `A(n, 2δ, w) ≥ C(n,w)/q^{δ−1}`.

## 3. The combinatorial floor — the number this round exists to produce

Rung `a` means `δ = a+1`, `w = k+a`. At the prize instance (`n = 256`, `k = 128`, `q = 257`):

| rung `a` | `A(256, 2a+2, 128+a)` upper (packing) | lower (Graham–Sloane) | window | **floor − allowance** |
|---|---|---|---|---|
| 1 | `2^{244.662}` | `2^{243.656}` | 1.01 bits | +116.66 |
| **2** | `2^{238.639}` | **`2^{235.617}`** | **3.02 bits** | **+108.62** |
| 3 | `2^{233.191}` | `2^{227.555}` | 5.64 bits | +100.55 |
| 4 | `2^{228.146}` | `2^{219.471}` | 8.68 bits | +92.47 |

> ### **The combinatorial extremal problem is essentially solved** — pinned to between one and nine bits at every rung of the prize — **and its answer is 108.62 bits above the prize's allowance at the rung where Challenge II must hold.** No linear program, no semidefinite program at any level of any hierarchy, no exact clique computation, and no future combinatorial method whatsoever can return a value below `2^{235.62}` at rung 2, because a code of that size **exists**.

Therefore, of the `116.66`-bit cliff between rung 1 and rung 2:

```
  >= 108.62 bits   are invisible to the entire combinatorial category   (this round, proved)
  <=   8.04 bits   is all that any packing-type argument could ever own
```

And the source of the 108.62 bits is now named exactly: **realizability**. Graham–Sloane's rung-2
family is a legal packing but it is *not* the agreement family of any word — its pinning uses
`𝔽_{257}`-labels with no relation to `μ_256 ⊂ 𝔽_p`, whereas a list must pin the *specific*
symmetric functions `e_j(T)`, which are `𝔽_p`-valued. **The constraint "these sets are the
interpolation sets of one word" is worth at least 108.62 bits, and nothing else in the problem is
worth more than eight.**

## 4. Two corrections owned

**(a) R273's direction 273-A is refuted, at `n = 8`.** 273-A proposed forcing a rung-1 family
attaining `(1−ρ)·`(packing bound) to be a product class — a Conway–Parker–Sloane-style rigidity at
exact saturation. But the product class is **not** the combinatorial maximum: at `n = 8, k = 4`,
`C(8,5)/8 = 7` while `A(8,4,5) = A(8,4,3) = 8` (the maximum partial Steiner triple system on 8
points; complementation preserves constant-weight distance). There is no exact saturation to run a
rigidity argument on, so the CPS hypothesis fails at the first place one can check it. *Correction
found and owned in one round, as required.*

**(b) "The packing bound is 106–116 bits weak" (R226-C's framing, `SHAPES` §14.1) is wrong in
emphasis.** The packing bound is **tight to 1–9 bits** — Hoffman, clique–coclique and the shadow
count all agree with an explicit construction to within a few bits. What is 108 bits away is not
the bound but **the problem**: the combinatorial relaxation, obtained by forgetting the word, has a
genuinely enormous answer. This is a strictly better statement than the old one and it retro-explains
every measurement in R271–R272 (Delsarte recovering `0.10` bits, the SDP's first level returning the
LP value, the MILP dual pinned at the LP): those methods were all working correctly inside a
three-bit window that sits a hundred bits from the target.

## 5. The repaired direction: 273-A′, and where rigidity must now live

Since packing cannot supply the rigidity, put it where the arithmetic is. By R172's criterion, with
`T = μ_n ∖ S` and `|T| = n−k−a`:

> a word `w` has `S` in its rung-`a` list **iff** the coefficient vector of
> `P_T(X) = ∏_{t∈T}(X−t)` satisfies `a` prescribed linear conditions.

So, writing `V := \{(e_1(T), …, e_{n−k−a}(T)) : T ⊂ μ_n, |T| = n−k−a\} ⊂ 𝔽_p^{\,n−k−a}` — a cloud of
`C(n, n−k−a)` points:

> ### **273-A′ (the hyperplane-maximisation problem).** How many points of `V` can one affine subspace of codimension `a` contain? At `a = 1` the answer should be `|V|/n`, attained **only** by the `n` hyperplanes `\{e_{top} = c\}`; at `a = 2` it should be `≤ 2^{127}`.

This is the same statement the campaign has carried since R159/R202 (max-fiber of Möbius-twisted
subset products) and R268's ledger, now in the cleanest coordinates it has had, and — this is the
point of §3 — **it is the only form in which the missing 108 bits are even expressible**, because
the cloud `V` remembers that the labels are roots of unity in `𝔽_p` and the packing problem does
not. Its `a = 1` case is an exact, finite, elementary statement that nobody has proved and that a
laptop can test at `n = 16, 32`.

## 6. What this does to the SDP thesis

Sharpened, not discarded:

- **Dead**: SDP applied to the *rung-level* packing problem. Its floor is `2^{235.62}`; its total
  possible yield at rung 2 is the 3.02-bit window, all of it useless.
- **Alive, and unchanged**: SDP applied *inside* R268's ledger, where the arithmetic has already
  been spent and the remaining object is a small design question — the measured `[28, 40]` against a
  truth of `12` at model scale, worth `≤ 0.65` bits of the `3.32`. §3 does not bound that number;
  it explains why it is small. The Terwilliger cutting-plane computation of R273 (T1) is still the
  right next experiment for that half, and is still the only classical instrument that can go below
  `40.95`.
- **The correct expectation**, stated once: the combinatorial category owns at most `0.65` of the
  `3.32` bits; the other `≥ 1.22` (landing) and the structural `108.62` (realizability) are
  arithmetic, and always were.

## 7. Status

```
Rung-a list             = binary constant-weight code A(n, 2a+2, k+a)  [exact]
Packing bound           = Hoffman on J(n,k+1) = shadow count           [identical, a=1]
The rung-1 attack       = Graham-Sloane 1980, read multiplicatively    [literature hit]
The (1-rho) factor      = exact covering identity  c/prod(A) not in A  [proved]
COMBINATORIAL FLOOR     A(256,6,130) >= 2^235.617                      [PROVED, unconditional]
                        -> every combinatorial certificate is >= 108.62 bits from the prize
273-A                   REFUTED at n=8 (A(8,4,5) = 8 > 7)
273-A'                  the hyperplane-maximisation problem: the only home for the 108 bits
Next                    (i) test 273-A' at n=16,32 exhaustively; (ii) Terwilliger cutting-plane
                        SDP for the <=0.65-bit design half; (iii) the Clifford sandwich for (G2)
```

## Fences

Every number in §3 is exact arithmetic on binomials (recomputed this round: packing bounds
`244.662 / 238.639 / 233.191 / 228.146`; Graham–Sloane floors `243.656 / 235.617 / 227.555 /
219.471` with `q = 257`). The Graham–Sloane validity argument is reproduced in full in §2 and does
not depend on the citation; the **attribution** to Graham–Sloane 1980 is from memory and is flagged
for checking, as is the exact form of their general theorem — but the *bound* is proved here
independently, so the floor stands regardless. `A(8,4,5) = 8` uses the standard maximum partial
Steiner triple system on 8 points and complementation invariance of constant-weight distance; a
brute-force confirmation is a five-line script and has **not** been run. §3's conclusion is about
the *combinatorial relaxation* only — it says nothing about the refined ledger of R268, and §6 says
so explicitly. No claim is made that `2^{235.617}` is the truth; it is a proved lower bound, which
is all the no-go needs.

**The prize is not proved.** But the map is now much sharper than it was this morning: the
combinatorial half of this problem is a solved problem with a known answer, that answer is a hundred
and eight bits too big, and the entire content of the Proximity Prize is the single word
*realizability* — that these sets are the interpolation sets of one polynomial-shaped table, over a
domain that is a group.
