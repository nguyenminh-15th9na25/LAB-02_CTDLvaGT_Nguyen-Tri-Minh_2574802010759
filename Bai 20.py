def allocate(a, m):

    left = max(a)
    right = sum(a)

    while left < right:

        mid = (left + right) // 2

        student = 1
        pages = 0

        for x in a:

            if pages + x > mid:
                student += 1
                pages = 0

            pages += x

        if student <= m:
            right = mid
        else:
            left = mid + 1

    return left


a = [12, 34, 67, 90]
m = 2

print(allocate(a, m))