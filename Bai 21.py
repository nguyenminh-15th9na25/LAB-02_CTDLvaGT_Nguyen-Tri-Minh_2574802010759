def split_array(a, k):

    left = max(a)
    right = sum(a)

    while left < right:

        mid = (left + right) // 2

        count = 1
        total = 0

        for x in a:

            if total + x > mid:
                count += 1
                total = 0

            total += x

        if count <= k:
            right = mid
        else:
            left = mid + 1

    return left


a = [7, 2, 5, 10, 8]
k = 2

print(split_array(a, k))