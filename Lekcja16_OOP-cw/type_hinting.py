def sumuj(lista: list, mnoznik: int) -> int:

    suma = 0
    for element in lista:
        suma += element
    return suma * mnoznik

print(sumuj([1, 2, 3, 5], 2))