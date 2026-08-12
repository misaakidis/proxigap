# The two-place route closes negative — and the one exact thing it yields lands on a set of density 2⁻¹⁰⁰

*The "condition on the mod-3 fibre" version is structurally vacuous: the transversal is a
**bijection**, so the mod-3 class of `v` is `v`. The coarsened version yields one exact new
theorem — the residue degree amplifies the sparsity floor by a factor `3^{2/g}`, which at
the prize is exactly `3`, floor `48` instead of `16` — on a class of density `2^{−100.4}`.
And the striking apparent skew (four primes with **all** accidents in one mod-3 class)
is orbit granularity: 40 orbits, `19` vs `21`, `z = −0.32`.*

Script: `experiments/two_place.py`. Data: `notes/data_two_place.txt`.

---

## 1. The fibre version is vacuous, and Theorem 179 says why **[P]**

`ACC.TRANSVERSAL` proves `v ↦ v mod 3` is a **bijection** `cube ∪ {0} → 𝒪/3𝒪`. So:

> **Conditioning on the mod-3 class of `v` is conditioning on `v`.** The fibres are
> singletons; there is no "two-place fibre" to be equidistributed over.

I priced this route last round as *"the only item that could move a bound."* That pricing
was wrong, and wrong for a reason visible in the very theorem that motivated it — a
complete transversal carries no information beyond the point. Any non-vacuous version must
**coarsen**, and the only free coarse invariant of the norm is `𝒩(v) mod 3` (computable
from the component norms in `𝒪/3𝒪` without touching the integer `𝒩`).

## 2. Theorem 180 — residue-degree amplification of the floor **[P + M]**

`3` is unramified; with `f = ord_u(3)` and `g = m/f`, the primes above `3` have residue
degree `f`, so `Norm(𝔭₃) = 3^f`. Hence:

> **`3 | 𝒩(v) ⟹ 3^f | 𝒩(v)`.** Divisibility by `3` is never partial — it arrives in one
> block of size `f`.

Confirmed exactly at `m=8` (`f = 4`): all **160** class-0 vectors have `v₃(𝒩) = 4`
*precisely*, `min|𝒩| = 81 = 3⁴`, `max = 162`. Not one violation.

An accident in this class needs `3^f·p | 𝒩`, so with the sparsity floor `𝒩 ≤ w^{m/2}`:

> **`w ≥ (3^f·p)^{2/m} = 3^{2/g}·p^{2/m}`** — the ordinary floor, amplified by `3^{2/g}`.

At the prize `ord₂₅₆(3) = 64`, so `g = 2` and the amplification is `3^{2/2} = 3` **exactly**:
a 3-divisible accident needs `w ≥ 48`, against the ordinary `16`.

**And it is free and useless.** `ACC.MASSGAP.DEAD` records that the theta bound closes iff
the effective weight scale reaches `58`. Forty-eight is close — and irrelevant, because the
class it applies to has density `≈ 2·3^{−64} = 2^{−100.4}` in the cube. The expected number
of accidents in it at the prize is `≈ 2^{−100.4}·3^m/p = 2^{−149.7}`. **The theorem raises
the floor by a factor 3 exactly where there was already nothing.**

It also sharpens the cutoff. Class-0 accidents need `3^f p ≤ w^{m/2}`, so at `m=8` they are
impossible for `p > 4096/81 = 50.6` — the only splitting prime below that is `17`, and it
has none. **Observed: class 0 is empty for all 11 splitting primes.** (My pre-registered
cutoff `p > 1365` was correct but a factor `3^{f−1} = 27` too weak; the residue degree is
what does the work.)

## 3. The striking skew is orbit granularity **[M — the null that had to be run]**

The per-prime table looks like a strong two-place correlation:

| `p` | accidents | class 0 / 1 / 2 |
|---|---|---|
| 193 | 256 | 0 / **256** / 0 |
| 241 | 128 | 0 / **128** / 0 |
| 401 | 128 | 0 / 0 / **128** |
| 577 | 128 | 0 / 0 / **128** |

Four primes with *every* accident in a single class; aggregate `46.05% / 53.95%` against an
ambient `48.78% / 48.78%`; vector-level `χ² = 118.9` per prime against a null mean of `2.0`.
On its face, a large effect.

**It is not.** `𝒩` is a `G`-invariant (`ACC.ACCIDENTAL.DEGEN`), so `𝒩 mod 3` is **constant on
`G`-orbits**, and the accident set for each `p` is a union of orbits. The unit of
independence is the orbit, not the vector:

| | |
|---|---|
| total orbits across all splitting primes | **40** (sizes 128, and 64 for four of them) |
| class 1 / class 2 | **19 / 21** |
| binomial(40, ½) | expect `20.0 ± 3.2` |
| **z** | **−0.32 → NO SIGNAL** |

And the vector-level `χ²` divided by the orbit size, `118.9 / 128 = 0.93`, sits **below** the
null mean `2.0`. The entire apparent effect is that each prime contributes one or two
orbits, and an orbit is one draw.

This is `ACC.RATE.ORBIT` — the per-orbit vs per-vector distinction — mattering for the
**seventh** time in this program, and the third time this session. It is now the single most
reliable source of false signal in the corpus, and it should be the first check on any
statistic computed over cube vectors.

## 4. Verdict

> **The two-place route closes NEGATIVE.** The mod-3 and mod-`p` structures interact
> **only through the size of `𝒩`** — i.e. only through the ledger (`ACC.LEDGER.PRIME`) and
> the sparsity floor (`ACC.FLOOR.SPARSITY`). There is no independent two-place constraint.

The mechanism is worth stating as its own sentence, because it explains the whole family:
`𝒩(v)` is a single integer, and both places see only *its divisibility*. Coprime divisibility
conditions on one integer are independent by CRT; the only coupling is that they compete for
the same magnitude budget `𝒩 ≤ w^{m/2}`. **That competition is the ledger, and the ledger was
already banked.**

## 5. Standing

**BIT-GAIN 0.0000** on the wall.

**Proved [P]:** the vacuity of the fibre version (a complete transversal is a bijection);
Thm 180 (`3 | 𝒩 ⟹ 3^f | 𝒩`; the floor amplification `w ≥ 3^{2/g}p^{2/m}`, equal to `3×` at
the prize; the sharpened impossibility cutoff `3^f p ≤ w^{m/2}`).

**Measured [M]:** all 160 class-0 vectors at `m=8` have `v₃(𝒩) = 4` exactly, `min|𝒩| = 81`;
class 0 empty for all 11 splitting primes; the orbit decomposition (40 orbits, 19/21,
`z = −0.32`), and the vector-level `χ²` collapsing from `118.9` to `0.93` on division by
orbit size.

**Closed:** the two-place equidistribution route, and with it my own pricing of it as the
best remaining lever.

**Not claimed:** that Thm 180 helps (it does not — it is exact and lands on density
`2^{−100.4}`); that the `m=8` orbit statistics extrapolate (40 orbits is a small sample, and
it is used here only to *destroy* a signal, which is the direction small samples can support).

**Method note.** Two habits paid, both learned the hard way earlier in this session.
Pre-registering the predictions before running meant the too-weak cutoff was visible as an
under-shoot rather than dressed up as a success. And asking "what is the unit of
independence?" before believing a `χ²` of 118.9 turned a spectacular-looking correlation
into `z = −0.32`. The route is dead, the one theorem it produced is exact and worthless, and
both of those are better outcomes than a plausible number left uninterrogated.
