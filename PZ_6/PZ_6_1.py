# Вывести нечётные числа из списка из 10 целых чисел
# в порядке их индексов и посчитать их количество.

from random import randint

def get_odds(nums):
    odds = []
    i = 0
    while i < len(nums):
        if nums[i] % 2 != 0:
            odds.append(nums[i])
        i += 1
    return odds

nums = []
while len(nums) < 10:
    num = randint(-20, 20)
    nums.append(num)

print("Исходный список:", nums)

odds = get_odds(nums)
print("Нечётные числа:", odds)
print("Количество нечётных чисел:", len(odds))
