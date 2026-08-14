# SYNTHESIS BRAINSTORM: the findings as one law, the proof that exists, the wall that remains, and the applications
**2026-08-14.** Requested: brainstorm on the findings, the geometry, an elegant elementary proof,
and interesting applications. This note consolidates the arc (from-scratch geometry →
symmetrization broken → laptop run → `char0` closed form → floor-is-the-fold) into one law with a
status tag on every component, states the **proof architecture that already exists** — with a
live demonstration run today (`experiments/mass_demo_20260814.py`,
`notes/data_mass_demo.txt`) — names the one wall precisely, and lists seven applications.
HANDOFF untouched.

---

## 1. The findings, as one law

> **The two-population law.** For the model count `W(M,D,p)` (and, measured, for line-incidence
> counts on the code itself):
> `W = char0(M,D) + gas·Θ(1)` while `gas = 2^M/p^D ≥ 1`, and `W = char0(M,D) + sporadic
> prime-indexed accidents` once `gas ≪ 1` — with `char0(M) = T(m)^{2^{a−1}}` in closed form,
> `T(p) = 2^p+2`, minimal (`= 2^{M/2}`, the comb) **iff** the domain is 2-power.
> The two populations cross at `b* = M/2D ⟺ δ_comb = 1−ρ−1/log₂p`.

| component | status |
|---|---|
| floor = comb on 2-power domains, all `D` | **proved** (parity/pullback; Galois for coprime moments) + verified exactly |
| `char0` closed form, `T(p) = 2^p+2` | **proved** + 6 exact verifications incl. `char0(48) = 10⁸` |
| floor = fold-descendable population | **proved** (the comb is the pullback along `x↦x²`; `T(p)` extras are radix-`p` pullbacks) |
| smoothness (Def 2.12) is floor-extremal | **proved** at char-0; priced (+0.0537 bits/pt for a factor 3) |
| gas = annealed, sharp below crossover | measured everywhere (supp 0.94–1.00), not proved per-field |
| accidents sporadic above crossover | measured (grid + today's 117-prime and 924-prime windows); mass-bounded (W6, proved); per-field open |
| generic background on lines (any domain) | measured (engineering cap `2n/s`; clean-random harvest 10–18) |
| harvest halo `O(1)` | measured (`H = 1.33, 1.88, ≤1.18, 1.04`), not proved |
| coset unions out-richen subgroups | measured (bicrystal 48/28), unexplained |

Today's demo, both regimes live: at `(16,1)`, high-`b` window — **`W = comb` exactly for 111 of
117 admissible primes**, six sporadic accidents (337, 353, 401, 433, **577**, 881) carrying
0.20% of the norm-mass budget; at `(32,1)`, `b = 17` (just above `b*`, gas still `≈ 2^15`) —
`A(p) ≈ 0.86·gas` for 99.4% of 924 primes, 0.09% of budget. The gas fades *continuously*
(`∝ 1/p^D`) through the crossover; "sporadic" is the `gas ≪ 1` regime, not a jump at `b*`.

## 2. The geometry, unified

One picture now holds every round's object. **Ambient**: the secant-flat arrangement of a
2-power torsion packet on the rational normal curve — flat members, so the difficulty is
incidence multiplicity, never curvature. **Budget**: a pencil has `2n` degrees of freedom; an
incidence costs `s = n(1−ρ−δ)`; the field pays `b` bits per check — all named radii are
supply/cost balances, and `2n/s` is the one recurring ratio. **Populations on that stage**: the
*gas* (annealed, domain-independent, budget-governed — includes the engineering background on
lines); the *crystal* (the char-0 floor, fold-generated, closed-form, field-independent); the
*halo* (coherent near-threshold mass around crystal lines, harvestable, `O(1)` at measured
scales); and *accidents* (prime-indexed divisibility events, mass-bounded in aggregate). The
earlier convex-body/Fisher-metric rounds are the crystal's height geometry in the skeleton
chart; the accident-prime rounds are its arithmetic; `δ*` is where floor + gas + halo crosses
`ε*q`, which on smooth domains is `δ_comb` up to the two unproved residues.

## 3. The elegant elementary proof — what exists, and the wall

**T1 (the floor).** One line: a comb is a pullback along the fold, and `ζ + (−ζ) = 0`. Proved;
closed form proved.

**T2 (the almost-all-fields model theorem).** Assembled entirely from banked elementary pieces —
*parity + norms + Markov*:
1. `W ≥ comb` always (T1);
2. every non-comb solution mod `p` forces `p | Norm(α_η)` for a nonzero cyclotomic integer with
   `|Norm| ≤ M^{φ(M)}`, so `Σ_p A(p)·log p ≤ 2^M·φ(M)·log M` (the banked W6 shape);
3. Markov: in any prime window, all but a `1/K` fraction of fields satisfy
   `W ≤ comb + K·gas·poly(M)`.
This is a genuine, fully elementary, **two-sided** theorem in the model, for almost all fields —
demonstrated numerically today at two cells. Its conclusion: **`δ*_model = δ_comb` for every
field outside an explicitly mass-bounded exceptional set.** At prize parameters the margins make
the exceptional fraction astronomically small (`2^{−Θ(n)}`-ish), but "almost all" is not "the
chosen field" — and the measured accident primes (577 lives!) show the exceptional set is real.
It is worth saying plainly: **the prize's per-code answer may be intrinsically field-conditional**,
and the strongest honest resolution shape may be exactly T2's: a `δ*` valid outside an explicit,
norm-mass-bounded set of fields.

**T3 (the wall, now named precisely): the field-averaging boundary.** The averaging technology
of T2 works because sign patterns and subsets are **field-independent objects** — one can sum
their norm masses over all primes before choosing one. Generic lines `(f₁,f₂) ∈ 𝔽_p^{2n}` are
**field-dependent objects**: there is nothing to average until the field is fixed, and the only
per-field technology for arbitrary lines is generic-point decoding, whose reach is Johnson. So
the two proof technologies partition exactly along field-(in)dependence, and the open window is
precisely where field-dependent families are the question. The SL-basin conjecture is the
bridge: it would tether every rich line to a field-independent seed (skeleton + bounded moves),
pulling generic lines back across the boundary into T2's reach. The measured facts point its
way — random starts never reach the skeleton max, the halo is `O(1)`, the background obeys
dimension counting — but it is a conjecture, and it is *the* remaining leg, together with the
Theorem-H-style transfer from the model's bookkeeping to the code's.

## 4. Applications

- **A1 — a proximity-floor calculator.** `char0` is closed-form and field-independent: for any
  proposed `(n, ρ, q, δ)` one can *compute* the deterministic floor and check it against
  `ε*·q` alongside the budget identity `s·b ≥ nH₂(δ) + 128`. A parameter-selection script for
  FRI/WHIR/STIR deployments; the floor stops being folklore and becomes a checkbox.
- **A2 — domain design rules, priced.** 2-power domains are floor-minimal (Def 2.12 is
  extremal); a radix-3 factor costs +0.0537 bits/point of deterministic floor, radix-5 +0.0088,
  radix-7 +0.0016. **And the moment refinement is a repair kit**: if a mixed-radix domain is
  forced (radix-3 NTT layers), constraining moments `k` with `gcd(k,M) = 3` folds the extras
  away and restores the comb floor — an actionable, elementary design rule.
- **A3 — Circle STARKs.** The M31 circle group has order `2^31` — pure 2-power, hence
  floor-minimal in exactly our sense. The community's circle-domain choice is extremal for the
  same reason Def 2.12 is; connects to the banked Circle-STARK ledger note.
- **A4 — a protocol flag: avoid coset-union evaluation domains.** The bicrystal measured 1.7×
  the packet's richness. The prize domain is a single coset, but protocol variants that shift or
  union evaluation cosets between rounds should keep single cosets until the coset-union ledger
  is computed.
- **A5 — comb-aware verification (speculative, flagged).** The floor is a *deterministic,
  low-complexity population* — pullbacks, i.e. fold-symmetric structure — and FRI's paired
  queries `(x, −x)` already touch exactly that symmetry. Formalizing "the floor population is
  visible to the existing query pattern at rate X" could convert the floor from a soundness
  liability into a tested-away population. Caveat found today: badness evaporates *after* one
  fold (the descendant faces fresh moment conditions), so any such claim must be level-local.
- **A6 — standalone mathematics.** The product formula `char0(2^a m) = T(m)^{2^{a−1}}` with
  `T(p) = 2^p+2` is a clean counting refinement of the vanishing-sums-of-roots-of-unity
  literature (Conway–Jones, Lam–Leung count minimal relations; this counts full-support `±1`
  relations exactly). Needs a literature check before claiming novelty; `T` super-multiplicative
  (`T(15) = 146,854` vs `T(3)T(5) = 340`) is the interesting composite behaviour.
- **A7 — the accident-prime dossier.** 577 has now appeared twice independently (R173's
  numerator; today's `(16,1)` accident list). Six accident primes at `(16,1)` in one window,
  each with `A ∈ {32, 64, 96, 128}` — all multiples of 32, suggesting orbit structure worth one
  dedicated round; the sporadic set is a *bona fide arithmetic object* (defect depth, chord
  polygons) and is the entire content of "almost all → all."

**Fences.** §1's table is the honest status ledger — "measured" is not "proved," and the
transfer caveat (model → `(j,h,level)` bookkeeping) stands under everything. §3's T2 is
assembled from proved parts but has not been written as a single referee-ready statement with
explicit constants — that is now a concrete, low-risk writing task; T3's boundary framing is a
formulation, and SL-basin remains a conjecture. §4's A5 is speculative and flagged; A6 needs a
literature check. Nothing here closes the strip; it says precisely which two residues still
stand between `δ_comb` and the prize, and shows the rest of the structure is now elementary.
HANDOFF untouched per instruction.
