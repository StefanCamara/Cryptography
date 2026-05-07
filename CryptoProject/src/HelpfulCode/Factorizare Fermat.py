import math
def fact_fermat(n):
    radn = math.isqrt(n) #partea intreaga a radical din n
    i = radn + 1 #o sa cautam t incepand de la radn +1
    while i < n:
        t = i
        ss = t**2 - n
        s = math.isqrt(ss)
        if s*s == ss:
            print("Factorizarea este " + str(t-s) + " * " + str(t+s))
            return 0
        else:
            i = i + 1
    return 0
fact_fermat(92812412)