nums = input("Введите числа через пробел: ") 
nums = list(map(int, nums.split())) 

new_list = []

for n in nums:
    if n not in new_list:
        new_list.append(n)

print("Без дубликатов:", new_list) 