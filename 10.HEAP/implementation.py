class Heap:
    def __init__(self):
        self.heap = []
        self.size = -1

    def insert(self, item):    
        self.heap.append(item)
        self.size += 1
        index = self.size
        parent = (index-1)//2

        while(self.heap[index]>self.heap[parent]):
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index-1)//2
            if index == 0:
                break
        

    def delete(self):
        if len(self.heap) == 0:
            print("Empty Heap")
        elif len(self.heap) == 1:
            self.heap.pop(0)
            self.size -= 1
        else:
            self.heap[0] = self.heap[self.size]
            x = self.heap.pop()
            self.size -= 1
            
            parent = 0

            while True:
                child1 = 2*parent + 1
                child2 = 2*parent + 2

                if child1 > self.size and child2 > self.size:
                    #parent with 0 child
                    break
                
                elif child1 <= self.size and child2 > self.size:
                    # parent with 1 child
                    if self.heap[parent] < self.heap[child1]:
                        self.heap[parent], self.heap[child1] = self.heap[child1], self.heap[parent]
                        parent = child1
                    else: 
                        break
                
                else:
                    #parent with 2 child
                    if self.heap[child1] > self.heap[child2]:
                        max = child1
                    else: 
                        max = child2
                    
                    if self.heap[parent] < self.heap[max]:
                        self.heap[parent], self.heap[max] = self.heap[max], self.heap[parent]
                        parent = max
                    else: 
                        break
                    
    

    def display(self):
        return self.heap
    

h1 = Heap()
# h1.insert(100)
# h1.insert(20)
# h1.insert(40)
# h1.insert(60)
# h1.insert(105)
# h1.insert(66)
# h1.insert(29)
# h1.insert(35)
# h1.insert(31)
# h1.insert(120)

# print(h1.display())

# h1.delete()

# print(h1.display())

# h1.delete()

# print(h1.display())

arr = h1.heapify([100, 20, 40, 60, 105, 66, 29, 35, 31, 120])
print(arr)

print(h1.heapSort(arr))

