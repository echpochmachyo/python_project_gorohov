# Возвести в квадрат все локальные минимумы списка.
# Локальный минимум строго меньше обоих соседей.


def square_local_minimums(numbers):
    result = numbers.copy()
    index = 1
    while index < len(numbers) - 1:
        number = numbers[index]
        if number < numbers[index - 1] and number < numbers[index + 1]:
            result[index] = number ** 2
        index += 1
    return result


while True:
    try:
        numbers = list(map(int, input("Введите целые числа через пробел: ").split()))
    except ValueError:
        print("Ошибка: введите целые числа.")
        continue

    if numbers:
        break
    print("Ошибка: введите хотя бы одно число.")

print("Результат:", square_local_minimums(numbers))
