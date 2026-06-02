def first_pos(a, x):

    left = 0
    right = len(a) - 1
    ans = -1

    while left <= right:

        mid = (left + right) // 2

        if a[mid] == x:
            ans = mid
            right = mid - 1

        elif x < a[mid]:
            right = mid - 1

        else:
            left = mid + 1

    return ans


a = [1, 2, 2, 2, 5]

print(first_pos(a, 2))