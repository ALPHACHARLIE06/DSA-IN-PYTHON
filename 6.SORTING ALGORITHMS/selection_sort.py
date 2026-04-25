arr = [38, 90, 47, 69, 52, 88, 38, 71, 18, 20]

for i in range(0, len(arr)):
    min_index = i
    for j in range(i+1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]

print(arr)