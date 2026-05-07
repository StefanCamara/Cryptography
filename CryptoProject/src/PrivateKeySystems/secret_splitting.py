import random, math

def generate_secret(secret, n):
    shadows=[]
    limit = int(math.log2(n)+1)
    r1 = random.randint(1,2**limit)
    shadows.append(secret^r1)
    for _ in range (2,n-1):
        r2 = random.randint(1,2**limit)
        shadows.append(r1^r2)
        r1=r2
    shadows.append(r2)
    return shadows

def recover_secret(shadows):
    secret=0
    for shadow in shadows: secret^=shadow
    return secret

rezultat=generate_secret(552026,8)
for shadow in rezultat:
    print(f"{shadow:020b}, {shadow}")
print(recover_secret(rezultat))