# Handoff to whoever works the Keystone — intuitions, not constants

**2026-08-20.** Companion to `notes/AUDIT_DOMAIN_AND_IDEAL_PROPERTIES_20260820.md` (commit
`9081877f`), which is the *findings* document — ten places where a lemma is quoted outside its
proved scope, with round numbers and exact sentences. **This document is deliberately different:
it is the intuitions.** The audit assumes the ledger's arithmetic; this one assumes the ledger
may be wrong in places, and records only what I believe survives that.

Read this first and the audit second. If an intuition here conflicts with a number in the
corpus, **the intuition is the thing to test, and the number is the thing to distrust** — that
is the lesson of the last five rounds, not a rhetorical flourish.

---

## 1. The recurring bug is always the same bug

Every finding in the audit is one failure mode wearing different clothes:

> **A quantity is proved for a special object, then carried forward as if proved for the general
> one.** The antipodal pencil becomes "every line". A dust direction becomes "every direction".
> One prime becomes "every admissible prime". A level-0 cap becomes a level-1 cap.

R412 caught this once (the correlated-stratum hypothesis) and treated it as an isolated slip. It
isn't; it is the house error. The reason is structural: **the lemmas in this corpus are short,
elementary and almost always right; the assemblies are long, quoted, and where the damage is.**
When you audit, do not re-check the lemmas. Check every arrow between them, and specifically ask
of each quoted bound: *which object was this proved for?*

Practical consequence: a proof of the Keystone that is itself a two-line subtraction is very
likely correct. A proof that composes six results across four rounds is very likely not.

## 2. The margin is not slack — it is a distance to a cliff in `n`

This is the single most useful reframing I have, and it survives any arithmetic error because it
needs only that the ladder is an *attack* (R365-A: a clean characteristic-zero argument that the
antipodal pencil realises `(3^{n/4}−1)/2` bad challenges).

Safety at `δ* = (n/2−2)/n` **requires** `3^{n/4}/2 < ε*|𝔽| ≈ 2^{127}`. That fails at `n ≈ 323`.
The other two walls:

| wall | mechanism | breaks at |
|---|---|---|
| ladder | the antipodal pencil's own count exceeds the allowance | `n ≈ 323` |
| crystal | the measured extremal over pencils exceeds the allowance | `n ≈ 262` |
| cleanness | the ternary cube exceeds `p`, so accidents become generic | `n ≈ 345` |

So `"26.6 bits of slack"` is not room to be lossy — it is **`Δn ≈ 67`**, and on the crystal
reading it is `Δn ≈ 6`. **The prize instance is a knife-edge, not a robust phenomenon.** It was
presumably chosen to be.

> ### **Falsification test for any candidate Keystone.** It must *break* somewhere in `n ≈ 260–345`. If your argument is uniform in `n` and still gives `< 2^{127}` at `n = 512`, it is wrong — because at `n = 512` the antipodal pencil alone gives `≈ 2^{202}` bad challenges against an allowance `< 2^{128}`, so MCA at `(n−κ−2)/n` is **outright false** there.

Run that test before investing in any approach. It costs nothing and it has teeth.

## 3. The fold is what turns a vacuous pigeonhole into a winning one — and I think the census can be assembled to say so

This is the intuition I most want to hand over, because I believe it *reconciles* the audit's
biggest finding rather than merely reporting it, and it makes the architecture simpler.

**The observation.** Take a bad challenge with a witness `S`, `|S| = 130`, on `μ_256` (`128`
cells). Let `f*` be the number of cells wholly inside `S` and `g*` those meeting it once. Then
`2f* + g* = 130` and `f* + g* ≤ 128`, so `f* ∈ [2, 65]`, and

* **`f* = 65` forces `g* = 0`**: `S` is *cell-closed*, a union of `65` cells;
* **`f* ≤ 64`**: everything else.

On the cell-closed branch, folding sends the challenge to a `65`-subset of `μ_128`, and `65 =
κ_1 + 1` is exactly a rung-`1` certificate — one window, one challenge, by the same subtraction
that runs everything else. So on that branch

> ### `#\text{bad }γ \;≤\; \binom{128}{65} = 2^{124.15} \;<\; 2^{127}.`

**The pigeonhole at level 0 is `\binom{256}{130} = 2^{251.6}` — vacuous by 124 bits. One fold
makes it `2^{124.15}` — a win by 2.85 bits.** That single step is what smoothness *buys*, and it
is why `2.85` keeps reappearing in this campaign from R331 onwards.

**Why this matters for the audit's F1.** The corpus has two numbers that ought to be reconciled
and never are: the ladder `2^{100.44}` and the crystal `2^{124.15}`. They are not competing
estimates of one quantity — I believe **they are the two branches**:

| branch | object | bound | slack |
|---|---|---|---|
| cell-closed (`f* = 65`) | level-1 window space | crystal `\binom{128}{65} = 2^{124.15}` | **2.85 bits — and no Keystone needed** |
| de-cohering (`f* ≤ 64`) | the pair-free / ternary family | ladder `2^{100.44}` | **26.6 bits — Keystone may be lossy here** |

R400 already noticed the crystal *is* the level-1 window space; R364 measured the extremal over
pencils *at* the crystal. Those two facts coincide because **the level-1 pigeonhole is
essentially tight**, and the measured maximum is the sum, dominated by the cell-closed branch.

**The suggested repair, and why the chain missed it.** The assembly routes bad challenges through
*adjacent codewords* (`#bad γ ≤ 42·N_adj`, now `127·N_adj`). That detour costs a factor `42`–`127`
and is exactly what makes the level-1 raw count "miss by 2.5 bits", which in turn forces Drop 2,
the level-1 Keystone (`2^{49.7}`) and the level-2 census — the shakiest part of the chain.
**Inject the challenge directly into its level-1 witness instead of into a codeword.** Then:

```
#bad γ  ≤  (voted channel)  +  (de-cohering: ladder)  +  (cell-closed: C(128,65))
        ≈  2^{100.44} + 2^{124.15}  <  2^{127}          margin 2.85 bits
```

No Drop 2, no level-1 Keystone, no level-2 base. The Keystone's job shrinks to the de-cohering
branch alone — where it *may* be lossy by 26 bits, which is the slack 409-D thought it had
everywhere.

**Fences on this.** I have checked the cell arithmetic (`f* ∈ [2,65]`, `f* = 65 ⟹ g* = 0`) and
that rung `2 → 1` under one fold is 396-C. I have **not** carefully checked the degenerate branch
(two challenges sharing a level-1 window force the folded *direction* to be close — the level-1
analogue of 392-A, which should route to the direction's own list exactly as at level 0), nor
whether the cell-closed injection survives the general-line setting of 412-B. **Treat this as the
first thing to verify, not as a result.** If it holds, it is a shorter proof than the current one
and it dissolves F1.

## 4. Sparse versus dense is the real dividing line, and the tower exists to sparsify

The norm/box machinery *only sees sparse objects*. 404-B measured this brutally: the archimedean
box `|σ| ≤ √n` is false by six orders of magnitude for dense `e_j`-type objects and true by the
triangle inequality for ternary vectors. Everything downstream follows:

* `j = 1` works because the obstruction **is** a ternary vector — weight floor bites, char-0
  anchor applies, `TIV` is the whole residue.
* middle `j` fails because the obstruction is a dense symmetric function with `ℓ_1 ≈ 2^{124}` —
  every norm bound is vacuous on it.

And the sparsifier already exists in the ledger: **369-A's peeling identity**
`e_j(T) = Σ_i (−1)^i e_i(X)·e_{j−2i}(F)`, which factors a dense symmetric function through a
*pair-free core* `F` (sparse) and a rung-below set `X`. Iterated, every obstruction becomes a
product of sparse cores at successive levels, where the floor does bite.

> ### **The fold descent's purpose is not dimension reduction — it is sparsification.** The tower exists so that the obstruction becomes short enough for an archimedean bound to see it.

State it that way in the paper. It reorganises Part 2 around a reason instead of a mechanism.

## 5. At capacity, only identities work — and that is a theorem, twice over

409-B: agreement-set intersection counting is vacuous at **every** constant rate
(`s²/n < s−1` always). 411-A/B: at capacity the second moment is exactly **blind** — the Johnson
radius is the crossing where the code's own agreement bound drops below the random-overlap
baseline, and capacity is far above it.

Practical use when auditing or designing: **any step that counts is either a raw pigeonhole at a
scale where it trivially wins, or it is wrong.** The §3 level-1 pigeonhole is the good kind (it
wins outright). A "density", a "generic dimension count", an "expected number of solutions" is
the bad kind — the campaign has had to withdraw one of those per session.

## 6. Genericity versus hardness — the discriminator is "is there something to be random over?"

The instinct to convert the open items into cryptographic assumptions is **right for the dirt and
wrong for the Keystone**, and the test is one question.

* **Dirt / `TIV`:** there *is* a random object — the prime. `3^{128} = 2^{202.9} < p = 2^{254}`,
  so the map is expanding and absence of a short ternary vector is the generic case. That makes
  cleanness a **genericity** assumption, not a hardness assumption — nothing is being asked to be
  hard. And genericity assumptions have a property hardness assumptions do not: **for a named
  instance they are decidable by computation.** So compute it; do not assume it.
* **Keystone:** char-0 and prime-free. **No random object, no search problem.** Pushing it mod
  `𝔭` gives one unified statement — *"`𝔭` contains few elements of the explicit difference set
  `{e_{j+1}(T) − e_{j+1}(T′)}`"*, with `TIV` the `j = 1` case — but it collapses on contact: those
  differences are dense (§4), and `|ℱ|² ≈ 2^{260} > p`, so mod-`p` collisions are *expected* and
  carry no information. The residue is the characteristic-zero fibre size, and §5 says no counting
  argument supplies it. **Assuming it would be assuming the theorem.**

## 7. One condition, three consequences — two good, one bad

`p ≡ 1 mod 256` ⟺ `μ_256 ⊂ 𝔽_p^×` ⟺ `x^{128}+1` splits completely mod `p` ⟺ `p` splits
completely in `ℚ(ζ_256)`. All the same condition. It simultaneously:

1. **makes the domain smooth** (this is why FRI wants it);
2. **makes the ideal degree-1 and explicit** (`𝔭 = (p, ζ−g)`), which is why the certificate
   computation is feasible at all;
3. **kills the entire Galois toolkit** — trivial decomposition group, so self-conjugacy, Turyn
   exponent bounds, multiplier theorems and Schmidt field descent are all at their *worst case*,
   provably (`notes/difference_set_nonexistence.md`). This is also 403-D's wall.

The same condition is SWIFFT's parameter requirement (`q ≡ 1 mod 2n`, for FFT-friendliness).
**That is the actual reason FRI-at-capacity and lattice cryptography touch** — not an analogy.
Note also that our object is a short element of a rank-1 **ideal**, i.e. Ring-SIS shaped, not the
rank-2 module of NTRU; consequence in both directions: overstretched-NTRU attacks do not transfer
in, and CDPR-style subexponential ideal-SVP does not either (it needs a principal ideal and a
subexponential approximation factor; ours is a constant `≈ 1.35`).

## 8. Structured primes are the *safe* ones — the danger is geometric

`notes/ACCIDENT_PRIMES_20260813.md`, exact census over 1,099 primes: registration index, NAF
weight and Proth cofactor are each refuted as predictors of accidents, and each runs **backwards**
— the registered prime `65537` has excess ratio exactly `0.000`. Arithmetic structure in `p`
produces **rigidity**, not accidents.

What does predict is geometric: **defect depth** — the smallest support of a ternary vector whose
norm `p` divides — with the witnesses being *short arcs* on the circle. Short arc ⟹ small
differences `ζ^a − ζ^b` ⟹ small norm ⟹ small primes divide it.

> ### Do not go looking for a bad *family of primes*. Look for short chord-polygons on the crystal circle, and enumerate the primes dividing their norms, graded by weight.

That enumeration is finite and explicit (`≈ C(n/2,s)2^s` polygons at depth `s`), and it is the
tractable form of the named-prime certificate. Equivalent prime-intrinsic statement, which also
removes the corpus's unverified Galois-naturality assumption: **`TIV` fails at every prime above
`p` ⟺ `p ∤ Res(x^{n/2}+1, ε(x))` for every nonzero ternary `ε` of weight `≤ n/4`.**

## 9. The Keystone keeps moving, and that is information

It has been, in order: a classification of char-0 bad sets as unions of involution-orbits
(405-E); a degeneracy statement about window conditions (406-E); an incidence bound on the
subspaces `V_S` (407-D); a census bound on the de-cohering strata (write-up §8). **Every time
someone attacks it, it moves.** In my experience that pattern means the statement is not yet the
right one, rather than that the proof is hard.

Two concrete steers:

* **Do not try to prove the fixed-loci classification.** It is measured false: at `n = 16, m = 6,
  j = 3` the dihedral group explains `51 %` of the family, and `160` of the residual `192`
  configurations have *trivial* dihedral stabiliser (R369-D). "Sporadics are torsion" is fine as
  a statement about short orbits; it is false as a statement of completeness.
* **The live form is the incidence bound**, with the symmetric locus as its *extremal* case, not
  as a classification of it. And per §3, its real domain may be only the de-cohering branch.

Also worth internalising: the ladder's smallness is an accident of the most symmetric line. Its
`2^{23.7}` discount comes from the "both/neither" collapse — `x + (−x) = 0` being invisible to the
challenge — which is a property of the antipodal configuration. R365-F measured that the middle
pencil has essentially no such discount (`D ≈ 2.5–4.8`). **Do not expect a generic line to enjoy
the antipodal line's degeneracy.**

## 10. Meta: the retraction log is the most reliable document in this repo

Three retractions in one session (R399's dirt bound, R403-B's chord kill, R410-C/D's spread
margin). Every one of them died the same way: **someone wrote the step out in full, or ran the
small case.** None died from being thought about harder.

So the highest-expected-value action at any moment is *write out the step* or *run `n = 16, 32,
64`*, not *add another round*. The corpus has 413 rounds and two open items; the ratio is the
message.

---

## Numbers to distrust on sight

* `2^{111.1}` and `2^{109.47}` — both carry `525 = 1 + N_0` from a **retracted** per-prime bound.
* `"26.6 bits of slack"` applied to the *whole* census — it belongs to the de-cohering branch
  only (§3).
* `B_1 = 21·127` — mixes a level-1 vote cap computed with the level-0 quorum against a level-0
  root cap.
* `"153 bits of room"` and `"w_min ≈ 26"` — two different mis-scalings of the dirt heuristic; the
  honest figure is `≈ 65` bits. Read literally the second predicts a weight-26 ternary vector in
  `𝔭`, i.e. that the prize instance is *dirty*. It isn't; the calibration was transported from a
  regime where the ternary cube exceeds `p` into one where it does not.

## What I would do next, in order

1. **Test §3.** Check the cell-closed injection and its degenerate branch. If it holds, the
   census is `2^{124.15} < 2^{127}` with no Drop 2, no level-1 Keystone and no level-2 base, and
   the Keystone's domain shrinks to the de-cohering branch where 26 bits of slack are real.
2. **Run `n = 64` at the prize shape** (`s₀ = 34, k = 32, m = 30`), exhaustive over `j`. Two
   competing readings of the extremal (ladder vs crystal) differ by a growing gap; one number
   decides which. Everything in §3 and in the audit's F1 hangs on it.
3. **Run the certificate** at a named admissible prime — and note BLS12-381's scalar field is a
   genuine member of the admissible family (`254.86` bits, 2-adicity 32), so it is the instance
   worth deciding first.
4. Only then re-open the Keystone, on the incidence form, for the de-cohering branch, with the
   `n ≈ 260–345` falsification test applied to every candidate.

---

## Fence

Everything above is an intuition offered for testing, not a result. §3 in particular is new in
this document and is *not* proved — its cell arithmetic checks out and its shape matches
everything else in the corpus, which is exactly the condition under which this campaign has
previously been wrong. The audit companion (`9081877f`) carries the load-bearing citations; where
this document and a corpus number disagree, test the intuition and distrust the number.

**The prize is not proved.**
