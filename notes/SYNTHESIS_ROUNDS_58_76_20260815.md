# SYNTHESIS — Rounds 58–76: five theorems, six self-corrections, and where the proof has to come from
**Written to hand over.** Read this, then `LANDING.md`, then the round notes. The two earlier
syntheses cover Rounds 30–44 and 45–57.

> **The arc's net effect: five theorems, every one of them a CLOSURE; six self-corrections,
> including a retraction of two whole rounds; and one localisation that says where a proof must
> come from.**
>
> **The headline.** `RS[μ_n,k]` is *exactly* `(RS[μ_{n/2},k/2])^{≡2}` — the fold is a bijection
> (verified 240/240). LANDING Thm 4.7 says **interleaving is free for `ε_mca`**. And the two metrics
> differ by a factor bounded in `[1,2]` (measured). **Therefore every factor of two in this
> problem — Johnson versus capacity, [GCXK25]'s `δ ↦ 1−√(1−δ)`, R61's `α → α²`, the `2δ` in the
> de Bruijn–Erdős dichotomy — is one and the same metric distortion, and it is *not* the
> interleaving.** That is the object to attack.

---

## 1. Theorems proved

| id | statement | round | verification |
|---|---|---|---|
| **R-M** | the symmetry-extended Maxwell rule for band-vanishing configurations: `mult_j(f) − mult_j(ss) = s/m − N_m(j) − N_m(−j)`; **proves** R57's rigidity law per irrep | R58 | 81 cells, 0 failures per irrep |
| **R-T** | the complete metric/tensegrity SDP for the list has dual value **exactly the Johnson bound** | R59 | closed form; 99/100 vs numerical cone search; threshold to 12 dp |
| **R-K** | the `K`-tuple (binomial-moment) threshold is **`1−√((k−1)/n)` for every `K`** — the `K`-dependence cancels | R67 | 12 dp at `K = 2, 3, 10⁶`, four rates |
| **R-I** | Shannon entropy carries **no** information about min-entropy (`H ≥ M/2`, `H_∞ = 1`), so no Shannon inequality reaches `max_f\|Λ\|` | R71 | proved; explicit family |
| **R-A** | `ε_mca` is **exactly alphabet-invariant** (LANDING Thm 4.7) while every information-theoretic radius rises to capacity — so **no entropy quantity can be the mechanism of an MCA bound** | R76 | Elias vs `t`, computed to capacity |

**Plus identifications that are exact and reusable:**

- **The information-theoretic bound is Maxwell's rule in field-units** (R59): pricing an error as
  (a position from `n`, a nonzero value from `q−1`) gives `dof_q/n = H_q(δ)` *identically*, so the
  isostatic point **is** the Elias radius. Unique decoding is the same count with positions priced
  at 1.
- **Gaussian energies = MDS = `k`-wise independence** (R61): `E_c[C(A(c),j)] = C(n,j)q^{−j}` exactly
  for `j ≤ k`, breaking at `k+1` (20/20). And its ceiling is `δ = O(1/n)` — **gaussianity is the MDS
  content and it is already spent.**
- **The fold ladder** (R61): surviving `t` folds ⟺ `δ ≤ 1−ρ^{1/t}`; `t = 1,2,3` reproduce capacity,
  Johnson and the published `1−ρ^{1/3}` **exactly at all four rates**. The moment ladder, the fold
  tower and LANDING §4's table are one parameter.
- **The crystal is the fold's fixed point** (R61): `α → α` for cosets, `α → α²` for everything else.
- **The elementary cellular automaton is Rule 60** (R63): `1_{μ_d} = (1+x)^{n−n/d}`, a row of
  Pascal mod 2, weight `2^{s₂(t)} = d` by Kummer (27/27); Rule 90 is the fold.
- **The band = quadrature + rounding** (R66): `d₀ = (w+1)` rounded up to a divisor of `n`, and the
  open residue is **exactly** the rounding gap `w+2 ≤ s ≤ d₀−1`.
- **Block-freeness is fold survival** (R73): `fold^j(S)` = the full `μ_{2^j}`-cosets in `S` (2400/2400).
- **The PTE bound is characteristic-free** (R74): `a ≤ w ⟹ A = B` over any field of char `> w`.

## 2. Self-corrections — six, and the pattern is the lesson

1. **R58 §5's novelty claim withdrawn** (R59 §8): the `C_g` family is the corpus's `G_E` class.
2. **R59 §3 re-scoped** (R60 §5): two quenched/annealed pairs exist and point opposite ways.
3. **R59 §8's blanket "no `δ*` moves" softened** (R60 §4): unadjudicated at three rates.
4. **R63 §3's `d_min = d₀` guess refuted** by its own computation; correct law recorded.
5. **R72's atom conjecture recorded as UNTESTED** — no atom exists at enumerable parameters.
6. **R73 §2/§5 and R74 §3/§4 RETRACTED** (R75): `m = k+q` sits **above** the Elias radius, so the
   whole ledger was attack-side and was read as safety.

**The pattern**: four of the six came from composing corpus formulas whose definitions were only
available as one-line ledger entries. **That is now a procedural rule** (§5).

## 3. What is closed, and why the wall is at `1−√ρ`

| route | verdict | the number |
|---|---|---|
| metric / Euclidean / tensegrity SDP | **closed** | dual value **is** `1−√ρ` (R-T) |
| `K`-tuple moments, every `K` | **closed** | threshold **is** `1−√ρ` (R-K) |
| list ⟹ MCA ([GCXK25]) | **closed** | `1−√(1−(1−ρ)) = 1−√ρ`: the loss maps capacity **onto** Johnson |
| Shannon inequalities | **closed** | `H` does not constrain `H_∞` (R-I) |
| entropy mechanisms for MCA | **closed** | `ε_mca` alphabet-invariant (R-A) |
| character sums | gated | **108 bits** short |
| heights / char-0 transfer | gated | **43 000×** short |
| automata / transfer matrix | gated | **1000 bits** over; the one calibrated automaton (Rule 60) is blind |
| the domain's own dynamics | closed | nilpotent; centre-column linear complexity **1** vs Rule 30's 33 |
| spin glass / replica | closed | no coupling distribution to interpolate in |
| crystallography | closed 3× | R43, R49, R56 |

> **Johnson is not one obstruction met repeatedly.** It is the common value of three independent
> optimisations — an SDP dual, a moment threshold, and a reduction's loss — and that is now proved.

## 4. The localisation: the fold is interleaving plus a metric distortion

New, and the reason to write this synthesis now.

- `c(x) = c₀(x²) + x·c₁(x²)` with `deg c₀, c₁ < k/2` on `μ_{n/2}` — **verified exact, 240/240.** So
  `RS[μ_n,k]` **is** `(RS[μ_{n/2},k/2])^{≡2}` as a set, with the same rate.
- **LANDING Thm 4.7: `ε_mca(𝒞^{≡t},δ) = ε_mca(𝒞,δ)` exactly.** Interleaving costs nothing.
- But the metrics differ: `d_int ≤ d_n ≤ 2·d_int` — **measured**, ratios in `[1.00, 1.71]` at
  `n = 64` and tightening to `[1.16, 1.35]` at `n = 1024`.

> **So the fold = (free interleaving) + (a metric distortion of exactly a factor 2), and every
> factor of two in the problem is that distortion.** Johnson `1−√ρ` versus capacity `1−ρ`; the
> square-root loss; `α → α²`; the `2δ` in R76's dichotomy; `d₀ ≤ 2w`; unique decoding at `(1−ρ)/2`.
> **One object, six appearances.**

And there is a reason to think it is attackable: **`ε_mca` is defined on agreement *sets*, not
distances** (LANDING Def 4.3), and the fold relation on agreement sets is *exact* — `y` is an
agreement of the folded pair iff **both** preimages are agreements (verified, 11 600 checks, R61).
**The factor 2 appears only when the set statement is converted back into a distance.**

## 5. Four filters — cheap, and between them they retrodict every closure above

1. **The Elias test** (R75). Compute the ledger's radius; compare with the Elias radius. Above ⟹
   attack side ⟹ its numbers are not safety bounds. *One line. Would have caught R73/R74.*
2. **The `q`-free test** (R-A). If a candidate MCA mechanism improves with alphabet size, it is
   wrong. *Every published MCA radius passes; only Elias, on the list side, fails.*
3. **The incrementality test** (R69). If an argument accumulates from statistics of fewer than `k`
   coordinates, it is refuted at design time — the information landscape is a cliff (Shamir), not a
   slope. *Retrodicts the moment ladder, `k`-wise independence's ceiling, `NEG.AUTOMATA`, and the
   108-bit character-sum gate.*
4. **The composition rule** (R75). Do not compose corpus formulas from one-line ledger entries
   without an independent check. *Four of six self-corrections.*

## 6. Directions, ranked

1. **Attack the metric distortion directly (§4).** The sharpest target the arc produced: the fold's
   set-level statement is exact and its cost is entirely in the conversion to a distance.
   `ε_mca` is a set-level quantity. **Ask whether the MCA recursion can be run set-to-set, never
   passing through a distance.** Passes all four filters: `q`-free, non-incremental, set-based,
   and it is not a ledger composition.
2. **Line decoding at `δ` rather than `2δ`.** R76 §3's dichotomy pays the factor two by intersecting
   two agreement sets. R76 §2's **one-bad-`γ`-per-`S`** lemma is a *per-set* statement that
   intersects nothing. **Can the affine structure be built from the per-`S` lemma instead?** This is
   the same target as (1), approached from the definition. LANDING names line decoding as a concrete
   route ([GG25] Thm 4.22); it is `q`-free and survives R-A.
3. **The rounding gap (R66).** Arithmetic, finite: `≤ w−2` sizes per `w`, with `a ≤ w` closed
   characteristic-free (R74 §1) and `s = w+2` reduced to trinomials (R48). Survives every filter
   because it asks about no distribution at all.
4. **Profile entropy (R72).** The only object proposed here that is outside **both** R-I's and R-A's
   scope by construction — it is not a functional of the distribution, and it is `q`-free (the
   filtration belongs to the domain, not the field). Its conjecture is untested; `τ` is the
   `O(n log n)` observable to scale.
5. **Two-out-of-three.** Folded RS reaches capacity; random-domain RS reaches capacity; a budget off
   `√|𝔽|` would be visible to leading order. **Each hypothesis alone is a solved problem**, so a
   proof must use exactly what the third adds. Name what the two known proofs use (folding
   structure; randomness of `ℒ`) and ask for the analogue.

**Do not re-enter**: everything in §3.

## 7. Status

**The prize is not proved.** The attack half is evaluated (R41, R60); the safety half is open and
gated as in §3. What this arc added is not progress toward the answer but a much sharper map of
where the answer cannot come from — five closures, three calibration gates, and one localisation
that names the single object all the factors of two are.
