# К положительному целому числу K последовательно приписать справа
# цифры D1 и D2 с помощью функции AddRightDigit(D, K).
# Вывести результат каждого добавления.

def AddRightDigit(D, K):
    return K * 10 + D

while True:
    try:
        K = int(input("Введите положительное целое число K: "))
        D1 = int(input("Введите цифру D1 (0–9): "))
        D2 = int(input("Введите цифру D2 (0–9): "))
    except ValueError:
        print("Ошибка: введите целые числа.")
        continue

    if K > 0 and 0 <= D1 <= 9 and 0 <= D2 <= 9:
        break
    print("Ошибка: K должно быть положительным, а D1 и D2 — цифрами от 0 до 9.")

K = AddRightDigit(D1, K)
print("После добавления D1:", K)
K = AddRightDigit(D2, K)
print("После добавления D2:", K)
