#Дан целочисленный список размера N и целые числа K и L (1<K<L<N). Найти сумму элементов списка с
# номерами от K до L
# включительно

n = int(input("Введите размер списка N: "))


numbers = []
for i in range(n):
    num = int(input("Введите число: "))
    numbers.append(num)


max_count = 0
for x in numbers:
    if numbers.count(x) > max_count:
        max_count = numbers.count(x)

print("Максимальное количество одинаковых элементов:", max_count)