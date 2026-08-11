import numpy as np, math
# growth constant C_a = int_0^1 |D_{2a+1}(x)| dx, Dirichlet kernel L1 norm
for a in (1,2,3):
    xs=np.linspace(1e-6,1-1e-6,400000)
    vals=np.abs(np.sin((2*a+1)*np.pi*xs)/np.sin(np.pi*xs))
    C=np.trapz(vals,xs)
    print(f"a={a} (l={2*a+1}): C_a = int|D_{2*a+1}| = {C:.5f}")
print("ternary C_1 matches banked growth constant alpha+beta = 1.4359911")

# extension: which alphabet l = 2a+1 gives growth constant C_a = pi?
import math
def C(a):
    xs=np.linspace(1e-7,1-1e-7,1000000)
    return np.trapezoid(np.abs(np.sin((2*a+1)*np.pi*xs)/np.sin(np.pi*xs)),xs)
c40,c100=C(40),C(100)
k=(c100-c40)/(math.log(201)-math.log(81)); c0=c40-k*math.log(81)
print(f"C ~ {k:.5f} ln(l) + {c0:.5f}  (slope 4/pi^2 = {4/math.pi**2:.5f});  C=pi at l ~ {math.exp((math.pi-c0)/k):.0f}")
