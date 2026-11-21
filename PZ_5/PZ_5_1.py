# Найти сумму чисел ряда 1, 2, 3, 4, ... от числа n до числа m.
# Суммирование оформить функцией с параметрами. Значения n и m
# программа должна запрашивать.

def sum_range(n, m):
    total = 0
    number = n
    while number <= m:
        total += number
        number += 1
    return total


while True:
    n = input("Введите N: ")
    try:
        int(n)
        break
    except ValueError:
        print("Ошибка: введите целое число.")
while True:
    m = input("Введите m (m >= n): ")
    try:
        int(m)
        if m >= n:
            break
        print("Ошибка: m должно быть не меньше n.")
    except ValueError:
        print("Ошибка: введите целое число.")

print("Сумма чисел от n до m:", sum_range(int(n), int(m)))
