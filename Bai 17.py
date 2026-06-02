def ship(weights, d):

    left = max(weights)
    right = sum(weights)

    while left < right:

        mid = (left + right) // 2

        days = 1
        total = 0

        for w in weights:

            if total + w > mid:
                days += 1
                total = 0

            total += w

        if days <= d:
            right = mid
        else:
            left = mid + 1

    return left


weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
d = 5

print(ship(weights, d))