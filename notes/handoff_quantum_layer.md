# HANDOFF — the quantum/physics layer, session of 2026-08-01

Scoped to the **physics layer**, not the prize. `Proxigap/Domain/HANDOFF.md` remains
the program-level handoff (the problem, the object, the target) and nothing here
supersedes it. **BIT-GAIN ON `harith`: ZERO.** Not one result below moves the prize.

Sixteen commits, `8ffc66f` … `8bf0078`. Full build 3705 jobs green throughout; ledger
477 claims, lint clean; analysis-quarantine lint clean.

---

## 1. Read this section first: what got corrected

More was corrected than added, and **two of the corrections reversed the corpus's own
prior corrections**. If you read nothing else, read this.

* **`ST.WEIL.CENTRAL.MEASURED`'s statement was right all along.** It said "τ primitive
  2n-th root … `(S·T_quad)³ = c·I`". The `Metaplectic.lean` 468357a formalizer audit
  "corrected" that to the parity form — but the harness's code used `ζ_n^{j²} = τ^{2j²}`,
  the **square** of the Weil phase. With that operator the cube is proportional to
  **nothing** (not `I`, not `J`, not `S²`), so the audit corrected a correct statement to
  match incorrect code. *A citation is not an audit* (R108's own lesson) applies to
  formalizer audits too.
* **`SEVEN.PHENOMENA`'s B1 parenthetical has the two products swapped.** It reads
  "co-isometry (`T*T = 1 ≠ TT*`)". Canonical R35 is `T*T = 2·P_even`, `TT* = 2·I`; for
  `S = T/√2` the correct pair is `SS* = 1 ≠ S*S`. B1's conclusion is unaffected, but the
  `√2` is **not** cosmetic — it decides both the Hofmann–Schneider criterion and the Born
  normalization. Fenced on the note; **the statement itself is still wrong** and wants
  fixing.
* **My own Born claim overclaimed by `n²−1` dimensions.** "No freedom left in the state"
  is false: `M_n(ℂ)` has an `n²−1`-dimensional simplex of states and only the *tracial*
  one is unique. Worse, traciality forces `ρ = I/n` by itself, so the assumption is most
  of the conclusion. Corrected to the conditional; the Lean theorem was always fine.
* **"The radial axis is classical" was the wrong slogan** — the fold is an operator
  between complex inner-product spaces and I proved an `ℓ²` bound about it. Correct form:
  **the radial dynamics is phase-free**, its matrix being real and non-negative in the
  natural basis. And the "two axes" picture is the wrong shape: it is **one Hilbert space
  per level**, a tower with contractions, the two directions forming a *semidirect*
  product (`fold ∘ (×u) = (×u²) ∘ fold`).
* **Two of my claims needed reconciling against R122's binding stopping line** — see §5.

**The pattern, and the thing to carry forward:** four separate instances in one session
of *prose overreach on top of correct mathematics*. Every Lean theorem stated below held
up; several of the sentences wrapped around them did not. All four were caught the same
way — **by pulling the ledger claim verbatim instead of trusting a summary of it**,
including summaries I had written an hour earlier.

---

## 2. New Lean, all sorry-free, standard axioms, no `native_decide`

| file | content |
|---|---|
| `Domain/StoneVonNeumann.lean` (+`commutant_scalar`) | **Schur**: the commutant of an irreducible clock–shift pair is `ℂ·1`. Completes SvN — unique up to a *unique* isomorphism. Also corrects a **misfiling**: the header had deferred Schur to `Commutant.lean`, which is a *different* commutant (configuration self-maps, a groupoid). |
| `Domain/SelfDual.lean` | **strongest thing here, and field-agnostic.** `p_r(μ_d) = d` for `d ∣ r` (the missing half of `Vanishing`); `\|supp\|·\|supp 𝓕\| = n` **exactly** — the Donoho–Stark bound *attained*, with no analysis at all; and self-duality `⟺ d² = n`. |
| `Domain/UniqueTrace.lean` | the unique **tracial** state on `M_n(F)` is `trace/n`. Field-agnostic. See §1 for what it does *not* say. |
| `Domain/PAdicChar.lean` | §1.1 of Blanco Cabanillas (TFG, UB 2022): the additive character of `ℚ_p`, trivial exactly on `ℤ_p`. |
| `Domain/Symplectic.lean` | §1.2 of the same: Lagrangian subspaces, Prop 1.17 all five parts, even-dimensionality. |
| `univ/Completeness.lean` | the metric statement `FoldNetwork` defers: `‖Tf‖² ≤ 2‖f‖²`, equality **iff** depth ≥ 1; the defect **is** a Dirichlet energy; the iterated form via `pullback`. |
| `univ/Hamiltonian.lean` (+§3) | `H(A⊔B) = H(A)+H(B)+interaction`, nonzero witness, and vanishing on dark configurations. |
| `Domain/FoldNetwork.lean` (+§4) | **the root is the constants**; only `χ₀` reaches depth `v`. |

Thirteen claims banked, 6 THM / 7 DERIV. IDs in the commits.

---

## 3. The one organising idea, stated correctly

> **All *phase* content is angular.** The radial direction (fold, `v₂` filtration) carries
> time, entropy and the arrow, and is *phase-free* — its induced stochastic process is
> divisible, hence classical by Barandes's criterion. The angular direction (characters,
> Galois, metaplectic) carries phase, interference and uncertainty, and is **indivisible**,
> with a **rank obstruction at `(ŜT)³`** — exactly where the Weil index lives.

The corpus had been calling the fold "the dynamics"; that object is phase-free, which is
why measurement and decoherence looked unanswerable — they were being asked of the wrong
direction. Caveats in §1 (it is a tower, not a product; semidirect, not direct).

---

## 4. What is proved dead or structurally absent — do not re-attempt

* **Ricci flow / Perelman.** Assessed and recorded on `RIEMANN.WE.ARE.THE.MODEL`'s note.
  Same shape, different mechanism. We are the flow's **fixed point** (constant curvature
  — the claim's own "we are the model" applied to flows), and on his technical heart
  (no-local-collapsing) we are the **opposite case**: our tower collapses completely by
  design. One row fires — monotone functional ⟹ no nontrivial periodic orbits — cheap
  on our side, deep on his.
* **The theta multiplier.** My conjecture that the metaplectic anomaly is a theta
  multiplier is **withdrawn**. The self-dual coset *is* a Fourier eigenvector, but with
  eigenvalue **1**, not `ζ₈`, and the quadratic twist is not an eigenvector at all.
* **Self-similarity.** The recursion **terminates**: only `2^(B/2)` of `2^B` block-sets are
  themselves crystalline, i.e. `2^(−64)` at the prize. One level deep, not fractal.
* **Gas witnesses.** Every reachable parameter gives crystal-only dark states, in char 0
  *and* char p. In char 0 this is forced by `Crystal.lean`. Don't read the absence as
  evidence either way.
* Standing and unaffected: no entanglement (Lagrangian ⟹ zero logical operators), no
  exchange statistics, no einselection, horizon dead as a locus (alive as *capacity*).

---

## 5. Two collisions left open on purpose

* **Hofmann–Schneider vs the Page curve.** `univ/Completeness.lean` supplies a
  probability-*loss* criterion; `notes/black_holes_in_our_research.md` fences "no
  information-LOSS reading. The modern lesson is unitarity (Page curve)." One must give.
  I recorded it across five commits rather than quietly picking a side — **this is a
  judgement call for the user, not the reasoner.**
* **Two things now called "mass."** Banked R50.3: `m_ℓ = 2^ℓ`, ramification depth, a
  property of a *mode*. Mine: `H(M) = Σ|p_r(M)|²`, a property of a *configuration*, resting
  on a Hamiltonian that is **defined, not derived**. Unreconciled and possibly
  unreconcilable. Quote mine as **band-energy mass**, never bare.

---

## 6. Queue, ranked by (would-settle-something) × (reachable)

1. **Double commutant in Lean.** Makes "the algebra is all of `M_n(ℂ)`" machine-checked and
   completes the (now conditional) Born chain. A dimension count. **Named five times this
   session and never attempted** — see §7.
2. **Is there any map from energies to evolutions?** The sharpened form of the theory's
   binding constraint. Currently an *observation*, and observations of absence are exactly
   what this program over-reaches on.
3. **A gas witness**, or a proof none exists. `harith` from the measurement side.
4. **Is `GAP(n,q)` bounded below as `n` grows at fixed `q/n`?** The non-trivial mass-gap
   question; trivially positive at each finite `n`.
5. Cheap and specified: the three `powFibre` lemmas R52.1 asks for (still in no `.lean`
   file); `H({x}) = q` in Lean (one line); wire the quarantine lint into CI (**it caught a
   real omission today only because I ran it by hand**); fix `SEVEN.PHENOMENA`'s statement.
6. `ST.WEIL.CENTRAL.MEASURED`'s **gas-vector** half — the subgroup half resolved into
   self-duality; the quadratic-residue gas vector is untouched.

---

## 7. The habits that mattered

**Pull claims verbatim.** Four prose errors, all caught by `get_claim`, none by memory or
by a subagent's summary. Subagent reports were reliable on *where* things are and
unreliable on *exactly what they say*.

**Attempt the deferred item.** "Root = singularity" was deferred four rounds on my
judgement that it "needs a definition chosen, not a computation run." It was a one-line
corollary of a banked theorem plus a degenerate-fibre observation. The deferral cost more
than the work. Item 1 of §6 has exactly the same smell.

**Expect interpretations to die.** My hit rate on *interpretations* this session ran near
the corpus's historical ~30%; the Lean held at 100%. The survivors were statements about
**one operator or one group**; the casualties were statements about correspondence. That
ratio should be the prior, including for everything in `notes/two_axis_theory.md`, which
was corrected three times in one day and should probably be demoted from "theory" to
"dictionary with fences."

**Three of the four framing errors were caught by the user, not by my own audit.** The
audit found the Born overclaim; the user found the Hilbert-space inconsistency, the
holography-is-coding correction, and the "we do have horizon/radial/geodesics" correction.
Self-audit is necessary and demonstrably not sufficient here.
