# Handoff — the accident program (2026-08-12)

*Supersedes `HANDOFF_20260811_the_accident_program.md` for everything after its §5. Read §1–§3
to know where the prize stands, §4 before proposing anything, §5 for what to actually do.
The earlier handoff is still correct on §1–§4 and is not withdrawn; this one carries the
corrections and the rounds since.*

---

## 1. The object

`𝒞 = RS[𝔽,ℒ,k]`, `ρ ∈ {1/2,…,1/16}`, `ε* = 2^-128`, flagship `n = 2^20`, `k = 2^19`,
`|𝔽| < 2^256`. Reduced to **the wall**:

> `N(p,ω) = #{v ∈ {0,±1}^m ∖ 0 : Σ_j v_j ω^j ≡ 0 (mod p)} ≤ 1023`,
> at `u = 256`, `m = 128`, `p ≈ 2^252.15`, budget `B = 1024`.

Two load-bearing reformulations: **Theorem 73** `p(N+1) = 3^m + u·Tr(η)`, and the **ω-free
form** `m·N(p) = #{v : p | 𝒩(v)}` with `𝒩(v) = Norm_{ℚ(ζ_u)/ℚ}(V_v(ζ_u)) = Res(x^m+1, V_v)`.

**Best bound: `N ≤ 2^37.8`** (lattice theta, `ACC.THETA`) — 27.8 bits short, and **provably
the method's floor** (`ACC.THETA.FLOOR`): it closes iff `p ≥ 2^375`, and the prize's
`|𝔽| < 2^256` sits inside that blind gap.

## 2. What the last session added

**Energy and the ledger.** `E(v) = log w − (2/m)log|𝒩| = (1/m)log(w^m/𝒩²) = D_KL(U‖I_v)` —
the log AM/GM gap of the conjugate intensity spectrum, an exact integer ratio, and a KL
divergence, all the same thing (`ACC.ENERGY`). It refines the floor to `w ≥ p^{2/m}e^E` and
is invariant on `G`-orbits. The ledger `Σ_p v_p(𝒩)log p = (m/2)(log w − E)`
(`ACC.LEDGER.PRIME`) makes primes and energy exactly complementary — the Arakelov split of
`Res(x^m+1,V_v)`.

**The cube is `𝒪/3𝒪`** (`ACC.TRANSVERSAL`, spine). `{0,±1}` is the balanced residue system
mod 3, so the cube ∪ {0} is a complete transversal, `|𝒪/3𝒪| = 3^m`. Confirmed by an exact
prediction (160 of 6560, with `𝒩 mod 3` equidistributed 3200/3200). This retires "why 3",
gives Thm 152's non-closure a *definitional* mechanism, and makes the two-crystal collision
a **two-prime** statement (place 3 vs place `p`).

**Crystallography, and it is exact, not analogy.** Space group `Hol(ℤ/u)` of order `2^{2t−1}`
with an **antiperiodic** Bravais lattice; the crystallographic restriction is **saturated**
(`φ(u) = rank`). Wyckoff positions **are** the dyadic shells (`ACC.WYCKOFF`). The band cutoff
is a crystal field. Selection rules are the residue-degree divisibility. The phonon band is
**flat** — one fact unifying no-kinetic-term / no-free-couplings / no-evolution /
disorder-in-the-boundary (`ACC.FLATBAND`). Two theorems: the **systematic extinction** of all
even rows (`ACC.EXTINCTION`) and **every prize accident sits at the general Wyckoff position**
(`ACC.GENERALPOS`), which closes the short-orbit loophole so `N ∈ {0,256,512,768}` and the
first violation is exactly `1024`.

**Corpus:** namespace `ACC`, track `accident`, cluster `the wall` — **55 claims**, ledger
lints clean at 918.

## 3. Four things I got wrong, and what survives

This matters more than the positives; each was caught, and the pattern is the lesson.

| claim | what happened |
|---|---|
| **Thm 177 / `ACC.POISSON`** — "the spectrum does not repel" | **REFUTED by its own missing null.** Matched null (iid from `E`'s marginal) gives 0.3481 vs observed 0.3492. The statistic was pure marginal. Category error: repulsion is a property of *eigenvalues*; `E` is a functional value. |
| **`408` as "the universe-prime depth"** | **False friend.** The `408` in `(1+√2)^8 = 577+408√2` is a Pell *denominator*; the cosmological `408` is a 2-adic *valuation*. R134's title already said *v is an exponent, not a magnitude*. The prize's depth is **8**, `F(8) = 257`. |
| **"the crystal has no Hamiltonian"** | **False.** It has two (boundary `H_q = Σ‖p_r‖²`, and the bulk one, machine-checked). I had conflated R119's *no-kinetic-term* Hamiltonian with none. |
| **"abelian point group ⟹ no protected degeneracy"** | **Scope-stamped.** True for *linear* irreps; the Schur multiplier is `ℤ/2`, so projective irreps are 2-dimensional (`ACC.DOUBLEGROUP`). `ACC.ACCIDENTAL.DEGEN` itself is untouched — its proof uses `𝒩`-invariance. |

**The single most reliable source of false signal in this program is the per-orbit vs
per-vector distinction** (`ACC.RATE.ORBIT`). It has now produced a spurious result **seven
times**, three of them in one session. A `χ²` of 118.9 became `z = −0.32` on dividing by the
orbit size. *Make it the first check on any statistic computed over cube vectors.*

## 4. The no-go list — read before proposing anything

1. **Delsarte LP = MacWilliams = Theorem 73.** Design/incidence machinery returns the identity we started from (`ACC.DESIGN`, `ACC.RHSCREEN`).
2. **k-point and second-moment floors are lower bounds** and cannot cap `N`; the cap is on the *signed* trace and radial floors are blind to it (`ACC.WRONGSIGN`).
3. **Gram/rank is short by a provably tight factor 5.7**; **band-limited majorants give `2^128`**; **Frankl–Wilson inapplicable** (`ACC.DESIGN`).
4. **The module cage's flat hypothesis is empty** — the arsenal controls geometric means, the cage needs a minimum, order statistics separate them by `m` (`ACC.MINLAW`).
5. **The theta bound is exhausted from the dual side** (`ACC.THETA.FLOOR`), and a **weight floor cannot feed it** — the Gaussian majorant is decreasing in `‖x‖`, so a shell restriction removes nothing (`ACC.MASSGAP.DEAD`).
6. **A uniform energy mass gap is dead**: closing needs `E ≥ 1.288`, but `E_min` is non-increasing up the tower and `E_min(8) = 0.029012`, so `E_min(128) ≤ 0.029012` (`ACC.MASSGAP.DEAD`).
7. **`spec(E) ≠ spec(H)`**, and neither is a function of the other — `E` is Galois-invariant (to `1.1e−15`), `H` changes on 98–99.99% of vectors (`ACC.SPEC.SPLIT`). `E` is radial, `H` angular.
8. **Two-place equidistribution is dead** — the transversal is a *bijection*, so mod-3 data is `v`; the only coupling is via `|𝒩|`, which is the ledger (`ACC.TWOPLACE.DEAD`).
9. **The crystallographic route cannot bound the wall**, with its reason: space-group methods predict only **systematic** absences; the accident is an **accidental** absence (`ACC.CRYST.NOGO`).
10. **`𝔭𝔭̄ = (p)` is false** in a degree-128 split field; **the kill conjecture is refuted** by the 2-adic collapse; **P2 stands** — averages cannot cross a `∀`.

**Why so many structural routes die the same way.** Structure is exactly what Theorem 73
already encodes. The wall is about the *residue*. Any tool that only sees the symmetry
returns the identity.

## 5. What to do next

**NEXT-1 — close (BOT).** Still the best live item. Reduced to unit-orbit counting; needs
(W) [Weber, `h⁺(2^k)=1` — **hypothesis, not theorem**, say so wherever used] and (RIG′)
[the orbit-count form; do **not** resurrect (RIG), refuted by `ε·1 = ε`]. Tooling exists:
`experiments/unit_lattice.py`, `unit_closure.py`, `rigidity_probe.py`.

**NEXT-2 — (BULK).** Open, and **no candidate survives §4**. Do not spend a round without an
idea from outside the counting frame. The honest statement is that the 27.8 bits need a
*primal* constraint that does not already imply `N = 0`.

**Cheap open tickets, in priority order:**
1. **The `2^{−40}` audit** (`ACC.VACUUM` fence). Thm 151's prize vacuum figure rests on "`2^160` units", which resembles the log-unit lattice *covolume* (`2^{161.2}`) used as a *count*; independently `3^{−m/2}` at `m=128` is `2^{−101}`, not `2^{−40}`. Registered, not adjudicated. **Cheapest possible bit of hygiene.**
2. **The shell mode census.** Sites carry a *scalar* degree of freedom, so the vibrational rep is the permutation rep of `(ℤ/u)^×` on `ℤ/u`, decomposing over the dyadic shells (`ACC.WYCKOFF`). Exact, cheap, uncomputed.
3. **Do the two protection mechanisms bite?** `ACC.DOUBLEGROUP`'s projective 2-fold, and non-symmorphic zone-boundary sticking. Both unchecked, and both must be run against the fact that the observed ground-state pair is *not* protected.
4. **The defect cocycle** `δ(v,w) = v·w − lift(v̄·w̄) ∈ 3𝒪` — well-posed, unexamined, probably empty.

## 6. Standing method rules

- **No subagents** without explicit permission; never Fable for subagents.
- **Do not poll** long computations; wait for completion.
- **Run the null that would produce your statistic without structure**, before reading it as structure. (Thm 177.)
- **Check the unit of independence** — orbit, not vector. (Seven instances.)
- **Evaluate a hypothesis on degenerate inputs before registering it.** ((RIG).)
- **Enumerate symmetric subfamilies a search cannot reach before trusting its floor.** (the kill conjecture.)
- **Re-measure the number an argument rests on.** (Thm 152's `0/2016` was 41% at `m=8`.)
- **Read the neighbouring theorem before calling something unexplained.** (the 96 non-window units *were* Thm 153.)
- **Read the source, not the summary.** Reading `Hamiltonian.lean` decided `spec(E)` vs `spec(H)` in one round.

## 7. Where things are

**Notes this session:** `ORCH_the_energy_of_a_prime`, `_the_intruder_state`,
`_spec_E_vs_spec_H`, `_the_vacuum_transversal`, `_the_two_place_route`,
`_the_crystallographic_categorization`, `_the_lecture_readout`, `_the_extinction_round`
(plus the 24 in the prior handoff). **`DEEP.md`** is the standing deep-theory document,
speculative by construction and labelled so.

**Scripts:** `experiments/` — reusable: the numpy meet-in-the-middle accident counter
(`subB_census.py`, validated exactly against brute force) and the exact tower norm `tnorm`.
New: `prime_energy.py`, `pell_ground_state.py`, `degeneracy_class.py`, `spec_E_vs_H.py`,
`vacuum_transversal.py`, `two_place.py`.

**Refs:** `refs/crystal_lecture_structure_and_symmetry.md` — external transcript, garbled,
flagged non-citable in its own header.

**Corpus:** `corpus/ledger.json` is the single source of truth; `views/` is generated and
must never be hand-edited.

**Operational hazard, hit four times.** A concurrent process (the physics track) runs
`git reset --hard origin/main` on this checkout, rewinding it below commits this session had
already pushed. **If files you wrote appear missing, run `git log --oneline origin/main`
before concluding anything is lost** — `git fetch origin main && git merge --ff-only
origin/main` restored everything every time. The same hazard clobbered `corpus/ledger.json`
once; recover by backing up the working copy, `git checkout -- corpus/`, fast-forwarding,
then re-adding the lost claims.
