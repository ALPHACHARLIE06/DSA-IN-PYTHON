def BinarySearch(arr, left, right, item):
    if left > right:
        return -1
    
    mid = left + (right-left)//2
    
    if item == arr[mid]:
        return mid
    
    elif item < arr[mid]:
        return BinarySearch(arr, left, mid-1, item)

    else:
        return BinarySearch(arr, mid+1, right, item)

    return -1
print(BinarySearch([18, 29, 35, 40, 53, 59, 61, 62, 87, 90], 0, 9, 9))