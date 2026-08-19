# SYNTHESIS — SESSION 390–394
### Five rounds, five user-directed moves, and the universal half compressed from "one lemma and one integer" to "one coupling and one integer"
**2026-08-19.** Successor to `SYNTHESIS_SESSION_364_389_20260819.md`. Every round of this arc
was an instruction from the user, executed and landed: the dust cancelled at the CA rung, the
sums vanished at the origin of gravity, the CA lemma lifted one level, the words became cosets,
and the rungs became dimensions. **The prize is not proved.**

---

## 1. The arc

| round | the instruction | what landed |
|---|---|---|
| 390 | "work one rung before (the CA rung) to cancel the dust" | the dust's entire closeness structure cancels to `≤ 126` strays (pair agreement on the co-support eats the zero-codeword channel); `≤ 42` strays per nonzero codeword (the voting till); the fold anatomy of a stray (pairs = joint zeros, singles = norm-form roots, nonzero by parity) |
| 391 | "expand on ℂ, sum, watch the origin of gravity" | the disappearance identity **is Cauchy's theorem** (window sums of codewords vanish; the certificate = the residue at the origin of the inverted plane); orbit sums vanish over ℂ; the **gravity pairing**: conjugation pairs strays with inverse zero sets, fixed classes forced reflection-symmetric with pinned middles |
| 392 | "the CA techniques, one direction above" | the **lifted one-per-set lemma**: on a direction-list-trivial dust line, each witness set carries at most one stray pair `(γ, c)` — 331-A1's subtraction one level up; pencil strays reduce to **dust words**; strays inject into a one-equation solvable-set family (the dyadic playbook's shape) |
| 393 | "apply the CA technique to the dust words" | the **coset formulation**: T3-dust = the low-weight coset count, pairwise distances `≥ 129 > 126` (each element alone in its own unique-decoding ball); the word form of one-per-set (no two share `128` zeros); the **alternating tower** (word ↔ line, one CA lemma per level); Plotkin/Johnson checked — no classical bite; the residue's conventional name: **maximum low-weight coset multiplicity of RS at radius `n-s`** |
| 394 | "rungs work like dimensions; recurse; treat MCA dust words as CA words" | formalized: the cascade strips one challenge-dimension per CA-application and one tree level per fold — well-founded, finite base (`n = 8`); the **double induction** `M_{k+1} ≤ A + B·I_k`, `W_{k+1} ≤ A' + B'(M_k+W_k)`; **T4 = the step, T3-dust = the base species, T5-dust = the coupling**; budget: linear coupling closes at `2^{124.15}(1+o(1))`, free coupling leaks 8 bits/level and fails |

## 2. What is now proved (new this arc)

390-A/B (the cancellation and the 42-cap); 391-A/B (Cauchy disappearance; orbit sums over ℂ);
391-C (the gravity pairing); 392-A (the lifted one-per-set lemma, with the mutual clause
deleting the degenerate case); 393-A (the coset formulation and the `d > r` packing);
393-B (the word-level one-per-set); 393-C (the alternating tower: full pairs = rank-`0` of the
difference line, singles = rank-`1` with the square-root rationality); 394-A (well-founded
termination of the dimensional descent). Every proof is a subtraction, a residue, a Galois
involution, or a valuation — the CA species throughout, as instructed.

## 3. The cascade, in one diagram

```
all lines                    (pigeonhole collapse: eps_pg = eps_ca, machine-checked)
  -> correlated lines' strays (translation: both words become DUST, weight <= n-s)
  -> zero-channel cancelled   (390-A: <= 126 strays, the CA rung eats the dust's closeness)
  -> one stray pair per set   (392-A: subtraction one level up; degenerate case deleted)
  -> dust WORDS               (T3-dust: the directions' lists -- the base species)
  -> one coset, one ball      (393-A: coset multiplicity, d > r, unique-decoding solitude)
  -> the alternating tower    (393-C: word <-> line, one CA lemma per level, down to n = 8)
  -> the double induction     (394-C: proved steps + exact ladders + finite base)
  -> THE DIAL: I_k            (T5-dust at m = 2: the union-weight coupling of folded errors)
```

## 4. The residue, after this arc

```
THE COUPLING  (combinatorial, prime-free)   I_k: how tightly does a shared <= 63-point
              support couple the two halves of an interleaved dust coset, per level?
              Linear-strength coupling => the induction closes from the finite base with
              the 2.85-bit margin nearly intact.  Free coupling => fails by ~64 bits.
              This is the fold recursion's Cross term (R139/335-G), now carrying the
              entire universal half alone.
THE INTEGER   (arithmetic, per-prime)        N_0(p): unchanged -- zero above n^{n/2},
              fitting at all but 2^182.5 window primes, ~2^19-per-shell allowance at a
              named prime, 301-A-checkable.
THE BASE      (finite)                       exact enumeration at n = 8 (an afternoon of
              certified computation, when sanctioned).
PLUS          the two level-uniform identification write-ups (the solvable family's
              determinant and stratification), and the kernel certificate.
```

## 5. Method note

The arc's discipline was the campaign's oldest: one mechanism per lemma (every new proof here
is two lines); corrections owned inline (385→386's pair survives untouched through this arc);
the user's geometric instincts (cancel at the CA rung; sum about the origin; recurse the
dimension) each converted to a theorem within its round. The final compression obeys INSIGHT
15 exactly — *the degeneracy of each rung is the next rung* — run now in both directions until
the tower closed on itself: what remains is not a family, not a taxonomy, but a single
coupling strength and a single integer.

## 6. Status and fences

The cascade's arrows are proved; the two identification steps inside the induction's `A'/B'`
are flagged, not finished; `I_k`'s determination is open and is *the* question; the `n = 8`
base is assumed finite, not yet enumerated; T5 beyond `m = 2` follows the same columns but is
not written. The measured facts remain measurements. Nothing in this arc moved the attacks
(complete since R372) or the paper (23 pp, current through the bracket section — the
390–394 material is the designated next paper increment).

**The prize is not proved.** The universal half now reads, in full: *prove that a shared
support binds two folded errors at linear strength, and check one integer at one prime.*
