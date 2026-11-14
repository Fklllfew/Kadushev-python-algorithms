def sort_station(s):
    price = {'+': 1,
             '-': 1,
             '*': 2,
             '/': 2}

    out, stack = [], []
    inp = s.split()

    for i in inp:
        if i in price:
            if len(stack) == 0 or price[stack[-1]] <= price[i]:
                stack.append(i)

            else:
                for _ in range(len(stack)):
                    out.append(stack.pop(-1))
                stack.append(i)

        else:
            out.append(i)
        
    for _ in range(len(stack)):
        out.append(stack.pop(-1))
        
    res = ''
    for j in out:
        res += (j + ' ')

    return res[0: -1]

print(sort_station('a + b * c - d'))