# Colouring and cliques: a clean formulation, and one family closed before it is tried

*2026-09-17. Harness `experiments/ns1003fp_coloring.py` (`PASS G1 … G6`, 30 s, stdlib). Asked
whether the graph-theoretic angle can be *invented* into something. It yields a genuinely good
**formulation**, one small new lemma, and — the real output — a **theorem that closes the entire
family of weighting arguments**. **`(K1)` and the prize are not proved.**

---

## The graph

For `T ⊂ ℤ/H` (`H = 2h = 2^{k+1}`) and a layer `J`, let

> **`Γ(T,J)`** — vertices: the `J`-subsets of `T`; edges: `\{S,S'\}` with `σ(S') ≡ σ(S) + h \pmod H`.

The corpus's conflict graph `G1` lives at the **horizon** (`ROUND335`) and its Johnson graph
`J(n/2,t/2)` at the **vacuum**. `Γ` is neither — it is the graph of the keystone itself, and it does
not appear in the corpus.

## G1 — cliques carry nothing `[P]`

`c \mapsto c+h` is an involution, so `Γ` is a **disjoint union of complete bipartite graphs**
`K_{N_c,N_{c+h}}`. Verified: no edge lies inside a class, and no triangle exists.

> **`Γ` is bipartite, triangle-free, max clique `2`, chromatic number `2`.** Every clique and
> colouring invariant of `Γ` is constant. There is nothing for clique or chromatic machinery to
> measure.

That is worth knowing in advance: the Delsarte/Lovász/Schrijver apparatus the campaign built for the
**horizon** graph has no analogue here, because this graph is trivial as a graph.

## G2 — the content is the matching, and that is the two-power property `[P]`

$$e_J(T) = 0 \iff Γ(T,J) \text{ has a perfect matching.}$$

Verified on all `9\,926` cases at `H = 8, 16`. And the equivalence **itself** is where two-power-ness
lives:

> At `H = 6`, `T = \{0,2,4\}`, `J = 1`: `e_1(T) = 0` but `Γ` has **no perfect matching** — indeed no
> edges at all.

At a non-two-power conductor the sum can die by a mechanism (a `μ_3` coset) that the graph cannot
see. **So "vanishing = matching" is not a translation; it is the hypothesis.**

## G3 — the hypothesis is independence `[P]`

Let `M` be the perfect matching on `ℤ/H` joining `t` to `t+h`. Fold-injectivity says exactly that
`T` is an **independent set of `M`** — and there are exactly `3^h` of them (verified `h = 3,4,8`:
`27, 81, 6561`). So:

> ### `(K1)`: **independent below `⟹` unmatchable above.**

An independent set in a perfect matching downstairs forces its induced subset-sum graph upstairs to
have no perfect matching. That is the whole keystone, in eleven words.

## G4 — independence forbids single swaps `[P]` (new)

A single swap `a \to b` changes `σ` by `b-a`, so an edge of `Γ` at Johnson distance `1` needs
`b - a ≡ h` — an antipodal pair **inside `T`**. Hence:

> **Under the hypothesis, every edge of `Γ` has Johnson distance `≥ 2`: the matching may never use a
> single swap.**

Verified on every pair-free case, and distance-`1` edges do appear the moment `T` carries an
antipodal pair (`h=4`, `T=[0,1,2,4]`, `S=(0,1) \sim S'=(1,4)`). Small, but it is the one place the
hypothesis visibly constrains the graph.

## G5 — the colouring criterion is the banked corner lemma `[P]`

A colouring every matching must respect is constant on each `V_c \cup V_{c+h}`, so under a perfect
matching **every colour class has even size**. One class per residue mod `h` gives: `e_J(T) = 0`
forces every mod-`h` subset-sum count of the **fold** to be even — which is `ns1003ey`'s corner
lemma, here with a purely combinatorial parity proof rather than via the Frobenius identity.
Verified on every vanishing case.

## G6 — and the whole family of weighting arguments is closed `[P]`

This is the real output. Call `f` on the `J`-subsets **anti-invariant** if `f(S') = -f(S)` whenever
`σ(S') ≡ σ(S)+h` — the natural shape of any "find a weight the matching must negate" argument.

- **(a) `f` is forced to factor through `σ(S) \bmod H`.** Each paired class induces a *connected*
  (complete bipartite) constraint graph. Verified by an **exact rank computation**: the dimension of
  the anti-invariant space is `1` per paired class plus the free singletons, on 150 cases.
- **(b)** the total-sum functional on that space is exactly `f \mapsto \langle D, f\rangle` where
  `D_c = N_c - N_{c+h}` — the coefficient vector of `e_J(T)`.
- **(c)** hence **some anti-invariant weighting has nonzero total sum if and only if
  `e_J(T) \ne 0`.**

> **Every argument of the form "find a weight the matching must negate, then show the total is
> nonzero" is exactly coextensive with `(K1)`.** Nothing in that family can be stronger than the
> statement it is trying to prove.

This is the graph-theoretic analogue of `CM_BLINDNESS_20260917`: a whole family of attacks, closed
*before* it is tried, by one structural fact rather than by a run of failures.

---

## Verdict on "can you invent the math"

**What the angle gives:** the best short statement of the keystone we have (`G3`), a genuine
constraint the hypothesis places on the graph (`G4`), a second proof of the corner lemma (`G5`), and
a closure theorem that saves the next agent an entire direction (`G6`).

**What it does not give:** any new leverage. `G1` says the graph is too simple to carry clique or
chromatic information; `G6` says the weighting family is capped at the statement itself. What is left
is the matching question with the `μ_3` mechanism removed by hand — i.e. `(K1)`, restated.

The honest position: **this invents a vocabulary, not a theorem.** The one thing in it that could
grow is `G4` — the hypothesis acts on `Γ` by forbidding short edges, and a matching theorem sensitive
to *edge length* in the Johnson metric is not something the literature has. That is a real question
to pose, and it is the only place in this note where the hypothesis and the conclusion touch.

**Fence.** G1–G6 verified at the stated ranges; G6(a) by exact rank over `ℚ` on 150 cases, the rest
by construction. **`(K1)`, `(KS)` and the prize are not proved.**
