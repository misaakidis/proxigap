# THE PRIZE — ROUND 69: is it holography? and why the band is hidden
**2026-08-15.** The question: *balls (geometry), fields (algebra), resolution (information/observer)
— it sounds like an information-holography theorem. Why is the band hidden?* The vocabulary is apt;
one exact identity supports it, one exact measurement kills its metric version, and the residue is a
sharper answer than "holography".

> **THE HOLOGRAPHIC READING IS REAL BUT IT IS CAPACITY, NOT AREA.** The corpus banks the identity
> `q·log₂p = 4096·256 = 1 048 576 = n` **exactly**: the band and the bulk carry the same total
> capacity — `256×` fewer objects, each `256×` richer. That is **capacity saturation**, an arithmetic
> identity needing no metric, no action, no propagator. But it is **not an area law**: `q = n^{0.6}`
> exactly (`12/20`), and `0.6 = (d−1)/d` has no integer solution.
>
> **AND THE TREE IS THE RIGHT TREE, WITH THE WRONG BOUNDARY.** The fold tower is a finite rooted
> binary subtree of the Bruhat–Tits tree `T_2`, internal degree `3 = p+1` exactly. The p-adic AdS/CFT
> propagator `2^{−d(x,v)}` is **exactly harmonic on every internal vertex** (6/6, 14/14, 30/30) and
> **fails by exactly `−1/2` at every leaf**. So the dictionary breaks precisely where holography
> lives — at the boundary — and *not* because our tower is finite: **it breaks because our tree has a
> boundary at all**, `2^k` degree-one vertices, where `T_p`'s boundary is an end at infinity.
>
> **WHY THE BAND IS HIDDEN — the sharp answer.** Not holography. **Secret sharing.** `RS` *is*
> Shamir's scheme: any `k−1` evaluations of a degree-`<k` codeword are **uniform** on `𝔽^{k−1}` —
> literally zero information — and any `k` determine it completely. **The information landscape is a
> cliff, not a slope.** Every incremental method — moments, local statistics, an automaton scanning
> left to right, character sums over partial ranges — is trying to climb a wall with no footholds:
> it learns *exactly nothing* until it has paid the full `k`, and then everything at once.

---

## 1. What the three words really are

| the user's word | what it is here | the exact statement |
|---|---|---|
| **ball** (geometry) | the Hamming ball `B(f, δn)`, and the list is its codeword count | `\|Λ\|` is what the prize bounds |
| **field** (algebra) | `𝔽`, `\|𝔽\| = 2^256` — and it is **both** the alphabet and the randomness space | `γ ← 𝔽` in `ε_mca`, and codewords are `𝔽`-valued |
| **resolution** (observer) | the band `[0,k)` — what the verifier can see | band-vanishing = invisible at that resolution |

The three are not independent, and that is the point of §3.

## 2. The holographic content, banked and bounded

**What survives.** `q·log₂p = n` exactly — the band and the bulk are the same capacity in two
packagings. Also genuinely holographic in the coding sense: **MDS says any `k` of the `n` points is a
complete boundary for the whole bulk.** That is the standard sense in which threshold schemes and
Reed–Solomon are called *holographic codes*, and it is exact, not analogical.

**What does not.** It is **not** an area law (`q = n^{0.6}`, no integer `d`), and the p-adic AdS/CFT
propagator fails at every leaf by exactly `−1/2` — the boundary, which is the only place a holographic
dictionary has content. The corpus records both, and also records a Page-time coincidence that was
**killed on contact** as anti-evidence (`d₀ = 2^13` inside a `1.4`-bit-wide window is worth `−0.49`
bits). So: use "holography" for the capacity identity, never for a metric or an area.

## 3. Why the band is hidden — three answers, increasing in content

**(i) Definitionally.** "Band" *means* the window the observer looks through, and band-vanishing
means invisible in it. True and empty.

**(ii) Structurally — observer and observed are the same object.** The code is `span{1,x,…,x^{k−1}}`,
i.e. the low-frequency window itself; and the question is how many codewords sit near a word, which is
the code asking about itself. Quantitatively:

> `ε*·|𝔽| = 2^{−128}·2^{256} = 2^{128} = √|𝔽|`.

The sampling space (`γ ∈ 𝔽`) and the object space (codewords over `𝔽`) are **the same field**, so
"how large may the bad set be" is a **self-collision** question — and self-collisions begin at the
square root. **The prize's budget is exactly the birthday scale of the field against itself**, which
is why every tool that computes square-root cancellation lands on the question and dies there.

**(iii) Informationally — and this is the real answer. RS is Shamir's secret-sharing scheme.**

> Any `k−1` evaluations of a degree-`<k` codeword are **uniformly distributed** on `𝔽^{k−1}`: they
> carry **zero** information about the codeword. Any `k` determine it exactly.

At the prize's rate that is `524 287` points giving nothing and `524 288` giving everything. **There
is no gradient of information anywhere.** And that single fact explains, in one stroke, a list of
failures the arc had been recording separately:

| failure | why, in one line |
|---|---|
| **the moment ladder** stalls at Johnson for every order (R-K) | moments are incremental; increments carry no information below `k` |
| **`k`-wise independence is worth only `δ = O(1/n)`** (R61 §2) | it *is* the cliff: exact to order `k`, nothing beyond |
| **automata / transfer matrices** cannot decide (`NEG.AUTOMATA`) | a scanning automaton accumulates partial information — there is none to accumulate |
| **character sums** are `108` bits mis-calibrated | they measure equidistribution of a *partial* sum |
| **"the instance behaves like the ensemble"** never closes | below `k` the instance and the ensemble are *literally identical*; at `k` they diverge completely |

> **The code's virtue and the problem's difficulty are the same property.** MDS spreads information so
> perfectly that every `k`-subset is a complete boundary — which is exactly why no partial observation
> can localise anything. **You cannot see the band because the code was built so that nothing is
> preferentially visible.**

## 4. Is there a theorem here?

Not one that moves the prize, and I will not dress the observation up as one. What §3(iii) gives is a
**criterion for triage**: any proposed method that builds its conclusion incrementally — from
statistics of fewer than `k` coordinates, from partial sums, from a left-to-right scan, from
low-order moments — is refuted at the design stage, because the object it wants to accumulate is
provably constant until the last step. That criterion retrodicts every closure in R67 §3 and is
cheaper to apply than any of them.

The methods it does **not** refute are those that use all `k` coordinates at once and are allowed to
be lossy: the `114`-bit slack route, and the arithmetic route through the rounding gap. Which is
where R67 §4 already pointed — now with a reason rather than a ranking.

## 5. Fences

§2's two identities are exact arithmetic and are the corpus's, re-verified here; the Bruhat–Tits
measurements (`6/6, 14/14, 30/30` harmonic, `−1/2` at every leaf) are quoted from
`NEG.PADIC.ADSCFT...` and were **not** re-run. "Holographic code" for MDS/threshold schemes is
standard terminology, cited from general knowledge. §3(ii)'s birthday identity is exact; calling the
sampling/object coincidence "self-reference" is a **description**, not a mechanism, and the corpus has
already killed one Page-scale coincidence as anti-evidence — the same discipline applies here, so
nothing is claimed from the `√|𝔽|` identity beyond the fact that it holds. §3(iii)'s secret-sharing
statement is elementary and exact (it is the same fact as R61's `k`-wise independence, verified there
20/20). **§3's table is retrodiction, not prediction**: it explains failures already established and
predicts nothing new that has been tested. §4's triage criterion is a heuristic. **The prize is not
proved.**
