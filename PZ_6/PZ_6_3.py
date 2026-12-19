# Возвести в квадрат все локальные минимумы списка.
# Локальный минимум строго меньше обоих соседей.

from random import randint


def square_mins(nums):
    res = nums.copy()
    i = 1
    while i < len(nums) - 1:
        num = nums[i]
        if num < nums[i - 1] and num < nums[i + 1]:
            res[i] = num ** 2
        i += 1
    return res


nums = []
while len(nums) < 10:
    num = randint(-20, 20)
    nums.append(num)

print("Исходный список:", nums)

print("Результат:", square_mins(nums))
