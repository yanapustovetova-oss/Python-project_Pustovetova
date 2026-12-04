#Дан список размера N и целые числа K и L (1 < K < L < N). Найти среднее арифметическое элементов
# списка с номерами от K
# до L включительно.


import random


def find_average(arr, k, l):
    total_sum = 0
    count = 0


    for i in range(k - 1, l):
        total_sum += arr[i]
        count += 1

    return total_sum / count



N = int(input("Введите размер списка N (N > 3): "))
K = int(input("Введите начальный номер K: "))
L = int(input("Введите конечный номер L: "))


if 1 < K < L < N:

    numbers = [random.randint(1, 50) for _ in range(N)]

    result = find_average(numbers, K, L)

    print("\nСгенерированный список:", numbers)
    print(f"Среднее арифметическое элементов с {K}-го по {L}-й: {result:.2f}")
else:
    print("Ошибка: числа должны строго соответствовать условию 1 < K < L < N.")