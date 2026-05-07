def euclid_extins(a, b):
    xa, ya = 1, 0
    xb, yb = 0, 1
    while b:
        q = a // b
        r = a % b
        a = b
        b = r
        xa, xb = xb, xa - q * xb
        ya, yb = yb, ya - q * yb
    v = [xa, ya]
    print("Cmmdc-ul este " + str(a) + " iar combinatia liniara de a si b este:" +str(v))

def cmmdc(a, b):
    xa, ya = 1, 0
    xb, yb = 0, 1
    while b:
        q = a // b
        r = a % b
        a = b
        b = r
    return a

