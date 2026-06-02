def kth_smallest(a, k):

    b = []

    for row in a:
        b.extend(row)

    b.sort()

    return b[k - 1]


a = [
    [1, 5, 9],
    [10, 11, 13],
    [12, 13, 15]
]

k = 8

print(kth_smallest(a, k))