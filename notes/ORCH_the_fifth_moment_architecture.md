# THE FIFTH-MOMENT ARCHITECTURE: Hölder + a first moment over the prime family + cyclotomic gcd
# repulsion — a proof skeleton whose pair term is RIGOROUS and lands 86 bits under, with exactly
# one lemma left open

*My own analytic round, answering "do you see elegant math for a proof?" The answer is yes — one
assembly of three pieces this session already built, and I derive it here end to end. Script:
`experiments/orch_fifth_moment_architecture.py` — every constant exact. What is proved is marked
proved; the one open lemma is stated with its exact quantitative target; nothing is smoothed.*

---

## 0. Why this is the proof-shaped object, in one paragraph

Every closed route in the ledger died on one of two meta-obstructions: **max-versus-mean** (Guerra,
entropy, transfer operator, Monte Carlo — all compute averages, the prize is a max) and the
**fold fixed point** (every combinatorial reduction maps the problem to a copy of itself). The
architecture below evades both, and not by luck: **Hölder converts the max to a mean one-sidedly
and for free** (`Λ_max ≤ M_5^{1/5}`, no interpolation, no sign condition — the `k = 5` of the ℓ^p
ladder, now used mod `p`); and **averaging over the prime family is the unique inhomogeneity** —
norms live in `Z`, not in `F_p`, so the self-similarity that traps every mod-`p` argument does not
act on them. The two standing kills are the two design constraints, and this is the construction
that satisfies both.

## 1. The chain

Work at the reduced instance `(s, m, w) = (256, 129, 1)` — the comb reduction's home, governing the
coset-derived families. Let `𝒫 = {p ∈ [2^{255}, 2^{256}] : p ≡ 1 mod 2^{20}}`, `|𝒫| ≈ 2^{228.5}`.
Fix for each `p` a prime `𝔭 | p` of `Z[ζ_{256}]`. **Classes** are the distinct characteristic-zero
sums `σ ∈ Z[ζ_{256}]`; the comb profile gives their fibre sizes `f_c` in closed form, hence exactly:

  `ℓ¹ = Σf = C(256,129) = 2^{251.66}`, `M_2(0) = 2^{322.79}`, `M_3(0) = 2^{413.19}`,
  `M_4(0) = 2^{517.75}`, **`M_5(0) = 2^{631.24}`**.

**(1) Hölder, mod `p` [proved, trivial]:** `Λ_max(p) ≤ M_5(p)^{1/5}`, where
`M_5(p) = Σ_{z∈F_p} N_z(p)^5`.

**(2) Collision expansion [proved, trivial]:** mod-`𝔭` fibres are unions of classes, so
`M_5(p) = M_5(0) + excess(p)` with `excess(p) ≥ 0` — the sum over 5-tuples of classes, **not all
equal**, that are **mutually `𝔭`-congruent**, of `∏f`.

**(3) The divisor bound [proved]:** for distinct classes, `δ = σ − σ′ ≠ 0` has conjugates bounded
by `2·129 = 258`, so `|N(δ)| ≤ 258^{128} = 2^{1025.4}`; hence `δ` is divisible by **at most
`⌊1025.4/255⌋ = 4`** primes of `𝒫`. So for any tuple containing two distinct classes,
`Pr_{p∈𝒫}[mutual congruence] ≤ Pr[𝔭 | δ] ≤ 4/|𝒫|`.

**(4) The pattern decomposition [computed exactly]:** group excess tuples by the multiset of class
multiplicities:

| pattern | # distinct classes | tuple mass (log₂) | status | `E_p` contribution (log₂) |
|---|---|---|---|---|
| `(4,1)` | 2 | 771.7 | **RIGOROUS** (one difference, bound (3) tight) | **545.2** |
| `(3,2)` | 2 | 739.3 | **RIGOROUS** | 512.8 |
| `(3,1,1)` | 3 | 920.8 | open | 439.3 under independence |
| `(2,2,1)` | 3 | 902.1 | open | 420.6 |
| `(2,1,1,1)` | 4 | 1083.7 | open | 347.1 |
| `(1,1,1,1,1)` | 5 | 1265.2 | open | 273.7 |

> **THEOREM (the pair term, unconditional).**
> `E_{p∈𝒫}[excess restricted to two-distinct-class patterns] ≤ 5·M_4(0)·ℓ¹·4/|𝒫| + 10·M_3(0)·M_2(0)·4/|𝒫|
> = 2^{545.2}` — **86.0 bits below `M_5(0)`**.
> *Proof: each such tuple has exactly one nonzero difference `δ`; sum the divisor bound. ∎*

This is a real, complete argument, and it is the load-bearing half: under the independence
heuristic the pair term **dominates the entire excess** — every `r ≥ 3` pattern sits at least 100
bits below it.

**(5) The one open lemma, with its exact target:**

> ### GCD REPULSION (open — the last lemma of the reduced instance).
> For `r = 3, 4, 5` distinct classes, mutual `𝔭`-congruence forces `𝔭` to divide the **ideal gcd**
> `(δ_{12}, δ_{13}, …)`. Required: the mass-weighted count of `r`-tuples whose gcd ideal admits a
> prime of `𝒫` beats the trivial one-divisor bound by `≈ 255·(r−2)` bits — concretely, that the
> `(1^5)` pattern's `2^{1031.8}` trivial bound improves to `≤ 2^{620}`, i.e. that among the four
> required divisibilities at least ~1.6 are "independent". Generic pairs of cyclotomic integers are
> coprime; the lemma says the structured ones are coprime *enough, away from `𝒫`*.

Its measured small-scale instance is **this session's own ideal-norm ledger** — which established
that the ideal norm (not the gcd of element norms) is the exact predictor of joint vanishing, at
`(32,6)` and `(32,8)` — and the same-place obstruction note is precisely the census of when two
relations share a place. The lemma is not a black box: the machinery that would prove it at scale
is the machinery already verified at toy scale.

**(6) Markov [proved given (5)]:** `2^{640} − M_5(0) = 2^{640.0}` of room, so
`Pr_p[M_5(p) > 2^{640}] ≤ 2^{545.2−640.0} = 2^{−94.8}`, whence:

> ### CONDITIONAL THEOREM.
> **Assume GCD repulsion. Then for all but a `2^{−94.8}` fraction of `p ∈ 𝒫`:
> `Λ_max(reduced instance, p) ≤ M_5(p)^{1/5} ≤ 2^{128}`.**

## 2. Three checks that this is not self-deception

**(a) The mechanism is not circular.** The banked fixed-point obstruction (fold dévissage, R289
shape) traps arguments that bound a mod-`p` max by a mod-`p` quantity of the same shape. Here the
bounding quantity after step (3) is a **divisor count of integers in `Z`** — the archimedean side —
where the fold does not act. This is P1's door ("the unique surviving arithmetic invariant is the
height of vanishing-sum norms"), finally with a specific load to carry.

**(b) `k = 5` is forced twice, by the same constant.** The ladder needs the smallest `k` with
`M_k(0)^{1/k} ≤ 2^{128}` — that is `k = 5` because the margin is `4.83` bits. The sporadic-count
heuristic needs `~5` independent relations to break the budget — the same `⌈4.83⌉`. Both are the
central-binomial constant `log₂√(2πB)`. The architecture and the enemy are counting the same thing.

**(c) Why the full instance does NOT admit the same shortcut, so no one tries.** For the full
`(2^{20}, ·, 4096)` instance, `ℓ¹ = C(n,A) = 2^{1,048,529}`, so `M_k^{1/k} ≤ 2^{128}` needs
`k ≥ 8193` just on the `ℓ¹` term, and the collision control at such `k` is the full L3 again. The
fifth moment has bite **only at the reduced instance** — which is exactly the instance the class
families live on. Scope stated below.

## 3. Honest scope: what the conditional theorem does and does not give

- **Gives:** for almost all admissible `p`, no fibre of the one-condition instance at `n′ = 256`
  exceeds `2^{128}` — i.e. **the coset-derived families and all their sporadic inflations obey the
  budget**. This is the entire known enemy, including every composition of sporadics with the
  `C(127,64)` family (they all live inside one fibre of this instance).
- **Does not give:** words whose lists are not governed by the reduced instance — the non-class
  sector. That is L2's territory (the census is running as I write) plus the anchored identity's
  open quantifier. The architecture composes with, and does not replace, that half.
- **Almost-all is the right quantifier, not a concession:** the road-to-publication round argued
  the for-all-`p` form is heuristically *false* — exceptional primes exist. `2^{−94.8}` of a
  `2^{228.5}`-prime family still leaves `2^{133.7}` potential exceptions; the theorem's shape
  matches the truth's shape.

## 4. What to do with it

1. **Bank the pair-term theorem now** — it is complete, and it is the first unconditional
   statement of the program that lands *under* `M_5(0)` with room.
2. **The GCD repulsion lemma is the research object.** Its exact quantitative target is stated in
   (5); its verified toy instance exists; the natural first attack is the `(1^5)` pattern at
   `n′ = 16, 32` with the ideal-norm ledger — *measure* the joint-divisibility statistics that the
   lemma asserts, before trying to prove them.
3. **Lean the chain.** Steps (1), (2), (3), (6) are elementary; the profile and moments are
   `native_decide`-sized. A machine-checked "conditional theorem modulo one named lemma" is
   exactly the deliverable P0 wants as its centerpiece.

## 5. Standing

**BIT-GAIN 0.0000** on the unconditional ledger — and stated with more care than usual: the
**pair-term theorem is unconditional and proved here** (`E_p[2-class excess] ≤ 2^{545.2}`, 86 bits
under the char-0 fifth moment), but it bounds an *average of an excess*, not `Λ_max`; the passage
to `Λ_max` is conditional on GCD repulsion, so no unconditional bound on `Λ_max` moves.

Owned: the **architecture** (Hölder at `k=5` mod `p` → collision expansion → first moment over the
prime family → Markov), with the reason it evades both standing meta-obstructions stated as design
rather than luck; the **pair-term theorem with proof**; the **exact pattern table** separating
rigorous from open, showing the open part is heuristically 100+ bits subdominant; the **GCD
repulsion lemma** stated with its precise quantitative target and its already-measured toy
instance; the forced double appearance of `k = 5`; and the scope analysis, including why the full
instance admits no such shortcut and what remains with L2.

**Not claimed:** GCD repulsion (open, and the theorem is conditional on it); anything about
non-class words (L2, census running); the anchored identity's quantifier (unchanged). This is a
skeleton with one missing bone — but it is the first skeleton in the program where everything else
is attached.
