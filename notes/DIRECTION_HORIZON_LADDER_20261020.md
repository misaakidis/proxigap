# Direction: the horizon ladder and the symmetry principle (2026-10-20)

> **Superseded the same day by `notes/DIRECTION_FIVE_STATEMENTS_20261020.md`** (the same content as five parametric statements, in
> standard terminology, with a glossary). Kept unchanged as the record; the later note wins where they differ.

A proposal for how the campaign should be organised from here, written after the day's review (`notes/THE_PROVED_SPINE_20261020.md`,
`notes/SUBPROBLEM_MAP_20261020.md`, `notes/AGAINST_THE_PRIZE_PAPER_20261020.md`) and the mixed-stratum check at `n = 256`
(spine §6.4). It states the core nature of the problem as I read it, one lemma, one conjecture, a reorganised chain, three
deliverables, and the working rules. Tags as in `AGENTS.md`. **The prize is not proved.** The user's standing rule applies
throughout: general first, parametric, specialise only when forced.

---

## 0. The core nature of the problem, in one page

The MCA error of `RS[F, μ_n, k]` on a smooth domain is a **count**: `ε_mca(δ) = max_ℓ |Cert_a(ℓ)|/|F|` exactly (E0, Lean). A certificate
is a hole set `T ⊂ μ_n` whose locator satisfies a determinantal condition in its elementary symmetric functions, read through a
window that the code fixes (RS = an interval). The problem therefore has two halves of different character:

- **The attack half is constructive and monotone in the conductor.** Every line on the `n′`-gon pulls back to a line on the `n`-gon
  (`n′ | n`) at the *same* `δ`, and badness pulls back with it (§1). So the deployed code contains every smaller-conductor instance,
  the answer point is a **horizon statement** — the smallest polygon on which some line's census crosses `ε*|F| ≈ √|F|` — and it is
  independent of `n`, governed by `log₂|F|`. Attacks are found from the horizon up, are cheap to test, and have been right every time
  the repository's answer point moved (spine §7).
- **The safety half is two problems that merely look alike.** *In characteristic zero* the certificates are exact zeros of
  determinantal equations in roots of unity; exact zeros come from **symmetry** (vanishing sums, torsion cosets, involutions), and
  the classification is finite and provable with the tools in hand (Lam–Leung, Laurent, the subtorus criterion). *At the prime* the
  question is whether one 255-bit prime divides any of `~2^{252}` explicit algebraic integers of height `~2^{125}` more than
  `√|F|` times — a **genericity statement at one prime at the square-root scale**. Averaging proves the family, never the instance;
  the norm bound decides linear statements and saturates at the quadric; and `M.three_regimes_of_the_radius_at_r` proves primality
  cannot be avoided between `0.456` and `0.492`.

Compactly: Chebotarev's minor theorem fails at 2-power order exactly along the symmetric families; the prize asks whether anything
else fails — in characteristic zero (no: rigidity, provable) and at `r` (no: generic, not provable today). The one route I see to an
unconditional instance theorem is to prove that **every line that matters is symmetric**, because on symmetric lines the prime side
is a lattice statement, which is decidable (§2).

---

## 1. The pull-back lemma `[D]` (peer review by lane T pending; proof sketch below)

**Lemma (pull-back monotonicity in the conductor).** Let `n′ | n`, rate ½ on both polygons, `μ_n ⊂ F`, and `π: μ_n → μ_{n′}`,
`x ↦ x^{n/n′}`. If `γ` is bad (Def. 4.3) for the line `(U, W)` on `μ_{n′}` with agreement set `S₂`, `|S₂| = n′/2 + a′`, then `γ` is bad
for the pulled-back line `(U∘π, W∘π)` on `μ_n` with agreement set `π^{−1}(S₂)`, `|π^{−1}(S₂)| = n/2 + a′·(n/n′)` — the same `δ`,
rung `a′·n/n′`. Distinct `γ` stay distinct. Hence

> `ε_mca(RS[F, μ_n, n/2], δ) ≥ ε_mca(RS[F, μ_{n′}, n′/2], δ)` for every `n′ | n` and every `δ` `⟨any⟩`.

*Proof sketch.* (i) The close codeword `P₂` (degree `< n′/2`) pulls back to `P₂∘π` of degree `< n/2`, agreeing with `u + γw` on
`π^{−1}(S₂)`. (ii) Not-jointly-close is preserved: if `A, B` of degree `< n/2` agree with `u, w` on `π^{−1}(S₂)`, write
`A = Σ_{i<n/n′} X^i A_i(X^{n/n′})` with `deg A_i < n′/2`; on the fibre over `y ∈ S₂` the `n/n′` points `x` satisfy
`Σ_i x^i A_i(y) = U(y)`, an invertible Vandermonde system, so `A_i(y) = 0` for `i ≥ 1` and `A_0(y) = U(y)` on `S₂`; `|S₂| > n′/2`
forces `A_i ≡ 0` for `i ≥ 1`, so `(A_0, B_0)` are jointly close downstairs, contradiction. ∎ (Hypotheses actually used: the code is
`{f : deg f < n/2}` on a group, the fibres of `π` are cosets of size `n/n′`, and `|S₂| > n′/2`. Any cyclic code whose polyphase
components have degree `< n′/2` would do — the general-first form is to be written by lane T.)

**Consequence.** With monotonicity in `δ` (spine item 4), an attack on the 256-gon at agreement `131` (rung 3, `δ = ½ − 3/256 =
0.4883`) is an attack on the deployed code at rung `12288`, hence at rung `8193`. The mixed-stratum draft's hypothesis 4 (tower
invariance) is therefore **not needed**: what decides `8193` is the distinct-`γ` count of the draft's line *on the 256-gon itself*,
which is exactly what lane X sampled (pin rule exact on 68 000 sets, zero collisions). If that count is `≥ 2^{127}` (the draft's law
gives `2^{143.08}/s` with `s ≤ 5` observed), then **`δ* ≤ 0.4883`** and the parametric law becomes `δ* ≈ 1 − ρ − c/log₂|F|` with
`c ∈ (3, 6)` rather than `2`.

---

## 2. The symmetry principle `[C]`

Let `G_N` be the dihedral group of the `N`-gon (rotations and reflections `s ↦ c − s`), acting on hole sets. The two census-bearing
families the repository knows are orbit-structured: the attack family (antipodal unions = orbits of `{±1}`) and the mixed stratum
(orbits of the Klein group `{s, c−s, s+h, c−s+h}`, `K = N/4` orbits, generating function `(1 + 3y + y²)^{K−1}`, growth `(5/4)^K`).

**(SP1) Characteristic-zero form.** For every horizon `N` and rung `a′`, the maximal certificate census over all lines on the `N`-gon
is attained, up to a factor polynomial in `N`, by a line whose certificates are unions of pieces of orbits of a subgroup `H ≤ G_N`,
`|H| ≥ 2`, and the census of such a line is a **product over orbits** `Π_O P_O(y)` of local polynomials (a transfer-matrix formula),
hence `≈ β^{N/|H|}` with `β` the growth constant of the orbit polynomial. *Why I believe it:* exact zeros are forced by symmetry
(vanishing-sum principle, §82 of the fold-clock note), the subtorus criterion (§83) is multiplicative over patterns, and every family
found so far (pairing, two-singles, reflection quadruples, mirror, mixed) is of this form. *What would refute it:* a line whose
census exceeds every orbit-structured line's by more than a polynomial factor at some `N ≤ 64` — checkable from the horizon.

**(SP2) Field form.** On an orbit-structured line the certificate value `γ` is a `Z[ζ_N]`-linear form in the orbit data (a signed
sum over orbit representatives, as `γ = e₁(Y)` is for the attack family). Then distinctness of certificates modulo `𝔭_p` is the
statement "no nonzero vector of an explicit box lies in `𝔭_p`" — a **lattice statement**, decided by the norm bound (`‖a‖ ≥ p^{1/φ}`)
or by enumeration, with an explicit exceptional set of primes of bounded density (as `E_att`, density `≤ 2^{−35.9}`).

**Consequence if both hold.** Safety at `δ` ⟸ (SP1 as an upper bound: every line's census `≤ poly(N)·max_H Π_O P_O`) ∧ (the orbit
product formulas, computed exactly) ∧ (SP2: the lattice certificate at `r`). The quadratic field statement `(H)` for general hole sets
is never needed; the answer point is **computable** as the first `(N, a′)` where `max_H β^{N/|H|}` falls below `√|F|`, and the
instance theorem is a characteristic-zero theorem plus a decidable certificate. This replaces `L1 ∧ L2 ∧ L3`: (SP1) is the strong
form of `L1 + L2`, (SP2) is `L3` made linear.

---

## 3. The horizon ladder — the central object

Define, for a horizon `N` (a power of two), a rung `a′ ≥ 1`, a rate `ρ`, and a field `F`:

> `Λ(N, a′) := max_ℓ #{distinct bad γ of ℓ on RS[F, μ_N, ρN] at agreement ρN + a′}`,

so that `δ = 1 − ρ − a′/N`, the deployed rung is `a′·n/N`, and by §1 `Λ` is non-decreasing under `N ↦ 2N` at fixed `δ`. The prize at
`(ρ, F, ε*)` is: **the largest `δ` such that `Λ(N, a′) ≤ ε*|F|` for every `(N, a′)` with `1 − ρ − a′/N ≥ δ`.** Every result in the
repository is a cell or a bound in this table. Known cells at rate ½, `F = F_r` (`ε*|F| = 2^{126.857}`):

| `(N, a′)` | `δ` | lower bound (attack) | upper bound (safety) | status |
|---|---|---|---|---|
| `(256, 2)` | `0.4922` | `3^{82} = 2^{129.97}` (two-term line, `(★′)`) | — | **attacked** `[P]` |
| `(256, 3)` | `0.4883` | mixed stratum `≥ 2^{143.08}/s` `[C]`, pin rule and law sampled `[M]` | clique layer `2.03·C₁`; linear-type layer 2 `≤ 11.42·C₁` (layers `≥ 3` uncounted) | **decisive, open** |
| `(256, 4…)` | `≤ 0.4844` | not examined (draft §7 item 5) | — | open |
| `(128, a′)` | `½ − a′/128` | `(64,32)`-type counts: `LB(32) = 5.65·C₁(32)` exact; `LB(64) ≈ 492·C₁(64) = 2^{68.8}` | — | below budget `[T]`/`[M]` |
| `(512, 1)` | `0.498` | list `C(255,128) = 2^{250.7}` (antipodal, KKH C.7) | — | attacked (list) `[P]` |
| all `(N, a′)` with `δ ≤ 0.293` | Johnson | — | field-free | **safe** `[P]` |
| coordinate line, every `(N, a′)` | from rung `39 088` at `n = 2^{20}` | — | conjugacy lever, `E = ∅` | safe (one line) `[P]` |

The attack side of the table is filled from the horizon up by exact enumeration of orbit-structured lines (cheap); the safety side
needs (SP1) or a line-free statement. The answer point is the first `δ` (from the top) where no attack cell exists *and* a safety
bound covers every line — today that is Johnson; the candidate above Johnson is wherever the `(256, a′)` column goes quiet.

---

## 4. The chain, general-first (replacing `L1 ∧ L2 ∧ L3`)

| level | hypotheses | statements | status |
|---|---|---|---|
| 0 | any `F`-linear code, any field | census = error (E0), one rung suffices, interleaving free (MCA by Jo26; list by the projection lemma for `|F| < 2^{256}`) | `[P]`, Lean |
| 1 | cyclic code on a 2-power polygon, readout window `W` | fold calculus (digital, gate, carry tree, slack law — code-free), pull-back lemma (§1), carrier transport, subtorus criterion parametric in `(a, δ)` | `[P]` except §1 `[D]` |
| 2 | `W` an interval (RS) | Newton on an initial segment turns power sums into `e_j` — the one place RS is forced (lane A's audit); window theorem, top gap ⟹ cosets, Theorem R | `[P]` |
| 3 | characteristic zero | the exact half: classification of exact zeros of the true minor; **(SP1)** and the orbit product formulas | open, provable |
| 4 | all primes `p ≡ 1 (mod n)` outside an explicit `E` | attack: `E_att` (density `≤ 2^{−35.9}`); linear-type layer: `E_lin` (`≤ 2^{−139}`); **(SP2)** lattice certificates | `[D]` pending harness; (SP2) open |
| 5 | the named prime | `r ∉ E_att` `[T]`, `r ∉ E_lin` `[T]`; `r ∉ E_{SP2}` by enumeration or norm bound | decidable once (SP2) is stated |

Where (SP1) fails or is not proved, level 3–5 fall back to the present `L1 ∧ L2 ∧ (H)` with `(H)` stated once, line-free, on the
true minor — a conditional theorem.

---

## 5. Three deliverables that exist today

1. **The attack theorem, for all primes outside `E`.** Rung `a_att(n, b)` is attacked at every `p ≡ 1 (mod n)` with `log₂ p = b` in the
   admissible window, `p ∉ E_att`; `r ∉ E_att` certified. Once the `(256, 3)` cell is settled, restate at the new rung.
2. **The characteristic-zero structure theory of certificates on 2-power polygons** — the fold calculus, Lam–Leung/top gap, the window
   theorem, Theorem R, the subtorus criterion, the orbit families — and, as its target theorem, **(SP1)**.
3. **The field half as one statement.** Either (SP2) with its lattice certificate, or, failing that, `(H)` on the true minor with the
   averaged theorem (per fixed pencil, density `2^{−103.8}`), the crystal theorem and the strong linear theorem as evidence — a
   conditional theorem at the instance. The paper's authors would recognise all three as progress; none is a `δ*` claim.

---

## 6. Working rules (from today's errors)

- **Attacks first, from the horizon.** Before any safety work at a rung, enumerate orbit-structured lines on the smallest polygon
  where the rung is visible; by §1 every small-conductor attack is a deployed-size attack. Any draft that *lowers* the answer point
  gets its decisive computation within a day (the mixed stratum waited fifteen).
- **One statement per open item, on the true object**, naming polynomial, window, place and quantifier order. Today's three
  corrections were the same error (model minor quoted for the true one); lane C's finding that the averaged theorem is per pencil,
  not per prime, is a quantifier error that had reached the chain write-up.
- **Reviewer gate and harness gate on everything**, including the orchestrator's own derivations (the interleaving factor was mine).
- **Decide the field-half target** before investing further in `L3`'s middle: (SP2) if (SP1) advances; otherwise the conditional theorem.

---

## 7. Immediate next steps

1. Lane T: peer-review §1 and write it as a lemma in general-first form; check it against `K.method.the_rung_is_counted_two_ways`
   and the spine's "rung 8193 ↔ rung three at level 256" (a different correspondence; both should hold).
2. Lane X: the exact distinct-`γ` census of the mixed stratum at `(64, 32, 3)` (`≈ 1.5·10^9` values, sort-based), then `LB(64)`
   exactly; this fixes `s` and the growth constant, and with §1 settles `(256, 3)`.
3. Fill the `(256, a′)` column for `a′ = 4, 5, …` with the same machinery to locate the new answer point; restate the parametric law.
4. Bank `E_att` / `E_lin` with harness `o026ui` (reviewed, fixes listed by lane R), restated at the new rung if it moves.
5. State (SP1) precisely enough to test at `N ≤ 64` (all lines vs orbit-structured lines), and look for a counterexample before
   attempting a proof.
6. Then: the exact half on the true minor via the subtorus machinery, aimed at (SP1), with the sporadic zeros as the base case.

**The prize is not proved.** What is proved is the spine; what this note adds is one lemma `[D]`, one conjecture `[C]`, and an order of work.
