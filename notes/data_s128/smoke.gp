
default(parisize, "256M");
N = 2^127-1; /* Mersenne, easy factors */
alarm(5);
F = iferr(factor(N), E, Mat([0,0]));
print(F);
print("alarm_flag=", alarm());
/* hard-ish: product of two primes near 2^63 */
P1 = nextprime(2^62);
P2 = nextprime(2^63);
N2 = P1*P2;
print("bits=", #binary(N2));
t = gettime();
F2 = factor(N2);
print("factored in ", gettime()-t, "ms: ", F2);
quit;
