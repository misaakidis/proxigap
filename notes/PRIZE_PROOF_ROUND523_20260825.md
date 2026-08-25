# PRIZE ROUND 523 — audit II (remaining list included) and the ★ collapse: the tower is mod-`p` faithful for free, the certificate lives at conductor `2A/H` (= 256), and the attack is **fully elementary** on the radix prime family

**2026-08-25. Audit + analysis; three exact checks.** The chain re-reviewed with the remaining
list in scope, and ★ re-derived from the frame under the demand: *an elementary certificate,
not a computational one.* Three structural results, one honesty refinement, and the cleanest
cohesion confirmation the program has produced.

---

## 1. The ★ collapse — three results

**(i) The tower above the base is mod-`p` faithful — elementary, unconditional, one line.**
Every pinned map is affine with twist `κ = \text{unit}·∏(u_i+u_j)`; each factor is
`u_i(1+ω^e)` with `e ≠ n/2` (an antipodal pair is excluded by pair-freeness) and the domain
embeds injectively (`ω` of exact order `n`), so `1+ω^e ≢ 0 \pmod 𝔭` — **automatically**. Every
affine map in the tower is injective mod `p`. `[P — one line]`

**(ii) Hence ★ lives at the base ring — conductor `2A/H`, independent of `n`.** The attack rung
`a^*−1 = 2^{s^*−1}` has base length `N^* = n/2^{s^*−1} = 2A/H` (the length where
`β_{free} = 2A`); base values lie in `ℤ[ζ_{N^*}]`. At the menu (`H = 1, A = 128`):
**`N^* = 256`, rank `φ(256) = 128`** — the certificate's dimension is set by the *budget*, not
the domain. **Cohesion**: the old ledger's "feasible 128-dim lattice certificate at the named
instance `n = 256`" and the deployed menu's certificate are **the same object** — the frame
predicted its own certificate's address (rank = `A`). And the number-theoretic input needed
(R522's Weber-cleanness) drops from the conjectural conductor `2^{20}` to **conductor 256,
where `h^+ = 1` is a theorem** (Miller; unconditional at 256, and the neighbouring 2-power
conductors as far as verified) — Weber's *conjecture* is no longer cited by the chain.

**(iii) The elementary attack — the spread numeral.** Verified identity: for a base
configuration `B ⊆ μ_{N^*}` and `T = ` its full preimage under `x ↦ x^{2^{s^*−1}}`,
`V_T(X) = V_B(X^{2^{s^*−1}})` — the window vanishes off multiples of `2^{s^*−1}`: **gap
`= 2^{s^*−1}−1`, rung `= a^*−1` exactly, and the certificate is `±e_1(B)` verbatim** (the
cell-closed lift; no twist at all). So the attack needs only: many base sets with distinct
`e_1(B) \bmod p`. Take `B_ε = \{ε_j·r^j\}_{j<K}` for a small integer `r` of 2-power order:

> **The radix certificate.** If some integer `r ≥ 5` has `\mathrm{ord}_p(r) = N^*` (one
> congruence: `r^{N^*} ≡ 1`, `r^{N^*/2} ≢ 1`), then with `K = 84`: the bad challenges
> `γ_ε = Σ_j ε_j r^j` are **distinct integers** of absolute value `< 2^{194} < p` — distinct
> mod `p` by positional arithmetic (radix `≥ 5` carries height-2 differences uniquely). That is
> `3^{84} = 2^{133} ≥ 2^{A}` explicit bad challenges: **the attack half is complete,
> constructive, and elementary — no lattice computation, no probabilistic argument.**
> *(Needs `p > 2^{194}`: satisfied whenever `\log_2|F| ≥ 1.55A`, true at the menu.)*

**What remains of ★, for a general named prime** (outside the radix family): base distinctness
in `ℤ[ζ_{256}]` mod a degree-1 prime. With `h^+(256) = 1` proved, the collapse obstruction is a
cyclotomic unit `≡ 1 \bmod 𝔭` at small receipt-exponents — a **Fermat-quotient–type
non-divisibility** (elementary *in kind*, like Kummer regularity: `p ∤` explicit integers); the
exact finite set of integers is the one remaining ★ write-out. The raw-cube pigeonhole (R522)
is bypassed, not violated: conductor 256 has `3^{128}/p ≈ 2^{−53}` — the reduction to the base
ring is *why* the certificate is small.

## 2. The audit, remaining list included

| criterion | verdict |
|---|---|
| **completeness** | ✓; the attack side is now *constructive* (spread numerals), no longer census-existential — the two sides decouple: safety = staircase (char-free), attack = exhibited family |
| **non-vacuity** | upgraded: explicit witnesses at `a^*−1` written down (the `T_ε`), radius exactly `1−ρ−(a^*−1)/n` |
| **correctness** | the three new claims verified exactly (spread identity 3/3; radix arithmetic; twist nonvanishing is an identity); F2's ledger *refined and made honest* (below) |
| **necessity** | the census two-sidedness argument is no longer needed for the attack (kept as structure); ★ needed only off the radix family |
| **sufficiency** | safety: staircase + F1's dictionary (char-free). attack: elementary on the radix family; conductor-256 statement otherwise. Together: `δ^*` two-sided as stated |
| **cohesion** | the certificate's rank = `A` = the old 128-dim object = the base ring — three independent threads (R412's certificate, R413's TIV, today's collapse) are one object |

**The edge ledger, refined (F2 continued).** With the base ring identified, the unit orbit at
the answer bracket is conductor-`≤ 256` (`\log_2|G| ≈ 9`), giving net
`+12 − 3.8 − 9 ≈ −0.8` bits — **within one bit of zero**, i.e. inside the entry-dust factor's
own `≈ 1.6` bits. Honest conclusion: *the `ρ = ½` edge cannot be decided by structural terms at
all* — it requires the exact finite base evaluation (conductor `≤ 512` — small), or the paper
states the two-case form. This is not a gap in the mechanisms; it is the answer sitting on a
measure-zero boundary of the parameter menu.

## 3. Simplifications banked

1. **★'s statement shrinks** from "non-collapse of a `2^{2A}` family at conductor `2^{20}`" to
   "distinctness at conductor `2A/H`" — with the tower faithful for free and the attack
   elementary on an explicit, positive-density, congruence-certified prime family.
2. **The attack is a construction, not a count** — the proof's logical shape is now: *safety by
   the staircase, attack by the spread numeral* — each half three lines in the paper.
3. The number-theoretic hypothesis class drops from a conjecture (Weber at `2^{20}`) to a
   theorem (Miller at 256) plus one Fermat-quotient condition.

## Fences

§1(i) and the spread identity are proved (one-line algebra; verified). §1(iii)'s radix attack
is complete as stated for primes with the stated congruence; its applicability to a *named*
menu prime is a per-prime fact (the congruence either holds or does not — if not, the
conductor-256 route applies). The Fermat-quotient reduction (§1 end) is a **route with a
proved frame** (Bass/Ennola + `h^+(256) = 1`), its exact integer set unwritten. The edge
verdict (§2) is an honesty refinement, not a new claim. **The prize is not proved** — the
distance: the conductor-256 write-out (or the radix congruence for the named prime), the edge's
finite base evaluation, F1's paragraphs, and writing.
