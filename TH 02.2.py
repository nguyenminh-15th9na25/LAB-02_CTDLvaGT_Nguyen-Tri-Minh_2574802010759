#Nhận xét
#Input:
# * arr = [0, 4, 5, 9, 13, 15, 18, 24, 28, 29, 35]
# * key = 40

#Output:
# * -1
#Vì 40 không tồn tại trong mảng.  

import math

def binary_search(arr, key):

    mid = 0          # vị trí giữa
    left = 0         # đầu mảng
    right = len(arr) - 1   # cuối mảng (n-1)

    step = 0

    while left <= right:   # còn phần tử cần xét

        step += 1

        mid = (left + right) // 2

        if key == arr[mid]:    # tìm thấy
            print("So buoc lap:", step)
            return mid

        if key < arr[mid]:     # tìm bên trái
            right = mid - 1

        else:                  # tìm bên phải
            left = mid + 1

    return -1


arr = [0, 4, 5, 9, 13, 15, 18, 24, 28, 29, 35]
key = 40

result = binary_search(arr, key)

print("Vi tri tim kiem thu i la:", result)