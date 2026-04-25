def Bubble_Sort(arr):
    for i in range(0,len(arr)):
        flag = False
        for j in range(0, len(arr)-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                flag = True
        if flag == False:
            break
    return arr
def Selection_Sort(arr):
    for i in range(0, len(arr)):
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

def Insertion_Sort(arr):
    for i in range(1, len(arr)):
        data = arr[i]
        data_index = i
        for j in range(i-1, -1, -1):
            if data < arr[j]:
                arr[data_index], arr[j] = arr[j], arr[data_index]
                data_index -=1
            else:
                break
    return arr


print(Bubble_Sort([24, 58, 11, 67, 97, 43]))
print(Selection_Sort([38, 90, 47, 69, 52, 88, 38, 71, 18, 20]))
print(Insertion_Sort([50, 20, 37, 91, 64, 18, 43, 59, 72, 81]))