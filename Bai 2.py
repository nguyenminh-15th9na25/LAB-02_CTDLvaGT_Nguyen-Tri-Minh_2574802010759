def exist(a, x):

    left = 0
    right = len(a) - 1

    while left <= right:

        mid = (left + right) // 2

        if a[mid] == x:
            return True

        if x < a[mid]:
            right = mid - 1
        else:
            left = mid + 1

    return False


a = [1, 3, 5, 7, 9]

print(exist(a, 5))