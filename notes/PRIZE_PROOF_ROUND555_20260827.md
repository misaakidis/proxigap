# PRIZE ROUND 555 — the mechanisms of ODDS on the smooth domain: the odd sector is the **new part**, carried by a **theta line** (a square root of the tautological twist); the digit calculus is a mod-2 **(φ, Γ)-module**; and the TIV-free-prime proof, stated precisely

**2026-08-27. Exploration round on the odd symmetry — functor, eigenvalue, determinant, rotation,
isogeny — with the mathematician's toolbox named.** Four structural identifications, all verified
(scratchpad `r555_checks.py`), one proof schema, and the dictionary for the remembered framings
(residuals, kissing, crystal defects/glass, collisions, fold-program states).

---

## 1. The odd sector is the (−1)-isotypic part = the **new part** of each level `[P]`

The antipode `ι` acts on configurations; `e_j(−V) = (−1)^j e_j(V)`:

> ### **Odd `j` = the `ι`-odd isotypic sector; even `j` = the `ι`-even sector.** On a pure lift `U = δ^{−1}(V)`: `E_U(z) = E_V(z²)` — **all odd `e_j` vanish** (verified) and `e_{2j}(U) = ±e_j(V)`. So even readouts are **old** (transferred from below); odd readouts are **new** — they exist only where the level carries something not lifted. "Odds as residuals" is exact: the odd sector is the cokernel of the lift, killed by the transfer `1 + ι` — the Atkin–Lehner-style new/old decomposition of the isogeny tower (the fold is the 2-isogeny of `𝔾_m`).

Crystal dictionary: the **crystal** is the all-even tower (everything old all the way down — the
binomial world `C(m, m/2)`); **defects** are the levels where a new (odd) component is inserted —
the carries; **glass** is frozen disorder at a bad prime (the dirty side); **collisions** (B46)
split as old-part coincidences + new-part kernel — the dihedral classification. Kissing: ternary
weight-`m` encodings are the `m`-shell of the sup-norm lattice; ambiguity constraints are shell
rigidity, and Parseval (§B156a) is the shell's exact energy.

## 2. The odd line and its eigenvalue: a **theta line** `[P]`

`ℤ[ζ_n] = ℤ[ζ_h] ⊕ ζ_n·ℤ[ζ_h]`: the odd part is a **rank-1 module** (a line along the tower), and
for every odd `k`:

> ### `σ_k(ζ_n) = ζ_n·ζ_h^{(k−1)/2}` — the odd line's eigenvalue under the `k`-rotation is `ζ_h^{(k−1)/2}` (a crossed character: `(kl−1)/2 = (k−1)/2 + k(l−1)/2`, verified) — **and its square is the tautological `ζ_h`-twist: the odd line is a square root of the tautological line — a theta / half-integral-weight line.**

This single fact explains **every recurring `½` and every recurring `ζ_h`-twist** in the program:
the `ζ_h^{(j−i−1)/2}` in the master identity's `O_j` (B152), the `ζ_h` in the norm-difference
identity (B154), the odd components of power sums (B155) — all are the theta line's cocycle; and
the odd sector's chronic half-prices (the palindrome centre's `φ(n)/2` — B146; the halving of
codimension by symmetry) are the half-weight. *The determinant of the descent
(`±∏(t_i+t_j)`, B150) is the pairing of the even and odd polyphase components — the new/old
pairing determinant.*

## 3. The digit calculus is a mod-2 **(φ, Γ)-module**; how mathematicians study this `[P as identification]`

`ℤ[ζ]/𝔮^h ≅ 𝔽₂[w]/(w^h)` (B156), squaring is `φ`, and — verified — `σ₃` acts as
`w ↦ (1+w)³ − 1 ≡ w + w² + w³`: **the cellular automaton is the formal multiplication `[3]` on
`\widehat{𝔾}_m` over `𝔽₂`.** The digit world is the truncated **field of norms** of the
cyclotomic (Lubin–Tate) tower of `ℚ₂`, with `Γ = ℤ₂^× = \{±1\}×\overline{⟨3⟩}` — the odd machine
is `Γ`-semilinear algebra, ambiguity is a `Γ`-eigenline, and orbit recurrences are `Γ`-difference
equations. The established toolboxes, each matching a piece of ours:

| field | our piece |
|---|---|
| **(φ, Γ)-modules / field of norms** (Fontaine; Lubin–Tate) | the digit calculus, the CA, the two towers |
| **difference Galois theory** (σ-modules, Picard–Vessiot) | the orbit recurrences (B155), ambiguity = trivializable σ-line |
| **Cobham–Semenov** (a sequence automatic in bases 2 and 3 is eventually periodic) | the classical avatar of orbit incompressibility — joint ×2/×3 structure ⟹ periodic = torsion |
| **Iwasawa theory** (`Γ ≅ ℤ₂` tower over `ℚ(\sqrt{−2})`) | the `⟨3⟩`-tower, ambiguous ideals, the `gw^eμ` factorization (B153) |
| **Stickelberger / Gauss sums** | the Moore ranks (B156(b)) |
| **theta functions of ternary lattices / kissing shells** | the odd (theta) line, Parseval shells, flatness |
| **the syzygy calculus** (ours) | the finite-exact decision layer under all of the above |

## 4. The TIV-free-prime proof, stated precisely `[P as schema]`

- **(a) At the named prime**, one hypothesis — census-restricted TIV-freeness — closes **both**
  sides: the dirty side by good reduction (B150), and, because the odd machines also reduce
  faithfully (B155(iv)), any char-0 odd cell would trigger a TIV there too.
- **(b) For unconditional char 0, ONE TIV-free prime anywhere suffices**: a char-0 vanishing
  reduces modulo every split prime and runs the machine there; at a TIV-free prime the output is
  a TIV — contradiction. *One good prime certifies every cell at its conductor simultaneously.*
- **(c) The honesty clause**: TIV-freeness must be census-restricted (small primes collide by
  pigeonhole; `3^{64}` values against `p ≈ 2^{128}` sits exactly at the birthday boundary —
  B135's fence). So the existence of a good prime is the same hardness as the dichotomy — the
  elegance gained is that **one object now does double duty**: the same per-prime certificate
  that closes the dirty side closes the char-0 residue.

## 5. Fences

§1–§2 are proved (small verifications this round; the new/old and theta statements are exact
module theory). §3 is an identification — it imports language and expectations, not theorems;
any classical result used later (e.g. a Cobham-style argument) must be re-proved in our
finite-exact setting or cited with its hypotheses checked. §4(b) requires the machine's
good-reduction fences (B150, B155(iv)) and quantifies over the finitely many cells at a
conductor; (c) is the honest boundary. **The prize is not proved.**

## 6. Next

**(a)** Use the theta-line structure: the odd machine rewritten as a semilinear equation *on the
theta line* should merge the `ζ_h`-bookkeeping away and may expose a Cobham-style two-base
argument for incompressibility; **(b)** the circular-sheet check (B156's next) in the (φ, Γ)
language — Prouhet encodings are the `φ`-orbit of `w`, so "circular sheet vs machine cofactor"
becomes a `φ`-vs-`Γ` compatibility equation — the cleanest known form of the residue;
**(c)** Moore ranks at conductor 256 for the few non-3-covered `p ≤ m`.
