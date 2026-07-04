def quick(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = []
    right = []
    for x in arr[1:]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)
    return quick(left) + [pivot] + quick(right)
arr = list(map(int, input().split()))
print(quick(arr))