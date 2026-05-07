from collections import Counter
def citeste_alfabet(fisier_alfabet):
    with open(fisier_alfabet, "r", encoding="utf-8 ") as f:
        alfabet = f.read().strip()
    alfabet = tuple(alfabet)
    return alfabet


def get_text(fisier_sursa):
    with open(fisier_sursa, "r", encoding="utf-8") as f:
        text = f.read()
    return text


def write_text(fisier_destinatie, text):
    with open(fisier_destinatie, "w", encoding="utf-8") as f:
        f.write(text)


def invers(a,n):
    xa = 1
    xn = 0
    copy = n
    while n:
        r = a%n
        xr = xa - (a//n)*xn
        a = n
        n = r
        xa = xn
        xn = xr
    if a ==1:
        return xa%copy
    else:
        return None

def get_frequencies(text):
    result = Counter()
    for ch in text:
        result[ch]+=1
    return result.most_common()

def cript_afin(text, a, b, alfabet):
    res = ""
    N = len(alfabet)
    for ch in text:
        res += alfabet[(alfabet.index(ch)*a + b) % N]
    return res


alfabet = citeste_alfabet("alfabet.txt")
text = get_text("sursa.txt")
frecvent1 = get_frequencies(text)[0][0]
frecvent2 = get_frequencies(text)[1][0]
initial1 = "_"
initial2 = "a"
cod_frecvent1 = alfabet.index(frecvent1)
cod_frecvent2 = alfabet.index(frecvent2)
cod_initial1= alfabet.index(initial1)
cod_initial2 = alfabet.index(initial2)
N=len(alfabet)
a= (cod_initial1 - cod_initial2) * invers(cod_frecvent1 - cod_frecvent2,N)
b=cod_initial1 - a* cod_frecvent1
criptare =cript_afin(text, a, b, alfabet)
write_text("destinatie.txt", criptare)