# THE COUNT WINDOW: attacking the accident count directly — the crux does not fall, but it is reduced
# to a bounded window and split into an easy half and the real half. **Theorem 40 (window reduction,
# proved from banked results): accidents of weight `m` exist at prime `p` ONLY IF
# `p^{4/u} ≤ m ≤ a`. At the prize (`u = 256`, field `p ~ 2^256`, `a = 126`) this is the window
# `m ∈ [16, 126]` — weights `1…15` carry ZERO accidents, unconditionally.** So the thin-subgroup
# equidistribution question is confined to a 110-wide weight band, not the whole range.
# **The strategic finding — a fork I had been missing: the field `p` is a FREE construction parameter
# (any `p < 2^256` with `2^20 ∣ p−1`, ~`2^229` of them). This splits the count problem into (A)
# worst-case — the bound holds for EVERY admissible `p`, which needs Katz-level thin-subgroup
# equidistribution (OPEN); and (B) constructive — the bound holds for SOME admissible `p`, which needs
# only that MOST `p` are good, a LARGE-SIEVE / density question that is strictly easier.** The
# sparse-recovery round set the large sieve aside as bounding "which primes, not how many"; under
# reading (B) that is exactly the right question, because the construction picks the prime. **Measured
# at `u = 16` (exhaustive, a genuine 2-power): accidents vanish completely above `p = a^{u/4}` (0 among
# 15 primes past the threshold), 86% of primes carry zero accidents even below it, the count's second
# moment is finite and dominated by a handful of small primes, and no prime's count exceeds annealed by
# more than a small factor.** The picture is overwhelming suppression; the open content is proving the
# worst case (A) or the density (B), not the typical behavior.
#
# **BIT-GAIN 0.0000.** No bound moves. The crux is reduced to a bounded window and reframed as an
# existence (not worst-case) question that reopens the large sieve.

*Round output. **[P]** proved, **[M]** measured this round (`experiments/count_window.py`). §5 lists
what is not claimed. This does NOT close `ω_m`; it localizes and re-forks it.*

---

## 0. A correction that unblocked the round

`ORCH_the_sparse_recovery_axis.md` framed `ω_m` as "count, not threshold — a different axis, off
limits to geometric tools." True, but I ran the count at `u = 12` and got a degenerate answer
(accidents identically zero) because **`u = 12` is not a 2-power**: `Φ_12` has degree `4 < u/2 = 6`,
so half-length vectors have *structural* char-0 solutions that mask the accident channel. The prize
needs `u = 2^κ`, where `deg Φ_u = u/2` exactly and **there are no structural half-vectors at all**:
every `V(ζ) = 0` solution with `V ≠ 0` is a genuine accident. Redone at `u = 16`, the picture is
clean. The lesson is banked: **accident experiments must run at a 2-power rung, never at `u = 12`.**

## 1. Theorem 40 — the window reduction **[P] [M]**

Write an accident as a ternary `v ∈ {0,±1}^{u/2}` of weight `m` with `p ∣ Norm(V(ζ))`, `V ≠ 0`.

**Theorem 40.** An accident of weight `m` at prime `p` requires
> `p^{4/u} ≤ m ≤ a`.

*Proof.* Lower: the sparsity floor (`ORCH_the_sparsity_floor.md`, Parseval + AM-GM) gives
`|Norm(V(ζ))| ≤ m^{u/4}`, and `p ∣ Norm` with `Norm ≠ 0` forces `p ≤ m^{u/4}`, i.e. `m ≥ p^{4/u}`.
Upper: the support has size `≤ a`. □

**At the prize** (`u = 256`, `p ~ 2^256`): `p^{4/u} = (2^{256})^{4/256} = 2^4 = 16`, so the accident
window is **`m ∈ [16, 126]`**. Weights `1…15` carry **zero** accidents at the prize field,
unconditionally. The equidistribution question — how many orbits — is confined to a band of 110
weights, and its lower edge is pinned by the field size: a larger field pushes the window up and
narrows it (at `p = a^{u/4} = 2^{446.5}` the window would be empty, but the prize field is below that).

**Verified [M]** at `u = 16`: `a^{u/4} = 8^4 = 4096`, and among the 15 primes `p ∈ (4096, 5000)` the
total accident count is **0** — the window closes exactly where Theorem 40 says.

## 2. The strategic fork — worst-case vs existence **[P]**

The field `p` is a **free construction parameter**: any prime `p < 2^{256}` with `2^{20} ∣ p − 1`
gives an admissible flagship code, and there are `~2^{256}/(2^{20}·\ln 2^{256}) ≈ 2^{229}` of them.
This splits the count problem in two, and the two halves need different tools:

| reading | what must hold | tool | status |
|---|---|---|---|
| **(A) worst-case** | `ω_m ≤` budget for **every** admissible `p` | thin-subgroup equidistribution (Katz) | **OPEN — the crux** |
| **(B) constructive** | `ω_m ≤` budget for **some** admissible `p` | large sieve / bad-prime density | **strictly easier** |

**This is the correction to the sparse-recovery round.** There I set the large sieve aside because it
"bounds which primes host accidents, not how many." But if the challenge admits the constructive
reading — you exhibit a code, hence choose the field — then "which primes are good" is *exactly* the
question, and a density result (all but `o(1)` of the `2^{229}` primes are good) yields a good field by
pigeonhole. The large sieve is the natural instrument for "how many primes make a character sum
spike," and it is designed for precisely the fluctuation these accidents represent.

**Honest ambiguity, flagged.** Whether the prize admits reading (B) depends on its exact
quantification — a proximity-gap theorem is usually worst-case (A), but a *constructive* prize
("exhibit `δ*` achievable by a code") admits (B). I do not resolve which the challenge intends; I flag
that it changes the target from a Katz-level open problem to a large-sieve density estimate, and that
the difference is the whole difficulty. This is worth knowing before committing months to (A).

## 3. What the count actually looks like **[M]**

Exhaustive at `u = 16` over 81 primes in `[17, 5000)`, total accidents (all weights):

| observable | value |
|---|---|
| primes with **zero** accidents | 70 / 81 = **86.4%** |
| accidents above the threshold `p > a^{u/4} = 4096` | **0** (all 15 primes) |
| max count | 384, at `p = 17` (the smallest prime) |
| mean count | 8.30 |
| worst-case `ω_w / annealed` (any weight) | ≤ 13.8 |

The count is **overwhelmingly suppressed**: most primes carry nothing, the rest carry a few, and the
handful of exceptions are all the smallest primes (where the window `[p^{4/u}, 8]` is widest). The
second moment is finite and dominated by `p = 17`; a Chebyshev/second-moment bound already gives
`#{p : ω ≥ K} ≤ (Σω²)/K²`, which at `K = 200` predicts `≤ 4` and the truth is 1. **Nothing here spikes
catastrophically** — the typical and even the worst observed behavior sit far under any budget.

The gap between this measurement and a proof is exactly the gap between "no spike was observed at
`u = 16`" and "no spike occurs at the prize rung for the adversarial field" — which is (A), or its
density-weakening (B). The measurement makes both look true; it proves neither.

## 4. Why this is progress without a bound

Two rounds ago the accident count was "the crux, thin-subgroup equidistribution, Katz-level." It still
is, under reading (A). But this round:

- **confined it to a proved window** `[16, 126]` (Theorem 40), removing 15 weights unconditionally
  and pinning the lower edge to the field size;
- **split it into (A) and (B)**, identifying that the constructive reading needs only density — a
  strictly easier target — and that the large sieve, dismissed last round, is the right tool for it;
- **measured the typical behavior** as overwhelming suppression, so the residual is genuinely about
  the tail/worst-case, not the bulk.

None of that is a bit of margin. All of it sharpens what the remaining proof must accomplish and which
instrument to reach for — which is the honest form of progress on a Katz-level wall.

## 5. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged. `ω_m` is not bounded; the crux stands.

**Proved [P]:** Theorem 40 (the weight window `[p^{4/u}, a]`, hence `[16, 126]` at the prize); the
free-parameter count `~2^{229}` of admissible primes; the (A)/(B) fork as a logical dichotomy.

**Measured [M]:** the exhaustive `u = 16` accident census (86% zero, none above threshold, finite
second moment, no catastrophic spike); the window closing at `a^{u/4}`.

**Owned:** the `u = 12` degeneracy (not a 2-power) that gave a false-empty reading first; the
sparse-recovery round's premature dismissal of the large sieve — under the constructive reading it is
exactly on-target.

**Not claimed:**
- that `ω_m` is bounded at the prize under **either** reading — (A) is Katz-level open, (B) is a
  large-sieve estimate I have **not** carried out at prize scale;
- that the prize admits reading (B) — that is a question about the challenge's quantification, flagged
  not resolved;
- that the `u = 16` suppression persists at the prize rung — it is measured at one small 2-power and
  extrapolated only in spirit;
- any change to maximality, the MCA count, or the non-aligned sector.

**Next, concretely:** carry the large-sieve second-moment bound for `Σ_{p} |ω_m(p) − annealed|²` over
primes in a dyadic window, at `u = 32` and `u = 64`, to test whether the bad-prime density is provably
`o(1)` — the first real attempt at reading (B). That is the one lever this round newly identifies as
possibly within reach.

**Method note.** The request was "attack the count directly." The honest outcome is that the count did
not fall, but the attack changed its shape twice: a 2-power correction turned a degenerate experiment
into a clean one, and the free-field observation split an intractable worst-case into a possibly-
tractable existence problem. Reducing a Katz-level question to a large-sieve question is not a proof,
but it is the difference between "open, no idea" and "open, here is the instrument to try" — and
saying which is which is the deliverable.
