def median(a, b):

    c = sorted(a + b)

    n = len(c)

    if n % 2 == 1:
        return c[n // 2]

    return (c[n // 2 - 1] + c[n // 2]) / 2


a = [1, 3]
b = [2]

print(median(a, b))