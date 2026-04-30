list_1 = (1, 2, 3, 4, 5)
list_2 = (3, 2, 5, 4, 7)
list_3 = (9, 2, 5, 8, 5)

resultat = [
    a
    for a, b, c in zip(list_1, list_2, list_3)
    if a == b == c
]

print(resultat)