nums = input("Введите 10 чисел через пробел: ") 
nums = nums.splita()
nums = list(map(int, nums)) 

print("Чётные числа:")
for n in nums:
    if n % 2 == 0:
        print(n) 