def a_la_b_mod_c(a,b,c):
    a %= c
    p = 1
    while b:
        if b%2==1:
            p = (p*a)%c;
        a = (a*a)%c;
        b //= 2
    return p


def legendre(a, n):
    a = a % n
    if a == 0:
        return 0
    if a == 1:
        return 1
    if a == 2:
        return (-1) ** ((n * n - 1) // 8)
    if a % 2 == 0:
        return legendre(2, n) * legendre(a // 2, n)
    return (-1) ** (((a - 1) // 2) * ((n - 1) // 2)) * legendre(n, a)

def solovay_strassen(n):
    m=int(input("Dati numarul de martori:"))
    if m>n:
        m=int(input("Numarul de martori trebuie sa fie mai mic decat numarul testat"))
    i=2
    while i<=m:
        b=i
        if a_la_b_mod_c(b,(n-1)//2,n)!=legendre(b,n) % n :
            print("Numarul dat este compus")
            return 0
        else:
            i=i+1
    print("Numarul s-ar putea sa fie prim")
    return 0

solovay_strassen(7500)

