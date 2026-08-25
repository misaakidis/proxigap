# The Lean side of `THE_PROOF.md` — §2¾, §5, §7, §8 landed

*2026-08-25.  `THE_PROOF.md` (assembled R517, audited R522–R527) is now the
proof core, and its §11 ledger lists, among the remaining work, "**Lean (~8
elementary lemmas)**".  This note maps that ask onto `terminal-lean` and records
the four that landed today: the **full-rank transfer** (§5), the **corner
theorem** and **overshoot-emptiness** (§7), and the **row/window laws** (§8).
Three new modules — `Chain/Gate`, `Chain/Corner`, `Chain/Transfer`.  `lake
build`: **3034 jobs, 0 sorries, 0 warnings**, every theorem `#print
axioms`-clean.*

## 1 · THE_PROOF § ↦ Lean, as of today

| THE_PROOF | statement | Lean | status |
|---|---|---|---|
| §3 chart | `e_j(T) ≡ C(m,j)` mod `𝔮` — Pascal is the leading theory | `Chain/Digital.digital_congruence` | **P** |
| §3 chart | which `j` survive: bits, and `m = 2^r−2` ⟹ even `j` die | `Chain/Lucas` (`odd_choose_iff`, `even_family_empty`) | **P** |
| §3 antichain | `Res(A_U,B_U) = ±∏(u_i+u_j) ≠ 0` for pair-free `U` | `Chain/Polyphase.two_mul_oddHalf_eval`, `oddHalf_eval_ne_zero` (root-by-root) | **P** |
| §4 | a lie is a gapped locator; `cert = ±e_a` | `Chain/Locator` (A9) + `Chain/BinomialLine.binomial_line_witness` | **P** (monomial pair) |
| §4 | the carry tree `V_T = ∏_b D_{U_b}(X^{2^b})` | `Chain/Stratum.gen_carry` | **P** (one level) |
| **§5** | **the fold preserves the gap — full row rank, "two lines"** | **`Chain/Transfer.no_row_dependency`, `polyphase_no_row_dependency`** | **P** *(new)* |
| §5 | the Pell coupling `A² − yB² = ±V_Ū` | `Chain/Polyphase.pell_gen` | **P** |
| **§6** | **pin or pay**: pinned ⟹ rung does not grow; free branch pays exactly the carry | **`Chain/Slack.pinned_rung_le`, `free_payment_eq_carry`, `free_slack_eq`** | **P** *(new)* |
| **§7** | **corner: `V = X^a + c`, a `μ_a`-coset** | **`Chain/Corner.locator_corner`, `corner_coset`** | **P** *(new)* |
| **§7** | **overshoot ⟹ empty** | **`Chain/Corner.overshoot_empty`** | **P** *(new)* |
| **§7** | **the slack law `σ′ = σ/2 − u`, and termination in `⌈log₂σ₀⌉` folds** | **`Chain/Slack.slack_renormalization`, `slack_terminates`** | **P** *(new)* |
| **§8** | **row law: alive runs have length exactly `2^{v₂(m)}`** | **`Chain/Gate.alive_run`, `le_two_pow_of_run`, `run_law`** | **P** *(new)* |
| **§8** | **window law: a rung-`a` window is alive iff `2^{⌈log₂a⌉} ∣ m`** | **`Chain/Gate.window_law`** | **P** *(new)* |
| **§8** | **sign law** (even mass ⟹ live index odd) | **`Chain/Gate.sign_law`** | **P** *(new)* |
| **§8** | **corner-carry law**: a corner is carry-free iff `a = 2^k` | **`Chain/Gate.corner_carry_free`** | **P** *(new)* |
| **§1 scope** | `δ^*` **above Johnson** at `ρ = ½, ¼, ⅛`; band width `< 4·10^{−3}` | **`Chain/Scope`** | **P** *(new)* |
| §9 | `δ^* = 1 − ρ − a^*/n` **is** the grid point at threshold `κ + a^*` | `Chain/PartA.gridThreshold_answer_point` | **P** |
| **§2¾** | **the bridge `Bad(L) = image(S ↦ γ_S)` — every pair** | **`Chain/Bridge.mcaBadSet_eq_image`, `mcaBadCount_eq_ncard_image`, `set_trichotomy`** | **P** *(new)* |

## 2 · What landed today, and why each is short

**§5, the transfer** (`Chain/Transfer`).  THE_PROOF says the full-rank claim is
two lines, and it is: from `p·B + q·A = 0` we get `A ∣ p·B`; relative primality
gives `A ∣ p`; the degree bound `deg p < deg A` then forces `p = 0`, and `A ≠ 0`
forces `q = 0`.  The coprimality it consumes is
`Chain/Polyphase.isRelPrime_polyphase_gen` — pair-freeness makes the Pell form
squarefree, so the halves share no factor.  **The lemma never mentions the rung**,
which is exactly THE_PROOF's "all rungs are rigid because the same resultant is
nonzero at every rung".

**§7, the corner** (`Chain/Corner`).  Vieta plus the gap: at `|T| = a` the gap
kills every middle coefficient, leaving `V_T = X^a + (−1)^a e_a(T)`; and any two
roots of `X^a + c` satisfy `(x/y)^a = 1`, which is the coset.  *A hypothesis the
prose omits:* the statement is **false at `a = 0`** (`vanish ∅ = 1`, not `2`), so
`0 < a` is carried explicitly.  Overshoot is the same reading one step further —
a gap longer than the mass reaches `e_m(T) = ∏_{x∈T}x`, and a vanishing product
on a domain that omits `0` is a contradiction.

**§8, the gate** (`Chain/Gate`).  With `m = 2^v·q`, `q` odd, `m − 1` has bits
`0…v−1` set and **bit `v` clear**.  Alive indices are the submasks of `m−1`
(`Chain/Lucas.odd_choose_iff`), so the free low bits give a run of length `2^v`;
and no run is longer because `(d + 2^v)/2^v = d/2^v + 1` has the *opposite*
parity, so one of `d`, `d+2^v` has bit `v` set.  That single clear bit is the
gate.  The window law then reads `a ≤ 2^{v₂(m)} ⟺ 2^{⌈log₂a⌉} ∣ m` through
`Nat.clog`.

## 3 · Verification outside the kernel

* Row law: longest alive run `= 2^{v₂(m)}` for **all `m < 300`** (299/299).
* Window law: "a run of length `a` exists ⟺ `2^{⌈log₂a⌉} ∣ m`" for all `m < 300`
  and all `a ≤ 32` (299/299).
* Corner theorem, both directions over `𝔽₉₇`: every coset `t·μ_a` has the maximal
  gap (30/30), and every gapped `a`-set is a coset (209/209).
* (Earlier, same session: Kummer 14400/14400; the subcube 37820/37820; the
  pairwise-sum evaluation 3000/3000; the graded witness/certificate law
  brute-forced end to end at `(97,16,4)`, 1185/1185.)

## 4 · §8 is complete; the scope claim is checked

The second pass added §8's remaining two rows and §1's scope claim:

* **Sign law** — at an even mass `m − 2` has bit `0` clear, so no submask has it
  set: the live elimination indices are exactly the odd ones.  Three lines on
  top of `odd_choose_iff`.
* **Corner-carry law** — the window law at `m = a` says the corner window is
  alive iff `2^{⌈log₂a⌉} ∣ a`, and divisibility plus `a ≤ 2^{⌈log₂a⌉}` forces
  equality: *a corner is carry-free iff the rung is a power of two.*
* **Scope** (`Chain/Scope`) — THE_PROOF §1 claims `δ^*` sits above the Johnson
  bound in every menu row.  That is checked here **against `Real.sqrt` itself**,
  not against a decimal: `1 − ρ − x > 1 − √ρ` is `(ρ + x)² < ρ`, which `norm_num`
  settles exactly at `ρ = ½, ¼, ⅛` with `n = 2^20`, `a^* = 4097`.  The attack
  band's relative width `a^*/n < 4·10^{−3}` is the same arithmetic.

Verified outside the kernel: sign law 2393/2393 (`m < 300` even), corner-carry
law 199/199 (`a < 200`), and the three scope rows numerically.

## 5 · The bridge, for every pair

`Chain/Bridge` proves §2¾ in the library's own language, for an arbitrary
submodule `C` and an arbitrary pair:

* `set_trichotomy` — at one set, exactly one of: the **pair** agrees (rank 0, the
  good event); it does not and exactly one challenge is certified (rank 1); none
  is (rank 2).
* `existsUnique_cert` — hence the certificate is a genuine **function** on
  witness sets.
* **`mcaBadSet_eq_image`** — `Bad(L) = cert '' {S : S is a witness}`, an
  *equality*; and `mcaBadCount_eq_ncard_image` counts it.

The mechanism is the subtraction lemma once: two certified challenges at one set
would put it in the correlated stratum, which Definition 4.3's mutual clause
deletes.  **No smoothness, no domain, no prime** — exactly THE_PROOF's "two lines
of rank algebra, no smoothness, no counting, every pair".

What is *not* formalized is THE_PROOF's **packaging** of the same content through
the classical GRS dual `λ_i(f) = Σ x^i f(x)/V_S'(x)`; the library expresses the
syndrome in locator coordinates instead (`Chain/Locator`'s A9), which is where
the rest of the chain computes.

## 6 · The named ask is discharged

`Chain/Slack` closes the last two rows — pure integer arithmetic over `ℤ` (so
that overshoot `σ < 0` is expressible):

* **the slack law**, division-free: `2m' = m − u` and `2a' = a + u` give
  `2σ′ = σ − 2u`, i.e. `σ′ = σ/2 − u`;
* **pin or pay**: `u ≤ a` ⟹ the rung does not grow (and halves at `u = 0`,
  §5's cell-closed case); and in the free branch the rate-two payment `a + 2F`
  with `F = (u−a)/2` **is** the carry `u` — so §6's `σ/2 − a − 2F` and §7's
  `σ/2 − u` are the same number, a consistency the prose asserts by writing both;
* **termination**: if each fold at least halves the slack then `2^k σ_k ≤ σ_0`,
  so `σ_k ≤ 0` as soon as `2^k > σ_0` — which is what makes §7 a *dichotomy*
  (`Chain/Corner` is what happens when it lands).

So THE_PROOF §11's "~8 elementary lemmas" are all formalized: **§2¾** (every
pair), **§5**, **§6**, **§7**, **§8** (complete), with §1's scope claim and §9's
grid dictionary alongside.

**What is deliberately not here**, and is marked throughout: THE_PROOF's
GRS-dual *packaging* of §2¾ (the library uses locator coordinates); the **census
itself** — §9's `β_free(N) = H(μ)N − Θ(log N)` is mathematics, not bookkeeping;
and everything in §11's open list (★ at the named prime, the `ρ = ½` edge, the
safety half's extremality/uniform bound, the list-decoding half).

## 7 · The corner theorem, live — and two gates that coincide

`Chain/Corner.corner_witness_coset` composes B6's witness criterion with the
corner theorem, which is THE_PROOF §2¾'s closing parenthetical made literal: at
the corner, a witness set's error support **is** a `μ_a`-coset, and
`corner_cert_eq_prod` gives its certificate as `±∏_{x∈T}x` — the torsor
coordinate `±t^a`.  `Chain/Gate.clog_bracket_entry` and `answer_rung_window` add
§9's reading: at the answer rung `a^* = 2^{s−1}+1` the window law demands
`2^s ∣ m`, one fold more than the previous bracket.

**Brute-forced end to end over `𝔽₉₇`, `n = 16`** (every witness support of a
corner binomial line, by interpolation):

| rung `a` | witness supports | all `μ_a`-cosets? | certificate `= ±∏T`? |
|---|---|---|---|
| 2 | 8 | 8/8 | 8/8 |
| 3 | **0** | — | — |
| 4 | 4 | 4/4 | 4/4 |

The zero at `a = 3` is the corner theorem biting: a `μ_3`-coset cannot sit inside
`μ_16`, so no corner witness exists.  **And that is the same gate the corner-carry
law states from the other side** — `Chain/Gate.corner_carry_free` says a corner
is carry-free iff `a = 2^k`.  On a smooth domain the two conditions are
*identical* (`a ∣ 2^h ⟺ a` is a power of two), so the mod-`𝔮` gate and the
coset-divisibility gate are one condition proved twice, by unrelated arguments —
bit arithmetic on one side, Vieta on the other.  (Off a smooth domain they part
company, which is why the digital theorem is fenced to rings with an `𝔽₂`-point.)

**Library state at the close of this note:** 34 modules, 431 declarations, 329
public theorems — all `#print axioms`-clean in one exhaustive pass (300 report
exactly `propext, Classical.choice, Quot.sound`; the other 25 a strict subset);
no duplicate names; every documented citation resolves; `lake build` 3037 jobs,
0 sorries, 0 warnings.
