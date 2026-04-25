arr = [24, 58, 11, 67, 97, 43,]

for i in range(0, len(arr)):
    for j in range(0, len(arr)-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

print(arr)