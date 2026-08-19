# THE PRIZE — ROUND 391 (analytic; the CA rung over ℂ, as instructed): **expanded on the complex domain, the window sums of codewords disappear by Cauchy's theorem — the syndrome is the residue at infinity, i.e. the residue at the origin of the inverted plane: words vanish in the sum exactly when they carry no mass at the origin of gravity; the certificate of a dust line is a period integral, its rotation-orbit sums vanish identically, and complex conjugation pairs the strays — conjugate strays carry inverse zero sets, so the census may be halved by the pairing and its fixed points are forced onto the reflection-symmetric classes, where the two-gravity-lines mechanism (377-B′) already forces middle vanishing** — **(391-A, the disappearance identity, proved)** for every codeword `c` (`\deg c < κ`) and every window `|S| = s ≥ κ + 2`: `\;\sum_{t∈S} \dfrac{c(t)}{V_S'(t)} = 0\;` — this is literally the discrete Cauchy theorem: the sum is `\tfrac1{2πi}\oint c(z)/V_S(z)\,dz` over a growing contour, and the integrand decays like `z^{\deg c - s} = O(z^{-2})`, so the contour at infinity is empty and the finite residues cancel; at `\deg = s-1` the same contour picks exactly the top coefficient — the syndrome — so **the certificate is the residue at infinity**, equivalently (invert `z \mapsto 1/ζ`) **the residue at the origin of the inverted configuration**: a word disappears in every window sum iff its spectrum sits in the band iff, after inversion, it is regular at the origin of gravity; **(391-B, orbit sums vanish, complexified)** the certificate of the dust line is the period `\;γ(S) = -\oint \hat u/V_S \big/ \oint \hat v/V_S\;`, and rotating the window rotates the contour: the weight-`w` equivariance makes every orbit sum of certificates vanish (`\sum_r ζ^{-rw}γ(ζ^rS)\cdot(\text{unit weights}) = 0` for `n ∤ w`) — first moments of the strays carry nothing, over ℂ as over `𝔽_p`; **(391-C, the gravity pairing of strays, proved)** complex conjugation is the Galois element `ζ \mapsto ζ^{-1}`: it maps codewords to codewords, dust to dust (`T_0 \mapsto T_0^{-1}`), strays of `(u,v)` to strays of `(u^c, v^c)`, and **inverts every zero set on the circle** — so strays come in conjugate pairs with mirrored anatomy, any census may quotient by the pairing, and the self-paired strays have **inversion-symmetric zero sets**: exactly the reflection classes where 377-B′'s two gravity lines meet only at the origin and force the middle to vanish; **(391-D, honesty)** what disappears is every *sum* — the window sums (Cauchy), the orbit sums (equivariance), the conjugate-antisymmetric part (pairing); what remains is what always remains: the pointwise census of the symmetric classes, now provably conjugation-organized

**2026-08-19.** Analytic; no computation. Executes the instruction: work at the CA rung,
expand over ℂ, sum, and watch the origin of gravity. Sources: the paper's interpolant lemma
and rung-1 dictionary, 377 (orbit sums, half-line, two gravity lines), 390.

---

## 1. 391-A — the disappearance identity: Cauchy at the CA rung [proved]

For `|S| = s` and any polynomial `f` with `\deg f ≤ s - 2`:

> `\;\sum_{t ∈ S} \frac{f(t)}{V_S'(t)} \;=\; \frac{1}{2πi}\oint_{|z| = R} \frac{f(z)}{V_S(z)}\,dz
>  \;\xrightarrow[R→∞]{}\; 0,`

since the integrand is `O(z^{\deg f - s}) = O(z^{-2})`. Codewords (`\deg < κ ≤ s-2`) therefore
**disappear in every window sum** — the mutual annihilation that makes the syndrome
well-defined is the emptiness of the contour at infinity. At `\deg f = s-1` the contour
survives and picks the leading coefficient: `\;Λ_w(S) = -\mathrm{Res}_{∞}\,\hat w/V_S\;` — and
under `z \mapsto 1/ζ`, `\mathrm{Res}_∞` becomes a residue **at the origin**:

> ### a word's certificate is its residue at the origin of gravity of the inverted plane; it vanishes for exactly the words regular there — the band. "Sum them and they disappear based on the origin" is Cauchy's theorem, verbatim, at the CA rung.

(The rung-1 dictionary is this identity's coefficient form: the residue pairs the out-of-band
spectrum against `e(T)`; the complex form adds the geometry — the certificate is a period.)

## 2. 391-B — orbit sums of strays vanish over ℂ [proved]

Rotating the window rotates the contour: `γ(ζ^r S) = ζ^{rw}γ(S)`-equivariance
(the paper's eigenword remark) gives, for `n ∤ w`,
`\;\sum_{r=0}^{n-1} ζ^{-r w'}\,γ(ζ^r S) = 0\;` unless `w' ≡ w`, and the unweighted orbit sum
vanishes outright. Every first moment of the stray data — over ℂ, hence over every reduction —
is zero: the census lives at pair correlations, as it always has (INSIGHT 25, now with the
contour proof).

## 3. 391-C — the gravity pairing [proved]

Complex conjugation restricted to `ℚ(ζ_{256})` is the Galois automorphism `ζ \mapsto ζ^{-1}`.
It preserves degrees (maps `RS_κ` to itself coefficient-wise), sends the dust pair `(u,v)` to
the dust pair `(u^c, v^c)` supported on `T_0^{-1}`, carries witnesses to witnesses, and sends
each stray codeword `c` to a stray `c^{\,c}` of the conjugate line whose **on-circle zero set is
the inverse set** `Z^{-1}`. Consequences:

* strays come in conjugate pairs with mirrored fold anatomy (390-D's pairs/singles exchange
  consistently: inversion preserves the pair structure of `μ_{256}`);
* every stray census may be computed on the quotient by the pairing;
* the fixed classes are the strays with **inversion-symmetric data** — the reflection classes,
  where the corpus's two-gravity-lines mechanism (377-B′) applies: reflection symmetry puts
  every coefficient on its own phase line, conjugation puts the middle on another, and distinct
  lines meet only at the origin.

> ### The structured exceptions are not merely what remains — they are *forced* to organize under the gravity pairing: paired, or reflection-symmetric with the middle coefficients pinned to the origin. Whatever finally counts them may assume this symmetry for free.

## 4. 391-D — the honest ledger of this round

Proved and new-in-form: the certificate as a residue at the (inverted) origin; the
disappearance of codewords in window sums as Cauchy's theorem; the complexified orbit-sum
vanishing; the conjugation pairing of strays with symmetric fixed classes. Untouched: the
pointwise census of the symmetric classes — every sum vanishes, and the prize's residue was
never a sum. The gain is structural: the dust-adjacency count of 390-E may now be taken (i) on
the conjugation quotient, (ii) with the fixed locus confined to reflection-symmetric zero
data, where the middle-vanishing machinery is already exact.

## Fences

391-A/B are exact and elementary (residue calculus on rational functions; no analysis beyond
`O(z^{-2})` decay); they re-derive known coefficient identities and add the geometric reading —
no census is bounded by them, as 391-D states. 391-C's pairing is Galois-theoretic and exact;
"forced onto reflection classes" applies to the *fixed points* of the pairing, and the paired
part is halved, not removed. No experiments run.

**The prize is not proved.** But the CA rung over ℂ behaves exactly as instructed: everything
summable disappears at the origin of gravity — the window sums by Cauchy, the orbit sums by
equivariance, the antisymmetric strays by pairing — and what is left standing is the smallest
symmetric core the campaign has yet isolated.
