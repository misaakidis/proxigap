# THE STRUCTURE OF THE ACCIDENT PRIMES — three arithmetic families refuted, and the geometric invariant that works
**2026-08-13.** The round asked for the prize and for the structure of the accident primes.
The prize is **not proved** — `PRIZE_ASSEMBLY` states exactly what is, and this note does not
advance it. What this round settles is the second question, and the answer inverts the program's
working intuition: **the accident primes are not an arithmetic family at all.** Three natural
candidate families — small registration index, low binary (NAF) weight, Proth cofactor — are
each refuted on a full 1,099-prime exact census, and two of them run **backwards**: structured
primes are *rigid*, not excessive. The invariant that does work is geometric: the **defect
depth** `s_min(p)`, correlating at `−0.41`, with the defects living on **short arcs of the
crystal circle** and the primes at each depth forming an explicitly finite, enumerable set.
Code `experiments/accident_primes_20260813.py`, `experiments/defect_depth_20260813.py`; data
`notes/data_accident_primes.txt`, `notes/data_defect_depth.txt`. HANDOFF untouched.

---

## 1. Three refutations (the census: all 1,099 primes `≡ 1 mod 32` in `(10³, 2·10⁵)`, exact)

The pointer was that the two known excess primes `12289 = 3·2^12+1` and `786433 = 3·2^18+1` are
weight-3 Proth primes, while the rigid ones (257, 641, 65537) have `2` inside the domain orbit.
I pre-registered three hypotheses. All three died.

| stratification | buckets and mean excess ratio | verdict |
|---|---|---|
| **registration index** `d(p) = ord_p(2)/gcd(ord_p(2), n)` | `d ≤ 2`: **0.0000** · `3–8`: 1.018 · `9–64`: 1.028 · `65–512`: 1.001 · `>512`: 0.972 | **refuted, backwards** |
| **NAF weight of `p`** | `w ≤ 3`: **0.952** · `4–5`: 1.004 · `≥6`: 0.966 | **refuted, backwards** |
| **Proth cofactor `t`** | `t ≤ 15`: **0.916** · `17–255`: 0.977 · `>255`: 0.983 | **refuted, backwards** |

The top-15 excess primes have `d(p)` = 5055, 808, 2242, 4385, 700 … — **generic**, not
registered. And a third pre-registration died with them: the certificates of small-`d` primes
show no concentration on `⟨2^d⟩`-rays (support-shift overlap ratios 0.94–1.00 against the random
null, i.e. at or slightly *below* chance).

**The inversion, stated plainly: arithmetic structure in `p` produces rigidity, not accidents.**
The registered prime `d = 1` (65537) has excess ratio **exactly 0.000** — the halo identity's
screens are also the perfectly rigid ones. The "excess primes are a special family" reading —
which I have carried in this program since the triplen round — is wrong. The excess primes are
the *generic* ones, and what varies is not their arithmetic type.

## 2. What does work: the defect depth

Since `asym(p)` is the weighted count of points of the syndrome lattice inside the box
`{0,±1}^{16}`, lattice theory says excess comes from **short vectors**, not from `p`'s digits.
Define

> **Defect depth.** `s_min(p) := min{ |supp w| : w ∈ {0,±1}^{16}∖0, p | N(α_w) }` — the smallest
> support that can host an accident at `p`; equivalently, the first `s` at which `p` divides the
> norm of an `s`-term ternary cyclotomic integer. Intrinsic, Galois-invariant, enumerable.

| `s_min` | #primes | mean ratio | median | max |
|---|---|---|---|---|
| 4 | 15 | 0.993 | 0.988 | 1.03 |
| **5** | 135 | **1.336** | 1.097 | 3.66 |
| **6** | 217 | **1.185** | 1.088 | 2.13 |
| > 6 | 732 | **0.855** | 0.840 | 2.33 |

**Pearson `corr(s_min, ratio) = −0.411`, rank correlation `−0.347`** — shallow defects mean
excess, deep defects mean rigidity, in the pre-registered direction. (Caveat registered: the
depth-4 bucket sits at 0.99 rather than highest, and it is confounded — depth-4 norms cap at
38,416, so that bucket is also a *small-`p`* bucket. The clean signal is 5, 6 vs > 6.)

**A parity theorem falls out**, and it corrected a labelling error of mine: my first run printed
"all powers of 2" for even `s` from a test that only checked evenness. The true statement is

> `N(α_w)` is **even iff `|supp w|` is even** — because in `ℤ[ζ_{2^k}]/(1−ζ) = 𝔽_2` one has
> `α ≡ |supp w| (mod 1−ζ)`.

Even-support norms are all even but *not* powers of two (median 1,544 at `s = 4`, with odd part
exceeding 1 for 89% of vectors), so even depths do host odd primes — the 15 depth-4 primes are
real. The `s = 2` row is the only genuinely trivial one (all norms are powers of 2 — the
Vandermonde/W1 floor, re-derived).

## 3. Where the accident lives on the crystal

The minimal witnesses at the shallowest primes, as cyclic gap profiles on `ℤ/16` (the class
index of the crystal circle):

| `p` | depth | witness support | cyclic gaps |
|---|---|---|---|
| 2,113 | 4 | {0,1,2,3} | (1,1,1,13) |
| 7,937 | 4 | {0,1,2,4} | (1,1,2,12) |
| 2,593 | 4 | {0,1,2,8} | (1,1,6,8) |
| 2,689 / 4,001 | 4 | {0,1,4,8} | (1,3,4,8) |
| 3,457 | 4 | {0,1,3,7} | (1,2,4,9) |

Every shallow defect is a **short arc**: three or four *nearly consecutive* points of `μ_32` plus
one long return gap. That is the answer to "where does it live on the code crystal":

> **A depth-`s` defect is a signed relation among `s` points of `μ_n` — a chord polygon inscribed
> in the crystal circle — and the accident prime is a divisor of the norm of that polygon's
> closure defect. Shallow (hence excess-producing) defects are polygons on short arcs; deep ones
> are spread around the circle.**

The mechanism is transparent: short arcs mean small differences `ζ^a − ζ^b`, hence small norms,
hence small primes can divide them. Excess is *locality on the circle*, not arithmetic in `p`.

## 4. The enumerability statement — and why it matters for the prize

Distinct norms per depth at `n = 32`: **10, 53, 185, 642** for `s = 3, 4, 5, 6`. So:

> **The depth-`s` accident primes are exactly the prime divisors of an explicit finite set of
> integers — one per chord polygon, up to the Galois and rotation symmetries.** Depths 3–6 alone
> already account for 367 of the 1,099 primes in range.

This is the shape the residue from `CONCENTRATION_139` needs. That note argued the prize is a
field-space problem (union bound over `~2^229` admissible fields costs 229 bits against millions
of bits of margin), with the "structured enemy" to be isolated and handled separately. This round
**changes what that enemy is**: not a prime family (`d`, NAF, Proth — all refuted), but the
shallow end of the depth filtration, i.e. the primes dividing short-arc polygon norms. Those are
enumerable by construction, and the count of polygons at depth `s` on `μ_n` is `~C(n/2,s)2^s` —
polynomial in `n` for fixed `s`, which is exactly the regime where an explicit union bound is
affordable.

**What this does not do.** It does not bound the deep end, where the overwhelming majority of the
mass lives (732 of 1,099 primes have `s_min > 6`, mean ratio 0.855) and where the strip's
difficulty actually sits. The depth filtration organizes the accidents; it does not count them.

**Fences.** All census numbers are exact (full MITM at `(n,h) = (32,1)`, all 1,099 primes). The
three refutations are stratified means over that census, and the backwards direction is visible in
every bucket, but `n = 32` is one scale. The parity statement is proved as given; the "powers of
2" label in the first run was wrong and is corrected here. The depth-4 confound is registered in
§2. The correlation `−0.41` is a correlation, not a law: depth explains part of the variance, not
all of it. **The prize remains unproved and the strip remains open** — see `PRIZE_ASSEMBLY` for
what is actually proved. HANDOFF untouched per instruction.
