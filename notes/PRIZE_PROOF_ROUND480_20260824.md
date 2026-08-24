# PRIZE ROUND 480 — generating functions, automata, diagonals: the census is a walk in a finite graph, and its drift is a **joint spectral radius**

**2026-08-24. Analytical/symbolic only; no experiments.** Following the instruction that *building
and verifying act together on every rung*: the per-rung object must therefore be a **product** of a
constraint (verify) and a multiplicity (build) — i.e. a transfer matrix — and the census a product
of them over the rungs. Read through generating functions, automata and diagonals, that turns three
classical theorems onto the problem and gives the measured census drift a **name**.

Unlike R479's route, nothing here passes through the `e ↔ p` transform, so the precision
obstruction of that round does not apply.

---

## 1. Both halves at one rung, as a matrix `[P]`

R477's descent identity gives, at each rung, exactly two things:

- **verify** — the constraint `Σ_i ±ε_{2i+1}(U_b)·e_{j_b−i}(T_{b+1}) = 0`, a linear functional on the
  level-`b+1` window;
- **build** — the multiplicity, the free choice of `U_b` (which cells are half-used, and which point
  in each).

They act on the *same* rung and on the *same* data, so the rung's operator is their product:

> ### `M_{d}` = (constraint projector) ∘ (multiplicity weight), one matrix per digit `d` of the index, and the census is `u^{\!\top}M_{d_1}M_{d_2}\cdots M_{d_ν}v`.

This is R473's transfer product with its two factors named. The index digit `d` enters because one
descent sends `j ↦ (j−1)/2` (B73): **the rungs are the binary digits of the pencil index.**

## 2. The state space is finite — this is the width law `[P]`

For the product to be a genuine automaton the state must not grow. It does not, and the reason is
already proved: by the **width law** (item 30) the band width flows to the attractor
`ω^* ∈ \{2t, 2t+1\}`, so the descent never widens beyond a fixed bound.

> ### The width law *is* the statement that the census recursion has **finitely many states**. The tower is a finite automaton reading the binary digits of `j`, and the census is a **weighted walk in a finite graph** — the automaton's transition graph.

That is the graph the problem actually contains: not an incidence graph or an expander, but the
**de Bruijn-style digit graph** whose vertices are band states and whose edges are rungs.

## 3. Three classical theorems now apply

**(a) Christol.** A power series over `𝔽_2` is **algebraic** over `𝔽_2(x)` iff its coefficient
sequence is **2-automatic**. Every mod-2 datum in this program is manifestly 2-automatic — Lucas
patterns, the tie set `R = \{i : \binom{w−1}{2i}\ \text{odd}\}` (B75), the kill criterion (B76, a
Boolean function of the digits of `w−1, p_1, j_1`), the depth law's `τ(j)`. Hence:

> ### The census's mod-2 pattern is **algebraic** over `𝔽_2(x)`, of bounded degree.

This is precisely the object BCIKS20's method needs and our frame lacked: *one algebraic object with
a degree*. (The BCIKS transfer note ranked "bound one object rather than censusing" first; Christol
supplies the object, in the digital frame, for free.)

**(b) Furstenberg–Deligne diagonals.** Pascal mod 2 is the coefficient array of the **rational**
function `1/(1 − x(1+y))` over `𝔽_2`, and the tower's first digit `∏_b(1+X^{2^b})^{|U_b|}` is a
digit-weighted product of such. Diagonals of rational power series are algebraic (Furstenberg;
Deligne in char `p`, any number of variables). So the *extraction* of our conditions from the
two-variable array — which is what "read the coefficient at index `d`" means — is a **diagonal**, and
algebraicity is automatic. Diagonals are the technique that converts the two-variable census array
into the one-variable algebraic object of (a).

**(c) 2-regular sequences (Allouche–Shallit).** A sequence is **2-regular** iff its 2-kernel spans a
finite-dimensional space, equivalently iff `a(n) = u^{\!\top}M_{d_1}\cdots M_{d_k}v` for finitely
many matrices indexed by the binary digits of `n`. §1–§2 say the census has exactly this shape.
Counts are not automatic (they take infinitely many values) but they *are* regular — the right
notion for counting rather than for patterns.

## 4. The payoff: the measured drift is a joint spectral radius `[reformulation]`

For a 2-regular sequence, `\log a(n)` grows **linearly in the number of digits**, with slope
`\log_2` of the **joint spectral radius** `ρ_{\mathrm{JSR}}(\{M_0, M_1\})` of the transfer matrices.
And the chain's central empirical quantity is exactly a per-digit slope:

> `\log_2(|Bad|/\text{crystal})` measured `−0.637` at `n = 16` and `+0.475` at `n = 32` — **`+1.11`
> bits per doubling**, i.e. per additional binary digit (R453).

> ### The census drift is not an empirical curiosity: it is `\log_2 ρ_{\mathrm{JSR}}` of an explicit finite matrix family. The answer point is decided by whether that radius clears a threshold.

Three consequences, and they change what "finishing" means:

1. **The extrapolation becomes a computation.** The chain has been extrapolating a slope from two or
   three lengths and calling the result a bracket. A joint spectral radius is an *intrinsic* quantity
   of the matrices — bounding it above settles safety at the answer rung with no extrapolation, and
   bounding it below settles the attack one rung down. **This is the route from bracket to
   determination.**
2. **It is the right kind of hard.** JSR is not generally computable, but it is *approximable from
   both sides* (Gripenberg / ellipsoidal norms give converging upper bounds; periodic products give
   lower bounds), and — decisively for us — **a lossy upper bound suffices at the answer rung**,
   where the chain has repeatedly noted tens of bits of room.
3. **It is not blocked by the vacuity theorems.** Those forbid growth-rate estimates on the *field*
   objects (the transfer matrix `[[A,yB],[B,A]]` is marginally stable, RD note §4). The matrices here
   are the **counting** matrices — nonnegative integers, with a genuine rate. No contradiction: the
   arithmetic is neutral, the combinatorics is not.

## 5. Both directions, once more

MSD-first and LSD-first readings of the digit string are the two directions of the tree — verifying
from the root, building from the leaves — and they give two a-priori different kernels. Requiring the
sequence to be regular in **both** directions with the same finite state space is a genuine rigidity,
and it is the automaton form of "all rungs are equally rigid" (R447). Operationally it says the
transfer family must be simultaneously contractible from either end, which is exactly the hypothesis
under which JSR upper bounds are cheapest to certify (a common quadratic Lyapunov norm).

## 6. Owed

1. **Write the matrices.** The state space is bounded by the width attractor; the entries are the
   constraint projector's rank data and the multiplicity `4\binom f2`-type factors already computed
   (B63). This is finite bookkeeping, not new mathematics.
2. **A common norm.** Exhibit one norm in which every `M_d` contracts by the required factor — that
   *is* the safety proof at the answer rung, and it is a lossy statement.
3. **A periodic product** realising the lower bound — that is the attack one rung down, and it is a
   *construction*, matching R472 §5's finding that the tight side wants an exhibition rather than a
   bound.

## Fences

§1–§2 restate proved items (R477's identity, item 30's width law) in automaton language; the
finiteness of the state space is the width law and nothing more. §3 cites classical theorems whose
hypotheses are met by the mod-2 data. §4's identification of the drift with a joint spectral radius
is a **reformulation**: it is what 2-regularity predicts and it matches the measured slope, but
2-regularity of the *count* (as opposed to automaticity of the *pattern*) is not proved here, and no
JSR bound is computed. **The prize is not proved.**
