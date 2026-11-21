# Вывести нечётные числа из списка из 10 целых чисел
# в порядке их индексов и посчитать их количество.

def find_odd_numbers(numbers):
    odd_numbers = []
    index = 0
    while index < len(numbers):
        if numbers[index] % 2 != 0:
            odd_numbers.append(numbers[index])
        index += 1
    return odd_numbers

while True:
    try:
        numbers = list(map(int, input("Введите 10 целых чисел через пробел: ").split()))
    except ValueError:
        print("Ошибка: введите целые числа.")
        continue

    if len(numbers) == 10:
        break
    print("Ошибка: нужно ввести ровно 10 чисел.")

odd_numbers = find_odd_numbers(numbers)
print("Нечётные числа:", odd_numbers)
print("Количество нечётных чисел:", len(odd_numbers))
