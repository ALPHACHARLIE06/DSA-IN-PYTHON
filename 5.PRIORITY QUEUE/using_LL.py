class Node:
    def __init__(self, item=None, priority = None, Next = None):
        self.item = item
        self.priority = priority
        self.next = next
    
class PriorityQueue:
    def __init__(self, start=None):
        self.start = []
        self.count = 0

    def is_empty(self):
        return self.start == None

    def push(self, data, pr):
        n = Node(data, pr)

        if self.is_empty() or self.start.priority> pr:
            n.next = self.start
            self.start = n
    
        else:
            temp = self.start
            while temp.next is not None and temp.next.priority >= p:
                temp = temp.next
            n.next = temp.next 
            temp.next = n
            self.count +=1

        
    def pop(self): 
        if self.is_empty():
            raise IndexError("Empty Priority Queue")
        else:
            self.start = self.start.next
        self.count  -= 1
    
    def size(self):
        return self.count