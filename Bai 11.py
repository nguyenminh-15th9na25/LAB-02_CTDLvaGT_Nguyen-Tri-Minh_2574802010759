def find_min(a):

    left = 0
    right = len(a) - 1

    while left < right:

        mid = (left + right) // 2

        if a[mid] > a[right]:
            left = mid + 1
        else:
            right = mid

    return a[left]


a = [4, 5, 6, 7, 0, 1, 2]

print(find_min(a))