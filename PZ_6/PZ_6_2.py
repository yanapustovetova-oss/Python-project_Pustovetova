#Дан целочисленный список размера N и целые числа K и L (1<K<L<N). Найти сумму элементов списка с номерами от K до L
# включительно
import random
n = 0
list_a = []
max_count = 0
max_element = 0

try:
    n = int(input("Введите размер списка: "))
except ValueError:
    print("Вводите только числа.")


def main(n):
    global max_count, max_element
    for i in range(n):
        list_a.append(random.randint(-5, 5))

    for i in range(n):
        count = list_a.count(list_a[i])
        if count > max_count:
            max_count = count
            max_element = list_a[i]


main(n)

if not n:
    print()
else:
    print(f"Исходный список A: {list_a}")
    print(f"Максимальное количество одинаковых элементов: {max_count}")
    print(f"Значение этого элемента: {max_element}")