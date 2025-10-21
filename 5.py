a = input("Введите числа первого списка: ") 
b = input("Введите числа второго списка: ")

a = list(zmap(int, a.split()))
b = list(map(int, b.split()))

common = []

for x in a:
    if x in b and x not in common:
        common.append(x) 
    
print("Общие элементы:", common)