def a_la_b_mod_c(a,b,c):
    a=a%c  #daca a<c, a ramane nemiscat
    p=1 #rezultatul de la care pornim
    while b: #while b se refera la b diferit de zero
        if b%2==1: #daca b nu este par, atunci scot un a din putere
            p=(p*a)%c #dupa ce am scos a, inmultesc cu ce am avut pana acum si fac mod
        a= (a*a)%c
        b//=2
    return p

