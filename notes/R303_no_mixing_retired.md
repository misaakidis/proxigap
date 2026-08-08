# R303 — THE NO-MIXING DICHOTOMY IS RETIRED AS A LEVER

Brief: `notes/BRIEF_R303_no_mixing_as_a_lever.md`, committed **before** the round at b3f38b9
(fourth brief under R298's remedy).
Verification: `experiments/r303_no_mixing_adjudication.py`, transcript `..._out.txt`
(exit 0, **24 checks, zero inconsistent**). Pure stdlib. The orbit enumeration (bitmask),
the syndrome rows, the integer echelon index and the factorisations are **re-implemented
here** and cross-checked against the builder's implementation on a sample rather than
imported for the census. Every number re-derived from its defining source (R289).
R302 owns the size-vs-divisibility routing and the Lean files; not touched.

---

## THE VERDICT

> **The identity `Z + W = X` is NOT definitional — it is falsifiable — but it is
> LOGICALLY EQUIVALENT to the headline it was offered as a reframing of. Its entire
> empirical content is the single number |TT| = 0, and that IS the headline. The
> reframe carries zero information. THE LEVER IS RETIRED.**

The brief's pre-registered kill **FIRES**, in a sharper form than the brief guessed —
and the round is complete at that point, as the brief instructed.

---

## 1. The definitions, from the source that computes them

`experiments/witness_portraits.py`, module docstring and line 260, verbatim:

> "A WITNESS is a sporadic pair-orbit whose N(I_q) has an ADMISSIBLE prime factor
> (p = 1 mod n); that prime is the witness prime"
> `wits = sorted(p for p in (factor_full(tower[-1]) if tower[-1] else {}) if p % n == 1)`

Writing `P(O)` for the odd primes dividing the ledger value and `Adm = {p ≡ 1 mod n}`:

| set | definition | quantifier |
|---|---|---|
| Z | `P(O) = ∅` ("odd part 1") | — |
| W | `P(O) ∩ Adm ≠ ∅` ("witness") | **existential** |
| X | `P(O) ⊆ Adm` ("all odd primes admissible") | **universal** |

**W is an existential over exactly the set X quantifies universally.** That is the whole
of what follows.

## 2. The logic, settled without any data — the four-state truth table

Every orbit sits in exactly one of four states, and membership in Z, W, X is then forced:

| state | P(O) | Z | W | X |
|---|---|---|---|---|
| FF | ∅ | **Y** | · | **Y** |
| FT | all inadmissible | · | · | · |
| TF | all admissible | · | **Y** | **Y** |
| TT | **MIXED** | · | **Y** | · |

- `Z ⊆ X` — **definitional** (vacuous universal)
- `Z ∩ W = ∅` — **definitional** (the empty set meets nothing)
- `X \ Z ⊆ W` — **definitional** (a nonempty subset of Adm meets Adm)

Hence **`|Z| + |W| − |X| = |TT|` identically**, and with no data whatsoever:

> **`Z + W = X`  ⟺  no orbit is MIXED  ⟺  `W ⊆ X`  ⟺  100% of witnesses are all-admissible.**
> **All four are the same proposition: the emptiness of one set, TT.**

The brief guessed "near-tautological, reducing to the definition of W". Close, and not
quite: the identity is **falsifiable**, so it is not a tautology. What it is, is
**logically identical to the headline it claims to reframe**. R285(a) says the identity
shows the headline "is not a fact about witnesses at all". It is the *same* fact about
witnesses, rewritten.

## 3. The five count pairs, re-derived — **5 of 5 exact**

| cell | S | Z | W | X | Z+W | X−(Z+W) | \|TT\| | matches brief |
|---|---|---|---|---|---|---|---|---|
| (16,4) q=2 | 28202 | 27240 | 816 | 28056 | 28056 | 0 | 0 | **YES** |
| (16,4) q=3 | 28202 | 28040 | 60 | 28100 | 28100 | 0 | 0 | **YES** |
| (16,6) q=2 | 52628 | 50748 | 1624 | 52372 | 52372 | 0 | 0 | **YES** |
| (16,6) q=3 | 52628 | 52320 | 144 | 52464 | 52464 | 0 | 0 | **YES** |
| (16,6) q=4 | 52628 | 52584 | 24 | 52608 | 52608 | 0 | 0 | **YES** |

The counts are right. **It is the interpretation that is empty, not the arithmetic.**

### 3b. The block-convention difference — one was disclosed, two exist

R285's fence: *"the 18-orbit block-convention difference against the builder is disclosed
and the verdict is invariant to it."* Against this round's independent count, R285's own
run differs from the builder by **18** at (16,4) — the disclosed figure — and by **128**
at (16,6) q=3, which is **not** disclosed and is **7× larger**. This round reproduces the
builder exactly at all five cells. **The verdict is invariant to both** (the eligible
count at (16,6) q=3 is 2 either way), so this is a *disclosure* defect, not a result
defect. It is reported because a fence that says "disclosed" is what a later round relies
on when it decides not to re-check.

## 4. The empirical residue

Since `|Z|+|W|−|X| = |TT|` identically, the identity's **entire** empirical content at any
cell is the one number |TT|, measured 0 at all five. And |TT| = 0 *is* the banked headline.
R285(b) already graded that headline size-forced and uninformative. **The no-mixing
statement inherits exactly that grade, because it is exactly that statement.**

## 5. R285's "symmetric other half" is definitional and is mis-attributed

R285(a) and the row's **fence** both assert: *"the same identity says 100% of NON-witnesses
with odd part > 1 are all-INADMISSIBLE."* Against the table:

    non-witness = {FF, FT};  odd part > 1 = {TF, FT, TT};  intersection = {FT} = all-inadmissible.

**True — and true by the definition of "witness" alone.** It holds whether or not the
identity holds, including when TT is non-empty. It is **not the other half of a symmetric
fact**; it is a definitional restatement, and "the same identity says" is a
**mis-attribution carried in the banked statement and in the fence**.

## 6. The size argument — R285's verdict survives, its stated arithmetic does not

The 833 threshold re-derived from R282's forced support: cheapest admissible `17^{ord}=17`,
cheapest inadmissible `7^{ord_16(7)} = 7² = 49`, so a mixed odd part costs **≥ 833**. ✓

**R285 banks "ONLY 2 ORBIT(S) IN ~161,000 ARE SIZE-ELIGIBLE FOR MIXING AT ALL". Its
printed table lists FOUR cells and omits (16,6) q=2** — which the section-A identity table
includes. Re-derived:

| cell | size-eligible (odd part ≥ 833) |
|---|---|
| (16,4) q=2 | 0 |
| (16,4) q=3 | 0 |
| **(16,6) q=2 — omitted by R285** | **50** |
| (16,6) q=3 | 2 |
| (16,6) q=4 | 0 |
| **total over the identity's own five cells** | **52** |

R285's "2" is **reproduced exactly on the four cells it measured**, and the omitted cell
alone carries **50 — 96% of the eligible population** — and, by the builder's own control
table, the richest non-admissible prime set of any q ≥ 2 cell (`[3, 5, 7, 31, 47]`).
**A 26-fold understatement of the falsifying population, in the row that uses that
population's smallness as its reason.**

### 6b. Dissected — and my own overreach, recorded not edited out

The 52 eligible orbits, complete:

    8 all-admissible   1249      8 all-admissible   17*97     8 all-admissible   2129
    8 all-admissible   4049      8 all-admissible   881       4 all-inadmissible 31^2
    4 all-inadmissible 47^2      4 all-inadmissible 7^4                MIXED: 0

**I drafted "every eligible odd part is a single prime power, so the falsifying population
is structurally empty". FALSE, and my own check caught it**: `17*97` carries two distinct
odd primes (both ≡ 1 mod 16), and it occurs 8 times. The capacity to mix exists and is
realised — and every time it is realised, both primes are admissible.

**But the count is in the wrong unit, and the corpus already says so.** R285(e) itself
minted *"any statistic reported per orbit must be verified invariant under the group that
defines the orbit"*, and **R287 discharged it by establishing that the sampling-unit-invariant
quantity is the count of DISTINCT VALUES** of the orbit-invariant norm. Orbits sharing a
norm value are not independent opportunities to mix. In that unit:

    distinct eligible values: 8 — [881, 961, 1249, 1649, 2129, 2209, 2401, 4049]
    of which carry two distinct odd primes: 1 — [1649 = 17*97]

**The entire five-cell population offers ONE distinct norm value at which mixing was
arithmetically available, and there both primes are admissible.** The cheapest mixed value,
`833 = 17·7²`, does not occur. One opportunity, taken the all-admissible way, discriminates
nothing. **R285's verdict survives — by a route R285 did not take, and against an arithmetic
statement in its own row that is wrong by 26×.**

Note the shape: R285 minted the sampling-unit rule and then counted in the wrong unit in
the same round. I make no new rule of that — R285(e) and R287 already say what to do.

## 7. Span (R294) — cell-local

All five cells are at **n = 16**. One ground size, t ∈ {4,6}, q ∈ {2,3,4}; **no variation in
n at all**. And the 833 threshold is itself n-dependent — `17·49` where 17 is the least
prime ≡ 1 mod 16 and 49 = 7² with ord₁₆(7) = 2, both of which change with n. So the
size-forcing that makes |TT| = 0 uninformative is *also* cell-local. **A dichotomy measured
at one ground size is not a lever**, independently of section 2.

## 8. The separator — NOT run, and why

The brief instructs: type against the bridge with R296's separator **only if both kills
miss**. The first kill fires, so running a separator would give the composition a spurious
appearance of having been tested. **I decline, and record the reason.**

One thing is worth stating in the bridge's currency anyway, because it is what the brief
wanted to know: the dichotomy is about which primes divide **N(I_q), a ledger value**;
`rigidity_of_pairSep` consumes `p ∤ pairSep`, **a separation**. Different integers; no
banked row identifies them. **That is a type mismatch prior to any separator** — and it is
the shape of merge the brief itself flagged as load-bearing four times.

---

## CITATION AUDIT OF THE BRIEF — **I LOOKED** (R298's addition)

Seven checkable citations. **One load-bearing error, six correct.**

**ERROR.** *"That is the only measured structure in this corpus that says anything about
WHICH PRIMES CAN DIVIDE the relevant integers."* The same row's own control table (builder,
reproduced here) reports the non-admissible primes actually occurring per cell — `[3,5,7]`,
`[3,5,7,23,31]`, `[3,5,7,31,47]` — which is a measured statement about which primes divide
the ledger values, is finer than the dichotomy, and is not the dichotomy. Load-bearing,
because the uniqueness claim is the brief's stated reason for spending the round.

**CORRECT (six).** The five count pairs quoted exactly (verified 5/5); R285's own text
saying Z satisfies X vacuously; the row's status as MEASURED; that `rigidity_of_pairSep`'s
hypothesis is a non-divisibility with no size used; R289/R294/R296/R297/R298 all correctly
stated and correctly binding; and the coordinator's own instruction not to compose on the
grounds that both mention primes — which is exactly what section 8 declines to do.

**The coordinator's standing hint checked and does NOT apply**: R285's row was banked once
at 72246a9 and has never been edited or repaired, so there is no suppressed original.

**NO RULE IS MINTED.** Everything caught here is covered by rules the corpus already owns
(R285e/R287 sampling unit; R289 re-derivation; R294 span).

---

## LEDGER / GATES / BIT-GAIN

**Counting law.** Retiring a lever supplies no constraint, no bound and no computation on
harith. The identity is equivalent to a banked, size-forced headline; the corrected
eligible population changes a number in a fence and not a verdict; the span is one ground
size. **BIT-GAIN 0.0000. NO ROUTE MINTED.**

**Rendering-map law.** No rendering map invoked — every object is an integer, a subset of
Z/n, a pair-orbit, or an ideal index in `Z[ζ₁₆]`.

**Gate counts derived fresh** from `corpus/ledger.json`: counting law **397** applications /
**0** passes; rendering map **50** invocations / **0** maps. Ledger **796 → 797** (+1 claim,
2 typed edges; R302 landed 3 claims concurrently and they are already on main), lint
**0 problem(s) / 797 claims**.

**Views**: the R298/R299/R300 stale-`build` corruption **did NOT recur this session** —
measured, not assumed: the regenerated `ATLAS.md` *gains* typed-link entries against HEAD
(`needs` 414→422, `implies` 115→122, `identity` 452→462, `bounds` 104→106, `analogy` 65→65)
rather than losing ~107 of 134 as at R298. The reload fix appears to be in effect. The
regenerations are nonetheless **left out of this commit**, because they also carry R302's
concurrent claims and a curator sweep in a clean process is the right place to land them.
Ledger only; the ledger was queried directly for all typed-link structure.
