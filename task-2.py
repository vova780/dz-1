list_1 = (1, 2, 5, 5, 5)
list_2 = (5, 5, 5, 7, 0)
list_3 = (9, 9, 9, 9, 13)

l1, l2, l3 = set(list_1), set(list_2), set(list_3)

unikal_1 = l1 - l2 - l3
unikal_2 = l2 - l1 - l3
unikal_3 = l3 - l1 - l2

print(unikal_1, unikal_2, unikal_3)