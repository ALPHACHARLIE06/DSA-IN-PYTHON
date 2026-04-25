class Queue:
    def __init__(self):
        self.items = []
    
    def is_empty(self):
        return len(self.items)==0
    
    def enqueue(self, data):
        self.items.append(data)
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        raise IndexError("Queue Underflow")
    
    def get_front(self):
        if not self.is_empty():
            return self.items[0]
        raise IndexError("Queue is empty")
    
    def get_rear(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("Queue is empty")
    
    def size(self):
        return len(self.items)
    
Q1=Queue()
Q1.enqueue(10)
Q1.enqueue(20)
Q1.enqueue(30)
print(Q1.get_rear())  # Output: 30
print(Q1.get_front()) # Output: 10


