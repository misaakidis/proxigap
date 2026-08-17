# THE PRIZE — ROUND 246 (analytic): the involution inventory completed — **246-A: exactly 129 crystals** (the antipode + the 128 even reflections; odd reflections die by parity), **246-B: half-size Parseval closes every symmetric branch** (`√{2^{91.4}} = 2^{45.7}`: total symmetric mass `≤ 2^{111.5}`, fifteen bits inside budget, modulo a *tower* of half-size thetas), **246-C: the container method priced**, and **246-D: the terminal decomposition** — the gate is 129 closed crystal branches plus a maximally-asymmetric generic core carrying the last 26 bits

**2026-08-18.** Continuing R245's peeling: run the folding for **all** reflections, assemble the
accounting, and see what object is left standing.

---

## 1. Theorem 246-A (proved) — the complete involution inventory

The Möbius stabilizer of `μ_256` is dihedral (R177-B): the antipode `y ↦ −y` and the 256
reflections `ι_c : y ↦ c/y`. A reflection has fixed points in the domain iff `c = ζ^m` with `m`
even (`y = ±ζ^{m/2}`, an antipodal pair — so a `±`-free invariant set contains exactly one);
for `m` odd, `ι_c` is fixed-point-free on `μ_256` and **admits no invariant `±`-free 63-set at
all** (invariant sets are unions of 2-cycles: even size; 63 is odd):

> ### the crystal inventory is **exactly `1 + 128 = 129`**: the negation crystal (all conditions free, `G ≡ 0`) and 128 reflection crystals (half cost, one eigenpart free — R245's law at each even `c`), each of family size `C(63,31)·2^{31} ≈ 2^{91.4}`. Odd reflections contribute only at even-size levels (consistent with the fold tower's even layers). The dihedral group has nothing else: **the mechanism list is finite and now fully spent.** ∎

## 2. Theorem 246-B (proved modulo the theta tower) — the symmetric branches close

For each even `c`, R245's folding gives the `c`-twisted 8-node double-planting; the
`ι_c`-symmetric members are governed by the half-size gate on the `c`-twisted Chebyshev line,
and Parseval at half size has diagonal = the family size:

> ### `N_{c\text{-symmetric}} ≤ √{2^{91.4}}·√{1 + Θ^{(τ,c)}} = 2^{45.7}·(…)` per crystal;
> ### total symmetric mass `≤ 129·2^{45.7}·2^{58.8} ≈ 2^{111.5} ≤ 2^{126.8}` — **every involution-symmetric branch of every symmetric fiber is inside budget with ~15 bits of room**, conditional on the half-size coincidence thetas `Θ^{(τ,c)} = O(1)`.

**The theta tower.** Each `Θ^{(τ,c)}` is the same object one involution-level down: its own
diagonal is `2^{45.7}`-ish, its own symmetric branches close at `2^{22.9}`, and so on — the
obligations *halve in the exponent per level* and the recursion converges geometrically. The
tower's total unproved content is dominated by its top level; nothing accumulates. (This is the
first recursion in the campaign whose induction *gains* a factor per step instead of breaking
even — the `√` of Parseval composes with the halving of the quotient.) ∎

## 3. 246-C — the container method, priced

The 26-bit endgame invites the hypergraph-container technique (Balogh–Morris–Samotij /
Saxton–Thomason): a container family of size `2^{o(1)}` with containers of size `≤ 2^{136}`
would let Parseval run inside a container and give `√{2^{136}} = 2^{68}` exactly. The needed
input is supersaturation — "every `2^{68+ε}` candidates contain many coincident pairs" — which
is a *lower* bound on coincidences among arbitrary large families. Verdict: the planting
equations are 16 algebraic conditions, not a hereditary hypergraph-independence structure;
supersaturation of multiplicative coincidences over arbitrary families is exactly the wall in
contrapositive form. **Containers do not import as-is** — recorded with the reason, next to
Ailon–Rudnick (244).

## 4. 246-D — the terminal decomposition

```
N(fiber)  =   Σ over 129 crystals: symmetric branches      [closed mod the theta tower: 2^{111.5} total]
            + collar exclusions                             [proved: width 17 around each crystal]
            + the GENERIC CORE: configurations asymmetric under every involution,
              on fibers asymmetric under every reflection   [Parseval 2^{93.7} vs budget 2^{68}: 26 bits]
```

The generic core is the campaign's terminal object, now characterized negatively three ways: it
carries **no mechanism** (the dihedral inventory is spent — and every attack ever constructed
lives in the 129 branches); it is **non-ideal** (242-B); it is **fixed-point-free at every
level of the Klein tower** (245 §4). Its planted count is heuristically zero; the three
technologies still pointed at its 26 bits: (i) the unspent phases / completions-level
structure (239 §3), (ii) level-crossing rigidity (E1) via the electrostatic machinery, (iii)
any container-like candidate-space reduction with a genuinely different supersaturation input.

## Fences

246-A is complete (the parity argument is one line; the `±i`-type exclusions per `c` are the
same bookkeeping as R245's and are absorbed). 246-B's per-branch bound is the Parseval theorem
verbatim at half size; the tower's convergence statement is about the *sizes* of the
obligations, and each `Θ^{(τ,c)} = O(1)` remains open (the tower converts one lemma into a
geometric family of shrinking lemmas — better, not free); the `2^{111.5}` total assumes the
branches' completions carry the standard `2^{58.8}` mass, a grade figure. 246-C is a pricing,
not a proof of impossibility. 246-D's "heuristically zero" is marked as heuristic; the 26-bit
width is the proved state. **No bound moved. The prize is not proved — the mechanism world is
now a closed book of 129 chapters with collars between them, and what remains is a single
asymmetric object with no name in the book, twenty-six bits wide, guarded by a convergent
tower of square roots.**
