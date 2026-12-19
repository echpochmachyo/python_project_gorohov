# Найти наименьший из локальных максимумов списка.
# Локальный максимум строго больше обоих соседей.

from random import randint

def min_peak(nums):
    best = None
    i = 1
    while i < len(nums) - 1:
        num = nums[i]
        if num > nums[i - 1] and num > nums[i + 1]:
            if best is None or num < best:
                best = num
        i += 1
    return best

nums = []
while len(nums) < 10:
    num = randint(-20, 20)
    nums.append(num)

print("Исходный список:", nums)

res = min_peak(nums)
if res is None:
    print("В списке нет локальных максимумов")
else:
    print("Наименьший локальный максимум:", res)
