"""Parametric reach of archimedean (heights) certificates for cube emptiness CE_d:
a nonzero ternary alpha in Z[zeta_d] lies in a degree-1 prime above p only if |N(alpha)| >= p.
Distribution of log2|N(alpha)| for random ternary alpha, d = 2^m."""
import numpy as np
rng=np.random.default_rng(0)
print(" d   AMGM max (d/4)log2(d/2)  mean log2|N|  1%-ile   frac(log2|N|<255)  frac(<b) for b=b_needed")
for m in range(5,11):
    d=2**m; n=d//2
    ks=np.arange(1,d,2); z=np.exp(1j*np.pi*ks/n)       # primitive d-th roots, all n embeddings
    V=z[:,None]**np.arange(n)[None,:]
    S=20000 if d<=256 else 4000
    A=rng.integers(-1,2,size=(S,n)).astype(float)
    vals=A@V.T
    with np.errstate(divide='ignore'):
        lg=np.sum(np.log2(np.abs(vals)),axis=1)
    lg=lg[np.isfinite(lg)]
    amgm=(d/4)*np.log2(d/2)
    print(f"{d:4d}  {amgm:8.1f}               {lg.mean():8.1f}     {np.percentile(lg,1):7.1f}   {np.mean(lg<255):.3g}")
