# Gauge and algebraic-group framings — better language, and one sharp diagnosis

*2026-07-26. Prompted by the Lie-group and gauge-theory pointers. Both land on structures the
corpus already has; neither yields a new theorem. But the gauge framing **names the open problem
exactly**, and it makes clear *why* it is hard. Companion:
`physics_transfers_with_the_hamiltonian.md`.*

---

## 1. Algebraic group — exact, and it is the type stratum in standard language

Not an analogy: our object *is* an algebraic group.

| our object | standard name |
|---|---|
| `μ_n ⊂ F_p^×` | the `n`-torsion `ker[n]` of the multiplicative group `𝔾_m` |
| the fold `x ↦ x²` | the **degree-2 isogeny** `[2] : 𝔾_m → 𝔾_m` |
| the fold tower (G4's "RG flow") | the tower of isogenies `μ_{2^v} → μ_{2^{v−1}} → …` |
| `lim_← μ_{2^v}` | the **2-adic Tate module** `T₂(𝔾_m) = ℤ₂(1)` |
| `f = ord_n(p)`, the `[THM]` type invariant | the image of **Frobenius under the cyclotomic character** on `T₂(𝔾_m)` |

So the whole *type stratum* — splitting chart, `f`-spine, `(ε,t)` fingerprint — is the cyclotomic
character mod `2^v`. `[EXACT]`

**Value:** presentation, not proof. This is the language a number theorist would expect, and
"`μ_n` is a 1-D lattice on the circle" is the same statement about the discrete subgroup of `U(1)`.
No new theorem follows. Lie theory proper (continuous groups, exponential map, curvature) does
**not** apply — every symmetry here is finite.

---

## 2. Gauge — already in the corpus, and it names the open problem

`submission_stark_prime_admissibility.md` §806 already uses the word correctly:

> *"the divisibility observable depends on `α_τ` only through its odd ideal `𝔞_τ`; the full **gauge
> group** is `Γ` extended by unit multiplication and `π`-powers"*

Translating this session's objects:

| gauge notion | our object |
|---|---|
| gauge group | `𝒪^× × π^ℤ`, extended by the Aut action (scaling × translation) |
| gauge-invariant observable | the odd ideal `𝔞`, equivalently "does `p` divide the norm" |
| gauge fixing | choosing a canonical orbit representative — literally `c1_canonical_reps.py` |
| **`T`** | **the number of gauge orbits** at a hot prime |
| (E5′), refuted | the claim that the gauge action on `S` is free up to torsion |

### The diagnosis this yields

`S` — digit vectors that are `1_A − 1_B` with `|A|=|B|=3` — is **not gauge-invariant**. Multiplying
by a unit or by `π` leaves the ideal alone and destroys the multiset shape. So:

> **We are asking a non-gauge-invariant question (is there a *sparse* generator?) about a
> gauge-invariant object (the ideal).** `T` counts the ideals in a Galois orbit that happen to
> admit a sparse generator — and "admits a sparse generator" is precisely the part no
> gauge-invariant argument can see.

That is the cleanest statement of the obstruction produced anywhere in this thread, and it
explains the pattern of failures in one line:

- `𝔽₂`/automata see the valuation `v₂` — a **gauge-invariant** datum (it is `v_𝔭` of the ideal) — so
  they close that coordinate completely;
- ESS, Amoroso–Dvornicich, and unit-rigidity attack the **gauge group** itself, and fail because
  the group is large (rank `n/4−1`) and its action on `S` is not free — (E5′) is false;
- what remains is the **gauge-non-invariant** predicate, and nothing that respects the gauge
  symmetry can reach it.

### The constructive reading

Either find a **gauge-invariant proxy for sparsity** — some function of the ideal alone that
detects representability by a 6-term vector — or accept that `T` must be attacked by explicit
gauge-fixing, i.e. by enumeration over a slice. Everything that worked this session (the canonical
enumerator, the direct orbit counts) was gauge-fixing; everything that failed was an attempt to
stay gauge-invariant.

`[DERIV — a diagnosis, not a theorem]`

---

## 3. Scorecard

| pointer | verdict |
|---|---|
| Lie group | **exact but presentational** — `𝔾_m`, isogeny tower, Tate module, cyclotomic character = the type stratum. No continuous-group content applies. |
| Gauge theory | **already in the corpus, and diagnostic** — `T` = gauge-orbit count; the obstruction is that sparsity is not gauge-invariant. |
