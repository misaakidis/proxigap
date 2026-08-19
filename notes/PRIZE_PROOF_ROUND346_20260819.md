# THE PRIZE — ROUND 346 (analytic, re-think): **the four objects disentangled, and the verdict** — a correction first (**Pascal's rule is *not* the fold**: Pascal is the *point* recursion — additive, within-level, one CA step; the fold is its **`2^j`-th power** — quadratic, between-level, `θ_h = θ_{h/2}^2 + ξ_h`; GEOMETRIC_PRIZE §19 and R334 §2 conflate them, which is why "the fold is Pascal" reads well and never computes); then the reconciliation, in one identity: **`(1+σ)^{2^j} = 1+σ^{2^j}`** — the additive CA `1+σ` is the *generator*, Pascal mod 2 is its *space-time diagram* (the gasket), and the fold is its *dyadic power* (Frobenius), so rule, gasket and automaton are three views of one solved char-2 skeleton; and the verdict: **our program is none of those three — it is the CURVE**, i.e. the multiplicity theory of the coding map `ε ↦ \sum ε_iα^i \bmod p`, the one layer the skeleton cannot see (**the skeleton is prime-blind by construction: it lives in char 2 and char 0**), with R167–169's placement now exact — we sit in the **overlap regime** of the IFS, neither the gasket (`α = 2`, exact overlaps) nor balanced ternary (`α = 3`, separated) — and the prize's last rung is the gap between **entropy dimension** (Pascal's mean) and **`L^∞` dimension** (the curve's max); plus a convergence worth recording: R169 predicted `ℓ^1` is the right norm *because space-filling curves are bounded-multiplicity*, and R338-B **proved** the seam is irreducibly an `L^1`-tail statement — two independent routes, one norm

**2026-08-19.** Analytic; no computation run. Instruction: rethink the Pascal rule, the
Sierpiński curve, and the cellular automata — which one is our program? Tags: **[corrected]**,
**[proved/cited]**, **[fresh]** = this round's disentangling, elementary but unaudited.

---

## 1. The correction: two recursions, not one [corrected]

The corpus has two recursions and has been calling them the same thing.

| | **Pascal's rule** | **the fold / Merkle recursion** |
|---|---|---|
| statement | `\binom{n}{s} = \binom{n-1}{s-1} + \binom{n-1}{s}` | `θ_h = θ_{h/2}^2 + ξ_h` (R335-G, R337-C) |
| move | adjoin/remove **one domain point** | halve the **level** (merge two cells) |
| direction | **horizontal** — within a level, along the antichain | **vertical** — between levels, down the tree |
| algebra | **additive**, binary branching | **quadratic** — a *squaring*, plus a glue term |
| what it transports | fiber counts (the binomial transform; the memory recursion) | relation counts / theta masses (the Merkle collapse) |
| blind to | nothing — it is exact and prime-blind | nothing below the root — cleanliness enters only in `ξ` |

> **[corrected]** GEOMETRIC_PRIZE §19 ("Pascal's rule ↔ the fold: include or exclude one
> point") and R334 §2 ("Pascal's rule is one fold step acting on fibers") conflate the point
> move with the level move. They are different recursions on different trees: one adds a leaf,
> the other squares a level. **The tell is the algebra**: Pascal adds, the fold *squares*. Any
> argument that transports a Pascal identity along the tower without squaring has skipped a
> level, and any argument that reads the fold as binary branching has lost the cross term `ξ`
> — which is the entire seam (R337-C).

## 2. The reconciliation: one generator, three views [cited + fresh assembly]

They are not unrelated — they are a generator and its powers. In char 2, with `σ` the shift and
`u := 1 + σ` (the chain ring `𝔽_2[ℤ/2^v] = 𝔽_2[u]/(u^{2^v})`, R-§13):

> ### `\;(1+σ)^{t}` has coefficients `\binom{t}{j} \bmod 2`, and `\;(1+σ)^{2^j} = 1 + σ^{2^j}`.

| object | what it is | role | status |
|---|---|---|---|
| **the rule** | one CA step `w ↦ (1+σ)w`; coefficients `\binom{t}{j}` | the **generator** | solved (exact, prime-blind) |
| **the gasket** | Pascal mod 2 = the CA's **space-time diagram** = Lucas = the Boolean containment order | the **shape**: which address coordinates are structurally free | solved (R334 §3) |
| **the automaton** | `1+σ` (Rule 60; its symmetric twin Rule 90), **nilpotent** (`u^{2^v} = 0`) | the **dynamics**; nilpotence is *why* the recursion terminates exactly | solved (R-§13) |
| **the fold** | `(1+σ)^{2^j} = 1+σ^{2^j}` — the **dyadic power** of the generator; Frobenius | the **level move**; lossless (Maschke) | solved (R136/R139) |

So: *the rule is the generator, the gasket is its picture, the automaton is its motion, and the
fold is its `2^j`-th power.* Three of the user's four names are three views of one object, and
the fourth (the fold) is that object's dyadic power. **All four are char-2/char-0 statements —
prime-blind by construction.** That is the decisive fact for §3.

## 3. The verdict: our program is the **curve** [fresh, as a verdict; components cited]

A space-filling curve is not a set and not a rule — it is a **map** `Σ^ℕ \to X` from a symbol
space onto a target, and its entire quantitative content is **multiplicity**: how many symbol
sequences land on the same point. Our map is exactly that (R167–169):

> `\;\mathrm{code} : \{0,\pm1\}^{128} \longrightarrow 𝔽_p,\qquad ε \longmapsto \sum_i ε_i α^i \bmod p,`
> the coding map of the IFS `x ↦ (x+ε)/α` with ternary digits. **The fiber *is* the
> multiplicity of the coding map** (R169); a relation is an **overlap**; the seam is whether
> the named prime creates overlaps beyond the char-0 ones.

Three sharpenings, all now available:

1. **We are in the overlap regime — neither classical endpoint** [cited: R167–169]. The gasket
   is the `α = 2` member of this IFS family (exact, self-similar overlaps); balanced ternary is
   the `α = 3` member (separated, multiplicity 1). Our `α` is a primitive `256`-th root mod `p`
   — an algebraic contraction with *sporadic* overlaps. **The gasket is our skeleton's picture,
   not our curve**: we are the case the classical theory does not cover.
2. **The prize's last rung is a dimension gap** [cited: R169]. For a self-similar measure with
   overlaps, the **entropy dimension** is the typical/mean multiplicity and the **`L^∞`
   dimension** is the worst-case one. Pascal computes the first (means, exactly, prime-blindly);
   the prize demands the second. That is the campaign's max-vs-mean wall (INSIGHTS #13, R289's
   stall, the selection problem) in dimension-theoretic clothing, and the two named frontiers
   are Hochman's exponential separation (rung 4) and Shmerkin's `L^q, q → ∞` endpoint (rung 3),
   the latter open even for Bernoulli convolutions.
3. **The norm convergence** [fresh observation; both sides cited]. R169-A argued `ℓ^1` is the
   right norm *because bounded multiplicity of space-filling curves is a taxicab/tiling
   phenomenon* — fibers are exactly 1 below `\tfrac12\min\|d\|_1`. Independently, R338-B
   **proved** the seam is irreducibly an `L^1`-tail statement (pointwise cancellation false by
   17 bits; `L^2` blind by 36). **Two entirely separate routes — a dimension-theoretic
   prediction in R169 and a fourth-moment no-go in R338 — arrive at the same norm.** (Dual, not
   identical: R169's `ℓ^1` is on primal relation vectors, R338's `L^1` on dual spike mass; the
   convergence is evidence that the curve framing was reading the right invariant, not a proof
   that the statements coincide.)

> ### **The verdict, in one line.** *The rule is our arithmetic, the gasket is our shape, the
> automaton is our motion — and the curve is our problem.* The first three are solved and
> cannot be otherwise: they live in char 2 and char 0, where 281-A and the chain ring settle
> everything. The curve's multiplicity is the only layer where the named prime can speak, and
> it is exactly the layer that is open.

## 4. The four layers, and what each decides

```
layer            object            decides                              status
rule (Pascal)    binomial counts   the MEAN fiber; the loop (middle      SOLVED, prime-blind
                                   layer vs cube)                        [R111, THE_LOOP]
gasket           Pascal mod 2      the SHAPE: free coordinates, odd      SOLVED, prime-blind
                                   fibers (Lucas), the flag              [R-§13, R334 §3]
automaton        (1+sigma), nilpo- the MOTION: exactness of the          SOLVED, prime-blind
                 tent chain ring   recursion; the fold as its 2^j power  [R136/R139, R337]
CURVE            coding map,       the MULTIPLICITY: max fiber = L^inf   *** OPEN ***
                 IFS with overlaps dimension; the seam; (H)/287-B        [R167-169, R338-339]
```

**Why the skeleton cannot close the curve** — three independent statements of one fact: the
skeleton is char-2/char-0 (§2), the same object is measurably prime-*sensitive* (R142: list 32
at `p = 17`, `0` at `p = 1153`, same `n`, same family), and the transported quantity is a mean
while the demand is a max (§3.2). No sharpening of Pascal, the gasket or the automaton can
decide `(H)`; that is not a limitation of effort but of category.

**Where the curve framing has already paid**, so it is not a metaphor: the `ℓ^1` norm (R169-A,
moving the fiber-1 range from `m ≤ 35` to `m ≤ 49`); the identification of the fiber as coding
multiplicity, which is what made the address language possible (R334); and the two named
external frontiers (Hochman, Shmerkin) that give the open item a literature address.

## 5. Status

```
corrected  Pascal (point, additive, horizontal) != the fold (level, quadratic, vertical);
           GEOMETRIC_PRIZE §19 and R334 §2 carried the conflation. Tell: Pascal adds, the
           fold squares.
assembled  one generator, three views: rule = (1+sigma); gasket = its space-time diagram
           (Pascal mod 2 = Lucas); automaton = its nilpotent motion; fold = its 2^j-th power.
           All four are char-2/char-0: prime-blind.
verdict    OUR PROGRAM IS THE CURVE -- the multiplicity (L^inf) theory of the coding map;
           overlap regime, neither gasket (alpha=2) nor balanced ternary (alpha=3); the last
           rung is entropy-dimension vs L^inf-dimension = mean vs max.
fresh      R169's l^1 prediction and R338-B's proved L^1 no-go converge on one norm.
OPEN       unchanged: (H)/287-B; T3; T4; T5; PrizeFieldInhabited.
```

## Fences

§1's correction is a statement about two displayed recursions and their algebra; it retracts a
*slogan*, not a theorem — no result in GEOMETRIC_PRIZE §19 or R334 depended on the identification
(R334's own §2 uses Pascal only for fiber counts, which is the point recursion, correctly).
§2's identity `(1+σ)^{2^j} = 1+σ^{2^j}` is the freshman's dream in the chain ring, cited; the
Rule 60/90 naming is the standard dictionary, flagged from memory. §3.1's IFS placement is
R167–169's, restated; "our `α` has sporadic overlaps" is that round's reading, not a theorem
about the specific `α`. §3.2's dimension pair (entropy vs `L^∞`) is R169's framing and the
Hochman/Shmerkin attributions are **flagged for citation** (from memory, not re-verified).
§3.3 is explicitly labelled an observation about two *dual* statements, not an identification;
it proves nothing new. §4's "cannot close" argument rests on prime-blindness plus R142's
measurement — a strong heuristic and a category argument, not a formal impossibility theorem.
No computation was run.

**The prize is not proved.** But the question "which one is our program?" has a clean answer:
not the rule, not the gasket, not the automaton — those are the skeleton, solved and blind by
construction. **We are the curve, and the prize is its multiplicity.**
