def build_tree(a):
    n = len(a)
    tree = {}
    for i in range(n):
        tree[n + i] = a[i]
    for i in range(n - 1, 0, -1):
        tree[i] = tree[2 * i] + tree[2 * i + 1]
    return tree


print(build_tree([1, 2, 3, 4, 5, 6]))