# Route B: MCA safety for almost every field, as a quenched ground-state problem

**2026-10-26. Working note, not banked. [P] finite lemmas as marked; [D] derived
readings and evaluations of the displayed formulas; [C] the random-plane
model's predictions. No experiments were run. The prize is not proved.**

Companion to [the RSB/simple-glass note](RSB_SIMPLE_GLASSES_STARK_20261026.md) §§19, 26–27.
Route B treats the prime as quenched disorder and the prover's line as the
spin configuration. It keeps the supremum over lines inside the probability:

```text
Pr_{p in P_X} [ exists line L over F_p : |Bad_L(delta)| >= s ]  <=  eta.      (B)
```

Here `P_X = {p prime : p = 1 mod n, X < p <= 2X}` and `Pi_X = |P_X|`. All
results are parametric in `n, k, delta, lambda, X`. The prize parameters are
substituted only at the end (§B.6).

## B.1 Exact geometry: lines meeting secant planes of the moment curve

**Notation.** Let `C = RS[F_p, mu_n, k]` and `r = n - k`. Let `b = ceil((1-delta)n)` and
`e = n - b`, and assume `e < r`. Write `a = r - e >= 1` (the *rung*), so that
`delta = 1 - rho - a/n` up to rounding. Let `H` be an `r x n` parity-check
matrix with columns `h_j`, and put `sigma_i = H f_i` and `K_E = span{h_j : j in E}`.
Because `C^perp` is MDS, any `r` columns are independent, so `dim K_E = |E|`
for `|E| <= r`. Projectively, the `h_j` are the points `nu(x_j)`, `x_j in mu_n`,
on a rational normal curve in `P^{r-1}`.

**Lemma B.1 [P].** `f_1 + gamma f_2` agrees with a codeword on `S = [n] \ E` iff
`sigma_1 + gamma sigma_2 in K_E`. The pair is jointly explained on `S` iff
`Pi := span(sigma_1, sigma_2)` is contained in `K_E`.

*Proof.* Agreement with `c` on `S` means `f - c` is supported on `E`. Apply `H`. ∎

**Lemma B.2 [P].** For the MCA predicate (ABF26 Def. 4.3),

```text
Bad_L(delta) = { gamma : exists E, |E| = e, sigma_1 + gamma sigma_2 in K_E, Pi not in K_E }.
```

*Proof.* A witness support larger than `b` has a smaller `E'`, and any `E ⊇ E'`
keeps `sigma(gamma) in K_E`. It remains to find an `E ⊇ E'` of size `e` with
`Pi ⊄ K_E`. Let `X = ∩_{E ⊇ E', |E| = e} K_E`. For `E' ⊆ G` with `|G| < e`,
pick `u, v ∉ G`. Then `|G ∪ {u,v}| <= e+1 <= r`, so MDS gives
`K_{G∪u} ∩ K_{G∪v} = K_G`. Downward induction gives `X ⊆ K_{E'}`, and
`Pi ⊄ K_{E'}` then forces some `E` with `Pi ⊄ K_E`. ∎

Each `E` with `Pi ⊄ K_E` meets the projective line `P(Pi)` in at most one
point. Reparametrising the line moves only the point at `gamma = infinity`.
Hence, exactly:

```text
eps_mca(C, delta) = (1/p) max_{Pi in G(2,r)(F_p)} min( p, |P(Pi)(F_p) ∩ Sec_Pi| ),
Sec_Pi = union over |E| = e with Pi ⊄ K_E of P(K_E).                            (B.1)
```

Degenerate pairs, where `dim Pi <= 1`, contribute at most one challenge.
So MCA asks: **how many of the `C(n,e)` codimension-`a` secant planes,
spanned by `e` points of `nu(mu_n)`, can one `F_p`-rational line meet at distinct
points?** This is the standard syndrome reading; its first appearance in the
literature was not searched.

**Lemma B.3 [P] (effective disorder is the prime alone).** `eps_mca` is invariant
under coordinate permutations and under diagonal multipliers applied to both
words. It is also invariant under Möbius maps `phi` of the domain, because
`RS_k(D)` is multiplier-equivalent to `RS_k(phi(D))`. The choice of `n`-th root,
or of the prime `𝔭 | p` in `Z[zeta_n]`, is a Galois conjugation of `mu_n` and so a
permutation. Cosets `g·mu_n`, twists and Möbius images of a smooth domain
therefore add **no** randomness. The disorder of route B is `p` and nothing else.

## B.2 Disorder entropy

By the prime number theorem in progressions [D],

```text
Pi_X ≈ X / (phi(n) ln X),     log2 Pi_X ≈ log2 X - log2 phi(n) - log2 ln X.     (B.2)
```

An explicit lower bound would need an explicit PNT for modulus `n`; this was not
checked here. Any event that depends only on `p` has probability `0` or at least
`1/Pi_X`. **The disorder carries `log2 Pi_X` bits, sub-extensive.** In a spin
glass the disorder entropy is extensive (`~N^2` couplings), and every
quenched-versus-annealed tool relies on that.

## B.3 The random-plane model (REM) and its frontier [C]

Model the events `{Pi ∩ K_E ≠ 0}` as independent, each with the probability it
has for a uniform plane:

```text
pi_a = (p+1)(p^e - 1)/(p^r - 1) ≈ p^(1-a),
N_a  = C(n, r-a),
mu_a = N_a p^(1-a)                       (mean incidences of one line).           (B.3)
```

Lines are the configurations, and there are `|G(2,r)(F_p)| ≈ p^(2(r-2))` of them.
The energy is minus the number of incidences. This is Derrida's REM with
`2(r-2) ln p` nats of configuration entropy.

**Ground state within the model [P, conditional on the model].** A first moment
over lines plus Chernoff gives

```text
Pr[ max_Pi X_Pi >= m ] <= p^(2(r-2)) (e mu_a / m)^m,        m > mu_a.            (B.4)
```

There are two regimes.

*Bulk* (`mu_a >> r ln p`). The maximum is `mu_a (1 + kappa)` with
`kappa ≈ sqrt(4(r-2) ln p / mu_a)`. When `mu_a ≈ T ≈ 2^127` this correction is
negligible, so line choice buys nothing and the frontier is annealed:

```text
REM safety  <=>  log2 C(n, r-a) + lambda <= a log2 p.                              (B.5)
```

*Rare* (`mu_a << 1`). Setting the right side of (B.4) to 1 gives the
adversarial excess

```text
m_adv(a) ≈ 2(r-2) / (a - a_1),     a_1 := 1 + log_p N_a,                          (B.6)
```

with `ln m` corrections that are `O(1/log p)` in rung units. This is the dimension
count: a line has `2(r-2)` degrees of freedom, and each incidence beyond the
mean costs `a - a_1` of them.

**Parametric frontier [D].** Use
`log2 C(n, r-a) = n H2(rho) + a log2((1-rho)/rho) - (1/2) log2(2 pi n rho(1-rho)) - a^2 log2(e)/(2 n rho(1-rho)) + ...`
in (B.5):

```text
a_REM ≈ [ n H2(rho) + lambda - (1/2) log2(2 pi n rho(1-rho)) - a^2 log2(e)/(2n rho(1-rho)) ]
        / [ log2 p - log2((1-rho)/rho) ],
delta_REM ≈ 1 - rho - H2(rho) / (log2 q - log2((1-rho)/rho)).                     (B.7)
```

This is the random-linear-code capacity correction at alphabet `q`. It is a
prediction of the model, not a bound for `mu_n`.

## B.4 Characteristic-zero capacity and accidents [P]

Everything in B.1 is defined over `O_n = Z[zeta_n, 1/n]`. `H` has entries in
`Z[zeta_n]`, and the MDS property survives reduction at every `𝔭 ∤ n` because
`mu_n` stays distinct mod `𝔭`. For a set `c = {E_1, ..., E_m}` of distinct
`e`-sets, let `V_c` be the incidence scheme over `O_n`:

```text
V_c = { (Pi, x_1..x_m) : x_i in P(Pi) ∩ P(K_{E_i}), x_i pairwise distinct, Pi ⊄ K_{E_i} }.
```

**Characteristic-zero capacity.** `M_0(a) := max{ m : exists c, |c| = m, V_c(Qbar) ≠ ∅ }`.
This is the most distinct secant incidences on one line over `Qbar`. It depends
on `n, k, delta` only, not on `p`.

**Accident primes.** If `|c| > M_0`, then `V_c ⊗ Q = ∅`. Its image in
`Spec O_n` is then a finite set of closed points (Nullstellensatz). Write
`P(c)` for the corresponding finite set of rational primes, and
`I_m(X) := sum_{|c| = m} |P(c) ∩ P_X|` for the **total accident incidence**.

**Proposition B.4 [P] (replica–Markov inequality).** For every `s` and every `m`
with `M_0 < m <= s`,

```text
Pr_{p in P_X} [ max_Pi |Bad_Pi| >= s ] <= I_m(X) / ( Pi_X · C(s, m) ).           (B.8)
```

*Proof.* Suppose a line over `F_p` has `s` distinct bad points. Choose one `E`
per point. Each `m`-subset of them is a set `c` with `V_c(F_p) ≠ ∅`. Since
`m > M_0`, that forces `p in P(c)`. So at least `C(s,m)` sets are realized at `p`.
Averaging the number realized over `P_X` gives `I_m / Pi_X`. Apply Markov. ∎

The `m`-subsets are `m` replicas sharing one line. This is the integer-moment
`Xi(m)` of RSB §1, made rigorous by the accident decomposition.

**Height form [P].** `|P(c) ∩ P_X| <= log|g_c| / log X` for any nonzero integer
`g_c` in the elimination ideal of `V_c`. The arithmetic Nullstellensatz
(Krick–Pardo–Sombra) bounds `log|g_c|`, but its bounds grow like
`deg^(dim)`, exponentially in `r`.

**Conditional theorem B.5 [P].** Fix `(n, k, delta, lambda, eta)` and
`T_X = floor(X 2^(-lambda))`. Suppose there are `s <= T_X` and `m` with

```text
(H0)  M_0(a) < m <= s,
(H1)  I_m(X) <= eta · Pi_X · C(s, m).
```

Then all but an `eta`-fraction of primes `p in P_X` satisfy
`eps_mca(RS[F_p, mu_n, k], delta) < 2^(-lambda)`. ∎

## B.5 What the averaging can buy [D]

In (B.8), averaging over `p` enters in exactly one place: the division by
`Pi_X`. Everything else, `M_0(a)` and `I_m(X)`, is deterministic arithmetic of
configurations over `Z[zeta_n]`.

The two sides of the problem have very different sizes:
- one rung of `a` changes REM counts by a factor `p`, i.e. `log2 p` bits;
- the averaging is worth `log2 Pi_X < log2 X` bits.

**So route B moves any frontier by less than one rung relative to the same
deterministic count.** It cannot bridge a gap between characteristic-zero
structure and the REM.

The REM's `p^(-Delta)` scaling for configurations with excess codimension
`Delta` has no counterpart for a single fixed configuration. For fixed `c`, the
prime-dependence is `1[p in P(c)]`, a divisibility of one integer, so its
probability is about `1/Pi_X` at most, whatever `Delta` is. The REM factor
`p^(-Delta)` can only appear as a statement about **how many configurations have
any accident prime at all**. That is a deterministic sieve statement over the
configuration family:

```text
(S)  #{ c : |c| = m, P(c) ∩ P_X ≠ ∅ } << C(N_a, m) · X^(-(Delta_c - 1)).
```

It is in the spirit of Ekedahl's geometric sieve
([Bhargava's form](https://arxiv.org/abs/1402.0031)). That sieve, however, is
stated for integer points in growing boxes, not for a finite combinatorial
family of subsets; no such version is known here.

## B.6 Prize parameters, from the formulas [D]

Take `n = 2^20`, `rho = 1/2`, `r = 2^19`, `lambda = 128`. For the BLS12-381 scalar
field, `log2 p ≈ 254.857`; for BN254, `log2 p ≈ 253.6`.

| quantity | value |
|---|---|
| `log2 Pi_X` (B.2), `X ≈ 2^255` | `≈ 255 - 19 - 7.5 ≈ 228.5` |
| `a_REM` (B.7), BLS12-381 | `4115` (`delta ≈ 0.496076`) |
| `a_REM` (B.7), BN254 | `≈ 4135` |
| answer point `a*` (PRIZE_GRAPH) | `8193` (`delta* ≈ 0.49219`), so `a*/a_REM ≈ 1.99` |
| `log2 mu_a` at `a = 8193` | `≈ 1048381 - 8192·254.857 ≈ -1.04·10^6` |
| `a_1` at `a = 8193` | `≈ 1 + 1048381/254.857 ≈ 4114.6` |
| `m_adv(8193)` (B.6) | `≈ 2^20 / 4078.4 ≈ 257` |
| char-0 clique layer at `8193` (PRIZE_GRAPH §123) | `≈ 2^124.2` |

How to read the table:

1. **The REM puts the frontier about a factor of 2 too far out in `a`.** The
   repository records attacks at every rung up to `8192` (`2^194.9` bad
   challenges at rung 8192). REM gives `log2 mu ≈ -10^6` there. These attacks
   are characteristic-zero ("crystalline") families, contained in `M_0(a)`, and
   no averaging over `p` touches them. The factor 2 measures how big that
   contribution is; its origin is not claimed here.
2. **At `a*`, the REM leaves enormous slack for accidents.** A generic line
   gets about `257` bad challenges against a budget of `≈ 2^126.86`. The whole
   prize-scale difficulty sits in `M_0`: the clique layer `2^124.2` and the
   structured families. The repo's (RB)/(SR) questions concern accidents on
   lines in **positive-dimensional** characteristic-zero families `F`. There the
   relevant REM is (B.6) with `2(r-2)` replaced by `dim F` and `N_a` by the planes
   not already met, i.e. `m_acc(F) ≈ dim F / (a - 1 - log_p N_F)`. Computing
   `dim F` for the π-pencil and mixed-stratum families is the first quantity
   this route needs from the existing notes.
3. **(H1) at prize scale.** With `m > M_0 ≈ 2^124.2`, both `C(s, m)` and the
   number of `m`-sets are doubly exponential. The `2^228.5` from averaging is
   invisible at that scale. (H1) can only come from a structural (sieve)
   statement in the spirit of (S), not from heights and not from averaging.

## B.7 Where spin-glass methods fit after this derivation [D]

- **The model with real disorder is deterministic.** `M_0(a)` is a
  zero-temperature problem with no randomness at all. The closest physics
  analogue is replica theory for *deterministic* models: Bernasconi's
  low-autocorrelation sequences and the sine model, in Marinari–Parisi–Ritort,
  J. Phys. A 27 (1994) 7615 and 7647. There, random-model replica theory
  describes the glassy phase, while arithmetic "crystalline" ground states,
  which depend on the number theory of the size, sit outside it. That matches
  B.6.1. As in those papers, replica theory there gives predictions, not bounds.
- **Extensive disorder needs a non-smooth domain.** If the evaluation set is
  random (entropy `≈ n log q`), the first moment over the domain is a real
  annealed theorem. Randomly punctured RS codes reach list-decoding capacity
  (Brakensiek–Gopi–Makam 2023; Guo–Zhang 2023; Alrabiah–Guruswami–Li 2024), and
  [AGG TR26-262](https://eccc.weizmann.ac.il/report/2026/262/) gives explicit
  sets with line guarantees. This is the "statistical STARK safety" that already
  exists. It gives up the smooth `mu_n` domain, which Lemma B.3 shows cannot be
  re-randomised.
- **What B can deliver for `mu_n`:** Theorem B.5, with (H0) supplied by the
  characteristic-zero classification (the repo's (E)/(L1)/(L2) programme) and
  (H1) by a sieve statement. The statistical content is a Markov step worth
  `log2 Pi_X` bits. The resulting statement is "all but an `eta` fraction of
  primes `p = 1 mod n` of this size", not a certificate for BLS12-381 or BN254
  specifically.

## B.8 Next derivations (no experiments)

1. `dim F` for each characteristic-zero family at `a*` (π-pencil twisted layer,
   mixed stratum), then `m_acc(F)` from (B.6). This states the field half
   (RB) as a REM prediction with an explicit margin.
2. A per-family version of (B.8): replace the global `M_0` by each line's
   maximal *flat* sub-configuration, and count only vertical (accident)
   components. This needs the flat/vertical decomposition of `V_c` over `O_n`
   written out.
3. Formulate (S) for the subset family and test whether any known sieve covers
   it. This is the single point where a rigorous almost-all-fields theorem
   could come from.

**Status:** [P] Lemmas B.1–B.3, Proposition B.4 and Theorem B.5 (conditional on
(H0)–(H1)). [D] The disorder-entropy reading, the frontier formula (B.7), the
prize-parameter evaluations and the literature readings. [C] The REM
predictions. No experiments. The prize is not proved.

## B.9 The Marinari–Parisi–Ritort method, as stated in the sources [D]

Sources, read in full text:
[MPR I, hep-th/9405148](https://arxiv.org/abs/hep-th/9405148), J. Phys. A 27 (1994) 7615;
[MPR II, cond-mat/9406074](https://arxiv.org/abs/cond-mat/9406074), J. Phys. A 27 (1994) 7647.
Bouchaud–Mézard (J. Phys. I 4 (1994) 1109) reached the replica part
independently, as MPR's ref. [2] records. The method has five steps.

1. **The GBD approximation.** Treat the correlations `C_k` of the Bernasconi
   model as independent Gaussians. The result is REM-like: the entropy vanishes
   at `beta_G = 10.37` and the energy freezes at `e_G = 0.02354`, which is
   Golay's estimate. MPR I notes that it "does not reproduce correctly even the
   first non-trivial order of the high T series expansion".
2. **The random counterpart.** Replace the special transform by a generic one in
   the same symmetry class. In MPR I the Fourier transform becomes a generic
   unitary `U`, which must respect reality, or low orders already differ. In
   MPR II the sine/cosine matrix becomes a generic symmetric orthogonal `O`.
3. **The matching test.** High-temperature diagrams at leading order in `1/N`
   depend only on traces of powers of the couplings, and these were built to be
   equal. Subleading diagrams carry the arithmetic of `N`: terms proportional to
   `(1/N^3) sum_k delta_N(3k)` and `(1/N^4) sum_k delta_N(5k)`, plus a
   distinction `N = 1 mod 4` at order `beta^4`.
4. **The glass.** Solve the random counterpart with replicas (one-step RSB).
   This describes the deterministic model's high-T phase, its metastable phase
   and the glass transition `T_G` for generic `N`.
5. **The crystal.** The low-T phase is "determined by ... the cardinality of
   N". For `2N+1` prime, a Legendre configuration
   `sigma_j = j^((p-1)/2) mod p` is an exact eigenvector of the transform by
   Gauss's theorem, `B(k) = G(p) sigma_k`. It is a true ground state, and the
   model has a first-order crystallization at `T_C > T_G`. Annealing passes
   `T_C` unchanged into the glass. The random counterpart has no crystal at all.

MPR I warns that equating the deterministic and random models "is potentially
very dangerous, and can lead to disaster" (their example is the 3d
Edwards–Anderson model versus the 3d Ising model). Agreement must be checked,
for instance through the high-T expansion.

## B.10 Dictionary for the MCA landscape

| MPR | MCA (B.1) |
|---|---|
| spins `sigma` | the line `Pi in G(2,r)(F_p)` |
| Fourier transform `B(k)` | syndrome map: power sums `s_t(y) = sum_x y_x x^t`, `t in {k..n-1}`, `x in mu_n` |
| GBD (independent `C_k`) | REM of B.3 (independent incidences) |
| generic unitary / orthogonal `U`, `O` | generic MDS code: GRS on a random `n`-set `D ⊂ F_p^*` |
| traces of coupling powers | the uniform column matroid: `dim(sum of K_E) = min(r, |union E|)` |
| arithmetic diagrams `delta_N(3k)` | subgroup sums `sum_{u in mu_g} u^t = g·1[g | t]`, one per divisor `g | n` |
| Legendre crystal (Gauss sums) | characteristic-zero families of excess dimension, `M_0(a)` of B.4 |
| `2N+1` prime gives the crystal | `n = 2^m` gives a full tower of subgroups `mu_{2^j}`, which FRI folding requires |
| energy density at order `1/N` | the safety observable: an absolute count against `p 2^(-lambda)` |

The last row is the main departure. MPR discard subleading orders in `1/N`
because the free-energy density does not see them. Security is decided exactly
at that scale, by a subextensive count of rare configurations.

## B.11 The matching test, made exact [P]

Use `[d] := (p^d - 1)/(p - 1) = |P^(d-1)(F_p)|`. For a line `Pi`, let
`X_Pi = #{E : |E| = e, dim(Pi ∩ K_E) = 1}` be the witness count and let
`Y_Pi` be the number of distinct points, the bad-challenge count of (B.1).
The replica moments over all lines are `Z_m = sum_Pi (X_Pi)_m` (falling
factorial); `Z_m^pt` is defined the same way with `Y`.

**Proposition B.11.1 [P] (MDS universality for m ≤ 2).** For every MDS
`[n,k]` code over `F_p`, `Z_1`, `Z_2`, `Z_1^pt` and `Z_2^pt` are the same
explicit functions of `(n, k, e, p)`:

```text
N_1        = [e]·([r-1] - [e-1]),                         Z_1 = C(n,e)·N_1,
d(j)       = max(2e - r, j)         for |E ∩ E'| = j,
N_2^dist(j) = ([e] - [d])^2,
N_2^same(j) = [d]·([r-1] - 2[e-1] + [d-1]),
Z_2 = sum_j C(n,e) C(e,j) C(n-e,e-j) · (N_2^dist(j) + N_2^same(j)),
```

and `Z_2^pt` keeps only the `N_2^dist` terms (two distinct points lie in
`K_E ∩ K_E'` exactly when two witnesses share a point).

*Proof.* A line meets `K_E` in exactly a point `x`. Counting the lines through
each `x` that avoid lying in `K_E` gives `N_1`. For two planes there are two
cases:
- *Distinct points.* Take `x in P(K_1) \ P(K_2)` and `y in P(K_2) \ P(K_1)`;
  the line `<x,y>` is then contained in neither plane.
- *Same point.* Take `x in P(K_1 ∩ K_2)`, and count lines through `x` in
  `P(F^r/x)` that avoid `P(K_1/x) ∪ P(K_2/x)`, by inclusion–exclusion.

Only `dim(K_1 ∩ K_2) = 2e - dim(K_1 + K_2)` enters. For an MDS code,
`dim(K_1 + K_2) = min(r, |E_1 ∪ E_2|)`. ∎

So for every pair, the random counterpart of B.10 and `RS[mu_n]` agree exactly
at `m ≤ 2`. This is stronger than MPR's leading-order agreement.

**Corollary B.11.2 [P] (where the REM fails, the analogue of GBD's failure).**
Let `t = e - j` be the overlap distance. Relative to the independence value
`pi_a^2 |G|`:
- `N_2^dist = pi_a^2 |G| · (1 + O(p^(-1)) + O(p^(-t)))`, so the **point**
  moment `Z_2^pt` is REM-exact at leading order.
- `N_2^same / N_2^dist ≈ p^(a-t-1)` for `t < a`, so the **witness** moment
  carries a cluster term:

```text
Z_2 = Z_1^2/|G| · (1 + o(1)) + kappa·Z_1,
kappa = sum_{t=1}^{a-1} C(e,t) C(n-e,t) p^(-t).                            (B.9)
```

In the language of RSB §1, `kappa` is the mean number of further witnesses
sharing a bad point: the internal entropy of a state.

**Reading [D].** With `e, n-e ≈ n/2`, `kappa ≈ sum_t (n^2/(4p))^t / t!^2`.
- For `n^2/4 << p` (prize: `2^38` against `2^255`), `kappa ≈ 2^-217`. States
  have trivial internal entropy, the replica-symmetric/REM description holds
  in the glass branch, and RSB is not needed there.
- Clusters become nontrivial only when `n^2/4 ≳ p`, i.e. for small code fields.
  Deployed small-field STARKs draw challenges from an extension, which B.1 does
  not cover, so this regime is outside the present geometry.

**Where determinism enters [D].** For `m >= 3`, the moment involves the
incidence schemes `V_c` of B.4. In the generic stratum (all unions `>= r`), the
distinct-point count again depends only on dimensions of sums and matches the
REM at leading order. For example, with `x_1 in K_1 ∩ (K_2 + K_3)` one gets
`p^(e+t-a-1) · p^(e-t) = p^(2r-3a-1) ≈ pi_a^3 |G|`.

Non-matroidal data enter through triple intersections `K_1 ∩ K_2 ∩ K_3`.
Unwinding the definitions, these are ranks of evaluation maps of two-term
interpolation spaces `{Q_2 g - Q_1 g'}` on a set `B`, where the `Q_i` are
vanishing polynomials of the complements. For cosets of `mu_g`, `Q_i` is built
from factors `x^g - c` and the ranks can drop, through the identity
`sum_{u in mu_g} u^t = g·1[g|t]`. These are the MCA analogues of MPR's
`delta_N(3k)` diagrams. They match the repo's (E): "the minor vanishes in
`Z[zeta_N]` iff its histogram is `N/2`-periodic".

**Criterion.** `Z_m` agrees with the REM at leading order iff all but a
negligible set of tuples `c` have `V_c` of expected dimension
`2(r-2) - m(a-1)`. Tuples whose `V_c` has excess dimension form the crystal.
Like MPR's Legendre states, they have measure zero in every fixed moment, yet
they decide the ground state.

## B.12 Glass branch and crystal branch [D]

**Glass branch.** The random counterpart has the (B.7) frontier with the
(B.6) excess, and states are trivial by (B.9). For the counterpart itself
there is rigorous literature: randomly punctured RS codes reach list-decoding
capacity (cited in B.7). This is better than MPR's position, where the
counterpart was solved only by replicas.

**Orbit/pull-back REM.** Does symmetry alone produce the crystal? It does not.
Restricting to `mu_g`-invariant configurations reduces the problem to the size
`n' = n/g` at rung `a' = a/g` (pull-back monotonicity, PRIZE_GRAPH update 3).
At `a' = 1` the planes are hyperplanes, and every line meets every one of them,
so the count is deterministic: at most `C(n', r'-1)` points. The largest rung
attacked this way is

```text
a_pull = max { n/n' : C(n', n'(1-rho) - 1) > p 2^(-lambda) },               (B.10)
```

with a REM refinement at `a' >= 2` following B.3 at size `n'`. At the prize
parameters:
- `C(128,63) ≈ 2^124.2 < 2^126.86`, so `n' = 128` fails;
- `C(256,127) ≈ 2^251.7`, so `n' = 256` succeeds, giving `a_pull = 4096`.
Including `a' >= 2` at `n' = 256..1024` does not raise this past `a_REM ≈ 4115`.
So every REM-type prediction, with or without symmetry, lands at
`a ≈ 4100`.

Two observations follow:
- The attacks the repo records at rungs `4097–8192` exceed any REM-type count.
  At rung `8192` (`a' = 2`, `n' = 256`), the recorded `2^194.9` compares with
  `mu ≈ 2^-3.3`. **They are crystal.**
- The horizon count `C(128,63) ≈ 2^124.2` is the repo's clique layer
  (CLOSING_PROOF_ASSEMBLY §3.2, Lane G G1.2). The structural identification is
  proved in B.15 and supersedes the [C] reading first written here.

**Security reading.** In MPR the crystal is thermodynamically stable but
unreachable by annealing, so the glass governs what is seen. An adversary is
not an annealing dynamics: the structured lines are written down explicitly.
The frontier is therefore the crystal branch,
`delta* = min(delta_glass, delta_crystal) = delta_crystal`.

MPR themselves obtain ground states by number theory, not replicas. Applying
their method faithfully thus sends the prize frontier back to the repo's
characteristic-zero classification. The replica part supplies only the glass
branch, `M_0` remains the number-theory problem, and accidents are the subject
of B.4–B.5.

**What the crystal costs [D].** With `t = lambda/(-log2(1-delta))` at
`lambda = 128`:
- glass, `delta ≈ 0.496076`: `t ≈ 129.5`;
- crystal, `delta* ≈ 0.49219`: `t ≈ 130.9`.

At rate `1/2` and 256-bit fields, the crystal costs about **1.5 queries**
(compare the round note's §387: `+3` queries over capacity). This sharpens the
earlier recommendation: everything between a margin radius around 0.45 and the
crystal frontier is worth about 18 queries (the table in the previous reply),
and the glass/crystal distinction is worth about 1.5 of them.

## B.13 The second MPR approach: interpolate toward the counterpart [C]

MPR I also proposes `H_epsilon`, interpolating from the random model
(`epsilon = 0`) to the deterministic one (`epsilon = 1`). Perturbation theory
around `0` applies if no transition intervenes. The FRI-compatible
interpolation is a **random-coset domain**: `D = ∪_{j <= n/g} c_j mu_g` with
uniform representatives `c_j`.

- Folding still works for `log2 g` rounds, since `D^2` is again a union of
  random cosets of `mu_{g/2}`. It leaves `n/g` random points of degree `k/g`
  to be sent in the clear.
- Lemma B.3 does not apply: the disorder entropy is `≈ (n/g) log2 p`,
  extensive in `n/g`.
- Pull-back attacks of (B.10) at quotient sizes `n' <= n/g` survive, since the
  domain is still `mu_g`-invariant. For `g = n/256`, `a_pull = 4096` remains.
- Crystal families that need the full `mu_{n'}` with `n' > g` should not
  survive. Whether the `n' = 256` crystal needs all of `mu_256` is a question
  for the repo's family classification.

The query payoff is bounded by B.12 (about 1.5 queries). The possible value is
provability: a domain with extensive randomness. No theorem for coset-random
domains is known here. The randomly punctured RS theorems do not apply as
stated, because cosets are structured.

## B.14 Status of the MPR application

- [P]: Proposition B.11.1 and Corollary B.11.2.
- [D]: the dictionary, the `m >= 3` reduction to two-term interpolation ranks,
  the orbit/pull-back REM value `a_pull = 4096`, the branch reading and the
  query costs.
- [C]: the random-coset interpolation. (The clique-layer identification is
  proved in B.15.)

Conclusion: the replica theory reproduces and justifies the glass branch, at
`a ≈ 4100`. The prize frontier `a* = 8193` lies in the crystal branch, and MPR's
own toolkit treats that branch by number theory. No experiments were run.
The prize is not proved.

## B.15 The clique layer is the pulled-back hyperplane crystal

This follows the link noted in B.12. The notation is the repo's (Lane G §G1,
CLOSING_PROOF_ASSEMBLY §1): a coset period `M | n`, labels `y = x^M` in
`mu_{n'}` with `n' = n/M`, the folded degree `k' = k/M`, `nu = n' - k'` and
`m = nu - 1`. A rung `a` means agreement minus `k`, which is the same `a` as in
B.1.

**Lemma B.15.1 [P] (polyphase form of the clique planes).** Write
`u(X) = sum_{j<M} X^j u_j(X^M)`, with rows `u_j` as functions on the labels.
For `E = pi^(-1)(I)` with `|I| = m`, so that `|E| = mM = e` at rung `a = M`:

```text
K_E = F^M ⊗ K'_I,      K'_I := syndromes of RS[mu_{n'}, k'] errors on I,   dim K'_I = m = nu - 1.
```

*Proof.* The syndrome coordinates factor as `sigma_{Mi+r} = phi_{Y^i}(u_{M-1-r})`
(Lane G G35.2), so `F^r ≅ F^M ⊗ F^nu`, row by row. An error supported on
`pi^(-1)(I)` has every row supported on `I`. Each row's syndrome ranges over the
quotient's `K'_I`, independently across rows. ∎

Each `K'_I` is a **hyperplane** of the quotient syndrome space: B.1's geometry
at size `n'` and rung `a' = 1`.

**Lemma B.15.2 [P] (carrier lines realise the pull-back, with excess dimension
`M - 1` per plane).** Take a carrier line `u = c(X)U(X^M)`, `w = c(X)W(X^M)`
with `deg c < M` and `c ≠ 0`. Its syndromes lie in
`L_c := c ⊗ F^nu`, a subspace of dimension `nu`. For every `I`,

```text
L_c ∩ K_E = c ⊗ K'_I        (dimension nu - 1).
```

A generic `nu`-space would miss each codimension-`M` plane `K_E`, since
`nu - M < 0`. The carrier space instead meets **all** `C(n', m)` of them in
codimension one. Hence `sigma_U + gamma sigma_W in K_E` iff `gamma = gamma_I`, a
quotient line meeting a quotient hyperplane, and the pair is explained only if
the whole quotient line lies in `K'_I`. The bad set at rung `M` therefore
contains the distinct values among

```text
gamma_I = -lambda_1(V_I)/lambda_2(V_I),    I in C(mu_{n'}, m),
```

which is G35.4's formula. Any line, carrier or not, has at most `C(n', m)` such
parameters (G1.2): **the number of hyperplanes of the quotient arrangement.** ∎

In the language of B.11, the incidence scheme `V_c` of the full clique family
has excess dimension `M - 1` per incidence. Each incidence costs zero instead of
`a - 1 = M - 1` conditions. This is the crystal in the sense of B.11's
criterion, and it is maximal: the incidences are free.

**Proposition B.15.3 [P] (domain independence).** Lemmas B.15.1–2 hold
verbatim for any evaluation set `D = ∪_{j <= n'} c_j mu_M` with `n'` distinct
labels `c_j^M`. The quotient is then RS on the labels, still MDS, and the
polyphase map `F^D ≅ (F^{labels})^M` is invertible because of a Vandermonde
determinant within each coset. So the clique crystal exists on **every**
domain that is a union of `mu_M`-cosets. Randomising the coset
representatives, as in B.13, cannot remove it. ∎

**Rigidity [P, Lane G G3].** A line with more than
`C(n',m) - C(n'-2,m)` clique certificates (`1.512 C_1` at the prize) is a
carrier line (or degenerate). Near its maximum the crystal is therefore
isolated: lines approaching its count must be pull-backs. This is the
inverse-theorem counterpart of MPR's first-order (discontinuous) crystal
transition.

### B.15.4 The crystal frontier, and the factor of 2 [D]

The clique layer is deterministic, with count `C(n', n'(1-rho) - 1)` at rung
`M` and at most twice that with one hole at `M + 1` (G1.2). Comparing it with
the budget `q 2^(-lambda)`:

```text
crystal (clique) balance:   log2 C(n/M, (n/M)(1-rho) - 1) = log2 q - lambda
   =>  M_cl ≈ n H2(rho) / (log2 q - lambda + (1/2) log2(2 pi n' rho(1-rho))),
REM balance (B.7):          a log2 q ≈ n H2(rho) + lambda
   =>  a_REM ≈ (n H2(rho) + lambda) / log2 q.                                    (B.11)

M_cl / a_REM ≈ log2 q / (log2 q - lambda)     (leading order).
```

The mechanism is this. In the REM every incidence costs `log2 q` per rung, so
entropy is compared with energy. In the crystal incidences are free, so the
horizon entropy `n' H2(rho)` is compared with the bit budget `log2 q - lambda`
alone. **The horizon is `n' ≈ log2 q - lambda`**, matching the repo's
"the answer point is a horizon statement" (PRIZE_GRAPH update 3).

The two directions of the inference differ:
- *Attack.* If `C(n/M, ...) > q 2^(-lambda)` and the `gamma_I` are distinct
  enough, rung `M` is attacked. Distinctness is a separate field statement
  (compare round note §351, "fibre one").
- *Safety.* The clique layer under budget is necessary, not sufficient. The
  twisted and π-pencil layers have the same order, `O(C_1)`
  (CLOSING_PROOF_ASSEMBLY §3), so they share the exponent and change only the
  constant. That is why the margin is about 1.74 bits and not 2.7.

| | BLS12-381 (`log2 q = 254.857`) | BN254 (`log2 q ≈ 253.6`) |
|---|---|---|
| horizon `n'_max` (largest `n'` under budget) | `130` (`126.17 <= 126.86`; `n' = 131` gives `127.16`) | `129` |
| continuous `M_cl = n / n'_max` | `≈ 8066` | `≈ 8128` |
| `mu_M` cosets require `M = 2^j`: clique-safe from | `8192` | `8192` |
| clique-attacked up to | `4096` (`C(256,127) ≈ 2^251.7`) | `4096` |
| `log2 q/(log2 q - lambda)` | `2.009` | `2.019` |
| observed `a*/a_REM` | `8193/4115 = 1.99` | `8193/4135 = 1.98` |

So `a* = 8193` is `M_cl` rounded up to the coset granularity `2^13`, plus the
hole. The PRIZE_GRAPH formula `delta* = (1-rho) - 1/[G:H*] - 1/n` with
`H* = mu_8192` is the same statement. The repo's attack at `8192` comes from a
different crystal (the ternary diameter family on the `256`-gon), which closes
the interval `(4096, 8192]` on the attack side.

`a_REM ≈ 4115` lies close to the clique attack rung `4096 = n/256` only because
`log2 q ≈ 256`. That is a coincidence of this field size, not a structural
relation.

**Parametric prediction [C].** For smooth `mu_n`, `n = 2^m`, rate `rho`, field
`q` and target `lambda`:

```text
delta_crystal(n, rho, q, lambda) ≈ 1 - rho - (M* + 1)/n,
M* = 2^ceil( log2( n / n'_max ) ),
n'_max = max{ n' : log2 C(n', n'(1-rho) - 1) <= log2 q - lambda }.              (B.12)
```

Without the power-of-two rounding this is
`delta ≈ 1 - rho - H2(rho)/(log2 q - lambda)`, against
`delta_REM ≈ 1 - rho - H2(rho)/log2 q`. It predicts how the answer point moves
with the field and the security target. For example, the same `n` and field at
`lambda = 100` gives `n'_max ≈ 158` and `M* = 8192`, so the coset rounding
absorbs the change. It reproduces the prize instance; the other rows of the
menu (rates `1/4`, `1/8`) are a test against NS1003 §31's table that has not
been run.

### B.15.5 Consequences for the programme [D]

1. **The MPR crystal is identified.** It is the hyperplane arrangement of the
   folded code at the horizon `n' ≈ log2 q - lambda`, pulled back along the
   carrier lines. It has zero energy (incidences are free) and entropy
   `n' H2(rho)`. The glass (REM, B.3) is irrelevant to the frontier, because
   the crystal is reached by writing the carrier down. This is the
   "explicitly constructible" case of B.12.
2. **What safety at `a*` needs** is a statement about the next crystal layers
   at the same horizon (twisted, π-pencil): their count is `O(C_1)` with a
   constant below `13.28 - 2.03`. That is exactly (RB). Neither averaging over
   primes (B.5) nor the glass branch contributes. The field half enters only
   through distinctness and accidents at size `n' = 128`, which is a
   horizon-scale (not `n`-scale) problem.
3. **Design reading.** The clique crystal exists on every union of
   `mu_M`-cosets (B.15.3). An FRI domain with `log2 M` FFT-foldable rounds
   therefore carries the clique attack at every rung `M' <= M` with
   `C(n/M', ...) > q 2^(-lambda)`. Randomising representatives can at most
   remove other crystal families, such as the diameter family on the
   `256`-gon, which uses `mu_256` itself. Within a factor of 2 in `a` the
   frontier is fixed by foldability and by `log2 q - lambda`.

**Status of B.15.** [P]: Lemmas B.15.1–2 (the polyphase factorisation is G35.2,
the count is G1.2) and Proposition B.15.3. [D]: the balance (B.11), the table,
and the reading of `a*` as the rounded crystal frontier. [C]: the parametric
prediction (B.12) beyond the prize instance. No experiments were run. The
prize is not proved.

## B.16 The twisted layer is an equivariant pull-back; its frontier; an almost-all-primes attack

Sources: Lane G G28 (twist family, closed-form key count), G29 (Theorem S,
the trichotomy, the rate table), G30; CLOSING_PROOF_ASSEMBLY §4.2 ("the
twisted layer lives at O026's layer 2 ... a reflection twist"); STATE
2026-10-25 and PRIZE_GRAPH update 3 (the mixed stratum). Lane G's notation:
`M = M_h`, half-labels `z in mu_{2n'}`, `h = n'/2`, `m' = n' - k' - 1`,
`d = m' + 1`, and the folded functional space `K = F[Y]_{<= m'} ≅ Q*`.

### B.16.1 Equivariant pull-back [P, by the cited proofs]

For a carrier line, a candidate certificate `T_2` (a `2m'`-set of half-labels
plus the hole) is a certificate for `gamma` iff
`lambda_gamma(A) = lambda_gamma(B) = lambda_gamma(YB) = 0`, where
`G_2 = prod_{z in T_2}(Z - z) = A(Z^2) + Z B(Z^2)` (G28 item 1). In B.1's
geometry, the pencil `<lambda_U, lambda_W>` must meet the **codimension-3**
subspace `{A, B, YB}^⊥` of `P(K*)`. A line meets a fixed codimension-3 space in
codimension 2 of the Grassmannian. So a line with trivial pointwise stabiliser
has no bad `gamma` in this layer at all (G29 Theorem S; first moment
`C(2n', 2m')/q^2 = 2^-258.2` at the prize).

**Statement.** Let `H ≤ D_{n'}` act on `K*` by a character `chi` on an
eigenspace `E_chi` of dimension at least 2 (G29 item 2: `H` antipodal,
reflection or rotation, and no fourth case). For `H`-symmetric `T_2`, the three
functionals `A, B, YB`, restricted to `E_chi`, span at most a line. The
certificate then cuts a **hyperplane** of `P(E_chi)`, and every pencil inside
`P(E_chi)` meets all of them.
- *Antipodal* (`B ≡ 0` for antipodally closed `T_2`): the clique layer of B.15,
  with `E_chi` the whole fold-invariant space.
- *Reflection* `sigma: G -> Y^{m'} G(eta^2/Y)` (edge type, both eigenspaces of
  dimension `(m'+1)/2`): the twist family of G28 item 2. Its `T_2` mix
  antipodal pairs and mirror pairs `{z, -eta/z}`. "A mirror pair evaluates to a
  scalar at `±xi` exactly as an antipodal pair does".

So the twisted layer is the clique construction for the **reflection quotient**
`z -> z - eta/z` instead of the antipodal quotient `z -> z^2`. Both are
degree-2 quotients of `P^1` by an involution, and the two involutions are
Möbius-conjugate (compare Lemma B.3). Each incidence again costs nothing. The
count is the number of hyperplanes, i.e. the number of keys, modulo
coincidences of values. That is the whole difference from the generic codim-2
cost.

### B.16.2 The crystal frontier with stratum entropies [D]

Write the entropy rate of stratum `X` per label of the folded domain as
`H_X(rho) = lim (1/n') log2 #(stratum X at n')`. From the generating functions
(G28 item 5, G29 item 4):

```text
H_clique(rho) = H2(rho)                                    [(1+t)^2 per class],
H_refl(rho)   = (1/2) inf_{t>0} [ log2(1 + 3t + t^2) - 2(1-rho) log2 t ]    [(1+3t+t^2) per class],
delta_X(n, rho, q, lambda) ≈ 1 - rho - H_X(rho) / (log2 q - lambda)   (before 2-power rounding).  (B.13)
```

At `rho = 1/2` both saddles sit at `t = 1`: `H_refl = (1/2) log2 5 = 1.161`
against `H_clique = 1`. G29's per-class ratios `1.2500, 1.1767, 1.0964, 1.0496`
at `rho = 1/2, 1/4, 1/8, 1/16` give the excess
`H_refl - H_clique ≈ (1/2) log2(ratio) = 0.161, 0.117, 0.066, 0.035` bits per
label. Evaluating with `log2 q - lambda = 126.86` and the repo's exact counts
where they exist:

| `rho` | `H_clique` | `H_refl` | continuous `n'_refl` | count at `n' = 128` (G29) | rounded crystal rung | repo |
|---|---|---|---|---|---|---|
| `1/2` | `1.000` | `1.161` | `≈ 109–114` | `2^142.9` **over** | `>= 12289` (if values distinct) | answer point `8193`, challenged by the mixed stratum |
| `1/4` | `0.811` | `0.929` | `≈ 137` | `2^115.2` under | `8193` | `8193` |
| `1/8` | `0.544` | `0.610` | `≈ 208` | `2^76.1` under | `8193` | `8193` |
| `1/16` | `0.337` | `0.372` | `≈ 341` | — (`n' = 256`: `C(256,18) = 2^91` under) | `4097` | `4097` (framework §372) |

(The `1/16` row: at `n' = 256` the clique count `C(256,18) ≈ 2^91` and the twist
count are both under budget, while `n' = 512` is over, so `M = 4096`.)

The formula (B.13), rounded to the coset granularity, reproduces the repo's
answer points at `rho = 1/4, 1/8, 1/16` from entropy alone. At `rho = 1/2` the
reflection stratum is the larger crystal. If its keys are distinct values, it
is over budget at `n' = 128`. By G28 item 1's parenthesis it then attacks every
rung up to `M_h + M_h/2 = 12288`, i.e. `delta* < 0.48828`. That is the
PRIZE_GRAPH update-3 figure, now derived from the stratum entropy.

**[X] Qualification of B.15.4.** "`a* = 8193` is `M_cl` rounded up to the coset
granularity" holds for the clique stratum, which is the maximal-entropy crystal
at `rho = 1/4, 1/8, 1/16` only in the sense of the table (both strata under
budget at the same `n'`). At `rho = 1/2` the reflection stratum has larger
entropy, and the frontier is set by it, conditional on distinctness. The
REM-ratio reading becomes
`a_X/a_REM ≈ (H_X/H2(rho)) · log2 q/(log2 q - lambda)`: `≈ 2.33` at
`rho = 1/2` (continuous), and `≈ 2.30` at `rho = 1/4`
(`7676/3359`, with `a_REM(1/4) ≈ 3359` from (B.7)). The later statement wins.

### B.16.3 Route B proves the attack for almost every prime, given characteristic-zero distinctness [P, conditional]

The attack needs **one** line. The π-pencil
(`lambda_U = ev_eta`, `lambda_W = e_0 + eta^{m'} e_{m'}`, `eta in mu_256`) is a
single object over `Z[zeta_256]`. So there is no supremum inside the
probability, and the obstruction of B.5 does not apply.

Let `V_0` be the number of distinct **characteristic-zero** values of G28's twist
family at `(n', k') = (128, 64)`. Each value is
`gamma_T = N_T / D_T`, with
`N_T = -eta^{(k-1)/2} prod_Y (eta - y) prod_j w_j` and
`D_T = eta^{m'-1} sum_j w_j`, all in `Z[zeta_256]`, where `w_j = z_j - eta/z_j`.
Every conjugate satisfies `|N_T| <= 2^{m'} = 2^63` and `|D_T| <= 2k <= 128`.

For `gamma_T ≠ gamma_T'` in characteristic 0, put
`Delta = N_T D_T' - N_T' D_T ≠ 0`. Then

```text
|Norm_{Q(zeta_256)/Q}(Delta)| <= (2 · 2^63 · 128)^128 = 2^9088,
#{p > X : p | Norm(Delta)} <= 9088 / log2 X <= 35          (X = 2^254),
```

and similarly at most 3 primes divide any `Norm(D_T) <= 2^896`. G28 item 2 is
field-free (`⟨any⟩`): for `p` outside these sets, every key is a non-correlated
certificate mod `p`, and two keys collide mod `p` only if `p | Norm(Delta)`.
Averaging over `P_X` (`p = 1 mod 2^20`, `X < p <= 2X`,
`Pi_X ≈ 2^227.5` by (B.2)):

```text
E_p[#colliding pairs] <= (V_0^2/2) · 35 / Pi_X,
E_p[#lost keys]       <= V_0 · 3 / Pi_X.
```

**Theorem B.16.3.** *If `V_0 >= 1.5 · 2^127`, then for all but a
`2^-64` fraction of primes `p ≡ 1 mod 2^20` in `(2^254, 2^255]`:*

```text
eps_mca( RS[F_p, mu_{2^20}, 2^19], 1/2 - 8193/2^20 ) > 2^-128,
```

*i.e. rung `8193` is attacked, and so is every rung up to `12288` by G28 item
1's parenthesis.*

*Proof.* The number of distinct values mod `p` is at least
`V_0 - #colliding pairs - #lost keys`. With `V_0 <= 2^142.6` (the key count),
`E[#colliding pairs] <= 2^{284.2 + 5.13 - 227.5} = 2^61.8`. By Markov,
`Pr[#colliding pairs >= 2^126] <= 2^-64.2`, and the lost keys are negligible.
Hence at least `1.5·2^127 - 2^126 = 2^127 >= p 2^-128` distinct bad `gamma`. ∎

This makes the "birthday heuristic `[C]`, not a height certificate" of
PRIZE_GRAPH update 3 rigorous **on average over primes**. Two inputs remain:
- **(D0)** characteristic-zero distinctness: `V_0 >= 2^127.6` among `≈ 2^142.6`
  keys, with `2^133.5` keys rigorously counted (G28 item 8). This is G28 item
  5(c), "`M/L = M'/L' ⟹` equal keys", a statement about real cyclotomic units
  at conductor 256. Distinctness up to a factor `2^6`–`2^15` among the keys
  suffices, which is far weaker than full distinctness.
- **The named prime.** BLS12-381's `r` is one prime of `P_X`. The theorem says
  it is attacked unless it lies in an exceptional set of density `<= 2^-64`.
  That is evidence, not a certificate (B.2's granularity). A certificate needs
  the lattice-type argument the repo used for (★′).

**Asymmetry [D].** Route B does what B.5 said it cannot do for safety, but for
attacks. A fixed explicit line turns "for all lines" into "for one line", and
then averaging over primes needs only heights. **Averaging over the field
certifies attacks and cannot certify safety.**

### B.16.4 Where the safety question now stands [D]

1. At `rho = 1/2` the question is no longer whether (RB) has `2.5` bits of room.
   It is (D0): whether the reflection crystal's values are distinct in
   characteristic 0. If (D0) holds, `a* = 8193` is false for almost every prime
   (B.16.3), and the frontier moves into `[12289, 16385]`. At `n' = 64` the
   twist count is `2^69.1`, far under budget, so the candidate safe rung is
   `16385` as far as these strata are concerned.
2. At `rho = 1/4, 1/8, 1/16` both known crystals are under budget at the repo's
   answer points by `11`–`50` bits (table). The remaining safety question is
   the one B.4–B.5 isolate: no *other* crystal (another `H_pt`, by G29's
   trichotomy only rotations are left, the comb lines) and no accidents. The
   rotation stratum's entropy rate is the one number not derived here (G29
   item 5 owes it).
3. **Decisive cheap test (not run).** Lane G G28 item 8 and G29 item 5 name
   it: count the distinct `gamma` of the explicit twist family at
   `(n, N, a) = (64, 32, 3)`. The prediction is `≈ 2.6 C_1 ≈ 7·10^8`, and STATE
   Lane B gives `≈ 1.73·10^9` distinct values in the mixed stratum. It bears
   directly on (D0).

**Status of B.16.**
- [P] by the cited proofs: B.16.1.
- [P]: Theorem B.16.3, conditional on (D0), with the height constants above.
- [D]: the entropy rates (B.13), the rate table and the qualification of B.15.4.
- [C]: (D0) and the rate-`1/2` frontier move.

No experiments were run. The prize is not proved.

## B.18 Corrections to B.16 from the round note, and the crystal ceiling of the cavity route (RSB §32)

**2026-10-26. [X]/[D] attribution corrections; [P] the ceiling lemma and the
defect-redundancy identity; [D] consequences. No experiments were run for
this section.**

### B.18.1 Corrections to B.16 (the later statement wins)

1. **[X] Novelty of Theorem B.16.3.** The averaging-over-primes transfer for an
   explicit attack family already exists. It is the Markov transfer of round
   note §178(c), banked as §180 (`o026uo_ratio_transfer.py`). Its stated
   constant is that with `|V(256)| >= 2^128` characteristic-zero values,
   all but `2^-91.5` of admissible primes keep `>= 2^127` distinct. B.16.3 is
   an independent rederivation with a cruder height bound (`2^-64`). Its
   content stands, but it is not new.
2. **[X] "Decisive test not run" (B.16.4 item 3).** It was run. Round note §181
   (`o026up_klein_distinct_count.py`, 2026-10-20) counts the Klein-four
   (mirror × antipode) family at `(64, 32, 3)` exactly:
   `3 865 732 032 = 2^31.85` certificates, `1 686 268 908 = 2^30.65` distinct
   challenges mod a 61-bit prime. That is a lower bound on the
   characteristic-zero count, since distinct mod `p` implies distinct in
   characteristic 0. It agrees with Lane B's `1.73·10^9` prediction. Sharing
   per challenge grows `2^0.77 → 2^1.20` from `n = 32` to `64`
   (`+0.42` bits per doubling).
3. **(D0) in the round note's units [D].** o026up claim (4): at `(256, 3)` the
   exact certificate count is `2^153.25`. The transfer needs at most
   `2^25.25` certificates per challenge, i.e. `+12` bits per doubling over the
   two remaining doublings, against the observed `+0.42`. So (D0) holds with a
   wide margin if the trend persists. That is extrapolation over two doublings
   [D], which the round note also refuses to call a proof. The rate-`1/2`
   conclusion of B.16.2 stands with this support, and remains [C].

### B.18.2 The cavity loss is capped by the crystal [P]

RSB §32 reduces MCA safety on a line to a lower bound on the cumulative cavity
loss (32.7)/(32.12):

```text
sum_j kappa_j(L, pi)  >=  theta log W + lambda log 2,     uniformly in L.
```

**Ceiling lemma [P].** For every line `L`, every penalty schedule and every
reveal order `pi`, the exact losses `kappa_j^ex = -log(1 - D_j)` of (32.4) satisfy

```text
sum_j kappa_j^ex(L, pi) = log q + theta log W - log F_m(L) <= log q + theta log W - log M_L.   (B.14)
```

*Proof.* (32.4) gives the equality, and `M_L <= F_m` (§32.2) gives the
inequality. ∎

Any proved lower bound `C_theta(delta) <= inf_L E_pi sum_j kappa_j` is
therefore at most `log q + theta log W - sup_L log M_L(delta)`. The explicit
crystal lines of B.15–B.16 make `sup_L M_L >= V_X(delta)`, where `V_X` is the
number of distinct values of crystal stratum `X`. So:

```text
(32.12) provable at delta  ==>  log2 V_X(delta) <= log2 q - lambda   for every crystal stratum X.    (B.15)
```

**Reading [D].** The best radius the cavity route can ever certify is the
crystal frontier `delta_crystal` of (B.13). The ceiling is attained up to
`theta log W` only if the method loses no entropy beyond the crystals. At the
prize instance at rung `8193`:
- **Clique stratum** (`V = 2^124.15`): the ceiling leaves `2.7` bits over
  `lambda = 128`.
- **π-pencil** (`3.97 C_1 = 2^125.09`, CLOSING_PROOF_ASSEMBLY §3): it leaves
  about `1.8` bits.
- **Reflection stratum** at rate `1/2`, if (D0) holds (`2^142.9` keys; §181's
  trend): `(32.12)` is **false** at rung `8193`, with `log2 q - log2 V ≈ 112`
  bits against the `128` needed. No cavity certificate exists there, for any
  decomposition or truncation.

The §32 programme should therefore state its closing lemma at radii below the
crystal frontier: at rate `1/2`, rung `>= 16385` (or `>= 12289`, by the
half-octave) if (D0) holds. At rates `1/4, 1/8, 1/16` the repo's answer points
leave `11`–`50` bits of ceiling (B.16.2 table).

### B.18.3 On the crystal, the exact defect decomposition repeats itself [P]

§32.2 lets the `b - k` syndrome defects of a support `S` be chosen in any
consistent coordinates. Take a clique support at rung `M`,
`S = pi^(-1)(J')` with `|J'| = k' + 1`. Then `b - k = M`. Choosing the
parity-check matrix in polyphase form, `H_S = I_M ⊗ h'_{J'}`, where `h'_{J'}` is
the single check of `RS[k']` on the `k'+1` labels of `J'`, the `M` defects of
`S` are one per row. On a carrier line `u = c U(X^M)`, `w = c W(X^M)`, row `j`
of `A_S + z B_S` equals `c_j · h'_{J'}(U + zW)` (B.15.2). Hence

```text
v_{row j}(z, S) = v_{row 0}(z, S)     for every j with c_j ≠ 0.               (B.16)
```

The `M` defects of a crystal support are **one constraint repeated `M`
times**. In the cavity expansion, the first reveal of that constraint can
produce loss on `S`. The other `M - 1` reveals find `S` already
penalised at the same `z`, so they add only the finite-`beta` leakage
`O(exp(-beta))` on the crystal supports. That is the mechanism by which
(B.14) caps the loss.

The same holds on the reflection stratum after quotienting by `sigma`
(B.16.1): the three conditions `A, B, YB` collapse to one on `E_chi`.

**Consequence for the closing lemma [D].** A uniform lower bound on
cumulative cavity loss that charges each defect separately, e.g. "every
reveal costs at least `c`", is false: on crystal lines most reveals cost
`O(exp(-beta))`. RSB §32.8 already declines to assert per-step positivity,
and (B.16) is the explicit reason. A workable form of (32.12) must count
effective defects after quotienting by the pointwise stabiliser `H_pt` of
the line (G29 Theorem S):
- lines with `H_pt = 1` have three independent conditions per twisted
  certificate, and no twisted certificates at all (first moment `2^-258`);
- lines with nontrivial `H_pt` have their effective defect count reduced by
  the symmetry, and their loss is bounded by (B.14) with the stratum
  entropy.

In the RSB note's terms: replicas sharing a challenge on a symmetric line are
**not** conditionally independent across the repeated defects, and the
positive multi-overlaps `R_{j,r}` are maximal (`= R_{j,1}`) on the repeated
blocks. The favourable two-replica variance term (32.10) vanishes exactly
there.

### B.18.4 Combined picture [D]

| quantity | value at the prize (`rho = 1/2`, BLS12-381) | source |
|---|---|---|
| glass / REM frontier | `a ≈ 4115` | B.3, B.12 |
| clique crystal (proved count) | safe from `a = 8193` by `2.7` bits | B.15, G1.2 |
| reflection crystal (keys `2^142.9`, (D0) supported by §181) | attacks up to `a = 12288` | B.16, G28–G29, §178–§181 |
| cavity route ceiling | `= crystal frontier` | B.18.2 |
| averaging over primes | certifies the attacks (§180), cannot certify safety | B.5, B.16.3 |

**Status of B.18.**
- [X]: two attribution corrections to B.16.
- [P]: the ceiling lemma (B.14)–(B.15) and the defect identity (B.16).
- [D]: the prize-instance readings.
- [C]: (D0) beyond `n = 64`.

No experiments were run. The prize is not proved.

## B.17 The rotation (comb) stratum

**2026-10-26. [P] as cited; [T] exact closed-form evaluations (a one-line
`math.comb` sum, no enumeration); [D] readings. Sources: O026 §115 (two-term
lines), §116 (the periodic side), NS1003 §31 via PRIZE_GRAPH (answer points
at four rates), Lane G G29 item 2(c), framework §§357–358, CLOSING_PROOF_ASSEMBLY
§2.3.**

### B.17.1 Which family it is [P] / [D]

Apply G29's trichotomy at the **full** level (`n` points, functionals on
`F[X]_{<= r-1}`), not at the folded level. A rotation `x -> omega x` of order
`o` acts diagonally on monomials, and an eigen-pencil is supported on one
residue class of exponents mod `o`.

The two-term line of O026 §115 is `c_1 = x^{k+M} + eps x^{n-M}`, `c_2 = x^k`,
with `M | k`. All three exponents are `≡ 0 mod M`. Hence `u, w` are functions of
`X^M`: **the line is pointwise fixed by `mu_M`, i.e. it is a pull-back with
trivial carrier `c = 1`** (the `c = 1` member of B.15.2). Its `H_pt`-symmetric
certificate sets are the `mu_M`-periodic `T`. So the ternary/diameter attack
family (CLOSING_PROOF_ASSEMBLY §2.3, `3^82` at rung `8192`) **is** regime (c)
at the full level, with `o = M = 4096`.

Note a terminology clash: framework §357's "comb-type witnesses" are the
block-times-comb **carrier** pencils, i.e. the clique layer of B.15, not this
family.

**What makes it census-bearing [P].** Rotation symmetry alone only reduces
the problem to the quotient at level `N = n/M` (B.12's orbit reduction, no gain
by itself). At level `N` the family sits at rung `a' = 2`: `T` periodic forces
`a ≡ 0 mod M`, so `a = 2M`, and the planes have codimension 2. Free incidence
comes from the quotient line's Fourier sparsity. In §115(b)'s window the three
monomials meet only `e_0`, `e_t` and `e_M`. So:
- the upper row is `1 + eps(-1)^t zeta^{Sigma T}`, which does not involve
  `gamma`;
- `c_2 = x^k` never enters an upper row.

In B.1's geometry, the `W`-syndrome lies in every upper-row hyperplane `h1_Y`,
and the `U`-syndrome lies in `h1_Y` iff the **sign condition**
`zeta^{Sigma T} = -eps(-1)^t` holds. That is a congruence on `Sigma Y`
selecting a `1/N` fraction of base sets `Y`. On that class the whole line lies
in `h1_Y` and meets the remaining hyperplane `h2_Y` in one point,
`gamma = ∓e_1(Y)`. So the codim-2 incidence is free on a congruence-selected
subfamily.

The mechanism is §115's "the top record `e_t(T) = zeta^{Sigma T}` is a root
of unity": an arithmetic identity of `mu_N`. It is not a rank drop from a
symmetry of the folded pencil. At level `N` the quotient line's `U` and `W` lie
in **opposite** antipodal eigenspaces (odd vs even exponents). By G29 item 0
that is a set-stabiliser, `gamma -> -gamma`, not `H_pt`. So the family is
regime (c) at the full level and outside G29's folded-level strata. G29's
folded-level regime (c) is a further sub-case.

### B.17.2 Generating function and entropy rate [P] for the count, [D] for the rate

The certificate `∓e_1(Y)` is a subset sum over the `N`-gon. Pair `y` with `-y`
(`h = N/2` antipodal classes). Per class the **values** are `{0, +y, -y}`:
empty and full both give 0, a single point gives `±y`. The `y_i`, `i < h`,
form a `Z`-basis of `Z[zeta_N]` (`N` a power of 2), so distinct ternary patterns
give distinct values in characteristic 0 (NS1003 §31 cites Lam–Leung for the
exact count). With the size constraint `|Y| = N(1-rho) - 2`, a pattern with
`z` zero classes is realisable iff `z >= d := ||Y| - h|` and `z ≡ d (2)`:

```text
V_rot(N, rho) = sum_{z >= d, z ≡ d (2)} C(h, z) 2^{h-z},      census = V_rot / N (sign cut),     (B.17a)
h_rot(rho)   = (1/2) max_{zeta >= |1 - 2 rho|} [ H2(zeta) + 1 - zeta ]   bits per label of the N-gon.   (B.17b)
```

The unconstrained maximum is at `zeta = 1/3` (value `log2 3`), so
`h_rot = (1/2) log2 3` for `rho >= 1/3`; otherwise `zeta = 1 - 2 rho`.

| `rho` | `h_rot` | `h_clique = H2(rho)` | `h_refl` (B.13) |
|---|---|---|---|
| `1/2` | `0.792` | `1.000` | `1.161` |
| `1/4` | `0.750` | `0.811` | `0.929` |
| `1/8` | `0.531` | `0.544` | `0.610` |
| `1/16` | `0.334` | `0.337` | `0.372` |

**Per label the rotation stratum is the smallest.** It wins because of its
**bracket**, the rungs one period reaches:
- rotation at period `M`: every rung `<= 2M` (§115(b), monotonicity);
- reflection: up to `1.5M` (G28 item 1, carrier roots in one half-clique);
- clique: `M + 1` (with the same half-octave extension, G28 item 1).

In rung-normalised units (bits per `n/a` at the bracket's right end),
`c_X = h_X · (1 + w_X)`:

```text
c_rot = 2 h_rot = 1.585, 1.500, 1.061, 0.669;   c_refl = 1.5 h_refl = 1.741, 1.393, 0.915, 0.558;
c_clique = h_clique (rung M+1) = 1.000, 0.811, 0.544, 0.337        (rho = 1/2, 1/4, 1/8, 1/16).   (B.17c)
```

The order `o` is the period `M`. A larger `o` gives fewer labels
`N = n/o` at a higher rung `2o`. The count exponent `≈ h_rot · n/o` against the
budget picks the **largest `o = 2^j` with census over budget**. That is the
`o` that sets the frontier, not an entropy maximiser in `o`.

### B.17.3 Frontier [T] / [D]

Exact evaluation of (B.17a) at `n = 2^20`, budget `log2 q - lambda = 126.86`
(the `log2` of the census after the sign cut):

| `rho` | period `M = 4096` (rungs `<= 8192`) | `M = 8192` (rungs `<= 16384`) | `M = 2048` (rungs `<= 4096`) | last attacked rung | NS1003 §31 |
|---|---|---|---|---|---|
| `1/2` | `193.9` over | `93.4` under | — | `8192` | `8192` |
| `1/4` | `182.5` over | `87.9` under | — | `8192` | `8192` |
| `1/8` | `129.3` over (by `2.4` bits) | `62.7` under | — | `8192` | `8192` |
| `1/16` | `81.7` under | — | `165.9` over | `4096` | `4096` |

**The rotation stratum alone reproduces the attack side of the answer point at
all four rates** [T]. In particular, the `rho = 1/8` row survives by only `2.4`
bits: at a field about 3 bits smaller (e.g. BN254's `253.6` with
`lambda = 128`), the `1/8` row's last attacked rung would drop to `4096`.

**Who sets which side [D]:**
- *Attack side:* the rotation stratum at all four rates, because its bracket
  reaches `2M`. The reflection stratum can move it only at `rho = 1/2`, to
  `12288`, conditional on (D0) (B.16, B.18.1). The clique stratum never sets
  it.
- *Safety side at `a* = M+1`:* the strata that reach rung `M + 1` from period
  `M` are the clique (`2.03 C_1`), reflection/twist and π-pencil layers.
  Rotation at period `M` reaches it with census `≈ 2^{h_rot n/M}/(n/M)`
  (`2^93.4` at `rho = 1/2`), far under budget. So the rotation stratum does
  not enter (RB).

**How a rung-2 family fits the hyperplane picture [D].** It fits after one
reduction. On the congruence class of `Y`, the line lies in the first
hyperplane `h1_Y`, and the codim-2 incidence becomes a hyperplane incidence
inside `h1_Y`. The price is the sign cut `1/N`, which costs `log2 N` bits
and nothing exponential. The hyperplane/crystal frontier (B.13) applies with
`H_X = c_rot` and bracket rounding: the continuous crossing
`a ≈ c_rot · n/(126.86 + log2 N)` is about `12 300` at `rho = 1/2`, which lies
inside `(8192, 16384]`, so the discrete frontier is `8192`. §116(a) makes this
exact: no line reaches rung `2M + 1` on `mu_M`-periodic sets.

**Status.**
- [P]: the identification of the two-term family as the trivial-carrier
  rotation pull-back, the free-incidence mechanism (from §115(b)), and the
  count (B.17a).
- [T]: the frontier table (closed-form sums).
- [D]: the entropy rates, the bracket normalisation (B.17c) and the side
  attribution.

The prize is not proved.

## B.19 Two corrections, and (D0) reduced to cross-skeleton sharing

**2026-10-26. [X] one correction to B.17; [T] aggregation of the committed
§181 bucket summaries (no rerun; the o026up harness passes in its default
mode); [D] the reduction of (D0).**

### B.19.1 [X] Direction of the `rho = 1/8` fragility (B.17.3)

B.17.3 says that at a field about 3 bits smaller "the `1/8` row's last
attacked rung would drop to `4096`". The direction is reversed. Re-evaluating
(B.17a) gives census `log2(V_rot/N) = 129.29` at `rho = 1/8`, `N = 256`
(`M = 4096`). Rung `8192` is attacked iff the census exceeds
`log2 q - lambda`, i.e. iff `log2 q < 257.29` at `lambda = 128`.
- BLS12-381 (`254.86`): attacked by `2.43` bits.
- BN254 (`253.6`): attacked by `3.7` bits.

A **smaller** field makes the attack easier. The `rho = 1/8` row is fragile
only toward **larger** fields: a field of at least `2^257.3` (or a security
target `lambda >= 130.4` at BLS12-381) would leave rung `8192` unattacked by
this family. The `1/8` answer point moves to `4097` only if no other stratum
covers `(4096, 8192]`. The attack also needs the `2^129.3` values to stay
`>= 2^126.86` distinct mod `p`. That is a `2.4`-bit margin, and the Markov
transfer of §180 covers it for almost every prime. At BLS12-381 it needs its
own lattice certificate, as (★′) did for `rho = 1/2`.

### B.19.2 (D0) is a statement about cross-skeleton sharing, which is flat

The §181 census splits sharing into two kinds.

1. **Within a skeleton.** By o026gb G5 (exact at `(32,16)`, 40 random
   skeletons at `(64,32)`), a skeleton with `m` mirror pairs carries
   `2^m · #pins` certificates and exactly `2^m · rho · comp` distinct `gamma`.
   Here `comp` is the number of components of the pinned sign vectors under
   flipping zero-sum blocks, the G28 item 4(b) reflection.
2. **Across skeletons.** The same `gamma` is produced by different skeletons.

o026gb G7's lower bound `LB(n') = sum_{admissible skeletons} 2^m rho` already
takes the worst case `comp = 1`. It gives `log2 LB(128) > 141.9`, which is
`15` bits over budget at `(256, 3)`. Within-skeleton sharing therefore
**cannot** break the attack, however fast it grows, and the "certificates per
challenge" trend of o026up claim (4), `+0.42` bits per doubling, mixes in a
quantity that does not matter.

What can break the attack is cross-skeleton sharing. Distinct `gamma` is at
least `LB / sigma`, where `sigma` is the mean number of skeletons per
`gamma`. Aggregating the 128 committed bucket summaries
(`notes/o026_scripts/klein_census_20261020/buckets64.txt`):

| `(n, k, a)` | distinct `gamma` | `gamma` from one skeleton | mean skeletons per `gamma` `sigma` | source |
|---|---|---|---|---|
| `(32, 16, 3)` | `1030` | `940` (`91.3 %`) | `1144/1030 = 1.111` | o026gb G6 |
| `(64, 32, 3)` | `1 686 268 908` | `93.6 %` | `>= 1.110` (`>64` counted as 65; `3576` `gamma` exceed 64) | buckets64, this section |

The certificate multiplicities per `gamma` are almost all powers of two:
`1, 2, 4, 8` cover `34.4 + 47.7 + 11.4 + 0.8 = 94.3 %`. That is the signature
of independent zero-sum flips inside a skeleton, i.e. G5's `comp`. So the
growth in "certificates per challenge" is within-skeleton.

**Reduction [D].** At `(256, 3)`, (D0) and hence the attack on rung `8193`
for almost every prime (via §180) follows if `sigma(256) <= 2^14.9`. The
measured `sigma` is `1.111 → 1.110` from `n = 32` to `n = 64`, flat to three
digits. This replaces the round note's "needs `+12` bits per doubling against
`+0.42` observed" with "needs `sigma` to grow from `1.11` to about `30 000` in
two doublings, against no measured growth". It is still an extrapolation
over two doublings [C], but of a flat quantity.

**What would make it a theorem.** A cross-skeleton injectivity lemma:
different skeletons give different characteristic-zero `gamma` up to a
bounded factor. By G28 item 4 a value is
`± 2^{m'-1} prod_P s_c^2 prod_W |s_c| / |sum_K ± s_c|`, with the `s_c`
multiplicatively independent real cyclotomic units at 2-power conductor.
Two skeletons sharing a value must satisfy
`sum_K ±s / sum_K' ±s = (a unit monomial)`. That is an equation of
S-unit/Lam–Leung type over `Q(zeta_256)^+`, and it is the natural target for
(D0). The `3576` values with more than 64 skeletons at `n = 64` are where to
look for a systematic family of such identities first. They are not
available individually in the committed summaries.

**Status of B.19.**
- [X]: B.17.3's `rho = 1/8` direction.
- [T]: the aggregates of buckets64 and the re-evaluation of (B.17a).
- [D]: the reduction of (D0) to `sigma <= 2^14.9`.
- [C]: `sigma` flat beyond `n = 64`.

The prize is not proved.

## B.20 Cross-skeleton collisions: the norm filter and the unit-type family (derivation)

**2026-10-26. [P] the value formula in class coordinates, the same-transversal
injectivity lemma and the norm filter; [D]/[C] the identification of the
systematic collisions and the predictions to test. Paper derivation; no
computation for this section.**

Setting: the mixed (Klein) stratum of B.16/B.19 on the π-pencil, folded size
`n'`, `theta = pi/N` with `N = 2n'`. The classes `c` (mirror classes of
labels) carry the values `S_c = sin((2c+1) theta)`, `0 <= c < h = n'/2`.

### B.20.1 Values in class coordinates [P]

From G28 item 2 write `xi^2 = eta`, `w_j = z_j - eta/z_j = 2i xi sin(phi_j)`
and `|eta - y| = 2 S_{c(y)}`. Every angle `phi_j` and `(1/2) arg(eta/y)` is an
odd multiple of `theta`. A skeleton assigns each Klein orbit (class) a type:
- empty;
- antipodal, the set `A`, contributing one label;
- mirror/transversal, the set `Mi`, with a sheet sign `eps_c`;
- full, the set `F`, contributing two labels.

The hole orbit `O_0` is a distinguished class with its own fixed factor per
type. Then

```text
gamma = Phi · 2^{d} · prod_{c in A ∪ Mi} S_c · prod_{c in F} S_c^2 / D,     D = sum_{c in Mi} eps_c S_c,   (B.17)
```

with `Phi` one phase common to the whole stratum (the pin rule fixes it; G28
item 4, "all bad `gamma` are real up to one phase") and `d` depending only on
`|T|`. The degree `|A| + |Mi| + 2|F|` (with `O_0`'s contribution) is fixed by
`|T|`.

### B.20.2 Same transversal set ⟹ same skeleton [P]

**Lemma.** If two skeletons have the same signed transversal set
`(Mi, eps)`, up to a global sign, and the same `gamma`, they are the same
skeleton.

*Proof.* Equal `gamma` and equal `D` (up to sign) force
`prod S_c^{e_c} = ± 2^{d'-d} prod S_c^{e'_c}`, with `e_c = [A] + [Mi] + 2[F]`.
The only multiplicative relations among `{S_c} ∪ {sqrt 2}` modulo torsion are
generated by `prod_c S_c = sqrt2 · 2^{-h}`. (The units
`S_c/S_0` are the standard independent cyclotomic units of 2-power conductor;
see Washington, *Cyclotomic Fields*, Thm 8.2. `S_0` has nonzero `pi`-adic
valuation.) So `e' - e` is a multiple of `(1, ..., 1)`. Equal degree forces
`e' = e`, and on classes outside `Mi`, `e_c = 1` means `A` and `e_c = 2` means
`F`. ∎

So **every cross-skeleton collision changes the transversal sum.** This
covers the "sign-flip of zero-sum blocks" sharing of B.19 as well: those
flips act on `A`'s label choices inside one skeleton, change only the phase,
and the pin cancels it.

### B.20.3 The norm filter [P]

Each `2i xi S_c = zeta^{a} - zeta^{-a}` (`a` odd, `zeta = e^{i theta}`) has
ideal `(1 - zeta)^2`, supported on the unique prime above 2. If two skeletons
with transversal sums `D`, `D'` collide, then `D'/D = 2^{x} prod S_c^{f_c}` by
(B.17), and therefore

```text
(D')_odd = (D)_odd     (prime-to-2 parts of the ideals agree),     |Norm D'| = 2^{y} |Norm D|.     (B.18)
```

By B.20.2 each signed transversal set produces a given value from at most one
skeleton. Hence, for every value `gamma`,

```text
#skeletons(gamma) <= #{ signed transversal sets (Mi, eps) : (D)_odd = a_gamma }.     (B.19)
```

**Collisions are confined to signed sine sums with the same odd ideal.**

### B.20.4 Two kinds of shared ideal [D]/[C]

1. **Unit-type sums: `(D)_odd = (1)`, i.e. `|Norm D|` a power of 2.** Then `D`
   is a 2-power cyclotomic unit times a power of `(1 - zeta)` at some level,
   and `gamma` is a monomial in sines. All such skeletons compete for the same
   monomial values, so this is the systematic family. Known members:
   - `|Mi| = 1`, the merges of G28 item 4;
   - Dirichlet kernels: `sum_{j<k} sin(b + 2jx) = sin(kx) sin(b+(k-1)x)/sin x`,
     where `kx` and `b + (k-1)x` are again odd multiples of `theta` for odd
     `k`, giving a monomial;
   - punctured cosets: a full `mu`-coset of transversal angles sums to 0, so
     removing points leaves minus the removed ones;
   - products of geometric series (sumsets of arithmetic progressions);
   - the half-angle identities
     `sin x + sin y + sin z = 4 cos(x/2) cos(y/2) cos(z/2)` when
     `x + y + z ≡ pi`, monomial at the next level `2N`.

   **[C] Prediction:** the heavy tail at `n = 64` (`3576` values with more than
   64 skeletons, B.19) consists of unit-type denominators. Their share of all
   skeletons falls as the typical transversal count `|Mi| ≈ K/3` grows, since
   unit-type signed `k`-sums are polynomially few against `C(h,k) 2^k`. So
   `sigma(n')` should be **non-increasing** in `n'`, consistent with
   `1.1107 → 1.1099`.
2. **Non-unit sums with a common odd ideal.** Odd primes dividing `Norm D`
   split completely in `Q(zeta_{2N})` (they are `≡ 1 mod 2N`, or are inert
   powers). A collision needs the **same** prime ideals, not conjugate ones:
   Galois conjugate sums have conjugate ideals and give distinct values.
   Coincidences of this kind are sporadic, with no structural source
   identified.

### B.20.5 Consequences for (D0), and the tests that need no 5-hour rerun

**Rigorous form [P].** By (B.19),

```text
sigma(n') <= max over odd ideals a of #{ (Mi, eps) admissible : (D)_odd = a },
```

so (D0) at `(256, 3)` follows from a bound `<= 2^14.9` on that fibre size. The
unit fibre `a = (1)` is the only fibre that can plausibly be large. It is an
explicit, enumerable family: signed sine sums of 2-power norm.

**Tests (cheap; not run, pending go-ahead):**
- **(T1)** At `(32, 16, 3)`, where the full census is in o026gb, every value
  with at least 2 skeletons should satisfy (B.18). This is a consistency check
  of B.20.3. Also record how many have unit-type `D`.
- **(T2)** At `n' = 32` and `64`, generate the unit fibre directly. Enumerate
  signed transversal sets `(Mi, eps)` of the admissible sizes with
  `|Norm D|` a power of 2, using norms in `Z[zeta_{2N}]`, not modular
  reductions. Count the skeletons they produce and their values. The
  prediction is that this reproduces the `>64`-skeleton tail of buckets64 and
  most of `sigma - 1`.
- **(T3)** At `n' = 128`, apply the same generator to the unit fibre alone.
  This bounds the dominant term of `sigma(256)` without enumerating the
  `2^153` certificates.

If (T2) matches the tail, (T3) plus a proved bound on non-unit odd-ideal
fibres would give (D0). That would make the rung-`8193` attack hold for almost
every prime, via §180, without the 5-hour census.

**Status of B.20.**
- [P]: (B.17), the same-transversal lemma (modulo the cited unit-basis
  fact) and the norm filter (B.18)–(B.19).
- [D]: the two-kind split.
- [C]: the heavy-tail prediction and `sigma` non-increasing.

No computation was done for this section. The prize is not proved.

**[X] Small correction to B.15.4 (from the o026ym harness).** The BN254 horizon `n'_max = 129` was a continuous reading. Folded sizes
are even, so the harness asserts `128`. The coset period `M = 8192` is unchanged.

## B.21 Tests (T1)–(T3): collisions live on small-norm denominators, which vanish by `n = 128`

**2026-10-26. [T] T1 exhaustive at `(32,16,3)`; [M] T2/T3 sampled with exact norms in `Z[zeta_n]`; [D] reading.
Harness `experiments/o026yn_collision_norms.py` (round note §228).**

- **(T1) [T].** Over all `1030` mixed values at `(32,16,3)`, with exact norms:

  | | unit type | not unit type |
  |---|---|---|
  | `>= 2` skeletons | `81` | `9` |
  | `1` skeleton | `348` | `592` |

  Every value with `>= 3` skeletons is unit type. The 9 non-unit collisions all have odd norm exactly `961 = 31^2`. So collisions
  are confined to denominators of tiny odd norm. B.20.4's "unit fibre only" is slightly too narrow: the right statement is
  "small-norm fibres".
- **(T2)/(T3) [M].** Skeleton-weighted samples (o026gb G6's sampler) with the odd norm of each value computed exactly:

  | `n` | samples | unit type | odd norm `< 2^20` | `log2` odd norm, 10/50/90 % |
  |---|---|---|---|---|
  | 32 | 2000 | `0.4635` | `1.0000` | `0.0 / 9.9 / 14.0` |
  | 64 | 1500 | `0.0693` | `0.2700` | `14.0 / 28.3 / 41.8` |
  | 128 | 300 | `0` | `0` | `67.6 / 91.7 / 112.1` |
  | 256 | 40 | `0` | `0` | `221.9 / 244.1 / 276.0` |

- **Reading [D].** At the prize horizon `n = 256` the denominators have odd norms of about `2^220`–`2^276`. A cross-skeleton
  collision there needs two distinct skeletons sharing one odd ideal of that size, among about `2^143` values. The small-norm
  fibres that carry every collision at `n = 32` were not seen in 300 samples at `n = 128` or 40 at `n = 256`. This
  replaces the plan of T2 (generating the unit fibre to match the `n = 64` tail) with a direct sampling of the fibre sizes.

The flat `sigma = 1.11` at `n = 32, 64` (B.19) is consistent with this: the small-norm share falls from 100 % to 27 % while the
number of small-norm denominators per ideal grows. The prediction for `sigma(256)` is "close to 1". (D0) needs `<= 2^14.9`.

**Status.**
- [T]: T1.
- [M]: T2/T3.
- [C]: no small-norm family of density below the sampling resolution (`< 1/40` of values at `n = 256`) carries `2^{14.9}`-fold
  sharing.

A proof would bound the number of signed transversal sums with a common odd ideal of norm `>= 2^{200}`. The prize is not proved.

## B.22 The ideal-sharing bound is Conjecture U; (D0) reduced to bounded associate classes

**2026-10-26. [X] attribution; [P] the reduction (given B.20.2); [T] class censuses at small conductor; [X] a structural
guess refuted. Harness `experiments/o026yo_associate_classes.py` (round note §229).**

**[X] Attribution.** B.20's reduction (a collision is a relation between two transversal sums by an explicit cyclotomic unit) is
round note §184(d), where the transversal sums are called "dipole sums". §184(d)(i) already notes that a single fixed dipole gives
only `2^108.85 < 2^128`. The open step, the size of associate classes of `{0, ±1}` vectors in `Z[zeta_{2^k}]`, is §184(f)'s
**Conjecture U**. The "ideal-sharing bound" asked for in B.21 is that conjecture. B.20.2's within-skeleton structure is confirmed
exactly: values in one skeleton and sheet choice are `R` or `{R, -R}` (204 of 204 two-value groups at `(32,16,3)`).

**Reduction [P], given B.20.2.** Call `x, y` *associate* if `y/x ∈ ⟨S_c, 2⟩`, the only ratios a value equality can produce. The hole
orbit is one of the `h` classes. For a value with non-2-power-norm denominator `D`, each signed transversal sum in the associate
class of `D` contributes at most one skeleton. So

```text
V_0 >= (1 - f_unit) · LB / C,
```

where:
- `LB = 2^141.9` is the number of skeleton-values (o026gb G7);
- `f_unit` is the share of skeleton-values with a 2-power-norm denominator;
- `C` is the largest non-unit associate class at `n = 256`.

Then **(D0) ⟸ (1 - f_unit)/C >= 2^-14.3**. For example, `C <= 2^13` and `f_unit <= 1/2` suffice. §228 measured `f_unit`: no unit
type in 40 samples at `n = 256`.

**Evidence for small `C` [T].** Exhaustive within the stated support windows:

| conductor | sums tested | largest non-unit class | 2-power-norm classes up to |
|---|---|---|---|
| `n = 32` | all 3280 | 2 (37 pairs) | 10 |
| `n = 64`, support `<= 5` | 86 944 | 3 (two classes; 129 pairs) | 13 |
| `n = 128`, support `<= 3` | 20 864 | 1 (all singletons) | 1 |

Windowed counts can miss associates of larger support, so they are lower bounds on class size within the window. Associate
relations exist at `n = 256` too: a sampled search with sine ratios on at most 2 classes found short associates for `23.7 %` of
size-`~25` transversal sums, `0.74` per sum on average. The commonest multiplier is `4 S_a S_{63-a} = 2 sin((2a+1) pi/128)`,
product-to-sum by one coarser sine.

**[X] Structural guess refuted.** "Every associate relation is a chain of product-to-sum steps by one coarser sine." Such single
steps connect only `14/37` (`n = 32`) and `12/131` (`n = 64`, support `<= 5`) of the non-unit classes. Classes are small but are
not generated by that one mechanism.

**Status.**
- [P]: the reduction (given B.20.2 and the cited unit independence).
- [T]: the class censuses.
- [C]: `(U_C)` with `C <= 2^13` at `n = 256`, Conjecture U in the form the attack needs.

The prize is not proved.

## B.23 What a proof of (U_C) cannot use, one parity constraint, and wider windows

**2026-10-26. [P] parity lemma; [D] why embedding-geometry bounds fail; [T] wider censuses.**

**Parity lemma [P].** `Z[zeta_{2N}] = Z[t]/(t^N + 1)` with `N` even is graded by exponent parity, and every class sine
`(t^a - t^{-a})/2i` (with `a` odd) is odd-graded. If `y = 2^m prod S_c^{f_c} x` with `x, y` signed sine sums (both odd-graded), then
`sum_c f_c` is even. No single sine ratio links two sums. The shortest relations have degree 2, e.g. `4 S_a S_{63-a}` (B.22).
Asserted on every association in o026yo.

**[D] Why the height/regulator route does not prove (U_C).** The constraints are:
- `|sigma(y)| <= ||b_y||_1`;
- Parseval, `sum_k |y_k|^2 = N ||b_y||^2`;
- `|Norm y| >= 2^{-O(N)}`.

These confine the log-vector of the unit `u = y/x` to a region whose slack is
`N log(2h) - 2 log|Norm y| ≈ 300` bits at `n = 256` (typical `|sigma(y)| ≈ sqrt(k)` against the maximum `2h`). That is wider than the
shortest vectors of the sine-unit lattice (about 10 nats). The volume/covolume ratio is about `e^{92}/e^{149} = e^{-57}`, consistent
with near-singleton classes. Every rigorous lattice-point bound loses far more at rank 64:
- Blichfeldt's `d! vol/det + d` loses a factor near `e^{205}`;
- Henk's `2^{d-1} prod floor(2/lambda_i + 1)` gives about `21^{64}`.

Small classes come from the `{0, ±1}` arithmetic, not from the size of the embeddings. A proof must use the sparsity of `b_y`, for
example through the negacyclic identity `Delta_{f-}(Y) = ±2^m Delta_{f+}(X)`, where `Delta_a = (shift by a) - (shift by -a)`.

**Wider windows [T].**
- `n = 64`, support `<= 6` (343 200 sums): non-unit classes `316 104 × 1`, `1118 × 2`, `61 × 3`, `11 × 4`, `5 × 5`. The window
  maximum grows 2, 3, 5 at support 4, 5, 6, and 0.38 % of non-unit classes are non-singletons.
- `n = 128`, support `<= 4` (308 544 sums): every class is a singleton.

(D0) needs `C <= 2^13`, so these are far inside the requirement, but the growth with the window means full-support classes at
`n = 64` are not yet known.

**Status.**
- [P]: parity.
- [D]: the failure analysis.
- [T]: the censuses (scratch run, recorded in o026yo (7)).
- [C]: (U_C).

The prize is not proved.

## B.24 [X] Full support overturns §229's bounded classes; the right quantity is compatible associates

**2026-10-26. [T] full census at n = 64; [X] of B.22/§229's (U_C) and windowed evidence; [M]/[D] the corrected reduction.
Harness `experiments/o026yp_full_associate_census.py` (round note §230).**

At `n = 64` all `21 523 360` signed sine sums (up to sign) were classified. This is a C enumeration of the lattice key, with hash
merges verified exactly on samples.
- **[T]** All `180 464` sums of 2-power norm form **one** associate class.
- **[T]** The `21 342 896` non-unit sums form `5 747 200` classes. `81.5 %` of them lie in non-singleton classes. The largest
  class has `12 906 = 2^13.66` members, and the mean class size seen by a random sum is `652`.
- **[X]** The windowed censuses of B.22/B.23 (classes `<= 2, 3, 5`) were artefacts of the support window: associates of
  small-support sums have large support. (U_C) with `C <= 2^13` is false at `n = 64` already. B.22's reduction is valid but
  vacuous with these `C`.
- **[M] Compatibility.** A collision needs more than an associate. The ratio exponent `f` must equal `e' - e` with
  `e, e' ∈ {0,1,2}^h`, `e = 1` on `supp x`, `e' = 1` on `supp y`, equal degree, and no extra power of 2. Per sum in non-singleton
  classes, a size-weighted sample gives:
  - about `170`–`200` associates with no power of 2;
  - only about **`6`** class-wise compatible with equal degree.

  The skeleton constraints (pin, hole types, transversal-size rules) cut further. That is consistent with §181's measured
  `sigma = 1.11` at `(64, 32, 3)`.
- **[D] Corrected target for (D0).** The mean number of *fully compatible* associates per skeleton transversal sum at
  `n = 256` must be `<= 2^14.9`. It is a few units at `n = 64`. How it grows from 64 to 256 is not known. The full census cannot
  be repeated at `n = 256` (`3^64` sums). The next measurement is the growth from `n = 32` to `n = 64` of the compatible count,
  together with a sampled estimate at `128`.

**Status.**
- [T]: the census.
- [X]: §229's (U_C) and windowed evidence.
- [M]: the compatible counts.
- [C]: (D0).

The prize is not proved.

## B.25 [X] Two bugs behind §229, corrected numbers, and the growth of compatible associates

**2026-10-26. [X] the o026yo bugs; [T] corrected censuses; [D] the growth reading. Round note §231.**

**[X] Bugs.**
1. o026yo's class key contained `np.round(resid, 5)` of residuals of size about `1e-12`. These round to `+0.0` or `-0.0`, which
   have different bytes, so true classes were split. This, not only the support window as B.24/§230 said, produced §229's
   "classes of at most 2–5".
2. numpy's default `pinv` cutoff keeps a `4e-14` singular value of the generator matrix at `n = 128`, which broke every `n = 128`
   claim there (`||G G^+ G - G|| = 0.02`). At `n = 32` and `64` the error is about `1e-14`, so the C census of o026yp stands.

Both are fixed (`+0.0`; `rcond = 1e-10`).

**Corrected censuses [T]** (o026yo):

| window | unit sums (one class) | non-unit classes | largest | singletons |
|---|---|---|---|---|
| `n = 32`, full | `1048` | `400` (for 2232 sums) | `86` | `208` |
| `n = 64`, support `<= 5` | `8256` | `21 380` | `319` | `13 808` |
| `n = 128`, support `<= 3` | `3008` | `10 624` | `29` | `7552` |

Product-to-sum steps by one coarser sine join only `8/192` and `128/7572` of the non-singleton classes.

**Compatible associates and growth [T]/[M]/[D].** Exact at `n = 32`: **1.68** per non-unit sum (brute force over all pairs of
equal norm agrees). Sampled at `n = 64`: about **4.8** (o026yp, `5.9` in non-singleton classes times `0.815`). That is roughly
`×2.9` per doubling. Extrapolated over two more doublings, about `40` at `n = 256`, against the `2^14.9 ≈ 30 000` that (D0)
tolerates. This is a two-point extrapolation [D]. The skeleton's pin, hole and size rules reduce the count further, toward the
measured `sigma - 1 ≈ 0.11`.

**Status.**
- [X]: the two bugs and the affected statements of §229 and §230.
- [T]: the corrected censuses and the `n = 32` compatible count.
- [M]: `n = 64`.
- [C]: (D0).

The prize is not proved.

## B.26 Sine ratios are Dirichlet kernels; size-1 relations are bounded; what is left of (D0) is size `>= 2`

**2026-10-26. [P] kernel identity and the size-1 bound; [T] exactness at `n = 32`; [M] size distribution; [D] the obstruction.
Harness `experiments/o026yq_kernel_relations.py` (round note §232).**

Work in `R = Z[t]/(t^N + 1)` with `t` a primitive `2N`-th root of unity, class sines `s_a = t^a - t^{-a}` (`a` odd). A compatible
relation is `Y P_X = X P_Y` with ratio exponent `f = e' - e`. Its **size** is `r = |f+| = |f-|`, equal because degrees are equal.

- **[P] Kernel identity.** `s_a / s_b = t^{b-a} D_k(t^{2b})` with `D_k(z) = 1 + ... + z^{k-1}` and `k = a b^{-1} mod N`. This holds
  because `t^{2b}` is a primitive `N`-th root, so `(t^{2a} - 1)/(t^{2b} - 1)` is a geometric sum. A size-`r` ratio is a shifted
  product of `r` Dirichlet kernels, i.e. convolution with a generalised arithmetic progression. Checked exactly for every class
  pair at `N = 32, 64, 128`.
- **[P] Size-1 bound.** The class pair `(a, b)` determines `Y = X t^{b-a} D_k(t^{2b})`, so size-1 relations number at most
  `h(h - 1)` per sum. At the prize horizon (`h = 64`) that is `4032 = 2^12`, below the `2^14.9` that (D0) tolerates. **(D0) can
  only fail through relations of size `>= 2`.**
- **[T] Exactness.** Kernel convolution reproduces exactly the 1400 size-1 compatible pairs of the `n = 32` census.
- **[M] Sizes.**

  | `n` | `r = 1` | `r = 2` | `r = 3` | `r = 4` | `r = 5` | `r = 6` |
  |---|---|---|---|---|---|---|
  | 32 | 1400 | 432 | 40 | | | |
  | 64 (sampled) | 1009 | 554 | 213 | 88 | 19 | 2 |

  The size-1 share falls from 75 % to 54 %, and larger sizes decay by roughly `×2–2.5` per step. Size-1 kernel lengths
  `L = min(k, N - k)` spread over the whole range, with a bump near `N/3` (`3k ≡ ±1`).
- **[D] Obstruction for `r >= 2`.** The trivial count is about `h^{2r}`. Anti-concentration bounds work for short kernels on dense
  `X`, but long kernels act on sparse or structured `X` (a few-term `X` convolved with a long progression stays in `{0, ±1}`).
  Probabilistic bounds lose there. Closing (D0) needs an inverse theorem: a size-`>= 2` relation forces `X` into a structured family
  whose skeleton weight is small. That is the same kind of statement as the repo's Conjectures A and L. A sufficient form: the
  mean number of compatible relations of size `>= 2` per skeleton transversal sum at `n = 256` is at most `2^14.5`.

**Status.**
- [P]: the identity and the size-1 bound.
- [T]: the `n = 32` exactness.
- [M]: the sizes.
- [C]: the size-`>= 2` bound.

The prize is not proved.
