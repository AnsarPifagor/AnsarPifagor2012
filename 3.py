nums = input ("Введите числа через пробел: ") 
nus = list(map(int, nums.split())) 

even_list = []
odd_list = []

for n in nums:
    if n % 2 == 0:
        even_list.append(n)
    else:
        odd_list.append(n) 
print("ЧётнЫе: ")
print("Нечетные: ") 