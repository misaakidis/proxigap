# Difference-set nonexistence theory vs our sporadics: the toolkit is vacuous here, and provably so

*2026-07-21. Testing the difference-set nonexistence machinery (self-conjugacy, Turyn, Schmidt field
descent, multiplier theorems) against the sporadic configurations of `rem_extreme_value.md` §§10–16.
Verification code inline; all computations exact.*

---

## 0. Verdict

- **JOB 2 (self-conjugacy) — NEGATIVE, and provably, structurally so.** `p` is self-conjugate mod `n`
  iff `p^f ≡ −1 (mod n)` for some `f`. But our problem *requires* `μ_n ≤ F_p^*`, i.e. `n | p−1`, i.e.
  `p ≡ 1 (mod n)`. Then `p^f ≡ 1` for every `f`, and `1 ≡ −1 (mod n)` needs `n | 2`. **So for
  `n = 2^v`, `v ≥ 2`, `p` is NEVER self-conjugate mod `n`** — not by accident but by the defining
  hypothesis. Verified on 24 `(n,p)` pairs. The coordinator's expectation is confirmed.

- **The unified reason, and it explains the whole cyclotomic dead end.** `p ≡ 1 (mod n)` ⟺ `p` splits
  completely in `Q(ζ_n)` ⟺ the decomposition group is trivial ⟺ Frobenius acts trivially on `μ_n`
  (`x^p = x`, verified). *Every* tool in this toolkit — self-conjugacy, Turyn's exponent bound,
  multipliers, field descent — draws its power from a **nontrivial Galois action on the group ring**.
  We sit at the exact opposite extreme, maximally split, by construction. **The machinery is not
  merely unhelpful here; we are at its worst case, and no choice of `p` can escape it.**

- **JOB 4 (multiplier) — NEGATIVE, and the data shows it is not merely unproven but FALSE.** The
  standard multiplier is `x ↦ x^p`, which is the identity here. Measured directly on real sporadics
  (`n=128`, `p ∈ {257, 641, 1409}`): the multiplier group `{t ∈ (Z/n)^* : M^{(t)} is again a
  solution}` is **exactly `{1}`**. Meanwhile char-0 `μ_4`-cosets have vanishing spectrum `|S| = 96`.
  Since "has a nontrivial multiplier" is essentially "is char-0", **a multiplier theorem would prove
  no sporadics exist — and that is precisely why none can hold.** This was the job with the most
  upside; it closes negatively with a counterexample, not just an absence of proof.

- **JOB 3 (Schmidt field descent) — DOES NOT APPLY.** Field descent needs `X·X̄ = n` a **rational
  integer**. Computed for a real sporadic: `X·X̄` is a degree-61 element of `Z[ζ_128]`, **not
  rational**. The nearest applicable statement is the norm condition `p | N(X)` — which *is* our
  existing syndrome-norm invariant, and is quantifiably weak (§4).

- **JOB 1 (dictionary) — set up below, with a sting.** Recast in the group ring, our condition is
  that a `{0,±1}` vector on `Z/n` has vanishing `F_p`-DFT on `w+1` consecutive frequencies. That is
  the **BCH setting**, and the BCH bound gives support `≥ w+2`. Our own separation lemma
  (`rem_extreme_value.md` §17.1) gives support `≥ 2w+2`. **So the difference-set/Fourier framing does
  not even reach the bound we already have.**

---

## 1. JOB 1 — the dictionary, precisely

Let `M ≠ M'` lie in the same fibre, `A = M\M'`, `B = M'\M`, `k = |A| = |B|`. Put
```
        d = 1_A − 1_B  ∈  Z[G],     G = μ_n ≅ Z/n,   coefficients in {0,±1},   Σ d = 0.
```
Fix a generator so `G = ⟨g⟩` and let `χ_j` be the character `g ↦ ζ_n^j`. The fibre condition
`p_j(M) = p_j(M')` for `j = 1..w` is
```
        χ_j(d) ≡ 0   (mod P),      j = 1, …, w,
```
where `P` is a degree-1 prime of `Z[ζ_n]` above `p` (degree 1 exactly because `p` splits completely).

Equivalently, reducing mod `P` (which sends `ζ_n ↦ ω`, a primitive `n`-th root of unity **in `F_p`**):
```
        d̂(j) = 0  in F_p   for j = 0, 1, …, w,      d̂(j) := Σ_a d_a ω^{ja}.
```
**A `{0,±1}`-vector on `Z/n` whose `F_p`-DFT vanishes on `w+1` consecutive frequencies.**
Char-0 solutions are those with `χ_j(d) = 0` *exactly* (not merely mod `P`); by Lam–Leung these are
the `μ_{d₀}`-coset exchanges. Sporadics are the rest.

### 1.1 How this differs from the difference-set setting — and why that matters

| | difference sets | ours |
|---|---|---|
| prescribed | `|χ(D)|² = k − λ`, a fixed **rational integer** | `χ_j(d) ≡ 0 mod P`, one prime |
| nature | archimedean / norm condition at **all** places | non-archimedean at **one** place |
| characters | all nontrivial `χ` | `w` specified characters |
| Galois | leverages nontrivial decomposition group | decomposition group **trivial** |

Their machinery converts a *modulus* condition into divisibility using Galois symmetry. We already
*have* divisibility (at one prime) and lack the Galois symmetry that would propagate it. **The two
setups are close in language and opposite in mechanism.**

### 1.2 The sting: the Fourier framing is weaker than what we have

`d̂` vanishing on `w+1` consecutive frequencies is exactly the BCH/Reed–Solomon designed-distance
setting, and the **BCH bound** gives `|supp(d)| ≥ w+2`. Our separation lemma gives
`|supp(d)| = 2k ≥ 2w+2`, because it additionally uses that `A` and `B` are *disjoint sets of equal
size* (via `f_M − f_{M'} = f_{M∩M'}·(f_A − f_B)`). **So this route re-derives, weakly, a bound we
already beat by a factor 2.**

---

## 2. JOB 2 — self-conjugacy: impossible by construction

**Proposition.** For `n ≥ 3` and `p ≡ 1 (mod n)`, `p` is not self-conjugate modulo `n`.
*Proof.* Self-conjugacy means `p^f ≡ −1 (mod n)` for some `f ≥ 1`. From `p ≡ 1 (mod n)` we get
`p^f ≡ 1 (mod n)`, so we would need `1 ≡ −1 (mod n)`, i.e. `n | 2`. ∎

Verified computationally for the first six admissible primes at each of `n = 16, 32, 64, 128` — **24
of 24 not self-conjugate**:

```
  n=  16: p=17 no  p=97 no  p=113 no  p=193 no  p=241 no  p=257 no
  n=  32: p=97 no  p=193 no  p=257 no  p=353 no  p=449 no  p=577 no
  n=  64: p=193 no  p=257 no  p=449 no  p=577 no  p=641 no  p=769 no
  n= 128: p=257 no  p=641 no  p=769 no  p=1153 no  p=1409 no  p=2689 no
```

And the Frobenius is trivial on `μ_n` (`x^p = x` for all `x ∈ μ_n`, verified at
`(n,p) = (16,97), (32,641), (64,193), (128,641)`) — Fermat, since `p ≡ 1 mod n`.

**This is the clean statement the coordinator asked for.** Self-conjugacy is the *maximally
non-split* condition (`p` inert-like, decomposition group containing complex conjugation); `n | p−1`
is the *maximally split* condition. Our problem cannot be posed without the latter. Turyn's exponent
bound and every self-conjugacy-based nonexistence theorem are therefore unavailable **for all
parameters, permanently**.

---

## 3. JOB 4 — multiplier: measured, and it fails

The multiplier candidates are the automorphisms `x ↦ x^t`, `t ∈ (Z/n)^*`. Under them
`p_j(M^{(t)}) = p_{tj}(M)`, so `M^{(t)}` is again a solution iff `p_t(M) = p_{2t}(M) = 0`. Define the
**vanishing spectrum** `S(M) = {j ∈ Z/n : p_j(M) ≡ 0 mod p}`.

Measured on genuine sporadics (`m=4`, `n=128`, obtained from the conic of `rem_extreme_value.md`
§13.1; 4 sporadic + 1 char-0 normalised solutions in each case):

| p | a sporadic `M` (as `μ_n`-elements) | `S(M)` | `|S|` | `{t : M^{(t)} solution}` | true multipliers |
|---|---|---|---|---|---|
| 641 | `{1, 287, 481, 513}` | `{1, 2, 5, 33}` | 4 | **{1}** | **{1}** |
| 257 | `{1, 4, 25, 227}` | `{1, 2, 5, 73}` | 4 | **{1}** | **{1}** |
| 1409 | `{1, 92, 1337, 1388}` | `{1, 2, 5}` | 3 | **{1}** | **{1}** |
| — | char-0 `μ_4`-coset | `{j : 4 ∤ j}` | **96** | (all) | (`μ_4`-invariant) |

**Reading.** A char-0 solution has an enormous vanishing spectrum (`|S| = 96 = 3n/4`) and is
`μ_4`-invariant. A sporadic has `|S| = 3` or `4` — just the two forced values `{1,2}` plus one or two
accidental extras — and **trivial multiplier group**.

**Therefore "possesses a nontrivial multiplier" ≈ "is char-0".** A multiplier theorem forcing every
solution to admit a nontrivial multiplier would immediately prove there are no sporadics. That is
exactly why no such theorem can exist here: **the sporadics are, by direct measurement, precisely the
solutions with trivial multiplier structure.** Job 4 does not fail for want of effort; it is false.

---

## 4. JOB 3 — Schmidt field descent: hypothesis not met, and the fallback is weak

**Theorem (B. Schmidt, *Cyclotomic integers and finite geometry*, JAMS 12 (1999)).** *If
`X ∈ Z[ζ_m]` satisfies `X·X̄ = n` for a rational integer `n`, then `X ∈ ζ_m^j · Z[ζ_{F(m,n)}]` for
some `j`, where `F(m,n)` is an explicit divisor of `m`.*
⚠ *Stated from knowledge, not re-read this session; the exact form of `F(m,n)` should be checked
against the source before being relied on. The point below does not depend on that form.*

**The hypothesis fails for us.** Field descent needs `X·X̄` to be a **rational integer**. For the
`n=128, p=641` sporadic (`μ_n`-exponents `{0,3,12,22}`), with `X = Σ ζ_{128}^{a}`:
```
   X·X̄  mod Φ_128  =  4 + ζ^3 + ζ^9 + ζ^10 + ζ^12 + ζ^19 + ζ^22
                        − ζ^42 − ζ^45 − ζ^52 − ζ^54 − ζ^55 − ζ^61
```
— degree 61, **not rational**. There is no reason it should be: nothing in our problem prescribes
`|χ_j(d)|`. Field descent, and every "fixed modulus" technique, is simply about a different object.

**The nearest applicable statement is the norm condition** — which is our existing syndrome-norm
invariant. Exactly, for the same configuration:
```
   N(X) = Res(X, Φ_128) = 607 342 106 626 = 2 · 641³ · 1153
   p = 641 divides N(X)                                  ✓  (the invariant is real)
   trivial bound |N(X)| ≤ |M|^{φ(n)} = 4^64 ≈ 10^38
```
**But it is weak, in two quantified ways.**
1. `p | N(X)` is satisfied by `O(log N / log p) = O(φ(n))` primes per configuration — a divisibility
   condition on an ~11-digit number, not a rigidity statement.
2. It is **necessary but far from sufficient**: `N(X)` encodes only `χ_1`. Here `1153 | N(X)`, yet
   `N_sp(128, 1153) = 0` — because a conjugate configuration has `p_1 ≡ 0` mod 1153 without `p_2 ≡ 0`.
   The `w` conditions must hold *simultaneously at the same prime*, which the norm cannot see.

---

## 5. What this settles

```
   self-conjugacy / Turyn : IMPOSSIBLE for all our parameters (n | p-1 forces the split case).
   multiplier theorems    : FALSE here -- sporadics measurably have trivial multiplier group.
   Schmidt field descent  : hypothesis (|X|^2 in Z) not met; not about our object.
   Fourier / BCH framing  : recovers support >= w+2, weaker than our own >= 2w+2.
   => the ENTIRE difference-set nonexistence toolkit is vacuous for this problem, and the
      single reason is that mu_n <= F_p^* forces p to split completely in Q(zeta_n), which
      trivialises the Galois action every one of these tools relies on.
```

**This is a clean explanation of the cyclotomic dead end**, and it is permanent: no choice of `p`
avoids it, because `n | p−1` is the hypothesis that makes the object exist at all. Sweeps 1–28 found
nothing here for a structural reason, and further searching in this direction is not warranted.

**What would change the picture:** only working in an extension where `μ_n ⊄ F_p^*` — i.e. changing
the problem — or finding a tool whose power does not come from Galois symmetry. The Delsarte LP
(`delsarte_lp.md`) is the one such tool identified so far, since it consumes the *distance spectrum*
rather than arithmetic symmetry.

---

## 6. Coverage and caveats

- The self-conjugacy proposition is a **proof** (one line), and the 24-pair check is confirmation, not
  evidence.
- The Frobenius-triviality claim is Fermat's little theorem; verified at four `(n,p)`.
- **The multiplier result is a measurement, not a theorem.** It covers `m = 4`, `n = 128`, three
  primes, and the four sporadic orbits in each. It refutes the specific hope that a multiplier is
  *forced*; it does not prove that no multiplier-type constraint exists at other `(n, m, w)`. The
  `m=4` case is the only one where I can enumerate sporadics exactly and cheaply (via the conic).
- Schmidt's theorem is quoted from memory; the *applicability* verdict rests on the computed fact
  that `X·X̄ ∉ Z`, which is exact and independent of the theorem's precise form.
- The norm computation is exact (`sympy` resultant against `Φ_128`), as is the factorisation.
- I did **not** survey the difference-set literature this session; the assessment is of the standard
  tools by name as listed in the task. If there is a nonexistence technique that works in the
  completely-split case, I have not found it, and I would not expect one — the split case is where
  cyclotomic integers have the most room, not the least.
