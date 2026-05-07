def baza2_in_baza10(s):
    n = len(s) #lungimea numarului in baza 2, care se da ca un string
    p = 1
    x = 0 #initialisam nr in baza 10 cu 0
    for i in range(n - 1, -1, -1): #incepem de la prima
        x = x+ int(s[i]) * p
        p = p* 2
    return x
