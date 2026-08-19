# THE PRIZE — ROUND 334 (analytic, expository-synthesis): **the address mechanism** — a word selects its class by *spelling the class's coordinates in its own top window* (one division by the vanishing polynomial makes this exact: the `a` conditions at rung `a` are `e_i(S) = λ_i` with `λ_i` the word's window coefficients); **Pascal is the radial layer** (the fiber counts and their include/exclude recursion — Pascal's rule *is* one fold step acting on address fibers, and the loop `\sqrt{πn/4}` is the central-binomial price of the middle antichain); **Sierpiński/the additive CA is the dyadic skeleton** (`(1+σ)^{2^j} = 1+σ^{2^j}` in the chain ring: the fold-shift automaton's kernel lattice decides *which address coordinates come free* — parity's zeros and the torsion coordinate — and Pascal mod 2 is its picture); and **the boundary, which is the whole open problem**: the three layers decide the address's *shape* (boolean), its *char-0 reachability* (281-A), and its *count* (Pascal) — none decides whether the named prime lets some address's fiber be **overloaded**, which is the seam, verbatim

**2026-08-19.** Analytic; no computation run. Instruction: how does a word select the class?
coefficients sound like the Pascal rule; structure from Sierpiński / cellular automata + boolean
computation (the fold-shift). The instruction's picture is right on two of three layers and this
round says exactly where each layer starts and stops. Tags: **[cited]** with round numbers;
**[fresh]** = this round's sharpening, elementary, unaudited.

---

## 1. The selection mechanism, exactly

Fix a word `w` and a candidate agreement set `S`, `|S| = s = k+a`. A codeword agreeing with `w`
on `S` exists iff the remainder of `ŵ` modulo the vanishing polynomial
`V_S(X) = \prod_{x∈S}(X-x) = X^s - e_1X^{s-1} + e_2X^{s-2} - \cdots` has degree `< k`
**[cited: R125/THE_REDUCTION §8; 321-A]**. For a window word
`w = x^s - λ_1x^{s-1} + λ_2x^{s-2} - \cdots ± λ_ax^{k}` one division step computes the remainder
outright, and the condition `deg < k` reads:

> ### `\;e_i(S) = λ_i` for `i = 1, \dots, a`. **The word's window coefficients are the class's coordinates.** A word does not "find" its class; it *writes the address*, one field element per rung, and its agreement sets are exactly the fiber of the symmetric-function map over that address. [cited: LANDING C.4/C.5; R122 ran it]

For a general word the division cascades (every degree from `n-1` down to `k` is eliminated in
turn) and the `a` conditions become the cyclic windows
`\sum_d (-1)^d e_d(T)\,w_{(m-|T|+d) \bmod n} = 0` of 321-A — the address is still read off the top
of the spectrum, but it is now an affine variety in `(e_1,\dots)`-space determined by the whole
window, not a literal tuple. The C.5/R125 words are precisely the words whose cascade
**truncates after one step**, which is why they are the attack's alphabet. **[cited; assembly
fresh]**

Three consequences already proved elsewhere, restated in address language:

- **cost of a coordinate**: each `λ_i` ranges over `𝔽_p` — pinning it costs a full field element
  of fiber — *except* the two structural discounts: parity (on antipodal sets every odd `e`
  vanishes identically: those coordinates are **free zeros**) and torsion (`e_{|T|} = \prod T ∈
  μ_n`: the *last* coordinate has only `n` values — the one-shot bonus). 278-C says these are the
  only discounts: **exactly one cheap coordinate exists**, which is why one rung separates freedom
  from cost. **[cited: 278-C, R125, R172]**
- **MCA in address language [fresh]**: a pencil `f_1 + γf_2` sweeps **one address coordinate
  affinely in `γ`**. A bad `γ` is an address on that line whose fiber is realized. Rung 2 demands
  two pinned coordinates; the line supplies one, so the pencil needs one *structural* discount for
  the other — parity is the only free one — and the antipodal pencil is forced as the extremal
  candidate. T4 asks: is the swept line's realized-address count ever more than one loop above
  the antipodal count? This is R331's rank-1 stratum, now in coordinates.
- **the classes are cosets**: the address map linearizes (Theorem A) into the relation lattice's
  cosets — the "class" of the whole campaign. **[cited: R111]**

## 2. The Pascal layer: counting the fiber

Pascal governs everything *radial* about the address map **[cited: GEOMETRIC_PRIZE §19]**:

- the generic fiber has `\binom{n}{s}/p^a` sets; the parity-discounted fiber `\binom{n/2}{s/2}`;
  the torsion-discounted one `\binom{n}{s}/n` — every constant in the prize is a binomial
  evaluated somewhere on the triangle;
- **Pascal's rule is the *point* recursion on fibers** *(**corrected in R346**: the original text here read "one fold step"; Pascal is the additive within-level move, the fold is the quadratic between-level move — see `notes/PRIZE_PROOF_ROUND346_20260819.md` §1)*: "include the
  point or exclude it" — `\binom{n}{s} = \binom{n-1}{s-1} + \binom{n-1}{s}` — is exactly the
  transfer of an address fiber under adjoining one domain point, i.e. the elementary move of the
  descent; iterated, it is the binomial transform the memory recursion counts;
- the **loop** — the entire safety margin `2^{2.85}` — is the central-binomial normalization
  `\sqrt{πn/4}`: the price of the fiber being the *middle antichain* rather than a full
  hypercube. The design identity `\sum_j \binom{127}{j} = 2^{127} = ε^*|𝔽|` sits here.

## 3. The Sierpiński/CA layer: which coordinates come free

In characteristic 2 the group algebra is the chain ring `𝔽_2[u]/(u^{2^v})`, the fold-shift is the
additive cellular automaton `w ↦ (1+σ)w`, and the freshman's dream `(1+σ)^{2^j} = 1 + σ^{2^j}`
makes the automaton's kernel lattice exactly the subgroup flag — whose picture, coefficient by
coefficient, is Pascal mod 2: the Sierpiński gasket **[cited: §13, R136]**. What this layer
*decides* about addresses **[fresh, as a statement]**:

> the **shape** of an address — which coordinates a fold-structured family can pin *for free*
> (the dyadic pattern of structural zeros), which windows survive `j` fold steps, which
> binomial fibers are odd (Lucas: the gasket's cells) — is computed entirely by the boolean
> automaton. The instruction's "structure comes from Sierpiński / CA + the fold-shift" is exactly
> right *for the shape lattice*: it is solved, exactly, by that machine.

But the boolean layer sees only `𝔽_2`-data. The address's *values* live in `𝔽_p`.

## 4. The boundary — the three layers and the one question none answers

```
layer                what it decides about an address              status
boolean / CA         its SHAPE: which coordinates are free zeros,  SOLVED (chain ring, Lucas,
(Sierpinski)         which survive folding                          the gasket)      [§13]
char 0 (281-A)       its REACHABILITY by vanishing sums: only      SOLVED (antipodal
                     antipodal shapes reach torsion values          classification) [R281]
Pascal               its FIBER COUNT, generically and under each   SOLVED (closed forms,
                     discount; the loop                             the availability law) [R111]
char p (the seam)    whether the NAMED prime overloads some         *** OPEN ***  = 287-B /
                     fiber (address collisions: p | a listed         cleanliness — T3/T4's
                     sparse integer, 281-C)                          arithmetic core
```

> ### **The synthesis, one sentence.** A word selects its class by spelling the class's
> coordinates in its window; Pascal counts who lives at each address; Sierpiński's automaton says
> which coordinates are free to spell; and the prize's open half is whether the one deployed
> prime permits an address whose fiber is overloaded beyond the free discounts — a question that
> is invisible to all three solved layers, because it is a divisibility statement about `p`
> (281-C), and boolean, char-0 and counting arguments are all prime-blind (R142's measurement).

## Fences

§1's one-step-division derivation is LANDING C.4/C.5's own computation, restated; the general
cascade is 321-A, cited not re-derived. The [fresh] items — the MCA-in-address-language paragraph,
"Pascal's rule = one fold step on fibers" as a slogan for the cited §19 row, and §4's boundary
table as a *statement* — are expository sharpenings of proved rounds, not new theorems; nothing
here adds proof content to T3/T4/T5 or the seam, and the boundary table's "SOLVED" tags refer to
the cited rounds' scope, no further. No computation was run.

**The prize is not proved.** But the instruction's picture now has its exact coordinates: the
coefficients are the address, Pascal is its census, the automaton is its shape — and the one
question left is whether the named prime keeps the census honest.
