#Дан список размера N, все элементы которого, кроме одного, упорядочены по убыванию. Сделать список
# упорядоченным,
# переместив элемент,нарушающий упорядоченность,на новую позицию.
n = int(input("Введите количество элементов N: "))
a = []

for i in range(n):
    num = int(input("Введите элемент: "))
    a.append(num)


for i in range(len(a) - 1):
    if a[i] < a[i + 1]:
        temp = a[:i] + a[i + 1:]
        if temp == sorted(temp, reverse=True):
            bad = a.pop(i)
        else:
            bad = a.pop(i + 1)
        break


for i in range(len(a)):
    if bad >= a[i]:
        a.insert(i, bad)
        break
else:
    a.append(bad)

print("Упорядоченный список:", a)