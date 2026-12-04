#Дан целочисленный список размера N и целые числа K и L (1<K<L<N). Найти сумму элементов списка с
# номерами от K до L
# включительно

n = int(input("Введите размер списка N: "))

numbers = []
for i in range(n):
    num = int(input("Введите число: "))
    numbers.append(num)

k = int(input("Введите K: "))
l = int(input("Введите L: "))

result_sum = sum(numbers[k - 1 : l])

print("Сумма элементов:", result_sum)