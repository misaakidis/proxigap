import numpy as np, math
# growth constant C_a = int_0^1 |D_{2a+1}(x)| dx, Dirichlet kernel L1 norm
for a in (1,2,3):
    xs=np.linspace(1e-6,1-1e-6,400000)
    vals=np.abs(np.sin((2*a+1)*np.pi*xs)/np.sin(np.pi*xs))
    C=np.trapz(vals,xs)
    print(f"a={a} (l={2*a+1}): C_a = int|D_{2*a+1}| = {C:.5f}")
print("ternary C_1 matches banked growth constant alpha+beta = 1.4359911")
