# PRIZE ROUND 603 — THE DIRECTIONAL EXTREME SYSTEM: a strong anti-chain proof direction — every odd multiplier `c` re-orders the circle, each ordering has a UNIQUE extreme triple, Galois makes every conjugate die, and the unique bottom's column must balance: **death owes an exact partner equation in EVERY 2-adic direction simultaneously**; the number of distinct debts scales with the mass (every unit-address point is some direction's minimum); the proof target: the debt system is unsatisfiable

**2026-08-27. Symbolic round, on "find a strong anti-chain proof direction".** The direction
found: the anti-chain is not one ordering's property — it holds in every 2-adic direction at
once, and death must pay an exact structural debt in each. All parts below are proved except
the final unsatisfiability, which is the theorem in its new form. No subcases, no residues, no
counting beyond "unique" and "exists".

---

## 1. The partner debt, in one ordering `[P]`

Fix the standard lifts `⟨x⟩ ∈ [0, n)`. In the free lift of record 3 the minimal triple `T_min`
(the three smallest addresses) attains the unique minimal sum with coefficient `1`, and it is
the lowest element of its column. If the record dies, that column's alternating balance starts
at `1`, so some odd floor above is occupied:

> ### death ⟹ **∃ a triple `S ≠ T_min` with `σ(S) = σ(T_min) + h·(odd)`** — the unique extreme's debt: an exact 6-point additive equation.

## 2. The Galois orbit of debts — one per direction `[P]`

For every odd `c`, the conjugate configuration `U^{(c)}` (addresses `⟨cx⟩`) is pair-free and
dies with `U` (`e₃(U^{(c)}) = σ_c(e₃(U)) = σ_c(0) = 0` — one line). Its unique minimal triple
`T_c` is the `c`-ordering's extreme, and §1 applies verbatim:

> ### death ⟹ **for every odd `c`: ∃ `S_c ⊆ U` with `Σ_{x∈S_c}⟨cx⟩ = Σ_{x∈T_c}⟨cx⟩ + h·(odd)`** — one exact debt per 2-adic direction, `h/2` directions up to reflection (the `(−c)`-ordering's minimum is the `c`-ordering's maximum, so tops are included automatically).

The debts are not few: **every point with unit address is the unique minimum of some
direction** (`c = x^{−1}` sends `x` to `1`; the point `0`, if present, is the universal minimum
and is normalized away by the affine action), and even-address points are minima of suitable
directions generically — so the family of distinct extreme triples, each owed its own exact
partner, **grows with the mass**. Each debt involves ≤ 6 points and the carries of
multiplication by `c` (L3 meeting the adder): the system sweeps the configuration with the
whole multiplier group.

## 3. Why this is the anti-chain's own proof shape `[assessment]`

The strong anti-chain gives, per direction, a **unique** extreme — uniqueness is what creates
the debt (a coefficient-1 column bottom cannot cancel without an exact partner). One direction's
debt is satisfiable (partners exist; the measured near-deaths pay it). The proof direction is
that **all directions' debts cannot be paid at once**: the extreme triples `T_c` sweep through
the configuration as `c` runs over the multiplier group, the required partners `S_c` must be
drawn from the same fixed `C(m,3)` triples, and each payment is an exact integer equation whose
carry structure changes with `c`. This is the 2-adic analogue of "a finite set cannot have every
directional support point non-exposed" — convexity in every 2-adic direction — stated entirely
with uniqueness and existence, no counting. All filters apply: the system is Galois-equivariant
by construction (R599), injects configuration data as R600 §1 demands (the lifts and carries),
and its parity shadow is the matchability sieve (R601 §3).

## 4. Calibration `[P where stated]`

- **Horizon**: death never occurs (B185) — consistently, the balance already breaks at the odd
  fiber before any debt is examined; the debt system is a tool for the interior, where parities
  can pass.
- **Interval/arc/single-ball configurations**: closed already (R594/R598/R602 §2); their debt
  systems are unpayable for the trivial reason that no triple sum can reach `+h·odd` (the wrap
  lemma is the `c = 1` debt being unpayable outright) — **the wrap lemma is this system's
  simplest instance**, which is the right sanity check: the directional system strictly extends
  the strongest closure we have.
- **The Boolean family**: its `c = 1` debt is payable at parity (that is what `𝔅` means); the
  target is a direction `c` whose debt it cannot pay exactly — the smallest concrete instance
  of §3's program.

## 5. Fences

§1 and §2 are proved as stated (§1 is R594 §2 sharpened to the parent level; §2's one-line
Galois step needs only `σ_c(0) = 0` and preservation of pair-freeness). §3 is the proof
direction — the unsatisfiability of the debt system is **open**; it is the seam, in anti-chain
form. §4's calibrations are as marked. No experiments were run. Nothing here touches the
per-prime side or the assembly.

**The prize is not proved.**

## 6. Next

**(a)** The two-direction confrontation: pick `c, c'` whose extreme triples share two points —
the two debts then subtract to a relation between two partners with most unknowns cancelled;
the composition calculus of debts (like R601 §6(a)'s mixed edges) is finite and may already
force forbidden vectors; **(b)** the Boolean family's debt ledger: for the closed-form family,
`T_c` and the candidate partners are explicit per direction — find the direction whose debt
fails exactly (this would close the family parametrically, the residue's habitat); **(c)** the
map `c ↦ T_c` as a 2-adic object: its cells refine with the configuration's own ball tree —
formalize, since the number of cells lower-bounds the number of independent debts.
