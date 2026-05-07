from Exponentiere import a_la_b_mod_c
import random
from Euclid_extins import cmmdc
import math
def prim(n):
    if n in [0,1]: return False
    if n == 2: return True
    if n % 2 == 0: return False
    for i in range(3,math.floor(n**0.5),2):
        if n % i == 0: return False
    return True

def test_Fermat(n, nr_incercari):
    if (n == 2): return True
    if (n % 2 == 0): return False
    for i in range(nr_incercari):
        b = random.randint(2,n-2)
        if (cmmdc(b, n) != 1): return False
        if (a_la_b_mod_c(b, n - 1, n) != 1): return False
        return 1
#n = int(input("Dati numarul n:"))
#nr_incercari = int(input("Dati numarul de incercari:"))
#if (test_Fermat(n, nr_incercari)):
#    print(f"\nNumarul {n} poate fi prim")
#else:
#    print(f"\nNumarul {n} nu este prim")

def miller_rabin(n, nr_incercari):
    if n == 2:
        return True
    if n < 2 or n % 2 == 0:
        return False
    t=n-1; s = 0;
    while t%2==0:
        t//=2
        s+=1
    for _ in range(nr_incercari):
        b=random.randint(2,n-2)
        if cmmdc(n,b)!=1: return False
        p= a_la_b_mod_c(b,t,n)
        if p==1: continue
        x=t
        while p!=n-1 and x>0:
            p=(p*p)%n
            x-=1
            if p==1: return False
        return True

print(miller_rabin(561,1))
