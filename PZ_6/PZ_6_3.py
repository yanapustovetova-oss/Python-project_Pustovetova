#Дан список размера N, все элементы которого, кроме одного, упорядочены по убыванию. Сделать список упорядоченным,
# переместив элемент,нарушающий упорядоченность,на новую позицию.
mylist = []

def fix_order(n):
    print(f"Введите {n} целых чисел (каждое с новой строки):")
    for i in range(n):
        number = int(input())
        mylist.append(number)

    print(f"Исходный список: {mylist}")

    bad_index = -1
    for i in range(1, n):
        if mylist[i] > mylist[i - 1]:
            bad_index = i
            break

    if bad_index != -1:
        bad_element = mylist.pop(bad_index)

        insert_pos = 0
        while insert_pos < len(mylist) and mylist[insert_pos] > bad_element:
            insert_pos += 1

        mylist.insert(insert_pos, bad_element)

    print(f"Результат: {mylist}")


try:
    n = int(input("Введите размер списка N: "))
    if n < 3:
        print("Ошибка: N должно быть не меньше 3.")
    else:
        fix_order(n)
except ValueError:
    print("Ошибка: вводите только целые числа.")