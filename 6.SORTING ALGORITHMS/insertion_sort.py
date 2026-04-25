arr = [50, 20, 37, 91, 64, 18, 43, 59, 72, 81]

for i in range(1, len(arr)):
    data = arr[i]
    data_index = i
    for j in range(i-1, -1, -1):
        if data < arr[j]:
            arr[data_index], arr[j] = arr[j], arr[data_index]
            data_index -=1
        else:
            break

print(arr)