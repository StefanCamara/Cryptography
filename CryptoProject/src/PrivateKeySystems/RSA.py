import random

import helper
from collections import namedtuple

RSAkey= namedtuple("RSAKey", ["n","e","d", "j", "l", "alfabet"])
def generate_RSA_key(j=0, l=0, alfabet=None):
    p = helper.give_prime(3,10000,2)
    q = helper.give_prime(3,10000,p)
    n = p*q; phi=(p-1)*(q-1)
    e = random.randint(3,phi)
    while helper.cmmdc(e,phi)!=1:
        e=random.randint(3,phi-1)
    d= helper.invers(e,phi)
    if alfabet is not None and j==0 and l==0:
        N = len(alfabet)
        j = int(math.log(n, N))
        l = j+1
    return RSAkey(n,e,d,j,l,alfabet)
def RSA(text,key):
    rezultat = " "; N=len(key.alfabet)
    if len(text)%key.j!=0:
        text+=key.alfabet[0]*(key.j-len(text)%key.j)
    for k in range(0,len(text),key.j):
        bloc = text[k:k+key.j]
        m = helper.transforma_in_baza_10(bloc, key.alfabet)
        m = helper.a_la_b_mod_c(m, key.e, key.n)
        m = helper.transforma_din_baza_10(m,key.alfabet)
        if len(m)!=key.l:
            m = (key.l-len(m)%key.l)*key.alfabet[0] + m
        rezultat+=m
    return rezultat
n = 5893
e = 3827
d = 3
j = 2
l = 3
alfabet= helper.citeste_alfabet("alfabet.txt")
text = "TEST"
key = RSAkey(n, e, d, j, l, alfabet)
criptat = RSA(text,key)
keyd = RSAkey(n,d,e,l,j,alfabet)
print(RSA(criptat, keyd))

