list_1 = (1, 2, 3, 4, 5)
list_2 = (2, 3, 4, 5, 6)
list_3 = (1, 2, 3, 4, 5)

resultat = set(list_1) & set(list_2) & set(list_3)

print(resultat)