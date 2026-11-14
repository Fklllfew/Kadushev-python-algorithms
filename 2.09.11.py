from math import gcd


def build(arr):
    length = len(arr)
    n = 1
    while n < length:
        n *= 2

    tree = [0] * (2 * n)
    tree[n:n + length] = arr
    for i in range(n - 1, 0, -1):
        tree[i] = gcd(tree[2 * i], tree[2 * i + 1])
    return tree, n


def answer_search(tree, n, l, r):
    left = l + n
    right = r + n
    res = 0

    while left < right:
        if left % 2 != 0:
            res = gcd(res, tree[left])
            left += 1

        if right % 2 != 0:
            right -= 1
            res = gcd(res, tree[right])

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