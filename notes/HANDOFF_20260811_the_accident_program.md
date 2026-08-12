# Handoff — the accident program (2026-08-11)

*Session handoff for the ORCH accident-counting track: `notes/ORCH_the_closed_loop.md`
through `notes/ORCH_the_module_cage.md` (24 rounds), plus `DEEP.md`. Read §1–§3 to know
where the prize stands; §5 is the only part that tells you what to do next.*

---

## 1. The object, in one page

The prize (eprint 2026-680, Arnon–Boneh–Fenzi) asks for a proximity gap for
`𝒞 = RS[𝔽,ℒ,k]` at rates `ρ ∈ {1/2,1/4,1/8,1/16}`, error `ε* = 2^-128`, flagship
`n = 2^20`, `k = 2^19`, `|𝔽| < 2^256`, `δ* = 1/2 − 1/256 − 1/n`.

The program has reduced the flagship instance to a **counting statement about ternary
vectors and a single prime**:

> **`N(p,ω) = #{v ∈ {0,±1}^m ∖ 0 : Σ_j v_j ω^j ≡ 0 (mod p)}`**, with `m = u/2`,
> `ω` a primitive `u`-th root of unity mod `p`.

The **critical rung** is `u = 256`, `m = 128`, `p ≈ 2^252.15`, and the statement that
must hold — **"the wall"** — is

> **`N(p,ω) ≤ 1023 = B − 1`** (budget `B = 1024`).

Everything below is about that inequality. Two exact reformulations are load-bearing:

- **Theorem 73** (pre-existing, banked): `p(N+1) = 3^m + u·Tr(η)`, `η` the period unit.
  This is the *identity* the whole track sits on; several "new" tools were later shown to
  be it in disguise (see §4).
- **The ω-free form (Thm 107):** `m·N(p) = #{v ∈ {0,±1}^m ∖ 0 : p | 𝒩(v)}`, where
  `𝒩(v) = Norm_{ℚ(ζ_u)/ℚ}(V_v(ζ_u))` and `V_v(x) = Σ v_j x^j`. **The root of unity is
  gone.** The wall is a statement about *one integer-valued form on the ternary cube*,
  not about a choice of `ω`. Every later round used this.

Standing constants: `α = 2/3 + √3/π`, `β = √3/π − 1/3`, `α − β = 1`, `C = α + β =
1.4359911`, `|G| = 2^244.15`, `3^m = 2^202.88`, `E[N] = 3^m/p = 2^-49.3`.

---

## 2. The state of the bound — the one table that matters

| method | bound on `N` | gap to `2^10` | where |
|---|---|---|---|
| trivial (`3^m`) | `2^203` | 193 bits | — |
| packing at `λ_1 = p^{1/m}` | `2^353` | worse than trivial | ORCH_the_theta_count |
| modular-form theta (banked) | `2^221` | 211 bits | pre-existing |
| exceptional-set Markov (Thm 145) | `2^185.9` **per band** | 176 bits | ORCH_the_proof_tree |
| band-limited majorants | `2^128` | 118 bits | ORCH_the_module_cage §3(d) |
| **lattice theta (Thm 162/163)** | **`2^37.8`** | **27.8 bits** | ORCH_the_theta_count |

**The best bound in the program is `N ≤ 2^37.8`, per-field and unconditional**, from the
Poisson/theta count on the ideal lattice `𝔭`:

> `#(𝔭 ∩ box) ≤ e^{πm/s²}·(s^m/p)·Θ_{𝔭*}(1/s)`, optimized at `s = p^{1/m}`, closed form
> `exp(πm·p^{-2/m})`.

Two facts about it are as important as the number:

- **Exact closing threshold:** the bound gives `≤ 1024` **iff `p ≥ 58^{64} = 2^{375}`**.
  The prize specifies `|𝔽| < 2^256`, which places its fields *squarely inside the
  method's blind gap*. This is not bad luck — the prize is hard exactly where dual
  lattice methods stop.
- **`2^37.8` is the method's floor, not its current best (Thm 164).** Pushing lower
  requires `λ_1(𝔭) ≥ 11`, which asserts `N = 0` — strictly stronger than the wall.
  Dual control alone caps here; anything better needs *primal* control that already
  implies the conclusion. Confirmed independently by the band-limited-majorant
  calculation (§3(d) of the module-cage note) landing at `2^128`.

**Read this as: the counting route is 27.8 bits from done and provably cannot be
finished by refining the same machinery.**

---

## 3. What is proved (the load-bearing results)

Ordered by how much weight they carry, not chronologically.

**(W1) The wall's elementary form (Thm 106).** The prize's flagship instance holds iff
`N ≤ 1023`, equivalently iff the accident set is at most **3 negacyclic orbits**
(`u | N`, Thm 108's closed loop). This is the statement to attack.

**(W2) The sparsity floor (Thm 107).** Every accident vector has Hamming weight
`w ≥ p^{2/m} = 16`, by the norm form's AM–GM. Sharp: Hadamard-type vectors attain it.
The accident set is *empty* whenever `p > m^{m/2}`. Galois-invariant, hence the orbit
structure of (W1).

**(W3) Mixed parity / weight-uniformity (Thms 109–112).** Accidents cannot be
weight-concentrated; the flatness deficit `Δ = Σ_{d≠0} Ã(d)²` on the negacyclic
autocorrelation `Ã(d) = A(d) − A(m−d)` obeys a nonzero floor for `w = 2^k, k ≥ 2`
(this floor is what instantly caught a `uint32` overflow that had produced an impossible
`Δ = 0`).

**(W4) Crystallization (Thm 126).** The first accident at a given `p` appears in the
bottom stratum `𝒩(v) = p` exactly (principal, rank-one) — the "crystallized" regime.
Everything in the module-cage round is conditional on this stratum.

**(W5) The exceptional-set theorem (Thm 145).** Unconditionally, at most `2^185.9`
fields per band violate the wall. A *per-band average*, not a per-field bound — do not
quote it as one.

**(W6) The eight-bit union ledger (Thms 133–135).** The union bound over the eight
sub-budgets, with the Galois canonicalization `⟨S⟩ ⋊ Gal` applied. Raw pair census showed
128× "attraction"; after canonicalization the true value is `a = 0.16` — **repulsion**.
See §4, this was a trap.

**(W7) The module cage (Thms 165–167).** `𝔭` is a rank-one `𝒪`-module; multiplication by
a generator `γ` is an exact injection turning "count ternary points of `𝔭`" into "count
integer points of `𝒪` in a `γ`-ellipsoid". This yields the program's **first per-field
sufficient condition** for the wall (the flat-generator corollary). Then, honestly
measured: the condition is **never met** in 60 principal specimens at `u = 32`
(conjugate minima `0.0004–1.140`, median `0.15`, against the `m/2 = 8` required; cage
radii `14–73000` against `< 2`). The reason is worth more than the theorem —
**the arsenal controls geometric means; the cage needs a minimum; order statistics
separate them by a factor `m`.**

**(W8) Repulsion, measured (M156, Thms 157–160).** `a ≈ 0.16`, `Δ = −0.164` at the
mechanism level. The second prime of the prize crystal is **3**, and it gives `√3`
(Thm 160). Constants placed: `C = π` at `ℓ ≈ 202`; `C = e` at `ℓ ≈ 71`.

**(W9) Crystal spectroscopy (Thms 130–132).** Level `k(p) = v₂(p−1)`, Boltzmann
occupancy `2^{-k}`, selection rule `f_q = ord_u(q) | v_q(𝒩)`. This is the working
dictionary for the `DEEP.md` infinite-crystal material.

**The registered proof tree (Thms 144–146).** The prize is proved **modulo two gaps**:

- **(BOT)** — the bottom stratum. Reduced to **unit-orbit counting**; needs
  hypothesis **(W)** (Weber, `h⁺(2^k) = 1`) plus **(RIG′)**, the orbit-count form of
  rigidity. *(The original (RIG) was refuted by the degenerate input `ε·1 = ε`; (RIG′)
  is the repaired statement. Do not resurrect (RIG).)*
- **(BULK)** — open. No route currently proposed that survives §4.

---

## 4. The no-go list — read before proposing anything

Each of these was attempted in this session and closed. Re-deriving them costs a round.

1. **Delsarte LP = MacWilliams = Theorem 73.** The block-design/incidence machinery,
   applied to this object, *returns the identity the program started from*. Not a new
   constraint.
2. **k-point and second-moment floors cannot cap `N`.** They are lower bounds. The
   radial/angular tensor split explains why: they constrain the radial factor, the wall
   is angular.
3. **Frankl–Wilson is inapplicable** (wrong intersection structure).
4. **Gram/rank bounds are short by a provably tight factor 5.7** — Hermite `γ₂ = 2/√3`
   is *attained* in dimension 2, so `|⟨v_i,v_j⟩| ≤ 8` cannot be improved.
5. **Band-limited majorants give `2^{128}`**, far worse than the Gaussian's `2^{37.8}`.
   The Gaussian's soft tail is essential.
6. **The module cage's flat hypothesis is empty** by exponential order statistics (W7).
7. **The kill conjecture (`Δ_min > 19`) is refuted** — died in one round to the 2-adic
   collapse (`Δ = 10` at the `4ℤ` level). *Banked lesson: enumerate symmetric
   subfamilies a search cannot reach before trusting its floor.*
8. **`𝔭𝔭̄ = (p)` is false here.** Imaginary-quadratic intuition; in a degree-128 split
   field it would "prove" all accidents perfect. Caught before it was written down.
9. **The P2 barrier stands:** averages cannot cross a `∀`.

**Six logged regime-mismatches, one of them inside my own tooling** (M155: a script
printed a Poisson prediction of `8.63` using the *vector* rate when the correct *orbit*
rate — since `u | N` — is 64× smaller, `0.135`. `0 vs 8.63` would have read as the
strongest anti-condensation result in the program; the truth is `0 vs 0.13`, no signal.)
**Always check whether a rate is per-vector or per-orbit before believing a null.**

---

## 5. What to do next

In priority order.

**NEXT-1 — close (BOT) via unit orbits.** The reduction is done; what remains is
(W) + (RIG′). (W) is Weber's problem for `2`-power conductors and is *hypothesis, not
theorem* — say so wherever it is used. (RIG′) is the orbit-count form; the tooling
(`experiments/unit_lattice.py`, `unit_closure.py`, `rigidity_probe.py`) exists.

**NEXT-2 — the 27.8 bits. ~~Combine the theta bound with the weight-≥16 shell.~~
CLOSED 2026-08-12 — do not attempt.** See `notes/ORCH_the_energy_of_a_prime.md` §6
(Thm 174, `ACC.MASSGAP.DEAD`). Two independent reasons:

1. The Gaussian majorant `1_box(x) ≤ e^{π(m−‖x‖²)/s²}` is *decreasing* in `‖x‖`, so
   restricting to the shell `w ≥ W` removes nothing from it. **A weight lower bound
   cannot feed the theta bound at all** — the theta machinery is an ℓ² sum over the
   lattice and cannot see support structure. This is `ACC.MINLAW`'s mean-vs-minimum
   pathology in a new costume.
2. Closing the bound needs effective weight `58`, i.e. an energy gap `E ≥ log(58/16) =
   1.288` nats (energy `E` as in Thm 168). But `E_min` is *non-increasing up the tower*
   by the dilation lift (Thm 173), and exhaustive computation at `m = 8` gives
   `E_min(8) = 0.029012`. Hence **`E_min(128) ≤ 0.029012` unconditionally** — a factor
   44 short. "Prove a uniform mass gap" is dead.

Any improvement to the sparsity floor must come from the **`p`-dependence** of the
energy, never from a uniform bound. That is the surviving form of this item.

**NEXT-3 — (BULK).** Open, and no candidate survives §4. Do not spend a round here
without a new idea from outside the counting frame.

**Standing methodological constraints** carried over from the user:
- **No subagents** until explicitly permitted. Never Fable for subagents.
- **Do not poll** long computations; wait for completion.
- Evaluate every registered hypothesis **on degenerate inputs before registering it**
  (the (RIG) lesson).

---

## 6. Where things are

**Notes (this session, in order):** `notes/ORCH_the_closed_loop.md`,
`ORCH_the_flatness_barrier.md`, `ORCH_the_glassy_rung.md`, `ORCH_the_broken_gate.md`,
`ORCH_the_arsenal.md`, `ORCH_the_unit_window.md`, `ORCH_the_first_accident.md`,
`ORCH_the_waterline.md`, `ORCH_the_crystal_spectroscopy.md`, `ORCH_the_eight_bits.md`,
`ORCH_the_angle_of_a_prime.md`, `ORCH_the_three_critical_lines.md`,
`ORCH_the_proof_tree.md`, `ORCH_the_ternary_units.md`, `ORCH_the_vacuum_crystal.md`,
`ORCH_the_alphabet_ladder.md`, `ORCH_the_two_primes_and_the_next_step.md`,
`ORCH_the_repulsion_measured.md`, `ORCH_the_wrong_sign.md`,
`ORCH_the_second_prime_sqrt3.md`, `ORCH_the_theta_count.md`, `ORCH_the_module_cage.md`.

**`DEEP.md`** (repo root) is the standing deep-theory document (§1–§8): the infinite
crystal, adeles, primes on energy levels, the RH material. It is *speculative by
construction* and labelled as such; the prize-bearing content is in the ORCH notes.

**Scripts:** all under `experiments/`. The two reusable pieces are the numpy
meet-in-the-middle accident counter (`subB_census.py`, validated exactly against brute
force: `2304/1344/1056` at `m=16`) and the exact tower norm `tnorm` (used throughout).

**Corpus:** claims from this session are in namespace **`ACC`**, track `accident`,
cluster `the wall`. `corpus/ledger.json` is the single source of truth; `views/` is
generated and must never be hand-edited.

**Operational note.** This repo has a concurrent process (the physics track) pushing to
`main`. Twice this session the working tree was silently rewound below my own pushed
commits by its `git reset --hard origin/main`. **If files you wrote appear to be
missing, check `git log --oneline origin/main` before concluding anything is lost** —
`git fetch origin main && git merge --ff-only origin/main` restored all 24 notes.
