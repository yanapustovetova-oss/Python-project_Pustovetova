#Дан список размера N и целые числа K и L (1 < K < L < N). Найти среднее арифметическое элементов списка с номерами от K
# до L включительно.
import random

mylist = []

def sum_list(n, k, l):
    print(f"Введите {n} целых чисел (каждое с новой строки):")
    for i in range(n):
        number = int(input())
        mylist.append(number)

    print(f"Исходный список: {mylist}")


    result = sum(mylist[k - 1:l])

    print(f"Результат (сумма с {k}-го по {l}-й): {result}")


try:
    n = int(input("Введите размер списка N: "))
    if n <= 2:
        print("Ошибка: Размер списка должен быть больше 2.")
    else:
        k = int(input("Введите число K: "))
        l = int(input("Введите число L: "))
        if k <= 1 or l >= n or k >= l:
            print("Ошибка: Должно выполняться условие 1 < K < L < N.")
        else:
            sum_list(n, k, l)
except ValueError:
    print("Ошибка: Пожалуйста, вводите только целые числа.")