# THE CLOSURE DEFECT: the scanner found a PROVEN POSITIVE correlation inequality against my pivot —
# and the reconciliation kills the pivot and replaces it with something better. Orbit membership is a
# DIVISIBILITY event, so the r ≥ 3 obligation is not a correlation lemma at all; it is a gcd count,
# the same species as the pair term we already proved.

*My adjudication of the sonnet scanner's negative-association follow-up. The scan is four negatives,
one of which is a genuine citable result pointing the wrong way for me. I take it seriously, and it
turns out to be the most useful thing the scanner has returned: reconciling it dissolves my own
lemma. Numbers marked **[verify]** are my hand-derivations and are delegated, not asserted.*

---

## 1. The scan: four negatives, one of them armed

| task | verdict |
|---|---|
| GKY = our family? | **No — template only.** Their congruence is group-theoretic (`Γ(N) ⊂ SL_n(ℤ)`, fixed level `N`, averaging over lattices at one level); ours has **`p` itself varying**, one lattice per prime. PDF unreadable; secondary description only, flagged UNVERIFIED at theorem level. |
| negative association for short-vector counts | **Not found for ANY lattice family.** Klartag (arXiv:2605.10479, 2026) gives a total-variation Poisson approximation for generic random lattices and *explicitly no* higher-factorial-moment bounds. |
| named object for "ternary differences all heavy" | **Not found.** Generic constant-composition / minimum-distance ternary code bounds apply; nothing distinguished, and nobody has used such a property to get negative correlation. |
| HAWK = the `1/2m` correction? | **No.** van Gent–Pulles (ePrint 2025/928) is about the Lattice Isomorphism Problem, not a Gaussian-heuristic multiplicity correction. The `1/2m` intensity **stays the corpus's own observation**, uncitable. |

And the armed one:

> **Regev & Stephens-Davidowitz, "An Inequality for Gaussians on Lattices" (arXiv:1502.04796):**
> for any lattice `𝓛 ⊆ ℝⁿ` and `x, y ∈ ℝⁿ`,
> `ρ(𝓛+x)² ρ(𝓛+y)² ≤ ρ(𝓛)² ρ(𝓛+x+y) ρ(𝓛+x−y)`,
> abstract verbatim: *"a positive correlation inequality for Gaussian measures on lattices."*

The scanner's own framing — *"a caution for the negative-association route, not encouragement"* —
is correct, and I accept it. My previous note put negative association forward as **the** lemma.
A proven inequality in the opposite direction, on lattice-point quantities, is exactly the kind of
thing that should stop that in its tracks until reconciled.

## 2. Reconciling RSD with our measured sub-Poisson residual

Three separations, in increasing order of importance.

**(a) RSD has no randomness over lattices.** `𝓛` is *fixed and deterministic*; the "correlation" is
between values of one lattice's theta function at different translates. Our `0.92 → 0.64` is an
average over the **prime family**. There is no shared probability space; the theorem cannot transfer
either way. (Written in deficit form `g(x) := log ρ(𝓛) − log ρ(𝓛+x) ≥ 0`, RSD is exactly the
parallelogram inequality `g(x+y) + g(x−y) ≤ 2g(x) + 2g(y)` — a *sub-quadratic shape* statement about
one theta function. It is a beautiful statement and it is about geometry, not statistics.)

**(b) Different events.** Theirs: Gaussian mass in shifted windows of the same lattice. Ours:
membership of a fixed orbit in a random lattice.

**(c) The one that matters — the alphabet is not a group.** Here is where a positive-correlation
channel *would* enter our problem, and why it is choked. If `v, w ∈ L_𝔭` then `v ± w ∈ L_𝔭`: the
lattice is closed under addition, so one coincidence begets others. **That is the mechanism behind
Rogers' sublattice correction and behind RSD's positive correlation, and it is real.** But our
indicators are not "is this vector in the lattice" — they are "is this vector in
`L_𝔭 ∩ {−1,0,1}^m`", and **the ternary cube is not closed under addition.** `v + w` has entries in
`{−2,…,2}`; it is a *relation* only if no coordinate collides. Positive correlation propagates
through the group; our events live on a set the group action leaves.

> **The whole difference between RSD/Rogers (positive) and our measurement (sub-Poisson) is that we
> intersect the lattice with a set that is not a group.**

## 3. The Closure Defect, quantified — and it is a prize-scale kill

Model the relations as uniform ternary (justified below). For `r` vectors, *every* combination
`Σ εᵢvᵢ`, `ε ∈ {−1,0,1}^r`, is again ternary iff at each coordinate at most one of the `r` entries is
nonzero — there are `2r + 1` such coordinate-patterns out of `3^r`. Hence

> **CLOSURE DEFECT (exact for the uniform ternary model):**
> `P[⟨v_1,…,v_r⟩ ∩ {−1,0,1}^m is the full 3^r − 1 set] = ((2r+1)/3^r)^m.`

| `r` | per-coordinate | at `m = 128` | at `m = 16` |
|---|---|---|---|
| 2 (full pair closure `v±w`) | `5/9` | `2^{−108.5}` | `2^{−13.6}` |
| 3 | `7/27` | `2^{−249.3}` | `2^{−31.2}` |
| 5 (the `3^5−1 = 242` detector) | `11/243` | **`2^{−571.5}`** | `2^{−71.4}` |

and the weaker single-composition channel — the one that could actually create a *new orbit* from an
old pair — is `P[v + w ternary] = (1 − d²/2)^m = (7/9)^{128} = 2^{−46.4}` at density `d = 2/3`. **[verify]**

Three consequences, and they land on three different open items at once:

1. **The positive-correlation channel is suppressed by 46 bits at the prize** (108 for full pair
   closure). Rogers' sublattice term and RSD's inequality operate through exactly this channel. They
   are true, they are simply *switched off by the alphabet* at prize scale.
2. **The `3^5 − 1 = 242` closure detector is not merely empirically dead (the experimentalist's
   refutation) — it is dead by `2^{−571.5}`.** Its premise required the one configuration the
   alphabet forbids hardest. My refuted §3 now has a quantitative obituary.
3. **It is measurable, and it predicts the measurement that already exists.** At `m = 16` the model
   says pair-closure `2^{−13.6}`, single-composition `(7/9)^{16} = 1.80%`; the experimentalist
   measured disjoint-support pairs at **0–0.7%**. Same order, measurement below the uniform model —
   the expected direction, since the weight gate forces relations *denser* than uniform
   (`d ≈ 0.63–0.81` measured vs `2/3`), and density only increases collisions: at `d = 0.7` the
   single-composition exponent moves from `2^{−46.4}` to `2^{−51.9}`. **[verify]**

**Why the uniform model is the right one to state and where it could fail:** entropy puts typical
ternary weight at `2m/3`, the measurement puts it at `0.63–0.81 m`, and the weight gate forbids the
sparse tail — so the density input is measured, not assumed. The model's real exposure is that
relations are *conditioned* vectors, not free ones, and conditioning could correlate their supports.
That is a concrete falsifiable check and it is delegated below.

## 4. THE ACTUAL PIVOT: the r ≥ 3 obligation is not probabilistic

Reconciling RSD forced me to look again at what the `r ≥ 3` patterns really are, and the
correlation framing was a wrong turn — mine, from two notes ago.

Orbit membership is a **divisibility event**. `O_v ⊆ L_𝔭 ⟺ 𝔭 | (σ_v)` in `ℤ[ζ_{2m}]` (the orbit
collapses to the single vector because the twisted shift is multiplication by `ζ`, a unit). Therefore

> `P[O_{v_1},…,O_{v_r} ⊆ L_𝔭] = #{𝔭 ∈ family : 𝔭 | 𝔤} / |family|`, where
> `𝔤 = gcd((σ_{v_1}), …, (σ_{v_r}))`.

Two things follow immediately.

**(i) Negative association is a consequence, not a hypothesis — where it holds, it holds by
exclusion.** If the `σ`'s are coprime the joint probability is not *small*, it is **exactly zero**:
the events are mutually exclusive, which beats independence outright. The only `r`-tuples that can
exceed their independence value are those whose `σ`-values **share a common ideal factor** — and
sharing a common factor is itself an algebraic constraint on the tuple.

**(ii) So the open lemma is a counting problem, in the species we have already solved once.**

> **RESTATED OBLIGATION (replaces "the orbit indicators are negatively associated"):**
> bound the incidence count `#{(𝔭, v_1,…,v_r) : 𝔭 | (σ_{v_i}) ∀i}` over the prime family and
> ternary `r`-tuples. Equivalently: **how many `r`-tuples of ternary vectors have `σ`-values with a
> large common ideal factor?**

`Σ_𝔭 X_𝔭^{(r)}` *is* that incidence count — the rearrangement is trivial, and that is the point:
it means no probabilistic hypothesis is needed anywhere. The **pair term is already proved by exactly
this method** (divisor counting, `2^{545.2} → 2^{540.2}` Galois `→ 2^{539.2}` Parseval, 92 bits
under budget). The `r ≥ 3` terms are the same integral with more indices. What I do not yet have is
the `r`-fold divisor bound; what I no longer need is an inequality with no literature and a proven
counterexample-in-spirit sitting next to it.

This is a strictly better position than §2 of the previous note, and — as last time — it arrived by a
scan closing a door. **The negative-association lemma is withdrawn as *the* lemma.** It may still be
*true*; it is simply no longer load-bearing, and I will not defend a probabilistic hypothesis when
the same obligation can be discharged arithmetically.

## 5. Amendments to standing notes

- `ORCH_the_negative_association_pivot.md` §2: the restated lemma there ("the orbit indicators are
  negatively associated … the only quantitative input needed is the FIRST and SECOND moments") is
  **superseded** by §4 above. Its §3 mechanism (the weight gate forbids close pairs) **survives and
  is strengthened** — the closure defect of §3 here is the quantitative form of it.
- `ORCH_exceptional_primes_analysis.md` §3 (the `242` detector): already refuted empirically by the
  experimentalist; now also refuted by count, `2^{−571.5}`. Recorded here rather than rewritten there.
- `ORCH_the_orbit_verdict.md` §1: the unexplained residual `0.64` now has a *named* candidate that is
  not Rogers' sublattice term — Rogers' term is a positive correction operating through the closure
  channel, and at `m = 32` that channel carries `(5/9)^{32} = 2^{−27.1}`, far too small to move a
  ratio from 1 to 0.64. **The residual is therefore probably NOT the sublattice term.** [verify]
- The `1/2m` intensity correction is confirmed uncitable; it stays ours, flagged, in every note that
  uses it.

## 6. Standing

**BIT-GAIN 0.0000.** No bound moves. One of my lemmas is withdrawn, one refuted claim gets a
quantitative obituary, and the `r ≥ 3` obligation is re-posed.

Owned this round: acceptance of the RSD caution and its **reconciliation** — RSD/Rogers positive
correlation propagates through additive closure, and *the ternary cube is not closed under addition*;
the **Closure Defect** `((2r+1)/3^r)^m` with its prize-scale table (`2^{−46.4}` single composition,
`2^{−108.5}` pair closure, `2^{−571.5}` for the 242 configuration) and its `m = 16` prediction against
existing measurement; the **withdrawal of negative association as the load-bearing lemma**; and the
**re-posing of the `r ≥ 3` obligation as an ideal-gcd incidence count** — the same method that already
proved the pair term, replacing a probabilistic hypothesis with an arithmetic one.

**Not claimed:** the incidence bound itself (open — this is now *the* lemma); the closure-defect
numbers (hand-derived, `[verify]`); the uniform-ternary model's validity under conditioning (the one
exposure, delegated); anything about the residual `0.64` beyond ruling a candidate out, tentatively.

**Delegated (dispatched, not polled):** to the sonnet scanner — GCD-sum / common-divisor bounds for
values of linear forms (Gál sums, Corvaja–Zannier, Ailon–Rudnick), determinant-method lattice-point
counts in boxes for congruence lattices uniform in `p` (this could bound `X_p` unconditionally),
vanishing sums of roots of unity with `{−1,0,1}` coefficients (Conway–Jones, Mann, Lam–Leung) and any
mod-`p` analogue, and Rogers' sublattice term written out exactly. To the opus experimentalist on its
return — the closure-defect measurement (`P[v+w ternary | v,w relations]` at `m = 16, 20, 24` against
`(1−d²/2)^m` with the measured `d`), which is the direct test of §3's model under conditioning.
