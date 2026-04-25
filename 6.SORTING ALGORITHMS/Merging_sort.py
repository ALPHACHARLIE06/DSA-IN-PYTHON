def MergeSort(arr, start, end):
    if start < end:
        mid = start + (end - start) // 2

        MergeSort(arr, start, mid)
        MergeSort(arr, mid+1, end)
    
        merge(arr, start, end, mid)

        return arr
def merge(arr, start, end, mid):
    temp = []
    i =start
    j= mid+1
    while(i<=mid and j<= end):
        if arr[i] < arr[j]:
            temp.append(arr[i])
            i+=1
        else:
            temp.append(arr[j])
            j+=1
    while i<=mid:
        temp.append(arr[i])
        i+=1
    while j<=end:
        temp.append(arr[j])
        j+=1
    
    for idx in range(0,len(temp)):
        arr[idx + start] = temp[idx]


print(MergeSort([12,1,3,22,10,9],0,5))