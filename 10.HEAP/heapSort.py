def heapify(arr):
    heap = []
    size = -1
    for item in arr:
        heap.append(item)
        size += 1
        index =  size
        parent = (index-1)//2

        while( heap[index]> heap[parent]):
            heap[index],  heap[parent] =  heap[parent],  heap[index]
            index = parent
            parent = (index-1)//2
            if index == 0:
                break
    return heap
def delete_element(heap):
    size = len(heap)-1    
    if len( heap) == 1:
         x = heap.pop(0)
         size -= 1
         return x
    else:
        x = heap[0]
        heap[0] =  heap[size]
        y =  heap.pop()
        size -= 1
        
        parent = 0

        while True:
            child1 = 2*parent + 1
            child2 = 2*parent + 2

            if child1 >  size and child2 >  size:
                #parent with 0 child
                break
            
            elif child1 <=  size and child2 >  size:
                # parent with 1 child
                if  heap[parent] <  heap[child1]:
                    heap[parent],  heap[child1] =  heap[child1],  heap[parent]
                    parent = child1
                else: 
                    break
            
            else:
                #parent with 2 child
                if  heap[child1] >  heap[child2]:
                    max = child1
                else: 
                    max = child2
                
                if  heap[parent] <  heap[max]:
                    heap[parent],  heap[max] =  heap[max],  heap[parent]
                    parent = max
                else: 
                    break
        return x




def heapSort(Heap):
    sorted_arr = []
    while Heap != []:
        sorted_arr.insert(0, delete_element(Heap))
    return sorted_arr

arr = heapify([100, 20, 40, 60, 105, 66, 29, 35, 31, 120])
print(arr)

sorted_arr = heapSort(arr)
print(sorted_arr)