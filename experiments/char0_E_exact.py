"""E_ℂ computed EXACTLY in characteristic zero — no primes, no `min`, no fit.

`experiments/tower_lifting_enhancement.char0_E` estimates the char-0 count as
`min(E_first(q, s) for q in 6 large primes)`.  `condensate_measurement.md` §3
supplies the test that estimator has to pass — a structural count is *exactly*
p-independent, "a mod-p artefact could not be" — and it fails it: the six values
spread by 7.7% at `s = 32` and `s = 64`.  So the `min` is selecting the least
contaminated sample, not isolating a structural count.

The same document supplies the fix.  For `s = 2^v` a vanishing sum of `s`-th
roots of unity is exactly an antipodal cancellation (Lam-Leung; the `{ζ, −ζ}`
specialisation already proved twice in this project):

    Σ_k c[k]·ζ^k = 0   ⟺   c[k] = c[k + s/2]  for all k < s/2,

since ζ^{k+s/2} = −ζ^k and `{ζ^k}_{k<s/2}` is a basis of ℤ[ζ_s].

So for `E_first`-style counting — pairs `(A,B) ∈ μ_s³ × μ_s³` with `Σa = Σb` —
map each exponent `x` to `(x mod h, ±1)` with `h = s/2` and the sign negative on
the upper half.  A triple `A` then has a signed profile `v(A) ∈ ℤ^h`, and

    Σa = Σb  in ℂ   ⟺   v(A) = v(B),

so the exact count is `Σ_key n_key²` — a plain collision count with no prime in
it anywhere.  This is a direct count with no null model, which is the one kind
of measurement `condensate_measurement.md` §8 found never broke.
"""

from collections import defaultdict

from experiments.targetEprime_decomposition import E_first, primes_mod


def profile(xs, h):
    """Signed profile of a tuple of exponents, as a canonical sparse key."""
    v = defaultdict(int)
    for x in xs:
        v[x % h] += 1 if x < h else -1
    return tuple(sorted((k, c) for k, c in v.items() if c))


def char0_E_exact(s, w=3):
    """#{(A,B) ∈ μ_s^w × μ_s^w : Σa = Σb in ℂ}, exactly.  Requires s a power of 2."""
    assert s & (s - 1) == 0, "antipodal criterion needs s = 2^v"
    h = s // 2
    counts = defaultdict(int)
    stack = [((), 0)]
    # enumerate w-tuples without materialising them all
    def rec(depth, xs):
        if depth == w:
            counts[profile(xs, h)] += 1
            return
        for x in range(s):
            rec(depth + 1, xs + (x,))
    rec(0, ())
    return sum(n * n for n in counts.values())


if __name__ == "__main__":
    print("E_ℂ(s): exact char-0 count vs the min-over-6-primes estimator\n")
    print(f"{'s':>5}{'exact':>14}{'min-over-6':>14}{'error':>10}{'ratio':>9}")
    prev = None
    rows = []
    for s in [4, 8, 16, 32, 64, 128]:
        exact = char0_E_exact(s)
        qs = primes_mod(s, 60 * s * s, 400 * s * s, cap=6)
        est = min(E_first(q, s) for q in qs)
        err = (est - exact) / exact
        ratio = exact / prev if prev else float("nan")
        print(f"{s:>5}{exact:>14}{est:>14}{err:>9.2%}{ratio:>9.3f}")
        rows.append((s, exact))
        prev = exact
    print("\nexact ratios (per doubling) and implied exponent:")
    for i in range(1, len(rows)):
        r = rows[i][1] / rows[i - 1][1]
        print(f"  s={rows[i][0]:>4}  ratio={r:8.4f}  exponent={__import__('math').log2(r):.4f}")
