def baza10_in_baza2(s):
    p = 1
    x = 0
    while s > 0: #cand ajung la catul fiind 0, ma opresc
        x = x+ (s % 2) * p #initial, restul la impartire il pun in numar la unitati
        p = p * 10 #la fiecare pas, mai inmultesc p cu 10 pentru a aduce restul in pozitia care trebuie
        s = s// 2
    return x

