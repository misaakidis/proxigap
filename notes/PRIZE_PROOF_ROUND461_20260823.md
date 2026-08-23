# PRIZE ROUND 461 — a falsified prediction, and a fifth vacuity theorem: the certificate is a unit, so no depth bound can work

**2026-08-23. Analytical; one prediction falsified, one route closed.** Tried the abelian/Frobenius
"merge" mechanism on the moment form, predicted the certificate would gain 2-adic depth, and
**measured 0/504** — the prediction is wrong, and the chain's own digital theorem says why. The
resulting negative is worth more than the prediction would have been: it closes the metric/depth
route definitively.

---

## 1. What survives: the difference/sum form `[P]`

Grouping antipodal pairs in the moment form (R460), with `d_c := w_c − w_{c+h}` and
`s_c := w_c + w_{c+h}` (`w_c = e_{j−1}(T∖c)`):

> ### condition: `Σ_{c<h} x^c d_c = 0`  ·  certificate: `cert = −Σ_{c<h} x^{2c} s_c`

— because doubling addresses **merges** antipodal pairs (`x^{2(c+h)} = x^{2c}`). So **the condition
sees the antipodal *differences*, the certificate the antipodal *sums*** — the half-adder (R459)
again, now at the level of the weights: difference = sum bit, sum = carry bit. This identity is
correct and worth keeping.

## 2. The falsified step `[retracted]`

I inferred from §1 that mod 2 `cert ≡ (Σx^cd_c)² = 0`, hence `2 | cert`. **Wrong**: in
characteristic 2, `(Σ_c x^cd_c)² = Σ_c x^{2c}d_c²`, so the Frobenius step needs `d_c² ≡ d_c`, i.e.
weights reducing into `𝔽₂` — true for integer weights, false for the ring-valued
`w_c = e_{j−1}(T∖c)`. Measured at `n = 16`: **0/392 certificates divisible by 2 at `j = 3`**, and
0/56 at `j = 1, 5`.

## 3. The fifth vacuity theorem `[P]` — the certificate is a unit

The digital theorem (item 23) already decides this, and I should have applied it first:

> `cert = ±e_{j+1}(T) ≡ C(m, j+1) \pmod{𝔮}`, so **`v_𝔮(cert) = 0` whenever `C(m,j+1)` is odd.**

And at rate `1/2`, rung 2, that is *always* the case on the alive pencils: `m = 2^{k−1}−2` has bits
`{1,…,k−2}`; an alive `j` is odd (which is exactly why `C(m,j)` is even and the family survives),
so `j+1` is even with all bits inside `{1,…,k−2}`, whence `C(m,j+1)` is **odd** by Lucas. Measured:
depth 0 on every family member at every alive pencil tested.

> ### **No depth-based bound on the census can work.** The certificate carries *zero* `𝔮`-depth, so
> the product formula (which bounds how deep a bounded object can be) says nothing about it, and
> the archimedean/lattice-point route is likewise vacuous (item 15: the image is a thin structured
> set in a huge ball). The Newton polygon constrains **the conditions**, never the output.

This joins items 15–18 as a *fifth* method-restricting theorem, and it is the sharpest of them for
present purposes: it retires an entire family of attempts (depth, norm, volume, theta) in one line.

## 4. On convexity, honestly

- **Archimedean convexity is vacuous here** — Brunn–Minkowski/Minkowski-type counting compares a
  volume with a thin algebraic set; the gap is exponential in the wrong direction (measured in
  R453: the ball needed is `2^{15000}`-scale while the image is `2^{124}`).
- **Tropical convexity is the right notion** (valuations are convex/piecewise-linear; the Newton
  polygon is a convex hull) — and §3 says exactly where it applies: to the *conditions*
  (their vanishing forces polygon ties, items 21, 43), never to the certificate.
- **Abelian structure did contribute**: the merge in §1 is the Frobenius/fold acting on addresses,
  and that identity stands. What failed was importing Frobenius through ring-valued weights.

## 5. What remains, unchanged in substance

The open term is still R457's wide-stratum spread, and after §3 the admissible tools are
narrower and clearer: **structural/combinatorial only** — R460's two handles (induction on the
moment index `j`, where the weights obey the same relations one index down; the CA/transducer
reachable-state count per level), plus R459's untried boolean triple (Möbius/Reed–Muller,
compression/shifting, `sl₂`). Metric, depth and volume arguments are now excluded by theorem.

## Fences

§1 is proved; §2 is a retraction of my own inference, with the measurement that killed it; §3 is
proved (and follows from an item already in the chain — the lesson is to apply the digital theorem
*before* predicting depth). §4 is an assessment. **The prize is not proved.**
