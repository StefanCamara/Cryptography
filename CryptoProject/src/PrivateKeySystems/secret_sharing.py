import helper, random

def shamir_share(n,m,secret):
    p = helper.give_prime(secret + 1, 2 * secret, secret)
    coef = [secret] + [random.randint(0, p - 1) for _ in range(m - 1)]
    shadows = []
    for i in range(1,n + 1):
        y = helper.val_pol(coef, i, p)
        shadows.append((i, y))
    return shadows, p

def shamir_recover(shares, p):
    secret = 0
    for i in range(len(shares)):
        xi, yi = shares[i]
        li = 1
        for j in range(len(shares)):
            if i == j: continue
            xj, yj = shares[j]

            num = -xj
            den = xi - xj
            li = (li * num * helper.invers(den, p)) % p

        secret = (secret + yi * li) % p
    return secret

fragmente, p=shamir_share(8,7,552026)
print(fragmente)
print(shamir_recover(fragmente[:7], p))



