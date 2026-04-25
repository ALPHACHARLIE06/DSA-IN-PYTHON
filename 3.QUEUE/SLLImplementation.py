class Node:
    def __init__(self, item=None, next=None):
        self.item = item
        self.next = next

class Queue:
    def __init__(self):
        self.front=None
        self.rear=None
        self.count=0

    def is_empty(self):
        return self.count==0
    
    def enqueue(self,data):
        n=Node(data)
        if self.is_empty():
            self.front=n
        else:
            self.rear.next=n
        self.rear=n
        self.count+=1
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue Underflow")

        elif self.front==self.rear:
            self.front=None
            self.rear=None
        
        else:
            self.front= self.front.next
        self.count-=1
    
    def get_front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.front.item
    
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.rear.item
    
    def size(self):
        return self.count
    
Q1=Queue()
Q1.enqueue(10)
Q1.enqueue(20)
Q1.enqueue(30)
print(Q1.get_rear())  # Output: 30
print(Q1.get_front()) # Output: 10