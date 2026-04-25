def QuickSort(arr, start, end):
    if start < end:
        PivotId = Partition(arr, start, end)
        
        QuickSort(arr, start, PivotId-1)
        QuickSort(arr, PivotId+1, end)
    return arr
def Partition(arr, start, end):
    pivot = arr[end]
    ptr = start -1

    for j in range(start, end):
        if arr[j] < pivot:
            ptr +=1 
            arr[j], arr[ptr] = arr[ptr], arr[j]
    ptr +=1
    arr[ptr], arr[end] = arr[end], arr[ptr]
    return ptr
arr = [5,2,6,4,1,3]
print(QuickSort(arr, 0, len(arr)-1))