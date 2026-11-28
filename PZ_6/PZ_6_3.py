# Возвести в квадрат все локальные минимумы списка.
# Локальный минимум строго меньше обоих соседей.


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
print("Вводите целые числа по одному. Для завершения нажмите Enter на пустой строке")
while True:
    text = input(f"Введите целое число №{len(nums) + 1}: ").strip()
    if not text:
        if nums:
            break
        print("Ошибка: введите хотя бы одно число")
        continue

    try:
        num = int(text)
    except ValueError:
        print("Ошибка: введите целое число")
        continue
    nums.append(num)

print("Результат:", square_mins(nums))
