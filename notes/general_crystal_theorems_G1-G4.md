# The four general theorems of the information-crystal class (G1–G4)

*2026-07-22, general-theory agent. Charge: upgrade the paper's general-theory part (Part I / the
"crystal class") from definitional to theorematic by proving/assembling four Tier-1 results about
the crystal CLASS, each with full provenance. These are class-level statements (what an
information crystal IS, what its symmetries are, what its defect physics is), distinct from the
in-strip quantitative theorems T1–T5 of `paper_v2_skeleton.md`, which are statements about one
crystal at one radius. Written as self-contained notes (the skeleton narrative is being revised to
a journey structure); intended to feed Part I's fundamentals F1–F2 and §11 comparative
crystallography.*

*Tag key (charge-mandated): **[THM Lean]** = machine-checked in `Proxigap/`; **[THM audited]** =
adversarially re-derived in the corpus; **[THM literature: cite]** = a published theorem used as a
black box, cited exactly; **[DERIV new]** = a derivation first assembled in THIS note; **[VERIFIED
at source]** = fetched and read (this session or a source-audit that read the PDF);
**[VERIFIED, corpus]** = re-used from an in-repo source-audit; **[MEASURED]** = numeric. Terminology
follows `paper_terminology_policy.md` + all amendments; physics-forward names are glossed by the
standard NT/coding term on first use so either terminology outcome applies mechanically.*

---

## 0. Orientation: what these four theorems are, and their one shared engine

A **multiplicative information crystal** is the pair `(RS[𝔽_p, μ_n, k], μ_n)` — a Reed–Solomon code
whose evaluation domain is a multiplicative subgroup `μ_n ⊆ 𝔽_p^×` (so `n | p−1`), i.e. a
one-dimensional arithmetic lattice on the circle. Its "worst-case list behaviour" is a coset
weight-distribution maximum `Λ_max(m,w)` (Charpin lineage; `THE_ROOT.md` §4.1). The four theorems
classify, at the level of the **class**:

- **G1** — the *allowed forms* (which structured collision configurations can occur): the
  crystallographic-restriction theorem. Governs the shape of the structured part `Λ_0`.
- **G2** — the *comparative defect dichotomy*: multiplicative crystals carry `O(1)` structured
  forms at constant gap; additive crystals (Binius/binary-tower) carry `N^{Θ(m)}`. A theorem about
  which crystal families *can* host a super-polynomial list.
- **G3** — the *symmetry classification*: exactly which group acts on the fibre structure, hence
  why orbit-events are the correct statistical unit.
- **G4** — the *canonical RG flow*: the tower of norm maps down which every 2-power crystal melts,
  with G1 as its fixed structure.

All four rest on one arithmetic fact (`THE_ROOT.md` §1): in characteristic zero a collision
`Σ_{a∈M} ζ^{ja} = Σ_{b∈M'} ζ^{jb}` (`j = 1..w`) is a **vanishing sum of roots of unity**, an
equation in `ℤ[ζ_n]` (a free ℤ-module of rank `φ(n)`) whose `φ(n)` Galois conjugates are
independent constraints; complete splitting `n | p−1` collapses that rank to 1. G1 classifies the
char-0 solution set; G4 is the descent that reaches G1; G3 is the automorphism group of the whole
picture; G2 contrasts it with the additive world.

---

# G1 — GENERAL CLASSIFICATION (the crystal class's allowed forms)

## G1.0 The four verbatim statements

> **G1(a) — The vanishing-sum lattice (general `n`).** Let `d = 𝟙_M − 𝟙_{M'} : ℤ/n → ℤ` be a
> collision difference on `μ_n` (`𝟙_M(i)` the indicator of `ζ^i ∈ M`), so that
> `d̂(j) = Σ_i d_i ζ^{ij} = 0` for all `j` in a window `{0,1,…,w}`. Then `d` lies in the **ℤ-lattice
> `R_n` of vanishing configurations**, and `R_n` is generated over ℤ by the **rotated full
> prime-coset sums** `{ζ^a · σ(μ_q) : q prime, q | n, a ∈ ℤ/n}`, where `σ(μ_q) = Σ_{u∈μ_q} u` is
> the indicator of a full `μ_q`-coset. (Rédei–de Bruijn–Schoenberg.)

> **G1(b) — The Lam–Leung cone and its collapse.** The **non-negative** vanishing sums (the
> monoid `N_n = ℕ[μ_n] ∩ ker`) form the *Lam–Leung cone*. It is generated as a monoid by the
> rotated full-prime-coset sums `σ(μ_q)` **exactly when `n` has at most two distinct prime
> factors** (`r ≤ 2`). For `r ≥ 3` the cone is strictly larger: it contains primitive vanishing
> sums that are *not* non-negative combinations of prime-coset sums (Conway–Jones minimal
> relations; the first at level 30). Consequently, for a **pure `2`-power crystal** (`n = 2^v`,
> `r = 1`) the cone collapses to a single generator (the antipodal relation `σ(μ_2) = 1 + (−1)`),
> and — restricted by the window `{1..w}` — every char-0 collision form is an exchange of complete
> `μ_{d₀}`-cosets, `d₀ =` the least power of two exceeding `w`. **This is the binary case of the
> general theorem, and it is exactly `Proxigap/CharZeroGeneral.lean`.**

> **G1(c) — Mixed-radix richness (the hygiene rule is crystallographic).** If an odd prime `q`
> divides `n` (in particular `3 | n`), the crystal admits char-0 collision forms that are **not**
> `μ_{d₀}`-coset exchanges: exchanges of window-invisible `μ_q`-cosets (the "cube-triple" forms
> when `q = 3`). Concretely, a full `μ_q`-coset is invisible to the window `{1..w}` iff `q > w`
> (since `Σ_{u∈μ_q}(xu)^j = x^j·q·[q | j]`), so for `q ≤ ... ` — precisely, at `w < q` a single
> `μ_q`-coset already collides with every other `μ_q`-coset. Hence at `(m,w) = (q, q−1)` the
> syndrome-`0` fibre of a domain with `q | n` has size `≥ n/q = Θ(n)`, whereas on a pure `2`-power
> domain the same `(m,w)` gives no collision at all (`m = q < d₀`). **The pure-`2`-power hygiene
> rule ("mixed-radix domains have provably larger list floors") is therefore a theorem of the
> crystallographic-restriction type, not folklore.**

> **G1(d) — Form-count (the general-`n` analogue of `Λ_0`).** For a pure `2`-power crystal the
> number of structured forms in a fibre is `Λ_0 = C(B, m/d₀)` with `B = n/d₀ < 1/γ`, hence
> `Λ_0 ≤ 2^{1/γ} = O(1)` at constant gap `γ = w/n` — a bound depending on the gap alone. For
> composite `n` the structured count is `Σ_{forms}`, bounded above by the number of window-invisible
> full cosets `#{e | n : e > w}` together with the Conway–Jones primitive forms; this is still
> finite and, at constant gap, still bounded by a function of `γ` (`#{e | n : e > w} = #{e | n :
> e < 1/γ} ≤ 1/γ`), **but the bound is arithmetic in `n` (it grows with `τ(n)` and with how many
> prime-cosets can be disjoint) and has no single clean `C(B, m/d₀)` closed form**. Constant-gap
> *boundedness holds*; the clean gap-only `O(1)` *formula* is special to the single-prime case; and
> in the **near-capacity regime `w < q`** the count fails to be `O(1)` — it is `Θ(n)` (G1(c)).

## G1.1 Assembly and provenance

**The lattice (G1(a)).** The Rédei–de Bruijn–Schoenberg theorem: *any vanishing sum of roots of
unity is a ℤ-linear combination (coefficients in ℤ, not necessarily ≥ 0) of rotated "prime
polygons" `σ(μ_q)`, `q | n` prime* — verified at source this session (the geometric statement:
rotating a regular `q`-gon keeps its centroid at `0`; summing rotated prime polygons gives all
vanishing sums) [VERIFIED at source: Lam–Leung `math/9511209` recasts it as "the Bruijn–Rédei–
Schoenberg theorem on the structure of vanishing sums"; ilaba expository note; original Rédei 1959 /
de Bruijn 1953 / Schoenberg 1964]. This is the correct *general-`n`* home of the char-0 collision
set: the collision difference `d` is a signed configuration, so it lives in the ℤ-lattice `R_n`,
which RdBS generates by prime-coset relations.

**The cone and its `r ≤ 2` collapse (G1(b)).** The *non-negative* refinement is Lam–Leung's
weight-set theorem: for `n = p_1^{a_1}⋯p_r^{a_r}`, the weight set `W(n) = ℕp_1 + ⋯ + ℕp_r`
[THM literature: Lam–Leung 2000, Main Thm = Thm 5.2; VERIFIED, corpus: `audit_refs_listdecoding.md`
§2.1, which read the source pp. 1–3, 12–15]. The monoid-generation question — is every non-negative
vanishing sum a non-negative combination of the `σ(μ_{p_i})`? — is Lam–Leung **Remark 5.3**: *"such
a representation is not possible in general, if `r ≥ 3,"* with an explicit counterexample at
`|G| = 30` [VERIFIED, corpus: `audit_refs_listdecoding.md` §2.2 quotes it verbatim]. The `r ≤ 2`
positive direction and the `r ≥ 3` failure are exactly the mixed-radix boundary; for `n = 2^v`
(`r = 1`) the collapse is total and the four-line `Φ_{2^v}(X) = X^{n/2}+1` argument replaces the
whole theory [THM literature: Lam–Leung Cor 5.6 for `W(2^v) = 2ℕ`; the *structural* antipodal-pair
fact is NOT Lam–Leung but the elementary Gauss-lemma argument, VERIFIED, corpus:
`audit_refs_listdecoding.md` §2.3, 4-line proof].

**The binary case = the Lean theorem.** With the single generator `σ(μ_2)`, the window forces
`μ_{d₀}`-coset structure. This is `Proxigap/CharZeroGeneral.lean`, `theorem main` /
`collide_iff_sets` / `coset_closed` [THM Lean: general `(m,w)`, `n = 2^v`, standard axioms, 0
`sorry`; the note `char0_general_mw.md` Thm 1 + Cor 2,3 states it and verifies it exhaustively at
`n = 16`, 20 parameter pairs, all collisions coset-exchanges]. The Lean development is self-contained
(does not import Lam–Leung; uses `Converse.vanishing_iff`) — so the binary case of G1 is
machine-certified independent of the literature cone.

**Mixed-radix richness (G1(c)) — assembled + measured.** The window-invisibility computation
`Σ_{u∈μ_q}(xu)^j = x^j q [q | j]` is elementary [DERIV new, one line]. That disjoint prime-cosets
produce non-coset forms is the mechanism already isolated in `converse_condensate_2power.md`: the
converse "`p_1=…=p_w=0 ⟹ μ_d-invariant`" holds *iff `n` is a prime power or squarefree with exactly
two prime factors*, and **fails** for every other `n`, with the `s = 30` counterexample
`M = {ζ^0,ζ^{10},ζ^{20}} ∪ {ζ^1,ζ^{16}}` (a disjoint `μ_3`-coset ⊔ `μ_2`-coset, `p_1 = 0`, invariant
under no nontrivial subgroup) [THM audited; VERIFIED, corpus: `converse_condensate_2power.md` §"Scope",
Lean-formalized `Converse.lean` for the 2-power direction, `experiments/converse_offprime_search.py`
for the boundary]. The number-theoretic content is exactly Lam–Leung Rem 5.3's `μ_p·μ_q ≠ μ_s`
condition. **Numeric confirmation this session** (`experiments/g1_mixed_radix_richer_forms.py`,
exact `ℤ[ζ_n]` arithmetic via reduction mod `Φ_n`):

| `n` | `(m,w)` | # nontrivial fibres | max fibre | all forms = `μ_{d₀}`-coset exchange? |
|---|---|---|---|---|
| 16 (pure 2-power) | (4,2) | 1 | 4 | **YES** |
| 16 | (6,3) | 120 | 3 | **YES** |
| 16 | (8,3) | 409 | 6 | **YES** |
| **12 (3∣n)** | (4,2) | 13 | 3 | **NO — richer** |
| **12** | (6,2) | 127 | 6 | **NO — richer** |
| **12** | (6,3) | 19 | 2 | **NO — richer** |

Cube-triple witness [MEASURED, exact]: on `n = 12`, `M = {ζ^0,ζ^4,ζ^8}` and `M' = {ζ^2,ζ^6,ζ^{10}}`
(two disjoint `μ_3`-cosets) collide at `w = 2`; this is **not** a `μ_{d₀}`-coset exchange
(`d₀ = 4`), and on any pure `2`-power domain `m = 3 < d₀ = 4` forbids collisions entirely. The
syndrome-`0` fibre count of `μ_3`-cosets is `n/3` exactly: 4 at `n=12`, 8 at `n=24`, 16 at `n=48`
[MEASURED] — `Λ(z=0) ≥ n/3 = Θ(n)`.

**Form-count (G1(d)) — assembled.** Pure `2`-power `Λ_0 = C(B, m/d₀) ≤ 2^{1/γ}` is [THM audited:
`char0_general_mw.md` §3, Cor 3, verified]. The mixed-radix count is bounded by
`#{e | n : e > w} ≤ 1/γ` window-invisible cosets **plus** the Conway–Jones primitive forms — the
latter are the reason no clean `C(B,·)` formula survives [DERIV new; the primitive forms are exactly
the `r ≥ 3` cone excess of G1(b)]. A **directly computed instance of the count** lives in the corpus:
at the moment level `w = 2` (the `R_3` count of `char0_general_mw`/`targetE`),
`R_3(ℂ) = D_3 = 6n³−9n²+4n` for `3 ∤ n` but `R_3(ℂ) = D_3 + (4n²−12n)` for `3 | n` [THM audited;
VERIFIED, corpus: `RESULTS.md` D1, `targetE_proof_attempt.md` / `route1a_char0_theorem.md`
cube-triple correction] — the extra `4n²−12n` char-0 solutions are the cube-triples, an *exact*
polynomial-in-`n` measure of mixed-radix richness at fixed `w`. **Boundedness verdict:** at constant
gap the count is `γ`-bounded for every `n` (so constant-gap boundedness does not fail outright), but
the constant is arithmetic in `n`, strictly larger for composite `n`, and admits no gap-only closed
form; boundedness genuinely *fails* (`→ Θ(n)`) only in the near-capacity `w < q` corner, which is
also where pure `2`-power lists blow up (KKH regime). This is the honest general-`n` picture.

## G1.2 Scope / honest gaps (G1)

- G1(a) (RdBS) is stated over ℤ; the *non-negative* structure is only fully controlled for `r ≤ 2`
  (Lam–Leung Rem 5.3). For `r ≥ 3` the cube-triple census is complete only numerically (n ≤ 30 in
  `converse_condensate`; n ≤ 48 here for the `μ_3` slice). The *general-`n` windowed* classification
  — precisely which cone elements survive a window `{1..w}` for arbitrary composite `n` — is **not
  reduced to a closed form**; only the pure-`2`-power case is Lean-complete. This is an honest gap:
  G1 is a *class* statement (the forms are the windowed Lam–Leung cone; the cone collapses iff
  `r ≤ 2`), with the binary case fully proved and the mixed-radix case proved-richer-but-not-closed.
- RdBS is [VERIFIED at source] only at the level of its statement (fetched this session); I did not
  re-derive its proof. The exact original attributions (Rédei 1959, de Bruijn 1953, Schoenberg 1964)
  are [RECALLED] for the years.

---

# G2 — THE COMPARATIVE DEFECT DICHOTOMY (additive vs multiplicative)

## G2.0 The verbatim statement

> **G2 — Defect dichotomy.** Consider worst-case, zero-error (`ℓ = 1`), every-received-word RS list
> size — equivalently the coset weight-distribution maximum `Λ_max`.
>
> **(Multiplicative side.)** For a multiplicative crystal `RS[𝔽_p, μ_n, k]` with `n = 2^v` at
> **constant gap** `γ = (1−ρ) − δ` and constant rate, the number of structured (char-0-forced)
> collision forms is `Λ_0 = C(B, m/d₀) ≤ 2^{1/γ} = O(1)`, independent of `n` [THM audited]. The only
> worst-case super-polynomial RS list construction known (BKR subspace polynomials), **transported to
> `μ_n`, produces exactly the block-full binomials `X^{d₀}−c` = the `μ_{d₀}`-coset condensate `Λ_0 =
> O(1)` — not a blow-up** [DERIV, VERIFIED at source for the transport input].
>
> **(Additive side.)** For an additive crystal `RS[𝔽_{q^m}, 𝔽_{q^m}, K]` — evaluation on the whole
> field, an `𝔽_q`-linear domain — the Ben-Sasson–Kopparty–Radhakrishnan subspace-polynomial family
> realises `N^{Θ(m)}` structured bad words (one per `𝔽_q`-subspace `L ⊆ 𝔽_{q^m}` of the relevant
> dimensions; `#` subspaces of `𝔽_{q^m}` over `𝔽_q` is `≈ q^{Θ(m^2)}`, and the family that survives
> as a super-poly list is `≈ q^{(u+1)m − v²} = N^{Θ(m)}`), giving a **super-polynomial** worst-case
> list at agreement `≈ N^{√δ}` [THM literature: BKR 2010].
>
> **The dichotomy.** The two carriers of structured list mass differ by the arithmetic of their
> domains: the multiplicative domain has only `B = n/d₀ < 1/γ` cosets to fill (`O(1)` combinations),
> whereas the additive domain has `N^{Θ(m)}` subspaces. **Defects (super-polynomial structured
> lists) live natively on additive crystals; the multiplicative crystal admits a proved worst-case
> `O(1)` classification of its structured part.**

## G2.1 Honest parameter matching (the load-bearing caveat)

The two sides are stated at **different rate regimes**, and the honest form of the dichotomy must say
so:

- BKR is a **rate → 0** construction: degree `K = q^u = N^δ`, whole-field evaluation, so
  `ρ = K/N = N^{δ−1} → 0` [VERIFIED at source: `condenser_lower_bound_verdict.md` §1, full-PDF read].
  The `N^{Θ(m)}` count is at vanishing rate.
- The multiplicative `Λ_0 = O(1)` statement is at **constant rate, constant gap** [THM audited].

So the clean, parameter-honest form of G2 is a **forms-count statement about domain arithmetic,
independent of the rate match**:

> **G2′ (rate-independent form).** The number of structured collision forms is controlled by the
> number of "invisible sub-structures" of the domain: `O(1/γ)`-many prime-cosets for a `2`-power
> multiplicative domain (bounded, `O(1)` at constant gap), versus `N^{Θ(m)}`-many `𝔽_q`-subspaces
> for a full additive domain (super-polynomial). The multiplicative crystal *cannot* host a
> super-polynomial structured list because it has only `O(1/γ)` sub-structures to exchange; the
> additive crystal *does*, because it has exponentially many.

This is the defensible dichotomy: it is about **how many structured configurations the domain's
algebra supports**, and it holds regardless of rate matching. The rate-matched contrast
(multiplicative constant-rate `O(1)` vs additive rate→0 super-poly) is the *deployed* reading and is
correct but must carry its "different rate regimes" flag.

## G2.2 What G2 does NOT say (guard-rails)

- **Not a security claim about Binius.** BKR's codes/domains (`𝔽_q`-linear, whole-field, rate→0)
  are not the codes Binius deploys, and a worst-case combinatorial list-size fact is not a soundness
  break [guard-rail, `paper_v2_skeleton.md` §11].
- **Different code families.** The multiplicative and additive sides are genuinely different RS
  instantiations; G2 records a *structural asymmetry in defect physics*, an input to the "choose a
  multiplicative pure-`2`-power domain" design decision (Crystaline lesson 4), not a comparison of
  two implementations of the same protocol.
- **Not a lower bound on `μ_n`.** G2 does not prove `μ_n` has *no* super-poly block-free list — that
  is the open question (R★), and every measurement points negative but it is unproved
  [`condenser_lower_bound_verdict.md` §3, §6]. G2 says only that the *known* construction (BKR) lands
  on `Λ_0 = O(1)` when transported, so it is not a witness against `μ_n`.

## G2.3 Provenance (G2)

| claim | tag |
|---|---|
| BKR: only worst-case `ℓ=1` super-poly RS list; additive, whole-field, `ρ→0`; `N^{Θ(m)}` family | [THM literature: BKR IEEE-IT 2010; VERIFIED at source: `condenser_lower_bound_verdict.md` §1, full PDF] |
| `# 𝔽_q`-subspaces of `𝔽_{q^m}` is `q^{Θ(m^2)}`; BKR super-poly family `≈ q^{(u+1)m−v²} = N^{Θ(m)}` | [THM literature: BKR Main Lemma 3.5; VERIFIED at source] |
| BKR transported to `μ_n` = binomials `X^{d₀}−c` = block-full = `Λ_0 = O(1)` | [DERIV; VERIFIED, corpus: `condenser_lower_bound_verdict.md` §2] |
| multiplicative `Λ_0 = C(B, m/d₀) ≤ 2^{1/γ} = O(1)` at constant gap | [THM audited: `char0_general_mw.md` §3; `audit_norm_per_rung_PROMOTED.md`] |
| BKR is rate→0; multiplicative statement is constant-rate — dichotomy stated at honest matching / as forms-count | [DERIV new, this note] |
| not a Binius security claim; different code families; not an `μ_n` lower bound | [guard-rail; VERIFIED, corpus] |

**Honest gap (G2):** the two sides are not at a single matched `(ρ, δ)` point; the rate-independent
forms-count form (G2′) is the version that survives scrutiny, and the rate-matched form must be
flagged. `#`-subspaces `q^{Θ(m^2)}` vs the surviving-family `N^{Θ(m)}` — I use the family count
(the list size), which is BKR's Main Lemma, [VERIFIED at source via the corpus audit].

---

# G3 — THE SYMMETRY CLASSIFICATION

## G3.0 The verbatim statement

> **G3 — Symmetry classification of the fibre structure.** Consider the candidate automorphisms of a
> multiplicative crystal `RS[𝔽_p, μ_n, k]` that could act on the syndrome map `E_w : M ↦ (S_1,…,S_w)`
> and its fibres:
>
> 1. **Dilations** `M ↦ λM`, `λ ∈ μ_n` (the crystal acting on itself). These act on syndromes by
>    `S_j ↦ λ^j S_j`, i.e. `z = (z_1,…,z_w) ↦ (λ z_1, λ^2 z_2, …, λ^w z_w)` — a genuine symmetry of
>    the fibre structure: it permutes fibres among themselves and, at a *fixed* syndrome, its
>    stabiliser acts within the fibre.
> 2. **Domain Galois** `a ↦ a^c`, `c ∈ (ℤ/n)^×` (acting on exponents / on `μ_n` as `Gal(ℚ(ζ_n)/ℚ)`).
>    This permutes the constraint indices `j ↦ cj mod n` and therefore does **not** preserve the
>    window `{1,…,w}` — it is not a symmetry of *this* problem.
> 3. **Field automorphisms** `Aut(𝔽_p)`. **Trivial**, since `𝔽_p` is prime (Frobenius `x ↦ x^p` is
>    the identity on `𝔽_p`).
>
> **Theorem.** The full symmetry group of the fibre structure at the base syndrome `f = 1`
> (equivalently at `z = 0`) is **exactly the dilation group, of order `n`** (together with the
> char-0 complement duality `m ↔ n−m`, `z ↦ −z`, which is an order-2 outer involution). Reduction
> mod `p` cannot enlarge this group: specialisation creates *coincidences*, not symmetries. Hence
> **orbit-events — collisions grouped into dilation-orbits — are the correct statistical unit**, and
> the defect statistics `Λ_max(z)` are well-posed as functions on the orbit space `{z}/μ_n`.

## G3.1 Assembly and provenance

**Dilation equivariance `S_j ↦ λ^j S_j` (item 1).** `S_j(λM) = Σ_{a∈M}(λa)^j = λ^j S_j(M)`, one
line [THM audited: the dilation-equivariance `z_j ↦ λ^j z_j` is used throughout the corpus as the
orbit action; `runge_lenz_answered.md` §2 lists it as existing "in char 0 too, already used
(orbits)"; the compound-Poisson model `norm_per_rung_and_orbit_slices.md` §3 is built on the
stabiliser-of-`z` orbit action]. The stabiliser of `z` inside `μ_n` is what clumps the gas into
atoms (bulk: trivial stabiliser, atoms of size 1; short sector: antipodal stabiliser, size 2;
`z = 0`: full `μ_n`, size `n`) — this is *why* orbit-events are the natural unit [DERIV+MEASURED:
`norm_per_rung_and_orbit_slices.md` §3, matches bulk Fano ≈ 1, short-sector Fano 2.07, z=0 orbit
quantisation in multiples of `n`].

**Galois does not preserve the window (item 2).** `a ↦ a^c` sends the `j`-th constraint
`Σ a^j = z_j` to `Σ a^{cj}`, i.e. it permutes indices `j ↦ cj mod n`, which does not fix
`{1,…,w}` [THM audited: `runge_lenz_answered.md` §2 table row "Galois `(ℤ/n)^×`: acts on `μ_n` but
permutes constraint indices `j ↦ kj`, so it does **not preserve `{1,…,w}`**"]. This is the same fact
as the "window is an interval maximally far from subgroup structure" reading
(`norm_per_rung_and_orbit_slices.md` §1: the Galois orbits are the 2-adic valuation classes, and the
window slices each class in fraction `γ`).

**`Aut(𝔽_p)` trivial (item 3).** `𝔽_p` prime ⟹ `Aut(𝔽_p) = 1`, Frobenius `x ↦ x^p = id`
[THM literature: standard; `THE_ROOT.md` §1.1: complete splitting ⟺ Frobenius trivial on `μ_n`;
`runge_lenz_answered.md` §2].

**No enlargement mod `p` (the theorem).** The key structural claim — reduction mod `p` cannot create
symmetry — is [THM audited: `runge_lenz_answered.md` §2, "The symmetry group mod `p` is the same as
in char 0. Specialisation can create coincidences … but it cannot enlarge the automorphism group. And
a coincidence with no group behind it is precisely what we have been calling an accident"]. This is
`THE_ROOT` read backwards: mod-`p` *loses* symmetry (`φ(n) → 1`), and losing symmetry is what
permits extra degeneracy — it does not supply a new group. The measured signature confirms it:
1046/1046 accidents are simple, Galois-isolated zeros with trivial multiplier group and no tower
structure [MEASURED: `accident_valuation_profiles.md`, `runge_lenz_answered.md` §3].

**The complement duality is the one genuine extra.** `σ_M σ_{M^c} = X^n − 1` gives the order-2
outer involution `(m, z) ↦ (n−m, −z)`, `γ` invariant [THM audited: `char0_general_mw.md` §4, Thm 4,
verified exactly at `n=16`]. It is an automorphism of the *class of fibre problems*, not of a single
crystal's dilation action, so it sits as an outer factor.

## G3.2 Scope / honest gaps (G3)

- The theorem classifies symmetries **of the domain `μ_n`** and their induced action on fibres. It
  does **not** exclude a *fibre-intrinsic* bijection not induced by any map of `μ_n` (a "Runge–Lenz"
  possibility — a symmetry of dynamics rather than of space). The fold `M ↔ (M², d)` is a genuine
  non-domain structural map (it changes the level, so it is not a fibre symmetry), proving such
  objects exist [THM: `runge_lenz_answered.md` §4]. This residual is **closed empirically but not
  abstractly**: at `n=32`, collision partners are statistically indistinguishable from random pairs
  (mean distance 4.90 vs 4.88; `0/800` related by dilation or automorphism) [MEASURED:
  `no_fibre_structure.md`]. So orbit-events are the correct unit up to an unfalsifiable
  "some-other-structure" remainder, which every measurement rejects.
- The dilation action having order exactly `n` (not more) is the content; the group is `μ_n ≅ ℤ/n`,
  cyclic. The word "full symmetry group … is exactly the dilation group" is precise for
  domain-induced symmetries preserving the window; the complement duality is the outer ℤ/2.

---

# G4 — THE CANONICAL RG FLOW

## G4.0 The verbatim statement

> **G4 — Canonical descent flow.** Every `2`-power crystal `(RS[𝔽_p, μ_n, k], μ_n)`, `n = 2^v`,
> carries a canonical **tower of norm maps** — the function-field `2`-tower
> `𝔽_p(X) ⊃ 𝔽_p(X^2) ⊃ 𝔽_p(X^4) ⊃ ⋯ ⊃ 𝔽_p(X^{d₀})` — along which locators descend by the fold
> (norm) identity
> ```
>     σ_M(X) · σ_M(−X) · (−1)^m  =  σ_{M²}(X²),
> ```
> the field norm `N_{𝔽_p(X)/𝔽_p(X²)}` on locators, equivalently the FRI decimation `x ↦ x²` whose
> fibres are the `μ_2`-cosets. **(i)** A collision difference `f_D = 𝟙_M − 𝟙_{M'}` descends one rung
> under this norm: `S_{2j'}(f) = 2·S_{j'}(f̄)` with `2` invertible mod `p`, so a level-`w` collision
> is *equivalent* to a level-`⌊w/2⌋` collision on `μ_{n/2}` (support = antipodal pairs of equal
> value). **(ii)** The **melting argument composes along the flow** as a per-rung dichotomy: at each
> rung either `Φ_{n_r} | f` (a char-0 antipodal symmetry — descend) or the odd window indices force
> `v_p(Res(Φ_{n_r}, f)) ≥ ⌈w_r/2⌉` against the archimedean ceiling `|Res| ≤ (2k_r)^{n_r/4}`, which
> a nonzero integer cannot satisfy once `log_2 p > (n_r/4⌈w_r/2⌉)(1+log_2 k_r)` — this is T1, run one
> rung at a time. **(iii)** The **fixed structure of the flow is G1**: telescoping the descent over
> all rungs accumulates `∏_{r} Φ_{n/2^r} = (X^n−1)/(X^B−1)`, forcing `f_D` constant on
> `μ_{d₀}`-cosets — the char-0 classification. The classification `Λ_0 = C(B, m/d₀)` is precisely the
> set of flow-invariant configurations.

## G4.1 Assembly and provenance

G4 is **mostly restatement** — a clean packaging of already-proved instances as one flow. Its three
parts are each an existing theorem:

- **The norm identity / fold = function-field norm (the flow itself).** `σ_M(X) σ_M(−X)(−1)^m =
  σ_{M²}(X²)` is the field norm `𝔽_p(X)/𝔽_p(X²)` on locators [THM audited: recorded as language in
  `norm_per_rung_and_orbit_slices.md` §5 — "Fold = norm map of the function-field 2-tower … folding a
  configuration is the field norm"; the elementary agreement form is Lean:
  `Proxigap/Rung.lean`, `rung_agr`: `agr(c,r) = 2·agr^{(2)} + S` for `c(x) = q₀(x²) + x q₁(x²)` on a
  char-≠2 domain closed under `x ↦ −x`, standard axioms, proved]. The locators are `S`-units for
  `S = μ_n ∪ {∞}` and the collision difference trivialises down the norm tower [DERIV:
  `norm_per_rung_and_orbit_slices.md` §5, language-only there — G4 makes it the organising frame].
- **(i) One-rung descent.** `S_{2j'}(f) = 2 S_{j'}(f̄)`, `2` invertible, collision equivalence to the
  descended rung, `k`/`w`/`n` all halving, `γ` preserved [THM audited:
  `audit_norm_per_rung_PROMOTED.md` §1 "Rung step / descent [(iv) — PASS, re-derived independently]",
  the descent equivalence is exact; the fold map is `Proxigap/Rung.lean` / `Proxigap/NormPerRung.lean`
  / `Proxigap/CharZeroGeneral.lean tower`].
- **(ii) Per-rung melting dichotomy.** Either `Φ_{n_r} | f` or `v_p(Res) ≥ ⌈w_r/2⌉` vs
  `(2k_r)^{n_r/4}` [THM audited: `audit_norm_per_rung_PROMOTED.md` §1, odd-class dichotomy PASS, the
  promoted T1; MITM `n=16,w=4,p=1153` 0 block-free collisions, 1760 pairs 0 failures].
- **(iii) Fixed structure = G1.** The telescoped `∏_r Φ_{n/2^r} = (X^n−1)/(X^B−1)` forcing
  `μ_{d₀}`-coset constancy is `Proxigap/CharZeroGeneral.lean tower` [THM Lean] and its char-0
  classification `char0_general_mw.md` Thm 1 [THM audited]. **This makes G1 literally the set of
  RG-fixed configurations**, closing the loop G4 → G1.

**Why it is a theorem and not just a picture.** The three instances were proved separately (Lean
descent; audited melting; Lean classification). G4's content is that they are the **same flow's**
propagator, one-step map, and fixed set — so the melting curve of T1 and the classification of G1
are two readings of a single renormalization structure, `s = √p` being the RG fixed point of the
`x ↦ x²`/`x ↦ x^{1/2}` towers [ANALOGY→structural: `broader_implications_symmetries.md` §2
"Renormalization [ANALOGY, exact]: `s = √p` is a genuine RG fixed point; squaring/halving towers are
exactly neutral maps"; the "no anomalous dimension" reading is expository]. The **analogy stamp**
(per `paper_v2_skeleton.md` Appendix I discipline): the *flow and its norm identity* are EXACT (a
literal field norm and a literal decimation); "RG / melting as a temporal process" is EXPOSITORY (no
dynamics, no Hamiltonian).

## G4.2 Scope / honest gaps (G4)

- G4 is the **`2`-power** flow. The general-`n` crystal has a descent for each prime `q | n`
  (`x ↦ x^q`, norm of `𝔽_p(X)/𝔽_p(X^q)`), but the composed melting is clean only for the
  single-prime tower — the mixed-radix towers interact exactly as G1(c)'s richness (the cube-triples
  are configurations the `2`-tower cannot resolve because they are fixed by the `3`-tower instead).
  So G4's "fixed structure = G1" is the `2`-power statement; the mixed-radix version inherits G1's
  open-ness.
- The last-rung / threshold accounting of the melting composition is [THM audited] with the
  `K ≤ w³/54` absorption; the flow packaging adds no new constant — it cites T1's audited constants
  verbatim. No new derivation is claimed for the melting rate; G4's novelty is purely organisational
  (naming the three instances as one flow, and identifying G1 as the fixed set).

---

# What these do for Part I (the crystal-class fundamentals)

Part I of the paper (per `paper_v2_skeleton.md`: F1 the crystal, F2 the prism, §11 comparative
crystallography) is currently **definitional** — it *defines* the crystal, the structured part
`Λ_0`, the prism/rank-collapse, and asserts the comparative asymmetry. G1–G4 upgrade each to a
**theorem about the class**:

- **G1 → F1 (the crystal) becomes a crystallographic-restriction theorem.** F1 defines `Λ_0` as
  "unions of full `μ_{d₀}`-cosets"; G1 proves this is the *complete* char-0 form-set (the binary
  Lam–Leung cone, Lean-certified) and — crucially — that **the pure-`2`-power restriction is
  forced, not stylistic**: mixed-radix domains provably carry richer forms (G1(c), measured
  cube-triples; the `4n²−12n` count). This turns the paper's Crystaline "lesson 4" (pure `2`-power
  domains only) from a design heuristic into a corollary of a classification theorem, and gives F1
  its "only regular polyhedral shapes occur" crystallographic-restriction content (Appendix I row
  "char-0 classification = crystallographic restriction" gets its proof).
- **G2 → §11 comparative crystallography becomes a theorem.** The Binius-vs-FRI / additive-vs-
  multiplicative row of §11's table is currently "[VERIFIED at source + DERIV]"; G2 states it as a
  dichotomy with an explicit, rate-honest matching (G2′, the forms-count form), including exactly
  what it does NOT claim (no Binius security break). This is the input to the "multiplicative, pure
  `2`-power" domain decision, now as a proved asymmetry rather than an observation.
- **G3 → F2/§10 makes the defect statistics well-posed.** The whole self-averaging story (C1, §10)
  counts orbit-events; G3 proves the orbit — the dilation group of order `n` — is *exactly* the
  right unit, and that mod-`p` cannot smuggle in a hidden symmetry (so "accidents" are genuinely
  group-less). This is the small clean theorem that licenses the compound-Poisson-of-orbits model
  underlying every measured statistic.
- **G4 → §6 (T1) and F1 unify as one flow.** The paper presents T1 (melting) and G1 (classification)
  as separate compositions; G4 shows they are the propagator and the fixed set of a single canonical
  norm-tower RG flow, so the "melting curve" figure and the "crystal forms" figure are one object
  seen at two scales. It also cleanly scopes the analogy (flow EXACT, temporal-process EXPOSITORY)
  for Appendix I.

**Net:** Part I moves from "here are the definitions and one worked (2-power) theorem" to "here is
the classification of the crystal class (G1), its comparative defect physics (G2), its symmetry group
(G3), and the RG flow that ties the melting theorem to the classification (G4)" — with the pure-
`2`-power restriction of the whole paper now *derived* (G1(c)) rather than assumed.

---

# Master provenance ledger

| # | claim | strongest tag |
|---|---|---|
| G1(a) | vanishing-sum lattice `R_n` generated by rotated prime-coset sums | [THM literature: Rédei–de Bruijn–Schoenberg; VERIFIED at source, statement] |
| G1(b) | Lam–Leung cone; monoid-generated by prime-cosets iff `r ≤ 2`; `r≥3` extra (Conway–Jones) | [THM literature: Lam–Leung Thm 5.2 + Rem 5.3, Cor 5.6; VERIFIED, corpus source-read] |
| G1(b) | binary case = `μ_{d₀}`-coset exchanges | [THM Lean: `CharZeroGeneral.lean`] |
| G1(c) | mixed-radix strictly richer; cube-triples; `Λ(z=0) ≥ n/3` for `3∣n` | [THM audited `converse_condensate_2power.md` + MEASURED this session `g1_mixed_radix_richer_forms.py`] |
| G1(d) | `Λ_0 = C(B,m/d₀) ≤ 2^{1/γ}` pure-2-power; `4n²−12n` cube-triple count at `w=2`; boundedness arithmetic-in-`n`, `Θ(n)` near capacity | [THM audited `char0_general_mw.md`, `RESULTS.md`/`targetE`] + [DERIV new, boundedness verdict] |
| G2 | multiplicative `O(1)` vs additive `N^{Θ(m)}` (BKR) defect dichotomy; rate-honest / forms-count form | [THM literature BKR VERIFIED at source] + [DERIV new, the matched statement] |
| G2 | guard-rails (not security, different families, not an `μ_n` lower bound) | [VERIFIED, corpus] |
| G3 | fibre symmetry group = dilation `μ_n` (order `n`) ⊕ ℤ/2 duality; Galois breaks window; `Aut(𝔽_p)=1`; no mod-`p` enlargement | [THM audited `runge_lenz_answered.md` + MEASURED `no_fibre_structure.md`] + [DERIV new, packaged as classification] |
| G4 | canonical norm-tower flow; descent (i), melting (ii), fixed set = G1 (iii) | [THM Lean `Rung.lean`/`CharZeroGeneral.lean`] + [THM audited `audit_norm_per_rung_PROMOTED.md`] + [DERIV new, the flow packaging] |

## Honest gaps (what did NOT fully assemble)

1. **G1 general-`n` windowed classification has no closed form.** The class statement ("the forms
   are the windowed Lam–Leung cone; it collapses iff `r ≤ 2`") is proved, and the binary case is
   Lean-complete, but for arbitrary composite `n` the *exact* windowed count is not reduced to a
   formula — only bounded (arithmetic in `n`) and shown strictly richer. The cube-triple census is
   complete numerically only to `n ≤ 30` (`converse_condensate`) / `n ≤ 48` (this session's `μ_3`
   slice). This is intrinsic: the `r ≥ 3` cone has no clean generating set (Lam–Leung Rem 5.3).
2. **G2 sides are at different rate regimes.** BKR is rate→0, the multiplicative bound is
   constant-rate; the honest dichotomy is the rate-independent forms-count (G2′). The rate-matched
   contrast is correct but flagged. I did **not** find or construct a single matched-`(ρ,δ)` point
   witnessing both — that would require a constant-rate additive super-poly construction, which is
   not in the literature I have.
3. **G3 residual (fibre-intrinsic non-domain symmetry) is closed only empirically.** Abstract
   exclusion is not available; the fold proves non-domain structural maps exist. Every measurement
   (0/800 related pairs) rejects a hidden fibre symmetry, but this is [MEASURED], not [THM].
4. **G4 is organisational, not new mathematics.** Its three parts are pre-existing theorems; the
   novelty is the flow packaging and the "fixed set = G1" identification. No new constant or bound.
   The mixed-radix flow interaction is open (inherits G1's open-ness).
5. **RdBS (G1(a)) statement is [VERIFIED at source] but its proof was not re-derived**, and the
   original-paper attributions/years are [RECALLED]. Not load-bearing (the binary case is Lean, the
   mixed-radix richness is measured), but the general-`n` lattice generation rests on the cited
   theorem.

*Artifacts (new, this note): `experiments/g1_mixed_radix_richer_forms.py` (exact `ℤ[ζ_n]` cube-triple
verification at `n = 12,16,24,48`). No existing files edited; no commits.*
