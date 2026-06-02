def search_matrix(a, x):

    m = len(a)
    n = len(a[0])

    left = 0
    right = m * n - 1

    while left <= right:

        mid = (left + right) // 2

        value = a[mid // n][mid % n]

        if value == x:
            return True

        if value < x:
            left = mid + 1
        else:
            right = mid - 1

    return False


a = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]

print(search_matrix(a, 3))