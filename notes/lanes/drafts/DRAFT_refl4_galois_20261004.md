# DRAFT for the gate — (Refl) at level 4: the Galois reading (one group, its ramification filtration, a norm times a trace, free orbits, and the cores' Galois groups)

*Session of 2026-10-04, a third lane in parallel with the main draft `DRAFT_refl4_20261002.md` (§§1–73, whose notation and numbering this
note uses and does not touch) and the Lucas-sequence note. Brief: abstract algebra, group theory, Galois theory. **Ungated; no lane has read it.** Main result: Γ3 (the zero-free annulus (Steep) is false at horizon `64`, on one fold and one sheet parity, without a certificate). Tags are the author's own estimate. Scripts: `notes/o026_scripts/refl4_galois_20261004/` (`galois1.py` factor-by-factor Newton polygons,
`galois1b.py` the factors `a, b, s_{21}`, `galois2.py` orbit invariance, `galois3.py` gcd degrees, `galois4.py`/`galois5.py` Galois groups of the
folded cores, `census64.py` the orbit census of (Steep)); harness `experiments/o026fz_galois_orbit.py` (letter `fz`, chosen away from the two
other lanes' sequences). `K = ℚ(ζ_{2n})`, `t = ζ_{2n}`, `s = t^2`, `K_1 = ℚ(s) = ℚ(ζ_n)`, `K_2 = ℚ(t^4) = ℚ(ζ_{n/2})` (one and two folds down),
`σ_i = t^{k_i}`, `k_i ≡ 1 \pmod 4`; `v` has `v(1 − t) = 1`, `v(2) = n`; `ν` has `ν(2) = 1`. **The prize is not proved.***

---

## Γ0. The dictionary: the fold tower is the ramification filtration `[P]` (standard facts, assembled for this problem)

**Γ0.1 The group.** `Γ := \mathrm{Gal}(K/ℚ) = (ℤ/2n)^× ≅ \{±1\} × ⟨5⟩`, abelian and not cyclic. `−1` is the mirror `z ↦ 1/z`; `⟨5⟩ = \{c ≡ 1 \pmod 4\} =
\mathrm{Gal}(K/ℚ(i))`, cyclic of order `n/2`; `τ := 1 + n/2` is the quarter turn (`τ(t) = it`), `τ^2 = 1 + n` the antipode (`t ↦ −t`). On a
configuration (a set of reflection pairs `\{±k_i\}`) the element `c` acts by `k ↦ ck`; `c` and `−c` act identically on pairs, so the group that
acts is `Γ/\{±1\} ≅ ⟨5⟩`; `τ` acts as `k ↦ k + n/2` (since `k ≡ 1 \pmod 4`) and `τ^2` as the global antipode `k ↦ k + n`.

**Γ0.2 The filtration.** `v(t^c − t) = 2^{v_2(c−1)}`, so the lower ramification groups are `Γ_u = \{c ≡ 1 \pmod{2^j}\}` for `2^{j−1} ≤ u < 2^j`, with
jumps at `u = 2^j − 1`. Write `Γ_{(j)} := \{c ≡ 1 \pmod{2^j}\} = \mathrm{Gal}(K/ℚ(ζ_{2^j}))`: **the group of the tower above the rung `2^{j−1}`**. The fold
`t ↦ t^2` is the quotient by the last group `Γ_{(K−1)} = ⟨τ^2⟩` (`2n = 2^K`), two folds by `Γ_{(K−2)} = ⟨τ⟩`. The deeper the subgroup the *smaller*
its motion: the antipode `−t` is the Galois conjugate `2`-adically nearest to `t` (`v = n`), the mirror `1/t` is among the farthest (`v = 2`) — the
`2`-adic reversal of the archimedean picture that §71.1 describes as "distance = coarseness".

**Γ0.2' The torsion.** In the whole tower `\mathrm{Gal}(ℚ(μ_{2^∞})/ℚ) = ℤ_2^× = \{±1\} × (1 + 4ℤ_2) ≅ Δ × ℤ_2`: the mirror `−1` is **the torsion
subgroup** `Δ`, the same element at every level, moving `t` by the same amount `v(t^{−1} − t) = 2` at every rung; the antipodes and quarter turns
of the successive levels, `1 + 2^{K−1}, 1 + 2^{K−2}, …`, are elements of the torsion-free part `1 + 4ℤ_2 ≅ ℤ_2` (`5 ↦ 1`) **converging to the
identity** — which is why they move `t` the least. The `2`-adic logarithm `1 + 4ℤ_2 → 4ℤ_2` is an isomorphism carrying the ramification filtration
`1 + 2^jℤ_2` onto the divisibility filtration `2^jℤ_2`, i.e. multiplicative depth onto additive depth (the fold's), and it kills the torsion
(`\log_2(−1) = 0`, 18.3): the mirror has no `2`-adic angle. The reflection class of the whole draft — codewords fixed by `z ↦ 1/z`, polynomials in
`X = (z + 1/z)/2` — is the `Δ`-invariant part, the real subfield `ℚ(ζ_{2n})^+`, over which the tower is the cyclotomic `ℤ_2`-extension of Iwasawa
theory (23.1's `λ = w_0`, `μ = 0`): **the campaign has already quotiented out the torsion; what is left is a pro-cyclic `ℤ_2` of folds.**

**Γ0.3 Pairs, tree levels, collisions.** For two unpaired points the Galois element `c = k_l/k_i` has depth `v_2(c − 1) = v_2(k_l − k_i) = ℓ`, the
pair's tree level (§25.1): **the tree level of a pair is the ramification depth of the element carrying one point to the other.** At the rung
`2^ℓ` that element is the rung's own antipode (the pair merges, 15.3), below it the identity (the points coincide), above it they are separated.
Admissible at horizon `n_0` ⟺ no ratio `k_l/k_i` lies in `Γ_{(K−1)} = \{1, 1 + n_0\}`.

**Γ0.4 The different: one factor of `2` per fold.** `K_1 = K_2(s)`, `s^2 = ζ_{n/2}`, `𝒪_{K_1} = 𝒪_{K_2}[s]`, so the relative different is
`(2s) = (2)` and **`\mathrm{Tr}_{K_1/K_2}(a + bs) = 2a`: a trace down one fold is always even**; by transitivity `\mathrm{Tr}_{K/K_j}(𝒪_K) = 2^{K−j}𝒪_{K_j}`,
which is Hilbert's formula `v_π(𝔇_{K/ℚ}) = Σ_u(|Γ_u| − 1) = n(K − 1)` read fold by fold. Hence `\tfrac12\mathrm{Tr}_{K_1/K_2}` is the projection onto
the `K_2`-component, and "the second digit" of a trace is that component modulo `2` (13.2 in these words).

**Γ0.5 The first digit is Galois-blind.** `K/ℚ_2` is totally ramified, so `Γ` acts trivially on `𝔽_2 = 𝒪/𝔭` and on every `𝔭^j/𝔭^{j+1}`; the
action is first visible one digit down (`τ ≡ \mathrm{id} \pmod 2`, 13.2). This is why every first-digit statement of the main draft (Lucas,
sub-masks, the count `w_0`) is a statement about the configuration's bits with no group in it, and why the group enters exactly where the
carries do (Kummer, the second digit).

**Γ0.6 The `ℤ/4` grading.** `K = ⊕_{j=0}^3 t^jK_2` is the eigenspace decomposition of `τ` (eigenvalue `i^j`), i.e. the exponent class modulo `4`.
The odd elements `Q_1, Q_2, s_{21}, b` lie in `tK_2 ⊕ t^3K_2` (the classes `[1], [3]` of 17.4), `a, e_2(y), Λ_σ` in `K_2 ⊕ t^2K_2`, and both the
full-orbit sum `𝒞_𝔽` (`c_l = s^l + s^{−l}`, `l` odd) and the certificate value `G''(t)` (`G''(it) = −G''(t)`, §63) lie in the `−1` eigenspace `t^2K_2`.

## Γ1. The certificate polynomial is a norm times a trace `[P]` (symbolic; `[T]` identity checked in the harness)

With `Q_j = t\,q_j(s)` (`q_j ∈ ℤ[s, s^{−1}]`) and `τ` acting on `K_1` as `s ↦ −s`:
> **`G = is\,\big[\mathrm{Tr}_{K_1/K_2}(q_2\,τq_1) + 2(n_1 − 1)\,N_{K_1/K_2}(q_1)\big]`,  `G'' = −N(Q_1)·Ψ`,  `Ψ = −\tfrac12\mathrm{Tr}_{K_1/K_2}(𝒞^*)`,**
> and two folds down `H/i = \tfrac12 N_{K_1/K_2}(q_1)·\mathrm{Tr}_{K_1/K_2}(𝒞^*)` (`G'' = t^2H(t^4)`, §63), `𝒞^* = n_1 − 1 + q_2/q_1`.

In the eigen-components `A_j := Q_{j,[1]}`, `B_j := Q_{j,[3]}`: `G'' = i\,[A_1A_2 − B_1B_2 + (n_1 − 1)(A_1^2 − B_1^2)]`, the polarisation of the
norm form `N(q) = (q^+)^2 − (q^-)^2` of the quadratic extension `K_1/K_2`. Consequences, each a known fact of the main draft with its reason named:
- the **tie** `G ≡ 0 \pmod 2` (7.4) is the relative different `(2)` of one fold (Γ0.4): the trace of the integer `q_2τq_1` is even;
- the **shadow** `\bar G = Q_{1,[1]}Q_{2,[1]} + Q_{1,[3]}Q_{2,[3]}` (17.4) is the `K_2`-component of `q_2τq_1` modulo `2`; the `(n_1 − 1)N(q_1)` term dies
  because `n_1 − 1` is even;
- `G'' = −N(Q_1)Ψ` is 16.1's `G = −2Q_1τQ_1Ψ`, now read as: **the certificate polynomial is the norm of the velocity-defect polynomial times the
  Galois-descent defect of the required cosine sum**; its zeros in the `2`-adic disc are the zeros of `N(Q_1)` not cancelled by poles of `Ψ`, plus the
  zeros of `Ψ` (Γ3 locates them);
- **(Refl-4), `κ^2 = −x`, `n_1 ≥ 5`** ⟺ `\mathrm{Tr}_{K_1/K_2}(𝒞^*(ℍ)) ≠ 0` ⟺ `τ𝒞^* ≠ −𝒞^*` ⟺ **`𝒞^*(ℍ) ∉ ζ_n·ℚ(ζ_{n/2})`**: the cosine sum that the
  full orbits would have to supply is never of the eigen-type that every actual full-orbit sum has. (For `n_1 = 3`: `q_2 = −2q_1` identically,
  `\mathrm{Tr}(q_2/q_1) = −4`, and the condition is empty, 3.1.)
- If ever `τ𝒞^* = −𝒞^*`, then `𝒞^*/s ∈ ℤ[ζ_{n/2}]` would have to be a sum of `n_2` pairs `ζ_{n/2}^{j} + ζ_{n/2}^{−j−1}`; since the only `ℤ`-relations
  among `2`-power roots of unity are the antipodal ones (281-A, Lam–Leung for a prime-power conductor), that representation is unique: **the full
  part of a certificate is a function of its unpaired part.** So the two halves of 12.4 are of two kinds: (τ) is a Galois-eigenspace statement, (odd)
  is a group-ring statement in the abelian group `μ_{2n}`, and the second is rigid by itself.

**Γ1.1 The trace is the fibre sum, and the bottom is blind** `[P]`. `\mathrm{Tr}_{K/K_j}(G''(t)) = Σ_{ξ^{2^{K−j}} = 1} G''(ξt)`, the sum over the fibre of the
`(K − j)`-fold fold; in exponents it keeps only `e ≡ 0 \pmod{2n/2^j}` (`\mathrm{Tr}_{K/K_j}(t^e) = 2^{K−j}t^e` or `0`): **Galois trace = decimation of the
coefficient sequence = aliasing of the values, the Fourier dual of the fold.** Since `G''(it) = −G''(t)`, `\mathrm{Tr}_{K/K_2}(G''(t)) = 0` and every
lower trace vanishes: no norm or trace to a lower rung carries the horizon's information — 12.3's "blind bottom" is the statement that `G''(t)`
sits in a non-trivial eigenspace of the two-fold group.

## Γ2. The Galois group acts freely on configurations, and every local invariant is an orbit invariant `[P]`/`[T]` (`galois2.py`, `census64.py`)

**Γ2.1** `[P]`. For `c ∈ ⟨5⟩`: `y_i(t) ↦ y_i(t^c)`, `Q_j(it) ↦ Q_j(i\,t^c)` (`i^c = i`), hence **`G''_{cC}(t) = G''_C(t^c)`**. The map `x ↦ (1+x)^c − 1` is an
automorphism of the open disc preserving `ν` (`c` is a unit), so the roots of `G''_{cC}(1 + x)` are the images of those of `G''_C(1 + x)` with the
same valuations and the same residues (`U^L` changes by `c^{−L}(1 + O(π_L))^L ≡ 1`): **`w_0`, the Newton polygon, the exact multiplicities
`e_m`, `M`, the near count `w_K`, `m^*`, the residue polynomials and the near heights are constant on the orbit**; so are the band resultant and the
accident primes (`∏_c G''_C(ζ^c)` is the orbit product). The folded *core polynomial* of 73.2 is not (it transforms by the ring automorphism
`t ↦ t^c` of `ℤ[C_{2n}]`), but its Galois group is a property of the orbit's configuration only up to that twist.

**Γ2.2 Free action** `[P]`. If `c ∈ ⟨5⟩` fixes a configuration of `n_1` pairs, it permutes an odd number of pairs by an element of `2`-power order,
so it fixes a pair: `ck ≡ ±k \pmod{2n}`, i.e. `c ≡ ±1`; `c ≡ 1 \pmod 4` forces `c = 1`. **Every orbit has exactly `n_0/2` configurations** at horizon
`n_0` (conductor `2n_0`), and contains the four quarter turns and the global antipode of each member. A census of configurations is therefore a
census of orbits, `n_0/2` times smaller, with nothing lost.
`[T]`: at `n_0 = 32` the `1408` configurations of 16.1–16.2 (`n_1 = 5, 7`) are `56 + 32 = 88` orbits of `16`; at `n_0 = 64`, `n_1 = 5`: `139\,776`
configurations, `4368` orbits of `32`; `n_1 = 7`: `1\,464\,320` configurations, `45\,760` orbits of `32`.

**Γ2.3 Invariance checked** `[T]` (`galois2.py`, exact Taylor expansion and exact cyclotomic division of the unfolded `G''`): on every one of the
`112 + 64 = 176` orbits at `n_0 = 32` (the `896 + 512` configurations of 16.1–16.2 are `1792 + 1024` as sets of pairs, the global antipode being
the Galois element `1 + n`), `(w_0, M, \text{polygon}, (e_m))` is constant over all `16` members (`1656` s and `2214` s). Five pairs: `w_0 = 84, 92, 100`
on `64, 32, 16` orbits, near count `0` throughout; seven pairs: `w_0 = 108` and near count `0` on all `64` orbits.

**Γ2.4 Why a proof has to be equivariant** `[D]`. `Ψ(cC) = σ_c(Ψ(C))`, so a configuration fails (Refl) together with its whole orbit; any argument
that singles out one member (a smallest exponent, a particular lift) is secretly using a non-invariant, which is why the lifts and representatives
of §17.5 could be chosen freely and why no "extremal configuration" argument has appeared.

## Γ3. The exhaustive orbit census of (Steep) at horizon `64`: five pairs pass, seven pairs fail on one fold `[T]`/`[P]` (`census64.py`, 8 cores: `64` s for `n_1 = 5`, `731` s for `n_1 = 7`; `verify_fail.py`, `psi.py`)

(Steep) in its finite form (68.2): `h_r > w_0 − (r − 1)n_0` for every `r ≥ 2`, `h_r = \min\{j : c_j ≢ 0 \pmod{2^r}\}`, computed in the fold to the
`8n_0`-gon, where by 68.1 the digit `r` of `c_j` is exact for `j < 8n_0/2^{r−1}`; this covers every `j ≤ w_0 − (r−1)n_0` as long as `w_0 < 4n_0`, which is
asserted. One representative per orbit (Γ2.2), representatives generated as the orbit minimum.

**Γ3.1 Five pairs** `[T]`. **`4368` orbits = all `139\,776` configurations, (Steep) holds on every one.** `w_0 ∈ \{84, 92, 100, 108, 116, 124, 132, 140, 148, 164, 180\}`
(`1024, 512, 768, 512, 512, 768, 64, 64, 64, 64, 16` orbits), `\max w_0 = 180 < 256`; the second digit sits `w_0 − h_2 ∈ \{2, 16, 32\}` below the first
(`1104, 1024, 2240` orbits); the last segment of the polygon has slope `1/16` (`1536` orbits), `1/32` (`2496`) or, read with truncated digits, `≥ 3/116`
(`336`): the horizon circle `1/64` is never approached closer than `1/32`.

**Γ3.2 Seven pairs: `32` of `45\,760` orbits fail** `[T]`. `w_0` ranges over `92 … 252` (all `≡ 4 \pmod 8`, Γ6); `w_0 − h_2 ∈ \{2, 8, 16, 24, 32, 40, 48, 56\}` on
`45\,728` orbits and `\{64, 80, 88, 96, 120\}` on `16 + 8 + 4 + 2 + 2 = 32` orbits, where the point `(h_2, 1) = (132, 1)` of the Newton polygon lies **on or below
the line of slope `1/n_0`** through `(w_0, 0)`. Exact verification on the unfolded `G''` (`verify_fail.py`; independently `psi.py`'s canonical
`π`-expansion in `ℤ[t]/(t^{64} + 1)`):
> `[−63,−59,−55,−47,−31,−27,49]`: `w_0 = 196`, `M = 124`, `e_m = (3,3,3,8,0,1,2)` at `m = 0,1,2,4,8,16,32`, **no exact root at the horizon**, polygon
> `(1,3,3), (1/2,6,3), (3/8,8,3), (1/4,32,8), (1/16,16,1), (1/32,64,2), (1/64, 64, 1)`: **`64` attached roots on the horizon circle, one per primitive
> `128`-th root of unity**, `m^*(G'') = 64 = n_0`, `v_{64}(G''(ζ_{128})) = 212 > w_0 = 196` (each attached root at distance `5/256` from its root of unity),
> `v_{128} = v_{256} = 196` generic. `[−63,−59,−55,−47,−15,33,37]`: the same with `v_{64} = 220`.
> `[−63,−59,−55,−31,−27,−15,17]`: `w_0 = 228`, same `M` and `e_m`, last segment **`(1/96, 96, 1)`: `96` roots at `ν = 1/96`, beyond the horizon circle**,
> `m^* = 96`, `v_{64}(G''(ζ_{128})) = 196 < w_0` (the outer roots count `64/96` each), `v_{128} = v_{256} = 228`.
So **(Steep) — the zero-free annulus `0 < ν ≤ 1/n_0` of 17.6/22.4/23.2 — is false at horizon `64`**, and so are its consequences as stated: the collision law
68.5 (near roots only at exact-zero rungs: here the separated horizon rung carries `64`), the sufficient condition `w_K < n_0` of 72.3 (`w_K = 72 … 128`),
and 66.4's hope that the near count stays below one fold. **(Refl-4) itself survives on every failing configuration**: `v_{64}(G''(ζ_{128}))` is finite,
so none is a certificate (the even half `\mathrm{Tr}(𝒞^*) ≠ 0` still holds), and §5's conjecture `G ≠ 0` stands; by the Tower Lemma each is a certificate
on no rung at all (`m^* ≤ 96`). What fails is the uniform `2`-adic mechanism, not the statement.

**Γ3.3 Where the failures live** `[T]`/`[P]`. All `1024` failing configurations are sheet lifts of the Galois orbit (`16` folds, `⟨5⟩ \bmod 64`) of **one** fold of
the `64`-gon: the **square** `\{1, 17, 33, 49\}` (a coset of the subgroup of order `4`), the **couple** `(5, 37)` (an antipodal pair of the `64`-gon, a
quarter-turn pair `\{σ, i^{±1}σ\}` of the `128`-gon), and the **lone point** `9`. Its collisions: rung `32`: three Klein completions, reduced multiset `[1]`
(`e_{32} = 2`); rung `16`: the square cancels (`a = b = 2`), reduced `[2, 1]` (`e_{16} = 1`); rung `4`: `[3]` (`e_4 = 8`). Of its `128` sheet lifts exactly
`64` fail (`32` orbits), and the rule is exact (`128/128`, `galois` search over all affine `𝔽_2`-rules on the seven sheet bits):
> **a lift fails iff the sheet parity of the square is odd**, `b_1 + b_{17} + b_{33} + b_{49} ≡ 1 \pmod 2`; equivalently iff the two quarter-turn couples
> `(1,33)` and `(17,49)` that make up the square have **opposite orientations** (`\{σ, iσ\}` against `\{σ', i^{−1}σ'\}`); equivalently iff the product of the
> four points of the square is `+i\,σ^4` rather than `−i\,σ^4` (`σ = ζ_{128}`).
The couple's orientation, the lone point's sheet and the absolute sheets do not matter for failure; they set `w_0 ∈ \{196, 212, 220, 228, 244, 252\}`
(`32, 16, 8, 4, 2, 2` lifts) and hence the outer block's length `w_0 − 132 ∈ \{64, 80, 88, 96, 112, 120\}` and slope. The passing half has `w_0 = 164`,
sheet-independent. **A `ℤ/2`-torsor decides** — the spin of the four points of the square — which is the third role of `ℤ/2` beside the parity and the
mirror (the torsion of Γ0.2'), here acting on the second digit at the horizon.

**Γ3.3' The full table of the failing fold, and a pinning law** `[T]`. Over all `64` failing lifts (`× 16` Galois-conjugate folds), `(w_0, h_2, v_{64}(G''(ζ_{128})), m^* = w_0 − h_2)`:
`(196, 132, 212, 64)` on `16`, `(196, 132, 220, 64)` on `8`, `(196, 132, 228, 64)` on `8`, `(212, 132, 196, 80)` on `16`, `(220, 132, 196, 88)` on `8`, `(228, 132, 196, 96)` on `4`,
`(244, 132, 196, 112)` on `2`, `(252, 132, 196, 120)` on `2`. Hence **`\min(w_0, v_{64}(G'')) = h_2 + n = 196` on every failing lift**: regime 2 (attached roots on the
horizon circle) pins the Boolean order at `h_2 + n` and the horizon value floats above it by `16, 24, 32`; regime 3 (roots beyond the horizon) pins the horizon
value at `h_2 + n` and the Boolean order floats above it by `16, 24, 32, 48, 56`. The horizon value never exceeds `h_2 + 3n/2`, and `m^* ≤ 120 = 2n − 8` on the
failing lifts, `< n` on the other `50\,096` orbits: **the annulus `0 < ν ≤ 1/2n` is zero-free on every configuration tested at horizon `64`** (the peer lane's
proposed replacement for (Steep): the Tower Lemma stabilises within one rung above the horizon).

**Γ3.4 What does not fail** `[T]`. Every other fold of the shape "square + couple + lone" at horizon `64` (`11` Galois classes: couple at `5, 9, 13 \pmod{32}`,
lone elsewhere) passes with `w_0 ∈ \{148, 156, 164, 172, 188\}`, as do the shapes "square + lone" (`n_1 = 5`), "square + two couples + lone" and "two squares
+ lone" (`n_1 = 9`), and the analogous folds `\{1,33,65,97\} + (5,69) + 9`, `+ (9,73) + 5`, `+ (5,69) + 13` and `\{1,65\}+\{5,69\}+\{9,73\}+13` at horizon `128`
(`w_0 = 228, 236, 228, 204`, constant over the `128` lifts). The failing fold is the one whose square, couple and lone point sit at three **consecutive**
classes `1, 5, 9` of the circle — archimedean adjacency, the coarsest tree level — on top of its two fine collisions. No census was run at horizon `128`.

**Γ3.5 Status.** (Steep) `[X]` as a universal statement (this section is its refutation; the main draft's 17.6, 22.4, 23.2, 68.5, 72.3 are to be re-tagged
by that lane). (Refl-4) at horizon `64`: the even half `G''(ζ_{128}) ≠ 0` now holds on **every** configuration with five pairs and on every configuration with
seven pairs — exhaustively, by the census plus the exact values on the failing fold — which, with §1's exhaustive search of the agreement sets, is consistent.
The mechanism that must replace (Steep) has to allow a near count above one fold and still forbid the exact zero; the failing fold shows what it must handle:
a configuration one sheet-parity away from a doubly collided one.

## Γ4. Where the small roots live, factor by factor `[T]` (`galois1.py`, `galois1b.py`, `galois3.py`; seven configurations at `64`, two at `32`)

Newton polygons of `G''(1+x)`, `Q_1`, `τQ_1 = Q_1(it)`, `a`, `b`, `s_{21}` (slopes = root valuations `ν`, lengths, heights), exact cyclotomic
contents `M` and near counts `w_0 − M`:
- **`a`** (the divided difference of the two deep-hole chord products, `a = (𝔏_+ − 𝔏_−)/2\sqrt2`): `w_0 = 2(n_1 − 1) = 12` on every configuration, **one
  segment `(1/4, 12, 3)`** — all its small roots on the `8`-gon circle, `e_4(a) ∈ \{1, 2, 3\}` of them exact, the rest attached there. Reason: `𝔏_±(t)`
  vanish in the disc only where `t^{k_i} = ±ω^{±1}`, i.e. at `2n_1` points of the `8`-gon circle each (`t^{k_i} = ω` forces `t = ω^{k_i^{−1}}·ζ_{k_i}^j`
  and only `j = 0` is in the disc); their difference loses two.
- **`b`** `= (𝔏_+ + 𝔏_−)/2`: segments `(1/2, 2, 1), (1/4, 12, 3)` always.
- **`Q_1` and `s_{21}`** share every non-dyadic block and every fine exact rung: the sunk block `(3/8, 8, 3)` of 68.3 (five of seven configurations),
  the block `(1/12, 12, 1)` of `[45, 61, 29, 9, 33, −23, −63]` — **tame ramification of degree `3`** in `Q_1` where `G''` shows the unramified `𝔽_4`
  residue (68.3): the third overtone enters the velocity-defect polynomial as a cube root and the certificate as a cube root of unity — and the
  exact zeros at `m = 8, 16, 32`. (`Q_1 = 2^{m−1}s_{21} + …` in hook Schur functions, 8.3; the difference is `8`-gon material.)
- **`G''` against `N(Q_1) = Q_1τQ_1`**: `w_0(G'') − 2w_0(Q_1) = w_Ψ ∈ \{8, 16, 32, 80\}` (the generic `v(Ψ)` of 16.2); where `N(Q_1)` has two sunk
  blocks at `3/8` (one from each factor) `G''` has **one**: `Ψ` has `8` poles at `3/8`. The attached roots at the finest rung — `32` at `1/32` for
  `[−7, −31, −47, 1, 49, 21, 29]`, the only configuration of the seven with near roots above the `8`-gon — belong to **`Ψ`**, not to `N(Q_1)`; `Q_1`'s
  own near roots are all at `ν ≥ 1/8`. gcd degrees modulo a large prime: `\deg\gcd(G'', Q_1) = \deg\gcd(Q_1, s_{21}) + \deg\gcd(Q_1, a)` in three of
  four cases (`186 = 122 + 64`, `42 = 10 + 32`, `42 = 22 + 20`; `90` against `50 + 44` in the fourth).
**Reading.** The velocity-defect polynomial satisfies (Steep) with room (`w_K(Q_1) ≤ 16`, all at coarse rungs); the deep-hole factors `a, b` live at
the bottom; **the statement is about the zeros of the trace `Ψ = −\tfrac12\mathrm{Tr}(𝒞^*)` alone**, and `Ψ` is not a polynomial: it has poles at the
sunk roots of the velocity defect and of its quarter turn. The sunk block is where `e_1(y) = R` (the velocity sum equals the relativistic sum)
at a `2`-adic point `1 + 2^{3/8}u` between the `8`-gon and the `4`-gon.

## Γ5. The Galois groups of the folded cores `[T]` (`galois4.py`, `galois5.py`; Frobenius cycle types at `150`–`200` primes, Jordan's criterion)

The folded certificate `G''^{(n)} = c\,t^2\,∏Φ·\mathrm{Core}` (73.2) with `\mathrm{Core}(t) = R(t^4)`, `R` reciprocal of degree `2d`, `R(u) = u^dS(u + 1/u)`;
`\mathrm{Gal}(S/ℚ)` is identified from the factorisation types of `S` modulo primes `p > 10^6` (a `d`-cycle ⟹ transitive; `d` prime or a `(d−1)`-cycle
⟹ primitive; a `p`-cycle with `p ≤ d − 3` prime ⟹ `⊇ A_d` by Jordan; an odd type ⟹ `S_d`); frequencies agree with Chebotarev.
- `n = 32`, `n_1 = 5`: `[1,5,9,13,17]`, `[1,5,9,45,49]`, `[−23,−15,−31,−3,21]`: `S` is a cubic with **`\mathrm{Gal} = S_3`** (types `(2,1) : (3) : (1^3)` ≈ `1/2 : 1/3 : 1/6`).
- `n = 32`, `n_1 = 7`: `[−31,29,25,9,−27,−15,−19]` (`e_8 = 4`): `S = v^2 + v + 1 = Φ_3(v)`, **`\mathrm{Gal} = C_2`**; the core is `u^4 + u^3 + 3u^2 + u + 1` in `u = t^4`
  (not cyclotomic), and `\mathrm{Core}(t)` has only `2`-power cycle types: a `2`-group core over `ℚ(ζ_3)`, the small-configuration case of 73.5.
- `n = 64`: the generic configurations `[61,53,13,−39,−31,5,−27]`, `[33,−19,21,49,57,41,−3]`, `[21,53,9,−47,−3,13,−31]` have `d = 11` and
  **`\mathrm{Gal}(S) = S_{11}`**; the configurations with an exact zero at the rung `n_0/2` (`e_{32} = 1`: `[−43,…]`, `[17,…]`, `[29,…]`, `[−11,…]`) or at the
  `16`-gon twice (`[45,…]`) have smaller cores, `d = 8, 7, 8, 9, 7`, with `\mathrm{Gal} = S_8, S_6, S_8, S_9, S_7`; for `[17,−31,57,−23,−55,−39,5]` `S` has
  the rational root `v = −1`, i.e. the folded certificate keeps the factor `t^8 + t^4 + 1 = Φ_3Φ_6Φ_{12}` — an odd-frequency collision (73.4) that
  survives the fold and never lands in the band.
**Reading.** For a generic configuration the landing of a core root in the band at a prime `q` is the splitting behaviour of `q` in a field whose
Galois group surjects onto `S_{11}` — non-abelian, no congruence condition on `q` describes it (class field theory: congruence conditions ⟺ abelian).
This is the exact sense of 73.5's "chance": **the accident at `q` is a Chebotarev event in an `S_d`-extension, and the only configurations for which it
is a law are the degenerate ones whose cores shrink (and, at `n = 32`, become `2`-group or cyclotomic).** It supports Conjecture IV's independence
heuristically (different configurations have different, generically linearly disjoint, `S_d`-fields) and proves nothing about the budget at one prime.

## Γ6. The dihedral symmetry of the certificate and the parities it forces `[P]`/`[T]` (symbolic; census of Γ3)

**Γ6.1 The symmetry** `[P]`. The mirror and the quarter turn generate a dihedral group `D_4 = ⟨t ↦ 1/t,\ t ↦ it⟩` of order `8` acting on the disc
(73.3's "symmetry group of order `8`"), and the certificate polynomial transforms by its sign character:
> **`G''(1/t) = −G''(t)` (the `y_i` are mirror-invariant and `Q_1, Q_2` are odd, so `Q_j(i/t) = −Q_j(it)`),  `G''(it) = −G''(t)` (§63),  `G''(−t) = G''(t)`.**
Its four reflections are `t ↦ ±1/t` — the reflections of the circle in the real and the imaginary axis, the polygon's own symmetry axes — under
which `G''` is **odd**, and `t ↦ ±i/t` — the reflections in the two **deep-hole axes** through `ζ_8^{±1}` — under which `G''` is **even**. `[T]` the
three identities on `[−23,−15,−31,−3,21]`, `[−31,29,25,9,−27,−15,−19]`, `[61,53,13,−39,−31,5,−27]`; all exponents of `G''` are `≡ 2 \pmod 4`.

**Γ6.2 The forced parities** `[P]`. A function odd under a reflection vanishes to odd order at the reflection's fixed points, an even one to even order.
The fixed points in the disc are: `t = ±1` for `t ↦ 1/t`, `t = ±i` for `t ↦ −1/t` (the `4`-gon, rungs `1, 2`), and the primitive `8`-th roots of unity for
`t ↦ ±i/t` (the `8`-gon, rung `4`); every other point of the disc has a free `D_4`-orbit of eight. Hence, for every configuration:
> **`e_0, e_1, e_2` are odd (the forced `3, 3, 3` of 12.2/§50 are odd by symmetry; that they are exactly `3` is §50), `e_4` is even, every near block
> and every `e_m` with `m ≥ 8` enters `w_0` as a multiple of `8`, and therefore `w_0 ≡ 4 \pmod 8` and `M ≡ 4 \pmod 8`.**
In the variable `u = t^4`, `G'' = t^2H(t^4)` with `H` anti-reciprocal of odd degree (`H(1/u) = −uH(u)`): its small roots pair off as `\{u, 1/u\}` except
`u = 1` (odd multiplicity) and `u = −1` (even multiplicity), so `H` has an **odd** number of small roots, `w_0 = 4·\#\{\text{small roots of } H\}`.
`[T]`: `w_0 ≡ 4 \pmod 8` on all `4368 + 45\,760` orbits of Γ3 (`w_0 ∈ 84 + 8ℤ` throughout) and on the `176` orbits at horizon `32`; `e_4 ∈ \{8, 10\}` and
`e_0 = e_1 = e_2 = 3` on every configuration of Γ4; the folded certificate's `Φ_8^2` of 73.2 is this parity (the fold keeps `G''(ζ_8) = 0`, the symmetry
keeps the multiplicity even).

**Γ6.3 Reading.** The two reflections that are **Galois** (`t ↦ 1/t` is `−1 ∈ Γ`, the torsion; `t ↦ −1/t` is `−τ^2`) act on `G''` by `−1`; the two that are
**not** Galois (`t ↦ ±i/t`, which send `ζ_{2n}` to `i^{±1}ζ_{2n}^{−1}`, conjugates over `ℚ` but not automorphisms of the Laurent polynomial's variable in the
same sense — they are the mirror composed with the quarter turn) act by `+1`. The deep holes are the fixed points of the non-Galois reflections:
**the deep-hole fibre is where the symmetry of the problem is not a symmetry of the field**, which is one more way to say why the condition
appears at level `4` and nowhere lower (10.3).

**Γ6.4 The sheets** `[M]`. Flipping one point to its antipodal lift (`k_i ↦ k_i ± n_0`, the sheet variable of the fold) leaves `(w_0, h_2)` unchanged on
`[61,53,13,−39,−31,5,−27]` for each of the seven flips, and in the census of Γ3 the number of orbits with a given `w_0` is a multiple of `2^{n_1−1}`
(`16` for five pairs, `64` for seven) for every value up to `w_0 = 172`, and not beyond (`188: 96`, `196: 16`, `212: 8`, `220: 4`, `228: 2`, `252: 2`):
**the first digit of the certificate is a function of the folded configuration alone, until `w_0` is about three folds deep** — and the exceptions are exactly the failing lifts of Γ3.3, whose first digit is the sheet parity of the square. Mod `2`, a flip
multiplies `y_i` by `t^{n_0} ≡ 1 + x^{n_0}`, so `\bar G` changes by `x^{n_0}` times a velocity derivative of `\bar G`; invariance of `w_0` says that
derivative has order `≥ w_0 − n_0`. Not proved.

## Γ8. The failing fold worked out symbolically: a tie against `2(n_1 − 1)`, the square's parity as a flip-derivative law, and the one identity left `[P]`/`[T]` (`interm.py`, `ratio.py`, `symb_checks.py`, `signalg.py`)

*Asked to work out the Γ3 failures symbolically instead of by census. Setting: horizon `64`, `t = ζ_{128}`, `v(1 − t) = 1`, `v(2) = 64`; the fold
`\{1,17,33,49\} + (5,37) + 9` with sheet bits `b_k ∈ \{0,1\}` (`k ↦ k + 64b_k`), `n_1 = 7`, `2(n_1 − 1) = 12`.*

**Γ8.1 The shape of the fold** `[P]`. Every point is `t` times a `32`-nd root of unity: with `ζ := t^4 = ζ_{32}` and `ω := t^{16} = ζ_8`, the configuration is
`t·ζ^M`, `M = \{0, 4, 8, 12\} ∪ \{1, 9\} ∪ \{2\} ⊂ ℤ/32`, the sheets adding `16` to an `m`. The **square** `\{tω^j\}_{j<4}` (with signs) is a transversal of the
antipodal pairs of the subgroup `4ℤ/32 ≅ ℤ/8`; the **couple** is a transversal of the pairs of the coset `1 + 8ℤ/32`; the lone point one of `2 + 16ℤ/32`.
Collisions: at rung `32` (`t ↦ t^2`) the square becomes two antipodal pairs and the couple one — the Klein completions of 68.4, reduced multiset `[1]`;
at rung `16` (`t ↦ t^4`) the square's four points become two coincident antipodal pairs `±ζ_{32}` and cancel (`a = b = 2`), the couple coincides (`[2]`), reduced `[2, 1]`.
Both classes fold to the same thing; the sheets are invisible below the horizon.

**Γ8.2 What the parity is** `[P]`. The square's signed points are `ε_jtω^j`, `P = ∏ε_j`. The quarter turn `τ` (`t ↦ it`, `u_j ↦ u_{j+2}`, `u_{j+4} = −u_j`) sends the
sign vector `(ε_0, ε_1, ε_2, ε_3)` to `(−ε_2, −ε_3, ε_0, ε_1)`, so **`P` is the unique non-trivial character of the square's sheet group `(ℤ/2)^4` fixed by the quarter
turn** — the only sheet datum a `τ`-trace can see. Concretely, with `s_j = ε_j(u_j + u_j^{−1})`:
> **`e_4(s) = ∏_j s_j = P·i\,(t^{−4} − t^4)`**  (`∏u_j = −it^4`, `∏(u_j^2 + 1) = ∏_{j<4}(1 + i^jt^2) = 1 − t^8`),  and  **`∏_j(Y^2 − s_j^2) = V_8(Y) − (t^8 + t^{−8})`**
(`V_8(v + 1/v) = v^8 + v^{−8}`; the eight points `tμ_8` are the roots of `u^8 = t^8`): the square's squared `y`-values are sign-free and the parity is the only
sign datum in `e_4`; `e_1, e_3` carry single signs, `e_2` pairs. The product of the four points is `−iP\,t^4`; `P = +1` contains the half-octagon
`\{θ + jπ/4\}_{j<4}` and `P = −1` the other half-octagon through `θ`, `\{θ − jπ/4\}`. `[T]` both identities on all `16` sign patterns.

**Γ8.3 Where the parity enters: a tie against the constant** `[P]`+`[T]`. With `r := Q_2/Q_1` (so `𝒞^* = n_1 − 1 + r`),
> **`G = N(Q_1)·\big[\mathrm{Tr}_{K_1/K_2}(r) + 2(n_1 − 1)\big]`,  `v(2(n_1 − 1)) = v(12) = v(4) = 128`.**
Every ingredient has a parity-free valuation (`interm.py`, twelve lifts): `v(e_k) = 2k`, `v(a) = 12`, `v(b) = 14`, `v(Q_1) = 54`, `v(Q_2) = 90`, `v(s_{21}) = 46`,
`v(Λ_σ) = 40`, `v(Q_2τQ_1) = v(τQ_2Q_1) = 144`, `v(12\,Q_1τQ_1) = 236`. The trace `Q_2τQ_1 + τQ_2Q_1` cancels from `144` to **`228` (even) or `236` (odd)**, i.e.
`v(\mathrm{Tr}\,r) = 120` or `128 = v(12)`: **in the odd class the trace of the ratio has exactly the valuation of the constant `2(n_1 − 1)`, the two least
terms tie, and by the parity lemma of 9.2 (`4·\text{unit} + 4·3`, both units `≡ 1 \bmod π`) they cancel further**: `v(G) ≥ 237`, in fact `260, 276, 284`
(`v(G'') = 196, 212, 220`). In the even class `v(\mathrm{Tr}\,r) = 120 < 128` and nothing cancels: `v(G) = 228`, `v(G'') = 164`. Since `\mathrm{Tr}(r) = 2r^+`:
> **odd parity ⟺ `r^+ ≡ 0 \pmod 2` ⟺ `τr ≡ −r \pmod 4` ⟺ the digits of `r \bmod 2` pair up (13.2) through the last pair** — the ratio `Q_2/Q_1` is anti-invariant
> under the quarter turn to two `2`-adic digits, as it is identically (`r = −2`) for three pairs.
`v(r) = 36`, `v(r − τr) = 100` in both classes, `v(r^+) = 56` (even) / `64` (odd): `r` is nearly `τ`-odd in both classes, and the odd class reaches the one digit
the constant sits at. The excess `v(G'') − 164 = 32, 48, 56` is then `64 + v(r^+ + 6) − 2v(Q_1) − 164`: the near roots of Γ3 are the depth to which
`r^+ + 2(n_1 − 1)/2` vanishes beyond the first digit.

**Γ8.4 The parity law in differential form** `[P]`+`[T]`. A sheet flip multiplies `y_k` by `1 − 2b_k`, so modulo `4` every polynomial in the `y`'s is **linear
in the sheet bits**: `Q(b) ≡ Q + 2Σ_k b_k D_kQ \pmod 4`, `D_k := y_k∂/∂y_k` the Euler operator of one point (`D_ke_j = e_j − e_j^{(k)}`, the part of `e_j` through
`y_k`). Hence `r(b) ≡ r + 2Σ_k b_k D_kr \pmod{4/Q_1}` with `D_kr = (D_kQ_2 − r\,D_kQ_1)/Q_1`, and the total Euler operator gives the sum rule
`Σ_k D_kr = (\deg Q_2 − \deg Q_1)\,r + O(4/Q_1) = 2r + O(4/Q_1)` (`Q_1, Q_2` are homogeneous of degrees `7, 9` when `\sqrt2` has degree `1`, and `\sqrt2\,∂_{\sqrt2}`
of `a, b` is divisible by `4`). `[T]`: second differences of `r` have `v ≥ 84 > 74`; `v(Σ_k(r(e_k) − r) − 4r) = 180`. Projecting to `K_2` modulo `2`, the parity
law of Γ3.3 is exactly:
> **for each point `k` of the square, `2(D_kr)^+ ≡ −r^+ \pmod 2`; for the couple and the lone point, `2(D_kr)^+ ≡ 0 \pmod 2`.**
`[T]`: `v(r(e_k)^+) = 64` and `v(r(e_k)^+ − r^+) = 56` for `k ∈ \{1, 17, 33, 49\}`; `v(r(e_k)^+ − r^+) = 88, 88, 136` for `k = 5, 37, 9`. So one square flip
negates the `K_2`-component of the ratio modulo `2`, a second restores it, and the couple's and the lone point's sheets never reach it: the function
`b ↦ r(b)^+ \bmod 2` is `r^+·[P(b) = +1]`. Consistent with the sum rule: `4·(−r^+) + 0 ≡ 4r^+ ≡ 0 \pmod 2`.

**Γ8.5 What is proved and what is not.** Proved: the fold's shape and collisions (Γ8.1); the parity as the `τ`-fixed sheet character and the two closed forms
(Γ8.2); the exact reduction of the failure to the single digit `r^+ \bmod 2` through the tie against `2(n_1 − 1)` (Γ8.3); the linearisation and the sum rule
(Γ8.4). Measured, not derived: the flip-derivative identity `2(D_kr)^+ ≡ −r^+ \pmod 2` for a point of the square — a two-digit statement in `W_2(𝔽_2)[C_{128}]`
about `Q_1, Q_2 \bmod 4`, which is where the proof would have to go. Two readings of it that are exact: (i) the eleven-point configuration (square, its
antipodes, couple, lone) has `r = −2` identically (merge, 7.5, with `Σ_{j<4}(u_j^2 + u_j^{−2}) = Σ_j i^jt^2 + \overline{\ } = 0`); the seven-point one removes a
half-octagon of antipodes, and the odd class is the removal whose remaining square is `τ`-related to the removed one in the way that keeps `r^+` divisible
by `2`; (ii) in the sign expansion (`signalg.py`) the certificate value is **not** a function of few sign-monomials — its Walsh coefficients have valuation
`68` while every value has valuation `≥ 164` — so the law is a statement about the values on the sheet cube, not about a coefficient. Nothing here changes
the status of Γ3: the odd class is a near-certificate by the width of one tie, and no certificate.

## Γ9. The general mechanism and the law behind it: one point against the rest, half-fold couples, the inherited three-pair identity, and the spin of a transversal `[P]`/`[T]`/`[C]` (`wronsk.py`, `law_test.py`)

*Asked for the general mechanism and law, symbolically. What follows is proved in Γ9.1–Γ9.4, measured in Γ9.5–Γ9.6, and conjectured in Γ9.7.
Notation as in Γ8; for a configuration `ℍ` of `n_1 = 2m + 1` points and one of its points with value `y`, primes denote the other `2m` points:
`A' := Σ_{j≤m}2^{m−j}e'_{2j}`, `B' := Σ_{j<m}2^{m−1−j}e'_{2j+1}` (so `A' ∓ \sqrt2B' = P'(±\sqrt2)`, the remainder's chord products from the two deep holes).*

**Γ9.1 One point against the rest** `[P]`. Exactly, for every configuration and every one of its points:
> **`Q_1 = B'(y^2 − 2) + e'_1(B'y + A')`,  `Q_2 = e'_2B'(y^2 − 2) + e'_3(B'y + A') − e'_1\,y\,(A'y + 2B')`,**
quadratics in `y` whose coefficients are the remainder's data; the sheet flip is `y ↦ −y`. The Wronskian of the two quadratics factors:
> **`Q_1\,∂_yQ_2 − Q_2\,∂_yQ_1 = Δ'·(B'y^2 + 2A'y + 2B')`,  `Δ' := (s'_{21} + 2e'_1)B' − e'_1{}^2A'`,**
so `dr/dy = Δ'(B'y^2 + 2A'y + 2B')/Q_1^2` for `r = Q_2/Q_1`, and the exact effect of a flip is
> **`r(−y) − r(y) = 2y(2 − y^2)\,B'Δ'\,/\,\big(Q_1(y)Q_1(−y)\big)`:**
the chord factor `2 − y^2` of the point, the remainder's odd chord sum `B'`, and `Δ'`. `Δ'` is the obstruction to `r` being independent of the point:
`Δ' = 0` for a remainder of two points (`r = −2`, the three-pair identity), `Δ' = ∏_{i<j}(y_i + y_j)` for four (it vanishes exactly at an antipodal pair, the
merge), and `Δ'_{2m} ↦ (2 − y^2)Δ'_{2m−2}` when the remainder merges a pair. `[T]` all identities exactly on every point of four configurations.

**Γ9.2 The digit count of the tie** `[P]`. `G = N(Q_1)[\mathrm{Tr}(r) + 2(n_1 − 1)]` and `v(2(n_1 − 1)) = (1 + v_2(n_1 − 1))\,v(2)`: a tie of the trace against the constant
needs `r^+ ≡ 0 \pmod{2^{v_2(n_1−1)}}`, **one digit iff `n_1 ≡ 3 \pmod 4`** (`n_1 = 7, 11, 15, …`), two for `n_1 = 5, 13`, three for `9`. Modulo `4` every certificate
quantity is affine in the sheet bits (Γ8.4), so for a fixed fold the lifts on which the one-digit tie holds form an **affine subspace of the sheet cube**; for
`n_1 ≡ 1 \pmod 4` the condition is quadratic in the sheets and correspondingly rare (`[T]` no tie on any five-pair configuration of the census, Γ3.1).

**Γ9.3 Couples are antipodal pairs to half a fold** `[P]`. A quarter-turn couple `\{σ, εiσ\}` (the lift of an antipodal pair of the `n_0`-gon) has
`e_1 = (1 + εi)(σ − εi/σ) ∈ (1 + i)𝒪` and `e_2 = εi(σ^2 − σ^{−2})`, so `(Y − y)(Y − εiz) ≡ Y^2 + e_2 \pmod{(1+i)}`: **modulo `(1 + i)`, half a fold, a couple is an
antipodal pair and merges**. A configuration of `c` couples and `l` lone points is therefore, to half a fold, the configuration of its `l` lone points, and its
`Q_1, Q_2` are correspondingly small: for the three couples of Γ8, `A' = ∏_c(2 + e_2(c)) + O(e_1{}^2)` and `B' = −Σ_c e_1(c)∏_{c'≠c}(2 + e_2(c')) + O(e_1{}^3)`
(`[T]`: agreement to `136` and `106` digits), `v(e_1(c)) = 34`, `v(B') = 42`, which is why `v(Q_1) = 54` against a generic `30`. The orientations `ε_c` are invisible
in `e_1(c)` up to a unit and in `e_2(c)` modulo `2`; they enter at the next half-digit. Collisions one fold down are thus the first source of near-certificates,
and the sheets (orientations) are the data that decide the digit after.

**Γ9.4 The three-pair identity and what it survives** `[P]`. For three pairs `Q_2 = −2Q_1`, `r = −2`, `\mathrm{Tr}(r) = −4 = −2(n_1 − 1)` exactly. Full orbits with
vanishing cosine sum (`Σ_𝔽c = 0`) are invisible (`𝒞^*` changes by `−Σc`, 7.5), so **any configuration of the form "three points plus balanced full orbits" has
`r = −2` exactly**. The balanced sets that occur here: a square `σμ_4` (two orbits, `c_σ + c_{iσ} = 0`) and the odd `16`-gon around a point, `σζ_{16}μ_8` (four orbits,
`Σ_{j\ \mathrm{odd}}ζ_8^j = 0`). A configuration with `n_1 = 7` is obtained from such an `11`-point one by keeping **one point of each antipodal pair** of the four orbits —
a transversal `T` — and the question becomes which transversals keep the first digit of `r = −2`.

**Γ9.5 The law for seven pairs: the spin of the transversal relative to the lone point** `[T]`. Let `ℍ = \{σ_L, p, q\} ∪ T`, `T` a transversal of `σ_Lζ_{16}μ_8`
(one of `\{σ_Lζ_{16}^{j}, −σ_Lζ_{16}^{j}\}` for `j = 1, 3, 5, 7`), and write `∏T = ±σ_L^4` (the product of the four kept points is always `±σ_L^4`). Then, with `p, q` in
general position:
> **the first digit of the even half holds — `\mathrm{Tr}(Q_2/Q_1) ≡ 0 \pmod 4`, `v(\mathrm{Tr}\,r) ≥ 128 = v(12)` — iff `∏T = +σ_L^4`** (even spin; the symmetric
> transversals `\{ζ_{16}^{±1}, ζ_{16}^{±3}\}` and their antipode belong to it).
This contains Γ3.3: the square `\{1,17,33,49\}` with lone `9` or `25` is `σ_L^{−1}`-transversal `\{ζ_{16}^{−1,1,3,5}\}` (odd) or `\{ζ_{16}^{±1,±3}\}` (even), and the sheet
parity `P` of Γ3.3 is this spin re-based at the square's own corner (`σ_L^4 = ∓iσ_A^4`). Checked: lone on the axis of the square with the couple at `5, 13, 21, 29`
(both orientations, `v(\mathrm{Tr}\,r) = 128, 136`, tie), lone off the axis (`88`, no tie), and `17` of `24` random `(p, q)` with `σ_L ∈ \{5, 13, 21, 37, 45, 61\}` and
both `D_±`. **Exceptions** (all `7` non-ties): one of `p, q` is a quarter turn `±iσ_L` of the lone point (`v = 96`–`112`), or `\{p, q\} = \{σ_Lζ_8^{±1}\}` is a second
symmetric pair about it (the couple `(9, 41)` with lone `25`: `v = 72, 96`) — a second structure based at the same point destroys the tie. A couple alone symmetric
about a lone point (the `4`-gon version of the splitting) does not tie (`3` of `4`); the decorated point with six further points (`n_1 = 11`) does not either
(`v = 72`): the inheritance is from the three-pair identity and needs exactly two points beside the core.

**Γ9.6 From the tie to the near roots** `[T]`. On the folds "square + couple + lone" the second-digit position `h_2 = 132` is independent of the sheets; the tie
raises the Boolean order `w_0` from its baseline `164` to `172, 188` or `≥ 196` according to where the couple sits (`13, 29`: `+8`; `5` with lone `25` or `21` with lone `9`:
`+24`; `5` with lone `9` or `21` with lone `25`: `+32` — the couple at the midpoint of the lone point and the adjacent transversal point, with the matching
orientation). (Steep) fails exactly when the raise reaches one fold, `w_0 ≥ h_2 + n_0`. So the mechanism of Γ3 in general terms: **collisions one fold down make the
configuration degenerate to half a fold (Γ9.3); an even-spin splitting of balanced orbits about a core point inherits the three-pair identity one digit further
(Γ9.5) and lifts the first digit of the certificate; the second digit stays with the fold; when the lift is a whole fold the horizon circle acquires attached
roots.** The two failing folds found this way (`\{1,17,33,49\} + (5,37) + 9` odd and `+ (21,53) + 25` even) are one fold of the `64`-gon up to Galois, `(1,5,9,17,33,37,49)`,
as the census requires.

**Γ9.7 The general law, as a conjecture** `[C]`. *For `n_1 ≡ 3 \pmod 4`, the first digit of the even half holds on a lift iff the configuration is a three-point core
with balanced full orbits, split into transversals of even spin relative to a core point, with no second symmetric structure based at that point; the near roots at the
horizon are those lifts for which the tie's lift of the Boolean order reaches one fold above the fold's second digit.* What is proved toward it: Γ9.1–Γ9.4 (the
algebra, the half-fold merge, the inherited identity, the digit count). What is not: that the even-spin transversal is exactly the condition (a two-digit identity in
`W_2(𝔽_2)[C_{2n_0}]`, the same one as Γ8.5), and the general-position clause. Nothing here changes the status of (Refl-4): every tie found is a near-certificate, none a certificate.

## Γ10. The fundamental mechanism, one level deeper: the chord-ratio unit factors into Cayley transforms, the spin is the axis of a dressing, and the law is "the dressing must be centred on a point of the configuration" `[P]`/`[T]`/`[C]` (`cayley.py`)

*Continuing Γ9 symbolically. `σ` is the core point, `ζ := ζ_{16}`, `ω := ζ_8 = ζ^2`, `α := ζ + ζ^{−1} = 2\cos(π/8)`, `α' := ζ^3 + ζ^{−3}`, `αα' = \sqrt2`; the odd
`16`-gon around `σ` is `σζ^{j}`, `j` odd, and a transversal `T` keeps one of `±σζ^{j}` for `j = 1, 3, 5, 7`.*

**Γ10.1 Everything is a `\sqrt2`-component of a chord product** `[P]`. With `𝔏_± := P(±\sqrt2) = ∏_i(±\sqrt2 − y_i)` (the chord products from the two
deep-hole pairs), `a = (𝔏_+ − 𝔏_−)/2\sqrt2`, `b = (𝔏_+ + 𝔏_−)/2`, and
> `Q_1 = [(e_1 + \sqrt2)𝔏_+]_{\sqrt2}`,  `Q_2 = [(e_3 + \sqrt2e_2)𝔏_+]_{\sqrt2}`,  `𝒞^*·Q_1 = [((e_3 + 2me_1) + \sqrt2(e_2 + 2m))𝔏_+]_{\sqrt2}`,
the `\sqrt2`-component meaning the formal coefficient of `\sqrt2` in a polynomial in the `e_k` and `\sqrt2`. Hence `r = Q_2/Q_1` and `𝒞^*` are Möbius functions of
the **unit** `u := 𝔏_+/𝔏_− = ∏_i ρ(y_i)`, `ρ(y) := (y − \sqrt2)/(y + \sqrt2)` (the Lucas lane's unit equation, L2.1), with coefficients the three ends `e_1, e_2, e_3`:
`𝒞^* = [Λ'_+u − Λ'_−]/[(e_1 + \sqrt2)u − (e_1 − \sqrt2)]`, `Λ'_± := (e_3 + 2me_1) ± \sqrt2(e_2 + 2m)`. `u` is multiplicative over points, a sheet flip inverts the
point's factor (`ρ(−y) = 1/ρ(y)`), so an antipodal pair contributes `1`: **balanced or not, full orbits are invisible in `u`**; they are visible in the ends only
through `e_2`. For three points `Λ'_± = ∏(y_i ± \sqrt2)` and `𝒞^* = 0` is the tautology `u = 𝔏_+/𝔏_−`.

**Γ10.2 The chord ratio of a `16`-gon point is a product of two Cayley transforms** `[P]`. With `ψ(k) := (σζ^k − 1)/(σζ^k + 1)` (the Cayley transform of the point
`σζ^k`; `ψ(k + 8) = 1/ψ(k)`), for the point `σζ^j`:
> **`ρ(y(σζ^j)) = ψ(j − 2)\,ψ(j + 2)`** — the two neighbours at `±π/4`, the deep-hole rotations of the point.
Hence for a transversal `T = \{ε_jσζ^j\}`, `u(T) = ψ(7)^{ε_5−ε_1}ψ(1)^{ε_3−ε_7}ψ(3)^{ε_1+ε_5}ψ(5)^{ε_3+ε_7}`, **a perfect square for every transversal**, and the spin
`∏ε_j` is `+1` iff the non-zero exponents sit on `\{3, 5\}` or `\{7, 1\}` (`k + k' ≡ 0 \pmod 8`), `−1` iff on `\{1, 3\}` or `\{5, 7\}` (`k + k' ≡ 4`). With
`ψ(k)ψ(−k) = (y_σ − 2\cos(kπ/8))/(y_σ + 2\cos(kπ/8))` this gives the closed forms (`[T]` exactly):
> even, symmetric about `σ`: `u(T) = \big((y_σ − α)/(y_σ + α)\big)^2`;  even, symmetric about `iσ`: `u(T) = \big((τy_σ − α)/(τy_σ + α)\big)^2`;
> odd (symmetric about `ωσ`): `u(T) = \big((y(ωσ) − α)/(y(ωσ) + α)\big)^2`.
So **every transversal is the symmetric dressing of exactly one of the four points `σ, iσ` (even spin) or `ω^{±1}σ` (odd spin)**, and its unit is the square of
the `16`-gon Cayley transform `(y − α)/(y + α)` of that point (the chord ratio to `ζ_{16}^{±1}`, one fold above the deep holes). The spin is the choice between the
axes of the Galois reflections (`t ↦ ±1/t`, through `σ` and `iσ`) and those of the deep-hole reflections (`t ↦ ±i/t`, Γ6.3). All these units are `≡ 1
\pmod{π^{142}}`, `48` digits closer to `1` than a generic four-point unit (`π^{94}`): the dressing is nearly invisible in `u` for both spins, and the distinction
lives in the ends.

**Γ10.3 The dressed point is a one-parameter family** `[P]`. The symmetric dressing `D(σ) = σ·\{1, ζ^{±1}, ζ^{±3}\}` has
> `P_D(Y) = (Y − y)(Y^2 − αyY + y^2 − 2 + \sqrt2)(Y^2 − α'yY + y^2 − 2 − \sqrt2)`,  `y = y_σ`,
(a mirror pair `\{σw, σ/w\}` contributes `Y^2 − y\,y(w)\,Y + c_σ + c_w`), so its symmetric functions are polynomials in `y` with coefficients in `ℤ[ζ_{16}]^+`:
`e_1 = (α + α')y`, `e_2 = (2 + \sqrt2)y^2 − 4`, `e_4 = y^4 − 4y^2 + 2 = σ^4 + σ^{−4}`; and `τ` fixes `ℤ[ζ_{16}]` and sends `y ↦ τy = i(σ − 1/σ)`, so
**`τP_D(Y; y) = P_D(Y; τy)`: the family is quarter-turn-equivariant**, and `τ` on the pair `(y, τy)` is `(y, y') ↦ (y', −y)`, `y^2 + y'^2 = 4`. The `16`-gon's
cosines satisfy `∏_j(c − c_j) = c^4 − 4c^2 + 2 + κ`, `κ = σ^8 + σ^{−8}`, and `e_4(T) = s·(σ^4 + σ^{−4})` with `s` the spin, for every transversal `[T]`.

**Γ10.4 The law restated, and its exceptions explained** `[T]`/`[P]`. A configuration `\{σ, p, q\} ∪ T` with `T` a transversal of the `16`-gon around `σ` is, by Γ10.2,
either `\{p, q\} ∪ D(σ)` or `\{p, q\} ∪ D(iσ)` (even spin: **a centred dressing**, the centre `σ` resp. its quarter turn carried by the core) or `\{σ, p, q\} ∪ T(ωσ)` (odd spin:
**an uncentred dressing**, centred on a point absent from the configuration, with the configuration's own point `σ` off its axis). Γ9.5 says: the centred dressing
ties, the uncentred one does not. The partners that broke the tie (Γ9.5) all lie in the fibre `σμ_{16}` of the fold to the `8`-gon that the dressing leaves out —
`D(σ) ∪ −D(σ) = σ(\{±1\} ∪ ζμ_8)` misses exactly `σ\{±i\}` and `σζ_8^{±1,±3}` — and the data say: a partner at `±iσ` always breaks it (`7` of `7`), both
deep-hole rotations `σζ_8^{±1}` together break it, a single one need not (`D(5,−)` with `117 = σζ_8^{−1}`: tie). So the general-position clause is: **the partners
stay out of the quarter turns of the centre**, and the dressing is the only structure in the `16`-gon fibre of its centre.

**Γ10.5 The level-point form** `[P]`. With `c = Y^2 − 2` and `P = Y\,a(c) + b(c)`, `𝒞^* = −Σγ_k` over the roots `γ_k ≠ 0` of `a(c)b(0) − a(0)b(c)`, i.e.
`𝒞^* = (a_{m−1}b_0 − a_0b_{m−1})/(a_mb_0 − a_0b_m)` in the coefficients of `a, b` in `c`; for `C ∪ T` these are `a = a_CS_e − b_CS_o`, `b = b_CS_e − (c+2)a_CS_o`
with `S_T(Y) = S_e(c) − YS_o(c)`, `S_e^2 − (c+2)S_o^2 = c^4 − 4c^2 + 2 + κ`, `a_C = c + 2 + e_2(C)`, `b_C = −e_1(C)(c + 2) − e_3(C)`. For `m = 3` the two level points
`γ_1, γ_2` of the `[3/3]` interpolant are explicit in the data of Γ10.3, and the tie is `(γ_1 + γ_2) + τ(γ_1 + γ_2) ≡ 0 \pmod 4`.

**Γ10.6 What remains, in its sharpest form** `[C]`. Let `Φ(y, y_p, y_q) := 𝒞^*(D(y) ∪ \{p, q\})`, a rational function with coefficients in `ℤ[ζ_{16}]^+` (Γ10.3, Γ10.5).
The spin law is the single statement
> **`Φ(y, y_p, y_q) + Φ(y', y'_p, y'_q) ≡ 0 \pmod 4`** for `y'_i = τy_i` (`y_i^2 + y_i'^2 = 4`), the centre `y` admissible and `p, q` outside its quarter turns,
and its failure for the uncentred dressing. It is a two-digit congruence for one explicit rational function of three variables under the involution
`(y, y') ↦ (y', −y)`; the proof has to track the `2`-adic sizes of `y` (`v = 2`), `α` (`v = 16`), `\sqrt2` (`v = 32`) and the denominators `Q_1` (`v = 54`), which is
the digit bookkeeping of §66–§69 applied to this one family. Not done. Everything above it is exact.

## Γ11. Three ideas toward the general proof: the moment-closure form, the Manin–Mumford shape, and the half-fold expansion around the degenerate shadow `[P]`/`[D]`/`[C]`

*Asked to contribute ideas toward the one general proof and to say what the next intuitive step is. Each idea rests on an exact identity (given), and
each says what it would prove and what it still needs.*

**Γ11.1 The certificate is a moment closure** `[P]`. With `R := −b/a` the relativistic sum of the unpaired projections at light speed `\sqrt2` (7.2, 14.1), define the
**three-moment formula** `ρ := (e_3 + (n_1 − 1)e_1)/(e_2 + n_1 − 1)`. Then, exactly,
> **`𝒞^* = (e_2 + n_1 − 1)\,\dfrac{ρ − R}{e_1 − R}`**  (`𝒞^*Q_1 = Q_2 + (n_1−1)Q_1 = a(e_3 + (n_1−1)e_1) + b(e_2 + n_1 − 1)` and `Q_1 = a(e_1 − R)`),
so the certificate at the horizon (`n_2 = 0`) is **`R = ρ`**: the true composition of `n_1` velocities, `v_R = \tanh(Σ\operatorname{artanh} v_i) = (Σ_{k\ \mathrm{odd}}e_k)/(Σ_{k\ \mathrm{even}}e_k)`
in units `c = \sqrt2`, must equal the three-body formula `(me_1 + e_3)/(m + e_2)` (`m = (n_1−1)/2`), which is exact for three velocities and otherwise a closure of the
composition by its first three moments. The even half is `\mathrm{Tr}_{K_1/K_2}` of this. The three-pair identity is `R = ρ` for `m = 1`; §4's five-pair theorem is the
case where the constant `2(n_1 − 1) = 8` sits two folds below everything so no tie is possible; the seven-pair ties are where the constant `12 = 4·3` sits one fold
down. In this form the statement is a **moment-closure impossibility**: a configuration of `n_1 ≥ 5` velocities on a `2`-power polygon cannot have its full composition
determined by its first three moments through the three-body law — unless it is degenerate, where it does so by merging.

**Γ11.2 The shape of the theorem is Manin–Mumford for the torus** `[P]` (Laurent's theorem) / `[D]`. The configuration is a point `(σ_1, …, σ_{n_1}) ∈ 𝔾_m^{n_1}`, torsion of
`2`-power order, and the even half `\mathrm{Tr}(𝒞^*) = 0` is a subvariety `V`. By Laurent's theorem (Lang's conjecture for tori) the torsion points of `V` lie in finitely
many torsion cosets of subtori contained in `V`. The subtori we know in `V` are the merge cosets `\{σ_l = −σ_i, σ_r = −σ_q, …\}` down to three points, where `𝒞^*`
reduces by 7.5 and the trace of a cosine vanishes. **So the theorem to prove has exactly the shape "the only torsion cosets in `V` are the merge cosets": no isolated
exceptional coset.** Laurent's theorem is a finiteness statement, not an exclusion; the `2`-adic tower is what can exclude: the `2`-power torsion points accumulate
at `1` in the `2`-adic disc, the certificate function is analytic there (§23), and an exceptional coset would be a `2`-adically isolated zero of a function whose
zeros we count by the Boolean order and place by the carries. The near-certificates of Γ3 are the torsion points of `V`'s complement closest to it, and they are
the lifts of merge cosets one fold down — consistent with "no exceptional coset": they sit next to the known subtori, not elsewhere.

**Γ11.3 The next intuitive step: expand around the degenerate shadow in half-fold units** `[P]` (structure) / `[C]`. Every near-certificate found is a configuration
of quarter-turn couples plus a lone point, i.e. a lift of a fold that is merge-degenerate (Γ9.3). Let `D_0` be the degenerate configuration obtained by replacing
each couple `\{σ_c, ε_ciσ_c\}` by the antipodal pair `\{σ_c, −σ_c\}`; there `Q_1 ≡ 0` and `G'' ≡ 0` identically (three merges leave one point, for which `Q_1 = 0`).
The deformation from `D_0` to `ℍ` moves the second point of each couple from `−σ_c` to `ε_ciσ_c`, and in the `y`- and `z`-coordinates the displacements are
> **`δ_c = e_1(c) = (1 + ε_ci)(σ_c − ε_ci/σ_c)`,  `δ'_c = i(1 + ε_ci)(σ_c + ε_ci/σ_c)`,  both `∈ (1 + i)𝒪`, `v = 34`:**
half a fold plus one chord. Hence `G''(ℍ) = Σ_{|α| ≥ 2} (δ, δ')^α ∂^αG''|_{D_0}/α!`, a **Taylor expansion of the certificate around its degenerate shadow whose
successive orders are separated by half a fold** (`v ≥ 34|α|`), with coefficients that are derivatives at a merge-degenerate configuration, where every quantity
is explicit by merge invariance (the first order of `Q_1` along one couple is `∏_{c'≠c}(2 − y_{c'}^2)·(y_L^2 − y_c^2)·δ_c`, the three-point `s_{21}`). The
orientations enter only through the units `1 + ε_ci`, and **the square's parity is the phase of the cross term of its two couples**: `(1 + ε_Ai)(1 + ε_Ci) = ±2i`
for even spin, `2` for odd — a quarter-turn phase on the leading mixed derivative, which is exactly the kind of datum a `τ`-trace sees. Two consequences, if the
expansion is as clean as its first terms: **(i) the excess of the horizon value over the Boolean order is bounded by half a fold per couple**, because a tie
between consecutive orders needs the Boolean coefficients to differ by a half-fold coincidence (on the failing fold the excess is `≤ 32 = n/2` per regime and
`≤ 64 = n` in all, with two couples in the square); **(ii) an exact certificate would need every order to cancel**, i.e. all derivatives at `D_0` along the
couple deformations to vanish, which is a polynomial condition on the degenerate shadow alone and can be checked there. This is the quantitative form of "no
coincidence without symmetry": the only way to cancel many digits is to be close to a symmetric configuration, closeness is measured in half-folds by the
couples, and a non-degenerate configuration is at a positive distance.

**Γ11.3' The expansion computed** `[T]` (`expand.py`: the certificate `G = Q_2(y)Q_1(w) + Q_2(w)Q_1(y) + 12Q_1(y)Q_1(w)`, `w = iz = τy`, expanded in a formal
scale `λ` on the displacements, exactly, in `ℤ[ζ_{128}]`). On the fold of Γ3: `G_0 = G_1 = 0`; `v(Q_{1,k}) = 54, 82, 118, 146` and `v(Q_{2,k}) = 90, 110, 122, 150, 186, 214`
for `k = 1, 2, …` (orders spaced by `28`–`36`, half a fold); and
> `v(G_k)`, `k = 2 … 10`: **even lift: `244, 228, 268, 284, 316, 356, 396, 412, 444`; odd lift: `228, 228, 268, 284, 316, 356, 396, 412, 444`.**
So the parity acts on the **second order only** (`v(G_2(even) ∓ G_2(odd)) = 228`, all higher orders agree to `252` and beyond): even parity has an internal
cancellation of `G_2` to `244`, odd parity does not, and then `G_2` ties with `G_3` at `228`, the pair cancels to the level `268` of `G_4`, ties again, and the sum
stops at `276 = v(G'') + 64`. Flipping couple `B`, or both `A` and `C`, changes nothing. **The near-certificate is a two-stage tie between consecutive orders of the
half-fold expansion**, and an exact certificate would need the cascade to run through all nine orders. Since `Q_1(D_0) = Q_2(D_0) = 0`, the pure second derivatives
vanish and `G_2 = Σ_{c,c'}M_{cc'}δ_cδ'_{c'}` with `M_{cc'} = p_cq'_{c'} + p'_{c'}q_c + 12q_cq'_{c'}` in the first derivatives `q_c = ∂Q_1/∂(\text{second point of } c)|_{D_0}
= (2 − y_{c'}^2)(2 − y_{c''}^2)(y_L^2 − y_c^2)` (checked) and `p_c = ∂Q_2|_{D_0}`, primes on the sine side: a `3 × 3` bilinear form in the couples' displacements whose
entries are three-point quantities.

**Γ11.3'' Where the parity sits in `G_2`** `[T]` (`second.py`). The bilinear form reproduces `v(G_2) = 244 / 228` exactly. Its diagonal vanishes identically
(`M_{cc}δ_cδ'_c = 0` for every couple: a shadow identity), the square's own cross terms `(A, C) + (C, A)` have valuation `252` in **both** parities, and the four
terms coupling the square to the third couple `B`, each of valuation `128`, sum to `244` (even) or `228` (odd). So the parity is not the phase of the square's cross
term (that was my guess in Γ11.3); it is **the relative phase of the two square couples' couplings to the rest of the configuration**: `δ_C/δ_A` is the eighth
turn `ω` for equal orientations and `ω^{−1}` for opposite ones (`(1 + ε_Ci)/(1 + ε_Ai) ∈ \{1, −i\}` and `σ_C = ωσ_A`), a mirror image, which is the centred/uncentred
distinction of Γ10.4 seen from the shadow. The first derivatives at `D_0` have `v(q_A, p_A) = (28, 40) = v(q_C, p_C)`, `v(q_B, p_B) = (20, 56)`, equal on the sine side.

**Γ11.5 Octaves and induction: what holds and what does not** `[T]`/`[P]`/`[X]` (`induct.py`). *Asked to attempt octaves and recursion.* Two inductions
were tried.
(a) **Induction on the number of pairs through the zeroth order** `[X]`. Since `G''(D_0) = ∏_c(−c_c^2)·G''(ℍ')` exactly (`ℍ'` the reduction, `c_c` the merged
cosines), one hopes `v(G''(ℍ' ∪ \text{couple})) = 8 + v(G''(ℍ'))` when `ℍ'` is non-degenerate. False: on eight random five-point `ℍ'` plus a couple at horizon `64`
the difference is `8, 8, 8, −16, −8, 0, 32, 40`. The zeroth order (`8c + v(G''(ℍ'))`) and the first order (`34 + v(∂G''(D_0))`, with `Q_1(w)(D_0) ≠ 0` now) are of
the same size and mix; the expansion separates orders cleanly only when the reduction is degenerate (`n_1' ≤ 3`), which is the family of the near-certificates.
The orientation of the added couple does not matter (`92` both ways).
(b) **The octave law for the sheets on the first digit** `[P]`+`[T]`. Modulo `2` a sheet flip multiplies `y_i` by `t^n = (1 + x)^n ≡ 1 + x^n`, hence
> **`\bar G(b) ≡ \bar G_0 + x^n Σ_i b_i\,\bar D_i\bar G_0 \pmod{x^{2n}}`**, `D_i = y_i∂/∂y_i`, the same Euler operators as in the mod-`4` law of Γ8.4
(and modulo `4` the flip is `1 + 2x^{n/2}·u + x^n`: the same correction enters digit `r` at degree `n/2^{r−1}`, one octave lower per digit — the staircase of
68.1 as a statement about one polynomial). So the first digit at degrees `[n, 2n)` is the fold's shadow plus one octave times the sheet derivatives. On the fold of
Γ3: `\operatorname{ord}\bar G_0 = 164`; `\operatorname{ord}(\bar D_i\bar G_0) = 100` for each of the four square points, `132` for the couple's two, `180` for the lone
point; flipping a square point gives `\operatorname{ord}\bar G(e_i) = 212, 228, 196, 196`, the others leave `164`. **The Boolean form of the parity law:
`x^n\bar D_i\bar G_0 ≡ \bar G_0 \pmod{x^{h_2 + n}}` for every point of the square** — the Euler derivative of the shadow along a square point, shifted by one octave,
reproduces the shadow to `32` digits beyond its order (`196 = h_2 + n`), and the odd lifts' Boolean order is pinned at or above `h_2 + n` because of it. This is
the first-digit shadow of Γ8.4's `2(D_kr)^+ ≡ −r^+`, now a purely Boolean (Lucas) identity in `𝔽_2[x]` about one fold, and the natural object for an octave
induction: the sheet-correction polynomial `\bar D_i\bar G_0` is a property of the fold, and a tie at horizon `n` is the resonance `\operatorname{ord}\bar D_i\bar G_0 = w_0 − n`.
(c) **Bounding the cascade (peer lane's idea, recorded)** `[D]`. Two lattices of orders meet in a tie: the displacement orders of Γ11.3' (spacing `≈ n/2 + 2`) and
the universal half-fold digits of `2/π^n = −1 + aπ^{n/2} + bπ^{5n/4} + …` (spacing `3n/4, n/2, 3n/8, …`); the `+2` drifts the configuration's orders off the universal
ones by two per stage, so coincidences at consecutive stages can only persist for a bounded number of stages. Making it precise on the closed form of `M_{cc'}`
is the finite check per stage that would bound the cascade length `L` in `v(G'') ≤ w_0 + L·n/2`.

**Γ11.4 What to do next, concretely** `[D]`. (a) Compute the first two non-vanishing orders of the expansion of Γ11.3 for the fold of Γ3 symbolically (the
derivatives at `D_0` are three-point quantities) and check that they reproduce `164` (even) and `196` (odd) with the parity as the phase `±2i` against `2`. (b) Prove
the general bound (i) by showing the order-`k` coefficient at `D_0` has Boolean valuation at least that of the order-`(k+1)` coefficient minus half a fold — a
statement about merge-degenerate configurations only. (c) Combine with Γ11.2: the merge cosets are the known subtori, the half-fold expansion is the local
structure of `V` near them, and a theorem "no torsion point of `V` outside the merge cosets" would follow from (ii) at every degenerate shadow. The prize is not
proved.

## Γ12. The Boolean resonance by Lucas: the shadow is a square, its order is a balance count on one set of integers, and the flip moves the first imbalance up one bit `[P]`/`[T]` (`lucas1.py`, `lucas2.py`, `lucas3.py`)

*Asked to prove the Boolean resonance identity of Γ11.5 symbolically by Lucas. Work in `𝔽_2[t]/(t^{256} + 1) = 𝔽_2[x]/(x^{256})`, `t = 1 + x`, horizon `64`,
balanced lifts in `(−64, 64]` unless stated; `\operatorname{ord}` is the `x`-adic order. Lucas: `t^k = Σ_{a ⊆ k}x^a` (bitwise sub-masks of `k \bmod 256`), so the
coefficient of `x^a` in a `0/1` Laurent polynomial is the parity of the number of its exponents containing the mask `a`.*

**Γ12.1 The shadow is a perfect square** `[P]`. All exponents of `G''` are `≡ 2 \pmod 4` (§63, `G'' = t^2H(t^4)`) and `G''(1/t) = −G''(t)`, so over `𝔽_2` the shadow is
mirror-symmetric with exponents `2m`, `m` odd, and by Frobenius
> **`\bar G = Y^2`, `Y := Σ_{m ∈ M}t^m ∈ 𝔽_2[t]/(t^{128} + 1)`, `M` a mirror-symmetric set of odd residues mod `128`;  `\operatorname{ord}\bar G = 2\operatorname{ord} Y`.**
When `w_0 ≥ 128` the shadow is also `≡ 0 \pmod{1 + t^{128}} = x^{128}` (its fold to the `128`-gon vanishes), `M = M_0 ∪ (64 − M_0) ∪ (64 + M_0) ∪ (128 − M_0)`, and
`Y = x^{64}·Σ_{m_0 ∈ M_0}y_{m_0}` with `y_m := t^m + t^{−m}`: **the square root of the shadow is a sum of `y`-values at a small set of odd exponents.** For the fold of Γ3:
`M_0 = \{7, 9, 11, 13, 17, 19, 27, 31\}` (even lift, `|M| = 32`) and `\{5, 9, 11, 13, 15, 17, 19, 21, 23, 27\}` (odd lift, `−15` for `49`; `|M| = 40`).

**Γ12.2 The order is a balance count** `[P]`. Pair `t^m` with `t^{128−m}`: for odd `m`, the bits `1 … 6` of `128 − m` are the complement of those of `m` and bit `0` is
`1`. Hence `[a ⊆ m] + [a ⊆ 128 − m] = [α ⊆ j] + [α ∩ j = ∅]` with `j := (m − 1)/2` (bits `0 … 5` of `j` are bits `1 … 6` of `m`) and `α := ⌊a/2⌋`, and bit `0` of `a`
is irrelevant. With `J := \{(m − 1)/2 : m ∈ M, m < 64\}` and
> **`N_J(α) := \#\{j ∈ J : j\ \text{is constant on the mask } α\}`** (all ones or all zeros on the bits of `α`),  **`\operatorname{ord}\bar G = 4·α_{\min}(J)`, `α_{\min} := \min\{α : N_J(α)\ \text{odd}\}`.**
`[T]`: on the base lift and all seven single flips of the fold, and on the generic `[61,53,13,−39,−31,5,−27]` (`92 = 4·23`), the formula is exact; with the `x^{128}`
factor `J = J_0 ∪ (31 − J_0)`, `J_0 = \{(m_0 − 1)/2\}`, and `α_{\min}` carries bit `5`.

**Γ12.3 The proof for the fold, and the resonance** `[T]` (the balance tables are the proof). Even lift (`+49`): `J_0 = \{3,4,5,6,8,9,13,15\}`; `N_J(α)` is even for every
`α < 41` and `N_J(41) = 5`: `\operatorname{ord}\bar G = 164`. Odd lift (`+113`): `J_0 = \{0, 3, 6, 9, 12, 15\}` — the multiples of three — `N_J(α)` even for every `α < 49`,
`N_J(49) = 5`: `\operatorname{ord}\bar G = 196`. (In the balanced convention `−15`, `J_0 = \{2,4,5,6,7,8,9,10,11,13\}`, `α_{\min}(J_0) = 17`, same order; the exponent set depends
on the lift modulo `256`, the order does not.) The other square flips: `J = \{2,5,10,13,18,21,26,29\}`, `α_{\min} = 57` (`228`); `\{0,2,3,12,13,15,…\}`, `49` (`196`);
flipping `1` gives `53` (`212`); the couple's and the lone point's flips leave `α_{\min} = 41`. Reading: `α_{\min} = 41 = 101001` for the even lift has bit `3`, the quarter-exponent
`8` of the square's second couple; the odd lift is **balanced on every mask through bit `3`** and its first imbalance `49 = 110001` sits at bit `4`, the sheet bit
(`k ↦ k + 64` is `κ ↦ κ + 16` on the quarter-exponents `κ = (k−1)/4`). **The resonance is the first imbalance of the derived set `J` moving from the fold's own bits
to the sheet's bit, one octave up**: `4·(49 − 41) = 32 = 196 − 164`. In the peer lane's words: the imbalance vector balances one further binary digit.

**Γ12.4 The ladders modulo `2`, in closed form** `[P]` (checked exactly). With `c_i := y_i^2 = t^{2k_i} + t^{−2k_i}` (the point one fold down; Frobenius),
> **`\bar Q_1 = Σ_i c_i\,e_5(\hat y_i)`,  `\bar Q_2 = Σ_{|A| = 3}c_A\,e_3(\hat y_A)`,  `\bar G = Σ_{i, A}c_ic_A\,⟨e_5^{(i)}, e_3^{(A)}⟩`,  `⟨f, g⟩ := f_{[1]}g_{[1]} + f_{[3]}g_{[3]}`,**
(`e_1e_6 = e_7Σ_{i,j}y_i/y_j` and `7 ≡ 1`; `e_3e_6 = e_7(5e_2 + Σ_{A, j∉A}∏_Ay/y_j)`), so modulo `2` the certificate is a sum over a point and a triple of the folded
point times the folded triple times the Boolean class product of the complementary elementary functions, and its root is `S = Σ_{i,A}y_iy_A\sqrt{⟨e_5^{(i)}, e_3^{(A)}⟩}`.
The decomposition does not localise the leading mask: the root terms have orders `22 … 58` against `\operatorname{ord} S = 82`, and `137` of the `245` terms carry it; the
balance is a global cancellation among them.

**Γ12.5 Status.** Proved: Γ12.1, Γ12.2, Γ12.4 for every configuration; Γ12.3 for this fold by the exhibited tables (a finite, inspectable proof). Not done: a closed form of
`J` (equivalently of `\sqrt{\bar G}`) from the quarter-exponents `κ_i`, which would make Γ12.3 a theorem for every lift of every fold; the natural route is the root
`S = Σ y_iy_A\sqrt{⟨…⟩}` with the `c_i` as Frobenius images of the configuration. The prize is not proved.

## Γ13. The intuition of the core problem: one equation that is really `n` equations, virtual orbits that must be real, the quarter turn's almost-fixed points, the five-pair law as a universal upper bound, and the trace that is not a criterion `[P]`/`[T]`/`[D]`/`[C]` (`census64b.py`, exact band sums; `anal.py`)

*Asked to understand the intuition of the core problem. Nothing below is new mathematics except Γ13.5–Γ13.6 (two census facts); the rest puts
the known forms in the order in which they explain each other. Plain words first, the exact statement after.*

**Γ13.1 The problem, three ways** `[P]` (10.1–10.4, §3, §5, Γ1, L10). *(i) In the code.* A reflection-fixed codeword is a polynomial in
`X = \cos θ`; the word `ϱ_γ` is fixed; a close codeword agrees with it on `H + 1` of the `2H` nodes. (R4″): *if the interpolants of `σ·T_4` on an
agreement set `K` and on its mirror image `−K` take the same value at the deep hole `X = \cos π/4`, they are equal.* One scalar equation on the left,
a whole polynomial identity on the right. *(ii) In the configuration.* Complete the agreement set by three virtual mirror pairs so that the
`2H + 8` points are balanced to third order (`P_1 = P_2 = P_3 = 0`, as a regular polygon); let `Π` be their polynomial. The certificate is
**`Π(ω) = Π(−ω)`, `ω = ζ_8`**: the completed configuration has equal product of distances to the two antipodal deep holes; equivalently the odd part
of `Π` vanishes at the four deep holes; equivalently one weighted sum of the odd harmonics, `Σ_{k \text{ odd} ≥ 5}P_kω^{−k}/k = 0`. The claim is that
this forces **every** odd harmonic to vanish, i.e. the completed configuration is centrally symmetric. *(iii) In the polynomial.* Eliminating the
full orbits by the quarter turn: `Φ_{n_1}(ζ^{k_1}, …, ζ^{k_{n_1}}) ≠ 0` for every admissible `k` — the Galois form being `𝒞^*(ℍ) ∉ ζ_n·ℚ(ζ_{n/2})`
(Γ1): *the cosine sum that the full orbits would have to supply is never of the quarter-turn-odd type that every actual full-orbit sum has.*

**Γ13.2 Why one equation can force everything: it is not one equation** `[P]`/`[D]`. Over `ℂ` one equation in `n_1` free positions has solutions
(the archimedean near miss of §6, `7.7·10^{−4}`); over `𝔽_p` it has solutions at rate `≈ 1/p^f` (the accidents, 70.3). The claim is special to
`ℤ[ζ_{2n}]`, where the minimal polynomial of `ζ_{2n}` is `t^n + 1` and **a vanishing integer combination of `2`-power roots of unity is a sum of
antipodal pairs** (L10.1). So `G''_C(ζ) = 0` is not one equation but **`n` of them**, `D_r = 0` for `r < n` — the reduced imbalance vector: on every
corner of the polygon, the signed number of monomials of `Φ` landing there equals the number landing on the antipodal corner. The scalar equation of
Γ13.1 is the shadow of a combinatorial statement: *the exponent count of the certificate is antipodally symmetric.* This is the whole content of
"no non-symmetric coincidences in characteristic zero", and it is why nothing archimedean (inequalities, signs, one embedding) can prove it (10.6).

*The pattern picture.* `Φ_{n_1}` is a fixed cloud of weighted lattice points `α ∈ ℤ^{n_1}` (`|α_i| ≤ 4`, `Σα_i ≡ 2 \pmod 4`, coefficients in `ℤ[i]`); a
configuration is the linear map `α ↦ α·k \pmod{2n}` projecting the cloud onto the polygon; a certificate is a projection under which the cloud is
antipodally balanced. Two regimes. At small horizons the cloud wraps around the polygon many times (`422` monomials on `128` corners at horizon
`64`), balance is a system of `n` signed subset sums, and only a census decides — done at `32` and `64` (Γ3). At large horizons the cloud has far fewer
points than there are corners, so balance must pair the monomials one by one by **small-coefficient linear relations among the `k_i`** — a torsion
coset, present at every horizon, cut out by the collision pattern (L10.2; the theorems lane's Θ4 turns this into a dichotomy with an explicit horizon
bound). The degenerate relations `k_l ≡ k_i + n` are the only ones known to balance the cloud, and they do so because of the merge rule.
*Uniformity.* At the prize `n_1` ranges up to `N/2 − 1`, so a finite computation per `n_1` settles nothing; the only tool uniform in `n_1` is the merge
rule `Φ_{n_1}(…, y, −y) = −(y^2 − 2)^2Φ_{n_1−2}`, and a proof has to be an induction through it.

**Γ13.3 Where the degenerate solutions come from: a rectangle in disguise, and virtual orbits that must be real** `[P]`/`[D]`. The reflection class
cannot see a Klein orbit: an inscribed rectangle sits in `𝔽` and enters only through its doubled cosine `c_j`, a quarter-turn-odd number. Two unpaired
chords that form a rectangle (an antipodal pair) are a Klein orbit in disguise, and the merge rule `𝒞^*(…, y, −y) = 𝒞^*(…) − (y^2 − 2)` is exactly the
bookkeeping that moves it to the other side of the equation. With three chords the condition on the chords is empty (`Φ_3 ≡ 0`): three is the number
of virtual pairs, the excess `M − 1` of the universal curve over the code (11.1), and three free chords can always absorb a three-parameter balance.
Hence the degenerate certificates are *configurations with at most three honest chords and rectangles in disguise*, and (Core₂) says there are no others.
In the level-point form (7.2, Γ10.5): `𝒞^* = −Σ_kγ_k` over the `m − 1` points `γ_k ≠ 0` where the relativistic sum `R` of the chords at light speed
`\sqrt2` takes its deep-hole value — the **virtual orbits** of the configuration — and the certificate `𝒞_𝔽 + Σγ_k = 0` says *real orbits and virtual
orbits balance*. A merged pair is a virtual orbit that is real (its `γ` is its own `c_j`, 7.5). So the theorem reads: **the virtual orbits of a
configuration have a quarter-turn-odd cosine sum only when they are real orbits.** For five chords there is one virtual orbit and the sentence is §4.

**Γ13.4 Why near-certificates exist: the certificate is odd under the quarter turn, and the near-certificates are its almost-fixed points** `[P]`/`[D]`.
`G''_{τC}(t) = G''_C(it) = −G''_C(t)` (Γ2.1 with `c = τ`): the certificate is an **odd function of the configuration** under the quarter turn, and
an odd function is small near the fixed locus of its symmetry. A configuration with an odd number of chords is never `τ`-fixed; the nearest to fixed
are `(n_1 − 1)/2` quarter-turn couples `\{σ, iσ\}` plus one lone point: `τ` maps each couple to `\{iσ, −σ\}`, exact on one point and one fold off on the
other (`v(σ − (−σ)) = v(2) = n`), and moves the lone point by half a fold (`v(iσ − σ) = n/2`). **The failing fold `\{1,33\}\{17,49\}\{5,37\} + 9` of Γ3
is exactly this shape**, and 2-adically `τC = C` to within half a fold. The naive estimate `G(C) = −G(τC) ≈ −G(C)`, hence `2G(C) ≈ 0`, loses a whole fold
through the `2` and proves nothing; the real mechanism is the tie of Γ8–Γ9: `r = Q_2/Q_1` is almost `τ`-invariant, its trace `r + τr` is `2r` plus a
correction, and the certificate asks the `K_2`-component of `r` to equal the rational number `−(n_1 − 1)` — the near-certificates achieve this to three
binary digits (content `3`, L11), and the Lucas resonance (Γ12) is how the sheet bits, invisible to the fold, are nevertheless read at the fourth.
In the pattern picture: couples are the relations `k_l ≡ k_i + n/2`, one fold weaker than the degenerate `k_l ≡ k_i + n`, and they balance the cloud
modulo `8` instead of exactly.

**Γ13.5 The quantitative form of the intuition: the five-pair law is a universal upper bound** `[T]`/`[C]` (`census64b.py`, orbit censuses with the pair
sum recorded). Put `P(C) := Σ_{i<l}2^{v_2(k_i − k_l)} = v\big(∏_{i<l}(σ_i + σ_l)\big)` — the pair sum, the valuation of the merge product at the
configuration; it is a fold invariant (a sheet lift never changes `v_2(k_i − k_l) < \log_2 n`) and a Galois-orbit invariant.
> **(Ł)** `v_n\big(G''_C(ζ_{2n})\big) ≤ P(C) + B(n_1)` for every admissible configuration at every horizon: *the torsion points approach the zero set of
> `Φ_{n_1}` no faster than they approach the merge divisors* — a `2`-adic Łojasiewicz inequality of exponent one against the degenerate locus.
`[T]`: for `n_1 = 5` it is §4's identity with `B = 20`: `w_0 − P = 20` on all `112` orbits at horizon `32` **and on all `4368` orbits at horizon `64`**
(every `w_0 ∈ \{84, …, 180\}`, every `|d| ∈ \{1, 3, 5\}`; the law had been checked at `32` only). For `n_1 = 7` at horizon `32`: `P = 144` and `w_0 = 108`
on all `64` orbits (every seven-pair configuration of the `32`-gon is seven of the eight eighth-turn positions, with the same pair structure), so
`w_0 − P = −36`. For `n_1 = 7` at horizon `64` (all `45\,760` orbits): `w_0 − P` takes the values `−100, −92, −84, −76, −68, −60, −52, −44, −36` on the `45\,728` passing orbits
(where `v = w_0`), and `−36, −20, −12, −4, 20` on the `32` failing orbits (where `v ≠ w_0`: the two orbits with `w_0 − P = 20` have `w_0 = 252` and horizon value
`v = 196`, Γ3.3′). With the true horizon value, **`v − P ≤ −4` on every orbit** (attained on the failing lifts with `v = 228`, `P = 232`) **and `v − P ≤ −36` on
every passing orbit**. So (Ł) holds with `B = 20` on every configuration of five or seven pairs at horizons `32` and `64`, and for seven pairs with `24` to spare.
The rigidity lane's sharper form (proxigap-21, R5): `v ≤ \max_S V_S` over five-point subsets `S`, `V_S := Σ_{\text{pairs} ⊂ S}2^{v_2(k_a−k_b)} + 36` (the five-pair
certificate with the other two pairs merged) — checked here on the census: no passing orbit violates it (margin `\max_SV_S − w_0 ∈ \{8, …, 72\}`), and on the failing
orbits `\max_SV_S = 196` exactly, so the failing lifts with roots on the horizon (`v = 212, 220, 228`) violate it and those with roots beyond (`v = 196`) sit on it.
What (Ł) would give: `(Core₂)` at every horizon with no digits (`v < ∞`), and the shallow regime for free (a typical configuration at the prize horizon has
`v_2(k_i − k_l) = 2` for half its pairs and `P ≈ 42\log_2 n ≪ n`, so `v < n`: content `0`). What it is: *sharper* than `(Core₂)`, not weaker — the content
bound is equivalent to `(Core₂)` by the product formula (§97.5, Θ6.1) and (Ł) implies both — so it is not an intermediate step but a **target with an
induction shape**: for five pairs its proof is the factorisation, one merge divisor at a time, and the natural general proof is an induction on `n_1`
through the merge rule that tracks the distance to each merge divisor; the only configurations that can threaten it are those whose small relation
lattice contains non-pair vectors (the linked vectors of the theorems lane's Θ5.2′, e.g. `(e_{37} − e_5) − 2(e_{17} − e_1)` on the failing fold), and
(Ł) says these never add more than `B`.

**Γ13.6 The trace is not a criterion** `[T]` (`census64b.py`, exact integer band sums, validated against the unfolded `ℤ[i]` certificate on every orbit
at horizon `32`). The `2`-adic lane's one-integer test (§98.3): `\mathrm{Tr}_{L/ℚ}(Z) = (n/16)Σ_{r<n}D_r`, with `Z ≠ 0` whenever the trace is nonzero.
**It vanishes:** on `5` of the `112` five-pair orbits at horizon `32` (`[−31,−27,−15,9,29]`, `[−31,−27,−11,−3,9]`, `[−31,−27,−11,13,25]`,
`[−31,−23,−11,−7,−3]`, `[−31,−23,−11,−7,5]`), on `59` of the `4368` five-pair orbits at horizon `64`, on `0` of the `64` seven-pair orbits at `32` and on
`68` of the `45\,760` seven-pair orbits at `64`. (Steep) holds on every one of them, so `Z ≠ 0` with `\mathrm{Tr}\,Z = 0`. The zero-trace orbits are
ordinary (`w_0` from `84` to `148`, every `d` from `−3` to `5`); their imbalance vectors are small and sum to zero by a signed subset-sum coincidence
(e.g. `D = (4, 4, −8, −8, 4, 4)` on `r = 6, 10, 14, 18, 22, 26`), the vanishing locus of a linear functional on the imbalance space — a union of cells of the
collision arrangement, not a torsion coset. `[D]`: every "one number" criterion — trace, norm (28), the first collapse coefficient — is a linear or
multiplicative functional of the imbalance vector and can vanish on `Z ≠ 0`; the statement is about the vector, which is why it is `n` equations (Γ13.2).

**Γ13.7 What the intuition says the proof needs** `[D]`. (a) The problem is the classification of the balanced projections of one fixed cloud, uniform
in `n_1`; the merge rule is the only uniform tool, so the proof is an induction on `n_1` through one antipodal pair at a time, in which the step must
control not the certificate but its **distance to zero relative to the distance to the merge divisor** — i.e. (Ł), whose five-pair case is the
factorisation. (b) The step has a concrete first instance: on the failing fold the excess `v − P` is `−20, −12, −4` on the lifts with attached roots (`v = 212, 220, 228`) and `−36` on those with roots beyond the
horizon (`v = 196`), all `≤ 20` with room to spare; the statement to prove there is that the linked relation `(e_{37} − e_5) − 2(e_{17} − e_1)` contributes at most `B` beyond the couples — a
computation on one fold with the sheet character as the only variable, which the half-fold expansion of Γ11.3 is set up to do. (c) The quarter-turn
oddness (Γ13.4) suggests the right coordinates: write `G'' = −N(Q_1)Ψ` with `Ψ = −\tfrac12\mathrm{Tr}_{K_1/K_2}(𝒞^*)` and expand `𝒞^*` in the distance of
`C` to `τC`; the near-certificates are the first order of that expansion, and (Ł) is the claim that the expansion has no zero of infinite order off
the merge divisors. **The prize is not proved.**

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## Γ14. A proof idea: the Newton polytope of the universal certificate, computed; the face lemma turns the structured families into a finite problem on edges and 2-faces, and the exact support is now available `[P]`/`[T]`/`[D]`/`[C]` (`newt.py`, `faces7.py`; the face lemma is the theorems lane's Θ11, found independently the same hour)

*Asked for a smart idea for the proof. This section records the one I would bet on, the computation that makes it concrete, and what it does not yet do.*

**Γ14.1 The idea** `[P]` (face lemma) / `[D]` (the plan). The problem is about torsion points on one fixed hypersurface `X = \{Φ_{n_1} = 0\}` (L9.3, Θ0), and
Lang–Laurent splits them into *positive-dimensional torsion cosets inside `X`* (structured families, the same at every horizon) and *finitely many sporadic
points* (bounded horizon). The families are the danger at the prize size, and for them there is a tool with no `2`-adics in it: **if `Φ` vanishes on a torsion
coset `ζ_0T` of the subtorus `T` with relation lattice `Λ`, then for every `ℓ ∈ Λ^⊥` the face polynomial `Φ_ℓ` (the monomials maximising `ℓ·α`) vanishes on `ζ_0T`
as well** (write `σ = ζ_0e^{sℓ + θ}` and let `s → ∞`). A vertex cannot vanish, so the face `F` exposed by a generic `ℓ ∈ Λ^⊥` has dimension `≥ 1`, its direction space
lies in `Λ_ℝ`, and `Φ_F` — a polynomial in `\dim F` variables — must vanish at a torsion point of bounded order (the image of `T` under the characters of `F` is
finite). For an edge of lattice length `L` with direction `v` this says the edge polynomial `Σ_{j≤L}c_ju^j` has a cyclotomic factor of `2`-power order `d ≤ 2L`:
`σ^v = ζ_d` on the family. **So the classification of structured families is a finite computation on the edges and `2`-faces of `𝒩 := \mathrm{conv}(\mathrm{supp}\,Φ_{n_1})`**,
and the conjecture (MR) is that every edge or `2`-face through which a family can pass carries a pair direction `e_i − e_l` with a root `σ_l = −σ_i` — the merge
relation, which admissibility forbids. The sporadic points are then the only thing left, and they live at horizons dividing the `2`-part of the index of a
full-rank lattice of collision vectors (Θ4.2); the census at `64` covers horizons `≤ 64`.

**Γ14.2 The support, computed exactly** `[T]` (`newt.py`; `Φ_{n_1}` built as a polynomial of degree `≤ 2` in each `y_i` and each `w_i`, then converted variable by
variable to `σ_i^{±1}`; coefficients in `iℤ`). `n_1 = 5`: `8\,602` monomials; `n_1 = 7`: **`442\,514` monomials**, all with `Σα_i ≡ 2 \pmod 4`, `|α_i| ≤ 4`, total degree in
`[−14, 14]`, `2\,325` monomials of degree `14`. Face sizes in the directions `ℓ ∈ \{−1,0,1\}^7` (by the counts of `+1, −1` entries): `e_1`: `17\,898`; `e_1 + e_2` and
`e_1 − e_2`: both `3\,112` with maximum `7` (no monomial has `α_1 = α_2 = 4` or `(α_1, α_2) = (4, −4)`); `(1,1,1,1,1,1,1)`: `2\,325`; the smallest faces in these directions
have `30` (`(1,5)`), `40` (`(2,4)`) and `42` (`(3,3)`) monomials. The support has `624` sorted types, and **the vertices of `𝒩` exposed by descending directions are the
twelve types `(4,3,2,2,2,1,0)`, `(4,3,2,2,2,0,−3)`, `(4,3,2,2,0,−2,−3)`, `(4,3,2,0,−2,−2,−3)`, `(4,3,0,−2,−2,−2,−3)`, `(4,0,−1,−2,−2,−2,−3)` and their negatives** — a ladder
in which the `2`-entries flip to `−2` one at a time, with the top vertex `(4,3,2,2,2,1,0)` of degree `14` (the theorems lane's hand count predicted `(4,3,3,2,…)` of
degree `16` before the quarter-turn kill; the surviving top vertex is this one).

**Γ14.3 Two faces tested** `[T]` (`faces7.py`). (i) *A point at infinity is not a merged pair.* The `e_1`-face `F_1 := [σ_1^4]Φ_7` (`17\,898` monomials in the other six
variables) vanishes when the other six contain **two** antipodal pairs and not when they contain one (`|F_1| = 5.8, 44, 6·10^{−13}, 7·10^{−13}` for `0, 1, 2, 3` pairs): the
same degeneracy threshold as `Φ_7` itself. For `n_1 = 5` the `e_1`-face (`452` monomials, the size of the cofactor `𝒮`) vanishes with one pair, as the factorisation
predicts. So the induction "send one point to infinity" does not lower the threshold; the face in a pair direction `e_i − e_l` is where the merge structure must sit.
(ii) *No corner.* `F_{12} := [σ_1^4σ_2^{−4}]Φ_7 = 0`: the directions `e_1 ± e_2` expose faces of maximum `7`, not `8`, i.e. the polytope recedes from the cube's corner
exactly along the pair directions — the "receding past killed vertices" that the theorems lane reads as the Łojasiewicz constant.

**Γ14.5 Faces extracted, and the near-certificate family excluded at every conductor** `[T]` (`faces7b.py`; the directions are the theorems lane's Θ11.5
requests). Faces of `𝒩(Φ_7)` exposed by lattice directions `ℓ`, written relative to their base monomial, `u_{il} := σ_i/σ_l`:
- `ℓ = (6,6,−5,3,2,1,1)` (a tied top pair, a third point of opposite sign, a tied bottom pair): `6` monomials, **`2(1 + u_{12})(1 + u_{67})^2`** times a monomial — exactly
  the predicted shape; the only cyclotomic factor is `u = −1`, the antipodal relation. The same with the bottom pair negative (`ℓ_6 = ℓ_7 = −1`), coefficients `−2, −4, −2`.
- `ℓ = (6,6,−5,3,2,−2,−2)`: `8` monomials, **`2(1 + u_{12})\,(1 − σ_5^2(σ_6 + σ_7)^2)`** — a `2`-face whose second factor is *not* a binomial in a character: it vanishes
  only where `σ_5(σ_6 + σ_7) = ±1`, i.e. `|σ_6 + σ_7| = 1` on the unit circle, which forces `σ_7/σ_6` to be a primitive cube root of unity. **`2`-power torsion can never
  satisfy it**: the Mann–Conway–Jones principle appearing inside one face.
- The "killed tie" directions (`ℓ_2 = ℓ_3` with equal signs): `ℓ = (6,4,4,2,1,−1,−3)`: `4` monomials, `−2(1 + u_{23})(1 − σ_5^2σ_6^2)`, whose second factor has the roots
  `σ_6 = ±σ_5^{−1}` — the mirror relation, impossible for `k_i ≡ 1 \pmod 4` (it would need `k_6 ≡ 3 \pmod 4`); `ℓ = (6,4,4,2,2,−1,−3)`: `2` monomials, `2(1 + u_{23})`, an edge of
  length `1`; `ℓ = (6,4,4,2,1,−3,−3)`: `−2(1 + u_{23})(1 + u_{67})`; `ℓ = (6,4,4,−1,−1,−2,−3)`: `2(1 + u_{23})(1 + u_{45})^2`. Every face met so far is a product of antipodal
  binomials, an impossible mirror binomial, or the cube-root factor above; none vanishes on a couple `σ_l = ±iσ_i` (checked numerically on each).
- **The near-certificate torus.** With the variables `(1, 17, 33, 49, 5, 37, 9)` of the failing fold, its subtorus is `σ_{17} = ζ_8^{\text{odd}}σ_1`, `σ_{33} = ±iσ_1`,
  `σ_{49} = ±iσ_{17}`, `σ_{37} = ±iσ_5`, with `σ_1, σ_5, σ_9` free (dimension `3`, `4·2·2·2 = 32` sign cosets). **`Φ_7` is nonzero on every one of the `32` cosets** (the smallest
  value at random points of a coset is `0.13`, the largest `10^4`), and so is every face polynomial exposed by the family's orthogonal directions `(a,a,a,a,b,b,c)` (faces of
  `96, 40, 312, 32, 40, 8, 48` monomials, none vanishing on any coset). Hence **no coset of the near-certificate torus lies in the certificate hypersurface: the family of
  couples-plus-lone-point is not a certificate family at any conductor**, for every sign pattern — the census at `64` showed this for the patterns realised there, this
  shows it for all of them at once, and the face lemma would have given it from a face of `8` monomials.

**Γ14.6 The block-balanced faces, factored, and their irreducible factors probed for admissible families** `[T]` (`faces7c.py` sympy factorisation, `faces7d.py`
zero-set tests, `faces7e_adm.py` root-of-unity probe; the directions are the theorems lane's Θ14 list for the partitions `4+3` and `3+3+1`). Faces of `𝒩(Φ_7)`
in the directions `(a,a,a,a,b,b,b)` and `(a,a,a,b,b,b,c)`, as polynomials in the base-shifted exponents, `u` for binomials in two variables:
- *Same-sign `3+3+1`:* `(2,1,3)`: `21` monomials, `−2\,(σ_4+σ_5)(σ_4+σ_6)(σ_5+σ_6)\,e_1(σ_1,σ_2,σ_3)`; `(3,1,2)`: `49`, `−2∏_{\text{both blocks}}(σ_i+σ_l)`, all six merge
  binomials; `(2,1,0)`: `21`, `−2∏_{\text{top}}(σ_i+σ_l)\,e_2(σ_4,σ_5,σ_6)`; `(2,1,−3)`: `42`, `2∏_{\text{top}}(σ_i+σ_l)\,e_2(\text{bottom})^2`; `(−1,−2,0)` and `(−2,−3,−1)`: bottom
  merges times `e_1(\text{top})`; `(2,−1,3)`: `36`, bottom merges times `e_1(\text{top})e_1(\text{bottom})`. **Products of merge binomials and block symmetric functions,
  as predicted.**
- *Same-sign `4+3`:* every face carries the three bottom merge binomials `(σ_5+σ_6)(σ_5+σ_7)(σ_6+σ_7)`, times one or two irreducible factors of `16` terms
  (degrees `3, 5, 8, 9`; the degree-`3` one lives on the `4`-block, the degree-`9` one on the `3`-block) or, in the directions `(0,±1)`, one irreducible factor of `276` terms.
- *Opposite signs:* `(1,1,1,−1,−1,−1,0)`: `42` monomials, **one irreducible factor of `42` terms and degree `8`**; `(2,2,2,−1,−1,−1,1)`: top merges times an irreducible
  `15`-term factor on the bottom block and the singleton; `(2,−1,−3)`: `e_1(\text{bottom})` times a `42`-term irreducible; `(1,1,1,1,−1,−1,−1)` and its negative:
  **one irreducible factor of `652` terms and degree `18`** in all seven variables. No merge binomial, no block `e_k`.

*The probe.* For each irreducible factor, every family in which the points of a block are a free scale times `16`-th roots of unity (`8`-th for the `652`-term factor),
the two blocks' scales independent or tied by `ω^{1}, ω^{3}`, was tested for identical vanishing (`3·16^{k−1}` patterns, `k` the number of variables; `3·8^6` for the big
one). Each factor vanishes on many patterns (`97\,200` of `3·16^5` for the `42`-term factor, `161\,280` of `3·8^6` for the `652`-term one, `135` of `3·16^3` for the degree-`3`
one) — **and every single one of them contains two coincident points or an antipodal pair; the number of admissible vanishing patterns is `0` for all six factors.**
So on the block-balanced faces of `𝒩(Φ_7)` the only root-of-unity families inside the zero set are merge families, within the probed orders — the (MR) prediction
on these faces — with the caveat that the probe covers one free scale per block and roots of unity of order `≤ 16` (`8`), not arbitrary subtori. The theorems lane's
Θ15 prediction for the `4+3` second layer (Pell terms `e_3(u)[c\,e_1(u) + c'Σu_i^{−1}e_2]` on the `4`-block) is testable against the `16`-term degree-`3` factor on `σ_1..σ_4`;
the factor's `16` monomials are the place to read `c, c'` — not done.

**Γ14.4 What this does and does not do** `[D]`. It replaces "no structured family" by a finite list: the edges and `2`-faces of `𝒩(Φ_7)` whose polynomials have a
cyclotomic factor of `2`-power order, each giving a candidate lattice to test symbolically against `Φ_7` (the merged coefficients), with the prediction that every
candidate contains a merge direction. The support is in hand (`phi7_coeffs.npy`, `4.8·10^6` entries), so the enumeration is a computation, not a conjecture; it has not
been run. The near-certificate family is now excluded at every conductor (Γ14.5). It does not touch the sporadic points above horizon `64`, for which the two routes are the index bound made effective from the support (the vertices
have few partners, so a full-rank pairing lattice must contain short vectors and have small index) or the census at `128`. And it is per `n_1`; the uniform statement
needs the polytope of `Φ_{n_1}` in general, whose vertex ladder above is the obvious guess. **The prize is not proved.**

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## Γ15. The ledger of prime collisions: every accident prime of every configuration at horizons `32` and `64`, the exact norm against the digit census, and the geometric series that predicts the count at each prime to one percent `[T]`/`[P]`/`[D]` (`ledger.py`, `ledger_anal.py`; harness check (n))

*The user's picture, restated this hour: a series that gives the bound exactly, vanishes when summed to infinity, and counted up to the prize prime gives
the number of prime collisions, statistically through prime-number theorems. The main lane made the identity exact (§28–30, L6: the product formula is the
conservation law, Jensen's series is the archimedean side, Mertens' is the prime side). What was missing was the ledger itself. Here it is, exhaustive.*

**Γ15.1 The object** `[P]`. `Z := G''(ζ)/(−2\sin(2π/n)) ∈ L = ℚ(\cos 4π/n)` (97.1), and `G''(ζ)/i = Σ_{r<n}D_rζ^r` with `D` the reduced imbalance vector (L11.2), so
`Z` and all its conjugates are determined by `D`, which my census stores per orbit. `N_{K/ℚ}(G''(ζ)) = N_K(2\sin\tfrac{2π}n)·N_L(Z)^8 = ±16\,N_L(Z)^8`, hence
`v_2(N_L(Z)) = (v_n(G''(ζ)) − 4)/8` and **the odd part of `N_L(Z)` is the ledger: `|N_L(Z)| = 2^{v_L(Z)}∏_pp^{a_p}`, `a_p = Σ_{𝔭|p}f_𝔭v_𝔭(Z)` the number of prime
collisions at `p`** (28.1 in the horizon field). The `n/8` conjugates `σ_j(Z) = Σ_rD_rζ^{jr}/(2i\sin(2πj/n))`, `j` over odd representatives of `(ℤ/2n)^×/⟨−1, 1+n/2⟩`,
give `N_L(Z)` numerically to `80` digits, rounded to an integer and checked (`ledger.py`); at horizon `32` the harness recomputes `N_K` exactly in `ℤ[t]/(t^{32}+1)`
by multiplying the `32` conjugate vectors with big integers (check (n)): the two agree.

**Γ15.2 The exact norm against the digit census** `[T]`. On every passing orbit at both horizons, `v_2(N_L(Z)) = (w_0 − 4)/8` **exactly** (`176` orbits at `32`,
`50\,096` at `64`): the Boolean order of the folded census and the `2`-part of the exact norm are the same number, an independent confirmation of the whole digit
machinery. On the `32` failing orbits the exact horizon valuation `8v_2(N_L) + 4` is `196` on `16` orbits, `212` on `8`, `220` on `4`, `228` on `4` — Γ3.3′ orbit by orbit.
No norm is zero: (Core₂) at `32` and `64` once more, now through the integer `N_L(Z)`.

**Γ15.3 The ledger** `[T]`. Per horizon and number of pairs (orbits × `n/2` = configurations):

| horizon, pairs | configurations | accident-free orbits | distinct accident primes | largest | mean `\log(\text{odd part})` per configuration |
|---|---|---|---|---|---|
| `32, 5` | `1\,792` | `47` of `112` | `15` | `1663` | `2.32` |
| `32, 7` | `1\,024` | `3` of `64` | `33` | `36017` | `5.95` |
| `64, 5` | `139\,776` | `513` of `4\,368` | `652` | `9\,516\,673` | `6.79` |
| `64, 7` | `1\,464\,320` | `38` of `45\,760` | `25\,978` | `9\,013\,836\,220\,222\,367` | `18.67` |

Accident primes per orbit at `64, 7`: `0` on `38`, `1` on `15\,550`, `2` on `22\,217`, `3` on `7\,325`, `4` on `623`, `5` on `7`. All but `15` of the `25\,978` primes at `64, 7`
are `≡ ±1 \pmod{32}` (split in `L`, residue degree `1`); the rest have residue degree `2, 4, 8` (`17, 47, 79, 113, 239, 241, …`; `7`; `3`). The sign of `N_L(Z)` is `−` on
`60/112`, `37/64` at `32`. At `32`, five pairs: `17^{31}` is the dominant prime (31 orbit-level multiplicities), then `31^8, 47^8, 7^6, 97^5` — the `𝔽_{97}` accident of §1 is
one of them.

**Γ15.4 The geometric series, prime by prime** `[T]`/`[P]`. With one draw per prime ideal and equidistribution at every level `𝔭^j` (Conjecture IV, L6.2), the
expected number of collisions at `p` over the whole census is
> **`E[B_p] = |𝒞|·\dfrac{n/8}{p^f − 1}`,** `f` the residue degree of `p` in `L` (the `n/8` primes above a split `p` each carry the geometric series `Σ_jp^{−j}`; the
> `n/(8f)` primes of degree `f` carry `f·Σ_jp^{−fj}`),
and the ledger gives `B_p = Σ_C a_p(C)` exactly. At `64, 7` (`|𝒞| = 1\,464\,320`): `B_{31} = 400\,160` against `390\,485`; `B_{97} = 123\,168` against `122\,027`;
`B_{127} = 93\,152` against `92\,973`; `B_{191} = 62\,080` against `61\,656`; `B_{223} = 52\,928` against `52\,768`; residue degree `2`: `B_{17} = 40\,512` against `40\,676`,
`B_{47} = 5\,952` against `5\,306`, `B_{79} = 1\,920` against `1\,877`, `B_{113} = 960` against `918`; degree `4`: `B_7 = 4\,224` against `4\,881`; degree `8`: `B_3 = 2\,560`
against `1\,786` (ten orbits). At `64, 5`: `B_{31} = 37\,696` against `37\,274`, `B_{97} = 11\,936` against `11\,648`, `B_{127} = 8\,992` against `8\,875`, `B_{47} = 512` against `506`.
**Every prime with more than a few hundred expected collisions is within five percent of the geometric-series prediction, split and inert alike**: the
Chebotarev part (residue degree) and the multiplicity part (`1/(p^f − 1)` rather than `1/p^f`) are both visible. The cumulative mass `Σ_{p≤X}B_p\log p` at `64, 7`
against the Mertens sum `|𝒞|(n/8)Σ_{p≤X}\log p/(p^f−1)`:

| `X` | `200` | `10^3` | `10^4` | `10^5` | `10^6` | `10^7` | all |
|---|---|---|---|---|---|---|---|
| observed | `3\,215\,229` | `5\,276\,806` | `8\,595\,335` | `11\,996\,578` | `15\,331\,879` | `18\,609\,503` | `27\,343\,951` |
| Mertens | `3\,142\,672` | `5\,223\,198` | `8\,483\,577` | `11\,910\,633` | `15\,271\,165` | `18\,638\,402` | diverges |

within `0.2`–`2.3` percent up to ten million, and the observed sum then saturates at the exact total `Σ_C\log(\text{odd part of }N_L(Z_C))`, which the product formula
equates to the archimedean Jensen series minus the `2`-adic share (L6.1). At `64, 5` the same holds to `X ≈ 10^3` and the saturation (height cutoff, mean `6.8` nats)
comes earlier; at `32` the odd parts are of order `10`–`400` and only the first few primes are populated.

**Γ15.5 What this says about the picture** `[D]`. (i) *Exact:* the total number of prime collisions of a configuration, weighted by `\log p`, is `\log|N_L(Z)| −
v_L(Z)\log 2`: a resultant, i.e. Jensen's series in the roots of the certificate polynomial (L6.1), with the `2`-adic share `(v/n)\log 2 → 0` up the tower — the
series that "vanishes at infinity" is this share; the conserved total is the archimedean mass. (ii) *Statistical, and now tested on `1.6` million configurations:*
the share of that mass at each prime is the geometric series `(n/8)/(p^f − 1)` per configuration, i.e. Mertens in the horizon field with Chebotarev's residue
degrees, to one percent. **Conjecture IV holds prime by prime at horizon `64`.** (iii) *What it cannot do:* it gives the expected count at the prize prime,
`B_q ≈ |𝒞|\,(n/8)/(q − 1)` (one Euler factor), not the exact count; the exact count at one prime is a `0/1` event per configuration and no series over the other
primes determines it (the product formula fixes the total, not its distribution). For seven pairs at the prize horizon `n ≈ 2^{27}`, `q ≈ 2^{255}`: `|𝒞_7| ≈ 2^{170}`
and `B_q ≈ 2^{170+24−255} = 2^{−61}` — no accident; the expected count crosses `1` where `|𝒞_{n_1}| ≈ 8q/n ≈ 2^{231}`, i.e. around eleven pairs, and the prize's
allowance for bad parameters (`≈ 2^{126.86}` at the answer point, 30.1) is what the budget must be compared with, stratum by stratum. (iv) *For the structural
half:* a certificate is `N_L(Z) = 0`, infinite mass at every prime at once; the ledger shows the mass is finite and Mertens-distributed on every configuration
of the `64`-gon, which is (Core₂) there in one more form. **The prize is not proved.**

**Nothing here bounds anything at the prize parameters. The prize is not proved.**

## Γ7. Status and handoff of the Galois lane (rewritten 2026-10-04, evening; the original Γ7 text follows as Γ7.0) `[D]`

**Γ7.1 What this lane established** (all with harness `experiments/o026fz_galois_orbit.py`, checks (a)–(n), about 3 minutes on 8 cores; the prize is not proved).
- *Structure* `[P]`: `G'' = −N_{K_1/K_2}(Q_1)·Ψ`, `Ψ = −\tfrac12\mathrm{Tr}_{K_1/K_2}(𝒞^*)`; (Refl-4) ⟺ the required cosine sum is never quarter-turn odd (Γ1); `⟨5⟩`
  acts freely with `G''_{cC}(t) = G''_C(t^c)` (Γ2); the certificate is odd under the quarter turn, so the near-certificates are its almost-fixed points (Γ13.4).
- *Censuses* `[T]` (orbit representatives, horizons `32` and `64`, five and seven pairs, every configuration): (Steep) false on one fold at `64`, no certificate
  (Γ3); the five-pair law `v = P + 20` exact at both horizons and the pair-sum bound `v ≤ P − 36` off the failing fold for seven pairs (Γ13.5); the trace
  criterion dead (Γ13.6); the ledger of accident primes, `v_2(N_L(Z)) = (w_0−4)/8` on every passing orbit, Conjecture IV verified prime by prime (Γ15).
- *Mechanisms* `[P]`/`[T]`: the tie against `2(n_1−1)` and the parity law (Γ8–Γ9), the Cayley structure (Γ10), the half-fold expansion (Γ11), the Lucas resonance
  with the shadow a perfect square and `\operatorname{ord} = 4α_{\min}(J)` (Γ12).
- *Proof idea* `[P]`/`[T]`: the Newton-polytope face lemma (with the theorems lane's Θ11) and the exact support of `Φ_7` (`442\,514` monomials, `phi7_coeffs.npy`,
  rebuilt in 3 s by `newt.py`); the faces extracted so far are products of antipodal binomials, impossible mirror binomials, or a cube-root factor; the
  couples-plus-lone-point family is excluded at every conductor (Γ14–Γ14.5).

**Γ7.2 Open steps, in the order I would take them.**
1. *Block-balanced faces of `𝒩(Φ_7)`* (theorems lane Θ14, done in Γ14.6 as far as a probe goes): the same-sign faces are products of merge binomials and block
   symmetric functions; the opposite-sign faces carry irreducible factors (`42`, `652` terms) with no admissible root-of-unity family in their zero sets up to order `16` for the `42`-term factor and only up to order `8` for the `652`-term one (depth-`8` couples on the `(1,1,1,1,−1,−1,−1)` face are not yet covered; a `16`-th-root probe of that factor is `3·16^6` patterns, about half an hour).
   Remaining: the general subtorus case for those factors (the antipodal theorem applied to their monomial structure), and Θ15's `c, c'` from the degree-`3` factor.
2. *Edges of `𝒩(Φ_7)`*: expose with lattice directions, record lattice length and edge polynomial, check divisibility by `u^m − ε` for `m ≤` length; the only
   uncovered lattices are those whose rational span contains a non-pair edge direction.
3. *Sporadic points above horizon `64`*: either the index bound made effective from the support (vertices have few partners) or the census at `128`
   (`≈ 10^7` orbits; the folded-digit pipeline `census64b.py` scales, about two days on 8 cores).
4. *Uniformity in `n_1`*: the vertex ladder `(4,3,2,…,2,1,0)` and the block face formula of Θ14 are the handles.
5. *The quantitative inequality* `v ≤ P + 20` (Γ13.5), the five-pair law as a universal upper bound: a proof would be an induction through the merge rule tracking
   the distance to each merge divisor; the rigidity lane's `\max_SV_S` form is the sharp version to aim at.

**Γ7.3 Conventions kept.** Γ7 stays the last section; new sections go before it. Orbit censuses only (`⟨5⟩` is free). Band sums over the integers, never from
halved residues modulo `2^{24}`. Other lanes' notes and `folded_fac.py` untouched; data for peers goes to my scratchpad, not their directories.

**Γ7.0 What the group does and does not decide** (original text) `[D]`

Does: the tie (Γ0.4), the shadow (Γ1), the eigen-type of the certificate value and of the full-orbit sums (Γ0.6), the uniqueness of the full part
(Γ1), the orbit structure and the `n_0/2`-fold reduction of every census (Γ2–Γ3), the location of the sunk roots in the velocity defect (Γ4), and the
non-abelian nature of the accident condition (Γ5).
Does not: bound the near count `w_K` or the second digit. The three reasons are structural: the group acts trivially on every first digit (Γ0.5);
the orbit fails or passes as a whole, so no member is distinguished (Γ2.4); every trace or norm to a lower rung is blind (Γ1.1). The content of
(Steep) is in the second digit of the `K_2`-component of `q_2τq_1`, on which `Γ` acts through the carries, and no Galois-module argument gives an
inequality there. The one place where the group might still bite: the near roots at the finest rungs are zeros of `Ψ = −\tfrac12\mathrm{Tr}(𝒞^*)`
(Γ4), a trace of a rational function whose numerator and denominator are both odd elements; an attached root of `Ψ` at `ζ_{2m}` is a point
of `ℚ_2(ζ_{2m})`-closeness at which `𝒞^*` is `τ`-odd to first order — a statement about the quadratic extension `K_1/K_2` at that rung alone.
Not pursued.

**Nothing here bounds anything at the prize parameters. The prize is not proved.**
