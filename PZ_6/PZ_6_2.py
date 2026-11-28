# Найти наименьший из локальных максимумов списка.
# Локальный максимум строго больше обоих соседей.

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
print("Вводите целые числа по одному. Для завершения нажмите Enter на пустой строке")
while True:
    text = input(f"Введите целое число №{len(nums) + 1}: ")
    if not text or text.isspace():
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

res = min_peak(nums)
if res is None:
    print("В списке нет локальных максимумов")
else:
    print("Наименьший локальный максимум:", res)
