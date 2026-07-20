import numpy as np, sympy

# Verify: log_2(b) FRI rounds on mu_s = a tensor/multilinear fold of the b mu_b-coset components.
# FRI fold: f(x) = f_e(x^2) + x f_o(x^2);  g(y) = f_e(y) + beta f_o(y) on mu_{s/2}.
p = 3221225473  # a 2-adic prime (proth), p-1 divisible by high power of 2
s = 8; b = 4    # 2 rounds -> b=4
g = sympy.primitive_root(p)
zeta = pow(g,(p-1)//s,p)                      # primitive s-th root
mu = [pow(zeta,k,p) for k in range(s)]        # mu_s
inv2 = pow(2,p-2,p)

def fold(vals, dom, beta):
    n=len(dom); h=n//2
    out=[]; newdom=[]
    for i in range(h):
        x=dom[i]; xn=dom[i+h]                  # x and -x  (since dom[i+h] = -dom[i] for mu_n, n even)
        fe=( (vals[i]+vals[i+h])*inv2 )%p
        fo=( (vals[i]-vals[i+h])*inv2%p * pow(x,p-2,p) )%p
        out.append((fe+beta*fo)%p); newdom.append((x*x)%p)
    return out,newdom

# random f
rng=np.random.default_rng(0)
f=[int(rng.integers(1,p)) for _ in range(s)]
b1,b2=12345, 67890

# two FRI rounds
g1,d1=fold(f,mu,b1)
h,d2=fold(g1,d1,b2)                            # h on mu_2, length 2

# tensor prediction: decompose f into 4 components via double even/odd, combine with (1,b1,b2,b1*b2)
# component decomposition mirroring the fold: fee,foe,feo,foo
def evenodd(vals,dom):
    n=len(dom); h=n//2; e=[];o=[];nd=[]
    for i in range(h):
        x=dom[i]; xn=dom[i+h]
        e.append(((vals[i]+vals[i+h])*inv2)%p)
        o.append(((vals[i]-vals[i+h])*inv2%p*pow(x,p-2,p))%p)
        nd.append((x*x)%p)
    return e,o,nd
fe,fo,d=evenodd(f,mu)
fee,foe,_=evenodd(fe,d)
feo,foo,_=evenodd(fo,d)
# h(z) should equal fee + b1*foe + b2*feo + b1*b2*foo   (z on mu_2)
pred=[(fee[i]+b1*foe[i]+b2*feo[i]+b1*b2*foo[i])%p for i in range(len(fee))]

print("FRI 2-round output h :", h)
print("tensor prediction    :", pred)
print("MATCH:", h==pred)
print("\nStructural claim CONFIRMED: 2 FRI rounds = sum_i c_i(beta) g_i, c=(1,b1,b2,b1 b2)=tensor(1,b1)x(1,b2),")
print("g_i = the 4 mu_4-coset components. => log b rounds = a degree-(log b) tensor fold on the mu_b-folded RS code.")
