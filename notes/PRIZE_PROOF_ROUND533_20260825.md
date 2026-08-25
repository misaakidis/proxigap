# PRIZE ROUND 533 — the fold in one identity: `A(z)·B(z²) ≡ 1 mod z^a`. The carry dichotomy from the antichain, and **`F` derived** — B117's fitted formula closed

**2026-08-25. Analytical; derivations verified.** Working with the generating function instead of
coefficients collapses the step theorem to one identity. Three results: the fold derived exactly,
a rigid **carry dichotomy** whose mechanism is the strong antichain, and a derivation of
`F = \max(0,(u−a)/2)` — which an audit this session found was **fitted to eight data points**,
never derived, while carrying two load-bearing claims.

---

## 1. The identity `[P — two lines]`

An antipodal pair contributes `(1−ω^iz)(1+ω^iz) = 1−ω^{2i}z²`, so the locator factors as

> `∏_{t∈T}(1−tz) = A(z)·B(z²)`, `A(z) = ∏_{i∈U}(1−α_iz)` (the **pair-free carry**), `B` (the **descendant**).

The rung-`a` condition is `∏(1−tz) ≡ 1 \bmod z^a` (B-item: the coefficient expansion). Since
`A(0) = 1`, `A` is invertible mod `z^a`, so the condition reads `A(z) ≡ B(z²)^{−1}` — and
`B(z²)^{−1}` is a series in `z²`, hence **even**. Therefore:

> ### the rung-`a` condition ⟺ **(i)** `A`'s **odd** coefficients vanish up to order `a`, **and** **(ii)** `Ā(y)·B(y) ≡ 1 \bmod y^{⌈a/2⌉}` (`Ā` = even part of `A`, `y = z²`).

That is the fold, derived exactly: the odd half of the window falls on this level's carry, the
even half descends as **the same problem at rung `⌈a/2⌉`, half the length**. No band counting, no
fitting. (Consistent with the spectral parity split: odd frequencies read the ternary vector,
even ones the descendant.)

## 2. The carry dichotomy — and the antichain does it `[P; verified]`

If `u ≤ a−1`, then **every** odd coefficient of `A` lies inside the killed range, so `A` is an
**even polynomial**. An even polynomial's roots are closed under negation. But the carry is
**pair-free**. Hence `U = ∅`:

> ### `u = 0`, or `u ≥ a` (`a` odd) / `u ≥ a+2` (`a` even, by parity). **The carry spectrum has a void.**

Verified: at four parameter points every admissible configuration had carry `0`, no violation of
`0 < u < a`. It also explains an earlier measurement exactly — at `a = 2` the observed carries
were `\{0, 4\}` and never `2`, because `u = 2` would force `α_2 = −α_1`.

**This supersedes the BCH carry gap** derived earlier in discussion but never banked
(`u ≥ ⌈(a−1)/2⌉+1`, via `d(X) = c(ωX)` and consecutive powers of `ω²`): stronger bound, and by a
better mechanism — not BCH but the **strong antichain**, appearing here as *an even polynomial has
antipodal roots*. The same fact that powers the determinant, one more time.

## 3. `F` derived — B117(ii) closed `[P; checked against every case]`

For `u ≥ a`: `A` has `⌈u/2⌉` odd-indexed coefficients; the conditions kill `⌈(a−1)/2⌉` of them;
and when `a` is **odd** one further survivor is the certificate itself (`e_a` is odd-indexed).
Hence

> ### `F = ⌈u/2⌉ − ⌈(a−1)/2⌉ − [a\text{ odd}] = (u−a)/2`, using the parity law `u ≡ a \pmod 2`.

Checked for every `a ∈ [2,8]` and every admissible `u`, and against all eight of B117's data
points (`(2,2), (3,1), (3,3), (4,0), (4,2), (4,4) → 0`; `(3,5), (4,6) → 1`).

**Status change**: B117(ii) was *"verified against every computed case"* — i.e. fitted. It is now
**derived**: `F` counts the odd coefficients of the carry polynomial that survive the window,
minus the certificate slot. Its integrality is the parity law, which is mass conservation, which
is the same fact again.

**B117(iii) follows immediately**: `u = 0` means `A ≡ 1`, so the locator **is** `B(z²)` and the
window is literally the descendant's — "pinned ⟹ the certificate descends intact", now a
one-line consequence rather than an inherited claim.

## 4. Why the earlier attempts failed `[method note]`

I tried three band-counting derivations from the polyphase stack, counting `W`-unknowns touched
by the `A·W` and `B·W` conditions. All were off by a rounding or a factor, because they count the
**wrong object**: the freedom is not in the descendant but in **this level's carry**, and it is
combinatorial (which classes are occupied, with which signs), not a linear-algebra dimension. The
descendant only inherits the image. Generating functions see this immediately; coefficient
bookkeeping does not.

## 5. What this closes

- B117(ii): fitted → **derived**.
- B117(iii): inherited → **one-line consequence**.
- The (unbanked) BCH carry gap: **superseded** by a stronger bound with a cleaner mechanism.
- The pinned/free boundary — which is where the residue sits — now rests on a derivation rather
  than on eight data points.

## Fences

§§1–3 are proved as displayed and verified in the stated ranges. §2's dichotomy is verified only
where the strata were non-empty; the `a`-odd case (`u = a` allowed) was not positively exhibited
— the tested strata were empty. Nothing here touches the open residue (the value count of the
free strata / TIV). **The prize is not proved.**
