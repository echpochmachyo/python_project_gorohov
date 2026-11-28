# Вывести нечётные числа из списка из 10 целых чисел
# в порядке их индексов и посчитать их количество.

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
    try:
        num = int(input(f"Введите целое число №{len(nums) + 1}: "))
    except ValueError:
        print("Ошибка: введите целое число")
        continue
    nums.append(num)

odds = get_odds(nums)
print("Нечётные числа:", odds)
print("Количество нечётных чисел:", len(odds))
