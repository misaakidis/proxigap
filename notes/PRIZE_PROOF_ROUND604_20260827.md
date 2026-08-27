# PRIZE ROUND 604 — THE ADDRESS OF A WORD, AND THE FILTERED DIRECTIONS: the address is the discrete log, its bits are the tree path, and the WORD IS THE LAST BIT-LAYER (twins split at the final branching — the Poincaré-disk picture is exact); the direction group carries the RAMIFICATION FILTRATION (`c ≡ 1 mod 2^t` acts trivially to depth `t`), its deepest element `c = 1+h` IS the odd-class word-flip, so **the sign phase is the deep end of the directional debt system** — one system, shallow directions constraining supports, deep directions constraining words

**2026-08-27. Symbolic round, answering "what gives the address of a word?" and following R603.**
The answer produces a theorem: the debt system of R603 is filtered by depth, and the campaign's
two-phase structure (Boolean, then signs) is the shallow/deep decomposition of one directional
system. All computations below are one-line and were double-checked (`(1+h)x = x + h·(x mod 2)`
etc.).

---

## 1. What gives the address `[P]`

A configuration point is `ζ^y`: **the address is the discrete logarithm** with respect to the
chosen generator. Its binary bits, low to high, are the path down the ball tree (which
half-ball at each level); the support determines all bits but the last; **the word is the last
bit-layer** (`y = c + h·w_c`). The Poincaré-disk picture is exact: leaves are boundary points,
distinct leaves have distinct addresses, the ultrametric is "depth of last common branching" —
and **antipodes are twins**: boundary points whose geodesics travel together the whole way and
split only at the final branching (2-adically *nearest*, the inversion of the Euclidean
picture). Pair-freeness = no chosen leaf has its twin chosen. Three banked facts become
geometry: the fold erases exactly the last bit (why squaring loses the word), the Boolean
window is sign-blind (mod 2 sees paths, not the last branching), and the residue lives in the
sign sector (the last layer is the only place parity cannot reach).

## 2. The ramification filtration of directions `[P]`

The direction group (odd multipliers) is filtered by `c ≡ 1 (mod 2^t)`: such `c` fixes the
first `t` bit-layers of every address (acts trivially to depth `t`) and twists only deeper
layers. Its deepest nontrivial element:

> ### `c = 1 + h` sends `x ↦ x + h·(x mod 2)` — it **fixes every even address and twins every odd one: multiplication by `1+h` IS the word-flip on the odd cell class.** Conjugating by an odd translation (affine, death-preserving) gives the even-class flip; together they generate the parity-class word-flips, whose product is the global twin flip.

Consequence checked for coherence: death at rung 3 is invariant under parity-class word-flips —
which is exactly R579's banked fact that each child's *global* flip is invisible one level down.
The deep directions act on words as **subtree flips**; no finer flip is in the group (correctly
so — otherwise death would be word-independent, contradicting the sign phase's existence).

## 3. THE FILTERED DEBT SYSTEM `[P]`

R603's debts — one per direction — now sort by depth:

> ### **shallow directions reorder the support globally and their debts constrain the support** (the `c = 1` debt is the wrap lemma; the Boolean phase is the shallow band); **deep directions (`c ≡ 1 mod 2^t`, `t` large) re-address only within fine balls and their debts constrain the word** — the sign phase is the deep band of the same system. The campaign's two-phase structure is the shallow/deep decomposition of ONE directional debt system, and the ramification filtration of the direction group is the tree depth itself.

This unifies: the extreme triple `T_c` of a deep direction differs from `T_1`'s only by
word-level re-addressing, so deep debts are exact sign-sector equations on an
otherwise-pinned extreme — precisely the missing layer that kills the Boolean survivors
(B166/167 verify exactly this at small conductors).

## 4. The intuition for the open lemma `[the requested answer]`

In the disk: death demands that the cloud of `C(m,3)` sum-points pair off entirely into
**twins** — the finest possible coincidence, agreement to the last branching. Twins are
direction-stable (the twin relation commutes with every direction — `h·c ≡ h`), but **extremes
rotate**: each direction exposes a *unique* vertex of the cloud (the anti-chain), and the
vertex's twin-conspirator is an interior point pinned by an exact equation whose carry
structure changes nonlinearly with the direction. Paying every direction's debt would make one
finite cloud simultaneously twin-aligned in all 2-adic directions:

> ### **a finite set with a unique exposed vertex in every direction cannot be a perfect union of twins** — rigid last-bit coincidences versus direction-swept extremes. The open lemma is this incoherence statement; the filtration (§3) says its shallow half is largely proved (wrap, Kummer, parity) and its deep half is the sign phase on the Boolean survivors.

## 5. Fences

§1–§3 are proved as stated (one-line computations, displayed or immediate; §2's coherence
check against R579 passed). §4 is intuition — the incoherence statement is the open lemma, not
a theorem. No experiments were run. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The first deep debt, in closed form: for `c = 1 + h`, the extreme triple is `T_1` with
odd-address points twinned — write its debt equation against `T_1`'s and subtract: the
difference is a pure word-sector equation on an explicit 6-point window — the smallest exact
sign-phase constraint the system produces; **(b)** run (a) on the Boolean family (its supports
and extreme triples are closed-form): one failed deep debt closes the family's habitat
parametrically; **(c)** the middle band: directions `c ≡ 1 mod 2^t` for intermediate `t`
interpolate — formalize the band decomposition of the debt system against the digit layers
(they should match one-to-one with R588's digit–depth correspondence).
