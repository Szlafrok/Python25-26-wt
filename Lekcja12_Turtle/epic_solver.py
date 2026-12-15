def gcd(a, b): # NWD
    while b > 0:
        a, b = b, a%b
    return a

def reductable(x, y): # True jeśli skracalny; sprawda NWD na krzyż czy jest > 1
    return gcd(x[0], y[1]) > 1 or gcd(x[1], y[0]) > 1 

def fraction(T):
    n = len(T)
    pairs = [0] * n
    for i in range(n):
        for j in range(i+1, n):
            if reductable(T[i], T[j]):
                pairs[i] += 1 # szukam początku; liczę co ma tylko 1 sąsiada 
                pairs[j] += 1

    order = [None] * n
    for i in range(n): # ustawiam początek 
        if pairs[i] == 1:
            order[i] = 0
            last = T[i]
            break

    for num in range(1, n): # ustawiam kolejne ułamki
        for i in range(n):
            if order[i] is None and reductable(last, T[i]):
                order[i] = num
                last = T[i]
                break

    final = [None] * n
    for i in range(n): # szereguję finalną tablicę i zwracam rezultat
        final[order[i]] = T[i]
    return final

T = [(3, 5), (7, 11), (1, 2), (5, 7), (2, 3)]
print(fraction(T))