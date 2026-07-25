# Leverage ranking: what actually moves the FRI/STARK picture

*2026-07-25. Written after auditing the recent C1 commits (`5999dad` … `a5d85f5`) against the
deployment ledger. Purpose: separate "progress on C1" from "progress toward FRI/STARK impact" —
they are not the same axis, and the highest-leverage item is currently **not** C1.
Sources: `c1_fold_sieve.md`, `c1_automatic_norms.md`, `fri_deployment_benchmark.md`,
`circle_covered_strip_transfer.md`, `xline_rs_transport_audit.md`, `deployed_field_design_and_ledger.md`,
`fri_das_repricing.md`. No new mathematics; status assessment and prioritization only.*

---

## 0. Two independent boundaries, not one

The covered strip is limited by **two** things, and conflating them has repeatedly produced
overclaims in both directions:

| Boundary | Nature | Moved by |
|---|---|---|
| **C1 / fold line** | proof gap | proving the sieve inequalities |
| **Field gating** `γ* = (1+log₂n)/(2 log₂p) < γ_J = √ρ−ρ` | arithmetic fact about the host | choosing `log₂p`, **or `f`** |

Closing C1 does **nothing** for a host that fails field gating. Improving field gating does
**nothing** for the conversion. Both are required for a deployment claim, which is why the
honest headline is: *no covered-strip soundness bits are claimable for any 31-bit deployment
today, for two different reasons.*

---

## 1. Status of the recent C1 work — sharper structure, no closed inequality

`c1_fold_sieve.md` §6 verdict, unchanged by the recent commits: *"no unconditional inequality is
proved yet."* What the commits did add is real:

| Commit | Content | Tag |
|---|---|---|
| `5999dad` | Lemma I equality lifts; `Ker(Norm)` characterization; Thm H (`\|Nβ\| = M_{n/2}(α)²`) | **[THM]** |
| `a384a3a` / `d4025ac` | `V(n)` repaired (auto2 at `n/2`, deep fold at `3n/8`); F4 unified as depth-`m` fold selector; `n=64` carrying census | [EMP] |
| `d4fa172` | fold-depth detector fixed; Identity ★′ banked | [EMP] |
| `a5d85f5` | **★′ = NC + L**, with `NC` **[THM]**; μ-form banked | **[COND]** — `L` is [EMP] on packs only |

So F4 is a theorem **under a named hypothesis whose hypothesis is empirical**. `R_m` finiteness
is open. The note's own next step stands: prove `L` (or `μ`) on the Aut-rep locus, then F5.

### 1.1 One target is empirically dead — record it

`W(n) ≪ n` was the load-bearing reduction (§2.4 "load-bearing for Conj:SA"). Measured:

| `n` | `W(n)` | `W(n)/n` |
|---|---|---|
| 16 | 24 | 1.5 |
| 32 | 608 | **19** |
| 64 | ≥1024 | **≥16** |

`W(n) ≪ n` fails at every `n ≥ 32`. §9 already re-routes to **per-prime orbit mass `≪ n²`**.
Anyone reading §2.4 or §5 without §9 will chase a falsified target — worth a forward pointer at
the §2.4/§5 statements themselves.

**`[CORRECTION 2026-07-26]` — I overstated this.** The ratios `19` and `≥16` at `n = 32, 64` are
roughly *constant*, which is what `W = Θ(n)` looks like: the scaling is fine and only the constant
is ≈16–19. (`W(16)/16 = 1.5` is low because `W_both(16) = 0`, a ceiling artifact —
`c1_pi_newton_identity.md` §2f — not a bend in the trend.) A uniform-over-orbits census
(`c1_pi_newton_identity.md` §2l) supplies the mechanism: the **fold-OK Norm-type count is
essentially constant, 4 → 5 across `n = 32 → 64`**, so
`W_both ≤ (#types) × (max orbit) = O(1) × O(n) = O(n)` — Lemma F's shape, on the `both` branch.
`W_both` grows `384 → ≥832` because orbits double with `φ(n)`, not because more types qualify.
So the global route is **not refuted**; the open question is the constant, and §9's per-prime
route remains the safer one.

Second unfavourable measurement: the `q | Nβ` density target is `≪ 1/q`, but measured is
**7× mean `1/q` globally and 10–20× on the four active primes**. Still `≪ 1`, so the sieve
survives; but the margin is an order of magnitude thinner than the naive heuristic, and the
target as written is not obviously true.

**Net:** the obstruction is better *localized* than a month ago. It is not closer to being
*proved*, and one route to it has been eliminated by measurement.

---

## 2. Ranked leverage for FRI/STARK impact

### #1 — The circle soundness conversion `[highest leverage, and it is not C1]`

M31-circle has a **nonempty list-size strip** `(0.169, 0.207)` at deployed `n=2^20, ρ=1/2` via the
`f=2` budget `γ*_circle = (1+log₂n)/(2 log₂ p²)`, judge-reviewed through to the deployed Stwo code.
This is the only deployed 31-bit host where the arithmetic reaches.

It converts to **zero soundness bits** because the list→proximity-gap step is missing — and for
the **FRI-native fold shortcut** the corpus records this as **resolved negative, not open**
(`circle_covered_strip_transfer.md` §6.1 F6).

The question worth attacking: **is there a non-shortcut conversion on the circle?** A negative
result on one route is not a negative result on the problem. This is higher deployment leverage
than C1 because the arithmetic side is already banked — only the conversion is missing.

### #2 — Treat BabyBear / KoalaBear as closed

`deployed_field_design_and_ledger.md` §3.2–3.3 measured `15·2^44+1`, `15·2^48+1`, `3·2^41+1`: all
**empty** at deployed `n`. Only a ~`2^128` native field gets a wide proved strip, at 4–16× prover
cost. Benchmark's conclusion: *"cannot get it by extension tricks — it requires leaving the 31-bit
base."* These hosts are `f=1` by construction (`n | p−1`), so the `f` lever is unavailable and no
note proposes forcing them onto a twisted domain. **Stop spending effort here**; say so in the
paper rather than leaving readers to hope.

### #3 — C1's named next step, on the re-routed chain

Prove `L` or the μ-form on the Aut-rep locus (→ F4 unconditional → F5), and the `q|Nβ` sparsity
on the `both` tail. Route the chain through **per-prime orbit mass `≪ n²`**, not `W(n) ≪ n`.
Payoff if it lands: the fold line, hence ~30% fewer queries — but **only on hosts that already
pass field gating**, i.e. Goldilocks / ethSTARK-p, and the circle *if* #1 also lands.

### #4 — Ship the DAS design rule; it needs no conjecture

Short-codeword geometry (`n = 2^9–2^11`, the unshipped 2D danksharding *column*) is nonempty
**unconditionally on the arithmetic side**. Deployed PeerDAS (1D, `n = 2^13`, `ρ=1/2`) is empty.
This is a concrete design recommendation available today, and the only item here that is not
waiting on a conjecture. Caveat: still a list-size statement, so state it as a design rule, not
as bits.

### #5 — The exceptional-prime linter, at honest scale

Unconditional, and the discriminator is a **resultant, not a congruence** — so "I picked a
high-2-adicity prime" is not evidence of list safety. But note `deployed_field_design_and_ledger.md`
§3.4 already prices the accident density at deployed scale as `~n³/p² < 2^{−10}`:
**negligible; not worth a screening step at deployed `n ≥ 2^16, p ≥ 2^31`.** So the linter is a
*small-parameter / design-time* tool, not a deployment requirement. The surviving hygiene rule
that *is* deployment-relevant: **pure 2-power domains only** (mixed radix admits coset condensates
the fold cannot kill).

---

## 3. What to fix in the corpus (done / open)

- ✅ `fri_deployment_benchmark.md` §2 exec-summary prose said "empty for BabyBear/KoalaBear/**M31**",
  contradicting its own §7 table row and footnote. Corrected 2026-07-25 with the `f=2` carve-out
  and its three scope limits. §6 fence item 2 likewise carved out.
- ✅ Part I §8.1 and `NARRATIVE_general_vs_specimen_balance.md` §4.1 now carry the deployment map
  with the carve-out instead of "empty at 31-bit long domains."
- ⬜ `c1_fold_sieve.md` §2.4 / §5 state `W(n) ≪ n` as the load-bearing target without a forward
  pointer to §9's re-route. Worth one line at each site.
- ⬜ The `q|Nβ` target (`≪ 1/q`) should carry its measured ratio (7× / 10–20×) at the point of
  statement, not only in §2.1 Emp A‴.

---

## 4. One-line summary

*The recent commits sharpen C1's structure and eliminate one route to it; the biggest
FRI/STARK-facing opportunity is not C1 at all but the circle conversion, where the arithmetic is
already banked at 62 effective bits on a deployed 31-bit host and only the list→gap step is
missing.*
