# CHECKING THE GREEN–TAO HYPOTHESES OVER 𝔽_q: they fail, and the "new direction" is downgraded
**2026-08-14.** Instruction: check the Green–Tao hypotheses over `𝔽_q`. **They fail, on three
independent grounds.** `LEGENDRIAN_FRONT_20260814.md` described the measured front histogram as
"the Green–Tao picture" and called the incidence relocation "a genuinely new direction"; the first
is a description that must not be read as an invocation of the theorem, and the second is
**retracted in its strong form**. Nothing mathematical is withdrawn — Theorem VI never used
Green–Tao — but an expectation is. Checks in `experiments/green_tao_hypotheses_20260814.py`.
HANDOFF untouched per instruction.

---

## The theorem, verbatim

Green–Tao, *On sets defining few ordinary lines* (arXiv:1208.4714), abstract:

> "Underlying these results is a structure theorem which states that if `P` has at most `Kn`
> ordinary lines then all but `O(K)` points of `P` lie on a cubic curve, if `n` is sufficiently
> large depending on `K`."

An *ordinary line* passes through exactly two points of `P`. Three hypotheses must hold for this to
say anything about our fronts: **H1** the field; **H2** few ordinary lines; **H3** a non-vacuous
conclusion. All three fail.

## H1 — the field. Fails, and not just because the proof is real.

Sylvester–Gallai, on which the whole ordinary-lines programme rests, holds in the **real**
Euclidean and projective plane and fails elsewhere:

- **over ℂ**: the Hesse configuration — the nine inflection points of a cubic, realizing `AG(2,3)`
  — has every 2-point line containing a third. Kelly's theorem says complex SG configurations still
  lie in a 2-dimensional subspace, so ℂ retains *some* rigidity.
- **over finite fields: no rigidity at all.** The Fano plane's full point set has no ordinary line.
  More generally, and elementarily: **any `𝔽_p`-subspace `V ≤ 𝔽_p^n` (`p ≥ 3`) has zero ordinary
  lines**, since for `x,y ∈ V` the whole line `{x + λ(y−x)}` lies in `V` and has `p ≥ 3` points. So
  SG configurations over `𝔽_p` have **unbounded dimension** — the exact opposite of Kelly.

That already kills any hope of a transfer in the same form. A stronger point appeared in the
ordinary-lines literature during this check and is worth recording: the proof's key proposition —
that a set on two or more lines with `≫n` points on each generates `≫n²` ordinary lines — is stated
there to *fail in finite-field geometries*, and to require the **torsion-free** nature of `ℝ`. So a
named internal step is false over `𝔽_q`, not merely unavailable. **(Source-verification flag: I
have this from a search snippet, not from a page I read in full — it belongs in the registered
source-verification pass before being relied on. The subspace argument above is self-contained and
suffices on its own.)**

## H2 / H3 — even granting H1, the theorem is vacuous at our parameters

Measured on the fronts we actually have (`q=97, n=32, k=2`):

| front | `B` | ordinary lines | segments | longest | `K` | `K/B` | why it says nothing |
|---|---|---|---|---|---|---|---|
| census witness | 58 | 1081 | 1084 | 25 | 18.64 | 0.32 | `K/B` not small |
| monomial `(17,8)` | 33 | 400 | 404 | 9 | 12.12 | 0.37 | `K/B` not small |
| extremal `t=8` | 9 | 0 | 1 | 9 | 0 | 0 | front **is** one line |
| extremal `t=12` | 13 | 0 | 1 | 13 | 0 | 0 | front **is** one line |
| extremal `t=15` | 16 | 0 | 1 | 16 | 0 | 0 | front **is** one line |

Our fronts sit at **two useless extremes**. The extremizers are a single line, so "all but `O(K)`
points lie on a cubic" is true and carries no information. The interesting fronts are dominated by
ordinary lines, with `K ≈ B/3`; "all but `O(K)` of `B`" then excludes nothing as soon as the
implied constant exceeds 3. And Green–Tao additionally needs `n` *sufficiently large depending on
`K`* — with `B = 33–58` and `K = 12–19`, that is not remotely met.

## The structural counterexample: no theorem of this shape can bound `B`

The decisive check. Over `𝔽_q` the front **can be a full line**:

> `q` points, **all** `C(q,3)` triples collinear, **zero** ordinary lines — and it is a *graph over
> `𝔽`* (one point per `γ`), so it lies in exactly the class our fronts inhabit.

Hence **"many collinear triples ⟹ few points" is false over `𝔽_q`**, full stop. No structure
theorem of Green–Tao type, however adapted, can bound `B` on its own.

**What actually excludes it is a coding fact, not an incidence one:** the clique bound `M ≤ t+1`,
which comes from MDS. At this instance `M ≤ t+1 ≤ n = 32 < 97 = q`, so the full line is
unrealizable as an MCA front. This confirms something worth stating positively: **Theorem VI's
dependence on `M` is essential, not an artifact of the proof.** Remove it and the theorem is false.

## The finite-field incidence toolbox is also in its trivial regime

The other half of the relocation was finite-field incidence bounds. Vinh's theorem gives
`|I(P,L) − |P||L|/q| ≤ √(q|P||L|)`, tight at `|P| = |L| = q^{3/2}`; the main term dominates the
error exactly when `|P||L| ≫ q³`. At prize parameters with the WEAK-BC target
`B ≤ q·2^{−128} = 2^{127}`:

> `|L| ≤ C(B,2) < 2^{253}`, so `|P||L| < 2^{380}` against `q³ = 2^{765}` — **short by `2^{385}`.**

So we are not near the regime where `𝔽_q` incidence theorems say anything; we are 385 binary orders
of magnitude inside their trivial range. The one favourable structural fact — the prize field is
prime, and `|P| < p` is the "small set" regime where positive-characteristic results are stated —
does not rescue this, because the results available there are incidence and growth bounds, not
ordinary-line structure theorems.

## Verdict

| claim from the previous round | status after the check |
|---|---|
| the front/Legendrian dictionary (`α = dc − d·dγ`, cliques = segments) | **stands** — exact algebra, untouched |
| measured histograms: few long lines + general position | **stands** as a *description* of the data |
| "the Green–Tao picture" | **downgraded to a simile.** The theorem does not apply |
| incidence geometry is "a genuinely new direction" | **retracted in the strong form.** No theorem transfers; the regime is wrong by `2^{385}` |
| Theorem VI (`B ≤ 2 + (M−2+c)/(1−F_∞)`) | **unaffected** — self-contained counting, never used Green–Tao |
| Reeb chords as a structure discriminant | **stands** — a measurement, not an import |

The useful residue is sharper than the thing retracted: the counterexample shows that **all of the
content in the bad-slope bound comes from the code** — the clique bound and the covering dichotomy
— and none of it from the point set's incidence structure, which over `𝔽_q` is too permissive to
constrain anything. Any future attempt to import combinatorial-geometry machinery here should be
checked against the full-line configuration first.

## Fences

H1's subspace argument is elementary and self-contained; the Fano/Hesse statements are from the
Sylvester–Gallai Wikipedia article, and the Green–Tao statement is quoted from the arXiv abstract.
The torsion-freeness claim carries a source-verification flag above and is not load-bearing. H2/H3
are measured at one small instance and are hypothesis checks, not theorems. The Vinh threshold is
quoted from a search result and used only for an order-of-magnitude regime check. Nothing here
changes any proved statement in the program. HANDOFF untouched per instruction.
