def invers(a,n):
    xa = 1; xn=0
    copy = n
    while n:
        r=a%n
        xr=xa-(a//n)*xn
        a=n
        n=r
        xa=xn
        xn=xr
    if a==1:
        return xa%copy
    else:
        return None

def euler_phi(n):
    phi = n
    p = 2
    while p * p <= n: #verificam doar numerele p care sunt mai mici sau egale cu radical din n
        if n % p == 0: #daca un astfel de numar divide n, atunci o sa impartim n la el pana cand oricare
            while n % p == 0: #alt multiplu de acel p nu mai are cum sa il divida
                n //= p
            phi -= phi // p
        p += 1
    if n > 1:
        phi -= phi // n
    print("Indicatorul lui Euler pentru n este:")
    return phi

print(euler_phi(13))


