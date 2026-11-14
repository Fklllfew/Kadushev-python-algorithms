# 1. Реализуйте структуру данных для эффективного вычисления максимумов подряд идущих элементов массива.

#     Входные данные:
    
#     В первой строке вводится одно натуральное число N (1 ≤ N ≤ 100000) — количество чисел в массиве.
#     Во второй строке вводятся N чисел от 1 до 100000 — элементы массива.
#     В третьей строке вводится одно натуральное число K (1 ≤ K ≤ 30000) — количество запросов на вычисление максимума.

#     В следующих K строках вводится по два числа — номера левого и правого элементов отрезка массива (считается, что элементы массива нумеруются с единицы).

#     Выходные данные:
    
#     Для каждого запроса выведите значение максимального элемента на указанном отрезке массива. Числа выводите в одну строку через пробел.


def build(arr):
    length = len(arr)
    n = 1
    while n < length:
        n *= 2

    tree = [0] * (2 * n)
    tree[n:n + length] = arr
    for i in range(n - 1, 0, -1):
        tree[i] = max(tree[2 * i], tree[2 * i + 1])
    return tree, n


def answer_search(tree, n, l, r):
    left = l + n
    right = r + n
    res = 0

    while left < right:
        if left % 2 != 0:
            res = max(res, tree[left])
            left += 1

        if right % 2 != 0:
            right -= 1
            res = max(res, tree[right])

        left //= 2
        right //= 2

    return res


n = int(input())
m = list(map(int, input().split()))
k = int(input())

tree, size = build(m)
answers = []
for i in range(k):
    a = list(map(int, input().split()))
    left, right = a[0], a[1]
    ans = answer_search(tree, size, left - 1, right)
    answers.append(str(ans))

print(*answers)
               
    

