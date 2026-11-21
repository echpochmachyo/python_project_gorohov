# Найти наименьший из локальных максимумов списка.
# Локальный максимум строго больше обоих соседей.

def find_smallest_local_maximum(numbers):
    smallest_maximum = None
    index = 1
    while index < len(numbers) - 1:
        number = numbers[index]
        if number > numbers[index - 1] and number > numbers[index + 1]:
            if smallest_maximum is None or number < smallest_maximum:
                smallest_maximum = number
        index += 1
    return smallest_maximum

while True:
    try:
        numbers = list(map(int, input("Введите целые числа через пробел: ").split()))
    except ValueError:
        print("Ошибка: введите целые числа.")
        continue
    if numbers:
        break
    print("Ошибка: введите хотя бы одно число.")

result = find_smallest_local_maximum(numbers)
if result is None:
    print("В списке нет локальных максимумов.")
else:
    print("Наименьший локальный максимум:", result)
