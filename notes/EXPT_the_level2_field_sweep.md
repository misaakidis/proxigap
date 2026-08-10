# **THE LEVEL-2 MAX CONVERGES TO `7` AND STOPS THERE. The theorem's maximality claim survives.**
# At `u=16, k=8`, level-2 (agreement exactly `10`, weight exactly `6`): **`32 → 9 → 8 → 7 → 7`**
# at `q = 17, 97, 257, 769, 2081`, against the char-0 tower floor `C(8,3)/8 = 7`.
# **Exhaustive over ALL `532 392` 3-sparse classes at `q=97`; nothing beat `9`. At `q ≥ 769` the
# maximum is exactly `7` and the runner-up is `6`** — no class anywhere exceeds the lifted rung-`8`
# shell. **No refutation.**
# **The accident law is confirmed quantitatively**: excess over the floor `= 25, 2, 1, 0, 0` against
# mean accident `C(16,6)/(16q) = 29.44, 5.16, 1.95, 0.65, 0.24`. **Max/mean of the accident term:
# `0.85, 0.39, 0.51, 0, 0` — the maximum NEVER EXCEEDS THE MEAN at any field tested.**
# The `1`-sparse (two-consecutive-`σ`, monomial) family goes to **`0` for every `q ≥ 97`**, exactly
# as Theorem A's parity argument predicts, and the max is attained by the `2`-sparse family at
# every `q ≥ 257`.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic.*

## 1. The field sweep (items 1 and 3)

New scanner `experiments/level2_sweep.py`: for every `w`-subset `E` the condition `s ∈
\mathrm{span}(E)` is `K_Es = 0` with `K_E` a basis of the left null space, so the whole scan over
all `\binom{16}{6} = 8008` subsets is one matmul; `N_w → B_w` by triangular inversion.
**Validated against `fast_lam` on `300` syndromes at `q=17` (identical `B_0..B_6`) and reproduces
the banked `32`.**

| `q` | coverage of 3-sparse | 1-sparse (exh.) | 2-sparse (exh.) | 3-sparse | **MAX** | runner-up | **excess over `7`** | mean accident `C(16,6)/(16q)` | **max/mean** |
|---|---|---|---|---|---|---|---|---|---|
| `17` | **EXHAUSTIVE** `17 192` | `32` | `32` | `32` | **`32`** | `31` | `25` | `29.44` | `0.85` |
| `97` | **EXHAUSTIVE** `532 392` | **`0`** | `9` | `9` | **`9`** | `8` | `2` | `5.16` | `0.39` |
| `257` | `150k` random | **`0`** | `8` | `8` | **`8`** | `7` | `1` | `1.95` | `0.51` |
| `769` | `150k` random | **`0`** | **`7`** | **`7`** | **`7`** | `6` | **`0`** | `0.65` | `0` |
| `2081` | `150k` random | **`0`** | **`7`** | **`7`** | **`7`** | `6` | **`0`** | `0.24` | `0` |

`1`- and `2`-sparse are exhaustive at every `q` (`8` and `7224 / 21 560 / 58 296` classes).
`q = 65537` **not run**: `Ctx` tabulates `𝔽_q` as a `q × q` array (`4.3×10^9` entries), so it needs
the table-free field arithmetic I flagged earlier — a bounded change, not attempted here.

> ### The registered prediction holds.
> **The maximum converges to exactly `7` and stays there at `q = 769` and `2081`, with the
> runner-up at `6`.** Nothing in any family — exhaustively at `q ≤ 97`, and over `150k` random
> 3-sparse plus all `1`- and `2`-sparse above — exceeds the lifted rung-`8` shell count.
> **The theorem's claim to be the MAXIMUM, not merely the char-0 value, is not refuted.**

**Which family attains it.** At `q = 17` all three families reach `32` (accident-saturated). From
`q = 97` on the **`1`-sparse family is identically `0`** — Theorem A's parity argument, confirmed
at four fields — and the max is carried by the **`2`-sparse** family, with `3`-sparse tying but
never exceeding it. That is the `(∏,Σ)` shape: two pins, two syndrome windows.

## 2. The accident maximum (item 3, the number you asked for)

| `q` | max `−7` | mean `C(16,6)/(16q)` | **ratio max/mean** |
|---|---|---|---|
| `17` | `25` | `29.44` | **`0.849`** |
| `97` | `2` | `5.16` | **`0.388`** |
| `257` | `1` | `1.95` | **`0.513`** |
| `769` | `0` | `0.651` | **`0`** |
| `2081` | `0` | `0.241` | **`0`** |

> **The accident term's maximum over syndromes never exceeds its mean at any field measured — the
> ratio is `≤ 0.85` and falls.** Against your requirement of `≲ 2^{10}`, the measured record has
> `max/mean ≤ 1` across five fields spanning `q = 17` to `2081`. **This is evidence in the
> requested direction with `10` bits of margin, on a five-point base; it is not a bound, and the
> two zero rows carry no information about the ratio beyond "the accident is gone".**

Caveat stated plainly: the ratio is measured where the accident term is `O(1)–O(30)`, i.e. where a
single syndrome cannot be far above the mean simply because the mean is small. **The prize regime
has a mean of `C(u,a)/(u·q)` that is astronomically small, so this sweep tests the law's shape, not
its tail.**

## 3. Item 2 — `u = 32` — **not run**

The decisive `715` vs `151 880` test needs `q = 12289` or `65537`, both of which exceed what
`Ctx`'s `q × q` field tables can hold (`1.5×10^8` and `4.3×10^9` entries). The MITM machinery
itself only needs scalar `ADD`/`MUL`, so this is the same table-free change as above and is the
single highest-value item outstanding on my side. **Nothing is claimed at `u=32` this round.**

## 4. Standing

**BIT-GAIN 0.0000.** One registered prediction confirmed, one law measured quantitatively.

Owned: the **level-2 field sweep at `u=16`** — `32 → 9 → 8 → 7 → 7` at `q = 17, 97, 257, 769,
2081`, exhaustive over all `532 392` 3-sparse classes at `q = 97` and over all `1`- and `2`-sparse
classes at every field, converging to and stopping at the tower floor `C(8,3)/8 = 7` with
runner-up `6`; the confirmation that the **`1`-sparse family vanishes identically for `q ≥ 97`**;
and the **accident max/mean ratios `0.85, 0.39, 0.51, 0, 0`**, never exceeding `1`.

**Not claimed:** `q = 65537` at `u=16`, or anything at `u=32` (both blocked on table-free field
arithmetic); that `150k` random 3-sparse classes at `q ≥ 257` is exhaustive — it is a sample, and
the exhaustive rows are `q ≤ 97` only.
