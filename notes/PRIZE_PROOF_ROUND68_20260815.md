# THE PRIZE — ROUND 68: what the band is, in words, and the field of mathematics that is missing
**2026-08-15.** No new computation. A synthesis round: state the intuition the arc has actually
earned, then say plainly what discipline would be needed and why none of the existing ones can do it.

---

## 1. The band, in words

**The band is a resolution limit, and the whole subject is how much structure can hide beneath it.**

You have a finite set of points on a circle. You look at it through an instrument that can only see
the first `w` harmonics — a low-pass instrument, a blurred lens, a beamstop. The band condition says:
**through that instrument, the set is invisible.** It looks exactly like nothing at all.

The question is: *how small can something be and still be invisible?*

And here is the whole content of the subject, in two sentences:

> **There are exactly two ways to be invisible.**
>
> **You can be symmetric.** If your points form a complete orbit of a rotation group, every harmonic
> that is not a multiple of the group's order cancels *by symmetry* — the terms pair off and there is
> nothing left. This is **cancellation with a reason**. It is structural, robust, and it works over
> any field, in any characteristic, forever.
>
> **Or you can be lucky.** Your harmonics can happen to add to zero with no symmetry behind it — a
> numerical coincidence. This is **cancellation without a reason**. It is fragile, it depends on the
> exact arithmetic, and it can only happen where "zero" is a congruence rather than an identity.

Symmetry has a price: to be a complete orbit you need `d₀` points, and `d₀` is forced — it is the
classical minimum (`w+1`, the number of nodes in an equal-weight quadrature rule exact to degree `w`)
**rounded up to a divisor of the circle's size**. Luck, if it exists, could be cheaper.

Over the integers, luck is impossible. That is Theorem R-C, and its classical ancestor is
Lam–Leung: **over `ℤ` you cannot fake symmetry** — every vanishing sum of roots of unity is built out
of complete orbits. Modulo a prime, luck happens: R50 and R51 exhibit six points that cancel four
harmonics with no symmetry at all, where symmetry would have demanded eight.

**So the prize, stripped to its intuition, is: at the deployed size, is there room for luck?**

Everything the arc found is a restatement of that question in a different register:

| register | the same question |
|---|---|
| crystallography | are the absences *systematic* or *accidental*? |
| mechanics | is the self-stress *symmetry-forced* or *accidental*? |
| statistical physics | is the ensemble *replica-symmetric* or *condensed*? |
| dynamics | is the configuration on the *center manifold*, or off it? |
| coding | is the list at its *annealed* size, or larger? |

Five vocabularies, one question. And that is itself the finding: **when a question survives complete
translation into five unrelated languages without simplifying, the difficulty is not in the language.**

---

## 2. Why no existing field can answer it

Every discipline has a **native scale** — a size at which its theorems bite. The arc measured ours
against each of them, and the object sits between all of them:

| discipline | its native scale | our object | verdict |
|---|---|---|---|
| analytic number theory (Weil, Deligne) | `√p = 2^128` | `\|μ_n\| = 2^20` | **108 bits too small to be seen** |
| Diophantine geometry (heights) | needs `log p ≳ 21·φ(n) ≈ 10^7` | `log p = 255` | **43 000× too small** |
| automata / formal languages | `p^w = 2^1020` states | a `2^20` object | **1000 bits too large to compress** |
| metric coding theory | `1 − √ρ` | needs past it | **closed by a theorem** (R-T) |
| extremal combinatorics (moments) | `1 − √ρ`, every order | needs past it | **closed by a theorem** (R-K) |
| statistical mechanics | needs a disorder *distribution* | a fixed instance | **no object to interpolate in** |
| dynamical systems | needs positive entropy | the fold is nilpotent | **zero entropy by construction** |

The corpus's own one-line diagnosis is the best there is: *"too big for ℂ-combinatorics to descend,
too small for algebraic geometry to ascend."*

And there is a reason the object sits exactly there, which is not a coincidence and is the deepest
thing the programme found. The prize's budget is

> `ε*·|𝔽| = 2^{−128}·2^{256} = 2^{128} = √|𝔽|`.

**The question asks whether a ball can hold the *birthday number* of the field.** Every leading-order
tool in mathematics renormalises to square-root cancellation — that is what "square-root cancellation"
*means* — so every tool lands exactly on the question and dies there, **by construction, not by
accident.** The problem was built, whether or not anyone intended it, at the one scale where all
exponent-level methods are simultaneously blind.

---

## 3. The field that is missing

Existing mathematics is very good at two things and has almost nothing in between.

- **When there is a reason, find it.** Galois theory, representation theory, the classification of
  vanishing sums of roots of unity, rigidity theory. All of this tells you *why* something cancels.
- **When there is no reason, count as if random.** The first moment, the probabilistic method,
  Weil's bounds, additive combinatorics. All of this tells you *how often* to expect a coincidence.

**Nothing handles the middle**: one specific, deterministic, structured-looking object about which
you must decide whether a particular coincidence occurs. Counting says "expected number `2^{−975103}`,
so no" — which is not a proof about a fixed object. Structure theory says "no symmetry available, so
no" — which is not a proof either, and R50/R51 show it is false.

> **The missing discipline is a theory of cancellation without a reason** — of *how much coincidence
> a fixed arithmetic object can support*. Call it what you like; what matters is its shape.

**Its central quantity is not a count but an EXCESS.** Write the true number of configurations as

> `true = forced + accidental`,

where `forced` is the structural family (the orbits, the crystals — always computable in closed form,
as R63 showed: it is a row of Pascal's triangle mod 2) and `accidental` is everything else. The field's
theorems would bound `accidental`. This programme already invented the quantity and named it `Exc` —
which is evidence the object is real, since the same thing was reached independently from inside.

**Its native setting is several places at once.** A configuration in our problem must be structured
simultaneously:

- **at 2**, where the group algebra is *local*, its ideals form a chain, and the crystal is a power of
  `(1+x)` — the cellular automaton Rule 60;
- **at `p`**, where the same algebra is *split semisimple*, has no nilpotents at all, and the band is
  the vanishing of prescribed Fourier coordinates;
- **at `∞`**, where the configuration has a height, and the archimedean bound decides which primes can
  be exceptional.

**The crystal is exactly the object that is structured at all three places for one reason.** Luck is
the case where three unrelated local accidents happen to align. So the question has the shape of a
**local–global principle for vanishing**: local cancellation is available everywhere; does a global
configuration exist? — and when it does not, *what is the obstruction?*

That is a Hasse-principle-shaped question about **counting** rather than about existence of points,
and there is no obstruction theory for it. In the arithmetic of varieties, the Brauer–Manin
obstruction plays exactly this role — a global reason why local solutions fail to glue. **The missing
field would be its analogue for exponential sums and vanishing configurations.**

**Its first theorem would be a rounding-defect bound.** The arc's sharpest structural finding (R66)
is that `d₀` is a classical analytic quantity composed with an arithmetic rounding:

> `d₀ = (w+1)` — the quadrature bound — **rounded up to a divisor of `n`**,

and the entire open residue is the gap between them, `w+2 ≤ s ≤ d₀−1`. The analytic bound and the
arithmetic constraint are *incommensurable*: one is continuous and does not know about divisibility,
the other is discrete and does not know about degree. **The field's first job is to control what lives
in the gap between a bound and its rounding.** That is a well-posed, finite, and currently unanswerable
question, and it is a good first problem for a subject.

---

## 4. What this is and is not

This is a **description of a hole**, not a field. Nothing here is a theorem; nothing here proves
anything about the prize. What it does is name, as precisely as the arc permits, why sixty-odd rounds
of importing tools from crystallography, mechanics, statistical physics, dynamics, cellular automata
and coding theory each returned the same answer: the tools are all calibrated somewhere else, and the
object sits in the one place none of them reaches.

The honest summary of the intuition is one sentence:

> **The band asks how little structure can hide beneath a resolution limit; symmetry gives one answer
> with a reason, luck might give a smaller one without a reason, and mathematics currently has no
> discipline whose business is the difference.**

**The prize is not proved.**
