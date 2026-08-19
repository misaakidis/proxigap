# THE PRIZE — ROUND 376 (analytic; the fold as FFT): **yes — the fold is the radix-2 NTT butterfly, the addresses are the Fourier spectrum of the indicator, the tower computes them as a linear cellular automaton on the butterfly graph, and the whole challenge landscape is the uncertainty principle on `ℤ/2^k`: the cells are the Donoho–Stark extremizers, the ladder is the census at equality, the sporadics are the near-extremizers, and the safety lemma is a quantitative-stability statement** — **(376-A, proved)** the address coordinates are literally the spectrum: `\;p_r(S) = \sum_{t∈S} t^r = \widehat{\mathbf 1}_S(r)\;` — the number-theoretic transform (NTT) of the indicator of `S` over `μ_n ≅ ℤ/n` — and Newton's triangular change of basis converts `(p_r)` to `(e_r)` (divisions by integers `≤ a ≪ p`); the syndrome of a word on `S` is a **band** of this spectrum; **(376-B, assembled)** the fold tree **is** the radix-2 FFT/NTT circuit: the local rule is the butterfly `\;(a, b) \mapsto (a + ωb,\ a - ωb)`, a **linear cellular automaton** on the butterfly graph `B_k` — this answers R346's question "which automaton is our program": not Pascal's rule but the twiddled butterfly, whose carry structure is 371-B's cocycle and whose bit-reversed output order is exactly the non-equivariant section of 371-E; unique lift (375-A) = invertibility of each butterfly stage; **(376-C, the conventional home)** RS codewords are the **band-limited signals** on `μ_n` (spectrum in `\{0,…,κ-1\}`), agreement on `S` is **sampling**, and the challenge families are level sets of prescribed spectral bands; Donoho–Stark gives `\;|\mathrm{supp}\,f|\cdot|\mathrm{supp}\,\widehat f| ≥ n\;` with **equality exactly at modulated translates of subgroup indicators — the cells**: on a two-power domain the extremizer set is the tree itself, so **the availability ladder is the uncertainty principle's equality census, the sporadics are its near-extremizers, and the safety lemma is a quantitative-stability question for the uncertainty principle on `ℤ/2^k` in prescribed bands**; the contrast with Tao's prime-order strengthening (`|\mathrm{supp} f| + |\mathrm{supp}\widehat f| ≥ p+1`, no subgroups) locates *why* smooth domains are the hard case: **smoothness — prized by the FFT for efficiency — is precisely maximal saturation of the uncertainty principle**; **(376-D, the equidistribution answer)** the fold does **not** randomize — it is linear and deterministic; what is true is (i) *exact orbit equidistribution*: rotation acts on frequency `r` by the full orbit `μ_{n/\gcd(r,n)}` (H2/J5's mechanism — the two proved exact statements), and (ii) *heuristic value equidistribution*: a generic set's spectral coordinate is uniform-like in `𝔽_p`, which is exactly the `\binom ns/p` background heuristic — the randomness lives in the input set; the transform merely diagonalizes, and the challenge is pricing the sets exempted from (ii) by the symmetry in (i)

**2026-08-19.** Analytic; no computation. Answers the user's framing question and gives the
program its conventional harmonic-analysis home. Sources: R334 (addresses), R346 (which CA),
R366 (tree), 371-B/E (carry, section), 375-A (unique lift), paper §§10–11; Donoho–Stark 1989,
Tao 2005 (cyclic prime) — as anchors, to be literature-checked before citing in the paper.

---

## 1. 376-A — the addresses are the spectrum [proved]

Identify `μ_n ≅ ℤ/n` and take the characters `χ_r(t) = t^r` with values in `𝔽_p` (the NTT). Then

> `\;p_r(S) \;=\; \sum_{t∈S} t^r \;=\; \widehat{\mathbf 1}_S(r)\;` — **the address vector of R334 is the Fourier transform of the indicator.**

Newton's identities convert `(p_1,…,p_a)` to `(e_1,…,e_a)` triangularly, with divisions only by
`2,…,a` (invertible; `a ≪ p`). Consequently: the vanishing family at rung `a` is the **band-stop
condition** `\widehat{\mathbf 1}_S \equiv 0` on frequencies `1,…,a-1` (in the `e`-basis); the MCA
challenge reads the next spectral coordinate; the crystal (`S = -S`) is exactly the class with
**no odd spectrum** (`p_{\text{odd}}(S) = 0` termwise); cell-closure at height `h` is spectral
support in `2^h ℤ/n` — invariance under the subgroup, by the standard annihilator computation —
which is Proposition~availability said in Fourier.

## 2. 376-B — the tower is the FFT circuit; the automaton named [assembled]

The decimation step `f(x) = f_e(x^2) + x f_o(x^2)` and its inverse
`(a, b) \mapsto (a + ωb,\ a - ωb)` are one stage of the radix-2 FFT/NTT; iterating down the
tower runs the full transform. Three identifications, each already proved, now under one name:

| object | FFT name |
|---|---|
| the fold tree, cells | the **butterfly graph** `B_k` (the FFT circuit); columns = levels |
| the local rule `(a,b) \mapsto (a+ωb, a-ωb)` | the butterfly — a **linear cellular automaton** on `B_k`; R346's answer (not Pascal: the twiddled butterfly, over `𝔽_p` not `𝔽_2`) |
| 371-B's carry cocycle | the twiddle-exponent bookkeeping of binary addition in the circuit |
| 371-E's non-equivariant section (address top bit) | the **bit-reversal permutation** of FFT output order |
| 375-A's unique lift / no Merkle collisions | invertibility of every butterfly stage (`2, ω ∈ 𝔽_p^\times`) |

FRI folds the *word* through this circuit; the tower folds the *set*; both are the same
butterfly run on different inputs — which is why the rung, the FRI round count, and the closure
height were always the same integer.

## 3. 376-C — the uncertainty principle is the landscape [the conventional home]

RS codewords are the **band-limited signals**: spectra supported in `\{0,…,κ-1\}`. Agreement on
`S` is **sampling on `S`**; the list challenge asks how many band-limited signals can fit `s`
samples; the MCA challenge reads one out-of-band coefficient where the others vanish. The
governing classical fact is Donoho–Stark:

> `\;|\mathrm{supp}\,f|\cdot|\mathrm{supp}\,\widehat f\,| \;\ge\; n`, with equality **iff** `f` is a modulated translate of a subgroup indicator.

On `ℤ/2^k` the subgroups are the tower: **the extremizer set is exactly the set of cells.** So:

* the availability ladder = the census of the *equality case*, filtered by the prescribed band;
* the sporadic families = the *near-extremizers* in the prescribed band;
* the safety lemma (the per-stratum image bound of R373–375) = a **quantitative stability
  statement**: how much mass, measured in the challenge's image, can sit near Donoho–Stark
  equality without being a cell configuration;
* Tao's prime-order strengthening (`|\mathrm{supp} f|+|\mathrm{supp}\widehat f| \ge p+1`) shows the
  other extreme: no subgroups, no extremizers, thin lists. **Smoothness is maximal saturation
  of the uncertainty principle** — the same property the FFT prizes for speed is the property
  that makes the capacity question hard, and the paper's title quantity is precisely the census
  of that saturation.

*(Outward step, flagged: quantitative/stability versions of Donoho–Stark on finite abelian
2-groups are the natural literature to check before the instantiation cites anything; nothing
is claimed from that literature here.)*

## 4. 376-D — "random/equidistribute?": the honest split

The fold is linear and deterministic — it randomizes nothing. The two true statements:

1. **Exact, proved** (the paper's §11): rotation acts on frequency `r` through the full orbit
   `μ_{n/\gcd(r,n)}` — orbit equidistribution of images (H2) and exact fibre equidistribution
   for coprime weights (J5). This is equidistribution *along symmetry orbits*, and it is
   char-free.
2. **Heuristic only**: value equidistribution of a generic set's spectral coordinate in `𝔽_p`
   — the `\binom ns/p` background. The challenge families are exactly the sets *exempted* from
   this heuristic by the symmetry of item 1; pricing the exemptions is the whole safety side.

So the right sentence is: *the randomness lives in the input set; the FFT merely diagonalizes;
the prize prices the failure of value equidistribution at the spectrum's symmetry locus.*

## 5. Status

```
376-A  PROVED: addresses = NTT of the indicator; families = band-stop level sets; crystal =
       no-odd-spectrum class; cell-closure = subgroup-supported spectrum.
376-B  ASSEMBLED: tower = radix-2 butterfly circuit; the program's automaton = the twiddled
       butterfly (R346 answered); carry = twiddle bookkeeping; bit reversal = 371-E's section;
       unique lift = stage invertibility.
376-C  FRAME: DS uncertainty with equality = the cells; ladder = equality census; sporadics =
       near-extremizers; safety lemma = quantitative DS stability in prescribed bands;
       smooth = maximally saturated. Literature check flagged, not performed.
376-D  the fold does not randomize; exact orbit equidistribution vs heuristic value
       equidistribution split; the prize prices the exemptions.
OPEN   unchanged: the per-stratum image bound (now: DS stability in image form) + the w~64
       shell; T3/T4/T5, K5, kernel certificate.
```

## Fences

376-A/B are identifications of proved objects with standard ones; no new mathematics beyond
the (elementary) annihilator computation implicit in the availability proposition. 376-C's
Donoho–Stark statement and its equality case are classical for finite abelian groups; the
*stability* literature is named as the outward step and not cited as containing what we need —
whether it does is unknown to this round. The signal-processing reading does not weaken any
fence: the safety lemma is renamed, not advanced. 376-D's item 2 remains a heuristic and is
labelled as such. No experiments were run.

**The prize is not proved.** But the program now has its shortest description yet: run the FFT
on indicator functions; the code is a band; the cells saturate the uncertainty principle; the
prize is the exact price of near-saturation, and it is still unpaid on two counters — one
combinatorial image bound and one shell of one lattice.
