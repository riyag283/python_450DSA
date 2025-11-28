def compare(x, y):
    if x < y: return (x, y)
    return y, x

def sum_of_min_max(arr):
    n = len(arr)
    if n % 2 == 0:
        min_x, max_x = compare(arr[0], arr[1])
        i = 2
    else:
        min_x, max_x = arr[0], arr[0]
        i = 1

    while i < n - 1:
        lmin, lmax = compare(arr[i], arr[i+1])
        min_x = min(min_x, lmin)
        max_x = max(max_x, lmax)
        i += 1

    return min_x + max_x

nums = [1, 2, 4, 5, 6, 6, 6]
nums2 = [-1, -4, 5, 8, 9, 3]
print(sum_of_min_max(nums2))