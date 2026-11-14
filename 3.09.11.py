def build(arr):
    length = len(arr)
    n = 1
    while n < length:
        n *= 2
    
    tree = [0] * (2 * n)
    for i in range(n, n + length):
        if arr[i - n] == 0:
            tree[i] = 1
    
    for i in range(2 * n - 1, 0, -1):
        tree[i // 2] += tree[i]

    return tree, n


def search(tree, n, k):
    i = 1

    while i < n:
        if tree[2 * i] >= k:
            i = 2 * i
        else:
            k -= tree[2 * i]
            i = 2 * i + 1
    return i - n


n = int(input())
m = list(map(int, input().split()))
k = int(input())
