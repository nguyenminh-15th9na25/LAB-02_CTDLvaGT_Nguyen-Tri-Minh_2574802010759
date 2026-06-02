def gas_station(x, k):

    left = 0
    right = x[-1] - x[0]

    for _ in range(60):

        mid = (left + right) / 2

        need = 0

        for i in range(1, len(x)):
            need += int((x[i] - x[i - 1]) / mid)

        if need > k:
            left = mid
        else:
            right = mid

    return round(right, 6)


x = [1, 2, 3, 4, 5]
k = 4

print(gas_station(x, k))