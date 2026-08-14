# THE PRIZE, RIGOROUSLY — ROUND 7: the coset charge, the descended calculus, and the false door
**2026-08-14.** Round 7, same discipline. The derivation this round walked through a **false door**
— a would-be universal bound that contradicted Part A — and the resolution became the round's
organizing theorem. Delivered:

> **Theorem P-G1 (descent calculus).** A line descends at level `h` ⟺ both spectra lie in
> `{0,…,k−1} mod h` ⟺ `f_i = Σ_{r<k} x^r P_{i,r}(x^h)` — per-coset codewords over the quotient
> circle `μ_{n/h}`. If `h ≥ k+s`, **every slope of every descended line is close at radius
> `t = n−k−s`** (one full coset already meets the agreement demand).
> **Theorem P-G2 (the coset charge).** For **any** line (descended or not) and any level with
> coset size `h ≥ k`: every bad slope one of whose agreement sets contains a full coset is the
> unique solution of a `(coset, y)` equation — at most `M(n+M)` per level, `M = n/h`. At the
> prize, summing all levels `h ≥ k`: **`2^{21.0} / 2^{22.6} / 2^{23.8} / 2^{24.9}` per rate —
> the entire subgroup-structured adversary is ≤ 2^25 ≪ 2^127.**

Verified exactly (`experiments/prize_round7_20260814.py` → `data_prize_round7.txt`): the calculus
predicts the full bad-slope set of descended lines **to the element** (33/33 on the monomial,
64/64, 63/63, 64/64 on random descended lines), the near-miss lemma and the triple charge each
confirmed on every bad slope tested. **The prize is not proved.** HANDOFF untouched.

---

## 1. The false door, and what it taught

Deriving charges end-to-end produced this: for `k = 2`, ANY two points of an agreement set pin the
witness codeword, and a third point `y` gives `f₁(y)−I₁(y) + γ(f₂(y)−I₂(y)) = 0` — affine in `γ`.
If the pair `(a,b) ≠ (0,0)` the slope is unique; if every `y` is identical the set is explained
(mutual). Hence **`B ≤ n³` for every `k=2` line** — and that CONTRADICTS Part A, which forces
`B > 2^{127}` on some line above the GV radius. Resolution: at the prize **`k = ρn ≈ 2^{16}–2^{19}`**
— pinning a codeword needs `k` points, the tuple count is `n^{k+1}`, vacuous. Two consequences,
both kept:

- **The small-instance warning.** Every `k=2` experiment of the season lives in a world where
  `B ≤ n³` unconditionally. Small `k=2` instances are *structurally rigid* and can never exhibit
  the prize's entropy adversary; they test identities and mechanisms, not adversarial scale.
- **The correct general charge** exists exactly where a codeword IS pinned cheaply: a full
  `μ_h`-coset with `h ≥ k` pins it. That is Theorem P-G2 — the k=2 triple argument, promoted to
  coset resolution. (E5 verifies the mechanism: the `(pair, y)` equation recovers `γ` for 97/97
  bad slopes tested.)

## 2. Theorem P-G2 and its proof

Fix a coset `C` (size `h ≥ k`) inside an agreement set of bad `γ`. The witness codeword
`c = interp(g_γ|C)`, and `interp` is linear: `c = I₁ + γI₂` with `I_i = interp(f_i|C)` — defined
when `g_γ|C` is a codeword restriction, which for a non-locally-descended coset already costs
`≤ 1` slope (h−k independent conditions; E1: measured 0 for a random line, exactly 1 after
planting one affine coset). For locally-descended cosets, some `y` outside `C` in the agreement
set has `(a,b) = (f₁(y)−I₁(y), f₂(y)−I₂(y)) ≠ (0,0)` — else the set is explained and the witness
mutual — and `y` in the agreement forces `b ≠ 0`, so `γ = −a/b` is pinned by the pair `(C, y)`:
`≤ Mn` slopes, plus `≤ M²` fusion pages (two cosets sharing one codeword: two affine conditions,
≤ 1 slope per pair, bad iff either endpoint's coset data differs). **The near-miss lemma** (E4,
the proof's hinge): designing the crossing to be γ-independent (`ΔP_i = −x·ΔQ_i`) forces both
endpoints to cross individually — the agreement extends but stays **mutual**. Non-mutality and
γ-independence are incompatible; that is why the count is finite. ∎

## 3. The descended calculus, and the adversarial answer

For descended lines at level `h` with `M < k+s`, every agreement set must contain a full coset
(per-coset agreement is full or ≤ 1, and `M` singletons can't reach `k+s`) — so the
crossing+fusion calculus **decides badness exactly**. Verified: the predicted bad set equals
ground truth on the monomial `(x¹⁷, x⁸)` (33 = 33: 32 crossing pages + the fusion page 0 —
**correcting Round 6's reading**, which saw only page 0's one-sided witnesses in the sampled
cloud) and on three random descended lines (64, 63, 64 — all exact).

**Round-6 target (i) answered: `t+1` is NOT the adversarial maximum at radius `t`.** The planted
family's `t+1 = 25` is beaten by the monomial (33) and crushed by random descended lines (64 ≈
`2q/3`). At small instances `n² ≳ q`, so the coset charge saturates at `q`-scale; at the prize
`n² ≪ 2^{127} ≪ q` and the same mechanism is capped at `2^{25}`. This also prices the known
near-capacity constructions ([Kam26]-type subgroup adversaries): their `2^{Ω(1/η)}` close points
at `η ~ 1/log n` are `poly(n)` — exactly the ceiling P-G2 proves, and far under the allowance.

## 4. The all-close threshold, and the rate-1/2 exclusion

A single full coset meets the agreement demand iff `h ≥ k+s`. At the prize (`k = ρn`, `s*`
banked): the minimal all-close level is `h = 2k` for rates 1/4, 1/8, 1/16 — descended lines
there have **all `q` slopes close at the GV radius**, yet by P-G2 only `≤ 2^{25}` of them bad.
At the boundary level `h = k` the shortfall is exactly `s*` — *the coset ladder misses the
witness demand by precisely the surplus.* And **rate 1/2 has no all-close level at all**: the
largest proper coset is `n/2 = k`, short by `s* = 4113`. The tower's resonances are one doubling
too coarse exactly at rate 1/2 — a structural rate separation the season had not seen.

## 5. Sector map after Round 7

| sector | bound | status |
|---|---|---|
| witness-union ≤ n−k | `B ≤ t+1` | Theorem X |
| generic complexity `r* ≤ s` | `B ≤ (n+1)s` | Theorem P-D |
| **any agreement set ⊇ full coset (h ≥ k)** | **`B ≤ 2^{25}`** | **Theorem P-G2 (new)** |
| all but measure `2^{−138}` | `B ≤ 2^{127}` | Theorem P-B2 |
| unsafe side, every `δ > δ*` | `ε > 2^{−128}` | Theorem P-A |
| **coset-free scattered witnesses** | — | **open** |

The open sector is now sharply named: bad slopes ALL of whose agreement sets contain no full
`μ_h`-coset for any `h ≥ k` — **coset-free, scattered, entropy-priced witnesses**. The structured
adversary is closed; what remains is exactly the sector Part A's GV accounting prices on average,
now needing its adversarial version at the single radius `t*`.

## 6. Round 8 registration

(i) **The pinning number**: an agreement set's cost to pin its codeword (how few points determine
`c` given the adversary's structure) interpolates between the coset charge (cheap pinning ⟹
finite count) and pure entropy — make it the sector coordinate and charge along it. (ii) **The
rate-1/2 exclusion**: quantify what the missing all-close level does to the adversary's best
construction at rate 1/2 — is the hardest rate structurally the safest? (iii) **Tower recursion
for scattered witnesses of descended lines** (the `j=0` branch at low levels `M ≥ k+s`): does the
scattered sector of a level-`h` line re-descend, floor by floor?

## 7. Fences

P-G1/P-G2 are complete proofs at the stated generality (any line, any level with `h ≥ k`; the
locally-descended dichotomy and the near-miss lemma carry the count). The calculus's exactness is
proved only for descended lines at levels with `M < k+s` and verified at one instance; the k=2
triple bound `B ≤ n³` is exact-at-k=2 and vacuous at the prize — it is a warning, not a prize
statement. Prize-ladder numbers use banked `s*`. The [Kam26] consistency statement compares
growth rates against digest-level claims (source PDFs still unparsed — flag carried). **The safe
half of the prize remains open in the coset-free scattered sector.** **The prize is not proved.**
HANDOFF untouched per instruction.
