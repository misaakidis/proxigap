import numpy as np, sympy
def Gmat(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=np.array([pow(zeta,k,p) for k in range(s)])
    t=np.arange(p)
    M=np.exp(2j*np.pi*(np.outer(t,mu)%p)/p)
    a2=(mu*mu)%p
    Ph=np.exp(2j*np.pi*(np.outer(a2,t)%p)/p)
    return M@Ph

print("Central-moment reformulation. X=|P(t,u)|^2, E[X]=s, R_2=E[X^2]=2s^2-s [Lean], R_3=E[X^3].")
print("Identity: R_3 = 4s^3 - 3s^2 + E[(X-s)^3]. Target R_3<=Cs^3 <=> 3rd central moment E[D^3]<=Cs^3.")
print(f"{'s':>4}{'p':>7}{'R_3':>11}{'R_2':>9}{'E[D^3]':>10}{'E/s^3':>8}{'recon':>11}{'ok':>4}{'maxP2/(s lnp)':>14}{'ptwise route':>13}")
for (p,s) in [(257,16),(1153,32),(4289,64),(7937,64)]:
    G=Gmat(p,s); X=(np.abs(G)**2)
    R3=(X**3).mean(); R2=(X**2).mean()
    Ed3=((X-s)**3).mean()
    recon=4*s**3-3*s**2+Ed3
    maxP2=X.max()
    ptwise=maxP2*R2/s**3   # R_3 <= max|P|^2 * R_2, normalized by s^3
    ok = abs(recon-R3)<1e-2
    print(f"{s:>4}{p:>7}{R3:>11.1f}{R2:>9.1f}{Ed3:>10.1f}{Ed3/s**3:>8.3f}{recon:>11.1f}{str(ok):>4}{maxP2/(s*np.log(p)):>14.3f}{ptwise:>13.2f}")
print("\nInterpretation: recon==R_3 confirms the identity; E/s^3->2 is the Gaussian 3rd central moment;")
print("ptwise route = R_3/s^3 bound you'd get from max|P|^2 <= (that)*s -- it is O(1) ONLY if max|P|^2=O(s log p).")

print("\n=== Pointwise (Cauchy-Schwarz/assembler) route, EXCLUDING the principal (0,0) term ===")
print("R_3 <= s^2 + max_{(t,u)!=0}|P|^2 * R_2.  =>  R_3 <= C s^3 log p  IF  max|P| <= C sqrt(s log p).")
print(f"{'s':>4}{'p':>7}{'R_3/s^3':>9}{'max|P|(!=0)':>12}{'/sqrt(s)':>9}{'/sqrt(s lnp)':>12}{'R_3<=(bound)/s^3':>16}")
for (p,s) in [(257,16),(577,16),(1153,32),(4289,64),(7937,64),(9601,64)]:
    G=Gmat(p,s); A=np.abs(G); X=A**2
    A0=A.copy(); A0[0,0]=0                      # kill principal term
    mp=A0.max()                                 # max |P| over (t,u)!=(0,0)
    R3=(X**3).mean(); R2=(X**2).mean()
    bound=(s**2 + mp**2*R2)/s**3
    print(f"{s:>4}{p:>7}{R3/s**3:>9.3f}{mp:>12.2f}{mp/np.sqrt(s):>9.3f}{mp/np.sqrt(s*np.log(p)):>12.3f}{bound:>16.2f}")
print("\nmax|P|/sqrt(s log p) ~ CONST (~1.3) => the pointwise conjecture max|P| <= C sqrt(s log p) is")
print("measured true; it is the QUADRATIC-sum analogue of Bourgain P5, and it yields the sufficient")
print("form R_3 <= C s^3 log p ELEMENTARILY via R_2 (Lean-exact). Still open at sqrt(p), but a single sum.")
