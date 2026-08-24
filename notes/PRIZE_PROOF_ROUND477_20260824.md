# PRIZE ROUND 477 — the general descent identity: both halves in one line, the depth law's mechanism proved, and the image recursion

**2026-08-24. Analytical.** Executing "prove the depth law in general, then the image half". The
general descent identity below gives **both** halves simultaneously and specialises to every
previously-proved case. The depth law's *mechanism* is proved; its general *bound* reduces to one
named quantity (the `𝔮`-valuations of the odd symmetric functions of a pair-free set) — which is the
chain's long-standing K1, now reached from the census side with its role made precise.

---

## 1. The general descent identity `[P]`

Level `b = 0`: `T = 𝒫 ⊔ U_0` (full sibling pairs, half-used points), `u := |U_0|` (even, since `m`
is), `T_1 := π𝒫` the folded pair part, `p_1 = |T_1| = (m−u)/2`. Write
`D_{U_0}(X) = A(X²) + X·B(X²)`, `ε_i := e_i(U_0)`, so `deg A = u/2`, `deg B = u/2 − 1 =: L`.

The condition sits at `[X^{m−j}]V_T` and the certificate at `[X^{m−j−1}]V_T`; both descend to the
*same* index of a product with `V_{T_1}`. Collecting coefficients (`j_1 := (j−1)/2`):

> ### `e_j(T)\ \ =\ (−1)^{j+j_1+1}\, Σ_{i=0}^{L}\ (−1)^i\,ε_{2i+1}(U_0)\,e_{j_1−i}(T_1)`
> ### `e_{j+1}(T) =\ (−1)^{j+j_1}\ \ \, Σ_{i=0}^{L+1} (−1)^i\,ε_{2i}(U_0)\,e_{j_1+1−i}(T_1)`

`[M]` verified exactly, **2,824 `(T, j)` pairs at `n = 16` and `n = 32`**, every sign pinned (a first
draft had the certificate's global sign wrong; it failed 1805/1805 and was corrected).

So the condition is the vanishing of the first line. Two windows on the **same** level-1
configuration, of lengths `L+1` and `L+2`, weighted by the
**odd** and **even** symmetric functions of the half-used set respectively (B62's parity separation,
now with every index pinned). The certificate's window is the condition's, extended by one at the
top — which is exactly why *MCA at gap `a` is the list problem at gap `a−1`*.

**Specialisations, all previously proved, all recovered:**
- `u = 2` (`L = 0`): condition `ε_1e_{j_1}(T_1) = 0`, and `ε_1 ≠ 0`, so `e_{j_1}(T_1) = 0`;
  certificate `= ±e_{j_1+1}(T_1) ± ε_2e_{j_1}(T_1) = ±e_{j_1+1}(T_1)`. **B63 exactly** — the stratum
  is the whole problem one level down.
- `u = 4` (`L = 1`): condition `ε_1e_{j_1} + ε_3e_{j_1−1} = 0` — **B68/B70's `t = 2` case**.
- `ε_0 = 1` always, so the certificate's leading term is always the level-down certificate.

## 2. The depth law's mechanism, proved `[P]`

**Why the descent is forced exactly `τ(j)` times.** At an **odd** readout index the condition reads
the odd polyphase half `B`; at an **even** index, the even half `A`. Mod `𝔮` every root of unity is
`1`, so `D_{U_0} ≡ (X+1)^u` and

> `B ≡ Σ_{i \text{ odd}} C(u,i)y^{(i−1)/2} \pmod 𝔮`.

For `u` **even**, Kummer says `C(u, \text{odd})` is always even (an odd number is never a submask of
an even one), hence

> ### `B ≡ 0 \pmod 𝔮` — **the odd readout is digitally blind.**

whereas `A ≡ Σ_i C(u,2i)y^i ≢ 0`. So: *while the index is odd, the first digit carries no
information and one must descend; the index halves as `j ↦ (j−1)/2`, i.e. one trailing 1 is
stripped; the first even index arrives after exactly `τ(j)` steps, and there Lucas has something to
bite on.* This is the mechanism behind R476's iteration count, and it is proved.

**A general kill, all `n`, all `u`** `[P]`: if `j_1 = 0` the condition's sum collapses to its `i=0`
term (`e_{−i} = 0` for `i ≥ 1`), giving `±ε_1(U_0)·e_0(T_1) = ±ε_1(U_0) = 0` — impossible, since a
vanishing sum of roots of unity on `μ_{2^ν}` needs an antipodal pair and `U_0` has none.

> ### `j = 1` ⟹ **every** stratum with `u ≥ 2` is empty, at every length.

(Measured `0` at `n = 16, 32` for all `t ≥ 1`, ✓.)

## 3. What the general bound needs, exactly `[O — this is K1]`

For general `u`, apply the ultrametric principle to §1's condition: **a vanishing sum has its
minimum valuation attained at least twice.** Suppose `C(p_1, j_1)` is odd, so `v(e_{j_1}(T_1)) = 0`
and the `i=0` term has valuation `v(ε_1)`. The stratum is then empty **unless**

> `v(ε_1(U_0)) ≥ v(ε_{2i+1}(U_0)) + v(e_{j_1−i}(T_1))` for some `i ≥ 1`.

So the whole general depth law turns on **the `𝔮`-valuation profile `\{v(ε_{2i+1}(U_0))\}` of a
pair-free set**. Two facts are already in hand and they explain why the small cases behaved
differently:

- self-inversivity gives `v(ε_{u−r}) = v(ε_r)`, so the profile is **palindromic** — at `u = 4` this
  forces `v(ε_3) = v(ε_1)`, the two terms tie, and no contradiction arises from valuations alone
  (which is precisely why `u = 4` needed B70's ideal argument rather than a strict inequality);
- at `u = 2` there is only one term, so the tie is impossible and the kill is immediate.

> ### The residue is a *self-contained* question about one small object: **the 𝔮-valuations of the odd elementary symmetric functions of a set of `u` roots of unity containing no antipodal pair.** No configuration, no pencil, no length — `u` numbers.

This is the chain's K1 ("kernel = symmetries" / Prouhet rigidity), reached from the census side and
with its role now exact: *K1 is the only input the general depth law is missing.*

## 4. The image half `[P]`

§1's certificate line is already the image recursion. Writing `c_1 := ±e_{j_1+1}(T_1)` for the
**level-down certificate**:

> ### `\text{cert}(T) = c_1 + Σ_{i≥1}(±)ε_{2i}(U_0)·e_{j_1+1−i}(T_1)`

and the indices `j_1+1−i` for `i ≥ 1` run over `j_1, j_1−1, …` — **exactly the window the condition
constrains.** Hence:

- **`u = 2`:** the correction is `±ε_2e_{j_1}(T_1)`, and the condition kills `e_{j_1}(T_1)`. So
  `\text{Bad}_j^{(u=2)} = \text{Bad}` one level down, *as a set* — B63/R470's measured set identity,
  now with the mechanism visible: the correction is supported precisely where the condition vanishes.
- **general `u`:** `\text{Bad}^{(u)} ⊆ \{c_1 + ⟨\text{even }ε(U_0),\ w⟩\}` where `w` is the
  constrained window. So

> ### `|\text{Bad}^{(u)}| ≤ |\text{Bad}(\text{level }1)| · \max_w \#\{⟨\text{even }ε(U_0), w⟩\}`

— the census is the level-down census times **the number of values one bilinear form takes on the
constrained window**. That is "the cost of one pole" (R473) in closed form, and it is the *only*
factor between the levels.

**Consistency:** at `u = 2` the second factor is 1 and the recursion is exact (measured `36` at
`n = 32` = `|Bad|` at `n = 16`, as sets ✓). At `u = 4` the second factor is what separates `299,648`
from the level-down count.

## 5. Status

| item | status |
|---|---|
| general descent identity, both halves (§1) | **proved** |
| why exactly `τ(j)` descents are forced (§2) | **proved** |
| `j = 1`: all strata `u ≥ 2` empty, every length (§2) | **proved** |
| depth law at `u = 2, 4` (B68, B70) | **proved** |
| depth law, general `u` | reduces to **K1** — the valuation profile of `ε_{\text{odd}}(U_0)` (§3) |
| image recursion, exact form (§4) | **proved** |
| image bound | one bilinear form on the constrained window (§4) |

**Both halves are now the same two objects**: the odd `ε`'s against the constrained window (the
condition), and the even `ε`'s against the same window (the certificate). The depth law needs the
odd profile's valuations; the image needs the even profile's value set.

## Fences

§1, §2 and §4 are proofs; §1 is verified by specialisation against three previously validated cases
and against the exhaustive `n = 16, 32` data. §3 is a **reduction, not a proof** — the general depth
law is not established here, and the object it reduces to (K1) has been open in this program since
R431. **The prize is not proved.**
