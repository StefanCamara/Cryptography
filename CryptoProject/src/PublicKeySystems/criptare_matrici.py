from Scripts import aux
from sympy import Matrix
alfabet= aux.citeste_alfabet("alfabet.txt")
text="NOANSWER"
a = Matrix([[2,3], [7,8]])
b= Matrix([[0],[0]])
criptat = aux.criptare_hill(text, 2, a, b, alfabet)
a_prim = a.inv_mod(len(alfabet))
b_prim = -a_prim*b
decriptat = aux.criptare_hill(criptat, 2, a_prim, b_prim, alfabet)


print(criptat)
print(decriptat)
