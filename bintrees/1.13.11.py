# class Node():
#     def __init__(self, value):
#         self.value = value
#         self.right = None
#         self.left = None


def pieces(s):
    s += ')'
    m = ['*', '/', '+', '-', '(', ')']
    i = 0
    res = []
    current = ''

    while i <= len(s) - 1:
        print(s[i])
        if s[i] not in m:
            current += s[i]
        elif s[i] in m:
            res.append(current)
            current = ''
            res.append(s[i])
        i += 1
    return res[0:-1]


def build(arr):
    
    price = {'+': 1,
             '-': 1,
             '*': 2,
             '/': 2}

    


