from Transf_baza_2 import baza2_in_baza10
from baza10_in_baza2 import baza10_in_baza2

def calcule_baza_2():
    a = input("Dati un numar in baza 2: ")
    b = input("Dati al doilea numar in baza 2: ")
    o = int(input(
        "Operatie: 0-adunare, 1-inmultire, 2-scadere, 3-impartire: "
    ))

    x = baza2_in_baza10(a)
    y = baza2_in_baza10(b)

    if o == 0:
        s = x + y
    elif o == 1:
        s = x * y
    elif o == 2:
        if x < y:
            print("Rezultat negativ")
            return
        s = x - y
    elif o == 3:
        if y == 0:
            print("Impartire la zero")
            return
        s = x // y
    else:
        print("Operatie invalida")
        return

    print("Rezultatul in baza 2:", baza10_in_baza2(s))

calcule_baza_2()



